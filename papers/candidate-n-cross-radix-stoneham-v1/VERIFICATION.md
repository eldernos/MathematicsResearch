# Verification and reproduction — Candidate N

**Status on 4 December 2026.** Unreleased candidate for independent mathematical review. Written by the Phase 46 agent `W1-P1-StonehamManuscript-Sonnet` (Claude Sonnet 5.5) from the Phase 45 notes `GF-364`, `GF-365` ([`notes/phase45/w1-o1-open-problems-sol.md`](../../notes/phase45/w1-o1-open-problems-sol.md), [`w3-escalation-named-targets-sol.md`](../../notes/phase45/w3-escalation-named-targets-sol.md)) and the review [R8](../../notes/phase45/r8-review-w3-escalation-sonnet.md). [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** No human specialist has reviewed the manuscript. **Many exact computational assertions do not prove an infinite theorem.**

## 1. The PDF

`paper.pdf` was compiled **on Hail** (no WSL) from `paper.tex`, `byline.tex` and `references.bib` in a throwaway `/tmp` directory (deleted afterwards): TinyTeX `pdflatex` + `bibtex` + `pdflatex` ×2, `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`, streamed over SSH as gzip and base64 (no `scp`), then the SHA-256 was recomputed locally.

| Check | Result |
|---|---|
| Pages | **13**, US Letter |
| Size | 484,716 bytes |
| Undefined references / citations | **0 / 0** |
| BibTeX warnings | 0 |
| Overfull / underfull boxes, font and package warnings | **none** in the final log |
| SHA-256 of `paper.pdf` | `f08dba572e750ecce496af0a025756c2b15c70e7ab4e05563ffd59c43c007999` |

This PDF is the rebuild after the R7 repair (see §5). The earlier 12-page build (471,842 bytes, SHA-256 `5a21411ed6599f29…`) is superseded. The pages were inspected as rendered images on Hail (`pdftoppm`) during the repairs, including both tables.

## 2. Reproducing the finite certificates

```sh
python3 -I -B papers/candidate-n-cross-radix-stoneham-v1/independent_check.py
python3 -I -B -O papers/candidate-n-cross-radix-stoneham-v1/independent_check.py
```

Standard library only; integers and `Fraction`, with a 60-digit fixed-point integer arithmetic for the Gauss-sum item (tolerance 10⁻²⁴ relative); **zero floats** (the script audits its own source for `float`, true division, `math`, `eval`, `exec`) and no import of any project module. It uses its own `ok` predicate instead of `assert`, so `-O` executes the same checks. Result on the Windows host: about 27 s, exit status 0, **314,643 assertions**, ending `all independent checks passed`, identical under `-O`.

| Item | What is replayed | Theorem step it supports |
|---|---|---|
| 1–2 | kernel ⟨*B*^*t*⟩ = {*x* ≡ 1 mod *d*} and coset count *m* ≤ *d* on 18 moduli with a negative control (a smaller *d* fails); orbit-size lower bound and φ(*Q*)/φ(*Q*/*g*₀) ≤ *g*₀ | Lemmas 2.1–2.3 |
| 3 | **numerical enclosure check** (60-digit fixed point, relative tolerance 10⁻²⁴; not an exact algebraic identity) of the Gauss-sum bound \|*G*_χ(*h*)\|² ≤ *Q* gcd(*h*, *Q*) for every character and every frequency on 8 moduli; the equality case is attained to within the tolerance (the ratio rounds to 1000 per mille, which does not certify exact equality) | Lemma 2.3 |
| 4 | inequality (A) of Theorem A at *Q* = 3¹³, *B* = 2, window *M* = 900,000: exact enclosure of each factor of the right side (*K*₃ ≤ 5/2 from 3³ ≥ 5², √*Q* ≤ `sq`, 1 + log *Q* ≤ *L* from an exact Taylor lower bound for exp(*L* − 1) ≥ *Q*), 80 sampled interval counts, and a **unit-orbit control** (exact error *M*/*Q* for the interval [0, 1/*Q*) over 1,300,000 complete periods, which exceeds the √*Q* term alone, so deleting the full-cycle term *dM*/*Q* is rejected without enumerating points). The old constant-orbit control (*B* = 1) lies outside Theorem A and only shows that the sampled test is not vacuous at this scale; it is not an additive-term control | Theorem A |
| 5 | clearance index, minimality of *a_k*, tail bound and the identity "orbit point = rational orbit + tail in (0, 1/*Q*]" on 37 windows of 7 clocks and 2,962 window points | Lemmas 3.1, 3.2 |
| 6 | boundary-arc perturbation lemma on 1,440 intervals | Lemma 3.3 |
| 7 | the ratios *R*(*N*)/*N* on windows against ρ, σ | Theorem C |
| 8 | exact equivalences ρ > 0 ⇔ *r* < *b*^(*p*(*c*−1)) on 256 cases; certified decimals for the radices 20, 40, 80, 160, 320, 640 (both sides, by exact integer powers); the two non-trivial η decimals 0.267 and 0.419 as lower bounds (exact values in (0.267, 0.268) and (0.419, 0.420), by integer powers); exact reproduction of the Bailey–Borwein list of nonnormal radices of α_{2,3} up to 240 from the hypotheses of their Theorem 2 | Theorem D |
| 9 | ternary stitching through 12,425 positions: 5 Hamming errors, 3 carries, carry criterion and block identities exact | Theorem E (a finite measurement; not evidence for the limit) |

## 3. What is not verified

* Every theorem is a **Paper proof** except where Lean covers it: `NormalityChecker/CrossRadixStoneham.lean` kernel-verifies `discrepancy_and_interval_frequencies`, `classical`, `stoneham_23`, `stoneham_35_radix6` and the `T ≤ P` incomplete exponential-sum bound `incomplete_exponential_sum_bound` (replayed by review R5; this package ran no `lake build`). The full valuation-threshold specialization, the all-prefix rate, the quantitative window estimate and the ternary stitching remain Paper proofs.
* The pre-clearing gaps, normality in any radix and the ternary pair positivity are **open**, not verified.
* The Subspace Theorem input (Hypothesis S, `ST-10`) is an **External input** whose threshold is ineffective.
* The literature (Stoneham 1973, Bailey–Crandall 2002, Cassels, Schmidt, Bilu) is cited as recorded in secondary sources except Bailey–Borwein, whose statements were read; no MathSciNet or zbMATH search.
* No second-model review of this exposition after the rewrite; no human specialist read.

## 4. Responses to review R8

| R8 point | Response in this package |
|---|---|
| R8-M1, R8-M2 (replay checks could pass vacuously) | non-vacuous at scale (*Q* = 3¹³), a negative control, and the Gauss-sum equality case attained; no `or True` or placeholder predicate remains |
| R8-m6 (constants of the incomplete-cycle bound) | derived afresh: *dM*/*Q* + *K_u* √*Q* (1 + log *Q*)² with no *d*² factor, valid at every starting shift and every window length |
| two-pair constant | the exact form *D_N* ≤ 1 − min{1/30, *e*⁰_N, *e*¹_N} is proved, with a direct converse |

## 5. Responses to review R7 (repair pass)

| R7 finding | Response |
|---|---|
| N1 (scope of normality and gaps) | λ = θ case (ρ = σ = 1, normality) stated; gaps stated only for λ > θ; the normality question restricted to the observation radices of Theorem D; ternary α_{2,3} removed from its hypotheses; the "tail above 1/Q throughout the gap" claim removed; the missing aggregate estimate distinguished from the exact pre-clearing models and the joint law on simultaneous cleared windows of the companion note |
| N2 (formal coverage) | blanket denial replaced by declaration-level citations (`discrepancy_and_interval_frequencies`, `classical`, `stoneham_23`, `stoneham_35_radix6`, `incomplete_exponential_sum_bound` for `T ≤ P`) with the remaining statements labelled Paper proof |
| N3 (B and E proof text) | `M/[u^(k/2)(1+k)^2] → ∞` required for relative error → 0; Theorem E's ε chosen with `1 − D_N < ε < m`; Hamming block count and first `r_1` digits clarified |
| N4 (verifier) | both surviving mutants (deleting `dM/Q`, forcing `L = 1`) are now killed under `python -O` by the unit-orbit control and the exact factor enclosure; §3 relabelled as a numerical enclosure check; the redundant self-comparisons simplified; old `B = 1` control described correctly |
| N5 (wording and publication copy) | progression printed `(c_i+dj)/Q`; coprimality explanation added; η decimals labelled lower bounds; phase numbers, model names and review IDs removed from `paper.tex` and `references.bib`; Bailey–Borwein paraphrase qualified with `p,q,r ≥ 1`, `b ∤ r`, `c ∤ r` |
