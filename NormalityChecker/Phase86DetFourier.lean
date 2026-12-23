module

public import NormalityChecker.Phase86DetMean

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase86Det
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns

open Function

theorem kpos (r : ℕ) : 0 < K r := by unfold K; omega

theorem bin_lt (r : ℕ) (z : ℚ) : bin r z < K r := by
  have hk := kpos r
  apply (Nat.floor_lt (mul_nonneg (Nat.cast_nonneg _) (Int.fract_nonneg z))).mpr
  simpa using mul_lt_mul_of_pos_left (Int.fract_lt_one z) (by positivity : (0 : ℚ) < K r)

noncomputable def weight (r i : ℕ) := phase ((i : ℝ) / K r)

theorem bin_error (r : ℕ) (z : ℚ) :
    ‖phase (z : ℝ) - weight r (bin r z)‖ ≤ 2*Real.pi / K r := by
  have hk := kpos r
  have he : phase (z : ℝ) = phase (Int.fract (z : ℝ)) := by
    have ht : phase ((⌊z⌋ : ℤ) : ℝ) = 1 := by
      unfold phase
      rw [Complex.ofReal_intCast, mul_comm, Complex.exp_int_mul_two_pi_mul_I]
    have hadd : (Int.fract z : ℝ) + (⌊z⌋ : ℤ) = z := by exact_mod_cast Int.fract_add_floor z
    exact (congrArg phase hadd).symm.trans (by rw [phase_add, ht, mul_one])
  have h₁ : (bin r z : ℝ) ≤ (K r : ℝ) * (Int.fract z : ℝ) := by
    exact_mod_cast Nat.floor_le (mul_nonneg (Nat.cast_nonneg (K r)) (Int.fract_nonneg z))
  have h₂ : (K r : ℝ) * (Int.fract z : ℝ) < (bin r z : ℝ) + 1 := by
    exact_mod_cast Nat.lt_floor_add_one ((K r : ℚ) * Int.fract z)
  rw [he, weight]
  apply (phase_sub_le _ _).trans
  rw [div_eq_mul_one_div (2*Real.pi)]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  rw [abs_of_nonneg (sub_nonneg.mpr ((div_le_iff₀ (by positivity)).mpr (by linarith))),
    sub_le_iff_le_add, ← add_div, le_div_iff₀ (by positivity)]
  linarith

noncomputable def approx (r b n : ℕ) (c : ℕ → ℤ) (past : ℕ → ℕ) (x : Path (P r)) :=
  ∑ i ∈ range (K r), weight r i * (obsBin r b n c past i x : ℂ)

theorem approx_error (r b n : ℕ) (c : ℕ → ℤ) (past : ℕ → ℕ) (x : Path (P r)) :
    ‖actual r b n c past x - approx r b n c past x‖ ≤ 2*Real.pi / K r := by
  simp only [approx, obsBin, apply_ite, Rat.cast_one, Rat.cast_zero, mul_one, mul_zero,
    sum_ite_eq, mem_range, bin_lt, ite_true]
  exact bin_error _ _

noncomputable def reconstructed (r b n : ℕ) (c : ℕ → ℤ) (past : ℕ → ℕ) (x : Path (P r)) :=
  ∑ i ∈ range (K r), weight r i * (delta r b n c past i x : ℂ)

theorem reconstruct_eq (r b n : ℕ) (c : ℕ → ℤ) (past : ℕ → ℕ) (x : Path (P r)) :
    reconstructed r b n c past x = approx r b n c past x -
      cavg (fun a => approx r b n c past (update x (pivot r (clock b n)) a)) := by
  simp only [reconstructed, approx, cavg, delta, centered, avg, Rat.cast_sub, Rat.cast_div,
    Rat.cast_sum, Rat.cast_natCast, mul_sub, sum_sub_distrib]
  rw [sum_comm (s := univ) (t := range (K r)), sum_div]
  simp only [← mul_sum, mul_div_assoc]

variable (B : Mesh)

theorem residual (hb : 2 ≤ B.b) {H r : ℕ} {c : ℕ → ℤ} (hc : bounded H c)
    (hw : 2 ≤ width r) (hv : ∃ i j : Fin (width r), c i.val ≠ c j.val)
    (n : ℕ) (past : ℕ → ℕ) (x : Path (P r)) :
    ‖actual r B.b n c past x - reconstructed r B.b n c past x‖ ≤
      majorant B H r n + 4*Real.pi / K r := by
  let y := fun a => update x (pivot r (clock B.b n)) a
  let f := actual r B.b n c past
  let g := approx r B.b n c past
  have he : cavg (fun a => f (y a) - g (y a)) =
      cavg (fun a => f (y a)) - cavg (fun a => g (y a)) := by
    rw [cavg, cavg, cavg, sum_sub_distrib, sub_div]
  have h1 : ‖cavg (fun a => f (y a)) - cavg (fun a => g (y a))‖ ≤ 2*Real.pi / K r := by
    rw [← he]
    exact cavg_bound fun a => approx_error _ _ _ _ _ _
  have h2 : ‖cavg (fun a => f (y a))‖ ≤ majorant B H r n := mean_bound B hb hc hw hv n past x
  have h3 := norm_sub_le (cavg fun a => f (y a))
    (cavg (fun a => f (y a)) - cavg (fun a => g (y a)))
  rw [sub_sub_cancel] at h3
  rw [reconstruct_eq, sub_sub_eq_add_sub, add_sub_right_comm]
  refine (norm_add_le _ _).trans ?_
  have h4 : ‖f x - g x‖ ≤ 2*Real.pi / K r := approx_error _ _ _ _ _ _
  change ‖f x - g x‖ + ‖cavg (fun a => g (y a))‖ ≤ _
  linarith [show 4*Real.pi / K r = 2*(2*Real.pi / K r) by ring]

theorem synthesis {r b j H : ℕ} (hr : 20 ≤ K r) (hb : 2 ≤ b) (hb' : b ≤ K r)
    (hj : j ≤ 6*K r) (hH : H ≤ K r) {c : ℕ → ℤ} (hc : bounded H c) :
    ‖∑ n ∈ starts r b (j*stride r),
      reconstructed r b n c (state r) (choose r (state r))‖ ≤ (3 : ℝ)^r / K r := by
  have hk := kpos r
  unfold reconstructed
  rw [sum_comm]
  refine (norm_sum_le _ _).trans ((sum_le_card_nsmul _ _ ((3 : ℝ)^r / (K r)^2) ?_).trans_eq ?_)
  · intro i hi
    rw [← mul_sum, norm_mul, weight, norm_phase, one_mul, ← Rat.cast_sum, Complex.norm_ratCast,
      le_div_iff₀ (by positivity)]
    exact grid_total hr hb hb' hj (mem_range.mp hi) hH hc
  · rw [card_range, nsmul_eq_mul]
    field_simp

end NormalityChecker.Phase86Det
