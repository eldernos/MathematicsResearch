import unittest

from phase33_lambert import discrepancy_constants, incompatible_cycles, short_arc_controls


class Phase33LambertTests(unittest.TestCase):
    def test_charge_and_gap_constants(self):
        discrepancy_constants()

    def test_short_arcs(self):
        self.assertGreater(short_arc_controls(), 0)

    def test_incompatible_periods(self):
        self.assertEqual(incompatible_cycles(), 2032)
