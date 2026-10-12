"""Real phobic adapter with separate trusted HMAC counter-mode recovery."""
from dataclasses import dataclass, field
from hashlib import shake_256
import hmac
import secrets
from typing import Protocol

from ..contracts import BuiltMap, Evidence, EvidenceKind, Port, PortForm, validate_inputs
from ..representations import Codebook, Space, validate_word
from ..semantics import FiniteFunction, _integer
from ..training import frame_inputs, training_rows


class _PerfectHash(Protocol):
    @property
    def range_size(self) -> int: ...

    def __getitem__(self, key: bytes) -> int: ...


def _mask(secret: bytes, inputs: tuple[bytes, ...], width: int) -> bytes:
    context = b'trapdoor-framework/phf/mask/v1\x00' + width.to_bytes(8, 'big') + frame_inputs(inputs)
    blocks = (hmac.digest(secret, context + counter.to_bytes(8, 'big'), 'sha256') for counter in range((width + 31) // 32))
    return b''.join(blocks)[:width]


def _xor(left: bytes, right: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(left, right, strict=True))


@dataclass(frozen=True, slots=True)
class PhfRecovery:
    input_spaces: tuple[Space, ...]
    output_space: Space
    secret: bytes = field(repr=False)

    def recover(self, inputs: tuple[bytes, ...], response: bytes) -> bytes:
        inputs = validate_inputs(self.input_spaces, inputs)
        response = validate_word(self.output_space, response)
        return _xor(response, _mask(self.secret, inputs, self.output_space.width_bytes))


@dataclass(frozen=True, slots=True)
class PhfArtifact:
    input_spaces: tuple[Space, ...]
    output_port: Port
    evidence: tuple[Evidence, ...]
    phf: _PerfectHash
    slots: tuple[bytes, ...]

    def apply(self, inputs: tuple[bytes, ...]) -> bytes:
        key = frame_inputs(validate_inputs(self.input_spaces, inputs))
        return validate_word(self.output_port.space, self.slots[self.phf[key]])


@dataclass(frozen=True, slots=True)
class PhfBackend:
    masked: bool = False
    max_rows: int = 100_000

    def __post_init__(self) -> None:
        if type(self.masked) is not bool:
            raise TypeError('masked must be a bool')
        _integer(self.max_rows, minimum=1)

    def build(self, function: FiniteFunction, input_codebooks: tuple[Codebook, ...], output_codebook: Codebook) -> BuiltMap:
        books = tuple(input_codebooks)
        rows = training_rows(function, books, output_codebook, self.max_rows)
        # Optional dependency is imported only after bounded training expansion.
        import phobic
        keys = tuple(frame_inputs(inputs) for inputs, _ in rows)
        phf = phobic.build(keys, seed=42)
        width = output_codebook.space.width_bytes
        slots = [shake_256(b'trapdoor-framework/phf/unused-slot/v1\x00' + i.to_bytes(8, 'big')).digest(width) for i in range(phf.range_size)]
        spaces = tuple(book.space for book in books)
        recovery = PhfRecovery(spaces, output_codebook.space, secrets.token_bytes(32)) if self.masked else None
        for (inputs, output), key in zip(rows, keys, strict=True):
            slots[phf[key]] = recovery.recover(inputs, output) if recovery else output
        artifact = PhfArtifact(
            spaces, Port(output_codebook.space, PortForm.MASKED_RESPONSE if self.masked else PortForm.TOKEN),
            (Evidence(EvidenceKind.EXACT, 'Every expanded member was verified after construction.', provenance=('phobic 0.4 API',)),),
            phf, tuple(slots),
        )
        for inputs, output in rows:
            response = artifact.apply(inputs)
            actual = recovery.recover(inputs, response) if recovery else response
            if actual != output:
                raise RuntimeError('phobic failed encoded member verification')
        return BuiltMap(artifact, recovery)
