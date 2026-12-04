# Candidate M — Exact Finite Orders of Normality in Polynomial-Phase Digit Sequences

**Unreleased candidate. Not in `papers/manifest.toml`; no release tag; not submitted to alphaXiv, arXiv or any journal; no mathematician has been contacted.** Notes and Lean module pinned to `fe02fa5f5837fac2fb73bfb2631565d0c3b98145`. **Cross-provider AI review is not independent human peer review.**

## The headline theorem

Let *P* be a real polynomial of degree *d* ≥ 1 with irrational leading coefficient α, let *b* ≥ 2, and

```math
X_b(P) = sum over n >= 0 of b^(-n-1) * floor( b * frac(P(n)) ).
```

Call it *k*-normal if every word of length *k* has limiting frequency *b*^(−*k*); the *order* is the largest such *k*. Every word frequency exists and depends only on *b*, *d* and δ = frac(*d*! α). The digits at any *d* distinct offsets are jointly uniform. At *d*+1 offsets they are jointly uniform **if and only if** *b* divides a coefficient of the primitive integer relation among the evaluations (for consecutive offsets: *b* | C(*d*,*i*) for some 0 < *i* < *d*). For a prime *p* and *d* = *p*ᵃ the order in radix *p* is at least *d* + ⌊*d*/2⌋ (not sharp in general); degree one has order exactly 1; and for **every** real cubic with irrational leading coefficient *X*₃(*P*) has order exactly 4. A terminating exact algorithm computes the order and every word frequency for algebraic δ, and a cutoff depending only on (*b*, *d*) shows that no *X*_b(*P*) is fully normal or even disjunctive.

## Evidence

Written proofs (**Paper proof**); three integer statements are **Kernel-verified** in `NormalityChecker/ArithmeticBalance.lean` (registry `GF-341`); exact **Finite certificates** replayed by an independent script (the script also corrected a presentation point: the linear forms *F*₄(0000) = 13/6 − 3δ and *F*₃(000) = δ/2 − 23/72 hold only at δ = 1/√2 after reducing quadratics in δ). No benchmark status changes. See [VERIFICATION.md](VERIFICATION.md) and [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md).

## Files

| # | File | Content |
|---|---|---|
| 1 | [paper.tex](paper.tex) | manuscript source |
| 2 | [paper.pdf](paper.pdf) | compiled on Hail; 12 pages; 502,428 bytes; SHA-256 `bc7538413da7d1ce98c13650a8186ea3ba018efbfdb2871280767b80309cc1a1` |
| 3 | [references.bib](references.bib) | bibliography; unread or unverified items are flagged |
| 4 | [independent_check.py](independent_check.py) | exact recomputation (36,379 assertions, standard library, no floating point) |
| 5 | [VERIFICATION.md](VERIFICATION.md), [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md) | records, priority and readiness |
| 6 | [byline.tex](byline.tex), [metadata.toml](metadata.toml), [submission/abstract.txt](submission/abstract.txt) | author block, metadata, abstract |

## Reproduce

```sh
python3 -I -B papers/candidate-m-polynomial-phase-v1/independent_check.py   # a few seconds
```
