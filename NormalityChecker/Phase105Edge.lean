module

public import Mathlib.Algebra.CharP.Lemmas
public import Mathlib.Algebra.Ring.Parity
public import Mathlib.Data.Nat.GCD.Basic
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.Ring

@[expose] public section
namespace NormalityChecker.Phase105

variable {K : Type*} [Field K]

/-- At a root of the residual logarithmic derivative, the second term of the
scaled value is determined by the first. -/
theorem two_term_value_at_critical {i j : ℕ} {u v z : K} (hj : (j : K) ≠ 0)
    (hz : (i : K) * u * z ^ i + (j : K) * v * z ^ j = 0) :
    u * z ^ i + v * z ^ j = (1 - (i : K) / (j : K)) * u * z ^ i := by
  field_simp
  linear_combination hz

private theorem critical_gap_equation {i j : ℕ} {u v z : K} (hij : i ≤ j)
    (hz : z ≠ 0) (h : (i : K) * u * z ^ i + (j : K) * v * z ^ j = 0) :
    (i : K) * u + (j : K) * v * z ^ (j - i) = 0 := by
  have hsplit : i + (j - i) = j := by omega
  apply (mul_eq_zero.mp ?_).resolve_left (pow_ne_zero i hz)
  calc
    z ^ i * ((i : K) * u + (j : K) * v * z ^ (j - i)) =
        (i : K) * u * z ^ i + (j : K) * v * z ^ (i + (j - i)) := by
          rw [pow_add]
          ring
    _ = 0 := by rw [hsplit, h]

/-- With a common residual scaling and sign multipliers on the two coefficients
at the reciprocal end, the gap powers of two unit critical points agree up to sign. -/
theorem two_term_critical_gap_sq_eq {i j : ℕ} {u v σ τ z w : K} (hij : i ≤ j)
    (hj : (j : K) ≠ 0) (hv : v ≠ 0) (hz : z ≠ 0) (hw : w ≠ 0)
    (hσ : σ ^ 2 = 1) (hτ : τ ^ 2 = 1)
    (hderiv : (i : K) * u * z ^ i + (j : K) * v * z ^ j = 0)
    (hrecip : (i : K) * (σ * u) * w ^ i + (j : K) * (τ * v) * w ^ j = 0) :
    (w ^ (j - i)) ^ 2 = (z ^ (j - i)) ^ 2 := by
  have hgap := critical_gap_equation hij hz hderiv
  have hgap' := critical_gap_equation hij hw hrecip
  have hsign : σ * z ^ (j - i) = τ * w ^ (j - i) := by
    apply mul_left_cancel₀ (mul_ne_zero hj hv)
    linear_combination σ * hgap - hgap'
  simpa only [mul_pow, hσ, hτ, one_mul] using (congrArg (· ^ (2 : ℕ)) hsign).symm

private theorem power_ne_neg_of_pow_eq [NeZero (2 : K)] {n i : ℕ} {z w : K}
    (hz : z ≠ 0) (hpow : w ^ n = z ^ n) (hodd : Odd (n / n.gcd i)) :
    w ^ i ≠ -(z ^ i) := by
  let g := n.gcd i
  have hn : n / g * g = n := Nat.div_mul_cancel (Nat.gcd_dvd_left n i)
  have hi : i / g * g = i := Nat.div_mul_cancel (Nat.gcd_dvd_right n i)
  have hexponent : i * (n / g) = n * (i / g) := calc
    i * (n / g) = (i / g * g) * (n / g) := congrArg (· * (n / g)) hi.symm
    _ = (n / g * g) * (i / g) := by ac_rfl
    _ = n * (i / g) := congrArg (· * (i / g)) hn
  have hpower : (w ^ i) ^ (n / g) = (z ^ i) ^ (n / g) := by
    simpa only [← pow_mul, hexponent] using congrArg (· ^ (i / g)) hpow
  intro hneg
  rw [hneg, hodd.neg_pow] at hpower
  have hzero : (2 : K) * (z ^ i) ^ (n / g) = 0 := by linear_combination -hpower
  exact (mul_ne_zero (NeZero.ne 2) (pow_ne_zero _ (pow_ne_zero _ hz))) hzero

/-- When the ratio of the first-lag powers has odd order, a negative partner is
possible exactly when conjugation negates the first coefficient and those powers
agree. The two reciprocal coefficients use the same scaling as the first end. -/
theorem two_term_reciprocal_value_eq_neg_iff [NeZero (2 : K)]
    {i j : ℕ} {u v σ τ z w : K} (hij : i < j) (hj : (j : K) ≠ 0)
    (hd : ((j - i : ℕ) : K) ≠ 0) (hu : u ≠ 0) (hv : v ≠ 0)
    (hz : z ≠ 0) (hw : w ≠ 0) (hσ : σ ^ 2 = 1) (hτ : τ ^ 2 = 1)
    (hodd : Odd ((2 * (j - i)) / (2 * (j - i)).gcd i))
    (hderiv : (i : K) * u * z ^ i + (j : K) * v * z ^ j = 0)
    (hrecip : (i : K) * (σ * u) * w ^ i + (j : K) * (τ * v) * w ^ j = 0) :
    (σ * u) * w ^ i + (τ * v) * w ^ j = -(u * z ^ i + v * z ^ j) ↔
      σ = -1 ∧ w ^ i = z ^ i := by
  have hpow := two_term_critical_gap_sq_eq hij.le hj hv hz hw hσ hτ hderiv hrecip
  have hpow' : w ^ (2 * (j - i)) = z ^ (2 * (j - i)) := by
    simpa only [← pow_mul, Nat.mul_comm (j - i) 2] using hpow
  have hnot := power_ne_neg_of_pow_eq hz hpow' hodd
  let c := (1 - (i : K) / (j : K)) * u
  have hc : c ≠ 0 := by
    apply mul_ne_zero _ hu
    intro h
    have hcast := (div_eq_iff hj).mp (sub_eq_zero.mp h).symm
    apply hd
    rw [Nat.cast_sub hij.le, sub_eq_zero]
    simpa only [one_mul] using hcast.symm
  have hleft : u * z ^ i + v * z ^ j = c * z ^ i := two_term_value_at_critical hj hderiv
  have hright : (σ * u) * w ^ i + (τ * v) * w ^ j = c * (σ * w ^ i) := by
    rw [two_term_value_at_critical hj hrecip]
    dsimp [c]
    ring
  rw [hleft, hright, ← mul_neg, mul_right_inj' hc]
  constructor
  · intro h
    rcases eq_or_eq_neg_of_sq_eq_sq σ 1 (by simpa only [one_pow] using hσ) with h₁ | h₂
    · exact (hnot (by simpa only [h₁, one_mul] using h)).elim
    · exact ⟨h₂, by simpa only [h₂, neg_mul, one_mul, neg_inj] using h⟩
  · rintro ⟨rfl, h⟩
    simp [h]

/-- At the first edge of the distinct-slope width-six case, the normalized
lag-four coefficient stays fixed and conjugation multiplies the lag-five
coefficient by `(-1)^r`. The two scaled critical values coincide and have no
negative partner within this pair. -/
theorem width_six_first_edge_values [CharP K 7] (r : ℕ) {v z w : K}
    (hv : v ≠ 0) (hz : z ≠ 0) (hw : w ≠ 0)
    (hderiv : 4 * z ^ 4 + 5 * v * z ^ 5 = 0)
    (hrecip : 4 * w ^ 4 + 5 * ((-1 : K) ^ r * v) * w ^ 5 = 0) :
    z ^ 4 + v * z ^ 5 = z ^ 4 / 5 ∧
      w ^ 4 + ((-1 : K) ^ r * v) * w ^ 5 = z ^ 4 / 5 ∧
      w ^ 4 + ((-1 : K) ^ r * v) * w ^ 5 ≠ -(z ^ 4 + v * z ^ 5) := by
  have hfive : (5 : K) ≠ 0 := by
    intro h
    exact (by decide : ¬ 7 ∣ (5 : ℕ)) ((CharP.cast_eq_zero_iff K 7 5).mp h)
  have htwo : (2 : K) ≠ 0 := by
    intro h
    exact (by decide : ¬ 7 ∣ (2 : ℕ)) ((CharP.cast_eq_zero_iff K 7 2).mp h)
  have hsign : ((-1 : K) ^ r) ^ 2 = 1 := by
    rw [← pow_mul, Nat.mul_comm r, pow_mul]
    simp
  have hleft : (4 : K) * (1 : K) * z ^ 4 + (5 : K) * v * z ^ 5 = 0 := by
    simpa only [mul_one] using hderiv
  have hright : (4 : K) * (1 * (1 : K)) * w ^ 4 +
      (5 : K) * ((-1 : K) ^ r * v) * w ^ 5 = 0 := by
    simpa only [mul_one] using hrecip
  have hsq := two_term_critical_gap_sq_eq (i := 4) (j := 5) (by decide) hfive hv hz hw
    (by simp) hsign hleft hright
  have hfour : w ^ 4 = z ^ 4 := by
    simpa only [← pow_mul, Nat.reduceSub, Nat.reduceMul] using congrArg (· ^ (2 : ℕ)) hsq
  have hvalue : z ^ 4 + v * z ^ 5 = z ^ 4 / 5 := by
    apply (eq_div_iff hfive).2
    linear_combination hderiv
  have hvalue' : w ^ 4 + ((-1 : K) ^ r * v) * w ^ 5 = z ^ 4 / 5 := by
    rw [← hfour]
    apply (eq_div_iff hfive).2
    linear_combination hrecip
  refine ⟨hvalue, hvalue', ?_⟩
  rw [hvalue, hvalue']
  intro h
  have hzero : (2 : K) * (z ^ 4 / 5) = 0 := by linear_combination h
  exact (mul_ne_zero htwo (div_ne_zero (pow_ne_zero _ hz) hfive)) hzero

end NormalityChecker.Phase105
