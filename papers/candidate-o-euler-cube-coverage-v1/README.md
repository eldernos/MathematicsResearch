# Candidate O — Exact binary word coverage of the cube of Euler's product

**Unreleased candidate for independent mathematical review, 12 December 2026 (revised after cross-provider review R-E and the publication-pass audit; release license pending; HELD PENDING HUMAN GATES).** Author: Christopher Anderson, Independent Researcher. [Metadata](metadata.toml) · [Verification map](VERIFICATION.md) · [Novelty ledger](LEDGER.md) · [Priority & readiness](PRIORITY_AND_READINESS.md) · [Changes](CHANGES.md).

**Cross-provider AI review and audit are not independent human peer review; no human specialist has read this manuscript.**

## Headline theorem

Let *X* = (∏<sub>*n*≥1</sub> (1 − 2<sup>−*n*</sup>))³ = 0.0240845…, the cube of Euler's product at the nome ½, and let *T<sub>n</sub>* = *n*(*n*+1)/2. For every length *L* ≥ 5 the least prefix of the binary expansion of *X* that contains every binary word of length *L* has exactly

```math
N_{\min}(L)=T_{2^L-10}-2
```

digits, except for an explicit set of *exceptional* lengths (*L* = 8, 15, 17, 30, 32, 34, 36, 61, 63, …; lower density 1/8 and upper density 1/5 in the integers, with no asymptotic density) where it is *T*<sub>2<sup>*L*</sup>−18</sub> − 2. In each case exactly one word is the last to appear (*W*(*L*) = 2<sup>*L*−1</sup> − 9 when exceptional, 2<sup>*L*−1</sup> − 5 otherwise). Example, *L* = 8: all 256 bytes occur among the first **28,439** digits; the byte **01110111** is absent from the first 28,438 digits and first completes at digit 28,439.

The proof reads the expansion off Jacobi's identity (∏(1 − *q*<sup>*n*</sup>))³ = Σ<sub>*m*≥0</sub> (−1)<sup>*m*</sup>(2*m*+1) *q*<sup>*T<sub>m</sub>*</sup>: after the first digit the expansion is the concatenation of blocks of lengths 2, 3, 4, …, block *n* being the *n*-bit two's complement of 2*n* (*n* even) or of −(2*n*+1) (*n* odd). Hence the largest covered length is ½ log<sub>2</sub> *N* + *O*(1), with oscillation limits ±½ (+½ attained at *N* = 2<sup>2*L*−1</sup> for all *L* ≥ 5; −½ never attained for *N* ≥ 251), and *X* is disjunctive (every finite binary word occurs infinitely often), hence irrational.

## Evidence summary

Full statement-by-statement map with exact pinned Lean line numbers: [`VERIFICATION.md`](VERIFICATION.md).

| Statement | Label |
|---|---|
| Exact coverage equivalence for the actual infinite product *X* = *E*₂³ (`JacobiTripleProduct.eulerCube2_product_coverage_exact` L2544, `EulerCubeCoverage.eulerCube2_coverage_exact` L1369) | **Kernel-verified** at commit `3a5340bcc04018353848c9b7a4bef005eb28b91f` (byte-identical to Phase 48 Hail gate `fe205b57...`, standard axioms only) |
| Absence of *W*(*L*) through *N*<sub>min</sub>(*L*) − 1 (`EulerCubeCoverage.eulerCube2_exact_missing_word` L1338; transfers to *X* via `eulerProduct_cube_eq_eulerCubeSum` L2521) | **Kernel-verified** (series) / **Lean-supported paper proof** (*X*) |
| Uniqueness of the last word *W*(*L*) for every *L* ≥ 5 (one-window deduction from coverage and missing-word theorems; corroborated by strict hit table *L* ≥ 8 and finite scan *L* ≤ 12) | **Lean-supported paper proof** |
| Independent hand proof of Theorem A, parametrization and densities 1/8, 1/5 of exceptional lengths, oscillation limits ±½ (and +½ attainment), disjunctivity and irrationality | **Paper proof** (non-attainment of −½ for *N* ≥ 251 is a **Lean-supported paper proof** via `eulerCube2_coverage_sharp_bounds` L1476) |
| Brute-force thresholds and unique last words for *L* ≤ 12 from 8,822,099 bracket-derived digits, hit table 8 ≤ *L* ≤ 16, seam checks | **Finite certificate** (`independent_check.py`, 933,320 checks) |
| Frequencies *f*<sub>0^*L*</sub> = *f*<sub>1^*L*</sub> = ½, simple normality in base 2, *1 − D<sub>N</sub>* rate (GF-04, GF-20); all-radix/phase coverage bounds, ternary limits 9/32 and 81/200, binary strides 2 and 4 (GF-443) | **Paper proof** (cited from repository registry; *D<sub>N</sub>* → 1 is **Kernel-verified** for series via `EulerPentagonal.eulerCube_discrepancy_tendsto_one` L464) |
| Exact thresholds for radices *b* ≥ 3 and restricted phases, sharp constants for nontrivial binary strides *r* ≥ 2 other than 2 and 4, quaternary limit, Euler square, general coverage of coprime rational multiples | **Open** (not claimed) |

Finite digit statistics are finite measurements only. This package ran no `lake build`; the Phase 48 Hail verification receipts stand.

## Files

| File | Content |
|---|---|
| [`paper.pdf`](paper.pdf) | 18 pages, 515,180 bytes, SHA-256 `8ff735455fad328d2ef58f7afbd7770182c95be7bc493252d8d1940f64f4fb57` |
| [`paper.tex`](paper.tex), [`byline.tex`](byline.tex), [`references.bib`](references.bib) | LaTeX source (30 distinct Lean targets / 65 `\leanpin` calls / 80 PDF URI annotations at `3a5340b`) |
| [`independent_check.py`](independent_check.py) | Exact zero-float finite certificate (standard library only, 933,320 checks) |
| [`VERIFICATION.md`](VERIFICATION.md) | Theorem-by-theorem single-label map, Lean pins, build & script receipts |
| [`LEDGER.md`](LEDGER.md) | Claim-to-source novelty ledger and primary-source bibliography audit |
| [`PRIORITY_AND_READINESS.md`](PRIORITY_AND_READINESS.md) | Prior art, provisional novelty, and mandatory human gates |
| [`CHANGES.md`](CHANGES.md) | Revision log across R-E and the publication pass |
| [`metadata.toml`](metadata.toml) | Machine-readable metadata record |
| [`submission/`](submission/) | Held submission drafts (`abstract.txt`, `alphaxiv.md`, `announcement.md`, `summary.md`, `reviewer-inquiry.md`, `reviewer-packet.md`) |

## Reproduce

```sh
python3 -I -B papers/candidate-o-euler-cube-coverage-v1/independent_check.py
python3 -I -B -O papers/candidate-o-euler-cube-coverage-v1/independent_check.py
```

Build the PDF on Hail (not WSL) in a throwaway directory: `pdflatex`, `bibtex`, `pdflatex` ×2 with `SOURCE_DATE_EPOCH=1797033600 TZ=UTC`. Details in [`VERIFICATION.md`](VERIFICATION.md).

## Licence and credits

**Release license pending owner decision** (unreleased candidate; copyright 2026 Christopher Anderson). Phase 20 (GF-04) and Phase 46 digit-block foundations; Phase 47 coverage analysis and finite certificates (GF-442, GF-443); Phase 48 Lean modules; Mathlib; and the upstream formalization `xiangyazi24/invitation-to-qseries-lean` (Apache-2.0, Xiang Huang / Formally Correct project, following Chan 2011), which `JacobiTripleProduct.lean` adapts. See the Credits paragraph of the paper.
