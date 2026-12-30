# A0 blind review of signed quartic steering in GF-719

**2026-12-30 · Public base `65a3bf843b7c07d71e77f7608e8ef91a53c0d4b8`**

**Verdict.** All five steering premises can be discharged for the purpose of proving existence of a base. For each natural horizon *N* ≥ 5, both constructions for √34 and the construction for √3 give an integer base *b* ≥ 2 with extreme interval discrepancy strictly above 3/4 + 1/(8*N*). The two general deductions require irrational *x* and the corresponding compatible data below. The choice of *q* can depend on the data and *N*. There is no assertion about an arbitrary prescribed *q*.

## Scope and evidence

I checked the public source at the stated base and its Phase 99 receipt. The only change from verified lock `09aa744a0222be9d4171aa56b0ba14e2a1174f65` to that base is the addition of `reviews/phase99/Verification.md`. Lines 33–41 record module checking and the selected owner replay. The latter matched 37 proposition types and replayed 122 project modules. This is a source review using that receipt, with no new Lean run. Cross-model review and kernel checking are not independent human peer review.

- **Kernel-verified inputs.** In `notes/phase99/OwnerReplay/OwnerReplay.lean`, lines 19–39 compare types by reflexivity and audit axioms. H-18 (203–205) checks the general positive fractional-part theorem. Lines 207–214 define `strict`, `near` and `steer`. H-24, H-25 and H-29 (234–238, 252–253) all retain the steering hypothesis. H-23 and H-28 give the weaker unsteered result for *N* ≥ 2. H-19 concerns the mixed-trace coefficient.
- **Lean-supported paper proof.** The five types below are deductions from those public inputs. They are not five new declarations certified by the receipt. This distinction agrees with `docs/registry/GF.toml` lines 13435–13468 and `notes/phase99/OppositeNorms/README.md` lines 17–25 and §6. No finite orbit measurement is used.

## Exact signed inputs

In `NormalityChecker/Phase99WeylSteering.lean` lines 118–120 and 167–169, `Phase99Weyl.exists_small_fract_fourth` specializes `exists_small_fract_pow` to degree 4. For irrational β and positive *w* the conclusion is

```lean
∃ q : ℕ, 1 ≤ q ∧ 0 < Int.fract (β * (q : ℝ) ^ 4) ∧
  Int.fract (β * (q : ℝ) ^ 4) < w
```

Take `w = 1 / (32 * (N : ℝ))`, positive since *N* ≥ 5. The following locators refer to `NormalityChecker/Phase99OppositeNorms.lean` in namespace `NormalityChecker.Phase99OppositeNorms`. Each row uses the indicated signed β, with natural factors cast to ℝ.

| Consumer | β | Lines |
| --- | --- | --- |
| `OppositeNormData.conditional_steered_discrepancy` | −12 *d*⁴ *A*⁴ *x* | 1334, 1433–1436 |
| `NormNegTwoData.conditional_steered_discrepancy` | +12 *d*⁴ *A*⁴ *x* | 1816, 1946–1949 |
| `sqrt34_conditional_steered_five` | −7500 √34 | 2083–2091, 2110–2119 |
| `sqrt34_conditional_steered_three` | −972 √34 | 2094–2102, 2122–2131 |
| `sqrt3_conditional_steered` | +12 √3 | 2154–2173, 2181–2190 |

Here *d* = `W.d` and *A* = `D.A`. The signed multiplier is the real cast of the nonzero integer ±12 *d*⁴ *A*⁴ by `W.one_le_d` and `D.one_le_A`. Thus `Irrational.intCast_mul` applies to `Irrational x` for either sign (compare the cast in `Phase99WeylSteering.lean` lines 185–191). The returned lower bound on *q* and both strict inequalities match each consumer exactly. No quantitative recurrence estimate is needed.

Both concrete unit records have *A* = 1 (2063–2080, 2134–2151). For √34 the respective first coordinates 3 + √34 and 5 + √34 give norms −25 and −9. Hence −12 · 5⁴ = −7500 and −12 · 3⁴ = −972. For √3 the pair comes from *t* = 1 + √3 and *h* = 2 + √3 with *d* = 1. The positive sign is essential. Mathlib's `irrational_sqrt_natCast_iff` applies since 5² < 34 < 6² and 1² < 3 < 2², after normalizing the casts (compare `NormalityChecker/Phase99MixedTraces.lean` lines 764–769). Neither example needs an irrationality assumption from the caller.

## Exact conclusion types

The following Lean propositions use `open NormalityChecker NormalityChecker.Phase98Quadratic NormalityChecker.Phase99OppositeNorms`. The two √34 routes have identical result types. The denominator is used in the proof and is absent from the conclusion. The types impose no equality or distinctness between the two bases.

```lean
-- √34, d = 5 (H-24)
∀ {N : ℕ}, 5 ≤ N →
  ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) <
    radixDiscrepancy b (Real.sqrt 34) N

-- √34, d = 3 (H-25)
∀ {N : ℕ}, 5 ≤ N →
  ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) <
    radixDiscrepancy b (Real.sqrt 34) N

-- √3, d = 1 (H-29)
∀ {N : ℕ}, 5 ≤ N →
  ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) <
    radixDiscrepancy b (Real.sqrt 3) N
```

For the general cases the dependent binders retain a single compatible unit and order throughout each proposition.

```lean
∀ {x : ℝ} {D : QuadraticUnitData x} {O : QuadraticOrderData D},
  OppositeNormData O → Irrational x → ∀ {N : ℕ}, 5 ≤ N →
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) <
      radixDiscrepancy b x N

∀ {x : ℝ} {D : QuadraticUnitData x} {O : QuadraticOrderData D},
  NormNegTwoData O → Irrational x → ∀ {N : ℕ}, 5 ≤ N →
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) <
      radixDiscrepancy b x N
```

- `NormalityChecker/Phase98QuadraticTrace.lean` lines 186–196 require a positive natural multiplier, a conjugate, a unit *u* > 1 of integer trace at least 3, and integral traces of *Axu*ⁿ with the stated conjugate. Lines 584–586 construct unit data from a quadratic equation and irrationality. That conclusion supplies no order or norm witness.
- In `Phase99OppositeNorms.lean` lines 87–88 and 461–468 the order has ω² = τω − ν with integral τ and ν, 2ω ≠ τ, and contains the paired unit and paired *Ax*. Lines 1325–1330 require an order element α with αᾱ = −*d*² for positive natural *d*.
- The alternative record at lines 1802–1812 requires *t* and *h* as conjugate pairs, *tt̄* = −2, *t* + *ht̄* = 0, *hh̄* = 1, positive first coordinate of *h*, and order membership of *dt* and *dh* for the same positive natural *d*. Neither route assumes a norm −1 unit.

## Strongest objection and correction criteria

**The records alone allow zero as the target.** Keep either concrete unit, order parameters and norm witness. Set *x* and its conjugate to zero and take all target traces zero. The paired target belongs to the order, yet the fractional part is zero for every *q*. This refutes automatic strict steering from the records alone. It does not refute discrepancy for that rational target. Keep `Irrational x` for this general argument or provide a separate proof covering the omitted cases.

**Check the side and scale.** A small distance to an integer (Weyl lines 81–82) permits a fractional part near one. For a nonintegral argument negation exchanges the two sides. Use the signed coefficient including both fourth powers and the open window above. The time-4 computations at lines 1483–1513 and 2000–2031 use precisely these signs. Lines 871–893 insert index 4 and require *N* ≥ 5. The strict circular estimate at 770–776 preserves strictness even at *N* = 5, where four hits give 4/5 − 1/40 = 31/40, exactly the claimed threshold before strictness.

**Keep the following claims separate** (OppositeNorms note §§3.3, 4.3, 5.1–5.4).

- Qualitative existence gives no polynomial search ceiling for *q*. Since the scales and bases depend on *q* (1452–1472, 1969–1989), it gives no *O*ₓ(*N*² log *N*) output bit bound, search-free runtime, or cap *b* ≤ 2^*N*. These need separate effective bounds or an explicit algorithm and cost proof. H-26 checks a cancellation identity only.
- The circular estimate allows hits on both sides of zero. A one-sided star bound above 3/4 + 3/(16*N*) needs additional sign control and an anchored interval argument. Compare `NormalityChecker/BinaryDiscrepancy.lean` lines 10–13 with `NormalityChecker/Phase93RangeCore.lean` lines 64–66.
- A field-level theorem needs a construction of compatible records from its arithmetic hypotheses. H-27 checks an autocorrelation identity only. No coverage of all real quadratics follows. The quantifier order allows a different base at every horizon. It yields no fixed-base bound, normality decision, fixed positive excess over 3/4 or benchmark change.

For a **Kernel-verified** upgrade, check the unconditional types themselves and their axioms, and verify the dependency for each √34 route separately. Type equality alone cannot tell which denominator was used. Keep any stronger field, cost or star assertion at its own evidence level.
