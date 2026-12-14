import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic

/-!
# Phase 69 GoldCarry: the finite combinatorial core of Appendix B.3 (reviewer two)

Pure `ℕ`/`ℤ` statements, no extra hypotheses beyond those displayed:

* `threshold`      : weights `w 0 = 1`, `w (k+1) = 2·3^k` have `∑_{k≤K,3^k≤a} w k ≤ a`   (Appendix B.4 row 5)
* `weighted_count` : `∑_k w k · #{i ∈ range (M+1) : 3^k ≤ a i} ≤ ∑_i a i`
* `cover_card`     : the two-case cover (B.3, claim (2)): `|R| ≤ k|Q5| + |Q3||B_k|`
* `carry_sum`      : `2 ∑_{j≤M}|u j| ≤ 3|u M| + ∑_{1≤j≤M}|q j|` for `u(j+1)=3u j+q(j+1)`  (B.1)
* `step3`, `step4` : (3) and (4) from (1), (2) and the weighted count, in integer arithmetic
* `cK_three`, `cK_two`, `cK_closed` : `c_3 = 68`, `c_2 = 14`, `2 c_K + 3^K = 2K·3^K + 1`.
Not formalized here: the real-evaluation tail bound `|U_M| ≤ BL/2+3B²/4`, the mod-25 two-unit step, and
the Frobenius identification `A³V = (1+…+z⁴)H(z⁵)`.
-/

open Finset

namespace GoldCarry

def w : ℕ → ℕ
  | 0 => 1
  | (k + 1) => 2 * 3 ^ k

theorem sum_w (K : ℕ) : ∑ k ∈ range (K + 1), w k = 3 ^ K := by
  induction K with
  | zero => simp [w]
  | succ K ih =>
    rw [Finset.sum_range_succ, ih]; simp only [w]; ring

theorem threshold (a : ℕ) : ∀ K : ℕ,
    ∑ k ∈ range (K + 1), (if 3 ^ k ≤ a then w k else 0) ≤ a := by
  intro K
  induction K with
  | zero => by_cases h : 1 ≤ a <;> simp [w, h]
  | succ K ih =>
    by_cases h : 3 ^ (K + 1) ≤ a
    · have hall : ∀ k ∈ range (K + 2), (if 3 ^ k ≤ a then w k else 0) = w k := by
        intro k hk
        have : k ≤ K + 1 := by simpa [Nat.lt_succ_iff] using hk
        have : 3 ^ k ≤ 3 ^ (K + 1) := Nat.pow_le_pow_right (by norm_num) this
        simp [show 3 ^ k ≤ a by omega]
      rw [Finset.sum_congr rfl hall, sum_w]; exact h
    · rw [Finset.sum_range_succ]; simp [h]; exact ih

theorem weighted_count (a : ℕ → ℕ) (M K : ℕ) :
    ∑ k ∈ range (K + 1), w k * ((range (M + 1)).filter (fun i => 3 ^ k ≤ a i)).card
      ≤ ∑ i ∈ range (M + 1), a i := by
  have h1 : ∀ k, w k * ((range (M + 1)).filter (fun i => 3 ^ k ≤ a i)).card
      = ∑ i ∈ range (M + 1), (if 3 ^ k ≤ a i then w k else 0) := by
    intro k; rw [Finset.card_filter, Finset.mul_sum]; simp [mul_ite]
  simp_rw [h1]
  rw [Finset.sum_comm]
  exact Finset.sum_le_sum (fun i _ => threshold (a i) K)

/-- claim (2): positions are covered by shifted five-fold sums or by a triple sum plus a heavy carry index. -/
theorem cover_card (R Q5 Q3 Bk : Finset ℕ) (k : ℕ)
    (h : ∀ j ∈ R, (∃ t, 1 ≤ t ∧ t ≤ k ∧ j + t ∈ Q5) ∨ (∃ q ∈ Q3, ∃ i ∈ Bk, j + k = q + i)) :
    R.card ≤ k * Q5.card + Q3.card * Bk.card := by
  classical
  have hsub : R ⊆ (Icc 1 k).biUnion (fun t => Q5.image (fun x => x - t))
      ∪ (Q3 ×ˢ Bk).image (fun p => p.1 + p.2 - k) := by
    intro j hj
    rcases h j hj with ⟨t, ht1, htk, hq⟩ | ⟨q, hq, i, hi, hji⟩
    · refine Finset.mem_union_left _ (Finset.mem_biUnion.2 ⟨t, Finset.mem_Icc.2 ⟨ht1, htk⟩, ?_⟩)
      exact Finset.mem_image.2 ⟨j + t, hq, by omega⟩
    · refine Finset.mem_union_right _ (Finset.mem_image.2 ⟨(q, i), Finset.mem_product.2 ⟨hq, hi⟩, ?_⟩)
      simp only; omega
  refine (Finset.card_le_card hsub).trans ((Finset.card_union_le _ _).trans (Nat.add_le_add ?_ ?_))
  · refine Finset.card_biUnion_le.trans ?_
    calc ∑ t ∈ Icc 1 k, (Q5.image (fun x => x - t)).card ≤ ∑ t ∈ Icc 1 k, Q5.card :=
          Finset.sum_le_sum (fun t _ => Finset.card_image_le)
      _ = k * Q5.card := by simp
  · exact Finset.card_image_le.trans (by simp [Finset.card_product])

theorem carry_sum (u q : ℕ → ℤ) (h : ∀ n, u (n + 1) = 3 * u n + q (n + 1)) (M : ℕ) :
    2 * ∑ j ∈ range (M + 1), |u j| ≤ 3 * |u M| + ∑ j ∈ Icc 1 M, |q j| := by
  induction M with
  | zero => simp; nlinarith [abs_nonneg (u 0)]
  | succ M ih =>
    have hb : 3 * |u M| ≤ |u (M + 1)| + |q (M + 1)| := by
      have : 3 * u M = u (M + 1) - q (M + 1) := by rw [h]; ring
      calc 3 * |u M| = |3 * u M| := by rw [abs_mul]; norm_num
        _ = |u (M + 1) - q (M + 1)| := by rw [this]
        _ ≤ |u (M + 1)| + |q (M + 1)| := abs_sub _ _
    rw [Finset.sum_range_succ, Finset.sum_Icc_succ_top (by omega)]
    linarith

/-- the weighted sum `c K = ∑ k w k` and its closed values -/
def cK (K : ℕ) : ℕ := ∑ k ∈ range (K + 1), k * w k
theorem cK_three : cK 3 = 68 := by decide
theorem cK_two : cK 2 = 14 := by decide
theorem cK_closed (K : ℕ) : 2 * cK K + 3 ^ K = 2 * K * 3 ^ K + 1 := by
  induction K with
  | zero => simp [cK, w]
  | succ K ih =>
    have e : cK (K + 1) = cK K + (K + 1) * (2 * 3 ^ K) := by
      unfold cK
      rw [Finset.sum_range_succ _ (K + 1)]
      simp [w]
    rw [e, pow_succ]
    nlinarith [ih]

/-- (3): from (2) at every `k ≤ K` and the weighted count. -/
theorem step3 (K R P3 P5 v : ℕ) (Bk : ℕ → ℕ)
    (h2 : ∀ k ≤ K, R ≤ k * P5 + P3 * Bk k)
    (hw : ∑ k ∈ range (K + 1), w k * Bk k ≤ v) :
    3 ^ K * R ≤ cK K * P5 + P3 * v := by
  calc 3 ^ K * R = ∑ k ∈ range (K + 1), w k * R := by rw [← sum_w, Finset.sum_mul]
    _ ≤ ∑ k ∈ range (K + 1), w k * (k * P5 + P3 * Bk k) :=
        Finset.sum_le_sum (fun k hk => Nat.mul_le_mul_left _ (h2 k (by simp at hk; omega)))
    _ = cK K * P5 + P3 * ∑ k ∈ range (K + 1), w k * Bk k := by
        simp only [cK, Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl (fun k _ => by ring)
    _ ≤ cK K * P5 + P3 * v := by gcongr

/-- (4): the finite target. `h1` is `2n ≤ 6 + 10v + sR`, i.e. (1). -/
theorem step4 (K n s R P3 P5 v : ℕ) (h1 : 2 * n ≤ 6 + 10 * v + s * R)
    (h3 : 3 ^ K * R ≤ cK K * P5 + P3 * v) :
    2 * 3 ^ K * n ≤ 2 * 3 ^ K * (3 + 5 * v) + s * (cK K * P5 + P3 * v) := by
  calc 2 * 3 ^ K * n = 3 ^ K * (2 * n) := by ring
    _ ≤ 3 ^ K * (6 + 10 * v + s * R) := Nat.mul_le_mul_left _ h1
    _ = 2 * 3 ^ K * (3 + 5 * v) + s * (3 ^ K * R) := by ring
    _ ≤ _ := by gcongr

/-- End-to-end: (1) + (2) + weighted count give (4). -/
theorem finite_target (K n s R P3 P5 v : ℕ) (Bk : ℕ → ℕ) (h1 : 2 * n ≤ 6 + 10 * v + s * R)
    (h2 : ∀ k ≤ K, R ≤ k * P5 + P3 * Bk k) (hw : ∑ k ∈ range (K + 1), w k * Bk k ≤ v) :
    2 * 3 ^ K * n ≤ 2 * 3 ^ K * (3 + 5 * v) + s * (cK K * P5 + P3 * v) :=
  step4 K n s R P3 P5 v h1 (step3 K R P3 P5 v Bk h2 hw)

end GoldCarry
