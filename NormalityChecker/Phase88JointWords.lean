module

public import NormalityChecker.Phase88JointNormal
public import NormalityChecker.Phase88BoxesWords

/-! # Simultaneous boxes and digit words of X, X² and X³

`X` is the class-zero value of the single selector `jointLabels`. Its mixed Fourier
limits (`joint_fourier`, `triple_fourier`) are fed to the finite-dimensional Weyl
criterion. No hypothesis is left over, and neither `X` nor the selector depends on
the base, the box or the words. -/
@[expose] public section
set_option autoImplicit false
noncomputable section
open Finset Filter Topology

namespace NormalityChecker.Phase88Joint
open Phase88Boxes SimpleNormalityKernel

/-- Joint uniformity in any finite dimension, read on the digits. The words may have
different lengths, zero included, and all begin at the same position. -/
theorem words_of_jointUniform {b d : ℕ} (hb : 2 ≤ b) {x : Fin d → ℝ} (H : JointUniform b x)
    (k v : Fin d → ℕ) (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ i, wordAt b (k i) (x i) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) := by
  have hb' : (0 : ℝ) < b := by exact_mod_cast (by omega : 0 < b)
  have cyl (n : ℕ) (i : Fin d) : wordAt b (k i) (x i) n = v i ↔
      v i / (b : ℝ) ^ k i ≤ shift b (x i) n ∧
        shift b (x i) n < (v i + 1) / (b : ℝ) ^ k i := by
    have hj := pow_pos hb' (k i)
    have hs : 0 ≤ shift b (x i) n := Int.fract_nonneg _
    rw [wordAt, Nat.floor_eq_iff (mul_nonneg hj.le hs), div_le_iff₀ hj,
      lt_div_iff₀ hj, mul_comm (shift b (x i) n)]
  have R := H (fun i => v i / (b : ℝ) ^ k i) (fun i => (v i + 1) / (b : ℝ) ^ k i)
    (fun i => by positivity) (fun i => by gcongr; linarith)
    (fun i => (div_le_one (pow_pos hb' _)).mpr (by exact_mod_cast hv i))
  have width : (∏ i, (((v i : ℝ) + 1) / (b : ℝ) ^ k i - v i / (b : ℝ) ^ k i)) =
      1 / (b : ℝ) ^ ∑ i, k i := by
    rw [← prod_pow_eq_pow_sum, one_div, ← prod_inv_distrib]
    exact prod_congr rfl fun i _ => by ring
  rw [width] at R
  refine R.congr fun N => ?_
  simp only [rectangleFrequency, cyl]

/-! ## The pair -/

theorem pair_normal (b : ℕ) (hb : 2 ≤ b) : PairNormalIn b X (X ^ 2) :=
  pairNormalIn_of_factored_weyl hb X (X ^ 2) (joint_fourier b hb)

/-- **Joint boxes for X and X².** In every base the fractional parts of `bⁿX` and
`bⁿX²` lie together in each half-open box with its area as limiting frequency. -/
theorem pair_box (b : ℕ) (hb : 2 ≤ b) {a c a' c' : ℝ}
    (ha : 0 ≤ a) (hac : a ≤ c) (hc : c ≤ 1) (ha' : 0 ≤ a') (hac' : a' ≤ c') (hc' : c' ≤ 1) :
    Tendsto (fun N : ℕ => (((range N).filter (fun n =>
        (a ≤ Int.fract ((b : ℝ) ^ n * X) ∧ Int.fract ((b : ℝ) ^ n * X) < c) ∧
        a' ≤ Int.fract ((b : ℝ) ^ n * X ^ 2) ∧
          Int.fract ((b : ℝ) ^ n * X ^ 2) < c')).card : ℝ) / N)
      atTop (𝓝 ((c - a) * (c' - a'))) :=
  box_of_weyl (fun n => (b : ℝ) ^ n * X) (fun n => (b : ℝ) ^ n * X ^ 2)
    (fun h k hk => by simpa only [mul_add, mul_left_comm] using joint_fourier b hb h k hk)
    ha hac hc ha' hac' hc'

/-- **Joint digit words for X and X².** Each word of length `k` in `X` and each word of
length `l` in `X²` begin at a common position with limiting frequency `b⁻⁽ᵏ⁺ˡ⁾`. -/
theorem pair_words (b : ℕ) (hb : 2 ≤ b) {k l v w : ℕ} (hv : v < b ^ k) (hw : w < b ^ l) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => wordAt b k X n = v ∧ wordAt b l (X ^ 2) n = w)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ (k + l))) := by
  simpa only [pow_add, one_div_mul_one_div] using (pair_normal b hb).words hv hw

/-! ## The triple -/

theorem triple_uniform (b : ℕ) (hb : 2 ≤ b) : JointUniform b ![X, X ^ 2, X ^ 3] := by
  refine jointUniform_of_weyl _ fun t ht => ?_
  have h : t 0 ≠ 0 ∨ t 1 ≠ 0 ∨ t 2 ≠ 0 := by
    by_contra! e
    exact ht (funext (Fin.forall_fin_succ.mpr ⟨e.1, Fin.forall_fin_two.mpr e.2⟩))
  simpa [Fin.sum_univ_three, mul_add, mul_left_comm] using triple_fourier b hb _ _ _ h

/-- **Joint boxes for X, X² and X³**, with volume as limiting frequency in every base. -/
theorem triple_box (b : ℕ) (hb : 2 ≤ b) {a₁ c₁ a₂ c₂ a₃ c₃ : ℝ}
    (ha₁ : 0 ≤ a₁) (h₁ : a₁ ≤ c₁) (hc₁ : c₁ ≤ 1) (ha₂ : 0 ≤ a₂) (h₂ : a₂ ≤ c₂) (hc₂ : c₂ ≤ 1)
    (ha₃ : 0 ≤ a₃) (h₃ : a₃ ≤ c₃) (hc₃ : c₃ ≤ 1) :
    Tendsto (fun N : ℕ => (((range N).filter (fun n =>
        (a₁ ≤ Int.fract ((b : ℝ) ^ n * X) ∧ Int.fract ((b : ℝ) ^ n * X) < c₁) ∧
        (a₂ ≤ Int.fract ((b : ℝ) ^ n * X ^ 2) ∧ Int.fract ((b : ℝ) ^ n * X ^ 2) < c₂) ∧
        a₃ ≤ Int.fract ((b : ℝ) ^ n * X ^ 3) ∧
          Int.fract ((b : ℝ) ^ n * X ^ 3) < c₃)).card : ℝ) / N)
      atTop (𝓝 ((c₁ - a₁) * (c₂ - a₂) * (c₃ - a₃))) := by
  have R := triple_uniform b hb ![a₁, a₂, a₃] ![c₁, c₂, c₃]
    (by simp [Fin.forall_fin_succ, ha₁, ha₂, ha₃]) (by simp [Fin.forall_fin_succ, h₁, h₂, h₃])
    (by simp [Fin.forall_fin_succ, hc₁, hc₂, hc₃])
  simp only [Fin.prod_univ_three] at R
  refine R.congr fun N => ?_
  simp [rectangleFrequency, Fin.forall_fin_succ, shift]

/-- **Joint digit words for X, X² and X³.** Words of lengths `k`, `l`, `m` in the three
expansions begin at a common position with limiting frequency `b⁻⁽ᵏ⁺ˡ⁺ᵐ⁾`. -/
theorem triple_words (b : ℕ) (hb : 2 ≤ b) {k l m u v w : ℕ}
    (hu : u < b ^ k) (hv : v < b ^ l) (hw : w < b ^ m) :
    Tendsto (fun N : ℕ => (((range N).filter (fun n => wordAt b k X n = u ∧
        wordAt b l (X ^ 2) n = v ∧ wordAt b m (X ^ 3) n = w)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ (k + l + m))) := by
  have R := words_of_jointUniform hb (triple_uniform b hb) ![k, l, m] ![u, v, w]
    (by simp [Fin.forall_fin_succ, hu, hv, hw])
  simpa [Fin.sum_univ_three, Fin.forall_fin_succ] using R

/-- The triple word law with the constant written out as its series. The one function
`jointLabels` stands outside every quantifier over bases, lengths and words. -/
theorem selector_words (x : ℝ)
    (hx : x = ∑' m : ℕ, if m % 2 = 1 ∧ jointLabels m = 0 then 2 / ((m : ℝ) * 3 ^ m) else 0) :
    ∀ b : ℕ, 2 ≤ b → ∀ k l m u v w : ℕ, u < b ^ k → v < b ^ l → w < b ^ m →
      Tendsto (fun N : ℕ => (((range N).filter (fun n => wordAt b k x n = u ∧
          wordAt b l (x ^ 2) n = v ∧ wordAt b m (x ^ 3) n = w)).card : ℝ) / N)
        atTop (𝓝 (1 / (b : ℝ) ^ (k + l + m))) := by
  obtain rfl : x = X := hx.trans X_series.symm
  exact fun b hb _ _ _ _ _ _ hu hv hw => triple_words b hb hu hv hw

end NormalityChecker.Phase88Joint
