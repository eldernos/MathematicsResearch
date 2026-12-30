# Phase 99 · Track C independent fresh recheck

**ACCEPT WITH MINOR NOTES**. The eight [original findings](C-review.md) pass their resolution tests (3 Major, 5 Minor). Remaining findings are 0 Blocker, 0 Major and 2 Minor wording notes below.

I verified a clean checkout at `fdf96b25120f5ee7a9ee3fafb9087118293a693b` and reviewed the full diff from `d76d8a1e61946fbc4335328f4ed6777212580516`. Only the [note](../../notes/phase99/OppositeNorms/README.md) and [verifier](../../notes/phase99/OppositeNorms/verify.py) changed. The diff under `NormalityChecker/` was empty. [Phase99OppositeNorms.lean](../../NormalityChecker/Phase99OppositeNorms.lean) has the same blob `7a387002aee0dc1d95973bc8ccbadeb266d5ed07` at both revisions. I did not rerun Lean.

| Finding | Result | Evidence at the reviewed revision |
|---|---|---|
| M1 | Closed | Proposition 4, lines 251–264, requires z > max((H + 2)/c_L, Hᴺ, 32NB(AqH)ᴺ) after choosing q. The first term ensures a valid base, the second fixes the tail sign and the third gives absolute error < 1/(32N) by Theorem 1(3). Signed steering adds less than another 1/(32N) at time four. Shrinking the arc gives the strict star bound for N ≥ 5 by initial excess or complementary deficit. |
| M2 | Closed | Direct calls to `s_odd_sqrt3` at 1, 2, 3 gave 2, `Failure("r_must_be_odd")`, 10. Stage 6 checks the exact failure label and treats the symmetric example separately. |
| M3 | Closed | At N = 5 both sides use magnitude 12 and the same base rule. The first initial and terminal hits are q = 47 and 75. Only 47 passes the initial-arc test. The missing-d⁴ test on √34 remains separate. |
| n1 | Closed | In §1.1 the √219 exclusions are −1 and ±2. For 0 ≤ b ≤ 5 the only square cases of 219b² + δ for δ ∈ {±1, ±2} are (b, δ) = (0, 1), (5, 1). Indeed 74² − 219·5² = 1. The class-number aside is gone. |
| n2 | Closed | Dominance requires nonconstancy, the sum of squares requires nonzero input and the signs require 1 ≤ i < N. The two Lean symmetry controls specialize to √3. The scoped blind review uses T₂ = 14 and a positive remainder since w⁴ < 14. |
| n3 | Closed | §§5.1–5.4 distinguish growing counts H₀, H₁ from fixed Λ₀, Λ₁. Moving the frequencies leaves the coefficient sums fixed for m = N ≥ 2. The first adequate index gives Oₓ(N²) unsteered bits. No inference about the actual fixed-base remainder survives. |
| n4 | Closed | Binary UTF-8 output with explicit LF reproduced the stored bytes in all four runs below. |
| n5 | Closed | Stage 5 visits 5, 6, 7, 8, 9, 12, 16, 24, 32 and tests four synthetic targets 2^(20+N) − 1 for N = 5…8. At m = 6, i = 7, seven placements times d = 3 give 21(α⁶ + ᾱ⁶) = 33,901,518 by binomial expansion for α = 5 + √34. |

## Independent numerical checks

I rebuilt the bases by multiplying quadratic pairs and enclosed each fractional part directly by integer square roots at scale 10²⁴. For N = 5, q = 47, H = 22 and B = 12 the maximum in the guard is 2,269,362,752,861,614,080. Since Tₖ − 1 < z < Tₖ, T₁₀ = 524,174 excludes k = 10 and T₃₃ = 7,486,331,750,517,906,052 retains k = 33. Both x = ±√3 gave star brackets of 741599–741600 and 799257–799258 ppm respectively, on opposite sides of 787500 ppm. At k = 33 all four designated points were initial for +√3 and terminal for −√3.

For +√3, q = 75 and k = 35, time four was terminal while times one through three were initial. Extreme discrepancy was 798808–798809 ppm and star was 599999–600000 ppm. A two-sided test would miss this failure.

## Replay and mutations

Ran `python -I -B notes/phase99/OppositeNorms/verify.py` and the same command with `-O` before the script, using `python3` on Hail. Windows AMD64 Python 3.13.13 took 5.10 and 5.74 seconds. Hail Linux x86-64 Python 3.14.4 took 3.08 and 3.10 seconds. Each exited 0 with empty stderr. Raw stdout equalled [expected.txt](../../notes/phase99/OppositeNorms/expected.txt) byte for byte, 2,532 bytes, 41 LF, 0 CR. Inputs matched the Git blobs and were unchanged after replay.

| Content | SHA-256 |
|---|---|
| Verifier | `4c61a03bd4d9bf8d17af8c495d6de864b64935c96d7e39a533bc46bf8778059b` |
| Expected and all four outputs | `7f891881d48507dec2500dacbd631009b3359f35f345c3cddfcbbd57e4cd5291` |

In both modes on both hosts, each in-memory Stage 6 mutation exited 1. Dropping the parity check gave `accepted_bad_input:r_must_be_odd`. Accepting either arc gave `accepted_bad_input:wrong_time4_sign`. Restoring magnitude 7500 triggered `unexpected_rejection` at `time4_term_q75`. I deleted the Hail temporary directory and verified its absence.

## Minor wording notes

1. §1.1 still calls the conditions “progressively broader”. The rational norm branches are incomparable. For example, 2 + √5 has norm −1, while p² + 2r² = 5q² forces descent modulo 5. The note gives the converse separation for √3. “Four cases” would fit the examples.
2. §5.2 should specify that “first adequate” includes making the bound in Theorem 1(3) smaller than 1/(32N), as required in §5.1. The explicit base threshold in Theorem 1(1) alone is constant in N for fixed data and cannot yield the displayed growth of k. Proposition 4 already spells out both requirements.

Finite checks cover tested inputs only. Cross-model review and Lean checking are not independent human peer review.
