# Verification and reproduction — Candidate N

**Status on 4 December 2026.** Unreleased candidate for independent mathematical review. Written by the Phase 46 agent `W1-P1-StonehamManuscript-Sonnet` (Claude Sonnet 5.5) from the Phase 45 notes `GF-364`, `GF-365` ([`notes/phase45/w1-o1-open-problems-sol.md`](../../notes/phase45/w1-o1-open-problems-sol.md), [`w3-escalation-named-targets-sol.md`](../../notes/phase45/w3-escalation-named-targets-sol.md)) and the review [R8](../../notes/phase45/r8-review-w3-escalation-sonnet.md). [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** No human specialist has reviewed the manuscript. **Many exact computational assertions do not prove an infinite theorem.**

## 1. The PDF

`paper.pdf` was compiled **on Hail** (no WSL) from `paper.tex`, `byline.tex` and `references.bib` in a throwaway `/tmp` directory (deleted afterwards): TinyTeX `pdflatex` + `bibtex` + `pdflatex` ×2, `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`, streamed over SSH as gzip and base64 (no `scp`), then the SHA-256 was recomputed locally.

| Check | Result |
|---|---|
| Pages | **12**, US Letter |
| Size | 471,842 bytes |
| Undefined references / citations | **0 / 0** |
| BibTeX warnings | 0 |
| Overfull / underfull boxes, font and package warnings | **none** in the final log |
| SHA-256 of `paper.pdf` | `5a21411ed6599f290be50e161ee4372ca3ae9d698c32c331c8e0c766955a0a27` |

Earlier builds had a theorem-numbering inconsistency (Theorem D) and an overfull display in the proof of Theorem A; both were repaired in the source and the PDF above is the rebuild. The pages were inspected as rendered images on Hail (`pdftoppm`) during the repairs, including both tables.

## 2. Reproducing the finite certificates

```sh
python3 -I -B papers/candidate-n-cross-radix-stoneham-v1/independent_check.py
python3 -I -B -O papers/candidate-n-cross-radix-stoneham-v1/independent_check.py
```

Standard library only; integers and `Fraction`, with a 60-digit fixed-point integer arithmetic for the Gauss-sum item (tolerance 10⁻²⁴ relative); **zero floats** (the script audits its own source for `float`, true division, `math`, `eval`, `exec`) and no import of any project module. It uses its own `ok` predicate instead of `assert`, so `-O` executes the same checks. Result on the Windows host: about 27 s, exit status 0, **314,635 assertions**, ending `all independent checks passed`, identical under `-O`.

| Item | What is replayed | Theorem step it supports |
|---|---|---|
| 1–2 | kernel ⟨*B*^*t*⟩ = {*x* ≡ 1 mod *d*} and coset count *m* ≤ *d* on 18 moduli with a negative control (a smaller *d* fails); orbit-size lower bound and φ(*Q*)/φ(*Q*/*g*₀) ≤ *g*₀ | Lemmas 2.1–2.3 |
| 3 | Gauss-sum bound \|*G*_χ(*h*)\|² ≤ *Q* gcd(*h*, *Q*) for every character and every frequency on 8 moduli, 60-digit fixed point; **the equality case is attained** | Lemma 2.3 |
| 4 | inequality (A) of Theorem A at *Q* = 3¹³, *B* = 2, window *M* = 900,000, together with a **negative control** (a bound with an additive-only error term is violated), so the check is not vacuous | Theorem A |
| 5 | clearance index, minimality of *a_k*, tail bound and the identity "orbit point = rational orbit + tail in (0, 1/*Q*]" on 37 windows of 7 clocks and 2,962 window points | Lemmas 3.1, 3.2 |
| 6 | boundary-arc perturbation lemma on 1,440 intervals | Lemma 3.3 |
| 7 | the ratios *R*(*N*)/*N* on windows against ρ, σ | Theorem C |
| 8 | exact equivalences ρ > 0 ⇔ *r* < *b*^(*p*(*c*−1)) on 256 cases; certified decimals for the radices 20, 40, 80, 160, 320, 640 (both sides, by exact integer powers); exact reproduction of the Bailey–Borwein list of nonnormal radices of α_{2,3} up to 240 from the hypotheses of their Theorem 2 | Theorem D |
| 9 | ternary stitching through 12,425 positions: 5 Hamming errors, 3 carries, carry criterion and block identities exact | Theorem E (a finite measurement; not evidence for the limit) |

## 3. What is not verified

* Every theorem is a **Paper proof**; no Lean theorem proves them (`DiscoveryIntegration.lean` holds auxiliary kernel-verified interfaces only; this package ran no `lake build`; Phase 46 W1-L1 is formalising `GF-365` separately).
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
