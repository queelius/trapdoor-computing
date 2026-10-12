from dataclasses import FrozenInstanceError

import pytest
import trapdoor_framework as tf


def test_types_are_nominal_even_with_same_label():
    left = tf.FiniteType("bit", 2)
    right = tf.FiniteType("bit", 2)
    assert left != right
    assert len({left, right}) == 2


@pytest.mark.parametrize("cardinality", [0, -1, True, 2.5])
def test_invalid_cardinality(cardinality):
    with pytest.raises((TypeError, ValueError)):
        tf.FiniteType("bad", cardinality)


@pytest.mark.parametrize("value", [True, -1, 2, 0.5])
def test_invalid_value_indices(value):
    bit = tf.FiniteType("bit", 2)
    with pytest.raises((TypeError, ValueError)):
        bit.validate(value)


def test_ordered_multi_input_table():
    two = tf.FiniteType("two", 2)
    three = tf.FiniteType("three", 3)
    six = tf.FiniteType("six", 6)
    fn = tf.FiniteFunction("index", [two, three], six, list(range(6)))
    assert fn.evaluate((0, 2)) == 2
    assert fn.evaluate((1, 0)) == 3
    assert fn.evaluate((1, 2)) == 5
    with pytest.raises(ValueError):
        fn.evaluate((1,))
    with pytest.raises(ValueError):
        tf.FiniteFunction("bad", (two, three), six, (0,))


@pytest.mark.parametrize("result", [True, -1, 2])
def test_invalid_function_outputs(result):
    bit = tf.FiniteType("bit", 2)
    with pytest.raises((TypeError, ValueError)):
        tf.FiniteFunction("bad", (), bit, (result,))


def test_from_callable_evaluates_once_and_retains_only_table():
    bit = tf.FiniteType("bit", 2)
    calls = []

    def xor(left, right):
        calls.append((left, right))
        return left ^ right

    fn = tf.FiniteFunction.from_callable("xor", [bit, bit], bit, xor)
    assert calls == [(0, 0), (0, 1), (1, 0), (1, 1)]
    assert fn.table == (0, 1, 1, 0)
    assert fn.evaluate((1, 0)) == 1
    assert len(calls) == 4


def test_constants_and_empty_program():
    bit = tf.FiniteType("bit", 2)
    constant = tf.FiniteFunction.from_callable("one", (), bit, lambda: 1)
    graph = tf.Program((), (tf.Node(constant, ()),), (tf.NodeRef(0),))
    assert graph.evaluate(()) == (1,)
    assert tf.Program((), (), ()).evaluate(()) == ()


def test_parity_then_not_multiple_outputs_and_shared_node(monkeypatch):
    four = tf.FiniteType("four", 4)
    bit = tf.FiniteType("bit", 2)
    parity = tf.FiniteFunction("parity", (four,), bit, (0, 1, 0, 1))
    negate = tf.FiniteFunction("not", (bit,), bit, (1, 0))
    graph = tf.Program((four,), (
        tf.Node(parity, (tf.InputRef(0),)),
        tf.Node(negate, (tf.NodeRef(0),)),
    ), (tf.NodeRef(1), tf.NodeRef(1), tf.InputRef(0)))
    single_output = tf.Program(graph.inputs, graph.nodes, (tf.NodeRef(1),))
    assert single_output.evaluate((0,)) == (1,)
    assert single_output.evaluate((1,)) == (0,)
    calls = []
    evaluate = tf.FiniteFunction.evaluate

    def counted(self, values):
        calls.append(self.name)
        return evaluate(self, values)

    monkeypatch.setattr(tf.FiniteFunction, "evaluate", counted)
    assert graph.evaluate((0,)) == (1, 1, 0)
    assert calls == ["parity", "not"]
    assert graph.evaluate((1,)) == (0, 0, 1)


@pytest.mark.parametrize("ref_cls", ["InputRef", "NodeRef"])
@pytest.mark.parametrize("index", [True, -1, 1.5])
def test_malformed_reference_indices(ref_cls, index):
    with pytest.raises((TypeError, ValueError)):
        getattr(tf, ref_cls)(index)


@pytest.mark.parametrize("case", ["forward", "self", "input", "output", "arity", "nominal", "tag"])
def test_invalid_graph_contracts(case):
    bit = tf.FiniteType("bit", 2)
    other = tf.FiniteType("bit", 2)
    fn = tf.FiniteFunction("identity", (bit,), bit, (0, 1))
    nodes = [tf.Node(fn, (tf.InputRef(0),))]
    outputs = [tf.NodeRef(0)]
    inputs = [bit]
    if case == "forward":
        nodes = [tf.Node(fn, (tf.NodeRef(1),)), *nodes]
    elif case == "self":
        nodes = [tf.Node(fn, (tf.NodeRef(0),))]
    elif case == "input":
        nodes = [tf.Node(fn, (tf.InputRef(1),))]
    elif case == "output":
        outputs = [tf.NodeRef(1)]
    elif case == "arity":
        nodes = [tf.Node(fn, ())]
    elif case == "nominal":
        inputs = [other]
    else:
        outputs = [0]
    with pytest.raises((TypeError, ValueError)):
        tf.Program(inputs, nodes, outputs)


def test_graph_normalizes_caller_lists():
    bit = tf.FiniteType("bit", 2)
    table = [0, 1]
    domains = [bit]
    fn = tf.FiniteFunction("id", domains, bit, table)
    refs = [tf.InputRef(0)]
    node = tf.Node(fn, refs)
    nodes = [node]
    outputs = [tf.NodeRef(0)]
    graph = tf.Program(domains, nodes, outputs)
    table[0] = 1
    domains.clear()
    refs.clear()
    nodes.clear()
    outputs.clear()
    assert graph.evaluate((0,)) == (0,)
    with pytest.raises(FrozenInstanceError):
        graph.inputs = ()


@pytest.mark.parametrize("values", [(), (0, 1), (True,), (-1,), (2,)])
def test_program_checks_input_values(values):
    bit = tf.FiniteType("bit", 2)
    graph = tf.Program((bit,), (), (tf.InputRef(0),))
    with pytest.raises((TypeError, ValueError)):
        graph.evaluate(values)
