"""Exact two-epoch GF(4) channels; run with the framework's Python environment.

This is a finite channel counterexample, not a stateful refresh implementation.
Integer field elements encode binary polynomial coefficients.
"""
from collections import defaultdict
from dataclasses import dataclass
from enum import Enum
from fractions import Fraction
from itertools import product
import json
from types import MappingProxyType
from typing import Mapping

from trapdoor_framework.analysis import ChannelAnalysis, analyze_channel


FIELD_POLYNOMIAL = 0b111  # a^2 + a + 1
FIELD_ORDER = 1 << (FIELD_POLYNOMIAL.bit_length() - 1)


def gf4_add(left: int, right: int) -> int:
    """Add polynomial indices in GF(4), whose characteristic is two."""
    return left ^ right


def gf4_multiply(left: int, right: int) -> int:
    """Multiply polynomial indices and reduce by the fixed field polynomial."""
    result = 0
    while right:
        if right & 1:
            result ^= left
        right >>= 1
        left <<= 1
        if left & FIELD_ORDER:
            left ^= FIELD_POLYNOMIAL
    return result


class KeyRegime(Enum):
    SHARED = (0, 0)
    INDEPENDENT = (0, 1)


class HistoryScope(Enum):
    EPOCH_0 = (0,)
    EPOCH_1 = (1,)
    JOINT = (0, 1)


@dataclass(frozen=True, slots=True)
class EpochView:
    ciphertext: int
    randomizer: int


@dataclass(frozen=True, slots=True)
class HistoryCase:
    secret: int
    keys: tuple[int, int]
    history: tuple[EpochView, EpochView]
    mass: Fraction


@dataclass(frozen=True, slots=True)
class HistoryAnalysis:
    cases: tuple[HistoryCase, ...]
    channels: Mapping[HistoryScope, ChannelAnalysis]


def enumerate_histories(regime: KeyRegime) -> tuple[HistoryCase, ...]:
    """Enumerate X, independent key groups, and two independent random bits."""
    groups = tuple(dict.fromkeys(regime.value))
    mass = Fraction(1, FIELD_ORDER ** (1 + len(groups)) * 2**2)
    cases = []
    for secret, group_keys, randomizers in product(
        range(FIELD_ORDER), product(range(FIELD_ORDER), repeat=len(groups)),
        product(range(2), repeat=2),
    ):
        by_group = dict(zip(groups, group_keys, strict=True))
        keys = tuple(by_group[group] for group in regime.value)
        history = tuple(EpochView(gf4_add(gf4_multiply(coefficient, secret), key), randomizer)
                        for coefficient, key, randomizer in zip((1, 2), keys, randomizers, strict=True))
        cases.append(HistoryCase(secret, keys, history, mass))
    return tuple(cases)


def analyze_history(regime: KeyRegime) -> HistoryAnalysis:
    cases = enumerate_histories(regime)
    channels = {}
    for scope in HistoryScope:
        joint = defaultdict(Fraction)
        for case in cases:
            observation = tuple(case.history[index] for index in scope.value)
            joint[case.secret, observation] += case.mass
        channels[scope] = analyze_channel(joint)
    return HistoryAnalysis(cases, MappingProxyType(channels))


def posterior(channel: ChannelAnalysis, observation: tuple[EpochView, ...]) -> dict[int, Fraction]:
    masses = {secret: mass for (secret, view), mass in channel.joint.items() if view == observation}
    total = sum(masses.values(), Fraction())
    return {secret: mass / total for secret, mass in masses.items()}


def channel_report(scope: HistoryScope, channel: ChannelAnalysis) -> dict:
    totals = defaultdict(Fraction)
    for (_, observation), mass in channel.joint.items():
        totals[observation] += mass
    return {
        'scope': scope.name.lower(),
        'prior_guessing': str(channel.prior_guessing),
        'posterior_guessing': str(channel.posterior_guessing),
        'mutual_information_bits': channel.mutual_information_bits,
        'joint_records': [
            {'secret': secret,
             'observation': [{'ciphertext': epoch.ciphertext, 'randomizer': epoch.randomizer}
                             for epoch in observation],
             'mass': str(mass), 'posterior': str(mass / totals[observation])}
            for (secret, observation), mass in channel.joint.items()
        ],
    }


def run_study() -> dict:
    experiments = []
    for regime in KeyRegime:
        result = analyze_history(regime)
        experiments.append({
            'key_regime': regime.name.lower(), 'key_groups': list(regime.value),
            'cases': len(result.cases),
            'channels': [channel_report(scope, channel) for scope, channel in result.channels.items()],
        })
    return {
        'study': 'history-refresh', 'schema_version': 1,
        'assumptions': {
            'field': {'order': FIELD_ORDER, 'polynomial_binary': bin(FIELD_POLYNOMIAL),
                      'element_encoding': 'binary coefficients; a is 2'},
            'secret': 'X is uniform on GF(4), independent of keys and randomizers.',
            'keys': 'Each distinct key group is independently uniform on GF(4).',
            'randomizers': 'R0 and R1 are independent uniform bits, independent of X and keys.',
            'epochs': ['C0=(X+K0,R0)', 'C1=(aX+K1,R1)'],
            'observation': 'Only the selected ciphertext/randomizer pairs and fixed regime are public.',
            'scope': 'Finite exact channel regression; no adaptive, stateful, or general rekeying-security claim.',
            'arithmetic': 'Joint masses and posteriors are exact rational strings; mutual information uses floating point.',
        },
        'experiments': experiments,
    }


def main() -> None:
    print(json.dumps(run_study(), indent=2, sort_keys=True, allow_nan=False))


if __name__ == '__main__':
    main()
