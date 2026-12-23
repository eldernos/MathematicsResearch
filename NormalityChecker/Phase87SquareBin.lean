module

public import NormalityChecker.Phase86DetNormal

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase87Square
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly

open Function
attribute [local instance] order

/-- SquareBin scores the square of the inclusive class-zero sum. -/
def partialQ (l : ℕ → ℕ) (u : ℕ) : ℚ :=
  ∑ m ∈ range (u+1), if m % 2 = 1 then
    (singleLabel 0 (l m) : ℚ) * (2 / ((m : ℚ)*3^m)) else 0

def sqTurn (r b n : ℕ) (c : ℤ) (l : ℕ → ℕ) : ℚ :=
  c * (b : ℚ)^n * partialQ l (cut r b n) ^ 2

def sqObsBin (r b n : ℕ) (c : ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) : ℚ :=
  if bin r (sqTurn r b n c (view r past x)) = i then 1 else 0

def sqDelta (r b n : ℕ) (c : ℤ) (past : ℕ → ℕ) (i : ℕ) :=
  centered (pivot r (clock b n)) (sqObsBin r b n c past i)

def sqTotal (r b M : ℕ) (c : ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :=
  ∑ n ∈ starts r b M, sqDelta r b n c past i x

abbrev SqTests (r : ℕ) := Fin (K r) × Fin (2*K r + 1) × Fin (6*K r + 1) × Fin (K r)

def sqScore (r : ℕ) (past : ℕ → ℕ) (t : SqTests r) : Path (P r) → ℚ :=
  sqTotal r (t.1.val+2) (t.2.2.1.val * stride r) ((t.2.1.val : ℤ) - K r) past t.2.2.2.val

def sqChoose (r : ℕ) (past : ℕ → ℕ) : Path (P r) :=
  if width r = 1 then fun _ => 1
  else descend (count r) univ (sqScore r past) (count r) (fun _ => 1)

def sqState : ℕ → ℕ → ℕ
  | 0 => fun _ => 0
  | r+1 => view r (sqState r) (sqChoose r (sqState r))

def sqLabels (m : ℕ) := sqState (Nat.log 3 m + 1) m

theorem sqStable {r m : ℕ} (hm : m < 3^r) : sqLabels m = sqState r m := by
  induction r with
  | zero => have : m = 0 := by simpa using hm
            subst m
            decide
  | succ r ih =>
    by_cases h : m < 3^r
    · rw [ih h, sqState, view, ite_eq_left h]
    · have hp : m ≠ 0 := by have : 0 < 3^r := by positivity
                            omega
      rw [sqLabels, (Nat.log_eq_iff (Or.inr ⟨by decide, hp⟩)).mpr ⟨le_of_not_gt h, hm⟩]

example : sqLabels 1 = 0 ∧ sqLabels 3 = 0 ∧ sqLabels 7 = 0 := by decide

theorem sqObs_fixed {r b n j : ℕ} (h : cut r b n < first r j) (c : ℤ)
    (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) (a : P r) :
    sqObsBin r b n c past i (update x j a) = sqObsBin r b n c past i x := by
  have he : sqTurn r b n c (view r past (update x j a)) = sqTurn r b n c (view r past x) := by
    unfold sqTurn partialQ
    congr 2
    exact sum_congr rfl fun m hm => by
      rw [view_update r j past x a (lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) h)]
  simp only [sqObsBin, he]

theorem sqDelta_abs (r b n : ℕ) (c : ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :
    |sqDelta r b n c past i x| ≤ 1 := by
  apply centered_abs
  intro y
  unfold sqObsBin
  split <;> norm_num

theorem sqDelta_inactive {r b M n k : ℕ} (hn : n ∈ starts r b M) (hk : k < count r)
    (ha : ¬active r b (count r-1-k) n) (c : ℤ) (past : ℕ → ℕ) (i : ℕ)
    (x : Path (P r)) (a : P r) :
    forecast (count r) (sqDelta r b n c past i) k (update x (count r-1-k) a) =
    forecast (count r) (sqDelta r b n c past i) (k+1) x := by
  obtain ⟨_, _, hu, hl, _⟩ := mem_filter.mp hn
  obtain ⟨hp, hl', _, ht⟩ := geometry hl hu
  by_cases hj : count r-1-k < pivot r (clock b n)
  · unfold sqDelta
    rw [forecast_cancel _ _ _ hk.le (by omega) hp, forecast_cancel _ _ _ hk (by omega) hp]
  have h1 : Bc r (clock b n) < first r (count r-1-k) + 2*K r := by
    refine lt_of_lt_of_le hl' ?_
    unfold first
    gcongr
    omega
  have h2 : cut r b n < first r (count r-1-k) := lt_of_not_ge fun h => ha ⟨h1,h⟩
  have he : count r-1-k ≠ pivot r (clock b n) := by
    intro he
    rw [he] at h2
    have h := ht 0 (wpos r)
    unfold place at h
    unfold cut at h2
    omega
  have hf := centered_fixed he (sqObs_fixed h2 c past i)
  unfold sqDelta
  conv_rhs => rw [forecast]
  simp only [forecast_fixed _ hf, avg_const]

theorem sqTotal_step {r b M k : ℕ} (hb : 2 ≤ b) (hk : k < count r)
    (c : ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) (a : P r) :
    |forecast (count r) (sqTotal r b M c past i) k (update x (count r-1-k) a) -
     forecast (count r) (sqTotal r b M c past i) (k+1) x| ≤ 16*K r := by
  unfold sqTotal
  rw [forecast_sum, forecast_sum, ← sum_sub_distrib, ← sum_filter_of_ne
    (p := active r b (count r-1-k)) (fun n hn h => by
      by_contra h'
      exact h (sub_eq_zero.mpr (sqDelta_inactive hn hk h' c past i x a)))]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_card_nsmul _ _ (2 : ℚ) ?_).trans ?_)
  · intro n _
    exact (abs_sub _ _).trans ((add_le_add (forecast_abs _ (sqDelta_abs _ _ _ _ _ _) _ _)
      (forecast_abs _ (sqDelta_abs _ _ _ _ _ _) _ _)).trans_eq (by norm_num))
  · rw [nsmul_eq_mul]
    have ht : (((starts r b M).filter (active r b (count r-1-k))).card : ℚ) ≤ 8*K r :=
      by exact_mod_cast incidence (M := M) hb (r := r) (count r-1-k)
    linarith

theorem sqSelected_energy {r : ℕ} (hw : 1 < width r) (past : ℕ → ℕ) (t : SqTests r) :
    sqScore r past t (sqChoose r past) ^ 2 ≤
      (count r : ℚ) * (Fintype.card (SqTests r) * (16*K r : ℚ)^2) := by
  let q := count r
  have hz (u : SqTests r) (x : Path (P r)) : forecast q (sqScore r past u) q x = 0 := by
    unfold sqScore sqTotal
    rw [forecast_sum]
    refine sum_eq_zero fun n hn => ?_
    obtain ⟨_, _, hu, hl, _⟩ := mem_filter.mp hn
    exact forecast_cancel _ _ _ le_rfl (by omega) (geometry hl hu).1 _
  have he := descend_le q univ (sqScore r past) (L := 16*K r)
    (fun _ hk x a _ _ => sqTotal_step (by omega) hk _ _ _ x a) le_rfl (fun _ => 1)
  have h0 : energy q univ (sqScore r past) q (fun _ => 1) = 0 := by simp [energy, hz]
  rw [h0, zero_add, card_univ] at he
  rw [sqChoose, ite_eq_right hw.ne']
  exact le_trans (single_le_sum (f := fun u => sqScore r past u
    (descend q univ (sqScore r past) q (fun _ => 1)) ^ 2) (fun _ _ => sq_nonneg _) (mem_univ t)) he

theorem sqBudget {r : ℕ} (h : 20 ≤ K r) :
    Fintype.card (SqTests r) * (16*K r)^2 * K r ^ 4 ≤ 3^r := by
  apply le_trans _ (Phase86Det.budget h)
  have hw := wpos r
  simp only [SqTests, Phase86Det.Tests, Row, Fintype.card_prod, Fintype.card_fin,
    Fintype.card_fun]
  gcongr
  exact Nat.le_self_pow (by omega) _

theorem sqGrid_bound {r : ℕ} (h : 20 ≤ K r) (t : SqTests r) :
    |(sqScore r (sqState r) t (sqChoose r (sqState r)) : ℝ)| * K r ^ 2 ≤ (3 : ℝ)^r := by
  have h1 := sqSelected_energy (r := r) (by unfold width; omega) (sqState r) t
  have h2 : (sqScore r (sqState r) t (sqChoose r (sqState r)) : ℝ)^2 ≤
      (count r : ℝ) * (Fintype.card (SqTests r) * (16*K r : ℝ)^2) := by exact_mod_cast h1
  have h3 : (Fintype.card (SqTests r) : ℝ) * (16*K r : ℝ)^2 * K r ^ 4 ≤ 3^r :=
    by exact_mod_cast sqBudget h
  have h4 : (count r : ℝ) ≤ 3^r := by exact_mod_cast (show count r ≤ 3^r from Nat.div_le_self _ _)
  apply le_of_sq_le_sq _ (by positivity)
  rw [mul_pow, sq_abs, ← pow_mul, show 2*2 = 4 by decide]
  refine (mul_le_mul_of_nonneg_right h2 (by positivity)).trans ?_
  rw [mul_assoc, sq ((3 : ℝ)^r)]
  exact mul_le_mul h4 h3 (by positivity) (by positivity)

theorem sqGrid_total {r b j i : ℕ} (h : 20 ≤ K r) (hb : 2 ≤ b) (hb' : b ≤ K r)
    (hj : j ≤ 6*K r) (hi : i < K r) {c : ℤ} (hc : |c| ≤ (K r : ℤ)) :
    |(sqTotal r b (j * stride r) c (sqState r) i (sqChoose r (sqState r)) : ℝ)| *
      K r ^ 2 ≤ (3 : ℝ)^r := by
  have hbounds := abs_le.mp hc
  let t : SqTests r := (⟨b-2, by omega⟩, ⟨(c + K r).toNat, by omega⟩, ⟨j, by omega⟩, ⟨i, hi⟩)
  have ht := sqGrid_bound h t
  have he : ((c + K r).toNat : ℤ) - K r = c := by omega
  simp only [sqScore, t, Nat.sub_add_cancel hb, he] at ht
  exact ht

noncomputable def sqActual (r b n : ℕ) (c : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :=
  phase (sqTurn r b n c (view r past x) : ℝ)

theorem sqActual_eq (r b n : ℕ) (c : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :
    sqActual r b n c past x =
      phase ((c : ℝ) * (b : ℝ)^n * through (view r past x) (singleLabel 0) (cut r b n) ^ 2) := by
  simp [sqActual, sqTurn, partialQ, through, oddTerm, aval, Rat.cast_sum, apply_ite]

noncomputable def sqApprox (r b n : ℕ) (c : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :=
  ∑ i ∈ range (K r), weight r i * (sqObsBin r b n c past i x : ℂ)

theorem sqApprox_error (r b n : ℕ) (c : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :
    ‖sqActual r b n c past x - sqApprox r b n c past x‖ ≤ 2*Real.pi / K r := by
  simp only [sqApprox, sqObsBin, apply_ite, Rat.cast_one, Rat.cast_zero, mul_one, mul_zero,
    sum_ite_eq, mem_range, bin_lt, ite_true]
  exact bin_error _ _

noncomputable def sqReconstructed (r b n : ℕ) (c : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :=
  ∑ i ∈ range (K r), weight r i * (sqDelta r b n c past i x : ℂ)

theorem sqReconstruct_eq (r b n : ℕ) (c : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :
    sqReconstructed r b n c past x = sqApprox r b n c past x -
      cavg (fun a => sqApprox r b n c past (update x (pivot r (clock b n)) a)) := by
  simp only [sqReconstructed, sqApprox, cavg, sqDelta, centered, avg, Rat.cast_sub, Rat.cast_div,
    Rat.cast_sum, Rat.cast_natCast, mul_sub, sum_sub_distrib]
  rw [sum_comm (s := univ) (t := range (K r)), sum_div]
  simp only [← mul_sum, mul_div_assoc]

theorem sqSynthesis {r b j : ℕ} (hr : 20 ≤ K r) (hb : 2 ≤ b) (hb' : b ≤ K r)
    (hj : j ≤ 6*K r) {c : ℤ} (hc : |c| ≤ (K r : ℤ)) :
    ‖∑ n ∈ starts r b (j*stride r),
      sqReconstructed r b n c (sqState r) (sqChoose r (sqState r))‖ ≤ (3 : ℝ)^r / K r := by
  have hk := kpos r
  unfold sqReconstructed
  rw [sum_comm]
  refine (norm_sum_le _ _).trans ((sum_le_card_nsmul _ _ ((3 : ℝ)^r / (K r)^2) ?_).trans_eq ?_)
  · intro i hi
    rw [← mul_sum, norm_mul, weight, norm_phase, one_mul, ← Rat.cast_sum, Complex.norm_ratCast,
      le_div_iff₀ (by positivity)]
    exact sqGrid_total hr hb hb' hj (mem_range.mp hi) hc
  · rw [card_range, nsmul_eq_mul]
    field_simp

end NormalityChecker.Phase87Square
