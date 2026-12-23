module

public import NormalityChecker.Phase87SquareResidual

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase87Square
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly

open scoped Classical
variable (B : Mesh)

theorem all_retained (hb : 2 ≤ B.b) {r M : ℕ} (hr : 20 ≤ K r) (hr' : 12 ≤ r)
    (hb' : B.b ≤ K r) {h : ℤ} (hh : |h| ≤ (K r : ℤ)) (hM : M ≤ 6*3^r) :
    ‖∑ n ∈ starts r B.b M, full B.b h n‖ ≤
      (∑ n ∈ B.starts r, real_mass B (slope h) r n) +
        (5 * loss h r + 3 / K r) * (3 : ℝ)^r := by
  let j := M / stride r
  let S := starts r B.b (j*stride r)
  let f := full B.b h
  let g := fun n => sqReconstructed r B.b n h (sqState r) (path r)
  have hsub : S ⊆ B.starts r := fun n hn => ((starts_iff B hb _ _ n).mp hn).2.1
  have hmajor : ∑ n ∈ S, real_mass B (slope h) r n ≤
      ∑ n ∈ B.starts r, real_mass B (slope h) r n := by
    apply sum_le_sum_of_subset_of_nonneg hsub
    intro n _ _
    unfold real_mass blockMean
    split <;> positivity
  have hN : (1 : ℝ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
  have hcard : (S.card : ℝ) ≤ 5 * (3 : ℝ) ^ r :=
    (Nat.cast_le.mpr (card_le_card hsub)).trans ((card_shellStarts_le B.ha hN).trans (by linarith))
  have hdiff : ‖∑ n ∈ S, (f n - g n)‖ ≤
      (∑ n ∈ B.starts r, real_mass B (slope h) r n) + (5*3^r)*loss h r := by
    refine (norm_sum_le _ _).trans ((sum_le_sum fun n hn =>
      residual_bound B hb hr' hn h).trans ?_)
    rw [sum_add_distrib, sum_const, nsmul_eq_mul]
    exact add_le_add hmajor (mul_le_mul_of_nonneg_right hcard (by unfold loss cost; positivity))
  have hsyn : ‖∑ n ∈ S, g n‖ ≤ (3 : ℝ)^r / K r :=
    sqSynthesis hr hb hb' (grid_index hM) hh
  have ht := norm_add_le (∑ n ∈ S, (f n - g n)) (∑ n ∈ S, g n)
  rw [sum_sub_distrib, sub_add_cancel] at ht
  rw [sum_sub_distrib] at hdiff
  exact (grid_tail r B.b M f (fun n => (norm_phase _).le)).trans
    ((add_le_add (ht.trans (add_le_add hdiff hsyn)) (small_stride hr)).trans_eq (by ring))

theorem every_prefix (hb : 2 ≤ B.b) (h : ℤ) (hh : h ≠ 0) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∀ M ∈ Icc (B.start r) (B.start (r + 1)),
      ‖∑ n ∈ Ico (B.start r) M, full B.b h n‖ ≤ ε * (3 : ℝ)^r := by
  have h3 : 0 < ε / 3 := by positivity
  have hk : Tendsto (fun r : ℕ => (3 : ℝ) / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  have ht : Tendsto (fun r => 5 * loss h r + 3 / K r) atTop (𝓝 0) := by
    simpa only [mul_zero, add_zero] using ((loss_small h).const_mul 5).add hk
  filter_upwards [K_tendsto.eventually_ge_atTop 20, K_tendsto.eventually_ge_atTop B.b,
    K_tendsto.eventually_ge_atTop h.natAbs, eventually_ge_atTop 12,
    real_mesh_small B (slope h) (separated h hh) h3, discarded_small B h3,
    ht.eventually (gt_mem_nhds h3)] with r hr hb' hf hr' ha hD hd M hm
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
  have ht1 : ‖∑ n ∈ S with retained B r n, full B.b h n‖ ≤
      ε / 3 * (3 : ℝ)^r + ε / 3 * (3 : ℝ)^r := by
    unfold S
    rw [he]
    have hhK : |h| ≤ (K r : ℤ) := by
      rw [← Int.natCast_natAbs]
      exact_mod_cast hf
    refine (all_retained B hb hr hr' hb' hhK hM').trans ?_
    exact add_le_add ha (mul_le_mul_of_nonneg_right hd.le (by positivity))
  have ht2 : ‖∑ n ∈ S with ¬ retained B r n, full B.b h n‖ ≤ ε / 3 * (3 : ℝ)^r := by
    refine (norm_sum_le _ _).trans ?_
    simpa [full, norm_phase] using hD S hS
  rw [← sum_filter_add_sum_filter_not S (retained B r)]
  exact (norm_add_le _ _).trans ((add_le_add ht1 ht2).trans_eq (by ring))

theorem square_fourier (hb : 2 ≤ B.b) (h : ℤ) (hh : h ≠ 0) :
    Tendsto (mean (full B.b h)) atTop (𝓝 0) := by
  unfold mean
  simp only [div_eq_inv_mul]
  apply tendsto_prefix_avg_of_shell_prefix_small B.pos
  intro ε hε
  obtain ⟨r₀, hr₀⟩ := eventually_atTop.1 (every_prefix B hb h hh hε)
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

/-- One terminating selector, every integer base. -/
theorem square_normal (b : ℕ) (hb : 2 ≤ b) :
    NormalIn b ((value sqLabels (singleLabel 0)) ^ 2) :=
  normal_of_fourier hb _ (square_fourier (radix b hb) hb)

theorem ternary_square : NormalIn 3 ((value sqLabels (singleLabel 0)) ^ 2) :=
  square_normal 3 (by decide)

end NormalityChecker.Phase87Square
