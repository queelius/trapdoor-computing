"""Finite world mixtures with hand-derived laws and real reference artifacts."""
from dataclasses import fields, replace
from fractions import Fraction as F
from math import log2

import pytest
import trapdoor_framework as tf
from trapdoor_framework.backends import PhfBackend, ReferenceBackend


def api():
    assert hasattr(tf, 'analyze_ensemble'), 'finite-world ensemble API is not implemented'
    return tf


class CountedArtifact:
    """Count real reference executions without replacing their behavior."""
    def __init__(self, artifact, calls):
        self.artifact, self.calls = artifact, calls
        self.input_spaces = artifact.input_spaces
        self.output_port = artifact.output_port
        self.evidence = artifact.evidence

    def apply(self, inputs):
        self.calls.append(inputs)
        return self.artifact.apply(inputs)


class CountedBackend:
    def __init__(self, calls, incorrect=False):
        self.calls, self.incorrect = calls, incorrect

    def build(self, function, books, output):
        if self.incorrect:
            function = tf.FiniteFunction('incorrect', function.inputs, function.output, (1, 0))
        built = ReferenceBackend().build(function, books, output)
        return tf.BuiltMap(CountedArtifact(built.artifact, self.calls))


def bit_worlds(weights=(F(1, 2), F(1, 2)), laws=None, contexts=((), ()), calls=None, incorrect=False):
    a = api()
    bit = tf.FiniteType('bit', 2)
    identity = tf.FiniteFunction('identity', (bit,), bit, (0, 1))
    program = tf.Program((bit,), (tf.Node(identity, (tf.InputRef(0),)),), (tf.NodeRef(0),))
    input_space, output_space = tf.Space(bit, 1), tf.Space(bit, 1)
    laws = laws or ({(0,): F(1, 2), (1,): F(1, 2)},) * 2
    worlds = []
    for key, (weight, law, context) in enumerate(zip(weights, laws, contexts, strict=True)):
        words = tuple((bytes([value ^ key]),) for value in (0, 1))
        inputs, output = tf.Codebook(input_space, words), tf.Codebook(output_space, words)
        backend = ReferenceBackend() if calls is None else CountedBackend(calls, incorrect and key == 0)
        plan = tf.compile_program(program, (inputs,), (output,), (backend,))
        worlds.append(a.AnalysisWorld(weight, plan, (inputs,), (output,), law, context))
    return program, tuple(worlds)


def ciphertext(view):
    return view.trace[0].inputs


def test_hidden_bit_mixture_is_not_average_conditional_leakage():
    program, worlds = bit_worlds()
    result = api().analyze_ensemble(program, worlds, observer=ciphertext)
    assert result.cases == 4
    assert result.error_probability == 0
    assert dict(result.joint_outputs) == {((0,), (0,)): F(1, 2), ((1,), (1,)): F(1, 2)}
    assert result.observation.prior_guessing == result.observation.posterior_guessing == F(1, 2)
    assert result.observation.mutual_information_bits == pytest.approx(0)
    assert dict(result.observation.joint) == {
        ((x,), (bytes([c]),)): F(1, 4) for x in (0, 1) for c in (0, 1)
    }
    for conditional in result.per_world:
        assert conditional.observation.posterior_guessing == 1
        assert conditional.observation.mutual_information_bits == pytest.approx(1)


def test_revealed_key_context_restores_information():
    program, worlds = bit_worlds(contexts=(0, 1))
    result = api().analyze_ensemble(program, worlds, observer=lambda view: (view.public_context, ciphertext(view)))
    assert result.observation.prior_guessing == F(1, 2)
    assert result.observation.posterior_guessing == 1
    assert result.observation.mutual_information_bits == pytest.approx(1)


def test_single_world_matches_existing_analysis():
    program, worlds = bit_worlds(weights=(F(1), F(0)))
    world = worlds[0]
    single = tf.analyze_program(program, world.plan, world.input_codebooks, world.output_codebooks, world.input_law,
                                observer=lambda trace: trace[0].inputs, secret=lambda x: x[0])
    result = api().analyze_ensemble(program, worlds[:1], observer=ciphertext, secret=lambda x: x[0])
    assert result.cases == single.cases
    assert result.joint_outputs == single.joint_outputs
    assert result.error_probability == single.error_probability
    assert result.per_input_error == single.per_input_error
    assert result.observation == single.observation
    assert result.per_world == (single,)


def test_unequal_world_weights_mix_laws_before_metrics():
    program, worlds = bit_worlds(weights=(F(3, 4), F(1, 4)))
    result = api().analyze_ensemble(program, worlds, observer=ciphertext)
    entropy = -F(1, 4) * log2(F(1, 4)) - F(3, 4) * log2(F(3, 4))
    assert result.observation.posterior_guessing == F(3, 4)
    assert result.observation.mutual_information_bits == pytest.approx(1 - entropy)


def test_dependent_input_world_law_constant_observation_keeps_guessing():
    program, worlds = bit_worlds(weights=(F(3, 4), F(1, 4)), laws=({(0,): F(1)}, {(1,): F(1)}))
    result = api().analyze_ensemble(program, worlds, observer=lambda view: ())
    assert result.cases == 2
    assert dict(result.joint_outputs) == {((0,), (0,)): F(3, 4), ((1,), (1,)): F(1, 4)}
    assert result.observation.prior_guessing == result.observation.posterior_guessing == F(3, 4)
    assert result.observation.mutual_information_bits == pytest.approx(0)


def test_per_input_errors_condition_on_mixed_input_marginals():
    program, worlds = bit_worlds(weights=(F(1, 4), F(3, 4)),
        laws=({(0,): F(1)}, {(0,): F(1, 3), (1,): F(2, 3)}), calls=[], incorrect=True)
    result = api().analyze_ensemble(program, worlds, observer=ciphertext)
    assert [world.error_probability for world in result.per_world] == [F(1), F(0)]
    assert result.error_probability == F(1, 4)
    assert dict(result.per_input_error) == {(0,): F(1, 2), (1,): F(0)}
    assert dict(result.joint_outputs) == {((0,), (1,)): F(1, 4), ((0,), (0,)): F(1, 4), ((1,), (1,)): F(1, 2)}


@pytest.mark.parametrize('weight,error', [(1, TypeError), (True, TypeError), (0.5, TypeError), (F(-1), ValueError)])
def test_world_rejects_inexact_or_negative_probability(weight, error):
    _, worlds = bit_worlds()
    with pytest.raises(error):
        replace(worlds[0], probability=weight)


@pytest.mark.parametrize('weights', [(F(0), F(0)), (F(1, 4), F(1, 4)), (F(1), F(1))])
def test_world_probabilities_must_sum_to_one(weights):
    program, worlds = bit_worlds(weights=weights)
    with pytest.raises(ValueError, match='sum exactly to one'):
        api().analyze_ensemble(program, worlds)


def test_empty_or_nonworld_collection_is_rejected():
    program, _ = bit_worlds()
    with pytest.raises(ValueError):
        api().analyze_ensemble(program, ())
    with pytest.raises(TypeError):
        api().analyze_ensemble(program, (object(),))


@pytest.mark.parametrize('law,error', [
    ({(0,): 1}, TypeError), ({(0,): F(-1), (1,): F(2)}, ValueError),
    ({(0,): F(1, 2)}, ValueError), ({(): F(1)}, ValueError),
    ({(2,): F(1)}, ValueError), ({(True,): F(1)}, TypeError),
    ({'0': F(1)}, ValueError), ({(0,): F(1), (2,): F(0)}, ValueError),
])
def test_invalid_input_laws_in_zero_mass_worlds_still_validate(law, error):
    program, worlds = bit_worlds(weights=(F(1), F(0)))
    worlds = (worlds[0], replace(worlds[1], input_law=law))
    with pytest.raises(error):
        api().analyze_ensemble(program, worlds)


@pytest.mark.parametrize('kind,error', [
    ('input_count', ValueError), ('output_count', ValueError), ('input_type', ValueError),
    ('output_type', ValueError), ('input_space', ValueError), ('output_space', ValueError),
    ('input_object', TypeError), ('output_object', TypeError), ('plan_object', TypeError),
])
def test_wrong_nominal_contracts_rejected_before_any_execution(kind, error):
    calls = []
    program, worlds = bit_worlds(calls=calls)
    world = worlds[1]
    inputs, outputs, plan = world.input_codebooks, world.output_codebooks, world.plan
    if kind == 'input_count':
        inputs = ()
    elif kind == 'output_count':
        outputs = ()
    elif kind in ('input_type', 'output_type'):
        wrong = tf.Codebook(tf.Space(tf.FiniteType('other bit', 2), 1), ((b'0',), (b'1',)))
        if kind == 'input_type':
            inputs = (wrong,)
        else:
            outputs = (wrong,)
    elif kind == 'input_space':
        inputs = (tf.Codebook(tf.Space(program.inputs[0], 1), inputs[0].words),)
    elif kind == 'output_space':
        outputs = (tf.Codebook(tf.Space(program.inputs[0], 1), outputs[0].words),)
    elif kind == 'input_object':
        inputs = (object(),)
    elif kind == 'output_object':
        outputs = (object(),)
    else:
        plan = object()
    bad = replace(world, input_codebooks=inputs, output_codebooks=outputs, plan=plan)
    with pytest.raises(error):
        api().analyze_ensemble(program, (worlds[0], bad))
    assert calls == []


def test_preflight_global_cap_invokes_no_artifacts_or_callbacks():
    calls, observed, secrets = [], [], []
    program, worlds = bit_worlds(calls=calls)
    with pytest.raises(ValueError, match='max_cases'):
        api().analyze_ensemble(program, worlds, max_cases=3,
            observer=lambda view: observed.append(view), secret=lambda values: secrets.append(values))
    assert calls == observed == secrets == []


def test_invalid_later_world_invokes_no_artifacts_or_callbacks():
    calls, observed, secrets = [], [], []
    program, worlds = bit_worlds(calls=calls)
    worlds = (worlds[0], replace(worlds[1], input_law={(0,): F(1), (9,): F(0)}))
    with pytest.raises(ValueError):
        api().analyze_ensemble(program, worlds,
            observer=lambda view: observed.append(view), secret=lambda values: secrets.append(values))
    assert calls == observed == secrets == []


def test_zero_probability_world_validates_but_never_executes_or_calls_callbacks():
    calls, observed, secrets = [], [], []
    program, worlds = bit_worlds(weights=(F(0), F(1)), calls=calls)
    def observe(view):
        observed.append(view)
        return ciphertext(view)
    def designate(values):
        secrets.append(values)
        return values
    result = api().analyze_ensemble(program, worlds, max_cases=2, observer=observe, secret=designate)
    assert result.cases == 2
    assert len(calls) == len(observed) == len(secrets) == 2
    assert result.per_world[0] is None
    assert result.per_world[1].error_probability == 0


def test_tiny_positive_world_still_counts_toward_global_cap():
    rare = F(1, 2**2000)
    program, worlds = bit_worlds(weights=(rare, 1 - rare))
    with pytest.raises(ValueError, match='max_cases'):
        api().analyze_ensemble(program, worlds, max_cases=3)


def test_large_representation_product_rejected_before_expansion():
    api()
    bit = tf.FiniteType('bit', 2)
    identity = tf.FiniteFunction('identity', (bit,), bit, (0, 1))
    program = tf.Program((bit,) * 24, (tf.Node(identity, (tf.InputRef(0),)),), (tf.NodeRef(0),))
    book = tf.Codebook(tf.Space(bit, 1), ((b'0', b'a'), (b'1', b'b')))
    calls, observed = [], []
    plan = tf.compile_program(program, (book,) * 24, (book,), (CountedBackend(calls),))
    world = tf.AnalysisWorld(F(1), plan, (book,) * 24, (book,), {(0,) * 24: F(1)})
    with pytest.raises(ValueError, match='max_cases'):
        tf.analyze_ensemble(program, (world,), max_cases=100, observer=lambda view: observed.append(view))
    assert calls == observed == []
    small_program = tf.Program((bit,), (), (tf.InputRef(0),))
    small_plan = tf.compile_program(small_program, (book,), (), ())
    result = tf.analyze_ensemble(small_program, (tf.AnalysisWorld(F(1), small_plan, (book,), (book,), {(1,): F(1)}),))
    assert result.cases == 2


@pytest.mark.parametrize('limit,error', [(0, ValueError), (-1, ValueError), (True, TypeError), (1.5, TypeError)])
def test_invalid_case_limits(limit, error):
    program, worlds = bit_worlds()
    with pytest.raises(error):
        api().analyze_ensemble(program, worlds, max_cases=limit)


def test_public_context_and_callback_results_must_be_hashable():
    program, worlds = bit_worlds()
    with pytest.raises(TypeError, match='public context.*hashable'):
        replace(worlds[0], public_context=[])
    with pytest.raises(TypeError, match='public context.*hashable'):
        api().PublicView({}, ())
    with pytest.raises(TypeError, match='observer result.*hashable'):
        api().analyze_ensemble(program, worlds, observer=lambda view: [])
    with pytest.raises(TypeError, match='secret result.*hashable'):
        api().analyze_ensemble(program, worlds, secret=lambda values: {})


def test_world_and_analysis_collections_are_copied_and_read_only():
    program, worlds = bit_worlds(weights=(F(1), F(0)))
    source = worlds[0]
    inputs, outputs = list(source.input_codebooks), list(source.output_codebooks)
    law = dict(source.input_law)
    world = api().AnalysisWorld(F(1), source.plan, inputs, outputs, law)
    inputs.clear()
    outputs.clear()
    law.clear()
    collection = [world]
    def observe(view):
        collection.clear()
        return ciphertext(view)
    result = api().analyze_ensemble(program, collection, observer=observe)
    assert result.cases == 2
    assert result.error_probability == 0
    assert len(result.per_world) == 1
    for mapping in (world.input_law, result.joint_outputs, result.per_input_error, result.observation.joint):
        with pytest.raises(TypeError):
            mapping[()] = F(1)
    joint, errors, conditional = dict(result.joint_outputs), dict(result.per_input_error), list(result.per_world)
    copied = api().EnsembleAnalysis(result.cases, joint, result.error_probability, errors, result.observation, conditional)
    joint.clear()
    errors.clear()
    conditional.clear()
    assert copied.joint_outputs == result.joint_outputs
    assert copied.per_input_error == result.per_input_error
    assert copied.per_world == result.per_world


def test_default_public_view_metadata_and_explicit_byte_projection():
    program, worlds = bit_worlds()
    # Different public nominal output spaces distinguish worlds in the full view.
    old = worlds[1]
    output = tf.Codebook(tf.Space(program.inputs[0], 1), old.output_codebooks[0].words)
    plan = tf.compile_program(program, old.input_codebooks, (output,), (ReferenceBackend(),))
    worlds = (worlds[0], replace(old, plan=plan, output_codebooks=(output,)))
    default = api().analyze_ensemble(program, worlds)
    assert default.observation.posterior_guessing == 1
    assert default.observation.mutual_information_bits == pytest.approx(1)
    assert {field.name for field in fields(api().PublicView)} == {'public_context', 'trace'}
    for _, view in default.observation.joint:
        assert view.public_context == ()
        assert view.trace[0].output_port.space in (worlds[0].output_codebooks[0].space, output.space)
        for name in ('world_index', 'world', 'codebooks', 'input_law', 'latent_input', 'outputs', 'recovery', 'plan'):
            assert not hasattr(view, name)
            assert not hasattr(view.trace[0], name)
    projected = api().analyze_ensemble(program, worlds, observer=ciphertext)
    assert projected.observation.posterior_guessing == F(1, 2)
    assert projected.observation.mutual_information_bits == pytest.approx(0)


def test_public_view_copies_trace_collection():
    _, worlds = bit_worlds()
    trace = list(worlds[0].plan.run((b'\x00',)).trace)
    view = api().PublicView((), trace)
    trace.clear()
    assert len(view.trace) == 1
    assert isinstance(hash(view), int)


def test_worlds_may_use_equivalent_plans_with_different_internal_graphs():
    program, worlds = bit_worlds()
    world = worlds[1]
    identity = program.nodes[0].function
    alternative = tf.Program(program.inputs,
        (program.nodes[0], tf.Node(identity, (tf.NodeRef(0),))), (tf.NodeRef(1),))
    middle = tf.Codebook(tf.Space(program.inputs[0], 1), world.output_codebooks[0].words)
    plan = tf.compile_program(alternative, world.input_codebooks,
        (middle, world.output_codebooks[0]), (ReferenceBackend(), ReferenceBackend()))
    worlds = (worlds[0], replace(world, plan=plan))
    result = api().analyze_ensemble(program, worlds, observer=ciphertext)
    assert result.cases == 4
    assert result.error_probability == 0
    assert result.observation.posterior_guessing == F(1, 2)


def test_masked_recovery_is_not_implicitly_given_to_ensemble_observer():
    pytest.importorskip('phobic', reason='optional PHF integration unavailable')
    from test_execution import two_stage
    program, inputs, nodes = two_stage()
    plan = tf.compile_program(program, inputs, nodes, (PhfBackend(masked=True), ReferenceBackend()), tf.ExecutionMode.ALLOW_TRUSTED)
    observed = []
    def observe(view):
        observed.append(view)
        assert len(view.trace[0].response) == 4
        assert view.trace[1].inputs in ((bytes(4),), (b'\x00\x00\x00\x02',))
        assert not hasattr(view, 'outputs')
        assert not hasattr(view.trace[0], 'recovered')
        return view.trace[0].response
    world = api().AnalysisWorld(F(1), plan, inputs, nodes[-1:], {(0,): F(1)})
    result = api().analyze_ensemble(program, (world,), observer=observe)
    assert result.error_probability == 0
    assert result.cases == len(observed) == 2
