import Main
import NormalityChecker.Phase60AllRadixDiscrepancy

/-! # Closed all-radix discrepancy for π and its rational-affine images -/

open Filter Finset NormalityChecker NormalityChecker.Phase60AllRadixDiscrepancy

namespace Phase61.PiComposition

theorem yu_piSmoothBound : SmoothBound Real.pi :=
  PiPower.prime_support_bound

theorem pi_all_radix_discrepancy_gap (b : ℕ) (hb : 2 ≤ b) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b Real.pi N) / (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_pi_of_smoothBound hb yu_piSmoothBound

theorem pi_affine_all_radix_discrepancy_gap (b : ℕ) (hb : 2 ≤ b)
    (u v : ℚ) (hu : u ≠ 0) :
    Tendsto (fun N : ℕ =>
      (N : ℝ) * (1 - radixDiscrepancy b ((u : ℝ) * Real.pi + (v : ℝ)) N) /
        (Real.log (N : ℝ)) ^ 2) atTop atTop :=
  tendsto_radix_gap_pi_affine_of_smoothBound hb u v hu yu_piSmoothBound

theorem pi_base4_proportional_window_hits {η : ℝ} (hη : 0 < η) (m : ℕ) :
    ∀ᶠ T : ℝ in atTop, ∃ S : Finset ℕ, S.card = m ∧
      ∀ n ∈ S, n ∈ Base4LagHits Real.pi ∧ T < (n : ℝ) ∧ (n : ℝ) ≤ (1 + η) * T :=
  tendsto_base4Lag_proportional_window_hits_of_smoothBound yu_piSmoothBound hη m

theorem pi_base4_folded_proportional_window_hits {η : ℝ} (hη : 0 < η) (m : ℕ) :
    ∀ᶠ T : ℝ in atTop, ∃ S : Finset ℕ, S.card = m ∧
      ∀ n ∈ S, n ∈ Base4FoldedLagHits Real.pi ∧ T < (n : ℝ) ∧ (n : ℝ) ≤ (1 + η) * T :=
  tendsto_proportional_window_hits (base4FoldedLagHitWait_of_smoothBound yu_piSmoothBound) hη m

#print axioms PiPower.prime_support_bound
#print axioms yu_piSmoothBound
#print axioms pi_all_radix_discrepancy_gap
#print axioms pi_affine_all_radix_discrepancy_gap
#print axioms pi_base4_proportional_window_hits
#print axioms pi_base4_folded_proportional_window_hits

end Phase61.PiComposition
