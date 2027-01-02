module

public import NormalityChecker.Phase104FilteredHat
public import NormalityChecker.Phase102Transfer
public import NormalityChecker.Phase103FlagVariance

/-! Summability of the probability that every base in a ceiling prefix passes the star test. -/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory
open NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
open NormalityChecker.Phase102Transfer

namespace NormalityChecker.Phase104

/-- The mass lower bound and the uniform no-success estimate at length `n + 2`. -/
def NoSuccessInput (μ : Measure ℝ) (a : ℕ → ℝ) : Prop :=
  ∀ᶠ n : ℕ in atTop,
    let N := n + 2
    let K := bandwidth N
    let H := ⌈Real.exp ((N : ℝ) / 2)⌉₊
    Real.exp (-((N : ℝ) * bernoulliRateI (1 / 2)) - 10) ≤ (N : ℝ) ^ 6 * a n ∧
    ∀ B : Finset ℕ, B.Nonempty → (∀ b ∈ B, H ≤ b) →
      μ.real {x | ∀ b ∈ B, starDiscrepancy b x N ≤ 1 / 2} ≤
        3 * (1 / (N : ℝ) ^ 8) +
          (3 / 2) * (1 + 2 * (1 + 32 * (K : ℝ)) * K ^ 2 * N ^ 2) / (B.card * a n)

/-- Discarding the bases below `H` costs at most `H` distinct values. -/
private lemma large_prefix (L : ℕ → ℕ)
    (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) (M H : ℕ) :
    ∃ B : Finset ℕ, M ≤ B.card + H ∧ (∀ b ∈ B, H ≤ b) ∧
      ∀ b ∈ B, ∃ j, 1 ≤ j ∧ j ≤ M ∧ L j = b := by
  let S := (Icc 1 M).image L
  have hS : S.card = M := by
    have hi : Set.InjOn L (↑(Icc 1 M) : Set ℕ) :=
      fun i hi j hj => hinj i j (mem_Icc.mp hi).1 (mem_Icc.mp hj).1
    unfold S
    rw [card_image_of_injOn hi, Nat.card_Icc, Nat.add_sub_cancel]
  refine ⟨S.filter (H ≤ ·), ?_, fun _ hb => (mem_filter.mp hb).2, ?_⟩
  · have hsmall : (S.filter fun b => ¬ H ≤ b) ⊆ range H :=
      fun _ hb => mem_range.mpr (lt_of_not_ge (mem_filter.mp hb).2)
    have hcard := card_le_card hsmall
    rw [card_range] at hcard
    exact hS.ge.trans ((card_filter_add_card_filter_not (s := S) (H ≤ ·)).ge.trans
      (Nat.add_le_add_left hcard _))
  · intro b hb
    obtain ⟨j, hj, rfl⟩ := mem_image.mp (mem_filter.mp hb).1
    exact ⟨j, (mem_Icc.mp hj).1, (mem_Icc.mp hj).2, rfl⟩

private lemma partner_bound {N : ℕ} (hN : 1 ≤ N) :
    let K := bandwidth N
    1 + 2 * (1 + 32 * (K : ℝ)) * K ^ 2 * N ^ 2 ≤ 67 * (N : ℝ) ^ 47 := by
  have hK : (bandwidth N : ℝ) ≤ (N : ℝ) ^ 15 := by
    exact_mod_cast (show bandwidth N ≤ N ^ 15 by
      unfold bandwidth noiseM
      rw [pow_succ' N 14]
      exact Nat.mul_le_mul_left _ (Nat.sub_le _ _))
  have h : (1 : ℝ) ≤ N := by exact_mod_cast hN
  calc
    _ ≤ (N : ℝ) ^ 47 + 2 * ((N : ℝ) ^ 15 + 32 * (N : ℝ) ^ 15) *
        ((N : ℝ) ^ 15) ^ 2 * N ^ 2 := by
      gcongr
      all_goals exact one_le_pow₀ h
    _ = _ := by ring

private lemma cutoff_small {q : ℝ} (hq : bernoulliRateI (1 / 2) < q) :
    ∀ᶠ N : ℕ in atTop, 2 * (⌈Real.exp ((N : ℝ) / 2)⌉₊ : ℝ) ≤ Real.exp (q * N) := by
  have hhalf : 1 / 2 < q := by
    have hp := two_mul_sq_le_bernoulliRateI (r := 1 / 2) (by norm_num) (by norm_num)
    linarith
  have hg := ((isLittleO_pow_exp_pos_mul_atTop 0 (sub_pos.mpr hhalf)).const_mul_left 4).eventuallyLE
  filter_upwards [tendsto_natCast_atTop_atTop.eventually hg] with N h
  simp only [pow_zero, mul_one, Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)] at h
  calc
    _ ≤ 4 * Real.exp ((N : ℝ) / 2) := by
      have hc := Nat.ceil_lt_add_one (Real.exp_pos ((N : ℝ) / 2)).le
      have he : 1 ≤ Real.exp ((N : ℝ) / 2) := Real.one_le_exp (by positivity)
      linarith
    _ ≤ Real.exp ((q - 1 / 2) * N) * Real.exp ((N : ℝ) / 2) :=
      mul_le_mul_of_nonneg_right ((le_abs_self _).trans h) (Real.exp_pos _).le
    _ = _ := by rw [← Real.exp_add]; congr 1; ring

/-- The degree 61 pays for the partner polynomial, the mass loss and the desired tail. -/
private lemma variance_tail {q : ℝ} (hq : bernoulliRateI (1 / 2) < q) :
    ∀ᶠ N : ℕ in atTop, ∀ m a : ℝ, Real.exp (q * N) ≤ 2 * m →
      Real.exp (-((N : ℝ) * bernoulliRateI (1 / 2)) - 10) ≤ (N : ℝ) ^ 6 * a →
      let K := bandwidth N
      (3 / 2) * (1 + 2 * (1 + 32 * (K : ℝ)) * K ^ 2 * N ^ 2) / (m * a) ≤
        1 / (N : ℝ) ^ 8 := by
  have hg := ((isLittleO_pow_exp_pos_mul_atTop 61 (sub_pos.mpr hq)).const_mul_left
    (201 * Real.exp 10)).eventuallyLE
  filter_upwards [eventually_ge_atTop 1, tendsto_natCast_atTop_atTop.eventually hg] with N hN h
  intro m a hm ha
  have hn : (0 : ℝ) < N := Nat.cast_pos.mpr hN
  have hm' : 0 < m := by linarith [Real.exp_pos (q * N)]
  have ha' := (mul_pos_iff_of_pos_left (by positivity : (0 : ℝ) < (N : ℝ) ^ 6)).mp
    ((Real.exp_pos _).trans_le ha)
  simp only [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)] at h
  have hd : 201 * (N : ℝ) ^ 61 ≤ 2 * m * ((N : ℝ) ^ 6 * a) := by
    calc
      _ = (201 * Real.exp 10 * (N : ℝ) ^ 61) * Real.exp (-10) := by
        rw [Real.exp_neg]; field_simp
      _ ≤ Real.exp ((q - bernoulliRateI (1 / 2)) * N) * Real.exp (-10) :=
        mul_le_mul_of_nonneg_right ((le_abs_self _).trans h) (Real.exp_pos _).le
      _ = Real.exp (q * N) * Real.exp (-((N : ℝ) * bernoulliRateI (1 / 2)) - 10) := by
        rw [← Real.exp_add, ← Real.exp_add]; congr 1; ring
      _ ≤ _ := mul_le_mul hm ha (Real.exp_pos _).le (by positivity)
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  apply (mul_le_mul_iff_right₀ (by positivity : 0 < 2 * (N : ℝ) ^ 6)).mp
  calc
    _ ≤ 2 * (N : ℝ) ^ 6 * ((3 / 2) * (67 * (N : ℝ) ^ 47) * (N : ℝ) ^ 8) := by
      have hp := partner_bound hN
      gcongr
    _ = 201 * (N : ℝ) ^ 61 := by ring
    _ ≤ _ := hd.trans_eq (by ring)

/-- Injectivity on positive indices turns the uniform finite-set estimate into the
summability input for every supercritical rational prefix rate. -/
theorem upperInput_of_noSuccess (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (L : ℕ → ℕ) (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j)
    (a : ℕ → ℝ) (h : NoSuccessInput μ a) : UpperInput μ L := by
  intro q hq
  have hs : Summable (fun N => μ.real (noStarFailure L q N)) := by
    apply (summable_nat_add_iff 2).mp
    have hw := ((summable_nat_add_iff 2).mpr
      (Real.summable_one_div_nat_pow.mpr (show 1 < 8 by decide))).mul_left 4
    apply Summable.of_norm_bounded_eventually hw
    rw [Nat.cofinite_eq_atTop]
    unfold NoSuccessInput at h
    filter_upwards [h, (tendsto_add_atTop_nat 2).eventually (cutoff_small hq),
      (tendsto_add_atTop_nat 2).eventually (variance_tail hq)] with n hn hc hv
    let N := n + 2
    let H := ⌈Real.exp ((N : ℝ) / 2)⌉₊
    let M := ⌈Real.exp ((q : ℝ) * N)⌉₊
    obtain ⟨B, hcard, hB, hmem⟩ := large_prefix L hinj M H
    have hm : Real.exp ((q : ℝ) * N) ≤ 2 * (B.card : ℝ) := by
      have hcast : (M : ℝ) ≤ (B.card : ℝ) + H := by exact_mod_cast hcard
      have hsize : Real.exp ((q : ℝ) * N) ≤ (B.card : ℝ) + H :=
        (Nat.le_ceil _).trans hcast
      change 2 * (H : ℝ) ≤ Real.exp ((q : ℝ) * N) at hc
      linarith
    have hne : B.Nonempty := card_pos.mp (Nat.cast_pos (α := ℝ) |>.mp
      (by linarith [Real.exp_pos ((q : ℝ) * N)]))
    have hsub : noStarFailure L q N ⊆ {x | ∀ b ∈ B, starDiscrepancy b x N ≤ 1 / 2} := by
      intro x hx b hb
      obtain ⟨j, hj, hjM, rfl⟩ := hmem b hb
      exact hx j hj hjM
    rw [Real.norm_eq_abs, abs_of_nonneg measureReal_nonneg]
    exact (measureReal_mono hsub).trans ((hn.2 B hne hB).trans
      ((add_le_add_right (hv B.card (a n) hm hn.1) _).trans_eq (by ring)))
  have ht := ENNReal.ofReal_tsum_of_nonneg (fun _ => measureReal_nonneg) hs
  simp only [ofReal_measureReal (measure_ne_top μ _)] at ht
  rw [← ht]
  exact ENNReal.ofReal_ne_top

end NormalityChecker.Phase104
