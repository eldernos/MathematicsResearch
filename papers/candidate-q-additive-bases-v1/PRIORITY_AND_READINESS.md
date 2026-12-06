# Priority Audit and Pre-Release Readiness — Candidate Q v1

**Status:** Internal draft (`Unreleased candidate`). **Do NOT register in `papers/manifest.toml` or submit externally until all pre-release human gates below are cleared.**

## Why a standalone manuscript (and not Candidate P v2)

Per Phase 53 `W1-Pub` ([`w1-pub-additive-bases-audit-sonnet.md`](../../notes/phase53/w1-pub-additive-bases-audit-sonnet.md)) and cross-provider review `R1-PubW-Sol` ([`r1-pubw-review-sol.md`](../../notes/phase53/r1-pubw-review-sol.md)):
1. Candidate P v1 (`papers/candidate-p-quadratic-binary-digits-v1/`) is a quadratic/higher-degree digit-count paper whose Lean constant `β₂ > 10899/10000` gives `5000/10899 = 0.45876 > 0.4585` and does not contain the additive-basis theorem.
2. The additive 2-basis theorem `finite_additive_two_basis_111` (`50/111 = 0.45045...`) is self-contained, zero-external-input, and kernel-verified in Lean 4 (`NormalityChecker/ClassicalDigitObstructions.lean`), addressing an additive-combinatorics audience distinct from digit expansions.

## Priority Verdict (within verified secondary-source coverage)

- **Status:** `Open` (apparently new within our verified searches; no 2017–2026 improvement over Yu 2015's `0.4585` was found; Alzahrani's unpublished 2016 thesis claims `0.45504` with an audited continuous-maximum gap and is beaten by both `50/111` and `1000/2297`).
- **Four mandatory caveats (recorded verbatim in `paper.tex` Remark 2.1):**
  1. Primary full text and abstract of Yu (2015), Yu (2009), Habsieger (2014), Rohrbach, Moser, Klotz, and Mrose were not accessed (HTTP 403).
  2. MathSciNet and zbMATH were not searched.
  3. Yu (2015)'s nonnegative-set convention at `h = 2` (`0.4585`) is quoted via Kohonen (2017).
  4. Yu (2015)'s `h >= 3` constants `ε_h` are quoted via Faust–Tait (2025) v1 Theorem 1.2 (v2 withdrawn due to a gap in their own lower bound), whose ambient group is `ℤ`, so the nonnegative-set convention for `h >= 3` is inferred.

## Pre-Release Human Gates (Outstanding)

1. Obtain and read Yu (2015), Yu (2009), Habsieger (2014), and Alzahrani (2016) directly via library access to confirm exact conventions and constants.
2. Run authoritative MathSciNet and zbMATH citation-forward searches on Yu (2015) and "finite additive 2-bases" / "postage stamp problem" through 2026.
3. Obtain independent human specialist review of the Fourier sector-splitting dual and weak-limit transfer (**cross-provider AI review is not independent human peer review**).
4. Optional formal strengthening: formalize the weak-limit step in Lean 4 if strictness (`< 1000/2297`) or `h >= 3` is desired at the `Kernel-verified` level.
