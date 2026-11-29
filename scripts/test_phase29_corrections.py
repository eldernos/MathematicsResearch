"""Regression tests locking down Phase 29 Stage 0.1 precision audits and historical reconciliations."""

from pathlib import Path
import tomllib
import unittest

ROOT = Path(__file__).resolve().parent.parent


def _load_gf() -> dict[str, dict]:
    data = tomllib.loads((ROOT / "docs" / "registry" / "GF.toml").read_text(encoding="utf-8"))
    return {entry["id"]: entry for entry in data["result"]}


def _load_constants() -> dict[str, dict]:
    data = tomllib.loads(
        (ROOT / "docs" / "benchmarks" / "classical-constants.toml").read_text(encoding="utf-8")
    )
    return {entry["id"]: entry for entry in data["constant"]}


class Phase29Stage01CorrectionsTest(unittest.TestCase):
    def test_gf66_gf67_gf68_kernel_verified_scope(self) -> None:
        gf = _load_gf()
        self.assertEqual(gf["GF-66"]["status"], "lean")
        self.assertIn(
            "NormalityChecker.Base256Lambert.erdosBorweinPlus_eight_not_simplyNormal_base256",
            gf["GF-66"]["lean"],
        )
        self.assertIn(
            "NormalityChecker.Base256Lambert.erdosBorweinPlusPow_disjunctive_nonnormal",
            gf["GF-66"]["lean"],
        )
        self.assertEqual(gf["GF-67"]["status"], "lean")
        self.assertIn("recipCoeff_composite_minimalPeriod_and_onset", gf["GF-67"]["statement"])
        self.assertIn("lambertCoeffInt_composite_minimalPeriod_and_onset", gf["GF-67"]["statement"])
        self.assertEqual(gf["GF-68"]["status"], "lean")
        self.assertIn("sqrtTwo_discrepancy_iff_ground_density", gf["GF-68"]["statement"])
        self.assertIn("pell_doubling_max_dwell_three", gf["GF-68"]["statement"])

    def test_gf69_preprint_vs_published_separation(self) -> None:
        gf69 = _load_gf()["GF-69"]
        self.assertIn("unrefereed preprint", gf69["statement"])
        self.assertIn("arXiv:2512.01739v2", gf69["statement"])
        self.assertIn("ZERO preprint input", gf69["statement"])
        self.assertIn("unrefereed preprint", gf69["scope"])

    def test_gf70_effective_presentation_scope(self) -> None:
        gf70 = _load_gf()["GF-70"]
        self.assertIn("effective field presentations follow for the full computable sequence", gf70["statement"])
        self.assertIn("not arbitrary non-computable subsets", gf70["scope"])

    def test_kaufman_1980_vs_queffelec_ramare_2003_reconciliation(self) -> None:
        gf = _load_gf()
        for gid in ("GF-54", "GF-63", "GF-70"):
            text = gf[gid]["statement"] + "\n" + gf[gid]["scope"]
            self.assertIn("dim_H(F_M) > 2/3", text, gid)
            self.assertIn("Queffélec–Ramaré", text, gid)
            self.assertNotIn("Kaufman (1980) / Queffélec–Ramaré (2003)'s classical existence cap M = 2", text, gid)
        ledger = (ROOT / "notes" / "phase28" / "publication-ledger.md").read_text(encoding="utf-8")
        self.assertIn("reaching $M \\ge 3$ — not $M = 2$", ledger)
        self.assertNotIn("Kaufman (1980, cap $M = 2$", ledger)

    def test_gf72_gf74_gf75_scope_and_bc29_upgrade(self) -> None:
        gf = _load_gf()
        self.assertIn("reduced-denominator", gf["GF-72"]["statement"])
        self.assertIn("clearing cost", gf["GF-72"]["statement"])
        self.assertIn("adaptive", gf["GF-72"]["statement"].lower())
        self.assertIn("0.114825295084", gf["GF-74"]["statement"])
        self.assertIn("Iwaniec (1980, Acta Arith. 36, Thm 1)", gf["GF-74"]["statement"])
        self.assertIn("cryptographic/PRNG", gf["GF-75"]["statement"])
        bc29 = _load_constants()["BC-29"]
        self.assertIn("0.114825295084", bc29["discrepancy_summary"])
        self.assertEqual(bc29["simple_normality"], "open")


if __name__ == "__main__":
    unittest.main()
