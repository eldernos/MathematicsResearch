module

public import NormalityChecker.Phase88Boxes
public import NormalityChecker.SimpleNormalityKernel

/-! # Paired radix words from joint Weyl convergence

`PairNormalIn` is the two-coordinate form of `NormalIn`, with the same integer
encoding of words and the same half-open cylinders. -/
@[expose] public section
set_option autoImplicit false
noncomputable section
open Finset Filter
open scoped Topology
namespace NormalityChecker.Phase88Boxes
open SimpleNormalityKernel

/-- At a common starting position, each length-`k` word of `x` and each length-`l`
word of `y` occur together with frequency `b⁻ᵏ b⁻ˡ`. Lengths may differ or be zero. -/
def PairNormalIn (b : ℕ) (x y : ℝ) : Prop :=
  2 ≤ b ∧ ∀ k l m m' : ℕ, m < b ^ k → m' < b ^ l →
    Tendsto (boxFrequency (shift b x) (shift b y)
        (m / (b : ℝ) ^ k) ((m + 1) / (b : ℝ) ^ k) (m' / (b : ℝ) ^ l) ((m' + 1) / (b : ℝ) ^ l))
      atTop (𝓝 (1 / (b : ℝ) ^ k * (1 / (b : ℝ) ^ l)))

/-- Joint Weyl convergence of the radix orbit gives every box, in the existing
finite-dimensional formulation `JointUniform`. -/
theorem jointUniform_of_weyl {b d : ℕ} (x : Fin d → ℝ)
    (H : ∀ t : Fin d → ℤ, t ≠ 0 →
      Tendsto (mean (fun n => phase (∑ i, (t i : ℝ) * ((b : ℝ) ^ n * x i)))) atTop (𝓝 0)) :
    JointUniform b x :=
  fun a c ha hac hc => rectangle_of_weyl (fun n i => (b : ℝ) ^ n * x i) H a c ha hac hc

/-- **The bridge.** Vanishing means at every nonzero integer pair give all paired words. -/
theorem pairNormalIn_of_weyl {b : ℕ} (hb : 2 ≤ b) (x y : ℝ)
    (H : ∀ h k : ℤ, h ≠ 0 ∨ k ≠ 0 →
      Tendsto (mean (fun n => phase (h * ((b : ℝ) ^ n * x) + k * ((b : ℝ) ^ n * y))))
        atTop (𝓝 0)) :
    PairNormalIn b x y := by
  refine ⟨hb, fun k l m m' hm hm' => ?_⟩
  have hb' : (0 : ℝ) < b := by exact_mod_cast (by omega : 0 < b)
  have width (j r : ℕ) : ((r : ℝ) + 1) / (b : ℝ) ^ j - r / (b : ℝ) ^ j = 1 / (b : ℝ) ^ j := by
    ring
  have top {j r : ℕ} (hr : r < b ^ j) : ((r : ℝ) + 1) / (b : ℝ) ^ j ≤ 1 :=
    (div_le_one (pow_pos hb' j)).mpr (by exact_mod_cast hr)
  have R := box_of_weyl (fun n => (b : ℝ) ^ n * x) (fun n => (b : ℝ) ^ n * y) H
    (a := m / (b : ℝ) ^ k) (c := (m + 1) / (b : ℝ) ^ k)
    (a' := m' / (b : ℝ) ^ l) (c' := (m' + 1) / (b : ℝ) ^ l)
    (by positivity) (by gcongr; linarith) (top hm) (by positivity) (by gcongr; linarith) (top hm')
  rwa [width, width] at R

/-- The same conclusion with the hypothesis in the factored form
`exp (2πi bⁿ (h x + k y))` in which the orbit sums are usually written. -/
theorem pairNormalIn_of_factored_weyl {b : ℕ} (hb : 2 ≤ b) (x y : ℝ)
    (H : ∀ h k : ℤ, h ≠ 0 ∨ k ≠ 0 →
      Tendsto (mean (fun n => phase ((b : ℝ) ^ n * (h * x + k * y)))) atTop (𝓝 0)) :
    PairNormalIn b x y :=
  pairNormalIn_of_weyl hb x y fun h k hk => by
    simpa only [mul_add, mul_left_comm] using H h k hk

/-- Literal words: `wordAt b k x n` is the integer read from the digits of `x`
at positions `n+1, …, n+k`. -/
theorem PairNormalIn.words {b : ℕ} {x y : ℝ} (P : PairNormalIn b x y) {k l m m' : ℕ}
    (hm : m < b ^ k) (hm' : m' < b ^ l) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => wordAt b k x n = m ∧ wordAt b l y n = m')).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ k * (1 / (b : ℝ) ^ l))) := by
  have hb' : (0 : ℝ) < b := by exact_mod_cast (by have := P.1; omega : 0 < b)
  have cyl (j r n : ℕ) (z : ℝ) : wordAt b j z n = r ↔
      r / (b : ℝ) ^ j ≤ shift b z n ∧ shift b z n < (r + 1) / (b : ℝ) ^ j := by
    have hj := pow_pos hb' j
    have hs : 0 ≤ shift b z n := Int.fract_nonneg _
    rw [wordAt, Nat.floor_eq_iff (mul_nonneg hj.le hs), div_le_iff₀ hj,
      lt_div_iff₀ hj, mul_comm (shift b z n)]
  simp only [cyl]
  exact P.2 k l m m' hm hm'

theorem PairNormalIn.symm {b : ℕ} {x y : ℝ} (P : PairNormalIn b x y) : PairNormalIn b y x := by
  refine ⟨P.1, fun k l m m' hm hm' => ?_⟩
  have h := P.2 l k m' m hm' hm
  rw [mul_comm] at h
  convert h using 1
  funext N
  exact congrArg (fun s : Finset ℕ => (s.card : ℝ) / N) (filter_congr fun _ _ => and_comm)

/-- The empty word in the second coordinate recovers normality of the first. -/
theorem PairNormalIn.left {b : ℕ} {x y : ℝ} (P : PairNormalIn b x y) : NormalIn b x := by
  refine ⟨P.1, fun k m _ hm => ?_⟩
  have h := P.2 k 0 m 0 hm (by simp)
  have unit (n : ℕ) : 0 ≤ shift b y n ∧ shift b y n < 1 :=
    ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩
  have e : boxFrequency (shift b x) (shift b y) (m / (b : ℝ) ^ k) ((m + 1) / (b : ℝ) ^ k)
      0 1 = frequency (shift b x) (m / (b : ℝ) ^ k) ((m + 1) / (b : ℝ) ^ k) := by
    funext N
    simp only [boxFrequency, frequency, unit, and_self, and_true]
  simpa [e] using h

theorem PairNormalIn.right {b : ℕ} {x y : ℝ} (P : PairNormalIn b x y) : NormalIn b y :=
  P.symm.left

/-- Control: equal coordinates never pass, even when both marginals are normal.
The paired digits `0` and `1` cannot occur together. -/
theorem not_pairNormalIn_self (b : ℕ) (x : ℝ) : ¬ PairNormalIn b x x := by
  intro P
  have hb := P.1
  have hb' : (0 : ℝ) < b := by exact_mod_cast (by omega : 0 < b)
  have h := P.words (k := 1) (l := 1) (m := 0) (m' := 1) (by simp; omega) (by simp; omega)
  have e (n : ℕ) : ¬ (wordAt b 1 x n = 0 ∧ wordAt b 1 x n = 1) := by omega
  simp only [e, filter_false, card_empty, Nat.cast_zero, zero_div] at h
  have := tendsto_nhds_unique h tendsto_const_nhds
  have hp : 0 < 1 / (b : ℝ) ^ 1 * (1 / (b : ℝ) ^ 1) := by positivity
  linarith

end NormalityChecker.Phase88Boxes
