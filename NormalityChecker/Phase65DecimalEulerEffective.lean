module

public import NormalityChecker.Phase64DecimalEuler
public import NormalityChecker.ConvergenceDynamics
import all NormalityChecker.Phase64DecimalEuler
import all NormalityChecker.ComplementaryRadixBounds
import all NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.GlobalArithmeticBounds

/-! # An effective decimal window theorem for Euler's number

Digit starts are zero-based: `wordAt 10 1 (Real.exp 1) j` is the fractional decimal digit of
`e` in place `j + 1`.

* `pade_lattice_half_integer_sharp` restates the Padé lattice lemma of
  `ComplementaryRadixBounds` with the sharp error profile `latticeProfile`. A chord
  inequality bounds the profile on the admissible scale interval by its larger endpoint value.
* `decimal_growth_explicit` is the Phase 64 growth hypothesis with the explicit cutoff `n ≥ 64`,
  and `padeDenominator_succ_le_pow` bounds the Padé denominators.
* `euler_decimal_window_tail_4028` puts a digit change in positions `n + 1, …, 2n` for every
  `n ≥ 4028`, using lattice index `J = 1104`. `euler_decimal_floor_418_fifths_of_4602` gives the
  explicit decimal floor `418/5` for every `n ≥ 4602`, using `J = 1244`.
* `exp_one_taylor_enclosure`, `affineComp` and `digitCert_sound` turn exact Taylor enclosures,
  checked by `decide +kernel`, into digit pairs of `e` through place 4066.
* `euler_decimal_change_all_n` holds for every `n ≥ 2`. `euler_decimal_change_count` gives at
  least `2 + ⌊log₂ (N - 2)⌋` changes among the first `N` digits for every `N ≥ 3`.
-/

@[expose] public section

open Finset

namespace NormalityChecker.Phase65DecimalEulerEffective

open GlobalArithmeticBounds ClassicalDigitObstructions ComplementaryRadixBounds
open SimpleNormalityKernel Phase64DecimalEuler ConvergenceDynamics

/-! ### The sharp lattice lemma -/

/-- The sharp lattice error profile
`g_k(r) = U²/(2 K₁ r²) + 2U/(K₁ K₂) + (2/(K₁ K₂²) + 2/K₂) r²`, with `K₁ = 4k + 2` and
`K₂ = 4k + 6`. -/
noncomputable def latticeProfile (U : ℝ) (k : ℕ) (r : ℝ) : ℝ :=
  U ^ 2 / (2 * (4 * (k : ℝ) + 2) * r ^ 2) +
    2 * U / ((4 * (k : ℝ) + 2) * (4 * (k : ℝ) + 6)) +
    (2 / ((4 * (k : ℝ) + 2) * (4 * (k : ℝ) + 6) ^ 2) + 2 / (4 * (k : ℝ) + 6)) * r ^ 2

/-- Chord inequality: on `[l, u]` with `0 < l`, the convex function `α/x + β + γx` with
`α ≥ 0` is bounded by its larger endpoint value. -/
theorem convex_profile_le_max {α β γ l x u : ℝ} (hα : 0 ≤ α) (hl : 0 < l) (hlx : l ≤ x)
    (hxu : x ≤ u) :
    α / x + β + γ * x ≤ max (α / l + β + γ * l) (α / u + β + γ * u) := by
  rcases eq_or_lt_of_le (hlx.trans hxu) with h | h
  · have hx : x = l := le_antisymm (h ▸ hxu) hlx
    rw [hx]
    exact le_max_left _ _
  have hx : 0 < x := hl.trans_le hlx
  have hu : 0 < u := hl.trans h
  have hkey : (u - l) * (α / x) ≤ (u - x) * (α / l) + (x - l) * (α / u) := by
    have hid : (u - x) * (α / l) + (x - l) * (α / u) - (u - l) * (α / x) =
        α * ((u - l) * (x - l) * (u - x)) / (l * u * x) := by
      field_simp
      ring
    have hnn : 0 ≤ α * ((u - l) * (x - l) * (u - x)) / (l * u * x) :=
      div_nonneg (mul_nonneg hα (mul_nonneg (mul_nonneg (by linarith) (by linarith))
        (by linarith))) (by positivity)
    linarith
  have h₁ : (u - l) * (α / x + β + γ * x) ≤
      (u - x) * (α / l + β + γ * l) + (x - l) * (α / u + β + γ * u) := by
    nlinarith [hkey]
  have h₂ := mul_le_mul_of_nonneg_left (le_max_left (α / l + β + γ * l) (α / u + β + γ * u))
    (by linarith : (0 : ℝ) ≤ u - x)
  have h₃ := mul_le_mul_of_nonneg_left (le_max_right (α / l + β + γ * l) (α / u + β + γ * u))
    (by linarith : (0 : ℝ) ≤ x - l)
  refine le_of_mul_le_mul_left ?_ (by linarith : (0 : ℝ) < u - l)
  linarith

private theorem latticeProfile_eq (U : ℝ) (k : ℕ) (r : ℝ) :
    latticeProfile U k r = U ^ 2 / (2 * (4 * (k : ℝ) + 2)) / r ^ 2 +
      2 * U / ((4 * (k : ℝ) + 2) * (4 * (k : ℝ) + 6)) +
      (2 / ((4 * (k : ℝ) + 2) * (4 * (k : ℝ) + 6) ^ 2) + 2 / (4 * (k : ℝ) + 6)) * r ^ 2 := by
  rw [latticeProfile, div_div]

/-- The Padé lattice lemma with the sharp error profile. The hypotheses are those of the
lattice lemma in `ComplementaryRadixBounds`. The error of the half-integer `(-1)^k a b / 2` is
bounded by the larger endpoint value of `latticeProfile U k` on the scale interval `[1/4, 4U]`. -/
theorem pade_lattice_half_integer_sharp {q J : ℕ} {p : ℤ} {U : ℝ}
    (hU : 1 ≤ U) (hq₀ : 7 ≤ q) (hJ : 1 ≤ J) (hj₀ : padeDenominator (J + 1) ≤ q)
    (hnz : ∀ i ≥ J, (padeNumerator i : ℤ) * q - (padeDenominator i : ℤ) * p ≠ 0)
    (hsmall : (q : ℝ) * |(q : ℝ) * Real.exp 1 - p| ≤ U) :
    ∃ (k : ℕ) (a b : ℤ), J ≤ k ∧ a ≠ 0 ∧ b ≠ 0 ∧ a % 2 = b % 2 ∧
      (padeDenominator (k + 1) : ℝ) / 4 ≤ q ∧
      (q : ℝ) ≤ 4 * U * padeDenominator (k + 1) ∧
      2 * (q : ℤ) = a * padeDenominator (k + 1) + b * padeDenominator k ∧
      |(q : ℝ) * ((q : ℝ) * Real.exp 1 - p) - (-1 : ℝ) ^ k * (a : ℝ) * (b : ℝ) / 2| <
        max (latticeProfile U k (1 / 4)) (latticeProfile U k (4 * U)) := by
  obtain ⟨k, hk, hrlo, hrhi⟩ := pade_general_scale q J p hU hq₀ hJ hj₀ hnz hsmall
  let s := (-1 : ℤ) ^ k
  let a := -s * ((padeNumerator k : ℤ) * q - (padeDenominator k : ℤ) * p)
  let b := s * ((padeNumerator (k + 1) : ℤ) * q - (padeDenominator (k + 1) : ℤ) * p)
  have hs₂ : s * s = 1 := by
    dsimp [s]
    rw [← mul_pow]
    norm_num
  have hdet := pade_determinant k
  change _ = 2 * s at hdet
  have hqcoord : 2 * (q : ℤ) = a * padeDenominator (k + 1) + b * padeDenominator k := by
    dsimp only [a, b]
    linear_combination -(q : ℤ) * s * hdet - 2 * (q : ℤ) * hs₂
  have hD (i : ℕ) : (0 : ℝ) < padeDenominator i := by exact_mod_cast padeDenominator_pos i
  have hqR : (0 : ℝ) < q := by exact_mod_cast (show 0 < q by omega)
  have hsnz : s ≠ 0 := pow_ne_zero _ (by decide)
  have hpar (i : ℕ) : ((padeNumerator i : ℤ) * q - (padeDenominator i : ℤ) * p) % 2 =
      ((q : ℤ) - p) % 2 := by
    obtain ⟨ri, hri⟩ := pade_numerator_odd i
    obtain ⟨di, hdi⟩ := padeDenominator_odd i
    have he : (padeNumerator i : ℤ) % 2 = 1 := by omega
    have hd : (padeDenominator i : ℤ) % 2 = 1 := by omega
    rw [Int.sub_emod, Int.mul_emod, Int.mul_emod (a := (padeDenominator i : ℤ)), he, hd]
    omega
  have hsodd : Odd s := Odd.pow (by decide : Odd (-1 : ℤ))
  have hsm := Int.odd_iff.mp hsodd
  have hsm' := Int.odd_iff.mp hsodd.neg
  have hab : a % 2 = b % 2 := by
    dsimp only [a, b]
    rw [Int.mul_emod, Int.mul_emod (a := s), hsm, hsm', hpar, hpar]
  refine ⟨k, a, b, hk, mul_ne_zero (neg_ne_zero.mpr hsnz) (hnz k hk),
    mul_ne_zero hsnz (hnz (k + 1) (by omega)), hab, ?_,
    (div_le_iff₀ (hD _)).mp hrhi, hqcoord, ?_⟩
  · have h := (le_div_iff₀ (hD _)).mp hrlo
    linarith
  let den := (padeDenominator (k + 1) : ℝ)
  let d := (padeDenominator k : ℝ)
  let r := (q : ℝ) / den
  let v := d / den
  let err := den * Real.exp 1 - padeNumerator (k + 1)
  let Y := (q : ℝ) * ((q : ℝ) * Real.exp 1 - p)
  have hd : 0 < den := hD _
  have hdr : (q : ℝ) = r * den := (div_mul_cancel₀ _ hd.ne').symm
  have hdv : d = v * den := (div_mul_cancel₀ _ hd.ne').symm
  have hsR : (s : ℝ) = (-1 : ℝ) ^ k := by simp [s]
  have hsR₂ : (s : ℝ) * (s : ℝ) = 1 := by exact_mod_cast hs₂
  have hsa : |(s : ℝ)| = 1 := by rw [hsR, abs_pow]; norm_num
  have hcoord : 2 * r = (a : ℝ) + (b : ℝ) * v := by
    have h : 2 * (q : ℝ) = (a : ℝ) * den + (b : ℝ) * d := by
      dsimp [den, d]
      exact_mod_cast hqcoord
    rw [hdr, hdv] at h
    apply (mul_right_cancel₀ hd.ne')
    linear_combination h
  have hbcast : (b : ℝ) = (s : ℝ) * ((padeNumerator (k + 1) : ℝ) * q - den * p) := by
    dsimp only [b, den]
    push_cast
    rfl
  have hy : Y = (s : ℝ) * (b : ℝ) * r + r ^ 2 * den * err := by
    rw [hbcast, ← mul_assoc (s : ℝ) (s : ℝ), hsR₂, one_mul]
    unfold Y err
    linear_combination
      ((q : ℝ) * Real.exp 1 - p + r * (den * Real.exp 1 - padeNumerator (k + 1))) * hdr
  have hr₀ : 0 < r := by dsimp [r]; positivity
  have hY : |Y| ≤ U := by simpa only [Y, abs_mul, abs_of_pos hqR] using hsmall
  have hK₁ : (0 : ℝ) < 4 * (k : ℝ) + 2 := by positivity
  have hK₂ : (0 : ℝ) < 4 * (k : ℝ) + 6 := by positivity
  have hDrec : (4 * ((k : ℝ) + 1) + 2) * den < padeDenominator (k + 2) := by
    have h := ClassicalDigitObstructions.padeDenominator_step k
    dsimp [den]
    exact_mod_cast h
  have hRerr : den * |err| < 2 / (4 * (k : ℝ) + 6) := by
    have h := mul_lt_mul_of_pos_left (pade_error_lt (k + 1)) hd
    apply h.trans_le
    rw [← mul_div_assoc, div_le_div_iff₀ (hD _) hK₂]
    linarith
  have hv₀ : 0 ≤ v := div_nonneg (hD _).le hd.le
  have hv : v ≤ 1 / (4 * (k : ℝ) + 2) := by
    have hDrec' : (4 * (k : ℝ) + 2) * d < den := by
      obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show k ≠ 0 by omega)
      dsimp [den, d]
      exact_mod_cast ClassicalDigitObstructions.padeDenominator_step j
    rw [div_le_div_iff₀ hd hK₁]
    linarith
  have hbr : |(b : ℝ)| * r ≤ U + r ^ 2 * (den * |err|) := by
    have h : (s : ℝ) * (b : ℝ) * r = Y - r ^ 2 * den * err := by linarith only [hy]
    have hab := abs_sub_le Y 0 (r ^ 2 * den * err)
    simp only [sub_zero, zero_sub, abs_neg] at hab
    rw [← h, abs_mul ((s : ℝ) * (b : ℝ)) r, abs_mul (s : ℝ) (b : ℝ), hsa, one_mul,
      abs_of_pos hr₀, abs_mul (r ^ 2 * den) err,
      abs_of_nonneg (mul_nonneg (sq_nonneg r) hd.le)] at hab
    exact hab.trans (add_le_add hY (by rw [mul_assoc]))
  have hz : Y - (s : ℝ) * (a : ℝ) * (b : ℝ) / 2 =
      (s : ℝ) * (b : ℝ) ^ 2 * v / 2 + r ^ 2 * den * err := by
    linear_combination hy + ((s : ℝ) * (b : ℝ) / 2) * hcoord
  rw [← hsR]
  change |Y - (s : ℝ) * (a : ℝ) * (b : ℝ) / 2| < _
  rw [hz]
  have hab := abs_add_le ((s : ℝ) * (b : ℝ) ^ 2 * v / 2) (r ^ 2 * den * err)
  rw [abs_div, abs_mul, abs_mul, hsa, one_mul, abs_of_nonneg (sq_nonneg (b : ℝ)),
    abs_of_nonneg hv₀, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 2),
    abs_mul, abs_mul, abs_of_nonneg (sq_nonneg r), abs_of_pos hd] at hab
  have hbabs : |(b : ℝ)| < U / r + 2 * r / (4 * (k : ℝ) + 6) := by
    have h₁ : r ^ 2 * (den * |err|) < r ^ 2 * (2 / (4 * (k : ℝ) + 6)) :=
      mul_lt_mul_of_pos_left hRerr (by positivity)
    have h₂ : |(b : ℝ)| * r < U + r ^ 2 * (2 / (4 * (k : ℝ) + 6)) := by linarith
    have h₃ : U / r + 2 * r / (4 * (k : ℝ) + 6) =
        (U + r ^ 2 * (2 / (4 * (k : ℝ) + 6))) / r := by
      field_simp
    rw [h₃, lt_div_iff₀ hr₀]
    exact h₂
  have hb2 : (b : ℝ) ^ 2 ≤ (U / r + 2 * r / (4 * (k : ℝ) + 6)) ^ 2 := by
    rw [← sq_abs (b : ℝ)]
    exact pow_le_pow_left₀ (abs_nonneg _) hbabs.le 2
  have hterm₁ : (b : ℝ) ^ 2 * v / 2 ≤
      (U / r + 2 * r / (4 * (k : ℝ) + 6)) ^ 2 * (1 / (4 * (k : ℝ) + 2)) / 2 := by
    have hm := mul_le_mul hb2 hv hv₀ (sq_nonneg _)
    linarith
  have hterm₂ : r ^ 2 * den * |err| < r ^ 2 * (2 / (4 * (k : ℝ) + 6)) := by
    have h := mul_lt_mul_of_pos_left hRerr (by positivity : (0 : ℝ) < r ^ 2)
    simpa only [mul_assoc] using h
  have hprofile : (U / r + 2 * r / (4 * (k : ℝ) + 6)) ^ 2 * (1 / (4 * (k : ℝ) + 2)) / 2 +
      r ^ 2 * (2 / (4 * (k : ℝ) + 6)) = latticeProfile U k r := by
    unfold latticeProfile
    field_simp
    ring
  have hconv :
      latticeProfile U k r ≤ max (latticeProfile U k (1 / 4)) (latticeProfile U k (4 * U)) := by
    rw [latticeProfile_eq U k r, latticeProfile_eq U k (1 / 4), latticeProfile_eq U k (4 * U)]
    exact convex_profile_le_max (by positivity) (by norm_num)
      (pow_le_pow_left₀ (by norm_num) hrlo 2) (pow_le_pow_left₀ hr₀.le hrhi 2)
  calc _ ≤ _ := hab
    _ < _ := add_lt_add_of_le_of_lt hterm₁ hterm₂
    _ = latticeProfile U k r := hprofile
    _ ≤ _ := hconv

private theorem latticeProfile_antitone {U r : ℝ} (hU : 0 ≤ U) (hr : 0 < r) {m k : ℕ}
    (hmk : m ≤ k) : latticeProfile U k r ≤ latticeProfile U m r := by
  have h : (m : ℝ) ≤ k := by exact_mod_cast hmk
  unfold latticeProfile
  gcongr

private theorem profile_81 {k : ℕ} (hk : 1104 ≤ k) :
    max (latticeProfile 81 k (1 / 4)) (latticeProfile 81 k (4 * 81)) ≤ 257 / 2 - 81 := by
  apply max_le
  · calc latticeProfile 81 k (1 / 4) ≤ latticeProfile 81 1104 (1 / 4) :=
          latticeProfile_antitone (by norm_num) (by norm_num) hk
      _ ≤ 257 / 2 - 81 := by unfold latticeProfile; norm_num
  · calc latticeProfile 81 k (4 * 81) ≤ latticeProfile 81 1104 (4 * 81) :=
          latticeProfile_antitone (by norm_num) (by norm_num) hk
      _ ≤ 257 / 2 - 81 := by unfold latticeProfile; norm_num

private theorem profile_418 {k : ℕ} (hk : 1244 ≤ k) :
    max (latticeProfile (418 / 5) k (1 / 4)) (latticeProfile (418 / 5) k (4 * (418 / 5))) ≤
      257 / 2 - 418 / 5 := by
  apply max_le
  · calc latticeProfile (418 / 5) k (1 / 4) ≤ latticeProfile (418 / 5) 1244 (1 / 4) :=
          latticeProfile_antitone (by norm_num) (by norm_num) hk
      _ ≤ 257 / 2 - 418 / 5 := by unfold latticeProfile; norm_num
  · calc latticeProfile (418 / 5) k (4 * (418 / 5)) ≤
          latticeProfile (418 / 5) 1244 (4 * (418 / 5)) :=
          latticeProfile_antitone (by norm_num) (by norm_num) hk
      _ ≤ 257 / 2 - 418 / 5 := by unfold latticeProfile; norm_num

/-! ### Explicit growth and size -/

/-- `D_{k+1} ≤ (4k + 3)^(k+1)` for the Padé denominators. -/
theorem padeDenominator_succ_le_pow (k : ℕ) :
    padeDenominator (k + 1) ≤ (4 * k + 3) ^ (k + 1) := by
  induction k with
  | zero => decide
  | succ k ih =>
    have hm : padeDenominator k ≤ padeDenominator (k + 1) :=
      ClassicalDigitObstructions.padeDenominator_mono (Nat.le_succ k)
    have hs : padeDenominator (k + 1 + 1) ≤ (4 * (k + 1) + 3) * padeDenominator (k + 1) := by
      rw [padeDenominator]
      nlinarith
    calc padeDenominator (k + 1 + 1) ≤ (4 * (k + 1) + 3) * padeDenominator (k + 1) := hs
      _ ≤ (4 * (k + 1) + 3) * (4 * k + 3) ^ (k + 1) := Nat.mul_le_mul_left _ ih
      _ ≤ (4 * (k + 1) + 3) * (4 * (k + 1) + 3) ^ (k + 1) :=
          Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by omega) _)
      _ = (4 * (k + 1) + 3) ^ (k + 1 + 1) :=
          (mul_comm _ _).trans (pow_succ _ _).symm

private theorem pow_square_bound {n : ℕ} (hn : 64 ≤ n) : 65536 * n ^ 2 ≤ 2 ^ n := by
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ m hm ih =>
    have h2 : (m + 1) ^ 2 ≤ 2 * m ^ 2 := by nlinarith
    calc 65536 * (m + 1) ^ 2 ≤ 65536 * (2 * m ^ 2) := Nat.mul_le_mul_left _ h2
      _ = 2 * (65536 * m ^ 2) := by ring
      _ ≤ 2 * 2 ^ m := Nat.mul_le_mul_left _ ih
      _ = 2 ^ (m + 1) := by rw [pow_succ, mul_comm]

/-- The growth hypothesis of the Phase 64 decimal argument, with the explicit cutoff `n ≥ 64`:
if `0 < i` and `D_i ≤ 4 · 9 · 10^n`, then `129 (4i + 3) < 2^n` and `8 i² < 2^(n-8)`. -/
theorem decimal_growth_explicit {n i : ℕ} (hn : 64 ≤ n) (hi : 0 < i)
    (hD : padeDenominator i ≤ 4 * (9 * 10 ^ n)) :
    129 * (4 * i + 3) < 2 ^ n ∧ 8 * i ^ 2 < 2 ^ (n - 8) := by
  have h9 : 9 * 10 ^ n ≤ 2 ^ (4 * n + 4) := by
    rw [pow_add, pow_mul]
    calc 9 * 10 ^ n ≤ 16 ^ n * 16 := by
          rw [mul_comm]
          exact Nat.mul_le_mul (Nat.pow_le_pow_left (by norm_num) n) (by norm_num)
      _ = (2 ^ 4) ^ n * 2 ^ 4 := by norm_num
  have hidx : i ≤ 4 * n + 4 + 3 := pade_index_bound hi (hD.trans (Nat.mul_le_mul_left 4 h9))
  have hpow := pow_square_bound hn
  have hsplit : 2 ^ n = 2 ^ (n - 8) * 256 := by
    rw [show (256 : ℕ) = 2 ^ 8 by norm_num, ← pow_add, Nat.sub_add_cancel (by omega : 8 ≤ n)]
  have hsq : i ^ 2 ≤ (4 * n + 7) ^ 2 := Nat.pow_le_pow_left (by omega) 2
  have hnn : 64 * n ≤ n ^ 2 := by nlinarith
  constructor
  · nlinarith
  · nlinarith

private theorem decimal_scale_le {m n : ℕ} (hmn : m ≤ n) : 9 * 10 ^ m ≤ 9 * 10 ^ n :=
  Nat.mul_le_mul_left 9 (Nat.pow_le_pow_right (Nat.zero_lt_succ 9) hmn)

/-- The size condition `D_1105 ≤ 9 · 10^n` of the sharp tail, for `n ≥ 4028`. -/
theorem decimal_tail_size_4028 {n : ℕ} (hn : 4028 ≤ n) : padeDenominator 1105 ≤ 9 * 10 ^ n := by
  have h₁ := padeDenominator_succ_le_pow 1104
  have h₂ : (4 * 1104 + 3) ^ (1104 + 1) ≤ 9 * 10 ^ 4028 := by decide +kernel
  exact h₁.trans (h₂.trans (decimal_scale_le hn))

/-- The size condition `D_1245 ≤ 9 · 10^n` of the sharp floor, for `n ≥ 4602`. -/
theorem decimal_tail_size_4602 {n : ℕ} (hn : 4602 ≤ n) : padeDenominator 1245 ≤ 9 * 10 ^ n := by
  have h₁ := padeDenominator_succ_le_pow 1244
  have h₂ : (4 * 1244 + 3) ^ (1244 + 1) ≤ 9 * 10 ^ 4602 := by decide +kernel
  exact h₁.trans (h₂.trans (decimal_scale_le hn))

/-! ### The effective tail -/

private theorem decimal_engine {n J : ℕ} {U : ℝ} (hn : 64 ≤ n) (hU : 1 ≤ U) (hU' : U ≤ 129)
    (hJ : 260 ≤ J) (hJq : padeDenominator (J + 1) ≤ 9 * 10 ^ n)
    (hprof : ∀ k, J ≤ k →
      max (latticeProfile U k (1 / 4)) (latticeProfile U k (4 * U)) ≤ 257 / 2 - U) :
    U < (9 * (10 : ℝ) ^ n) * distInt ((9 * (10 : ℝ) ^ n) * Real.exp 1) := by
  let q : ℕ := 9 * 10 ^ n
  have hqR : (9 * (10 : ℝ) ^ n) = (q : ℝ) := by simp [q]
  rw [hqR]
  obtain ⟨p, hp⟩ := distInt_eq_abs_integer ((q : ℝ) * Real.exp 1)
  rw [hp]
  by_contra! hsmall
  have hq0 : 0 < q := by positivity
  have hq7 : 7 ≤ q := by
    have : 1 ≤ 10 ^ n := Nat.one_le_pow _ _ (by norm_num)
    omega
  have hd : 2 ^ n ∣ q := Dvd.dvd.mul_left (pow_dvd_pow_of_dvd (by norm_num : 2 ∣ 10) n) 9
  have hg (i : ℕ) (hi : 0 < i) (hD : padeDenominator i ≤ 4 * q) :
      129 * (4 * i + 3) < 2 ^ n ∧ 8 * i ^ 2 < 2 ^ (n - 8) :=
    decimal_growth_explicit hn hi hD
  have hs129 : (q : ℝ) * |(q : ℝ) * Real.exp 1 - p| ≤ 129 := hsmall.trans hU'
  obtain ⟨k, a, b, hk, ha, hb, -, hlow, -, hc, herr⟩ :=
    pade_lattice_half_integer_sharp (q := q) (J := J) (p := p) hU hq7 (by omega) hJq
      (fun i hi => noCoincidence (by omega) hq0 hd (fun j h₁ h₂ => (hg j h₁ h₂).1) hs129)
      hsmall
  have hD : padeDenominator (k + 1) ≤ 4 * q := by
    have h : (padeDenominator (k + 1) : ℝ) ≤ 4 * q := by linarith
    exact_mod_cast h
  have hz := coordinates (B := 257) (n := n) (q := q) (k := k + 1) (a := a) (h := b)
    (Or.inr (Or.inr rfl)) (by omega) hq0 hd (fun h => absurd h (by decide)) (fun _ => rfl)
    (by omega) (hg (k + 1) (by omega) hD).2 ha hb
    (by rw [form, padePrevious_step]; exact hc.symm)
  have hprod : (257 : ℝ) ≤ |(a : ℝ) * b| := by
    have h : (257 : ℤ) ≤ |a * b| := by exact_mod_cast hz
    exact_mod_cast h
  let y := (q : ℝ) * ((q : ℝ) * Real.exp 1 - p)
  let z := (-1 : ℝ) ^ k * (a : ℝ) * (b : ℝ) / 2
  have hzabs : (257 : ℝ) / 2 ≤ |z| := by
    simp only [z]
    rw [abs_div, mul_assoc, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul,
      abs_of_pos (by norm_num : (0 : ℝ) < 2)]
    linarith
  have hyabs : |y| ≤ U := by
    simpa only [y, abs_mul, Nat.abs_cast] using hsmall
  have h₄ := abs_sub_abs_le_abs_sub z y
  rw [abs_sub_comm] at h₄
  have h₅ : |y - z| < 257 / 2 - U := herr.trans_le (hprof k (by omega))
  linarith

/-- The explicit decimal floor: `(9 · 10^n) ‖9 · 10^n e‖ > 418/5` for every `n ≥ 4602`. -/
theorem euler_decimal_floor_418_fifths_of_4602 {n : ℕ} (hn : 4602 ≤ n) :
    (418 : ℝ) / 5 < (9 * (10 : ℝ) ^ n) * distInt ((9 * (10 : ℝ) ^ n) * Real.exp 1) :=
  decimal_engine (J := 1244) (by omega) (by norm_num) (by norm_num) (by norm_num)
    (decimal_tail_size_4602 hn) (fun _ hk => profile_418 hk)

/-- The explicit decimal floor `418/5` at the cutoff `n ≥ 50005` of Appendix A. -/
theorem euler_decimal_floor_418_fifths {n : ℕ} (hn : 50005 ≤ n) :
    (418 : ℝ) / 5 < (9 * (10 : ℝ) ^ n) * distInt ((9 * (10 : ℝ) ^ n) * Real.exp 1) :=
  euler_decimal_floor_418_fifths_of_4602 (by omega)

/-- Effective tail: for every `n ≥ 4028` the decimal digits of `e` in positions
`n + 1, …, 2n` are not all equal. -/
theorem euler_decimal_window_tail_4028 {n : ℕ} (hn : 4028 ≤ n) :
    ∃ j, n ≤ j ∧ j + 1 < 2 * n ∧
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1) := by
  have hfloor := decimal_engine (n := n) (J := 1104) (U := 81) (by omega) (by norm_num)
    (by norm_num) (by norm_num) (decimal_tail_size_4028 hn) (fun _ hk => profile_81 hk)
  by_contra! h
  have ht := repeatedBound (Real.exp 1) n n (fun j hj hj' => h j hj (by omega))
  have h81 := mul_le_mul_of_nonneg_left ht (by norm_num : (0 : ℝ) ≤ 9)
  linarith

/-- The effective tail at the cutoff `n ≥ 50005` of Appendix A. -/
theorem euler_decimal_window_tail_50005 {n : ℕ} (hn : 50005 ≤ n) :
    ∃ j, n ≤ j ∧ j + 1 < 2 * n ∧
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1) :=
  euler_decimal_window_tail_4028 (by omega)

/-! ### Exact Taylor enclosures and digit certificates -/

/-- Taylor numerators `A_M = M! · ∑_{i ≤ M} 1/i!`, with `A_0 = 1` and `A_{M+1} = (M+1) A_M + 1`. -/
def taylorNum : ℕ → ℕ
  | 0 => 1
  | M + 1 => (M + 1) * taylorNum M + 1

/-- `A_M / M!` is the Taylor sum of `e` through the term `1/M!`. -/
theorem taylorNum_div_factorial (M : ℕ) :
    (taylorNum M : ℝ) / M.factorial = ∑ i ∈ range (M + 1), (1 : ℝ) / i.factorial := by
  induction M with
  | zero => simp [taylorNum]
  | succ M ih =>
    rw [sum_range_succ, ← ih, taylorNum, Nat.factorial_succ]
    have hF : (0 : ℝ) < M.factorial := by exact_mod_cast Nat.factorial_pos M
    push_cast
    field_simp

/-- The Taylor enclosure `A_M / M! < e < (A_M + 1) / M!` for every `M ≥ 1`. -/
theorem exp_one_taylor_enclosure {M : ℕ} (hM : 1 ≤ M) :
    (taylorNum M : ℝ) / M.factorial < Real.exp 1 ∧
      Real.exp 1 < ((taylorNum M : ℝ) + 1) / M.factorial := by
  have hF : (0 : ℝ) < M.factorial := by exact_mod_cast Nat.factorial_pos M
  have hs : ∑ i ∈ range (M + 1), (1 : ℝ) ^ i / (i.factorial : ℝ) =
      (taylorNum M : ℝ) / M.factorial := by
    rw [taylorNum_div_factorial M]
    simp only [one_pow]
  constructor
  · have h := Real.sum_le_exp_of_nonneg (x := 1) zero_le_one (M + 2)
    rw [sum_range_succ, hs] at h
    have hpos : (0 : ℝ) < 1 ^ (M + 1) / ((M + 1).factorial : ℝ) := by positivity
    linarith
  · have h := Real.exp_bound' (x := 1) zero_le_one le_rfl (n := M + 1) (by omega)
    rw [hs] at h
    have htail : (1 : ℝ) ^ (M + 1) * (((M + 1 : ℕ) : ℝ) + 1) /
        (((M + 1).factorial : ℝ) * ((M + 1 : ℕ) : ℝ)) < 1 / M.factorial := by
      rw [Nat.factorial_succ, one_pow, one_mul, div_lt_div_iff₀ (by positivity) hF]
      have hM' : (1 : ℝ) ≤ M := by exact_mod_cast hM
      push_cast
      nlinarith [mul_pos hF (show (0 : ℝ) < (M : ℝ) ^ 2 + M - 1 by nlinarith)]
    rw [add_div]
    linarith

/-- Composition of the affine maps `t ↦ k t + 1` for `lo ≤ k < lo + len`, as a pair
`(slope, intercept)`, computed by binary splitting with recursion depth at most `fuel`. -/
def affineComp : ℕ → ℕ → ℕ → ℕ × ℕ
  | 0, lo, len => if len = 0 then (1, 0) else (lo, 1)
  | fuel + 1, lo, len =>
    if len ≤ 1 then (if len = 0 then (1, 0) else (lo, 1))
    else
      let x := affineComp fuel lo (len / 2)
      let y := affineComp fuel (lo + len / 2) (len - len / 2)
      (y.1 * x.1, y.1 * x.2 + y.2)

private def affineSlow (lo : ℕ) : ℕ → ℕ × ℕ
  | 0 => (1, 0)
  | len + 1 => ((lo + len) * (affineSlow lo len).1, (lo + len) * (affineSlow lo len).2 + 1)

private theorem affineSlow_add (lo m : ℕ) : ∀ n : ℕ,
    affineSlow lo (m + n) =
      ((affineSlow (lo + m) n).1 * (affineSlow lo m).1,
        (affineSlow (lo + m) n).1 * (affineSlow lo m).2 + (affineSlow (lo + m) n).2)
  | 0 => by simp [affineSlow]
  | n + 1 => by
    rw [← add_assoc, affineSlow, affineSlow, affineSlow_add lo m n]
    simp only [Prod.mk.injEq]
    constructor <;> ring

private theorem affineComp_eq : ∀ (fuel lo len : ℕ), len ≤ 2 ^ fuel →
    affineComp fuel lo len = affineSlow lo len
  | 0, lo, len, h => by
    rw [pow_zero] at h
    interval_cases len <;> simp [affineComp, affineSlow]
  | fuel + 1, lo, len, h => by
    rw [affineComp]
    split_ifs with h₁ h₀
    · subst h₀
      simp [affineSlow]
    · obtain rfl : len = 1 := by omega
      simp [affineSlow]
    · rw [pow_succ] at h
      have e₁ := affineComp_eq fuel lo (len / 2) (by omega)
      have e₂ := affineComp_eq fuel (lo + len / 2) (len - len / 2) (by omega)
      simp only [e₁, e₂]
      conv_rhs => rw [show len = len / 2 + (len - len / 2) by omega]
      rw [affineSlow_add]

private theorem affineSlow_one (M : ℕ) :
    (affineSlow 1 M).1 = M.factorial ∧
      (affineSlow 1 M).1 + (affineSlow 1 M).2 = taylorNum M := by
  induction M with
  | zero => simp [affineSlow, taylorNum]
  | succ M ih =>
    obtain ⟨h₁, h₂⟩ := ih
    simp only [affineSlow, taylorNum, Nat.factorial_succ]
    constructor
    · rw [h₁]
      ring
    · rw [← h₂]
      ring

/-- With enough fuel, the slope of `affineComp fuel 1 M` is `M!`. -/
theorem affineComp_fst {fuel M : ℕ} (h : M ≤ 2 ^ fuel) :
    (affineComp fuel 1 M).1 = M.factorial := by
  rw [affineComp_eq fuel 1 M h]
  exact (affineSlow_one M).1

/-- With enough fuel, slope plus intercept of `affineComp fuel 1 M` is `A_M`. -/
theorem affineComp_fst_add_snd {fuel M : ℕ} (h : M ≤ 2 ^ fuel) :
    (affineComp fuel 1 M).1 + (affineComp fuel 1 M).2 = taylorNum M := by
  rw [affineComp_eq fuel 1 M h]
  exact (affineSlow_one M).2

/-- Certificate for two consecutive decimal digits of `e`. With `F = M!` and `A = A_M` read off
`affineComp`, both ends of the Taylor enclosure give the same `H = ⌊10^P e⌋`, and the last
two decimal digits of `H` are `d₁ d₂`. -/
def digitCert (fuel M P d₁ d₂ : ℕ) : Bool :=
  let c := affineComp fuel 1 M
  let A := c.1 + c.2
  let H := A * 10 ^ P / c.1
  H == (A + 1) * 10 ^ P / c.1 && H / 10 % 10 == d₁ && H % 10 == d₂

/-- Soundness of `digitCert`: the certified digits are the decimal digits of `e` in places
`P - 1` and `P`. -/
theorem digitCert_sound {fuel M P d₁ d₂ : ℕ} (hM : 1 ≤ M) (hf : M ≤ 2 ^ fuel) (hP : 2 ≤ P)
    (h : digitCert fuel M P d₁ d₂ = true) :
    wordAt 10 1 (Real.exp 1) (P - 2) = d₁ ∧ wordAt 10 1 (Real.exp 1) (P - 1) = d₂ := by
  have hA := affineComp_fst_add_snd hf
  have hF := affineComp_fst hf
  simp only [digitCert, Bool.and_eq_true, beq_iff_eq] at h
  rw [hA, hF] at h
  obtain ⟨⟨hH, h₁⟩, h₂⟩ := h
  generalize hHdef : taylorNum M * 10 ^ P / M.factorial = H at hH h₁ h₂
  obtain ⟨hlo, hhi⟩ := exp_one_taylor_enclosure hM
  have hFpos : 0 < M.factorial := Nat.factorial_pos M
  have hFR : (0 : ℝ) < M.factorial := by exact_mod_cast hFpos
  have hTR : (0 : ℝ) < 10 ^ P := by positivity
  have hlow : (H : ℝ) ≤ 10 ^ P * Real.exp 1 := by
    have h₃ : H * M.factorial ≤ taylorNum M * 10 ^ P := by
      rw [← hHdef]
      exact Nat.div_mul_le_self _ _
    have h₄ : (H : ℝ) * M.factorial ≤ taylorNum M * 10 ^ P := by exact_mod_cast h₃
    have h₅ : (taylorNum M : ℝ) < Real.exp 1 * M.factorial := (div_lt_iff₀ hFR).mp hlo
    have h₆ := mul_lt_mul_of_pos_right h₅ hTR
    have h₇ : (H : ℝ) * M.factorial ≤ (10 ^ P * Real.exp 1) * M.factorial := by linarith
    exact le_of_mul_le_mul_right h₇ hFR
  have hhigh : (10 : ℝ) ^ P * Real.exp 1 < H + 1 := by
    have h₃ : (taylorNum M + 1) * 10 ^ P < H * M.factorial + M.factorial := by
      have h₈ := Nat.lt_div_mul_add (a := (taylorNum M + 1) * 10 ^ P) hFpos
      rwa [← hH] at h₈
    have h₄ : ((taylorNum M : ℝ) + 1) * 10 ^ P < H * M.factorial + M.factorial := by
      exact_mod_cast h₃
    have h₅ : Real.exp 1 * M.factorial < taylorNum M + 1 := (lt_div_iff₀ hFR).mp hhi
    have h₆ := mul_lt_mul_of_pos_right h₅ hTR
    have h₇ : (10 ^ P * Real.exp 1) * M.factorial < ((H : ℝ) + 1) * M.factorial := by linarith
    exact lt_of_mul_lt_mul_right h₇ hFR.le
  have hfl (m : ℕ) (hm : m ≤ P) :
      ⌊(10 : ℝ) ^ (P - m) * Real.exp 1⌋ = ((H / 10 ^ m : ℕ) : ℤ) := by
    rw [Int.floor_eq_iff]
    have hpm : (10 : ℝ) ^ P = 10 ^ (P - m) * 10 ^ m := by
      rw [← pow_add, Nat.sub_add_cancel hm]
    have h10 : (0 : ℝ) < 10 ^ m := by positivity
    have hq₁ : ((H / 10 ^ m : ℕ) : ℝ) * 10 ^ m ≤ H := by
      exact_mod_cast Nat.div_mul_le_self H (10 ^ m)
    have hq₂ : (H : ℝ) + 1 ≤ ((H / 10 ^ m : ℕ) : ℝ) * 10 ^ m + 10 ^ m := by
      exact_mod_cast Nat.succ_le_of_lt (Nat.lt_div_mul_add (a := H) (b := 10 ^ m) (by positivity))
    rw [hpm] at hlow hhigh
    push_cast
    constructor
    · have h₃ : ((H / 10 ^ m : ℕ) : ℝ) * 10 ^ m ≤ (10 ^ (P - m) * Real.exp 1) * 10 ^ m := by
        linarith
      exact le_of_mul_le_mul_right h₃ h10
    · have h₃ : (10 ^ (P - m) * Real.exp 1) * 10 ^ m < (((H / 10 ^ m : ℕ) : ℝ) + 1) * 10 ^ m := by
        calc
          _ = 10 ^ (P - m) * 10 ^ m * Real.exp 1 := by ac_rfl
          _ < (H : ℝ) + 1 := hhigh
          _ ≤ (((H / 10 ^ m : ℕ) : ℝ) + 1) * 10 ^ m := by rwa [add_mul, one_mul]
      exact lt_of_mul_lt_mul_right h₃ h10.le
  have hw (i : ℕ) (hi : i + 1 ≤ P) : (wordAt 10 1 (Real.exp 1) i : ℤ) =
      ((H / 10 ^ (P - (i + 1)) : ℕ) : ℤ) - 10 * ((H / 10 ^ (P - i) : ℕ) : ℤ) := by
    have e₁ := hfl (P - (i + 1)) (Nat.sub_le _ _)
    have e₂ := hfl (P - i) (Nat.sub_le _ _)
    rw [Nat.sub_sub_self hi] at e₁
    rw [Nat.sub_sub_self (by omega : i ≤ P)] at e₂
    rw [wordAt_eq_prefix_sub]
    simp only [intPrefix, Nat.cast_ofNat, pow_one]
    rw [e₁, e₂]
  constructor
  · have hw' := hw (P - 2) (by omega)
    rw [show P - (P - 2 + 1) = 1 by omega, show P - (P - 2) = 2 by omega] at hw'
    norm_num at hw'
    omega
  · have hw' := hw (P - 1) (by omega)
    rw [show P - (P - 1 + 1) = 0 by omega, show P - (P - 1) = 1 by omega] at hw'
    norm_num at hw'
    omega

/-! ### Digit pairs checked by the kernel

The pair named `j` states the digits of `e` in places `j` and `j + 1`. -/

/-- `e = 2.71…`: digits 1 and 2 are `7` and `1`. -/
theorem euler_decimal_digit_pair_1 :
    wordAt 10 1 (Real.exp 1) 0 = 7 ∧ wordAt 10 1 (Real.exp 1) 1 = 1 :=
  digitCert_sound (fuel := 11) (M := 8) (P := 2) (d₁ := 7) (d₂ := 1) (by norm_num)
    (by norm_num) le_rfl (by decide +kernel)

/-- Digits 3 and 4 of `e` are `8` and `2`. -/
theorem euler_decimal_digit_pair_3 :
    wordAt 10 1 (Real.exp 1) 2 = 8 ∧ wordAt 10 1 (Real.exp 1) 3 = 2 :=
  digitCert_sound (fuel := 11) (M := 10) (P := 4) (d₁ := 8) (d₂ := 2) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-- Digits 5 and 6 of `e` are `8` and `1`. -/
theorem euler_decimal_digit_pair_5 :
    wordAt 10 1 (Real.exp 1) 4 = 8 ∧ wordAt 10 1 (Real.exp 1) 5 = 1 :=
  digitCert_sound (fuel := 11) (M := 12) (P := 6) (d₁ := 8) (d₂ := 1) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-- Digits 9 and 10 of `e` are `8` and `4`. -/
theorem euler_decimal_digit_pair_9 :
    wordAt 10 1 (Real.exp 1) 8 = 8 ∧ wordAt 10 1 (Real.exp 1) 9 = 4 :=
  digitCert_sound (fuel := 11) (M := 15) (P := 10) (d₁ := 8) (d₂ := 4) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-- Digits 17 and 18 of `e` are `3` and `5`. -/
theorem euler_decimal_digit_pair_17 :
    wordAt 10 1 (Real.exp 1) 16 = 3 ∧ wordAt 10 1 (Real.exp 1) 17 = 5 :=
  digitCert_sound (fuel := 11) (M := 22) (P := 18) (d₁ := 3) (d₂ := 5) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-- Digits 33 and 34 of `e` are `2` and `4`. -/
theorem euler_decimal_digit_pair_33 :
    wordAt 10 1 (Real.exp 1) 32 = 2 ∧ wordAt 10 1 (Real.exp 1) 33 = 4 :=
  digitCert_sound (fuel := 11) (M := 33) (P := 34) (d₁ := 2) (d₂ := 4) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-- Digits 65 and 66 of `e` are `2` and `4`. -/
theorem euler_decimal_digit_pair_65 :
    wordAt 10 1 (Real.exp 1) 64 = 2 ∧ wordAt 10 1 (Real.exp 1) 65 = 4 :=
  digitCert_sound (fuel := 11) (M := 53) (P := 66) (d₁ := 2) (d₂ := 4) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-- Digits 128 and 129 of `e` are `9` and `6`. -/
theorem euler_decimal_digit_pair_128 :
    wordAt 10 1 (Real.exp 1) 127 = 9 ∧ wordAt 10 1 (Real.exp 1) 128 = 6 :=
  digitCert_sound (fuel := 11) (M := 87) (P := 129) (d₁ := 9) (d₂ := 6) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-- Digits 255 and 256 of `e` are `4` and `8`. -/
theorem euler_decimal_digit_pair_255 :
    wordAt 10 1 (Real.exp 1) 254 = 4 ∧ wordAt 10 1 (Real.exp 1) 255 = 8 :=
  digitCert_sound (fuel := 11) (M := 148) (P := 256) (d₁ := 4) (d₂ := 8) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-- Digits 509 and 510 of `e` are `1` and `5`. -/
theorem euler_decimal_digit_pair_509 :
    wordAt 10 1 (Real.exp 1) 508 = 1 ∧ wordAt 10 1 (Real.exp 1) 509 = 5 :=
  digitCert_sound (fuel := 11) (M := 259) (P := 510) (d₁ := 1) (d₂ := 5) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-- Digits 1017 and 1018 of `e` are `4` and `3`. -/
theorem euler_decimal_digit_pair_1017 :
    wordAt 10 1 (Real.exp 1) 1016 = 4 ∧ wordAt 10 1 (Real.exp 1) 1017 = 3 :=
  digitCert_sound (fuel := 11) (M := 458) (P := 1018) (d₁ := 4) (d₂ := 3) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-- Digits 2033 and 2034 of `e` are `7` and `8`. -/
theorem euler_decimal_digit_pair_2033 :
    wordAt 10 1 (Real.exp 1) 2032 = 7 ∧ wordAt 10 1 (Real.exp 1) 2033 = 8 :=
  digitCert_sound (fuel := 11) (M := 821) (P := 2034) (d₁ := 7) (d₂ := 8) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-- Digits 4065 and 4066 of `e` are `2` and `3`. -/
theorem euler_decimal_digit_pair_4065 :
    wordAt 10 1 (Real.exp 1) 4064 = 2 ∧ wordAt 10 1 (Real.exp 1) 4065 = 3 :=
  digitCert_sound (fuel := 11) (M := 1486) (P := 4066) (d₁ := 2) (d₂ := 3) (by norm_num)
    (by norm_num) (by norm_num) (by decide +kernel)

/-! ### Every window and the logarithmic count -/

private theorem window_of_pair {n i a b : ℕ}
    (hd : wordAt 10 1 (Real.exp 1) i = a ∧ wordAt 10 1 (Real.exp 1) (i + 1) = b)
    (hab : a ≠ b) (h₁ : n ≤ i) (h₂ : i + 1 < 2 * n) :
    ∃ j, n ≤ j ∧ j + 1 < 2 * n ∧
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1) :=
  ⟨i, h₁, h₂, by rw [hd.1, hd.2]; exact hab⟩

/-- The finite range: every window of positions `n + 1, …, 2n` with `2 ≤ n ≤ 4064`
contains a digit change, by the twelve certified digit pairs. -/
theorem euler_decimal_window_finite {n : ℕ} (h2 : 2 ≤ n) (hn : n < 4065) :
    ∃ j, n ≤ j ∧ j + 1 < 2 * n ∧
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1) := by
  by_cases c₁ : n ≤ 2
  · exact window_of_pair euler_decimal_digit_pair_3 (by decide) (by omega) (by omega)
  by_cases c₂ : n ≤ 4
  · exact window_of_pair euler_decimal_digit_pair_5 (by decide) (by omega) (by omega)
  by_cases c₃ : n ≤ 8
  · exact window_of_pair euler_decimal_digit_pair_9 (by decide) (by omega) (by omega)
  by_cases c₄ : n ≤ 16
  · exact window_of_pair euler_decimal_digit_pair_17 (by decide) (by omega) (by omega)
  by_cases c₅ : n ≤ 32
  · exact window_of_pair euler_decimal_digit_pair_33 (by decide) (by omega) (by omega)
  by_cases c₆ : n ≤ 64
  · exact window_of_pair euler_decimal_digit_pair_65 (by decide) (by omega) (by omega)
  by_cases c₇ : n ≤ 127
  · exact window_of_pair euler_decimal_digit_pair_128 (by decide) (by omega) (by omega)
  by_cases c₈ : n ≤ 254
  · exact window_of_pair euler_decimal_digit_pair_255 (by decide) (by omega) (by omega)
  by_cases c₉ : n ≤ 508
  · exact window_of_pair euler_decimal_digit_pair_509 (by decide) (by omega) (by omega)
  by_cases c₁₀ : n ≤ 1016
  · exact window_of_pair euler_decimal_digit_pair_1017 (by decide) (by omega) (by omega)
  by_cases c₁₁ : n ≤ 2032
  · exact window_of_pair euler_decimal_digit_pair_2033 (by decide) (by omega) (by omega)
  exact window_of_pair euler_decimal_digit_pair_4065 (by decide) (by omega) (by omega)

/-- Every decimal window: for every `n ≥ 2` the decimal digits of `e` in positions
`n + 1, …, 2n` are not all equal. -/
theorem euler_decimal_change_all_n {n : ℕ} (hn : 2 ≤ n) :
    ∃ j, n ≤ j ∧ j + 1 < 2 * n ∧
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1) := by
  by_cases h : n < 4065
  · exact euler_decimal_window_finite hn h
  · exact euler_decimal_window_tail_4028 (by omega)

/-- Non-vacuity at the first admissible window: positions 3 and 4 hold a change. -/
theorem euler_decimal_change_at_two :
    ∃ j, 2 ≤ j ∧ j + 1 < 2 * 2 ∧
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1) :=
  euler_decimal_change_all_n le_rfl

/-- Explicit logarithmic count: for every `N ≥ 3`, at least `2 + ⌊log₂ (N - 2)⌋` of the
adjacent digit pairs among the first `N` decimal digits of `e` differ. -/
theorem euler_decimal_change_count {N : ℕ} (hN : 3 ≤ N) :
    2 + Nat.log 2 (N - 2) ≤ ((Finset.range (N - 1)).filter fun j =>
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1)).card := by
  obtain ⟨d₀, d₁⟩ := euler_decimal_digit_pair_1
  obtain ⟨d₂, -⟩ := euler_decimal_digit_pair_3
  have hex (m : ℕ) : ∃ i, 2 ^ m + 1 ≤ i ∧ i ≤ 2 ^ (m + 1) ∧
      wordAt 10 1 (Real.exp 1) i ≠ wordAt 10 1 (Real.exp 1) (i + 1) := by
    obtain ⟨i, h₁, h₂, h₃⟩ := euler_decimal_change_all_n (n := 2 ^ m + 1)
      (by have := Nat.one_le_two_pow (n := m); omega)
    refine ⟨i, h₁, ?_, h₃⟩
    rw [pow_succ]
    omega
  choose g hg using hex
  generalize hL : Nat.log 2 (N - 2) = L
  have hLN : 2 ^ L ≤ N - 2 := hL ▸ Nat.pow_log_le_self 2 (by omega)
  let F : ℕ → ℕ := fun m => if m = 0 then 0 else if m = 1 then 1 else g (m - 2)
  have hF₂ (m : ℕ) : F (m + 2) = g m := by simp [F]
  have hmono : StrictMono F := by
    refine strictMono_nat_of_lt_succ fun m => ?_
    rcases m with _ | _ | m
    · simp [F]
    · have h := (hg 0).1
      simp only [pow_zero] at h
      simp [F]
      omega
    · change F (m + 2) < F ((m + 1) + 2)
      rw [hF₂, hF₂]
      have h₁ := (hg m).2.1
      have h₂ := (hg (m + 1)).1
      omega
  have hcard : (range (L + 2)).card = 2 + L := by rw [card_range, add_comm]
  rw [← hcard]
  refine card_le_card_of_injOn F ?_ hmono.injective.injOn
  intro m hm
  have hm' : m < L + 2 := mem_range.mp (mem_coe.mp hm)
  apply mem_coe.mpr
  rw [mem_filter, mem_range]
  rcases m with _ | _ | m
  · exact ⟨by simp [F]; omega, by simp [F, d₀, d₁]⟩
  · exact ⟨by simp [F]; omega, by simp [F, d₁, d₂]⟩
  · rw [show m + 1 + 1 = m + 2 by rfl, hF₂]
    have h₁ := (hg m).2.1
    have h₂ : 2 ^ (m + 1) ≤ 2 ^ L := Nat.pow_le_pow_right (by norm_num) (by omega)
    exact ⟨by omega, (hg m).2.2⟩

/-- Non-vacuity and sharpness at `N = 3`: the first three digits `7, 1, 8` hold exactly two
changes, matching the bound `2 + ⌊log₂ 1⌋ = 2`. -/
theorem euler_decimal_change_count_at_three :
    ((Finset.range 2).filter fun j =>
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1)).card = 2 := by
  obtain ⟨d₀, d₁⟩ := euler_decimal_digit_pair_1
  obtain ⟨d₂, -⟩ := euler_decimal_digit_pair_3
  rw [filter_true_of_mem, card_range]
  intro j hj
  rw [mem_range] at hj
  interval_cases j <;> simp [d₀, d₁, d₂]

/-- Sharpness at `N = 4`: the first four digits `7, 1, 8, 2` hold exactly three changes,
matching the bound `2 + ⌊log₂ 2⌋ = 3`. -/
theorem euler_decimal_change_count_at_four :
    ((Finset.range 3).filter fun j =>
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1)).card = 3 := by
  obtain ⟨d₀, d₁⟩ := euler_decimal_digit_pair_1
  obtain ⟨d₂, d₃⟩ := euler_decimal_digit_pair_3
  rw [filter_true_of_mem, card_range]
  intro j hj
  rw [mem_range] at hj
  interval_cases j <;> simp [d₀, d₁, d₂, d₃]

end NormalityChecker.Phase65DecimalEulerEffective
