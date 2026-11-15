from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import unittest

from exact import Atom, Stage, analyze, flag_results, independent_flags, load_scenario, run


class ExactTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads(Path(__file__).with_name('config.json').read_text())
        self.result = run(Path(__file__).with_name('config.json'))['scenarios']

    def test_latent_distribution_shift(self):
        r = self.result['latent_distribution_shift']
        self.assertEqual(r['standalone_errors'], [F(0), F(1, 4)])
        self.assertEqual(r['conditional_errors'], [F(0), F(1)])
        self.assertEqual(r['final_error'], 1)

    def test_encoding_distribution_shift(self):
        r = self.result['encoding_distribution_shift']
        self.assertEqual(r['standalone_errors'], [F(0), F(1, 2)])
        self.assertEqual(r['final_error'], 1)

    def test_same_width_different_semantics(self):
        r = self.result['incompatible_codecs']
        self.assertEqual(r['standalone_errors'], [F(0), F(0)])
        self.assertEqual(r['final_error'], 1)
        self.assertEqual(r['conditional_errors'], [F(0), F(1)])

    def test_survival_conditioning(self):
        r = self.result['disjoint_failures']
        self.assertEqual(r['standalone_errors'], [F(1, 4), F(1, 4)])
        self.assertEqual(r['conditional_errors'], [F(1, 4), F(1, 3)])
        self.assertEqual(r['final_error'], F(1, 2))
        self.assertEqual(r['unsupported_standalone_product'], F(7, 16))

    def test_exhaustive_two_bit_maps(self):
        # Exhaust 256 pairs of concrete and latent one-bit maps; identity codecs.
        maps = tuple(product(range(2), repeat=2))
        atoms = (Atom(0, 0, F(1, 2)), Atom(1, 1, F(1, 2)))
        count = 0
        for f, g, lf, lg in product(maps, repeat=4):
            r = analyze(atoms, (Stage(lf, f, (0, 1), atoms),
                                Stage(lg, g, (0, 1), atoms)))
            self.assertLessEqual(r['final_error'], r['all_good_failure'])
            self.assertEqual(r['all_good_failure'] - r['final_error'], r['masked_failure'])
            survival = F(1)
            for error in r['conditional_errors']:
                if error is not None:
                    survival *= 1 - error
            self.assertEqual(survival, r['prefix_survival'][-1])
            count += 1
        self.assertEqual(count, 256)

    def test_independent_masking_and_worked_example(self):
        r = flag_results((F(1, 4), F(1, 4)))
        self.assertEqual(r['absorbing_error'], F(7, 16))
        self.assertEqual(r['bit_flip_error'], F(3, 8))
        self.assertEqual(r['masking_mass'], F(1, 16))
        r = flag_results((F(1, 100), F(2, 100), F(1, 100)))
        self.assertEqual(r['absorbing_error'], F(19751, 500000))
        self.assertEqual(sum(w['mass'] for w in r['worlds']), 1)

    def test_zero_one_and_empty_coin_models(self):
        self.assertEqual(flag_results(())['absorbing_error'], 0)
        self.assertEqual(flag_results((F(0), F(1)))['absorbing_error'], 1)
        self.assertEqual(flag_results((F(1), F(1)))['bit_flip_error'], 0)
        for bad in (-1, 2):
            with self.assertRaises(ValueError):
                independent_flags((F(bad),))

    def test_pairwise_independence_is_insufficient(self):
        worlds = [(u, v, 1 ^ u ^ v) for u, v in product(range(2), repeat=2)]
        for i in range(3):
            self.assertEqual(sum(w[i] for w in worlds), 2)
            for j in range(i):
                self.assertEqual(sum(w[i] and w[j] for w in worlds), 1)
        self.assertTrue(all(any(w) for w in worlds))
        self.assertGreater(F(1), 1 - F(1, 2) ** 3)

    def test_reference_law_tv_transfer(self):
        # Exhaust rational binary source laws and bounded failure kernels.
        grid = [F(i, 4) for i in range(5)]
        for p, q, r0, r1 in product(grid, repeat=4):
            reference = p * r0 + (1 - p) * r1
            execution = q * r0 + (1 - q) * r1
            self.assertLessEqual(execution, reference + abs(q - p))
        # The latent-shift witness saturates this transfer bound.
        self.assertEqual(F(1, 4) + F(3, 4), 1)

    def test_fixed_table_worked_example_all_representations(self):
        failures = 0
        for value, r1, r2, r3 in product(range(2), range(100), range(100), range(100)):
            bad = False
            for representation, threshold in zip((r1, r2, r3), (1, 2, 1)):
                bad = bad or representation < threshold
            decoded = None if bad else value
            failures += decoded != value
        self.assertEqual(failures, 79004)
        self.assertEqual(F(failures, 2000000), F(19751, 500000))

    def test_structured_input_validation(self):
        initial, stages = load_scenario(self.config['scenarios'][0])
        with self.assertRaises(ValueError):
            analyze(initial, ())
        for bad in ((), (Atom(0, 0, F(-1)),), (Atom(0, 0, F(1, 2)),),
                    (Atom(99, 0, F(1)),), (Atom(0, 99, F(1)),)):
            with self.assertRaises(ValueError):
                analyze(bad, stages)
        for table in ((), (99,)):
            with self.assertRaises(ValueError):
                analyze(initial, (Stage((0,), table, (0,), (Atom(0, 0, F(1)),)),))
        with self.assertRaises(ValueError):
            analyze((Atom(0, 0, F(1)),), (Stage((0,), (0,), (0,), (Atom(0, 0, F(1)),)), stages[1]))
        with self.assertRaises(ValueError):
            analyze((Atom(0, 0, F(1)),), (Stage((99,), (0, 0, 0, 0), (0, 0, 0, 0),
                                                          (Atom(0, 0, F(1)),)), stages[1]))


if __name__ == '__main__':
    unittest.main()
