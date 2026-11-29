"""Finite checks of the correction witnesses, not a security proof."""
import unittest
from collections import Counter
from fractions import Fraction

from witnesses import conditional_entropy, posterior_counts, tv, run_witnesses


class ProbabilityTests(unittest.TestCase):
    def test_conditional_entropy_independence_and_revelation(self):
        independent = [(x, y) for x in range(4) for y in range(2)]
        self.assertAlmostEqual(conditional_entropy(independent), 2)
        self.assertEqual(conditional_entropy([(x, x) for x in range(4)]), 0)

    def test_weighted_fibers_are_not_averaged_uniformly(self):
        observations = [(0, 'a'), (1, 'a'), (0, 'b')]
        self.assertAlmostEqual(conditional_entropy(observations), 2 / 3)
        self.assertEqual(posterior_counts(observations)['a'], Counter({0: 1, 1: 1}))

    def test_empty_model_is_rejected(self):
        with self.assertRaises(ValueError):
            conditional_entropy([])

    def test_total_variation_uses_common_union_support(self):
        self.assertEqual(tv({0: Fraction(1)}, {1: Fraction(1)}), 1)
        self.assertEqual(tv({0: Fraction(1, 2), 1: Fraction(1, 2)},
                            {0: Fraction(1, 4), 1: Fraction(1, 4),
                             2: Fraction(1, 4), 3: Fraction(1, 4)}), Fraction(1, 2))


class WitnessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = run_witnesses()

    def test_support_gap_and_singleton(self):
        result = self.results['support']
        self.assertEqual(result['image_tv'], '0')
        self.assertEqual(result['ambient_tv'], '1/2')
        self.assertEqual(result['image_entropy_bits'], 1)
        self.assertEqual(result['ambient_normalized_entropy'], 0.5)
        self.assertIsNone(result['singleton_entropy_ratio'])

    def test_uniform_token_leaks_tag(self):
        result = self.results['tag']
        self.assertEqual(result['token_counts'], [2, 2, 2, 2])
        self.assertEqual(result['tag_residual_bits'], 0)
        self.assertEqual(result['hidden_bit_residual_bits'], 1)

    def test_labeled_transcript_exceeds_orbit_bound(self):
        result = self.results['orbit_translations_4bit']
        self.assertEqual(result['worlds'], 256)
        self.assertEqual(result['max_orbit'], 2)
        self.assertEqual(result['bare_token_residual_bits'], 4)
        self.assertEqual(result['full_view_residual_bits'], 1)
        self.assertEqual(result['posterior_support_sizes'], [2])
        self.assertTrue(result['uniform_posteriors'])

    def test_all_permutations_small_case(self):
        result = self.results['orbit_all_permutations_3bit']
        self.assertEqual(result['worlds'], 322560)
        self.assertEqual(result['bare_token_residual_bits'], 3)
        self.assertEqual(result['full_view_residual_bits'], 1)
        self.assertEqual(result['max_orbit'], 2)
        self.assertTrue(result['uniform_posteriors'])

    def test_rekey_unordered_pair_recovers_all_bits(self):
        result = self.results['rekey']
        self.assertEqual(result['single_token_residual_bits'], [2, 2])
        self.assertEqual(result['unordered_pair_residual_bits'], 0)
        self.assertTrue(result['translation_correct_everywhere'])

    def test_repeated_payload_cancellation_every_hash(self):
        result = self.results['xor_list']
        self.assertEqual(result['tested_initial_key_hash_pairs'], 256)
        self.assertEqual(result['returned_to_start'], 256)


if __name__ == '__main__':
    unittest.main()
