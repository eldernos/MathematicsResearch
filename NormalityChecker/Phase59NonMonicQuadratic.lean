module

public import NormalityChecker.Phase58AllRadixQuadratic
public import NormalityChecker.Phase58SaturationEndpoint
public import NormalityChecker.ConvergenceDynamics
public import NormalityChecker.DigitMassTransfer
public import Mathlib.Algebra.Polynomial.SpecificDegree

/-! # Phase 59: paired digit bounds for non-monic quadratic roots

An integer multiplier increases the weight of each input digit by at most its
maximum one-digit weight. An initial whole-digit shift pays for the terminal
carry and preserves the strict thresholds for both orientations at common cuts.
-/

@[expose] public section

open Filter Finset Real
open scoped BigOperators Topology

namespace NormalityChecker.Phase59NonMonicQuadratic

open SimpleNormalityKernel Phase57QuadraticFamily Phase58AllRadixQuadratic
  Phase58SaturationEndpoint ConvergenceDynamics DigitMassTransfer

/-- The largest base-`b` weight of a single nonzero digit multiplied by `m`. -/
def mulWeight (b m : ℕ) : ℕ :=
  (Ico 1 b).sup fun d => nonzeroDigits b (m * d)

/-- The largest base-`b` weight of a terminal carry under multiplication by `m`. -/
def carryWeight (b m : ℕ) : ℕ :=
  (range m).sup fun j => nonzeroDigits b j

/-- The first `n` fractional digits viewed as a single natural numeral. -/
noncomputable def prefixValue (b : ℕ) (z : ℝ) (n : ℕ) : ℕ := wordAt b n z 0

/-- The two oriented counts exceed a threshold at the same cut. -/
def pairedExceeds (b : ℕ) (x x' : ℝ) (f : ℕ → ℝ) (N : ℕ) : Prop :=
  f N < (nonzeroCount b x N : ℝ) ∧ f N < (nonmaxCount b x' N : ℝ)

noncomputable def radixThreshold (b : ℕ) (N : ℕ) : ℝ :=
  sqrt ((23 : ℝ) / 20 * radixK b) * sqrt (N : ℝ)

noncomputable def binaryThreshold (N : ℕ) : ℝ :=
  leadingConstant * sqrt (N : ℝ) + overshootConstant * (N : ℝ) ^ (1 / 10 : ℝ)

theorem nonzeroDigits_mod_pow_le {b : ℕ} (hb : 2 ≤ b) (u N : ℕ) :
    nonzeroDigits b (u % b ^ N) ≤ nonzeroDigits b u := by
  induction N generalizing u with
  | zero => simp [Nat.mod_one]
  | succ N ih =>
    rw [pow_succ, Nat.mul_comm (b ^ N) b,
      nonzeroDigits_eq hb (u % (b * b ^ N)), nonzeroDigits_eq hb u,
      Nat.mod_mul_right_mod, Nat.mod_mul_right_div_self]
    exact Nat.add_le_add_left (ih (u / b)) _

private theorem nonzeroDigits_pos {b u : ℕ} (hb : 2 ≤ b) (hu : 0 < u) :
    0 < nonzeroDigits b u := by
  induction u using Nat.strong_induction_on with
  | ind u ih =>
    rw [nonzeroDigits_eq hb]
    by_cases hmod : u % b = 0
    · have hdiv : 0 < u / b := by
        by_contra! hz
        have he := Nat.div_add_mod u b
        rw [Nat.eq_zero_of_le_zero hz, hmod, mul_zero, add_zero] at he
        omega
      simpa [hmod] using ih (u / b) (Nat.div_lt_self hu (by omega)) hdiv
    · simp [hmod]

private theorem nonzeroDigits_le_length (b u : ℕ) :
    nonzeroDigits b u ≤ (Nat.digits b u).length := List.length_filter_le _ _

theorem mulWeight_pos {b m : ℕ} (hb : 2 ≤ b) (hm : 0 < m) : 0 < mulWeight b m := by
  have hd : 1 ∈ Ico 1 b := mem_Ico.mpr ⟨le_rfl, by omega⟩
  have h := le_sup (f := fun d => nonzeroDigits b (m * d)) hd
  rw [mul_one] at h
  exact (nonzeroDigits_pos hb hm).trans_le h

theorem mulWeight_le_clog {b m : ℕ} (hb : 2 ≤ b) (hm : 0 < m) :
    mulWeight b m ≤ Nat.clog b m + 1 := by
  apply Finset.sup_le
  intro d hd
  have h := Nat.le_pow_clog (by omega : 1 < b) m
  have hlt : m * d < b ^ (Nat.clog b m + 1) := by
    rw [pow_succ]
    exact (Nat.mul_lt_mul_of_pos_left (mem_Ico.mp hd).2 hm).trans_le
      (Nat.mul_le_mul_right b h)
  exact (nonzeroDigits_le_length _ _).trans
    ((Nat.digits_length_le_iff (by omega : 1 < b) _).2 hlt)

@[simp] theorem mulWeight_one {b : ℕ} (hb : 2 ≤ b) : mulWeight b 1 = 1 :=
  le_antisymm (by simpa using mulWeight_le_clog hb (m := 1) (by decide))
    (mulWeight_pos hb (by decide))

@[simp] theorem carryWeight_one (b : ℕ) : carryWeight b 1 = 0 := by
  simp [carryWeight, range_one]

theorem mulWeight_binary (m : ℕ) : mulWeight 2 m = nonzeroDigits 2 m := by
  have h : Ico (1 : ℕ) 2 = {1} := by decide
  simp [mulWeight, h]

@[simp] theorem prefixValue_zero (b : ℕ) (z : ℝ) : prefixValue b z 0 = 0 := by
  have h := wordAt_eq_prefix_sub b 0 z 0
  simpa [prefixValue] using h

theorem prefixValue_succ (b : ℕ) (z : ℝ) (n : ℕ) :
    prefixValue b z (n + 1) = b * prefixValue b z n + wordAt b 1 z n := by
  have h := wordAt_eq_prefix_sub b (n + 1) z 0
  have h₀ := wordAt_eq_prefix_sub b n z 0
  have hd := wordAt_eq_prefix_sub b 1 z n
  simp only [Nat.zero_add] at h h₀
  simp only [pow_one] at hd
  have he : (wordAt b (n + 1) z 0 : ℤ) =
      (b : ℤ) * (wordAt b n z 0 : ℤ) + (wordAt b 1 z n : ℤ) := by
    rw [h, h₀, hd, pow_succ]
    ring
  unfold prefixValue
  exact_mod_cast he

private theorem nonzeroCount_succ (b : ℕ) (z : ℝ) (n : ℕ) :
    nonzeroCount b z (n + 1) = nonzeroCount b z n + (if wordAt b 1 z n = 0 then 0 else 1) := by
  classical
  by_cases h : wordAt b 1 z n = 0
  · simp [nonzeroCount, digitCount, range_add_one, filter_insert, h]
  · simp [nonzeroCount, digitCount, range_add_one, filter_insert, h]

theorem nonzeroDigits_prefixValue {b : ℕ} (hb : 2 ≤ b) (z : ℝ) (n : ℕ) :
    nonzeroDigits b (prefixValue b z n) = nonzeroCount b z n := by
  induction n with
  | zero => simp [nonzeroCount, digitCount]
  | succ n ih =>
    have hd : wordAt b 1 z n < b := by simpa using wordAt_lt (by omega : 1 ≤ b) 1 z n
    rw [prefixValue_succ, nonzeroDigits_mul_add hb _ _ hd, ih, nonzeroCount_succ, add_comm]

private theorem prefixValue_cast (b : ℕ) (z : ℝ) (n : ℕ) :
    (prefixValue b z n : ℤ) = ⌊(b : ℝ) ^ n * z⌋ - (b : ℤ) ^ n * ⌊z⌋ := by
  simpa [prefixValue, intPrefix] using wordAt_eq_prefix_sub b n z 0

private theorem prefixValue_mul {b m : ℕ} (hb : 2 ≤ b) (hm : 0 < m) (z : ℝ) (n : ℕ) :
    ∃ j < m, prefixValue b ((m : ℝ) * z) n = (m * prefixValue b z n + j) % b ^ n := by
  let r := Int.fract ((b : ℝ) ^ n * z)
  let j := ⌊(m : ℝ) * r⌋₊
  have hr₀ : 0 ≤ r := Int.fract_nonneg _
  have hr₁ : r < 1 := Int.fract_lt_one _
  have hmR : (0 : ℝ) < m := Nat.cast_pos.mpr hm
  have hj : j < m := (Nat.floor_lt (mul_nonneg hmR.le hr₀)).mpr
    (by simpa only [mul_one] using mul_lt_mul_of_pos_left hr₁ hmR)
  have hsplit : (b : ℝ) ^ n * ((m : ℝ) * z) =
      (m : ℝ) * r + ((((m : ℤ) * ⌊(b : ℝ) ^ n * z⌋) : ℤ) : ℝ) := by
    simp only [r, Int.fract, Int.cast_mul, Int.cast_natCast]
    ring
  have hfloor : ⌊(b : ℝ) ^ n * ((m : ℝ) * z)⌋ = (j : ℤ) + (m : ℤ) * ⌊(b : ℝ) ^ n * z⌋ := by
    rw [hsplit, Int.floor_add_intCast, Int.natCast_floor_eq_floor (mul_nonneg hmR.le hr₀)]
  have hdecomp : (prefixValue b ((m : ℝ) * z) n : ℤ) =
      ((m * prefixValue b z n + j : ℕ) : ℤ) +
        (b : ℤ) ^ n * ((m : ℤ) * ⌊z⌋ - ⌊(m : ℝ) * z⌋) := by
    push_cast
    rw [prefixValue_cast, prefixValue_cast, hfloor]
    ring
  have hlt : prefixValue b ((m : ℝ) * z) n < b ^ n := wordAt_lt (by omega) n _ 0
  have hltZ : (prefixValue b ((m : ℝ) * z) n : ℤ) < (b : ℤ) ^ n := by exact_mod_cast hlt
  have hrem := congrArg (fun u : ℤ => u % ((b ^ n : ℕ) : ℤ)) hdecomp
  push_cast at hrem
  simp only [Int.add_mul_emod_self_left,
    Int.emod_eq_of_lt (Int.natCast_nonneg _) hltZ] at hrem
  exact ⟨j, hj, by exact_mod_cast hrem⟩

private theorem nonzeroDigits_mul_prefix_le {b m : ℕ} (hb : 2 ≤ b) (z : ℝ) (n : ℕ) :
    nonzeroDigits b (m * prefixValue b z n) ≤ mulWeight b m * nonzeroCount b z n := by
  induction n with
  | zero => simp
  | succ n ih =>
    let d := wordAt b 1 z n
    have hd : d < b := by simpa [d] using wordAt_lt (by omega : 1 ≤ b) 1 z n
    have hw : nonzeroDigits b (m * d) ≤ mulWeight b m * (if d = 0 then 0 else 1) := by
      by_cases hz : d = 0
      · simp [hz]
      · rw [ite_eq_right hz, mul_one]
        exact le_sup (f := fun i => nonzeroDigits b (m * i)) (mem_Ico.mpr ⟨by omega, hd⟩)
    rw [prefixValue_succ, nonzeroCount_succ, mul_add, mul_add]
    change nonzeroDigits b (m * (b * prefixValue b z n) + m * d) ≤ _
    rw [mul_left_comm m b]
    exact (nonzeroDigits_add_le b _ _ hb).trans (by
      rw [nonzeroDigits_mul_base hb]
      exact add_le_add ih hw)

/-- Uniform fractional-digit multiplication bound for every real input. -/
theorem nonzeroCount_mul_le_weight {b m : ℕ} (hb : 2 ≤ b) (hm : 0 < m) (z : ℝ) (n : ℕ) :
    nonzeroCount b ((m : ℝ) * z) n ≤ mulWeight b m * nonzeroCount b z n + carryWeight b m := by
  obtain ⟨j, hj, he⟩ := prefixValue_mul hb hm z n
  rw [← nonzeroDigits_prefixValue hb, he]
  exact (nonzeroDigits_mod_pow_le hb _ _).trans ((nonzeroDigits_add_le b _ _ hb).trans
    (add_le_add (nonzeroDigits_mul_prefix_le hb z n)
      (le_sup (f := nonzeroDigits b) (mem_range.mpr hj))))

private theorem nonzeroCount_mono (b : ℕ) (z : ℝ) : Monotone (nonzeroCount b z) := by
  classical
  intro n k h
  unfold nonzeroCount digitCount
  apply card_le_card
  intro i hi
  simp only [mem_filter, mem_range] at hi ⊢
  exact ⟨hi.1.trans_le h, hi.2⟩

/-- Every irrational real has arbitrarily many nonzero fractional digits in every radix. -/
theorem nonzeroCount_eventually_gt {b : ℕ} (hb : 2 ≤ b) {z : ℝ} (hz : Irrational z) (J : ℕ) :
    ∀ᶠ n : ℕ in atTop, J < nonzeroCount b z n := by
  suffices ∃ t, J < nonzeroCount b z t by
    obtain ⟨t, ht⟩ := this
    exact (eventually_ge_atTop t).mono fun _ hn => ht.trans_le (nonzeroCount_mono b z hn)
  by_contra! h
  have hne : (Set.range (nonzeroCount b z)).Nonempty := Set.range_nonempty _
  have hbd : BddAbove (Set.range (nonzeroCount b z)) := ⟨J, by rintro _ ⟨n, rfl⟩; exact h n⟩
  obtain ⟨t, ht⟩ := Nat.sSup_mem hne hbd
  let y := (b : ℝ) ^ t * z
  have hy : Irrational y := by
    simpa [y, Nat.cast_pow] using hz.natCast_mul (pow_ne_zero t (by omega : b ≠ 0))
  have hcounts (n : ℕ) : nonzeroCount b y n = 0 := by
    have hsum := digitCount_scale_pow b t (· ≠ 0) z n
    change nonzeroCount b z (n + t) = nonzeroCount b z t + nonzeroCount b y n at hsum
    have hle := le_csSup hbd (Set.mem_range_self (n + t))
    omega
  have hfrac : 0 < Int.fract y := by
    have hnonneg := Int.fract_nonneg y
    by_contra! hzero
    exact hy.ne_int ⌊y⌋ (by unfold Int.fract at hnonneg hzero; linarith)
  have hpow := tendsto_pow_atTop_atTop_of_one_lt (show (1 : ℝ) < b by exact_mod_cast hb)
  obtain ⟨n, hn⟩ := (hpow.eventually_ge_atTop ((Int.fract y)⁻¹)).exists
  have hmul : 1 ≤ (b : ℝ) ^ n * Int.fract y := (inv_le_iff_one_le_mul₀ hfrac).mp hn
  have hp : 0 < prefixValue b y n := by
    have hfloor : 1 ≤ ⌊(b : ℝ) ^ n * Int.fract y⌋₊ := Nat.le_floor (by simpa using hmul)
    simp only [prefixValue, wordAt, shift, pow_zero, one_mul]
    omega
  exact (nonzeroDigits_pos hb hp).ne' ((nonzeroDigits_prefixValue hb y n).trans (hcounts n))

/-- A fixed prefix in each orientation can pay for the carry and reserve one further digit. -/
theorem paidPrefix_pair {b m t : ℕ} (hb : 2 ≤ b) (hm : 0 < m)
    {x x' : ℝ} (hx' : Irrational x')
    (h₁ : carryWeight b m < mulWeight b m * nonzeroCount b x t)
    (h₂ : carryWeight b m < mulWeight b m * nonmaxCount b x' t)
    (n : ℕ) :
    let v := m * b ^ t
    nonzeroCount b ((v : ℝ) * x) n + 1 ≤ mulWeight b m * nonzeroCount b x (n + t) ∧
    nonmaxCount b ((v : ℝ) * x') n + 1 ≤ mulWeight b m * nonmaxCount b x' (n + t) := by
  have hv : 0 < m * b ^ t := Nat.mul_pos hm (pow_pos (by omega) _)
  have hpay (z : ℝ) (hz : carryWeight b m < mulWeight b m * nonzeroCount b z t) :
      nonzeroCount b (((m * b ^ t : ℕ) : ℝ) * z) n + 1 ≤
        mulWeight b m * nonzeroCount b z (n + t) := by
    have hmul := nonzeroCount_mul_le_weight hb hm ((b : ℝ) ^ t * z) n
    rw [← mul_assoc, ← Nat.cast_pow, ← Nat.cast_mul, Nat.cast_pow] at hmul
    have hshift := digitCount_scale_pow b t (· ≠ 0) z n
    change nonzeroCount b z (n + t) =
      nonzeroCount b z t + nonzeroCount b ((b : ℝ) ^ t * z) n at hshift
    rw [hshift, mul_add]
    omega
  have hb' : 0 < b := by omega
  have h₂' := hpay (-x') (by rwa [← nonmaxCount_eq_nonzeroCount_neg hb' hx'])
  rw [← nonmaxCount_eq_nonzeroCount_neg hb' hx'] at h₂'
  rw [mul_neg, ← nonmaxCount_eq_nonzeroCount_neg hb' (hx'.natCast_mul hv.ne')] at h₂'
  exact ⟨hpay x h₁, h₂'⟩

private theorem scaled_monic_data {a v : ℕ} (hv : 0 < v) (hdvd : a ∣ v) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    Irrational ((v : ℝ) * x) ∧ (v : ℝ) * x' < (v : ℝ) * x ∧
      ∃ S P : ℤ, (v : ℝ) * x + (v : ℝ) * x' = S ∧ ((v : ℝ) * x) * ((v : ℝ) * x') = P := by
  obtain ⟨k, hk⟩ := hdvd
  have hv' : (v : ℝ) = (a : ℝ) * k := by exact_mod_cast hk
  refine ⟨hx.natCast_mul hv.ne', mul_lt_mul_of_pos_left hlt (Nat.cast_pos.mpr hv),
    (k : ℤ) * s, (v : ℤ) * (k : ℤ) * p, ?_, ?_⟩
  · push_cast
    rw [hv']
    linear_combination (k : ℝ) * hs
  · push_cast
    calc
      _ = (v : ℝ) * (k : ℝ) * ((a : ℝ) * (x * x')) := by
        nth_rw 2 [hv']
        ring
      _ = _ := by rw [hp]

private theorem paidScaling {b a m t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hm : 0 < m)
    (hdvd : a ∣ m * b ^ t₀) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    ∃ t : ℕ, let v := (m * b ^ t : ℕ)
      Irrational ((v : ℝ) * x) ∧ (v : ℝ) * x' < (v : ℝ) * x ∧
      (∃ S P : ℤ, (v : ℝ) * x + (v : ℝ) * x' = S ∧ ((v : ℝ) * x) * ((v : ℝ) * x') = P) ∧
      ∀ n, nonzeroCount b ((v : ℝ) * x) n + 1 ≤ mulWeight b m * nonzeroCount b x (n + t) ∧
        nonmaxCount b ((v : ℝ) * x') n + 1 ≤ mulWeight b m * nonmaxCount b x' (n + t) := by
  have hb' : 0 < b := by omega
  let q : ℚ := (s : ℚ) / (a : ℚ)
  have hq : x' = (q : ℝ) - x := by
    suffices x + x' = (q : ℝ) by linarith
    simp only [q, Rat.cast_div, Rat.cast_intCast, Rat.cast_natCast]
    rw [eq_div_iff (Nat.cast_ne_zero.mpr ha.ne'), mul_comm]
    exact hs
  have hx' : Irrational x' := by rw [hq]; exact hx.ratCast_sub q
  obtain ⟨t, ht, h₁, h₂⟩ := ((eventually_ge_atTop t₀).and
    ((nonzeroCount_eventually_gt hb hx (carryWeight b m)).and
      (nonzeroCount_eventually_gt hb hx'.neg (carryWeight b m)))).exists
  have hw (u : ℕ) : u ≤ mulWeight b m * u := by
    have hw₁ : 1 ≤ mulWeight b m := by have h := mulWeight_pos hb hm; omega
    simpa only [one_mul] using Nat.mul_le_mul_right u hw₁
  have hdiv : a ∣ m * b ^ t := by
    rw [← Nat.add_sub_of_le ht, pow_add, ← mul_assoc]
    exact dvd_mul_of_dvd_left hdvd _
  have h₂' : carryWeight b m < nonmaxCount b x' t := by
    rwa [nonmaxCount_eq_nonzeroCount_neg hb' hx']
  obtain ⟨hy, hylt, hsp⟩ := scaled_monic_data (Nat.mul_pos hm (pow_pos hb' _)) hdiv hx hlt hs hp
  exact ⟨t, hy, hylt, hsp, paidPrefix_pair hb hm hx' (h₁.trans_le (hw _)) (h₂'.trans_le (hw _))⟩

private theorem root_shift_tendsto_zero (k t : ℕ) (hk : 0 < k) :
    Tendsto (fun n : ℕ =>
      ((n + t : ℕ) : ℝ) ^ (1 / (k + 1) : ℝ) - (n : ℝ) ^ (1 / (k + 1) : ℝ)) atTop (𝓝 0) := by
  let r : ℝ := 1 / (k + 1)
  let V (n : ℕ) := (n : ℝ) ^ r
  let U (n : ℕ) := V (n + t)
  have hr : 0 < r := by dsimp [r]; positivity
  have hV (n : ℕ) : 0 ≤ V n := rpow_nonneg (Nat.cast_nonneg _) _
  have hle (n : ℕ) : V n ≤ U n :=
    rpow_le_rpow (Nat.cast_nonneg _) (by exact_mod_cast Nat.le_add_right n t) hr.le
  have he (n : ℕ) : V n ^ (k + 1) = (n : ℝ) := by
    change ((n : ℝ) ^ r) ^ (k + 1) = (n : ℝ)
    rw [← rpow_natCast, ← rpow_mul (Nat.cast_nonneg _), Nat.cast_add, Nat.cast_one]
    rw [show r * ((k : ℝ) + 1) = 1 by dsimp [r]; exact div_mul_cancel₀ _ (by positivity)]
    exact rpow_one _
  change Tendsto (fun n => U n - V n) atTop (𝓝 0)
  have htop : Tendsto (fun n : ℕ => V n ^ k) atTop atTop := by
    simp only [V, ← rpow_natCast, ← rpow_mul (Nat.cast_nonneg _)]
    exact (tendsto_rpow_atTop (mul_pos hr (Nat.cast_pos.mpr hk))).comp tendsto_natCast_atTop_atTop
  have hlimit : Tendsto (fun n : ℕ => (t : ℝ) / V n ^ k) atTop (𝓝 0) := by
    simpa only [div_eq_mul_inv, Pi.inv_apply, mul_zero] using htop.inv_tendsto_atTop.const_mul (t : ℝ)
  apply squeeze_zero' (Eventually.of_forall fun n => sub_nonneg.mpr (hle n)) ?_ hlimit
  filter_upwards [eventually_gt_atTop (0 : ℕ)] with n hn
  apply (le_div_iff₀ (pow_pos (rpow_pos_of_pos (Nat.cast_pos.mpr hn) _) _)).2
  have hsum : V n ^ k ≤ ∑ i ∈ range (k + 1), U n ^ i * V n ^ (k + 1 - 1 - i) := by
    have h := single_le_sum
      (f := fun i : ℕ => U n ^ i * V n ^ (k + 1 - 1 - i))
      (fun i _ => mul_nonneg (pow_nonneg ((hV n).trans (hle n)) _) (pow_nonneg (hV n) _))
      (mem_range.mpr (Nat.zero_lt_succ k))
    simpa only [pow_zero, one_mul, Nat.add_sub_cancel, Nat.sub_zero] using h
  calc
    (U n - V n) * V n ^ k ≤
        (∑ i ∈ range (k + 1), U n ^ i * V n ^ (k + 1 - 1 - i)) * (U n - V n) := by
      rw [mul_comm (U n - V n)]
      exact mul_le_mul_of_nonneg_right hsum (sub_nonneg.mpr (hle n))
    _ = U n ^ (k + 1) - V n ^ (k + 1) := geom_sum₂_mul _ _ _
    _ = (t : ℝ) := by simp [U, he]

private theorem sqrt_shift_tendsto_zero (t : ℕ) :
    Tendsto (fun n : ℕ => sqrt (n + t : ℕ) - sqrt n) atTop (𝓝 0) := by
  simpa only [sqrt_eq_rpow, Nat.cast_one, one_add_one_eq_two] using
    root_shift_tendsto_zero 1 t (by decide)

/-- Shifting either threshold by a fixed number of digits eventually costs less than one. -/
theorem threshold_shift_lt_one (b t : ℕ) :
    ∀ᶠ n : ℕ in atTop,
      radixThreshold b (n + t) - radixThreshold b n < 1 ∧
      binaryThreshold (n + t) - binaryThreshold n < 1 := by
  have hs := sqrt_shift_tendsto_zero t
  have hr := hs.const_mul (sqrt ((23 : ℝ) / 20 * radixK b))
  simp only [mul_sub, mul_zero] at hr
  have hp := root_shift_tendsto_zero 9 t (by decide)
  norm_num at hp
  have hq := (hs.const_mul leadingConstant).add (hp.const_mul overshootConstant)
  simp only [mul_zero, add_zero] at hq
  refine (hr.eventually (eventually_lt_nhds (by norm_num))).and ?_
  refine (hq.eventually (eventually_lt_nhds (by norm_num : (0 : ℝ) < 1))).mono fun n hn => ?_
  unfold binaryThreshold
  rw [show (((n + t : ℕ) : ℝ) ^ (1 / 10 : ℝ)) =
    ((n : ℝ) + t) ^ (1 / 10 : ℝ) by rw [Nat.cast_add]]
  linarith only [hn]

private theorem pairedExceeds_of_paidPrefix {b m t n : ℕ} (hw : 0 < mulWeight b m)
    {x x' y y' : ℝ} {f g : ℕ → ℝ}
    (hpay : nonzeroCount b y n + 1 ≤ mulWeight b m * nonzeroCount b x (n + t) ∧
      nonmaxCount b y' n + 1 ≤ mulWeight b m * nonmaxCount b x' (n + t))
    (hshift : f (n + t) < g n + 1) (h : pairedExceeds b y y' g n) :
    pairedExceeds b x x' (fun N => f N / (mulWeight b m : ℝ)) (n + t) := by
  have hwR : (0 : ℝ) < mulWeight b m := Nat.cast_pos.mpr hw
  have hcast {A E : ℕ} (hp : A + 1 ≤ mulWeight b m * E) (hA : g n < (A : ℝ)) :
      f (n + t) / (mulWeight b m : ℝ) < (E : ℝ) := by
    have hpR : (A : ℝ) + 1 ≤ (mulWeight b m : ℝ) * (E : ℝ) := by exact_mod_cast hp
    exact (div_lt_iff₀ hwR).2 (by linarith only [hshift, hA, hpR])
  exact ⟨hcast hpay.1 h.1, hcast hpay.2 h.2⟩

private theorem pairedEventual_of_shift {P Q : ℕ → Prop} (t : ℕ)
    (h : ∀ᶠ n : ℕ in atTop, P n) (hshift : ∀ n, P n → Q (n + t)) :
    ∀ᶠ N : ℕ in atTop, Q N := by
  obtain ⟨M, hM⟩ := eventually_atTop.mp h
  refine eventually_atTop.mpr ⟨M + t, fun N hN => ?_⟩
  have he : N - t + t = N := by omega
  simpa only [he] using hshift (N - t) (hM _ (by omega))

private theorem pairedFrequent_of_shift {P Q : ℕ → Prop} (t : ℕ)
    (h : ∃ᶠ n : ℕ in atTop, P n) (hshift : ∀ n, P n → Q (n + t)) :
    ∃ᶠ N : ℕ in atTop, Q N := by
  refine frequently_atTop.mpr fun M => ?_
  obtain ⟨n, hn, hp⟩ := frequently_atTop.mp h M
  exact ⟨n + t, by omega, hshift n hp⟩

theorem nonmonic_allRadix_eventually_23_20_weight
    {b a m t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hm : 0 < m)
    (hdvd : a ∣ m * b ^ t₀) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    ∀ᶠ N : ℕ in atTop,
      pairedExceeds b x x' (fun n => radixThreshold b n / (mulWeight b m : ℝ)) N := by
  obtain ⟨t, hy, hylt, ⟨S, P, hS, hP⟩, hpay⟩ := paidScaling hb ha hm hdvd hx hlt hs hp
  have hmono := monic_allRadix_eventually_23_20 hb hy hylt hS hP
  apply pairedEventual_of_shift t (hmono.and (threshold_shift_lt_one b t))
  exact fun n hn => pairedExceeds_of_paidPrefix (mulWeight_pos hb hm) (hpay n)
    (f := radixThreshold b) (g := radixThreshold b)
    (by linarith only [hn.2.1]) hn.1

private theorem sqrt_threshold_slack {w c d : ℝ} (hw : 0 < w) (hd : 0 < d)
    (hc : c < d / w) (t : ℕ) :
    ∃ c' < d, ∀ᶠ n : ℕ in atTop, w * (c * sqrt (n + t : ℕ)) < c' * sqrt n + 1 := by
  let C := w * max c 0
  have hC : 0 ≤ C := mul_nonneg hw.le (le_max_right _ _)
  have hCd : C < d := by
    dsimp [C]
    rw [mul_comm, ← lt_div_iff₀ hw]
    exact max_lt hc (div_pos hd hw)
  obtain ⟨c', hC', hcd⟩ := exists_between hCd
  refine ⟨c', hcd, ?_⟩
  have hlim := (sqrt_shift_tendsto_zero t).const_mul C
  simp only [mul_zero] at hlim
  filter_upwards [hlim.eventually (eventually_lt_nhds (by norm_num : (0 : ℝ) < 1))] with n hn
  have h₁ := mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left (le_max_left c 0) hw.le) (sqrt_nonneg (n + t : ℕ))
  have h₂ := mul_le_mul_of_nonneg_right hC'.le (sqrt_nonneg (n : ℝ))
  rw [mul_assoc] at h₁
  linarith only [h₁, h₂, hn]

theorem nonmonic_allRadix_frequently_weight
    {b a m t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hm : 0 < m)
    (hdvd : a ∣ m * b ^ t₀) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p)
    {c : ℝ} (hc : c < 2 * sqrt (radixK b / π) / (mulWeight b m : ℝ)) :
    ∃ᶠ N : ℕ in atTop, pairedExceeds b x x' (fun n => c * sqrt (n : ℝ)) N := by
  obtain ⟨t, hy, hylt, ⟨S, P, hS, hP⟩, hpay⟩ := paidScaling hb ha hm hdvd hx hlt hs hp
  have hw := mulWeight_pos hb hm
  have hwR : (0 : ℝ) < mulWeight b m := Nat.cast_pos.mpr hw
  have hK := radixK_pos hb
  obtain ⟨c', hc', hshift⟩ := sqrt_threshold_slack hwR (by positivity) hc t
  have hmono := (monic_allRadix_bounds hb hy hylt hS hP).1.2 c' hc'
  have heq := nonmaxCount_eq_nonzeroCount_conjugate (by omega : 0 < b) hy hS
  apply pairedFrequent_of_shift t (hmono.and_eventually hshift)
  intro n hn
  have h := pairedExceeds_of_paidPrefix hw (hpay n)
    (f := fun N => (mulWeight b m : ℝ) * (c * sqrt N)) (g := fun N => c' * sqrt N)
    hn.2 (by unfold pairedExceeds; rw [heq]; exact ⟨hn.1, hn.1⟩)
  simpa only [mul_div_cancel_left₀ _ hwR.ne'] using h

theorem nonzeroCount_binary_eq_wordCount (x : ℝ) (N : ℕ) :
    nonzeroCount 2 x N = wordCount 2 1 x 1 N := by
  unfold nonzeroCount digitCount wordCount
  congr 1
  ext n
  simp only [mem_filter]
  change _ ∧ wordAt 2 1 x n ≠ 0 ↔ _ ∧ wordAt 2 1 x n = 1
  have hn := wordAt_lt (b := 2) (by decide) 1 x n
  exact and_congr_right fun _ => by omega

theorem nonmaxCount_binary_eq_wordCount (x : ℝ) (N : ℕ) :
    nonmaxCount 2 x N = wordCount 2 1 x 0 N := by
  unfold nonmaxCount digitCount wordCount
  congr 1
  ext n
  simp only [mem_filter]
  change _ ∧ wordAt 2 1 x n ≠ 1 ↔ _ ∧ wordAt 2 1 x n = 0
  have hn := wordAt_lt (b := 2) (by decide) 1 x n
  exact and_congr_right fun _ => by omega

theorem nonmonic_binary_exact_overshoot_weight
    {a m t₀ : ℕ} (ha : 0 < a) (hm : 0 < m)
    (hdvd : a ∣ m * 2 ^ t₀) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    ∃ᶠ N : ℕ in atTop,
      pairedExceeds 2 x x' (fun n => binaryThreshold n / (mulWeight 2 m : ℝ)) N := by
  obtain ⟨t, hy, hylt, ⟨S, P, hS, hP⟩, hpay⟩ := paidScaling le_rfl ha hm hdvd hx hlt hs hp
  have hmono := (monic_quadratic_exact_overshoot hy hylt hS hP).1
  simp only [← nonzeroCount_binary_eq_wordCount, ← nonmaxCount_binary_eq_wordCount] at hmono
  apply pairedFrequent_of_shift t (hmono.and_eventually (threshold_shift_lt_one 2 t))
  exact fun n hn => pairedExceeds_of_paidPrefix (mulWeight_pos le_rfl hm) (hpay n)
    (f := binaryThreshold) (g := binaryThreshold)
    (by linarith only [hn.2.2]) hn.1

/-- The eventual and frequent square-root bounds with the same divisor and paired cuts. -/
def PairedRadixBounds (b w : ℕ) (x x' : ℝ) : Prop :=
  (∀ᶠ N : ℕ in atTop, pairedExceeds b x x' (fun n => radixThreshold b n / (w : ℝ)) N) ∧
    ∀ c : ℝ, c < 2 * sqrt (radixK b / π) / (w : ℝ) →
      ∃ᶠ N : ℕ in atTop, pairedExceeds b x x' (fun n => c * sqrt (n : ℝ)) N

/-- The common-cut binary excess stated in terms of the one-letter word counts. -/
def PairedBinaryOvershoot (w : ℕ) (x x' : ℝ) : Prop :=
  ∃ᶠ N : ℕ in atTop, binaryThreshold N / (w : ℝ) < (wordCount 2 1 x 1 N : ℝ) ∧
    binaryThreshold N / (w : ℝ) < (wordCount 2 1 x' 0 N : ℝ)

theorem localized_nonmonic_allRadix_eventually_23_20
    {b a t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hdvd : a ∣ b ^ t₀)
    {x x' : ℝ} {s p : ℤ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    ∀ᶠ N : ℕ in atTop, pairedExceeds b x x' (radixThreshold b) N := by
  simpa only [mulWeight_one hb, Nat.cast_one, div_one] using
    nonmonic_allRadix_eventually_23_20_weight hb ha (m := 1) (t₀ := t₀) (by decide)
      (by simpa only [one_mul] using hdvd) hx hlt hs hp

theorem localized_nonmonic_allRadix_frequently
    {b a t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hdvd : a ∣ b ^ t₀)
    {x x' : ℝ} {s p : ℤ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p)
    {c : ℝ} (hc : c < 2 * sqrt (radixK b / π)) :
    ∃ᶠ N : ℕ in atTop, pairedExceeds b x x' (fun n => c * sqrt (n : ℝ)) N :=
  nonmonic_allRadix_frequently_weight hb ha (m := 1) (t₀ := t₀) (by decide)
    (by simpa only [one_mul] using hdvd) hx hlt hs hp
    (by simpa only [mulWeight_one hb, Nat.cast_one, div_one] using hc)

theorem localized_nonmonic_binary_exact_overshoot
    {a t₀ : ℕ} (ha : 0 < a) (hdvd : a ∣ 2 ^ t₀)
    {x x' : ℝ} {s p : ℤ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    ∃ᶠ N : ℕ in atTop, binaryThreshold N < (wordCount 2 1 x 1 N : ℝ) ∧
      binaryThreshold N < (wordCount 2 1 x' 0 N : ℝ) := by
  simpa only [pairedExceeds, mulWeight_one (show 2 ≤ 2 from le_rfl), Nat.cast_one, div_one,
    nonzeroCount_binary_eq_wordCount, nonmaxCount_binary_eq_wordCount] using
    nonmonic_binary_exact_overshoot_weight ha (m := 1) (t₀ := t₀) (by decide)
      (by simpa only [one_mul] using hdvd) hx hlt hs hp

/-- The rational polynomial with leading coefficient `a`, trace numerator `s` and
norm numerator `p`. -/
noncomputable def quadratic (a : ℕ) (s p : ℤ) : Polynomial ℚ :=
  Polynomial.C (a : ℚ) * Polynomial.X ^ 2 -
    Polynomial.C (s : ℚ) * Polynomial.X + Polynomial.C (p : ℚ)

private theorem quadratic_natDegree {a : ℕ} (ha : 0 < a) (s p : ℤ) :
    (quadratic a s p).natDegree = 2 := by
  open Polynomial in
  have hlead : (C (a : ℚ) * (X : ℚ[X]) ^ 2).natDegree = 2 := by
    rw [natDegree_mul (C_ne_zero.mpr (by positivity)) (pow_ne_zero _ X_ne_zero),
      natDegree_C, natDegree_pow, natDegree_X]
  have hlin : (C (s : ℚ) * X).natDegree < (C (a : ℚ) * (X : ℚ[X]) ^ 2).natDegree := by
    rw [hlead]
    exact (natDegree_C_mul_le ..).trans_lt (by simp)
  have hsub := natDegree_sub_eq_left_of_natDegree_lt hlin
  have hconst : (C (p : ℚ)).natDegree <
      (C (a : ℚ) * (X : ℚ[X]) ^ 2 - C (s : ℚ) * X).natDegree := by
    rw [hsub, hlead, natDegree_C]
    decide
  unfold quadratic
  rw [natDegree_add_eq_left_of_natDegree_lt hconst, hsub, hlead]

theorem irrational_of_irreducible_quadratic {a : ℕ} (ha : 0 < a) {s p : ℤ} {x : ℝ}
    (hi : Irreducible (quadratic a s p)) (hx : (a : ℝ) * x ^ 2 - (s : ℝ) * x + p = 0) :
    Irrational x := by
  by_contra hx'
  obtain ⟨q, hq⟩ := exists_rat_of_not_irrational hx'
  have hqR : (a : ℝ) * (q : ℝ) ^ 2 - (s : ℝ) * (q : ℝ) + p = 0 := by rwa [← hq]
  have hroot : (quadratic a s p).IsRoot q := by
    simp only [Polynomial.IsRoot, quadratic, Polynomial.eval_add, Polynomial.eval_sub,
      Polynomial.eval_mul, Polynomial.eval_pow, Polynomial.eval_X, Polynomial.eval_C]
    exact_mod_cast hqR
  have hd : (quadratic a s p).natDegree ≤ 1 := Polynomial.natDegree_le_of_degree_le
    (Polynomial.degree_eq_one_of_irreducible_of_root hi hroot).le
  rw [quadratic_natDegree ha] at hd
  omega

theorem irreducible_nonmonic_allRadix_weight
    {b a m t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hm : 0 < m) (hdvd : a ∣ m * b ^ t₀)
    {x x' : ℝ} {s p : ℤ} (hi : Irreducible (quadratic a s p)) (hlt : x' < x)
    (hx : (a : ℝ) * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : (a : ℝ) * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    PairedRadixBounds b (mulWeight b m) x x' := by
  obtain ⟨hs, hp⟩ := quadratic_vieta hlt hx hx'
  have hirr := irrational_of_irreducible_quadratic ha hi hx
  exact ⟨nonmonic_allRadix_eventually_23_20_weight hb ha hm hdvd hirr hlt hs hp,
    fun _ => nonmonic_allRadix_frequently_weight hb ha hm hdvd hirr hlt hs hp⟩

theorem irreducible_nonmonic_binary_exact_overshoot_weight
    {a m t₀ : ℕ} (ha : 0 < a) (hm : 0 < m) (hdvd : a ∣ m * 2 ^ t₀)
    {x x' : ℝ} {s p : ℤ} (hi : Irreducible (quadratic a s p)) (hlt : x' < x)
    (hx : (a : ℝ) * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : (a : ℝ) * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    PairedBinaryOvershoot (mulWeight 2 m) x x' := by
  obtain ⟨hs, hp⟩ := quadratic_vieta hlt hx hx'
  simpa only [PairedBinaryOvershoot, pairedExceeds, nonzeroCount_binary_eq_wordCount,
    nonmaxCount_binary_eq_wordCount] using
    nonmonic_binary_exact_overshoot_weight ha hm hdvd
      (irrational_of_irreducible_quadratic ha hi hx) hlt hs hp

/-- A radix power shifts each integer digit product without changing its weight. -/
theorem mulWeight_mul_pow {b : ℕ} (hb : 2 ≤ b) (m t : ℕ) :
    mulWeight b (m * b ^ t) = mulWeight b m := by
  have hshift (u : ℕ) : nonzeroDigits b (u * b ^ t) = nonzeroDigits b u := by
    induction t with
    | zero => simp
    | succ t ih => rw [pow_succ, ← mul_assoc, mul_comm _ b, nonzeroDigits_mul_base hb, ih]
  unfold mulWeight
  congr 1
  funext d
  rw [show m * b ^ t * d = (m * d) * b ^ t by ac_rfl, hshift]

/-- The least digit weight among positive multiples of the leading coefficient. -/
noncomputable def minMulWeight (b a : ℕ) : ℕ :=
  sInf {w : ℕ | ∃ m : ℕ, 0 < m ∧ a ∣ m ∧ mulWeight b m = w}

theorem minMulWeight_attained (b : ℕ) {a : ℕ} (ha : 0 < a) :
    ∃ m : ℕ, 0 < m ∧ a ∣ m ∧ mulWeight b m = minMulWeight b a := by
  have hne : {w : ℕ | ∃ m : ℕ, 0 < m ∧ a ∣ m ∧ mulWeight b m = w}.Nonempty :=
    ⟨mulWeight b a, a, ha, dvd_rfl, rfl⟩
  exact Nat.sInf_mem hne

theorem minMulWeight_le_admissible {b a m t : ℕ} (hb : 2 ≤ b) (hm : 0 < m)
    (hdvd : a ∣ m * b ^ t) : minMulWeight b a ≤ mulWeight b m := by
  rw [← mulWeight_mul_pow hb m t]
  exact Nat.sInf_le ⟨m * b ^ t, Nat.mul_pos hm (pow_pos (by omega) _), hdvd, rfl⟩

theorem irreducible_nonmonic_allRadix_minWeight
    {b a : ℕ} (hb : 2 ≤ b) (ha : 0 < a) {x x' : ℝ} {s p : ℤ}
    (hi : Irreducible (quadratic a s p)) (hlt : x' < x)
    (hx : (a : ℝ) * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : (a : ℝ) * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    PairedRadixBounds b (minMulWeight b a) x x' := by
  obtain ⟨m, hm, hdvd, hw⟩ := minMulWeight_attained b ha
  rw [← hw]
  exact irreducible_nonmonic_allRadix_weight hb ha hm (t₀ := 0)
    (by simpa only [pow_zero, mul_one] using hdvd) hi hlt hx hx'

theorem irreducible_nonmonic_binary_exact_overshoot_minWeight
    {a : ℕ} (ha : 0 < a) {x x' : ℝ} {s p : ℤ}
    (hi : Irreducible (quadratic a s p)) (hlt : x' < x)
    (hx : (a : ℝ) * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : (a : ℝ) * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    PairedBinaryOvershoot (minMulWeight 2 a) x x' := by
  obtain ⟨m, hm, hdvd, hw⟩ := minMulWeight_attained 2 ha
  rw [← hw]
  exact irreducible_nonmonic_binary_exact_overshoot_weight ha hm (t₀ := 0)
    (by simpa only [pow_zero, mul_one] using hdvd) hi hlt hx hx'

/-- The larger root for a positive leading coefficient and positive discriminant. -/
noncomputable def quadraticUpperRoot (a : ℕ) (s : ℤ) (d : ℕ) : ℝ :=
  ((s : ℝ) + sqrt d) / (2 * a)

/-- The smaller root for a positive leading coefficient and positive discriminant. -/
noncomputable def quadraticLowerRoot (a : ℕ) (s : ℤ) (d : ℕ) : ℝ :=
  ((s : ℝ) - sqrt d) / (2 * a)

/-- A nonsquare natural discriminant certifies irreducibility over the rationals. -/
theorem irreducible_quadratic_of_discriminant {a d : ℕ} (ha : 0 < a) {s p : ℤ}
    (hd : (d : ℤ) = s ^ 2 - 4 * (a : ℤ) * p) (hns : ¬ IsSquare d) :
    Irreducible (quadratic a s p) := by
  apply Polynomial.irreducible_of_degree_le_three_of_not_isRoot
  · rw [quadratic_natDegree ha]
    decide
  intro q hq
  have hq' : (a : ℚ) * q ^ 2 - (s : ℚ) * q + p = 0 := by
    simpa only [Polynomial.IsRoot, quadratic, Polynomial.eval_add, Polynomial.eval_sub,
      Polynomial.eval_mul, Polynomial.eval_pow, Polynomial.eval_X, Polynomial.eval_C] using hq
  have hqR : (a : ℝ) * (q : ℝ) ^ 2 - (s : ℝ) * (q : ℝ) + p = 0 := by exact_mod_cast hq'
  have hdR : (d : ℝ) = (s : ℝ) ^ 2 - 4 * (a : ℝ) * p := by exact_mod_cast hd
  have hsq := sq_sqrt (Nat.cast_nonneg (α := ℝ) d)
  let r : ℚ := 2 * (a : ℚ) * q - s
  have hr : (r : ℝ) = 2 * (a : ℝ) * (q : ℝ) - s := by simp [r]
  have hmul : ((r : ℝ) - sqrt d) * ((r : ℝ) + sqrt d) = 0 := by
    rw [hr]
    linear_combination (4 * (a : ℝ)) * hqR - hdR - hsq
  have hi := irrational_sqrt_natCast_iff.mpr hns
  rcases mul_eq_zero.mp hmul with he | he
  · exact hi ⟨r, by linarith only [he]⟩
  · refine hi ⟨-r, ?_⟩
    rw [Rat.cast_neg]
    linarith only [he]

private theorem discriminant_roots {a d : ℕ} (ha : 0 < a) (hd₀ : 0 < d) {s p : ℤ}
    (hd : (d : ℤ) = s ^ 2 - 4 * (a : ℤ) * p) :
    quadraticLowerRoot a s d < quadraticUpperRoot a s d ∧
      (a : ℝ) * (quadraticUpperRoot a s d) ^ 2 - (s : ℝ) * quadraticUpperRoot a s d + p = 0 ∧
      (a : ℝ) * (quadraticLowerRoot a s d) ^ 2 - (s : ℝ) * quadraticLowerRoot a s d + p = 0 := by
  have haR : (0 : ℝ) < a := Nat.cast_pos.mpr ha
  have hdR : (d : ℝ) = (s : ℝ) ^ 2 - 4 * (a : ℝ) * p := by exact_mod_cast hd
  have hsqrt := sq_sqrt (Nat.cast_nonneg (α := ℝ) d)
  have hroot {x u : ℝ} (he : x = ((s : ℝ) + u) / (2 * a)) (hu : u ^ 2 = d) :
      (a : ℝ) * x ^ 2 - (s : ℝ) * x + p = 0 := by
    have hlin : 2 * (a : ℝ) * x - s = u := by
      have h := (eq_div_iff (by positivity : 2 * (a : ℝ) ≠ 0)).mp he
      linarith only [h]
    have hsq : (2 * (a : ℝ) * x - s) ^ 2 = (d : ℝ) := by rw [hlin, hu]
    apply (mul_right_inj' (show 4 * (a : ℝ) ≠ 0 by positivity)).1
    rw [mul_zero]
    linear_combination hsq + hdR
  refine ⟨?_, hroot rfl hsqrt,
    hroot (u := -sqrt d) (by simp [quadraticLowerRoot, sub_eq_add_neg]) ?_⟩
  · exact div_lt_div_of_pos_right (by linarith only [sqrt_pos.mpr (Nat.cast_pos.mpr hd₀)])
      (by positivity)
  · rwa [neg_sq]

private theorem not_square_between {d k : ℕ} (hlo : k * k < d) (hhi : d < (k + 1) * (k + 1)) :
    ¬ IsSquare d := by
  rintro ⟨j, rfl⟩
  by_cases hj : j ≤ k
  · exact (not_lt_of_ge (Nat.mul_le_mul hj hj)) hlo
  · exact (not_lt_of_ge (Nat.mul_le_mul (by omega : k + 1 ≤ j) (by omega))) hhi

private theorem discriminant_radix_case {b a m t d : ℕ} {s p : ℤ} (hb : 2 ≤ b) (ha : 0 < a)
    (hm : 0 < m) (hdvd : a ∣ m * b ^ t) (hd₀ : 0 < d)
    (hd : (d : ℤ) = s ^ 2 - 4 * (a : ℤ) * p) (hns : ¬ IsSquare d) :
    Irreducible (quadratic a s p) ∧
      PairedRadixBounds b (mulWeight b m) (quadraticUpperRoot a s d) (quadraticLowerRoot a s d) := by
  obtain ⟨hlt, hx, hx'⟩ := discriminant_roots ha hd₀ hd
  have hi := irreducible_quadratic_of_discriminant ha hd hns
  exact ⟨hi, irreducible_nonmonic_allRadix_weight hb ha hm hdvd hi hlt hx hx'⟩

private theorem discriminant_local_case {b a t d : ℕ} {s p : ℤ} (hb : 2 ≤ b) (ha : 0 < a)
    (hdvd : a ∣ b ^ t) (hd₀ : 0 < d)
    (hd : (d : ℤ) = s ^ 2 - 4 * (a : ℤ) * p) (hns : ¬ IsSquare d) :
    Irreducible (quadratic a s p) ∧
      PairedRadixBounds b 1 (quadraticUpperRoot a s d) (quadraticLowerRoot a s d) := by
  simpa only [mulWeight_one hb] using
    discriminant_radix_case hb ha (m := 1) (t := t) (by decide)
      (by simpa only [one_mul] using hdvd) hd₀ hd hns

private theorem discriminant_binary_case {a m t d : ℕ} {s p : ℤ} (ha : 0 < a)
    (hm : 0 < m) (hdvd : a ∣ m * 2 ^ t) (hd₀ : 0 < d)
    (hd : (d : ℤ) = s ^ 2 - 4 * (a : ℤ) * p) (hns : ¬ IsSquare d) :
    Irreducible (quadratic a s p) ∧
      PairedRadixBounds 2 (mulWeight 2 m) (quadraticUpperRoot a s d) (quadraticLowerRoot a s d) ∧
      PairedBinaryOvershoot (mulWeight 2 m) (quadraticUpperRoot a s d) (quadraticLowerRoot a s d) := by
  obtain ⟨hlt, hx, hx'⟩ := discriminant_roots ha hd₀ hd
  have hi := irreducible_quadratic_of_discriminant ha hd hns
  exact ⟨hi, irreducible_nonmonic_allRadix_weight le_rfl ha hm hdvd hi hlt hx hx',
    irreducible_nonmonic_binary_exact_overshoot_weight ha hm hdvd hi hlt hx hx'⟩

private theorem halved_sqrt_two_roots :
    quadraticUpperRoot 2 0 8 = sqrt 2 / 2 ∧ quadraticLowerRoot 2 0 8 = -(sqrt 2 / 2) := by
  have h : sqrt 8 = 2 * sqrt 2 := by
    rw [show (8 : ℝ) = 4 * 2 by norm_num, sqrt_mul (by norm_num : (0 : ℝ) ≤ 4),
      show sqrt 4 = 2 by rw [show (4 : ℝ) = 2 ^ 2 by norm_num, sqrt_sq (by norm_num)]]
  constructor <;> simp only [quadraticUpperRoot, quadraticLowerRoot, Nat.cast_ofNat,
    Int.cast_zero, zero_add, zero_sub, h] <;> ring

theorem two_x_sq_sub_one_binary :
    Irreducible (quadratic 2 0 (-1)) ∧
      PairedRadixBounds 2 1 (sqrt 2 / 2) (-(sqrt 2 / 2)) ∧
      PairedBinaryOvershoot 1 (sqrt 2 / 2) (-(sqrt 2 / 2)) := by
  simpa only [mulWeight_one (show 2 ≤ 2 from le_rfl),
    halved_sqrt_two_roots.1, halved_sqrt_two_roots.2] using
    discriminant_binary_case (a := 2) (m := 1) (t := 1) (d := 8) (s := 0) (p := -1)
      (by decide) (by decide) (by decide) (by decide) (by decide)
      (not_square_between (k := 2) (by decide) (by decide))

theorem two_x_sq_sub_one_quaternary :
    Irreducible (quadratic 2 0 (-1)) ∧
      PairedRadixBounds 4 1 (sqrt 2 / 2) (-(sqrt 2 / 2)) := by
  simpa only [halved_sqrt_two_roots.1, halved_sqrt_two_roots.2] using
    discriminant_local_case (b := 4) (a := 2) (t := 1) (d := 8) (s := 0) (p := -1)
      (by decide) (by decide) (by decide) (by decide) (by decide)
      (not_square_between (k := 2) (by decide) (by decide))

theorem three_x_sq_sub_two_ternary :
    Irreducible (quadratic 3 0 (-2)) ∧
      PairedRadixBounds 3 1 (quadraticUpperRoot 3 0 24) (quadraticLowerRoot 3 0 24) :=
  discriminant_local_case (t := 1) (by decide) (by decide) (by decide) (by decide) (by decide)
    (not_square_between (k := 4) (by decide) (by decide))

theorem five_x_sq_sub_two_base_five :
    Irreducible (quadratic 5 0 (-2)) ∧
      PairedRadixBounds 5 1 (quadraticUpperRoot 5 0 40) (quadraticLowerRoot 5 0 40) :=
  discriminant_local_case (t := 1) (by decide) (by decide) (by decide) (by decide) (by decide)
    (not_square_between (k := 6) (by decide) (by decide))

theorem five_x_sq_sub_two_decimal :
    Irreducible (quadratic 5 0 (-2)) ∧
      PairedRadixBounds 10 1 (quadraticUpperRoot 5 0 40) (quadraticLowerRoot 5 0 40) :=
  discriminant_local_case (t := 1) (by decide) (by decide) (by decide) (by decide) (by decide)
    (not_square_between (k := 6) (by decide) (by decide))

theorem ten_x_sq_sub_three_decimal :
    Irreducible (quadratic 10 0 (-3)) ∧
      PairedRadixBounds 10 1 (quadraticUpperRoot 10 0 120) (quadraticLowerRoot 10 0 120) :=
  discriminant_local_case (t := 1) (by decide) (by decide) (by decide) (by decide) (by decide)
    (not_square_between (k := 10) (by decide) (by decide))

theorem three_x_sq_sub_two_binary :
    Irreducible (quadratic 3 0 (-2)) ∧
      PairedRadixBounds 2 2 (quadraticUpperRoot 3 0 24) (quadraticLowerRoot 3 0 24) ∧
      PairedBinaryOvershoot 2 (quadraticUpperRoot 3 0 24) (quadraticLowerRoot 3 0 24) := by
  have hw : mulWeight 2 3 = 2 := by decide
  simpa only [hw] using
    discriminant_binary_case (a := 3) (m := 3) (t := 0) (d := 24) (s := 0) (p := -2)
      (by decide) (by decide) (by decide) (by decide) (by decide)
      (not_square_between (k := 4) (by decide) (by decide))

theorem five_x_sq_sub_two_binary :
    Irreducible (quadratic 5 0 (-2)) ∧
      PairedRadixBounds 2 2 (quadraticUpperRoot 5 0 40) (quadraticLowerRoot 5 0 40) ∧
      PairedBinaryOvershoot 2 (quadraticUpperRoot 5 0 40) (quadraticLowerRoot 5 0 40) := by
  have hw : mulWeight 2 5 = 2 := by decide
  simpa only [hw] using
    discriminant_binary_case (a := 5) (m := 5) (t := 0) (d := 40) (s := 0) (p := -2)
      (by decide) (by decide) (by decide) (by decide) (by decide)
      (not_square_between (k := 6) (by decide) (by decide))

theorem eleven_x_sq_sub_two_binary :
    mulWeight 2 33 = 2 ∧ mulWeight 2 11 = 3 ∧ 11 ∣ 33 ∧
    Irreducible (quadratic 11 0 (-2)) ∧
      PairedRadixBounds 2 2 (quadraticUpperRoot 11 0 88) (quadraticLowerRoot 11 0 88) ∧
      PairedBinaryOvershoot 2 (quadraticUpperRoot 11 0 88) (quadraticLowerRoot 11 0 88) := by
  have hw : mulWeight 2 33 = 2 := by decide
  refine ⟨hw, by decide, by decide, ?_⟩
  simpa only [hw] using
    discriminant_binary_case (a := 11) (m := 33) (t := 0) (d := 88) (s := 0) (p := -2)
      (by decide) (by decide) (by decide) (by decide) (by decide)
      (not_square_between (k := 9) (by decide) (by decide))

theorem thirteen_x_sq_sub_two_binary :
    mulWeight 2 65 = 2 ∧ mulWeight 2 13 = 3 ∧ 13 ∣ 65 ∧
    Irreducible (quadratic 13 0 (-2)) ∧
      PairedRadixBounds 2 2 (quadraticUpperRoot 13 0 104) (quadraticLowerRoot 13 0 104) ∧
      PairedBinaryOvershoot 2 (quadraticUpperRoot 13 0 104) (quadraticLowerRoot 13 0 104) := by
  have hw : mulWeight 2 65 = 2 := by decide
  refine ⟨hw, by decide, by decide, ?_⟩
  simpa only [hw] using
    discriminant_binary_case (a := 13) (m := 65) (t := 0) (d := 104) (s := 0) (p := -2)
      (by decide) (by decide) (by decide) (by decide) (by decide)
      (not_square_between (k := 10) (by decide) (by decide))

theorem negative_trace_nonmonic_binary :
    quadraticLowerRoot 3 (-9) 57 < quadraticUpperRoot 3 (-9) 57 ∧
    quadraticUpperRoot 3 (-9) 57 < 0 ∧
    Irreducible (quadratic 3 (-9) 2) ∧
      PairedRadixBounds 2 2 (quadraticUpperRoot 3 (-9) 57) (quadraticLowerRoot 3 (-9) 57) ∧
      PairedBinaryOvershoot 2 (quadraticUpperRoot 3 (-9) 57) (quadraticLowerRoot 3 (-9) 57) := by
  have hd : (57 : ℤ) = (-9) ^ 2 - 4 * (3 : ℤ) * 2 := by decide
  have hns := not_square_between (d := 57) (k := 7) (by decide) (by decide)
  have hout : quadraticUpperRoot 3 (-9) 57 < 0 := by
    have hsq : sqrt 57 ^ 2 = (57 : ℝ) := sq_sqrt (by norm_num)
    have hlt : sqrt 57 < 9 := by
      by_contra! h
      nlinarith only [hsq, h, mul_nonneg (sub_nonneg.mpr h) (sqrt_nonneg 57)]
    unfold quadraticUpperRoot
    exact div_neg_of_neg_of_pos (by norm_num; linarith only [hlt]) (by norm_num)
  have hw : mulWeight 2 3 = 2 := by decide
  refine ⟨(discriminant_roots (a := 3) (d := 57) (by decide) (by decide) hd).1, hout, ?_⟩
  simpa only [hw] using
    discriminant_binary_case (m := 3) (t := 0) (by decide) (by decide) (by decide) (by decide) hd hns

end NormalityChecker.Phase59NonMonicQuadratic
