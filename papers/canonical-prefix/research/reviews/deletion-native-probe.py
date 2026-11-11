#!/usr/bin/env python3
"""Counterexample probe for the unchanged pinned TFR1 native ribbon bridge.

Run with the bridge executable as the sole argument. This is a research probe,
not a deletion API. The native builder supplies the initial state; documented
pinned serialization is used to distinguish zeroing, omission, and compaction.
All checks are exact assertions. The 257-query observations supplement the
all-keys proof for the compacted state; they do not establish uniformity.
"""
from dataclasses import dataclass, replace
import json
from pathlib import Path
import struct
import subprocess
import sys


U64 = struct.Struct('>Q')
HEADER = struct.Struct('<IQQQQ')
WORD = struct.Struct('<I')
E = 1 << 31
F = 1 << 30


def blob(value: bytes) -> bytes:
    return U64.pack(len(value)) + value


def call(executable: Path, mode: str, payload: bytes) -> subprocess.CompletedProcess:
    return subprocess.run([str(executable.resolve()), mode], input=b'TFR1' + payload,
                          capture_output=True, check=False)


def checked(result: subprocess.CompletedProcess) -> bytes:
    assert result.returncode == 0, result.stderr.decode()
    assert result.stdout[:4] == b'TFR1'
    return result.stdout[4:]


def read_blob(data: bytes, offset: int) -> tuple[bytes, int]:
    size, = U64.unpack_from(data, offset)
    end = offset + U64.size + size
    assert end <= len(data)
    return data[offset + U64.size:end], end


@dataclass(frozen=True)
class Artifact:
    width: int
    seed: int
    rows: int
    keys: int
    count: int
    words: tuple[int, ...]

    @classmethod
    def parse(cls, data: bytes) -> 'Artifact':
        fields = HEADER.unpack_from(data)
        words = tuple(word for word, in WORD.iter_unpack(data[HEADER.size:]))
        artifact = cls(*fields, words)
        assert artifact.width == 32
        assert artifact.rows == artifact.count == len(words)
        assert artifact.rows >= max(64, artifact.keys)
        return artifact

    def serialize(self) -> bytes:
        return HEADER.pack(self.width, self.seed, self.rows, self.keys, self.count) + b''.join(
            WORD.pack(word) for word in self.words)


def build(executable: Path, pairs: tuple[tuple[bytes, int], ...]) -> Artifact:
    result = checked(call(executable, 'build', U64.pack(len(pairs)) + b''.join(
        blob(key) + blob(value.to_bytes(4, 'big')) for key, value in pairs)))
    serialized, end = read_blob(result, 0)
    assert end == len(result)
    return Artifact.parse(serialized)


def apply(executable: Path, artifact: Artifact, keys: tuple[bytes, ...]) -> tuple[int, ...]:
    result = checked(call(executable, 'apply', blob(artifact.serialize()) + U64.pack(len(keys))
                          + b''.join(blob(key) for key in keys)))
    count, = U64.unpack_from(result)
    assert count == len(keys)
    offset = U64.size
    outputs = []
    for _ in keys:
        word, offset = read_blob(result, offset)
        assert len(word) == 4
        outputs.append(int.from_bytes(word, 'big'))
    assert offset == len(result)
    return tuple(outputs)


def basis(words: tuple[int, ...]) -> tuple[int, ...]:
    pivots = {}
    for value in words:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    # Reduce lower pivot bits so equality of returned bases means equality of
    # spans, regardless of order or which physical combinations the solver used.
    for pivot in sorted(pivots):
        for higher in sorted(pivots):
            if higher > pivot and pivots[higher] & (1 << pivot):
                pivots[higher] ^= pivots[pivot]
    return tuple(pivots[pivot] for pivot in sorted(pivots, reverse=True))


def describe(artifact: Artifact) -> dict:
    return {'rows': artifact.rows, 'keys': artifact.keys, 'seed': artifact.seed,
            'nonzero_words': [[index, hex(word)] for index, word in enumerate(artifact.words) if word],
            'basis': [hex(word) for word in basis(artifact.words)]}


def main() -> None:
    executable = Path(sys.argv[1])
    assert basis((E ^ F, F)) == basis((E, F)) == (E, F)
    assert basis((0, E, E)) == (E,)
    # With one RHS and zero free variables, exactly one solution cell is E.
    # A legal window starts at either 0 or 1 when nrows=65. Find start 0 through
    # the actual builder rather than recreating the native key fingerprint.
    for candidate in range(256):
        member = f'probe-member-{candidate}'.encode()
        initial = build(executable, ((member, E),))
        if initial.words[0] == E:
            break
    else:
        raise AssertionError('no start-zero member found within probe cap')
    assert initial.rows == 65 and initial.keys == 1
    assert initial.words == (E,) + (0,) * 64
    assert apply(executable, initial, (member,)) == (E,)
    queries = (b'',) + tuple(f'probe-nonmember-{i}'.encode() for i in range(256))
    assert member not in queries

    # Zeroing a free cell keeps layout, address geometry, and function unchanged.
    free_zeroed = replace(initial, words=initial.words[:-1] + (0,))
    assert apply(executable, initial, queries) == apply(executable, free_zeroed, queries)

    # Raw omission fails the bridge's count/length invariant.
    truncated = initial.serialize()[:-4]
    rejected = call(executable, 'apply', blob(truncated) + U64.pack(1) + blob(queries[0]))
    assert rejected.returncode != 0 and rejected.stdout == b''
    assert rejected.stderr.strip() == b'invalid native artifact layout'

    # Compacting the omitted zero cell and adjusting both exact metadata fields
    # is accepted, but changes row_spec_for: 64 rows force start=0 for every key.
    compacted = replace(initial, rows=64, count=64, words=initial.words[:-1])
    assert basis(initial.words) == basis(compacted.words) == (E,)
    compacted_outputs = apply(executable, compacted, queries)
    assert compacted_outputs == (E,) * len(queries)

    # Zeroing the occupied cell is accepted and yields the zero map instead.
    occupied_zeroed = replace(initial, words=(0,) * len(initial.words))
    assert apply(executable, occupied_zeroed, queries) == (0,) * len(queries)

    # Row-set deletion with rebuild produces a new solution; logical values are
    # not physical cells, although both full spans agree before/after rebuild.
    pairs = ((b'logical-row-a', E), (b'logical-row-b', F))
    two_rows = build(executable, pairs)
    rebuilt = build(executable, pairs[1:])
    assert basis(two_rows.words) == basis(tuple(value for _, value in pairs))
    assert basis(rebuilt.words) == (F,)
    assert apply(executable, two_rows, tuple(key for key, _ in pairs)) == (E, F)
    assert apply(executable, rebuilt, (pairs[1][0],)) == (F,)
    empty_rebuild = call(executable, 'build', U64.pack(0))
    assert empty_rebuild.returncode != 0

    before_outputs = apply(executable, initial, queries)
    report = {
        'bridge': str(executable.resolve()),
        'pin': 'be92fa6f1ea982f0758851e830e3a9aee94ee357',
        'initial_builder_member': member.decode(),
        'initial_builder_state': describe(initial),
        'initial_query_counts_empirical': {hex(word): before_outputs.count(word) for word in set(before_outputs)},
        'free_cell_raw_omission': rejected.stderr.decode().strip(),
        'compacted_state': describe(compacted),
        'compacted_query_counts': {hex(E): len(compacted_outputs)},
        'exact_all_keys_proof': 'nrows=64 => start=0; coeffs|=1 => cell0 always selected; all other cells zero => lookup=0x80000000 for every key',
        'prefix_decoder': {'leaves': ['0', '1'], 'operation': 'most significant bit'},
        'compacted_decoded_law_exact': ['0', '1'],
        'uniform_span_decoded_law_exact': ['1/2', '1/2'],
        'tv_exact': '1/2',
        'logical_full_state': describe(two_rows),
        'logical_delete_a_rebuild_state': describe(rebuilt),
        'empty_logical_rebuild': empty_rebuild.stderr.decode().strip(),
        'assertions': 'passed',
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
