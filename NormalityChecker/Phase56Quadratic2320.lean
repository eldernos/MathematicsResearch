module

public import NormalityChecker.Phase55ClassicalRecurrence
import all NormalityChecker.Phase55ClassicalRecurrence
import all NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.GlobalArithmeticBounds
import Mathlib.Analysis.SpecialFunctions.Complex.Arg

/-! # Phase 56 quadratic atomic certificate -/

@[expose] public section

noncomputable section

namespace NormalityChecker.Phase56Quadratic2320

open Finset Filter GlobalArithmeticBounds ClassicalDigitObstructions
open Phase55ClassicalRecurrence
open ClassicalDigitBounds SimpleNormalityKernel

/-- The closed arcs of a certificate row, in units of `π/32`. -/
def compactSectors2320 : Fin 24 → List (ℤ × ℤ) := fun i => sectorsByIndex i.val
where
  sectorsByIndex : ℕ → List (ℤ × ℤ)
  | 0 => [(16, 4), (16, 4), (16, 4)]
  | 1 => [(18, 2), (32, 4)]
  | 2 => [(52, 8)]
  | 3 => [(36, 8)]
  | 4 => [(16, 4), (20, 8), (40, 4)]
  | 5 => [(4, 8)]
  | 6 => [(20, 8), (60, 10)]
  | 7 => [(18, 6), (20, 8), (0, 12)]
  | 8 => [(17, 3), (18, 4), (24, 4), (24, 8)]
  | 9 => [(17, 3), (18, 4), (24, 4), (40, 8)]
  | 10 => [(20, 6), (24, 4), (32, 4)]
  | 11 => [(27, 7), (28, 10)]
  | 12 => [(26, 6), (13, 11)]
  | 13 => [(18, 4), (18, 4), (22, 6), (0, 16)]
  | 14 => [(11, 5), (32, 4)]
  | 15 => [(16, 4), (13, 7), (32, 4)]
  | 16 => [(18, 6), (5, 9)]
  | 17 => [(16, 4), (17, 11), (50, 8)]
  | 18 => [(13, 1), (20, 8), (32, 10)]
  | 19 => [(18, 14), (42, 6)]
  | 20 => [(16, 4), (27, 7), (13, 9)]
  | 21 => [(13, 1), (17, 9), (25, 9)]
  | 22 => [(17, 15), (51, 9)]
  | 23 => [(17, 3), (25, 3), (25, 3)]
  | _ => []

/-- A whole elementary cell, including both ends, lies in a translate of the arc. -/
private def cellFits (j : Fin 64) (ch : ℤ × ℤ) : Bool :=
  ([-1, 0, 1] : List ℤ).any fun k =>
    decide (ch.1 - ch.2 ≤ (j.val : ℤ) + 64 * k ∧ (j.val : ℤ) + 64 * k + 1 ≤ ch.1 + ch.2)

private def accepts (i : Fin 24) (axis : ℕ) (j : Fin 64) : Bool :=
  match (compactSectors2320 i)[axis]? with
  | none => true
  | some ch => cellFits j ch

private def rep0 : Fin 15 → Fin 64 := ![0, 2, 4, 6, 12, 14, 16, 20, 22, 24, 26, 28, 32, 34, 44]

private def rep1 : Fin 18 → Fin 64 := ![0, 2, 6, 8, 12, 14, 18, 20, 22, 24, 26, 28, 34, 36, 38, 42, 48, 50]

private def rep2 : Fin 12 → Fin 64 := ![0, 4, 12, 16, 20, 22, 28, 34, 36, 42, 44, 52]

private def rep3 : Fin 3 → Fin 64 := ![0, 16, 32]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
private theorem axisRepresentatives :
    (∀ j : Fin 64, ∃ q, ∀ i, accepts i 0 j = accepts i 0 (rep0 q)) ∧
    (∀ j : Fin 64, ∃ q, ∀ i, accepts i 1 j = accepts i 1 (rep1 q)) ∧
    (∀ j : Fin 64, ∃ q, ∀ i, accepts i 2 j = accepts i 2 (rep2 q)) ∧
    (∀ j : Fin 64, ∃ q, ∀ i, accepts i 3 j = accepts i 3 (rep3 q)) := by
  decide +kernel

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
private theorem representativeCover (a : Fin 15) :
    ∀ (b : Fin 18) (c : Fin 12) (d : Fin 3), ∃ i,
      accepts i 0 (rep0 a) = true ∧ accepts i 1 (rep1 b) = true ∧
      accepts i 2 (rep2 c) = true ∧ accepts i 3 (rep3 d) = true := by
  fin_cases a <;> decide +kernel

private theorem cellCover (a b c d : Fin 64) : ∃ i,
    accepts i 0 a = true ∧ accepts i 1 b = true ∧
    accepts i 2 c = true ∧ accepts i 3 d = true := by
  obtain ⟨a', ha⟩ := axisRepresentatives.1 a
  obtain ⟨b', hb⟩ := axisRepresentatives.2.1 b
  obtain ⟨c', hc⟩ := axisRepresentatives.2.2.1 c
  obtain ⟨d', hd⟩ := axisRepresentatives.2.2.2 d
  obtain ⟨i, hi⟩ := representativeCover a' b' c' d'
  exact ⟨i, by simpa only [ha i, hb i, hc i, hd i] using hi⟩

def compactFrequency (f : ℕ) : ℝ := Real.pi * f / 16

def compactPhase (a : ℤ) : ℝ := Real.pi * a / 64

/-- The real projection of a Fourier coefficient in the given angular direction. -/
def projection (a : ℤ) (z : ℂ) : ℝ := z.re * Real.cos (compactPhase a) + z.im * Real.sin (compactPhase a)

private theorem projection_polar (a : ℤ) (z : ℂ) :
    projection a z = ‖z‖ * Real.cos (z.arg - compactPhase a) := by
  rw [projection, Real.cos_sub, mul_add, ← mul_assoc, ← mul_assoc,
    Complex.norm_mul_cos_arg, Complex.norm_mul_sin_arg]

private theorem projection_le (a : ℤ) (z : ℂ) : projection a z ≤ ‖z‖ := by
  rw [projection_polar]
  simpa only [mul_one] using mul_le_mul_of_nonneg_left (Real.cos_le_one _) (norm_nonneg z)

private theorem projection_abs_le (a : ℤ) (z : ℂ) : |projection a z| ≤ ‖z‖ := by
  rw [projection_polar, abs_mul, abs_of_nonneg (norm_nonneg _)]
  simpa only [mul_one] using
    mul_le_mul_of_nonneg_left (Real.abs_cos_le_one _) (norm_nonneg z)

private def angleCell (z : ℂ) : Fin 64 :=
  let u := 32 * z.arg / Real.pi + 32
  ⟨⌊u⌋₊.min 63, lt_of_le_of_lt (Nat.min_le_right ..) (by decide)⟩

private theorem angleCell_bounds (z : ℂ) :
    ((angleCell z).val : ℝ) ≤ 32 * z.arg / Real.pi + 32 ∧
    32 * z.arg / Real.pi + 32 ≤ (angleCell z).val + 1 := by
  let u := 32 * z.arg / Real.pi + 32
  have h₀ : 0 ≤ u := by
    dsimp [u]
    have hp := Complex.neg_pi_lt_arg z
    rw [show 32 * z.arg / Real.pi = 32 * (z.arg / Real.pi) by ring]
    have h := (le_div_iff₀ Real.pi_pos).2 (show -1 * Real.pi ≤ z.arg by linarith)
    linarith
  have h₁ : u ≤ 64 := by
    dsimp [u]
    rw [show 32 * z.arg / Real.pi = 32 * (z.arg / Real.pi) by ring]
    have h := (div_le_iff₀ Real.pi_pos).2 (show z.arg ≤ 1 * Real.pi by simpa using Complex.arg_le_pi z)
    linarith
  change ((min ⌊u⌋₊ 63 : ℕ) : ℝ) ≤ u ∧ u ≤ ((min ⌊u⌋₊ 63 : ℕ) : ℝ) + 1
  by_cases h : ⌊u⌋₊ ≤ 63
  · rw [min_eq_left h]
    exact ⟨Nat.floor_le h₀, (Nat.lt_floor_add_one u).le⟩
  · rw [min_eq_right (by omega)]
    constructor
    · exact le_trans (by exact_mod_cast (show 63 ≤ ⌊u⌋₊ by omega)) (Nat.floor_le h₀)
    · norm_num
      exact h₁

/-- The argument of a Fourier column belongs to a closed arc modulo a turn. -/
def inCompactArc (c h : ℤ) (z : ℂ) : Prop :=
  ∃ k : ℤ, |z.arg + 2 * Real.pi * (k : ℝ) - compactPhase (2 * c)| ≤ Real.pi * (h : ℝ) / 32

private theorem angularArc_of_cell {j : Fin 64} {c h : ℤ} {z : ℂ}
    (hj : j.val = ((angleCell z).val + 32) % 64) (ha : cellFits j (c, h) = true) :
    inCompactArc c h z := by
  obtain ⟨l, _, hl⟩ := List.any_eq_true.mp ha
  simp only [decide_eq_true_eq] at hl
  obtain ⟨hl₀, hl₁⟩ := hl
  let b : ℤ := if (angleCell z).val < 32 then 0 else 1
  have hcell : (j.val : ℤ) = ((angleCell z).val : ℤ) + 32 - 64 * b := by
    dsimp [b]
    split <;> omega
  refine ⟨l - b + 1, abs_le.mpr ⟨?_, ?_⟩⟩
  all_goals
    have hr := angleCell_bounds z
    have Hcell := congrArg (fun n : ℤ => (n : ℝ)) hcell
    push_cast at Hcell
    have H₀ : (c : ℝ) - h ≤ (j.val : ℝ) + 64 * l := by exact_mod_cast hl₀
    have H₁ : (j.val : ℝ) + 64 * l + 1 ≤ (c : ℝ) + h := by exact_mod_cast hl₁
    have hpi := Real.pi_pos
    rcases hr with ⟨hr₀, hr₁⟩
    have hleft : ((angleCell z).val - (32 : ℝ)) * Real.pi ≤ 32 * z.arg :=
      (le_div_iff₀ hpi).mp (by linarith only [hr₀])
    have hright : 32 * z.arg ≤ ((angleCell z).val + (1 : ℝ) - 32) * Real.pi :=
      (div_le_iff₀ hpi).mp (by linarith only [hr₁])
    unfold compactPhase
    push_cast
    nlinarith only [hleft, hright, congrArg (fun x : ℝ => x * Real.pi) Hcell,
      mul_le_mul_of_nonneg_right H₀ hpi.le, mul_le_mul_of_nonneg_right H₁ hpi.le]

/-- Every vector of Fourier columns has a row, including zero columns and arc endpoints. -/
theorem compact_selector_23_20 (z : ℕ → ℂ) : ∃ i : Fin 24, ∀ k ch,
    (compactSectors2320 i)[k]? = some ch → inCompactArc ch.1 ch.2 (z k) := by
  let cell (k : ℕ) : Fin 64 := ⟨((angleCell (z k)).val + 32) % 64, Nat.mod_lt _ (by decide)⟩
  obtain ⟨i, h0, h1, h2, h3⟩ := cellCover (cell 0) (cell 1) (cell 2) (cell 3)
  refine ⟨i, ?_⟩
  intro k ch hk
  have hlen : ∀ i : Fin 24, (compactSectors2320 i).length ≤ 4 := by decide +kernel
  have hlt : k < (compactSectors2320 i).length := by
    by_contra! h
    simp [List.getElem?_eq_none h] at hk
  have hk4 : k < 4 := lt_of_lt_of_le hlt (hlen i)
  have h : accepts i k (cell k) = true := by interval_cases k <;> assumption
  rw [accepts, hk] at h
  exact angularArc_of_cell rfl h

private theorem projection_arc {c h : ℤ} {z : ℂ} (hz : inCompactArc c h z) (hh : h ≤ 32) :
    ‖z‖ * Real.cos (Real.pi * (h : ℝ) / 32) ≤ projection (2 * c) z := by
  obtain ⟨k, hk⟩ := hz
  let θ := z.arg + 2 * Real.pi * (k : ℝ) - compactPhase (2 * c)
  have ht : Real.cos θ = Real.cos (z.arg - compactPhase (2 * c)) := by
    dsimp [θ]
    rw [show z.arg + 2 * Real.pi * (k : ℝ) - compactPhase (2 * c) =
      (z.arg - compactPhase (2 * c)) + (k : ℝ) * (2 * Real.pi) by ring,
      Real.cos_add_int_mul_two_pi]
  have hπ : Real.pi * (h : ℝ) / 32 ≤ Real.pi := by
    have hr : (h : ℝ) ≤ 32 := by exact_mod_cast hh
    linarith only [mul_le_mul_of_nonneg_left hr Real.pi_pos.le]
  have hc := Real.cos_le_cos_of_nonneg_of_le_pi (abs_nonneg θ) hπ hk
  rw [Real.cos_abs, ht] at hc
  rw [projection_polar]
  exact mul_le_mul_of_nonneg_left hc (norm_nonneg _)

private theorem projection_boundary_nonneg {c h a : ℤ} {z : ℂ}
    (hz : inCompactArc c h z) (ha : |a - 2 * c| = 2 * (16 - h)) :
    0 ≤ projection a z := by
  obtain ⟨k, hk⟩ := hz
  let θ := z.arg + 2 * Real.pi * (k : ℝ) - compactPhase a
  have ht : Real.cos θ = Real.cos (z.arg - compactPhase a) := by
    dsimp [θ]
    rw [show z.arg + 2 * Real.pi * (k : ℝ) - compactPhase a =
      (z.arg - compactPhase a) + (k : ℝ) * (2 * Real.pi) by ring, Real.cos_add_int_mul_two_pi]
  have haR : |(a : ℝ) - 2 * c| = 2 * (16 - h) := by exact_mod_cast ha
  have hd : |compactPhase (2 * c) - compactPhase a| =
      Real.pi * (2 * (16 - (h : ℝ))) / 64 := by
    unfold compactPhase
    push_cast
    rw [show Real.pi * (2 * (c : ℝ)) / 64 - Real.pi * (a : ℝ) / 64 =
      Real.pi * (-((a : ℝ) - 2 * c)) / 64 by ring]
    rw [abs_div, abs_mul, abs_neg, abs_of_pos Real.pi_pos, haR, abs_of_pos (by norm_num : (0 : ℝ) < 64)]
  have hθ : |θ| ≤ Real.pi / 2 := by
    have hb := abs_add_le (z.arg + 2 * Real.pi * (k : ℝ) - compactPhase (2 * c))
      (compactPhase (2 * c) - compactPhase a)
    rw [show z.arg + 2 * Real.pi * (k : ℝ) - compactPhase (2 * c) +
      (compactPhase (2 * c) - compactPhase a) = θ by dsimp [θ]; ring, hd] at hb
    linarith only [hb, hk]
  rw [projection_polar, ← ht]
  exact mul_nonneg (norm_nonneg _) (Real.cos_nonneg_of_mem_Icc (abs_le.mp hθ))

private theorem upper_norm_tangent {z r : ℂ} {u d : ℝ}
    (hu : 0 < u) (hr : ‖r‖ ≤ d) :
    ‖z + r‖ ≤ (‖z‖ ^ 2 + d ^ 2 + u ^ 2) / (2 * u) +
      (z.re * r.re + z.im * r.im) / u := by
  have hsq : ‖z + r‖ ^ 2 = ‖z‖ ^ 2 + ‖r‖ ^ 2 + 2 * (z.re * r.re + z.im * r.im) := by
    simp only [Complex.sq_norm, Complex.normSq_apply, Complex.add_re, Complex.add_im]
    ring
  have hrd := (sq_le_sq₀ (norm_nonneg r) ((norm_nonneg r).trans hr)).mpr hr
  rw [show (‖z‖ ^ 2 + d ^ 2 + u ^ 2) / (2 * u) +
      (z.re * r.re + z.im * r.im) / u =
      (‖z‖ ^ 2 + d ^ 2 + u ^ 2 + 2 * (z.re * r.re + z.im * r.im)) / (2 * u) by
    field_simp]
  apply (le_div_iff₀ (by positivity)).2
  nlinarith [sq_nonneg (‖z + r‖ - u)]

/-- The Fourier column of the self-convolution of the given weighted atomic measure. -/
def fourierColumn {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (f : ℕ) : ℂ :=
  ∑ i ∈ s, ∑ j ∈ s, (w i : ℂ) * (w j : ℂ) * atomPhase ((f : ℝ) / 16) (x i + x j)

/-- The cosine integral of the difference measure is the modulus of the sum column. -/
theorem differenceColumn {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (f : ℕ) :
    atomicPairTest s w (fun i j => x i - x j) (fun t => Real.cos (compactFrequency f * |t|)) =
      ‖fourierColumn s w x f‖ := by
  obtain ⟨hd, hs⟩ := atomic_fourier_sum_difference s w x ((f : ℝ) / 16)
  rw [fourierColumn, hs, ← hd]
  unfold atomicPairTest
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  congr 1
  dsimp only
  rcases le_total 0 (x i - x j) with h | h
  · rw [abs_of_nonneg h]
    unfold compactFrequency
    congr 1
    ring
  · rw [abs_of_nonpos h, mul_neg, Real.cos_neg]
    unfold compactFrequency
    congr 1
    ring

private theorem sumColumn {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (f : ℕ) (a : ℤ) :
    atomicPairTest s w (fun i j => x i + x j) (fun t => Real.cos (compactFrequency f * t - compactPhase a)) =
      projection a (fourierColumn s w x f) := by
  unfold projection fourierColumn atomicPairTest
  simp only [Complex.re_sum, Complex.im_sum, sum_mul, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  simp only [Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, mul_zero,
    zero_mul, sub_zero, add_zero, atomPhase_re]
  have him (t : ℝ) : (atomPhase ((f : ℝ) / 16) t).im = Real.sin (compactFrequency f * t) := by
    unfold atomPhase compactFrequency
    rw [Complex.exp_ofReal_mul_I_im]
    congr 1
    ring
  rw [him]
  unfold compactFrequency
  rw [show Real.pi * (f : ℝ) / 16 * (x i + x j) =
      Real.pi * ((f : ℝ) / 16) * (x i + x j) by ring, Real.cos_sub]
  ring

/-- The cosine and sine moments of interval Lebesgue measure. -/
def intervalColumn (f : ℕ) : ℂ :=
  ⟨∫ t in (0 : ℝ)..1, Real.cos (compactFrequency f * t),
   ∫ t in (0 : ℝ)..1, Real.sin (compactFrequency f * t)⟩

/-- The cosine and sine moments of the uniform midpoint grid. -/
def midpointColumn (N f : ℕ) : ℂ :=
  ⟨midpointTest N (fun t => Real.cos (compactFrequency f * t)),
   midpointTest N (fun t => Real.sin (compactFrequency f * t))⟩

private theorem midpoint_cos_constant {N : ℕ} (hN : 0 < N) (a b : ℝ)
    (hfreq : a / (2 * (N : ℝ)) = Real.pi) :
    midpointTest N (fun t => Real.cos (a * t - b)) = Real.cos (Real.pi - b) := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have ha := (div_eq_iff (by positivity : (2 : ℝ) * N ≠ 0)).mp hfreq
  rw [← midpointTest_const N hN (Real.cos (Real.pi - b))]
  unfold midpointTest
  congr 1
  apply sum_congr rfl
  intro j _
  have he : a * gridMidpoint N j - b = (Real.pi - b) + (j : ℕ) * (2 * Real.pi) := by
    unfold gridMidpoint
    rw [ha]
    field_simp
    ring
  change Real.cos (a * gridMidpoint N j - b) = _
  rw [he, Real.cos_add_nat_mul_two_pi]

/-- At frequency `32 * N` the midpoint cosine column aliases to minus one. -/
theorem midpoint_column_alias {N : ℕ} (hN : 0 < N) :
    (midpointColumn N (32 * N)).re = -1 := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have he : compactFrequency (32 * N) / (2 * (N : ℝ)) = Real.pi := by
    unfold compactFrequency
    push_cast
    field_simp
    ring
  simpa only [midpointColumn, sub_zero, Real.cos_pi] using
    midpoint_cos_constant hN (compactFrequency (32 * N)) 0 he

/-- Nonaliased positive integer harmonics vanish on the midpoint grid. -/
theorem midpoint_integer_cos_zero {N k : ℕ} (hk : 0 < k) (hkN : k < N) (b : ℝ) :
    midpointTest N (fun t => Real.cos (compactFrequency (32 * k) * t - b)) = 0 := by
  have hN : 0 < N := lt_trans hk hkN
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hkR : (0 : ℝ) < k := by exact_mod_cast hk
  have hkNR : (k : ℝ) < N := by exact_mod_cast hkN
  have ha : compactFrequency (32 * k) = (k : ℝ) * (2 * Real.pi) := by
    unfold compactFrequency
    push_cast
    ring
  rw [ha]
  have ht := midpoint_cos_sum N hN ((k : ℝ) * (2 * Real.pi)) b
  rw [show (k : ℝ) * (2 * Real.pi) - b = -b + (k : ℝ) * (2 * Real.pi) by ring,
    Real.sin_add_nat_mul_two_pi, sub_self] at ht
  have hpos : 0 < (k : ℝ) * (2 * Real.pi) / (2 * (N : ℝ)) := by positivity
  have hlt : (k : ℝ) * (2 * Real.pi) / (2 * (N : ℝ)) < Real.pi := by
    apply (div_lt_iff₀ (by positivity)).mpr
    nlinarith only [mul_lt_mul_of_pos_right hkNR Real.pi_pos]
  exact (mul_eq_zero.mp ht).resolve_left
    (mul_ne_zero (by positivity) (Real.sin_pos_of_pos_of_lt_pi hpos hlt).ne')

private theorem interval_cosine_reference (a b : ℝ) (ha : 0 < a) :
    (∫ t in (0 : ℝ)..1, Real.cos (a * t - b)) =
      (Real.sin (a - b) - Real.sin (-b)) / a := by
  have hderiv (t : ℝ) : HasDerivAt (fun u => Real.sin (a * u - b) / a)
      (Real.cos (a * t - b)) t := by
    have hlin : HasDerivAt (fun u : ℝ => a * u - b) a t := by
      simpa only [id_eq, mul_one] using ((hasDerivAt_id t).const_mul a).sub_const b
    have h := ((Real.hasDerivAt_sin (a * t - b)).comp t hlin).div_const a
    simpa only [Function.comp_def, mul_div_cancel_right₀ _ ha.ne'] using h
  have hc : Continuous (fun t : ℝ => Real.cos (a * t - b)) := by fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => hderiv t) (hc.intervalIntegrable ..)]
  simp only [mul_one, mul_zero, zero_sub, sub_div]

/-- Nonaliased midpoint moments differ from interval moments by a positive sinc factor. -/
theorem midpoint_cosine_reference_compare {N f : ℕ} (hf : 0 < f) (hfN : f < 32 * N) (b : ℝ) :
    ∃ factor : ℝ, 0 < factor ∧ factor ≤ 1 ∧
      (∫ t in (0 : ℝ)..1, Real.cos (compactFrequency f * t - b)) =
        factor * midpointTest N (fun t => Real.cos (compactFrequency f * t - b)) := by
  have hN : 0 < N := by omega
  have hnR : (0 : ℝ) < N := by exact_mod_cast hN
  let a := compactFrequency f
  have ha : 0 < a := by
    unfold a compactFrequency
    positivity
  let u : ℝ := a / (2 * (N : ℝ))
  have hu : 0 < u := by dsimp [u]; positivity
  have huπ : u < Real.pi := by
    dsimp [u, a, compactFrequency]
    apply (div_lt_iff₀ (by positivity)).mpr
    have hfNR : (f : ℝ) < 32 * (N : ℝ) := by exact_mod_cast hfN
    nlinarith only [mul_lt_mul_of_pos_left hfNR Real.pi_pos]
  refine ⟨Real.sin u / u, div_pos (Real.sin_pos_of_pos_of_lt_pi hu huπ) hu,
    (div_le_one hu).mpr (Real.sin_le hu.le), ?_⟩
  change (∫ t in (0 : ℝ)..1, Real.cos (a * t - b)) =
    Real.sin u / u * midpointTest N (fun t => Real.cos (a * t - b))
  rw [interval_cosine_reference a b ha, ← midpoint_cos_sum N hN a b]
  unfold u
  field_simp

private def columnTest (f : ℕ) (u : ℂ) (t : ℝ) : ℝ :=
  1 - (u * atomPhase ((f : ℝ) / 16) t).re

private theorem columnTest_expr (f : ℕ) (u : ℂ) (t : ℝ) :
    columnTest f u t = 1 -
      (u.re * Real.cos (compactFrequency f * t) - u.im * Real.sin (compactFrequency f * t)) := by
  unfold columnTest atomPhase compactFrequency
  rw [Complex.mul_re, Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_im]
  rw [show Real.pi * ((f : ℝ) / 16) * t = Real.pi * (f : ℝ) / 16 * t by ring]

private theorem columnTest_continuous (f : ℕ) (u : ℂ) : Continuous (columnTest f u) := by
  rw [show columnTest f u = fun t => 1 -
      (u.re * Real.cos (compactFrequency f * t) - u.im * Real.sin (compactFrequency f * t)) from
    funext (columnTest_expr f u)]
  fun_prop

private theorem columnTest_bounds (f : ℕ) {u : ℂ} (hu : ‖u‖ = 1) (t : ℝ) :
    0 ≤ columnTest f u t ∧ columnTest f u t ≤ 2 := by
  have h := Complex.abs_re_le_norm (u * atomPhase ((f : ℝ) / 16) t)
  rw [norm_mul, hu, atomPhase_norm, mul_one] at h
  obtain ⟨hl, hr⟩ := abs_le.mp h
  unfold columnTest
  constructor <;> linarith only [hl, hr]

private theorem columnTest_lipschitz (f : ℕ) (hf : f ≤ 272) {u : ℂ} (hu : ‖u‖ = 1) (t v : ℝ) :
    |columnTest f u t - columnTest f u v| ≤ 10 ^ 9 * |t - v| := by
  have he : columnTest f u t - columnTest f u v =
      -(u * (atomPhase ((f : ℝ) / 16) t - atomPhase ((f : ℝ) / 16) v)).re := by
    unfold columnTest
    rw [mul_sub, Complex.sub_re]
    ring
  rw [he, abs_neg]
  refine (Complex.abs_re_le_norm _).trans ?_
  rw [norm_mul, hu, one_mul]
  refine (atomPhase_lipschitz _ _ _ (by positivity)).trans
    (mul_le_mul_of_nonneg_right ?_ (abs_nonneg _))
  have hF : (f : ℝ) ≤ 272 := by exact_mod_cast hf
  nlinarith only [mul_le_mul_of_nonneg_left hF Real.pi_pos.le, Real.pi_lt_d2]

private theorem columnTest_pair {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (f : ℕ) (u : ℂ) :
    atomicPairTest s w (fun i j => x i + x j) (columnTest f u) =
      (∑ i ∈ s, w i) ^ 2 - (u * fourierColumn s w x f).re := by
  unfold columnTest
  rw [atomicPairTest_sub, atomicPairTest_const, one_mul]
  congr 1
  unfold fourierColumn atomicPairTest
  simp only [mul_sum, Complex.re_sum]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  rw [show u * ((w i : ℂ) * (w j : ℂ) * atomPhase ((f : ℝ) / 16) (x i + x j)) =
    ((w i : ℂ) * (w j : ℂ)) * (u * atomPhase ((f : ℝ) / 16) (x i + x j)) by ring]
  simp only [← Complex.ofReal_mul, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
    zero_mul, sub_zero]

private theorem columnTest_interval (f : ℕ) (u : ℂ) :
    (∫ t in (0 : ℝ)..1, columnTest f u t) = 1 - (u * intervalColumn f).re := by
  simp only [columnTest_expr, intervalColumn, Complex.mul_re]
  repeat rw [intervalIntegral.integral_sub
    (Continuous.intervalIntegrable (by fun_prop) ..) (Continuous.intervalIntegrable (by fun_prop) ..)]
  simp [intervalIntegral.integral_const_mul]

private theorem columnTest_midpoint {N : ℕ} (hN : 0 < N) (f : ℕ) (u : ℂ) :
    midpointTest N (columnTest f u) = 1 - (u * midpointColumn N f).re := by
  have hmul (c : ℝ) (g : ℝ → ℝ) :
      midpointTest N (fun t => c * g t) = c * midpointTest N g := by
    simp only [midpointTest, ← mul_sum, mul_div_assoc]
  rw [show columnTest f u = fun t => 1 -
      (u.re * Real.cos (compactFrequency f * t) - u.im * Real.sin (compactFrequency f * t)) from
    funext (columnTest_expr f u)]
  simp only [midpointColumn, Complex.mul_re, midpointTest_sub,
    midpointTest_const N hN, hmul]

/-- The signed Lebesgue residual has its Fourier norm bounded by its mass plus the test error. -/
theorem approximate_column_norm {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hDom : ∀ f : ℝ → ℝ, Continuous f → (∀ t, 0 ≤ f t) → (∀ t, f t ≤ 10 ^ 9) →
      (∀ t u, |f t - f u| ≤ 10 ^ 9 * |t - u|) →
      (∫ t in (0 : ℝ)..1, f t) ≤ atomicPairTest s w (fun i j => x i + x j) f + 1 / 1000000)
    (f : ℕ) (hf : f ≤ 272) :
    ‖fourierColumn s w x f - intervalColumn f‖ ≤ (∑ i ∈ s, w i) ^ 2 - 1 + 1 / 1000000 := by
  obtain ⟨u, hu, hproj⟩ := unit_fourier_projection (fourierColumn s w x f - intervalColumn f)
  have h := hDom (columnTest f u) (columnTest_continuous f u)
    (fun t => (columnTest_bounds f hu t).1)
    (fun t => (columnTest_bounds f hu t).2.trans (by norm_num))
    (columnTest_lipschitz f hf hu)
  rw [columnTest_interval, columnTest_pair] at h
  rw [mul_sub, Complex.sub_re] at hproj
  linarith only [h, hproj]

/-- The midpoint norm pays at most twice the positive error mass. -/
theorem midpoint_column_norm {ι η : Type*} (s : Finset ι) (w x : ι → ℝ)
    (err : Finset η) (v y : η → ℝ) (hv : ∀ i ∈ err, 0 ≤ v i)
    {N : ℕ} (hN : 0 < N)
    (hDom : ∀ f : ℝ → ℝ, (∀ t, 0 ≤ t → t ≤ 2 → 0 ≤ f t) →
      midpointTest N f ≤ atomicPairTest s w (fun i j => x i + x j) f + ∑ i ∈ err, v i * f (y i))
    (f : ℕ) :
    ‖fourierColumn s w x f - midpointColumn N f‖ ≤
      (∑ i ∈ s, w i) ^ 2 - 1 + 2 * ∑ i ∈ err, v i := by
  obtain ⟨u, hu, hproj⟩ := unit_fourier_projection (fourierColumn s w x f - midpointColumn N f)
  have h := hDom (columnTest f u) (fun t _ _ => (columnTest_bounds f hu t).1)
  have he : (∑ i ∈ err, v i * columnTest f u (y i)) ≤ 2 * ∑ i ∈ err, v i := by
    rw [mul_sum]
    exact sum_le_sum fun i hi => by
      simpa only [mul_comm (v i) 2] using
        mul_le_mul_of_nonneg_left (columnTest_bounds f hu (y i)).2 (hv i hi)
  rw [columnTest_midpoint hN, columnTest_pair] at h
  rw [mul_sub, Complex.sub_re] at hproj
  linarith only [h, hproj, he]

/-- A residual test in the integer normalization with real, unrounded coefficients. -/
def residualCarrier (ws : List CompactMeshWave) (c : CompactMeshWave → ℝ) (t : ℝ) : ℝ :=
  (ws.map fun w => c w * Real.cos (compactFrequency w.frequency * t - compactPhase w.phase)).sum

private theorem abs_residualCarrier (ws : List CompactMeshWave) (c : CompactMeshWave → ℝ) (t : ℝ) :
    |residualCarrier ws c t| ≤ (ws.map fun w => |c w|).sum := by
  induction ws with
  | nil => simp [residualCarrier]
  | cons w ws ih =>
    simp only [residualCarrier, List.map_cons, List.sum_cons] at ih ⊢
    refine (abs_add_le _ _).trans (add_le_add ?_ ih)
    rw [abs_mul]
    simpa only [mul_one] using mul_le_mul_of_nonneg_left (Real.abs_cos_le_one _) (abs_nonneg (c w))

private theorem residualCarrier_sub (ws : List CompactMeshWave) (c d : CompactMeshWave → ℝ) (t : ℝ) :
    residualCarrier ws c t - residualCarrier ws d t = residualCarrier ws (fun w => c w - d w) t := by
  induction ws with
  | nil => simp [residualCarrier]
  | cons w ws ih =>
    simp only [residualCarrier, List.map_cons, List.sum_cons] at ih ⊢
    rw [sub_mul, ← ih]
    ring

private theorem residualCarrier_rounded (ws : List CompactMeshWave) (t : ℝ) :
    residualCarrier ws (fun w => w.weight) t = compactRealWaveSum ws t := by
  unfold residualCarrier compactRealWaveSum
  congr 1
  apply List.map_congr_left
  intro w _
  unfold compactRealWave compactFrequency compactPhase
  push_cast
  congr 2
  ring

/-- The sum of signed coefficient rounding errors controls every value of the real test. -/
theorem compact_residual_coefficient_error (ws : List CompactMeshWave) (c : CompactMeshWave → ℝ)
    (t : ℝ) :
    |residualCarrier ws c t - compactRealWaveSum ws t| ≤ (ws.map fun w => |c w - w.weight|).sum := by
  rw [← residualCarrier_rounded ws t, residualCarrier_sub]
  exact abs_residualCarrier ws _ t

/-- The reserve in the real mesh majorizes a carrier with the stated coefficient error. -/
theorem compact_residual_upper_of_reserve (i : Fin 24) (c : CompactMeshWave → ℝ)
    (hreserve : ((compactMeshRow i).residual.map fun w => |c w - w.weight|).sum ≤
      (compactMeshRow i).coefficientError)
    (t : ℝ) (ht₀ : 0 ≤ t) (ht₂ : t ≤ 2) :
    residualCarrier (compactMeshRow i).residual c t / 32768 ≤
      ((compactMeshRow i).residualUpper : ℝ) / 32768 := by
  have hmesh := (compact_real_mesh_bounds_23_20 i).2 t ht₀ ht₂
  have herr := (compact_residual_coefficient_error (compactMeshRow i).residual c t).trans hreserve
  linarith only [hmesh, (abs_le.mp herr).2]

private theorem residualCarrier_continuous (ws : List CompactMeshWave)
    (c : CompactMeshWave → ℝ) : Continuous (residualCarrier ws c) := by
  induction ws with
  | nil => exact continuous_const
  | cons w ws ih =>
    have hw : Continuous (fun t => c w * Real.cos (compactFrequency w.frequency * t -
        compactPhase w.phase)) := by fun_prop
    exact hw.add ih

private theorem projection_sub (a : ℤ) (z r : ℂ) :
    projection a (z - r) = projection a z - projection a r := by
  simp only [projection, Complex.sub_re, Complex.sub_im]
  ring

private theorem interval_projection (f : ℕ) (a : ℤ) :
    (∫ t in (0 : ℝ)..1, Real.cos (compactFrequency f * t - compactPhase a)) =
      projection a (intervalColumn f) := by
  simp only [Real.cos_sub]
  rw [intervalIntegral.integral_add
    (Continuous.intervalIntegrable (by fun_prop) ..) (Continuous.intervalIntegrable (by fun_prop) ..)]
  simp only [intervalIntegral.integral_mul_const, projection, intervalColumn]

private theorem midpoint_projection (N f : ℕ) (a : ℤ) :
    midpointTest N (fun t => Real.cos (compactFrequency f * t - compactPhase a)) =
      projection a (midpointColumn N f) := by
  simp only [Real.cos_sub, midpointTest, sum_add_distrib, ← sum_mul, projection, midpointColumn,
    add_div, mul_div_right_comm]

/-- The unrounded residual carrier evaluates to the projected signed interval moments. -/
theorem signed_interval_residual_carrier {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (ws : List CompactMeshWave) (c : CompactMeshWave → ℝ) :
    atomicPairTest s w (fun i j => x i + x j) (residualCarrier ws c) -
      (∫ t in (0 : ℝ)..1, residualCarrier ws c t) =
    (ws.map fun k => c k * projection k.phase
      (fourierColumn s w x k.frequency - intervalColumn k.frequency)).sum := by
  induction ws with
  | nil => simp [residualCarrier, atomicPairTest]
  | cons k ks ih =>
    let g (t : ℝ) := Real.cos (compactFrequency k.frequency * t - compactPhase k.phase)
    have he : residualCarrier (k :: ks) c = fun t => c k * g t + residualCarrier ks c t := rfl
    rw [he, atomicPairTest_add, intervalIntegral.integral_add
      (Continuous.intervalIntegrable (by unfold g; fun_prop) ..)
      ((residualCarrier_continuous ks c).intervalIntegrable ..), intervalIntegral.integral_const_mul]
    change atomicPairTest s w (fun i j => x i + x j) (fun t => c k * g t) +
      atomicPairTest s w (fun i j => x i + x j) (residualCarrier ks c) -
      (c k * (∫ t in (0 : ℝ)..1, g t) + (∫ t in (0 : ℝ)..1, residualCarrier ks c t)) = _
    simp only [List.map_cons, List.sum_cons]
    rw [← ih]
    have hpair := sumColumn s w x k.frequency k.phase
    have hint := interval_projection k.frequency k.phase
    change atomicPairTest s w (fun i j => x i + x j) g = _ at hpair
    change (∫ t in (0 : ℝ)..1, g t) = _ at hint
    rw [atomicPairTest_smul, hpair, hint, projection_sub]
    ring

/-- The unrounded residual carrier evaluates to the projected signed midpoint moments. -/
theorem signed_midpoint_residual_carrier {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (N : ℕ) (ws : List CompactMeshWave) (c : CompactMeshWave → ℝ) :
    atomicPairTest s w (fun i j => x i + x j) (residualCarrier ws c) - midpointTest N (residualCarrier ws c) =
    (ws.map fun k => c k * projection k.phase
      (fourierColumn s w x k.frequency - midpointColumn N k.frequency)).sum := by
  have hadd (f g : ℝ → ℝ) :
      midpointTest N (fun t => f t + g t) = midpointTest N f + midpointTest N g := by
    simp only [midpointTest, sum_add_distrib, add_div]
  have hmul (a : ℝ) (f : ℝ → ℝ) : midpointTest N (fun t => a * f t) = a * midpointTest N f := by
    simp only [midpointTest, ← mul_sum, mul_div_assoc]
  induction ws with
  | nil => simp [residualCarrier, atomicPairTest, midpointTest]
  | cons k ks ih =>
    let g (t : ℝ) := Real.cos (compactFrequency k.frequency * t - compactPhase k.phase)
    have he : residualCarrier (k :: ks) c = fun t => c k * g t + residualCarrier ks c t := rfl
    rw [he, atomicPairTest_add, hadd, hmul]
    simp only [List.map_cons, List.sum_cons]
    rw [← ih]
    have hpair := sumColumn s w x k.frequency k.phase
    have hmid := midpoint_projection N k.frequency k.phase
    change atomicPairTest s w (fun i j => x i + x j) g = _ at hpair
    change midpointTest N g = _ at hmid
    rw [atomicPairTest_smul, hpair, hmid, projection_sub]
    ring

private theorem abs_residualCarrier_lipschitz (ws : List CompactMeshWave)
    (hfreq : ∀ w ∈ ws, w.frequency ≤ 272) (c : CompactMeshWave → ℝ) (t u : ℝ) :
    |residualCarrier ws c t - residualCarrier ws c u| ≤
      ((ws.map fun w => |c w|).sum * 100) * |t - u| := by
  induction ws with
  | nil => simp [residualCarrier]
  | cons w ws ih =>
    have hf₀ : 0 ≤ compactFrequency w.frequency := by unfold compactFrequency; positivity
    have hf₁ : compactFrequency w.frequency ≤ 100 := by
      have hF : (w.frequency : ℝ) ≤ 272 := by exact_mod_cast hfreq w (by simp)
      unfold compactFrequency
      linarith only [mul_le_mul_of_nonneg_left hF Real.pi_pos.le, Real.pi_lt_d2]
    let g (t : ℝ) := Real.cos (compactFrequency w.frequency * t - compactPhase w.phase)
    have hg : |g t - g u| ≤ 100 * |t - u| := by
      unfold g
      refine (Real.abs_cos_sub_cos_le _ _).trans ?_
      rw [show compactFrequency w.frequency * t - compactPhase w.phase -
          (compactFrequency w.frequency * u - compactPhase w.phase) =
          compactFrequency w.frequency * (t - u) by ring, abs_mul, abs_of_nonneg hf₀]
      exact mul_le_mul_of_nonneg_right hf₁ (abs_nonneg _)
    have hw : |c w * g t - c w * g u| ≤ |c w| * (100 * |t - u|) := by
      rw [← mul_sub, abs_mul]
      exact mul_le_mul_of_nonneg_left hg (abs_nonneg _)
    have hr := ih (fun v hv => hfreq v (by simp [hv]))
    change |c w * g t + residualCarrier ws c t - (c w * g u + residualCarrier ws c u)| ≤ _
    rw [show c w * g t + residualCarrier ws c t - (c w * g u + residualCarrier ws c u) =
      (c w * g t - c w * g u) + (residualCarrier ws c t - residualCarrier ws c u) by ring]
    refine (abs_add_le _ _).trans ((add_le_add hw hr).trans_eq ?_)
    simp only [List.map_cons, List.sum_cons]
    ring

private theorem residual_metadata (i : Fin 24) :
    let r := compactMeshRow i
    (r.residual.map fun w => w.weight.natAbs).sum ≤ 10 ^ 10 ∧
    r.coefficientError ≤ 3 ∧ r.differenceUpper.natAbs ≤ 10 ^ 9 ∧
    r.residualUpper.natAbs ≤ 10 ^ 9 ∧ ∀ w ∈ r.residual, w.frequency ≤ 272 := by
  revert i
  decide +kernel

private theorem abs_coefficients {ws : List CompactMeshWave} (c : CompactMeshWave → ℝ) :
    (ws.map fun w => |c w|).sum ≤
      (ws.map fun w => |c w - w.weight|).sum + (((ws.map fun w => w.weight.natAbs).sum : ℕ) : ℝ) := by
  induction ws with
  | nil => simp
  | cons w ws ih =>
    have h := abs_sub_le (c w) (w.weight : ℝ) 0
    simp only [sub_zero] at h
    have hw : (w.weight.natAbs : ℝ) = |(w.weight : ℝ)| := by
      rw [← Int.cast_abs, ← Int.natCast_natAbs, Int.cast_natCast]
    simp only [List.map_cons, List.sum_cons, Nat.cast_add]
    linarith only [h, ih, hw]

private theorem clamp_lipschitz (t u : ℝ) :
    |min 2 (max 0 t) - min 2 (max 0 u)| ≤ |t - u| := by
  have he (v : ℝ) : min 2 (max 0 v) = clampTwo v := by
    rw [min_max_distrib_left, min_eq_right (by norm_num : (0 : ℝ) ≤ 2)]
    rfl
  rw [he, he]
  exact clampTwo_lipschitz t u

/-- Transfer from a signed Fourier inequality and an audited sum of coefficient errors. -/
theorem atomic_approx_dominating_23_20_of_reserved_row {ι : Type*} (s : Finset ι)
    (w x : ι → ℝ) (hw : ∀ k ∈ s, 0 ≤ w k) (hx : ∀ k ∈ s, 0 ≤ x k ∧ x k ≤ 1)
    (hDom : ∀ f : ℝ → ℝ, Continuous f → (∀ t, 0 ≤ f t) → (∀ t, f t ≤ 10 ^ 9) →
      (∀ t u, |f t - f u| ≤ 10 ^ 9 * |t - u|) →
      (∫ t in (0 : ℝ)..1, f t) ≤ atomicPairTest s w (fun k l => x k + x l) f + 1 / 1000000)
    (i : Fin 24) (c : CompactMeshWave → ℝ)
    (hreserve : ((compactMeshRow i).residual.map fun w => |c w - w.weight|).sum ≤
      (compactMeshRow i).coefficientError)
    (hfourier :
      let r := compactMeshRow i
      let V (t : ℝ) := residualCarrier r.residual c t / 32768;
      -(atomicPairTest s w (fun k l => x k - x l)
        (fun t => compactRealWaveSum r.difference |t| / 32768)) ≤
      (r.constant : ℝ) / 32768 + atomicPairTest s w (fun k l => x k + x l) V -
        (∫ t in (0 : ℝ)..1, V t)) :
    (23 : ℝ) / 20 < (∑ k ∈ s, w k) ^ 2 := by
  let r := compactMeshRow i
  let V (t : ℝ) := residualCarrier r.residual c t / 32768
  have hmeta := residual_metadata i
  obtain ⟨hs, he, ha, hu, hf⟩ := hmeta
  have hS : (((r.residual.map fun w => w.weight.natAbs).sum : ℕ) : ℝ) ≤ 10 ^ 10 := by exact_mod_cast hs
  have hE : (r.coefficientError : ℝ) ≤ 3 := by exact_mod_cast he
  have hA : |(r.differenceUpper : ℝ)| ≤ 10 ^ 9 := by
    exact_mod_cast (show |r.differenceUpper| ≤ (10 : ℤ) ^ 9 by
      rw [← Int.natCast_natAbs]; exact_mod_cast ha)
  have hU : |(r.residualUpper : ℝ)| ≤ 10 ^ 9 := by
    exact_mod_cast (show |r.residualUpper| ≤ (10 : ℤ) ^ 9 by
      rw [← Int.natCast_natAbs]; exact_mod_cast hu)
  have hsize : (r.residual.map fun w => |c w|).sum ≤ 10 ^ 10 + 3 := by
    linarith only [abs_coefficients (ws := r.residual) c, hS, hE, hreserve]
  have hV : Continuous V := (residualCarrier_continuous r.residual c).div_const _
  refine atomic_approx_dominating_23_20_of_row s w x hw hx hDom i V hV
    (compact_residual_upper_of_reserve i c hreserve) ?_ ?_ hfourier
  · intro t
    have hz := (abs_residualCarrier r.residual c (min 2 (max 0 t))).trans hsize
    have hb : max (0 : ℝ) ((r.differenceUpper : ℝ) + r.residualUpper) ≤ 2 * 10 ^ 9 :=
      max_le (by positivity) (by linarith only [(abs_le.mp hA).2, (abs_le.mp hU).2])
    dsimp [V]
    linarith only [hb, (abs_le.mp hA).1, (abs_le.mp hz).1]
  · intro t u
    let a : ℝ := min 2 (max 0 t)
    let b : ℝ := min 2 (max 0 u)
    have hC := abs_residualCarrier_lipschitz r.residual hf c a b
    change |residualCarrier r.residual c a / 32768 - residualCarrier r.residual c b / 32768| ≤ _
    rw [← sub_div, abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 32768)]
    refine (div_le_div_of_nonneg_right hC (by norm_num)).trans ?_
    rw [mul_div_right_comm]
    exact mul_le_mul
      (show (r.residual.map fun w => |c w|).sum * 100 / 32768 ≤ 10 ^ 9 by linarith only [hsize])
      (clamp_lipschitz t u) (abs_nonneg _) (by positivity)

private def negativeResidualWaves (i : Fin 24) : List CompactMeshWave :=
  (compactMeshRow i).residual.map fun w => { w with weight := -w.weight }

private def negativeResidualRaw (i : Fin 24) : ℤ :=
  ![7629584555419,
    6420414399398,
    1970352030,
    109695714009,
    6862339882129,
    1636260551801,
    3722532184879,
    35074879033562,
    13154643120678,
    2924757434513,
    12878160106557,
    28496506647025,
    5912589032627,
    7825704414715,
    10921419250047,
    9003642611259,
    5347721564321,
    13922237141234,
    23830927519711,
    1288019214783,
    2521729339115,
    5639778200037,
    7145673558623,
    2416749689089] i

set_option maxRecDepth 32768 in
set_option maxHeartbeats 0 in
private theorem negativeResidualGrid (i : Fin 24) :
    compactCheckGrid (compactMeshValue (negativeResidualWaves i) 32) 0 65
      (negativeResidualRaw i) = true := by
  fin_cases i <;> decide +kernel

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
private theorem negativeResidualMetadata (i : Fin 24) :
    let r := compactMeshRow i
    (∀ w ∈ negativeResidualWaves i, w.phase < 128) ∧
      (negativeResidualRaw i : ℚ) + 32768 * compactMeshError (negativeResidualWaves i) 32 ≤
        ((r.differenceUpper + 3 * max 0 (r.differenceUpper + r.residualUpper) -
          r.coefficientError : ℤ) : ℚ) * 32768 := by
  revert i
  decide +kernel

private theorem compactRealWaveSum_negated (ws : List CompactMeshWave) (t : ℝ) :
    compactRealWaveSum (ws.map fun w => { w with weight := -w.weight }) t =
      -compactRealWaveSum ws t := by
  induction ws with
  | nil => simp [compactRealWaveSum]
  | cons w ws ih =>
    simp only [compactRealWaveSum, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih]
    unfold compactRealWave
    push_cast
    ring

/-- The negative residual mesh supplies the midpoint error budget in all 24 rows. -/
theorem compact_midpoint_error_cost_of_reserve (i : Fin 24) (c : CompactMeshWave → ℝ)
    (hreserve : ((compactMeshRow i).residual.map fun w => |c w - w.weight|).sum ≤
      (compactMeshRow i).coefficientError) :
    let r := compactMeshRow i
    let B : ℝ := max 0 ((r.differenceUpper : ℝ) + r.residualUpper) / 32768
    ∀ t, 0 ≤ t → t ≤ 2 →
      B - (r.differenceUpper : ℝ) / 32768 - residualCarrier r.residual c t / 32768 ≤ 4 * B := by
  intro r B t ht₀ ht₂
  obtain ⟨hp, hmeta⟩ := negativeResidualMetadata i
  have hmeta' : (negativeResidualRaw i : ℝ) +
      32768 * (compactMeshError (negativeResidualWaves i) 32 : ℝ) ≤
      ((r.differenceUpper : ℝ) + 3 * max 0 ((r.differenceUpper : ℝ) + r.residualUpper) -
        r.coefficientError) * 32768 := by
    exact_mod_cast hmeta
  have hgrid (k : ℕ) (hk : k < 2 * 32 + 1) :
      compactMeshValue (negativeResidualWaves i) 32 k ≤ negativeResidualRaw i :=
    compactCheckGrid_sound (negativeResidualGrid i) (Nat.zero_le k) (by simpa using hk)
  have hmesh := compactRealWaveSum_upper (negativeResidualWaves i) (L := 2)
    (by decide : 32 ∣ 512) (by decide) hp (negativeResidualRaw i) hgrid ht₀ (by simpa using ht₂)
  rw [negativeResidualWaves, compactRealWaveSum_negated] at hmesh
  have herr := (compact_residual_coefficient_error r.residual c t).trans hreserve
  change |residualCarrier r.residual c t - compactRealWaveSum r.residual t| ≤
    (r.coefficientError : ℝ) at herr
  change -compactRealWaveSum r.residual t ≤
    (negativeResidualRaw i : ℝ) / 32768 + (compactMeshError (negativeResidualWaves i) 32 : ℝ) at hmesh
  dsimp only [B]
  linarith only [hmesh, hmeta', (abs_le.mp herr).1]

/-- Exact midpoint transfer with a separate budget for the positive error measure. -/
theorem atomic_midpoint_dominating_23_20_of_reserved_row {ι η : Type*}
    (s : Finset ι) (w x : ι → ℝ) (hw : ∀ k ∈ s, 0 ≤ w k) (hx : ∀ k ∈ s, 0 ≤ x k ∧ x k ≤ 1)
    (err : Finset η) (v y : η → ℝ) (hv : ∀ k ∈ err, 0 ≤ v k)
    (hy : ∀ k ∈ err, 0 ≤ y k ∧ y k ≤ 2) {N : ℕ} (hN : 0 < N)
    (hDom : ∀ f : ℝ → ℝ, (∀ t, 0 ≤ t → t ≤ 2 → 0 ≤ f t) →
      midpointTest N f ≤ atomicPairTest s w (fun k l => x k + x l) f + ∑ k ∈ err, v k * f (y k))
    (i : Fin 24) (c : CompactMeshWave → ℝ)
    (hreserve : ((compactMeshRow i).residual.map fun w => |c w - w.weight|).sum ≤
      (compactMeshRow i).coefficientError)
    (hfourier :
      let r := compactMeshRow i
      let V (t : ℝ) := residualCarrier r.residual c t / 32768;
      -(atomicPairTest s w (fun k l => x k - x l)
        (fun t => compactRealWaveSum r.difference |t| / 32768)) ≤
      (r.constant : ℝ) / 32768 + atomicPairTest s w (fun k l => x k + x l) V - midpointTest N V) :
    (23 : ℝ) / 20 < (∑ k ∈ s, w k) ^ 2 + 4 * ∑ k ∈ err, v k := by
  let r := compactMeshRow i
  let A : ℝ := (r.differenceUpper : ℝ) / 32768
  let B : ℝ := max 0 ((r.differenceUpper : ℝ) + r.residualUpper) / 32768
  let V (t : ℝ) := residualCarrier r.residual c t / 32768
  let F (t : ℝ) := B - A - V t
  let D := atomicPairTest s w (fun k l => x k - x l)
    (fun t => compactRealWaveSum r.difference |t| / 32768)
  let M := (∑ k ∈ s, w k) ^ 2
  let E := ∑ k ∈ err, v k
  have hB₀ : 0 ≤ B := div_nonneg (le_max_left _ _) (by norm_num)
  have hB : A + (r.residualUpper : ℝ) / 32768 ≤ B := by
    dsimp [A, B]
    rw [← add_div]
    exact div_le_div_of_nonneg_right (le_max_right _ _) (by norm_num)
  have htest := hDom F (fun t ht₀ ht₂ => by
    have hU := compact_residual_upper_of_reserve i c hreserve t ht₀ ht₂
    change V t ≤ (r.residualUpper : ℝ) / 32768 at hU
    change 0 ≤ B - A - V t
    linarith only [hB, hU])
  have herr : (∑ k ∈ err, v k * F (y k)) ≤ 4 * B * E := by
    unfold E
    rw [mul_sum]
    exact sum_le_sum fun k hk => by
      have h : F (y k) ≤ 4 * B :=
        compact_midpoint_error_cost_of_reserve i c hreserve (y k) (hy k hk).1 (hy k hk).2
      rw [mul_comm (4 * B) (v k)]
      exact mul_le_mul_of_nonneg_left h (hv k hk)
  unfold F at htest
  rw [midpointTest_sub, midpointTest_const N hN, atomicPairTest_sub, atomicPairTest_const] at htest
  change B - A - midpointTest N V ≤ (B - A) * M -
    atomicPairTest s w (fun k l => x k + x l) V + _ at htest
  have hD : D ≤ A * M := by
    unfold D M
    rw [← atomicPairTest_const s w (fun k l => x k - x l) A]
    unfold atomicPairTest
    apply sum_le_sum
    intro k hk
    apply sum_le_sum
    intro l hl
    have ht : |x k - x l| ≤ 1 := abs_le.mpr
      ⟨by linarith [(hx k hk).1, (hx l hl).2], by linarith [(hx k hk).2, (hx l hl).1]⟩
    exact mul_le_mul_of_nonneg_left
      (div_le_div_of_nonneg_right ((compact_real_mesh_bounds_23_20 i).1 _ (abs_nonneg _) ht)
        (by norm_num)) (mul_nonneg (hw k hk) (hw l hl))
  change -D ≤ (r.constant : ℝ) / 32768 +
    atomicPairTest s w (fun k l => x k + x l) V - midpointTest N V at hfourier
  have hs : ((r.constant : ℝ) + r.differenceUpper) * 1000000 +
      max 0 ((r.differenceUpper : ℝ) + r.residualUpper) * 150001 + 32768 < 0 := by
    exact_mod_cast (compact_mesh_certificate_23_20 i).2.2.2.2
  have hslack : (r.constant : ℝ) / 32768 + A + (3 / 20) * B < 0 := by
    dsimp [A, B] at *
    linarith only [hs, hB₀]
  by_contra! hsmall
  change M + 4 * E ≤ 23 / 20 at hsmall
  have hm := mul_le_mul_of_nonneg_left hsmall hB₀
  nlinarith only [hD, htest, herr, hfourier, hslack, hm]

private def certificatePi : ℚ := 314159265358979323846 / 10 ^ 20

private theorem certificatePi_error : |Real.pi - (certificatePi : ℝ)| ≤ 1 / 10 ^ 19 := by
  rw [abs_le]
  norm_num [certificatePi]
  constructor <;> linarith [Real.pi_gt_d20, Real.pi_lt_d20]

private def reducedAngle (a : ℤ) (b : ℕ) : ℤ :=
  (a + (b : ℤ)) % (2 * (b : ℤ)) - b

private def cosPolynomial (x : ℚ) : ℚ :=
  ((List.range 16).map fun k => (-x ^ 2) ^ k / ((2 * k).factorial : ℚ)).sum

private def certCos (a : ℤ) (b : ℕ) : ℚ :=
  let p := cosPolynomial (certificatePi * (reducedAngle a b : ℚ) / b)
  (⌊p * 10 ^ 15⌋ : ℤ) / (10 ^ 15 : ℚ)

private def certSin (a : ℤ) (b : ℕ) : ℚ := certCos ((b : ℤ) - 2 * a) (2 * b)

private def trigTolerance : ℚ := 1 / 10 ^ 14

private theorem listRatSum_cast {α : Type*} (l : List α) (g : α → ℚ) :
    ((l.map g).sum : ℝ) = (l.map fun x => (g x : ℝ)).sum := by
  induction l with
  | nil => simp
  | cons a l ih => simp [ih]

private theorem cosine_polynomial_re (x : ℚ) (n : ℕ) :
    (∑ j ∈ range (2 * n), ((x : ℂ) * Complex.I) ^ j / (j.factorial : ℂ)).re =
      ((List.range n).map fun k => (((-x ^ 2) ^ k / (2 * k).factorial : ℚ) : ℝ)).sum := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by omega, sum_range_succ, sum_range_succ,
      Complex.add_re, Complex.add_re, ih, List.range_succ, List.map_append, List.sum_append]
    have he : ((x : ℂ) * Complex.I) ^ (2 * n) = ((-x ^ 2 : ℚ) : ℂ) ^ n := by
      rw [pow_mul]
      congr 1
      push_cast
      rw [mul_pow, Complex.I_sq]
      ring
    have he' : ((x : ℂ) * Complex.I) ^ (2 * n) = (((-x ^ 2) ^ n : ℚ) : ℝ) := by
      rw [he, Rat.cast_pow, Complex.ofReal_pow, Complex.ofReal_ratCast]
    rw [show ((x : ℂ) * Complex.I) ^ (2 * n + 1) =
      ((x : ℂ) * Complex.I) ^ (2 * n) * ((x : ℂ) * Complex.I) by rw [pow_succ], he']
    rw [← Complex.ofReal_ratCast x]
    simp only [Complex.mul_re, Complex.div_natCast_re, Complex.ofReal_re, Complex.ofReal_im,
      Complex.I_re, Complex.I_im, Complex.mul_im, mul_zero, zero_mul, sub_zero, add_zero,
      List.map_cons, List.map_nil, List.sum_cons, List.sum_nil]
    push_cast
    ring

private theorem cosPolynomial_error {x : ℚ} (hx : |(x : ℝ)| ≤ 16 / 5) :
    |Real.cos (x : ℝ) - (cosPolynomial x : ℝ)| ≤ (1 : ℝ) / 10 ^ 16 := by
  have hn : ‖((x : ℂ) * Complex.I)‖ = |(x : ℝ)| := by
    simp [Complex.norm_ratCast]
  have h := Complex.exp_bound' (x := (x : ℂ) * Complex.I) (n := 32) (by rw [hn]; linarith)
  rw [hn] at h
  have hre := (Complex.abs_re_le_norm _).trans h
  rw [Complex.sub_re, show ((x : ℂ) * Complex.I).exp.re = Real.cos (x : ℝ) by
    exact Complex.exp_ofReal_mul_I_re (x : ℝ),
    show 32 = 2 * 16 by decide, cosine_polynomial_re, ← listRatSum_cast] at hre
  change |Real.cos (x : ℝ) - (cosPolynomial x : ℝ)| ≤ _ at hre
  refine hre.trans ?_
  have hp := pow_le_pow_left₀ (abs_nonneg (x : ℝ)) hx 32
  have ht := mul_le_mul_of_nonneg_right hp
    (show (0 : ℝ) ≤ 2 / (32 : ℕ).factorial by positivity)
  norm_num at ht ⊢
  linarith

private theorem certCos_error (a : ℤ) {b : ℕ} (hb : 0 < b) :
    |Real.cos (Real.pi * (a : ℝ) / b) - (certCos a b : ℝ)| ≤ trigTolerance := by
  let r := reducedAngle a b
  let q : ℤ := (a + b) / (2 * (b : ℤ))
  have hbZ : (0 : ℤ) < b := by exact_mod_cast hb
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb
  have hr : |r| ≤ b := by
    have hl := Int.emod_nonneg (a + b) (show 2 * (b : ℤ) ≠ 0 by omega)
    have hh := Int.emod_lt_of_pos (a + b) (show 0 < 2 * (b : ℤ) by omega)
    dsimp [r, reducedAngle]
    rw [abs_le]
    omega
  have he : a = r + 2 * (b : ℤ) * q := by
    have h := Int.emod_add_mul_ediv (a + b) (2 * (b : ℤ))
    dsimp [q, r, reducedAngle]
    linarith only [h]
  have hrR : |(r : ℝ)| ≤ b := by exact_mod_cast hr
  let x : ℚ := certificatePi * (r : ℚ) / b
  have hx : |(x : ℝ)| ≤ 16 / 5 := by
    push_cast [x]
    rw [abs_div, abs_mul, abs_of_pos hbR, abs_of_nonneg (by norm_num [certificatePi] : 0 ≤ (certificatePi : ℝ))]
    apply (div_le_iff₀ hbR).2
    have h := mul_le_mul_of_nonneg_left hrR (show 0 ≤ (certificatePi : ℝ) by norm_num [certificatePi])
    have hp := mul_le_mul_of_nonneg_right (show (certificatePi : ℝ) ≤ 16 / 5 by norm_num [certificatePi]) hbR.le
    exact h.trans hp
  have hshift : Real.cos (Real.pi * (a : ℝ) / b) = Real.cos (Real.pi * (r : ℝ) / b) := by
    have h : (a : ℝ) = r + 2 * (b : ℝ) * q := by exact_mod_cast he
    rw [h, show Real.pi * ((r : ℝ) + 2 * b * q) / b =
      Real.pi * (r : ℝ) / b + (q : ℝ) * (2 * Real.pi) by field_simp,
      Real.cos_add_int_mul_two_pi]
  have hd : |Real.pi * (r : ℝ) / b - (x : ℝ)| ≤ 1 / 10 ^ 19 := by
    push_cast [x]
    rw [← sub_div, ← sub_mul, abs_div, abs_mul, abs_of_pos hbR]
    exact (div_le_iff₀ hbR).2
      (mul_le_mul certificatePi_error hrR (abs_nonneg _) (by norm_num))
  let p := cosPolynomial x
  have hround : |(p : ℝ) - (certCos a b : ℝ)| ≤ 1 / 10 ^ 15 := by
    have hl := Int.floor_le (p * (10 : ℚ) ^ 15)
    have hh := Int.lt_floor_add_one (p * (10 : ℚ) ^ 15)
    have hlR : (⌊p * (10 : ℚ) ^ 15⌋ : ℝ) ≤ (p : ℝ) * 10 ^ 15 := by exact_mod_cast hl
    have hhR : (p : ℝ) * 10 ^ 15 < (⌊p * (10 : ℚ) ^ 15⌋ : ℝ) + 1 := by exact_mod_cast hh
    have hc : certCos a b = ((⌊p * (10 : ℚ) ^ 15⌋ : ℤ) : ℚ) / (10 ^ 15 : ℚ) := rfl
    rw [hc]
    push_cast
    rw [abs_le]
    constructor
    · have hl' := (div_le_iff₀ (by norm_num : (0 : ℝ) < 10 ^ 15)).2 hlR
      linarith only [hl']
    · have hh' := (lt_div_iff₀ (by norm_num : (0 : ℝ) < 10 ^ 15)).2 hhR
      rw [add_div] at hh'
      linarith only [hh']
  rw [hshift]
  have hcos := (Real.abs_cos_sub_cos_le (Real.pi * (r : ℝ) / b) (x : ℝ)).trans hd
  have ht := (abs_sub_le _ (Real.cos (x : ℝ)) _).trans
    (add_le_add hcos ((abs_sub_le _ (p : ℝ) _).trans (add_le_add (cosPolynomial_error hx) hround)))
  exact ht.trans (by norm_num [trigTolerance])

private theorem certSin_error (a : ℤ) {b : ℕ} (hb : 0 < b) :
    |Real.sin (Real.pi * (a : ℝ) / b) - (certSin a b : ℝ)| ≤ trigTolerance := by
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb
  have h := certCos_error ((b : ℤ) - 2 * a) (b := 2 * b) (by omega)
  push_cast at h
  rw [show Real.pi * ((b : ℝ) - 2 * a) / (2 * b) =
    Real.pi / 2 - Real.pi * (a : ℝ) / b by field_simp, Real.cos_pi_div_two_sub] at h
  exact h

/-! The dual terms use the Phase 55 manifest's frequency, kind, phase (or
tangent radius), and positive integral weight. The mesh combines terms
that share a frequency or a frequency and phase. -/

private structure DualTerm where
  frequency : ℕ
  kind : ℕ
  parameter : ℤ
  weight : ℕ
  deriving DecidableEq

private def dualTerms : Fin 24 → List DualTerm
  | 0 => [⟨12, 2, (-4), 1516⟩, ⟨14, 2, (-4), 278⟩, ⟨32, 1, 32, 2047⟩, ⟨38, 2, (-12), 1502⟩,
    ⟨40, 2, (-8), 43⟩, ⟨56, 2, 8, 434⟩, ⟨64, 1, 32, 1206⟩, ⟨72, 2, (-8), 36⟩,
    ⟨74, 2, (-4), 828⟩, ⟨96, 1, 32, 1376⟩, ⟨96, 5, 8, 1303⟩, ⟨98, 2, (-32), 1152⟩,
    ⟨116, 2, 20, 29⟩, ⟨118, 2, 16, 69⟩, ⟨132, 7, 10, 208⟩, ⟨144, 2, 8, 105⟩,
    ⟨144, 2, 12, 82⟩, ⟨160, 0, 0, 98⟩, ⟨178, 2, 4, 19⟩, ⟨180, 2, 4, 42⟩,
    ⟨194, 7, 10, 42⟩, ⟨210, 2, (-4), 19⟩, ⟨230, 7, 10, 8⟩, ⟨248, 2, (-28), 4⟩,
    ⟨266, 7, 10, 3⟩, ⟨272, 2, (-32), 1⟩]
  | 1 => [⟨18, 2, 0, 1538⟩, ⟨32, 1, 36, 3099⟩, ⟨34, 2, (-28), 493⟩, ⟨34, 2, (-24), 1107⟩,
    ⟨36, 2, (-20), 359⟩, ⟨60, 2, 4, 3471⟩, ⟨64, 1, 64, 4095⟩, ⟨78, 2, 8, 89⟩,
    ⟨80, 2, 8, 1298⟩, ⟨96, 0, 0, 938⟩, ⟨108, 2, 12, 331⟩, ⟨110, 2, 12, 200⟩,
    ⟨130, 7, 10, 216⟩, ⟨146, 2, 0, 113⟩, ⟨146, 2, 4, 33⟩, ⟨160, 0, 0, 53⟩,
    ⟨162, 7, 10, 15⟩, ⟨182, 2, (-16), 18⟩, ⟨210, 7, 10, 10⟩, ⟨224, 8, 0, 8⟩,
    ⟨244, 7, 10, 4⟩, ⟨256, 8, 32, 2⟩]
  | 2 => [⟨4, 7, 69, 24⟩, ⟨20, 2, (-4), 14⟩, ⟨30, 7, 10, 4⟩, ⟨32, 1, 104, 13⟩,
    ⟨40, 2, 4, 8⟩, ⟨40, 2, 8, 3⟩, ⟨56, 7, 18, 1⟩, ⟨62, 7, 10, 1⟩]
  | 3 => [⟨22, 2, 0, 33⟩, ⟨24, 2, 0, 10⟩, ⟨32, 1, 72, 50⟩, ⟨36, 7, 6, 7⟩,
    ⟨46, 2, 8, 39⟩, ⟨60, 7, 10, 19⟩, ⟨62, 7, 10, 2⟩, ⟨78, 2, 0, 5⟩,
    ⟨80, 2, 0, 5⟩, ⟨94, 7, 10, 6⟩, ⟨110, 2, 8, 2⟩]
  | 4 => [⟨14, 2, 0, 2477⟩, ⟨32, 1, 32, 3004⟩, ⟨36, 2, (-16), 479⟩, ⟨38, 2, (-12), 1473⟩,
    ⟨56, 2, 8, 905⟩, ⟨64, 1, 40, 1204⟩, ⟨72, 7, 6, 129⟩, ⟨90, 2, (-4), 721⟩,
    ⟨90, 2, 0, 2546⟩, ⟨96, 1, 80, 4095⟩, ⟨108, 2, 12, 1752⟩, ⟨124, 7, 10, 675⟩,
    ⟨138, 2, 8, 94⟩, ⟨140, 2, 8, 184⟩, ⟨160, 0, 0, 112⟩, ⟨174, 2, 0, 60⟩,
    ⟨188, 7, 10, 15⟩]
  | 5 => [⟨16, 2, 0, 52⟩, ⟨18, 2, 0, 1010⟩, ⟨26, 7, 11, 680⟩, ⟨32, 1, 8, 2047⟩,
    ⟨34, 2, (-16), 1672⟩, ⟨36, 2, (-8), 422⟩, ⟨58, 7, 11, 93⟩, ⟨60, 7, 10, 89⟩,
    ⟨76, 2, 8, 146⟩, ⟨90, 7, 10, 95⟩, ⟨92, 7, 10, 4⟩, ⟨108, 2, 12, 50⟩,
    ⟨126, 7, 10, 33⟩, ⟨140, 2, 8, 19⟩, ⟨160, 0, 0, 8⟩, ⟨174, 2, 8, 4⟩,
    ⟨190, 7, 10, 1⟩]
  | 6 => [⟨24, 2, 4, 415⟩, ⟨32, 1, 40, 1023⟩, ⟨46, 2, (-4), 306⟩, ⟨64, 1, 120, 827⟩,
    ⟨72, 2, 0, 500⟩, ⟨72, 2, 4, 170⟩, ⟨86, 7, 11, 170⟩, ⟨96, 8, 40, 6⟩,
    ⟨118, 2, (-4), 61⟩, ⟨130, 7, 10, 81⟩, ⟨140, 2, 16, 45⟩, ⟨158, 7, 10, 1⟩,
    ⟨160, 0, 0, 8⟩, ⟨178, 2, (-4), 3⟩, ⟨184, 7, 10, 1⟩, ⟨21, 2, 0, 366⟩,
    ⟨47, 2, (-4), 411⟩]
  | 7 => [⟨16, 2, (-4), 4919⟩, ⟨20, 2, 0, 980⟩, ⟨32, 1, 36, 8191⟩, ⟨64, 1, 40, 7111⟩,
    ⟨78, 2, 4, 3856⟩, ⟨96, 1, 0, 3776⟩, ⟨102, 2, (-16), 409⟩, ⟨102, 2, (-12), 173⟩,
    ⟨104, 2, (-16), 2135⟩, ⟨118, 7, 11, 42⟩, ⟨120, 7, 10, 245⟩, ⟨132, 7, 10, 321⟩,
    ⟨148, 2, 16, 462⟩, ⟨162, 7, 10, 240⟩, ⟨164, 7, 10, 195⟩, ⟨176, 2, 12, 333⟩,
    ⟨184, 7, 10, 135⟩, ⟨39, 2, (-8), 5278⟩, ⟨59, 2, 12, 4419⟩]
  | 8 => [⟨32, 1, 34, 3954⟩, ⟨36, 2, (-16), 2505⟩, ⟨64, 1, 36, 1949⟩, ⟨70, 2, (-12), 882⟩,
    ⟨88, 2, 12, 1294⟩, ⟨96, 1, 48, 1662⟩, ⟨104, 2, (-12), 256⟩, ⟨106, 2, (-4), 41⟩,
    ⟨118, 2, 20, 908⟩, ⟨128, 1, 48, 920⟩, ⟨136, 7, 10, 10⟩, ⟨146, 2, 12, 552⟩,
    ⟨158, 7, 10, 130⟩, ⟨160, 0, 0, 261⟩, ⟨174, 2, 8, 199⟩, ⟨184, 7, 10, 67⟩,
    ⟨11, 2, (-4), 4095⟩, ⟨47, 2, 0, 128⟩, ⟨51, 2, 4, 1057⟩]
  | 9 => [⟨32, 1, 34, 1023⟩, ⟨36, 2, (-16), 142⟩, ⟨52, 2, 4, 110⟩, ⟨64, 1, 36, 536⟩,
    ⟨72, 2, (-12), 85⟩, ⟨72, 2, (-8), 137⟩, ⟨92, 2, 16, 653⟩, ⟨96, 1, 48, 762⟩,
    ⟨118, 2, 12, 428⟩, ⟨128, 0, 0, 129⟩, ⟨128, 1, 80, 314⟩, ⟨130, 7, 10, 7⟩,
    ⟨142, 2, 4, 246⟩, ⟨156, 7, 10, 112⟩, ⟨174, 2, 8, 45⟩, ⟨184, 7, 10, 17⟩,
    ⟨13, 2, (-4), 865⟩, ⟨37, 2, (-12), 530⟩, ⟨55, 2, 8, 207⟩]
  | 10 => [⟨32, 1, 40, 3577⟩, ⟨36, 2, (-16), 1112⟩, ⟨38, 2, (-12), 677⟩, ⟨54, 2, 4, 1736⟩,
    ⟨64, 1, 48, 2303⟩, ⟨72, 2, (-16), 280⟩, ⟨90, 2, 8, 3589⟩, ⟨96, 1, 64, 4095⟩,
    ⟨112, 2, 12, 1692⟩, ⟨126, 7, 10, 793⟩, ⟨128, 0, 0, 170⟩, ⟨140, 2, 8, 21⟩,
    ⟨142, 2, 8, 392⟩, ⟨162, 7, 10, 186⟩, ⟨176, 2, 4, 128⟩, ⟨184, 7, 10, 49⟩,
    ⟨13, 2, (-4), 3771⟩, ⟨53, 2, 4, 211⟩]
  | 11 => [⟨32, 1, 54, 8191⟩, ⟨32, 5, 72, 7963⟩, ⟨48, 2, 8, 1321⟩, ⟨64, 1, 56, 3438⟩,
    ⟨66, 7, 10, 832⟩, ⟨80, 2, 4, 3156⟩, ⟨96, 0, 0, 2459⟩, ⟨108, 2, 4, 1111⟩,
    ⟨110, 2, 4, 421⟩, ⟨126, 7, 10, 578⟩, ⟨144, 2, (-4), 253⟩, ⟨160, 0, 0, 109⟩,
    ⟨174, 2, (-16), 28⟩, ⟨25, 2, 4, 5439⟩, ⟨27, 2, 8, 1347⟩, ⟨49, 2, 8, 473⟩,
    ⟨51, 2, 12, 3016⟩]
  | 12 => [⟨22, 2, 0, 1208⟩, ⟨32, 1, 52, 2047⟩, ⟨32, 5, 72, 841⟩, ⟨64, 1, 26, 613⟩,
    ⟨80, 2, 4, 439⟩, ⟨82, 2, 4, 48⟩, ⟨98, 7, 10, 420⟩, ⟨110, 2, 12, 126⟩,
    ⟨112, 2, 12, 206⟩, ⟨126, 7, 10, 159⟩, ⟨146, 2, (-4), 69⟩, ⟨162, 7, 10, 43⟩,
    ⟨176, 2, 0, 24⟩, ⟨184, 7, 10, 8⟩, ⟨27, 2, 8, 326⟩, ⟨43, 2, 0, 348⟩,
    ⟨45, 2, 4, 816⟩]
  | 13 => [⟨32, 1, 36, 2047⟩, ⟨56, 2, 8, 724⟩, ⟨64, 1, 36, 1429⟩, ⟨70, 2, (-12), 544⟩,
    ⟨72, 2, (-8), 150⟩, ⟨92, 2, 16, 1211⟩, ⟨96, 1, 44, 1570⟩, ⟨110, 2, 12, 599⟩,
    ⟨124, 7, 10, 290⟩, ⟨128, 5, 0, 844⟩, ⟨140, 2, (-8), 101⟩, ⟨166, 7, 10, 55⟩,
    ⟨178, 2, 12, 67⟩, ⟨184, 7, 10, 33⟩, ⟨15, 2, (-4), 1261⟩, ⟨21, 2, 0, 111⟩,
    ⟨37, 2, (-12), 1358⟩]
  | 14 => [⟨12, 2, (-4), 4563⟩, ⟨24, 7, 16, 153⟩, ⟨32, 1, 22, 8191⟩, ⟨34, 2, (-24), 6677⟩,
    ⟨60, 2, 8, 3538⟩, ⟨62, 2, 8, 1468⟩, ⟨64, 1, 64, 6055⟩, ⟨80, 2, 4, 1762⟩,
    ⟨80, 2, 8, 279⟩, ⟨94, 7, 10, 742⟩, ⟨96, 0, 0, 577⟩, ⟨110, 2, 8, 144⟩,
    ⟨110, 2, 12, 553⟩, ⟨128, 0, 0, 324⟩, ⟨144, 2, 4, 94⟩, ⟨146, 2, 4, 75⟩,
    ⟨162, 7, 10, 81⟩, ⟨178, 2, (-8), 46⟩, ⟨184, 7, 10, 19⟩]
  | 15 => [⟨32, 1, 32, 3093⟩, ⟨36, 2, (-16), 1599⟩, ⟨48, 2, 0, 742⟩, ⟨64, 1, 26, 1400⟩,
    ⟨68, 2, (-28), 415⟩, ⟨92, 2, 8, 2894⟩, ⟨92, 2, 12, 698⟩, ⟨96, 1, 64, 4095⟩,
    ⟨112, 2, 12, 1297⟩, ⟨126, 7, 10, 704⟩, ⟨142, 2, 8, 117⟩, ⟨144, 2, 8, 183⟩,
    ⟨162, 7, 10, 164⟩, ⟨176, 2, 8, 114⟩, ⟨184, 7, 10, 44⟩, ⟨11, 2, (-4), 3735⟩,
    ⟨51, 2, 4, 433⟩]
  | 16 => [⟨16, 2, (-4), 254⟩, ⟨32, 1, 36, 1500⟩, ⟨40, 2, (-8), 304⟩, ⟨64, 1, 10, 2047⟩,
    ⟨66, 2, (-20), 607⟩, ⟨68, 2, (-16), 1117⟩, ⟨98, 7, 10, 187⟩, ⟨112, 2, 8, 7⟩,
    ⟨112, 2, 12, 191⟩, ⟨126, 7, 10, 123⟩, ⟨144, 2, 4, 30⟩, ⟨144, 2, 8, 25⟩,
    ⟨162, 7, 10, 1⟩, ⟨164, 7, 10, 34⟩, ⟨178, 2, 0, 33⟩, ⟨184, 7, 10, 16⟩,
    ⟨15, 2, (-4), 1063⟩, ⟨43, 2, (-4), 723⟩, ⟨47, 2, 0, 248⟩]
  | 17 => [⟨18, 2, 0, 1043⟩, ⟨32, 1, 32, 4095⟩, ⟨38, 2, (-12), 2485⟩, ⟨64, 1, 34, 2085⟩,
    ⟨72, 7, 6, 535⟩, ⟨86, 2, 0, 2937⟩, ⟨96, 1, 100, 3797⟩, ⟨106, 2, 4, 636⟩,
    ⟨106, 2, 8, 1675⟩, ⟨120, 7, 10, 692⟩, ⟨140, 2, 4, 179⟩, ⟨158, 7, 10, 71⟩,
    ⟨178, 2, 12, 17⟩, ⟨180, 2, 12, 32⟩, ⟨184, 7, 10, 30⟩, ⟨19, 2, 0, 1538⟩,
    ⟨59, 2, 8, 1723⟩]
  | 18 => [⟨32, 1, 26, 65535⟩, ⟨32, 5, (-4), 15608⟩, ⟨34, 2, (-20), 6124⟩, ⟨64, 1, 40, 1892⟩,
    ⟨72, 2, (-4), 567⟩, ⟨84, 2, 12, 1662⟩, ⟨96, 1, 64, 1375⟩, ⟨100, 7, 10, 810⟩,
    ⟨112, 2, 8, 1816⟩, ⟨124, 7, 10, 225⟩, ⟨126, 7, 10, 890⟩, ⟨140, 2, 4, 9⟩,
    ⟨142, 2, 0, 260⟩, ⟨142, 2, 4, 212⟩, ⟨162, 7, 10, 251⟩, ⟨176, 2, 0, 191⟩,
    ⟨184, 7, 10, 78⟩, ⟨13, 2, (-4), 12060⟩, ⟨33, 2, (-24), 55327⟩]
  | 19 => [⟨56, 2, (-4), 255⟩, ⟨64, 1, 84, 700⟩, ⟨76, 2, 12, 363⟩, ⟨92, 7, 10, 150⟩,
    ⟨106, 2, 4, 10⟩, ⟨108, 2, 4, 53⟩, ⟨128, 0, 0, 24⟩, ⟨148, 2, (-8), 15⟩,
    ⟨160, 0, 0, 8⟩, ⟨180, 2, (-28), 1⟩, ⟨19, 2, 0, 145⟩, ⟨21, 2, 4, 175⟩,
    ⟨31, 7, 10, 324⟩, ⟨39, 2, (-16), 5⟩, ⟨41, 2, (-12), 16⟩, ⟨57, 2, (-4), 273⟩]
  | 20 => [⟨12, 2, (-4), 643⟩, ⟨32, 1, 32, 650⟩, ⟨36, 2, (-16), 301⟩, ⟨38, 2, (-12), 121⟩,
    ⟨60, 2, 16, 708⟩, ⟨62, 2, 20, 106⟩, ⟨64, 1, 54, 1023⟩, ⟨78, 2, 4, 251⟩,
    ⟨80, 2, 8, 102⟩, ⟨96, 1, 26, 200⟩, ⟨96, 5, 12, 6⟩, ⟨112, 2, 16, 72⟩,
    ⟨114, 2, 16, 69⟩, ⟨130, 7, 10, 111⟩, ⟨144, 2, 8, 77⟩, ⟨160, 0, 0, 32⟩,
    ⟨162, 7, 10, 6⟩, ⟨178, 2, 8, 26⟩, ⟨184, 7, 10, 14⟩]
  | 21 => [⟨32, 1, 26, 16383⟩, ⟨32, 5, (-4), 3749⟩, ⟨34, 2, (-20), 2115⟩, ⟨64, 1, 34, 605⟩,
    ⟨70, 2, (-16), 123⟩, ⟨72, 2, (-8), 223⟩, ⟨86, 2, 16, 318⟩, ⟨96, 1, 50, 387⟩,
    ⟨100, 7, 10, 77⟩, ⟨114, 2, 8, 390⟩, ⟨126, 7, 10, 288⟩, ⟨142, 2, 4, 88⟩,
    ⟨144, 2, 4, 34⟩, ⟨160, 0, 0, 1⟩, ⟨162, 7, 10, 64⟩, ⟨176, 2, 0, 48⟩,
    ⟨184, 7, 10, 19⟩, ⟨13, 2, (-4), 3077⟩, ⟨33, 2, (-24), 13235⟩]
  | 22 => [⟨6, 7, 67, 8191⟩, ⟨20, 2, 0, 5434⟩, ⟨50, 2, (-4), 3378⟩, ⟨64, 1, 102, 6137⟩,
    ⟨72, 2, 8, 604⟩, ⟨72, 2, 12, 1458⟩, ⟨74, 2, 8, 2561⟩, ⟨88, 7, 11, 1502⟩,
    ⟨102, 2, (-20), 356⟩, ⟨102, 2, (-16), 41⟩, ⟨118, 2, 4, 82⟩, ⟨130, 7, 10, 172⟩,
    ⟨144, 2, 0, 90⟩, ⟨164, 7, 10, 24⟩, ⟨184, 2, 24, 5⟩, ⟨33, 7, 10, 5090⟩,
    ⟨49, 2, (-4), 1467⟩]
  | 23 => [⟨14, 2, (-4), 57⟩, ⟨32, 1, 34, 681⟩, ⟨36, 2, (-16), 430⟩, ⟨60, 2, 12, 832⟩,
    ⟨64, 1, 50, 1023⟩, ⟨64, 5, 76, 528⟩, ⟨76, 2, (-4), 3⟩, ⟨78, 2, 0, 278⟩,
    ⟨92, 2, 8, 21⟩, ⟨92, 2, 12, 374⟩, ⟨96, 1, 50, 595⟩, ⟨112, 2, 16, 245⟩,
    ⟨128, 0, 0, 160⟩, ⟨142, 2, 8, 76⟩, ⟨144, 2, 8, 15⟩, ⟨160, 0, 0, 12⟩,
    ⟨162, 7, 10, 33⟩, ⟨176, 2, 4, 26⟩, ⟨178, 2, 0, 1⟩, ⟨192, 0, 0, 11⟩,
    ⟨206, 2, (-4), 3⟩, ⟨13, 2, (-4), 522⟩]
  | _ => []

private def referencePhase (f : ℕ) : ℤ := 2 * (f : ℤ) + 64 * ((f / 32 : ℕ) : ℤ)

private def referenceRadius (f : ℕ) : ℝ :=
  32 * Real.sin (Real.pi * ((f % 32 : ℕ) : ℝ) / 32) / (Real.pi * f)

private def angleUnit (a : ℤ) : ℂ := ⟨Real.cos (compactPhase a), Real.sin (compactPhase a)⟩

private theorem norm_angleUnit (a : ℤ) : ‖angleUnit a‖ = 1 := by
  have h : ‖angleUnit a‖ ^ 2 = 1 := by
    rw [Complex.sq_norm, Complex.normSq_apply]
    simpa only [angleUnit, add_comm, pow_two] using
      Real.sin_sq_add_cos_sq (compactPhase a)
  nlinarith only [h, norm_nonneg (angleUnit a)]

private theorem projection_angleUnit (a b : ℤ) (m : ℝ) :
    projection a ((m : ℂ) * angleUnit b) = m * Real.cos (compactPhase (b - a)) := by
  rw [show compactPhase (b - a) = compactPhase b - compactPhase a by
    unfold compactPhase; push_cast; ring, Real.cos_sub]
  simp only [projection, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    angleUnit, zero_mul, sub_zero, add_zero]
  ring

private theorem projection_period (a : ℤ) (z : ℂ) (k : ℤ) :
    projection (a + 128 * k) z = projection a z := by
  have h : compactPhase (a + 128 * k) = compactPhase a + (k : ℝ) * (2 * Real.pi) := by
    unfold compactPhase
    push_cast
    ring
  rw [projection, h, Real.cos_add_int_mul_two_pi, Real.sin_add_int_mul_two_pi, ← projection]

private theorem projection_mod (a : ℤ) (z : ℂ) :
    projection (a % 128) z = projection a z := by
  conv_rhs => rw [← Int.emod_add_mul_ediv a 128]
  exact (projection_period _ z _).symm

private theorem projection_ext {z r : ℂ} (h : ∀ a : ℤ, projection a z = projection a r) : z = r := by
  apply Complex.ext
  · simpa [projection, compactPhase] using h 0
  · have he : compactPhase 32 = Real.pi / 2 := by norm_num [compactPhase]; ring
    simpa only [projection, he, Real.cos_pi_div_two, Real.sin_pi_div_two, mul_zero, mul_one, zero_add]
      using h 32

private theorem referenceRadius_nonneg (f : ℕ) : 0 ≤ referenceRadius f := by
  have hf : ((f % 32 : ℕ) : ℝ) ≤ 32 := by exact_mod_cast (Nat.mod_lt f (by decide : 0 < 32)).le
  apply div_nonneg _ (by positivity)
  exact mul_nonneg (by norm_num) (Real.sin_nonneg_of_nonneg_of_le_pi (by positivity)
    (by nlinarith only [mul_le_mul_of_nonneg_left hf Real.pi_pos.le]))

private theorem intervalColumn_eq {f : ℕ} (hf : 0 < f) :
    intervalColumn f = (referenceRadius f : ℂ) * angleUnit (referencePhase f) := by
  apply projection_ext
  intro a
  rw [← interval_projection, interval_cosine_reference _ _ (by unfold compactFrequency; positivity),
    projection_angleUnit]
  let t := Real.pi * (f : ℝ) / 32
  let u := Real.pi * ((f % 32 : ℕ) : ℝ) / 32
  let k := f / 32
  have ht : t = u + (k : ℝ) * Real.pi := by
    have he : (f : ℝ) = (f % 32 : ℕ) + 32 * (k : ℝ) := by exact_mod_cast (Nat.mod_add_div f 32).symm
    dsimp [t, u]
    rw [he]
    ring
  have ha : compactFrequency f = 2 * t := by unfold compactFrequency t; ring
  have hp : compactPhase (referencePhase f - a) = (t - compactPhase a) + (k : ℝ) * Real.pi := by
    unfold referencePhase compactPhase t k
    simp only [Int.cast_sub, Int.cast_add, Int.cast_mul, Int.cast_ofNat, Int.cast_natCast]
    ring
  have hs : Real.sin (2 * t - compactPhase a) - Real.sin (-compactPhase a) =
      2 * Real.sin t * Real.cos (t - compactPhase a) := by
    suffices ∀ b : ℝ, Real.sin (b + t) - Real.sin (b - t) = 2 * Real.sin t * Real.cos b by
      convert this (t - compactPhase a) using 2 <;> ring
    intro b
    rw [Real.sin_add, Real.sin_sub]
    ring
  have hsin : Real.sin t = (-1) ^ k * Real.sin u := by conv_lhs => rw [ht, Real.sin_add_nat_mul_pi]
  rw [ha, hs, hp, Real.cos_add_nat_mul_pi, hsin]
  rw [show referenceRadius f = Real.sin u / t by unfold referenceRadius u t; ring]
  ring

private def DualTerm.termPhase (t : DualTerm) : ℤ :=
  if t.kind = 2 then referencePhase t.frequency - t.parameter
  else if t.kind = 7 then referencePhase t.frequency else t.parameter

private def DualTerm.termKey (t : DualTerm) : ℕ × ℕ := (t.frequency, (termPhase t % 128).toNat)

private theorem termKey_cast (t : DualTerm) : (t.termKey.2 : ℤ) = t.termPhase % 128 := by
  exact Int.toNat_of_nonneg (Int.emod_nonneg _ (by decide))

private def sectorWidth (i : Fin 24) (t : DualTerm) : ℤ :=
  (((compactSectors2320 i)[t.frequency / 32 - 1]?).getD (0, 0)).2

private def termRadius (t : DualTerm) : ℝ := (t.parameter : ℝ) / 64

private def DualTerm.differenceWeight (t : DualTerm) : ℤ :=
  if t.kind = 5 then 0 else if t.kind = 2 ∨ t.kind = 8 then t.weight else -(t.weight : ℤ)

private def residualWeight (i : Fin 24) (t : DualTerm) : ℝ :=
  let w : ℝ := t.weight
  if t.kind = 0 then 0
  else if t.kind = 1 then w / Real.cos (Real.pi * (sectorWidth i t : ℝ) / 32)
  else if t.kind = 5 then w
  else if t.kind = 7 then w * referenceRadius t.frequency / termRadius t
  else -w

private def rowCoefficient (i : Fin 24) (w : CompactMeshWave) : ℝ :=
  ((dualTerms i).map fun t =>
    if t.termKey = (w.frequency, w.phase) then 32768 * residualWeight i t else 0).sum

private def intervalCost (t : DualTerm) : ℝ :=
  let w : ℝ := t.weight
  let m := referenceRadius t.frequency
  let d : ℝ := 150001 / 1000000
  let u := termRadius t
  if t.kind = 0 then w * d
  else if t.kind = 2 then -w * (m * Real.cos (compactPhase t.parameter))
  else if t.kind = 7 then w * ((m ^ 2 + d ^ 2 + u ^ 2) / (2 * u))
  else 0

private def midpointCorrection (N : ℕ) (t : DualTerm) : ℝ :=
  let δ := midpointColumn N t.frequency - intervalColumn t.frequency
  if t.kind = 2 ∨ t.kind = 8 then -(t.weight : ℝ) * projection t.termPhase δ
  else if t.kind = 7 then (t.weight : ℝ) * ‖δ‖
  else 0

private def validSecant (i : Fin 24) (t : DualTerm) (k : Fin 4) : Prop :=
  match (compactSectors2320 i)[k.val]? with
  | some ch => t.frequency = 32 * (k.val + 1) ∧ t.parameter = 2 * ch.1 ∧ 0 ≤ ch.2 ∧ ch.2 < 16
  | none => False

private def validBoundary (i : Fin 24) (t : DualTerm) (k : Fin 4) : Prop :=
  match (compactSectors2320 i)[k.val]? with
  | some ch => t.frequency = 32 * (k.val + 1) ∧ |t.parameter - 2 * ch.1| = 2 * (16 - ch.2)
  | none => False

private instance (i : Fin 24) (t : DualTerm) (k : Fin 4) : Decidable (validSecant i t k) := by
  unfold validSecant
  split <;> infer_instance

private instance (i : Fin 24) (t : DualTerm) (k : Fin 4) : Decidable (validBoundary i t k) := by
  unfold validBoundary
  split <;> infer_instance

private def validDualTerm (i : Fin 24) (t : DualTerm) : Prop :=
  0 < t.frequency ∧ t.frequency ≤ 272 ∧
  (if t.kind = 0 then ∃ k : Fin 6, t.frequency = 32 * (k.val + 1)
   else if t.kind = 1 then ∃ k : Fin 4, validSecant i t k
   else if t.kind = 5 then ∃ k : Fin 4, validBoundary i t k
   else if t.kind = 7 then 0 < t.parameter ∧ t.frequency % 32 ≠ 0
   else if t.kind = 2 then |t.parameter| ≤ 32 ∧ t.frequency % 32 ≠ 0
   else t.kind = 8 ∧ t.frequency % 32 = 0)

private instance (i : Fin 24) (t : DualTerm) : Decidable (validDualTerm i t) := by
  unfold validDualTerm
  infer_instance

set_option maxHeartbeats 0 in
private theorem dualTerms_valid (i : Fin 24) (t : DualTerm) (ht : t ∈ dualTerms i) :
    validDualTerm i t := by
  have h : (dualTerms i).all (fun u => decide (validDualTerm i u)) = true := by
    fin_cases i <;> decide +kernel
  exact of_decide_eq_true (List.all_eq_true.mp h t ht)

private theorem intervalProjection_radius {f : ℕ} (hf : 0 < f) (a : ℤ) :
    projection a (intervalColumn f) =
      referenceRadius f * Real.cos (compactPhase (referencePhase f - a)) := by
  rw [intervalColumn_eq hf, projection_angleUnit]

private theorem intervalColumn_harmonic {f : ℕ} (hf : 0 < f) (hm : f % 32 = 0) :
    intervalColumn f = 0 := by
  rw [intervalColumn_eq hf]
  simp [referenceRadius, hm]

private theorem midpointColumn_harmonic {N f : ℕ} (hf : 0 < f) (hm : f % 32 = 0)
    (hlt : f < 32 * N) : midpointColumn N f = 0 := by
  have he : f = 32 * (f / 32) := by omega
  have hk : 0 < f / 32 := by omega
  have hkN : f / 32 < N := by omega
  apply projection_ext
  intro a
  rw [← midpoint_projection]
  conv_lhs => rw [he]
  simp [projection, midpoint_integer_cos_zero hk hkN (compactPhase a)]

private theorem reference_sector {i : Fin 24} {t : DualTerm} {k : Fin 4} {ch : ℤ × ℤ}
    (hch : (compactSectors2320 i)[k.val]? = some ch)
    (hf : t.frequency = 32 * (k.val + 1)) : sectorWidth i t = ch.2 := by
  have he : t.frequency / 32 - 1 = k.val := by omega
  simp [sectorWidth, he, hch]

private theorem analytic_dual_term (i : Fin 24) (t : DualTerm)
    (ht : validDualTerm i t) (Z R : ℕ → ℂ)
    (hnorm : ‖Z t.frequency - R t.frequency‖ ≤ (150001 : ℝ) / 1000000)
    (hsector : ∀ k ch, (compactSectors2320 i)[k]? = some ch →
      inCompactArc ch.1 ch.2 (Z (32 * (k + 1))))
    (hzero : ∀ k : Fin 6, R (32 * (k.val + 1)) = 0)
    (penalty : ℝ)
    (hpen : penalty =
      if t.kind = 2 ∨ t.kind = 8 then -(t.weight : ℝ) * projection t.termPhase
        (R t.frequency - intervalColumn t.frequency)
      else if t.kind = 7 then (t.weight : ℝ) * ‖R t.frequency - intervalColumn t.frequency‖
      else 0) :
    -(t.differenceWeight : ℝ) * ‖Z t.frequency‖ ≤ intervalCost t + penalty +
      residualWeight i t * projection t.termPhase (Z t.frequency - R t.frequency) := by
  rcases ht with ⟨hf, _, ht⟩
  have hw : 0 ≤ (t.weight : ℝ) := by positivity
  have hz (k : Fin 4) (hk : t.frequency = 32 * (k.val + 1)) : R t.frequency = 0 := by
    rw [hk]
    exact hzero ⟨k.val, by have := k.isLt; omega⟩
  rw [hpen]
  by_cases h0 : t.kind = 0
  · simp only [h0, ite_true] at ht
    obtain ⟨k, hk⟩ := ht
    have he : R t.frequency = 0 := by rw [hk]; exact hzero k
    have h := mul_le_mul_of_nonneg_left hnorm hw
    simp [he] at h
    simpa [h0, DualTerm.differenceWeight, intervalCost, residualWeight] using h
  by_cases h1 : t.kind = 1
  · simp only [h1, ite_true] at ht
    obtain ⟨k, hk⟩ := ht
    unfold validSecant at hk
    cases hch : (compactSectors2320 i)[k.val]? with
    | none => simp [hch] at hk
    | some ch =>
      rw [hch] at hk
      obtain ⟨hkf, hkp, hh₀, hh₁⟩ := hk
      have hh₀R : (0 : ℝ) ≤ (ch.2 : ℝ) := by exact_mod_cast hh₀
      have hh₁R : (ch.2 : ℝ) < 16 := by exact_mod_cast hh₁
      have hc : 0 < Real.cos (Real.pi * (ch.2 : ℝ) / 32) := by
        apply Real.cos_pos_of_mem_Ioo
        constructor
        · have hπ := Real.pi_pos
          have hz : 0 ≤ Real.pi * (ch.2 : ℝ) / 32 := by positivity
          linarith only [hπ, hz]
        · nlinarith only [mul_lt_mul_of_pos_left hh₁R Real.pi_pos]
      have harc := projection_arc (hsector k.val ch hch) (by omega : ch.2 ≤ 32)
      rw [← hkf, ← hkp] at harc
      have h := (le_div_iff₀ hc).mpr harc
      have h' := mul_le_mul_of_nonneg_left h hw
      simpa [h1, DualTerm.differenceWeight, intervalCost, residualWeight, DualTerm.termPhase,
        reference_sector hch hkf, hz k hkf, div_mul_eq_mul_div, mul_div_assoc,
        mul_comm (projection t.parameter (Z t.frequency))] using h'
  by_cases h5 : t.kind = 5
  · simp only [h5, ite_true] at ht
    obtain ⟨k, hk⟩ := ht
    unfold validBoundary at hk
    cases hch : (compactSectors2320 i)[k.val]? with
    | none => simp [hch] at hk
    | some ch =>
      rw [hch] at hk
      obtain ⟨hkf, hkp⟩ := hk
      have h := mul_nonneg hw (projection_boundary_nonneg (hsector k.val ch hch) hkp)
      rw [← hkf] at h
      simpa [h5, DualTerm.differenceWeight, intervalCost, residualWeight, DualTerm.termPhase, hz k hkf] using h
  by_cases h7 : t.kind = 7
  · simp only [h7, ite_true] at ht
    have hu : 0 < termRadius t := by unfold termRadius; exact div_pos (by exact_mod_cast ht.1) (by norm_num)
    let Q := Z t.frequency - R t.frequency
    let I := intervalColumn t.frequency
    let m := referenceRadius t.frequency
    have hm := referenceRadius_nonneg t.frequency
    have hI : I = (m : ℂ) * angleUnit (referencePhase t.frequency) := intervalColumn_eq hf
    have hInorm : ‖I‖ = m := by rw [hI, norm_mul, norm_angleUnit, mul_one, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg hm]
    have hdot : (I.re * Q.re + I.im * Q.im) = m * projection (referencePhase t.frequency) Q := by
      rw [hI]
      simp only [angleUnit, projection, Complex.mul_re, Complex.mul_im, Complex.ofReal_re,
        Complex.ofReal_im, zero_mul, sub_zero, add_zero]
      ring
    have htangent := upper_norm_tangent (z := I) (r := Q) hu hnorm
    rw [hInorm, hdot] at htangent
    have htri : ‖Z t.frequency‖ ≤ ‖I + Q‖ + ‖R t.frequency - I‖ := by
      calc
        _ = ‖(I + Q) + (R t.frequency - I)‖ := by congr 1; dsimp [Q]; ring
        _ ≤ _ := norm_add_le _ _
    have h := mul_le_mul_of_nonneg_left (show ‖Z t.frequency‖ ≤
      (m ^ 2 + (150001 / 1000000) ^ 2 + termRadius t ^ 2) / (2 * termRadius t) +
      m * projection (referencePhase t.frequency) Q / termRadius t + ‖R t.frequency - I‖ by
      linarith only [htri, htangent]) hw
    dsimp [m, I, Q] at h
    simp [h7, DualTerm.differenceWeight, intervalCost, residualWeight, DualTerm.termPhase]
    convert h using 1; ring
  by_cases h2 : t.kind = 2
  · have hp := mul_le_mul_of_nonneg_left (projection_le t.termPhase (Z t.frequency)) hw
    have he : referencePhase t.frequency - t.termPhase = t.parameter := by simp [DualTerm.termPhase, h2]
    have hpR := intervalProjection_radius hf t.termPhase
    rw [he] at hpR
    simp [h2, DualTerm.differenceWeight, intervalCost, residualWeight, projection_sub, ← hpR]
    linarith only [hp]
  · simp only [h0, h1, h5, h7, h2, ite_false] at ht
    have hi := intervalColumn_harmonic hf ht.2
    have hp := mul_le_mul_of_nonneg_left (projection_le t.termPhase (Z t.frequency)) hw
    simp [ht.1, hi, DualTerm.differenceWeight, intervalCost, residualWeight, projection_sub]
    linarith only [hp]

private def cosLower (a : ℤ) (b : ℕ) : ℚ := certCos a b - trigTolerance
private def cosUpper (a : ℤ) (b : ℕ) : ℚ := certCos a b + trigTolerance

private theorem cos_bounds (a : ℤ) {b : ℕ} (hb : 0 < b) :
    (cosLower a b : ℝ) ≤ Real.cos (Real.pi * (a : ℝ) / b) ∧
      Real.cos (Real.pi * (a : ℝ) / b) ≤ (cosUpper a b : ℝ) := by
  obtain ⟨hl, hu⟩ := abs_le.mp (certCos_error a hb)
  constructor <;> push_cast [cosLower, cosUpper] <;> linarith only [hl, hu]

private def radiusLower (f : ℕ) : ℚ :=
  32 * max 0 (certSin ((f % 32 : ℕ) : ℤ) 32 - trigTolerance) /
    ((certificatePi + trigTolerance) * (f : ℚ))

private def radiusUpper (f : ℕ) : ℚ :=
  32 * (certSin ((f % 32 : ℕ) : ℤ) 32 + trigTolerance) /
    ((certificatePi - trigTolerance) * (f : ℚ))

private theorem radius_bounds {f : ℕ} (hf : 0 < f) :
    (0 : ℝ) ≤ radiusLower f ∧ (radiusLower f : ℝ) ≤ referenceRadius f ∧
      referenceRadius f ≤ (radiusUpper f : ℝ) := by
  have hfR : (0 : ℝ) < f := by exact_mod_cast hf
  have hπ := abs_le.mp certificatePi_error
  have hπl : 0 < (certificatePi : ℝ) - (trigTolerance : ℝ) := by norm_num [certificatePi, trigTolerance]
  have hπu : 0 < (certificatePi : ℝ) + (trigTolerance : ℝ) := by norm_num [certificatePi, trigTolerance]
  have htol : (1 : ℝ) / 10 ^ 19 ≤ trigTolerance := by norm_num [trigTolerance]
  have hsin := abs_le.mp (certSin_error ((f % 32 : ℕ) : ℤ) (by decide : 0 < 32))
  simp only [Int.cast_natCast, Nat.cast_ofNat] at hsin
  have harg : 0 ≤ Real.sin (Real.pi * ((f % 32 : ℕ) : ℝ) / 32) := by
    have h : ((f % 32 : ℕ) : ℝ) ≤ 32 := by exact_mod_cast (Nat.mod_lt f (by decide : 0 < 32)).le
    exact Real.sin_nonneg_of_nonneg_of_le_pi (by positivity)
      (by nlinarith only [mul_le_mul_of_nonneg_left h Real.pi_pos.le])
  have hnum₀ : (0 : ℝ) ≤ 32 * max 0 ((certSin ((f % 32 : ℕ) : ℤ) 32 : ℝ) - trigTolerance) :=
    mul_nonneg (by norm_num) (le_max_left _ _)
  have hnuml : 32 * max 0 ((certSin ((f % 32 : ℕ) : ℤ) 32 : ℝ) - trigTolerance) ≤
      32 * Real.sin (Real.pi * ((f % 32 : ℕ) : ℝ) / 32) :=
    mul_le_mul_of_nonneg_left (max_le harg (by linarith only [hsin.1])) (by norm_num)
  have hnumu : 32 * Real.sin (Real.pi * ((f % 32 : ℕ) : ℝ) / 32) ≤
      32 * ((certSin ((f % 32 : ℕ) : ℤ) 32 : ℝ) + trigTolerance) :=
    mul_le_mul_of_nonneg_left (by linarith only [hsin.2]) (by norm_num)
  have hdenl : ((certificatePi : ℝ) - trigTolerance) * f ≤ Real.pi * f :=
    mul_le_mul_of_nonneg_right (by linarith only [hπ.1, htol]) hfR.le
  have hdenu : Real.pi * f ≤ ((certificatePi : ℝ) + trigTolerance) * f :=
    mul_le_mul_of_nonneg_right (by linarith only [hπ.2, htol]) hfR.le
  unfold radiusLower radiusUpper referenceRadius
  simp only [Rat.cast_div, Rat.cast_mul, Rat.cast_add, Rat.cast_sub, Rat.cast_max,
    Rat.cast_zero, Rat.cast_ofNat, Rat.cast_natCast]
  refine ⟨div_nonneg hnum₀ (by positivity), ?_, ?_⟩
  · exact (div_le_div_of_nonneg_left hnum₀ (by positivity) hdenu).trans
      (div_le_div_of_nonneg_right hnuml (by positivity))
  · exact (div_le_div_of_nonneg_right hnumu (by positivity)).trans
      (div_le_div_of_nonneg_left ((mul_nonneg (by norm_num) harg).trans hnumu) (by positivity) hdenl)

private def coefficientBound (upper : Bool) (i : Fin 24) (t : DualTerm) : ℚ :=
  let w : ℚ := t.weight
  if t.kind = 0 then 0
  else if t.kind = 1 then w / (if upper then cosLower (sectorWidth i t) 32 else cosUpper (sectorWidth i t) 32)
  else if t.kind = 5 then w
  else if t.kind = 7 then
    w * (if upper then radiusUpper t.frequency else radiusLower t.frequency) / ((t.parameter : ℚ) / 64)
  else -w

private def groupedCoefficientBound (upper : Bool) (i : Fin 24) (w : CompactMeshWave) : ℚ :=
  ((dualTerms i).map fun t =>
    if t.termKey = (w.frequency, w.phase) then 32768 * coefficientBound upper i t else 0).sum

private theorem bounded_list_sum {α : Type*} {l : List α} {f g : α → ℝ}
    (h : ∀ a ∈ l, f a ≤ g a) : (l.map f).sum ≤ (l.map g).sum := by
  induction l with
  | nil => simp
  | cons a l ih =>
    simp only [List.map_cons, List.sum_cons]
    exact add_le_add (h a (by simp)) (ih fun b hb => h b (List.mem_cons_of_mem _ hb))

private theorem coeff_bounds (i : Fin 24) (t : DualTerm) (hf : 0 < t.frequency)
    (hcos : t.kind = 1 → 0 < cosLower (sectorWidth i t) 32)
    (hu : t.kind = 7 → 0 < t.parameter) :
    (coefficientBound false i t : ℝ) ≤ residualWeight i t ∧
      residualWeight i t ≤ (coefficientBound true i t : ℝ) := by
  have hw : (0 : ℝ) ≤ t.weight := by positivity
  unfold coefficientBound residualWeight
  split <;> rename_i h0
  · simp
  split <;> rename_i h1
  · have hc : (0 : ℝ) < cosLower (sectorWidth i t) 32 := by exact_mod_cast hcos h1
    obtain ⟨hl, hh⟩ := cos_bounds (sectorWidth i t) (by decide : 0 < 32)
    push_cast
    exact ⟨div_le_div_of_nonneg_left hw (hc.trans_le hl) hh,
      div_le_div_of_nonneg_left hw hc hl⟩
  split <;> rename_i h5
  · simp
  split <;> rename_i h7
  · have hp : (0 : ℝ) ≤ (t.parameter : ℝ) / 64 := by
      exact div_nonneg (by exact_mod_cast (hu h7).le) (by norm_num)
    obtain ⟨_, hl, hh⟩ := radius_bounds hf
    push_cast
    exact ⟨div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hl hw) hp,
      div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hh hw) hp⟩
  · simp

private def costUpper (t : DualTerm) : ℚ :=
  let w : ℚ := t.weight
  let d : ℚ := 150001 / 1000000
  let u : ℚ := (t.parameter : ℚ) / 64
  if t.kind = 0 then w * d
  else if t.kind = 2 then -w * (radiusLower t.frequency * max 0 (cosLower t.parameter 64))
  else if t.kind = 7 then w * ((radiusUpper t.frequency ^ 2 + d ^ 2 + u ^ 2) / (2 * u))
  else 0

private theorem phase_cos_nonneg {a : ℤ} (ha : |a| ≤ 32) : 0 ≤ Real.cos (compactPhase a) := by
  have hr : |(a : ℝ)| ≤ 32 := by exact_mod_cast ha
  have hl := mul_le_mul_of_nonneg_left (abs_le.mp hr).1 Real.pi_pos.le
  have hh := mul_le_mul_of_nonneg_left (abs_le.mp hr).2 Real.pi_pos.le
  apply Real.cos_nonneg_of_mem_Icc
  unfold compactPhase
  exact ⟨by linarith only [hl], by linarith only [hh]⟩

private theorem intervalCost_le (i : Fin 24) (t : DualTerm) (ht : validDualTerm i t) :
    intervalCost t ≤ (costUpper t : ℝ) := by
  obtain ⟨hf, _, h⟩ := ht
  have hw : 0 ≤ (t.weight : ℝ) := by positivity
  by_cases h0 : t.kind = 0
  · norm_num [intervalCost, costUpper, h0]
  by_cases h2 : t.kind = 2
  · obtain ⟨hl₀, hl, _⟩ := radius_bounds hf
    have ha : |t.parameter| ≤ 32 :=
      (show |t.parameter| ≤ 32 ∧ t.frequency % 32 ≠ 0 by simpa [h2] using h).1
    have hc := phase_cos_nonneg ha
    have hcl := max_le hc (cos_bounds t.parameter (by decide : 0 < 64)).1
    simpa [intervalCost, costUpper, h0, h2, compactPhase] using
      mul_le_mul_of_nonpos_left
        (mul_le_mul hl hcl (by positivity : 0 ≤ max 0 (cosLower t.parameter 64 : ℝ))
          (referenceRadius_nonneg t.frequency)) (neg_nonpos.mpr hw)
  by_cases h7 : t.kind = 7
  · have hp : 0 < t.parameter :=
      (show 0 < t.parameter ∧ t.frequency % 32 ≠ 0 by simpa [h7] using h).1
    have hu : 0 ≤ (t.parameter : ℝ) / 64 := by exact div_nonneg (by exact_mod_cast hp.le) (by norm_num)
    obtain ⟨_, _, hh⟩ := radius_bounds hf
    have hs := pow_le_pow_left₀ (referenceRadius_nonneg t.frequency) hh 2
    simp [intervalCost, costUpper, h7, termRadius]
    exact mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right
      (add_le_add_left (add_le_add_left hs _) _) (mul_nonneg (by norm_num) hu)) hw
  · simp [intervalCost, costUpper, h0, h2, h7]

private def reserveBound (i : Fin 24) (w : CompactMeshWave) : ℚ :=
  max ((w.weight : ℚ) - groupedCoefficientBound false i w)
    (groupedCoefficientBound true i w - (w.weight : ℚ))

set_option maxHeartbeats 0 in
set_option maxRecDepth 8192 in
private theorem rational_row_checks (i : Fin 24) :
    let r := compactMeshRow i
    (dualTerms i).all (fun t => decide (t.kind = 1 → 0 < cosLower (sectorWidth i t) 32)) = true ∧
    32768 * ((dualTerms i).map costUpper).sum ≤ (r.constant : ℚ) ∧
    (r.residual.map (reserveBound i)).sum ≤ (r.coefficientError : ℚ) := by
  fin_cases i <;> decide +kernel

private theorem row_reserve (i : Fin 24) :
    ((compactMeshRow i).residual.map fun w => |rowCoefficient i w - w.weight|).sum ≤
      (compactMeshRow i).coefficientError := by
  have hcheck := rational_row_checks i
  refine (bounded_list_sum (g := fun w => (reserveBound i w : ℝ)) ?_).trans ?_
  · intro w _
    have h (b : Bool) : if b = true then rowCoefficient i w ≤ (groupedCoefficientBound b i w : ℝ)
        else (groupedCoefficientBound b i w : ℝ) ≤ rowCoefficient i w := by
      cases b <;> simp only [Bool.false_eq_true, ite_false, ite_true]
      all_goals
        unfold rowCoefficient groupedCoefficientBound
        rw [listRatSum_cast]
        apply bounded_list_sum
        intro t ht
        have hv := dualTerms_valid i t ht
        have hc := of_decide_eq_true (List.all_eq_true.mp hcheck.1 t ht)
        have hu (h7 : t.kind = 7) : 0 < t.parameter := by
          have h := hv.2.2
          exact (show 0 < t.parameter ∧ t.frequency % 32 ≠ 0 by simpa [h7] using h).1
        have hbounds := coeff_bounds i t hv.1 hc hu
        by_cases hk : t.termKey = (w.frequency, w.phase)
        · simp only [hk, ite_true, Rat.cast_mul, Rat.cast_ofNat]
          first
          | exact mul_le_mul_of_nonneg_left hbounds.1 (by norm_num)
          | exact mul_le_mul_of_nonneg_left hbounds.2 (by norm_num)
        · simp [hk]
    have hl : (groupedCoefficientBound false i w : ℝ) ≤ rowCoefficient i w := h false
    have hu : rowCoefficient i w ≤ (groupedCoefficientBound true i w : ℝ) := h true
    rw [abs_le, reserveBound, Rat.cast_max, Rat.cast_sub, Rat.cast_sub, Rat.cast_intCast]
    constructor
    · have hleft := le_max_left ((w.weight : ℝ) - groupedCoefficientBound false i w)
        ((groupedCoefficientBound true i w : ℝ) - w.weight)
      linarith only [hl, hleft]
    · have hright := le_max_right ((w.weight : ℝ) - groupedCoefficientBound false i w)
        ((groupedCoefficientBound true i w : ℝ) - w.weight)
      linarith only [hu, hright]
  · rw [← listRatSum_cast]
    exact_mod_cast hcheck.2.2

private theorem row_interval_cost (i : Fin 24) :
    ((dualTerms i).map intervalCost).sum ≤ ((compactMeshRow i).constant : ℝ) / 32768 := by
  have h := bounded_list_sum (fun t ht => intervalCost_le i t (dualTerms_valid i t ht))
  rw [← listRatSum_cast] at h
  have hc : (32768 : ℝ) * (((dualTerms i).map costUpper).sum : ℝ) ≤ (compactMeshRow i).constant :=
    by exact_mod_cast (rational_row_checks i).2.1
  linarith only [h, hc]

private theorem list_sum_mul_right {α : Type*} (l : List α) (f : α → ℝ) (x : ℝ) :
    (l.map f).sum * x = (l.map fun a => f a * x).sum := by
  induction l with
  | nil => simp
  | cons a as ih => simp [add_mul, ih]

private theorem list_sum_mul_left {α : Type*} (l : List α) (f : α → ℝ) (x : ℝ) :
    x * (l.map f).sum = (l.map fun a => x * f a).sum := by
  simpa only [mul_comm x] using list_sum_mul_right l f x

private theorem list_sum_map_add {α : Type*} (l : List α) (f g : α → ℝ) :
    (l.map fun a => f a + g a).sum = (l.map f).sum + (l.map g).sum := by
  induction l with
  | nil => simp
  | cons a as ih => simp only [List.map_cons, List.sum_cons, ih]; ring

private theorem list_grouped_sum {α κ : Type*} [DecidableEq κ] (terms : List α) (keys : List κ)
    (key : α → κ) (w : α → ℝ) (g : κ → ℝ)
    (h : ∀ t ∈ terms, keys.count (key t) = 1 ∨ w t = 0) :
    (keys.map (fun k => (terms.map (fun t => if key t = k then w t else 0)).sum * g k)).sum =
      (terms.map (fun t => w t * g (key t))).sum := by
  have hsingle (k : κ) (x : ℝ) :
      (keys.map (fun j => (if k = j then x else 0) * g j)).sum = keys.count k * (x * g k) := by
    clear h
    induction keys with
    | nil => simp
    | cons a as ih =>
      simp only [List.map_cons, List.sum_cons]
      rw [ih]
      by_cases ha : k = a
      · subst a
        simp [add_mul, add_comm]
      · simp [ha, Ne.symm ha]
  induction terms with
  | nil => simp
  | cons t ts ih =>
    simp only [List.map_cons, List.sum_cons, add_mul, list_sum_map_add]
    rw [hsingle, ih (fun u hu => h u (List.mem_cons_of_mem _ hu))]
    rcases h t (by simp) with hc | hw
    · simp [hc]
    · simp [hw]

private def waveKey (w : CompactMeshWave) : ℕ × ℕ := (w.frequency, w.phase)

set_option maxHeartbeats 0 in
set_option maxRecDepth 8192 in
private theorem row_grouping_checks (i : Fin 24) :
    let r := compactMeshRow i
    r.difference.all (fun w => decide (w.phase = 0 ∧
      w.weight = 32768 * ((dualTerms i).map fun t =>
        if t.frequency = w.frequency then t.differenceWeight else 0).sum)) = true ∧
    (dualTerms i).all (fun t => decide
      ((r.difference.map CompactMeshWave.frequency).count t.frequency = 1 ∨ t.differenceWeight = 0)) = true ∧
    (dualTerms i).all (fun t => decide
      ((r.residual.map waveKey).count t.termKey = 1 ∨ t.kind = 0)) = true := by
  fin_cases i <;> decide +kernel

private theorem row_residual_group (i : Fin 24) (V : ℕ → ℂ) :
    (((compactMeshRow i).residual.map fun w => rowCoefficient i w * projection w.phase (V w.frequency)).sum) =
      32768 * ((dualTerms i).map fun t => residualWeight i t * projection t.termPhase (V t.frequency)).sum := by
  let g (k : ℕ × ℕ) := projection (k.2 : ℤ) (V k.1)
  have h := list_grouped_sum (dualTerms i) ((compactMeshRow i).residual.map waveKey)
    DualTerm.termKey (fun t => 32768 * residualWeight i t) g (by
      intro t ht
      rcases of_decide_eq_true (List.all_eq_true.mp (row_grouping_checks i).2.2 t ht) with hc | h0
      · exact Or.inl hc
      · exact Or.inr (by simp [residualWeight, h0]))
  simp only [List.map_map, Function.comp_def, waveKey, g] at h
  calc
    _ = ((dualTerms i).map fun t => 32768 * residualWeight i t * g t.termKey).sum := h
    _ = _ := by
      rw [list_sum_mul_left]
      apply congrArg List.sum
      apply List.map_congr_left
      intro t _
      have hp := projection_mod t.termPhase (V t.frequency)
      rw [← termKey_cast t] at hp
      change 32768 * residualWeight i t * projection (t.termKey.2 : ℤ) (V t.frequency) = _
      rw [hp]
      ring

private theorem difference_carrier {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (l : List CompactMeshWave) (hp : ∀ t ∈ l, t.phase = 0) :
    atomicPairTest s w (fun a b => x a - x b) (fun t => compactRealWaveSum l |t| / 32768) =
      (l.map fun t => (t.weight : ℝ) * ‖fourierColumn s w x t.frequency‖).sum / 32768 := by
  have h : atomicPairTest s w (fun a b => x a - x b) (fun t => compactRealWaveSum l |t|) =
      (l.map fun t => (t.weight : ℝ) * ‖fourierColumn s w x t.frequency‖).sum := by
    induction l with
    | nil => simp [compactRealWaveSum, atomicPairTest]
    | cons t l ih =>
      have ha := hp t (by simp)
      have he (u : ℝ) : compactRealWaveSum (t :: l) |u| =
          (t.weight : ℝ) * Real.cos (compactFrequency t.frequency * |u|) +
            compactRealWaveSum l |u| := by
        change compactRealWave t |u| + compactRealWaveSum l |u| = _
        rw [compactRealWave, ha]
        push_cast
        rw [show Real.pi * (t.frequency : ℝ) * |u| / 16 - Real.pi * 0 / 64 =
          compactFrequency t.frequency * |u| by unfold compactFrequency; ring]
      simp_rw [he]
      rw [atomicPairTest_add, atomicPairTest_smul, differenceColumn,
        ih (fun t ht => hp t (List.mem_cons_of_mem _ ht))]
      rfl
  rw [← h]
  simp [div_eq_mul_inv, atomicPairTest, sum_mul, mul_assoc]

private theorem row_difference_group (i : Fin 24) (Z : ℕ → ℂ) :
    ((compactMeshRow i).difference.map fun t => (t.weight : ℝ) * ‖Z t.frequency‖).sum =
      32768 * ((dualTerms i).map fun t => (t.differenceWeight : ℝ) * ‖Z t.frequency‖).sum := by
  let g (f : ℕ) := ‖Z f‖
  let r := compactMeshRow i
  have h := list_grouped_sum (dualTerms i) (r.difference.map CompactMeshWave.frequency)
    DualTerm.frequency (fun t => 32768 * (t.differenceWeight : ℝ)) g (by
      intro t ht
      rcases of_decide_eq_true (List.all_eq_true.mp (row_grouping_checks i).2.1 t ht) with hc | hz
      · exact Or.inl hc
      · exact Or.inr (by simp [hz]))
  rw [list_sum_mul_left]
  simp only [List.map_map, Function.comp_def, g] at h
  convert h using 1
  · apply congrArg List.sum
    apply List.map_congr_left
    intro w hw
    have he := (of_decide_eq_true (List.all_eq_true.mp (row_grouping_checks i).1 w hw)).2
    congr 1
    rw [he, Int.cast_mul]
    have hcast : ∀ (l : List DualTerm),
        (((l.map fun t => if t.frequency = w.frequency then t.differenceWeight else 0).sum : ℤ) : ℝ) =
        (l.map fun t => if t.frequency = w.frequency then (t.differenceWeight : ℝ) else 0).sum := by
      intro l
      induction l with
      | nil => simp
      | cons t l ih => simp only [List.map_cons, List.sum_cons, Int.cast_add, ih]; split <;> simp
    rw [hcast, Int.cast_ofNat, list_sum_mul_left]
    apply congrArg List.sum
    apply List.map_congr_left
    intro t _
    split <;> simp
  · apply congrArg List.sum
    congr 1
    funext t
    ring

private theorem midpointColumn_sinc {N f : ℕ} (hf : 0 < f) (hfn : f < 32 * N) :
    let u := Real.pi * (f : ℝ) / (32 * (N : ℝ))
    intervalColumn f = ((Real.sin u / u : ℝ) : ℂ) * midpointColumn N f := by
  let u := Real.pi * (f : ℝ) / (32 * (N : ℝ))
  have hN : 0 < N := by omega
  have hu : 0 < u := by unfold u; positivity
  apply projection_ext
  intro a
  rw [← interval_projection, interval_cosine_reference _ _ (by unfold compactFrequency; positivity)]
  have hs := midpoint_cos_sum N hN (compactFrequency f) (compactPhase a)
  rw [midpoint_projection] at hs
  have he : compactFrequency f / (2 * (N : ℝ)) = u := by unfold compactFrequency u; ring
  rw [he] at hs
  rw [← hs]
  change 2 * (N : ℝ) * Real.sin u * projection a (midpointColumn N f) / compactFrequency f =
    projection a ((Real.sin u / u : ℝ) * (midpointColumn N f))
  have ha : compactFrequency f = 2 * (N : ℝ) * u := by unfold compactFrequency u; field_simp; ring
  rw [ha]
  simp only [projection, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    zero_mul, sub_zero, add_zero]
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  field_simp [hNr.ne', hu.ne']

private def sincLower (f : ℕ) : ℚ :=
  (3 / 5) * min 1 (((288 : ℚ) - (f : ℚ)) / f)

private theorem reciprocal_sinc_bounds {N f : ℕ} (hN : 9 ≤ N) (hf : 0 < f) (hf' : f ≤ 272) :
    let u := Real.pi * (f : ℝ) / (32 * (N : ℝ))
    0 < Real.sin u ∧ (0 : ℝ) < sincLower f ∧
    u ^ 2 / 8 ≤ u / Real.sin u - 1 ∧
    u / Real.sin u - 1 ≤ (u ^ 2 / 6) / (sincLower f : ℝ) := by
  let u := Real.pi * (f : ℝ) / (32 * (N : ℝ))
  have hn : (9 : ℝ) ≤ N := by exact_mod_cast hN
  have hfR : (0 : ℝ) < f := by exact_mod_cast hf
  have hfR' : (f : ℝ) ≤ 272 := by exact_mod_cast hf'
  have hu : 0 < u := by unfold u; positivity
  have hupi : u < Real.pi := by
    dsimp [u]
    apply (div_lt_iff₀ (by positivity)).2
    have h : (f : ℝ) < 32 * N := by linarith only [hn, hfR']
    nlinarith only [mul_lt_mul_of_pos_left h Real.pi_pos]
  have hs : 0 < Real.sin u := Real.sin_pos_of_pos_of_lt_pi hu hupi
  have hL : (0 : ℝ) < sincLower f := by
    unfold sincLower
    push_cast
    exact mul_pos (by norm_num) (lt_min (by norm_num) (div_pos (by linarith only [hfR']) hfR))
  refine ⟨hs, hL, ?_, ?_⟩
  · let t := u / 2
    have ht : 0 ≤ t := by dsimp [t]; positivity
    have ht2 : t ^ 2 ≤ 3 := by
      have h : t ≤ 8 / 5 := by dsimp [t]; linarith [Real.pi_lt_d2]
      nlinarith only [mul_nonneg (sub_nonneg.mpr h) (add_nonneg (by norm_num : (0 : ℝ) ≤ 8 / 5) ht)]
    have hnonneg : 0 ≤ t / 2 - (t / 2) ^ 3 / 6 := by
      nlinarith only [mul_nonneg ht (show 0 ≤ 24 - t ^ 2 by linarith only [ht2])]
    have hsin := Real.sin_ge_sub_cube (show 0 ≤ t / 2 by positivity)
    have hsq := pow_le_pow_left₀ hnonneg hsin 2
    have htcos : Real.cos t ≤ 1 - t ^ 2 / 2 + t ^ 4 / 24 := by
      rw [show Real.cos t = 1 - 2 * Real.sin (t / 2) ^ 2 by
        rw [← Real.cos_two_mul_eq_one_sub]; congr 1; ring]
      nlinarith only [hsq, sq_nonneg (t ^ 3)]
    have hp : Real.cos t * (1 + t ^ 2 / 2) ≤ 1 := by
      have h := mul_le_mul_of_nonneg_right htcos (show (0 : ℝ) ≤ 1 + t ^ 2 / 2 by positivity)
      nlinarith only [h, mul_nonneg (sq_nonneg (t ^ 2)) (sub_nonneg.mpr ht2)]
    have hc : 0 ≤ Real.cos t := Real.cos_nonneg_of_mem_Icc
      ⟨by dsimp [t]; linarith [Real.pi_pos], by dsimp [t]; linarith⟩
    have hhalf : Real.sin u ≤ u * Real.cos t := by
      rw [show Real.sin u = 2 * Real.sin t * Real.cos t by rw [← Real.sin_two_mul]; congr 1; dsimp [t]; ring]
      have h := mul_le_mul_of_nonneg_right (Real.sin_le ht) hc
      dsimp [t] at h ⊢
      linarith only [h]
    have hfin : Real.sin u * (1 + u ^ 2 / 8) ≤ u := by
      have h := mul_le_mul_of_nonneg_right hhalf (show (0 : ℝ) ≤ 1 + u ^ 2 / 8 by positivity)
      have hh := mul_le_mul_of_nonneg_left hp hu.le
      dsimp [t] at hh
      nlinarith only [h, hh]
    have hh := (le_div_iff₀ hs).2 (show (1 + u ^ 2 / 8) * Real.sin u ≤ u by simpa [mul_comm] using hfin)
    linarith only [hh]
  · have hjordan (x : ℝ) (hx : 0 ≤ x) (hx' : x ≤ Real.pi / 2) :
        (3 / 5) * x ≤ Real.sin x := by
      refine (mul_le_mul_of_nonneg_right ?_ hx).trans (Real.mul_le_sin hx hx')
      apply (le_div_iff₀ Real.pi_pos).2
      linarith [Real.pi_lt_d2]
    have hmin : (sincLower f : ℝ) * u ≤ Real.sin u := by
      unfold sincLower
      push_cast
      by_cases hhalf : u ≤ Real.pi / 2
      · have h := mul_le_mul_of_nonneg_right (min_le_left (1 : ℝ) ((288 - f) / f)) hu.le
        have h' := mul_le_mul_of_nonneg_left h (by norm_num : (0 : ℝ) ≤ 3 / 5)
        rw [one_mul] at h'
        rw [mul_assoc]
        exact h'.trans (hjordan u hu.le hhalf)
      · have h := mul_le_mul_of_nonneg_right (min_le_right (1 : ℝ) ((288 - f) / f)) hu.le
        have h' := mul_le_mul_of_nonneg_left h (by norm_num : (0 : ℝ) ≤ 3 / 5)
        have he : ((288 - (f : ℝ)) / f) * u ≤ Real.pi - u := by
          dsimp [u]
          have hden : (0 : ℝ) < 32 * (N : ℝ) := by positivity
          have he : ((288 - (f : ℝ)) / f) * (Real.pi * f / (32 * (N : ℝ))) =
              Real.pi * (288 - f) / (32 * (N : ℝ)) := by field_simp
          rw [he, le_sub_iff_add_le, ← add_div, div_le_iff₀ hden]
          nlinarith only [mul_le_mul_of_nonneg_left hn Real.pi_pos.le]
        rw [mul_assoc, ← Real.sin_pi_sub u]
        exact h'.trans ((mul_le_mul_of_nonneg_left he (by norm_num)).trans
          (hjordan (Real.pi - u) (by linarith) (by linarith)))
    change u / Real.sin u - 1 ≤ (u ^ 2 / 6) / (sincLower f : ℝ)
    rw [show u / Real.sin u - 1 = (u - Real.sin u) / Real.sin u by field_simp [hs.ne'],
      div_le_div_iff₀ hs hL]
    have h := mul_le_mul_of_nonneg_right (Real.sin_ge_sub_cube hu.le) hL.le
    have h' := mul_le_mul_of_nonneg_left hmin (show 0 ≤ u ^ 2 / 6 by positivity)
    nlinarith only [h, h']

private theorem column_delta_sinc {N f : ℕ} (hN : 9 ≤ N) (hf : 0 < f) (hf' : f ≤ 272) :
    let u := Real.pi * (f : ℝ) / (32 * (N : ℝ))
    midpointColumn N f - intervalColumn f =
      (((u / Real.sin u - 1) * referenceRadius f : ℝ) : ℂ) * angleUnit (referencePhase f) := by
  let u := Real.pi * (f : ℝ) / (32 * (N : ℝ))
  have hu : 0 < u := by unfold u; positivity
  have hs : 0 < Real.sin u := (reciprocal_sinc_bounds hN hf hf').1
  have h := midpointColumn_sinc (N := N) hf (by omega : f < 32 * N)
  change intervalColumn f = ((Real.sin u / u : ℝ) : ℂ) * midpointColumn N f at h
  have hmid : midpointColumn N f = ((u / Real.sin u : ℝ) : ℂ) * intervalColumn f := by
    rw [h, ← mul_assoc, ← Complex.ofReal_mul]
    rw [show u / Real.sin u * (Real.sin u / u) = 1 by field_simp [hu.ne', hs.ne']]
    simp
  change midpointColumn N f - intervalColumn f =
    (((u / Real.sin u - 1) * referenceRadius f : ℝ) : ℂ) * angleUnit (referencePhase f)
  rw [hmid, intervalColumn_eq hf, Complex.ofReal_mul, Complex.ofReal_sub, Complex.ofReal_one]
  ring

private def largeCorrectionUpper (t : DualTerm) : ℚ :=
  let f : ℚ := t.frequency
  let w : ℚ := t.weight
  if t.kind = 2 then -w * (radiusLower t.frequency * max 0 (cosLower t.parameter 64)) * f ^ 2 / 8
  else if t.kind = 7 then w * radiusUpper t.frequency * f ^ 2 / (6 * sincLower t.frequency)
  else 0

private theorem largeCorrection_le (i : Fin 24) {N : ℕ} (hN : 9 ≤ N)
    (t : DualTerm) (ht : validDualTerm i t) :
    midpointCorrection N t ≤ (Real.pi / (32 * (N : ℝ))) ^ 2 * (largeCorrectionUpper t : ℝ) := by
  obtain ⟨hf, hf', hvalid⟩ := ht
  let u := Real.pi * (t.frequency : ℝ) / (32 * (N : ℝ))
  let K := (Real.pi / (32 * (N : ℝ))) ^ 2
  let d := u / Real.sin u - 1
  let m := referenceRadius t.frequency
  have hu : u ^ 2 = K * (t.frequency : ℝ) ^ 2 := by unfold K u; ring
  obtain ⟨_, hL, hlo, hhi⟩ := reciprocal_sinc_bounds hN hf hf'
  change u ^ 2 / 8 ≤ d at hlo
  change d ≤ u ^ 2 / 6 / (sincLower t.frequency : ℝ) at hhi
  have hd : 0 ≤ d := (by positivity : 0 ≤ u ^ 2 / 8).trans hlo
  have hδ := column_delta_sinc hN hf hf'
  change midpointColumn N t.frequency - intervalColumn t.frequency =
    ((d * m : ℝ) : ℂ) * angleUnit (referencePhase t.frequency) at hδ
  have hw : (0 : ℝ) ≤ t.weight := by positivity
  by_cases h2 : t.kind = 2
  · have ha : |t.parameter| ≤ 32 := by
      have h : |t.parameter| ≤ 32 ∧ t.frequency % 32 ≠ 0 := by simpa [h2] using hvalid
      exact h.1
    have hc := phase_cos_nonneg ha
    have hcl := max_le hc (cos_bounds t.parameter (by decide : 0 < 64)).1
    obtain ⟨_, hml, _⟩ := radius_bounds hf
    have hprod := mul_le_mul hml hcl (by positivity : (0 : ℝ) ≤ max 0 (cosLower t.parameter 64 : ℝ))
      (referenceRadius_nonneg t.frequency)
    have h := mul_le_mul hlo hprod (mul_nonneg (by positivity) (by positivity)) hd
    unfold midpointCorrection largeCorrectionUpper
    simp only [h2, true_or, ite_true, Rat.cast_mul, Rat.cast_div, Rat.cast_neg, Rat.cast_pow,
      Rat.cast_natCast, Rat.cast_ofNat, Rat.cast_max, Rat.cast_zero]
    rw [hδ, projection_angleUnit, show referencePhase t.frequency - t.termPhase = t.parameter by simp [DualTerm.termPhase, h2]]
    rw [hu] at h
    have hh := mul_le_mul_of_nonpos_left h (neg_nonpos.mpr hw)
    dsimp [compactPhase] at hh ⊢
    nlinarith only [hh]
  by_cases h7 : t.kind = 7
  · have h8 : t.kind ≠ 8 := by omega
    obtain ⟨_, _, hmu⟩ := radius_bounds hf
    have h := mul_le_mul hhi hmu (referenceRadius_nonneg t.frequency) (by positivity)
    unfold midpointCorrection largeCorrectionUpper
    simp [h7, hδ, norm_angleUnit, Complex.norm_real, Real.norm_eq_abs,
      abs_of_nonneg hd, abs_of_nonneg (show 0 ≤ m from referenceRadius_nonneg _)]
    rw [hu] at h
    have hh := mul_le_mul_of_nonneg_left h hw
    convert hh using 1; ring
  by_cases h8 : t.kind = 8
  · have hmod : t.frequency % 32 = 0 := by
      have h : t.kind = 8 ∧ t.frequency % 32 = 0 := by simpa [h8] using hvalid
      exact h.2
    rw [midpointCorrection, midpointColumn_harmonic hf hmod (by omega),
      intervalColumn_harmonic hf hmod]
    simp [h8, projection, largeCorrectionUpper]
  · simp [midpointCorrection, largeCorrectionUpper, h2, h7, h8]

set_option maxHeartbeats 0 in
set_option maxRecDepth 8192 in
private theorem largeCorrection_check (i : Fin 24) :
    ((dualTerms i).map largeCorrectionUpper).sum ≤ 0 := by
  fin_cases i <;> decide +kernel

private theorem largeCorrection_sum (i : Fin 24) {N : ℕ} (hN : 9 ≤ N) :
    ((dualTerms i).map (midpointCorrection N)).sum ≤ 0 := by
  let K : ℝ := (Real.pi / (32 * (N : ℝ))) ^ 2
  have h := bounded_list_sum (fun t ht => largeCorrection_le i hN t (dualTerms_valid i t ht))
  change _ ≤ ((dualTerms i).map (fun t => K * (largeCorrectionUpper t : ℝ))).sum at h
  rw [← list_sum_mul_left, ← listRatSum_cast] at h
  have hcheck : (((dualTerms i).map largeCorrectionUpper).sum : ℝ) ≤ 0 := by exact_mod_cast largeCorrection_check i
  exact h.trans (mul_nonpos_of_nonneg_of_nonpos (by positivity) hcheck)

private def intervalProjectionBound (upper : Bool) (f : ℕ) (a : ℤ) : ℚ :=
  let b := referencePhase f - a
  if upper then
    let c := cosUpper b 64
    (if 0 ≤ c then radiusUpper f else radiusLower f) * c
  else
    let c := cosLower b 64
    (if 0 ≤ c then radiusLower f else radiusUpper f) * c

private theorem intervalProjection_bounds {f : ℕ} (hf : 0 < f) (a : ℤ) :
    (intervalProjectionBound false f a : ℝ) ≤ projection a (intervalColumn f) ∧
      projection a (intervalColumn f) ≤ (intervalProjectionBound true f a : ℝ) := by
  obtain ⟨hm₀, hml, hmu⟩ := radius_bounds hf
  obtain ⟨hcl, hcu⟩ := cos_bounds (referencePhase f - a) (by decide : 0 < 64)
  rw [intervalProjection_radius hf]
  unfold intervalProjectionBound compactPhase
  push_cast at hcl hcu
  simp only [Bool.false_eq_true, ite_false, ite_true]
  constructor
  · split <;> rename_i hc <;> push_cast
    · exact (mul_le_mul_of_nonneg_right hml (by exact_mod_cast hc)).trans
        (mul_le_mul_of_nonneg_left hcl (referenceRadius_nonneg f))
    · exact (mul_le_mul_of_nonpos_right hmu (by exact_mod_cast (le_of_not_ge hc))).trans
        (mul_le_mul_of_nonneg_left hcl (referenceRadius_nonneg f))
  · split <;> rename_i hc <;> push_cast
    · exact (mul_le_mul_of_nonneg_left hcu (referenceRadius_nonneg f)).trans
        (mul_le_mul_of_nonneg_right hmu (by exact_mod_cast hc))
    · exact (mul_le_mul_of_nonneg_left hcu (referenceRadius_nonneg f)).trans
        (mul_le_mul_of_nonpos_right hml (by exact_mod_cast (le_of_not_ge hc)))

private def gridAngle (N f : ℕ) (a : ℤ) (j : ℕ) : ℤ :=
  2 * (f : ℤ) * (2 * (j : ℤ) + 1) - (N : ℤ) * a

private def midpointApprox (N f : ℕ) (a : ℤ) : ℚ :=
  (∑ j ∈ range N, certCos (gridAngle N f a j) (64 * N)) / (N : ℚ)

private theorem midpointApprox_error {N : ℕ} (hN : 0 < N) (f : ℕ) (a : ℤ) :
    |projection a (midpointColumn N f) - (midpointApprox N f a : ℝ)| ≤ trigTolerance := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have he (j : ℕ) : compactFrequency f * gridMidpoint N j - compactPhase a =
      Real.pi * (gridAngle N f a j : ℝ) / (64 * N) := by
    unfold compactFrequency gridMidpoint compactPhase gridAngle
    push_cast
    field_simp
    ring
  rw [← midpoint_projection]
  unfold midpointTest midpointApprox
  push_cast
  simp_rw [he]
  rw [← sub_div, ← sum_sub_distrib, abs_div, abs_of_pos hNr, div_le_iff₀ hNr]
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ j ∈ range N, (trigTolerance : ℝ) := by
      exact sum_le_sum fun j _ => by
        simpa only [Nat.cast_mul, Nat.cast_ofNat] using
          certCos_error (gridAngle N f a j) (by omega : 0 < 64 * N)
    _ = _ := by simp [mul_comm]

private def smallDifferenceBound (upper : Bool) (N f : ℕ) (a : ℤ) : ℚ :=
  if upper then midpointApprox N f a + trigTolerance - intervalProjectionBound false f a
  else midpointApprox N f a - trigTolerance - intervalProjectionBound true f a

private theorem smallDifference_bounds {N f : ℕ} (hN : 0 < N) (hf : 0 < f) (a : ℤ) :
    (smallDifferenceBound false N f a : ℝ) ≤ projection a (midpointColumn N f - intervalColumn f) ∧
      projection a (midpointColumn N f - intervalColumn f) ≤ (smallDifferenceBound true N f a : ℝ) := by
  obtain ⟨hl, hu⟩ := abs_le.mp (midpointApprox_error hN f a)
  obtain ⟨hil, hiu⟩ := intervalProjection_bounds hf a
  rw [projection_sub]
  constructor <;> simp [smallDifferenceBound] <;> linarith only [hl, hu, hil, hiu]

private def smallAbsBound (N f : ℕ) (a : ℤ) : ℚ :=
  max (-smallDifferenceBound false N f a) (smallDifferenceBound true N f a)

private theorem smallAbsBound_sound {N f : ℕ} (hN : 0 < N) (hf : 0 < f) (a : ℤ) :
    |projection a (midpointColumn N f - intervalColumn f)| ≤ (smallAbsBound N f a : ℝ) := by
  obtain ⟨hl, hu⟩ := smallDifference_bounds hN hf a
  rw [smallAbsBound, Rat.cast_max, Rat.cast_neg, abs_le]
  exact ⟨(neg_le_neg (le_max_left _ _)).trans (by simpa using hl), hu.trans (le_max_right _ _)⟩

private def smallCorrectionUpper (N : ℕ) (t : DualTerm) : ℚ :=
  if t.kind = 2 ∨ t.kind = 8 then -(t.weight : ℚ) * smallDifferenceBound false N t.frequency t.termPhase
  else if t.kind = 7 then (t.weight : ℚ) * (smallAbsBound N t.frequency 0 + smallAbsBound N t.frequency 32)
  else 0

private theorem smallCorrection_le {N : ℕ} (hN : 0 < N) (t : DualTerm) (hf : 0 < t.frequency) :
    midpointCorrection N t ≤ (smallCorrectionUpper N t : ℝ) := by
  have hw : (0 : ℝ) ≤ t.weight := by positivity
  unfold midpointCorrection smallCorrectionUpper
  split
  · push_cast
    exact mul_le_mul_of_nonpos_left (smallDifference_bounds hN hf _).1 (neg_nonpos.mpr hw)
  split
  · push_cast
    apply mul_le_mul_of_nonneg_left _ hw
    refine (Complex.norm_le_abs_re_add_abs_im _).trans (add_le_add ?_ ?_)
    · simpa [projection, compactPhase] using smallAbsBound_sound hN hf 0
    · have he : compactPhase 32 = Real.pi / 2 := by norm_num [compactPhase]; ring
      simpa [projection, he] using smallAbsBound_sound hN hf 32
  · simp

set_option maxHeartbeats 0 in
set_option maxRecDepth 8192 in
private theorem smallCorrection_check (i : Fin 24) (n : Fin 2) :
    ((dualTerms i).map (smallCorrectionUpper (7 + n.val))).sum ≤ 0 := by
  fin_cases i <;> fin_cases n <;> decide +kernel

private theorem midpointCorrection_sum (i : Fin 24) {N : ℕ} (hN : 7 ≤ N) :
    ((dualTerms i).map (midpointCorrection N)).sum ≤ 0 := by
  by_cases hlarge : 9 ≤ N
  · exact largeCorrection_sum i hlarge
  · let n : Fin 2 := ⟨N - 7, by omega⟩
    have he : 7 + n.val = N := by dsimp [n]; omega
    have hc := smallCorrection_check i n
    rw [he] at hc
    have h := bounded_list_sum (fun t ht => smallCorrection_le (by omega : 0 < N) t (dualTerms_valid i t ht).1)
    exact h.trans (by rw [← listRatSum_cast]; exact_mod_cast hc)

private theorem row_fourier (i : Fin 24) (Z R : ℕ → ℂ)
    (hnorm : ∀ f ≤ 272, ‖Z f - R f‖ ≤ (150001 : ℝ) / 1000000)
    (hsector : ∀ k ch, (compactSectors2320 i)[k]? = some ch →
      inCompactArc ch.1 ch.2 (Z (32 * (k + 1))))
    (hzero : ∀ k : Fin 6, R (32 * (k.val + 1)) = 0)
    (penalty : DualTerm → ℝ)
    (hpen : ∀ t, penalty t =
      if t.kind = 2 ∨ t.kind = 8 then -(t.weight : ℝ) * projection t.termPhase
        (R t.frequency - intervalColumn t.frequency)
      else if t.kind = 7 then (t.weight : ℝ) * ‖R t.frequency - intervalColumn t.frequency‖
      else 0)
    (hsum : ((dualTerms i).map penalty).sum ≤ 0) :
    -((dualTerms i).map fun t => (t.differenceWeight : ℝ) * ‖Z t.frequency‖).sum ≤
      ((compactMeshRow i).constant : ℝ) / 32768 +
        ((dualTerms i).map fun t => residualWeight i t * projection t.termPhase
          (Z t.frequency - R t.frequency)).sum := by
  have h := bounded_list_sum (l := dualTerms i) (fun t ht =>
    analytic_dual_term i t (dualTerms_valid i t ht) Z R
      (hnorm t.frequency (dualTerms_valid i t ht).2.1) hsector hzero (penalty t) (hpen t))
  simp only [list_sum_map_add, neg_mul] at h
  have hneg := list_sum_mul_left (dualTerms i) (fun t => (t.differenceWeight : ℝ) * ‖Z t.frequency‖) (-1)
  simp only [neg_one_mul] at hneg
  rw [← hneg] at h
  linarith only [h, row_interval_cost i, hsum]

private theorem divided_pair {ι : Type*} (s : Finset ι) (w : ι → ℝ)
    (x : ι → ι → ℝ) (V : ℝ → ℝ) :
    atomicPairTest s w x (fun t => V t / 32768) = atomicPairTest s w x V / 32768 := by
  simp [atomicPairTest, div_eq_mul_inv, sum_mul, mul_assoc]

private theorem divided_midpoint (N : ℕ) (V : ℝ → ℝ) :
    midpointTest N (fun t => V t / 32768) = midpointTest N V / 32768 := by
  unfold midpointTest
  rw [← sum_div]
  ring

/-- Approximate interval domination by the atomic self-convolution forces squared mass above 23/20. -/
theorem atomicApproxExclusion23_20 : AtomicApproxExclusion23_20 := by
  intro s w x hw hx hDom
  by_contra! hsmall
  let Z := fourierColumn s w x
  obtain ⟨i, hi⟩ := compact_selector_23_20 (fun k => Z (32 * (k + 1)))
  have hF := row_fourier i Z intervalColumn
    (fun f hf => (approximate_column_norm s w x hDom f hf).trans (by linarith only [hsmall]))
    hi (fun k => intervalColumn_harmonic (by omega) (by omega)) (fun _ => 0)
    (fun t => by simp [projection]) (by simp)
  refine (not_lt_of_ge hsmall)
    (atomic_approx_dominating_23_20_of_reserved_row s w x hw hx hDom i
      (rowCoefficient i) (row_reserve i) ?_)
  dsimp only
  have hD := difference_carrier s w x (compactMeshRow i).difference
    (fun t ht => (of_decide_eq_true (List.all_eq_true.mp (row_grouping_checks i).1 t ht)).1)
  rw [row_difference_group] at hD
  have hR := signed_interval_residual_carrier s w x (compactMeshRow i).residual (rowCoefficient i)
  rw [row_residual_group i (fun f => Z f - intervalColumn f)] at hR
  rw [hD, divided_pair, intervalIntegral.integral_div]
  dsimp [Z] at hF hR
  linarith only [hD, hR, hF]

/-- Exact midpoint domination forces the squared-mass and error budget above 23/20. -/
theorem atomicMidpointExclusion23_20 : AtomicMidpointExclusion23_20 := by
  intro s w x err v y hw hx hv hy N hN hDom
  by_contra! hsmall
  let Z := fourierColumn s w x
  have hE : 0 ≤ ∑ a ∈ err, v a := sum_nonneg hv
  obtain ⟨i, hi⟩ := compact_selector_23_20 (fun k => Z (32 * (k + 1)))
  have hF := row_fourier i Z (midpointColumn N)
    (fun f _ => (midpoint_column_norm s w x err v y hv (by omega) hDom f).trans
      (by linarith only [hsmall, hE]))
    hi (fun k => midpointColumn_harmonic (by omega) (by omega) (by have := k.isLt; omega))
    (midpointCorrection N) (fun _ => rfl) (midpointCorrection_sum i hN)
  refine (not_lt_of_ge hsmall)
    (atomic_midpoint_dominating_23_20_of_reserved_row s w x hw hx err v y hv hy
      (by omega) hDom i (rowCoefficient i) (row_reserve i) ?_)
  dsimp only
  have hD := difference_carrier s w x (compactMeshRow i).difference
    (fun t ht => (of_decide_eq_true (List.all_eq_true.mp (row_grouping_checks i).1 t ht)).1)
  rw [row_difference_group] at hD
  have hR := signed_midpoint_residual_carrier s w x N (compactMeshRow i).residual (rowCoefficient i)
  rw [row_residual_group i (fun f => Z f - midpointColumn N f)] at hR
  rw [hD, divided_pair, divided_midpoint]
  dsimp [Z] at hF hR
  linarith only [hD, hR, hF]

/-- The finite two-basis bound needs only the covering hypothesis. -/
theorem finite_additive_two_basis_23_20_unconditional (A : Finset ℕ) (n : ℕ)
    (hcover : ∀ m ≤ n, ∃ a ∈ A, ∃ b ∈ A, a + b = m) :
    ((n + 1 : ℕ) : ℝ) < (10 : ℝ) / 23 * ((A.card : ℝ) ^ 2 + 4 * (A.card : ℝ)) :=
  finite_additive_two_basis_23_20_of_midpoint atomicMidpointExclusion23_20 A n hcover

/-- Either greedy binary digit of √2 satisfies the strict bound given dyadic Ridout. -/
theorem sqrt_two_binary_digits_strict_23_20 (hR : RidoutDyadic (Real.sqrt 2)) :
    ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((23 : ℝ) / 10) < (wordCount 2 1 (Real.sqrt 2) e N : ℝ) / Real.sqrt N :=
  sqrt_two_binary_digits_strict_23_20_of_dyadic_of_atomic atomicApproxExclusion23_20 hR

/-- Either greedy binary digit of the golden ratio satisfies the strict bound given dyadic Ridout. -/
theorem golden_ratio_binary_digits_strict_23_20 (hR : RidoutDyadic goldenRatio) :
    ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((23 : ℝ) / 10) < (wordCount 2 1 goldenRatio e N : ℝ) / Real.sqrt N :=
  golden_ratio_binary_digits_strict_23_20_of_dyadic_of_atomic atomicApproxExclusion23_20 hR

#print axioms compact_selector_23_20
#print axioms differenceColumn
#print axioms midpoint_column_alias
#print axioms midpoint_integer_cos_zero
#print axioms midpoint_cosine_reference_compare
#print axioms approximate_column_norm
#print axioms midpoint_column_norm
#print axioms compact_residual_coefficient_error
#print axioms compact_residual_upper_of_reserve
#print axioms signed_interval_residual_carrier
#print axioms signed_midpoint_residual_carrier
#print axioms atomic_approx_dominating_23_20_of_reserved_row
#print axioms compact_midpoint_error_cost_of_reserve
#print axioms atomic_midpoint_dominating_23_20_of_reserved_row

#print axioms atomicApproxExclusion23_20
#print axioms atomicMidpointExclusion23_20
#print axioms finite_additive_two_basis_23_20_unconditional
#print axioms sqrt_two_binary_digits_strict_23_20
#print axioms golden_ratio_binary_digits_strict_23_20

end NormalityChecker.Phase56Quadratic2320
