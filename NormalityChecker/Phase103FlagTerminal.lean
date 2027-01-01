module

public import NormalityChecker.Phase103FlagCore

/-! Terminal relative likelihood comparison for the binomial upper tail: moving the
success probability by at most `8/(n+2)^10` changes `binMass n h` by a factor
within `exp (±32/(n+2)^9)`, uniformly in the threshold `h`. -/

@[expose] public section
noncomputable section
open Finset Real
namespace NormalityChecker.Phase103

lemma le_mul_exp_four_dist {p q : ℝ} (hp : 1/4 ≤ p) :
    q ≤ p * exp (4 * |q - p|) := by
  have h1 : q - p ≤ |q - p| := le_abs_self _
  have h2 : |q - p| ≤ p * (4 * |q - p|) := by
    nlinarith [abs_nonneg (q - p)]
  have h3 : p * (4 * |q - p| + 1) ≤ p * exp (4 * |q - p|) :=
    mul_le_mul_of_nonneg_left (add_one_le_exp _) (by linarith)
  linarith

/-- Two-sided parameters in `[1/4, 3/4]`: every tail mass changes by at most
`exp (4 n |q - p|)`. -/
theorem binMass_le_exp_mul_binMass (n h : ℕ) {p q : ℝ}
    (hp : 1/4 ≤ p) (hp' : p ≤ 3/4) (hq : 1/4 ≤ q) (hq' : q ≤ 3/4) :
    binMass n h q ≤ exp (4 * n * |q - p|) * binMass n h p := by
  unfold binMass
  rw [mul_sum]
  refine sum_le_sum fun j hj => ?_
  have hjn : j ≤ n := (mem_Icc.mp hj).2
  set e := exp (4 * |q - p|) with he
  have h1 : q ≤ p * e := le_mul_exp_four_dist hp
  have h2 : 1 - q ≤ (1 - p) * e := by
    have := le_mul_exp_four_dist (p := 1 - p) (q := 1 - q) (by linarith)
    have hd : |(1 - q) - (1 - p)| = |q - p| := by
      rw [abs_sub_comm q p]; congr 1; ring
    rwa [hd] at this
  have hpow : e ^ j * e ^ (n - j) = exp (4 * n * |q - p|) := by
    rw [← pow_add, Nat.add_sub_cancel' hjn, he, ← exp_nat_mul]
    congr 1
    ring
  have hq0 : 0 ≤ q := by linarith
  have hq1 : 0 ≤ 1 - q := by linarith
  have hp0 : 0 ≤ p := by linarith
  have he0 : 0 ≤ e := (exp_pos _).le
  calc (n.choose j : ℝ) * q^j * (1-q)^(n-j)
      ≤ (n.choose j : ℝ) * (p * e)^j * ((1-p) * e)^(n-j) := by
        gcongr
    _ = (e ^ j * e ^ (n - j)) * ((n.choose j : ℝ) * p^j * (1-p)^(n-j)) := by
        rw [mul_pow, mul_pow]; ring
    _ = _ := by rw [hpow]

/-- Terminal relative likelihood comparison. It holds for every `n` and `h`. -/
theorem binMass_terminal_comparison (n h : ℕ) {p p' : ℝ}
    (hp : 5/16 ≤ p) (hp' : p ≤ 1/3) (hd : |p' - p| ≤ 8 / ((n:ℝ)+2)^10) :
    exp (-(32 / ((n:ℝ)+2)^9)) * binMass n h p ≤ binMass n h p' ∧
      binMass n h p' ≤ exp (32 / ((n:ℝ)+2)^9) * binMass n h p := by
  have hn : (0:ℝ) ≤ n := Nat.cast_nonneg n
  have h2 : (2:ℝ) ≤ (n:ℝ)+2 := by linarith
  have hpos : (0:ℝ) < (n:ℝ)+2 := by linarith
  have hsmall : 8 / ((n:ℝ)+2)^10 ≤ 1/16 := by
    have : (2:ℝ)^10 ≤ ((n:ℝ)+2)^10 := pow_le_pow_left₀ (by norm_num) h2 10
    rw [div_le_iff₀ (by positivity)]
    nlinarith
  have habs := abs_le.mp (hd.trans hsmall)
  have hl : 1/4 ≤ p' := by linarith [habs.1]
  have hu : p' ≤ 3/4 := by linarith [habs.2]
  have hexp : 4 * n * |p' - p| ≤ 32 / ((n:ℝ)+2)^9 := by
    calc 4 * n * |p' - p|
        ≤ 4 * ((n:ℝ)+2) * (8 / ((n:ℝ)+2)^10) := by
          apply mul_le_mul (by linarith) hd (abs_nonneg _) (by positivity)
      _ = 32 / ((n:ℝ)+2)^9 := by
          field_simp
          ring
  have hnonneg : ∀ r : ℝ, 0 ≤ r → r ≤ 1 → 0 ≤ binMass n h r := by
    intro r hr0 hr1
    have : 0 ≤ 1 - r := by linarith
    unfold binMass
    exact sum_nonneg fun j _ => by positivity
  constructor
  · have key := binMass_le_exp_mul_binMass n h (p := p') (q := p) hl hu
      (by linarith) (by linarith)
    rw [abs_sub_comm] at key
    have key' : binMass n h p ≤ exp (32 / ((n:ℝ)+2)^9) * binMass n h p' :=
      key.trans (mul_le_mul_of_nonneg_right (exp_le_exp.mpr hexp)
        (hnonneg p' (by linarith) (by linarith)))
    rw [exp_neg, inv_mul_le_iff₀ (exp_pos _)]
    exact key'
  · exact (binMass_le_exp_mul_binMass n h (by linarith) (by linarith) hl hu).trans
      (mul_le_mul_of_nonneg_right (exp_le_exp.mpr hexp)
        (hnonneg p (by linarith) (by linarith)))

end NormalityChecker.Phase103
end
