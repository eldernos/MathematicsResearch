"""The historical scan must reject any unrecorded status change, including reversions."""
import copy
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import phase38_classical_scan_sonnet as scan


class RosterTests(unittest.TestCase):
    def test_transition_is_exact(self):
        rows = scan.load_roster()[0]["constant"]
        self.assertEqual(scan.status_changes(rows), scan.recorded_changes())
        by_id = {r["id"]: r for r in rows}
        for (key, field), (original, current) in scan.recorded_changes().items():
            with self.subTest(key=key, field=field):
                self.assertEqual(by_id[key][field], current)
                changed = copy.deepcopy(rows)
                next(r for r in changed if r["id"] == key)[field] = original
                self.assertNotEqual(scan.status_changes(changed), scan.recorded_changes())

    def test_unrelated_field_and_unlisted_row(self):
        for key in ("BC-37", "BC-01"):
            rows = scan.load_roster()[0]["constant"]
            next(r for r in rows if r["id"] == key)["cohort"] = "control"
            self.assertNotEqual(scan.status_changes(rows), scan.recorded_changes())


if __name__ == "__main__":
    unittest.main()
