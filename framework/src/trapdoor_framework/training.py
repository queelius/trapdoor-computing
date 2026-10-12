"""Bounded representation expansion and unambiguous ordered byte-tuple framing."""

from itertools import product
from math import prod

from .representations import Codebook
from .semantics import FiniteFunction, _integer


def frame_inputs(inputs: tuple[bytes, ...]) -> bytes:
    """Frame arity then each word length as unsigned 64-bit big-endian integers."""
    inputs = tuple(inputs)
    parts = [len(inputs).to_bytes(8, "big")]
    for word in inputs:
        if not isinstance(word, bytes):
            raise TypeError("framed inputs must be immutable bytes")
        parts.extend((len(word).to_bytes(8, "big"), word))
    return b"".join(parts)


def training_rows(
    function: FiniteFunction, input_codebooks: tuple[Codebook, ...],
    output_codebook: Codebook, max_rows: int = 100_000,
) -> tuple[tuple[tuple[bytes, ...], bytes], ...]:
    """Expand all input representatives, selecting the first output representative.

    Rows follow lexicographic latent-input order, then each representation product.
    The positive row cap is checked before evaluating or allocating the expansion.
    """
    _integer(max_rows, minimum=1)
    input_codebooks = tuple(input_codebooks)
    if len(input_codebooks) != len(function.inputs):
        raise ValueError("input codebook count does not match function arity")
    if any(book.space.type != domain for book, domain in zip(input_codebooks, function.inputs)):
        raise ValueError("input codebook has the wrong nominal type")
    if output_codebook.space.type != function.output:
        raise ValueError("output codebook has the wrong nominal type")
    count = prod(sum(len(group) for group in book.words) for book in input_codebooks)
    if count > max_rows:
        raise ValueError(f"training expansion needs {count} rows, exceeding limit {max_rows}")
    rows: list[tuple[tuple[bytes, ...], bytes]] = []
    for values in product(*(range(domain.cardinality) for domain in function.inputs)):
        output = output_codebook.encode(function.evaluate(values))
        groups = tuple(book.representations(value) for book, value in zip(input_codebooks, values))
        rows.extend((tuple(words), output) for words in product(*groups))
    return tuple(rows)
