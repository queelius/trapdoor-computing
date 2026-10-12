"""Immutable tables for finite nominal types and topologically ordered programs."""

from dataclasses import dataclass, field
from itertools import product
from math import prod
from typing import Callable
from uuid import UUID, uuid4


def _integer(value: int, *, minimum: int = 0, maximum: int | None = None) -> int:
    if type(value) is not int:
        raise TypeError("indices and sizes must be integers, not booleans")
    if value < minimum or (maximum is not None and value >= maximum):
        raise ValueError("integer is outside the permitted range")
    return value


@dataclass(frozen=True, slots=True)
class FiniteType:
    name: str
    cardinality: int
    identity: UUID = field(default_factory=uuid4, init=False)

    def __post_init__(self) -> None:
        if not isinstance(self.name, str):
            raise TypeError("type name must be a string")
        _integer(self.cardinality, minimum=1)

    def validate(self, value: int) -> int:
        """Return a valid value index, rejecting bool and out-of-range indices."""
        return _integer(value, maximum=self.cardinality)


@dataclass(frozen=True, slots=True)
class FiniteFunction:
    name: str
    inputs: tuple[FiniteType, ...]
    output: FiniteType
    table: tuple[int, ...]

    def __post_init__(self) -> None:
        object.__setattr__(self, "inputs", tuple(self.inputs))
        object.__setattr__(self, "table", tuple(self.table))
        if not isinstance(self.name, str):
            raise TypeError("function name must be a string")
        if not isinstance(self.output, FiniteType) or any(
            not isinstance(domain, FiniteType) for domain in self.inputs
        ):
            raise TypeError("function domains and codomain must be finite types")
        if len(self.table) != prod(domain.cardinality for domain in self.inputs):
            raise ValueError("table size does not match the Cartesian input domain")
        for result in self.table:
            self.output.validate(result)

    @classmethod
    def from_callable(
        cls, name: str, inputs: tuple[FiniteType, ...], output: FiniteType,
        function: Callable[..., int],
    ) -> "FiniteFunction":
        """Evaluate the callable once per lexicographic input tuple, then discard it."""
        inputs = tuple(inputs)
        if any(not isinstance(domain, FiniteType) for domain in inputs):
            raise TypeError("function domains must be finite types")
        return cls(name, inputs, output, tuple(
            function(*values) for values in product(*(range(t.cardinality) for t in inputs))
        ))

    def evaluate(self, values: tuple[int, ...]) -> int:
        values = tuple(values)
        if len(values) != len(self.inputs):
            raise ValueError("function input count does not match arity")
        index = 0
        for domain, value in zip(self.inputs, values):
            index = index * domain.cardinality + domain.validate(value)
        return self.table[index]


@dataclass(frozen=True, slots=True)
class InputRef:
    index: int

    def __post_init__(self) -> None:
        _integer(self.index)


@dataclass(frozen=True, slots=True)
class NodeRef:
    index: int

    def __post_init__(self) -> None:
        _integer(self.index)


Reference = InputRef | NodeRef


@dataclass(frozen=True, slots=True)
class Node:
    function: FiniteFunction
    arguments: tuple[Reference, ...]

    def __post_init__(self) -> None:
        object.__setattr__(self, "arguments", tuple(self.arguments))
        if not isinstance(self.function, FiniteFunction):
            raise TypeError("node function must be a finite function")
        if any(not isinstance(ref, (InputRef, NodeRef)) for ref in self.arguments):
            raise TypeError("node arguments must be tagged references")


@dataclass(frozen=True, slots=True)
class Program:
    inputs: tuple[FiniteType, ...]
    nodes: tuple[Node, ...]
    outputs: tuple[Reference, ...]

    def __post_init__(self) -> None:
        for name in ("inputs", "nodes", "outputs"):
            object.__setattr__(self, name, tuple(getattr(self, name)))
        if any(not isinstance(domain, FiniteType) for domain in self.inputs):
            raise TypeError("program inputs must be finite types")
        if any(not isinstance(node, Node) for node in self.nodes):
            raise TypeError("program nodes must be nodes")
        for index, node in enumerate(self.nodes):
            if len(node.arguments) != len(node.function.inputs):
                raise ValueError("node argument count does not match function arity")
            for ref, expected in zip(node.arguments, node.function.inputs):
                if self._reference_type(ref, index) != expected:
                    raise ValueError("node argument has the wrong nominal type")
        for ref in self.outputs:
            self._reference_type(ref, len(self.nodes))

    def _reference_type(self, ref: Reference, available_nodes: int) -> FiniteType:
        if isinstance(ref, InputRef):
            _integer(ref.index, maximum=len(self.inputs))
            return self.inputs[ref.index]
        if isinstance(ref, NodeRef):
            _integer(ref.index, maximum=available_nodes)
            return self.nodes[ref.index].function.output
        raise TypeError("program edges must be tagged references")

    def evaluate(self, values: tuple[int, ...]) -> tuple[int, ...]:
        """Evaluate each node once, preserving sharing and selected output order."""
        values = tuple(values)
        if len(values) != len(self.inputs):
            raise ValueError("program input count does not match arity")
        for domain, value in zip(self.inputs, values):
            domain.validate(value)
        results: list[int] = []

        def resolve(ref: Reference) -> int:
            return values[ref.index] if isinstance(ref, InputRef) else results[ref.index]

        for node in self.nodes:
            results.append(node.function.evaluate(tuple(resolve(ref) for ref in node.arguments)))
        return tuple(resolve(ref) for ref in self.outputs)
