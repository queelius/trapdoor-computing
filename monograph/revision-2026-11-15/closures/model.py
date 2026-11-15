"""Exact finite list model, not a cipher-map backend or encryption library.

The trusted caller supplies an injective sequence of occurrence labels and a
pad per occurrence. The exact secrecy law additionally requires uniformly
sampled labels and independent uniform pads; build() cannot certify randomness.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Node:
    state: int
    token: int
    successor: int


@dataclass(frozen=True)
class End:
    pass


@dataclass(frozen=True)
class Noise:
    pass


@dataclass(frozen=True)
class Event:
    state: int
    response: Node | End | Noise


@dataclass(frozen=True)
class Artifact:
    width: int
    state_bits: int
    root: int
    entries: tuple[Node, ...]


@dataclass(frozen=True)
class Pad:
    state: int
    word: int


def _bounded(value: int, limit: int) -> bool:
    return type(value) is int and 0 <= value < limit


def _dimensions(width: int, state_bits: int) -> None:
    if type(width) is not int or type(state_bits) is not int or min(width, state_bits) < 1:
        raise ValueError('width and state_bits must be positive integers')


def _ordered_nodes(a: Artifact) -> tuple[Node, ...]:
    """Validate a single whole list, including unreachable entries and cycles."""
    _dimensions(a.width, a.state_bits)
    state_limit, token_limit = 1 << a.state_bits, 1 << a.width
    if not _bounded(a.root, state_limit):
        raise ValueError('root outside state domain')
    rows = {}
    for node in a.entries:
        if not _bounded(node.state, state_limit) or node.state == 0:
            raise ValueError('node needs a nonterminal state')
        if node.state in rows:
            raise ValueError('occurrence state collision')
        if not _bounded(node.token, token_limit) or not _bounded(node.successor, state_limit):
            raise ValueError('token or successor outside its domain')
        rows[node.state] = node
    ordered, seen, state = [], set(), a.root
    while state != 0:
        if state in seen:
            raise ValueError('cycle cannot encode a finite terminated list')
        if state not in rows:
            raise ValueError('dangling successor or root')
        seen.add(state)
        node = rows[state]
        ordered.append(node)
        state = node.successor
    if len(seen) != len(rows):
        raise ValueError('unreachable entries or premature terminal')
    return tuple(ordered)


def build(payloads: tuple[int, ...], *, width: int, state_bits: int,
          labels: tuple[int, ...], pads: tuple[int, ...]) -> tuple[Artifact, tuple[Pad, ...]]:
    """Trusted deterministic builder, parameterized by realized randomness/keys."""
    _dimensions(width, state_bits)
    n = len(payloads)
    if n > (1 << state_bits) - 1:
        raise ValueError('insufficient distinct nonterminal states')
    if len(labels) != n or len(pads) != n:
        raise ValueError('one state and one pad required per occurrence')
    if any(not _bounded(v, 1 << width) for v in payloads + pads):
        raise ValueError('payload or pad outside width')
    entries = tuple(Node(labels[i], payloads[i] ^ pads[i],
                         labels[i + 1] if i + 1 < n else 0) for i in range(n))
    a = Artifact(width, state_bits, labels[0] if n else 0,
                 tuple(sorted(entries, key=lambda e: e.state)))
    _ordered_nodes(a)  # Never turn collision-bearing rows directly into a dictionary.
    secret = tuple(Pad(label, pad) for label, pad in zip(labels, pads))
    return a, secret


def evaluate(a: Artifact, state: int) -> Node | End | Noise:
    """Total on the declared state domain; tags deliberately expose validity."""
    ordered = _ordered_nodes(a)
    if not _bounded(state, 1 << a.state_bits):
        raise ValueError('query outside declared state domain')
    if state == 0:
        return End()
    return next((node for node in ordered if node.state == state), Noise())


def walk(a: Artifact) -> tuple[Event, ...]:
    """Entire traversal, including its separately observable terminal query."""
    return tuple(Event(node.state, node) for node in _ordered_nodes(a)) + (Event(0, End()),)


def decode(a: Artifact, secret: tuple[Pad, ...]) -> tuple[int, ...]:
    """Trusted decoding; this checks structure, not integrity or key correctness."""
    ordered = _ordered_nodes(a)
    pads = {}
    for key in secret:
        if (not _bounded(key.state, 1 << a.state_bits) or key.state in pads
                or not _bounded(key.word, 1 << a.width)):
            raise ValueError('invalid or duplicate secret state, or pad outside width')
        pads[key.state] = key.word
    if set(pads) != {node.state for node in ordered}:
        raise ValueError('secret must cover exactly the occurrence states')
    return tuple(node.token ^ pads[node.state] for node in ordered)
