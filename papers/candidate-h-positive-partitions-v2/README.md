# Polylogarithmic Completion Bounds for Positive Arithmetic Partitions

**Status: unreleased candidate (version 2.0, 3 December 2026). Not submitted anywhere.** The compiled manuscript is [paper.pdf](paper.pdf) (17 pages, source [paper.tex](paper.tex)). This directory supersedes, but does not alter, the version 1 candidate [candidate-h-positive-partitions-v1](../candidate-h-positive-partitions-v1/).

*Review status.* Every proof here has been reviewed only by AI models. Cross-provider AI review is not independent human peer review, and no human specialist has read this paper.

## The theorem in one paragraph

Put *a*<sub>*n*</sub> = 1/(*n* 2<sup>*n*</sup>), so that the sum of all *a*<sub>*n*</sub> is log 2. A *positive dyadic partition* splits the positive integers into finite groups whose sums of *a*<sub>*n*</sub> are dyadic rationals; its *closing index* *M*<sub>*N*</sub> is the largest index of a group meeting [1, *N*]. There is a positive dyadic partition with

```math
M_N ≤ C · N (log N)^4 (log log N)^20
```

for an absolute constant *C*, and one with *N* (log *N*)<sup>7</sup> (log log *N*)<sup>2</sup> by an elementary argument that uses no prime number theorem and no other analytic input. Every positive dyadic partition has *M*<sub>*N*</sub> ≥ *N* (log₂ *N* − 2 log₂ log₂ *N* − *O*(1)). Whether *M*<sub>*N*</sub> = *O*(*N* log *N*) is open.

The engine is a **uniform polylogarithmic bank theorem**: for every large prime *p*, every nonzero *B* in 𝔽<sub>*p*</sub> and *H* = ⌈(log *p*)⁴ (log log *p*)²⁰⌉, the subset sums of the twisted reciprocals *B*<sup>*m*</sup>/*m*, *H* ≤ *m* < 2*H*, fill 𝔽<sub>*p*</sub>.

> **Status of the principal bound.** The (log *N*)⁴(log log *N*)²⁰ bound depends on Breuillard–Varjú, Proposition 24 (Acta Math. 223, 2019, pp. 220–221, DOI 10.4310/ACTA.2019.v223.n2.a1), on Dobrowolski's Mahler-measure bound (Acta Arith. 34, 1979, pp. 391–392), on Kronecker's theorem and on the fixed-ratio prime number theorem. The Phase 43 audit [`S0-Audit-Banks-CM-Automata-Sol`](../../notes/phase43/s0-audit-banks-automata-cm-sol.md) (`c8d554b`, cross-checked by `R1-Gemini`) verified both primary statements, so the earlier "conditional on unread sources" caveat is lifted; that verification is by AI models and is not independent human peer review. The elementary (log *N*)⁷(log log *N*)² bound uses none of these inputs.

## Results at a glance

| Result | Label | Where |
| --- | --- | --- |
| 16*N*² partition | Kernel-verified | Lean `quadratic_dyadic_partition` |
| *N*(log *N*)⁷(log log *N*)² partition | Paper proof (no analytic input) | Theorems A, C |
| *N*(log *N*)⁴(log log *N*)²⁰ partition | Paper proof; External input (Breuillard–Varjú, Dobrowolski, Kronecker, PNT; AI-audited) | Theorems A, B |
| Lower bound *N*(log₂ *N* − 2 log₂ log₂ *N* − *O*(1)) | Paper proof; External input | Theorem D |
| Several rows, native radix-six rows of log 3 and *L*(1, χ₈), octal and radix-thirty BBP slots, Li₃(2/3), Li₄(3/4) | **Cited extension, outline only** (Paper proof in the Phase 42 note); Finite certificate for witnesses | Cited extension E |
| No positive partition of ∑ 1/(*n*! *b*<sup>*n*</sup>) in any radix; odd denominator of the unfinished aggregate is partition-independent | Lean-supported paper proof; External input (Størmer, PNT) | Theorem F |

## Where to read

| Item | Link |
| --- | --- |
| Manuscript | [paper.pdf](paper.pdf), [paper.tex](paper.tex), [references.bib](references.bib) |
| Claim ledger, novelty and Lean map | [LEDGER.md](LEDGER.md) |
| Reproduction, source revision, PDF hash | [VERIFICATION.md](VERIFICATION.md) |
| Historical priority and readiness | [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md) |
| Independent exact check (stdlib only, no floats) | [independent_check.py](independent_check.py) |
| alphaXiv preparation (not submitted) | [submission/ALPHAXIV_SETUP.md](submission/ALPHAXIV_SETUP.md) |

## Scope

* These are theorems about arithmetic partitions of a series. They say nothing about the digits of log 2: no normality, nonnormality or digit-frequency statement follows.
* The packet-overlap results of GF-270 (the false conjecture *R*<sub>*G*</sub> ≥ *M*<sub>*G*</sub>, with counterexamples at 91, 171 and 715, and the bounded-overlap synthesis) are deliberately left for a focused sequel and described in one paragraph only.
* Finite computations certify only the instances checked. No benchmark status is changed.

## Reproduce

```
python3 -I -B independent_check.py     # about 4 seconds, ends with ALL CHECKS PASSED
```

Source pin: repository commit `20df915da5b16ba7548c9eaa8d7c7234adaefd30`. Build and hash details are in [VERIFICATION.md](VERIFICATION.md).
