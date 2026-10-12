"""Trusted finite codebooks; opaque bytes alone imply no security guarantee."""

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Mapping
from uuid import UUID, uuid4

from .semantics import FiniteType, _integer


@dataclass(frozen=True, slots=True)
class Space:
    type: FiniteType
    width_bytes: int
    identity: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        if not isinstance(self.type, FiniteType):
            raise TypeError("space type must be a finite type")
        _integer(self.width_bytes, minimum=1)
        if not isinstance(self.identity, UUID):
            raise TypeError("space identity must be a UUID")


def validate_word(space: Space, word: bytes) -> bytes:
    """Validate immutable bytes and exact space width; unknown words remain valid."""
    if not isinstance(word, bytes):
        raise TypeError("representation must be immutable bytes")
    if len(word) != space.width_bytes:
        raise ValueError("representation width does not match its space")
    return word


@dataclass(frozen=True, slots=True)
class Codebook:
    space: Space
    words: tuple[tuple[bytes, ...], ...]
    _decoder: Mapping[bytes, int] = field(init=False, repr=False, compare=False, hash=False)

    def __post_init__(self) -> None:
        if not isinstance(self.space, Space):
            raise TypeError("codebook space must be a representation space")
        object.__setattr__(self, "words", tuple(tuple(group) for group in self.words))
        if len(self.words) != self.space.type.cardinality:
            raise ValueError("codebook needs one class per latent value")
        decoder: dict[bytes, int] = {}
        for value, group in enumerate(self.words):
            if not group:
                raise ValueError("each latent value needs at least one representation")
            for word in group:
                validate_word(self.space, word)
                if word in decoder:
                    raise ValueError("codebook representations must be globally distinct")
                decoder[word] = value
        object.__setattr__(self, "_decoder", MappingProxyType(decoder))

    def encode(self, value: int, representation: int = 0) -> bytes:
        group = self.representations(value)
        return group[_integer(representation, maximum=len(group))]

    def representations(self, value: int) -> tuple[bytes, ...]:
        return self.words[self.space.type.validate(value)]

    def decode(self, word: bytes) -> int | None:
        return self._decoder.get(validate_word(self.space, word))
