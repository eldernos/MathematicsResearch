# Verification and reproduction — Candidate M v2

**Status on 4 December 2026.** Unreleased candidate for independent mathematical review; version 2 of Candidate M (version 1 is untouched). Notes and Lean module pinned to `e8edd3af5343aea4d64a42fa4b1488ecc7d960f3`. Version 1 was written by the Phase 45 agent `W1-P-Manuscripts-Priority-Sonnet` (Claude Sonnet 5.5) and revised after review [R6](../../notes/phase45/r6-review-p-manuscripts-sol.md); version 2 was written by the Phase 46 agent `W1-P1-StonehamManuscript-Sonnet` (Claude Sonnet 5.5) from the Phase 45 note [`w3-escalation-named-targets-sol.md`](../../notes/phase45/w3-escalation-named-targets-sol.md) (Theorem 8, `GF-380`) and the review [R8](../../notes/phase45/r8-review-w3-escalation-sonnet.md). [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** No human specialist has reviewed the manuscript. **Many exact computational assertions do not prove an infinite theorem.**

## 1. The PDF

`paper.pdf` was compiled **on Hail** (no WSL) from `paper.tex`, `byline.tex` and `references.bib` in a throwaway `/tmp` directory (deleted afterwards): TinyTeX `pdflatex` + `bibtex` + `pdflatex` ×2, `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`, streamed over SSH as gzip and base64 (no `scp`), SHA-256 recomputed locally.

| Check | Result |
|---|---|
| Pages | **17**, US Letter |
| Size | 558,425 bytes |
| Undefined references / citations | **0 / 0** |
| BibTeX warnings | 0 |
| Overfull / underfull boxes, font and package warnings | **none** in the final log (an earlier build had one overfull box from an unbreakable `\texttt` directory name; it was reworded) |
| SHA-256 of `paper.pdf` | `458e248470c1cd31ab08724b00174a3d334d60acdfcdcfd8c1a3773dbf1930b5` |

This PDF (17 pages) is the rebuild after the R7 repair (see §5); the earlier build (559,789 bytes, SHA-256 `06841126cd105b73…`) is superseded. The pages containing Theorem H and Section 4.4 were inspected as rendered images (`pdftoppm` on Hail) in the earlier build.

## 2. What is kernel-verified, and what is not

Unchanged from version 1: `NormalityChecker/ArithmeticBalance.lean` has `polynomial_phase_relation` (the moment identity; Vandermonde rank and Weyl equidistribution are separate written arguments), `relation_geometric_factor` and `relation_fourier_divisibility` (R7 of Phase 44: true, nonvacuous, standard-axiom clean). **Not formalised:** Theorem H (the moment, valuation and support-count lemmas of Section 4.4 are finite integer statements that could be formalised separately from Weyl equidistribution and the slice argument; the Phase 45 note records a formalisation target), Weyl equidistribution, the slice formula, the Euler–Frobenius argument, the polytope algorithm, Theorem G, the cutoff, the discrepancy. This package ran no `lake build`.

## 3. Reproducing the finite certificates

```sh
python3 -I -B papers/candidate-m-polynomial-phase-v2/independent_check.py
python3 -I -B -O papers/candidate-m-polynomial-phase-v2/independent_check.py
```

Standard library only; integers and `Fraction`; the script audits its own source (no float, no true division, no `math`, `eval`, `exec`), imports no project module and uses its own `ok` predicate rather than `assert`, so `-O` runs the same checks. Result on the Windows host: about 8–10 s, exit status 0, **83,886 assertions** (the version-1 sections 1–9 contribute 36,820 of them), ending `all independent checks passed`, identical under `-O`. Sections 1–9 are those of version 1 (see [`../candidate-m-polynomial-phase-v1/VERIFICATION.md`](../candidate-m-polynomial-phase-v1/VERIFICATION.md)). **Section 10 is new:**

| Item | What is replayed | Theorem H step it supports |
|---|---|---|
| 10a | for all odd primes *p* < 60 (71 pairs): *r* = (*d* + 1)/(*s* + 1) is an integer iff *s* + 1 \| *p* − 1; *r* = *p* − (*p* − 1)/(*s* + 1); 1 ≤ *r* ≤ *p*, *s* < *p*; order *d* + *r* − 1; (3*p* − 1)/2 at *s* = 1 and equality with *d* + ⌊*d*/2⌋; the listed instances (3,1)→4, (5,3)→18, (7,2)→18, (13,11)→154; four pairs outside the family | the integrality and the formula |
| 10b | 14 families with *p* ≤ 13: offsets *T*; every denominator valuation is exactly *s* (same-class differences valuation 1 and *s* in number, all others units); the primitive relation has every entry prime to *p*; the check that differences with a nonzero residue modulo *p* have valuation zero is a **helper consistency check** (the set was selected by that residue), and the independent content is the total valuation exactly *s*; *H_T* = (*X* − 1)^*d* *G* by exact synthetic division with deg *G* = *r* − 1 and (*X* − 1)^(*d*+1) not dividing; control: the consecutive window has a binomial entry divisible by *p* | Lemma 4.6; Remark 4.7 |
| 10c | 19,597 cofactors *G* (exhaustive in a coefficient box where the work is small; 300 pseudorandom cofactors with coefficients in [−30, 30] plus all monomials otherwise): the number of nonzero residues of (*X* − 1)^*d* *G* equals (*s* + 1) times that of *G*, and some nonzero entry is divisible by *p* | Lemmas 4.3–4.5 (a finite measurement of an infinite family; the proof is the written argument) |
| 10d | Euler–Frobenius recursion against the **defining series** (1 − *z*)^(*j*+1) Σ (*k* + *v*)^*j* *z*^*k*, coefficient by coefficient (including the vanishing coefficients beyond degree *j*), *j* ≤ 25 and six rational *v*: 3,042 coefficients; end coefficients *v*^*j* and (1 − *v*)^*j*; **mutation control**: a sign-flipped derivative term is detected at every *j* from 2 to 11 | the recursion of Theorem B's proof (R8 mutant M12 survived the Phase 45 script because the recursion was never compared with the defining series) |
| 10e | exact **Sturm** counts: *E_j*(·, *v*) has *j* distinct negative roots for *j* ≤ 16 and five rational *v*, and for *j* = *p* with *p* ∈ {3, 5, 7}; controls: (*z* + 1)²(*z* + 2), (*z* + 1)³, *z*² − 1 | all roots simple and negative |
| 10f | *E_d*(ζ_*p*, *v*) ≠ 0 for every family with *p* ≤ 13 (folded coefficients not all equal), *v* ∈ {1/3, 2/7, 99/100} (one *v* when *d* > 40); control: *E_j*(−1, 1/2) = 0 for odd *j* (the radix-2 comparison vanishes for odd degrees at phase 1/2) | the nonreal root of unity is not a root |
| 10g | slice masses of Proposition 3.1 on *T* for (*p*, *s*) = (3, 1) and (5, 1) at several slice parameters: the *p* residue-class masses sum to 1 over the classes, depend only on the residue of *c*·*w* (checked on a second digit vector), and are not all equal | the failure at length *d* + *r* is real in the two smallest cases |

**Not independently reproduced here:** the Weyl/Fejér passage from characters to digit boxes (a written proof), any statement for *p* > 13 (the arithmetic of 10a covers primes below 60; the relation, Sturm and nonvanishing replays stop at 13), the slice masses for (7, 1) and larger (the exact density sum is too slow at this size), and an infinite family of cofactors. Fixed-point simulation of the digit laws for *p* = 3 and 5 was done by the Phase 45 reviewer R8, not here.

## 4. Not verified

No second-model review of this exposition after the version-2 rewrite; no human specialist read; the bracket-word and discrepancy literature was not read in detail by the writing agent (see [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md)); no MathSciNet/zbMATH search; no Lean build in this package.

## 5. Responses to review R7 (repair pass)

| R7 finding | Response |
|---|---|
| M1 (scope of the exact algorithm) | Theorem E now says word frequencies are globally piecewise polynomial in δ with rational walls; the algorithm takes the minimal polynomial (or an equivalent exact algebraic representation) with a rational isolating interval and computes the chamber polynomial; the cutoff proof adds that a missing word at `L_0` excludes every longer word with that prefix |
| M2 (exact-order wording, checker notes) | binary-quadratic attainment qualified by Theorem G; congruence put on the signed difference `t − v`; "one short" replaced by "short by `s + 1`"; open cases restricted to orders undetermined by the stated criteria or the chamber classification; the checker's odd-degree radix-2 control and the valuation-zero helper line (10b) are labelled honestly |
| M3 (references, publication copy) | phase numbers, review IDs, repository paths, the commit pin and writing-agent notes removed from `paper.tex` and `references.bib`; 2018 Monatshefte citation completed (vol. 187, pp. 343–356); `polynomial_phase_relation` described as the moment identity, Vandermonde rank and Weyl equidistribution as separate written arguments |
