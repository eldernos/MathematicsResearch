module

public import NormalityChecker.LambertDivisibilitySpectrum
public import NormalityChecker.SimpleNormalityKernel
import NormalityChecker.ConstraintSynthesis
import Mathlib.Tactic
import Mathlib.Algebra.Order.Floor.Semifield

/-!
# Canonical binary digits of divisibility-chain Lambert sums

The Lambert series has the prescribed finite prefixes, and the binary one-frequency
converges through all prefix lengths. This identifies the actual and formal spectra.
-/

@[expose] public section

namespace NormalityChecker.LambertActualDigits

open LambertDivisibilitySpectrum SimpleNormalityKernel
open Finset Filter
open scoped Topology

/-- Every multiplier on the chain is at least two. The index zero is unused. -/
abbrev ValidMultipliers (m : ℕ → ℕ) : Prop := ∀ k, 2 ≤ m k

/-- The real Lambert series, starting with the denominator exponent two. -/
noncomputable def lambertReal (m : ℕ → ℕ) : ℝ :=
  ∑' j : ℕ, (1 : ℝ) / (2 ^ chainDenom m (j + 1) - 1)

private theorem denom_pos {m : ℕ → ℕ} (hm : ValidMultipliers m) (k : ℕ) :
    0 < chainDenom m k :=
  (Nat.pow_pos (by decide : 0 < 2)).trans_le (pow_le_chainDenom hm k)

private theorem denom_ge_two {m : ℕ → ℕ} (hm : ValidMultipliers m) {k : ℕ}
    (hk : 0 < k) : 2 ≤ chainDenom m k := by
  rw [← chainDenom_one m]
  exact (chainDenom_strictMono hm).monotone hk

private theorem denom_add_two {m : ℕ → ℕ} (hm : ValidMultipliers m) {k : ℕ}
    (hk : 0 < k) (j : ℕ) : chainDenom m k + 2 * j ≤ chainDenom m (k + j) := by
  induction j with
  | zero => simp
  | succ j ih =>
    have h := chainDenom_growth hm (k + j) 1
    have h₂ := denom_ge_two hm (show 0 < k + j by omega)
    simp only [pow_one] at h
    rw [← Nat.add_assoc]
    omega

private theorem term_pos {m : ℕ → ℕ} (hm : ValidMultipliers m) (k : ℕ) :
    0 < (1 : ℝ) / (2 ^ chainDenom m k - 1) :=
  one_div_pos.mpr (sub_pos.mpr (one_lt_pow₀ (by norm_num) (denom_pos hm k).ne'))

private theorem term_le {m : ℕ → ℕ} (hm : ValidMultipliers m) {k : ℕ}
    (hk : 0 < k) (j : ℕ) :
    (1 : ℝ) / (2 ^ chainDenom m (k + j) - 1) ≤
      (4 / 3) / 2 ^ chainDenom m k * (1 / 4) ^ j := by
  have hpow : (4 : ℝ) ≤ 2 ^ chainDenom m (k + j) :=
    (show (4 : ℝ) = 2 ^ (2 : ℕ) by norm_num).le.trans
      (pow_le_pow_right₀ (by norm_num) (denom_ge_two hm (by omega)))
  have hb := denom_add_two hm hk j
  calc
    (1 : ℝ) / (2 ^ chainDenom m (k + j) - 1) ≤ (4 / 3) / 2 ^ chainDenom m (k + j) := by
      apply (div_le_div_iff₀ (by linarith) (by positivity)).2
      linarith
    _ ≤ (4 / 3) / 2 ^ (chainDenom m k + 2 * j) :=
      div_le_div_of_nonneg_left (by norm_num) (by positivity)
        (pow_le_pow_right₀ (by norm_num) hb)
    _ = _ := by
      rw [pow_add, pow_mul, show (2 : ℝ) ^ (2 : ℕ) = 4 by norm_num,
        show (1 / 4 : ℝ) = (4 : ℝ)⁻¹ by simp, inv_pow]
      simp only [div_eq_mul_inv, mul_inv_rev]
      ring

private theorem tail_majorant_hasSum (a : ℕ) :
    HasSum (fun j : ℕ => ((4 / 3 : ℝ) / 2 ^ a) * (1 / 4) ^ j) ((16 / 9 : ℝ) / 2 ^ a) := by
  convert (hasSum_geometric_of_lt_one (r := (1 / 4 : ℝ)) (by norm_num)
    (by norm_num)).mul_left ((4 / 3 : ℝ) / 2 ^ a) using 1
  ring

private theorem tail_summable {m : ℕ → ℕ} (hm : ValidMultipliers m) {k : ℕ}
    (hk : 0 < k) : Summable (fun j : ℕ => (1 : ℝ) / (2 ^ chainDenom m (k + j) - 1)) :=
  Summable.of_nonneg_of_le (fun j => (term_pos hm (k + j)).le) (term_le hm hk)
    (tail_majorant_hasSum _).summable

private theorem tail_le {m : ℕ → ℕ} (hm : ValidMultipliers m) {k : ℕ}
    (hk : 0 < k) :
    (∑' j : ℕ, (1 : ℝ) / (2 ^ chainDenom m (k + j) - 1)) ≤
      (16 / 9 : ℝ) / 2 ^ chainDenom m k := by
  rw [← (tail_majorant_hasSum (chainDenom m k)).tsum_eq]
  exact (tail_summable hm hk).tsum_le_tsum (term_le hm hk) (tail_majorant_hasSum _).summable

/-- The series defining the real Lambert sum is summable. -/
theorem lambertReal_summable {m : ℕ → ℕ} (hm : ValidMultipliers m) :
    Summable (fun j : ℕ => (1 : ℝ) / (2 ^ chainDenom m (j + 1) - 1)) := by
  simpa only [Nat.add_comm] using tail_summable hm (show 0 < 1 by decide)

private theorem lambertReal_le {m : ℕ → ℕ} (hm : ValidMultipliers m) :
    lambertReal m ≤ 4 / 9 := by
  simpa [lambertReal, Nat.add_comm 1, chainDenom_one, show (16 / 9 : ℝ) / 2 ^ (2 : ℕ) = 4 / 9 by norm_num]
    using tail_le hm (show 0 < 1 by decide)

/-- The Lambert sum lies strictly between zero and one. -/
theorem lambertReal_pos_lt_one {m : ℕ → ℕ} (hm : ValidMultipliers m) :
    0 < lambertReal m ∧ lambertReal m < 1 :=
  ⟨(lambertReal_summable hm).tsum_pos (fun j => (term_pos hm (j + 1)).le) 0 (term_pos hm 1),
    (lambertReal_le hm).trans_lt (by norm_num)⟩

private theorem prefix_sum {m : ℕ → ℕ} (hm : ValidMultipliers m) (i : ℕ) :
    (∑ j ∈ range i, (1 : ℝ) / (2 ^ chainDenom m (j + 1) - 1)) =
      (prefixWord m i : ℝ) / (2 ^ chainDenom m i - 1) := by
  induction i with
  | zero => norm_num [chainDenom, prefixWord]
  | succ i ih =>
    let B : ℝ := 2 ^ chainDenom m i
    let q := multiplier m i
    have hB : 1 < B := one_lt_pow₀ (by norm_num) (denom_pos hm i).ne'
    have h₁ : B - 1 ≠ 0 := sub_ne_zero.mpr hB.ne'
    have h₂ : B ^ q - 1 ≠ 0 := by
      apply sub_ne_zero.mpr
      apply (one_lt_pow₀ hB _).ne'
      unfold q multiplier
      split <;> first | decide | exact (show 0 < m i by have := hm i; omega).ne'
    rw [sum_range_succ, ih]
    change (prefixWord m i : ℝ) / (B - 1) + 1 / (2 ^ (q * chainDenom m i) - 1) =
      ((prefixWord m i * (∑ j ∈ range q, 2 ^ (j * chainDenom m i)) + 1 : ℕ) : ℝ) /
        (2 ^ (q * chainDenom m i) - 1)
    push_cast
    simp only [Nat.mul_comm _ (chainDenom m i), pow_mul]
    change (prefixWord m i : ℝ) / (B - 1) + 1 / (B ^ q - 1) =
      ((prefixWord m i : ℝ) * (∑ j ∈ range q, B ^ j) + 1) / (B ^ q - 1)
    have hg := geom_sum_mul B q
    field_simp
    linear_combination -(prefixWord m i : ℝ) * hg

private theorem split_real {m : ℕ → ℕ} (hm : ValidMultipliers m) (i : ℕ) :
    lambertReal m = (prefixWord m i : ℝ) / (2 ^ chainDenom m i - 1) +
      ∑' j : ℕ, (1 : ℝ) / (2 ^ chainDenom m (i + 1 + j) - 1) := by
  rw [lambertReal, ← (lambertReal_summable hm).sum_add_tsum_nat_add i, prefix_sum hm]
  congr 1
  congr 1
  funext j
  rw [show j + i + 1 = i + 1 + j by omega]

private theorem positive_error_le {m : ℕ → ℕ} (hm : ValidMultipliers m) (i : ℕ) :
    0 < lambertReal m - (prefixWord m i : ℝ) / (2 ^ chainDenom m i - 1) ∧
    lambertReal m - (prefixWord m i : ℝ) / (2 ^ chainDenom m i - 1) ≤
      (16 / 9 : ℝ) / 2 ^ chainDenom m (i + 1) := by
  rw [split_real hm i, add_sub_cancel_left]
  exact ⟨(tail_summable hm (by omega)).tsum_pos (fun j => (term_pos hm _).le) 0
    (term_pos hm _), tail_le hm (by omega)⟩

private theorem scaled_error_le {m : ℕ → ℕ} (hm : ValidMultipliers m) (i : ℕ) :
    (2 : ℝ) ^ chainDenom m i *
      (lambertReal m - (prefixWord m i : ℝ) / (2 ^ chainDenom m i - 1)) ≤
      (16 / 9 : ℝ) / 2 ^ chainDenom m i := by
  have h := chainDenom_growth hm i 1
  simp only [pow_one, two_mul] at h
  have hp : (2 : ℝ) ^ chainDenom m i * 2 ^ chainDenom m i ≤
      2 ^ chainDenom m (i + 1) := by
    rw [← pow_add]
    exact pow_le_pow_right₀ (by norm_num) h
  have he := (positive_error_le hm i).2
  calc
    _ ≤ (2 : ℝ) ^ chainDenom m i * ((16 / 9 : ℝ) / 2 ^ chainDenom m (i + 1)) :=
      mul_le_mul_of_nonneg_left he (by positivity)
    _ ≤ _ := by
      have h := mul_le_mul_of_nonneg_left hp (show (0 : ℝ) ≤ 16 / 9 by norm_num)
      apply (le_div_iff₀ (by positivity)).2
      rw [mul_comm ((2 : ℝ) ^ chainDenom m i), mul_assoc, div_mul_eq_mul_div]
      exact (div_le_iff₀ (by positivity)).2 (by simpa [mul_assoc] using h)

/-- At every positive chain level the canonical binary prefix is exactly the prescribed word. -/
theorem lambertReal_floor_prefix {m : ℕ → ℕ} (hm : ValidMultipliers m) {i : ℕ}
    (hi : 0 < i) :
    ⌊(2 : ℝ) ^ chainDenom m i * lambertReal m⌋₊ = prefixWord m i := by
  let B : ℝ := 2 ^ chainDenom m i
  let w : ℝ := prefixWord m i
  let p := w / (B - 1)
  have hB : 1 < B := one_lt_pow₀ (by norm_num) (denom_pos hm i).ne'
  have hB₄ : (4 : ℝ) ≤ B := (show (4 : ℝ) = 2 ^ (2 : ℕ) by norm_num).le.trans
    (pow_le_pow_right₀ (by norm_num) (denom_ge_two hm hi))
  have hp : 0 ≤ p := div_nonneg (by positivity) (by linarith)
  have hid : B * p = w + p := by
    dsimp [p]
    field_simp
    ring
  have h := (positive_error_le hm i).1
  change 0 < lambertReal m - p at h
  have hscale := scaled_error_le hm i
  change B * (lambertReal m - p) ≤ (16 / 9 : ℝ) / B at hscale
  have hbound : (16 / 9 : ℝ) / B ≤ 4 / 9 := by
    apply (div_le_iff₀ (by linarith)).2
    linarith
  have hlower := mul_pos (show 0 < B by linarith) h
  apply (Nat.floor_eq_iff (mul_nonneg (by positivity) (lambertReal_pos_lt_one hm).1.le)).2
  change w ≤ B * lambertReal m ∧ B * lambertReal m < w + 1
  rw [mul_sub, hid] at hlower hscale
  constructor <;> linarith [lambertReal_le hm]

/-- The approximants with odd denominator prove irrationality of every valid Lambert sum. -/
theorem irrational_lambertReal {m : ℕ → ℕ} (hm : ValidMultipliers m) :
    Irrational (lambertReal m) := by
  rintro ⟨q, hq⟩
  let i := 2 * q.den + 1
  let a := chainDenom m i
  let B : ℝ := 2 ^ a
  let w := prefixWord m i
  let z : ℤ := q.num * ((2 : ℤ) ^ a - 1) - (w : ℤ) * q.den
  have hd : (0 : ℝ) < q.den := by exact_mod_cast q.den_pos
  have hlt : 2 * q.den < 2 ^ a := by
    have h₁ : i ≤ a := (Nat.lt_two_pow_self (n := i)).le.trans (pow_le_chainDenom hm i)
    exact (show 2 * q.den < i by dsimp [i]; omega).trans_le
      (h₁.trans (Nat.lt_two_pow_self (n := a)).le)
  have hB : 2 * (q.den : ℝ) < B := by dsimp [B]; exact_mod_cast hlt
  have hB₁ : 1 < B := one_lt_pow₀ (by norm_num) (denom_pos hm i).ne'
  let E := lambertReal m - (w : ℝ) / (B - 1)
  have he : 0 < E := (positive_error_le hm i).1
  have hscale : B * E ≤ (16 / 9 : ℝ) / B := scaled_error_le hm i
  have hz : (z : ℝ) = (q.den : ℝ) * (B - 1) * E := by
    dsimp only [z, E]
    push_cast
    rw [← hq, Rat.cast_def]
    change (q.num : ℝ) * (B - 1) - (w : ℝ) * q.den =
      (q.den : ℝ) * (B - 1) * ((q.num : ℝ) / q.den - (w : ℝ) / (B - 1))
    field_simp
  have hzpos : (0 : ℝ) < z := by rw [hz]; positivity
  have hzlt : (z : ℝ) < 1 := calc
    _ ≤ (q.den : ℝ) * (B * E) := by
      rw [hz, mul_assoc]
      gcongr
      linarith
    _ ≤ (q.den : ℝ) * ((16 / 9 : ℝ) / B) := by gcongr
    _ < 1 := by
      rw [← mul_div_assoc, div_lt_one (by positivity)]
      linarith
  have hzpos' : (0 : ℤ) < z := by exact_mod_cast hzpos
  have hzlt' : z < (1 : ℤ) := by exact_mod_cast hzlt
  omega

private theorem canonical_digit_eq_mod {x : ℝ} (hx : 0 ≤ x) (n : ℕ) :
    wordAt 2 1 x n = ⌊(2 : ℝ) ^ (n + 1) * x⌋₊ % 2 := by
  let y := (2 : ℝ) ^ n * x
  have hy : 0 ≤ y := by positivity
  have h₂y : 0 ≤ 2 * y := by positivity
  have hfr : 0 ≤ 2 * Int.fract y := by positivity [Int.fract_nonneg y]
  have hbit : wordAt 2 1 x n < 2 := by
    apply (Nat.floor_lt (by simp [shift, y, hfr])).mpr
    have := Int.fract_lt_one y
    change (2 : ℝ) ^ (1 : ℕ) * Int.fract y < (2 : ℕ)
    norm_num
    linarith
  have h : (wordAt 2 1 x n : ℤ) = (⌊2 * y⌋₊ : ℤ) - 2 * (⌊y⌋₊ : ℤ) := by
    change (⌊(2 : ℝ) ^ (1 : ℕ) * Int.fract y⌋₊ : ℤ) = _
    rw [pow_one, Int.natCast_floor_eq_floor hfr, Int.natCast_floor_eq_floor h₂y,
      Int.natCast_floor_eq_floor hy, Int.fract]
    rw [mul_sub, ← Int.cast_ofNat (R := ℝ) 2, ← Int.cast_mul, Int.floor_sub_intCast]
  rw [show (2 : ℝ) ^ (n + 1) * x = 2 * y by simp [y, pow_succ]; ring]
  omega

private def bit (w j : ℕ) : ℝ := ((w.testBit j).toNat : ℝ)

private theorem bit_nonneg (w j : ℕ) : 0 ≤ bit w j := by unfold bit; positivity

private theorem bit_le_one (w j : ℕ) : bit w j ≤ 1 := by
  unfold bit
  cases w.testBit j <;> norm_num

private def periodicBit (a w n : ℕ) : ℝ := bit w (a - 1 - n % a)

private theorem periodicBit_periodic (a w : ℕ) : Function.Periodic (periodicBit a w) a := by
  intro n
  simp [periodicBit]

/-- The bit at a zero-based position in the periodic repetition of the padded prefix word. -/
def modelBit (m : ℕ → ℕ) (i : ℕ) : ℕ → ℝ :=
  fun n => (((prefixWord m i).testBit (chainDenom m i - 1 - n % chainDenom m i)).toNat : ℝ)

private theorem modelBit_periodic (m : ℕ → ℕ) (i : ℕ) :
    Function.Periodic (modelBit m i) (chainDenom m i) :=
  periodicBit_periodic _ _

/-- Within the first period, the periodic model agrees with the canonical digits. -/
theorem actual_eq_model {m : ℕ → ℕ} (hm : ValidMultipliers m) {i n : ℕ}
    (hi : 0 < i) (hn : n < chainDenom m i) :
    (wordAt 2 1 (lambertReal m) n : ℝ) = modelBit m i n := by
  let a := chainDenom m i
  let d := a - 1 - n
  have ha : a = n + 1 + d := by dsimp [d]; omega
  have hpow : (2 : ℝ) ^ a * lambertReal m / (↑(2 ^ d : ℕ) : ℝ) =
      2 ^ (n + 1) * lambertReal m := by
    conv_lhs => rw [ha, pow_add, Nat.cast_pow, Nat.cast_ofNat]
    field_simp
  have hfloor : ⌊(2 : ℝ) ^ (n + 1) * lambertReal m⌋₊ = prefixWord m i / 2 ^ d := by
    rw [← hpow, Nat.floor_div_natCast, lambertReal_floor_prefix hm hi]
  simp only [canonical_digit_eq_mod (lambertReal_pos_lt_one hm).1.le, hfloor,
    modelBit, Nat.mod_eq_of_lt hn, Nat.toNat_testBit, d, a]

private theorem geom_succ_left (B q : ℕ) : geom B (q + 1) = B * geom B q + 1 := by
  rw [geom, sum_range_succ', geom, mul_sum]
  simp [pow_succ', add_comm]

private theorem bit_repeat {a w : ℕ} (hw : w < 2 ^ a)
    (q j : ℕ) (hj : j < q * a) :
    bit (w * geom (2 ^ a) q) j = bit w (j % a) := by
  induction q generalizing j with
  | zero => simp at hj
  | succ q ih =>
    have hw' : w * geom (2 ^ a) (q + 1) = 2 ^ a * (w * geom (2 ^ a) q) + w := by
      rw [geom_succ_left]
      ring
    simp only [bit, hw', Nat.testBit_two_pow_mul_add _ hw]
    split_ifs with h
    · rw [Nat.mod_eq_of_lt h]
    · have hj' : j - a < q * a := by rw [Nat.succ_mul] at hj; omega
      have hd : (j - a) % a = j % a := by
        conv_rhs => rw [show j = (j - a) + a by omega, Nat.add_mod_right]
      simpa only [bit, hd] using ih (j - a) hj'

private theorem period_repeat {a w : ℕ} (ha : 0 < a) (hw : w < 2 ^ a)
    {q : ℕ} (hq : 0 < q) (n : ℕ) :
    periodicBit (q * a) (w * geom (2 ^ a) q) n = periodicBit a w n := by
  have hb : 0 < q * a := Nat.mul_pos hq ha
  have hr := Nat.mod_lt n hb
  have hmod : (q * a - 1 - n % (q * a)) % a = a - 1 - n % a := by
    let j := q * a - 1 - n % (q * a)
    have hsum : j + n % (q * a) + 1 = q * a := by dsimp [j]; omega
    have hdvd : a ∣ q * a := dvd_mul_left _ _
    have h₁ : n % (q * a) ≡ n % a [MOD a] := by
      simp [Nat.ModEq, Nat.mod_mod_of_dvd n hdvd]
    have h₂ := Nat.mod_lt j ha
    have h₃ := Nat.mod_lt n ha
    have he := ((show j ≡ j % a [MOD a] by simp [Nat.ModEq]).add h₁).add_right 1
    rw [hsum] at he
    have hvdvd : a ∣ j % a + n % a + 1 :=
      Nat.modEq_zero_iff_dvd.mp (he.symm.trans (Nat.modEq_zero_iff_dvd.mpr hdvd))
    obtain ⟨v, he'⟩ := hvdvd
    have hv : v = 1 := by
      by_contra! h
      rcases Nat.lt_or_gt_of_ne h with hv | hv
      · have : v = 0 := by omega
        simp [this] at he'
      · have hh := Nat.mul_le_mul_left a (show 2 ≤ v by omega)
        omega
    rw [hv, mul_one] at he'
    change j % a = _
    omega
  unfold periodicBit
  rw [bit_repeat hw q _ (by omega), hmod]

private def carryDelta (t j : ℕ) : ℝ :=
  (if j = t then 1 else 0) - (if j < t then 1 else 0)

private theorem bit_increment (w j : ℕ) :
    bit (w + 1) j - bit w j = carryDelta (multiplicity 2 (w + 1)) j := by
  let t := multiplicity 2 (w + 1)
  have hnot : ¬2 ^ (t + 1) ∣ w + 1 := by
    rw [Nat.pow_dvd_iff_le_multiplicity (by decide : (2 : ℕ) ≠ 1) (by omega : w + 1 ≠ 0)]
    exact Nat.not_succ_le_self _
  obtain ⟨v, hv⟩ := pow_multiplicity_dvd 2 (w + 1)
  change w + 1 = 2 ^ t * v at hv
  have hodd : v % 2 = 1 := by
    by_contra! h
    have hh : v = 2 * (v / 2) := by omega
    exact hnot ⟨v / 2, by rw [pow_succ, mul_assoc, ← hh]; exact hv⟩
  have hnew : w + 1 = 2 ^ (t + 1) * (v / 2) + 2 ^ t := by
    rw [hv, pow_succ, mul_assoc, ← mul_add_one]
    congr 1
    omega
  have hp : 0 < 2 ^ t := by positivity
  have hold : w = 2 ^ (t + 1) * (v / 2) + (2 ^ t - 1) := by omega
  have hlt : 2 ^ t < 2 ^ (t + 1) := by rw [pow_succ]; omega
  change bit (w + 1) j - bit w j = carryDelta t j
  conv_lhs => rw [hnew, hold]
  unfold bit
  rw [Nat.testBit_two_pow_mul_add _ hlt, Nat.testBit_two_pow_mul_add _ (by omega)]
  rcases lt_trichotomy j t with h | rfl | h
  · simp [carryDelta, h, h.ne, show j < t + 1 by omega, h.ne']
  · simp [carryDelta]
  · simp [carryDelta, h.ne', h.not_gt, show ¬j < t + 1 by omega]

private theorem index_lt_denom {m : ℕ → ℕ} (hm : ValidMultipliers m) (i : ℕ) :
    i < chainDenom m i := Nat.lt_two_pow_self.trans_le (pow_le_chainDenom hm i)

private theorem model_step_delta {m : ℕ → ℕ} (hm : ValidMultipliers m) {i : ℕ}
    (hi : 0 < i) (n : ℕ) :
    modelBit m (i + 1) n - modelBit m i n =
      carryDelta (trailingOnes m i) (chainDenom m (i + 1) - 1 - n % chainDenom m (i + 1)) := by
  let a := chainDenom m i
  let b := chainDenom m (i + 1)
  let w := prefixWord m i
  let q := m i
  let t := trailingOnes m i
  let j := b - 1 - n % b
  let r := w * geom (2 ^ a) q
  have hq : 0 < q := (by decide : 0 < 2).trans_le (hm i)
  have hb : b = q * a := chainDenom_step m hi
  have hw := (prefixWord_bounds hm i).2
  change w + 1 < 2 ^ a at hw
  have ht : t < a := (trailingOnes_le hm i).trans_lt (index_lt_denom hm i)
  have hr : r = 2 ^ a * (w * geom (2 ^ a) (q - 1)) + w := by
    have h := geom_succ_left (2 ^ a) (q - 1)
    rw [show q - 1 + 1 = q by omega] at h
    dsimp [r]
    rw [h]
    ring
  have hword : prefixWord m (i + 1) = r + 1 := by
    rw [prefixWord_step m hi]
    change w * (∑ l ∈ range q, 2 ^ (l * a)) + 1 = r + 1
    simp only [r, geom, Nat.mul_comm _ a, pow_mul]
  have hrep : periodicBit b r n = modelBit m i n := by
    rw [hb]
    exact period_repeat (a := a) (w := w) (denom_pos hm i) (by omega) hq n
  rw [← hrep]
  change bit (prefixWord m (i + 1)) j - bit r j = carryDelta t j
  rw [hword, hr, Nat.add_assoc]
  simp only [bit, Nat.testBit_two_pow_mul_add _ hw,
    Nat.testBit_two_pow_mul_add _ (show w < 2 ^ a by omega)]
  split_ifs with hj
  · exact bit_increment w j
  · simp [carryDelta, show j ≠ t by omega, show ¬j < t by omega]

private theorem sum_periodic_mul {f : ℕ → ℝ} {a : ℕ} (h : Function.Periodic f a) (q : ℕ) :
    ∑ n ∈ range (q * a), f n = (q : ℝ) * ∑ n ∈ range a, f n := by
  induction q with
  | zero => simp
  | succ q ih =>
    rw [Nat.succ_mul, sum_range_add, ih, Nat.cast_succ, add_mul, one_mul]
    congr 1
    apply sum_congr rfl
    intro n _
    simpa [Nat.add_comm, Nat.mul_comm] using h.nsmul q n

private theorem sum_periodic {f : ℕ → ℝ} {a : ℕ} (h : Function.Periodic f a) (N : ℕ) :
    ∑ n ∈ range N, f n =
      (N / a : ℕ) * (∑ n ∈ range a, f n) + ∑ n ∈ range (N % a), f n := by
  conv_lhs =>
    rw [← Nat.div_add_mod N a, Nat.mul_comm a (N / a), sum_range_add, sum_periodic_mul h]
  congr 1
  apply sum_congr rfl
  intro n _
  simpa [Nat.add_comm, Nat.mul_comm] using h.nsmul (N / a) n

private theorem sum_indicator_lt {t b : ℕ} (ht : t ≤ b) :
    ∑ j ∈ range b, (if j < t then 1 else 0 : ℝ) = t := by
  calc
    _ = ∑ j ∈ range t, (if j < t then 1 else 0 : ℝ) := by
      symm
      apply sum_subset (range_mono ht)
      intro j _ hj
      simp [show ¬j < t from fun h => hj (mem_range.mpr h)]
    _ = t := by
      have h : ∀ j ∈ range t, (if j < t then 1 else 0 : ℝ) = 1 := by
        intro j hj
        simp [(mem_range.mp hj)]
      rw [sum_congr rfl h]
      simp

private theorem sum_period_delta {m : ℕ → ℕ} (hm : ValidMultipliers m) {i : ℕ}
    (hi : 0 < i) :
    ∑ n ∈ range (chainDenom m (i + 1)), (modelBit m (i + 1) n - modelBit m i n) =
      1 - (trailingOnes m i : ℝ) := by
  let b := chainDenom m (i + 1)
  let t := trailingOnes m i
  have ht : t < b := (trailingOnes_le hm i).trans_lt
    ((index_lt_denom hm i).trans ((chainDenom_strictMono hm) (Nat.lt_succ_self i)))
  calc
    _ = ∑ n ∈ range b, carryDelta t (b - 1 - n) := by
      apply sum_congr rfl
      intro n hn
      rw [model_step_delta hm hi, Nat.mod_eq_of_lt (mem_range.mp hn)]
    _ = ∑ j ∈ range b, carryDelta t j := by
      exact sum_range_reflect (carryDelta t) b
    _ = _ := by
      unfold carryDelta
      rw [sum_sub_distrib, sum_indicator_lt ht.le]
      simp [ht, t]

private noncomputable def modelMean (m : ℕ → ℕ) (i : ℕ) : ℝ :=
  (∑ n ∈ range (chainDenom m i), modelBit m i n) / chainDenom m i

private theorem modelMean_step {m : ℕ → ℕ} (hm : ValidMultipliers m) {i : ℕ}
    (hi : 0 < i) : modelMean m (i + 1) = modelMean m i + freqTerm m i := by
  have h := sum_period_delta hm hi
  rw [sum_sub_distrib, chainDenom_step m hi,
    sum_periodic_mul (modelBit_periodic m i)] at h
  unfold modelMean freqTerm
  rw [chainDenom_step m hi]
  push_cast
  have ha : (0 : ℝ) < chainDenom m i := by exact_mod_cast denom_pos hm i
  have hq : (0 : ℝ) < m i := by exact_mod_cast (show 0 < m i by have := hm i; omega)
  field_simp
  linarith

/-- The proportion of ones among the first `N` digits of the level-`i` periodic model. -/
noncomputable def modelFreq (m : ℕ → ℕ) (i N : ℕ) : ℝ :=
  (∑ n ∈ range N, modelBit m i n) / N

/-- At most `i + 1` positions change over one period of the level-`i + 1` model. -/
theorem modelBit_period_edits_le {m : ℕ → ℕ} (hm : ValidMultipliers m) {i : ℕ}
    (hi : 0 < i) :
    ∑ n ∈ range (chainDenom m (i + 1)), |modelBit m (i + 1) n - modelBit m i n| ≤
      (i : ℝ) + 1 := by
  let b := chainDenom m (i + 1)
  let t := trailingOnes m i
  have ht : t ≤ i := trailingOnes_le hm i
  have hb : t + 1 ≤ b := by
    have := index_lt_denom hm (i + 1)
    omega
  calc
    _ = ∑ n ∈ range b, |carryDelta t (b - 1 - n)| := by
      apply sum_congr rfl
      intro n hn
      rw [model_step_delta hm hi, Nat.mod_eq_of_lt (mem_range.mp hn)]
    _ = ∑ j ∈ range b, |carryDelta t j| := sum_range_reflect (fun j => |carryDelta t j|) b
    _ ≤ ∑ j ∈ range b, (if j < t + 1 then 1 else 0 : ℝ) := by
      apply sum_le_sum
      intro j _
      rcases lt_trichotomy j t with h | rfl | h
      · simp [carryDelta, h, h.ne, show j < t + 1 by omega]
      · simp [carryDelta]
      · simp [carryDelta, h.ne', h.not_gt, show ¬j < t + 1 by omega]
    _ = (↑(t + 1) : ℝ) := sum_indicator_lt hb
    _ ≤ _ := by exact_mod_cast Nat.succ_le_succ ht

private theorem modelEdit_step_bound {m : ℕ → ℕ} (hm : ValidMultipliers m) {i : ℕ}
    (hi : 0 < i) (N : ℕ) :
    (∑ n ∈ range N, |modelBit m (i + 1) n - modelBit m i n|) / N ≤
      3 * ((i : ℝ) + 1) / chainDenom m (i + 1) := by
  let b := chainDenom m (i + 1)
  let t := trailingOnes m i
  let f := fun n => |modelBit m (i + 1) n - modelBit m i n|
  have hb : 0 < b := denom_pos hm _
  have hbr : (0 : ℝ) < b := by exact_mod_cast hb
  have ht : t ≤ i := trailingOnes_le hm i
  have hhalf : 2 * (i + 1) ≤ b := by
    have h := chainDenom_growth hm i 1
    simp only [pow_one] at h
    exact (Nat.mul_le_mul_left 2 (index_lt_denom hm i)).trans h
  have hper : Function.Periodic f b := by
    intro n
    simp only [f, model_step_delta hm hi]
    change |carryDelta t (b - 1 - (n + b) % b)| = |carryDelta t (b - 1 - n % b)|
    rw [Nat.add_mod_right]
  change (∑ n ∈ range N, f n) / (N : ℝ) ≤ 3 * ((i : ℝ) + 1) / (b : ℝ)
  by_cases hsmall : N ≤ b - (i + 1)
  · have hz : ∑ n ∈ range N, f n = 0 := by
      apply sum_eq_zero
      intro n hn
      have h₁ := mem_range.mp hn
      have h₂ : n < b := by omega
      dsimp only [f]
      rw [model_step_delta hm hi]
      change |carryDelta t (b - 1 - n % b)| = 0
      rw [Nat.mod_eq_of_lt h₂]
      simp [carryDelta, show b - 1 - n ≠ t by omega, show ¬b - 1 - n < t by omega]
    rw [hz, zero_div]
    positivity
  · have hN : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
    have hrem : ∑ n ∈ range (N % b), f n ≤ ∑ n ∈ range b, f n :=
      sum_le_sum_of_subset_of_nonneg (range_mono (Nat.mod_lt N hb).le)
        (fun n _ _ => abs_nonneg _)
    have hcost : ∑ n ∈ range b, f n ≤ (i : ℝ) + 1 := modelBit_period_edits_le hm hi
    have hQ : ((N / b : ℕ) : ℝ) * b ≤ N := by exact_mod_cast Nat.div_mul_le_self N b
    have hNlarge : (b : ℝ) ≤ 2 * N := by exact_mod_cast (show b ≤ 2 * N by omega)
    rw [sum_periodic hper]
    apply (div_le_div_iff₀ hN hbr).2
    have hu : ((N / b : ℕ) : ℝ) * (∑ n ∈ range b, f n) +
        ∑ n ∈ range (N % b), f n ≤ (((N / b : ℕ) : ℝ) + 1) * ((i : ℝ) + 1) := by
      rw [add_mul, one_mul]
      gcongr
      exact hrem.trans hcost
    calc
      _ ≤ ((((N / b : ℕ) : ℝ) + 1) * ((i : ℝ) + 1)) * b := by gcongr
      _ = (((N / b : ℕ) : ℝ) * b + b) * ((i : ℝ) + 1) := by ring
      _ ≤ (N + 2 * N) * ((i : ℝ) + 1) := by gcongr
      _ = _ := by ring

/-- Successive periodic frequencies differ by a summable bound, uniformly in the prefix length. -/
theorem modelFreq_step_bound {m : ℕ → ℕ} (hm : ValidMultipliers m) {i : ℕ}
    (hi : 0 < i) (N : ℕ) :
    |modelFreq m (i + 1) N - modelFreq m i N| ≤
      3 * ((i : ℝ) + 1) / chainDenom m (i + 1) := by
  rw [modelFreq, modelFreq, ← sub_div, abs_div, ← sum_sub_distrib,
    show |(N : ℝ)| = (N : ℝ) from abs_of_nonneg (Nat.cast_nonneg N)]
  exact (div_le_div_of_nonneg_right (abs_sum_le_sum_abs _ _) (by positivity)).trans
    (modelEdit_step_bound hm hi N)

private theorem modelMean_tendsto {m : ℕ → ℕ} (hm : ValidMultipliers m) :
    Tendsto (fun k : ℕ => modelMean m (k + 1)) atTop (𝓝 (lambertFreq m)) := by
  have hsum := (freqTerm_summable hm).of_norm
  have hmean (k : ℕ) : modelMean m (k + 1) = 1 / 2 + ∑ j ∈ range k, freqTerm m (j + 1) := by
    induction k with
    | zero => norm_num [modelMean, modelBit, chainDenom_one, prefixWord_one, sum_range_succ]
    | succ k ih =>
      rw [modelMean_step hm (show 0 < k + 1 by omega), ih, sum_range_succ]
      ring
  simpa only [hmean, lambertFreq] using tendsto_const_nhds.add hsum.hasSum.tendsto_sum_nat

private theorem modelFreq_tendsto (m : ℕ → ℕ) (i : ℕ) (ha : 0 < chainDenom m i) :
    Tendsto (modelFreq m i) atTop (𝓝 (modelMean m i)) := by
  let a := chainDenom m i
  let f := modelBit m i
  have hf (n : ℕ) : 0 ≤ f n ∧ f n ≤ 1 := ⟨bit_nonneg _ _, bit_le_one _ _⟩
  have hsum (r : ℕ) : 0 ≤ ∑ n ∈ range r, f n ∧ ∑ n ∈ range r, f n ≤ (r : ℝ) := by
    refine ⟨sum_nonneg (fun n _ => (hf n).1), ?_⟩
    simpa using sum_le_sum (s := range r) (fun n _ => (hf n).2)
  have hmean : 0 ≤ modelMean m i ∧ modelMean m i ≤ 1 := by
    have h : (0 : ℝ) < a := by exact_mod_cast ha
    exact ⟨div_nonneg (hsum a).1 h.le, (div_le_one h).2 (hsum a).2⟩
  have hbound (N : ℕ) (hN : 0 < N) :
      |modelFreq m i N - modelMean m i| ≤ (a : ℝ) / N := by
    have hNr : (0 : ℝ) < N := by exact_mod_cast hN
    have ha' : (a : ℝ) ≠ 0 := by exact_mod_cast ha.ne'
    have hdecomp : (N : ℝ) = ((N / a : ℕ) : ℝ) * a + (N % a : ℕ) := by
      exact_mod_cast (by rw [mul_comm, Nat.div_add_mod] : N = N / a * a + N % a)
    have he : modelFreq m i N - modelMean m i =
        ((∑ n ∈ range (N % a), f n) - (N % a : ℕ) * modelMean m i) / N := by
      unfold modelFreq modelMean
      rw [sum_periodic (modelBit_periodic m i)]
      let C := ∑ n ∈ range a, f n
      let U := ∑ n ∈ range (N % a), f n
      change (((N / a : ℕ) : ℝ) * C + U) / (N : ℝ) - C / (a : ℝ) =
        (U - ((N % a : ℕ) : ℝ) * (C / (a : ℝ))) / (N : ℝ)
      field_simp [ha', hNr.ne']
      rw [hdecomp]
      ring
    have hr : ((N % a : ℕ) : ℝ) ≤ a := by exact_mod_cast (Nat.mod_lt N ha).le
    have hm₀ : 0 ≤ (↑(N % a) : ℝ) * modelMean m i :=
      mul_nonneg (by positivity) hmean.1
    have hm₁ : (↑(N % a) : ℝ) * modelMean m i ≤ ((N % a : ℕ) : ℝ) :=
      mul_le_of_le_one_right (by positivity) hmean.2
    rw [he, abs_div, abs_of_pos hNr, div_le_div_iff_of_pos_right hNr, abs_le]
    constructor <;> linarith [(hsum (N % a)).1, (hsum (N % a)).2]
  apply tendsto_iff_dist_tendsto_zero.mpr
  refine squeeze_zero' (Eventually.of_forall fun _ => dist_nonneg) ?_
    (tendsto_const_div_atTop_nhds_zero_nat (a : ℝ))
  filter_upwards [eventually_ge_atTop (1 : ℕ)] with N hN
  simpa [Real.dist_eq] using hbound N hN

private theorem wordFreq_eq_sum_indicator (b L : ℕ) (x : ℝ) (w N : ℕ) :
    wordFreq b L x w N = (∑ n ∈ range N, (if wordAt b L x n = w then 1 else 0 : ℝ)) / N := by
  unfold wordFreq wordCount
  congr 1
  let S := (range N).filter fun n => wordAt b L x n = w
  change (S.card : ℝ) = _
  rw [show (S.card : ℝ) = ∑ n ∈ S, (1 : ℝ) by simp]
  dsimp only [S]
  rw [sum_filter]

private theorem digitFreq_one_eq_sum (x : ℝ) (N : ℕ) :
    digitFreq 2 x 1 N = (∑ n ∈ range N, (wordAt 2 1 x n : ℝ)) / N := by
  rw [digitFreq, wordFreq_eq_sum_indicator]
  congr 1
  apply sum_congr rfl
  intro n _
  have hbit : wordAt 2 1 x n < 2 := wordAt_lt (b := 2) (by decide) 1 x n
  interval_cases wordAt 2 1 x n <;> simp

private noncomputable def stepMajorant (i : ℕ) : ℝ := 3 * ((i : ℝ) + 1) / 2 ^ (i + 1)

private theorem stepMajorant_nonneg (i : ℕ) : 0 ≤ stepMajorant i := by
  unfold stepMajorant
  positivity

private theorem stepMajorant_summable : Summable stepMajorant := by
  have h := (hasSum_choose_mul_geometric_of_norm_lt_one (𝕜 := ℝ) 1
    (r := (1 / 2 : ℝ)) (by norm_num [Real.norm_eq_abs])).summable.mul_left (3 / 2)
  convert h using 1
  funext i
  simp only [stepMajorant, Nat.choose_one_right, Nat.cast_add, Nat.cast_one, pow_succ, div_pow,
    one_pow]
  ring

private theorem uniform_model_edits {m : ℕ → ℕ} (hm : ValidMultipliers m) {k : ℕ}
    (hk : 0 < k) (d N : ℕ) :
    (∑ n ∈ range N, |modelBit m (k + d) n - modelBit m k n|) / N ≤
      ∑ j ∈ range d, stepMajorant (k + j) := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [← Nat.add_assoc, sum_range_succ]
    have h : (∑ n ∈ range N, |modelBit m (k + d + 1) n - modelBit m (k + d) n|) / N ≤
        stepMajorant (k + d) := by
      apply (modelEdit_step_bound hm (by omega) N).trans
      unfold stepMajorant
      apply div_le_div_of_nonneg_left (by positivity) (by positivity)
      exact_mod_cast pow_le_chainDenom hm (k + d + 1)
    calc
      _ ≤ (∑ n ∈ range N, (|modelBit m (k + d + 1) n - modelBit m (k + d) n| +
          |modelBit m (k + d) n - modelBit m k n|)) / N :=
        div_le_div_of_nonneg_right (sum_le_sum fun n _ => abs_sub_le _ _ _) (by positivity)
      _ ≤ _ := by rw [sum_add_distrib, add_div]; linarith

private noncomputable def majorantTail (k : ℕ) : ℝ := ∑' j : ℕ, stepMajorant (k + j)

private theorem majorantTail_tendsto : Tendsto majorantTail atTop (𝓝 0) := by
  have h (k : ℕ) : majorantTail k = (∑' j, stepMajorant j) - ∑ j ∈ range k, stepMajorant j := by
    have hs := stepMajorant_summable.sum_add_tsum_nat_add k
    rw [majorantTail]
    simp only [Nat.add_comm k]
    linarith
  have hlim := (tendsto_const_nhds (x := ∑' j, stepMajorant j)).sub
    stepMajorant_summable.hasSum.tendsto_sum_nat
  simpa only [← h, sub_self] using hlim

/-- The tail of the periodic edit costs bounds the error for every actual prefix length. -/
theorem actualBit_model_edits_le {m : ℕ → ℕ} (hm : ValidMultipliers m) {k : ℕ}
    (hk : 0 < k) (N : ℕ) :
    (∑ n ∈ range N, |(wordAt 2 1 (lambertReal m) n : ℝ) - modelBit m k n|) / N ≤
      ∑' j : ℕ, 3 * (((k + j : ℕ) : ℝ) + 1) / 2 ^ (k + j + 1) := by
  have hN : N ≤ chainDenom m (k + N) := by
    have := index_lt_denom hm (k + N)
    omega
  have hmatch : ∀ n ∈ range N,
      (wordAt 2 1 (lambertReal m) n : ℝ) = modelBit m (k + N) n :=
    fun n hn => actual_eq_model hm (by omega) ((mem_range.mp hn).trans_le hN)
  simp only [sum_congr rfl fun n hn => congrArg (fun z : ℝ => |z - modelBit m k n|) (hmatch n hn)]
  apply (uniform_model_edits hm hk N N).trans
  have hs : Summable (fun j => stepMajorant (k + j)) := by
    simpa only [Nat.add_comm k] using (summable_nat_add_iff k).mpr stepMajorant_summable
  exact hs.sum_le_tsum (range N) (fun j _ => stepMajorant_nonneg _)

/-- The same uniform bound controls the error in the frequency of ones. -/
theorem actualFreq_model_error {m : ℕ → ℕ} (hm : ValidMultipliers m) {k : ℕ}
    (hk : 0 < k) (N : ℕ) :
    |digitFreq 2 (lambertReal m) 1 N - modelFreq m k N| ≤
      ∑' j : ℕ, 3 * (((k + j : ℕ) : ℝ) + 1) / 2 ^ (k + j + 1) := by
  rw [digitFreq_one_eq_sum, modelFreq, ← sub_div,
    abs_div, ← sum_sub_distrib, show |(N : ℝ)| = (N : ℝ) from abs_of_nonneg (Nat.cast_nonneg N)]
  exact (div_le_div_of_nonneg_right (abs_sum_le_sum_abs _ _) (Nat.cast_nonneg N)).trans
    (actualBit_model_edits_le hm hk N)

/-- The proportion of starts reading `11` in the periodic model, including cyclic joins. -/
noncomputable def modelPairFreq (m : ℕ → ℕ) (i N : ℕ) : ℝ :=
  (∑ n ∈ range N, modelBit m i n * modelBit m i (n + 1)) / N

private theorem wordFreq_eleven_eq (x : ℝ) (N : ℕ) :
    wordFreq 2 2 x 3 N =
      (∑ n ∈ range N, (wordAt 2 1 x n : ℝ) * (wordAt 2 1 x (n + 1) : ℝ)) / N := by
  open ConstraintSynthesis in
  have hword (n : ℕ) : wordAt 2 2 x n = 2 * wordAt 2 1 x n + wordAt 2 1 x (n + 1) := by
    have hp := congrArg Fin.val (wordPrefix_wordAtFin (b := 2) (k := 1) (by decide) x n)
    have hs := congrArg Fin.val (wordSuffix_wordAtFin (b := 2) (k := 1) (by decide) x n)
    change wordAt 2 2 x n / 2 = wordAt 2 1 x n at hp
    change wordAt 2 2 x n % 2 = wordAt 2 1 x (n + 1) at hs
    rw [← hp, ← hs, Nat.div_add_mod]
  rw [wordFreq_eq_sum_indicator]
  congr 1
  apply sum_congr rfl
  intro n _
  rw [hword]
  have h₀ : wordAt 2 1 x n < 2 := wordAt_lt (b := 2) (by decide) 1 x n
  have h₁ : wordAt 2 1 x (n + 1) < 2 := wordAt_lt (b := 2) (by decide) 1 x (n + 1)
  interval_cases wordAt 2 1 x n <;> interval_cases wordAt 2 1 x (n + 1) <;> norm_num

/-- For every prefix length, the tail edit budget controls the error in cyclic `11` counts. -/
theorem actualPairFreq_model_error {m : ℕ → ℕ} (hm : ValidMultipliers m) {k : ℕ}
    (hk : 0 < k) (N : ℕ) :
    |wordFreq 2 2 (lambertReal m) 3 N - modelPairFreq m k N| ≤
      4 * (∑' j : ℕ, 3 * (((k + j : ℕ) : ℝ) + 1) / 2 ^ (k + j + 1)) := by
  let x := lambertReal m
  let u := fun n => (wordAt 2 1 x n : ℝ)
  let v := modelBit m k
  let f := fun n => |u n - v n|
  have hf (n : ℕ) : 0 ≤ f n := abs_nonneg _
  have hu (n : ℕ) : 0 ≤ u n ∧ u n ≤ 1 := by
    have h : wordAt 2 1 x n < 2 := wordAt_lt (b := 2) (by decide) 1 x n
    refine ⟨by positivity, ?_⟩
    dsimp [u]
    exact_mod_cast (show wordAt 2 1 x n ≤ 1 by omega)
  have hv (n : ℕ) : 0 ≤ v n ∧ v n ≤ 1 := ⟨bit_nonneg _ _, bit_le_one _ _⟩
  have hpoint (n : ℕ) : |u n * u (n + 1) - v n * v (n + 1)| ≤ f n + f (n + 1) := calc
    _ = |(u n - v n) * u (n + 1) + v n * (u (n + 1) - v (n + 1))| := by congr 1; ring
    _ ≤ _ := by
      apply (abs_add_le _ _).trans
      rw [abs_mul, abs_mul, abs_of_nonneg (hu (n + 1)).1, abs_of_nonneg (hv n).1]
      exact add_le_add (mul_le_of_le_one_right (hf n) (hu (n + 1)).2)
        (mul_le_of_le_one_left (hf (n + 1)) (hv n).2)
  have hsum : ∑ n ∈ range N, (f n + f (n + 1)) ≤ 2 * ∑ n ∈ range (N + 1), f n := by
    rw [sum_add_distrib, two_mul]
    refine add_le_add ?_ ?_
    · rw [sum_range_succ]
      linarith [hf N]
    · rw [sum_range_succ']
      linarith [hf 0]
  rw [wordFreq_eleven_eq, modelPairFreq, ← sub_div, abs_div, ← sum_sub_distrib,
    show |(N : ℝ)| = (N : ℝ) from abs_of_nonneg (Nat.cast_nonneg N)]
  change |∑ n ∈ range N, (u n * u (n + 1) - v n * v (n + 1))| / N ≤ 4 * majorantTail k
  have hcost : (∑ n ∈ range (N + 1), f n) / ((N + 1 : ℕ) : ℝ) ≤ majorantTail k :=
    actualBit_model_edits_le hm hk (N + 1)
  have h₁ := (abs_sum_le_sum_abs (fun n => u n * u (n + 1) - v n * v (n + 1)) (range N)).trans
    ((sum_le_sum fun n _ => hpoint n).trans hsum)
  apply (div_le_div_of_nonneg_right h₁ (by positivity)).trans
  rcases Nat.eq_zero_or_pos N with rfl | hN
  · simp only [Nat.cast_zero, div_zero]
    exact mul_nonneg (by norm_num) (tsum_nonneg fun j => stepMajorant_nonneg (k + j))
  · have hNr : (0 : ℝ) < N := by exact_mod_cast hN
    have hS := sum_nonneg (s := range (N + 1)) (fun n _ => hf n)
    have hdouble : ((N + 1 : ℕ) : ℝ) ≤ 2 * N := by exact_mod_cast (show N + 1 ≤ 2 * N by omega)
    calc
      _ ≤ 4 * ((∑ n ∈ range (N + 1), f n) / ((N + 1 : ℕ) : ℝ)) := by
        rw [← mul_div_assoc, div_le_div_iff₀ hNr (by positivity)]
        have hprod := mul_le_mul_of_nonneg_left hdouble
          (show 0 ≤ 2 * ∑ n ∈ range (N + 1), f n by positivity)
        linarith only [hprod]
      _ ≤ _ := mul_le_mul_of_nonneg_left hcost (by norm_num)

/-- The canonical binary one-frequency converges through all natural prefix lengths. -/
theorem tendsto_lambertReal_digitFreq {m : ℕ → ℕ} (hm : ValidMultipliers m) :
    Tendsto (digitFreq 2 (lambertReal m) 1) atTop (𝓝 (lambertFreq m)) := by
  rw [Metric.tendsto_atTop]
  intro ε hε
  have hε' : 0 < ε / 3 := by positivity
  obtain ⟨J, hJ⟩ := Metric.tendsto_atTop.mp (modelMean_tendsto hm) (ε / 3) hε'
  obtain ⟨K, hK⟩ := Metric.tendsto_atTop.mp majorantTail_tendsto (ε / 3) hε'
  let k := max J K + 1
  have hk : 0 < k := by dsimp [k]; omega
  have hclose : |modelMean m k - lambertFreq m| < ε / 3 := by
    simpa only [k, Real.dist_eq] using hJ (max J K) (le_max_left J K)
  have htail : majorantTail k < ε / 3 := by
    have h := hK k ((le_max_right J K).trans (Nat.le_succ _))
    have hn : 0 ≤ majorantTail k := tsum_nonneg (fun j => stepMajorant_nonneg (k + j))
    simpa only [Real.dist_eq, sub_zero, abs_of_nonneg hn] using h
  obtain ⟨M, hM⟩ := Metric.tendsto_atTop.mp (modelFreq_tendsto m k (denom_pos hm k)) (ε / 3) hε'
  refine ⟨M, fun N hN => ?_⟩
  have hmN : |modelFreq m k N - modelMean m k| < ε / 3 := by
    simpa only [Real.dist_eq] using hM N hN
  have hactual : |digitFreq 2 (lambertReal m) 1 N - modelFreq m k N| ≤ majorantTail k :=
    actualFreq_model_error hm hk N
  rw [Real.dist_eq]
  calc
    _ ≤ |digitFreq 2 (lambertReal m) 1 N - modelFreq m k N| +
        |modelFreq m k N - lambertFreq m| := abs_sub_le _ _ _
    _ ≤ _ + (|modelFreq m k N - modelMean m k| + |modelMean m k - lambertFreq m|) := by
      gcongr
      exact abs_sub_le _ _ _
    _ < ε := by linarith

/-- The limiting canonical binary one-frequencies attained by strict Lambert chains. -/
def actualLambertSpectrum : Set ℝ :=
  {f | ∃ m, ValidMultipliers m ∧ Tendsto (digitFreq 2 (lambertReal m) 1) atTop (𝓝 f)}

/-- The actual spectrum agrees with the series spectrum in both directions. -/
theorem actualLambertSpectrum_eq_lambertSpectrum : actualLambertSpectrum = LambertSpectrum := by
  ext f
  constructor
  · rintro ⟨m, hm, hf⟩
    exact ⟨m, hm, tendsto_nhds_unique (tendsto_lambertReal_digitFreq hm) hf⟩
  · rintro ⟨m, hm, rfl⟩
    exact ⟨m, hm, tendsto_lambertReal_digitFreq hm⟩

/-- Every irrational value in the open spectrum interval is an actual frequency. -/
theorem irrational_mem_actualLambertSpectrum (f : ℝ) (hlo : 1 / 2 < f) (hhi : f < 5 / 8)
    (hf : Irrational f) : f ∈ actualLambertSpectrum := by
  rw [actualLambertSpectrum_eq_lambertSpectrum]
  exact irrational_mem_lambertSpectrum f hlo hhi hf

/-- The value ten seventeenths is an actual frequency. -/
theorem ten_seventeenths_mem_actualLambertSpectrum : (10 / 17 : ℝ) ∈ actualLambertSpectrum := by
  rw [actualLambertSpectrum_eq_lambertSpectrum]
  exact ten_seventeenths_mem

/-- The value three fifths is an actual frequency. -/
theorem three_fifths_mem_actualLambertSpectrum : (3 / 5 : ℝ) ∈ actualLambertSpectrum := by
  rw [actualLambertSpectrum_eq_lambertSpectrum]
  exact three_fifths_mem

/-- Thirteen twenty-fourths is excluded from the actual spectrum. -/
theorem thirteen_twenty_fourths_not_mem_actualLambertSpectrum :
    (13 / 24 : ℝ) ∉ actualLambertSpectrum := by
  rw [actualLambertSpectrum_eq_lambertSpectrum]
  exact thirteen_twenty_fourths_not_mem

/-- Nine sixteenths is excluded from the actual spectrum. -/
theorem nine_sixteenths_not_mem_actualLambertSpectrum : (9 / 16 : ℝ) ∉ actualLambertSpectrum := by
  rw [actualLambertSpectrum_eq_lambertSpectrum]
  exact nine_sixteenths_not_mem

/-- Seven twelfths is excluded from the actual spectrum. -/
theorem seven_twelfths_not_mem_actualLambertSpectrum : (7 / 12 : ℝ) ∉ actualLambertSpectrum := by
  rw [actualLambertSpectrum_eq_lambertSpectrum]
  exact seven_twelfths_not_mem

/-- Nineteen thirty-seconds is excluded from the actual spectrum. -/
theorem nineteen_thirty_seconds_not_mem_actualLambertSpectrum :
    (19 / 32 : ℝ) ∉ actualLambertSpectrum := by
  rw [actualLambertSpectrum_eq_lambertSpectrum]
  exact nineteen_thirty_seconds_not_mem

/-- Twenty-nine forty-eighths is excluded from the actual spectrum. -/
theorem twenty_nine_forty_eighths_not_mem_actualLambertSpectrum :
    (29 / 48 : ℝ) ∉ actualLambertSpectrum := by
  rw [actualLambertSpectrum_eq_lambertSpectrum]
  exact twenty_nine_forty_eighths_not_mem

end NormalityChecker.LambertActualDigits
