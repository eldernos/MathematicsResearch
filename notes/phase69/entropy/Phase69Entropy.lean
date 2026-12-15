/-
Phase 69 · Entropy and prediction (Appendix A) · finite/analytic kernel lemmas.

Standalone file.  Check with
  lake env lean Phase69Entropy.lean
from a Mathlib checkout pinned like the project (Lean 4.36.0).

What is formalized (and only this):
* `poisson_parity_hasSum` : `E (-1)^N = exp (-2 l)` for `N ~ Poisson(l)`.
* `poisson_odd_hasSum` : the odd-count mass of a Poisson law of mean `l` is
  `(1 - exp (-2 l)) / 2`  (the quantity `q_k`, Theorem 1); `(1 - (-1)^n)/2` is
  the indicator of odd `n`.
* `floor_half_add` : the reverse-time carry recursion
  `⌊(s + t)/2⌋ = (s + ⌊t⌋) / 2` for integer `s`, real `t` (floor division).
* `bit_carry` : `s + ⌊t⌋ = 2 * ⌊(s+t)/2⌋ + (s + ⌊t⌋) % 2`, i.e. digit and carry.
* `errors_injective` : for a deterministic finite-state predictor and a fixed
  start state, the error vector determines the input word (sequential decoding,
  Theorem 2).  `card_words_le` is the counting form.
The probabilistic statements (entropy rate, finite-state dimension, the
arithmetic transfer) are NOT formalized here.
-/
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Data.Finset.Card
import Mathlib.Tactic

open Real

namespace Phase69Entropy

theorem exp_hasSum (x : ℝ) : HasSum (fun n : ℕ => x ^ n / (n.factorial : ℝ)) (Real.exp x) := by
  have h := NormedSpace.expSeries_div_hasSum_exp x
  rwa [← congrFun Real.exp_eq_exp_ℝ x] at h

/-- Poisson total mass. -/
theorem poisson_mass_hasSum (l : ℝ) :
    HasSum (fun n : ℕ => Real.exp (-l) * (l ^ n / (n.factorial : ℝ))) 1 := by
  have h := (exp_hasSum l).mul_left (Real.exp (-l))
  rwa [← Real.exp_add, neg_add_cancel, Real.exp_zero] at h

/-- Poisson parity: `E (-1)^N = exp (-2 l)`. -/
theorem poisson_parity_hasSum (l : ℝ) :
    HasSum (fun n : ℕ => Real.exp (-l) * (l ^ n / (n.factorial : ℝ)) * (-1) ^ n)
      (Real.exp (-2 * l)) := by
  have h := (exp_hasSum (-l)).mul_left (Real.exp (-l))
  have e : Real.exp (-l) * Real.exp (-l) = Real.exp (-2 * l) := by
    rw [← Real.exp_add]; ring_nf
  rw [e] at h
  convert h using 1
  funext n
  rw [neg_pow]; ring

/-- Odd-count mass of a Poisson law of mean `l`. -/
theorem poisson_odd_hasSum (l : ℝ) :
    HasSum (fun n : ℕ => Real.exp (-l) * (l ^ n / (n.factorial : ℝ)) * ((1 - (-1) ^ n) / 2))
      ((1 - Real.exp (-2 * l)) / 2) := by
  have h := ((poisson_mass_hasSum l).sub (poisson_parity_hasSum l)).div_const 2
  convert h using 1
  funext n
  ring

/-- The same mass is strictly between `0` and `1/2` for `l > 0`. -/
theorem odd_mass_bounds {l : ℝ} (hl : 0 < l) :
    0 < (1 - Real.exp (-2 * l)) / 2 ∧ (1 - Real.exp (-2 * l)) / 2 < 1 / 2 := by
  have h1 : Real.exp (-2 * l) < 1 := Real.exp_lt_one_iff.mpr (by linarith)
  have h2 : 0 < Real.exp (-2 * l) := Real.exp_pos _
  constructor <;> linarith

/-- Reverse-time carry recursion: `C_{i-1} = ⌊(S_i + C_i)/2⌋` with `C = ⌊T⌋`. -/
theorem floor_half_add (s : ℤ) (t : ℝ) :
    ⌊((s : ℝ) + t) / 2⌋ = (s + ⌊t⌋) / 2 := by
  set n : ℤ := s + ⌊t⌋ with hn
  have hfl : ⌊(s : ℝ) + t⌋ = n := by
    rw [hn, add_comm (s : ℝ) t, Int.floor_add_intCast, add_comm]
  have h1 : (n : ℝ) ≤ (s : ℝ) + t := by rw [← hfl]; exact Int.floor_le _
  have h2 : (s : ℝ) + t < n + 1 := by rw [← hfl]; exact Int.lt_floor_add_one _
  rw [Int.floor_eq_iff]
  have c1 : (2 : ℝ) * ((n / 2 : ℤ) : ℝ) ≤ n := by
    have : (2 * (n / 2) : ℤ) ≤ n := by omega
    exact_mod_cast this
  have c2 : (n : ℝ) + 1 ≤ 2 * ((n / 2 : ℤ) : ℝ) + 2 := by
    have : (n + 1 : ℤ) ≤ 2 * (n / 2) + 2 := by omega
    exact_mod_cast this
  constructor
  · rw [le_div_iff₀ (by norm_num : (0 : ℝ) < 2)]; linarith
  · rw [div_lt_iff₀ (by norm_num : (0 : ℝ) < 2)]; linarith

/-- Digit and carry: the integer `U = S_i + C_i` splits as `2 C_{i-1} + X_i`. -/
theorem bit_carry (s : ℤ) (t : ℝ) :
    s + ⌊t⌋ = 2 * ⌊((s : ℝ) + t) / 2⌋ + (s + ⌊t⌋) % 2 := by
  rw [floor_half_add]; omega

/-- A deterministic finite-state predictor: emit a guess, then update with the true bit. -/
structure Predictor (σ : Type*) where
  guess : σ → Bool
  next : σ → Bool → σ

/-- Error vector of a predictor started in state `s` on a word. -/
def errors {σ : Type*} (P : Predictor σ) : σ → List Bool → List Bool
  | _, [] => []
  | s, b :: bs => (b != P.guess s) :: errors P (P.next s b) bs

theorem errors_length {σ : Type*} (P : Predictor σ) (s : σ) (w : List Bool) :
    (errors P s w).length = w.length := by
  induction w generalizing s with
  | nil => rfl
  | cons b bs ih => simp [errors, ih]

/-- Sequential decoding: start state and error vector determine the word. -/
theorem errors_injective {σ : Type*} (P : Predictor σ) (s : σ) :
    Function.Injective (errors P s) := by
  intro w₁ w₂ h
  induction w₁ generalizing s w₂ with
  | nil => cases w₂ with
    | nil => rfl
    | cons b bs => simp [errors] at h
  | cons b bs ih => cases w₂ with
    | nil => simp [errors] at h
    | cons c cs =>
      simp only [errors, List.cons.injEq] at h
      obtain ⟨hb, ht⟩ := h
      have hbc : b = c := by
        cases b <;> cases c <;> cases P.guess s <;> simp_all
      subst hbc
      rw [ih (P.next s b) ht]

/-- Counting form: among words of length `m`, those on which a fixed predictor from a
fixed state makes exactly the error pattern in a set `E` number at most `|E|`. -/
theorem card_words_le {σ : Type*} (P : Predictor σ) (s : σ) (W E : Finset (List Bool))
    (hW : ∀ w ∈ W, errors P s w ∈ E) : W.card ≤ E.card :=
  Finset.card_le_card_of_injOn (errors P s) (fun w hw => hW w hw)
    (fun _ _ _ _ h => errors_injective P s h)

end Phase69Entropy

/-! Axiom audit (must list only `propext`, `Classical.choice`, `Quot.sound`). -/
#print axioms Phase69Entropy.poisson_odd_hasSum
#print axioms Phase69Entropy.poisson_parity_hasSum
#print axioms Phase69Entropy.odd_mass_bounds
#print axioms Phase69Entropy.floor_half_add
#print axioms Phase69Entropy.bit_carry
#print axioms Phase69Entropy.errors_injective
#print axioms Phase69Entropy.card_words_le
