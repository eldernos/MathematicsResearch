# Candidate O — Exact binary word coverage of the cube of Euler's product

**Unreleased candidate for independent mathematical review, 5 December 2026 (revised after the cross-provider review R-E).** Author: Christopher Anderson, Independent Researcher. [Metadata](metadata.toml). **A cross-provider AI review (R-E, [`notes/phase49/r-e-euler-draft-review-astra.md`](../../notes/phase49/r-e-euler-draft-review-astra.md)) found 0 Critical and 4 Major defects in the first draft; all are repaired here. Cross-provider AI review is not independent human peer review; no human specialist has read this manuscript.**

## Headline theorem

Let *X* = (∏<sub>*n*≥1</sub> (1 − 2<sup>−*n*</sup>))³ = 0.0240845…, the cube of Euler's product at the nome ½, and let *T<sub>n</sub>* = *n*(*n*+1)/2. For every length *L* ≥ 5 the least prefix of the binary expansion of *X* that contains every binary word of length *L* has exactly

```math
N_{\min}(L)=T_{2^L-10}-2
```

digits, except for a sparse explicit set of *exceptional* lengths (*L* = 8, 15, 17, 30, 32, 34, 36, 61, 63, …) where it is *T*<sub>2<sup>*L*</sup>−18</sub> − 2. In each case exactly one word is the last to appear. Example, *L* = 8: all 256 bytes occur among the first **28,439** digits; the byte **01110111** is absent from the first 28,438 digits.

The proof reads the expansion off Jacobi's identity (∏(1 − *q*<sup>*n*</sup>))³ = Σ<sub>*m*≥0</sub> (−1)<sup>*m*</sup>(2*m*+1) *q*<sup>*T<sub>m</sub>*</sup>: after the first digit the expansion is the concatenation of blocks of lengths 2, 3, 4, …, block *n* being the *n*-bit two's complement of 2*n* (*n* even) or of −(2*n*+1) (*n* odd). Hence the largest covered length is ½ log<sub>2</sub> *N* + *O*(1), with oscillation limits ±½ (Paper proof), and *X* is disjunctive (every finite binary word occurs), hence irrational.

## Evidence

| Statement | Label |
|---|---|
| Exact thresholds and missing word, for the actual infinite product (`JacobiTripleProduct.eulerCube2_product_coverage_exact`, `EulerCubeCoverage.eulerCube2_coverage_exact`, `_exact_missing_word`) | **Kernel-verified** at commit `fe205b578969a0dc7b1fb1749f0754317263a1cc` (Phase 48 Hail gate; standard axioms only) |
| Self-contained hand proof of the same theorem, uniqueness of the last word, explicit description of exceptional lengths, oscillation ±½ | **Paper proof** (equivalence with the Lean proof not checked mechanically) |
| Thresholds and last words for *L* ≤ 12 (this includes uniqueness of the last word for 5 ≤ *L* ≤ 12), the digit blocks, the hit table | **Finite certificate** (`independent_check.py`); uniqueness for *L* ≥ 8 is a Paper proof (the hit table is strict) |
| Every word occurs infinitely often, disjunctive, irrational; limsup / liminf of *U*(*N*) − ½ log₂ *N* equal ±½ (½ is attained at *N* = 2^(2*L*−1), −½ is not attained for *N* ≥ 251) | **Paper proof**, deduced from the Kernel-verified coverage (the coverage itself is Kernel-verified) |
| Frequencies *f*<sub>0^*L*</sub> = *f*<sub>1^*L*</sub> = ½, simple normality in base 2 (GF-04, GF-20) | **Paper proof**, registry; not reproved here |
| Effective coverage bounds for every radix, stride and phase; ternary parity limits 9/32 and 81/200; binary strides 2 and 4 (GF-443) | **Paper proof**, Jacobi's identity as External input; cited, not reproved |
| Exact thresholds for radices *b* ≥ 3 and restricted phases, sharp constants for other strides, Euler square, coverage of rational multiples | **Open** (not claimed) |

Finite digit statistics are finite measurements only. This package ran no `lake build`; the Lean receipts are those recorded in Phase 48.

## Files

| File | Content |
|---|---|
| [`paper.pdf`](paper.pdf) | 17 pages, 502,042 bytes, SHA-256 `94f1c3814a8c5c4a14c8cdf0a75c17dd8932a65172ec1a532ece29dbb79b0178` |
| [`paper.tex`](paper.tex), [`byline.tex`](byline.tex), [`references.bib`](references.bib) | LaTeX source |
| [`independent_check.py`](independent_check.py) | exact replay of the finite parts (standard library only) |
| [`VERIFICATION.md`](VERIFICATION.md) | build record, script receipt, Lean declarations, scope |
| [`PRIORITY_AND_READINESS.md`](PRIORITY_AND_READINESS.md) | prior art, new content, human gates |
| [`metadata.toml`](metadata.toml) | machine-readable record |

## Reproduce

```sh
python3 -I -B papers/candidate-o-euler-cube-coverage-v1/independent_check.py
python3 -I -B -O papers/candidate-o-euler-cube-coverage-v1/independent_check.py
```

Build the PDF on Hail (not WSL) in a throwaway directory: `pdflatex`, `bibtex`, `pdflatex` ×2 with `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`. Details in [`VERIFICATION.md`](VERIFICATION.md).

## Licence and credits

CC BY 4.0. Phase 47 lower bounds and finite certificates (GF-442); Phase 48 Lean modules; Mathlib; and the upstream formalization `xiangyazi24/invitation-to-qseries-lean` (Apache-2.0), which the Jacobi module adapts. See the Credits paragraph of the paper.
