module

public import Mathlib.Algebra.Polynomial.Bivariate
public import Mathlib.Analysis.Calculus.Deriv.Polynomial
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Calculus.IteratedDeriv.Lemmas
public import Mathlib.FieldTheory.RatFunc.Basic
public import Mathlib.RingTheory.Algebraic.Basic
public import Mathlib.RingTheory.Polynomial.GaussLemma
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Phase 83 · Algebraic branches and derivative descent

The algebraic statements use one active variable T and one branch variable Y.
They establish the scalar nonvanishing step of C, Theorem 3.1(2).
The analytic statements isolate the scalar descent of B4 and cutoff agreement
of B2. The nonzero derivative of some positive order and the regular-point
test on the derivative dictionary are inputs to descent.
-/

@[expose] public section

set_option autoImplicit false

open Filter Polynomial
open scoped nonZeroDivisors Topology

namespace NormalityChecker.Phase83AnalyticAlgebraic

section Algebraic

variable {F : Type*} [Field F]
variable {Φ Ψ : Polynomial (Polynomial F)}

/-- Differentiate in the inner variable T by interchanging T and Y. -/
noncomputable def partialT (p : Polynomial (Polynomial F)) : Polynomial (Polynomial F) :=
  Bivariate.swap (derivative (Bivariate.swap p))

/-- The T-degree is the outer degree after exchanging the two variables. -/
theorem partialT_natDegree_lt (hT : partialT Φ ≠ 0) :
    (Bivariate.swap (partialT Φ)).natDegree < (Bivariate.swap Φ).natDegree := by
  have hd : derivative (Bivariate.swap Φ) ≠ 0 := by
    intro h
    exact hT (by simp [partialT, h])
  rw [partialT, Bivariate.swap_swap_apply]
  exact natDegree_derivative_lt (mt derivative_of_natDegree_zero hd)

private theorem partialT_monomial (n : ℕ) (p : Polynomial F) :
    partialT (monomial n p) = monomial n p.derivative := by
  rw [partialT, Bivariate.swap_monomial, derivative_mul, derivative_C, mul_zero, add_zero,
    derivative_map, map_mul, Bivariate.swap_map_C, C_pow, map_pow, Bivariate.swap_X,
    C_mul_X_pow_eq_monomial]

private theorem fraction_coprime (hirr : Irreducible Φ) (hY : 0 < Φ.natDegree)
    (hnd : ¬ Φ ∣ Ψ) :
    IsCoprime (Φ.map (algebraMap (Polynomial F) (RatFunc F)))
      (Ψ.map (algebraMap (Polynomial F) (RatFunc F))) := by
  have hp := hirr.isPrimitive hY.ne'
  have hi := (hp.irreducible_iff_irreducible_map_fraction_map (K := RatFunc F)).mp hirr
  exact hi.coprime_iff_not_dvd.mpr (fun h => hnd (hp.dvd_of_fraction_map_dvd_fraction_map h))

/-- In characteristic zero, positive Y-degree gives a nonzero Y-derivative. -/
theorem partialY_ne_zero [CharZero F] (hY : 0 < Φ.natDegree) : Φ.derivative ≠ 0 :=
  derivative_ne_zero.mpr hY.ne'

/-- The Y-partial is coprime to the curve polynomial over the fraction field F(T). -/
theorem partialY_coprime [CharZero F] (hirr : Irreducible Φ) (hY : 0 < Φ.natDegree) :
    IsCoprime (Φ.map (algebraMap (Polynomial F) (RatFunc F)))
      (Φ.derivative.map (algebraMap (Polynomial F) (RatFunc F))) :=
  fraction_coprime hirr hY fun h =>
    (natDegree_derivative_lt hY.ne').not_ge (natDegree_le_of_dvd h (partialY_ne_zero hY))

/-- The decrease in T-degree rules out divisibility even when Y-degrees agree. -/
theorem partialT_coprime (hirr : Irreducible Φ) (hY : 0 < Φ.natDegree)
    (hT : partialT Φ ≠ 0) :
    IsCoprime (Φ.map (algebraMap (Polynomial F) (RatFunc F)))
      ((partialT Φ).map (algebraMap (Polynomial F) (RatFunc F))) := by
  apply fraction_coprime hirr hY
  rintro ⟨q, hq⟩
  have hdvd : Bivariate.swap Φ ∣ Bivariate.swap (partialT Φ) :=
    ⟨Bivariate.swap q, by rw [hq, map_mul]⟩
  have hn : Bivariate.swap (partialT Φ) ≠ 0 := by
    intro h
    exact hT (Bivariate.swap.injective (h.trans (map_zero _).symm))
  exact (partialT_natDegree_lt hT).not_ge (natDegree_le_of_dvd hdvd hn)

/-- A Bézout identity over F(T) clears to a nonzero polynomial in T alone. -/
theorem exists_bezout_of_coprime
    (h : IsCoprime (Φ.map (algebraMap (Polynomial F) (RatFunc F)))
      (Ψ.map (algebraMap (Polynomial F) (RatFunc F)))) :
    ∃ (U V : Polynomial (Polynomial F)) (R : Polynomial F),
      R ≠ 0 ∧ U * Φ + V * Ψ = C R := by
  let M := (Polynomial F)⁰
  let i := algebraMap (Polynomial F) (RatFunc F)
  obtain ⟨u, v, huv⟩ := h
  let U := IsLocalization.integerNormalization M u
  let V := IsLocalization.integerNormalization M v
  obtain ⟨a, ha, hU⟩ := IsLocalization.integerNormalization_spec M u
  obtain ⟨b, hb, hV⟩ := IsLocalization.integerNormalization_spec M v
  refine ⟨C b * U, C a * V, a * b,
    mul_ne_zero (nonZeroDivisors.ne_zero ha) (nonZeroDivisors.ne_zero hb), ?_⟩
  apply Polynomial.map_injective i (IsFractionRing.injective (Polynomial F) (RatFunc F))
  have hu : U.map i = C (i a) * u := by
    simpa only [Algebra.smul_def, Polynomial.algebraMap_apply] using hU
  have hv : V.map i = C (i b) * v := by
    simpa only [Algebra.smul_def, Polynomial.algebraMap_apply] using hV
  simp only [Polynomial.map_add, Polynomial.map_mul, map_C, hu, hv, map_mul]
  linear_combination C (i a) * C (i b) * huv

variable [Algebra F ℝ] {t α : ℝ}

private theorem eval_ne_zero_of_coprime
    (h : IsCoprime (Φ.map (algebraMap (Polynomial F) (RatFunc F)))
      (Ψ.map (algebraMap (Polynomial F) (RatFunc F))))
    (ht : Transcendental F t) (hroot : aevalAeval t α Φ = 0) :
    aevalAeval t α Ψ ≠ 0 := by
  obtain ⟨U, V, R, hR, hbezout⟩ := exists_bezout_of_coprime h
  intro hΨ
  have h := congrArg (aevalAeval t α) hbezout
  simp only [map_add, map_mul, hroot, hΨ, mul_zero, add_zero, aevalAeval_C] at h
  exact hR ((transcendental_iff_injective.mp ht) (h.symm.trans (map_zero _).symm))

/-- At a transcendental T-coordinate, every root is simple in Y. -/
theorem partialY_eval_ne_zero [CharZero F] (hirr : Irreducible Φ) (hY : 0 < Φ.natDegree)
    (ht : Transcendental F t) (hroot : aevalAeval t α Φ = 0) :
    aevalAeval t α Φ.derivative ≠ 0 :=
  eval_ne_zero_of_coprime (partialY_coprime hirr hY) ht hroot

/-- At a transcendental T-coordinate, an active T-partial cannot vanish at a root. -/
theorem partialT_eval_ne_zero (hirr : Irreducible Φ) (hY : 0 < Φ.natDegree)
    (hT : partialT Φ ≠ 0) (ht : Transcendental F t) (hroot : aevalAeval t α Φ = 0) :
    aevalAeval t α (partialT Φ) ≠ 0 :=
  eval_ne_zero_of_coprime (partialT_coprime hirr hY hT) ht hroot

private theorem aevalAeval_monomial_real (x y : ℝ) (n : ℕ) (p : Polynomial F) :
    aevalAeval x y (monomial n p) = aeval x p * y ^ n := by
  rw [← C_mul_X_pow_eq_monomial, map_mul, map_pow, aevalAeval_C, aevalAeval_Y]

private theorem hasDerivAt_aevalAeval {g : ℝ → ℝ} {d : ℝ} (hg : HasDerivAt g d t)
    (p : Polynomial (Polynomial F)) :
    HasDerivAt (fun x => aevalAeval x (g x) p)
      (aevalAeval t (g t) (partialT p) + aevalAeval t (g t) p.derivative * d) t := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq =>
    convert hp.add hq using 1
    · funext x
      simp only [map_add, Pi.add_apply]
    · simp only [partialT, map_add]
      ring
  | monomial n p =>
    convert (p.hasDerivAt_aeval t).mul (hg.fun_pow n) using 1
    · funext x
      simp only [aevalAeval_monomial_real, Pi.mul_apply]
    · rw [partialT_monomial, derivative_monomial, aevalAeval_monomial_real,
        aevalAeval_monomial_real, map_mul, map_natCast]
      ring

/-- Implicit differentiation on a neighborhood gives the quotient of the two
partials and excludes a zero derivative at the transcendental coordinate. -/
theorem algebraic_branch_derivative [CharZero F] (hirr : Irreducible Φ) (hY : 0 < Φ.natDegree)
    (hT : partialT Φ ≠ 0) (ht : Transcendental F t)
    {g : ℝ → ℝ} (hg : DifferentiableAt ℝ g t) (hval : g t = α)
    {s : Set ℝ} (hs : s ∈ 𝓝 t) (hroot : ∀ x ∈ s, aevalAeval x (g x) Φ = 0) :
    HasDerivAt g (-(aevalAeval t α (partialT Φ)) / aevalAeval t α Φ.derivative) t ∧
      deriv g t ≠ 0 := by
  have hr : aevalAeval t α Φ = 0 := hval ▸ hroot t (mem_of_mem_nhds hs)
  have hy := partialY_eval_ne_zero hirr hY ht hr
  have hx := partialT_eval_ne_zero hirr hY hT ht hr
  have he : (fun x => aevalAeval x (g x) Φ) =ᶠ[𝓝 t] fun _ => (0 : ℝ) :=
    mem_of_superset hs hroot
  have hd := (hasDerivAt_aevalAeval hg.hasDerivAt Φ).congr_of_eventuallyEq he.symm
  rw [hval] at hd
  have hzero := hd.unique (hasDerivAt_const t (0 : ℝ))
  have hquot : deriv g t = -(aevalAeval t α (partialT Φ)) / aevalAeval t α Φ.derivative := by
    apply (eq_div_iff hy).mpr
    linear_combination hzero
  exact ⟨hquot ▸ hg.hasDerivAt, hquot ▸ div_ne_zero (neg_ne_zero.mpr hx) hy⟩

end Algebraic

/-! ## Regular-point descent and cutoff agreement -/

/-- B4 in one variable. If the least positive nonzero derivative had order
greater than one, the regular-point test on its predecessor would give N 0. -/
theorem derivative_descent {f : ℝ → ℝ} {t : ℝ} {N : ℝ → Prop} (hzero : ¬ N 0)
    (hregular : ∀ m : ℕ, iteratedDeriv (m + 1) f t ≠ 0 → N (iteratedDeriv m f t))
    (hnonflat : ∃ k : ℕ, 0 < k ∧ iteratedDeriv k f t ≠ 0) :
    deriv f t ≠ 0 ∧ N (f t) := by
  classical
  have hmin := Nat.find_spec hnonflat
  obtain ⟨m, hm⟩ := Nat.exists_eq_succ_of_ne_zero hmin.1.ne'
  have hnext : iteratedDeriv (m + 1) f t ≠ 0 := by
    simpa only [hm] using hmin.2
  have hprev := hregular m hnext
  have hm0 : m = 0 := by
    by_contra hpos
    have hlt : m < Nat.find hnonflat := by rw [hm]; exact Nat.lt_succ_self m
    have hvanish : iteratedDeriv m f t = 0 := by
      by_contra hne
      exact Nat.find_min hnonflat hlt ⟨Nat.pos_of_ne_zero hpos, hne⟩
    exact hzero (hvanish ▸ hprev)
  subst m
  simpa [iteratedDeriv_succ] using And.intro hnext hprev

/-- B2. Multiplication by a cutoff equal to one near t preserves the jet at t. -/
theorem iteratedDeriv_cutoff {χ f : ℝ → ℝ} {t : ℝ}
    (hχ : χ =ᶠ[𝓝 t] fun _ => (1 : ℝ)) (m : ℕ) :
    iteratedDeriv m (χ * f) t = iteratedDeriv m f t := by
  apply Filter.EventuallyEq.iteratedDeriv_eq
  filter_upwards [hχ] with x hx
  simp only [Pi.mul_apply, hx, one_mul]

/-- B2. The first derivative also agrees at the cutoff center. -/
theorem deriv_cutoff {χ f : ℝ → ℝ} {t : ℝ}
    (hχ : χ =ᶠ[𝓝 t] fun _ => (1 : ℝ)) : deriv (χ * f) t = deriv f t := by
  simpa [iteratedDeriv_succ] using iteratedDeriv_cutoff (f := f) hχ 1

end NormalityChecker.Phase83AnalyticAlgebraic
