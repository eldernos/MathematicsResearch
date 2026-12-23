module

public import NormalityChecker.Phase89JointNormal
public import NormalityChecker.Phase88JointWords

/-! Joint radix observations on the one class-zero value of the growing menu.
Only the dimension-independent conversion theorems are needed from Phase 88. -/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase89Joint
open Phase88Boxes SimpleNormalityKernel

theorem powers_uniform (b : ℕ) (hb : 2 ≤ b) (D : ℕ) :
    JointUniform b (fun i : Fin D => X^(i.val+1)) := by
  refine jointUniform_of_weyl _ fun t ht => ?_
  simpa only [mul_sum, mul_left_comm (t _ : ℝ)] using powers_fourier b hb t ht

theorem powers_box (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (a z : Fin D → ℝ)
    (ha : ∀ i, 0 ≤ a i) (haz : ∀ i, a i ≤ z i) (hz : ∀ i, z i ≤ 1) :
    Tendsto (fun N : ℕ => (((range N).filter (fun n => ∀ i,
        a i ≤ Int.fract ((b : ℝ)^n * X^(i.val+1)) ∧
        Int.fract ((b : ℝ)^n * X^(i.val+1)) < z i)).card : ℝ) / N)
      atTop (𝓝 (∏ i, (z i - a i))) := by
  refine (powers_uniform b hb D a z ha haz hz).congr fun N => ?_
  simp only [rectangleFrequency, shift]
  rfl

theorem powers_words (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (k v : Fin D → ℕ)
    (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ i, wordAt b (k i) (X^(i.val+1)) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) :=
  Phase88Joint.words_of_jointUniform hb (powers_uniform b hb D) k v hv

theorem fourth_uniform (b : ℕ) (hb : 2 ≤ b) :
    JointUniform b ![X, X^2, X^3, X^4] := by
  have he : (fun i : Fin 4 => X^(i.val+1)) = ![X, X^2, X^3, X^4] := by
    funext i
    fin_cases i <;> simp
  rw [← he]
  exact powers_uniform b hb 4

theorem fourth_words (b : ℕ) (hb : 2 ≤ b) {k l m p u v w y : ℕ}
    (hu : u < b^k) (hv : v < b^l) (hw : w < b^m) (hy : y < b^p) :
    Tendsto (fun N : ℕ => (((range N).filter (fun n => wordAt b k X n = u ∧
        wordAt b l (X^2) n = v ∧ wordAt b m (X^3) n = w ∧
        wordAt b p (X^4) n = y)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ (k + l + m + p))) := by
  have R := Phase88Joint.words_of_jointUniform hb (fourth_uniform b hb)
    ![k, l, m, p] ![u, v, w, y] (by simp [Fin.forall_fin_succ, hu, hv, hw, hy])
  simpa [Fin.sum_univ_succ, Fin.forall_fin_succ, add_assoc] using R

/-- With maximum word length L, count only starts fully inside N digits.
Taking L = 0 still tests just the first N positions. -/
theorem powers_inside (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (k v : Fin D → ℕ)
    (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range (N - (univ.sup k - 1))).filter
        (fun n => ∀ i, wordAt b (k i) (X^(i.val+1)) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) := by
  let l := univ.sup k - 1
  have h : Tendsto (fun N : ℕ => N - l) atTop atTop := by
    refine tendsto_atTop.2 fun a => ?_
    filter_upwards [eventually_ge_atTop (a+l)] with N hN
    omega
  have ht := (powers_words b hb k v hv).comp h
  have hr : Tendsto (fun N : ℕ => ((N-l : ℕ) : ℝ) / N) atTop (𝓝 1) := by
    have hlim := (tendsto_const_nhds (x := (1 : ℝ)) (f := (atTop : Filter ℕ))).sub
      (tendsto_const_div_atTop_nhds_zero_nat (l : ℝ))
    rw [sub_zero] at hlim
    refine hlim.congr' ?_
    filter_upwards [eventually_gt_atTop l] with N hN
    have : 0 < N := by omega
    simp only [Nat.cast_sub hN.le, sub_div, div_self (by positivity : (N : ℝ) ≠ 0)]
  have hlim := ht.mul hr
  rw [mul_one] at hlim
  refine hlim.congr' ?_
  filter_upwards [eventually_gt_atTop l] with N hN
  have hn : ((N-l : ℕ) : ℝ) ≠ 0 := by exact_mod_cast (Nat.sub_pos_of_lt hN).ne'
  simp only [Function.comp_apply, ← mul_div_assoc, div_mul_cancel₀ _ hn]
  rfl

/-- A diagonal pair has normal marginals and fails the paired word law. -/
theorem diagonal_control (b : ℕ) (hb : 2 ≤ b) : NormalIn b X ∧ ¬ PairNormalIn b X X := by
  refine ⟨?_, not_pairNormalIn_self b X⟩
  simpa using (powers_uniform b hb 1).normalIn hb 0

end NormalityChecker.Phase89Joint
