<!-- BEGIN SUPERSEDED -->
> **Superseded.** This directory keeps version 1.0 of *Exact Digit Laws and Arbitrary Finite Orders of Normality for Quadratic-Exponent q-Series*, unchanged apart from this notice, so that links into it from posted-version records, preprints and closed phase notes stay valid. The newest version is in [candidate-i-qseries-automata-v2](../candidate-i-qseries-automata-v2) (version 2.0). All versions are listed in the [manuscript directories](../DIRECTORIES.md).
<!-- END SUPERSEDED -->

# Candidate I — Exact digit laws and arbitrary finite orders of normality for quadratic-exponent q-series

**Unreleased candidate. Not in `papers/manifest.toml`; no release tag; not submitted; no mathematician has been contacted.** Pinned to Phase 41 commit `b4c8865f9730b58d84492848d8964e804d87f74b`. Cross-provider AI review is not independent human peer review.

| # | File | Content |
|---|---|---|
| 1 | [paper.tex](paper.tex) | manuscript source |
| 2 | [paper.pdf](paper.pdf) | compiled on Hail (`pdflatex`, `bibtex`, `pdflatex` ×2), 12 pages, 0 undefined references |
| 3 | [references.bib](references.bib) | bibliography; primary texts not opened are flagged in the ledger |
| 4 | [LEDGER.md](LEDGER.md) | claim-by-claim evidence ledger, dependency map, Lean inventory, unresolved issues |
| 5 | [VERIFICATION.md](VERIFICATION.md) | reproduction commands, certificate runs, review status, R4 repair log |
| 6 | [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md) | priority assessment, plain summary, readership, unsent outreach draft, readiness classification |
| 7 | [independent_check.py](independent_check.py) | independent exact recomputation of the headline examples |
| 8 | [byline.tex](byline.tex) | author block (owner-approved wording) |
| 9 | [metadata.toml](metadata.toml) | manuscript metadata |
| 10 | [submission/abstract.txt](submission/abstract.txt) | plain-text abstract |
| 11 | [submission/summary.md](submission/summary.md) | one-paragraph summary |
| 12 | [submission/alphaxiv.md](submission/alphaxiv.md) | alphaXiv draft (not submitted) |
| 13 | [submission/announcement.md](submission/announcement.md) | announcement drafts (not posted) |
| 14 | [submission/reviewer-inquiry.md](submission/reviewer-inquiry.md) | inquiry templates (not sent) |
| 15 | [submission/reviewer-packet.md](submission/reviewer-packet.md) | statement and proof route of Theorems A and B |
| 16 | README.md | this index |

**Main results.** (A) Every base-`b` word frequency of `Y = d^{-1} sum c(n) b^{-Q(n)}` (quadratic `Q`, quasipolynomial `c`, `gcd(b, d) = 1`) is computed by a finite oriented residue automaton with at most `d + 1` sites; `Y` is irrational with finite-state dimension `0`, and the extreme interval discrepancy is explicit. (B) Normality of order `k` forces `b^k <= d + 1`; this is sharp at `d = b^k - 1`, and every positive integer is the exact order of a rational multiple of a dilated Jacobi function `phi(-b^{-b^k})`. (C) Two series at the same argument have an exact joint digit law (`9/16` and `5/9`). Nothing here claims normality of any constant; the finite automaton core is Kernel-verified, the transfer to the infinite series is a Paper proof.

**Related Phase 42 documents.** [Stage 0 reconstruction of `GF-254`, `GF-255`, `GF-257`](../../notes/phase42/s0-audit-automata-ray-lambert-sol.md) · [R4 cross-provider manuscript review](../../notes/phase42/r4-review-manuscripts-gemini.md) · [Candidate G outline](../../notes/phase42/p2-candidate-g-outline-sonnet.md).
