"""Finite semantics and explicit representation contracts."""

from .semantics import FiniteType, FiniteFunction, InputRef, NodeRef, Node, Program
from .representations import Space, Codebook, validate_word
from .contracts import (
    Port, PortForm, Evidence, EvidenceKind, Artifact, TrustedRecovery,
    BuiltMap, Backend, validate_inputs,
)
from .training import training_rows, frame_inputs

__all__ = [
    "FiniteType", "FiniteFunction", "InputRef", "NodeRef", "Node", "Program",
    "Space", "Codebook", "Port", "PortForm", "Evidence", "EvidenceKind",
    "Artifact", "TrustedRecovery", "BuiltMap", "Backend", "training_rows",
    "frame_inputs", "validate_word", "validate_inputs",
]
