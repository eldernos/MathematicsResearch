module

public import NormalityChecker.Phase89JointBin
public import NormalityChecker.Phase87SquareResidual

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase89Joint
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

/-- Rational inclusive partial sums provide a terminating approximation to X. -/
def approximate (u : ℕ) : ℚ := Phase87Square.partialQ jointLabels u

theorem approximate_error (u : ℕ) :
    |X - (approximate u : ℝ)| ≤ 1 / (((u : ℝ) + 1) * 3 ^ u) := by
  have h : (approximate u : ℝ) = through jointLabels (singleLabel 0) u := by
    simp [approximate, Phase87Square.partialQ, through, oddTerm, aval, Rat.cast_sum, apply_ite]
  rw [h]
  simpa only [X, Nat.cast_one] using value_tail jointLabels zero_bounded u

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
variable {D : ℕ}

noncomputable def slope (c : Fin D → ℤ) :=
  ∑ i, (c i : ℝ) * (i.val + 1 : ℝ) * X ^ i.val

noncomputable def intercept (b n : ℕ) (c : Fin D → ℤ) :=
  (b : ℝ)^n * (poly c X - slope c * X)

noncomputable def full (b : ℕ) (c : Fin D → ℤ) (n : ℕ) :=
  phase ((b : ℝ)^n * poly c X)

/-- Bound for the divided second-order remainder of the (j+1)-st power. -/
noncomputable def powerCost : ℕ → ℝ
  | 0 => 0
  | j+1 => (3 + |X|) * powerCost j + |((j : ℝ)+1) * X^j|

theorem power_error (j : ℕ) {u : ℝ} (hu : |u-X| ≤ 3) :
    |u^(j+1) - X^(j+1) - ((j : ℝ)+1)*X^j*(u-X)| ≤ powerCost j * (u-X)^2 := by
  induction j with
  | zero => simp [powerCost]
  | succ j ih =>
    have hub : |u| ≤ 3 + |X| := by
      simpa only [sub_add_cancel] using (abs_add_le (u-X) X).trans (add_le_add_left hu _)
    rw [powerCost, Nat.cast_succ, show
      u^(j+1+1) - X^(j+1+1) - ((j : ℝ)+1+1)*X^(j+1)*(u-X) =
      u*(u^(j+1) - X^(j+1) - ((j : ℝ)+1)*X^j*(u-X)) +
      (((j : ℝ)+1)*X^j)*(u-X)^2 by ring]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul, abs_of_nonneg (sq_nonneg (u-X)), add_mul _ _ ((u-X)^2),
      mul_assoc _ (powerCost j)]
    exact add_le_add (mul_le_mul hub ih (abs_nonneg _) (by positivity)) le_rfl

noncomputable def curvature (c : Fin D → ℤ) :=
  ∑ i, |(c i : ℝ)| * powerCost i.val

theorem poly_error (c : Fin D → ℤ) {u : ℝ} (hu : |u-X| ≤ 3) :
    |poly c u - poly c X - slope c * (u-X)| ≤ |curvature c| * (u-X)^2 := by
  apply le_trans _ (mul_le_mul_of_nonneg_right (le_abs_self _) (sq_nonneg _))
  unfold poly slope curvature
  rw [sum_mul, sum_mul, ← sum_sub_distrib, ← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  rw [show (c i : ℝ) * u^(i.val+1) - (c i : ℝ) * X^(i.val+1) -
      (c i : ℝ)*(i.val+1 : ℝ)*X^i.val*(u-X) =
      (c i : ℝ)*(u^(i.val+1) - X^(i.val+1) - (i.val+1 : ℝ)*X^i.val*(u-X)) by ring,
    abs_mul, mul_assoc _ (powerCost i.val)]
  exact mul_le_mul_of_nonneg_left (power_error _ hu) (abs_nonneg _)

noncomputable def loss (c : Fin D → ℤ) (r : ℕ) :=
  cost (slope c) r + 2 * (cost (curvature c) r + 2*Real.pi / K r)

theorem loss_small (c : Fin D → ℤ) : Tendsto (loss c) atTop (𝓝 0) := by
  have ht : Tendsto (fun r : ℕ => 2*Real.pi / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  unfold loss
  simpa only [mul_zero, add_zero] using (cost_small (slope c)).add
    (((cost_small (curvature c)).add ht).const_mul 2)

private theorem triangle (a b c : ℂ) : ‖a - c‖ ≤ ‖a - b‖ + ‖b - c‖ := by
  simpa only [dist_eq_norm] using dist_triangle a b c

theorem chosen_error (hb : 2 ≤ B.b) {r n M : ℕ} (hn : n ∈ starts r B.b M) (c : Fin D → ℤ) :
    ‖full B.b c n - tangent r B.b n (slope c) (intercept B.b n c) (jointState r) (path r)‖ ≤
      cost (slope c) r := by
  let u := through (view r (jointState r) (path r)) (singleLabel 0) (cut r B.b n)
  have he : (B.b : ℝ)^n * poly c X -
      (intercept B.b n c + slope c * ((B.b : ℝ)^n * u)) =
      slope c * ((B.b : ℝ)^n * (X-u)) := by unfold intercept; ring
  refine (phase_sub_le _ _).trans ?_
  rw [he, abs_mul, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ)^n)]
  exact (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (scaled_tail B hb hn)
    (abs_nonneg (slope c))) (by positivity : 0 ≤ 2 * Real.pi)).trans_eq (by unfold cost; ring)

theorem resample_error (hb : 2 ≤ B.b) {r n M : ℕ} (hr : 12 ≤ r)
    (hn : n ∈ starts r B.b M) (c : Fin D → ℤ) (a : P r) :
    let y := update (path r) (pivot r (clock B.b n)) a
    ‖tangent r B.b n (slope c) (intercept B.b n c) (jointState r) y -
      jointApprox r B.b n c (jointState r) y‖ ≤ cost (curvature c) r + 2*Real.pi / K r := by
  intro y
  refine (triangle _ (jointActual r B.b n c (jointState r) y) _).trans
    (add_le_add ?_ (jointApprox_error _ _ _ _ _ _))
  rw [norm_sub_rev, jointActual_eq, tangent]
  let u := through (view r (jointState r) y) (singleLabel 0) (cut r B.b n)
  have he : (B.b : ℝ)^n * poly c u -
      (intercept B.b n c + slope c * ((B.b : ℝ)^n * u)) =
      (B.b : ℝ)^n * (poly c u - poly c X - slope c * (u-X)) := by unfold intercept; ring
  refine (phase_sub_le _ _).trans ?_
  rw [he, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ)^n)]
  have hu : |u-X| ≤ 3 := (replaced_tail hn a).trans
    (div_le_self (by norm_num) (one_le_pow₀ (by norm_num)))
  have h := mul_le_mul_of_nonneg_left (poly_error c hu) (by positivity : 0 ≤ (B.b : ℝ)^n)
  rw [mul_left_comm] at h
  have h' := mul_le_mul_of_nonneg_left (scaled_square B hb hr hn a) (abs_nonneg (curvature c))
  exact (mul_le_mul_of_nonneg_left (h.trans h') (by positivity : 0 ≤ 2 * Real.pi)).trans_eq
    (by unfold cost; ring)

theorem residual_bound (hb : 2 ≤ B.b) {r n M : ℕ} (hr : 12 ≤ r)
    (hn : n ∈ starts r B.b M) (c : Fin D → ℤ) :
    ‖full B.b c n - jointReconstructed r B.b n c (jointState r) (path r)‖ ≤
      real_mass B (slope c) r n + loss c r := by
  let j := pivot r (clock B.b n)
  let y := fun a => update (path r) j a
  let f := tangent r B.b n (slope c) (intercept B.b n c) (jointState r)
  let g := jointApprox r B.b n c (jointState r)
  let E := cost (curvature c) r + 2*Real.pi / K r
  have h1 : ‖cavg (fun a => f (y a)) - cavg (fun a => g (y a))‖ ≤ E := by
    rw [cavg, cavg, ← sub_div, ← sum_sub_distrib]
    exact cavg_bound fun a => resample_error B hb hr hn c a
  have h2 : ‖cavg (fun a => f (y a))‖ ≤ real_mass B (slope c) r n :=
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
    exact resample_error B hb hr hn c _
  have h5 : ‖full B.b c n - f (path r)‖ ≤ cost (slope c) r := chosen_error B hb hn c
  rw [jointReconstruct_eq, sub_sub_eq_add_sub, add_sub_right_comm]
  refine (norm_add_le _ _).trans ?_
  change ‖full B.b c n - g (path r)‖ + ‖cavg (fun a => g (y a))‖ ≤
    real_mass B (slope c) r n + (cost (slope c) r + 2 * E)
  linarith [triangle (full B.b c n) (f (path r)) (g (path r))]

end NormalityChecker.Phase89Joint
