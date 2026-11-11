"""Exact finite fixed-U deletion design under uniform logical-span sampling.

Every obligatory affine slot is processed separately. Geometry is reused from
codec-geometry; candidate point compression and production extensions are absent.
"""
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
import importlib.util
from itertools import combinations
from pathlib import Path
import sys

NAME = 'research_codec_geometry'
if NAME not in sys.modules:
    spec = importlib.util.spec_from_file_location(NAME, Path(__file__).resolve().parents[1] / 'codec-geometry' / 'run.py')
    module = importlib.util.module_from_spec(spec)
    sys.modules[NAME] = module
    spec.loader.exec_module(module)
geometry = sys.modules[NAME]
Leaf, PrefixCodec, Subspace = geometry.Leaf, geometry.PrefixCodec, geometry.Subspace


@dataclass(frozen=True, slots=True)
class AffineSlot:
    """Prescribed leaf and affine restriction particular + span(directions)."""
    leaf: Leaf
    particular: int
    directions: tuple[int, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.leaf, Leaf):
            raise TypeError('slot leaf must be a Leaf')
        geometry._integer(self.particular, 'particular')
        directions = tuple(self.directions)
        for direction in directions:
            geometry._integer(direction, 'direction')
        object.__setattr__(self, 'directions', geometry._rref(directions))


@dataclass(frozen=True, slots=True)
class Instance:
    codec: PrefixCodec
    required: Subspace
    slots: tuple[AffineSlot, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.codec, PrefixCodec) or not isinstance(self.required, Subspace):
            raise TypeError('instance requires a codec and a subspace')
        if self.codec.width != self.required.width:
            raise ValueError('codec and required U widths differ')
        object.__setattr__(self, 'slots', tuple(self.slots))
        for slot in self.slots:
            if not isinstance(slot, AffineSlot):
                raise TypeError('slots must be AffineSlot values')
            if slot.leaf not in self.codec.leaves:
                raise ValueError('slot label is not a leaf of the codec')
            for value in (slot.particular,) + slot.directions:
                geometry._word(value, self.codec.width)

    @property
    def choices(self) -> tuple[tuple[int, ...], ...]:
        return _choices(self)


@lru_cache(maxsize=None)
def _choices(instance: Instance) -> tuple[tuple[int, ...], ...]:
    # Enumerate only U, not the possibly much higher-rank ambient restriction.
    # AffineSlot already stores an RREF direction basis, so affine membership
    # is a polynomial-time reduction for each of at most 2**rank(U) candidates.
    points = instance.required.words
    return tuple(tuple(value for value in points
                       if _in_span(value ^ slot.particular, slot.directions) and
                       instance.codec.decode(value) == slot.leaf)
                 if slot.leaf.may_store else () for slot in instance.slots)


def _in_span(value: int, basis: tuple[int, ...]) -> bool:
    """Membership in an RREF basis with descending pivots, without expansion."""
    for row in basis:
        if value >> (row.bit_length() - 1) & 1:
            value ^= row
    return value == 0


@dataclass(frozen=True, slots=True)
class Flat:
    space: Subspace
    points: frozenset[int]
    loss: Fraction


@lru_cache(maxsize=None)
def catalog(codec: PrefixCodec, required: Subspace) -> tuple[Flat, ...]:
    """All subspaces of supplied U, embedded from rank-dimensional coordinates."""
    if codec.width != required.width:
        raise ValueError('codec and subspace widths differ')
    baseline = geometry.rank_law(codec, required)
    flats = []
    for coordinate in geometry.all_subspaces(required.rank):
        space = Subspace(required.width, tuple(geometry._encode(row, required.basis)
                                               for row in coordinate.basis))
        law = geometry.rank_law(codec, space)
        loss = sum(abs(a - b) for a, b in zip(baseline, law)) / 2
        flats.append(Flat(space, frozenset(space.words), loss))
    return tuple(flats)


@dataclass(frozen=True, slots=True)
class LossResult:
    value: Fraction
    space: Subspace
    deleted: tuple[int, ...]
    examined: int


def _budget(budget: int, size: int) -> int:
    geometry._integer(budget, 'budget')
    return min(budget, size)


def _store(instance: Instance, rows) -> tuple[int, ...]:
    rows = tuple(rows)
    if len(rows) != len(instance.slots):
        raise ValueError('one representative is required per indexed slot')
    for row, choices in zip(rows, instance.choices):
        geometry._word(row, instance.codec.width)
        if row not in choices:
            raise ValueError('representative violates slot restriction')
    if Subspace(instance.codec.width, rows) != instance.required:
        raise ValueError('representatives must span exactly required U')
    return rows


def direct_loss(instance: Instance, rows, budget: int) -> LossResult:
    """Exact indexed deletion enumeration; repeated values remain distinct."""
    rows = _store(instance, rows)
    budget = _budget(budget, len(rows))
    baseline = geometry.counting_law(instance.codec, instance.required)
    best = LossResult(Fraction(-1), instance.required, (), 0)
    examined = 0
    for size in range(budget + 1):
        for deleted in combinations(range(len(rows)), size):
            examined += 1
            space = Subspace(instance.codec.width, tuple(row for i, row in enumerate(rows) if i not in deleted))
            law = geometry.counting_law(instance.codec, space)
            loss = sum(abs(a - b) for a, b in zip(baseline, law)) / 2
            if loss > best.value:
                best = LossResult(loss, space, deleted, 0)
    return LossResult(best.value, best.space, best.deleted, examined)


def _flat_search(instance: Instance, rows: tuple[int, ...], budget: int,
                 flats: tuple[Flat, ...]) -> LossResult:
    best = LossResult(Fraction(-1), instance.required, (), 0)
    for flat in flats:
        deleted = tuple(i for i, row in enumerate(rows) if row not in flat.points)
        if len(deleted) <= budget and flat.loss > best.value:
            survivor = Subspace(instance.codec.width, tuple(row for i, row in enumerate(rows) if i not in deleted))
            best = LossResult(flat.loss, survivor, deleted, 0)
    return LossResult(best.value, best.space, best.deleted, len(flats))


def realized_flat_loss(instance: Instance, rows, budget: int) -> LossResult:
    """Search spans generated by subsets of stored rows, deduplicating flats."""
    rows = _store(instance, rows)
    budget = _budget(budget, len(rows))
    spaces = {Subspace(instance.codec.width, ())}
    for row in rows:
        spaces |= {Subspace(instance.codec.width, space.basis + (row,)) for space in tuple(spaces)}
    flats = tuple(flat for flat in catalog(instance.codec, instance.required) if flat.space in spaces)
    return _flat_search(instance, rows, budget, flats)


def occupancy_loss(instance: Instance, rows, budget: int) -> LossResult:
    """Maximize loss(W) over every W<=U with at most budget rows outside W."""
    rows = _store(instance, rows)
    return _flat_search(instance, rows, _budget(budget, len(rows)), catalog(instance.codec, instance.required))


def maximal_bad_spaces(instance: Instance, threshold: Fraction) -> tuple[Subspace, ...]:
    if isinstance(threshold, bool) or not isinstance(threshold, (int, Fraction)):
        raise TypeError('threshold must be an exact Fraction or integer')
    if threshold < 0:
        raise ValueError('threshold must be nonnegative')
    bad = tuple(flat for flat in catalog(instance.codec, instance.required) if flat.loss > threshold)
    return tuple(flat.space for flat in bad if not any(flat.points < other.points for other in bad))


def threshold_holds(instance: Instance, rows, budget: int, threshold: Fraction) -> bool:
    rows = _store(instance, rows)
    budget = _budget(budget, len(rows))
    return all(sum(row not in space.words for row in rows) >= budget + 1
               for space in maximal_bad_spaces(instance, threshold))


@dataclass(frozen=True, slots=True)
class OptimizationResult:
    value: Fraction | None
    rows: tuple[int, ...] | None
    state_counts: tuple[int, ...]
    transitions: int
    terminal_states: int


def optimize(instance: Instance, budget: int) -> OptimizationResult:
    """Exact nonzero-vector multiplicity DP capped at budget+1.

    There are at most (budget+2)**(2**rank(U)-1) states per layer.
    One legal indexed history is retained per state; zeros affect neither
    outside counts nor spanning and need no multiplicity coordinate.
    """
    budget = _budget(budget, len(instance.slots))
    points = tuple(point for point in instance.required.words if point)
    index = {point: i for i, point in enumerate(points)}
    states = {(0,) * len(points): ()}
    counts = [1]
    transitions = 0
    for choices in instance.choices:
        following = {}
        for state, rows in states.items():
            for point in choices:
                transitions += 1
                updated = list(state)
                if point:
                    coordinate = index[point]
                    updated[coordinate] = min(updated[coordinate] + 1, budget + 1)
                key, history = tuple(updated), rows + (point,)
                if key not in following or history < following[key]:
                    following[key] = history
        states = following
        counts.append(len(states))
    flats = catalog(instance.codec, instance.required)
    # Incidence is independent of DP state. Descending losses let the first
    # attainable flat score the state without scanning the remaining catalog.
    scoring = tuple((flat.loss, tuple(i for i, point in enumerate(points) if point not in flat.points))
                    for flat in sorted(flats, key=lambda flat: flat.loss, reverse=True))
    best_value, best_rows = None, None
    terminal = 0
    for state, rows in states.items():
        occupied = tuple(point for point, count in zip(points, state) if count)
        if Subspace(instance.codec.width, occupied) != instance.required:
            continue
        terminal += 1
        value = next(loss for loss, outside in scoring if sum(state[i] for i in outside) <= budget)
        if best_value is None or (value, rows) < (best_value, best_rows):
            best_value, best_rows = value, rows
    return OptimizationResult(best_value, best_rows, tuple(counts), transitions, terminal)
