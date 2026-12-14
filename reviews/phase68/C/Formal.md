# Phase 68 C: Lean formalization of the ramified-lift finite inequality

> The coordinator replayed this source and the aggregate declaration audit on Hail. The [final log](../Verification/lean-final.log) supersedes worker status text. See [the decision ledger](../Claims.md).

> Final status: compiled and independently replayed by leanchecker on Hail. The [final log](../Verification/lean-final.log) controls over all earlier checkpoint wording. See [the decision ledger](../Claims.md).

**Status: Kernel-verified (final Hail replay complete).** The algebraic core of `Inert.md` is formalized: inequalities (2), (3) and the finite support bound (1). The bound uses the tuple count *s*<sub>*N*</sub><sup>*p*−2</sup> in place of the multiset count. The integer-series form, with the rescaling *z* ↦ *z*/*b*, is also proved. No `sorry`, no new axioms. This is a single-agent formalization. Cross-model review is not independent human peer review.

* File: `../C/Ramification.lean` (478 lines, SHA-256 `bc84c3a935449f082b0b71e59675140df9b3f0fb99ab4b66b5257d65a3ab0638`).
* Checked on Hail: `cd the worker scratch directory && ~/.elan/bin/lake env lean the worker scratch directory` returned exit 0 in 10 s.
* Toolchain: Lean `v4.36.0`, Mathlib `v4.36.0`, from the dependency checkout at `the worker scratch directory`.
* Commits: that checkout is at `cf051896`, and the stated baseline is `2637db3b`. The baseline is the verification-receipt commit that follows `cf051896`, so the Lean sources and dependencies are the same. The checkout was not modified, and `git status --porcelain` was empty.
* Imports: `PowerSeries.Basic`, `ZMod.Basic`, `FieldTheory.Finite.Basic`, `CharP.Lemmas`, `CharP.Algebra` and `Tactic.LinearCombination`.
* Output: 4 warnings, all deprecation notices for `if_pos`/`if_neg`, and no errors.

## `#print axioms` (verbatim)

```
'Ramification.lifted_square' depends on axioms: [propext, Quot.sound]
'Ramification.step3' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ramification.step2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ramification.finite_support_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Ramification.finite_support_bound_int' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Notation in Lean

The definition `cnt F N` is the number of indices *j* ≤ *N* with *F*<sub>*j*</sub> ≠ 0 in the coefficient ring. The map `red p` is the reduction ZMod(*p*²) → ZMod *p*. The series `tseq p A j` is *t*<sub>*j*</sub>, the sum of `red p` *A*<sub>*i*</sub> over *i* ≤ *j*, which equals [*z*<sup>*j*</sup>](../README.md)) mod *p*. The canonical lift `liftH p A` is the series *H* with *H*<sub>*j*</sub> = `(t_j).val` ∈ {0, …, *p*−1}, cast to ZMod(*p*²).

## Main theorems

**`finite_support_bound_int`** (inequality (1), integer form). Let *p* be prime and *b* ∈ ℕ with gcd(*b*, *p*) = 1. Let *D* ∈ ℤ with *p* ∣ *D* and *p*² ∤ *D*, and let *Y*, *U* ∈ ℤ[[*z*]] satisfy *Y*² − *D* = (1 − *bz*)*U*. Put *s*<sub>*n*</sub> = `cnt Y n` and *u*<sub>*n*</sub> = `cnt (map (Int.castRingHom (ZMod (p^2))) U) n`, the count of *U*<sub>*j*</sub> ≢ 0 mod *p*². If *p*(*m*+1) ≤ *N*+1, then

```math
p\,(m+1) \;\le\; p\,u_m + s_m \, s_N^{\,p-2}\, u_N .
```

**`finite_support_bound`**. The same inequality holds over ZMod(*p*²), after rescaling. Take *A*, *V* ∈ ZMod(*p*²)[[*z*]] and *D* ≠ 0 with `red p D = 0`, and suppose *A*² − *D* = (1 − *z*)*V*. The counts are `cnt A` and `cnt V`.

**`step3`** (the note's (3) together with its count). Under *A*² − *D* = (1−*z*)*V* and *D* ≠ 0, for every *m*: *m* + 1 ≤ `cnt A m` · `cnt (liftH p A) m` + `cnt V m`. The proof uses:
* `A_sub_dH`: *A* − (1−*z*)*H* = *pE* in ZMod(*p*²)[[*z*]]. The congruence *dH* ≡ *A* mod *p* is proved from the construction, so no assumption is needed.
* `lifted_square`: a pure ring identity in which *q*² = 0 gives *D* = *d*((2*A* − *dH*)*H* − *V*).
* `coeff_eq_of_C_eq_one_sub_X_mul`: every coefficient of (2*A* − *dH*)*H* − *V* equals *D*.
* `coeff_dH_eq_zero`: supp(*dH*) ⊆ supp(*A*), so supp(2*A* − *dH*) ⊆ supp(*A*) modulo *p*².
* `cover_bound`: the general sumset cover.

**`step2`** (the note's (2), tuple form). Assume *A*² − *D* = (1−*z*)*V*, `red p D = 0` and *p*(*m*+1) ≤ *N*+1. Then *p* · `cnt (liftH p A) m` ≤ `cnt A N`<sup>*p*−2</sup> · `cnt V N`. The proof uses:
* Frobenius over ZMod *p* (`frob_split`, `coeff_frob_mul`, `coeff_frob_of_not_dvd`). *F*<sup>*p*</sup> has coefficient *F*<sub>*i*</sub> at *ip* and 0 off multiples of *p*. This is proved by truncation, `add_pow_char` and `sum_pow_char`, with a `CharP` instance on (ZMod *p*)[[*X*]] transported along `C`.
* From (1−*z*)*P* = *A*′<sup>*p*</sup> with *P* = *A*′<sup>*p*−2</sup>*V*′, the formula *P*<sub>*pj*+*r*</sub> = *t*<sub>*j*</sub> for *r* < *p*.
* The injective map (*j*, *r*) ↦ *pj* + *r* together with `cnt_pow_mul_le`.

## Correspondence with the note and deviations

1. **Tuple count, not multiset count.** In the note's (1) and (2), the factor C(*s*<sub>*N*</sub>+*p*−3, *p*−2) is replaced by *s*<sub>*N*</sub><sup>*p*−2</sup>. The two agree for *p* = 2 and *p* = 3, and the tuple count is larger for *p* ≥ 5. The exponent is therefore exactly the note's (*N* = *O*(*s*<sup>*p*+1</sup>)), but the constants 24<sup>1/6</sup> and 6<sup>1/6</sup> are **not** covered. For *p* = 5 the tuple count is asymptotically 3! = 6 times C(*s*+2, 3).
2. **No evaluation hypothesis is needed.** Since 1 − *bz* is a unit in ℤ[[*z*]], *U* exists for every integer series *Y*. Inequality (1) therefore holds for all *Y*, and the condition *Y*(1/*b*)² = *D* enters only through the carry-size bound. This agrees with the note's remark.
3. **The hypothesis on *m* is weaker.** The note takes *m* = ⌊(*N*+1)/*p*⌋ − 1. The Lean proof allows any *m* with *p*(*m*+1) ≤ *N*+1.
4. **The first-pass assumptions were not needed.** The rescaled identity *A*² − *D* = (1−*z*)*V* is derived from *Y*² − *D* = (1−*bz*)*U* via `rescale (b⁻¹)`. The congruence *dH* ≡ *A* mod *p* is proved from the canonical lift.
5. **Support inclusion, in the form used.** The formal lemma derives (*dH*)<sub>*j*</sub> = 0 from *A*<sub>*j*</sub> = 0 in ZMod(*p*²). This is weaker than the note's supp(*dH*) ⊆ supp(*A* mod *p*), but it is all that (3) needs.

## Not formalized

* The multiset (binomial) count.
* The unit-halving refinement 2(*m*+1−*u*<sub>*m*</sub>) ≤ *s*<sub>*m*</sub>*h*<sub>*m*</sub>.
* The carry-size bound *u*<sub>*N*</sub> = *O*((*s*<sub>*N*</sub>+1)²) and its real-analytic evaluation at 1/*b*.
* The balanced-ternary specialisation.
* The asymptotic conclusions liminf *S*(*N*)/*N*<sup>1/6</sup> > 0, and the constants 24<sup>1/6</sup> and 6<sup>1/6</sup>.

These remain at the evidence level of `Inert.md`, which is a self-reviewed paper proof.

## Reproduce

```
scp Ramification.lean hail:p68review/ramified/Ramification.lean
ssh hail 'cd the worker scratch directory && ~/.elan/bin/lake env lean $HOME/p68review/ramified/Ramification.lean'
```

The green intermediate checkpoint is `the worker scratch directory` on Hail. It contains everything above except `finite_support_bound_int`.
