module

public import NormalityChecker.Phase98HeadlineClosures

/-!
# Conditional transfer at tolerance one half

Fix the list before taking almost-everywhere statements. The hypotheses concern
instantaneous prefix events only. No decay estimate or independence is assumed
beyond the two stated summability inputs. Equality at one half passes both tests.
-/

@[expose] public section
set_option autoImplicit false

open Filter MeasureTheory
open scoped Topology ENNReal
open NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier NormalityChecker.Phase95Order

namespace NormalityChecker.Phase102Transfer

/-- Some trial in the floor prefix strictly fails the extreme test at time N. -/
def extremeFailure (L : ℕ → ℕ) (q : ℚ) (N : ℕ) : Set ℝ :=
  {x | ∃ j : ℕ, 1 ≤ j ∧ j ≤ ⌊Real.exp ((q : ℝ) * N)⌋₊ ∧
    1 / 2 < radixDiscrepancy (L j) x N}

/-- Every trial in the ceiling prefix passes the star test at time N. -/
def noStarFailure (L : ℕ → ℕ) (q : ℚ) (N : ℕ) : Set ℝ :=
  {x | ∀ j : ℕ, 1 ≤ j → j ≤ ⌈Real.exp ((q : ℝ) * N)⌉₊ →
    starDiscrepancy (L j) x N ≤ 1 / 2}

/-- A summable upper envelope for each subcritical prefix failure probability. -/
def LowerInput (μ : Measure ℝ) (L : ℕ → ℕ) : Prop :=
  ∀ q : ℚ, 0 < (q : ℝ) → (q : ℝ) < bernoulliRateI (1 / 2) →
    ∃ W : ℕ → ℝ≥0∞, (∑' N, W N) ≠ ⊤ ∧ ∀ N, μ (extremeFailure L q N) ≤ W N

/-- Summability of the probability of missing every strict star failure. -/
def UpperInput (μ : Measure ℝ) (L : ℕ → ℕ) : Prop :=
  ∀ q : ℚ, bernoulliRateI (1 / 2) < (q : ℝ) →
    (∑' N, μ (noStarFailure L q N)) ≠ ⊤

private lemma rate_pos : 0 < bernoulliRateI (1 / 2) :=
  bernoulliRateI_pos (by norm_num) (by norm_num)

private lemma lower_bound {R : ℕ → ℕ∞}
    (h : ∀ q : ℚ, 0 < (q : ℝ) → (q : ℝ) < bernoulliRateI (1 / 2) →
      ∀ᶠ N : ℕ in atTop, (⌊Real.exp ((q : ℝ) * N)⌋₊ : ℕ∞) ≤ R N) :
    (bernoulliRateI (1 / 2) : EReal) ≤ liminf (scaledLogRange R) atTop := by
  refine le_of_forall_lt fun y hy => ?_
  induction y using EReal.rec with
  | top => exact (not_top_lt hy).elim
  | bot =>
    obtain ⟨q, hq, hq'⟩ := exists_rat_btwn rate_pos
    exact (EReal.bot_lt_coe _).trans_le
      (liminf_scaledLogRange_ge_of_eventually_exp_floor hq (h q hq hq'))
  | coe r =>
    obtain ⟨q, hq, hq'⟩ := exists_rat_btwn (max_lt rate_pos (EReal.coe_lt_coe_iff.mp hy))
    obtain ⟨h0, hr⟩ := max_lt_iff.mp hq
    exact (EReal.coe_lt_coe_iff.mpr hr).trans_le
      (liminf_scaledLogRange_ge_of_eventually_exp_floor h0 (h q h0 hq'))

/-- Lower transfer needs no injectivity or base-size condition once the envelope is given. -/
theorem ae_four_lower (μ : Measure ℝ) [IsProbabilityMeasure μ] (L : ℕ → ℕ)
    (h : LowerInput μ L) :
    ∀ᵐ x ∂μ,
      (bernoulliRateI (1 / 2) : EReal) ≤
        liminf (scaledLogRange (fun N => persistentExtremeTrialIndex L x N (1 / 2))) atTop ∧
      (bernoulliRateI (1 / 2) : EReal) ≤
        liminf (scaledLogRange (fun N => extremeTrialIndex L x N (1 / 2))) atTop ∧
      (bernoulliRateI (1 / 2) : EReal) ≤
        liminf (scaledLogRange (fun N => persistentStarTrialIndex L x N (1 / 2))) atTop ∧
      (bernoulliRateI (1 / 2) : EReal) ≤
        liminf (scaledLogRange (fun N => starTrialIndex L x N (1 / 2))) atTop := by
  have hall : ∀ᵐ x ∂μ, ∀ q : ℚ, 0 < (q : ℝ) → (q : ℝ) < bernoulliRateI (1 / 2) →
      ∀ᶠ N in atTop, x ∉ extremeFailure L q N := by
    rw [ae_all_iff]
    intro q
    by_cases hq : 0 < (q : ℝ) ∧ (q : ℝ) < bernoulliRateI (1 / 2)
    · obtain ⟨W, hW, hle⟩ := h q hq.1 hq.2
      have hs : (∑' N, μ (extremeFailure L q N)) ≠ ⊤ :=
        ne_top_of_le_ne_top hW (tsum_le_tsum hle)
      filter_upwards [ae_eventually_notMem hs] with x hx _ _ using hx
    · exact ae_of_all _ fun _ h0 h1 => (hq ⟨h0, h1⟩).elim
  filter_upwards [hall] with x hx
  have lower (R : ℕ → ℕ∞) (hle : ∀ N, persistentExtremeTrialIndex L x N (1 / 2) ≤ R N) :
      (bernoulliRateI (1 / 2) : EReal) ≤ liminf (scaledLogRange R) atTop := by
    apply lower_bound
    intro q h0 hq
    obtain ⟨n, hn⟩ := eventually_atTop.1 (hx q h0 hq)
    filter_upwards [eventually_ge_atTop n] with N hN
    refine le_trans (le_of_lt ?_) (hle N)
    apply (natCast_lt_persistentTrialIndex_iff _ _ _ _ _).2
    intro j hj hjN m hm
    have hjm := hjN.trans (Nat.floor_mono (Real.exp_le_exp.mpr
      (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr hm) h0.le)))
    exact le_of_not_gt fun hf => hn m (hN.trans hm) ⟨j, hj, hjm, hf⟩
  have hc := fun N => four_trialIndices_chain L x N (1 / 2)
  exact ⟨lower _ (fun _ => le_rfl), lower _ (fun N => (hc N).1),
    lower _ (fun N => (hc N).2.1), lower _ (fun N => (hc N).1.trans (hc N).2.2.1)⟩

-- Phase 95's ceiling estimate is private. Reproduce its rounding argument here.
private lemma limsup_scaledLogRange_le_of_eventually_le_exp_ceil {R : ℕ → ℕ∞} {lam : ℝ}
    (hlam : 0 < lam)
    (hev : ∀ᶠ N : ℕ in atTop, R N ≤ (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞)) :
    Filter.limsup (scaledLogRange R) atTop ≤ (lam : EReal) := by
  rw [Filter.limsup_le_iff]
  intro y hy
  induction y using EReal.rec with
  | bot => exact (not_lt_bot hy).elim
  | top =>
    filter_upwards [hev, eventually_ge_atTop 1] with N hle _
    unfold scaledLogRange
    rcases hRN : R N with _ | n
    · rw [hRN] at hle
      exact absurd hle (not_le_of_gt (ENat.natCast_lt_top _))
    · exact EReal.coe_lt_top _
  | coe u =>
    have hlam_u : lam < u := EReal.coe_lt_coe_iff.mp hy
    obtain ⟨N₁, hN₁⟩ := exists_nat_gt (Real.log 2 / (u - lam) + 1)
    filter_upwards [hev, eventually_ge_atTop (max 1 N₁)] with N hle hN
    have hN1 : 1 ≤ N := (le_max_left 1 N₁).trans hN
    have hN_ge : (N₁ : ℝ) ≤ (N : ℝ) := by exact_mod_cast (le_max_right 1 N₁).trans hN
    have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
    unfold scaledLogRange
    rcases hRN : R N with _ | n
    · rw [hRN] at hle
      exact absurd hle (not_le_of_gt (ENat.natCast_lt_top _))
    · rw [hRN] at hle
      have hn_le : n ≤ ⌈Real.exp (lam * (N : ℝ))⌉₊ := Nat.cast_le.mp hle
      by_cases hn0 : n = 0
      · subst hn0
        simp only [Nat.cast_zero, Real.log_zero, zero_div]
        exact EReal.coe_lt_coe_iff.mpr (hlam.trans hlam_u)
      · have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero hn0
        have hceil_lt : (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℝ) ≤ 2 * Real.exp (lam * (N : ℝ)) := by
          have h1 := (Nat.ceil_lt_add_one (Real.exp_pos (lam * (N : ℝ))).le).le
          have h2 : 1 ≤ Real.exp (lam * (N : ℝ)) := Real.one_le_exp (by positivity)
          linarith
        have hlog_n : Real.log (n : ℝ) ≤ lam * (N : ℝ) + Real.log 2 := by
          have hnR : (n : ℝ) ≤ 2 * Real.exp (lam * (N : ℝ)) :=
            (by exact_mod_cast hn_le : (n : ℝ) ≤ _).trans hceil_lt
          calc
            Real.log (n : ℝ) ≤ Real.log (2 * Real.exp (lam * (N : ℝ))) :=
              Real.log_le_log hn_pos hnR
            _ = Real.log 2 + lam * (N : ℝ) := by
              rw [Real.log_mul two_pos.ne' (Real.exp_pos _).ne', Real.log_exp]
            _ = lam * (N : ℝ) + Real.log 2 := by ring
        have hgap : Real.log 2 < (u - lam) * (N : ℝ) := by
          have h1 : Real.log 2 / (u - lam) < (N : ℝ) := by linarith
          have := (div_lt_iff₀ (sub_pos.mpr hlam_u)).mp h1
          linarith
        apply EReal.coe_lt_coe_iff.mpr
        rw [div_lt_iff₀ hN_pos]
        linarith

private lemma upper_bound {R : ℕ → ℕ∞}
    (h : ∀ q : ℚ, bernoulliRateI (1 / 2) < (q : ℝ) →
      ∀ᶠ N : ℕ in atTop, R N ≤ (⌈Real.exp ((q : ℝ) * N)⌉₊ : ℕ∞)) :
    limsup (scaledLogRange R) atTop ≤ (bernoulliRateI (1 / 2) : EReal) := by
  refine le_of_forall_gt fun y hy => ?_
  induction y using EReal.rec with
  | bot => exact (not_lt_bot hy).elim
  | top =>
    obtain ⟨q, hq⟩ := exists_rat_gt (bernoulliRateI (1 / 2))
    exact (limsup_scaledLogRange_le_of_eventually_le_exp_ceil
      (rate_pos.trans hq) (h q hq)).trans_lt (EReal.coe_lt_top _)
  | coe r =>
    obtain ⟨q, hq, hr⟩ := exists_rat_btwn (EReal.coe_lt_coe_iff.mp hy)
    exact (limsup_scaledLogRange_le_of_eventually_le_exp_ceil
      (rate_pos.trans hq) (h q hq)).trans_lt (EReal.coe_lt_coe_iff.mpr hr)

/-- For a fixed admissible list, both inputs imply all four limits on one full-measure set.
Admissibility is only needed in applications establishing the inputs. -/
theorem ae_four_limits (μ : Measure ℝ) [IsProbabilityMeasure μ] (L : ℕ → ℕ)
    (_hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j)
    (_hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j)
    (hlo : LowerInput μ L) (hhi : UpperInput μ L) :
    ∀ᵐ x ∂μ,
      Tendsto (scaledLogRange (fun N => persistentExtremeTrialIndex L x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => extremeTrialIndex L x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => persistentStarTrialIndex L x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => starTrialIndex L x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) := by
  have hall : ∀ᵐ x ∂μ, ∀ q : ℚ, bernoulliRateI (1 / 2) < (q : ℝ) →
      ∀ᶠ N in atTop, x ∉ noStarFailure L q N := by
    rw [ae_all_iff]
    intro q
    by_cases hq : bernoulliRateI (1 / 2) < (q : ℝ)
    · filter_upwards [ae_eventually_notMem (hhi q hq)] with x hx _ using hx
    · exact ae_of_all _ fun _ hq' => (hq hq').elim
  filter_upwards [ae_four_lower μ L hlo, hall] with x hl hx
  have upper (R : ℕ → ℕ∞) (hle : ∀ N, R N ≤ starTrialIndex L x N (1 / 2)) :
      limsup (scaledLogRange R) atTop ≤ (bernoulliRateI (1 / 2) : EReal) := by
    apply upper_bound
    intro q hq
    filter_upwards [hx q hq] with N hn
    exact (hle N).trans (le_of_not_gt fun hgt =>
      hn ((natCast_lt_trialIndex_iff _ _ _ _ _).1 hgt))
  have hc := fun N => four_trialIndices_chain L x N (1 / 2)
  exact ⟨tendsto_of_le_liminf_of_limsup_le hl.1
      (upper _ fun N => (hc N).1.trans (hc N).2.2.1),
    tendsto_of_le_liminf_of_limsup_le hl.2.1 (upper _ fun N => (hc N).2.2.1),
    tendsto_of_le_liminf_of_limsup_le hl.2.2.1 (upper _ fun N => (hc N).2.2.2),
    tendsto_of_le_liminf_of_limsup_le hl.2.2.2 (upper _ fun _ => le_rfl)⟩

/-- For trial j testing base j + 1, the same inputs control the four contiguous ranges. -/
theorem ae_natural_four_limits (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (hlo : LowerInput μ naturalBaseList) (hhi : UpperInput μ naturalBaseList) :
    ∀ᵐ x ∂μ,
      Tendsto (scaledLogRange (fun N => persistentExtremeBaseRange x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => extremeBaseRange x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => persistentStarBaseRange x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => starBaseRange x N (1 / 2)))
        atTop (𝓝 (bernoulliRateI (1 / 2) : EReal)) := by
  simp only [Phase98Headlines.persistentBaseRange_eq_persistentTrialIndex_naturalBaseList,
    Phase98Headlines.baseRange_eq_trialIndex_naturalBaseList]
  exact ae_four_limits μ naturalBaseList (fun i j _ _ h => Nat.succ_injective h)
    (fun j hj => Nat.succ_le_succ hj) hlo hhi

end NormalityChecker.Phase102Transfer
