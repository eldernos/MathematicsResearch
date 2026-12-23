module

public import NormalityChecker.Basic
public import NormalityChecker.Phase89SparseParity
public import Mathlib.Analysis.SpecialFunctions.Pow.Real

@[expose] public section

namespace NormalityChecker.Phase89Sparse

/-- The canonical binary digit at position `s+1`. -/
noncomputable def binaryDigit (x : ℝ) (s : ℕ) : ℤ :=
  ⌊2 * shift 2 x s⌋

private theorem shift_mem (x : ℝ) (s : ℕ) :
    0 ≤ shift 2 x s ∧ shift 2 x s < 1 :=
  ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩

private theorem digit_bounds (x : ℝ) (s : ℕ) :
    binaryDigit x s = 0 ∨ binaryDigit x s = 1 := by
  have h₀ : 0 ≤ binaryDigit x s := Int.floor_nonneg.mpr (by linarith [(shift_mem x s).1])
  have h₂ : binaryDigit x s < 2 := Int.floor_lt.mpr (by
    norm_num
    linarith [(shift_mem x s).2])
  omega

private theorem shift_next (x : ℝ) (s : ℕ) :
    shift 2 x (s + 1) = 2 * shift 2 x s - binaryDigit x s := by
  unfold binaryDigit
  change Int.fract ((2 : ℝ) ^ (s + 1) * x) =
    Int.fract (2 * Int.fract ((2 : ℝ) ^ s * x))
  rw [show (2 : ℝ) ^ (s + 1) * x =
      2 * Int.fract ((2 : ℝ) ^ s * x) + ((2 * ⌊(2 : ℝ) ^ s * x⌋ : ℤ) : ℝ) by
    simp only [pow_succ, Int.fract, Int.cast_mul, Int.cast_ofNat]
    ring]
  exact Int.fract_add_intCast _ _

private theorem diff_next (x : ℝ) (s t : ℕ) :
    shift 2 x s - shift 2 x t =
      (1 / 2) * ((binaryDigit x s : ℝ) - binaryDigit x t) +
      (1 / 2) * (shift 2 x (s + 1) - shift 2 x (t + 1)) := by
  rw [shift_next, shift_next]
  ring

private theorem equal_prefix (x : ℝ) (s t p : ℕ)
    (h : ∀ i < p, binaryDigit x (s + i) = binaryDigit x (t + i)) :
    shift 2 x s - shift 2 x t =
      (1 / 2) ^ p * (shift 2 x (s + p) - shift 2 x (t + p)) := by
  induction p generalizing s t with
  | zero => simp
  | succ p ih =>
    have h₀ := h 0 (by omega)
    simp only [Nat.add_zero] at h₀
    have htail := ih (s + 1) (t + 1) (by
      intro i hi
      rw [show s + 1 + i = s + (i + 1) by omega, show t + 1 + i = t + (i + 1) by omega]
      exact h (i + 1) (by omega))
    rw [diff_next, h₀, sub_self, mul_zero, zero_add, htail, pow_succ]
    rw [show s + 1 + p = s + (p + 1) by omega, show t + 1 + p = t + (p + 1) by omega]
    ring

/-- In two binary windows whose sole mismatch is at digit `ell`, the
fractional-part difference has magnitude `2⁻ᵉˡˡ` up to the full tail error. -/
theorem binary_window_error {x : ℝ} {s t ell w : ℕ} (hell : 0 < ell) (hw : 0 < w)
    (h : ∀ i < ell + w - 1,
      binaryDigit x (s + i) = binaryDigit x (t + i) ↔ i ≠ ell - 1) :
    abs (|shift 2 x s - shift 2 x t| - (1 / 2 : ℝ) ^ ell) ≤ (1 / 2 : ℝ) ^ (ell + w - 1) := by
  have hp := equal_prefix x s t (ell - 1) (fun i hi => (h i (by omega)).mpr (by omega))
  have hn := diff_next x (s + (ell - 1)) (t + (ell - 1))
  have htail := equal_prefix x (s + ell) (t + ell) (w - 1) (by
    intro i hi
    simpa only [Nat.add_assoc] using (h (ell + i) (by omega)).mpr (by omega))
  rw [show s + (ell - 1) + 1 = s + ell by omega,
    show t + (ell - 1) + 1 = t + ell by omega] at hn
  let a : ℝ := (binaryDigit x (s + (ell - 1)) : ℝ) - binaryDigit x (t + (ell - 1))
  have ha : |a| = 1 := by
    have hne : binaryDigit x (s + (ell - 1)) ≠ binaryDigit x (t + (ell - 1)) :=
      fun he => (h (ell - 1) (by omega)).mp he rfl
    rcases digit_bounds x (s + (ell - 1)) with h₀ | h₀ <;>
      rcases digit_bounds x (t + (ell - 1)) with h₁ | h₁ <;> simp_all [a]
  let e : ℝ := shift 2 x (s + ell + (w - 1)) - shift 2 x (t + ell + (w - 1))
  have he : |e| ≤ 1 := abs_le.mpr ⟨by
    dsimp [e]
    linarith [(shift_mem x (s + ell + (w - 1))).1, (shift_mem x (t + ell + (w - 1))).2],
    by
      dsimp [e]
      linarith [(shift_mem x (s + ell + (w - 1))).2, (shift_mem x (t + ell + (w - 1))).1]⟩
  have hid : shift 2 x s - shift 2 x t =
      (1 / 2 : ℝ) ^ ell * a + (1 / 2 : ℝ) ^ (ell + w - 1) * e := by
    rw [hp, hn, htail, show ell + w - 1 = ell + (w - 1) by omega, pow_add,
      show (1 / 2 : ℝ) ^ ell = (1 / 2 : ℝ) ^ (ell - 1) * (1 / 2) by
        conv_lhs => rw [show ell = (ell - 1) + 1 by omega, pow_succ]]
    dsimp [a, e]
    ring
  have hmain : |(1 / 2 : ℝ) ^ ell * a| = (1 / 2 : ℝ) ^ ell := by
    rw [abs_mul, ha, mul_one, abs_of_nonneg (by positivity)]
  have herr : |(1 / 2 : ℝ) ^ (ell + w - 1) * e| ≤ (1 / 2 : ℝ) ^ (ell + w - 1) := by
    rw [abs_mul, abs_of_nonneg (by positivity)]
    exact mul_le_of_le_one_right (by positivity) he
  calc
    _ = abs (|shift 2 x s - shift 2 x t| - |(1 / 2 : ℝ) ^ ell * a|) := by rw [hmain]
    _ ≤ |shift 2 x s - shift 2 x t - (1 / 2 : ℝ) ^ ell * a| := by
      have h₁ := abs_sub_le (shift 2 x s - shift 2 x t) ((1 / 2 : ℝ) ^ ell * a) 0
      have h₂ := abs_sub_le ((1 / 2 : ℝ) ^ ell * a) (shift 2 x s - shift 2 x t) 0
      rw [sub_zero, sub_zero] at h₁ h₂
      rw [abs_sub_comm ((1 / 2 : ℝ) ^ ell * a)] at h₂
      exact abs_le.mpr ⟨by linarith, by linarith⟩
    _ ≤ _ := by rwa [hid, add_sub_cancel_left]

/-- Propagate a single integer approximation through a binary shift and
subtract the integer part of the shifted multiple. -/
theorem propagate_near {x T : ℝ} {D v s : ℕ} {z : ℤ}
    (hs : 2 * (s : ℝ) ≤ T)
    (hz : |(D : ℝ) * (2 : ℝ) ^ v * x - z| ≤ (2 : ℝ) ^ (-T)) :
    ∃ m : ℤ, |(D : ℝ) * shift 2 x (v + s) - m| ≤ (2 : ℝ) ^ (-T / 2) := by
  refine ⟨(2 : ℤ) ^ s * z - (D : ℤ) * ⌊(2 : ℝ) ^ (v + s) * x⌋, ?_⟩
  have heq : (D : ℝ) * shift 2 x (v + s) -
      (((2 : ℤ) ^ s * z - (D : ℤ) * ⌊(2 : ℝ) ^ (v + s) * x⌋ : ℤ) : ℝ) =
        (2 : ℝ) ^ s * ((D : ℝ) * (2 : ℝ) ^ v * x - z) := by
    push_cast
    simp only [shift, Int.fract, Nat.cast_ofNat, pow_add]
    ring
  rw [heq, abs_mul, abs_of_nonneg (by positivity)]
  calc
    _ ≤ (2 : ℝ) ^ s * (2 : ℝ) ^ (-T) := mul_le_mul_of_nonneg_left hz (by positivity)
    _ = (2 : ℝ) ^ ((s : ℝ) - T) := by
      rw [← Real.rpow_natCast, ← Real.rpow_add (by norm_num : (0 : ℝ) < 2), sub_eq_add_neg]
    _ ≤ _ := Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)

private theorem multiplier_scale {D : ℕ} (hD : 0 < D) :
    1 / 8 ≤ (D : ℝ) * (1 / 2 : ℝ) ^ (Nat.clog 2 D + 2) ∧
      (D : ℝ) * (1 / 2 : ℝ) ^ (Nat.clog 2 D + 2) ≤ 1 / 4 := by
  let c := Nat.clog 2 D
  have hu : D ≤ 2 ^ c := Nat.le_pow_clog (by decide : 1 < 2) D
  have hl : 2 ^ c ≤ 2 * D := by
    by_cases hc : c = 0
    · simp [hc]
      omega
    · have h := Nat.pow_lt_of_lt_clog
        (show c - 1 < Nat.clog 2 D from by change c - 1 < c; omega)
      rw [show c = (c - 1) + 1 by omega, pow_succ]
      omega
  have hprod : (2 : ℝ) ^ c * (1 / 2 : ℝ) ^ (c + 2) = 1 / 4 := by
    rw [pow_add, ← mul_assoc, ← mul_pow]
    norm_num
  have hlow := mul_le_mul_of_nonneg_right (show (2 : ℝ) ^ c ≤ 2 * D by exact_mod_cast hl)
    (show 0 ≤ (1 / 2 : ℝ) ^ (c + 2) by positivity)
  have hupp := mul_le_mul_of_nonneg_right (show (D : ℝ) ≤ (2 : ℝ) ^ c by exact_mod_cast hu)
    (show 0 ≤ (1 / 2 : ℝ) ^ (c + 2) by positivity)
  change _ ≤ (D : ℝ) * (1 / 2 : ℝ) ^ (c + 2) ∧ _
  constructor <;> linarith

private theorem apart_from_int {y : ℝ} (hl : 1 / 16 < |y|) (hu : |y| ≤ 5 / 16)
    (m : ℤ) : 1 / 16 < |y - m| := by
  by_contra! hm
  have h : |(m : ℝ)| ≤ |y| + |y - m| := by
    have h := abs_sub_le (m : ℝ) y 0
    rwa [sub_zero, sub_zero, abs_sub_comm, add_comm] at h
  have hlt : |(m : ℝ)| < 1 := by linarith
  have hlt' : |m| < 1 := by exact_mod_cast hlt
  have hm0 : m = 0 := by have := abs_lt.mp hlt'; omega
  simp [hm0] at hm
  linarith

/-- The one-mismatch pattern gives a strict distance from every integer after
multiplication by `D`, including across the modular seam. -/
theorem distance_of_binary_window {x : ℝ} {D s t w : ℕ}
    (hD : 0 < D) (hw : 3 ≤ w)
    (h : let ell := Nat.clog 2 D + 2
      ∀ i < ell + w - 1,
        binaryDigit x (s + i) = binaryDigit x (t + i) ↔ i ≠ ell - 1)
    (m : ℤ) : 1 / 16 < |(D : ℝ) * (shift 2 x s - shift 2 x t) - m| := by
  let ell := Nat.clog 2 D + 2
  let y := (D : ℝ) * (shift 2 x s - shift 2 x t)
  have herr := binary_window_error (ell := ell) (w := w) (by dsimp [ell]; omega)
    (by omega) h
  have htail : (1 / 2 : ℝ) ^ (w - 1) ≤ 1 / 4 := by
    calc
      _ ≤ (1 / 2 : ℝ) ^ 2 := pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
      _ = _ := by norm_num
  have hscale := multiplier_scale hD
  have hyabs : |y| = (D : ℝ) * |shift 2 x s - shift 2 x t| := by
    dsimp [y]
    rw [abs_mul, abs_of_nonneg (by positivity)]
  have hrelative : abs (|y| - (D : ℝ) * (1 / 2 : ℝ) ^ ell) ≤
      ((D : ℝ) * (1 / 2 : ℝ) ^ ell) * (1 / 4) := by
    rw [hyabs, ← mul_sub, abs_mul, abs_of_nonneg (by positivity)]
    apply (mul_le_mul_of_nonneg_left herr (by positivity)).trans
    rw [show ell + w - 1 = ell + (w - 1) by omega, pow_add, ← mul_assoc]
    exact mul_le_mul_of_nonneg_left htail (by positivity)
  have hlo : 1 / 16 < |y| := by linarith [(abs_le.mp hrelative).1, hscale.1]
  have hhi : |y| ≤ 5 / 16 := by linarith [(abs_le.mp hrelative).2, hscale.2]
  exact apart_from_int hlo hhi m

/-- A single exceptional approximation cannot produce two suffixes with this
one-mismatch pattern. The whole window has `ell+w-1` digits. -/
theorem not_near_of_binary_window {x T : ℝ} {D v a b w : ℕ}
    (hD : 0 < D) (hT : 10 ≤ T) (ha : 2 * (a : ℝ) ≤ T) (hb : 2 * (b : ℝ) ≤ T)
    (hw : 3 ≤ w)
    (h : let ell := Nat.clog 2 D + 2
      ∀ i < ell + w - 1,
        binaryDigit x (v + a + i) = binaryDigit x (v + b + i) ↔ i ≠ ell - 1)
    (z : ℤ) : (2 : ℝ) ^ (-T) < |(D : ℝ) * (2 : ℝ) ^ v * x - z| := by
  let y := (D : ℝ) * (shift 2 x (v + a) - shift 2 x (v + b))
  by_contra! hz
  obtain ⟨m, hm⟩ := propagate_near ha hz
  obtain ⟨n, hn⟩ := propagate_near hb hz
  have hsmall : (2 : ℝ) ^ (-T / 2) ≤ 1 / 32 := by
    calc
      _ ≤ (2 : ℝ) ^ (-5 : ℝ) :=
        Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
      _ = _ := by norm_num
  have htriangle : |y - ((m - n : ℤ) : ℝ)| ≤ 1 / 16 := by
    have heq : y - ((m - n : ℤ) : ℝ) =
        ((D : ℝ) * shift 2 x (v + a) - m) - ((D : ℝ) * shift 2 x (v + b) - n) := by
      dsimp [y]
      push_cast
      ring
    rw [heq]
    have h := abs_sub_le ((D : ℝ) * shift 2 x (v + a) - m) 0
      ((D : ℝ) * shift 2 x (v + b) - n)
    rw [sub_zero, zero_sub, abs_neg] at h
    linarith
  exact (not_lt_of_ge htriangle) (distance_of_binary_window hD hw h (m - n))

/-- Apply the mismatch argument inside a shell whose one-based binary positions
follow the sparse grid. The first center is at `v+a+ell` and the second at
`v+a+ell+w`. The two entire digit windows must fit inside the shell. -/
theorem not_near_of_sparse_window {x T : ℝ} {D v a q k w origin size : ℕ} {n : ℤ}
    (hD : 0 < D) (hT : 10 ≤ T) (ha : 2 * ((a + w : ℕ) : ℝ) ≤ T)
    (hq : 0 < q) (hstep : w = 2 ^ k * q) (hw : 3 ≤ w)
    (hell : Nat.clog 2 D + 2 ≤ w)
    (hcenter : ((v + a + (Nat.clog 2 D + 2) : ℕ) : ℤ) = origin + (4 * n + 1) * w)
    (hleft : origin ≤ v + a)
    (hright : v + a + w + (Nat.clog 2 D + 2 + w - 1) ≤ origin + size)
    (hdigits : ∀ p : ℕ, origin < p → p ≤ origin + size →
      binaryDigit x (p - 1) = (gridBit q ((p : ℤ) - origin) : ℤ))
    (z : ℤ) : (2 : ℝ) ^ (-T) < |(D : ℝ) * (2 : ℝ) ^ v * x - z| := by
  let ell := Nat.clog 2 D + 2
  have ha' : 2 * (a : ℝ) ≤ T := by
    push_cast at ha
    linarith [show (0 : ℝ) ≤ w by positivity]
  have hstep' : (w : ℤ) = (2 : ℤ) ^ k * q := by exact_mod_cast hstep
  refine not_near_of_binary_window hD hT ha' ha hw ?_ z
  change ∀ i < ell + w - 1,
    binaryDigit x (v + a + i) = binaryDigit x (v + (a + w) + i) ↔ i ≠ ell - 1
  intro i hi
  let t : ℤ := (i : ℤ) + 1 - ell
  have ht : |t| < (2 : ℤ) ^ k * q := by
    rw [← hstep', abs_lt]
    change ell ≤ w at hell
    dsimp [t]
    omega
  have h₁ := hdigits (v + a + i + 1) (by omega) (by omega)
  have h₂ := hdigits (v + (a + w) + i + 1) (by omega) (by omega)
  simp only [Nat.add_sub_cancel] at h₁ h₂
  have hc₁ : ((v + a + i + 1 : ℕ) : ℤ) - origin = (4 * n + 1) * 2 ^ k * q + t := by
    change ((v + a + ell : ℕ) : ℤ) = _ at hcenter
    push_cast at hcenter ⊢
    rw [mul_assoc, ← hstep']
    dsimp [t]
    linarith
  have hc₂ : ((v + (a + w) + i + 1 : ℕ) : ℤ) - origin =
      (4 * n + 2) * 2 ^ k * q + t := by
    push_cast at hc₁ ⊢
    rw [mul_assoc, ← hstep'] at hc₁ ⊢
    linarith
  rw [h₁, h₂, hc₁, hc₂, Int.natCast_inj, gridBit_eq_iff (by exact_mod_cast hq) n k ht]
  dsimp [t]
  have : 0 < ell := by dsimp [ell]; omega
  omega

end NormalityChecker.Phase89Sparse
