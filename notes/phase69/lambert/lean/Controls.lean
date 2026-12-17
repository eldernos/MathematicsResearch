import Rearrangement
import LambertDigits.Correlation.Natural.MainTheorems
import LambertDigits.Distribution.FullyActive

/-! The natural-frequency endpoints are for the original Lambert sums,
including squarefree restriction before expanding the denominator. -/
namespace Five
open LambertDigits LambertDigits.Correlation.Natural
open Filter Finset
open scoped Topology
noncomputable section

theorem ordinary_value : named .ordinary 2 =
    Digits.Foundation.BinaryObstruction.erdosBorwein 2 := by
  simp [named, restrictIndex, plus, Digits.Foundation.BinaryObstruction.erdosBorwein, sub_eq_add_neg]

theorem star_coeff (n : ℕ) :
    (raw .star).coeff n = (2:ℤ) ^ Digits.Laws.omega n := by
  have ho : Digits.Laws.omega n = n.factorization.support.card := by
    rw [Digits.Laws.omega, ArithmeticFunction.cardDistinctFactors_apply,
        Nat.support_factorization, Nat.primeFactors, List.card_toFinset]
  rw [ho, coefficients, Finset.sdiff_singleton_eq_erase]
  have rest : (∏ p ∈ n.factorization.support.erase 2, G .star (n.factorization p)) =
      ∏ _p ∈ n.factorization.support.erase 2, (2:ℤ) := by
    apply prod_congr rfl
    intro p hp
    have hn := Finsupp.mem_support_iff.mp (mem_of_mem_erase hp)
    simp [G, hn]
  rw [rest, ← Finset.prod_const]
  by_cases h : 2 ∈ n.factorization.support
  · rw [← mul_prod_erase _ (fun _ => (2:ℤ)) h]
    simp [H, Finsupp.mem_support_iff.mp h]
  · have hn : n.factorization 2 = 0 := by simpa only [Finsupp.mem_support_iff,not_not] using h
    rw [erase_eq_of_notMem h, hn, H0, one_mul]

theorem squarefree_value : named .star 2 = Digits.Laws.qTwo := by
  rw [← series_identity .star (show 2 ≤ 2 by decide), Resonance.ZeroBlocks.seriesValue,
     Digits.Laws.qTwo, ← tsum_pnat_eq_tsum_of_eq_zero (f := fun n : ℕ =>
       if n = 0 then 0 else (2:ℝ)^Digits.Laws.omega n / (2:ℝ)^n) (by simp)]
  apply tsum_congr
  intro n
  simp [star_coeff, n.pos.ne']

theorem ordinary_endpoint :
    Tendsto (natWordFrequencyReal 2 1 (named .ordinary 2) 0) atTop
      (𝓝 Certificates.pZeroErdosBorwein) ∧
    (50754291 / 10 ^ 8 : ℝ) ≤ Certificates.pZeroErdosBorwein ∧
    Certificates.pZeroErdosBorwein ≤ (50754579 / 10 ^ 8 : ℝ) := by
  rw [ordinary_value]
  exact erdosBorwein_zero_frequency_nat LambertDigits.Distribution.theoremAS_fullyActive

theorem squarefree_endpoint :
    Tendsto (natWordFrequencyReal 2 1 (named .star 2) 0) atTop
      (𝓝 Certificates.pZeroQTwo) ∧
    (5140071734829 / 10 ^ 13 : ℝ) ≤ Certificates.pZeroQTwo ∧
    Certificates.pZeroQTwo ≤ (5140071734830 / 10 ^ 13 : ℝ) := by
  rw [squarefree_value]
  exact qTwo_zero_frequency_nat LambertDigits.Distribution.theoremAS_fullyActive

#print axioms ordinary_value
#print axioms star_coeff
#print axioms squarefree_value
#print axioms ordinary_endpoint
#print axioms squarefree_endpoint
end
end Five
