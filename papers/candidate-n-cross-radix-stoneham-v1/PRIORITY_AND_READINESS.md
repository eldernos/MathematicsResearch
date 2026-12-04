# Priority and readiness — Candidate N

**Provisional, 4 December 2026. Cross-provider AI review is not independent human peer review.** No MathSciNet or zbMATH search has been made (a human gate, see the end).

## Components and their priority status

| Component | Status | Notes |
|---|---|---|
| Stoneham numbers *b*-normal | Prior art | Stoneham, Acta Arith. 22 (1973), odd prime *c* with *b* a primitive root mod *c*²; Bailey–Crandall, Exp. Math. 11 (2002), coprime *b*, *c*. Data as listed in Bailey–Borwein's reference list; not re-read. |
| Non-*B*-normality for *c* \| *B* | Prior art | Bailey–Borwein, *Nonnormality of Stoneham constants*, Ramanujan J. 29 (2012) 409–422, Theorem 2 (read for the statements of Theorems 1–3, Corollary 1, Example 1). They state their list of nonnormal radices may be incomplete and record that 3-normality of α_{2,3} is unknown. |
| Cross-radix behaviour when some prime of *c* is absent from *B* (*u* > 1) | Apparently new in the sources consulted | No published discrepancy bound or positive word frequency for a Stoneham number in a radix with *u* > 1 was found in: the Bailey–Borwein paper, a general web search for recent work on Stoneham numbers in other radices, and the project's notes. **This is not a literature review.** |
| Incomplete-cycle estimate for multiplicative orbits mod *u*^*k* | Standard method | Fourier expansion of the interval indicator and character sums over the cyclic subgroup ⟨*B*⟩, as in the theory of power generators (**not checked** against that literature by the writing agent). The explicit constants (*dM*/*Q* + *K_u* √*Q* (1 + log *Q*)², with no extra *d*² factor) are included so the paper is self-contained; no novelty is claimed for the method. |
| Window identification; discrepancy and frequency bounds; families | New content (provisional) | The identification of shift windows on which the Stoneham orbit equals a multiplicative orbit modulo *u*^*k* plus a tail in (0, 1/*Q*], and the bounds that follow. |
| Ternary stitching (Theorem E) | Provisional | The reduction rests on the pure-power case of ST-10 (Schlickewei's *p*-adic Subspace Theorem); the two-pair constant is stated exactly. Positivity of both pair counts is **open**. |
| Cassels (1959), Schmidt (1960) | Context | Normality to one base does not imply normality to a multiplicatively independent base; recalled, not re-read; does not decide the radices treated here. |

## Corrections relative to the Phase 45 note and review R8

* The incomplete-cycle constants were derived afresh (the note's 2*K_u*(2 + log *Q*)² and *d*² are replaced by the sharper form above); the bound holds for any window length and starting shift. This answers R8-m6.
* The two-pair test of Theorem E is exactly *D_N* ≤ 1 − min{1/30, *e*⁰_N, *e*¹_N}; the converse is proved directly.
* The replay script has non-vacuous checks and controls (R8-M1, R8-M2, R7-N4): the Gauss-sum bound is a numerical enclosure check whose equality case is attained to within the fixed-point tolerance, the Theorem A inequality is checked non-trivially at *Q* = 3¹³ with exact factor enclosures, and a unit-orbit control over 1,300,000 complete cycles rejects deletion of the full-cycle term.

## Readiness (honest)

* **Maturity.** Self-contained proofs. One model family wrote the Phase 45 notes and another reviewed them (R8); this manuscript was then rewritten and re-derived by the writing agent. No second-model review of this exposition. No human has read it.
* **Specialist readiness.** Needs a reader in exponential sums over multiplicative subgroups and one in normal numbers and Stoneham constants. The Subspace Theorem input needs an expert check of the *p*-adic statement used.
* **Remaining gaps.** (1) pre-clearing gaps (even *D*⁻ > 0 is open); (2) normality in the radices of Theorem D (λ > θ; normality when λ = θ is a consequence of Theorem C); (3) ternary pair positivity; (4) radices with *u* ≥ *g*² or λ ≥ *g*θ, for example α_{2,3} in radix 10; (5) literature search; (6) only partial Lean coverage (`discrepancy_and_interval_frequencies`, `classical`, `stoneham_23`, `stoneham_35_radix6`, and the `T ≤ P` incomplete-sum bound); the valuation-threshold specialization, all-prefix rate, quantitative window estimate and ternary stitching are Paper proofs.
* **Venue.** After human review, a number-theory or uniform-distribution venue (for instance *Acta Arithmetica*, *Uniform Distribution Theory* or *Experimental Mathematics*, given the Stoneham lineage). The Phase 46 review order for the candidate batch is recorded in [`papers/CANDIDATES.md`](../CANDIDATES.md).

## Human gate

A MathSciNet and zbMATH search (keywords: Stoneham, normal numbers to other bases, incomplete exponential sums, discrepancy of power generators) is outstanding and cannot be performed by the writing agent. The priority statements above are therefore provisional.
