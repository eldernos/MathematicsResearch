"""Check phase numbering and independent replay metadata without building Lean."""
import json
from pathlib import Path
import runpy
import unittest

PHASE = Path(__file__).resolve().parents[1] / "notes" / "phase100"


class PhaseIntegrationTests(unittest.TestCase):
    def test_reviewer_chronology(self):
        key = runpy.run_path(str(PHASE / "Integration/reviewer_map.py"))["page_order"]
        pages = ["phase-100.md", "phase-98.md", "phase-99.md"]
        self.assertEqual(sorted(pages, key=key), [pages[1], pages[2], pages[0]])

    def test_old_ids_and_types_survive(self):
        now = PHASE / "OwnerReplay"
        old = PHASE.parent / "phase99/OwnerReplay"
        verifier = runpy.run_path(str(now / "check_replay.py"))
        pattern = verifier["STATEMENT"]
        def read(folder):
            source = (folder / "OwnerReplay.lean").read_text(encoding="utf-8")
            return {key: (name, formula.strip()) for key, name, formula in pattern.findall(source)}
        earlier, current = read(old), read(now)
        self.assertEqual(len(earlier), 37)
        self.assertEqual(len(current), 52)
        for key, theorem in earlier.items():
            self.assertEqual(current[key], theorem, key)
        doc = json.loads((now / "manifest.json").read_bytes())
        self.assertEqual(len(doc["headlines"]), 48)
        self.assertEqual(len(doc["controls"]), 4)
        verifier["validate_statements"](doc, (now / "OwnerReplay.lean").read_text(encoding="utf-8"))
        verifier["validate_article_claims"](doc)
