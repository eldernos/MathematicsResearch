# Candidate N — Positive Word Frequencies and Discrepancy Bounds for Stoneham Numbers in Cross-Radix Expansions

**Unreleased candidate. Not in `papers/manifest.toml`; no release tag; not submitted to alphaXiv, arXiv or any journal; no mathematician has been contacted.** Registry `GF-364`, `GF-365`. **Cross-provider AI review is not independent human peer review.**

## The headline theorem

For coprime integers *b*, *c* ≥ 2 let α = α_{b,c} = Σ_{k≥1} *c*^(−*k*) *b*^(−*c*^*k*) be the Stoneham number. It is *b*-normal. Bailey and Borwein (Ramanujan J. 29, 2012, Theorem 2) proved that, for integers *p*, *q*, *r* ≥ 1 with *b* ∤ *r* and *c* ∤ *r*, it is **not** *B*-normal for *B* = *b*^*p* *c*^*q* *r* whenever *c*^(*q*/*p*) *r*^(1/*p*) < *b*^(*c*−1); in every such radix *c* divides *B*. This package treats the opposite regime: radices *B* in which some prime divisor of *c* is **absent**. For a prime *r* ∤ *bc* and *p* ≥ 1 with *r* < *b*^(*p*(*c*−1)) and *B* = *b*^*p* *r*:

```math
D^{+}(\alpha;B) \le \frac{c}{c-1}\log_B r < 1,
\qquad
f_w^{-}(\alpha;B) \ge \Bigl(1-\frac{c}{c-1}\log_B r\Bigr)B^{-|w|}\ \text{ for every word } w.
```

Here *D*⁺ is the limsup of the extreme discrepancy of the first *N* points {*B*ⁿα} and *f*_w⁻ is the lower limiting frequency of the word *w* in the radix-*B* digits. Examples: α_{2,3} in *B* = 5·2^*p* (*p* ≥ 2), *D*⁺ ≤ (3/2) log_B 5 < 1 (0.806 at *B* = 20, 0.655 at 40, 0.551 at 80); α_{3,5} in *B* = 6, *D*⁺ ≤ (5/4) log₆ 2 < 1/2.

The proof rests on a self-contained **incomplete-cycle exponential-sum estimate** (Theorem A): for *Q* = *u*^*k* and every window of *M* consecutive terms of a multiplicative orbit, the interval count has error at most *dM*/*Q* + *K_u* √*Q* (1 + log *Q*)², with explicit constants.

**Scope.** This is a quantitative statement along windows of shifts. Write λ for the clearing slope and θ = *s* log_*B* *b* for the visibility slope of the manuscript (λ ≥ θ always). When λ = θ the same theorem gives ρ = σ = 1 and hence *B*-normality (for example (*b*, *c*, *g*, *s*, *B*) = (2, 3, 3, 1, 2), the known 2-normality of α_{2,3}). In every radix listed above λ > θ: the windows then have lower density ρ < 1, the shifts before the prefix denominators are cleared of radix-supported primes (the "pre-clearing gaps") have upper density 1 − ρ > 0, and the theorems do **not** prove *B*-normality or simple *B*-normality in those radices. What is missing is an aggregate distribution estimate on the gaps; exact finite pre-clearing residue and digit models for α_{2,3} in radices 20 and 40 and α_{3,5} in radix 6, and the joint law on simultaneous cleared windows, are in the companion note named under *Provenance* and are not part of the manuscript. The 3-normality of α_{2,3} is outside all of these regimes and stays open. A ternary stitching theorem (Theorem E) reduces strict ternary discrepancy to two counts of digit pairs; it rests on the Subspace Theorem (Bilu's survey, Theorem 2.3′, form of Schlickewei) as an external input and the two counts remain open.

## Relation to Bailey–Borwein

Their Theorem 2 needs *c* | *B* (all primes of *c* divide *B*, so *u* = 1): the shifted prefix is an integer and the orbit is a short tail near 0, giving long zero-runs and non-normality. Here some prime of *c* is absent from *B* (*u* > 1): the shifted prefix is a unit residue over *u*^*k* and the orbit is a multiplicative orbit, giving equidistributed windows. None of the radices above satisfies *c* | *B*. The radix *B* = 6 with *c* = 4 has *c* ∤ *B* but *u* = 1 and is **not** covered here.

## Evidence

Theorems A–E are **Paper proofs** (Theorem E with the **External input** of the Subspace Theorem; registry `ST-10`). Their finite components are replayed as **Finite certificates** by an independent standard-library script with 314,643 exact assertions (the Gauss-sum item is a numerical fixed-point enclosure check, not an exact identity); many exact assertions do not prove an infinite theorem.

**Partial formal coverage** (`NormalityChecker/CrossRadixStoneham.lean`, **Kernel-verified** for exactly these declarations): `discrepancy_and_interval_frequencies` (qualitative limsup discrepancy and interval-frequency bounds under eventual clearance), `classical`, `stoneham_23` (radices 5·2^*p*, *p* ≥ 2) and `stoneham_35_radix6` (classical strict bounds and positive lower greedy word frequencies, including *D*⁺ < 1/2 in radix 6), and `incomplete_exponential_sum_bound` (incomplete exponential-sum bound for window length *T* ≤ *P* only). The full valuation-threshold specialization, the all-prefix rate with exponent η, the quantitative interval-window estimate (B) and the ternary stitching remain **Paper proofs**. See [VERIFICATION.md](VERIFICATION.md) and [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md).

## Provenance (operational)

Registry `GF-364`, `GF-365`; Phase 45 notes `notes/phase45/w1-o1-open-problems-sol.md` and `w3-escalation-named-targets-sol.md`; companion note `notes/phase46/w1-bc-stoneham-transfer-sol.md` (exact pre-clearing laws §4, cleared-window laws); review R7 `notes/phase46/r7-review-p1-manuscripts-sol.md` and the repair record `notes/phase46/w1-p1-manuscripts-sonnet.md`. These are internal, AI-written and not independent human peer review; the manuscript cites them only as unpublished notes.

## Files

| # | File | Content |
|---|---|---|
| 1 | [paper.tex](paper.tex) | manuscript source |
| 2 | [paper.pdf](paper.pdf) | compiled on Hail; 13 pages; 484,716 bytes; SHA-256 `f08dba572e750ecce496af0a025756c2b15c70e7ab4e05563ffd59c43c007999` |
| 3 | [references.bib](references.bib) | bibliography; unread items flagged |
| 4 | [independent_check.py](independent_check.py) | exact recomputation (314,643 assertions, no floating point, standard library; Gauss-sum item numerical) |
| 5 | [VERIFICATION.md](VERIFICATION.md), [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md) | records, priority and readiness |
| 6 | [byline.tex](byline.tex), [metadata.toml](metadata.toml), [submission/abstract.txt](submission/abstract.txt), [submission/alphaxiv-setup.md](submission/alphaxiv-setup.md) | author block, metadata, abstract, copy-ready alphaXiv text (not submitted) |

## Reproduce

```sh
python3 -I -B papers/candidate-n-cross-radix-stoneham-v1/independent_check.py      # about 30 s
python3 -I -B -O papers/candidate-n-cross-radix-stoneham-v1/independent_check.py   # identical checks
```
