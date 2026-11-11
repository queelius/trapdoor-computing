"""Nearest-codeword reduction for a prescribed prefix-projection/rank family.

This does not establish hardness of unrestricted approximation. Candidates are
exactly k-dimensional graphs (x, h dot x) with full first-k projection.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
import importlib.util
from pathlib import Path
import sys


def _inverse():
    name = 'research_inverse_prefix'
    if name not in sys.modules:
        path = Path(__file__).with_name('inverse.py')
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


inverse = _inverse()


@dataclass(frozen=True, slots=True)
class ApproximationInstance:
    codec: inverse.geometry.PrefixCodec
    masses: tuple[Fraction, ...]
    input_rank: int
    scale: Fraction
    offset: Fraction
    aggregation_denominator: int


def embed_nearest_codeword(width: int, contexts: tuple[int, ...], target: tuple[int, ...]) -> ApproximationInstance:
    """Columns of a binary generator and target bits become a complete trie.

    Repeated and zero columns are allowed. Aggregated target biases preserve the
    original Hamming objective up to the returned positive affine transform.
    """
    if isinstance(width, bool) or not isinstance(width, int):
        raise TypeError('width must be an integer')
    if width < 0:
        raise ValueError('width must be nonnegative')
    contexts, target = tuple(contexts), tuple(target)
    if not contexts or len(contexts) != len(target):
        raise ValueError('nonempty matrix columns and matching target required')
    if any(isinstance(x, bool) or not isinstance(x, int) for x in contexts + target):
        raise TypeError('contexts and target must be integers')
    if any(x < 0 or x >= 1 << width for x in contexts) or any(b not in (0, 1) for b in target):
        raise ValueError('matrix column or target bit out of range')
    count = len(contexts)
    denominator = 1 << (count - 1).bit_length()
    bias = Counter()
    for p, b in zip(contexts, target):
        bias[p] += 1 if b == 0 else -1
    leaves, masses = [], []
    stack = [(0, 0, tuple(sorted(bias)))]
    while stack:
        depth, prefix, active = stack.pop()
        if not active:
            leaves.append(inverse.geometry.Leaf(prefix, depth))
            masses.append(Fraction(1, 1 << depth))
        elif depth == width:
            for bit in (0, 1):
                leaves.append(inverse.geometry.Leaf(prefix | (bit << width), width + 1))
                masses.append(Fraction(denominator + (1 - 2 * bit) * bias[prefix],
                                       (1 << (width + 1)) * denominator))
        else:
            for bit in (1, 0):
                child = prefix | (bit << depth)
                stack.append((depth + 1, child, tuple(p for p in active if p >> depth & 1 == bit)))
    codec = inverse.geometry.PrefixCodec(width + 1, tuple(leaves))
    return ApproximationInstance(codec, tuple(masses), width,
        Fraction(1, (1 << width) * denominator),
        Fraction(len(bias) * denominator - count, (1 << (width + 1)) * denominator), denominator)
