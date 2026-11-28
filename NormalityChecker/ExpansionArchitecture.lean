module

public import NormalityChecker.HigherOrderTower
public import NormalityChecker.FourierTest
public import NormalityChecker.RationalWeights
public import Mathlib.NumberTheory.Padics.PadicVal.Basic
public import Mathlib.NumberTheory.Real.Irrational
public import Mathlib.Data.Rat.Lemmas
public import Mathlib.Algebra.Order.Floor.Semifield
public import Mathlib.Algebra.Polynomial.Coeff
public import Mathlib.Analysis.SpecificLimits.Basic
public import Mathlib.Analysis.Normed.Group.InfiniteSum

/-! # Phase 27 Track H4: companion formalization of the expansion architecture

Kernel formalization of Phase 27 Track H4 Priorities #4–#7. Every result has zero external inputs
and depends only on the standard axioms `propext`, `Classical.choice` and `Quot.sound`.

1. **Priority #4: `GF-51`, Theorem C4.3** (blueprint: §5 of `notes/phase27/reviews/audit-2-gf51.md`).
   The two-state carry automaton `carryStep`/`carryState` defines `blockWeight` (`h_L(w)`), with
   `Δ ∈ {-1, 0, 1}` (`carryState_close`). The recurrences `blockWeightSum_succ`
   (`S_{L+1} = 2 S_L + Z_{L+1}`), `balancedCount_succ` and `three_mul_balancedCount`
   (`3 Z_L = 2^L + 2 (-1)^L`) give `nine_mul_blockWeightSum`
   (`9 ∑_{w < 2^L} h_L(w) = 3 L 2^L - 2^{L+1} + 2 (-1)^L`) and `blockWeight_average`, the floor
   `m₁^{(2^L)} = 1/3 - (2 + (-1/2)^{L-1})/(9L)` (`carryFloor`, `carryFloor_values`). The carry lemma
   `carry_mem` (carries `P_n - ⌊2^n x⌋ ∈ {0, 1}` for non-dyadic `x`), `signed_digit_eq`,
   `blockWeight_le_pathCost` and `sum_blockWeight_le` give `not_orderNormal_of_light`: signed-weight
   density below `m₁^{(2^L)}` excludes simple normality in base `2^L` (`OrderNormal (2^L) 1`).
2. **Priority #5: Track C, the reciprocal Stoneham coefficient theorem** (§6 of
   `notes/phase27/reciprocal-stoneham-and-algebras.md`). `recipCoeff` (`h_n`) satisfies
   `h_n = -∑_{j ≥ 1, d_j ≤ n} c^{d_j - j} h_{n - d_j}` with `d_j = stonehamLag c j`, and
   `g_n = recipG c n = h_n / c^n` inverts `A(u) = ∑_{j ≥ 0} c^{-j} u^{d_j}` (`stonehamA_mul_G`).
   For every `c ≥ 2`: `recipCoeff_modEq` (`h_n ≡ (-1)^n mod c`), `recipG_den` (denominator `c^n`)
   and `padicValRat_recipG` (`v_p(g_n) = -n`); for the Lambert coefficients `c_r` of `C_{c,b}`,
   `lambertCoeffInt_modEq` (`c^r c_r ≡ (-1)^{r+1} mod c`), `lambertCoeff_den` and
   `padicValRat_lambertCoeff`. For `c ≥ 3`: `sum_abs_recipG_le` (`∑ |g_n| ≤ (c - 1)/(c - 2)`),
   `summable_recipG_mul_pow` (`|u| ≤ 1`) and `abs_lambertCoeff_le` (`|c_r| ≤ 1/(c - 2)`).
3. **Priority #6: Track A gauges (`A3.3`–`A3.4`) and OP-12 subproducts (`A5.4(a)–(b)`).**
   `gauge_partial_sum`, `gauge_tendsto_iff`, `gauge_hasSum_iff`, `carry_gauge_iff` (with the unique
   `canonicalGauge`, `gauge_unique`) and `gauge_generating_sum` (`F' - F = (1 - bz) Δ`, truncated).
   `binary_sum_injective` (binary uniqueness) gives `subproduct_expand`, `subproduct_coeff`
   (coefficients in `{0, 1}`), `subproduct_range` (`∏_{j<M} (1 + x^{s 2^j}) = ∑_{m<2^M} x^{sm}`)
   and `tendsto_op12_product` (`∏_{j ≥ 0} (1 + b^{-s 2^j}) = b^s/(b^s - 1)`).
4. **Priority #7: Track D, quadratic fields.** `normal_affine_rat_iff`, `quadratic_field_normal_iff`,
   `quadratic_field_all_irrationals_equiv`, `quadratic_field_irrational_normal_iff`,
   `quadratic_inv_normal_iff`, `pell_unit_normal_iff`, `pell_pow_normal_iff` and
   `pell_zpow_normal_iff`: every `a + c√D` with `c ≠ 0`, and every nonzero power of a Pell unit
   `u + v√D` with `v ≠ 0`, has the base-`b` normality status of `√D`.
-/

@[expose] public section

open Finset Filter
open scoped Topology

namespace NormalityChecker.ExpansionArchitecture

open HigherOrderTower SimpleNormalityKernel

/-! ## Priority #4: `GF-51`, Theorem C4.3 -/

section CarryFloor

/-- One step of the two-state carry automaton of Theorem C4.3. The pair `v = (v₀, v₁)` holds the
least signed-digit cost of a prefix ending in carry `0` and in carry `1`. -/
def carryStep (β : ℕ) (v : ℕ × ℕ) : ℕ × ℕ :=
  if β = 0 then (v.1, min v.1 v.2 + 1) else (min v.1 v.2 + 1, v.2)

theorem carryStep_zero (v : ℕ × ℕ) : carryStep 0 v = (v.1, min v.1 v.2 + 1) := rfl

theorem carryStep_one (v : ℕ × ℕ) : carryStep 1 v = (min v.1 v.2 + 1, v.2) := rfl

/-- The cost pair after reading the `L` low bits of `w`, most significant bit first, from a free
starting carry. -/
def carryState : ℕ → ℕ → ℕ × ℕ
  | 0, _ => (0, 0)
  | L + 1, w => carryStep (w % 2) (carryState L (w / 2))

/-- `h_L(w)`: the least signed-digit weight of a length-`L` block that reads the word `w`, with
both boundary carries free. -/
def blockWeight (L w : ℕ) : ℕ := min (carryState L w).1 (carryState L w).2

/-- The two costs differ by at most one (`Δ ∈ {-1, 0, 1}`). -/
theorem carryState_close (L w : ℕ) :
    (carryState L w).1 ≤ (carryState L w).2 + 1 ∧ (carryState L w).2 ≤ (carryState L w).1 + 1 := by
  induction L generalizing w with
  | zero => simp [carryState]
  | succ L ih =>
    obtain ⟨h1, h2⟩ := ih (w / 2)
    simp only [carryState, carryStep]
    split_ifs <;> dsimp only <;> omega

theorem carryState_double (L w : ℕ) :
    carryState (L + 1) (2 * w) = carryStep 0 (carryState L w) := by
  simp only [carryState, show 2 * w % 2 = 0 by omega, show 2 * w / 2 = w by omega]

theorem carryState_double_add_one (L w : ℕ) :
    carryState (L + 1) (2 * w + 1) = carryStep 1 (carryState L w) := by
  simp only [carryState, show (2 * w + 1) % 2 = 1 by omega, show (2 * w + 1) / 2 = w by omega]

/-- `1` when the two costs differ (`Δ ≠ 0`), else `0`. -/
def unbalanced (v : ℕ × ℕ) : ℕ := if v.1 = v.2 then 0 else 1

/-- `1` when the two costs agree (`Δ = 0`), else `0`. -/
def balanced (v : ℕ × ℕ) : ℕ := if v.1 = v.2 then 1 else 0

private theorem pair_blockWeight (L w : ℕ) :
    blockWeight (L + 1) (2 * w) + blockWeight (L + 1) (2 * w + 1) =
      2 * blockWeight L w + unbalanced (carryState L w) := by
  rw [blockWeight, blockWeight, blockWeight, carryState_double, carryState_double_add_one]
  obtain ⟨h1, h2⟩ := carryState_close L w
  generalize carryState L w = v at h1 h2 ⊢
  obtain ⟨a, b⟩ := v
  simp only [carryStep_zero, carryStep_one, unbalanced] at h1 h2 ⊢
  split_ifs <;> omega

private theorem pair_balanced (L w : ℕ) :
    balanced (carryState (L + 1) (2 * w)) + balanced (carryState (L + 1) (2 * w + 1)) =
      unbalanced (carryState L w) := by
  rw [carryState_double, carryState_double_add_one]
  obtain ⟨h1, h2⟩ := carryState_close L w
  generalize carryState L w = v at h1 h2 ⊢
  obtain ⟨a, b⟩ := v
  rcases (by omega : b = a + 1 ∨ b = a ∨ a = b + 1) with rfl | rfl | rfl <;>
    simp [carryStep, balanced, unbalanced]

private theorem sum_range_two_mul {M : Type*} [AddCommMonoid M] (f : ℕ → M) (n : ℕ) :
    ∑ i ∈ range (2 * n), f i = ∑ i ∈ range n, (f (2 * i) + f (2 * i + 1)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, sum_range_succ, sum_range_succ, ih,
      sum_range_succ, add_assoc]

/-- `S_L = ∑_{w < 2^L} h_L(w)`. -/
def blockWeightSum (L : ℕ) : ℕ := ∑ w ∈ range (2 ^ L), blockWeight L w

/-- `Z_L`: the number of words `w < 2^L` that end with equal costs (`Δ = 0`). -/
def balancedCount (L : ℕ) : ℕ := ∑ w ∈ range (2 ^ L), balanced (carryState L w)

/-- Transition count `Z_{L+1} + Z_L = 2^L`. -/
theorem balancedCount_succ (L : ℕ) : balancedCount (L + 1) + balancedCount L = 2 ^ L := by
  have hsplit : balancedCount (L + 1) = ∑ w ∈ range (2 ^ L), unbalanced (carryState L w) := by
    rw [balancedCount, pow_succ', sum_range_two_mul]
    exact sum_congr rfl fun w _ => pair_balanced L w
  have hone : ∀ w ∈ range (2 ^ L), unbalanced (carryState L w) + balanced (carryState L w) = 1 :=
    fun w _ => by unfold unbalanced balanced; split_ifs <;> rfl
  rw [hsplit, balancedCount, ← sum_add_distrib, sum_congr rfl hone]
  simp

/-- Block-weight recurrence `S_{L+1} = 2 S_L + Z_{L+1}`. -/
theorem blockWeightSum_succ (L : ℕ) :
    blockWeightSum (L + 1) = 2 * blockWeightSum L + balancedCount (L + 1) := by
  simp only [blockWeightSum, balancedCount, pow_succ', sum_range_two_mul, mul_sum,
    ← sum_add_distrib]
  exact sum_congr rfl fun w _ => by rw [pair_blockWeight, pair_balanced]

/-- `3 Z_L = 2^L + 2 (-1)^L`. -/
theorem three_mul_balancedCount (L : ℕ) :
    3 * (balancedCount L : ℤ) = 2 ^ L + 2 * (-1) ^ L := by
  induction L with
  | zero => rw [show balancedCount 0 = 1 by decide]; norm_num
  | succ L ih =>
    have hc : (balancedCount (L + 1) : ℤ) + balancedCount L = 2 ^ L := mod_cast balancedCount_succ L
    linear_combination 3 * hc - ih

/-- **Exact integer form of the carry-coupled floor (`GF-51`, Theorem C4.3):**
`9 ∑_{w < 2^L} h_L(w) = 3 L 2^L - 2^{L+1} + 2 (-1)^L`. -/
theorem nine_mul_blockWeightSum (L : ℕ) :
    9 * (blockWeightSum L : ℤ) = 3 * L * 2 ^ L - 2 ^ (L + 1) + 2 * (-1) ^ L := by
  induction L with
  | zero => rw [show blockWeightSum 0 = 0 by decide]; norm_num
  | succ L ih =>
    rw [blockWeightSum_succ]; push_cast
    linear_combination 2 * ih + 3 * three_mul_balancedCount (L + 1)

/-- The carry-coupled floor `m₁^{(2^L)} = 1/3 - (2 + (-1/2)^{L-1}) / (9L)`. -/
def carryFloor (L : ℕ) : ℚ := 1 / 3 - (2 + (-1 / 2 : ℚ) ^ (L - 1)) / (9 * L)

theorem blockWeightSum_eq_carryFloor {L : ℕ} (hL : 1 ≤ L) :
    (blockWeightSum L : ℚ) = L * 2 ^ L * carryFloor L := by
  obtain ⟨K, rfl⟩ : ∃ K, L = K + 1 := ⟨L - 1, by omega⟩
  have h9 : 9 * (blockWeightSum (K + 1) : ℚ) =
      3 * ((K : ℚ) + 1) * 2 ^ (K + 1) - 2 ^ (K + 1 + 1) + 2 * (-1) ^ (K + 1) :=
    mod_cast nine_mul_blockWeightSum (K + 1)
  have hq : (-1 : ℚ) ^ K = (-1 / 2 : ℚ) ^ K * 2 ^ K := by rw [← mul_pow]; norm_num
  rw [carryFloor, Nat.add_sub_cancel]
  generalize (-1 / 2 : ℚ) ^ K = q at hq ⊢
  rw [pow_succ (-1 : ℚ), hq] at h9
  have hK : (K : ℚ) + 1 ≠ 0 := by positivity
  push_cast
  rw [mul_sub, show ((K : ℚ) + 1) * 2 ^ (K + 1) * ((2 + q) / (9 * ((K : ℚ) + 1))) =
    2 ^ (K + 1) * (2 + q) / 9 by field_simp]
  linear_combination (1 / 9 : ℚ) * h9

/-- **The average block weight is the floor:** `(∑_{w < 2^L} h_L(w)) / (L 2^L) = m₁^{(2^L)}`. -/
theorem blockWeight_average {L : ℕ} (hL : 1 ≤ L) :
    (blockWeightSum L : ℚ) / (L * 2 ^ L) = carryFloor L := by
  have hL' : (L : ℚ) ≠ 0 := by exact_mod_cast (by omega : L ≠ 0)
  rw [blockWeightSum_eq_carryFloor hL]
  field_simp

theorem carryFloor_values :
    carryFloor 1 = 0 ∧ carryFloor 2 = 1 / 4 ∧ carryFloor 3 = 1 / 4 ∧ carryFloor 4 = 9 / 32 ∧
      carryFloor 5 = 23 / 80 ∧ carryFloor 6 = 19 / 64 ∧ carryFloor 7 = 135 / 448 ∧
        carryFloor 8 = 313 / 1024 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num [carryFloor]

theorem blockWeightSum_eight : blockWeightSum 8 = 626 := by
  have h : 9 * (blockWeightSum 8 : ℤ) = 5634 := by rw [nine_mul_blockWeightSum]; norm_num
  omega

/-! ### The carry lemma -/

/-- A signed binary representation of `x`: digits `s n ∈ {-1, 0, 1}` with
`x = ∑_{n ≥ 1} s n 2^{-n}`. -/
def SignedRep (s : ℕ → ℤ) (x : ℝ) : Prop :=
  (∀ n, |s n| ≤ 1) ∧ HasSum (fun n => (s (n + 1) : ℝ) / 2 ^ (n + 1)) x

/-- `x` is not a dyadic rational. -/
def NonDyadic (x : ℝ) : Prop := ∀ (n : ℕ) (m : ℤ), (2 : ℝ) ^ n * x ≠ m

/-- The integer prefix `P_n = ∑_{i=1}^{n} s_i 2^{n-i}`. -/
def signedPrefix (s : ℕ → ℤ) : ℕ → ℤ
  | 0 => 0
  | n + 1 => 2 * signedPrefix s n + s (n + 1)

/-- The carry `c_n = P_n - ⌊2^n x⌋`. -/
noncomputable def carry (s : ℕ → ℤ) (x : ℝ) (n : ℕ) : ℤ := signedPrefix s n - ⌊(2 : ℝ) ^ n * x⌋

/-- The binary digit `β_{n+1} = ⌊2^{n+1} x⌋ - 2 ⌊2^n x⌋`. -/
noncomputable def binDigit (x : ℝ) (n : ℕ) : ℤ := ⌊(2 : ℝ) ^ (n + 1) * x⌋ - 2 * ⌊(2 : ℝ) ^ n * x⌋

theorem signedPrefix_cast (s : ℕ → ℤ) (n : ℕ) :
    (signedPrefix s n : ℝ) = 2 ^ n * ∑ i ∈ range n, (s (i + 1) : ℝ) / 2 ^ (i + 1) := by
  induction n with
  | zero => simp [signedPrefix]
  | succ n ih => rw [signedPrefix, sum_range_succ]; push_cast; rw [ih]; field_simp; ring

/-- `2^n x = P_n + T` with a tail `|T| ≤ 1`. -/
theorem pow_mul_eq_signedPrefix_add {s : ℕ → ℤ} {x : ℝ} (hs : SignedRep s x) (n : ℕ) :
    ∃ T : ℝ, |T| ≤ 1 ∧ (2 : ℝ) ^ n * x = signedPrefix s n + T := by
  have htail : HasSum (fun k => (s (k + n + 1) : ℝ) / 2 ^ (k + n + 1))
      (x - ∑ i ∈ range n, (s (i + 1) : ℝ) / 2 ^ (i + 1)) := (hasSum_nat_add_iff' n).mpr hs.2
  have hscaled := htail.mul_left ((2 : ℝ) ^ n)
  have hgeom : HasSum (fun k : ℕ => (1 : ℝ) / 2 ^ (k + 1)) 1 := by
    convert hasSum_geometric_two' 1 using 1; funext k; rw [pow_succ]; ring
  have hbound : ∀ k, |(2 : ℝ) ^ n * ((s (k + n + 1) : ℝ) / 2 ^ (k + n + 1))| ≤ 1 / 2 ^ (k + 1) := by
    intro k
    have h1 : |(s (k + n + 1) : ℝ)| ≤ 1 := by exact_mod_cast hs.1 (k + n + 1)
    have hpos : (0 : ℝ) < 2 ^ (k + 1) := by positivity
    rw [show (2 : ℝ) ^ n * ((s (k + n + 1) : ℝ) / 2 ^ (k + n + 1)) =
        (s (k + n + 1) : ℝ) / 2 ^ (k + 1) by
      rw [show k + n + 1 = n + (k + 1) by ring, pow_add]; field_simp, abs_div, abs_of_pos hpos]
    exact div_le_div_of_nonneg_right h1 hpos.le
  refine ⟨2 ^ n * (x - ∑ i ∈ range n, (s (i + 1) : ℝ) / 2 ^ (i + 1)), abs_le.mpr ⟨?_, ?_⟩, ?_⟩
  · have := hasSum_le (fun k => (neg_le_abs _).trans (hbound k)) hscaled.neg hgeom
    linarith
  · exact hasSum_le (fun k => (le_abs_self _).trans (hbound k)) hscaled hgeom
  · rw [signedPrefix_cast]; ring

/-- **Carry lemma (Theorem C4.3(a)):** for non-dyadic `x`, every signed binary representation has
carries `P_n - ⌊2^n x⌋ ∈ {0, 1}`. -/
theorem carry_mem {s : ℕ → ℤ} {x : ℝ} (hs : SignedRep s x) (hnd : NonDyadic x) (n : ℕ) :
    0 ≤ carry s x n ∧ carry s x n ≤ 1 := by
  obtain ⟨T, hT, hx⟩ := pow_mul_eq_signedPrefix_add hs n
  obtain ⟨hT1, hT2⟩ := abs_le.mp hT
  have hne : (2 : ℝ) ^ n * x ≠ ((signedPrefix s n + 1 : ℤ) : ℝ) := hnd n _
  push_cast at hne
  have hlt : (2 : ℝ) ^ n * x < signedPrefix s n + 1 := lt_of_le_of_ne (by linarith) hne
  have h1 : ⌊(2 : ℝ) ^ n * x⌋ < signedPrefix s n + 1 := Int.floor_lt.mpr (by push_cast; exact hlt)
  have h2 : signedPrefix s n - 1 ≤ ⌊(2 : ℝ) ^ n * x⌋ := Int.le_floor.mpr (by push_cast; linarith)
  unfold carry
  omega

/-- **Two-state carry transition:** `s_{n+1} = β_{n+1} + c_{n+1} - 2 c_n`. -/
theorem signed_digit_eq (s : ℕ → ℤ) (x : ℝ) (n : ℕ) :
    s (n + 1) = binDigit x n + carry s x (n + 1) - 2 * carry s x n := by
  simp only [binDigit, carry, signedPrefix]
  ring

/-! ### Block lower bound -/

/-- The cost of carry `e ∈ {0, 1}` in the pair `v`. -/
def selectCost (e : ℤ) (v : ℕ × ℕ) : ℕ := if e = 0 then v.1 else v.2

private theorem carryStep_select_le (v : ℕ × ℕ) (hv1 : v.1 ≤ v.2 + 1) (hv2 : v.2 ≤ v.1 + 1)
    {β : ℕ} (hβ : β ≤ 1) {e e' : ℤ} (he : 0 ≤ e ∧ e ≤ 1) (he' : 0 ≤ e' ∧ e' ≤ 1) :
    (selectCost e' (carryStep β v) : ℤ) ≤ selectCost e v + |(β : ℤ) + e' - 2 * e| := by
  obtain ⟨a, b⟩ := v
  dsimp only at hv1 hv2
  unfold selectCost carryStep; rw [abs_eq_max_neg]; split_ifs <;> push_cast <;> omega

/-- **Automaton lower bound:** every carry path `e ∈ {0, 1}` through the block whose top `k` bits
are `G k` costs at least `h_L(G L)`. -/
theorem blockWeight_le_pathCost (G : ℕ → ℕ) (hG : ∀ k, G (k + 1) / 2 = G k) (e : ℕ → ℤ)
    (he : ∀ k, 0 ≤ e k ∧ e k ≤ 1) (L : ℕ) :
    (blockWeight L (G L) : ℤ) ≤
      ∑ i ∈ range L, |((G (i + 1) % 2 : ℕ) : ℤ) + e (i + 1) - 2 * e i| := by
  have hsel : ∀ k, (selectCost (e k) (carryState k (G k)) : ℤ) ≤
      ∑ i ∈ range k, |((G (i + 1) % 2 : ℕ) : ℤ) + e (i + 1) - 2 * e i| := by
    intro k
    induction k with
    | zero => simp [selectCost, carryState]
    | succ k ih =>
      have hstate : carryState (k + 1) (G (k + 1)) =
          carryStep (G (k + 1) % 2) (carryState k (G k)) := by rw [carryState, hG]
      rw [sum_range_succ, hstate]
      have := carryStep_select_le (carryState k (G k)) (carryState_close k (G k)).1
        (carryState_close k (G k)).2 (β := G (k + 1) % 2) (by omega) (he k) (he (k + 1))
      linarith
  refine le_trans ?_ (hsel L)
  unfold blockWeight selectCost; split_ifs <;> push_cast <;> omega

/-- The top `k` bits of the binary block that starts after position `a`. -/
noncomputable def blockPrefix (x : ℝ) (a k : ℕ) : ℕ :=
  ⌊(2 : ℝ) ^ k * Int.fract ((2 : ℝ) ^ a * x)⌋₊

theorem blockPrefix_div_two (x : ℝ) (a k : ℕ) : blockPrefix x a (k + 1) / 2 = blockPrefix x a k := by
  unfold blockPrefix; rw [← Nat.floor_div_natCast]; congr 1; push_cast; ring

theorem blockPrefix_cast (x : ℝ) (a k : ℕ) :
    (blockPrefix x a k : ℤ) = ⌊(2 : ℝ) ^ (a + k) * x⌋ - 2 ^ k * ⌊(2 : ℝ) ^ a * x⌋ := by
  unfold blockPrefix
  rw [Int.natCast_floor_eq_floor (mul_nonneg (by positivity) (Int.fract_nonneg _)), show (2 : ℝ) ^ k * Int.fract ((2 : ℝ) ^ a * x) =
      (2 : ℝ) ^ (a + k) * x - ((2 ^ k * ⌊(2 : ℝ) ^ a * x⌋ : ℤ) : ℝ) by
    rw [Int.fract, pow_add]; push_cast; ring]
  rw [Int.floor_sub_intCast]

theorem blockPrefix_wordAt (x : ℝ) (L r : ℕ) : blockPrefix x (L * r) L = wordAt (2 ^ L) 1 x r := by
  unfold blockPrefix wordAt shift; push_cast; rw [pow_one, ← pow_mul]

theorem binDigit_blockPrefix (x : ℝ) (a k : ℕ) :
    binDigit x (a + k) = ((blockPrefix x a (k + 1) % 2 : ℕ) : ℤ) := by
  have h1 := blockPrefix_div_two x a k
  have hmod : ((blockPrefix x a (k + 1) % 2 : ℕ) : ℤ) =
      blockPrefix x a (k + 1) - 2 * blockPrefix x a k := by omega
  rw [hmod, blockPrefix_cast, blockPrefix_cast, ← add_assoc, binDigit]
  ring

/-- **Single-block bound:** the signed digits of one base-`2^L` block weigh at least `h_L` of the
block's digit. -/
theorem blockWeight_wordAt_le {s : ℕ → ℤ} {x : ℝ} (hs : SignedRep s x) (hnd : NonDyadic x)
    (L r : ℕ) :
    (blockWeight L (wordAt (2 ^ L) 1 x r) : ℤ) ≤ ∑ k ∈ range L, |s (L * r + k + 1)| := by
  rw [← blockPrefix_wordAt]
  refine (blockWeight_le_pathCost (blockPrefix x (L * r)) (blockPrefix_div_two x (L * r))
    (fun k => carry s x (L * r + k)) (fun k => carry_mem hs hnd _) L).trans
    (le_of_eq (sum_congr rfl fun k _ => ?_))
  rw [signed_digit_eq s x (L * r + k), binDigit_blockPrefix]
  rfl

/-- **Block lower bound (Theorem C4.3(d)):**
`∑_{r < M} h_L(d_r) ≤ ∑_{n < LM} |s_{n+1}|`, where `d_r` are the base-`2^L` digits of `x`. -/
theorem sum_blockWeight_le {s : ℕ → ℤ} {x : ℝ} (hs : SignedRep s x) (hnd : NonDyadic x)
    (L M : ℕ) :
    ∑ r ∈ range M, (blockWeight L (wordAt (2 ^ L) 1 x r) : ℤ) ≤
      ∑ n ∈ range (L * M), |s (n + 1)| := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [sum_range_succ, mul_add, mul_one, sum_range_add]
    exact add_le_add ih (blockWeight_wordAt_le hs hnd L M)

/-! ### Simple nonnormality in base `2^L` -/

/-- Simple normality in base `2^L` makes the average block weight tend to `L m₁^{(2^L)}`. -/
theorem tendsto_blockWeight_average {x : ℝ} {L : ℕ} (hL : 1 ≤ L)
    (hON : OrderNormal (2 ^ L) 1 x) :
    Tendsto (fun M : ℕ => (∑ r ∈ range M, (blockWeight L (wordAt (2 ^ L) 1 x r) : ℝ)) / M)
      atTop (𝓝 ((L : ℝ) * carryFloor L)) := by
  have hb : 1 ≤ 2 ^ L := Nat.one_le_two_pow
  have hfib : ∀ M, ∑ r ∈ range M, (blockWeight L (wordAt (2 ^ L) 1 x r) : ℝ) =
      ∑ v ∈ range (2 ^ L), (blockWeight L v : ℝ) * wordCount (2 ^ L) 1 x v M := by
    intro M
    rw [← sum_fiberwise_of_maps_to (s := range M) (t := range (2 ^ L))
      (g := fun r => wordAt (2 ^ L) 1 x r)
      (fun r _ => mem_range.mpr (by simpa using wordAt_lt hb 1 x r))]
    refine sum_congr rfl fun v _ => ?_
    rw [sum_congr rfl (fun r hr => by rw [(mem_filter.mp hr).2]), sum_const, nsmul_eq_mul,
      mul_comm]
    rfl
  have hlim : Tendsto (fun M : ℕ => ∑ v ∈ range (2 ^ L),
      (blockWeight L v : ℝ) * wordFreq (2 ^ L) 1 x v M) atTop
      (𝓝 (∑ v ∈ range (2 ^ L), (blockWeight L v : ℝ) * (1 / ((2 ^ L : ℕ) : ℝ) ^ 1))) :=
    tendsto_finsetSum _ fun v hv => (hON v (by simpa using mem_range.mp hv)).const_mul _
  have hval : ∑ v ∈ range (2 ^ L), (blockWeight L v : ℝ) * (1 / ((2 ^ L : ℕ) : ℝ) ^ 1) =
      (L : ℝ) * (carryFloor L : ℝ) := by
    have hS := congrArg (fun q : ℚ => (q : ℝ)) (blockWeightSum_eq_carryFloor hL)
    push_cast [blockWeightSum] at hS
    rw [← sum_mul, hS]; push_cast; field_simp
  rw [hval] at hlim
  refine hlim.congr fun M => ?_
  rw [hfib, sum_div]
  exact sum_congr rfl fun v _ => by unfold wordFreq; ring

/-- Dyadic rationals are not simply normal in base `2^L` (`L ≥ 1`). -/
theorem not_orderNormal_of_dyadic {x : ℝ} {L : ℕ} (hL : 1 ≤ L) (hx : ¬ NonDyadic x) :
    ¬ OrderNormal (2 ^ L) 1 x := by
  intro hON
  simp only [NonDyadic, not_forall, not_not] at hx
  obtain ⟨n, m, hnm⟩ := hx
  have hzero : ∀ r, n ≤ r → wordAt (2 ^ L) 1 x r = 0 := by
    intro r hr
    obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le (le_trans hr (Nat.le_mul_of_pos_left r hL))
    have hint : ((2 ^ L : ℕ) : ℝ) ^ r * x = ((2 ^ k * m : ℤ) : ℝ) := by
      push_cast
      rw [← pow_mul, hk, pow_add, mul_comm ((2 : ℝ) ^ n), mul_assoc, hnm]
    unfold wordAt shift
    rw [hint, Int.fract_intCast, mul_zero, Nat.floor_zero]
  have hcount : ∀ N, wordCount (2 ^ L) 1 x 1 N ≤ n := fun N => by
    unfold wordCount
    refine (card_le_card fun r hr => ?_).trans (card_range n).le
    simp only [mem_filter, mem_range] at hr ⊢
    by_contra hrn
    have h0 := hzero r (by omega)
    unfold wordAt at h0
    omega
  have hle : ∀ N, wordFreq (2 ^ L) 1 x 1 N ≤ (n : ℝ) / N := fun N =>
    div_le_div_of_nonneg_right (by exact_mod_cast hcount N) (Nat.cast_nonneg _)
  have h0 := le_of_tendsto_of_tendsto' (hON 1 (by rw [pow_one]; exact Nat.one_lt_two_pow (by omega)))
    (tendsto_const_div_atTop_nhds_zero_nat _) hle
  have hpos : (0 : ℝ) < 1 / ((2 ^ L : ℕ) : ℝ) ^ 1 := by positivity
  linarith

theorem not_orderNormal_of_nonDyadic_light {x : ℝ} {L : ℕ} (hL : 1 ≤ L) (hnd : NonDyadic x)
    {δ : ℝ} (hδ : 0 < δ)
    (hlight : ∃ᶠ N in atTop, ∃ s, SignedRep s x ∧
      ∑ n ∈ range N, |(s (n + 1) : ℝ)| ≤ ((carryFloor L : ℝ) - δ) * N) :
    ¬ OrderNormal (2 ^ L) 1 x := by
  intro hON
  set m : ℝ := (carryFloor L : ℝ)
  set A : ℕ → ℝ := fun M => ∑ r ∈ range M, (blockWeight L (wordAt (2 ^ L) 1 x r) : ℝ)
  have hLpos : (0 : ℝ) < L := by exact_mod_cast hL
  have hev : ∀ᶠ M in atTop, (L : ℝ) * (m - δ / 2) < A M / M :=
    (tendsto_blockWeight_average hL hON).eventually (lt_mem_nhds (by nlinarith))
  obtain ⟨M0, hM0⟩ := eventually_atTop.mp hev
  obtain ⟨M1, hM1⟩ := exists_nat_gt (2 * m / δ)
  obtain ⟨N, hN, s, hs, hw⟩ := hlight.forall_exists_of_atTop (L * (max M0 M1 + 1))
  have hMge : max M0 M1 + 1 ≤ N / L :=
    (Nat.le_div_iff_mul_le (by omega)).mpr (by rw [mul_comm]; exact hN)
  have hLM : L * (N / L) ≤ N := Nat.mul_div_le N L
  have hNlt : N < L * (N / L + 1) := Nat.lt_mul_div_succ N (by omega)
  have hblk : A (N / L) ≤ ∑ n ∈ range N, |(s (n + 1) : ℝ)| := by
    refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg (range_mono hLM) fun _ _ _ => abs_nonneg _)
    simp only [A]; exact_mod_cast sum_blockWeight_le hs hnd L (N / L)
  have hA := (lt_div_iff₀ (by exact_mod_cast (by omega : 0 < N / L))).mp (hM0 (N / L) (by omega))
  have hNpos : (0 : ℝ) < N := by have := Nat.div_le_self N L; exact_mod_cast (by omega : 0 < N)
  have hm : 0 ≤ m - δ :=
    nonneg_of_mul_nonneg_left (le_trans (sum_nonneg fun _ _ => abs_nonneg _) hw) hNpos
  have hNle : (N : ℝ) ≤ L * ((N / L : ℕ) + 1) := by exact_mod_cast hNlt.le
  have hM1' : (M1 : ℝ) ≤ (N / L : ℕ) := by exact_mod_cast (by omega : M1 ≤ N / L)
  have hchain : (L : ℝ) * (m - δ / 2) * (N / L : ℕ) < (m - δ) * (L * ((N / L : ℕ) + 1)) :=
    calc (L : ℝ) * (m - δ / 2) * (N / L : ℕ) < A (N / L) := hA
      _ ≤ (m - δ) * N := by linarith
      _ ≤ (m - δ) * (L * ((N / L : ℕ) + 1)) := mul_le_mul_of_nonneg_left hNle hm
  have h2 : 2 * m < (N / L : ℕ) * δ := (div_lt_iff₀ hδ).mp (lt_of_lt_of_le hM1 hM1')
  have h3 : (L : ℝ) * (2 * m) < L * ((N / L : ℕ) * δ) := mul_lt_mul_of_pos_left h2 hLpos
  have h4 : 0 < (L : ℝ) * δ := mul_pos hLpos hδ
  nlinarith

/-- **Base-`2^L` simple-nonnormality criterion (`GF-51`, Theorem C4.3(d)):** if for infinitely
many `N` some signed binary representation of `x` has weight at most
`(m₁^{(2^L)} - δ) N` on its first `N` digits, then `x` is not simply normal in base `2^L`. -/
theorem not_orderNormal_of_light {x : ℝ} {L : ℕ} (hL : 1 ≤ L) {δ : ℝ} (hδ : 0 < δ)
    (hlight : ∃ᶠ N in atTop, ∃ s, SignedRep s x ∧
      ∑ n ∈ range N, |(s (n + 1) : ℝ)| ≤ ((carryFloor L : ℝ) - δ) * N) :
    ¬ OrderNormal (2 ^ L) 1 x := by
  by_cases hnd : NonDyadic x
  · exact not_orderNormal_of_nonDyadic_light hL hnd hδ hlight
  · exact not_orderNormal_of_dyadic hL hnd

end CarryFloor

/-! ## Priority #5: Track C, the reciprocal Stoneham coefficient theorem -/

section ReciprocalStoneham

/-- `d_j = 1 + c + ⋯ + c^{j-1} = (c^j - 1)/(c - 1)`. -/
def stonehamLag (c j : ℕ) : ℕ := ∑ i ∈ range j, c ^ i

theorem stonehamLag_succ (c j : ℕ) : stonehamLag c (j + 1) = stonehamLag c j + c ^ j :=
  sum_range_succ _ _

theorem stonehamLag_zero (c : ℕ) : stonehamLag c 0 = 0 := by simp [stonehamLag]

theorem stonehamLag_one (c : ℕ) : stonehamLag c 1 = 1 := by simp [stonehamLag]

theorem stonehamLag_mul (c j : ℕ) : ((c : ℤ) - 1) * stonehamLag c j = (c : ℤ) ^ j - 1 := by
  induction j with
  | zero => simp [stonehamLag]
  | succ j ih => rw [stonehamLag_succ]; push_cast; rw [mul_add, ih]; ring

theorem one_le_stonehamLag_succ (c j : ℕ) : 1 ≤ stonehamLag c (j + 1) := by
  rw [stonehamLag, sum_range_succ', pow_zero]; omega

theorem le_stonehamLag {c : ℕ} (hc : 1 ≤ c) (j : ℕ) : j ≤ stonehamLag c j := by
  induction j with
  | zero => simp [stonehamLag]
  | succ j ih => rw [stonehamLag_succ]; have := Nat.one_le_pow j c hc; omega

/-- `d_j - j ≥ c - 1` for `j ≥ 2`. -/
theorem stonehamLag_sub_ge {c : ℕ} (hc : 2 ≤ c) {j : ℕ} (hj : 2 ≤ j) : c - 1 + j ≤ stonehamLag c j := by
  induction j, hj using Nat.le_induction with
  | base => simp [stonehamLag, sum_range_succ]; omega
  | succ j _ ih => rw [stonehamLag_succ]; have := Nat.one_le_pow j c (by omega); omega

/-- The integers `h_n = c^n g_n`: `h_0 = 1` and
`h_n = -∑_{j ≥ 1, d_j ≤ n} c^{d_j - j} h_{n - d_j}`. -/
def recipCoeff (c : ℕ) : ℕ → ℤ
  | 0 => 1
  | n + 1 => -∑ j ∈ range (n + 1),
      if stonehamLag c (j + 1) ≤ n + 1 then
        (c : ℤ) ^ (stonehamLag c (j + 1) - (j + 1)) * recipCoeff c (n + 1 - stonehamLag c (j + 1))
      else 0
termination_by n => n
decreasing_by
  have := one_le_stonehamLag_succ c j
  omega

theorem recipCoeff_zero (c : ℕ) : recipCoeff c 0 = 1 := by rw [recipCoeff]

theorem recipCoeff_succ (c n : ℕ) :
    recipCoeff c (n + 1) = -∑ j ∈ range (n + 1),
      if stonehamLag c (j + 1) ≤ n + 1 then
        (c : ℤ) ^ (stonehamLag c (j + 1) - (j + 1)) * recipCoeff c (n + 1 - stonehamLag c (j + 1))
      else 0 := by
  rw [recipCoeff]

/-- **Reciprocal Stoneham congruence (Theorem C3.1):** `h_n ≡ (-1)^n (mod c)` for every `c ≥ 2`. -/
theorem recipCoeff_modEq {c : ℕ} (hc : 2 ≤ c) (n : ℕ) : recipCoeff c n ≡ (-1) ^ n [ZMOD c] := by
  induction n with
  | zero => simp [recipCoeff_zero]
  | succ n ih =>
    rw [recipCoeff_succ, sum_range_succ']
    have h0 : (if stonehamLag c (0 + 1) ≤ n + 1 then
        (c : ℤ) ^ (stonehamLag c (0 + 1) - (0 + 1)) * recipCoeff c (n + 1 - stonehamLag c (0 + 1))
        else 0) = recipCoeff c n := by simp [stonehamLag_one]
    rw [h0]
    have hdvd : (c : ℤ) ∣ ∑ j ∈ range n, (if stonehamLag c (j + 1 + 1) ≤ n + 1 then
        (c : ℤ) ^ (stonehamLag c (j + 1 + 1) - (j + 1 + 1)) *
          recipCoeff c (n + 1 - stonehamLag c (j + 1 + 1)) else 0) := by
      refine dvd_sum fun j _ => ?_
      split_ifs
      · refine Dvd.dvd.mul_right (dvd_pow_self _ ?_) _
        have := stonehamLag_sub_ge hc (j := j + 1 + 1) (by omega)
        omega
      · exact dvd_zero _
    obtain ⟨k, hk⟩ := hdvd
    rw [hk]
    have hstep : -((c : ℤ) * k + recipCoeff c n) ≡ -recipCoeff c n [ZMOD c] :=
      Int.modEq_iff_dvd.mpr ⟨k, by ring⟩
    exact hstep.trans (by rw [pow_succ, mul_neg_one]; exact ih.neg)

private theorem isCoprime_of_modEq {a : ℤ} {c : ℕ} {n : ℕ} (h : a ≡ (-1) ^ n [ZMOD c]) :
    IsCoprime a (c : ℤ) := by
  obtain ⟨k, hk⟩ := h.symm.dvd
  refine ⟨(-1) ^ n, -((-1) ^ n * k), ?_⟩
  have h2 : ((-1 : ℤ) ^ n) ^ 2 = 1 := by rw [← pow_mul, mul_comm, pow_mul]; simp
  linear_combination (-1 : ℤ) ^ n * hk + h2

private theorem den_div_pow {a : ℤ} {c : ℕ} (hc : 1 ≤ c) (h : IsCoprime a (c : ℤ)) (n : ℕ) :
    ((a : ℚ) / (c : ℚ) ^ n).den = c ^ n := by
  have hcop : IsCoprime a ((c : ℤ) ^ n) := h.pow_right
  have := Rat.den_div_eq_of_coprime (a := a) (b := (c : ℤ) ^ n) (by positivity)
    (by have := Int.isCoprime_iff_gcd_eq_one.mp hcop; exact this)
  push_cast at this
  exact_mod_cast this

private theorem padicValRat_div_pow {a : ℤ} (p : ℕ) [hp : Fact p.Prime] (h : IsCoprime a (p : ℤ))
    (n : ℕ) : padicValRat p ((a : ℚ) / (p : ℚ) ^ n) = -(n : ℤ) := by
  have hndvd : ¬ (p : ℤ) ∣ a := fun hd => by
    have hu := isCoprime_self.mp (h.of_isCoprime_of_dvd_left hd)
    rcases Int.isUnit_iff.mp hu with h1 | h1 <;> have := hp.out.two_le <;> omega
  have ha : (a : ℚ) ≠ 0 := by
    intro h0; apply hndvd; rw [Int.cast_eq_zero.mp h0]; exact dvd_zero _
  have hp0 : (p : ℚ) ≠ 0 := by exact_mod_cast hp.out.ne_zero
  rw [padicValRat.div ha (pow_ne_zero _ hp0), padicValRat.pow, padicValRat.self hp.out.one_lt,
    padicValRat.of_int, padicValInt.eq_zero_of_not_dvd hndvd]
  simp

theorem recipCoeff_isCoprime {c : ℕ} (hc : 2 ≤ c) (n : ℕ) : IsCoprime (recipCoeff c n) (c : ℤ) :=
  isCoprime_of_modEq (recipCoeff_modEq hc n)

/-- The coefficients `g_n = h_n / c^n` of `G = 1/A`. -/
def recipG (c n : ℕ) : ℚ := (recipCoeff c n : ℚ) / (c : ℚ) ^ n

/-- **Exact denominator (Theorem C3.1):** the reduced denominator of `g_n` is `c^n`. -/
theorem recipG_den {c : ℕ} (hc : 2 ≤ c) (n : ℕ) : (recipG c n).den = c ^ n :=
  den_div_pow (by omega) (recipCoeff_isCoprime hc n) n

/-- **Exact `p`-adic valuation:** `v_p(g_n) = -n` for every prime `p`. -/
theorem padicValRat_recipG (p : ℕ) [hp : Fact p.Prime] (n : ℕ) :
    padicValRat p (recipG p n) = -(n : ℤ) :=
  padicValRat_div_pow p (recipCoeff_isCoprime hp.out.two_le n) n

theorem recipG_zero (c : ℕ) : recipG c 0 = 1 := by simp [recipG, recipCoeff_zero]

/-- The recursion of `g`: `g_n = -∑_{j ≥ 1, d_j ≤ n} c^{-j} g_{n - d_j}`. -/
theorem recipG_succ {c : ℕ} (hc : 1 ≤ c) (n : ℕ) :
    recipG c (n + 1) = -∑ j ∈ range (n + 1),
      if stonehamLag c (j + 1) ≤ n + 1 then
        ((c : ℚ) ^ (j + 1))⁻¹ * recipG c (n + 1 - stonehamLag c (j + 1))
      else 0 := by
  have hc0 : (c : ℚ) ≠ 0 := by exact_mod_cast (by omega : c ≠ 0)
  unfold recipG
  rw [recipCoeff_succ]; push_cast; rw [neg_div, sum_div]
  refine congrArg _ (sum_congr rfl fun j _ => ?_)
  split_ifs with hd
  · have hj := le_stonehamLag hc (j + 1)
    rw [show (c : ℚ) ^ (n + 1) = (c : ℚ) ^ (stonehamLag c (j + 1) - (j + 1)) * (c : ℚ) ^ (j + 1) *
        (c : ℚ) ^ (n + 1 - stonehamLag c (j + 1)) by rw [← pow_add, ← pow_add]; congr 1; omega]
    field_simp
  · simp

/-- The coefficient of `u^k` in `A(u) = ∑_{j ≥ 0} c^{-j} u^{d_j}`. -/
def stonehamACoeff (c k : ℕ) : ℚ :=
  ∑ j ∈ range (k + 1), if stonehamLag c j = k then ((c : ℚ) ^ j)⁻¹ else 0

/-- **Reciprocal Stoneham series:** `A(u) G(u) = 1` coefficientwise, where `G(u) = ∑ g_n u^n`. -/
theorem stonehamA_mul_G {c : ℕ} (hc : 1 ≤ c) (n : ℕ) :
    ∑ k ∈ range (n + 1), stonehamACoeff c k * recipG c (n - k) = if n = 0 then 1 else 0 := by
  simp only [stonehamACoeff, sum_mul]
  rw [sum_comm' (t' := range (n + 1)) (s' := fun j => Icc j n) (fun k j => by
    simp only [mem_range, mem_Icc]; omega)]
  simp only [ite_mul, zero_mul, sum_ite_eq, mem_Icc, le_stonehamLag hc, true_and]
  cases n with
  | zero => simp [stonehamLag, recipG_zero]
  | succ m =>
    rw [sum_range_succ']
    simp only [stonehamLag_zero, Nat.sub_zero, pow_zero, inv_one, one_mul, zero_le, ↓reduceIte]
    rw [recipG_succ hc m]
    simp

private theorem sum_inv_pow_le {c : ℕ} (hc : 2 ≤ c) (N : ℕ) :
    ∑ j ∈ range N, ((c : ℚ) ^ (j + 1))⁻¹ ≤ 1 / ((c : ℚ) - 1) := by
  have hc1 : (1 : ℚ) < c := by exact_mod_cast (by omega : 1 < c)
  have hsum : ∀ N, ∑ j ∈ range N, ((c : ℚ) ^ (j + 1))⁻¹ = (1 - ((c : ℚ) ^ N)⁻¹) / ((c : ℚ) - 1) := by
    intro N
    induction N with
    | zero => simp
    | succ N ih =>
      have : (c : ℚ) - 1 ≠ 0 := by linarith
      have : (c : ℚ) ≠ 0 := by linarith
      rw [sum_range_succ, ih]; field_simp; ring
  have : 0 < ((c : ℚ) ^ N)⁻¹ := by positivity
  rw [hsum, div_le_div_iff_of_pos_right (by linarith)]
  linarith

private theorem sum_shift_le (f : ℕ → ℚ) (hf : ∀ m, 0 ≤ f m) {d : ℕ} (N : ℕ) :
    ∑ n ∈ range N, (if d ≤ n + 1 then f (n + 1 - d) else 0) ≤ ∑ m ∈ range (N + 1), f m := by
  rw [← sum_filter, ← sum_image (f := f) (g := fun n => n + 1 - d) (fun a ha b hb hab => by
    simp only [mem_coe, mem_filter, mem_range] at ha hb
    dsimp only at hab
    omega)]
  refine sum_le_sum_of_subset_of_nonneg (fun m hm => ?_) (fun m _ _ => hf m)
  simp only [mem_image, mem_filter, mem_range] at hm ⊢
  omega

/-- **Elementary `ℓ¹` bound (Theorem C3.3):** `∑_{n ≤ N} |g_n| ≤ (c - 1)/(c - 2)` for `c ≥ 3`. -/
theorem sum_abs_recipG_le {c : ℕ} (hc : 3 ≤ c) (N : ℕ) :
    ∑ n ∈ range (N + 1), |recipG c n| ≤ ((c : ℚ) - 1) / ((c : ℚ) - 2) := by
  set S := ∑ n ∈ range (N + 1), |recipG c n|
  have hcq : (3 : ℚ) ≤ c := by exact_mod_cast hc
  have hS0 : 0 ≤ S := sum_nonneg fun _ _ => abs_nonneg _
  have hmain : S ≤ 1 + (∑ j ∈ range N, ((c : ℚ) ^ (j + 1))⁻¹) * S := by
    rw [show S = 1 + ∑ n ∈ range N, |recipG c (n + 1)| by
      simp only [S]; rw [sum_range_succ', recipG_zero, abs_one]; ring, sum_mul]
    refine add_le_add (le_refl 1) ?_
    calc ∑ n ∈ range N, |recipG c (n + 1)|
        ≤ ∑ n ∈ range N, ∑ j ∈ range N, ((c : ℚ) ^ (j + 1))⁻¹ * (if stonehamLag c (j + 1) ≤ n + 1
          then |recipG c (n + 1 - stonehamLag c (j + 1))| else 0) := sum_le_sum fun n hn => ?_
      _ ≤ _ := by
          rw [sum_comm]; gcongr with j; rw [← mul_sum]; gcongr
          exact (sum_shift_le (fun m => |recipG c m|) (fun m => abs_nonneg _) N).trans_eq
            (by rw [sum_range_succ', recipG_zero, abs_one, add_comm])
    rw [mem_range] at hn
    rw [recipG_succ (by omega), abs_neg]
    refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum fun j _ => ?_).trans
      (sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr (by omega)) fun j _ _ => ?_))
    · split_ifs
      · rw [abs_mul, abs_of_pos (by positivity)]
      · simp
    · split_ifs <;> positivity
  have hgeom := sum_inv_pow_le (by omega : 2 ≤ c) N
  have h1 : S ≤ 1 + 1 / ((c : ℚ) - 1) * S := hmain.trans (by gcongr)
  have hc1 : 0 < (c : ℚ) - 1 := by linarith
  rw [le_div_iff₀ (by linarith)]
  have h2 := mul_le_mul_of_nonneg_right h1 hc1.le
  have e : 1 / ((c : ℚ) - 1) * S * ((c : ℚ) - 1) = S := by field_simp
  rw [add_mul, one_mul] at h2
  linarith

theorem summable_abs_recipG {c : ℕ} (hc : 3 ≤ c) : Summable fun n => |(recipG c n : ℝ)| := by
  refine summable_of_sum_range_le (c := ((c : ℝ) - 1) / ((c : ℝ) - 2)) (fun n => abs_nonneg _)
    fun N => ?_
  have hcr : (3 : ℝ) ≤ c := by exact_mod_cast hc
  cases N with
  | zero => simp only [range_zero, sum_empty]; exact div_nonneg (by linarith) (by linarith)
  | succ N =>
    have h := (Rat.cast_le (K := ℝ)).mpr (sum_abs_recipG_le hc N)
    push_cast at h
    exact h

/-- **Absolute convergence on the closed unit disc (Theorem C3.3).** -/
theorem summable_recipG_mul_pow {c : ℕ} (hc : 3 ≤ c) {u : ℝ} (hu : |u| ≤ 1) :
    Summable fun n => (recipG c n : ℝ) * u ^ n :=
  Summable.of_norm_bounded (summable_abs_recipG hc) fun n => by
    rw [Real.norm_eq_abs, abs_mul, abs_pow]
    exact mul_le_of_le_one_right (abs_nonneg _) (pow_le_one₀ (abs_nonneg _) hu)

/-- The Lambert coefficients `c_r = -∑_{n ∣ r, c ∤ r/n} g_n` of `C_{c,b}`. -/
def lambertCoeff (c r : ℕ) : ℚ := -∑ n ∈ r.divisors.filter (fun n => ¬ c ∣ r / n), recipG c n

/-- The integers `c^r c_r = -∑_{n ∣ r, c ∤ r/n} c^{r-n} h_n`. -/
def lambertCoeffInt (c r : ℕ) : ℤ :=
  -∑ n ∈ r.divisors.filter (fun n => ¬ c ∣ r / n), (c : ℤ) ^ (r - n) * recipCoeff c n

theorem pow_mul_lambertCoeff {c : ℕ} (hc : 1 ≤ c) (r : ℕ) :
    (c : ℚ) ^ r * lambertCoeff c r = lambertCoeffInt c r := by
  have hc0 : (c : ℚ) ≠ 0 := by exact_mod_cast (by omega : c ≠ 0)
  unfold lambertCoeff lambertCoeffInt
  push_cast; rw [mul_neg, mul_sum]
  refine congrArg _ (sum_congr rfl fun n hn => ?_)
  have hnr : n ≤ r := Nat.divisor_le (mem_filter.mp hn).1
  unfold recipG
  rw [show (c : ℚ) ^ r = (c : ℚ) ^ (r - n) * (c : ℚ) ^ n by rw [← pow_add]; congr 1; omega]
  field_simp

/-- **Lambert coefficient theorem (Theorem C4.3):** `c^r c_r ≡ (-1)^{r+1} (mod c)` for `r ≥ 1`. -/
theorem lambertCoeffInt_modEq {c : ℕ} (hc : 2 ≤ c) {r : ℕ} (hr : 1 ≤ r) :
    lambertCoeffInt c r ≡ (-1) ^ (r + 1) [ZMOD c] := by
  have hmem : r ∈ r.divisors.filter (fun n => ¬ c ∣ r / n) := by
    refine mem_filter.mpr ⟨Nat.mem_divisors_self r (by omega), ?_⟩
    rw [Nat.div_self (by omega)]
    exact fun h => absurd (Nat.le_of_dvd one_pos h) (by omega)
  unfold lambertCoeffInt
  rw [sum_eq_add_sum_sdiff_singleton_of_mem hmem, Nat.sub_self, pow_zero, one_mul]
  have hdvd : (c : ℤ) ∣ ∑ n ∈ r.divisors.filter (fun n => ¬ c ∣ r / n) \ {r},
      (c : ℤ) ^ (r - n) * recipCoeff c n := by
    refine dvd_sum fun n hn => ?_
    obtain ⟨hn1, hn2⟩ := mem_sdiff.mp hn
    have hdiv : n ∣ r := Nat.dvd_of_mem_divisors (mem_filter.mp hn1).1
    have hnr : n < r :=
      lt_of_le_of_ne (Nat.le_of_dvd (by omega) hdiv) fun h => hn2 (mem_singleton.mpr h)
    exact Dvd.dvd.mul_right (dvd_pow_self _ (by omega)) _
  obtain ⟨k, hk⟩ := hdvd
  rw [hk]
  have hstep : -(recipCoeff c r + (c : ℤ) * k) ≡ -recipCoeff c r [ZMOD c] :=
    Int.modEq_iff_dvd.mpr ⟨k, by ring⟩
  exact hstep.trans (by rw [pow_succ, mul_neg_one]; exact (recipCoeff_modEq hc r).neg)

theorem lambertCoeff_eq_div {c : ℕ} (hc : 1 ≤ c) (r : ℕ) :
    lambertCoeff c r = (lambertCoeffInt c r : ℚ) / (c : ℚ) ^ r := by
  have hc0 : (c : ℚ) ^ r ≠ 0 := pow_ne_zero _ (by exact_mod_cast (by omega : c ≠ 0))
  rw [eq_div_iff hc0, mul_comm, pow_mul_lambertCoeff hc]

/-- **Exact denominator:** the reduced denominator of `c_r` is `c^r` (`r ≥ 1`). -/
theorem lambertCoeff_den {c : ℕ} (hc : 2 ≤ c) {r : ℕ} (hr : 1 ≤ r) : (lambertCoeff c r).den = c ^ r := by
  rw [lambertCoeff_eq_div (by omega)]
  exact den_div_pow (by omega) (isCoprime_of_modEq (lambertCoeffInt_modEq hc hr)) r

theorem padicValRat_lambertCoeff (p : ℕ) [hp : Fact p.Prime] {r : ℕ} (hr : 1 ≤ r) :
    padicValRat p (lambertCoeff p r) = -(r : ℤ) := by
  rw [lambertCoeff_eq_div hp.out.one_lt.le]
  exact padicValRat_div_pow p (isCoprime_of_modEq (lambertCoeffInt_modEq hp.out.two_le hr)) r

/-- `|c_r| ≤ 1/(c - 2)` for `c ≥ 3`. -/
theorem abs_lambertCoeff_le {c : ℕ} (hc : 3 ≤ c) (r : ℕ) : |lambertCoeff c r| ≤ 1 / ((c : ℚ) - 2) := by
  have hcq : (3 : ℚ) ≤ c := by exact_mod_cast hc
  have hsub : r.divisors.filter (fun n => ¬ c ∣ r / n) ⊆ (range (r + 1)).erase 0 := by
    intro n hn
    simp only [mem_filter, Nat.mem_divisors, mem_erase, mem_range] at hn ⊢
    exact ⟨(Nat.pos_of_dvd_of_pos hn.1.1 (Nat.pos_of_ne_zero hn.1.2)).ne',
      Nat.lt_succ_of_le (Nat.le_of_dvd (Nat.pos_of_ne_zero hn.1.2) hn.1.1)⟩
  have hsum := sum_abs_recipG_le hc r
  rw [← add_sum_erase _ _ (mem_range.mpr (by omega : 0 < r + 1)), recipG_zero, abs_one] at hsum
  unfold lambertCoeff
  rw [abs_neg]
  calc |∑ n ∈ r.divisors.filter (fun n => ¬ c ∣ r / n), recipG c n|
      ≤ ∑ n ∈ r.divisors.filter (fun n => ¬ c ∣ r / n), |recipG c n| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ n ∈ (range (r + 1)).erase 0, |recipG c n| :=
        sum_le_sum_of_subset_of_nonneg hsub fun _ _ _ => abs_nonneg _
    _ ≤ ((c : ℚ) - 1) / ((c : ℚ) - 2) - 1 := by linarith
    _ = 1 / ((c : ℚ) - 2) := by
        have : (c : ℚ) - 2 ≠ 0 := by linarith
        field_simp
        ring

end ReciprocalStoneham

/-! ## Priority #6: Track A, carry gauges and OP-12 subproducts -/

section CarryGauge

/-- **Finite carry-gauge identity (Theorem A3.3):** for `δ₀ = 0` and `a'_n = a_n + b δ_n - δ_{n+1}`,
`∑_{n ≤ N} a'_n b^{-n} = ∑_{n ≤ N} a_n b^{-n} - δ_{N+1} b^{-N}`. -/
theorem gauge_partial_sum {K : Type*} [Field K] {b : K} (hb : b ≠ 0) (a δ : ℕ → K) (hδ : δ 0 = 0)
    (N : ℕ) :
    ∑ n ∈ range (N + 1), (a n + b * δ n - δ (n + 1)) / b ^ n =
      ∑ n ∈ range (N + 1), a n / b ^ n - δ (N + 1) / b ^ N := by
  induction N with
  | zero => simp [hδ]
  | succ N ih =>
    have key : (a (N + 1) + b * δ (N + 1) - δ (N + 1 + 1)) / b ^ (N + 1) =
        a (N + 1) / b ^ (N + 1) + δ (N + 1) / b ^ N - δ (N + 1 + 1) / b ^ (N + 1) := by
      rw [pow_succ]
      field_simp
    rw [sum_range_succ _ (N + 1), ih, sum_range_succ (fun n => a n / b ^ n) (N + 1), key]
    ring

/-- **Gauge transfer of values (Theorem A3.3):** along a gauge, the partial sums converge to the
same value exactly when `δ_{N+1} b^{-N} → 0`. -/
theorem gauge_tendsto_iff {b : ℝ} (hb : b ≠ 0) (a δ : ℕ → ℝ) (hδ : δ 0 = 0) {x : ℝ}
    (ha : Tendsto (fun N => ∑ n ∈ range (N + 1), a n / b ^ n) atTop (𝓝 x)) :
    Tendsto (fun N => ∑ n ∈ range (N + 1), (a n + b * δ n - δ (n + 1)) / b ^ n) atTop (𝓝 x) ↔
      Tendsto (fun N => δ (N + 1) / b ^ N) atTop (𝓝 0) := by
  simp_rw [gauge_partial_sum hb a δ hδ]
  constructor <;> intro h <;> simpa using ha.sub h

/-- `HasSum` form: for summable term sequences a growth-controlled gauge preserves the sum. -/
theorem gauge_hasSum_iff {b : ℝ} (hb : b ≠ 0) (a δ : ℕ → ℝ) (hδ : δ 0 = 0)
    (hgrowth : Tendsto (fun N => δ (N + 1) / b ^ N) atTop (𝓝 0))
    (ha : Summable fun n => a n / b ^ n)
    (ha' : Summable fun n => (a n + b * δ n - δ (n + 1)) / b ^ n) {x : ℝ} :
    HasSum (fun n => (a n + b * δ n - δ (n + 1)) / b ^ n) x ↔ HasSum (fun n => a n / b ^ n) x := by
  have hP : ∀ {f : ℕ → ℝ} {y : ℝ}, HasSum f y →
      Tendsto (fun N => ∑ n ∈ range (N + 1), f n) atTop (𝓝 y) :=
    fun h => h.tendsto_sum_nat.comp (tendsto_add_atTop_nat 1)
  constructor
  · intro h
    have h1 := (hP h).add hgrowth
    simp_rw [gauge_partial_sum hb a δ hδ, sub_add_cancel, add_zero] at h1
    rw [← tendsto_nhds_unique (hP ha.hasSum) h1]
    exact ha.hasSum
  · intro h
    rw [← tendsto_nhds_unique (hP ha'.hasSum) ((gauge_tendsto_iff hb a δ hδ (hP h)).mpr hgrowth)]
    exact ha'.hasSum

/-- The canonical gauge `δ_N = ∑_{n < N} (a_n - a'_n) b^{N-1-n}`. -/
def canonicalGauge (b : ℤ) (a a' : ℕ → ℤ) (N : ℕ) : ℤ :=
  ∑ n ∈ range N, (a n - a' n) * b ^ (N - 1 - n)

theorem canonicalGauge_zero (b : ℤ) (a a' : ℕ → ℤ) : canonicalGauge b a a' 0 = 0 := by
  simp [canonicalGauge]

theorem canonicalGauge_succ (b : ℤ) (a a' : ℕ → ℤ) (N : ℕ) :
    canonicalGauge b a a' (N + 1) = b * canonicalGauge b a a' N + (a N - a' N) := by
  unfold canonicalGauge
  rw [sum_range_succ, Nat.add_sub_cancel, Nat.sub_self, pow_zero, mul_one, mul_sum]
  refine congrArg (· + _) (sum_congr rfl fun n hn => ?_)
  rw [show N - n = (N - 1 - n) + 1 by rw [mem_range] at hn; omega, pow_succ]
  ring

/-- The canonical gauge satisfies the gauge equation `a'_N = a_N + b δ_N - δ_{N+1}`. -/
theorem canonicalGauge_eq (b : ℤ) (a a' : ℕ → ℤ) (N : ℕ) :
    a' N = a N + b * canonicalGauge b a a' N - canonicalGauge b a a' (N + 1) := by
  rw [canonicalGauge_succ]
  ring

/-- **Uniqueness of the gauge:** a solution with `δ₀ = 0` is the canonical gauge. -/
theorem gauge_unique {b : ℤ} {a a' : ℕ → ℤ} (δ : ℕ → ℤ) (h0 : δ 0 = 0)
    (h : ∀ n, a' n = a n + b * δ n - δ (n + 1)) (N : ℕ) : δ N = canonicalGauge b a a' N := by
  induction N with
  | zero => rw [h0, canonicalGauge_zero]
  | succ N ih =>
    rw [canonicalGauge_succ, ← ih]
    linarith [h N]

/-- **Theorem A3.3 (exact integer carry-gauge theorem).** If the partial sums of `∑ a_n b^{-n}`
converge to `x`, then those of `∑ a'_n b^{-n}` converge to `x` exactly when there is an integer
gauge `δ` with `δ₀ = 0`, `a'_n = a_n + b δ_n - δ_{n+1}` and `δ_{N+1} b^{-N} → 0`. -/
theorem carry_gauge_iff {b : ℤ} (hb : b ≠ 0) {a a' : ℕ → ℤ} {x : ℝ}
    (ha : Tendsto (fun N => ∑ n ∈ range (N + 1), (a n : ℝ) / (b : ℝ) ^ n) atTop (𝓝 x)) :
    Tendsto (fun N => ∑ n ∈ range (N + 1), (a' n : ℝ) / (b : ℝ) ^ n) atTop (𝓝 x) ↔
      ∃ δ : ℕ → ℤ, δ 0 = 0 ∧ (∀ n, a' n = a n + b * δ n - δ (n + 1)) ∧
        Tendsto (fun N => (δ (N + 1) : ℝ) / (b : ℝ) ^ N) atTop (𝓝 0) := by
  have hb' : (b : ℝ) ≠ 0 := by exact_mod_cast hb
  have key : ∀ δ : ℕ → ℤ, δ 0 = 0 → (∀ n, a' n = a n + b * δ n - δ (n + 1)) →
      (Tendsto (fun N => ∑ n ∈ range (N + 1), (a' n : ℝ) / (b : ℝ) ^ n) atTop (𝓝 x) ↔
        Tendsto (fun N => (δ (N + 1) : ℝ) / (b : ℝ) ^ N) atTop (𝓝 0)) := by
    intro δ h0 h
    have hcast : ∀ n, (a' n : ℝ) = a n + b * δ n - δ (n + 1) := fun n => by
      rw [h n]; push_cast; ring
    simp_rw [hcast]
    exact gauge_tendsto_iff hb' (fun n => (a n : ℝ)) (fun n => (δ n : ℝ)) (by simp [h0]) ha
  constructor
  · intro h'
    exact ⟨canonicalGauge b a a', canonicalGauge_zero b a a', canonicalGauge_eq b a a',
      (key _ (canonicalGauge_zero b a a') (canonicalGauge_eq b a a')).mp h'⟩
  · rintro ⟨δ, h0, h, hδ⟩
    exact (key δ h0 h).mpr hδ

/-- **Theorem A3.4 (generating-function form), truncated:** in every commutative ring and for every
`z`, a gauge with `δ₀ = 0` gives `∑_{n ≤ N} (a'_n - a_n) z^n = (1 - bz) Δ_N(z) - δ_{N+1} z^N`, where
`Δ_N(z) = -∑_{n < N} δ_{n+1} z^n`. Coefficientwise this is `F' - F = (1 - bz) Δ`. -/
theorem gauge_generating_sum {R : Type*} [CommRing R] (b z : R) (a a' δ : ℕ → R) (hδ : δ 0 = 0)
    (h : ∀ n, a' n = a n + b * δ n - δ (n + 1)) (N : ℕ) :
    ∑ n ∈ range (N + 1), (a' n - a n) * z ^ n =
      (1 - b * z) * -∑ n ∈ range N, δ (n + 1) * z ^ n - δ (N + 1) * z ^ N := by
  induction N with
  | zero => simp [h 0, hδ]
  | succ N ih =>
    rw [sum_range_succ _ (N + 1), ih, sum_range_succ _ N, h (N + 1)]
    ring

/-- **OP-12 subproduct expansion (Theorem A5.4(a)):**
`∏_{j ∈ S} (1 + x^{s 2^j}) = ∑_{T ⊆ S} x^{s ∑_{j ∈ T} 2^j}`. -/
theorem subproduct_expand {R : Type*} [CommSemiring R] (x : R) (s : ℕ) (S : Finset ℕ) :
    ∏ j ∈ S, (1 + x ^ (s * 2 ^ j)) = ∑ T ∈ S.powerset, x ^ (s * ∑ j ∈ T, 2 ^ j) := by
  rw [prod_one_add]
  exact sum_congr rfl fun T _ => by rw [prod_pow_eq_pow_sum, mul_sum]

private theorem binary_split (T : Finset ℕ) :
    ∑ j ∈ T, 2 ^ j = (if 0 ∈ T then 1 else 0) + 2 * ∑ k ∈ (T.filter (· ≠ 0)).image (· - 1), 2 ^ k := by
  rw [← sum_filter_add_sum_filter_not T (· = 0), filter_eq', sum_image (fun i hi j hj hij => by
    simp only [mem_coe, mem_filter] at hi hj; omega), mul_sum]
  congr 1
  · split_ifs <;> simp
  · exact sum_congr rfl fun j hj => by
      rw [← pow_succ', Nat.sub_add_cancel (Nat.pos_of_ne_zero (mem_filter.mp hj).2)]

private theorem mem_binary_image {T : Finset ℕ} {k : ℕ} :
    k ∈ (T.filter (· ≠ 0)).image (· - 1) ↔ k + 1 ∈ T := by
  simp only [mem_image, mem_filter]
  exact ⟨fun ⟨j, ⟨hj, hj0⟩, hjk⟩ => by rwa [← hjk, Nat.sub_add_cancel (Nat.pos_of_ne_zero hj0)],
    fun h => ⟨k + 1, ⟨h, by omega⟩, rfl⟩⟩

/-- **Uniqueness of binary representation:** `T ↦ ∑_{j ∈ T} 2^j` is injective on finite sets. -/
theorem binary_sum_injective : Function.Injective fun T : Finset ℕ => ∑ j ∈ T, 2 ^ j := by
  suffices H : ∀ n (T T' : Finset ℕ), ∑ j ∈ T, 2 ^ j = n → ∑ j ∈ T', 2 ^ j = n → T = T' from
    fun T T' h => H _ T T' rfl h.symm
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro T T' hT hT'
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · have hempty : ∀ U : Finset ℕ, ∑ j ∈ U, 2 ^ j = 0 → U = ∅ := fun U hU =>
        eq_empty_of_forall_notMem fun j hj =>
          absurd ((sum_eq_zero_iff.mp hU) j hj) (by positivity)
      rw [hempty T hT, hempty T' hT']
    rw [binary_split] at hT hT'
    have h0 : (0 ∈ T ↔ 0 ∈ T') := by split_ifs at hT hT' <;> simp_all <;> omega
    have hhalf := ih (n / 2) (by omega) ((T.filter (· ≠ 0)).image (· - 1))
      ((T'.filter (· ≠ 0)).image (· - 1)) (by split_ifs at hT <;> omega)
      (by split_ifs at hT' <;> omega)
    ext j
    rcases j with _ | k
    · exact h0
    · rw [← mem_binary_image, ← mem_binary_image, hhalf]

/-- Binary uniqueness: distinct finite sets give distinct exponents `s ∑_{j ∈ T} 2^j`. -/
theorem subproduct_exponent_injective {s : ℕ} (hs : 1 ≤ s) :
    Function.Injective fun T : Finset ℕ => s * ∑ j ∈ T, 2 ^ j :=
  fun _ _ h => binary_sum_injective (Nat.eq_of_mul_eq_mul_left (by omega) h)

/-- **Exact `{0, 1}` coefficients (Theorem A5.4(a)):** the coefficient of `X^m` in
`∏_{j ∈ S} (1 + X^{s 2^j})` is `1` if `m = s ∑_{j ∈ T} 2^j` for some `T ⊆ S`, and `0` otherwise. -/
theorem subproduct_coeff {R : Type*} [CommSemiring R] {s : ℕ} (hs : 1 ≤ s) (S : Finset ℕ)
    (m : ℕ) :
    (∏ j ∈ S, (1 + Polynomial.X ^ (s * 2 ^ j)) : Polynomial R).coeff m =
      if m ∈ S.powerset.image (fun T => s * ∑ j ∈ T, 2 ^ j) then 1 else 0 := by
  rw [subproduct_expand, ← sum_image (f := fun e => (Polynomial.X : Polynomial R) ^ e)
    (g := fun T => s * ∑ j ∈ T, 2 ^ j) fun T _ T' _ h => subproduct_exponent_injective hs h,
    Polynomial.finsetSum_coeff]
  simp only [Polynomial.coeff_X_pow]
  rw [sum_ite_eq]

/-- **Full subproduct (Theorem A5.4(a)):** `∏_{j < M} (1 + x^{s 2^j}) = ∑_{m < 2^M} x^{sm}`. -/
theorem subproduct_range {R : Type*} [CommSemiring R] (x : R) (s M : ℕ) :
    ∏ j ∈ range M, (1 + x ^ (s * 2 ^ j)) = ∑ m ∈ range (2 ^ M), x ^ (s * m) := by
  simp only [pow_mul]
  induction M with
  | zero => simp
  | succ M ih =>
    rw [prod_range_succ, ih, pow_succ, mul_two, sum_range_add, mul_add, mul_one, sum_mul]
    exact congrArg _ (sum_congr rfl fun m _ => by rw [← pow_add, add_comm])

theorem tendsto_subproduct {z : ℝ} (h0 : 0 ≤ z) (h1 : z < 1) :
    Tendsto (fun M => ∏ j ∈ range M, (1 + z ^ 2 ^ j)) atTop (𝓝 (1 - z)⁻¹) := by
  refine ((hasSum_geometric_of_lt_one h0 h1).tendsto_sum_nat.comp
    (tendsto_pow_atTop_atTop_of_one_lt one_lt_two)).congr fun M => ?_
  simpa using (subproduct_range z 1 M).symm

/-- **OP-12 full product:** `∏_{j ≥ 0} (1 + b^{-s 2^j}) = b^s/(b^s - 1)` (limit of partial
products). -/
theorem tendsto_op12_product {b s : ℕ} (hb : 2 ≤ b) (hs : 1 ≤ s) :
    Tendsto (fun M => ∏ j ∈ range M, (1 + 1 / (b : ℝ) ^ (s * 2 ^ j))) atTop
      (𝓝 ((b : ℝ) ^ s / ((b : ℝ) ^ s - 1))) := by
  have hbs : (2 : ℝ) ≤ (b : ℝ) ^ s :=
    (by exact_mod_cast hb : (2 : ℝ) ≤ b).trans (le_self_pow₀ (by exact_mod_cast (by omega : 1 ≤ b))
      (by omega))
  have h := tendsto_subproduct (z := 1 / (b : ℝ) ^ s) (by positivity)
    ((div_lt_one (by linarith)).mpr (by linarith))
  have hlim : (1 - 1 / (b : ℝ) ^ s)⁻¹ = (b : ℝ) ^ s / ((b : ℝ) ^ s - 1) := by
    have : (b : ℝ) ^ s - 1 ≠ 0 := by linarith
    have : (b : ℝ) ^ s ≠ 0 := by linarith
    field_simp
  rw [hlim] at h
  exact h.congr fun M => prod_congr rfl fun j _ => by rw [pow_mul, one_div_pow]

end CarryGauge

/-! ## Priority #7: Track D, quadratic-field normality equivalence -/

section QuadraticField

/-- Multiplication by a nonzero rational preserves and reflects normality in every base `b ≥ 2`. -/
theorem normal_mul_rat_iff {b : ℕ} (hb : 2 ≤ b) {c : ℚ} (hc : c ≠ 0) (x : ℝ) :
    NormalIn b ((c : ℝ) * x) ↔ NormalIn b x := by
  rw [← normal_mul_nat_iff hb c.pos ((c : ℝ) * x)]
  have hden : (c.den : ℝ) ≠ 0 := by exact_mod_cast c.pos.ne'
  have hmul : (c.den : ℝ) * ((c : ℝ) * x) = (c.num : ℝ) * x := by
    rw [← mul_assoc, Rat.cast_def]; field_simp
  rw [hmul, normal_mul_int_iff hb (Rat.num_ne_zero.mpr hc) x]

/-- **Rational-affine invariance of normality:** `x ↦ a + c x` (`a, c ∈ ℚ`, `c ≠ 0`). -/
theorem normal_affine_rat_iff {b : ℕ} (hb : 2 ≤ b) {c : ℚ} (hc : c ≠ 0) (a : ℚ) (x : ℝ) :
    NormalIn b ((a : ℝ) + (c : ℝ) * x) ↔ NormalIn b x := by
  rw [add_comm, normal_add_rat_iff hb ((c : ℝ) * x) a, normal_mul_rat_iff hb hc x]

/-- **Field-level normality equivalence for `ℚ(√D)`.** -/
theorem quadratic_field_normal_iff {b D : ℕ} (hb : 2 ≤ b) {c : ℚ} (hc : c ≠ 0) (a : ℚ) :
    NormalIn b ((a : ℝ) + (c : ℝ) * Real.sqrt D) ↔ NormalIn b (Real.sqrt D) :=
  normal_affine_rat_iff hb hc a (Real.sqrt D)

/-- Any two elements `a + c√D` with `c ≠ 0` share their base-`b` normality status. -/
theorem quadratic_field_all_irrationals_equiv {b D : ℕ} (hb : 2 ≤ b) {c₁ c₂ : ℚ} (hc₁ : c₁ ≠ 0)
    (hc₂ : c₂ ≠ 0) (a₁ a₂ : ℚ) :
    NormalIn b ((a₁ : ℝ) + (c₁ : ℝ) * Real.sqrt D) ↔
      NormalIn b ((a₂ : ℝ) + (c₂ : ℝ) * Real.sqrt D) :=
  (quadratic_field_normal_iff hb hc₁ a₁).trans (quadratic_field_normal_iff hb hc₂ a₂).symm

/-- Every irrational element of `ℚ(√D)` has the normality status of `√D`. -/
theorem quadratic_field_irrational_normal_iff {b D : ℕ} (hb : 2 ≤ b) {a c : ℚ}
    (hirr : Irrational ((a : ℝ) + (c : ℝ) * Real.sqrt D)) :
    NormalIn b ((a : ℝ) + (c : ℝ) * Real.sqrt D) ↔ NormalIn b (Real.sqrt D) := by
  have hc : c ≠ 0 := by rintro rfl; exact hirr ⟨a, by simp⟩
  exact quadratic_field_normal_iff hb hc a

/-- For non-square `D`, `a + c√D` is irrational exactly when `c ≠ 0`. -/
theorem quadratic_irrational_iff {D : ℕ} (hD : ¬ IsSquare D) (a c : ℚ) :
    Irrational ((a : ℝ) + (c : ℝ) * Real.sqrt D) ↔ c ≠ 0 := by
  refine ⟨fun hirr hc => hirr ⟨a, by simp [hc]⟩, fun hc => ?_⟩
  exact Irrational.ratCast_add a (Irrational.ratCast_mul (irrational_sqrt_natCast_iff.mpr hD) hc)

/-- Inversion inside `ℚ(√D)`: `(a + c√D)^{-1}` has the normality status of `√D` when `c ≠ 0` and
`a² - D c² ≠ 0`. -/
theorem quadratic_inv_normal_iff {b D : ℕ} (hb : 2 ≤ b) {a c : ℚ} (hc : c ≠ 0)
    (hN : a ^ 2 - D * c ^ 2 ≠ 0) :
    NormalIn b (((a : ℝ) + (c : ℝ) * Real.sqrt D)⁻¹) ↔ NormalIn b (Real.sqrt D) := by
  have hsq : Real.sqrt D * Real.sqrt D = D := Real.mul_self_sqrt (Nat.cast_nonneg D)
  have hN' : ((a : ℝ) ^ 2 - D * (c : ℝ) ^ 2) ≠ 0 := by exact_mod_cast hN
  have hinv : ((a : ℝ) + (c : ℝ) * Real.sqrt D)⁻¹ =
      ((a / (a ^ 2 - D * c ^ 2) : ℚ) : ℝ) + ((-c / (a ^ 2 - D * c ^ 2) : ℚ) : ℝ) * Real.sqrt D := by
    refine inv_eq_of_mul_eq_one_right ?_
    push_cast
    calc ((a : ℝ) + c * Real.sqrt D) *
          (a / (a ^ 2 - D * c ^ 2) + -c / (a ^ 2 - D * c ^ 2) * Real.sqrt D)
        = ((a : ℝ) ^ 2 - c ^ 2 * (Real.sqrt D * Real.sqrt D)) / (a ^ 2 - D * c ^ 2) := by ring
      _ = 1 := by rw [hsq, show (a : ℝ) ^ 2 - c ^ 2 * D = a ^ 2 - D * c ^ 2 by ring, div_self hN']
  rw [hinv]
  exact quadratic_field_normal_iff hb (div_ne_zero (neg_ne_zero.mpr hc) hN) _

/-- **Pell-unit multiplication invariance:** `u + v√D` with `v ≠ 0` has the status of `√D`. -/
theorem pell_unit_normal_iff {b D : ℕ} (hb : 2 ≤ b) {u v : ℤ} (hv : v ≠ 0) :
    NormalIn b (Real.sqrt D) ↔ NormalIn b ((u : ℝ) + (v : ℝ) * Real.sqrt D) := by
  have := quadratic_field_normal_iff (D := D) hb (c := (v : ℚ)) (by exact_mod_cast hv) (u : ℚ)
  push_cast at this
  exact this.symm

/-- The coordinates `(A_n, B_n)` of `(u + v√D)^n = A_n + B_n √D`. -/
def pellPow (D : ℕ) (u v : ℤ) : ℕ → ℤ × ℤ
  | 0 => (1, 0)
  | n + 1 => ((pellPow D u v n).1 * u + D * (pellPow D u v n).2 * v,
      (pellPow D u v n).1 * v + (pellPow D u v n).2 * u)

theorem pellPow_spec (D : ℕ) (u v : ℤ) (n : ℕ) :
    ((u : ℝ) + v * Real.sqrt D) ^ n = (pellPow D u v n).1 + (pellPow D u v n).2 * Real.sqrt D := by
  have hsq : Real.sqrt D * Real.sqrt D = D := Real.mul_self_sqrt (Nat.cast_nonneg D)
  induction n with
  | zero => simp [pellPow]
  | succ n ih =>
    rw [pow_succ, ih]; simp only [pellPow]; push_cast
    linear_combination ((pellPow D u v n).2 * v : ℝ) * hsq

theorem pellPow_conj_spec (D : ℕ) (u v : ℤ) (n : ℕ) :
    ((u : ℝ) - v * Real.sqrt D) ^ n = (pellPow D u v n).1 - (pellPow D u v n).2 * Real.sqrt D := by
  have hsq : Real.sqrt D * Real.sqrt D = D := Real.mul_self_sqrt (Nat.cast_nonneg D)
  induction n with
  | zero => simp [pellPow]
  | succ n ih =>
    rw [pow_succ, ih]; simp only [pellPow]; push_cast
    linear_combination ((pellPow D u v n).2 * v : ℝ) * hsq

/-- The norm is multiplicative: `A_n² - D B_n² = (u² - D v²)^n`. -/
theorem pellPow_norm (D : ℕ) (u v : ℤ) (n : ℕ) :
    (pellPow D u v n).1 ^ 2 - D * (pellPow D u v n).2 ^ 2 = (u ^ 2 - D * v ^ 2) ^ n := by
  induction n with
  | zero => simp [pellPow]
  | succ n ih =>
    rw [pow_succ (u ^ 2 - D * v ^ 2), ← ih]; simp only [pellPow]; ring

/-- For a Pell unit with `v ≠ 0` and `D ≥ 2`, no positive power is rational: `B_n ≠ 0`. -/
theorem pellPow_snd_ne_zero {D : ℕ} (hD : 2 ≤ D) {u v : ℤ} (hv : v ≠ 0)
    (hN : u ^ 2 - D * v ^ 2 = 1 ∨ u ^ 2 - D * v ^ 2 = -1) {n : ℕ} (hn : 1 ≤ n) :
    (pellPow D u v n).2 ≠ 0 := by
  intro hB
  have hsq : Real.sqrt D * Real.sqrt D = D := Real.mul_self_sqrt (Nat.cast_nonneg D)
  have hprod : |(u : ℝ) + v * Real.sqrt D| * |(u : ℝ) - v * Real.sqrt D| = 1 := by
    rw [← abs_mul, show ((u : ℝ) + v * Real.sqrt D) * ((u : ℝ) - v * Real.sqrt D) =
      ((u ^ 2 - D * v ^ 2 : ℤ) : ℝ) by push_cast; linear_combination (-(v : ℝ) ^ 2) * hsq]
    rcases hN with h | h <;> rw [h] <;> simp
  have heq : ((u : ℝ) + v * Real.sqrt D) ^ n = ((u : ℝ) - v * Real.sqrt D) ^ n := by
    rw [pellPow_spec, pellPow_conj_spec, hB]; simp
  have habs : |(u : ℝ) + v * Real.sqrt D| = |(u : ℝ) - v * Real.sqrt D| := by
    have h := congrArg abs heq
    rwa [abs_pow, abs_pow, pow_left_inj₀ (abs_nonneg _) (abs_nonneg _) (by omega)] at h
  rw [← habs] at hprod
  have h1 : |(u : ℝ) + v * Real.sqrt D| = 1 := (mul_self_eq_one_iff.mp hprod).resolve_right
    fun h => by linarith [abs_nonneg ((u : ℝ) + v * Real.sqrt D)]
  have hs0 : 0 ≤ Real.sqrt D := Real.sqrt_nonneg _
  have h3 : |(v : ℝ)| * Real.sqrt D ≤ 1 := by
    have h2 := abs_sub ((u : ℝ) + v * Real.sqrt D) ((u : ℝ) - v * Real.sqrt D)
    rw [← habs, h1, show (u : ℝ) + v * Real.sqrt D - (u - v * Real.sqrt D) = 2 * (v * Real.sqrt D)
      by ring, abs_mul, abs_mul, abs_of_nonneg hs0] at h2
    norm_num at h2
    linarith
  have hv1 : (1 : ℝ) ≤ |(v : ℝ)| := by exact_mod_cast Int.one_le_abs hv
  have hD' : (2 : ℝ) ≤ D := by exact_mod_cast hD
  have h4 := pow_le_one₀ (n := 2) (mul_nonneg (abs_nonneg _) hs0) h3
  rw [mul_pow, sq_abs, Real.sq_sqrt (Nat.cast_nonneg D)] at h4
  nlinarith

/-- **Pell powers:** for a unit `u² - D v² = ±1` with `v ≠ 0` and every `n ≥ 1`,
`(u + v√D)^n` has the base-`b` normality status of `√D`. -/
theorem pell_pow_normal_iff {b D : ℕ} (hb : 2 ≤ b) (hD : 2 ≤ D) {u v : ℤ} (hv : v ≠ 0)
    (hN : u ^ 2 - D * v ^ 2 = 1 ∨ u ^ 2 - D * v ^ 2 = -1) {n : ℕ} (hn : 1 ≤ n) :
    NormalIn b (((u : ℝ) + v * Real.sqrt D) ^ n) ↔ NormalIn b (Real.sqrt D) := by
  rw [pellPow_spec]
  have := quadratic_field_normal_iff (D := D) hb (c := ((pellPow D u v n).2 : ℚ))
    (by exact_mod_cast pellPow_snd_ne_zero hD hv hN hn) ((pellPow D u v n).1 : ℚ)
  push_cast at this
  exact this

/-- **Pell powers, all nonzero integer exponents.** -/
theorem pell_zpow_normal_iff {b D : ℕ} (hb : 2 ≤ b) (hD : 2 ≤ D) {u v : ℤ} (hv : v ≠ 0)
    (hN : u ^ 2 - D * v ^ 2 = 1 ∨ u ^ 2 - D * v ^ 2 = -1) {n : ℤ} (hn : n ≠ 0) :
    NormalIn b (((u : ℝ) + v * Real.sqrt D) ^ n) ↔ NormalIn b (Real.sqrt D) := by
  obtain ⟨m, rfl | rfl⟩ := Int.eq_nat_or_neg n
  · rw [zpow_natCast]
    exact pell_pow_normal_iff hb hD hv hN (by omega)
  · have hm : 1 ≤ m := by omega
    rw [zpow_neg, zpow_natCast, pellPow_spec]
    have hnorm : ((pellPow D u v m).1 : ℚ) ^ 2 - D * ((pellPow D u v m).2 : ℚ) ^ 2 ≠ 0 := by
      have h := pellPow_norm D u v m
      have hne : (u ^ 2 - D * v ^ 2) ^ m ≠ 0 := by rcases hN with h' | h' <;> rw [h'] <;> simp
      rw [← h] at hne
      exact_mod_cast hne
    have := quadratic_inv_normal_iff (D := D) hb (a := ((pellPow D u v m).1 : ℚ))
      (c := ((pellPow D u v m).2 : ℚ)) (by exact_mod_cast pellPow_snd_ne_zero hD hv hN hm) hnorm
    push_cast at this
    exact this

end QuadraticField

end NormalityChecker.ExpansionArchitecture
