module

public import NormalityChecker.Phase86DetEnergy

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase86Det
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns

theorem large {r : ℕ} (h : 20 ≤ K r) : K r ^ 3 ≤ r := by
  unfold K at *
  rw [max_eq_right (by omega : 3 ≤ Nat.nthRoot 3 r)]
  exact Nat.pow_nthRoot_le_iff.mpr (Or.inl (by decide))

theorem budget {r : ℕ} (h : 20 ≤ K r) :
    Fintype.card (Tests r) * (16*K r)^2 * K r ^ 4 ≤ 3^r := by
  have ht : Fintype.card (Tests r) =
      K r * ((2*K r+1)^width r * ((6*K r+1)*K r)) := by
    simp [Tests, Row]
  rw [ht, mul_pow]
  have hp (n : ℕ) : n ≤ 3^n := (Nat.lt_pow_self (by decide)).le
  have h1 : 16 ≤ 3^3 := by decide
  have hw : width r ≤ K r := Nat.div_le_self _ _
  calc
    _ ≤ 3^K r * ((3^(2*K r+1))^K r * (3^(6*K r+1)*3^K r)) *
        ((3^3)^2 * (3^K r)^2) * (3^K r)^4 := by
          gcongr <;> first | apply hp | exact one_le_pow₀ (by decide : 1 ≤ (3 : ℕ))
    _ ≤ 3^r := by
      simp only [← pow_mul, ← pow_add]
      apply Nat.pow_le_pow_right (by decide)
      apply le_trans _ (large h)
      nlinarith [Nat.mul_le_mul_right (K r ^ 2) h]

theorem grid_bound {r : ℕ} (h : 20 ≤ K r) (t : Tests r) :
    |(score r (state r) t (choose r (state r)) : ℝ)| * K r ^ 2 ≤ (3 : ℝ)^r := by
  have h1 := selected_energy (r := r) (by unfold width; omega) (state r) t
  have h2 : (score r (state r) t (choose r (state r)) : ℝ)^2 ≤
      (count r : ℝ) * (Fintype.card (Tests r) * (16*K r : ℝ)^2) := by exact_mod_cast h1
  have h3 : (Fintype.card (Tests r) : ℝ) * (16*K r : ℝ)^2 * K r ^ 4 ≤ 3^r :=
    by exact_mod_cast budget h
  have h4 : (count r : ℝ) ≤ 3^r := by exact_mod_cast (show count r ≤ 3^r from Nat.div_le_self _ _)
  apply le_of_sq_le_sq _ (by positivity)
  rw [mul_pow, sq_abs, ← pow_mul, show 2*2 = 4 by decide]
  refine (mul_le_mul_of_nonneg_right h2 (by positivity)).trans ?_
  rw [mul_assoc, sq ((3 : ℝ)^r)]
  exact mul_le_mul h4 h3 (by positivity) (by positivity)

theorem grid_total {r b j i : ℕ} (h : 20 ≤ K r) (hb : 2 ≤ b) (hb' : b ≤ K r)
    (hj : j ≤ 6*K r) (hi : i < K r) {H : ℕ} (hH : H ≤ K r)
    {c : ℕ → ℤ} (hc : bounded H c) :
    |(total r b (j * stride r) c (state r) i (choose r (state r)) : ℝ)| *
      K r ^ 2 ≤ (3 : ℝ)^r := by
  let u : Row r := fun l => ⟨(c l.val + K r).toNat, by have := abs_le.mp (hc l.val); omega⟩
  have hu (l : ℕ) (hl : l < width r) : readRow u l = c l := by
    rw [readRow, dite_eq_left hl]
    dsimp only [u]
    have := abs_le.mp (hc l)
    omega
  have hobs (n : ℕ) : obsBin r b n (readRow u) (state r) i = obsBin r b n c (state r) i := by
    funext x
    have hturn : turn r b n (readRow u) (view r (state r) x) =
        turn r b n c (view r (state r) x) := by
      unfold turn
      congr 1
      refine sum_congr rfl fun m _ => ?_
      rw [hu _ (view_lt _ _ _ (state_lt r) m)]
    simp only [obsBin, hturn]
  let t : Tests r := (⟨b-2, by omega⟩, u, ⟨j, by omega⟩, ⟨i, hi⟩)
  have ht := grid_bound h t
  simp only [score, t, Nat.sub_add_cancel hb, total, delta, hobs] at ht
  exact ht

theorem grid_index {r M : ℕ} (hM : M ≤ 6*3^r) : M / stride r ≤ 6*K r := by
  have hp : 0 < K r := by unfold K; omega
  have h₁ := Nat.div_add_mod (3^r) (K r)
  have h₂ := Nat.mod_lt (3^r) hp
  have h₃ : 3^r ≤ K r * stride r := by unfold stride; rw [Nat.mul_add]; omega
  refine (Nat.div_le_div_right (hM.trans (Nat.mul_le_mul_left 6 h₃))).trans ?_
  rw [← mul_assoc]
  exact le_of_eq (Nat.mul_div_cancel _ (Nat.succ_pos _))

theorem grid_tail (r b M : ℕ) (f : ℕ → ℂ) (hf : ∀ n, ‖f n‖ ≤ 1) :
    ‖∑ n ∈ starts r b M, f n‖ ≤
    ‖∑ n ∈ starts r b (M / stride r * stride r), f n‖ + stride r := by
  let m := M / stride r * stride r
  have h : m ≤ M := Nat.div_mul_le_self _ _
  have hs : starts r b m ⊆ starts r b M :=
    filter_subset_filter _ (range_mono h)
  let S := starts r b M \ starts r b m
  have ht : S ⊆ Ico m M := by
    intro n hn
    obtain ⟨h1,h2⟩ := mem_sdiff.mp hn
    simp only [starts, mem_filter, mem_range] at h1 h2
    apply mem_Ico.mpr
    exact ⟨le_of_not_gt fun e => h2 ⟨e, h1.2⟩, h1.1⟩
  have hcard : S.card ≤ stride r := by
    refine (card_le_card ht).trans ?_
    rw [Nat.card_Ico]
    have he := Nat.mod_add_div M (stride r)
    have hm := Nat.mod_lt M (show 0 < stride r from Nat.succ_pos _)
    unfold m
    rw [Nat.mul_comm]
    omega
  rw [← sum_sdiff hs, add_comm]
  refine (norm_add_le _ _).trans (add_le_add le_rfl ((norm_sum_le _ _).trans ?_))
  simpa using (sum_le_card_nsmul S (fun n => ‖f n‖) 1 (fun n _ => hf n)).trans
    (show S.card • (1 : ℝ) ≤ stride r by simpa using hcard)

end NormalityChecker.Phase86Det
