module

public import NormalityChecker.FourierTest
public import NormalityChecker.SimpleNormalityKernel
import NormalityChecker.ConstraintSynthesis
import NormalityChecker.NormalReciprocalCore
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Tactic

/-!
# Low-frequency radix criteria and quadratic binary carries

The Fourier criteria apply to the greedy fractional-part orbit. Finite dual averages use
right-endpoint symbolic representatives where specified. The quadratic results isolate the
external dyadic approximation statement as a theorem argument.
-/

@[expose] public section

noncomputable section

namespace NormalityChecker.ClassicalDigitBounds

open Filter Finset SimpleNormalityKernel
open scoped Topology ComplexConjugate
open Real (cos sin sqrt)

/-- The real part of the unit-circle character. -/
abbrev phaseCos (t : ℝ) := cos (2 * Real.pi * t)
/-- The imaginary part of the unit-circle character. -/
abbrev phaseSin (t : ℝ) := sin (2 * Real.pi * t)

private theorem phase_re (t : ℝ) : (phase t).re = phaseCos t := by
  rw [phase, Complex.exp_re]
  norm_num [Complex.mul_re, Complex.mul_im]

private theorem phase_im (t : ℝ) : (phase t).im = phaseSin t := by
  rw [phase, Complex.exp_im]
  norm_num [Complex.mul_re, Complex.mul_im]

private theorem cos_double (t : ℝ) : phaseCos (2 * t) = 2 * phaseCos t ^ 2 - 1 := by
  convert Real.cos_two_mul (2 * Real.pi * t) using 2; ring

private theorem cos_triple (t : ℝ) : phaseCos (3 * t) = 4 * phaseCos t ^ 3 - 3 * phaseCos t := by
  convert Real.cos_three_mul (2 * Real.pi * t) using 2; ring

private theorem cos_quad (t : ℝ) : phaseCos (4 * t) = 8 * phaseCos t ^ 4 - 8 * phaseCos t ^ 2 + 1 := by
  rw [show 4 * t = 2 * (2 * t) by ring, cos_double, cos_double]
  ring

private theorem cos_add_two (t : ℝ) : phaseCos (t + 2) = phaseCos t := by
  change cos (2 * Real.pi * (t + 2)) = _
  rw [show 2 * Real.pi * (t + 2) = 2 * Real.pi * t + 2 * Real.pi + 2 * Real.pi by ring,
    Real.cos_add_two_pi, Real.cos_add_two_pi]

private theorem cos_ge_neg_half {t : ℝ} (hl : -(1 / 3) ≤ t) (hu : t ≤ 1 / 3) :
    -(1 / 2) ≤ phaseCos t := by
  have h₀ : |t| ≤ 1 / 3 := abs_le.mpr ⟨hl, hu⟩
  have hab : |2 * Real.pi * t| ≤ 2 * Real.pi / 3 := by
    rw [abs_mul, abs_of_pos (by positivity : 0 < 2 * Real.pi)]
    nlinarith [Real.pi_pos]
  have h := Real.cos_le_cos_of_nonneg_of_le_pi (abs_nonneg (2 * Real.pi * t))
    (by linarith [Real.pi_pos] : 2 * Real.pi / 3 ≤ Real.pi) hab
  rw [Real.cos_abs, show 2 * Real.pi / 3 = -(Real.pi / 3) + Real.pi by ring, Real.cos_add_pi,
    Real.cos_neg, Real.cos_pi_div_three] at h
  exact h

/-- The single-frequency coboundary for the outer base-four digit criterion. -/
def quaternaryPotential (t : ℝ) : ℝ := phaseCos (t - 2 / 3) / sqrt 5

/-- The base-four outer-digit trigonometric polynomial including its coboundary. -/
def quaternaryOuter (t : ℝ) : ℝ :=
  let s := t - 2 / 3
  let φ := (1 + sqrt 5) / 2
  1 - φ * phaseCos s + φ * phaseCos (2 * s) - phaseCos (3 * s) +
    (quaternaryPotential (4 * t) - quaternaryPotential t)

theorem quaternaryOuter_factor (t : ℝ) :
    sqrt 5 * quaternaryOuter t =
      let z := phaseCos (t - 2 / 3)
      (2 * z + 1) * (z - 1) * (2 * z - (sqrt 5 - 1) / 2) ^ 2 := by
  have hs : (sqrt 5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hp : 0 < sqrt 5 := Real.sqrt_pos.2 (by norm_num)
  unfold quaternaryOuter quaternaryPotential
  dsimp only
  rw [show 4 * t - 2 / 3 = 4 * (t - 2 / 3) + 2 by ring, cos_add_two,
    cos_double, cos_triple, cos_quad]
  simp only [mul_add, mul_sub, mul_div_cancel₀ _ hp.ne']
  linear_combination (phaseCos (t - 2 / 3) ^ 2 / 2 - phaseCos (t - 2 / 3) / 4 - 1 / 4) * hs

/-- On the fundamental phase interval, the polynomial can be positive only below one third. -/
theorem quaternaryOuter_nonpos {t : ℝ} (ht : 1 / 3 ≤ t) (ht' : t ≤ 1) :
    quaternaryOuter t ≤ 0 := by
  have hp : 0 < sqrt 5 := Real.sqrt_pos.2 (by norm_num)
  have hz := cos_ge_neg_half (t := t - 2 / 3) (by linarith) (by linarith)
  have h := quaternaryOuter_factor t
  dsimp only at h
  apply nonpos_of_mul_nonpos_right ?_ hp
  rw [h]
  exact mul_nonpos_of_nonpos_of_nonneg
    (mul_nonpos_of_nonneg_of_nonpos (by linarith) (sub_nonpos.mpr (Real.cos_le_one _)))
    (sq_nonneg _)

/-- The sine coboundary for the outer ternary digit. -/
def ternaryPotential (t : ℝ) : ℝ := -phaseSin t / (2 * sqrt 2)

/-- The ternary outer-digit trigonometric polynomial including its coboundary. -/
def ternaryOuter (t : ℝ) : ℝ :=
  1 + sqrt 2 * phaseSin t - phaseCos (2 * t) + (ternaryPotential (3 * t) - ternaryPotential t)

theorem ternaryOuter_factor (t : ℝ) :
    ternaryOuter t = sqrt 2 * phaseSin t * (phaseSin t + 1 / sqrt 2) ^ 2 := by
  have hs : (sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hp : 0 < sqrt 2 := Real.sqrt_pos.2 (by norm_num)
  have h2 : phaseCos (2 * t) = 1 - 2 * phaseSin t ^ 2 := by
    change cos (2 * Real.pi * (2 * t)) = _
    rw [show 2 * Real.pi * (2 * t) = 2 * (2 * Real.pi * t) by ring,
      Real.cos_two_mul_eq_one_sub]
  have h3 : phaseSin (3 * t) = 3 * phaseSin t - 4 * phaseSin t ^ 3 := by
    convert Real.sin_three_mul (2 * Real.pi * t) using 2; ring
  have hi : (sqrt 2)⁻¹ = sqrt 2 / 2 := by
    have hh := (inv_mul_cancel₀ hp.ne' : (sqrt 2)⁻¹ * sqrt 2 = 1)
    apply mul_right_cancel₀ hp.ne'
    nlinarith
  rw [ternaryOuter, ternaryPotential, ternaryPotential, h2, h3]
  simp only [div_eq_mul_inv, mul_inv_rev, hi]
  linear_combination -(phaseSin t ^ 2 + sqrt 2 * phaseSin t / 4) * hs

theorem ternaryOuter_nonpos {t : ℝ} (ht : 1 / 2 ≤ t) (ht' : t ≤ 1) :
    ternaryOuter t ≤ 0 := by
  have hs : phaseSin t ≤ 0 := by
    change sin (2 * Real.pi * t) ≤ 0
    rw [show 2 * Real.pi * t = (2 * Real.pi * t - Real.pi) + Real.pi by ring, Real.sin_add_pi]
    have hh := Real.sin_nonneg_of_nonneg_of_le_pi
      (by nlinarith [Real.pi_pos] : 0 ≤ 2 * Real.pi * t - Real.pi)
      (by nlinarith [Real.pi_pos] : 2 * Real.pi * t - Real.pi ≤ Real.pi)
    linarith
  rw [ternaryOuter_factor]
  exact mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonneg_of_nonpos (Real.sqrt_nonneg _) hs)
    (sq_nonneg _)

/-- Fourier average on canonical fractional-part phases. -/
def digitFourier (b : ℕ) (x : ℝ) (h : ℤ) (N : ℕ) : ℂ :=
  mean (fun n => phase (h * shift b x n)) N

theorem digitFourier_eq_raw (b : ℕ) (x : ℝ) (h : ℤ) (N : ℕ) :
    digitFourier b x h N = mean (fun n => phase (h * ((b : ℝ) ^ n * x))) N := by
  simp only [digitFourier, shift, phase_fract]

theorem norm_digitFourier_le_one (b : ℕ) (x : ℝ) (h : ℤ) (N : ℕ) :
    ‖digitFourier b x h N‖ ≤ 1 := by
  rw [digitFourier, mean, norm_div, Complex.norm_natCast]
  apply (div_le_div_of_nonneg_right (norm_sum_le _ _) (by positivity)).trans
  simpa [norm_phase] using (div_self_le_one (N : ℝ))

theorem digitFourier_radix_shift (b : ℕ) (x : ℝ) (h : ℤ) (N : ℕ) :
    digitFourier b x (h * b) N - digitFourier b x h N =
      (phase (h * shift b x N) - phase (h * shift b x 0)) / (N : ℂ) := by
  have hstep (n : ℕ) : phase (((h * b : ℤ) : ℝ) * shift b x n) =
      phase (h * shift b x (n + 1)) := by
    rw [ConstraintSynthesis.shift_succ_eq_fract_mul, phase_fract]
    push_cast
    ring_nf
  rw [digitFourier, digitFourier, mean, mean, ← sub_div, ← sum_sub_distrib]
  simp_rw [hstep]
  rw [sum_range_sub (fun n => phase (h * shift b x n))]

/-- Membership in the greedy half-open digit interval in scaled coordinates. -/
theorem digit_interval (b : ℕ) (x : ℝ) (n d : ℕ) :
    wordAt b 1 x n = d ↔ (d : ℝ) ≤ b * shift b x n ∧ b * shift b x n < d + 1 := by
  simpa only [wordAt, pow_one] using
    (Nat.floor_eq_iff (mul_nonneg (Nat.cast_nonneg b) (Int.fract_nonneg _)) :
      ⌊(b : ℝ) * shift b x n⌋₊ = d ↔ _)

/-- A phase below the truncated repeating-one expansion has a zero in the next digits. -/
theorem zero_in_lookahead {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (n m : ℕ)
    (h : shift b x n < (1 - ((b : ℝ)⁻¹) ^ m) / ((b : ℝ) - 1)) :
    ∃ j < m, wordAt b 1 x (n + j) = 0 := by
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  induction m generalizing n with
  | zero => simp at h; exact (not_lt_of_ge (Int.fract_nonneg _) h).elim
  | succ m ih =>
    by_cases hz : wordAt b 1 x n = 0
    · exact ⟨0, Nat.zero_lt_succ _, by simpa using hz⟩
    have h₁ : 1 ≤ (b : ℝ) * shift b x n := by
      by_contra! hh
      exact hz ((digit_interval b x n 0).2 ⟨by simpa [shift] using mul_nonneg (Nat.cast_nonneg b) (Int.fract_nonneg ((b : ℝ) ^ n * x)),
          by simpa using hh⟩)
    have hf : (1 : ℝ) ≤ (⌊(b : ℝ) * shift b x n⌋ : ℤ) := by
      exact_mod_cast (Int.le_floor.2 (by simpa using h₁) :
        (1 : ℤ) ≤ ⌊(b : ℝ) * shift b x n⌋)
    have hnext : shift b x (n + 1) < (1 - ((b : ℝ)⁻¹) ^ m) / ((b : ℝ) - 1) := by
      rw [ConstraintSynthesis.shift_succ_eq_fract_mul, Int.fract]
      have he : (b : ℝ) * ((1 - ((b : ℝ)⁻¹) ^ (m + 1)) / ((b : ℝ) - 1)) - 1 =
          (1 - ((b : ℝ)⁻¹) ^ m) / ((b : ℝ) - 1) := by
        rw [pow_succ]
        field_simp
        ring
      linarith [mul_lt_mul_of_pos_left h (show 0 < (b : ℝ) by linarith)]
    obtain ⟨j, hj, hzero⟩ := ih (n + 1) hnext
    exact ⟨j + 1, by omega, by rwa [show n + (j + 1) = n + 1 + j by omega]⟩


/-- The real average through the first N terms. -/
def average (u : ℕ → ℝ) (N : ℕ) : ℝ := (∑ n ∈ range N, u n) / N

private theorem average_mono {u v : ℕ → ℝ} (h : ∀ n, u n ≤ v n) (N : ℕ) :
    average u N ≤ average v N :=
  div_le_div_of_nonneg_right (sum_le_sum fun i _ => h i) (Nat.cast_nonneg N)

private theorem average_add (u v : ℕ → ℝ) (N : ℕ) :
    average (fun n => u n + v n) N = average u N + average v N := by
  simp [average, sum_add_distrib, add_div]

private theorem average_sub (u v : ℕ → ℝ) (N : ℕ) :
    average (fun n => u n - v n) N = average u N - average v N := by
  simp [average, sum_sub_distrib, sub_div]

private theorem average_mul (c : ℝ) (u : ℕ → ℝ) (N : ℕ) :
    average (fun n => c * u n) N = c * average u N := by
  simp [average, ← mul_sum, mul_div_assoc]

private theorem average_const {N : ℕ} (hN : N ≠ 0) (c : ℝ) :
    average (fun _ => c) N = c := by
  simp [average, hN]

private theorem average_cos (b : ℕ) (x : ℝ) (h : ℤ) (a : ℝ) (N : ℕ) :
    average (fun n => phaseCos (h * shift b x n + a)) N = (phase a * digitFourier b x h N).re := by
  rw [digitFourier, mean, ← mul_div_assoc, mul_sum, Complex.div_natCast_re, Complex.re_sum]
  unfold average
  congr 1
  apply sum_congr rfl
  intro n _
  rw [← phase_add, phase_re, add_comm]

private theorem average_sin (b : ℕ) (x : ℝ) (h : ℤ) (N : ℕ) :
    average (fun n => phaseSin (h * shift b x n)) N = (digitFourier b x h N).im := by
  simp only [digitFourier, mean, Complex.div_natCast_im, Complex.im_sum, phase_im, average]

private theorem phase_cos_shift (h : ℤ) (a t : ℝ) :
    phaseCos (h * Int.fract t + a) = phaseCos (h * t + a) := by
  simp only [← phase_re, phase_add, phase_fract]

private theorem phase_sin_shift (h : ℤ) (t : ℝ) :
    phaseSin (h * Int.fract t) = phaseSin (h * t) := by
  rw [← phase_im, phase_fract, phase_im]

private theorem average_coboundary {b : ℕ} {x : ℝ} {Q : ℝ → ℝ} {B : ℝ}
    (hstep : ∀ t, Q (Int.fract (b * t)) = Q (b * t))
    (hB : ∀ t, |Q t| ≤ B) (N : ℕ) :
    -(2 * B / N) ≤
      average (fun n => Q (b * shift b x n) - Q (shift b x n)) N := by
  have he (n : ℕ) : Q (b * shift b x n) = Q (shift b x (n + 1)) := by
    rw [ConstraintSynthesis.shift_succ_eq_fract_mul, hstep]
  simp only [average, he]
  rw [sum_range_sub (fun n => Q (shift b x n)), ← neg_div]
  exact div_le_div_of_nonneg_right
    (by linarith [(abs_le.mp (hB (shift b x N))).1, (abs_le.mp (hB (shift b x 0))).2])
    (Nat.cast_nonneg N)

private def hit (b : ℕ) (x : ℝ) (d n : ℕ) : ℝ := if wordAt b 1 x n = d then 1 else 0

private theorem hit_bounds (b : ℕ) (x : ℝ) (d n : ℕ) :
    0 ≤ hit b x d n ∧ hit b x d n ≤ 1 := by
  unfold hit
  split <;> norm_num

private theorem average_hit (b : ℕ) (x : ℝ) (d N : ℕ) :
    average (hit b x d) N = digitFreq b x d N := by
  classical
  unfold average hit digitFreq wordFreq wordCount
  rw [← sum_filter]
  simp [wordAt]

private theorem digitFreq_le_one (b : ℕ) (x : ℝ) (d N : ℕ) :
    digitFreq b x d N ≤ 1 := by
  rw [← average_hit]
  exact (average_mono (fun n => (hit_bounds b x d n).2) N).trans (by
    simpa [average] using div_self_le_one (N : ℝ))

private theorem shifted_hit_sum (b : ℕ) (x : ℝ) (d N j : ℕ) :
    (∑ n ∈ range N, hit b x d (n + j)) ≤ (∑ n ∈ range N, hit b x d n) + j := by
  let v := hit b x d
  have h₀ : 0 ≤ ∑ n ∈ range j, v n := sum_nonneg fun n _ => (hit_bounds b x d n).1
  have h₁ : (∑ n ∈ range j, v (N + n)) ≤ j := by
    simpa using (sum_le_sum (s := range j) fun n _ => (hit_bounds b x d (N + n)).2)
  have he : (∑ n ∈ range j, v n) + (∑ n ∈ range N, v (j + n)) =
      (∑ n ∈ range N, v n) + (∑ n ∈ range j, v (N + n)) := by
    rw [← sum_range_add, ← sum_range_add, Nat.add_comm j N]
  simpa only [v, Nat.add_comm _ j] using
    (show (∑ n ∈ range N, v (j + n)) ≤ (∑ n ∈ range N, v n) + (j : ℝ) by linarith)

private theorem lower_liminf_of_eventually {b : ℕ} {x : ℝ} {d : ℕ} {η : ℝ}
    (hη : 0 < η) (h : ∀ᶠ N in atTop, η ≤ digitFreq b x d N) :
    0 < liminf (digitFreq b x d) atTop :=
  hη.trans_le (le_liminf_of_le (isCoboundedUnder_ge_of_le (x := 1) atTop (digitFreq_le_one b x d)) h)

/-- Finite orbit-to-digit transfer. A continuous polynomial supported on the widened
zero interval is controlled by a fixed lookahead and a uniform boundary allowance. -/
theorem outer_average_le_prefix {b : ℕ} (hb : 2 ≤ b) (x : ℝ) {G : ℝ → ℝ}
    (hG : Continuous G) (hsgn : ∀ t ∈ Set.Icc (1 / ((b : ℝ) - 1)) 1, G t ≤ 0)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ (m : ℕ) (M : ℝ), 0 < m ∧ 0 < M ∧ ∀ N : ℕ, N ≠ 0 →
      average (fun n => G (shift b x n)) N ≤
        ε + M * (m * (digitFreq b x 0 N + m / N)) := by
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  let a : ℝ := 1 / ((b : ℝ) - 1)
  have ha0 : 0 ≤ a := by positivity
  have ha1 : a ≤ 1 := by
    rw [show a = 1 / ((b : ℝ) - 1) from rfl, div_le_iff₀ (by linarith)]
    have : (2 : ℝ) ≤ b := by exact_mod_cast hb
    linarith
  have hga : G a ≤ 0 := hsgn a ⟨le_rfl, ha1⟩
  obtain ⟨δ, hδ, hnear⟩ := Metric.continuousAt_iff.mp hG.continuousAt ε hε
  let cut (m : ℕ) : ℝ := (1 - ((b : ℝ)⁻¹) ^ m) / ((b : ℝ) - 1)
  have hcut : Tendsto cut atTop (𝓝 a) := by
    simpa [cut, a] using
      ((tendsto_const_nhds (x := (1 : ℝ))).sub
        (tendsto_pow_atTop_nhds_zero_of_lt_one (by positivity : 0 ≤ ((b : ℝ)⁻¹))
          (inv_lt_one_of_one_lt₀ hb'))).div_const ((b : ℝ) - 1)
  obtain ⟨m, hm, hmcut⟩ :=
    ((eventually_gt_atTop (0 : ℕ)).and ((Metric.tendsto_nhds.mp hcut) δ hδ)).exists
  obtain ⟨u, _, hu⟩ := (isCompact_Icc (a := (0 : ℝ)) (b := 1)).exists_isMaxOn
    ⟨0, le_rfl, zero_le_one⟩ hG.continuousOn
  let M : ℝ := max 1 (G u)
  have hM : 0 < M := zero_lt_one.trans_le (le_max_left _ _)
  have hpoint (n : ℕ) :
      G (shift b x n) ≤ ε + M * ∑ j ∈ range m, hit b x 0 (n + j) := by
    let t := shift b x n
    have ht : t ∈ Set.Icc (0 : ℝ) 1 := ⟨Int.fract_nonneg _, (Int.fract_lt_one _).le⟩
    have hnneg : 0 ≤ ∑ j ∈ range m, hit b x 0 (n + j) :=
      sum_nonneg fun j _ => (hit_bounds b x 0 (n + j)).1
    by_cases hc : t < cut m
    · obtain ⟨j, hj, hjz⟩ := zero_in_lookahead hb x n m hc
      have hsum : 1 ≤ ∑ i ∈ range m, hit b x 0 (n + i) := by
        have he := single_le_sum (f := fun i => hit b x 0 (n + i))
          (fun i _ => (hit_bounds b x 0 (n + i)).1) (mem_range.mpr hj)
        simpa [hit, hjz] using he
      have hg : G t ≤ M := (hu ht).trans (le_max_right _ _)
      nlinarith
    · by_cases hta : a ≤ t
      · have hg := hsgn t ⟨hta, ht.2⟩
        nlinarith
      · have hd : dist t a < δ := by
          rw [Real.dist_eq, abs_of_nonpos (by linarith)] at *
          linarith
        have hh := hnear hd
        rw [Real.dist_eq] at hh
        have := (abs_lt.mp hh).2
        nlinarith
  have hsumbound (N : ℕ) :
      (∑ n ∈ range N, ∑ j ∈ range m, hit b x 0 (n + j)) ≤
        (m : ℝ) * ((∑ n ∈ range N, hit b x 0 n) + m) := by
    rw [sum_comm]
    have ht := sum_le_sum (s := range m) fun j hj =>
      (shifted_hit_sum b x 0 N j).trans
        (add_le_add_right (Nat.cast_le.mpr (mem_range.mp hj).le) _)
    simpa [nsmul_eq_mul, mul_add] using ht
  refine ⟨m, M, hm, hM, fun N hN0 => ?_⟩
  have havg' := average_mono hpoint N
  rw [average_add, average_const hN0, average_mul] at havg'
  have herr : average (fun n => ∑ j ∈ range m, hit b x 0 (n + j)) N ≤
      m * (digitFreq b x 0 N + m / N) := by
    rw [← average_hit, average, average, ← add_div, ← mul_div_assoc]
    exact div_le_div_of_nonneg_right (hsumbound N) (Nat.cast_nonneg N)
  exact havg'.trans (add_le_add_right (mul_le_mul_of_nonneg_left herr hM.le) ε)

private theorem zero_liminf_of_outer {b : ℕ} (hb : 2 ≤ b) (x : ℝ) {G : ℝ → ℝ}
    (hG : Continuous G) (hsgn : ∀ t ∈ Set.Icc (1 / ((b : ℝ) - 1)) 1, G t ≤ 0)
    {η : ℝ} (hη : 0 < η)
    (havg : ∀ᶠ N in atTop, η ≤ average (fun n => G (shift b x n)) N) :
    0 < liminf (digitFreq b x 0) atTop := by
  obtain ⟨m, M, hm, hM, hbound⟩ := outer_average_le_prefix hb x hG hsgn (half_pos hη)
  have hm' : (0 : ℝ) < m := Nat.cast_pos.mpr hm
  have htend : Tendsto (fun N : ℕ => M * m * m / (N : ℝ)) atTop (𝓝 0) :=
    tendsto_const_div_atTop_nhds_zero_nat _
  apply lower_liminf_of_eventually (η := η / (4 * M * m)) (by positivity)
  filter_upwards [havg, htend.eventually_lt_const (show 0 < η / 4 by positivity),
    eventually_gt_atTop (0 : ℕ)] with N hN hav hN0
  have hmul := hbound N hN0.ne'
  rw [div_le_iff₀ (by positivity)]
  have he : M * (m * (digitFreq b x 0 N + m / N)) =
      M * m * digitFreq b x 0 N + M * m * m / N := by ring
  rw [he] at hmul
  nlinarith

/-- Largest of the first two or three Fourier magnitudes. -/
def lowFourier (b : ℕ) (x : ℝ) (N : ℕ) : ℝ :=
  max ‖digitFourier b x 1 N‖ (max ‖digitFourier b x 2 N‖
    (if b = 4 then ‖digitFourier b x 3 N‖ else 0))

private theorem lowFourier_le_one (b : ℕ) (x : ℝ) (N : ℕ) : lowFourier b x N ≤ 1 := by
  unfold lowFourier
  exact max_le (norm_digitFourier_le_one ..) (max_le (norm_digitFourier_le_one ..)
    (by split; exact norm_digitFourier_le_one ..; norm_num))

private theorem first_le_low (b : ℕ) (x : ℝ) (N : ℕ) :
    ‖digitFourier b x 1 N‖ ≤ lowFourier b x N := le_max_left _ _

private theorem second_le_low (b : ℕ) (x : ℝ) (N : ℕ) :
    ‖digitFourier b x 2 N‖ ≤ lowFourier b x N := (le_max_left _ _).trans (le_max_right _ _)

private theorem third_le_low (x : ℝ) (N : ℕ) :
    ‖digitFourier 4 x 3 N‖ ≤ lowFourier 4 x N := by
  simp [lowFourier]

private theorem rotated_re_bound (z : ℂ) (a : ℝ) :
    -‖z‖ ≤ (phase a * z).re ∧ (phase a * z).re ≤ ‖z‖ := by
  have h := Complex.abs_re_le_norm (phase a * z)
  rw [norm_mul, norm_phase, one_mul] at h
  exact abs_le.mp h

private theorem positive_margin {K r τ : ℝ} (hK : 0 < K) (hτ : K * τ = 1) (hr : r < τ) :
    0 < 1 - K * r := by nlinarith

/-- A uniform prefix bound for the base-four outer polynomial. -/
theorem quaternaryOuter_average (x : ℝ) {N : ℕ} (hN : N ≠ 0) :
    1 - (sqrt 5 + 2) * lowFourier 4 x N - 2 / (sqrt 5 * N) ≤
      average (fun n => quaternaryOuter (shift 4 x n)) N := by
  let φ := (1 + sqrt 5) / 2
  have hp : 0 < sqrt 5 := by positivity
  have hφ : 0 ≤ φ := by positivity
  have hc := average_coboundary (b := 4) (x := x) (Q := quaternaryPotential)
    (B := (sqrt 5)⁻¹) (by
      intro t
      have h := phase_cos_shift 1 (-(2 / 3)) ((4 : ℝ) * t)
      simpa [quaternaryPotential, sub_eq_add_neg] using congrArg (· / sqrt 5) h)
    (by
      intro t
      rw [quaternaryPotential, abs_div, abs_of_pos hp, ← one_div]
      exact div_le_div_of_nonneg_right (Real.abs_cos_le_one _) hp.le) N
  have h₁ := (rotated_re_bound (digitFourier 4 x 1 N) (-(2 / 3))).2
  have h₂ := (rotated_re_bound (digitFourier 4 x 2 N) (-(4 / 3))).1
  have h₃ := (rotated_re_bound (digitFourier 4 x 3 N) (-2)).2
  have e₁ : ∀ t : ℝ, t - 2 / 3 = (1 : ℤ) * t + -(2 / 3) := by
    intro t
    push_cast
    ring
  have e₂ : ∀ t : ℝ, 2 * (t - 2 / 3) = (2 : ℤ) * t + -(4 / 3) := by
    intro t
    push_cast
    ring
  have e₃ : ∀ t : ℝ, 3 * (t - 2 / 3) = (3 : ℤ) * t + -2 := by
    intro t
    push_cast
    ring
  simp only [quaternaryOuter, average_add, average_sub, average_const hN, average_mul]
  have hc₂ : average (fun n => phaseCos (2 * (shift 4 x n - 2 / 3))) N =
      (phase (-(4 / 3)) * digitFourier 4 x 2 N).re := by simp only [e₂, average_cos]
  have hc₃ : average (fun n => phaseCos (3 * (shift 4 x n - 2 / 3))) N =
      (phase (-2) * digitFourier 4 x 3 N).re := by simp only [e₃, average_cos]
  rw [hc₂, hc₃]
  simp only [e₁, average_cos]
  rw [← average_sub]
  have he : 2 * (sqrt 5)⁻¹ / (N : ℝ) = 2 / (sqrt 5 * N) := by ring
  rw [he] at hc
  have h₁' := mul_le_mul_of_nonneg_left (h₁.trans (first_le_low 4 x N)) hφ
  have h₂' := mul_le_mul_of_nonneg_left ((neg_le_neg (second_le_low 4 x N)).trans h₂) hφ
  have h₃' := h₃.trans (third_le_low x N)
  change φ * (phase (-(2 / 3)) * digitFourier 4 x 1 N).re ≤ φ * lowFourier 4 x N at h₁'
  dsimp [φ] at h₁' h₂'
  nlinarith

/-- A uniform prefix bound for the ternary outer polynomial. -/
theorem ternaryOuter_average (x : ℝ) {N : ℕ} (hN : N ≠ 0) :
    1 - (1 + sqrt 2) * lowFourier 3 x N - 1 / (sqrt 2 * N) ≤
      average (fun n => ternaryOuter (shift 3 x n)) N := by
  have hp : 0 < sqrt 2 := by positivity
  have hc := average_coboundary (b := 3) (x := x) (Q := ternaryPotential)
    (B := (2 * sqrt 2)⁻¹) (by
      intro t
      have h := phase_sin_shift 1 ((3 : ℝ) * t)
      simpa [ternaryPotential] using congrArg (fun z : ℝ => -z / (2 * sqrt 2)) h)
    (by
      intro t
      rw [ternaryPotential, abs_div, abs_neg, abs_of_pos (show 0 < 2 * sqrt 2 by positivity), ← one_div]
      exact div_le_div_of_nonneg_right (Real.abs_sin_le_one _) (by positivity)) N
  have he : 2 * (2 * sqrt 2)⁻¹ / (N : ℝ) = 1 / (sqrt 2 * N) := by ring
  rw [he] at hc
  simp only [ternaryOuter, average_add, average_sub, average_mul, average_const hN]
  rw [← average_sub]
  have hs : average (fun n => phaseSin (shift 3 x n)) N = (digitFourier 3 x 1 N).im := by
    simpa using average_sin 3 x 1 N
  have hcos : average (fun n => phaseCos (2 * shift 3 x n)) N = (digitFourier 3 x 2 N).re := by
    simpa [phase] using average_cos 3 x 2 0 N
  rw [hs, hcos]
  have h₁' := mul_le_mul_of_nonneg_left
    ((neg_le_neg (first_le_low 3 x N)).trans (abs_le.mp
      (Complex.abs_im_le_norm (digitFourier 3 x 1 N))).1) hp.le
  have h₂' := ((abs_le.mp (Complex.abs_re_le_norm (digitFourier 3 x 2 N))).2).trans
    (second_le_low 3 x N)
  nlinarith

private theorem outer_of_margin {b : ℕ} (hb : 2 ≤ b) (x : ℝ) {G : ℝ → ℝ} (hG : Continuous G)
    (hsgn : ∀ t ∈ Set.Icc (1 / ((b : ℝ) - 1)) 1, G t ≤ 0)
    {K τ B : ℝ} (hK : 0 < K) (hτ : K * τ = 1)
    (havg : ∀ {N : ℕ}, N ≠ 0 →
      1 - K * lowFourier b x N - B / N ≤ average (fun n => G (shift b x n)) N)
    (h : limsup (lowFourier b x) atTop < τ) :
    0 < liminf (digitFreq b x 0) atTop := by
  obtain ⟨r, hr, hrτ⟩ := exists_between h
  have hpos := positive_margin hK hτ hrτ
  have hlow := eventually_lt_of_limsup_lt hr
    (isBoundedUnder_of_eventually_le (.of_forall (lowFourier_le_one b x)))
  have hB := (tendsto_const_div_atTop_nhds_zero_nat B).eventually_lt_const (half_pos hpos)
  apply zero_liminf_of_outer hb x hG hsgn (half_pos hpos)
  filter_upwards [hlow, hB, eventually_gt_atTop (0 : ℕ)] with N hN he hN0
  have := havg hN0.ne'
  nlinarith

theorem quaternary_zero_of_limsup (x : ℝ)
    (h : limsup (lowFourier 4 x) atTop < sqrt 5 - 2) :
    0 < liminf (digitFreq 4 x 0) atTop := by
  apply outer_of_margin (by decide : 2 ≤ 4) x (G := quaternaryOuter)
    (K := sqrt 5 + 2) (τ := sqrt 5 - 2) (B := 2 / sqrt 5) (by
      unfold quaternaryOuter quaternaryPotential phaseCos
      fun_prop)
  · intro t ht
    apply quaternaryOuter_nonpos _ ht.2
    norm_num at ht
    exact ht.1
  · positivity
  · nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)]
  · intro N hN
    convert quaternaryOuter_average x hN using 2
    ring
  · exact h

theorem ternary_zero_of_limsup (x : ℝ)
    (h : limsup (lowFourier 3 x) atTop < sqrt 2 - 1) :
    0 < liminf (digitFreq 3 x 0) atTop := by
  apply outer_of_margin (by decide : 2 ≤ 3) x (G := ternaryOuter)
    (K := 1 + sqrt 2) (τ := sqrt 2 - 1) (B := 1 / sqrt 2) (by
      unfold ternaryOuter ternaryPotential phaseCos phaseSin
      fun_prop)
  · intro t ht
    apply ternaryOuter_nonpos _ ht.2
    norm_num at ht
    exact ht.1
  · positivity
  · nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
  · intro N hN
    convert ternaryOuter_average x hN using 2
    ring
  · exact h


/-- The one-based greedy bits, with an unused zero coefficient at index zero. -/
def binaryCoefficient (y : ℝ) : ℕ → ℤ
  | 0 => 0
  | n + 1 => wordAt 2 1 y n

theorem binaryCoefficient_bounds (y : ℝ) (n : ℕ) :
    0 ≤ binaryCoefficient y n ∧ binaryCoefficient y n ≤ 1 := by
  cases n with
  | zero => simp [binaryCoefficient]
  | succ n =>
    have h := wordAt_lt (b := 2) (by decide) 1 y n
    simp only [pow_one] at h
    simp only [binaryCoefficient]
    omega

private theorem binary_step (y : ℝ) (n : ℕ) :
    shift 2 y (n + 1) = 2 * shift 2 y n - (binaryCoefficient y (n + 1) : ℝ) := by
  rw [ConstraintSynthesis.shift_succ_eq_fract_mul, Int.fract]
  congr 1
  have hfloor := Int.natCast_floor_eq_floor (show 0 ≤ 2 * shift 2 y n from
    mul_nonneg (by norm_num) (Int.fract_nonneg _))
  simp only [binaryCoefficient, wordAt, pow_one, Nat.cast_ofNat]
  exact congrArg (fun k : ℤ => (k : ℝ)) hfloor.symm

theorem binaryCoefficient_hasSum {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) :
    HasSum (fun n : ℕ => (binaryCoefficient y n : ℝ) / 2 ^ n) y := by
  let f (n : ℕ) := (binaryCoefficient y n : ℝ) / 2 ^ n
  have hs : Summable f := by
    refine Summable.of_nonneg_of_le ?_ ?_
      (summable_geometric_of_lt_one (by positivity : 0 ≤ (1 / 2 : ℝ)) (by norm_num))
    · intro n
      exact div_nonneg (by exact_mod_cast (binaryCoefficient_bounds y n).1) (by positivity)
    · intro n
      rw [div_pow, one_pow]
      exact div_le_div_of_nonneg_right (by exact_mod_cast (binaryCoefficient_bounds y n).2)
        (by positivity)
  have he (N : ℕ) : ∑ n ∈ range (N + 1), f n =
      y - shift 2 y N / 2 ^ N := by
    induction N with
    | zero =>
      have hfloor : ⌊y⌋ = 0 := Int.floor_eq_zero_iff.mpr ⟨hy₀, hy₁⟩
      simp [f, binaryCoefficient, shift, Int.fract, hfloor]
    | succ N ih =>
      rw [sum_range_succ, ih, binary_step, pow_succ]
      dsimp [f]
      rw [pow_succ]
      ring
  have hrem : Tendsto (fun N : ℕ => shift 2 y N / 2 ^ N) atTop (𝓝 0) := by
    apply squeeze_zero (fun n => div_nonneg (Int.fract_nonneg _) (by positivity))
      (fun n => div_le_div_of_nonneg_right (Int.fract_lt_one _).le (by positivity))
    simpa [div_pow] using
      tendsto_pow_atTop_nhds_zero_of_lt_one (by positivity : 0 ≤ (1 / 2 : ℝ)) (by norm_num)
  have hpref := hs.hasSum.tendsto_sum_nat.comp (tendsto_add_atTop_nat 1)
  have hpref' : Tendsto (fun N => ∑ n ∈ range (N + 1), f n) atTop (𝓝 y) := by
    simpa only [he, sub_zero] using tendsto_const_nhds.sub hrem
  have ht := tendsto_nhds_unique hpref hpref'
  simpa only [ht] using hs.hasSum

/-- The ordered convolution coefficient at a given position, including the diagonal. -/
def squareCoefficient (a : ℕ → ℤ) (k : ℕ) : ℤ :=
  ∑ p ∈ antidiagonal k, a p.1 * a p.2

private theorem squareCoefficient_nonneg {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n) (k : ℕ) :
    0 ≤ squareCoefficient a k := sum_nonneg fun p _ => mul_nonneg (ha p.1) (ha p.2)

private theorem convolution_hasSum {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n)
    {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / 2 ^ n) y) :
    HasSum (fun n : ℕ => (squareCoefficient a n : ℝ) / 2 ^ n) (y * y) := by
  let f (n : ℕ) := (a n : ℝ) / 2 ^ n
  have hf : Summable f := hy.summable
  have hf' : Summable (fun n => ‖f n‖) := by
    have h (n : ℕ) : ‖f n‖ = f n := Real.norm_of_nonneg
      (div_nonneg (by exact_mod_cast ha n) (by positivity))
    simpa only [h] using hf
  have hm := summable_sum_mul_antidiagonal_of_summable_norm' hf' hf hf' hf
  have ht := tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hf' hf'
  rw [hy.tsum_eq] at ht
  have he (n : ℕ) : (∑ p ∈ antidiagonal n, f p.1 * f p.2) =
      (squareCoefficient a n : ℝ) / 2 ^ n := by
    rw [squareCoefficient, Int.cast_sum, sum_div]
    apply sum_congr rfl
    intro p hp
    have hp' := mem_antidiagonal.mp hp
    dsimp [f]
    rw [Int.cast_mul, div_mul_div_comm, ← pow_add, hp']
  have hh := hm.hasSum
  rw [← ht] at hh
  simpa only [he] using hh

/-- Integer carry obtained by truncating the signed quadratic convolution. -/
def quadraticCarry (a : ℕ → ℤ) (L c : ℤ) : ℕ → ℤ
  | 0 => -c
  | k + 1 => 2 * quadraticCarry a L c k - squareCoefficient a (k + 1) + L * a (k + 1)

theorem quadraticCarry_parity (a : ℕ → ℤ) (L c : ℤ) (k : ℕ) :
    quadraticCarry a L c (k + 1) ≡ squareCoefficient a (k + 1) + L * a (k + 1) [ZMOD 2] := by
  unfold Int.ModEq
  simp only [quadraticCarry]
  omega

/-- The shifted infinite-series carry, with summands indexed from the first omitted position. -/
def quadraticTail (a : ℕ → ℤ) (L : ℤ) (k : ℕ) : ℝ :=
  ∑' j : ℕ, ((squareCoefficient a (k + j + 1) - L * a (k + j + 1) : ℤ) : ℝ) / 2 ^ (j + 1)

theorem quadraticTail_hasSum {a : ℕ → ℤ} (ha₀ : a 0 = 0) (ha : ∀ n, 0 ≤ a n)
    {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / 2 ^ n) y)
    {L c : ℤ} (hquad : y ^ 2 - (L : ℝ) * y + c = 0) (k : ℕ) :
    HasSum (fun j : ℕ =>
      ((squareCoefficient a (k + j + 1) - L * a (k + j + 1) : ℤ) : ℝ) / 2 ^ (j + 1))
      (quadraticCarry a L c k : ℝ) := by
  let f (n : ℕ) := ((squareCoefficient a n - L * a n : ℤ) : ℝ) / 2 ^ n
  have hf : HasSum f (-(c : ℝ)) := by
    convert (convolution_hasSum ha hy).sub (hy.mul_left (L : ℝ)) using 1
    · funext n
      simp only [f, Int.cast_sub, Int.cast_mul]
      ring
    · linarith
  have hzero : f 0 = 0 := by simp [f, squareCoefficient, ha₀]
  have hprefix (k : ℕ) : (quadraticCarry a L c k : ℝ) =
      2 ^ k * (-(c : ℝ) - ∑ n ∈ range (k + 1), f n) := by
    induction k with
    | zero => simp [quadraticCarry, hzero]
    | succ k ih =>
      rw [sum_range_succ, quadraticCarry, Int.cast_add, Int.cast_sub, Int.cast_mul, Int.cast_mul,
        ih, pow_succ]
      rw [mul_sub]
      have he : (2 : ℝ) ^ k * 2 * f (k + 1) =
          (squareCoefficient a (k + 1) : ℝ) - (L : ℝ) * (a (k + 1) : ℝ) := by
        dsimp only [f]
        rw [pow_succ, mul_div_cancel₀ _ (by positivity), Int.cast_sub, Int.cast_mul]
      simp only [mul_sub, mul_add, he]
      ring
  rw [hprefix]
  have ht := ((hasSum_nat_add_iff' (k + 1)).mpr hf).mul_left ((2 : ℝ) ^ k)
  convert ht using 1
  funext j
  dsimp [f]
  rw [show j + (k + 1) = k + j + 1 by omega,
    show k + j + 1 = k + (j + 1) by omega, pow_add]
  field_simp
  ring

theorem quadraticTail_eq_carry {a : ℕ → ℤ} (ha₀ : a 0 = 0) (ha : ∀ n, 0 ≤ a n)
    {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / 2 ^ n) y)
    {L c : ℤ} (hquad : y ^ 2 - (L : ℝ) * y + c = 0) (k : ℕ) :
    quadraticTail a L k = (quadraticCarry a L c k : ℝ) :=
  (quadraticTail_hasSum ha₀ ha hy hquad k).tsum_eq

/-- Exact signed summation. The last carry accounts for the entire end correction. -/
theorem sum_quadraticCarry (a : ℕ → ℤ) (L c : ℤ) (N : ℕ) :
    ∑ k ∈ range N, quadraticCarry a L c (k + 1) =
      (∑ k ∈ range N, squareCoefficient a (k + 1)) -
        L * (∑ k ∈ range N, a (k + 1)) + 2 * (quadraticCarry a L c N + c) := by
  induction N with
  | zero => simp [quadraticCarry]
  | succ N ih =>
    simp only [sum_range_succ, ih]
    have hs : quadraticCarry a L c (N + 1) =
        2 * quadraticCarry a L c N - squareCoefficient a (N + 1) + L * a (N + 1) := rfl
    rw [hs]
    ring

theorem quadraticCarry_ge_two_of_even {a : ℕ → ℤ} {L c : ℤ} {k : ℕ}
    (hpos : 0 < quadraticCarry a L c (k + 1))
    (hr : Even (squareCoefficient a (k + 1))) (hL : Even (L * a (k + 1))) :
    2 ≤ quadraticCarry a L c (k + 1) := by
  obtain ⟨r, hr⟩ := hr
  obtain ⟨l, hl⟩ := hL
  simp only [quadraticCarry] at hpos ⊢
  rw [hr, hl] at hpos ⊢
  omega


/-- A complete residue grid with the zero residue represented by its right endpoint. -/
theorem right_endpoint_grid_fourier_zero {q : ℕ} (hq : 0 < q) {h : ℕ}
    (hh : 0 < h) (hhq : h < q) :
    (∑ a ∈ range q, phase ((h : ℝ) * ((a + 1 : ℕ) : ℝ) / q)) / (q : ℂ) = 0 := by
  have : NeZero q := ⟨hq.ne'⟩
  have hhdiv : ¬ q ∣ h := Nat.not_dvd_of_pos_of_lt hh hhq
  have hz := NormalReciprocalCore.sum_residues_cexp_eq_zero (D := q) h 1 (Nat.coprime_one_left _) hhdiv
  rw [← Fin.sum_univ_eq_sum_range (fun a => phase ((h : ℝ) * ((a + 1 : ℕ) : ℝ) / q))]
  have he (a : ZMod q) :
      phase ((h : ℝ) * ((a.val + 1 : ℕ) : ℝ) / q) =
        phase ((h : ℝ) / q) *
          Complex.exp (2 * Real.pi * Complex.I * ((a.val * h * 1 : ℕ) : ℂ) / (q : ℂ)) := by
    have hv : (h : ℝ) * ((a.val + 1 : ℕ) : ℝ) / q =
        (h : ℝ) / q + (h : ℝ) * a.val / q := by push_cast; ring
    rw [hv, phase_add, phase, phase]
    push_cast
    ring_nf
  have hf : (∑ a : Fin q, phase ((h : ℝ) * ((a.val + 1 : ℕ) : ℝ) / q)) =
      ∑ a : ZMod q, phase ((h : ℝ) * ((a.val + 1 : ℕ) : ℝ) / q) := by
    refine Fintype.sum_equiv (ZMod.finEquiv q).toEquiv _ _ (fun c => ?_)
    cases q with
    | zero => omega
    | succ n => rfl
  rw [hf]
  simp_rw [he, ← mul_sum, hz, mul_zero, zero_div]

/-- Each representative of the uniform fixed grid lies in the closed zero-avoiding region.
The right endpoint is the symbolic constant top-digit word. -/
theorem avoiding_fixed_grid {b : ℕ} (hb : 3 ≤ b) :
    (∀ a ∈ range (b - 1), (1 : ℝ) / ((b : ℝ) - 1) ≤
      ((a + 1 : ℕ) : ℝ) / ((b : ℝ) - 1) ∧
      ((a + 1 : ℕ) : ℝ) / ((b : ℝ) - 1) ≤ 1 ∧
      (b : ℝ) * (((a + 1 : ℕ) : ℝ) / ((b : ℝ) - 1)) =
        ((a + 1 : ℕ) : ℝ) / ((b : ℝ) - 1) + ((a + 1 : ℕ) : ℝ)) ∧
    ∀ h : ℕ, 0 < h → h ≤ b - 2 →
      (∑ a ∈ range (b - 1), phase ((h : ℝ) * ((a + 1 : ℕ) : ℝ) / ((b : ℝ) - 1))) /
        ((b - 1 : ℕ) : ℂ) = 0 := by
  have hq : 0 < b - 1 := by omega
  have hcast : ((b - 1 : ℕ) : ℝ) = b - 1 := by
    rw [Nat.cast_sub (by omega), Nat.cast_one]
  have hp : 0 < (b : ℝ) - 1 := hcast ▸ Nat.cast_pos.mpr hq
  constructor
  · intro a ha
    have ha' := mem_range.mp ha
    refine ⟨div_le_div_of_nonneg_right (by exact_mod_cast (show 1 ≤ a + 1 by omega)) hp.le,
      (div_le_one hp).2 ?_, ?_⟩
    · rw [← hcast]
      exact_mod_cast (show a + 1 ≤ b - 1 by omega)
    · field_simp
      ring
  · intro h hh hh'
    rw [← hcast]
    apply right_endpoint_grid_fourier_zero hq hh
    omega

private theorem static_boundary_grid_obstruction {b : ℕ} (hb : 2 ≤ b) (c : ℝ) (u : ℕ → ℂ)
    (h : ∀ a ∈ range b, c + ∑ k ∈ range (b - 1),
      (u k * phase (((k + 1 : ℕ) : ℝ) * (((a + 1 : ℕ) : ℝ) / b))).re ≤ 0) :
    c ≤ 0 := by
  have hb₀ : 0 < b := by omega
  have hb' : (0 : ℝ) < b := by positivity
  have hz (k : ℕ) (hk : k ∈ range (b - 1)) :
      ∑ a ∈ range b, phase (((k + 1 : ℕ) : ℝ) * (((a + 1 : ℕ) : ℝ) / b)) = 0 := by
    have hh := right_endpoint_grid_fourier_zero hb₀ (h := k + 1) (by omega)
      (show k + 1 < b from (Nat.succ_le_iff.mpr (mem_range.mp hk)).trans_lt (by omega))
    simp only [div_eq_zero_iff, Nat.cast_eq_zero, hb₀.ne', or_false] at hh
    simpa only [mul_div_assoc] using hh
  have hsum := sum_nonpos (s := range b) fun a ha => h a ha
  rw [sum_add_distrib, sum_comm] at hsum
  have he : ∑ k ∈ range (b - 1),
      ∑ a ∈ range b, (u k * phase (((k + 1 : ℕ) : ℝ) * (((a + 1 : ℕ) : ℝ) / b))).re = 0 := by
    apply sum_eq_zero
    intro k hk
    rw [← Complex.re_sum, ← mul_sum, hz k hk, mul_zero, Complex.zero_re]
  rw [he, add_zero, sum_const, card_range, nsmul_eq_mul] at hsum
  exact nonpos_of_mul_nonpos_right (by simpa [mul_comm] using hsum) hb'


/-- A trigonometric minorant of degree at most b−1 outside the open digit interval
has nonpositive constant term. -/
theorem static_digit_obstruction {b : ℕ} (hb : 2 ≤ b) (d : Fin b) (c : ℝ) (u : ℕ → ℂ)
    (h : ∀ t ∈ Set.Icc (0 : ℝ) 1, t ≤ (d.val : ℝ) / b ∨ (d.val + 1 : ℝ) / b ≤ t →
      c + ∑ k ∈ range (b - 1), (u k * phase (((k + 1 : ℕ) : ℝ) * t)).re ≤ 0) :
    c ≤ 0 := by
  have hb' : (0 : ℝ) < b := by positivity
  apply static_boundary_grid_obstruction hb c u
  intro a ha
  apply h
  · exact ⟨by positivity, (div_le_one hb').2 (by exact_mod_cast (show a + 1 ≤ b from mem_range.mp ha))⟩
  · by_cases he : a + 1 ≤ d.val
    · exact Or.inl (div_le_div_of_nonneg_right (by exact_mod_cast he) hb'.le)
    · exact Or.inr (div_le_div_of_nonneg_right (by exact_mod_cast (show d.val + 1 ≤ a + 1 by omega)) hb'.le)

/-- The static minorant obstruction for the zero cylinder. -/
theorem static_digit_zero_obstruction {b : ℕ} (hb : 2 ≤ b) (c : ℝ) (u : ℕ → ℂ)
    (h : ∀ t ∈ Set.Icc (1 / (b : ℝ)) 1,
      c + ∑ k ∈ range (b - 1), (u k * phase (((k + 1 : ℕ) : ℝ) * t)).re ≤ 0) :
    c ≤ 0 := by
  have hb' : (0 : ℝ) < b := by positivity
  apply static_boundary_grid_obstruction hb c u
  intro a ha
  apply h
  exact ⟨div_le_div_of_nonneg_right (by exact_mod_cast (show 1 ≤ a + 1 by omega)) hb'.le,
    (div_le_one hb').2 (by exact_mod_cast (show a + 1 ≤ b from mem_range.mp ha))⟩

private def cosinePolynomial : ℕ → ℝ → ℝ
  | 0, _ => 1
  | 1, u => u
  | n + 2, u => 2 * u * cosinePolynomial (n + 1) u - cosinePolynomial n u

private theorem cos_nat_multiple (n : ℕ) (t : ℝ) :
    phaseCos (n * t) = cosinePolynomial n (phaseCos t) := by
  induction n using Nat.twoStepInduction with
  | zero => simp [phaseCos, cosinePolynomial]
  | one => simp [cosinePolynomial]
  | more n h₀ h₁ =>
    rw [cosinePolynomial, ← h₀, ← h₁]
    unfold phaseCos
    push_cast
    rw [show 2 * Real.pi * ((n + 2) * t) =
      2 * Real.pi * ((n + 1) * t) + 2 * Real.pi * t by ring,
      show 2 * Real.pi * (n * t) = 2 * Real.pi * ((n + 1) * t) - 2 * Real.pi * t by ring,
      Real.cos_add, Real.cos_sub]
    ring

/-- The degree-six cosine coboundary for ternary digit one. -/
def ternaryMiddlePotential (t : ℝ) : ℝ :=
  29 / 10 * phaseCos t - 137 / 40 * phaseCos (2 * t) + 41 / 20 * phaseCos (3 * t) -
    53 / 40 * phaseCos (4 * t) + 1 / 2 * phaseCos (5 * t) - 1 / 4 * phaseCos (6 * t)

def ternaryMiddle (t : ℝ) : ℝ :=
  1 - 3 * phaseCos t + phaseCos (2 * t) + (ternaryMiddlePotential (3 * t) - ternaryMiddlePotential t)

/-- The integer polynomial left after multiplying the middle-digit certificate by 40
and removing the two factors that account for its zeros. -/
def middleR (u : ℝ) : ℝ :=
  (-160 : ℝ) +
    (2536 : ℝ) * u ^ 1 +
    (-5584 : ℝ) * u ^ 2 +
    (-55936 : ℝ) * u ^ 3 +
    (-13088 : ℝ) * u ^ 4 +
    (227456 : ℝ) * u ^ 5 +
    (146816 : ℝ) * u ^ 6 +
    (-378880 : ℝ) * u ^ 7 +
    (-312320 : ℝ) * u ^ 8 +
    (286720 : ℝ) * u ^ 9 +
    (266240 : ℝ) * u ^ 10 +
    (-81920 : ℝ) * u ^ 11 +
    (-81920 : ℝ) * u ^ 12

theorem ternaryMiddle_factor (t : ℝ) :
    40 * ternaryMiddle t = phaseCos t ^ 2 * (4 * phaseCos t ^ 2 - 2 * phaseCos t - 1) ^ 2 * middleR (phaseCos t) := by
  unfold ternaryMiddle ternaryMiddlePotential middleR
  rw [show (2 : ℝ) * (3 * t) = 6 * t by ring,
    show (3 : ℝ) * (3 * t) = 9 * t by ring, show (4 : ℝ) * (3 * t) = 12 * t by ring,
    show (5 : ℝ) * (3 * t) = 15 * t by ring, show (6 : ℝ) * (3 * t) = 18 * t by ring]
  have h18 : phaseCos (18 * t) = cosinePolynomial 18 (phaseCos t) := by
    simpa only [Nat.cast_ofNat] using cos_nat_multiple 18 t
  have h15 : phaseCos (15 * t) = cosinePolynomial 15 (phaseCos t) := by
    simpa only [Nat.cast_ofNat] using cos_nat_multiple 15 t
  have h12 : phaseCos (12 * t) = cosinePolynomial 12 (phaseCos t) := by
    simpa only [Nat.cast_ofNat] using cos_nat_multiple 12 t
  have h9 : phaseCos (9 * t) = cosinePolynomial 9 (phaseCos t) := by
    simpa only [Nat.cast_ofNat] using cos_nat_multiple 9 t
  have h6 : phaseCos (6 * t) = cosinePolynomial 6 (phaseCos t) := by
    simpa only [Nat.cast_ofNat] using cos_nat_multiple 6 t
  have h5 : phaseCos (5 * t) = cosinePolynomial 5 (phaseCos t) := by
    simpa only [Nat.cast_ofNat] using cos_nat_multiple 5 t
  have h4 : phaseCos (4 * t) = cosinePolynomial 4 (phaseCos t) := by
    simpa only [Nat.cast_ofNat] using cos_nat_multiple 4 t
  have h3 : phaseCos (3 * t) = cosinePolynomial 3 (phaseCos t) := by
    simpa only [Nat.cast_ofNat] using cos_nat_multiple 3 t
  have h2 : phaseCos (2 * t) = cosinePolynomial 2 (phaseCos t) := by
    simpa only [Nat.cast_ofNat] using cos_nat_multiple 2 t
  simp only [h18, h15, h12, h9, h6, h5, h4, h3, h2, cosinePolynomial]
  ring

private theorem middleR_nonpos_0 (t : ℝ) (h₁ : (-10 : ℝ) / 20 ≤ t)
    (h₂ : t ≤ (2 : ℝ) / 20) : middleR t ≤ 0 := by
  let u := ((2 : ℝ) - 20 * t) / 12
  have hu : 0 ≤ u := by dsimp [u]; linarith
  have hv : 0 ≤ 1 - u := by dsimp [u]; linarith
  have he : t = ((-10 : ℝ) * u + (2 : ℝ) * (1 - u)) / 20 := by dsimp [u]; ring
  have hp :
      middleR (((-10 : ℝ) * u + (2 : ℝ) * (1 - u)) / 20) =
        -((70058486813163520 : ℝ) * (1 - u) ^ 12 +
    (369902632304640000 : ℝ) * u ^ 1 * (1 - u) ^ 11 +
    (30031068883058688000 : ℝ) * u ^ 2 * (1 - u) ^ 10 +
    (262676296687943680000 : ℝ) * u ^ 3 * (1 - u) ^ 9 +
    (981909375654297600000 : ℝ) * u ^ 4 * (1 - u) ^ 8 +
    (2007015698202624000000 : ℝ) * u ^ 5 * (1 - u) ^ 7 +
    (2453846982918144000000 : ℝ) * u ^ 6 * (1 - u) ^ 6 +
    (1860906799595520000000 : ℝ) * u ^ 7 * (1 - u) ^ 5 +
    (883500436684800000000 : ℝ) * u ^ 8 * (1 - u) ^ 4 +
    (256768737280000000000 : ℝ) * u ^ 9 * (1 - u) ^ 3 +
    (42180280320000000000 : ℝ) * u ^ 10 * (1 - u) ^ 2 +
    (3086745600000000000 : ℝ) * u ^ 11 * (1 - u) ^ 1 +
    (16384000000000000 : ℝ) * u ^ 12 * (1 - u) ^ 0) / (20 : ℝ) ^ 12 := by
    unfold middleR
    ring
  nth_rw 1 [he]
  rw [hp]
  exact div_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (by positivity)) (by positivity)

private theorem middleR_nonpos_1 (t : ℝ) (h₁ : (2 : ℝ) / 20 ≤ t)
    (h₂ : t ≤ (17 : ℝ) / 20) : middleR t ≤ 0 := by
  let u := ((17 : ℝ) - 20 * t) / 15
  have hu : 0 ≤ u := by dsimp [u]; linarith
  have hv : 0 ≤ 1 - u := by dsimp [u]; linarith
  have he : t = ((2 : ℝ) * u + (17 : ℝ) * (1 - u)) / 20 := by dsimp [u]; ring
  have hp :
      middleR (((2 : ℝ) * u + (17 : ℝ) * (1 - u)) / 20) =
        -((115400539563704320 : ℝ) * (1 - u) ^ 12 +
    (3951598334116823040 : ℝ) * u ^ 1 * (1 - u) ^ 11 +
    (85139466319068856320 : ℝ) * u ^ 2 * (1 - u) ^ 10 +
    (886886105663891046400 : ℝ) * u ^ 3 * (1 - u) ^ 9 +
    (4241619781638547046400 : ℝ) * u ^ 4 * (1 - u) ^ 8 +
    (9105101386142255677440 : ℝ) * u ^ 5 * (1 - u) ^ 7 +
    (10445573935884289966080 : ℝ) * u ^ 6 * (1 - u) ^ 6 +
    (6951572970905366691840 : ℝ) * u ^ 7 * (1 - u) ^ 5 +
    (2717722322203469414400 : ℝ) * u ^ 8 * (1 - u) ^ 4 +
    (589558857521849958400 : ℝ) * u ^ 9 * (1 - u) ^ 3 +
    (58887974349302661120 : ℝ) * u ^ 10 * (1 - u) ^ 2 +
    (1429200853574615040 : ℝ) * u ^ 11 * (1 - u) ^ 1 +
    (70058486813163520 : ℝ) * u ^ 12 * (1 - u) ^ 0) / (20 : ℝ) ^ 12 := by
    unfold middleR
    ring
  nth_rw 1 [he]
  rw [hp]
  exact div_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (by positivity)) (by positivity)

private theorem middleR_nonpos_2 (t : ℝ) (h₁ : (17 : ℝ) / 20 ≤ t)
    (h₂ : t ≤ (20 : ℝ) / 20) : middleR t ≤ 0 := by
  let u := ((20 : ℝ) - 20 * t) / 3
  have hu : 0 ≤ u := by dsimp [u]; linarith
  have hv : 0 ≤ 1 - u := by dsimp [u]; linarith
  have he : t = ((17 : ℝ) * u + (20 : ℝ) * (1 - u)) / 20 := by dsimp [u]; ring
  have hp :
      middleR (((17 : ℝ) * u + (20 : ℝ) * (1 - u)) / 20) =
        -((163840000000000000 : ℝ) * (1 - u) ^ 12 +
    (358809600000000000 : ℝ) * u ^ 1 * (1 - u) ^ 11 +
    (1073971200000000000 : ℝ) * u ^ 2 * (1 - u) ^ 10 +
    (11096424448000000000 : ℝ) * u ^ 3 * (1 - u) ^ 9 +
    (44869688524800000000 : ℝ) * u ^ 4 * (1 - u) ^ 8 +
    (92299660001280000000 : ℝ) * u ^ 5 * (1 - u) ^ 7 +
    (112783945703424000000 : ℝ) * u ^ 6 * (1 - u) ^ 6 +
    (87228315648000000000 : ℝ) * u ^ 7 * (1 - u) ^ 5 +
    (43955992041062400000 : ℝ) * u ^ 8 * (1 - u) ^ 4 +
    (15049206495969280000 : ℝ) * u ^ 9 * (1 - u) ^ 3 +
    (3941026330828800000 : ℝ) * u ^ 10 * (1 - u) ^ 2 +
    (871448102893977600 : ℝ) * u ^ 11 * (1 - u) ^ 1 +
    (115400539563704320 : ℝ) * u ^ 12 * (1 - u) ^ 0) / (20 : ℝ) ^ 12 := by
    unfold middleR
    ring
  nth_rw 1 [he]
  rw [hp]
  exact div_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (by positivity)) (by positivity)

theorem middleR_nonpos {u : ℝ} (h₁ : -(1 / 2) ≤ u) (h₂ : u ≤ 1) :
    middleR u ≤ 0 := by
  rcases le_or_gt u (2 / 20) with h | h
  · exact middleR_nonpos_0 u (by linarith) h
  rcases le_or_gt u (17 / 20) with h' | h'
  · exact middleR_nonpos_1 u h.le h'
  · exact middleR_nonpos_2 u h'.le (by linarith)

theorem ternaryMiddle_nonpos {t : ℝ} (ht : 0 ≤ t) (ht' : t ≤ 1)
    (hout : t ≤ 1 / 3 ∨ 2 / 3 ≤ t) : ternaryMiddle t ≤ 0 := by
  have h : -(1 / 2) ≤ phaseCos t := by
    rcases hout with hl | hr
    · exact cos_ge_neg_half (by linarith) hl
    · have he : phaseCos t = phaseCos (t - 1) := by
        unfold phaseCos
        rw [show 2 * Real.pi * t = 2 * Real.pi * (t - 1) + 2 * Real.pi by ring,
          Real.cos_add_two_pi]
      rw [he]
      exact cos_ge_neg_half (by linarith) (by linarith)
  apply nonpos_of_mul_nonpos_right ?_ (by norm_num : (0 : ℝ) < 40)
  rw [ternaryMiddle_factor]
  exact mul_nonpos_of_nonneg_of_nonpos (by positivity) (middleR_nonpos h (Real.cos_le_one _))


private theorem abs_linear_cos_bound {a b : ℝ} (ha : |a| ≤ b) (t : ℝ) :
    |a * phaseCos t| ≤ b := by
  rw [abs_mul]
  exact (mul_le_mul_of_nonneg_left (Real.abs_cos_le_one _) (abs_nonneg a)).trans
    (by simpa using ha)

private theorem ternaryMiddlePotential_bound (t : ℝ) : |ternaryMiddlePotential t| ≤ 209 / 20 := by
  have h₁ := abs_linear_cos_bound (by norm_num : |(29 : ℝ) / 10| ≤ 29 / 10) t
  have h₂ := abs_linear_cos_bound (by norm_num : |(137 : ℝ) / 40| ≤ 137 / 40) (2 * t)
  have h₃ := abs_linear_cos_bound (by norm_num : |(41 : ℝ) / 20| ≤ 41 / 20) (3 * t)
  have h₄ := abs_linear_cos_bound (by norm_num : |(53 : ℝ) / 40| ≤ 53 / 40) (4 * t)
  have h₅ := abs_linear_cos_bound (by norm_num : |(1 : ℝ) / 2| ≤ 1 / 2) (5 * t)
  have h₆ := abs_linear_cos_bound (by norm_num : |(1 : ℝ) / 4| ≤ 1 / 4) (6 * t)
  unfold ternaryMiddlePotential
  exact abs_le.mpr ⟨by linarith [(abs_le.mp h₁).1, (abs_le.mp h₂).2, (abs_le.mp h₃).1,
    (abs_le.mp h₄).2, (abs_le.mp h₅).1, (abs_le.mp h₆).2],
    by linarith [(abs_le.mp h₁).2, (abs_le.mp h₂).1, (abs_le.mp h₃).2,
      (abs_le.mp h₄).1, (abs_le.mp h₅).2, (abs_le.mp h₆).1]⟩

private theorem cos_fract_nat (h : ℕ) (t : ℝ) : phaseCos (h * Int.fract t) = phaseCos (h * t) := by
  simpa using phase_cos_shift (h : ℤ) 0 t

private theorem ternaryMiddlePotential_fract (t : ℝ) :
    ternaryMiddlePotential (Int.fract t) = ternaryMiddlePotential t := by
  unfold ternaryMiddlePotential
  rw [show phaseCos (Int.fract t) = phaseCos t by simpa using cos_fract_nat 1 t]
  have aux (h : ℕ) := cos_fract_nat h t
  have h₂ := aux 2
  have h₃ := aux 3
  have h₄ := aux 4
  have h₅ := aux 5
  have h₆ := aux 6
  norm_num only [Nat.cast_ofNat] at h₂ h₃ h₄ h₅ h₆
  rw [h₂, h₃, h₄, h₅, h₆]

/-- Finite signed ternary digit-one criterion, retaining the telescoping endpoint error. -/
theorem ternary_one_prefix (x : ℝ) {N : ℕ} (hN : N ≠ 0) :
    1 - (3 * (digitFourier 3 x 1 N).re - (digitFourier 3 x 2 N).re) -
      (209 / 10) / (N : ℝ) ≤ 26 * digitFreq 3 x 1 N := by
  have hc := average_coboundary (b := 3) (x := x) (Q := ternaryMiddlePotential)
    (B := 209 / 20) (fun _ => ternaryMiddlePotential_fract _) ternaryMiddlePotential_bound N
  have hp (n : ℕ) : ternaryMiddle (shift 3 x n) ≤ 26 * hit 3 x 1 n := by
    let t := shift 3 x n
    have ht : 0 ≤ t := Int.fract_nonneg _
    have ht' : t ≤ 1 := (Int.fract_lt_one _).le
    by_cases hd : wordAt 3 1 x n = 1
    · simp only [hit, hd, ite_true, mul_one]
      have h₁ := (abs_le.mp (Real.abs_cos_le_one (2 * Real.pi * t))).1
      have h₂ := Real.cos_le_one (2 * Real.pi * (2 * t))
      have h₃ := (abs_le.mp (ternaryMiddlePotential_bound (3 * t))).2
      have h₄ := (abs_le.mp (ternaryMiddlePotential_bound t)).1
      change ternaryMiddle t ≤ 26
      unfold ternaryMiddle phaseCos at *
      linarith
    · simp only [hit, hd, ite_false, mul_zero]
      rw [digit_interval] at hd
      apply ternaryMiddle_nonpos ht ht'
      by_cases hl : (1 : ℝ) ≤ 3 * t
      · have hr : 2 ≤ 3 * t := by
          by_contra! hlt
          exact hd ⟨by simpa [t] using hl, by norm_num; exact hlt⟩
        right; linarith
      · left; linarith [lt_of_not_ge hl]
  have hu := average_mono hp N
  rw [average_mul, average_hit] at hu
  simp only [ternaryMiddle, average_add, average_sub, average_mul, average_const hN] at hu
  rw [← average_sub] at hu
  have h₁ : average (fun n => phaseCos (shift 3 x n)) N = (digitFourier 3 x 1 N).re := by
    simpa [phase] using average_cos 3 x 1 0 N
  have h₂ : average (fun n => phaseCos (2 * shift 3 x n)) N = (digitFourier 3 x 2 N).re := by
    simpa [phase] using average_cos 3 x 2 0 N
  rw [h₁, h₂] at hu
  norm_num at hc
  linarith

/-- A strict signed Fourier margin gives a positive lower frequency of ternary digit one. -/
theorem ternary_one_of_limsup (x : ℝ)
    (h : limsup (fun N => 3 * (digitFourier 3 x 1 N).re - (digitFourier 3 x 2 N).re) atTop < 1) :
    0 < liminf (digitFreq 3 x 1) atTop := by
  let score (N : ℕ) := 3 * (digitFourier 3 x 1 N).re - (digitFourier 3 x 2 N).re
  have hscore (N : ℕ) : score N ≤ 4 := by
    have h₁ := norm_digitFourier_le_one 3 x 1 N
    have h₂ := norm_digitFourier_le_one 3 x 2 N
    have h₃ := (abs_le.mp (Complex.abs_re_le_norm (digitFourier 3 x 1 N))).2
    have h₄ := (abs_le.mp (Complex.abs_re_le_norm (digitFourier 3 x 2 N))).1
    dsimp [score]
    linarith
  obtain ⟨r, hr, hr'⟩ := exists_between h
  have hlow := eventually_lt_of_limsup_lt hr
    (isBoundedUnder_of_eventually_le (.of_forall hscore))
  have he := (tendsto_const_div_atTop_nhds_zero_nat (209 / 10)).eventually_lt_const
    (show 0 < (1 - r) / 2 by linarith)
  apply lower_liminf_of_eventually (η := (1 - r) / 52) (by linarith)
  filter_upwards [hlow, he, eventually_gt_atTop (0 : ℕ)] with N hN hsmall hpos
  have hp := ternary_one_prefix x hpos.ne'
  change score N < r at hN
  change 1 - score N - (209 / 10) / (N : ℝ) ≤ _ at hp
  linarith

private theorem phase_neg_eq_conj (t : ℝ) : phase (-t) = conj (phase t) := by
  rw [phase, phase, ← Complex.exp_conj]
  push_cast
  simp
  ring_nf
  rw [map_ofNat]

theorem digitFourier_neg (b : ℕ) (x : ℝ) (h : ℤ) (N : ℕ) :
    digitFourier b (-x) h N = conj (digitFourier b x h N) := by
  simp only [digitFourier_eq_raw, mean, mul_neg, phase_neg_eq_conj, map_div₀, map_sum,
    map_natCast]

theorem lowFourier_neg (b : ℕ) (x : ℝ) (N : ℕ) : lowFourier b (-x) N = lowFourier b x N := by
  simp only [lowFourier, digitFourier_neg, Complex.norm_conj]

/-- A nonintegral scaled phase reflects its greedy digit across the radix midpoint. -/
theorem wordAt_neg_add {b : ℕ} (hb : 0 < b) (x : ℝ) (n : ℕ)
    (hn : Int.fract ((b : ℝ) ^ (n + 1) * x) ≠ 0) :
    wordAt b 1 (-x) n + wordAt b 1 x n = b - 1 := by
  let t := shift b x n
  let d := wordAt b 1 x n
  have hlt : d < b := by simpa using wordAt_lt (Nat.one_le_iff_ne_zero.mpr hb.ne') 1 x n
  have hcell := (digit_interval b x n d).mp rfl
  have hs := ConstraintSynthesis.shift_succ_eq_fract_mul b x n
  have ht : (d : ℝ) < b * t := by
    refine lt_of_le_of_ne hcell.1 ?_
    intro e
    apply hn
    change shift b x (n + 1) = 0
    rw [hs]
    change Int.fract ((b : ℝ) * t) = 0
    rw [← e, Int.fract_natCast]
  have ht0 : t ≠ 0 := by
    rintro h
    rw [h, mul_zero] at ht
    exact (Nat.cast_nonneg d).not_gt ht
  have hneg : shift b (-x) n = 1 - t := by
    unfold shift
    rw [mul_neg, Int.fract_neg ht0]
    rfl
  have hd : wordAt b 1 (-x) n = b - 1 - d := by
    apply (digit_interval b (-x) n _).mpr
    rw [hneg]
    have hbd : 1 + d ≤ b := by omega
    rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega), Nat.cast_one]
    change (b : ℝ) - 1 - d ≤ b * (1 - t) ∧ b * (1 - t) < b - 1 - d + 1
    constructor <;> linarith [hcell.2]
  omega

private theorem no_integral_phase_of_fourier {b : ℕ} (x : ℝ)
    (h : limsup (lowFourier b x) atTop < 1) (k : ℕ) :
    Int.fract ((b : ℝ) ^ k * x) ≠ 0 := by
  intro hk
  have hzero : ∀ j, shift b x (k + j) = 0 := by
    intro j
    induction j with
    | zero => simpa [shift] using hk
    | succ j ih =>
      rw [Nat.add_succ, ConstraintSynthesis.shift_succ_eq_fract_mul, ih, mul_zero, Int.fract_zero]
  have hf : Tendsto (digitFourier b x 1) atTop (𝓝 1) := by
    let f (n : ℕ) := phase (shift b x n)
    have hlim : Tendsto f atTop (𝓝 1) := by
      apply tendsto_const_nhds.congr'
      filter_upwards [eventually_ge_atTop k] with n hn
      obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hn
      simp [f, hzero, phase]
    have hh := hlim.cesaro_smul
    convert hh using 1
    funext N
    simp only [digitFourier, mean, f, Int.cast_one, one_mul, div_eq_inv_mul, Complex.real_smul]
    push_cast
    ring
  let r := (1 + limsup (lowFourier b x) atTop) / 2
  have hl : ∀ᶠ N in atTop, lowFourier b x N < r :=
    eventually_lt_of_limsup_lt (by dsimp [r]; linarith)
      (isBoundedUnder_of_eventually_le (.of_forall (lowFourier_le_one b x)))
  have hf' := hf.norm.eventually_const_lt (show r < ‖(1 : ℂ)‖ by
    rw [norm_one]
    dsimp [r]
    linarith)
  obtain ⟨N, hN, hN'⟩ := (hl.and hf').exists
  exact (not_lt_of_ge (first_le_low b x N)) (hN.trans hN')


private theorem top_liminf_of_reflection {b : ℕ} (hb : 0 < b) (x : ℝ)
    (h : limsup (lowFourier b x) atTop < 1)
    (hneg : 0 < liminf (digitFreq b (-x) 0) atTop) :
    0 < liminf (digitFreq b x (b - 1)) atTop := by
  have he : digitFreq b x (b - 1) = digitFreq b (-x) 0 := by
    funext N
    rw [← average_hit, ← average_hit]
    congr 1
    funext n
    have hd := wordAt_neg_add hb x n (no_integral_phase_of_fourier x h (n + 1))
    have hz : wordAt b 1 x n = b - 1 ↔ wordAt b 1 (-x) n = 0 := by omega
    simp only [hit, hz]
  rw [he]
  exact hneg

theorem quaternary_three_of_limsup (x : ℝ)
    (h : limsup (lowFourier 4 x) atTop < sqrt 5 - 2) :
    0 < liminf (digitFreq 4 x 3) atTop := by
  have hs : sqrt 5 < 3 := by nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5), Real.sqrt_nonneg 5]
  have he : lowFourier 4 (-x) = lowFourier 4 x := funext (lowFourier_neg 4 x)
  exact top_liminf_of_reflection (by decide : 0 < 4) x (h.trans (by linarith))
    (quaternary_zero_of_limsup (-x) (he ▸ h))

theorem ternary_two_of_limsup (x : ℝ)
    (h : limsup (lowFourier 3 x) atTop < sqrt 2 - 1) :
    0 < liminf (digitFreq 3 x 2) atTop := by
  have hs : sqrt 2 < 2 := by nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2), Real.sqrt_nonneg 2]
  have he : lowFourier 3 (-x) = lowFourier 3 x := funext (lowFourier_neg 3 x)
  exact top_liminf_of_reflection (by decide : 0 < 3) x (h.trans (by linarith))
    (ternary_zero_of_limsup (-x) (he ▸ h))


/-- The strict unsigned ternary criterion for all three greedy digits. -/
theorem ternary_all_of_limsup (x : ℝ)
    (h : limsup (lowFourier 3 x) atTop < 1 / 4) (d : Fin 3) :
    0 < liminf (digitFreq 3 x d) atTop := by
  have hs : (1 : ℝ) / 4 < sqrt 2 - 1 := by
    nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2), Real.sqrt_nonneg 2]
  fin_cases d
  · exact ternary_zero_of_limsup x (h.trans hs)
  · apply ternary_one_of_limsup x
    obtain ⟨r, hr, hr'⟩ := exists_between h
    have hrn := eventually_lt_of_limsup_lt hr
      (isBoundedUnder_of_eventually_le (.of_forall (lowFourier_le_one 3 x)))
    apply lt_of_le_of_lt _ (show 4 * r < 1 by linarith)
    apply limsup_le_of_le
    · apply isCoboundedUnder_ge_of_le (α := ℝᵒᵈ) (x := (-4 : ℝ)) atTop
      intro N
      change (-4 : ℝ) ≤ 3 * (digitFourier 3 x 1 N).re - (digitFourier 3 x 2 N).re
      have h₁ := (abs_le.mp (Complex.abs_re_le_norm (digitFourier 3 x 1 N))).1
      have h₂ := (abs_le.mp (Complex.abs_re_le_norm (digitFourier 3 x 2 N))).2
      linarith [norm_digitFourier_le_one 3 x 1 N, norm_digitFourier_le_one 3 x 2 N]
    · filter_upwards [hrn] with N hN
      have h₁ := (abs_le.mp (Complex.abs_re_le_norm (digitFourier 3 x 1 N))).2
      have h₂ := (abs_le.mp (Complex.abs_re_le_norm (digitFourier 3 x 2 N))).1
      linarith [first_le_low 3 x N, second_le_low 3 x N]
  · exact ternary_two_of_limsup x (h.trans hs)

private theorem binaryCoefficient_shift (y : ℝ) (k : ℕ) :
    HasSum (fun j : ℕ => (binaryCoefficient y (k + j + 1) : ℝ) / 2 ^ (j + 1))
      (shift 2 y k) := by
  have hs (j : ℕ) : shift 2 (shift 2 y k) j = shift 2 y (k + j) := by
    induction j with
    | zero =>
      rw [show k + 0 = k by omega, shift]
      rw [pow_zero, one_mul]
      exact Int.fract_fract _
    | succ j ih =>
      rw [show k + (j + 1) = (k + j) + 1 by omega, ConstraintSynthesis.shift_succ_eq_fract_mul,
        ConstraintSynthesis.shift_succ_eq_fract_mul, ih]
  have ht := (hasSum_nat_add_iff' 1).mpr
    (binaryCoefficient_hasSum (y := shift 2 y k) (Int.fract_nonneg _) (Int.fract_lt_one _))
  simp only [sum_range_one, binaryCoefficient, Int.cast_zero, zero_div, sub_zero] at ht
  convert ht using 1
  funext j
  simp only [binaryCoefficient, wordAt, hs]

private theorem binary_shift_of_zero_gap (y : ℝ) (k m : ℕ)
    (h : ∀ j, k < j → j ≤ k + m → binaryCoefficient y j = 0) :
    shift 2 y (k + m) = 2 ^ m * shift 2 y k := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Nat.add_succ, binary_step, h (k + m + 1) (by omega) (by omega), Int.cast_zero,
      sub_zero, ih (fun j hj hj' => h j hj (by omega)), pow_succ']
    ring

private theorem square_tail_hasSum {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n)
    {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / 2 ^ n) y) (k : ℕ) :
    Summable (fun j : ℕ => (squareCoefficient a (k + j + 1) : ℝ) / 2 ^ (j + 1)) := by
  have H := ((hasSum_nat_add_iff' (k + 1)).mpr (convolution_hasSum ha hy)).mul_left ((2 : ℝ) ^ k)
  apply H.summable.congr
  intro j
  rw [show j + (k + 1) = k + (j + 1) by omega, pow_add]
  field_simp
  rw [Nat.add_assoc]

/-- The pair from the preceding one and a witness one makes the integer carry positive
through the initial portion of a zero gap. The four-place margin permits L up to seven. -/
theorem quadraticCarry_positive_of_gap {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {L c : ℤ} (hL₀ : 0 ≤ L) (hL₁ : L ≤ 7)
    (hquad : y ^ 2 - (L : ℝ) * y + c = 0)
    {p i k b : ℕ}
    (hp : binaryCoefficient y p = 1) (hi : binaryCoefficient y i = 1)
    (hgap : ∀ j, p < j → j < b → binaryCoefficient y j = 0)
    (hw : p + i + 4 ≤ b) (hk : p ≤ k) (hk' : k < p + i) :
    1 ≤ quadraticCarry (binaryCoefficient y) L c k := by
  let a := binaryCoefficient y
  have ha (n : ℕ) := (binaryCoefficient_bounds y n).1
  have hy := binaryCoefficient_hasSum hy₀ hy₁
  let f (j : ℕ) := (squareCoefficient a (k + j + 1) : ℝ) / 2 ^ (j + 1)
  have hf : Summable f := square_tail_hasSum ha hy k
  have hdet := quadraticTail_hasSum (a := a) rfl ha hy hquad k
  have hcombine := hf.hasSum.sub ((binaryCoefficient_shift y k).mul_left (L : ℝ))
  have he : (quadraticCarry a L c k : ℝ) = (∑' j, f j) - (L : ℝ) * shift 2 y k := by
    apply hdet.unique
    convert hcombine using 1
    funext j
    simp only [f, a, Int.cast_sub, Int.cast_mul]
    ring
  have hr : (1 : ℤ) ≤ squareCoefficient a (p + i) := by
    have hh := single_le_sum (f := fun v : ℕ × ℕ => a v.1 * a v.2)
      (fun v _ => mul_nonneg (ha v.1) (ha v.2))
      (mem_antidiagonal.mpr (show p + i = p + i from rfl) :
        (p, i) ∈ antidiagonal (p + i))
    simpa [a, hp, hi, squareCoefficient] using hh
  let d := p + i - k
  have hd : 0 < d := by dsimp [d]; omega
  have hfn (j : ℕ) : 0 ≤ f j :=
    div_nonneg (by exact_mod_cast squareCoefficient_nonneg ha (k + j + 1)) (by positivity)
  have hrd : (1 : ℝ) / 2 ^ d ≤ ∑' j, f j := by
    apply le_trans _ (hf.le_tsum (d - 1) (fun j _ => hfn j))
    have h₁ : d - 1 + 1 = d := by omega
    have h₂ : k + (d - 1) + 1 = p + i := by dsimp [d]; omega
    dsimp only [f]
    rw [h₁, h₂]
    exact div_le_div_of_nonneg_right (by exact_mod_cast hr) (by positivity)
  let m := d + 3
  have hm : k + m < b := by dsimp [m, d]; omega
  have hx := binary_shift_of_zero_gap y k m (fun j hj hj' => hgap j (by omega) (by omega))
  have hx' : shift 2 y k < 1 / 2 ^ m := by
    rw [lt_div_iff₀ (by positivity), mul_comm, ← hx]
    exact Int.fract_lt_one _
  have hnon : (0 : ℝ) ≤ L := by exact_mod_cast hL₀
  have hbound : (L : ℝ) ≤ 7 := by exact_mod_cast hL₁
  have hscale : (1 : ℝ) / 2 ^ m = (1 / 2 ^ d) / 8 := by
    dsimp [m]
    rw [pow_add]
    ring
  rw [hscale] at hx'
  have hmul := mul_le_mul_of_nonneg_left hx'.le hnon
  have hmul' := mul_le_mul_of_nonneg_right hbound (show 0 ≤ (1 / (2 : ℝ) ^ d) / 8 by positivity)
  have hpos : (0 : ℝ) < 1 / 2 ^ d := by positivity
  have hT : (0 : ℝ) < quadraticCarry a L c k := by linarith
  exact_mod_cast (show (1 : ℤ) ≤ quadraticCarry a L c k by exact Int.add_one_le_iff.mpr (by exact_mod_cast hT))


private theorem cos_turn_neg (t : ℝ) : phaseCos (-t) = phaseCos t := by
  unfold phaseCos
  rw [mul_neg, Real.cos_neg]

private theorem cos_turn_sub_one (t : ℝ) : phaseCos (t - 1) = phaseCos t := by
  unfold phaseCos
  rw [show 2 * Real.pi * (t - 1) = 2 * Real.pi * t - 2 * Real.pi by ring, Real.cos_sub_two_pi]

private theorem cos_turn_half (t : ℝ) : phaseCos (t - 1 / 2) = -phaseCos t := by
  unfold phaseCos
  rw [show 2 * Real.pi * (t - 1 / 2) = 2 * Real.pi * t - Real.pi by ring, Real.cos_sub_pi]

private theorem cos_eighth : phaseCos (1 / 8) = sqrt 2 / 2 := by
  unfold phaseCos
  rw [show 2 * Real.pi * (1 / 8) = Real.pi / 4 by ring, Real.cos_pi_div_four]

private theorem cos_quarter_upper {t : ℝ} (ht : 1 / 8 ≤ |t|) (ht' : |t| ≤ 7 / 8) :
    phaseCos t ≤ sqrt 2 / 2 := by
  have hm {u : ℝ} (h₁ : 1 / 8 ≤ u) (h₂ : u ≤ 1 / 2) : phaseCos u ≤ phaseCos (1 / 8) :=
    Real.cos_le_cos_of_nonneg_of_le_pi (by positivity)
      (by nlinarith [Real.pi_pos]) (by nlinarith [Real.pi_pos])
  have he : phaseCos |t| = phaseCos t := by
    unfold phaseCos
    rw [show 2 * Real.pi * |t| = |2 * Real.pi * t| by
      rw [abs_mul, abs_of_pos (show 0 < 2 * Real.pi by positivity)], Real.cos_abs]
  rw [← he, ← cos_eighth]
  by_cases hh : |t| ≤ 1 / 2
  · exact hm ht hh
  · have he' : phaseCos (1 - |t|) = phaseCos |t| := by
      rw [show 1 - |t| = -(|t| - 1) by ring, cos_turn_neg, cos_turn_sub_one]
    rw [← he']
    exact hm (by linarith) (by linarith)

private def quarterCenter (d : Fin 4) : ℝ := ((d : ℕ) + 1 / 2) / 4

private def quarterPolynomial (u : ℝ) : ℝ :=
  (u + 1) * (u - sqrt 2 / 2) * (u + sqrt 2 / 4) ^ 2

private theorem quarterPolynomial_nonpos {u : ℝ} (hl : -1 ≤ u) (hu : u ≤ sqrt 2 / 2) :
    quarterPolynomial u ≤ 0 := by
  unfold quarterPolynomial
  exact mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonneg_of_nonpos
    (by linarith) (sub_nonpos.mpr hu)) (sq_nonneg _)

private theorem quarterPolynomial_le_eight {u : ℝ} (hl : -1 ≤ u) (hu : u ≤ 1) :
    quarterPolynomial u ≤ 8 := by
  have hs : 0 ≤ sqrt 2 := Real.sqrt_nonneg 2
  have hs' : sqrt 2 ≤ 2 := by nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
  by_cases h : u ≤ sqrt 2 / 2
  · exact (quarterPolynomial_nonpos hl h).trans (by norm_num)
  have h₁ : (u + 1) * (u - sqrt 2 / 2) ≤ 2 := by
    calc
      _ ≤ 2 * 1 := mul_le_mul (show u + 1 ≤ (2 : ℝ) by linarith)
        (show u - sqrt 2 / 2 ≤ (1 : ℝ) by linarith)
        (show 0 ≤ u - sqrt 2 / 2 by linarith) (by norm_num)
      _ = _ := by norm_num
  have h₂ : (u + sqrt 2 / 4) ^ 2 ≤ 4 := by
    nlinarith [sq_nonneg (u + sqrt 2 / 4),
      mul_nonneg (show 0 ≤ 2 - (u + sqrt 2 / 4) by linarith)
        (show 0 ≤ 2 + (u + sqrt 2 / 4) by linarith)]
  unfold quarterPolynomial
  calc
    _ ≤ 2 * 4 := mul_le_mul h₁ h₂ (sq_nonneg _) (by norm_num)
    _ = _ := by norm_num

private theorem quarterPolynomial_pointwise (x : ℝ) (d : Fin 4) (n : ℕ) :
    quarterPolynomial (phaseCos (shift 4 x n - quarterCenter d)) ≤ 8 * hit 4 x d n := by
  let t := shift 4 x n
  let c := quarterCenter d
  have ht : 0 ≤ t := Int.fract_nonneg _
  have ht' : t ≤ 1 := (Int.fract_lt_one _).le
  have hc₀ : (1 : ℝ) / 8 ≤ c := by
    dsimp [c, quarterCenter]
    linarith [Nat.cast_nonneg (α := ℝ) d.val]
  have hc₁ : c ≤ 7 / 8 := by
    dsimp [c, quarterCenter]
    have : (d.val : ℝ) ≤ 3 := by exact_mod_cast (show d.val ≤ 3 by omega)
    linarith
  by_cases hd : wordAt 4 1 x n = d.val
  · simpa [hit, hd] using quarterPolynomial_le_eight
      (Real.neg_one_le_cos (2 * Real.pi * (t - c))) (Real.cos_le_one (2 * Real.pi * (t - c)))
  · simp only [hit, hd, ite_false, mul_zero]
    apply quarterPolynomial_nonpos (Real.neg_one_le_cos _)
    apply cos_quarter_upper _ (abs_le.mpr ⟨by linarith, by linarith⟩)
    rw [digit_interval] at hd
    dsimp [c, quarterCenter]
    by_cases h : (d.val : ℝ) ≤ 4 * t
    · have h' : (d.val : ℝ) + 1 ≤ 4 * t := by
        by_contra! hn
        exact hd ⟨by simpa only [Nat.cast_ofNat] using h, by simpa only [Nat.cast_ofNat] using hn⟩
      exact (by linarith : 1 / 8 ≤ t - (d.val + 1 / 2) / 4).trans (le_abs_self _)
    · exact (by linarith [lt_of_not_ge h] : 1 / 8 ≤ -(t - (d.val + 1 / 2) / 4)).trans (neg_le_abs _)

def quarterConstant : ℝ := (3 - sqrt 2) / 16
private def quarterFirst : ℝ := (3 - sqrt 2 / 2) / 8

private theorem quarter_expansion (t : ℝ) :
    quarterPolynomial (phaseCos t) = quarterConstant + quarterFirst * phaseCos t + 5 / 16 * phaseCos (2 * t) +
      1 / 4 * phaseCos (3 * t) + 1 / 8 * phaseCos (4 * t) := by
  rw [cos_double, cos_triple, cos_quad]
  unfold quarterPolynomial quarterConstant quarterFirst
  linear_combination -(phaseCos t + 1) * (sqrt 2 / 32 + 3 * phaseCos t / 16) *
    (Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2))

private theorem phase_period_int (t : ℝ) (z : ℤ) : phase (t + z) = phase t := by
  rw [phase_add]
  have h : phase z = 1 := by
    simpa [phase, mul_comm] using Complex.exp_int_mul_two_pi_mul_I z
  rw [h, mul_one]

private theorem quarter_four (d : Fin 4) (t : ℝ) : phaseCos (4 * (t - quarterCenter d)) = -phaseCos (4 * t) := by
  have he : 4 * (t - quarterCenter d) = (4 * t - 1 / 2) + ((-(d.val : ℤ) : ℤ) : ℝ) := by
    unfold quarterCenter
    push_cast
    ring
  rw [he, ← phase_re, phase_period_int, phase_re, cos_turn_half]

private theorem quarterCenter_cos_lower (d : Fin 4) : -(sqrt 2 / 2) ≤ phaseCos (-quarterCenter d) := by
  rw [cos_turn_neg]
  have h := cos_quarter_upper (t := quarterCenter d - 1 / 2)
    (by fin_cases d <;> norm_num [quarterCenter])
    (by fin_cases d <;> norm_num [quarterCenter])
  rw [cos_turn_half] at h
  linarith

private theorem quarter_combined_norm (d : Fin 4) :
    ‖(quarterFirst : ℂ) * phase (-quarterCenter d) - (1 / 8 : ℂ)‖ ≤ 31 / 80 := by
  let z := (quarterFirst : ℂ) * phase (-quarterCenter d)
  have hs : sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs₀ := Real.sqrt_nonneg 2
  have hs₂ : sqrt 2 ≤ 2 := by nlinarith
  have hq : 0 ≤ quarterFirst := by unfold quarterFirst; linarith
  have hn : Complex.normSq z = quarterFirst ^ 2 := by
    rw [Complex.normSq_mul, Complex.normSq_eq_norm_sq (phase _), norm_phase,
      Complex.normSq_ofReal]
    ring
  have hre : z.re = quarterFirst * phaseCos (-quarterCenter d) := by simp [z, Complex.mul_re, phase_re]
  have hl := mul_le_mul_of_nonneg_left (quarterCenter_cos_lower d) hq
  change ‖z - (1 / 8 : ℂ)‖ ≤ 31 / 80
  apply (sq_le_sq₀ (norm_nonneg _) (by norm_num)).mp
  rw [← Complex.normSq_eq_norm_sq, Complex.normSq_sub, hn]
  have h : (1 / 8 : ℂ) = ((1 / 8 : ℝ) : ℂ) := by norm_num
  rw [h, Complex.normSq_ofReal]
  simp only [Complex.conj_ofReal, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
    mul_zero, sub_zero, hre]
  dsimp [quarterFirst] at *
  nlinarith


private theorem re_lower_of_norm (z : ℂ) {R : ℝ} (h : ‖z‖ ≤ R) : -R ≤ z.re :=
  (neg_le_neg h).trans (abs_le.mp (Complex.abs_re_le_norm z)).1

private theorem re_upper_of_norm (z : ℂ) {R : ℝ} (h : ‖z‖ ≤ R) : z.re ≤ R :=
  (abs_le.mp (Complex.abs_re_le_norm z)).2.trans h

/-- The joint base-four prefix bound, using cancellation between modes one and four. -/
theorem quaternary_all_prefix (x : ℝ) (d : Fin 4) {N : ℕ} (hN : N ≠ 0) :
    quarterConstant - 19 / 20 * lowFourier 4 x N - (1 / 4) / (N : ℝ) ≤
      8 * digitFreq 4 x d N := by
  let c := quarterCenter d
  let F (h : ℤ) := digitFourier 4 x h N
  let K := (quarterFirst : ℂ) * phase (-c) - (1 / 8 : ℂ)
  have he : ‖F 4 - F 1‖ ≤ 2 / (N : ℝ) := by
    dsimp [F]
    have h := digitFourier_radix_shift 4 x 1 N
    norm_num at h
    rw [h, norm_div, Complex.norm_natCast]
    exact div_le_div_of_nonneg_right (by
      simpa [norm_phase, one_add_one_eq_two] using norm_sub_le (phase (shift 4 x N)) (phase (shift 4 x 0))) (by positivity)
  have hf : ∀ (h : ℤ), h = 2 ∨ h = 3 → ‖F h‖ ≤ lowFourier 4 x N := by
    intro h hh
    rcases hh with rfl | rfl
    · exact second_le_low 4 x N
    · exact third_le_low x N
  have h₁ := re_lower_of_norm (K * F 1) (show ‖K * F 1‖ ≤ (31 / 80) * lowFourier 4 x N by
    rw [norm_mul]
    exact mul_le_mul (quarter_combined_norm d) (first_le_low 4 x N) (norm_nonneg _) (by norm_num))
  have h₂ := re_lower_of_norm (phase (-(2 * c)) * F 2) (show _ ≤ lowFourier 4 x N by
    rw [norm_mul, norm_phase, one_mul]
    exact hf 2 (Or.inl rfl))
  have h₃ := re_lower_of_norm (phase (-(3 * c)) * F 3) (show _ ≤ lowFourier 4 x N by
    rw [norm_mul, norm_phase, one_mul]
    exact hf 3 (Or.inr rfl))
  have h₄ := re_upper_of_norm (F 4 - F 1) he
  have hu := average_mono (quarterPolynomial_pointwise x d) N
  rw [average_mul, average_hit] at hu
  simp only [quarter_expansion, quarter_four, average_add, average_mul, average_const hN] at hu
  have ha₁ (t : ℝ) : t - c = ((1 : ℤ) : ℝ) * t + -c := by push_cast; ring
  have ha₂ (t : ℝ) : 2 * (t - c) = ((2 : ℤ) : ℝ) * t + -(2 * c) := by push_cast; ring
  have ha₃ (t : ℝ) : 3 * (t - c) = ((3 : ℤ) : ℝ) * t + -(3 * c) := by push_cast; ring
  have h₁' : average (fun n => phaseCos (shift 4 x n - c)) N = (phase (-c) * F 1).re := by
    simp only [ha₁, average_cos, F]
  have h₂' : average (fun n => phaseCos (2 * (shift 4 x n - c))) N = (phase (-(2 * c)) * F 2).re := by
    simp only [ha₂, average_cos, F]
  have h₃' : average (fun n => phaseCos (3 * (shift 4 x n - c))) N = (phase (-(3 * c)) * F 3).re := by
    simp only [ha₃, average_cos, F]
  have h₄' : average (fun n => -phaseCos (4 * shift 4 x n)) N = -(F 4).re := by
    have hc := average_cos 4 x 4 0 N
    have hneg (n : ℕ) : -phaseCos (4 * shift 4 x n) = (0 : ℝ) - phaseCos (4 * shift 4 x n) := by ring
    simp only [hneg, average_sub, average_const hN]
    simpa [phase, F] using congrArg Neg.neg hc
  change quarterConstant + quarterFirst * average (fun n => phaseCos (shift 4 x n - c)) N +
    5 / 16 * average (fun n => phaseCos (2 * (shift 4 x n - c))) N +
    1 / 4 * average (fun n => phaseCos (3 * (shift 4 x n - c))) N +
    1 / 8 * average (fun n => -phaseCos (4 * shift 4 x n)) N ≤ _ at hu
  rw [h₁', h₂', h₃', h₄'] at hu
  have hK : (K * F 1).re =
      quarterFirst * (phase (-c) * F 1).re - 1 / 8 * (F 1).re := by
    rw [show K * F 1 = (quarterFirst : ℂ) * (phase (-c) * F 1) - (1 / 8 : ℂ) * F 1 by
      dsimp [K]; ring, Complex.sub_re]
    rw [show (1 / 8 : ℂ) = ((1 / 8 : ℝ) : ℂ) by norm_num]
    simp [Complex.mul_re]
  rw [hK] at h₁
  rw [Complex.sub_re, show 2 / (N : ℝ) = 8 * ((1 / 4) / N) by ring] at h₄
  linarith

/-- Every greedy base-four digit has positive lower frequency under the 5/48 bound. -/
theorem quaternary_all_of_limsup (x : ℝ) (h : limsup (lowFourier 4 x) atTop ≤ 5 / 48)
    (d : Fin 4) : 0 < liminf (digitFreq 4 x d) atTop := by
  have hs : sqrt 2 < 17 / 12 := by
    nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2), Real.sqrt_nonneg 2]
  have hq : 5 / 48 < quarterConstant / (19 / 20) := by
    unfold quarterConstant
    linarith
  obtain ⟨r, hr, hr'⟩ := exists_between (h.trans_lt hq)
  have hgap : 0 < quarterConstant - 19 / 20 * r := by linarith
  have he := (tendsto_const_div_atTop_nhds_zero_nat (1 / 4)).eventually_lt_const
    (show 0 < (quarterConstant - 19 / 20 * r) / 2 by positivity)
  have hrn := eventually_lt_of_limsup_lt hr
    (isBoundedUnder_of_eventually_le (.of_forall (lowFourier_le_one 4 x)))
  apply lower_liminf_of_eventually (η := (quarterConstant - 19 / 20 * r) / 16) (by positivity)
  filter_upwards [hrn, he, eventually_gt_atTop (0 : ℕ)] with N hN hE hN₀
  linarith [quaternary_all_prefix x d hN₀.ne']

theorem quaternary_all_of_limsup_one_twenty_fifth (x : ℝ)
    (h : limsup (lowFourier 4 x) atTop ≤ 1 / 25) (d : Fin 4) :
    0 < liminf (digitFreq 4 x d) atTop :=
  quaternary_all_of_limsup x (h.trans (by norm_num)) d


/-- One count through position N for a zero-indexed coefficient sequence with a(0) = 0. -/
def binaryOnes (a : ℕ → ℤ) (N : ℕ) : ℤ := ∑ j ∈ range N, a (j + 1)

/-- Ordered pairs with total position at most N. -/
def binaryPairs (a : ℕ → ℤ) (N : ℕ) : ℤ := ∑ k ∈ range N, squareCoefficient a (k + 1)

private def pairWeight (a : ℕ → ℤ) (p : ℕ × ℕ) : ℤ := a p.1 * a p.2
def pairsInTriangle (N : ℕ) : Finset (ℕ × ℕ) :=
  ((range (N + 1)) ×ˢ (range (N + 1))).filter fun p => p.1 + p.2 ≤ N

private theorem pair_triangle_mem (p : ℕ × ℕ) (N : ℕ) :
    p ∈ pairsInTriangle N ↔ p.1 + p.2 ≤ N := by
  simp only [pairsInTriangle, mem_filter, mem_product, mem_range]
  omega

theorem binaryPairs_eq_triangle {a : ℕ → ℤ} (h₀ : a 0 = 0) (N : ℕ) :
    binaryPairs a N = ∑ p ∈ pairsInTriangle N, a p.1 * a p.2 := by
  have hf (p : ℕ × ℕ) (hp : p ∈ pairsInTriangle N) : p.1 + p.2 ∈ range (N + 1) := by
    have := (pair_triangle_mem p N).mp hp
    simp only [mem_range]
    omega
  have he (k : ℕ) (hk : k ∈ range (N + 1)) :
      ((pairsInTriangle N).filter fun p => p.1 + p.2 = k) = antidiagonal k := by
    ext p
    simp only [mem_filter, pair_triangle_mem, mem_antidiagonal]
    simp only [mem_range] at hk
    omega
  have hs := sum_fiberwise_of_maps_to hf (pairWeight a)
  have hs' : (∑ k ∈ range (N + 1), squareCoefficient a k) =
      ∑ p ∈ pairsInTriangle N, pairWeight a p := by
    rw [← hs]
    apply sum_congr rfl
    intro k hk
    rw [he k hk]
    rfl
  change binaryPairs a N = ∑ p ∈ pairsInTriangle N, pairWeight a p
  rw [← hs', sum_range_succ']
  simp [binaryPairs, squareCoefficient, h₀]

theorem binaryPairs_le_ones_sq {a : ℕ → ℤ} (h₀ : a 0 = 0) (ha : ∀ n, 0 ≤ a n) (N : ℕ) :
    binaryPairs a N ≤ binaryOnes a N ^ 2 := by
  rw [binaryPairs_eq_triangle h₀]
  calc
    _ ≤ ∑ p ∈ (range (N + 1)) ×ˢ (range (N + 1)), a p.1 * a p.2 :=
      sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun p _ _ => mul_nonneg (ha p.1) (ha p.2))
    _ = _ := by
      rw [sum_product, sq]
      have hh : ∑ i ∈ range (N + 1), a i = binaryOnes a N := by
        rw [sum_range_succ', h₀, add_zero, binaryOnes]
      rw [← hh, sum_mul_sum]

/-- On the square-root scale, every constant smaller than √2 holds eventually.
This formulation also covers one counts whose normalized lower limit is infinite. -/
theorem binaryOnes_sqrt_two_of_pairs {a : ℕ → ℤ} (h₀ : a 0 = 0) (ha : ∀ n, 0 ≤ a n)
    (hpair : ∀ ε : ℝ, 0 < ε → ∀ᶠ N in atTop, (2 - ε) * N ≤ (binaryPairs a N : ℝ))
    {r : ℝ} (hr : r < sqrt 2) :
    ∀ᶠ N in atTop, r ≤ (binaryOnes a N : ℝ) / sqrt N := by
  have hn (N : ℕ) : (0 : ℝ) ≤ binaryOnes a N := by
    exact_mod_cast (sum_nonneg (fun n _ => ha (n + 1)) : 0 ≤ binaryOnes a N)
  by_cases hr₀ : 0 ≤ r
  · have hr₂ : r ^ 2 < 2 := by
      rw [← Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
      exact (sq_lt_sq₀ hr₀ (Real.sqrt_nonneg _)).2 hr
    filter_upwards [hpair (2 - r ^ 2) (by linarith), eventually_gt_atTop (0 : ℕ)] with N hN hN₀
    have hV : (binaryPairs a N : ℝ) ≤ (binaryOnes a N : ℝ) ^ 2 := by
      exact_mod_cast binaryPairs_le_ones_sq h₀ ha N
    have hN' : (0 : ℝ) < N := Nat.cast_pos.mpr hN₀
    rw [le_div_iff₀ (Real.sqrt_pos.2 hN')]
    apply (sq_le_sq₀ (by positivity) (hn N)).1
    rw [mul_pow, Real.sq_sqrt hN'.le]
    linarith
  · exact Eventually.of_forall fun N => (le_of_not_ge hr₀).trans (by positivity [hn N])

/-- Signed carry summation with all endpoint terms displayed. -/
theorem sum_quadraticCarry_eq_pairs (a : ℕ → ℤ) (L c : ℤ) (N : ℕ) :
    ∑ k ∈ range N, quadraticCarry a L c (k + 1) =
      binaryPairs a N - L * binaryOnes a N + 2 * (quadraticCarry a L c N + c) :=
  sum_quadraticCarry a L c N

/-- On irrational inputs, complementing the binary expansion exchanges the two greedy digits. -/
theorem binary_complement_of_irrational {x : ℝ} (hx : Irrational x) (n : ℕ) :
    binaryCoefficient (2 - x) (n + 1) = 1 ↔ wordAt 2 1 x n = 0 := by
  have he : shift 2 (2 - x) n = shift 2 (-x) n := by
    unfold shift
    norm_num only [Nat.cast_ofNat]
    rw [show (2 : ℝ) ^ n * (2 - x) = (2 : ℝ) ^ n * (-x) + ((2 ^ (n + 1) : ℤ) : ℝ) by
      push_cast
      rw [pow_succ]
      ring, Int.fract_add_intCast]
  have hn : Int.fract ((2 : ℝ) ^ (n + 1) * x) ≠ 0 := by
    intro h
    rw [Int.fract, sub_eq_zero] at h
    have ha : x = (⌊(2 : ℝ) ^ (n + 1) * x⌋ : ℤ) / ((2 ^ (n + 1) : ℤ) : ℝ) := by
      push_cast
      rw [eq_div_iff (by positivity)]
      simpa only [mul_comm x] using h
    exact ((irrational_iff_ne_rational x).mp hx _ _ (by positivity)) ha
  have hd := wordAt_neg_add (by decide : 0 < 2) x n hn
  have hv : wordAt 2 1 (2 - x) n = wordAt 2 1 (-x) n := by simp only [wordAt, he]
  rw [binaryCoefficient, hv]
  omega

theorem sqrt_two_complement (n : ℕ) :
    (2 - sqrt 2) ^ 2 - (4 : ℝ) * (2 - sqrt 2) + 2 = 0 ∧
    (binaryCoefficient (2 - sqrt 2) (n + 1) = 1 ↔ wordAt 2 1 (sqrt 2) n = 0) := by
  exact ⟨by nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)],
    binary_complement_of_irrational irrational_sqrt_two n⟩

/-- The positive golden ratio. -/
def goldenRatio : ℝ := (1 + sqrt 5) / 2

theorem golden_ratio_complement (n : ℕ) :
    (2 - goldenRatio) ^ 2 - (3 : ℝ) * (2 - goldenRatio) + 1 = 0 ∧
    (binaryCoefficient (2 - goldenRatio) (n + 1) = 1 ↔ wordAt 2 1 goldenRatio n = 0) := by
  have h₅ : Irrational (sqrt 5) := (show Nat.Prime 5 by decide).irrational_sqrt
  have hφ : Irrational goldenRatio := by
    simpa [goldenRatio] using (h₅.ratCast_add (1 : ℚ)).div_ratCast (q := 2) (by norm_num)
  exact ⟨by unfold goldenRatio; nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)],
    binary_complement_of_irrational hφ n⟩


private abbrev squareTail (a : ℕ → ℤ) (k : ℕ) : ℝ :=
  ∑' j : ℕ, (squareCoefficient a (k + j + 1) : ℝ) / 2 ^ (j + 1)

private theorem squareTail_step {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n)
    {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / 2 ^ n) y) (k : ℕ) :
    2 * squareTail a k = squareCoefficient a (k + 1) + squareTail a (k + 1) := by
  have h := (square_tail_hasSum ha hy k).sum_add_tsum_nat_add 1
  rw [sum_range_one] at h
  change (squareCoefficient a (k + 0 + 1) : ℝ) / 2 ^ (0 + 1) + _ = _ at h
  have he : (∑' i : ℕ, (squareCoefficient a (k + (i + 1) + 1) : ℝ) / 2 ^ (i + 1 + 1)) =
      squareTail a (k + 1) / 2 := by
    rw [div_eq_mul_inv, ← tsum_mul_right]
    apply tsum_congr
    intro i
    rw [show k + (i + 1) + 1 = k + 1 + i + 1 by omega, pow_succ]
    ring
  rw [he] at h
  norm_num at h
  linarith

private theorem squareTail_shift_bound {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n)
    {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / 2 ^ n) y) (k m : ℕ) :
    2 * squareTail a k ≤
      (∑ j ∈ range m, (squareCoefficient a (k + j + 1) : ℝ)) +
        2 * squareTail a (k + m) / 2 ^ m := by
  induction m generalizing k with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ', squareTail_step ha hy k]
    have hm := ih (k + 1)
    have hn : 0 ≤ ∑ j ∈ range m, (squareCoefficient a (k + (j + 1) + 1) : ℝ) := by
      apply sum_nonneg
      intro j _
      exact_mod_cast squareCoefficient_nonneg ha _
    have ht : (∑ j ∈ range m, (squareCoefficient a (k + 1 + j + 1) : ℝ)) =
        ∑ j ∈ range m, (squareCoefficient a (k + (j + 1) + 1) : ℝ) := by
      apply sum_congr rfl
      intro j _
      rw [show k + 1 + j + 1 = k + (j + 1) + 1 by omega]
    rw [ht, show k + 1 + m = k + (m + 1) by omega] at hm
    rw [pow_succ, show 2 * squareTail a (k + (m + 1)) / (2 ^ m * 2) =
      (2 * squareTail a (k + (m + 1)) / 2 ^ m) / 2 by ring]
    simp only [Nat.add_zero]
    linarith

private theorem squareCoefficient_le {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n)
    (ha' : ∀ n, a n ≤ 1) (k : ℕ) :
    squareCoefficient a k ≤ k + 1 := by
  have hh := sum_le_sum (s := antidiagonal k) fun p _ =>
    mul_le_mul (ha' p.1) (ha' p.2) (ha p.2) (by decide : (0 : ℤ) ≤ 1)
  simpa [squareCoefficient, Nat.card_antidiagonal] using hh

private theorem squareTail_linear_bound {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n)
    (ha' : ∀ n, a n ≤ 1) {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / 2 ^ n) y)
    (N : ℕ) : squareTail a N ≤ N + 3 := by
  have hg : HasSum (fun j : ℕ => (1 : ℝ) / 2 ^ (j + 1)) 1 := by
    convert hasSum_geometric_two' 1 using 1
    funext j
    rw [pow_succ]
    ring
  have hw : HasSum (fun j : ℕ => (j : ℝ) / 2 ^ (j + 1)) 1 := by
    have hm := (hasSum_coe_mul_geometric_of_norm_lt_one (r := (1 / 2 : ℝ)) (by norm_num)).mul_right
      (1 / 2 : ℝ)
    convert hm using 1
    · funext j
      rw [pow_succ, div_pow]
      ring
    · norm_num
  have hbound : HasSum (fun j : ℕ => ((N : ℝ) + 2 + j) / 2 ^ (j + 1)) (N + 3) := by
    convert (hg.mul_left ((N : ℝ) + 2)).add hw using 1
    · funext j
      ring
    · ring
  apply hasSum_le _ (square_tail_hasSum ha hy N).hasSum hbound
  intro j
  apply div_le_div_of_nonneg_right _ (by positivity)
  have hh : (squareCoefficient a (N + j + 1) : ℝ) ≤ ((N + j + 1 + 1 : ℕ) : ℝ) := by
    exact_mod_cast squareCoefficient_le ha ha' (N + j + 1)
  push_cast at hh
  linarith

private theorem canonicalCarry_le_squareTail {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {L c : ℤ} (hL : 0 ≤ L) (hquad : y ^ 2 - (L : ℝ) * y + c = 0) (k : ℕ) :
    max 0 (quadraticCarry (binaryCoefficient y) L c k : ℝ) ≤ squareTail (binaryCoefficient y) k := by
  let a := binaryCoefficient y
  have ha (n : ℕ) := (binaryCoefficient_bounds y n).1
  have hy := binaryCoefficient_hasSum hy₀ hy₁
  have hf := square_tail_hasSum ha hy k
  have hdet := quadraticTail_hasSum (a := a) rfl ha hy hquad k
  have hcombine := hf.hasSum.sub ((binaryCoefficient_shift y k).mul_left (L : ℝ))
  have he : (quadraticCarry a L c k : ℝ) = squareTail a k - (L : ℝ) * shift 2 y k := by
    apply hdet.unique
    convert hcombine using 1
    funext j
    simp only [a, Int.cast_sub, Int.cast_mul]
    ring
  apply max_le
  · exact tsum_nonneg (fun j => div_nonneg (by exact_mod_cast squareCoefficient_nonneg ha _) (by positivity))
  · rw [he]
    exact sub_le_self _ (mul_nonneg (by exact_mod_cast hL) (Int.fract_nonneg _))

/-- The exact cutoff upper bound for the positive parts of the carries.
Discarding a short right margin suppresses the final convolution tail. -/
theorem sum_positiveCarry_le_pairs {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {L c : ℤ} (hL : 0 ≤ L) (hquad : y ^ 2 - (L : ℝ) * y + c = 0)
    (K m : ℕ) :
    (∑ k ∈ range K, max 0 (quadraticCarry (binaryCoefficient y) L c k : ℝ)) ≤
      (binaryPairs (binaryCoefficient y) (K + m) : ℝ) + 2 * (K + m + 3) / 2 ^ m := by
  let a := binaryCoefficient y
  have ha (n : ℕ) := (binaryCoefficient_bounds y n).1
  have ha' (n : ℕ) := (binaryCoefficient_bounds y n).2
  have hy := binaryCoefficient_hasSum hy₀ hy₁
  have hn (k : ℕ) : 0 ≤ squareTail a k := tsum_nonneg (fun j =>
    div_nonneg (by exact_mod_cast squareCoefficient_nonneg ha _) (by positivity))
  have hf (k : ℕ) :
      ∑ j ∈ range k, squareTail a j =
        (binaryPairs a k : ℝ) + (squareTail a k - squareTail a 0) := by
    induction k with
    | zero => simp [binaryPairs]
    | succ k ih =>
      rw [sum_range_succ, ih]
      have hstep : binaryPairs a (k + 1) = binaryPairs a k + squareCoefficient a (k + 1) := by
        simp only [binaryPairs, sum_range_succ]
      rw [hstep, Int.cast_add]
      linarith [squareTail_step ha hy k]
  have hs := squareTail_shift_bound ha hy K m
  have hN := squareTail_linear_bound ha ha' hy (K + m)
  have he : (binaryPairs a (K + m) : ℝ) =
      (binaryPairs a K : ℝ) + ∑ j ∈ range m, (squareCoefficient a (K + j + 1) : ℝ) := by
    unfold binaryPairs
    rw [sum_range_add, Int.cast_add]
    simp only [Int.cast_sum]
  calc
    _ ≤ ∑ j ∈ range K, squareTail a j :=
      sum_le_sum (fun k _ => canonicalCarry_le_squareTail hy₀ hy₁ hL hquad k)
    _ = _ + (squareTail a K - squareTail a 0) := hf K
    _ ≤ _ := by
      rw [he]
      push_cast at hN
      have hb := div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hN (by norm_num : (0 : ℝ) ≤ 2))
        (by positivity : (0 : ℝ) ≤ 2 ^ m)
      linarith [hn 0, hn K]


private theorem cos_turn_reflect (t : ℝ) : phaseCos (1 - t) = phaseCos t := by
  rw [show 1 - t = -(t - 1) by ring, cos_turn_neg, cos_turn_sub_one]

private theorem cos_fifth : phaseCos (1 / 5) = (sqrt 5 - 1) / 4 := by
  let z := phaseCos (1 / 5)
  have h₁ : phaseCos (3 * (1 / 5)) = phaseCos (2 * (1 / 5)) := by
    rw [show 3 * (1 / 5 : ℝ) = 1 - 2 * (1 / 5) by ring, cos_turn_reflect]
  rw [cos_triple, cos_double] at h₁
  have hpos : 0 < z := by
    apply Real.cos_pos_of_mem_Ioo
    constructor <;> nlinarith [Real.pi_pos]
  have hlt : z < 1 := by
    have h := Real.strictAntiOn_cos (show (0 : ℝ) ∈ Set.Icc 0 Real.pi from
      ⟨le_rfl, Real.pi_pos.le⟩) (show 2 * Real.pi / 5 ∈ Set.Icc 0 Real.pi from
        ⟨by positivity, by linarith [Real.pi_pos]⟩) (show 0 < 2 * Real.pi / 5 by positivity)
    have he : z = cos (2 * Real.pi / 5) := by unfold z phaseCos; congr 1; ring
    rwa [Real.cos_zero, ← he] at h
  have he : (z - 1) * (4 * z ^ 2 + 2 * z - 1) = 0 := by
    dsimp [z]
    linear_combination h₁
  have hz : 4 * z ^ 2 + 2 * z - 1 = 0 :=
    (mul_eq_zero.mp he).resolve_left (sub_ne_zero.mpr hlt.ne)
  have hs : sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hh : (4 * z + 1) ^ 2 = sqrt 5 ^ 2 := by nlinarith
  have := (sq_eq_sq₀ (show 0 ≤ 4 * z + 1 by linarith) (Real.sqrt_nonneg 5)).mp hh
  change z = _
  linarith

private theorem cos_two_fifths : phaseCos (2 / 5) = -(sqrt 5 + 1) / 4 := by
  rw [show (2 : ℝ) / 5 = 2 * (1 / 5) by ring, cos_double, cos_fifth]
  nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)]

private theorem cos_tenth : phaseCos (1 / 10) = (sqrt 5 + 1) / 4 := by
  rw [show (1 : ℝ) / 10 = -(2 / 5 - 1 / 2) by ring, cos_turn_neg, cos_turn_half, cos_two_fifths]
  ring

private theorem cos_three_tenths : phaseCos (3 / 10) = -(sqrt 5 - 1) / 4 := by
  rw [show (3 : ℝ) / 10 = -(1 / 5 - 1 / 2) by ring, cos_turn_neg, cos_turn_half, cos_fifth]
  ring

private theorem mean_periodic_limit {f : ℕ → ℂ} {p : ℕ} (hp : p ≠ 0)
    (hper : Function.Periodic f p) (hb : ∀ n, ‖f n‖ ≤ 1) :
    Tendsto (mean f) atTop (𝓝 (mean f p)) := by
  let A := mean f p
  let g (n : ℕ) := f n - A
  have hg : Function.Periodic g p := fun n => by simp only [g, hper n]
  have h₀ : ∑ n ∈ range p, g n = 0 := by
    simp only [g, sum_sub_distrib, sum_const, card_range, nsmul_eq_mul, A, mean]
    have hp' : (p : ℂ) ≠ 0 := by exact_mod_cast hp
    field_simp
    ring
  have hperiod (m n : ℕ) : g (m * p + n) = g n := by
    induction m with
    | zero => simp
    | succ m ihm =>
      rw [Nat.succ_mul, show m * p + p + n = m * p + n + p by omega, hg, ihm]
  have hblocks (m : ℕ) : ∑ n ∈ range (m * p), g n = 0 := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Nat.succ_mul, sum_range_add, ih, zero_add]
      simpa only [hperiod] using h₀
  have hsum (N : ℕ) : ‖∑ n ∈ range N, g n‖ ≤ (p : ℝ) * (1 + ‖A‖) := by
    nth_rw 1 [← Nat.div_add_mod N p, mul_comm p (N / p)]
    rw [sum_range_add, hblocks, zero_add]
    apply (norm_sum_le _ _).trans
    apply (sum_le_sum (fun i _ => (norm_sub_le (f (N / p * p + i)) A).trans
      (add_le_add_left (hb (N / p * p + i)) _))).trans
    simp only [sum_const, card_range, nsmul_eq_mul]
    exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (Nat.mod_lt _ (Nat.pos_of_ne_zero hp)).le)
      (by positivity)
  have hg0 : Tendsto (mean g) atTop (𝓝 0) := by
    apply tendsto_zero_iff_norm_tendsto_zero.mpr
    refine squeeze_zero (fun n => norm_nonneg _) (fun n => ?_)
      (tendsto_const_div_atTop_nhds_zero_nat ((p : ℝ) * (1 + ‖A‖)))
    rw [mean, norm_div, Complex.norm_natCast]
    exact div_le_div_of_nonneg_right (hsum n) (Nat.cast_nonneg _)
  have H := (tendsto_const_nhds (x := A)).add hg0
  rw [add_zero] at H
  apply H.congr'
  filter_upwards [eventually_gt_atTop (0 : ℕ)] with N hN
  have hNc : (N : ℂ) ≠ 0 := by exact_mod_cast hN.ne'
  simp only [mean, g, sum_sub_distrib, sum_const, card_range, nsmul_eq_mul]
  field_simp
  ring

private theorem ternary_tenth_period : Function.Periodic (shift 3 (1 / 10)) 4 := by
  intro n
  unfold shift
  have h (n : ℕ) : (3 : ℝ) ^ (n + 4) * (1 / 10) =
      (3 : ℝ) ^ n * (1 / 10) + ((8 * (3 : ℤ) ^ n : ℤ) : ℝ) := by
    rw [pow_add]
    push_cast
    norm_num
    ring
  simp only [Nat.cast_ofNat, h, Int.fract_add_intCast]

private theorem ternary_tenth_phases :
    shift 3 (1 / 10) 0 = 1 / 10 ∧ shift 3 (1 / 10) 1 = 3 / 10 ∧
      shift 3 (1 / 10) 2 = 9 / 10 ∧ shift 3 (1 / 10) 3 = 7 / 10 := by
  norm_num [shift]

/-- The actual greedy ternary orbit of 1/10 omits digit one. -/
theorem ternary_tenth_avoids_one (n : ℕ) : wordAt 3 1 (1 / 10) n ≠ 1 := by
  have hmod : shift 3 (1 / 10) n = shift 3 (1 / 10) (n % 4) := by
    have h (q r : ℕ) : shift 3 (1 / 10) (r + q * 4) = shift 3 (1 / 10) r := by
      induction q with
      | zero => simp
      | succ q ih => rw [Nat.succ_mul, ← Nat.add_assoc, ternary_tenth_period (r + q * 4), ih]
    nth_rw 1 [← Nat.mod_add_div n 4]
    rw [mul_comm 4, h]
  simp only [ne_eq, digit_interval, hmod]
  rcases ternary_tenth_phases with ⟨h₀, h₁, h₂, h₃⟩
  have hm : n % 4 < 4 := Nat.mod_lt _ (by decide)
  interval_cases (n % 4) <;> norm_num [h₀, h₁, h₂, h₃]

private theorem phase_pair (t : ℝ) : phase t + phase (1 - t) = ((2 * phaseCos t : ℝ) : ℂ) := by
  rw [show 1 - t = -t + ((1 : ℤ) : ℝ) by norm_num; ring, phase_period_int, phase_neg_eq_conj]
  apply Complex.ext
  · simp only [Complex.add_re, Complex.conj_re, Complex.ofReal_re, phase_re, two_mul]
  · simp only [Complex.add_im, Complex.conj_im, Complex.ofReal_im, add_neg_cancel]

/-- The exact two moments of the period-four avoiding orbit, along all prefix lengths. -/
theorem ternary_tenth_fourier :
    Tendsto (digitFourier 3 (1 / 10) 1) atTop (𝓝 (1 / 4)) ∧
    Tendsto (digitFourier 3 (1 / 10) 2) atTop (𝓝 (-1 / 4)) := by
  rcases ternary_tenth_phases with ⟨h₀, h₁, h₂, h₃⟩
  have hper (h : ℤ) : Function.Periodic (fun n => phase (h * shift 3 (1 / 10) n)) 4 :=
    fun n => congrArg (fun t : ℝ => phase (h * t)) (ternary_tenth_period n)
  have hf (h : ℤ) := mean_periodic_limit (by decide : 4 ≠ 0) (hper h) (fun n => (norm_phase _).le)
  have hF₁ : digitFourier 3 (1 / 10) 1 4 = 1 / 4 := by
    unfold digitFourier mean
    simp only [sum_range_succ, sum_range_zero, zero_add, h₀, h₁, h₂, h₃, Int.cast_one, one_mul]
    rw [show (9 : ℝ) / 10 = 1 - 1 / 10 by ring, show (7 : ℝ) / 10 = 1 - 3 / 10 by ring]
    rw [show phase (1 / 10) + phase (3 / 10) + phase (1 - 1 / 10) + phase (1 - 3 / 10) =
      (phase (1 / 10) + phase (1 - 1 / 10)) + (phase (3 / 10) + phase (1 - 3 / 10)) by ring]
    simp only [phase_pair, cos_tenth, cos_three_tenths]
    push_cast
    ring
  have hF₂ : digitFourier 3 (1 / 10) 2 4 = -1 / 4 := by
    unfold digitFourier mean
    simp only [sum_range_succ, sum_range_zero, zero_add, h₀, h₁, h₂, h₃, Int.cast_ofNat]
    rw [show (2 : ℝ) * (1 / 10) = 1 / 5 by ring,
      show (2 : ℝ) * (3 / 10) = 1 - 2 / 5 by ring,
      show (2 : ℝ) * (9 / 10) = (1 - 1 / 5) + ((1 : ℤ) : ℝ) by norm_num,
      show (2 : ℝ) * (7 / 10) = 2 / 5 + ((1 : ℤ) : ℝ) by norm_num, phase_period_int, phase_period_int]
    rw [show phase (1 / 5) + phase (1 - 2 / 5) + phase (1 - 1 / 5) + phase (2 / 5) =
      (phase (1 / 5) + phase (1 - 1 / 5)) + (phase (2 / 5) + phase (1 - 2 / 5)) by ring]
    simp only [phase_pair, cos_fifth, cos_two_fifths]
    push_cast
    ring
  have hf₁ := hf 1
  have hf₂ := hf 2
  change Tendsto (digitFourier 3 (1 / 10) 1) _ (𝓝 (digitFourier 3 (1 / 10) 1 4)) at hf₁
  change Tendsto (digitFourier 3 (1 / 10) 2) _ (𝓝 (digitFourier 3 (1 / 10) 2 4)) at hf₂
  rw [hF₁] at hf₁
  rw [hF₂] at hf₂
  exact ⟨hf₁, hf₂⟩


/-- The base-four finite invariant witness, using 1 for the symbolic constant-three orbit. -/
def quaternaryAvoidingAverage (f : ℝ → ℂ) : ℂ :=
  (((2 * sqrt 5 - 4) / 3 : ℝ) : ℂ) * (f (1 / 3) + f 1) +
  (((4 * sqrt 5 - 5) / 15 : ℝ) : ℂ) * f (2 / 3) +
  ((4 - 8 * sqrt 5 / 5 : ℝ) : ℂ) * ((f (7 / 15) + f (13 / 15)) / 2)

theorem quaternaryAvoidingAverage_weights :
    0 < (2 * sqrt 5 - 4) / 3 ∧ 0 < (4 * sqrt 5 - 5) / 15 ∧
    0 < 4 - 8 * sqrt 5 / 5 ∧ quaternaryAvoidingAverage (fun _ => 1) = 1 := by
  have hs : sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hp := Real.sqrt_nonneg 5
  refine ⟨by nlinarith, by nlinarith, by nlinarith, ?_⟩
  unfold quaternaryAvoidingAverage
  push_cast
  ring

theorem quaternaryAvoidingAverage_invariant (f : ℝ → ℂ) (h : Function.Periodic f 1) :
    quaternaryAvoidingAverage (fun t => f (4 * t)) = quaternaryAvoidingAverage f := by
  dsimp only [quaternaryAvoidingAverage]
  rw [show (4 : ℝ) * (1 / 3) = 1 / 3 + 1 by ring,
    show (4 : ℝ) * 1 = 1 + 1 + 1 + 1 by ring,
    show (4 : ℝ) * (2 / 3) = 2 / 3 + 1 + 1 by ring,
    show (4 : ℝ) * (7 / 15) = 13 / 15 + 1 by ring,
    show (4 : ℝ) * (13 / 15) = 7 / 15 + 1 + 1 + 1 by ring]
  rw [h, h, h, h, h, h, h, h, h, h]
  ring

private theorem phase_half_value : phase (1 / 2) = -1 := by
  apply Complex.ext
  · rw [phase_re]
    unfold phaseCos
    rw [show 2 * Real.pi * (1 / 2) = Real.pi by ring, Real.cos_pi]
    simp
  · rw [phase_im]
    unfold phaseSin
    rw [show 2 * Real.pi * (1 / 2) = Real.pi by ring, Real.sin_pi]
    simp

private theorem phase_one_value : phase 1 = 1 := by
  have h := phase_period_int 0 1
  simp [phase] at h ⊢

theorem quaternaryAvoidingAverage_centered (h : Fin 3) :
    quaternaryAvoidingAverage (fun t => phase (((h.val + 1 : ℕ) : ℝ) * (t - 1 / 6))) =
      ((-(sqrt 5 - 2) : ℝ) : ℂ) := by
  have hs : ((sqrt 5 : ℝ) : ℂ) ^ 2 = 5 := by
    exact_mod_cast (Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5))
  have hcos : phaseCos (1 / 6) = 1 / 2 := by
    unfold phaseCos
    rw [show 2 * Real.pi * (1 / 6) = Real.pi / 3 by ring, Real.cos_pi_div_three]
  have hcos' : phaseCos (1 / 3) = -(1 / 2) := by
    rw [show (1 : ℝ) / 3 = -(1 / 6 - 1 / 2) by ring, cos_turn_neg, cos_turn_half, hcos]
  fin_cases h
  · have he₁ : phase (1 / 6) + phase (5 / 6) = 1 := by
      rw [show (5 : ℝ) / 6 = 1 - 1 / 6 by ring, phase_pair, hcos]
      norm_num
    have he₂ : phase (3 / 10) + phase (7 / 10) = ((-(sqrt 5 - 1) / 2 : ℝ) : ℂ) := by
      rw [show (7 : ℝ) / 10 = 1 - 3 / 10 by ring, phase_pair, cos_three_tenths]
      push_cast
      ring
    have he : quaternaryAvoidingAverage (fun t => phase (1 * (t - 1 / 6))) =
        (((2 * sqrt 5 - 4) / 3 : ℝ) : ℂ) * (phase (1 / 6) + phase (5 / 6)) +
        (((4 * sqrt 5 - 5) / 15 : ℝ) : ℂ) * phase (1 / 2) +
        ((4 - 8 * sqrt 5 / 5 : ℝ) : ℂ) * ((phase (3 / 10) + phase (7 / 10)) / 2) := by
      unfold quaternaryAvoidingAverage
      congr 1 <;> ring_nf
    norm_num only [Fin.val_mk, Nat.zero_add, Nat.cast_one]
    rw [he, he₁, he₂, phase_half_value]
    push_cast
    linear_combination (2 / 5 : ℂ) * hs
  · have he₁ : phase (1 / 3) + phase (5 / 3) = -1 := by
      rw [show (5 : ℝ) / 3 = (1 - 1 / 3) + ((1 : ℤ) : ℝ) by norm_num,
        phase_period_int, phase_pair, hcos']
      norm_num
    have he₂ : phase (3 / 5) + phase (7 / 5) = ((-(sqrt 5 + 1) / 2 : ℝ) : ℂ) := by
      rw [show (7 : ℝ) / 5 = 2 / 5 + ((1 : ℤ) : ℝ) by norm_num, phase_period_int,
        show (3 : ℝ) / 5 = 1 - 2 / 5 by ring, add_comm, phase_pair, cos_two_fifths]
      push_cast
      ring
    have he : quaternaryAvoidingAverage (fun t => phase (2 * (t - 1 / 6))) =
        (((2 * sqrt 5 - 4) / 3 : ℝ) : ℂ) * (phase (1 / 3) + phase (5 / 3)) +
        (((4 * sqrt 5 - 5) / 15 : ℝ) : ℂ) * phase 1 +
        ((4 - 8 * sqrt 5 / 5 : ℝ) : ℂ) * ((phase (3 / 5) + phase (7 / 5)) / 2) := by
      unfold quaternaryAvoidingAverage
      congr 1 <;> ring_nf
    norm_num only [Fin.val_mk, Nat.reduceAdd, Nat.cast_ofNat]
    rw [he, he₁, he₂, phase_one_value]
    push_cast
    linear_combination (2 / 5 : ℂ) * hs
  · have he₁ : phase (5 / 2) = -1 := by
      rw [show (5 : ℝ) / 2 = 1 / 2 + ((2 : ℤ) : ℝ) by norm_num, phase_period_int, phase_half_value]
    have he₂ : phase (9 / 10) + phase (21 / 10) = (((sqrt 5 + 1) / 2 : ℝ) : ℂ) := by
      rw [show (21 : ℝ) / 10 = 1 / 10 + ((2 : ℤ) : ℝ) by norm_num, phase_period_int,
        show (9 : ℝ) / 10 = 1 - 1 / 10 by ring, add_comm, phase_pair, cos_tenth]
      push_cast
      ring
    have he : quaternaryAvoidingAverage (fun t => phase (3 * (t - 1 / 6))) =
        (((2 * sqrt 5 - 4) / 3 : ℝ) : ℂ) * (phase (1 / 2) + phase (5 / 2)) +
        (((4 * sqrt 5 - 5) / 15 : ℝ) : ℂ) * phase (3 / 2) +
        ((4 - 8 * sqrt 5 / 5 : ℝ) : ℂ) * ((phase (9 / 10) + phase (21 / 10)) / 2) := by
      unfold quaternaryAvoidingAverage
      congr 1 <;> ring_nf
    norm_num only [Fin.val_mk, Nat.reduceAdd, Nat.cast_ofNat]
    rw [he, he₁, he₂, show (3 : ℝ) / 2 = 1 / 2 + ((1 : ℤ) : ℝ) by norm_num,
      phase_period_int, phase_half_value]
    push_cast
    linear_combination (-2 / 5 : ℂ) * hs


theorem quaternaryAvoidingAverage_fourier_norm (h : Fin 3) :
    ‖quaternaryAvoidingAverage (fun t => phase (((h.val + 1 : ℕ) : ℝ) * t))‖ = sqrt 5 - 2 := by
  have he (t : ℝ) : ((h.val + 1 : ℕ) : ℝ) * t =
      ((h.val + 1 : ℕ) : ℝ) * (t - 1 / 6) + ((h.val + 1 : ℕ) : ℝ) * (1 / 6) := by ring
  have hfact (a : ℂ) (f : ℝ → ℂ) :
      quaternaryAvoidingAverage (fun t => f t * a) = quaternaryAvoidingAverage f * a := by
    unfold quaternaryAvoidingAverage
    ring
  have hh : (fun t : ℝ => phase (((h.val + 1 : ℕ) : ℝ) * t)) =
      fun t => phase (((h.val + 1 : ℕ) : ℝ) * (t - 1 / 6)) *
        phase (((h.val + 1 : ℕ) : ℝ) * (1 / 6)) := by
    funext t
    rw [← phase_add, ← he]
  rw [hh, hfact, quaternaryAvoidingAverage_centered, norm_mul, norm_phase, mul_one, Complex.norm_real,
    Real.norm_eq_abs, abs_neg, abs_of_nonneg]
  nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5), Real.sqrt_nonneg 5]

theorem quaternaryAvoidingAverage_supported {f : ℝ → ℂ}
    (hf : ∀ t ∈ Set.Icc (1 / 3) 1, f t = 0) : quaternaryAvoidingAverage f = 0 := by
  unfold quaternaryAvoidingAverage
  rw [hf (1 / 3) (by norm_num), hf 1 (by norm_num), hf (2 / 3) (by norm_num),
    hf (7 / 15) (by norm_num), hf (13 / 15) (by norm_num)]
  ring

/-- Splitting off the diagonal leaves exactly twice the sum of one orientation. -/
theorem squareCoefficient_diagonal (a : ℕ → ℤ) (k : ℕ) :
    squareCoefficient a k =
      2 * (∑ p ∈ (antidiagonal k).filter (fun p => p.1 < p.2), a p.1 * a p.2) +
      if 2 ∣ k then a (k / 2) ^ 2 else 0 := by
  let d := antidiagonal k
  let w := pairWeight a
  have hsplit : (∑ p ∈ d, w p) =
      (∑ p ∈ d.filter (fun p => p.1 < p.2), w p) +
        (∑ p ∈ d.filter (fun p => p.2 < p.1), w p) +
          ∑ p ∈ d.filter (fun p => p.1 = p.2), w p := by
    have ht₁ : (d.filter (fun p => ¬ p.1 < p.2)).filter (fun p => p.2 < p.1) =
        d.filter (fun p => p.2 < p.1) := by
      ext p
      by_cases hp : p ∈ d
      · simp [hp]
        omega
      · simp [hp]
    have ht₂ : (d.filter (fun p => ¬ p.1 < p.2)).filter (fun p => ¬ p.2 < p.1) =
        d.filter (fun p => p.1 = p.2) := by
      ext p
      by_cases hp : p ∈ d
      · simp [hp]
        omega
      · simp [hp]
    rw [← sum_filter_add_sum_filter_not (s := d) (p := fun p => p.1 < p.2),
      ← sum_filter_add_sum_filter_not (s := d.filter (fun p => ¬ p.1 < p.2))
        (p := fun p => p.2 < p.1), ht₁, ht₂, add_assoc]
  have hswap : (∑ p ∈ d.filter (fun p => p.2 < p.1), w p) =
      ∑ p ∈ d.filter (fun p => p.1 < p.2), w p := by
    refine sum_bij (fun p _ => p.swap) ?_ ?_ ?_ ?_
    · intro p hp
      simp only [d, mem_filter, mem_antidiagonal, Prod.fst_swap, Prod.snd_swap] at hp ⊢
      omega
    · intro u _ v _ h
      exact Prod.swap_injective h
    · intro p hp
      refine ⟨p.swap, ?_, by simp⟩
      simp only [d, mem_filter, mem_antidiagonal, Prod.fst_swap, Prod.snd_swap] at hp ⊢
      omega
    · intro p _
      exact mul_comm _ _
  have hdiag : (∑ p ∈ d.filter (fun p => p.1 = p.2), w p) =
      if 2 ∣ k then a (k / 2) ^ 2 else 0 := by
    split_ifs with hk
    · have he : d.filter (fun p => p.1 = p.2) = {(k / 2, k / 2)} := by
        ext p
        simp only [d, mem_filter, mem_antidiagonal, mem_singleton]
        rcases p with ⟨i, j⟩
        simp only [Prod.mk.injEq]
        omega
      rw [he, sum_singleton]
      simp [w, pairWeight, pow_two]
    · have he : d.filter (fun p => p.1 = p.2) = ∅ := by
        ext p
        simp only [d, mem_filter, mem_antidiagonal, notMem_empty, iff_false]
        rintro ⟨hm, hup⟩
        apply hk
        exact ⟨p.1, by omega⟩
      rw [he, sum_empty]
  change (∑ p ∈ d, w p) = 2 * (∑ p ∈ d.filter (fun p => p.1 < p.2), w p) + _
  rw [hsplit, hswap, hdiag, two_mul]

/-- The diagonal is the only possible odd contribution to a square coefficient. -/
theorem squareCoefficient_even_of_no_diagonal {a : ℕ → ℤ} {k : ℕ}
    (h : ¬ 2 ∣ k ∨ a (k / 2) = 0) : Even (squareCoefficient a k) := by
  rw [squareCoefficient_diagonal]
  rcases h with h | h
  · simp [h]
  · simp [h]

/-- The exact gap-witness form of the external dyadic approximation input. -/
def RidoutGap (y : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ D : ℕ, ∀ d : ℕ, D ≤ d →
    ∃ i : ℕ, binaryCoefficient y i = 1 ∧ i + 4 ≤ d ∧ (1 - ε) * d ≤ i

/-- Each sufficiently long zero gap has a carry-positive initial segment of relative length
at least 1-ε, conditional on the dyadic gap input. -/
theorem quadraticCarry_gap_of_Ridout {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {L c : ℤ} (hL₀ : 0 ≤ L) (hL₁ : L ≤ 7)
    (hquad : y ^ 2 - (L : ℝ) * y + c = 0) (hRidout : RidoutGap y)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ D : ℕ, ∀ p d : ℕ, D ≤ d → binaryCoefficient y p = 1 →
      (∀ j, p < j → j < p + d → binaryCoefficient y j = 0) →
      ∃ i : ℕ, (1 - ε) * d ≤ i ∧ i ≤ d ∧
        ∀ k, p ≤ k → k < p + i → 1 ≤ quadraticCarry (binaryCoefficient y) L c k := by
  obtain ⟨D, hD⟩ := hRidout ε hε
  refine ⟨D, fun p d hd hp hgap => ?_⟩
  obtain ⟨i, hi, hib, hil⟩ := hD d hd
  exact ⟨i, hil, by omega, fun k hk hk' =>
    quadraticCarry_positive_of_gap hy₀ hy₁ hL₀ hL₁ hquad hp hi hgap (by omega) hk hk'⟩


private def onesThrough (a : ℕ → ℤ) (N : ℕ) : Finset ℕ :=
  (range (N + 1)).filter fun i => a i = 1

private theorem mem_onesThrough (a : ℕ → ℤ) (N i : ℕ) :
    i ∈ onesThrough a N ↔ i ≤ N ∧ a i = 1 := by
  simp [onesThrough]

private theorem binaryOnes_eq_card {a : ℕ → ℤ} (h₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (N : ℕ) :
    binaryOnes a N = (onesThrough a N).card := by
  have he (i : ℕ) : (if a i = 1 then (1 : ℤ) else 0) = a i := by
    have := ha i
    split <;> omega
  unfold onesThrough
  rw [card_filter]
  push_cast
  simp_rw [he, sum_range_succ', h₀, add_zero, binaryOnes]

private theorem pair_rows {a : ℕ → ℤ} (h₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (N : ℕ) :
    binaryPairs a N = ∑ i ∈ onesThrough a N, binaryOnes a (N - i) := by
  let f (p : ℕ × ℕ) := a p.1 * a p.2
  rw [binaryPairs_eq_triangle h₀]
  change ∑ p ∈ pairsInTriangle N, f p = _
  have hs := sum_fiberwise_of_maps_to (s := pairsInTriangle N) (t := range (N + 1))
    (g := Prod.fst) (fun p hp => mem_range.mpr (by have := (pair_triangle_mem p N).mp hp; omega)) f
  rw [← hs]
  unfold onesThrough
  rw [sum_filter]
  apply sum_congr rfl
  intro i hi
  have hi' : i ≤ N := by simpa using mem_range.mp hi
  have he :
      (∑ p ∈ (pairsInTriangle N).filter (fun p => p.1 = i), f p) =
        ∑ j ∈ range (N - i + 1), a i * a j := by
    refine sum_bij (fun p _ => p.2) ?_ ?_ ?_ ?_
    · intro p hp
      simp only [mem_filter, pair_triangle_mem] at hp
      exact mem_range.mpr (by omega)
    · intro p hp q hq hpq
      simp only [mem_filter] at hp hq
      exact Prod.ext (hp.2.trans hq.2.symm) hpq
    · intro j hj
      refine ⟨(i,j), ?_, rfl⟩
      simp only [mem_filter, pair_triangle_mem, and_true]
      have := mem_range.mp hj
      omega
    · intro p hp
      simp only [mem_filter] at hp
      simp only [f, hp.2]
  rw [he, ← mul_sum, sum_range_succ', h₀, add_zero, ← binaryOnes]
  have hap := ha i
  by_cases e : a i = 1
  · simp [e]
  · have hzero : a i = 0 := by omega
    simp [hzero]

private theorem semicircle_quarter_integral :
    ∫ t in (0 : ℝ)..1, sqrt (1 - t ^ 2) = Real.pi / 4 := by
  let f (x : ℝ) := sqrt (1 - x ^ 2)
  have hf : Continuous f := by dsimp [f]; fun_prop
  have h := intervalIntegral.integral_add_adjacent_intervals
    (hf.intervalIntegrable (μ := MeasureTheory.volume) (-1) 0) (hf.intervalIntegrable (μ := MeasureTheory.volume) 0 1)
  have he : (∫ x in (-1 : ℝ)..0, f x) = ∫ x in (0 : ℝ)..1, f x := by
    have hneg : (fun x : ℝ => f (-x)) = f := funext fun x => by simp [f]
    have ht := intervalIntegral.integral_comp_neg f (a := 0) (b := 1)
    simpa only [hneg, neg_zero] using ht.symm
  rw [he] at h
  change _ = (∫ t in (-1 : ℝ)..1, sqrt (1 - t ^ 2)) at h
  rw [integral_sqrt_one_sub_sq] at h
  change (∫ t in (0 : ℝ)..1, f t) = _
  linarith

private theorem quarter_circle_sum_le {R : ℝ} (hR : 0 < R) {m : ℕ}
    (hm : (m : ℝ) ≤ R) :
    (∑ i ∈ range m, sqrt (R ^ 2 - ((i : ℝ) + 1) ^ 2)) ≤ Real.pi / 4 * R ^ 2 := by
  let f (x : ℝ) := sqrt (R ^ 2 - x ^ 2)
  have hf : Continuous f := by dsimp [f]; fun_prop
  have hl (i : ℕ) (hi : i ∈ range m) :
      f ((i : ℝ) + 1) ≤ ∫ x in (i : ℝ)..((i : ℝ) + 1), f x := by
    have h := intervalIntegral.integral_mono_on (a := (i : ℝ)) (b := (i : ℝ) + 1)
      (f := fun _ => f ((i : ℝ) + 1)) (g := f) (by linarith) (continuous_const.intervalIntegrable (μ := MeasureTheory.volume) ..)
      (hf.intervalIntegrable (μ := MeasureTheory.volume) ..) fun x hx => Real.sqrt_le_sqrt (by
        have h₁ : 0 ≤ x := (Nat.cast_nonneg i).trans hx.1
        have h₂ := (sq_le_sq₀ h₁ (by positivity : 0 ≤ (i : ℝ) + 1)).2 hx.2
        linarith)
    simpa using h
  have hsum : (∑ i ∈ range m, ∫ x in (i : ℝ)..((i : ℝ) + 1), f x) = ∫ x in (0 : ℝ)..m, f x := by
    simpa only [Nat.cast_succ, Nat.cast_zero] using
      (intervalIntegral.sum_integral_adjacent_intervals (a := fun n => (n : ℝ)) (n := m)
        (fun _ _ => hf.intervalIntegrable (μ := MeasureTheory.volume) ..))
  have hmono : (∫ x in (0 : ℝ)..m, f x) ≤ ∫ x in (0 : ℝ)..R, f x := by
    have hnon : 0 ≤ ∫ x in (m : ℝ)..R, f x :=
      intervalIntegral.integral_nonneg hm (fun _ _ => Real.sqrt_nonneg _)
    have h := intervalIntegral.integral_add_adjacent_intervals
      (hf.intervalIntegrable (μ := MeasureTheory.volume) 0 m) (hf.intervalIntegrable (μ := MeasureTheory.volume) m R)
    linarith
  have hscale (u : ℝ) : f (u * R) = R * sqrt (1 - u ^ 2) := by
    dsimp [f]
    rw [show R ^ 2 - (u * R) ^ 2 = R ^ 2 * (1 - u ^ 2) by ring,
      Real.sqrt_mul (sq_nonneg R), Real.sqrt_sq hR.le]
  have hval : (∫ x in (0 : ℝ)..R, f x) = Real.pi / 4 * R ^ 2 := by
    have h := intervalIntegral.mul_integral_comp_mul_right (f := f) (a := 0) (b := 1) (c := R)
    simp only [zero_mul, one_mul, hscale, intervalIntegral.integral_const_mul,
      semicircle_quarter_integral] at h
    rw [← h]
    ring
  change (∑ i ∈ range m, f ((i : ℝ) + 1)) ≤ _
  exact (sum_le_sum hl).trans (by rw [hsum, ← hval]; exact hmono)

/-- A uniform square-root envelope for one counts bounds the ordered convolution
by a quarter-disk area. -/
theorem binaryPairs_pi_over_four {a : ℕ → ℤ} (h₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) {ρ : ℝ} (hρ : 0 < ρ)
    (henv : ∀ N : ℕ, (binaryOnes a N : ℝ) ≤ ρ * sqrt N) (N : ℕ) :
    (binaryPairs a N : ℝ) ≤ Real.pi / 4 * ρ ^ 2 * N := by
  by_cases hN : N = 0
  · simp [hN, binaryPairs]
  let A := onesThrough a N
  let e := A.orderEmbOfFin rfl
  let R := ρ * sqrt N
  have hR : 0 < R := mul_pos hρ (Real.sqrt_pos.2 (Nat.cast_pos.mpr (Nat.pos_of_ne_zero hN)))
  have hR₂ : R ^ 2 = ρ ^ 2 * (N : ℝ) := by
    dsimp [R]
    rw [mul_pow, Real.sq_sqrt (Nat.cast_nonneg _)]
  have hm : (A.card : ℝ) ≤ R := by
    simpa [binaryOnes_eq_card h₀ ha] using henv N
  have hrank (i : Fin A.card) : i.val + 1 ≤ (onesThrough a (e i)).card := by
    have hi : i.val + 1 ≤ A.card := by omega
    let φ (j : Fin (i.val + 1)) := e (Fin.castLE hi j)
    have hmap (j : Fin (i.val + 1)) : φ j ∈ onesThrough a (e i) := by
      apply (mem_onesThrough ..).2
      refine ⟨e.monotone (show Fin.castLE hi j ≤ i from by
        change j.val ≤ i.val
        omega), ?_⟩
      exact ((mem_onesThrough ..).1 (A.orderEmbOfFin_mem rfl (Fin.castLE hi j))).2
    have hinj : Function.Injective φ := fun j k hjk => Fin.castLE_injective hi (e.injective hjk)
    simpa using card_le_card_of_injOn (s := (univ : Finset (Fin (i.val + 1)))) φ
      (fun j _ => hmap j) hinj.injOn
  have hbnd (i : Fin A.card) : (binaryOnes a (N - e i) : ℝ) ≤
      sqrt (R ^ 2 - ((i.val : ℝ) + 1) ^ 2) := by
    have hiN : e i ≤ N := ((mem_onesThrough ..).1 (A.orderEmbOfFin_mem rfl i)).1
    have hr : ((i.val : ℝ) + 1) ≤ ρ * sqrt (e i : ℕ) := by
      apply le_trans _ (henv (e i))
      rw [binaryOnes_eq_card h₀ ha]
      exact_mod_cast hrank i
    have hsq := (sq_le_sq₀ (by positivity : 0 ≤ (i.val : ℝ) + 1) (by positivity)).2 hr
    rw [mul_pow, Real.sq_sqrt (Nat.cast_nonneg _)] at hsq
    refine (henv _).trans ?_
    rw [← Real.sqrt_sq hρ.le, ← Real.sqrt_mul (sq_nonneg ρ)] 
    apply Real.sqrt_le_sqrt
    rw [hR₂, Nat.cast_sub hiN]
    nlinarith
  rw [pair_rows h₀ ha, Int.cast_sum]
  have hA : A = univ.map e.toEmbedding := (A.map_orderEmbOfFin_univ rfl).symm
  change (∑ i ∈ A, (binaryOnes a (N - i) : ℝ)) ≤ _
  rw [hA, sum_map]
  apply (sum_le_sum (fun i _ => hbnd i)).trans
  rw [Fin.sum_univ_eq_sum_range (fun i => sqrt (R ^ 2 - ((i : ℝ) + 1) ^ 2)), mul_assoc, ← hR₂]
  exact quarter_circle_sum_le hR hm


private theorem binaryOnes_as_sum {a : ℕ → ℤ} (h₀ : a 0 = 0) (N : ℕ) :
    (∑ i ∈ range (N + 1), a i) = binaryOnes a N := by
  rw [sum_range_succ', h₀, add_zero, binaryOnes]

private theorem truncate_pairs {a : ℕ → ℤ} (h₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (K N : ℕ) :
    binaryPairs a N ≤ binaryPairs (fun i => if i < K then 0 else a i) N + 2 * K * binaryOnes a N := by
  let b (i : ℕ) := if i < K then 0 else a i
  let r (i : ℕ) := a i - b i
  have hb₀ : b 0 = 0 := by simp [b, h₀]
  have hb (i : ℕ) : 0 ≤ b i ∧ b i ≤ a i := by
    unfold b
    split <;> simp [(ha i).1]
  have hr (i : ℕ) : 0 ≤ r i := sub_nonneg.mpr (hb i).2
  have he (p : ℕ × ℕ) : a p.1 * a p.2 ≤ b p.1 * b p.2 + r p.1 * a p.2 + a p.1 * r p.2 := by
    have hh := mul_le_mul_of_nonneg_right (hb p.1).2 (hr p.2)
    dsimp only [r] at *
    linarith
  have hmono (f g : ℕ → ℤ) (hf : ∀ n, 0 ≤ f n) (hg : ∀ n, 0 ≤ g n) :
      (∑ p ∈ pairsInTriangle N, f p.1 * g p.2) ≤
        (∑ i ∈ range (N + 1), f i) * ∑ j ∈ range (N + 1), g j := by
    rw [sum_mul_sum, ← sum_product (f := fun p : ℕ × ℕ => f p.1 * g p.2)]
    exact sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun p _ _ => mul_nonneg (hf p.1) (hg p.2)
  have hrK : (∑ i ∈ range (N + 1), r i) ≤ (K : ℤ) := by
    have hsum : (∑ i ∈ range (N + 1), r i) =
      ∑ i ∈ (range (N + 1)).filter (· < K), a i := by
      rw [sum_filter]
      apply sum_congr rfl
      intro i _
      by_cases hi : i < K <;> simp [r, b, hi]
    rw [hsum]
    apply le_trans (sum_le_sum_of_subset_of_nonneg (t := range K) (fun i hi => by
      exact mem_range.mpr ((mem_filter.mp hi).2)) (fun i _ _ => (ha i).1))
    simpa using (sum_le_sum (s := range K) fun i _ => (ha i).2)
  have hS : 0 ≤ binaryOnes a N := by
    rw [← binaryOnes_as_sum h₀]
    exact sum_nonneg fun i _ => (ha i).1
  have h₁ := hmono r a hr (fun n => (ha n).1)
  have h₂ := hmono a r (fun n => (ha n).1) hr
  rw [binaryOnes_as_sum h₀] at h₁ h₂
  have h₃ := mul_le_mul_of_nonneg_right hrK hS
  have h₄ := mul_le_mul_of_nonneg_left hrK hS
  have hsum := sum_le_sum (s := pairsInTriangle N) fun p _ => he p
  rw [sum_add_distrib, sum_add_distrib, ← binaryPairs_eq_triangle h₀, ← binaryPairs_eq_triangle hb₀] at hsum
  change binaryPairs a N ≤ binaryPairs b N + 2 * K * binaryOnes a N
  nlinarith

/-- Every coefficient below √(8/π) is attained on arbitrarily long prefixes,
provided the normalized ordered-pair counts have lower limit at least two. -/
theorem binaryOnes_sqrt_eight_pi_of_pairs {a : ℕ → ℤ} (h₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1)
    (hpair : ∀ ε : ℝ, 0 < ε → ∀ᶠ N in atTop, (2 - ε) * N ≤ (binaryPairs a N : ℝ))
    {r : ℝ} (hr : r < sqrt (8 / Real.pi)) :
    ∃ᶠ N in atTop, r ≤ (binaryOnes a N : ℝ) / sqrt N := by
  have hn (N : ℕ) : (0 : ℝ) ≤ binaryOnes a N := by
    rw [binaryOnes_eq_card h₀ ha]
    positivity
  by_cases hr₀ : 0 < r
  · by_contra! he
    obtain ⟨K, hK⟩ := eventually_atTop.mp he
    have hS (N : ℕ) (hN : K ≤ N) : (binaryOnes a N : ℝ) ≤ r * sqrt N := by
      by_cases hn₀ : N = 0
      · simp [hn₀, binaryOnes]
      exact (div_lt_iff₀ (Real.sqrt_pos.2 (Nat.cast_pos.mpr (Nat.pos_of_ne_zero hn₀)))).1
        (hK N hN) |>.le
    let b (i : ℕ) := if i < K then 0 else a i
    have hb₀ : b 0 = 0 := by simp [b, h₀]
    have hb (i : ℕ) : 0 ≤ b i ∧ b i ≤ a i := by unfold b; split <;> simp [(ha i).1]
    have hb' (i : ℕ) : 0 ≤ b i ∧ b i ≤ 1 := ⟨(hb i).1, (hb i).2.trans (ha i).2⟩
    have hSb (N : ℕ) : (binaryOnes b N : ℝ) ≤ r * sqrt N := by
      by_cases hNK : K ≤ N
      · apply le_trans _ (hS N hNK)
        exact_mod_cast (sum_le_sum (fun i _ => (hb (i + 1)).2) : binaryOnes b N ≤ binaryOnes a N)
      · have hz : binaryOnes b N = 0 := by
          apply sum_eq_zero
          intro i hi
          exact ite_eq_left (by have := mem_range.mp hi; omega)
        rw [hz, Int.cast_zero]
        positivity
    have hrate : Real.pi / 4 * r ^ 2 < 2 := by
      have hh := (sq_lt_sq₀ hr₀.le (Real.sqrt_nonneg _)).2 hr
      rw [Real.sq_sqrt (by positivity)] at hh
      have hh' := (lt_div_iff₀ Real.pi_pos).1 hh
      nlinarith
    let δ := (2 - Real.pi / 4 * r ^ 2) / 2
    have hδ : 0 < δ := by dsimp [δ]; linarith
    have ht : Tendsto (fun N : ℕ => (2 * (K : ℝ) * r) / sqrt N) atTop (𝓝 0) := by
      exact (Real.tendsto_sqrt_atTop.comp tendsto_natCast_atTop_atTop).const_div_atTop _
    obtain ⟨N, hN, hN₀, htail⟩ :=
      ((hpair δ hδ).and ((eventually_gt_atTop (max K 0)).and (ht.eventually_lt_const hδ))).exists
    have hNpos : (0 : ℝ) < N := Nat.cast_pos.mpr (by omega)
    have hp := binaryPairs_pi_over_four hb₀ hb' hr₀ hSb N
    have htr : (binaryPairs a N : ℝ) ≤ (binaryPairs b N : ℝ) + 2 * K * binaryOnes a N := by
      exact_mod_cast truncate_pairs h₀ ha K N
    have hs := mul_le_mul_of_nonneg_left (hS N (by omega)) (show (0 : ℝ) ≤ 2 * K by positivity)
    have ht' := (div_lt_iff₀ (Real.sqrt_pos.2 hNpos)).1 htail
    have hmul := mul_lt_mul_of_pos_right ht' (Real.sqrt_pos.2 hNpos)
    have hsq : sqrt (N : ℝ) * sqrt (N : ℝ) = N := Real.mul_self_sqrt hNpos.le
    have hh : 2 * (K : ℝ) * r * sqrt N < δ * N := by
      rw [mul_assoc δ, hsq] at hmul
      exact hmul
    dsimp [δ] at hN hh
    nlinarith
  · exact (Eventually.of_forall fun N => (le_of_not_gt hr₀).trans
      (div_nonneg (hn N) (Real.sqrt_nonneg _))).frequently


/-- A failed cut is a cut whose integer carry is nonpositive. -/
def failedCarry (a : ℕ → ℤ) (L c : ℤ) (k : ℕ) : ℝ :=
  if 0 < quadraticCarry a L c k then 0 else 1

private theorem failedCarry_bounds (a : ℕ → ℤ) (L c : ℤ) (k : ℕ) :
    0 ≤ failedCarry a L c k ∧ failedCarry a L c k ≤ 1 := by
  unfold failedCarry
  split <;> norm_num

/-- Long gaps are covered by witnesses, and short gaps cost at most D cuts per one. -/
theorem failedCarry_coverage {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {L c : ℤ} (hL₀ : 0 ≤ L) (hL₁ : L ≤ 7)
    (hquad : y ^ 2 - (L : ℝ) * y + c = 0) (hRidout : RidoutGap y)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ D : ℕ, ∀ p N : ℕ, binaryCoefficient y p = 1 →
      (∑ j ∈ range N, failedCarry (binaryCoefficient y) L c (p + j)) ≤
        ε * N + D * ∑ j ∈ range N, (binaryCoefficient y (p + j) : ℝ) := by
  obtain ⟨D, hD⟩ := quadraticCarry_gap_of_Ridout hy₀ hy₁ hL₀ hL₁ hquad hRidout hε
  refine ⟨D, ?_⟩
  let a := binaryCoefficient y
  let F := failedCarry a L c
  have ha (n : ℕ) : (0 : ℝ) ≤ a n := by exact_mod_cast (binaryCoefficient_bounds y n).1
  suffices H : ∀ N p : ℕ, a p = 1 →
      (∑ j ∈ range N, F (p + j)) ≤ ε * N + D * ∑ j ∈ range N, (a (p + j) : ℝ) by
    exact fun p N => H N p
  intro N
  induction N using Nat.strong_induction_on with
  | ind N ih =>
    intro p hp
    by_cases hN : N = 0
    · simp [hN]
    have hfind : ∃ j : ℕ, 0 < j ∧ (j = N ∨ j < N ∧ a (p + j) = 1) :=
      ⟨N, Nat.pos_of_ne_zero hN, Or.inl rfl⟩
    let d := Nat.find hfind
    have hd : 0 < d := (Nat.find_spec hfind).1
    have hdcase := (Nat.find_spec hfind).2
    have hdN : d ≤ N := by rcases hdcase with h | h <;> omega
    have hgap (j : ℕ) (hpj : p < j) (hjd : j < p + d) : a j = 0 := by
      have hbit := binaryCoefficient_bounds y j
      by_contra! hn
      have h₁ : a j = 1 := by change 0 ≤ a j ∧ a j ≤ 1 at hbit; omega
      have h₂ : 0 < j - p ∧ (j - p = N ∨ j - p < N ∧ a (p + (j - p)) = 1) := by
        rw [show p + (j - p) = j by omega]
        exact ⟨by omega, Or.inr ⟨by omega, h₁⟩⟩
      have hmin := Nat.find_min' hfind h₂
      omega
    have hsumF (s m : ℕ) : (∑ j ∈ range m, F (s + j)) ≤ m := by
      simpa using (sum_le_sum (s := range m) fun j _ => (failedCarry_bounds a L c (s + j)).2)
    have hpart : (∑ j ∈ range d, F (p + j)) ≤
        ε * d + (D : ℝ) * ∑ j ∈ range d, (a (p + j) : ℝ) := by
      by_cases hDs : D ≤ d
      · obtain ⟨i, hi, hid, hpos⟩ := hD p d hDs hp hgap
        have hfirst : (∑ j ∈ range i, F (p + j)) = 0 := by
          apply sum_eq_zero
          intro j hj
          have hplus := hpos (p + j) (by omega) (by have := mem_range.mp hj; omega)
          change 1 ≤ quadraticCarry a L c (p + j) at hplus
          simp [F, failedCarry, show 0 < quadraticCarry a L c (p + j) by omega]
        have htail := hsumF (p + i) (d - i)
        have hdecomp : ∑ j ∈ range d, F (p + j) =
            ∑ j ∈ range i, F (p + j) + ∑ j ∈ range (d - i), F (p + i + j) := by
          conv_lhs => rw [show d = i + (d - i) by omega, sum_range_add]
          simp only [Nat.add_assoc]
        rw [hdecomp, hfirst, zero_add]
        have hnon : 0 ≤ (D : ℝ) * ∑ j ∈ range d, (a (p + j) : ℝ) :=
          mul_nonneg (Nat.cast_nonneg _) (sum_nonneg fun j _ => ha (p + j))
        rw [Nat.cast_sub hid] at htail
        linarith
      · have hone : (1 : ℝ) ≤ ∑ j ∈ range d, (a (p + j) : ℝ) := by
          have hc := single_le_sum (f := fun j => (a (p + j) : ℝ))
            (fun j _ => ha (p + j)) (mem_range.mpr hd)
          simpa [hp] using hc
        have hμ := mul_le_mul_of_nonneg_left hone (Nat.cast_nonneg (α := ℝ) D)
        have hd' : (d : ℝ) ≤ D := by exact_mod_cast (show d ≤ D by omega)
        have hnon : 0 ≤ ε * (d : ℝ) := by positivity
        linarith [hsumF p d]
    by_cases he : d = N
    · simpa only [he] using hpart
    have hdp : a (p + d) = 1 := hdcase.elim (fun h => (he h).elim) And.right
    have hrest := ih (N - d) (by omega) (p + d) hdp
    have hsplit {f : ℕ → ℝ} :
        ∑ j ∈ range N, f (p + j) =
          (∑ j ∈ range d, f (p + j)) + ∑ j ∈ range (N - d), f (p + d + j) := by
      conv_lhs => rw [show N = d + (N - d) by omega, sum_range_add]
      simp only [Nat.add_assoc]
    rw [hsplit (f := F), hsplit (f := fun k => (a k : ℝ)), Nat.cast_sub hdN] at *
    linarith


private theorem sum_cast_bits_le_prefix {a : ℕ → ℤ} (h₀ : a 0 = 0) (ha : ∀ n, 0 ≤ a n)
    {p K m : ℕ} (h : p + m ≤ K + 1) :
    (∑ j ∈ range m, (a (p + j) : ℝ)) ≤ (binaryOnes a K : ℝ) := by
  have hsum (s : ℕ) : 0 ≤ ∑ j ∈ range s, (a j : ℝ) :=
    sum_nonneg fun i _ => by exact_mod_cast ha i
  have h₁ : (∑ j ∈ range (p + m), (a j : ℝ)) ≤ ∑ j ∈ range (K + 1), (a j : ℝ) :=
    sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr h) (fun i _ _ => by exact_mod_cast ha i)
  rw [sum_range_add] at h₁
  have h₂ : (∑ j ∈ range (K + 1), (a j : ℝ)) = (binaryOnes a K : ℝ) := by
    exact_mod_cast binaryOnes_as_sum h₀ K
  rw [h₂] at h₁
  linarith [hsum p]

private theorem sum_diagonal_le_prefix {a : ℕ → ℤ} (h₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n) (K : ℕ) :
    (∑ k ∈ range K, (a (k / 2) : ℝ)) ≤ 2 * (binaryOnes a K : ℝ) := by
  have hK : K ≤ 2 * K := by omega
  have hg := sum_le_sum_of_subset_of_nonneg (f := fun k => (a (k / 2) : ℝ))
    (range_subset_range.mpr hK) (fun i _ _ => by exact_mod_cast ha (i / 2))
  have he (N : ℕ) :
      (∑ k ∈ range (2 * N), (a (k / 2) : ℝ)) = 2 * ∑ k ∈ range N, (a k : ℝ) := by
    induction N with
    | zero => simp
    | succ N ih =>
      rw [show 2 * (N + 1) = 2 * N + 2 by omega, sum_range_add, ih, sum_range_succ, sum_range_succ,
        sum_range_zero, zero_add]
      rw [sum_range_succ]
      simp only [show (2 * N + 0) / 2 = N by omega,
        show (2 * N + 1) / 2 = N by omega]
      ring
  rw [he] at hg
  have h₁ := sum_cast_bits_le_prefix h₀ ha (p := 0) (K := K) (m := K) (by omega)
  simp only [Nat.zero_add] at h₁
  linarith

private theorem positiveCarry_pointwise {y : ℝ} {L c : ℤ} {k : ℕ} (hk : 0 < k) :
    2 - 2 * failedCarry (binaryCoefficient y) L c k - 2 * (binaryCoefficient y k : ℝ) -
      2 * (binaryCoefficient y (k / 2) : ℝ) ≤
        max 0 (quadraticCarry (binaryCoefficient y) L c k : ℝ) := by
  let a := binaryCoefficient y
  have ha (j : ℕ) : (0 : ℝ) ≤ a j := by exact_mod_cast (binaryCoefficient_bounds y j).1
  change 2 - 2 * failedCarry a L c k - 2 * (a k : ℝ) - 2 * (a (k / 2) : ℝ) ≤
    max 0 (quadraticCarry a L c k : ℝ)
  by_cases hp : 0 < quadraticCarry a L c k
  · simp only [failedCarry, hp, ite_true, mul_zero, sub_zero]
    by_cases h₁ : a k = 0
    · by_cases h₂ : a (k / 2) = 0
      · have hcon := squareCoefficient_even_of_no_diagonal (Or.inr h₂)
        have hL : Even (L * a k) := by simp [h₁]
        have htwo : 2 ≤ quadraticCarry a L c k := by
          obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk.ne'
          exact quadraticCarry_ge_two_of_even hp hcon hL
        have hreal : (2 : ℝ) ≤ quadraticCarry a L c k := by exact_mod_cast htwo
        rw [h₁, h₂, Int.cast_zero, mul_zero, sub_zero, sub_zero]
        exact hreal.trans (le_max_right _ _)
      · have hb : a (k / 2) = 1 := by
          have := binaryCoefficient_bounds y (k / 2)
          change 0 ≤ a (k / 2) ∧ a (k / 2) ≤ 1 at this
          omega
        have hz : (0 : ℝ) ≤ max 0 (quadraticCarry a L c k : ℝ) := le_max_left _ _
        change 2 - 2 * (a k : ℝ) - 2 * (a (k / 2) : ℝ) ≤ _
        simp [h₁, hb]
    · have hb : a k = 1 := by
        have := binaryCoefficient_bounds y k
        change 0 ≤ a k ∧ a k ≤ 1 at this
        omega
      have hneg : 2 - 2 * (a k : ℝ) - 2 * (a (k / 2) : ℝ) ≤ 0 := by
        rw [hb, Int.cast_one]
        linarith [ha (k / 2)]
      exact hneg.trans (le_max_left _ _)
  · simp only [failedCarry, hp, ite_false]
    have hneg : 2 - 2 * 1 - 2 * (a k : ℝ) - 2 * (a (k / 2) : ℝ) ≤ 0 := by
      linarith [ha k, ha (k / 2)]
    exact hneg.trans (le_max_left _ _)

private theorem some_binary_one {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1) :
    ∃ p : ℕ, 0 < p ∧ binaryCoefficient y p = 1 := by
  by_contra! h
  have he (n : ℕ) : binaryCoefficient y n = 0 := by
    cases n with
    | zero => rfl
    | succ n =>
      have hs := binaryCoefficient_bounds y (n + 1)
      have hh := h (n + 1) (by omega)
      omega
  have hsum := (binaryCoefficient_hasSum hy₀.le hy₁).tsum_eq
  simp [he] at hsum
  linarith

/-- Quantitative conditional ordered-pair bound, with the prefix and cutoff costs displayed. -/
theorem binaryPairs_lower_of_Ridout {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1)
    {L c : ℤ} (hL₀ : 0 ≤ L) (hL₁ : L ≤ 7)
    (hquad : y ^ 2 - (L : ℝ) * y + c = 0) (hRidout : RidoutGap y)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ p D : ℕ, ∀ K m : ℕ, p ≤ K →
      2 * (K - p : ℕ) - 2 * ε * (K - p : ℕ) ≤
        (binaryPairs (binaryCoefficient y) (K + m) : ℝ) +
          2 * (D + 3) * (binaryOnes (binaryCoefficient y) (K + m) : ℝ) +
          2 * (K + m + 3) / 2 ^ m := by
  let a := binaryCoefficient y
  obtain ⟨p, hp₀, hp⟩ := some_binary_one hy₀ hy₁
  obtain ⟨D, hD⟩ := failedCarry_coverage hy₀.le hy₁ hL₀ hL₁ hquad hRidout hε
  refine ⟨p, D, fun K m hK => ?_⟩
  let M := K - p
  let F := failedCarry a L c
  let u (k : ℕ) := max 0 (quadraticCarry a L c k : ℝ)
  have hassoc : p + M = K := by dsimp [M]; omega
  have hsub (f : ℕ → ℝ) (hf : ∀ j, 0 ≤ f j) :
      (∑ j ∈ range M, f (p + j)) ≤ ∑ j ∈ range K, f j := by
    rw [← hassoc, sum_range_add]
    exact le_add_of_nonneg_left (sum_nonneg fun i _ => hf i)
  have hpt := sum_le_sum (s := range M) fun j _ =>
    positiveCarry_pointwise (y := y) (L := L) (c := c) (k := p + j) (by omega)
  simp only [sum_sub_distrib, ← mul_sum, sum_const, card_range, nsmul_eq_mul] at hpt
  have ha (n : ℕ) : 0 ≤ a n := (binaryCoefficient_bounds y n).1
  have hb := sum_cast_bits_le_prefix (a := a) rfl ha (p := p) (K := K + m) (m := M) (by omega)
  have hb₁ := sum_cast_bits_le_prefix (a := a) rfl ha (p := 0) (K := K + m) (m := K) (by omega)
  have hdiag := sum_diagonal_le_prefix (a := a) rfl ha (K + m)
  have hdwin := hsub (fun k => (a (k / 2) : ℝ)) (fun j => by exact_mod_cast ha (j / 2))
  have hext : (∑ k ∈ range K, (a (k / 2) : ℝ)) ≤
      ∑ k ∈ range (K + m), (a (k / 2) : ℝ) :=
    sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr (by omega))
      (fun i _ _ => by exact_mod_cast ha (i / 2))
  have hcov := hD p M hp
  have hsum := hsub u (fun _ => le_max_left _ _)
  have hup := sum_positiveCarry_le_pairs hy₀.le hy₁ hL₀ hquad K m
  have hb' := mul_le_mul_of_nonneg_left hb (Nat.cast_nonneg (α := ℝ) D)
  change 2 * (M : ℝ) - 2 * ε * (M : ℝ) ≤ _
  change _ ≤ ∑ j ∈ range M, u (p + j) at hpt
  nlinarith


private theorem binaryPairs_ge_rect {a : ℕ → ℤ} (h₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) {F N : ℕ} (hFN : F ≤ N) :
    binaryOnes a F * (binaryOnes a N - F) ≤ binaryPairs a N := by
  have hrect : (range (F + 1)) ×ˢ (range (N - F + 1)) ⊆ pairsInTriangle N := by
    intro p hp
    simp only [mem_product, mem_range] at hp
    exact (pair_triangle_mem p N).2 (by omega)
  have hsum := sum_le_sum_of_subset_of_nonneg (f := fun p => a p.1 * a p.2)
    hrect (fun p _ _ => mul_nonneg (ha p.1).1 (ha p.2).1)
  rw [← binaryPairs_eq_triangle h₀, sum_product, ← sum_mul_sum, binaryOnes_as_sum h₀,
    binaryOnes_as_sum h₀] at hsum
  have htail : binaryOnes a N - (F : ℤ) ≤ binaryOnes a (N - F) := by
    have he := sum_le_sum (s := range F) fun i _ => (ha (N - F + i + 1)).2
    have hf : (∑ i ∈ range F, a (N - F + i + 1)) ≤ (F : ℤ) := by simpa using he
    unfold binaryOnes
    nth_rw 1 [show N = (N - F) + F by omega, sum_range_add]
    linarith
  have hn : 0 ≤ binaryOnes a F := sum_nonneg fun n _ => (ha (n + 1)).1
  exact (mul_le_mul_of_nonneg_left htail hn).trans hsum

private theorem binaryOnes_unbounded_of_Ridout {y : ℝ} (hRidout : RidoutGap y) :
    ∀ M : ℕ, ∃ N : ℕ, (M : ℤ) ≤ binaryOnes (binaryCoefficient y) N := by
  let a := binaryCoefficient y
  obtain ⟨D, hD⟩ := hRidout (1 / 2) (by norm_num)
  have hlarge (p : ℕ) : ∃ i : ℕ, p < i ∧ a i = 1 := by
    let d := max D (2 * (p + 1))
    obtain ⟨i, hi, _, hi'⟩ := hD d (le_max_left _ _)
    have hd : (2 : ℝ) * (p + 1) ≤ d := by
      exact_mod_cast (le_max_right D (2 * (p + 1)))
    have hpp : (p : ℝ) < i := by linarith
    exact ⟨i, by exact_mod_cast hpp, hi⟩
  intro M
  induction M with
  | zero => exact ⟨0, by simp [binaryOnes]⟩
  | succ M ih =>
    obtain ⟨N, hN⟩ := ih
    obtain ⟨i, hi, hi'⟩ := hlarge N
    refine ⟨i, ?_⟩
    have hmono : binaryOnes a N ≤ binaryOnes a (i - 1) :=
      sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr (by omega))
        (fun j _ _ => (binaryCoefficient_bounds y (j + 1)).1)
    have hstep : binaryOnes a i = binaryOnes a (i - 1) + a i := by
      have he : i - 1 + 1 = i := by omega
      conv_lhs => rw [← he, binaryOnes, sum_range_succ, he]
      rfl
    change (M + 1 : ℤ) ≤ binaryOnes a i
    change (M : ℤ) ≤ binaryOnes a N at hN
    rw [hstep, hi']
    omega

/-- Conditional parity doubling along all prefixes. The Ridout input is explicit. -/
theorem binaryPairs_eventually_two_of_Ridout {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1)
    {L c : ℤ} (hL₀ : 0 ≤ L) (hL₁ : L ≤ 7)
    (hquad : y ^ 2 - (L : ℝ) * y + c = 0) (hRidout : RidoutGap y) :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ N in atTop, (2 - ε) * N ≤ (binaryPairs (binaryCoefficient y) N : ℝ) := by
  intro ε hε
  let a := binaryCoefficient y
  let δ := ε / 16
  have hδ : 0 < δ := by positivity
  obtain ⟨p, D, hcut⟩ := binaryPairs_lower_of_Ridout hy₀ hy₁ hL₀ hL₁ hquad hRidout hδ
  let phaseCos₀ : ℝ := 2 * (D + 3)
  have hC₀ : 0 < phaseCos₀ := by positivity
  have hg : Tendsto (fun m : ℕ => (2 : ℝ) ^ m) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  obtain ⟨m, hm⟩ := (hg.eventually_gt_atTop (2 / δ)).exists
  have hm' : 2 / (2 : ℝ) ^ m ≤ δ := by
    rw [div_le_iff₀ (by positivity)]
    nlinarith [(div_lt_iff₀ hδ).1 hm]
  obtain ⟨J, hJ⟩ := exists_nat_gt (16 * phaseCos₀ / ε)
  obtain ⟨F, hF⟩ := binaryOnes_unbounded_of_Ridout hRidout J
  have hF' : 16 * phaseCos₀ / ε ≤ (binaryOnes a F : ℝ) :=
    hJ.le.trans (by exact_mod_cast hF)
  have hF'' : 16 * phaseCos₀ ≤ ε * (binaryOnes a F : ℝ) := by
    simpa [mul_comm ε] using (div_le_iff₀ hε).1 hF'
  obtain ⟨B, hB⟩ := exists_nat_gt ((2 * ((m : ℝ) + p) + 3 * δ + phaseCos₀ * F) / δ)
  filter_upwards [eventually_ge_atTop (max (max F (m + p)) B)] with N hN
  have hmp : m + p ≤ N := (le_max_right F _).trans ((le_max_left _ B).trans hN)
  have hFN : F ≤ N := (le_max_left _ _).trans ((le_max_left _ B).trans hN)
  have hN₀ : (0 : ℝ) ≤ N := by positivity
  have hB' : 2 * ((m : ℝ) + p) + 3 * δ + phaseCos₀ * F ≤ δ * N := by
    have he : (B : ℝ) ≤ N := Nat.cast_le.mpr ((le_max_right _ _).trans hN)
    nlinarith [(div_lt_iff₀ hδ).1 hB]
  by_contra! hsmall
  change (binaryPairs a N : ℝ) < (2 - ε) * N at hsmall
  have hV : (binaryPairs a N : ℝ) ≤ 2 * N := hsmall.le.trans (by nlinarith)
  have hrect : (binaryOnes a F : ℝ) * ((binaryOnes a N : ℝ) - F) ≤ (binaryPairs a N : ℝ) := by
    exact_mod_cast binaryPairs_ge_rect (a := a) rfl (binaryCoefficient_bounds y) hFN
  have hS : phaseCos₀ * (binaryOnes a N : ℝ) ≤ phaseCos₀ * F + (ε / 8) * N := by
    by_cases hless : (binaryOnes a N : ℝ) < F
    · nlinarith
    have hprod := mul_le_mul_of_nonneg_right hF'' (sub_nonneg.mpr (le_of_not_gt hless))
    have hv := mul_le_mul_of_nonneg_left (hrect.trans hV) hε.le
    have hC : (16 * phaseCos₀) * ((binaryOnes a N : ℝ) - F) ≤ 2 * ε * N := by nlinarith
    linarith
  have hco := hcut (N - m) m (by omega)
  rw [Nat.sub_add_cancel (show m ≤ N by omega)] at hco
  have hsub : (((N - m - p : ℕ) : ℝ)) = (N : ℝ) - m - p := by
    rw [Nat.cast_sub (show p ≤ N - m by omega), Nat.cast_sub (show m ≤ N by omega)]
  rw [hsub, Nat.cast_sub (show m ≤ N by omega)] at hco
  rw [show (N : ℝ) - m + m + 3 = N + 3 by ring] at hco
  have herror : 2 * ((N : ℝ) + 3) / 2 ^ m ≤ δ * ((N : ℝ) + 3) := by
    rw [show 2 * ((N : ℝ) + 3) / 2 ^ m = (2 / 2 ^ m) * ((N : ℝ) + 3) by ring]
    exact mul_le_mul_of_nonneg_right hm' (by positivity)
  change 2 * ((N : ℝ) - m - p) - 2 * δ * ((N : ℝ) - m - p) ≤
    (binaryPairs a N : ℝ) + phaseCos₀ * (binaryOnes a N : ℝ) + 2 * ((N : ℝ) + 3) / 2 ^ m at hco
  have heps : 0 ≤ 2 * δ * ((m : ℝ) + p) := by positivity
  dsimp [δ] at hB' hco herror heps
  nlinarith

/-- The two square-root frequency bounds for the binary ones of a monic quadratic root. -/
theorem quadratic_binaryOnes_of_Ridout {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1)
    {L c : ℤ} (hL₀ : 0 ≤ L) (hL₁ : L ≤ 7)
    (hquad : y ^ 2 - (L : ℝ) * y + c = 0) (hRidout : RidoutGap y) :
    (∀ r : ℝ, r < sqrt 2 → ∀ᶠ N in atTop, r ≤ (binaryOnes (binaryCoefficient y) N : ℝ) / sqrt N) ∧
    (∀ r : ℝ, r < sqrt (8 / Real.pi) →
      ∃ᶠ N in atTop, r ≤ (binaryOnes (binaryCoefficient y) N : ℝ) / sqrt N) := by
  have hp := binaryPairs_eventually_two_of_Ridout hy₀ hy₁ hL₀ hL₁ hquad hRidout
  exact ⟨fun _ hr => binaryOnes_sqrt_two_of_pairs (a := binaryCoefficient y) rfl
    (fun n => (binaryCoefficient_bounds y n).1) hp hr,
    fun _ hr => binaryOnes_sqrt_eight_pi_of_pairs (a := binaryCoefficient y) rfl (binaryCoefficient_bounds y) hp hr⟩


/-- The one count in the quadratic complement is the repository's greedy zero count. -/
theorem binaryOnes_complement_eq_zero_count {x : ℝ} (hx : Irrational x) (N : ℕ) :
    binaryOnes (binaryCoefficient (2 - x)) N = wordCount 2 1 x 0 N := by
  change (∑ j ∈ range N, binaryCoefficient (2 - x) (j + 1)) =
    ((((range N).filter fun j => wordAt 2 1 x j = 0).card : ℕ) : ℤ)
  rw [card_filter]
  push_cast
  apply sum_congr rfl
  intro n _
  have he := binary_complement_of_irrational hx n
  by_cases h : wordAt 2 1 x n = 0
  · simp [h, he.mpr h]
  · have hb := binaryCoefficient_bounds (2 - x) (n + 1)
    have hn := mt he.mp h
    have hz : binaryCoefficient (2 - x) (n + 1) = 0 := by omega
    simp [h, hz]

/-- The dyadic input for the complement of √2 gives both zero-count constants. -/
theorem sqrt_two_binary_zeros_of_Ridout (hRidout : RidoutGap (2 - sqrt 2)) :
    (∀ r : ℝ, r < sqrt 2 →
      ∀ᶠ N in atTop, r ≤ (wordCount 2 1 (sqrt 2) 0 N : ℝ) / sqrt N) ∧
    (∀ r : ℝ, r < sqrt (8 / Real.pi) →
      ∃ᶠ N in atTop, r ≤ (wordCount 2 1 (sqrt 2) 0 N : ℝ) / sqrt N) := by
  have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)
  have hp := Real.sqrt_nonneg 2
  have h := quadratic_binaryOnes_of_Ridout (y := 2 - sqrt 2) (L := 4) (c := 2)
    (by nlinarith) (by nlinarith) (by decide) (by decide) (sqrt_two_complement 0).1 hRidout
  simpa only [binaryOnes_complement_eq_zero_count irrational_sqrt_two, Int.cast_natCast] using h

private theorem irrational_goldenRatio : Irrational goldenRatio := by
  have h₅ : Irrational (sqrt 5) := (show Nat.Prime 5 by decide).irrational_sqrt
  simpa [goldenRatio] using (h₅.ratCast_add (1 : ℚ)).div_ratCast (q := 2) (by norm_num)

/-- The dyadic input for the complement of the golden ratio gives both zero-count constants. -/
theorem golden_ratio_binary_zeros_of_Ridout (hRidout : RidoutGap (2 - goldenRatio)) :
    (∀ r : ℝ, r < sqrt 2 →
      ∀ᶠ N in atTop, r ≤ (wordCount 2 1 goldenRatio 0 N : ℝ) / sqrt N) ∧
    (∀ r : ℝ, r < sqrt (8 / Real.pi) →
      ∃ᶠ N in atTop, r ≤ (wordCount 2 1 goldenRatio 0 N : ℝ) / sqrt N) := by
  have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)
  have hp := Real.sqrt_nonneg 5
  have h := quadratic_binaryOnes_of_Ridout (y := 2 - goldenRatio) (L := 3) (c := 1)
    (by unfold goldenRatio; nlinarith) (by unfold goldenRatio; nlinarith)
    (by decide) (by decide) (by simpa using (golden_ratio_complement 0).1) hRidout
  simpa only [binaryOnes_complement_eq_zero_count irrational_goldenRatio, Int.cast_natCast] using h

/-- Two fixed symbolic words and the period-two word 12 form the ternary outer-digit dual. -/
def ternaryAvoidingAverage (f : ℝ → ℂ) : ℂ :=
  (((sqrt 2 - 1) / 2 : ℝ) : ℂ) * (f (1 / 2) + f 1) +
    ((2 - sqrt 2 : ℝ) : ℂ) * ((f (5 / 8) + f (7 / 8)) / 2)

theorem ternaryAvoidingAverage_weights :
    0 < (sqrt 2 - 1) / 2 ∧ 0 < 2 - sqrt 2 ∧ ternaryAvoidingAverage (fun _ => 1) = 1 := by
  have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)
  have hn := Real.sqrt_nonneg 2
  refine ⟨by nlinarith, by nlinarith, ?_⟩
  unfold ternaryAvoidingAverage
  push_cast
  ring

theorem ternaryAvoidingAverage_invariant (f : ℝ → ℂ) (h : Function.Periodic f 1) :
    ternaryAvoidingAverage (fun t => f (3 * t)) = ternaryAvoidingAverage f := by
  dsimp only [ternaryAvoidingAverage]
  rw [show (3 : ℝ) * (1 / 2) = 1 / 2 + 1 by ring,
    show (3 : ℝ) * 1 = 1 + 1 + 1 by ring,
    show (3 : ℝ) * (5 / 8) = 7 / 8 + 1 by ring,
    show (3 : ℝ) * (7 / 8) = 5 / 8 + 1 + 1 by ring]
  rw [h, h, h, h, h, h]
  ring

private theorem phase_quarter_value : phase (1 / 4) = Complex.I := by
  apply Complex.ext
  · rw [phase_re]
    unfold phaseCos
    rw [show 2 * Real.pi * (1 / 4) = Real.pi / 2 by ring, Real.cos_pi_div_two, Complex.I_re]
  · rw [phase_im]
    unfold phaseSin
    rw [show 2 * Real.pi * (1 / 4) = Real.pi / 2 by ring, Real.sin_pi_div_two, Complex.I_im]

theorem ternaryAvoidingAverage_fourier :
    ternaryAvoidingAverage phase = -((sqrt 2 - 1 : ℝ) : ℂ) * Complex.I ∧
      ternaryAvoidingAverage (fun t => phase (2 * t)) = ((sqrt 2 - 1 : ℝ) : ℂ) := by
  have hsum : ((sqrt 2 : ℝ) : ℂ) ^ 2 = 2 := by
    exact_mod_cast (Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2))
  have hcos : phaseCos (3 / 8) = -(sqrt 2 / 2) := by
    rw [show (3 : ℝ) / 8 = -(1 / 8 - 1 / 2) by ring, cos_turn_neg, cos_turn_half, cos_eighth]
  have h₁ : phase (5 / 8) + phase (7 / 8) = ((-sqrt 2 : ℝ) : ℂ) * Complex.I := by
    rw [show (5 : ℝ) / 8 = 3 / 8 + 1 / 4 by ring, show (7 : ℝ) / 8 = (1 - 3 / 8) + 1 / 4 by ring,
      phase_add (3 / 8), phase_add (1 - 3 / 8), ← add_mul, phase_pair, hcos, phase_quarter_value]
    push_cast
    ring
  have h₂ : phase (1 / 4) + phase (3 / 4) = 0 := by
    rw [show (3 : ℝ) / 4 = 1 - 1 / 4 by ring, phase_pair]
    unfold phaseCos
    rw [show 2 * Real.pi * (1 / 4) = Real.pi / 2 by ring, Real.cos_pi_div_two]
    norm_num
  constructor
  · rw [ternaryAvoidingAverage, phase_half_value, phase_one_value, h₁]
    push_cast
    linear_combination (Complex.I / 2) * hsum
  · dsimp only [ternaryAvoidingAverage]
    rw [show (2 : ℝ) * (1 / 2) = 1 by ring,
      show (2 : ℝ) * 1 = 1 + ((1 : ℤ) : ℝ) by norm_num, phase_period_int,
      show (2 : ℝ) * (5 / 8) = 1 / 4 + ((1 : ℤ) : ℝ) by norm_num, phase_period_int,
      show (2 : ℝ) * (7 / 8) = 3 / 4 + ((1 : ℤ) : ℝ) by norm_num, phase_period_int,
      h₂, phase_one_value]
    push_cast
    ring


/-- The external dyadic approximation statement in integer-exponent form.
Raising the usual exponent-1+1/q lower bound to the qth power avoids real powers. -/
def RidoutDyadic (y : ℝ) : Prop :=
  ∀ q : ℕ, 0 < q → ∃ M : ℕ, ∀ n : ℕ, M ≤ n → ∀ p : ℤ, Odd p →
    1 ≤ (2 : ℝ) ^ ((q + 1) * n) * |y - (p : ℝ) / 2 ^ n| ^ q

private theorem some_one_after_of_irrational {y : ℝ} (hy : Irrational y) (M : ℕ) :
    ∃ n : ℕ, M < n ∧ binaryCoefficient y n = 1 := by
  by_contra! hn
  have hzero (j : ℕ) : binaryCoefficient y (M + j + 1) = 0 := by
    have hb := binaryCoefficient_bounds y (M + j + 1)
    have h₁ := hn (M + j + 1) (by omega)
    omega
  have hs := (binaryCoefficient_shift y M).tsum_eq
  simp only [hzero, Int.cast_zero, zero_div, tsum_zero] at hs
  change 0 = Int.fract ((2 : ℝ) ^ M * y) at hs
  rw [Int.fract] at hs
  have h : y = (⌊(2 : ℝ) ^ M * y⌋ : ℤ) / (((2 : ℤ) ^ M : ℤ) : ℝ) := by
    push_cast
    rw [eq_div_iff (by positivity)]
    linarith [show (2 : ℝ) ^ M * y = y * 2 ^ M by ring]
  exact ((irrational_iff_ne_rational y).mp hy) _ _ (by positivity) h

private theorem odd_dyadic_prefix_of_one {y : ℝ} {n : ℕ} (hn : binaryCoefficient y n = 1) :
    Odd ⌊(2 : ℝ) ^ n * y⌋ := by
  cases n with
  | zero => simp [binaryCoefficient] at hn
  | succ k =>
    have h := binary_step y k
    simp only [hn, Int.cast_one, shift, Int.fract, Nat.cast_ofNat, pow_succ'] at h
    have he : ⌊(2 : ℝ) ^ (k + 1) * y⌋ = 2 * ⌊(2 : ℝ) ^ k * y⌋ + 1 := by
      rw [pow_succ']
      have hp : (⌊2 * 2 ^ k * y⌋ : ℝ) = 2 * (⌊(2 : ℝ) ^ k * y⌋ : ℝ) + 1 := by linarith
      exact_mod_cast hp
    exact ⟨⌊(2 : ℝ) ^ k * y⌋, he⟩

private theorem dyadic_error_of_gap (y : ℝ) (p m : ℕ)
    (hgap : ∀ j, p < j → j ≤ p + m → binaryCoefficient y j = 0) :
    |y - (⌊(2 : ℝ) ^ p * y⌋ : ℝ) / 2 ^ p| < 1 / 2 ^ (p + m) := by
  have h := binary_shift_of_zero_gap y p m hgap
  have hn : 0 ≤ shift 2 y p := Int.fract_nonneg _
  have h₁ : shift 2 y p / 2 ^ p = y - (⌊(2 : ℝ) ^ p * y⌋ : ℝ) / 2 ^ p := by
    simp only [shift, Nat.cast_ofNat, Int.fract, sub_div]
    have H : (2 : ℝ) ^ p ≠ 0 := by positivity
    field_simp
  rw [← h₁, abs_of_nonneg (by positivity), pow_add]
  have he : (shift 2 y p / 2 ^ p) * (2 ^ p * 2 ^ m) =
      2 ^ m * shift 2 y p := by field_simp
  rw [lt_div_iff₀ (by positivity), he, ← h]
  exact Int.fract_lt_one _

/-- The only use of the dyadic approximation input is to find early witness ones
in long gaps. -/
theorem ridoutGap_of_dyadic {y : ℝ} (hy : Irrational y) (hRidout : RidoutDyadic y) :
    RidoutGap y := by
  intro ε hε
  obtain ⟨q, hq⟩ := exists_nat_gt (1 / ε)
  have hq₀ : 0 < q := by
    have hh := (show (0 : ℝ) < 1 / ε by positivity).trans hq
    exact Nat.cast_pos.mp hh
  have hq' : (1 : ℝ) < ε * q := by
    simpa [mul_comm ε] using (div_lt_iff₀ hε).mp hq
  let α : ℝ := ε * ((q : ℝ) + 1) - 1
  have hα : 0 < α := by
    dsimp [α]
    linarith
  obtain ⟨D₀, hD₀⟩ := exists_nat_gt (4 * q / α)
  obtain ⟨M, hM⟩ := hRidout q hq₀
  obtain ⟨s, hMs, hs⟩ := some_one_after_of_irrational hy M
  refine ⟨max D₀ (s + 4), fun d hd => ?_⟩
  have hd₀ : D₀ ≤ d := (le_max_left _ _).trans hd
  have hs₀ : s ≤ d - 4 := by have := (le_max_right D₀ (s + 4)).trans hd; omega
  have hd₁ : 4 ≤ d := by have := (le_max_right D₀ (s + 4)).trans hd; omega
  let A := onesThrough (binaryCoefficient y) (d - 4)
  have hAs : s ∈ A := (mem_onesThrough ..).2 ⟨hs₀, hs⟩
  let p := A.max' ⟨s, hAs⟩
  have hp := (mem_onesThrough ..).1 (A.max'_mem ⟨s, hAs⟩)
  have hpM : M ≤ p := hMs.le.trans (A.le_max' s hAs)
  have hgap (j : ℕ) (hpj : p < j) (hj : j ≤ p + (d - 4 - p)) : binaryCoefficient y j = 0 := by
    by_contra! he
    have hb := binaryCoefficient_bounds y j
    have hA : j ∈ A := (mem_onesThrough ..).2 ⟨by omega, by omega⟩
    exact hpj.not_ge (A.le_max' j hA)
  have herr := dyadic_error_of_gap y p (d - 4 - p) hgap
  rw [Nat.add_sub_of_le hp.1] at herr
  have hodd := odd_dyadic_prefix_of_one hp.2
  have hlow := hM p hpM _ hodd
  have hpow := (pow_lt_pow_left₀ herr (abs_nonneg _) hq₀.ne')
  rw [div_pow, one_pow, ← pow_mul] at hpow
  have hmul := mul_lt_mul_of_pos_left hpow (show (0 : ℝ) < 2 ^ ((q + 1) * p) by positivity)
  have he := hlow.trans_lt hmul
  rw [mul_one_div, lt_div_iff₀ (by positivity), one_mul] at he
  have he' : (d - 4) * q < (q + 1) * p := (pow_lt_pow_iff_right₀ (by norm_num : (1 : ℝ) < 2)).mp he
  have he'' : ((((d - 4) * q : ℕ)) : ℝ) < (((q + 1) * p : ℕ) : ℝ) := by
    exact_mod_cast he'
  push_cast [Nat.cast_sub hd₁] at he''
  have hdα : 4 * (q : ℝ) ≤ α * d := by
    have hh := (div_lt_iff₀ hα).mp hD₀
    have hdn : (D₀ : ℝ) ≤ d := Nat.cast_le.mpr hd₀
    nlinarith
  have hp' : (1 - ε) * (d : ℝ) ≤ p := by
    by_contra! hnt
    have hh := mul_lt_mul_of_pos_left hnt (show 0 < (q : ℝ) + 1 by positivity)
    dsimp [α] at hdα
    linarith
  exact ⟨p, hp.2, by omega, hp'⟩


/-- All-prefix base-four inequality at every positive boundary allowance. -/
theorem quaternary_zero_prefix (x : ℝ) {ε : ℝ} (hε : 0 < ε) :
    ∃ (m : ℕ) (M : ℝ), 0 < m ∧ 0 < M ∧ ∀ N : ℕ, N ≠ 0 →
      1 - (sqrt 5 + 2) * lowFourier 4 x N - 2 / (sqrt 5 * N) ≤
        ε + M * (m * (digitFreq 4 x 0 N + m / N)) := by
  have hc : Continuous quaternaryOuter := by unfold quaternaryOuter quaternaryPotential phaseCos; fun_prop
  have hs : ∀ t ∈ Set.Icc (1 / ((4 : ℕ) - (1 : ℝ))) 1, quaternaryOuter t ≤ 0 := by
    intro t ht
    exact quaternaryOuter_nonpos (by norm_num at ht; exact ht.1) ht.2
  obtain ⟨m, M, hm, hM, hh⟩ := outer_average_le_prefix (by decide : 2 ≤ 4) x hc hs hε
  exact ⟨m, M, hm, hM, fun N hN => (quaternaryOuter_average x hN).trans (hh N hN)⟩

/-- All-prefix ternary inequality at every positive boundary allowance. -/
theorem ternary_zero_prefix (x : ℝ) {ε : ℝ} (hε : 0 < ε) :
    ∃ (m : ℕ) (M : ℝ), 0 < m ∧ 0 < M ∧ ∀ N : ℕ, N ≠ 0 →
      1 - (1 + sqrt 2) * lowFourier 3 x N - 1 / (sqrt 2 * N) ≤
        ε + M * (m * (digitFreq 3 x 0 N + m / N)) := by
  have hc : Continuous ternaryOuter := by unfold ternaryOuter ternaryPotential phaseCos phaseSin; fun_prop
  have hs : ∀ t ∈ Set.Icc (1 / ((3 : ℕ) - (1 : ℝ))) 1, ternaryOuter t ≤ 0 := by
    intro t ht
    exact ternaryOuter_nonpos (by norm_num at ht; exact ht.1) ht.2
  obtain ⟨m, M, hm, hM, hh⟩ := outer_average_le_prefix (by decide : 2 ≤ 3) x hc hs hε
  exact ⟨m, M, hm, hM, fun N hN => (ternaryOuter_average x hN).trans (hh N hN)⟩

theorem sqrt_two_binary_zeros_of_dyadic (hRidout : RidoutDyadic (2 - sqrt 2)) :
    (∀ r : ℝ, r < sqrt 2 →
      ∀ᶠ N in atTop, r ≤ (wordCount 2 1 (sqrt 2) 0 N : ℝ) / sqrt N) ∧
    (∀ r : ℝ, r < sqrt (8 / Real.pi) →
      ∃ᶠ N in atTop, r ≤ (wordCount 2 1 (sqrt 2) 0 N : ℝ) / sqrt N) :=
  sqrt_two_binary_zeros_of_Ridout (ridoutGap_of_dyadic
    (by simpa using irrational_sqrt_two.ratCast_sub (2 : ℚ)) hRidout)

theorem golden_ratio_binary_zeros_of_dyadic (hRidout : RidoutDyadic (2 - goldenRatio)) :
    (∀ r : ℝ, r < sqrt 2 →
      ∀ᶠ N in atTop, r ≤ (wordCount 2 1 goldenRatio 0 N : ℝ) / sqrt N) ∧
    (∀ r : ℝ, r < sqrt (8 / Real.pi) →
      ∃ᶠ N in atTop, r ≤ (wordCount 2 1 goldenRatio 0 N : ℝ) / sqrt N) :=
  golden_ratio_binary_zeros_of_Ridout (ridoutGap_of_dyadic
    (by simpa using irrational_goldenRatio.ratCast_sub (2 : ℚ)) hRidout)


/-- Every positive lower frequency gives arbitrarily late occurrences. -/
theorem frequently_wordAt_of_positive_liminf {b : ℕ} {x : ℝ} {d : ℕ}
    (h : 0 < liminf (digitFreq b x d) atTop) :
    ∃ᶠ n in atTop, wordAt b 1 x n = d := by
  by_contra! hn
  obtain ⟨M, hM⟩ := eventually_atTop.mp hn
  have hcount (N : ℕ) : wordCount b 1 x d N ≤ M := by
    unfold wordCount
    rw [← card_range M]
    apply card_le_card
    intro n hn'
    have hh := (mem_filter.mp hn').2
    exact mem_range.mpr (lt_of_not_ge fun hm => hM n hm hh)
  have hlim : Tendsto (digitFreq b x d) atTop (𝓝 0) := by
    refine squeeze_zero (fun N => by unfold digitFreq wordFreq; positivity) (fun N => ?_)
      (tendsto_const_div_atTop_nhds_zero_nat (M : ℝ))
    unfold digitFreq wordFreq
    exact div_le_div_of_nonneg_right (Nat.cast_le.mpr (hcount N)) (Nat.cast_nonneg N)
  rw [hlim.liminf_eq] at h
  exact (lt_irrefl 0) h

end NormalityChecker.ClassicalDigitBounds
