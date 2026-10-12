from fractions import Fraction
import pytest
import trapdoor_framework as tf
from helpers.backend_cases import backend_module


def test_gf2_rank_and_basis_eliminate_dependencies():
    module = backend_module()
    assert module.gf2_rank((b'\x00', b'\x02', b'\x03', b'\x01')) == 2
    assert module.gf2_basis((b'\x00', b'\x02')) == (b'\x02',)
    assert module.gf2_rank(()) == 0


def test_two_bit_span_zero_two_and_conditional_decode_mass():
    bit = tf.FiniteType('bit', 2)
    out = tf.Codebook(tf.Space(bit, 1), ((b'\x00',), (b'\x02',)))
    law = backend_module().idealized_output_law((b'\x00', b'\x02'), out)
    assert law.rank == 1
    assert law.span_size == 2
    assert law.decoded_masses == (Fraction(1, 2), Fraction(1, 2))
    assert law.rejection_mass == 0
    assert all(item.kind is tf.EvidenceKind.MODEL_CONDITIONAL for item in law.evidence)
    assert law.evidence[0].assumptions


def test_law_includes_unknown_decode_and_zero_span():
    bit = tf.FiniteType('bit', 2)
    out = tf.Codebook(tf.Space(bit, 1), ((b'\x00',), (b'\x01',)))
    law = backend_module().idealized_output_law((b'\x00', b'\x02'), out)
    assert law.decoded_masses == (Fraction(1, 2), Fraction(0))
    assert law.rejection_mass == Fraction(1, 2)
    assert sum(law.decoded_masses) + law.rejection_mass == 1
    assert backend_module().idealized_output_law((), out).decoded_masses == (Fraction(1), Fraction(0))


def test_span_cap_precedes_decode_or_enumeration(monkeypatch):
    one = tf.FiniteType('one', 1)
    out = tf.Codebook(tf.Space(one, 8), ((bytes(8),),))
    words = tuple((1 << i).to_bytes(8, 'big') for i in range(64))
    def forbidden(*args):
        pytest.fail('cap must precede decoding')
    monkeypatch.setattr(tf.Codebook, 'decode', forbidden)
    with pytest.raises(ValueError):
        backend_module().idealized_output_law(words, out)


@pytest.mark.parametrize('words', [(b'',), (b'a', b'bb'), (bytearray(b'a'),)])
def test_basis_rejects_malformed_words(words):
    with pytest.raises((ValueError, TypeError)):
        backend_module().gf2_basis(words)


@pytest.mark.parametrize('cap', [0, -1, True, 1.5])
def test_law_rejects_bad_cap(cap):
    one = tf.FiniteType('one', 1)
    out = tf.Codebook(tf.Space(one, 1), ((b'0',),))
    with pytest.raises((ValueError, TypeError)):
        backend_module().idealized_output_law((b'0',), out, max_words=cap)


def test_law_rejects_wrong_width_stored_words():
    one = tf.FiniteType('one', 1)
    out = tf.Codebook(tf.Space(one, 2), ((b'00',),))
    with pytest.raises(ValueError):
        backend_module().idealized_output_law((b'x',), out)
