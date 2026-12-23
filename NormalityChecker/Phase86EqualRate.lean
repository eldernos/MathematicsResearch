module

public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

@[expose] public section
set_option autoImplicit false

namespace NormalityChecker.Phase86EqualRate

/-- Lipschitz estimate on the unit interval, including order zero. -/
theorem unit_power_gap {a b : ℝ} (hb : 0 ≤ b) (hba : b ≤ a) (ha : a ≤ 1) (s : ℕ) :
    a ^ s - b ^ s ≤ s * (a - b) := by
  induction s with
  | zero => simp
  | succ s ih =>
    have h₁ := mul_le_mul_of_nonneg_right (pow_le_one₀ (hb.trans hba) ha (n := s))
      (sub_nonneg.mpr hba)
    have h₂ := mul_le_mul_of_nonneg_right (hba.trans ha)
      (sub_nonneg.mpr (pow_le_pow_left₀ hb hba s))
    rw [pow_succ, pow_succ]
    push_cast
    linarith

/-- At a slot between the shell edge and the observation, replace the normalized
inverse power by its value at the observation. -/
theorem inverse_power_gap {N m x : ℝ} (hN : 0 < N) (hm : N ≤ m) (hx : m ≤ x) (s : ℕ) :
    |(N / m) ^ s - (N / x) ^ s| ≤ s * ((x - m) / N) := by
  have mpos := hN.trans_le hm
  have xpos := mpos.trans_le hx
  have hb : 0 ≤ N / x := by positivity
  have hba := div_le_div_of_nonneg_left hN.le mpos hx
  have ha := (div_le_one mpos).mpr hm
  rw [abs_of_nonneg (sub_nonneg.mpr (pow_le_pow_left₀ hb hba s))]
  refine (unit_power_gap hb hba ha s).trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
  have hprod := mul_le_mul hm (hm.trans hx) hN.le mpos.le
  have h := mul_le_mul_of_nonneg_right hprod (sub_nonneg.mpr hx)
  field_simp
  linarith

/-- Equal-rate freezing for a rational prefactor with a certified Laurent error.
Taking c = 0 covers the higher inverse powers at the same radix. -/
theorem freeze_prefactor {N m x c R D : ℝ} (s : ℕ) (hN : 0 < N) (hm : N ≤ m)
    (hx : m ≤ x) (hR : |m ^ s * R - c| ≤ D / N) :
    |N ^ s * R - c * (N / x) ^ s| ≤ D / N + |c| * (s * ((x - m) / N)) := by
  have mpos := hN.trans_le hm
  have hpow : |(N / m) ^ s| ≤ 1 := by
    rw [abs_of_nonneg (by positivity)]
    exact pow_le_one₀ (by positivity) ((div_le_one mpos).mpr hm)
  have hid : N ^ s * R - c * (N / x) ^ s =
      (N / m) ^ s * (m ^ s * R - c) + c * ((N / m) ^ s - (N / x) ^ s) := by
    rw [div_pow N m]
    field_simp
    ring
  rw [hid]
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · rw [abs_mul]
    exact (mul_le_of_le_one_left (abs_nonneg _) hpow).trans hR
  · rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (inverse_power_gap hN hm hx s) (abs_nonneg _)

/-- An opposing pair drops exactly one Laurent order, with explicit residual. -/
theorem opposite_pair {m : ℝ} (hm : 0 < m) :
    m ^ 2 * (1 / m - 1 / (m + 1)) - 1 = -(1 / (m + 1)) := by
  field_simp
  ring

end NormalityChecker.Phase86EqualRate
