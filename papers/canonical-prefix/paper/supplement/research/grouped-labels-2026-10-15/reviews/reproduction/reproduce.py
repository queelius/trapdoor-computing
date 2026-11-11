"""Independent exact finite checks; standard-library implementation only.

Run ``python3 reproduce.py`` to write deterministic JSON and JSON Lines results.
No repository experiment, inverse, geometry, or other implementation is imported.
"""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
from itertools import combinations, product
import json
from pathlib import Path


def generated_support(generators):
    """Generate a linear support by doubling with each new generator."""
    support = {0}
    for vector in generators:
        support.update(tuple(word ^ vector for word in support))
    return tuple(sorted(support))


def all_subspaces(width):
    """Enumerate supports by extension and deduplication, without row reduction."""
    known = {(0,)}
    frontier = {(0,)}
    while frontier:
        following = set()
        for support in frontier:
            for vector in range(1, 1 << width):
                if vector not in support:
                    extension = tuple(sorted((*support, *(word ^ vector for word in support))))
                    following.add(extension)
        known.update(following)
        frontier = following
    return tuple(sorted(known, key=lambda support: (len(support), support)))


def linear_obstruction(support):
    """Return a checkable obstruction to being a homogeneous linear support."""
    words = frozenset(support)
    if 0 not in words:
        return ("missing_zero",)
    for first in sorted(words):
        for second in sorted(words):
            if first ^ second not in words:
                return "xor", first, second, first ^ second
    return None


def quadratic_label(word, pairs):
    """Evaluate adjacent products directly, with low-order coordinate first."""
    value = 0
    for pair in range(pairs):
        value ^= ((word >> (2 * pair)) & 1) & ((word >> (2 * pair + 1)) & 1)
    return value


def exact_probability(support, one_points):
    return Fraction(sum(word in one_points for word in support), len(support))


def proper_four_colorings(vertex_count, edges):
    """Count all 4**n assignments by testing edge endpoint inequality only."""
    count = 0
    witness = None
    for colors in product(range(4), repeat=vertex_count):
        if all(colors[first] != colors[second] for first, second in edges):
            count += 1
            if witness is None:
                witness = colors
    return count, witness


def refinement_supports(width, rank, one_points, target):
    """Enumerate every full-depth support of the desired size and label counts."""
    size = 1 << rank
    required_ones = target * size
    if required_ones.denominator != 1:
        return
    ones = sorted(one_points)
    zeros = sorted(set(range(1 << width)) - one_points)
    for chosen_ones in combinations(ones, required_ones.numerator):
        for chosen_zeros in combinations(zeros, size - required_ones.numerator):
            yield tuple(sorted((*chosen_ones, *chosen_zeros)))


def law_spectrum(spaces, one_points):
    """Compute observed laws and rank multiplicities by exact point counting."""
    histogram = defaultdict(Counter)
    for support in spaces:
        histogram[exact_probability(support, one_points)][len(support).bit_length() - 1] += 1
    return dict(histogram)


def support_mask(support):
    return sum(1 << word for word in support)


def spectrum_records(histogram):
    return [{"probability": [probability.numerator, probability.denominator],
             "minimum_rank": min(by_rank),
             "counts_by_rank": [[rank, by_rank[rank]] for rank in sorted(by_rank)]}
            for probability, by_rank in sorted(histogram.items())]


def sparse_checks(spaces_by_width):
    records = []
    mismatches = []
    statistics = Counter()
    negative_targets = []
    for width in range(1, 4):
        spaces = spaces_by_width[width]
        for subset in range(1 << ((1 << width) - 1)):
            forbidden = {word for word in range(1, 1 << width)
                         if subset >> (word - 1) & 1}
            one_points = set(range(1, 1 << width)) - forbidden
            histogram = law_spectrum(spaces, one_points)
            targets = []
            statistics["instances"] += 1
            statistics["source_laws"] += len(spaces)
            for rank in range(1, width + 1):
                target = 1 - Fraction(1, 1 << rank)
                matching = [i for i, support in enumerate(spaces)
                            if exact_probability(support, one_points) == target]
                avoiding = [i for i, support in enumerate(spaces)
                            if len(support) == 1 << rank and not forbidden.intersection(support)]
                minimum = min((len(spaces[i]).bit_length() - 1 for i in matching), default=None)
                statistics["targets"] += 1
                statistics["source_target_comparisons"] += len(spaces)
                statistics["feasible_targets"] += bool(matching)
                statistics["higher_rank_realizations"] += sum(len(spaces[i]) > 1 << rank
                                                               for i in matching)
                if not matching:
                    negative_targets.append([width, support_mask(forbidden), rank])
                if bool(matching) != bool(avoiding) or (matching and minimum != rank):
                    mismatches.append({"family": "sparse", "width": width,
                                       "forbidden_mask": support_mask(forbidden), "k": rank})
                refinements = []
                for source_rank in range(rank, width + 1):
                    accepted = []
                    rejections = Counter()
                    total = 0
                    for candidate in refinement_supports(width, source_rank, one_points, target):
                        total += 1
                        obstruction = linear_obstruction(candidate)
                        if obstruction is None:
                            accepted.append(support_mask(candidate))
                        else:
                            rejections[obstruction[0]] += 1
                    expected = sorted(support_mask(spaces[i]) for i in matching
                                      if len(spaces[i]) == 1 << source_rank)
                    if sorted(accepted) != expected:
                        mismatches.append({"family": "sparse_refinement", "width": width,
                                           "forbidden_mask": support_mask(forbidden), "k": rank,
                                           "source_rank": source_rank})
                    statistics["refinement_candidates"] += total
                    statistics["linear_refinement_candidates"] += len(accepted)
                    statistics["refinement_missing_zero"] += rejections["missing_zero"]
                    statistics["refinement_xor_failure"] += rejections["xor"]
                    refinements.append({"rank": source_rank, "candidates": total,
                                        "missing_zero": rejections["missing_zero"],
                                        "xor_failure": rejections["xor"],
                                        "linear_support_masks": sorted(accepted)})
                targets.append({"k": rank, "probability": [target.numerator, target.denominator],
                                "minimum_rank": minimum, "matching_source_indices": matching,
                                "avoiding_source_indices": avoiding, "refinements": refinements})
            records.append({"width": width, "forbidden_mask": support_mask(forbidden),
                            "one_counts_by_source": [sum(word in one_points for word in support)
                                                     for support in spaces],
                            "spectrum": spectrum_records(histogram), "targets": targets})
    return records, {**statistics, "negative_targets": negative_targets}, mismatches


def graph_checks(spaces):
    vertices = 5
    all_edges = tuple(combinations(range(vertices), 2))
    records = []
    mismatches = []
    negative_graph_masks = []
    for edge_mask in range(1 << len(all_edges)):
        edges = tuple(edge for index, edge in enumerate(all_edges) if edge_mask >> index & 1)
        forbidden = {(1 << first) | (1 << second) for first, second in edges}
        one_points = set(range(1, 1 << vertices)) - forbidden
        histogram = law_spectrum(spaces, one_points)
        target = Fraction(7, 8)
        matching = [i for i, support in enumerate(spaces)
                    if exact_probability(support, one_points) == target]
        avoiding = [i for i, support in enumerate(spaces)
                    if len(support) == 8 and not forbidden.intersection(support)]
        minimum = min((len(spaces[i]).bit_length() - 1 for i in matching), default=None)
        coloring_count, coloring_witness = proper_four_colorings(vertices, edges)
        if bool(matching) != bool(coloring_count) or bool(matching) != bool(avoiding):
            mismatches.append({"family": "graphs", "edge_mask": edge_mask})
        if matching and minimum != 3:
            mismatches.append({"family": "graph_minimum", "edge_mask": edge_mask})
        if not matching:
            negative_graph_masks.append(edge_mask)
        records.append({"edge_mask": edge_mask, "forbidden_mask": support_mask(forbidden),
                        "one_counts_by_source": [sum(word in one_points for word in support)
                                                 for support in spaces],
                        "spectrum": spectrum_records(histogram),
                        "minimum_rank_at_7_over_8": minimum,
                        "matching_source_indices": matching, "avoiding_source_indices": avoiding,
                        "proper_four_colorings": coloring_count,
                        "coloring_witness": coloring_witness})
    summary = {"instances": len(records), "subspaces_per_graph": len(spaces),
               "source_laws": len(records) * len(spaces),
               "color_assignments_examined": len(records) * 4 ** vertices,
               "edge_order": [list(edge) for edge in all_edges],
               "negative_graph_masks": negative_graph_masks}
    return records, summary, mismatches


def quadratic_checks(spaces_by_width):
    records = []
    spectra = {}
    minimum_ranks = {}
    for pairs in range(3):
        spaces = spaces_by_width[2 * pairs]
        one_points = {word for word in range(1 << (2 * pairs)) if quadratic_label(word, pairs)}
        histogram = law_spectrum(spaces, one_points)
        spectra[str(pairs)] = spectrum_records(histogram)
        minimum_ranks[str(pairs)] = [[probability.numerator, probability.denominator, min(by_rank)]
                                     for probability, by_rank in sorted(histogram.items())]
        for index, support in enumerate(spaces):
            probability = exact_probability(support, one_points)
            records.append({"m": pairs, "source_index": index, "support_mask": support_mask(support),
                            "rank": len(support).bit_length() - 1,
                            "one_count": sum(word in one_points for word in support),
                            "probability": [probability.numerator, probability.denominator]})
    return records, {"subspaces": len(records), "spectra": spectra, "minimum_ranks": minimum_ranks}


def quadratic_refinement_checks():
    one_points = {word for word in range(16) if quadratic_label(word, 2)}
    records = []
    counts = Counter({"candidates": 0, "missing_zero": 0, "xor_failure": 0, "linear": 0})
    for support in refinement_supports(4, 3, one_points, Fraction(3, 8)):
        obstruction = linear_obstruction(support)
        counts["candidates"] += 1
        if obstruction is None:
            counts["linear"] += 1
        elif obstruction[0] == "missing_zero":
            counts["missing_zero"] += 1
        else:
            counts["xor_failure"] += 1
        records.append({"support_mask": support_mask(support), "obstruction": obstruction})
    return records, dict(counts)


def selected_m3_checks():
    """Check explicit generators only; never enumerate width-six subspaces."""
    witnesses = [("zero", (), Fraction(0)), ("balanced", (3,), Fraction(1, 2))]
    for pairs in range(1, 4):
        witnesses.append((f"lower_{pairs}", tuple(1 << bit for bit in range(2 * pairs)),
                          Fraction(1, 2) - Fraction(1, 1 << (pairs + 1))))
    for pairs in range(1, 3):
        generators = (3, 13, *(1 << bit for bit in range(4, 2 * (pairs + 1))))
        witnesses.append((f"upper_{pairs}", generators,
                          Fraction(1, 2) + Fraction(1, 1 << (pairs + 1))))
    one_points = {word for word in range(64) if quadratic_label(word, 3)}
    records = []
    mismatches = []
    for name, generators, target in witnesses:
        support = generated_support(generators)
        actual = exact_probability(support, one_points)
        if actual != target or len(support) != 1 << len(generators):
            mismatches.append({"family": "selected_m3", "witness": name})
        records.append({"name": name, "generators": list(generators),
                        "support_mask": support_mask(support),
                        "rank": len(support).bit_length() - 1,
                        "probability": [actual.numerator, actual.denominator],
                        "expected_probability": [target.numerator, target.denominator]})
    return records, {"witnesses": len(records), "subspace_enumeration_at_width_six": False}, mismatches


def write_records(path, records):
    digest = hashlib.sha256()
    with path.open("wb") as stream:
        for record in records:
            line = (json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
            stream.write(line)
            digest.update(line)
    return {"path": path.name, "records": len(records), "sha256": digest.hexdigest(),
            "bytes": path.stat().st_size}


def run_checks(output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    spaces = {width: all_subspaces(width) for width in range(6)}
    catalog = [{"width": width, "source_index": index, "rank": len(support).bit_length() - 1,
                "support_mask": support_mask(support)}
               for width, sources in spaces.items() for index, support in enumerate(sources)]
    sparse, sparse_summary, sparse_mismatches = sparse_checks(spaces)
    graphs, graph_summary, graph_mismatches = graph_checks(spaces[5])
    quadratic, quadratic_summary = quadratic_checks(spaces)
    refinements, refinement_summary = quadratic_refinement_checks()
    witnesses, witness_summary, witness_mismatches = selected_m3_checks()
    groups = [("subspaces", catalog), ("sparse", sparse), ("graphs", graphs),
              ("quadratic", quadratic), ("quadratic-refinements", refinements),
              ("selected-m3", witnesses)]
    artifacts = [write_records(output_dir / f"{name}.jsonl", records) for name, records in groups]
    mismatches = sparse_mismatches + graph_mismatches + witness_mismatches
    summary = {
        "schema_version": 1,
        "method": "Exact support-extension subspace enumeration; independent XOR support closure; exhaustive color assignments.",
        "model": {"field": "GF(2)", "source": "uniform linear subspace including zero",
                  "affine_sources": False, "probabilities": "exact fractions as [numerator, denominator]",
                  "coordinate_order": "low bit first", "support_mask": "bit x equals 1 precisely when word x is present"},
        "implementation_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "subspaces_by_width": {str(width): len(sources) for width, sources in spaces.items()},
        "sparse": sparse_summary, "graphs": graph_summary, "quadratic": quadratic_summary,
        "quadratic_refinements": refinement_summary, "selected_m3": witness_summary,
        "mismatch_count": len(mismatches), "mismatches": mismatches, "artifacts": artifacts,
        "limits": ["Finite checks are not proofs of general statements.",
                   "No new or frozen inverse, geometry, or experiment implementation is imported or invoked.",
                   "No prefix-tree cylinder evaluator is reproduced; full-depth refinements are checked directly as supports.",
                   "Width-six checks are explicit witnesses only; no completeness or minimum-rank enumeration there."]}
    (output_dir / "summary.json").write_text(json.dumps(summary, sort_keys=True, indent=2) + "\n")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("results"))
    args = parser.parse_args()
    summary = run_checks(args.output)
    print(json.dumps({"output": str(args.output), "mismatch_count": summary["mismatch_count"],
                      "sparse_targets": summary["sparse"]["targets"],
                      "graphs": summary["graphs"]["instances"],
                      "quadratic_refinements": summary["quadratic_refinements"]["candidates"]}, sort_keys=True))
    return 1 if summary["mismatch_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
