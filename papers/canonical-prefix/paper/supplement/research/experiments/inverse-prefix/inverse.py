"""Exact inverse synthesis for distinct leaves of an explicit binary prefix tree.

Input law is rational and exact; source is uniform on a linear subspace.
First prefix coordinate is the low bit. This study does not preserve fixed
training labels or promise any native retrieval distribution.
"""
import argparse
from collections import defaultdict
from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
import sys
from typing import Sequence


def _geometry():
    name = 'research_codec_geometry'
    if name not in sys.modules:
        path = Path(__file__).resolve().parents[1] / 'codec-geometry' / 'run.py'
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


geometry = _geometry()


class FailureKind(Enum):
    LEAF_MASS = 'leaf_mass'
    UNBALANCED_SPLIT = 'unbalanced_split'
    MIXED_SPLITS = 'mixed_splits'
    LINEAR_CONFLICT = 'linear_conflict'


class StepKind(Enum):
    FRESH = 'fresh'
    LINEAR = 'linear'


@dataclass(frozen=True, slots=True)
class Obstruction:
    kind: FailureKind
    depth: int
    prefixes: tuple[int, ...]
    equations: tuple[tuple[int, int], ...] = ()


@dataclass(frozen=True, slots=True)
class LevelStep:
    depth: int
    kind: StepKind
    coefficient: int | None
    rank: int


@dataclass(frozen=True, slots=True)
class Realization:
    space: geometry.Subspace
    steps: tuple[LevelStep, ...]


def _linear_solution(equations: tuple[tuple[int, int], ...]):
    """Return one ambient linear form or an XOR certificate 0=1."""
    rows = {}
    for index, (row, rhs) in enumerate(equations):
        certificate = 1 << index
        while row:
            pivot = row.bit_length() - 1
            if pivot not in rows:
                rows[pivot] = row, rhs, certificate
                break
            previous, value, ancestry = rows[pivot]
            row ^= previous
            rhs ^= value
            certificate ^= ancestry
        else:
            if rhs:
                return None, tuple(eq for i, eq in enumerate(equations) if certificate >> i & 1)
    solution = 0
    for pivot in sorted(rows):
        row, rhs, _ = rows[pivot]
        if (row & solution).bit_count() % 2 != rhs:
            solution ^= 1 << pivot
    return solution, ()


def synthesize(codec: geometry.PrefixCodec, masses: Sequence[Fraction | int]) -> Realization | Obstruction:
    """Decide and construct a minimum-rank witness; never enumerate its support.

    Fractions/integers are required, so floats cannot silently become a different
    exact problem. Invalid distributions raise; valid but unrealizable ones
    return a typed obstruction. Allowed-generator metadata is not a constraint
    in this free-generator source problem.
    """
    if not isinstance(codec, geometry.PrefixCodec):
        raise TypeError('codec must be a PrefixCodec')
    masses = tuple(masses)
    if len(masses) != len(codec.leaves):
        raise ValueError('one mass is required for each distinct leaf')
    if any(isinstance(q, bool) or not isinstance(q, (int, Fraction)) for q in masses):
        raise TypeError('masses must be exact fractions or integers')
    masses = tuple(Fraction(q) for q in masses)
    if any(q < 0 for q in masses) or sum(masses) != 1:
        raise ValueError('masses must be nonnegative and sum to one')
    for leaf, q in zip(codec.leaves, masses):
        if q and (q.numerator != 1 or q.denominator & (q.denominator - 1)
                  or q.denominator.bit_length() - 1 > leaf.length):
            return Obstruction(FailureKind.LEAF_MASS, leaf.length, (leaf.prefix,))

    mass = defaultdict(Fraction)
    internal = defaultdict(set)
    for leaf, q in zip(codec.leaves, masses):
        for depth in range(leaf.length + 1):
            prefix = leaf.prefix & ((1 << depth) - 1)
            mass[depth, prefix] += q
            if depth < leaf.length:
                internal[depth].add(prefix)

    basis = []
    steps = []
    for depth in range(max(leaf.length for leaf in codec.leaves)):
        active = sorted(p for p in internal[depth] if mass[depth, p])
        if not active:
            break
        kinds = []
        equations = []
        for prefix in active:
            parent = mass[depth, prefix]
            zero = mass[depth + 1, prefix]
            one = mass[depth + 1, prefix | (1 << depth)]
            if zero == one == parent / 2:
                kinds.append(StepKind.FRESH)
            elif zero == parent and one == 0:
                kinds.append(StepKind.LINEAR)
                equations.append((prefix, 0))
            elif one == parent and zero == 0:
                kinds.append(StepKind.LINEAR)
                equations.append((prefix, 1))
            else:
                return Obstruction(FailureKind.UNBALANCED_SPLIT, depth + 1, (prefix,))
        if len(set(kinds)) != 1:
            return Obstruction(FailureKind.MIXED_SPLITS, depth + 1, tuple(active))
        kind = kinds[0]
        if kind is StepKind.FRESH:
            coefficient = None
            basis.append(1 << depth)
        else:
            coefficient, conflict = _linear_solution(tuple(equations))
            if coefficient is None:
                return Obstruction(FailureKind.LINEAR_CONFLICT, depth + 1, tuple(active), conflict)
            basis = [row | (((row & coefficient).bit_count() % 2) << depth) for row in basis]
        steps.append(LevelStep(depth + 1, kind, coefficient, len(basis)))
    return Realization(geometry.Subspace(codec.width, tuple(basis)), tuple(steps))


def json_value(value):
    if is_dataclass(value):
        return {f.name: json_value(getattr(value, f.name)) for f in fields(value)}
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, (tuple, list)):
        return [json_value(x) for x in value]
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args(argv)
    data = json.loads(args.input.read_text())
    if not isinstance(data, dict) or not {'width', 'leaves', 'masses'} <= data.keys():
        raise ValueError('request must be an object containing width, leaves, and masses')
    if not isinstance(data['leaves'], list) or not isinstance(data['masses'], list):
        raise ValueError('leaves and masses must be arrays')
    if any(not isinstance(s, str) or any(bit not in '01' for bit in s) for s in data['leaves']):
        raise ValueError('leaves must be binary strings')
    if any(not isinstance(pair, list) or len(pair) != 2
           or any(isinstance(x, bool) or not isinstance(x, int) for x in pair)
           for pair in data['masses']):
        raise ValueError('each mass must be an integer numerator/denominator pair')
    leaves = tuple(geometry.Leaf(int(s[::-1], 2) if s else 0, len(s)) for s in data['leaves'])
    codec = geometry.PrefixCodec(data['width'], leaves)
    result = synthesize(codec, tuple(Fraction(*pair) for pair in data['masses']))
    payload = json_value(result)
    payload['status'] = 'realizable' if isinstance(result, Realization) else 'impossible'
    args.output.write_text(json.dumps(payload, indent=2) + '\n')


if __name__ == '__main__':
    main()
