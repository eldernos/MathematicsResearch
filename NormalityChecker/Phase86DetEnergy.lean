module

public import NormalityChecker.Phase86DetBin

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase86Det
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns

open Function
attribute [local instance] order

theorem view_update (r j : ℕ) (past : ℕ → ℕ) (x : Path (P r)) (a : P r) {m : ℕ}
    (hm : m < first r j) : view r past (update x j a) m = view r past x m := by
  have he : m ≥ 3^r → index r m / width r ≠ j := by
    intro h eq
    have ht := Nat.div_mul_le_self (index r m) (width r)
    rw [eq, Nat.mul_comm] at ht
    unfold first at hm
    unfold index at ht
    omega
  unfold view
  split
  · rfl
  next h => simp only [update_of_ne (he (le_of_not_gt h))]

theorem obs_fixed {r b n j : ℕ} (h : cut r b n < first r j) (c : ℕ → ℤ)
    (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) (a : P r) :
    obsBin r b n c past i (update x j a) = obsBin r b n c past i x := by
  have he : turn r b n c (view r past (update x j a)) = turn r b n c (view r past x) := by
    unfold turn
    congr 1
    exact sum_congr rfl fun m hm => by
      rw [view_update r j past x a (lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) h)]
  simp only [obsBin, he]

theorem delta_abs (r b n : ℕ) (c : ℕ → ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :
    |delta r b n c past i x| ≤ 1 := by
  apply centered_abs
  intro y
  unfold obsBin
  split <;> norm_num

def active (r b j n : ℕ) : Prop :=
  Bc r (clock b n) < first r j + 2*K r ∧ first r j ≤ cut r b n

instance (r b j n : ℕ) : Decidable (active r b j n) := by unfold active; infer_instance

theorem incidence {r b M : ℕ} (hb : 2 ≤ b) (j : ℕ) :
    ((starts r b M).filter (active r b j)).card ≤ 8*K r := by
  let S := (starts r b M).filter (active r b j)
  change S.card ≤ _
  by_cases hs : S.Nonempty
  · let m := S.min' hs
    have hpair (n : ℕ) (hn : n ∈ S) :
        first r j + r ≤ clock b n + K r ∧ clock b n < first r j + 2*K r + r + 2 := by
      have ⟨h1,h2⟩ := mem_filter.mp hn
      have h3 := (mem_filter.mp h1).2.1
      have : r < 3^r := Nat.lt_pow_self (by decide)
      unfold active cut at h2
      unfold Bc at h2
      omega
    have hsub : S ⊆ Ico m (m+8*K r) := by
      intro n hn
      refine mem_Ico.mpr ⟨S.min'_le n hn, ?_⟩
      have ht : clock b n < clock b m + 4*K r := by
        have hk : 3 ≤ K r := le_max_left _ _
        have := hpair m (S.min'_mem hs)
        have := hpair n hn
        omega
      let B := radix b hb
      have he (l : ℕ) : clock b l = B.tick l := clock_eq B hb l
      rw [he, he] at ht
      have hu : (B.tick n : ℝ) + 1 ≤ (B.tick m : ℝ) + 4*K r := by exact_mod_cast ht
      have hm : (m : ℝ) ≤ n := by exact_mod_cast S.min'_le n hn
      have hx := mul_le_mul_of_nonneg_right B.ha (sub_nonneg.mpr hm)
      have : (n : ℝ) < m + 8*K r := by nlinarith [B.tick_le m, B.tick_gt n]
      exact_mod_cast this
    exact (card_le_card hsub).trans_eq (by simp)
  · simp [not_nonempty_iff_eq_empty.mp hs]

theorem delta_inactive {r b M n k : ℕ} (hn : n ∈ starts r b M) (hk : k < count r)
    (ha : ¬active r b (count r-1-k) n) (c : ℕ → ℤ) (past : ℕ → ℕ) (i : ℕ)
    (x : Path (P r)) (a : P r) :
    forecast (count r) (delta r b n c past i) k (update x (count r-1-k) a) =
    forecast (count r) (delta r b n c past i) (k+1) x := by
  obtain ⟨_, _, hu, hl, _⟩ := mem_filter.mp hn
  obtain ⟨hp, hl', _, ht⟩ := geometry hl hu
  by_cases hj : count r-1-k < pivot r (clock b n)
  · unfold delta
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
  have hf := centered_fixed he (obs_fixed h2 c past i)
  unfold delta
  conv_rhs => rw [forecast]
  simp only [forecast_fixed _ hf, avg_const]

theorem total_step {r b M k : ℕ} (hb : 2 ≤ b) (hk : k < count r)
    (c : ℕ → ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) (a : P r) :
    |forecast (count r) (total r b M c past i) k (update x (count r-1-k) a) -
     forecast (count r) (total r b M c past i) (k+1) x| ≤ 16*K r := by
  unfold total
  rw [forecast_sum, forecast_sum, ← sum_sub_distrib, ← sum_filter_of_ne
    (p := active r b (count r-1-k)) (fun n hn h => by
      by_contra h'
      exact h (sub_eq_zero.mpr (delta_inactive hn hk h' c past i x a)))]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_card_nsmul _ _ (2 : ℚ) ?_).trans ?_)
  · intro n _
    exact (abs_sub _ _).trans ((add_le_add (forecast_abs _ (delta_abs _ _ _ _ _ _) _ _)
      (forecast_abs _ (delta_abs _ _ _ _ _ _) _ _)).trans_eq (by norm_num))
  · rw [nsmul_eq_mul]
    have ht : (((starts r b M).filter (active r b (count r-1-k))).card : ℚ) ≤ 8*K r :=
      by exact_mod_cast incidence (M := M) hb (r := r) (count r-1-k)
    linarith

theorem selected_energy {r : ℕ} (hw : 1 < width r) (past : ℕ → ℕ) (t : Tests r) :
    score r past t (choose r past) ^ 2 ≤
      (count r : ℚ) * (Fintype.card (Tests r) * (16*K r : ℚ)^2) := by
  let q := count r
  have hz (u : Tests r) (x : Path (P r)) : forecast q (score r past u) q x = 0 := by
    unfold score total
    rw [forecast_sum]
    refine sum_eq_zero fun n hn => ?_
    obtain ⟨_, _, hu, hl, _⟩ := mem_filter.mp hn
    exact forecast_cancel _ _ _ le_rfl (by omega) (geometry hl hu).1 _
  have he := descend_le q univ (score r past) (L := 16*K r)
    (fun _ hk x a _ _ => total_step (by omega) hk _ _ _ x a) le_rfl (fun _ => 1)
  have h0 : energy q univ (score r past) q (fun _ => 1) = 0 := by simp [energy, hz]
  rw [h0, zero_add, card_univ] at he
  rw [choose, ite_eq_right hw.ne']
  exact le_trans (single_le_sum (f := fun u => score r past u
    (descend q univ (score r past) q (fun _ => 1)) ^ 2) (fun _ _ => sq_nonneg _) (mem_univ t)) he

end NormalityChecker.Phase86Det
