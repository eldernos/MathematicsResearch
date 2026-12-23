module

public import NormalityChecker.Phase88JointResidual
public import NormalityChecker.Phase76Adversary

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase88Joint
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly

open Phase87Square (real_mass real_mesh_small cost)
open scoped Classical
variable (B : Mesh)

/- First prove cancellation with a lower bound on the final derivative.
Amplification then handles small nonzero slopes. Exclude zeros successively
using the conclusions at lower degrees, always with the same jointLabels. -/
theorem all_retained (hb : 2 ≤ B.b) {r M : ℕ} (hr : 20 ≤ K r) (hr' : 12 ≤ r)
    (hb' : B.b ≤ K r) {c d e : ℤ} (hc : |c| ≤ (K r : ℤ))
    (hd : |d| ≤ (K r : ℤ)) (he : |e| ≤ (K r : ℤ)) (hM : M ≤ 6*3^r) :
    ‖∑ n ∈ starts r B.b M, full B.b c d e n‖ ≤
      (∑ n ∈ B.starts r, real_mass B (slope c d e) r n) +
        (5 * loss c d e r + 3 / K r) * (3 : ℝ)^r := by
  let j := M / stride r
  let S := starts r B.b (j*stride r)
  let f := full B.b c d e
  let g := fun n => jointReconstructed r B.b n c d e (jointState r) (path r)
  have hsub : S ⊆ B.starts r := fun n hn => ((starts_iff B hb _ _ n).mp hn).2.1
  have hmajor : ∑ n ∈ S, real_mass B (slope c d e) r n ≤
      ∑ n ∈ B.starts r, real_mass B (slope c d e) r n := by
    apply sum_le_sum_of_subset_of_nonneg hsub
    intro n _ _
    unfold real_mass blockMean
    split <;> positivity
  have hN : (1 : ℝ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
  have hcard : (S.card : ℝ) ≤ 5 * (3 : ℝ) ^ r :=
    (Nat.cast_le.mpr (card_le_card hsub)).trans ((card_shellStarts_le B.ha hN).trans (by linarith))
  have hdiff : ‖∑ n ∈ S, (f n - g n)‖ ≤
      (∑ n ∈ B.starts r, real_mass B (slope c d e) r n) + (5*3^r)*loss c d e r := by
    refine (norm_sum_le _ _).trans ((sum_le_sum fun n hn =>
      residual_bound B hb hr' hn c d e).trans ?_)
    rw [sum_add_distrib, sum_const, nsmul_eq_mul]
    exact add_le_add hmajor (mul_le_mul_of_nonneg_right hcard (by unfold loss cost; positivity))
  have hsyn : ‖∑ n ∈ S, g n‖ ≤ (3 : ℝ)^r / K r :=
    jointSynthesis hr hb hb' (grid_index hM) hc hd he
  have ht := norm_add_le (∑ n ∈ S, (f n - g n)) (∑ n ∈ S, g n)
  rw [sum_sub_distrib, sub_add_cancel] at ht
  rw [sum_sub_distrib] at hdiff
  exact (grid_tail r B.b M f (fun n => (norm_phase _).le)).trans
    ((add_le_add (ht.trans (add_le_add hdiff hsyn)) (small_stride hr)).trans_eq (by ring))

theorem every_prefix (hb : 2 ≤ B.b) (c d e : ℤ) (hs : 1 ≤ |slope c d e|) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∀ M ∈ Icc (B.start r) (B.start (r + 1)),
      ‖∑ n ∈ Ico (B.start r) M, full B.b c d e n‖ ≤ ε * (3 : ℝ)^r := by
  have h3 : 0 < ε / 3 := by positivity
  have hk : Tendsto (fun r : ℕ => (3 : ℝ) / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  have ht : Tendsto (fun r => 5 * loss c d e r + 3 / K r) atTop (𝓝 0) := by
    simpa only [mul_zero, add_zero] using ((loss_small c d e).const_mul 5).add hk
  filter_upwards [K_tendsto.eventually_ge_atTop 20, K_tendsto.eventually_ge_atTop B.b,
    K_tendsto.eventually_ge_atTop c.natAbs, K_tendsto.eventually_ge_atTop d.natAbs,
    K_tendsto.eventually_ge_atTop e.natAbs, eventually_ge_atTop 12,
    real_mesh_small B (slope c d e) hs h3, discarded_small B h3,
    ht.eventually (gt_mem_nhds h3)] with r hr hb' hf hg hi hr' ha hD hd M hm
  have hM := (mem_Icc.mp hm).2
  have hM' : M ≤ 6*3^r := by
    apply hM.trans
    rw [B.start_le, Mesh.tick, Nat.le_floor_iff (by have := B.pos; positivity)]
    push_cast
    rw [pow_succ]
    nlinarith [mul_le_mul_of_nonneg_right B.ha (by positivity : (0 : ℝ) ≤ 3^r)]
  have he : (Ico (B.start r) M).filter (retained B r) = starts r B.b M := by
    ext n
    rw [starts_iff B hb, mem_filter, mem_Ico, Mesh.starts, shellStarts_eq, mem_Ico]
    change (B.start r ≤ n ∧ n < M) ∧ _ ↔ n < M ∧ (B.start r ≤ n ∧ n < B.start (r+1)) ∧ _
    grind
  let S := Ico (B.start r) M
  have hS : S ⊆ B.starts r := by
    rw [Mesh.starts, shellStarts_eq]
    exact Ico_subset_Ico le_rfl (mem_Icc.mp hm).2
  have ht1 : ‖∑ n ∈ S with retained B r n, full B.b c d e n‖ ≤
      ε / 3 * (3 : ℝ)^r + ε / 3 * (3 : ℝ)^r := by
    unfold S
    rw [he]
    have hcK : |c| ≤ (K r : ℤ) := by
      rw [← Int.natCast_natAbs]
      exact_mod_cast hf
    have hdK : |d| ≤ (K r : ℤ) := by
      rw [← Int.natCast_natAbs]
      exact_mod_cast hg
    have heK : |e| ≤ (K r : ℤ) := by
      rw [← Int.natCast_natAbs]
      exact_mod_cast hi
    refine (all_retained B hb hr hr' hb' hcK hdK heK hM').trans ?_
    exact add_le_add ha (mul_le_mul_of_nonneg_right hd.le (by positivity))
  have ht2 : ‖∑ n ∈ S with ¬ retained B r n, full B.b c d e n‖ ≤ ε / 3 * (3 : ℝ)^r := by
    refine (norm_sum_le _ _).trans ?_
    simpa [full, norm_phase] using hD S hS
  rw [← sum_filter_add_sum_filter_not S (retained B r)]
  exact (norm_add_le _ _).trans ((add_le_add ht1 ht2).trans_eq (by ring))

theorem separated_fourier (hb : 2 ≤ B.b) (c d e : ℤ) (hs : 1 ≤ |slope c d e|) :
    Tendsto (mean (full B.b c d e)) atTop (𝓝 0) := by
  unfold mean
  simp only [div_eq_inv_mul]
  apply tendsto_prefix_avg_of_shell_prefix_small B.pos
  intro ε hε
  obtain ⟨r₀, hr₀⟩ := eventually_atTop.1 (every_prefix B hb c d e hs hε)
  refine ⟨r₀, fun r hr t ht => ?_⟩
  have hmono : B.start r ≤ B.start (r + 1) :=
    B.start_le.mpr ((Nat.pow_le_pow_right (by decide : 0 < 3) (Nat.le_succ r)).trans
      (B.start_le.mp le_rfl))
  change t ≤ B.start (r + 1) - B.start r at ht
  let M := B.start r + t
  have hM : M ∈ Icc (B.start r) (B.start (r + 1)) := mem_Icc.mpr (by unfold M; omega)
  have hP := hr₀ r hr M hM
  unfold M at hP
  rw [sum_Ico_eq_sum_range, Nat.add_sub_cancel_left] at hP
  exact hP

/-- Linear rows are already separated. No irrationality premise is used. -/
theorem linear_fourier (b : ℕ) (hb : 2 ≤ b) (c : ℤ) (hc : c ≠ 0) :
    Tendsto (mean (full b c 0 0)) atTop (𝓝 0) := by
  apply separated_fourier (radix b hb) hb
  simp only [slope, Int.cast_zero, mul_zero, zero_mul, add_zero]
  exact_mod_cast Int.one_le_abs hc

theorem linear_normal (b : ℕ) (hb : 2 ≤ b) : NormalIn b X := by
  apply normal_of_fourier hb
  intro c hc
  have he : full b c 0 0 = fun n => phase (c * ((b : ℝ)^n * X)) := by
    funext n
    unfold full
    push_cast
    ring_nf
  rw [← he]
  exact linear_fourier b hb c hc

theorem X_irrational : Irrational X := by
  rintro ⟨q, hq⟩
  exact Phase76Adversary.not_normalIn_rat 2 q (hq.symm ▸ linear_normal 2 (by decide))

theorem slope_ne (c d : ℤ) (h : c ≠ 0 ∨ d ≠ 0) : slope c d 0 ≠ 0 := by
  by_cases hd : d = 0
  · simpa [slope, hd] using h.resolve_right (not_not.mpr hd)
  intro hz
  simp only [slope, Int.cast_zero, mul_zero, zero_mul, add_zero] at hz
  apply X_irrational
  refine ⟨-(c : ℚ) / (2 * d), ?_⟩
  push_cast
  rw [div_eq_iff (by exact mul_ne_zero (by norm_num) (by exact_mod_cast hd))]
  linarith

/-- Separation of lower-cut derivatives is uniform over the retained starts
and bases, for each fixed quadratic row. -/
theorem lower_separated (c d : ℤ) (h : c ≠ 0 ∨ d ≠ 0) :
    ∀ᶠ r : ℕ in atTop, ∀ b M n, n ∈ starts r b M →
      |slope c d 0| / 2 ≤ |(c : ℝ) + 2 * d * headSum r b n| := by
  have hp := half_pos (abs_pos.mpr (slope_ne c d h))
  have ht : Tendsto (fun r : ℕ => |2 * (d : ℝ)| / 3^r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_pow_atTop_atTop_of_one_lt (by norm_num))
  filter_upwards [ht.eventually (gt_mem_nhds hp)] with r hr b M n hn
  have hl : r ≤ Phase87Square.lower r b n :=
    (Nat.lt_pow_self (by norm_num : 1 < 3)).le.trans (Phase87Square.cuts hn).1
  have hd : |X - headSum r b n| ≤ 1 / 3^r := Phase87Square.tail_coarse jointLabels hl
  have he : slope c d 0 - ((c : ℝ) + 2*d*headSum r b n) =
      2 * (d : ℝ) * (X - headSum r b n) := by unfold slope; push_cast; ring
  have hz := abs_sub_abs_le_abs_sub (slope c d 0) ((c : ℝ) + 2*d*headSum r b n)
  rw [he, abs_mul] at hz
  have hw := mul_le_mul_of_nonneg_left hd (abs_nonneg (2 * (d : ℝ)))
  rw [← mul_div_assoc, mul_one] at hw
  change |2 * (d : ℝ)| / 3^r < |slope c d 0| / 2 at hr
  linarith [le_abs_self (|slope c d 0| - |(c : ℝ) + 2*d*headSum r b n|)]

-- The two boundary sums, as in Dilation.shifted_mean_error.
private lemma shifted_mean_error (f : ℕ → ℂ) (hb : ∀ n, ‖f n‖=1) (l : ℕ) :
    Tendsto (fun N => mean (fun n => f (n+l)) N - mean f N) atTop (𝓝 0) := by
  have he (N : ℕ) : (∑ n ∈ range N, f (n+l)) - ∑ n ∈ range N, f n =
      (∑ i ∈ range l, f (N+i)) - ∑ i ∈ range l, f i := by
    have H := congrArg (fun t : ℕ => ∑ i ∈ range t, f i) (Nat.add_comm N l)
    simp only [sum_range_add] at H
    simpa only [add_comm _ l] using (show (∑ n ∈ range N, f (l+n)) - ∑ n ∈ range N, f n =
      (∑ i ∈ range l, f (N+i)) - ∑ i ∈ range l, f i by linear_combination -H)
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  apply squeeze_zero (fun _ => norm_nonneg _) _ (tendsto_const_div_atTop_nhds_zero_nat (2*(l:ℝ)))
  intro N; rw [mean,mean, ← sub_div,he,norm_div,Complex.norm_natCast]
  apply div_le_div_of_nonneg_right _ (by positivity)
  apply (norm_sub_le _ _).trans
  have h₁ := norm_sum_le (range l) (fun i => f (N+i))
  have h₂ := norm_sum_le (range l) f
  simp only [hb,sum_const,card_range,nsmul_eq_mul,mul_one] at h₁ h₂
  linarith

/-- A single shift works throughout a separated stratum, including negative slopes. -/
theorem amplify (b : ℕ) (hb : 2 ≤ b) {δ : ℝ} (hδ : 0 < δ) :
    ∃ k : ℕ, ∀ c d e : ℤ, δ ≤ |slope c d e| →
      1 ≤ |slope ((b : ℤ)^k * c) ((b : ℤ)^k * d) ((b : ℤ)^k * e)| := by
  have hb' : 1 < (b : ℝ) := by exact_mod_cast (show 1 < b by omega)
  obtain ⟨k, hk⟩ := ((tendsto_pow_atTop_atTop_of_one_lt hb').eventually_ge_atTop (1/δ)).exists
  refine ⟨k, fun c d e hs => ?_⟩
  have he : slope ((b : ℤ)^k * c) ((b : ℤ)^k * d) ((b : ℤ)^k * e) = (b : ℝ)^k * slope c d e := by
    unfold slope
    push_cast
    ring
  rw [he, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (b : ℝ)^k)]
  exact ((div_le_iff₀ hδ).mp hk).trans (mul_le_mul_of_nonneg_left hs (by positivity))

/-- Multiplication of all coefficients by a power of the base just skips a
fixed prefix. The rational program needs neither a slope nor a shift oracle. -/
theorem fourier_of_slope_ne (b : ℕ) (hb : 2 ≤ b) (c d e : ℤ) (h : slope c d e ≠ 0) :
    Tendsto (mean (full b c d e)) atTop (𝓝 0) := by
  obtain ⟨k, hk⟩ := amplify b hb (abs_pos.mpr h)
  have ht := separated_fourier (radix b hb) hb _ _ _ (hk c d e le_rfl)
  have he : (fun n => full b c d e (n+k)) = full b ((b : ℤ)^k*c) ((b : ℤ)^k*d) ((b : ℤ)^k*e) := by
    funext n
    unfold full
    rw [pow_add]
    push_cast
    ring_nf
  have hd := shifted_mean_error (full b c d e) (fun _ => norm_phase _) k
  rw [he] at hd
  change Tendsto (mean (full b _ _ _)) atTop (𝓝 0) at ht
  simpa only [sub_zero, sub_sub_cancel] using ht.sub hd

/-- All signed mixed characters of the pair, including both axes. -/
theorem joint_fourier (b : ℕ) (hb : 2 ≤ b) (c d : ℤ) (h : c ≠ 0 ∨ d ≠ 0) :
    Tendsto (mean (fun n => phase ((b : ℝ)^n * ((c : ℝ)*X + (d : ℝ)*X^2)))) atTop (𝓝 0) := by
  have ht := fourier_of_slope_ne b hb c d 0 (slope_ne c d h)
  unfold full at ht
  simpa only [Int.cast_zero, zero_mul, add_zero] using ht

theorem zero_pair (b : ℕ) : Tendsto (mean (full b 0 0 0)) atTop (𝓝 1) := by
  refine tendsto_const_nhds.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with N hN
  have hN0 : (N : ℂ) ≠ 0 := by exact_mod_cast hN.ne'
  simp [mean, full, phase, hN0]

theorem square_normal (b : ℕ) (hb : 2 ≤ b) : NormalIn b (X^2) := by
  apply normal_of_fourier hb
  intro d hd
  simpa only [Int.cast_zero, zero_mul, zero_add, mul_left_comm (d : ℝ)]
    using joint_fourier b hb 0 d (Or.inr hd)

/-- Integer linear combinations of the two coordinates exclude quadratic
relations with rational constant term. -/
theorem quadratic_normal (b : ℕ) (hb : 2 ≤ b) (c d : ℤ) (h : c ≠ 0 ∨ d ≠ 0) :
    NormalIn b ((c : ℝ)*X + (d : ℝ)*X^2) := by
  apply normal_of_fourier hb
  intro a ha
  have hn : a*c ≠ 0 ∨ a*d ≠ 0 := h.imp (mul_ne_zero ha) (mul_ne_zero ha)
  have ht := joint_fourier b hb _ _ hn
  push_cast at ht
  convert ht using 2
  funext n
  ring_nf

theorem quadratic_irrational (c d : ℤ) (h : c ≠ 0 ∨ d ≠ 0) :
    Irrational ((c : ℝ)*X + (d : ℝ)*X^2) := by
  rintro ⟨q, hq⟩
  exact Phase76Adversary.not_normalIn_rat 2 q
    (hq.symm ▸ quadratic_normal 2 (by decide) c d h)

/-- Irrationality of X alone would not rule out this quadratic root. -/
theorem cubic_slope_ne (c d e : ℤ) (h : c ≠ 0 ∨ d ≠ 0 ∨ e ≠ 0) :
    slope c d e ≠ 0 := by
  by_cases he : e = 0
  · subst e
    exact slope_ne c d (by simpa using h)
  intro hz
  unfold slope at hz
  apply quadratic_irrational (2*d) (3*e) (Or.inr (mul_ne_zero (by decide) he))
  refine ⟨-(c : ℚ), ?_⟩
  push_cast
  linarith

theorem triple_fourier (b : ℕ) (hb : 2 ≤ b) (c d e : ℤ) (h : c ≠ 0 ∨ d ≠ 0 ∨ e ≠ 0) :
    Tendsto (mean (fun n => phase ((b : ℝ)^n * ((c : ℝ)*X + (d : ℝ)*X^2 + (e : ℝ)*X^3))))
      atTop (𝓝 0) :=
  fourier_of_slope_ne b hb c d e (cubic_slope_ne c d e h)

theorem cubic_normal (b : ℕ) (hb : 2 ≤ b) (c d e : ℤ) (h : c ≠ 0 ∨ d ≠ 0 ∨ e ≠ 0) :
    NormalIn b ((c : ℝ)*X + (d : ℝ)*X^2 + (e : ℝ)*X^3) := by
  apply normal_of_fourier hb
  intro a ha
  have hn : a*c ≠ 0 ∨ a*d ≠ 0 ∨ a*e ≠ 0 :=
    h.imp (mul_ne_zero ha) (Or.imp (mul_ne_zero ha) (mul_ne_zero ha))
  have ht := triple_fourier b hb _ _ _ hn
  push_cast at ht
  convert ht using 2
  funext n
  ring_nf

theorem cube_normal (b : ℕ) (hb : 2 ≤ b) : NormalIn b (X^3) := by
  simpa using cubic_normal b hb 0 0 1 (by decide)

end NormalityChecker.Phase88Joint
