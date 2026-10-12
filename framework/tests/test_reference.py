import pytest
import trapdoor_framework as tf
from helpers.backend_cases import backend_module, xor_case, check_members


@pytest.mark.parametrize('width', [1, 4, 64])
def test_reference_members_and_full_width_deterministic_fallback(width):
    fn, books, out = xor_case(width)
    built = backend_module().ReferenceBackend().build(fn, books, out)
    check_members(built, out)
    unknown = built.artifact.apply((b'z', b'zz'))
    assert len(unknown) == width
    assert unknown == built.artifact.apply((b'z', b'zz'))
    assert built.recovery is None
    assert built.artifact.output_port.form is tf.PortForm.TOKEN


@pytest.mark.parametrize('bad', [(), (b'a',), (b'aa', b'cc'), (b'a', b'c'), (bytearray(b'a'), b'cc')])
def test_reference_rejects_wrong_public_shapes(bad):
    fn, books, out = xor_case()
    built = backend_module().ReferenceBackend().build(fn, books, out)
    with pytest.raises((ValueError, TypeError)):
        built.artifact.apply(bad)


def test_reference_constant():
    bit = tf.FiniteType('bit', 2)
    out = tf.Codebook(tf.Space(bit, 1), ((b'0',), (b'1',)))
    built = backend_module().ReferenceBackend(max_rows=1).build(tf.FiniteFunction('one', (), bit, (1,)), (), out)
    assert built.artifact.apply(()) == b'1'


def test_reference_early_cap_and_nominal_validation():
    fn, books, out = xor_case()
    with pytest.raises(ValueError):
        backend_module().ReferenceBackend(max_rows=8).build(fn, books, out)
    wrong = tf.Codebook(tf.Space(tf.FiniteType('bit', 2), 4), ((bytes(4),), (b'0001',)))
    with pytest.raises(ValueError):
        backend_module().ReferenceBackend().build(fn, books, wrong)


@pytest.mark.parametrize('backend', ['ReferenceBackend', 'PhfBackend', 'RibbonBackend'])
@pytest.mark.parametrize('cap', [0, -1, True, 1.5])
def test_backend_constructor_rejects_invalid_row_caps(backend, cap):
    from pathlib import Path
    cls = getattr(backend_module(), backend)
    kwargs = {'executable': Path('/unused')} if backend == 'RibbonBackend' else {}
    with pytest.raises((ValueError, TypeError)):
        cls(max_rows=cap, **kwargs)
