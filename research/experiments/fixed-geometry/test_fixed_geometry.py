"""Independent finite-law boundary tests for the fixed-geometry study."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import pytest

from fgstudy.coefficients import CoefficientBank, Mapper, affine_indicator
from fgstudy.certificates import certify, coupled, exact_decoded, tv
from fgstudy.native_adapter import Native, ensure_native, frozen_configurations


def toy_bank(rows=65, seed=7, count=32):
    mapper = Mapper(seed, rows, 'toy-uniform', 'toy-pin')
    features = tuple((i % (rows - 63), 1 | ((i // (rows - 63)) << 1)) for i in range(count))
    return CoefficientBank(mapper, features)


def direct(words, features):
    counts = Counter()
    for start, coefficient in features:
        value = 0
        for bit in range(64):
            if coefficient >> bit & 1:
                value ^= words[start + bit]
        leaf = '0' if not value >> 31 else '10' if not value >> 30 & 1 else '110' if not value >> 29 & 1 else '111'
        counts[leaf] += 1
    return {key: F(counts[key], len(features)) for key in ('0', '10', '110', '111')}


def test_affine_duplicates_dependence_and_inconsistency():
    assert affine_indicator(((3, 1), (3, 1))) == {0: F(1, 2), 3: F(-1, 2)}
    assert affine_indicator(((3, 1), (3, 0))) == {}
    assert affine_indicator(((1, 0), (2, 1), (3, 1))) == {
        0: F(1, 4), 1: F(1, 4), 2: F(-1, 4), 3: F(-1, 4)}
    assert affine_indicator(((0, 0),)) == {0: F(1)}
    assert affine_indicator(((0, 1),)) == {}


def test_bank_parities_match_direct_and_cache_scope():
    bank = toy_bank()
    for start, mask in product(range(2), range(16)):
        expected = sum(1 - 2 * (((coefficient >> 1) & mask).bit_count() % 2)
                       for s, coefficient in bank.features if s == start)
        assert bank.j(start, mask) == F(expected, len(bank.features))
        assert bank.j(start, mask) == bank.j(start, mask)
    assert bank.work['cache_hits'] > 0
    assert toy_bank(seed=8).mapper != bank.mapper
    assert CoefficientBank(Mapper(7, 65, 'different-law', 'toy-pin'), bank.features).mapper != bank.mapper


def test_zero_weight_start_and_invalid_geometry():
    bank = CoefficientBank(Mapper(7, 65, 'one', 'pin'), ((0, 1),))
    assert bank.j(1, 7) == 0
    for features in ((), ((2, 1),), ((0, 2),), ((0, 1 << 64),)):
        with pytest.raises(ValueError):
            CoefficientBank(bank.mapper, features)
    with pytest.raises(ValueError):
        Mapper(-1, 65, 'law', 'pin')


def test_rank_zero_and_arbitrary_basis():
    bank = toy_bank()
    for value in (0, 0x80000001, 0x60000005):
        words = (value,) + (0,) * 64
        certificate = certify(words, (value,), bank)
        assert exact_decoded(certificate, bank) == direct(words, bank.features)
        assert tv(exact_decoded(certificate, bank), certificate.ideal) <= certificate.decoder_bound
    assert certify((0,) * 65, (0,), bank).raw_bound == 0


def test_coupled_unchanged_and_changed_mapper_fallback():
    bank = toy_bank()
    before = certify((0, 1 << 31, 1 << 30) + (0,) * 62, (1 << 31, 1 << 30), bank)
    assert coupled(before, before, bank, bank).bound == 0
    other = toy_bank(seed=8)
    after = certify(before.words, before.rhs, other)
    result = coupled(before, after, bank, other)
    assert not result.shared_mapper
    assert result.bound == result.approach_a


def test_all_toy_signed_errors_bounded():
    bank = toy_bank(count=32)
    values = (0, 1 << 31, 1 << 30, 3 << 30)
    for left, right in product(values, repeat=2):
        words0 = (left, right) + (0,) * 63
        words1 = (right, left) + (0,) * 63
        before = certify(words0, (left, right), bank)
        after = certify(words1, (left, right), bank)
        result = coupled(before, after, bank, bank)
        p0 = direct(words0, bank.features)
        p1 = direct(words1, bank.features)
        signed_error = {leaf: p1.get(leaf, 0) - p0.get(leaf, 0)
                        - after.ideal.get(leaf, 0) + before.ideal.get(leaf, 0)
                        for leaf in ('0', '10', '110', '111')}
        assert sum(abs(v) for v in signed_error.values()) / 2 <= result.bound
        assert abs(tv(p0, p1) - tv(before.ideal, after.ideal)) <= result.bound
        assert result.subset_bound <= result.leaf_bound


@pytest.fixture(scope='session')
def native():
    return Native(ensure_native())


def test_genuine_fixed_geometry_members_and_actual_seed(native):
    config = frozen_configurations()[0]
    pairs = tuple((bytes.fromhex(k), v) for k, v in config['pairs'])
    original = native.build(pairs, seed=config['seed'], epsilon=2, max_attempts=50)
    survivor = pairs[1:]
    default = native.build(survivor, seed=config['seed'], epsilon=2, max_attempts=50)
    fixed = native.build(survivor, seed=config['seed'], epsilon=(192 - len(survivor) + .5) / len(survivor), max_attempts=50)
    assert (original.artifact.rows, default.artifact.rows, fixed.artifact.rows) == (192, 189, 192)
    assert native.diagnose(fixed.artifact, tuple(k for k, v in survivor)).outputs == tuple(v for k, v in survivor)
    queries = (b'\x00\x00', b'\xff\xff')
    features = native.features(queries, seed=fixed.artifact.seed, rows=192)
    words = fixed.artifact.words
    expected = tuple(__import__('functools').reduce(int.__xor__,
                    (words[s + bit] for bit in range(64) if c >> bit & 1), 0)
                    for s, c in features)
    assert expected == native.diagnose(fixed.artifact, queries).outputs


def test_retry_features_use_actual_seed_and_failure(native):
    first = native.build(((b'a', 1),), seed=42).artifact.seed
    candidates = tuple(f'native-law-retry-test-42-{i}'.encode() for i in range(12000))
    features = native.features(candidates, seed=first, rows=128)
    keys = tuple(key for key, (start, coefficient) in zip(candidates, features) if start == 0)[:64]
    assert len(keys) == 64
    pairs = tuple((key, (index % 8) << 29) for index, key in enumerate(keys))
    failed = native.build(pairs, seed=42, max_attempts=1)
    assert not failed.success and failed.attempts == 1
    retried = native.build(pairs, seed=42, max_attempts=5)
    assert retried.success and retried.attempts == 2
    assert retried.artifact.seed == 11788048577503494824
    queries = (b'\x00\x00', b'\xff\xff')
    actual_features = native.features(queries, seed=retried.artifact.seed, rows=retried.artifact.rows)
    first_features = native.features(queries, seed=first, rows=retried.artifact.rows)
    assert actual_features != first_features
    assert native.diagnose(retried.artifact, keys).outputs == tuple(value for key, value in pairs)
    with pytest.raises(ValueError):
        native.features((b'q',), seed=-1, rows=192)


def test_native_oracle_requires_sealed_stage(native):
    from fgstudy.runner import validate
    with pytest.raises(TypeError):
        validate(native, object())


def test_quick_seal_precedes_oracle_and_reproduces(native, tmp_path):
    from fgstudy.runner import prepare, validate, save
    target = tmp_path / 'certificates.json'
    seal, timing = prepare(native, 'quick', target)
    assert target.is_file()
    assert all(state.certificate is not None for state in seal.states if state.built.success)
    report, times = validate(native, seal)
    output = tmp_path / 'results.json'
    save(output, report)
    first = output.read_bytes()
    report2, _ = validate(native, seal)
    save(output, report2)
    assert output.read_bytes() == first
    assert report['summary']['requested_states'] == 28
    assert report['summary']['mapper_groups'] == 4
    assert report['certificates_saved_before_oracle']
    from fgstudy.runner import benchmark
    measured = benchmark(native, seal, timing, times)
    matched = measured['matched_fixed192_comparison']
    assert all(item['warm_artifact_evaluations_per_pass'] == 12 for item in matched)
    target.write_text('tampered')
    with pytest.raises(ValueError):
        validate(native, seal)


def test_cpp_lookup_benchmark_aggregates_real_native_outputs(native):
    artifact = native.build(((b'benchmark-member', 1 << 31),), seed=43).artifact
    queries = (b'\x00\x00', b'\x00\x01', b'\xff\xff')
    oracle = native.diagnose(artifact, queries)
    result = native.lookup_benchmark(artifact, queries, repeats=2)
    assert result['counts'] == dict(Counter(oracle.outputs))
    assert len(result['cpp_lookup_aggregation_nanoseconds']) == 2
    assert all(value > 0 for value in result['cpp_lookup_aggregation_nanoseconds'])


def test_original_build_failure_keeps_successful_deletion_outcomes(native, tmp_path):
    from fgstudy.native_adapter import legacy
    from fgstudy.runner import prepare, validate

    class FailedOriginal:
        executable = native.executable

        def build(self, pairs, **options):
            if len(pairs) == 64:
                return legacy.BuildResult(False, options['max_attempts'], options['seed'], None)
            return native.build(pairs, **options)

        def __getattr__(self, name):
            return getattr(native, name)

    control = FailedOriginal()
    seal, _ = prepare(control, 'quick', tmp_path / 'seal.json')
    report, _ = validate(control, seal)
    assert report['summary']['failed_builds'] == 4
    assert sum(record.get('transfer_unavailable_reason') == 'original-build-failed'
               for record in report['records']) == 24
    assert report['transfers'] == []
    assert all(item['successful_deletions'] == 3 and item['available_comparisons'] == 0
               and item['unavailable_comparisons'] == 3 for item in report['summary']['fixture_regimes'])
    from fgstudy.runner import benchmark
    timing = benchmark(control, seal, {'preprocessing': [], 'construction': []}, [])
    b = next(item for item in timing['amortization'] if item['method'] == 'B')
    assert b['artifact_evaluations_per_pass'] == 0
    assert b['native_cpp_matched_pass_seconds'] == 0


def test_cpp_benchmark_rejects_malformed_physical_layout(native):
    import struct
    import subprocess
    from fgstudy.native_adapter import legacy
    executable = native.executable.parent / 'fixed_geometry_lookup_benchmark'
    for raw in (struct.pack('<IQQQQ', 32, 0, 192, 1, 0),
                struct.pack('<IQQQQI', 32, 0, 1000000, 1, 1, 0)):
        payload = b'FGB1' + legacy.blob(raw) + legacy.u64(1) + legacy.u64(1) + legacy.blob(b'q')
        response = subprocess.run([str(executable)], input=payload, capture_output=True)
        assert response.returncode == 1
        assert b'invalid artifact layout' in response.stderr


def test_frozen_configurations_reject_prior_digest_change(monkeypatch):
    from fgstudy import native_adapter
    original = native_adapter.digest
    monkeypatch.setattr(native_adapter, 'digest', lambda data: '0' * 64)
    with pytest.raises(ValueError, match='validated frozen digest'):
        native_adapter.frozen_configurations()
    monkeypatch.setattr(native_adapter, 'digest', original)


def test_affine_indicator_matches_every_toy_assignment():
    from fgstudy.coefficients import affine_indicator
    systems = (((1, 1), (2, 0), (3, 1)), ((0, 1),), ((3, 0), (3, 0)))
    for constraints in systems:
        coefficients = affine_indicator(constraints)
        for word in range(8):
            actual = sum(coefficient * (1 - 2 * ((mask & word).bit_count() % 2))
                         for mask, coefficient in coefficients.items())
            expected = int(all(((mask & word).bit_count() % 2) == rhs for mask, rhs in constraints))
            assert actual == expected
