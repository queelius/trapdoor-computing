from dataclasses import fields
import pytest
import trapdoor_framework as tf
from helpers.backend_cases import backend_module, xor_case, check_members


@pytest.mark.parametrize('width', [16, 32, 48, 64])
@pytest.mark.parametrize('masked', [False, True])
def test_real_phobic_all_members_and_fixed_slots(width, masked):
    pytest.importorskip('phobic')
    fn, books, out = xor_case(width)
    built = backend_module().PhfBackend(masked=masked).build(fn, books, out)
    check_members(built, out)
    artifact = built.artifact
    assert len(artifact.slots) == artifact.phf.range_size
    assert all(len(word) == width for word in artifact.slots)
    before = artifact.slots
    response = artifact.apply((b'z', b'zz'))
    assert len(response) == width
    assert response == artifact.apply((b'z', b'zz'))
    assert artifact.slots == before
    assert artifact.output_port.form is (tf.PortForm.MASKED_RESPONSE if masked else tf.PortForm.TOKEN)
    assert (built.recovery is not None) is masked
    assert not any(isinstance(getattr(artifact, field.name), (tf.Codebook, tf.FiniteFunction)) for field in fields(artifact))
    if masked:
        assert built.recovery.secret not in [getattr(artifact, field.name) for field in fields(artifact)]
        with pytest.raises(ValueError):
            built.recovery.recover((b'a', b'cc'), b'')
        with pytest.raises(ValueError):
            built.recovery.recover((b'a',), bytes(width))


def test_mask_context_uses_tuple_boundaries():
    pytest.importorskip('phobic')
    bit = tf.FiniteType('bit', 1)
    out = tf.Codebook(tf.Space(bit, 64), ((bytes(64),),))
    fn = tf.FiniteFunction('zero', (bit, bit), bit, (0,))
    left = (tf.Codebook(tf.Space(bit, 1), ((b'a',),)), tf.Codebook(tf.Space(bit, 2), ((b'bc',),)))
    right = (tf.Codebook(tf.Space(bit, 2), ((b'ab',),)), tf.Codebook(tf.Space(bit, 1), ((b'c',),)))
    a = backend_module().PhfBackend(masked=True).build(fn, left, out).recovery
    b = backend_module().PhfBackend(masked=True).build(fn, right, out).recovery
    # Hold the secret fixed to isolate context framing rather than randomness.
    from dataclasses import replace
    b = replace(b, secret=a.secret)
    assert a.recover((b'a', b'bc'), bytes(64)) != b.recover((b'ab', b'c'), bytes(64))


@pytest.mark.parametrize('masked', [False, True])
def test_phf_constants_and_shape_rejection(masked):
    pytest.importorskip('phobic')
    bit = tf.FiniteType('bit', 1)
    out = tf.Codebook(tf.Space(bit, 48), ((b'x' * 48,),))
    built = backend_module().PhfBackend(masked=masked, max_rows=1).build(tf.FiniteFunction('constant', (), bit, (0,)), (), out)
    response = built.artifact.apply(())
    assert (built.recovery.recover((), response) if masked else response) == b'x' * 48
    with pytest.raises(ValueError):
        built.artifact.apply((b'x',))


def test_phf_cap_checked_before_dependency_build():
    fn, books, out = xor_case()
    with pytest.raises(ValueError):
        backend_module().PhfBackend(max_rows=8).build(fn, books, out)


@pytest.mark.parametrize('bad', [None, 0, 'false'])
def test_phf_rejects_non_boolean_mask_choice(bad):
    with pytest.raises(TypeError):
        backend_module().PhfBackend(masked=bad)


@pytest.mark.parametrize('bad', [(), (b'a',), (b'aa', b'cc'), (b'a', b'c'), (bytearray(b'a'), b'cc')])
def test_phf_rejects_malformed_public_inputs(bad):
    pytest.importorskip('phobic')
    fn, books, out = xor_case()
    built = backend_module().PhfBackend().build(fn, books, out)
    with pytest.raises((ValueError, TypeError)):
        built.artifact.apply(bad)


@pytest.mark.parametrize('masked', [False, True])
def test_phobic_serialized_roundtrip_preserves_member_results(masked):
    from dataclasses import replace
    phobic = pytest.importorskip('phobic')
    fn, books, out = xor_case(64)
    built = backend_module().PhfBackend(masked=masked).build(fn, books, out)
    restored = phobic.from_bytes(built.artifact.phf.to_bytes())
    restored_artifact = replace(built.artifact, phf=restored)
    check_members(tf.BuiltMap(restored_artifact, built.recovery), out)
    assert restored_artifact.apply((b'z', b'zz')) == built.artifact.apply((b'z', b'zz'))
