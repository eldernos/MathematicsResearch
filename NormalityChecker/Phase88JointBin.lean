module

public import NormalityChecker.Phase87SquareBin

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase88Joint
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly

open Function
attribute [local instance] order

open Phase87Square (partialQ)

/- We use the Phase 86 block tree and grid. The proof follows SquareBin,
but every disclosure scores one joint menu including degrees one to three.
Only the inclusive rational summation routine is taken from SquareBin. -/

/-- A single signed character, evaluated before binning. -/
def jointTurn (r b n : ℕ) (c d e : ℤ) (l : ℕ → ℕ) : ℚ :=
  let u := partialQ l (cut r b n)
  (b : ℚ)^n * (c * u + d * u^2 + e * u^3)

def jointObsBin (r b n : ℕ) (c d e : ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) : ℚ :=
  if bin r (jointTurn r b n c d e (view r past x)) = i then 1 else 0

def jointDelta (r b n : ℕ) (c d e : ℤ) (past : ℕ → ℕ) (i : ℕ) :=
  centered (pivot r (clock b n)) (jointObsBin r b n c d e past i)

def jointTotal (r b M : ℕ) (c d e : ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :=
  ∑ n ∈ starts r b M, jointDelta r b n c d e past i x

/-- Rectangular padding at the zero triple contributes exactly zero. -/
theorem zero_score (r b M : ℕ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :
    jointTotal r b M 0 0 0 past i x = 0 := by
  simp [jointTotal, jointDelta, centered, jointObsBin, jointTurn, avg_const]

/-- Base offset, three signed frequency offsets, prefix grid index and bin. -/
abbrev JointTests (r : ℕ) :=
  Fin (K r) × (Fin (2*K r + 1) × Fin (2*K r + 1) × Fin (2*K r + 1)) ×
    Fin (6*K r + 1) × Fin (K r)

def jointScore (r : ℕ) (past : ℕ → ℕ) (t : JointTests r) : Path (P r) → ℚ :=
  jointTotal r (t.1.val+2) (t.2.2.1.val * stride r)
    ((t.2.1.1.val : ℤ) - K r) ((t.2.1.2.1.val : ℤ) - K r)
    ((t.2.1.2.2.val : ℤ) - K r) past t.2.2.2.val

def jointChoose (r : ℕ) (past : ℕ → ℕ) : Path (P r) :=
  if width r = 1 then fun _ => 1
  else descend (count r) univ (jointScore r past) (count r) (fun _ => 1)

def jointState : ℕ → ℕ → ℕ
  | 0 => fun _ => 0
  | r+1 => view r (jointState r) (jointChoose r (jointState r))

/-- The executable label at an index, independent of every subsequent query. -/
def jointLabels (m : ℕ) := jointState (Nat.log 3 m + 1) m

theorem jointStable {r m : ℕ} (hm : m < 3^r) : jointLabels m = jointState r m := by
  induction r with
  | zero => have : m = 0 := by simpa using hm
            subst m
            decide
  | succ r ih =>
    by_cases h : m < 3^r
    · rw [ih h, jointState, view, ite_eq_left h]
    · have hp : m ≠ 0 := by have : 0 < 3^r := by positivity
                            omega
      rw [jointLabels, (Nat.log_eq_iff (Or.inr ⟨by decide, hp⟩)).mpr ⟨le_of_not_gt h, hm⟩]

example : jointLabels 1 = 0 ∧ jointLabels 3 = 0 ∧ jointLabels 7 = 0 := by decide

theorem jointObs_fixed {r b n j : ℕ} (h : cut r b n < first r j) (c d e : ℤ)
    (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) (a : P r) :
    jointObsBin r b n c d e past i (update x j a) = jointObsBin r b n c d e past i x := by
  have he : jointTurn r b n c d e (view r past (update x j a)) =
      jointTurn r b n c d e (view r past x) := by
    have hu : partialQ (view r past (update x j a)) (cut r b n) =
        partialQ (view r past x) (cut r b n) := by
      unfold partialQ
      exact sum_congr rfl fun m hm => by
        rw [view_update r j past x a (lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) h)]
    simp only [jointTurn, hu]
  simp only [jointObsBin, he]

theorem jointDelta_abs (r b n : ℕ) (c d e : ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :
    |jointDelta r b n c d e past i x| ≤ 1 := by
  apply centered_abs
  intro y
  unfold jointObsBin
  split <;> norm_num

theorem jointDelta_inactive {r b M n k : ℕ} (hn : n ∈ starts r b M) (hk : k < count r)
    (ha : ¬active r b (count r-1-k) n) (c d e : ℤ) (past : ℕ → ℕ) (i : ℕ)
    (x : Path (P r)) (a : P r) :
    forecast (count r) (jointDelta r b n c d e past i) k (update x (count r-1-k) a) =
    forecast (count r) (jointDelta r b n c d e past i) (k+1) x := by
  obtain ⟨_, _, hu, hl, _⟩ := mem_filter.mp hn
  obtain ⟨hp, hl', _, ht⟩ := geometry hl hu
  by_cases hj : count r-1-k < pivot r (clock b n)
  · unfold jointDelta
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
  have hf := centered_fixed he (jointObs_fixed h2 c d e past i)
  unfold jointDelta
  conv_rhs => rw [forecast]
  simp only [forecast_fixed _ hf, avg_const]

theorem jointTotal_step {r b M k : ℕ} (hb : 2 ≤ b) (hk : k < count r)
    (c d e : ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) (a : P r) :
    |forecast (count r) (jointTotal r b M c d e past i) k (update x (count r-1-k) a) -
     forecast (count r) (jointTotal r b M c d e past i) (k+1) x| ≤ 16*K r := by
  unfold jointTotal
  rw [forecast_sum, forecast_sum, ← sum_sub_distrib, ← sum_filter_of_ne
    (p := active r b (count r-1-k)) (fun n hn h => by
      by_contra h'
      exact h (sub_eq_zero.mpr (jointDelta_inactive hn hk h' c d e past i x a)))]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_card_nsmul _ _ (2 : ℚ) ?_).trans ?_)
  · intro n _
    exact (abs_sub _ _).trans ((add_le_add (forecast_abs _ (jointDelta_abs _ _ _ _ _ _ _ _) _ _)
      (forecast_abs _ (jointDelta_abs _ _ _ _ _ _ _ _) _ _)).trans_eq (by norm_num))
  · rw [nsmul_eq_mul]
    have ht : (((starts r b M).filter (active r b (count r-1-k))).card : ℚ) ≤ 8*K r :=
      by exact_mod_cast incidence (M := M) hb (r := r) (count r-1-k)
    linarith

theorem jointSelected_energy {r : ℕ} (hw : 1 < width r) (past : ℕ → ℕ) (t : JointTests r) :
    jointScore r past t (jointChoose r past) ^ 2 ≤
      (count r : ℚ) * (Fintype.card (JointTests r) * (16*K r : ℚ)^2) := by
  let q := count r
  have hz (u : JointTests r) (x : Path (P r)) : forecast q (jointScore r past u) q x = 0 := by
    unfold jointScore jointTotal
    rw [forecast_sum]
    refine sum_eq_zero fun n hn => ?_
    obtain ⟨_, _, hu, hl, _⟩ := mem_filter.mp hn
    exact forecast_cancel _ _ _ le_rfl (by omega) (geometry hl hu).1 _
  have he := descend_le q univ (jointScore r past) (L := 16*K r)
    (fun _ hk x a _ _ => jointTotal_step (by omega) hk _ _ _ _ _ x a) le_rfl (fun _ => 1)
  have h0 : energy q univ (jointScore r past) q (fun _ => 1) = 0 := by simp [energy, hz]
  rw [h0, zero_add, card_univ] at he
  rw [jointChoose, ite_eq_right hw.ne']
  exact le_trans (single_le_sum (f := fun u => jointScore r past u
    (descend q univ (jointScore r past) q (fun _ => 1)) ^ 2) (fun _ _ => sq_nonneg _) (mem_univ t)) he

theorem jointBudget {r : ℕ} (h : 20 ≤ K r) :
    Fintype.card (JointTests r) * (16*K r)^2 * K r ^ 4 ≤ 3^r := by
  apply le_trans _ (Phase86Det.budget h)
  have hw := wpos r
  simp only [JointTests, Phase86Det.Tests, Row, Fintype.card_prod, Fintype.card_fin,
    Fintype.card_fun]
  gcongr
  rw [← mul_assoc, ← sq, ← pow_succ]
  exact Nat.pow_le_pow_right (by omega) (by unfold width; omega)

theorem jointGrid_bound {r : ℕ} (h : 20 ≤ K r) (t : JointTests r) :
    |(jointScore r (jointState r) t (jointChoose r (jointState r)) : ℝ)| * K r ^ 2 ≤ (3 : ℝ)^r := by
  have h1 := jointSelected_energy (r := r) (by unfold width; omega) (jointState r) t
  have h2 : (jointScore r (jointState r) t (jointChoose r (jointState r)) : ℝ)^2 ≤
      (count r : ℝ) * (Fintype.card (JointTests r) * (16*K r : ℝ)^2) := by exact_mod_cast h1
  have h3 : (Fintype.card (JointTests r) : ℝ) * (16*K r : ℝ)^2 * K r ^ 4 ≤ 3^r :=
    by exact_mod_cast jointBudget h
  have h4 : (count r : ℝ) ≤ 3^r := by exact_mod_cast (show count r ≤ 3^r from Nat.div_le_self _ _)
  apply le_of_sq_le_sq _ (by positivity)
  rw [mul_pow, sq_abs, ← pow_mul, show 2*2 = 4 by decide]
  refine (mul_le_mul_of_nonneg_right h2 (by positivity)).trans ?_
  rw [mul_assoc, sq ((3 : ℝ)^r)]
  exact mul_le_mul h4 h3 (by positivity) (by positivity)

theorem jointGrid_total {r b j i : ℕ} (h : 20 ≤ K r) (hb : 2 ≤ b) (hb' : b ≤ K r)
    (hj : j ≤ 6*K r) (hi : i < K r) {c d e : ℤ} (hc : |c| ≤ (K r : ℤ)) (hd : |d| ≤ (K r : ℤ))
    (he : |e| ≤ (K r : ℤ)) :
    |(jointTotal r b (j * stride r) c d e (jointState r) i (jointChoose r (jointState r)) : ℝ)| *
      K r ^ 2 ≤ (3 : ℝ)^r := by
  have hbounds := abs_le.mp hc
  have hbounds' := abs_le.mp hd
  have hbounds'' := abs_le.mp he
  let t : JointTests r := (⟨b-2, by omega⟩,
    (⟨(c + K r).toNat, by omega⟩, ⟨(d + K r).toNat, by omega⟩,
      ⟨(e + K r).toNat, by omega⟩), ⟨j, by omega⟩, ⟨i, hi⟩)
  have ht := jointGrid_bound h t
  have he₁ : ((c + K r).toNat : ℤ) - K r = c := by omega
  have he' : ((d + K r).toNat : ℤ) - K r = d := by omega
  have he'' : ((e + K r).toNat : ℤ) - K r = e := by omega
  simp only [jointScore, t, Nat.sub_add_cancel hb, he₁, he', he''] at ht
  exact ht

noncomputable def jointActual (r b n : ℕ) (c d e : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :=
  phase (jointTurn r b n c d e (view r past x) : ℝ)

theorem jointActual_eq (r b n : ℕ) (c d e : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :
    jointActual r b n c d e past x =
      phase ((b : ℝ)^n * ((c : ℝ) * through (view r past x) (singleLabel 0) (cut r b n) +
        (d : ℝ) * through (view r past x) (singleLabel 0) (cut r b n) ^ 2 +
        (e : ℝ) * through (view r past x) (singleLabel 0) (cut r b n) ^ 3)) := by
  simp [jointActual, jointTurn, partialQ, through, oddTerm, aval, Rat.cast_sum, apply_ite]

noncomputable def jointApprox (r b n : ℕ) (c d e : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :=
  ∑ i ∈ range (K r), weight r i * (jointObsBin r b n c d e past i x : ℂ)

theorem jointApprox_error (r b n : ℕ) (c d e : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :
    ‖jointActual r b n c d e past x - jointApprox r b n c d e past x‖ ≤ 2*Real.pi / K r := by
  simp only [jointApprox, jointObsBin, apply_ite, Rat.cast_one, Rat.cast_zero, mul_one, mul_zero,
    sum_ite_eq, mem_range, bin_lt, ite_true]
  exact bin_error _ _

noncomputable def jointReconstructed (r b n : ℕ) (c d e : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :=
  ∑ i ∈ range (K r), weight r i * (jointDelta r b n c d e past i x : ℂ)

theorem jointReconstruct_eq (r b n : ℕ) (c d e : ℤ) (past : ℕ → ℕ) (x : Path (P r)) :
    jointReconstructed r b n c d e past x = jointApprox r b n c d e past x -
      cavg (fun a => jointApprox r b n c d e past (update x (pivot r (clock b n)) a)) := by
  simp only [jointReconstructed, jointApprox, cavg, jointDelta, centered, avg,
    Rat.cast_sub, Rat.cast_div, Rat.cast_sum, Rat.cast_natCast, mul_sub, sum_sub_distrib]
  rw [sum_comm (s := univ) (t := range (K r)), sum_div]
  simp only [← mul_sum, mul_div_assoc]

theorem jointSynthesis {r b j : ℕ} (hr : 20 ≤ K r) (hb : 2 ≤ b) (hb' : b ≤ K r)
    (hj : j ≤ 6*K r) {c d e : ℤ} (hc : |c| ≤ (K r : ℤ)) (hd : |d| ≤ (K r : ℤ))
    (he : |e| ≤ (K r : ℤ)) :
    ‖∑ n ∈ starts r b (j*stride r),
      jointReconstructed r b n c d e (jointState r) (jointChoose r (jointState r))‖ ≤
      (3 : ℝ)^r / K r := by
  have hk := kpos r
  unfold jointReconstructed
  rw [sum_comm]
  refine (norm_sum_le _ _).trans ((sum_le_card_nsmul _ _ ((3 : ℝ)^r / (K r)^2) ?_).trans_eq ?_)
  · intro i hi
    rw [← mul_sum, norm_mul, weight, norm_phase, one_mul, ← Rat.cast_sum, Complex.norm_ratCast,
      le_div_iff₀ (by positivity)]
    exact jointGrid_total hr hb hb' hj (mem_range.mp hi) hc hd he
  · rw [card_range, nsmul_eq_mul]
    field_simp

end NormalityChecker.Phase88Joint
