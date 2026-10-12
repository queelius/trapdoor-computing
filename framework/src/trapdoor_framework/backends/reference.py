"""Exact encoded member lookup and deterministic total SHAKE-256 fallback."""
from dataclasses import dataclass
from hashlib import shake_256
from types import MappingProxyType
from typing import Mapping

from ..contracts import BuiltMap, Evidence, EvidenceKind, Port, PortForm, validate_inputs
from ..representations import Codebook, Space, validate_word
from ..semantics import FiniteFunction, _integer
from ..training import frame_inputs, training_rows


@dataclass(frozen=True, slots=True)
class ReferenceArtifact:
    input_spaces: tuple[Space, ...]
    output_port: Port
    evidence: tuple[Evidence, ...]
    rows: Mapping[bytes, bytes]

    def apply(self, inputs: tuple[bytes, ...]) -> bytes:
        key = frame_inputs(validate_inputs(self.input_spaces, inputs))
        result = self.rows.get(key)
        if result is None:
            result = shake_256(b'trapdoor-framework/reference/fallback/v1\x00' + key).digest(self.output_port.space.width_bytes)
        return validate_word(self.output_port.space, result)


@dataclass(frozen=True, slots=True)
class ReferenceBackend:
    max_rows: int = 100_000

    def __post_init__(self) -> None:
        _integer(self.max_rows, minimum=1)

    def build(self, function: FiniteFunction, input_codebooks: tuple[Codebook, ...], output_codebook: Codebook) -> BuiltMap:
        books = tuple(input_codebooks)
        rows = training_rows(function, books, output_codebook, self.max_rows)
        artifact = ReferenceArtifact(
            tuple(book.space for book in books), Port(output_codebook.space, PortForm.TOKEN),
            (Evidence(EvidenceKind.EXACT, 'Encoded member lookup agrees with every expanded training row.'),),
            MappingProxyType({frame_inputs(inputs): output for inputs, output in rows}),
        )
        return BuiltMap(artifact)
