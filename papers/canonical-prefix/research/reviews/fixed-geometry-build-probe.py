#!/usr/bin/env python3
"""Independent build/linear-system check; never queries the nonmember universe."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
OLD = ROOT / "research/experiments/native-law-deletion"


def load_old_adapter():
    name = "prior_native_adapter_for_fixed_geometry_build_probe"
    spec = importlib.util.spec_from_file_location(name, OLD / "native.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def solve(equations, cells):
    """Full-width integer Gaussian elimination, independent of band code."""
    pivots = {}
    for coefficients, value in equations:
        while coefficients:
            column = (coefficients & -coefficients).bit_length() - 1
            if column not in pivots:
                pivots[column] = (coefficients, value)
                break
            row, rhs = pivots[column]
            coefficients ^= row
            value ^= rhs
        else:
            assert value == 0, "inconsistent system"
    words = [0] * cells
    for column in sorted(pivots, reverse=True):
        row, value = pivots[column]
        row ^= 1 << column
        while row:
            following = (row & -row).bit_length() - 1
            value ^= words[following]
            row &= row - 1
        words[column] = value
    return words, set(pivots)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run():
    adapter = load_old_adapter()
    probe = adapter.Probe(adapter.ensure_probe())
    prior_bytes = (OLD / "results.json").read_bytes()
    prior = json.loads(prior_bytes)
    configs = [c for c in prior["configurations"] if c["family"] == "long"]
    originals = {
        r["config"]: r["artifact_sha256"]
        for r in prior["records"] if r["success"] and not r["deleted_indices"]
    }
    records = []
    fixture_records = []
    for config in configs:
        pairs = tuple((bytes.fromhex(k), v) for k, v in config["pairs"])
        keys = tuple(k for k, _ in pairs)
        actual_seed, specs = probe.rows(keys, seed=config["seed"], rows=192)
        equations = [(c << s, v) for (s, c), (_, v) in zip(specs, pairs)]
        expected, pivots = solve(equations, 192)
        baseline = probe.build(pairs, seed=config["seed"], epsilon=2)
        assert baseline.success and baseline.attempts == 1
        artifact = baseline.artifact
        assert artifact.seed == actual_seed and artifact.rows == 192
        assert list(artifact.words) == expected
        assert digest(artifact.serialize()) == originals[config["id"]]
        fixture_records.append({
            "config": config["id"], "requested_seed": config["seed"],
            "actual_seed": actual_seed, "coefficient_rank": len(pivots),
            "original_pivots": sorted(pivots),
            "original_artifact_sha256": digest(artifact.serialize()),
        })
        for deleted in range(len(pairs)):
            surviving = tuple(p for i, p in enumerate(pairs) if i != deleted)
            epsilon = (192 - len(surviving) + 0.5) / len(surviving)
            built = probe.build(surviving, seed=config["seed"], epsilon=epsilon)
            assert built.success and built.attempts == 1
            rebuilt = built.artifact
            assert rebuilt.rows == 192 and rebuilt.seed == actual_seed
            expected_after, after_pivots = solve(
                [e for i, e in enumerate(equations) if i != deleted], 192
            )
            assert list(rebuilt.words) == expected_after
            assert after_pivots <= pivots
            freed = pivots - after_pivots
            assert len(freed) <= 1
            allowed = {0} | {artifact.words[p] for p in freed}
            changes = [a ^ b for a, b in zip(artifact.words, rebuilt.words)]
            assert set(changes) <= allowed
            if not freed:
                assert not any(changes)
            records.append({
                "config": config["id"], "deleted_index": deleted,
                "epsilon": epsilon, "rows": rebuilt.rows,
                "actual_seed": rebuilt.seed, "attempts": built.attempts,
                "coefficient_rank": len(after_pivots),
                "freed_pivots": sorted(freed),
                "freed_original_words": [artifact.words[p] for p in sorted(freed)],
                "difference_words": sorted(set(changes)),
                "changed_cell_count": sum(v != 0 for v in changes),
                "artifact_sha256": digest(rebuilt.serialize()),
                "independent_full_width_solution_matches": True,
            })
    source_paths = [
        Path(__file__).resolve(), OLD / "native.py", OLD / "native_probe.cpp",
        ROOT / "papers/codec-controlled-retrieval/artifact/include/lapidary/retrieval/ribbon_retrieval.hpp",
    ]
    return {
        "scope": "Genuine fixed-192 builds, independent full-width coefficient solves; no nonmember output laws inspected.",
        "prior_result_sha256": digest(prior_bytes),
        "source_sha256": {
            str(p.relative_to(ROOT)): digest(p.read_bytes()) for p in source_paths
        },
        "fixtures": fixture_records, "records": records,
        "summary": {
            "originals_verified": len(fixture_records),
            "deletion_rebuilds_verified": len(records),
            "first_attempt_shared_mapper_all": True,
            "difference_word_rank_at_most_one_all": True,
            "unchanged_word_vectors": sum(r["changed_cell_count"] == 0 for r in records),
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print(json.dumps(result["summary"]))
