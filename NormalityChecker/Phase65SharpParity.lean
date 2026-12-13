module

public import NormalityChecker.Phase64ParityThreshold
public import Mathlib.Analysis.Normed.Group.FunctionSeries
public import Mathlib.Analysis.SpecialFunctions.Log.Base
public import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
public import Mathlib.Analysis.Calculus.Deriv.Slope
public import Mathlib.MeasureTheory.Measure.Stieltjes
public import Mathlib.MeasureTheory.Measure.Typeclasses.NoAtoms
public import Mathlib.Topology.MetricSpace.Contracting
public import Mathlib.Topology.ContinuousMap.Compact

/-! # Sharp excess discrepancy above the parity threshold -/

@[expose] public section

open Filter Set MeasureTheory
open scoped Topology BigOperators NNReal

namespace NormalityChecker.Phase65SharpParity

open NormalityChecker.Phase64ParityThreshold

/-- The sum of the clipped reciprocal powers, starting at exponent two. -/
noncomputable def S (b t : ℝ) : ℝ := ∑' n : ℕ, min (b⁻¹ ^ (n + 2)) t

/-- The comparison function obtained from the aggregate tail recurrence. -/
noncomputable def Phi (b : ℝ) (m : ℕ) (t : ℝ) : ℝ :=
  b * ((m : ℝ) - 1) * t + b * m * S b t

/-- The comparison function for the Appendix D measures. -/
noncomputable def Psi (b : ℝ) (m : ℕ) (t : ℝ) : ℝ := b * m * S b t - b * t

/-- The comparison function obtained from the individual branch slacks. -/
noncomputable def PhiTilde (b : ℝ) (m : ℕ) (t : ℝ) : ℝ :=
  b * ((m : ℝ) - 1) * t + (b + m - 1) * S b (b * m * t / (b + m - 1))

private theorem inv_pos_of_base {b : ℝ} (hb : 1 < b) : 0 < b⁻¹ := by positivity

private theorem inv_lt_one_of_base {b : ℝ} (hb : 1 < b) : b⁻¹ < 1 := inv_lt_one_of_one_lt₀ hb

private theorem summable_powers {b : ℝ} (hb : 1 < b) (k : ℕ) :
    Summable (fun n : ℕ => b⁻¹ ^ (n + k)) := by
  simp only [pow_add]
  exact (summable_geometric_of_lt_one (inv_pos_of_base hb).le (inv_lt_one_of_base hb)).mul_right _

private theorem summable_min {b t : ℝ} (hb : 1 < b) (ht : 0 ≤ t) :
    Summable (fun n : ℕ => min (b⁻¹ ^ (n + 2)) t) :=
  Summable.of_nonneg_of_le (fun _ => le_min (by positivity) ht) (fun _ => min_le_left _ _)
    (summable_powers hb 2)

private theorem tsum_powers {b : ℝ} (hb : 1 < b) (k : ℕ) :
    (∑' n : ℕ, b⁻¹ ^ (n + k)) = b⁻¹ ^ k / (1 - b⁻¹) := by
  simp_rw [pow_add, tsum_mul_right,
    tsum_geometric_of_lt_one (inv_pos_of_base hb).le (inv_lt_one_of_base hb)]
  ring

private theorem invpow_antitone {b : ℝ} (hb : 1 < b) : Antitone (fun n : ℕ => b⁻¹ ^ n) :=
  pow_right_anti₀ (inv_pos_of_base hb).le (inv_lt_one_of_base hb).le

private theorem tendsto_invpow {b : ℝ} (hb : 1 < b) :
    Tendsto (fun n : ℕ => b⁻¹ ^ n) atTop (𝓝 0) :=
  tendsto_pow_atTop_nhds_zero_of_lt_one (inv_pos_of_base hb).le (inv_lt_one_of_base hb)

@[simp] theorem S_zero {b : ℝ} (hb : 1 < b) : S b 0 = 0 := by
  unfold S
  simp only [min_eq_right (pow_nonneg (inv_pos_of_base hb).le _), tsum_zero]

theorem S_monotoneOn {b : ℝ} (hb : 1 < b) : MonotoneOn (S b) (Ici 0) := by
  intro x hx y hy hxy
  exact (summable_min hb hx).tsum_le_tsum (fun _ => min_le_min_left _ hxy) (summable_min hb hy)

theorem S_continuousOn {b : ℝ} (hb : 1 < b) : ContinuousOn (S b) (Ici 0) :=
  continuousOn_tsum (fun _ => (continuous_const.min continuous_id).continuousOn)
    (summable_powers hb 2) fun n t ht => by
      rw [Real.norm_eq_abs, abs_of_nonneg (le_min (by positivity) ht)]
      exact min_le_left _ _

theorem S_eq_partial {b t : ℝ} (hb : 1 < b) (N : ℕ) (hN : b⁻¹ ^ (N + 2) ≤ t) :
    S b t = (∑ n ∈ Finset.range N, min (b⁻¹ ^ (n + 2)) t) +
      1 / (b ^ (N + 1) * (b - 1)) := by
  have hb0 : b ≠ 0 := by positivity
  have hb1 : b - 1 ≠ 0 := by linarith
  have ht : 0 ≤ t := le_trans (by positivity) hN
  unfold S
  rw [← (summable_min hb ht).sum_add_tsum_nat_add N]
  congr 1
  calc
    (∑' n : ℕ, min (b⁻¹ ^ (n + N + 2)) t) = ∑' n : ℕ, b⁻¹ ^ (n + (N + 2)) := by
      refine tsum_congr fun n => ?_
      rw [min_eq_left ((invpow_antitone hb (show N + 2 ≤ n + N + 2 by omega)).trans hN)]
      rw [Nat.add_assoc]
    _ = _ := by
      rw [tsum_powers hb, pow_succ _ (N + 1), inv_pow]
      field_simp

theorem S_eq_linear {b t : ℝ} (hb : 1 < b) (K : ℕ)
    (hl : b⁻¹ ^ (K + 2) ≤ t) (hu : t ≤ b⁻¹ ^ (K + 1)) :
    S b t = K * t + 1 / (b ^ (K + 1) * (b - 1)) := by
  rw [S_eq_partial hb K hl]
  congr 1
  calc
    _ = ∑ _n ∈ Finset.range K, t :=
      Finset.sum_congr rfl fun n hn =>
        min_eq_right (hu.trans (invpow_antitone hb (by have := Finset.mem_range.mp hn; omega)))
    _ = _ := by simp

theorem Phi_eq_linear {b t : ℝ} {m : ℕ} (hb : 1 < b) (K : ℕ)
    (hl : b⁻¹ ^ (K + 2) ≤ t) (hu : t ≤ b⁻¹ ^ (K + 1)) :
    Phi b m t = (b * ((m : ℝ) - 1) + b * m * K) * t +
      b * m / (b ^ (K + 1) * (b - 1)) := by
  rw [Phi, S_eq_linear hb K hl hu]
  ring

theorem Psi_eq_linear {b t : ℝ} {m : ℕ} (hb : 1 < b) (K : ℕ)
    (hl : b⁻¹ ^ (K + 2) ≤ t) (hu : t ≤ b⁻¹ ^ (K + 1)) :
    Psi b m t = (b * m * K - b) * t + b * m / (b ^ (K + 1) * (b - 1)) := by
  rw [Psi, S_eq_linear hb K hl hu]
  ring

theorem Phi_continuousOn {b : ℝ} (hb : 1 < b) (m : ℕ) : ContinuousOn (Phi b m) (Ici 0) :=
  (continuous_const.mul continuous_id).continuousOn.add
    (continuousOn_const.mul (S_continuousOn hb))

theorem Psi_continuousOn {b : ℝ} (hb : 1 < b) (m : ℕ) : ContinuousOn (Psi b m) (Ici 0) :=
  (continuousOn_const.mul (S_continuousOn hb)).sub
    (continuous_const.mul continuous_id).continuousOn

private theorem comparison_strictMono {b a c k : ℝ} (hb : 1 < b) (ha : 0 < a)
    (hc : 0 ≤ c) (hk : 0 ≤ k) :
    StrictMonoOn (fun t => a * t + c * S b (k * t)) (Ici 0) := by
  intro x hx y hy hxy
  exact add_lt_add_of_lt_of_le (mul_lt_mul_of_pos_left hxy ha)
    (mul_le_mul_of_nonneg_left
      (S_monotoneOn hb (mul_nonneg hk hx) (mul_nonneg hk hy)
        (mul_le_mul_of_nonneg_left hxy.le hk)) hc)

theorem Phi_strictMonoOn {b : ℝ} {m : ℕ} (hb : 1 < b) (hm : 2 ≤ m) :
    StrictMonoOn (Phi b m) (Ici 0) := by
  have hM : (2 : ℝ) ≤ m := by exact_mod_cast hm
  unfold Phi
  simpa only [one_mul] using comparison_strictMono (k := 1) hb
    (mul_pos (by linarith : 0 < b) (by linarith : 0 < (m : ℝ) - 1)) (show 0 ≤ b * m by positivity) zero_le_one

theorem PhiTilde_strictMonoOn {b : ℝ} {m : ℕ} (hb : 1 < b) (hm : 2 ≤ m) :
    StrictMonoOn (PhiTilde b m) (Ici 0) := by
  have hM : (2 : ℝ) ≤ m := by exact_mod_cast hm
  have hcoef : 0 < b + (m : ℝ) - 1 := by linarith
  unfold PhiTilde
  simpa only [div_mul_eq_mul_div] using
    comparison_strictMono (b := b) (a := b * ((m : ℝ) - 1)) (c := b + m - 1)
      (k := b * m / (b + m - 1)) hb (mul_pos (by linarith) (by linarith)) hcoef.le (by positivity)

private theorem S_incr {b x y : ℝ} (hb : 1 < b) (hx : 0 ≤ x) (hy : y ≤ b⁻¹ ^ 2)
    (hxy : x ≤ y) : y - x ≤ S b y - S b x := by
  have hy0 := hx.trans hxy
  rw [S, S, ← (summable_min hb hy0).sum_add_tsum_nat_add 1,
    ← (summable_min hb hx).sum_add_tsum_nat_add 1, Finset.sum_range_one,
    Finset.sum_range_one, min_eq_right hy, min_eq_right (hxy.trans hy)]
  have h := ((summable_min hb hx).comp_injective (fun (i j : ℕ) h => by dsimp at h; omega :
    Function.Injective (fun n => n + 1))).tsum_le_tsum
      (fun n => min_le_min_left (b⁻¹ ^ (n + 1 + 2)) hxy)
      ((summable_min hb hy0).comp_injective (fun (i j : ℕ) h => by dsimp at h; omega :
        Function.Injective (fun n => n + 1)))
  linarith

/-- The first reciprocal-power term already forces strict increase up to the plateau. -/
theorem S_strictMonoOn {b : ℝ} (hb : 1 < b) : StrictMonoOn (S b) (Icc 0 (b⁻¹ ^ 2)) := by
  intro x hx y hy hxy
  linarith [S_incr hb hx.1 hy.2 hxy.le]

theorem Psi_strictMonoOn {b : ℝ} {m : ℕ} (hb : 1 < b) (hm : 2 ≤ m) :
    StrictMonoOn (Psi b m) (Icc 0 (b⁻¹ ^ 2)) := by
  intro x hx y hy hxy
  have hM : (2 : ℝ) ≤ m := by exact_mod_cast hm
  have h := mul_le_mul_of_nonneg_left (S_incr hb hx.1 hy.2 hxy.le)
    (show 0 ≤ b * m by positivity)
  have h' := mul_pos (mul_pos (by linarith : 0 < b) (by linarith : 0 < (m : ℝ) - 1)) (sub_pos.mpr hxy)
  unfold Psi
  linarith

theorem Psi_top {m : ℕ} (hm : 2 ≤ m) :
    Psi (2 * (m : ℝ)) m ((2 * (m : ℝ))⁻¹ ^ 2) =
      (2 * (m : ℝ) ^ 2 - 2 * m + 1) / (2 * m * (2 * m - 1)) := by
  have hM : (2 : ℝ) ≤ m := by exact_mod_cast hm
  rw [Psi, S_eq_partial (show 1 < 2 * (m : ℝ) by linarith) 0 le_rfl]
  simp only [Finset.range_zero, Finset.sum_empty, zero_add, pow_one]
  have h1 : (2 * (m : ℝ) - 1) ≠ 0 := by linarith
  have h2 : (m : ℝ) ≠ 0 := by linarith
  field_simp
  ring

private theorem partial_eq_Icc (b t : ℝ) (N : ℕ) :
    (∑ n ∈ Finset.range N, min (b⁻¹ ^ (n + 2)) t) =
      ∑ n ∈ Finset.Icc 1 N, min (1 / b ^ (n + 1)) t := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ, Finset.sum_Icc_succ_top (by omega), ih, inv_pow, one_div]

/-- Above the threshold, every admissible discrepancy bound has positive excess and obeys
the infinite-series lower bound. -/
theorem excess_pos_and_lower {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m)
    (μ : Measure ℝ) [IsFiniteMeasure μ] (hT : MeasurePreserving (Tb b) μ μ)
    (hunit : μ (Ico 0 1) = 1) {δ η : ℝ} (hδ0 : 0 < δ)
    (hδ : parityContrast b μ = P_crit m + δ)
    (hD : HasDiscrepancyBound μ (parityContrast b μ / b + η)) :
    0 < η ∧ δ ≤ Phi b m η := by
  have hm1 : 1 ≤ m := by omega
  have hb1 : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hM : (2 : ℝ) ≤ m := by exact_mod_cast hm
  have hfinite := beyond_threshold_excess_lower hb hm1 μ hT hunit
    (by simpa only [P_crit_eq hb hm1] using hδ) hD
  have hη : 0 < η := by
    by_contra! hn
    obtain ⟨N, hN⟩ := exists_pow_lt_of_lt_one
      (show 0 < δ * ((b : ℝ) - 1) / ((b : ℝ) * m) by positivity)
      (inv_lt_one_of_base hb1)
    have hlt := lt_of_le_of_lt (invpow_antitone hb1 (show N ≤ N + 1 by omega)) hN
    dsimp at hlt
    rw [inv_pow, ← one_div, lt_div_iff₀ (show 0 < (b : ℝ) * m by positivity)] at hlt
    have htail : (b : ℝ) * m * (1 / ((b : ℝ) ^ (N + 1) * (b - 1))) < δ := by
      rw [← div_div, ← mul_div_assoc, div_lt_iff₀ (by linarith : (0 : ℝ) < b - 1)]
      rwa [mul_comm]
    have hs : (∑ n ∈ Finset.Icc 1 N, min (1 / (b : ℝ) ^ (n + 1)) η) ≤ 0 :=
      Finset.sum_nonpos fun _ _ => (min_le_right _ _).trans hn
    have hlin := mul_nonpos_of_nonneg_of_nonpos
      (mul_nonneg (by positivity : (0 : ℝ) ≤ b) (by linarith : 0 ≤ (m : ℝ) - 1)) hn
    have hts := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ (b : ℝ) * m by positivity) hs
    linarith [hfinite N]
  refine ⟨hη, ?_⟩
  obtain ⟨N, hN⟩ := exists_pow_lt_of_lt_one hη (inv_lt_one_of_base hb1)
  rw [Phi, S_eq_partial hb1 N ((invpow_antitone hb1 (show N ≤ N + 2 by omega)).trans hN.le),
    partial_eq_Icc]
  exact hfinite N

private theorem S_shift {b y : ℝ} (hb : 1 < b) (hy : 0 ≤ y) :
    S b y - y = S b (b * y) / b - max (y - b⁻¹ ^ 2) 0 := by
  have hb0 : 0 < b := by linarith
  have hterm (n : ℕ) : min (b⁻¹ ^ (n + 2)) (b * y) =
      b * min (b⁻¹ ^ (n + 1 + 2)) y := by
    rw [mul_min_of_nonneg _ _ hb0.le]
    congr 1
    rw [show n + 1 + 2 = n + 2 + 1 by omega, pow_succ b⁻¹ (n + 2)]
    rw [← mul_assoc, mul_comm b (b⁻¹ ^ (n + 2)), mul_assoc, mul_inv_cancel₀ hb0.ne', mul_one]
  have h : S b (b * y) = b * (S b y - min (b⁻¹ ^ 2) y) := by
    unfold S
    rw [← (summable_min hb hy).sum_add_tsum_nat_add 1, Finset.sum_range_one]
    simp only [Nat.zero_add, add_sub_cancel_left]
    rw [← tsum_mul_left]
    exact tsum_congr hterm
  rw [h, mul_div_cancel_left₀ _ hb0.ne', max_sub_zero_eq, min_comm y]
  ring

private theorem clip_tail_sum {b s : ℝ} (hb : 1 < b) (hs : 0 ≤ s) :
    (∑' n : ℕ, max (b⁻¹ ^ (n + 2) - s) 0) = 1 / (b * (b - 1)) - S b s := by
  simp_rw [max_sub_zero_eq]
  rw [(summable_powers hb 2).tsum_sub (summable_min hb hs), tsum_powers hb, S]
  have h1 : b - 1 ≠ 0 := by linarith
  field_simp

private theorem tail_chain_forcing {b : ℝ} (hb : 1 < b) {M F : ℝ → ℝ}
    (hM : ∀ u, 0 ≤ M u)
    (hrec : ∀ u ∈ Icc (0 : ℝ) 1, F (u / b) + M (u / b) ≤ M u)
    (hs : Summable (fun n : ℕ => F (b⁻¹ ^ (n + 2)))) :
    (∑' n : ℕ, F (b⁻¹ ^ (n + 2))) ≤ M (1 / b) := by
  have hpow (N : ℕ) : b⁻¹ ^ (N + 1) ∈ Icc (0 : ℝ) 1 :=
    ⟨by positivity, pow_le_one₀ (inv_pos_of_base hb).le (inv_lt_one_of_base hb).le⟩
  have hstep : ∀ N, F (b⁻¹ ^ (N + 2)) + M (b⁻¹ ^ (N + 2)) ≤ M (b⁻¹ ^ (N + 1)) := by
    intro N
    simpa only [div_eq_mul_inv, ← pow_succ] using hrec _ (hpow N)
  have hsum (N : ℕ) : (∑ n ∈ Finset.range N, F (b⁻¹ ^ (n + 2))) + M (b⁻¹ ^ (N + 1))
      ≤ M (1 / b) := by
    induction N with
    | zero => simp [one_div]
    | succ N ih =>
      rw [Finset.sum_range_succ]
      linarith [hstep N]
  exact le_of_tendsto' hs.hasSum.tendsto_sum_nat fun N => by linarith [hsum N, hM (b⁻¹ ^ (N + 1))]

private theorem summable_finsetSum {ι : Type*} (s : Finset ι) {f : ι → ℕ → ℝ}
    (h : ∀ j ∈ s, Summable (f j)) : Summable (fun n => ∑ j ∈ s, f j n) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert j s hj ih =>
    simp_rw [Finset.sum_insert hj]
    exact (h j (Finset.mem_insert_self _ _)).add (ih fun k hk =>
      h k (Finset.mem_insert_of_mem hk))

private theorem sum_clipped_slacks {b : ℝ} {m : ℕ} (hb : 1 < b) (hm : 1 ≤ m)
    {s : ℕ → ℝ} (hs : ∀ j ∈ Finset.range m, 0 ≤ s j) {T : ℝ}
    (hT : (∑ j ∈ Finset.range m, s j) ≤ T) :
    (∑ j ∈ Finset.range (m - 1), (S b (s j) - s j)) + S b (s (m - 1)) ≤
      ((b + m - 1) / b) * S b (b * T / (b + m - 1)) := by
  classical
  have hb0 : 0 < b := by linarith
  have hmR : (1 : ℝ) ≤ m := by exact_mod_cast hm
  have hcoef : 0 < (b + m - 1) / b := by exact div_pos (by linarith) hb0
  set w := b * T / (b + m - 1)
  have hw : 0 ≤ w := by
    have hT0 := (Finset.sum_nonneg hs).trans hT
    exact div_nonneg (by positivity) (by linarith)
  have hs' (j : ℕ) (hj : j ∈ Finset.range (m - 1)) : 0 ≤ s j :=
    hs _ (Finset.mem_range.mpr (by have := Finset.mem_range.mp hj; omega))
  have hlast := hs (m - 1) (Finset.mem_range.mpr (by omega))
  have hm' : m - 1 + 1 = m := by omega
  rw [← hm', Finset.sum_range_succ] at hT
  have hbound :
      (∑ j ∈ Finset.range (m - 1), S b (b * s j) / b) + S b (s (m - 1)) ≤
        ((b + m - 1) / b) * S b w := by
    have hsums (n : ℕ) :
        (∑ j ∈ Finset.range (m - 1), min (b⁻¹ ^ (n + 2)) (b * s j) / b) +
          min (b⁻¹ ^ (n + 2)) (s (m - 1)) ≤
          ((b + m - 1) / b) * min (b⁻¹ ^ (n + 2)) w := by
      set q := b⁻¹ ^ (n + 2)
      rw [mul_min_of_nonneg _ _ hcoef.le]
      refine le_min ?_ ?_
      · have hx := Finset.sum_le_sum (s := Finset.range (m - 1)) (fun j _ =>
          div_le_div_of_nonneg_right (min_le_left q (b * s j)) hb0.le)
        rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Nat.cast_sub hm] at hx
        have hr : ((m : ℝ) - 1) * (q / b) + q = ((b + m - 1) / b) * q := by
          field_simp
          ring
        linarith [min_le_left q (s (m - 1))]
      · have hx := Finset.sum_le_sum (s := Finset.range (m - 1)) (fun j _ =>
          div_le_div_of_nonneg_right (min_le_right q (b * s j)) hb0.le)
        simp_rw [mul_div_cancel_left₀ _ hb0.ne'] at hx
        have hr : ((b + m - 1) / b) * w = T := by
          dsimp [w]
          have hne : b + (m : ℝ) - 1 ≠ 0 := by linarith
          field_simp
        rw [hr]
        linarith [min_le_right q (s (m - 1))]
    have ha (j : ℕ) (hj : j ∈ Finset.range (m - 1)) :
        Summable (fun n : ℕ => min (b⁻¹ ^ (n + 2)) (b * s j) / b) :=
      (summable_min hb (mul_nonneg hb0.le (hs' j hj))).div_const b
    have hsum := ((summable_finsetSum _ ha).add (summable_min hb hlast)).tsum_le_tsum
      hsums ((summable_min hb hw).mul_left ((b + m - 1) / b))
    simpa only [Summable.tsum_add (summable_finsetSum _ ha) (summable_min hb hlast),
      Summable.tsum_finsetSum ha, tsum_div_const, tsum_mul_left, S] using hsum
  refine le_trans (add_le_add (Finset.sum_le_sum fun j hj => ?_) le_rfl) hbound
  rw [S_shift hb (hs' j hj)]
  linarith [le_max_right (s j - b⁻¹ ^ 2) (0 : ℝ)]

/-- The sharper comparison is bounded by the aggregate comparison. -/
theorem PhiTilde_le_Phi {b t : ℝ} {m : ℕ} (hb : 1 < b) (hm : 1 ≤ m) (ht : 0 ≤ t) :
    PhiTilde b m t ≤ Phi b m t := by
  have hmR : (1 : ℝ) ≤ m := by exact_mod_cast hm
  have hc : 0 < b + (m : ℝ) - 1 := by linarith
  have hbM : 0 ≤ b * (m : ℝ) := by positivity
  have hx := mul_nonneg (sub_nonneg.mpr hb.le) (sub_nonneg.mpr hmR)
  have hcoef : b + (m : ℝ) - 1 ≤ b * m := by nlinarith
  have hpt (n : ℕ) :
      (b + m - 1) * min (b⁻¹ ^ (n + 2)) (b * m * t / (b + m - 1)) ≤
        b * m * min (b⁻¹ ^ (n + 2)) t := by
    rw [mul_min_of_nonneg _ _ hc.le, mul_min_of_nonneg _ _ hbM,
      mul_div_cancel₀ _ hc.ne']
    exact min_le_min (mul_le_mul_of_nonneg_right hcoef (by positivity)) le_rfl
  have h := ((summable_min hb (div_nonneg (mul_nonneg hbM ht) hc.le)).mul_left
      (b + m - 1)).tsum_le_tsum hpt ((summable_min hb ht).mul_left (b * m))
  simp only [tsum_mul_left] at h
  unfold PhiTilde Phi S
  exact add_le_add le_rfl h

private theorem tail_mass_split (μ : Measure ℝ) [IsFiniteMeasure μ] {s t : ℝ}
    (hs : s ≤ t) (ht : t ≤ 1) :
    μ.real (Ico s t) = μ.real (Ico s 1) - μ.real (Ico t 1) := by
  linarith [real_Ico_split μ hs ht]

private theorem tail_dev_le (μ : Measure ℝ) [IsFiniteMeasure μ] {D : ℝ}
    (hD : HasDiscrepancyBound μ D) {u v : ℝ} (hu : u ∈ Icc (0 : ℝ) 1)
    (hv : v ∈ Icc (0 : ℝ) 1) :
    (μ.real (Ico (1 - u) 1) - u) - (μ.real (Ico (1 - v) 1) - v) ≤ D := by
  rcases le_total v u with h | h
  · have hd := (abs_le.mp (hD (1 - u) (1 - v) (by linarith [hu.2]) (by linarith)
      (by linarith [hv.1]))).2
    change μ.real (Ico (1 - u) (1 - v)) - _ ≤ _ at hd
    rw [tail_mass_split μ (by linarith) (by linarith [hv.1])] at hd
    linarith
  · have hd := (abs_le.mp (hD (1 - v) (1 - u) (by linarith [hv.2]) (by linarith)
      (by linarith [hu.1]))).1
    change -D ≤ μ.real (Ico (1 - v) (1 - u)) - _ at hd
    rw [tail_mass_split μ (by linarith) (by linarith [hu.1])] at hd
    linarith

/-- The lower bound obtained by keeping each even-digit tail separate. The measure may
have atoms and the discrepancy bound need not be attained. -/
theorem excess_lower_tilde {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m)
    (μ : Measure ℝ) [IsFiniteMeasure μ] (hT : MeasurePreserving (Tb b) μ μ)
    (hunit : μ (Ico 0 1) = 1) {δ η : ℝ}
    (hδ : parityContrast b μ = P_crit m + δ)
    (hD : HasDiscrepancyBound μ (parityContrast b μ / b + η)) :
    δ ≤ PhiTilde b m η := by
  obtain ⟨n, hmn⟩ : ∃ n, m = n + 1 := ⟨m - 1, by omega⟩
  have hbN : b = 2 * (n + 1) := by omega
  have hbR : (b : ℝ) = 2 * ((n : ℝ) + 1) := by exact_mod_cast hbN
  have hb1 : (1 : ℝ) < b := by linarith
  have hb0 : (0 : ℝ) < b := by linarith
  have hbNat : 0 < b := by omega
  set p := parityContrast b μ
  set D := p / (b : ℝ) + η
  let M (u : ℝ) := μ.real (Ico (1 - u) 1)
  let G (u : ℝ) := M u - u
  have hG0 : G 0 = 0 := by simp [G, M]
  have hG1 : G 1 = 0 := by simp [G, M, measureReal_def, hunit]
  have hdis {u v : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) (hv : v ∈ Icc (0 : ℝ) 1) :
      G u - G v ≤ D := tail_dev_le μ hD hu hv
  have h0 : (0 : ℝ) ∈ Icc (0 : ℝ) 1 := ⟨le_rfl, zero_le_one⟩
  have hB : BddBelow (G '' Icc 0 1) := by
    refine ⟨-D, ?_⟩
    rintro _ ⟨u, hu, rfl⟩
    linarith [hdis h0 hu]
  let a := sInf (G '' Icc 0 1)
  have hlow {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) : a ≤ G u :=
    csInf_le hB (mem_image_of_mem G hu)
  have hup {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) : G u ≤ a + D := by
    have h : G u - D ≤ a := by
      apply le_csInf ⟨G 0, mem_image_of_mem G h0⟩
      rintro _ ⟨v, hv, rfl⟩
      linarith [hdis hu hv]
    linarith
  have ha := hup h0
  rw [hG0] at ha
  let v (j : ℕ) := 1 - (2 * (j : ℝ) + 1) / b
  let e (j : ℕ) := 1 - (2 * (j : ℝ)) / b
  let s (j : ℕ) := G (v j) - a
  let w (j : ℕ) := a + D - G (e (j + 1))
  have hv (j : ℕ) (hj : j < n + 1) : v j ∈ Icc (0 : ℝ) 1 := by
    have hj' : (j : ℝ) ≤ n := by exact_mod_cast (show j ≤ n by omega)
    have h := (div_le_one hb0).mpr (show 2 * (j : ℝ) + 1 ≤ b by linarith)
    have h' : 0 ≤ (2 * (j : ℝ) + 1) / b := by positivity
    exact ⟨by dsimp [v]; linarith, by dsimp [v]; linarith⟩
  have he (j : ℕ) (hj : j ≤ n + 1) : e j ∈ Icc (0 : ℝ) 1 := by
    have hj' : (j : ℝ) ≤ n + 1 := by exact_mod_cast hj
    have h := (div_le_one hb0).mpr (show 2 * (j : ℝ) ≤ b by linarith)
    have h' : 0 ≤ 2 * (j : ℝ) / b := by positivity
    exact ⟨by dsimp [e]; linarith, by dsimp [e]; linarith⟩
  have hs (j : ℕ) (hj : j ∈ Finset.range (n + 1)) : 0 ≤ s j :=
    sub_nonneg.mpr (hlow (hv j (Finset.mem_range.mp hj)))
  have hw (j : ℕ) (hj : j ∈ Finset.range n) : 0 ≤ w j :=
    sub_nonneg.mpr (hup (he (j + 1) (by have := Finset.mem_range.mp hj; omega)))
  have hmass' (j : ℕ) (hj : j ∈ Finset.range (n + 1)) :
      μ.real (cell b (2 * j)) = 1 / (b : ℝ) + G (e j) - G (v j) := by
    have hv0 := (hv j (Finset.mem_range.mp hj)).1
    dsimp [v] at hv0
    unfold cell
    push_cast
    rw [tail_mass_split μ (div_le_div_of_nonneg_right (by linarith) hb0.le) (by linarith)]
    have heq : (1 : ℝ) / b + G (e j) - G (v j) =
        M (e j) - M (v j) := by
      dsimp [G, e, v]
      ring
    rw [heq]
    simp only [M, e, v, sub_sub_cancel]
  have hpair := parityContrast_eq_pairs hbN μ
  have htot := sum_cells_eq hbNat μ b
  rw [div_self hb0.ne', measureReal_def, hunit, ENNReal.toReal_one, hbN,
    sum_range_two_mul, ← hbN] at htot
  rw [Finset.sum_sub_distrib] at hpair
  rw [Finset.sum_add_distrib] at htot
  have heven : (∑ j ∈ Finset.range (n + 1), μ.real (cell b (2 * j))) = (1 + p) / 2 := by
    linarith
  have hgOdd :
      (∑ j ∈ Finset.range (n + 1), G (v j)) = (n + 1 : ℝ) * a +
        ∑ j ∈ Finset.range (n + 1), s j := by
    simp only [s, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
      Nat.cast_add, Nat.cast_one]
    ring
  have hgEven :
      (∑ j ∈ Finset.range (n + 1), G (e j)) = (n : ℝ) * (a + D) -
        ∑ j ∈ Finset.range n, w j := by
    rw [Finset.sum_range_succ']
    simp only [e, Nat.cast_zero, mul_zero, zero_div, sub_zero, hG1, add_zero, w,
      Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    push_cast
    ring
  have hnHalf : ((n : ℝ) + 1) * (1 / (b : ℝ)) = 1 / 2 := by
    rw [hbR]
    field_simp
  rw [Finset.sum_congr rfl hmass', Finset.sum_sub_distrib, Finset.sum_add_distrib,
    Finset.sum_const, Finset.card_range, nsmul_eq_mul, Nat.cast_add, Nat.cast_one, hnHalf,
    hgOdd, hgEven] at heven
  have hp : ((n : ℝ) + 1) * (p / (b : ℝ)) = p / 2 := by
    rw [hbR]
    field_simp
  have haeq : a = (n : ℝ) * η - p / (b : ℝ) -
      (∑ j ∈ Finset.range (n + 1), s j) - (∑ j ∈ Finset.range n, w j) := by
    dsimp [D] at heven
    linarith
  have hbudget : (∑ j ∈ Finset.range (n + 1), s j) ≤ (n + 1 : ℝ) * η := by
    have hsW := Finset.sum_nonneg hw
    dsimp [D] at ha
    linarith
  have hvlast : v n = 1 / (b : ℝ) := by
    dsimp [v]
    field_simp
    linarith
  have hMr : M (1 / (b : ℝ)) ≤ (1 - p) / b + n * η - ∑ j ∈ Finset.range n, s j := by
    rw [← hvlast]
    have hsl : M (v n) = v n + a + s n := by dsimp [s, G]; ring
    rw [hsl, hvlast, haeq, Finset.sum_range_succ, sub_div]
    linarith [Finset.sum_nonneg hw]
  let F (x : ℝ) := ∑ j ∈ Finset.range (n + 1), max (x - s j) 0
  have hrec (u : ℝ) (hu : u ∈ Icc (0 : ℝ) 1) :
      F (u / b) + M (u / b) ≤ M u := by
    have hseg (j : ℕ) (hj : j ∈ Finset.range (n + 1)) :
        max (u / (b : ℝ) - s j) 0 ≤ μ.real (seg b (2 * j) u) := by
      refine max_le ?_ measureReal_nonneg
      have hv0 := hv j (Finset.mem_range.mp hj)
      have hvu : v j + u / (b : ℝ) ∈ Icc (0 : ℝ) 1 := by
        refine ⟨add_nonneg hv0.1 (div_nonneg hu.1 hb0.le), ?_⟩
        dsimp [v]
        have hq := div_le_div_of_nonneg_right (show u ≤ 2 * (j : ℝ) + 1 by
          linarith [hu.2, Nat.cast_nonneg (α := ℝ) j]) hb0.le
        linarith
      have hsplit : μ.real (seg b (2 * j) u) = M (v j + u / (b : ℝ)) - M (v j) := by
        unfold seg
        push_cast
        rw [tail_mass_split μ (div_le_div_of_nonneg_right (by linarith [hu.1]) hb0.le)
          (by linarith [hv0.1, show v j = 1 - (2 * (j : ℝ) + 1) / b from rfl])]
        have harg : 1 - (v j + u / (b : ℝ)) = (2 * (j : ℝ) + 1 - u) / b := by
          dsimp [v]
          ring
        simp only [M, harg, v, sub_sub_cancel]
      rw [hsplit]
      have := hlow hvu
      dsimp only [G] at this
      dsimp [s, G]
      linarith
    exact (add_le_add (Finset.sum_le_sum hseg) le_rfl).trans (tail_recurrence hbN μ hT hu)
  have hsum (j : ℕ) (hj : j ∈ Finset.range (n + 1)) :
      Summable (fun i : ℕ => max ((b : ℝ)⁻¹ ^ (i + 2) - s j) 0) := by
    refine Summable.of_nonneg_of_le (fun _ => le_max_right _ _) (fun i => ?_) (summable_powers hb1 2)
    exact max_le (by linarith [hs j hj]) (by positivity)
  have hchain := tail_chain_forcing hb1 (M := M) (F := F)
    (fun _ => measureReal_nonneg) hrec (summable_finsetSum _ hsum)
  dsimp only [F] at hchain
  rw [Summable.tsum_finsetSum hsum] at hchain
  have hchain' : (n + 1 : ℝ) * (1 / ((b : ℝ) * (b - 1))) -
      ∑ j ∈ Finset.range (n + 1), S b (s j) ≤ M (1 / (b : ℝ)) := by
    simpa only [Finset.sum_congr rfl (fun j hj => clip_tail_sum hb1 (hs j hj)),
      Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul, Nat.cast_add,
      Nat.cast_one] using hchain
  have hbminus : (b : ℝ) - 1 ≠ 0 := by linarith
  have hc := (crit_facts (by omega : 1 ≤ m)).1
  have hcoef : (b : ℝ) * ((n + 1 : ℝ) * (1 / ((b : ℝ) * (b - 1)))) = 1 - P_crit m := by
    rw [← hc, c_crit, hmn, Nat.cast_add, Nat.cast_one, ← hbR]
    field_simp
  have h := mul_le_mul_of_nonneg_left (hchain'.trans hMr) hb0.le
  have hdiv : (b : ℝ) * ((1 - p) / (b : ℝ)) = 1 - p := mul_div_cancel₀ _ hb0.ne'
  rw [mul_sub, hcoef, mul_sub, mul_add, hdiv] at h
  have hJ := sum_clipped_slacks hb1 (m := n + 1) (by omega) hs hbudget
  rw [Nat.add_sub_cancel, Finset.sum_sub_distrib, Nat.cast_add, Nat.cast_one] at hJ
  have htotal := mul_le_mul_of_nonneg_left hJ hb0.le
  have hwgt : (b : ℝ) * (((b : ℝ) + (n + 1) - 1) / b) = b + ((n : ℝ) + 1) - 1 :=
    mul_div_cancel₀ _ hb0.ne'
  rw [← mul_assoc, hwgt] at htotal
  rw [Finset.sum_range_succ] at h
  unfold PhiTilde
  rw [hmn, Nat.cast_add, Nat.cast_one]
  simp only [← mul_assoc] at htotal
  linarith [htotal, hδ]


/-! ## Appendix D construction -/

private noncomputable def forcing (b : ℝ) (m : ℕ) (t u : ℝ) :=
  (m : ℝ) * ∑' i : ℕ, max (u * b⁻¹ ^ (i + 1) - t) 0

private theorem forcing_summable {b t : ℝ} (hb : 1 < b) (ht : 0 ≤ t) (u : ℝ) :
    Summable (fun i : ℕ => max (u * b⁻¹ ^ (i + 1) - t) 0) := by
  refine Summable.of_nonneg_of_le (fun _ => le_max_right _ _) (fun i => ?_)
    ((summable_powers hb 1).mul_left (max u 0))
  refine max_le ?_ (mul_nonneg (le_max_right _ _) (by positivity))
  linarith [mul_le_mul_of_nonneg_right (le_max_left u (0 : ℝ))
    (show 0 ≤ b⁻¹ ^ (i + 1) by positivity)]

private theorem forcing_zero_of_le {b t u : ℝ} {m : ℕ} (hb : 1 < b) (ht : 0 ≤ t)
    (hu : u ≤ b * t) : forcing b m t u = 0 := by
  have hb0 : b ≠ 0 := by positivity
  have hp (i : ℕ) : u * b⁻¹ ^ (i + 1) - t ≤ 0 := by
    have he := mul_le_mul_of_nonneg_right hu (show 0 ≤ b⁻¹ ^ (i + 1) by positivity)
    have heq : b * t * b⁻¹ ^ (i + 1) = t * b⁻¹ ^ i := by
      rw [pow_succ]
      field_simp
    rw [heq] at he
    linarith [mul_le_of_le_one_right ht
      (pow_le_one₀ (inv_pos_of_base hb).le (inv_lt_one_of_base hb).le (n := i))]
  simp only [forcing, max_eq_right (hp _), tsum_zero, mul_zero]

private theorem forcing_incr {b t u v : ℝ} {m : ℕ} (hb : 1 < b) (ht : 0 ≤ t)
    (huv : u ≤ v) :
    0 ≤ forcing b m t v - forcing b m t u ∧
      forcing b m t v - forcing b m t u ≤ (m : ℝ) / (b - 1) * (v - u) := by
  have hs1 := forcing_summable hb ht v
  have hs2 := forcing_summable hb ht u
  have hsum := hs1.sub hs2
  have hterm (i : ℕ) :
      0 ≤ max (v * b⁻¹ ^ (i + 1) - t) 0 - max (u * b⁻¹ ^ (i + 1) - t) 0 ∧
      max (v * b⁻¹ ^ (i + 1) - t) 0 - max (u * b⁻¹ ^ (i + 1) - t) 0 ≤
        (v - u) * b⁻¹ ^ (i + 1) := by
    have h := mul_le_mul_of_nonneg_right huv (show 0 ≤ b⁻¹ ^ (i + 1) by positivity)
    constructor
    · exact sub_nonneg.mpr (max_le_max (sub_le_sub_right h _) le_rfl)
    · rcases le_total (v * b⁻¹ ^ (i + 1) - t) 0 with h0 | h0
      · rw [max_eq_right h0]
        linarith [le_max_right (u * b⁻¹ ^ (i + 1) - t) (0 : ℝ)]
      · rw [max_eq_left h0]
        linarith [le_max_left (u * b⁻¹ ^ (i + 1) - t) (0 : ℝ)]
  have hlow : 0 ≤ ∑' i : ℕ,
      (max (v * b⁻¹ ^ (i + 1) - t) 0 - max (u * b⁻¹ ^ (i + 1) - t) 0) :=
    tsum_nonneg fun i => (hterm i).1
  have hup := hsum.tsum_le_tsum (fun i => (hterm i).2) ((summable_powers hb 1).mul_left (v - u))
  rw [tsum_mul_left, tsum_powers hb, hs1.tsum_sub hs2] at hup
  rw [hs1.tsum_sub hs2] at hlow
  have hgeom : b⁻¹ ^ 1 / (1 - b⁻¹) = 1 / (b - 1) := by
    have h1 : b - 1 ≠ 0 := by linarith
    have h2 : 1 - b⁻¹ ≠ 0 := by linarith [inv_lt_one_of_base hb]
    field_simp
  rw [hgeom] at hup
  unfold forcing
  rw [← mul_sub]
  constructor
  · exact mul_nonneg (Nat.cast_nonneg _) hlow
  · have h := mul_le_mul_of_nonneg_left hup (Nat.cast_nonneg (α := ℝ) m)
    convert h using 1
    ring

private theorem forcing_rec {b t : ℝ} {m : ℕ} (hb : 1 < b) (ht : 0 ≤ t) (u : ℝ) :
    forcing b m t u = m * max (u / b - t) 0 + forcing b m t (u / b) := by
  unfold forcing
  rw [← (forcing_summable hb ht u).sum_add_tsum_nat_add 1, Finset.sum_range_one, mul_add]
  congr 1
  · simp [div_eq_mul_inv]
  · congr 1
    refine tsum_congr fun n => ?_
    rw [pow_succ b⁻¹ (n + 1), div_eq_mul_inv]
    ring_nf

private theorem forcing_r {b t : ℝ} {m : ℕ} (hb : 1 < b) (ht : 0 ≤ t) :
    forcing b m t (1 / b) = (m : ℝ) * (1 / (b * (b - 1)) - S b t) := by
  unfold forcing
  rw [← clip_tail_sum hb ht]
  congr 1
  refine tsum_congr fun n => ?_
  rw [one_div, pow_succ]
  ring_nf

private theorem forcing_branch_incr {b t u v : ℝ} {m : ℕ} (hb : 1 < b) (ht : 0 ≤ t)
    (huv : u ≤ v) :
    0 ≤ b * forcing b m t (v / b) - b * forcing b m t (u / b) ∧
      b * forcing b m t (v / b) - b * forcing b m t (u / b) ≤
        forcing b m t v - forcing b m t u := by
  have hb0 : 0 < b := by linarith
  let x := max u (b * t)
  let y := max v (b * t)
  have hxy : x ≤ y := max_le_max huv le_rfl
  have hux : forcing b m t u = forcing b m t x ∧
      forcing b m t (u / b) = forcing b m t (x / b) := by
    rcases le_total u (b * t) with h | h
    · dsimp [x]
      rw [max_eq_right h, forcing_zero_of_le hb ht h, forcing_zero_of_le hb ht le_rfl]
      have hz : (b * t) / b ≤ b * t := by
        rw [mul_div_cancel_left₀ _ hb0.ne']
        nlinarith
      rw [forcing_zero_of_le hb ht hz, forcing_zero_of_le hb ht
        ((div_le_div_of_nonneg_right h hb0.le).trans hz)]
      exact ⟨rfl, rfl⟩
    · simp [x, max_eq_left h]
  have hvy : forcing b m t v = forcing b m t y ∧
      forcing b m t (v / b) = forcing b m t (y / b) := by
    rcases le_total v (b * t) with h | h
    · dsimp [y]
      rw [max_eq_right h, forcing_zero_of_le hb ht h, forcing_zero_of_le hb ht le_rfl]
      have hz : (b * t) / b ≤ b * t := by
        rw [mul_div_cancel_left₀ _ hb0.ne']
        nlinarith
      rw [forcing_zero_of_le hb ht hz, forcing_zero_of_le hb ht
        ((div_le_div_of_nonneg_right h hb0.le).trans hz)]
      exact ⟨rfl, rfl⟩
    · simp [y, max_eq_left h]
  have hx : 0 ≤ x / b - t := by
    rw [sub_nonneg, le_div_iff₀ hb0, mul_comm]
    exact le_max_right _ _
  have hy : 0 ≤ y / b - t := hx.trans (sub_le_sub_right
    (div_le_div_of_nonneg_right hxy hb0.le) _)
  have h := forcing_incr (m := m) hb ht (div_le_div_of_nonneg_right hxy hb0.le)
  rw [hux.1, hux.2, hvy.1, hvy.2, ← mul_sub]
  refine ⟨mul_nonneg hb0.le h.1, ?_⟩
  rw [forcing_rec hb ht x, forcing_rec hb ht y, max_eq_left hx, max_eq_left hy]
  have hprod := mul_le_mul_of_nonneg_left h.2 (show 0 ≤ b - 1 by linarith)
  have hne : b - 1 ≠ 0 := by linarith
  rw [show (b - 1) * ((m : ℝ) / (b - 1) * (y / b - x / b)) =
      (m : ℝ) * (y / b - x / b) by field_simp] at hprod
  linarith

private theorem monotone_lipschitz_of_incr {f : ℝ → ℝ}
    (h : ∀ ⦃x y⦄, x ≤ y → 0 ≤ f y - f x ∧ f y - f x ≤ y - x) :
    Monotone f ∧ LipschitzWith 1 f := by
  have hm : Monotone f := fun _ _ hxy => sub_nonneg.mp (h hxy).1
  refine ⟨hm, LipschitzWith.of_dist_le_mul fun x y => ?_⟩
  rw [NNReal.coe_one, one_mul, Real.dist_eq, Real.dist_eq]
  rcases le_total y x with hxy | hyx
  · rw [abs_of_nonneg (sub_nonneg.mpr hxy), abs_of_nonneg (h hxy).1]
    exact (h hxy).2
  · rw [abs_of_nonpos (sub_nonpos.mpr hyx), abs_of_nonpos (sub_nonpos.mpr (hm hyx))]
    linarith [(h hyx).2]

private theorem exists_low_branch {b t : ℝ} {m : ℕ} (hb : 1 < b) (ht : 0 ≤ t) :
    ∃ A : ℝ → ℝ, (∀ x y, x ≤ y → 0 ≤ A y - A x ∧ A y - A x ≤ y - x) ∧
      ∀ u ∈ Icc (0 : ℝ) (1 / b), A (forcing b m t u) = b * forcing b m t (u / b) := by
  let f := forcing b m t
  let g (u : ℝ) := b * f (u / b)
  have hfg {x y : ℝ} (hxy : x ≤ y) : 0 ≤ g y - g x ∧ g y - g x ≤ f y - f x :=
    forcing_branch_incr hb ht hxy
  have hf : Continuous f := by
    have hfun : LipschitzWith (Real.toNNReal ((m : ℝ) / (b - 1))) f := by
      refine LipschitzWith.of_dist_le_mul fun x y => ?_
      rw [Real.coe_toNNReal _ (by positivity), Real.dist_eq, Real.dist_eq]
      rcases le_total y x with h | h
      · rw [abs_of_nonneg (sub_nonneg.mpr h), abs_of_nonneg (forcing_incr hb ht h).1]
        exact (forcing_incr hb ht h).2
      · rw [abs_of_nonpos (sub_nonpos.mpr h),
          abs_of_nonpos (sub_nonpos.mpr (sub_nonneg.mp (forcing_incr hb ht h).1)), neg_sub]
        linarith [(forcing_incr (m := m) hb ht h).2]
    exact hfun.continuous
  have hf0 : f 0 = 0 := forcing_zero_of_le hb ht (by positivity)
  have hz0 : 0 ≤ f (1 / b) := by
    have h := (forcing_incr (m := m) hb ht (show 0 ≤ 1 / b by positivity)).1
    change 0 ≤ f (1 / b) - f 0 at h
    linarith
  let clip (z : ℝ) := min (max z 0) (f (1 / b))
  have hpre (z : ℝ) : ∃ u ∈ Icc (0 : ℝ) (1 / b), f u = clip z := by
    have hz : clip z ∈ Icc (f 0) (f (1 / b)) :=
      ⟨by rw [hf0]; exact le_min (le_max_right _ _) hz0, min_le_right _ _⟩
    exact intermediate_value_Icc (by positivity) hf.continuousOn hz
  let pick (z : ℝ) := (hpre z).choose
  have hpick (z : ℝ) : f (pick z) = clip z := (hpre z).choose_spec.2
  have hcomp {u v : ℝ} (h : f u ≤ f v) :
      0 ≤ g v - g u ∧ g v - g u ≤ f v - f u := by
    rcases le_total u v with huv | hvu
    · exact hfg huv
    · have := hfg hvu
      constructor <;> linarith [this.1, this.2]
  refine ⟨fun z => g (pick z), ?_, ?_⟩
  · intro x y hxy
    have hc := (capO_incr (f (1 / b)) 0 hxy)
    simp only [capO, sub_zero, min_comm (f (1 / b))] at hc
    have h := hcomp (u := pick x) (v := pick y) (by rw [hpick, hpick]; exact sub_nonneg.mp hc.1)
    rw [hpick, hpick] at h
    exact ⟨h.1, h.2.trans hc.2⟩
  · intro u hu
    have h1 := (forcing_incr (m := m) hb ht hu.1).1
    have h2 := (forcing_incr (m := m) hb ht hu.2).1
    change 0 ≤ f u - f 0 at h1
    change 0 ≤ f (1 / b) - f u at h2
    have heq : f (pick (f u)) = f u := by
      rw [hpick]
      change min (max (f u) 0) (f (1 / b)) = f u
      rw [max_eq_left (by linarith), min_eq_left (by linarith)]
    have h := hcomp (u := pick (f u)) (v := u) heq.le
    linarith [h.1, h.2]


private noncomputable def deficit (b : ℝ) (p t : ℝ) := p / b + t

private structure BranchData (b p t : ℝ) (m : ℕ) (f : ℝ → ℝ) where
  A : ℝ → ℝ
  O : ℝ → ℝ
  E : ℝ → ℝ
  A_incr : ∀ {x y}, x ≤ y → 0 ≤ A y - A x ∧ A y - A x ≤ y - x
  O_incr : ∀ {x y}, x ≤ y → 0 ≤ O y - O x ∧ O y - O x ≤ y - x
  E_incr : ∀ {x y}, x ≤ y → y - x ≤ E y - E x ∧ E y - E x ≤ 2 * (y - x)
  A_zero : A 0 = 0
  O_zero : O 0 = 0
  E_zero : E 0 = 0
  A_one : A 1 = 1 - p
  O_one : O 1 = 1 - p
  E_one : E 1 = 1 + p
  balance : ∀ z, A z + ((m : ℝ) - 1) * O z + m * E z = b * z
  windows : ∀ {u z}, u ∈ Icc (0 : ℝ) 1 → f u ≤ z → u - deficit b p t ≤ z → z ≤ u →
    (A z ≤ z ∧ O z ≤ z) ∧ u - p ≤ O z ∧ u - b * deficit b p t ≤ A z ∧
      E z ≤ u + p ∧ u - b * t ≤ E z ∧ b * f (u / b) ≤ A z

private theorem exists_branches {m : ℕ} (hm : 2 ≤ m) {b t : ℝ}
    (hb : b = 2 * (m : ℝ)) (ht : 0 ≤ t) (htop : t ≤ b⁻¹ ^ 2) :
    Nonempty (BranchData b (P_crit m + Psi b m t) t m (forcing b m t)) := by
  let p := P_crit m + Psi b m t
  let d := deficit b p t
  let f := forcing b m t
  let r := 1 / b
  let z₀ := f r
  let ℓ := p - d
  have hM : (2 : ℝ) ≤ m := by exact_mod_cast hm
  have hb1 : 1 < b := by linarith
  have hb0 : 0 < b := by linarith
  have hm0 : (m : ℝ) ≠ 0 := by linarith
  have hcm : c_crit m = 1 - P_crit m := (crit_facts (by omega : 1 ≤ m)).1
  have hpL : r ≤ p := by
    have hpP : 0 ≤ Psi b m t := by
      have h := (S_incr hb1 (x := 0) (y := t) le_rfl htop ht)
      rw [S_zero hb1] at h
      have h2 := mul_nonneg (show 0 ≤ b * ((m : ℝ) - 1) by
        exact mul_nonneg hb0.le (by linarith)) ht
      have h3 := mul_le_mul_of_nonneg_left h (show 0 ≤ b * (m : ℝ) by positivity)
      unfold Psi
      linarith
    have hp0 := (crit_strict hm).2.2.2.2.2.2.1
    dsimp [r, p]
    rw [← hb] at hp0
    linarith
  have hpU : p ≤ 1 - r := by
    have hmono := (Psi_strictMonoOn hb1 hm).monotoneOn
      (show t ∈ Icc (0 : ℝ) (b⁻¹ ^ 2) from ⟨ht, htop⟩) ⟨by positivity, le_rfl⟩ htop
    have htop' : Psi b m (b⁻¹ ^ 2) = c_crit m - r := by
      rw [hb, Psi_top hm]
      dsimp only [c_crit, r]
      rw [hb]
      have hne : (2 * (m : ℝ) - 1) ≠ 0 := by linarith
      field_simp
      ring
    dsimp [p]
    linarith
  have hcd : (m : ℝ) / (b - 1) = c_crit m := by rw [hb, c_crit]
  have hc0 : 0 ≤ c_crit m := (crit_facts (by omega : 1 ≤ m)).2.2.2.2.2.1.le
  have hc1 : c_crit m ≤ 1 := (crit_facts (by omega : 1 ≤ m)).2.2.2.2.2.2.1
  have hfr : z₀ = r - d := by
    dsimp [z₀, f, r]
    rw [forcing_r hb1 ht]
    have hq : (m : ℝ) * (1 / (b * (b - 1))) = c_crit m / b := by
      rw [← hcd]
      field_simp
    have hd : d = P_crit m / b + m * S b t := by
      dsimp [d, deficit, p, Psi]
      field_simp
      ring
    rw [hd, mul_sub, hq, hcm]
    ring
  have hrec (u : ℝ) : b * f u - b * f (u / b) = m * max (u - b * t) 0 := by
    have h := forcing_rec (m := m) hb1 ht u
    change f u = (m : ℝ) * max (u / b - t) 0 + f (u / b) at h
    have heq : b * max (u / b - t) 0 = max (u - b * t) 0 := by
      rw [mul_max_of_nonneg _ _ hb0.le, mul_sub, mul_div_cancel₀ _ hb0.ne', mul_zero]
    rw [h, mul_add, ← mul_assoc, mul_comm b (m : ℝ), mul_assoc, heq, add_sub_cancel_right]
  have hf0 : f 0 = 0 := forcing_zero_of_le hb1 ht (by positivity)
  have hf (x y : ℝ) (hxy : x ≤ y) :
      0 ≤ f y - f x ∧ f y - f x ≤ c_crit m * (y - x) := by
    rw [← hcd]
    exact forcing_incr hb1 ht hxy
  have hr0 : 0 < r := by positivity
  have h01 : r ≤ 1 := (div_le_one hb0).mpr hb1.le
  have hZ : 0 ≤ z₀ := by
    have := (hf 0 r hr0.le).1
    linarith
  have hd0 : 0 ≤ d := by
    dsimp [d, deficit]
    exact add_nonneg (div_nonneg (hr0.le.trans hpL) hb0.le) ht
  have hZr : z₀ ≤ r := by linarith
  have hℓZ : z₀ ≤ ℓ := by dsimp [ℓ]; linarith
  have hℓ : 0 ≤ ℓ := hZ.trans hℓZ
  have hbd : b * d = p + b * t := by
    dsimp [d, deficit]
    rw [mul_add, mul_div_cancel₀ _ hb0.ne']
  have hbt : b * t ≤ r := by
    have h := mul_le_mul_of_nonneg_left htop hb0.le
    have hh : b * b⁻¹ ^ 2 = r := by dsimp [r]; field_simp
    rwa [hh] at h
  obtain ⟨A₀, hA₀, hA₀f⟩ := exists_low_branch (m := m) hb1 ht
  change ∀ u ∈ Icc (0 : ℝ) r, A₀ (f u) = b * f (u / b) at hA₀f
  have hA₀0 : A₀ 0 = 0 := by simpa only [hf0, zero_div, mul_zero] using hA₀f 0 ⟨le_rfl, hr0.le⟩
  let a₀ := A₀ z₀
  have ha₀r : a₀ = b * f (r / b) := hA₀f r ⟨hr0.le, le_rfl⟩
  have ha₀ : 0 ≤ a₀ ∧ a₀ ≤ z₀ := by
    have h := hA₀ 0 z₀ hZ
    rw [hA₀0, sub_zero, sub_zero] at h
    exact h
  let g := z₀ - a₀
  have hg : 0 ≤ g := sub_nonneg.mpr ha₀.2
  have hgZ : g ≤ z₀ := by dsimp [g]; linarith [ha₀.1]
  have hgp : g ≤ p := hgZ.trans (hZr.trans hpL)
  have hcap0 : min (1 - p) (z₀ - g) = a₀ := by
    have hq : z₀ - g = a₀ := by dsimp [g]; ring
    rw [hq, min_eq_right (by linarith [ha₀.2])]
  let A (z : ℝ) := if z ≤ z₀ then A₀ z else min (1 - p) (z - g)
  let O := capO (1 - p) ℓ
  let E (z : ℝ) := (b * z - A z - ((m : ℝ) - 1) * O z) / m
  have hAl (z : ℝ) (hz : z ≤ z₀) : A z = A₀ z := ite_eq_left hz
  have hAr (z : ℝ) (hz : z₀ ≤ z) : A z = min (1 - p) (z - g) := by
    rcases eq_or_lt_of_le hz with h | h
    · subst z
      exact (hAl z₀ le_rfl).trans hcap0.symm
    · exact ite_eq_right (not_le.mpr h)
  have hAinc {x y : ℝ} (hxy : x ≤ y) : 0 ≤ A y - A x ∧ A y - A x ≤ y - x := by
    have hright {x y : ℝ} (hx : z₀ ≤ x) (hy : z₀ ≤ y) (h : x ≤ y) :
        0 ≤ A y - A x ∧ A y - A x ≤ y - x := by
      rw [hAr x hx, hAr y hy, min_comm (1 - p), min_comm (1 - p)]
      have := capA_incr (1 - p) (sub_le_sub_right h g)
      unfold capA at this
      constructor <;> linarith [this.1, this.2]
    rcases le_total y z₀ with hy | hy
    · rw [hAl y hy, hAl x (hxy.trans hy)]
      exact hA₀ x y hxy
    rcases le_total z₀ x with hx | hx
    · exact hright hx hy hxy
    · have h1 := hright le_rfl hy hy
      have h2 := hA₀ x z₀ hx
      rw [← hAl z₀ le_rfl, ← hAl x hx] at h2
      constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]
  have hOinc {x y : ℝ} (h : x ≤ y) : 0 ≤ O y - O x ∧ O y - O x ≤ y - x := capO_incr _ _ h
  have hEinc {x y : ℝ} (h : x ≤ y) : y - x ≤ E y - E x ∧ E y - E x ≤ 2 * (y - x) := by
    have hA := hAinc h
    have hO := hOinc h
    have hm' : 0 ≤ (m : ℝ) - 1 := by linarith
    have h1 := mul_le_mul_of_nonneg_left hO.2 hm'
    have h2 := mul_nonneg hm' hO.1
    dsimp [E]
    rw [← sub_div]
    constructor
    · rw [le_div_iff₀ (show 0 < (m : ℝ) by linarith)]
      rw [hb]
      linarith [hA.2]
    · rw [div_le_iff₀ (show 0 < (m : ℝ) by linarith), hb]
      linarith [hA.1]
  have hAz : A 0 = 0 := (hAl 0 hZ).trans hA₀0
  have hOz : O 0 = 0 := by
    dsimp [O, capO]
    rw [max_eq_right (by linarith), min_eq_right (by linarith)]
  have hEz : E 0 = 0 := by simp [E, hAz, hOz]
  have hA1 : A 1 = 1 - p := by rw [hAr 1 (hZr.trans h01), min_eq_left (by linarith)]
  have hO1 : O 1 = 1 - p := by
    dsimp [O, capO]
    exact min_eq_left (le_max_of_le_left (by dsimp [ℓ]; linarith))
  have hE1 : E 1 = 1 + p := by
    dsimp [E]
    rw [hA1, hO1, hb, div_eq_iff hm0]
    ring
  have hlo (u : ℝ) (hu : u ∈ Icc (0 : ℝ) r) :
      A (f u) = b * f (u / b) ∧ O (f u) = 0 ∧ E (f u) = max (u - b * t) 0 := by
    have huZ : f u ≤ z₀ := sub_nonneg.mp (hf u r hu.2).1
    have ha : A (f u) = b * f (u / b) := (hAl _ huZ).trans (hA₀f _ hu)
    have ho : O (f u) = 0 := by
      dsimp [O, capO]
      rw [max_eq_right (sub_nonpos.mpr (huZ.trans hℓZ)), min_eq_right (by linarith)]
    refine ⟨ha, ho, ?_⟩
    dsimp [E]
    rw [ha, ho, mul_zero, sub_zero, hrec, mul_div_cancel_left₀ _ hm0]
  refine ⟨⟨A, O, E, hAinc, hOinc, hEinc, hAz, hOz, hEz, hA1, hO1, hE1, ?_, ?_⟩⟩
  · intro z
    dsimp [E]
    field_simp
    ring
  · intro u z hu hfu hdu hzu
    have hfuz := (hf 0 u hu.1).1
    rw [hf0, sub_zero] at hfuz
    have hzu0 : 0 ≤ z := hfuz.trans hfu
    have hA0 : 0 ≤ A z := by linarith [(hAinc hzu0).1]
    have hW1 : A z ≤ z ∧ O z ≤ z := by
      have h1 := (hAinc hzu0).2
      have h2 := (hOinc hzu0).2
      rw [hAz, sub_zero, sub_zero] at h1
      rw [hOz, sub_zero, sub_zero] at h2
      exact ⟨h1, h2⟩
    have hW2 : u - p ≤ O z := by
      dsimp [O, capO]
      exact le_min (by linarith [hu.2]) (le_max_of_le_left (by dsimp [ℓ]; linarith))
    have hW3 : u - b * d ≤ A z := by
      rcases le_total z₀ z with hz | hz
      · rw [hAr z hz]
        refine le_min ?_ ?_
        · linarith [hu.2, mul_nonneg hb0.le ht]
        · linarith [mul_nonneg hb0.le ht]
      · have h : u ≤ r := by linarith
        linarith [mul_nonneg hb0.le ht]
    have hW4 : E z ≤ u + p := by linarith [(hEinc (hzu.trans hu.2)).1]
    have hW5 : u - b * t ≤ E z := by
      rcases le_total u r with huR | huR
      · have hx := (hlo u ⟨hu.1, huR⟩).2.2
        linarith [(hEinc hfu).1, le_max_left (u - b * t) (0 : ℝ)]
      · have hz : z₀ ≤ z := by linarith
        have hx := (hlo r ⟨hr0.le, le_rfl⟩).2.2
        change E z₀ = _ at hx
        rw [max_eq_left (sub_nonneg.mpr hbt)] at hx
        linarith [(hEinc hz).1]
    have hW6 : b * f (u / b) ≤ A z := by
      rcases le_total u r with huR | huR
      · linarith [(hAinc hfu).1, (hlo u ⟨hu.1, huR⟩).1]
      · have hz : z₀ ≤ z := by linarith
        rw [hAr z hz]
        refine le_min ?_ ?_
        · have h1 : u / b ≤ r := div_le_div_of_nonneg_right hu.2 hb0.le
          have h2 := mul_nonneg hb0.le (hf _ _ h1).1
          have h3 : b * z₀ = 1 - p - b * t := by
            rw [hfr, mul_sub, hbd]
            dsimp [r]
            rw [mul_div_cancel₀ _ hb0.ne']
            ring
          linarith [mul_nonneg hb0.le ht]
        · have h1 := (hf (r / b) (u / b) (div_le_div_of_nonneg_right huR hb0.le)).2
          have h2 := mul_le_mul_of_nonneg_left h1 hb0.le
          have h3 : b * (c_crit m * (u / b - r / b)) = c_crit m * (u - r) := by
            field_simp
          rw [h3] at h2
          linarith [mul_le_of_le_one_left (sub_nonneg.mpr huR) hc1]
    exact ⟨hW1, hW2, hW3, hW4, hW5, hW6⟩


private abbrev UnitInterval := Icc (0 : ℝ) 1

private noncomputable def clipUnit (x : ℝ) : UnitInterval :=
  ⟨min (max x 0) 1, le_min (le_max_right _ _) zero_le_one, min_le_right _ _⟩

private theorem clipUnit_of_mem {x : ℝ} (hx : x ∈ Icc (0 : ℝ) 1) : clipUnit x = ⟨x, hx⟩ := by
  apply Subtype.ext
  change min (max x 0) 1 = x
  rw [max_eq_left hx.1, min_eq_left hx.2]

private theorem clipUnit_of_nonpos {x : ℝ} (hx : x ≤ 0) : clipUnit x = clipUnit 0 := by
  apply Subtype.ext
  simp [clipUnit, max_eq_right hx]

private theorem clipUnit_of_one_le {x : ℝ} (hx : 1 ≤ x) : clipUnit x = clipUnit 1 := by
  apply Subtype.ext
  simp [clipUnit, min_eq_right (hx.trans (le_max_left _ _))]

private theorem clipUnit_continuous : Continuous clipUnit :=
  ((continuous_id.max continuous_const).min continuous_const).subtype_mk _

private theorem clipUnit_mono : Monotone clipUnit := fun _ _ h =>
  min_le_min_right _ (max_le_max h le_rfl)

private noncomputable def BranchData.branch {b p t : ℝ} {m : ℕ} {f : ℝ → ℝ}
    (B : BranchData b p t m f) (j : ℕ) (z : ℝ) : ℝ :=
  if j = 0 then B.A z else if j % 2 = 0 then B.O z else B.E z

private theorem BranchData.branch_zero {b p t : ℝ} {m : ℕ} {f : ℝ → ℝ}
    (B : BranchData b p t m f) (j : ℕ) : B.branch j 0 = 0 := by
  simp [BranchData.branch, B.A_zero, B.O_zero, B.E_zero]

private theorem BranchData.branch_one {b p t : ℝ} {m : ℕ} {f : ℝ → ℝ}
    (B : BranchData b p t m f) (j : ℕ) :
    B.branch j 1 = 1 - p * ((j + 1) % 2 : ℕ) + p * (j % 2 : ℕ) := by
  unfold BranchData.branch
  split_ifs with h₀ h₂
  · subst j
    norm_num [B.A_one]
  · rw [B.O_one, h₂, show (j + 1) % 2 = 1 by omega]
    push_cast
    ring
  · rw [B.E_one, show j % 2 = 1 by omega, show (j + 1) % 2 = 0 by omega]
    push_cast
    ring

private theorem BranchData.branch_regular {b p t : ℝ} {m : ℕ} {f : ℝ → ℝ}
    (B : BranchData b p t m f) (j : ℕ) : Monotone (B.branch j) ∧ LipschitzWith 2 (B.branch j) := by
  have h (x y : ℝ) (hxy : x ≤ y) :
      0 ≤ B.branch j y - B.branch j x ∧ B.branch j y - B.branch j x ≤ 2 * (y - x) := by
    unfold BranchData.branch
    split_ifs
    · exact ⟨(B.A_incr hxy).1, (B.A_incr hxy).2.trans (by linarith)⟩
    · exact ⟨(B.O_incr hxy).1, (B.O_incr hxy).2.trans (by linarith)⟩
    · exact ⟨(sub_nonneg.mpr hxy).trans (B.E_incr hxy).1, (B.E_incr hxy).2⟩
  have hm : Monotone (B.branch j) := fun x y hxy => sub_nonneg.mp (h x y hxy).1
  refine ⟨hm, LipschitzWith.of_dist_le_mul fun x y => ?_⟩
  rw [NNReal.coe_ofNat, Real.dist_eq, Real.dist_eq]
  rcases le_total y x with hyx | hxy
  · rw [abs_of_nonneg (sub_nonneg.mpr hyx), abs_of_nonneg (h _ _ hyx).1]
    exact (h _ _ hyx).2
  · rw [abs_of_nonpos (sub_nonpos.mpr hxy), abs_of_nonpos (sub_nonpos.mpr (hm hxy))]
    linarith [(h _ _ hxy).2]

private noncomputable def offset (p : ℝ) (j : ℕ) : ℝ := j - p * (j % 2 : ℕ)

private theorem BranchData.sum_branch_one {b p t : ℝ} {m : ℕ} {f : ℝ → ℝ}
    (B : BranchData b p t m f) (j : ℕ) :
    ∑ i ∈ Finset.range j, B.branch i 1 = offset p j := by
  induction j with
  | zero => simp [offset]
  | succ j ih =>
    rw [Finset.sum_range_succ, ih, B.branch_one, offset, offset, Nat.cast_succ]
    ring

private theorem BranchData.sum_branch {b p t : ℝ} {m : ℕ} {f : ℝ → ℝ}
    (B : BranchData b p t m f) (hm : 1 ≤ m) (z : ℝ) :
    ∑ i ∈ Finset.range (2 * m), B.branch i z = b * z := by
  rw [sum_range_two_mul, Finset.sum_add_distrib]
  have he (i : ℕ) : B.branch (2 * i) z = if i = 0 then B.A z else B.O z := by
    unfold BranchData.branch
    rw [show 2 * i % 2 = 0 by omega, ite_eq_left rfl]
    split_ifs <;> simp_all
  have ho (i : ℕ) : B.branch (2 * i + 1) z = B.E z := by
    unfold BranchData.branch
    rw [ite_eq_right (by omega), ite_eq_right (by omega)]
  simp_rw [he, ho]
  have heven : (∑ x ∈ Finset.range m, if x = 0 then B.A z else B.O z) =
      (∑ x ∈ Finset.range (m - 1), if x + 1 = 0 then B.A z else B.O z) + B.A z := by
    have heq := congrArg (fun n : ℕ => ∑ x ∈ Finset.range n,
      if x = 0 then B.A z else B.O z) (Nat.sub_add_cancel hm)
    rw [← heq]
    rw [Finset.sum_range_succ', ite_eq_left rfl]
  rw [heven]
  simp only [Nat.succ_ne_zero, ite_false, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
    Nat.cast_sub hm, Nat.cast_one]
  rw [add_comm (_ * B.O z)]
  exact B.balance z

private def StateSet (f : ℝ → ℝ) (d : ℝ) : Set C(UnitInterval, ℝ) :=
  {M | M (clipUnit 0) = 0 ∧ M (clipUnit 1) = 1 ∧ Monotone M ∧
    ∀ u : UnitInterval, f u ≤ M u ∧ (u : ℝ) - d ≤ M u ∧ M u ≤ (u : ℝ)}

private abbrev State (f : ℝ → ℝ) (d : ℝ) := ↥(StateSet f d)

private theorem state_closed (f : ℝ → ℝ) (d : ℝ) : IsClosed (StateSet f d) := by
  have h0 : IsClosed {M : C(UnitInterval, ℝ) | M (clipUnit 0) = 0} :=
    isClosed_eq (continuous_eval_const _) continuous_const
  have h1 : IsClosed {M : C(UnitInterval, ℝ) | M (clipUnit 1) = 1} :=
    isClosed_eq (continuous_eval_const _) continuous_const
  have hmono : IsClosed {M : C(UnitInterval, ℝ) | Monotone M} := by
    change IsClosed {M : C(UnitInterval, ℝ) | ∀ x y : UnitInterval, x ≤ y → M x ≤ M y}
    simp only [ofPred_forall]
    exact isClosed_iInter fun x => isClosed_iInter fun y => isClosed_iInter fun _ =>
      isClosed_le (continuous_eval_const x) (continuous_eval_const y)
  have hcone : IsClosed {M : C(UnitInterval, ℝ) |
      ∀ u : UnitInterval, f u ≤ M u ∧ (u : ℝ) - d ≤ M u ∧ M u ≤ (u : ℝ)} := by
    simp only [ofPred_forall, ofPred_and]
    exact isClosed_iInter fun u =>
      (isClosed_le continuous_const (continuous_eval_const u)).inter
        ((isClosed_le continuous_const (continuous_eval_const u)).inter
          (isClosed_le (continuous_eval_const u) continuous_const))
  exact h0.inter (h1.inter (hmono.inter hcone))

private theorem exists_branch_coord {b : ℕ} (hb : 0 < b) (v : UnitInterval) :
    ∃ j < b, ∃ u : UnitInterval, (v : ℝ) = ((j : ℝ) + (u : ℝ)) / b := by
  have hb0 : (0 : ℝ) < b := by exact_mod_cast hb
  have hv0 := v.property.1
  have hv1 := v.property.2
  by_cases hv : (v : ℝ) = 1
  · refine ⟨b - 1, by omega, clipUnit 1, ?_⟩
    rw [hv, eq_div_iff hb0.ne', Nat.cast_sub (by omega : 1 ≤ b)]
    norm_num [clipUnit]
  · have hlt : (v : ℝ) < 1 := lt_of_le_of_ne hv1 hv
    let x := (b : ℝ) * v
    let j := ⌊x⌋₊
    have hx0 : 0 ≤ x := mul_nonneg hb0.le hv0
    have hj := Nat.floor_le hx0
    have hj' := Nat.lt_floor_add_one x
    have hjb : j < b := by
      exact_mod_cast (show (j : ℝ) < b from hj.trans_lt (by
        dsimp [x]; simpa only [mul_one] using mul_lt_mul_of_pos_left hlt hb0))
    refine ⟨j, hjb, ⟨x - j, sub_nonneg.mpr hj, by linarith⟩, ?_⟩
    change (v : ℝ) = ((j : ℝ) + (x - j)) / b
    rw [eq_div_iff hb0.ne']
    dsimp [x]
    ring

private noncomputable def transferFun {p t : ℝ} {b m : ℕ} {f : ℝ → ℝ}
    (B : BranchData b p t m f) (M : C(UnitInterval, ℝ)) : C(UnitInterval, ℝ) where
  toFun v := (∑ j ∈ Finset.range b, B.branch j (M (clipUnit ((b : ℝ) * v - j)))) / b
  continuous_toFun := by
    refine (continuous_finsetSum _ fun j _ => (B.branch_regular j).2.continuous.comp
      (M.continuous.comp (clipUnit_continuous.comp ?_))).div_const _
    exact (continuous_const.mul continuous_subtype_val).sub continuous_const

private theorem transfer_branch {p t : ℝ} {b m : ℕ} {f : ℝ → ℝ}
    (B : BranchData b p t m f) (M : State f (deficit b p t))
    {j : ℕ} (hj : j < b) (u v : UnitInterval) (hv : (v : ℝ) = (j + (u : ℝ)) / b) :
    transferFun B M.val v = (offset p j + B.branch j (M.val u)) / b := by
  have hb0 : (b : ℝ) ≠ 0 := by exact_mod_cast (by omega : b ≠ 0)
  have hv' : (b : ℝ) * (v : ℝ) = j + (u : ℝ) := by rw [hv, mul_div_cancel₀ _ hb0]
  let term (i : ℕ) := B.branch i (M.val (clipUnit ((b : ℝ) * v - i)))
  have ha (i : ℕ) (hi : i ∈ Finset.range j) : term i = B.branch i 1 := by
    have hii : (i : ℝ) + 1 ≤ j := by exact_mod_cast (show i + 1 ≤ j from Finset.mem_range.mp hi)
    dsimp [term]
    rw [hv', clipUnit_of_one_le (by linarith [u.property.1]), M.property.2.1]
  have hz (i : ℕ) (hi : i ∉ Finset.range (j + 1)) : term i = 0 := by
    have hii : (j : ℝ) + 1 ≤ i := by
      exact_mod_cast (show j + 1 ≤ i from le_of_not_gt (fun h => hi (Finset.mem_range.mpr h)))
    dsimp [term]
    rw [hv', clipUnit_of_nonpos (by linarith [u.property.2]), M.property.1, B.branch_zero]
  have hjterm : term j = B.branch j (M.val u) := by
    dsimp [term]
    rw [hv', add_sub_cancel_left, clipUnit_of_mem u.property]
  change (∑ i ∈ Finset.range b, term i) / b = _
  rw [← Finset.sum_subset (Finset.range_mono (show j + 1 ≤ b by omega)) (fun i _ hi => hz i hi),
    Finset.sum_range_succ, hjterm, Finset.sum_congr rfl ha, B.sum_branch_one]

private theorem transfer_mem {p t : ℝ} {b m : ℕ} {f : ℝ → ℝ}
    (hb : b = 2 * m) (hm : 2 ≤ m) (ht : 0 ≤ t)
    (hf : ∀ u ∈ Icc (1 / (b : ℝ)) 1, f u ≤ u - deficit b p t)
    (B : BranchData b p t m f) (M : State f (deficit b p t)) :
    transferFun B M.val ∈ StateSet f (deficit b p t) := by
  have hbN : 0 < b := by omega
  have hbR : (0 : ℝ) < b := by exact_mod_cast hbN
  have hd : (b : ℝ) * deficit b p t = p + b * t := by
    unfold deficit
    rw [mul_add, mul_div_cancel₀ _ hbR.ne']
  have ht0 := mul_nonneg hbR.le ht
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [transfer_branch B M hbN (clipUnit 0) (clipUnit 0) (by norm_num [clipUnit]),
      M.property.1, B.branch_zero]
    simp [offset]
  · have hb1 : (1 : ℝ) ≤ b := by exact_mod_cast hbN
    rw [transfer_branch B M (show b - 1 < b by omega) (clipUnit 1) (clipUnit 1) (by
        norm_num [clipUnit]; rw [eq_div_iff hbR.ne', Nat.cast_sub hbN]; ring),
      M.property.2.1, B.branch_one]
    have hj : (b - 1 + 1) % 2 = 0 := by omega
    simp only [offset, hj, Nat.cast_zero, mul_zero, sub_zero]
    rw [div_eq_iff hbR.ne', Nat.cast_sub hbN]
    ring
  · intro v w hvw
    change (∑ j ∈ Finset.range b, B.branch j (M.val (clipUnit ((b : ℝ) * v - j)))) / (b : ℝ) ≤
      (∑ j ∈ Finset.range b, B.branch j (M.val (clipUnit ((b : ℝ) * w - j)))) / (b : ℝ)
    have hvw' : (v : ℝ) ≤ (w : ℝ) := hvw
    exact div_le_div_of_nonneg_right (Finset.sum_le_sum fun j _ =>
      (B.branch_regular j).1 (M.property.2.2.1 (clipUnit_mono
        (sub_le_sub_right (mul_le_mul_of_nonneg_left hvw' hbR.le) _)))) hbR.le
  · intro v
    obtain ⟨j, hj, u, hv⟩ := exists_branch_coord hbN v
    rw [transfer_branch B M hj u v hv]
    obtain ⟨h1, h2, h3, h4, h5, h6⟩ := B.windows u.property
      (M.property.2.2.2 u).1 (M.property.2.2.2 u).2.1 (M.property.2.2.2 u).2.2
    have hvlo : (v : ℝ) - deficit b p t ≤ (offset p j + B.branch j (M.val u)) / b := by
      rw [le_div_iff₀ hbR, sub_mul, hv, div_mul_cancel₀ _ hbR.ne', mul_comm _ (b : ℝ), hd]
      unfold offset BranchData.branch
      split_ifs with h0 h2
      · subst j
        norm_num
        rw [hd] at h3
        linarith
      · rw [h2]
        push_cast
        linarith
      · rw [show j % 2 = 1 by omega]
        push_cast
        linarith
    refine ⟨?_, hvlo, ?_⟩
    · by_cases h0 : j = 0
      · subst j
        rw [le_div_iff₀ hbR, hv, offset]
        simp [BranchData.branch]
        exact (mul_comm _ _).trans_le h6
      · have hj1 : (1 : ℝ) ≤ j := by exact_mod_cast (show 1 ≤ j by omega)
        have hv1 : 1 / (b : ℝ) ≤ (v : ℝ) := by
          rw [hv, div_le_div_iff_of_pos_right hbR]
          linarith [u.property.1]
        exact (hf _ ⟨hv1, v.property.2⟩).trans hvlo
    · rw [div_le_iff₀ hbR, hv, div_mul_cancel₀ _ hbR.ne']
      unfold offset BranchData.branch
      split_ifs with h0 h2
      · subst j
        norm_num
        linarith [h1.1, (M.property.2.2.2 u).2.2]
      · rw [h2]
        push_cast
        linarith [h1.2, (M.property.2.2.2 u).2.2]
      · rw [show j % 2 = 1 by omega]
        push_cast
        linarith

private theorem exists_fixed_distribution {p t : ℝ} {b m : ℕ} {f : ℝ → ℝ}
    (hb : b = 2 * m) (hm : 2 ≤ m) (ht : 0 ≤ t)
    (hd0 : 0 ≤ deficit b p t)
    (hfi : ∀ u ∈ Icc (0 : ℝ) 1, f u ≤ u)
    (hfh : ∀ u ∈ Icc (1 / (b : ℝ)) 1, f u ≤ u - deficit b p t)
    (B : BranchData b p t m f) :
    ∃! M : State f (deficit b p t), ∀ j < b, ∀ u v : UnitInterval,
      (v : ℝ) = (j + (u : ℝ)) / b →
        M.val v = (offset p j + B.branch j (M.val u)) / b := by
  have hbN : 0 < b := by omega
  have hb2 : (2 : ℝ) < b := by exact_mod_cast (show 2 < b by omega)
  have hbR : (0 : ℝ) < b := by linarith
  let X := State f (deficit b p t)
  let : CompactSpace UnitInterval := isCompact_iff_compactSpace.mp isCompact_Icc
  let : CompleteSpace X := (state_closed f _).completeSpace_coe
  let : Nonempty X := ⟨⟨⟨Subtype.val, continuous_subtype_val⟩, by
    refine ⟨by norm_num [clipUnit], by norm_num [clipUnit], fun _ _ h => h, fun u => ?_⟩
    exact ⟨hfi u u.property, sub_le_self _ hd0, le_rfl⟩⟩⟩
  let T (M : X) : X := ⟨transferFun B M.val, transfer_mem hb hm ht hfh B M⟩
  let K : ℝ≥0 := Real.toNNReal (2 / (b : ℝ))
  have hK : (K : ℝ) = 2 / (b : ℝ) := Real.coe_toNNReal _ (by positivity)
  have hT : ContractingWith K T := by
    refine ⟨?_, LipschitzWith.of_dist_le_mul fun M N => ?_⟩
    · exact_mod_cast (show (K : ℝ) < 1 by rw [hK]; exact (div_lt_one hbR).mpr hb2)
    · change dist (transferFun B M.val) (transferFun B N.val) ≤ (K : ℝ) * dist M.val N.val
      refine (ContinuousMap.dist_le (by positivity)).mpr fun v => ?_
      obtain ⟨j, hj, u, hv⟩ := exists_branch_coord hbN v
      rw [transfer_branch B M hj u v hv, transfer_branch B N hj u v hv, hK, Real.dist_eq,
        ← sub_div, add_sub_add_left_eq_sub, abs_div, abs_of_pos hbR, div_mul_eq_mul_div,
        div_le_div_iff_of_pos_right hbR]
      have h := (B.branch_regular j).2.dist_le_mul (M.val u) (N.val u)
      rw [Real.dist_eq, NNReal.coe_ofNat] at h
      exact h.trans (mul_le_mul_of_nonneg_left (ContinuousMap.dist_apply_le_dist u) (by norm_num))
  let M := ContractingWith.fixedPoint T hT
  have hfix : T M = M := hT.fixedPoint_isFixedPt
  refine ⟨M, fun j hj u v hv => ?_, ?_⟩
  · have heq := congrArg (fun N : X => N.val v) hfix
    exact heq.symm.trans (transfer_branch B M hj u v hv)
  · intro N hN
    apply hT.fixedPoint_unique
    change T N = N
    apply Subtype.ext
    ext v
    obtain ⟨j, hj, u, hv⟩ := exists_branch_coord hbN v
    exact (transfer_branch B N hj u v hv).trans (hN j hj u v hv).symm


/-- The inverse image of a tail inside the unit interval is the disjoint union of its
final segments in each digit cell. -/
theorem preimage_tail {b : ℕ} (hb : 0 < b) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    Ico (0 : ℝ) 1 ∩ Tb b ⁻¹' Ico (1 - u) 1 =
      ⋃ k ∈ Finset.range b, seg b k u := by
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb
  ext y
  simp only [mem_inter_iff, mem_iUnion, exists_prop, Finset.mem_range]
  constructor
  · rintro ⟨hy, hTb⟩
    let x := (b : ℝ) * y
    let k := ⌊x⌋₊
    have hx : 0 ≤ x := mul_nonneg hbR.le hy.1
    have hk := Nat.floor_le hx
    have hh := Nat.lt_floor_add_one x
    have hxb : x < b := by
      simpa only [x, mul_one] using mul_lt_mul_of_pos_left hy.2 hbR
    have hk' : k < b := by exact_mod_cast (show (k : ℝ) < b from hk.trans_lt hxb)
    refine ⟨k, hk', ?_⟩
    have hfl : ⌊x⌋ = (k : ℤ) := Int.floor_eq_iff.mpr (by push_cast; exact ⟨hk, hh⟩)
    have hcast : (⌊x⌋ : ℝ) = k := by rw [hfl, Int.cast_natCast]
    have hlow : 1 - u ≤ Int.fract x := hTb.1
    rw [Int.fract, hcast] at hlow
    exact ⟨(div_le_iff₀ hbR).mpr (by dsimp [x] at hlow; nlinarith),
      (lt_div_iff₀ hbR).mpr (by dsimp [x] at hh; nlinarith)⟩
  · rintro ⟨k, hk, hy⟩
    have hk' : (k : ℝ) + 1 ≤ b := by exact_mod_cast (show k + 1 ≤ b by omega)
    refine ⟨⟨?_, hy.2.trans_le ((div_le_one hbR).mpr hk')⟩, seg_subset_preimage hb hu k hy⟩
    exact (div_nonneg (by linarith [hu.2, Nat.cast_nonneg (α := ℝ) k]) hbR.le).trans hy.1

theorem preimage_tail_disjoint {b : ℕ} (hb : 0 < b) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    (↑(Finset.range b) : Set ℕ).PairwiseDisjoint (fun k => seg b k u) :=
  pairwiseDisjoint_of_floor _ (seg_floor hb hu) _

private theorem restrict_probability {μ : Measure ℝ} [IsProbabilityMeasure μ]
    (h : μ (Ico (0 : ℝ) 1) = 1) {s : Set ℝ} (hs : MeasurableSet s) :
    μ (Ico (0 : ℝ) 1 ∩ s) = μ s := by
  have h' := μ.measure_inter_eq_of_measure_eq (t := Ico 0 1) (u := univ) hs
    (by rw [h, measure_univ]) (subset_univ _) (measure_ne_top _ _)
  simpa only [univ_inter] using h'

/-- The Appendix D construction realizes the upper comparison for the entire increasing
branch of Ψ, including the threshold at parameter zero. -/
theorem exists_appendixD_measure {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) {t : ℝ}
    (ht : 0 ≤ t) (htop : t ≤ (b : ℝ)⁻¹ ^ 2) :
    ∃ μ : Measure ℝ, IsProbabilityMeasure μ ∧ NoAtoms μ ∧
      μ (Ico 0 1) = 1 ∧ MeasurePreserving (Tb b) μ μ ∧
      parityContrast b μ = P_crit m + Psi b m t ∧
      HasDiscrepancyBound μ ((P_crit m + Psi b m t) / b + t) := by
  have hbN : 0 < b := by omega
  have hb1 : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hb0 : (0 : ℝ) < b := by linarith
  have hbR : (b : ℝ) = 2 * (m : ℝ) := by exact_mod_cast hb
  let p := P_crit m + Psi b m t
  let d := deficit b p t
  let f := forcing b m t
  have hc := (crit_facts (by omega : 1 ≤ m)).1
  have hcc : (m : ℝ) / (b - 1) = c_crit m := by rw [hbR, c_crit]
  have hc1 : c_crit m ≤ 1 := (crit_facts (by omega : 1 ≤ m)).2.2.2.2.2.2.1
  have hμ0 : f 0 = 0 := forcing_zero_of_le hb1 ht (by positivity)
  have hfr : f (1 / b) = 1 / (b : ℝ) - d := by
    change forcing b m t (1 / b) = _
    rw [forcing_r hb1 ht]
    have hq : (m : ℝ) * (1 / ((b : ℝ) * (b - 1))) = c_crit m / (b : ℝ) := by
      rw [← hcc]
      have hne : (b : ℝ) - 1 ≠ 0 := by linarith
      field_simp
    have hd : d = P_crit m / (b : ℝ) + m * S b t := by
      dsimp [d, deficit, p, Psi]
      field_simp
      ring
    rw [hd, mul_sub, hq, hc]
    ring
  have hfi (u : ℝ) (hu : u ∈ Icc (0 : ℝ) 1) : f u ≤ u := by
    have hx := (forcing_incr (m := m) hb1 ht hu.1).2
    change f u - f 0 ≤ _ at hx
    rw [hμ0, hcc, sub_zero, sub_zero] at hx
    exact hx.trans (mul_le_of_le_one_left hu.1 hc1)
  have hfh (u : ℝ) (hu : u ∈ Icc (1 / (b : ℝ)) 1) : f u ≤ u - d := by
    have hx := (forcing_incr (m := m) hb1 ht hu.1).2
    change f u - f (1 / b) ≤ _ at hx
    rw [hfr, hcc] at hx
    linarith [mul_le_of_le_one_left (sub_nonneg.mpr hu.1) hc1]
  have hr : 1 / (b : ℝ) ∈ Icc (0 : ℝ) 1 := ⟨by positivity, (div_le_one hb0).mpr hb1.le⟩
  have hd0 : 0 ≤ d := by linarith [hfi _ hr]
  obtain ⟨B⟩ := exists_branches hm hbR ht htop
  obtain ⟨M, hM, _⟩ := exists_fixed_distribution hb hm ht hd0 hfi hfh B
  let MM (x : ℝ) := M.val (clipUnit x)
  have hMM0 : MM 0 = 0 := M.property.1
  have hMM1 : MM 1 = 1 := M.property.2.1
  have hMMmono : Monotone MM := M.property.2.2.1.comp clipUnit_mono
  have hMMcont : Continuous MM := M.val.continuous.comp clipUnit_continuous
  have hMMcone {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) : u - d ≤ MM u ∧ MM u ≤ u := by
    unfold MM
    rw [clipUnit_of_mem hu]
    exact (M.property.2.2.2 ⟨u, hu⟩).2
  have hbranch (j : ℕ) (hj : j < b) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
      MM ((j + u) / b) = (offset p j + B.branch j (MM u)) / b := by
    have hju : (j + u) / (b : ℝ) ∈ Icc (0 : ℝ) 1 := by
      have hj' : (j : ℝ) + 1 ≤ b := by exact_mod_cast (show j + 1 ≤ b by omega)
      exact ⟨by positivity [hu.1], (div_le_one hb0).mpr (by linarith [hu.2])⟩
    unfold MM
    rw [clipUnit_of_mem hu, clipUnit_of_mem hju]
    exact hM j hj _ _ rfl
  let FF (x : ℝ) := 1 - MM (1 - x)
  have hFcont : Continuous FF := continuous_const.sub (hMMcont.comp
    (continuous_const.sub continuous_id))
  have hFmono : Monotone FF := fun x y h => sub_le_sub_left
    (hMMmono (sub_le_sub_left h _)) _
  let F : StieltjesFunction ℝ := ⟨FF, hFmono, fun x =>
    hFcont.continuousAt.continuousWithinAt⟩
  have hF0 {x : ℝ} (hx : x ≤ 0) : F x = 0 := by
    change 1 - M.val (clipUnit (1 - x)) = 0
    rw [clipUnit_of_one_le (by linarith), M.property.2.1, sub_self]
  have hF1 {x : ℝ} (hx : 1 ≤ x) : F x = 1 := by
    change 1 - M.val (clipUnit (1 - x)) = 1
    rw [clipUnit_of_nonpos (by linarith), M.property.1, sub_zero]
  have hlim0 : Tendsto F atBot (𝓝 0) :=
    tendsto_const_nhds.congr' (eventually_atBot.mpr ⟨0, fun _ hx => (hF0 hx).symm⟩)
  have hlim1 : Tendsto F atTop (𝓝 1) :=
    tendsto_const_nhds.congr' (eventually_atTop.mpr ⟨1, fun _ hx => (hF1 hx).symm⟩)
  let μ := F.measure
  let : IsProbabilityMeasure μ := F.isProbabilityMeasure hlim0 hlim1
  have hleft (x : ℝ) : Function.leftLim F x = F x := hFcont.continuousAt.continuousWithinAt.leftLim_eq
  have hI (s v : ℝ) : μ (Ico s v) = ENNReal.ofReal (F v - F s) := by
    rw [show μ (Ico s v) = F.measure (Ico s v) by rfl, F.measure_Ico, hleft, hleft]
  have hreal (s v : ℝ) (hsv : s ≤ v) : μ.real (Ico s v) = MM (1 - s) - MM (1 - v) := by
    rw [measureReal_def, hI, ENNReal.toReal_ofReal (sub_nonneg.mpr (hFmono hsv))]
    change (1 - MM (1 - v)) - (1 - MM (1 - s)) = _
    ring
  have hunit : μ (Ico 0 1) = 1 := by rw [hI, hF0 le_rfl, hF1 le_rfl, sub_zero, ENNReal.ofReal_one]
  have hnoatom : NoAtoms μ := by
    refine NoAtoms.mk' fun s hs hμs => ?_
    let J (x : ℝ) := μ.real (s ∩ Iio x)
    have hInc {x y : ℝ} (hxy : x ≤ y) : 0 ≤ J y - J x ∧ J y - J x ≤ F y - F x := by
      have heq : s ∩ Iio y = (s ∩ Iio x) ∪ (s ∩ Ico x y) := by
        rw [← Iio_union_Ico_eq_Iio hxy, inter_union_distrib_left]
      have hdis : Disjoint (s ∩ Iio x) (s ∩ Ico x y) :=
        Set.disjoint_left.mpr fun _ h₁ h₂ => (not_le.mpr h₁.2) h₂.2.1
      have hsplit : J y = J x + μ.real (s ∩ Ico x y) := by
        dsimp [J]
        rw [heq, measureReal_union hdis (hs.inter measurableSet_Ico)]
      rw [hsplit, add_sub_cancel_left]
      refine ⟨measureReal_nonneg, ?_⟩
      have hle := measureReal_mono (μ := μ) (inter_subset_right : s ∩ Ico x y ⊆ Ico x y)
      have he : μ.real (Ico x y) = F y - F x := by
        rw [measureReal_def, hI, ENNReal.toReal_ofReal (sub_nonneg.mpr (hFmono hxy))]
      rwa [he] at hle
    have hdist (x y : ℝ) : dist (J x) (J y) ≤ dist (F x) (F y) := by
      rw [Real.dist_eq, Real.dist_eq]
      rcases le_total y x with h | h
      · rw [abs_of_nonneg (hInc h).1, abs_of_nonneg (sub_nonneg.mpr (hFmono h))]
        exact (hInc h).2
      · rw [abs_sub_comm (J x), abs_sub_comm (F x),
          abs_of_nonneg (hInc h).1, abs_of_nonneg (sub_nonneg.mpr (hFmono h))]
        exact (hInc h).2
    have hJ : Continuous J := by
      refine continuous_iff_continuousAt.mpr fun x => Metric.continuousAt_iff.mpr fun ε hε => ?_
      obtain ⟨δ, hδ, h⟩ := Metric.continuousAt_iff.mp (hFcont.continuousAt (x := x)) ε hε
      exact ⟨δ, hδ, fun y hy => (hdist y x).trans_lt (h hy)⟩
    have hJ0 : J 0 = 0 := by
      have he : Ico (0 : ℝ) 1 ∩ (s ∩ Iio 0) = ∅ := by
        rw [eq_empty_iff_forall_notMem]
        intro x h
        exact (not_le.mpr h.2.2) h.1.1
      dsimp only [J]
      rw [measureReal_def, ← restrict_probability hunit (hs.inter measurableSet_Iio),
        he, measure_empty, ENNReal.toReal_zero]
    have hJ1 : J 1 = μ.real s := by
      have he : Ico (0 : ℝ) 1 ∩ (s ∩ Iio 1) = Ico 0 1 ∩ s :=
        Set.ext fun x => ⟨fun h => ⟨h.1, h.2.1⟩, fun h => ⟨h.1, h.2, h.1.2⟩⟩
      dsimp only [J]
      rw [measureReal_def, ← restrict_probability hunit (hs.inter measurableSet_Iio),
        he, restrict_probability hunit hs, ← measureReal_def]
    have hsreal : 0 < μ.real s := ENNReal.toReal_pos hμs.ne' (measure_ne_top _ _)
    obtain ⟨x, _, hx⟩ := intermediate_value_Icc zero_le_one hJ.continuousOn
      (show μ.real s / 2 ∈ Icc (J 0) (J 1) by rw [hJ0, hJ1]; exact ⟨by linarith, by linarith⟩)
    refine ⟨s ∩ Iio x, inter_subset_left, ?_, ?_⟩
    · have hp : 0 < J x := by linarith
      exact (ENNReal.toReal_pos_iff.mp hp).1
    · apply (ENNReal.toReal_lt_toReal (measure_ne_top _ _) (measure_ne_top _ _)).mp
      change J x < μ.real s
      linarith
  have htail {u : ℝ} (hu : 0 ≤ u) : μ.real (Ico (1 - u) 1) = MM u := by
    rw [hreal _ _ (by linarith), sub_sub_cancel, sub_self, hMM0, sub_zero]
  have hseg (j : ℕ) (hj : j < b) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
      μ.real (seg b (b - 1 - j) u) = B.branch j (MM u) / b := by
    have hj0 : j ≤ b - 1 := by omega
    unfold seg
    rw [hreal _ _ (div_le_div_of_nonneg_right (by linarith [hu.1]) hb0.le)]
    push_cast [Nat.cast_sub hj0, Nat.cast_sub hbN]
    have h1 : 1 - ((b : ℝ) - 1 - j + 1 - u) / (b : ℝ) = (j + u) / b := by
      field_simp
      ring
    have h2 : 1 - ((b : ℝ) - 1 - j + 1) / (b : ℝ) = (j + 0) / b := by
      field_simp
      ring
    rw [h1, h2, hbranch j hj hu, hbranch j hj ⟨le_rfl, zero_le_one⟩, hMM0, B.branch_zero]
    ring
  let ν := μ.map (Tb b)
  have hTm := measurable_Tb b
  let : IsProbabilityMeasure ν := ⟨by
    change μ.map (Tb b) univ = 1
    rw [Measure.map_apply hTm MeasurableSet.univ, preimage_univ, measure_univ]⟩
  have hνunit : ν (Ico 0 1) = 1 := by
    rw [show ν (Ico 0 1) = μ.map (Tb b) (Ico 0 1) by rfl, Measure.map_apply hTm measurableSet_Ico]
    have h : Tb b ⁻¹' Ico 0 1 = univ := by
      ext x
      exact iff_true_intro ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩
    rw [h, measure_univ]
  have hpush {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) : ν (Ico (1 - u) 1) = μ (Ico (1 - u) 1) := by
    have hsplit := restrict_probability hunit (hTm measurableSet_Ico :
      MeasurableSet (Tb b ⁻¹' Ico (1 - u) 1))
    apply (ENNReal.toReal_eq_toReal_iff' (measure_ne_top _ _) (measure_ne_top _ _)).mp
    rw [show ν (Ico (1 - u) 1) = μ.map (Tb b) (Ico (1 - u) 1) by rfl,
      Measure.map_apply hTm measurableSet_Ico, ← hsplit, ← measureReal_def, ← measureReal_def,
      preimage_tail hbN hu, measureReal_biUnion_finset (preimage_tail_disjoint hbN hu)
        (fun _ _ => measurableSet_Ico), ← Finset.sum_range_reflect]
    have hbalance : ∑ i ∈ Finset.range b, B.branch i (MM u) = b * MM u := by
      have heq := congrArg (fun n : ℕ => ∑ i ∈ Finset.range n, B.branch i (MM u)) hb
      exact heq.trans (B.sum_branch (by omega : 1 ≤ m) _)
    rw [Finset.sum_congr rfl (fun j hj => by
      simpa only [Nat.sub_sub] using hseg j (Finset.mem_range.mp hj) hu), htail hu.1]
    simp_rw [div_eq_mul_inv, ← Finset.sum_mul, hbalance]
    exact mul_div_cancel_left₀ _ hb0.ne'
  have hinv : MeasurePreserving (Tb b) μ μ := by
    refine ⟨hTm, Measure.ext_of_Ici ν μ fun s => ?_⟩
    rw [← restrict_probability hνunit measurableSet_Ici, ← restrict_probability hunit measurableSet_Ici]
    by_cases hs : s ≤ 0
    · have heq : Ico (0 : ℝ) 1 ∩ Ici s = Ico 0 1 :=
        inter_eq_left.mpr fun _ hx => hs.trans hx.1
      rw [heq, hνunit, hunit]
    by_cases hs' : 1 ≤ s
    · have heq : Ico (0 : ℝ) 1 ∩ Ici s = ∅ := by
        rw [eq_empty_iff_forall_notMem]
        intro x hx
        exact (not_le.mpr hx.1.2) (hs'.trans hx.2)
      simp only [heq, measure_empty]
    · have heq : Ico (0 : ℝ) 1 ∩ Ici s = Ico s 1 := by
        ext x
        exact ⟨fun h => ⟨h.2, h.1.2⟩, fun h => ⟨⟨(le_of_not_ge hs).trans h.1, h.2⟩, h.1⟩⟩
      rw [heq]
      have hu : 1 - s ∈ Icc (0 : ℝ) 1 := ⟨by linarith, by linarith⟩
      simpa only [sub_sub_cancel] using hpush hu
  have hcell (k : ℕ) (hk : k < b) :
      μ.real (cell b k) = (1 - p * ((b - 1 - k + 1) % 2 : ℕ) +
        p * ((b - 1 - k) % 2 : ℕ)) / b := by
    have hj : b - 1 - k < b := by omega
    have heq : b - 1 - (b - 1 - k) = k := by omega
    have ht := hseg (b - 1 - k) hj (u := 1) ⟨zero_le_one, le_rfl⟩
    rw [heq, hMM1, B.branch_one] at ht
    simpa only [seg, cell, add_sub_cancel_right] using ht
  refine ⟨μ, inferInstance, hnoatom, hunit, hinv, ?_, ?_⟩
  · rw [parityContrast_eq_pairs hb]
    have hpair (j : ℕ) (hj : j ∈ Finset.range m) :
        μ.real (cell b (2 * j)) - μ.real (cell b (2 * j + 1)) = 2 * p / b := by
      have hj' := Finset.mem_range.mp hj
      rw [hcell _ (by omega), hcell _ (by omega),
        show (b - 1 - 2 * j + 1) % 2 = 0 by omega, show (b - 1 - 2 * j) % 2 = 1 by omega,
        show (b - 1 - (2 * j + 1) + 1) % 2 = 1 by omega,
        show (b - 1 - (2 * j + 1)) % 2 = 0 by omega]
      push_cast
      ring
    rw [Finset.sum_congr rfl hpair, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    change (m : ℝ) * (2 * p / (b : ℝ)) = p
    rw [hbR]
    field_simp
  · intro s v hs hsv hv
    change |μ.real (Ico s v) - (v - s)| ≤ d
    rw [hreal _ _ hsv, abs_le]
    have h1 := hMMcone (u := 1 - s) ⟨by linarith, by linarith⟩
    have h2 := hMMcone (u := 1 - v) ⟨by linarith, by linarith⟩
    constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]


/-! ## Optimal excess and inverse comparisons -/

@[simp] theorem Phi_zero {b : ℝ} (hb : 1 < b) (m : ℕ) : Phi b m 0 = 0 := by
  simp [Phi, S_zero hb]

@[simp] theorem PhiTilde_zero {b : ℝ} (hb : 1 < b) (m : ℕ) : PhiTilde b m 0 = 0 := by
  simp [PhiTilde, S_zero hb]

@[simp] theorem Psi_zero {b : ℝ} (hb : 1 < b) (m : ℕ) : Psi b m 0 = 0 := by
  simp [Psi, S_zero hb]

theorem PhiTilde_continuousOn {b : ℝ} (hb : 1 < b) {m : ℕ} (hm : 1 ≤ m) :
    ContinuousOn (PhiTilde b m) (Ici 0) := by
  have hM : (1 : ℝ) ≤ m := by exact_mod_cast hm
  have hc : 0 < b + (m : ℝ) - 1 := by linarith
  have h : Continuous (fun t : ℝ => b * m * t / (b + m - 1)) :=
    (continuous_const.mul continuous_id).div_const _
  exact (continuous_const.mul continuous_id).continuousOn.add (continuousOn_const.mul
    ((S_continuousOn hb).comp h.continuousOn fun _ ht =>
      div_nonneg (mul_nonneg (by positivity) ht) hc.le))

theorem Psi_le_PhiTilde {b t : ℝ} {m : ℕ} (hb : 1 < b) (hm : 1 ≤ m) (ht : 0 ≤ t) :
    Psi b m t ≤ PhiTilde b m t := by
  have hb0 : 0 < b := by linarith
  have h := sum_clipped_slacks hb hm (s := fun _ => t) (T := (m : ℝ) * t)
    (fun _ _ => ht) (by simp)
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Nat.cast_sub hm, Nat.cast_one] at h
  have hh := mul_le_mul_of_nonneg_left h hb0.le
  rw [← mul_assoc, mul_div_cancel₀ _ hb0.ne'] at hh
  simp only [← mul_assoc] at hh
  unfold Psi PhiTilde
  linarith [mul_nonneg hb0.le ht]

/-- Admissible excess discrepancy bounds at parity P + δ. -/
def excessSet (b m : ℕ) (δ : ℝ) : Set ℝ :=
  {x | ∃ μ : Measure ℝ, IsProbabilityMeasure μ ∧ μ (Ico 0 1) = 1 ∧
    MeasurePreserving (Tb b) μ μ ∧ parityContrast b μ = P_crit m + δ ∧
    HasDiscrepancyBound μ (parityContrast b μ / b + x)}

/-- The infimum of admissible excess discrepancy bounds at parity P + δ. -/
noncomputable def eta (b m : ℕ) (δ : ℝ) : ℝ := sInf (excessSet b m δ)

private theorem excessSet_nonneg {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) {δ x : ℝ}
    (hx : x ∈ excessSet b m δ) : 0 ≤ x := by
  obtain ⟨μ, _, _, _, _, hD⟩ := hx
  linarith [parity_discrepancy_lower hb (by omega : 1 ≤ m) μ hD,
    div_le_div_of_nonneg_right (le_abs_self (parityContrast b μ)) (by positivity : (0 : ℝ) ≤ b)]

private theorem excessSet_bdd {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) (δ : ℝ) :
    BddBelow (excessSet b m δ) := ⟨0, fun _ => excessSet_nonneg hb hm⟩

private theorem appendix_excess_mem {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) {t : ℝ}
    (ht : 0 ≤ t) (hT : t ≤ (b : ℝ)⁻¹ ^ 2) :
    t ∈ excessSet b m (Psi b m t) := by
  obtain ⟨μ, hprob, _, hunit, hT, hp, hD⟩ := exists_appendixD_measure hb hm ht hT
  exact ⟨μ, hprob, hunit, hT, hp, hp.symm ▸ hD⟩

theorem eta_zero {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) : eta b m 0 = 0 := by
  have hb1 : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have h0 : (0 : ℝ) ∈ excessSet b m 0 := by
    simpa only [Psi_zero hb1] using appendix_excess_mem hb hm le_rfl (by positivity)
  exact le_antisymm (csInf_le (excessSet_bdd hb hm 0) h0)
    (le_csInf ⟨0, h0⟩ fun _ => excessSet_nonneg hb hm)

/-- The inverse of a strictly increasing continuous comparison on the interval from zero
to r, evaluated on its image. -/
noncomputable def comparisonInverse (F : ℝ → ℝ) (r δ : ℝ) : ℝ :=
  sInf {t | t ∈ Icc (0 : ℝ) r ∧ δ ≤ F t}

private theorem inverse_at_value {F : ℝ → ℝ} {r x : ℝ} (hx : x ∈ Icc (0 : ℝ) r)
    (hmono : StrictMonoOn F (Icc 0 r)) : comparisonInverse F r (F x) = x := by
  have hx' : x ∈ {t | t ∈ Icc (0 : ℝ) r ∧ F x ≤ F t} := ⟨hx, le_rfl⟩
  have hmin (t : ℝ) (ht : t ∈ {t | t ∈ Icc (0 : ℝ) r ∧ F x ≤ F t}) : x ≤ t := by
    exact le_of_not_gt fun h => (not_le.mpr (hmono ht.1 hx h)) ht.2
  exact le_antisymm (csInf_le ⟨x, hmin⟩ hx') (le_csInf ⟨x, hx'⟩ hmin)

theorem comparisonInverse_spec {F : ℝ → ℝ} {r δ : ℝ} (hr : 0 ≤ r) (hF : F 0 = 0)
    (hc : ContinuousOn F (Icc 0 r)) (hm : StrictMonoOn F (Icc 0 r))
    (hδ : δ ∈ Icc (0 : ℝ) (F r)) :
    comparisonInverse F r δ ∈ Icc (0 : ℝ) r ∧ F (comparisonInverse F r δ) = δ := by
  obtain ⟨t, ht, rfl⟩ := intermediate_value_Icc hr hc (by rwa [hF] :
    δ ∈ Icc (F 0) (F r))
  rw [inverse_at_value ht hm]
  exact ⟨ht, rfl⟩

/-- The three inverse comparisons on the entire range of the construction above the threshold. -/
theorem inverse_sandwich {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) {δ : ℝ} (hδ : 0 < δ)
    (hδtop : δ ≤ Psi b m ((b : ℝ)⁻¹ ^ 2)) :
    let r := (b : ℝ)⁻¹ ^ 2
    comparisonInverse (Phi b m) r δ ≤ comparisonInverse (PhiTilde b m) r δ ∧
    comparisonInverse (PhiTilde b m) r δ ≤ eta b m δ ∧
    eta b m δ ≤ comparisonInverse (Psi b m) r δ := by
  dsimp only
  let r := (b : ℝ)⁻¹ ^ 2
  have hr : 0 ≤ r := by positivity
  have hb1 : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hsub : Icc (0 : ℝ) r ⊆ Ici 0 := fun _ hx => hx.1
  have hm1 : 1 ≤ m := by omega
  have hsP := comparisonInverse_spec hr (Psi_zero hb1 m)
    ((Psi_continuousOn hb1 m).mono hsub) (Psi_strictMonoOn hb1 hm) ⟨hδ.le, hδtop⟩
  have hsT := comparisonInverse_spec hr (PhiTilde_zero hb1 m)
    ((PhiTilde_continuousOn hb1 hm1).mono hsub) ((PhiTilde_strictMonoOn hb1 hm).mono hsub)
    ⟨hδ.le, hδtop.trans (Psi_le_PhiTilde hb1 hm1 hr)⟩
  have hsF := comparisonInverse_spec hr (Phi_zero hb1 m)
    ((Phi_continuousOn hb1 m).mono hsub) ((Phi_strictMonoOn hb1 hm).mono hsub)
    ⟨hδ.le, hδtop.trans ((Psi_le_PhiTilde hb1 hm1 hr).trans (PhiTilde_le_Phi hb1 hm1 hr))⟩
  have htmem : comparisonInverse (Psi b m) r δ ∈ excessSet b m δ := by
    have h := appendix_excess_mem hb hm hsP.1.1 hsP.1.2
    rw [hsP.2] at h
    exact h
  refine ⟨?_, le_csInf ⟨_, htmem⟩ ?_, csInf_le (excessSet_bdd hb hm δ) htmem⟩
  · apply le_of_not_gt
    intro hn
    have hlt := Phi_strictMonoOn hb1 hm hsT.1.1 hsF.1.1 hn
    linarith [PhiTilde_le_Phi hb1 hm1 hsT.1.1, hsF.2, hsT.2]
  · rintro x ⟨μ, hprob, hunit, hT, hp, hD⟩
    let : IsProbabilityMeasure μ := hprob
    have hx := (excess_pos_and_lower hb hm μ hT hunit hδ hp hD).1
    have hl := excess_lower_tilde hb hm μ hT hunit hp hD
    apply le_of_not_gt
    intro hn
    have ht := PhiTilde_strictMonoOn hb1 hm hx.le hsT.1.1 hn
    rw [hsT.2] at ht
    exact ht.not_ge hl


/-! ## The sharp right-hand asymptotic -/

private noncomputable def logScale (b x : ℝ) : ℝ := Real.logb b (1 / x)

private theorem logScale_tendsto {b : ℝ} (hb : 1 < b) :
    Tendsto (logScale b) (𝓝[>] (0 : ℝ)) atTop := by
  unfold logScale
  simpa only [one_div, Function.comp_def] using
    (Real.tendsto_logb_atTop hb).comp (tendsto_inv_nhdsGT_zero (𝕜 := ℝ))

private theorem eventually_right_lt {a : ℝ} (ha : 0 < a) :
    ∀ᶠ x in 𝓝[>] (0 : ℝ), x < a :=
  (eventually_lt_nhds ha).filter_mono nhdsWithin_le_nhds

/-- Bounds for the logarithmic growth of the reciprocal-power sum. -/
theorem S_log_bounds {b t : ℝ} (hb : 2 ≤ b) (ht : 0 < t) (htop : t ≤ b⁻¹ ^ 2) :
    (Real.logb b (1 / t) - 2) * t ≤ S b t ∧
      S b t ≤ (Real.logb b (1 / t) + 1) * t := by
  have hb1 : 1 < b := by linarith
  classical
  have hex : ∃ K : ℕ, b⁻¹ ^ (K + 2) < t := by
    obtain ⟨k, hk⟩ := exists_pow_lt_of_lt_one ht (inv_lt_one_of_base hb1)
    exact ⟨k, (invpow_antitone hb1 (show k ≤ k + 2 by omega)).trans_lt hk⟩
  let K := Nat.find hex
  have hl : b⁻¹ ^ (K + 2) < t := Nat.find_spec hex
  have hK0 : 0 < K := by
    by_contra! h
    have hh : K = 0 := by omega
    rw [hh] at hl
    exact (not_lt.mpr htop) hl
  have hu : t ≤ b⁻¹ ^ (K + 1) := by
    have ha : K - 1 < K := by omega
    have hh : K - 1 + 2 = K + 1 := by omega
    have h := Nat.find_min hex ha
    rw [hh] at h
    exact le_of_not_gt h
  have hpow (n : ℕ) : Real.logb b (b⁻¹ ^ n) = -(n : ℝ) := by
    rw [Real.logb_pow, Real.logb_inv, Real.logb_self_eq_one hb1]
    ring
  have h1 := Real.logb_lt_logb hb1 (show 0 < b⁻¹ ^ (K + 2) by positivity) hl
  have h2 := Real.logb_le_logb_of_le hb1 ht hu
  rw [hpow] at h1 h2
  push_cast at h1 h2
  have hlog : Real.logb b (1 / t) = -Real.logb b t := by rw [one_div, Real.logb_inv]
  have hf : 1 / (b ^ (K + 1) * (b - 1)) ≤ 2 * t := by
    have h := mul_le_mul_of_nonneg_right (show b / (b - 1) ≤ 2 by
      rw [div_le_iff₀ (by linarith : 0 < b - 1)]; linarith) (show 0 ≤ b⁻¹ ^ (K + 2) by positivity)
    have heq : (b / (b - 1)) * b⁻¹ ^ (K + 2) = 1 / (b ^ (K + 1) * (b - 1)) := by
      have hne : b - 1 ≠ 0 := by linarith
      rw [pow_succ b⁻¹ (K + 1), inv_pow]
      field_simp
    rw [heq] at h
    linarith
  rw [S_eq_linear hb1 K hl.le hu, hlog]
  constructor
  · linarith [mul_le_mul_of_nonneg_right (show -Real.logb b t - 2 ≤ K by linarith) ht.le,
      show 0 ≤ 1 / (b ^ (K + 1) * (b - 1)) by positivity]
  · linarith [mul_le_mul_of_nonneg_right (show (K : ℝ) + 2 ≤ -Real.logb b t + 1 by linarith) ht.le]

private theorem S_ratio_tendsto {b : ℝ} (hb : 2 ≤ b) :
    Tendsto (fun t => S b t / (t * logScale b t)) (𝓝[>] (0 : ℝ)) (𝓝 1) := by
  have hb1 : 1 < b := by linarith
  have hH := logScale_tendsto hb1
  have hlow : Tendsto (fun t => 1 - 2 / logScale b t) (𝓝[>] (0 : ℝ)) (𝓝 1) := by
    simpa only [sub_zero] using tendsto_const_nhds.sub (hH.const_div_atTop (2 : ℝ))
  have hup : Tendsto (fun t => 1 + 1 / logScale b t) (𝓝[>] (0 : ℝ)) (𝓝 1) := by
    simpa only [add_zero] using tendsto_const_nhds.add (hH.const_div_atTop (1 : ℝ))
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hlow hup ?_ ?_
  · filter_upwards [self_mem_nhdsWithin, eventually_right_lt (show 0 < b⁻¹ ^ 2 by positivity),
      (tendsto_atTop.mp hH) 1] with t ht ht' hpos
    have ht0 : 0 < t := ht
    have h := (S_log_bounds hb ht0 ht'.le).1
    have hh : 0 < logScale b t := by linarith
    rw [le_div_iff₀ (mul_pos ht0 hh)]
    have he : (1 - 2 / logScale b t) * (t * logScale b t) = (logScale b t - 2) * t := by
      field_simp
    rw [he]
    exact h
  · filter_upwards [self_mem_nhdsWithin, eventually_right_lt (show 0 < b⁻¹ ^ 2 by positivity),
      (tendsto_atTop.mp hH) 1] with t ht ht' hpos
    have ht0 : 0 < t := ht
    have h := (S_log_bounds hb ht0 ht'.le).2
    have hh : 0 < logScale b t := by linarith
    rw [div_le_iff₀ (mul_pos ht0 hh)]
    have he : (1 + 1 / logScale b t) * (t * logScale b t) = (logScale b t + 1) * t := by
      field_simp
    rw [he]
    exact h

private theorem comparison_ratio {b : ℝ} (hb : 2 ≤ b) (a c : ℝ) :
    Tendsto (fun t => (a * t + c * S b t) / (t * logScale b t)) (𝓝[>] (0 : ℝ)) (𝓝 c) := by
  have hH := logScale_tendsto (show 1 < b by linarith)
  have h := (hH.const_div_atTop a).add ((S_ratio_tendsto hb).const_mul c)
  simp only [mul_one, zero_add] at h
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin, (tendsto_atTop.mp hH) 1] with t ht hpos
  have ht0 : 0 < t := ht
  have hh : 0 < logScale b t := by linarith
  field_simp

private theorem inverse_ratio {b r k c : ℝ} {F : ℝ → ℝ} (hb : 1 < b) (hr : 0 < r)
    (hk : 0 < k) (hc : 0 < c) (hF0 : F 0 = 0)
    (hFcont : ContinuousOn F (Icc 0 r)) (hFmono : StrictMonoOn F (Icc 0 r))
    (hFlinear : ∀ t ∈ Icc 0 r, k * t ≤ F t)
    (hF : Tendsto (fun t => F t / (t * logScale b t)) (𝓝[>] (0 : ℝ)) (𝓝 c)) :
    Tendsto (fun δ => comparisonInverse F r δ * logScale b δ / δ)
      (𝓝[>] (0 : ℝ)) (𝓝 (1 / c)) := by
  let L := 𝓝[>] (0 : ℝ)
  let v := comparisonInverse F r
  have hFr : 0 < F r := (mul_pos hk hr).trans_le (hFlinear r ⟨hr.le, le_rfl⟩)
  have hspec : ∀ᶠ δ in L, v δ ∈ Icc (0 : ℝ) r ∧ F (v δ) = δ ∧ 0 < v δ := by
    filter_upwards [self_mem_nhdsWithin, eventually_right_lt hFr] with δ hδ hδ'
    have hδ0 : 0 < δ := hδ
    obtain ⟨h1, h2⟩ := comparisonInverse_spec hr.le hF0 hFcont hFmono ⟨hδ0.le, hδ'.le⟩
    refine ⟨h1, h2, lt_of_le_of_ne h1.1 ?_⟩
    intro hz
    change F (v δ) = δ at h2
    rw [← hz, hF0] at h2
    exact hδ0.ne' h2.symm
  have hv : Tendsto v L L := by
    refine tendsto_nhdsWithin_iff.mpr ⟨?_, hspec.mono fun _ h => h.2.2⟩
    have hδ : Tendsto (fun δ : ℝ => δ / k) L (𝓝 0) := by
      have hi : Tendsto (fun δ : ℝ => δ) L (𝓝 0) := tendsto_id.mono_left nhdsWithin_le_nhds
      simpa only [zero_div] using hi.div_const k
    refine squeeze_zero' (hspec.mono fun _ h => h.1.1) ?_ hδ
    exact hspec.mono fun δ h => (le_div_iff₀ hk).mpr (by
      rw [mul_comm]; exact (hFlinear _ h.1).trans_eq h.2.1)
  let H (δ : ℝ) := logScale b (v δ)
  let Q (δ : ℝ) := F (v δ) / (v δ * H δ)
  have hH : Tendsto H L atTop := (logScale_tendsto hb).comp hv
  have hQ : Tendsto Q L (𝓝 c) := hF.comp hv
  have hLogH : Tendsto (fun δ => Real.logb b (H δ) / H δ) L (𝓝 0) := by
    have h : Tendsto (fun x => Real.logb b x / x) atTop (𝓝 0) := by
      simpa using Real.tendsto_pow_logb_div_mul_add_atTop (b := b) 1 0 1 one_ne_zero
    exact h.comp hH
  have hLogQ : Tendsto (fun δ => Real.logb b (Q δ) / H δ) L (𝓝 0) :=
    ((Real.continuousAt_logb hc.ne').tendsto.comp hQ).div_atTop hH
  have hlog : Tendsto (fun δ => logScale b δ / H δ) L (𝓝 1) := by
    have hconst : Tendsto (fun _ : ℝ => (1 : ℝ)) L (𝓝 1) := tendsto_const_nhds
    have h := (hconst.sub hLogH).sub hLogQ
    simp only [sub_zero] at h
    refine h.congr' ?_
    filter_upwards [hspec, self_mem_nhdsWithin, (tendsto_atTop.mp hH) 1] with δ hs hδ hHδ
    have hδ0 : 0 < δ := hδ
    have hv0 : 0 < v δ := hs.2.2
    have hH0 : 0 < H δ := by linarith
    have hQ0 : 0 < Q δ := by
      dsimp [Q]
      rw [hs.2.1]
      exact div_pos hδ0 (mul_pos hv0 hH0)
    have hf : v δ * H δ * Q δ = δ := by
      dsimp [Q]
      rw [mul_div_cancel₀ _ (mul_pos hv0 hH0).ne', hs.2.1]
    have he : logScale b δ = H δ - Real.logb b (H δ) - Real.logb b (Q δ) := by
      have hHv : H δ = -Real.logb b (v δ) := by simp only [H, logScale, one_div, Real.logb_inv]
      calc
        logScale b δ = -Real.logb b (v δ * H δ * Q δ) := by
          rw [hf, logScale, one_div, Real.logb_inv]
        _ = _ := by
          rw [Real.logb_mul (mul_pos hv0 hH0).ne' hQ0.ne', Real.logb_mul hv0.ne' hH0.ne']
          linarith only [hHv]
    rw [he]
    field_simp
  refine (hlog.div hQ hc.ne').congr' ?_
  filter_upwards [hspec, self_mem_nhdsWithin, (tendsto_atTop.mp hH) 1] with δ hs hδ hHδ
  have hδ0 : 0 < δ := hδ
  have hv0 : 0 < v δ := hs.2.2
  have hH0 : 0 < H δ := by linarith
  change (logScale b δ / H δ) / (F (v δ) / (v δ * H δ)) = v δ * logScale b δ / δ
  rw [hs.2.1]
  field_simp

/-- The exact leading constant in the right-hand excess-discrepancy law. -/
theorem sharp_parity_law {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) :
    Tendsto (fun δ => eta b m δ * Real.logb (b : ℝ) (1 / δ) / δ)
      (𝓝[>] (0 : ℝ)) (𝓝 (1 / ((b : ℝ) * m))) := by
  have hb2 : (2 : ℝ) ≤ b := by exact_mod_cast (show 2 ≤ b by omega)
  have hb1 : (1 : ℝ) < b := by linarith
  have hM : (2 : ℝ) ≤ m := by exact_mod_cast hm
  have hmb : 0 < (b : ℝ) * m := by positivity
  let r := (b : ℝ)⁻¹ ^ 2
  have hr : 0 < r := by positivity
  let k := (b : ℝ) * ((m : ℝ) - 1)
  have hk : 0 < k := mul_pos (by positivity) (by linarith)
  have hsub : Icc (0 : ℝ) r ⊆ Ici 0 := fun _ hx => hx.1
  have hPhiLin (t : ℝ) (ht : t ∈ Icc (0 : ℝ) r) : k * t ≤ Phi b m t := by
    have hh := S_monotoneOn hb1 (show (0 : ℝ) ∈ Ici 0 from le_rfl) ht.1 ht.1
    rw [S_zero hb1] at hh
    unfold Phi
    exact le_add_of_nonneg_right (mul_nonneg hmb.le hh)
  have hPsiLin (t : ℝ) (ht : t ∈ Icc (0 : ℝ) r) : k * t ≤ Psi b m t := by
    have hh := S_incr hb1 (x := 0) le_rfl ht.2 ht.1
    rw [S_zero hb1, sub_zero, sub_zero] at hh
    have hh' := mul_le_mul_of_nonneg_left hh hmb.le
    unfold Psi
    dsimp [k]
    linarith
  have hPhi := inverse_ratio hb1 hr hk hmb (Phi_zero hb1 m)
    ((Phi_continuousOn hb1 m).mono hsub) ((Phi_strictMonoOn hb1 hm).mono hsub)
    hPhiLin (comparison_ratio hb2 k ((b : ℝ) * m))
  have hPsiRatio : Tendsto (fun t => Psi b m t / (t * logScale b t))
      (𝓝[>] (0 : ℝ)) (𝓝 ((b : ℝ) * m)) := by
    refine (comparison_ratio hb2 (-(b : ℝ)) ((b : ℝ) * m)).congr fun x => ?_
    unfold Psi
    ring
  have hPsi := inverse_ratio hb1 hr hk hmb (Psi_zero hb1 m)
    ((Psi_continuousOn hb1 m).mono hsub) (Psi_strictMonoOn hb1 hm) hPsiLin hPsiRatio
  have htop : 0 < Psi b m r := (mul_pos hk hr).trans_le (hPsiLin r ⟨hr.le, le_rfl⟩)
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hPhi hPsi ?_ ?_
  · filter_upwards [self_mem_nhdsWithin, eventually_right_lt htop,
      (tendsto_atTop.mp (logScale_tendsto hb1)) 0] with δ hδ hδ' hh
    have hs := inverse_sandwich hb hm (show 0 < δ from hδ) hδ'.le
    exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right (hs.1.trans hs.2.1) hh) hδ.le
  · filter_upwards [self_mem_nhdsWithin, eventually_right_lt htop,
      (tendsto_atTop.mp (logScale_tendsto hb1)) 0] with δ hδ hδ' hh
    have hs := inverse_sandwich hb hm (show 0 < δ from hδ) hδ'.le
    exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right hs.2.2 hh) hδ.le

/-- At the threshold, the optimal excess has right derivative zero. -/
theorem eta_right_derivative {b m : ℕ} (hb : b = 2 * m) (hm : 2 ≤ m) :
    HasDerivWithinAt (eta b m) 0 (Ici 0) 0 := by
  have hb1 : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  rw [hasDerivWithinAt_iff_tendsto_slope, Ici_sdiff_left]
  have h := (sharp_parity_law hb hm).div_atTop (logScale_tendsto hb1)
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin, (tendsto_atTop.mp (logScale_tendsto hb1)) 1]
    with δ hδ hH
  have hδ0 : 0 < δ := hδ
  have hh : 0 < logScale b δ := by linarith
  rw [slope_def_field, eta_zero hb hm, sub_zero, sub_zero]
  change eta b m δ * logScale b δ / δ / logScale b δ = _
  field_simp


end NormalityChecker.Phase65SharpParity
