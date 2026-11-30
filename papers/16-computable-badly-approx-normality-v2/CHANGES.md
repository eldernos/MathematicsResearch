# Changes in version 2.0 (candidate)

Version 2.0 revises the unreleased candidate draft `papers/16-computable-badly-approx-normality/` (v1.0, 28 November 2026), which was never released: it has no entry in `papers/manifest.toml`, `papers/SHA256SUMS`, `papers/alphaxiv-records.toml` or `docs/registry/papers.toml`. The v1.0 directory is unchanged and remains the record of that draft. The permanent manuscript number is XVI.

The v1.0 draft proved computable polynomial absolute normality at caps $M = 100, 14, 8$ and barriers for its two-block large-sieve architecture. After it was written, the repository proved a cap-two theory (computable cap-two generators, a relative selection theorem, a computable real closed field tower, sharp paired Lagrange constants, joint uniformity and a joint rate), and the Phase 29 audit (`notes/phase29/paper16-end-to-end-audit.md`) found that no manuscript contained it (finding M1). v2.0 supplies that manuscript and keeps v1.0 as Part II.

## Section map

| v1.0 | v2.0 |
| --- | --- |
| §1 Introduction: framing, Montgomery/Queffélec context, Theorems A, B, C | §1 rewritten around the cap-two results (Theorems A–E). The v1.0 framing is kept in revised form; v1.0 Theorems A, B, C become Theorems F, G, H, stated at the start of Part II (§9). |
| §2 Elementary and Weil–Estermann modular-hyperbola bounds | §10, text unchanged |
| §3 Computable Frostman measures, transfer operators, barriers | §11, text unchanged |
| §4 Effective nonlinear polynomial Fourier decay | §12, text unchanged |
| §5 Rational nested-cylinder selection, complexity, all-prime series | §13, text unchanged |
| §6 Priority, prior art, scope | §14, rewritten (new table, calibration list) |
| §7 Open questions | §15, rewritten (v1.0 Question 1, cap two, is answered by Part I) |
| §8 Computational verification | §16, extended |
| §9 Use of AI tools | §17, standard disclosure, specifics updated |
| (none) | Part I, §§2–8: the cap-two theory (new) |

## New material (Part I)

| Section | Content | Sources in the repository |
| --- | --- | --- |
| §2 | The paired measure, Frostman bound, the two external inputs (Baker–Banaji Theorem 1.2; Li Theorem 1.5) quoted with their hypotheses, Zariski density, non-affine conjugates, decay for analytic images | GF-94, GF-101 D1 |
| §3 | Charts over a computable real closed field, coverage lemma, fair selection lemma, proof of Theorem A | GF-94, GF-101 D1, D5 |
| §4 | Computable presentation of real closures; the tower; decidable membership in the previous field | GF-101 D2 |
| §5 | Joint uniformity, monomials | GF-102 |
| §6 | Sharp paired Lagrange constants and the recurrence tests | GF-102 (cap-two fields, D4) |
| §7 | Direction-uniform Fourier decay (Li), linear-form property, maximal sums, rates for tuples | GF-126 |
| §8 | Limitations: tail moduli, Liouville starting field, no uniform chart constants, no all-analytic images | GF-101 D5, D1 final section, GF-101 D7 |

The fair selection lemma in §3 is stated for the fair binary code space only (all that the cap-two construction needs), not for the general finitely branching trees with possibly zero cylinder masses treated in the research note. This is a simplification of the statement, not of the proof strategy.

## Corrections relative to v1.0

* **Existence is not claimed.** v1.0 wrote that existence down to $M=2$ is classical and cited Kaufman, Montgomery and Queffélec–Ramaré together, a sentence the Phase 29 audit (m4) flagged as easily read as "Kaufman reached $M=2$". v2.0 separates the cases (Kaufman via Baker for $M \ge 3$; Queffélec–Ramaré for $M=2$; Hochman–Shmerkin by a different method) and states that existence of cap-two normal numbers is not new.
* **Figueira–Nies (2015)** is added to the bibliography and to the computable-normal-number comparison (Phase 29 audit m2).
* **v1.0 Question 1** (computable cap two) is answered by Part I, with external input. v1.0 Question 2 (the elementary gap $M=13$) is answered in the repository by a longer block length in the same transfer-operator framework; this is recorded in a remark in Part II and in `VERIFICATION.md` but not reproduced, and no theorem of this manuscript depends on it.
* **Baker–Banaji's Theorem 1.2** is quoted with its own definitions of IFS, non-triviality, contraction and analyticity, and checked against the arXiv text (v2). The grouped systems of Lemma 2.6 are verified to satisfy those hypotheses.
* **Li's Theorem 1.5** is quoted with its quantifiers. The reading of "for all $\xi$ large enough" as a threshold independent of the phase and amplitude is stated explicitly (Remark 2.4) and listed among the points for specialist review.

## Not included, and where it lives

* The Phase 27–28 results at caps $M = 13, 11, 7, 4$ (GF-63, GF-61, GF-70): tangent-strip counting for polynomials and rational functions, algebraic-function normality with no external input at $M=11$, countable transcendence degree at those caps and the three-state subshifts. They need different inputs and a separate treatment. Part I supersedes their caps by $M=2$ but not their input profile (they avoid Baker–Banaji and Li). Whether to fold them into this manuscript, publish them separately, or leave them as notes is a decision for the owner.
* GF-101 D6, normality at images of a prescribed c.e. family of analytic functions and the critical-point exclusion. Only the negative observation (Theorem E(iv)) is kept.
* The finite prototype and Phase 28 B5 literature audit of GF-70, superseded by §14 and `LEDGER.md`.

## Status

This is an unreleased candidate. No `submission/` directory, `paper.pdf` or manifest entry is added; those are release steps for the owner. Independent human specialist review is outstanding. Cross-model review is not independent human peer review.
