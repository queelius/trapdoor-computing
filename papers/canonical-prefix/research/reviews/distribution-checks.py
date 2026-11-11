"""Finite, exact audit witnesses. No project imports or repository writes."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
import json
import math


def tv(p, q):
    return sum(abs(a - b) for a, b in zip(p, q)) / 2


p = [F(2, 5), F(1, 10), F(1, 10), F(2, 5)]
swapped = [p[1], p[0], p[3], p[2]]
assert tv(p, swapped) == F(3, 5)
# Applying the hidden column swap in the second world restores exactly p.
assert [swapped[1], swapped[0], swapped[3], swapped[2]] == p

first_bit, second_bit = [0, 0, 1, 1], [0, 1, 0, 1]
def latent_joint(decoder):
    result = [F(0)] * 4
    for c in range(4):
        result[2 * first_bit[c] + decoder[c]] += F(1, 4)
    return result
aligned, crossed = latent_joint(first_bit), latent_joint(second_bit)
assert tv(aligned, crossed) == F(1, 2)
raw_world_1 = raw_world_2 = [(c, c, F(1, 4)) for c in range(4)]

member = [F(99, 100), F(1, 100)]
alpha = [F(1, 1024), F(1023, 1024)]
q = [a * a for a in alpha]
rule_accuracy = 1 - sum(q) / 2
bayes_accuracy = 1 - sum(min(a, b) for a, b in zip(member, q)) / 2
assert rule_accuracy < F(51, 100) and bayes_accuracy > F(99, 100)
finite_binary = [
    (1 - (min(F(1, 2), F(k, 256) ** 2)
          + min(F(1, 2), F(256 - k, 256) ** 2)) / 2, k)
    for k in range(1, 256)
]
finite_optimum = min(x[0] for x in finite_binary)
finite_argmins = [k for value, k in finite_binary if value == finite_optimum]
assert finite_argmins == [75, 181]
continuous_optimum = 1 / math.sqrt(2)
assert float(finite_optimum) >= continuous_optimum

# Exhaustive small-grid sanity check of the continuous majorization bound.
prior = [F(2, 5), F(3, 10), F(1, 5), F(1, 10)]
caps = sorted([math.sqrt(float(v)) for v in prior], reverse=True)
remaining = 1.0
greedy = []
for cap in caps:
    take = min(cap, remaining)
    greedy.append(take)
    remaining -= take
bound = sum(a * a for a in greedy)
checked = 0
for cuts in combinations_with_replacement(range(33), 3):
    counts = [cuts[0], cuts[1] - cuts[0], cuts[2] - cuts[1], 32 - cuts[2]]
    allocation = [F(k, 32) for k in counts]
    overlap = sum(min(p_i, a * a) for p_i, a in zip(prior, allocation))
    assert float(overlap) <= bound + 1e-12
    checked += 1

rho = F(1, 10)
per_observation_fi_ratio = rho ** 2
fixed_real_total_fi_ratio = per_observation_fi_ratio / rho
assert fixed_real_total_fi_ratio == rho

allocations = [[9, 1], [1, 9]]
legacy = [max(v) for v in zip(*allocations)]
assert sum(legacy) == 18 and all(sum(k) == 10 for k in allocations)

eta, original = F(1, 10), F(1, 4)
observed = eta + (1 - 2 * eta) * original
recovered = (observed - eta) / (1 - 2 * eta)
assert recovered == original

D, Dhat, K = [F(3, 5), F(2, 5)], [F(1, 2), F(1, 2)], [3, 7]
M = sum(K)
token_law = [p_i / k_i for p_i, k_i in zip(D, K) for _ in range(k_i)]
delta_token = tv(token_law, [F(1, M)] * M)
delta_grouped = tv(D, [F(k, M) for k in K])
delta_estimate = tv(Dhat, [F(k, M) for k in K])
assert delta_token == delta_grouped
assert abs(delta_estimate - delta_grouped) <= tv(Dhat, D)

results = {
    "canonical_unknown_labels": {"latent_TV": str(tv(p, swapped)), "minimax_floor": str(tv(p, swapped)/2)},
    "unknown_partitions": {"aligned": list(map(str, aligned)), "crossed": list(map(str, crossed)), "latent_TV": str(tv(aligned, crossed)), "same_public_raw_law": raw_world_1 == raw_world_2},
    "coincidence": {"prior": list(map(str, member)), "alpha": list(map(str, alpha)), "rule_accuracy": float(rule_accuracy), "bayes_accuracy": float(bayes_accuracy), "width_8_balanced_optimum": float(finite_optimum), "width_8_argmin_counts": finite_argmins, "continuous_balanced_optimum": continuous_optimum, "grid_allocations_checked": checked},
    "fisher": {"rho": str(rho), "per_observation_FI_ratio": str(per_observation_fi_ratio), "fixed_real_total_FI_ratio": str(fixed_real_total_fi_ratio), "fixed_real_variance_ratio": str(1/rho)},
    "retune": {"active_budget": 10, "legacy_counts": legacy, "legacy_total": sum(legacy)},
    "known_error_channel": {"eta": str(eta), "source": str(original), "observed": str(observed), "recovered": str(recovered)},
    "trusted_delta": {"identity_verified": delta_token == delta_grouped, "estimation_error": str(abs(delta_estimate-delta_grouped)), "latent_TV": str(tv(Dhat, D))},
}
print(json.dumps(results, indent=2))
