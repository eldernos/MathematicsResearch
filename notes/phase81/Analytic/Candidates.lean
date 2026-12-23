import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Rat.Defs

open scoped BigOperators

namespace Phase81Analytic

def oddProduct (j : ℕ) : ℚ := ∏ i ∈ Finset.range j, (2 * (i : ℚ) + 1)

def fall (n j : ℕ) : ℚ := ∏ i ∈ Finset.range j, ((n : ℚ) - (i : ℚ))

def wallis (n : ℕ) : ℚ := (n.factorial : ℚ) / oddProduct (n + 1)

def centeredCoeff (n j : ℕ) : ℚ :=
  ∑ k ∈ Finset.range (j + 1), (j.choose k : ℚ) * (-2 : ℚ) ^ (j - k) * wallis (n - k)

/-- Candidate theorem type. The guard puts all terms at nonnegative indices. -/
def centeredCoeff_fall : Prop :=
  ∀ n j : ℕ, j ≤ n → centeredCoeff n j / wallis n = oddProduct j / fall n j

def truncatedCoeff (b : ℕ → ℚ) (n : ℕ) : ℚ :=
  ∑ k ∈ Finset.range (n + 1), b k * wallis (n - k)

def truncatedJet (b : ℕ → ℚ) (K j : ℕ) : ℚ :=
  ∑ k ∈ Finset.range (K + 1), b k * (k.choose j : ℚ) * 2 ^ (k - j)

/-- Candidate theorem type. The jets are Taylor coefficients at 2. -/
def triangularCoeff_fall : Prop :=
  ∀ (b : ℕ → ℚ) (n K : ℕ), K ≤ n → (∀ k : ℕ, K < k → b k = 0) →
    truncatedCoeff b n / wallis n =
      ∑ j ∈ Finset.range (K + 1), truncatedJet b K j * (oddProduct j / fall n j)

end Phase81Analytic
