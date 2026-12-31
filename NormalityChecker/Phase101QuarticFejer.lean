module

public import NormalityChecker.Phase101QuarticWeyl
public import NormalityChecker.Correlations

@[expose] public section
open Finset ComplexConjugate
namespace NormalityChecker.Phase101

private lemma wave_norm (x : ℝ) : ‖wave x‖ = 1 := by
  simpa [wave] using Complex.norm_exp_ofReal_mul_I (2 * Real.pi * x)

private lemma wave_add' (x y : ℝ) : wave (x + y) = wave x * wave y := by
  simp [wave, mul_add, add_mul, Complex.exp_add]

private lemma wave_neg' (x : ℝ) : wave (-x) = conj (wave x) := by
  simp [wave, ← Complex.exp_conj, map_ofNat]

private lemma wave_pow' (x : ℝ) (k : ℕ) : wave x ^ k = wave (x * k) := by
  unfold wave
  rw [← Complex.exp_nat_mul]
  push_cast
  congr 1
  ring

private lemma chord (x : ℝ) : 2 * Real.sin (Real.pi * x) ≤ ‖wave x - 1‖ := by
  have h : wave (x/2) = Complex.exp (↑(Real.pi*x) * Complex.I) := by
    unfold wave
    push_cast
    congr 1
    ring
  rw [← one_mul ‖_‖, ← wave_norm (-(x/2)), ← norm_mul, mul_sub,
    ← wave_add', show -(x/2) + x = x/2 by ring, mul_one, wave_neg', h]
  apply le_trans _ (Complex.abs_im_le_norm _)
  apply le_trans _ (le_abs_self _)
  rw [Complex.sub_im, Complex.conj_im, Complex.exp_ofReal_mul_I_im]
  linarith

private lemma outside (x d : ℝ) (hd : 0 < d) (hd' : d ≤ 1/2)
    (hx : ¬ (0 < Int.fract x ∧ Int.fract x < 2*d)) :
    4*d ≤ ‖wave (x-d) - 1‖ := by
  have hp := Real.pi_pos
  have aux (t : ℝ) (ht : d ≤ t) (ht' : t ≤ 1/2) :
      4*d ≤ 2 * Real.sin (Real.pi*t) := by
    have h := Real.mul_le_sin (x := Real.pi*t) (mul_nonneg hp.le (hd.le.trans ht))
      (by nlinarith)
    rw [show 2 / Real.pi * (Real.pi*t) = 2*t by field_simp] at h
    linarith
  have hz (m : ℤ) : wave (m : ℝ) = 1 := by
    unfold wave
    push_cast
    rw [← Complex.exp_int_mul_two_pi_mul_I m]
    congr 1
    ring
  rw [show x-d = (Int.fract x - d) + ↑⌊x⌋ by unfold Int.fract; ring,
    wave_add', hz, mul_one]
  by_cases h : 0 < Int.fract x
  · have ht : d ≤ Int.fract x - d := by push Not at hx; linarith [hx h]
    apply le_trans _ (chord _)
    by_cases hh : Int.fract x - d ≤ 1/2
    · exact aux _ ht hh
    rw [← Real.sin_pi_sub, ← mul_one_sub]
    exact aux _ (by linarith [Int.fract_lt_one x]) (by linarith)
  · rw [show Int.fract x = 0 by linarith [Int.fract_nonneg x], zero_sub, wave_neg',
      ← map_one (conj : ℂ →+* ℂ), ← map_sub, RCLike.norm_conj]
    exact (aux d le_rfl hd').trans (chord d)

-- Each diagonal pair contributes L. Charge the same error to every pair.
private lemma fejer_lower {H L : ℕ} (f : ℕ → ℝ) (d : ℝ) (hH : 0 < (H : ℝ))
    (hs : ∀ h : ℕ, 1 ≤ h → h < H →
      ‖∑ n ∈ range L, wave (f n * h)‖ ≤ (L:ℝ)/(2*H)) :
    (H:ℝ)*L/2 ≤ ∑ n ∈ range L, ‖∑ i ∈ range H, wave (f n - d) ^ i‖ ^ 2 := by
  let z (n i : ℕ) := wave (f n - d) ^ i
  let a (i j n : ℕ) := (z n i * conj (z n j)).re
  let E := (L:ℝ)/(2*H)
  have off (i j : ℕ) (hi : i < H) (hij : j < i) :
      -E ≤ ∑ n ∈ range L, a i j n := by
    have he (n : ℕ) : z n i * conj (z n j) =
        wave (-(d * (i-j : ℕ))) * wave (f n * (i-j : ℕ)) := by
      unfold z
      rw [wave_pow', wave_pow', ← wave_neg', ← wave_add', ← wave_add', Nat.cast_sub hij.le]
      congr 1
      ring
    unfold a
    rw [← Complex.re_sum]
    simp_rw [he]
    rw [← Finset.mul_sum]
    apply neg_le.mp
    apply le_trans (neg_le_abs _)
    apply le_trans (Complex.abs_re_le_norm _)
    rw [norm_mul, wave_norm, one_mul]
    exact hs _ (by omega) (by omega)
  have pair (i : ℕ) (hi : i ∈ range H) (j : ℕ) (hj : j ∈ range H) :
      (if i = j then (L : ℝ) else 0) - E ≤ ∑ n ∈ range L, a i j n := by
    split_ifs with h
    · subst j
      have he : 0 ≤ E := by unfold E; positivity
      simp only [a, Complex.mul_conj, Complex.ofReal_re, Complex.normSq_eq_norm_sq]
      simpa [z, norm_pow, wave_norm] using he
    rw [zero_sub]
    rcases lt_or_gt_of_ne h with hij | hij
    · refine (off j i (mem_range.mp hj) hij).trans_eq ?_
      apply sum_congr rfl
      intro n _
      simp only [a, Complex.mul_re, Complex.conj_re, Complex.conj_im]
      ring
    exact off i j (mem_range.mp hi) hij
  have sq (n : ℕ) : ‖∑ i ∈ range H, wave (f n - d) ^ i‖ ^ 2 =
      ∑ i ∈ range H, ∑ j ∈ range H, a i j n := by
    change ‖∑ i ∈ range H, z n i‖ ^ 2 = _
    rw [← Complex.ofReal_re (‖_‖ ^ 2), ← Complex.normSq_eq_norm_sq, ← Complex.mul_conj,
      map_sum, Finset.sum_mul, Complex.re_sum]
    simp only [Finset.mul_sum, Complex.re_sum, a]
  simp_rw [sq]
  rw [sum_comm]
  refine le_trans (b := ∑ i ∈ range H, ∑ j ∈ range H,
      ((if i = j then (L : ℝ) else 0) - E)) ?_ (sum_le_sum fun i hi => ?_)
  · have row (i : ℕ) (hi : i ∈ range H) :
        (∑ j ∈ range H, ((if i = j then (L : ℝ) else 0) - E)) = (L:ℝ)/2 := by
      rw [sum_sub_distrib, sum_ite_eq, ite_eq_left hi, sum_const, card_range, nsmul_eq_mul]
      unfold E
      field_simp
      ring
    rw [sum_congr rfl row, sum_const, card_range, nsmul_eq_mul]
    exact le_of_eq (by ring)
  · rw [sum_comm]
    exact sum_le_sum (pair i hi)

/-- A shifted Fejér kernel detects a fractional part strictly inside the target interval. -/
theorem fejer_hit {N H L : ℕ} (hN : 1 ≤ N) (hH : H = 4096*N^2) (hL : 1 ≤ L)
    (f : ℕ → ℝ) (hs : ∀ h : ℕ, 1 ≤ h → h < H →
      ‖∑ n ∈ Finset.range L, wave (f n * h)‖ ≤ (L:ℝ)/(2*H)) :
    ∃ n : ℕ, n < L ∧ 0 < Int.fract (f n) ∧ Int.fract (f n) < 1/(32*(N:ℝ)) := by
  have hNr : 1 ≤ (N:ℝ) := by exact_mod_cast hN
  have hNp : 0 < (N:ℝ) := by linarith
  have hLp : 0 < (L:ℝ) := by exact_mod_cast Nat.zero_lt_of_lt hL
  have hHr : (H:ℝ) = 4096*(N:ℝ)^2 := by exact_mod_cast hH
  have hHp : 0 < (H:ℝ) := by rw [hHr]; positivity
  -- Center the kernel halfway between the two excluded endpoints.
  let d := 1/(64*(N:ℝ))
  have hd : 0 < d := by unfold d; positivity
  have hd' : d ≤ 1/2 := by
    unfold d
    rw [div_le_iff₀ (by positivity)]
    linarith
  by_contra miss
  have upper (n : ℕ) (hn : n ∈ range L) :
      ‖∑ i ∈ range H, wave (f n - d) ^ i‖ ^ 2 ≤ (H:ℝ)/4 := by
    have hx : ¬ (0 < Int.fract (f n) ∧ Int.fract (f n) < 2*d) := by
      rw [show 2*d = 1/(32*(N:ℝ)) by unfold d; ring]
      exact fun h => miss ⟨n, mem_range.mp hn, h⟩
    let w := wave (f n - d)
    have hw : ‖w‖ = 1 := wave_norm _
    have hbound : ‖∑ i ∈ range H, w ^ i‖ * (4*d) ≤ 2 := by
      refine le_trans (mul_le_mul_of_nonneg_left (outside _ _ hd hd' hx) (norm_nonneg _)) ?_
      change ‖∑ i ∈ range H, w ^ i‖ * ‖w - 1‖ ≤ 2
      rw [← norm_mul, geom_sum_mul]
      exact (norm_sub_le _ _).trans (by rw [norm_pow, hw, one_pow, norm_one]; norm_num)
    have hb : ‖∑ i ∈ range H, w ^ i‖ ≤ 32*(N:ℝ) := by
      apply le_of_mul_le_mul_right _ (show 0 < 4*d by positivity)
      exact hbound.trans_eq (by unfold d; field_simp; ring)
    exact (pow_le_pow_left₀ (norm_nonneg _) hb 2).trans_eq (by rw [hHr]; ring)
  have hlower := fejer_lower f d hHp hs
  have h := hlower.trans (sum_le_sum upper)
  rw [sum_const, card_range, nsmul_eq_mul] at h
  nlinarith [mul_pos hHp hLp]

end NormalityChecker.Phase101
