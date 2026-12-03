# Reviewer packet: Candidate H, version 2.0

**NOT SUBMITTED / NOT SENT. Cross-provider AI review is not independent human peer review.**

## Contents to send (if the owner decides to)
* `paper.pdf` (SHA-256 `a6c398a7d0cb22f0f30cacbbdb631cabb81cd5b0cc31ffe5f866550d09d9699e`), `LEDGER.md`, `VERIFICATION.md`, `independent_check.py`.
* Pinned source: repository commit `20df915da5b16ba7548c9eaa8d7c7234adaefd30`; research note `notes/phase42/w1-partitions-astra.md` for the full bank proofs.

## What is formally verified (Lean 4 kernel, pinned commit)
The 16 N^2 partition (`quadratic_dyadic_partition` and four helpers), Fermat self-similarity, binary-depth and denominator-conservation lemmas, the three factorial prime-support lemmas, four algebraic helpers for several rows.

## What is a written proof (AI review only)
The scalar and joint bank theorems (both proved in full), the polylogarithmic construction, the lower bound. The several-row, slot and selective-localization statements are cited extensions with outline-only proofs in the manuscript; the doubled-logarithm floor is a cited pointer.

## What is an external input checked only by AI audit
Breuillard–Varjú Proposition 24 and Dobrowolski (principal bound), verified against the primary texts by the Phase 43 audit `S0-Audit-Banks-CM-Automata-Sol` (`c8d554b`, cross-checked by `R1-Gemini`); no human has checked them.

## Questions for a reader
1. Is the single-coordinate specialization of Breuillard–Varjú Proposition 24 stated correctly, and does the Dobrowolski step exclude every non-cyclotomic factor?
2. Is the small-order counting step (primes in [K, 2K) and good indices) correct?
3. Does the elementary two-recurrence argument with random signs give the stated (log p)^(4S+3) (log log p)^2, in particular (log p)^7 (log log p)^2 for S = A = 1?
4. Is any of this already in the literature?

## Not claimed
Anything about the digits of log 2; optimality of the exponent of log N; the packet-overlap results (deferred to a sequel).
