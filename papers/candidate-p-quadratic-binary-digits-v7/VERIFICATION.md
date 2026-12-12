# Candidate P v7 · Verification

Phase 59 math baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`. The manuscript work ran from `research/phase-59-classical-digit-distribution` on Windows with the Phase 58 verification receipt `2a5b64e0506d4ee2f386bba8f797b2d068c5f722` as local HEAD at drafting.

## Deterministic PDF build

Two fresh temporary directories on Hail, created over `ssh hail`, received the identical `paper.tex`, `references.bib` and `byline.tex` via `scp`. TinyTeX supplied pdfTeX 1.40.29 and BibTeX 0.99e from TeX Live 2026. Each build generated the citation list, ran BibTeX, then ran two pdfLaTeX passes.

```sh
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
export TZ=UTC SOURCE_DATE_EPOCH=1796947200 FORCE_SOURCE_DATE=1
pdflatex -halt-on-error -file-line-error -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -halt-on-error -file-line-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -file-line-error -interaction=nonstopmode paper.tex
```

Both final LaTeX logs had zero warnings, zero overfull or underfull boxes, and zero undefined references or citations. Both BibTeX logs had zero warnings and zero errors. `cmp` confirmed byte-identical PDFs. The copied PDF matches both Hail digests. `pdfinfo` recorded 44 US Letter pages. All pages were rendered at 85 dpi with `pdftoppm` and inspected in contact sheets. Pages 5, 6, 24–27, 32 and 39 were also inspected at page size for the theorem, source comparisons, signed carry and ternary updates, and formal evidence. [PDF](paper.pdf) · [Source](paper.tex)

## SHA-256

- `paper.tex` (165,919 bytes) `92cfdc5a3b12dd3a1883ac28a1d0b19a7336888880d2b79570db3a458b2d4701`
- `paper.pdf` (783,577 bytes) `4ed7f37886de655f6cb3a6889d56c8d82e83ce5751b3cf215f97f97696ce01e7`
- `references.bib` (11,678 bytes) `1444df1c06664248d97357c7dc29edef7c7efea6309a29f25e0505cae397e32b`
- `byline.tex` (1,104 bytes) `7b45b588835aa10bc55acb469925c058db938e8934facbc644ee8d2ce9aa95a7`
- `independent_check.py` (56,195 bytes) `f7b55c5e4bdd7d70f018727700fd3c3593d8c6a6357edc8a9d6def66d7b2f3d1`
- `NormalityChecker/Phase59NonMonicQuadratic.lean` (44,217 bytes) `61f18630d84967ad2e00b05f723d1014285b405373f5cef26d09b310d4217f6d`
- `NormalityChecker/Phase59AbcRadicals.lean` (42,775 bytes) `e76b5a15cb99c23406294c72ceaaba02e4e8ae421cb53523bafd2b9d916053ce`
- Checker stdout (1,424 bytes, all four runs) `03f021d8f0ee364cca0a8ac1ebfd6deb0bc18bcbdaf3670d052571f7094a3e86`
- Checker stderr (0 bytes, all four runs) `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

## Standalone finite checker

```sh
python3 -I -B independent_check.py
python3 -I -B -O independent_check.py
```

The two modes exited 0 with empty stderr on Hail (CPython 3.14.4) and locally on Windows (CPython 3.13.13, using `python`). Raw stdout matched byte for byte across hosts and modes. The embedded AST audit rejects `assert`, `ast.Div`, floating-point and complex literals and constructors, and unbounded exponent syntax. Negative controls exercise these checks in both modes. The numerical comparisons use exact integers, rational squares, and rational brackets for π. The table gives downward-rounded lower bounds. The 2.83× and 22.45× figures are ratios rounded to the nearest hundredth, with exact radicals supplied for comparison. [Standalone checker](independent_check.py)

Phase 59 covers 36,480 signed-prefix cases on bases 2, 3, 4, 5, 8 and 10, ten multipliers, cuts 0 through 7, four denominators per radix and numerators −9 through 9. The same-cut inequality, the radix-shift weight identity and witnesses for the terminal carry are checked separately. Exact floors and the signed recurrence give the reflected binary zero cuts 1, 4, 6, 9, 10 and 5, 12, 21 through cut 4096 for √2 and φ respectively. The ten Rivoal rows check weight minimality by residues and compare squared constants against rational π brackets. The checker also verifies the multiplication-by-4 example, the five Adamczewski–Faverjon ratios, and the leading-bit translation in Dubickas for seven square-free radicands and cuts 0 through 32. These are finite checks of the specified inputs.

Exact quadratic floors yield the true binary and ternary prefixes. For each positive quadratic orientation the checker tests both interval charges on all 8,256 nonempty integer intervals through 128. It checks the constant > 1/480 and the conditional 9/100 comparison by integer powers and a rational lower bound for π. In four orientations it also tests 90 binary two-cut identities each. It checks 512-trit balanced-digit windows, 256 steps of the doubling carry for each pair, and every translation cell of each four-root suffix dictionary (minima 38, 63, 80, 15). The finite discrepancy checks cover 2,797 rational-orbit arcs, including 98 with an adjacent inside pair and separated hits.

Phase 57 additions. For twelve monic quadratics (including √2, √3, √5, √8, √12, φ, a negative-trace example and nonradical traces) with exact integer square roots, the checker verifies the normalization *B*, *C* ≥ 1, the exact complement of the digits of the smaller root, the carry bounds 1 ≤ *T*ₙ ≤ *S*(*n*) + *B* + 2 through 160 bits, the bound on carries equal to 1, the block inequalities 2*U* ≤ *P* + *A* and Σ *r*ₙ ≤ *k*²*P* for widths 2 and 3, and the base-four defect inequality at five block counts. For five dyadic-leading quadratics it verifies the shift and complement relations. It confirms the closed form of *K*<sub>*k*,*L*</sub> for *k* ≤ 64 and *L* ≤ 16, *K*<sub>2,1</sub> = 8/7, *K*<sub>3,2</sub> = 12/13, *K*<sub>*k*,2</sub> = 8*k*/(*k*² + 6*k* − 1) > 2/*k* for *k* ≤ 500, the decimal bounds 1.2062, 1.0841 and 1.1884 using π < 355/113, the parity contradiction 7*cd* + 3*d*² < 1 at *d* = 1/12 and 17/200, and the base-nine coefficients 27/34 and 6/5. For ternary expansions it enumerates the doubling permutation pullbacks of 102 and 120, the order of 3 modulo 2ᵏ⁺¹ for 3 ≤ *k* ≤ 14, the odd-residue cosets modulo 8, the √5 residue band for 4 ≤ *m* < 400 (141 cuts in the band), the cut-8 witness, and the 56/81 and 1/2 examples.

Phase 58 additions (all finite checks of specified inputs; no limiting claim is established by them).

- **All-radix constants.** The window formula *K*(*b*, *L*, *D*) with the depths and charges of the proof equals the closed forms of *K*<sub>*b*</sub> (*K*<sub>*b*</sub><sup>+</sup> in the paper) for every 2 ≤ *b* ≤ 400; *K*<sub>*b*</sub> − 3/2 = 1/(2(*b* − 1)) for even *b*; 0 ≤ 1 − *K*<sub>*b*</sub> < 1/*b*² and < 1/(2*b*(*b* − 2)) (*b* ≥ 5) for odd *b*; *K*<sub>*b*</sub> ≥ 117/118 and √*K*<sub>*b*</sub> > 0.995 on the range; the baseline constants *b*/(*b* − 1) and 2*b*²/((*b* − 1)(2*b* + 3)) are smaller exactly from *b* = 4; the depth is optimal among the nested windows without the post-run charge (*b* ≤ 40, depths 0 to 12); the window-sum identity; the explicit values *K*<sub>2</sub>, …, *K*<sub>10</sub>; the supersession *K*<sub>*k*,*L*</sub> < 3/2 < *K*<sub>2^*k*</sub> for *k* ≤ 64, *L* ≤ 16; every printed decimal of the table in the paper by rational squares (the 23/20, 435-leaf and limit-superior columns using π < 355/113), with negative controls showing that 1.53044 (binary, certificate), 1.35659 (base eight, certificate) and 1.3375 (base ten at 23/20) would **not** be lower bounds.
- **Digit replay of the interval inequality.** For *b* ∈ {2, 3, 4, 5, 8, 9, 10} and nine quadratics (√2, √3, √5, √8, √12, φ, the negative-trace pair *X*² + 11*X* + 29, *X*² − 3*X* + 1 and *X*² − 4*X* − 3), with exact integer square roots: the normalization 1 ≤ *C* ≤ *B*, the digit complement of the smaller root, the carry recurrence and the bounds 1 ≤ *T*<sub>*m*</sub> ≤ (*b* − 1)*A*(*m*) + *b* + *B*, the parity statement at regular cuts for even *b*, the count of carries equal to 1, the weighted bound Σ *r* ≤ (*b* − 1)²*P*, the ordered-to-unordered conversion, and the integer interval inequality *numerator*·(*v* − *u*) ≤ *denominator*·*P* + *error*·(*A*(*N*) + 1) with the explicit `pairError` coefficient, for all 0 ≤ *u* ≤ *v* ≤ *N* (38,907 intervals).
- **Opposite orientation and multipliers.** The zero signed carries of the smaller root of *X*² − *b*<sup>*m*</sup>*X* + 1 on cuts *m*, …, 2*m* − 1 (*b* ∈ {2, 3, 4, 10}, 2 ≤ *m* ≤ 6; 20 controls); the multiplier window *A*<sub>*b*</sub>(*N*; *ax*) ≤ (*s* + 1)*A*<sub>*b*</sub>(*N* + *s*; *x*) (160 cases) and the zero-loss digit shift for *a* dividing a radix power.
- **Saturation endpoint.** The arithmetic margins 19/10 − 7/4 = 3/20, 3·36 ≥ 100 (so that 36√3 closes) and 3·40 > 100, which are the numerical closure of the finite packing step quoted from the Lean receipt (the Lean proof itself is not re-run here).
- **Ternary.** The two forcing bands (the left endpoint below 4/81 from cut 4 to 60; the right endpoint of the six-trit band above 1/20000 and the four cylinders 020001, 110002, 200010, 220011); the nonvanishing of the raw residue (only *m* = 1 vanishes) and of the reflected residue (only *m* = 2 vanishes) for 1 ≤ *m* ≤ 2000; the band [4/81, 1/2] on 4 ≤ *m* < 400; the absence of narrow-band hits for 12 ≤ *m* ≤ 3000 and the exact hit at *m* = 32415 with next word 110002 (the scan to cut 100000 is quoted, not rerun); Δ₅ > 1/20000, Δ₂ > 1/350 and the exhaustive enumeration of the branch windows for (√5, φ) at lengths (6, 13) and (√2, √8) at lengths (6, 3) (97 windows, each containing all three trits); the sharpness words 0100001111111 and 100111; the Pell norms and valuations of 3 in the denominators for *n* ≤ 256 in both fields; the omission coefficients 4, 1, 2, 1, 2, 3, 2, 3 and 4, 2, with minima 2 (even class), 1 (odd class) and the carry cycle 1, 3.

## Formal and external dependencies

- `NormalityChecker.Phase59NonMonicQuadratic`. The Phase 59 receipt records 41 public theorems and 12 public definitions, with Hail `lake build` and `leanchecker` exit 0 and zero build warnings or errors. The axiom audit reports only `propext`, `Classical.choice` and `Quot.sound` on all 53 exports, and the transitive repository import scan has no `RidoutDyadic`. The local source and the Hail checkout match the digest above. [Source](../../NormalityChecker/Phase59NonMonicQuadratic.lean) · [Receipt](../../notes/phase59/w3-lean-nonmonic-sol.md)
- `NormalityChecker.Phase59AbcRadicals`. The Phase 59 receipt records Hail `lake build` and `leanchecker` exit 0 with zero build warnings or errors, and standard axioms only for all 32 exports. The radical limits require `habc : RationalABC` and are **Conditional**. The local source and the Hail checkout match the digest above. [Source](../../NormalityChecker/Phase59AbcRadicals.lean) · [Receipt](../../notes/phase59/w3-lean-abc-sol.md)

- `NormalityChecker.Phase58AllRadixQuadratic`: source SHA-256 `92a80f01a79b9ce91882fe4c2a63b69976e2d2508b4131efc71aafd7ff4f85aa` (80,326 bytes, 41 public theorems), Lean 4.36.0 (toolchain commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), Hail `lake build` exit 0 with zero warnings and zero errors, `leanchecker` exit 0, and exactly `propext`, `Classical.choice`, `Quot.sound` for each public theorem. No public statement takes `RidoutDyadic` or `SaturationEndpoint`. A cross-provider review (verdict Accept) matched the local and Hail digests and scanned for forbidden tokens. [Source](../../NormalityChecker/Phase58AllRadixQuadratic.lean) · [Receipt](../../notes/phase58/w3-lean-allradix-sol.md) · [Review](../../notes/phase58/r3-lean-allradix-review-grok.md)
- `NormalityChecker.Phase58SaturationEndpoint`: source SHA-256 `e1bcfc18f89885b8106b4488f9479fc541165294e89f464032137f5c0628137d` (111,314 bytes, 29 public theorems), the same toolchain, `lake build` exit 0 with zero warnings and errors, `leanchecker` exit 0, standard axioms only. `binary_saturationEndpoint` has an empty hypothesis list. [Source](../../NormalityChecker/Phase58SaturationEndpoint.lean) · [Receipt](../../notes/phase58/w3-lean-saturation-sol.md) · [Review](../../notes/phase58/r3-lean-saturation-review-grok.md)
- `NormalityChecker.Phase56Quadratic2320`: source SHA-256 `d30eb628d39b0c167b31728ce33dca26f1ebf4fa6845ee1222dbfd8da55c9f1f`, Lean 4.36.0, standalone replay (SHA-256 `a9a57847e280c444745dc096779096185eabfd1095f370f3569f6b1509276bb1`) and only `propext`, `Classical.choice`, `Quot.sound` for each of the 19 public theorems. The actual-digit declarations for the opposite orientation have the sole hypothesis `RidoutDyadic(x)`. [Source](../../NormalityChecker/Phase56Quadratic2320.lean) · [Receipt](../../notes/phase56/w2-lean-2320-closure-sol.md)
- `NormalityChecker.Phase57QuadraticFamily`: source SHA-256 `16e3d58f0fbded06d0b3b3c3a1df2388a90f9fea86ddcb17437ac6060ba75d69`, 37 public theorems, standard axioms only. [Source](../../NormalityChecker/Phase57QuadraticFamily.lean) · [Receipt](../../notes/phase57/w3-lean-quad-family-sol.md)
- `NormalityChecker.Phase57TernaryCarry`: source SHA-256 `52a4d05125f5683adb93ce9e73b1c4d7909f81b1242c6fbef9cc03b0396dc144`, 26 public theorems. The antecedents of the permutation, power-of-two and √5 implications are not known to recur in the named constants. [Source](../../NormalityChecker/Phase57TernaryCarry.lean) · [Receipt](../../notes/phase57/w3-lean-ternary-sol.md)

The module build and kernel replay evidence above comes from the linked receipts. This manuscript pass checked the Phase 59 Lean source digests locally and on Hail. The signed interval theorem and discrepancy applications use restricted rational approximation as specified in the text. The Phase 59 two-cut norm gcd estimate uses the published *p*-adic Subspace Theorem. The rational *abc* radical bounds remain conditional.

## Extended repository replays

Run from the repository root on Hail. The linked receipts give the scopes and digests of the recorded runs. Script SHA-256 digests at the time of writing: `phase58_w1_c_allradix_sol.py` `74980f433835141012bbb8669ba5578d044e1238b6ce5b3fb06d424b7fd17494` (stdout `c1f141d0f6bef6a29c9d659976acc4c34c5e92f05c5692ad4faa22b5e4baad7d`), `phase58_w1_a1_ternary_sol.py` `0090403680ed618c6155faac285fa8d0f6b3405ecf9269c225d05e08c7a2dd6f` (stdout `cd24be1952816c88ab9439a3ab9b1b1d2a40f0664c26e931111c409f9b3d42f3`), `phase58_w1_a2_pell_astra.py` `d36572f997e06454b3ca5443e31c5880554ade56be4334652c88c3d7cb9f8508` (stdout `1d2d2ba1e4e7883337e726efa45d2746e69eb3dc24ffc9000ee2ae671a636eda`) and `phase58_w2_ex_ternary_ac_sol.py` `7c3abc66f29ee5a63fa5ceadac88edddf449e898304410acc0a6cfa0cc506b59` (stdout `519b9cfaadf856f7ef59f855d7b54590aff11a695c1afad53265ca6e7750e784`); the stdout digests are quoted from the notes.

```sh
python3 -I -B scripts/phase55_hail_q_w2.py replay notes/phase55/manifests/w2-q-best.json
python3 -I -B scripts/phase56_w2_ex_quad_astra.py
python3 -I -B scripts/phase56_w1_disc_astra.py
python3 -I -B scripts/phase56_w2_ex_ternary_q_sol.py
python3 -I -B scripts/phase57_w1_b_quad_sol.py
python3 -I -B scripts/phase57_w2_ex_quad_ab_astra.py
python3 -I -B scripts/phase58_w1_c_allradix_sol.py
python3 -I -B scripts/phase58_w1_a1_ternary_sol.py
python3 -I -B scripts/phase58_w1_a2_pell_astra.py
python3 -I -B scripts/phase58_w2_ex_ternary_ac_sol.py
```

[435-leaf receipt](../../notes/phase55/manifests/w2-q-audit.json) · [Quadratic verifier receipt](../../notes/phase56/w2-ex-quad-rescaling-astra.md) · [All-base verifier receipt](../../notes/phase56/w1-allbase-discrepancy-astra.md) · [Ternary verifier receipt](../../notes/phase56/w2-ex-ternary-norm-carry-sol.md) · [Family verifier](../../notes/phase57/w1-b-quad-family-sol.md) · [Radix and two-trit verifier](../../notes/phase57/w2-ex-quad-ab-astra.md) · [All-radix verifier](../../notes/phase58/w1-c-allradix-quad-sol.md) · [Ternary A1](../../notes/phase58/w1-a1-ternary-union-sol.md) · [Pell windows](../../notes/phase58/w1-a2-pell-convergents-astra.md) · [Omission and Pell budgets](../../notes/phase58/w2-ex-ternary-ac-sol.md) · [Earlier certificate replays](../candidate-p-quadratic-binary-digits-v3/VERIFICATION.md)

This draft is unregistered and has had zero external submissions. It is not listed in `papers/manifest.toml` or `papers/SHA256SUMS`. Cross-model review is not independent human peer review.
