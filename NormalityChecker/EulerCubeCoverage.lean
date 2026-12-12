module

public import NormalityChecker.EulerPentagonal
public import NormalityChecker.SimpleNormalityKernel
public import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Analysis.Complex.ExponentialBounds

/-! Binary word coverage of Jacobi's triangular series `eulerCubeSum 2`.

All theorems in this file are kernel-verified for the series `eulerCubeSum 2`.
The equality with `E_2³ = (∏_{m ≥ 1} (1 - 2⁻ᵐ))³` and the transferred exact coverage
theorem `eulerCube2_product_coverage_exact` are kernel-verified in
`NormalityChecker.JacobiTripleProduct`. -/

@[expose] public section

open Finset Filter
open scoped Topology

namespace NormalityChecker.EulerCubeCoverage

open EulerPentagonal CoefficientTransfer

/-- The binary word of length `L` ending at digit position `J`, with positions starting at one. -/
noncomputable def wordCode (x : ℝ) (J L : ℕ) : ℕ :=
  (⌊(2 : ℝ) ^ J * x⌋ % (2 ^ L : ℤ)).toNat

/-- The integer whose low `n` bits form the `n`th triangular block for `n ≥ 2`. -/
def blockCoeff (n : ℕ) : ℤ :=
  if n % 2 = 0 then 2 * (n : ℤ) else -(2 * (n : ℤ) + 1)

/-- The tail after block `n`, scaled by `2 ^ triNum n`. -/
noncomputable def cubeTail (n : ℕ) : ℝ :=
  (2 : ℝ) ^ triNum n *
    ∑' k : ℕ, (-1 : ℝ) ^ (n + 1 + k) * (2 * (↑(n + 1 + k) : ℝ) + 1) /
      (2 : ℝ) ^ triNum (n + 1 + k)

private theorem tri_step (n : ℕ) : triNum (n + 1) = triNum n + (n + 1) := by
  have h := two_mul_triNum (n + 1)
  rw [show (n + 1) * (n + 1 + 1) = n * (n + 1) + 2 * (n + 1) by ring,
    ← two_mul_triNum n] at h
  omega

private theorem tri_ge (n : ℕ) : n ≤ triNum n := by
  induction n with
  | zero => simp [triNum]
  | succ n ih => rw [tri_step]; omega

private noncomputable def cubeTerm (n : ℕ) : ℝ :=
  (2 * (n : ℝ) + 1) / (2 : ℝ) ^ triNum n

private theorem cubeTerm_summable : Summable cubeTerm := by
  have h := summable_abs_of_linear_mass (b := 2) (by decide) jacobiCube_absMass_le
  unfold cubeTerm
  simpa only [Function.comp_def, abs_jacobiCubeCoeff_triNum, Nat.cast_ofNat] using
    h.comp_injective triNum_strictMono.injective

private theorem cubeTerm_step {m : ℕ} (hm : 1 ≤ m) : cubeTerm (m + 1) < cubeTerm m := by
  unfold cubeTerm
  rw [tri_step, pow_add]
  have hp : (0 : ℝ) < 2 ^ triNum m := by positivity
  rw [div_mul_eq_div_div_swap, div_lt_div_iff_of_pos_right hp, div_lt_iff₀ (by positivity)]
  have hpow : (2 : ℝ) ≤ 2 ^ (m + 1) := by
    simpa only [pow_one] using pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 2)
      (show 1 ≤ m + 1 by omega)
  have hm' : (1 : ℝ) ≤ m := by exact_mod_cast hm
  push_cast
  nlinarith

private theorem cubeTerm_first_bound {n : ℕ} (hn : 2 ≤ n) :
    (2 * (n : ℝ) + 3) / 2 ^ (n + 1) < 1 := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hn
  clear hn
  induction k with
  | zero => norm_num
  | succ k ih =>
    rw [div_lt_one (by positivity)] at ih ⊢
    rw [show 2 + (k + 1) + 1 = 2 + k + 1 + 1 by omega, pow_succ]
    push_cast at ih ⊢
    linarith [show 0 ≤ (k : ℝ) by positivity]

/-- The scaled alternating tail has the sign of its first term and smaller magnitude. -/
theorem eulerCube2_tail_bound (n : ℕ) (hn : 2 ≤ n) :
    0 < (-1 : ℝ) ^ (n + 1) * cubeTail n ∧
      (-1 : ℝ) ^ (n + 1) * cubeTail n < (2 * (n : ℝ) + 3) / 2 ^ (n + 1) ∧
      (2 * (n : ℝ) + 3) / 2 ^ (n + 1) < 1 := by
  let f : ℕ → ℝ := fun k => cubeTerm (n + 1 + k)
  have hs : Summable f := by
    exact cubeTerm_summable.comp_injective (i := fun k => n + 1 + k) (by
      intro a b hab
      dsimp only at hab
      omega)
  have hf : ∀ k, f (k + 1) < f k := by
    intro k
    exact cubeTerm_step (m := n + 1 + k) (by omega)
  have ha : Antitone f := antitone_nat_of_succ_le fun k => (hf k).le
  have hpos : 0 < ∑' k : ℕ, (-1 : ℝ) ^ k * f k := by
    have hlo := ha.alternating_series_le_tendsto hs.tendsto_alternating_series_tsum 1
    norm_num [Finset.sum_range_succ] at hlo
    linarith [hf 0]
  have hlt : (∑' k : ℕ, (-1 : ℝ) ^ k * f k) < f 0 := by
    have hhi := ha.tendsto_le_alternating_series hs.tendsto_alternating_series_tsum 1
    norm_num [Finset.sum_range_succ] at hhi
    linarith [hf 1]
  have hsign : (-1 : ℝ) ^ (n + 1) * (-1 : ℝ) ^ (n + 1) = 1 := by
    rw [← pow_add, ← two_mul, pow_mul]
    norm_num
  have heq : (-1 : ℝ) ^ (n + 1) * cubeTail n =
      (2 : ℝ) ^ triNum n * ∑' k : ℕ, (-1 : ℝ) ^ k * f k := by
    unfold cubeTail
    rw [← mul_assoc, mul_comm ((-1 : ℝ) ^ (n + 1)), mul_assoc, ← tsum_mul_left]
    congr 1
    apply tsum_congr
    intro k
    dsimp [f, cubeTerm]
    rw [pow_add (-1 : ℝ) (n + 1) k]
    rw [show (-1 : ℝ) ^ (n + 1) *
        ((-1 : ℝ) ^ (n + 1) * (-1 : ℝ) ^ k * (2 * (↑(n + 1 + k) : ℝ) + 1) /
          2 ^ triNum (n + 1 + k)) =
        ((-1 : ℝ) ^ (n + 1) * (-1 : ℝ) ^ (n + 1)) *
          ((-1 : ℝ) ^ k * ((2 * (↑(n + 1 + k) : ℝ) + 1) /
            2 ^ triNum (n + 1 + k))) by ring, hsign, one_mul]
  rw [heq]
  refine ⟨mul_pos (by positivity) hpos, ?_, cubeTerm_first_bound hn⟩
  calc
    _ < (2 : ℝ) ^ triNum n * f 0 := mul_lt_mul_of_pos_left hlt (by positivity)
    _ = _ := by
      simp only [f, Nat.add_zero, cubeTerm, tri_step, pow_add (2 : ℝ) (triNum n),
        Nat.cast_add, Nat.cast_one]
      field_simp; ring

private def signedCoeff (n : ℕ) : ℤ := (-1 : ℤ) ^ n * (2 * (n : ℤ) + 1)

private theorem coeff_tri (n : ℕ) : jacobiCubeCoeff (triNum n) = signedCoeff n := by
  classical
  have h : ∃ k : ℕ, triNum k = triNum n := ⟨n, rfl⟩
  unfold jacobiCubeCoeff
  rw [dite_eq_left h, triNum_strictMono.injective h.choose_spec]
  rfl

private theorem cube_series :
    eulerCubeSum 2 = ∑' k : ℕ, (-1 : ℝ) ^ k * (2 * (k : ℝ) + 1) / 2 ^ triNum k := by
  classical
  unfold eulerCubeSum coeffSeries
  rw [← triNum_strictMono.injective.tsum_eq
    (f := fun m => (jacobiCubeCoeff m : ℝ) / (↑(2 : ℕ) : ℝ) ^ m) (by
      intro m hm
      by_contra h
      have hz : jacobiCubeCoeff m = 0 := dite_eq_right h
      exact hm (by simp [hz]))]
  exact tsum_congr fun k => by simp [coeff_tri, signedCoeff]

private def prefixInt (n : ℕ) : ℤ :=
  ∑ k ∈ range n, signedCoeff k * 2 ^ (triNum n - triNum k)

private theorem cube_split (n : ℕ) :
    (2 : ℝ) ^ triNum n * eulerCubeSum 2 =
      (prefixInt n : ℝ) + (signedCoeff n : ℝ) + cubeTail n := by
  let f : ℕ → ℝ := fun k => (-1 : ℝ) ^ k * (2 * (k : ℝ) + 1) / 2 ^ triNum k
  have hs : Summable f := by
    simpa only [f, cubeTerm, mul_div_assoc] using cubeTerm_summable.alternating
  rw [cube_series, ← hs.sum_add_tsum_nat_add (n + 1), mul_add, sum_range_succ, mul_add,
    Finset.mul_sum, show (2 : ℝ) ^ triNum n * f n = (signedCoeff n : ℝ) by
      dsimp [f, signedCoeff]
      push_cast
      field_simp]
  congr 2
  · simp only [prefixInt, Int.cast_sum, Int.cast_mul, Int.cast_pow, Int.cast_ofNat]
    apply sum_congr rfl
    intro k hk
    have he := Nat.sub_add_cancel (triNum_strictMono.monotone (mem_range.mp hk).le)
    dsimp [f, signedCoeff]
    push_cast
    conv_lhs => rw [← he, pow_add]
    field_simp
  · simp [f, Nat.add_comm]

private theorem floor_block_end (n : ℕ) (hn : 2 ≤ n) :
    ⌊(2 : ℝ) ^ triNum n * eulerCubeSum 2⌋ = prefixInt n + blockCoeff n := by
  obtain ⟨ht0, ht1, ht2⟩ := eulerCube2_tail_bound n hn
  rw [cube_split, add_assoc, Int.floor_intCast_add]
  congr 1
  rcases Nat.even_or_odd n with he | ho
  · have hsign : (-1 : ℝ) ^ (n + 1) = -1 := by rw [pow_succ, he.neg_pow]; norm_num
    have hc : (-1 : ℤ) ^ n = 1 := by simpa using he.neg_pow (1 : ℤ)
    have hmod : n % 2 = 0 := Nat.even_iff.mp he
    rw [blockCoeff, ite_eq_left hmod, signedCoeff, hc]
    rw [hsign] at ht0 ht1
    apply Int.floor_eq_iff.mpr
    push_cast
    constructor <;> linarith
  · have hsign : (-1 : ℝ) ^ (n + 1) = 1 := by rw [pow_succ, ho.neg_pow]; norm_num
    have hc : (-1 : ℤ) ^ n = -1 := by simpa using ho.neg_pow (1 : ℤ)
    have hmod : n % 2 ≠ 0 := by obtain ⟨k, hk⟩ := ho; omega
    rw [blockCoeff, ite_eq_right hmod, signedCoeff, hc]
    rw [hsign] at ht0 ht1
    apply Int.floor_eq_iff.mpr
    push_cast
    constructor <;> linarith

private theorem floor_shift (x : ℝ) (j h : ℕ) :
    ⌊(2 : ℝ) ^ (j + h) * x⌋ / (2 ^ h : ℤ) = ⌊(2 : ℝ) ^ j * x⌋ := by
  rw [← Int.floor_div_cast_of_nonneg (by positivity : (0 : ℤ) ≤ 2 ^ h)]
  push_cast
  rw [pow_add]
  congr 1
  field_simp

private theorem wordCode_from_end {n J L : ℕ} (hn : 2 ≤ n) (hJ : J ≤ triNum n) :
    wordCode (eulerCubeSum 2) J L =
      (((prefixInt n + blockCoeff n) / (2 : ℤ) ^ (triNum n - J)) % (2 : ℤ) ^ L).toNat := by
  have h := floor_shift (eulerCubeSum 2) J (triNum n - J)
  rw [Nat.add_sub_cancel' hJ, floor_block_end n hn] at h
  rw [wordCode, ← h]

/-- Exact code of every window lying within a single block. -/
theorem eulerCube2_window_code (n L h : ℕ) (hn : 2 ≤ n) (hfit : h + L ≤ n) :
    ⌊(2 : ℝ) ^ (triNum n - h) * eulerCubeSum 2⌋ % (2 ^ L : ℤ) =
      (blockCoeff n / (2 ^ h : ℤ)) % (2 ^ L : ℤ) := by
  have hdvd : (2 : ℤ) ^ (L + h) ∣ prefixInt n := by
    unfold prefixInt
    apply Finset.dvd_sum
    intro k hk
    apply dvd_mul_of_dvd_right
    apply pow_dvd_pow
    have hk' : k ≤ n - 1 := by have := mem_range.mp hk; omega
    have hstep := tri_step (n - 1)
    rw [show n - 1 + 1 = n by omega] at hstep
    have := triNum_strictMono.monotone hk'
    omega
  obtain ⟨a, ha⟩ := hdvd
  rw [← floor_shift (eulerCubeSum 2) (triNum n - h) h,
    Nat.sub_add_cancel (le_trans (by omega : h ≤ n) (tri_ge n)), floor_block_end n hn, ha]
  rw [pow_add, show (2 ^ L * 2 ^ h * a : ℤ) = 2 ^ h * (2 ^ L * a) by ring,
    Int.mul_add_ediv_left _ _ (by positivity), add_comm, Int.add_mul_emod_self_left]

private theorem position_block {J : ℕ} (hJ : 0 < J) :
    ∃ n, 1 ≤ n ∧ triNum (n - 1) < J ∧ J ≤ triNum n := by
  let hex : ∃ n, J ≤ triNum n := ⟨J, tri_ge J⟩
  have hn : 1 ≤ Nat.find hex := by
    by_contra h
    have hz : Nat.find hex = 0 := by omega
    have := Nat.find_spec hex
    rw [hz] at this
    norm_num [triNum] at this
    omega
  refine ⟨Nat.find hex, hn, ?_, Nat.find_spec hex⟩
  exact Nat.lt_of_not_ge (Nat.find_min hex (by omega : Nat.find hex - 1 < Nat.find hex))

private theorem block_geometry {n J : ℕ} (hn : 1 ≤ n)
    (h₁ : triNum (n - 1) < J) (h₂ : J ≤ triNum n) :
    J = triNum (n - 1) + (J - triNum (n - 1)) ∧
      triNum n - J + (J - triNum (n - 1)) = n := by
  have ht := tri_step (n - 1)
  rw [show n - 1 + 1 = n by omega] at ht
  omega

/-- `wordCode x (n + L) L` coincides with `SimpleNormalityKernel.wordAt 2 L x n`. -/
theorem wordCode_eq_wordAt (x : ℝ) (n L : ℕ) :
    wordCode x (n + L) L = SimpleNormalityKernel.wordAt 2 L x n := by
  unfold wordCode SimpleNormalityKernel.wordAt NormalityChecker.shift
  have hnonneg : 0 ≤ (2 : ℝ) ^ L * Int.fract ((2 : ℝ) ^ n * x) :=
    mul_nonneg (by positivity) (Int.fract_nonneg _)
  have hrew : (2 : ℝ) ^ L * Int.fract ((2 : ℝ) ^ n * x) =
      (2 : ℝ) ^ (n + L) * x - (((2 : ℤ) ^ L * ⌊(2 : ℝ) ^ n * x⌋ : ℤ) : ℝ) := by
    rw [Int.fract, mul_sub, ← mul_assoc, ← pow_add, add_comm L n]
    push_cast
    ring
  have hfl : ⌊(2 : ℝ) ^ L * Int.fract ((2 : ℝ) ^ n * x)⌋ =
      ⌊(2 : ℝ) ^ (n + L) * x⌋ % (2 ^ L : ℤ) := by
    rw [hrew, Int.floor_sub_intCast, ← floor_shift x n L, Int.emod_def]
  rw [← hfl, Int.floor_toNat]
  norm_num

/-- Jacobi's binary triangular series `eulerCubeSum 2` lies strictly in `(0, 1 / 8)`. -/
theorem eulerCube2_mem_Ico : 0 < eulerCubeSum 2 ∧ eulerCubeSum 2 < 1 / 8 := by
  have h2 := floor_block_end 2 (by decide)
  have h3 := floor_block_end 3 (by decide)
  norm_num [triNum, prefixInt, signedCoeff, blockCoeff, sum_range_succ] at h2 h3
  have hlo : (1 : ℝ) ≤ 64 * eulerCubeSum 2 := by
    have := Int.floor_le (64 * eulerCubeSum 2)
    rw [h3] at this
    simpa using this
  exact ⟨by linarith, by linarith [h2.2]⟩

/-- The first binary digit of the triangular series is zero. -/
theorem eulerCube2_digit_one : wordCode (eulerCubeSum 2) 1 1 = 0 := by
  have h := floor_block_end 2 (by decide)
  norm_num [triNum, prefixInt, signedCoeff, blockCoeff, sum_range_succ] at h
  have hf : ⌊8 * eulerCubeSum 2⌋ = 0 :=
    Int.floor_eq_zero_iff.mpr ⟨mul_nonneg (by norm_num) h.1, h.2⟩
  have hs := floor_shift (eulerCubeSum 2) 1 2
  norm_num at hs
  rw [hf] at hs
  norm_num at hs
  simp [wordCode, ← hs]

/-- Digit `J ≥ 2` is the bit at offset `triNum n - J` of the signed block coefficient
in a triangular block `n` containing `J` (uniquely determined by `triNum_strictMono`). -/
theorem eulerCube2_digit (J : ℕ) (hJ : 2 ≤ J) :
    ∃ n, 2 ≤ n ∧ triNum (n - 1) < J ∧ J ≤ triNum n ∧
      wordCode (eulerCubeSum 2) J 1 =
        ((blockCoeff n / (2 : ℤ) ^ (triNum n - J)) % 2).toNat := by
  obtain ⟨n, hn, hl, hr⟩ := position_block (show 0 < J by omega)
  have hn' : 2 ≤ n := by
    by_contra h
    have : n = 1 := by omega
    subst n
    norm_num [triNum] at hr
    omega
  refine ⟨n, hn', hl, hr, ?_⟩
  have hg := (block_geometry hn hl hr).2
  have hc := eulerCube2_window_code n 1 (triNum n - J) hn' (by omega)
  rw [Nat.sub_sub_self hr, pow_one] at hc
  exact congrArg Int.toNat hc

/-- Coverage of every binary word of length `L` by digit position `N` in `eulerCubeSum 2`. -/
def CoversAllWords (N L : ℕ) : Prop :=
  ∀ w < 2 ^ L, ∃ J, L ≤ J ∧ J ≤ N ∧ wordCode (eulerCubeSum 2) J L = w

/-- Equivalence between `CoversAllWords` and zero-based start coverage via `SimpleNormalityKernel.wordAt`. -/
theorem coversAllWords_iff_wordAt (N L : ℕ) :
    CoversAllWords N L ↔
      ∀ w < 2 ^ L, ∃ n, n + L ≤ N ∧ SimpleNormalityKernel.wordAt 2 L (eulerCubeSum 2) n = w := by
  constructor
  · intro h w hw
    obtain ⟨J, hLJ, hJN, hcode⟩ := h w hw
    refine ⟨J - L, by omega, ?_⟩
    rw [← wordCode_eq_wordAt, Nat.sub_add_cancel hLJ]
    exact hcode
  · intro h w hw
    obtain ⟨n, hnN, hword⟩ := h w hw
    refine ⟨n + L, Nat.le_add_left L n, hnN, ?_⟩
    rw [wordCode_eq_wordAt]
    exact hword

private theorem int_window_split (a : ℤ) (k s : ℕ) :
    a % (2 ^ (k + s) : ℤ) =
      2 ^ s * ((a / 2 ^ s) % 2 ^ k) + a % 2 ^ s := by
  have hp : (0 : ℤ) < 2 ^ s := by positivity
  have hk : (0 : ℤ) < 2 ^ k := by positivity
  let r := a % (2 ^ s : ℤ)
  let q := a / (2 ^ s : ℤ)
  have hr₀ : 0 ≤ r := Int.emod_nonneg _ hp.ne'
  have hr₁ : r < 2 ^ s := Int.emod_lt_of_pos _ hp
  have hq₀ := Int.emod_nonneg q hk.ne'
  have hq₁ := Int.emod_lt_of_pos q hk
  have h : r + 2 ^ s * (q % 2 ^ k) < (2 : ℤ) ^ s * 2 ^ k := by
    have hh : q % (2 ^ k : ℤ) + 1 ≤ 2 ^ k := by omega
    linarith [mul_le_mul_of_nonneg_left hh hp.le]
  change a % (2 ^ (k + s) : ℤ) = 2 ^ s * (q % 2 ^ k) + r
  nth_rw 1 [← Int.emod_add_mul_ediv a (2 ^ s)]
  change (r + 2 ^ s * q) % (2 ^ (k + s) : ℤ) = _
  rw [pow_add, mul_comm ((2 : ℤ) ^ k), Int.add_emod, Int.mul_emod_mul_of_pos _ _ hp,
    Int.emod_eq_of_lt hr₀ (hr₁.trans_le (le_mul_of_one_le_right hp.le (by omega : 1 ≤ (2 : ℤ) ^ k))),
    Int.emod_eq_of_lt (by positivity) h, add_comm]

private theorem floor_window_split (x : ℝ) (J k s : ℕ) :
    ⌊(2 : ℝ) ^ (J + s) * x⌋ % (2 ^ (k + s) : ℤ) =
      2 ^ s * (⌊(2 : ℝ) ^ J * x⌋ % 2 ^ k) + ⌊(2 : ℝ) ^ (J + s) * x⌋ % 2 ^ s := by
  rw [int_window_split, floor_shift]

private theorem block_end_window (n L : ℕ) (hn : 2 ≤ n) (hL : L ≤ n) :
    ⌊(2 : ℝ) ^ triNum n * eulerCubeSum 2⌋ % (2 ^ L : ℤ) = blockCoeff n % 2 ^ L := by
  simpa using eulerCube2_window_code n L 0 hn (by omega)

private theorem block_start_window (n s : ℕ) (hn : 2 ≤ n) (hs : s ≤ n) :
    ⌊(2 : ℝ) ^ (triNum (n - 1) + s) * eulerCubeSum 2⌋ % (2 ^ s : ℤ) =
      (blockCoeff n / (2 : ℤ) ^ (n - s)) % 2 ^ s := by
  have h := eulerCube2_window_code n s (n - s) hn (by omega)
  have ht := tri_step (n - 1)
  rw [show n - 1 + 1 = n by omega] at ht
  rwa [show triNum n - (n - s) = triNum (n - 1) + s by omega] at h

private theorem block_even {n : ℕ} (h : n % 2 = 0) : blockCoeff n = 2 * (n : ℤ) := by
  simp [blockCoeff, h]

private theorem block_odd {n : ℕ} (h : n % 2 = 1) : blockCoeff n = -(2 * (n : ℤ) + 1) := by
  simp [blockCoeff, h]

private theorem complement_div (a d : ℤ) (hd : 0 < d) :
    (-a - 1) / d = -(a / d) - 1 := by
  have h := Int.emod_add_mul_ediv a d
  have h₀ := Int.emod_nonneg a hd.ne'
  have h₁ := Int.emod_lt_of_pos a hd
  rw [Int.ediv_eq_iff_of_pos hd]
  constructor <;> linarith

private theorem block_even_div (i g : ℕ) :
    blockCoeff (2 * i) / (2 : ℤ) ^ (g + 2) = (i : ℤ) / 2 ^ g := by
  rw [block_even (by omega), pow_add, mul_comm ((2 : ℤ) ^ g),
    ← Int.ediv_ediv_of_nonneg (by positivity)]
  push_cast
  congr 1
  omega

private theorem block_odd_div (i g : ℕ) :
    blockCoeff (2 * i + 1) / (2 : ℤ) ^ (g + 2) = -((i : ℤ) / 2 ^ g) - 1 := by
  rw [block_odd (by omega), pow_add, mul_comm ((2 : ℤ) ^ g),
    ← Int.ediv_ediv_of_nonneg (by positivity)]
  push_cast
  rw [show (-(2 * (2 * (i : ℤ) + 1) + 1)) / 4 = -(i : ℤ) - 1 by omega]
  exact complement_div _ _ (by positivity)

private theorem odd_start_ones {n s : ℕ} (hn : 2 ≤ n) (hs : s ≤ n)
    (ho : n % 2 = 1) (hpow : 2 * n + 1 ≤ 2 ^ (n - s)) :
    ⌊(2 : ℝ) ^ (triNum (n - 1) + s) * eulerCubeSum 2⌋ % (2 ^ s : ℤ) = 2 ^ s - 1 := by
  rw [block_start_window n s hn hs, block_odd ho]
  have hp : (2 * (n : ℤ) + 1) ≤ 2 ^ (n - s) := by exact_mod_cast hpow
  rw [show -(2 * (n : ℤ) + 1) / 2 ^ (n - s) = -1 by
    rw [Int.ediv_eq_iff_of_pos (by positivity)]
    constructor <;> linarith]
  have hb : (1 : ℤ) ≤ 2 ^ s := by
    have : (0 : ℤ) < 2 ^ s := by positivity
    omega
  calc
    (-1 : ℤ) % 2 ^ s = (2 ^ s - 1) % 2 ^ s := by
      rw [show 2 ^ s - 1 = (-1 : ℤ) + 2 ^ s by ring, Int.add_emod_right]
    _ = _ := Int.emod_eq_of_lt (by omega) (by omega)

private theorem four_mul_le_pow {a : ℕ} (ha : 4 ≤ a) : 4 * a ≤ 2 ^ a := by
  induction a, ha using Nat.le_induction with
  | base => decide
  | succ a ha ih =>
    rw [pow_succ]
    omega

private theorem pad_power {a : ℕ} (ha : 4 ≤ a) : 2 * a + 7 ≤ 2 ^ a := by
  have := four_mul_le_pow ha
  omega

private theorem padded_block {L t : ℕ} (hL : 8 ≤ L) (ht : 2 * t ≤ L + 1) :
    let g := L / 2 - 1
    let i := (t + 1) * 2 ^ g - 1
    L + (g + 2) ≤ 2 * i ∧ 2 * i + 1 + 19 ≤ 2 ^ L ∧ (i : ℤ) / 2 ^ g = t := by
  dsimp only
  let a := L / 2
  let g := a - 1
  let P := (2 : ℕ) ^ g
  have ha : 4 ≤ a := by dsimp [a]; omega
  have haL : 2 * a ≤ L ∧ L ≤ 2 * a + 1 := by dsimp [a]; omega
  have hPa : 2 ^ a = 2 * P := by
    dsimp [P, g]
    conv_lhs => rw [show a = a - 1 + 1 by omega, pow_succ]
    ring
  have hP := pad_power ha
  rw [hPa] at hP
  have hfit := four_mul_le_pow ha
  rw [hPa] at hfit
  have hP2 : (2 * P) * (2 * P) ≤ 2 ^ L := by
    rw [← hPa, ← pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have hprod : P ≤ (t + 1) * P := by
    simpa only [one_mul] using Nat.mul_le_mul_right P (show 1 ≤ t + 1 by omega)
  have hprodPos : 1 ≤ (t + 1) * P := by exact (by positivity : 0 < P).trans_le hprod
  have hcap : 2 * ((t + 1) * P) + 18 ≤ 2 ^ L := by
    by_cases h8 : L = 8
    · calc
        _ ≤ 2 * (L + 3) * (L + 1) + 19 := by
          subst L
          norm_num [P, g, a] at ht ⊢
          omega
        _ ≤ 2 ^ L := by subst L; decide
    · have hmul : (t + 1) * P ≤ P * P := Nat.mul_le_mul_right _ (by omega)
      have hsq : 3 * P ≤ P * P := by
        simpa only [Nat.mul_comm 3 P] using Nat.mul_le_mul_left P (show 3 ≤ P by omega)
      calc
        _ ≤ (2 * P) * (2 * P) := by nlinarith
        _ ≤ 2 ^ L := hP2
  change L + (g + 2) ≤ 2 * ((t + 1) * P - 1) ∧
    2 * ((t + 1) * P - 1) + 1 + 19 ≤ 2 ^ L ∧
    (↑((t + 1) * P - 1) : ℤ) / (2 : ℤ) ^ g = t
  refine ⟨by dsimp [g]; omega, by omega, ?_⟩
  have hZ : (2 : ℤ) ^ g = (P : ℤ) := by simp [P]
  rw [hZ, Nat.cast_sub hprodPos]
  push_cast
  rw [Int.ediv_eq_iff_of_pos (by positivity)]
  constructor <;> nlinarith

private theorem modulus_value {v L : ℕ} (hv : v < 2 ^ L) :
    (v : ℤ) % 2 ^ L = v :=
  Int.emod_eq_of_lt (by positivity) (by exact_mod_cast hv)

private theorem modulus_value_sub {v L : ℕ} (hv : v < 2 ^ L) :
    ((v : ℤ) - 2 ^ L) % 2 ^ L = v := by
  rw [Int.sub_emod_right, modulus_value hv]

-- A block one index before the deadline leaves at least two digits to spare.
private theorem coverage_block_margin {M cut n : ℕ} (hcut : 2 * cut + 2 ≤ M)
    (hn : n + 2 * cut + 1 ≤ M) : triNum n ≤ triNum (M - 2 * cut) - 2 := by
  have ht := tri_step (M - (2 * cut + 1))
  rw [show M - (2 * cut + 1) + 1 = M - 2 * cut by omega] at ht
  have hm := triNum_strictMono.monotone (show n ≤ M - (2 * cut + 1) by omega)
  omega

-- The seams at offsets 3 and 7 consist of a power-of-two suffix and initial ones.
private theorem seam_suffix_ones (L s : ℕ) (hL : 8 ≤ L) (hs : s = 2 ∨ s = 3) :
    let Q := 2 ^ (L - s - 2)
    L ≤ triNum Q + s ∧ triNum Q + s ≤ triNum (Q + 1) ∧
      wordCode (eulerCubeSum 2) (triNum Q + s) L = 2 ^ (L - 1) + (2 ^ s - 1) := by
  let k := L - s - 2
  let Q := (2 : ℕ) ^ k
  change L ≤ triNum Q + s ∧ triNum Q + s ≤ triNum (Q + 1) ∧ _
  have hk : L = k + s + 2 := by dsimp [k]; omega
  have hk3 : 3 ≤ k := by omega
  have hQ8 : 8 ≤ Q := Nat.pow_le_pow_right (by decide : 0 < 2) hk3
  have hQfit : L - s ≤ Q := by
    by_cases hk4 : 4 ≤ k
    · have hQ := four_mul_le_pow hk4
      change 4 * k ≤ Q at hQ
      omega
    · have hk' : k = 3 := by omega
      omega
  have hQeven : Q % 2 = 0 := by
    dsimp [Q]
    rw [show k = k - 1 + 1 by omega, pow_succ]
    omega
  have hlo := block_end_window Q (L - s) (by omega) hQfit
  have hmod : (2 : ℤ) ^ (L - s) = 4 * (Q : ℤ) := by
    rw [show L - s = k + 2 by omega, pow_add]
    norm_num [Q, mul_comm]
  have hrem : (2 * (Q : ℤ)) % 2 ^ (L - s) = 2 * (Q : ℤ) := by
    rw [hmod]
    exact Int.emod_eq_of_lt (by positivity) (by omega)
  rw [block_even hQeven, hrem] at hlo
  have hpow : 2 * (Q + 1) + 1 ≤ 2 ^ (Q + 1 - s) := by
    have hbound := four_mul_le_pow (a := Q + 1 - s) (by omega)
    omega
  have hhi := odd_start_ones (n := Q + 1) (s := s) (by omega) (by omega) (by omega) hpow
  rw [Nat.add_sub_cancel] at hhi
  have he := floor_window_split (eulerCubeSum 2) (triNum Q) (L - s) s
  rw [hlo, hhi, Nat.sub_add_cancel (by omega : s ≤ L)] at he
  have hhalf : (2 : ℤ) ^ (L - 1) = 2 ^ s * (2 * (Q : ℤ)) := by
    rw [show L - 1 = s + (k + 1) by omega, pow_add, pow_succ]
    simp [Q, mul_comm]
  have hones : 1 ≤ (2 : ℕ) ^ s := Nat.succ_le_of_lt (by positivity)
  have hcode : (2 : ℤ) ^ s * (2 * (Q : ℤ)) + (2 ^ s - 1) =
      ((2 ^ (L - 1) + (2 ^ s - 1) : ℕ) : ℤ) := by
    rw [Nat.cast_add, Nat.cast_sub hones]
    push_cast
    rw [hhalf]
  refine ⟨by have := tri_ge Q; omega, by rw [tri_step]; omega, ?_⟩
  rw [wordCode, he, hcode, Int.toNat_natCast]

-- Both bounds use the same regular blocks. The wider central interval needs one extra seam
-- supplied by the type-A hypothesis and one from the odd block after `2 ^ (L - 5)`.
private theorem coverage_upper_with_cut (L cut : ℕ) (hL : 8 ≤ L) (hcut : cut = 5 ∨ cut = 9)
    (hseam : cut = 9 → ∃ J, L ≤ J ∧ J ≤ triNum (2 ^ L - 18) - 2 ∧
      wordCode (eulerCubeSum 2) J L = 2 ^ (L - 1) - 5) :
    CoversAllWords (triNum (2 ^ L - 2 * cut) - 2) L := by
  intro v hv
  let k := L - 4
  let P := (2 : ℕ) ^ k
  let M := (2 : ℕ) ^ L
  have hk : L = k + 4 := by dsimp [k]; omega
  have hk4 : 4 ≤ k := by omega
  have hP : 4 * k ≤ P := four_mul_le_pow hk4
  have hM : M = 16 * P := by
    change (2 : ℕ) ^ L = 16 * 2 ^ k
    rw [hk, pow_add]
    ring
  have hhalf : (2 : ℕ) ^ (L - 1) = 8 * P := by
    rw [show L - 1 = k + 3 by omega, pow_add]
    change P * 8 = 8 * P
    exact Nat.mul_comm _ _
  have hMargin : ∀ {n}, n + 2 * cut + 1 ≤ M → triNum n ≤ triNum (M - 2 * cut) - 2 :=
    fun hn => coverage_block_margin (by omega) hn
  have interior (n h : ℕ) (hn : L + h ≤ n)
      (hcap : n + 2 * cut + 1 ≤ M ∨ n ≤ M - 2 * cut ∧ h = 2)
      (hw : (blockCoeff n / (2 ^ h : ℤ)) % (2 ^ L : ℤ) = v) :
      ∃ J, L ≤ J ∧ J ≤ triNum (M - 2 * cut) - 2 ∧ wordCode (eulerCubeSum 2) J L = v := by
    refine ⟨triNum n - h, ?_, ?_, ?_⟩
    · have := tri_ge n
      omega
    · rcases hcap with h | ⟨hc, rfl⟩
      · exact (Nat.sub_le _ _).trans (hMargin h)
      · exact Nat.sub_le_sub_right (triNum_strictMono.monotone hc) _
    · rw [wordCode, eulerCube2_window_code n L h (by omega) (by omega), hw, Int.toNat_natCast]
  have hv' : v < M := hv
  by_cases hvsmall : 2 * v < L + 2
  · obtain ⟨hfit, hcap, hq⟩ := padded_block hL (t := v) (by omega)
    have hcap' : 2 * ((v + 1) * 2 ^ (L / 2 - 1) - 1) + 1 + 19 ≤ M := hcap
    apply interior _ _ hfit (Or.inl (by omega))
    rw [block_even_div, hq, modulus_value hv]
  let t := M - 1 - v
  have ht : t + 1 + v = M := by dsimp [t]; omega
  have htZ : (t : ℤ) + 1 + (v : ℤ) = (2 : ℤ) ^ L := by
    exact_mod_cast ht
  by_cases hvlarge : 2 * t + 1 < L + 2
  · obtain ⟨hfit, hcap, hq⟩ := padded_block hL (t := t) (by omega)
    let i := (t + 1) * 2 ^ (L / 2 - 1) - 1
    have hcap' : 2 * i + 1 + 19 ≤ M := hcap
    apply interior (2 * i + 1) (L / 2 - 1 + 2) (Nat.le_succ_of_le hfit) (Or.inl (by omega))
    rw [block_odd_div, hq, show -(t : ℤ) - 1 = v - 2 ^ L by omega, modulus_value_sub hv]
  by_cases hvlow : v + cut ≤ 8 * P
  · refine interior (2 * v) 2 (by omega) (Or.inr ⟨by omega, rfl⟩) ?_
    have hq : blockCoeff (2 * v) / (2 : ℤ) ^ 2 = v := by simpa using block_even_div v 0
    rw [hq, modulus_value hv]
  by_cases hvhigh : 8 * P + cut ≤ v
  · refine interior (2 * t + 1) 2 (by omega) (Or.inl (by omega)) ?_
    have hq : blockCoeff (2 * t + 1) / (2 : ℤ) ^ 2 = -(t : ℤ) - 1 := by
      simpa using block_odd_div t 0
    rw [hq, show -(t : ℤ) - 1 = v - 2 ^ L by omega, modulus_value_sub hv]
  by_cases hveven : v % 2 = 0
  · refine interior v 1 (by omega) (Or.inl (by omega)) ?_
    rw [block_even hveven, show (2 : ℤ) ^ 1 = 2 by decide,
      show (2 * (v : ℤ)) / 2 = v by omega, modulus_value hv]
  by_cases hvone : v % 4 = 1
  · have hn : 2 * (t / 2) = t := by omega
    refine interior (t / 2) 0 (by omega) (Or.inl (by omega)) ?_
    rw [block_odd (by omega), pow_zero, Int.ediv_one]
    have hnZ : 2 * (↑(t / 2) : ℤ) = t := by exact_mod_cast hn
    rw [show -(2 * (↑(t / 2) : ℤ) + 1) = (v : ℤ) - 2 ^ L by omega, modulus_value_sub hv]
  have hcases : v = 8 * P - 5 ∨ v = 8 * P - 1 ∨ v = 8 * P + 3 ∨ v = 8 * P + 7 := by
    clear hseam
    omega
  rcases hcases with h | h | h | h
  · have hcut9 : cut = 9 := by clear hseam; omega
    simpa [hcut9, hhalf, h, M] using hseam hcut9
  · -- The last digit of even block `2L` followed by `L - 1` initial ones.
    have hlo := block_end_window (2 * L) 1 (by omega) (by omega)
    rw [block_even (by omega), show (2 : ℤ) ^ 1 = 2 by decide] at hlo
    have hz : (2 * (↑(2 * L) : ℤ)) % 2 = 0 := by omega
    rw [hz] at hlo
    have hpow : 2 * (2 * L + 1) + 1 ≤ 2 ^ (2 * L + 1 - (L - 1)) := by
      rw [show 2 * L + 1 - (L - 1) = k + 6 by omega, pow_add]
      change 2 * (2 * L + 1) + 1 ≤ P * 64
      omega
    have hhi := odd_start_ones (n := 2 * L + 1) (s := L - 1)
      (by omega) (by omega) (by omega) hpow
    rw [show 2 * L + 1 - 1 = 2 * L by omega] at hhi
    have hj := tri_step (2 * L)
    refine ⟨triNum (2 * L) + (L - 1), ?_, ?_, ?_⟩
    · have := tri_ge (2 * L)
      omega
    · exact (show triNum (2 * L) + (L - 1) ≤ triNum (2 * L + 1) by omega).trans
        (hMargin (by omega))
    · have he := floor_window_split (eulerCubeSum 2) (triNum (2 * L)) 1 (L - 1)
      rw [pow_one, hlo, hhi, mul_zero, zero_add, show 1 + (L - 1) = L by omega] at he
      have hp : (2 : ℤ) ^ (L - 1) = 8 * (P : ℤ) := by exact_mod_cast hhalf
      have hvZ : (v : ℤ) = 8 * (P : ℤ) - 1 := by omega
      rw [wordCode, he, hp, ← hvZ, Int.toNat_natCast]
  · obtain ⟨hj, hjn, hw⟩ := seam_suffix_ones L 2 hL (Or.inl rfl)
    change triNum P + 2 ≤ triNum (P + 1) at hjn
    refine ⟨_, hj, hjn.trans (hMargin (by omega)), ?_⟩
    simpa [hhalf, h] using hw
  · let Q := (2 : ℕ) ^ (L - 5)
    have hQ : P = 2 * Q := by
      change (2 : ℕ) ^ k = 2 * 2 ^ (L - 5)
      rw [show k = L - 5 + 1 by omega, pow_succ']
    obtain ⟨hj, hjn, hw⟩ := seam_suffix_ones L 3 hL (Or.inr rfl)
    change triNum Q + 3 ≤ triNum (Q + 1) at hjn
    refine ⟨_, hj, hjn.trans (hMargin (by omega)), ?_⟩
    simpa [hhalf, h] using hw

/-- Every length-`L` word occurs by `triNum (2 ^ L - 10) - 2` for `L ≥ 8`. -/
theorem eulerCube2_full_coverage_upper (L : ℕ) (hL : 8 ≤ L) :
    CoversAllWords (triNum (2 ^ L - 10) - 2) L :=
  coverage_upper_with_cut L 5 hL (Or.inl rfl) (by omega)


-- Witness positions ordered by word code. Each entry is checked against the exact integer
-- floor at the relevant block end.
private def smallCoverEnds : ℕ → List ℕ
  | 1 => [1, 6]
  | 2 => [2, 6, 8, 7]
  | 3 => [3, 6, 12, 7, 9, 13, 8, 24]
  | 4 => [4, 6, 12, 7, 17, 13, 8, 24, 10, 18, 14, 43, 9, 42, 25, 40]
  | 5 =>
    [5, 6, 12, 7, 30, 13, 8, 24, 31, 18, 14, 251, 9, 45, 25, 40,
     36, 11, 67, 19, 17, 15, 44, 151, 10, 22, 46, 43, 26, 42, 41, 60]
  | 6 =>
    [72, 6, 52, 7, 30, 13, 8, 39, 31, 169, 14, 251, 9, 325, 25, 40,
     36, 32, 67, 19, 17, 15, 252, 1079, 10, 22, 46, 1483, 26, 153, 41, 60,
     50, 37, 12, 80, 68, 91, 20, 24, 48, 18, 16, 859, 189, 45, 152, 559,
     119, 11, 90, 23, 47, 229, 44, 151, 27, 89, 64, 43, 88, 42, 62, 61]
  | 7 =>
    [73, 74, 52, 7, 122, 53, 8, 39, 31, 169, 14, 251, 9, 349, 104, 40,
     36, 32, 170, 173, 55, 15, 252, 1079, 10, 22, 326, 1483, 26, 1225, 41, 60,
     50, 37, 33, 212, 68, 1035, 20, 58, 94, 18, 16, 3739, 253, 861, 1080, 4463,
     300, 11, 191, 23, 47, 703, 1484, 6103, 27, 106, 154, 7019, 465, 42, 1952, 61,
     72, 51, 121, 38, 30, 13, 1652, 81, 69, 172, 92, 5563, 21, 325, 25, 59,
     49, 211, 67, 19, 17, 231, 860, 3319, 779, 190, 46, 2699, 629, 153, 560, 2143,
     495, 120, 12, 80, 192, 91, 324, 24, 48, 66, 230, 859, 189, 45, 152, 559,
     119, 28, 90, 107, 65, 229, 44, 151, 118, 89, 64, 43, 88, 63, 62, 85]
  | _ => []

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
private theorem small_cover_verified (L : ℕ) (hL : 5 ≤ L) (hL' : L ≤ 7) :
    ∀ v : Fin (2 ^ L),
      let n := 2 ^ L - 10
      let j := (smallCoverEnds L)[v.val]?.getD 0
      L ≤ j ∧ j ≤ triNum n - 2 ∧
        (((prefixInt n + blockCoeff n) / (2 : ℤ) ^ (triNum n - j)) % (2 : ℤ) ^ L).toNat = v.val := by
  interval_cases L <;> decide +kernel

/-- Every word of length at least five occurs by the sharp triangular upper threshold. -/
theorem eulerCube2_coverage_upper (L : ℕ) (hL : 5 ≤ L) :
    CoversAllWords (triNum (2 ^ L - 10) - 2) L := by
  by_cases h : 8 ≤ L
  · exact eulerCube2_full_coverage_upper L h
  intro v hv
  obtain ⟨hj, hjT, hw⟩ := small_cover_verified L hL (by omega) ⟨v, hv⟩
  have hn : 2 ≤ (2 : ℕ) ^ L - 10 := by
    have : 32 ≤ (2 : ℕ) ^ L := Nat.pow_le_pow_right (by decide : 0 < 2) hL
    omega
  exact ⟨_, hj, hjT, (wordCode_from_end hn (hjT.trans (Nat.sub_le _ _))).trans hw⟩

/-- Code of the word consisting of a zero, then `L - 2 - r` ones, a zero, and `r` ones
in the range used by the lower bound. -/
def hardWord (L r : ℕ) : ℕ := 2 ^ (L - 1) - 2 ^ r - 1

private theorem hardWord_data {L r : ℕ} (hL : 6 ≤ L) (hr : r = 2 ∨ r = 3) :
    let P := (2 : ℕ) ^ (L - 1)
    let v := hardWord L r
    let B := (2 : ℕ) ^ r
    (2 : ℕ) ^ L = 2 * P ∧ 32 ≤ P ∧ (B = 4 ∨ B = 8) ∧
      P % 4 = 0 ∧ v + B + 1 = P ∧ v % 4 = 3 := by
  dsimp only
  let P := (2 : ℕ) ^ (L - 1)
  have hP : 32 ≤ P := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : 5 ≤ L - 1)
  have hM : (2 : ℕ) ^ L = 2 * P := by
    conv_lhs => rw [show L = L - 1 + 1 by omega, pow_succ, mul_comm]
  have hP4 : P % 4 = 0 := by
    change (2 : ℕ) ^ (L - 1) % 4 = 0
    rw [show L - 1 = L - 3 + 2 by omega, pow_add]
    omega
  have hB : (2 : ℕ) ^ r = 4 ∨ (2 : ℕ) ^ r = 8 := by
    rcases hr with rfl | rfl <;> decide
  refine ⟨hM, hP, hB, hP4, ?_, ?_⟩ <;> unfold hardWord <;> omega

private theorem block_mod_four_odd {n h : ℕ} (hh : h < 2) :
    (blockCoeff n / (2 : ℤ) ^ h) % 4 ≠ 3 := by
  by_cases he : n % 2 = 0
  · rw [block_even he]
    interval_cases h <;> norm_num <;> omega
  · rw [block_odd (by omega)]
    interval_cases h <;> norm_num <;> omega

private theorem code_of_toNat {a : ℤ} {v L : ℕ} (h : (a % (2 : ℤ) ^ L).toNat = v) :
    a % (2 : ℤ) ^ L = v := by
  have ha := Int.emod_nonneg a (by positivity : (2 : ℤ) ^ L ≠ 0)
  omega

/-- At block indices at most `2 ^ L`, the hard word has exactly one interior hit. -/
theorem eulerCube2_hardWord_interior (L r n h : ℕ) (hL : 6 ≤ L) (hr : r = 2 ∨ r = 3)
    (hfit : h + L ≤ n) (hcap : n ≤ 2 ^ L) :
    wordCode (eulerCubeSum 2) (triNum n - h) L = hardWord L r ↔
      n = 2 * hardWord L r ∧ h = 2 := by
  obtain ⟨hM, hP, hB, hP4, hv, hv4⟩ := hardWord_data hL hr
  let v := hardWord L r
  have hvM : v < 2 ^ L := by omega
  unfold wordCode
  rw [eulerCube2_window_code n L h (by omega) hfit]
  constructor
  · intro hcode
    have hcode' := code_of_toNat hcode
    have hh : 2 ≤ h := by
      by_contra hn
      have hd : (4 : ℤ) ∣ 2 ^ L := by
        change (2 : ℤ) ^ 2 ∣ 2 ^ L
        exact pow_dvd_pow _ (by omega)
      have hm := congrArg (fun a : ℤ => a % 4) hcode'
      rw [Int.emod_emod_of_dvd _ hd] at hm
      exact block_mod_four_odd (by omega : h < 2) (hm.trans (by omega : (v : ℤ) % 4 = 3))
    obtain ⟨g, rfl⟩ := Nat.exists_eq_add_of_le hh
    have he : 2 + g = g + 2 := by omega
    rw [he] at hcode'
    let i := n / 2
    have hi : i ≤ 2 ^ (L - 1) := by omega
    let q := (i : ℤ) / 2 ^ g
    have hq₀ : 0 ≤ q := Int.ediv_nonneg (by positivity) (by positivity)
    have hq₁ : q ≤ (i : ℤ) := by
      have hd : (0 : ℤ) < 2 ^ g := by positivity
      have hsum := Int.emod_add_mul_ediv (i : ℤ) (2 ^ g)
      have := Int.emod_nonneg (i : ℤ) hd.ne'
      change (i : ℤ) % 2 ^ g + 2 ^ g * q = i at hsum
      nlinarith
    by_cases hne : n % 2 = 0
    · have hn : n = 2 * i := by dsimp [i]; omega
      rw [hn, block_even_div] at hcode'
      change q % (2 : ℤ) ^ L = v at hcode'
      have hqM : q < (2 : ℤ) ^ L := by
        have hMZ : (2 : ℤ) ^ L = 2 * (2 : ℤ) ^ (L - 1) := by exact_mod_cast hM
        have hiZ : (i : ℤ) ≤ 2 ^ (L - 1) := by exact_mod_cast hi
        rw [hMZ]
        have : (0 : ℤ) < 2 ^ (L - 1) := by positivity
        omega
      rw [Int.emod_eq_of_lt hq₀ hqM] at hcode'
      have hg : g = 0 := by
        by_contra hg
        have hp : (2 : ℤ) ≤ 2 ^ g := by
          simpa only [pow_one] using pow_le_pow_right₀ (by decide : (1 : ℤ) ≤ 2)
            (show 1 ≤ g by omega)
        have hle : q * 2 ^ g ≤ (i : ℤ) := (Int.le_ediv_iff_mul_le (by positivity)).mp le_rfl
        have := mul_le_mul_of_nonneg_left hp hq₀
        omega
      subst g
      simp [q] at hcode'
      exact ⟨by omega, rfl⟩
    · have hn : n = 2 * i + 1 := by dsimp [i]; omega
      rw [hn, block_odd_div] at hcode'
      change (-q - 1) % (2 : ℤ) ^ L = v at hcode'
      have hMZ : (2 : ℤ) ^ L = 2 * (2 : ℤ) ^ (L - 1) := by exact_mod_cast hM
      have hiZ : (i : ℤ) ≤ 2 ^ (L - 1) := by exact_mod_cast hi
      have hpZ : (32 : ℤ) ≤ 2 ^ (L - 1) := by exact_mod_cast hP
      have hva : (v : ℤ) + (2 : ℤ) ^ r + 1 = 2 ^ (L - 1) := by exact_mod_cast hv
      have hbZ : (0 : ℤ) < 2 ^ r := by positivity
      rw [← Int.add_emod_right (-q - 1) ((2 : ℤ) ^ L),
        Int.emod_eq_of_lt (by omega) (by omega)] at hcode'
      omega
  · rintro ⟨rfl, rfl⟩
    have hq : blockCoeff (2 * v) / (2 : ℤ) ^ 2 = v := by simpa using block_even_div v 0
    rw [hq, modulus_value hvM, Int.toNat_natCast]

private theorem int_window_trim (a : ℤ) {L s k : ℕ} (h : k + s ≤ L) :
    (a % (2 : ℤ) ^ L / (2 : ℤ) ^ s) % (2 : ℤ) ^ k =
      (a / (2 : ℤ) ^ s) % (2 : ℤ) ^ k := by
  let b := a % (2 : ℤ) ^ L
  have hb' := int_window_split b k s
  have hb : b % (2 : ℤ) ^ (k + s) = a % (2 : ℤ) ^ (k + s) :=
    Int.emod_emod_of_dvd a (pow_dvd_pow _ h)
  rw [hb, int_window_split] at hb'
  have hlow : b % (2 : ℤ) ^ s = a % (2 : ℤ) ^ s :=
    Int.emod_emod_of_dvd a (pow_dvd_pow _ (by omega))
  rw [hlow] at hb'
  exact mul_left_cancel₀ (by positivity : (2 : ℤ) ^ s ≠ 0) (add_right_cancel hb').symm

private theorem wordCode_slice {J L s k : ℕ} (h : k + s ≤ L) (hJ : s ≤ J) :
    ((wordCode (eulerCubeSum 2) J L : ℤ) / (2 : ℤ) ^ s) % (2 : ℤ) ^ k =
      ⌊(2 : ℝ) ^ (J - s) * eulerCubeSum 2⌋ % (2 : ℤ) ^ k := by
  have hcast : (wordCode (eulerCubeSum 2) J L : ℤ) =
      ⌊(2 : ℝ) ^ J * eulerCubeSum 2⌋ % (2 : ℤ) ^ L :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (by positivity))
  rw [hcast, int_window_trim _ h]
  nth_rw 1 [← Nat.sub_add_cancel hJ]
  rw [floor_shift]

private theorem hardWord_pair_nonzero {L r s : ℕ} (hL : 6 ≤ L) (hr : r = 2 ∨ r = 3)
    (hs : s + 2 ≤ L) : ((hardWord L r : ℤ) / (2 : ℤ) ^ s) % 4 ≠ 0 := by
  obtain ⟨_, hp, _, _, hv, _⟩ := hardWord_data hL hr
  have hvZ : (hardWord L r : ℤ) + (2 : ℤ) ^ r + 1 = 2 ^ (L - 1) := by exact_mod_cast hv
  have hpZ : (32 : ℤ) ≤ 2 ^ (L - 1) := by exact_mod_cast hp
  have hB' : (2 : ℤ) ^ r = 4 ∨ (2 : ℤ) ^ r = 8 := by
    rcases hr with rfl | rfl <;> decide
  by_cases hb : s + 2 = L
  · have hpow : (2 : ℤ) ^ (L - 1) = 2 * 2 ^ s := by
      rw [show L - 1 = s + 1 by omega, pow_succ, mul_comm]
    have hq : (hardWord L r : ℤ) / (2 : ℤ) ^ s = 1 := by
      rw [hpow] at hvZ hpZ
      rw [Int.ediv_eq_iff_of_pos (by positivity)]
      constructor <;> omega
    rw [hq]
    decide
  · have hpow : (2 : ℤ) ^ (L - 1) = 2 ^ s * 2 ^ (L - 1 - s) := by
      rw [← pow_add, show s + (L - 1 - s) = L - 1 by omega]
    have hmod : (2 : ℤ) ^ (L - 1 - s) % 4 = 0 := by
      rw [show L - 1 - s = L - 3 - s + 2 by omega, pow_add]
      omega
    have hq : ((2 : ℤ) ^ r / 2 ^ s) % 4 ≠ 3 := by
      by_cases hsmall : s < 4
      · rcases hr with rfl | rfl <;> interval_cases s <;> decide
      · have hbig : (16 : ℤ) ≤ 2 ^ s := pow_le_pow_right₀
          (by decide : (1 : ℤ) ≤ 2) (show 4 ≤ s by omega)
        rw [Int.ediv_eq_zero_of_lt (by positivity) (by omega)]
        decide
    rw [show (hardWord L r : ℤ) = 2 ^ s * 2 ^ (L - 1 - s) + (-(2 : ℤ) ^ r - 1) by omega,
      Int.mul_add_ediv_left _ _ (by positivity), complement_div _ _ (by positivity), Int.add_emod,
      hmod, zero_add, Int.emod_emod]
    omega

private theorem even_start_zero {n s : ℕ} (hn : 2 ≤ n) (hs : s ≤ n)
    (he : n % 2 = 0) (hpow : 2 * n < 2 ^ (n - s)) :
    ⌊(2 : ℝ) ^ (triNum (n - 1) + s) * eulerCubeSum 2⌋ % (2 ^ s : ℤ) = 0 := by
  rw [block_start_window n s hn hs, block_even he,
    Int.ediv_eq_zero_of_lt (by positivity) (by exact_mod_cast hpow), Int.zero_emod]

private theorem even_first_pair_bound {n : ℕ} (h : 6 ≤ n) : 2 * n < 2 ^ (n - 2) := by
  induction n, h using Nat.le_induction with
  | base => decide
  | succ n hn ih =>
    rw [show n + 1 - 2 = n - 2 + 1 by omega, pow_succ]
    omega

private theorem even_block_end_zero {n k : ℕ} (hn : 2 ≤ n) (hk : k ≤ 2)
    (he : n % 2 = 0) :
    ⌊(2 : ℝ) ^ triNum n * eulerCubeSum 2⌋ % (2 ^ k : ℤ) = 0 := by
  rw [block_end_window n k hn (by omega), block_even he]
  interval_cases k
  · simp
  · norm_num
  · norm_num
    omega

private theorem odd_seam_formula {n s : ℕ} (hn : 5 ≤ n) (hs : s ≤ n) (ho : n % 2 = 1) :
    ⌊(2 : ℝ) ^ (triNum (n - 1) + s) * eulerCubeSum 2⌋ % (2 ^ (1 + s) : ℤ) =
      2 ^ s - 1 - 2 * (n : ℤ) / 2 ^ (n - s) := by
  have hlo := even_block_end_zero (n := n - 1) (k := 1) (by omega) (by decide) (by omega)
  have hhi := block_start_window n s (by omega) hs
  rw [block_odd ho, show -(2 * (n : ℤ) + 1) = -(2 * (n : ℤ)) - 1 by ring,
    complement_div _ _ (by positivity)] at hhi
  let q := (2 * (n : ℤ)) / 2 ^ (n - s)
  have hq0 : 0 ≤ q := Int.ediv_nonneg (by positivity) (by positivity)
  have hq1 : q < 2 ^ s := by
    have hsize : 2 * n < 2 ^ n := by have := four_mul_le_pow (a := n) (by omega); omega
    rw [Int.ediv_lt_iff_lt_mul (by positivity), ← pow_add, show s + (n - s) = n by omega]
    exact_mod_cast hsize
  change ⌊2 ^ (triNum (n - 1) + s) * eulerCubeSum 2⌋ % (2 ^ s : ℤ) =
    (-q - 1) % 2 ^ s at hhi
  have hr : (-q - 1) % (2 : ℤ) ^ s = -q - 1 + 2 ^ s := by
    calc
      _ = (-q - 1 + (2 : ℤ) ^ s) % (2 : ℤ) ^ s := (Int.add_emod_right _ _).symm
      _ = _ := Int.emod_eq_of_lt (by omega) (by omega)
  rw [hr] at hhi
  rw [floor_window_split, hlo, mul_zero, zero_add, hhi]
  change -q - 1 + (2 : ℤ) ^ s = 2 ^ s - 1 - q
  ring

/-- The seam condition for the hard word. The quotient demands that the binary expansion of
`2 * n` begins with one followed by `r` zeros, with the leading run in block `n` of the
required length. -/
def typeA (L r : ℕ) : Prop :=
  ∃ n : ℕ, n % 2 = 1 ∧ L - 1 ≤ n ∧ 2 * n / 2 ^ (n - (L - 1)) = 2 ^ r

private theorem hardWord_not_early {L r j : ℕ} (hL : 6 ≤ L) (hr : r = 2 ∨ r = 3)
    (hj : L ≤ j) (hj' : j ≤ 15) : wordCode (eulerCubeSum 2) j L ≠ hardWord L r := by
  have he := wordCode_from_end (n := 5) (J := j) (L := L) (by decide)
    (show j ≤ triNum 5 from hj')
  rw [he]
  have hf : prefixInt 5 + blockCoeff 5 = 789 := by decide
  rw [hf]
  change (((789 : ℤ) / 2 ^ (15 - j)) % 2 ^ L).toNat ≠ hardWord L r
  have hfin : ∀ (a b : Fin 16) (c : Fin 2), 6 ≤ a.val → a.val ≤ b.val →
      (((789 : ℤ) / 2 ^ (15 - b.val)) % 2 ^ a.val).toNat ≠ hardWord a.val (c.val + 2) := by
    decide +kernel
  have hr' : r - 2 + 2 = r := by omega
  simpa only [hr'] using hfin ⟨L, by omega⟩ ⟨j, by omega⟩ ⟨r - 2, by omega⟩ hL hj

/-- At length at least six, a seam hit of the hard word consists of the last zero of an even
block followed by the first `L - 1` digits of the next, odd block. -/
theorem eulerCube2_hardWord_seam (L r n s : ℕ) (hL : 6 ≤ L) (hr : r = 2 ∨ r = 3)
    (hs : 0 < s) (hsn : s ≤ n) (hsL : s < L) (hJ : L ≤ triNum (n - 1) + s) :
    wordCode (eulerCubeSum 2) (triNum (n - 1) + s) L = hardWord L r ↔
      n % 2 = 1 ∧ s = L - 1 ∧ 2 * n / 2 ^ (n - (L - 1)) = 2 ^ r := by
  by_cases hn : 6 ≤ n
  swap
  · constructor
    · intro hw
      have ht : triNum (n - 1) ≤ 10 := triNum_strictMono.monotone (by omega : n - 1 ≤ 4)
      exact (hardWord_not_early hL hr hJ (by omega) hw).elim
    · rintro ⟨_, hs', hq⟩
      have hLn : L = 6 ∧ n = 5 := by omega
      obtain ⟨rfl, rfl⟩ := hLn
      rcases hr with rfl | rfl <;> norm_num at hq
  obtain ⟨_, _, _, _, hv, hv4⟩ := hardWord_data hL hr
  have hvZ : (hardWord L r : ℤ) + (2 : ℤ) ^ r + 1 = 2 ^ (L - 1) := by exact_mod_cast hv
  have hj : s ≤ triNum (n - 1) + s := by omega
  have hjsub : triNum (n - 1) + s - s = triNum (n - 1) := by omega
  have hc : wordCode (eulerCubeSum 2) (triNum (n - 1) + s) L = hardWord L r →
      n % 2 = 1 ∧ s = L - 1 := by
    intro hc
    have ho : n % 2 = 1 := by
      by_contra h
      have he : n % 2 = 0 := by omega
      have hp := even_first_pair_bound hn
      by_cases h1 : s = 1
      · have hb : 2 * n < 2 ^ (n - s) := hp.trans_le
          (Nat.pow_le_pow_right (by decide) (by omega))
        have hz := even_start_zero (by omega : 2 ≤ n) hsn he hb
        have hm := wordCode_slice (J := triNum (n - 1) + s) (L := L) (s := 0) (k := 1)
          (by omega) (by omega)
        rw [hc, h1] at hm
        rw [h1] at hz
        norm_num at hm hz
        omega
      · have hm := wordCode_slice (J := triNum (n - 1) + s) (L := L) (s := s - 2) (k := 2)
          (by omega) (by omega)
        rw [hc, show triNum (n - 1) + s - (s - 2) = triNum (n - 1) + 2 by omega] at hm
        have hz := even_start_zero (by omega : 2 ≤ n) (by omega : 2 ≤ n) he hp
        rw [hz] at hm
        exact hardWord_pair_nonzero hL hr (s := s - 2) (by omega) hm
    refine ⟨ho, ?_⟩
    by_contra h
    have hm := wordCode_slice (L := L) (k := 2) (by omega : 2 + s ≤ L) hj
    rw [hc, hjsub, even_block_end_zero (by omega) le_rfl (by omega)] at hm
    exact hardWord_pair_nonzero hL hr (by omega) hm
  constructor
  · intro h
    obtain ⟨ho, rfl⟩ := hc h
    have hf := odd_seam_formula (by omega : 5 ≤ n) hsn ho
    have h' := code_of_toNat h
    rw [show 1 + (L - 1) = L by omega, h'] at hf
    have hq : (2 * (n : ℤ)) / 2 ^ (n - (L - 1)) = 2 ^ r := by omega
    exact ⟨ho, rfl, by exact_mod_cast hq⟩
  · rintro ⟨ho, rfl, hq⟩
    have hf := odd_seam_formula (by omega : 5 ≤ n) hsn ho
    have hqZ : (2 * (n : ℤ)) / 2 ^ (n - (L - 1)) = 2 ^ r := by exact_mod_cast hq
    rw [show 1 + (L - 1) = L by omega, hqZ,
      show (2 : ℤ) ^ (L - 1) - 1 - 2 ^ r = (hardWord L r : ℤ) by omega] at hf
    rw [wordCode, hf, Int.toNat_natCast]

/-- Type A holds exactly when the hard word occurs across a triangular block boundary. -/
theorem eulerCube2_typeA_iff_seam (L r : ℕ) (hL : 6 ≤ L) (hr : r = 2 ∨ r = 3) :
    typeA L r ↔ ∃ n s, 0 < s ∧ s ≤ n ∧ s < L ∧ L ≤ triNum (n - 1) + s ∧
      wordCode (eulerCubeSum 2) (triNum (n - 1) + s) L = hardWord L r := by
  constructor
  · rintro ⟨n, ho, hn, hq⟩
    have hJ : L ≤ triNum (n - 1) + (L - 1) := by
      have := tri_ge (n - 1)
      omega
    exact ⟨n, L - 1, by omega, hn, by omega, hJ,
      (eulerCube2_hardWord_seam L r n (L - 1) hL hr (by omega) hn (by omega) hJ).mpr
        ⟨ho, rfl, hq⟩⟩
  · rintro ⟨n, s, hs, hsn, hsL, hJ, hw⟩
    obtain ⟨ho, rfl, hq⟩ := (eulerCube2_hardWord_seam L r n s hL hr hs hsn hsL hJ).mp hw
    exact ⟨n, ho, hsn, hq⟩

private theorem typeA_two_witness_bound {L n : ℕ} (hL : 5 ≤ L)
    (hn : L - 1 ≤ n) (hq : 2 * n / 2 ^ (n - (L - 1)) = 4) : n ≤ 2 * L - 2 := by
  by_contra h
  have hp := four_mul_le_pow (a := n - (L - 1)) (by omega)
  have hmul : 4 * 2 ^ (n - (L - 1)) ≤ 2 * n :=
    (Nat.le_div_iff_mul_le (by positivity)).mp hq.ge
  omega

/-- At a type-A width `L ≥ 8`, all words of `eulerCubeSum 2` occur by
`triNum (2 ^ L - 18) - 2`. -/
theorem eulerCube2_coverage_upper_of_typeA (L : ℕ) (hL : 8 ≤ L) (ht : typeA L 2) :
    CoversAllWords (triNum (2 ^ L - 18) - 2) L := by
  apply coverage_upper_with_cut L 9 hL (Or.inr rfl)
  intro _
  obtain ⟨n, s, hs, hsn, hsL, hJ, hw⟩ :=
    (eulerCube2_typeA_iff_seam L 2 (by omega) (Or.inl rfl)).mp ht
  obtain ⟨_, rfl, hq⟩ :=
    (eulerCube2_hardWord_seam L 2 n s (by omega) (Or.inl rfl) hs hsn hsL hJ).mp hw
  have hn := typeA_two_witness_bound (by omega : 5 ≤ L) hsn (by simpa using hq)
  have hM := four_mul_le_pow (a := L) (by omega)
  have hstep := tri_step (n - 1)
  rw [show n - 1 + 1 = n by omega] at hstep
  refine ⟨_, hJ, (show triNum (n - 1) + (L - 1) ≤ triNum n by omega).trans ?_, ?_⟩
  · exact coverage_block_margin (cut := 9) (by omega) (by omega)
  · simpa [hardWord, Nat.sub_sub] using hw

private theorem seam_quotient_antitone {L : ℕ} (hL : 2 ≤ L) :
    Antitone (fun j : ℕ => 2 * (L - 1 + j) / 2 ^ j) := by
  apply antitone_nat_of_succ_le
  intro j
  change 2 * (L - 1 + (j + 1)) / 2 ^ (j + 1) ≤ 2 * (L - 1 + j) / 2 ^ j
  rw [pow_succ']
  calc
    _ ≤ (2 * (2 * (L - 1 + j))) / (2 * 2 ^ j) := Nat.div_le_div_right (by omega)
    _ = _ := Nat.mul_div_mul_left _ _ (by decide)

/-- At most one of the hard words with suffix lengths 2 and 3 has a seam occurrence. -/
theorem eulerCube2_typeA_exclusion (L : ℕ) (hL : 6 ≤ L) : ¬ typeA L 2 ∨ ¬ typeA L 3 := by
  by_cases hA : typeA L 2
  · right
    rintro ⟨n₃, hodd₃, hL₃, hq₃⟩
    obtain ⟨n₂, hodd₂, hL₂, hq₂⟩ := hA
    have ha := seam_quotient_antitone (L := L) (by omega)
    have compare {a b : ℕ} (hLa : L - 1 ≤ a) (hab : a ≤ b) :
        2 * b / 2 ^ (b - (L - 1)) ≤ 2 * a / 2 ^ (a - (L - 1)) := by
      have h := ha (show a - (L - 1) ≤ b - (L - 1) by omega)
      simpa only [Nat.sub_add_cancel, Nat.add_sub_of_le, Nat.add_sub_cancel_left,
        Nat.add_sub_cancel' hLa, Nat.add_sub_cancel' (hLa.trans hab)] using h
    have hgt : n₃ < n₂ := by
      by_contra h
      have hc := compare hL₂ (show n₂ ≤ n₃ by omega)
      rw [hq₃, hq₂] at hc
      omega
    have h₂ : n₃ + 2 ≤ n₂ := by omega
    have hlt : 2 * (n₃ + 2) / 2 ^ (n₃ + 2 - (L - 1)) < 4 := by
      have h₃ : 2 * n₃ < 9 * 2 ^ (n₃ - (L - 1)) := by
        apply (Nat.div_lt_iff_lt_mul (by positivity)).mp
        rw [hq₃]
        decide
      rw [Nat.div_lt_iff_lt_mul (by positivity),
        show n₃ + 2 - (L - 1) = n₃ - (L - 1) + 2 by omega, pow_add]
      have : 0 < (2 : ℕ) ^ (n₃ - (L - 1)) := by positivity
      omega
    have hc := compare (by omega : L - 1 ≤ n₃ + 2) h₂
    rw [hq₂] at hc
    omega
  · exact Or.inl hA

/-- In the absence of a type A seam, the unique small-index interior hit is the first hit
among all word positions. -/
theorem eulerCube2_hardWord_first (L r : ℕ) (hL : 6 ≤ L) (hr : r = 2 ∨ r = 3)
    (hA : ¬ typeA L r) :
    let J := triNum (2 * hardWord L r) - 2
    L ≤ J ∧ wordCode (eulerCubeSum 2) J L = hardWord L r ∧
      ∀ j, L ≤ j → wordCode (eulerCubeSum 2) j L = hardWord L r → J ≤ j := by
  let n₀ := 2 * hardWord L r
  change L ≤ triNum n₀ - 2 ∧ wordCode (eulerCubeSum 2) (triNum n₀ - 2) L = hardWord L r ∧ _
  obtain ⟨hM, _, hB, _, hv, _⟩ := hardWord_data hL hr
  have hcap : n₀ ≤ 2 ^ L := by omega
  have hLfit : L + 2 ≤ n₀ := by
    have := four_mul_le_pow (a := L - 1) (by omega)
    omega
  refine ⟨by have := tri_ge n₀; omega,
    (eulerCube2_hardWord_interior L r n₀ 2 hL hr (by omega) hcap).mpr ⟨rfl, rfl⟩, ?_⟩
  intro j hj hc
  by_contra h
  change ¬ triNum n₀ - 2 ≤ j at h
  obtain ⟨n, hn, hn₁, hn₂⟩ := position_block (show 0 < j by omega)
  have hbound : n ≤ n₀ := by
    by_contra h'
    have := triNum_strictMono.monotone (show n₀ ≤ n - 1 by omega)
    omega
  let s := j - triNum (n - 1)
  obtain ⟨hjs, hgeo⟩ := block_geometry hn hn₁ hn₂
  change j = triNum (n - 1) + s at hjs
  change triNum n - j + s = n at hgeo
  by_cases hs : s < L
  · rw [hjs] at hc hj
    obtain ⟨ho, hs', hq⟩ := (eulerCube2_hardWord_seam L r n s hL hr
      (by dsimp [s]; omega) (by omega) hs hj).mp hc
    exact hA ⟨n, ho, by omega, hq⟩
  · have hi := (eulerCube2_hardWord_interior L r n (triNum n - j) hL hr
        (by omega) (hbound.trans hcap)).mp (by rwa [Nat.sub_sub_self hn₂])
    change n = n₀ ∧ triNum n - j = 2 at hi
    rw [← hi.1] at h
    omega

/-- The exact upper threshold fails one digit earlier when width `L` has no type A seam
for the hard word with two terminal ones. -/
theorem eulerCube2_coverage_lower_of_not_typeA (L : ℕ) (hL : 6 ≤ L) (hA : ¬ typeA L 2) :
    ¬ CoversAllWords (triNum (2 ^ L - 10) - 3) L := by
  obtain ⟨hM, _, _, _, hv, _⟩ := hardWord_data hL (Or.inl (rfl : 2 = 2))
  have hn : 2 * hardWord L 2 = 2 ^ L - 10 := by omega
  have hvL : hardWord L 2 < 2 ^ L := by omega
  intro h
  obtain ⟨j, hj, hjN, hjw⟩ := h _ hvL
  have hf := (eulerCube2_hardWord_first L 2 hL (Or.inl rfl) hA).2.2 j hj hjw
  rw [hn] at hf
  have ht := tri_ge (2 ^ L - 10)
  have hpow := four_mul_le_pow (a := L) (by omega)
  omega

private theorem coverage_lower_five : ¬ CoversAllWords (triNum (2 ^ 5 - 18) - 3) 5 := by
  intro h
  obtain ⟨j, hj, hjT, hw⟩ := h 11 (by decide)
  have he := wordCode_from_end (n := 14) (J := j) (L := 5) (by decide)
    (hjT.trans (Nat.sub_le _ _))
  rw [he] at hw
  have hf : prefixInt 14 + blockCoeff 14 = 976983890843880001101526286364 := by decide
  rw [hf] at hw
  have hfin : ∀ j : Fin 103, 5 ≤ j.val →
      (((976983890843880001101526286364 : ℤ) / 2 ^ (105 - j.val)) % 32).toNat ≠ 11 := by
    decide +kernel
  exact hfin ⟨j, Nat.lt_succ_of_le hjT⟩ hj hw

/-- Full coverage of words of length `L ≥ 5` requires at least
`triNum (2 ^ L - 18) - 2` digits. -/
theorem eulerCube2_coverage_lower (L : ℕ) (hL' : 5 ≤ L) :
    ¬ CoversAllWords (triNum (2 ^ L - 18) - 3) L := by
  by_cases hL : 6 ≤ L
  swap
  · have : L = 5 := by omega
    subst L
    exact coverage_lower_five
  have hpow := four_mul_le_pow (a := L) (by omega)
  intro h
  obtain hA | hA := eulerCube2_typeA_exclusion L hL
  · apply eulerCube2_coverage_lower_of_not_typeA L hL hA
    intro v hv
    obtain ⟨j, hj, hjN, hw⟩ := h v hv
    exact ⟨j, hj, hjN.trans (Nat.sub_le_sub_right
      (triNum_strictMono.monotone (by omega)) 3), hw⟩
  · obtain ⟨hM, _, _, _, hv, _⟩ := hardWord_data hL (Or.inr (rfl : 3 = 3))
    have hn : 2 * hardWord L 3 = 2 ^ L - 18 := by omega
    have hvL : hardWord L 3 < 2 ^ L := by omega
    obtain ⟨j, hj, hjN, hjw⟩ := h _ hvL
    have hf := (eulerCube2_hardWord_first L 3 hL (Or.inr rfl) hA).2.2 j hj hjw
    rw [hn] at hf
    have ht := tri_ge (2 ^ L - 18)
    omega

private theorem coverage_mono {M N L : ℕ} (hMN : M ≤ N) (h : CoversAllWords M L) :
    CoversAllWords N L := by
  intro w hw
  obtain ⟨j, hj, hjM, hcode⟩ := h w hw
  exact ⟨j, hj, hjM.trans hMN, hcode⟩

private theorem coverage_of_le_width {N L K : ℕ} (hLK : L ≤ K) (h : CoversAllWords N K) :
    CoversAllWords N L := by
  intro w hw
  obtain ⟨j, hj, hjN, hcode⟩ := h w (hw.trans_le (Nat.pow_le_pow_right (by decide) hLK))
  have hs := wordCode_slice (J := j) (L := K) (s := 0) (k := L) (by omega) (by omega)
  rw [hcode, pow_zero, Int.ediv_one, Nat.sub_zero, modulus_value hw] at hs
  exact ⟨j, hLK.trans hj, hjN, by rw [wordCode, ← hs, Int.toNat_natCast]⟩

private theorem coverage_width_le {N L : ℕ} (h : CoversAllWords N L) : L ≤ N := by
  obtain ⟨j, hj, hjN, _⟩ := h 0 (by positivity)
  exact hj.trans hjN

private theorem coverage_zero (N : ℕ) : CoversAllWords N 0 := by
  intro w hw
  have hz : w = 0 := by omega
  exact ⟨0, le_rfl, Nat.zero_le _, by simp [hz, wordCode]⟩

/-- The small-width covering threshold, for use at widths one through seven. -/
def smallWidthThreshold : ℕ → ℕ
  | 1 => 6
  | 2 => 8
  | 3 => 24
  | 4 => 43
  | L => triNum (2 ^ L - 10) - 2

private def smallWidthBlock : ℕ → ℕ
  | 1 => 3
  | 2 => 4
  | 3 => 7
  | 4 => 9
  | _ => 22

private def smallWidthLast : ℕ → ℕ
  | 1 => 1
  | 2 => 2
  | 3 => 7
  | _ => 11

private theorem very_small_cover_verified (L : ℕ) (hL : 1 ≤ L) (hL' : L ≤ 4) :
    ∀ v : Fin (2 ^ L),
      let n := smallWidthBlock L
      let j := (smallCoverEnds L)[v.val]?.getD 0
      L ≤ j ∧ j ≤ smallWidthThreshold L ∧
        (((prefixInt n + blockCoeff n) / (2 : ℤ) ^ (triNum n - j)) % (2 : ℤ) ^ L).toNat = v.val := by
  interval_cases L <;> decide +kernel

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
private theorem very_small_omit_verified (L : ℕ) (hL : 1 ≤ L) (hL' : L ≤ 5) :
    ∀ j : Fin (smallWidthThreshold L), L ≤ j.val →
      let n := smallWidthBlock L
      (((prefixInt n + blockCoeff n) / (2 : ℤ) ^ (triNum n - j.val)) % (2 : ℤ) ^ L).toNat ≠
        smallWidthLast L := by
  interval_cases L <;> decide +kernel

/-- The widths five, six, and seven have no type-A seam for the hard word with two terminal ones. -/
theorem no_typeA_five_to_seven (L : ℕ) (hL : 5 ≤ L) (hL' : L ≤ 7) : ¬ typeA L 2 := by
  rintro ⟨n, ho, hLn, hq⟩
  have hn := typeA_two_witness_bound hL hLn (by simpa using hq)
  interval_cases L <;> interval_cases n <;> norm_num at *

/-- The exact covering thresholds for widths one through seven are
`6, 8, 24, 43, 251, 1483, 7019`, respectively. -/
theorem eulerCube2_coverage_exact_small (N L : ℕ) (hL : 1 ≤ L) (hL' : L ≤ 7) :
    CoversAllWords N L ↔ smallWidthThreshold L ≤ N := by
  constructor
  · intro hc
    by_contra hN
    by_cases h5 : L ≤ 5
    · have hw : smallWidthLast L < 2 ^ L := by interval_cases L <;> decide
      obtain ⟨j, hj, hjN, hcode⟩ := hc _ hw
      have hn : 2 ≤ smallWidthBlock L := by interval_cases L <;> decide
      have ht : smallWidthThreshold L ≤ triNum (smallWidthBlock L) := by
        interval_cases L <;> decide
      rw [wordCode_from_end hn (by omega : j ≤ triNum (smallWidthBlock L))] at hcode
      exact very_small_omit_verified L hL h5 ⟨j, by omega⟩ hj hcode
    · have he : smallWidthThreshold L = triNum (2 ^ L - 10) - 2 := by
        interval_cases L <;> rfl
      exact eulerCube2_coverage_lower_of_not_typeA L (by omega)
        (no_typeA_five_to_seven L (by omega) hL') (coverage_mono (by omega) hc)
  · intro hN
    by_cases h5 : 5 ≤ L
    · have he : smallWidthThreshold L = triNum (2 ^ L - 10) - 2 := by
        interval_cases L <;> rfl
      exact coverage_mono (he ▸ hN) (eulerCube2_coverage_upper L h5)
    · intro v hv
      obtain ⟨hj, hjT, hw⟩ := very_small_cover_verified L hL (by omega) ⟨v, hv⟩
      have hn : 2 ≤ smallWidthBlock L := by interval_cases L <;> decide
      have ht : smallWidthThreshold L ≤ triNum (smallWidthBlock L) := by
        interval_cases L <;> decide
      exact ⟨_, hj, hjT.trans hN, (wordCode_from_end hn (hjT.trans ht)).trans hw⟩

/-- Largest fully covered word length in the first `N` digits, including length zero. -/
noncomputable def eulerCubeCoverage (N : ℕ) : ℕ := by
  classical
  exact Nat.findGreatest (CoversAllWords N) N

/-- A width is fully covered exactly when it is at most the maximum fully covered width. -/
theorem eulerCube2_covers_iff (N L : ℕ) : CoversAllWords N L ↔ L ≤ eulerCubeCoverage N := by
  classical
  unfold eulerCubeCoverage
  refine ⟨fun h => Nat.le_findGreatest (coverage_width_le h) h, fun h => ?_⟩
  exact coverage_of_le_width h (Nat.findGreatest_spec (Nat.zero_le _) (coverage_zero N))

/-- Explicit triangular threshold sandwich for widths of at least five (`eulerCubeSum 2`). -/
theorem eulerCube2_coverage_threshold (N L : ℕ) (hL : 5 ≤ L) :
    (CoversAllWords N L → triNum (2 ^ L - 18) - 2 ≤ N) ∧
      (triNum (2 ^ L - 10) - 2 ≤ N → CoversAllWords N L) := by
  refine ⟨?_, fun h => coverage_mono h (eulerCube2_coverage_upper L hL)⟩
  intro hc
  by_contra h
  exact eulerCube2_coverage_lower L hL (coverage_mono (by omega) hc)

/-- Bounded type-A witness search for the exact coverage formulas. -/
instance exactCoverageTypeADecidable (L : ℕ) : Decidable (6 ≤ L ∧ typeA L 2) :=
  if hL : 6 ≤ L then
    decidable_of_iff
      (∃ n : Fin (2 * L - 1), n.val % 2 = 1 ∧ L - 1 ≤ n.val ∧
        2 * n.val / 2 ^ (n.val - (L - 1)) = 4) (by
      constructor
      · rintro ⟨n, ho, hn, hq⟩
        exact ⟨hL, n.val, ho, hn, hq⟩
      · rintro ⟨_, n, ho, hn, hq⟩
        have hbound := typeA_two_witness_bound (by omega : 5 ≤ L) hn (by simpa using hq)
        exact ⟨⟨n, by omega⟩, ho, hn, hq⟩)
  else isFalse (fun h => hL h.1)

/-- The exact full-coverage deadline in `eulerCubeSum 2` for widths `L ≥ 5`.
Values for `L < 5` carry no meaning; use `smallWidthThreshold` there (for example
`exactCoverageThreshold 4 = 19` while the true threshold is `43`). -/
def exactCoverageThreshold (L : ℕ) : ℕ :=
  if 6 ≤ L ∧ typeA L 2 then triNum (2 ^ L - 18) - 2 else triNum (2 ^ L - 10) - 2

/-- For widths `L ≥ 5`, the word code still absent from the first `exactCoverageThreshold L - 1`
digits of `eulerCubeSum 2` (see `eulerCube2_exact_missing_word`; together with
`eulerCube2_coverage_exact`, its first occurrence is at `exactCoverageThreshold L`).
Values for `L < 5` carry no meaning. -/
def exactHardWord (L : ℕ) : ℕ :=
  if 6 ≤ L ∧ typeA L 2 then 2 ^ (L - 1) - 9 else 2 ^ (L - 1) - 5

private theorem hardWord_omitted_before_first {L r : ℕ} (hL : 6 ≤ L) (hr : r = 2 ∨ r = 3)
    (hA : ¬ typeA L r) :
    hardWord L r < 2 ^ L ∧ ∀ j, L ≤ j → j ≤ triNum (2 * hardWord L r) - 2 - 1 →
      wordCode (eulerCubeSum 2) j L ≠ hardWord L r := by
  obtain ⟨hM, hP, _, _, hv, _⟩ := hardWord_data hL hr
  refine ⟨by omega, ?_⟩
  intro j hj hj' hw
  have hfirst := (eulerCube2_hardWord_first L r hL hr hA).2.2 j hj hw
  omega

/-- One digit before full coverage, the indicated word is still missing from `eulerCubeSum 2`. -/
theorem eulerCube2_exact_missing_word (L : ℕ) (hL : 5 ≤ L) :
    exactHardWord L < 2 ^ L ∧ ∀ j, L ≤ j → j ≤ exactCoverageThreshold L - 1 →
      wordCode (eulerCubeSum 2) j L ≠ exactHardWord L := by
  by_cases h6 : 6 ≤ L
  · by_cases hA : typeA L 2
    · have h3 := (eulerCube2_typeA_exclusion L h6).resolve_left (not_not_intro hA)
      have hr : 3 = 2 ∨ 3 = 3 := Or.inr rfl
      obtain ⟨hM, _, _, _, hv, _⟩ := hardWord_data h6 hr
      have hn : 2 * hardWord L 3 = 2 ^ L - 18 := by omega
      have hw : hardWord L 3 = 2 ^ (L - 1) - 9 := by norm_num [hardWord, Nat.sub_sub]
      have h := And.intro h6 hA
      rw [exactHardWord, ite_eq_left h, exactCoverageThreshold, ite_eq_left h, ← hn, ← hw]
      exact hardWord_omitted_before_first h6 hr h3
    · have hr : 2 = 2 ∨ 2 = 3 := Or.inl rfl
      obtain ⟨hM, _, _, _, hv, _⟩ := hardWord_data h6 hr
      have hn : 2 * hardWord L 2 = 2 ^ L - 10 := by omega
      have hw : hardWord L 2 = 2 ^ (L - 1) - 5 := by norm_num [hardWord, Nat.sub_sub]
      have h : ¬ (6 ≤ L ∧ typeA L 2) := fun ha => hA ha.2
      rw [exactHardWord, ite_eq_right h, exactCoverageThreshold, ite_eq_right h, ← hn, ← hw]
      exact hardWord_omitted_before_first h6 hr hA
  · obtain rfl : L = 5 := by omega
    have ht : exactCoverageThreshold 5 = 251 := by decide
    have hw : exactHardWord 5 = 11 := by decide
    rw [ht, hw]
    refine ⟨by decide, ?_⟩
    intro j hj hj'
    rw [wordCode_from_end (n := 22) (by decide) (show j ≤ 253 by omega)]
    exact very_small_omit_verified 5 (by decide) (by decide) ⟨j, show j < 251 by omega⟩ hj

/-- For every width `L ≥ 5`, all binary words occur in the first `N` digits of
`eulerCubeSum 2` exactly when `N` reaches the exact coverage threshold. -/
theorem eulerCube2_coverage_exact (N L : ℕ) (hL : 5 ≤ L) :
    CoversAllWords N L ↔ exactCoverageThreshold L ≤ N := by
  constructor
  · intro hc
    by_contra hN
    obtain ⟨hw, hmissing⟩ := eulerCube2_exact_missing_word L hL
    obtain ⟨j, hj, hjN, hjw⟩ := hc _ hw
    exact hmissing j hj (by omega) hjw
  · intro hN
    apply coverage_mono hN
    unfold exactCoverageThreshold
    split_ifs with h
    · have h8 : 8 ≤ L := by
        by_contra h8
        exact no_typeA_five_to_seven L hL (by omega) h.2
      exact eulerCube2_coverage_upper_of_typeA L h8 h.2
    · exact eulerCube2_coverage_upper L hL

/-- Exact coverage stated with the zero-based word positions of `wordAt`. -/
theorem eulerCube2_coverage_exact_iff_wordAt (N L : ℕ) (hL : 5 ≤ L) :
    (∀ w < 2 ^ L, ∃ n, n + L ≤ N ∧ SimpleNormalityKernel.wordAt 2 L (eulerCubeSum 2) n = w) ↔
      exactCoverageThreshold L ≤ N :=
  (coversAllWords_iff_wordAt N L).symm.trans (eulerCube2_coverage_exact N L hL)

/-- Kernel reduction checks the exact deadline and last word at widths five, eight, ten,
and fifteen. -/
theorem eulerCube2_exact_controls :
    (exactCoverageThreshold 5 = 251 ∧ exactHardWord 5 = 11) ∧
    (exactCoverageThreshold 8 = 28439 ∧ exactHardWord 8 = 119) ∧
    (exactCoverageThreshold 10 = 514603 ∧ exactHardWord 10 = 507) ∧
    (exactCoverageThreshold 15 = 536297623 ∧ exactHardWord 15 = 16375) := by
  decide +kernel

private theorem cover_upper_lt_pow (L : ℕ) (hL : 5 ≤ L) :
    triNum (2 ^ L - 10) - 2 < 2 ^ (2 * L - 1) := by
  let M := (2 : ℕ) ^ L
  let n := M - 10
  have hM : 4 * L ≤ M := four_mul_le_pow (by omega)
  have hp : 2 * (2 : ℕ) ^ (2 * L - 1) = M * M := by
    rw [← pow_succ', show 2 * L - 1 + 1 = L + L by omega, pow_add]
  have hn : M = n + 10 := by dsimp [n]; omega
  have ht := two_mul_triNum n
  have h : 2 * triNum n < M * M := by rw [ht, hn]; nlinarith
  change triNum n - 2 < _
  omega

private theorem logb_two_pow (k : ℕ) : Real.logb 2 ((2 : ℝ) ^ k) = k := by
  rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one]

private theorem coverage_at_least_five {N : ℕ} (hN : 251 ≤ N) : 5 ≤ eulerCubeCoverage N :=
  (eulerCube2_covers_iff N 5).mp (coverage_mono hN (eulerCube2_coverage_upper 5 (by decide)))

/-- If `m` is the last triangular index with `triNum m ≤ N + 2`, then the fully
covered width lies between `log₂(m + 10)` and `log₂(m + 18)`, rounded down. -/
theorem eulerCube2_coverage_log2_bracket (N : ℕ) (hN : 251 ≤ N) :
    let m := Nat.findGreatest (fun k => triNum k ≤ N + 2) (N + 2)
    Nat.log2 (m + 10) ≤ eulerCubeCoverage N ∧ eulerCubeCoverage N ≤ Nat.log2 (m + 18) := by
  let m := Nat.findGreatest (fun k => triNum k ≤ N + 2) (N + 2)
  let U := eulerCubeCoverage N
  change Nat.log2 (m + 10) ≤ U ∧ U ≤ Nat.log2 (m + 18)
  have hU : 5 ≤ U := coverage_at_least_five hN
  have hm {k : ℕ} : triNum k ≤ N + 2 ↔ k ≤ m := by
    constructor
    · intro h
      exact Nat.le_findGreatest ((tri_ge k).trans h) h
    · intro h
      have h₀ : triNum 0 ≤ N + 2 := Nat.zero_le _
      exact (triNum_strictMono.monotone h).trans
        (Nat.findGreatest_spec (P := fun k => triNum k ≤ N + 2) (Nat.zero_le _) h₀)
  constructor
  · let L := Nat.log2 (m + 10)
    by_cases hL : 5 ≤ L
    · have hpow : (2 : ℕ) ^ L ≤ m + 10 := by
        rw [show L = Nat.log 2 (m + 10) by exact Nat.log2_eq_log_two]
        exact Nat.pow_log_le_self _ (by omega)
      have ht := hm.mpr (show 2 ^ L - 10 ≤ m by omega)
      exact (eulerCube2_covers_iff N L).mp
        (coverage_mono (by omega) (eulerCube2_coverage_upper L hL))
    · exact le_trans (by omega : L ≤ 5) hU
  · have hc := (eulerCube2_covers_iff N U).mpr le_rfl
    have ht := (eulerCube2_coverage_threshold N U hU).1 hc
    have hi := hm.mp (show triNum (2 ^ U - 18) ≤ N + 2 by omega)
    rw [Nat.log2_eq_log_two]
    exact Nat.le_log_of_pow_le (by decide) (by omega)

private theorem coverage_lower_log {N : ℕ} (hN : 251 ≤ N) :
    (1 / 2 : ℝ) * Real.logb 2 N - 1 / 2 < eulerCubeCoverage N := by
  let U := eulerCubeCoverage N
  have hU : 5 ≤ U := coverage_at_least_five hN
  have ht : N < triNum (2 ^ (U + 1) - 10) - 2 := by
    by_contra h
    have hc := coverage_mono (le_of_not_gt h) (eulerCube2_coverage_upper (U + 1) (by omega))
    have := (eulerCube2_covers_iff N (U + 1)).mp hc
    omega
  have hgeom : N < 2 ^ (2 * U + 1) := by
    have := ht.trans (cover_upper_lt_pow (U + 1) (by omega))
    rwa [show 2 * (U + 1) - 1 = 2 * U + 1 by omega] at this
  have hlog := Real.logb_lt_logb (by norm_num : (1 : ℝ) < 2)
    (show (0 : ℝ) < N by exact_mod_cast (show 0 < N by omega))
    (show (N : ℝ) < (2 : ℝ) ^ (2 * U + 1) by exact_mod_cast hgeom)
  rw [logb_two_pow] at hlog
  push_cast at hlog
  change _ < (U : ℝ)
  linarith

/-- The explicit logarithmic bounds from the triangular threshold estimates, valid
for every prefix of at least 251 digits. -/
theorem eulerCube2_coverage_sharp_bounds (N : ℕ) (hN : 251 ≤ N) :
    (1 / 2 : ℝ) * Real.logb 2 N - 1 / 2 < eulerCubeCoverage N ∧
      (eulerCubeCoverage N : ℝ) ≤ (1 / 2 : ℝ) * Real.logb 2 N + 1 / 2 + 18 / Real.sqrt N := by
  refine ⟨coverage_lower_log hN, ?_⟩
  let U := eulerCubeCoverage N
  change (U : ℝ) ≤ _
  have hU : 5 ≤ U := coverage_at_least_five hN
  let A := (2 : ℝ) ^ U
  let B := Real.sqrt (2 * (N : ℝ))
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hBpos : 0 < B := Real.sqrt_pos_of_pos (by positivity)
  have hApos : 0 < A := by positivity
  have hAB : A ≤ B + 88 / 5 := by
    have hsq : (A - 88 / 5) ^ 2 ≤ 2 * (N : ℝ) := by
      by_cases h5 : U = 5
      · have hA : A = 32 := by norm_num [A, h5]
        have hNZ : (251 : ℝ) ≤ N := by exact_mod_cast hN
        rw [hA]
        linarith
      · let n := (2 : ℕ) ^ U - 18
        have hpow : 64 ≤ (2 : ℕ) ^ U := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : 6 ≤ U)
        have hn : n + 18 = (2 : ℕ) ^ U := by dsimp [n]; omega
        have hnA : (n : ℝ) + 18 = A := by
          change (n : ℝ) + 18 = (2 : ℝ) ^ U
          exact_mod_cast hn
        have hnZ : (46 : ℝ) ≤ n := by exact_mod_cast (show 46 ≤ n by dsimp [n]; omega)
        have hc := (eulerCube2_covers_iff N U).mpr le_rfl
        have ht := (eulerCube2_coverage_threshold N U hU).1 hc
        have htN : (triNum n : ℝ) ≤ N + 2 := by
          change triNum n - 2 ≤ N at ht
          exact_mod_cast (show triNum n ≤ N + 2 by omega)
        have htZ : 2 * (triNum n : ℝ) = (n : ℝ) * ((n : ℝ) + 1) := by
          exact_mod_cast two_mul_triNum n
        rw [← hnA]
        nlinarith only [hnZ, htN, htZ]
    have hs := Real.le_sqrt_of_sq_le hsq
    dsimp [B]
    linarith
  have hBsq : B ^ 2 = 2 * (N : ℝ) := Real.sq_sqrt (by positivity)
  have hBLog : Real.logb 2 B = 1 / 2 + (1 / 2 : ℝ) * Real.logb 2 N := by
    have h := Real.logb_pow 2 B 2
    rw [hBsq, Real.logb_mul (by norm_num) hNpos.ne', Real.logb_self_eq_one (by norm_num)] at h
    norm_num at h
    linarith
  have hlog := Real.logb_le_logb_of_le (by norm_num : (1 : ℝ) < 2) hApos hAB
  change Real.logb 2 ((2 : ℝ) ^ U) ≤ _ at hlog
  have he : B + 88 / 5 = B * (1 + (88 / 5 : ℝ) / B) := by field_simp
  have hpos : 0 < 1 + (88 / 5 : ℝ) / B := by positivity
  rw [logb_two_pow, he, Real.logb_mul hBpos.ne' hpos.ne', hBLog] at hlog
  have hln : (0 : ℝ) < Real.log 2 := Real.log_pos (by norm_num)
  have hdelta : Real.logb 2 (1 + (88 / 5 : ℝ) / B) ≤ (88 / 5 : ℝ) / B / Real.log 2 := by
    unfold Real.logb
    exact div_le_div_of_nonneg_right (by linarith [Real.log_le_sub_one_of_pos hpos]) hln.le
  have hcoeff : (88 / 5 : ℝ) / (Real.sqrt 2 * Real.log 2) ≤ 18 := by
    have hs : (1.414 : ℝ) ≤ Real.sqrt 2 := Real.le_sqrt_of_sq_le (by norm_num)
    have hlog₂ : (0.693 : ℝ) ≤ Real.log 2 := by linarith [Real.log_two_gt_d9]
    rw [div_le_iff₀ (by positivity)]
    nlinarith [mul_le_mul hs hlog₂ (by norm_num) (by positivity)]
  have hdelta' : (88 / 5 : ℝ) / B / Real.log 2 ≤ 18 / Real.sqrt N := by
    rw [div_div, show B = Real.sqrt 2 * Real.sqrt N from Real.sqrt_mul (by norm_num) _,
      show Real.sqrt 2 * Real.sqrt N * Real.log 2 = (Real.sqrt 2 * Real.log 2) * Real.sqrt N by ring,
      ← div_div]
    exact div_le_div_of_nonneg_right hcoeff (Real.sqrt_nonneg _)
  linarith

/-- Uniform logarithmic bounds valid at every prefix length `N` (informative for `N ≥ 1`;
at `N = 0`, `eulerCubeCoverage 0 = 0` and Lean's `Real.logb 2 0 = 0`). -/
theorem eulerCube2_coverage_bounds (N : ℕ) :
    (1 / 2 : ℝ) * Real.logb 2 N - 4 < eulerCubeCoverage N ∧
      (eulerCubeCoverage N : ℝ) ≤ (1 / 2 : ℝ) * Real.logb 2 N + 4 := by
  rcases Nat.eq_zero_or_pos N with rfl | hN
  · have hU : eulerCubeCoverage 0 = 0 :=
      Nat.eq_zero_of_le_zero (coverage_width_le ((eulerCube2_covers_iff 0 _).mpr le_rfl))
    rw [hU]
    simp [Real.logb]
  by_cases h : 251 ≤ N
  · obtain ⟨hl, hu⟩ := eulerCube2_coverage_sharp_bounds N h
    have hn : (225 : ℝ) ≤ N := by exact_mod_cast (show 225 ≤ N by omega)
    have hs : (15 : ℝ) ≤ Real.sqrt N := Real.le_sqrt_of_sq_le (by linarith)
    have hquot : (18 : ℝ) / Real.sqrt N ≤ 2 := by
      rw [div_le_iff₀ (by linarith)]
      linarith
    constructor <;> linarith
  · have hU : eulerCubeCoverage N < 5 := by
      by_contra hU
      have hc := (eulerCube2_covers_iff N 5).mpr (by omega)
      have hn := (eulerCube2_coverage_exact_small N 5 (by decide) (by decide)).mp hc
      exact h hn
    have hNreal : (0 : ℝ) < N := by exact_mod_cast hN
    have hlog := Real.logb_lt_logb (by norm_num : (1 : ℝ) < 2) hNreal
      (show (N : ℝ) < (2 : ℝ) ^ (8 : ℕ) by exact_mod_cast (show N < 2 ^ 8 by omega))
    have hlog₀ : 0 ≤ Real.logb 2 N := Real.logb_nonneg (by norm_num) (by exact_mod_cast hN)
    have hU' : (eulerCubeCoverage N : ℝ) ≤ 4 := by
      exact_mod_cast (show eulerCubeCoverage N ≤ 4 by omega)
    have hU₀ : (0 : ℝ) ≤ eulerCubeCoverage N := by positivity
    rw [logb_two_pow] at hlog
    norm_num at hlog
    constructor <;> linarith

/-- The fully covered width differs from half the base-two logarithm by at most four. -/
theorem eulerCube2_coverage_bounded_error (N : ℕ) :
    |(eulerCubeCoverage N : ℝ) - (1 / 2 : ℝ) * Real.logb 2 N| ≤ 4 := by
  obtain ⟨hl, hr⟩ := eulerCube2_coverage_bounds N
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- The asymptotic growth rate of the largest fully covered width is one half. -/
theorem eulerCube2_coverage_rate :
    Tendsto (fun N : ℕ => (eulerCubeCoverage N : ℝ) / Real.logb 2 N) atTop (𝓝 (1 / 2)) := by
  have hlog : Tendsto (fun N : ℕ => Real.logb 2 (N : ℝ)) atTop atTop :=
    (Real.tendsto_logb_atTop (by norm_num : (1 : ℝ) < 2)).comp tendsto_natCast_atTop_atTop
  refine tendsto_iff_norm_sub_tendsto_zero.mpr
    (squeeze_zero' (Eventually.of_forall fun _ => norm_nonneg _) ?_ (hlog.const_div_atTop (4 : ℝ)))
  filter_upwards [hlog.eventually_gt_atTop 0] with N hN
  change 0 < Real.logb 2 (N : ℝ) at hN
  have heq : (eulerCubeCoverage N : ℝ) / Real.logb 2 N - 1 / 2 =
      ((eulerCubeCoverage N : ℝ) - (1 / 2 : ℝ) * Real.logb 2 N) / Real.logb 2 N := by
    field_simp
  rw [heq, Real.norm_eq_abs, abs_div, abs_of_pos hN]
  exact div_le_div_of_nonneg_right (eulerCube2_coverage_bounded_error N) hN.le

end NormalityChecker.EulerCubeCoverage
