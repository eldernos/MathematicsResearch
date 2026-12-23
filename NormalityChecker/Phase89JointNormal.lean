module

public import NormalityChecker.Phase89JointResidual
public import NormalityChecker.Phase76Adversary

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase89Joint
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly

open Phase87Square (real_mass real_mesh_small cost)
open scoped Classical
variable (B : Mesh) {D : ℕ}

/- First prove cancellation with a lower bound on the final derivative.
Amplification then handles small nonzero slopes. Exclude zeros successively
using the conclusions at lower degrees, always with the same jointLabels. -/
theorem all_retained (hb : 2 ≤ B.b) {r M : ℕ} (hr : 20 ≤ K r) (hr' : 12 ≤ r)
    (hb' : B.b ≤ K r) {c : Fin D → ℤ} (hw : D ≤ width r)
    (hc : ∀ i, |c i| ≤ (K r : ℤ)) (hM : M ≤ 6*3^r) :
    ‖∑ n ∈ starts r B.b M, full B.b c n‖ ≤
      (∑ n ∈ B.starts r, real_mass B (slope c) r n) +
        (5 * loss c r + 3 / K r) * (3 : ℝ)^r := by
  let j := M / stride r
  let S := starts r B.b (j*stride r)
  let f := full B.b c
  let g := fun n => jointReconstructed r B.b n c (jointState r) (path r)
  have hsub : S ⊆ B.starts r := fun n hn => ((starts_iff B hb _ _ n).mp hn).2.1
  have hmajor : ∑ n ∈ S, real_mass B (slope c) r n ≤
      ∑ n ∈ B.starts r, real_mass B (slope c) r n := by
    apply sum_le_sum_of_subset_of_nonneg hsub
    intro n _ _
    unfold real_mass blockMean
    split <;> positivity
  have hN : (1 : ℝ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
  have hcard : (S.card : ℝ) ≤ 5 * (3 : ℝ) ^ r :=
    (Nat.cast_le.mpr (card_le_card hsub)).trans ((card_shellStarts_le B.ha hN).trans (by linarith))
  have hdiff : ‖∑ n ∈ S, (f n - g n)‖ ≤
      (∑ n ∈ B.starts r, real_mass B (slope c) r n) + (5*3^r)*loss c r := by
    refine (norm_sum_le _ _).trans ((sum_le_sum fun n hn =>
      residual_bound B hb hr' hn c).trans ?_)
    rw [sum_add_distrib, sum_const, nsmul_eq_mul]
    exact add_le_add hmajor (mul_le_mul_of_nonneg_right hcard (by unfold loss cost; positivity))
  have hsyn : ‖∑ n ∈ S, g n‖ ≤ (3 : ℝ)^r / K r :=
    jointSynthesis hr hb hb' (grid_index hM) hw hc
  have ht := norm_add_le (∑ n ∈ S, (f n - g n)) (∑ n ∈ S, g n)
  rw [sum_sub_distrib, sub_add_cancel] at ht
  rw [sum_sub_distrib] at hdiff
  exact (grid_tail r B.b M f (fun n => (norm_phase _).le)).trans
    ((add_le_add (ht.trans (add_le_add hdiff hsyn)) (small_stride hr)).trans_eq (by ring))

theorem every_prefix (hb : 2 ≤ B.b) (c : Fin D → ℤ) (hs : 1 ≤ |slope c|) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∀ M ∈ Icc (B.start r) (B.start (r + 1)),
      ‖∑ n ∈ Ico (B.start r) M, full B.b c n‖ ≤ ε * (3 : ℝ)^r := by
  have h3 : 0 < ε / 3 := by positivity
  have hk : Tendsto (fun r : ℕ => (3 : ℝ) / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  have ht : Tendsto (fun r => 5 * loss c r + 3 / K r) atTop (𝓝 0) := by
    simpa only [mul_zero, add_zero] using ((loss_small c).const_mul 5).add hk
  have hcoeff : ∀ᶠ r in atTop, ∀ i, |c i| ≤ (K r : ℤ) := by
    apply eventually_all.mpr
    intro i
    filter_upwards [K_tendsto.eventually_ge_atTop (c i).natAbs] with r hr
    rw [← Int.natCast_natAbs]
    exact_mod_cast hr
  filter_upwards [K_tendsto.eventually_ge_atTop 20, K_tendsto.eventually_ge_atTop B.b,
    K_tendsto.eventually_ge_atTop (3*D), hcoeff, eventually_ge_atTop 12,
    real_mesh_small B (slope c) hs h3, discarded_small B h3,
    ht.eventually (gt_mem_nhds h3)] with r hr hb' hw hc hr' ha hD hd M hm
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
  have ht1 : ‖∑ n ∈ S with retained B r n, full B.b c n‖ ≤
      ε / 3 * (3 : ℝ)^r + ε / 3 * (3 : ℝ)^r := by
    unfold S
    rw [he]
    refine (all_retained B hb hr hr' hb' (by unfold width; omega) hc hM').trans ?_
    exact add_le_add ha (mul_le_mul_of_nonneg_right hd.le (by positivity))
  have ht2 : ‖∑ n ∈ S with ¬ retained B r n, full B.b c n‖ ≤ ε / 3 * (3 : ℝ)^r := by
    refine (norm_sum_le _ _).trans ?_
    simpa [full, norm_phase] using hD S hS
  rw [← sum_filter_add_sum_filter_not S (retained B r)]
  exact (norm_add_le _ _).trans ((add_le_add ht1 ht2).trans_eq (by ring))

theorem separated_fourier (hb : 2 ≤ B.b) (c : Fin D → ℤ) (hs : 1 ≤ |slope c|) :
    Tendsto (mean (full B.b c)) atTop (𝓝 0) := by
  unfold mean
  simp only [div_eq_inv_mul]
  apply tendsto_prefix_avg_of_shell_prefix_small B.pos
  intro ε hε
  obtain ⟨r₀, hr₀⟩ := eventually_atTop.1 (every_prefix B hb c hs hε)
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

theorem slope_mul (a : ℤ) (c : Fin D → ℤ) :
    slope (fun i => a * c i) = (a : ℝ) * slope c := by
  simp only [slope, Int.cast_mul, mul_sum, mul_assoc]

theorem poly_mul (a : ℤ) (c : Fin D → ℤ) (u : ℝ) :
    poly (fun i => a * c i) u = (a : ℝ) * poly c u := by
  simp only [poly, Int.cast_mul, mul_sum, mul_assoc]

/-- Amplification shifts the start index by a fixed k. Neither the derivative
nor k enters the algorithm. -/
theorem fourier_of_slope_ne (b : ℕ) (hb : 2 ≤ b) (c : Fin D → ℤ) (h : slope c ≠ 0) :
    Tendsto (mean (full b c)) atTop (𝓝 0) := by
  have hb' : 1 < (b : ℝ) := by exact_mod_cast (show 1 < b by omega)
  obtain ⟨k, hk⟩ := ((tendsto_pow_atTop_atTop_of_one_lt hb').eventually_ge_atTop
    (1/|slope c|)).exists
  let t := fun i => (b : ℤ)^k * c i
  have hs : 1 ≤ |slope t| := by
    unfold t
    rw [slope_mul, Int.cast_pow, Int.cast_natCast, abs_mul,
      abs_of_nonneg (by positivity : 0 ≤ (b : ℝ)^k)]
    exact (div_le_iff₀ (abs_pos.mpr h)).mp hk
  have ht := separated_fourier (radix b hb) hb t hs
  have he : (fun n => full b c (n+k)) = full b t := by
    funext n
    unfold full t
    rw [pow_add, poly_mul, Int.cast_pow, Int.cast_natCast, mul_assoc]
  have hd := shifted_mean_error (full b c) (fun _ => norm_phase _) k
  rw [he] at hd
  change Tendsto (mean (full b t)) atTop (𝓝 0) at ht
  simpa only [sub_zero, sub_sub_cancel] using ht.sub hd

theorem normal_of_slope_ne (b : ℕ) (hb : 2 ≤ b) (c : Fin D → ℤ) (h : slope c ≠ 0) :
    NormalIn b (poly c X) := by
  apply normal_of_fourier hb
  intro a ha
  have hs : slope (fun i => a * c i) ≠ 0 := by
    rw [slope_mul]
    exact mul_ne_zero (by exact_mod_cast ha) h
  have ht := fourier_of_slope_ne b hb _ hs
  unfold full at ht
  simpa only [poly_mul, mul_left_comm (a : ℝ)] using ht

/-- Remove the constant term of the formal derivative. -/
def lowerRow (c : Fin (D+1) → ℤ) (i : Fin D) : ℤ :=
  c i.succ * ((i.val : ℤ) + 1 + 1)

theorem slope_split (c : Fin (D+1) → ℤ) :
    slope c = (c 0 : ℝ) + poly (lowerRow c) X := by
  simp [slope, Fin.sum_univ_succ, poly, lowerRow]

/-- Induction uses only the same X at all degrees. If the lower row is
nonzero it is already normal in base two, so cannot equal an integer. -/
theorem slope_ne (c : Fin D → ℤ) (hc : c ≠ 0) : slope c ≠ 0 := by
  induction D with
  | zero => exact (hc (funext fun i => Fin.elim0 i)).elim
  | succ d ih =>
    rw [slope_split]
    by_cases hl : lowerRow c = 0
    · have h0 : c 0 ≠ 0 := by
        intro h
        apply hc
        funext i
        refine Fin.cases h (fun j => ?_) i
        have hj : c j.succ * ((j.val : ℤ) + 1 + 1) = 0 := congrFun hl j
        exact (mul_eq_zero.mp hj).resolve_right (by omega)
      simp [hl, poly, h0]
    · intro hz
      have hn := normal_of_slope_ne 2 (by decide) _ (ih _ hl)
      have he : ((↑(-(c 0 : ℚ))) : ℝ) = poly (lowerRow c) X := by
        push_cast
        linarith
      apply Phase76Adversary.not_normalIn_rat 2 (-(c 0 : ℚ))
      rw [he]
      exact hn

theorem powers_fourier (b : ℕ) (hb : 2 ≤ b) (c : Fin D → ℤ) (hc : c ≠ 0) :
    Tendsto (mean (fun n => phase ((b : ℝ)^n * ∑ i, (c i : ℝ) * X^(i.val+1))))
      atTop (𝓝 0) :=
  fourier_of_slope_ne b hb c (slope_ne c hc)

theorem powers_normal (b : ℕ) (hb : 2 ≤ b) (c : Fin D → ℤ) (hc : c ≠ 0) :
    NormalIn b (∑ i, (c i : ℝ) * X^(i.val+1)) :=
  normal_of_slope_ne b hb c (slope_ne c hc)

theorem zero_mode (b : ℕ) : Tendsto (mean (full b (0 : Fin D → ℤ))) atTop (𝓝 1) := by
  refine tendsto_const_nhds.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with N hN
  have hN0 : (N : ℂ) ≠ 0 := by exact_mod_cast hN.ne'
  simp [mean, full, poly, phase, hN0]

end NormalityChecker.Phase89Joint
