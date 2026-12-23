module

public import NormalityChecker.Phase88JointBin
public import NormalityChecker.Phase87SquareResidual

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase88Joint
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly

open Function

/-- The class-zero value of the joint selector. -/
noncomputable def X := value jointLabels (singleLabel 0)

open Phase87Square (zero_bounded lower cuts tail_coarse cost cost_small tangent tangent_mean real_mass)

theorem X_series : X = ∑' m : ℕ, if m % 2 = 1 ∧ jointLabels m = 0 then
    2 / ((m : ℝ)*3^m) else 0 := by
  unfold X value
  apply tsum_congr
  intro m
  by_cases h : jointLabels m = 0 <;> simp [oddTerm, singleLabel, h, aval]

theorem first_term : oddTerm jointLabels (singleLabel 0) 1 = 2/3 := by
  have h : jointLabels 1 = 0 := by decide
  norm_num [oddTerm, singleLabel, h, aval]

theorem X_lower : 2/3 ≤ X := by
  rw [← first_term]
  apply (summable_oddTerm jointLabels zero_bounded).le_tsum 1
  intro m _
  unfold oddTerm singleLabel
  have := aval_nonneg m
  split_ifs <;> simp_all

theorem X_pos : 0 < X := by linarith [X_lower]

def path (r : ℕ) := jointChoose r (jointState r)

theorem history {r u : ℕ} (hu : u < 3^(r+1)) :
    through (view r (jointState r) (path r)) (singleLabel 0) u =
    through jointLabels (singleLabel 0) u := by
  unfold through
  refine sum_congr rfl fun m hm => ?_
  have hlt := lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) hu
  rw [oddTerm, oddTerm, jointStable hlt, jointState]
  rfl

noncomputable def headSum (r b n : ℕ) :=
  through jointLabels (singleLabel 0) (lower r b n)

theorem replaced_lower {r b n M : ℕ} (hn : n ∈ starts r b M) (a : P r) :
    let l := view r (jointState r) (update (path r) (pivot r (clock b n)) a)
    |through l (singleLabel 0) (cut r b n) - headSum r b n| ≤ 2 / 3^(lower r b n) := by
  intro l
  obtain ⟨_,hlu,hu,hp⟩ := cuts hn
  have he : through l (singleLabel 0) (lower r b n) =
      through jointLabels (singleLabel 0) (lower r b n) := by
    rw [← history (hlu.trans_lt hu)]
    unfold through
    refine sum_congr rfl fun m hm => ?_
    unfold oddTerm l
    rw [view_update _ _ _ _ _ ((Nat.le_of_lt_succ (mem_range.mp hm)).trans_lt hp)]
  have ha := abs_le.mp (tail_coarse l hlu)
  have hb := abs_le.mp (tail_coarse l (le_refl (lower r b n)))
  rw [he] at hb
  unfold headSum
  rw [abs_le, div_eq_mul_one_div (2 : ℝ)]
  constructor <;> linarith

theorem replaced_tail {r b n M : ℕ} (hn : n ∈ starts r b M) (a : P r) :
    let l := view r (jointState r) (update (path r) (pivot r (clock b n)) a)
    |through l (singleLabel 0) (cut r b n) - X| ≤ 3 / 3^(lower r b n) := by
  intro l
  have ha := abs_le.mp (replaced_lower hn a)
  unfold headSum at ha
  have hc := abs_le.mp (tail_coarse jointLabels (le_refl (lower r b n)))
  unfold X
  rw [abs_le]
  rw [div_eq_mul_one_div (2 : ℝ)] at ha
  rw [div_eq_mul_one_div (3 : ℝ)]
  constructor <;> linarith

variable (B : Mesh)

private theorem scaled_radius (hb : 2 ≤ B.b) {r n M : ℕ} (hr : 12 ≤ r)
    (hn : n ∈ starts r B.b M) {t : ℝ} (ht : |t| ≤ 3 / 3^(lower r B.b n)) :
    (B.b : ℝ)^n * t^2 ≤ 9 / 3^K r := by
  let L := lower r B.b n
  have hL : 3^r ≤ L := (cuts hn).1
  have hr3 : 2*r+1 ≤ 3^r := by
    clear * - r
    induction r with
    | zero => decide
    | succ r ih => rw [pow_succ]; omega
  have he : B.tick n + 1 + K r ≤ L + L := by
    have := four_K_le hr
    have h : L = Bc r (B.tick n) - 2*K r := by rw [← clock_eq B hb]; rfl
    unfold Bc at h
    omega
  have hp : (B.b : ℝ)^n * 3^K r ≤ (3^L : ℝ)^2 := by
    calc
      _ ≤ (3 ^ B.tick n * 3) * 3 ^ K r :=
        mul_le_mul_of_nonneg_right (B.power_le n) (by positivity)
      _ = (3 : ℝ)^(B.tick n + 1 + K r) := by rw [pow_add, pow_succ]
      _ ≤ 3^(L+L) := pow_le_pow_right₀ (by norm_num) he
      _ = _ := by rw [pow_add, sq]
  refine (mul_le_mul_of_nonneg_left (sq_le_sq.mpr (ht.trans
    (le_abs_self _))) (by positivity : 0 ≤ (B.b : ℝ)^n)).trans ?_
  change (B.b : ℝ)^n * (3 / 3^L)^2 ≤ _
  rw [div_pow, ← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith only [hp]

theorem scaled_square (hb : 2 ≤ B.b) {r n M : ℕ} (hr : 12 ≤ r)
    (hn : n ∈ starts r B.b M) (a : P r) :
    let l := view r (jointState r) (update (path r) (pivot r (clock B.b n)) a)
    (B.b : ℝ)^n * (through l (singleLabel 0) (cut r B.b n) - X)^2 ≤ 9 / 3^K r := by
  exact scaled_radius B hb hr hn (replaced_tail hn a)

/-- Independent check on freezing the quadratic at the common lower cut.
The mesh argument below instead uses the fixed final derivative. -/
theorem lower_remainder (hb : 2 ≤ B.b) {r n M : ℕ} (hr : 12 ≤ r)
    (hn : n ∈ starts r B.b M) (c d : ℤ) (a : P r) :
    let l := view r (jointState r) (update (path r) (pivot r (clock B.b n)) a)
    let u := through l (singleLabel 0) (cut r B.b n)
    let v := headSum r B.b n
    |(B.b : ℝ)^n * ((c*u + d*u^2) - (c*v + d*v^2 + (c + 2*d*v)*(u-v)))| ≤
      |(d : ℝ)| * (9 / 3^K r) := by
  intro l u v
  have ht : |u-v| ≤ 3 / 3^(lower r B.b n) :=
    (replaced_lower hn a).trans (div_le_div_of_nonneg_right (by norm_num) (by positivity))
  rw [show (B.b : ℝ)^n * ((c*u + d*u^2) - (c*v + d*v^2 + (c + 2*d*v)*(u-v))) =
      d * ((B.b : ℝ)^n * (u-v)^2) by ring,
    abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ)^n * (u-v)^2)]
  exact mul_le_mul_of_nonneg_left (scaled_radius B hb hr hn ht) (abs_nonneg _)

theorem scaled_tail (hb : 2 ≤ B.b) {r n M : ℕ} (hn : n ∈ starts r B.b M) :
    (B.b : ℝ)^n * |X - through (view r (jointState r) (path r)) (singleLabel 0) (cut r B.b n)| ≤
      9 / 3^K r := by
  rw [history (cuts hn).2.2.1, cut, clock_eq B hb]
  have hret := ((starts_iff B hb r M n).mp hn).2.2
  let u := upper B r n
  have hu : 3 ^ r ≤ u := by
    unfold u upper
    exact le_trans (le_trans (Nat.le_add_right _ _) hret.1) (Nat.le_add_right _ _)
  have he : B.tick n + K r ≤ u + (r + 1) := by unfold u upper Bc; omega
  have hp : (B.b : ℝ) ^ n * 3 ^ K r ≤ 9 * (((u : ℝ) + 1) * 3 ^ u) := by
    have hu' : (3 : ℝ) ^ r ≤ (u : ℝ) + 1 := by exact_mod_cast hu.trans (Nat.le_succ u)
    calc
      (B.b : ℝ) ^ n * 3 ^ K r ≤ (3 ^ B.tick n * 3) * 3 ^ K r :=
        mul_le_mul_of_nonneg_right (B.power_le n) (by positivity)
      _ = 3 ^ (B.tick n + K r) * 3 := by rw [pow_add]; ring
      _ ≤ 3 ^ (u + (r + 1)) * 3 := by gcongr; norm_num
      _ = 9 * (3 ^ r * 3 ^ u) := by ring
      _ ≤ 9 * (((u : ℝ) + 1) * 3 ^ u) := by gcongr
  refine (mul_le_mul_of_nonneg_left (value_tail jointLabels zero_bounded u)
    (by positivity : 0 ≤ (B.b : ℝ)^n)).trans ?_
  rw [Nat.cast_one, ← mul_div_assoc, mul_one, div_le_div_iff₀ (by positivity) (by positivity)]
  exact hp

open scoped Classical

/- The derivative is frozen at X for the entire comparison. In particular,
it does not vary with a resampling, a clock tick or a shell. -/
noncomputable def slope (c d e : ℤ) := (c : ℝ) + 2 * (d : ℝ) * X + 3 * (e : ℝ) * X^2
noncomputable def intercept (b n : ℕ) (d e : ℤ) :=
  (b : ℝ)^n * (-(d : ℝ) * X^2 - 2 * (e : ℝ) * X^3)
noncomputable def full (b : ℕ) (c d e : ℤ) (n : ℕ) :=
  phase ((b : ℝ)^n * ((c : ℝ) * X + (d : ℝ) * X^2 + (e : ℝ) * X^3))

/-- A common bound for the coefficient of the squared displacement. -/
noncomputable def curvature (d e : ℤ) : ℝ := |(d : ℝ)| + |(e : ℝ)| * (3 + 3*|X|)

theorem remainder_coeff (d e : ℤ) {u : ℝ} (hu : |u-X| ≤ 3) :
    |(d : ℝ) + e * (u+2*X)| ≤ |curvature d e| := by
  have hx : |u+2*X| ≤ 3 + 3*|X| := by
    rw [show u+2*X = (u-X) + 3*X by ring]
    refine (abs_add_le _ _).trans (add_le_add hu ?_)
    rw [abs_mul, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 3)]
  refine (abs_add_le _ _).trans (le_trans ?_ (le_abs_self _))
  rw [abs_mul]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_left hx (abs_nonneg _))

noncomputable def loss (c d e : ℤ) (r : ℕ) :=
  cost (slope c d e) r + 2 * (cost (curvature d e) r + 2*Real.pi / K r)

theorem loss_small (c d e : ℤ) : Tendsto (loss c d e) atTop (𝓝 0) := by
  have ht : Tendsto (fun r : ℕ => 2*Real.pi / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  unfold loss
  simpa only [mul_zero, add_zero] using (cost_small (slope c d e)).add
    (((cost_small (curvature d e)).add ht).const_mul 2)

private theorem triangle (a b c : ℂ) : ‖a - c‖ ≤ ‖a - b‖ + ‖b - c‖ := by
  simpa only [dist_eq_norm] using dist_triangle a b c

theorem chosen_error (hb : 2 ≤ B.b) {r n M : ℕ} (hn : n ∈ starts r B.b M) (c d e : ℤ) :
    ‖full B.b c d e n - tangent r B.b n (slope c d e) (intercept B.b n d e) (jointState r) (path r)‖ ≤
      cost (slope c d e) r := by
  let u := through (view r (jointState r) (path r)) (singleLabel 0) (cut r B.b n)
  have he : (B.b : ℝ)^n * ((c : ℝ) * X + (d : ℝ) * X^2 + (e : ℝ) * X^3) -
      (intercept B.b n d e + slope c d e * ((B.b : ℝ)^n * u)) =
      slope c d e * ((B.b : ℝ)^n * (X-u)) := by unfold slope intercept; ring
  refine (phase_sub_le _ _).trans ?_
  rw [he, abs_mul, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ)^n)]
  exact (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (scaled_tail B hb hn)
    (abs_nonneg (slope c d e))) (by positivity : 0 ≤ 2 * Real.pi)).trans_eq (by unfold cost; ring)

theorem resample_error (hb : 2 ≤ B.b) {r n M : ℕ} (hr : 12 ≤ r)
    (hn : n ∈ starts r B.b M) (c d e : ℤ) (a : P r) :
    let y := update (path r) (pivot r (clock B.b n)) a
    ‖tangent r B.b n (slope c d e) (intercept B.b n d e) (jointState r) y -
      jointApprox r B.b n c d e (jointState r) y‖ ≤ cost (curvature d e) r + 2*Real.pi / K r := by
  intro y
  refine (triangle _ (jointActual r B.b n c d e (jointState r) y) _).trans
    (add_le_add ?_ (jointApprox_error _ _ _ _ _ _ _ _))
  rw [norm_sub_rev, jointActual_eq, tangent]
  let u := through (view r (jointState r) y) (singleLabel 0) (cut r B.b n)
  have he : (B.b : ℝ)^n * ((c : ℝ) * u + (d : ℝ) * u^2 + (e : ℝ) * u^3) -
      (intercept B.b n d e + slope c d e * ((B.b : ℝ)^n * u)) =
      ((d : ℝ) + e * (u+2*X)) * ((B.b : ℝ)^n * (u-X)^2) := by unfold slope intercept; ring
  refine (phase_sub_le _ _).trans ?_
  rw [he, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ)^n * (u-X)^2)]
  have hu : |u-X| ≤ 3 := (replaced_tail hn a).trans
    (div_le_self (by norm_num) (one_le_pow₀ (by norm_num)))
  exact (mul_le_mul_of_nonneg_left (mul_le_mul (remainder_coeff d e hu)
    (scaled_square B hb hr hn a) (by positivity) (abs_nonneg _))
    (by positivity : 0 ≤ 2 * Real.pi)).trans_eq (by unfold cost; ring)

theorem residual_bound (hb : 2 ≤ B.b) {r n M : ℕ} (hr : 12 ≤ r)
    (hn : n ∈ starts r B.b M) (c d e : ℤ) :
    ‖full B.b c d e n - jointReconstructed r B.b n c d e (jointState r) (path r)‖ ≤
      real_mass B (slope c d e) r n + loss c d e r := by
  let j := pivot r (clock B.b n)
  let y := fun a => update (path r) j a
  let f := tangent r B.b n (slope c d e) (intercept B.b n d e) (jointState r)
  let g := jointApprox r B.b n c d e (jointState r)
  let E := cost (curvature d e) r + 2*Real.pi / K r
  have h1 : ‖cavg (fun a => f (y a)) - cavg (fun a => g (y a))‖ ≤ E := by
    rw [cavg, cavg, ← sub_div, ← sum_sub_distrib]
    exact cavg_bound fun a => resample_error B hb hr hn c d e a
  have h2 : ‖cavg (fun a => f (y a))‖ ≤ real_mass B (slope c d e) r n :=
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
    exact resample_error B hb hr hn c d e _
  have h5 : ‖full B.b c d e n - f (path r)‖ ≤ cost (slope c d e) r := chosen_error B hb hn c d e
  rw [jointReconstruct_eq, sub_sub_eq_add_sub, add_sub_right_comm]
  refine (norm_add_le _ _).trans ?_
  change ‖full B.b c d e n - g (path r)‖ + ‖cavg (fun a => g (y a))‖ ≤
    real_mass B (slope c d e) r n + (cost (slope c d e) r + 2 * E)
  linarith [triangle (full B.b c d e n) (f (path r)) (g (path r))]

end NormalityChecker.Phase88Joint
