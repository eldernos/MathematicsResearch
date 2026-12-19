<!-- BEGIN SUPERSEDED -->
> **Superseded.** This directory keeps version 1.0 of *Exact Finite Orders of Normality in Polynomial-Phase Digit Sequences*, unchanged apart from this notice, so that links into it from posted-version records, preprints and closed phase notes stay valid. The newest version is in [candidate-m-polynomial-phase-v2](../candidate-m-polynomial-phase-v2) (version 2.0). All versions are listed in the [manuscript directories](../DIRECTORIES.md).
<!-- END SUPERSEDED -->

# Candidate M — Exact Finite Orders of Normality in Polynomial-Phase Digit Sequences

**Unreleased candidate. Not in `papers/manifest.toml`; no release tag; not submitted to alphaXiv, arXiv or any journal; no mathematician has been contacted.** Notes and Lean module pinned to `fe02fa5f5837fac2fb73bfb2631565d0c3b98145`. Revised after the Phase 45 cross-provider review R6. **Cross-provider AI review is not independent human peer review.**

## The headline theorem

Let *P* be a real polynomial of degree *d* ≥ 1 with irrational leading coefficient α, let *b* ≥ 2, and

```math
X_b(P) = sum over n >= 0 of b^(-n-1) * floor( b * frac(P(n)) ).
```

Call it *k*-normal if every word of length *k* has limiting frequency *b*^(−*k*); the *order* is the largest such *k*. Every word frequency exists and depends only on *b*, *d* and δ = frac(*d*! α); it is the volume of an explicit finite union of polytopes. The digits at any *d* distinct offsets are jointly uniform. At *d*+1 offsets they are jointly uniform **if and only if** *b* divides a coefficient of the primitive integer relation among the evaluations (for consecutive offsets: *b* | C(*d*,*i*) for some 0 < *i* < *d*). For a prime *p* and *d* = *p*ᵃ the order in radix *p* is at least *d* + ⌊*d*/2⌋ (not sharp in general); degree one has order exactly 1. **Binary quadratics** (new in this revision, Theorem G): the order is 3 except when {4α} is 1/√12 or 1 − 1/√12, where it is 4 although a visible relation exists. For **every** real cubic with irrational leading coefficient *X*₃(*P*) has order exactly 4. A terminating exact algorithm computes the order and every word frequency for algebraic δ, and a cutoff depending only on (*b*, *d*) shows that no *X*_b(*P*) is fully normal or even disjunctive.

**Scope.** Only the coding *n* ↦ ⌊*b* {*P*(*n*)}⌋ with irrational leading coefficient is treated. A rational leading coefficient does **not** make the digits periodic (for *Q*(*n*) = *n*²/4 + α*n* the digits are not periodic), and the cubic *n*³ with rational coefficient has all digits zero. The family is well studied as bracket words, where existence of word frequencies and non-disjunctivity are prior art in greater generality; priority for the criteria, the exact orders and the algorithm is provisional, and the same classification of binary quadratics already appears in the project's unpublished Phase 45 H/J note.

## Evidence

Written proofs (**Paper proof**); three integer statements are **Kernel-verified** in `NormalityChecker/ArithmeticBalance.lean` (registry `GF-341`); exact **Finite certificates** replayed by an independent script (it also corrected a presentation point: the linear forms *F*₄(0000) and *F*₃(000) hold only at δ = 1/√2 after reducing quadratics in δ). The tables of finite digit counts are **finite measurements**, not evidence for any limit. No benchmark status changes. See [VERIFICATION.md](VERIFICATION.md) and [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md).

## Files

| # | File | Content |
|---|---|---|
| 1 | [paper.tex](paper.tex) | manuscript source |
| 2 | [paper.pdf](paper.pdf) | compiled on Hail; 14 pages; 525,732 bytes; SHA-256 `2f5c0e9b28c6905724745fbf9f05e7ec0f84692567a029e88b8ec793e1578836` |
| 3 | [references.bib](references.bib) | bibliography; unread or unverified items are flagged |
| 4 | [independent_check.py](independent_check.py) | exact recomputation (36,820 assertions plus 1,600,000 certified digits, standard library, no floating point) |
| 5 | [VERIFICATION.md](VERIFICATION.md), [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md) | records, priority and readiness |
| 6 | [byline.tex](byline.tex), [metadata.toml](metadata.toml), [submission/abstract.txt](submission/abstract.txt) | author block, metadata, abstract |

## Reproduce

```sh
python3 -I -B papers/candidate-m-polynomial-phase-v1/independent_check.py      # about 4 s
python3 -I -B -O papers/candidate-m-polynomial-phase-v1/independent_check.py   # identical checks
```
