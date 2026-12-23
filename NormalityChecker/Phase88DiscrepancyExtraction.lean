module

public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! # Greedy spacing under a prefix budget for logarithmic gap excess -/

@[expose] public section

open Finset

namespace NormalityChecker.Phase88Discrepancy

/-- Prefix excess of logarithmic gaps over the allowance `e`. -/
noncomputable def gapExcess (n : ℕ → ℕ) (e : ℝ) (j : ℕ) : ℝ :=
  ∑ i ∈ range j, max 0 (Real.log (n (i + 1) : ℝ) - Real.log (n i : ℝ) - e)

private theorem log_wait {n : ℕ → ℕ} (hn : StrictMono n) (h0 : 0 < n 0)
    {e : ℝ} (he : 0 ≤ e) {a j p : ℕ} (haj : a < j ∨ a = 0 ∧ j = 0) (hp : n 0 ≤ p)
    (hfirst : ∀ i < j, n i < p) :
    Real.log (n j : ℝ) - Real.log (p : ℝ) ≤ e + gapExcess n e j - gapExcess n e a := by
  rcases haj with haj | ⟨rfl, rfl⟩
  · obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : j ≠ 0)
    have hlast : (n k : ℝ) ≤ p := by exact_mod_cast (hfirst k (by omega)).le
    have hk : (0 : ℝ) < n k := by exact_mod_cast h0.trans_le (hn.monotone (Nat.zero_le k))
    have hmono : gapExcess n e a ≤ gapExcess n e k :=
      sum_le_sum_of_subset_of_nonneg (range_mono (by omega)) fun _ _ _ => le_max_left _ _
    rw [gapExcess, sum_range_succ, ← gapExcess]
    linarith only [Real.log_le_log hk hlast, hmono,
      le_max_right 0 (Real.log (n (k + 1) : ℝ) - Real.log (n k : ℝ) - e)]
  · simp only [gapExcess, range_zero, sum_empty, add_zero, sub_zero]
    linarith [Real.log_le_log (show (0 : ℝ) < n 0 by exact_mod_cast h0)
      (show (n 0 : ℝ) ≤ p by exact_mod_cast hp)]

private theorem log_step_le {p K : ℕ} (hp : 0 < p) :
    Real.log ((p + K : ℕ) : ℝ) - Real.log (p : ℝ) ≤ (K : ℝ) / p := by
  have hp' : (0 : ℝ) < p := by exact_mod_cast hp
  rw [← Real.log_div (by positivity : ((p + K : ℕ) : ℝ) ≠ 0) hp'.ne']
  have h := Real.log_le_sub_one_of_pos (show 0 < ((p + K : ℕ) : ℝ) / p by positivity)
  push_cast at *
  rwa [show ((p : ℝ) + K) / p - 1 = (K : ℝ) / p by
    rw [add_div, div_self hp'.ne', add_sub_cancel_left]] at h

/-- Greedy extraction from `[P,N)`. The stopping hit may be at or beyond `N`.
Its preceding gap is included in the given prefix budget even when the selection is empty. -/
theorem exists_spaced_of_gapExcess {n : ℕ → ℕ} {P N K : ℕ} {e E : ℝ}
    (hn : StrictMono n) (h0 : 0 < n 0) (hP : n 0 ≤ P) (hPN : P ≤ N) (hK : 0 < K)
    (he : 0 ≤ e) (hE : ∀ j, gapExcess n e j ≤ E) :
    ∃ (J : ℕ) (t : ℕ → ℕ), (∀ i, t i ∈ Set.range n) ∧
      (∀ i, P ≤ t i) ∧ (∀ i, t i + K ≤ t (i + 1)) ∧ (∀ i < J, t i < N) ∧
      Real.log (N : ℝ) - Real.log (P : ℝ) ≤ (J : ℝ) * ((K : ℝ) / P) + (J + 1) * e + E := by
  classical
  have hex (p : ℕ) : ∃ j, p ≤ n j := ⟨p, hn.le_apply⟩
  let next (p : ℕ) := Nat.find (hex p)
  have hnext (p : ℕ) : p ≤ n (next p) := Nat.find_spec (hex p)
  have hmin {p j : ℕ} (hj : j < next p) : n j < p :=
    lt_of_not_ge (Nat.find_min (hex p) hj)
  let idx : ℕ → ℕ := Nat.rec (next P) (fun _ j => next (n j + K))
  let t (i : ℕ) := n (idx i)
  have hstart : P ≤ t 0 := hnext P
  have hsep (i : ℕ) : t i + K ≤ t (i + 1) := hnext (t i + K)
  have hmon : StrictMono t := strictMono_nat_of_lt_succ fun i => by have := hsep i; omega
  have hPt (i : ℕ) : P ≤ t i := hstart.trans (hmon.monotone (Nat.zero_le _))
  have hdist (i : ℕ) : Real.log (t i : ℝ) - Real.log (P : ℝ) ≤
      (i : ℝ) * ((K : ℝ) / P) + (i + 1) * e + gapExcess n e (idx i) := by
    induction i with
    | zero =>
      have hw := log_wait hn h0 he (a := 0) (j := next P) (by omega) hP
        (fun j hj => hmin hj)
      simpa [t, idx, gapExcess] using hw
    | succ i ih =>
      have hi : idx i < idx (i + 1) := hn.lt_iff_lt.mp (hmon (Nat.lt_succ_self i))
      have hw := log_wait hn h0 he (Or.inl hi) (hP.trans ((hPt i).trans (Nat.le_add_right _ _)))
        (fun j hj => hmin hj)
      change Real.log (t (i + 1) : ℝ) - Real.log ((t i + K : ℕ) : ℝ) ≤
        e + gapExcess n e (idx (i + 1)) - gapExcess n e (idx i) at hw
      have hskip := log_step_le (K := K) (h0.trans_le (hP.trans (hPt i)))
      have hdiv : (K : ℝ) / (t i : ℝ) ≤ (K : ℝ) / P :=
        div_le_div_of_nonneg_left (Nat.cast_nonneg _) (by exact_mod_cast h0.trans_le hP)
          (by exact_mod_cast hPt i)
      push_cast
      linarith only [ih, hw, hskip, hdiv]
  have hstop : ∃ i, N ≤ t i := ⟨N, hmon.le_apply⟩
  let J := Nat.find hstop
  have hJ : N ≤ t J := Nat.find_spec hstop
  refine ⟨J, t, fun i => ⟨idx i, rfl⟩, hPt, hsep, fun i hi => lt_of_not_ge (Nat.find_min hstop hi), ?_⟩
  linarith only [hdist J, hE (idx J), Real.log_le_log
    (show (0 : ℝ) < N by exact_mod_cast (h0.trans_le (hP.trans hPN)))
    (show (N : ℝ) ≤ t J by exact_mod_cast hJ)]

end NormalityChecker.Phase88Discrepancy
