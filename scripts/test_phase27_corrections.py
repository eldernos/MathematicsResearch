"""Regression tests locking down the Phase 27 Stage 0.1 reporting precision corrections."""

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


class Phase27Stage01CorrectionsTest(unittest.TestCase):
    def test_gf50_depth_one_vs_higher_depth_and_ln2_measure_scope(self) -> None:
        gf50 = _load_gf()["GF-50"]
        stmt = gf50["statement"]
        scope = gf50["scope"]
        self.assertIn("depth-one (e = 1)", stmt)
        self.assertIn("v_q(det A) ≥ −rank(q A mod q)", stmt)
        self.assertIn("Higher-prime-power lattice-layer rank bound (written paper proof, not kernel-verified)", stmt)
        self.assertIn("weaker than published irrationality-measure consequences", stmt)
        self.assertIn("depth-one (e = 1)", scope)
        self.assertIn("v_q(det H) ≥ −Σ s_j", scope)
        frontier = (ROOT / "docs" / "benchmarks" / "determinant-method-frontier.md").read_text(encoding="utf-8")
        self.assertIn("depth-one ($e=1$)", frontier)
        self.assertIn("not kernel-verified", frontier)
        bc09 = _load_constants()["BC-09"]
        self.assertIn("weaker than published irrationality-measure consequences", bc09["discrepancy_summary"])

    def test_gf54_classical_existence_and_practicality_framing(self) -> None:
        gf54 = _load_gf()["GF-54"]
        scope = gf54["scope"]
        self.assertIn("Existence of badly approximable normal numbers is classical", scope)
        self.assertIn("Montgomery's original existence question was already resolved", scope)
        self.assertIn("not currently computationally practical", scope)
        self.assertIn("historical priority remains provisional", scope)
        self.assertIn("no formal MathSciNet/zbMATH database search has been performed", scope)

    def test_gf55_uniform_reset_scope_and_algebraic_clarification(self) -> None:
        gf55 = _load_gf()["GF-55"]
        stmt = gf55["statement"]
        scope = gf55["scope"]
        self.assertIn("uniform concentration", stmt)
        self.assertIn("arbitrary nonuniform reset schedules are not covered", stmt)
        self.assertIn("no new asymptotic signed-digit or transition-density bound", scope)
        self.assertIn("purely an arithmetic characterization", scope)
        self.assertIn("can admit positive-moment representations", scope)

    def test_gf56_moving_window_quantifier_and_input_distinctions(self) -> None:
        gf56 = _load_gf()["GF-56"]
        scope = gf56["scope"]
        self.assertIn("every sufficiently late window", scope)
        self.assertIn("almost all window starts", scope)
        self.assertIn("simultaneous uniformity across all window lengths H at once is NOT claimed", scope)
        self.assertIn("preprint-dependent refinements", scope)
        self.assertIn("strictly Conditional / External-GRH", scope)


if __name__ == "__main__":
    unittest.main()
