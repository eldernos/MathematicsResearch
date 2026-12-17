import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! A finite potential certificate for the signed plus model at stretch one.
This isolates the exact probabilistic input. No Lambert-series transfer or
bound for a jump probability is assumed as an axiom. -/
namespace SignedWitness
set_option maxRecDepth 8000
set_option maxHeartbeats 3000000
open Finset

/-- At index j, a lower bound in units of 1/100000 on Pr(S = j-16). -/
def column : List ℕ := [13,79,35,12,27,17,67,353,181,155,224,522,675,3000,1929,8678,
  50935,20683,4866,4069,1510,550,268,103,70,202,82,20,16,6,5,20,8]

/-- Index i stands for the integer carry i - 24. Zero outside the list. -/
def table : List ℕ := [676687,563807,610501,513418,640074,531346,596387,520234,
  697539,588782,637310,539947,662870,550896,609856,527482,691130,582069,634639,
  542587,678308,575328,649361,581055,773650,668677,719797,623176,745217,631853,
  687682,601556,757368,644059,689824,591764,716491,606326,668921,590497,763386,
  652601,698319,598584,717404,602893,657917,572095,729399]

def payoff (i : Fin 49) : ℕ := if i.val % 2 = 0 then 1 else 0

def dot (v : ℕ → ℕ) (i : ℕ) : List ℕ → ℕ → ℕ
  | [], _ => 0
  | w :: ws, j => w * v ((i+j+8)/2) + dot v i ws (j+1)

def pot (i : ℕ) : ℕ := table[i]?.getD 0

/-- The finite computation is kernel reduction, including the negative carry offsets. -/
theorem rows : ∀ i : Fin 49, 5530826130 + 100000 * pot i.val ≤
    10000000000 * payoff i + dot pot i.val column 0 := by
  decide +kernel

/-- Only a subinvariant lower transition matrix on the indicated states
is needed. The input condition is tested on arbitrary nonnegative
integer-valued functions; no assumption about the optimum is made. -/
def Dominates (m : Fin 49 → ℝ) : Prop :=
  ∀ v : ℕ → ℕ, (∀ i, 49 ≤ i → v i = 0) →
  ∑ i : Fin 49, m i * (dot v i.val column 0 : ℝ) ≤
    100000 * ∑ i : Fin 49, m i * (v i.val : ℝ)

theorem even_lower (m : Fin 49 → ℝ) (hm : ∀ i, 0 ≤ m i)
    (hmass : (11:ℝ)/12 ≤ ∑ i, m i) (hD : Dominates m) :
    (2027969581:ℝ)/4000000000 ≤ ∑ i, m i * (payoff i : ℝ) := by
  have hz : ∀ i, 49 ≤ i → pot i = 0 := by
    intro i hi
    have ht : table.length ≤ i := hi
    simp [pot, List.getElem?_eq_none ht]
  have h := hD pot hz
  have hp (i : Fin 49) : 5530826130 * m i + 100000 * (m i * (pot i.val : ℝ)) ≤
      10000000000 * (m i * (payoff i : ℝ)) + m i * (dot pot i.val column 0 : ℝ) := by
    have hc : (5530826130:ℝ) + 100000 * (pot i.val : ℝ) ≤
        10000000000 * (payoff i : ℝ) + (dot pot i.val column 0 : ℝ) := by
      exact_mod_cast rows i
    linarith only [mul_le_mul_of_nonneg_left hc (hm i)]
  have hsum := Finset.sum_le_sum (s := Finset.univ) (fun i _ => hp i)
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum] at hsum
  linarith only [hsum, h, hmass]

theorem bias (m : Fin 49 → ℝ) (hm : ∀ i, 0 ≤ m i)
    (hmass : (11:ℝ)/12 ≤ ∑ i, m i) (hD : Dominates m)
    (pEven pZero : ℝ) (hp : ∑ i, m i * (payoff i : ℝ) ≤ pEven)
    (parity : 2*pZero-1 = Real.exp (-(3:ℝ)/2) * (2*pEven-1)) :
    1/2 < pZero := by
  have h := (even_lower m hm hmass hD).trans hp
  have he : 0 < 2*pEven-1 := by linarith
  linarith [mul_pos (Real.exp_pos (-(3:ℝ)/2)) he]

#print axioms rows
#print axioms even_lower
#print axioms bias
end SignedWitness
