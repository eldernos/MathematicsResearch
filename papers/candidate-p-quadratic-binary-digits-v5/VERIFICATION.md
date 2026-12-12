# Candidate P v5 · Verification

Hail built this 33-page US Letter PDF in a fresh temporary directory with TinyTeX, `latexmk -pdf` (pdfLaTeX and BibTeX, with the usual repeat passes) and `-halt-on-error -file-line-error -interaction=nonstopmode`. The environment was `TZ=UTC`, `SOURCE_DATE_EPOCH=1796601600`, `FORCE_SOURCE_DATE=1`. The final LaTeX log has zero `Warning` lines, zero overfull or underfull boxes and zero undefined references or citations. The BibTeX log has no `Warning--` lines and no errors. Two builds of the same source gave byte-identical PDFs. Pages 3, 17, 18 and 22, which carry Theorem F and the new radix and ternary subsections, were rendered and inspected for layout. [PDF](paper.pdf) · [Source](paper.tex)

- `paper.tex` SHA-256 `55ea6eba87a10ec8b6a1ad0bb5aa2a27c1f5a0cc40a18fc59abd33fef5667138`
- `paper.pdf` SHA-256 `0968c128ca5d725ce88a4c11d30a5ca1c58fc01a23f7252274b7cdae42e1fb48`

## Standalone finite checker

From this directory on Hail, run

```sh
python3 -I -B independent_check.py
python3 -I -B -O independent_check.py
```

Both runs exited 0 on Hail with CPython 3.14.4 and emitted the same 761-byte stdout and empty stderr. A local Windows run on CPython 3.13.13 also exited 0 in both modes. The code uses integers and fractions. Its own syntax-tree guard rejects assertions, true-division operators, floating or complex literals and variable exponents, and the checker exercises that guard with invalid expressions. [Standalone checker](independent_check.py)

- Checker SHA-256 `bc680995a7a2b679e603189a9668f0ce75cf4b8244400181940c1435e7c4af39`
- Stdout SHA-256 `d53055b9040281847a58f0cb076cd7e699a2cfb2c987da51aa6a6701ef3d1de1`
- Stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

Exact quadratic floors yield the true binary and ternary prefixes. For each positive quadratic orientation the checker tests both interval charges on all 8,256 nonempty integer intervals through 128. It checks the constant > 1/480 and the conditional 9/100 comparison by integer powers and a rational lower bound for π. In four orientations it also tests 90 binary two-cut identities each. It checks 512-trit balanced-digit windows, 256 steps of the doubling carry for each pair, and every translation cell of each four-root suffix dictionary (minima 38, 63, 80, 15). The finite discrepancy checks cover 2,797 rational-orbit arcs, including 98 with an adjacent inside pair and separated hits.

Phase 57 additions. For twelve monic quadratics (including √2, √3, √5, √8, √12, φ, a negative-trace example and nonradical traces) with exact integer square roots, the checker verifies the normalization *B*, *C* ≥ 1, the exact complement of the digits of the smaller root, the carry bounds 1 ≤ *T*ₙ ≤ *S*(*n*) + *B* + 2 through 160 bits, the bound on carries equal to 1, the block inequalities 2*U* ≤ *P* + *A* and Σ *r*ₙ ≤ *k*²*P* for widths 2 and 3, and the base-four defect inequality at five block counts. For five dyadic-leading quadratics it verifies the shift and complement relations. It confirms the closed form of *K*<sub>*k*,*L*</sub> for *k* ≤ 64 and *L* ≤ 16, *K*<sub>2,1</sub> = 8/7, *K*<sub>3,2</sub> = 12/13, *K*<sub>*k*,2</sub> = 8*k*/(*k*² + 6*k* − 1) > 2/*k* for *k* ≤ 500, the decimal bounds 1.2062, 1.0841 and 1.1884 using π < 355/113, the parity contradiction 7*cd* + 3*d*² < 1 at *d* = 1/12 and 17/200, and the base-nine coefficients 27/34 and 6/5. For ternary expansions it enumerates the doubling permutation pullbacks of 102 and 120, the order of 3 modulo 2ᵏ⁺¹ for 3 ≤ *k* ≤ 14, the odd-residue cosets modulo 8, the √5 residue band for 4 ≤ *m* < 400 (141 cuts in the band), the cut-8 witness, and the 56/81 and 1/2 examples. These are finite checks of specified inputs. The limiting claims use the manuscript's proofs.

## Formal and external dependencies

- `NormalityChecker.Phase56Quadratic2320`: source SHA-256 `d30eb628d39b0c167b31728ce33dca26f1ebf4fa6845ee1222dbfd8da55c9f1f`, Lean 4.36.0, standalone replay (SHA-256 `a9a57847e280c444745dc096779096185eabfd1095f370f3569f6b1509276bb1`) and only `propext`, `Classical.choice`, `Quot.sound` for each of the 19 public theorems. The actual-digit declarations have the sole hypothesis `RidoutDyadic(x)`. The inequality √(23/10) > 1.516575 is formal. The unconditional arithmetic application uses published Ridout. [Source](../../NormalityChecker/Phase56Quadratic2320.lean) · [Kernel receipt](../../notes/phase56/w2-lean-2320-closure-sol.md) · [Hypothesis and axiom audit](../../notes/phase56/r2-lean-2320-review-grok.md)
- `NormalityChecker.Phase57QuadraticFamily`: source SHA-256 `16e3d58f0fbded06d0b3b3c3a1df2388a90f9fea86ddcb17437ac6060ba75d69`, 37 public theorems. The Wave III receipt records `lake build` exit 0 with 0 warnings, `leanchecker` exit 0 and the three standard axioms for all 37, with the local and Hail digests equal. The family statements have zero external inputs. The *N*¹⁄¹⁰ excess is proved only as an implication from the named predicate `SaturationEndpoint`, whose paper proof is not formalized. [Source](../../NormalityChecker/Phase57QuadraticFamily.lean) · [Receipt](../../notes/phase57/w3-lean-quad-family-sol.md)
- `NormalityChecker.Phase57TernaryCarry`: source SHA-256 `52a4d05125f5683adb93ce9e73b1c4d7909f81b1242c6fbef9cc03b0396dc144`, 26 public theorems. The receipt records `lake build` exit 0 with zero warnings (7639 jobs), `leanchecker` exit 0 and standard axioms only. The antecedents of the permutation, power-of-two and √5 implications are not known to recur in the named constants. [Source](../../NormalityChecker/Phase57TernaryCarry.lean) · [Receipt](../../notes/phase57/w3-lean-ternary-sol.md)

This package re-ran none of the Lean builds and none of the replays below; their results are quoted from the receipts. The one-count overshoot has a paper proof with zero external inputs. Only the proposed sufficient density for a strict liminf is conditional. Both discrepancy applications cite external approximation theorems. The suffix exclusions have paper proofs with finite certificates. OB-02 is open. [Overshoot review](../../notes/phase56/r2-ex-quad-review-grok.md) · [Discrepancy review](../../notes/phase56/r1-disc-review-grok.md) · [Ternary proofs and exact replay](../../notes/phase56/w2-ex-ternary-norm-carry-sol.md)

## Extended repository replays

Run from the repository root on Hail. The linked receipts give the scopes and digests of the recorded runs.

```sh
python3 -I -B scripts/phase55_hail_q_w2.py replay notes/phase55/manifests/w2-q-best.json
python3 -I -B scripts/phase56_w2_ex_quad_astra.py
python3 -I -B scripts/phase56_w1_disc_astra.py
python3 -I -B scripts/phase56_w2_ex_ternary_q_sol.py
python3 -I -B scripts/phase57_w1_b_quad_sol.py
python3 -I -B scripts/phase57_w2_ex_quad_ab_astra.py
```

[435-leaf receipt](../../notes/phase55/manifests/w2-q-audit.json) · [Quadratic verifier receipt](../../notes/phase56/w2-ex-quad-rescaling-astra.md) · [All-base verifier receipt](../../notes/phase56/w1-allbase-discrepancy-astra.md) · [Ternary verifier receipt](../../notes/phase56/w2-ex-ternary-norm-carry-sol.md) · [Family verifier](../../notes/phase57/w1-b-quad-family-sol.md) · [Radix and two-trit verifier](../../notes/phase57/w2-ex-quad-ab-astra.md) · [Earlier certificate replays](../candidate-p-quadratic-binary-digits-v3/VERIFICATION.md)

This draft is unregistered and has had zero external submissions. It is not listed in `papers/manifest.toml` or `papers/SHA256SUMS`. Cross-model review is not independent human peer review.
