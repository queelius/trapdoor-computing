from uuid import uuid4

import pytest
import trapdoor_framework as tf


def test_spaces_have_explicit_epoch_identity():
    bit = tf.FiniteType("bit", 2)
    a = tf.Space(bit, 1)
    assert a != tf.Space(bit, 1)
    assert a == tf.Space(bit, 1, a.identity)
    assert a != tf.Space(bit, 1, uuid4())


@pytest.mark.parametrize("width", [0, -1, True, 1.5])
def test_invalid_space_width(width):
    with pytest.raises((TypeError, ValueError)):
        tf.Space(tf.FiniteType("bit", 2), width)


@pytest.mark.parametrize("words", [((b'a',), (b'a',)), ((b'a', b'a'), (b'b',)), ((), (b'b',)), ((b'aa',), (b'b',)), ((b'a',),), ((bytearray(b'a'),), (b'b',))])
def test_invalid_codebook(words):
    with pytest.raises((TypeError, ValueError)):
        tf.Codebook(tf.Space(tf.FiniteType("bit", 2), 1), words)


def test_codebook_preserves_wide_words_and_unknowns():
    bit = tf.FiniteType("bit", 2)
    book = tf.Codebook(tf.Space(bit, 64), ((b'a' * 64, b'b' * 64), (b'c' * 64,)))
    assert book.encode(0) == b'a' * 64
    assert book.encode(0, 1) == b'b' * 64
    assert book.representations(0) == (b'a' * 64, b'b' * 64)
    assert book.decode(b'c' * 64) == 1
    assert book.decode(b'z' * 64) is None
    with pytest.raises(ValueError):
        book.decode(b'z')
    with pytest.raises(TypeError):
        book.decode(bytearray(b'z' * 64))
    for value in (True, -1, 2):
        with pytest.raises((TypeError, ValueError)):
            book.encode(value)
    for representation in (True, -1, 2):
        with pytest.raises((TypeError, ValueError)):
            book.encode(0, representation)


def test_codebook_normalizes_nested_lists():
    words = [[b'a'], [b'b']]
    book = tf.Codebook(tf.Space(tf.FiniteType("bit", 2), 1), words)
    words[0][0] = b'b'
    words.clear()
    assert book.encode(0) == b'a'
    assert book.decode(b'b') == 1


def test_shared_contract_validators():
    a = tf.Space(tf.FiniteType("bit", 2), 1)
    assert tf.validate_inputs([a], [b'a']) == (b'a',)
    assert tf.validate_word(a, b'b') == b'b'
    with pytest.raises(ValueError):
        tf.validate_inputs((a,), ())
    with pytest.raises(ValueError):
        tf.validate_inputs((a,), (b'ab',))


class Artifact:
    def __init__(self, inputs, output):
        self.input_spaces = inputs
        self.output_port = output
        self.evidence = ()

    def apply(self, inputs):
        return b'a'


class Recovery:
    def __init__(self, inputs, output):
        self.input_spaces = inputs
        self.output_space = output

    def recover(self, inputs, response):
        return b'a'


def test_built_map_checks_recovery_contract_and_keeps_material_separate():
    a = tf.Space(tf.FiniteType("bit", 2), 1)
    b = tf.Space(a.type, 1)
    artifact = Artifact((a,), tf.Port(b, tf.PortForm.MASKED_RESPONSE))
    recovery = Recovery((a,), b)
    built = tf.BuiltMap(artifact, recovery)
    assert built.artifact is artifact
    assert built.recovery is recovery
    assert tf.BuiltMap(artifact).recovery is None
    for bad in (Recovery((b,), b), Recovery((a,), a), Recovery((a,), tf.Space(b.type, 2))):
        with pytest.raises(ValueError):
            tf.BuiltMap(artifact, bad)


def test_evidence_normalizes_assumptions_and_provenance():
    assumptions = ["uniform span draw"]
    provenance = ["construction"]
    evidence = tf.Evidence(tf.EvidenceKind.MODEL_CONDITIONAL, "law", assumptions, provenance)
    assumptions.clear()
    provenance.clear()
    assert evidence.assumptions == ("uniform span draw",)
    assert evidence.provenance == ("construction",)
    with pytest.raises(TypeError):
        tf.Evidence("exact", "claim")
    with pytest.raises(TypeError):
        tf.Port(tf.Space(tf.FiniteType("bit", 2), 1), "token")
