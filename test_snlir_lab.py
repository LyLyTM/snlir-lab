import unittest
from fractions import Fraction as F

import snlir_lab as S


class TestEmission(unittest.TestCase):
    def test_changed_share(self):
        self.assertEqual(S.emission_arithmetic()["changed_share"], F(1, 16))

    def test_emitted(self):
        self.assertEqual(S.emission_arithmetic()["emitted_share"], F(7, 100))

    def test_uniform_saving(self):
        self.assertEqual(S.emission_arithmetic()["uniform_saving"],
                         F(15, 16))

    def test_excess(self):
        e = S.emission_arithmetic()
        self.assertEqual(e["excess_emitted_pt"], F(3, 4))
        self.assertEqual(e["emitted_over_changed"], F(28, 25))

    def test_equivalent_modules(self):
        self.assertEqual(
            S.emission_arithmetic()["equivalent_uniform_modules"],
            F(56, 25))


class TestTrail(unittest.TestCase):
    def test_decomposition_exact(self):
        self.assertEqual(S.trail_decomposition()["sum"], F(403, 100))

    def test_shares(self):
        t = S.trail_decomposition()
        self.assertEqual(t["visited_share"] + t["selection_share"], 1)
        self.assertAlmostEqual(float(t["visited_share"]), 0.618, places=3)

    def test_per_proposal(self):
        self.assertEqual(S.trail_decomposition()["per_proposal_avg"],
                         F(403, 1000))

    def test_relative_readings(self):
        r = S.trail_relative_readings()
        self.assertAlmostEqual(float(r[50] * 100), 8.06, places=2)


class TestRevisions(unittest.TestCase):
    def test_per_schedule(self):
        self.assertEqual(S.revision_census()["revisions_per_schedule"],
                         F(321, 7))


class TestController(unittest.TestCase):
    def test_ceiling(self):
        c = S.controller_ceiling()
        self.assertEqual(c["observed_difference"], 0)
        self.assertEqual(c["rule_of_three_failure_upper"], F(3, 64))

    def test_wilson_64(self):
        lo, hi = S.wilson(64, 64)
        self.assertAlmostEqual(lo, 94.3, places=1)
        self.assertAlmostEqual(hi, 100.0, places=1)


class TestEI(unittest.TestCase):
    def test_drop(self):
        e = S.ei_gap_arithmetic()
        self.assertEqual(e["drop_pt"], F(5, 2))
        self.assertAlmostEqual(float(e["relative_drop"] * 100), 39.8,
                               places=1)

    def test_total(self):
        self.assertEqual(S.ei_gap_arithmetic()["total_point_pairs"], 125)

    def test_sd_threshold(self):
        self.assertAlmostEqual(
            S.ei_gap_arithmetic()["max_sd_diff_for_t_significance"],
            8.80, places=2)

    def test_concentrated(self):
        c = S.concentrated_gain_example()
        self.assertEqual(c["pairs_improving_25pt"], 5)
        self.assertEqual(c["pairs_unchanged"], 45)


if __name__ == "__main__":
    unittest.main()
