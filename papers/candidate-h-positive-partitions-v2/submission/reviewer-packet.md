# Reviewer packet: Candidate H, version 2.0

**NOT SUBMITTED / NOT SENT. Cross-provider AI review is not independent human peer review.**

## Contents to send (if the owner decides to)
* `paper.pdf` (SHA-256 `da31d26423d18d02f258652c2f39dd402a754f498d229e4464a6df5124e3c697`), `LEDGER.md`, `VERIFICATION.md`, `independent_check.py`.
* Pinned source: repository commit `20df915da5b16ba7548c9eaa8d7c7234adaefd30`; research note `notes/phase42/w1-partitions-astra.md` for the full bank proofs.

## What is formally verified (Lean 4 kernel, pinned commit)
The 16 N^2 partition (`quadratic_dyadic_partition` and four helpers), Fermat self-similarity, binary-depth and denominator-conservation lemmas, the three factorial prime-support lemmas, four algebraic helpers for several rows.

## What is a written proof (AI review only)
The scalar and joint bank theorems, the polylogarithmic construction, the lower bound, the several-row and slot theorems, the selective localization.

## What is an external input not yet checked against primary texts
Breuillard–Varjú Proposition 24 and Dobrowolski (principal bound); audit `S0-Audit-Banks-CM-Automata-Sol` pending.

## Questions for a reader
1. Is the single-coordinate specialization of Breuillard–Varjú Proposition 24 stated correctly, and does the Dobrowolski step exclude every non-cyclotomic factor?
2. Is the small-order counting step (primes in [K, 2K) and good indices) correct?
3. Does the elementary two-recurrence argument give the stated (log p)^9 (log log p)^2?
4. Is any of this already in the literature?

## Not claimed
Anything about the digits of log 2; optimality of the exponent of log N; the packet-overlap results (deferred to a sequel).
