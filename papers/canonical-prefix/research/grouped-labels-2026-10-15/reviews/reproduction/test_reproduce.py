"""Behavioral tests with small, hand-checked independent fixtures."""

import unittest
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import reproduce


class ExactHelpersTests(unittest.TestCase):
    def test_generated_support_includes_zero_and_removes_linear_dependence(self):
        # Catches sampling only nonzero words and counting generators as rank.
        self.assertEqual(reproduce.generated_support(()), (0,))
        self.assertEqual(reproduce.generated_support((3, 5, 6)), (0, 3, 5, 6))

    def test_subspace_enumeration_matches_literal_rank_counts(self):
        # Catches duplicate spans, omitted dimensions, and accidental affine sets.
        expected = {
            0: [1], 1: [1, 1], 2: [1, 3, 1],
            3: [1, 7, 7, 1], 4: [1, 15, 35, 15, 1],
            5: [1, 31, 155, 155, 31, 1],
        }
        for width, counts in expected.items():
            with self.subTest(width=width):
                spaces = reproduce.all_subspaces(width)
                self.assertEqual(len(spaces), sum(counts))
                self.assertEqual(len(set(spaces)), sum(counts))
                actual = [sum(len(space) == 2 ** rank for space in spaces)
                          for rank in range(width + 1)]
                self.assertEqual(actual, counts)
                for support in spaces:
                    self.assertIn(0, support)
                    self.assertTrue(all(a ^ b in support for a in support for b in support))

    def test_support_test_rejects_affine_and_nonlinear_supports(self):
        # Catches treating an affine coset or an arbitrary size-four set as linear.
        self.assertEqual(reproduce.linear_obstruction((1, 2)), ("missing_zero",))
        self.assertEqual(reproduce.linear_obstruction(()), ("missing_zero",))
        self.assertEqual(reproduce.linear_obstruction((0, 1, 2, 4)), ("xor", 1, 2, 3))
        self.assertIsNone(reproduce.linear_obstruction((0,)))
        self.assertIsNone(reproduce.linear_obstruction((0, 1, 2, 3)))

    def test_quadratic_labels_use_adjacent_bit_products_with_xor(self):
        # In particular 15 has two products equal to one, hence label zero.
        actual = [word for word in range(16) if reproduce.quadratic_label(word, 2)]
        self.assertEqual(actual, [3, 7, 11, 12, 13, 14])
        self.assertEqual(reproduce.quadratic_label(0, 0), 0)

    def test_probability_counts_zero_as_uniform_source_element(self):
        # Catches the incorrect nonzero-only probability 1 instead of 1/2.
        self.assertEqual(reproduce.exact_probability((0, 3), {3}), Fraction(1, 2))
        self.assertEqual(reproduce.exact_probability(tuple(range(16)),
                                                   {3, 7, 11, 12, 13, 14}),
                         Fraction(3, 8))

    def test_color_oracle_counts_assignments_without_matroid_reduction(self):
        # K5 cannot use four colors; deleting one edge forces its endpoints equal.
        complete = tuple((i, j) for i in range(5) for j in range(i + 1, 5))
        self.assertEqual(reproduce.proper_four_colorings(5, complete), (0, None))
        count, witness = reproduce.proper_four_colorings(5, complete[:-1])
        self.assertEqual(count, 24)
        self.assertTrue(all(witness[i] != witness[j] for i, j in complete[:-1]))
        self.assertEqual(reproduce.proper_four_colorings(5, ())[0], 1024)

    def test_refinement_supports_enumerate_origin_present_and_absent_cases(self):
        # Catches silently excluding affine candidates before the explicit test.
        self.assertEqual(tuple(reproduce.refinement_supports(2, 1, {3}, Fraction(1, 2))),
                         ((0, 3), (1, 3), (2, 3)))
        self.assertEqual(tuple(reproduce.refinement_supports(2, 1, {3}, Fraction(3, 4))), ())
        self.assertEqual(tuple(reproduce.refinement_supports(2, 2, {1, 2, 3},
                                                            Fraction(3, 4))),
                         ((0, 1, 2, 3),))

    def test_spectrum_retains_probabilities_and_dimensions(self):
        # Catches merging dimensions or losing rank zero when grouping equal laws.
        spaces = ((0,), (0, 1), (0, 2), (0, 3), (0, 1, 2, 3))
        self.assertEqual(reproduce.law_spectrum(spaces, {2, 3}),
                         {Fraction(0): {0: 1, 1: 1}, Fraction(1, 2): {1: 2, 2: 1}})


class EndToEndTests(unittest.TestCase):
    def test_all_declared_checks_save_reconstructible_exact_records(self):
        # Catches omitted cases, an incorrectly accepted negative case, loss of
        # exact rational values, and unwritten or unparseable output artifacts.
        with TemporaryDirectory() as temporary:
            summary = reproduce.run_checks(Path(temporary))
            self.assertIn("sparse", summary)
            self.assertEqual(summary["mismatch_count"], 0)
            self.assertEqual(summary["sparse"]["instances"], 138)
            self.assertEqual(summary["sparse"]["targets"], 402)
            self.assertEqual(summary["sparse"]["feasible_targets"], 201)
            self.assertEqual(summary["graphs"]["instances"], 1024)
            self.assertEqual(summary["graphs"]["source_laws"], 382976)
            self.assertEqual(summary["graphs"]["negative_graph_masks"], [1023])
            self.assertEqual(summary["quadratic"]["subspaces"], 73)
            self.assertEqual(summary["quadratic_refinements"]["candidates"], 5040)
            self.assertEqual(summary["quadratic_refinements"]["missing_zero"], 2520)
            self.assertEqual(summary["quadratic_refinements"]["xor_failure"], 2520)
            self.assertEqual(summary["quadratic_refinements"]["linear"], 0)
            self.assertEqual(summary["selected_m3"]["witnesses"], 7)
            self.assertEqual(summary["quadratic"]["minimum_ranks"]["0"], [[0, 1, 0]])
            self.assertEqual(summary["quadratic"]["minimum_ranks"]["1"],
                             [[0, 1, 0], [1, 4, 2], [1, 2, 1]])
            expected_m2 = [[0, 1, 0], [1, 4, 2], [3, 8, 4], [1, 2, 1], [3, 4, 2]]
            self.assertEqual(summary["quadratic"]["minimum_ranks"]["2"], expected_m2)
            for artifact in summary["artifacts"]:
                path = Path(temporary) / artifact["path"]
                self.assertTrue(path.is_file())
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), artifact["sha256"])
                records = [json.loads(line) for line in path.read_text().splitlines()]
                self.assertEqual(len(records), artifact["records"])
            saved = json.loads((Path(temporary) / "summary.json").read_text())
            self.assertEqual(saved, summary)


if __name__ == "__main__":
    unittest.main()
