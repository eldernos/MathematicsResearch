# Polylogarithmic Completion Bounds for Positive Arithmetic Partitions

**Status: unreleased candidate (version 2.0, 3 December 2026). Not submitted anywhere.** The compiled manuscript is [paper.pdf](paper.pdf) (13 pages, source [paper.tex](paper.tex)). This directory supersedes, but does not alter, the version 1 candidate [candidate-h-positive-partitions-v1](../candidate-h-positive-partitions-v1/).

*Review status.* Every proof here has been reviewed only by AI models. Cross-provider AI review is not independent human peer review, and no human specialist has read this paper.

## The theorem in one paragraph

Put *a*<sub>*n*</sub> = 1/(*n* 2<sup>*n*</sup>), so that the sum of all *a*<sub>*n*</sub> is log 2. A *positive dyadic partition* splits the positive integers into finite groups whose sums of *a*<sub>*n*</sub> are dyadic rationals; its *closing index* *M*<sub>*N*</sub> is the largest index of a group meeting [1, *N*]. There is a positive dyadic partition with

```math
M_N ≤ C · N (log N)^4 (log log N)^20
```

for an absolute constant *C*, and one with *N* (log *N*)<sup>9</sup> (log log *N*)<sup>2</sup> by an argument that uses only the prime number theorem and Chebyshev's bound. Every positive dyadic partition has *M*<sub>*N*</sub> ≥ *N* (log₂ *N* − 2 log₂ log₂ *N* − *O*(1)). Whether *M*<sub>*N*</sub> = *O*(*N* log *N*) is open.

The engine is a **uniform polylogarithmic bank theorem**: for every large prime *p*, every nonzero *B* in 𝔽<sub>*p*</sub> and *H* = ⌈(log *p*)⁴ (log log *p*)²⁰⌉, the subset sums of the twisted reciprocals *B*<sup>*m*</sup>/*m*, *H* ≤ *m* < 2*H*, fill 𝔽<sub>*p*</sub>.

> **Gate on the principal bound.** The (log *N*)⁴(log log *N*)²⁰ bound depends on Breuillard–Varjú, Proposition 24 (Acta Math. 223, 2019), and on Dobrowolski's Mahler-measure bound. **The primary texts were not read for this package**; a primary-source audit (`S0-Audit-Banks-CM-Automata-Sol`, Wave II/III) is pending. Until it is merged, treat the principal bound as conditional on the correct statement of those two inputs. The elementary (log *N*)⁹(log log *N*)² bound does not use them.

## Results at a glance

| Result | Label | Where |
| --- | --- | --- |
| 16*N*² partition | Kernel-verified | Lean `quadratic_dyadic_partition` |
| *N*(log *N*)⁹(log log *N*)² partition | Paper proof; External input (PNT, Chebyshev) | Theorems A, C |
| *N*(log *N*)⁴(log log *N*)²⁰ partition | Paper proof; External input (Breuillard–Varjú, Dobrowolski) | Theorems A, B |
| Lower bound *N*(log₂ *N* − 2 log₂ log₂ *N* − *O*(1)) | Paper proof; External input | Theorem D |
| Several rows, native radix-six rows of log 3 and *L*(1, χ₈), octal and radix-thirty BBP slots, Li₃(2/3), Li₄(3/4) | Paper proof; Finite certificate for witnesses | Theorem E |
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
