module

public import NormalityChecker.GlobalArithmeticBounds
public import NormalityChecker.ClassicalDigitBounds
import all NormalityChecker.GlobalArithmeticBounds
import NormalityChecker.LambertDisjunctivity
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Tactic

/-!
# Classical digit obstructions

The Euler estimates use signed diagonal Padé errors. The word identities use
half-open greedy cylinders. The quadratic bound uses a seven-row Fourier
certificate with integer mesh arithmetic.
-/

@[expose] public section

noncomputable section

namespace NormalityChecker.ClassicalDigitObstructions

open Filter Finset SimpleNormalityKernel ClassicalDigitBounds GlobalArithmeticBounds
open scoped Topology

/-- Numerators of the diagonal Padé approximants to Euler's number. -/
def padeNumerator : ℕ → ℕ
  | 0 => 1
  | 1 => 3
  | k + 2 => (4 * (k + 1) + 2) * padeNumerator (k + 1) + padeNumerator k

/-- The adjacent Padé columns have alternating determinant of magnitude two. -/
theorem pade_determinant (k : ℕ) :
    (padeNumerator (k + 1) : ℤ) * padeDenominator k -
      (padeNumerator k : ℤ) * padeDenominator (k + 1) = 2 * (-1 : ℤ) ^ k := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [padeNumerator, padeDenominator, pow_succ]
    push_cast
    linear_combination -ih

private def padeKernel (t : ℝ) : ℝ := t * (1 - t)

private def padeIntegrand (k : ℕ) (t : ℝ) : ℝ := padeKernel t ^ k * Real.exp t

private def padeMoment (k : ℕ) : ℝ := ∫ t in (0 : ℝ)..1, padeIntegrand k t

private def padeTilted (k : ℕ) : ℝ := ∫ t in (0 : ℝ)..1, (1 - 2 * t) * padeIntegrand k t

private theorem padeIntegrand_continuous (k : ℕ) : Continuous (padeIntegrand k) := by
  unfold padeIntegrand padeKernel
  fun_prop

private theorem padeMoment_pos (k : ℕ) : 0 < padeMoment k := by
  apply intervalIntegral.integral_pos zero_lt_one (padeIntegrand_continuous k).continuousOn
  · intro t ht
    exact mul_nonneg (pow_nonneg (mul_nonneg ht.1.le (sub_nonneg.mpr ht.2)) _) (Real.exp_pos _).le
  · refine ⟨1 / 2, by constructor <;> norm_num, ?_⟩
    unfold padeIntegrand padeKernel
    positivity

private theorem padeKernel_hasDerivAt (t : ℝ) : HasDerivAt padeKernel (1 - 2 * t) t := by
  convert (hasDerivAt_id t).mul ((hasDerivAt_const t (1 : ℝ)).sub (hasDerivAt_id t)) using 1
  all_goals first | rfl | change 1 - 2 * t = 1 * (1 - t) + t * (0 - 1); ring

private theorem padeIntegrand_hasDerivAt (k : ℕ) (t : ℝ) :
    HasDerivAt (padeIntegrand (k + 1))
      (((k : ℝ) + 1) * ((1 - 2 * t) * padeIntegrand k t) + padeIntegrand (k + 1) t) t := by
  unfold padeIntegrand
  convert ((padeKernel_hasDerivAt t).pow (k + 1)).mul (Real.hasDerivAt_exp t) using 1
  push_cast
  simp only [Pi.pow_apply]
  ring

private theorem padeTilted_eq (k : ℕ) :
    ((k : ℝ) + 1) * padeTilted k + padeMoment (k + 1) = 0 := by
  have ht : Continuous (fun t : ℝ => (1 - 2 * t) * padeIntegrand k t) := by
    have := padeIntegrand_continuous k
    fun_prop
  have hi : Continuous (fun t : ℝ =>
      ((k : ℝ) + 1) * ((1 - 2 * t) * padeIntegrand k t) + padeIntegrand (k + 1) t) :=
    (continuous_const.mul ht).add (padeIntegrand_continuous _)
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun t _ => padeIntegrand_hasDerivAt k t) (hi.intervalIntegrable 0 1)
  have h₁ : IntervalIntegrable (fun t : ℝ => ((k : ℝ) + 1) * ((1 - 2 * t) * padeIntegrand k t))
      MeasureTheory.volume 0 1 := (continuous_const.mul ht).intervalIntegrable 0 1
  rw [intervalIntegral.integral_add h₁ ((padeIntegrand_continuous _).intervalIntegrable 0 1),
    intervalIntegral.integral_const_mul] at h
  change ((k : ℝ) + 1) * padeTilted k + padeMoment (k + 1) = _ at h
  simpa [padeIntegrand, padeKernel, pow_succ] using h

private theorem padeMoment_zero : padeMoment 0 = Real.exp 1 - 1 := by
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun t _ => Real.hasDerivAt_exp t) (Real.continuous_exp.intervalIntegrable 0 1)
  simp [padeMoment, padeIntegrand, Real.exp_zero, h]

private theorem padeMoment_one : padeMoment 1 = 3 - Real.exp 1 := by
  have ht (t : ℝ) : HasDerivAt (fun s : ℝ => (1 - 2 * s) * Real.exp s)
      ((1 - 2 * t) * padeIntegrand 0 t - 2 * padeIntegrand 0 t) t := by
    have h := ((hasDerivAt_const t (1 : ℝ)).sub ((hasDerivAt_id t).const_mul 2)).mul
      (Real.hasDerivAt_exp t)
    have he : (1 - 2 * t) * padeIntegrand 0 t - 2 * padeIntegrand 0 t =
        (0 - 2 * 1) * Real.exp t + (1 - 2 * t) * Real.exp t := by
      simp only [padeIntegrand, pow_zero, one_mul]
      ring
    rw [he]
    exact h
  have hc : Continuous (fun t : ℝ => (1 - 2 * t) * padeIntegrand 0 t) := by
    have := padeIntegrand_continuous 0
    fun_prop
  have hd : Continuous (fun t : ℝ => 2 * padeIntegrand 0 t) :=
    continuous_const.mul (padeIntegrand_continuous 0)
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => ht t)
    ((hc.sub hd).intervalIntegrable 0 1)
  rw [intervalIntegral.integral_sub (hc.intervalIntegrable 0 1) (hd.intervalIntegrable 0 1),
    intervalIntegral.integral_const_mul] at h
  change padeTilted 0 - 2 * padeMoment 0 = _ at h
  have hi := padeTilted_eq 0
  norm_num [padeMoment_zero, Real.exp_zero] at h hi
  linarith

private theorem padeMoment_recurrence (k : ℕ) :
    padeMoment (k + 2) / ((k : ℝ) + 2) =
      ((k : ℝ) + 1) * padeMoment k - (4 * ((k : ℝ) + 1) + 2) * padeMoment (k + 1) := by
  have ht (t : ℝ) : HasDerivAt (fun s : ℝ => (1 - 2 * s) * padeIntegrand (k + 1) s)
      (((k : ℝ) + 1) * padeIntegrand k t - (4 * ((k : ℝ) + 1) + 2) * padeIntegrand (k + 1) t +
        (1 - 2 * t) * padeIntegrand (k + 1) t) t := by
    have h := ((hasDerivAt_const t (1 : ℝ)).sub ((hasDerivAt_id t).const_mul 2)).mul
      (padeIntegrand_hasDerivAt k t)
    have he : ((k : ℝ) + 1) * padeIntegrand k t - (4 * ((k : ℝ) + 1) + 2) * padeIntegrand (k + 1) t +
        (1 - 2 * t) * padeIntegrand (k + 1) t =
        (0 - 2 * 1) * padeIntegrand (k + 1) t + (1 - 2 * t) *
          (((k : ℝ) + 1) * ((1 - 2 * t) * padeIntegrand k t) + padeIntegrand (k + 1) t) := by
      simp only [padeIntegrand, pow_succ, padeKernel]
      ring
    rw [he]
    exact h
  have hc : Continuous (fun t : ℝ => (1 - 2 * t) * padeIntegrand (k + 1) t) := by
    have := padeIntegrand_continuous (k + 1)
    fun_prop
  have hl : Continuous (fun t => ((k : ℝ) + 1) * padeIntegrand k t) :=
    continuous_const.mul (padeIntegrand_continuous k)
  have hr : Continuous (fun t => (4 * ((k : ℝ) + 1) + 2) * padeIntegrand (k + 1) t) :=
    continuous_const.mul (padeIntegrand_continuous (k + 1))
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => ht t)
    (((hl.sub hr).add hc).intervalIntegrable 0 1)
  have hsub : IntervalIntegrable (fun t => ((k : ℝ) + 1) * padeIntegrand k t -
      (4 * ((k : ℝ) + 1) + 2) * padeIntegrand (k + 1) t) MeasureTheory.volume 0 1 :=
    (hl.sub hr).intervalIntegrable 0 1
  rw [intervalIntegral.integral_add hsub (hc.intervalIntegrable 0 1),
    intervalIntegral.integral_sub (hl.intervalIntegrable 0 1) (hr.intervalIntegrable 0 1),
    intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul] at h
  change ((k : ℝ) + 1) * padeMoment k - (4 * ((k : ℝ) + 1) + 2) * padeMoment (k + 1) +
    padeTilted (k + 1) = _ at h
  simp only [padeIntegrand, padeKernel, sub_self, mul_zero, zero_mul, zero_pow (Nat.succ_ne_zero _)] at h
  have hh := padeTilted_eq (k + 1)
  push_cast at hh
  apply (div_eq_iff (by positivity : (k : ℝ) + 2 ≠ 0)).mpr
  linarith only [hh, congrArg (fun v : ℝ => v * ((k : ℝ) + 2)) h]

/-- An integral representation of the signed Padé errors, positive before its alternating sign. -/
private theorem pade_error_formula (k : ℕ) :
    (padeDenominator k : ℝ) * Real.exp 1 - padeNumerator k =
      (-1 : ℝ) ^ k * (padeMoment k / (k.factorial : ℝ)) := by
  induction k using Nat.twoStepInduction with
  | zero => norm_num [padeDenominator, padeNumerator, padeMoment_zero]
  | one => norm_num [padeDenominator, padeNumerator, padeMoment_one]
  | more k ih ih' =>
    have hfac : (k.factorial : ℝ) ≠ 0 := by positivity
    have hstep : ((k + 1).factorial : ℝ) = ((k : ℝ) + 1) * (k.factorial : ℝ) := by
      rw [Nat.factorial_succ]
      push_cast
      rfl
    have hstep' : ((k + 2).factorial : ℝ) = ((k : ℝ) + 2) * ((k + 1).factorial : ℝ) := by
      rw [Nat.factorial_succ]
      push_cast
      ring
    have hrec := padeMoment_recurrence k
    have hh : padeMoment (k + 2) / ((k + 2).factorial : ℝ) =
        padeMoment k / (k.factorial : ℝ) -
          (4 * ((k : ℝ) + 1) + 2) * (padeMoment (k + 1) / ((k + 1).factorial : ℝ)) := by
      rw [hstep', ← div_div, hrec, hstep]
      field_simp
    rw [padeDenominator, padeNumerator, hh, pow_succ, pow_succ]
    push_cast
    linear_combination ih + (4 * ((k : ℝ) + 1) + 2) * ih'

/-- Strict Padé error bound from the opposite signs of consecutive integral remainders. -/
theorem pade_error_lt (k : ℕ) :
    |(padeDenominator k : ℝ) * Real.exp 1 - padeNumerator k| <
      2 / (padeDenominator (k + 1) : ℝ) := by
  let D (k : ℕ) := (padeDenominator k : ℝ)
  let E (k : ℕ) := (padeNumerator k : ℝ)
  let J (k : ℕ) := padeMoment k / (k.factorial : ℝ)
  have hp (k : ℕ) : 0 < D k := by
    dsimp [D]
    exact_mod_cast padeDenominator_pos k
  have hj (k : ℕ) : 0 < J k := div_pos (padeMoment_pos k) (by positivity)
  have hdet : E (k + 1) * D k - E k * D (k + 1) = 2 * (-1 : ℝ) ^ k := by
    dsimp [E, D]
    exact_mod_cast pade_determinant k
  have herror (i : ℕ) : D i * Real.exp 1 - E i = (-1 : ℝ) ^ i * J i := pade_error_formula i
  have hsum : (-1 : ℝ) ^ k * (D (k + 1) * J k + D k * J (k + 1)) = (-1 : ℝ) ^ k * 2 := by
    have h₁ := herror (k + 1)
    rw [pow_succ] at h₁
    linear_combination -D (k + 1) * herror k + D k * h₁ + hdet
  have hs := mul_left_cancel₀ (pow_ne_zero k (by norm_num : (-1 : ℝ) ≠ 0)) hsum
  change |D k * Real.exp 1 - E k| < 2 / D (k + 1)
  rw [herror, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul, abs_of_pos (hj _)]
  apply (lt_div_iff₀ (hp _)).mpr
  linarith [mul_pos (hp k) (hj (k + 1))]

private theorem padeDenominator_step (k : ℕ) :
    (4 * (k + 1) + 2) * padeDenominator (k + 1) < padeDenominator (k + 2) := by
  rw [padeDenominator]
  have := padeDenominator_pos k
  omega

private theorem padeDenominator_strict (k : ℕ) :
    padeDenominator (k + 1) < padeDenominator (k + 2) :=
  ((Nat.le_mul_of_pos_left _) (by omega)).trans_lt (padeDenominator_step k)

private theorem padeDenominator_mono : Monotone padeDenominator := by
  apply monotone_nat_of_le_succ
  intro k
  cases k with
  | zero => decide
  | succ k => exact (padeDenominator_strict k).le

private theorem padeDenominator_unbounded (k : ℕ) : k ≤ padeDenominator k := by
  induction k with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => decide
    | succ k => exact Nat.succ_le_of_lt (ih.trans_lt (padeDenominator_strict k))

private theorem pade_index (q : ℕ) (hq : 7 ≤ q) :
    ∃ j ≥ 2, padeDenominator j ≤ q ∧ q < padeDenominator (j + 1) := by
  have hex : ∃ j : ℕ, q < padeDenominator (j + 1) :=
    ⟨q, (Nat.lt_succ_self q).trans_le (padeDenominator_unbounded _)⟩
  have hmin := Nat.find_spec hex
  have hlarge : 2 ≤ Nat.find hex := by
    by_contra! h
    have hb := padeDenominator_mono (show Nat.find hex + 1 ≤ 2 by omega)
    have hh : padeDenominator 2 = 7 := by decide
    omega
  obtain ⟨j, hj⟩ := Nat.exists_eq_succ_of_ne_zero (show Nat.find hex ≠ 0 by omega)
  refine ⟨j + 1, by omega, le_of_not_gt (Nat.find_min hex (by omega : j < Nat.find hex)), ?_⟩
  simpa only [hj] using hmin

private theorem pade_residue_odd (p : ℤ) {q : ℕ} (hq : Even q) (hp : Odd p) (k : ℕ) :
    Odd ((padeNumerator k : ℤ) * q - (padeDenominator k : ℤ) * p) := by
  have hD : Odd (padeDenominator k : ℤ) := by exact_mod_cast padeDenominator_odd k
  have hQ : Even (q : ℤ) := by exact_mod_cast hq
  exact (hQ.mul_left _).sub_odd (hD.mul hp)

private theorem int_one_le_abs_of_odd {z : ℤ} (hz : Odd z) : (1 : ℝ) ≤ |(z : ℝ)| := by
  have hne : z ≠ 0 := by obtain ⟨a, ha⟩ := hz; omega
  have h : 1 ≤ |z| := by
    rw [le_abs]
    omega
  exact_mod_cast h

private theorem pade_good_scale (q : ℕ) (p : ℤ) {U : ℝ}
    (hU : 1 ≤ U) (hq : Even q) (hp : Odd p) (hq₀ : 7 ≤ q)
    (hsmall : (q : ℝ) * |(q : ℝ) * Real.exp 1 - p| ≤ U) :
    ∃ k ≥ 1, (1 : ℝ) / 4 ≤ (q : ℝ) / padeDenominator (k + 1) ∧
      (q : ℝ) / padeDenominator (k + 1) ≤ 4 * U := by
  have hqR : (0 : ℝ) < q := by exact_mod_cast (show 0 < q by omega)
  obtain ⟨j, hj, hlow, hhigh⟩ := pade_index q hq₀
  have hl : (padeDenominator j : ℝ) ≤ q := by exact_mod_cast hlow
  have hh : (q : ℝ) < padeDenominator (j + 1) := by exact_mod_cast hhigh
  have hD (i : ℕ) : (0 : ℝ) < padeDenominator i := by exact_mod_cast padeDenominator_pos i
  by_cases h : (q : ℝ) ≤ 4 * U * padeDenominator j
  · refine ⟨j - 1, by omega, ?_⟩
    rw [show j - 1 + 1 = j by omega]
    exact ⟨(le_div_iff₀ (hD _)).mpr (by linarith), (div_le_iff₀ (hD _)).mpr h⟩
  · refine ⟨j, by omega, ?_, (div_le_iff₀ (hD _)).mpr ?_⟩
    · have ha := int_one_le_abs_of_odd (pade_residue_odd p hq hp j)
      push_cast at ha
      have he : (padeNumerator j : ℝ) * q - (padeDenominator j : ℝ) * p =
          (padeDenominator j : ℝ) * ((q : ℝ) * Real.exp 1 - p) -
            (q : ℝ) * ((padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j) := by ring
      rw [he] at ha
      have hb := abs_sub_le ((padeDenominator j : ℝ) * ((q : ℝ) * Real.exp 1 - p)) 0
        ((q : ℝ) * ((padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j))
      simp only [sub_zero, zero_sub, abs_neg] at hb
      rw [abs_mul, abs_mul, abs_of_pos (hD _), abs_of_pos hqR] at hb
      have hsmall' : |(q : ℝ) * Real.exp 1 - p| ≤ U / q := (le_div_iff₀ hqR).mpr (by linarith)
      have hb₁ : (padeDenominator j : ℝ) * |(q : ℝ) * Real.exp 1 - p| < 1 / 4 := by
        apply (mul_le_mul_of_nonneg_left hsmall' (hD _).le).trans_lt
        rw [← mul_div_assoc, div_lt_iff₀ hqR]
        linarith [mul_comm (padeDenominator j : ℝ) U]
      have hb₂ := mul_lt_mul_of_pos_left (pade_error_lt j) hqR
      have hs : 1 ≤ (padeDenominator j : ℝ) * |(q : ℝ) * Real.exp 1 - p| +
          (q : ℝ) * |(padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j| := ha.trans hb
      have hb₂' : (q : ℝ) * |(padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j| <
          2 * ((q : ℝ) / padeDenominator (j + 1)) := by
        convert hb₂ using 1
        ring
      linarith
    · nlinarith [hD (j + 1)]

/-- Integer coordinates of a good even-denominator approximation in the adjacent Padé columns. -/
theorem pade_odd_half_integer {q : ℕ} {p : ℤ} {U : ℝ}
    (hU : 1 ≤ U) (hq : Even q) (hp : Odd p) (hq₀ : 7 ≤ q)
    (hsmall : (q : ℝ) * |(q : ℝ) * Real.exp 1 - p| ≤ U) :
    ∃ (k : ℕ) (a b : ℤ), 1 ≤ k ∧ Odd a ∧ Odd b ∧
      (q : ℝ) ≤ 4 * U * padeDenominator (k + 1) ∧
      2 * (q : ℤ) = a * padeDenominator (k + 1) + b * padeDenominator k ∧
      |(q : ℝ) * ((q : ℝ) * Real.exp 1 - p) - (-1 : ℝ) ^ k * (a : ℝ) * (b : ℝ) / 2| <
        64 * U ^ 2 / ((k : ℝ) + 1) := by
  obtain ⟨k, hk, hrlo, hrhi⟩ := pade_good_scale q p hU hq hp hq₀ hsmall
  let s := (-1 : ℤ) ^ k
  let a := -s * ((padeNumerator k : ℤ) * q - (padeDenominator k : ℤ) * p)
  let b := s * ((padeNumerator (k + 1) : ℤ) * q - (padeDenominator (k + 1) : ℤ) * p)
  have hs : Odd s := Odd.pow (by decide : Odd (-1 : ℤ))
  have hs₂ : s * s = 1 := by
    dsimp [s]
    rw [← mul_pow]
    norm_num
  have hdet := pade_determinant k
  change _ = 2 * s at hdet
  have hqcoord : 2 * (q : ℤ) = a * padeDenominator (k + 1) + b * padeDenominator k := by
    dsimp only [a, b]
    linear_combination -(q : ℤ) * s * hdet - 2 * (q : ℤ) * hs₂
  have hD (i : ℕ) : (0 : ℝ) < padeDenominator i := by exact_mod_cast padeDenominator_pos i
  have hqR : (0 : ℝ) < q := by exact_mod_cast (show 0 < q by omega)
  refine ⟨k, a, b, hk, hs.neg.mul (pade_residue_odd p hq hp k),
    hs.mul (pade_residue_odd p hq hp (k + 1)), (div_le_iff₀ (hD _)).mp hrhi, hqcoord, ?_⟩
  let D := (padeDenominator (k + 1) : ℝ)
  let d := (padeDenominator k : ℝ)
  let r := (q : ℝ) / D
  let v := d / D
  let err := D * Real.exp 1 - padeNumerator (k + 1)
  let Y := (q : ℝ) * ((q : ℝ) * Real.exp 1 - p)
  have hd : 0 < D := hD _
  have hdr : (q : ℝ) = r * D := (div_mul_cancel₀ _ hd.ne').symm
  have hdv : d = v * D := (div_mul_cancel₀ _ hd.ne').symm
  have hsR : (s : ℝ) = (-1 : ℝ) ^ k := by simp [s]
  have hsR₂ : (s : ℝ) * (s : ℝ) = 1 := by exact_mod_cast hs₂
  have hsa : |(s : ℝ)| = 1 := by rw [hsR, abs_pow]; norm_num
  have hcoord : 2 * r = (a : ℝ) + (b : ℝ) * v := by
    have h : 2 * (q : ℝ) = (a : ℝ) * D + (b : ℝ) * d := by
      dsimp [D, d]
      exact_mod_cast hqcoord
    rw [hdr, hdv] at h
    apply (mul_right_cancel₀ hd.ne')
    linear_combination h
  have hbcast : (b : ℝ) = (s : ℝ) * ((padeNumerator (k + 1) : ℝ) * q - D * p) := by
    dsimp only [b, D]
    push_cast
    rfl
  have hy : Y = (s : ℝ) * (b : ℝ) * r + r ^ 2 * D * err := by
    rw [hbcast, ← mul_assoc (s : ℝ) (s : ℝ), hsR₂, one_mul]
    unfold Y err
    linear_combination ((q : ℝ) * Real.exp 1 - p + r * (D * Real.exp 1 - padeNumerator (k + 1))) * hdr
  have hr₀ : 0 < r := by dsimp [r]; positivity
  have hY : |Y| ≤ U := by simpa only [Y, abs_mul, abs_of_pos hqR] using hsmall
  have hDrec : (4 * ((k : ℝ) + 1) + 2) * D < padeDenominator (k + 2) := by
    have h := padeDenominator_step k
    dsimp [D]
    exact_mod_cast h
  have hRerr : D * |err| < 2 / (4 * ((k : ℝ) + 1) + 2) := by
    have h := mul_lt_mul_of_pos_left (pade_error_lt (k + 1)) hd
    apply h.trans_le
    rw [← mul_div_assoc, div_le_div_iff₀ (hD _) (by positivity)]
    linarith
  have hv₀ : 0 ≤ v := div_nonneg (hD _).le hd.le
  have hv : v ≤ 1 / (4 * (k : ℝ) + 2) := by
    have hDrec' : (4 * (k : ℝ) + 2) * d < D := by
      obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show k ≠ 0 by omega)
      dsimp [D, d]
      exact_mod_cast padeDenominator_step j
    rw [div_le_div_iff₀ hd (by positivity)]
    linarith
  have hbr : |(b : ℝ)| * r ≤ U + r ^ 2 * (D * |err|) := by
    have h : (s : ℝ) * (b : ℝ) * r = Y - r ^ 2 * D * err := by linarith only [hy]
    have hab := abs_sub_le Y 0 (r ^ 2 * D * err)
    simp only [sub_zero, zero_sub, abs_neg] at hab
    rw [← h, abs_mul ((s : ℝ) * (b : ℝ)) r, abs_mul (s : ℝ) (b : ℝ), hsa, one_mul,
      abs_of_pos hr₀, abs_mul (r ^ 2 * D) err, abs_of_nonneg (mul_nonneg (sq_nonneg r) hd.le)] at hab
    exact hab.trans (add_le_add hY (by rw [mul_assoc]))
  have herr₁ : D * |err| ≤ 1 := hRerr.le.trans (by
    apply (div_le_iff₀ (by positivity)).mpr
    linarith [show (0 : ℝ) ≤ k by positivity])
  have hb₁ : |(b : ℝ)| ≤ 8 * U := by
    have h₁ := mul_le_mul_of_nonneg_left herr₁ (sq_nonneg r)
    have h₂ : U ≤ 4 * U * r := by
      have h := mul_le_mul_of_nonneg_right hrlo (show 0 ≤ 4 * U by linarith)
      linarith
    have h₃ := mul_le_mul_of_nonneg_right hrhi hr₀.le
    have hh : |(b : ℝ)| * r ≤ (8 * U) * r := by nlinarith only [hbr, h₁, h₂, h₃]
    exact le_of_mul_le_mul_right hh hr₀
  have hz : Y - (s : ℝ) * (a : ℝ) * (b : ℝ) / 2 =
      (s : ℝ) * (b : ℝ) ^ 2 * v / 2 + r ^ 2 * D * err := by
    linear_combination hy + ((s : ℝ) * (b : ℝ) / 2) * hcoord
  rw [← hsR]
  change |Y - (s : ℝ) * (a : ℝ) * (b : ℝ) / 2| < _
  rw [hz]
  have hab := abs_add_le ((s : ℝ) * (b : ℝ) ^ 2 * v / 2) (r ^ 2 * D * err)
  rw [abs_div, abs_mul, abs_mul, hsa, one_mul, abs_of_nonneg (sq_nonneg (b : ℝ)),
    abs_of_nonneg hv₀, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 2),
    abs_mul, abs_mul, abs_of_nonneg (sq_nonneg r), abs_of_pos hd] at hab
  have hb₂ : (b : ℝ) ^ 2 ≤ (8 * U) ^ 2 := by
    rw [← sq_abs (b : ℝ)]
    exact (sq_le_sq₀ (abs_nonneg _) (by linarith)).mpr hb₁
  have hr₂ : r ^ 2 ≤ (4 * U) ^ 2 := (sq_le_sq₀ hr₀.le (by linarith)).mpr hrhi
  have hvbound : (b : ℝ) ^ 2 * v / 2 ≤ 32 * U ^ 2 / (4 * (k : ℝ) + 2) := by
    have hm := mul_le_mul hb₂ hv hv₀ (sq_nonneg (8 * U))
    calc
      _ ≤ ((8 * U) ^ 2 * (1 / (4 * (k : ℝ) + 2))) / 2 :=
        div_le_div_of_nonneg_right hm (by norm_num)
      _ = _ := by ring
  have herrbound : r ^ 2 * D * |err| ≤ 32 * U ^ 2 / (4 * ((k : ℝ) + 1) + 2) := by
    have hm := mul_le_mul hr₂ hRerr.le (mul_nonneg hd.le (abs_nonneg _)) (sq_nonneg (4 * U))
    calc
      _ ≤ (4 * U) ^ 2 * (2 / (4 * ((k : ℝ) + 1) + 2)) := by simpa only [mul_assoc] using hm
      _ = _ := by ring
  have hkR : (0 : ℝ) ≤ k := by positivity
  have hcompare (d : ℝ) (hd : (k : ℝ) + 1 < d) :
      32 * U ^ 2 / d < 32 * U ^ 2 / ((k : ℝ) + 1) :=
    div_lt_div_of_pos_left (by positivity : 0 < (32 : ℝ) * U ^ 2)
      (by positivity : 0 < (k : ℝ) + 1) hd
  calc
    _ ≤ (b : ℝ) ^ 2 * v / 2 + r ^ 2 * D * |err| := hab
    _ ≤ _ := add_le_add hvbound herrbound
    _ < _ := add_lt_add (hcompare _ (by linarith : (k : ℝ) + 1 < 4 * (k : ℝ) + 2))
      (hcompare _ (by linarith : (k : ℝ) + 1 < 4 * ((k : ℝ) + 1) + 2))
    _ = _ := by ring

private theorem dyadic_pade_unit_coordinates {n k : ℕ} (hk : 0 < k) {a b : ℤ}
    (ha : a = -1 ∨ a = 1) (hb : b = -1 ∨ b = 1)
    (h : 2 * ((2 ^ n : ℕ) : ℤ) = a * padeDenominator (k + 1) + b * padeDenominator k) :
    2 ^ n ≤ 32 := by
  have hc := eulerConvergentDenominator_columns k hk
  have hp (i : ℕ) (hi : eulerConvergentDenominator i = 2 ^ n) : 2 ^ n ≤ 32 := by
    have hval := (eulerConvergentDenominator_power_two_iff (2 ^ n)).mp ⟨i, n, hi, rfl⟩
    omega
  have hD := padeDenominator_mono (Nat.le_succ k)
  have hD₀ := padeDenominator_pos k
  have hq : 0 < (2 ^ n : ℕ) := by positivity
  set Q := 2 ^ n
  set D := padeDenominator (k + 1)
  set d := padeDenominator k
  change d ≤ D at hD
  change _ ∧ eulerConvergentDenominator (3 * k - 1) = (D - d) / 2 ∧
    eulerConvergentDenominator (3 * k) = (D + d) / 2 at hc
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> simp only [neg_mul, one_mul] at h
  · omega
  · omega
  · apply hp (3 * k - 1)
    have hh := hc.2.1
    omega
  · apply hp (3 * k)
    have hh := hc.2.2
    omega

private theorem odd_coordinates_large {n k : ℕ} (hn : 32 < 2 ^ n) (hk : 0 < k)
    {a b : ℤ} (ha : Odd a) (hb : Odd b)
    (h : 2 * ((2 ^ n : ℕ) : ℤ) = a * padeDenominator (k + 1) + b * padeDenominator k) :
    (3 : ℤ) ≤ |a * b| := by
  have odd_ne (z : ℤ) (hz : Odd z) : z ≠ 0 := by
    obtain ⟨v, hv⟩ := hz
    omega
  have h₁ : 1 ≤ |a| := by rw [le_abs]; have := odd_ne a ha; omega
  have h₂ : 1 ≤ |b| := by rw [le_abs]; have := odd_ne b hb; omega
  by_contra! hc
  rw [abs_mul] at hc
  have ha' := (le_mul_of_one_le_right (abs_nonneg a) h₂).trans_lt hc
  have hb' := (le_mul_of_one_le_left (abs_nonneg b) h₁).trans_lt hc
  rw [abs_lt] at ha' hb'
  have ha₁ : a = -1 ∨ a = 1 := by obtain ⟨v, hv⟩ := ha; omega
  have hb₁ : b = -1 ∨ b = 1 := by obtain ⟨v, hv⟩ := hb; omega
  exact (not_le_of_gt hn) (dyadic_pade_unit_coordinates hk ha₁ hb₁ h)

private theorem euler_odd_dyadic_liminf {ε : ℝ} (hε : 0 < ε) :
    ∃ K : ℕ, 0 < K ∧ ∀ n ≥ K, ∀ p : ℤ, Odd p →
      (3 : ℝ) / 2 - ε < (2 : ℝ) ^ n * |(2 : ℝ) ^ n * Real.exp 1 - (p : ℝ)| := by
  obtain ⟨K, hK⟩ := exists_nat_gt ((256 : ℝ) / ε)
  let T := 8 * padeDenominator (K + 1) + 33
  refine ⟨T, by dsimp [T]; omega, ?_⟩
  intro n hn p hp
  have hpow (t : ℕ) : t < 2 ^ t := by
    induction t with
    | zero => decide
    | succ t ih => rw [pow_succ]; omega
  have hnq := (hpow n).le
  have hq' : 32 < 2 ^ n := by dsimp [T] at hn; omega
  have hq : Even (2 ^ n : ℕ) := by
    obtain ⟨n, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show n ≠ 0 by dsimp [T] at hn; omega)
    exact even_iff_two_dvd.mpr ⟨2 ^ n, by rw [pow_succ, mul_comm]⟩
  by_contra! h
  have hsmall : ((2 ^ n : ℕ) : ℝ) * |((2 ^ n : ℕ) : ℝ) * Real.exp 1 - p| ≤ 2 := by
    push_cast
    linarith
  obtain ⟨k, a, b, hk, ha, hb, hsize, hcoord, herr⟩ :=
    pade_odd_half_integer (U := 2) (by norm_num) hq hp (by omega) hsmall
  have hlarge : K < k := by
    by_contra! hk'
    have hD := padeDenominator_mono (Nat.add_le_add_right hk' 1)
    have hR : ((2 ^ n : ℕ) : ℝ) ≤ ((8 * padeDenominator (K + 1) : ℕ) : ℝ) := by
      have hh : (padeDenominator (k + 1) : ℝ) ≤ padeDenominator (K + 1) := by exact_mod_cast hD
      push_cast
      push_cast at hsize
      linarith
    have hN : 2 ^ n ≤ 8 * padeDenominator (K + 1) := by exact_mod_cast hR
    dsimp [T] at hn
    omega
  have hε' : (64 : ℝ) * (2 : ℝ) ^ 2 / ((k : ℝ) + 1) < ε := by
    have hkR : (K : ℝ) < k := by exact_mod_cast hlarge
    have hK' := (div_lt_iff₀ hε).mp hK
    have hmul := mul_lt_mul_of_pos_left (show (K : ℝ) < (k : ℝ) + 1 by linarith) hε
    apply (div_lt_iff₀ (by positivity)).mpr
    linarith [mul_comm (K : ℝ) ε, mul_comm ((k : ℝ) + 1) ε]
  have hmag := odd_coordinates_large hq' hk ha hb hcoord
  have hmagR : (3 : ℝ) ≤ |(a : ℝ) * (b : ℝ)| := by exact_mod_cast hmag
  let Y := (2 : ℝ) ^ n * ((2 : ℝ) ^ n * Real.exp 1 - p)
  let Z := (-1 : ℝ) ^ k * (a : ℝ) * (b : ℝ) / 2
  have hZ : (3 : ℝ) / 2 ≤ |Z| := by
    unfold Z
    rw [abs_div, mul_assoc, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul,
      abs_of_pos (by norm_num : (0 : ℝ) < 2)]
    linarith
  have hYZ : |Y - Z| < ε := by
    push_cast at herr
    exact herr.trans hε'
  have hY : |Y| ≤ (3 : ℝ) / 2 - ε := by
    simpa only [Y, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (2 : ℝ) ^ n)] using h
  have ht := abs_sub_le Z Y 0
  simp only [sub_zero, abs_sub_comm Z Y] at ht
  linarith

private theorem euler_mul_ne_integer {q : ℕ} (hq : 0 < q) (p : ℤ) :
    (q : ℝ) * Real.exp 1 ≠ p := by
  intro he
  let k := 2 * q + 1
  let Z := (padeDenominator k : ℤ) * p - q * padeNumerator k
  have hZ : (Z : ℝ) = (q : ℝ) * ((padeDenominator k : ℝ) * Real.exp 1 - padeNumerator k) := by
    dsimp only [Z]
    push_cast
    linear_combination -(padeDenominator k : ℝ) * he
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq
  have hnonzero : Z ≠ 0 := by
    intro hz
    rw [hz, Int.cast_zero, pade_error_formula] at hZ
    exact (mul_ne_zero hqR.ne' (mul_ne_zero (pow_ne_zero _ (by norm_num))
      (div_ne_zero (padeMoment_pos k).ne' (by positivity)))) hZ.symm
  have h₁ : (1 : ℝ) ≤ |(Z : ℝ)| := by
    have : 1 ≤ |Z| := by rw [le_abs]; omega
    exact_mod_cast this
  have hD : (2 * (q : ℝ)) < (padeDenominator (k + 1) : ℝ) := by
    have h := padeDenominator_unbounded (k + 1)
    dsimp [k] at h
    exact_mod_cast (show 2 * q < padeDenominator (k + 1) by dsimp [k]; omega)
  have h₂ := mul_lt_mul_of_pos_left (pade_error_lt k) hqR
  rw [hZ, abs_mul, abs_of_pos hqR] at h₁
  rw [← mul_div_assoc] at h₂
  have hDp : (0 : ℝ) < padeDenominator (k + 1) := by exact_mod_cast padeDenominator_pos (k + 1)
  exact (not_lt_of_ge h₁) (h₂.trans ((div_lt_one hDp).mpr (by simpa only [mul_comm] using hD)))

private def eulerDyadicError (n : ℕ) (p : ℤ) : ℝ :=
  (2 : ℝ) ^ n * |(2 : ℝ) ^ n * Real.exp 1 - (p : ℝ)|

private theorem eulerDyadicError_floor (n : ℕ) :
    ∃ c > (0 : ℝ), ∀ p : ℤ, c ≤ eulerDyadicError n p := by
  let x := (2 : ℝ) ^ n * Real.exp 1
  let z : ℤ := ⌊x⌋
  have h₀ : (z : ℝ) < x := by
    apply lt_of_le_of_ne (Int.floor_le x)
    intro he
    apply euler_mul_ne_integer (q := 2 ^ n) (by positivity) z
    simpa only [Nat.cast_pow, Nat.cast_ofNat, x] using he.symm
  have h₁ : x < (z : ℝ) + 1 := Int.lt_floor_add_one _
  refine ⟨min (x - z) ((z : ℝ) + 1 - x), lt_min (sub_pos.mpr h₀) (sub_pos.mpr h₁), ?_⟩
  intro p
  have h₂ : min (x - z) ((z : ℝ) + 1 - x) ≤ |x - p| := by
    by_cases hp : p ≤ z
    · have hp' : (p : ℝ) ≤ z := by exact_mod_cast hp
      apply (min_le_left _ _).trans
      rw [abs_of_nonneg (by linarith)]
      linarith
    · have hp' : (z : ℝ) + 1 ≤ p := by exact_mod_cast (show z + 1 ≤ p by omega)
      apply (min_le_right _ _).trans
      rw [abs_of_nonpos (by linarith)]
      linarith
  apply h₂.trans
  apply le_mul_of_one_le_left (abs_nonneg _)
  exact one_le_pow₀ (by norm_num)

private theorem eulerDyadicError_finite_floor (K : ℕ) :
    ∃ c > (0 : ℝ), ∀ n ≤ K, ∀ p : ℤ, c ≤ eulerDyadicError n p := by
  induction K with
  | zero =>
    obtain ⟨c, hc, h⟩ := eulerDyadicError_floor 0
    exact ⟨c, hc, fun n hn => show ∀ p : ℤ, c ≤ eulerDyadicError n p from
      (Nat.eq_zero_of_le_zero hn).symm ▸ h⟩
  | succ K ih =>
    obtain ⟨c, hc, h⟩ := ih
    obtain ⟨d, hd, h'⟩ := eulerDyadicError_floor (K + 1)
    refine ⟨min c d, lt_min hc hd, ?_⟩
    intro n hn p
    rcases lt_or_eq_of_le hn with hn' | rfl
    · exact (min_le_left _ _).trans (h n (by omega) p)
    · exact (min_le_right _ _).trans (h' p)

private theorem eulerDyadicError_reduce (n : ℕ) (p : ℤ) :
    ∃ (m v : ℕ) (P : ℤ), n = m + v ∧ (m = 0 ∨ Odd P) ∧
      eulerDyadicError n p = (4 : ℝ) ^ v * eulerDyadicError m P := by
  induction n generalizing p with
  | zero => exact ⟨0, 0, p, rfl, Or.inl rfl, by simp⟩
  | succ n ih =>
    rcases Int.even_or_odd p with he | ho
    · obtain ⟨p', hp'⟩ := he
      obtain ⟨m, v, P, hm, hP, h⟩ := ih p'
      have heq : eulerDyadicError (n + 1) p = 4 * eulerDyadicError n p' := by
        unfold eulerDyadicError
        have hpR : (p : ℝ) = 2 * (p' : ℝ) := by push_cast [hp']; ring
        rw [hpR, pow_succ, show (2 : ℝ) ^ n * 2 * Real.exp 1 - 2 * (p' : ℝ) =
          2 * ((2 : ℝ) ^ n * Real.exp 1 - p') by ring, abs_mul, abs_of_pos (by norm_num)]
        ring
      refine ⟨m, v + 1, P, by omega, hP, ?_⟩
      rw [heq, h, pow_succ]
      ring
    · exact ⟨n + 1, 0, p, by simp, Or.inr ho, by simp⟩

/-- The lower limit of the scaled dyadic distance to Euler's number is at least three halves. -/
theorem euler_dyadic_liminf_ge_three_halves {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ p : ℤ,
      (3 : ℝ) / 2 - ε < (2 : ℝ) ^ n * |(2 : ℝ) ^ n * Real.exp 1 - (p : ℝ)| := by
  obtain ⟨K, hK, hodd⟩ := euler_odd_dyadic_liminf hε
  obtain ⟨c, hc, hfin⟩ := eulerDyadicError_finite_floor K
  obtain ⟨V, hV⟩ := pow_unbounded_of_one_lt (2 / c) (by norm_num : (1 : ℝ) < 4)
  refine eventually_atTop.mpr ⟨K + V, ?_⟩
  intro n hn p
  obtain ⟨m, v, P, hsum, hP, h⟩ := eulerDyadicError_reduce n p
  change _ < eulerDyadicError n p
  rw [h]
  by_cases hm : K ≤ m
  · have hO := hodd m hm P (hP.resolve_left (by omega))
    apply hO.trans_le
    apply le_mul_of_one_le_left (by positivity)
    exact one_le_pow₀ (by norm_num)
  · have hv : (4 : ℝ) ^ V ≤ 4 ^ v := pow_le_pow_right₀ (by norm_num) (by omega)
    have hf := hfin m (by omega) P
    have hbound := mul_le_mul hv hf hc.le (by positivity : 0 ≤ (4 : ℝ) ^ v)
    have hV' := (div_lt_iff₀ hc).mp hV
    linarith

private theorem floor_add_carry (u v : ℝ) :
    ∃ c : ℤ, (c = 0 ∨ c = 1) ∧ ⌊u + v⌋ = ⌊u⌋ + ⌊v⌋ + c := by
  let c := ⌊Int.fract u + Int.fract v⌋
  have h₀ : 0 ≤ c := Int.floor_nonneg.mpr (add_nonneg (Int.fract_nonneg _) (Int.fract_nonneg _))
  have h₂ : c < 2 := Int.floor_lt.mpr (by
    push_cast
    linarith [Int.fract_lt_one u, Int.fract_lt_one v])
  refine ⟨c, by omega, ?_⟩
  rw [show u + v = (Int.fract u + Int.fract v) + ((⌊u⌋ + ⌊v⌋ : ℤ) : ℝ) by
    simp only [Int.fract, Int.cast_add]; ring, Int.floor_add_intCast]
  exact add_comm _ _

private theorem floor_fract_mul (M : ℕ) (hM : 0 < M) (u : ℝ) :
    (⌊(M : ℝ) * Int.fract u⌋₊ : ℤ) = ⌊(M : ℝ) * u⌋ % (M : ℤ) := by
  have h₀ : 0 ≤ (M : ℝ) * Int.fract u := mul_nonneg (by positivity) (Int.fract_nonneg _)
  have h₁ : (M : ℝ) * Int.fract u < M :=
    mul_lt_of_lt_one_right (by positivity) (Int.fract_lt_one _)
  rw [Int.natCast_floor_eq_floor h₀]
  have hlo : 0 ≤ ⌊(M : ℝ) * Int.fract u⌋ := Int.floor_nonneg.mpr h₀
  have hhi : ⌊(M : ℝ) * Int.fract u⌋ < (M : ℤ) := Int.floor_lt.mpr (by simpa using h₁)
  conv_rhs =>
    rw [show (M : ℝ) * u = (M : ℝ) * Int.fract u + (((M : ℤ) * ⌊u⌋ : ℤ) : ℝ) by
      simp only [Int.fract, Int.cast_mul, Int.cast_natCast]; ring, Int.floor_add_intCast]
  rw [Int.add_mul_emod_self_left, Int.emod_eq_of_lt hlo hhi]

private theorem wordAt_add_carry {b : ℕ} (hb : 0 < b) (L : ℕ) (S R : ℝ) (k : ℕ) :
    ∃ c : ℕ, (c = 0 ∨ c = 1) ∧
      wordAt b L (S + R) k = (wordAt b L S k + wordAt b L R k + c) % b ^ L := by
  let M := b ^ L
  let F (x : ℝ) := (M : ℝ) * ((b : ℝ) ^ k * x)
  have hw (x : ℝ) : (wordAt b L x k : ℤ) = ⌊F x⌋ % (M : ℤ) := by
    unfold wordAt shift F M
    push_cast
    simpa only [Nat.cast_pow] using floor_fract_mul (b ^ L) (pow_pos hb _) ((b : ℝ) ^ k * x)
  obtain ⟨c, hc, h⟩ := floor_add_carry (F S) (F R)
  have hc₀ : 0 ≤ c := by omega
  refine ⟨c.toNat, by omega, ?_⟩
  have hf : F (S + R) = F S + F R := by simp only [F, mul_add]
  have hz : (wordAt b L (S + R) k : ℤ) =
      ((wordAt b L S k : ℤ) + (wordAt b L R k : ℤ) + (c.toNat : ℤ)) % (M : ℤ) := by
    rw [hw, hw, hw, Int.toNat_of_nonneg hc₀, hf, h]
    have hsum := Int.add_emod ⌊F S⌋ ⌊F R⌋ (M : ℤ)
    calc
      _ = ((⌊F S⌋ + ⌊F R⌋) % (M : ℤ) + c) % (M : ℤ) := by
        symm
        apply Int.emod_add_emod
      _ = _ := by rw [hsum, Int.emod_add_emod]
  exact_mod_cast hz

/-- Base-four word codes with every digit nonzero. -/
def base4ZeroFree : ℕ → Finset ℕ
  | 0 => {0}
  | L + 1 => (base4ZeroFree L ×ˢ Icc 1 3).image fun p => 4 * p.1 + p.2

/-- The union of zero-free words with their predecessors, reduced modulo the word radix. -/
def base4DecrementAugmented (L : ℕ) : Finset ℕ :=
  (range (4 ^ L)).filter fun w => w ∈ base4ZeroFree L ∨ (w + 1) % 4 ^ L ∈ base4ZeroFree L

private theorem mem_base4ZeroFree_succ (L w : ℕ) :
    w ∈ base4ZeroFree (L + 1) ↔ w / 4 ∈ base4ZeroFree L ∧ w % 4 ≠ 0 := by
  simp only [base4ZeroFree, mem_image, mem_product, mem_Icc, Prod.exists]
  constructor
  · rintro ⟨a, d, ⟨ha, h₁, h₃⟩, rfl⟩
    have he : (4 * a + d) / 4 = a := by omega
    exact ⟨he.symm ▸ ha, by omega⟩
  · rintro ⟨ha, hd⟩
    exact ⟨w / 4, w % 4, ⟨ha, by omega, by omega⟩, by omega⟩

private theorem base4ZeroFree_lt {L w : ℕ} (h : w ∈ base4ZeroFree L) : w < 4 ^ L := by
  induction L generalizing w with
  | zero => simpa [base4ZeroFree] using h
  | succ L ih =>
    have hi := ih ((mem_base4ZeroFree_succ L w).mp h).1
    rw [pow_succ]
    omega

private theorem base4ZeroFree_card (L : ℕ) : (base4ZeroFree L).card = 3 ^ L := by
  induction L with
  | zero => simp [base4ZeroFree]
  | succ L ih =>
    rw [base4ZeroFree, card_image_of_injOn, card_product, ih, pow_succ]
    · rw [show (Icc 1 3 : Finset ℕ).card = 3 by decide]
    · rintro ⟨a, d⟩ hp ⟨a', d'⟩ hp' he
      simp only [coe_product, Set.mem_prod, mem_coe, mem_Icc] at hp hp'
      simp only [Prod.mk.injEq] at ⊢
      dsimp at he
      omega

private theorem mem_base4DecrementAugmented_succ (L w : ℕ) :
    w ∈ base4DecrementAugmented (L + 1) ↔ w / 4 ∈ base4ZeroFree L := by
  simp only [base4DecrementAugmented, mem_filter, mem_range, pow_succ]
  constructor
  · rintro ⟨hw, hw' | hw'⟩
    · exact ((mem_base4ZeroFree_succ _ _).mp hw').1
    · obtain ⟨hp, hd⟩ := (mem_base4ZeroFree_succ _ _).mp hw'
      have hmod : (w + 1) % (4 ^ L * 4) % 4 = (w + 1) % 4 := by
        rw [Nat.mod_mod_of_dvd _ (dvd_mul_left 4 (4 ^ L))]
      rw [hmod] at hd
      have hn : w + 1 < 4 ^ L * 4 := by omega
      rw [Nat.mod_eq_of_lt hn] at hp
      convert hp using 1; omega
  · intro hp
    have hf := base4ZeroFree_lt hp
    have hw : w < 4 ^ L * 4 := by omega
    refine ⟨hw, ?_⟩
    by_cases hd : w % 4 = 0
    · right
      have hn : w + 1 < 4 ^ L * 4 := by omega
      rw [Nat.mod_eq_of_lt hn, mem_base4ZeroFree_succ]
      exact ⟨by convert hp using 1; omega, by omega⟩
    · exact Or.inl ((mem_base4ZeroFree_succ _ _).mpr ⟨hp, hd⟩)

/-- Freeing the last digit of a zero-free prefix gives the exact augmented cardinality. -/
theorem base4DecrementAugmented_card (L : ℕ) (hL : 1 ≤ L) :
    (base4DecrementAugmented L).card = 4 * 3 ^ (L - 1) := by
  obtain ⟨L, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show L ≠ 0 by omega)
  have he : base4DecrementAugmented (L + 1) =
      (base4ZeroFree L ×ˢ range 4).image (fun p => 4 * p.1 + p.2) := by
    ext w
    rw [mem_base4DecrementAugmented_succ]
    simp only [mem_image, mem_product, mem_range, Prod.exists]
    constructor
    · intro hw
      exact ⟨w / 4, w % 4, ⟨hw, by omega⟩, by omega⟩
    · rintro ⟨a, d, ⟨ha, hd⟩, rfl⟩
      convert ha using 1; omega
  rw [he, card_image_of_injOn, card_product, base4ZeroFree_card, card_range]
  · simp [mul_comm]
  · rintro ⟨a, d⟩ hp ⟨a', d'⟩ hp' he'
    simp only [coe_product, Set.mem_prod, mem_coe, mem_range] at hp hp'
    simp only [Prod.mk.injEq] at ⊢
    dsimp at he'
    omega

/-- The augmented set occupies twelve of the sixteen two-digit codes. -/
theorem base4DecrementAugmented_card_two : (base4DecrementAugmented 2).card = 12 := by
  rw [base4DecrementAugmented_card 2 (by decide)]
  decide

private theorem wordAt_append_digit {b : ℕ} (hb : 0 < b) (x : ℝ) (k L : ℕ) :
    wordAt b (L + 1) x k = b * wordAt b L x k + wordAt b 1 x (k + L) := by
  have hp := LambertDisjunctivity.wordAt_prefix hb x k L 1
  have hs := LambertDisjunctivity.wordAt_suffix hb x k L 1
  rw [pow_one] at hp hs
  rw [hp, hs]
  exact (Nat.mod_add_div (wordAt b (L + 1) x k) b).symm.trans (add_comm _ _)

private theorem wordAt_base4ZeroFree (x : ℝ) (k L : ℕ) :
    wordAt 4 L x k ∈ base4ZeroFree L ↔ ∀ j < L, wordAt 4 1 x (k + j) ≠ 0 := by
  induction L with
  | zero =>
    have hh := wordAt_lt (by decide : 1 ≤ 4) 0 x k
    simp only [pow_zero] at hh
    simp [base4ZeroFree, show wordAt 4 0 x k = 0 by omega]
  | succ L ih =>
    have hlast := wordAt_lt (by decide : 1 ≤ 4) 1 x (k + L)
    norm_num at hlast
    rw [mem_base4ZeroFree_succ, wordAt_append_digit (by decide : 0 < 4),
      show (4 * wordAt 4 L x k + wordAt 4 1 x (k + L)) / 4 = wordAt 4 L x k by omega,
      show (4 * wordAt 4 L x k + wordAt 4 1 x (k + L)) % 4 = wordAt 4 1 x (k + L) by omega,
      ih]
    constructor
    · rintro ⟨h, h'⟩ j hj
      rcases lt_or_eq_of_le (Nat.le_of_lt_succ hj) with hj' | rfl
      · exact h j hj'
      · exact h'
    · exact fun h => ⟨fun j hj => h j (by omega), h L (by omega)⟩

/-- A residue outside the augmented set forces a zero for either incoming carry. -/
theorem base4_carry_overlap (S R : ℝ) (k L : ℕ)
    (h : (wordAt 4 L S k + wordAt 4 L R k) % 4 ^ L ∉ base4DecrementAugmented L) :
    ∃ j < L, wordAt 4 1 (S + R) (k + j) = 0 := by
  by_contra! hz
  have hf := (wordAt_base4ZeroFree (S + R) k L).mpr hz
  obtain ⟨c, hc, he⟩ := wordAt_add_carry (by decide : 0 < 4) L S R k
  apply h
  refine mem_filter.mpr ⟨mem_range.mpr (Nat.mod_lt _ (by positivity)), ?_⟩
  rcases hc with rfl | rfl
  · exact Or.inl (by simpa [he] using hf)
  · exact Or.inr (by simpa [he, Nat.mod_add_mod] using hf)

/-- If the sum of the two-digit base-4 words lies below four modulo 16, then the sum
carries a base-4 zero at shift `k` or `k + 1`. -/
theorem base4_protected_shift_forces_zero (S R : ℝ) (k : ℕ)
    (h : (wordAt 4 2 S k + wordAt 4 2 R k) % 16 < 4) :
    wordAt 4 1 (S + R) k = 0 ∨ wordAt 4 1 (S + R) (k + 1) = 0 := by
  have hn : (wordAt 4 2 S k + wordAt 4 2 R k) % 4 ^ 2 ∉ base4DecrementAugmented 2 := by
    rw [mem_base4DecrementAugmented_succ, show
      (wordAt 4 2 S k + wordAt 4 2 R k) % 4 ^ 2 / 4 = 0 by omega]
    decide
  obtain ⟨j, hj, he⟩ := base4_carry_overlap S R k 2 hn
  interval_cases j
  · exact Or.inl (by simpa only [add_zero] using he)
  · exact Or.inr he

/-- A zero followed by a nonzero digit detects a protected shift in the summands. -/
theorem base4_zero_run_end_is_protected (S R : ℝ) (k : ℕ)
    (h₀ : wordAt 4 1 (S + R) k = 0) (h₁ : wordAt 4 1 (S + R) (k + 1) ≠ 0) :
    (wordAt 4 2 S k + wordAt 4 2 R k) % 16 < 4 := by
  have hw := wordAt_append_digit (by decide : 0 < 4) (S + R) k 1
  have hb := wordAt_lt (by decide : 1 ≤ 4) 1 (S + R) (k + 1)
  obtain ⟨c, hc, he⟩ := wordAt_add_carry (by decide : 0 < 4) 2 S R k
  change wordAt 4 2 (S + R) k = 4 * wordAt 4 1 (S + R) k + wordAt 4 1 (S + R) (k + 1) at hw
  rw [h₀, mul_zero, zero_add] at hw
  norm_num at hb he
  rcases hc with rfl | rfl
  · simp only [add_zero] at he
    omega
  · rw [← Nat.mod_add_mod] at he
    omega

private theorem wordAt_eq_zero_of_zero_digits {b : ℕ} (hb : 0 < b) (x : ℝ) (k L : ℕ)
    (h : ∀ j < L, wordAt b 1 x (k + j) = 0) : wordAt b L x k = 0 := by
  induction L with
  | zero =>
    have hh := wordAt_lt hb 0 x k
    simpa using hh
  | succ L ih =>
    rw [wordAt_append_digit hb, ih (fun j hj => h j (by omega)), h L (by omega)]
    simp

private theorem binary_word_of_all_ones (x : ℝ) (k L : ℕ)
    (h : ∀ j < L, wordAt 2 1 x (k + j) = 1) :
    wordAt 2 L x k + 1 = 2 ^ L := by
  induction L with
  | zero =>
    have h₀ := wordAt_lt (by decide : 1 ≤ 2) 0 x k
    simp only [pow_zero] at h₀ ⊢
    omega
  | succ L ih =>
    have hl := ih fun j hj => h j (by omega)
    rw [wordAt_append_digit (by decide : 0 < 2), h L (by omega), pow_succ]
    omega

/-- A run of length at least the shift index is impossible at every sufficiently late shift. -/
theorem euler_binary_run_eventually_lt_index : ∀ᶠ n : ℕ in atTop,
    ∃ j < n, wordAt 2 1 (Real.exp 1) (n + j) ≠ wordAt 2 1 (Real.exp 1) n := by
  filter_upwards [euler_dyadic_liminf_ge_three_halves (show (0 : ℝ) < 1 / 4 by norm_num)] with n hn
  by_contra! h
  let Q := (2 : ℝ) ^ n
  let x := Q * Real.exp 1
  let z := ⌊x⌋
  have hQ : 0 < Q := by dsimp [Q]; positivity
  have hX : shift 2 (Real.exp 1) n = x - (z : ℝ) := by
    simp only [shift, Int.fract, x, Q, z, Nat.cast_ofNat]
  have h₀ : (z : ℝ) ≤ x := Int.floor_le x
  have h₁ : x < (z : ℝ) + 1 := Int.lt_floor_add_one x
  have hb := wordAt_lt (by decide : 1 ≤ 2) 1 (Real.exp 1) n
  have hc : wordAt 2 1 (Real.exp 1) n = 0 ∨ wordAt 2 1 (Real.exp 1) n = 1 := by
    norm_num at hb
    omega
  have hgreedy : (wordAt 2 n (Real.exp 1) n : ℝ) ≤ Q * (x - (z : ℝ)) ∧
      Q * (x - (z : ℝ)) < (wordAt 2 n (Real.exp 1) n : ℝ) + 1 := by
    have ht : 0 ≤ Q * (x - (z : ℝ)) := mul_nonneg hQ.le (sub_nonneg.mpr h₀)
    apply (Nat.floor_eq_iff ht).mp
    unfold wordAt
    rw [hX]
    norm_num [Q]
  rcases hc with hc | hc
  · have hw := wordAt_eq_zero_of_zero_digits (by decide : 0 < 2) (Real.exp 1) n n
      (fun j hj => (h j hj).trans hc)
    have hf := hgreedy.2
    rw [hw, Nat.cast_zero, zero_add] at hf
    have hbad := hn z
    change (3 : ℝ) / 2 - 1 / 4 < Q * |x - (z : ℝ)| at hbad
    rw [abs_of_nonneg (sub_nonneg.mpr h₀)] at hbad
    linarith
  · have hw := binary_word_of_all_ones (Real.exp 1) n n (fun j hj => (h j hj).trans hc)
    have hwR : (wordAt 2 n (Real.exp 1) n : ℝ) + 1 = Q := by
      dsimp [Q]
      exact_mod_cast hw
    have hbad := hn (z + 1)
    change (3 : ℝ) / 2 - 1 / 4 < Q * |x - ((z + 1 : ℤ) : ℝ)| at hbad
    push_cast at hbad
    rw [abs_of_nonpos (by linarith)] at hbad
    linarith only [hbad, hgreedy.1, hwR, show Q * -(x - ((z : ℝ) + 1)) = Q - Q * (x - z) by ring]

private theorem base4_not_eventually_zero {x : ℝ} (hx : Irrational x) (k : ℕ) :
    ∃ m ≥ k, wordAt 4 1 x m ≠ 0 := by
  by_contra! h
  have hs : 0 < shift 4 x k := by
    apply lt_of_le_of_ne (Int.fract_nonneg _)
    intro he
    have hq : ((4 : ℝ) ^ k * x) = (⌊(4 : ℝ) ^ k * x⌋ : ℤ) := by
      change 0 = Int.fract ((4 : ℝ) ^ k * x) at he
      rw [Int.fract] at he
      linarith
    apply hx.ne_rat (⌊(4 : ℝ) ^ k * x⌋ / (4 : ℚ) ^ k)
    push_cast
    rw [eq_div_iff (by positivity)]
    simpa [mul_comm] using hq
  obtain ⟨L, hL⟩ := pow_unbounded_of_one_lt (1 / shift 4 x k) (by norm_num : (1 : ℝ) < 4)
  have hw := wordAt_eq_zero_of_zero_digits (by decide : 0 < 4) x k L (fun j _ => h _ (by omega))
  unfold wordAt at hw
  have ht : 1 ≤ (4 : ℝ) ^ L * shift 4 x k := by
    have := (div_lt_iff₀ hs).mp hL
    linarith
  change ⌊(4 : ℝ) ^ L * shift 4 x k⌋₊ = 0 at hw
  have hf : 1 ≤ ⌊(4 : ℝ) ^ L * shift 4 x k⌋₊ := Nat.le_floor (by simpa only [Nat.cast_one] using ht)
  omega

/-- For irrational sums, infinitely many protected shifts and infinitely many zeros are equivalent. -/
theorem base4_frequently_protected_iff_zero (S R : ℝ) (hx : Irrational (S + R)) :
    (∀ K : ℕ, ∃ k ≥ K, (wordAt 4 2 S k + wordAt 4 2 R k) % 16 < 4) ↔
      (∀ K : ℕ, ∃ k ≥ K, wordAt 4 1 (S + R) k = 0) := by
  constructor
  · intro h K
    obtain ⟨k, hk, hp⟩ := h K
    rcases base4_protected_shift_forces_zero S R k hp with hz | hz
    · exact ⟨k, hk, hz⟩
    · exact ⟨k + 1, by omega, hz⟩
  · intro h K
    obtain ⟨k, hk, hz⟩ := h K
    let P (m : ℕ) := k ≤ m ∧ wordAt 4 1 (S + R) m ≠ 0
    have hp : ∃ m, P m := base4_not_eventually_zero hx k
    have hmin := Nat.find_spec hp
    change k ≤ Nat.find hp ∧ wordAt 4 1 (S + R) (Nat.find hp) ≠ 0 at hmin
    have hlt : k < Nat.find hp := by
      apply lt_of_le_of_ne hmin.1
      rintro he
      exact hmin.2 (he ▸ hz)
    refine ⟨Nat.find hp - 1, by omega, base4_zero_run_end_is_protected S R _ ?_ ?_⟩
    · by_contra hh
      exact Nat.find_min hp (by omega : Nat.find hp - 1 < Nat.find hp) ⟨by omega, hh⟩
    · rw [show Nat.find hp - 1 + 1 = Nat.find hp by omega]
      exact hmin.2

/-- Indicator of a change between two consecutive greedy binary digits. -/
def binaryTransition (x : ℝ) (n : ℕ) : ℕ :=
  if wordAt 2 1 x n ≠ wordAt 2 1 x (n + 1) then 1 else 0

/-- Number of changes between consecutive binary digits at starts below `N`. -/
def binaryTransitions (x : ℝ) (N : ℕ) : ℕ := ∑ n ∈ range N, binaryTransition x n

private theorem binaryTransition_eq_word (x : ℝ) (n : ℕ) :
    binaryTransition x n = if wordAt 2 2 x n = 1 ∨ wordAt 2 2 x n = 2 then 1 else 0 := by
  have h₀ := wordAt_lt (by decide : 1 ≤ 2) 1 x n
  have h₁ := wordAt_lt (by decide : 1 ≤ 2) 1 x (n + 1)
  have hw := wordAt_append_digit (by decide : 0 < 2) x n 1
  change wordAt 2 2 x n = 2 * wordAt 2 1 x n + wordAt 2 1 x (n + 1) at hw
  unfold binaryTransition
  norm_num at h₀ h₁
  split_ifs <;> omega

private def pairBin (x : ℝ) (n : ℕ) : ℕ := ⌊12 * shift 2 x n⌋₊

private theorem pairBin_eq (x : ℝ) (n : ℕ) :
    (pairBin x n : ℤ) = ⌊12 * ((2 : ℝ) ^ n * x)⌋ % 12 := by
  exact floor_fract_mul 12 (by decide) _

private theorem pairBin_lt (x : ℝ) (n : ℕ) : pairBin x n < 12 := by
  have hp := Int.emod_lt_of_pos ⌊12 * ((2 : ℝ) ^ n * x)⌋ (by decide : (0 : ℤ) < 12)
  rw [← pairBin_eq] at hp
  omega

private theorem pairBin_succ (x : ℝ) (n : ℕ) :
    ∃ d : Fin 2, pairBin x (n + 1) = (2 * pairBin x n + d.val) % 12 := by
  let t := 12 * ((2 : ℝ) ^ n * x)
  obtain ⟨c, hc, he⟩ := floor_add_carry t t
  have ht : 12 * ((2 : ℝ) ^ (n + 1) * x) = t + t := by dsimp [t]; rw [pow_succ]; ring
  have hz : (pairBin x (n + 1) : ℤ) = (2 * (pairBin x n : ℤ) + c) % 12 := by
    rw [pairBin_eq, pairBin_eq, ht, he]
    change (⌊t⌋ + ⌊t⌋ + c) % 12 = (2 * (⌊t⌋ % 12) + c) % 12
    omega
  rcases hc with rfl | rfl
  · exact ⟨0, by exact_mod_cast hz⟩
  · exact ⟨1, by exact_mod_cast hz⟩

private theorem pairPow_mod (n : ℕ) : 2 ^ n % 3 = n % 2 + 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [pow_succ, Nat.mul_mod, ih]
    have h : n % 2 = 0 ∨ n % 2 = 1 := by omega
    rcases h with h | h <;> rw [h] <;> norm_num <;> omega

private theorem pairBin_translate (x : ℝ) (n : ℕ) :
    pairBin (x + 1 / 3) n = (pairBin x n + 4 * (n % 2 + 1)) % 12 := by
  have he : 12 * ((2 : ℝ) ^ n * (x + 1 / 3)) =
      12 * ((2 : ℝ) ^ n * x) + (((4 * 2 ^ n : ℕ) : ℤ) : ℝ) := by push_cast; ring
  have hz : (pairBin (x + 1 / 3) n : ℤ) =
      ((pairBin x n : ℤ) + (4 * (n % 2 + 1) : ℕ)) % 12 := by
    rw [pairBin_eq, pairBin_eq, he, Int.floor_add_intCast]
    have hp : (2 : ℤ) ^ n % 3 = (n % 2 + 1 : ℕ) := by exact_mod_cast pairPow_mod n
    push_cast
    push_cast at hp
    omega
  exact_mod_cast hz

private def pairWeight (j : ℕ) : ℕ := if 3 ≤ j ∧ j < 9 then 1 else 0

private theorem binaryTransition_eq_bin (x : ℝ) (n : ℕ) :
    binaryTransition x n = pairWeight (pairBin x n) := by
  have he : wordAt 2 2 x n = pairBin x n / 3 := by
    unfold wordAt pairBin
    rw [← Nat.floor_div_natCast]
    norm_num
    ring_nf
  rw [binaryTransition_eq_word, he, pairWeight]
  split_ifs <;> omega

private def pairPotential (j p : ℕ) : ℕ :=
  if (p = 0 ∧ (j < 2 ∨ 8 ≤ j)) ∨ (p = 1 ∧ (j < 4 ∨ 10 ≤ j)) then 1 else 0

private def pairPotentialReverse (j p : ℕ) : ℕ :=
  pairPotential ((j + 4 * (p + 1)) % 12) (1 - p)

private theorem pairEdge : ∀ (j : Fin 12) (p d : Fin 2),
    let l := (2 * j.val + d.val) % 12
    let w := pairWeight j.val
    let v := pairWeight ((j.val + 4 * (p.val + 1)) % 12)
    1 + pairPotential l (1 - p.val) ≤ 2 * w + v + pairPotential j.val p.val ∧
      1 + pairPotentialReverse l (1 - p.val) ≤ w + 2 * v + pairPotentialReverse j.val p.val := by
  decide

/-- The two directed transition bounds and their sum, with one unit of endpoint loss per direction. -/
theorem binary_pair_transition_coboundary (x : ℝ) (N : ℕ) :
    N ≤ 2 * binaryTransitions x N + binaryTransitions (x + 1 / 3) N + 1 ∧
    N ≤ binaryTransitions x N + 2 * binaryTransitions (x + 1 / 3) N + 1 ∧
    2 * N ≤ 3 * (binaryTransitions x N + binaryTransitions (x + 1 / 3) N) + 2 := by
  let U (n : ℕ) := pairPotential (pairBin x n) (n % 2)
  let V (n : ℕ) := pairPotentialReverse (pairBin x n) (n % 2)
  have hedge (n : ℕ) :
      1 + U (n + 1) ≤ 2 * binaryTransition x n + binaryTransition (x + 1 / 3) n + U n ∧
      1 + V (n + 1) ≤ binaryTransition x n + 2 * binaryTransition (x + 1 / 3) n + V n := by
    obtain ⟨d, hd⟩ := pairBin_succ x n
    have hpar : (n + 1) % 2 = 1 - n % 2 := by omega
    simp only [U, V, binaryTransition_eq_bin, pairBin_translate, hd, hpar]
    exact pairEdge ⟨pairBin x n, pairBin_lt x n⟩ ⟨n % 2, by omega⟩ d
  have ht (n : ℕ) :
      n + U n ≤ 2 * binaryTransitions x n + binaryTransitions (x + 1 / 3) n + U 0 ∧
      n + V n ≤ binaryTransitions x n + 2 * binaryTransitions (x + 1 / 3) n + V 0 := by
    induction n with
    | zero => simp [binaryTransitions]
    | succ n ih =>
      have hh := hedge n
      simp only [binaryTransitions] at ih
      simp only [binaryTransitions, sum_range_succ]
      omega
  have hU : U 0 ≤ 1 := by
    simp only [U, pairPotential]
    split <;> omega
  have hV : V 0 ≤ 1 := by
    simp only [V, pairPotentialReverse, pairPotential]
    split <;> omega
  have h := ht N
  omega

private theorem sum_affine_mod (m a z : ℕ) (hm : 0 < m) (ha : m.Coprime a) (f : ℕ → ℕ) :
    (∑ k ∈ range m, f ((z + a * k) % m)) = ∑ k ∈ range m, f k := by
  let g (k : ℕ) := (z + a * k) % m
  have cancel {i j : ℕ} (hij : i ≤ j) (hj : j < m) (h : a * i ≡ a * j [MOD m]) : i = j := by
    have hdiv : m ∣ a * (j - i) := by
      have hh := h.dvd
      rw [← Int.natCast_sub (Nat.mul_le_mul_left a hij), ← Nat.mul_sub_left_distrib] at hh
      exact_mod_cast hh
    have hh : m ∣ j - i := ha.dvd_of_dvd_mul_left hdiv
    have hz := Nat.eq_zero_of_dvd_of_lt hh (by omega)
    omega
  have hi : Set.InjOn g (range m : Set ℕ) := by
    intro i hi j hj he
    have hi' := mem_range.mp (mem_coe.mp hi)
    have hj' := mem_range.mp (mem_coe.mp hj)
    have hc : a * i ≡ a * j [MOD m] := Nat.ModEq.add_left_cancel' z he
    rcases le_total i j with hh | hh
    · exact cancel hh hj' hc
    · exact (cancel hh hi' hc.symm).symm
  have himg : (range m).image g = range m :=
    eq_of_subset_of_card_le (by
      rintro k hk
      obtain ⟨j, _, rfl⟩ := mem_image.mp hk
      exact mem_range.mpr (Nat.mod_lt _ hm)) (by rw [card_image_of_injOn hi])
  exact (sum_image hi).symm.trans (congrArg (fun s : Finset ℕ => ∑ k ∈ s, f k) himg)

private theorem shift_coprime_grid (b m : ℕ) (hm : 0 < m) (x : ℝ) (n k : ℕ) :
    let u := (b : ℝ) ^ n * ((m : ℝ) * x)
    let z := (⌊u⌋ % (m : ℤ)).toNat
    shift b (x + (k : ℝ) / m) n =
      ((((z + b ^ n * k) % m : ℕ) : ℝ) + Int.fract u) / m := by
  dsimp only
  let u := (b : ℝ) ^ n * ((m : ℝ) * x)
  let z := (⌊u⌋ % (m : ℤ)).toNat
  let s := ⌊u⌋ + ((b ^ n * k : ℕ) : ℤ)
  have hmZ : (0 : ℤ) < m := by exact_mod_cast hm
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hz : (z : ℤ) = ⌊u⌋ % (m : ℤ) := Int.toNat_of_nonneg (Int.emod_nonneg _ hmZ.ne')
  have hres : (((z + b ^ n * k) % m : ℕ) : ℤ) = s % (m : ℤ) := by
    push_cast
    rw [hz, Int.emod_add_emod]
    simp only [s, Nat.cast_mul, Nat.cast_pow]
  have hs : (s : ℝ) = (s % (m : ℤ) : ℤ) + (m : ℝ) * (s / (m : ℤ) : ℤ) := by
    exact_mod_cast (Int.emod_add_mul_ediv s (m : ℤ)).symm
  have ht : (b : ℝ) ^ n * (x + (k : ℝ) / m) =
      ((s % (m : ℤ) : ℤ) + Int.fract u) / m + (s / (m : ℤ) : ℤ) := by
    apply (mul_right_cancel₀ hmR.ne')
    rw [add_mul, div_mul_cancel₀ _ hmR.ne']
    have hu : (s : ℝ) + Int.fract u = u + (b : ℝ) ^ n * k := by
      dsimp only [s, Int.fract]
      push_cast
      ring
    have he : (b : ℝ) ^ n * (x + (k : ℝ) / m) * m = u + (b : ℝ) ^ n * k := by
      unfold u
      field_simp
    rw [he, ← hu, hs]
    ring
  change Int.fract ((b : ℝ) ^ n * (x + (k : ℝ) / m)) =
      ((((z + b ^ n * k) % m : ℕ) : ℝ) + Int.fract u) / m
  rw [ht, Int.fract_add_intCast, Int.fract_eq_self.mpr]
  · apply congrArg (fun v : ℝ => (v + Int.fract u) / m)
    simpa only [Int.cast_natCast] using congrArg (Int.cast : ℤ → ℝ) hres.symm
  · have h₀ : (0 : ℝ) ≤ (s % (m : ℤ) : ℤ) := by exact_mod_cast Int.emod_nonneg s hmZ.ne'
    have h₁ : ((s % (m : ℤ) : ℤ) : ℝ) + 1 ≤ m := by
      exact_mod_cast (Int.emod_lt_of_pos s hmZ : _)
    exact ⟨div_nonneg (add_nonneg h₀ (Int.fract_nonneg _)) hmR.le,
      (div_lt_one hmR).mpr (by linarith [Int.fract_lt_one u])⟩

private theorem gridFloor_nonneg (M m j : ℕ) {w : ℝ} (hw : 0 ≤ w) :
    ⌊(M : ℝ) * (((j : ℝ) + w) / m)⌋₊ = (M * j + ⌊(M : ℝ) * w⌋₊) / m := by
  rw [show (M : ℝ) * ((j + w) / m) = (((M * j : ℕ) : ℝ) + (M : ℝ) * w) / m by push_cast; ring]
  rw [Nat.floor_div_natCast, add_comm ((M * j : ℕ) : ℝ),
    Nat.floor_add_natCast (by positivity : 0 ≤ (M : ℝ) * w), add_comm ⌊(M : ℝ) * w⌋₊]

private theorem grid_count (M m W e : ℕ) (hM : 0 < M) (hm : 0 < m) (hW : W < M) (he : e < M) :
    (∑ a ∈ range m, if (M * a + e) / m = W then 1 else 0) =
      ∑ j ∈ range m, if (m * W + j) % M = e then 1 else 0 := by
  rw [← card_filter, ← card_filter]
  have div_eq (a : ℕ) : (M * a + e) / m = W ↔
      m * W ≤ M * a + e ∧ M * a + e < m * W + m := by
    rw [le_antisymm_iff, ← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hm, Nat.le_div_iff_mul_le hm]
    rw [Nat.succ_mul, mul_comm W m, and_comm]
  have hq (j : ℕ) (hj : j < m) : (m * W + j) / M < m := by
    rw [Nat.div_lt_iff_lt_mul hM]
    have h := Nat.mul_le_mul_left m (Nat.succ_le_of_lt hW)
    rw [Nat.mul_succ] at h
    omega
  refine card_bij' (fun a _ => M * a + e - m * W)
    (fun j _ => (m * W + j) / M) ?_ ?_ ?_ ?_
  · intro a ha
    obtain ⟨_, ha⟩ := mem_filter.mp ha
    obtain ⟨hl, hu⟩ := (div_eq a).mp ha
    refine mem_filter.mpr ⟨mem_range.mpr (by omega), ?_⟩
    rw [show m * W + (M * a + e - m * W) = M * a + e by omega,
      add_comm, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt he]
  · intro j hj
    obtain ⟨hj, hh⟩ := mem_filter.mp hj
    have h := Nat.mod_add_div (m * W + j) M
    rw [hh] at h
    exact mem_filter.mpr ⟨mem_range.mpr (hq j (mem_range.mp hj)), (div_eq _).mpr (by
      have hj' := mem_range.mp hj
      omega)⟩
  · intro a ha
    have hl := ((div_eq a).mp (mem_filter.mp ha).2).1
    rw [show m * W + (M * a + e - m * W) = M * a + e by omega,
      add_comm, Nat.add_mul_div_left _ _ hM, Nat.div_eq_of_lt he, zero_add]
  · intro j hj
    have h := Nat.mod_add_div (m * W + j) M
    rw [(mem_filter.mp hj).2] at h
    omega

private theorem sum_residue_blocks (M m z e : ℕ) (hM : 0 < M) (he : e < M) :
    (∑ j ∈ range m, if (z + j) % M = e then 1 else 0) =
      m / M + ∑ j ∈ range (m % M), if (z + j) % M = e then 1 else 0 := by
  let f (j : ℕ) : ℕ := if (z + j) % M = e then 1 else 0
  have hperiod (q j : ℕ) : f (M * q + j) = f j := by
    unfold f
    rw [show z + (M * q + j) = z + j + M * q by ac_rfl, Nat.add_mul_mod_self_left]
  have hsum : ∑ j ∈ range M, f j = 1 := by
    have h := sum_affine_mod M 1 z hM (Nat.coprime_one_right M) (fun j => if j = e then 1 else 0)
    simpa only [one_mul, sum_ite_eq', mem_range.mpr he, ite_true, f] using h
  have hblocks (q : ℕ) : ∑ j ∈ range (M * q), f j = q := by
    induction q with
    | zero => simp
    | succ q ih => rw [Nat.mul_succ, sum_range_add, ih]; simp only [hperiod, hsum]
  change ∑ j ∈ range m, f j = _
  conv_lhs => rw [← Nat.mod_add_div m M, add_comm, sum_range_add]
  rw [hblocks]
  simp only [hperiod, f]

/-- Pointwise partition of overlapping greedy word occurrences across the coprime translate grid. -/
private theorem coprime_word_partition_at {b L m W : ℕ} (hb : 2 ≤ b) (hm : 0 < m)
    (hc : Nat.Coprime m b) (hW : W < b ^ L) (x : ℝ) (n : ℕ) :
    (∑ k ∈ range m, if wordAt b L (x + (k : ℝ) / m) n = W then 1 else 0) =
      m / b ^ L + ∑ j ∈ range (m % b ^ L),
        if wordAt b L ((m : ℝ) * x) n = (m * W + j) % b ^ L then 1 else 0 := by
  let M := b ^ L
  let u := (b : ℝ) ^ n * ((m : ℝ) * x)
  let z := (⌊u⌋ % (m : ℤ)).toNat
  let e := wordAt b L ((m : ℝ) * x) n
  let f (a : ℕ) : ℕ := if (M * a + e) / m = W then 1 else 0
  have hM : 0 < M := pow_pos (by omega : 0 < b) L
  have he : e < M := wordAt_lt (by omega) _ _ _
  have hgrid (k : ℕ) : wordAt b L (x + (k : ℝ) / m) n =
      (M * ((z + b ^ n * k) % m) + e) / m := by
    change ⌊(b : ℝ) ^ L * shift b (x + (k : ℝ) / m) n⌋₊ =
      (M * ((z + b ^ n * k) % m) + e) / m
    rw [shift_coprime_grid b m hm]
    have h := gridFloor_nonneg M m ((z + b ^ n * k) % m) (Int.fract_nonneg u)
    simpa only [M, Nat.cast_pow, e, z, u, wordAt, shift] using h
  simp only [hgrid]
  change (∑ k ∈ range m, f ((z + b ^ n * k) % m)) = _
  rw [sum_affine_mod m _ z hm (hc.pow_right n), show
    (∑ k ∈ range m, f k) = ∑ j ∈ range m, if (m * W + j) % M = e then 1 else 0
      from grid_count M m W e hM hm hW he, sum_residue_blocks M m (m * W) e hM he]
  simp only [e, M, eq_comm]

/-- Exact prefix conservation for overlapping words across every coprime translate grid. -/
theorem coprime_overlapping_word_partition {b L m W : ℕ} (hb : 2 ≤ b) (hm : 0 < m)
    (hc : Nat.Coprime m b) (hW : W < b ^ L) (x : ℝ) (N : ℕ) :
    (∑ k ∈ range m, wordCount b L (x + (k : ℝ) / m) W N) =
      (m / b ^ L) * N + ∑ j ∈ range (m % b ^ L),
        wordCount b L ((m : ℝ) * x) ((m * W + j) % b ^ L) N := by
  have hcount (y : ℝ) (v : ℕ) :
      wordCount b L y v N = ∑ n ∈ range N, if wordAt b L y n = v then 1 else 0 :=
    card_filter _ _
  simp only [hcount]
  rw [sum_comm, sum_comm (s := range (m % b ^ L))]
  simp_rw [coprime_word_partition_at hb hm hc hW x, sum_add_distrib, sum_const, card_range, smul_eq_mul]
  rw [mul_comm N]

private theorem radix_dvd_word_radix (b L : ℕ) (hL : 1 ≤ L) : b ∣ b ^ L := by
  obtain ⟨L, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show L ≠ 0 by omega)
  rw [pow_succ]
  exact dvd_mul_left _ _

private theorem wordCount_sum (b L : ℕ) (hb : 1 ≤ b) (x : ℝ) (N : ℕ) :
    (∑ w ∈ range (b ^ L), wordCount b L x w N) = N := by
  have hc (w : ℕ) :
      wordCount b L x w N = ∑ n ∈ range N, if wordAt b L x n = w then 1 else 0 := card_filter _ _
  simp only [hc]
  rw [sum_comm]
  simp [wordAt_lt hb]

/-- For one extra translate past a full word grid, the excess is the same word in the multiple. -/
theorem overlapping_word_partition_plus_one {b L W : ℕ} (hb : 2 ≤ b) (hL : 1 ≤ L)
    (hW : W < b ^ L) (q : ℕ) (x : ℝ) (N : ℕ) :
    let m := q * b ^ L + 1
    (∑ k ∈ range m, wordCount b L (x + (k : ℝ) / m) W N) =
      q * N + wordCount b L ((m : ℝ) * x) W N := by
  dsimp only
  let M := b ^ L
  let m := q * M + 1
  have hM : 2 ≤ M := by
    dsimp [M]
    exact hb.trans (Nat.le_self_pow (by omega) _)
  have hdiv : b ∣ q * M := dvd_mul_of_dvd_right (radix_dvd_word_radix b L hL) q
  have hcop : m.Coprime b := by
    have hg : m.gcd b ∣ q * M := (Nat.gcd_dvd_right _ _).trans hdiv
    have hh := Nat.dvd_sub (Nat.gcd_dvd_left m b) hg
    change (q * M + 1).gcd b ∣ (q * M + 1) - q * M at hh
    simpa [Nat.Coprime, m, Nat.dvd_one] using hh
  have h := coprime_overlapping_word_partition (m := m) hb (by dsimp [m]; omega) hcop hW x N
  have hq : m / M = q := by
    rw [show m = 1 + M * q by dsimp [m]; ac_rfl, Nat.add_mul_div_left _ _ (by omega),
      Nat.div_eq_of_lt (show 1 < M by omega), zero_add]
  have hr : m % M = 1 := by
    rw [show m = 1 + M * q by dsimp [m]; ac_rfl, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]
  have hw : (m * W) % M = W := by
    rw [show m * W = W + M * (q * W) by dsimp [m]; ring, Nat.add_mul_mod_self_left,
      Nat.mod_eq_of_lt hW]
  change (∑ k ∈ range m, wordCount b L (x + (k : ℝ) / m) W N) = _
  rw [h]
  change m / M * N + (∑ j ∈ range (m % M), wordCount b L ((m : ℝ) * x) ((m * W + j) % M) N) =
    q * N + wordCount b L ((m : ℝ) * x) W N
  simp only [hq, hr, sum_range_one, add_zero, hw]

/-- The plus-one translate grid alone supplies at least one hit per start on average. -/
theorem overlapping_word_partition_translate_lower {b L W : ℕ} (hb : 2 ≤ b) (hL : 1 ≤ L)
    (hW : W < b ^ L) (x : ℝ) (N : ℕ) :
    N ≤ ∑ k ∈ range (b ^ L + 1), wordCount b L (x + (k : ℝ) / (b ^ L + 1 : ℕ)) W N := by
  have h := overlapping_word_partition_plus_one hb hL hW 1 x N
  simp only [one_mul, Nat.cast_add, Nat.cast_one] at h ⊢
  omega

/-- Removing one translate from a full word grid leaves the complementary word as the correction. -/
theorem overlapping_word_partition_minus_one {b L W q : ℕ} (hb : 2 ≤ b) (hL : 1 ≤ L)
    (hW : W < b ^ L) (hq : 0 < q) (x : ℝ) (N : ℕ) :
    let m := q * b ^ L - 1
    (∑ k ∈ range m, wordCount b L (x + (k : ℝ) / m) W N) +
      wordCount b L ((m : ℝ) * x) (b ^ L - 1 - W) N = q * N := by
  dsimp only
  let M := b ^ L
  let m := q * M - 1
  have hM : 2 ≤ M := hb.trans (Nat.le_self_pow (by omega) _)
  have hp : 2 ≤ q * M := hM.trans (Nat.le_mul_of_pos_left _ hq)
  have hm : 0 < m := by dsimp [m]; omega
  have hadd : m + 1 = q * M := by dsimp [m]; omega
  have hcop : m.Coprime b := by
    have hd : b ∣ q * M := dvd_mul_of_dvd_right (radix_dvd_word_radix b L hL) q
    have hg : m.gcd b ∣ m + 1 := hadd ▸ (Nat.gcd_dvd_right m b).trans hd
    have hh := Nat.dvd_sub hg (Nat.gcd_dvd_left m b)
    simpa [Nat.Coprime, Nat.dvd_one] using hh
  have hdecomp : m = (M - 1) + M * (q - 1) := by
    obtain ⟨q, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hq.ne'
    simp only [m, Nat.succ_mul, Nat.succ_sub_one]
    rw [mul_comm M q]
    omega
  have hquot : m / M = q - 1 := by
    rw [hdecomp, Nat.add_mul_div_left _ _ (by omega), Nat.div_eq_of_lt (by omega), zero_add]
  have hrem : m % M = M - 1 := by
    rw [hdecomp, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]
  let f (j : ℕ) := wordCount b L ((m : ℝ) * x) ((m * W + j) % M) N
  have hfull : ∑ j ∈ range M, f j = N := by
    have he := sum_affine_mod M 1 (m * W) (by omega) (Nat.coprime_one_right M)
      (fun w => wordCount b L ((m : ℝ) * x) w N)
    exact (by simpa only [f, one_mul] using he :
      (∑ j ∈ range M, f j) = ∑ w ∈ range M, wordCount b L ((m : ℝ) * x) w N).trans
      (wordCount_sum b L (by omega) ((m : ℝ) * x) N)
  have hlast : f (M - 1) = wordCount b L ((m : ℝ) * x) (M - 1 - W) N := by
    have he := congrArg (fun v : ℕ => v * W) hadd
    simp only [Nat.add_mul, Nat.one_mul, Nat.mul_assoc] at he
    have hz : m * W + (M - 1) = (M - 1 - W) + M * (q * W) := by
      have hh : W ≤ M - 1 := by omega
      rw [show M * (q * W) = q * (M * W) by ac_rfl]
      omega
    unfold f
    rw [hz, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]
  conv_lhs => rw [coprime_overlapping_word_partition hb hm hcop hW]
  change m / M * N + (∑ j ∈ range (m % M), f j) +
    wordCount b L ((m : ℝ) * x) (M - 1 - W) N = q * N
  rw [hquot, hrem, ← hlast, add_assoc, ← sum_range_succ, show M - 1 + 1 = M by omega, hfull]
  obtain ⟨q, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hq.ne'
  simp [Nat.succ_mul]

private theorem binaryTransitions_eq_counts (x : ℝ) (N : ℕ) :
    binaryTransitions x N = wordCount 2 2 x 1 N + wordCount 2 2 x 2 N := by
  have hc (v : ℕ) :
      wordCount 2 2 x v N = ∑ n ∈ range N, if wordAt 2 2 x n = v then 1 else 0 := card_filter _ _
  simp only [hc, binaryTransitions, ← sum_add_distrib, binaryTransition_eq_word]
  apply sum_congr rfl
  intro n _
  split_ifs <;> omega

/-- Binary transition conservation for the two residue classes of odd translate counts. -/
theorem binary_transition_conservation (m : ℕ) (hm : Odd m) (x : ℝ) (N : ℕ) :
    (m % 4 = 1 ∨ m % 4 = 3) ∧
    (m % 4 = 1 →
      (∑ k ∈ range m, binaryTransitions (x + (k : ℝ) / m) N) =
        ((m - 1) / 2) * N + binaryTransitions ((m : ℝ) * x) N) ∧
    (m % 4 = 3 →
      (∑ k ∈ range m, binaryTransitions (x + (k : ℝ) / m) N) +
        binaryTransitions ((m : ℝ) * x) N = ((m + 1) / 2) * N) := by
  refine ⟨?_, ?_, ?_⟩
  · obtain ⟨u, hu⟩ := hm
    omega
  · intro hr
    have he : m = m / 4 * 4 + 1 := by omega
    have h₁ := overlapping_word_partition_plus_one (by decide : 2 ≤ 2)
      (by decide : 1 ≤ 2) (show 1 < 2 ^ 2 by decide) (m / 4) x N
    have h₂ := overlapping_word_partition_plus_one (by decide : 2 ≤ 2)
      (by decide : 1 ≤ 2) (show 2 < 2 ^ 2 by decide) (m / 4) x N
    dsimp only at h₁ h₂
    norm_num only [pow_succ, pow_zero, one_mul, Nat.reduceMul] at h₁ h₂
    rw [← he] at h₁ h₂
    simp only [binaryTransitions_eq_counts, sum_add_distrib]
    rw [h₁, h₂, show (m - 1) / 2 = m / 4 + m / 4 by omega, Nat.add_mul]
    omega
  · intro hr
    have he : m = (m / 4 + 1) * 4 - 1 := by omega
    have h₁ := overlapping_word_partition_minus_one (by decide : 2 ≤ 2)
      (by decide : 1 ≤ 2) (show 1 < 2 ^ 2 by decide) (show 0 < m / 4 + 1 by omega) x N
    have h₂ := overlapping_word_partition_minus_one (by decide : 2 ≤ 2)
      (by decide : 1 ≤ 2) (show 2 < 2 ^ 2 by decide) (show 0 < m / 4 + 1 by omega) x N
    dsimp only at h₁ h₂
    norm_num only [pow_succ, pow_zero, one_mul, Nat.reduceMul, Nat.reduceSub] at h₁ h₂
    rw [← he] at h₁ h₂
    simp only [binaryTransitions_eq_counts, sum_add_distrib]
    rw [show (m + 1) / 2 = (m / 4 + 1) + (m / 4 + 1) by omega, Nat.add_mul]
    omega

/-- Comparison of the Phase 51, Candidate P, and Phase 52 monic digit thresholds. -/
theorem quadratic_binary_threshold_comparison :
    Real.sqrt ((21798 : ℝ) / 10000) < Real.sqrt ((220738 : ℝ) / 100000) ∧
      Real.sqrt ((220738 : ℝ) / 100000) < Real.sqrt ((222 : ℝ) / 100) :=
  ⟨Real.sqrt_lt_sqrt (by norm_num) (by norm_num), Real.sqrt_lt_sqrt (by norm_num) (by norm_num)⟩

/-! The mesh computation uses a fixed integer scale. Eight certified cosine
doublings lift the quadratic approximation at one two-hundred-and-fifty-sixth
of the angle. -/

private def trigScale : ℤ := 1000000000000

private def trigRound (x : ℚ) : ℤ := ⌊x * (trigScale : ℚ)⌋

private def trigRead (z : ℤ) : ℝ := (z : ℝ) / (trigScale : ℝ)

private theorem trigRound_spec (x : ℚ) :
    trigRead (trigRound x) ≤ (x : ℝ) ∧ (x : ℝ) < trigRead (trigRound x) + 1 / (trigScale : ℝ) := by
  have h₀ := Int.floor_le (x * (trigScale : ℚ))
  have h₁ := Int.lt_floor_add_one (x * (trigScale : ℚ))
  have hR : (0 : ℝ) < trigScale := by norm_num [trigScale]
  have h₀' : (trigRound x : ℝ) ≤ (x : ℝ) * (trigScale : ℝ) := by exact_mod_cast h₀
  have h₁' : (x : ℝ) * (trigScale : ℝ) < (trigRound x : ℝ) + 1 := by exact_mod_cast h₁
  unfold trigRead
  constructor
  · exact (div_le_iff₀ hR).mpr h₀'
  · rw [← add_div, lt_div_iff₀ hR]
    exact h₁'

private theorem trigRound_mem (x : ℚ) (hx : |(x : ℝ)| ≤ 1) :
    |trigRead (trigRound x)| ≤ 1 := by
  obtain ⟨hl, hh⟩ := abs_le.mp hx
  obtain ⟨h₀, h₁⟩ := trigRound_spec x
  apply abs_le.mpr
  refine ⟨?_, h₀.trans hh⟩
  have hR : (0 : ℝ) < trigScale := by norm_num [trigScale]
  unfold trigRead at h₁ ⊢
  rw [le_div_iff₀ hR]
  have h' : (-1 : ℝ) * trigScale < (trigRound x : ℝ) + 1 := by
    rw [← add_div, lt_div_iff₀ hR] at h₁
    exact (mul_le_mul_of_nonneg_right hl hR.le).trans_lt h₁
  have hZ : (-1 : ℤ) * trigScale < trigRound x + 1 := by exact_mod_cast h'
  exact_mod_cast (show (-1 : ℤ) * trigScale ≤ trigRound x by omega)

private def trigDouble (z : ℤ) : ℤ :=
  (2 * z ^ 2) / trigScale - trigScale

private theorem trigDouble_eq (z : ℤ) :
    trigDouble z = trigRound (2 * ((z : ℚ) / (trigScale : ℚ)) ^ 2 - 1) := by
  have hs : (trigScale : ℚ) ≠ 0 := by norm_num [trigScale]
  unfold trigDouble trigRound
  rw [show (2 * ((z : ℚ) / (trigScale : ℚ)) ^ 2 - 1) * (trigScale : ℚ) =
      (((2 * z ^ 2 : ℤ) : ℚ) / (trigScale : ℚ)) - (trigScale : ℚ) by push_cast; field_simp,
    Int.floor_sub_intCast, Int.floor_div_cast_of_nonneg (by decide : 0 ≤ trigScale),
    Int.floor_intCast]

private theorem trigDouble_spec (z : ℤ) {u e : ℝ} (hz : |trigRead z| ≤ 1)
    (he : |Real.cos u - trigRead z| ≤ e) :
    |trigRead (trigDouble z)| ≤ 1 ∧
      |Real.cos (2 * u) - trigRead (trigDouble z)| ≤ 4 * e + 1 / (trigScale : ℝ) := by
  let x : ℚ := 2 * ((z : ℚ) / (trigScale : ℚ)) ^ 2 - 1
  have hx : (x : ℝ) = 2 * trigRead z ^ 2 - 1 := by simp [x, trigRead]
  have hsq : trigRead z ^ 2 ≤ 1 := by
    simpa only [sq_abs, one_pow] using (sq_le_sq₀ (abs_nonneg _) zero_le_one).mpr hz
  have hx₀ : |(x : ℝ)| ≤ 1 := by
    rw [hx, abs_le]
    constructor <;> nlinarith [sq_nonneg (trigRead z)]
  rw [trigDouble_eq]
  refine ⟨trigRound_mem x hx₀, ?_⟩
  have hround := trigRound_spec x
  have hlocal : |(x : ℝ) - trigRead (trigRound x)| ≤ 1 / (trigScale : ℝ) := by
    rw [abs_of_nonneg (sub_nonneg.mpr hround.1)]
    linarith [hround.2]
  have hcos : |Real.cos (2 * u) - (x : ℝ)| ≤ 4 * e := by
    rw [Real.cos_two_mul, hx, show 2 * Real.cos u ^ 2 - 1 - (2 * trigRead z ^ 2 - 1) =
      2 * (Real.cos u - trigRead z) * (Real.cos u + trigRead z) by ring]
    rw [abs_mul, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 2)]
    have hs : |Real.cos u + trigRead z| ≤ 2 := (abs_add_le _ _).trans
      (by linarith only [Real.abs_cos_le_one u, hz])
    calc
      _ ≤ 2 * e * 2 := mul_le_mul (mul_le_mul_of_nonneg_left he (by norm_num)) hs
        (abs_nonneg _) (mul_nonneg (by norm_num) ((abs_nonneg _).trans he))
      _ = _ := by ring
  exact (abs_sub_le _ (x : ℝ) _).trans (add_le_add hcos hlocal)

private def trigDoublings : ℕ → ℤ → ℤ
  | 0, x => x
  | j + 1, x => trigDouble (trigDoublings j x)

private theorem trigDoublings_spec (j : ℕ) (z : ℤ) {u : ℝ}
    (hz : |trigRead z| ≤ 1) (he : |Real.cos u - trigRead z| ≤ (1 : ℝ) / 10 ^ 9) :
    |trigRead (trigDoublings j z)| ≤ 1 ∧
      |Real.cos ((2 : ℝ) ^ j * u) - trigRead (trigDoublings j z)| ≤
        (4 : ℝ) ^ j * (1 / 10 ^ 9 + 1 / trigScale) - 1 / trigScale := by
  induction j with
  | zero => simpa only [trigDoublings, pow_zero, one_mul, add_sub_cancel_right] using And.intro hz he
  | succ j ih =>
    have h := trigDouble_spec _ ih.1 ih.2
    refine ⟨h.1, ?_⟩
    simp only [trigDoublings, pow_succ]
    rw [show (2 : ℝ) ^ j * 2 * u = 2 * ((2 : ℝ) ^ j * u) by ring]
    linarith only [h.2, show (0 : ℝ) ≤ 1 / trigScale by norm_num [trigScale]]

private def piMesh : ℚ := 314159265358979 / 100000000000000

private def trigSmall (i : ℤ) : ℤ :=
  trigDoublings 8 (trigScale + (-(314159265358979 * i) ^ 2 * trigScale) /
    (2 * (100000000000000 * 1024 * 256) ^ 2))

private theorem trigSmall_eq (i : ℤ) :
    trigSmall i = trigDoublings 8 (trigRound (1 - (piMesh * (i : ℚ) / (1024 * 256)) ^ 2 / 2)) := by
  unfold trigSmall trigRound
  congr 1
  rw [show (1 - (piMesh * (i : ℚ) / (1024 * 256)) ^ 2 / 2) * (trigScale : ℚ) =
    ((-(314159265358979 * i) ^ 2 * trigScale : ℤ) : ℚ) /
      ((2 * (100000000000000 * 1024 * 256) ^ 2 : ℤ) : ℚ) + (trigScale : ℚ) by
        norm_num only [piMesh, trigScale, Int.cast_mul, Int.cast_neg, Int.cast_pow, Int.cast_ofNat]
        ring,
    Int.floor_add_intCast, Int.floor_div_cast_of_nonneg (by decide), Int.floor_intCast, add_comm]

private theorem trigSmall_spec (i : ℤ) (hi : |i| ≤ 512) :
    |Real.cos (Real.pi * (i : ℝ) / 1024) - trigRead (trigSmall i)| ≤ (66 : ℝ) / 1000000 := by
  let t : ℚ := piMesh * (i : ℚ) / (1024 * 256)
  let u : ℝ := Real.pi * (i : ℝ) / (1024 * 256)
  let p : ℚ := 1 - t ^ 2 / 2
  have hiR : |(i : ℝ)| ≤ 512 := by exact_mod_cast hi
  have hpi : |Real.pi - (piMesh : ℝ)| ≤ 1 / 10 ^ 12 := by
    rw [abs_le]
    norm_num [piMesh]
    constructor <;> linarith [Real.pi_gt_d20, Real.pi_lt_d20]
  have ht : |(t : ℝ)| ≤ 1 / 128 := by
    have ha := mul_le_mul_of_nonneg_left hiR (show (0 : ℝ) ≤ piMesh by norm_num [piMesh])
    dsimp only [t]
    push_cast
    rw [abs_div, abs_mul, abs_of_nonneg (show (0 : ℝ) ≤ piMesh by norm_num [piMesh])]
    norm_num
    norm_num [piMesh] at ha ⊢
    linarith
  have he : |u - (t : ℝ)| ≤ (1 : ℝ) / 10 ^ 12 := by
    have hadd : u - (t : ℝ) = (Real.pi - piMesh) * (i : ℝ) / (1024 * 256) := by
      dsimp [u, t]
      push_cast
      ring
    rw [hadd, abs_div, abs_mul]
    have hmul := mul_le_mul hpi hiR (abs_nonneg _) (by norm_num : (0 : ℝ) ≤ 1 / 10 ^ 12)
    norm_num
    linarith
  have hp : (p : ℝ) = 1 - (t : ℝ) ^ 2 / 2 := by simp [p]
  have ht₂ : (t : ℝ) ^ 2 ≤ (1 / 128) ^ 2 := by
    rw [← sq_abs (t : ℝ)]
    exact (sq_le_sq₀ (abs_nonneg _) (by norm_num)).mpr ht
  have ht₄ := pow_le_pow_left₀ (abs_nonneg (t : ℝ)) ht 4
  have hp₀ : |(p : ℝ)| ≤ 1 := by
    rw [hp, abs_le]
    norm_num at ht₂
    constructor <;> nlinarith [sq_nonneg (t : ℝ)]
  have happrox : |Real.cos u - trigRead (trigRound p)| ≤ (1 : ℝ) / 10 ^ 9 := by
    have hcos := (Real.abs_cos_sub_cos_le u (t : ℝ)).trans he
    have hx := Real.cos_bound (ht.trans (by norm_num : (1 : ℝ) / 128 ≤ 1))
    rw [← hp] at hx
    have hr := trigRound_spec p
    have hs : |(p : ℝ) - trigRead (trigRound p)| ≤ 1 / (trigScale : ℝ) := by
      rw [abs_of_nonneg (sub_nonneg.mpr hr.1)]
      linarith [hr.2]
    have ha := (abs_sub_le (Real.cos u) (Real.cos (t : ℝ)) (trigRead (trigRound p))).trans
      (add_le_add hcos ((abs_sub_le _ (p : ℝ) _).trans (add_le_add hx hs)))
    norm_num [trigScale] at ha ht₄ ⊢
    linarith
  have hd := (trigDoublings_spec 8 (trigRound p) (trigRound_mem p hp₀) happrox).2
  have hu : (2 : ℝ) ^ 8 * u = Real.pi * (i : ℝ) / 1024 := by dsimp [u]; norm_num; ring
  rw [hu] at hd
  rw [trigSmall_eq]
  exact hd.trans (by norm_num [trigScale])

private def trigMesh (i : ℤ) : ℤ :=
  let j := i % 2048
  if j ≤ 512 then trigSmall j else
    if j ≤ 1536 then -trigSmall (j - 1024) else trigSmall (j - 2048)

private theorem trigMesh_spec (i : ℤ) :
    |Real.cos (Real.pi * (i : ℝ) / 1024) - trigRead (trigMesh i)| ≤ (66 : ℝ) / 1000000 := by
  let j := i % 2048
  have hj₀ : 0 ≤ j := Int.emod_nonneg _ (by decide)
  have hj₁ : j < 2048 := Int.emod_lt_of_pos _ (by decide)
  have hdecomp : (i : ℝ) = (j : ℝ) + 2048 * ((i / 2048 : ℤ) : ℝ) := by
    exact_mod_cast (Int.emod_add_mul_ediv i 2048).symm
  have hperiod (r : ℤ) (v : ℤ) :
      Real.cos (Real.pi * ((r : ℝ) + 2048 * (v : ℝ)) / 1024) =
        Real.cos (Real.pi * (r : ℝ) / 1024) := by
    rw [show Real.pi * ((r : ℝ) + 2048 * (v : ℝ)) / 1024 =
      Real.pi * (r : ℝ) / 1024 + (v : ℝ) * (2 * Real.pi) by ring,
      Real.cos_add_int_mul_two_pi]
  rw [hdecomp, hperiod]
  change |Real.cos (Real.pi * (j : ℝ) / 1024) -
      trigRead (if j ≤ 512 then trigSmall j else
        if j ≤ 1536 then -trigSmall (j - 1024) else trigSmall (j - 2048))| ≤ _
  split
  · exact trigSmall_spec j (abs_le.mpr (by omega))
  · rename_i h₁
    split
    · rename_i h₂
      have hc : Real.cos (Real.pi * (j : ℝ) / 1024) =
          -Real.cos (Real.pi * ((j - 1024 : ℤ) : ℝ) / 1024) := by
        rw [← Real.cos_add_pi]
        congr 1
        push_cast
        ring
      rw [hc, show trigRead (-trigSmall (j - 1024)) = -trigRead (trigSmall (j - 1024)) by
          simp only [trigRead, Int.cast_neg, neg_div],
        neg_sub_neg, abs_sub_comm]
      exact trigSmall_spec (j - 1024) (abs_le.mpr (by omega))
    · rename_i h₂
      have hc : (j : ℝ) = ((j - 2048 : ℤ) : ℝ) + 2048 * (1 : ℤ) := by push_cast; ring
      rw [hc, hperiod]
      exact trigSmall_spec (j - 2048) (abs_le.mpr (by omega))

private abbrev WaveTerm := ℤ × ℤ × ℤ

private def meshWave (w : WaveTerm) (t : ℝ) : ℝ :=
  (w.2.2 : ℝ) * Real.cos (Real.pi * (w.1 : ℝ) * t / 4 - Real.pi * (w.2.1 : ℝ) / 8)

private def meshWaveSample (w : WaveTerm) (k : ℕ) : ℤ :=
  w.2.2 * trigMesh (w.1 * k - 128 * w.2.1)

private def meshWaveSampleError (w : WaveTerm) : ℚ := (w.2.2.natAbs : ℚ) * (66 / 1000000)

private def meshWaveInterpolationError (w : WaveTerm) : ℚ :=
  (w.2.2.natAbs : ℚ) * (10 * (w.1 : ℚ) ^ 2 / (128 * 256 ^ 2))

private def meshWaveError (w : WaveTerm) : ℚ := meshWaveSampleError w + meshWaveInterpolationError w

private theorem meshWave_sample (w : WaveTerm) (k : ℕ) :
    meshWave w ((k : ℝ) / 256) ≤
      trigRead (meshWaveSample w k) + (meshWaveSampleError w : ℝ) := by
  have h := trigMesh_spec (w.1 * (k : ℤ) - 128 * w.2.1)
  have hq := abs_le.mp h
  have ha : Real.pi * ((w.1 * (k : ℤ) - 128 * w.2.1 : ℤ) : ℝ) / 1024 =
      Real.pi * (w.1 : ℝ) * ((k : ℝ) / 256) / 4 - Real.pi * (w.2.1 : ℝ) / 8 := by
    push_cast
    ring
  rw [ha] at hq
  have he : (meshWaveSampleError w : ℝ) = |(w.2.2 : ℝ)| * (66 / 1000000) := by
    simp [meshWaveSampleError]
  have hs : trigRead (meshWaveSample w k) =
      (w.2.2 : ℝ) * trigRead (trigMesh (w.1 * k - 128 * w.2.1)) := by
    simp only [trigRead, meshWaveSample, Int.cast_mul, mul_div_assoc]
  rw [he, hs, meshWave]
  have hu := mul_le_mul_of_nonneg_left hq.2 (abs_nonneg (w.2.2 : ℝ))
  have hl := mul_le_mul_of_nonneg_left hq.1 (abs_nonneg (w.2.2 : ℝ))
  rcases le_total (0 : ℝ) (w.2.2 : ℝ) with hw | hw
  · rw [abs_of_nonneg hw] at hu ⊢
    linarith only [hu]
  · rw [abs_of_nonpos hw] at hl ⊢
    linarith only [hl]

private theorem meshWave_convex (w : WaveTerm) :
    let K := |(w.2.2 : ℝ)| * 10 * (w.1 : ℝ) ^ 2 / 16
    ConvexOn ℝ Set.univ (fun t => meshWave w t + K / 2 * t ^ 2) := by
  dsimp only
  let K := |(w.2.2 : ℝ)| * 10 * (w.1 : ℝ) ^ 2 / 16
  let b := Real.pi * (w.1 : ℝ) / 4
  let c := Real.pi * (w.2.1 : ℝ) / 8
  let a := (w.2.2 : ℝ)
  let g (t : ℝ) := meshWave w t + K / 2 * t ^ 2
  have hg (t : ℝ) : g t = a * Real.cos (b * t - c) + K / 2 * t ^ 2 := by
    unfold g meshWave b c a
    congr 3
    ring
  have hh (t : ℝ) : HasDerivAt (fun t => b * t - c) b t := by
    convert ((hasDerivAt_id t).const_mul b).sub (hasDerivAt_const t c) using 1
    all_goals first | rfl | ring
  have h₁ (t : ℝ) : HasDerivAt g (-a * b * Real.sin (b * t - c) + K * t) t := by
    rw [show g = (fun t => a * Real.cos (b * t - c) + K / 2 * t ^ 2) from funext hg]
    have hm := (((Real.hasDerivAt_cos (b * t - c)).comp t (hh t)).const_mul a).add
      (((hasDerivAt_id t).pow 2).const_mul (K / 2))
    convert hm using 1
    all_goals first | rfl | simp only [id, Nat.reduceSub, pow_one, Nat.cast_ofNat]; ring
  have h₂ (t : ℝ) : HasDerivAt (fun t => -a * b * Real.sin (b * t - c) + K * t)
      (-a * b ^ 2 * Real.cos (b * t - c) + K) t := by
    have hm := (((Real.hasDerivAt_sin (b * t - c)).comp t (hh t)).const_mul (-a * b)).add
      ((hasDerivAt_id t).const_mul K)
    convert hm using 1
    all_goals first | rfl | ring
  have he : deriv g = fun t => -a * b * Real.sin (b * t - c) + K * t :=
    funext fun t => (h₁ t).deriv
  change ConvexOn ℝ Set.univ g
  apply convexOn_univ_of_deriv2_nonneg (fun t => (h₁ t).differentiableAt)
  · rw [he]
    exact fun t => (h₂ t).differentiableAt
  · intro t
    rw [Function.iterate_succ_apply', Function.iterate_one, he, (h₂ t).deriv]
    have hπ₂ : Real.pi ^ 2 ≤ 10 := by nlinarith [Real.pi_pos, Real.pi_lt_d2]
    have hK : |a| * b ^ 2 ≤ K := by
      dsimp [b, K, a]
      have hh := mul_le_mul_of_nonneg_left hπ₂
        (show 0 ≤ |(w.2.2 : ℝ)| * (w.1 : ℝ) ^ 2 by positivity)
      linarith only [hh]
    have hcos : a * b ^ 2 * Real.cos (b * t - c) ≤ |a| * b ^ 2 := by
      apply (le_abs_self _).trans
      rw [abs_mul, abs_mul, abs_of_nonneg (sq_nonneg b)]
      exact mul_le_of_le_one_right (by positivity) (Real.abs_cos_le_one _)
    linarith only [hK, hcos]

private theorem meshWave_interpolate (w : WaveTerm) (k : ℕ) {θ : ℝ}
    (hθ₀ : 0 ≤ θ) (hθ₁ : θ ≤ 1) :
    meshWave w (((k : ℝ) + θ) / 256) ≤
      (1 - θ) * meshWave w ((k : ℝ) / 256) +
        θ * meshWave w (((k : ℝ) + 1) / 256) + (meshWaveInterpolationError w : ℝ) := by
  let K := |(w.2.2 : ℝ)| * 10 * (w.1 : ℝ) ^ 2 / 16
  let l := (k : ℝ) / 256
  let r := ((k : ℝ) + 1) / 256
  let t := ((k : ℝ) + θ) / 256
  have h := (meshWave_convex w).2 (Set.mem_univ l) (Set.mem_univ r)
    (sub_nonneg.mpr hθ₁) hθ₀ (show 1 - θ + θ = 1 by ring)
  simp only [smul_eq_mul] at h
  have ht : (1 - θ) * l + θ * r = t := by dsimp [l, r, t]; ring
  rw [ht] at h
  change meshWave w t + K / 2 * t ^ 2 ≤
    (1 - θ) * (meshWave w l + K / 2 * l ^ 2) + θ * (meshWave w r + K / 2 * r ^ 2) at h
  have hcurv : (1 - θ) * (K / 2 * l ^ 2) + θ * (K / 2 * r ^ 2) - K / 2 * t ^ 2 =
      K * (θ * (1 - θ)) / (2 * 256 ^ 2) := by dsimp [l, r, t]; ring
  have hquarter : θ * (1 - θ) ≤ 1 / 4 := by nlinarith [sq_nonneg (θ - 1 / 2)]
  have hmul := mul_le_mul_of_nonneg_left hquarter (show 0 ≤ K by dsimp [K]; positivity)
  have hEq : (meshWaveInterpolationError w : ℝ) = K / (8 * 256 ^ 2) := by
    simp [meshWaveInterpolationError, K]
    ring
  rw [hEq]
  change meshWave w t ≤ (1 - θ) * meshWave w l + θ * meshWave w r + K / (8 * 256 ^ 2)
  linarith only [hcurv, hmul, h]

private def meshWaveSum (ws : List WaveTerm) (t : ℝ) : ℝ := (ws.map fun w => meshWave w t).sum

private def meshSampleSum (ws : List WaveTerm) (k : ℕ) : ℤ :=
  (ws.map fun w => meshWaveSample w k).sum

private def meshError (ws : List WaveTerm) : ℚ := (ws.map meshWaveError).sum

private theorem meshWaveSum_interpolate (ws : List WaveTerm) (k : ℕ) {θ : ℝ}
    (hθ₀ : 0 ≤ θ) (hθ₁ : θ ≤ 1) :
    meshWaveSum ws (((k : ℝ) + θ) / 256) ≤
      (1 - θ) * trigRead (meshSampleSum ws k) + θ * trigRead (meshSampleSum ws (k + 1)) +
        (meshError ws : ℝ) := by
  induction ws with
  | nil => simp [meshWaveSum, meshSampleSum, meshError, trigRead]
  | cons w ws ih =>
    have hw := meshWave_interpolate w k hθ₀ hθ₁
    have h₀ := mul_le_mul_of_nonneg_left (meshWave_sample w k) (sub_nonneg.mpr hθ₁)
    have h₁ := mul_le_mul_of_nonneg_left (meshWave_sample w (k + 1)) hθ₀
    push_cast at h₁
    simp only [meshWaveSum, meshSampleSum, meshError, List.map_cons, List.sum_cons] at ih ⊢
    simp only [trigRead, Int.cast_add, add_div, meshWaveError, Rat.cast_add] at ih hw h₀ h₁ ⊢
    linarith only [ih, hw, h₀, h₁]

private def meshTest (ws : List WaveTerm) (L : ℕ) (A : ℤ) : Prop :=
  ∀ k : Fin (L * 256 + 2), meshSampleSum ws k.val ≤ trigRound ((A : ℚ) - meshError ws)

private instance (ws : List WaveTerm) (L : ℕ) (A : ℤ) : Decidable (meshTest ws L A) := by
  unfold meshTest
  infer_instance

private theorem meshTest_upper {ws : List WaveTerm} {L : ℕ} {A : ℤ} (h : meshTest ws L A)
    {t : ℝ} (h₀ : 0 ≤ t) (h₁ : t ≤ L) : meshWaveSum ws t ≤ (A : ℝ) := by
  let k := ⌊256 * t⌋₊
  let θ := 256 * t - (k : ℝ)
  have hkl : (k : ℝ) ≤ 256 * t := Nat.floor_le (by positivity)
  have hkh : 256 * t < (k : ℝ) + 1 := Nat.lt_floor_add_one _
  have hkR : (k : ℝ) ≤ (L : ℝ) * 256 := by linarith
  have hk : k ≤ L * 256 := by exact_mod_cast hkR
  have hθ₀ : 0 ≤ θ := sub_nonneg.mpr hkl
  have hθ₁ : θ ≤ 1 := by dsimp [θ]; linarith
  have he (j : ℕ) (hj : j < L * 256 + 2) : trigRead (meshSampleSum ws j) + (meshError ws : ℝ) ≤ A := by
    have hh := h ⟨j, hj⟩
    have hcast : (meshSampleSum ws j : ℝ) ≤ (trigRound ((A : ℚ) - meshError ws) : ℝ) := by exact_mod_cast hh
    have hh' := (trigRound_spec ((A : ℚ) - meshError ws)).1
    push_cast at hh'
    have hz := (div_le_div_of_nonneg_right hcast (by norm_num [trigScale] : (0 : ℝ) ≤ trigScale))
    change trigRead (meshSampleSum ws j) ≤ trigRead (trigRound ((A : ℚ) - meshError ws)) at hz
    linarith only [hz, hh']
  have hg := meshWaveSum_interpolate ws k hθ₀ hθ₁
  have ha := mul_le_mul_of_nonneg_left (he k (by omega)) (sub_nonneg.mpr hθ₁)
  have hb := mul_le_mul_of_nonneg_left (he (k + 1) (by omega)) hθ₀
  rw [show ((k : ℝ) + θ) / 256 = t by dsimp [θ]; ring] at hg
  linarith only [hg, ha, hb]

private structure QuadraticRow where
  caps : List (ℤ × ℤ)
  sector : List WaveTerm
  lower : List WaveTerm
  a : ℤ
  upper : ℤ
  integralLower : ℤ

private def compactRow : Fin 7 → QuadraticRow
  | 0 => ⟨[(8, 239), (16, 81), (24, 39), (32, 14), (40, 3)], [(8, 0, 709)],
      [(4, 4, 445), (9, 18, 752), (19, 18, 9), (20, 18, 58), (28, 34, 1), (29, 35, 24), (38, 36, 6)],
      210462, 422195, 366146⟩
  | 1 => ⟨[(16, 280), (24, 77), (32, 29), (40, 2)], [(8, 8, 564)],
      [(6, 6, 431), (7, 6, 24), (12, 20, 252), (12, 19, 84), (19, 19, 174), (20, 20, 5), (28, 37, 33), (28, 36, 17), (35, 36, 11), (37, 37, 1)],
      82169, 534311, 229407⟩
  | 2 => ⟨[(8, 447), (16, 89), (32, 9), (40, 10), (48, 2)], [(8, 12, 1046)],
      [(5, 5, 11), (6, 7, 1003), (10, 17, 683), (10, 16, 40), (20, 22, 20), (20, 18, 8), (36, 35, 14), (45, 51, 4), (46, 52, 1)],
      182722, 262729, 405227⟩
  | 3 => ⟨[(24, 53), (32, 36), (40, 11), (48, 3)], [(8, 4, 403), (16, 0, 696)],
      [(3, 3, 37), (4, 4, 353), (11, 20, 255), (12, 20, 27), (13, 21, 111), (17, 19, 136), (17, 18, 409), (28, 34, 26), (29, 35, 24), (36, 34, 6), (37, 35, 15), (46, 54, 2), (46, 53, 3)],
      203234, 720554, 361039⟩
  | 4 => ⟨[(8, 200), (24, 97), (32, 47), (40, 16), (48, 2)], [(8, 4, 140), (16, 4, 132)],
      [(3, 3, 402), (10, 19, 212), (12, 20, 66), (14, 21, 1), (20, 19, 116), (21, 20, 4), (28, 35, 71), (36, 35, 26), (37, 36, 3), (44, 51, 7)],
      275185, 365130, 386728⟩
  | 5 => ⟨[(8, 282), (16, 33), (24, 172), (32, 43), (40, 19), (48, 2)], [(8, 4, 2), (16, 8, 528)],
      [(4, 4, 163), (5, 5, 83), (10, 19, 133), (15, 22, 448), (20, 19, 219), (27, 35, 13), (27, 34, 93), (36, 36, 18), (37, 36, 13), (44, 52, 8)],
      112706, 341335, 228470⟩
  | 6 => ⟨[(8, 379), (16, 13), (24, 104), (32, 34), (40, 4)], [(8, 4, 43), (16, 12, 552)],
      [(5, 5, 192), (6, 5, 178), (12, 20, 34), (13, 21, 377), (18, 17, 97), (18, 16, 252), (26, 36, 11), (26, 35, 52), (31, 38, 24), (37, 38, 9)],
      100514, 369658, 246761⟩

private def QuadraticRow.difference (r : QuadraticRow) : List WaveTerm :=
  r.caps.map (fun (f, w) => (f, (0 : ℤ), -1000 * w)) ++
    r.sector.map (fun (f, _, w) => (f, (0 : ℤ), -1000 * w)) ++
    r.lower.map (fun (f, _, w) => (f, (0 : ℤ), 1000 * w))

private def QuadraticRow.residual (r : QuadraticRow) : List WaveTerm :=
  r.sector.map (fun (f, h, w) => (f, h, 1415 * w)) ++
    r.lower.map (fun (f, h, w) => (f, h, -1000 * w))

private def QuadraticRow.capTotal (r : QuadraticRow) : ℤ := (r.caps.map (fun p => 1000 * p.2)).sum

private def QuadraticRow.negResidual (r : QuadraticRow) : List WaveTerm :=
  r.residual.map fun (f, h, w) => (f, h, -w)

private def meshChunk (ws : List WaveTerm) (L : ℕ) (A : ℤ) (b : ℕ) : Prop :=
  ∀ t : Fin 16, meshSampleSum ws (min (16 * b + t.val) (L * 256 + 1)) ≤
    trigRound ((A : ℚ) - meshError ws)

private instance (ws : List WaveTerm) (L : ℕ) (A : ℤ) (b : ℕ) : Decidable (meshChunk ws L A b) := by
  unfold meshChunk
  infer_instance

private theorem meshTest_of_chunks (ws : List WaveTerm) (L : ℕ) (A : ℤ)
    (h : ∀ b : Fin (L * 16 + 1), meshChunk ws L A b.val) :
    meshTest ws L A := by
  intro k
  have hh := h ⟨k.val / 16, by have := k.isLt; omega⟩ ⟨k.val % 16, by omega⟩
  have he : min (16 * (k.val / 16) + k.val % 16) (L * 256 + 1) = k.val := by
    have := k.isLt
    omega
  simpa only [he] using hh

set_option maxRecDepth 4096 in
set_option maxHeartbeats 0 in
private theorem compact_difference_checks (j : Fin 7) :
    meshTest (compactRow j).difference 1 (compactRow j).a := by
  apply meshTest_of_chunks
  intro b
  fin_cases j <;> fin_cases b <;> decide +kernel

set_option maxRecDepth 4096 in
set_option maxHeartbeats 0 in
private theorem compact_residual_checks (j : Fin 7) :
    meshTest (compactRow j).residual 2 (compactRow j).upper := by
  apply meshTest_of_chunks
  intro b
  fin_cases j <;> fin_cases b <;> decide +kernel

set_option maxRecDepth 4096 in
set_option maxHeartbeats 0 in
private theorem compact_neg_residual_checks (j : Fin 7) :
    meshTest (compactRow j).negResidual 2 1500000 := by
  apply meshTest_of_chunks
  intro b
  fin_cases j <;> fin_cases b <;> decide +kernel

private theorem compact_slack : ∀ j : Fin 7,
    let r := compactRow j
    111 * r.a + 11 * (r.capTotal + r.upper) + 10000 < 100 * r.integralLower ∧
      2 * r.capTotal + r.upper + 1500000 ≤ 4 * (r.a + r.capTotal + r.upper) := by
  decide

private def quadratureWave (f h : ℤ) (t : ℝ) : ℝ :=
  Real.cos (Real.pi * (f : ℝ) * t / 4 - Real.pi * (h : ℝ) / 8)

private theorem quadratureWave_integral (f h : ℤ) (hf : 0 < f) :
    (∫ t in (0 : ℝ)..1, quadratureWave f h t) =
      4 / (Real.pi * (f : ℝ)) *
        (Real.sin (Real.pi * (f : ℝ) / 4 - Real.pi * (h : ℝ) / 8) -
          Real.sin (-(Real.pi * (h : ℝ) / 8))) := by
  let a := Real.pi * (f : ℝ) / 4
  let b := Real.pi * (h : ℝ) / 8
  have hfR : (0 : ℝ) < f := by exact_mod_cast hf
  have ha : a ≠ 0 := by dsimp [a]; positivity
  have hderiv (t : ℝ) : HasDerivAt (fun t => Real.sin (a * t - b) / a) (quadratureWave f h t) t := by
    have hl : HasDerivAt (fun t => a * t - b) a t := by
      convert ((hasDerivAt_id t).const_mul a).sub_const b using 1
      all_goals first | rfl | rw [mul_one]
    have hh := ((Real.hasDerivAt_sin (a * t - b)).comp t hl).div_const a
    convert hh using 1
    all_goals first | rfl |
      unfold quadratureWave
      rw [mul_div_cancel_right₀ _ ha]
      congr 1
      dsimp [a, b]
      ring
  have hcont : Continuous (quadratureWave f h) := by unfold quadratureWave; fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => hderiv t) (hcont.intervalIntegrable 0 1)]
  simp only [mul_one, mul_zero, zero_sub]
  dsimp [a, b]
  ring

private def quadratureWaveApprox (f h : ℤ) : ℚ :=
  4 / (piMesh * (f : ℚ)) *
    (((trigMesh (128 * (2 * f - h) - 512) - trigMesh (-128 * h - 512) : ℤ) : ℚ) / (trigScale : ℚ))

private theorem quadratureWaveApprox_spec (f h : ℤ) (hf : 0 < f) :
    |(∫ t in (0 : ℝ)..1, quadratureWave f h t) - (quadratureWaveApprox f h : ℝ)| ≤
      (2 : ℝ) / 10000 := by
  let x := Real.sin (Real.pi * (f : ℝ) / 4 - Real.pi * (h : ℝ) / 8)
  let y := Real.sin (-(Real.pi * (h : ℝ) / 8))
  let X := trigRead (trigMesh (128 * (2 * f - h) - 512))
  let Y := trigRead (trigMesh (-128 * h - 512))
  have hx : |x - X| ≤ (66 : ℝ) / 1000000 := by
    have hS := trigMesh_spec (128 * (2 * f - h) - 512)
    dsimp only [x, X]
    rw [← Real.cos_sub_pi_div_two]
    convert hS using 3
    push_cast
    ring
  have hy : |y - Y| ≤ (66 : ℝ) / 1000000 := by
    have hS := trigMesh_spec (-128 * h - 512)
    dsimp only [y, Y]
    rw [← Real.cos_sub_pi_div_two]
    convert hS using 3
    push_cast
    ring
  have hdiff : |(x - y) - (X - Y)| ≤ (132 : ℝ) / 1000000 := by
    rw [show x - y - (X - Y) = (x - X) - (y - Y) by ring]
    have hh := abs_sub_le (x - X) 0 (y - Y)
    simp only [sub_zero, zero_sub, abs_neg] at hh
    linarith only [hh, hx, hy]
  have hsize : |X - Y| ≤ 3 := by
    have hh := abs_sub_le X 0 Y
    have hx' := abs_sub_le X x 0
    have hy' := abs_sub_le Y y 0
    simp only [sub_zero, zero_sub, abs_neg, abs_sub_comm X x, abs_sub_comm Y y] at hh hx' hy'
    linarith only [hh, hx', hy', hx, hy, Real.abs_sin_le_one
      (Real.pi * (f : ℝ) / 4 - Real.pi * (h : ℝ) / 8),
      Real.abs_sin_le_one (-(Real.pi * (h : ℝ) / 8))]
  have hfR : (1 : ℝ) ≤ f := by exact_mod_cast (show 1 ≤ f by omega)
  have hp : (3 : ℝ) ≤ Real.pi := Real.pi_gt_three.le
  have hp' : (3 : ℝ) ≤ piMesh := by norm_num [piMesh]
  have hπ : |(piMesh : ℝ) - Real.pi| ≤ 1 / 10 ^ 12 := by
    rw [abs_le]
    norm_num [piMesh]
    constructor <;> linarith [Real.pi_gt_d20, Real.pi_lt_d20]
  let A := 4 / (Real.pi * (f : ℝ))
  let B := 4 / ((piMesh : ℝ) * (f : ℝ))
  have hden : (3 : ℝ) ≤ Real.pi * (f : ℝ) := hp.trans (le_mul_of_one_le_right (by linarith) hfR)
  have ha : |A| ≤ 4 / 3 := by
    unfold A
    rw [abs_of_nonneg (by positivity)]
    exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) hden
  have hAB : |A - B| ≤ 1 / 10 ^ 10 := by
    have h1 : 0 < Real.pi * (f : ℝ) := by positivity
    have h2 : 0 < (piMesh : ℝ) * (f : ℝ) := by positivity
    have hh : A - B = 4 * ((piMesh : ℝ) - Real.pi) / (Real.pi * piMesh * (f : ℝ)) := by
      dsimp [A, B]
      field_simp
    rw [hh, abs_div, abs_mul, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 4),
      abs_of_pos (by positivity : 0 < Real.pi * (piMesh : ℝ) * (f : ℝ)),
      div_le_iff₀ (by positivity)]
    have hre : 9 ≤ Real.pi * (piMesh : ℝ) * (f : ℝ) := by
      have h₃ := mul_le_mul hp hp' (by norm_num : (0 : ℝ) ≤ 3) (by linarith)
      norm_num at h₃
      exact h₃.trans (le_mul_of_one_le_right (by positivity) hfR)
    linarith only [hre, hπ]
  have hcast : (quadratureWaveApprox f h : ℝ) = B * (X - Y) := by
    simp [quadratureWaveApprox, B, X, Y, trigRead, sub_div]
  rw [quadratureWave_integral f h hf, hcast]
  change |A * (x - y) - B * (X - Y)| ≤ _
  rw [show A * (x - y) - B * (X - Y) = A * ((x - y) - (X - Y)) + (A - B) * (X - Y) by ring]
  have hh := abs_add_le (A * ((x - y) - (X - Y))) ((A - B) * (X - Y))
  rw [abs_mul, abs_mul] at hh
  have h₁ := mul_le_mul ha hdiff (abs_nonneg _) (by norm_num : (0 : ℝ) ≤ 4 / 3)
  have h₂ := mul_le_mul hAB hsize (abs_nonneg _) (by norm_num : (0 : ℝ) ≤ 1 / 10 ^ 10)
  linarith only [hh, h₁, h₂]

private def compactLowerSum (r : QuadraticRow) : ℚ :=
  (r.lower.map (fun (f, h, w) => 1000 * (w : ℚ) * (quadratureWaveApprox f h - 2 / 10000))).sum

private theorem compact_lower_checks : ∀ j : Fin 7, (compactRow j).integralLower ≤
    compactLowerSum (compactRow j) ∧
    ∀ w ∈ (compactRow j).lower, 0 < w.1 ∧ w.1 ≤ 48 ∧ 0 ≤ w.2.2 ∧
      2 / 10000 ≤ quadratureWaveApprox w.1 w.2.1 := by
  decide +kernel

private def compactColumn {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (f : ℤ) : ℂ :=
  ∑ i ∈ s, ∑ j ∈ s, (w i : ℂ) * (w j : ℂ) * atomPhase ((f : ℝ) / 4) (x i + x j)

private def compactRotate (h : ℤ) : ℂ :=
  Complex.exp (((-(Real.pi * (h : ℝ) / 8) : ℝ) : ℂ) * Complex.I)

private def compactProject (h : ℤ) (z : ℂ) : ℝ := (compactRotate h * z).re

private theorem compactRotate_norm (h : ℤ) : ‖compactRotate h‖ = 1 :=
  Complex.norm_exp_ofReal_mul_I _

private theorem compactProject_le_norm (h : ℤ) (z : ℂ) : compactProject h z ≤ ‖z‖ := by
  have hh := Complex.re_le_norm (compactRotate h * z)
  simpa only [compactProject, norm_mul, compactRotate_norm, one_mul] using hh

private theorem compactRotation_four (k : ℕ) :
    compactRotate (4 * (k : ℤ)) = (-Complex.I) ^ k := by
  have hm : (((-(Real.pi * ((4 * (k : ℤ) : ℤ) : ℝ) / 8) : ℝ) : ℂ) * Complex.I) =
      (k : ℂ) * (((-(Real.pi / 2) : ℝ) : ℂ) * Complex.I) := by push_cast; ring
  unfold compactRotate
  rw [hm, Complex.exp_nat_mul]
  congr 1
  apply Complex.ext
  · rw [Complex.exp_ofReal_mul_I_re, Real.cos_neg, Real.cos_pi_div_two, Complex.neg_re, Complex.I_re, neg_zero]
  · rw [Complex.exp_ofReal_mul_I_im, Real.sin_neg, Real.sin_pi_div_two, Complex.neg_im, Complex.I_im]

private def compactQuadrant (z : ℂ) : Fin 4 :=
  if |z.im| ≤ z.re then 0 else if |z.re| ≤ z.im then 1 else if |z.im| ≤ -z.re then 2 else 3

private theorem compactQuadrant_projection (z : ℂ) :
    ‖z‖ ≤ 1.415 * compactProject (4 * ((compactQuadrant z).val : ℤ)) z := by
  have hproj (k : Fin 4) :
      compactProject (4 * (k.val : ℤ)) z =
        if k = 0 then z.re else if k = 1 then z.im else if k = 2 then -z.re else -z.im := by
    unfold compactProject
    rw [compactRotation_four]
    fin_cases k <;> norm_num [pow_succ, Complex.mul_re, Complex.mul_im, Complex.I_re, Complex.I_im]
  rw [hproj]
  have hb (y : ℝ) (hy : 0 ≤ y) (hre : |z.re| ≤ y) (him : |z.im| ≤ y) : ‖z‖ ≤ 1.415 * y := by
    apply (sq_le_sq₀ (norm_nonneg _) (mul_nonneg (by norm_num) hy)).mp
    rw [Complex.sq_norm, Complex.normSq_apply]
    have h₁ := (sq_le_sq₀ (abs_nonneg z.re) hy).mpr hre
    have h₂ := (sq_le_sq₀ (abs_nonneg z.im) hy).mpr him
    rw [sq_abs] at h₁ h₂
    nlinarith only [h₁, h₂, sq_nonneg y]
  unfold compactQuadrant
  split
  · rename_i h
    simp only [ite_true]
    have hz := (abs_nonneg z.im).trans h
    exact hb z.re hz (by rw [abs_of_nonneg hz]) h
  · rename_i h
    split
    · rename_i h'
      have hz := (abs_nonneg z.re).trans h'
      simpa using hb z.im hz h' (by rw [abs_of_nonneg hz])
    · rename_i h'
      split
      · rename_i h''
        have hh := (abs_nonneg z.im).trans h''
        simpa using hb (-z.re) hh (by rw [abs_of_nonpos (by linarith)]) h''
      · rename_i h''
        have hy : z.im ≤ 0 := by
          by_contra! hy
          rw [abs_of_nonneg hy.le] at h h''
          have hh : |z.re| < z.im := abs_lt.mpr ⟨by linarith, by linarith⟩
          exact h' hh.le
        simpa using hb (-z.im) (by linarith)
          (abs_le.mpr (by rw [abs_of_nonpos hy] at h h''; constructor <;> linarith))
          (by rw [abs_of_nonpos hy])

private def compactIndex (q₁ q₂ : Fin 4) : Fin 7 :=
  if q₁ = 0 then 0 else if q₁ = 2 then 1 else if q₁ = 3 then 2 else ⟨q₂.val + 3, by omega⟩

private theorem compact_sector_check : ∀ q₁ q₂ : Fin 4,
    ∀ w ∈ (compactRow (compactIndex q₁ q₂)).sector,
      0 ≤ w.2.2 ∧ ((w.1 = 8 ∧ w.2.1 = 4 * (q₁.val : ℤ)) ∨
        (w.1 = 16 ∧ w.2.1 = 4 * (q₂.val : ℤ))) := by decide

private theorem compact_cap_check : ∀ j : Fin 7, ∀ t ∈ (compactRow j).caps,
    (∃ k : Fin 6, t.1 = 8 * ((k.val + 1 : ℕ) : ℤ)) ∧ 0 ≤ t.2 := by decide

private theorem compact_constants_positive : ∀ j : Fin 7,
    0 ≤ (compactRow j).a ∧ 0 ≤ (compactRow j).upper ∧ 0 ≤ (compactRow j).capTotal := by decide

private theorem compactProjection_pair {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (f h : ℤ) :
    atomicPairTest s w (fun i j => x i + x j) (quadratureWave f h) =
      compactProject h (compactColumn s w x f) := by
  unfold compactProject compactColumn atomicPairTest
  simp only [mul_sum, map_sum, ← Complex.reCLM_apply]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  have he : compactRotate h * atomPhase ((f : ℝ) / 4) (x i + x j) =
      Complex.exp (((Real.pi * (f : ℝ) * (x i + x j) / 4 - Real.pi * (h : ℝ) / 8 : ℝ) : ℂ) * Complex.I) := by
    unfold compactRotate atomPhase
    rw [← Complex.exp_add]
    congr 1
    push_cast
    ring
  rw [show compactRotate h * ((w i : ℂ) * (w j : ℂ) * atomPhase ((f : ℝ) / 4) (x i + x j)) =
      (w i : ℂ) * (w j : ℂ) * (compactRotate h * atomPhase ((f : ℝ) / 4) (x i + x j)) by ring,
    he]
  simp only [Complex.reCLM_apply, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    mul_zero, zero_mul, sub_zero, add_zero, Complex.exp_ofReal_mul_I_re, quadratureWave]

private theorem compactDifference_pair {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (f : ℤ) :
    atomicPairTest s w (fun i j => x i - x j) (quadratureWave f 0) = ‖compactColumn s w x f‖ := by
  have h := atomic_fourier_sum_difference s w x ((f : ℝ) / 4)
  rw [show ‖compactColumn s w x f‖ = ‖atomicFourier s w x ((f : ℝ) / 4)‖ ^ 2 from h.2]
  rw [← h.1]
  unfold atomicPairTest
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  congr 2
  unfold quadratureWave
  push_cast
  ring

private theorem atomicPairTest_meshWaveSum {ι : Type*} (s : Finset ι) (w : ι → ℝ) (x : ι → ι → ℝ)
    (ws : List WaveTerm) :
    atomicPairTest s w x (meshWaveSum ws) =
      (ws.map fun p => (p.2.2 : ℝ) * atomicPairTest s w x (quadratureWave p.1 p.2.1)).sum := by
  induction ws with
  | nil => simp [meshWaveSum, atomicPairTest]
  | cons p ps ih =>
    have he : meshWaveSum (p :: ps) =
        fun t => (p.2.2 : ℝ) * quadratureWave p.1 p.2.1 t + meshWaveSum ps t := by
      funext t
      simp only [meshWaveSum, List.map_cons, List.sum_cons, meshWave, quadratureWave]
    rw [he, atomicPairTest_add, atomicPairTest_smul, ih]
    rfl

private theorem compactDifference_even (r : QuadraticRow) (x : ℝ) :
    meshWaveSum r.difference (-x) = meshWaveSum r.difference x := by
  have he (f a : ℤ) : meshWave (f, 0, a) (-x) = meshWave (f, 0, a) x := by
    simp only [meshWave, Int.cast_zero, mul_zero, zero_div, sub_zero,
      mul_neg, neg_div, Real.cos_neg]
  simp only [meshWaveSum, QuadraticRow.difference, List.map_append, List.map_map, Function.comp_def, he]

private theorem compactNegResidual (r : QuadraticRow) (x : ℝ) :
    meshWaveSum r.negResidual x = -meshWaveSum r.residual x := by
  unfold QuadraticRow.negResidual meshWaveSum
  induction r.residual with
  | nil => simp
  | cons p ps ih =>
    simp only [List.map_cons, List.sum_cons, meshWave, Int.cast_neg, neg_mul] at ih ⊢
    linarith only [ih]

private theorem compactWaveSum_continuous (ws : List WaveTerm) : Continuous (meshWaveSum ws) := by
  induction ws with
  | nil => exact continuous_const
  | cons p ps ih =>
    have hc : Continuous (meshWave p) := by unfold meshWave; fun_prop
    exact hc.add ih

private theorem list_sum_mul_le {α : Type*} (s : List α) (f g : α → ℝ)
    (h : ∀ a ∈ s, f a ≤ g a) : (s.map f).sum ≤ (s.map g).sum := by
  induction s with
  | nil => simp
  | cons a as ih =>
    simp only [List.map_cons, List.sum_cons]
    exact add_le_add (h a (by simp)) (ih (fun b hb => h b (by simp [hb])))

private theorem list_sum_mul_right {α : Type*} (s : List α) (f : α → ℝ) (c : ℝ) :
    (s.map (fun a => f a * c)).sum = (s.map f).sum * c := by
  induction s with
  | nil => simp
  | cons a s ih => simp only [List.map_cons, List.sum_cons, ih, add_mul]

private theorem compactColumn_le_bound {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1) (e : ℝ) (he : 0 ≤ e)
    (hsmall : (∑ i ∈ s, w i) ^ 2 + 4 * e ≤ (111 : ℝ) / 100)
    (hcap : ∀ k : Fin 6, ‖compactColumn s w x (8 * ((k.val + 1 : ℕ) : ℤ))‖ ≤
      (∑ i ∈ s, w i) ^ 2 - 1 + 2 * e + 1 / 1000000)
    (hres : ∀ j : Fin 7, let r := compactRow j
      atomicPairTest s w (fun i j => x i + x j) (meshWaveSum r.residual) ≤
        -(r.integralLower : ℝ) + (r.upper : ℝ) * ((∑ i ∈ s, w i) ^ 2 - 1) +
          ((r.upper : ℝ) + 1500000) * e + 1) : False := by
  let Z := compactColumn s w x
  let j := compactIndex (compactQuadrant (Z 8)) (compactQuadrant (Z 16))
  let r := compactRow j
  let M := (∑ i ∈ s, w i) ^ 2
  let C := (r.caps.map fun (f, w) => (1000 * (w : ℝ)) * ‖Z f‖).sum
  let P := (r.sector.map fun (f, _, w) => (1000 * (w : ℝ)) * ‖Z f‖).sum
  let L := (r.lower.map fun (f, _, w) => (1000 * (w : ℝ)) * ‖Z f‖).sum
  have hdif : L - C - P ≤ (r.a : ℝ) * M := by
    have hb (a b : ι) (ha : a ∈ s) (hb : b ∈ s) : meshWaveSum r.difference (x a - x b) ≤ (r.a : ℝ) := by
      by_cases hh : 0 ≤ x a - x b
      · exact meshTest_upper (L := 1) (compact_difference_checks j) hh
          (by norm_num; linarith [(hx a ha).2, (hx b hb).1])
      · rw [← compactDifference_even]
        exact meshTest_upper (L := 1) (compact_difference_checks j) (by linarith)
          (by norm_num; linarith [(hx b hb).2, (hx a ha).1])
    have htest : atomicPairTest s w (fun i j => x i - x j) (meshWaveSum r.difference) ≤
        atomicPairTest s w (fun i j => x i - x j) (fun _ => (r.a : ℝ)) := by
      unfold atomicPairTest
      exact sum_le_sum fun a ha => sum_le_sum fun b hb' =>
        mul_le_mul_of_nonneg_left (hb a b ha hb') (mul_nonneg (hw a ha) (hw b hb'))
    rw [atomicPairTest_const, atomicPairTest_meshWaveSum] at htest
    simp only [QuadraticRow.difference, List.map_append, List.map_map, List.sum_append,
      Function.comp_def, Int.cast_mul, Int.cast_ofNat, Int.cast_neg, compactDifference_pair] at htest
    have hneg (xs : List (ℤ × ℤ)) :
        (xs.map fun (f, w) => (-1000 : ℝ) * (w : ℝ) * ‖Z f‖).sum =
          -(xs.map fun (f, w) => (1000 : ℝ) * (w : ℝ) * ‖Z f‖).sum := by
      induction xs with
      | nil => simp
      | cons a as ih => simp only [List.map_cons, List.sum_cons, ih]; ring
    have hn (xs : List WaveTerm) :
        (xs.map fun (f, _, w) => (-1000 : ℝ) * (w : ℝ) * ‖Z f‖).sum =
          -(xs.map fun (f, _, w) => (1000 : ℝ) * (w : ℝ) * ‖Z f‖).sum := by
      induction xs with
      | nil => simp
      | cons a as ih => simp only [List.map_cons, List.sum_cons, ih]; ring
    change (r.caps.map (fun (f, w) => (-1000 : ℝ) * w * ‖Z f‖)).sum +
      (r.sector.map (fun (f, _, w) => (-1000 : ℝ) * w * ‖Z f‖)).sum +
      (r.lower.map (fun (f, _, w) => (1000 : ℝ) * w * ‖Z f‖)).sum ≤ (r.a : ℝ) * M at htest
    rw [hneg, hn] at htest
    linarith only [show -C + -P + L ≤ (r.a : ℝ) * M from htest]
  have hC : C ≤ (r.capTotal : ℝ) * (M - 1 + 2 * e + 1 / 1000000) := by
    have hh := list_sum_mul_le r.caps
      (fun (f, w) => 1000 * (w : ℝ) * ‖Z f‖)
      (fun (_, w) => 1000 * (w : ℝ) * (M - 1 + 2 * e + 1 / 1000000)) (by
        rintro ⟨f, w⟩ hz
        obtain ⟨⟨k, rfl⟩, hp⟩ := compact_cap_check j _ hz
        exact mul_le_mul_of_nonneg_left (hcap k) (by positivity))
    rw [list_sum_mul_right] at hh
    have hcast : (r.capTotal : ℝ) = (r.caps.map fun p => 1000 * (p.2 : ℝ)).sum := by
      unfold QuadraticRow.capTotal
      induction r.caps with
      | nil => simp
      | cons p ps ih => simp only [List.map_cons, List.sum_cons, Int.cast_add, Int.cast_mul, Int.cast_ofNat, ih]
    rw [hcast]
    exact hh
  have hP : P ≤ (r.sector.map fun (f, h, w) => (1415 * (w : ℝ)) * compactProject h (Z f)).sum := by
    apply list_sum_mul_le
    rintro ⟨f, h, w⟩ hz
    obtain ⟨hw, hq | hq⟩ := compact_sector_check (compactQuadrant (Z 8)) (compactQuadrant (Z 16)) _ hz
    · obtain ⟨rfl, rfl⟩ := hq
      have h := mul_le_mul_of_nonneg_left (compactQuadrant_projection (Z 8))
        (show 0 ≤ 1000 * (w : ℝ) by positivity)
      linarith only [h]
    · obtain ⟨rfl, rfl⟩ := hq
      have h := mul_le_mul_of_nonneg_left (compactQuadrant_projection (Z 16))
        (show 0 ≤ 1000 * (w : ℝ) by positivity)
      linarith only [h]
  have hL : (r.lower.map fun (f, h, w) => (1000 * (w : ℝ)) * compactProject h (Z f)).sum ≤ L := by
    apply list_sum_mul_le
    rintro ⟨f, h, w⟩ hz
    have hw := ((compact_lower_checks j).2 _ hz).2.2.1
    exact mul_le_mul_of_nonneg_left (compactProject_le_norm h (Z f)) (by positivity)
  have hSum : P - L ≤ atomicPairTest s w (fun i j => x i + x j) (meshWaveSum r.residual) := by
    rw [atomicPairTest_meshWaveSum]
    simp only [QuadraticRow.residual, List.map_append, List.map_map, List.sum_append,
      Function.comp_def, Int.cast_mul, Int.cast_ofNat, Int.cast_neg, compactProjection_pair]
    have hneg (xs : List WaveTerm) :
        (xs.map fun (f, h, w) => (-1000 : ℝ) * (w : ℝ) * compactProject h (Z f)).sum =
          -(xs.map fun (f, h, w) => (1000 : ℝ) * (w : ℝ) * compactProject h (Z f)).sum := by
      induction xs with
      | nil => simp
      | cons a as ih => simp only [List.map_cons, List.sum_cons, ih]; ring
    change P - L ≤ _ + (r.lower.map fun (f, h, w) =>
      (-1000 : ℝ) * (w : ℝ) * compactProject h (Z f)).sum
    rw [hneg]
    linarith only [hP, hL]
  have hR := hres j
  have hnum := compact_slack j
  have h₁ : 111 * (r.a : ℝ) + 11 * ((r.capTotal : ℝ) + (r.upper : ℝ)) + 10000 <
      100 * (r.integralLower : ℝ) := by exact_mod_cast hnum.1
  have h₂ : 2 * (r.capTotal : ℝ) + (r.upper : ℝ) + 1500000 ≤
      4 * ((r.a : ℝ) + (r.capTotal : ℝ) + (r.upper : ℝ)) := by exact_mod_cast hnum.2
  have h₃ : (r.capTotal : ℝ) ≤ 1000000 := by
    have hs : ∀ j : Fin 7, (compactRow j).capTotal ≤ 1000000 := by decide
    exact_mod_cast hs j
  have hp := compact_constants_positive j
  have hpos : 0 ≤ (r.a : ℝ) + (r.capTotal : ℝ) + (r.upper : ℝ) := by
    have h₀ : 0 ≤ (r.a : ℝ) := by exact_mod_cast hp.1
    have h₁ : 0 ≤ (r.capTotal : ℝ) := by exact_mod_cast hp.2.2
    have h₂ : 0 ≤ (r.upper : ℝ) := by exact_mod_cast hp.2.1
    linarith
  have hsmall' := mul_le_mul_of_nonneg_left hsmall hpos
  have h₂' := mul_le_mul_of_nonneg_right h₂ he
  change _ ≤ -(r.integralLower : ℝ) + (r.upper : ℝ) * (M - 1) +
    ((r.upper : ℝ) + 1500000) * e + 1 at hR
  change ((r.a : ℝ) + (r.capTotal : ℝ) + (r.upper : ℝ)) * (M + 4 * e) ≤ _ at hsmall'
  linarith only [hdif, hC, hSum, hR, h₁, h₂', h₃, hsmall']

private theorem compactWaveSum_integral (ws : List WaveTerm) :
    (∫ t in (0 : ℝ)..1, meshWaveSum ws t) =
      (ws.map fun w => (w.2.2 : ℝ) * ∫ t in (0 : ℝ)..1, quadratureWave w.1 w.2.1 t).sum := by
  induction ws with
  | nil => simp [meshWaveSum]
  | cons w ws ih =>
    have he : (fun t => meshWaveSum (w :: ws) t) =
        fun t => (w.2.2 : ℝ) * quadratureWave w.1 w.2.1 t + meshWaveSum ws t := by
      funext t
      simp only [meshWaveSum, List.map_cons, List.sum_cons, meshWave, quadratureWave]
    have hc : Continuous (fun t => (w.2.2 : ℝ) * quadratureWave w.1 w.2.1 t) := by
      unfold quadratureWave
      fun_prop
    rw [he, intervalIntegral.integral_add (hc.intervalIntegrable 0 1)
      ((compactWaveSum_continuous ws).intervalIntegrable 0 1), intervalIntegral.integral_const_mul, ih]
    rfl

private theorem compactEven_integral_zero (k : ℕ) (hk : 0 < k) (u : ℂ) :
    (∫ t in (0 : ℝ)..1, (u * atomPhase ((2 * k : ℕ) : ℝ) t).re) = 0 := by
  have hre (t : ℝ) : (u * atomPhase ((2 * k : ℕ) : ℝ) t).re =
      u.re * Real.cos (Real.pi * ((2 * k : ℕ) : ℝ) * t) -
      u.im * Real.sin (Real.pi * ((2 * k : ℕ) : ℝ) * t) := by
    rw [Complex.mul_re, atomPhase_re]
    unfold atomPhase
    rw [Complex.exp_ofReal_mul_I_im]
  have hcont (f : ℝ → ℝ) (hf : Continuous f) : IntervalIntegrable f MeasureTheory.volume 0 1 :=
    hf.intervalIntegrable 0 1
  have hEven : Even (2 * k) := ⟨k, by omega⟩
  simp only [hre]
  rw [intervalIntegral.integral_sub (hcont _ (by fun_prop)) (hcont _ (by fun_prop))]
  simp only [intervalIntegral.integral_const_mul, interval_cos_harmonic _ (by omega : 0 < 2 * k),
    interval_sin_harmonic _ (by omega : 0 < 2 * k), Even.neg_one_pow hEven, sub_self, zero_div, mul_zero]

private theorem compactSector_integral_zero (j : Fin 7) (w : WaveTerm) (hw : w ∈ (compactRow j).sector) :
    (∫ t in (0 : ℝ)..1, quadratureWave w.1 w.2.1 t) = 0 := by
  have hp : ∀ j : Fin 7, ∀ w ∈ (compactRow j).sector, w.1 = 8 ∨ w.1 = 16 := by decide
  have ht (t : ℝ) : quadratureWave w.1 w.2.1 t =
      (compactRotate w.2.1 * atomPhase ((w.1 : ℝ) / 4) t).re := by
    unfold compactRotate atomPhase quadratureWave
    rw [← Complex.exp_add, ← Complex.exp_ofReal_mul_I_re]
    congr 2
    push_cast
    ring
  simp only [ht]
  rcases hp j w hw with h | h
  · rw [h, show ((8 : ℤ) : ℝ) / 4 = ((2 * 1 : ℕ) : ℝ) by norm_num]
    exact compactEven_integral_zero 1 (by decide) _
  · rw [h, show ((16 : ℤ) : ℝ) / 4 = ((2 * 2 : ℕ) : ℝ) by norm_num]
    exact compactEven_integral_zero 2 (by decide) _

private theorem quadraticRow_integral_lower (j : Fin 7) :
    (compactRow j).integralLower ≤ -(∫ t in (0 : ℝ)..1, meshWaveSum (compactRow j).residual t) := by
  let r := compactRow j
  let I (w : WaveTerm) := ∫ t in (0 : ℝ)..1, quadratureWave w.1 w.2.1 t
  have hlow : (compactLowerSum r : ℝ) ≤ (r.lower.map fun w => 1000 * (w.2.2 : ℝ) * I w).sum := by
    have hcast : (compactLowerSum r : ℝ) =
        (r.lower.map fun w => 1000 * (w.2.2 : ℝ) * ((quadratureWaveApprox w.1 w.2.1 : ℝ) - 2 / 10000)).sum := by
      unfold compactLowerSum
      induction r.lower with
      | nil => simp
      | cons p ps ih =>
        simp only [List.map_cons, List.sum_cons, Rat.cast_add, Rat.cast_mul, Rat.cast_ofNat,
          Rat.cast_intCast, Rat.cast_sub, Rat.cast_div, ih]
    rw [hcast]
    apply list_sum_mul_le
    intro w hw
    obtain ⟨hf, _, hpos, _⟩ := (compact_lower_checks j).2 w hw
    have h := (abs_le.mp (quadratureWaveApprox_spec w.1 w.2.1 hf)).1
    exact mul_le_mul_of_nonneg_left (by dsimp [I]; linarith only [h]) (by positivity)
  have hc : (r.integralLower : ℝ) ≤ (compactLowerSum r : ℝ) := by exact_mod_cast (compact_lower_checks j).1
  have hsect : (r.sector.map fun w => 1415 * (w.2.2 : ℝ) * I w).sum = 0 := by
    apply List.sum_eq_zero
    intro a ha
    obtain ⟨w, hw, rfl⟩ := List.mem_map.mp ha
    rw [show I w = 0 from compactSector_integral_zero j w hw, mul_zero]
  have hneg : (r.lower.map fun w => (-1000 : ℝ) * (w.2.2 : ℝ) * I w).sum =
      -(r.lower.map fun w => 1000 * (w.2.2 : ℝ) * I w).sum := by
    induction r.lower with
    | nil => simp
    | cons a l ih => simp only [List.map_cons, List.sum_cons, ih]; ring
  rw [compactWaveSum_integral, QuadraticRow.residual]
  simp only [List.map_append, List.map_map, List.sum_append, Function.comp_def,
    Int.cast_mul, Int.cast_ofNat, Int.cast_neg]
  change (r.integralLower : ℝ) ≤ -((r.sector.map fun w => 1415 * (w.2.2 : ℝ) * I w).sum +
    (r.lower.map fun w => (-1000 : ℝ) * (w.2.2 : ℝ) * I w).sum)
  rw [hsect, hneg, zero_add, neg_neg]
  exact hc.trans hlow

private def compactProjectionTest (u : ℂ) (k : ℕ) (t : ℝ) : ℝ :=
  1 - (u * atomPhase ((2 * k : ℕ) : ℝ) t).re

private theorem compactProjectionTest_continuous (u : ℂ) (k : ℕ) :
    Continuous (compactProjectionTest u k) := by
  unfold compactProjectionTest atomPhase
  fun_prop

private theorem compactProjectionTest_bounds {u : ℂ} (hu : ‖u‖ = 1) (k : ℕ) (t : ℝ) :
    0 ≤ compactProjectionTest u k t ∧ compactProjectionTest u k t ≤ 2 := by
  have ha := Complex.abs_re_le_norm (u * atomPhase ((2 * k : ℕ) : ℝ) t)
  rw [norm_mul, hu, atomPhase_norm, one_mul] at ha
  obtain ⟨ha₀, ha₁⟩ := abs_le.mp ha
  unfold compactProjectionTest
  constructor <;> linarith

private theorem compactProjectionTest_integral (u : ℂ) (k : ℕ) (hk : 0 < k) :
    (∫ t in (0 : ℝ)..1, compactProjectionTest u k t) = 1 := by
  unfold compactProjectionTest
  have hc : Continuous (fun t => (u * atomPhase ((2 * k : ℕ) : ℝ) t).re) := by
    unfold atomPhase
    fun_prop
  rw [intervalIntegral.integral_sub (continuous_const.intervalIntegrable 0 1) (hc.intervalIntegrable 0 1),
    compactEven_integral_zero k hk, intervalIntegral.integral_const]
  simp

private theorem compactProjectionTest_pair {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (u : ℂ) (k : ℕ) :
    atomicPairTest s w (fun i j => x i + x j) (compactProjectionTest u k) =
      (∑ i ∈ s, w i) ^ 2 - (u * compactColumn s w x (8 * (k : ℤ))).re := by
  unfold compactProjectionTest
  rw [atomicPairTest_sub, atomicPairTest_const, one_mul]
  congr 1
  unfold atomicPairTest compactColumn
  simp only [mul_sum, ← Complex.reCLM_apply, map_sum]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  have he : (((8 * (k : ℤ) : ℤ) : ℝ) / 4) = ((2 * k : ℕ) : ℝ) := by push_cast; ring
  rw [he]
  have hm (z : ℂ) : u * ((w i : ℂ) * (w j : ℂ) * z) = (w i : ℂ) * (w j : ℂ) * (u * z) := by ring
  rw [hm]
  simp only [Complex.reCLM_apply, Complex.mul_re, Complex.mul_im, Complex.ofReal_re,
    Complex.ofReal_im, mul_zero, zero_mul, sub_zero, add_zero]

private def clampTwo (t : ℝ) : ℝ := max 0 (min 2 t)

private theorem clampTwo_spec (t : ℝ) :
    0 ≤ clampTwo t ∧ clampTwo t ≤ 2 ∧ (0 ≤ t → t ≤ 2 → clampTwo t = t) := by
  unfold clampTwo
  refine ⟨le_max_left _ _, max_le (by norm_num) (min_le_left _ _), ?_⟩
  intro h₀ h₂
  rw [min_eq_right h₂, max_eq_right h₀]

private theorem clampTwo_lipschitz (t u : ℝ) :
    |clampTwo t - clampTwo u| ≤ |t - u| := by
  unfold clampTwo
  rw [abs_le]
  rcases le_total t u with h | h
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    constructor <;> simp only [max_def, min_def] <;> split_ifs <;> linarith
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    constructor <;> simp only [max_def, min_def] <;> split_ifs <;> linarith

private def waveLipschitz (ws : List WaveTerm) : ℤ :=
  (ws.map fun w => (w.2.2.natAbs : ℤ) * (w.1.natAbs : ℤ)).sum

private theorem waveLipschitz_bound (ws : List WaveTerm) (t u : ℝ) :
    |meshWaveSum ws t - meshWaveSum ws u| ≤ (waveLipschitz ws : ℝ) * |t - u| := by
  induction ws with
  | nil => simp [meshWaveSum, waveLipschitz]
  | cons p ps ih =>
    have hc : |meshWave p t - meshWave p u| ≤ |(p.2.2 : ℝ)| * |(p.1 : ℝ)| * |t - u| := by
      unfold meshWave
      rw [← mul_sub, abs_mul]
      rw [mul_assoc |(p.2.2 : ℝ)| |(p.1 : ℝ)| |t - u|]
      apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
      refine (Real.abs_cos_sub_cos_le _ _).trans ?_
      rw [show Real.pi * (p.1 : ℝ) * t / 4 - Real.pi * (p.2.1 : ℝ) / 8 -
          (Real.pi * (p.1 : ℝ) * u / 4 - Real.pi * (p.2.1 : ℝ) / 8) =
        Real.pi / 4 * (p.1 : ℝ) * (t - u) by ring, abs_mul, abs_mul, abs_of_pos (by positivity)]
      have hpi : Real.pi / 4 ≤ 1 := by linarith [Real.pi_lt_d2]
      have h := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hpi (abs_nonneg (p.1 : ℝ)))
        (abs_nonneg (t - u))
      simpa only [one_mul] using h
    simp only [meshWaveSum, waveLipschitz, List.map_cons, List.sum_cons, Int.cast_add,
      Int.cast_mul, Int.cast_natCast] at ih ⊢
    have hp : (p.2.2.natAbs : ℝ) = |(p.2.2 : ℝ)| := by simp
    have hf : (p.1.natAbs : ℝ) = |(p.1 : ℝ)| := by simp
    rw [hp, hf, show meshWave p t + (List.map (fun w => meshWave w t) ps).sum -
        (meshWave p u + (List.map (fun w => meshWave w u) ps).sum) =
      (meshWave p t - meshWave p u) + ((List.map (fun w => meshWave w t) ps).sum -
        (List.map (fun w => meshWave w u) ps).sum) by ring]
    linarith only [abs_add_le (meshWave p t - meshWave p u)
      ((List.map (fun w => meshWave w t) ps).sum - (List.map (fun w => meshWave w u) ps).sum), hc, ih]

private theorem compactProjectionTest_lipschitz {u : ℂ} (hu : ‖u‖ = 1) {k : ℕ} (hk : k ≤ 6)
    (x y : ℝ) : |compactProjectionTest u k x - compactProjectionTest u k y| ≤ 100 * |x - y| := by
  have he : compactProjectionTest u k x - compactProjectionTest u k y =
      -(u * (atomPhase ((2 * k : ℕ) : ℝ) x - atomPhase ((2 * k : ℕ) : ℝ) y)).re := by
    unfold compactProjectionTest
    rw [mul_sub, Complex.sub_re]
    ring
  rw [he, abs_neg]
  apply (Complex.abs_re_le_norm _).trans
  rw [norm_mul, hu, one_mul]
  apply (atomPhase_lipschitz _ _ _ (by positivity)).trans
  apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
  have hkR : (k : ℝ) ≤ 6 := by exact_mod_cast hk
  push_cast
  nlinarith [Real.pi_lt_d2, Real.pi_pos, mul_nonneg Real.pi_pos.le (sub_nonneg.mpr hkR)]

/-- The compact seven-row quadratic dual excludes squared mass at most `111/100`
for any nonnegative atomic measure on `[0, 1]` whose convolution dominates uniform
interval measure up to `10⁻⁶` on `10⁹`-bounded, `10⁹`-Lipschitz continuous tests. -/
theorem atomic_approx_dominating_111 {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1)
    (hDom : ∀ f : ℝ → ℝ, Continuous f → (∀ t, 0 ≤ f t) → (∀ t, f t ≤ 10 ^ 9) →
      (∀ t u, |f t - f u| ≤ 10 ^ 9 * |t - u|) →
      (∫ t in (0 : ℝ)..1, f t) ≤ atomicPairTest s w (fun i j => x i + x j) f + 1 / 1000000) :
    (111 : ℝ) / 100 < (∑ i ∈ s, w i) ^ 2 := by
  by_contra! hh
  apply compactColumn_le_bound s w x hw hx 0 (by norm_num)
    (by simpa only [mul_zero, add_zero] using hh)
  · intro k
    let Z := compactColumn s w x (8 * ((k.val + 1 : ℕ) : ℤ))
    obtain ⟨u, hu, hproj⟩ := unit_fourier_projection Z
    have h := hDom (compactProjectionTest u (k.val + 1)) (compactProjectionTest_continuous _ _)
      (fun t => (compactProjectionTest_bounds hu _ t).1)
      (fun t => (compactProjectionTest_bounds hu _ t).2.trans (by norm_num))
      (fun t u => (compactProjectionTest_lipschitz hu (by omega) t u).trans
        (mul_le_mul_of_nonneg_right (by norm_num) (abs_nonneg _)))
    rw [compactProjectionTest_integral _ _ (by omega), compactProjectionTest_pair, show
      compactColumn s w x (8 * ((k.val + 1 : ℕ) : ℤ)) = Z from rfl, hproj] at h
    linarith
  · intro j
    let r := compactRow j
    let V := meshWaveSum r.residual
    let f := fun t => (r.upper : ℝ) - V (clampTwo t)
    let g := fun t => (r.upper : ℝ) - V t
    have hclip : Continuous clampTwo := by unfold clampTwo; fun_prop
    have hf : Continuous f := continuous_const.sub ((compactWaveSum_continuous _).comp hclip)
    have hreg : ∀ j : Fin 7, 0 ≤ waveLipschitz (compactRow j).residual ∧
        waveLipschitz (compactRow j).residual ≤ 10 ^ 9 ∧ (compactRow j).upper ≤ 1000000 := by decide
    have hB₀ : (0 : ℝ) ≤ waveLipschitz r.residual := by exact_mod_cast (hreg j).1
    have hB₁ : (waveLipschitz r.residual : ℝ) ≤ 10 ^ 9 := by exact_mod_cast (hreg j).2.1
    have hB₂ : (r.upper : ℝ) ≤ 1000000 := by exact_mod_cast (hreg j).2.2
    have h := hDom f hf (fun t => sub_nonneg.mpr (meshTest_upper (compact_residual_checks j)
      (clampTwo_spec t).1 (by simpa using (clampTwo_spec t).2.1))) (fun t => by
        have hn := meshTest_upper (compact_neg_residual_checks j) (clampTwo_spec t).1
          (show clampTwo t ≤ (2 : ℕ) by simpa using (clampTwo_spec t).2.1)
        rw [compactNegResidual] at hn
        dsimp [f, V]
        norm_num at hn ⊢
        linarith only [hn, hB₂]) (fun t u => by
          have hw := waveLipschitz_bound r.residual (clampTwo t) (clampTwo u)
          have hz := mul_le_mul hB₁ (clampTwo_lipschitz t u) (abs_nonneg _) (by positivity : (0 : ℝ) ≤ 10 ^ 9)
          dsimp [f]
          rw [show (r.upper : ℝ) - V (clampTwo t) - ((r.upper : ℝ) - V (clampTwo u)) =
            -(V (clampTwo t) - V (clampTwo u)) by ring, abs_neg]
          exact hw.trans hz)
    have he (t : ℝ) (ht : 0 ≤ t) (ht' : t ≤ 2) : f t = g t := by
      dsimp [f, g]
      rw [(clampTwo_spec t).2.2 ht ht']
    have hinter : (∫ t in (0 : ℝ)..1, f t) = ∫ t in (0 : ℝ)..1, g t := by
      apply intervalIntegral.integral_congr
      intro t ht
      rw [Set.uIcc_of_le zero_le_one] at ht
      exact he t ht.1 (ht.2.trans (by norm_num))
    have hpair : atomicPairTest s w (fun i j => x i + x j) f =
        atomicPairTest s w (fun i j => x i + x j) g := by
      unfold atomicPairTest
      apply sum_congr rfl
      intro i hi
      apply sum_congr rfl
      intro k hk
      rw [he _ (add_nonneg (hx i hi).1 (hx k hk).1) (by linarith [(hx i hi).2, (hx k hk).2])]
    rw [hinter, hpair] at h
    have hc := (compactWaveSum_continuous r.residual).intervalIntegrable (μ := MeasureTheory.volume) (0 : ℝ) 1
    unfold g at h
    rw [intervalIntegral.integral_sub (continuous_const.intervalIntegrable 0 1) hc,
      intervalIntegral.integral_const, atomicPairTest_sub, atomicPairTest_const] at h
    simp only [sub_zero, one_smul] at h
    have hI := quadraticRow_integral_lower j
    change (r.integralLower : ℝ) ≤ -(∫ t in (0 : ℝ)..1, V t) at hI
    change atomicPairTest s w (fun i j => x i + x j) V ≤ _
    linarith only [h, hI]

/-- Quantitative finite transfer from interval convolution bounds to the strengthened bit-count threshold. -/
theorem binaryOnes_eventually_strict_111_of_interval {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i) {κ : ℝ} (hκ : 0 < κ)
    (hinterval : ∀ ε > 0, ∃ D P : ℝ, 0 ≤ D ∧ 0 ≤ P ∧ ∀ N u v : ℕ, u ≤ v → v ≤ N →
      κ * ((v : ℝ) - u) ≤ (binaryPairs a v : ℝ) - binaryPairs a u +
        ε * N + D * (binaryOnes a N : ℝ) + P) :
    ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((111 : ℝ) / 100 * κ) < (binaryOnes a N : ℝ) / Real.sqrt N := by
  let ρ := Real.sqrt ((111 : ℝ) / 100 * κ)
  let τ := Real.sqrt κ
  have hτ : 0 < τ := Real.sqrt_pos.mpr hκ
  have hτ₂ : τ ^ 2 = κ := Real.sq_sqrt hκ.le
  have hρ : 0 ≤ ρ := Real.sqrt_nonneg _
  have hρ₂ : ρ ^ 2 = (111 : ℝ) / 100 * κ := Real.sq_sqrt (by positivity)
  have hlarge := binarySumTest_eventually_lower ha₀ ha hκ.le hinterval hρ
    (show (0 : ℝ) ≤ 10 ^ 9 by norm_num) (show (0 : ℝ) ≤ 10 ^ 9 by norm_num)
    (show 0 < κ / 1000000 by positivity)
  filter_upwards [hlarge] with N hN
  obtain ⟨hN, htest⟩ := hN
  by_contra! hsmall
  let s := range (N + 1)
  let w (i : ℕ) := binaryAtomWeight a N i / τ
  let x := binaryAtomLocation N
  have hw (i : ℕ) : 0 ≤ w i := div_nonneg
    (div_nonneg (by exact_mod_cast ha i) (Real.sqrt_nonneg _)) hτ.le
  have hx (i : ℕ) (hi : i ∈ s) : 0 ≤ x i ∧ x i ≤ 1 := by
    have hi' : (i : ℝ) ≤ N := by
      exact_mod_cast (show i ≤ N by have := mem_range.mp hi; omega)
    have hp : (0 : ℝ) < N := by exact_mod_cast hN
    exact ⟨div_nonneg (by positivity) hp.le, (div_le_one hp).mpr hi'⟩
  have hscaled (f : ℝ → ℝ) : atomicPairTest s w (fun i j => x i + x j) f = binarySumTest a N f / κ := by
    unfold binarySumTest atomicPairTest
    dsimp only [w, s, x]
    rw [Finset.sum_div]
    apply sum_congr rfl
    intro i _
    rw [Finset.sum_div]
    apply sum_congr rfl
    intro j _
    rw [div_mul_div_comm, ← pow_two, hτ₂, div_mul_eq_mul_div]
  have hex := atomic_approx_dominating_111 s w x (fun i _ => hw i) hx (by
    intro f hc hf hb hl
    have hh := htest hsmall f hc hf hb hl
    rw [hscaled]
    rw [show binarySumTest a N f / κ + 1 / 1000000 =
      (binarySumTest a N f + κ / 1000000) / κ by field_simp]
    apply (le_div_iff₀ hκ).mpr
    linarith only [hh])
  have hm : (∑ i ∈ s, w i) = ((binaryOnes a N : ℝ) / Real.sqrt N) / τ := by
    simp only [w, s, ← sum_div, binary_atom_mass a ha₀ N]
  have hmass : (∑ i ∈ s, w i) ≤ ρ / τ := by
    rw [hm]
    exact div_le_div_of_nonneg_right hsmall hτ.le
  have hsq := (sq_le_sq₀ (sum_nonneg (fun i _ => hw i)) (div_nonneg hρ hτ.le)).mpr hmass
  rw [div_pow, hρ₂, hτ₂, mul_div_cancel_right₀ _ hκ.ne'] at hsq
  exact (not_le_of_gt hex) hsq

private theorem quadratic_binaryOnes_strict_111_of_dyadic {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1)
    (hy : Irrational y) (hRidout : RidoutDyadic y) (r q : ℕ) (hq : 0 < q) {B C : ℤ}
    (hquad : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * y ^ 2 + (B : ℝ) * y + C = 0) :
    ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((111 : ℝ) / 100 * doublingKappa q) <
        (binaryOnes (binaryCoefficient y) N : ℝ) / Real.sqrt N :=
  binaryOnes_eventually_strict_111_of_interval (a := binaryCoefficient y) rfl
    (fun i => (binaryCoefficient_bounds y i).1)
    (doublingKappa_pos hq)
    (fun _ hε => binaryPairs_interval_of_dyadic hy₀ hy₁ hy hRidout r q hq hquad hε)

/-- The strict lower bound holds for each of the two canonical binary digits
of an irrational root of an integral quadratic with leading coefficient 2^r q. -/
theorem quadratic_binary_digits_strict_111_of_dyadic {x : ℝ} (hx : Irrational x) (hR : RidoutDyadic x)
    (r q : ℕ) (hq : 0 < q) {B C : ℤ}
    (hquad : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * x ^ 2 + (B : ℝ) * x + C = 0) :
    ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((111 : ℝ) / 100 * doublingKappa q) < (wordCount 2 1 x e N : ℝ) / Real.sqrt N := by
  let z : ℤ := ⌊x⌋
  let y := Int.fract x
  have he : y = x + ((-z : ℤ) : ℝ) := by simp [y, z, Int.fract, sub_eq_add_neg]
  have hy : Irrational y := by
    rw [he]
    simpa [add_comm] using hx.ratCast_add ((-z : ℤ) : ℚ)
  have hy₀ : 0 < y := by
    by_contra! hh
    have hz : y = 0 := le_antisymm hh (Int.fract_nonneg _)
    exact (hy.ne_int 0) (by simpa using hz)
  have hy₁ : y < 1 := Int.fract_lt_one x
  have hyR : RidoutDyadic y := by rw [he]; exact ridoutDyadic_add_int hR (-z)
  let A : ℤ := 2 ^ r * (q : ℤ)
  let B' := 2 * A * z + B
  let C' := A * z ^ 2 + B * z + C
  have hq' : (A : ℝ) * x ^ 2 + (B : ℝ) * x + C = 0 := by
    simpa only [A, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_natCast] using hquad
  have hqY : (A : ℝ) * y ^ 2 + (B' : ℝ) * y + C' = 0 := by
    rw [he]
    simp only [B', C', Int.cast_add, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_neg]
    linear_combination hq'
  have hqY' : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * y ^ 2 + (B' : ℝ) * y + C' = 0 := by
    simpa only [A, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_natCast] using hqY
  intro e he₂
  have he01 : e = 0 ∨ e = 1 := by omega
  rcases he01 with rfl | rfl
  · let t := 1 - y
    have ht : Irrational t := by simpa [t] using hy.ratCast_sub (1 : ℚ)
    have htR : RidoutDyadic t := by
      simpa [t, sub_eq_add_neg, add_comm] using ridoutDyadic_add_int (ridoutDyadic_neg hyR) 1
    have htquad : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * t ^ 2 +
        ((-2 * A - B' : ℤ) : ℝ) * t + ((A + B' + C' : ℤ) : ℝ) = 0 := by
      simp only [t, A, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_natCast,
        Int.cast_add, Int.cast_sub, Int.cast_neg] at hqY ⊢
      linear_combination hqY
    have hcount (N : ℕ) : binaryOnes (binaryCoefficient t) N = (wordCount 2 1 x 0 N : ℤ) := by
      have heq : t = (2 - x) + ((z - 1 : ℤ) : ℝ) := by
        dsimp [t]
        rw [he]
        push_cast
        ring
      rw [heq, binaryOnes_add_int, binaryOnes_complement_eq_zero_count hx]
    have h := quadratic_binaryOnes_strict_111_of_dyadic (show 0 < t by dsimp [t]; linarith)
      (show t < 1 by dsimp [t]; linarith) ht htR r q hq htquad
    simpa only [hcount, Int.cast_natCast] using h
  · have h := quadratic_binaryOnes_strict_111_of_dyadic hy₀ hy₁ hy hyR r q hq hqY'
    have hcount (N : ℕ) : binaryOnes (binaryCoefficient y) N = (wordCount 2 1 x 1 N : ℤ) := by
      rw [he, binaryOnes_add_int, binaryOnes_eq_one_count]
    simpa only [hcount, Int.cast_natCast] using h

/-- Both greedy binary digits of √2 satisfy the strict monic bound under Ridout. -/
theorem sqrt_two_binary_digits_strict_111_of_dyadic (hR : RidoutDyadic (Real.sqrt 2)) :
    ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((222 : ℝ) / 100) < (wordCount 2 1 (Real.sqrt 2) e N : ℝ) / Real.sqrt N := by
  have h := quadratic_binary_digits_strict_111_of_dyadic irrational_sqrt_two hR 0 1 (by decide)
    (B := 0) (C := -2) (by norm_num)
  norm_num [doublingKappa_one] at h ⊢
  exact h

/-- Both greedy binary digits of the golden ratio satisfy the strict monic bound under Ridout. -/
theorem golden_ratio_binary_digits_strict_111_of_dyadic (hR : RidoutDyadic goldenRatio) :
    ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((222 : ℝ) / 100) < (wordCount 2 1 goldenRatio e N : ℝ) / Real.sqrt N := by
  have h₅ : Irrational (Real.sqrt 5) := (show Nat.Prime 5 by decide).irrational_sqrt
  have hφ : Irrational goldenRatio := by
    simpa [goldenRatio] using (h₅.ratCast_add (1 : ℚ)).div_ratCast (q := 2) (by norm_num)
  have h := quadratic_binary_digits_strict_111_of_dyadic hφ hR 0 1 (by decide)
    (B := -1) (C := -1) (by
      unfold goldenRatio
      norm_num
      nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)])
  norm_num [doublingKappa_one] at h ⊢
  exact h

/-- The midpoint of cell `j` in the grid of `N` equal intervals. -/
def gridMidpoint (N j : ℕ) : ℝ := ((j : ℝ) + 1 / 2) / N

/-- The average of a test function over the midpoint grid. -/
def midpointTest (N : ℕ) (f : ℝ → ℝ) : ℝ := (∑ j ∈ range N, f (gridMidpoint N j)) / N

private theorem midpointTest_sub (N : ℕ) (f g : ℝ → ℝ) :
    midpointTest N (fun t => f t - g t) = midpointTest N f - midpointTest N g := by
  simp only [midpointTest, sum_sub_distrib, sub_div]

private theorem midpointTest_const (N : ℕ) (hN : 0 < N) (c : ℝ) :
    midpointTest N (fun _ => c) = c := by
  simp only [midpointTest, sum_const, card_range, nsmul_eq_mul]
  exact mul_div_cancel_left₀ _ (by positivity)

private theorem midpointTest_meshWaveSum (N : ℕ) (ws : List WaveTerm) :
    midpointTest N (meshWaveSum ws) =
      (ws.map (fun (f, h, w) => (w : ℝ) * midpointTest N (quadratureWave f h))).sum := by
  induction ws with
  | nil => simp [midpointTest, meshWaveSum]
  | cons p ps ih =>
    have he : meshWaveSum (p :: ps) = fun t =>
        (p.2.2 : ℝ) * quadratureWave p.1 p.2.1 t + meshWaveSum ps t := by
      funext t
      simp only [meshWaveSum, List.map_cons, List.sum_cons, meshWave, quadratureWave]
    rw [he]
    simp only [midpointTest, sum_add_distrib, ← mul_sum, add_div, mul_div_assoc, List.map_cons,
      List.sum_cons] at ih ⊢
    exact congrArg (fun v => (p.2.2 : ℝ) * ((∑ j ∈ range N, quadratureWave p.1 p.2.1 (gridMidpoint N j)) / N)
      + v) ih

private theorem midpoint_cos_sum (N : ℕ) (hN : 0 < N) (a b : ℝ) :
    (2 * (N : ℝ) * Real.sin (a / (2 * N))) * midpointTest N (fun t => Real.cos (a * t - b)) =
      Real.sin (a - b) - Real.sin (-b) := by
  have hNR : (0 : ℝ) < N := by exact_mod_cast hN
  have he (j : ℕ) :
      2 * Real.sin (a / (2 * N)) * Real.cos (a * gridMidpoint N j - b) =
        Real.sin (a * ((j + 1 : ℕ) : ℝ) / N - b) - Real.sin (a * (j : ℝ) / N - b) := by
    have h₁ : a * ((j + 1 : ℕ) : ℝ) / N - b = (a * gridMidpoint N j - b) + a / (2 * N) := by
      unfold gridMidpoint
      push_cast
      field_simp
      ring
    have h₀ : a * (j : ℝ) / N - b = (a * gridMidpoint N j - b) - a / (2 * N) := by
      unfold gridMidpoint
      field_simp
      ring
    rw [h₁, h₀, Real.sin_add (a * gridMidpoint N j - b) (a / (2 * N)),
      Real.sin_sub (a * gridMidpoint N j - b) (a / (2 * N))]
    ring
  have htel (K : ℕ) : (∑ j ∈ range K, 2 * Real.sin (a / (2 * N)) *
      Real.cos (a * gridMidpoint N j - b)) = Real.sin (a * (K : ℝ) / N - b) - Real.sin (-b) := by
    induction K with
    | zero => simp
    | succ K ih => rw [sum_range_succ, ih, he]; ring
  have h := htel N
  rw [mul_div_cancel_right₀ _ hNR.ne', ← mul_sum] at h
  unfold midpointTest
  rw [← h]
  field_simp

private theorem midpoint_wave_compare (N : ℕ) (hN : 7 ≤ N) {f : ℤ}
    (hf : 0 < f) (hf' : f ≤ 48) (h : ℤ) :
    ∃ c : ℝ, 0 < c ∧ c ≤ 1 ∧ (∫ t in (0 : ℝ)..1, quadratureWave f h t) =
      c * midpointTest N (quadratureWave f h) := by
  let a := Real.pi * (f : ℝ) / 4
  let b := Real.pi * (h : ℝ) / 8
  have hfR : (0 : ℝ) < f := by exact_mod_cast hf
  have hfR' : (f : ℝ) ≤ 48 := by exact_mod_cast hf'
  have hnR : (7 : ℝ) ≤ N := by exact_mod_cast hN
  have ha : 0 < a := by dsimp [a]; positivity
  have hv₀ : 0 < a / (2 * (N : ℝ)) := by positivity
  have hv₁ : a / (2 * (N : ℝ)) < Real.pi := by
    rw [div_lt_iff₀ (by positivity)]
    dsimp [a]
    have h := mul_lt_mul_of_pos_left (show (f : ℝ) / 4 < 2 * (N : ℝ) by linarith) Real.pi_pos
    linarith only [h]
  let c := 2 * (N : ℝ) * Real.sin (a / (2 * N)) / a
  refine ⟨c, div_pos (mul_pos (by positivity) (Real.sin_pos_of_pos_of_lt_pi hv₀ hv₁)) ha, ?_, ?_⟩
  · apply (div_le_one ha).mpr
    have hs := mul_le_mul_of_nonneg_left (Real.sin_le hv₀.le) (by positivity : 0 ≤ 2 * (N : ℝ))
    rw [mul_div_cancel₀ _ (by positivity : 2 * (N : ℝ) ≠ 0)] at hs
    exact hs
  · rw [quadratureWave_integral f h hf]
    have he : quadratureWave f h = fun t => Real.cos (a * t - b) := by
      funext t
      unfold quadratureWave a b
      congr 2
      ring
    have hh := midpoint_cos_sum N (by omega) a b
    rw [← he] at hh
    change 4 / (Real.pi * (f : ℝ)) * (Real.sin (a - b) - Real.sin (-b)) = _
    rw [← hh]
    unfold c a
    field_simp

private theorem midpoint_projectionTest (N : ℕ) (hN : 7 ≤ N) (u : ℂ) {k : ℕ}
    (hk : 0 < k) (hk' : k ≤ 6) :
    midpointTest N (compactProjectionTest u k) = 1 := by
  have hfreq : 0 < 8 * (k : ℤ) := by exact_mod_cast (show 0 < 8 * k by omega)
  have hfreq' : 8 * (k : ℤ) ≤ 48 := by exact_mod_cast (show 8 * k ≤ 48 by omega)
  have he (h : ℤ) : midpointTest N (quadratureWave (8 * (k : ℤ)) h) = 0 := by
    obtain ⟨c, hc, _, hh⟩ := midpoint_wave_compare N hN hfreq hfreq' h
    have hq := quadratureWave_integral (8 * (k : ℤ)) h hfreq
    have harg : Real.pi * ((8 * (k : ℤ) : ℤ) : ℝ) / 4 - Real.pi * (h : ℝ) / 8 =
        -(Real.pi * (h : ℝ) / 8) + (k : ℤ) * (2 * Real.pi) := by push_cast; ring
    rw [harg, Real.sin_add_int_mul_two_pi, sub_self, mul_zero] at hq
    rw [hq] at hh
    exact ((mul_eq_zero.mp hh.symm).resolve_left hc.ne')
  have ht (x : ℝ) : (u * atomPhase ((2 * k : ℕ) : ℝ) x).re =
      u.re * quadratureWave (8 * (k : ℤ)) 0 x - u.im * quadratureWave (8 * (k : ℤ)) 4 x := by
    unfold atomPhase quadratureWave
    rw [Complex.mul_re, Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_im]
    push_cast
    rw [show Real.pi * 0 / 8 = 0 by ring, sub_zero, show Real.pi * 4 / 8 = Real.pi / 2 by ring,
      Real.cos_sub_pi_div_two]
    congr 3 <;> ring
  unfold compactProjectionTest
  rw [midpointTest_sub, midpointTest_const _ (by omega)]
  simp only [ht]
  have hm (d : ℝ) (f : ℝ → ℝ) :
      midpointTest N (fun t => d * f t) = d * midpointTest N f := by
    simp only [midpointTest, ← mul_sum, mul_div_assoc]
  rw [midpointTest_sub, hm, hm, he, he, mul_zero, mul_zero, sub_zero, sub_zero]

private theorem midpoint_residual_le (N : ℕ) (hN : 7 ≤ N) (j : Fin 7) :
    midpointTest N (meshWaveSum (compactRow j).residual) ≤ -((compactRow j).integralLower : ℝ) := by
  let r := compactRow j
  have hlow : (compactLowerSum r : ℝ) ≤
      (r.lower.map fun w => 1000 * (w.2.2 : ℝ) * midpointTest N (quadratureWave w.1 w.2.1)).sum := by
    have hcast : (compactLowerSum r : ℝ) =
        (r.lower.map fun w => (1000 : ℝ) * (w.2.2 : ℝ) *
          ((quadratureWaveApprox w.1 w.2.1 : ℝ) - 2 / 10000)).sum := by
      unfold compactLowerSum
      induction r.lower with
      | nil => simp
      | cons p ps ih => simp only [List.map_cons, List.sum_cons, Rat.cast_add, Rat.cast_mul,
          Rat.cast_ofNat, Rat.cast_intCast, Rat.cast_sub, Rat.cast_div, ih]
    rw [hcast]
    apply list_sum_mul_le
    intro w hw
    obtain ⟨hf, hf', hn, hq⟩ := (compact_lower_checks j).2 w hw
    obtain ⟨c, hc, hc', he⟩ := midpoint_wave_compare N hN hf hf' w.2.1
    have hap := (abs_le.mp (quadratureWaveApprox_spec w.1 w.2.1 hf)).1
    have hq' : (2 : ℝ) / 10000 ≤ quadratureWaveApprox w.1 w.2.1 := by
      have hcast := Rat.cast_mono (K := ℝ) hq
      push_cast at hcast
      exact hcast
    have hpos : 0 ≤ midpointTest N (quadratureWave w.1 w.2.1) :=
      nonneg_of_mul_nonneg_right (by linarith only [hap, hq', he]) hc
    have hle := mul_le_mul_of_nonneg_right hc' hpos
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    linarith only [hap, he, hle]
  have hsect : (r.sector.map fun w => 1415 * (w.2.2 : ℝ) *
      midpointTest N (quadratureWave w.1 w.2.1)).sum = 0 := by
    have hp : ∀ j : Fin 7, ∀ w ∈ (compactRow j).sector, 0 < w.1 ∧ w.1 ≤ 48 := by decide
    apply List.sum_eq_zero
    intro v hv
    obtain ⟨w, hw, rfl⟩ := List.mem_map.mp hv
    obtain ⟨c, hc, _, h⟩ := midpoint_wave_compare N hN (hp j w hw).1 (hp j w hw).2 w.2.1
    rw [compactSector_integral_zero j w hw] at h
    rw [(mul_eq_zero.mp h.symm).resolve_left hc.ne', mul_zero]
  have hneg (l : List WaveTerm) :
      (l.map fun w => (-1000 : ℝ) * (w.2.2 : ℝ) * midpointTest N (quadratureWave w.1 w.2.1)).sum =
      -(l.map fun w => 1000 * (w.2.2 : ℝ) * midpointTest N (quadratureWave w.1 w.2.1)).sum := by
    induction l with
    | nil => simp
    | cons a l ih => simp only [List.map_cons, List.sum_cons, ih]; ring
  have hc : (r.integralLower : ℝ) ≤ (compactLowerSum r : ℝ) := by exact_mod_cast (compact_lower_checks j).1
  rw [midpointTest_meshWaveSum, QuadraticRow.residual]
  simp only [List.map_append, List.map_map, List.sum_append, Function.comp_def,
    Int.cast_mul, Int.cast_ofNat, Int.cast_neg]
  change (r.sector.map fun w => 1415 * (w.2.2 : ℝ) * midpointTest N (quadratureWave w.1 w.2.1)).sum +
    (r.lower.map fun w => (-1000 : ℝ) * (w.2.2 : ℝ) * midpointTest N (quadratureWave w.1 w.2.1)).sum ≤ _
  rw [hsect, hneg, zero_add]
  linarith only [hc, hlow]

/-- The seven-row dual handles the exact midpoint grid with an added positive error measure. -/
theorem atomic_midpoint_dominating_111 {ι η : Type*}
    (s : Finset ι) (w x : ι → ℝ) (err : Finset η) (v y : η → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1)
    (hv : ∀ i ∈ err, 0 ≤ v i) (hy : ∀ i ∈ err, 0 ≤ y i ∧ y i ≤ 2)
    (N : ℕ) (hN : 7 ≤ N)
    (hdom : ∀ f : ℝ → ℝ, (∀ t, 0 ≤ t → t ≤ 2 → 0 ≤ f t) →
      midpointTest N f ≤ atomicPairTest s w (fun i j => x i + x j) f + ∑ i ∈ err, v i * f (y i)) :
    (111 : ℝ) / 100 < (∑ i ∈ s, w i) ^ 2 + 4 * ∑ i ∈ err, v i := by
  by_contra! hh
  let e := ∑ i ∈ err, v i
  have he : 0 ≤ e := sum_nonneg hv
  apply compactColumn_le_bound s w x hw hx e he hh
  · intro k
    let Z := compactColumn s w x (8 * ((k.val + 1 : ℕ) : ℤ))
    obtain ⟨u, hu, hproj⟩ := unit_fourier_projection Z
    let f := compactProjectionTest u (k.val + 1)
    have hf := hdom f (fun t _ _ => (compactProjectionTest_bounds hu _ t).1)
    have herr : (∑ i ∈ err, v i * f (y i)) ≤ 2 * e := by
      rw [mul_sum]
      exact sum_le_sum fun i hi => by
        simpa only [mul_comm (v i) 2] using
          mul_le_mul_of_nonneg_left (compactProjectionTest_bounds hu _ (y i)).2 (hv i hi)
    dsimp only [f] at hf
    rw [midpoint_projectionTest N hN _ (by omega : 0 < k.val + 1) (by omega : k.val + 1 ≤ 6),
      compactProjectionTest_pair, show compactColumn s w x (8 * ((k.val + 1 : ℕ) : ℤ)) = Z from rfl,
      hproj] at hf
    linarith only [hf, herr]
  · intro j
    let r := compactRow j
    let V := meshWaveSum r.residual
    let f := fun t => (r.upper : ℝ) - V t
    have hf := hdom f (fun t ht ht' => sub_nonneg.mpr
      (meshTest_upper (L := 2) (compact_residual_checks j) ht (by exact_mod_cast ht')))
    have herr : (∑ i ∈ err, v i * f (y i)) ≤ ((r.upper : ℝ) + 1500000) * e := by
      rw [mul_sum]
      apply sum_le_sum
      intro i hi
      have h := meshTest_upper (L := 2) (compact_neg_residual_checks j) (hy i hi).1
        (by exact_mod_cast (hy i hi).2)
      rw [compactNegResidual] at h
      have hb : f (y i) ≤ (r.upper : ℝ) + 1500000 := by
        dsimp [f, V]
        norm_num at h
        linarith only [h]
      simpa only [mul_comm (v i) ((r.upper : ℝ) + 1500000)] using
        mul_le_mul_of_nonneg_left hb (hv i hi)
    have hmid := midpoint_residual_le N hN j
    dsimp only [f] at hf
    rw [midpointTest_sub, midpointTest_const _ (by omega), atomicPairTest_sub, atomicPairTest_const] at hf
    change atomicPairTest s w (fun i j => x i + x j) V ≤ _
    linarith only [hf, hmid, herr]

private theorem basis_weighted_pairs (A : Finset ℕ) (N : ℕ)
    (hA : ∀ a ∈ A, a < N)
    (hcover : ∀ j < N, ∃ a ∈ A, ∃ b ∈ A, a + b = j)
    (f : ℝ → ℝ) (hf : ∀ t, 0 ≤ t → t ≤ 2 → 0 ≤ f t) :
    2 * (∑ j ∈ range N, f (gridMidpoint N j)) ≤
      (∑ a ∈ A, ∑ b ∈ A, f (gridMidpoint N (a + b))) + ∑ a ∈ A, f (gridMidpoint N (a + a)) := by
  by_cases hN₀ : N = 0
  · subst N
    have hEmpty : A = ∅ := eq_empty_iff_forall_notMem.mpr fun a ha => (Nat.not_lt_zero a) (hA a ha)
    simp [hEmpty]
  have hN : (0 : ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero hN₀
  have hmid (j : ℕ) (hj : j < 2 * N) : 0 ≤ f (gridMidpoint N j) := by
    unfold gridMidpoint
    apply hf _ (by positivity)
    apply (div_le_iff₀ hN).mpr
    have hR : (j : ℝ) + 1 ≤ 2 * N := by exact_mod_cast (show j + 1 ≤ 2 * N by omega)
    linarith
  let F (j a b : ℕ) : ℝ :=
    if a + b = j then (if a = b then 2 else 1) * f (gridMidpoint N j) else 0
  have hnon (j : ℕ) (hj : j < N) (a b : ℕ) : 0 ≤ F j a b := by
    have hh := hmid j (by omega)
    unfold F
    split_ifs <;> positivity
  have hcol (j : ℕ) (hj : j < N) : 2 * f (gridMidpoint N j) ≤ ∑ a ∈ A, ∑ b ∈ A, F j a b := by
    obtain ⟨a, ha, b, hb, hab⟩ := hcover j hj
    let G (a : ℕ) := ∑ b ∈ A, F j a b
    have hga : F j a b ≤ G a := single_le_sum (fun b _ => hnon j hj a b) hb
    by_cases he : a = b
    · have hs : G a ≤ ∑ a ∈ A, G a := single_le_sum
        (fun x _ => sum_nonneg fun y _ => hnon j hj x y) ha
      apply le_trans _ hs
      change (if a + b = j then (if a = b then 2 else 1) * f (gridMidpoint N j) else 0) ≤ G a at hga
      rw [ite_eq_left hab, ite_eq_left he] at hga
      exact hga
    · have hgb : F j b a ≤ G b := single_le_sum (fun c _ => hnon j hj b c) ha
      have hpair : G a + G b ≤ ∑ a ∈ A, G a := by
        rw [← sum_pair he]
        exact sum_le_sum_of_subset_of_nonneg (by
          intro t ht
          rcases Finset.mem_insert.mp ht with rfl | ht
          · exact ha
          · exact Finset.mem_singleton.mp ht ▸ hb)
          (fun x _ _ => sum_nonneg fun y _ => hnon j hj x y)
      have hba : b + a = j := (add_comm b a).trans hab
      simp only [F, hab, hba, he, Ne.symm he, ite_true, ite_false, one_mul] at hga hgb
      exact (by linarith only [hga, hgb] : 2 * f (gridMidpoint N j) ≤ G a + G b).trans hpair
  rw [mul_sum]
  apply (sum_le_sum fun j hj => hcol j (mem_range.mp hj)).trans
  rw [sum_comm]
  calc
    _ = ∑ a ∈ A, ∑ b ∈ A, ∑ j ∈ range N, F j a b := by
      apply sum_congr rfl
      intro a _
      rw [sum_comm]
    _ ≤ ∑ a ∈ A, ∑ b ∈ A, (if a = b then 2 else 1) * f (gridMidpoint N (a + b)) := by
      apply sum_le_sum
      intro a ha
      apply sum_le_sum
      intro b hb
      have h := hmid (a + b) (by have := hA a ha; have := hA b hb; omega)
      simp only [F, sum_ite_eq]
      by_cases hh : a + b ∈ range N
      · rw [ite_eq_left hh]
      · rw [ite_eq_right hh]
        split_ifs <;> positivity
    _ = _ := by
      have he (a b : ℕ) : (if a = b then (2 : ℝ) else 1) * f (gridMidpoint N (a + b)) =
        f (gridMidpoint N (a + b)) + if b = a then f (gridMidpoint N (a + a)) else 0 := by
          by_cases h : a = b
          · subst b
            simp [two_mul]
          · simp [h, Ne.symm h]
      simp only [he, sum_add_distrib, sum_ite_eq']
      congr 1
      exact sum_congr rfl fun a ha => ite_eq_left ha

/-- An unrestricted finite additive two-basis satisfies the explicit `50/111` bound. -/
theorem finite_additive_two_basis_111 (A : Finset ℕ) (n : ℕ)
    (hcover : ∀ m ≤ n, ∃ a ∈ A, ∃ b ∈ A, a + b = m) :
    ((n + 1 : ℕ) : ℝ) < (50 : ℝ) / 111 * ((A.card : ℝ) ^ 2 + 4 * (A.card : ℝ)) := by
  let N := n + 1
  let S := A.filter fun a => a < N
  let X (a : ℕ) : ℝ := ((a : ℝ) + 1 / 4) / N
  let q := Real.sqrt (2 * (N : ℝ))
  have hN : (0 : ℝ) < N := by dsimp [N]; positivity
  have hq : 0 < q := Real.sqrt_pos.mpr (by positivity)
  have hq₂ : q ^ 2 = 2 * (N : ℝ) := Real.sq_sqrt (by positivity)
  have hS (a : ℕ) (ha : a ∈ S) : a < N := (mem_filter.mp ha).2
  have hcv (j : ℕ) (hj : j < N) : ∃ a ∈ S, ∃ b ∈ S, a + b = j := by
    obtain ⟨a, ha, b, hb, h⟩ := hcover j (by dsimp [N] at hj; omega)
    exact ⟨a, mem_filter.mpr ⟨ha, by omega⟩, b, mem_filter.mpr ⟨hb, by omega⟩, h⟩
  have hX (a : ℕ) (ha : a ∈ S) : 0 ≤ X a ∧ X a ≤ 1 := by
    have haR : (a : ℝ) + 1 ≤ N := by exact_mod_cast Nat.succ_le_of_lt (hS a ha)
    exact ⟨by dsimp [X]; positivity, (div_le_one hN).mpr (by linarith)⟩
  have hmid (a b : ℕ) : X a + X b = gridMidpoint N (a + b) := by
    unfold X gridMidpoint
    push_cast
    ring
  have hM : (∑ _ ∈ S, (1 : ℝ) / q) ^ 2 = (S.card : ℝ) ^ 2 / (2 * (N : ℝ)) := by
    rw [sum_const, nsmul_eq_mul, mul_one_div, div_pow, hq₂]
  have hE : (∑ _ ∈ S, (1 : ℝ) / (2 * (N : ℝ))) = (S.card : ℝ) / (2 * (N : ℝ)) := by
    rw [sum_const, nsmul_eq_mul, mul_one_div]
  have ht (f : ℝ → ℝ) :
      atomicPairTest S (fun _ => 1 / q) (fun a b => X a + X b) f =
        (∑ a ∈ S, ∑ b ∈ S, f (gridMidpoint N (a + b))) / (2 * (N : ℝ)) := by
    have hq₂' : (1 / q) * (1 / q) = 1 / (2 * (N : ℝ)) := by rw [← pow_two, div_pow, one_pow, hq₂]
    simp only [atomicPairTest, hmid, hq₂', div_mul_eq_mul_div, one_mul, sum_div]
  have hdom (f : ℝ → ℝ) (hf : ∀ t, 0 ≤ t → t ≤ 2 → 0 ≤ f t) :
      midpointTest N f ≤ atomicPairTest S (fun _ => 1 / q) (fun a b => X a + X b) f +
        ∑ i ∈ S, (1 / (2 * (N : ℝ))) * f (X i + X i) := by
    have hb := basis_weighted_pairs S N hS hcv f hf
    rw [ht]
    simp only [hmid, div_mul_eq_mul_div, one_mul, ← sum_div]
    rw [← add_div]
    unfold midpointTest
    rw [div_le_div_iff₀ hN (by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_right hb hN.le]
  have hcnt : (N : ℝ) ≤ ((S.card : ℝ) ^ 2 + S.card) / 2 := by
    have h := hdom (fun _ => 1) (by intros; norm_num)
    rw [midpointTest_const _ (by dsimp [N]; omega), atomicPairTest_const, one_mul, hM] at h
    simp only [mul_one, hE, ← add_div] at h
    have hh := (le_div_iff₀ (by positivity : (0 : ℝ) < 2 * (N : ℝ))).mp h
    linarith only [hh]
  have hc : (N : ℝ) < (50 : ℝ) / 111 * ((S.card : ℝ) ^ 2 + 4 * (S.card : ℝ)) := by
    by_cases hlarge : 7 ≤ N
    · have hh := atomic_midpoint_dominating_111 S (fun _ => 1 / q) X S
        (fun _ => 1 / (2 * (N : ℝ))) (fun a => X a + X a)
        (fun _ _ => by positivity) hX (fun _ _ => by positivity)
        (fun a ha => ⟨add_nonneg (hX a ha).1 (hX a ha).1, by linarith [(hX a ha).2]⟩) N hlarge hdom
      rw [hM, hE, ← mul_div_assoc, ← add_div] at hh
      have hh' := (lt_div_iff₀ (by positivity : (0 : ℝ) < 2 * (N : ℝ))).mp hh
      linarith only [hh']
    · have hNR : (N : ℝ) ≤ 6 := by exact_mod_cast (show N ≤ 6 by omega)
      by_cases hs : 3 ≤ S.card
      · have hsR : (3 : ℝ) ≤ S.card := by exact_mod_cast hs
        nlinarith only [hNR, hsR, sq_nonneg ((S.card : ℝ) - 3)]
      · have hs' : S.card = 0 ∨ S.card = 1 ∨ S.card = 2 := by omega
        rcases hs' with hs' | hs' | hs'
        · norm_num [hs'] at hcnt
        · have hB : N ≤ 1 := by simpa [hs'] using hcnt
          exact (show (N : ℝ) ≤ 1 by exact_mod_cast hB).trans_lt (by norm_num [hs'])
        · have hB : (N : ℝ) ≤ 3 := by rw [hs'] at hcnt; norm_num at hcnt; exact_mod_cast hcnt
          exact hB.trans_lt (by norm_num [hs'])
  have hcard : S.card ≤ A.card := card_le_card (filter_subset _ _)
  have hR : (S.card : ℝ) ≤ A.card := by exact_mod_cast hcard
  have hR₂ : (S.card : ℝ) ^ 2 ≤ (A.card : ℝ) ^ 2 := by gcongr
  exact hc.trans_le (by linarith only [hR, hR₂])

/-- The leading coefficient of the finite additive basis bound is below `0.4585`. -/
theorem finite_additive_two_basis_coefficient_lt :
    (50 : ℝ) / 111 < (4585 : ℝ) / 10000 := by norm_num

end NormalityChecker.ClassicalDigitObstructions
