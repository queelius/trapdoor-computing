"""Independent finite allocation reproduction: only stdlib and frozen inputs.

Never imports experiment implementation. Raw words implement the immutable
FNV/SplitMix snapshots directly. Each exact oracle uses Python integer bitsets
and integer Bayes scores over every ordered pair, including equal indices.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import random
import struct
import time

ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "research/experiments/construction-aware-allocation"
MASK64 = (1 << 64) - 1
COUNT = 4096
ALL_KEYS = (1 << COUNT) - 1
SCENARIOS = (("balanced", Fraction(1, 2), (1, 1)),
             ("skew-query", Fraction(3, 4), (1, 1)),
             ("reversed-training", Fraction(3, 4), (1, 3)))
PINNED = {"hash_map.hpp": "dca73889f2ffeb56a75b1850b3b5d963e8c1c64c5e6e2e8c51c74b30b10329e1",
          "hash.hpp": "e85b4a9a3cadcbb19ab32ef1efa352cbcf4960765d4717bfdee9a77678d10981"}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def remix(word):
    word = ((word ^ (word >> 30)) * 0xbf58476d1ce4e5b9) & MASK64
    word = ((word ^ (word >> 27)) * 0x94d049bb133111eb) & MASK64
    return word ^ (word >> 31)


def hash_bytes(data, seed):
    for byte in data:
        seed = ((seed ^ byte) * 0x100000001b3) & MASK64
    return remix(seed)


def bases(keys):
    return [hash_bytes(key.to_bytes(8, "big"), 14695981039346656037).to_bytes(8, "big")
            for key in keys]


def words(base_keys, seeds):
    ordinary, biased = [], []
    for seed in seeds:
        mixed = [hash_bytes(base, seed) for base in base_keys]
        ordinary.append(bytes(value & 255 for value in mixed))
        biased.append(bytes((value & 127) if value & 256 else (value & 255)
                            for value in mixed))
    return {"unbiased": ordinary, "biased": biased}


def success_indices(training, counts, k):
    split = counts[0]
    size = sum(counts)
    return [index for index, row in enumerate(training)
            if all(value < k for value in row[:split])
            and all(value >= k for value in row[split:size])]


def cumulative_bitsets(query_rows):
    result = [[] for _ in range(256)]
    for row in query_rows:
        buckets = [0] * 256
        for position, value in enumerate(row):
            buckets[value] |= 1 << position
        cumulative = 0
        for k in range(1, 256):
            cumulative |= buckets[k-1]
            result[k].append(cumulative)
    return result


def fraction_json(value):
    return {"numerator": value.numerator, "denominator": value.denominator}


def exact_oracle(zero_sets, successful, p):
    q = len(successful)
    if not q:
        return {"mean_fixed_pair_accuracy": None, "pooled_accuracy": None,
                "ensemble_counts": None, "ordered_seed_pairs": 0}
    bitsets = [zero_sets[index] for index in successful]
    ones = [ALL_KEYS ^ value for value in bitsets]
    population = [value.bit_count() for value in bitsets]
    p_count = p.numerator * COUNT // p.denominator
    assert Fraction(p_count, COUNT) == p
    score = 0
    counts = [0, 0, 0, 0]
    likelihood_score = 0
    for i, left in enumerate(bitsets):
        for j in range(i, q):
            multiplicity = 1 if i == j else 2
            n00 = (left & bitsets[j]).bit_count()
            n11 = (ones[i] & ones[j]).bit_count()
            n01 = population[i] - n00
            n10 = population[j] - n00
            assert n00 + n01 + n10 + n11 == COUNT
            counts[0] += multiplicity * n00
            counts[1] += n01 if i == j else n01+n10
            counts[2] += n10 if i == j else n01+n10
            counts[3] += multiplicity * n11
            score += multiplicity * (2*COUNT - min(p_count, n00)
                                     - min(COUNT-p_count, n11))
            likelihood_score += multiplicity * (max(p_count, n00) + n01 + n10
                                                + max(COUNT-p_count, n11))
    assert score == likelihood_score
    denominator = COUNT*q*q
    assert counts[1] == counts[2]
    assert sum(counts) == denominator
    accuracy = Fraction(score, 2*denominator)
    pooled = 1 - min(p/2, Fraction(counts[0], 2*denominator)) \
               - min((1-p)/2, Fraction(counts[3], 2*denominator))
    assert accuracy >= pooled
    return {"mean_fixed_pair_accuracy": fraction_json(accuracy),
            "pooled_accuracy": fraction_json(pooled),
            "ensemble_counts": counts, "ensemble_denominator": denominator,
            "ordered_seed_pairs": q*q, "pair_likelihood_identity": True}


def ideal(k, p, counts):
    masses = (Fraction(k, 256), Fraction(256-k, 256))
    build = masses[0]**counts[0] * masses[1]**counts[1]
    accuracy = 1 - min(p/2, masses[0]**2/2) - min((1-p)/2, masses[1]**2/2)
    return build, accuracy


def continuous(p):
    # Decimal distinguishes the reflected balanced tie by its exact symmetry.
    with localcontext() as ctx:
        ctx.prec = 70
        prior = Decimal(p.numerator) / Decimal(p.denominator)
        candidates = [Decimal(0), Decimal(1), prior.sqrt(), 1-(1-prior).sqrt()]
        def risk(x):
            return 1 - min(prior, x*x)/2 - min(1-prior, (1-x)**2)/2
        if p == Fraction(1, 2):
            selected = 1-prior.sqrt()
        else:
            selected = min(candidates, key=lambda x: (risk(x), x))
        raw = selected * 256
        floor = int(raw)
        # largest remainder; label zero wins a half-integer tie
        proposal = max(1, min(255, floor + int(raw-floor >= Decimal("0.5"))))
        return proposal, str(selected), str(risk(selected))


def select_methods(rows, p, counts):
    feasible = [row["k"] for row in rows if row["feasible"]]
    ideal_feasible = [k for k in range(1, 256) if ideal(k, p, counts)[0] >= Fraction(1,16)]
    ideal_k = min(ideal_feasible, key=lambda k: (ideal(k, p, counts)[1], k))
    native_k = min(feasible, key=lambda k:
                   (Fraction(**rows[k-1]["mean_fixed_pair_accuracy"]), k))
    continuous_k, target, lower_bound = continuous(p)
    proposals = {"uniform": 128, "proportional": int(256*p),
                 "continuous": continuous_k, "ideal": ideal_k, "native": native_k}
    selected = {}
    for name, raw in proposals.items():
        repaired = min(feasible, key=lambda k: (abs(k-raw), k))
        selected[name] = {"raw_proposal": raw, "k": repaired,
                          "repair_distance": abs(raw-repaired),
                          "repair_reason": None if raw in feasible else "actual bank floor"}
    selected["continuous"].update({"target_fraction": target,
                                    "unconstrained_lower_bound_decimal": lower_bound})
    return selected


def measured_build(stream, training, counts, k, seeds, mode):
    calls = 0
    for attempt, index in enumerate(stream, 1):
        row = training[index]
        success = True
        for position in range(sum(counts)):
            calls += 1
            if (row[position] < k) != (position < counts[0]):
                success = False
                break
        if success:
            payload = struct.pack(">BBBBHHQ", 1, 8, 0 if mode == "unbiased" else 1,
                                  0, 256, k, seeds[index])
            assert len(payload) == 16
            return {"success": True, "attempts": attempt, "seed_index": index,
                    "seed": seeds[index], "candidate_indices": stream[:attempt],
                    "training_hash_calls_short_circuit": calls,
                    "training_hash_calls_full_scan": attempt*sum(counts),
                    "verification_hash_calls": sum(counts),
                    "serialized_hex": payload.hex(), "serialized_bytes": 16}
    return {"success": False, "attempts": 128, "seed_index": None, "seed": None,
            "candidate_indices": stream, "training_hash_calls_short_circuit": calls,
            "training_hash_calls_full_scan": 128*sum(counts),
            "verification_hash_calls": 0, "serialized_hex": None,
            "serialized_bytes": 0}


def compute():
    started = time.monotonic()
    empty = exact_oracle([], [], Fraction(1, 2))
    assert empty["mean_fixed_pair_accuracy"] is None
    witness = exact_oracle([ALL_KEYS, 0], [0, 1], Fraction(1, 2))
    assert Fraction(**witness["mean_fixed_pair_accuracy"]) == Fraction(7, 8)
    assert Fraction(**witness["pooled_accuracy"]) == Fraction(3, 4)
    assert witness["ensemble_counts"] == [COUNT]*4
    assert continuous(Fraction(1, 2))[0] == 75
    assert continuous(Fraction(3, 4))[0] == 222
    for filename, expected in PINNED.items():
        assert sha(INPUT / "snapshots" / filename) == expected
    streams = json.loads((INPUT / "streams.json").read_text())
    rng = random.Random(20261014)
    regenerated = [[[rng.randrange(256) for _ in range(128)] for _ in range(2)]
                   for _ in range(64)]
    assert streams == regenerated
    seeds = [remix((0x9e3779b97f4a7c15 * (j+1)) & MASK64) for j in range(256)]
    assert len(set(seeds)) == 256
    training = words(bases(range(4)), seeds)
    query = words(bases(range(1024, 5120)), seeds)
    results = {"schema_version": 1, "status": "independent_computation_complete_comparison_pending",
               "provenance": {"spec_sha256": sha(ROOT / "research/construction-aware-allocation-spec.md"),
                              "checker_sha256": sha(Path(__file__)),
                              "snapshots_sha256": PINNED, "streams_sha256": sha(INPUT / "streams.json"),
                              "streams_regenerated_match": True,
                              "implementation_imports": "Python standard library only"},
               "seed_bank": seeds, "raw": {}, "runs": {}, "checks": {},
               "timing_scope": "Independent Python checker only; native timing not reproduced"}
    for mode in ("unbiased", "biased"):
        results["raw"][mode] = {"training_hex_seed_major": [row.hex() for row in training[mode]],
                                "query_hex_seed_major": [row.hex() for row in query[mode]],
                                "query_sha256_seed_major": hashlib.sha256(b"".join(query[mode])).hexdigest()}
        sets = cumulative_bitsets(query[mode])
        results["runs"][mode] = {}
        for scenario, p, counts in SCENARIOS:
            rows = []
            for k in range(1, 256):
                successful = success_indices(training[mode], counts, k)
                row = {"k": k, "successful_seed_indices": successful, "success_count": len(successful),
                       "feasible": len(successful) >= 16, "bank_probability": fraction_json(Fraction(len(successful), 256))}
                row.update(exact_oracle(sets[k], successful, p))
                predicted_build, predicted_accuracy = ideal(k, p, counts)
                row.update({"ideal_build_probability": fraction_json(predicted_build),
                            "ideal_accuracy": fraction_json(predicted_accuracy)})
                beta = Fraction(3*k, 512) if k <= 128 else Fraction(3, 4)+Fraction(k-128,512)
                row["biased_uniform_hash_build_prediction"] = fraction_json(beta**counts[0]*(1-beta)**counts[1])
                rows.append(row)
            methods = select_methods(rows, p, counts)
            builds = {str(k): [[measured_build(stream, training[mode], counts, k, seeds, mode)
                               for stream in pair] for pair in streams]
                      for k in sorted({value["k"] for value in methods.values()})}
            results["runs"][mode][scenario] = {"allocations": rows, "methods": methods,
                                               "measured_builds_by_k": builds}
            print(f"{mode}/{scenario}: native k={methods['native']['k']}, "
                  f"feasible={sum(row['feasible'] for row in rows)}", flush=True)
        del sets
    # Explicit unmodified-selection transfer controls retain floor violations.
    for scenario, p, counts in SCENARIOS:
        target = results["runs"]["biased"][scenario]
        base = results["runs"]["unbiased"][scenario]["methods"]
        target["transfer_from_unbiased"] = {}
        for method, proposal in base.items():
            k = proposal["k"]
            target["transfer_from_unbiased"][method] = {"k": k,
                "actual_floor_satisfied": target["allocations"][k-1]["feasible"],
                "builds": [[measured_build(stream, training["biased"], counts, k, seeds, "biased")
                            for stream in pair] for pair in streams]}
    results["checks"] = {"snapshot_hashes": True, "stream_regeneration": True,
                          "bounded_zero_success_jensen_and_rounding_controls": True,
                          "all_1530_allocations_enumerated": True,
                          "likelihood_diagonal_identity_all_pairs": True,
                          "equal_seed_pairs_included": True,
                          "mean_fixed_pair_at_least_pooled": True,
                          "native_comparison": "pending"}
    results["independent_checker_seconds"] = time.monotonic() - started
    return results


def compare_native(result, native_dir):
    """Compare published result data; no experiment modules are imported."""
    checked = {"raw_words": 0, "allocation_rows": 0, "ordered_pair_diagonals": 0,
               "zero_success_rows": 0, "files_sha256": {}}
    for mode in ("unbiased", "biased"):
        query = [bytes.fromhex(row) for row in result["raw"][mode]["query_hex_seed_major"]]
        training = [bytes.fromhex(row) for row in result["raw"][mode]["training_hex_seed_major"]]
        bitsets = cumulative_bitsets(query)
        for load in (2, 4):
            bank = native_dir / "banks" / f"{mode}-n1-{load-1}"
            matrix_path = bank / "raw-matrix.u16le"
            observed = matrix_path.read_bytes()
            predicted = b"".join(struct.pack("<H", value)
                                  for row, hashes in zip(training, query)
                                  for value in row[:load] + hashes)
            assert observed == predicted, f"raw matrix mismatch: {matrix_path}"
            checked["raw_words"] += len(predicted)//2
            checked["files_sha256"][str(matrix_path.relative_to(native_dir))] = sha(matrix_path)
            allocations_path = bank / "allocations.jsonl"
            rows = [json.loads(line) for line in allocations_path.read_text().splitlines()]
            assert len(rows) == 255
            pair_path = bank / "ordered-pair-diagonals.u16le"
            pairs = pair_path.read_bytes()
            checked["files_sha256"][str(allocations_path.relative_to(native_dir))] = sha(allocations_path)
            checked["files_sha256"][str(pair_path.relative_to(native_dir))] = sha(pair_path)
            scenario = "balanced" if load == 2 else "reversed-training"
            expected = result["runs"][mode][scenario]["allocations"]
            cursor = 0
            for native, row in zip(rows, expected):
                k = row["k"]
                successful = row["successful_seed_indices"]
                q = len(successful)
                assert native["k"] == k
                assert native["successful_indices"] == successful
                assert native["pair_count"] == q*q
                assert native["pair_byte_offset"] == cursor
                if q:
                    assert native["sum_counts"] == row["ensemble_counts"]
                else:
                    assert native["sum_counts"] == [0, 0, 0, 0]
                    checked["zero_success_rows"] += 1
                for prior_id, target in ((2, "balanced"), (3, "skew-query")) if load == 2 else ((3, "reversed-training"),):
                    accuracy_json = result["runs"][mode][target]["allocations"][k-1]["mean_fixed_pair_accuracy"]
                    overlap = 0 if not q else (1-Fraction(**accuracy_json))*32768*q*q
                    assert not q or overlap.denominator == 1
                    assert native[f"sum_min_r{prior_id}"] == int(overlap)
                predicted_pairs = bytearray()
                for left in successful:
                    for right in successful:
                        zero = (bitsets[k][left] & bitsets[k][right]).bit_count()
                        one = ((ALL_KEYS ^ bitsets[k][left]) & (ALL_KEYS ^ bitsets[k][right])).bit_count()
                        predicted_pairs.extend(struct.pack("<HH", zero, one))
                assert pairs[cursor:cursor+len(predicted_pairs)] == predicted_pairs, f"pair mismatch: {bank}, k={k}"
                cursor += len(predicted_pairs)
                checked["ordered_pair_diagonals"] += q*q
                checked["allocation_rows"] += 1
            assert cursor == len(pairs)
    checked.update(compare_study(result, native_dir))
    checked["status"] = "all_compared_native_scientific_results_match"
    result["native_comparison"] = checked
    result.setdefault("native_comparisons", {})[str(native_dir)] = checked
    result["checks"]["native_comparison"] = True
    result["status"] = "native_bank_oracle_allocations_and_measured_builds_reproduced"
    return checked


def as_fraction(record):
    return Fraction(record["numerator"], record["denominator"])


def compare_study(result, native_dir):
    study = json.loads((native_dir / "study.json").read_text())
    streams = json.loads((INPUT / "streams.json").read_text())
    stats = {"scenario_allocation_rows": 0, "method_selections": 0,
             "transfer_selections": 0, "unique_measured_batches": 0,
             "measured_builds": 0, "measured_failed_builds": 0,
             "serialized_artifacts": 0, "measured_joint_tables": 0,
             "primitive_hash_call_accounting": True,
             "native_timing_independently_reproduced": False}
    compared_files = {"study.json", "streams.json", "config.json"}
    batches = {}
    scenario_parameters = {name: (prior, counts) for name, prior, counts in SCENARIOS}
    for scenario in study["scenarios"]:
        mode, name = scenario["mode"], scenario["scenario"]
        independent = result["runs"][mode][name]
        assert scenario["feasible_cut_count"] == sum(row["feasible"] for row in independent["allocations"])
        observed = json.loads((native_dir / scenario["all_allocations"]).read_text())
        compared_files.add(scenario["all_allocations"])
        assert len(observed) == 255
        query = [bytes.fromhex(row) for row in result["raw"][mode]["query_hex_seed_major"]]
        histogram = [0]*256
        for row in query:
            for value in row:
                histogram[value] += 1
        unconditional_counts = [0]
        for frequency in histogram:
            unconditional_counts.append(unconditional_counts[-1]+frequency)
        for native, own in zip(observed, independent["allocations"]):
            assert native["k"] == own["k"]
            assert native["successful_indices"] == own["successful_seed_indices"]
            assert as_fraction(native["B_bank"]) == Fraction(**own["bank_probability"])
            assert as_fraction(native["B_ideal"]) == Fraction(**own["ideal_build_probability"])
            assert as_fraction(native["ideal_accuracy"]) == Fraction(**own["ideal_accuracy"])
            if own["success_count"]:
                assert as_fraction(native["native_mean_fixed_accuracy"]) == Fraction(**own["mean_fixed_pair_accuracy"])
                assert as_fraction(native["pooled_accuracy"]) == Fraction(**own["pooled_accuracy"])
                assert [as_fraction(value) for value in native["ensemble_law"]] == [
                    Fraction(value, own["ensemble_denominator"]) for value in own["ensemble_counts"]]
                counts = own["ensemble_counts"]
                denominator = own["ensemble_denominator"]
                marginal = Fraction(counts[0]+counts[1], denominator)
                assert [as_fraction(value) for value in native["success_marginal"]] == [marginal, 1-marginal]
                variance = Fraction(counts[0], denominator)-marginal*marginal
                assert [as_fraction(value) for value in native["same_key_variance_gap"]] == [variance, variance]
                unconditional = Fraction(unconditional_counts[own["k"]], 256*COUNT)
                assert as_fraction(native["success_conditioning_marginal_shift"]) == marginal-unconditional
            else:
                assert native["native_mean_fixed_accuracy"] is None
                assert native["pooled_accuracy"] is None
            stats["scenario_allocation_rows"] += 1
        # Frozen methods have the specification order; names remain in native data.
        assert len(scenario["comparisons"]) == len(independent["methods"])
        for comparison, own in zip(scenario["comparisons"], independent["methods"].values()):
            selection = comparison["selection"]
            assert selection["raw_k"] == own["raw_proposal"]
            assert selection["k"] == own["k"]
            assert selection["repair_distance"] == own["repair_distance"]
            batches[comparison["records"]] = (mode, name, own["k"])
            stats["method_selections"] += 1
    for control in study["controls"]:
        name = control["scenario"]
        # Transfer order is exactly the frozen five-method order per scenario.
        index = sum(1 for prior in study["controls"][:study["controls"].index(control)] if prior["scenario"] == name)
        own = list(result["runs"]["biased"][name]["transfer_from_unbiased"].values())[index]
        assert control["k"] == own["k"]
        assert control["bank_floor_satisfied"] == own["actual_floor_satisfied"]
        batches[control["records"]] = ("biased", name, own["k"])
        stats["transfer_selections"] += 1
    for relative_path, (mode, name, k) in batches.items():
        compared_files.add(relative_path)
        prior, counts = scenario_parameters[name]
        training = [bytes.fromhex(row) for row in result["raw"][mode]["training_hex_seed_major"]]
        query = [bytes.fromhex(row) for row in result["raw"][mode]["query_hex_seed_major"]]
        native_rows = [json.loads(line) for line in (native_dir / relative_path).read_text().splitlines()]
        assert len(native_rows) == 64
        for pair_index, native in enumerate(native_rows):
            assert native["pair_index"] == pair_index
            own = [measured_build(stream, training, counts, k, result["seed_bank"], mode)
                   for stream in streams[pair_index]]
            complete = all(build["success"] for build in own)
            for observed, predicted in zip((native["first"], native["second"]), own):
                assert observed["success"] == predicted["success"]
                assert observed["attempts"] == predicted["attempts"]
                assert observed["selected_index"] == predicted["seed_index"]
                assert observed["training_calls"] == predicted["training_hash_calls_short_circuit"]
                assert observed["verification_calls"] == predicted["verification_hash_calls"]
                assert observed["artifact"] == predicted["serialized_hex"]
                assert observed["artifact_bytes"] == predicted["serialized_bytes"]
                assert observed["query_calls"] == (COUNT if complete else 0)
                assert observed["hash_primitive_calls"] == 2*(observed["training_calls"] + observed["verification_calls"] + observed["query_calls"])
                stats["measured_builds"] += 1
                stats["measured_failed_builds"] += not predicted["success"]
                stats["serialized_artifacts"] += predicted["success"]
            if complete:
                left, right = [query[build["seed_index"]] for build in own]
                joint = [0]*4
                for a, b in zip(left, right):
                    joint[2*int(a >= k)+int(b >= k)] += 1
                assert native["joint_counts"] == joint
                stats["measured_joint_tables"] += 1
            else:
                assert native["joint_counts"] is None
            # The one-build dependence control survives a failed second replica.
            if own[0]["success"]:
                zero = sum(value < k for value in query[own[0]["seed_index"]])
                assert native["shared_counts"] == [zero, 0, 0, COUNT-zero]
                assert native["shared_control_query_calls"] == COUNT
            else:
                assert native["shared_counts"] is None
                assert native["shared_control_query_calls"] == 0
        stats["unique_measured_batches"] += 1
    assert json.loads((native_dir / "streams.json").read_text()) == streams
    stats["study_files_sha256"] = {filename: sha(native_dir / filename)
                                   for filename in sorted(compared_files)}
    return stats


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("allocation-native-reproduction.json"))
    parser.add_argument("--native-dir", "--results", dest="native_dir", type=Path)
    parser.add_argument("--compare-only", action="store_true")
    args = parser.parse_args()
    previous = json.loads(args.output.read_text()) if args.output.exists() else None
    result = previous if args.compare_only else compute()
    if result is None:
        parser.error("--compare-only requires an existing output")
    if previous and not args.compare_only:
        result["native_comparisons"] = previous.get("native_comparisons", {})
        if "native_comparison" in previous and not result["native_comparisons"]:
            result["native_comparisons"][str(INPUT / "results")] = previous["native_comparison"]
    if args.native_dir:
        print(json.dumps(compare_native(result, args.native_dir), indent=2))
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Saved {args.output}; elapsed {result['independent_checker_seconds']:.2f}s")


if __name__ == "__main__":
    main()
