import unittest

from phase32_certificates import (
    factorial_summary,
    lambert_constants,
    power_radix_controls,
    sharp_pair_controls,
    signed_midpoint_summary,
    taylor_summary,
)


class Phase32Certificates(unittest.TestCase):
    def test_lambert_constants(self):
        lambert_constants()

    def test_short_arcs(self):
        self.assertGreater(power_radix_controls(), 0)

    def test_sharp_collision_bound(self):
        sharp_pair_controls()

    def test_actual_factorial_clocks(self):
        for base in (2, 6, 10):
            blocks, corrections, mixed, internal = factorial_summary(base, 257)
            self.assertGreater(blocks, corrections)
            self.assertGreaterEqual(mixed, internal)

    def test_actual_taylor_clock(self):
        self.assertEqual(taylor_summary((1024,)), [(1024, ((246, 260, 261, 248), 257741))])

    def test_signed_midpoint_terms(self):
        for _, sites, actual in signed_midpoint_summary(2048):
            self.assertGreater(sites, 0)
            self.assertLessEqual(actual, sites)


if __name__ == "__main__":
    unittest.main()
