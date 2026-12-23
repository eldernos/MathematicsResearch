module

public import NormalityChecker.Phase87SquareTail
public import NormalityChecker.Phase87SquareMean

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase87Square
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly

open Function
open scoped Classical

noncomputable def slope (h : ℤ) := 2 * (h : ℝ) * X
noncomputable def intercept (b n : ℕ) (h : ℤ) := -(h : ℝ) * (b : ℝ)^n * X^2
noncomputable def full (b : ℕ) (h : ℤ) (n : ℕ) :=
  phase ((h : ℝ) * ((b : ℝ)^n * X^2))

noncomputable def cost (D : ℝ) (r : ℕ) := 2 * Real.pi * |D| * 9 / 3^K r
noncomputable def loss (h : ℤ) (r : ℕ) :=
  cost (slope h) r + 2 * (cost h r + 2*Real.pi / K r)

theorem cost_small (D : ℝ) : Tendsto (cost D) atTop (𝓝 0) :=
  tendsto_const_nhds.div_atTop
    ((tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1 : ℝ) < 3)).comp K_tendsto)

theorem loss_small (h : ℤ) : Tendsto (loss h) atTop (𝓝 0) := by
  have ht : Tendsto (fun r : ℕ => 2*Real.pi / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  unfold loss
  simpa only [mul_zero, add_zero] using (cost_small (slope h)).add
    (((cost_small h).add ht).const_mul 2)

private theorem triangle (a b c : ℂ) : ‖a - c‖ ≤ ‖a - b‖ + ‖b - c‖ := by
  simpa only [dist_eq_norm] using dist_triangle a b c

variable (B : Mesh)

theorem chosen_error (hb : 2 ≤ B.b) {r n M : ℕ} (hn : n ∈ starts r B.b M) (h : ℤ) :
    ‖full B.b h n - tangent r B.b n (slope h) (intercept B.b n h) (sqState r) (path r)‖ ≤
      cost (slope h) r := by
  let u := through (view r (sqState r) (path r)) (singleLabel 0) (cut r B.b n)
  have he : (h : ℝ) * ((B.b : ℝ)^n * X^2) -
      (intercept B.b n h + slope h * ((B.b : ℝ)^n * u)) =
      slope h * ((B.b : ℝ)^n * (X-u)) := by unfold slope intercept; ring
  refine (phase_sub_le _ _).trans ?_
  rw [he, abs_mul, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ)^n)]
  exact (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (scaled_tail B hb hn)
    (abs_nonneg (slope h))) (by positivity : 0 ≤ 2 * Real.pi)).trans_eq (by unfold cost; ring)

theorem resample_error (hb : 2 ≤ B.b) {r n M : ℕ} (hr : 12 ≤ r)
    (hn : n ∈ starts r B.b M) (h : ℤ) (a : P r) :
    let y := update (path r) (pivot r (clock B.b n)) a
    ‖tangent r B.b n (slope h) (intercept B.b n h) (sqState r) y -
      sqApprox r B.b n h (sqState r) y‖ ≤ cost h r + 2*Real.pi / K r := by
  intro y
  refine (triangle _ (sqActual r B.b n h (sqState r) y) _).trans
    (add_le_add ?_ (sqApprox_error _ _ _ _ _ _))
  rw [norm_sub_rev, sqActual_eq, tangent]
  let u := through (view r (sqState r) y) (singleLabel 0) (cut r B.b n)
  have he : (h : ℝ) * (B.b : ℝ)^n * u^2 -
      (intercept B.b n h + slope h * ((B.b : ℝ)^n * u)) =
      (h : ℝ) * ((B.b : ℝ)^n * (u-X)^2) := by unfold slope intercept; ring
  refine (phase_sub_le _ _).trans ?_
  rw [he, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ)^n * (u-X)^2)]
  exact (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (scaled_square B hb hr hn a)
    (abs_nonneg (h : ℝ))) (by positivity : 0 ≤ 2 * Real.pi)).trans_eq (by unfold cost; ring)

theorem residual_bound (hb : 2 ≤ B.b) {r n M : ℕ} (hr : 12 ≤ r)
    (hn : n ∈ starts r B.b M) (h : ℤ) :
    ‖full B.b h n - sqReconstructed r B.b n h (sqState r) (path r)‖ ≤
      real_mass B (slope h) r n + loss h r := by
  let j := pivot r (clock B.b n)
  let y := fun a => update (path r) j a
  let f := tangent r B.b n (slope h) (intercept B.b n h) (sqState r)
  let g := sqApprox r B.b n h (sqState r)
  let E := cost h r + 2*Real.pi / K r
  have h1 : ‖cavg (fun a => f (y a)) - cavg (fun a => g (y a))‖ ≤ E := by
    rw [cavg, cavg, ← sub_div, ← sum_sub_distrib]
    exact cavg_bound fun a => resample_error B hb hr hn h a
  have h2 : ‖cavg (fun a => f (y a))‖ ≤ real_mass B (slope h) r n :=
    tangent_mean B hb _ _ _ _ _ _
  have h3 := norm_sub_le (cavg fun a => f (y a))
    (cavg (fun a => f (y a)) - cavg (fun a => g (y a)))
  rw [sub_sub_cancel] at h3
  have h4 : ‖f (path r) - g (path r)‖ ≤ E := by
    have he : y (path r j) = path r := by
      funext i
      by_cases hi : i = j
      · subst i; exact update_self _ _ _
      · exact update_of_ne hi _ _
    rw [← he]
    exact resample_error B hb hr hn h _
  have h5 : ‖full B.b h n - f (path r)‖ ≤ cost (slope h) r := chosen_error B hb hn h
  rw [sqReconstruct_eq, sub_sub_eq_add_sub, add_sub_right_comm]
  refine (norm_add_le _ _).trans ?_
  change ‖full B.b h n - g (path r)‖ + ‖cavg (fun a => g (y a))‖ ≤
    real_mass B (slope h) r n + (cost (slope h) r + 2 * E)
  linarith [triangle (full B.b h n) (f (path r)) (g (path r))]

end NormalityChecker.Phase87Square
