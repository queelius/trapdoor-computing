"""Structural GF(2) span calculations and an explicitly conditional exact law."""
from dataclasses import dataclass
from fractions import Fraction

from ..contracts import Evidence, EvidenceKind
from ..representations import Codebook, validate_word
from ..semantics import _integer


def gf2_basis(stored_words: tuple[bytes, ...]) -> tuple[bytes, ...]:
    """Return independent byte words, preserving width; empty input has rank zero."""
    words = tuple(stored_words)
    if not words:
        return ()
    if not isinstance(words[0], bytes):
        raise TypeError('stored words must be immutable bytes')
    width = len(words[0])
    if width == 0:
        raise ValueError('stored words must be nonempty')
    pivots: dict[int, int] = {}
    for word in words:
        if not isinstance(word, bytes):
            raise TypeError('stored words must be immutable bytes')
        if len(word) != width:
            raise ValueError('stored words must share a width')
        value = int.from_bytes(word, 'big')
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return tuple(value.to_bytes(width, 'big') for _, value in sorted(pivots.items(), reverse=True))


def gf2_rank(stored_words: tuple[bytes, ...]) -> int:
    return len(gf2_basis(stored_words))


@dataclass(frozen=True, slots=True)
class SpanOutputLaw:
    rank: int
    span_size: int
    decoded_masses: tuple[Fraction, ...]
    rejection_mass: Fraction
    evidence: tuple[Evidence, ...]


def idealized_output_law(stored_words: tuple[bytes, ...], codebook: Codebook, max_words: int = 65_536) -> SpanOutputLaw:
    """Decode a uniform draw from the span; does not model actual query hashing."""
    _integer(max_words, minimum=1)
    words = tuple(validate_word(codebook.space, word) for word in stored_words)
    basis = gf2_basis(words)
    size = 1 << len(basis)
    if size > max_words:
        raise ValueError(f'span has {size} words, exceeding limit {max_words}')
    span = [0]
    for word in basis:
        value = int.from_bytes(word, 'big')
        span.extend(item ^ value for item in tuple(span))
    counts = [0] * codebook.space.type.cardinality
    rejected = 0
    for value in span:
        decoded = codebook.decode(value.to_bytes(codebook.space.width_bytes, 'big'))
        if decoded is None:
            rejected += 1
        else:
            counts[decoded] += 1
    return SpanOutputLaw(
        len(basis), size, tuple(Fraction(count, size) for count in counts), Fraction(rejected, size),
        (Evidence(EvidenceKind.MODEL_CONDITIONAL, 'Exact decoded masses for a uniform draw from the stored-word span.', assumptions=('The output is sampled uniformly from the GF(2) span of the supplied stored words.', 'The supplied codebook is the decoder.', 'No claim about actual ribbon non-member or adaptive query distributions.')),),
    )
