# W2-E-EulerDraft-Sonnet — Candidate O handoff (Phase 49), revised after R-E

**5 December 2026.** Agent: Claude Sonnet 5.5. Branch `research/phase-49-infinite-digit-laws`, based on verified commit `fe205b578969a0dc7b1fb1749f0754317263a1cc`. No git command, no `lake build`; files created only in `papers/candidate-o-euler-cube-coverage-v1/` and this note. `papers/manifest.toml`, `CANDIDATES.md`, `alphaxiv-records.toml`, `SHA256SUMS` and all existing `papers/` directories are untouched (not registered; that is for the orchestrator/Chris).

## Deliverable

Standalone draft [`papers/candidate-o-euler-cube-coverage-v1/`](../../papers/candidate-o-euler-cube-coverage-v1/): `paper.tex`, `byline.tex`, `references.bib`, `metadata.toml`, `README.md`, `PRIORITY_AND_READINESS.md`, `VERIFICATION.md`, `independent_check.py`, `paper.pdf`.

Headline: *X* = (∏(1 − 2^−n))³; exact least covering prefix for every binary word of length *L* ≥ 5, *N*_min(*L*) = *T*(2^*L*−10) − 2, or *T*(2^*L*−18) − 2 for exceptional lengths (8; 15, 17; 30..36 even; 61..75; …); unique last word 2^(L−1)−5 or 2^(L−1)−9. *L* = 8: 28,439 and 01110111. Self-contained hand proof (Jacobi cube identity from the triple product, block theorem, windows, hit table, both branches, `no_typeA_five_to_seven`, why the word is missing one digit earlier). Section 9 names `JacobiTripleProduct.eulerCube2_product_coverage_exact` with the `EulerCubeCoverage` and Jacobi declarations, the pinned commit, standard axioms, the `leanchecker` replay and the AI-review disclaimer.

## Build record

| Item | Value |
|---|---|
| Build | Hail, `/tmp/candidate_o_build` (script `/tmp/build_o.sh`), pdflatex + bibtex + pdflatex ×2, `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`; `~/phase38-full-gate` never touched |
| Pages / size | 17 / 502,042 bytes (first draft: 15 / 485,979) |
| `paper.pdf` SHA-256 | `94f1c3814a8c5c4a14c8cdf0a75c17dd8932a65172ec1a532ece29dbb79b0178` (identical to the Hail copy; the first draft's `c677ad7045927799…` is superseded) |
| Log | no overfull/underfull/undefined/warning lines; 12 of 12 bib entries cited; throwaway `/tmp/candidate_o_build` deleted afterwards |
| `independent_check.py` | SHA-256 of the script `51eb7bb769f4c9b5b5410ebb5311979cc1811a9c4a05548733fc0e74fb1f37e8` (only comments and the docstring changed after R-E); exact integers/`Fraction` only, zero floats, zero `assert`, no project import; 933,320 checks, exit 0, ~10 s; stdout byte-identical under `-I -B` and `-I -B -O`, stdout SHA-256 `81e5a12f35f1124493341e77df52ec30942042fc5281ca025c176578b6fa1c3e` |

## Discrepancies in the brief

1. **GF-449 is mis-specified.** It is the 2-adic ruler law for Lambert frequencies (GF-432 family), not Euler. Euler entries used: GF-442, GF-450 (Jacobi triple product), GF-04, GF-16, GF-20.
2. **`notes/phase48/w1-a-euler-exact-coverage-sol.md` does not exist.** The real note is `w1-a-euler-exact-audit-sonnet.md`.
3. The Lean/Jacobi receipts are Phase 48's (`notes/phase48/verification.md`); this draft re-ran nothing in Lean.

## Open human-review gates (details in `PRIORITY_AND_READINESS.md`)

MathSciNet/zbMATH search outstanding; no human has read the hand proofs and no second model reviewed them; hand-proof/Lean equivalence unchecked; uniqueness of the last word, exceptional-length description and ±½ oscillation are not Lean declarations; bibliography partly unread (Erdős 1948 from secondary sources; Jacobi/Andrews theorem numbers; Mathlib and Lean 4 entries from memory). Cross-provider AI review is not independent human peer review.

## Repairs after review R-E (`r-e-euler-draft-review-astra.md`: 0 Critical, 4 Major)

1. **Oscillation attainment.** “Neither attained” removed. Corollary B(iii): the value ½ is attained at *N* = 2^(2*L*−1) for every *L* ≥ 5 (e.g. *U*(512) = 5); −½ is not attained for *N* ≥ 251 (strict bound), and small *N* can reach it (*U*(2) = 0). B(i) now says *L* ≥ 5.
2. **GF-443.** Read in `docs/registry/GF.toml`. Scope, prior-work paragraph, evidence table and Questions 10.1 and 10.3 now credit the proved all-radix effective bounds, the ternary limits 9/32 and 81/200, and the binary strides 2 and 4 (½*r*²4^*L*); Open is reserved for exact thresholds (radices ≥ 3, restricted phases), sharp constants for other strides, uniform-in-*r* remainders; the quaternary limit is a finite measurement.
3. **GF-16 / GF-20.** Reduced *a*/*d*, *d* ≥ 2, gcd(*d*, *b*) = 1 restored (GF-20: gcd(*a*, *d*) = gcd(2, *d*) = 1 and odd order of 2), with the *X*/2 base-2 counterexample (discrepancy → 1).
4. **Attribution.** Phase 20 (GF-04, Theorem 7(a)) for the even/odd blocks, Phase 46 (Theorem 11) for the signed window formula and interior quotient, Phase 47 for the hit table, necessity, seam analysis and finite certificates, Phase 48 for closure and Lean. The novelty statement is confined to the exact coverage result.
5. **Minor.** Irrationality and infinitely-many-occurrences relabelled Paper proof; declaration names corrected (`eulerProduct_cube_eq_eulerCubeSum`, `eulerCube2_coverage_sharp_bounds`, `eulerCube2_coverage_rate`); *D*<sub>*N*</sub> defined; densities 1/8 and 1/5 replace “sparse”; C2 case made exact (*H*/2 − 3 ≤ *n* ≤ *H*/2 + 3); self-contained qualified (proof from the quoted classical triple product and finite base cases); Nesterenko transcendence remark with a new bib entry (DOI as recorded in Phase 20 §4, not re-read); Adamczewski–Bugeaud and Bailey et al. statements corrected; Formally Correct credit and pinned upstream revision added; bibliography notes updated (the R-E-confirmed Erdős, Mathlib and Lean 4 records are attributed to R-E, not re-read here); README formula and rows fixed; script scope corrections recorded (comments only; stdout unchanged: 933,320 checks, stdout SHA-256 `81e5a12f…1c3e`); review status recorded in the paper, metadata, `VERIFICATION.md` and `PRIORITY_AND_READINESS.md` with the explicit statement that it is **not** independent human peer review.

## Next steps for the orchestrator

Register the package in `papers/manifest.toml`/`CANDIDATES.md`/`SHA256SUMS` if Chris accepts it; add a registry/portal link if wanted.
