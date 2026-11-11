"""Independent native reproduction of the rank-one logical-deletion witness.

Use the unchanged TFR1 bridge and the preceding audited serialization adapter,
not the new diagnostic helper, law routines or query-row mirror. The two input
keys are a declared fixture of the native-law study, selected before this run.
"""
import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import importlib.util
import json
from pathlib import Path
import sys


def rational(value):
    value = Fraction(value)
    return [value.numerator, value.denominator]


def run(bridge):
    adapter_path = Path(__file__).with_name('deletion-native-probe.py')
    name = 'previous_native_audit_adapter'
    spec = importlib.util.spec_from_file_location(name, adapter_path)
    native = importlib.util.module_from_spec(spec)
    sys.modules[name] = native
    spec.loader.exec_module(native)
    value = 1 << 31
    pairs = ((b'native-law-opposite-survivor-42-8', value),
             (b'native-law-opposite-survivor-42-0', value))
    queries = tuple(index.to_bytes(2, 'big') for index in range(1 << 16))
    assert not set(queries).intersection(key for key, _ in pairs)
    reference = {0: Fraction(1, 2), value: Fraction(1, 2)}
    laws, entries = {}, []
    for deleted in ((), (0,), (1,)):
        remaining = tuple(pair for i, pair in enumerate(pairs) if i not in deleted)
        artifact = native.build(bridge, remaining)
        assert native.apply(bridge, artifact, tuple(key for key, _ in remaining)) == tuple(word for _, word in remaining)
        assert native.basis(artifact.words) == (value,)
        outputs = native.apply(bridge, artifact, queries)
        counts = Counter(outputs)
        assert set(counts) <= {0, value} and sum(counts.values()) == len(queries)
        law = {word: Fraction(counts[word], len(queries)) for word in reference}
        laws[deleted] = law
        deviation = sum(abs(law[word] - reference[word]) for word in reference) / 2
        entries.append({'deleted': list(deleted), 'physical_rows': artifact.rows,
                        'successful_seed': artifact.seed,
                        'nonzero_cells': [[i, word] for i, word in enumerate(artifact.words) if word],
                        'artifact_sha256': hashlib.sha256(artifact.serialize()).hexdigest(),
                        'raw_counts': [[word, counts[word]] for word in reference],
                        'raw_reference_deviation': rational(deviation)})
        if deleted == (0,):
            assert artifact.words == (0, value) + (0,) * 63
        if deleted == (1,):
            assert artifact.words == (value,) + (0,) * 64
    def tv(left, right):
        return sum(abs(left[word] - right[word]) for word in reference) / 2
    assert len({entry['successful_seed'] for entry in entries}) == 1
    survivor_gap = tv(laws[(0,)], laws[(1,)])
    changes = {deleted: tv(laws[()], laws[deleted]) for deleted in ((0,), (1,))}
    assert max(changes.values()) >= survivor_gap / 2
    assert survivor_gap > 0  # Same logical span, same fixed decoder, unequal actual laws.
    for entry in entries:
        entry['decoded_reference_deviation'] = entry['raw_reference_deviation']
        entry['ideal_deletion_loss'] = [0, 1]
        entry['actual_deletion_loss'] = rational(tv(laws[()], laws[tuple(entry['deleted'])]))
    empty = native.call(bridge, 'build', native.U64.pack(0))
    assert empty.returncode != 0 and empty.stderr.strip() == b'invalid build count'
    return {'status': 'passed', 'baseline': 'c61df92',
            'native_pin': 'be92fa6f1ea982f0758851e830e3a9aee94ee357',
            'method': 'unchanged native bridge; prior audited adapter; direct counts, no new diagnostic/law imports',
            'adapter_sha256': hashlib.sha256(adapter_path.read_bytes()).hexdigest(),
            'keys_hex': [key.hex() for key, _ in pairs], 'values': [value, value],
            'query_universe': {'encoding': 'all unsigned16 integers as two big-endian bytes',
                               'size': len(queries), 'law': 'uniform', 'disjoint_from_original_members': True},
            'decoder': 'complete two-leaf MSB decoder; injective on {0, 0x80000000}',
            'requested_seed': 42, 'epsilon': 'native default',
            'states': entries, 'survivor_law_gap': rational(survivor_gap),
            'any_initial_law_worst_change_lower_bound': rational(survivor_gap / 2),
            'observed_worst_change': rational(max(changes.values())),
            'empty_rebuild': empty.stderr.decode().strip()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bridge', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = run(args.bridge)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps({key: result[key] for key in ('status', 'survivor_law_gap', 'observed_worst_change')}))


if __name__ == '__main__':
    main()
