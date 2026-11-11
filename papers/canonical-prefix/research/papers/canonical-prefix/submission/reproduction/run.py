"""Exact prefix geometry over GF(2), conditional on uniform subspace sampling.

Bit zero is the first prefix coordinate. A leaf is its own distinct decoded
label; REJECT metadata never merges leaves. Polynomial constructions take an
explicit witness subspace, not merely a proposed probability vector.
"""
from collections import Counter
import argparse
from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
from typing import Iterable


def _integer(value: int, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f'{name} must be an integer')
    if value < 0:
        raise ValueError(f'{name} must be nonnegative')


def _word(value: int, width: int) -> None:
    _integer(value, 'word')
    if value >= 1 << width:
        raise ValueError('word exceeds its bit width')


def _rref(generators: Iterable[int]) -> tuple[int, ...]:
    """Unique reduced row basis, in descending pivot order."""
    rows: dict[int, int] = {}
    for candidate in generators:
        for pivot in sorted(rows, reverse=True):
            if candidate >> pivot & 1:
                candidate ^= rows[pivot]
        if candidate:
            pivot = candidate.bit_length() - 1
            for existing in rows:
                if rows[existing] >> pivot & 1:
                    rows[existing] ^= candidate
            rows[pivot] = candidate
    return tuple(rows[pivot] for pivot in sorted(rows, reverse=True))


def _take_independent(rows: dict[int, int], candidate: int) -> bool:
    while candidate:
        pivot = candidate.bit_length() - 1
        if pivot not in rows:
            rows[pivot] = candidate
            return True
        candidate ^= rows[pivot]
    return False


class LeafKind(Enum):
    VALUE = 'value'
    REJECT = 'reject'


@dataclass(frozen=True, slots=True)
class Leaf:
    prefix: int
    length: int
    kind: LeafKind = LeafKind.VALUE
    may_store: bool = True

    def __post_init__(self) -> None:
        _integer(self.length, 'prefix length')
        _word(self.prefix, self.length)
        if not isinstance(self.kind, LeafKind):
            raise TypeError('leaf kind must be a LeafKind')
        if not isinstance(self.may_store, bool):
            raise TypeError('may_store must be Boolean')


@dataclass(frozen=True, slots=True)
class PrefixCodec:
    width: int
    leaves: tuple[Leaf, ...]

    def __post_init__(self) -> None:
        _integer(self.width, 'width')
        object.__setattr__(self, 'leaves', tuple(self.leaves))
        if not self.leaves:
            raise ValueError('a complete codec needs at least one leaf')
        for index, leaf in enumerate(self.leaves):
            if not isinstance(leaf, Leaf):
                raise TypeError('codec leaves must be Leaf values')
            if leaf.length > self.width:
                raise ValueError('leaf exceeds the ambient width')
            for other in self.leaves[:index]:
                shared = min(leaf.length, other.length)
                if (leaf.prefix ^ other.prefix) & ((1 << shared) - 1) == 0:
                    raise ValueError('prefix leaves overlap')
        if sum(Fraction(1, 1 << leaf.length) for leaf in self.leaves) != 1:
            raise ValueError('prefix leaves must cover the entire ambient space')

    def decode(self, value: int) -> Leaf:
        _word(value, self.width)
        for leaf in self.leaves:
            if value & ((1 << leaf.length) - 1) == leaf.prefix:
                return leaf
        raise AssertionError('validated complete codec has an uncovered word')


@dataclass(frozen=True, slots=True)
class Subspace:
    width: int
    basis: tuple[int, ...]

    def __post_init__(self) -> None:
        _integer(self.width, 'width')
        basis = tuple(self.basis)
        for value in basis:
            _word(value, self.width)
        object.__setattr__(self, 'basis', _rref(basis))

    @property
    def rank(self) -> int:
        return len(self.basis)

    @property
    def words(self) -> tuple[int, ...]:
        words = [0]
        for value in self.basis:
            words += [existing ^ value for existing in words]
        return tuple(sorted(words))


def _same_width(codec: PrefixCodec, space: Subspace) -> None:
    if codec.width != space.width:
        raise ValueError('codec and subspace widths differ')


def counting_law(codec: PrefixCodec, space: Subspace) -> tuple[Fraction, ...]:
    """Exact finite counting oracle; exponential in the subspace rank."""
    _same_width(codec, space)
    counts = Counter(codec.decode(value) for value in space.words)
    return tuple(Fraction(counts[leaf], 1 << space.rank) for leaf in codec.leaves)


@dataclass(frozen=True, slots=True)
class AffineFiber:
    particular: int
    directions: tuple[int, ...]

    @property
    def spanning_points(self) -> tuple[int, ...]:
        """These are actual fiber points, unlike its homogeneous directions."""
        return (self.particular,) + tuple(self.particular ^ direction for direction in self.directions)


def _solve(equations: Iterable[tuple[int, int]], dimension: int) -> AffineFiber | None:
    rows: dict[int, tuple[int, int]] = {}
    for row, rhs in equations:
        while row:
            pivot = row.bit_length() - 1
            if pivot not in rows:
                rows[pivot] = (row, rhs)
                break
            other, value = rows[pivot]
            row ^= other
            rhs ^= value
        else:
            if rhs:
                return None

    def complete(value: int, homogeneous: bool) -> int:
        for pivot in sorted(rows):
            row, rhs = rows[pivot]
            target = 0 if homogeneous else rhs
            if (row & value).bit_count() % 2 != target:
                value ^= 1 << pivot
        return value

    return AffineFiber(complete(0, False), tuple(
        complete(1 << free, True) for free in range(dimension) if free not in rows))


def _encode(coefficients: int, basis: tuple[int, ...]) -> int:
    value = 0
    for index, generator in enumerate(basis):
        if coefficients >> index & 1:
            value ^= generator
    return value


def affine_fiber(space: Subspace, leaf: Leaf) -> AffineFiber | None:
    """Solve U intersect class(leaf), without enumerating U."""
    if leaf.length > space.width:
        raise ValueError('leaf exceeds the ambient width')
    columns = tuple(sum(((row >> coordinate) & 1) << index
                        for index, row in enumerate(space.basis))
                    for coordinate in range(leaf.length))
    solution = _solve(((column, (leaf.prefix >> coordinate) & 1)
                       for coordinate, column in enumerate(columns)), space.rank)
    if solution is None:
        return None
    return AffineFiber(_encode(solution.particular, space.basis), tuple(
        _encode(direction, space.basis) for direction in solution.directions))


def rank_law(codec: PrefixCodec, space: Subspace) -> tuple[Fraction, ...]:
    """Each nonempty prefix fiber has mass 2**(-rank of its projection)."""
    _same_width(codec, space)
    masses = []
    for leaf in codec.leaves:
        fiber = affine_fiber(space, leaf)
        masses.append(Fraction(0) if fiber is None else Fraction(1, 1 << (space.rank - len(fiber.directions))))
    return tuple(masses)


@dataclass(frozen=True, slots=True)
class BasisPair:
    original: int
    leaf: Leaf


@dataclass(frozen=True, slots=True)
class Canonicalization:
    codec: PrefixCodec
    source: Subspace
    basis_pairs: tuple[BasisPair, ...]

    @property
    def image(self) -> Subspace:
        return Subspace(self.source.width, tuple(pair.leaf.prefix for pair in self.basis_pairs))

    @property
    def canonical_leaves(self) -> tuple[Leaf, ...]:
        """An independent subset of the actual canonical words, never XOR rows."""
        rows: dict[int, int] = {}
        return tuple(pair.leaf for pair in self.basis_pairs if _take_independent(rows, pair.leaf.prefix))

    @property
    def uses_forbidden_leaves(self) -> bool:
        return any(not leaf.may_store for leaf in self.canonical_leaves)

    def apply(self, value: int) -> int:
        _word(value, self.source.width)
        rows: dict[int, tuple[int, int]] = {}
        for pair in self.basis_pairs:
            original, canonical = pair.original, pair.leaf.prefix
            while original:
                pivot = original.bit_length() - 1
                if pivot not in rows:
                    rows[pivot] = original, canonical
                    break
                previous, image = rows[pivot]
                original ^= previous
                canonical ^= image
        result = 0
        while value:
            pivot = value.bit_length() - 1
            if pivot not in rows:
                raise ValueError('word is outside the source subspace')
            original, canonical = rows[pivot]
            value ^= original
            result ^= canonical
        return result


def adapted_canonicalization(codec: PrefixCodec, space: Subspace) -> Canonicalization:
    """Proof-oriented construction by an exponential deepest-point-first scan."""
    _same_width(codec, space)
    rows: dict[int, int] = {}
    candidates = ((value, codec.decode(value)) for value in space.words)
    chosen = tuple(BasisPair(value, leaf) for value, leaf in sorted(
        candidates, key=lambda item: (-item[1].length, item[0]))
        if _take_independent(rows, value))
    return Canonicalization(codec, space, chosen)


def fiber_canonicalization(codec: PrefixCodec, space: Subspace) -> Canonicalization:
    """Polynomial in explicit leaves and width; never enumerates source words.

    This is a mathematical leaf-label construction. Callers must inspect
    uses_forbidden_leaves before interpreting it as a permitted stored row set.
    """
    _same_width(codec, space)
    rows: dict[int, int] = {}
    chosen = []
    for leaf in sorted(codec.leaves, key=lambda item: (-item.length, item.prefix)):
        fiber = affine_fiber(space, leaf)
        if fiber is not None:
            for value in fiber.spanning_points:
                if _take_independent(rows, value):
                    chosen.append(BasisPair(value, leaf))
    if len(chosen) != space.rank:
        raise AssertionError('complete codec fibers did not span the source')
    return Canonicalization(codec, space, tuple(chosen))


@dataclass(frozen=True, slots=True)
class MinimumRealization:
    original: Subspace
    projected: Subspace
    construction: Canonicalization

    @property
    def minimum_generators(self) -> int:
        return self.projected.rank

    @property
    def canonical_leaves(self) -> tuple[Leaf, ...]:
        return self.construction.canonical_leaves


def minimum_realization(codec: PrefixCodec, space: Subspace) -> MinimumRealization:
    """Project to the deepest hit leaf, then extract minimal canonical rows."""
    _same_width(codec, space)
    depth = max(leaf.length for leaf in codec.leaves if affine_fiber(space, leaf) is not None)
    mask = (1 << depth) - 1
    projected = Subspace(space.width, tuple(value & mask for value in space.basis))
    construction = fiber_canonicalization(codec, projected)
    return MinimumRealization(space, projected, construction)


@lru_cache(maxsize=None)
def complete_codecs(width: int) -> tuple[PrefixCodec, ...]:
    """All complete ordered binary prefix trees of maximum depth <= width."""
    _integer(width, 'width')
    codecs = [PrefixCodec(width, (Leaf(0, 0),))]
    if width:
        for left in complete_codecs(width - 1):
            for right in complete_codecs(width - 1):
                leaves = tuple(Leaf(leaf.prefix << 1, leaf.length + 1) for leaf in left.leaves)
                leaves += tuple(Leaf((leaf.prefix << 1) | 1, leaf.length + 1) for leaf in right.leaves)
                codecs.append(PrefixCodec(width, leaves))
    return tuple(codecs)


@lru_cache(maxsize=None)
def all_subspaces(width: int) -> tuple[Subspace, ...]:
    """Enumerate the finite subspace lattice, deduplicated by canonical RREF."""
    _integer(width, 'width')
    initial = Subspace(width, ())
    seen = {initial}
    frontier = [initial]
    for space in frontier:
        for value in range(1 << width):
            extended = Subspace(width, space.basis + (value,))
            if extended not in seen:
                seen.add(extended)
                frontier.append(extended)
    return tuple(sorted(seen, key=lambda space: (space.rank, space.basis)))


def _canonical_subspaces(codec: PrefixCodec, *, permitted_only: bool = False) -> tuple[Subspace, ...]:
    """Enumerate canonical-generator spans directly, independently of the theorem."""
    allowed = tuple(leaf.prefix for leaf in codec.leaves if not permitted_only or leaf.may_store)
    initial = Subspace(codec.width, ())
    seen = {initial}
    frontier = [initial]
    for space in frontier:
        for value in allowed:
            extended = Subspace(codec.width, space.basis + (value,))
            if extended not in seen:
                seen.add(extended)
                frontier.append(extended)
    return tuple(sorted(seen, key=lambda space: (space.rank, space.basis)))


def _verify_construction(construction: Canonicalization, law: tuple[Fraction, ...]) -> None:
    codec, source = construction.codec, construction.source
    mapping = {value: construction.apply(value) for value in source.words}
    if any(codec.decode(value) != codec.decode(image) for value, image in mapping.items()):
        raise AssertionError('construction changed a pointwise decoded leaf')
    image = construction.image
    if set(mapping.values()) != set(image.words):
        raise AssertionError('linear map image differs from its generator span')
    if len(set(Counter(mapping.values()).values())) != 1:
        raise AssertionError('linear map fibers have unequal sizes')
    if counting_law(codec, image) != law:
        raise AssertionError('uniform image has a different decoded law')
    if len(construction.basis_pairs) != source.rank:
        raise AssertionError('retained points do not form a source basis')
    for threshold in range(codec.width + 1):
        all_deep = Subspace(codec.width, tuple(
            value for value in source.words if codec.decode(value).length >= threshold))
        chosen_deep = Subspace(codec.width, tuple(
            pair.original for pair in construction.basis_pairs if pair.leaf.length >= threshold))
        if all_deep != chosen_deep:
            raise AssertionError('retained basis is not adapted to the depth flag')


@dataclass(frozen=True, slots=True)
class EnumerationSummary:
    ambient_width: int
    complete_trees: int
    ambient_subspaces: int
    pairs_verified: int
    distinct_subspace_laws: int
    distinct_canonical_laws: int
    minimum_generator_laws_verified: int
    adapted_dimension_reduced_pairs: int
    fiber_dimension_reduced_pairs: int
    minimal_dimension_reduced_pairs: int
    all_hit_closure_failing_laws: int
    longest_hit_greedy_failing_laws: int


def _minimum_from_law(law: tuple[Fraction, ...]) -> int:
    if any(mass.numerator != 1 for mass in law if mass):
        raise AssertionError('a nonzero prefix-subspace mass is not reciprocal dyadic')
    return max(mass.denominator.bit_length() - 1 for mass in law if mass)


def _longest_hit_greedy(codec: PrefixCodec, law: tuple[Fraction, ...]) -> Subspace:
    rows: dict[int, int] = {}
    generators = []
    target = _minimum_from_law(law)
    for leaf in sorted((leaf for leaf, mass in zip(codec.leaves, law) if mass),
                       key=lambda leaf: (-leaf.length, leaf.prefix)):
        if len(generators) == target:
            break
        if _take_independent(rows, leaf.prefix):
            generators.append(leaf.prefix)
    return Subspace(codec.width, tuple(generators))


@lru_cache(maxsize=None)
def summarize_width(width: int) -> EnumerationSummary:
    """Verify every tree/subspace pair at one bounded ambient width.

    Both constructions, direct counts, affine rank counts, every depth flag,
    uniform image fibers, and minimality against the full subspace lattice are
    checked. Counts of distinct laws sum over codecs, retaining leaf identities.
    """
    _integer(width, 'width')
    if width > 4:
        raise ValueError('exhaustive study is bounded to ambient width four')
    codecs, spaces = complete_codecs(width), all_subspaces(width)
    pairs = distinct = canonical_distinct = minima = 0
    adapted_reduced = fiber_reduced = minimum_reduced = 0
    all_hit_failures = greedy_failures = 0
    for codec in codecs:
        by_law: dict[tuple[Fraction, ...], int] = {}
        for space in spaces:
            law = counting_law(codec, space)
            if rank_law(codec, space) != law:
                raise AssertionError('affine-rank probabilities disagree with direct counting')
            by_law[law] = min(by_law.get(law, space.rank), space.rank)
            adapted = adapted_canonicalization(codec, space)
            fiber = fiber_canonicalization(codec, space)
            _verify_construction(adapted, law)
            _verify_construction(fiber, law)
            adapted_reduced += adapted.image.rank < space.rank
            fiber_reduced += fiber.image.rank < space.rank
            minimum = minimum_realization(codec, space)
            _verify_construction(minimum.construction, law)
            expected = _minimum_from_law(law)
            if not (minimum.minimum_generators == len(minimum.canonical_leaves)
                    == minimum.construction.image.rank == expected):
                raise AssertionError('deepest-hit projection missed the generator minimum')
            minimum_reduced += expected < space.rank
            pairs += 1
        canonical_laws: dict[tuple[Fraction, ...], int] = {}
        for space in _canonical_subspaces(codec):
            law = counting_law(codec, space)
            canonical_laws[law] = min(canonical_laws.get(law, space.rank), space.rank)
        if canonical_laws != by_law:
            raise AssertionError('unrestricted canonical and arbitrary law minima disagree')
        for law, minimum_rank in by_law.items():
            if minimum_rank != _minimum_from_law(law):
                raise AssertionError('generator lower bound disagrees with exhaustive minimum')
            all_hit = Subspace(width, tuple(leaf.prefix for leaf, mass in zip(codec.leaves, law) if mass))
            all_hit_failures += counting_law(codec, all_hit) != law
            greedy_failures += counting_law(codec, _longest_hit_greedy(codec, law)) != law
        distinct += len(by_law)
        canonical_distinct += len(canonical_laws)
        minima += len(by_law)
    return EnumerationSummary(width, len(codecs), len(spaces), pairs, distinct,
                              canonical_distinct, minima, adapted_reduced,
                              fiber_reduced, minimum_reduced, all_hit_failures, greedy_failures)


@dataclass(frozen=True, slots=True)
class FixedLabelSummary:
    ambient_width: int
    complete_trees: int
    maximum_rows: int
    ordered_row_tuples_checked: int
    law_changing_row_tuples: int
    distinct_label_law_changing_row_tuples: int
    failures_by_row_count: tuple[int, ...]
    least_failure_row_count: int | None
    least_failure_leaf_count: int | None


def fixed_label_search(width: int = 2, maximum_rows: int = 2) -> FixedLabelSummary:
    """Compare every ordered row tuple with its label-preserving canonical rows."""
    _integer(width, 'width')
    _integer(maximum_rows, 'maximum_rows')
    if width > 2 or maximum_rows > 2:
        raise ValueError('fixed-label search is bounded to width two and two rows')
    checked = failures = distinct_failures = 0
    by_rows = [0] * (maximum_rows + 1)
    least_rows = least_leaves = None
    codecs = complete_codecs(width)
    for codec in codecs:
        for count in range(maximum_rows + 1):
            for rows in product(range(1 << width), repeat=count):
                labels = tuple(codec.decode(row) for row in rows)
                original = Subspace(width, rows)
                canonical = Subspace(width, tuple(leaf.prefix for leaf in labels))
                checked += 1
                if counting_law(codec, original) != counting_law(codec, canonical):
                    failures += 1
                    by_rows[count] += 1
                    distinct_failures += len(set(labels)) == len(labels)
                    least_rows = count if least_rows is None else min(least_rows, count)
                    least_leaves = len(codec.leaves) if least_leaves is None else min(least_leaves, len(codec.leaves))
    return FixedLabelSummary(width, len(codecs), maximum_rows, checked, failures,
                             distinct_failures, tuple(by_rows), least_rows, least_leaves)


def _word_string(value: int, width: int) -> str:
    return ''.join(str((value >> index) & 1) for index in range(width))


@dataclass(frozen=True, slots=True)
class LeafRecord:
    prefix: str
    length: int
    kind: LeafKind
    may_store: bool


@dataclass(frozen=True, slots=True)
class WitnessRecord:
    name: str
    interpretation: str
    ambient_width: int
    leaves: tuple[LeafRecord, ...]
    original_rows: tuple[str, ...]
    alternative_rows: tuple[str, ...]
    original_rank: int
    alternative_rank: int
    original_law: tuple[Fraction, ...]
    alternative_law: tuple[Fraction, ...]
    alternative_preserves_law: bool
    minimum_canonical_rows: tuple[str, ...]
    minimum_canonical_law: tuple[Fraction, ...]
    minimum_rows_use_forbidden_leaves: bool


def _witness(name: str, interpretation: str, codec: PrefixCodec,
             original_rows: tuple[int, ...], alternative_rows: tuple[int, ...]) -> WitnessRecord:
    original, alternative = Subspace(codec.width, original_rows), Subspace(codec.width, alternative_rows)
    target, other = counting_law(codec, original), counting_law(codec, alternative)
    minimum = minimum_realization(codec, original)
    if counting_law(codec, minimum.construction.image) != target:
        raise AssertionError('serialized canonical witness does not realize its target')
    return WitnessRecord(
        name, interpretation, codec.width,
        tuple(LeafRecord(_word_string(leaf.prefix, leaf.length), leaf.length, leaf.kind, leaf.may_store)
              for leaf in codec.leaves),
        tuple(_word_string(row, codec.width) for row in original_rows),
        tuple(_word_string(row, codec.width) for row in alternative_rows),
        original.rank, alternative.rank, target, other, target == other,
        tuple(_word_string(leaf.prefix, codec.width) for leaf in minimum.canonical_leaves),
        counting_law(codec, minimum.construction.image), minimum.construction.uses_forbidden_leaves)


def counterexample_records() -> tuple[WitnessRecord, ...]:
    """Literal witnesses; leaf numbers are bit-zero-first coordinate encodings."""
    fixed = PrefixCodec(2, (Leaf(0, 2), Leaf(2, 2), Leaf(1, 1)))
    distinct = PrefixCodec(2, (Leaf(0, 1), Leaf(1, 2), Leaf(3, 2)))
    rejecting = PrefixCodec(2, (Leaf(0, 2), Leaf(2, 2, LeafKind.REJECT, False), Leaf(1, 1)))
    greedy = PrefixCodec(4, (Leaf(0, 2), Leaf(2, 3), Leaf(6, 3), Leaf(1, 3),
                            Leaf(5, 3), Leaf(3, 4), Leaf(11, 4), Leaf(7, 3)))
    greedy_rows = (1, 6, 10)
    greedy_law = counting_law(greedy, Subspace(4, greedy_rows))
    all_hit_rows = tuple(leaf.prefix for leaf, mass in zip(greedy.leaves, greedy_law) if mass)
    allowed_laws = {counting_law(rejecting, space) for space in _canonical_subspaces(rejecting, permitted_only=True)}
    if counting_law(rejecting, Subspace(2, (1, 3))) in allowed_laws:
        raise AssertionError('forbidden-reject witness unexpectedly has a permitted canonical realization')
    return (
        _witness('fixed_repeated_label', 'Two rows with label 1: canonicalization changes the fixed training-label multiset law.',
                 fixed, (1, 3), (1, 1)),
        _witness('fixed_distinct_labels', 'Distinct original row labels do not remove the fixed-label obstruction.',
                 distinct, (2, 1), (0, 1)),
        _witness('forbidden_reject', 'All permitted canonical labels fail; the mathematical witness uses a prohibited reject leaf.',
                 rejecting, (1, 3), (0, 1)),
        _witness('longest_hit_greedy', 'Longest-hit-first independence on canonical words fails despite knowing the minimum rank.',
                 greedy, greedy_rows, (11, 1, 2)),
        _witness('all_hit_closure', 'Spanning all canonical hit leaves adds mass to previously unhit leaves.',
                 greedy, greedy_rows, all_hit_rows),
        _witness('dimension_reduction', 'A four-dimensional input can have a two-generator canonical realization of the same law.',
                 PrefixCodec(4, distinct.leaves), (1, 2, 4, 8), (1, 3)),
    )


@dataclass(frozen=True, slots=True)
class StudyReport:
    schema_version: int
    assumptions: tuple[str, ...]
    maximum_ambient_width: int
    enumeration: tuple[EnumerationSummary, ...]
    pair_checks_total: int
    fixed_label_search: FixedLabelSummary
    witnesses: tuple[WitnessRecord, ...]


def run_study(max_depth: int = 4) -> StudyReport:
    _integer(max_depth, 'maximum depth')
    if max_depth > 4:
        raise ValueError('exhaustive study is bounded to ambient width four')
    summaries = tuple(summarize_width(width) for width in range(max_depth + 1))
    return StudyReport(1, (
        'Each complete binary prefix leaf has its own distinct decoded label; reject metadata does not merge labels.',
        'The first prefix coordinate is the least significant integer bit and the first printed bit.',
        'The query word is exactly uniform on the explicitly supplied GF(2) subspace.',
        'Unrestricted realization may replace the entire stored label multiset and uses enough distinct keys for its rows.',
        'Polynomial construction takes a basis of a witnessing subspace and an explicit leaf list; it does not solve inverse realizability.',
        'Forbidden stored labels are a separate constraint; a mathematical canonical witness can violate it.',
        'Enumeration counts repeat shallower trees across ambient widths; the width-four row alone has 45359 pairs.',
        'No native Ribbon distribution, privacy guarantee, general proof, or novelty follows from this finite enumeration.',
    ), max_depth, summaries, sum(summary.pairs_verified for summary in summaries),
        fixed_label_search(), counterexample_records())


def _json_value(value: object) -> object:
    if isinstance(value, Fraction):
        return {'numerator': value.numerator, 'denominator': value.denominator}
    if isinstance(value, Enum):
        return value.value
    if is_dataclass(value):
        return {field.name: _json_value(getattr(value, field.name)) for field in fields(value)}
    if isinstance(value, tuple):
        return [_json_value(item) for item in value]
    return value


def serialize_report(report: StudyReport) -> dict[str, object]:
    return _json_value(report)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-depth', type=int, choices=range(5), default=4)
    parser.add_argument('--output', type=Path, help='write deterministic JSON here; otherwise print to stdout')
    args = parser.parse_args(argv)
    payload = json.dumps(serialize_report(run_study(args.max_depth)), indent=2, sort_keys=True) + '\n'
    if args.output is None:
        print(payload, end='')
    else:
        args.output.write_text(payload, encoding='utf-8')


if __name__ == '__main__':
    main()
