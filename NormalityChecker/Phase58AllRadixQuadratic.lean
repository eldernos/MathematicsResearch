module

public import NormalityChecker.Phase57QuadraticFamily
import all NormalityChecker.Phase57QuadraticFamily
import NormalityChecker.Phase56Quadratic2320
import NormalityChecker.ConstraintSynthesis

/-!
# Nonzero digits of real quadratic roots in every integer radix

The index zero of the coefficient sequence is unused. Pair intervals and carry sums
refer to columns strictly after the left endpoint and through the right endpoint.
-/

open Filter Finset Real
open scoped BigOperators Topology

@[expose] public section

namespace NormalityChecker.Phase58AllRadixQuadratic

open ClassicalDigitBounds SimpleNormalityKernel Phase57QuadraticFamily

/-- One-based greedy radix digits, with a zero coefficient at index zero. -/
noncomputable def radixCoeff (b : ℕ) (x : ℝ) : ℕ → ℤ
  | 0 => 0
  | n + 1 => wordAt b 1 x n

/-- The indicator sequence of the nonzero digits. -/
def supportCoeff (a : ℕ → ℤ) (i : ℕ) : ℤ := if a i = 0 then 0 else 1

/-- Integer carries of the equation \(y^2+By=C\). -/
def radixCarry (b : ℕ) (B C : ℤ) (a : ℕ → ℤ) : ℕ → ℤ
  | 0 => C
  | m + 1 => (b : ℤ) * radixCarry b B C a m - squareCoefficient a (m + 1) - B * a (m + 1)

def radixBase (b : ℕ) : ℕ := if b % 2 = 0 then 2 else 1

def radixDepth (b : ℕ) : ℕ := if b % 2 = 0 then 1 else 2

def windowCharge (b L : ℕ) : ℕ :=
  radixBase b * (b - 1) * (∑ j ∈ Icc 1 L, j * b ^ (j - 1))

def postRunBump (b L : ℕ) : ℕ :=
  min (radixBase b * (b - 1) * b ^ L)
    (radixBase b * (b ^ (L + 1) - 1) - 2 * (b - 1)^2)

def pairNum (b L D : ℕ) : ℕ := 2 * (b - 1) * (radixBase b * b ^ L + D)

def pairDen (b L D : ℕ) : ℕ :=
  (b - 1) * (2 * (b - 1) + windowCharge b L + D * L)

/-- Error coefficient for the integer-scaled interval inequality. -/
def pairError (b L D : ℕ) (B : ℤ) : ℤ :=
  let k : ℤ := (b : ℤ) - 1
  let G : ℤ := (radixBase b : ℤ) * (b : ℤ)^L + D
  let Q : ℤ := (windowCharge b L : ℤ) + (D : ℤ) * L
  let V : ℤ := (b : ℤ) * (k + b + B) + B * k
  k * (Q + 6 * G * (L + 2 : ℕ)) + 2 * V

noncomputable def radixK (b : ℕ) : ℝ :=
  let L := radixDepth b
  let D := postRunBump b L
  (pairNum b L D : ℝ) / pairDen b L D

/-- Ordered nonzero pairs with sum in \((u,v]\). -/
def pairInterval (a : ℕ → ℤ) (u v : ℕ) : ℤ :=
  intervalPairMass (supportCoeff a) u v

/-- Strict-threshold forms of the lower and upper limit bounds. -/
def sqrtCountBounds (K : ℝ) (A : ℕ → ℕ) : Prop :=
  (∀ c : ℝ, c < Real.sqrt K →
    ∀ᶠ N : ℕ in atTop, c * Real.sqrt N < (A N : ℝ)) ∧
  (∀ c : ℝ, c < 2 * Real.sqrt (K / Real.pi) →
    ∃ᶠ N : ℕ in atTop, c * Real.sqrt N < (A N : ℝ))

private theorem coeff_bounds {b : ℕ} (hb : 2 ≤ b) (y : ℝ) (i : ℕ) :
    0 ≤ radixCoeff b y i ∧ radixCoeff b y i ≤ (b : ℤ) - 1 := by
  cases i with
  | zero => simp only [radixCoeff]; omega
  | succ i =>
    have h := wordAt_lt (b := b) (by omega) 1 y i
    simp only [pow_one] at h
    simp only [radixCoeff]
    omega

private theorem coeff_support_eq (b : ℕ) (y : ℝ) (N : ℕ) :
    binaryOnes (supportCoeff (radixCoeff b y)) N = (nonzeroCount b y N : ℤ) := by
  classical
  rw [nonzeroCount, digitCount_int_eq_sum]
  simp only [binaryOnes, supportCoeff, radixCoeff, Int.natCast_eq_zero]
  apply sum_congr rfl
  intro i _
  by_cases h : wordAt b 1 y i = 0 <;> simp [h]

private theorem radix_step (b : ℕ) (y : ℝ) (n : ℕ) :
    shift b y (n + 1) = b * shift b y n - (radixCoeff b y (n + 1) : ℝ) := by
  rw [ConstraintSynthesis.shift_succ_eq_fract_mul, Int.fract]
  congr 1
  have hfloor := Int.natCast_floor_eq_floor (show 0 ≤ (b : ℝ) * shift b y n from
    mul_nonneg (by positivity) (Int.fract_nonneg _))
  simp only [radixCoeff, wordAt, pow_one]
  exact congrArg (fun k : ℤ => (k : ℝ)) hfloor.symm

private theorem radix_digit_hasSum {b : ℕ} (hb : 2 ≤ b)
    {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1) :
    HasSum (fun n : ℕ => (radixCoeff b y n : ℝ) / (b : ℝ) ^ n) y := by
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hq : (1 : ℝ) / b < 1 := (div_lt_one (by positivity)).mpr hb'
  let f (n : ℕ) := (radixCoeff b y n : ℝ) / (b : ℝ) ^ n
  have hs : Summable f := by
    refine Summable.of_nonneg_of_le ?_ ?_
      ((summable_geometric_of_lt_one (by positivity : 0 ≤ (1 : ℝ) / b) hq).mul_left ((b : ℝ) - 1))
    · intro n
      exact div_nonneg (by exact_mod_cast (coeff_bounds hb y n).1) (by positivity)
    · intro n
      rw [div_pow, one_pow, mul_one_div]
      exact div_le_div_of_nonneg_right (by exact_mod_cast (coeff_bounds hb y n).2) (by positivity)
  have he (N : ℕ) : ∑ n ∈ range (N + 1), f n =
      y - shift b y N / (b : ℝ) ^ N := by
    induction N with
    | zero =>
      have hfloor : ⌊y⌋ = 0 := Int.floor_eq_zero_iff.mpr ⟨hy₀, hy₁⟩
      simp [f, radixCoeff, shift, Int.fract, hfloor]
    | succ N ih =>
      rw [sum_range_succ, ih, radix_step, pow_succ]
      dsimp [f]
      rw [pow_succ]
      field_simp
      ring
  have hrem : Tendsto (fun N : ℕ => shift b y N / (b : ℝ) ^ N) atTop (𝓝 0) := by
    apply squeeze_zero (fun n => div_nonneg (Int.fract_nonneg _) (by positivity))
      (fun n => div_le_div_of_nonneg_right (Int.fract_lt_one _).le (by positivity))
    simpa [div_pow] using tendsto_pow_atTop_nhds_zero_of_lt_one
      (by positivity : 0 ≤ (1 : ℝ) / b) hq
  have hpref := hs.hasSum.tendsto_sum_nat.comp (tendsto_add_atTop_nat 1)
  have hpref' : Tendsto (fun N => ∑ n ∈ range (N + 1), f n) atTop (𝓝 y) := by
    simpa only [he, sub_zero] using tendsto_const_nhds.sub hrem
  have ht := tendsto_nhds_unique hpref hpref'
  simpa only [ht] using hs.hasSum

private theorem radix_convolution_hasSum {b : ℕ} (hb : 2 ≤ b) {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n)
    {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / (b : ℝ) ^ n) y) :
    HasSum (fun n : ℕ => (squareCoefficient a n : ℝ) / (b : ℝ) ^ n) (y * y) := by
  let f (n : ℕ) := (a n : ℝ) / (b : ℝ) ^ n
  have hf : Summable f := hy.summable
  have hb' : (0 : ℝ) < b := by positivity
  have hf' : Summable (fun n => ‖f n‖) := by
    have h (n : ℕ) : ‖f n‖ = f n := Real.norm_of_nonneg
      (div_nonneg (by exact_mod_cast ha n) (pow_nonneg hb'.le _))
    simpa only [h] using hf
  have hm := summable_sum_mul_antidiagonal_of_summable_norm' hf' hf hf' hf
  have ht := tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hf' hf'
  rw [hy.tsum_eq] at ht
  have he (n : ℕ) : (∑ p ∈ antidiagonal n, f p.1 * f p.2) =
      (squareCoefficient a n : ℝ) / (b : ℝ) ^ n := by
    rw [squareCoefficient, Int.cast_sum, sum_div]
    apply sum_congr rfl
    intro p hp
    dsimp [f]
    rw [Int.cast_mul, div_mul_div_comm, ← pow_add, mem_antidiagonal.mp hp]
  have hh := hm.hasSum
  rw [← ht] at hh
  simpa only [he] using hh

private theorem radix_digit_tail {b : ℕ} (hb : 2 ≤ b) (y : ℝ) (k : ℕ) :
    HasSum (fun j : ℕ => (radixCoeff b y (k + j + 1) : ℝ) / (b : ℝ) ^ (j + 1))
      (shift b y k) := by
  have ht := (hasSum_nat_add_iff' 1).mpr
    (radix_digit_hasSum hb (y := shift b y k) (Int.fract_nonneg _) (Int.fract_lt_one _))
  have hs (j : ℕ) : shift b (shift b y k) j = shift b y (k + j) := by
    change shift b (Int.fract ((b : ℝ) ^ k * y)) j = _
    rw [shift_fract_phase]
    exact shift_mul_phase b k j y
  simpa only [sum_range_one, radixCoeff, Int.cast_zero, zero_div, sub_zero, wordAt, hs] using ht

private theorem radix_carry_tail {b : ℕ} (hb : 2 ≤ b) {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (he : y ^ 2 + (B : ℝ) * y = C) (k : ℕ) :
    HasSum (fun j : ℕ => ((squareCoefficient (radixCoeff b y) (k + j + 1) : ℝ) +
      (B : ℝ) * (radixCoeff b y (k + j + 1) : ℝ)) / (b : ℝ) ^ (j + 1))
      (radixCarry b B C (radixCoeff b y) k : ℝ) := by
  let a := radixCoeff b y
  let f (n : ℕ) := ((squareCoefficient a n : ℝ) + (B : ℝ) * (a n : ℝ)) / (b : ℝ) ^ n
  have hd := radix_digit_hasSum hb hy₀ hy₁
  have hf : HasSum f (C : ℝ) := by
    convert (radix_convolution_hasSum hb (fun n => (coeff_bounds hb y n).1) hd).add
      (hd.mul_left (B : ℝ)) using 1
    · funext n
      dsimp only [f, a]
      ring
    · linarith
  have hzero : f 0 = 0 := by simp [f, a, squareCoefficient, radixCoeff]
  have hprefix (k : ℕ) : (radixCarry b B C a k : ℝ) =
      (b : ℝ) ^ k * ((C : ℝ) - ∑ n ∈ range (k + 1), f n) := by
    induction k with
    | zero => simp [radixCarry, hzero]
    | succ k ih =>
      rw [sum_range_succ, radixCarry, Int.cast_sub, Int.cast_sub, Int.cast_mul, Int.cast_mul,
        Int.cast_natCast, ih, pow_succ]
      have hterm : (b : ℝ) ^ k * b * f (k + 1) =
          (squareCoefficient a (k + 1) : ℝ) + (B : ℝ) * (a (k + 1) : ℝ) := by
        dsimp only [f]
        rw [pow_succ, mul_div_cancel₀ _ (by positivity)]
      linear_combination hterm
  change HasSum _ (radixCarry b B C a k : ℝ)
  rw [hprefix]
  have ht := ((hasSum_nat_add_iff' (k + 1)).mpr hf).mul_left ((b : ℝ) ^ k)
  convert ht using 1
  funext j
  dsimp [f]
  rw [show j + (k + 1) = k + j + 1 by omega,
    show k + j + 1 = k + (j + 1) by omega, pow_add]
  field_simp
  ring

private theorem support_bounds (a : ℕ → ℤ) (i : ℕ) :
    0 ≤ supportCoeff a i ∧ supportCoeff a i ≤ 1 := by
  by_cases h : a i = 0 <;> simp [supportCoeff, h]

private theorem weighted_square_le {b : ℕ} (hb : 2 ≤ b) (y : ℝ) (n : ℕ) :
    squareCoefficient (radixCoeff b y) n ≤
      ((b : ℤ) - 1)^2 * squareCoefficient (supportCoeff (radixCoeff b y)) n := by
  rw [squareCoefficient, squareCoefficient, mul_sum]
  apply sum_le_sum
  intro p _
  by_cases h₁ : radixCoeff b y p.1 = 0
  · simp [h₁, supportCoeff]
  by_cases h₂ : radixCoeff b y p.2 = 0
  · simp [h₂, supportCoeff]
  simp only [supportCoeff, h₁, h₂, ite_false, mul_one]
  rw [pow_two]
  exact mul_le_mul (coeff_bounds hb y p.1).2 (coeff_bounds hb y p.2).2
    (coeff_bounds hb y p.2).1 (by omega)

private theorem support_square_le {a : ℕ → ℤ} (h₀ : a 0 = 0) (n j : ℕ) :
    squareCoefficient (supportCoeff a) (n + j) ≤ binaryOnes (supportCoeff a) n + j :=
  squareCoefficient_le_ones_add (by simp [supportCoeff, h₀]) (support_bounds a) n j

/-- All integer carries of the positive normalized quadratic are positive and
bounded linearly by the preceding nonzero count. -/
theorem radixCarry_bounds {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C) (m : ℕ) :
    1 ≤ radixCarry b B C (radixCoeff b y) m ∧
      radixCarry b B C (radixCoeff b y) m ≤
        ((b : ℤ) - 1) * (nonzeroCount b y m : ℤ) + (b : ℤ) + B := by
  let a := radixCoeff b y
  let A : ℝ := nonzeroCount b y m
  let q : ℝ := 1 / (b : ℝ)
  have hb₁ : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hb₀ : (0 : ℝ) < b := by positivity
  have hq₀ : 0 ≤ q := by positivity
  have hq₁ : q < 1 := (div_lt_one hb₀).mpr hb₁
  have ht := radix_carry_tail hb hy₀ hy₁ he m
  have hBr : (0 : ℝ) < B := by exact_mod_cast hB
  have hd := (radix_digit_tail hb y m).mul_left (B : ℝ)
  have hl : (B : ℝ) * shift b y m ≤ (radixCarry b B C a m : ℝ) := by
    rw [← hd.tsum_eq, ← ht.tsum_eq]
    apply hd.summable.tsum_le_tsum _ ht.summable
    intro j
    rw [← mul_div_assoc]
    apply div_le_div_of_nonneg_right _ (by positivity)
    exact le_add_of_nonneg_left (by exact_mod_cast
      (squareCoefficient_nonneg (fun n => (coeff_bounds hb y n).1) (m + j + 1)))
  have hphase : 0 < shift b y m := lt_of_le_of_ne (Int.fract_nonneg _)
    (shift_ne_zero (by omega) hy m).symm
  have hp : 0 < radixCarry b B C a m := by
    exact_mod_cast (mul_pos hBr hphase |>.trans_le hl)
  have hg := hasSum_geometric_of_lt_one hq₀ hq₁
  have hj := hasSum_coe_mul_geometric_of_norm_lt_one
    (r := q) (by simpa [Real.norm_of_nonneg hq₀] using hq₁)
  have hsum : HasSum
      (fun j : ℕ => ((b : ℝ) - 1)^2 * (A + (j + 1 : ℕ)) / (b : ℝ) ^ (j + 1))
      (((b : ℝ) - 1) * A + b) := by
    have H := ((hasSum_nat_add_iff' 1).mpr ((hg.mul_left A).add hj)).mul_left (((b : ℝ) - 1)^2)
    convert H using 1
    · funext j
      simp only [q, div_pow, one_pow, Nat.cast_add, Nat.cast_one]
      ring
    · simp only [q, sum_range_one, Nat.cast_zero, pow_zero, mul_one, add_zero]
      field_simp
      ring
  have hmajor := hsum.add hd
  have hu : (radixCarry b B C a m : ℝ) ≤ ((b : ℝ) - 1) * A + b + (B : ℝ) * shift b y m := by
    rw [← ht.tsum_eq, ← hmajor.tsum_eq]
    apply ht.summable.tsum_le_tsum _ hmajor.summable
    intro j
    rw [← mul_div_assoc, ← add_div]
    apply div_le_div_of_nonneg_right _ (by positivity)
    apply add_le_add_left
    have h := support_square_le (a := a) rfl m (j + 1)
    rw [coeff_support_eq] at h
    have h' := mul_le_mul_of_nonneg_left h (sq_nonneg ((b : ℤ) - 1))
    have h'' := (weighted_square_le hb y (m + j + 1)).trans (by
      simpa only [Nat.add_assoc] using h')
    change _ ≤ ((b : ℝ) - 1)^2 * ((nonzeroCount b y m : ℝ) + (j + 1 : ℕ))
    exact_mod_cast h''
  have hU : (radixCarry b B C a m : ℝ) ≤ ((b : ℝ) - 1) * A + b + B :=
    hu.trans (add_le_add_right (mul_le_of_le_one_right hBr.le (Int.fract_lt_one _).le) _)
  change 1 ≤ radixCarry b B C a m ∧ _
  refine ⟨by omega, ?_⟩
  dsimp only [A] at hU
  exact_mod_cast hU


private theorem int_mod_two_sq (a : ℤ) : a ^ 2 % 2 = a % 2 := by
  rw [pow_two, Int.mul_emod]
  have h : a % 2 = 0 ∨ a % 2 = 1 := by omega
  rcases h with h | h <;> simp [h]

/-- In an even radix only the linear digit term and the diagonal pair affect carry parity. -/
theorem radixCarry_mod_two {b m : ℕ} {a : ℕ → ℤ} {B C : ℤ}
    (hb : b % 2 = 0) (hm : 0 < m) :
    radixCarry b B C a m % 2 =
      (B * a m + if 2 ∣ m then a (m / 2) else 0) % 2 := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hm.ne'
  have hb' : (b : ℤ) % 2 = 0 := by exact_mod_cast hb
  rw [radixCarry, squareCoefficient_diagonal]
  have hmul : ((b : ℤ) * radixCarry b B C a n) % 2 = 0 := by
    rw [Int.mul_emod, hb', zero_mul, Int.zero_emod]
  simp only [Nat.succ_eq_add_one]
  split <;> rename_i h
  · have hs := int_mod_two_sq (a ((n + 1) / 2))
    omega
  · omega

theorem radixCarry_even_of_regular {b m : ℕ} {a : ℕ → ℤ} {B C : ℤ}
    (hb : b % 2 = 0) (hm : 0 < m) (hd : a m = 0)
    (hdiag : m % 2 = 0 → a (m / 2) % 2 = 0) :
    radixCarry b B C a m % 2 = 0 := by
  rw [radixCarry_mod_two hb hm, hd, mul_zero, zero_add]
  split
  · apply hdiag
    omega
  · rfl

/-- The nonzero diagonal contribution in a pair column. -/
def diagSupport (a : ℕ → ℤ) (m : ℕ) : ℤ :=
  if 2 ∣ m then supportCoeff a (m / 2) else 0

private theorem diagSupport_nonneg (a : ℕ → ℤ) (m : ℕ) : 0 ≤ diagSupport a m := by
  unfold diagSupport
  split <;> first | exact (support_bounds _ _).1 | rfl

private theorem diagSupport_sum_le {a : ℕ → ℤ} (h₀ : a 0 = 0) (N : ℕ) :
    (∑ n ∈ range N, diagSupport a (n + 1)) ≤ binaryOnes (supportCoeff a) (N / 2) := by
  simp only [diagSupport]
  rw [← sum_filter, ← ones_sum (a := supportCoeff a) (by simp [supportCoeff, h₀])]
  apply sum_le_sum_of_injOn (fun n : ℕ => (n + 1) / 2)
  · intro i hi j hj hij
    have hi' := (mem_filter.mp hi).2
    have hj' := (mem_filter.mp hj).2
    change (i + 1) / 2 = (j + 1) / 2 at hij
    omega
  · intro i hi
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hi
    have := mem_range.mp (mem_filter.mp hj).1
    exact mem_range.mpr (by omega)
  · intro i _
    rfl
  · intro i _ _
    exact (support_bounds _ _).1

/-- The number of unit carries through cut \(N\), including cut zero, in an even radix. -/
theorem radixCarry_one_count_le {b : ℕ} (hb : b % 2 = 0)
    (y : ℝ) (B C : ℤ) (N : ℕ) :
    ((range (N + 1)).filter (fun m => radixCarry b B C (radixCoeff b y) m = 1)).card ≤
      1 + nonzeroCount b y N + nonzeroCount b y (N / 2) := by
  let a := radixCoeff b y
  let f (m : ℕ) : ℤ := if radixCarry b B C a m = 1 then 1 else 0
  have hp (n : ℕ) : f (n + 1) ≤ supportCoeff a (n + 1) + diagSupport a (n + 1) := by
    have h₁ := (support_bounds a (n + 1)).1
    have h₂ := diagSupport_nonneg a (n + 1)
    by_cases h : radixCarry b B C a (n + 1) = 1
    · simp only [f, h, ite_true]
      by_contra! hlt
      have ha : a (n + 1) = 0 := by
        by_contra hn
        simp [supportCoeff, hn] at hlt
        omega
      have hd (he : (n + 1) % 2 = 0) : a ((n + 1) / 2) % 2 = 0 := by
        have hdiv : 2 ∣ n + 1 := by omega
        by_contra hn
        have hn' : a ((n + 1) / 2) ≠ 0 := fun h => hn (by simp [h])
        simp [ha, diagSupport, supportCoeff, hdiv, hn'] at hlt
      have hh := radixCarry_even_of_regular (B := B) (C := C) hb
        (show 0 < n + 1 by omega) ha hd
      rw [h] at hh
      norm_num at hh
    · simp only [f, h, ite_false]
      omega
  have hz : f 0 ≤ 1 := by simp only [f]; split <;> omega
  have hs := sum_le_sum (s := range N) fun n _ => hp n
  rw [sum_add_distrib] at hs
  change _ ≤ binaryOnes (supportCoeff a) N + _ at hs
  have hd := diagSupport_sum_le (a := a) rfl N
  rw [coeff_support_eq] at hs hd
  have hsum : (∑ n ∈ range (N + 1), f n) ≤
      1 + (nonzeroCount b y N : ℤ) + nonzeroCount b y (N / 2) := by
    rw [sum_range_succ']
    omega
  unfold f at hsum
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one] at hsum
  exact_mod_cast hsum

/-- Unordered nonzero pairs at a single column, with the diagonal counted once. -/
def unorderedColumn (a : ℕ → ℤ) (m : ℕ) : ℤ :=
  (∑ p ∈ (antidiagonal m).filter (fun p => p.1 < p.2),
    supportCoeff a p.1 * supportCoeff a p.2) + diagSupport a m

/-- Unordered nonzero pairs with sum in \((u,v]\). -/
def unorderedInterval (a : ℕ → ℤ) (u v : ℕ) : ℤ :=
  ∑ n ∈ Ico u v, unorderedColumn a (n + 1)

private theorem unordered_nonneg (a : ℕ → ℤ) (m : ℕ) : 0 ≤ unorderedColumn a m :=
  add_nonneg (sum_nonneg (fun _ _ => mul_nonneg (support_bounds _ _).1 (support_bounds _ _).1))
    (diagSupport_nonneg a m)

private theorem ordered_eq_unordered (a : ℕ → ℤ) (m : ℕ) :
    squareCoefficient (supportCoeff a) m = 2 * unorderedColumn a m - diagSupport a m := by
  rw [squareCoefficient_diagonal, unorderedColumn]
  unfold diagSupport
  split
  · have hs : supportCoeff a (m / 2) ^ 2 = supportCoeff a (m / 2) := by
      by_cases h : a (m / 2) = 0 <;> simp [supportCoeff, h]
    rw [hs]
    ring
  · ring

theorem pairInterval_unordered {b : ℕ} (y : ℝ) {u v N : ℕ} (hv : v ≤ N) :
    2 * unorderedInterval (radixCoeff b y) u v ≤
      pairInterval (radixCoeff b y) u v + nonzeroCount b y (N / 2) := by
  let a := radixCoeff b y
  have hdiag : (∑ n ∈ Ico u v, diagSupport a (n + 1)) ≤
      (nonzeroCount b y (N / 2) : ℤ) := by
    refine (sum_le_sum_of_subset_of_nonneg (t := range N) ?_
      (fun n _ _ => diagSupport_nonneg _ _)).trans ?_
    · intro n hn
      exact mem_range.mpr ((mem_Ico.mp hn).2.trans_le hv)
    · simpa only [a, coeff_support_eq] using (diagSupport_sum_le (a := a) rfl N)
  unfold unorderedInterval pairInterval intervalPairMass
  simp_rw [ordered_eq_unordered]
  rw [mul_sum, sum_sub_distrib, ← mul_sum]
  linarith

theorem pairInterval_eq_prefix_sub (a : ℕ → ℤ) {u v : ℕ} (huv : u ≤ v) :
    pairInterval a u v = binaryPairs (supportCoeff a) v - binaryPairs (supportCoeff a) u :=
  sum_Ico_eq_sub _ huv

private theorem sum_Ioc_as_Ico (f : ℕ → ℤ) (u v : ℕ) :
    (∑ m ∈ Ioc u v, f m) = ∑ n ∈ Ico u v, f (n + 1) := by
  refine sum_bij (fun m _ => m - 1) ?_ ?_ ?_ ?_
  · intro m hm
    simp only [mem_Ioc, mem_Ico] at hm ⊢
    omega
  · intro m hm n hn he
    simp only [mem_Ioc] at hm hn
    omega
  · intro n hn
    refine ⟨n + 1, ?_, by omega⟩
    simp only [mem_Ioc, mem_Ico] at hn ⊢
    omega
  · intro m hm
    have hh := (mem_Ioc.mp hm).1
    rw [Nat.sub_add_cancel (by omega)]

private theorem weighted_column_le {b : ℕ} (hb : 2 ≤ b) (y : ℝ) (m : ℕ) :
    squareCoefficient (radixCoeff b y) m ≤
      2 * ((b : ℤ) - 1)^2 * unorderedColumn (radixCoeff b y) m := by
  refine (weighted_square_le hb y m).trans ?_
  rw [ordered_eq_unordered]
  have h := mul_nonneg (sq_nonneg ((b : ℤ) - 1)) (diagSupport_nonneg (radixCoeff b y) m)
  nlinarith only [h]


private def occupation (q : ℕ → ℤ) (m : ℕ) : ℤ := if q m = 0 then 0 else 1

private theorem occupation_nonneg (q : ℕ → ℤ) (m : ℕ) : 0 ≤ occupation q m := by
  unfold occupation
  split <;> decide

private theorem occupation_le {q : ℕ → ℤ} (hq : ∀ m, 0 ≤ q m) (m : ℕ) :
    occupation q m ≤ q m := by
  have hn := hq m
  unfold occupation
  split <;> omega

private def clipped (u v : ℕ) (f : ℕ → ℤ) (m : ℕ) : ℤ :=
  if m ∈ Ioc u v then f m else 0

private theorem clipped_nonneg {u v : ℕ} {f : ℕ → ℤ} (hf : ∀ m, 0 ≤ f m) (m : ℕ) :
    0 ≤ clipped u v f m := by
  unfold clipped
  split <;> first | exact hf _ | rfl

private theorem sum_back_le {u v : ℕ} {f : ℕ → ℤ} (hf : ∀ m, 0 ≤ f m) (o : ℕ) :
    (∑ m ∈ Ioc u v, clipped u v f (m - o)) ≤ ∑ m ∈ Ioc u v, f m := by
  simp only [clipped]
  rw [← sum_filter]
  apply sum_le_sum_of_injOn (fun m : ℕ => m - o)
  · intro i hi j hj hij
    have hi' := mem_Ioc.mp (mem_filter.mp hi).2
    have hj' := mem_Ioc.mp (mem_filter.mp hj).2
    change i - o = j - o at hij
    omega
  · intro i hi
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hi
    exact (mem_filter.mp hj).2
  · intro i _
    rfl
  · intro i _ _
    exact hf i

private theorem sum_back_range_le {u v : ℕ} {f : ℕ → ℤ} (hf : ∀ m, 0 ≤ f m)
    (d e : ℕ) :
    (∑ m ∈ Ioc u v, ∑ j ∈ range d, clipped u v f (m - (j + e))) ≤
      (d : ℤ) * ∑ m ∈ Ioc u v, f m := by
  rw [sum_comm]
  convert (sum_le_sum (s := range d) fun j _ => sum_back_le (u := u) (v := v) hf (j + e)) using 1
  simp

private theorem blocked_le_back {u v : ℕ} {f : ℕ → ℤ} (hf : ∀ m, 0 ≤ f m)
    (m d e : ℕ) [Decidable (∀ j ∈ range d, clipped u v f (m - (j + e)) = 0)] :
    (if ∀ j ∈ range d, clipped u v f (m - (j + e)) = 0 then (0 : ℤ) else 1)
      ≤ ∑ j ∈ range d, clipped u v f (m - (j + e)) := by
  split
  · exact sum_nonneg fun _ _ => clipped_nonneg hf _
  · rename_i h
    push Not at h
    obtain ⟨j, hj, hn⟩ := h
    have h₀ := clipped_nonneg (u := u) (v := v) hf (m - (j + e))
    exact (show (1 : ℤ) ≤ clipped u v f (m - (j + e)) by omega).trans
      (single_le_sum (fun _ _ => clipped_nonneg hf _) hj)

private theorem window_geom (b h : ℤ) (L : ℕ) :
    h + (∑ j ∈ range L, h * (b - 1) * b ^ j) = h * b ^ L := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [sum_range_succ, ← add_assoc, ih, pow_succ]
    ring

private theorem carry_empty_run {b : ℤ} {T r d : ℕ → ℤ}
    (hrec : ∀ n, T (n + 1) = b * T n - r (n + 1) - d (n + 1))
    {m k : ℕ} (hkm : k ≤ m)
    (hz : ∀ i < k, r (m - i) = 0 ∧ d (m - i) = 0) :
    T m = b ^ k * T (m - k) := by
  induction k generalizing m with
  | zero => simp
  | succ k ih =>
    have hm : m = (m - 1) + 1 := by omega
    have hzero : r m = 0 ∧ d m = 0 := by simpa using hz 0 (by omega)
    have hstep : T m = b * T (m - 1) := by
      nth_rw 1 [hm]
      rw [hrec, ← hm, hzero.1, hzero.2, sub_zero, sub_zero]
    have hprev := ih (m := m - 1) (by omega) (fun i hi => by
      rw [show m - 1 - i = m - (i + 1) by omega]
      exact hz (i + 1) (by omega))
    rw [hstep, hprev, show m - 1 - k = m - (k + 1) by omega, pow_succ]
    ring

private theorem window_sum_lower
    {b h D : ℤ} {L u v : ℕ} (hb : 1 ≤ b) (hh : 0 ≤ h) (hL : 1 ≤ L) (hD : 0 ≤ D)
    (hD₀ : D ≤ h * (b - 1) * b ^ L)
    (hD₁ : D = 0 ∨ D ≤ h * (b ^ (L + 1) - 1) - 2 * (b - 1)^2)
    {T r d q e : ℕ → ℤ} (hT : ∀ m, 0 ≤ T m) (hq : ∀ m, 0 ≤ q m)
    (he : ∀ m, 0 ≤ e m)
    (hregular : ∀ m, 0 < m → e m = 0 → h ≤ T m ∧ d m = 0)
    (hr : ∀ m, 0 ≤ r m ∧ r m ≤ 2 * (b - 1)^2 * q m)
    (hrec : ∀ n, T (n + 1) = b * T n - r (n + 1) - d (n + 1)) :
    let Γ := ∑ j ∈ range L, h * (b - 1) * b ^ j * (j + 1 : ℕ)
    let G := h * b ^ L + D
    (∑ m ∈ Ioc u v, T m) ≥ G * ((v - u : ℕ) : ℤ) -
      (Γ + D * L) * (∑ m ∈ Ioc u v, q m) -
      G * ((L + 1 : ℕ) + (L + 2 : ℕ) * (∑ m ∈ Ioc u v, e m)) := by
  classical
  dsimp only
  let I := Ioc u v
  let z := occupation q
  let E (m j o : ℕ) : Prop := ∀ i ∈ range j, clipped u v z (m - (i + o)) = 0
  let weight (j : ℕ) := h * (b - 1) * b ^ j
  -- The geometric increments telescope up to the longest empty window.
  let W (m : ℕ) := h + ∑ j ∈ range L, if E m (j + 1) 0 then weight j else 0
  let J (m : ℕ) : ℤ := if E m L 1 then 1 else 0
  let Good (m : ℕ) : Prop :=
    u + L + 1 < m ∧ ∀ i ∈ range (L + 2), clipped u v e (m - (i + 0)) = 0
  let M (m : ℕ) : ℤ := if Good m then 0 else 1
  let G := h * b ^ L + D
  let Γ := ∑ j ∈ range L, weight j * (j + 1 : ℕ)
  have hw (j : ℕ) : 0 ≤ weight j := by dsimp [weight]; positivity
  have hG : 0 ≤ G := by dsimp [G]; positivity
  have hΓ : 0 ≤ Γ := sum_nonneg fun j _ => mul_nonneg (hw j) (by positivity)
  have hWmax (m : ℕ) : W m ≤ h * b ^ L := by
    rw [← window_geom b h L]
    apply add_le_add_right
    apply sum_le_sum
    intro j _
    split <;> first | rfl | exact hw j
  have hE (m k j : ℕ) (hjk : j ≤ k) (hk : E m k 0) : E m j 0 :=
    fun i hi => hk i (mem_range.mpr ((mem_range.mp hi).trans_le hjk))
  have hwhere {m : ℕ} (hm : m ∈ I) (hg : Good m) (i : ℕ) (hi : i ≤ L + 1) :
      m - i ∈ Ioc u v := by
    have hmv := (mem_Ioc.mp hm).2
    exact mem_Ioc.mpr ⟨by have := hg.1; omega, by omega⟩
  have hreg {m : ℕ} (hm : m ∈ I) (hg : Good m) (i : ℕ) (hi : i ≤ L + 1) :
      h ≤ T (m - i) ∧ d (m - i) = 0 := by
    have h := hg.2 i (mem_range.mpr (by omega))
    simp only [Nat.add_zero, clipped, hwhere hm hg i hi, ite_true] at h
    exact hregular _ (by have := (mem_Ioc.mp (hwhere hm hg i hi)).1; omega) h
  have hWgood (m : ℕ) (hm : m ∈ I) (hg : Good m) :
      W m ≤ T m := by
    let lens := (range (L + 1)).filter (fun j => E m j 0)
    have hzero : 0 ∈ lens := by
      apply mem_filter.mpr
      exact ⟨mem_range.mpr (by omega), fun _ hi => by have := mem_range.mp hi; omega⟩
    let k := lens.max' ⟨0, hzero⟩
    have hk := mem_filter.mp (max'_mem lens ⟨0, hzero⟩)
    have hkL : k ≤ L := by have := mem_range.mp hk.1; omega
    have heq : (∑ j ∈ range L, if E m (j + 1) 0 then weight j else 0) =
        ∑ j ∈ range k, weight j := by
      rw [← sum_filter]
      congr 1
      ext j
      simp only [mem_filter, mem_range]
      constructor
      · intro ⟨hj, hjE⟩
        have hjmem : j + 1 ∈ lens := mem_filter.mpr ⟨mem_range.mpr (by omega), hjE⟩
        have hbnd : j + 1 ≤ k := le_max' lens _ hjmem
        omega
      · intro hj
        exact ⟨by omega, hE m k (j + 1) (by omega) hk.2⟩
    have hrun := carry_empty_run hrec (m := m) (k := k) (by have := hg.1; omega)
      (fun i hi => by
        have hz := hk.2 i (mem_range.mpr hi)
        simp only [Nat.add_zero, clipped, hwhere hm hg i (by omega), ite_true, z, occupation] at hz
        have hqi : q (m - i) = 0 := by split at hz <;> omega
        exact ⟨by have := hr (m - i); nlinarith only [this, hqi], (hreg hm hg i (by omega)).2⟩)
    dsimp only [W]
    rw [heq, window_geom, hrun]
    rw [mul_comm h]
    exact mul_le_mul_of_nonneg_left (hreg hm hg k (by omega)).1 (by positivity)
  have hlocal (m : ℕ) (hm : m ∈ I) :
      W m + D * J m ≤ T m + D * (q m - z m) + G * M m := by
    have hqz : 0 ≤ q m - z m := sub_nonneg.mpr (occupation_le hq m)
    have hWV := hWmax m
    have hJ : J m ≤ 1 := by dsimp [J]; split <;> omega
    by_cases hg : Good m
    · have hWT := hWgood m hm hg
      have hM : M m = 0 := by simp [M, hg]
      rw [hM, mul_zero, add_zero]
      by_cases hprev : E m L 1
      · have hJ₁ : J m = 1 := by simp [J, hprev]
        rw [hJ₁, mul_one]
        by_cases hDz : D = 0
        · simpa [hDz] using hWT
        have hrun := carry_empty_run hrec (m := m - 1) (k := L) (by have := hg.1; omega)
          (fun i hi => by
            rw [show m - 1 - i = m - (i + 1) by omega]
            have hz := hprev i (mem_range.mpr hi)
            simp only [clipped, hwhere hm hg (i + 1) (by omega), ite_true, z, occupation] at hz
            have hqi : q (m - (i + 1)) = 0 := by split at hz <;> omega
            exact ⟨by have := hr (m - (i + 1)); nlinarith only [this, hqi],
              (hreg hm hg (i + 1) (by omega)).2⟩)
        have hp : h * b ^ L ≤ T (m - 1) := by
          rw [hrun, show m - 1 - L = m - (L + 1) by omega, mul_comm h]
          exact mul_le_mul_of_nonneg_left (hreg hm hg (L + 1) (by omega)).1 (by positivity)
        have hmEq : m = (m - 1) + 1 := by have := hg.1; omega
        have hd₀ : d m = 0 := by simpa using (hreg hm hg 0 (by omega)).2
        have hstep : T m = b * T (m - 1) - r m := by
          nth_rw 1 [hmEq]
          rw [hrec, ← hmEq, hd₀, sub_zero]
        have hhigh : h * b ^ (L + 1) ≤ T m + r m := by
          rw [hstep, sub_add_cancel, pow_succ, ← mul_assoc, mul_comm (h * b ^ L)]
          exact mul_le_mul_of_nonneg_left hp (by omega)
        have hR := (hr m).2
        -- After an empty run, a zero or singleton column leaves a carry surplus.
        -- Multiple pairs instead pay the charge through their excess multiplicity.
        by_cases hq₀ : q m = 0
        · rw [hq₀, mul_zero] at hR
          have hdiff : h * b ^ (L + 1) = h * b ^ L + h * (b - 1) * b ^ L := by
            rw [pow_succ]
            ring
          rw [hdiff] at hhigh
          linarith only [hhigh, hR, hD₀, hWV, mul_nonneg hD hqz]
        · by_cases hq₁ : q m = 1
          · have hW₁ : W m = h := by
              dsimp only [W]
              have hz : z m = 1 := by simp [z, occupation, hq₀]
              have hnot (j : ℕ) : ¬ E m (j + 1) 0 := by
                intro he'
                have ht := he' 0 (mem_range.mpr (by omega))
                simp [clipped, show m ∈ Ioc u v from hm, hz] at ht
              simp [hnot]
            rw [hq₁, mul_one] at hR
            have hDup := hD₁.resolve_left hDz
            rw [hW₁]
            nlinarith only [hhigh, hR, hDup, mul_nonneg hD hqz]
          · have hpay : D ≤ D * (q m - z m) :=
              le_mul_of_one_le_right hD (by
                have hqn := hq m
                dsimp only [z, occupation]
                rw [ite_eq_right hq₀]
                omega)
            linarith only [hpay, hWT]
      · simp only [J, hprev, ite_false, mul_zero, add_zero]
        linarith only [hWT, mul_nonneg hD hqz]
    · have hM : M m = 1 := by simp [M, hg]
      rw [hM, mul_one]
      have hDJ := mul_le_mul_of_nonneg_left hJ hD
      simp only [mul_one] at hDJ
      dsimp only [G]
      linarith only [hDJ, hWV, hT m, mul_nonneg hD hqz]
  have hWsum : h * b ^ L * (I.card : ℤ) - Γ * (∑ m ∈ I, z m) ≤ ∑ m ∈ I, W m := by
    have hmiss (j : ℕ) :
        (∑ m ∈ I, if E m (j + 1) 0 then (0 : ℤ) else 1) ≤
          (j + 1 : ℕ) * (∑ m ∈ I, z m) := by
      exact (sum_le_sum (s := I) fun m _ =>
        blocked_le_back (u := u) (v := v) (occupation_nonneg q) m (j + 1) 0).trans
        (sum_back_range_le (u := u) (v := v) (occupation_nonneg q) (j + 1) 0)
    have hlocalW (m : ℕ) : h * b ^ L - W m =
        ∑ j ∈ range L, weight j * (if E m (j + 1) 0 then (0 : ℤ) else 1) := by
      rw [← window_geom b h L]
      change h + (∑ j ∈ range L, weight j) - W m = _
      dsimp only [W]
      rw [add_sub_add_left_eq_sub, ← sum_sub_distrib]
      exact sum_congr rfl (fun j _ => by split <;> simp_all)
    have hterm (j : ℕ) :
        (∑ m ∈ I, weight j * (if E m (j + 1) 0 then (0 : ℤ) else 1)) ≤
        (weight j * (j + 1 : ℕ)) * ∑ m ∈ I, z m := by
      rw [← mul_sum]
      simpa only [mul_assoc] using mul_le_mul_of_nonneg_left (hmiss j) (hw j)
    have hsum := sum_le_sum (s := range L) (fun j _ => hterm j)
    rw [← sum_mul] at hsum
    rw [← sum_comm (s := I) (t := range L)] at hsum
    simp_rw [← hlocalW] at hsum
    rw [sum_sub_distrib, sum_const, nsmul_eq_mul] at hsum
    change _ ≤ Γ * ∑ m ∈ I, z m at hsum
    linarith
  have hJsum : (I.card : ℤ) - (L : ℤ) * (∑ m ∈ I, z m) ≤ ∑ m ∈ I, J m := by
    have hmiss (m : ℕ) : 1 - J m ≤ ∑ j ∈ range L, clipped u v z (m - (j + 1)) := by
      have hbound : (if E m L 1 then (0 : ℤ) else 1) ≤
          ∑ j ∈ range L, clipped u v z (m - (j + 1)) :=
        blocked_le_back (u := u) (v := v) (occupation_nonneg q) m L 1
      dsimp only [J]
      by_cases h : E m L 1 <;> simp [h] at hbound ⊢ <;> exact hbound
    have hsum := (sum_le_sum (s := I) (fun m _ => hmiss m)).trans
      (sum_back_range_le (u := u) (v := v) (occupation_nonneg q) L 1)
    rw [sum_sub_distrib, sum_const, nsmul_eq_mul, mul_one] at hsum
    linarith
  have hMsum : (∑ m ∈ I, M m) ≤
      (L + 1 : ℕ) + (L + 2 : ℕ) * (∑ m ∈ I, e m) := by
    have hpoint (m : ℕ) : M m ≤ (if m ≤ u + L + 1 then (1 : ℤ) else 0) +
        ∑ j ∈ range (L + 2), clipped u v e (m - (j + 0)) := by
      have h₀ : 0 ≤ ∑ j ∈ range (L + 2), clipped u v e (m - (j + 0)) :=
        sum_nonneg (fun _ _ => clipped_nonneg he _)
      by_cases h₁ : m ≤ u + L + 1
      · simp only [M, Good, not_lt_of_ge h₁, false_and, ite_false, h₁, ite_true]
        omega
      · have h₂ : u + L + 1 < m := by omega
        simpa only [M, Good, h₂, true_and, h₁, ite_false, zero_add] using
          (blocked_le_back (u := u) (v := v) he m (L + 2) 0)
    have hearly : (∑ m ∈ I, if m ≤ u + L + 1 then (1 : ℤ) else 0) ≤ (L + 1 : ℕ) := by
      rw [← sum_filter, sum_const, nsmul_eq_mul, mul_one]
      have hsub : I.filter (fun m => m ≤ u + L + 1) ⊆ Ioc u (u + L + 1) :=
        fun _ hm => mem_Ioc.mpr ⟨(mem_Ioc.mp (mem_filter.mp hm).1).1, (mem_filter.mp hm).2⟩
      exact_mod_cast (card_le_card hsub).trans (by simp [Nat.card_Ioc]; omega)
    have hsum := sum_le_sum (s := I) (fun m _ => hpoint m)
    rw [sum_add_distrib] at hsum
    exact hsum.trans (add_le_add hearly (sum_back_range_le (u := u) (v := v) he (L + 2) 0))
  have hs := sum_le_sum (s := I) (fun m hm => hlocal m hm)
  simp only [sum_add_distrib, ← mul_sum, sum_sub_distrib] at hs
  have hJ' := mul_le_mul_of_nonneg_left hJsum hD
  have hM' := mul_le_mul_of_nonneg_left hMsum hG
  have hZ := sum_le_sum (s := I) (fun m _ => occupation_le hq m)
  have hchg : 0 ≤ Γ + D * (L : ℤ) - D := by
    have h₁ : 0 ≤ (L : ℤ) - 1 := by omega
    nlinarith only [hΓ, mul_nonneg hD h₁]
  have hZ' := mul_le_mul_of_nonneg_left hZ hchg
  have hcard : (I.card : ℤ) = ((v - u : ℕ) : ℤ) := by simp [I, Nat.card_Ioc]
  rw [← hcard]
  change _ ≥ G * (I.card : ℤ) - (Γ + D * L) * (∑ m ∈ I, q m) - _
  dsimp only [G] at hs hM' ⊢
  nlinarith only [hs, hWsum, hJ', hM', hZ']


private theorem cast_windowCharge (b L : ℕ) :
    (windowCharge b L : ℤ) =
      ∑ j ∈ range L, (radixBase b : ℤ) * ((b - 1 : ℕ) : ℤ) * (b : ℤ) ^ j * (j + 1 : ℕ) := by
  unfold windowCharge
  push_cast
  have hset : Icc 1 L = Ioc 0 L := by
    ext m
    simp only [mem_Icc, mem_Ioc]
    omega
  rw [hset, sum_Ioc_as_Ico, Nat.Ico_zero_eq_range, mul_sum]
  apply sum_congr rfl
  intro j _
  simp only [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one]
  ring

private def parityDefect (b : ℕ) (a : ℕ → ℤ) (m : ℕ) : ℤ :=
  if b % 2 = 0 ∧ 2 ∣ m ∧ a (m / 2) % 2 ≠ 0 then 1 else 0

private theorem parityDefect_bounds (b : ℕ) (a : ℕ → ℤ) (m : ℕ) :
    0 ≤ parityDefect b a m ∧ parityDefect b a m ≤ diagSupport a m := by
  unfold parityDefect
  split
  · rename_i hm
    have hn : a (m / 2) ≠ 0 := fun h => hm.2.2 (by simp [h])
    simp [diagSupport, hm.2.1, supportCoeff, hn]
  · exact ⟨le_rfl, diagSupport_nonneg a m⟩

private theorem digit_sum_le {b : ℕ} (hb : 2 ≤ b) (y : ℝ) {u v N : ℕ} (hv : v ≤ N) :
    (∑ n ∈ Ico u v, radixCoeff b y (n + 1)) ≤ ((b : ℤ) - 1) * nonzeroCount b y N := by
  let a := radixCoeff b y
  have hpoint (i : ℕ) : a i ≤ ((b : ℤ) - 1) * supportCoeff a i := by
    by_cases h : a i = 0
    · simp [h, supportCoeff]
    · simpa only [supportCoeff, h, ite_false, mul_one] using (coeff_bounds hb y i).2
  refine (sum_le_sum (fun n _ => hpoint (n + 1))).trans ?_
  rw [← mul_sum, ← coeff_support_eq]
  refine mul_le_mul_of_nonneg_left ?_ (by omega)
  exact sum_le_sum_of_subset_of_nonneg
    (fun n hn => mem_range.mpr ((mem_Ico.mp hn).2.trans_le hv))
    (fun n _ _ => (support_bounds a (n + 1)).1)

private theorem nonzero_mono (b : ℕ) (x : ℝ) : Monotone (nonzeroCount b x) := by
  intro i j hij
  have h := ones_mono (fun n => (support_bounds (radixCoeff b x) n).1) hij
  simp only [coeff_support_eq] at h
  exact_mod_cast h

/-- The integer-scaled interval pair-count bound, with error depending only on
the radix, the normalized linear coefficient and the window parameters. -/
theorem radix_pairInterval_explicit {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C)
    {L : ℕ} (hL : 1 ≤ L) {D : ℕ} (hD : D ≤ postRunBump b L) :
    0 ≤ pairError b L D B ∧ ∀ {u v N : ℕ}, u ≤ v → v ≤ N →
      (pairNum b L D : ℤ) * ((v : ℤ) - u) ≤
        (pairDen b L D : ℤ) * pairInterval (radixCoeff b y) u v +
        pairError b L D B * ((nonzeroCount b y N : ℤ) + 1) := by
  let a := radixCoeff b y
  let T := radixCarry b B C a
  let R := squareCoefficient a
  let q := unorderedColumn a
  let e (m : ℕ) := supportCoeff a m + parityDefect b a m
  let h : ℤ := radixBase b
  let k : ℤ := (b : ℤ) - 1
  let G : ℤ := h * (b : ℤ)^L + D
  let Q : ℤ := (windowCharge b L : ℤ) + (D : ℤ) * L
  let V : ℤ := (b : ℤ) * (k + b + B) + B * k
  let F : ℤ := k * (Q + 6 * G * (L + 2 : ℕ)) + 2 * V
  have hk : 0 ≤ k := by dsimp [k]; omega
  have hG : 0 ≤ G := by dsimp [G, h]; positivity
  have hQ : 0 ≤ Q := by dsimp [Q]; positivity
  have hV : 0 ≤ V := by dsimp [V]; positivity
  have hF : 0 ≤ F := by dsimp [F]; positivity
  refine ⟨hF, ?_⟩
  intro u v N huv hv
  let A : ℤ := nonzeroCount b y N
  let U := unorderedInterval a u v
  let P := pairInterval a u v
  let S := ∑ n ∈ Ico u v, T (n + 1)
  have hA : 0 ≤ A := by dsimp [A]; positivity
  have hT : ∀ m, 1 ≤ T m ∧ T m ≤ k * nonzeroCount b y m + b + B :=
    radixCarry_bounds hb hy hy₀ hy₁ hB he
  have he₀ (m : ℕ) : 0 ≤ e m :=
    add_nonneg (support_bounds a m).1 (parityDefect_bounds b a m).1
  have hregular (m : ℕ) (hm : 0 < m) (hcut : e m = 0) : h ≤ T m ∧ B * a m = 0 := by
    have hs := (support_bounds a m).1
    have hd := (parityDefect_bounds b a m).1
    have ha : a m = 0 := by
      by_contra hn
      change supportCoeff a m + parityDefect b a m = 0 at hcut
      simp [supportCoeff, hn] at hcut
      omega
    have hmin : h ≤ T m := by
      by_cases hEven : b % 2 = 0
      · have hdiag (hmEven : m % 2 = 0) : a (m / 2) % 2 = 0 := by
          have hdiv : 2 ∣ m := by omega
          by_contra hn
          simp [e, ha, parityDefect, supportCoeff, hEven, hdiv, hn] at hcut
        have hh : T m % 2 = 0 := radixCarry_even_of_regular hEven hm ha hdiag
        have hpos := (hT m).1
        simpa [h, radixBase, hEven] using (show (2 : ℤ) ≤ T m by omega)
      · simpa [h, radixBase, hEven] using (hT m).1
    exact ⟨hmin, by simp [ha]⟩
  have hD₀ : (D : ℤ) ≤ h * k * (b : ℤ)^L := by
    have hh := (le_min_iff.mp hD).1
    have hbk : ((b - 1 : ℕ) : ℤ) = k := by simp [k, Nat.cast_sub (by omega : 1 ≤ b)]
    simpa only [h, ← hbk, Nat.cast_mul, Nat.cast_pow] using (show (D : ℤ) ≤
      ((radixBase b * (b - 1) * b ^ L : ℕ) : ℤ) by exact_mod_cast hh)
  have hD₁ : (D : ℤ) = 0 ∨
      (D : ℤ) ≤ h * ((b : ℤ) ^ (L + 1) - 1) - 2 * k^2 := by
    by_cases hz : D = 0
    · exact Or.inl (by simp [hz])
    right
    have hh := (le_min_iff.mp hD).2
    have hpow : 1 ≤ b ^ (L + 1) := Nat.one_le_iff_ne_zero.mpr (pow_ne_zero _ (by omega))
    have hge : 2 * (b - 1)^2 ≤ radixBase b * (b ^ (L + 1) - 1) := by omega
    have hc : (D : ℤ) ≤ ((radixBase b * (b ^ (L + 1) - 1) - 2 * (b - 1)^2 : ℕ) : ℤ) := by
      exact_mod_cast hh
    push_cast [Nat.cast_sub hge, Nat.cast_sub hpow, Nat.cast_sub (by omega : 1 ≤ b)] at hc
    exact hc
  have hD₀' : (D : ℤ) ≤ h * ((b : ℤ) - 1) * (b : ℤ)^L := hD₀
  have hD₁' : (D : ℤ) = 0 ∨
      (D : ℤ) ≤ h * ((b : ℤ) ^ (L + 1) - 1) - 2 * ((b : ℤ) - 1)^2 := hD₁
  have hw := window_sum_lower (u := u) (v := v) (T := T) (r := R) (d := fun m => B * a m)
    (q := q) (e := e) (by omega : (1 : ℤ) ≤ b) (by dsimp [h]; positivity) hL
    (Int.natCast_nonneg D) hD₀' hD₁' (fun m => by have := (hT m).1; omega)
    (unordered_nonneg a) he₀ hregular
    (fun m => ⟨squareCoefficient_nonneg (fun n => (coeff_bounds hb y n).1) m,
      weighted_column_le hb y m⟩) (fun _ => rfl)
  simp only [sum_Ioc_as_Ico, Nat.cast_sub huv] at hw
  have hΓ : (∑ j ∈ range L, h * ((b : ℤ) - 1) * (b : ℤ) ^ j * (j + 1 : ℕ)) =
      (windowCharge b L : ℤ) := by
    simpa only [h, Nat.cast_sub (by omega : 1 ≤ b), Nat.cast_one] using (cast_windowCharge b L).symm
  rw [hΓ] at hw
  change G * ((v : ℤ) - u) - Q * U -
    G * ((L + 1 : ℕ) + (L + 2 : ℕ) * (∑ n ∈ Ico u v, e (n + 1))) ≤ S at hw
  have hhalf : (nonzeroCount b y (N / 2) : ℤ) ≤ A := by
    dsimp only [A]
    exact_mod_cast nonzero_mono b y (Nat.div_le_self N 2)
  have hE : (∑ n ∈ Ico u v, e (n + 1)) ≤ 2 * A := by
    have hsub : Ico u v ⊆ range N :=
      fun n hn => mem_range.mpr ((mem_Ico.mp hn).2.trans_le hv)
    have hfull : (∑ n ∈ Ico u v, e (n + 1)) ≤
        ∑ n ∈ range N, (supportCoeff a (n + 1) + diagSupport a (n + 1)) :=
      (sum_le_sum_of_subset_of_nonneg hsub (f := fun n => e (n + 1))
        (fun n _ _ => he₀ _)).trans
          (sum_le_sum (fun n _ => add_le_add_right (parityDefect_bounds b a (n + 1)).2 _))
    have hd := diagSupport_sum_le (a := a) rfl N
    rw [coeff_support_eq] at hd
    simp only [sum_add_distrib] at hfull
    change _ ≤ binaryOnes (supportCoeff a) N + _ at hfull
    rw [coeff_support_eq] at hfull
    linarith only [hfull, hd, hhalf]
  have hM := mul_le_mul_of_nonneg_left hE (show (0 : ℤ) ≤ (L + 2 : ℕ) by positivity)
  have hM' : ((L + 1 : ℕ) : ℤ) + (L + 2 : ℕ) * (∑ n ∈ Ico u v, e (n + 1)) ≤
      3 * (L + 2 : ℕ) * (A + 1) := by
    push_cast at hM ⊢
    nlinarith only [hM, hA, Int.natCast_nonneg L, mul_nonneg hA (Int.natCast_nonneg L)]
  have hW : G * ((v : ℤ) - u) ≤ S + Q * U + G * (3 * (L + 2 : ℕ) * (A + 1)) := by
    linarith only [hw, mul_le_mul_of_nonneg_left hM' hG]
  have hTel := sum_Ico_succ_sub T huv
  have hrec (n : ℕ) :
      R (n + 1) = k * T (n + 1) + (b : ℤ) * (T n - T (n + 1)) - B * a (n + 1) := by
    have hh : T (n + 1) = (b : ℤ) * T n - R (n + 1) - B * a (n + 1) := rfl
    dsimp only [k]
    linear_combination hh
  have hSumR : ∑ n ∈ Ico u v, R (n + 1) =
      k * S + (b : ℤ) * (T u - T v) - B * (∑ n ∈ Ico u v, a (n + 1)) := by
    simp_rw [hrec]
    rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum, hTel]
  have hBoundR : (∑ n ∈ Ico u v, R (n + 1)) ≤ k ^ 2 * P := by
    rw [show P = ∑ n ∈ Ico u v, squareCoefficient (supportCoeff a) (n + 1) from rfl, mul_sum]
    exact sum_le_sum (fun n _ => weighted_square_le hb y (n + 1))
  have hTv : T v ≤ k * A + b + B := by
    have hm : (nonzeroCount b y v : ℤ) ≤ A := by
      dsimp only [A]
      exact_mod_cast nonzero_mono b y hv
    linarith only [(hT v).2, mul_le_mul_of_nonneg_left hm hk]
  have hTu := (hT u).1
  have hBa := mul_le_mul_of_nonneg_left (digit_sum_le hb y (u := u) hv) hB.le
  have hbz : (0 : ℤ) ≤ b := by positivity
  have hBV : (b : ℤ) * (k * A + b + B) + B * (k * A) ≤ V * (A + 1) := by
    apply le_of_sub_nonneg
    have hnon := mul_nonneg (by positivity : 0 ≤ (b : ℤ) * (b + B)) hA
    dsimp only [V]
    nlinarith only [mul_nonneg hbz hk, mul_nonneg hB.le hk, hnon]
  have hR : k * S ≤ k^2 * P + V * (A + 1) := by
    have hTv' := mul_le_mul_of_nonneg_left hTv hbz
    have hTu' := mul_nonneg hbz (show 0 ≤ T u by omega)
    nlinarith only [hSumR, hBoundR, hBa, hTv', hTu', hBV]
  have hU₀ : 2 * U ≤ P + nonzeroCount b y (N / 2) := pairInterval_unordered y hv
  have hU : 2 * U ≤ P + A := hU₀.trans (by omega)
  have h1 := mul_le_mul_of_nonneg_left hW (show 0 ≤ 2 * k by positivity)
  have h2 := mul_le_mul_of_nonneg_left hR (show 0 ≤ (2 : ℤ) by decide)
  have h3 := mul_le_mul_of_nonneg_left hU (show 0 ≤ k * Q by positivity)
  have h4 := mul_nonneg hk hQ
  change (pairNum b L D : ℤ) * ((v : ℤ) - u) ≤ (pairDen b L D : ℤ) * P + F * (A + 1)
  simp only [pairNum, pairDen, Nat.cast_mul, Nat.cast_add, Nat.cast_ofNat, Nat.cast_sub (by omega : 1 ≤ b),
    Nat.cast_one, Nat.cast_pow, add_assoc]
  change 2 * k * G * ((v : ℤ) - u) ≤ k * (2 * k + Q) * P + F * (A + 1)
  dsimp only [F]
  nlinarith only [h1, h2, h3, h4]

/-- The all-interval bound with a nonnegative integral error budget. -/
theorem radix_pairInterval {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C)
    {L : ℕ} (hL : 1 ≤ L) {D : ℕ} (hD : D ≤ postRunBump b L) :
    ∃ F : ℕ, ∀ {u v N : ℕ}, u ≤ v → v ≤ N →
      (pairNum b L D : ℤ) * ((v : ℤ) - u) ≤
        (pairDen b L D : ℤ) * pairInterval (radixCoeff b y) u v +
        (F : ℤ) * ((nonzeroCount b y N : ℤ) + 1) := by
  obtain ⟨hF, hi⟩ := radix_pairInterval_explicit hb hy hy₀ hy₁ hB he hL hD
  exact ⟨(pairError b L D B).toNat, fun huv hv => by simpa only [Int.toNat_of_nonneg hF] using hi huv hv⟩


private theorem pairDen_pos {b : ℕ} (hb : 2 ≤ b) (L D : ℕ) : 0 < pairDen b L D := by
  unfold pairDen
  exact Nat.mul_pos (by omega) (by omega)

theorem radixK_pos {b : ℕ} (hb : 2 ≤ b) : 0 < radixK b := by
  unfold radixK
  apply div_pos _ (Nat.cast_pos.mpr (pairDen_pos hb _ _))
  apply Nat.cast_pos.mpr
  unfold pairNum
  have hh : 0 < radixBase b := by unfold radixBase; split <;> decide
  have hp : 0 < b ^ radixDepth b := pow_pos (by omega) _
  exact Nat.mul_pos (by omega) (Nat.add_pos_left (Nat.mul_pos hh hp) _)

/-- Closed form of the improved even-radix coefficient. -/
theorem radixK_even {b : ℕ} (hb : 2 ≤ b) (he : b % 2 = 0) :
    radixK b = (3 * (b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) := by
  obtain ⟨n, rfl⟩ : ∃ n, b = n + 2 := ⟨b - 2, by omega⟩
  have hset : Icc 1 1 = ({1} : Finset ℕ) := by ext i; simp
  have hd : postRunBump (n + 2) 1 = 4 * (n + 1) := by
    simp only [postRunBump, radixBase, he, ite_true,
      show n + 2 - 1 = n + 1 by omega, pow_one]
    have h₁ : 4 * (n + 1) ≤ 2 * (n + 1) * (n + 2) := by
      calc
        _ = 2 * (n + 1) * 2 := by ring
        _ ≤ _ := Nat.mul_le_mul_left _ (by omega)
    have h₂ : 2 * ((n + 2)^2 - 1) - 2 * (n + 1)^2 = 4 * (n + 1) := by
      have h : (n + 2)^2 = (n + 1)^2 + 2 * (n + 1) + 1 := by ring
      omega
    rw [h₂, min_eq_right h₁]
  simp only [radixK, radixDepth, he, ite_true, hd, pairNum, pairDen, windowCharge, radixBase,
    hset, sum_singleton, Nat.sub_self, pow_zero, mul_one, pow_one, show n + 2 - 1 = n + 1 by omega]
  push_cast
  have hp : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  refine (div_eq_div_iff (by positivity) (by linarith)).2 ?_
  ring

/-- The post-run charge used in odd radices. -/
def oddBump (b : ℕ) : ℕ := b^3 - 2 * (b - 1)^2 - 1

/-- Closed form of the improved odd-radix coefficient. -/
theorem radixK_odd {b : ℕ} (hb : 2 ≤ b) (he : b % 2 ≠ 0) :
    radixK b = ((b : ℝ)^2 + oddBump b) /
      (((b : ℝ) - 1) * (2 * (b : ℝ) + 3) / 2 + oddBump b) := by
  obtain ⟨n, rfl⟩ : ∃ n, b = n + 3 := ⟨b - 3, by omega⟩
  have hset : Icc 1 2 = ({1, 2} : Finset ℕ) := by
    ext i
    simp only [mem_Icc, mem_insert, mem_singleton]
    omega
  have hd : postRunBump (n + 3) 2 = oddBump (n + 3) := by
    simp only [postRunBump, radixBase, he, ite_false, one_mul,
      show n + 3 - 1 = n + 2 by omega, oddBump]
    have heq : (n + 3)^3 = (n + 2) * (n + 3)^2 + (n + 3)^2 := by ring
    have hle : (n + 3)^2 ≤ 2 * (n + 2)^2 + 1 := by
      have h : 2 * (n + 2)^2 + 1 = (n + 3)^2 + n * (n + 2) := by ring
      omega
    have hmin : (n + 3)^3 - 1 - 2 * (n + 2)^2 ≤ (n + 2) * (n + 3)^2 := by omega
    rw [min_eq_right hmin]
    omega
  simp only [radixK, radixDepth, he, ite_false, hd, pairNum, pairDen, windowCharge, radixBase,
    hset, sum_insert (by decide : 1 ∉ ({2} : Finset ℕ)), sum_singleton, show (1 : ℕ) - 1 = 0 by decide,
    show (2 : ℕ) - 1 = 1 by decide, pow_zero, pow_one, mul_one, one_mul,
    show n + 3 - 1 = n + 2 by omega]
  push_cast
  have hD : 0 ≤ (oddBump (n + 3) : ℝ) := by positivity
  have h₁ : 0 < (n : ℝ) + 2 := by positivity
  have h₂ : 0 < 2 * ((n : ℝ) + 3) + 3 := by positivity
  have hd₁ : 0 < ((n : ℝ) + 3 - 1) * (2 * ((n : ℝ) + 3) + 3) / 2 +
      (oddBump (n + 3) : ℝ) := by
    rw [show (n : ℝ) + 3 - 1 = n + 2 by ring]
    positivity
  have hd₂ : 0 < ((n : ℝ) + 2) *
      (2 * ((n : ℝ) + 2) + ((n : ℝ) + 2) * (1 + 2 * ((n : ℝ) + 3)) +
        (oddBump (n + 3) : ℝ) * 2) := by positivity
  exact (div_eq_div_iff hd₂.ne' hd₁.ne').mpr (by ring)

/-- The improved interval bound with the parity-dependent value of \(K_b^+\). -/
theorem radixK_pairInterval {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C) :
    ∃ F : ℝ, 0 ≤ F ∧ ∀ {u v N : ℕ}, u ≤ v → v ≤ N →
      radixK b * ((v : ℝ) - u) ≤
        (pairInterval (radixCoeff b y) u v : ℝ) + F * ((nonzeroCount b y N : ℝ) + 1) := by
  let L := radixDepth b
  let D := postRunBump b L
  have hL : 1 ≤ L := by dsimp [L, radixDepth]; split <;> decide
  obtain ⟨F, hF⟩ := radix_pairInterval hb hy hy₀ hy₁ hB he hL (D := D) le_rfl
  let d : ℝ := pairDen b L D
  have hd : 0 < d := Nat.cast_pos.mpr (pairDen_pos hb _ _)
  refine ⟨(F : ℝ) / d, by positivity, ?_⟩
  intro u v N huv hv
  have h := hF huv hv
  have h' : (pairNum b L D : ℝ) * ((v : ℝ) - u) ≤
      d * (pairInterval (radixCoeff b y) u v : ℝ) +
        (F : ℝ) * ((nonzeroCount b y N : ℝ) + 1) := by
    dsimp only [d]
    exact_mod_cast h
  change (pairNum b L D : ℝ) / d * ((v : ℝ) - u) ≤ _
  rw [div_mul_eq_mul_div]
  apply (div_le_iff₀ hd).2
  convert h' using 1
  field_simp


private theorem pair_envelope {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n) (N : ℕ) {c D : ℝ} (hc : 0 ≤ c) (hD : 0 ≤ D)
    (henv : ∀ j ≤ N, (binaryOnes a j : ℝ) ≤ c * sqrt j + D) :
    (binaryPairs a N : ℝ) ≤ π * c ^ 2 / 4 * N + 2 * c * sqrt N * D + D ^ 2 := by
  by_cases hN : N = 0
  · simpa [hN, binaryPairs] using sq_nonneg D
  rw [pair_rows ha₀, Int.cast_sum]
  have hfirst : (∑ i ∈ range (N + 1), ((a i * binaryOnes a (N - i) : ℤ) : ℝ)) ≤
      ∑ i ∈ range (N + 1), (a i : ℝ) * (c * sqrt ((N : ℝ) - i) + D) := by
    apply sum_le_sum
    intro i hi
    rw [Int.cast_mul, ← Nat.cast_sub (Nat.le_of_lt_succ (mem_range.mp hi))]
    exact mul_le_mul_of_nonneg_left (henv _ (Nat.sub_le _ _)) (by exact_mod_cast ha i)
  refine hfirst.trans ?_
  simp_rw [mul_add, mul_left_comm _ c]
  rw [sum_add_distrib, ← mul_sum, ← sum_mul, ← Int.cast_sum, ones_sum ha₀]
  have h₁ := mul_le_mul_of_nonneg_left
    (layer_sum_le ha₀ N (Nat.pos_of_ne_zero hN) hc henv) hc
  have h₂ := mul_le_mul_of_nonneg_right (henv N le_rfl) hD
  linarith only [h₁, h₂]


private theorem eventually_of_prefix {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n) {K F : ℝ} (hK : 0 < K) (hF : 0 ≤ F)
    (hprefix : ∀ N : ℕ, K * N ≤ (binaryPairs a N : ℝ) + F * ((binaryOnes a N : ℝ) + 1))
    {c : ℝ} (hc : c < sqrt K) :
    ∀ᶠ N : ℕ in atTop, c * sqrt N < (binaryOnes a N : ℝ) := by
  have hp (N : ℕ) : binaryPairs a N ≤ (binaryOnes a N)^2 := by
    rw [pair_rows ha₀, pow_two, ← ones_sum ha₀ N, sum_mul]
    apply sum_le_sum
    intro i _
    exact mul_le_mul_of_nonneg_left (by rw [ones_sum ha₀]; exact ones_mono ha (Nat.sub_le _ _)) (ha i)
  have hs (N : ℕ) : sqrt K * sqrt N ≤ (binaryOnes a N : ℝ) + F + 1 := by
    let A := (binaryOnes a N : ℝ)
    have hA : 0 ≤ A := by
      dsimp only [A]
      exact_mod_cast (show 0 ≤ binaryOnes a N from sum_nonneg fun n _ => ha _)
    have hpair : (binaryPairs a N : ℝ) ≤ A^2 := by
      dsimp only [A]
      exact_mod_cast hp N
    have he : F * (A + 1) + A ^ 2 ≤ (A + F + 1)^2 := by
      nlinarith only [hA, hF, mul_nonneg hA hF, sq_nonneg F]
    have hk : K * N ≤ (A + F + 1)^2 := by linarith only [he, hpair, hprefix N]
    rw [← sqrt_mul hK.le]
    exact (sqrt_le_left (by positivity)).mpr hk
  have hd : 0 < sqrt K - c := sub_pos.mpr hc
  have hlarge := sqrt_tendsto_atTop.eventually_gt_atTop ((F + 1) / (sqrt K - c))
  filter_upwards [hlarge] with N hN
  have h := (div_lt_iff₀ hd).mp hN
  nlinarith only [h, hs N]

private theorem frequently_of_prefix {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n) {K F : ℝ} (hK : 0 < K) (hF : 0 ≤ F)
    (hprefix : ∀ N : ℕ, K * N ≤ (binaryPairs a N : ℝ) + F * ((binaryOnes a N : ℝ) + 1))
    {c : ℝ} (hc : c < 2 * sqrt (K / π)) :
    ∃ᶠ N : ℕ in atTop, c * sqrt N < (binaryOnes a N : ℝ) := by
  let H := max c (sqrt (K / π))
  have hH : 0 < H := (sqrt_pos.mpr (div_pos hK pi_pos)).trans_le (le_max_right _ _)
  have hHL : H < 2 * sqrt (K / π) := by
    exact max_lt hc (by linarith [sqrt_pos.mpr (div_pos hK pi_pos)])
  suffices h : ∃ᶠ N : ℕ in atTop, H * sqrt N < (binaryOnes a N : ℝ) from
    h.mono fun N hN => (mul_le_mul_of_nonneg_right (le_max_left _ _) (sqrt_nonneg _)).trans_lt hN
  by_contra! hh
  obtain ⟨M, hM⟩ := eventually_atTop.mp hh
  let D := (binaryOnes a M : ℝ)
  have hD : 0 ≤ D := by
    dsimp only [D]
    exact_mod_cast (show 0 ≤ binaryOnes a M from sum_nonneg fun n _ => ha _)
  have henv (j : ℕ) : (binaryOnes a j : ℝ) ≤ H * sqrt j + D := by
    by_cases hj : M ≤ j
    · exact (hM j hj).trans (le_add_of_nonneg_right hD)
    · have hmono : (binaryOnes a j : ℝ) ≤ D := by
        dsimp only [D]
        exact_mod_cast (ones_mono ha (show j ≤ M by omega))
      exact hmono.trans (le_add_of_nonneg_left (by positivity))
  have hlt : π * H ^ 2 / 4 < K := by
    have hs := (sq_lt_sq₀ hH.le (by positivity)).mpr hHL
    have hsq : (2 * sqrt (K / π)) ^ 2 = 4 * (K / π) := by
      rw [mul_pow, sq_sqrt (by positivity)]
      norm_num
    rw [hsq] at hs
    have hp := mul_lt_mul_of_pos_left hs pi_pos
    field_simp at hp
    linarith
  let δ := K - π * H ^ 2 / 4
  have hδ : 0 < δ := sub_pos.mpr hlt
  let X := 2 * H * D + F * H
  let Y := D ^ 2 + F * (D + 1)
  have ht : Tendsto (fun n : ℕ => (X * sqrt n + Y) / n) atTop (𝓝 0) := by
    have hs : Tendsto (fun n : ℕ => sqrt n / n) atTop (𝓝 0) := by
      simpa only [sqrt_eq_rpow, rpow_one] using
        (rpow_ratio_tendsto_zero (p := 1 / 2) (q := 1) (by norm_num))
    convert (hs.const_mul X).add (tendsto_const_div_atTop_nhds_zero_nat Y) using 1
    · funext n
      ring
    · simp
  obtain ⟨N, hN, herr⟩ := ((eventually_gt_atTop (0 : ℕ)).and (ht.eventually_lt_const hδ)).exists
  have hpos : (0 : ℝ) < N := Nat.cast_pos.mpr hN
  have hsmall := (div_lt_iff₀ hpos).mp herr
  have hp := pair_envelope ha₀ ha N hH.le hD (fun j _ => henv j)
  have hcount := mul_le_mul_of_nonneg_left (add_le_add_left (henv N) 1) hF
  dsimp only [δ, X, Y] at hsmall
  have hbound := hprefix N
  nlinarith only [hp, hsmall, hcount, hbound]

/-- The interval bound also yields the strict \(23/20\) convolution improvement,
with no Diophantine approximation hypothesis. -/
theorem normalized_eventually_23_20 {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C) :
    ∀ᶠ N : ℕ in atTop,
      sqrt ((23 : ℝ) / 20 * radixK b) * sqrt N < (nonzeroCount b y N : ℝ) := by
  obtain ⟨F, hF, hi⟩ := radixK_pairInterval hb hy hy₀ hy₁ hB he
  let a := supportCoeff (radixCoeff b y)
  have h₀ : a 0 = 0 := rfl
  have ha (i : ℕ) : 0 ≤ a i := (support_bounds _ i).1
  have h := Phase55ClassicalRecurrence.binaryOnes_eventually_strict_23_20_of_interval_of_atomic
    Phase56Quadratic2320.atomicApproxExclusion23_20 h₀ ha (radixK_pos hb) (by
      intro ε hε
      refine ⟨F, F, hF, hF, ?_⟩
      intro N u v huv hv
      have hs := hi huv hv (N := N)
      rw [pairInterval_eq_prefix_sub _ huv, Int.cast_sub] at hs
      have hA : (binaryOnes a N : ℝ) = (nonzeroCount b y N : ℝ) := by
        dsimp only [a]
        rw [coeff_support_eq, Int.cast_natCast]
      rw [hA]
      change radixK b * ((v : ℝ) - u) ≤ (binaryPairs a v : ℝ) - binaryPairs a u +
        F * ((nonzeroCount b y N : ℝ) + 1) at hs
      nlinarith only [hs, mul_nonneg hε.le (Nat.cast_nonneg N : (0 : ℝ) ≤ N)])
  filter_upwards [h, eventually_gt_atTop (0 : ℕ)] with N hN hpos
  apply (lt_div_iff₀ (sqrt_pos.mpr (Nat.cast_pos.mpr hpos))).mp at hN
  dsimp only [a] at hN
  simpa only [coeff_support_eq, Int.cast_natCast] using hN

private theorem normalized_bounds {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C) :
    sqrtCountBounds (radixK b) (nonzeroCount b y) := by
  obtain ⟨F, hF, hi⟩ := radixK_pairInterval hb hy hy₀ hy₁ hB he
  let a := supportCoeff (radixCoeff b y)
  have h₀ : a 0 = 0 := rfl
  have ha (i : ℕ) : 0 ≤ a i := (support_bounds _ i).1
  have hprefix (N : ℕ) : radixK b * N ≤ (binaryPairs a N : ℝ) + F * ((binaryOnes a N : ℝ) + 1) := by
    dsimp only [a]
    simp only [coeff_support_eq, Int.cast_natCast]
    have h := hi (Nat.zero_le N) (le_refl N)
    simpa only [pairInterval, intervalPairMass, Nat.Ico_zero_eq_range, binaryPairs, Nat.cast_zero,
      sub_zero] using h
  constructor
  · intro c hc
    have h := eventually_of_prefix h₀ ha (radixK_pos hb) hF hprefix hc
    simpa only [a, coeff_support_eq, Int.cast_natCast] using h
  · intro c hc
    have h := frequently_of_prefix h₀ ha (radixK_pos hb) hF hprefix hc
    simpa only [a, coeff_support_eq, Int.cast_natCast] using h

theorem radixCoeff_fract (b : ℕ) (x : ℝ) : radixCoeff b (Int.fract x) = radixCoeff b x := by
  funext i
  cases i with
  | zero => rfl
  | succ i => simp only [radixCoeff, wordAt, shift_fract_phase]

private theorem irr_fract {x : ℝ} (hx : Irrational x) : Irrational (Int.fract x) :=
  hx.sub_intCast ⌊x⌋

private theorem nonzeroCount_fract_eq (b : ℕ) (x : ℝ) :
    nonzeroCount b (Int.fract x) = nonzeroCount b x :=
  funext (digitCount_fract b _ x)

theorem nonmaxCount_eq_nonzeroCount_conjugate {b : ℕ} (hb : 0 < b)
    {x x' : ℝ} {s : ℤ} (hx : Irrational x) (hs : x + x' = s) :
    nonmaxCount b x' = nonzeroCount b x := by
  funext N
  unfold nonmaxCount nonzeroCount digitCount
  congr 1
  ext n
  simp only [mem_filter]
  have h := trace_digit_complement hb hx hs n
  exact and_congr_right fun _ => by omega

/-- All-interval pair counts for the larger root, before any integer translation. -/
theorem monic_allRadix_pairInterval {b : ℕ} (hb : 2 ≤ b) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    ∃ F : ℝ, 0 ≤ F ∧ ∀ {u v N : ℕ}, u ≤ v → v ≤ N →
      radixK b * ((v : ℝ) - u) ≤
        (pairInterval (radixCoeff b x) u v : ℝ) + F * ((nonzeroCount b x N : ℝ) + 1) := by
  obtain ⟨h₀, h₁, hB, _, _, he⟩ := root_translate_positive hx hlt hs hp
  simpa only [radixCoeff_fract, nonzeroCount, digitCount_fract] using
    (radixK_pairInterval hb (irr_fract hx) h₀.le h₁ hB he)

/-- Eventual and frequent bounds for the nonzero digits of the larger root
and the nonmaximal digits of the smaller root. -/
theorem monic_allRadix_bounds {b : ℕ} (hb : 2 ≤ b) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    sqrtCountBounds (radixK b) (nonzeroCount b x) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b x') := by
  obtain ⟨h₀, h₁, hB, _, _, he⟩ := root_translate_positive hx hlt hs hp
  have h := normalized_bounds hb (irr_fract hx) h₀.le h₁ hB he
  rw [nonzeroCount_fract_eq] at h
  rw [nonmaxCount_eq_nonzeroCount_conjugate (by omega) hx hs]
  exact ⟨h, h⟩

theorem irreducible_monic_allRadix_bounds {b : ℕ} (hb : 2 ≤ b) {x x' : ℝ} {s p : ℤ}
    (hi : Irreducible ((Polynomial.X : Polynomial ℚ) ^ 2 -
      Polynomial.C (s : ℚ) * Polynomial.X + Polynomial.C (p : ℚ)))
    (hlt : x' < x) (hx : x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : x' ^ 2 - (s : ℝ) * x' + p = 0) :
    sqrtCountBounds (radixK b) (nonzeroCount b x) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b x') := by
  obtain ⟨hs, hp⟩ := quadratic_vieta (A := 1) hlt
    (by simpa only [one_mul] using hx) (by simpa only [one_mul] using hx')
  simp only [one_mul] at hs hp
  exact monic_allRadix_bounds hb (irrational_of_irreducible_monic_quadratic hi hx) hlt hs hp

theorem monic_allRadix_eventually_23_20 {b : ℕ} (hb : 2 ≤ b) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    ∀ᶠ N : ℕ in atTop,
      sqrt ((23 : ℝ) / 20 * radixK b) * sqrt N < (nonzeroCount b x N : ℝ) ∧
      sqrt ((23 : ℝ) / 20 * radixK b) * sqrt N < (nonmaxCount b x' N : ℝ) := by
  obtain ⟨h₀, h₁, hB, _, _, he⟩ := root_translate_positive hx hlt hs hp
  have h := normalized_eventually_23_20 hb (irr_fract hx) h₀.le h₁ hB he
  simp only [nonzeroCount, digitCount_fract] at h
  rw [nonmaxCount_eq_nonzeroCount_conjugate (by omega) hx hs]
  exact h.and h


private theorem sqrt_shift_slack {c d w : ℝ} (hw : 0 < w) (hd : 0 < d)
    (hc : c < d / w) (t : ℕ) :
    ∃ c' < d, ∀ᶠ m : ℕ in atTop,
      w * c * sqrt (m + t : ℕ) ≤ c' * sqrt m := by
  let c₀ := max c 0
  have hc₀ : 0 ≤ c₀ := le_max_right _ _
  have hlt : w * c₀ < d := by
    rw [mul_comm, ← lt_div_iff₀ hw]
    exact max_lt hc (div_pos hd hw)
  obtain ⟨c', hc', hcd⟩ := exists_between hlt
  refine ⟨c', hcd, ?_⟩
  have hgap : 0 < c' - w * c₀ := sub_pos.mpr hc'
  have hnon : 0 ≤ w * c₀ := mul_nonneg hw.le hc₀
  have hlarge := sqrt_tendsto_atTop.eventually_ge_atTop (w * c₀ * sqrt t / (c' - w * c₀))
  filter_upwards [hlarge] with m hm
  have hs := sqrt_add_bound m t (Nat.cast_nonneg _) (Nat.cast_nonneg _)
  have he := (div_le_iff₀ hgap).mp hm
  have hb := mul_le_mul_of_nonneg_left hs hnon
  have hb' : w * c₀ * sqrt (m + t : ℕ) ≤ c' * sqrt m := by
    push_cast
    nlinarith only [he, hb]
  exact (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (le_max_left c 0) hw.le)
    (sqrt_nonneg _)).trans hb'

private theorem sqrtCountBounds_of_shift {K w : ℝ} (hK : 0 < K) (hw : 0 < w)
    {A E : ℕ → ℕ} {t : ℕ} (hA : sqrtCountBounds K A)
    (hrel : ∀ N, (A N : ℝ) ≤ w * (E (N + t) : ℝ)) :
    sqrtCountBounds (K / w^2) E := by
  have h₁ : sqrt (K / w^2) = sqrt K / w := by
    rw [sqrt_div hK.le, sqrt_sq hw.le]
  have h₂ : 2 * sqrt ((K / w^2) / π) = (2 * sqrt (K / π)) / w := by
    rw [show (K / w^2) / π = (K / π) / w^2 by ring,
      sqrt_div (div_pos hK pi_pos).le, sqrt_sq hw.le, mul_div_assoc]
  constructor
  · intro c hc
    rw [h₁] at hc
    obtain ⟨c', hc', hbig⟩ := sqrt_shift_slack hw (sqrt_pos.mpr hK) hc t
    obtain ⟨M, hM⟩ := eventually_atTop.mp ((hA.1 c' hc').and hbig)
    refine eventually_atTop.mpr ⟨M + t, ?_⟩
    intro n hn
    have hm := hM (n - t) (by omega)
    have hsum : n - t + t = n := by omega
    rw [hsum] at hm
    have hh := hm.2.trans_lt (hm.1.trans_le (hrel (n - t)))
    rw [hsum] at hh
    exact lt_of_mul_lt_mul_left (by simpa only [mul_assoc] using hh) hw.le
  · intro c hc
    rw [h₂] at hc
    obtain ⟨c', hc', hbig⟩ := sqrt_shift_slack hw (by positivity :
      0 < 2 * sqrt (K / π)) hc t
    rw [frequently_atTop]
    have hh := (hA.2 c' hc').and_eventually hbig
    rw [frequently_atTop] at hh
    intro M
    obtain ⟨m, hM, hleft, hright⟩ := hh M
    refine ⟨m + t, by omega, ?_⟩
    exact lt_of_mul_lt_mul_left
      (by simpa only [mul_assoc] using hright.trans_lt (hleft.trans_le (hrel m))) hw.le

/-- Multiplication by a radix power removes exactly the initial whole digits. -/
theorem digitCount_scale_pow (b t : ℕ) (P : ℕ → Prop) (x : ℝ) (N : ℕ) :
    digitCount b P x (N + t) =
      digitCount b P x t + digitCount b P ((b : ℝ)^t * x) N := by
  classical
  have hf (n : ℕ) : wordAt b 1 ((b : ℝ)^t * x) n = wordAt b 1 x (t + n) := by
    simp only [wordAt, shift_mul_phase]
  have h := sum_range_add
    (fun n : ℕ => if P (wordAt b 1 x n) then (1 : ℤ) else 0) t N
  have hc : (digitCount b P x (N + t) : ℤ) =
      (digitCount b P x t : ℤ) + (digitCount b P ((b : ℝ)^t * x) N : ℤ) := by
    simp only [digitCount_int_eq_sum, hf]
    rw [Nat.add_comm N t, h]
  exact_mod_cast hc

private theorem scaled_monic_bounds {b a m k : ℕ} (hb : 2 ≤ b) (hm : 0 < m) (hmul : m = a * k)
    {x x' : ℝ} {s p : ℤ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    sqrtCountBounds (radixK b) (nonzeroCount b ((m : ℝ) * x)) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b ((m : ℝ) * x')) := by
  have hm' : (m : ℝ) = (a : ℝ) * k := by exact_mod_cast hmul
  have ht : (m : ℝ) * x + (m : ℝ) * x' = (((k : ℤ) * s : ℤ) : ℝ) := by
    push_cast
    rw [hm']
    linear_combination (k : ℝ) * hs
  have hp' : ((m : ℝ) * x) * ((m : ℝ) * x') =
      (((m : ℤ) * (k : ℤ) * p : ℤ) : ℝ) := by
    push_cast
    calc
      _ = (m : ℝ) * (k : ℝ) * ((a : ℝ) * (x * x')) := by
        nth_rw 2 [hm']
        ring
      _ = _ := by rw [hp]
  exact monic_allRadix_bounds hb (hx.natCast_mul hm.ne')
    (mul_lt_mul_of_pos_left hlt (Nat.cast_pos.mpr hm)) ht hp'

/-- If the leading coefficient divides a radix power, the exact whole-digit shift
preserves both square-root thresholds for the two roots. -/
theorem localized_monic_allRadix_bounds {b a t : ℕ} (hb : 2 ≤ b) (_ha : 0 < a)
    (hdvd : a ∣ b ^ t) {s p : ℤ} {x x' : ℝ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    sqrtCountBounds (radixK b) (nonzeroCount b x) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b x') := by
  obtain ⟨k, hk⟩ := hdvd
  have hs' := scaled_monic_bounds hb (m := b ^ t) (pow_pos (by omega) _) hk hx hlt hs hp
  simp only [Nat.cast_pow] at hs'
  have htransfer (P : ℕ → Prop) (z : ℝ)
      (hh : sqrtCountBounds (radixK b) (digitCount b P ((b : ℝ)^t * z))) :
      sqrtCountBounds (radixK b) (digitCount b P z) := by
    have h := sqrtCountBounds_of_shift (radixK_pos hb) (show (0 : ℝ) < 1 by norm_num) hh
      (E := digitCount b P z) (t := t) (fun N => by
        rw [one_mul]
        have he := digitCount_scale_pow b t P z N
        exact_mod_cast (show digitCount b P ((b : ℝ)^t * z) N ≤ digitCount b P z (N + t) by omega))
    simpa only [one_pow, div_one] using h
  exact ⟨htransfer _ _ hs'.1, htransfer _ _ hs'.2⟩

private theorem shift_nat_mul (b a n : ℕ) (x : ℝ) :
    shift b ((a : ℝ) * x) n = Int.fract ((a : ℝ) * shift b x n) := by
  unfold shift
  rw [show (b : ℝ)^n * ((a : ℝ) * x) = (a : ℝ) * ((b : ℝ)^n * x) by ring]
  change _ = Int.fract ((a : ℝ) * (((b : ℝ)^n * x) - (⌊(b : ℝ)^n * x⌋ : ℤ)))
  rw [mul_sub, show (a : ℝ) * (⌊(b : ℝ)^n * x⌋ : ℤ) =
      (((a : ℤ) * ⌊(b : ℝ)^n * x⌋ : ℤ) : ℝ) by push_cast; rfl, Int.fract_sub_intCast]

private theorem zero_digit_window {b : ℕ} (x : ℝ) (n k : ℕ)
    (hz : ∀ j < k, wordAt b 1 x (n + j) = 0) :
    (b : ℝ)^k * shift b x n = shift b x (n + k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [show n + (k + 1) = (n + k) + 1 by omega, radix_step, radixCoeff, hz k (by omega)]
    simp only [Nat.cast_zero]
    rw [pow_succ, ← ih (fun j hj => hz j (by omega))]
    ring

private theorem output_zero_of_window {b a s : ℕ} (hb : 2 ≤ b) (ha : a ≤ b ^ s)
    (x : ℝ) (n : ℕ) (hz : ∀ j < s + 1, wordAt b 1 x (n + j) = 0) :
    wordAt b 1 ((a : ℝ) * x) n = 0 := by
  have hb' : (1 : ℝ) ≤ b := by exact_mod_cast (show 1 ≤ b by omega)
  have ha' : (a : ℝ) ≤ (b : ℝ)^s := by exact_mod_cast ha
  have hn : 0 ≤ shift b x n := Int.fract_nonneg _
  have hp : (b : ℝ) * ((a : ℝ) * shift b x n) ≤ (b : ℝ)^(s + 1) * shift b x n := by
    rw [pow_succ, mul_comm ((b : ℝ)^s) (b : ℝ), mul_assoc]
    exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right ha' hn) (by positivity)
  have hout : (b : ℝ) * ((a : ℝ) * shift b x n) < 1 := by
    exact hp.trans_lt ((zero_digit_window x n (s + 1) hz).trans_lt (Int.fract_lt_one _))
  have hprod := mul_nonneg (Nat.cast_nonneg (α := ℝ) a) hn
  have hm : (a : ℝ) * shift b x n < 1 :=
    (le_mul_of_one_le_left hprod hb').trans_lt hout
  rw [wordAt, pow_one, shift_nat_mul, Int.fract, Int.floor_eq_zero_iff.mpr ⟨hprod, hm⟩,
    Int.cast_zero, sub_zero]
  exact Nat.floor_eq_zero.mpr hout

/-- A nonzero output digit of multiplication by \(a\le b^s\) requires a nonzero
input digit in its length-\(s+1\) carry window. -/
theorem nonzeroCount_mul_le_window {b a s : ℕ} (hb : 2 ≤ b) (ha : a ≤ b^s)
    (x : ℝ) (N : ℕ) :
    nonzeroCount b ((a : ℝ) * x) N ≤ (s + 1) * nonzeroCount b x (N + s) := by
  classical
  let f (i : ℕ) : ℤ := if wordAt b 1 x i ≠ 0 then 1 else 0
  let g (i : ℕ) : ℤ := if wordAt b 1 ((a : ℝ) * x) i ≠ 0 then 1 else 0
  have hf (i : ℕ) : 0 ≤ f i := by dsimp [f]; split <;> decide
  have hpoint (i : ℕ) : g i ≤ ∑ j ∈ range (s + 1), f (i + j) := by
    dsimp only [g]
    split
    · rename_i hn
      have h := mt (output_zero_of_window hb ha x i) hn
      push Not at h
      obtain ⟨j, hj, hz⟩ := h
      have hfj : f (i + j) = 1 := by simp [f, hz]
      rw [← hfj]
      exact single_le_sum (fun j _ => hf (i + j)) (mem_range.mpr hj)
    · exact sum_nonneg fun j _ => hf (i + j)
  have hshift (j : ℕ) (hj : j ∈ range (s + 1)) :
      (∑ i ∈ range N, f (i + j)) ≤ ∑ i ∈ range (N + s), f i := by
    apply sum_le_sum_of_injOn (fun i : ℕ => i + j)
    · intro i _ k _ h
      change i + j = k + j at h
      omega
    · intro i hi
      obtain ⟨k, hk, rfl⟩ := mem_image.mp hi
      have := mem_range.mp hk
      have := mem_range.mp hj
      exact mem_range.mpr (by omega)
    · intro i _
      rfl
    · intro i _ _
      exact hf i
  have hsum := sum_le_sum (s := range N) (fun i _ => hpoint i)
  rw [sum_comm] at hsum
  have ht := hsum.trans (sum_le_sum (s := range (s + 1)) hshift)
  simp only [sum_const, nsmul_eq_mul, card_range] at ht
  have hcast : (nonzeroCount b ((a : ℝ) * x) N : ℤ) ≤ (s + 1 : ℕ) * nonzeroCount b x (N + s) := by
    have he (z : ℝ) (M : ℕ) : (nonzeroCount b z M : ℤ) =
        ∑ i ∈ range M, if wordAt b 1 z i ≠ 0 then 1 else 0 := by
      rw [nonzeroCount, digitCount_int_eq_sum]
      exact sum_congr rfl (fun i _ => by by_cases h : wordAt b 1 z i = 0 <;> simp [h])
    simpa only [he, g, f] using ht
  exact_mod_cast hcast

/-- Arbitrary positive leading coefficient, with the carry-window loss
\(1+\lceil\log_b a\rceil\) in both square-root coefficients. -/
theorem nonmonic_allRadix_bounds {b a : ℕ} (hb : 2 ≤ b) (ha : 0 < a)
    {s p : ℤ} {x x' : ℝ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    let w : ℝ := (Nat.clog b a + 1 : ℕ)
    sqrtCountBounds (radixK b / w^2) (nonzeroCount b x) ∧
      sqrtCountBounds (radixK b / w^2) (nonmaxCount b x') := by
  dsimp only
  let t := Nat.clog b a
  let w : ℝ := (t + 1 : ℕ)
  have hW : 0 < w := by dsimp [w]; positivity
  have hclog := Nat.le_pow_clog (show 1 < b by omega) a
  have h := scaled_monic_bounds hb ha (k := 1) (by simp) hx hlt hs hp
  have haxI := hx.natCast_mul ha.ne'
  have haxI' : Irrational ((a : ℝ) * x') := by
    rw [show (a : ℝ) * x' = (s : ℝ) - (a : ℝ) * x by linear_combination hs]
    exact haxI.intCast_sub s
  have hxI' : Irrational x' := by
    rw [irrational_iff_ne_rational] at haxI' ⊢
    intro i j hj hq
    apply haxI' ((a : ℤ) * i) j hj
    simp only [hq, Int.cast_mul, Int.cast_natCast, mul_div_assoc]
  constructor
  · apply sqrtCountBounds_of_shift (radixK_pos hb) hW h.1 (t := t)
    intro N
    dsimp only [w]
    exact_mod_cast nonzeroCount_mul_le_window hb hclog x N
  · apply sqrtCountBounds_of_shift (radixK_pos hb) hW h.2 (t := t)
    intro N
    rw [nonmaxCount_eq_nonzeroCount_neg (by omega) haxI',
      nonmaxCount_eq_nonzeroCount_neg (by omega) hxI', ← mul_neg]
    dsimp only [w]
    exact_mod_cast nonzeroCount_mul_le_window hb hclog (-x') N


theorem radixK_base2 : radixK 2 = 2 := by
  rw [radixK_even (b := 2) (by decide) (by decide)]
  norm_num

theorem radixK_base3 : radixK 3 = 1 := by
  rw [radixK_odd (b := 3) (by decide) (by decide)]
  norm_num [oddBump]

theorem radixK_base4 : radixK 4 = 5 / 3 := by
  rw [radixK_even (b := 4) (by decide) (by decide)]
  norm_num

theorem radixK_base5 : radixK 5 = 117 / 118 := by
  rw [radixK_odd (b := 5) (by decide) (by decide)]
  norm_num [oddBump]

theorem radixK_base8 : radixK 8 = 11 / 7 := by
  rw [radixK_even (b := 8) (by decide) (by decide)]
  norm_num

theorem radixK_base9 : radixK 9 = 227 / 228 := by
  rw [radixK_odd (b := 9) (by decide) (by decide)]
  norm_num [oddBump]

theorem radixK_base10 : radixK 10 = 14 / 9 := by
  rw [radixK_even (b := 10) (by decide) (by decide)]
  norm_num

/-- A nonsquare natural radicand needs no squarefreeness assumption. -/
theorem sqrt_nonsquare_allRadix_bounds {b m : ℕ} (hb : 2 ≤ b) (hm : 2 ≤ m)
    (hns : ¬ IsSquare m) :
    sqrtCountBounds (radixK b) (nonzeroCount b (sqrt m)) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b (-sqrt m)) := by
  have hI : Irrational (sqrt m) := irrational_sqrt_natCast_iff.mpr hns
  have hpos : 0 < sqrt (m : ℝ) := sqrt_pos.mpr (Nat.cast_pos.mpr (by omega))
  have he : sqrt (m : ℝ) ^ 2 = m := sq_sqrt (Nat.cast_nonneg _)
  apply monic_allRadix_bounds hb (s := 0) (p := -(m : ℤ)) hI (by linarith)
  · simp
  · simp [← pow_two, he]

theorem golden_ratio_allRadix_bounds {b : ℕ} (hb : 2 ≤ b) :
    sqrtCountBounds (radixK b) (nonzeroCount b goldenRatio) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b (1 - goldenRatio)) := by
  obtain ⟨hI, he, h₁, _⟩ := goldenRatio_data
  apply monic_allRadix_bounds hb (s := 1) (p := -1) hI (by linarith)
  all_goals norm_num
  nlinarith only [he]

/-- The two negative real roots of \(X^2+11X+29\). -/
theorem negative_trace_allRadix_bounds {b : ℕ} (hb : 2 ≤ b) :
    goldenRatio - 6 < 0 ∧ -5 - goldenRatio < 0 ∧
      sqrtCountBounds (radixK b) (nonzeroCount b (goldenRatio - 6)) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b (-5 - goldenRatio)) := by
  obtain ⟨hI, he, h₁, h₂⟩ := goldenRatio_data
  refine ⟨by linarith, by linarith, ?_⟩
  apply monic_allRadix_bounds hb (s := -11) (p := 29) (by simpa using hI.sub_intCast 6) (by linarith)
  all_goals norm_num
  nlinarith only [he]

/-- The specified concrete larger roots paired with their smaller conjugates. -/
noncomputable def concreteRootPairs : List (ℝ × ℝ) :=
  [(sqrt 2, -sqrt 2), (goldenRatio, 1 - goldenRatio), (sqrt 3, -sqrt 3), (sqrt 5, -sqrt 5),
    (sqrt 8, -sqrt 8), (sqrt 12, -sqrt 12), (goldenRatio - 6, -5 - goldenRatio)]

/-- The two orientations of the digit bounds for every concrete root pair. -/
def ConcreteRadixBounds (b : ℕ) (K : ℝ) : Prop :=
  ∀ r ∈ concreteRootPairs, sqrtCountBounds K (nonzeroCount b r.1) ∧
    sqrtCountBounds K (nonmaxCount b r.2)

theorem concrete_allRadix_bounds {b : ℕ} (hb : 2 ≤ b) : ConcreteRadixBounds b (radixK b) := by
  intro r hr
  have ex (m k : ℕ) (hm : 2 ≤ m) (hl : k * k < m) (hu : m < (k + 1) * (k + 1)) :=
    sqrt_nonsquare_allRadix_bounds hb hm (not_square_between hl hu)
  simp only [concreteRootPairs, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with h | h | h | h | h | h | h <;> subst r
  · exact ex 2 1 (by decide) (by decide) (by decide)
  · exact golden_ratio_allRadix_bounds hb
  · exact ex 3 1 (by decide) (by decide) (by decide)
  · exact ex 5 2 (by decide) (by decide) (by decide)
  · exact ex 8 2 (by decide) (by decide) (by decide)
  · exact ex 12 3 (by decide) (by decide) (by decide)
  · exact (negative_trace_allRadix_bounds hb).2.2

theorem concrete_base3_bounds : ConcreteRadixBounds 3 1 :=
  radixK_base3 ▸ concrete_allRadix_bounds (by decide)

theorem concrete_base4_bounds : ConcreteRadixBounds 4 (5 / 3) :=
  radixK_base4 ▸ concrete_allRadix_bounds (by decide)

theorem concrete_base5_bounds : ConcreteRadixBounds 5 (117 / 118) :=
  radixK_base5 ▸ concrete_allRadix_bounds (by decide)

theorem concrete_base8_bounds : ConcreteRadixBounds 8 (11 / 7) :=
  radixK_base8 ▸ concrete_allRadix_bounds (by decide)

theorem concrete_base10_bounds : ConcreteRadixBounds 10 (14 / 9) :=
  radixK_base10 ▸ concrete_allRadix_bounds (by decide)

/-- Explicit \(23/20\) improvements for the binary and quaternary counts of \(\sqrt2\). -/
theorem sqrt_two_binary_quaternary_eventually :
    ∀ᶠ N : ℕ in atTop,
      sqrt (23 / 10) * sqrt N < (nonzeroCount 2 (sqrt 2) N : ℝ) ∧
      sqrt (23 / 10) * sqrt N < (nonmaxCount 2 (-sqrt 2) N : ℝ) ∧
      sqrt (23 / 12) * sqrt N < (nonzeroCount 4 (sqrt 2) N : ℝ) ∧
      sqrt (23 / 12) * sqrt N < (nonmaxCount 4 (-sqrt 2) N : ℝ) := by
  have h (b : ℕ) (hb : 2 ≤ b) := monic_allRadix_eventually_23_20 hb (s := 0) (p := -2)
    irrational_sqrt_two (neg_lt_self (by positivity)) (by norm_num)
    (by rw [mul_neg, ← pow_two, sq_sqrt (by norm_num)]; norm_num)
  have h₂ := h 2 (by decide)
  have h₄ := h 4 (by decide)
  rw [radixK_base2, show (23 : ℝ) / 20 * 2 = 23 / 10 by norm_num] at h₂
  rw [radixK_base4, show (23 : ℝ) / 20 * (5 / 3) = 23 / 12 by norm_num] at h₄
  filter_upwards [h₂, h₄] with N he₂ he₄
  exact ⟨he₂.1, he₂.2, he₄.1, he₄.2⟩

private theorem halved_sqrt_two_data :
    Irrational (sqrt 2 / 2) ∧ -(sqrt 2 / 2) < sqrt 2 / 2 ∧
      (2 : ℝ) * (sqrt 2 / 2 + -(sqrt 2 / 2)) = (0 : ℤ) ∧
      (2 : ℝ) * ((sqrt 2 / 2) * -(sqrt 2 / 2)) = (-1 : ℤ) := by
  refine ⟨by simpa using irrational_sqrt_two.div_ratCast (q := 2) (by norm_num),
    neg_lt_self (by positivity), by ring, ?_⟩
  have h := sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
  nlinarith only [h]

/-- The polynomial \(2X^2-1\) has a lossless transfer in base four and a
carry-window transfer in base three. -/
theorem nonmonic_sqrt_two_examples :
    (sqrtCountBounds (5 / 3) (nonzeroCount 4 (sqrt 2 / 2)) ∧
      sqrtCountBounds (5 / 3) (nonmaxCount 4 (-(sqrt 2 / 2)))) ∧
    (sqrtCountBounds (1 / 4) (nonzeroCount 3 (sqrt 2 / 2)) ∧
      sqrtCountBounds (1 / 4) (nonmaxCount 3 (-(sqrt 2 / 2)))) := by
  obtain ⟨hI, hlt, hs, hp⟩ := halved_sqrt_two_data
  have h₄ := localized_monic_allRadix_bounds (b := 4) (a := 2) (t := 1)
    (by decide) (by decide) (by decide) hI hlt hs hp
  have h₃ := nonmonic_allRadix_bounds (b := 3) (a := 2) (by decide) (by decide) hI hlt hs hp
  have hw : Nat.clog 3 2 = 1 := by decide
  rw [radixK_base4] at h₄
  simp only [hw, radixK_base3] at h₃
  norm_num at h₃
  exact ⟨h₄, h₃⟩

end NormalityChecker.Phase58AllRadixQuadratic

