module

public import NormalityChecker.Phase103FlagCore
public import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Periodic

/-! Periodic triangular hats refined along the dyadic grid, and their link to `child`.
`hat r u` is the unit-height triangle of radius `r` in the circular distance `|u - round u|`.
At radius `radius l` its integral over a period is `radius l`, it is exactly a sum of three
hats of half the radius, and each refinement coefficient times the ratio of integrals is the
transition weight `child`. -/

@[expose] public section
noncomputable section
open Finset MeasureTheory intervalIntegral
open scoped Classical
namespace NormalityChecker.Phase103

/-- Triangle of height one and radius `r` on the real line. -/
def lineHat (r u : ℝ) : ℝ := max 0 (1 - |u| / r)

/-- Periodic triangle: the line triangle evaluated at the distance to the nearest integer. -/
def hat (r u : ℝ) : ℝ := lineHat r (u - round u)

/-- The periodic hat of radius `radius l` centred at the grid point `x / 2^l`. -/
def gridHat (l : ℕ) (x : Grid l) (t : ℝ) : ℝ := hat (radius l) (t - x.val * radius l)

lemma lineHat_of_le {r u : ℝ} (hr : 0 < r) (h : r ≤ |u|) : lineHat r u = 0 := by
  have : 1 ≤ |u| / r := (one_le_div hr).2 h
  exact max_eq_left (by linarith)

lemma lineHat_of_abs_le {r u : ℝ} (hr : 0 < r) (h : |u| ≤ r) : lineHat r u = 1 - |u| / r := by
  have : |u| / r ≤ 1 := (div_le_one hr).2 h
  exact max_eq_right (by linarith)

lemma continuous_lineHat (r : ℝ) : Continuous (lineHat r) := by
  unfold lineHat; fun_prop

lemma hat_periodic (r : ℝ) : Function.Periodic (hat r) 1 := fun u => by
  simp only [hat, round_add_one, Int.cast_add, Int.cast_one, add_sub_add_right_eq_sub]

/-- Away from the antipode the periodic hat agrees with the line hat. -/
lemma hat_eq_lineHat {r u : ℝ} (hr : 0 < r) (hr2 : r ≤ 1/2) (hu : |u| ≤ 1 - r) :
    hat r u = lineHat r u := by
  have key : ∀ v : ℝ, 0 ≤ v → v ≤ 1 - r → lineHat r (v - round v) = lineHat r v := by
    intro v h0 h1
    rcases lt_or_ge v (1/2) with h | h
    · have : round v = 0 := round_eq_zero_iff.2 ⟨by linarith, h⟩
      simp [this]
    · have : round v = 1 := by
        rw [round_eq, Int.floor_eq_iff]
        constructor <;> push_cast <;> linarith
      rw [this, Int.cast_one, lineHat_of_le hr, lineHat_of_le hr]
      · rw [abs_of_nonneg h0]; linarith
      · rw [abs_of_nonpos (by linarith)]; linarith
  have even : ∀ v, lineHat r (-v) = lineHat r v := fun v => by simp [lineHat]
  rcases le_total 0 u with h0 | h0
  · exact key u h0 (by rwa [abs_of_nonneg h0] at hu)
  · rw [abs_of_nonpos h0] at hu
    have hk := key (-u) (by linarith) hu
    rw [even] at hk
    rw [← hk]
    unfold hat lineHat
    have : |u - round u| = |-u - round (-u)| := by
      have h1 := abs_sub_round_eq_min u
      have h2 := abs_sub_round_eq_min (-u)
      rw [h1, h2]
      rcases eq_or_ne (Int.fract u) 0 with hf | hf
      · rw [Int.fract_neg_eq_zero.2 hf, hf]
      · rw [Int.fract_neg hf, sub_sub_cancel, min_comm]
    rw [this]

lemma integral_lineHat {r : ℝ} (hr : 0 < r) (hr2 : r ≤ 1/2) :
    ∫ t in (-(1/2) : ℝ)..(1/2), lineHat r t = r := by
  have hi : ∀ a b : ℝ, IntervalIntegrable (lineHat r) volume a b :=
    fun a b => (continuous_lineHat r).intervalIntegrable a b
  have z1 : ∫ t in (-(1/2) : ℝ)..(-r), lineHat r t = 0 := by
    rw [integral_congr (g := fun _ => (0:ℝ))]
    · simp
    · intro t ht
      rw [Set.uIcc_of_le (by linarith)] at ht
      exact lineHat_of_le hr (by rw [abs_of_nonpos (by linarith [ht.2])]; linarith [ht.2])
  have z4 : ∫ t in r..(1/2 : ℝ), lineHat r t = 0 := by
    rw [integral_congr (g := fun _ => (0:ℝ))]
    · simp
    · intro t ht
      rw [Set.uIcc_of_le hr2] at ht
      exact lineHat_of_le hr (by rw [abs_of_nonneg (by linarith [ht.1])]; exact ht.1)
  have z2 : ∫ t in (-r)..(0:ℝ), lineHat r t = r/2 := by
    rw [integral_congr (g := fun t => 1 + t / r)]
    · rw [intervalIntegral.integral_add intervalIntegrable_const
        ((by fun_prop : Continuous fun t : ℝ => t / r).intervalIntegrable _ _),
        intervalIntegral.integral_div, integral_id, intervalIntegral.integral_const]
      simp only [smul_eq_mul]
      field_simp
      ring
    · intro t ht
      rw [Set.uIcc_of_le (by linarith)] at ht
      have h : |t| = -t := abs_of_nonpos ht.2
      change lineHat r t = 1 + t / r
      rw [lineHat_of_abs_le hr (by rw [h]; linarith [ht.1]), h]
      ring
  have z3 : ∫ t in (0:ℝ)..r, lineHat r t = r/2 := by
    rw [integral_congr (g := fun t => 1 - t / r)]
    · rw [intervalIntegral.integral_sub intervalIntegrable_const
        ((by fun_prop : Continuous fun t : ℝ => t / r).intervalIntegrable _ _),
        intervalIntegral.integral_div, integral_id, intervalIntegral.integral_const]
      simp only [smul_eq_mul]
      field_simp
      ring
    · intro t ht
      rw [Set.uIcc_of_le hr.le] at ht
      have h : |t| = t := abs_of_nonneg ht.1
      change lineHat r t = 1 - t / r
      rw [lineHat_of_abs_le hr (by rw [h]; exact ht.2), h]
  rw [← integral_add_adjacent_intervals (hi _ (-r)) (hi _ _),
    ← integral_add_adjacent_intervals (hi (-r) 0) (hi _ _),
    ← integral_add_adjacent_intervals (hi 0 r) (hi _ _), z1, z2, z3, z4]
  ring

/-- Every translate of the periodic hat has integral `r` over the unit period. -/
theorem integral_hat {r : ℝ} (hr : 0 < r) (hr2 : r ≤ 1/2) (c : ℝ) :
    ∫ t in (0:ℝ)..1, hat r (t - c) = r := by
  rw [integral_comp_sub_right (hat r) c]
  have h := (hat_periodic r).intervalIntegral_add_eq (0 - c) (-(1/2))
  rw [show (0:ℝ) - c + 1 = 1 - c by ring, show (-(1/2):ℝ) + 1 = 1/2 by norm_num] at h
  refine h.trans (Eq.trans ?_ (integral_lineHat hr hr2))
  refine integral_congr fun t ht => ?_
  rw [Set.uIcc_of_le (by norm_num)] at ht
  have : |t| ≤ 1/2 := abs_le.2 ⟨ht.1, ht.2⟩
  exact hat_eq_lineHat hr hr2 (by linarith)

lemma lineHat_refine {r : ℝ} (hr : 0 < r) (u : ℝ) :
    lineHat r u = lineHat (r/2) u + 1/2 * lineHat (r/2) (u - r/2)
      + 1/2 * lineHat (r/2) (u + r/2) := by
  have even : ∀ s v, lineHat s (-v) = lineHat s v := fun s v => by simp [lineHat]
  have main : ∀ v : ℝ, 0 ≤ v → lineHat r v = lineHat (r/2) v + 1/2 * lineHat (r/2) (v - r/2)
      + 1/2 * lineHat (r/2) (v + r/2) := by
    intro v hv
    have hs : 0 < r/2 := by linarith
    have e3 : lineHat (r/2) (v + r/2) = 0 :=
      lineHat_of_le hs (by rw [abs_of_nonneg (by linarith)]; linarith)
    rw [e3]
    rcases le_total v (r/2) with h1 | h1
    · have a1 : |v| = v := abs_of_nonneg hv
      have a2 : |v - r/2| = r/2 - v := by rw [abs_of_nonpos (by linarith)]; ring
      rw [lineHat_of_abs_le hr (by rw [a1]; linarith), lineHat_of_abs_le hs (by rw [a1]; exact h1),
        lineHat_of_abs_le hs (by rw [a2]; linarith), a1, a2]
      field_simp
      ring
    · rw [lineHat_of_le hs (u := v) (by rw [abs_of_nonneg hv]; exact h1)]
      rcases le_total v r with h2 | h2
      · have a1 : |v| = v := abs_of_nonneg hv
        have a2 : |v - r/2| = v - r/2 := abs_of_nonneg (by linarith)
        rw [lineHat_of_abs_le hr (by rw [a1]; exact h2),
          lineHat_of_abs_le hs (by rw [a2]; linarith), a1, a2]
        field_simp
        ring
      · rw [lineHat_of_le hr (by rw [abs_of_nonneg hv]; exact h2),
          lineHat_of_le hs (by rw [abs_of_nonneg (by linarith)]; linarith)]
        ring
  rcases le_total 0 u with h | h
  · exact main u h
  · have := main (-u) (by linarith)
    rw [even, even, show -u - r/2 = -(u + r/2) by ring, show -u + r/2 = -(u - r/2) by ring,
      even, even] at this
    linarith

/-- The periodic three-child identity. -/
theorem hat_refine {r : ℝ} (hr : 0 < r) (hr2 : r ≤ 1/2) (u : ℝ) :
    hat r u = hat (r/2) u + 1/2 * hat (r/2) (u - r/2) + 1/2 * hat (r/2) (u + r/2) := by
  set v := u - round u with hv
  have shift : ∀ s a : ℝ, hat s (u + a) = hat s (v + a) := by
    intro s a
    have h := (hat_periodic s).int_mul (round u) (v + a)
    rw [mul_one, show v + a + (round u : ℝ) = u + a by rw [hv]; ring] at h
    exact h
  have h0 : ∀ s, hat s u = hat s v := fun s => by simpa using shift s 0
  have h1 : hat (r/2) (u - r/2) = hat (r/2) (v - r/2) := by
    simpa only [← sub_eq_add_neg] using shift (r/2) (-(r/2))
  have hvb : |v| ≤ 1/2 := abs_sub_round u
  obtain ⟨vl, vu⟩ := abs_le.1 hvb
  have hs : 0 < r/2 := by linarith
  rw [h0, h0, h1, shift,
    hat_eq_lineHat hr hr2 (by linarith),
    hat_eq_lineHat hs (by linarith) (by linarith),
    hat_eq_lineHat hs (by linarith) (abs_le.2 ⟨by linarith, by linarith⟩),
    hat_eq_lineHat hs (by linarith) (abs_le.2 ⟨by linarith, by linarith⟩)]
  exact lineHat_refine hr v

lemma radius_pos (l : ℕ) : 0 < radius l := by unfold radius; positivity

lemma radius_succ (l : ℕ) : radius (l+1) = radius l / 2 := by
  unfold radius; rw [pow_succ]; ring

lemma radius_le_half {l : ℕ} (hl : 1 ≤ l) : radius l ≤ 1/2 := by
  have : (2:ℝ)^1 ≤ 2^l := pow_le_pow_right₀ (by norm_num) hl
  exact one_div_le_one_div_of_le (by norm_num) (by simpa using this)

/-- The integral of a grid hat over `[0,1]` is its radius. -/
theorem integral_gridHat {l : ℕ} (hl : 1 ≤ l) (x : Grid l) :
    ∫ t in (0:ℝ)..1, gridHat l x t = radius l :=
  integral_hat (radius_pos l) (radius_le_half hl) _

/-- Coefficient of the level `l+1` hat `y` in the refinement of the level `l` hat `x`:
one for the central descendant and one half for each circular neighbour. -/
def refineCoeff {l : ℕ} (x : Grid l) (y : Grid (l+1)) : ℝ :=
  (if y.val = 2*x.val then 1 else 0) +
  (if y.val = 2*x.val+1 then 1/2 else 0) +
  (if y.val+1 = 2*x.val ∨ (x.val=0 ∧ y.val+1=2^(l+1)) then 1/2 else 0)

lemma child_eq_half_refineCoeff {l : ℕ} (x : Grid l) (y : Grid (l+1)) :
    child x y = refineCoeff x y / 2 := by
  have e : ∀ (p : Prop) [Decidable p] (a : ℝ),
      (if p then a/2 else 0) = (if p then a else 0) / 2 := by
    intro p _ a; split <;> simp
  unfold child refineCoeff
  rw [add_div, add_div, ← e, ← e, ← e]
  norm_num

/-- Exact dyadic refinement of a grid hat into its three circular descendants. -/
theorem gridHat_refine {l : ℕ} (hl : 1 ≤ l) (x : Grid l) (t : ℝ) :
    gridHat l x t = ∑ y : Grid (l+1), refineCoeff x y * gridHat (l+1) y t := by
  have hx := x.isLt
  have hpow : 2^(l+1) = 2 * 2^l := by rw [pow_succ]; ring
  have h2 : 2 ≤ 2^l := by simpa using Nat.pow_le_pow_right (n := 2) (by norm_num) hl
  let c : Grid (l+1) := ⟨2*x.val, by omega⟩
  let nxt : Grid (l+1) := ⟨2*x.val+1, by omega⟩
  let prv : Grid (l+1) :=
    ⟨if x.val = 0 then 2^(l+1)-1 else 2*x.val-1, by split <;> omega⟩
  have hc : ∀ y : Grid (l+1), (y.val = 2*x.val) ↔ y = c := fun y => by
    simp [c, Fin.ext_iff]
  have hn : ∀ y : Grid (l+1), (y.val = 2*x.val+1) ↔ y = nxt := fun y => by
    simp [nxt, Fin.ext_iff]
  have hp : ∀ y : Grid (l+1),
      (y.val+1 = 2*x.val ∨ (x.val=0 ∧ y.val+1=2^(l+1))) ↔ y = prv := fun y => by
    have := y.isLt
    simp only [prv, Fin.ext_iff]
    split <;> omega
  have hsum : ∑ y : Grid (l+1), refineCoeff x y * gridHat (l+1) y t
      = gridHat (l+1) c t + 1/2 * gridHat (l+1) nxt t + 1/2 * gridHat (l+1) prv t := by
    simp only [refineCoeff, hp]
    simp only [hc, hn, add_mul, ite_mul, zero_mul, sum_add_distrib, sum_ite_eq', mem_univ,
      ite_true, one_mul]
  set u := t - x.val * radius l with hu
  have ec : gridHat (l+1) c t = hat (radius l / 2) u := by
    unfold gridHat
    rw [radius_succ]
    congr 1
    simp only [c, hu, Nat.cast_mul, Nat.cast_ofNat]
    ring
  have en : gridHat (l+1) nxt t = hat (radius l / 2) (u - radius l / 2) := by
    unfold gridHat
    rw [radius_succ]
    congr 1
    simp only [nxt, hu, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_one]
    ring
  have ep : gridHat (l+1) prv t = hat (radius l / 2) (u + radius l / 2) := by
    unfold gridHat
    rw [radius_succ]
    by_cases h0 : x.val = 0
    · have hv : prv.val = 2^(l+1)-1 := ite_eq_left h0
      have hR : ((2:ℝ)^(l+1)) * (radius l / 2) = 1 := by
        unfold radius; rw [pow_succ]; field_simp
      have e : t - (prv.val:ℝ) * (radius l / 2) = (u + radius l / 2) - 1 := by
        rw [hv, Nat.cast_sub Nat.one_le_two_pow, hu, h0]
        push_cast
        linear_combination -hR
      rw [e, (hat_periodic _).sub_eq]
    · have hv : prv.val = 2*x.val-1 := ite_eq_right h0
      congr 1
      rw [hv, Nat.cast_sub (by omega), hu]
      push_cast
      ring
  rw [hsum, ec, en, ep]
  exact hat_refine (radius_pos l) (radius_le_half hl) u

/-- Refinement coefficient times the child's integral over the parent's integral is `child`. -/
theorem refineCoeff_mul_integral_div {l : ℕ} (hl : 1 ≤ l) (x : Grid l) (y : Grid (l+1)) :
    refineCoeff x y * (∫ t in (0:ℝ)..1, gridHat (l+1) y t) /
      (∫ t in (0:ℝ)..1, gridHat l x t) = child x y := by
  rw [integral_gridHat (by omega), integral_gridHat hl, radius_succ, child_eq_half_refineCoeff]
  have := (radius_pos l).ne'
  field_simp

/-- Normalized hats (probability densities on the circle) refine with the `child` weights. -/
theorem gridHat_density_refine {l : ℕ} (hl : 1 ≤ l) (x : Grid l) (t : ℝ) :
    gridHat l x t / radius l
      = ∑ y : Grid (l+1), child x y * (gridHat (l+1) y t / radius (l+1)) := by
  rw [gridHat_refine hl, sum_div]
  refine sum_congr rfl fun y _ => ?_
  rw [child_eq_half_refineCoeff, radius_succ]
  have := (radius_pos l).ne'
  field_simp

/-- The Phase 103 range `l ≥ 5`: integral, three-child identity and transition weights. -/
theorem triangularHat_package {l : ℕ} (hl : 5 ≤ l) (x : Grid l) :
    (∫ t in (0:ℝ)..1, gridHat l x t = radius l) ∧
    (∀ t, gridHat l x t = ∑ y : Grid (l+1), refineCoeff x y * gridHat (l+1) y t) ∧
    (∀ y : Grid (l+1), refineCoeff x y * (∫ t in (0:ℝ)..1, gridHat (l+1) y t) /
      (∫ t in (0:ℝ)..1, gridHat l x t) = child x y) :=
  ⟨integral_gridHat (by omega) x, gridHat_refine (by omega) x,
    refineCoeff_mul_integral_div (by omega) x⟩

end NormalityChecker.Phase103
end
