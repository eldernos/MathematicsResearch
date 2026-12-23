# Phase 86 E · Endpoint interface and chronology

[Current proof](README.md) · [Further harmonic argument](Harmonic.md) ·
[E review](../../../reviews/phase86/E-review.md) ·
[D proof review](../../../reviews/phase86/D-review.md) ·
[D selector review](../../../reviews/phase86/D-selector.md)

1. The original interface was frozen at dispatch base
   `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`, referring to provisional
   D interface `93991bc1f8f3a5b1a1dee5ca1908abdb62748fa6` on a separate
   branch. The E builder `754099af` and integration `5376f4dd` treated
   D86-Int as a hypothesis.
2. Both D reviews examined `c3223011`. The repaired
   [D theorem](../Mixed/README.md) and [EqualRate86](../Mixed/Selector.md)
   at `e18137d96adcf67073b5b7d64738c7bdf820b76a` have Mixed tree
   `a28a24cf5d0e37218fdabdae48f1b2e7f7a6a073`. Only interface and
   theorem text changed there from the review pin. The selector is identical.
3. E review examined the prior endpoint tree
   `03ded3bfb8d5ca656bd371f62cc074bf7a28ac91` at `02472f79`.
   Repair base `4e36506bb18782fcc718e02d8ee2b4db455e0a22`
   contains that review and both trees above. The new five-coordinate
   result and sharp visibility bounds incorporate its deductions.
   The different-sets strengthening and separate harmonic proof postdate
   that review. Cross-model review is not independent human peer review.

## Fixed objects

- λ is the LS-47 §1 cube-root label of each positive odd *m* (label 0 at
  *m* = 1, independent uniform block permutations of 0,…,*w*−1, tail slots in
  order). EqualRate86 uses the same slots, initialization and ordered remainder with
  deterministic block choices. One label owns both terms *m*, *m*+1 at every order.
- For a set *S* of labels, *S*′ is the set of integers *n* ≥ 1 with
  *n* ∈ {*m*, *m*+1} for an odd *m* with λ(*m*) ∈ *S*, and
  *X*ₛ(*S*) = ∑ over *n* ∈ *S*′ of 2⁻ⁿ*n*⁻ˢ for *s* = 1, 2, 3. Write
  *L*(*S*), *D*(*S*), *T*(*S*) for these and *L*, *D*, *T* for the totals.
- γ = (ln 2, π², ζ(3)). Paper identities (§2): *L* = ln 2,
  π² = 12*D* + 6*L*², ζ(3) = (8/7)(*T* + *LD* + *L*³/3).
- Three constructions, each with value γ at *S* = all labels:
  - **(T) triangular polynomial**: *Y*ᵗ(*S*) = Φ(*L*(*S*), *D*(*S*), *T*(*S*)) with
    Φ(ℓ, *d*, *t*) = (ℓ, 12*d* + 6ℓ², (8/7)(*t* + ℓ*d* + ℓ³/3)). Not additive.
  - **(A) additive, real weights**: *Y*ᵃ(*S*) = (*L*(*S*), 12*D*(*S*) + 6*L*·*L*(*S*),
    (8/7)(*T*(*S*) + *L*·*D*(*S*) + (*L*²/3)·*L*(*S*))). Countably additive;
    the last two single-index weights lie in ℚ(ln 2)∖ℚ.
  - **(R) additive, rational weights**: *Y*ʳ(*S*) = ∑ over *n* ∈ *S*′ of
    2⁻ⁿ(1/*n*, 12*H*ₙ/*n*, (8/7)*H*ₙ²/*n*), using the proved series
    π² = 12∑*H*ₙ/(*n*2ⁿ) and ζ(3) = (8/7)∑*H*ₙ²/(*n*2ⁿ). A genuine term
    selection from these two rational series, **not** from ∑1/*n*³.

## Scope of the original hypotheses

**D86-Int is now a paper deduction.** Put *F* = ℚ(*L*,*D*,*T*). For any
finite family of label sets let *c*ᵢ be its membership column at label *i*
and *V* the real span of *c*ᵢ−*c*₀. The identity domain is the product
of *X*ₛ*c*₀ + *V* over the three orders. [E §1](README.md#1-definitions-and-quantifiers)
checks every input of D. Every polynomial over *F* nonconstant there has
vanishing exponential averages along powers of every integer base ≥ 2.
This holds simultaneously for all families on one probability-one event
and separately on EqualRate86. Rational images require a denominator
nonzero **on restriction** at each division. There is no claimed identity
of streams with any earlier selector.

**D86-H remains outside D.** The original stronger hypothesis asks the
same polynomial cancellation for the harmonic inputs with totals
(*L*, π²/12, 7ζ(3)/8) in the product before diagonal scaling. Only linear
harmonic rows are required. The [separate paper proof](Harmonic.md)
treats these on the random law and on Harmonic86. For EqualRate86 the
new centered prefix estimate is missing. No deterministic coverage comes
from the random conclusion alone.

## Evidence at a glance

| Result | Scope | Evidence |
| --- | --- | --- |
| E0 and E1.0 | Identities, allocations, costs and defects | Paper proof with cited external inputs, finite controls |
| E1-TA | Five coordinates jointly, even with different proper nonempty sets | Paper proof from D on both histories |
| E1-R | Two more coordinates jointly | [Rechecked paper proof](../../../reviews/phase86/E-harmonic-recheck.md) for random and Harmonic86, conditional for EqualRate86 |
| E2-A/T and E2-T′ | Exact exceptional rows and sharp 2, 6, 14 counts for triangular exposure | Paper proof |
| E2-M | Endpoint pushforward times independent Haar in integer coordinates | Paper proof for T/A and subject to the linear premise for R |
| B1–B4 | Prefix with carries, comparison, transfer obstruction and uniform-onset implication | Paper proof with cited external exponent bounds and per-set qualifications in §6 |
| Unchanged ln 2, π² and ζ(3) | No new digit statistic | Open |

For even one unchanged coordinate the next target is an eventual upper
bound strictly below one on the modulus of one fixed nonzero-frequency
Weyl average. A mixed frequency would address only its combination.
The constant row has no label gap. No benchmark status changes.
