import pytest
from hypothesis import given, strategies as st
import trapdoor_framework as tf


def test_framing_distinguishes_order_boundaries_and_arity():
    assert tf.frame_inputs((b'a', b'bc')) != tf.frame_inputs((b'ab', b'c'))
    assert tf.frame_inputs((b'a', b'b')) != tf.frame_inputs((b'b', b'a'))
    assert tf.frame_inputs(()) != tf.frame_inputs((b'',))
    with pytest.raises(TypeError):
        tf.frame_inputs((bytearray(b'a'),))


@given(st.lists(st.binary(max_size=20), max_size=5), st.lists(st.binary(max_size=20), max_size=5))
def test_framing_is_injective(left, right):
    assert (tf.frame_inputs(tuple(left)) == tf.frame_inputs(tuple(right))) == (left == right)


def test_training_expands_all_representatives_in_input_order():
    bit = tf.FiniteType("bit", 2)
    fn = tf.FiniteFunction("xor", (bit, bit), bit, (0, 1, 1, 0))
    first = tf.Codebook(tf.Space(bit, 1), ((b'a', b'A'), (b'b',)))
    second = tf.Codebook(tf.Space(bit, 1), ((b'c',), (b'd', b'D')))
    output = tf.Codebook(tf.Space(bit, 1), ((b'0', b'O'), (b'1',)))
    assert tf.training_rows(fn, (first, second), output) == (
        ((b'a', b'c'), b'0'), ((b'A', b'c'), b'0'),
        ((b'a', b'd'), b'1'), ((b'a', b'D'), b'1'),
        ((b'A', b'd'), b'1'), ((b'A', b'D'), b'1'),
        ((b'b', b'c'), b'1'), ((b'b', b'd'), b'0'), ((b'b', b'D'), b'0'),
    )


def test_training_rejects_huge_product_before_evaluation(monkeypatch):
    singleton = tf.FiniteType("one", 1)
    fn = tf.FiniteFunction("constant", (singleton,) * 50, singleton, (0,))
    book = tf.Codebook(tf.Space(singleton, 1), ((b'a', b'b'),))

    def forbidden(*args):
        pytest.fail("limit must be checked before function evaluation")

    monkeypatch.setattr(tf.FiniteFunction, "evaluate", forbidden)
    with pytest.raises(ValueError):
        tf.training_rows(fn, (book,) * 50, book, max_rows=100_000)


@pytest.mark.parametrize("limit", [0, -1, True, 1.5])
def test_invalid_training_limit(limit):
    bit = tf.FiniteType("bit", 2)
    fn = tf.FiniteFunction("zero", (), bit, (0,))
    book = tf.Codebook(tf.Space(bit, 1), ((b'a',), (b'b',)))
    with pytest.raises((TypeError, ValueError)):
        tf.training_rows(fn, (), book, max_rows=limit)


@pytest.mark.parametrize("case", ["input", "output", "arity"])
def test_training_checks_nominal_domains(case):
    bit = tf.FiniteType("bit", 2)
    other = tf.FiniteType("bit", 2)
    fn = tf.FiniteFunction("id", (bit,), bit, (0, 1))
    correct = tf.Codebook(tf.Space(bit, 1), ((b'a',), (b'b',)))
    wrong = tf.Codebook(tf.Space(other, 1), ((b'a',), (b'b',)))
    inputs = () if case == "arity" else (wrong if case == "input" else correct,)
    with pytest.raises(ValueError):
        tf.training_rows(fn, inputs, wrong if case == "output" else correct)


def test_constant_training_has_one_empty_key_tuple():
    bit = tf.FiniteType("bit", 2)
    fn = tf.FiniteFunction("one", (), bit, (1,))
    book = tf.Codebook(tf.Space(bit, 1), ((b'a',), (b'b', b'B')))
    assert tf.training_rows(fn, (), book, max_rows=1) == (((), b'b'),)
