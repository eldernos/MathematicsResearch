"""Regression checks for the supplied probe's provenance and frontier conventions."""

import hashlib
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
        from fractions import Fraction

        tails = [Fraction(1, 2**k) for k in range(8)]
        self.assertEqual(probe.stage(tails, 0, 4), 4)
        self.assertEqual(probe.stage(tails, 0, 4, 1), 5)
