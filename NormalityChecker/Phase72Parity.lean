module

public import NormalityChecker.Phase71Pell
public import Mathlib.Analysis.Real.Pi.Bounds

/-!
# Phase 72. Ternary parity and one-sided Pell tests

`trit x i` denotes the ordinary fractional digit in position `i + 1`. The floor
at cut `i` is taken on `2 * x`. Its parity can force a *later* digit of `x`.
The two signed tests below concern the initialized residue at cut `jj ℓ - 3`.
The required bounds on arbitrarily late averages are hypotheses.
-/

@[expose] public section

set_option autoImplicit false
open Real Finset
open NormalityChecker.Phase70Cosine NormalityChecker.Phase71Pell

namespace NormalityChecker.Phase72Parity

/-! ## Floor parity and outer digits -/

/-- Floor after shifting the doubled number by `i` ternary places. -/
noncomputable def F (x : ℝ) (i : ℕ) : ℤ := ⌊(3 : ℝ) ^ i * (2 * x)⌋

theorem parity_eq (x : ℝ) (i : ℕ) : F x i % 2 = ⌊2 * frac x i⌋ := by
  have e : (3 : ℝ) ^ i * (2 * x) =
      2 * frac x i + ((2 * ⌊(3 : ℝ) ^ i * x⌋ : ℤ) : ℝ) := by
    unfold frac
    push_cast
    linarith [Int.floor_add_fract ((3 : ℝ) ^ i * x)]
  unfold F
  rw [e, Int.floor_add_intCast]
  have lo : (0 : ℤ) ≤ ⌊2 * frac x i⌋ := Int.floor_nonneg.mpr (by linarith [frac_nonneg x i])
  have hi : ⌊2 * frac x i⌋ < (2 : ℤ) := by
    rw [Int.floor_lt]
    push_cast
    linarith [frac_lt_one x i]
  omega

theorem parity_odd_iff (x : ℝ) (i : ℕ) : F x i % 2 = 1 ↔ 1 / 2 ≤ frac x i := by
  rw [parity_eq, Int.floor_eq_iff]
  push_cast
  constructor
  · rintro ⟨h, -⟩
    linarith
  · intro h
    constructor <;> linarith [frac_lt_one x i]

theorem parity_even_iff (x : ℝ) (i : ℕ) : F x i % 2 = 0 ↔ frac x i < 1 / 2 := by
  rw [← not_le, ← parity_odd_iff]
  omega

theorem odd_of_two {x : ℝ} {i : ℕ} (h : trit x i = 2) : F x i % 2 = 1 :=
  (parity_odd_iff x i).2 (by linarith [(trit_two_iff x i).1 h])

theorem even_of_zero {x : ℝ} {i : ℕ} (h : trit x i = 0) : F x i % 2 = 0 :=
  (parity_even_iff x i).2 (by linarith [(trit_zero_iff x i).1 h])

theorem frac_ne_half {x : ℝ} (hx : Irrational x) (i : ℕ) : frac x i ≠ 1 / 2 := by
  have hirr : Irrational ((3 : ℝ) ^ i * x) := by
    simpa using hx.natCast_mul (show (3 : ℕ) ^ i ≠ 0 by positivity)
  intro he
  apply hirr.ne_rational (2 * ⌊(3 : ℝ) ^ i * x⌋ + 1) 2
  unfold frac at he
  push_cast
  linarith [Int.floor_add_fract ((3 : ℝ) ^ i * x)]

/-- A bounded excess over the midpoint cannot keep growing by a factor of three. -/
lemma no_positive_tail (f : ℕ → ℝ) (N : ℕ) (hb : ∀ i, f i ≤ 1)
    (hg : ∀ i ≥ N, 3 * f i ≤ f (i + 1)) : f N ≤ 0 := by
  have bound (n : ℕ) : ∀ i ≥ N, f i ≤ (1 / 3 : ℝ) ^ n := by
    induction n with
    | zero => intro i _; simpa using hb i
    | succ n ih =>
      intro i hi
      rw [pow_succ]
      linarith [hg i hi, ih (i + 1) (by omega)]
  by_contra! hp
  obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one hp (by norm_num : (1 / 3 : ℝ) < 1)
  exact (bound n N le_rfl).not_gt hn

/-- An odd floor of an irrational number doubled forces a 2 somewhere in the tail. -/
theorem two_of_odd {x : ℝ} (hx : Irrational x) {i : ℕ} (ho : F x i % 2 = 1) :
    ∃ k ≥ i, trit x k = 2 := by
  by_contra! h
  have hg (k : ℕ) (hk : i ≤ k) : 3 * (frac x k - 1 / 2) ≤ frac x (k + 1) - 1 / 2 := by
    have hd : (trit x k : ℝ) ≤ 1 := by
      exact_mod_cast (show trit x k ≤ 1 by have := trit_cases x k; specialize h k hk; omega)
    rw [frac_succ]
    linarith
  have hn := no_positive_tail (fun k => frac x k - 1 / 2) i
    (fun k => by linarith [frac_lt_one x k]) hg
  exact frac_ne_half hx i (by linarith [(parity_odd_iff x i).1 ho])

/-- An even floor forces a 0 somewhere in the tail, including for rational inputs. -/
theorem zero_of_even {x : ℝ} {i : ℕ} (he : F x i % 2 = 0) :
    ∃ k ≥ i, trit x k = 0 := by
  by_contra! h
  have hg (k : ℕ) (hk : i ≤ k) : 3 * (1 / 2 - frac x k) ≤ 1 / 2 - frac x (k + 1) := by
    have hd : 1 ≤ (trit x k : ℝ) := by
      exact_mod_cast (show 1 ≤ trit x k by have := trit_cases x k; specialize h k hk; omega)
    rw [frac_succ]
    linarith
  have hn := no_positive_tail (fun k => 1 / 2 - frac x k) i
    (fun k => by linarith [frac_nonneg x k]) hg
  linarith [(parity_even_iff x i).1 he]

theorem odd_iff_two {x : ℝ} (hx : Irrational x) :
    (∀ N, ∃ i ≥ N, F x i % 2 = 1) ↔ ∀ N, ∃ i ≥ N, trit x i = 2 := by
  constructor <;> intro h N
  · obtain ⟨i, hi, ho⟩ := h N
    obtain ⟨k, hk, hd⟩ := two_of_odd hx ho
    exact ⟨k, hi.trans hk, hd⟩
  · obtain ⟨i, hi, hd⟩ := h N
    exact ⟨i, hi, odd_of_two hd⟩

theorem even_iff_zero (x : ℝ) :
    (∀ N, ∃ i ≥ N, F x i % 2 = 0) ↔ ∀ N, ∃ i ≥ N, trit x i = 0 := by
  constructor <;> intro h N
  · obtain ⟨i, hi, he⟩ := h N
    obtain ⟨k, hk, hd⟩ := zero_of_even he
    exact ⟨k, hi.trans hk, hd⟩
  · obtain ⟨i, hi, hd⟩ := h N
    exact ⟨i, hi, even_of_zero hd⟩

theorem floor_step (x : ℝ) (i : ℕ) : F x (i + 1) = 3 * F x i + trit (2 * x) i := by
  rw [trit_eq_floor_sub]
  unfold F
  omega

theorem flip_iff (x : ℝ) (i : ℕ) : F x i % 2 ≠ F x (i + 1) % 2 ↔ trit (2 * x) i = 1 := by
  rw [floor_step]
  have := trit_cases (2 * x) i
  omega

theorem middle_of_both {x : ℝ} (ho : ∀ N, ∃ i ≥ N, F x i % 2 = 1)
    (he : ∀ N, ∃ i ≥ N, F x i % 2 = 0) : ∀ N, ∃ i ≥ N, trit (2 * x) i = 1 := by
  intro N
  by_contra! h
  have c (k : ℕ) (hk : N ≤ k) : F x N % 2 = F x k % 2 := by
    induction k, hk using Nat.le_induction with
    | base => rfl
    | succ k hk ih => exact ih.trans (not_ne_iff.mp (mt (flip_iff x k).1 (h k hk)))
  obtain ⟨i, hi, h1⟩ := ho N
  obtain ⟨k, hk, h0⟩ := he N
  have := (c i hi).trans h1
  have := (c k hk).trans h0
  omega

/-- The reverse direction is the Phase 71 count transfer from GF-569. -/
theorem middle_iff_outer :
    (∀ N, ∃ i ≥ N, trit (2 * √2) i = 1) ↔
    (∀ N, ∃ i ≥ N, trit (√2) i = 0) ∧ (∀ N, ∃ i ≥ N, trit (√2) i = 2) :=
  ⟨outer_recurrence_of_middle, fun h =>
    middle_of_both ((odd_iff_two irrational_sqrt_two).2 h.2) ((even_iff_zero _).2 h.1)⟩

/-! ## Exact floors at all earlier initialized Pell cuts -/

/-- A distance of less than one unit in the numerator cannot change the floor
when the rational numerator has nonzero residue. -/
lemma floor_window (P M : ℕ) (hP : 0 < P) (hr : M % P ≠ 0) (y : ℝ)
    (hl : 3 * (M : ℝ) - 1 < 3 * (P : ℝ) * y) (hu : 3 * (P : ℝ) * y < 3 * (M : ℝ)) :
    (M : ℝ) / P = (⌊y⌋ : ℝ) + (M % P : ℕ) / (P : ℝ) := by
  have hm : (M : ℝ) = ((M % P : ℕ) : ℝ) + P * ((M / P : ℕ) : ℝ) := by
    exact_mod_cast (Nat.mod_add_div M P).symm
  have hr1 : (1 : ℝ) ≤ (M % P : ℕ) := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr hr
  have hr2 : ((M % P : ℕ) : ℝ) < P := by exact_mod_cast Nat.mod_lt M hP
  have hp : (0 : ℝ) < P := by exact_mod_cast hP
  have hf : ⌊y⌋ = ((M / P : ℕ) : ℤ) := by
    rw [Int.floor_eq_iff, Int.cast_natCast]
    constructor
    · apply le_of_mul_le_mul_left _ hp
      linarith
    · apply lt_of_mul_lt_mul_left _ hp.le
      linarith
  rw [hf, Int.cast_natCast]
  field_simp
  linarith

/-- Nondivisibility at every ternary cut, including the next trit. -/
lemma no_boundary {ℓ : ℕ} (hℓ : 2 ≤ ℓ) (i : ℕ) : ¬ PP ℓ ∣ 3 ^ (i + 1) := by
  have hb := bounds_two hℓ
  exact not_dvd_pow_three (pell_isNorm ℓ) (by omega) hb.2 _

theorem earlier_trit {ℓ i : ℕ} (hℓ : 2 ≤ ℓ) (hi : i ≤ jj ℓ) :
    trit (2 * √2) i = (reader (pp ℓ) (qq ℓ) (3 ^ i) : ℤ) :=
  trit_reader (pell_isNorm ℓ)
    ((Nat.pow_le_pow_right (by norm_num : 0 < 3) hi).trans (tt_le (by omega))) (no_boundary hℓ i)

/-- At every earlier cut the ordinary doubled floor is exactly the integer
part of the scaled rational, and the residue lies strictly between 0 and 1. -/
theorem earlier_floor {ℓ i : ℕ} (hℓ : 2 ≤ ℓ) (hi : i ≤ jj ℓ) :
    let s := (3 : ℕ) ^ i
    let z := (res (pp ℓ) (qq ℓ) s : ℝ) / PP ℓ
    ((s * bigA (pp ℓ) (qq ℓ) : ℕ) : ℝ) / PP ℓ = (F (√2) i : ℝ) + z ∧ 0 < z ∧ z < 1 := by
  let s := (3 : ℕ) ^ i
  have hs : 0 < s := pow_pos (by norm_num) i
  have hle : s ≤ PP ℓ := (Nat.pow_le_pow_right (by norm_num : 0 < 3) hi).trans (tt_le (by omega))
  have hP := hs.trans_le hle
  have hb : ¬ PP ℓ ∣ 3 * s := by
    rw [mul_comm, show s * 3 = 3 ^ (i + 1) by rfl]
    exact no_boundary hℓ i
  have hr : res (pp ℓ) (qq ℓ) s ≠ 0 := by
    intro h
    apply not_dvd_res (pell_isNorm ℓ) hb
    rw [h]
    exact dvd_zero _
  have hp : (0 : ℝ) < PP ℓ := by exact_mod_cast hP
  have hr0 : (0 : ℝ) < res (pp ℓ) (qq ℓ) s := by exact_mod_cast Nat.pos_of_ne_zero hr
  have hr1 : (res (pp ℓ) (qq ℓ) s : ℝ) < PP ℓ := by
    exact_mod_cast Nat.mod_lt (s * bigA (pp ℓ) (qq ℓ)) hP
  obtain ⟨hl, hu⟩ := key_bounds (pell_isNorm ℓ) hs hle
  refine ⟨?_, div_pos hr0 hp, (div_lt_one hp).2 hr1⟩
  have hw := floor_window (PP ℓ) (s * bigA (pp ℓ) (qq ℓ)) hP hr _ hl hu
  simp only [s, Nat.cast_pow, Nat.cast_ofNat] at hw
  exact hw

/-- Offset three is available from row three on. -/
theorem jj_from_three {ℓ : ℕ} (hℓ : 3 ≤ ℓ) : ℓ ≤ jj ℓ := by
  induction ℓ, hℓ using Nat.le_induction with
  | base => exact Nat.le_log_of_pow_le (by norm_num) (by decide : 3 ^ 3 ≤ PP 3)
  | succ ℓ h ih => exact (Nat.succ_le_succ ih).trans (jj_succ (by omega))

theorem entry_rows : jj 1 = 0 ∧ jj 2 = 1 ∧ jj 3 = 3 :=
  ⟨jj_one, jj_two, (Nat.log_eq_iff (Or.inl (by norm_num : (3 : ℕ) ≠ 0))).2 (by decide)⟩

/-- The cut three places earlier and its integer scale. -/
def cut (ℓ : ℕ) : ℕ := jj ℓ - 3

def scale (ℓ : ℕ) : ℕ := 3 ^ cut ℓ

/-- The reduced numerator is computed *after* choosing the earlier scale. -/
noncomputable def phase (ℓ : ℕ) : ℝ := ((scale ℓ * pp ℓ % qq ℓ : ℕ) : ℝ) / qq ℓ

theorem cut_ge {ℓ N : ℕ} (h : N + 3 ≤ ℓ) : N ≤ cut ℓ := by
  unfold cut
  have := jj_from_three (ℓ := ℓ) (by omega)
  omega

theorem scale_bound {ℓ : ℕ} (hℓ : 3 ≤ ℓ) : 27 * scale ℓ ≤ PP ℓ := by
  have hj := jj_from_three hℓ
  have he : 27 * scale ℓ = tt ℓ := by
    change 3 ^ 3 * 3 ^ (jj ℓ - 3) = 3 ^ jj ℓ
    rw [← pow_add, Nat.add_sub_of_le (by omega)]
  rw [he]
  exact tt_le (by omega)

theorem phase_eq_fract (ℓ : ℕ) : phase ℓ = Int.fract ((scale ℓ : ℝ) * pp ℓ / qq ℓ) := by
  rw [← Nat.cast_mul, Int.fract_div_natCast_eq_div_natCast_mod]
  rfl

/-! ## The signed sine at offset three -/

/-- The integer lift is even after multiplication by two. The perturbation is
the signed scale ratio, with norm sign determined by the actual Pell index. -/
theorem earlier_phase {ℓ : ℕ} (hℓ : 3 ≤ ℓ) :
    let z := (res (pp ℓ) (qq ℓ) (scale ℓ) : ℝ) / PP ℓ
    let e := (-1 : ℝ) ^ ℓ * ((scale ℓ : ℝ) / PP ℓ)
    0 < z ∧ z < 1 ∧ |e| ≤ 1 / 27 ∧
      ∃ k : ℤ, 2 * phase ℓ = (F (√2) (cut ℓ) : ℝ) + (z + e) - 2 * k := by
  have hp := one_le_pp ℓ
  have hq := one_le_qq (ℓ := ℓ) (by omega)
  have hP : (0 : ℝ) < PP ℓ := by exact_mod_cast Nat.mul_pos hp hq
  have hf := earlier_floor (ℓ := ℓ) (i := cut ℓ) (by omega) (Nat.sub_le _ _)
  change ((scale ℓ * bigA (pp ℓ) (qq ℓ) : ℕ) : ℝ) / PP ℓ =
      (F (√2) (cut ℓ) : ℝ) + (res (pp ℓ) (qq ℓ) (scale ℓ) : ℝ) / PP ℓ ∧ _ at hf
  refine ⟨hf.2.1, hf.2.2, ?_, ⌊(scale ℓ : ℝ) * pp ℓ / qq ℓ⌋, ?_⟩
  · rw [abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul,
      abs_of_nonneg (div_nonneg (Nat.cast_nonneg _) hP.le), div_le_iff₀ hP]
    have hs : 27 * (scale ℓ : ℝ) ≤ PP ℓ := by exact_mod_cast scale_bound hℓ
    linarith
  · have he := phase_identity (p := pp ℓ) (q := qq ℓ) (t := scale ℓ) hp hq
    have hprod : PP ℓ = pp ℓ * qq ℓ := rfl
    rw [hprod] at hf ⊢
    rw [eps_pell, hf.1] at he
    rw [phase_eq_fract]
    push_cast at he
    push_cast
    linarith

lemma sin_near_half_turn {u : ℝ} (hl : -(π / 27) ≤ u) (hu : u ≤ π + π / 27) :
    -sin (π / 27) ≤ sin u := by
  have hp := Real.pi_pos
  rw [← Real.sin_neg]
  by_cases h : u ≤ π / 2
  · exact Real.sin_le_sin_of_le_of_le_pi_div_two (by linarith) h hl
  · rw [← Real.sin_pi_sub u]
    exact Real.sin_le_sin_of_le_of_le_pi_div_two (by linarith) (by linarith) (by linarith)

lemma sin_pi_div_27_lt : sin (π / 27) < 1 / 8 := by
  have h := Real.abs_sin_sub_sin_le (π / 27) 0
  rw [Real.sin_zero, sub_zero, sub_zero, abs_of_pos (by positivity : 0 < π / 27)] at h
  linarith [le_abs_self (sin (π / 27)), Real.pi_lt_d2]

/-- The sign on the left comes from the doubled floor, not the Pell norm. -/
theorem signed_sine {ℓ : ℕ} (hℓ : 3 ≤ ℓ) :
    -sin (π / 27) ≤ (-1 : ℝ) ^ F (√2) (cut ℓ) * sin (2 * π * phase ℓ) := by
  let z := (res (pp ℓ) (qq ℓ) (scale ℓ) : ℝ) / PP ℓ
  let e := (-1 : ℝ) ^ ℓ * ((scale ℓ : ℝ) / PP ℓ)
  obtain ⟨hz0, hz1, he, k, hk⟩ := earlier_phase hℓ
  have h₁ : -(1 / 27) ≤ z + e := by linarith [(abs_le.mp he).1]
  have h₂ : z + e ≤ 1 + 1 / 27 := by linarith [(abs_le.mp he).2]
  have hs : -sin (π / 27) ≤ sin (π * (z + e)) := by
    apply sin_near_half_turn
    · linarith [mul_le_mul_of_nonneg_left h₁ Real.pi_pos.le]
    · linarith [mul_le_mul_of_nonneg_left h₂ Real.pi_pos.le]
  rw [← Real.sin_sub_int_mul_pi]
  have ha : 2 * π * phase ℓ - F (√2) (cut ℓ) * π = π * (z + e) - k * (2 * π) := by
    change 2 * phase ℓ = (F (√2) (cut ℓ) : ℝ) + (z + e) - 2 * k at hk
    linear_combination π * hk
  rw [ha, Real.sin_sub_int_mul_two_pi]
  exact hs

/-- Factorization of the quadratic majorant in the signed sine. -/
theorem signed_quadratic_iff {σ : ℝ} (hσ : |σ| = 1) (x : ℝ) :
    7 * σ * sin x + 4 * cos (2 * x) < 3 ↔ σ * sin x < -(1 / 8) := by
  have hu : σ * sin x ≤ 1 := by
    apply (le_abs_self _).trans
    rw [abs_mul, hσ, one_mul]
    exact Real.abs_sin_le_one x
  have hs : σ ^ 2 = 1 := by rw [← sq_abs, hσ, one_pow]
  have he : 7 * σ * sin x + 4 * cos (2 * x) - 3 =
      (1 - σ * sin x) * (8 * (σ * sin x) + 1) := by
    rw [Real.cos_two_mul']
    linarith [Real.sin_sq_add_cos_sq x, congrArg (fun a => a * sin x ^ 2) hs]
  rw [← sub_neg, he]
  constructor
  · intro h
    by_contra! hbad
    exact (mul_nonneg (sub_nonneg.mpr hu) (by linarith : 0 ≤ 8 * (σ * sin x) + 1)).not_gt h
  · intro h
    exact mul_neg_of_pos_of_neg (by linarith) (by linarith)

theorem row_bound {ℓ : ℕ} (hℓ : 3 ≤ ℓ) :
    3 ≤ 7 * (-1 : ℝ) ^ F (√2) (cut ℓ) * sin (2 * π * phase ℓ) +
      4 * cos (2 * (2 * π * phase ℓ)) := by
  have he : |(-1 : ℝ) ^ F (√2) (cut ℓ)| = 1 := by rw [abs_zpow, abs_neg, abs_one, one_zpow]
  rw [← not_lt, signed_quadratic_iff he]
  linarith [signed_sine hℓ, sin_pi_div_27_lt]

/-! ## A1. Separate signed tests on normalized complex moments -/

/-- Normalized exponential sum on the genuine earlier residues. All theorems
using averages as evidence require nonempty row sets. -/
noncomputable def moment (B : Finset ℕ) (h : ℕ) : ℂ :=
  (∑ ℓ ∈ B, Complex.exp (((h : ℝ) * (2 * π * phase ℓ) : ℝ) * Complex.I)) /
    ((B.card : ℝ) : ℂ)

lemma im_one (B : Finset ℕ) :
    (moment B 1).im = (∑ ℓ ∈ B, sin (2 * π * phase ℓ)) / (B.card : ℝ) := by
  simp only [moment, Complex.div_ofReal_im, Complex.im_sum, Complex.exp_ofReal_mul_I_im,
    Nat.cast_one, one_mul]

lemma re_two (B : Finset ℕ) :
    (moment B 2).re = (∑ ℓ ∈ B, cos (2 * (2 * π * phase ℓ))) / (B.card : ℝ) := by
  simp only [moment, Complex.div_ofReal_re, Complex.re_sum, Complex.exp_ofReal_mul_I_re,
    Nat.cast_ofNat]

lemma moment_linear (B : Finset ℕ) (σ : ℝ) :
    7 * σ * (moment B 1).im + 4 * (moment B 2).re =
      (∑ ℓ ∈ B, (7 * σ * sin (2 * π * phase ℓ) + 4 * cos (2 * (2 * π * phase ℓ)))) /
        (B.card : ℝ) := by
  rw [im_one, re_two, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
    ← mul_div_assoc, ← mul_div_assoc, ← add_div]

/-- If all sampled floors have the same sign `σ = (-1)^F`, the corresponding
linear functional of the two moments is at least three. -/
theorem common_sign_bound {B : Finset ℕ} {σ : ℝ} (hb : B.Nonempty)
    (hl : ∀ ℓ ∈ B, 3 ≤ ℓ) (hs : ∀ ℓ ∈ B, (-1 : ℝ) ^ F (√2) (cut ℓ) = σ) :
    3 ≤ 7 * σ * (moment B 1).im + 4 * (moment B 2).re := by
  have hcard : (0 : ℝ) < B.card := by exact_mod_cast Finset.card_pos.mpr hb
  have h (ℓ : ℕ) (hℓ : ℓ ∈ B) :
      3 ≤ 7 * σ * sin (2 * π * phase ℓ) + 4 * cos (2 * (2 * π * phase ℓ)) := by
    rw [← hs ℓ hℓ]
    exact row_bound (hl ℓ hℓ)
  have hav := Finset.sum_le_sum h
  rw [Finset.sum_const, nsmul_eq_mul] at hav
  rw [moment_linear, le_div_iff₀ hcard]
  exact (mul_comm (3 : ℝ) (B.card : ℝ)).le.trans hav

/-- The plus sign excludes a uniformly even set of doubled floors. -/
theorem odd_of_plus {B : Finset ℕ} (hb : B.Nonempty) (hl : ∀ ℓ ∈ B, 3 ≤ ℓ)
    (h : 7 * (moment B 1).im + 4 * (moment B 2).re < 3) :
    ∃ ℓ ∈ B, F (√2) (cut ℓ) % 2 = 1 := by
  by_contra! hc
  have hs (ℓ : ℕ) (hℓ : ℓ ∈ B) : (-1 : ℝ) ^ F (√2) (cut ℓ) = 1 := by
    have he : Even (F (√2) (cut ℓ)) := Int.even_iff.mpr (by specialize hc ℓ hℓ; omega)
    exact he.neg_one_zpow
  linarith [common_sign_bound hb hl hs]

/-- The minus sign excludes a uniformly odd set of doubled floors. -/
theorem even_of_minus {B : Finset ℕ} (hb : B.Nonempty) (hl : ∀ ℓ ∈ B, 3 ≤ ℓ)
    (h : -7 * (moment B 1).im + 4 * (moment B 2).re < 3) :
    ∃ ℓ ∈ B, F (√2) (cut ℓ) % 2 = 0 := by
  by_contra! hc
  have hs (ℓ : ℕ) (hℓ : ℓ ∈ B) : (-1 : ℝ) ^ F (√2) (cut ℓ) = -1 := by
    have ho : Odd (F (√2) (cut ℓ)) := Int.odd_iff.mpr (by specialize hc ℓ hℓ; omega)
    exact ho.neg_one_zpow
  linarith [common_sign_bound hb hl hs]

/-- A qualifying nonempty interval `[a,b)` above each starting bound.
No growth in its length is assumed. -/
def Late (P : Finset ℕ → Prop) : Prop := ∀ L : ℕ, ∃ a b : ℕ, L ≤ a ∧ a < b ∧ P (Ico a b)

lemma Late.mono {P Q : Finset ℕ → Prop} (h : Late P) (hPQ : ∀ B, P B → Q B) : Late Q := by
  intro L
  obtain ⟨a, b, ha, hb, hp⟩ := h L
  exact ⟨a, b, ha, hb, hPQ _ hp⟩

/-- For the dispatch quantifiers there is no minimum length. A signed test on
arbitrarily late intervals is equivalent to a strict sine test on arbitrarily
late individual rows. This is an equivalence of hypotheses only. -/
theorem late_iff_single {σ : ℝ} (hσ : |σ| = 1) :
    (Late fun B => 7 * σ * (moment B 1).im + 4 * (moment B 2).re < 3) ↔
      ∀ L, ∃ ℓ ≥ L, σ * sin (2 * π * phase ℓ) < -(1 / 8) := by
  constructor <;> intro h L
  · obtain ⟨a, b, ha, hb, hv⟩ := h L
    have hc : (0 : ℝ) < (Ico a b).card := by
      exact_mod_cast Finset.card_pos.mpr (Finset.nonempty_Ico.mpr hb)
    rw [moment_linear, div_lt_iff₀ hc] at hv
    have hconst : 3 * ((Ico a b).card : ℝ) = ∑ _ ∈ Ico a b, (3 : ℝ) := by
      rw [Finset.sum_const, nsmul_eq_mul, mul_comm]
    rw [hconst] at hv
    obtain ⟨ℓ, hℓ, hlt⟩ := Finset.exists_lt_of_sum_lt hv
    exact ⟨ℓ, ha.trans (mem_Ico.mp hℓ).1, (signed_quadratic_iff hσ _).1 hlt⟩
  · obtain ⟨ℓ, hℓ, hs⟩ := h L
    refine ⟨ℓ, ℓ + 1, hℓ, by omega, ?_⟩
    have hset : Ico ℓ (ℓ + 1) = {ℓ} := by
      ext k
      rw [mem_Ico, mem_singleton]
      omega
    dsimp only
    rw [hset, moment_linear, Finset.sum_singleton, Finset.card_singleton, Nat.cast_one, div_one]
    exact (signed_quadratic_iff hσ _).2 hs

lemma late_parity {P : Finset ℕ → Prop} {d : ℤ} (h : Late P)
    (hP : ∀ {B : Finset ℕ}, B.Nonempty → (∀ ℓ ∈ B, 3 ≤ ℓ) →
      P B → ∃ ℓ ∈ B, F (√2) (cut ℓ) % 2 = d) :
    ∀ N, ∃ i ≥ N, F (√2) i % 2 = d := by
  intro N
  obtain ⟨a, b, ha, hb, hp⟩ := h (N + 3)
  have hl (ℓ : ℕ) (hℓ : ℓ ∈ Ico a b) : N + 3 ≤ ℓ := ha.trans (mem_Ico.mp hℓ).1
  obtain ⟨ℓ, hℓ, hd⟩ := hP (Finset.nonempty_Ico.mpr hb)
    (fun ℓ hℓ => by have := hl ℓ hℓ; omega) hp
  exact ⟨cut ℓ, cut_ge (hl ℓ hℓ), hd⟩

/-- A1 with the plus sign alone gives infinitely many 2s in ternary √2. -/
theorem two_of_plus
    (h : Late fun B => 7 * (moment B 1).im + 4 * (moment B 2).re < 3) :
    ∀ N, ∃ i ≥ N, trit (√2) i = 2 :=
  (odd_iff_two irrational_sqrt_two).1 (late_parity h odd_of_plus)

/-- A1 with the minus sign alone gives infinitely many 0s in ternary √2. -/
theorem zero_of_minus
    (h : Late fun B => -7 * (moment B 1).im + 4 * (moment B 2).re < 3) :
    ∀ N, ∃ i ≥ N, trit (√2) i = 0 :=
  (even_iff_zero _).1 (late_parity h even_of_minus)

/-- Two possibly different families suffice for the middle digit of 2√2. -/
theorem middle_of_separate
    (hp : Late fun B => 7 * (moment B 1).im + 4 * (moment B 2).re < 3)
    (hm : Late fun B => -7 * (moment B 1).im + 4 * (moment B 2).re < 3) :
    ∀ N, ∃ i ≥ N, trit (2 * √2) i = 1 :=
  middle_iff_outer.2 ⟨zero_of_minus hm, two_of_plus hp⟩

/-- The common absolute-value test delivers all three recurrence conclusions. -/
theorem recurrence_of_joint
    (h : Late fun B => 7 * |(moment B 1).im| + 4 * (moment B 2).re < 3) :
    (∀ N, ∃ i ≥ N, trit (2 * √2) i = 1) ∧
    (∀ N, ∃ i ≥ N, trit (√2) i = 0) ∧ (∀ N, ∃ i ≥ N, trit (√2) i = 2) := by
  have hp : Late fun B => 7 * (moment B 1).im + 4 * (moment B 2).re < 3 :=
    h.mono fun B hb => by linarith [le_abs_self (moment B 1).im]
  have hm : Late fun B => -7 * (moment B 1).im + 4 * (moment B 2).re < 3 :=
    h.mono fun B hb => by linarith [neg_abs_le (moment B 1).im]
  exact ⟨middle_of_separate hp hm, zero_of_minus hm, two_of_plus hp⟩

/-- The two uniform norm bounds at the stated threshold imply the joint test. -/
theorem recurrence_of_small_moments
    (h : Late fun B => max ‖moment B 1‖ ‖moment B 2‖ < 3 / 11) :
    (∀ N, ∃ i ≥ N, trit (2 * √2) i = 1) ∧
    (∀ N, ∃ i ≥ N, trit (√2) i = 0) ∧ (∀ N, ∃ i ≥ N, trit (√2) i = 2) := by
  apply recurrence_of_joint
  refine h.mono fun B hb => ?_
  obtain ⟨h₁, h₂⟩ := max_lt_iff.mp hb
  linarith [Complex.abs_im_le_norm (moment B 1), Complex.abs_re_le_norm (moment B 2),
    le_abs_self (moment B 2).re]

/-! ## Finite controls on actual initialized rows -/

/-- Row four has phase 1/4. Its plus expression equals the threshold exactly
and its floor is even. Replacing the strict plus test by a non-strict test
would already break the finite implication on a singleton. -/
theorem row_four :
    cut 4 = 1 ∧ phase 4 = 1 / 4 ∧ F (√2) (cut 4) = 8 ∧
    7 * (moment {4} 1).im + 4 * (moment {4} 2).re = 3 ∧
    -7 * (moment {4} 1).im + 4 * (moment {4} 2).re < 3 := by
  have hj : jj 4 = 4 := (Nat.log_eq_iff (Or.inl (by norm_num : (4 : ℕ) ≠ 0))).2 (by decide)
  have hc : cut 4 = 1 := by rw [cut, hj]
  have hp : phase 4 = 1 / 4 := by
    rw [phase, scale, hc, show pp 4 = 17 by rfl, show qq 4 = 12 by rfl]
    norm_num
  have hf : F (√2) (cut 4) = 8 := by
    rw [hc, F, floor_three_pow_mul]
    norm_num
  have ha : 2 * π * phase 4 = π / 2 := by rw [hp]; ring
  refine ⟨hc, hp, hf, ?_, ?_⟩ <;>
    simp only [im_one, re_two, Finset.sum_singleton, Finset.card_singleton, Nat.cast_one, div_one,
      ha, Real.sin_pi_div_two, show 2 * (π / 2) = π by ring, Real.cos_pi] <;>
    norm_num

/-- Row six passes the plus test, but the immediate next digit of √2 is 1.
The digit 2 supplied by the dictionary must lie strictly farther out. -/
theorem row_six :
    cut 6 = 5 ∧ phase 6 = 47 / 70 ∧
    7 * (moment {6} 1).im + 4 * (moment {6} 2).re < 3 ∧
    F (√2) (cut 6) % 2 = 1 ∧ trit (√2) (cut 6) = 1 := by
  have hj : jj 6 = 8 := (Nat.log_eq_iff (Or.inl (by norm_num : (8 : ℕ) ≠ 0))).2 (by decide)
  have hc : cut 6 = 5 := by rw [cut, hj]
  have hp : phase 6 = 47 / 70 := by
    rw [phase, scale, hc, show pp 6 = 99 by rfl, show qq 6 = 70 by rfl]
    norm_num
  have hv : 7 * (moment {6} 1).im + 4 * (moment {6} 2).re < 3 := by
    have hs : sin (2 * π * phase 6) < -(1 / 8) := by
      rw [hp, show 2 * π * (47 / 70) = 12 * π / 35 + π by ring, Real.sin_add_pi]
      have h := Real.sin_le_sin_of_le_of_le_pi_div_two
        (by linarith [Real.pi_pos] : -(π / 2) ≤ π / 6)
        (by linarith [Real.pi_pos] : 12 * π / 35 ≤ π / 2)
        (by linarith [Real.pi_pos])
      rw [Real.sin_pi_div_six] at h
      linarith
    rw [im_one, re_two, Finset.sum_singleton, Finset.sum_singleton, Finset.card_singleton,
      Nat.cast_one, div_one, div_one]
    simpa using (signed_quadratic_iff (σ := 1) (by norm_num) (2 * π * phase 6)).2
      (by simpa using hs)
  obtain ⟨ℓ, hℓ, ho⟩ := odd_of_plus (B := {6}) (by simp) (by simp) hv
  rw [mem_singleton] at hℓ
  subst ℓ
  refine ⟨hc, hp, hv, ho, ?_⟩
  have hf (i : ℕ) : ⌊(3 : ℝ) ^ i * √2⌋ = F (√2) i / 2 := by
    have h := Int.floor_div_natCast ((3 : ℝ) ^ i * (2 * √2)) 2
    rw [Nat.cast_ofNat, Nat.cast_ofNat, show (3 : ℝ) ^ i * (2 * √2) / 2 =
      (3 : ℝ) ^ i * √2 by ring] at h
    exact h
  rw [hc, trit_eq_floor_sub, hf, hf, F, F, floor_three_pow_mul, floor_three_pow_mul]
  norm_num

end NormalityChecker.Phase72Parity
