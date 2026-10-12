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

from .execution import (
    ExecutionMode, PublicEvent, ExecutionResult, ExecutionStep, ExecutionPlan,
    compile_program,
)
from .analysis import ChannelAnalysis, ExactAnalysis, analyze_channel, analyze_program

__all__ += [
    "ExecutionMode", "PublicEvent", "ExecutionResult", "ExecutionStep", "ExecutionPlan",
    "compile_program", "ChannelAnalysis", "ExactAnalysis", "analyze_channel", "analyze_program",
]

from .ensembles import AnalysisWorld, PublicView, EnsembleAnalysis, analyze_ensemble

__all__ += ["AnalysisWorld", "PublicView", "EnsembleAnalysis", "analyze_ensemble"]
