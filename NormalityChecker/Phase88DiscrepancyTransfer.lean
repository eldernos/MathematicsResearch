module

public import NormalityChecker.Phase88Discrepancy
public import NormalityChecker.Phase88DiscrepancyExtraction

/-! # Discrepancy transfer from a uniform logarithmic gap budget -/

@[expose] public section

open Filter

namespace NormalityChecker.Phase88Discrepancy

/-- A finite form retaining the spacing overhead, the budget, and the separate cost
of a long arc. The hypothesis on `n` only requires a sequence of displacement hits. -/
theorem radix_deficit_of_gapExcess {b P N K : ℕ} {n : ℕ → ℕ} {x c e E : ℝ}
    (hb : 2 ≤ b) (hc : 0 < c) (hn : StrictMono n) (h0 : 0 < n 0)
    (hhit : ∀ j, c ≤ displacement b x (n j))
    (hP : n 0 ≤ P) (hPN : P ≤ N) (hK : 0 < K) (hKP : K ≤ P)
    (he : 0 ≤ e) (hden : 0 < (K : ℝ) / P + e)
    (hE : ∀ j, gapExcess n e j ≤ E) :
    min ((N : ℝ) * (c / (2 * (b : ℝ) ^ K)))
      (((Real.log (N : ℝ) - Real.log (P : ℝ) - e - E) / ((K : ℝ) / P + e)) *
        ((K / 2 : ℕ) : ℝ)) ≤
      (N : ℝ) * (1 - radixDiscrepancy b x N) := by
  obtain ⟨J, t, ht, hPt, hsep, hfit, hcost⟩ := exists_spaced_of_gapExcess hn h0 hP hPN hK he hE
  let s (i : ℕ) := t i - K
  have hs (i : ℕ) : s i + K = t i := Nat.sub_add_cancel (hKP.trans (hPt i))
  have hssep (i : ℕ) : s i + K ≤ s (i + 1) := by
    have := hsep i
    have := hs i
    have := hs (i + 1)
    omega
  have hbound := radix_deficit_of_spaced_hits (J := J) (s := s) (x := x) hb
    (h0.trans_le (hP.trans hPN)) hc hssep
    (fun i hi => (hs i).trans_le (hfit i hi).le)
    (fun i _ => by rw [hs]; obtain ⟨j, hj⟩ := ht i; rw [← hj]; exact hhit j)
  rw [Nat.cast_mul] at hbound
  refine (min_le_min le_rfl (mul_le_mul_of_nonneg_right ?_ (Nat.cast_nonneg _))).trans hbound
  apply (div_le_iff₀ hden).mpr
  linarith only [hcost]

/-- For a parameter `d` with allowance `C/d`, each of the spacing cost and the budget
has a separate numerical condition. -/
theorem radix_deficit_of_budget {b P N K d : ℕ} {n : ℕ → ℕ} {x c C E : ℝ}
    (hb : 2 ≤ b) (hc : 0 < c) (hn : StrictMono n) (h0 : 0 < n 0)
    (hhit : ∀ j, c ≤ displacement b x (n j))
    (hP : n 0 ≤ P) (hPN : P ≤ N) (hK : 0 < K) (hKP : K ≤ P)
    (hC : 0 < C) (hd : 0 < d) (hspace : (K : ℝ) / P ≤ C / d)
    (hcost : E + C / d ≤ (Real.log (N : ℝ) - Real.log (P : ℝ)) / 2)
    (hE : ∀ j, gapExcess n (C / d) j ≤ E) :
    min ((N : ℝ) * (c / (2 * (b : ℝ) ^ K)))
      ((d : ℝ) * (Real.log (N : ℝ) - Real.log (P : ℝ)) / (4 * C) * ((K / 2 : ℕ) : ℝ)) ≤
      (N : ℝ) * (1 - radixDiscrepancy b x N) := by
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have he : 0 < C / (d : ℝ) := div_pos hC hd'
  have hden : 0 < (K : ℝ) / P + C / (d : ℝ) := add_pos_of_nonneg_of_pos (by positivity) he
  refine (min_le_min le_rfl (mul_le_mul_of_nonneg_right ?_ (Nat.cast_nonneg _))).trans
    (radix_deficit_of_gapExcess hb hc hn h0 hhit hP hPN hK hKP he.le hden hE)
  let L := Real.log (N : ℝ) - Real.log (P : ℝ)
  have hL : 0 ≤ L := sub_nonneg.mpr (Real.log_le_log
    (show (0 : ℝ) < P by exact_mod_cast h0.trans_le hP)
    (show (P : ℝ) ≤ N by exact_mod_cast hPN))
  change (d : ℝ) * L / (4 * C) ≤ (L - C / d - E) / ((K : ℝ) / P + C / d)
  apply (le_div_iff₀ hden).mpr
  calc
    _ ≤ (d : ℝ) * L / (4 * C) * (2 * (C / (d : ℝ))) :=
      mul_le_mul_of_nonneg_left (by linarith only [hspace]) (by positivity)
    _ = L / 2 := by field_simp; ring
    _ ≤ _ := by linarith only [show E + C / d ≤ L / 2 from hcost]

/-- Quantified asymptotic transfer for any proposed rate `R`. The gap budget has one
bound for every prefix at each chosen parameter. The eventual numerical conditions
give, respectively, the index range, spacing overhead, budget and the two arc costs. -/
theorem eventually_radix_deficit_of_budget {b : ℕ} {n P K d : ℕ → ℕ} {x c C : ℝ}
    {E : ℕ → ℝ} {R : ℕ → ℝ}
    (hb : 2 ≤ b) (hc : 0 < c) (hC : 0 < C) (hn : StrictMono n) (h0 : 0 < n 0)
    (hhit : ∀ j, c ≤ displacement b x (n j))
    (hbudget : ∀ᶠ N in atTop, ∀ j, gapExcess n (C / (d N : ℝ)) j ≤ E (d N))
    (hindex : ∀ᶠ N in atTop, n 0 ≤ P N ∧ P N ≤ N ∧ 0 < K N ∧ K N ≤ P N ∧ 0 < d N)
    (hspace : ∀ᶠ N in atTop, (K N : ℝ) / P N ≤ C / (d N : ℝ))
    (hcost : ∀ᶠ N in atTop, E (d N) + C / (d N : ℝ) ≤
      (Real.log (N : ℝ) - Real.log (P N : ℝ)) / 2)
    (hlong : ∀ᶠ N in atTop, R N ≤ (N : ℝ) * (c / (2 * (b : ℝ) ^ K N)))
    (hshort : ∀ᶠ N in atTop, R N ≤
      (d N : ℝ) * (Real.log (N : ℝ) - Real.log (P N : ℝ)) / (4 * C) * ((K N / 2 : ℕ) : ℝ)) :
    ∀ᶠ N in atTop, R N ≤ (N : ℝ) * (1 - radixDiscrepancy b x N) := by
  filter_upwards [hbudget, hindex, hspace, hcost, hlong, hshort] with N hE hi hs he hl hr
  obtain ⟨hp, hpn, hk, hkp, hd⟩ := hi
  exact (le_min hl hr).trans (radix_deficit_of_budget hb hc hn h0 hhit hp hpn hk hkp hC hd hs he hE)

end NormalityChecker.Phase88Discrepancy
