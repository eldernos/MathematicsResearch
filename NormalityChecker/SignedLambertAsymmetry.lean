module

public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Tactic

@[expose] public section

open Finset

namespace NormalityChecker.SignedLambertAsymmetry

/-- Coefficient of the alternating Lambert series. -/
def coefficient (m : ℕ) : ℤ := ∑ t ∈ m.divisors, (-1 : ℤ) ^ (t - 1)

private theorem coefficient_two_pow_mul {u : ℕ} (hu : ¬ 2 ∣ u) (k : ℕ) :
    coefficient (2 ^ k * u) = (1 - (k : ℤ)) * (u.divisors.card : ℤ) := by
  have hu0 : u ≠ 0 := by rintro rfl; exact hu (dvd_zero 2)
  have hpow : (2 ^ k : ℕ) ≠ 0 := pow_ne_zero _ (by decide)
  have hcop := (Nat.prime_two.coprime_iff_not_dvd.mpr hu).pow_left k
  have hfilter : ((2 ^ k * u).divisors.filter fun t => ¬ 2 ∣ t) = u.divisors := by
    ext t
    rw [mem_filter, Nat.mem_divisors, Nat.mem_divisors]
    constructor
    · rintro ⟨⟨ht, _⟩, ht₂⟩
      exact ⟨((Nat.prime_two.coprime_iff_not_dvd.mpr ht₂).symm.pow_right k).dvd_of_dvd_mul_left ht,
        hu0⟩
    · rintro ⟨ht, _⟩
      exact ⟨⟨ht.trans (dvd_mul_left u (2 ^ k)), mul_ne_zero hpow hu0⟩,
        fun ht₂ => hu (ht₂.trans ht)⟩
  have hsign (t : ℕ) (ht : t ∈ (2 ^ k * u).divisors) :
      (-1 : ℤ) ^ (t - 1) = (if ¬ 2 ∣ t then 2 else 0) - 1 := by
    have ht0 := Nat.pos_of_mem_divisors ht
    simp only [neg_one_pow_eq_ite, Nat.even_iff]
    split_ifs <;> norm_num <;> omega
  have hcount : (2 ^ k * u).divisors.card = (k + 1) * u.divisors.card := by
    rw [hcop.card_divisors_mul, Nat.divisors_prime_pow Nat.prime_two, card_map, card_range]
  unfold coefficient
  rw [sum_congr rfl hsign, sum_sub_distrib, ← sum_filter, hfilter, sum_const, sum_const, hcount]
  ring

/-- Factoring out the exact power of two gives the alternating divisor-sum identity. -/
theorem coefficient_valuation {m : ℕ} (hm : 0 < m) :
    coefficient m = (1 - (m.factorization 2 : ℤ)) *
      (((m / 2 ^ m.factorization 2).divisors.card : ℕ) : ℤ) := by
  conv_lhs => rw [← Nat.ordProj_mul_ordCompl_eq_self m 2]
  exact coefficient_two_pow_mul (Nat.not_dvd_ordCompl Nat.prime_two hm.ne') _

/-- The coefficient is the odd divisor-count term minus a divisor-count term
supported on multiples of four. -/
theorem coefficient_decomposition {m : ℕ} (hm : 0 < m) :
    coefficient m = (if ¬ 2 ∣ m then (m.divisors.card : ℤ) else 0) -
      (if 4 ∣ m then ((m / 4).divisors.card : ℤ) else 0) := by
  obtain ⟨k, u, hu, rfl⟩ : ∃ k u : ℕ, (¬ 2 ∣ u) ∧ m = 2 ^ k * u :=
    ⟨m.factorization 2, _, Nat.not_dvd_ordCompl Nat.prime_two hm.ne',
      (Nat.ordProj_mul_ordCompl_eq_self m 2).symm⟩
  rw [coefficient_two_pow_mul hu]
  cases k with
  | zero =>
    have h₄ : ¬ 4 ∣ u := fun h => hu (dvd_trans (by decide : 2 ∣ 4) h)
    simp [hu, h₄]
  | succ k =>
    cases k with
    | zero =>
      have h₄ : ¬ 4 ∣ 2 * u := by omega
      norm_num [h₄]
    | succ k =>
      rw [show (2 : ℕ) ^ (k + 1 + 1) * u = 4 * (2 ^ k * u) by rw [pow_succ, pow_succ]; ring]
      have h₂ : 2 ∣ 4 * (2 ^ k * u) := (by decide : 2 ∣ 4).trans (dvd_mul_right _ _)
      have hcount : (2 ^ k * u).divisors.card = (k + 1) * u.divisors.card := by
        rw [((Nat.prime_two.coprime_iff_not_dvd.mpr hu).pow_left k).card_divisors_mul,
          Nat.divisors_prime_pow Nat.prime_two, card_map, card_range]
      rw [ite_eq_right (not_not_intro h₂), ite_eq_left (dvd_mul_right _ _),
        Nat.mul_div_cancel_left _ (by decide : 0 < 4), hcount]
      push_cast
      ring

theorem coefficient_pos_of_odd {m : ℕ} (hm : Odd m) : 0 < coefficient m := by
  have hmod := Nat.odd_iff.mp hm
  have h₀ : 0 < m := by omega
  have h₂ : ¬ 2 ∣ m := by omega
  have h₄ : ¬ 4 ∣ m := by omega
  rw [coefficient_decomposition h₀, ite_eq_left h₂, ite_eq_right h₄, sub_zero]
  exact_mod_cast card_pos.mpr ⟨1, Nat.mem_divisors.mpr ⟨one_dvd _, h₀.ne'⟩⟩

theorem coefficient_zero_of_mod_four {m : ℕ} (hm : m % 4 = 2) : coefficient m = 0 := by
  have h₂ : 2 ∣ m := by omega
  have h₄ : ¬ 4 ∣ m := by omega
  simp [coefficient_decomposition (by omega : 0 < m), h₂, h₄]

theorem coefficient_neg_of_four_dvd {m : ℕ} (hm : 0 < m) (h₄ : 4 ∣ m) :
    coefficient m < 0 := by
  have h₂ : 2 ∣ m := (by decide : 2 ∣ 4).trans h₄
  have h₀ : m / 4 ≠ 0 := by omega
  rw [coefficient_decomposition hm, ite_eq_right (not_not_intro h₂), ite_eq_left h₄, zero_sub, neg_lt_zero]
  exact_mod_cast card_pos.mpr ⟨1, Nat.mem_divisors.mpr ⟨one_dvd _, h₀⟩⟩

/-- The cubic lower test for the indicator of an empty competing packet count. -/
def p3 (n : ℕ) : ℚ := (1 - n) * (5 * n - 17) ^ 2 / 289

theorem p3_minorant : p3 0 = 1 ∧ ∀ n : ℕ, 1 ≤ n → p3 n ≤ 0 := by
  refine ⟨by norm_num [p3], fun n hn => ?_⟩
  have hn' : (1 : ℚ) ≤ n := by exact_mod_cast hn
  exact div_nonpos_of_nonpos_of_nonneg
    (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hn') (sq_nonneg _)) (by norm_num)

theorem p3_falling_factorial (n : ℕ) :
    p3 n = 1 - (n : ℚ) + (120 / 289 : ℚ) * n * (n - 1) -
      (25 / 289 : ℚ) * n * (n - 1) * (n - 2) := by
  unfold p3
  ring

/-- The cubic obtained by replacing falling factorials by the corresponding powers. -/
noncomputable def Q3 (t : ℝ) : ℝ := 1 - t + 120 / 289 * t ^ 2 - 25 / 289 * t ^ 3

theorem Q3_integral :
    (2 / 3 : ℝ) * (∫ t in (0 : ℝ)..(191 / 100), Q3 t) = (3526006879 / 6936000000 : ℝ) ∧
      (1 / 2 : ℝ) < (2 / 3 : ℝ) * (∫ t in (0 : ℝ)..(191 / 100), Q3 t) := by
  have h : (2 / 3 : ℝ) * (∫ t in (0 : ℝ)..(191 / 100), Q3 t) = 3526006879 / 6936000000 := by
    unfold Q3
    rw [intervalIntegral.integral_sub, intervalIntegral.integral_add, intervalIntegral.integral_sub,
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul,
      intervalIntegral.integral_const, integral_id, integral_pow, integral_pow]
    · norm_num
    all_goals exact Continuous.intervalIntegrable (by fun_prop) ..
  exact ⟨h, h.symm ▸ (by norm_num : (1 / 2 : ℝ) < 3526006879 / 6936000000)⟩

end NormalityChecker.SignedLambertAsymmetry
