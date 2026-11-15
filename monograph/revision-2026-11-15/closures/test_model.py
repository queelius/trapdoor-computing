"""Regression tests: repeated values, complete stopping, malformed graphs and key law."""
from collections import Counter
from dataclasses import replace
import itertools
import json
from pathlib import Path
import subprocess
import sys
import unittest
from model import Artifact, End, Noise, Node, Pad, build, decode, evaluate, walk


class ConstructionTests(unittest.TestCase):
    def example(self):
        return build((1, 1, 2), width=2, state_bits=3,
                     labels=(5, 2, 7), pads=(3, 0, 1))

    def test_repeated_payload_round_trip_and_exact_stop(self):
        a, secret = self.example()
        self.assertEqual(decode(a, secret), (1, 1, 2))
        self.assertEqual(tuple(e.state for e in walk(a)), (5, 2, 7, 0))
        self.assertEqual(a.entries, (Node(2, 1, 7), Node(5, 2, 2), Node(7, 3, 0)))
        self.assertIsInstance(walk(a)[-1].response, End)

    def test_empty_list(self):
        a, secret = build((), width=1, state_bits=1, labels=(), pads=())
        self.assertEqual(decode(a, secret), ())
        self.assertEqual(len(walk(a)), 1)
        self.assertIsInstance(evaluate(a, 0), End)
        self.assertIsInstance(evaluate(a, 1), Noise)

    def test_exhaustive_words_through_length_five(self):
        # Wrong order, dropped repetitions, premature stop, or bad xor fails.
        for n in range(6):
            for word in itertools.product(range(4), repeat=n):
                a, secret = build(word, width=2, state_bits=3,
                                  labels=tuple(range(1, n + 1)),
                                  pads=tuple(i % 4 for i in range(n)))
                self.assertEqual(decode(a, secret), word)
                self.assertEqual(len(walk(a)), n + 1)

    def test_capacity_boundary(self):
        a, secret = build((0, 0, 0), width=1, state_bits=2,
                          labels=(1, 2, 3), pads=(0, 1, 0))
        self.assertEqual(decode(a, secret), (0, 0, 0))
        with self.assertRaises(ValueError):
            build((0,) * 4, width=1, state_bits=2,
                  labels=(1, 2, 3, 4), pads=(0,) * 4)

    def test_invalid_builder_inputs(self):
        base = dict(payloads=(1,), width=2, state_bits=2, labels=(1,), pads=(0,))
        invalid = [dict(width=0), dict(state_bits=0), dict(width=True),
                   dict(payloads=(4,)), dict(payloads=(-1,)),
                   dict(payloads=(True,)), dict(labels=()), dict(pads=()),
                   dict(labels=(0,)), dict(labels=(4,)), dict(pads=(4,)),
                   dict(pads=(-1,))]
        for change in invalid:
            with self.subTest(change=change), self.assertRaises(ValueError):
                build(**(base | change))

    def test_occurrence_collision_rejected_before_dictionary_overwrite(self):
        with self.assertRaises(ValueError):
            build((1, 1, 2), width=2, state_bits=2,
                  labels=(1, 2, 1), pads=(0, 0, 0))

    def test_unknown_queries_do_not_masquerade_as_terminal(self):
        a, _ = self.example()
        self.assertIsInstance(evaluate(a, 1), Noise)
        self.assertIsInstance(evaluate(a, 0), End)
        self.assertEqual(evaluate(a, 5), Node(5, 2, 2))
        for bad in (-1, 8, True, '5'):
            with self.assertRaises(ValueError):
                evaluate(a, bad)

    def test_malformed_artifact_rejection(self):
        a, _ = self.example()
        variants = [replace(a, root=8), replace(a, root=0),
                    replace(a, root=1), replace(a, width=0),
                    replace(a, entries=(Node(5, 2, 5),)),  # cycle
                    replace(a, entries=(Node(5, 2, 1),)),  # dangling
                    replace(a, entries=(Node(5, 2, 0), Node(2, 1, 0))),  # orphan
                    replace(a, entries=(Node(5, 2, 0), Node(5, 1, 0))),
                    replace(a, entries=(Node(0, 0, 0),)),
                    replace(a, entries=(Node(5, 4, 0),)),
                    replace(a, entries=(Node(5, 2, 8),))]
        for broken in variants:
            with self.subTest(broken=broken), self.assertRaises(ValueError):
                walk(broken)
            with self.assertRaises(ValueError):
                evaluate(broken, 0)

    def test_wrong_secret_shape_rejected(self):
        a, secret = self.example()
        for bad in (secret[:-1], secret + (secret[0],),
                    (Pad(1, 0),) + secret[1:],
                    (Pad(secret[0].state, 4),) + secret[1:]):
            with self.assertRaises(ValueError):
                decode(a, bad)

    def test_tampering_is_not_authenticated(self):
        a, secret = self.example()
        corrupted = replace(a, entries=tuple(replace(e, token=e.token ^ 1)
                                             if e.state == 5 else e for e in a.entries))
        self.assertEqual(decode(corrupted, secret), (0, 1, 2))

    def test_secret_state_rejects_numeric_aliases_and_out_of_domain(self):
        a, _ = build((1,), width=1, state_bits=2, labels=(1,), pads=(0,))
        for state in (True, 1.0, -1, 4, '1'):
            with self.subTest(state=state), self.assertRaises(ValueError):
                decode(a, (Pad(state, 0),))


class LawTests(unittest.TestCase):
    def test_full_artifact_law_equal_for_all_words_of_each_length(self):
        # Omitting independent pads or deriving labels from payloads breaks equality.
        for n in range(4):
            baseline = None
            for word in itertools.product(range(2), repeat=n):
                law = Counter()
                for labels in itertools.permutations(range(1, 4), n):
                    for pads in itertools.product(range(2), repeat=n):
                        a, secret = build(word, width=1, state_bits=2,
                                          labels=labels, pads=pads)
                        self.assertEqual(decode(a, secret), word)
                        law[(a, walk(a), tuple(evaluate(a, q) for q in range(4)))] += 1
                if baseline is None:
                    baseline = law
                self.assertEqual(law, baseline)
                self.assertEqual(set(law.values()), {1})

    def test_reused_pad_exposes_payload_xor(self):
        # Same pad is deliberately a negative control, outside the positive law.
        for word in itertools.product(range(4), repeat=2):
            for key in range(4):
                a, _ = build(word, width=2, state_bits=2,
                             labels=(1, 2), pads=(key, key))
                self.assertEqual(a.entries[0].token ^ a.entries[1].token,
                                 word[0] ^ word[1])

    def test_original_xor_recurrence_cancels_every_hash(self):
        for start in range(8):
            for hash_a in range(8):
                k1 = start ^ hash_a
                k2 = k1 ^ hash_a
                self.assertEqual(k2, start)
                constraints = {start: 'a', k1: 'a'}
                self.assertNotEqual(constraints[k2], 'b')


class ReproductionTests(unittest.TestCase):
    def test_command_reports_exact_world_counts_and_controls(self):
        raw = subprocess.check_output([sys.executable, str(Path(__file__).with_name('reproduce.py'))], text=True)
        report = json.loads(raw)
        self.assertEqual(report['total_worlds'], 493)
        self.assertEqual([row['complete_observations'] for row in report['laws']], [1, 6, 24, 48])
        self.assertEqual(report['controls']['independent']['tv'], '0')
        self.assertEqual(report['controls']['shared']['tv'], '1')
        self.assertEqual(report['example']['decoded'], [1, 1, 2])


if __name__ == '__main__':
    unittest.main()
