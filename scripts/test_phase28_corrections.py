"""Regression tests locking down Phase 28 Stage 0.1 reporting precision corrections."""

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


class Phase28Stage01CorrectionsTest(unittest.TestCase):
    def test_gf57_formal_vs_paper_rate_and_eplus_radix_scope(self) -> None:
        gf57 = _load_gf()["GF-57"]
        scope = gf57["scope"]
        self.assertIn("#_w(N) ≥ N exp(−C (log log N)^4)", scope)
        self.assertIn("(log log N)^2 log log log N", scope)
        self.assertIn("every power-of-two radix 2^s", scope)
        self.assertIn("explicitly in bases 2 and 4", scope)

    def test_gf58_general_criterion_vs_eplus8_base256_mean_bound(self) -> None:
        gf58 = _load_gf()["GF-58"]
        scope = gf58["scope"]
        self.assertIn("exact base-2^L signed-weight floor", scope)
        self.assertIn("not_orderNormal_of_light", scope)
        self.assertIn("sharper arithmetic coefficient-mean bound needed to deduce E_+(8) simple nonnormality in base 256", scope)

    def test_gf60_denominator_rate_vs_clearing_bound_distinctions(self) -> None:
        gf60 = _load_gf()["GF-60"]
        scope = gf60["scope"]
        self.assertIn("exact reduced-denominator rates", scope)
        self.assertIn("proven denominator-clearing upper bounds", scope)
        self.assertIn("asymptotic optimization of a specified cost functional", scope)
        self.assertIn("conditional on an actual positive lower denominator rate", scope)
        self.assertIn("fixed expansions versus adaptive combinations", scope)
        self.assertIn("does not by itself establish subexponential reduced denominators for a single fixed expansion", scope)

    def test_gf61_gf63_exact_phase27_constructive_cap_table(self) -> None:
        gf61 = _load_gf()["GF-61"]
        gf63 = _load_gf()["GF-63"]
        self.assertIn("caps M = 14 (elementary) and M = 8 (Weil–Estermann)", gf61["scope"])
        self.assertIn("cap M = 4 (elementary) covers ordinary absolute normality and rational-affine consequences only", gf63["scope"])
        self.assertIn("caps M = 11 (elementary) and M = 7 (Weil–Estermann) cover polynomials and rational functions only", gf63["scope"])
        self.assertIn("full algebraic-function closure over ℚ(x) is at caps 14 / 8 in GF-61", gf63["scope"])

    def test_gf62_representative_distinction_and_audit3_target_fixes(self) -> None:
        gf62 = _load_gf()["GF-62"]
        bc05 = _load_constants()["BC-05"]
        self.assertIn("√(2/3) for √2/3", gf62["statement"])
        self.assertIn("1/√2 for √2 + 1/3", gf62["statement"])
        self.assertIn("(3/2)^{1/3} for 3^{−1/3}", gf62["statement"])
        self.assertNotIn("√(2/3) for 1/√2", gf62["statement"])
        self.assertNotIn("(3/2)^{1/3} for 2^{−1/3}", gf62["statement"])
        self.assertIn("do not transfer automatically to √2", gf62["scope"])
        self.assertIn("applies to 3^{-1/3}, not to 2^{1/3} or 2^{-1/3}", bc05["notes"])

    def test_gf64_moving_window_scope_and_quantifiers(self) -> None:
        gf64 = _load_gf()["GF-64"]
        scope = gf64["scope"]
        self.assertIn("not a general improvement upon Dirichlet GRH", scope)
        self.assertIn("does not replace the different hypotheses of Paper VI or GF-22", scope)
        self.assertIn("simultaneous uniformity across all window lengths H at once (not claimed)", scope)

    def test_gf65_base3_discriminants_and_word_dependent_threshold(self) -> None:
        gf65 = _load_gf()["GF-65"]
        scope = gf65["scope"]
        self.assertIn("D ∈ {−3, −4, 5, 8, 13}", scope)
        self.assertIn("general quadratic characters remain subject to their actual coefficient-mean thresholds", scope)
        self.assertIn("permits k_0(w) to depend on the word w and does not establish a single fixed threshold valid for all word lengths", scope)

    def test_gf55_partition_restricted_shape_correction(self) -> None:
        gf55 = _load_gf()["GF-55"]
        note = (
            ROOT / "notes" / "phase26" / "classical-constants-and-nonlinear-boundaries.md"
        ).read_text(encoding="utf-8")
        self.assertIn("does not sharpen P_b's run bound", gf55["scope"])
        self.assertIn("does NOT directly sharpen the constant-run bound", note)
        self.assertIn("transposed shape $d^s/N$", note)


if __name__ == "__main__":
    unittest.main()
