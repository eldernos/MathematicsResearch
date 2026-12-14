# Phase 68 C: ordinary ternary changes of φ and balanced corrections of 2φ

> The coordinator replayed this source and the aggregate declaration audit on Hail. The [final log](../Verification/lean-final.log) supersedes worker status text. See [the decision ledger](../Claims.md).

> Final status: compiled and independently replayed by leanchecker on Hail. The [final log](../Verification/lean-final.log) controls over all earlier checkpoint wording. See [the decision ledger](../Claims.md).

**Evidence label: Kernel-verified** (Lean 4 `v4.36.0` with the base checkout's Mathlib; the proof uses only `propext`, `Classical.choice` and `Quot.sound`). Standalone kernel replay passed. Cross-model review is not independent human peer review.

## Statements

Let φ = (1 + √5)/2.

**Ordinary digits.** Put *F*<sub>*j*</sub> = ⌊3<sup>*j*</sup>φ⌋. For *i* ≥ 1 the *i*-th ternary digit of φ after the point is *d*<sub>*i*</sub> = *F*<sub>*i*</sub> − 3*F*<sub>*i*−1</sub>, so 0 ≤ *d*<sub>*i*</sub> ≤ 2 (`digit_bounds`). Let *T*(*N*) = #{1 ≤ *i* < *N* : *d*<sub>*i*</sub> ≠ *d*<sub>*i*+1</sub>}. Then for every *N*,

```math
N \le 78\,\bigl(T(N+1)+1\bigr)^6 \qquad (\texttt{Changes.ordinary\_changes}).
```

**Balanced corrections of 2φ.** Put *M*<sub>*j*</sub> = ⌊3<sup>*j*</sup>·2φ + 1/2⌋, the nearest integer to 2φ·3<sup>*j*</sup>, and *w*<sub>*j*</sub> = *M*<sub>*j*</sub> − 3*M*<sub>*j*−1</sub> for *j* ≥ 1. Then |*w*<sub>*j*</sub>| ≤ 1 (`nearest2_balanced`), and with *W* = #{1 ≤ *j* ≤ *N* : *w*<sub>*j*</sub> ≠ 0},

```math
N \le 78\,(W+1)^6 \qquad (\texttt{Changes.two\_golden\_ratio\_corrections}).
```

Both follow from one reduction (`core_of_near`): if an integer sequence satisfies |*M*<sub>*j*</sub> − 2φ·3<sup>*j*</sup>| ≤ 1 for every *j*, then *N* ≤ 78(*W* + 1)<sup>6</sup> with *W* = #{1 ≤ *j* ≤ *N* : *M*<sub>*j*</sub> ≠ 3*M*<sub>*j*−1</sub>}.

## Proof outline

The argument is that of `Golden.lean` with the normalisation *Y* = *X* − 1 in place of *Y* = 2*X* − 1, as in Inert.md.

1. **Series.** With *Y*<sub>0</sub> = *M*<sub>0</sub> − 1, *Y*<sub>*j*</sub> = *M*<sub>*j*</sub> − 3*M*<sub>*j*−1</sub> (1 ≤ *j* ≤ *N*) and *Y*<sub>*j*</sub> = 0 beyond *N*, the prefix series *T* = *Y*/(1 − 3*z*) has *T*<sub>*n*</sub> = *M*<sub>*n*</sub> − 3<sup>*n*</sup> for *n* ≤ *N*. Put *U* = (*Y*² − 5)/(1 − 3*z*) in ℤ[[*z*]]. Then *U*<sub>*n*+1</sub> = 3*U*<sub>*n*</sub> + [*z*<sup>*n*+1</sup>]*Y*², and *U*<sub>2*N*</sub> = (*M*<sub>*N*</sub> − 3<sup>*N*</sup>)² − 5·9<sup>*N*</sup>.
2. **Real input.** Write *M*<sub>*N*</sub> = 2φ*a* + δ with *a* = 3<sup>*N*</sup> and |δ| ≤ 1. Since (2φ − 1)² = 5,

   ```math
   (M_N - a)^2 - 5a^2 = 2\delta\,a(2\varphi - 1) + \delta^2 ,
   ```

   so |*U*<sub>2*N*</sub>| ≤ 6*a* + 1 ≤ 7·3<sup>*N*</sup>. The same hypothesis gives |*Y*<sub>0</sub>| ≤ 4 (since 2 < 2φ < 4) and |*Y*<sub>*j*</sub>| ≤ |δ<sub>*j*</sub>| + 3|δ<sub>*j*−1</sub>| ≤ 4. These are exactly the three inputs of Golden's integer core, now in the form of `changes_finite`.
3. **Carry and lift.** As in Golden: Σ<sub>*j* ≤ 2*N*</sub> |[*z*<sup>*j*</sup>]*Y*²| ≤ 16(*W* + 1)², backward and forward telescoping give 2·#{*j* ≤ *N* : *U*<sub>*j*</sub> ≠ 0} ≤ 25(*W* + 1)², and `Ramification.finite_support_bound_int` at *p* = 5, *b* = 3, *D* = 5 gives *N* ≤ 78(*W* + 1)<sup>6</sup>.
4. **Ordinary digits.** *M*<sub>*j*</sub> = *F*<sub>*j*+1</sub> − *F*<sub>*j*</sub> is the difference of the floors of 3·(3<sup>*j*</sup>φ) and 3<sup>*j*</sup>φ, so |*M*<sub>*j*</sub> − 2φ·3<sup>*j*</sup>| < 1 (`Mo_spec`). Also *M*<sub>*j*</sub> − 3*M*<sub>*j*−1</sub> = *d*<sub>*j*+1</sub> − *d*<sub>*j*</sub>, so *W* = *T*(*N* + 1) (`T_succ_eq`).
5. **2φ.** The nearest integer satisfies |*M*<sub>*j*</sub> − 2φ·3<sup>*j*</sup>| ≤ 1/2 (`nearest2_spec`).

## File layout

`Changes.lean` imports `Golden` (and through it `Ramification`). It reuses these declarations from `Golden`: `G3`, `one_sub_three_mul_G3`, `coeff_succ_one_sub_C_mul_X_mul`, `coeff_zero_one_sub_C_mul_X_mul`, `fwd_sum`, `bwd_bound`, `sum_abs_coeff_mul_le`, `card_filter_le_sum_abs`, `sum_abs_le_mul_card`, `cnt_mono` and `Wset`. It reuses `cnt`, `cnt_map_le` and `finite_support_bound_int` from `Ramification`. The *M*-dependent series lemmas are duplicated in the namespace `Changes` with the new *Y*. The file does not open `Golden`, so there are no name clashes with `Golden.Yser`, `Golden.Tser` and `Golden.User`. Neither `Golden.lean` nor `Ramification.lean` is modified.

## Axioms (from `#print axioms`)

```
'Changes.changes_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Changes.core_of_near' depends on axioms: [propext, Classical.choice, Quot.sound]
'Changes.digit_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Changes.ordinary_changes' depends on axioms: [propext, Classical.choice, Quot.sound]
'Changes.nearest2_balanced' depends on axioms: [propext, Classical.choice, Quot.sound]
'Changes.two_golden_ratio_corrections' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The file contains no `sorry`.

## Replay

See [the final kernel log](../Verification/lean-final.log) and [instructions](../Verification.md).

## Scope

- **Formalized:** *N* ≤ 78(*T*(*N* + 1) + 1)<sup>6</sup> for the ordinary ternary digit changes of φ, and *N* ≤ 78(*W* + 1)<sup>6</sup> for the nonzero balanced ternary corrections of 2φ. Both include the real-analytic input.
- **Not formalized:** the sharp constants of Inert.md (6<sup>1/6</sup> for ordinary changes, 24<sup>1/6</sup> for 2φ), other bases coprime to 5, fixed multipliers, and the 2-adic construction.
- **Status:** these are lower bounds on the number of changes or corrections, of order *N*<sup>1/6</sup>. No recurrence of a specified digit follows, and nothing here bears on normality.
