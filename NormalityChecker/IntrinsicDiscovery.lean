module

public import NormalityChecker.ArithmeticOptimization
public import Mathlib.RingTheory.Polynomial.Eisenstein.Basic
public import Mathlib.NumberTheory.Padics.PadicVal.Basic

/-! # Intrinsic discovery

Exact arithmetic and finite transfer results from the Phase 43 Wave I notes.
The declarations separate finite certificates and algebraic transfer steps from
the asymptotic digit-distribution arguments that use them.
-/

@[expose] public section

open Finset
open scoped BigOperators
namespace NormalityChecker.IntrinsicDiscovery

private instance primeThree : Fact (Nat.Prime 3) := ⟨by decide⟩
private instance primeFive : Fact (Nat.Prime 5) := ⟨by decide⟩
private instance primeTwo : Fact (Nat.Prime 2) := ⟨by decide⟩

section IncrementWords

/-- Index zero represents the first block, of length `c`. -/
def blockBase (b c k : ℕ) : ℕ := b ^ (c ^ (k + 1))

def blockFactor (B c : ℕ) : ℕ := ∑ i ∈ range c, B ^ i

def incrementPrefix (b c : ℕ) : ℕ → ℕ
  | 0 => 1
  | k + 1 => blockFactor (blockBase b c k) c * incrementPrefix b c k + 1

private theorem block_base_step (b c k : ℕ) :
    blockBase b c (k + 1) = blockBase b c k ^ c := by
  simp [blockBase, pow_succ (a := c), pow_mul]

private theorem block_factor_identity (B c : ℕ) :
    (B : ℤ) ^ c - 1 = (B - 1 : ℤ) * (blockFactor B c : ℤ) := by
  induction c with
  | zero => simp [blockFactor]
  | succ c ih =>
    simp only [blockFactor, sum_range_succ, Nat.cast_add, Nat.cast_pow] at ih ⊢
    rw [pow_succ]
    linear_combination ih

def minusReciprocal (b c n : ℕ) : ℚ := 1 / ((blockBase b c n : ℚ) - 1)

theorem prefix_numerator {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c) (k : ℕ) :
    (incrementPrefix b c k : ℚ) =
      ((blockBase b c k : ℚ) - 1) * (∑ i ∈ range k, minusReciprocal b c i) + 1 := by
  induction k with
  | zero => simp [incrementPrefix]
  | succ k ih =>
    have hB : 1 < blockBase b c k :=
      Nat.one_lt_pow (by positivity) (by omega)
    have hn : (blockBase b c k : ℚ) - 1 ≠ 0 := by exact_mod_cast (show (blockBase b c k : ℤ) - 1 ≠ 0 by omega)
    have h := block_factor_identity (blockBase b c k) c
    have hq : (blockBase b c k : ℚ) ^ c - 1 =
        ((blockBase b c k : ℚ) - 1) * (blockFactor (blockBase b c k) c : ℚ) := by
      exact_mod_cast h
    simp only [incrementPrefix, Nat.cast_add, Nat.cast_mul, Nat.cast_one, ih,
      block_base_step, Nat.cast_pow, sum_range_succ, minusReciprocal]
    change (blockFactor (blockBase b c k) c : ℚ) *
        (((blockBase b c k : ℚ) - 1) * (∑ i ∈ range k, minusReciprocal b c i) + 1) + 1 =
      ((blockBase b c k : ℚ) ^ c - 1) *
        ((∑ i ∈ range k, minusReciprocal b c i) + 1 / ((blockBase b c k : ℚ) - 1)) + 1
    rw [hq]
    field_simp

private theorem prefix_counter_step {B c w : ℕ} (hc : 0 < c) :
    blockFactor B c * w + 1 ≡ w + 1 [MOD B] := by
  obtain ⟨c, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : c ≠ 0)
  clear hc
  have h : blockFactor B (c + 1) ≡ 1 [MOD B] := by
    induction c with
    | zero => simp [blockFactor]; rfl
    | succ c ih =>
      rw [show c + 1 + 1 = (c + 1) + 1 by omega, blockFactor, sum_range_succ]
      exact (show blockFactor B (c + 1) + B ^ (c + 1) ≡ 1 + 0 [MOD B] from
        ih.add (Nat.modEq_zero_iff_dvd.mpr (dvd_pow_self _ (by omega)) ))
  simpa using (h.mul_right w).add_right 1

private theorem block_base_dvd {b c j k : ℕ} (hc : 0 < c) (h : j ≤ k) :
    blockBase b c j ∣ blockBase b c k :=
  pow_dvd_pow _ (Nat.pow_le_pow_right hc (by omega))

theorem prefix_counter {b c j k : ℕ} (hc : 0 < c) (hj : j ≤ k) :
    incrementPrefix b c k ≡ incrementPrefix b c j + (k - j) [MOD blockBase b c j] := by
  induction k, hj using Nat.le_induction with
  | base => simp; rfl
  | succ k hj ih =>
    have h := (prefix_counter_step (B := blockBase b c k)
      (w := incrementPrefix b c k) hc).of_dvd (block_base_dvd hc hj)
    change incrementPrefix b c (k + 1) ≡ _ [MOD _] at h
    simpa only [show incrementPrefix b c j + (k + 1 - j) =
      incrementPrefix b c j + (k - j) + 1 by omega] using h.trans (ih.add_right 1)

theorem prefix_last_digit {b c k : ℕ} (hc : 0 < c) :
    incrementPrefix b c k ≡ k + 1 [MOD b] := by
  have hd : b ∣ blockBase b c 0 := by
    apply dvd_pow_self
    simp [Nat.ne_of_gt hc]
  simpa [incrementPrefix, Nat.add_comm] using
    (prefix_counter (b := b) (j := 0) (k := k) hc (Nat.zero_le _)).of_dvd hd

theorem prefix_floor_of_tail {b c k : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c) (tail : ℚ)
    (hl : 0 ≤ (∑ i ∈ range k, minusReciprocal b c i) + tail)
    (hu : (∑ i ∈ range k, minusReciprocal b c i) + tail < 1) :
    ⌊(blockBase b c k : ℚ) * (∑ i ∈ range k, minusReciprocal b c i) + 1 + tail⌋ =
      incrementPrefix b c k := by
  rw [Int.floor_eq_iff]
  push_cast
  rw [prefix_numerator hb hc k]
  constructor <;> linarith

theorem carry_free_tail {B head error : ℚ} (hB : 16 ≤ B)
    (hp : head ≤ 41 / 100) (he : error ≤ (2 * B - 1) / (B - 1)^2) :
    head + error < 1 := by
  have hd : 0 < (B - 1)^2 := pow_pos (by linarith) _
  have h : (2 * B - 1) / (B - 1)^2 ≤ 31 / 225 := by
    apply (div_le_iff₀ hd).2
    nlinarith [mul_nonneg (show 0 ≤ B - 16 by linarith) (show 0 ≤ 31 * B + 15 by linarith)]
  linarith

theorem first_block_carry_free {B error : ℚ} (hB : 4 ≤ B)
    (he : error ≤ (2 * B - 1) / (B - 1)^2) : error < 1 := by
  apply he.trans_lt
  apply (div_lt_iff₀ (pow_pos (show 0 < B - 1 by linarith) 2)).2
  nlinarith [mul_nonneg (show 0 ≤ B - 4 by linarith) (show 0 ≤ B by linarith)]

theorem carry_balance (n : ℕ) (B w : ℤ) (ν digit carry : ℕ → ℤ)
    (hw : 2 * w ≤ B) (hB : 2 ≤ B) (hc0 : carry 0 = 0) (hcn : carry n = 0)
    (hd : ∀ i < n, 0 ≤ digit i)
    (hr : ∀ i < n, w + ν i + carry (i + 1) = digit i + B * carry i)
    (hν : ∀ i < n, 0 ≤ ν i)
    (hk : ∀ i < n, 0 ≤ carry i) :
    (B / 2 - 1) * (∑ i ∈ range n, carry i) ≤ ∑ i ∈ range n, ν i := by
  have hi (i : ℕ) (hi : i ∈ range n) :
      (B / 2) * carry i ≤ ν i + carry (i + 1) := by
    have hi' := mem_range.mp hi
    obtain h | h := eq_or_lt_of_le (hk i hi')
    · simp [← h, add_nonneg (hν i hi') (show 0 ≤ carry (i + 1) by
        by_cases hh : i + 1 = n
        · simp [hh, hcn]
        · exact hk _ (by omega))]
    · have hmid : w + (B / 2) * carry i ≤ B * carry i := by
        have ht : 0 ≤ B - B / 2 := by omega
        have hm := mul_nonneg ht (show 0 ≤ carry i - 1 by omega)
        nlinarith [show w ≤ B - B / 2 by omega]
      linarith [hr i hi', hd i hi']
  have hs := sum_le_sum hi
  rw [← mul_sum, sum_add_distrib] at hs
  have hshift : (∑ i ∈ range n, carry (i + 1)) = ∑ i ∈ range n, carry i := by
    have h := sum_range_succ' carry n
    rw [sum_range_succ, hc0, hcn, add_zero, add_zero] at h
    exact h.symm
  rw [hshift] at hs
  rw [sub_mul, one_mul]
  linarith

private theorem fermat_reciprocal_step {B : ℚ} (h : 1 < B) :
    1 / (B + 1) = 1 / (B - 1) - 2 / (B ^ 2 - 1) := by
  have h₁ : B + 1 ≠ 0 := by linarith
  have h₂ : B - 1 ≠ 0 := by linarith
  have h₃ : B ^ 2 - 1 ≠ 0 := by nlinarith
  field_simp
  ring

theorem fermat_reciprocal_finite {b : ℚ} (hb : 1 < b) (N : ℕ) :
    (∑ n ∈ range N, 1 / (b ^ (2 ^ n : ℕ) + 1)) =
      2 / (b - 1) - (∑ n ∈ range N, 1 / (b ^ (2 ^ n : ℕ) - 1)) -
        2 / (b ^ (2 ^ N : ℕ) - 1) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [sum_range_succ, sum_range_succ, ih,
      fermat_reciprocal_step (one_lt_pow₀ hb (by positivity : (2 : ℕ) ^ N ≠ 0))]
    rw [pow_succ (a := (2 : ℕ)), pow_mul]
    ring

end IncrementWords

section LacunaryShells

/-- The marked positions of the dyadic square and its rearranged shell. -/
def originalShell (j i : ℕ) : ℕ := 2 ^ j + if i = 0 then 0 else 2 ^ (i - 1)

def rearrangedShell (j i : ℕ) : ℕ :=
  if j < 8 then originalShell j i else 2 ^ j + i * 2 ^ (j / 2)

def shellCoefficient (i : ℕ) : ℕ := if i = 0 then 1 else 2

private theorem shell_room {j : ℕ} (hj : 8 ≤ j) : j + 1 ≤ 2 ^ (j - j / 2) := by
  induction j using Nat.strong_induction_on with
  | ind j ih =>
    by_cases h : j ≤ 9
    · interval_cases j <;> decide
    · have e : j - j / 2 = (j - 2 - (j - 2) / 2) + 1 := by omega
      rw [e, pow_succ]
      have h₁ := ih (j - 2) (by omega) (by omega)
      omega

theorem rearranged_shell_bounds {j i : ℕ} (hj : 8 ≤ j) (hi : i ≤ j) :
    2 ^ j ≤ rearrangedShell j i ∧
      rearrangedShell j i + 2 ^ (j / 2) ≤ 2 ^ (j + 1) := by
  rw [rearrangedShell, ite_eq_right (by omega)]
  constructor
  · omega
  · have h := Nat.mul_le_mul_right (2 ^ (j / 2)) ((Nat.add_le_add_right hi 1).trans (shell_room hj))
    rw [← pow_add, show j - j / 2 + j / 2 = j by omega, Nat.add_mul, one_mul] at h
    rw [pow_succ]
    omega

theorem rearranged_shell_spacing {j : ℕ} (hj : 8 ≤ j) (i : ℕ) :
    rearrangedShell j (i + 1) = rearrangedShell j i + 2 ^ (j / 2) := by
  simp only [rearrangedShell, ite_eq_right (by omega : ¬ j < 8)]
  ring

/-- Matching ranks preserve the shell coefficients and the number of distinct
positions. The signed displacement records both directions of movement. -/
theorem shell_coefficient_multiset (j : ℕ) :
    StrictMono (fun i : Fin (j + 1) => originalShell j i) ∧
    StrictMono (fun i : Fin (j + 1) => rearrangedShell j i) ∧
    (univ.image (fun i : Fin (j + 1) => originalShell j i)).card = j + 1 ∧
    (univ.image (fun i : Fin (j + 1) => rearrangedShell j i)).card = j + 1 ∧
    ∀ i : Fin (j + 1),
      2 ^ j ≤ rearrangedShell j i ∧ rearrangedShell j i < 2 ^ (j + 1) ∧
      (rearrangedShell j i, shellCoefficient i).2 = (originalShell j i, shellCoefficient i).2 ∧
      (rearrangedShell j i : ℤ) - (originalShell j i : ℤ) =
        if j < 8 then 0 else
          (i.val : ℤ) * 2 ^ (j / 2) - (if i.val = 0 then 0 else 2 ^ (i.val - 1)) := by
  have ho : StrictMono (originalShell j) := by
    apply strictMono_nat_of_lt_succ
    intro i
    cases i with
    | zero => simp [originalShell]
    | succ i =>
      simp only [originalShell, Nat.succ_ne_zero, ite_false, Nat.succ_sub_one,
        Nat.add_lt_add_iff_left]
      exact pow_lt_pow_right₀ (by decide) (Nat.lt_succ_self i)
  have hor : StrictMono (fun i : Fin (j + 1) => originalShell j i) :=
    fun _ _ h => ho h
  have hr : StrictMono (fun i : Fin (j + 1) => rearrangedShell j i) := by
    intro i k hik
    by_cases hj : j < 8
    · simpa only [rearrangedShell, ite_eq_left hj] using hor hik
    · simp only [rearrangedShell, ite_eq_right hj]
      exact Nat.add_lt_add_left (Nat.mul_lt_mul_of_pos_right hik (by positivity)) _
  refine ⟨hor, hr, ?_, ?_, ?_⟩
  · simp [card_image_of_injective _ hor.injective]
  · simp [card_image_of_injective _ hr.injective]
  · intro i
    have hi : i.val ≤ j := Nat.lt_succ_iff.mp i.isLt
    by_cases hj : j < 8
    · refine ⟨by simp [rearrangedShell, hj, originalShell], ?_, rfl, ?_⟩
      · rw [rearrangedShell, ite_eq_left hj, originalShell, pow_succ]
        split
        · have hp : 0 < (2 : ℕ) ^ j := by positivity
          omega
        · have h := pow_lt_pow_right₀ (by decide : (1 : ℕ) < 2)
            (show i.val - 1 < j by omega)
          omega
      · simp [rearrangedShell, hj]
    · obtain ⟨hl, hu⟩ := rearranged_shell_bounds (by omega : 8 ≤ j) hi
      have hp : 0 < (2 : ℕ) ^ (j / 2) := by positivity
      refine ⟨hl, by omega, rfl, ?_⟩
      simp only [rearrangedShell, ite_eq_right hj, originalShell]
      split <;> push_cast <;> ring

/-- The original shell contributes the union of the length-`L` intervals
preceding its marks, restricted to shifts below `N`. -/
def shellCoverage (sites : ℕ → ℕ → ℕ) (N L J : ℕ) : ℕ :=
  let marks := (List.range (J - 1)).flatMap fun k =>
    let j := k + 1
    (List.range (j + 1)).map (sites j)
  (marks.foldl (fun (last, count) s =>
    (min N s, count + (min N s - max last (s - L)))) (0, 0)).2

theorem rearranged_shell_coverage_witness :
    shellCoverage originalShell 16384 16 15 = 896 ∧
      shellCoverage rearrangedShell 16384 16 15 = 1280 := by
  decide

/-- The finite coefficient count is bounded by the number of permutations,
each weighted by at most the product of the input coefficient bound. -/
theorem lacunary_coefficient_bound {k R : ℕ} (representations : Finset (Equiv.Perm (Fin k)))
    (weight : Equiv.Perm (Fin k) → Fin k → ℕ) (hw : ∀ σ i, weight σ i ≤ R) :
    (∑ σ ∈ representations, ∏ i, weight σ i) ≤ k.factorial * R ^ k := by
  calc
    _ ≤ ∑ _σ ∈ representations, R ^ k := by
      apply sum_le_sum
      intro σ _
      simpa using prod_le_prod (s := (univ : Finset (Fin k))) (f := weight σ)
        (g := fun _ => R) (fun i _ => hw σ i)
    _ ≤ _ := by
      rw [sum_const, nsmul_eq_mul]
      apply Nat.mul_le_mul_right
      simpa [Fintype.card_perm] using representations.card_le_univ

/-- A short circular arc meeting the left endpoint window excludes
the middle of the circle. The second inequality is for the wrapped part. -/
theorem circular_arc_gap {a t η x : ℚ} (ha' : a < 1)
    (_ht : t < 1/2) (hx : t + η ≤ x) (hx' : x ≤ 1/2)
    (meet : ∃ y, 0 ≤ y ∧ y < η ∧
      (a ≤ y ∧ y < a + t ∨ a ≤ y + 1 ∧ y + 1 < a + t)) :
    ¬ (a ≤ x ∧ x < a + t ∨ a ≤ x + 1 ∧ x + 1 < a + t) := by
  obtain ⟨y, hy, hy', h | h⟩ := meet
  · rintro (h' | h') <;> linarith [h.1, h.2, h'.1, h'.2]
  · rintro (h' | h') <;> linarith [h.1, h.2, h'.1, h'.2]

end LacunaryShells

section IntrinsicTransfer

theorem numerator_rescale {ι : Type*} (s : Finset ι) (c : ι → ℤ)
    (a g g' : ι → ℕ) (d d' : ι → ℤ) (shift : ℕ) (ratio : ℤ)
    (he : ∀ i ∈ s, g' i = g i + shift)
    (hd : ∀ i ∈ s, d' i = ratio * d i) :
    (∑ i ∈ s, c i * (2 : ℤ) ^ (a i + g' i) * d' i) =
      2 ^ shift * ratio * (∑ i ∈ s, c i * 2 ^ (a i + g i) * d i) := by
  rw [mul_sum]
  apply sum_congr rfl
  intro i hi
  rw [he i hi, hd i hi, ← Nat.add_assoc, pow_add]
  ring

theorem numerator_update_mod {ι : Type*} [DecidableEq ι] (old added : Finset ι)
    (hold : Disjoint old added) (oldRow newRow : ι → ℤ)
    (factor z modulus : ℤ)
    (hrow : ∀ i ∈ old, newRow i = factor * oldRow i)
    (hz : (∑ i ∈ old, oldRow i) ≡ z [ZMOD modulus]) :
    (∑ i ∈ old ∪ added, newRow i) ≡
      factor * z + (∑ i ∈ added, newRow i) [ZMOD modulus] := by
  rw [sum_union hold]
  have h : (∑ i ∈ old, newRow i) = factor * ∑ i ∈ old, oldRow i := by
    rw [mul_sum]
    exact sum_congr rfl hrow
  rw [h]
  exact (hz.mul_left factor).add_right _

theorem numerator_floor_residue (z : ℤ) {B wordBase : ℤ} (hB : 0 < B)
    (hw : 0 < wordBase) :
    (z / B) % wordBase = (z % (B * wordBase)) / B := by
  have hprod : 0 < B * wordBase := mul_pos hB hw
  have h := Int.emod_add_mul_ediv z (B * wordBase)
  have hr := Int.emod_nonneg z (ne_of_gt hprod)
  have ht := Int.emod_lt_of_pos z hprod
  have hj : z / B =
      z % (B * wordBase) / B + wordBase * (z / (B * wordBase)) := by
    conv_lhs => rw [← h]
    rw [mul_assoc, Int.add_mul_ediv_left _ _ (ne_of_gt hB)]
  rw [hj, Int.add_mul_emod_self_left, Int.emod_eq_of_lt]
  · exact Int.ediv_nonneg hr hB.le
  · exact (Int.ediv_lt_iff_lt_mul hB).mpr (by simpa [mul_comm] using ht)

theorem rational_grid_spacing {q u v : ℤ} (hq : 1 < q)
    (h : ¬ u ≡ v [ZMOD q]) (j : ℤ) :
    1 / (q : ℚ) ≤ |(u : ℚ) / q - v / q - j| := by
  have hn : u - v - q * j ≠ 0 := by
    intro hz
    apply h
    apply Int.modEq_iff_dvd.mpr
    exact ⟨-j, by linarith⟩
  have hh : (1 : ℚ) ≤ |((u - v - q * j : ℤ) : ℚ)| := by
    exact_mod_cast Int.one_le_abs hn
  have hq' : (0 : ℚ) < q := by exact_mod_cast (show 0 < q by omega)
  have heq : ((u - v - q * j : ℤ) : ℚ) / q =
      (u : ℚ) / q - v / q - j := by
    push_cast
    field_simp
  rw [← heq, abs_div, abs_of_pos hq']
  exact div_le_div_of_nonneg_right hh hq'.le

/-- A cylinder collision would violate the post-clearing grid separation,
even if the two approximating phases cross a digit boundary. -/
theorem post_clearing_word_distinct {q u v : ℤ} (hq : 1 < q)
    (h : ¬ u ≡ v [ZMOD q]) {x y ε δ width : ℚ}
    (hx : |x - u / (q : ℚ)| ≤ ε) (hy : |y - v / (q : ℚ)| ≤ δ)
    (hsize : width + ε + δ ≤ 1 / (q : ℚ)) (j : ℤ) :
    width ≤ |x - y - j| := by
  have hgrid := rational_grid_spacing hq h j
  have huv := abs_add_le ((u : ℚ) / q - x) (x - y - j + (y - v / (q : ℚ)))
  have hxy := abs_add_le (x - y - j) (y - v / (q : ℚ))
  rw [abs_sub_comm ((u : ℚ) / q) x] at huv
  have heq : (u : ℚ) / q - x + (x - y - j + (y - v / (q : ℚ))) =
      u / (q : ℚ) - v / (q : ℚ) - j := by ring
  rw [heq] at huv
  linarith

open Polynomial

/-- The shifted Legendre polynomial in the Bernstein basis. -/
noncomputable def shiftedLegendre (m : ℕ) : ℤ[X] :=
  ∑ k ∈ range (m + 1), C ((m.choose k : ℤ) ^ 2) * X ^ k * (X - 1) ^ (m - k)

theorem shifted_legendre_binary (m : ℕ) :
    (shiftedLegendre m).map (Int.castRingHom (ZMod 2)) = 1 := by
  rw [shiftedLegendre, Polynomial.map_sum]
  have h (n : ℕ) : (n : ZMod 2) ^ 2 = n := by
    exact ZMod.pow_card (n : ZMod 2)
  have e := add_pow (X : (ZMod 2)[X]) (X - 1) m
  have hl : (X : (ZMod 2)[X]) + (X - 1) = 1 := by
    have h₂ : (2 : (ZMod 2)[X]) = 0 := CharP.cast_eq_zero _ 2
    linear_combination X * h₂ - h₂
  rw [hl, one_pow] at e
  rw [e]
  apply sum_congr rfl
  intro k _
  rw [Polynomial.map_mul, Polynomial.map_mul, Polynomial.map_pow, Polynomial.map_pow,
    map_C, map_pow]
  change C ((m.choose k : ZMod 2) ^ 2) * _ * _ = _
  rw [h, map_X, Polynomial.map_sub, map_X, Polynomial.map_one,
    Polynomial.C_eq_natCast]
  ring

noncomputable def bc24Coefficient (n : ℕ) : ℤ :=
  ((shiftedLegendre (2 * n)) %ₘ (X ^ 2 - X + 1)).coeff 0

theorem bc24_coefficient_odd (n : ℕ) : Odd (bc24Coefficient n) := by
  have hm : Monic (X ^ 2 - X + 1 : ℤ[X]) := by monicity; decide
  have h := congrArg (fun p : (ZMod 2)[X] => p.coeff 0)
    (Polynomial.map_modByMonic (p := shiftedLegendre (2 * n)) (Int.castRingHom (ZMod 2)) hm)
  rw [shifted_legendre_binary] at h
  simp only [coeff_map, Polynomial.map_add, Polynomial.map_sub, Polynomial.map_pow,
    map_X, Polynomial.map_one] at h
  have hm' : Monic (X ^ 2 - X + 1 : (ZMod 2)[X]) := by monicity; decide
  have hd : (1 : (ZMod 2)[X]).degree < (X ^ 2 - X + 1 : (ZMod 2)[X]).degree := by
    have hsub : (X ^ 2 - X : (ZMod 2)[X]).degree = 2 := by
      rw [degree_sub_eq_left_of_degree_lt, degree_X_pow] <;> simp
    rw [degree_add_eq_left_of_degree_lt (by rw [hsub]; simp), hsub]
    simp
  rw [(modByMonic_eq_self_iff hm').mpr hd] at h
  exact Int.odd_iff.mpr ((ZMod.intCast_eq_intCast_iff _ 1 2).mp (by
    simpa [bc24Coefficient] using h))

end IntrinsicTransfer

section RayHeads

private theorem ray_frobenius {p : ℕ} [Fact p.Prime] (b : ZMod p) (m u : ℕ) :
    b ^ (m * p ^ u) = b ^ m := by
  induction u with
  | zero => simp
  | succ u ih => rw [pow_succ, ← Nat.mul_assoc, pow_mul, ih, ZMod.pow_card]

/-- The fully cleared head can have an arbitrary lower-layer multiple of three.
Its remaining active layer consists of ray 1 and optionally ray 2. -/
theorem binary_active_head_unit (head D : ℤ) (hD : ¬ (3 : ℤ) ∣ D)
    (includeTwo : Bool)
    (hh : (head : ZMod 3) = (D : ZMod 3) *
      ((2 : ZMod 3)⁻¹ + if includeTwo then (2 : ZMod 3)⁻¹ ^ 3 else 0)) :
    ¬ (3 : ℤ) ∣ head := by
  have hd : (D : ZMod 3) ≠ 0 := fun h => hD ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp h)
  intro h
  rw [(ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr h] at hh
  have hi : (2 : ZMod 3)⁻¹ = 2 := inv_eq_of_mul_eq_one_left (by decide)
  rw [hi] at hh
  cases includeTwo <;> exact (mul_ne_zero hd (by decide)) hh.symm

/-- In the ternary case only rays 1 and 3 can reach the highest layer.
The ray coefficient in the native ternary logarithm is two. -/
theorem ternary_active_head_unit (head D : ℤ) (hD : ¬ (5 : ℤ) ∣ D)
    (includeThree : Bool)
    (hh : (head : ZMod 5) = (D : ZMod 5) * 2 *
      ((3 : ZMod 5)⁻¹ + if includeThree then (3 : ZMod 5)⁻¹ ^ 4 else 0)) :
    ¬ (5 : ℤ) ∣ head := by
  have hd : (D : ZMod 5) ≠ 0 := fun h => hD ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp h)
  intro h
  rw [(ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr h] at hh
  have hi : (3 : ZMod 5)⁻¹ = 2 := inv_eq_of_mul_eq_one_left (by decide)
  rw [hi] at hh
  cases includeThree <;> exact (mul_ne_zero (mul_ne_zero hd (by decide)) (by decide)) hh.symm

private theorem head_zero_valuation {p : ℕ} (head : ℤ) (h : ¬ (p : ℤ) ∣ head) :
    padicValInt p head = 0 :=
  padicValInt.eq_zero_of_not_dvd h

theorem mersenne_synchronization_compatible {ι : Type*} [LinearOrder ι]
    (modulus offset : ι → ℕ)
    (hs : ∀ i j, i < j → offset j ≡ offset i [MOD modulus i])
    (i j : ι) :
    offset i ≡ offset j [MOD Nat.gcd (modulus i) (modulus j)] := by
  rcases lt_trichotomy i j with hij | rfl | hji
  · exact ((hs i j hij).of_dvd (Nat.gcd_dvd_left _ _)).symm
  · rfl
  · exact (hs j i hji).of_dvd (Nat.gcd_dvd_right _ _)

def ternaryRayParameters (n : ℕ) : ℚ × ℚ × ℚ × ℚ :=
  let x : ℚ := 40 * n
  (x + 1, x + 41, x + 11, x + 31)

def ternaryRayIndices (n : ℕ) : ℚ × ℚ × ℚ × ℚ :=
  let (u, v, w, z) := ternaryRayParameters n
  let q := u * v * w * z
  ((q + u^2 * w * z) / 2, (q + v^2 * w * z) / 2,
    (q + w^2 * u * v) / 2, (q + z^2 * u * v) / 2)

theorem ternary_four_ray_pole_cancellation (n : ℕ) :
    let (m₁, m₂, m₃, m₄) := ternaryRayIndices n
    1 / m₁ + 1 / m₂ = 1 / m₃ + 1 / m₄ := by
  dsimp only [ternaryRayIndices, ternaryRayParameters]
  set x : ℚ := 40 * n
  have hx : 0 ≤ x := by positivity
  field_simp (disch := positivity)
  ring

theorem ternary_four_ray_short_window {n : ℕ} (hn : 1 ≤ n) :
    let (m₁, m₂, _, _) := ternaryRayIndices n
    m₁ < m₂ ∧ m₂ < 2 * m₁ := by
  dsimp only [ternaryRayIndices, ternaryRayParameters]
  set x : ℚ := 40 * n
  have hx : 40 ≤ x := by dsimp [x]; exact_mod_cast (by omega : 40 ≤ 40 * n)
  constructor
  · have hp : 0 < 80 * (x + 21) * (x + 11) * (x + 31) := by positivity
    linarith [show ((x + 41)^2 - (x + 1)^2) * (x + 11) * (x + 31) =
      80 * (x + 21) * (x + 11) * (x + 31) by ring]
  · have : 0 < x - 39 := by linarith
    have hp : 0 < (x - 39) * (2*x + 42) * (x + 11) * (x + 31) := by positivity
    nlinarith only [hp]

end RayHeads

section PartitionDepth

def depthPacket : List ℕ :=
  [3, 5, 6, 7, 9, 18, 21, 22, 25, 31, 62, 86, 93, 124, 129, 172, 186,
    217, 287, 5419, 10838, 32514, 43352, 48771, 54190, 65028, 75866, 699050, 699051]

def packetAtom (n : ℕ) : ℚ := 1 / ((n * 2 ^ n : ℕ) : ℚ)

theorem partition_packet_atoms :
    depthPacket.Nodup ∧ depthPacket.length = 29 ∧ depthPacket.foldl max 0 = 699051 := by
  decide

set_option maxHeartbeats 2000000 in
set_option maxRecDepth 8192 in
theorem partition_packet_reduced_depth :
    (depthPacket.map packetAtom).sum.den = 2 ^ 699031 := by
  decide +kernel

theorem partition_packet_drop :
    depthPacket.foldl max 0 - Nat.log 2 (depthPacket.map packetAtom).sum.den = 20 := by
  rw [partition_packet_reduced_depth, Nat.log_pow (by decide)]
  decide

/-- A strict overlap of K+1 consecutive record groups violates a cap of K. -/
theorem cap_record_spacing (start stop : ℕ → ℕ) (K i : ℕ)
    (hs : Monotone start) (he : Monotone stop)
    (cap : ∀ t, ((range (i + K + 1)).filter
      (fun j => start j ≤ t ∧ t < stop j)).card ≤ K) :
    stop i ≤ start (i + K) := by
  by_contra! h
  have hsub : Icc i (i + K) ⊆ (range (i + K + 1)).filter
      (fun j => start j ≤ start (i + K) ∧ start (i + K) < stop j) := by
    intro j hj
    obtain ⟨hj₁, hj₂⟩ := mem_Icc.mp hj
    exact mem_filter.mpr ⟨mem_range.mpr (by omega), hs hj₂, h.trans_le (he hj₁)⟩
  have hc := (card_le_card hsub).trans (cap (start (i + K)))
  simp at hc
  omega

theorem cap_step_telescoping (u : ℕ → ℝ) {A : ℝ} (hA : 0 ≤ A) (n : ℕ)
    (h : ∀ j < n, u (j + 1) ≤ A * u j) : u n ≤ A ^ n * u 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    calc
      u (n + 1) ≤ A * u n := h n (by omega)
      _ ≤ A * (A ^ n * u 0) := mul_le_mul_of_nonneg_left (ih fun j hj => h j (by omega)) hA
      _ = A ^ (n + 1) * u 0 := by ring

theorem cap_exponent_threshold {K : ℕ} (hK : 2 ≤ K) (a : ℚ) :
    1 ≤ (K - 1 : ℚ) * (a - 1) ↔ (K : ℚ) / (K - 1) ≤ a := by
  have h : (1 : ℚ) < K := by exact_mod_cast (show 1 < K by omega)
  rw [div_le_iff₀ (sub_pos.mpr h)]
  constructor <;> intro h' <;> linarith [mul_comm (a - 1) ((K : ℚ) - 1)]

end PartitionDepth

section EulerAndGould

theorem euler_zero_row {R : Type*} [Ring R] (P : Polynomial R)
    {exponent phase prior last : R} (he : exponent = 0) (hp : phase = 1)
    (hclose : last = P.eval 0) (hstep : last = prior + phase * P.eval exponent) :
    prior = 0 := by
  rw [he, hp, one_mul, hclose] at hstep
  exact add_right_cancel (hstep.symm.trans (zero_add _).symm)

def fiveOrbit (h j : ℕ) : ℕ := (h * 2 ^ j % 5) * 2 / 5

def fiveTransitionCount (h : ℕ) : ℕ :=
  ((List.range 4).filter fun j => fiveOrbit h j == 0 && fiveOrbit h (j + 1) == 1).length

private theorem five_nonzero_orbit_transition (h : Fin 5) :
    fiveTransitionCount h = if h = 0 then 0 else 1 := by
  fin_cases h <;> decide

theorem five_order_two_excluded {ι : Type*} (s : Finset ι) (head : ι → Fin 5)
    (weight : ι → ℚ) (hw : ∀ i ∈ s, 0 ≤ weight i) (ht : ∑ i ∈ s, weight i = 1)
    {z : ι} (hz : z ∈ s) (hzero : head z = 0) (hpos : 0 < weight z) :
    (∑ i ∈ s, weight i * (fiveTransitionCount (head i) : ℚ) / 4) < 1 / 4 := by
  classical
  have hh (i : ι) (hi : i ∈ s) :
      weight i * (fiveTransitionCount (head i) : ℚ) / 4 ≤ weight i / 4 := by
    rw [five_nonzero_orbit_transition]
    split <;> push_cast <;> linarith [hw i hi]
  have hs := sum_lt_sum hh ⟨z, hz, by
    rw [five_nonzero_orbit_transition, ite_eq_left hzero]
    push_cast
    linarith⟩
  have hsum : (∑ i ∈ s, weight i / 4) = 1 / 4 := by rw [← sum_div, ht]
  exact hs.trans_eq hsum

theorem euler_five_order_two_excluded (P : Polynomial (ZMod 5)) {ι : Type*}
    (s : Finset ι) (head : ι → Fin 5) (weight : ι → ℚ)
    (hw : ∀ i ∈ s, 0 ≤ weight i) (ht : ∑ i ∈ s, weight i = 1)
    {z : ι} (hz : z ∈ s) (hpos : 0 < weight z)
    (hclose : P.eval 0 = ((head z : ℕ) : ZMod 5) + P.eval 0) :
    (∑ i ∈ s, weight i * (fiveTransitionCount (head i) : ℚ) / 4) < 1 / 4 := by
  apply five_order_two_excluded s head weight hw ht hz _ hpos
  have h := euler_zero_row P rfl rfl rfl (by simpa using hclose)
  change ((head z : ℕ) : ZMod 5) = 0 at h
  exact Fin.ext (by simpa [Nat.mod_eq_of_lt (head z).isLt] using congrArg ZMod.val h)

theorem theta_factorization :
    164365 = (5 * 71 * 463 : ℕ) ∧ Nat.Prime 5 ∧ Nat.Prime 71 ∧ Nat.Prime 463 := by norm_num

private theorem mod_pow_certificate (d e : ℕ) (h : (2 ^ e : ℕ) % d = 1 % d) :
    (2 : ZMod d) ^ e = 1 := by
  exact_mod_cast (ZMod.natCast_eq_natCast_iff (2 ^ e) 1 d).mpr h

private theorem mod_pow_countercertificate (d e : ℕ) (h : (2 ^ e : ℕ) % d ≠ 1 % d) :
    (2 : ZMod d) ^ e ≠ 1 := by
  intro he
  exact h ((ZMod.natCast_eq_natCast_iff (2 ^ e) 1 d).mp (by exact_mod_cast he))

set_option maxRecDepth 8192 in
theorem theta_multiplicative_order :
    orderOf (2 : ZMod 164365) = 4620 := by
  apply orderOf_eq_of_pow_and_pow_div_prime (mod_pow_certificate _ _ (by decide +kernel))
  intro p hp hd
  rw [show (4620 : ℕ) = 2 * 2 * 3 * 5 * 7 * 11 by decide] at hd
  simp only [hp.dvd_mul] at hd
  have h (q : ℕ) (hq : Nat.Prime q) (hd : p ∣ q) : p = q :=
    (Nat.dvd_prime hq).mp hd |>.resolve_left hp.ne_one
  rcases hd with (((((hd | hd) | hd) | hd) | hd) | hd)
  · obtain rfl := h 2 (by decide) hd; exact mod_pow_countercertificate _ _ (by decide +kernel)
  · obtain rfl := h 2 (by decide) hd; exact mod_pow_countercertificate _ _ (by decide +kernel)
  · obtain rfl := h 3 (by decide) hd; exact mod_pow_countercertificate _ _ (by decide +kernel)
  · obtain rfl := h 5 (by decide) hd; exact mod_pow_countercertificate _ _ (by decide +kernel)
  · obtain rfl := h 7 (by decide) hd; exact mod_pow_countercertificate _ _ (by decide +kernel)
  · obtain rfl := h 11 (by decide) hd; exact mod_pow_countercertificate _ _ (by decide +kernel)

set_option exponentiation.threshold 5000 in
theorem theta_half_period_power :
    (2 : ZMod 164365) ^ 2310 = 32874 ∧ (2 : ZMod 164365) ^ 2310 ≠ 1 := by
  constructor
  · exact_mod_cast (ZMod.natCast_eq_natCast_iff (2 ^ 2310) 32874 164365).mpr
      (by decide +kernel)
  · exact mod_pow_countercertificate _ _ (by decide +kernel)

def gouldState (n : ℕ) : ℕ × ℕ :=
  Nat.binaryRec (1, 0) (fun b _ s =>
    if b then (2*s.1, 3*s.2+s.1) else (s.1, 3*s.2)) n

theorem gould_even_step (n : ℕ) :
    gouldState (2*n) = ((gouldState n).1, 3 * (gouldState n).2) := by
  change gouldState (Nat.bit false n) = _
  unfold gouldState
  rw [Nat.binaryRec_eq false n (Or.inl rfl)]
  rfl

theorem gould_odd_step (n : ℕ) :
    gouldState (2*n+1) = (2 * (gouldState n).1, 3 * (gouldState n).2 + (gouldState n).1) := by
  change gouldState (Nat.bit true n) = _
  unfold gouldState
  rw [Nat.binaryRec_eq true n (Or.inl rfl)]
  rfl

theorem gould_commutator {F : Type*} [Field F] (h2 : (2 : F) ≠ 0) (h3 : (3 : F) ≠ 0)
    (g h : F) :
    let L := fun (g,h) => (g, 3*h)
    let R := fun (g,h) => (2*g, 3*h+g)
    let Li := fun (g,h) => (g, h/3)
    let Ri := fun (g,h) => (g/2, (h-g/2)/3)
    L (R (Li (Ri (g,h)))) = (g,h+g) := by
  dsimp
  congr 1
  · field_simp
  · field_simp
    ring

end EulerAndGould

section GouldValuation

private theorem gould_first_unit (n : ℕ) : ¬ 3 ∣ (gouldState n).1 := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    rcases Nat.even_or_odd n with ⟨k, hk⟩ | ⟨k, hk⟩
    · by_cases h : k = 0
      · subst k; subst n; decide
      · have hn : n = 2 * k := by omega
        rw [hn, gould_even_step]
        exact ih k (by omega)
    · have hn : n = 2 * k + 1 := by omega
      rw [hn, gould_odd_step]
      intro h
      exact ((primeThree.out.dvd_mul.mp h).resolve_left (by decide)) |> ih k (by omega)

theorem gould_height_is_prefix_sum (n : ℕ) :
    (gouldState n).2 = ∑ i ∈ range n, (gouldState i).1 := by
  have pair (k : ℕ) :
      (∑ i ∈ range (2*k), (gouldState i).1) = 3 * ∑ i ∈ range k, (gouldState i).1 := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [show 2*(k+1) = 2*k+1+1 by omega, sum_range_succ, sum_range_succ, ih,
        sum_range_succ, gould_even_step, gould_odd_step]
      simp only
      ring
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    rcases Nat.even_or_odd n with ⟨k, hk⟩ | ⟨k, hk⟩
    · by_cases h : k = 0
      · subst k; subst n; rfl
      · have hn : n = 2 * k := by omega
        rw [hn, gould_even_step, pair]
        exact congrArg (3 * ·) (ih k (by omega))
    · have hn : n = 2 * k + 1 := by omega
      rw [hn, gould_odd_step, sum_range_succ, pair, ih k (by omega), gould_even_step]

theorem gould_valuation (j : ℕ) (hj : j ≠ 0) :
    multiplicity 3 (gouldState j).2 = multiplicity 2 j := by
  have hpos {n : ℕ} (hn : n ≠ 0) : (gouldState n).2 ≠ 0 := by
    rw [gould_height_is_prefix_sum]
    have h := single_le_sum (f := fun i => (gouldState i).1)
      (fun i _ => Nat.zero_le _) (mem_range.mpr (Nat.pos_of_ne_zero hn))
    change 1 ≤ _ at h
    omega
  induction j using Nat.strong_induction_on with
  | ind j ih =>
    rcases Nat.even_or_odd j with ⟨k, hk⟩ | ⟨k, hk⟩
    · have hn : j = 2 * k := by omega
      have hk' : k ≠ 0 := by omega
      rw [hn, gould_even_step]
      change multiplicity 3 (3 * (gouldState k).2) = multiplicity 2 (2 * k)
      rw [Nat.multiplicity_mul (by decide : 3 ≠ 0) (hpos hk'),
        Nat.multiplicity_mul (by decide : 2 ≠ 0) hk',
        Nat.Prime.multiplicity_self, Nat.Prime.multiplicity_self, ih k (by omega) hk']
    · have hn : j = 2 * k + 1 := by omega
      rw [hn, gould_odd_step]
      rw [multiplicity_eq_zero_of_not_dvd (show ¬ 3 ∣ 3 * (gouldState k).2 + (gouldState k).1 by
        have := gould_first_unit k
        omega), multiplicity_eq_zero_of_not_dvd (by omega : ¬ 2 ∣ 2*k+1)]

end GouldValuation

section AlgebraicClock

open Polynomial IntermediateField

theorem clock_eisenstein {r : ℕ} (hr : r ≠ 0) :
    Irreducible (X ^ r - C (2 : ℚ)) := by
  have hm := monic_X_pow_sub_C (2 : ℤ) hr
  have hd : (X ^ r - C (2 : ℤ)).degree = (r : WithBot ℕ) := by
    rw [degree_eq_natDegree hm.ne_zero, natDegree_X_pow_sub_C]
  have h : Irreducible (X ^ r - C (2 : ℤ)) := by
    apply irreducible_of_eisenstein_criterion
      ((Ideal.span_singleton_prime (by decide : (2 : ℤ) ≠ 0)).mpr Int.prime_two)
    · rw [hm.leadingCoeff, Ideal.mem_span_singleton]; decide
    · intro k hk
      rw [hd, Nat.cast_lt] at hk
      rw [coeff_sub, coeff_X_pow, ite_eq_right (by omega : k ≠ r)]
      by_cases h : k = 0
      · subst k; simp
      · simp [h]
    · rw [hd]; exact_mod_cast Nat.pos_of_ne_zero hr
    · rw [Ideal.span_singleton_pow, Ideal.mem_span_singleton, coeff_sub, coeff_X_pow,
        ite_eq_right (Ne.symm hr), coeff_C_zero]
      decide
    · exact hm.isPrimitive
  have hh := hm.irreducible_iff_irreducible_map_fraction_map (K := ℚ) |>.mp h
  rw [Polynomial.map_sub, Polynomial.map_pow, map_X, map_C] at hh
  exact hh

theorem clock_root_minpoly {r : ℕ} (hr : r ≠ 0) {x : ℝ} (hx : x ^ r = 2) :
    minpoly ℚ x = X ^ r - C 2 := by
  symm
  apply minpoly.eq_of_irreducible_of_monic (clock_eisenstein hr) _ (monic_X_pow_sub_C _ hr)
  simp [hx]

/-- For the positive real root x of x^r=2, this is 1−2^−(1+1/r).
The statement also holds for any other real root of the same polynomial. -/
theorem clock_frequency_minpoly {r : ℕ} (hr : r ≠ 0) {x : ℝ} (hx : x ^ r = 2) :
    minpoly ℚ (1 - (2*x)⁻¹) =
      (X - 1) ^ r - C ((-1 : ℚ) ^ r / 2 ^ (r + 1)) := by
  let y : ℝ := 1 - (2*x)⁻¹
  let p : ℚ[X] := (X - 1) ^ r - C ((-1 : ℚ) ^ r / 2 ^ (r + 1))
  change minpoly ℚ y = p
  have ha : (aeval y) p = 0 := by
    simp [p]
    have he : y - 1 = -1 * (2*x)⁻¹ := by dsimp [y]; ring
    rw [he, mul_pow, inv_pow, mul_pow, hx, pow_succ, div_eq_mul_inv]
    ring
  have hcomp : (X - 1 : ℚ[X]).Monic := monic_X_sub_C 1
  have hpdeg : ((X - 1 : ℚ[X]) ^ r).natDegree = r := by
    change ((X - C 1 : ℚ[X]) ^ r).natDegree = r
    rw [natDegree_pow, natDegree_X_sub_C, mul_one]
  have hm : p.Monic := by
    apply (hcomp.pow r).sub_of_left
    rw [degree_eq_natDegree (hcomp.pow r).ne_zero, hpdeg]
    exact lt_of_le_of_lt degree_C_le (by exact_mod_cast Nat.pos_of_ne_zero hr)
  have hd : p.natDegree = r := by
    dsimp [p]
    rw [natDegree_sub_eq_left_of_natDegree_lt (by simpa [hpdeg] using Nat.pos_of_ne_zero hr),
      hpdeg]
  have hxi : IsIntegral ℚ x :=
    ⟨X ^ r - C 2, monic_X_pow_sub_C _ hr, by simp [hx]⟩
  have hyi : IsIntegral ℚ y := ⟨p, hm, ha⟩
  have hsame : ℚ⟮x⟯ = ℚ⟮y⟯ := by
    apply le_antisymm
    · apply adjoin_simple_le_iff.mpr
      have hmem : y ∈ ℚ⟮y⟯ := mem_adjoin_simple_self ℚ y
      have hy : (1 - y)⁻¹ / 2 = x := by
        have he : 1 - y = (2*x)⁻¹ := by dsimp [y]; ring
        rw [he, inv_inv]
        ring
      rw [← hy]
      exact (ℚ⟮y⟯).div_mem ((ℚ⟮y⟯).inv_mem ((ℚ⟮y⟯).sub_mem (one_mem _) hmem))
        (by simp)
    · apply adjoin_simple_le_iff.mpr
      exact (ℚ⟮x⟯).sub_mem (one_mem _) ((ℚ⟮x⟯).inv_mem ((ℚ⟮x⟯).mul_mem
        (by simp) (mem_adjoin_simple_self ℚ x)))
  have he := IntermediateField.adjoin.finrank hxi
  rw [hsame, IntermediateField.adjoin.finrank hyi, clock_root_minpoly hr hx,
    natDegree_X_pow_sub_C] at he
  exact (eq_of_monic_of_dvd_of_natDegree_le (minpoly.monic hyi) hm (minpoly.dvd ℚ y ha)
    (by omega)).symm

end AlgebraicClock

section OctalPacket

/-- Optimal prices of one signed octal digit, indexed by its magnitude. -/
def octalNegativeDigitPrice (a : ℕ) : ℕ := [0, 6, 5, 4, 3, 9, 8, 14][a]?.getD 0

/-- Least cost on the signed octal digit alphabet. At a nonzero residue the
two possible lowest digits are `-a` and `8-a`, yielding the two branches. -/
def octalCost (n : ℕ) : ℕ :=
  if n = 0 then 0 else if n = 1 then 6 else
    let u := n / 8
    let a := n % 8
    if a = 0 then octalCost u else
      min (octalNegativeDigitPrice a + octalCost u) (8 - a + octalCost (u+1))
termination_by n
decreasing_by all_goals omega

private theorem octal_cost_zero : octalCost 0 = 0 := by rw [octalCost]; decide

private theorem octal_cost_one : octalCost 1 = 6 := by rw [octalCost]; decide

private theorem octal_cost_expand {n : ℕ} (hn : 1 < n) :
    octalCost n =
      if n % 8 = 0 then octalCost (n / 8) else
        min (octalNegativeDigitPrice (n % 8) + octalCost (n / 8))
          (8 - n % 8 + octalCost (n / 8 + 1)) := by
  rw [octalCost]
  simp [show n ≠ 0 by omega, show n ≠ 1 by omega]

private theorem octal_cost_multiple (u : ℕ) : octalCost (8*u) = octalCost u := by
  by_cases hu : u = 0
  · subst u; rfl
  rw [octal_cost_expand (by omega)]
  simp

theorem octal_cost_residue {u a : ℕ} (ha : 0 < a) (ha' : a < 8)
    (hn : 1 < 8*u+a) :
    octalCost (8*u+a) = min (octalNegativeDigitPrice a + octalCost u)
      (8-a+octalCost (u+1)) := by
  rw [octal_cost_expand hn, show (8*u+a) % 8 = a by omega,
    show (8*u+a) / 8 = u by omega, ite_eq_right (by omega)]

/-- Finite normalized signed octal encodings of a nonpositive integer.
Each constructor specifies the magnitude and cost of its low digit. -/
inductive OctalEncoding : ℕ → ℕ → Prop
  | empty : OctalEncoding 0 0
  | zero {u k} : OctalEncoding u k → OctalEncoding (8*u) k
  | negative {u k a} : 0 < a → a < 8 → OctalEncoding u k →
      OctalEncoding (8*u+a) (octalNegativeDigitPrice a+k)
  | positive {u k a} : 0 < a → a < 8 → OctalEncoding (u+1) k →
      OctalEncoding (8*u+a) (8-a+k)

theorem octal_cost_optimal (n : ℕ) :
    OctalEncoding n (octalCost n) ∧ ∀ k, OctalEncoding n k → octalCost n ≤ k := by
  constructor
  · induction n using Nat.strong_induction_on with
    | ind n ih =>
      by_cases hs : n ≤ 1
      · interval_cases n
        · rw [octal_cost_zero]
          exact OctalEncoding.empty
        · rw [octal_cost_one]
          exact OctalEncoding.negative (u := 0) (a := 1) (by decide) (by decide)
            OctalEncoding.empty
      · let u := n / 8
        let a := n % 8
        have hn : n = 8*u+a := by dsimp [u,a]; omega
        have hu : u < n := by dsimp [u]; omega
        have hu' : u+1 < n := by dsimp [u]; omega
        have ha : a < 8 := by dsimp [a]; omega
        by_cases ha₀ : a = 0
        · rw [show n = 8*u by omega, octal_cost_multiple]
          exact OctalEncoding.zero (ih u hu)
        · rw [hn, octal_cost_residue (by omega) ha (by omega)]
          rcases le_total (octalNegativeDigitPrice a + octalCost u)
              (8-a+octalCost (u+1)) with h | h
          · rw [min_eq_left h]
            exact OctalEncoding.negative (by omega) ha (ih u hu)
          · rw [min_eq_right h]
            exact OctalEncoding.positive (by omega) ha (ih (u+1) hu')
  · intro k h
    induction h with
    | empty => rw [octal_cost_zero]
    | zero _ ih => rwa [octal_cost_multiple]
    | @negative u k a ha ha' _ ih =>
      by_cases hn : 1 < 8*u+a
      · exact (octal_cost_residue ha ha' hn).le.trans
          ((min_le_left _ _).trans (Nat.add_le_add_left ih _))
      · obtain ⟨rfl, rfl⟩ : u = 0 ∧ a = 1 := by omega
        rw [show 8*0+1 = 1 by decide, octal_cost_one]
        change 6 ≤ 6+k
        omega
    | @positive u k a ha ha' _ ih =>
      by_cases hn : 1 < 8*u+a
      · exact (octal_cost_residue ha ha' hn).le.trans
          ((min_le_right _ _).trans (Nat.add_le_add_left ih _))
      · obtain ⟨rfl, rfl⟩ : u = 0 ∧ a = 1 := by omega
        rw [show 8*0+1 = 1 by decide, octal_cost_one]
        change 6 ≤ 7+k
        omega

def octalDifference (u : ℕ) : ℤ := (octalCost (u+1) : ℤ) - octalCost u

theorem octal_append_zero (u : ℕ)
    (hd : octalDifference u = -1 ∨ octalDifference u = 6) :
    octalCost (8*u) = octalCost u ∧ octalDifference (8*u) = 6 := by
  refine ⟨octal_cost_multiple u, ?_⟩
  by_cases hu : u = 0
  · subst u
    decide +kernel
  · rw [octalDifference, octal_cost_multiple,
      octal_cost_residue (a := 1) (by decide) (by decide) (by omega)]
    change (↑(min (6 + octalCost u) (7 + octalCost (u+1))) : ℤ) - _ = _
    rcases hd with h | h <;> unfold octalDifference at h <;>
      rw [min_eq_left (by omega)] <;> omega

theorem octal_append_four (u : ℕ)
    (hd : octalDifference u = -1 ∨ octalDifference u = 6) :
    octalCost (8*u+4) = octalCost u + 3 ∧ octalDifference (8*u+4) = octalDifference u := by
  have h₄ := octal_cost_residue (u := u) (a := 4) (by decide) (by decide) (by omega)
  have h₅ := octal_cost_residue (u := u) (a := 5) (by decide) (by decide) (by omega)
  change octalCost (8*u+4) = min (3 + octalCost u) (4 + octalCost (u+1)) at h₄
  change octalCost (8*u+5) = min (9 + octalCost u) (3 + octalCost (u+1)) at h₅
  have hh₄ : octalCost (8*u+4) = 3 + octalCost u := by
    rcases hd with h | h <;> unfold octalDifference at h <;>
      rwa [min_eq_left (by omega)] at h₄
  have hh₅ : octalCost (8*u+5) = 3 + octalCost (u+1) := by
    rcases hd with h | h <;> unfold octalDifference at h <;>
      rwa [min_eq_right (by omega)] at h₅
  refine ⟨by omega, ?_⟩
  unfold octalDifference
  rw [show 8*u+4+1 = 8*u+5 by omega, hh₄, hh₅]
  omega

/-- Lower digit choices are listed from the top down. Each true choice adds
the source of magnitude four at the next lower octal position. -/
def octalSubsetMagnitude (top : Fin 4) (lower : List Bool) : ℕ :=
  lower.foldl (fun u chosen => 8*u + if chosen then 4 else 0) (4 * top)

theorem octal_subset_cost_state (top : Fin 4) (lower : List Bool) :
    octalCost (octalSubsetMagnitude top lower) =
      3 * (top.val + (lower.filter id).length) ∧
    octalDifference (octalSubsetMagnitude top lower) =
      if top.val = 3 ∧ lower.all id then -1 else 6 := by
  induction lower using List.reverseRecOn with
  | nil => fin_cases top <;> decide +kernel
  | append_singleton lower b ih =>
    obtain ⟨hc, hd⟩ := ih
    have hh : octalDifference (octalSubsetMagnitude top lower) = -1 ∨
        octalDifference (octalSubsetMagnitude top lower) = 6 := by
      rw [hd]; split <;> simp
    cases b
    · have hz := octal_append_zero _ hh
      rw [hc] at hz
      simpa [octalSubsetMagnitude, List.foldl_append] using hz
    · have hf := octal_append_four _ hh
      rw [hc, hd] at hf
      simpa [octalSubsetMagnitude, List.foldl_append, Nat.mul_add, Nat.add_assoc] using hf

/-- A subset has a seven-unit saving exactly when it includes the phase-zero
unit, all lower phase-two units, and all three of the top units. -/
theorem octal_packet_saving (top : Fin 4) (lower : List Bool) (one : Bool) :
    octalCost (octalSubsetMagnitude top lower + if one then 1 else 0) +
      (if one ∧ top.val = 3 ∧ lower.all id then 7 else 0) =
      3 * (top.val + (lower.filter id).length) + if one then 6 else 0 := by
  obtain ⟨hc, hd⟩ := octal_subset_cost_state top lower
  cases one
  · simp [hc]
  · simp only [ite_true, true_and]
    unfold octalDifference at hd
    by_cases hh : top.val = 3 ∧ lower.all id
    · simp only [ite_eq_left hh] at hd ⊢
      omega
    · simp only [ite_eq_right hh] at hd ⊢
      omega

theorem octal_full_packet_saves_seven (L : ℕ) :
    3 * (L+3) + 6 - octalCost (octalSubsetMagnitude 3 (List.replicate L true) + 1) = 7 := by
  have hall : (List.replicate L true).all id = true := by
    induction L <;> simp_all [List.replicate_succ]
  have hcount : ((List.replicate L true).filter id).length = L := by simp
  have h := octal_packet_saving (3 : Fin 4) (List.replicate L true) true
  rw [hcount, hall] at h
  change octalCost (octalSubsetMagnitude 3 (List.replicate L true) + 1) + 7 = 3 * (3 + L) + 6 at h
  omega

end OctalPacket

section RudinShapiro

/-- The two Rudin–Shapiro bit recurrences force the parity of any
constant four-bit run to match its modulo-two scaling carry. -/
theorem rudin_shapiro_constant_run_carry (bit : ℕ → ℕ)
    (hbit : ∀ n, bit n < 2)
    (heven : ∀ n, bit (2*n) = bit n)
    (hodd : ∀ n, bit (2*n+1) = (bit n + n % 2) % 2)
    (n v : ℕ) (run : ∀ i < 4, bit (n+i) = v) :
    (if n % 2 = 0 then n / 4 else n / 4 + bit (n / 2)) % 2 = v := by
  let m := n / 2
  have h₀ := run 0 (by decide)
  have h₁ := run 1 (by decide)
  have h₂ := run 2 (by decide)
  have h₃ := run 3 (by decide)
  have hv : v < 2 := h₀ ▸ hbit (n+0)
  by_cases hn : n % 2 = 0
  · have hn' : n = 2*m := by dsimp [m]; omega
    rw [show n+0 = 2*m by omega, heven] at h₀
    rw [show n+1 = 2*m+1 by omega, hodd] at h₁
    rw [show n+2 = 2*(m+1) by omega, heven] at h₂
    rw [show n+3 = 2*(m+1)+1 by omega, hodd] at h₃
    omega
  · rw [ite_eq_right hn]
    have hn' : n = 2*m+1 := by dsimp [m]; omega
    rw [show n+0 = 2*m+1 by omega, hodd] at h₀
    rw [show n+1 = 2*(m+1) by omega, heven] at h₁
    rw [show n+2 = 2*(m+1)+1 by omega, hodd] at h₂
    rw [show n+3 = 2*(m+2) by omega, heven] at h₃
    have hm : m % 2 = 1 := by omega
    let q := m / 2
    have hm' : m = 2*q+1 := by dsimp [q]; omega
    rw [show m+1 = 2*(q+1) by omega, heven] at h₁
    rw [show m+2 = 2*(q+1)+1 by omega, hodd] at h₃
    have hq : q % 2 = 1 := by omega
    have hnq : n/4 = q := by dsimp [q,m]; omega
    change (n/4 + bit m) % 2 = v
    rw [hnq]
    omega

theorem rudin_shapiro_forbidden_scaled_runs (bit : ℕ → ℕ)
    (hbit : ∀ n, bit n < 2)
    (heven : ∀ n, bit (2*n) = bit n)
    (hodd : ∀ n, bit (2*n+1) = (bit n + n % 2) % 2)
    (n : ℕ) :
    let R := (if n % 2 = 0 then n / 4 else n / 4 + bit (n / 2)) % 2
    ¬ (R = 0 ∧ ∀ i < 4, bit (n+i) = 1) ∧
    ¬ (R = 1 ∧ ∀ i < 4, bit (n+i) = 0) := by
  dsimp
  constructor <;> rintro ⟨h, run⟩ <;>
    have hc := rudin_shapiro_constant_run_carry bit hbit heven hodd n _ run <;> omega

end RudinShapiro

section CarryCollision

variable {ι κ : Type*} [Fintype ι]

private theorem collision_l2 (f : ι → ℝ) :
    ‖(WithLp.toLp 2 f : EuclideanSpace ℝ ι)‖ = √(∑ i, f i ^ 2) := by
  rw [EuclideanSpace.norm_eq]
  simp [Real.norm_eq_abs, sq_abs]

/-- The square-root collision mass of translated carry slices is controlled
by Cauchy–Schwarz over the retained carries and the total discarded mass. -/
theorem collision_slice_bound (s : Finset κ) (slice : κ → ι → ℝ)
    (shift : κ → Equiv.Perm ι) (tail raw : ι → ℝ)
    (hpos : ∀ j ∈ s, ∀ i, 0 ≤ slice j i) (ht : ∀ i, 0 ≤ tail i)
    (hr : ∀ i, (∑ j ∈ s, slice j i) ≤ raw i) :
    √(∑ i, ((∑ j ∈ s, slice j (shift j i)) + tail i)^2) ≤
      √((s.card : ℝ) * ∑ i, (raw i)^2) + ∑ i, tail i := by
  classical
  let v : κ → EuclideanSpace ℝ ι := fun j => WithLp.toLp 2 (slice j ∘ shift j)
  let t : EuclideanSpace ℝ ι := WithLp.toLp 2 tail
  have hv : ∀ j, ‖v j‖ = √(∑ i, (slice j i)^2) := by
    intro j
    rw [show ‖v j‖ = _ from collision_l2 _]
    congr 1
    exact Fintype.sum_equiv (shift j) _ _ (fun _ => rfl)
  have he : ∀ j, ‖v j‖ ^ 2 = ∑ i, (slice j i)^2 := by
    intro j
    rw [hv, Real.sq_sqrt (by positivity)]
  have hpoint : (∑ j ∈ s, ‖v j‖ ^ 2) ≤ ∑ i, (raw i)^2 := by
    simp_rw [he]
    rw [sum_comm]
    apply sum_le_sum
    intro i _
    apply (sum_sq_le_sq_sum_of_nonneg (fun j hj => hpos j hj i)).trans
    exact pow_le_pow_left₀ (sum_nonneg fun j hj => hpos j hj i) (hr i) 2
  have hcs := sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) (fun j => ‖v j‖)
  simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at hcs
  have hsum : (∑ j ∈ s, ‖v j‖) ≤ √((s.card : ℝ) * ∑ i, (raw i)^2) := by
    apply le_trans ((Real.sqrt_sq (sum_nonneg fun _ _ => norm_nonneg _)).symm.le)
    exact Real.sqrt_le_sqrt (hcs.trans (mul_le_mul_of_nonneg_left hpoint (by positivity)))
  have ht' : ‖t‖ ≤ ∑ i, tail i := by
    change ‖(WithLp.toLp 2 tail : EuclideanSpace ℝ ι)‖ ≤ _
    rw [collision_l2, ← Real.sqrt_sq (sum_nonneg fun i _ => ht i)]
    exact Real.sqrt_le_sqrt (sum_sq_le_sq_sum_of_nonneg fun i _ => ht i)
  have heq : (WithLp.toLp 2 (fun i => (∑ j ∈ s, slice j (shift j i)) + tail i) :
      EuclideanSpace ℝ ι) = (∑ j ∈ s, v j) + t := by
    ext i
    simp [v, t, Function.comp_def]
  rw [← collision_l2, heq]
  exact (norm_add_le _ _).trans (add_le_add ((norm_sum_le _ _).trans hsum) ht')

end CarryCollision

section DigitBias

/-- The two frequency bounds follow from charging a possible loss only at
multiples of the radix, or a possible gain only at even increments. -/
theorem nonbinary_zero_bias {b c : ℕ} (hb : 3 ≤ b) (hc : 2 ≤ c) :
    1 / (b : ℚ) < 3/7 ∧
      3/7 ≤ ((c : ℚ)-1)/c - 1/((c : ℚ)*((c : ℚ)^b-1)) := by
  have hb' : (3 : ℚ) ≤ b := by exact_mod_cast hb
  have hc' : (2 : ℚ) ≤ c := by exact_mod_cast hc
  have hpow : (8 : ℚ) ≤ (c : ℚ)^b := by
    calc
      (8 : ℚ) = 2 ^ (3 : ℕ) := by norm_num
      _ ≤ (c : ℚ)^3 := pow_le_pow_left₀ (by norm_num) hc' _
      _ ≤ _ := pow_le_pow_right₀ (by linarith) hb
  have hden : (14 : ℚ) ≤ (c : ℚ) * ((c : ℚ)^b-1) := by
    nlinarith [mul_nonneg (show 0 ≤ (c : ℚ)-2 by linarith)
      (show 0 ≤ (c : ℚ)^b-8 by linarith)]
  constructor
  · apply (div_lt_iff₀ (show 0 < (b : ℚ) by linarith)).mpr
    linarith
  · have h₁ : 1/2 ≤ ((c : ℚ)-1)/c := by
      apply (le_div_iff₀ (show 0 < (c : ℚ) by linarith)).mpr
      linarith
    have h₂ : 1/((c : ℚ)*((c : ℚ)^b-1)) ≤ 1/14 :=
      one_div_le_one_div_of_le (by norm_num) hden
    linarith

theorem binary_higher_clock_one_bias {c : ℕ} (hc : 3 ≤ c) :
    1/(c : ℚ) + 1/((c : ℚ)*((c : ℚ)^2-1)) ≤ 3/8 ∧ (3/8 : ℚ) < 1/2 := by
  have hc' : (3 : ℚ) ≤ c := by exact_mod_cast hc
  have hsq : (9 : ℚ) ≤ (c : ℚ)^2 := by nlinarith
  have hden : (24 : ℚ) ≤ (c : ℚ)*((c : ℚ)^2-1) := by
    nlinarith [mul_nonneg (show 0 ≤ (c : ℚ)-3 by linarith)
      (show 0 ≤ (c : ℚ)^2-9 by linarith)]
  have h₁ : 1/(c : ℚ) ≤ 1/3 := one_div_le_one_div_of_le (by norm_num) hc'
  have h₂ : 1/((c : ℚ)*((c : ℚ)^2-1)) ≤ 1/24 :=
    one_div_le_one_div_of_le (by norm_num) hden
  constructor <;> linarith

noncomputable def binaryTrailing (k : ℕ) : ℕ := multiplicity 2 (incrementPrefix 2 2 k + 1)

def binaryTrailingEight (k : ℕ) : ℕ := [1, 0, 3, 0, 1, 0, 2, 0][k]?.getD 0

set_option maxRecDepth 8192 in
theorem binary_trailing_eight (k : Fin 8) :
    binaryTrailing k = binaryTrailingEight k := by
  have cert : ∀ j : Fin 8,
      2 ^ binaryTrailingEight j ∣ incrementPrefix 2 2 j + 1 ∧
      ¬ 2 ^ (binaryTrailingEight j + 1) ∣ incrementPrefix 2 2 j + 1 := by
    decide +kernel
  obtain ⟨h, h'⟩ := cert k
  have hn : incrementPrefix 2 2 k + 1 ≠ 0 := by omega
  rw [Nat.pow_dvd_iff_le_multiplicity primeTwo.out.ne_one hn] at h h'
  unfold binaryTrailing
  omega

/-- Eight exact ruler terms and `hrun` give a rational enclosure for each later
partial sum. For `k < N`, `hrun` uses the uniform run-length bound from Wave I
Theorem 3(d) (`notes/phase43/w1-wildcard-sonnet.md`) in the form
`binaryTrailing k ≤ k + 1`. The unconditional enclosure for the limiting binary
ones-frequency is a Lean-supported paper proof. -/
theorem binary_increment_frequency_enclosure (N : ℕ) (hN : 8 ≤ N)
    (hrun : ∀ k < N, binaryTrailing k ≤ k+1) :
    let p := 1 - (∑ k ∈ range N, (binaryTrailing k : ℚ) / 2^(k+1))/2
    (133/256 : ℚ) ≤ p ∧ p ≤ 69/128 := by
  let term := fun k => (binaryTrailing k : ℚ) / 2^(k+1)
  have h8 : (∑ k ∈ range 8, term k) = 59/64 := by
    have h : (∑ k ∈ range 8, term k) =
        ∑ k ∈ range 8, (binaryTrailingEight k : ℚ) / 2^(k+1) := by
      apply sum_congr rfl
      intro k hk
      dsimp [term]
      rw [show binaryTrailing k = binaryTrailingEight k from
        binary_trailing_eight ⟨k, mem_range.mp hk⟩]
    rw [h]
    norm_num [sum_range_succ, binaryTrailingEight]
  have hbound : (∑ k ∈ range N, term k) ≤ 59/64 + 10/256 - ((N : ℚ)+2)/2^N := by
    induction N, hN using Nat.le_induction with
    | base => rw [h8]; norm_num
    | succ k hk ih =>
      have hi := ih (fun j hj => hrun j (by omega))
      have ht : term k ≤ ((k : ℚ)+1)/2^(k+1) := by
        apply div_le_div_of_nonneg_right _ (by positivity)
        exact_mod_cast hrun k (by omega)
      rw [sum_range_succ]
      calc
        _ ≤ 59/64 + 10/256 - ((k : ℚ)+2)/2^k + ((k : ℚ)+1)/2^(k+1) :=
          add_le_add hi ht
        _ = _ := by push_cast; rw [pow_succ]; field_simp; ring
  have hlow : (59/64 : ℚ) ≤ ∑ k ∈ range N, term k := by
    rw [← h8]
    exact sum_le_sum_of_subset_of_nonneg (range_mono hN) (fun _ _ _ => by positivity)
  dsimp only
  change 133/256 ≤ 1 - (∑ k ∈ range N, term k)/2 ∧ _
  constructor <;> linarith [show 0 ≤ ((N : ℚ)+2)/2^N by positivity]

end DigitBias

section ActivePrefix

/-- Any integer head with the expected active terms and arbitrary lower
layers reduces to the two-ray calculation. -/
theorem binary_active_prefix_zero_valuation (head D lower : ℤ) (u : ℕ)
    (hD : ¬ (3 : ℤ) ∣ D) (two : Bool)
    (hh : (head : ZMod 3) = (3 * lower : ℤ) + (D : ZMod 3) *
      ((2 : ZMod 3)⁻¹ ^ (3 ^ u : ℕ) +
        if two then (2 : ZMod 3)⁻¹ ^ (2 * 3 ^ u : ℕ) * (2 : ZMod 3)⁻¹ else 0)) :
    ¬ (3 : ℤ) ∣ head ∧ padicValInt 3 head = 0 := by
  have hunit : ¬ (3 : ℤ) ∣ head := by
    apply binary_active_head_unit head D hD two
    have h₁ : ((2 : ZMod 3)⁻¹) ^ (3 ^ u : ℕ) = (2 : ZMod 3)⁻¹ := by
      simp
    rw [hh, h₁, ray_frobenius]
    simp only [Int.cast_mul, show ((3 : ℤ) : ZMod 3) = 0 by decide, zero_mul, zero_add,
      pow_succ (a := ((2 : ZMod 3)⁻¹)) 2]
  exact ⟨hunit, head_zero_valuation head hunit⟩

theorem ternary_active_prefix_zero_valuation (head D lower : ℤ) (u : ℕ)
    (hD : ¬ (5 : ℤ) ∣ D) (three : Bool)
    (hh : (head : ZMod 5) = (5 * lower : ℤ) + (D : ZMod 5) * 2 *
      ((3 : ZMod 5)⁻¹ ^ (5 ^ u : ℕ) +
        if three then (3 : ZMod 5)⁻¹ ^ (3 * 5 ^ u : ℕ) * (3 : ZMod 5)⁻¹ else 0)) :
    ¬ (5 : ℤ) ∣ head ∧ padicValInt 5 head = 0 := by
  have hunit : ¬ (5 : ℤ) ∣ head := by
    apply ternary_active_head_unit head D hD three
    have h₁ : ((3 : ZMod 5)⁻¹) ^ (5 ^ u : ℕ) = (3 : ZMod 5)⁻¹ := by
      simp
    rw [hh, h₁, ray_frobenius]
    simp only [Int.cast_mul, show ((5 : ℤ) : ZMod 5) = 0 by decide, zero_mul, zero_add,
      pow_succ (a := ((3 : ZMod 5)⁻¹)) 3]
  exact ⟨hunit, head_zero_valuation head hunit⟩

end ActivePrefix

section FurtherCertificates

/-- In the notation of the two-term expansion, only the original shell has
the small-exponent overlap correction. Multiplication by the common optimizing
length gives the exact coefficient and residual in each model. -/
theorem shell_second_order_numerators (T logT : ℝ) :
    (T^2-2*T*logT)*(T-2*logT) = T^3-4*T^2*logT+4*T*logT^2 ∧
    T^2*(T-2*logT) = T^3-2*T^2*logT := by
  constructor <;> ring

theorem increment_prefix_recursion (b c k : ℕ) :
    incrementPrefix b c (k + 1) =
      (∑ i ∈ range c, (blockBase b c k) ^ i) * incrementPrefix b c k + 1 := by
  rw [incrementPrefix, blockFactor]

/-- The finite reciprocal Fermat identity with the last partial-sum endpoint
written separately. -/
theorem binary_fermat_complement_finite (N : ℕ) :
    (∑ n ∈ range (N+1), 1 / ((2 : ℚ) ^ (2 ^ n : ℕ) + 1)) =
      1 - (∑ n ∈ range N, minusReciprocal 2 2 n) -
        2 / ((2 : ℚ) ^ (2 ^ (N+1) : ℕ) - 1) := by
  have h := fermat_reciprocal_finite (b := (2 : ℚ)) (by decide) (N+1)
  rw [sum_range_succ' (f := fun n => 1 / ((2 : ℚ) ^ (2 ^ n : ℕ) - 1)),
    show (2 : ℚ) / (2-1) = 2 by norm_num,
    show (1 : ℚ) / (2 ^ (2 ^ (0 : ℕ) : ℕ) - 1) = 1 by norm_num] at h
  simp only [minusReciprocal, blockBase, Nat.cast_pow, Nat.cast_ofNat]
  linarith

def octalSignedBit (digit : Fin 3) : ℤ :=
  if digit.val = 0 then -1 else if digit.val = 1 then 0 else 1

def octalLocalValue (x y z : Fin 3) : ℤ :=
  octalSignedBit x + 2 * octalSignedBit y + 4 * octalSignedBit z

def octalLocalBitCost (phase digit : Fin 3) : ℕ :=
  if digit.val = 1 then 0 else
    ArithmeticOptimization.octalPrice (digit.val == 0) phase

def octalLocalCost (x y z : Fin 3) : ℕ :=
  octalLocalBitCost 0 x + octalLocalBitCost 1 y + octalLocalBitCost 2 z

theorem octal_digit_certificate :
    (∀ a : Fin 8, ∃ x y z : Fin 3,
      octalLocalValue x y z = -(a.val : ℤ) ∧ octalLocalCost x y z = octalNegativeDigitPrice a) ∧
    (∀ a : Fin 8, ∃ x y z : Fin 3,
      octalLocalValue x y z = (a.val : ℤ) ∧ octalLocalCost x y z = a) ∧
    (∀ x y z : Fin 3, ∀ a : Fin 8,
      (octalLocalValue x y z = -(a.val : ℤ) → octalNegativeDigitPrice a ≤ octalLocalCost x y z) ∧
      (octalLocalValue x y z = (a.val : ℤ) → a.val ≤ octalLocalCost x y z)) := by
  decide +kernel

end FurtherCertificates


/-- Signed theta increment summed over the exact half-period.
The exponent is reduced using the order of two modulo 164365. -/
def thetaHalfDrift : ℕ :=
  ((List.range 2310).foldl (fun h n =>
    let t := (2 * 2 ^ (4620 - n*n % 4620)) % 164365
    (h + if n % 2 = 0 then t else 164365-t) % 164365) 0)

set_option maxRecDepth 16384 in
set_option maxHeartbeats 2000000 in
theorem theta_half_period_drift : thetaHalfDrift = 0 := by
  decide +kernel

end NormalityChecker.IntrinsicDiscovery
