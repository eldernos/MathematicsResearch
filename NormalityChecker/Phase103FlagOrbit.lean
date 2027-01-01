module

public import NormalityChecker.Phase102Sharp

/-! Fourier layers for a finite family of polynomials evaluated on one real orbit.
The indices may include several bases at a common time. The product of the
constant coefficients is the contribution of the zero *pattern*. No other
pattern is discarded, even when two integer frequencies cancel. -/

@[expose] public section
open Finset MeasureTheory NormalityChecker.Phase94Fourier
namespace NormalityChecker.Phase103

variable {ι : Type} [Fintype ι]

/-- Combined frequency before applying the sign convention for the Fourier transform. -/
def orbitFreq (b time : ι → ℕ) (h : ι → ℤ) : ℤ :=
  ∑ i, h i * (b i : ℤ) ^ time i

/-- The largest time with a nonzero mode, with value zero for the empty support. -/
def lastTime (time : ι → ℕ) (h : ι → ℤ) : ℕ :=
  (univ.filter fun i => h i ≠ 0).sup time

theorem lastTime_mem_image (time : ι → ℕ) {h : ι → ℤ} (hne : h ≠ 0) :
    lastTime time h ∈ univ.image time := by
  have hs : (univ.filter fun i => h i ≠ 0).Nonempty := by
    obtain ⟨i, hi⟩ := Function.ne_iff.mp hne
    exact ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩
  obtain ⟨i, _, hi⟩ := exists_mem_eq_sup _ hs time
  exact mem_image.mpr ⟨i, mem_univ _, hi.symm⟩

theorem zero_of_lastTime_lt (time : ι → ℕ) (h : ι → ℤ) {i : ι}
    (hi : lastTime time h < time i) : h i = 0 := by
  by_contra hne
  exact hi.not_ge (le_sup (f := time) (mem_filter.mpr ⟨mem_univ _, hne⟩))

variable [DecidableEq ι]

/-- Nonzero patterns of degree at most `K` whose last occupied time is `d`. -/
def orbitLayer (K : ℕ) (time : ι → ℕ) (d : ℕ) : Finset (ι → ℤ) :=
  ((Fintype.piFinset fun _ : ι => symFreqs K).erase 0).filter fun h => lastTime time h = d

theorem mem_orbitLayer_iff {K d : ℕ} {time : ι → ℕ} {h : ι → ℤ} :
    h ∈ orbitLayer K time d ↔ h ≠ 0 ∧ (∀ i, |h i| ≤ (K : ℤ)) ∧ lastTime time h = d := by
  simp only [orbitLayer, mem_filter, mem_erase, Fintype.mem_piFinset, mem_symFreqs_iff,
    and_assoc]

omit [DecidableEq ι] in
private lemma phase_product (v : ι → ℝ) :
    ∏ i, phase (v i) = phase (∑ i, v i) := by
  unfold phase
  rw [← Complex.exp_sum, Complex.ofReal_sum, mul_sum]

/-- Pointwise expansion with one common real argument for every coordinate. -/
theorem orbit_prod_eq_sum (K : ℕ) (b time : ι → ℕ) (a : ι → ℤ → ℂ) (x : ℝ) :
    (∏ i, trigPoly K (a i) ((b i : ℝ) ^ time i * x)) =
      ∑ h ∈ Fintype.piFinset (fun _ : ι => symFreqs K),
        (∏ i, a i (h i)) * phase ((orbitFreq b time h : ℝ) * x) := by
  unfold trigPoly
  rw [prod_univ_sum]
  refine sum_congr rfl fun h _ => ?_
  rw [prod_mul_distrib, phase_product]
  unfold orbitFreq
  congr 2
  push_cast
  rw [sum_mul]
  exact sum_congr rfl fun i _ => (mul_assoc _ _ _).symm

private lemma integrable_mode (μ : Measure ℝ) [IsFiniteMeasure μ] (z : ℂ) (m : ℤ) :
    Integrable (fun x : ℝ => z * phase ((m : ℝ) * x)) μ := by
  have hc : Continuous (fun x : ℝ => phase ((m : ℝ) * x)) := by
    unfold phase
    fun_prop
  exact (Integrable.of_bound hc.aestronglyMeasurable 1
    (Filter.Eventually.of_forall fun x => (norm_phase ((m : ℝ) * x)).le)).const_mul _

theorem integrable_orbit_prod (μ : Measure ℝ) [IsFiniteMeasure μ]
    (K : ℕ) (b time : ι → ℕ) (a : ι → ℤ → ℂ) :
    Integrable (fun x : ℝ => ∏ i, trigPoly K (a i) ((b i : ℝ) ^ time i * x)) μ := by
  simp_rw [orbit_prod_eq_sum]
  exact integrable_finsetSum _ fun _ _ => integrable_mode μ _ _

/-- Exact Fourier expansion against a finite measure. The minus sign comes from
the convention in `fourierCoeff`. -/
theorem integral_orbit_eq_sum (μ : Measure ℝ) [IsFiniteMeasure μ]
    (K : ℕ) (b time : ι → ℕ) (a : ι → ℤ → ℂ) :
    (∫ x, ∏ i, trigPoly K (a i) ((b i : ℝ) ^ time i * x) ∂μ) =
      ∑ h ∈ Fintype.piFinset (fun _ : ι => symFreqs K),
        fourierCoeff μ (-orbitFreq b time h) * ∏ i, a i (h i) := by
  simp_rw [orbit_prod_eq_sum]
  rw [integral_finsetSum _ (fun _ _ => integrable_mode μ _ _)]
  refine sum_congr rfl fun _ _ => ?_
  rw [integral_const_mul, integral_phase_eq_fourierCoeff_neg, mul_comm]

/-- Remove the zero pattern and group all remaining contributions by their
last occupied time. This identity needs no arithmetic separation hypothesis. -/
theorem integral_orbit_sub_const_eq_layers (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (K : ℕ) (b power time : ι → ℕ) (a : ι → ℤ → ℂ) :
    (∫ x, ∏ i, trigPoly K (a i) ((b i : ℝ) ^ power i * x) ∂μ) - (∏ i, a i 0) =
      ∑ d ∈ univ.image time, ∑ h ∈ orbitLayer K time d,
        fourierCoeff μ (-orbitFreq b power h) * ∏ i, a i (h i) := by
  have hz : (0 : ι → ℤ) ∈ Fintype.piFinset (fun _ : ι => symFreqs K) :=
    Fintype.mem_piFinset.mpr fun _ => zero_mem_symFreqs K
  unfold orbitLayer
  rw [integral_orbit_eq_sum, sum_fiberwise_of_maps_to
    (fun h hh => lastTime_mem_image time (mem_erase.mp hh).1), sum_erase_eq_sub hz]
  simp [orbitFreq]

private lemma exp_sqrt_le_sq_inv (s d : ℝ) (hs : 4 ≤ s) (hd : 1 ≤ d) :
    Real.exp (-s * Real.sqrt d) ≤ Real.exp (-s) / d ^ 2 := by
  have hr : 1 ≤ Real.sqrt d := Real.le_sqrt_of_sq_le (by simpa using hd)
  have hd' : d ^ 2 ≤ Real.exp (s * (Real.sqrt d - 1)) := by
    calc
      d ^ 2 = (Real.sqrt d) ^ 4 := by
        rw [show 4 = 2 * 2 by rfl, pow_mul, Real.sq_sqrt (by linarith)]
      _ ≤ Real.exp (Real.sqrt d - 1) ^ 4 := by
        gcongr
        linarith [Real.add_one_le_exp (Real.sqrt d - 1)]
      _ ≤ _ := by
        rw [← Real.exp_nat_mul, Real.exp_le_exp]
        norm_num
        exact mul_le_mul_of_nonneg_right hs (sub_nonneg.mpr hr)
  rw [le_div_iff₀ (by positivity)]
  refine (mul_le_mul_of_nonneg_left hd' (Real.exp_pos _).le).trans_eq ?_
  rw [← Real.exp_add]
  congr 1
  ring

/-- Uniform cost of all positive layers, independent of their number. When
`√N / 40 ≥ 4`, the ratio to the first layer is at most `1 / d²`, which is
bounded by the telescoping difference `2 / d - 2 / (d + 1)`. -/
theorem sharp_orbit_layer_sum_le (N : ℕ) (C : ℝ) (S : Finset ℕ)
    (hN : 25600 ≤ N) (hc : 0 ≤ C) (hS : ∀ d ∈ S, 1 ≤ d) :
    (∑ d ∈ S, C * Real.exp (-(1/40) * Real.sqrt ((N : ℝ) * d))) ≤
      2 * C * Real.exp (-(1/40) * Real.sqrt N) := by
  let s := (1/40) * Real.sqrt N
  have hs : 4 ≤ s := by
    have hn : 160 ≤ Real.sqrt N := Real.le_sqrt_of_sq_le (by norm_num; exact_mod_cast hN)
    unfold s
    linarith
  let F (d : ℕ) := -(2 / (d : ℝ))
  have inc (d : ℕ) (hd : 1 ≤ d) : 1 / (d : ℝ)^2 ≤ F (d + 1) - F d := by
    have hr : 1 ≤ (d : ℝ) := by exact_mod_cast hd
    have hp : 0 < (d : ℝ) := by linarith
    simp only [F, Nat.cast_add, Nat.cast_one]
    field_simp
    linarith
  let M := S.sup id + 1
  have sub : S ⊆ Ico 1 M := fun d hd =>
    mem_Ico.mpr ⟨hS d hd, Nat.lt_succ_of_le (le_sup (f := id) hd)⟩
  have hsum : (∑ d ∈ S, (F (d + 1) - F d)) ≤ 2 := by
    refine (sum_le_sum_of_subset_of_nonneg sub fun d hd _ =>
      le_trans (by positivity) (inc d (mem_Ico.mp hd).1)).trans ?_
    rw [sum_Ico_sub F (show 1 ≤ M by unfold M; omega)]
    simp [F]
    positivity
  calc
    _ ≤ ∑ d ∈ S, C * Real.exp (-s) * (F (d + 1) - F d) := by
      apply sum_le_sum
      intro d hd
      rw [Real.sqrt_mul (by positivity : 0 ≤ (N : ℝ)), ← mul_assoc, neg_mul, mul_assoc]
      apply mul_le_mul_of_nonneg_left _ hc
      have h := exp_sqrt_le_sq_inv s d hs (by exact_mod_cast hS d hd)
      rw [div_eq_mul_one_div] at h
      exact h.trans (mul_le_mul_of_nonneg_left (inc d (hS d hd)) (Real.exp_pos _).le)
    _ ≤ C * Real.exp (-s) * 2 := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left hsum (by positivity)
    _ = _ := by unfold s; rw [neg_mul]; ring

section Bounds

variable (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (N K : ℕ) (b time level : ι → ℕ) (a : ι → ℤ → ℂ) (C H γ : ℝ) (hc : 0 ≤ C)
    (decay : ∀ h : ℤ, H ≤ |(h : ℝ)| →
      ‖fourierCoeff μ h‖ ≤ C * Real.exp (-13 * Real.sqrt (Real.log |(h : ℝ)|)))
    (onset : ∀ d ∈ univ.image time, H ≤ Real.exp (γ * ((N : ℝ) * d)))
    (ha : ∀ i, ∑ k ∈ symFreqs K, ‖a i k‖ ≤ (2 : ℝ) ^ level i * ‖a i 0‖)
    (budget : ∀ d ∈ univ.image time,
      (γ = 6/25 ∧ ((∑ i, if time i ≤ d then level i else 0 : ℕ) : ℝ) ≤
        43/5 * Real.sqrt ((N : ℝ) * d)) ∨
      (γ = 1/2 ∧ ((∑ i, if time i ≤ d then level i else 0 : ℕ) : ℝ) ≤
        66/5 * Real.sqrt ((N : ℝ) * d)))

include hc decay onset ha budget

/-- Relative error under coefficient-13 decay. The actual exponents `power` may
differ from the times used to charge the prefix budgets. -/
theorem norm_integral_orbit_powers_sub_const_le (power : ι → ℕ)
    (sep : ∀ h : ι → ℤ, h ≠ 0 → (∀ i, |h i| ≤ (K : ℤ)) →
      Real.exp (γ * ((N : ℝ) * lastTime time h)) ≤ |(orbitFreq b power h : ℝ)|) :
    ‖(∫ x, ∏ i, trigPoly K (a i) ((b i : ℝ) ^ power i * x) ∂μ) - (∏ i, a i 0)‖ ≤
      (∑ d ∈ univ.image time, C * Real.exp (-(1/40) * Real.sqrt ((N : ℝ) * d))) *
        ∏ i, ‖a i 0‖ := by
  rw [integral_orbit_sub_const_eq_layers μ K b power time, sum_mul]
  refine (norm_sum_le _ _).trans (sum_le_sum fun d hd => ?_)
  refine Phase102.sharp_layer μ N K d time level a (fun h => -orbitFreq b power h)
    (orbitLayer K time d) C H γ hc decay (onset d hd) ?_ ?_ ha (budget d hd)
  · intro h hh
    obtain ⟨hne, hK, rfl⟩ := mem_orbitLayer_iff.mp hh
    simpa only [Int.cast_neg, abs_neg] using sep h hne hK
  · intro h hh i
    obtain ⟨_, hK, rfl⟩ := mem_orbitLayer_iff.mp hh
    exact ⟨hK i, zero_of_lastTime_lt time h⟩

/-- Shared orbit with each exponent equal to its budget time. -/
theorem norm_integral_orbit_sub_const_le
    (sep : ∀ h : ι → ℤ, h ≠ 0 → (∀ i, |h i| ≤ (K : ℤ)) →
      Real.exp (γ * ((N : ℝ) * lastTime time h)) ≤ |(orbitFreq b time h : ℝ)|) :
    ‖(∫ x, ∏ i, trigPoly K (a i) ((b i : ℝ) ^ time i * x) ∂μ) - (∏ i, a i 0)‖ ≤
      (∑ d ∈ univ.image time, C * Real.exp (-(1/40) * Real.sqrt ((N : ℝ) * d))) *
        ∏ i, ‖a i 0‖ :=
  norm_integral_orbit_powers_sub_const_le μ N K b time level a C H γ hc decay onset ha budget
    time sep

/-- Shifted orbit for the convention in which exponent `i` is charged at time
`i - 1`. Only the phases and their combined frequency use the extra power. -/
theorem norm_integral_shifted_orbit_sub_const_le
    (sep : ∀ h : ι → ℤ, h ≠ 0 → (∀ i, |h i| ≤ (K : ℤ)) →
      Real.exp (γ * ((N : ℝ) * lastTime time h)) ≤ |(orbitFreq b (fun i => time i + 1) h : ℝ)|) :
    ‖(∫ x, ∏ i, trigPoly K (a i) ((b i : ℝ) ^ (time i + 1) * x) ∂μ) - (∏ i, a i 0)‖ ≤
      (∑ d ∈ univ.image time, C * Real.exp (-(1/40) * Real.sqrt ((N : ℝ) * d))) *
        ∏ i, ‖a i 0‖ :=
  norm_integral_orbit_powers_sub_const_le μ N K b time level a C H γ hc decay onset ha budget
    (fun i => time i + 1) sep

/-- A relative bound independent of the length of the orbit. In particular,
take `power i = time i + 1` to count positive budget times starting at exponent two. -/
theorem norm_integral_orbit_powers_sub_const_le_uniform (power : ι → ℕ)
    (sep : ∀ h : ι → ℤ, h ≠ 0 → (∀ i, |h i| ≤ (K : ℤ)) →
      Real.exp (γ * ((N : ℝ) * lastTime time h)) ≤ |(orbitFreq b power h : ℝ)|)
    (hN : 25600 ≤ N) (htime : ∀ i, 1 ≤ time i) :
    ‖(∫ x, ∏ i, trigPoly K (a i) ((b i : ℝ) ^ power i * x) ∂μ) - (∏ i, a i 0)‖ ≤
      2 * C * Real.exp (-(1/40) * Real.sqrt N) * ∏ i, ‖a i 0‖ := by
  refine (norm_integral_orbit_powers_sub_const_le μ N K b time level a C H γ hc decay
    onset ha budget power sep).trans (mul_le_mul_of_nonneg_right
      (sharp_orbit_layer_sum_le N C _ hN hc ?_) (by positivity))
  intro d hd
  obtain ⟨i, _, rfl⟩ := mem_image.mp hd
  exact htime i

end Bounds

end NormalityChecker.Phase103
