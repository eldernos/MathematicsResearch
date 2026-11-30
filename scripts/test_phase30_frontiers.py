"""Regression checks for the supplied probe's provenance and frontier conventions."""

import hashlib
from fractions import Fraction
from itertools import product
from math import floor
from pathlib import Path
import tomllib
import unittest

import phase29_convergence_dynamics_probe as probe

ROOT = Path(__file__).resolve().parents[1]


class FrontierRecords(unittest.TestCase):
    def test_coordinator_source(self):
        data = Path(probe.__file__).read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(),
                         "864c83832de3c1ad8d006245a13a21386b210112420f4fd6bd6ad79599b35437")

    def test_frontier_schema_and_references(self):
        atlas_dir = ROOT / "docs" / "atlas"
        with (atlas_dir / "convergence-frontiers.toml").open("rb") as stream:
            series = tomllib.load(stream)
        with (atlas_dir / "expansions.toml").open("rb") as stream:
            expansion_ids = {row["id"] for row in tomllib.load(stream)["expansion"]}
        self.assertEqual(series["radix"], 2)
        seen = set()
        labels = []
        for row in series["frontier"]:
            with self.subTest(frontier=row["id"]):
                self.assertRegex(row["id"], r"^CV-\d{2}$")
                self.assertNotIn(row["id"], seen)
                seen.add(row["id"])
                self.assertIn(row["orientation"], {"lower", "upper", "bracket"})
                for field in ("name", "stage", "source", "tail_bound", "evidence"):
                    self.assertTrue(row[field].strip())
                self.assertTrue(set(row["expansion_ids"]) <= expansion_ids)
                self.assertTrue((ROOT / row["reference"]).is_file(), row["reference"])
                if "probe_label" in row:
                    labels.append(row["probe_label"])
                    self.assertEqual(row["stage"], "probe")
        self.assertCountEqual(labels, probe.NAMES)

    def test_natural_and_half_place_stages(self):
        # An exact equality at the upper bound is admissible. Tightening the
        # bound by a factor of two can change the selected stage.
        tails = [Fraction(1, 2**k) for k in range(8)]
        self.assertEqual(probe.stage(tails, 0, 4), 4)
        self.assertEqual(probe.stage(tails, 0, 4, 1), 5)

    def test_neutral_windows_touching_uncalibrated_marks(self):
        # Both sides of each EDF jump are needed for extreme interval discrepancy.
        def bounds(x, first_calibrated, n, length):
            approximants = [
                1 - Fraction(1, 2**j) if j < first_calibrated
                else x - Fraction(3, 8 * 2**j)
                for j in range(n + 1)
            ]
            prefixes = [floor(2**j * a) for j, a in enumerate(approximants)]
            errors = [2**j * (x - a) for j, a in enumerate(approximants)]
            bad = [not (Fraction(1, 8) <= r <= Fraction(1, 2)) for r in errors]
            nonneutral = sum(b - 2 * a != 1 for a, b in zip(prefixes, prefixes[1:]))
            touched = sum(any(bad[j:j + length + 1]) for j in range(n - length + 1))
            orbit = sorted(2**j * x % 1 for j in range(n))
            right = max(Fraction(i + 1, n) - t for i, t in enumerate(orbit))
            left = min(Fraction(i, n) - t for i, t in enumerate(orbit))
            uncorrected = 1 - Fraction(2, 2**length) - Fraction(length * nonneutral + length - 1, n)
            return right - left, uncorrected, Fraction(touched, n)

        for n, length, old_bound in ((16, 4, Fraction(11, 16)), (64, 5, Fraction(7, 8))):
            discrepancy, old, correction = bounds(Fraction(4, 3), n + 1, n, length)
            self.assertEqual((discrepancy, old), (Fraction(2, 3), old_bound))
            self.assertGreater(old, discrepancy)
            self.assertLessEqual(old - correction, discrepancy)

        for q, start, n, length in product((3, 5, 7, 11), (0, 1, 3, 10, 40),
                                           (1, 4, 12, 32), (1, 2, 3, 5, 8)):
            for numerator in range(1, q):
                discrepancy, old, correction = bounds(1 + Fraction(numerator, q), start, n, length)
                self.assertLessEqual(old - correction, discrepancy)
