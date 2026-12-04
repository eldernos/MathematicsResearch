# Candidate M v2 — Exact Finite Orders of Normality in Polynomial-Phase Digit Sequences

**Unreleased candidate. Not in `papers/manifest.toml`; no release tag; not submitted to alphaXiv, arXiv or any journal; no mathematician has been contacted.** Version 2 of [`candidate-m-polynomial-phase-v1`](../candidate-m-polynomial-phase-v1/), which is kept intact and unmodified. Registry `GF-341`, `GF-380`. **Cross-provider AI review is not independent human peer review.**

## What is new in version 2: the headline theorem (GF-380)

Let *P* be a real polynomial of degree *d* ≥ 1 with irrational leading coefficient α, let *b* ≥ 2, and

```math
X_b(P) = \sum_{n \ge 0} b^{-n-1} \lfloor b \{P(n)\} \rfloor .
```

Call it *k*-normal if every word of length *k* has limiting frequency *b*^(−*k*); the *order* is the largest such *k*. **Theorem H.** Let *p* be an odd prime and *s* ≥ 1 with *s* + 1 dividing *p* − 1, and put *d* = *ps*. Every real polynomial of degree *d* with irrational leading coefficient has radix-*p* order exactly

```math
d + \frac{d+1}{s+1} - 1 .
```

For *s* = 1 (degree *p*) this is **(3*p* − 1)/2** in every odd prime radix, so the prime-power lower bound *d* + ⌊*d*/2⌋ of version 1 is attained at *d* = *p*. Examples: (*p*, *s*) = (3, 1) degree 3, order 4 (the ternary cubic of version 1); (5, 1) degree 5, order 7; (7, 1) degree 7, order 10; **(5, 3) degree 15, order 18; (7, 2) degree 14, order 18**.

The proof has two halves. Below the threshold, a relation of length at most *d* + *r* − 1 (with *r* = (*d* + 1)/(*s* + 1)) reduces modulo *p* to (*X*^*p* − 1)^*s* times a short cofactor and has too few nonzero coefficients to be visible to digit boxes. At length *d* + *r* the offsets *T* = {*ip* + *j* : 0 ≤ *i* ≤ *s*, 0 ≤ *j* < *r*} carry a primitive relation whose every entry is prime to *p* (each Lagrange denominator has *p*-adic valuation exactly *s*), and the slice law is not uniform because a nonreal *p*th root of unity is never a root of an Euler–Frobenius polynomial (all its roots are simple and negative). The Euler–Frobenius recursion is derived here from the series and checked against its defining series.

Version 1's results are unchanged: the limit law as a finite union of polytopes, the divisibility criterion at *d* + 1 offsets, the prime-power bound, the binary quadratic exceptional phases, order 4 for every real cubic in base 3, the exact algorithm and cutoff, and the discrepancy enclosure.

**Scope.** Only the coding *n* ↦ ⌊*b* {*P*(*n*)}⌋ with irrational leading coefficient is treated. The family is well studied as bracket words, where existence of word frequencies and non-disjunctivity are prior art in greater generality; priority for the criteria and exact orders is provisional. Theorem H concerns a constructed family and no classical constant; no benchmark status changes. The exact order for degrees *ps* with *s* + 1 ∤ *p* − 1, for degrees that are not multiples of *p*, and for composite radices is open.

## Evidence

Theorem H is a **Paper proof**; no Lean theorem proves it (the moment and valuation lemmas are finite integer statements that could be formalised separately). Its finite components (offsets, valuations, critical relation, support count, Euler–Frobenius series identity with a mutation control, exact Sturm counts, nonvanishing at primitive roots, slice masses) are replayed as **Finite certificates** on the 14 pairs (*p*, *s*) with *p* ≤ 13; many exact assertions do not prove an infinite theorem. See [VERIFICATION.md](VERIFICATION.md) and [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md).

## Files

| # | File | Content |
|---|---|---|
| 1 | [paper.tex](paper.tex) | manuscript source |
| 2 | [paper.pdf](paper.pdf) | compiled on Hail; 17 pages; 559,789 bytes; SHA-256 `06841126cd105b7301467ed02286e9458637097a779ea1a2d6616a514c480446` |
| 3 | [references.bib](references.bib) | bibliography; unread or unverified items are flagged |
| 4 | [independent_check.py](independent_check.py) | exact recomputation (83,886 assertions plus 1,600,000 certified digits; sections 1–9 as in v1, section 10 new; standard library, no floating point) |
| 5 | [VERIFICATION.md](VERIFICATION.md), [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md) | records, priority and readiness |
| 6 | [byline.tex](byline.tex), [metadata.toml](metadata.toml), [submission/abstract.txt](submission/abstract.txt) | author block, metadata, abstract |

## Reproduce

```sh
python3 -I -B papers/candidate-m-polynomial-phase-v2/independent_check.py      # about 10 s
python3 -I -B -O papers/candidate-m-polynomial-phase-v2/independent_check.py   # identical checks
```
