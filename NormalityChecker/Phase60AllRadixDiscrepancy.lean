module

public import NormalityChecker.Phase56ClassicalRecurrence

/-! # All-radix discrepancy and hit counts from smooth-denominator bounds -/

@[expose] public section

open Filter Finset
open scoped Topology

namespace NormalityChecker.Phase60AllRadixDiscrepancy

open SimpleNormalityKernel Phase56ClassicalRecurrence

/-- Eventual approximation lower bounds on powers of a fixed radix. -/
def RadixApprox (b : ℕ) (z : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ c : ℝ, 0 < c ∧
    ∀ᶠ p : ℕ in atTop, ∀ M : ℤ,
      c * (b : ℝ) ^ (-(1 + ε) * (p : ℝ)) ≤
        |z - (M : ℝ) / (b : ℝ) ^ p|

/-- Eventual approximation lower bounds on any fixed finite prime support. -/
def SmoothBound (x : ℝ) : Prop :=
  ∀ S : Finset ℕ, (∀ r ∈ S, Nat.Prime r) → ∀ ε : ℝ, 0 < ε →
    ∀ᶠ q : ℕ in atTop, q.primeFactors ⊆ S → ∀ M : ℤ,
      (q : ℝ) ^ (-(1 + ε)) < |x - (M : ℝ) / (q : ℝ)|

/-- The fixed-prime-support approximation hypothesis for rational-affine logarithms. -/
def LogSmoothBound : Prop :=
  ∀ s : ℚ, 0 < s → s ≠ 1 → ∀ u : ℚ, u ≠ 0 → ∀ v : ℚ, ∀ S : Finset ℕ,
    ∀ ε : ℝ, 0 < ε → ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q.primeFactors ⊆ S → ∀ p : ℤ,
      (q : ℝ) ^ (-(1 + ε)) < |((u : ℝ) * Real.log (s : ℝ) + (v : ℝ)) -
        (p : ℝ) / (q : ℝ)|

/-! ## Consecutive nonhits and waiting times -/

private theorem exists_int_of_distInt_lt {y s : ℝ} (h : distInt y < s) :
    ∃ k : ℤ, |y - (k : ℝ)| < s := by
  obtain ⟨k, hk⟩ := near_iff_distInt_le.mpr (le_refl (distInt y))
  exact ⟨k, hk.trans_lt h⟩

/-- A consecutive nonhit run forces one rational approximation at its initial denominator. -/
theorem exists_radix_approx_of_nonhits {b p t : ℕ} {z : ℝ}
    (hb : 2 ≤ b) (hpt : p ≤ t)
    (h : ∀ j : ℕ, p ≤ j → j ≤ t →
      distInt ((b : ℝ) ^ j * z) < 1 / ((b : ℝ) + 1)) :
    ∃ M : ℤ, |z - (M : ℝ) / (b : ℝ) ^ p| <
      (1 / ((b : ℝ) + 1)) / (b : ℝ) ^ t := by
  let s : ℝ := 1 / ((b : ℝ) + 1)
  have hbR : 0 < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have hscale : (b : ℝ) * s + s = 1 := by dsimp [s]; field_simp
  obtain ⟨M, hM⟩ := exists_int_of_distInt_lt (h p le_rfl hpt)
  refine ⟨M, ?_⟩
  have hrun (k : ℕ) (hk : p + k ≤ t) :
      |(b : ℝ) ^ (p+k) * z - (b : ℝ) ^ k * (M : ℝ)| < s := by
    induction k with
    | zero => simpa [s] using hM
    | succ k ih =>
      let m : ℤ := (b : ℤ) ^ k * M
      have hmcast : (m : ℝ) = (b : ℝ) ^ k * (M : ℝ) := by simp [m]
      have hm : |(b : ℝ) ^ (p+k) * z - (m : ℝ)| < s := by
        rw [hmcast]
        exact ih (by omega)
      obtain ⟨n, hn⟩ := exists_int_of_distInt_lt (h (p+(k+1)) (by omega) hk)
      have hdef :
          |(n : ℝ) - (b : ℝ) * (m : ℝ)| < 1 := calc
        _ = |(b : ℝ) * ((b : ℝ) ^ (p+k) * z - (m : ℝ)) -
          ((b : ℝ) ^ (p+(k+1)) * z - (n : ℝ))| := by
            rw [show p+(k+1) = (p+k)+1 by omega, pow_succ]
            congr 1
            ring
        _ ≤ (b : ℝ) * |(b : ℝ) ^ (p+k) * z - (m : ℝ)| +
          |(b : ℝ) ^ (p+(k+1)) * z - (n : ℝ)| := by
            have habs := abs_sub_le
              ((b : ℝ) * ((b : ℝ) ^ (p+k) * z - (m : ℝ))) (0 : ℝ)
              ((b : ℝ) ^ (p+(k+1)) * z - (n : ℝ))
            rw [sub_zero, zero_sub, abs_neg, abs_mul, abs_of_pos hbR] at habs
            exact habs
        _ < (b : ℝ) * s + s :=
          add_lt_add (mul_lt_mul_of_pos_left hm hbR) hn
        _ = 1 := hscale
      have hdefI : |n - (b : ℤ) * m| < 1 := by exact_mod_cast hdef
      have hnm : n = (b : ℤ) * m := by
        have h := abs_lt.mp hdefI
        omega
      have hncast : (n : ℝ) = (b : ℝ) ^ (k+1) * (M : ℝ) := by
        rw [hnm, Int.cast_mul, hmcast, pow_succ]
        push_cast
        ring
      simpa only [hncast] using hn
  have hh := hrun (t-p) (by omega)
  rw [show p+(t-p) = t by omega] at hh
  change |z - (M : ℝ) / (b : ℝ) ^ p| < s / (b : ℝ) ^ t
  rw [lt_div_iff₀ (pow_pos hbR _)]
  have hcancel : (M : ℝ) / (b : ℝ) ^ p * (b : ℝ) ^ t =
      (b : ℝ) ^ (t-p) * (M : ℝ) := by
    nth_rw 1 [show t = p+(t-p) by omega, pow_add]
    rw [← mul_assoc, div_mul_cancel₀ _ (pow_pos hbR p).ne']
    ring
  conv_lhs =>
    rw [← abs_of_pos (pow_pos hbR t), ← abs_mul, sub_mul, hcancel, mul_comm z]
  exact hh

/-- A radix approximation bound yields a hit from every start, including early indices. -/
theorem radixHitWait_of_radixApprox {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (ha : RadixApprox b (((b : ℝ) - 1) * x)) :
    ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 ≤ C ∧ RadixHitWait b x (1 + ε) C := by
  intro ε hε
  obtain ⟨c, hc, hevent⟩ := ha ε hε
  obtain ⟨p₀, hp₀⟩ := eventually_atTop.mp hevent
  let η : ℝ := 1 + ε
  have hη : 1 ≤ η := by dsimp [η]; linarith
  let s : ℝ := 1 / ((b : ℝ) + 1)
  have hb1 : 1 < (b : ℝ) := by exact_mod_cast (show 1 < b by omega)
  have hbR : 0 < (b : ℝ) := by linarith
  have hs : 0 < s := by dsimp [s]; positivity
  obtain ⟨H, hH⟩ := ((tendsto_pow_atTop_atTop_of_one_lt hb1).eventually_ge_atTop (s / c)).exists
  have hH' : s ≤ c * (b : ℝ) ^ H := by
    simpa [mul_comm] using (div_le_iff₀ hc).mp hH
  let endpoint (p : ℕ) : ℕ := ⌈η * (p : ℝ)⌉₊ + H
  have hh (p : ℕ) (hp : p₀ ≤ p) :
      ∃ t : ℕ, p ≤ t ∧ t ≤ endpoint p ∧
        s ≤ distInt ((b : ℝ) ^ t * (((b : ℝ) - 1) * x)) := by
    let q : ℕ := ⌈η * (p : ℝ)⌉₊
    have hceil : η * (p : ℝ) ≤ (q : ℝ) := Nat.le_ceil _
    have hpq : p ≤ q := by
      exact_mod_cast (calc (p : ℝ) = 1 * (p : ℝ) := by ring
                           _ ≤ η * (p : ℝ) := by gcongr
                           _ ≤ (q : ℝ) := hceil)
    have hp' : p ≤ endpoint p := hpq.trans (Nat.le_add_right q H)
    by_contra hn
    have hquiet (j : ℕ) (hj : p ≤ j) (hj' : j ≤ endpoint p) :
        distInt ((b : ℝ) ^ j * (((b : ℝ) - 1) * x)) < s :=
      lt_of_not_ge (fun hh => hn ⟨j, hj, hj', hh⟩)
    obtain ⟨M, hM⟩ := exists_radix_approx_of_nonhits hb hp' hquiet
    have hq : (b : ℝ) ^ (η * (p : ℝ)) ≤ (b : ℝ) ^ q := by
      rw [← Real.rpow_natCast]
      exact Real.rpow_le_rpow_of_exponent_le hb1.le hceil
    have hsmall : s / (b : ℝ) ^ endpoint p ≤ c * (b : ℝ) ^ (-(1 + ε) * (p : ℝ)) := by
      rw [show -(1+ε) * (p : ℝ) = -(η * (p : ℝ)) by dsimp [η]; ring,
        Real.rpow_neg hbR.le, ← div_eq_mul_inv]
      apply (div_le_div_iff₀ (pow_pos hbR _) (Real.rpow_pos_of_pos hbR _)).mpr
      calc
        _ ≤ (c * (b : ℝ) ^ H) * (b : ℝ) ^ q :=
          mul_le_mul hH' hq (Real.rpow_nonneg hbR.le _) (by positivity)
        _ = c * (b : ℝ) ^ endpoint p := by change _ = c * (b : ℝ) ^ (q+H); rw [pow_add]; ring
    exact (not_lt_of_ge (hp₀ p hp M)) (hM.trans_le hsmall)
  let C := η * (p₀ : ℝ) + (H : ℝ) + 1
  have hη0 : 0 ≤ η := by linarith
  refine ⟨C, by dsimp [C]; positivity, ?_⟩
  intro p
  obtain ⟨t, ht, hfit, hhit⟩ := hh (max p p₀) (le_max_right _ _)
  refine ⟨t, (le_max_left _ _).trans ht, ?_, hhit⟩
  have hmax : ((max p p₀ : ℕ) : ℝ) ≤ (p : ℝ) + (p₀ : ℝ) := by
    exact_mod_cast (show max p p₀ ≤ p + p₀ by omega)
  have hceil := Nat.ceil_lt_add_one (mul_nonneg hη0 (Nat.cast_nonneg (max p p₀)))
  have hprod := mul_le_mul_of_nonneg_left hmax hη0
  have hfitR : (t : ℝ) ≤ (endpoint (max p p₀) : ℝ) := by exact_mod_cast hfit
  dsimp only [endpoint] at hfitR
  rw [Nat.cast_add] at hfitR
  change (t : ℝ) ≤ η * (p : ℝ) + C
  dsimp [C]
  linarith only [hceil, hprod, hfitR]

/-- The approximation bound implies divergence of the squared-logarithmic gap mass. -/
theorem tendsto_radix_gap_of_radixApprox {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (ha : RadixApprox b (((b : ℝ) - 1) * x)) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_of_all_waits hb (radixHitWait_of_radixApprox hb ha)

/-! ## Fixed-cofactor approximation bounds -/

private theorem eventually_smoothBound_fixed_cofactor {x : ℝ} {b g : ℕ}
    (hb : 2 ≤ b) (hg : 0 < g) (hx : SmoothBound x) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ p : ℕ in atTop, ∀ M : ℤ,
      ((g * b ^ p : ℕ) : ℝ) ^ (-(1 + ε)) <
        |x - (M : ℝ) / ((g * b ^ p : ℕ) : ℝ)| := by
  let S := g.primeFactors ∪ b.primeFactors
  have hS : ∀ r ∈ S, Nat.Prime r := by
    intro r hr
    exact (Finset.mem_union.mp hr).elim Nat.prime_of_mem_primeFactors Nat.prime_of_mem_primeFactors
  have hgrow : Tendsto (fun p : ℕ => g * b ^ p) atTop atTop := by
    apply tendsto_atTop.mpr
    intro Q
    filter_upwards [(tendsto_pow_atTop_atTop_of_one_lt (show 1 < b by omega)).eventually_ge_atTop Q]
      with p hp
    exact hp.trans (Nat.le_mul_of_pos_left _ hg)
  filter_upwards [hgrow.eventually (hx S hS ε hε)] with p hp
  intro M
  have hsub : (g * b ^ p).primeFactors ⊆ S := by
    intro r hr
    obtain ⟨hprime, hdvd, _⟩ := Nat.mem_primeFactors.mp hr
    rcases hprime.dvd_mul.mp hdvd with hd | hd
    · exact Finset.mem_union_left _ (Nat.mem_primeFactors.mpr ⟨hprime, hd, hg.ne'⟩)
    · exact Finset.mem_union_right _ (Nat.mem_primeFactors.mpr
        ⟨hprime, hprime.dvd_of_dvd_pow hd, by omega⟩)
  exact hp hsub M

private theorem radixApprox_of_smoothBound_int_affine {b d : ℕ} {A B : ℤ} {x : ℝ}
    (hb : 2 ≤ b) (hd : 0 < d) (hA : A ≠ 0) (hx : SmoothBound x) :
    RadixApprox b (((A : ℝ) * x + (B : ℝ)) / (d : ℝ)) := by
  intro ε hε
  let g := A.natAbs
  have hg : 0 < g := Int.natAbs_pos.mpr hA
  have hgR : 0 < (g : ℝ) := by exact_mod_cast hg
  have hdR : 0 < (d : ℝ) := by exact_mod_cast hd
  have hbR : 0 < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have hgabs : (g : ℝ) = |(A : ℝ)| := by
    dsimp [g]
    rw [Nat.cast_natAbs, Int.cast_abs]
  have hsign : (A : ℝ) * (A.sign : ℝ) = (g : ℝ) := by
    rw [hgabs]
    exact_mod_cast Int.mul_sign_self A
  -- Clearing the common denominator leaves a fixed positive cofactor.
  refine ⟨((g : ℝ) / d) * (g : ℝ) ^ (-(1 + ε)), by positivity, ?_⟩
  filter_upwards [eventually_smoothBound_fixed_cofactor hb hg hx hε] with p hp
  intro M
  let P : ℤ := A.sign * ((d : ℤ) * M - B * (b : ℤ) ^ p)
  have h := hp P
  push_cast at h
  have herr :
      ((A : ℝ) * x + (B : ℝ)) / (d : ℝ) - (M : ℝ) / (b : ℝ) ^ p =
        ((A : ℝ) / d) * (x - (P : ℝ) / ((g : ℝ) * (b : ℝ) ^ p)) := by
    have hprod : (A : ℝ) * (P : ℝ) =
        (g : ℝ) * ((d : ℝ) * (M : ℝ) - (B : ℝ) * (b : ℝ) ^ p) := by
      dsimp [P]
      push_cast
      rw [← mul_assoc, hsign]
    field_simp [hdR.ne', hgR.ne', (pow_pos hbR p).ne'] at ⊢
    linear_combination hprod
  calc
    _ = ((g : ℝ) / d) * ((g : ℝ) * (b : ℝ) ^ p) ^ (-(1 + ε)) := by
      rw [Real.mul_rpow hgR.le (by positivity), mul_assoc,
        ← Real.rpow_natCast (b : ℝ) p, ← Real.rpow_mul hbR.le, mul_comm (p : ℝ)]
    _ ≤ ((g : ℝ) / d) * |x - (P : ℝ) / ((g : ℝ) * (b : ℝ) ^ p)| :=
      mul_le_mul_of_nonneg_left h.le (by positivity)
    _ = _ := by rw [herr, abs_mul, abs_div, ← hgabs, abs_of_pos hdR]

/-- Multiplying by a positive natural cofactor preserves the power-denominator bound. -/
theorem radixApprox_of_smoothBound_mul_nat {x : ℝ} {b g : ℕ}
    (hb : 2 ≤ b) (hg : 0 < g) (hx : SmoothBound x) :
    RadixApprox b ((g : ℝ) * x) := by
  have hg' : (g : ℤ) ≠ 0 := by exact_mod_cast hg.ne'
  simpa using radixApprox_of_smoothBound_int_affine (A := (g : ℤ)) (B := 0)
    hb Nat.one_pos hg' hx

/-- Any nonconstant rational-affine map preserves the power-denominator bound. -/
theorem radixApprox_of_smoothBound_affine {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (u v : ℚ) (hu : u ≠ 0) (hx : SmoothBound x) :
    RadixApprox b ((u : ℝ) * x + (v : ℝ)) := by
  have hnum : u.num ≠ 0 := Rat.num_ne_zero.mpr hu
  have hv : (v.den : ℤ) ≠ 0 := by exact_mod_cast v.den_ne_zero
  have h := radixApprox_of_smoothBound_int_affine
    (A := u.num * (v.den : ℤ)) (B := v.num * (u.den : ℤ)) (d := u.den * v.den)
    hb (Nat.mul_pos u.den_pos v.den_pos) (mul_ne_zero hnum hv) hx
  convert h using 1
  rw [Rat.cast_def u, Rat.cast_def v]
  push_cast
  have huR : (u.den : ℝ) ≠ 0 := by exact_mod_cast u.den_ne_zero
  have hvR : (v.den : ℝ) ≠ 0 := by exact_mod_cast v.den_ne_zero
  field_simp

/-- A rational-affine image also has the bound after multiplication by the lag cofactor. -/
theorem radixApprox_lag_of_smoothBound_affine {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (u v : ℚ) (hu : u ≠ 0) (hx : SmoothBound x) :
    RadixApprox b (((b : ℝ) - 1) * ((u : ℝ) * x + (v : ℝ))) := by
  let g := b - 1
  have hg : 0 < g := by dsimp [g]; omega
  have hgQ : (g : ℚ) ≠ 0 := by exact_mod_cast hg.ne'
  have hgR : (g : ℝ) = (b : ℝ) - 1 := by
    dsimp [g]
    exact_mod_cast Nat.cast_sub (R := ℝ) (show 1 ≤ b by omega)
  simpa only [Rat.cast_mul, Rat.cast_natCast, hgR, mul_add, mul_assoc] using
    radixApprox_of_smoothBound_affine hb ((g : ℚ) * u) ((g : ℚ) * v) (mul_ne_zero hgQ hu) hx

private theorem radixApprox_lag_of_smoothBound {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (hx : SmoothBound x) : RadixApprox b (((b : ℝ) - 1) * x) := by
  have h := radixApprox_of_smoothBound_mul_nat (g := b - 1) hb (by omega) hx
  simpa only [Nat.cast_sub (show 1 ≤ b by omega), Nat.cast_one] using h

/-- Smooth-denominator approximation forces divergence in every radix. -/
theorem tendsto_radix_gap_of_smoothBound {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (hx : SmoothBound x) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_of_radixApprox hb (radixApprox_lag_of_smoothBound hb hx)

/-- The discrepancy conclusion for nonconstant rational-affine images. -/
theorem tendsto_radix_gap_affine_of_smoothBound {b : ℕ} {x : ℝ} (hb : 2 ≤ b)
    (u v : ℚ) (hu : u ≠ 0) (hx : SmoothBound x) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b ((u : ℝ) * x + (v : ℝ)) N) /
        (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_of_radixApprox hb (radixApprox_lag_of_smoothBound_affine hb u v hu hx)

/-- The logarithm hypothesis gives the fixed-prime-support bound for each admissible triple. -/
theorem smoothBound_affine_log_of_logSmoothBound (hlog : LogSmoothBound)
    (s : ℚ) (hs : 0 < s) (hs₁ : s ≠ 1) (u : ℚ) (hu : u ≠ 0) (v : ℚ) :
    SmoothBound ((u : ℝ) * Real.log (s : ℝ) + (v : ℝ)) := by
  intro S _ ε hε
  exact eventually_atTop.mpr (hlog s hs hs₁ u hu v S ε hε)

private theorem smoothBound_log2_of_logSmoothBound (hlog : LogSmoothBound) :
    SmoothBound (Real.log (2 : ℝ)) := by
  simpa using smoothBound_affine_log_of_logSmoothBound hlog 2 (by norm_num) (by norm_num)
    1 (by norm_num) 0

/-- The discrepancy limit for rational-affine logarithms from the logarithm hypothesis. -/
theorem tendsto_radix_gap_of_logSmoothBound {b : ℕ} (hb : 2 ≤ b) (hlog : LogSmoothBound)
    (s : ℚ) (hs : 0 < s) (hs₁ : s ≠ 1) (u : ℚ) (hu : u ≠ 0) (v : ℚ) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b ((u : ℝ) * Real.log (s : ℝ) + (v : ℝ)) N) /
        (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_of_smoothBound hb (smoothBound_affine_log_of_logSmoothBound hlog s hs hs₁ u hu v)

theorem tendsto_radix_gap_log2_of_smoothBound {b : ℕ} (hb : 2 ≤ b)
    (hx : SmoothBound (Real.log (2 : ℝ))) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b (Real.log 2) N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_of_smoothBound hb hx

theorem tendsto_radix_gap_log2_of_logSmoothBound {b : ℕ} (hb : 2 ≤ b)
    (hlog : LogSmoothBound) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b (Real.log 2) N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_log2_of_smoothBound hb (smoothBound_log2_of_logSmoothBound hlog)

theorem tendsto_radix_gap_pi_of_smoothBound {b : ℕ} (hb : 2 ≤ b) (hx : SmoothBound Real.pi) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b Real.pi N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_of_smoothBound hb hx

theorem tendsto_radix_gap_pi_affine_of_smoothBound {b : ℕ} (hb : 2 ≤ b)
    (u v : ℚ) (hu : u ≠ 0) (hx : SmoothBound Real.pi) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b ((u : ℝ) * Real.pi + (v : ℝ)) N) /
        (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_affine_of_smoothBound hb u v hu hx

/-! ## Counts from every-start waiting bounds -/

/-- Every start admits a hit with arbitrarily small excess slope and a fixed overhead. -/
def EveryStartHitWait (A : Set ℕ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 ≤ C ∧
    ∀ p : ℕ, ∃ t ∈ A, p ≤ t ∧ (t : ℝ) ≤ (1 + ε) * (p : ℝ) + C

/-- The number of hits in the inclusive prefix from zero through `N`. -/
noncomputable def hitCount (A : Set ℕ) (N : ℕ) : ℕ := by
  classical
  exact ((range (N + 1)).filter fun n => n ∈ A).card

private theorem exists_geometric_hits {A : Set ℕ} (hA : EveryStartHitWait A)
    {r : ℝ} (hr : 1 < r) :
    ∃ D : ℝ, 0 < D ∧ ∀ p : ℕ, ∃ f : ℕ → ℕ, StrictMono f ∧
      ∀ k : ℕ, f k ∈ A ∧ p ≤ f k ∧
        (f k : ℝ) + D ≤ r ^ (k + 1) * ((p : ℝ) + D) := by
  obtain ⟨C, hC, hw⟩ := hA (r - 1) (sub_pos.mpr hr)
  rw [show 1 + (r - 1) = r by ring] at hw
  choose next hnext using hw
  -- This shift absorbs both the overhead and the restart one index later.
  let D : ℝ := (r + C) / (r - 1)
  have hr₀ : 0 < r := zero_lt_one.trans hr
  have hD : 0 < D := div_pos (add_pos_of_pos_of_nonneg hr₀ hC) (sub_pos.mpr hr)
  have hDr : r + C + D = r * D := by
    have h := div_mul_cancel₀ (r + C) (sub_pos.mpr hr).ne'
    change D * (r - 1) = _ at h
    linarith only [h]
  refine ⟨D, hD, fun p => ?_⟩
  let f : ℕ → ℕ := Nat.rec (next p) (fun _ t => next (t + 1))
  have hf : StrictMono f := strictMono_nat_of_lt_succ fun k =>
    (Nat.lt_succ_self (f k)).trans_le (hnext (f k + 1)).2.1
  have hmem (k : ℕ) : f k ∈ A := by
    cases k with
    | zero => exact (hnext p).1
    | succ k => exact (hnext (f k + 1)).1
  refine ⟨f, hf, fun k => ⟨hmem k, (hnext p).2.1.trans (hf.monotone (Nat.zero_le k)), ?_⟩⟩
  induction k with
  | zero =>
      have h : Nat.cast (f 0) ≤ r * (p : ℝ) + C := (hnext p).2.2
      simp only [Nat.zero_add, pow_one]
      linarith only [h, hDr, hr₀]
  | succ k ih =>
      have h : Nat.cast (f (k + 1)) ≤ r * (Nat.cast (f k) + 1) + C := by
        simpa only [Nat.cast_add, Nat.cast_one] using (hnext (f k + 1)).2.2
      calc
        _ ≤ r * (Nat.cast (f k) + D) := by linarith only [h, hDr]
        _ ≤ r * (r ^ (k + 1) * ((p : ℝ) + D)) :=
          mul_le_mul_of_nonneg_left ih hr₀.le
        _ = _ := by rw [pow_succ r (k + 1)]; ac_rfl

/-- Arbitrarily small excess waiting slopes force superlogarithmic prefix counts. -/
theorem tendsto_hitCount_div_log {A : Set ℕ} (hA : EveryStartHitWait A) :
    Tendsto (fun N : ℕ => (hitCount A N : ℝ) / Real.log (N : ℝ)) atTop atTop := by
  classical
  refine tendsto_atTop.mpr fun a => ?_
  let K := max a 0 + 1
  have hK : 0 < K := by dsimp [K]; positivity
  let r := Real.exp (1 / K)
  have hr : 1 < r := Real.one_lt_exp_iff.mpr (by positivity)
  obtain ⟨D, hD, h⟩ := exists_geometric_hits hA hr
  obtain ⟨f, hf, hfit⟩ := h 0
  have hlog := Real.tendsto_log_atTop.comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  filter_upwards [eventually_ge_atTop (2 : ℕ),
    hlog.eventually_ge_atTop (1 + K * Real.log D)] with N hN hlarge
  change 1 + K * Real.log D ≤ Real.log (N : ℝ) at hlarge
  let k := hitCount A N
  have hNpos : 0 < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hln : 0 < Real.log (N : ℝ) := Real.log_pos (by exact_mod_cast (show 1 < N by omega))
  have hbound : (N : ℝ) < r ^ (k + 1) * D := by
    by_contra! hsmall
    have hsub : (range (k + 1)).image f ⊆ (range (N + 1)).filter (fun n => n ∈ A) := by
      intro n hn
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hn
      have hle : i ≤ k := by have := mem_range.mp hi; omega
      have hpow : r ^ (i + 1) * D ≤ r ^ (k + 1) * D :=
        mul_le_mul_of_nonneg_right (pow_le_pow_right₀ hr.le
        (Nat.succ_le_succ hle)) hD.le
      have hiN : (f i : ℝ) ≤ (N : ℝ) := by
        have h' := (hfit i).2.2
        simp only [Nat.cast_zero, zero_add] at h'
        linarith only [h', hpow, hsmall, hD]
      have hiN' : f i ≤ N := by exact_mod_cast hiN
      exact mem_filter.mpr ⟨mem_range.mpr (by omega), (hfit i).1⟩
    have hc := card_le_card hsub
    rw [card_image_of_injective _ hf.injective, card_range] at hc
    change k + 1 ≤ k at hc
    omega
  have hlogBound := Real.log_lt_log hNpos hbound
  rw [Real.log_mul (pow_pos (zero_lt_one.trans hr) _).ne' hD.ne',
    Real.log_pow, Real.log_exp, Nat.cast_add, Nat.cast_one] at hlogBound
  have hm := mul_lt_mul_of_pos_right hlogBound hK
  rw [add_mul, mul_assoc, one_div_mul_cancel hK.ne', mul_one] at hm
  have ha := mul_le_mul_of_nonneg_right (le_max_left a 0) hln.le
  apply (le_div_iff₀ hln).mpr
  have hh : (max a 0) * Real.log (N : ℝ) = K * Real.log (N : ℝ) - Real.log (N : ℝ) := by
    dsimp [K]
    ring
  rw [hh] at ha
  change _ ≤ (k : ℝ)
  linarith only [hm, hlarge, ha]

/-- Every sufficiently late open-left proportional window contains any prescribed number of hits. -/
theorem tendsto_proportional_window_hits {A : Set ℕ} (hA : EveryStartHitWait A)
    {η : ℝ} (hη : 0 < η) (m : ℕ) :
    ∀ᶠ T : ℝ in atTop, ∃ S : Finset ℕ, S.card = m ∧
      ∀ n ∈ S, n ∈ A ∧ T < (n : ℝ) ∧ (n : ℝ) ≤ (1 + η) * T := by
  cases m with
  | zero =>
      exact Eventually.of_forall fun _ => ⟨∅, rfl, by simp⟩
  | succ m =>
      let l : ℝ := 1 + η / 2
      have hl : 1 < l := by dsimp [l]; linarith
      let r := Real.exp (Real.log l / (m + 1 : ℕ))
      have hr : 1 < r := Real.one_lt_exp_iff.mpr
        (div_pos (Real.log_pos hl) (by positivity))
      have hrpow : r ^ (m + 1) = l := by
        dsimp [r]
        rw [← Real.exp_nat_mul, mul_div_cancel₀ _ (by positivity),
          Real.exp_log (zero_lt_one.trans hl)]
      obtain ⟨D, hD, h⟩ := exists_geometric_hits hA hr
      filter_upwards [eventually_ge_atTop (0 : ℝ),
        eventually_ge_atTop (l * (1 + D) / (η / 2))] with T hT hlarge
      let p := ⌊T⌋₊ + 1
      have hp : T < (p : ℝ) := by simpa [p] using Nat.lt_floor_add_one T
      have hp' : (p : ℝ) ≤ T + 1 := by
        simpa [p] using add_le_add_right (Nat.floor_le hT) 1
      obtain ⟨f, hf, hfit⟩ := h p
      refine ⟨(range (m + 1)).image f, by simp [card_image_of_injective, hf.injective], ?_⟩
      intro n hn
      obtain ⟨k, hk, rfl⟩ := mem_image.mp hn
      have hkm : k + 1 ≤ m + 1 := mem_range.mp hk
      obtain ⟨hmem, hpf, hupper⟩ := hfit k
      refine ⟨hmem, hp.trans_le (by exact_mod_cast hpf), ?_⟩
      have hpow := pow_le_pow_right₀ hr.le hkm
      rw [hrpow] at hpow
      have hs : l * (1 + D) ≤ T * (η / 2) :=
        (div_le_iff₀ (half_pos hη)).mp hlarge
      calc
        _ ≤ r ^ (k + 1) * ((p : ℝ) + D) := by linarith only [hupper, hD]
        _ ≤ l * (T + 1 + D) := mul_le_mul hpow (add_le_add_left hp' D)
          (by positivity) (zero_lt_one.trans hl).le
        _ ≤ _ := by dsimp [l] at hs ⊢; linarith only [hs]

/-! ## Base-four lag hits -/

/-- Base-four starts whose lag-one circular displacement is at least one fifth. -/
def Base4LagHits (x : ℝ) : Set ℕ :=
  {n | 1 / 5 ≤ distInt (3 * (4 : ℝ) ^ n * x)}

theorem base4LagHitWait_of_smoothBound {x : ℝ} (hx : SmoothBound x) :
    EveryStartHitWait (Base4LagHits x) := by
  intro ε hε
  have hb : 2 ≤ (4 : ℕ) := by norm_num
  obtain ⟨C, hC, hwait⟩ := radixHitWait_of_radixApprox hb
    (radixApprox_lag_of_smoothBound hb hx) ε hε
  refine ⟨C, hC, fun p => ?_⟩
  obtain ⟨t, hpt, ht, hhit⟩ := hwait p
  refine ⟨t, ?_, hpt, ht⟩
  change 1 / 5 ≤ distInt (3 * (4 : ℝ) ^ t * x)
  norm_num at hhit
  simpa only [mul_left_comm, mul_assoc] using hhit

theorem tendsto_base4LagHitCount_div_log_of_smoothBound {x : ℝ} (hx : SmoothBound x) :
    Tendsto (fun N : ℕ => (hitCount (Base4LagHits x) N : ℝ) / Real.log (N : ℝ))
      atTop atTop :=
  tendsto_hitCount_div_log (base4LagHitWait_of_smoothBound hx)

theorem tendsto_base4LagHitCount_div_log_log2_of_logSmoothBound (hlog : LogSmoothBound) :
    Tendsto (fun N : ℕ => (hitCount (Base4LagHits (Real.log 2)) N : ℝ) / Real.log (N : ℝ))
      atTop atTop :=
  tendsto_base4LagHitCount_div_log_of_smoothBound (smoothBound_log2_of_logSmoothBound hlog)

theorem tendsto_base4Lag_proportional_window_hits_of_smoothBound {x : ℝ} (hx : SmoothBound x)
    {η : ℝ} (hη : 0 < η) (m : ℕ) :
    ∀ᶠ T : ℝ in atTop, ∃ S : Finset ℕ, S.card = m ∧
      ∀ n ∈ S, n ∈ Base4LagHits x ∧ T < (n : ℝ) ∧ (n : ℝ) ≤ (1 + η) * T :=
  tendsto_proportional_window_hits (base4LagHitWait_of_smoothBound hx) hη m

theorem tendsto_base4Lag_proportional_window_hits_log2_of_logSmoothBound (hlog : LogSmoothBound)
    {η : ℝ} (hη : 0 < η) (m : ℕ) :
    ∀ᶠ T : ℝ in atTop, ∃ S : Finset ℕ, S.card = m ∧
      ∀ n ∈ S, n ∈ Base4LagHits (Real.log 2) ∧ T < (n : ℝ) ∧ (n : ℝ) ≤ (1 + η) * T :=
  tendsto_base4Lag_proportional_window_hits_of_smoothBound
    (smoothBound_log2_of_logSmoothBound hlog) hη m

/-- The base-four lag hits diverge in the windows from `q / 2` to `⌊5q / 8⌋`. -/
theorem tendsto_base4Lag_Wq_hits_of_smoothBound {x : ℝ} (hx : SmoothBound x) (m : ℕ) :
    ∀ᶠ q : ℕ in atTop, ∃ S : Finset ℕ, S.card = m ∧
      ∀ n ∈ S, n ∈ Base4LagHits x ∧ (q : ℝ) / 2 < (n : ℝ) ∧ n ≤ ⌊5 * (q : ℝ) / 8⌋₊ := by
  have htop : Tendsto (fun q : ℕ => (q : ℝ) / 2) atTop atTop :=
    tendsto_natCast_atTop_atTop.atTop_div_const (by norm_num)
  filter_upwards [htop.eventually
    (tendsto_base4Lag_proportional_window_hits_of_smoothBound hx
      (η := 1 / 4) (by norm_num) m)] with q hq
  obtain ⟨S, hcard, hS⟩ := hq
  refine ⟨S, hcard, fun n hn => ?_⟩
  obtain ⟨ha, hleft, hright⟩ := hS n hn
  exact ⟨ha, hleft, Nat.le_floor (by linarith only [hright])⟩

theorem tendsto_base4Lag_Wq_hits_log2_of_logSmoothBound (hlog : LogSmoothBound) (m : ℕ) :
    ∀ᶠ q : ℕ in atTop, ∃ S : Finset ℕ, S.card = m ∧
      ∀ n ∈ S, n ∈ Base4LagHits (Real.log 2) ∧ (q : ℝ) / 2 < (n : ℝ) ∧
        n ≤ ⌊5 * (q : ℝ) / 8⌋₊ :=
  tendsto_base4Lag_Wq_hits_of_smoothBound (smoothBound_log2_of_logSmoothBound hlog) m

/-! ## The stronger base-four threshold -/

private theorem distInt_neg_eq (y : ℝ) : distInt (-y) = distInt y :=
  le_antisymm
    (near_iff_distInt_le.mp (Phase18Synthetic.near_neg.mpr (near_iff_distInt_le.mpr le_rfl)))
    (near_iff_distInt_le.mp (Phase18Synthetic.near_neg.mp (near_iff_distInt_le.mpr le_rfl)))

private theorem distInt_nat_mul_distInt (m : ℕ) (y : ℝ) :
    distInt ((m : ℝ) * y) = distInt ((m : ℝ) * distInt y) := by
  obtain ⟨M, hM⟩ := near_iff_distInt_le.mpr (le_refl (distInt y))
  have hM' : distInt y = |y - (M : ℝ)| :=
    le_antisymm (near_iff_distInt_le.mp ⟨M, le_rfl⟩) hM
  have hsub : (m : ℝ) * y - (((m : ℤ) * M : ℤ) : ℝ) =
      (m : ℝ) * (y - (M : ℝ)) := by push_cast; ring
  conv_lhs =>
    rw [← show distInt ((m : ℝ) * y - (((m : ℤ) * M : ℤ) : ℝ)) =
      distInt ((m : ℝ) * y) by simp only [distInt, Int.fract_sub_intCast], hsub]
  rw [hM']
  rcases le_total 0 (y - (M : ℝ)) with h | h
  · rw [abs_of_nonneg h]
  · rw [abs_of_nonpos h, mul_neg, distInt_neg_eq]

private theorem distInt_four_mul {y : ℝ} (h : distInt y < 4 / 17) :
    distInt (4 * y) = min (4 * distInt y) (1 - 4 * distInt y) := by
  have h₀ : 0 ≤ distInt y :=
    le_min (Int.fract_nonneg _) (sub_nonneg.mpr (Int.fract_lt_one _).le)
  have hm := distInt_nat_mul_distInt 4 y
  norm_num only [Nat.cast_ofNat] at hm
  rw [hm, distInt, Int.fract_eq_self.mpr ⟨by positivity, by linarith only [h]⟩]

private theorem distInt_five_mul_lt {y : ℝ}
    (hlo : 13 / 68 < distInt y) (hhi : distInt y < 4 / 17) :
    distInt (5 * y) < 1 / 5 := by
  have hm := distInt_nat_mul_distInt 5 y
  norm_num only [Nat.cast_ofNat] at hm
  rw [hm]
  have h : distInt (5 * distInt y) ≤ |5 * distInt y - 1| :=
    near_iff_distInt_le.mp ⟨1, by rw [Int.cast_one]⟩
  exact h.trans_lt (abs_lt.mpr ⟨by linarith only [hlo], by linarith only [hhi]⟩)

private theorem quiet_fold_run {z : ℝ} {q t : ℕ}
    (hqt : q ≤ t) (hstart : 1 / 5 ≤ distInt ((4 : ℝ) ^ q * z))
    (hquiet : ∀ j : ℕ, q ≤ j → j ≤ t + 1 → distInt ((4 : ℝ) ^ j * z) < 4 / 17) :
    distInt (5 * ((4 : ℝ) ^ t * z)) < 1 / 5 := by
  let a (j : ℕ) := distInt ((4 : ℝ) ^ j * z)
  have step (j : ℕ) (hqj : q ≤ j) (hjt : j ≤ t + 1) :
      a (j + 1) = min (4 * a j) (1 - 4 * a j) := by
    simp only [a]
    rw [pow_succ, show (4 : ℝ) ^ j * 4 * z = 4 * ((4 : ℝ) ^ j * z) by ring]
    exact distInt_four_mul (hquiet j hqj hjt)
  have fold (j : ℕ) (hqj : q ≤ j) (hjt : j ≤ t + 1) (hj : 1 / 8 < a j) :
      a (j + 1) = 1 - 4 * a j := by
    rw [step j hqj hjt, min_eq_right (by linarith only [hj])]
  have stays (k : ℕ) (hk : q + k ≤ t) : 1 / 8 < a (q + k) := by
    induction k with
    | zero =>
        change 1 / 5 ≤ a q at hstart
        simpa only [Nat.add_zero] using (show 1 / 8 < a q by linarith only [hstart])
    | succ k ih =>
        have hf := fold (q + k) (by omega) (by omega) (ih (by omega))
        have ha : a (q + k) < 4 / 17 := hquiet _ (by omega) (by omega)
        have hn : a (q + k + 1 + 1) < 4 / 17 := hquiet _ (by omega) (by omega)
        have hnstep := step (q + k + 1) (by omega) (by omega)
        change 1 / 8 < a (q + k + 1)
        -- After a fold the next distance exceeds 1/17, so multiplication would escape.
        by_contra! hnsmall
        rw [min_eq_left (by linarith only [hnsmall])] at hnstep
        linarith only [hf, ha, hn, hnstep]
  have ht := stays (t - q) (by omega)
  rw [show q + (t - q) = t by omega] at ht
  have hfold := fold t hqt (by omega) ht
  have hnext : a (t + 1) < 4 / 17 := hquiet _ (by omega) (by omega)
  exact distInt_five_mul_lt (by change 13 / 68 < a t; linarith only [hfold, hnext])
    (hquiet t hqt (by omega))

/-- Base-four starts whose lag-one circular displacement is at least four seventeenths. -/
def Base4FoldedLagHits (x : ℝ) : Set ℕ :=
  {n | 4 / 17 ≤ distInt (3 * (4 : ℝ) ^ n * x)}

/-- Smooth-denominator bounds yield every-start waits at the four-seventeenths threshold. -/
theorem base4FoldedLagHitWait_of_smoothBound {x : ℝ} (hx : SmoothBound x) :
    EveryStartHitWait (Base4FoldedLagHits x) := by
  intro ε hε
  let δ := min (ε / 4) 1
  have hδ : 0 < δ := lt_min (by positivity) zero_lt_one
  have hδε : δ ≤ ε / 4 := min_le_left _ _
  have hδ₁ : δ ≤ 1 := min_le_right _ _
  have hrate : (1 + δ) * (1 + δ) ≤ 1 + ε := by nlinarith only [hδε, mul_nonneg hδ.le (sub_nonneg.mpr hδ₁)]
  obtain ⟨C, hC, hw⟩ := base4LagHitWait_of_smoothBound hx δ hδ
  have ha : RadixApprox 4 (((4 : ℝ) - 1) * (5 * x)) := by
    convert radixApprox_of_smoothBound_mul_nat (b := 4) (g := 15)
      (by norm_num) (by norm_num) hx using 1
    norm_num
    ring
  obtain ⟨D, hD, hw'⟩ := radixHitWait_of_radixApprox (by norm_num) ha δ hδ
  refine ⟨(1 + δ) * C + D + 1, by positivity, fun p => ?_⟩
  obtain ⟨q, hq, hpq, hqfit⟩ := hw p
  obtain ⟨t, hqt, htfit, ht⟩ := hw' q
  have hqin : 1 / 5 ≤ distInt ((4 : ℝ) ^ q * (3 * x)) := by
    change 1 / 5 ≤ distInt (3 * (4 : ℝ) ^ q * x) at hq
    rwa [show (4 : ℝ) ^ q * (3 * x) = 3 * (4 : ℝ) ^ q * x by ring]
  have htin : 1 / 5 ≤ distInt (5 * ((4 : ℝ) ^ t * (3 * x))) := by
    norm_num at ht
    rwa [show 5 * ((4 : ℝ) ^ t * (3 * x)) = (4 : ℝ) ^ t * (3 * (5 * x)) by ring]
  have hex : ∃ j ∈ Base4FoldedLagHits x, p ≤ j ∧ j ≤ t + 1 := by
    by_contra hn
    have hquiet (j : ℕ) (hqj : q ≤ j) (hjt : j ≤ t + 1) :
        distInt ((4 : ℝ) ^ j * (3 * x)) < 4 / 17 := by
      apply lt_of_not_ge
      intro hj
      refine hn ⟨j, ?_, hpq.trans hqj, hjt⟩
      change 4 / 17 ≤ distInt (3 * (4 : ℝ) ^ j * x)
      rwa [show 3 * (4 : ℝ) ^ j * x = (4 : ℝ) ^ j * (3 * x) by ring]
    exact (not_lt_of_ge htin) (quiet_fold_run hqt hqin hquiet)
  obtain ⟨j, hj, hpj, hjt⟩ := hex
  have hjtR : (j : ℝ) ≤ (t : ℝ) + 1 := by exact_mod_cast hjt
  refine ⟨j, hj, hpj, ?_⟩
  have hscale := mul_le_mul_of_nonneg_left hqfit (show 0 ≤ 1 + δ by positivity)
  have hrate' := mul_le_mul_of_nonneg_right hrate (Nat.cast_nonneg p)
  linarith only [hjtR, htfit, hscale, hrate']

/-! ## Explicit radices for the named constants -/

theorem tendsto_radix_gap_log2_base2_of_logSmoothBound (h : LogSmoothBound) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy 2 (Real.log 2) N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_log2_of_logSmoothBound (by norm_num) h

theorem tendsto_radix_gap_pi_base2_of_smoothBound (h : SmoothBound Real.pi) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy 2 Real.pi N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_pi_of_smoothBound (by norm_num) h

theorem tendsto_radix_gap_log2_base3_of_logSmoothBound (h : LogSmoothBound) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy 3 (Real.log 2) N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_log2_of_logSmoothBound (by norm_num) h

theorem tendsto_radix_gap_pi_base3_of_smoothBound (h : SmoothBound Real.pi) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy 3 Real.pi N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_pi_of_smoothBound (by norm_num) h

theorem tendsto_radix_gap_log2_base4_of_logSmoothBound (h : LogSmoothBound) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy 4 (Real.log 2) N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_log2_of_logSmoothBound (by norm_num) h

theorem tendsto_radix_gap_pi_base4_of_smoothBound (h : SmoothBound Real.pi) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy 4 Real.pi N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_pi_of_smoothBound (by norm_num) h

theorem tendsto_radix_gap_log2_base10_of_logSmoothBound (h : LogSmoothBound) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy 10 (Real.log 2) N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_log2_of_logSmoothBound (by norm_num) h

theorem tendsto_radix_gap_pi_base10_of_smoothBound (h : SmoothBound Real.pi) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy 10 Real.pi N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_pi_of_smoothBound (by norm_num) h

theorem tendsto_radix_gap_log2_base16_of_logSmoothBound (h : LogSmoothBound) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy 16 (Real.log 2) N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_log2_of_logSmoothBound (by norm_num) h

theorem tendsto_radix_gap_pi_base16_of_smoothBound (h : SmoothBound Real.pi) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy 16 Real.pi N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_pi_of_smoothBound (by norm_num) h

end NormalityChecker.Phase60AllRadixDiscrepancy
