# Candidate L, version 2 — Arithmetic Reflection and Exact Digit Laws in Divisibility-Chain Lambert Series

**Unreleased candidate. Not in `papers/manifest.toml`; no release tag; not submitted to alphaXiv, arXiv or any journal; no mathematician has been contacted.** Notes and Lean module pinned to `fe02fa5f5837fac2fb73bfb2631565d0c3b98145`. **Cross-provider AI review is not independent human peer review.**

This package leaves [`../candidate-l-reciprocal-fermat-v1/`](../candidate-l-reciprocal-fermat-v1/) untouched. It extends the geometric chain *a*ₙ = *c*ⁿ of version 1 to every divisibility chain and adds a comparison with the public announcement of Sude (8 September 2026), whose displayed integer for the reciprocal Fermat constant already contains the dyadic reflected prefix, and with the project's own unpublished Phase 45 note on weighted chains. The package was revised after the Phase 45 cross-provider review R6.

## The headline theorem

A *chain* is an integer sequence 2 ≤ *a*₁ | *a*₂ | … with multipliers *m*ₙ = *a*ₙ₊₁/*a*ₙ ≥ 2. For a base *b* ≥ 2 let *R* = Σ 1/(*b*^(*a*ₙ) − 1) = Σ ν(*u*) *b*^(−*u*), where ν(*u*) = #{*n* : *a*ₙ | *u*}. Then the first *a*ₖ base-*b* digits of *R* spell the integer

```math
w_k = k + sum over 1 <= i < a_k of nu(i) b^i
```

(the *reflection identity*: the digits at *x* = 1/*b* are governed by the Lambert value at the dual point *x* = *b* in ℤ_*b*). Consequences: a counter law, the bound *t*ₖ ≤ *k* on trailing runs of the top digit, a block structure of level *k*+*J* in which no carry crosses a block boundary when *w*ₖ + *J* < *b*^(*a*ₖ), existence and an explicit series for every word frequency with counting error *O*_L(log *N*), **simple nonnormality of every chain in its defining base (normality order 0)**, sparse support with explicit order caps, an ergodic, atomless, full-support limit measure of Hausdorff dimension zero, and an existing extreme discrepancy *D*∞. For *a*ₙ = 2ⁿ, *b* = 2: ones-frequency 0.53701074643456627…, reciprocal Fermat complement 0.46298925356543372…, and *D*∞ ∈ [0.211806683357029269532497753, …755].

## Evidence

Written proofs (**Paper proof**), kernel-verified integer ingredients in `NormalityChecker/ArithmeticBalance.lean` (registry `GF-342`, `GF-343`; `GF-297`, `GF-298` for the geometric case), exact **Finite certificates** replayed by an independent script. Priority is provisional: the dyadic integer, the qualitative geometric statements and the weighted geometric residue are Sude's, and the weighted orbit law, atomlessness and discrepancy convergence for chains are in the project's Phase 45 note H/J. No benchmark status changes. See [VERIFICATION.md](VERIFICATION.md) and [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md).

## Files

| # | File | Content |
|---|---|---|
| 1 | [paper.tex](paper.tex) | manuscript source (siblings use `paper.tex`, not `main.tex`) |
| 2 | [paper.pdf](paper.pdf) | compiled on Hail; 17 pages; 550,672 bytes; SHA-256 `a50ef98c5d57a296e7789ab74fa5c4afc8e8985273136dab8db169700c940001` |
| 3 | [references.bib](references.bib) | bibliography; unread or unverified items are flagged in each entry |
| 4 | [independent_check.py](independent_check.py) | exact recomputation (907,735 predicate evaluations, standard library, no floating point) |
| 5 | [VERIFICATION.md](VERIFICATION.md) | build and check records |
| 6 | [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md) | honest priority position and readiness |
| 7 | [byline.tex](byline.tex), [metadata.toml](metadata.toml), [submission/abstract.txt](submission/abstract.txt) | author block, metadata, plain-text abstract |

## Reproduce

```sh
python3 -I -B papers/candidate-l-divisibility-chain-v2/independent_check.py   # about 16 s
```
