"""Public evaluator protocols and explicitly separate trusted recovery material."""

from dataclasses import dataclass
from enum import Enum
from typing import Protocol, runtime_checkable

from .representations import Codebook, Space, validate_word
from .semantics import FiniteFunction


class PortForm(Enum):
    TOKEN = "token"
    MASKED_RESPONSE = "masked_response"


@dataclass(frozen=True, slots=True)
class Port:
    space: Space
    form: PortForm

    def __post_init__(self) -> None:
        if not isinstance(self.space, Space) or not isinstance(self.form, PortForm):
            raise TypeError("port needs a representation space and PortForm")


class EvidenceKind(Enum):
    EXACT = "exact"
    MODEL_CONDITIONAL = "model_conditional"
    EMPIRICAL = "empirical"


@dataclass(frozen=True, slots=True)
class Evidence:
    kind: EvidenceKind
    statement: str
    assumptions: tuple[str, ...] = ()
    provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not isinstance(self.kind, EvidenceKind) or not isinstance(self.statement, str):
            raise TypeError("evidence needs an EvidenceKind and string statement")
        for name in ("assumptions", "provenance"):
            items = getattr(self, name)
            if isinstance(items, str):
                raise TypeError(f"{name} must be a collection of strings")
            items = tuple(items)
            if any(not isinstance(item, str) for item in items):
                raise TypeError(f"{name} must contain strings")
            object.__setattr__(self, name, items)


def validate_inputs(spaces: tuple[Space, ...], inputs: tuple[bytes, ...]) -> tuple[bytes, ...]:
    """Normalize and validate an ordered public query without requiring membership."""
    spaces, inputs = tuple(spaces), tuple(inputs)
    if len(spaces) != len(inputs):
        raise ValueError("input count does not match the artifact contract")
    return tuple(validate_word(space, word) for space, word in zip(spaces, inputs))


@runtime_checkable
class Artifact(Protocol):
    @property
    def input_spaces(self) -> tuple[Space, ...]: ...

    @property
    def output_port(self) -> Port: ...

    @property
    def evidence(self) -> tuple[Evidence, ...]: ...

    def apply(self, inputs: tuple[bytes, ...]) -> bytes:
        """Return exact output width for every correctly sized input tuple."""
        ...


@runtime_checkable
class TrustedRecovery(Protocol):
    @property
    def input_spaces(self) -> tuple[Space, ...]: ...

    @property
    def output_space(self) -> Space: ...

    def recover(self, inputs: tuple[bytes, ...], response: bytes) -> bytes: ...


@dataclass(frozen=True, slots=True)
class BuiltMap:
    artifact: Artifact
    recovery: TrustedRecovery | None = None

    def __post_init__(self) -> None:
        if self.recovery is not None:
            if tuple(self.recovery.input_spaces) != tuple(self.artifact.input_spaces):
                raise ValueError("recovery input spaces do not match the artifact")
            if self.recovery.output_space != self.artifact.output_port.space:
                raise ValueError("recovery output space does not match the artifact")


@runtime_checkable
class Backend(Protocol):
    def build(
        self, function: FiniteFunction, input_codebooks: tuple[Codebook, ...],
        output_codebook: Codebook,
    ) -> BuiltMap: ...
