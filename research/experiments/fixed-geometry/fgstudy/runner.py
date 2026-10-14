"""Frozen builds, certificate sealing, and withheld exhaustive native validation."""
import argparse
from collections import Counter
from dataclasses import dataclass, fields, is_dataclass
from fractions import Fraction as F
import json
from pathlib import Path
import sys
import time

from .certificates import certify, coupled, decode, decoded, exact_decoded, span, tv
from .coefficients import CoefficientBank, Mapper
from .native_adapter import HERE, ROOT, OLD, PIN, Native, digest, ensure_native, frozen_configurations

TARGET = F(1, 8)


def json_value(value):
    if isinstance(value, F):
        return f'{value.numerator}/{value.denominator}'
    if isinstance(value, bytes):
        return value.hex()
    if is_dataclass(value):
        return {field.name: json_value(getattr(value, field.name)) for field in fields(value)}
    if isinstance(value, dict):
        return {str(key): json_value(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_value(item) for item in value]
    return value


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(json_value(value), sort_keys=True, indent=2) + '\n')
    return digest(path.read_bytes())


@dataclass(frozen=True)
class PreparedState:
    config: str
    regime: str
    deletion: tuple
    pairs: tuple
    built: object
    bank: CoefficientBank | None
    certificate: object | None
    transfer: object | None


@dataclass(frozen=True)
class SealedStudy:
    states: tuple
    path: Path
    sha256: str
    profile: str
    queries: tuple
    configurations: tuple
    source_hashes: dict


def scientific_sources():
    sources = sorted((HERE / 'fgstudy').glob('*.py'))
    sources += [HERE / 'features.cpp', HERE / 'lookup_benchmark.cpp', HERE / 'CMakeLists.txt', HERE / 'study.py']
    sources += [OLD / 'native.py', OLD / 'native_probe.cpp', OLD / 'results.json',
                ROOT / 'research/native-law-validation.json',
                ROOT / 'framework/native/ribbon_bridge.cpp', ROOT / 'framework/native/CMakeLists.txt']
    sources += sorted((ROOT / 'papers/codec-controlled-retrieval/artifact/include').rglob('*.hpp'))
    return {str(path.relative_to(ROOT)): digest(path.read_bytes()) for path in sources}


def certificate_record(certificate):
    return {key: getattr(certificate, key) for key in (
        'mapper', 'ideal', 'raw_ideal', 'raw_bound', 'decoder_bound', 'parity_bound',
        'mixed_bound', 'parity_energy', 'residual_energy', 'geometry_tv', 'parities',
        'raw_mixture', 'decoder_mixture')}


def prepare(native, profile, certificate_path):
    configurations = tuple(frozen_configurations())
    size = 65536 if profile == 'full' else 256
    queries = tuple(index.to_bytes(2, 'big') for index in range(size))
    law_digest = digest(b''.join(queries))
    states = []
    banks = {}
    preprocessing = []
    timings = []
    deleted_indices = range(64) if profile == 'full' else (0, 31, 63)
    for config in configurations:
        pairs = tuple((bytes.fromhex(key), value) for key, value in config['pairs'])
        if any(key in queries for key, value in pairs):
            raise ValueError('query law must remain disjoint from original member set')
        baseline = None
        requests = [('original', ())]
        requests += [(regime, (index,)) for regime in ('default', 'fixed192') for index in deleted_indices]
        for regime, deletion in requests:
            surviving = tuple(pair for index, pair in enumerate(pairs) if index not in deletion)
            epsilon = 2 if regime != 'fixed192' else (192 - len(surviving) + .5) / len(surviving)
            begin = time.perf_counter()
            built = native.build(surviving, seed=config['seed'], epsilon=epsilon,
                                 max_attempts=config['max_attempts'])
            build_seconds = time.perf_counter() - begin
            if not built.success:
                states.append(PreparedState(config['id'], regime, deletion, surviving, built, None, None, None))
                continue
            expected_rows = 189 if regime == 'default' else 192
            if built.artifact.rows != expected_rows:
                raise AssertionError('builder emitted geometry differs from requested regime')
            mapper = Mapper(built.artifact.seed, built.artifact.rows, law_digest, PIN)
            if mapper not in banks:
                begin = time.perf_counter()
                features = native.features(queries, seed=mapper.seed, rows=mapper.rows)
                feature_seconds = time.perf_counter() - begin
                begin = time.perf_counter()
                banks[mapper] = CoefficientBank(mapper, features)
                plane_seconds = time.perf_counter() - begin
                preprocessing.append({'mapper': mapper, 'native_hash_serialization_ipc_seconds': feature_seconds,
                                      'bitplane_build_seconds': plane_seconds,
                                      'total_seconds': feature_seconds + plane_seconds,
                                      'feature_protocol_bytes': 4 + 24 + sum(8 + len(key) for key in queries)
                                                               + 12 + 16 * len(queries),
                                      'feature_operations': len(queries), 'bank_initial_work': dict(banks[mapper].work)})
            bank = banks[mapper]
            begin = time.perf_counter()
            certificate = certify(built.artifact.words, tuple(value for key, value in surviving), bank)
            a_seconds = time.perf_counter() - begin
            transfer = None
            b_seconds = None
            if regime == 'original':
                baseline = (certificate, bank)
            elif baseline is not None:
                begin = time.perf_counter()
                transfer = coupled(baseline[0], certificate, baseline[1], bank)
                b_seconds = time.perf_counter() - begin
            states.append(PreparedState(config['id'], regime, deletion, surviving, built, bank, certificate, transfer))
            timings.append({'config': config['id'], 'regime': regime, 'deletion': deletion,
                            'build_seconds': build_seconds,
                            'approach_a_plus_prefix_preparation_seconds': a_seconds,
                            'approach_b_after_prefix_preparation_seconds': b_seconds})
        print(config['id'] + ' certificates constructed; output oracle withheld', flush=True)
    records = []
    for state in states:
        record = {'config': state.config, 'regime': state.regime, 'deleted_indices': state.deletion,
                  'success': state.built.success, 'attempts': state.built.attempts,
                  'requested_seed': state.built.requested_seed, 'survivor_count': len(state.pairs)}
        if state.built.success:
            artifact = state.built.artifact
            record.update({'actual_seed': artifact.seed, 'rows': artifact.rows, 'physical_words': artifact.words,
                           'artifact_sha256': digest(artifact.serialize()),
                           'certificate': certificate_record(state.certificate), 'transfer': state.transfer})
        else:
            record['failure_kind'] = 'attempt-cap-exhausted'
        records.append(record)
    bank_records = []
    for mapper, bank in banks.items():
        entries = [(start, mask, value) for (identity, start, mask), value in bank.cache.items()]
        bank_records.append({'mapper': mapper, 'start_counts': bank.counts, 'work_before_oracle': dict(bank.work),
                             'resident_bytes': bank.memory_bytes(), 'needed_J': sorted(entries)})
    sources = scientific_sources()
    snapshot = {'stage': 'certificates-only-before-any-nonmember-output-oracle', 'schema_version': 1,
                'profile': profile, 'query_count': len(queries), 'query_sha256': law_digest,
                'decoder_leaves': ('0', '10', '110', '111'), 'configurations': configurations,
                'source_sha256': sources, 'records': records, 'banks': bank_records}
    sha256 = save(certificate_path, snapshot)
    seal = SealedStudy(tuple(states), certificate_path.resolve(), sha256, profile, queries,
                       configurations, sources)
    return seal, {'preprocessing': preprocessing, 'construction': timings}


def validate(native, sealed):
    if not isinstance(sealed, SealedStudy):
        raise TypeError('native validation requires a saved, sealed certificate study')
    if digest(sealed.path.read_bytes()) != sealed.sha256:
        raise ValueError('certificate snapshot changed after sealing')
    records = []
    transfers = []
    initial = {}
    timings = []
    prior = json.loads((OLD / 'results.json').read_text())
    prior_records = {(record['config'], tuple(record['deleted_indices'])): record
                     for record in prior['records'] if record['success']}
    for state in sealed.states:
        record = {'config': state.config, 'regime': state.regime, 'deleted_indices': state.deletion,
                  'success': state.built.success, 'attempts': state.built.attempts,
                  'requested_seed': state.built.requested_seed, 'survivor_count': len(state.pairs)}
        if not state.built.success:
            record['failure_kind'] = 'attempt-cap-exhausted'
            records.append(record)
            continue
        artifact = state.built.artifact
        member_keys = tuple(key for key, value in state.pairs)
        member_correct = native.diagnose(artifact, member_keys).outputs == tuple(value for key, value in state.pairs)
        if not member_correct:
            raise AssertionError('native member lookup failed')
        begin = time.perf_counter()
        oracle = native.diagnose(artifact, sealed.queries)
        oracle_seconds = time.perf_counter() - begin
        begin = time.perf_counter()
        bridge = native.bridge_apply(artifact, sealed.queries)
        bridge_seconds = time.perf_counter() - begin
        if bridge != oracle.outputs:
            raise AssertionError('independent unchanged bridge disagrees on a declared query')
        begin = time.perf_counter()
        raw_counts = Counter()
        for counts in oracle.counts:
            raw_counts.update(counts)
        raw = {value: F(number, len(sealed.queries)) for value, number in raw_counts.items()}
        actual = decoded(raw)
        aggregation_seconds = time.perf_counter() - begin
        begin = time.perf_counter()
        fourier = exact_decoded(state.certificate, state.bank)
        fourier_seconds = time.perf_counter() - begin
        if fourier != actual:
            raise AssertionError('coefficient-side Fourier differs from native law')
        certificate = state.certificate
        if tv(raw, certificate.raw_ideal) > certificate.raw_bound or tv(actual, certificate.ideal) > certificate.decoder_bound:
            raise AssertionError('per-artifact certificate violated')
        record.update({'actual_seed': artifact.seed, 'rows': artifact.rows, 'physical_words': artifact.words,
                       'artifact_sha256': digest(artifact.serialize()), 'mapper': state.bank.mapper,
                       'raw_per_start_counts': oracle.counts, 'raw_P': raw, 'decoded_P': actual,
                       'raw_U': certificate.raw_ideal, 'decoded_U': certificate.ideal,
                       'raw_Q': certificate.raw_mixture, 'decoded_Q': certificate.decoder_mixture,
                       'raw_P_Q_TV': tv(raw, certificate.raw_mixture),
                       'decoded_P_Q_TV': tv(actual, certificate.decoder_mixture),
                       'raw_delta': tv(raw, certificate.raw_ideal), 'decoded_delta': tv(actual, certificate.ideal),
                       'raw_certificate': certificate.raw_bound, 'decoder_certificate': certificate.decoder_bound,
                       'all_members_correct': member_correct, 'all_queries_bridge_equal': True,
                       'exact_signed_fourier_equals_native': True})
        if state.regime in ('original', 'default'):
            old = prior_records[(state.config, state.deletion)]
            record['matches_prior_artifact_sha256'] = record['artifact_sha256'] == old['artifact_sha256']
            if not record['matches_prior_artifact_sha256']:
                raise AssertionError('frozen original/default artifact differs from prior study')
            if sealed.profile == 'full' and tuple(old['raw_per_start_counts']) != tuple(json_value(oracle.counts)):
                raise AssertionError('default full output counts differ from prior study')
        if state.regime == 'original':
            initial[state.config] = (record, state)
        elif state.config not in initial:
            record['transfer_unavailable_reason'] = 'original-build-failed'
        else:
            baseline, before = initial[state.config]
            native_loss = tv(baseline['decoded_P'], actual)
            ideal_loss = tv(before.certificate.ideal, certificate.ideal)
            error = abs(native_loss - ideal_loss)
            signed_error = {leaf: actual[leaf] - baseline['decoded_P'][leaf]
                            - certificate.ideal[leaf] + before.certificate.ideal[leaf]
                            for leaf in actual}
            transfer = state.transfer
            if error > transfer.bound:
                raise AssertionError('transfer certificate violated')
            diagnostic = {}
            if transfer.shared_mapper:
                differences = tuple(left ^ right for left, right in zip(before.built.artifact.words, artifact.words))
                difference_space = span(differences)
                rank = len(difference_space).bit_length() - 1
                if rank > 1:
                    raise AssertionError('same-mapper single-deletion difference rank exceeds one')
                diagnostic = {'difference_word_rank': rank,
                              'changed_cell_count': sum(value != 0 for value in differences),
                              'nonzero_difference_words': sorted(set(differences) - {0})}
            transfers.append({'config': state.config, 'regime': state.regime, 'deleted_indices': state.deletion,
                              'shared_mapper': transfer.shared_mapper, 'approach_A': transfer.approach_a,
                              'approach_B_leaf': transfer.leaf_bound, 'approach_B_subset': transfer.subset_bound,
                              'certificate_bound': transfer.bound, 'native_decoded_TV': native_loss,
                              'ideal_decoded_TV': ideal_loss, 'actual_prediction_error': error,
                              'native_raw_TV': tv(baseline['raw_P'], raw),
                              'ideal_raw_TV': tv(before.certificate.raw_ideal, certificate.raw_ideal),
                              'raw_A_certificate': min(F(1), before.certificate.raw_bound + certificate.raw_bound),
                              'signed_error_TV': sum(abs(value) for value in signed_error.values()) / 2,
                              'certificate_target_met': transfer.bound <= TARGET,
                              'actual_target_violated': error > TARGET, **diagnostic})
        records.append(record)
        timings.append({'config': state.config, 'regime': state.regime, 'deletion': state.deletion,
                        'native_diagnose_serialization_ipc_seconds': oracle_seconds,
                        'unchanged_bridge_serialization_ipc_seconds': bridge_seconds,
                        'python_output_aggregation_seconds': aggregation_seconds,
                        'exact_fourier_after_certificate_cache_seconds': fourier_seconds})
    summaries = []
    for config in sealed.configurations:
        for regime in ('default', 'fixed192'):
            group = [t for t in transfers if t['config'] == config['id'] and t['regime'] == regime]
            build_group = [record for record in records if record['config'] == config['id']
                           and record['regime'] == regime]
            successes = sum(record['success'] for record in build_group)
            summaries.append({'config': config['id'], 'regime': regime,
                              'successful_deletions': successes, 'failed_deletions': len(build_group) - successes,
                              'available_comparisons': len(group), 'unavailable_comparisons': successes - len(group),
                              'shared_mapper_deletions': sum(t['shared_mapper'] for t in group),
                              'A_target_passes': sum(t['approach_A'] <= TARGET for t in group),
                              'B_target_passes': sum(t['approach_B_subset'] is not None and t['approach_B_subset'] <= TARGET for t in group),
                              'combined_target_passes': sum(t['certificate_target_met'] for t in group),
                              'actual_target_violations': sum(t['actual_target_violated'] for t in group),
                              'worst_A': max((t['approach_A'] for t in group), default=None),
                              'worst_combined': max((t['certificate_bound'] for t in group), default=None),
                              'worst_actual_prediction_error': max((t['actual_prediction_error'] for t in group), default=None)})
    return {'schema_version': 1, 'profile': sealed.profile, 'query_count': len(sealed.queries),
            'query_definition': f'uniform two-byte big-endian encodings of integers [0,{len(sealed.queries)})',
            'decoder_leaves': ('0', '10', '110', '111'), 'pin': PIN,
            'compiler': json.loads((native.executable.parent / 'compiler.json').read_text()),
            'source_sha256': sealed.source_hashes, 'prior_results_sha256': digest((OLD / 'results.json').read_bytes()),
            'certificate_snapshot_sha256': sealed.sha256, 'certificates_saved_before_oracle': True,
            'configurations': sealed.configurations, 'records': records, 'transfers': transfers,
            'summary': {'requested_states': len(sealed.states), 'successful_builds': sum(r['success'] for r in records),
                        'failed_builds': sum(not r['success'] for r in records),
                        'retries': sum(max(0, r['attempts'] - 1) for r in records if r['success']),
                        'mapper_groups': len({state.bank.mapper for state in sealed.states if state.bank}),
                        'fixture_regimes': summaries},
            'scope': 'Frozen realized artifacts and declared finite query law; no random construction, adaptive-query or security guarantee.'}, timings


def benchmark(native, sealed, construction, oracle_timings):
    """Each algorithm gets its own cold bank, then identical mapper-long reuse.

    A includes its geometry, raw/decoder envelopes and (conservatively) prefix
    expansion. B measures its own subset envelope, separately from A/minimum;
    changed mappers are inapplicable. Exact Fourier includes prefix construction.
    Direct native timing uses genuine C++ lookup AND output aggregation.
    """
    from dataclasses import replace
    import resource
    from .certificates import prefix_table

    preprocess = []
    trials = []
    final_banks = []
    successful = [state for state in sealed.states if state.built.success]
    baselines = {state.config: state for state in successful if state.regime == 'original'}
    for method in ('A', 'B', 'exact_Fourier'):
        banks = {}
        baseline_models = {}
        for repeat in range(2):
            for state in successful:
                before = baselines.get(state.config)
                if method == 'B' and (before is None or state.regime == 'original'
                                      or before.bank.mapper != state.bank.mapper):
                    continue
                mapper = state.bank.mapper
                if mapper not in banks:
                    begin = time.perf_counter()
                    features = native.features(sealed.queries, seed=mapper.seed, rows=mapper.rows)
                    feature_seconds = time.perf_counter() - begin
                    begin = time.perf_counter()
                    bank = CoefficientBank(mapper, features)
                    bitplane_seconds = time.perf_counter() - begin
                    banks[mapper] = bank
                    preprocess.append({'method': method, 'mapper': mapper,
                                       'native_feature_serialization_ipc_seconds': feature_seconds,
                                       'bitplane_build_seconds': bitplane_seconds,
                                       'cold_total_seconds': feature_seconds + bitplane_seconds,
                                       'initial_work': dict(bank.work),
                                       'initial_resident_bytes': bank.memory_bytes()})
                bank = banks[mapper]
                work_before = dict(bank.work)
                baseline_seconds = 0.0
                begin = time.perf_counter()
                if method == 'A':
                    result = certify(state.certificate.words, state.certificate.rhs, bank).decoder_bound
                else:
                    model = replace(state.certificate, mapper=mapper,
                                    coefficients=prefix_table(state.certificate.words))
                    if method == 'exact_Fourier':
                        result = exact_decoded(model, bank)
                    else:
                        space = span(state.certificate.rhs)
                        ideal = decoded({word: F(1, len(space)) for word in space})
                        model = replace(model, ideal=ideal)
                        if state.config not in baseline_models:
                            baseline_begin = time.perf_counter()
                            old_space = span(before.certificate.rhs)
                            old_ideal = decoded({word: F(1, len(old_space)) for word in old_space})
                            baseline_models[state.config] = replace(before.certificate, ideal=old_ideal,
                                        coefficients=prefix_table(before.certificate.words))
                            baseline_seconds = time.perf_counter() - baseline_begin
                        result = coupled(baseline_models[state.config], model, bank, bank).subset_bound
                seconds = time.perf_counter() - begin
                trials.append({'method': method, 'config': state.config, 'regime': state.regime,
                               'deletion': state.deletion, 'repeat': repeat, 'seconds': seconds,
                               'baseline_preparation_seconds_included': baseline_seconds,
                               'cache_hits': bank.work['cache_hits'] - work_before['cache_hits'],
                               'cache_misses': bank.work['cache_misses'] - work_before['cache_misses'],
                               'bitplane_xors': bank.work['bitplane_xors'] - work_before['bitplane_xors'],
                               'popcounts': bank.work['popcounts'] - work_before['popcounts']})
        final_banks += [{'method': method, 'mapper': mapper, 'work': dict(bank.work),
                        'resident_bytes_estimate': bank.memory_bytes()}
                       for mapper, bank in banks.items()]
        print(method + ' isolated cold/warm benchmark complete', flush=True)
    native_trials = []
    for state in successful:
        begin = time.perf_counter()
        measured = native.lookup_benchmark(state.built.artifact, sealed.queries, repeats=2)
        seconds = time.perf_counter() - begin
        expected = native.diagnose(state.built.artifact, sealed.queries, individual=False)
        counts = Counter()
        for local in expected.counts:
            counts.update(local)
        if measured['counts'] != counts:
            raise AssertionError('benchmark public lookup aggregation differs from diagnostic oracle')
        native_trials.append({'config': state.config, 'regime': state.regime, 'deletion': state.deletion,
                              'process_with_two_trials_seconds': seconds,
                              'cpp_lookup_and_aggregation_nanoseconds': measured['cpp_lookup_aggregation_nanoseconds'],
                              'protocol_bytes': measured['protocol_bytes']})
    amortization = []
    for method in ('A', 'B', 'exact_Fourier'):
        cold = sum(record['cold_total_seconds'] for record in preprocess if record['method'] == method)
        cold_evaluation = sum(record['seconds'] for record in trials
                              if record['method'] == method and record['repeat'] == 0)
        warm_evaluation = sum(record['seconds'] for record in trials
                              if record['method'] == method and record['repeat'] == 1)
        count = sum(record['method'] == method and record['repeat'] == 1 for record in trials)
        measured_keys = {(record['config'], record['regime'], record['deletion'])
                         for record in trials if record['method'] == method}
        matched_native = [record for record in native_trials
                          if (record['config'], record['regime'], record['deletion']) in measured_keys]
        native_total = sum(sum(record['cpp_lookup_and_aggregation_nanoseconds']) / 2e9
                           for record in matched_native)
        native_process = sum(record['process_with_two_trials_seconds'] / 2 for record in matched_native)
        saving = native_total - warm_evaluation
        amortization.append({'method': method, 'artifact_evaluations_per_pass': count,
                             'cold_preprocessing_seconds': cold, 'first_pass_evaluation_seconds': cold_evaluation,
                             'warm_pass_evaluation_seconds': warm_evaluation,
                             'native_cpp_matched_pass_seconds': native_total,
                             'native_process_matched_pass_seconds_divided_two': native_process,
                             'cpp_break_even_repeated_passes': (cold + cold_evaluation - warm_evaluation) / saving if saving > 0 else None,
                             'cpp_evaluation_advantage': saving > 0})
    fixed_keys = {(record['config'], record['regime'], record['deletion'])
                  for record in trials if record['method'] == 'B'}
    comparison_keys = fixed_keys | {(config, 'original', ()) for config, regime, deletion in fixed_keys}
    comparison_mappers = {state.bank.mapper for state in successful
                          if (state.config, state.regime, state.deletion) in comparison_keys}
    matched_fixed = []
    for method in ('A', 'B', 'exact_Fourier'):
        keys = fixed_keys if method == 'B' else comparison_keys
        filtered = [record for record in trials if record['method'] == method
                    and (record['config'], record['regime'], record['deletion']) in keys]
        matched_fixed.append({'method': method, 'cold_mapper_groups': len(comparison_mappers),
                              'first_pass_artifact_evaluations': sum(record['repeat'] == 0 for record in filtered),
                              'warm_artifact_evaluations_per_pass': sum(record['repeat'] == 1
                                       and (record['config'], record['regime'], record['deletion']) in fixed_keys
                                       for record in filtered),
                              'baseline_upfront_seconds': sum(record['seconds'] for record in filtered
                                        if record['repeat'] == 0 and record['regime'] == 'original')
                                        + sum(record['baseline_preparation_seconds_included'] for record in filtered),
                              'cold_preprocessing_seconds': sum(record['cold_total_seconds'] for record in preprocess
                                                   if record['method'] == method and record['mapper'] in comparison_mappers),
                              'first_pass_seconds': sum(record['seconds'] for record in filtered if record['repeat'] == 0),
                              'warm_pass_seconds': sum(record['seconds'] for record in filtered if record['repeat'] == 1
                                  and (record['config'], record['regime'], record['deletion']) in fixed_keys)})
    matched_native = [record for record in native_trials
                      if (record['config'], record['regime'], record['deletion']) in comparison_keys]
    matched_fixed.append({'method': 'direct_native', 'first_pass_artifact_evaluations': len(matched_native),
                          'warm_artifact_evaluations_per_pass': sum((record['config'], record['regime'], record['deletion'])
                                                                   in fixed_keys for record in matched_native),
                          'baseline_upfront_cpp_seconds': sum(sum(record['cpp_lookup_and_aggregation_nanoseconds']) / 2e9
                                                             for record in matched_native if record['regime'] == 'original'),
                          'warm_cpp_lookup_and_aggregation_pass_seconds': sum(sum(record['cpp_lookup_and_aggregation_nanoseconds']) / 2e9
                                   for record in matched_native
                                   if (record['config'], record['regime'], record['deletion']) in fixed_keys),
                          'cpp_lookup_and_aggregation_pass_seconds': sum(sum(record['cpp_lookup_and_aggregation_nanoseconds']) / 2e9
                                                                        for record in matched_native),
                          'process_pass_seconds_divided_two': sum(record['process_with_two_trials_seconds'] / 2
                                                                 for record in matched_native)})
    return {'schema_version': 1, 'profile': sealed.profile, 'query_count': len(sealed.queries),
            'matched_fixed192_comparison': matched_fixed,
            'matched_fixed192_scope': 'First pass pays original baseline once for each fixture; warm passes reuse A baseline bounds, B baseline prefixes, exact baseline laws and native baseline laws equally and evaluate only the same successful shared-mapper fixed deletion keys. First/warm parity caches are separately algorithm-owned; cold preprocessing selects only shared192 mappers.',
            'timings_are_nondeterministic': True, 'prospective_preprocessing': construction['preprocessing'],
            'initial_certificate_evaluation': construction['construction'], 'oracle_validation': oracle_timings,
            'isolated_algorithm_preprocessing': preprocess, 'cold_and_warm_trials': trials,
            'direct_native_trials': native_trials, 'amortization': amortization,
            'banks_final': final_banks,
            'python_peak_process_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            'memory_scope': 'Peak process RSS includes retained scientific records and the currently timed algorithm banks, feature protocol bytes and temporary bitplanes. Resident byte estimates account Python tuple/int/dict/Fraction objects, not allocator overhead. Native child/compiler peak RSS is not measured.',
            'limitations': 'Python Fraction certificate/Fourier versus C++ native lookup and map aggregation. Process timings additionally include serialization/IPC. Timings do not establish algorithmic or language-independent superiority. Each algorithm has an independent cold bank with identical mapper lifetime, reused across diffuse/concentrated fixtures and deletions. B caches its baseline prefix once per fixture, measured on its first use, and is only benchmarked where same-mapper coupling is applicable. Oracle validation is outside certificate timing. All feature hashing/serialization and parity cache misses are charged.'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--profile', choices=('quick', 'full'), default='full')
    parser.add_argument('--output', type=Path, default=HERE / 'results.json')
    parser.add_argument('--skip-benchmarks', action='store_true')
    args = parser.parse_args()
    native = Native(ensure_native())
    certificate_path = args.output.with_name(args.output.stem + '-certificates.json')
    seal, construction = prepare(native, args.profile, certificate_path)
    print('Saved certificate seal ' + seal.sha256 + '; native oracle now enabled', flush=True)
    report, oracle_timings = validate(native, seal)
    save(args.output, report)
    if not args.skip_benchmarks:
        timings = benchmark(native, seal, construction, oracle_timings)
        save(args.output.with_name(args.output.stem + '-benchmarks.json'), timings)
    print(json.dumps(json_value(report['summary']), sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
