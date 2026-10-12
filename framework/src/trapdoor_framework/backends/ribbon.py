"""Checked process adapter to pinned native lapidary ribbon_retrieval<32>."""
from dataclasses import dataclass
from pathlib import Path
import struct
import subprocess

from ..contracts import BuiltMap, Evidence, EvidenceKind, Port, PortForm, validate_inputs
from ..representations import Codebook, Space, validate_word
from ..semantics import FiniteFunction, _integer
from ..training import frame_inputs, training_rows
from .gf2 import gf2_basis

PIN = 'be92fa6f1ea982f0758851e830e3a9aee94ee357'


def _u64(value: int) -> bytes:
    return struct.pack('>Q', value)


def _blob(value: bytes) -> bytes:
    return _u64(len(value)) + value


class _Reader:
    def __init__(self, data: bytes):
        self.data = data
        self.offset = 0
        if self.take(4) != b'TFR1':
            raise RuntimeError('invalid native response magic')

    def take(self, size: int) -> bytes:
        if size > len(self.data) - self.offset:
            raise RuntimeError('truncated native response')
        value = self.data[self.offset:self.offset + size]
        self.offset += size
        return value

    def number(self) -> int:
        return struct.unpack('>Q', self.take(8))[0]

    def blob(self) -> bytes:
        return self.take(self.number())

    def finish(self) -> None:
        if self.offset != len(self.data):
            raise RuntimeError('trailing native response data')


def _call(executable: Path, mode: str, payload: bytes) -> _Reader:
    result = subprocess.run([str(executable.resolve()), mode], input=b'TFR1' + payload, capture_output=True, check=False)
    if result.returncode:
        raise RuntimeError(f'native ribbon {mode} failed: {result.stderr.decode(errors="replace").strip()}')
    return _Reader(result.stdout)


def _stored_words(serialized: bytes) -> tuple[bytes, ...]:
    # Pinned layout: LE width, seed, nrows, nkeys, vector count, u32 words.
    header = struct.Struct('<IQQQQ')
    if len(serialized) < header.size:
        raise RuntimeError('truncated native artifact')
    width, _seed, rows, keys, count = header.unpack_from(serialized)
    if width != 32 or keys == 0 or rows < 64 or rows < keys or rows != count or len(serialized) - header.size != 4 * count:
        raise RuntimeError('invalid native stored-word layout')
    return tuple(value.to_bytes(4, 'big') for (value,) in struct.iter_unpack('<I', serialized[header.size:]))


@dataclass(frozen=True, slots=True)
class RibbonArtifact:
    input_spaces: tuple[Space, ...]
    output_port: Port
    evidence: tuple[Evidence, ...]
    executable: Path
    serialized: bytes
    stored_words: tuple[bytes, ...]
    basis: tuple[bytes, ...]

    @property
    def rank(self) -> int:
        return len(self.basis)

    def apply_many(self, queries: tuple[tuple[bytes, ...], ...]) -> tuple[bytes, ...]:
        keys = tuple(frame_inputs(validate_inputs(self.input_spaces, inputs)) for inputs in queries)
        reader = _call(self.executable, 'apply', _blob(self.serialized) + _u64(len(keys)) + b''.join(_blob(key) for key in keys))
        if reader.number() != len(keys):
            raise RuntimeError('native response count mismatch')
        outputs = tuple(validate_word(self.output_port.space, reader.blob()) for _ in keys)
        reader.finish()
        return outputs

    def apply(self, inputs: tuple[bytes, ...]) -> bytes:
        return self.apply_many((inputs,))[0]


@dataclass(frozen=True, slots=True)
class RibbonBackend:
    executable: Path
    max_rows: int = 100_000

    def __post_init__(self) -> None:
        if not isinstance(self.executable, Path):
            raise TypeError('native executable must be a Path')
        _integer(self.max_rows, minimum=1)

    def build(self, function: FiniteFunction, input_codebooks: tuple[Codebook, ...], output_codebook: Codebook) -> BuiltMap:
        if output_codebook.space.width_bytes != 4:
            raise ValueError('ribbon_retrieval<32> requires four-byte output words')
        books = tuple(input_codebooks)
        rows = training_rows(function, books, output_codebook, self.max_rows)
        payload = _u64(len(rows)) + b''.join(_blob(frame_inputs(inputs)) + _blob(output) for inputs, output in rows)
        reader = _call(self.executable, 'build', payload)
        serialized = reader.blob()
        reader.finish()
        stored_words = _stored_words(serialized)
        basis = gf2_basis(stored_words)
        artifact = RibbonArtifact(
            tuple(book.space for book in books), Port(output_codebook.space, PortForm.TOKEN),
            (
                Evidence(EvidenceKind.EXACT, 'Every expanded training member was verified by native build and Python batch apply.', provenance=(f'lapidary {PIN}',)),
                Evidence(EvidenceKind.EXACT, f'All outputs lie in the GF(2) span of physical stored solution words: rank {len(basis)}, at most {1 << len(basis)} words.', assumptions=('Query uses XOR combinations of stored solution words.',), provenance=(f'lapidary ribbon_retrieval<32> {PIN}', 'Rank computed from physical serialized solution words, not latent codebook or table.')),
            ),
            self.executable.resolve(), serialized, stored_words, basis,
        )
        actual = artifact.apply_many(tuple(inputs for inputs, _ in rows))
        if actual != tuple(output for _, output in rows):
            raise RuntimeError('native ribbon failed encoded member verification')
        return BuiltMap(artifact)
