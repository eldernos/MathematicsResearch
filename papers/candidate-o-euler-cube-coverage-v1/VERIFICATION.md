# Verification and reproduction — Candidate O

**Status on 5 December 2026, revised after review R-E.** Unreleased candidate for independent mathematical review. Written by the Phase 49 agent `W2-E-EulerDraft-Sonnet` (Claude Sonnet 5.5). [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** The first draft (PDF SHA-256 `c677ad704592779957e772c10421af735a4a6e8344785dcee06726217e825483`) was reviewed by a model of another provider (R-E, [`notes/phase49/r-e-euler-draft-review-astra.md`](../../notes/phase49/r-e-euler-draft-review-astra.md)): 0 Critical, 4 Major findings and several Minor ones, all repaired in this version (see §5). That review is not independent human peer review, and no second AI review of the repaired version has been made. No human specialist has reviewed the manuscript. **Many exact computational checks do not prove an infinite theorem.**

## 1. The PDF

`paper.pdf` was compiled **on Hail** (no WSL) from `paper.tex`, `byline.tex` and `references.bib` in the throwaway directory `/tmp/candidate_o_build` (never in `~/phase38-full-gate`): `pdflatex`, `bibtex`, `pdflatex` ×2, `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`, streamed over SSH as gzip and base64, then the SHA-256 was recomputed locally and matches the Hail copy.

| Check | Result |
|---|---|
| Pages | **17**, US Letter |
| Size | 502,042 bytes |
| Undefined references / citations | **0 / 0** (12 bibliography entries, all cited) |
| BibTeX warnings | 0 |
| Overfull / underfull boxes, font and package warnings | **none** in the final log |
| SHA-256 of `paper.pdf` | `94f1c3814a8c5c4a14c8cdf0a75c17dd8932a65172ec1a532ece29dbb79b0178` |

## 2. Reproducing the finite certificates

```sh
python3 -I -B papers/candidate-o-euler-cube-coverage-v1/independent_check.py
python3 -I -B -O papers/candidate-o-euler-cube-coverage-v1/independent_check.py
```

Standard library only (`ast`, `sys`, `fractions`); integers and `Fraction`; **zero floats**, no true division, **zero `assert`** (it uses its own `ok` predicate, so `-O` runs the same checks), and no import of any project module; the script audits its own source for these. Script bytes changed only in comments and the docstring after R-E (SHA-256 of `independent_check.py` recorded in the handoff note); the output did not change. Result on the Windows host: about 10 s, exit status 0, **933,320 checks**, ending `all independent checks passed`; stdout is byte-identical under `-I -B` and `-I -B -O` (SHA-256 of stdout `81e5a12f35f1124493341e77df52ec30942042fc5281ca025c176578b6fa1c3e`, 32 lines).

| Section | What is replayed | Paper step |
|---|---|---|
| 1 | Jacobi's cube identity and the pentagonal theorem coefficient by coefficient through *q*¹⁰⁰⁰ | Section 2 (Finite certificate; not a proof of the identity) |
| 2 | exact two-sided brackets of the cubed product and of the series; the same 380 binary digits | Corollary 2.3 |
| 3 | 8,822,099 digits from alternating partial-sum brackets alone; the block theorem on them; brute-force *N*<sub>min</sub>(*L*) and the unique last word for *L* = 1…12; carry-omission negative control | Theorem 3.1, Theorem A (*L* ≤ 12) |
| 4 | exceptional lengths, witness bound, exclusion up to *L* ≤ 4000, closed forms, thresholds *L* = 13…18 | Section 6 |
| 5 | the hit table (all word–cut pairs for 8 ≤ *L* ≤ 16, plus boundaries and strides to *L* = 100) with strictness; seam closed forms against materialised windows; size inequalities | Sections 4–6 |
| 6 | interior uniqueness *L* = 6…13; block-boundary lemma for 6 ≤ *n* < 3000; the first 28 digits; first occurrences of the hard words *w*<sub>*L*,2</sub>, *w*<sub>*L*,3</sub> | Sections 4–7 |

## 3. Lean evidence (not re-run here)

This package ran **no `lake build`** and no git command. The declarations are named in Section 9.1 of the paper: `NormalityChecker.JacobiTripleProduct.eulerCube2_product_coverage_exact` (headline, actual infinite product), `jacobi_triple_product`, `jacobi_cube_identity`, `euler_pentagonal_theorem`, `eulerProduct_cube_eq_eulerCubeSum`, `eulerProduct_cubed_factors_eq_eulerCubeSum`; and in `NormalityChecker.EulerCubeCoverage`: `eulerCube2_coverage_exact`, `eulerCube2_coverage_exact_iff_wordAt`, `eulerCube2_exact_missing_word`, `eulerCube2_coverage_upper_of_typeA`, `no_typeA_five_to_seven`, `eulerCube2_typeA_exclusion`, `eulerCube2_hardWord_first`, `eulerCube2_exact_controls`, `eulerCube2_coverage_exact_small`, `eulerCube2_coverage_sharp_bounds`, `eulerCube2_coverage_log2_bracket`, `eulerCube2_coverage_rate`. The Phase 48 Hail gate (`lake build`, `Audit.lean`, `leanchecker`) passed on both modules at the pinned commit `fe205b578969a0dc7b1fb1749f0754317263a1cc` with standard axioms only (receipt: [`notes/phase48/verification.md`](../../notes/phase48/verification.md), §2; `leanchecker` replay of `EulerCubeCoverage` and `JacobiTripleProduct` exit 0).

## 4. What is not verified

* The hand proofs are **Paper proofs**; their equivalence with the Lean proofs was not checked mechanically.
* The uniqueness of the last word *W*(*L*), the explicit description of exceptional lengths, the deduction of disjunctivity and irrationality from coverage, and the oscillation limits ±½ (with the attainment statements) are Paper proofs, not Lean declarations.
* Scope note from R-E: the 273,116 hit-table checks of Section 5 of the script include the exhaustive range (163,840 admissible word–cut pairs for 8 ≤ *L* ≤ 16) and sampled boundaries and strides to *L* = 100; the thresholds for 13 ≤ *L* ≤ 18 are evaluations of the closed form against stored controls, not independent scans; the witness comparison of Section 4 compares first witnesses only and is not by itself an exclusion of later ones (the bound *n* ≤ 2*L* − 2 is the hand proof).
* Frequencies, simple normality and the discrepancy rate (GF-04, GF-20) are cited from the registry, not reproved.
* The bibliography is partly unread (see `references.bib` notes and `PRIORITY_AND_READINESS.md`); no MathSciNet or zbMATH search.
* No second AI review of the repaired version; no human specialist read.

## 5. Responses to review R-E

| R-E finding | Response |
|---|---|
| Major 1: “neither attained” is false (*U*(512) = 5, so the value ½ occurs) | Removed. Corollary B(iii) now states that ½ is attained at *N* = 2^(2*L*−1) for every *L* ≥ 5, and that −½ is not attained for *N* ≥ 251; B(i) specifies *L* ≥ 5 |
| Major 2: open questions ignored GF-443 | Questions 10.1 and 10.3 and the evidence table now credit GF-443 (all-radix effective bounds, ternary limits 9/32 and 81/200, binary strides 2 and 4) and reserve Open for exact thresholds, sharp constants and uniform-in-*r* remainders; the quaternary limit stays a finite measurement |
| Major 3: GF-16 hypotheses lost | Reduced *a*/*d*, *d* ≥ 2, gcd(*d*, *b*) = 1 restored, with the *X*/2 counterexample; GF-20 hypotheses restored |
| Major 4: digit formula credit | Phase 20 (Theorem 7(a), even/odd blocks), Phase 46 (Theorem 11, signed window formula and interior quotient), Phase 47 (hit table, necessity, seam analysis, certificates), Phase 48 (closure and Lean); the novelty statement is limited to the coverage result and the sources searched |
| Minor | Labels of irrationality and the ½-limits corrected; declaration names in the evidence table corrected; *D*<sub>*N*</sub> defined; exceptional-length densities 1/8 and 1/5 replace “sparse”; C2 case made exact; Adamczewski–Bugeaud, Bailey et al. and Nesterenko statements corrected or added; Formally Correct credit and pinned upstream revision added; bibliography notes updated; script comments corrected; README formula fixed |
