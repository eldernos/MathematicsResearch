module

public import NormalityChecker.Phase81BlockPartitions
public import Mathlib.NumberTheory.DiophantineApproximation.Basic
public import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
public import Mathlib.MeasureTheory.Function.Floor
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts

/-!
# Phase 82 · Moving windows and fixed-interval estimates

Deterministic part of LS-28 §3 (`notes/phase81/Selector/README.md`), manuscript §4.
Throughout, `phase` takes turns. Endpoint pairs represent half-open integer intervals.
All bounds below are finite inequalities, with no probabilistic or asymptotic input.

* **Linear denominator.** At a retained slot above the shell floor, `denominator_error`
  compares the actual phase with its linearization at `shellParameter`.
  `denominator_sum_error` sums this cost over any subset of the window.
* **Fixed interval.** For any finite frequency list, `energy_le`, `energy_eq_cos` and
  `energy_lipschitz` bound and expand the squared modulus `energy`. For distinct
  integer frequencies `integral_energy_int` integrates exactly between integers.
  `integral_energy_scale` and `integral_energy_scale_le` handle either sign of a
  nonzero real dilation, including both incomplete periods (also Package B §3).
* **All-base mesh.** For positive real α and N ≥ 1, `exists_mesh_step` supplies a
  Dirichlet step and bounds Δ(1+|A|). `mesh_remainder` identifies the representative
  with the Phase 80 window cut. `meshParameter_lipschitz` controls `meshParameter`
  between resets. `quadrature_le` telescopes a variation majorant on full cells.
  `mesh_sum_le` constructs it for the actual energy, charging floor changes and
  the last sample. An exact reset hit is allowed in either direction.
* **Stationarity.** `stationary_width` bounds the diameter of the small-derivative
  band and `stationary_count` counts mesh points there. `nonstationary_integral_le`
  proves substitution on one branch. `mesh_integral_le` sums all branches, using
  threshold (1+|A|)ε/6 so that the number of branches cancels against the inverse
  derivative bound. `fixed_sum_le` sums the resulting quadrature over every residue
  class for arbitrary kept starts. No fixed-interval moment bound is assumed.
* **Moving endpoints.** `round_interval` and `moving_sum_le` give the triangle and
  Cauchy–Schwarz bounds for summands of modulus at most one. `moving_lacunary_le`
  combines them with the fixed estimate for the frequencies ξ times powers of nine,
  for any 0 < ε ≤ 1, J ≥ 1 and ξ ≠ 0.

The paper still assembles (1) for the original block means. It identifies the
retained block with its index interval and rewrites the base power using x = αn,
then adds the denominator cost with ξ = 6hd. The first remaining rate estimate
is the simplification after division by wN, using at most 4N+1 starts, w ≥ K/5
and ε = 1/√K. The choice J = ⌈K^(1/8)⌉, the resulting rate and the finite-list
maximum limit are outside this module.
-/

@[expose] public section

set_option autoImplicit false

open Finset MeasureTheory
open NormalityChecker.Phase80SelectorWindow NormalityChecker.Phase81BlockPartitions

namespace NormalityChecker.Phase82MovingWindow

/-! ## Moving endpoints -/

/-- Rounding may collapse an interval. The estimate also holds for disjoint old and new
intervals, by subtracting prefix sums at each endpoint separately. -/
theorem round_interval {K J a b : ℕ} (hJ : 0 < J) (hab : a ≤ b) (hb : b ≤ K)
    (z : ℕ → ℂ) (hz : ∀ i < K, ‖z i‖ ≤ 1) :
    ∃ i ∈ range (J + 1), ∃ j ∈ range (J + 1), i ≤ j ∧
      ‖∑ k ∈ Ico a b, z k‖ ≤ ‖∑ k ∈ Ico (i * K / J) (j * K / J), z k‖ +
        2 * (↑((K + J - 1) / J) : ℝ) := by
  obtain ⟨i, j, hij, hj, hi', hj', hcost⟩ := grid_endpoints hJ hab hb
  refine ⟨i, mem_range.mpr (by omega), j, mem_range.mpr (by omega), hij, ?_⟩
  have hseg (u v : ℕ) (hv : v ≤ K) :
      ‖∑ k ∈ Ico u v, z k‖ ≤ ((v - u : ℕ) : ℝ) := by
    apply (norm_sum_le _ _).trans
    simpa using sum_le_card_nsmul (Ico u v) (fun k => ‖z k‖) 1
      (fun k hk => hz k ((mem_Ico.mp hk).2.trans_le hv))
  have he : (∑ k ∈ Ico a b, z k) = (∑ k ∈ Ico (i * K / J) (j * K / J), z k) +
      ((∑ k ∈ Ico (j * K / J) b, z k) - ∑ k ∈ Ico (i * K / J) a, z k) := by
    rw [sum_Ico_eq_sub _ hab, sum_Ico_eq_sub _ (Nat.div_le_div_right
      (Nat.mul_le_mul_right K hij)), sum_Ico_eq_sub _ hj', sum_Ico_eq_sub _ hi']
    abel
  rw [he]
  refine (norm_add_le _ _).trans (add_le_add le_rfl ((norm_sub_le _ _).trans ?_))
  refine (add_le_add (hseg _ b hb) (hseg _ a (hab.trans hb))).trans ?_
  rw [add_comm]
  exact_mod_cast hcost

/-- The total moving loss for a finite set of starts. The square root contains only
fixed-interval second moments. There are exactly `(J+1)²` summands, counting repeats. -/
theorem moving_sum_le {ι : Type*} (s : Finset ι) {J K : ℕ} (hJ : 0 < J)
    (a b : ι → ℕ) (hab : ∀ n ∈ s, a n ≤ b n) (hb : ∀ n ∈ s, b n ≤ K)
    (z : ι → ℕ → ℂ) (hz : ∀ n ∈ s, ∀ i < K, ‖z n i‖ ≤ 1) :
    ∑ n ∈ s, ‖∑ k ∈ Ico (a n) (b n), z n k‖ ≤
      s.card * (2 * (↑((K + J - 1) / J) : ℝ)) +
      Real.sqrt (s.card * ∑ i ∈ range (J + 1), ∑ j ∈ range (J + 1),
        ∑ n ∈ s, ‖∑ k ∈ Ico (i * K / J) (j * K / J), z n k‖ ^ 2) := by
  let R := range (J + 1)
  let E (n : ι) (i j : ℕ) := ‖∑ k ∈ Ico (i * K / J) (j * K / J), z n k‖ ^ 2
  let F (n : ι) := Real.sqrt (∑ i ∈ R, ∑ j ∈ R, E n i j)
  have hE (n : ι) (i j : ℕ) : 0 ≤ E n i j := sq_nonneg _
  calc
    _ ≤ ∑ n ∈ s, (2 * (↑((K + J - 1) / J) : ℝ) + F n) := by
      refine sum_le_sum fun n hn => ?_
      obtain ⟨i, hi, j, hj, _, h⟩ := round_interval hJ (hab n hn) (hb n hn) (z n) (hz n hn)
      rw [add_comm] at h
      refine h.trans (add_le_add le_rfl (Real.le_sqrt_of_sq_le ?_))
      exact (single_le_sum (f := E n i) (fun k _ => hE n i k) hj).trans
        (single_le_sum (f := fun l => ∑ k ∈ R, E n l k)
          (fun l _ => sum_nonneg fun k _ => hE n l k) hi)
    _ ≤ _ := by
      rw [sum_add_distrib, sum_const, nsmul_eq_mul]
      refine add_le_add le_rfl (Real.le_sqrt_of_sq_le ?_)
      have cs := sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) F
      simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at cs
      refine cs.trans_eq (congrArg (fun u : ℝ => (s.card : ℝ) * u) ?_)
      have hF (n : ι) : F n ^ 2 = ∑ i ∈ R, ∑ j ∈ R, E n i j :=
        Real.sq_sqrt (sum_nonneg fun i _ => sum_nonneg fun j _ => hE n i j)
      simp_rw [hF]
      rw [sum_comm]
      exact sum_congr rfl fun _ _ => sum_comm

/-! ## Fixed frequencies -/

/-- Squared modulus of the polynomial on a fixed finite index set, in turns. -/
noncomputable def energy (s : Finset ℕ) (f : ℕ → ℝ) (t : ℝ) : ℝ :=
  ‖∑ i ∈ s, phase (f i * t)‖ ^ 2

theorem energy_le (s : Finset ℕ) (f : ℕ → ℝ) (t : ℝ) :
    energy s f t ≤ (s.card : ℝ) ^ 2 := by
  apply pow_le_pow_left₀ (norm_nonneg _)
  exact (norm_sum_le _ _).trans_eq (by simp [norm_phase])

/-- The trigonometric expansion uses ordered pairs, including the diagonal. -/
theorem energy_eq_cos (s : Finset ℕ) (f : ℕ → ℝ) (t : ℝ) :
    energy s f t = ∑ i ∈ s, ∑ j ∈ s, Real.cos (2 * Real.pi * (f i - f j) * t) := by
  rw [energy, Complex.sq_norm, normSq_sum_eq_sum_sum]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [show 2 * Real.pi * (f i - f j) * t =
      2 * Real.pi * (f i * t) - 2 * Real.pi * (f j * t) by ring, Real.cos_sub]
  simp [phase, Complex.exp_re, Complex.exp_im]

private theorem continuous_energy (s : Finset ℕ) (f : ℕ → ℝ) : Continuous (energy s f) := by
  simp only [funext (energy_eq_cos s f)]
  fun_prop

private theorem integral_cos_int (m a b : ℤ) (hm : m ≠ 0) :
    (∫ t in (a : ℝ)..(b : ℝ), Real.cos (2 * Real.pi * m * t)) = 0 := by
  have hs (z : ℤ) : Real.sin (2 * Real.pi * m * z) = 0 := by
    convert Real.sin_int_mul_pi (2 * m * z) using 2
    push_cast
    ring
  rw [intervalIntegral.integral_comp_mul_left Real.cos (by positivity), integral_cos,
    hs, hs, sub_self, smul_zero]

/-- Orthogonality on any integral number of periods with integer endpoints. -/
theorem integral_energy_int (s : Finset ℕ) (f : ℕ → ℤ) (hf : Set.InjOn f s) (a b : ℤ) :
    (∫ t in (a : ℝ)..(b : ℝ), energy s (fun i => f i) t) =
      (s.card : ℝ) * (b - (a : ℝ)) := by
  simp_rw [energy_eq_cos]
  rw [intervalIntegral.integral_finsetSum (fun i _ => Continuous.intervalIntegrable
    (by fun_prop) _ _)]
  conv_rhs => rw [← nsmul_eq_mul, ← sum_const]
  refine sum_congr rfl fun i hi => ?_
  rw [intervalIntegral.integral_finsetSum (fun j _ => Continuous.intervalIntegrable
    (by fun_prop) _ _), sum_eq_single_of_mem i hi]
  · simp [intervalIntegral.integral_const]
  · intro j hj hji
    rw [← Int.cast_sub]
    exact integral_cos_int _ _ _ (sub_ne_zero.mpr fun h => hji (hf hj hi h.symm))

/-- Enclosing the two partial periods costs at most two extra periods. -/
private theorem integral_energy_le (s : Finset ℕ) (f : ℕ → ℤ) (hf : Set.InjOn f s)
    {a b : ℝ} (hab : a ≤ b) :
    (∫ t in a..b, energy s (fun i => f i) t) ≤ s.card * (b - a + 2) := by
  have h := intervalIntegral.integral_mono_interval (μ := volume)
    (f := energy s (fun i => f i)) (Int.floor_le a) hab (Int.le_ceil b)
    (Filter.Eventually.of_forall fun _ => sq_nonneg _)
    ((continuous_energy s (fun i => f i)).intervalIntegrable _ _)
  rw [integral_energy_int _ _ hf] at h
  exact h.trans (mul_le_mul_of_nonneg_left (by
    linarith [Int.lt_floor_add_one a, Int.ceil_lt_add_one b]) (by positivity))

/-- Real-frequency substitution with oriented limits, valid for either sign. -/
theorem integral_energy_scale (s : Finset ℕ) (f : ℕ → ℝ) {ξ : ℝ} (hξ : ξ ≠ 0) (a b : ℝ) :
    (∫ t in a..b, energy s (fun i => ξ * f i) t) =
      ξ⁻¹ * ∫ u in ξ * a..ξ * b, energy s f u := by
  rw [← smul_eq_mul, ← intervalIntegral.integral_comp_mul_left _ hξ]
  simp only [energy, mul_assoc, mul_left_comm ξ]

/-- Package B. A uniform bound for a real dilation of distinct integer frequencies. -/
theorem integral_energy_scale_le (s : Finset ℕ) (f : ℕ → ℤ) (hf : Set.InjOn f s)
    {ξ a b : ℝ} (hξ : ξ ≠ 0) (hab : a ≤ b) :
    (∫ t in a..b, energy s (fun i => ξ * f i) t) ≤ s.card * (b - a + 2 / |ξ|) := by
  rw [integral_energy_scale s (fun i => f i) hξ]
  rcases lt_or_gt_of_ne hξ with hn | hp
  · rw [intervalIntegral.integral_symm, mul_neg, ← neg_mul, abs_of_neg hn]
    refine (mul_le_mul_of_nonneg_left (integral_energy_le s f hf
      (mul_le_mul_of_nonpos_left hab hn.le)) (by simp [hn.le])).trans_eq ?_
    field_simp
    ring
  · rw [abs_of_pos hp]
    refine (mul_le_mul_of_nonneg_left (integral_energy_le s f hf
      (mul_le_mul_of_nonneg_left hab hp.le)) (by positivity)).trans_eq ?_
    field_simp

/-! ## The residue mesh and the stationary region -/

/-- Dirichlet's approximation with even numerator. The extra one in the denominator
allows the sharper constant `α + 2` for the mesh with `Q = ⌊√N⌋`. -/
theorem exists_mesh_step {α N : ℝ} (hα : 0 < α) (hN : 1 ≤ N) :
    ∃ (q : ℕ) (p : ℤ), 0 < q ∧ (q : ℝ) ≤ √N ∧ |q * α - 2 * p| ≤ 2 / √N ∧
      α * q / N * (1 + |(α - 2 * p / q) * N / α|) ≤ (α + 2) / √N := by
  have hN' : 0 < N := by linarith
  have hs : 1 ≤ √N := by simpa using Real.sqrt_le_sqrt hN
  have hQ : 0 < ⌊√N⌋₊ := Nat.floor_pos.mpr hs
  obtain ⟨q, hq, hq', h⟩ := Real.exists_nat_abs_mul_sub_round_le (α / 2) hQ
  let p := round (q * (α / 2))
  have hqN := (Nat.cast_le.mpr hq').trans (Nat.floor_le (Real.sqrt_nonneg N))
  have he : |q * α - 2 * p| ≤ 2 / √N := by
    rw [show (q : ℝ) * α - 2 * p = 2 * (q * (α / 2) - p) by ring,
      abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 2)]
    refine (mul_le_mul_of_nonneg_left h (by norm_num : (0 : ℝ) ≤ 2)).trans ?_
    rw [← mul_div_assoc, mul_one]
    exact div_le_div_of_nonneg_left (by norm_num) (by positivity)
      (Nat.lt_floor_add_one _).le
  refine ⟨q, p, hq, hqN, he, ?_⟩
  have e : α * q / N * ((α - 2 * p / q) * N / α) = q * α - 2 * p := by
    field_simp
  rw [mul_add, mul_one]
  have e' := congrArg abs e
  rw [abs_mul, abs_of_pos (by positivity : 0 < α * q / N)] at e'
  rw [e', add_div]
  refine add_le_add ?_ he
  rw [div_le_div_iff₀ hN' (by positivity), mul_assoc]
  exact mul_le_mul_of_nonneg_left ((mul_le_mul_of_nonneg_right hqN
    (Real.sqrt_nonneg _)).trans_eq (Real.mul_self_sqrt hN'.le)) hα.le

/-- The fractional representative on a progression equals the actual Phase 80 cut
remainder, including when the sample hits a reset exactly. -/
theorem mesh_remainder {α N : ℝ} (hα : 0 < α) (hN : 0 < N) {q : ℕ} (hq : 0 < q)
    (p : ℤ) (z k r : ℕ) :
    let x := α * (z + (q : ℝ) * k)
    let c := 2 * (p : ℝ) * z / q - r
    let A := (α - 2 * (p : ℝ) / q) * N / α
    2 * Int.fract ((c + A * (x / N)) / 2) = x - r - windowBase r x := by
  dsimp only
  rw [show (2 * (p : ℝ) * z / q - r +
      (α - 2 * p / q) * N / α * (α * (z + (q : ℝ) * k) / N)) / 2 =
      (α * (z + (q : ℝ) * k) - r) / 2 - ((p * (k : ℤ) : ℤ) : ℝ) by
        push_cast
        field_simp
        ring, Int.fract_sub_intCast, Int.fract, windowBase]
  push_cast
  ring

/-- The band `|A log 3 - 1/v| ≤ ε` on [1,3] has diameter at most `18 ε`. -/
theorem stationary_width {B ε u v : ℝ} (hu : u ∈ Set.Icc (1 : ℝ) 3)
    (hv : v ∈ Set.Icc (1 : ℝ) 3) (hu' : |B - 1 / u| ≤ ε) (hv' : |B - 1 / v| ≤ ε) :
    v - u ≤ 18 * ε := by
  have hu0 : 0 < u := by linarith [hu.1]
  have hv0 : 0 < v := by linarith [hv.1]
  have h : 1 / u - 1 / v ≤ 2 * ε := by
    linarith [(abs_le.mp hu').1, (abs_le.mp hv').2]
  rw [div_sub_div _ _ hu0.ne' hv0.ne', div_le_iff₀ (by positivity), one_mul, mul_one] at h
  have he := (abs_nonneg _).trans hu'
  have huv : u * v ≤ 3 * 3 := mul_le_mul hu.2 hv.2 hv0.le (by norm_num)
  nlinarith [mul_le_mul_of_nonneg_left huv he]

/-- Any finite collection of stationary samples in a residue mesh. -/
theorem stationary_count (s : Finset ℕ) {B ε x Δ : ℝ} (hΔ : 0 < Δ) (hε : 0 ≤ ε)
    (hs : ∀ i ∈ s, x + i * Δ ∈ Set.Icc (1 : ℝ) 3 ∧ |B - 1 / (x + i * Δ)| ≤ ε) :
    (s.card : ℝ) ≤ 18 * ε / Δ + 1 := by
  rcases s.eq_empty_or_nonempty with rfl | h
  · simp only [card_empty, Nat.cast_zero]
    positivity
  let a := s.min' h
  let b := s.max' h
  obtain ⟨ha, ha'⟩ := hs a (min'_mem _ _)
  obtain ⟨hb, hb'⟩ := hs b (max'_mem _ _)
  have hw : (b : ℝ) - a ≤ 18 * ε / Δ := by
    rw [le_div_iff₀ hΔ]
    linarith [stationary_width ha hb ha' hb']
  have hc : s.card ≤ (Icc a b).card := card_le_card fun i hi =>
    mem_Icc.mpr ⟨min'_le _ _ hi, le_max' _ _ hi⟩
  rw [Nat.card_Icc] at hc
  have h' : s.card + a ≤ b + 1 := by
    have : a ≤ b := min'_le _ _ (max'_mem _ h)
    omega
  have h'' : (s.card : ℝ) + a ≤ b + 1 := by exact_mod_cast h'
  linarith

/-! ## Smooth cells and resets -/

/-- Lipschitz constant for the energy, using absolute frequencies rather than a
maximum multiplied by the number of terms. -/
theorem energy_lipschitz (s : Finset ℕ) (f : ℕ → ℝ) (x y : ℝ) :
    |energy s f x - energy s f y| ≤
      4 * Real.pi * s.card * (∑ i ∈ s, |f i|) * |x - y| := by
  let P (t : ℝ) := ∑ i ∈ s, phase (f i * t)
  have hp (t : ℝ) : ‖P t‖ ≤ s.card :=
    (norm_sum_le _ _).trans_eq (by simp [norm_phase])
  have hd : ‖P x - P y‖ ≤ 2 * Real.pi * (∑ i ∈ s, |f i|) * |x - y| := by
    unfold P
    rw [← sum_sub_distrib, mul_sum, sum_mul]
    refine (norm_sum_le _ _).trans (sum_le_sum fun i _ => (phase_sub_le _ _).trans_eq ?_)
    rw [← mul_sub, abs_mul, ← mul_assoc]
  change |‖P x‖ ^ 2 - ‖P y‖ ^ 2| ≤ _
  rw [sq_sub_sq, abs_mul, abs_of_nonneg (by positivity : 0 ≤ ‖P x‖ + ‖P y‖)]
  refine (mul_le_mul (add_le_add (hp x) (hp y)) ((abs_norm_sub_norm_le _ _).trans hd)
    (abs_nonneg _) (by positivity)).trans_eq ?_
  ring

/-- The true residue parameter, right-continuous in the affine argument. -/
noncomputable def meshParameter (c A v : ℝ) : ℝ :=
  Real.exp (Real.log 3 * (2 * Int.fract ((c + A * v) / 2))) / v

private theorem exp_bound (t : ℝ) :
    Real.exp (Real.log 3 * (2 * Int.fract t)) ≤ 9 := by
  calc
    _ ≤ Real.exp (Real.log 3 + Real.log 3) := by
      apply Real.exp_le_exp.mpr
      nlinarith [Int.fract_lt_one t, Real.log_pos (by norm_num : (1 : ℝ) < 3)]
    _ = _ := by rw [Real.exp_add, Real.exp_log (by norm_num)]; norm_num

private theorem exp_diff {u v : ℝ} (hu : Real.exp u ≤ 9) (hv : Real.exp v ≤ 9) :
    |Real.exp u - Real.exp v| ≤ 9 * |u - v| := by
  have h (a b : ℝ) (ha : Real.exp a ≤ 9) :
      Real.exp a - Real.exp b ≤ 9 * |a - b| := by
    have h' := Real.add_one_le_exp (b - a)
    rw [Real.exp_sub, le_div_iff₀ (Real.exp_pos _)] at h'
    nlinarith [mul_le_mul_of_nonneg_left (le_abs_self (a - b)) (Real.exp_pos a).le,
      mul_le_mul_of_nonneg_right ha (abs_nonneg (a - b))]
  exact abs_sub_le_iff.mpr ⟨h u v hu, by rw [abs_sub_comm]; exact h v u hv⟩

/-- On a single floor branch the parameter has a uniform Lipschitz bound. -/
theorem meshParameter_lipschitz {c A u v : ℝ} (hu : 1 ≤ u) (hv : 1 ≤ v)
    (he : ⌊(c + A * u) / 2⌋ = ⌊(c + A * v) / 2⌋) :
    |meshParameter c A u - meshParameter c A v| ≤
      9 * (Real.log 3 * |A| + 1) * |u - v| := by
  let t (x : ℝ) := Real.log 3 * (2 * Int.fract ((c + A * x) / 2))
  have ht : t u - t v = Real.log 3 * A * (u - v) := by
    unfold t Int.fract
    rw [he]
    ring
  have hd : |Real.exp (t u) - Real.exp (t v)| ≤ 9 * |t u - t v| :=
    exp_diff (exp_bound _) (exp_bound _)
  rw [ht, abs_mul, abs_mul, abs_of_pos (Real.log_pos (by norm_num : (1 : ℝ) < 3))] at hd
  have hu' : 0 < u := by linarith
  have hv' : 0 < v := by linarith
  change |Real.exp (t u) / u - Real.exp (t v) / v| ≤ _
  rw [show Real.exp (t u) / u - Real.exp (t v) / v =
    (Real.exp (t u) - Real.exp (t v)) / u + Real.exp (t v) * (v - u) / (u * v) by
      field_simp
      ring]
  apply (abs_add_le _ _).trans
  rw [abs_div, abs_div, abs_mul, abs_of_pos (Real.exp_pos _), abs_of_pos hu',
    abs_of_pos (mul_pos hu' hv'), abs_sub_comm v]
  refine (add_le_add ((div_le_self (abs_nonneg _) hu).trans hd)
    ((div_le_self (by positivity) (one_le_mul_of_one_le_of_one_le hu hv)).trans
      (mul_le_mul_of_nonneg_right (exp_bound _) (abs_nonneg _)))).trans_eq ?_
  ring

/-- Signed so that both directions of traversal count resets positively. -/
private noncomputable def counter (c A v : ℝ) : ℤ :=
  if 0 ≤ A then ⌊(c + A * v) / 2⌋ else -⌊(c + A * v) / 2⌋

private theorem counter_mono (c A : ℝ) : Monotone (counter c A) := by
  intro u v huv
  unfold counter
  split
  · apply Int.floor_mono
    gcongr
  · apply neg_le_neg
    apply Int.floor_mono
    linarith [mul_le_mul_of_nonpos_left huv (by linarith : A ≤ 0)]

private theorem counter_bound (c A : ℝ) :
    (counter c A 3 : ℝ) - counter c A 1 ≤ |A| + 1 := by
  have h (v : ℝ) := Int.floor_le ((c + A * v) / 2)
  have h' (v : ℝ) := Int.lt_floor_add_one ((c + A * v) / 2)
  unfold counter
  split
  · linarith [h 3, h' 1, le_abs_self A]
  · push_cast
    linarith [h 1, h' 3, neg_le_abs A]

/-- Quadrature for consecutive full cells with any increasing variation majorant.
The sum of the errors telescopes, without continuity at cell boundaries. -/
theorem quadrature_le (G V : ℝ → ℝ) (hG : ∀ a b, IntervalIntegrable G volume a b)
    (hV : ∀ u v, 1 ≤ u → u ≤ v → v ≤ 3 → |G u - G v| ≤ V v - V u)
    (x : ℕ → ℝ) (n : ℕ) {Δ : ℝ} (hΔ : 0 ≤ Δ) (hx : ∀ i, x (i+1) = x i + Δ)
    (hl : 1 ≤ x 0) (hr : x n ≤ 3) :
    |Δ * (∑ i ∈ range n, G (x i)) - ∫ t in x 0..x n, G t| ≤ Δ * (V (x n) - V (x 0)) := by
  have hm : Monotone x := monotone_nat_of_le_succ fun i => by rw [hx]; linarith
  have hcell (i : ℕ) (hi : i ∈ range n) :
      |Δ * G (x i) - ∫ t in x i..x (i+1), G t| ≤ Δ * (V (x (i+1)) - V (x i)) := by
    have hxy := hm (Nat.le_succ i)
    have hl' := hl.trans (hm (Nat.zero_le i))
    have hr' := (hm (mem_range.mp hi : i + 1 ≤ n)).trans hr
    have h := intervalIntegral.norm_integral_le_of_norm_le_const
      (f := fun t => G (x i) - G t) (a := x i) (b := x (i+1))
      (C := V (x (i+1)) - V (x i)) (by
        rw [Set.uIoc_of_le hxy]
        intro t ht
        rw [Real.norm_eq_abs]
        have hv := hV (x i) t hl' ht.1.le (ht.2.trans hr')
        have hw := hV t (x (i+1)) (hl'.trans ht.1.le) ht.2 hr'
        linarith [abs_nonneg (G t - G (x (i+1)))])
    rw [intervalIntegral.integral_sub intervalIntegrable_const (hG _ _),
      intervalIntegral.integral_const, smul_eq_mul, Real.norm_eq_abs,
      show x (i+1) - x i = Δ by rw [hx]; ring, abs_of_nonneg hΔ, mul_comm _ Δ] at h
    exact h
  rw [← intervalIntegral.sum_integral_adjacent_intervals (a := x) (fun k _ => hG _ _),
    mul_sum, ← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum hcell).trans_eq ?_)
  rw [← mul_sum, sum_range_sub (fun i => V (x i))]

private theorem mesh_integrable (s : Finset ℕ) (f : ℕ → ℝ) (c A a b : ℝ) :
    IntervalIntegrable (fun t => energy s f (meshParameter c A t)) volume a b := by
  refine (intervalIntegrable_const (c := (s.card : ℝ) ^ 2)).mono_fun' ?_ ?_
  · apply Measurable.aestronglyMeasurable
    apply (continuous_energy s f).measurable.comp
    unfold meshParameter
    fun_prop
  · refine Filter.Eventually.of_forall fun t => ?_
    simp only [Real.norm_eq_abs, abs_of_nonneg (show 0 ≤ energy s f (meshParameter c A t)
      from sq_nonneg _)]
    exact energy_le _ _ _

/-- One progression, including the last sample. Positivity lets us enlarge the
integration domain, so there is no charge for the two unsampled gaps. -/
theorem mesh_sum_le (s : Finset ℕ) (f : ℕ → ℝ) (c A : ℝ)
    (x : ℕ → ℝ) (n : ℕ) {Δ : ℝ} (hΔ : 0 ≤ Δ) (hx : ∀ i, x (i+1) = x i + Δ)
    (hl : 1 ≤ x 0) (hr : x n ≤ 3) :
    Δ * (∑ i ∈ range (n+1), energy s f (meshParameter c A (x i))) ≤
      (∫ t in (1 : ℝ)..3, energy s f (meshParameter c A t)) +
      Δ * (2 * (4 * Real.pi * s.card * (∑ i ∈ s, |f i|)) * (9 * (Real.log 3 * |A| + 1)) +
        (s.card : ℝ) ^ 2 * (|A| + 2)) := by
  let G (v : ℝ) := energy s f (meshParameter c A v)
  let C := 4 * Real.pi * s.card * (∑ i ∈ s, |f i|)
  let L := C * (9 * (Real.log 3 * |A| + 1))
  let M := (s.card : ℝ) ^ 2
  let V (v : ℝ) := L * v + M * counter c A v
  have hC : 0 ≤ C := by unfold C; positivity
  have hlog : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hL : 0 ≤ L := by unfold L; positivity
  have hM : 0 ≤ M := sq_nonneg _
  have hV (u v : ℝ) (hu : 1 ≤ u) (huv : u ≤ v) (_ : v ≤ 3) :
      |G u - G v| ≤ V v - V u := by
    have hc := counter_mono c A huv
    rcases hc.eq_or_lt with he | ht
    · have he' : ⌊(c + A * u) / 2⌋ = ⌊(c + A * v) / 2⌋ := by
        unfold counter at he
        split at he <;> omega
      refine (energy_lipschitz _ _ _ _).trans ((mul_le_mul_of_nonneg_left
        (meshParameter_lipschitz hu (hu.trans huv) he') hC).trans_eq ?_)
      unfold V L
      rw [he, abs_sub_comm, abs_of_nonneg (sub_nonneg.mpr huv)]
      ring
    · have h1 : (counter c A u : ℝ) + 1 ≤ counter c A v := by
        exact_mod_cast (show counter c A u + 1 ≤ counter c A v by omega)
      have h2 : |G u - G v| ≤ M := by
        have hu' : 0 ≤ G u := sq_nonneg _
        have hv' : 0 ≤ G v := sq_nonneg _
        exact abs_sub_le_iff.mpr ⟨(sub_le_self _ hv').trans (energy_le _ _ _),
          (sub_le_self _ hu').trans (energy_le _ _ _)⟩
      apply h2.trans
      unfold V
      nlinarith [mul_le_mul_of_nonneg_left huv hL, mul_le_mul_of_nonneg_left h1 hM]
  have hxn : x 0 ≤ x n :=
    (monotone_nat_of_le_succ (f := x) fun i => by rw [hx]; linarith) (Nat.zero_le _)
  have hq := (le_abs_self _).trans (quadrature_le G V (mesh_integrable s f c A)
    hV x n hΔ hx hl hr)
  have hi := intervalIntegral.integral_mono_interval (μ := volume) (f := G)
    hl hxn hr (Filter.Eventually.of_forall fun _ => sq_nonneg _) (mesh_integrable s f c A _ _)
  have hv : V (x n) - V (x 0) + G (x n) ≤ 2 * L + M * (|A| + 2) := by
    have hcnt : (counter c A (x n) : ℝ) - counter c A (x 0) ≤ |A| + 1 :=
      (sub_le_sub (Int.cast_le.mpr (counter_mono c A hr))
        (Int.cast_le.mpr (counter_mono c A hl))).trans (counter_bound _ _)
    have hg : G (x n) ≤ M := energy_le _ _ _
    unfold V
    nlinarith [mul_le_mul_of_nonneg_left hcnt hM, mul_le_mul_of_nonneg_left hl hL,
      mul_le_mul_of_nonneg_left hr hL]
  change Δ * (∑ i ∈ range (n+1), G (x i)) ≤ (∫ t in (1 : ℝ)..3, G t) +
    Δ * (2 * C * (9 * (Real.log 3 * |A| + 1)) + M * (|A| + 2))
  rw [sum_range_succ, mul_assoc 2 C]
  change _ ≤ _ + Δ * (2 * L + M * (|A| + 2))
  linarith [mul_le_mul_of_nonneg_left hv hΔ]

/-! ## Substitution away from the stationary region -/

/-- On one closed branch of the affine lift, including either endpoint convention,
a one-sided lower bound on the logarithmic derivative gives a uniform integral
bound. The frequency dilation and the derivative can independently have either sign. -/
theorem nonstationary_integral_le (s : Finset ℕ) (f : ℕ → ℤ) (hf : Set.InjOn f s)
    {ξ c A a b δ : ℝ} (hξ : ξ ≠ 0) (ha : 1 ≤ a) (hab : a ≤ b) (hb : b ≤ 3)
    (j : ℤ) (hj : ∀ v ∈ Set.Icc a b, 0 ≤ c + A * v - 2 * j ∧ c + A * v - 2 * j ≤ 2)
    (hj' : ∀ v ∈ Set.Ioo a b, ⌊(c + A * v) / 2⌋ = j)
    (hδ : 0 < δ) (hg : (∀ v ∈ Set.Ioo a b, δ ≤ A * Real.log 3 - 1 / v) ∨
      (∀ v ∈ Set.Ioo a b, A * Real.log 3 - 1 / v ≤ -δ)) :
    (∫ v in a..b, energy s (fun i => ξ * f i) (meshParameter c A v)) ≤
      s.card * (9 + 2 / |ξ|) * 3 / δ := by
  let T (v : ℝ) := Real.exp (Real.log 3 * (c + A * v - 2 * j)) / v
  let D (v : ℝ) := T v * (A * Real.log 3 - 1 / v)
  let F := energy s (fun i => ξ * f i)
  have hp (v : ℝ) (hv : v ∈ Set.uIcc a b) : 1 ≤ v := by
    rw [Set.uIcc_of_le hab] at hv
    exact ha.trans hv.1
  have hd (v : ℝ) (hv : v ∈ Set.uIcc a b) : HasDerivAt T (D v) v := by
    have hv' : v ≠ 0 := by linarith [hp v hv]
    have h := (((((hasDerivAt_id' v).const_mul A).const_add c).sub_const
      (2 * (j : ℝ))).const_mul (Real.log 3)).exp.div (hasDerivAt_id' v) hv'
    convert h using 1
    unfold D T
    field_simp
  have ht : ContinuousOn T (Set.uIcc a b) :=
    fun v hv => (hd v hv).continuousAt.continuousWithinAt
  have hd' : ContinuousOn D (Set.uIcc a b) :=
    ht.mul (continuousOn_const.sub (continuousOn_const.div continuousOn_id
      fun v hv => by change v ≠ 0; linarith [hp v hv]))
  have hF : Continuous F := continuous_energy _ _
  have hi := intervalIntegral.integral_comp_mul_deriv hd hd' hF
  have hI : IntervalIntegrable (fun v => (F ∘ T) v * D v) volume a b :=
    ((hF.comp_continuousOn ht).mul hd').intervalIntegrable
  have hT (v : ℝ) (hv : v ∈ Set.Icc a b) : 1 / 3 ≤ T v ∧ T v ≤ 9 := by
    have hv1 := ha.trans hv.1
    have hv3 := hv.2.trans hb
    have hlog := Real.log_pos (by norm_num : (1 : ℝ) < 3)
    unfold T
    constructor
    · refine div_le_div₀ (by positivity) ?_ (by linarith) hv3
      exact Real.one_le_exp_iff.mpr (mul_nonneg hlog.le (hj _ hv).1)
    · refine (div_le_self (Real.exp_pos _).le hv1).trans ?_
      calc
        _ ≤ Real.exp (Real.log 3 + Real.log 3) := by
          apply Real.exp_le_exp.mpr
          nlinarith [(hj _ hv).2]
        _ = 9 := by rw [Real.exp_add, Real.exp_log (by norm_num)]; norm_num
  have hbound (u v : ℝ) (hu : u ∈ Set.Icc a b) (hv : v ∈ Set.Icc a b) :
      (∫ t in T u..T v, F t) ≤ s.card * (9 + 2 / |ξ|) := by
    rcases le_total (T u) (T v) with h | h
    · refine (integral_energy_scale_le s f hf hξ h).trans ?_
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      linarith [(hT u hu).1, (hT v hv).2]
    · rw [intervalIntegral.integral_symm]
      exact (neg_nonpos.mpr (intervalIntegral.integral_nonneg h
        (fun _ _ => sq_nonneg _))).trans (by positivity)
  have he (v : ℝ) (hv : v ∈ Set.Ioo a b) : meshParameter c A v = T v := by
    unfold meshParameter T Int.fract
    rw [hj' v hv, show 2 * ((c + A * v) / 2 - j) = c + A * v - 2 * j by ring]
  rw [le_div_iff₀ hδ, ← div_le_iff₀ (by norm_num : (0 : ℝ) < 3), mul_div_assoc,
    ← intervalIntegral.integral_mul_const]
  have hi' := (mesh_integrable s (fun i => ξ * f i) c A a b).mul_const (δ / 3)
  rcases hg with hg | hg
  · refine (intervalIntegral.integral_mono_on_of_le_Ioo hab hi' hI ?_).trans
      (hi.le.trans (hbound a b ⟨le_rfl, hab⟩ ⟨hab, le_rfl⟩))
    intro v hv
    rw [he v hv]
    apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
    unfold D
    nlinarith [(hT v ⟨hv.1.le, hv.2.le⟩).1, hg v hv]
  · refine (intervalIntegral.integral_mono_on_of_le_Ioo hab hi' hI.neg ?_).trans ?_
    · intro v hv
      simp only [Pi.neg_apply, Function.comp_apply, he v hv, ← mul_neg]
      apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
      unfold D
      nlinarith [(hT v ⟨hv.1.le, hv.2.le⟩).1, hg v hv]
    · simp only [Pi.neg_apply, intervalIntegral.integral_neg, hi,
        ← intervalIntegral.integral_symm]
      exact hbound b a ⟨hab, le_rfl⟩ ⟨le_rfl, hab⟩

/-- Cut where a downward closed predicate ceases to hold. Neither value at the cut
is prescribed, which matters when a decreasing branch hits a reset. -/
private theorem split_at {a b : ℝ} (hab : a ≤ b) (P : ℝ → Prop)
    (hP : ∀ x ∈ Set.Ioo a b, ∀ y ∈ Set.Ioo a b, x ≤ y → P y → P x) :
    ∃ t ∈ Set.Icc a b, (∀ x ∈ Set.Ioo a t, P x) ∧ ∀ x ∈ Set.Ioo t b, ¬P x := by
  let S := {x | x ∈ Set.Ioo a b ∧ P x}
  by_cases hs : S.Nonempty
  · have hb : b ∈ upperBounds S := fun _ h => h.1.2.le
    have ht := csSup_le hs hb
    obtain ⟨z, hz⟩ := id hs
    have ha := hz.1.1.le.trans (le_csSup ⟨b, hb⟩ hz)
    refine ⟨sSup S, ⟨ha, ht⟩, ?_, ?_⟩
    · intro x hx
      obtain ⟨y, hy, hxy⟩ := exists_lt_of_lt_csSup hs hx.2
      exact hP x ⟨hx.1, hx.2.trans_le ht⟩ y hy.1 hxy.le hy.2
    · intro x hx h
      exact hx.1.not_ge (le_csSup ⟨b, hb⟩ (show x ∈ S from ⟨⟨ha.trans_lt hx.1, hx.2⟩, h⟩))
  · exact ⟨a, ⟨le_rfl, hab⟩, fun x hx => False.elim (hx.1.not_ge hx.2.le),
      fun x hx h => hs ⟨x, hx, h⟩⟩

/-- Sum a per-branch bound by cutting at the first change of the integer counter. -/
private theorem sum_branches (G : ℝ → ℝ) (hG : ∀ a b, IntervalIntegrable G volume a b)
    (C : ℝ → ℤ) (hm : Monotone C) {B : ℝ} (hB : 0 ≤ B) {a b : ℝ} (hab : a ≤ b)
    (h : ∀ u v, a ≤ u → u < v → v ≤ b → ∀ j : ℤ,
      (∀ x ∈ Set.Ioo u v, C x = j) → (∫ x in u..v, G x) ≤ B)
    (l : ℤ) (n : ℕ) (hc : ∀ x ∈ Set.Ioo a b, l ≤ C x ∧ C x ≤ l + n) :
    (∫ x in a..b, G x) ≤ ((n : ℝ) + 1) * B := by
  induction n generalizing a l with
  | zero =>
    simp only [Nat.cast_zero, zero_add, one_mul]
    rcases hab.eq_or_lt with rfl | hab'
    · simpa using hB
    exact h a b le_rfl hab' le_rfl l fun x hx => by have := hc x hx; omega
  | succ n ih =>
    obtain ⟨t, ht, h1, h2⟩ := split_at hab (fun x => C x ≤ l)
      (fun _ _ _ _ hxy hy => (hm hxy).trans hy)
    have hleft : (∫ x in a..t, G x) ≤ B := by
      rcases ht.1.eq_or_lt with rfl | hlt
      · simpa using hB
      exact h a t le_rfl hlt ht.2 l fun x hx =>
        le_antisymm (h1 x hx) (hc x ⟨hx.1, hx.2.trans_le ht.2⟩).1
    have hright := ih ht.2 (fun u v hu => h u v (ht.1.trans hu)) (l + 1)
      (fun x hx => by
        have := hc x ⟨ht.1.trans_lt hx.1, hx.2⟩
        have := h2 x hx
        omega)
    rw [← intervalIntegral.integral_add_adjacent_intervals (hG a t) (hG t b)]
    push_cast
    linarith

private theorem outer_integral (s : Finset ℕ) (f : ℕ → ℤ) (hf : Set.InjOn f s)
    {ξ c A a b δ : ℝ} (hξ : ξ ≠ 0) (ha : 1 ≤ a) (hab : a ≤ b) (hb : b ≤ 3)
    (hδ : 0 < δ) (hg : (∀ v ∈ Set.Ioo a b, δ ≤ A * Real.log 3 - 1 / v) ∨
      (∀ v ∈ Set.Ioo a b, A * Real.log 3 - 1 / v ≤ -δ)) :
    (∫ v in a..b, energy s (fun i => ξ * f i) (meshParameter c A v)) ≤
      (|A| + 2) * (s.card * (9 + 2 / |ξ|) * 3 / δ) := by
  let C := counter c A
  have hm : Monotone C := counter_mono _ _
  let n := (C 3 - C 1).toNat
  have hn : (n : ℤ) = C 3 - C 1 := Int.toNat_of_nonneg (sub_nonneg.mpr (hm (by norm_num)))
  have hn' : (n : ℝ) + 1 ≤ |A| + 2 := by
    have e : (n : ℝ) = C 3 - (C 1 : ℝ) := by exact_mod_cast hn
    rw [e]
    exact (add_le_add_left (counter_bound c A) 1).trans_eq (by ring)
  refine le_trans ?_ (mul_le_mul_of_nonneg_right hn' (by positivity))
  refine sum_branches _ (mesh_integrable _ _ _ _) C hm (by positivity) hab ?_ (C 1) n ?_
  · intro u v hu huv hv j hj
    let k := if 0 ≤ A then j else -j
    have he (x : ℝ) (hx : x ∈ Set.Ioo u v) : ⌊(c + A * x) / 2⌋ = k := by
      have e := hj x hx
      unfold C counter at e
      unfold k
      by_cases h : 0 ≤ A <;> simp [h] at e ⊢ <;> omega
    refine nonstationary_integral_le s f hf hξ (ha.trans hu) huv.le (hv.trans hb)
      k ?_ he hδ ?_
    · have hh : Set.Ioo u v ⊆ (fun x => c + A * x - 2 * k) ⁻¹' Set.Icc (0 : ℝ) 2 := by
        intro x hx
        obtain ⟨h1, h2⟩ := Int.floor_eq_iff.mp (he x hx)
        exact ⟨by linarith, by linarith⟩
      have hc := closure_minimal hh (isClosed_Icc.preimage (by fun_prop))
      rw [closure_Ioo huv.ne] at hc
      exact fun x hx => hc hx
    · have sub : Set.Ioo u v ⊆ Set.Ioo a b :=
        fun _ hx => ⟨hu.trans_lt hx.1, hx.2.trans_le hv⟩
      exact hg.imp (fun h x hx => h x (sub hx)) (fun h x hx => h x (sub hx))
  · intro x hx
    rw [hn, add_sub_cancel]
    exact ⟨hm (ha.trans hx.1.le), hm (hx.2.le.trans hb)⟩

/-- Continuous fixed-interval estimate, uniform in the slope and intercept.
With `ε = 1 / √K` and at most `K` terms this costs order `K^(3/2)` for dilations
bounded away from zero. -/
theorem mesh_integral_le (s : Finset ℕ) (f : ℕ → ℤ) (hf : Set.InjOn f s)
    {ξ ε : ℝ} (hξ : ξ ≠ 0) (hε : 0 < ε) (hε' : ε ≤ 1) (c A : ℝ) :
    (∫ v in (1 : ℝ)..3, energy s (fun i => ξ * f i) (meshParameter c A v)) ≤
      72 * s.card * (9 + 2 / |ξ|) / ε + 18 * ε * (s.card : ℝ) ^ 2 := by
  let g (v : ℝ) := A * Real.log 3 - 1 / v
  let δ := (|A| + 1) * ε / 6
  let G (v : ℝ) := energy s (fun i => ξ * f i) (meshParameter c A v)
  have hi (u v : ℝ) : IntervalIntegrable G volume u v := mesh_integrable _ _ _ _ _ _
  have hδ : 0 < δ := by unfold δ; positivity
  have hm {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) : g u ≤ g v :=
    sub_le_sub_left (one_div_le_one_div_of_le (by linarith) huv) _
  obtain ⟨a, ha, hleft, hl⟩ := split_at (by norm_num : (1 : ℝ) ≤ 3)
    (fun x => g x ≤ -δ) (fun _ hx _ _ hxy hy => (hm hx.1.le hxy).trans hy)
  obtain ⟨b, hb, hr, hright⟩ := split_at ha.2 (fun x => g x ≤ δ)
    (fun _ hx _ _ hxy hy => (hm (ha.1.trans hx.1.le) hxy).trans hy)
  have h1 := outer_integral s f hf (c := c) hξ le_rfl ha.1 ha.2 hδ (Or.inr hleft)
  have h2 := outer_integral s f hf (c := c) (A := A) hξ (ha.1.trans hb.1)
    hb.2 le_rfl hδ (Or.inl fun x hx => (lt_of_not_ge (hright x hx)).le)
  have hw : b - a ≤ 18 * ε := by
    rcases hb.1.eq_or_lt with he | hlt
    · rw [he, sub_self]; positivity
    have hband (v : ℝ) (hv : v ∈ Set.Ioo a b) : |g v| ≤ ε := by
      have hgv : |g v| ≤ δ := abs_le.mpr
        ⟨(lt_of_not_ge (hl v ⟨hv.1, hv.2.trans_le hb.2⟩)).le, hr v hv⟩
      have hlog : 2 / 3 ≤ Real.log 3 := by
        have h := Real.log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 3⁻¹)
        rw [Real.log_inv] at h
        linarith
      have hv1 := ha.1.trans hv.1.le
      have hA : |A| * Real.log 3 ≤ δ + 1 := by
        rw [← abs_of_pos (by linarith : 0 < Real.log 3), ← abs_mul]
        have h := abs_add_le (g v) (1 / v)
        unfold g at h
        rw [sub_add_cancel, abs_of_pos (by positivity : 0 < 1 / v)] at h
        exact h.trans (add_le_add hgv (div_le_self (by norm_num) hv1))
      have hd : δ ≤ (|A| + 1) / 6 := by
        unfold δ
        nlinarith [abs_nonneg A]
      have hA' : |A| ≤ 5 := by nlinarith [abs_nonneg A]
      exact hgv.trans (by unfold δ; nlinarith)
    have hc : ContinuousOn g (Set.Icc a b) :=
      continuousOn_const.sub (continuousOn_const.div continuousOn_id
        fun x hx => by change x ≠ 0; linarith [hx.1, ha.1])
    have hsub : Set.Ioo a b ⊆ {v | v ∈ Set.Icc a b ∧ |g v| ≤ ε} :=
      fun v hv => ⟨Set.Ioo_subset_Icc_self hv, hband v hv⟩
    have hcl := closure_minimal hsub (hc.abs.preimage_isClosed_of_isClosed isClosed_Icc isClosed_Iic)
    rw [closure_Ioo hlt.ne] at hcl
    exact stationary_width ha ⟨ha.1.trans hb.1, hb.2⟩
      (hcl (Set.left_mem_Icc.mpr hb.1)).2 (hcl (Set.right_mem_Icc.mpr hb.1)).2
  have hmid : (∫ x in a..b, G x) ≤ 18 * ε * (s.card : ℝ) ^ 2 := by
    refine (intervalIntegral.integral_mono_on hb.1 (hi _ _) (intervalIntegrable_const
      (c := (s.card : ℝ) ^ 2)) (fun _ _ => energy_le _ _ _)).trans ?_
    rw [intervalIntegral.integral_const, smul_eq_mul]
    exact mul_le_mul_of_nonneg_right hw (sq_nonneg _)
  have he : 2 * ((|A| + 2) * (s.card * (9 + 2 / |ξ|) * 3 / δ)) ≤
      72 * s.card * (9 + 2 / |ξ|) / ε := by
    unfold δ
    rw [← mul_div_assoc, ← mul_div_assoc, div_le_div_iff₀ (by positivity) hε]
    have hn : 0 ≤ |A| * s.card * (9 + 2 / |ξ|) * ε := by positivity
    linarith
  change (∫ x in (1 : ℝ)..3, G x) ≤ _
  rw [← intervalIntegral.integral_add_adjacent_intervals (hi 1 a) (hi a 3),
    ← intervalIntegral.integral_add_adjacent_intervals (hi a b) (hi b 3)]
  exact (add_le_add h1 (add_le_add hmid h2)).trans (by linarith)

/-! ## Summing the progressions -/

/-- The linearized parameter at a shell point `x = α n`. -/
noncomputable def shellParameter (r : ℕ) (N x : ℝ) : ℝ :=
  (3 : ℝ) ^ (x - r - windowBase r x) / (x / N)

private theorem progression_le (s : Finset ℕ) (f : ℕ → ℤ) (hf : Set.InjOn f s)
    {ξ ε : ℝ} (hξ : ξ ≠ 0) (hε : 0 < ε) (hε' : ε ≤ 1)
    (c A Δ H : ℝ) (hΔ : 0 < Δ) (hH : Δ * (1 + |A|) ≤ H)
    (x : ℕ → ℝ) (hx : ∀ i, x (i+1) = x i + Δ)
    (t : Finset ℕ) (ht : ∀ i ∈ t, x i ∈ Set.Icc (1 : ℝ) 3) :
    Δ * (∑ i ∈ t, energy s (fun j => ξ * f j) (meshParameter c A (x i))) ≤
      72 * s.card * (9 + 2 / |ξ|) / ε + 18 * ε * (s.card : ℝ) ^ 2 +
        H * (36 * (4 * Real.pi * s.card * (∑ j ∈ s, |ξ * f j|)) + 2 * (s.card : ℝ) ^ 2) := by
  have hH' : 0 ≤ H := le_trans (by positivity) hH
  rcases t.eq_empty_or_nonempty with rfl | hn
  · rw [sum_empty, mul_zero]
    positivity
  let a := t.min' hn
  let b := t.max' hn
  let G (i : ℕ) := energy s (fun j => ξ * f j) (meshParameter c A (x i))
  have hab : a ≤ b := min'_le _ _ (max'_mem _ hn)
  have he : (∑ i ∈ t, G i) ≤ ∑ i ∈ range (b-a+1), G (a+i) := by
    have hsub : t ⊆ Ico a (b+1) := fun i hi =>
      mem_Ico.mpr ⟨min'_le _ _ hi, Nat.lt_succ_of_le (le_max' _ _ hi)⟩
    refine (sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => sq_nonneg _)).trans_eq ?_
    rw [sum_Ico_eq_sum_range, show b + 1 - a = b - a + 1 by omega]
    rfl
  have hl := (ht a (min'_mem _ _)).1
  have hr := (ht b (max'_mem _ _)).2
  have hm := mesh_sum_le s (fun j => ξ * f j) c A (fun i => x (a+i)) (b-a) hΔ.le
    (fun i => by simp only [← Nat.add_assoc, hx])
    (by simpa using hl) (by simpa [Nat.add_sub_of_le hab] using hr)
  refine (mul_le_mul_of_nonneg_left he hΔ.le).trans (hm.trans
    (add_le_add (mesh_integral_le s f hf hξ hε hε' c A) ?_))
  let C := 4 * Real.pi * s.card * (∑ j ∈ s, |ξ * f j|)
  have hC : 0 ≤ C := by unfold C; positivity
  refine le_trans ?_ (mul_le_mul_of_nonneg_right hH (by positivity))
  rw [mul_assoc Δ]
  apply mul_le_mul_of_nonneg_left _ hΔ.le
  have hlog := Real.log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 3)
  have hl' : Real.log 3 * |A| + 1 ≤ 2 * (1 + |A|) := by
    nlinarith [abs_nonneg A]
  change 2 * C * _ + _ ≤ _ * (36 * C + _)
  nlinarith [mul_le_mul_of_nonneg_left hl' hC,
    mul_nonneg (abs_nonneg A) (sq_nonneg (s.card : ℝ))]

/-- Fixed-interval second moment on arbitrary kept starts, for any set of distinct
integral frequencies dilated by one nonzero real. -/
theorem fixed_sum_le (s : Finset ℕ) (f : ℕ → ℤ) (hf : Set.InjOn f s)
    {ξ ε α N : ℝ} (hξ : ξ ≠ 0) (hε : 0 < ε) (hε' : ε ≤ 1)
    (hα : 0 < α) (hN : 1 ≤ N) (r : ℕ)
    (S : Finset ℕ) (hS : ∀ n ∈ S, α * n / N ∈ Set.Icc (1 : ℝ) 3) :
    (∑ n ∈ S, energy s (fun j => ξ * f j) (shellParameter r N (α * n))) ≤
      N / α * (72 * s.card * (9 + 2 / |ξ|) / ε + 18 * ε * (s.card : ℝ) ^ 2 +
        (α + 2) / √N *
          (36 * (4 * Real.pi * s.card * (∑ j ∈ s, |ξ * f j|)) + 2 * (s.card : ℝ) ^ 2)) := by
  obtain ⟨q, p, hq, _, _, hmesh⟩ := exists_mesh_step hα hN
  have hN' : 0 < N := by linarith
  let Δ := α * q / N
  let A := (α - 2 * p / q) * N / α
  have hΔ : 0 < Δ := by unfold Δ; positivity
  let F (n : ℕ) := energy s (fun j => ξ * f j) (shellParameter r N (α * n))
  let B := 72 * s.card * (9 + 2 / |ξ|) / ε + 18 * ε * (s.card : ℝ) ^ 2 +
    (α + 2) / √N * (36 * (4 * Real.pi * s.card * (∑ j ∈ s, |ξ * f j|)) +
      2 * (s.card : ℝ) ^ 2)
  have hres (z : ℕ) : Δ * (∑ n ∈ S with n % q = z, F n) ≤ B := by
    let U := S.filter (fun n => n % q = z)
    let c := 2 * (p : ℝ) * z / q - r
    let x (k : ℕ) := α * (z + (q : ℝ) * k) / N
    have hx (i : ℕ) : x (i+1) = x i + Δ := by unfold x Δ; push_cast; ring
    have he (n : ℕ) (hn : n ∈ U) : z + q * (n / q) = n := by
      rw [← (mem_filter.mp hn).2, Nat.mod_add_div]
    have he' (n : ℕ) (hn : n ∈ U) : (z : ℝ) + (q : ℝ) * ↑(n / q) = n := by
      exact_mod_cast he n hn
    have hsub : ∀ k ∈ U.image (· / q), x k ∈ Set.Icc (1 : ℝ) 3 := by
      intro k hk
      obtain ⟨n, hn, rfl⟩ := mem_image.mp hk
      unfold x
      rw [he' n hn]
      exact hS n (mem_filter.mp hn).1
    have h := progression_le s f hf hξ hε hε' c A Δ _ hΔ hmesh x hx _ hsub
    rw [sum_image (by
      intro m hm n hn hmn
      change m / q = n / q at hmn
      exact (he m hm).symm.trans (by rw [hmn, he n hn]))] at h
    refine le_trans (le_of_eq (congrArg (Δ * ·) (sum_congr rfl ?_))) h
    intro n hn
    have hr := mesh_remainder hα hN' hq p z (n / q) r
    change 2 * Int.fract ((c + A * x (n / q)) / 2) = _ at hr
    unfold F shellParameter meshParameter
    rw [hr, Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 3)]
    unfold x
    rw [he' n hn]
  change (∑ n ∈ S, F n) ≤ N / α * B
  rw [← sum_fiberwise_of_maps_to (t := range q) (g := fun n => n % q)
    (fun n _ => mem_range.mpr (Nat.mod_lt n hq)) F]
  apply le_of_mul_le_mul_left _ hΔ
  rw [mul_sum]
  refine (sum_le_sum (fun z _ => hres z)).trans_eq ?_
  rw [sum_const, card_range, nsmul_eq_mul]
  unfold Δ
  field_simp

/-- Moving lacunary sums after linearizing the denominator. Divide by the block
width for the mean. The grid error is valid even when `J > K`. -/
theorem moving_lacunary_le {ξ ε α N : ℝ} (hξ : ξ ≠ 0) (hε : 0 < ε) (hε' : ε ≤ 1)
    (hα : 0 < α) (hN : 1 ≤ N) (r : ℕ)
    (S : Finset ℕ) (hS : ∀ n ∈ S, α * n / N ∈ Set.Icc (1 : ℝ) 3)
    {K J : ℕ} (hJ : 0 < J) (a b : ℕ → ℕ)
    (hab : ∀ n ∈ S, a n ≤ b n) (hb : ∀ n ∈ S, b n ≤ K) :
    ∑ n ∈ S, ‖∑ i ∈ Ico (a n) (b n),
      phase (ξ * 9 ^ i * shellParameter r N (α * n))‖ ≤
      S.card * (2 * (↑((K + J - 1) / J) : ℝ)) +
        Real.sqrt (S.card * ((J : ℝ) + 1) ^ 2 * (N / α *
          (72 * K * (9 + 2 / |ξ|) / ε + 18 * ε * (K : ℝ) ^ 2 +
            (α + 2) / √N * (36 * (4 * Real.pi * K * (|ξ| * (9 ^ K / 8))) +
              2 * (K : ℝ) ^ 2)))) := by
  let z (n i : ℕ) := phase (ξ * 9 ^ i * shellParameter r N (α * n))
  let B := N / α * (72 * K * (9 + 2 / |ξ|) / ε + 18 * ε * (K : ℝ) ^ 2 +
    (α + 2) / √N * (36 * (4 * Real.pi * K * (|ξ| * (9 ^ K / 8))) + 2 * (K : ℝ) ^ 2))
  have hN' : 0 < N := by linarith
  have hfix (s : Finset ℕ) (hs : s ⊆ range K) :
      (∑ n ∈ S, ‖∑ i ∈ s, z n i‖ ^ 2) ≤ B := by
    have hc : (s.card : ℝ) ≤ K := by exact_mod_cast (card_le_card hs).trans_eq (card_range _)
    have hgeom : ∑ j ∈ s, |ξ * (9 : ℝ) ^ j| ≤ |ξ| * (9 ^ K / 8) := by
      simp_rw [abs_mul, abs_pow, abs_of_pos (by norm_num : (0 : ℝ) < 9)]
      rw [← mul_sum]
      apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
      refine (sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => by positivity)).trans ?_
      linarith [geom_sum_mul (9 : ℝ) K]
    have hf : Set.InjOn (fun i : ℕ => (9 : ℤ) ^ i) s :=
      (pow_right_strictMono₀ (by norm_num : (1 : ℤ) < 9)).injective.injOn
    have h := fixed_sum_le s _ hf hξ hε hε' hα hN r S hS
    push_cast at h
    refine h.trans ?_
    unfold B
    gcongr
  refine (moving_sum_le S hJ a b hab hb z (fun _ _ _ _ => (norm_phase _).le)).trans ?_
  apply add_le_add le_rfl
  apply Real.sqrt_le_sqrt
  rw [mul_assoc (S.card : ℝ)]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  refine (sum_le_sum (fun i _ => sum_le_sum (fun j hj => hfix
    (Ico (i * K / J) (j * K / J)) ?_))).trans_eq ?_
  · intro k hk
    have h : j ≤ J := Nat.le_of_lt_succ (mem_range.mp hj)
    have hj' : j * K / J ≤ K :=
      (Nat.div_le_div_right (Nat.mul_le_mul_right K h)).trans_eq (Nat.mul_div_cancel_left _ hJ)
    exact mem_range.mpr ((mem_Ico.mp hk).2.trans_le hj')
  · simp only [sum_const, card_range, nsmul_eq_mul, Nat.cast_add, Nat.cast_one]
    rw [sq, mul_assoc]

/-! ## Replacing the linear denominator -/

/-- Pointwise linearization for the retained slot `m = B(x) - (2i+1)`, with `N = 3^r`.
The multiplier `d` may be real. -/
theorem denominator_error {r K i : ℕ} (hi : i < K) {N x m : ℝ}
    (hN : N = (3 : ℝ) ^ r) (hx : N ≤ x)
    (hm : N ≤ m) (hslot : m = windowBase r x - (2 * (i : ℝ) + 1)) (d : ℝ) :
    ‖phase (2 * d * (3 : ℝ) ^ (x - m) / m) -
      phase (6 * d * 9 ^ i * shellParameter r N x)‖ ≤
        108 * Real.pi * |d| * (r + 2 * (K : ℝ) + 2) / N * 9 ^ i := by
  have hn : 0 < N := by rw [hN]; positivity
  have hm' := hn.trans_le hm
  have hx' := hn.trans_le hx
  let θ := x - r - windowBase r x
  have ht : 0 ≤ θ ∧ θ ≤ 2 := by
    unfold θ windowBase
    push_cast
    constructor <;> linarith [Int.floor_le ((x-r)/2), Int.lt_floor_add_one ((x-r)/2)]
  have ht' : (3 : ℝ) ^ θ ≤ 9 := by
    refine (Real.rpow_le_rpow_of_exponent_le (by norm_num : (1 : ℝ) ≤ 3) ht.2).trans ?_
    norm_num
  have he : (3 : ℝ) ^ (x - m) = N * 3 ^ θ * 9 ^ i * 3 := by
    rw [show x - m = (r : ℝ) + θ + 2 * i + 1 by unfold θ; linarith,
      Real.rpow_add (by norm_num : (0 : ℝ) < 3),
      Real.rpow_add (by norm_num : (0 : ℝ) < 3),
      Real.rpow_add (by norm_num : (0 : ℝ) < 3), Real.rpow_one, Real.rpow_natCast, hN,
      Real.rpow_mul_natCast (by norm_num : (0 : ℝ) ≤ 3)]
    norm_num
  have herr : |x - m| ≤ (r + 2 * (K : ℝ) + 2) := by
    have hi' : (i : ℝ) + 1 ≤ K := by exact_mod_cast hi
    have he' : x - m = r + θ + 2 * i + 1 := by unfold θ; linarith
    rw [abs_le]
    constructor <;> linarith [Nat.cast_nonneg (α := ℝ) i, Nat.cast_nonneg (α := ℝ) r]
  refine (phase_sub_le _ _).trans ?_
  rw [he, show 2 * d * (N * 3 ^ θ * 9 ^ i * 3) / m - 6 * d * 9 ^ i * shellParameter r N x =
      6 * d * 9 ^ i * 3 ^ θ * (x - m) * N / (m * x) by
        change _ - 6 * d * 9 ^ i * (3 ^ θ / (x / N)) = _
        field_simp
        ring]
  simp only [abs_div, abs_mul, abs_of_pos hm', abs_of_pos hx', abs_of_pos hn,
    abs_of_pos (by positivity : (0 : ℝ) < 3 ^ θ), abs_of_pos (by positivity : (0 : ℝ) < 9 ^ i),
    abs_of_pos (by norm_num : (0 : ℝ) < 6)]
  calc
    _ ≤ 2 * Real.pi * (6 * |d| * 9 ^ i * 9 * (r + 2 * (K : ℝ) + 2) * N / (N * N)) := by
      gcongr
    _ = _ := by field_simp; ring

/-- The whole denominator error on any retained subinterval. Sum this inequality
over starts and use `moving_lacunary_le` with `ξ = 6d`. -/
theorem denominator_sum_error {r K : ℕ} {N x : ℝ}
    (hN : N = (3 : ℝ) ^ r) (hx : N ≤ x) (s : Finset ℕ) (hs : s ⊆ range K)
    (m : ℕ → ℝ) (hm : ∀ i ∈ s, N ≤ m i)
    (hslot : ∀ i ∈ s, m i = windowBase r x - (2 * (i : ℝ) + 1)) (d : ℝ) :
    ‖∑ i ∈ s, phase (2 * d * (3 : ℝ) ^ (x - m i) / m i)‖ ≤
      ‖∑ i ∈ s, phase (6 * d * 9 ^ i * shellParameter r N x)‖ +
        108 * Real.pi * |d| * (r + 2 * (K : ℝ) + 2) / N * (9 ^ K / 8) := by
  have hn : 0 < N := by rw [hN]; positivity
  rw [add_comm, ← sub_le_iff_le_add]
  refine (norm_sub_norm_le _ _).trans ?_
  rw [← sum_sub_distrib]
  refine (norm_sum_le _ _).trans ((sum_le_sum (fun i hi =>
    denominator_error (mem_range.mp (hs hi)) hN hx (hm i hi) (hslot i hi) d)).trans ?_)
  rw [← mul_sum]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  refine (sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => by positivity)).trans ?_
  linarith [geom_sum_mul (9 : ℝ) K]

end NormalityChecker.Phase82MovingWindow
