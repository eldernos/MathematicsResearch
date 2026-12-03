# Candidate J — Exact discrepancies of automatic and morphic constants

**Unreleased candidate. Not in `papers/manifest.toml`; no release tag; not submitted; no mathematician has been contacted.** Pinned to the Phase 42 commit `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (baseline receipt `b25ee4f655c9362c70478028b3d3f03fd16108d6`). Cross-provider AI review is not independent human peer review.

## The headline theorem

For a real number *x* and an integer base *b* ≥ 2, let *D*∞(*x*; *b*) be the limit, as *N* → ∞, of the largest deviation over all intervals [*u*, *v*) of the proportion of the first *N* points {*bⁿx*} (fractional parts) falling in the interval, from the length *v* − *u*. Let *t*ₙ be the Thue–Morse sequence (the parity of the number of binary ones in *n*), let τ*_b* be the sum of *t*ₙ·*b*^−(*n*+1) over *n* ≥ 0, and let *Y_b* be the infinite product of 1 − *b*^−(2^*j*) over *j* ≥ 0 (Mahler's reciprocal). Then for every base *b* ≥ 2

```math
D(τ_b ; b) = Y_b = (1 − 1/b)(1 − 1/b²)(1 − 1/b⁴)(1 − 1/b⁸) ⋯
```

and, for Mahler's number *Y_b* itself,

```math
D(Y_2 ; 2) = Y_2 ≈ 0.35018,    D(Y_3 ; 3) = (2/3) Y_3 ≈ 0.39012,    D(Y_b ; b) = 2 Y_b − 1  for b ≥ 4.
```

In base two, *Y*₂ is therefore an exact fixed point of its own discrepancy. These values are transcendental (Mahler 1929).

The proof is a **finite-depth extremal-endpoint principle** (Theorem A): for a uniquely ergodic digit subshift whose radix image has no atoms and whose cylinders of length *L* beyond some fixed depth have mass at least *b*^−(*L*−1), the supremum and infimum of the excess function *F*(*t*) − *t* over the whole interval [0, 1] are attained at endpoints of finitely many cylinder hulls. The limiting discrepancy is thus a finite optimisation over exact cylinder masses. The same principle gives closed forms for the Rudin–Shapiro and regular paperfolding constants, a lower bound 1 − 1/*b* for every Sturmian constant that is sharp at the Fibonacci word, and a sharp dichotomy for rational multiples *Y_b*/*d* governed by the primes *p* | *d* whose multiplicative order of *b* is a power of two.

## Files

| # | File | Content |
|---|---|---|
| 1 | [paper.tex](paper.tex) | manuscript source |
| 2 | [paper.pdf](paper.pdf) | compiled on Hail (`pdflatex`, `bibtex`, `pdflatex` ×2), 18 pages, 0 undefined references |
| 3 | [references.bib](references.bib) | bibliography; uncertain bibliographic details are flagged in the ledger |
| 4 | [LEDGER.md](LEDGER.md) | claim-by-claim evidence ledger, dependency map, R6 repair table, unresolved issues |
| 5 | [VERIFICATION.md](VERIFICATION.md) | reproduction commands, certificate runs, review status, repository gates |
| 6 | [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md) | priority assessment, plain summary, readership, unsent outreach draft, scope decision, readiness classification |
| 7 | [independent_check.py](independent_check.py) | independent exact recomputation (160,360 assertions, standard library, no floating point) |
| 8 | [byline.tex](byline.tex) | author block (owner-approved wording) |
| 9 | [metadata.toml](metadata.toml) | manuscript metadata |
| 10 | [submission/ALPHAXIV_SETUP.md](submission/ALPHAXIV_SETUP.md) | alphaXiv AI Track setup sheet (17 items; not submitted) |
| 11 | [submission/abstract.txt](submission/abstract.txt) | plain-text abstract |
| 12 | [submission/summary.md](submission/summary.md) | one-paragraph summary |
| 13 | [submission/announcement.md](submission/announcement.md) | announcement drafts (not posted) |
| 14 | [submission/reviewer-inquiry.md](submission/reviewer-inquiry.md) | inquiry templates (not sent) |
| 15 | [submission/reviewer-packet.md](submission/reviewer-packet.md) | statement and proof route of Theorems A and B |
| 16 | README.md | this index |

## Survey of the results

| Result | Statement (short form) | Evidence | Proof |
|---|---|---|---|
| A | Finite-depth extremal-endpoint principle (`GF-279`) | Paper proof | [paper.tex §2](paper.tex) |
| B | Thue–Morse: *D*(τ*_b*; *b*) = *Y_b*; two-digit law; Mahler's reciprocal in three regimes | Paper proof; Finite certificate | §3 |
| C | Rudin–Shapiro: normal of order exactly 3; *D*(ρ₂; 2) = (797 + ρ₂)/8192 | Paper proof; Finite certificate | §4 |
| D | Paperfolding: normal of order exactly 2; *D*(*P*₂; 2) = 15/16 + *P*₂ − *P*₂^(−1/3); *P*₂/3 simply normal | Paper proof; Finite certificate | §4 |
| E | Sturmian words: *D* ≥ 1 − 1/*b*, equality at the Fibonacci word; Christoffel spikes above 1/2 | Paper proof; Finite certificate | §5 |
| F | Rational multiples *Y_b*/*d*: scaling law for non-dyadic-order *d*; Fermat-order *d* with discrepancy tending to 1 (and 1/2 along 2^(2^*k*) − 1); eight explicit *d* where τ₂/*d* is not simply normal (`GF-280`) | Paper proof; Finite certificate; External input (finite-state dimension) | §6 |

**Scope.** Nothing here is verified by the Lean kernel. Transcendence of the closed forms and finite-state dimension zero rest on published theorems cited as external input. The statements are not claimed to decide normality of any constant in the benchmark roster and change no benchmark status; the zero-dimension limitation is the barrier `BA-135`. Finite digit statistics in the check script are finite measurements only.

**Related Phase 42 documents.** [Research note](../../notes/phase42/w1-wildcard-gemini.md) · [R6 cross-provider review](../../notes/phase42/r6-review-wildcard-gemini-sol.md) · registry entries `GF-279`, `GF-280` in [`docs/registry/GF.toml`](../../docs/registry/GF.toml).
