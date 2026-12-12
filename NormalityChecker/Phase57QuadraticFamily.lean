module

public import NormalityChecker.ClassicalDigitBounds
public import Mathlib.Analysis.Real.Pi.Bounds
public import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
public import Mathlib.Algebra.Polynomial.Roots
import NormalityChecker.ConstraintSynthesis

/-!
# Binary digits of real monic quadratics

The coefficient at position zero is unused. Intervals of columns are represented by their
predecessors: `Ico l u` represents columns `l + 1` through `u`.
-/

open Filter Finset Real
open scoped BigOperators Topology

@[expose] public section

namespace NormalityChecker.Phase57QuadraticFamily

open ClassicalDigitBounds SimpleNormalityKernel

noncomputable def leadingConstant : ℝ := sqrt (8 / π)

noncomputable def endpointConstant : ℝ := (40 * sqrt 3) ^ (-(4 / 5 : ℝ))

noncomputable def overshootConstant : ℝ :=
  endpointConstant * (2 : ℝ) ^ (-(3 / 5 : ℝ)) / (6 * leadingConstant)

def intervalDefect (a : ℕ → ℤ) (l u : ℕ) : ℤ :=
  ∑ n ∈ Ico l u, |squareCoefficient a (n + 1) - 2|

def intervalPairMass (a : ℕ → ℤ) (l u : ℕ) : ℤ :=
  ∑ n ∈ Ico l u, squareCoefficient a (n + 1)

def carryAllowance (a : ℕ → ℤ) (B : ℤ) (N : ℕ) : ℤ :=
  (8 + 2 * B) * binaryOnes a N + 2 * B + 5

private theorem fract_ne_zero {x : ℝ} (hx : Irrational x) : Int.fract x ≠ 0 := by
  intro h
  exact hx.ne_int ⌊x⌋ (sub_eq_zero.mp h)

private theorem shift_mul_phase (b r n : ℕ) (x : ℝ) :
    shift b ((b : ℝ) ^ r * x) n = shift b x (r + n) := by
  unfold shift
  rw [pow_add]
  congr 1
  ring

private theorem shift_fract_phase (b n : ℕ) (x : ℝ) :
    shift b (Int.fract x) n = shift b x n := by
  unfold shift
  have h : Int.fract x = x - (⌊x⌋ : ℤ) := rfl
  rw [h, mul_sub]
  rw [show ((b : ℝ) ^ n) * (↑⌊x⌋ : ℝ) = (((b : ℤ) ^ n * ⌊x⌋ : ℤ) : ℝ) by
    simp only [Int.cast_mul, Int.cast_pow, Int.cast_natCast]]
  exact Int.fract_sub_intCast _ _

private theorem shift_ne_zero {b : ℕ} (hb : 0 < b) {x : ℝ} (hx : Irrational x) (n : ℕ) :
    shift b x n ≠ 0 := by
  unfold shift
  exact fract_ne_zero (by
    rw [← Nat.cast_pow]
    exact hx.natCast_mul (pow_ne_zero _ hb.ne'))

/-- Translate the larger irrational root to its fractional part.
The translated monic equation has positive integral coefficients with `C ≤ B`. -/
theorem root_translate_positive {s p : ℤ} {x x' : ℝ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    let B : ℤ := 2 * ⌊x⌋ - s
    let C : ℤ := -(⌊x⌋ ^ 2 - s * ⌊x⌋ + p)
    0 < Int.fract x ∧ Int.fract x < 1 ∧ 0 < B ∧ 0 < C ∧ C ≤ B ∧
      Int.fract x ^ 2 + (B : ℝ) * Int.fract x = C := by
  dsimp only
  let B : ℤ := 2 * ⌊x⌋ - s
  let C : ℤ := -(⌊x⌋ ^ 2 - s * ⌊x⌋ + p)
  let y := Int.fract x
  have hy : 0 < y := lt_of_le_of_ne (Int.fract_nonneg x) (fract_ne_zero hx).symm
  have hy' : y < 1 := Int.fract_lt_one x
  have he : y * (y + (B : ℝ)) = C := by
    change (x - (⌊x⌋ : ℤ)) * (x - (⌊x⌋ : ℤ) + ((2 * ⌊x⌋ - s : ℤ) : ℝ)) =
      ((-(⌊x⌋ ^ 2 - s * ⌊x⌋ + p) : ℤ) : ℝ)
    simp only [Int.cast_sub, Int.cast_add, Int.cast_mul, Int.cast_neg, Int.cast_pow, Int.cast_ofNat]
    rw [← hs, ← hp]
    ring
  have hB₂ : (-2 : ℝ) < B := by
    change (-2 : ℝ) < ((2 * ⌊x⌋ - s : ℤ) : ℝ)
    simp only [Int.cast_sub, Int.cast_mul, Int.cast_ofNat]
    rw [← hs]
    change x - (⌊x⌋ : ℤ) < 1 at hy'
    linarith
  have hB : 0 < B := by
    have hB₁ : (-2 : ℤ) < B := by exact_mod_cast hB₂
    by_contra! h
    interval_cases B
    · norm_num at he
      have h₁ : (C : ℝ) < 0 := he ▸ mul_neg_of_pos_of_neg hy (by linarith)
      have h₂ : (-1 : ℝ) < C := by nlinarith [sq_nonneg y]
      have h₃ : C < 0 := by exact_mod_cast h₁
      have h₄ : (-1 : ℤ) < C := by exact_mod_cast h₂
      omega
    · norm_num at he
      have h₁ : (0 : ℝ) < C := he ▸ mul_pos hy hy
      have h₂ : (C : ℝ) < 1 := by nlinarith [mul_pos hy (sub_pos.mpr hy')]
      have h₃ : 0 < C := by exact_mod_cast h₁
      have h₄ : C < 1 := by exact_mod_cast h₂
      omega
  have hBr : (0 : ℝ) < B := by exact_mod_cast hB
  have hCr : (0 : ℝ) < C := he ▸ mul_pos hy (by positivity)
  have hCB : (C : ℝ) < B + 1 := by
    nlinarith [mul_pos (sub_pos.mpr hy') (show 0 < y + (B : ℝ) from by positivity)]
  have hCB' : C < B + 1 := by exact_mod_cast hCB
  have hC : 0 < C := by exact_mod_cast hCr
  exact ⟨hy, hy', hB, hC, by omega, by linarith [he]⟩

/-- Complementary fractional parts for irrational real numbers of integral trace. -/
theorem trace_fract {s : ℤ} {x x' : ℝ} (hx : Irrational x) (hs : x + x' = s) :
    Int.fract x' = 1 - Int.fract x := by
  have hfloor : ⌊x'⌋ = s - ⌊x⌋ - 1 := by
    apply Int.floor_eq_iff.mpr
    simp only [Int.cast_sub, Int.cast_one]
    have h := Int.fract_lt_one x
    have h' := lt_of_le_of_ne (Int.fract_nonneg x) (fract_ne_zero hx).symm
    change x - (⌊x⌋ : ℤ) < 1 at h
    change 0 < x - (⌊x⌋ : ℤ) at h'
    constructor <;> linarith
  change x' - (⌊x'⌋ : ℤ) = 1 - (x - (⌊x⌋ : ℤ))
  simp only [hfloor, Int.cast_sub, Int.cast_one]
  linarith

/-- The two greedy radix digits add to the largest digit at every position. -/
theorem trace_digit_complement {b : ℕ} (hb : 0 < b) {x x' : ℝ} {s : ℤ}
    (hx : Irrational x) (hs : x + x' = s) (n : ℕ) :
    wordAt b 1 x' n + wordAt b 1 x n = b - 1 := by
  have h : shift b x' n = shift b (-x) n := by
    unfold shift
    rw [show x' = -x + (s : ℝ) by linarith, mul_add,
      show (b : ℝ) ^ n * (s : ℝ) = (((b : ℤ) ^ n * s : ℤ) : ℝ) by
        simp only [Int.cast_mul, Int.cast_pow, Int.cast_natCast],
      Int.fract_add_intCast]
  have hw : wordAt b 1 x' n = wordAt b 1 (-x) n := by simp only [wordAt, h]
  rw [hw]
  exact wordAt_neg_add hb x n (shift_ne_zero hb hx _)

private theorem ones_sum {a : ℕ → ℤ} (ha₀ : a 0 = 0) (N : ℕ) :
    (∑ n ∈ range (N + 1), a n) = binaryOnes a N := by
  rw [sum_range_succ', ha₀, add_zero, binaryOnes]

private theorem ones_mono {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n) :
    Monotone (binaryOnes a) :=
  fun _ _ h => sum_le_sum_of_subset_of_nonneg (range_mono h) fun _ _ _ => ha _

private theorem squareCoefficient_nonneg {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n) (n : ℕ) :
    0 ≤ squareCoefficient a n := sum_nonneg fun p _ => mul_nonneg (ha p.1) (ha p.2)

private theorem squareCoefficient_le_ones_add {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (n h : ℕ) :
    squareCoefficient a (n + h) ≤ binaryOnes a n + h := by
  rw [squareCoefficient, Nat.sum_antidiagonal_eq_sum_range_succ (fun i j => a i * a j)]
  calc
    _ ≤ ∑ i ∈ range (n + h + 1), a i := by
      exact sum_le_sum fun i _ => mul_le_of_le_one_right (ha i).1 (ha _).2
    _ ≤ _ := by
      rw [show n + h + 1 = n + 1 + h by omega, sum_range_add, ones_sum ha₀]
      gcongr
      simpa using (sum_le_sum (s := range h) fun i _ => (ha (n + 1 + i)).2)

private theorem bit_tail_hasSum (y : ℝ) (k : ℕ) :
    HasSum (fun j : ℕ => (binaryCoefficient y (k + j + 1) : ℝ) / 2 ^ (j + 1))
      (shift 2 y k) := by
  have ht := (hasSum_nat_add_iff' 1).mpr
    (binaryCoefficient_hasSum (y := shift 2 y k) (Int.fract_nonneg _) (Int.fract_lt_one _))
  have hs (j : ℕ) : shift 2 (shift 2 y k) j = shift 2 y (k + j) := by
    change shift 2 (Int.fract ((2 : ℝ) ^ k * y)) j = _
    rw [shift_fract_phase]
    exact shift_mul_phase 2 k j y
  simpa only [sum_range_one, binaryCoefficient, Int.cast_zero, zero_div, sub_zero, wordAt,
    hs] using ht

/-- The actual integer carries of the positive orientation lie between one and the
one count plus `B + 2`, including at the initial cut. -/
theorem positiveCarry_bounds {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y ^ 2 + (B : ℝ) * y = C) (n : ℕ) :
    let a := binaryCoefficient y
    let T := quadraticCarry a (-B) (-C)
    1 ≤ T n ∧ T n ≤ binaryOnes a n + B + 2 := by
  let a := binaryCoefficient y
  let T := quadraticCarry a (-B) (-C)
  change 1 ≤ T n ∧ T n ≤ binaryOnes a n + B + 2
  have ha := binaryCoefficient_bounds y
  have hq : y ^ 2 - ((-B : ℤ) : ℝ) * y + (-C : ℤ) = 0 := by
    simp only [Int.cast_neg]
    linarith
  have ht := quadraticTail_hasSum (a := a) rfl (fun j => (ha j).1)
    (binaryCoefficient_hasSum hy₀ hy₁) hq n
  simp only [neg_mul, sub_neg_eq_add, Int.cast_add, Int.cast_mul] at ht
  have hBr : (0 : ℝ) < B := by exact_mod_cast hB
  have hb := (bit_tail_hasSum y n).mul_left (B : ℝ)
  have hl : (B : ℝ) * shift 2 y n ≤ (T n : ℝ) := by
    rw [← hb.tsum_eq, ← ht.tsum_eq]
    apply hb.summable.tsum_le_tsum _ ht.summable
    intro j
    rw [← mul_div_assoc]
    have hp : (0 : ℝ) ≤ squareCoefficient a (n + j + 1) := by
      exact_mod_cast squareCoefficient_nonneg (fun i => (ha i).1) _
    exact div_le_div_of_nonneg_right (by exact le_add_of_nonneg_left hp) (by positivity)
  have hg := hasSum_geometric_of_lt_one (by norm_num : 0 ≤ (1 / 2 : ℝ)) (by norm_num)
  have hj := hasSum_coe_mul_geometric_of_norm_lt_one (r := (1 / 2 : ℝ)) (by norm_num)
  have hh : HasSum (fun j : ℕ => ((binaryOnes a n : ℝ) + B + (j + 1)) / 2 ^ (j + 1))
      ((binaryOnes a n : ℝ) + B + 2) := by
    have H := (hasSum_nat_add_iff' 1).mpr ((hg.mul_left ((binaryOnes a n : ℝ) + B)).add hj)
    convert H using 1
    · funext j
      push_cast
      simp only [div_pow, one_pow]
      ring
    · norm_num
      ring
  have hu : (T n : ℝ) ≤ (binaryOnes a n : ℝ) + B + 2 := by
    rw [← ht.tsum_eq, ← hh.tsum_eq]
    apply ht.summable.tsum_le_tsum _ hh.summable
    intro j
    apply div_le_div_of_nonneg_right _ (by positivity)
    have hc : (squareCoefficient a (n + j + 1) : ℝ) ≤ (binaryOnes a n : ℝ) + (j + 1) := by
      exact_mod_cast (show squareCoefficient a (n + (j + 1)) ≤ binaryOnes a n + ((j + 1 : ℕ) : ℤ)
        from squareCoefficient_le_ones_add (a := a) rfl ha n (j + 1))
    have ha' : (a (n + j + 1) : ℝ) ≤ 1 := by exact_mod_cast (ha _).2
    linarith [mul_le_mul_of_nonneg_left ha' hBr.le]
  have hphase : 0 < shift 2 y n :=
    lt_of_le_of_ne (Int.fract_nonneg _) (shift_ne_zero (by decide) hy n).symm
  have hp : 0 < T n := by exact_mod_cast (mul_pos hBr hphase |>.trans_le hl)
  exact ⟨by omega, by exact_mod_cast hu⟩

private def oneCarry (T : ℕ → ℤ) (n : ℕ) : ℤ := if T n = 1 then 1 else 0

private theorem oneCarry_nonneg (T : ℕ → ℤ) (n : ℕ) : 0 ≤ oneCarry T n := by
  unfold oneCarry
  split <;> decide

private theorem oneCarry_prefix {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (B C : ℤ) (N : ℕ) :
    ∑ n ∈ range (N + 1), oneCarry (quadraticCarry a (-B) (-C)) n ≤ 1 + 2 * binaryOnes a N := by
  let T := quadraticCarry a (-B) (-C)
  change (∑ n ∈ range (N + 1), oneCarry T n) ≤ _
  have hp (n : ℕ) : oneCarry T (n + 1) ≤
      a (n + 1) + if 2 ∣ n + 1 then a ((n + 1) / 2) else 0 := by
    have hbit := ha (n + 1)
    have hdiag := ha ((n + 1) / 2)
    unfold oneCarry
    split
    · rename_i hT
      by_contra! h
      have hz : a (n + 1) = 0 := by split at h <;> omega
      have hd : ¬ 2 ∣ n + 1 ∨ a ((n + 1) / 2) = 0 := by
        by_cases he : 2 ∣ n + 1
        · simp only [he, ite_true, hz, zero_add] at h
          exact Or.inr (by omega)
        · exact Or.inl he
      have hrec : T (n + 1) = 2 * T n - squareCoefficient a (n + 1) := by
        change 2 * T n - squareCoefficient a (n + 1) + (-B) * a (n + 1) = _
        simp [hz]
      obtain ⟨z, hz'⟩ := squareCoefficient_even_of_no_diagonal hd
      omega
    · split <;> omega
  have hd : (∑ n ∈ range N, if 2 ∣ n + 1 then a ((n + 1) / 2) else 0) ≤ binaryOnes a N := by
    rw [← sum_filter, ← ones_sum ha₀]
    apply sum_le_sum_of_injOn (fun n : ℕ => (n + 1) / 2)
    · intro i hi j hj hij
      have hi := (mem_filter.mp (show i ∈ _ from hi)).2
      have hj := (mem_filter.mp (show j ∈ _ from hj)).2
      change (i + 1) / 2 = (j + 1) / 2 at hij
      omega
    · intro i hi
      obtain ⟨j, hj, rfl⟩ := mem_image.mp hi
      have := mem_range.mp (mem_filter.mp hj).1
      exact mem_range.mpr (by omega)
    · intro i _
      rfl
    · intro i _ _
      exact (ha i).1
  have h0 : oneCarry T 0 ≤ 1 := by unfold oneCarry; split <;> decide
  have hsum := sum_le_sum (s := range N) fun n _ => hp n
  rw [sum_add_distrib] at hsum
  rw [sum_range_succ']
  change _ + _ ≤ _
  change _ ≤ binaryOnes a N + _ at hsum
  linarith

private theorem sum_Ico_succ_sub (f : ℕ → ℤ) {l u : ℕ} (h : l ≤ u) :
    (∑ n ∈ Ico l u, (f n - f (n + 1))) = f l - f u := by
  rw [sum_Ico_eq_sub _ h, sum_sub_distrib, sum_sub_distrib]
  have ht (N : ℕ) : (∑ n ∈ range N, f n) - (∑ n ∈ range N, f (n + 1)) = f 0 - f N := by
    have h := sum_range_succ f N
    rw [sum_range_succ'] at h
    linarith
  linarith [ht l, ht u]

/-- Interval stability for positive carries. The sole parity exception at the initial
carry is included in `carryAllowance`. -/
theorem interval_carry_stability {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y ^ 2 + (B : ℝ) * y = C)
    {l u N : ℕ} (hlu : l ≤ u) (huN : u ≤ N) :
    intervalDefect (binaryCoefficient y) l u ≤
      3 * (intervalPairMass (binaryCoefficient y) l u - 2 * (u - l : ℕ)) +
        2 * carryAllowance (binaryCoefficient y) B N := by
  let a := binaryCoefficient y
  let T := quadraticCarry a (-B) (-C)
  let s (n : ℕ) := T n - 2
  let d (n : ℕ) := max 0 (2 - squareCoefficient a (n + 1))
  let e := oneCarry T
  have ha := binaryCoefficient_bounds y
  have hT := positiveCarry_bounds hy hy₀ hy₁ hB hquad
  have hs (n : ℕ) : -e n ≤ s n := by
    have h := (hT n).1
    change 1 ≤ T n at h
    dsimp [e, oneCarry, s]
    split <;> omega
  have hrec (n : ℕ) :
      squareCoefficient a (n + 1) - 2 = s (n + 1) + 2 * (s n - s (n + 1)) - B * a (n + 1) := by
    have h : T (n + 1) = 2 * T n - squareCoefficient a (n + 1) + (-B) * a (n + 1) := rfl
    dsimp only [s]
    linarith
  have hloc (n : ℕ) : d n - 2 * e n - e (n + 1) - B * a (n + 1) ≤ s (n + 1) := by
    have he (j : ℕ) : 0 ≤ e j := oneCarry_nonneg T j
    by_cases h : squareCoefficient a (n + 1) ≤ 2
    · dsimp [d]
      rw [max_eq_right (by omega)]
      linarith [hrec n, hs n, he (n + 1)]
    · dsimp [d]
      rw [max_eq_left (by omega)]
      have := mul_nonneg hB.le (ha (n + 1)).1
      linarith [hs (n + 1), he n]
  have hrestrict (f : ℕ → ℤ) (hf : ∀ i, 0 ≤ f i) (r : ℕ) (hr : r ≤ 1) :
      ∑ n ∈ Ico l u, f (n + r) ≤ ∑ n ∈ range (N + 1), f n := by
    apply sum_le_sum_of_injOn (fun n : ℕ => n + r)
    · intro i _ j _ h
      change i + r = j + r at h
      omega
    · intro j hj
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hj
      exact mem_range.mpr (by have := (mem_Ico.mp hi).2; omega)
    · intro i _
      rfl
    · intro i _ _
      exact hf i
  have hE := oneCarry_prefix (a := a) rfl ha B C N
  have he₀ := (hrestrict e (oneCarry_nonneg T) 0 (by decide)).trans hE
  have he₁ := (hrestrict e (oneCarry_nonneg T) 1 (by decide)).trans hE
  simp only [Nat.add_zero] at he₀
  have hS : ∑ n ∈ Ico l u, a (n + 1) ≤ binaryOnes a N :=
    (sum_le_sum_of_subset_of_nonneg (fun _ hn => mem_range.mpr (by have := (mem_Ico.mp hn).2; omega))
      (fun n _ _ => (ha (n + 1)).1))
  have hend : s u - s l ≤ binaryOnes a N + B + 1 := by
    have h₀ := (hT l).1
    have h₁ := (hT u).2
    change 1 ≤ T l at h₀
    change T u ≤ binaryOnes a u + B + 2 at h₁
    dsimp only [s]
    linarith [ones_mono (fun n => (ha n).1) huN]
  have himp := sum_le_sum (s := Ico l u) fun n _ => hloc n
  simp only [sum_sub_distrib, ← mul_sum] at himp
  have hmass := sum_congr rfl (fun n (_ : n ∈ Ico l u) => hrec n)
  simp only [sum_sub_distrib, sum_add_distrib, ← mul_sum, sum_const, nsmul_eq_mul,
    Nat.card_Ico, sum_Ico_succ_sub s hlu] at hmass
  have habs : intervalDefect a l u =
      intervalPairMass a l u - 2 * (u - l : ℕ) + 2 * ∑ n ∈ Ico l u, d n := by
    have hh (n : ℕ) : |squareCoefficient a (n + 1) - 2| =
        (squareCoefficient a (n + 1) - 2) + 2 * d n := by
      dsimp [d]
      by_cases h : squareCoefficient a (n + 1) ≤ 2
      · rw [abs_of_nonpos (by omega), max_eq_right (by omega)]
        omega
      · rw [abs_of_nonneg (by omega), max_eq_left (by omega)]
        omega
    simp only [intervalDefect, intervalPairMass, hh, sum_add_distrib, sum_sub_distrib,
      ← mul_sum, sum_const, nsmul_eq_mul, Nat.card_Ico]
    ring
  have hBS := mul_le_mul_of_nonneg_left hS hB.le
  change intervalDefect a l u ≤ _
  unfold carryAllowance intervalPairMass at habs ⊢
  nlinarith

private theorem pair_rows {a : ℕ → ℤ} (ha₀ : a 0 = 0) (N : ℕ) :
    binaryPairs a N = ∑ i ∈ range (N + 1), a i * binaryOnes a (N - i) := by
  let f (p : ℕ × ℕ) := a p.1 * a p.2
  have hm (p : ℕ × ℕ) : p ∈ pairsInTriangle N ↔ p.1 + p.2 ≤ N := by
    simp only [pairsInTriangle, mem_filter, mem_product, mem_range]
    omega
  rw [binaryPairs_eq_triangle ha₀]
  change (∑ p ∈ pairsInTriangle N, f p) = _
  rw [← sum_fiberwise_of_maps_to (t := range (N + 1)) (g := Prod.fst)
    (fun p hp => mem_range.mpr (by have := (hm p).mp hp; omega)) f]
  apply sum_congr rfl
  intro i hi
  rw [← ones_sum ha₀, mul_sum]
  refine sum_bij (fun p _ => p.2) ?_ ?_ ?_ ?_
  · intro p hp
    simp only [mem_filter, hm] at hp
    exact mem_range.mpr (by omega)
  · intro p hp q hq hpq
    exact Prod.ext ((mem_filter.mp hp).2.trans (mem_filter.mp hq).2.symm) hpq
  · intro j hj
    refine ⟨(i,j), mem_filter.mpr ⟨(hm _).mpr ?_, rfl⟩, rfl⟩
    have := mem_range.mp hi
    have := mem_range.mp hj
    omega
  · intro p hp
    rw [← (mem_filter.mp hp).2]

open MeasureTheory

private theorem quarter_circle_integral (N : ℝ) (hN : 0 < N) :
    (∫ t in (0 : ℝ)..sqrt N, sqrt (N - t ^ 2)) = π * N / 4 := by
  have hhalf : (∫ t in (0 : ℝ)..1, sqrt (1 - t ^ 2)) = π / 4 := by
    let f (x : ℝ) := sqrt (1 - x ^ 2)
    have hf : Continuous f := by dsimp [f]; fun_prop
    have h := intervalIntegral.integral_add_adjacent_intervals
      (hf.intervalIntegrable (μ := volume) (-1) 0) (hf.intervalIntegrable (μ := volume) 0 1)
    have he : (∫ x in (-1 : ℝ)..0, f x) = ∫ x in (0 : ℝ)..1, f x := by
      have hneg : (fun x : ℝ => f (-x)) = f := funext fun x => by simp [f]
      simpa only [hneg, neg_zero] using (intervalIntegral.integral_comp_neg f (a := 0) (b := 1)).symm
    rw [he] at h
    change _ = (∫ t in (-1 : ℝ)..1, sqrt (1 - t ^ 2)) at h
    rw [integral_sqrt_one_sub_sq] at h
    change (∫ t in (0 : ℝ)..1, f t) = _
    linarith
  let R := sqrt N
  have hR : R ^ 2 = N := sq_sqrt hN.le
  have he (u : ℝ) : sqrt (N - (u * R) ^ 2) = R * sqrt (1 - u ^ 2) := by
    rw [← hR, show R ^ 2 - (u * R) ^ 2 = R ^ 2 * (1 - u ^ 2) by ring,
      Real.sqrt_mul (sq_nonneg R), sqrt_sq (sqrt_nonneg N)]
  have h := intervalIntegral.mul_integral_comp_mul_right
    (f := fun t => sqrt (N - t ^ 2)) (a := 0) (b := 1) (c := R)
  simp only [zero_mul, one_mul, he, intervalIntegral.integral_const_mul, hhalf] at h
  change _ = π * N / 4
  rw [← h, ← hR]
  ring

private theorem layer_sum_le {a : ℕ → ℤ} (ha₀ : a 0 = 0) (N : ℕ) (hN : 0 < N)
    {c D : ℝ} (hc : 0 ≤ c)
    (henv : ∀ j ≤ N, (binaryOnes a j : ℝ) ≤ c * sqrt j + D) :
    ∑ i ∈ range (N + 1), (a i : ℝ) * sqrt ((N : ℝ) - i) ≤ c * (π * N / 4) + D * sqrt N := by
  let R := sqrt (N : ℝ)
  let f (i : ℕ) := (Set.Ioc 0 (sqrt ((N : ℝ) - i))).indicator (fun _ => (a i : ℝ))
  let g (t : ℝ) := c * sqrt ((N : ℝ) - t ^ 2) + D
  have hR : 0 ≤ R := sqrt_nonneg _
  have hInt (i : ℕ) : IntegrableOn (f i) (Set.Ioc 0 R) :=
    ((continuous_const (y := (a i : ℝ))).intervalIntegrable (μ := volume) 0 R).1.indicator
      measurableSet_Ioc
  have hlayer (i : ℕ) :
      (∫ t in Set.Ioc 0 R, f i t) = (a i : ℝ) * sqrt ((N : ℝ) - i) := by
    have hsub : Set.Ioc 0 (sqrt ((N : ℝ) - i)) ⊆ Set.Ioc 0 R :=
      Set.Ioc_subset_Ioc le_rfl (sqrt_le_sqrt (by simp))
    dsimp only [f]
    rw [setIntegral_indicator measurableSet_Ioc, Set.inter_eq_right.mpr hsub,
      ← intervalIntegral.integral_of_le (sqrt_nonneg _), intervalIntegral.integral_const]
    simp only [sub_zero, smul_eq_mul, mul_comm]
  have hcomp (t : ℝ) (ht : t ∈ Set.Ioc 0 R) :
      (∑ i ∈ range (N + 1), f i t) ≤ g t := by
    have ht₀ := ht.1.le
    have ht₂ : t ^ 2 ≤ N := (sq_le_sq₀ ht₀ hR).mpr ht.2 |>.trans_eq (sq_sqrt (Nat.cast_nonneg N))
    let j := ⌊(N : ℝ) - t ^ 2⌋₊
    have hjr : (j : ℝ) ≤ (N : ℝ) - t ^ 2 := Nat.floor_le (sub_nonneg.mpr ht₂)
    have hj : j ≤ N := Nat.cast_le.mp (hjr.trans (sub_le_self _ (sq_nonneg t)))
    have hf : (∑ i ∈ range (N + 1), f i t) = (binaryOnes a j : ℝ) := by
      rw [← ones_sum ha₀, Int.cast_sum]
      have h (i : ℕ) :
          t ∈ Set.Ioc 0 (sqrt ((N : ℝ) - i)) ↔ i ∈ range (j + 1) := by
        by_cases hiN : i ≤ N
        · rw [Set.mem_Ioc, and_iff_right ht.1, le_sqrt ht₀ (sub_nonneg.mpr (Nat.cast_le.mpr hiN)),
            mem_range]
          constructor
          · intro hi
            exact Nat.lt_succ_of_le (Nat.le_floor (by linarith))
          · intro hi
            have hi' : (i : ℝ) ≤ j := Nat.cast_le.mpr (Nat.le_of_lt_succ hi)
            linarith
        · rw [sqrt_eq_zero_of_nonpos (sub_nonpos.mpr (Nat.cast_le.mpr (le_of_not_ge hiN)))]
          exact iff_of_false (fun h => (not_le_of_gt ht.1) h.2)
            (fun h => hiN ((Nat.le_of_lt_succ (mem_range.mp h)).trans hj))
      simp only [f, Set.indicator, h, ← sum_filter]
      congr 1
      ext i
      simp only [mem_filter, mem_range]
      omega
    rw [hf]
    exact (henv j hj).trans (add_le_add_left (mul_le_mul_of_nonneg_left (sqrt_le_sqrt hjr) hc) _)
  have hg : Continuous g := by dsimp [g]; fun_prop
  have hmono := setIntegral_mono_on (integrable_finsetSum _ fun i _ => hInt i)
    ((hg.intervalIntegrable (μ := volume) 0 R).1) measurableSet_Ioc hcomp
  rw [integral_finsetSum _ (fun i _ => hInt i)] at hmono
  simp_rw [hlayer] at hmono
  rw [← intervalIntegral.integral_of_le hR] at hmono
  change _ ≤ ∫ t in (0 : ℝ)..R, (c * sqrt ((N : ℝ) - t ^ 2) + D) at hmono
  have hf : Continuous (fun t : ℝ => c * sqrt ((N : ℝ) - t ^ 2)) := by fun_prop
  rwa [intervalIntegral.integral_add (hf.intervalIntegrable 0 R)
    ((continuous_const (y := D)).intervalIntegrable 0 R), intervalIntegral.integral_const_mul,
    quarter_circle_integral _ (Nat.cast_pos.mpr hN), intervalIntegral.integral_const, sub_zero,
    smul_eq_mul, mul_comm R D] at hmono

private theorem leadingConstant_pos : 0 < leadingConstant := by
  unfold leadingConstant
  positivity

private theorem leadingConstant_sq : leadingConstant ^ 2 = 8 / π :=
  sq_sqrt (by positivity)

private theorem leadingConstant_lt_eight_fifths : leadingConstant < 8 / 5 := by
  unfold leadingConstant
  rw [sqrt_lt' (by norm_num), div_lt_iff₀ pi_pos]
  nlinarith [Real.pi_gt_d2]

private theorem leadingConstant_gt_one : 1 < leadingConstant := by
  unfold leadingConstant
  rw [lt_sqrt (by norm_num), lt_div_iff₀ pi_pos]
  linarith [Real.pi_lt_four]

/-- Finite convolution bound for a common additive error in the square-root envelope. -/
theorem pairMass_le_abel_envelope {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n) (N : ℕ) {D : ℝ} (hD : 0 ≤ D)
    (henv : ∀ j ≤ N, (binaryOnes a j : ℝ) ≤ leadingConstant * sqrt j + D) :
    (binaryPairs a N : ℝ) ≤ 2 * N + 2 * leadingConstant * sqrt N * D + D ^ 2 := by
  by_cases hN : N = 0
  · simpa [hN, binaryPairs] using sq_nonneg D
  rw [pair_rows ha₀, Int.cast_sum]
  have hc := leadingConstant_pos.le
  have hfirst : (∑ i ∈ range (N + 1), ((a i * binaryOnes a (N - i) : ℤ) : ℝ)) ≤
      ∑ i ∈ range (N + 1), (a i : ℝ) * (leadingConstant * sqrt ((N : ℝ) - i) + D) := by
    apply sum_le_sum
    intro i hi
    rw [Int.cast_mul, ← Nat.cast_sub (Nat.le_of_lt_succ (mem_range.mp hi))]
    exact mul_le_mul_of_nonneg_left (henv _ (Nat.sub_le _ _)) (by exact_mod_cast ha i)
  refine hfirst.trans ?_
  simp_rw [mul_add, mul_left_comm _ leadingConstant]
  rw [sum_add_distrib, ← mul_sum, ← sum_mul, ← Int.cast_sum, ones_sum ha₀]
  have h₁ := mul_le_mul_of_nonneg_left
    (layer_sum_le ha₀ N (Nat.pos_of_ne_zero hN) hc henv) hc
  have h₂ := mul_le_mul_of_nonneg_right (henv N le_rfl) hD
  have hπ : leadingConstant * (leadingConstant * (π * N / 4)) = 2 * N := by
    rw [show leadingConstant * (leadingConstant * (π * N / 4)) =
      leadingConstant ^ 2 * (π * N / 4) by ring, leadingConstant_sq]
    field_simp
    ring
  linarith only [h₁, h₂, hπ]

/-- The positive quadratic's initial interval defect under a finite upper envelope. -/
theorem pairDefect_le_envelope {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y ^ 2 + (B : ℝ) * y = C)
    (N : ℕ) {D : ℝ} (hD : 0 ≤ D)
    (henv : ∀ j ≤ N, (binaryOnes (binaryCoefficient y) j : ℝ) ≤ leadingConstant * sqrt j + D) :
    let a := binaryCoefficient y
    (intervalDefect a 0 N : ℝ) ≤
      6 * leadingConstant * sqrt N * D + 3 * D ^ 2 + 2 * (carryAllowance a B N : ℝ) := by
  let a := binaryCoefficient y
  have h := interval_carry_stability hy hy₀ hy₁ hB hquad (l := 0) (u := N) (N := N)
    (Nat.zero_le _) le_rfl
  simp only [intervalPairMass, Nat.sub_zero, Nat.Ico_zero_eq_range] at h
  change intervalDefect a 0 N ≤ 3 * (binaryPairs a N - 2 * (N : ℤ)) + 2 * carryAllowance a B N at h
  have hr : (intervalDefect a 0 N : ℝ) ≤
      3 * ((binaryPairs a N : ℝ) - 2 * N) + 2 * (carryAllowance a B N : ℝ) := by exact_mod_cast h
  have hvol := pairMass_le_abel_envelope (a := a) rfl
    (fun n => (binaryCoefficient_bounds y n).1) N hD henv
  dsimp only
  linarith only [hr, hvol]

private theorem rpow_ratio_tendsto_zero {p q : ℝ} (hpq : p < q) :
    Tendsto (fun n : ℕ => (n : ℝ) ^ p / (n : ℝ) ^ q) atTop (𝓝 0) := by
  have ht := (tendsto_rpow_neg_atTop (sub_pos.mpr hpq)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  apply ht.congr'
  filter_upwards [eventually_gt_atTop (0 : ℕ)] with n hn
  rw [← rpow_sub (Nat.cast_pos.mpr hn), neg_sub]
  rfl

private theorem sqrt_tendsto_atTop : Tendsto (fun n : ℕ => sqrt n) atTop atTop := by
  simp_rw [sqrt_eq_rpow]
  exact (tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 1 / 2)).comp tendsto_natCast_atTop_atTop

private theorem fifth_power_rpow (x : ℝ) (hx : 0 ≤ x) (m : ℕ) :
    (x ^ ((m : ℝ) / 5)) ^ (5 : ℕ) = x ^ m := by
  rw [← rpow_mul_natCast hx, show (m : ℝ) / 5 * ((5 : ℕ) : ℝ) = (m : ℝ) by push_cast; ring,
    rpow_natCast]

/-- The exact overshoot constant in the paper proof exceeds the stated rational threshold. -/
theorem overshootConstant_gt_one_over_480 : 1 / 480 < overshootConstant := by
  have hx : (0 : ℝ) < 40 * sqrt 3 := by positivity
  have h70 : 40 * sqrt 3 < 70 := by
    have h : sqrt 3 < 7 / 4 := (sqrt_lt' (by norm_num)).mpr (by norm_num)
    linarith
  have h30 : (40 * sqrt 3) ^ (4 / 5 : ℝ) < 30 := by
    by_contra! h
    have h₁ := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 30) h 5
    have h₂ := pow_lt_pow_left₀ h70 hx.le (by decide : (4 : ℕ) ≠ 0)
    rw [show (4 / 5 : ℝ) = ((4 : ℕ) : ℝ) / 5 by norm_num, fifth_power_rpow _ hx.le] at h₁
    norm_num at h₁ h₂
    linarith
  have h₈ : (2 : ℝ) ^ (3 / 5 : ℝ) < 8 / 5 := by
    by_contra! h
    have h₁ := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 8 / 5) h 5
    rw [show (3 / 5 : ℝ) = ((3 : ℕ) : ℝ) / 5 by norm_num, fifth_power_rpow _ (by norm_num)] at h₁
    norm_num at h₁
  have hc : leadingConstant < 5 / 3 := leadingConstant_lt_eight_fifths.trans (by norm_num)
  have hc₀ := leadingConstant_pos
  have hproduct : (40 * sqrt 3) ^ (4 / 5 : ℝ) * (2 : ℝ) ^ (3 / 5 : ℝ) *
      (6 * leadingConstant) < (30 : ℝ) * (8 / 5) * (6 * (5 / 3)) := by
    gcongr
  have h : overshootConstant =
      ((40 * sqrt 3) ^ (4 / 5 : ℝ) * (2 : ℝ) ^ (3 / 5 : ℝ) * (6 * leadingConstant))⁻¹ := by
    unfold overshootConstant endpointConstant
    rw [rpow_neg hx.le, rpow_neg (by norm_num : (0 : ℝ) ≤ 2)]
    field_simp
  rw [h, ← one_div, div_lt_div_iff₀ (by norm_num) (by positivity)]
  norm_num at hproduct ⊢
  exact hproduct

/-- Unconditional square-root lower bound on the binary limsup of the positive orientation. -/
theorem quad_ones_leading_frequently {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y ^ 2 + (B : ℝ) * y = C)
    {r : ℝ} (hr : r < leadingConstant) :
    ∃ᶠ N : ℕ in atTop, r * sqrt N < (binaryOnes (binaryCoefficient y) N : ℝ) := by
  let a := binaryCoefficient y
  have ha := binaryCoefficient_bounds y
  change ∃ᶠ N : ℕ in atTop, r * sqrt N < (binaryOnes a N : ℝ)
  by_contra! henv
  have hpair : ∀ ε : ℝ, 0 < ε → ∀ᶠ N : ℕ in atTop, (2 - ε) * N ≤ (binaryPairs a N : ℝ) := by
    intro ε hε
    have hBr : (0 : ℝ) < B := by exact_mod_cast hB
    have hA : Tendsto (fun N : ℕ => ((8 + 2 * (B : ℝ)) * r * sqrt N + 2 * B + 5) / N)
        atTop (𝓝 0) := by
      have h₁ : Tendsto (fun N : ℕ => sqrt N / N) atTop (𝓝 0) := by
        simpa only [sqrt_eq_rpow, rpow_one] using
          (rpow_ratio_tendsto_zero (p := 1 / 2) (q := 1) (by norm_num))
      convert (h₁.const_mul ((8 + 2 * (B : ℝ)) * r)).add
        (tendsto_const_div_atTop_nhds_zero_nat (2 * (B : ℝ) + 5)) using 1
      · funext N
        ring
      · simp
    filter_upwards [henv, hA.eventually_lt_const hε, eventually_gt_atTop (0 : ℕ)] with N hN hE hn
    have hs : (0 : ℝ) ≤ (intervalDefect a 0 N : ℝ) := by
      exact_mod_cast (sum_nonneg (fun _ _ => abs_nonneg _) : 0 ≤ intervalDefect a 0 N)
    have h := interval_carry_stability hy hy₀ hy₁ hB hquad (l := 0) (u := N) (N := N)
      (Nat.zero_le _) le_rfl
    simp only [intervalPairMass, Nat.sub_zero, Nat.Ico_zero_eq_range] at h
    change intervalDefect a 0 N ≤ 3 * (binaryPairs a N - 2 * (N : ℤ)) + 2 * carryAllowance a B N at h
    have h' : (intervalDefect a 0 N : ℝ) ≤
        3 * ((binaryPairs a N : ℝ) - 2 * N) + 2 * (carryAllowance a B N : ℝ) := by exact_mod_cast h
    have henv' := mul_le_mul_of_nonneg_left hN (show 0 ≤ 8 + 2 * (B : ℝ) from by positivity)
    have hE' := (div_lt_iff₀ (Nat.cast_pos.mpr hn)).mp hE
    simp only [carryAllowance, Int.cast_add, Int.cast_mul, Int.cast_ofNat] at h'
    nlinarith only [h', hs, henv', hE', mul_nonneg hε.le (Nat.cast_nonneg N : (0 : ℝ) ≤ N)]
  obtain ⟨s, hrs, hsc⟩ := exists_between hr
  have hf := binaryOnes_sqrt_eight_pi_of_pairs (a := a) rfl ha hpair hsc
  have he := hf.and_eventually (henv.and (eventually_gt_atTop (0 : ℕ)))
  obtain ⟨n, hn₁, hn₂, hn₃⟩ := he.exists
  have hn := (le_div_iff₀ (sqrt_pos.mpr (Nat.cast_pos.mpr hn₃))).mp hn₁
  exact (not_lt_of_ge (hn.trans hn₂)) (mul_lt_mul_of_pos_right hrs (sqrt_pos.mpr (Nat.cast_pos.mpr hn₃)))

/-- The discrete saturation hypothesis of the Phase 54 endpoint estimate. -/
def Saturated (a : ℕ → ℤ) : Prop :=
  Tendsto (fun N : ℕ => (intervalDefect a 0 N : ℝ) / N) atTop (𝓝 0)

/-- The Phase 54 endpoint estimate, stated as an interface for the analytic argument. -/
def SaturationEndpoint (a : ℕ → ℤ) : Prop :=
  Saturated a → ∃ᶠ X : ℕ in atTop,
    endpointConstant * (X : ℝ) ^ (3 / 5 : ℝ) ≤ (intervalDefect a 0 (2 * X) : ℝ)

private theorem flat_envelope {a : ℕ → ℤ} (ha : ∀ n, a n ≤ 1)
    {c K p : ℝ} (hK : 0 ≤ K)
    (henv : ∀ᶠ n : ℕ in atTop, (binaryOnes a n : ℝ) ≤ c * sqrt n + K * (n : ℝ) ^ p)
    (hc : 0 ≤ c) :
    ∃ M : ℝ, 0 ≤ M ∧ ∀ n : ℕ, (binaryOnes a n : ℝ) ≤ c * sqrt n + K * (n : ℝ) ^ p + M := by
  obtain ⟨F, hF⟩ := eventually_atTop.mp henv
  refine ⟨F, Nat.cast_nonneg _, fun n => ?_⟩
  by_cases hn : F ≤ n
  · linarith [hF n hn, Nat.cast_nonneg (α := ℝ) F]
  · have hsmall : binaryOnes a n ≤ (n : ℤ) := by
      simpa [binaryOnes] using sum_le_sum (s := range n) (fun j _ => ha (j + 1))
    have hsmall' : (binaryOnes a n : ℝ) ≤ F :=
      (by exact_mod_cast hsmall : (binaryOnes a n : ℝ) ≤ n).trans
        (Nat.cast_le.mpr (le_of_not_ge hn))
    have hn' : 0 ≤ c * sqrt n + K * (n : ℝ) ^ p := by positivity
    linarith

/-- A putative eventual binary upper envelope forces saturation, with the leading
defect coefficient and an explicit square-root error. -/
theorem defect_from_overshoot_envelope {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y ^ 2 + (B : ℝ) * y = C)
    {K : ℝ} (hK : 0 ≤ K)
    (henv : ∀ᶠ N : ℕ in atTop,
      (binaryOnes (binaryCoefficient y) N : ℝ) ≤ leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ)) :
    Saturated (binaryCoefficient y) ∧
      ∃ H : ℝ, 0 ≤ H ∧ ∀ N : ℕ, 0 < N →
        (intervalDefect (binaryCoefficient y) 0 N : ℝ) ≤
          (6 * leadingConstant * K) * (N : ℝ) ^ (3 / 5 : ℝ) + H * sqrt N := by
  let a := binaryCoefficient y
  let c := leadingConstant
  have hc : 0 ≤ c := leadingConstant_pos.le
  obtain ⟨M, hM, hS⟩ := flat_envelope (a := a) (fun n => (binaryCoefficient_bounds y n).2)
    hK henv hc
  let H := 6 * c * M + 3 * (K + M) ^ 2 + 2 * (8 + 2 * (B : ℝ)) * (c + K + M) + 4 * B + 10
  have hBr : (0 : ℝ) ≤ B := by exact_mod_cast hB.le
  have hH : 0 ≤ H := by dsimp [H]; positivity
  have huv (N : ℕ) (hN : 0 < N) :
      (intervalDefect a 0 N : ℝ) ≤ (6 * c * K) * (N : ℝ) ^ (3 / 5 : ℝ) + H * sqrt N := by
    let t := (N : ℝ) ^ (1 / 10 : ℝ)
    have hN' : (0 : ℝ) < N := Nat.cast_pos.mpr hN
    have hN₁ : (1 : ℝ) ≤ N := by exact_mod_cast hN
    have ht₁ : 1 ≤ t := Real.one_le_rpow hN₁ (by norm_num)
    have ht : t ≤ sqrt N := by
      rw [sqrt_eq_rpow]
      exact rpow_le_rpow_of_exponent_le hN₁ (by norm_num)
    have hts : t ^ 2 ≤ sqrt N := by
      rw [sqrt_eq_rpow, ← rpow_mul_natCast hN'.le]
      exact rpow_le_rpow_of_exponent_le hN₁ (by norm_num)
    have hst : sqrt N * t = (N : ℝ) ^ (3 / 5 : ℝ) := by
      rw [sqrt_eq_rpow, ← rpow_add hN']
      norm_num
    have hs₁ : 1 ≤ sqrt N := by simpa using ht₁.trans ht
    have hp := pairDefect_le_envelope hy hy₀ hy₁ hB hquad N (D := K * t + M) (by positivity)
      (fun j hj => (hS j).trans (by
        have h := mul_le_mul_of_nonneg_left
          (rpow_le_rpow (Nat.cast_nonneg j) (Nat.cast_le.mpr hj) (by norm_num : (0 : ℝ) ≤ 1 / 10)) hK
        linarith only [h]))
    change (intervalDefect a 0 N : ℝ) ≤ 6 * c * sqrt N * (K * t + M) +
      3 * (K * t + M) ^ 2 + 2 * (carryAllowance a B N : ℝ) at hp
    have hD : K * t + M ≤ (K + M) * t := by nlinarith only [mul_nonneg hM (sub_nonneg.mpr ht₁)]
    have hD₂ : (K * t + M) ^ 2 ≤ (K + M) ^ 2 * sqrt N := by
      have hp₂ := (sq_le_sq₀ (by positivity) (by positivity)).mpr hD
      rw [mul_pow] at hp₂
      exact hp₂.trans (mul_le_mul_of_nonneg_left hts (sq_nonneg _))
    have hS' : (binaryOnes a N : ℝ) ≤ (c + K + M) * sqrt N := by
      nlinarith only [hS N, mul_le_mul_of_nonneg_left ht hK, mul_le_mul_of_nonneg_left hs₁ hM]
    have hA := mul_le_mul_of_nonneg_left hS' (show 0 ≤ 8 + 2 * (B : ℝ) by positivity)
    have hconst := mul_le_mul_of_nonneg_left hs₁ (show 0 ≤ 4 * (B : ℝ) + 10 by positivity)
    simp only [carryAllowance, Int.cast_add, Int.cast_mul, Int.cast_ofNat] at hp
    dsimp only [H]
    linear_combination (norm := ring_nf) hp + 3 * hD₂ + 2 * hA + hconst + 6 * c * K * hst
    exact le_rfl
  refine ⟨?_, H, hH, huv⟩
  have h₁ := (rpow_ratio_tendsto_zero (p := 3 / 5) (q := 1) (by norm_num)).const_mul (6 * c * K)
  have h₂ := (rpow_ratio_tendsto_zero (p := 1 / 2) (q := 1) (by norm_num)).const_mul H
  have hzero : Tendsto (fun n : ℕ => ((6 * c * K) * (n : ℝ) ^ (3 / 5 : ℝ) + H * sqrt n) / n)
      atTop (𝓝 0) := by
    simpa only [rpow_one, ← sqrt_eq_rpow, mul_zero, add_zero, add_div, mul_div_assoc] using h₁.add h₂
  change Tendsto (fun n : ℕ => (intervalDefect a 0 n : ℝ) / n) atTop (𝓝 0)
  apply squeeze_zero' ?_ ?_ hzero
  · exact Eventually.of_forall fun n => div_nonneg
      (by exact_mod_cast (sum_nonneg (fun _ _ => abs_nonneg _) : 0 ≤ intervalDefect a 0 n))
      (Nat.cast_nonneg _)
  · filter_upwards [eventually_gt_atTop (0 : ℕ)] with N hN
    exact div_le_div_of_nonneg_right (huv N hN) (Nat.cast_nonneg N)

/-- The analytic endpoint estimate implies the full overshoot for a normalized root. -/
theorem quad_ones_excess_of_saturation_endpoint {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y ^ 2 + (B : ℝ) * y = C)
    (hend : SaturationEndpoint (binaryCoefficient y)) {K : ℝ} (hK : K < overshootConstant) :
    ∃ᶠ N : ℕ in atTop, leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) <
      (binaryOnes (binaryCoefficient y) N : ℝ) := by
  by_contra! henv
  let L := max K 0
  have hL : 0 ≤ L := le_max_right _ _
  have hL' : L < overshootConstant :=
    max_lt_iff.mpr ⟨hK, (by norm_num : (0 : ℝ) < 1 / 480).trans overshootConstant_gt_one_over_480⟩
  have henv' : ∀ᶠ N : ℕ in atTop,
      (binaryOnes (binaryCoefficient y) N : ℝ) ≤ leadingConstant * sqrt N + L * (N : ℝ) ^ (1 / 10 : ℝ) := by
    filter_upwards [henv] with N hN
    refine hN.trans ?_
    exact add_le_add_right (mul_le_mul_of_nonneg_right (le_max_left K 0) (by positivity)) _
  obtain ⟨hsat, H, _, hupper⟩ := defect_from_overshoot_envelope hy hy₀ hy₁ hB hquad hL henv'
  let c := leadingConstant
  let δ := endpointConstant / (2 : ℝ) ^ (3 / 5 : ℝ) - 6 * c * L
  have hd : 0 < δ := by
    unfold overshootConstant at hL'
    rw [rpow_neg (by norm_num : (0 : ℝ) ≤ 2), ← div_eq_mul_inv] at hL'
    have h := (lt_div_iff₀ (mul_pos (by norm_num) leadingConstant_pos)).mp hL'
    dsimp [δ, c]
    linarith
  have ht : Tendsto (fun X : ℕ => H * sqrt ((2 : ℝ) * X) / ((2 : ℝ) * X) ^ (3 / 5 : ℝ))
      atTop (𝓝 0) := by
    have h := (rpow_ratio_tendsto_zero (p := 1 / 2) (q := 3 / 5) (by norm_num)).comp
      (show Tendsto (fun X : ℕ => 2 * X) atTop atTop from tendsto_atTop_mono
        (fun X => by change X ≤ 2 * X; omega) tendsto_id)
    simpa only [Function.comp_def, Nat.cast_mul, Nat.cast_ofNat, ← sqrt_eq_rpow, mul_div_assoc,
      mul_zero] using
      h.const_mul H
  obtain ⟨X, hX, hsmall, hX₀⟩ := ((hend hsat).and_eventually
    ((ht.eventually_lt_const hd).and (eventually_gt_atTop (0 : ℕ)))).exists
  have hD : 0 < (2 : ℝ) * X := by positivity
  have hsmall' := (div_lt_iff₀ (rpow_pos_of_pos hD _)).mp hsmall
  have hU := hupper (2 * X) (by omega)
  simp only [Nat.cast_mul, Nat.cast_ofNat] at hU
  have he : (endpointConstant / (2 : ℝ) ^ (3 / 5 : ℝ)) * ((2 : ℝ) * X) ^ (3 / 5 : ℝ) =
      endpointConstant * (X : ℝ) ^ (3 / 5 : ℝ) := by
    rw [mul_rpow (by norm_num) (Nat.cast_nonneg X)]
    field_simp
  dsimp only [δ] at hsmall'
  nlinarith only [hX, hU, hsmall', he]

/-- The one-indexed coefficient sum is the greedy count of binary ones. -/
theorem binaryOnes_eq_one_count (x : ℝ) (N : ℕ) :
    binaryOnes (binaryCoefficient x) N = wordCount 2 1 x 1 N := by
  classical
  change (∑ n ∈ range N, binaryCoefficient x (n + 1)) =
    (((range N).filter (fun n => wordAt 2 1 x n = 1)).card : ℤ)
  rw [card_filter]
  push_cast
  apply sum_congr rfl
  intro n _
  have h := wordAt_lt (b := 2) (by decide) 1 x n
  simp only [pow_one] at h
  rw [binaryCoefficient]
  by_cases hn : wordAt 2 1 x n = 1
  · simp [hn]
  · have hz : wordAt 2 1 x n = 0 := by omega
    simp [hz]

private theorem coefficients_fract (x : ℝ) : binaryCoefficient (Int.fract x) = binaryCoefficient x := by
  funext n
  cases n with
  | zero => rfl
  | succ n => simp only [binaryCoefficient, wordAt, shift_fract_phase]

private theorem binaryCount_trace_complement {x x' : ℝ} {s : ℤ}
    (hx : Irrational x) (hs : x + x' = s) (N : ℕ) :
    wordCount 2 1 x 1 N = wordCount 2 1 x' 0 N := by
  unfold wordCount
  congr 1
  ext n
  simp only [mem_filter]
  have h := trace_digit_complement (by decide : 0 < 2) hx hs n
  change n ∈ range N ∧ wordAt 2 1 x n = 1 ↔ n ∈ range N ∧ wordAt 2 1 x' n = 0
  exact and_congr_right fun _ => by omega

/-- The normalized theorem applies at every irrational larger monic root,
including when the root or the trace is negative. -/
theorem monic_binary_leading_frequently {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p)
    {r : ℝ} (hr : r < leadingConstant) :
    ∃ᶠ N : ℕ in atTop, r * sqrt N < (wordCount 2 1 x 1 N : ℝ) ∧
      r * sqrt N < (wordCount 2 1 x' 0 N : ℝ) := by
  obtain ⟨hy, hy', hB, _, _, hq⟩ := root_translate_positive hx hlt hs hp
  have h := quad_ones_leading_frequently (y := Int.fract x) (hx.sub_intCast _) hy.le hy' hB hq hr
  rw [coefficients_fract] at h
  refine h.mono fun N hn => ?_
  rw [binaryOnes_eq_one_count, Int.cast_natCast] at hn
  exact ⟨hn, by rwa [← binaryCount_trace_complement hx hs N]⟩

/-- Binary excess on the scale `N ^ (1/10)`, expressed by unbounded witnesses for
every coefficient strictly below the proposed limsup. -/
def BinaryOvershoot (x : ℝ) : Prop :=
  ∀ K < overshootConstant, ∃ᶠ N : ℕ in atTop,
    leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) < (wordCount 2 1 x 1 N : ℝ)

/-- Monic larger-root ones and smaller-root zeros have the same excess witnesses,
given the analytic saturation endpoint for the larger root. -/
theorem monic_binary_excess_of_saturation_endpoint {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p)
    (hend : SaturationEndpoint (binaryCoefficient x)) {K : ℝ} (hK : K < overshootConstant) :
    ∃ᶠ N : ℕ in atTop,
      leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) < (wordCount 2 1 x 1 N : ℝ) ∧
      leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) < (wordCount 2 1 x' 0 N : ℝ) := by
  obtain ⟨hy, hy', hB, _, _, hq⟩ := root_translate_positive hx hlt hs hp
  have h := quad_ones_excess_of_saturation_endpoint (y := Int.fract x)
    (hx.sub_intCast _) hy.le hy' hB hq (by rwa [coefficients_fract]) hK
  rw [coefficients_fract] at h
  refine h.mono fun N hn => ?_
  rw [binaryOnes_eq_one_count, Int.cast_natCast] at hn
  exact ⟨hn, by rwa [← binaryCount_trace_complement hx hs N]⟩

/-- Count of aligned digits satisfying a predicate on their natural numeral. -/
noncomputable def digitCount (b : ℕ) (P : ℕ → Prop) (x : ℝ) (N : ℕ) : ℕ := by
  classical
  exact ((range N).filter fun n => P (wordAt b 1 x n)).card

/-- Count of nonzero digits. -/
noncomputable def nonzeroCount (b : ℕ) (x : ℝ) (N : ℕ) : ℕ :=
  digitCount b (· ≠ 0) x N

/-- Count of departures from the largest digit of the radix. -/
noncomputable def nonmaxCount (b : ℕ) (x : ℝ) (N : ℕ) : ℕ :=
  digitCount b (· ≠ b - 1) x N

/-- Exact complement identity for aligned digit counts in any radix. -/
theorem nonmaxCount_eq_nonzeroCount_neg {b : ℕ} (hb : 0 < b) {x : ℝ} (hx : Irrational x)
    (N : ℕ) : nonmaxCount b x N = nonzeroCount b (-x) N := by
  unfold nonmaxCount nonzeroCount digitCount
  congr 1
  ext n
  simp only [mem_filter]
  have h := trace_digit_complement (x' := -x) (s := 0) hb hx (by simp) n
  exact and_congr_right fun _ => by omega

private theorem shift_power (b k n : ℕ) (x : ℝ) :
    shift (b ^ k) x n = shift b x (k * n) := by
  unfold shift
  rw [Nat.cast_pow, pow_mul]

private theorem wordAt_power (b k n : ℕ) (x : ℝ) :
    wordAt (b ^ k) 1 x n = wordAt b k x (k * n) := by
  simp only [wordAt, pow_one, Nat.cast_pow, shift_power]

private theorem wordAt_succ_length (b L n : ℕ) (x : ℝ) :
    wordAt b (L + 1) x n = b ^ L * wordAt b 1 x n + wordAt b L x (n + 1) := by
  have hfloor := Int.natCast_floor_eq_floor
    (show 0 ≤ (b : ℝ) * shift b x n from mul_nonneg (Nat.cast_nonneg _) (Int.fract_nonneg _))
  have hstep : (b : ℝ) * shift b x n = shift b x (n + 1) + wordAt b 1 x n := by
    rw [ConstraintSynthesis.shift_succ_eq_fract_mul]
    change _ = (b : ℝ) * shift b x n - (⌊(b : ℝ) * shift b x n⌋ : ℤ) + _
    rw [← hfloor, Int.cast_natCast]
    simp only [wordAt, pow_one, sub_add_cancel]
  have he : (b : ℝ) ^ (L + 1) * shift b x n =
      (b : ℝ) ^ L * shift b x (n + 1) + ((b ^ L * wordAt b 1 x n : ℕ) : ℝ) := by
    rw [pow_succ, mul_assoc, hstep, mul_add, Nat.cast_mul, Nat.cast_pow]
  conv_lhs => unfold wordAt; rw [he]
  have hn : 0 ≤ (b : ℝ) ^ L * shift b x (n + 1) :=
    mul_nonneg (by positivity) (Int.fract_nonneg _)
  rw [Nat.floor_add_natCast hn, Nat.add_comm]
  rfl

private theorem wordAt_one_eq_zero_of_word_eq_zero (b L n j : ℕ) (hb : 0 < b) (hj : j < L)
    (x : ℝ) (h : wordAt b L x n = 0) : wordAt b 1 x (n + j) = 0 := by
  induction L generalizing n j with
  | zero => omega
  | succ L ih =>
    rw [wordAt_succ_length] at h
    have h₀ : wordAt b 1 x n = 0 := by
      have hn := (Nat.add_eq_zero_iff.mp h).1
      exact (Nat.mul_eq_zero.mp hn).resolve_left (pow_ne_zero _ hb.ne')
    have h₁ := (Nat.add_eq_zero_iff.mp h).2
    cases j with
    | zero => simpa using h₀
    | succ j =>
      rw [show n + (j + 1) = n + 1 + j by omega]
      exact ih (n + 1) j (by omega) h₁

private theorem sum_blocks {ι : Type*} [AddCommMonoid ι] (f : ℕ → ι) (k N : ℕ) :
    ∑ n ∈ range (k * N), f n = ∑ j ∈ range N, ∑ i ∈ range k, f (k * j + i) := by
  induction N with
  | zero => simp
  | succ N ih => rw [Nat.mul_succ, sum_range_add, ih, sum_range_succ]

/-- A nonzero aligned radix-`2^k` digit accounts for at most `k` binary ones. -/
theorem aligned_one_count_le (x : ℝ) (k N : ℕ) :
    wordCount 2 1 x 1 (k * N) ≤ k * nonzeroCount (2 ^ k) x N := by
  rw [← Int.ofNat_le, ← binaryOnes_eq_one_count, binaryOnes, sum_blocks]
  classical
  unfold nonzeroCount digitCount
  rw [card_filter]
  push_cast
  rw [mul_sum]
  apply sum_le_sum
  intro j hj
  by_cases h : wordAt (2 ^ k) 1 x j = 0
  · have hz (i : ℕ) (hi : i ∈ range k) : binaryCoefficient x (k * j + i + 1) = 0 := by
      simp only [binaryCoefficient]
      exact_mod_cast wordAt_one_eq_zero_of_word_eq_zero 2 k (k * j) i (by decide)
        (mem_range.mp hi) x (by simpa only [wordAt_power] using h)
    simp [h, sum_eq_zero hz]
  · simp only [h, ne_eq, not_false_eq_true, ite_true, mul_one]
    simpa using (sum_le_sum (s := range k) fun i _ => (binaryCoefficient_bounds x (k * j + i + 1)).2)

private theorem sqrt_add_bound (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    sqrt (a + b) ≤ sqrt a + sqrt b := by
  rw [sqrt_eq_rpow, sqrt_eq_rpow, sqrt_eq_rpow]
  exact rpow_add_le_add_rpow ha hb (by norm_num) (by norm_num)

/-- Padding by fewer than `k` bits preserves every strict binary excess coefficient. -/
theorem binary_excess_at_multiples {x : ℝ} (h : BinaryOvershoot x) {k : ℕ} (hk : 0 < k)
    {K : ℝ} (hK : K < overshootConstant) :
    ∃ᶠ N : ℕ in atTop, leadingConstant * sqrt (k * N : ℕ) +
      K * (k * N : ℕ) ^ (1 / 10 : ℝ) < (wordCount 2 1 x 1 (k * N) : ℝ) := by
  let L := max K 0
  have hL : L < overshootConstant :=
    max_lt_iff.mpr ⟨hK, (by norm_num : (0 : ℝ) < 1 / 480).trans overshootConstant_gt_one_over_480⟩
  obtain ⟨J, hLJ, hJ⟩ := exists_between hL
  have hgap : 0 < J - L := sub_pos.mpr hLJ
  have hpow := (tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 1 / 10)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  let E := leadingConstant * sqrt k + L * (k : ℝ) ^ (1 / 10 : ℝ)
  have he := hpow.eventually_ge_atTop (E / (J - L))
  apply frequently_atTop.mpr
  intro A
  obtain ⟨n, hn, hlarge, hsmall⟩ := ((h J hJ).and_eventually
    ((eventually_ge_atTop (k * A)).and he)).exists
  let N := (n + k - 1) / k
  have hp : n ≤ k * N := by
    have hd := Nat.div_add_mod (n + k - 1) k
    have hm := Nat.mod_lt (n + k - 1) hk
    dsimp [N]
    omega
  have hp' : k * N ≤ n + k := by
    have hd := Nat.div_add_mod (n + k - 1) k
    dsimp [N]
    omega
  have hA : A ≤ N := by
    by_contra! hbad
    exact (not_lt_of_ge (hlarge.trans hp)) (Nat.mul_lt_mul_of_pos_left hbad hk)
  refine ⟨N, hA, ?_⟩
  have hmon : (wordCount 2 1 x 1 n : ℝ) ≤ wordCount 2 1 x 1 (k * N) := by
    exact_mod_cast Finset.card_le_card (filter_subset_filter _ (range_mono hp))
  have hr : ((k * N : ℕ) : ℝ) ≤ (n : ℝ) + k := by exact_mod_cast hp'
  have hs := (sqrt_le_sqrt hr).trans (sqrt_add_bound _ _ (Nat.cast_nonneg n) (Nat.cast_nonneg k))
  have ht := (rpow_le_rpow (Nat.cast_nonneg (k * N)) hr (by norm_num : (0 : ℝ) ≤ 1 / 10)).trans
    (rpow_add_le_add_rpow (Nat.cast_nonneg n) (Nat.cast_nonneg k)
      (by norm_num : (0 : ℝ) ≤ 1 / 10) (by norm_num))
  have hE := (div_le_iff₀ hgap).mp hsmall
  have hc := mul_le_mul_of_nonneg_left hs leadingConstant_pos.le
  have hL₀ : 0 ≤ L := le_max_right _ _
  have hLK := mul_le_mul_of_nonneg_right (le_max_left K 0)
    (show 0 ≤ ((k * N : ℕ) : ℝ) ^ (1 / 10 : ℝ) from by positivity)
  change _ ≤ (n : ℝ) ^ (1 / 10 : ℝ) * (J - L) at hE
  change _ ≤ L * _ at hLK
  dsimp only [E] at hE
  nlinarith only [hn, hmon, hc, mul_le_mul_of_nonneg_left ht hL₀, hE, hLK]

/-- Exact `k^(-9/10)` transfer of the binary overshoot to nonzero aligned digits. -/
theorem aligned_excess_of_binary_excess {x : ℝ} (h : BinaryOvershoot x) {k : ℕ} (hk : 0 < k)
    {K : ℝ} (hK : K < overshootConstant * (k : ℝ) ^ (-(9 / 10 : ℝ))) :
    ∃ᶠ N : ℕ in atTop, (leadingConstant / sqrt k) * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) <
      (nonzeroCount (2 ^ k) x N : ℝ) := by
  let J := K * (k : ℝ) ^ (9 / 10 : ℝ)
  have hk' : (0 : ℝ) < k := Nat.cast_pos.mpr hk
  have hJ : J < overshootConstant := by
    rw [rpow_neg hk'.le, ← div_eq_mul_inv] at hK
    exact (lt_div_iff₀ (rpow_pos_of_pos hk' _)).mp hK
  refine (binary_excess_at_multiples h hk hJ).mono fun N hN => ?_
  have hp : (wordCount 2 1 x 1 (k * N) : ℝ) ≤ k * (nonzeroCount (2 ^ k) x N : ℝ) := by
    exact_mod_cast aligned_one_count_le x k N
  apply (mul_lt_mul_iff_right₀ hk').mp
  simp only [Nat.cast_mul] at hN
  rw [sqrt_mul hk'.le, mul_rpow hk'.le (Nat.cast_nonneg N)] at hN
  have he₁ : (k : ℝ) * (leadingConstant / sqrt k) = leadingConstant * sqrt k := by
    rw [← mul_div_assoc, div_eq_iff (sqrt_pos.mpr hk').ne']
    rw [mul_assoc, ← sq, sq_sqrt hk'.le]
    ring
  have he₂ : J * (k : ℝ) ^ (1 / 10 : ℝ) = (k : ℝ) * K := by
    rw [show J = K * (k : ℝ) ^ (9 / 10 : ℝ) from rfl, mul_assoc, ← rpow_add hk']
    norm_num
    ring
  rw [mul_add, ← mul_assoc, he₁, ← mul_assoc, ← he₂]
  simpa only [mul_assoc] using hN.trans_le hp

/-- The aligned excess for departures from the maximal digit follows from the excess
at the negation of the original argument. -/
theorem aligned_nonmax_excess_of_binary_excess {x : ℝ} (hx : Irrational x)
    (h : BinaryOvershoot (-x)) {k : ℕ} (hk : 0 < k)
    {K : ℝ} (hK : K < overshootConstant * (k : ℝ) ^ (-(9 / 10 : ℝ))) :
    ∃ᶠ N : ℕ in atTop, (leadingConstant / sqrt k) * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) <
      (nonmaxCount (2 ^ k) x N : ℝ) := by
  simpa only [nonmaxCount_eq_nonzeroCount_neg (pow_pos (Nat.zero_lt_succ 1) _) hx] using
    aligned_excess_of_binary_excess h hk hK

private def crossCoefficient (a b : ℕ → ℤ) (n : ℕ) : ℤ :=
  ∑ p ∈ antidiagonal n, a p.1 * b p.2

private theorem crossCoefficient_nonneg {a b : ℕ → ℤ}
    (ha : ∀ n, 0 ≤ a n) (hb : ∀ n, 0 ≤ b n) (n : ℕ) :
    0 ≤ crossCoefficient a b n := sum_nonneg fun p _ => mul_nonneg (ha p.1) (hb p.2)

private theorem cross_prefix_bound {a b : ℕ → ℤ}
    (ha₀ : a 0 = 0) (hb₀ : b 0 = 0) (ha : ∀ n, 0 ≤ a n) (hb : ∀ n, 0 ≤ b n) (N : ℕ) :
    ∑ n ∈ range N, crossCoefficient a b (n + 1) ≤ binaryOnes a N * binaryOnes b N := by
  let f (p : ℕ × ℕ) := a p.1 * b p.2
  have hm (p : ℕ × ℕ) : p ∈ pairsInTriangle N ↔ p.1 + p.2 ≤ N := by
    simp only [pairsInTriangle, mem_filter, mem_product, mem_range]
    omega
  have hf (p : ℕ × ℕ) (hp : p ∈ pairsInTriangle N) : p.1 + p.2 ∈ range (N + 1) :=
    mem_range.mpr (Nat.lt_succ_of_le ((hm p).mp hp))
  have he (n : ℕ) (hn : n ∈ range (N + 1)) :
      ((pairsInTriangle N).filter fun p => p.1 + p.2 = n) = antidiagonal n := by
    ext p
    simp only [mem_filter, hm, mem_antidiagonal]
    have := mem_range.mp hn
    omega
  have h := sum_fiberwise_of_maps_to hf f
  have h' : (∑ n ∈ range (N + 1), crossCoefficient a b n) = ∑ p ∈ pairsInTriangle N, f p := by
    rw [← h]
    apply sum_congr rfl
    intro n hn
    rw [he n hn]
    rfl
  have hzero : crossCoefficient a b 0 = 0 := by simp [crossCoefficient, ha₀, hb₀]
  rw [sum_range_succ', hzero, add_zero] at h'
  rw [h', ← ones_sum ha₀, ← ones_sum hb₀, sum_mul_sum, ← sum_product (f := f)]
  exact sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun p _ _ => mul_nonneg (ha _) (hb _))

private def oddBlockBit (a : ℕ → ℤ) (n : ℕ) : ℤ := if n = 0 then 0 else a (2 * n - 1)

private def evenBlockBit (a : ℕ → ℤ) (n : ℕ) : ℤ := a (2 * n)

private def fullBlock (a : ℕ → ℤ) (n : ℕ) : ℤ := oddBlockBit a n * evenBlockBit a n

private def oddSingleton (a : ℕ → ℤ) (n : ℕ) : ℤ := oddBlockBit a n - fullBlock a n

private def evenSingleton (a : ℕ → ℤ) (n : ℕ) : ℤ := evenBlockBit a n - fullBlock a n

private theorem square_odd_column {a : ℕ → ℤ} (n : ℕ) :
    squareCoefficient a (2 * n + 1) = 2 * crossCoefficient (oddBlockBit a) (evenBlockBit a) (n + 1) := by
  let s := antidiagonal (2 * n + 1)
  let f (p : ℕ × ℕ) := a p.1 * a p.2
  let P (p : ℕ × ℕ) := p.1 % 2 = 1
  have hswap : (∑ p ∈ s.filter P, f p) = ∑ p ∈ s.filter (fun p => ¬ P p), f p := by
    refine sum_bij (fun p _ => p.swap) ?_ ?_ ?_ ?_
    · intro p hp
      simp only [s, P, mem_filter, mem_antidiagonal, Prod.fst_swap, Prod.snd_swap] at hp ⊢
      omega
    · intro p _ q _ h
      simpa using congrArg Prod.swap h
    · intro p hp
      refine ⟨p.swap, ?_, Prod.swap_swap _⟩
      simp only [s, P, mem_filter, mem_antidiagonal, Prod.fst_swap, Prod.snd_swap] at hp ⊢
      omega
    · intro p _
      exact mul_comm _ _
  let g (p : ℕ × ℕ) := oddBlockBit a p.1 * evenBlockBit a p.2
  have hcross : (∑ p ∈ s.filter P, f p) = crossCoefficient (oddBlockBit a) (evenBlockBit a) (n + 1) := by
    change _ = ∑ p ∈ antidiagonal (n + 1), g p
    have hfilter : (∑ p ∈ (antidiagonal (n + 1)).filter (fun p => 0 < p.1), g p) =
        ∑ p ∈ antidiagonal (n + 1), g p := by
      rw [sum_filter]
      apply sum_congr rfl
      intro p _
      by_cases h : 0 < p.1
      · simp [h]
      · simp [g, oddBlockBit, Nat.eq_zero_of_not_pos h]
    rw [← hfilter]
    refine sum_bij (fun p _ => ((p.1 + 1) / 2, p.2 / 2)) ?_ ?_ ?_ ?_
    · intro p hp
      simp only [s, P, mem_filter, mem_antidiagonal] at hp ⊢
      omega
    · intro p hp q hq h
      simp only [s, P, mem_filter, mem_antidiagonal] at hp hq
      have h₁ := congrArg Prod.fst h
      have h₂ := congrArg Prod.snd h
      simp only at h₁ h₂
      exact Prod.ext (by omega) (by omega)
    · intro p hp
      simp only [mem_filter, mem_antidiagonal] at hp
      refine ⟨(2 * p.1 - 1, 2 * p.2), ?_, ?_⟩
      · simp only [s, P, mem_filter, mem_antidiagonal]
        omega
      · exact Prod.ext (by dsimp; omega) (by dsimp; omega)
    · intro p hp
      simp only [s, P, mem_filter, mem_antidiagonal] at hp
      have h₁ : (p.1 + 1) / 2 ≠ 0 := by omega
      simp only [f, g, oddBlockBit, evenBlockBit, h₁, ite_false]
      rw [show 2 * ((p.1 + 1) / 2) - 1 = p.1 by omega, show 2 * (p.2 / 2) = p.2 by omega]
  change (∑ p ∈ s, f p) = _
  rw [← sum_filter_add_sum_filter_not s P f, ← hswap, hcross]
  ring

private theorem fullBlock_bounds {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (n : ℕ) :
    0 ≤ fullBlock a n ∧ fullBlock a n ≤ 1 ∧ 0 ≤ oddSingleton a n ∧ 0 ≤ evenSingleton a n := by
  have ho : 0 ≤ oddBlockBit a n ∧ oddBlockBit a n ≤ 1 := by
    unfold oddBlockBit
    split
    · decide
    · exact ha _
  have he : 0 ≤ evenBlockBit a n ∧ evenBlockBit a n ≤ 1 := ha _
  exact ⟨mul_nonneg ho.1 he.1, (mul_le_of_le_one_right ho.1 he.2).trans ho.2,
    sub_nonneg.mpr (mul_le_of_le_one_right ho.1 he.2),
    sub_nonneg.mpr (mul_le_of_le_one_left he.1 ho.2)⟩

private theorem square_odd_split (a : ℕ → ℤ) (n : ℕ) :
    squareCoefficient a (2 * n + 1) = 2 * (squareCoefficient (fullBlock a) (n + 1) +
      (crossCoefficient (oddSingleton a) (fullBlock a) (n + 1) +
        crossCoefficient (fullBlock a) (evenSingleton a) (n + 1) +
        crossCoefficient (oddSingleton a) (evenSingleton a) (n + 1))) := by
  rw [square_odd_column]
  congr 1
  simp only [crossCoefficient, squareCoefficient, ← sum_add_distrib, oddSingleton, evenSingleton]
  apply sum_congr rfl
  intro p _
  ring

private theorem parity_count_bound {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (N : ℕ) :
    let P := binaryOnes (fullBlock a) N
    let Uo := binaryOnes (oddSingleton a) N
    let Ue := binaryOnes (evenSingleton a) N
    2 * (N : ℤ) ≤ intervalDefect a 0 (2 * N) + 2 * P + 2 * (Uo * P + P * Ue + Uo * Ue) := by
  dsimp only
  let F := fullBlock a
  let o := oddSingleton a
  let e := evenSingleton a
  have hb := fullBlock_bounds ha
  let δ (n : ℕ) := if 2 ∣ n + 1 then F ((n + 1) / 2) else 0
  let μ (n : ℕ) := crossCoefficient o F (n + 1) + crossCoefficient F e (n + 1) +
    crossCoefficient o e (n + 1)
  have hcol (n : ℕ) : (2 : ℤ) ≤ |squareCoefficient a (2 * n + 1) - 2| + 2 * δ n + 2 * μ n := by
    have hm : 0 ≤ μ n := add_nonneg (add_nonneg
      (crossCoefficient_nonneg (fun k => (hb k).2.2.1) (fun k => (hb k).1) _)
      (crossCoefficient_nonneg (fun k => (hb k).1) (fun k => (hb k).2.2.2) _))
      (crossCoefficient_nonneg (fun k => (hb k).2.2.1) (fun k => (hb k).2.2.2) _)
    have hd : 0 ≤ δ n := by
      unfold δ
      split
      · exact (hb _).1
      · decide
    by_cases hz : δ n + μ n = 0
    · have hd' : δ n = 0 := by omega
      have hm' : μ n = 0 := by omega
      have he : Even (squareCoefficient F (n + 1)) := by
        apply squareCoefficient_even_of_no_diagonal
        by_cases h : 2 ∣ n + 1
        · exact Or.inr (by simpa only [δ, F, h, ite_true] using hd')
        · exact Or.inl h
      obtain ⟨m, hm₂⟩ := he
      have hr := square_odd_split a n
      change squareCoefficient a (2 * n + 1) = 2 * (squareCoefficient F (n + 1) + μ n) at hr
      rw [hm₂, hm'] at hr
      rw [hd', hm', hr, mul_zero, add_zero, add_zero]
      by_cases h : 0 ≤ 2 * (m + m + 0) - 2
      · rw [abs_of_nonneg h]
        omega
      · rw [abs_of_nonpos (le_of_lt (lt_of_not_ge h))]
        omega
    · have := abs_nonneg (squareCoefficient a (2 * n + 1) - 2)
      omega
  have hs := sum_le_sum (s := range N) fun n _ => hcol n
  simp only [sum_add_distrib, ← mul_sum, sum_const, card_range, nsmul_eq_mul] at hs
  have hd : (∑ n ∈ range N, δ n) ≤ binaryOnes F N := by
    dsimp only [δ]
    rw [← sum_filter, ← ones_sum (a := F) (by simp [F, fullBlock, oddBlockBit])]
    apply sum_le_sum_of_injOn (fun n : ℕ => (n + 1) / 2)
    · intro i hi j hj hij
      have hi := (mem_filter.mp (show i ∈ _ from hi)).2
      have hj := (mem_filter.mp (show j ∈ _ from hj)).2
      change (i + 1) / 2 = (j + 1) / 2 at hij
      omega
    · intro i hi
      obtain ⟨j, hj, rfl⟩ := mem_image.mp hi
      have := mem_range.mp (mem_filter.mp hj).1
      exact mem_range.mpr (by omega)
    · intro i _
      rfl
    · intro i _ _
      exact (hb i).1
  have hF₀ : F 0 = 0 := by simp [F, fullBlock, oddBlockBit]
  have ho₀ : o 0 = 0 := by simp [o, oddSingleton, fullBlock, oddBlockBit]
  have he₀ : e 0 = 0 := by simp [e, evenSingleton, fullBlock, oddBlockBit, evenBlockBit, ha₀]
  have hμ₁ := cross_prefix_bound ho₀ hF₀ (fun n => (hb n).2.2.1) (fun n => (hb n).1) N
  have hμ₂ := cross_prefix_bound hF₀ he₀ (fun n => (hb n).1) (fun n => (hb n).2.2.2) N
  have hμ₃ := cross_prefix_bound ho₀ he₀ (fun n => (hb n).2.2.1) (fun n => (hb n).2.2.2) N
  have hμ : (∑ n ∈ range N, μ n) ≤
      binaryOnes o N * binaryOnes F N + binaryOnes F N * binaryOnes e N +
        binaryOnes o N * binaryOnes e N := by
    simp only [μ, sum_add_distrib]
    linarith
  have ho : (∑ n ∈ range N, |squareCoefficient a (2 * n + 1) - 2|) ≤ intervalDefect a 0 (2 * N) := by
    unfold intervalDefect
    apply sum_le_sum_of_injOn (fun n : ℕ => 2 * n)
    · intro i _ j _ hij
      change 2 * i = 2 * j at hij
      omega
    · intro i hi
      obtain ⟨j, hj, rfl⟩ := mem_image.mp hi
      exact mem_Ico.mpr ⟨Nat.zero_le _, by have := mem_range.mp hj; omega⟩
    · intro i _
      rfl
    · intro i _ _
      exact abs_nonneg _
  change 2 * (N : ℤ) ≤ intervalDefect a 0 (2 * N) + 2 * binaryOnes F N +
    2 * (binaryOnes o N * binaryOnes F N + binaryOnes F N * binaryOnes e N +
      binaryOnes o N * binaryOnes e N)
  linarith only [hs, hd, hμ, ho]

private theorem digitCount_int_eq_sum (b : ℕ) (P : ℕ → Prop) (x : ℝ) (N : ℕ) :
    letI := Classical.propDecidable
    (digitCount b P x N : ℤ) = ∑ n ∈ range N, if P (wordAt b 1 x n) then 1 else 0 := by
  classical
  simp only [digitCount, card_filter]
  push_cast
  apply sum_congr rfl
  intro n _
  split <;> simp

private theorem base4_block_identities (x : ℝ) (N : ℕ) :
    let a := binaryCoefficient x
    let P := binaryOnes (fullBlock a) N
    let U := binaryOnes (oddSingleton a) N + binaryOnes (evenSingleton a) N
    P = (digitCount 4 (· = 3) x N : ℤ) ∧
      U = (digitCount 4 (fun j => j = 1 ∨ j = 2) x N : ℤ) ∧
      binaryOnes a (2 * N) = U + 2 * P ∧
      2 * (nonzeroCount 4 x N : ℤ) = binaryOnes a (2 * N) + U := by
  classical
  let a := binaryCoefficient x
  let f := fullBlock a
  let o := oddSingleton a
  let e := evenSingleton a
  have hlocal (i : ℕ) :
      f (i + 1) = (if wordAt 4 1 x i = 3 then 1 else 0) ∧
      o (i + 1) + e (i + 1) = (if wordAt 4 1 x i = 1 ∨ wordAt 4 1 x i = 2 then 1 else 0) ∧
      a (2 * i + 1) + a (2 * i + 2) + (o (i + 1) + e (i + 1)) =
        2 * (if wordAt 4 1 x i ≠ 0 then 1 else 0) := by
    let u := wordAt 2 1 x (2 * i)
    let v := wordAt 2 1 x (2 * i + 1)
    have hw : wordAt 4 1 x i = 2 * u + v := by
      rw [show (4 : ℕ) = 2 ^ 2 by decide, wordAt_power, wordAt_succ_length]
      rfl
    have hu : u = 0 ∨ u = 1 := by
      have h : u < 2 := by simpa using wordAt_lt (b := 2) (by decide) 1 x (2 * i)
      omega
    have hv : v = 0 ∨ v = 1 := by
      have h : v < 2 := by simpa using wordAt_lt (b := 2) (by decide) 1 x (2 * i + 1)
      omega
    have ho : oddBlockBit a (i + 1) = (u : ℤ) := by
      simp only [oddBlockBit, Nat.add_one_ne_zero, ite_false,
        show 2 * (i + 1) - 1 = 2 * i + 1 by omega]
      rfl
    have he : evenBlockBit a (i + 1) = (v : ℤ) := by
      rw [evenBlockBit, show 2 * (i + 1) = 2 * i + 2 by omega]
      rfl
    change _ ∧ _ ∧ (u : ℤ) + (v : ℤ) + (o (i + 1) + e (i + 1)) = _
    simp only [o, e, f, oddSingleton, evenSingleton, fullBlock, ho, he, hw]
    rcases hu with hu | hu <;> rcases hv with hv | hv <;> norm_num [hu, hv]
  have hP : binaryOnes f N = (digitCount 4 (· = 3) x N : ℤ) := by
    rw [digitCount_int_eq_sum]
    apply sum_congr rfl
    intro i _
    by_cases h : wordAt 4 1 x i = 3 <;> simpa [h] using (hlocal i).1
  have hU : binaryOnes o N + binaryOnes e N = (digitCount 4 (fun j => j = 1 ∨ j = 2) x N : ℤ) := by
    rw [digitCount_int_eq_sum, binaryOnes, binaryOnes, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    by_cases h : wordAt 4 1 x i = 1 ∨ wordAt 4 1 x i = 2 <;> simpa [h] using (hlocal i).2.1
  have hS : binaryOnes a (2 * N) = ∑ i ∈ range N, (a (2 * i + 1) + a (2 * i + 2)) := by
    rw [binaryOnes, sum_blocks]
    apply sum_congr rfl
    intro i _
    rw [sum_range_succ, sum_range_one]
  have hS' : binaryOnes a (2 * N) = binaryOnes o N + binaryOnes e N + 2 * binaryOnes f N := by
    rw [hS, binaryOnes, binaryOnes, binaryOnes, mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    simp only [o, e, f, oddSingleton, evenSingleton, fullBlock]
    simp only [oddBlockBit, evenBlockBit, Nat.add_one_ne_zero, ite_false,
      show 2 * (i + 1) = 2 * i + 2 by omega, show 2 * i + 2 - 1 = 2 * i + 1 by omega]
    ring
  refine ⟨hP, hU, hS', ?_⟩
  rw [nonzeroCount, digitCount_int_eq_sum, mul_sum, hS, binaryOnes, binaryOnes,
    ← sum_add_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  by_cases h : wordAt 4 1 x i = 0 <;> simpa [h] using (hlocal i).2.2.symm

/-- The finite modulo-four argument constrains how many pairs of adjacent binary
ones can share a base-four digit. Here `U` counts the digits 1 and 2 and `P` counts 3. -/
theorem base4_parity_defect (x : ℝ) (N : ℕ) :
    let a := binaryCoefficient x
    let U := (digitCount 4 (fun j => j = 1 ∨ j = 2) x N : ℝ)
    let P := (digitCount 4 (· = 3) x N : ℝ)
    2 * N - 2 * P - U * (binaryOnes a (2 * N) : ℝ) + U ^ 2 / 2 ≤
      (intervalDefect a 0 (2 * N) : ℝ) := by
  let a := binaryCoefficient x
  let o := (binaryOnes (oddSingleton a) N : ℝ)
  let e := (binaryOnes (evenSingleton a) N : ℝ)
  let p := (binaryOnes (fullBlock a) N : ℝ)
  let s := (binaryOnes a (2 * N) : ℝ)
  have h := parity_count_bound (a := a) rfl (binaryCoefficient_bounds x) N
  have h₁ : 2 * (N : ℝ) ≤ (intervalDefect a 0 (2 * N) : ℝ) + 2 * p +
      2 * (o * p + p * e + o * e) := by
    dsimp only [o, e, p]
    exact_mod_cast h
  have hi := base4_block_identities x N
  have hP : p = digitCount 4 (· = 3) x N := by dsimp only [p]; exact_mod_cast hi.1
  have hU : o + e = digitCount 4 (fun j => j = 1 ∨ j = 2) x N := by
    dsimp only [o, e]
    exact_mod_cast hi.2.1
  have hS : s = o + e + 2 * p := by dsimp only [s, o, e, p]; exact_mod_cast hi.2.2.1
  change 2 * (N : ℝ) - 2 * (digitCount 4 (· = 3) x N : ℝ) -
    (digitCount 4 (fun j => j = 1 ∨ j = 2) x N : ℝ) * s +
      (digitCount 4 (fun j => j = 1 ∨ j = 2) x N : ℝ) ^ 2 / 2 ≤ _
  rw [← hP, ← hU, hS]
  nlinarith only [h₁, sq_nonneg (o - e)]

private theorem defect_sqrt_envelope_eventually {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y ^ 2 + (B : ℝ) * y = C)
    {d M ε : ℝ} (hd : 0 ≤ d) (hM : 0 ≤ M) (hε : 0 < ε)
    (henv : ∀ N : ℕ, (binaryOnes (binaryCoefficient y) N : ℝ) ≤ (leadingConstant + d) * sqrt N + M) :
    ∀ᶠ N : ℕ in atTop, (intervalDefect (binaryCoefficient y) 0 N : ℝ) ≤
      (6 * leadingConstant * d + 3 * d ^ 2 + ε) * N := by
  let c := leadingConstant
  let a := binaryCoefficient y
  let H : ℝ := 6 * c * M + 6 * d * M + 3 * M ^ 2 +
    2 * (8 + 2 * (B : ℝ)) * (c + d + M) + 4 * B + 10
  have hBr : (0 : ℝ) ≤ B := by exact_mod_cast hB.le
  have ht : Tendsto (fun N : ℕ => H * sqrt N / N) atTop (𝓝 0) := by
    simpa only [sqrt_eq_rpow, rpow_one, mul_div_assoc, mul_zero] using
      (rpow_ratio_tendsto_zero (p := 1 / 2) (q := 1) (by norm_num)).const_mul H
  filter_upwards [ht.eventually_lt_const hε, eventually_ge_atTop (1 : ℕ)] with N hn hN
  have hn' := (div_lt_iff₀ (show (0 : ℝ) < N by exact_mod_cast (show 0 < N by omega))).mp hn
  have hs : 1 ≤ sqrt N := by
    rw [← sqrt_one]
    exact sqrt_le_sqrt (by exact_mod_cast hN)
  have hs₂ := sq_sqrt (Nat.cast_nonneg (α := ℝ) N)
  have hA : (binaryOnes a N : ℝ) ≤ (c + d + M) * sqrt N := by
    nlinarith only [henv N, mul_le_mul_of_nonneg_left hs hM]
  have hC := mul_le_mul_of_nonneg_left hA (show 0 ≤ 8 + 2 * (B : ℝ) by positivity)
  have hu := pairDefect_le_envelope hy hy₀ hy₁ hB hquad N
    (D := d * sqrt N + M) (by positivity) (fun j hj =>
      (henv j).trans (by
        nlinarith only [mul_le_mul_of_nonneg_left (sqrt_le_sqrt (Nat.cast_le.mpr hj)) hd]))
  change (intervalDefect a 0 N : ℝ) ≤ 6 * c * sqrt N * (d * sqrt N + M) +
    3 * (d * sqrt N + M) ^ 2 + 2 * (carryAllowance a B N : ℝ) at hu
  simp only [carryAllowance, Int.cast_add, Int.cast_mul, Int.cast_ofNat] at hu
  have hconst := mul_le_mul_of_nonneg_left hs (show 0 ≤ 3 * M ^ 2 + 4 * (B : ℝ) + 10 by positivity)
  dsimp only [H] at hn'
  change (intervalDefect a 0 N : ℝ) ≤ (6 * c * d + 3 * d ^ 2 + ε) * N
  linear_combination (norm := ring_nf) hu + 2 * hC + hconst + hn'.le +
    (6 * c * d + 3 * d ^ 2) * hs₂
  exact le_rfl

private theorem leading_at_even {S : ℕ → ℝ} (hS : Monotone S)
    (h : ∀ r < leadingConstant, ∃ᶠ N : ℕ in atTop, r * sqrt N < S N) :
    ∃ᶠ N : ℕ in atTop, (leadingConstant - 1 / 1000) * sqrt (2 * N : ℕ) < S (2 * N) := by
  let r := leadingConstant - 1 / 1000
  have hr : 0 ≤ r := by dsimp [r]; linarith only [leadingConstant_gt_one]
  have hg := sqrt_tendsto_atTop.eventually_ge_atTop (2000 * r)
  apply frequently_atTop.mpr
  intro A
  obtain ⟨n, hn, hlarge, hscale⟩ := ((h (r + 1 / 2000) (by dsimp [r]; linarith)).and_eventually
    ((eventually_ge_atTop (2 * A)).and hg)).exists
  let N := (n + 1) / 2
  have hpad : n ≤ 2 * N := by omega
  have hpad' : 2 * N ≤ n + 1 := by omega
  have hN : A ≤ N := by omega
  have hb := (sqrt_le_sqrt (show ((2 * N : ℕ) : ℝ) ≤ (n : ℝ) + 1 by exact_mod_cast hpad')).trans
    (sqrt_add_bound _ _ (Nat.cast_nonneg n) zero_le_one)
  rw [sqrt_one] at hb
  refine ⟨N, hN, ?_⟩
  change r * sqrt (2 * N : ℕ) < S (2 * N)
  nlinarith only [mul_le_mul_of_nonneg_left hb hr, hn, hS hpad, hscale]

private theorem base4_frequently_of_defect_bound (x : ℝ)
    (hS : ∀ r < leadingConstant, ∃ᶠ N : ℕ in atTop,
      r * sqrt N < (binaryOnes (binaryCoefficient x) N : ℝ))
    (hD : ∀ (d M ε : ℝ), 0 ≤ d → 0 ≤ M → 0 < ε →
      (∀ N : ℕ, (binaryOnes (binaryCoefficient x) N : ℝ) ≤ (leadingConstant + d) * sqrt N + M) →
      ∀ᶠ N : ℕ in atTop, (intervalDefect (binaryCoefficient x) 0 N : ℝ) ≤
        (6 * leadingConstant * d + 3 * d ^ 2 + ε) * N) :
    ∃ᶠ N : ℕ in atTop, ((leadingConstant + 17 / 200) / sqrt 2) * sqrt N <
      (nonzeroCount 4 x N : ℝ) := by
  let c := leadingConstant
  let d : ℝ := 17 / 200
  let a := binaryCoefficient x
  let S (n : ℕ) := (binaryOnes a n : ℝ)
  let U (n : ℕ) := (digitCount 4 (fun j => j = 1 ∨ j = 2) x n : ℝ)
  let P (n : ℕ) := (digitCount 4 (· = 3) x n : ℝ)
  have hmono : Monotone S := fun _ _ h => Int.cast_le.mpr (ones_mono (fun j => (binaryCoefficient_bounds x j).1) h)
  have hc : 0 < c := leadingConstant_pos
  have hd : 0 ≤ d := by norm_num [d]
  by_contra! henv
  have hEV : ∀ᶠ N : ℕ in atTop, S (2 * N) + U N ≤ (c + d) * sqrt (2 * N : ℕ) := by
    filter_upwards [henv] with N hn
    have he : S (2 * N) + U N = 2 * (nonzeroCount 4 x N : ℝ) := by
      have h := base4_block_identities x N
      have hu : (binaryOnes (oddSingleton a) N : ℝ) + (binaryOnes (evenSingleton a) N : ℝ) = U N := by
        dsimp only [U]
        exact_mod_cast h.2.1
      have hv : 2 * (nonzeroCount 4 x N : ℝ) = S (2 * N) +
          ((binaryOnes (oddSingleton a) N : ℝ) + (binaryOnes (evenSingleton a) N : ℝ)) := by
        dsimp only [S]
        exact_mod_cast h.2.2.2
      linarith only [hu, hv]
    have hs : 2 * (((c + d) / sqrt 2) * sqrt N) = (c + d) * sqrt (2 * N : ℕ) := by
      simp only [Nat.cast_mul, Nat.cast_ofNat, sqrt_mul (by norm_num : (0 : ℝ) ≤ 2)]
      have h : 2 / sqrt 2 = sqrt 2 := by
        rw [div_eq_iff (by positivity), ← sq, sq_sqrt (by norm_num)]
      calc
        _ = (c + d) * (2 / sqrt 2) * sqrt N := by ring
        _ = _ := by rw [h]; ring
    rw [he, ← hs]
    gcongr
  obtain ⟨F, hF⟩ := eventually_atTop.mp hEV
  let M : ℝ := 2 * F + c + d
  have hM : 0 ≤ M := by dsimp [M]; positivity
  have hglobal (n : ℕ) : S n ≤ (c + d) * sqrt n + M := by
    let N := (n + 1) / 2
    have hpad : n ≤ 2 * N := by omega
    have hpad' : 2 * N ≤ n + 1 := by omega
    by_cases hg : F ≤ N
    · have hu : 0 ≤ U N := by dsimp [U]; positivity
      have hb := (sqrt_le_sqrt (show ((2 * N : ℕ) : ℝ) ≤ (n : ℝ) + 1 by exact_mod_cast hpad')).trans
        (sqrt_add_bound _ _ (Nat.cast_nonneg n) zero_le_one)
      rw [sqrt_one] at hb
      dsimp only [M]
      nlinarith only [hmono hpad, hF N hg, hu, mul_le_mul_of_nonneg_left hb (by positivity : 0 ≤ c + d),
        Nat.cast_nonneg (α := ℝ) F]
    · have hsmall : S n ≤ (n : ℝ) := by
        change (binaryOnes a n : ℝ) ≤ n
        have hle : binaryOnes a n ≤ (n : ℤ) := by
          simpa [binaryOnes, a] using
            (sum_le_sum (s := range n) (fun j _ => (binaryCoefficient_bounds x (j + 1)).2))
        exact_mod_cast hle
      have : (n : ℝ) ≤ 2 * F := by exact_mod_cast (show n ≤ 2 * F by omega)
      dsimp only [M]
      linarith only [hsmall, this, hc, hd, mul_nonneg (by positivity : 0 ≤ c + d) (sqrt_nonneg n)]
  have hdup : Tendsto (fun n : ℕ => 2 * n) atTop atTop :=
    tendsto_atTop_mono (fun n => by change n ≤ 2 * n; omega) tendsto_id
  have hDU := hdup.eventually (hD d M (1 / 200) hd hM (by norm_num) hglobal)
  have hsmall : ∀ᶠ N : ℕ in atTop, (c + d) * sqrt (2 * N : ℕ) ≤ (1 / 200 : ℝ) * (2 * N : ℕ) := by
    have ht : Tendsto (fun n : ℕ => (c + d) * sqrt n / n) atTop (𝓝 0) := by
      simpa only [sqrt_eq_rpow, rpow_one, mul_div_assoc, mul_zero] using
        (rpow_ratio_tendsto_zero (p := 1 / 2) (q := 1) (by norm_num)).const_mul (c + d)
    have := hdup.eventually (ht.eventually_lt_const (by norm_num : (0 : ℝ) < 1 / 200))
    filter_upwards [this, eventually_gt_atTop (0 : ℕ)] with N hN hn
    exact (div_lt_iff₀ (show (0 : ℝ) < ((2 * N : ℕ) : ℝ) by positivity)).mp hN |>.le
  obtain ⟨N, hN, hev, hdu, he, hN₀⟩ := ((leading_at_even hmono hS).and_eventually
    (hEV.and (hDU.and (hsmall.and (eventually_gt_atTop (0 : ℕ)))))).exists
  have hNpos : (0 : ℝ) < ((2 * N : ℕ) : ℝ) := by positivity
  have hU₀ : 0 ≤ U N := by dsimp [U]; positivity
  have hS₀ : 0 ≤ S (2 * N) := by
    change 0 ≤ (binaryOnes a (2 * N) : ℝ)
    exact_mod_cast (sum_nonneg (fun i _ => (binaryCoefficient_bounds x (i + 1)).1) :
      0 ≤ binaryOnes a (2 * N))
  have hSle : S (2 * N) ≤ (c + d) * sqrt (2 * N : ℕ) :=
    (le_add_of_nonneg_right hU₀).trans hev
  have hSU : U N * S (2 * N) ≤ (d + 1 / 1000) * (c + d) * (2 * N : ℕ) := by
    have hu : U N ≤ (d + 1 / 1000) * sqrt (2 * N : ℕ) := by
      change (c - 1 / 1000) * sqrt (2 * N : ℕ) < S (2 * N) at hN
      calc
        U N ≤ (c + d) * sqrt (2 * N : ℕ) - S (2 * N) :=
          le_sub_iff_add_le.mpr (by simpa only [add_comm] using hev)
        _ ≤ (c + d) * sqrt (2 * N : ℕ) - (c - 1 / 1000) * sqrt (2 * N : ℕ) :=
          sub_le_sub_left hN.le _
        _ = _ := by ring
    have h := mul_le_mul hu hSle hS₀ (by positivity)
    rwa [mul_mul_mul_comm, ← sq, sq_sqrt hNpos.le] at h
  have hP : 2 * P N ≤ (1 / 200 : ℝ) * (2 * N : ℕ) := by
    have h := base4_block_identities x N
    have hl : S (2 * N) = U N + 2 * P N := by
      have heq : S (2 * N) = (binaryOnes (oddSingleton a) N : ℝ) +
          (binaryOnes (evenSingleton a) N : ℝ) + 2 * (binaryOnes (fullBlock a) N : ℝ) := by
        dsimp only [S]
        exact_mod_cast h.2.2.1
      have hu : (binaryOnes (oddSingleton a) N : ℝ) + (binaryOnes (evenSingleton a) N : ℝ) = U N := by
        dsimp only [U]
        exact_mod_cast h.2.1
      have hp : (binaryOnes (fullBlock a) N : ℝ) = P N := by dsimp only [P]; exact_mod_cast h.1
      linarith only [heq, hu, hp]
    rw [hl] at hSle
    exact (le_add_of_nonneg_left hU₀).trans (hSle.trans he)
  have hPar := base4_parity_defect x N
  change (2 : ℝ) * N - 2 * P N - U N * S (2 * N) + U N ^ 2 / 2 ≤
    (intervalDefect a 0 (2 * N) : ℝ) at hPar
  change (intervalDefect a 0 (2 * N) : ℝ) ≤ (6 * c * d + 3 * d ^ 2 + 1 / 200) * (2 * N : ℕ) at hdu
  have hnum : 6 * c * d + 3 * d ^ 2 + 1 / 200 + 1 / 200 + (d + 1 / 1000) * (c + d) < 1 := by
    dsimp only [d, c]
    linarith only [leadingConstant_lt_eight_fifths]
  have hn := mul_lt_mul_of_pos_right hnum hNpos
  simp only [Nat.cast_mul, Nat.cast_ofNat] at hn hdu hSU hP
  nlinarith only [hPar, hP, hSU, hdu, hn, sq_nonneg (U N)]

private theorem normalized_base4_frequently {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y ^ 2 + (B : ℝ) * y = C) :
    ∃ᶠ N : ℕ in atTop, ((leadingConstant + 17 / 200) / sqrt 2) * sqrt N <
      (nonzeroCount 4 y N : ℝ) :=
  base4_frequently_of_defect_bound y (fun _ hr => quad_ones_leading_frequently hy hy₀ hy₁ hB hquad hr)
    (fun _ _ _ hd hM hε henv => defect_sqrt_envelope_eventually hy hy₀ hy₁ hB hquad hd hM hε henv)

private theorem digitCount_fract (b : ℕ) (P : ℕ → Prop) (x : ℝ) (N : ℕ) :
    digitCount b P (Int.fract x) N = digitCount b P x N := by
  classical
  unfold digitCount
  congr 1
  ext n
  rw [mem_filter, mem_filter]
  simp only [wordAt, shift_fract_phase]

/-- The larger root attains a base-four leading coefficient strictly above
`(leadingConstant + 1/12) / sqrt 2`. -/
theorem monic_base4_nonzero_frequently {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    ∃ᶠ N : ℕ in atTop, ((leadingConstant + 17 / 200) / sqrt 2) * sqrt N <
      (nonzeroCount 4 x N : ℝ) := by
  obtain ⟨hy, hy', hB, _, _, hq⟩ := root_translate_positive hx hlt hs hp
  simpa only [nonzeroCount, digitCount_fract] using
    normalized_base4_frequently (y := Int.fract x) (hx.sub_intCast _) hy.le hy' hB hq

/-- The same strict base-four lead holds for departures from 3 of the smaller root. -/
theorem monic_base4_nonmax_frequently {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    ∃ᶠ N : ℕ in atTop, ((leadingConstant + 17 / 200) / sqrt 2) * sqrt N <
      (nonmaxCount 4 x' N : ℝ) := by
  have hx' : Irrational x' := by
    rw [show x' = (s : ℝ) - x by linarith]
    exact hx.intCast_sub s
  simp_rw [nonmaxCount_eq_nonzeroCount_neg (by decide : 0 < 4) hx']
  exact monic_base4_nonzero_frequently (x' := -x) (s := -s) (p := p) hx'.neg
    (neg_lt_neg hlt) (by push_cast; linarith) (by simpa using mul_comm x' x ▸ hp)

private theorem binaryCoefficient_dyadic_shift (x : ℝ) (r j : ℕ) :
    binaryCoefficient ((2 : ℝ) ^ r * x) (j + 1) = binaryCoefficient x (r + j + 1) := by
  simp only [binaryCoefficient, wordAt]
  rw [show shift 2 ((2 : ℝ) ^ r * x) j = shift 2 x (r + j) from shift_mul_phase 2 r j x]

/-- Multiplication by a power of two drops exactly that many initial binary digits. -/
theorem binary_count_dyadic_shift (x : ℝ) (r N digit : ℕ) :
    wordCount 2 1 x digit (r + N) =
      wordCount 2 1 x digit r + wordCount 2 1 ((2 : ℝ) ^ r * x) digit N := by
  unfold wordCount
  simp only [card_filter, sum_range_add]
  congr 1
  apply sum_congr rfl
  intro n _
  rw [show shift 2 ((2 : ℝ) ^ r * x) n = shift 2 x (r + n) from shift_mul_phase 2 r n x]

private theorem ones_dyadic_shift (x : ℝ) (r N : ℕ) :
    binaryOnes (binaryCoefficient x) (r + N) = binaryOnes (binaryCoefficient x) r +
      binaryOnes (binaryCoefficient ((2 : ℝ) ^ r * x)) N := by
  simp only [binaryOnes_eq_one_count, binary_count_dyadic_shift, Int.natCast_add]

private theorem shifted_squareCoefficient {a b : ℕ → ℤ} (r n : ℕ)
    (hb : ∀ j, b j = if j = 0 then 0 else a (r + j)) :
    squareCoefficient (fun j => if j ≤ r then 0 else a j) (2 * r + n) = squareCoefficient b n := by
  let f (j : ℕ) := if j ≤ r then 0 else a j
  have he (j : ℕ) : f (j + r) = b j := by
    by_cases h : j = 0
    · simp [f, hb, h]
    · simp [f, hb, h, Nat.add_comm j r]
  rw [squareCoefficient, squareCoefficient]
  change ∑ p ∈ antidiagonal (2 * r + n), f p.1 * f p.2 = _
  have hf : ∑ p ∈ ((antidiagonal (2 * r + n)).filter fun p => r ≤ p.1 ∧ r ≤ p.2),
      f p.1 * f p.2 = ∑ p ∈ antidiagonal (2 * r + n), f p.1 * f p.2 := by
    rw [sum_filter]
    apply sum_congr rfl
    intro p _
    by_cases h₁ : r ≤ p.1 <;> by_cases h₂ : r ≤ p.2
    · simp [h₁, h₂]
    · simp [h₁, h₂, f, (le_of_not_ge h₂)]
    · simp [h₁, h₂, f, (le_of_not_ge h₁)]
    · simp [h₁, h₂, f, (le_of_not_ge h₁)]
  rw [← hf]
  refine sum_bij (fun p _ => (p.1 - r, p.2 - r)) ?_ ?_ ?_ ?_
  · intro p hp
    simp only [mem_filter, mem_antidiagonal] at hp ⊢
    omega
  · intro p hp q hq h
    simp only [mem_filter, mem_antidiagonal] at hp hq
    have h₁ := congrArg Prod.fst h
    have h₂ := congrArg Prod.snd h
    simp only at h₁ h₂
    exact Prod.ext (by omega) (by omega)
  · intro p hp
    have hp' := mem_antidiagonal.mp hp
    refine ⟨(p.1 + r, p.2 + r), ?_, ?_⟩
    · simp only [mem_filter, mem_antidiagonal]
      omega
    · exact Prod.ext (by dsimp; omega) (by dsimp; omega)
  · intro p hp
    simp only [mem_filter, mem_antidiagonal] at hp
    simpa only [Nat.sub_add_cancel hp.2.1, Nat.sub_add_cancel hp.2.2] using
      (congrArg₂ (· * ·) (he (p.1 - r)) (he (p.2 - r)))

/-- Deleting a dyadic prefix costs at most the initial reference mass and the
ordered pairs involving one of the deleted bits. -/
theorem defect_dyadic_shift (x : ℝ) (r N : ℕ) :
    intervalDefect (binaryCoefficient x) 0 (2 * r + N) ≤
      intervalDefect (binaryCoefficient ((2 : ℝ) ^ r * x)) 0 N + 4 * (r : ℤ) +
        2 * (r : ℤ) * binaryOnes (binaryCoefficient x) (2 * r + N) := by
  let a := binaryCoefficient x
  let b := binaryCoefficient ((2 : ℝ) ^ r * x)
  let f (j : ℕ) := if j ≤ r then 0 else a j
  let g (j : ℕ) := if j ≤ r then a j else 0
  let M := 2 * r + N
  have ha := binaryCoefficient_bounds x
  have hf₀ : f 0 = 0 := by simp [f]
  have hg₀ : g 0 = 0 := by simp [g, a, binaryCoefficient]
  have hf (j : ℕ) : 0 ≤ f j ∧ f j ≤ a j := by
    by_cases hj : j ≤ r <;> simp [f, hj, show 0 ≤ a j from (ha j).1]
  have hg (j : ℕ) : 0 ≤ g j ∧ g j ≤ 1 := by
    by_cases hj : j ≤ r <;> simp [g, hj, show 0 ≤ a j ∧ a j ≤ 1 from ha j]
  have hcol (j : ℕ) : squareCoefficient a j = squareCoefficient f j +
      crossCoefficient g a j + crossCoefficient f g j := by
    simp only [squareCoefficient, crossCoefficient, ← sum_add_distrib]
    apply sum_congr rfl
    intro p _
    by_cases h₁ : p.1 ≤ r <;> by_cases h₂ : p.2 ≤ r <;> simp [f, g, h₁, h₂]
  have htri (j : ℕ) : |squareCoefficient a j - 2| ≤ |squareCoefficient f j - 2| +
      crossCoefficient g a j + crossCoefficient f g j := by
    rw [hcol j, show squareCoefficient f j + crossCoefficient g a j + crossCoefficient f g j - 2 =
      (squareCoefficient f j - 2) + crossCoefficient g a j + crossCoefficient f g j by ring]
    have h₁ := crossCoefficient_nonneg (fun i => (hg i).1) (fun i => (ha i).1) j
    have h₂ := crossCoefficient_nonneg (fun i => (hf i).1) (fun i => (hg i).1) j
    have hbound := abs_add_le (squareCoefficient f j - 2) (crossCoefficient g a j)
    rw [abs_of_nonneg h₁] at hbound
    exact (abs_add_le _ _).trans (by
      rw [abs_of_nonneg h₂]
      exact add_le_add_left hbound _)
  have hsum := sum_le_sum (s := range M) (fun j _ => htri (j + 1))
  simp only [sum_add_distrib] at hsum
  have hcut : (∑ j ∈ range M, |squareCoefficient f (j + 1) - 2|) =
      4 * (r : ℤ) + intervalDefect b 0 N := by
    dsimp only [M]
    rw [sum_range_add]
    have hzero (j : ℕ) (hj : j ∈ range (2 * r)) : squareCoefficient f (j + 1) = 0 := by
      apply sum_eq_zero
      intro p hp
      have hp' := mem_antidiagonal.mp hp
      have hj' := mem_range.mp hj
      by_cases h₁ : p.1 ≤ r
      · simp [f, h₁]
      · have h₂ : p.2 ≤ r := by omega
        simp [f, h₂]
    have hshort : (∑ j ∈ range (2 * r), |squareCoefficient f (j + 1) - 2|) = 4 * (r : ℤ) := by
      rw [sum_congr rfl (fun j hj => show |squareCoefficient f (j + 1) - 2| = (2 : ℤ) by
        rw [hzero j hj]; decide), sum_const, card_range, nsmul_eq_mul, Nat.cast_mul]
      ring
    rw [hshort, intervalDefect, Nat.Ico_zero_eq_range]
    congr 1
    apply sum_congr rfl
    intro j _
    rw [Nat.add_assoc]
    have hshift : ∀ i, b i = if i = 0 then 0 else a (r + i) := by
      intro i
      cases i with
      | zero => simp [b, binaryCoefficient]
      | succ i =>
        simp only [Nat.succ_ne_zero, ite_false]
        exact binaryCoefficient_dyadic_shift x r i
    rw [show squareCoefficient f (2 * r + (j + 1)) = squareCoefficient b (j + 1) from
      shifted_squareCoefficient r (j + 1) hshift]
  have hgS : binaryOnes g M ≤ (r : ℤ) := by
    unfold binaryOnes
    simp only [g, ← sum_filter]
    calc
      _ ≤ ∑ j ∈ range r, a (j + 1) := by
        apply sum_le_sum_of_subset_of_nonneg
        · intro j hj
          exact mem_range.mpr (by have := (mem_filter.mp hj).2; omega)
        · intro j _ _
          exact (ha (j + 1)).1
      _ ≤ _ := by simpa using (sum_le_sum (s := range r) (fun j _ => (ha (j + 1)).2))
  have hfS : binaryOnes f M ≤ binaryOnes a M := sum_le_sum fun j _ => (hf (j + 1)).2
  have hSa : 0 ≤ binaryOnes a M := sum_nonneg fun j _ => (ha (j + 1)).1
  have hSg : 0 ≤ binaryOnes g M := sum_nonneg fun j _ => (hg (j + 1)).1
  have h₁ := (cross_prefix_bound hg₀ (show a 0 = 0 from rfl)
    (fun j => (hg j).1) (fun j => (ha j).1) M).trans (mul_le_mul_of_nonneg_right hgS hSa)
  have h₂ := (cross_prefix_bound hf₀ hg₀ (fun j => (hf j).1) (fun j => (hg j).1) M).trans
    (mul_le_mul hfS hgS hSg hSa)
  rw [hcut] at hsum
  change intervalDefect a 0 M ≤ _
  rw [intervalDefect, Nat.Ico_zero_eq_range]
  linarith only [hsum, h₁, h₂]

private theorem dyadic_monic_data {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : (2 : ℝ) ^ r * (x + x') = s)
    (hp : (2 : ℝ) ^ r * (x * x') = p) :
    let q := (2 : ℝ) ^ r
    Irrational (q * x) ∧ q * x' < q * x ∧ q * x + q * x' = s ∧
      (q * x) * (q * x') = (((2 : ℤ) ^ r * p : ℤ) : ℝ) := by
  dsimp only
  refine ⟨?_, mul_lt_mul_of_pos_left hlt (by positivity), by linarith only [hs], ?_⟩
  · have h := hx.natCast_mul (m := (2 : ℕ) ^ r) (pow_ne_zero _ (by decide))
    simpa only [Nat.cast_pow, Nat.cast_ofNat] using h
  · simp only [Int.cast_mul, Int.cast_pow, Int.cast_ofNat]
    rw [show (2 : ℝ) ^ r * x * ((2 : ℝ) ^ r * x') = (2 : ℝ) ^ r * ((2 : ℝ) ^ r * (x * x')) by ring, hp]

/-- Binary square-root witnesses for both roots with power-of-two leading coefficient.
The hypotheses on sum and product are Vieta's identities for that equation. -/
theorem dyadic_binary_leading_frequently {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : (2 : ℝ) ^ r * (x + x') = s)
    (hp : (2 : ℝ) ^ r * (x * x') = p) {c : ℝ} (hc : c < leadingConstant) :
    ∃ᶠ N : ℕ in atTop, c * sqrt N < (wordCount 2 1 x 1 N : ℝ) ∧
      c * sqrt N < (wordCount 2 1 x' 0 N : ℝ) := by
  let L := max c 0
  have hL : L < leadingConstant := max_lt_iff.mpr ⟨hc, leadingConstant_pos⟩
  obtain ⟨J, hLJ, hJ⟩ := exists_between hL
  obtain ⟨hx₁, ho, ht, hp'⟩ := dyadic_monic_data hx hlt hs hp
  have hf := monic_binary_leading_frequently hx₁ ho ht hp' hJ
  have hL₀ : 0 ≤ L := le_max_right _ _
  have hgap : 0 < J - L := sub_pos.mpr hLJ
  have he := sqrt_tendsto_atTop.eventually_ge_atTop (L * sqrt r / (J - L))
  apply frequently_atTop.mpr
  intro A
  obtain ⟨n, ⟨hn₁, hn₂⟩, hN, hscale⟩ := (hf.and_eventually ((eventually_ge_atTop A).and he)).exists
  refine ⟨r + n, by omega, ?_⟩
  have hsmall : c * sqrt (r + n : ℕ) ≤ J * sqrt n := by
    have h := sqrt_add_bound (r : ℝ) n (Nat.cast_nonneg _) (Nat.cast_nonneg _)
    rw [← Nat.cast_add] at h
    have h₁ := mul_le_mul_of_nonneg_left h hL₀
    have h₂ := (div_le_iff₀ hgap).mp hscale
    have hcL : c ≤ L := le_max_left _ _
    exact (mul_le_mul_of_nonneg_right hcL (sqrt_nonneg _)).trans (by nlinarith only [h₁, h₂])
  rw [binary_count_dyadic_shift, binary_count_dyadic_shift]
  simp only [Nat.cast_add] at hsmall ⊢
  exact ⟨(hsmall.trans_lt hn₁).trans_le (le_add_of_nonneg_left (Nat.cast_nonneg _)),
    (hsmall.trans_lt hn₂).trans_le (le_add_of_nonneg_left (Nat.cast_nonneg _))⟩

/-- Binary excess for the power-of-two leading coefficient case, conditional only
on the endpoint for the scaled monic orientation. -/
theorem dyadic_binary_excess_of_saturation_endpoint {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : (2 : ℝ) ^ r * (x + x') = s)
    (hp : (2 : ℝ) ^ r * (x * x') = p)
    (hend : SaturationEndpoint (binaryCoefficient ((2 : ℝ) ^ r * x)))
    {K : ℝ} (hK : K < overshootConstant) :
    ∃ᶠ N : ℕ in atTop,
      leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) < (wordCount 2 1 x 1 N : ℝ) ∧
      leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) < (wordCount 2 1 x' 0 N : ℝ) := by
  let L := max K 0
  have hL : L < overshootConstant :=
    max_lt_iff.mpr ⟨hK, (by norm_num : (0 : ℝ) < 1 / 480).trans overshootConstant_gt_one_over_480⟩
  obtain ⟨J, hLJ, hJ⟩ := exists_between hL
  obtain ⟨hx₁, ho, ht, hp'⟩ := dyadic_monic_data hx hlt hs hp
  have hf := monic_binary_excess_of_saturation_endpoint hx₁ ho ht hp' hend hJ
  have hL₀ : 0 ≤ L := le_max_right _ _
  have hgap : 0 < J - L := sub_pos.mpr hLJ
  let E := leadingConstant * sqrt r + L * (r : ℝ) ^ (1 / 10 : ℝ)
  have hpow := (tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 1 / 10)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  have he := hpow.eventually_ge_atTop (E / (J - L))
  apply frequently_atTop.mpr
  intro A
  obtain ⟨n, ⟨hn₁, hn₂⟩, hN, hscale⟩ := (hf.and_eventually ((eventually_ge_atTop A).and he)).exists
  refine ⟨r + n, by omega, ?_⟩
  have hsmall :
      leadingConstant * sqrt (r + n : ℕ) + K * (r + n : ℕ) ^ (1 / 10 : ℝ) ≤
        leadingConstant * sqrt n + J * (n : ℝ) ^ (1 / 10 : ℝ) := by
    have hs' := sqrt_add_bound (r : ℝ) n (Nat.cast_nonneg _) (Nat.cast_nonneg _)
    have ht' := rpow_add_le_add_rpow (p := 1 / 10) (Nat.cast_nonneg (α := ℝ) r) (Nat.cast_nonneg n)
      (by norm_num) (by norm_num)
    rw [← Nat.cast_add] at hs' ht'
    have h := (div_le_iff₀ hgap).mp hscale
    change E ≤ (n : ℝ) ^ (1 / 10 : ℝ) * (J - L) at h
    dsimp only [E] at h
    have hLK : K ≤ L := le_max_left _ _
    nlinarith only [mul_le_mul_of_nonneg_left hs' leadingConstant_pos.le,
      mul_le_mul_of_nonneg_left ht' hL₀,
      mul_le_mul_of_nonneg_right hLK (show 0 ≤ ((r + n : ℕ) : ℝ) ^ (1 / 10 : ℝ) by positivity), h]
  rw [binary_count_dyadic_shift, binary_count_dyadic_shift]
  simp only [Nat.cast_add] at hsmall ⊢
  exact ⟨(hsmall.trans_lt hn₁).trans_le (le_add_of_nonneg_left (Nat.cast_nonneg _)),
    (hsmall.trans_lt hn₂).trans_le (le_add_of_nonneg_left (Nat.cast_nonneg _))⟩

private theorem dyadic_defect_sqrt_envelope {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : (2 : ℝ) ^ r * (x + x') = s)
    (hp : (2 : ℝ) ^ r * (x * x') = p)
    {d M ε : ℝ} (hd : 0 ≤ d) (hM : 0 ≤ M) (hε : 0 < ε)
    (henv : ∀ n : ℕ, (binaryOnes (binaryCoefficient x) n : ℝ) ≤ (leadingConstant + d) * sqrt n + M) :
    ∀ᶠ N : ℕ in atTop, (intervalDefect (binaryCoefficient x) 0 N : ℝ) ≤
      (6 * leadingConstant * d + 3 * d ^ 2 + ε) * N := by
  let z := (2 : ℝ) ^ r * x
  let a := binaryCoefficient x
  let c := leadingConstant
  let M' := M + (c + d) * sqrt r
  have hc : 0 < c := leadingConstant_pos
  have hM' : 0 ≤ M' := by dsimp [M']; positivity
  have hz (n : ℕ) : (binaryOnes (binaryCoefficient (Int.fract z)) n : ℝ) ≤
      (c + d) * sqrt n + M' := by
    rw [coefficients_fract]
    have h := ones_dyadic_shift x r n
    have h' : (binaryOnes a (r + n) : ℝ) =
        (binaryOnes a r : ℝ) + (binaryOnes (binaryCoefficient z) n : ℝ) := by
      dsimp only [a, z]
      exact_mod_cast h
    have ha₀ : (0 : ℝ) ≤ binaryOnes a r := by
      exact_mod_cast (sum_nonneg (fun j _ => (binaryCoefficient_bounds x (j + 1)).1) :
        0 ≤ binaryOnes a r)
    have ht := sqrt_add_bound (r : ℝ) (n : ℝ) (Nat.cast_nonneg _) (Nat.cast_nonneg _)
    rw [← Nat.cast_add] at ht
    dsimp only [M']
    nlinarith only [henv (r + n), h', ha₀, mul_le_mul_of_nonneg_left ht (by positivity : 0 ≤ c + d)]
  obtain ⟨hz₁, ho, ht, hp'⟩ := dyadic_monic_data hx hlt hs hp
  obtain ⟨hy, hy', hB, _, _, hq⟩ := root_translate_positive hz₁ ho ht hp'
  have he := defect_sqrt_envelope_eventually (y := Int.fract z) (hz₁.sub_intCast _) hy.le hy' hB hq
    hd hM' (half_pos hε) hz
  rw [coefficients_fract] at he
  obtain ⟨F, hF⟩ := eventually_atTop.mp he
  let H := 2 * (r : ℝ) * (c + d)
  let J := 4 * (r : ℝ) + 2 * (r : ℝ) * M
  have hsmall : Tendsto (fun N : ℕ => (H * sqrt N + J) / N) atTop (𝓝 0) := by
    have h₁ := (rpow_ratio_tendsto_zero (p := 1 / 2) (q := 1) (by norm_num)).const_mul H
    simpa only [sqrt_eq_rpow, rpow_one, add_div, mul_div_assoc, add_zero, mul_zero] using
      h₁.add (tendsto_const_div_atTop_nhds_zero_nat J)
  filter_upwards [eventually_ge_atTop (F + 2 * r), hsmall.eventually_lt_const (half_pos hε),
    eventually_gt_atTop (0 : ℕ)] with N hN hsmallN hn
  have hr : 2 * r ≤ N := by omega
  have hcut : 2 * r + (N - 2 * r) = N := by omega
  have hshift := defect_dyadic_shift x r (N - 2 * r)
  rw [hcut] at hshift
  have hshift' : (intervalDefect a 0 N : ℝ) ≤
      (intervalDefect (binaryCoefficient z) 0 (N - 2 * r) : ℝ) + 4 * (r : ℝ) +
        2 * (r : ℝ) * (binaryOnes a N : ℝ) := by
    dsimp only [a, z]
    exact_mod_cast hshift
  have hF' := hF (N - 2 * r) (by omega)
  have hC : 0 ≤ 6 * c * d + 3 * d ^ 2 + ε / 2 := by positivity
  have hupper := hF'.trans (mul_le_mul_of_nonneg_left
    (Nat.cast_le.mpr (Nat.sub_le N (2 * r))) hC)
  have hcost := mul_le_mul_of_nonneg_left (henv N) (show 0 ≤ 2 * (r : ℝ) by positivity)
  have hsmall' := (div_lt_iff₀ (Nat.cast_pos.mpr hn)).mp hsmallN
  dsimp only [H, J] at hsmall'
  change (intervalDefect a 0 N : ℝ) ≤ (6 * c * d + 3 * d ^ 2 + ε) * N
  nlinarith only [hshift', hupper, hcost, hsmall']

/-- The base-four leading improvement survives a dyadic prefix, including odd
prefix lengths which alter the alignment of all subsequent pairs. -/
theorem dyadic_base4_nonzero_frequently {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : (2 : ℝ) ^ r * (x + x') = s)
    (hp : (2 : ℝ) ^ r * (x * x') = p) :
    ∃ᶠ N : ℕ in atTop, ((leadingConstant + 17 / 200) / sqrt 2) * sqrt N <
      (nonzeroCount 4 x N : ℝ) := by
  refine base4_frequently_of_defect_bound x (fun _ hc => ?_)
    (fun _ _ _ hd hM hε henv => dyadic_defect_sqrt_envelope hx hlt hs hp hd hM hε henv)
  refine (dyadic_binary_leading_frequently hx hlt hs hp hc).mono fun N hn => ?_
  simpa only [binaryOnes_eq_one_count, Int.cast_natCast] using hn.1

/-- The base-four improvement for departures from 3 of a smaller root with
power-of-two leading coefficient. -/
theorem dyadic_base4_nonmax_frequently {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : (2 : ℝ) ^ r * (x + x') = s)
    (hp : (2 : ℝ) ^ r * (x * x') = p) :
    ∃ᶠ N : ℕ in atTop, ((leadingConstant + 17 / 200) / sqrt 2) * sqrt N <
      (nonmaxCount 4 x' N : ℝ) := by
  obtain ⟨hz, _, hzsum, _⟩ := dyadic_monic_data hx hlt hs hp
  have hz' : Irrational ((2 : ℝ) ^ r * x') := by
    rw [show (2 : ℝ) ^ r * x' = (s : ℝ) - (2 : ℝ) ^ r * x by linarith only [hzsum]]
    exact hz.intCast_sub s
  have hx' : Irrational x' := by
    rw [irrational_iff_ne_rational] at *
    intro u v hv he
    apply hz' ((2 : ℤ) ^ r * u) v hv
    simp only [Int.cast_mul, Int.cast_pow, Int.cast_ofNat, he, mul_div_assoc]
  simp_rw [nonmaxCount_eq_nonzeroCount_neg (by decide : 0 < 4) hx']
  exact dyadic_base4_nonzero_frequently (x' := -x) (r := r) (s := -s) (p := p) hx'.neg
    (neg_lt_neg hlt) (by push_cast; linarith only [hs]) (by simpa [mul_comm x' x] using hp)

/-- Ordered real roots of the indicated quadratic satisfy its Vieta identities. -/
theorem quadratic_vieta {A x x' : ℝ} {s p : ℤ} (hlt : x' < x)
    (hx : A * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : A * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    A * (x + x') = s ∧ A * (x * x') = p := by
  have h : (x - x') * (A * (x + x') - s) = 0 := by linear_combination hx - hx'
  have hs := sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hlt.ne'))
  exact ⟨hs, by nlinarith only [hx, congrArg (fun z : ℝ => z * x) hs]⟩

/-- A real root of a monic integer quadratic irreducible over the rationals is irrational. -/
theorem irrational_of_irreducible_monic_quadratic {x : ℝ} {s p : ℤ}
    (hi : Irreducible ((Polynomial.X : Polynomial ℚ) ^ 2 -
      Polynomial.C (s : ℚ) * Polynomial.X + Polynomial.C (p : ℚ)))
    (hx : x ^ 2 - (s : ℝ) * x + p = 0) : Irrational x := by
  open Polynomial in
  rw [irrational_iff_ne_rational]
  intro a b hb he
  let f : ℚ[X] := X ^ 2 - C (s : ℚ) * X + C (p : ℚ)
  let q : ℚ := (a : ℚ) / b
  have hroot : f.IsRoot q := by
    change f.eval q = 0
    simp only [f, eval_add, eval_sub, eval_pow, eval_mul, eval_X, eval_C]
    have hr : (q : ℝ) = x := by
      simp only [q, Rat.cast_div, Rat.cast_intCast]
      exact he.symm
    exact_mod_cast (show (q : ℝ) ^ 2 - (s : ℝ) * (q : ℝ) + p = 0 from by simpa only [hr] using hx)
  have hdeg := degree_eq_one_of_irreducible_of_root hi hroot
  have hf : f.natDegree = 2 := by
    dsimp only [f]
    have h : (C (s : ℚ) * X).natDegree < (X ^ 2 : ℚ[X]).natDegree := by
      have := natDegree_C_mul_le (s : ℚ) (X : ℚ[X])
      simp only [natDegree_X, natDegree_pow, mul_one] at this ⊢
      omega
    have h' := natDegree_sub_eq_left_of_natDegree_lt h
    rw [natDegree_add_eq_left_of_natDegree_lt (by rw [h', natDegree_C, natDegree_pow, natDegree_X]; decide),
      h', natDegree_pow, natDegree_X, mul_one]
  have hf' : f.natDegree ≤ 1 := natDegree_le_of_degree_le hdeg.le
  omega

/-- The unconditional binary and base-four leading bounds for an ordered pair of roots. -/
def QuadraticDigitBounds (x x' : ℝ) : Prop :=
  (∀ c < leadingConstant, ∃ᶠ N : ℕ in atTop,
    c * sqrt N < (wordCount 2 1 x 1 N : ℝ) ∧ c * sqrt N < (wordCount 2 1 x' 0 N : ℝ)) ∧
  (∃ᶠ N : ℕ in atTop, ((leadingConstant + 17 / 200) / sqrt 2) * sqrt N <
    (nonzeroCount 4 x N : ℝ)) ∧
  (∃ᶠ N : ℕ in atTop, ((leadingConstant + 17 / 200) / sqrt 2) * sqrt N <
    (nonmaxCount 4 x' N : ℝ))

/-- The explicit base-four increment is strictly greater than the required (1/12). -/
theorem base4_coefficient_strict :
    (leadingConstant + 1 / 12) / sqrt 2 < (leadingConstant + 17 / 200) / sqrt 2 := by
  apply div_lt_div_of_pos_right _ (by positivity)
  linarith

/-- Leading bounds for an irreducible monic quadratic specified by its real root equations. -/
theorem irreducible_monic_quadratic_digit_bounds {x x' : ℝ} {s p : ℤ}
    (hi : Irreducible ((Polynomial.X : Polynomial ℚ) ^ 2 -
      Polynomial.C (s : ℚ) * Polynomial.X + Polynomial.C (p : ℚ)))
    (hlt : x' < x) (hx : x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : x' ^ 2 - (s : ℝ) * x' + p = 0) :
    QuadraticDigitBounds x x' := by
  have hI := irrational_of_irreducible_monic_quadratic hi hx
  obtain ⟨hs, hp⟩ := quadratic_vieta (A := 1) hlt (by simpa) (by simpa)
  simp only [one_mul] at hs hp
  exact ⟨fun _ hc => monic_binary_leading_frequently hI hlt hs hp hc,
    monic_base4_nonzero_frequently hI hlt hs hp, monic_base4_nonmax_frequently hI hlt hs hp⟩

/-- Leading bounds for an irrational quadratic pair with leading coefficient `2^r`. -/
theorem dyadic_quadratic_digit_bounds {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hI : Irrational x) (hlt : x' < x)
    (hx : (2 : ℝ) ^ r * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : (2 : ℝ) ^ r * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    QuadraticDigitBounds x x' := by
  obtain ⟨hs, hp⟩ := quadratic_vieta hlt hx hx'
  exact ⟨fun _ hc => dyadic_binary_leading_frequently hI hlt hs hp hc,
    dyadic_base4_nonzero_frequently hI hlt hs hp, dyadic_base4_nonmax_frequently hI hlt hs hp⟩

/-- Every nonsquare natural radicand gives the unconditional binary and base-four bounds. -/
theorem sqrt_nonsquare_digit_bounds {m : ℕ} (hm : 2 ≤ m) (hn : ¬ IsSquare m) :
    QuadraticDigitBounds (sqrt m) (-sqrt m) := by
  have hI : Irrational (sqrt m) := irrational_sqrt_natCast_iff.mpr hn
  have hpos : 0 < sqrt (m : ℝ) := sqrt_pos.mpr (Nat.cast_pos.mpr (by omega))
  have he : sqrt (m : ℝ) ^ 2 = m := sq_sqrt (Nat.cast_nonneg _)
  apply dyadic_quadratic_digit_bounds (r := 0) (s := 0) (p := -(m : ℤ)) hI (by linarith)
  · simp
  · simp

private theorem not_square_between {m k : ℕ} (h₁ : k * k < m) (h₂ : m < (k + 1) * (k + 1)) :
    ¬ IsSquare m := by
  rintro ⟨a, rfl⟩
  by_cases h : a ≤ k
  · exact (not_lt_of_ge (Nat.mul_le_mul h h)) h₁
  · have h' : k + 1 ≤ a := by omega
    exact (not_lt_of_ge (Nat.mul_le_mul h' h')) h₂

/-- The radical examples include the nonsquarefree radicands 8 and 12. -/
theorem concrete_radical_digit_bounds :
    QuadraticDigitBounds (sqrt 2) (-sqrt 2) ∧ QuadraticDigitBounds (sqrt 3) (-sqrt 3) ∧
    QuadraticDigitBounds (sqrt 5) (-sqrt 5) ∧ QuadraticDigitBounds (sqrt 8) (-sqrt 8) ∧
    QuadraticDigitBounds (sqrt 12) (-sqrt 12) := by
  have hex (m k : ℕ) (hm : 2 ≤ m) (h₁ : k * k < m) (h₂ : m < (k + 1) * (k + 1)) :
      QuadraticDigitBounds (sqrt m) (-sqrt m) := sqrt_nonsquare_digit_bounds hm (not_square_between h₁ h₂)
  exact ⟨by exact_mod_cast hex 2 1 (by decide) (by decide) (by decide),
    by exact_mod_cast hex 3 1 (by decide) (by decide) (by decide),
    by exact_mod_cast hex 5 2 (by decide) (by decide) (by decide),
    by exact_mod_cast hex 8 2 (by decide) (by decide) (by decide),
    by exact_mod_cast hex 12 3 (by decide) (by decide) (by decide)⟩

private theorem goldenRatio_data : Irrational goldenRatio ∧
    goldenRatio ^ 2 - goldenRatio - 1 = 0 ∧ 1 < goldenRatio ∧ goldenRatio < 2 := by
  have hI : Irrational (sqrt 5) := (show Nat.Prime 5 by decide).irrational_sqrt
  have h₁ : 1 < sqrt (5 : ℝ) := (lt_sqrt (by norm_num)).mpr (by norm_num)
  have h₂ : sqrt (5 : ℝ) < 3 := (sqrt_lt' (by norm_num)).mpr (by norm_num)
  have he : sqrt (5 : ℝ) ^ 2 = 5 := sq_sqrt (by norm_num)
  refine ⟨by simpa [goldenRatio] using (hI.ratCast_add (1 : ℚ)).div_ratCast (q := 2) (by norm_num), ?_⟩
  unfold goldenRatio
  exact ⟨by nlinarith only [he], by linarith only [h₁], by linarith only [h₂]⟩

/-- The golden ratio and its conjugate. -/
theorem golden_ratio_digit_bounds : QuadraticDigitBounds goldenRatio (1 - goldenRatio) := by
  obtain ⟨hI, he, h₁, _⟩ := goldenRatio_data
  apply dyadic_quadratic_digit_bounds (r := 0) (s := 1) (p := -1) hI (by linarith)
  all_goals norm_num
  all_goals nlinarith only [he]

/-- Both roots of `X^2 + 11 X + 29` are negative and have the stated digit bounds. -/
theorem negative_trace_digit_bounds :
    goldenRatio - 6 < 0 ∧ -5 - goldenRatio < 0 ∧
      QuadraticDigitBounds (goldenRatio - 6) (-5 - goldenRatio) := by
  obtain ⟨hI, he, h₁, h₂⟩ := goldenRatio_data
  refine ⟨by linarith, by linarith, ?_⟩
  apply dyadic_quadratic_digit_bounds (r := 0) (s := -11) (p := 29) (by simpa using hI.sub_intCast 6) (by linarith)
  all_goals norm_num
  all_goals nlinarith only [he]

end NormalityChecker.Phase57QuadraticFamily
