"""Hand-checked finite fixtures shared by backend tests."""
import importlib
import pytest
import trapdoor_framework as tf


def backend_module():
    try:
        return importlib.import_module('trapdoor_framework.backends')
    except ModuleNotFoundError as exc:
        pytest.fail(f'backend implementation is absent: {exc}')


def xor_case(width=4):
    bit = tf.FiniteType('bit', 2)
    fn = tf.FiniteFunction('xor', (bit, bit), bit, (0, 1, 1, 0))
    a = tf.Codebook(tf.Space(bit, 1), ((b'a', b'A'), (b'b',)))
    b = tf.Codebook(tf.Space(bit, 2), ((b'cc',), (b'dd', b'DD')))
    out = tf.Codebook(tf.Space(bit, width), ((bytes(width),), ((2).to_bytes(width, 'big'),)))
    return fn, (a, b), out


def check_members(built, out):
    for x, y, expected in (
        (b'a', b'cc', 0), (b'A', b'cc', 0), (b'b', b'cc', 1),
        (b'a', b'dd', 1), (b'a', b'DD', 1), (b'A', b'dd', 1),
        (b'A', b'DD', 1), (b'b', b'dd', 0), (b'b', b'DD', 0),
    ):
        inputs = (x, y)
        response = built.artifact.apply(inputs)
        word = built.recovery.recover(inputs, response) if built.recovery else response
        assert word == out.encode(expected)
