"""Exact grouped observations of the frozen prefix geometry, for bounded study.

The first prefix coordinate is the low bit. All sources are homogeneous linear
subspaces, sampled uniformly. Grouping never modifies physical leaf identity.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from fractions import Fraction
import importlib.util
from pathlib import Path
import sys
from types import ModuleType
from typing import Iterable


def load_module(name: str, path: Path) -> ModuleType:
    """Load an exact local file once; preserve dataclass/type identity."""
    path = path.resolve()
    if name in sys.modules:
        module = sys.modules[name]
        if Path(module.__file__).resolve() != path:
            raise ImportError(f'{name} is already loaded from a different file')
        return module
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f'cannot load module from {path}')
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        del sys.modules[name]
        raise
    return module


_EXPERIMENTS = Path(__file__).resolve().parent.parent
geometry = load_module('research_codec_geometry', _EXPERIMENTS / 'codec-geometry' / 'run.py')
inverse = load_module('research_inverse_prefix', _EXPERIMENTS / 'inverse-prefix' / 'inverse.py')


def integer(value: int, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f'{name} must be an integer')
    if value < 0:
        raise ValueError(f'{name} must be nonnegative')


def word(value: int, width: int) -> None:
    integer(value, 'word')
    if value >= 1 << width:
        raise ValueError('word exceeds its width')


def exact_probability(value: Fraction | int) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (Fraction, int)):
        raise TypeError('target must be an exact fraction or integer')
    result = Fraction(value)
    if not 0 <= result <= 1:
        raise ValueError('target must lie in [0, 1]')
    return result


class Label(Enum):
    ZERO = 0
    ONE = 1


@dataclass(frozen=True, slots=True)
class GroupedCodec:
    tree: geometry.PrefixCodec
    labels: tuple[Label, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.tree, geometry.PrefixCodec):
            raise TypeError('tree must be a PrefixCodec')
        object.__setattr__(self, 'labels', tuple(self.labels))
        if len(self.labels) != len(self.tree.leaves):
            raise ValueError('each physical leaf needs exactly one semantic label')
        if any(not isinstance(label, Label) for label in self.labels):
            raise TypeError('semantic labels must be Label values')

    def label(self, value: int) -> Label:
        return self.labels[self.tree.leaves.index(self.tree.decode(value))]


def prefix_probability(codec: GroupedCodec, source: geometry.Subspace) -> Fraction:
    """Sum exact nonempty-fiber masses without enumerating source words."""
    masses = geometry.rank_law(codec.tree, source)
    return sum((mass for label, mass in zip(codec.labels, masses) if label is Label.ONE), Fraction(0))


def counting_probability(codec: GroupedCodec, source: geometry.Subspace) -> Fraction:
    """Independent finite semantic-word count, exponential in source rank."""
    if codec.tree.width != source.width:
        raise ValueError('codec and source widths differ')
    return Fraction(sum(codec.label(value) is Label.ONE for value in source.words), 1 << source.rank)


@dataclass(frozen=True, slots=True)
class LawRank:
    probability: Fraction
    minimum_rank: int


@dataclass(frozen=True, slots=True)
class LawMinimum(LawRank):
    basis: tuple[int, ...]


def finite_spectrum(codec: GroupedCodec) -> tuple[LawMinimum, ...]:
    """Exact finite oracle only; deliberately refuses width-six enumeration."""
    if codec.tree.width > 5:
        raise ValueError('finite subspace enumeration is bounded to width five')
    best: dict[Fraction, LawMinimum] = {}
    for source in geometry.all_subspaces(codec.tree.width):
        probability = counting_probability(codec, source)
        if probability not in best or source.rank < best[probability].minimum_rank:
            best[probability] = LawMinimum(probability, source.rank, source.basis)
    return tuple(best[p] for p in sorted(best))


def finite_minimum(codec: GroupedCodec, target: Fraction | int) -> LawMinimum | None:
    target = exact_probability(target)
    return next((entry for entry in finite_spectrum(codec) if entry.probability == target), None)


def sparse_forbidden_codec(width: int, forbidden: Iterable[int]) -> GroupedCodec:
    """Complete sparse trie: keep only paths to 0 and the listed points."""
    integer(width, 'width')
    forbidden = tuple(forbidden)
    for value in forbidden:
        word(value, width)
    if 0 in forbidden or len(set(forbidden)) != len(forbidden):
        raise ValueError('forbidden points must be distinct and nonzero')
    paths: set[tuple[int, int]] = set()
    for value in (0,) + forbidden:
        for depth in range(width + 1):
            paths.add((depth, value & ((1 << depth) - 1)))
    leaves: list[geometry.Leaf] = []
    labels: list[Label] = []

    def visit(depth: int, prefix: int) -> None:
        if (depth, prefix) not in paths:
            leaves.append(geometry.Leaf(prefix, depth))
            labels.append(Label.ONE)
        elif depth == width:
            leaves.append(geometry.Leaf(prefix, depth))
            labels.append(Label.ZERO)
        else:
            visit(depth + 1, prefix)
            visit(depth + 1, prefix | (1 << depth))

    visit(0, 0)
    return GroupedCodec(geometry.PrefixCodec(width, tuple(leaves)), tuple(labels))


def full_depth_expansion(codec: GroupedCodec) -> GroupedCodec:
    """Exponential validation expansion preserving the fixed semantic function."""
    width = codec.tree.width
    leaves = tuple(geometry.Leaf(value, width) for value in range(1 << width))
    return GroupedCodec(geometry.PrefixCodec(width, leaves), tuple(codec.label(x) for x in range(1 << width)))


def synthesize_support(codec: GroupedCodec, support: Iterable[int]) -> inverse.Realization | inverse.Obstruction:
    """Ask the frozen distinct-leaf inverse about a uniform point refinement."""
    if any(leaf.length != codec.tree.width for leaf in codec.tree.leaves):
        raise ValueError('point refinements require a complete full-depth tree')
    support = tuple(support)
    for value in support:
        word(value, codec.tree.width)
    if not support or len(set(support)) != len(support):
        raise ValueError('support must be a nonempty set of distinct points')
    present = frozenset(support)
    masses = tuple(Fraction(1, len(present)) if leaf.prefix in present else Fraction(0)
                   for leaf in codec.tree.leaves)
    return inverse.synthesize(codec.tree, masses)


def support_is_linear(support: Iterable[int]) -> bool:
    """Finite XOR-closure oracle independent of elimination and inverse code."""
    points = frozenset(support)
    return 0 in points and all(x ^ y in points for x in points for y in points)


@dataclass(frozen=True, slots=True)
class Graph:
    vertices: int
    edges: tuple[tuple[int, int], ...]

    def __post_init__(self) -> None:
        integer(self.vertices, 'vertex count')
        edges = []
        for edge in self.edges:
            if len(edge) != 2:
                raise ValueError('each edge needs two endpoints')
            u, v = edge
            integer(u, 'vertex')
            integer(v, 'vertex')
            if u == v or max(u, v) >= self.vertices:
                raise ValueError('edges must join distinct existing vertices')
            edges.append(tuple(sorted((u, v))))
        if len(set(edges)) != len(edges):
            raise ValueError('a simple graph cannot repeat an edge')
        object.__setattr__(self, 'edges', tuple(sorted(edges)))

    @property
    def forbidden_words(self) -> tuple[int, ...]:
        return tuple(sorted((1 << u) | (1 << v) for u, v in self.edges))


def proper_coloring(graph: Graph, colors: int) -> tuple[int, ...] | None:
    """Ordinary vertex backtracking; no linear-algebra oracle is used."""
    integer(colors, 'color count')
    if colors == 0:
        raise ValueError('at least one color is required')
    neighbors = [set() for _ in range(graph.vertices)]
    for u, v in graph.edges:
        neighbors[u].add(v)
        neighbors[v].add(u)
    order = sorted(range(graph.vertices), key=lambda v: (-len(neighbors[v]), v))
    assigned = [-1] * graph.vertices

    def search(index: int) -> bool:
        if index == len(order):
            return True
        vertex = order[index]
        occupied = {assigned[v] for v in neighbors[vertex]}
        for color in range(colors):
            if color not in occupied:
                assigned[vertex] = color
                if search(index + 1):
                    return True
        assigned[vertex] = -1
        return False

    return tuple(assigned) if search(0) else None


def hyperbolic_codec(m: int) -> GroupedCodec:
    integer(m, 'pair count')
    width = 2 * m
    leaves = tuple(geometry.Leaf(x, width) for x in range(1 << width))
    labels = tuple(Label(sum(((x >> (2 * j)) & 3) == 3 for j in range(m)) % 2)
                   for x in range(1 << width))
    return GroupedCodec(geometry.PrefixCodec(width, leaves), labels)


def quadratic_predictions(m: int) -> tuple[LawRank, ...]:
    """Classical table being tested, kept separate from the finite oracle."""
    integer(m, 'pair count')
    predictions = [LawRank(Fraction(0), 0)]
    if m:
        predictions.append(LawRank(Fraction(1, 2), 1))
    for s in range(1, m + 1):
        predictions.append(LawRank(Fraction(1, 2) - Fraction(1, 1 << (s + 1)), 2 * s))
        if s < m:
            predictions.append(LawRank(Fraction(1, 2) + Fraction(1, 1 << (s + 1)), 2 * s))
    return tuple(sorted(predictions, key=lambda entry: entry.probability))


class Bias(Enum):
    ZERO = 'zero'
    BALANCED = 'balanced'
    POSITIVE = 'positive_sign_bias'
    NEGATIVE = 'negative_sign_bias'


@dataclass(frozen=True, slots=True)
class QuadraticWitness:
    branch: Bias
    s: int | None
    space: geometry.Subspace
    expected_probability: Fraction


def quadratic_witnesses(m: int) -> tuple[QuadraticWitness, ...]:
    integer(m, 'pair count')
    width = 2 * m
    witnesses = [QuadraticWitness(Bias.ZERO, None, geometry.Subspace(width, ()), Fraction(0))]
    if m:
        witnesses.append(QuadraticWitness(Bias.BALANCED, None, geometry.Subspace(width, (3,)), Fraction(1, 2)))
    for s in range(1, m + 1):
        witnesses.append(QuadraticWitness(
            Bias.POSITIVE, s, geometry.Subspace(width, tuple(1 << j for j in range(2 * s))),
            Fraction(1, 2) - Fraction(1, 1 << (s + 1))))
        if s < m:
            rows = (3, 13) + tuple(1 << j for j in range(4, 2 * (s + 1)))
            witnesses.append(QuadraticWitness(
                Bias.NEGATIVE, s, geometry.Subspace(width, rows),
                Fraction(1, 2) + Fraction(1, 1 << (s + 1))))
    return tuple(witnesses)
