"""Small independent arithmetic checks for the mathematical review.

No imports from the experiment or frozen-oracle modules. This is not a
replacement for the coordinator's declared exhaustive experiment suite.
"""

from collections import Counter
from fractions import Fraction
import json


def quadratic(word: int, pairs: int) -> int:
    return sum(
        ((word >> (2 * index)) & 1) * ((word >> (2 * index + 1)) & 1)
        for index in range(pairs)
    ) % 2


def run() -> dict:
    whole_space = []
    for pairs in range(4):
        size = 1 << (2 * pairs)
        weight = sum(quadratic(word, pairs) for word in range(size))
        whole_space.append({"pairs": pairs, "size": size, "weight": weight})
    assert [entry["weight"] for entry in whole_space] == [0, 1, 6, 28]

    # Every three-dimensional subspace in F_2^4 is the kernel of precisely
    # one nonzero binary linear functional. Thus these 15 tests are complete
    # for this particular rank, without a general subspace enumerator.
    hyperplane_weights = Counter()
    for normal in range(1, 16):
        points = [word for word in range(16) if (normal & word).bit_count() % 2 == 0]
        assert len(points) == 8
        hyperplane_weights[sum(quadratic(word, 2) for word in points)] += 1
    assert hyperplane_weights == {2: 9, 4: 6}

    first = (1 << 0) | (1 << 1)
    second = (1 << 0) | (1 << 2) | (1 << 3)
    plane = (0, first, second, first ^ second)
    plane_weight = sum(quadratic(word, 2) for word in plane)
    assert plane_weight == 3

    return {
        "scope": "Whole-space counts through six bits; all 15 four-bit hyperplanes; one stated plane",
        "whole_space": whole_space,
        "four_bit_rank_three_weight_multiplicities": dict(sorted(hyperplane_weights.items())),
        "anisotropic_plane": {"points_low_bit_first": plane, "density": str(Fraction(plane_weight, 4))},
        "imports_project_code": False,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
