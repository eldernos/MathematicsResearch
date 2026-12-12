module

public import NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.GlobalArithmeticBounds
import NormalityChecker.LambertDisjunctivity
import all NormalityChecker.BinaryDiscrepancy
import Mathlib.Algebra.Order.Floor.Semifield

/-! # Complementary radix bounds

All digit starts in this module are zero-based. Thus `wordAt b 1 x n` is the
fractional digit at position `n + 1`, in the canonical terminating convention.
-/

@[expose] public section

open Finset Filter
open scoped Topology

namespace NormalityChecker.ComplementaryRadixBounds

open SimpleNormalityKernel

private theorem shift_bounds (b : ℕ) (x : ℝ) (n : ℕ) :
    0 ≤ shift b x n ∧ shift b x n < 1 :=
  ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩

private theorem fract_add_fract (u v : ℝ) :
    Int.fract (Int.fract u + v) = Int.fract (u + v) := by
  rw [show Int.fract u + v = (u + v) - (⌊u⌋ : ℝ) by rw [Int.fract]; ring,
    Int.fract_sub_intCast]

private theorem shift_step (b : ℕ) (x : ℝ) (n : ℕ) :
    shift b x (n + 1) = Int.fract ((b : ℝ) * shift b x n) := by
  unfold shift
  rw [show (b : ℝ) * Int.fract ((b : ℝ) ^ n * x) =
      (b : ℝ) ^ (n + 1) * x - (((b : ℤ) * ⌊(b : ℝ) ^ n * x⌋ : ℤ) : ℝ) by
    rw [Int.fract, pow_succ]
    push_cast
    ring, Int.fract_sub_intCast]

private theorem shift_fixed_translate {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (n : ℕ) (k : ℤ) :
    shift b (x + (k : ℝ) / ((b : ℝ) - 1)) n =
      Int.fract (shift b x n + (k : ℝ) / ((b : ℝ) - 1)) := by
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have h (m : ℕ) : ∃ t : ℤ,
      (b : ℝ) ^ m * ((k : ℝ) / ((b : ℝ) - 1)) = t + (k : ℝ) / ((b : ℝ) - 1) := by
    induction m with
    | zero => exact ⟨0, by simp⟩
    | succ m ih =>
      obtain ⟨t, ht⟩ := ih
      refine ⟨(b : ℤ) * t + k, ?_⟩
      push_cast
      rw [pow_succ, mul_right_comm, ht]
      field_simp
      ring
  obtain ⟨t, ht⟩ := h n
  unfold shift
  rw [fract_add_fract, mul_add, ht, ← add_assoc, add_right_comm, Int.fract_add_intCast]

private theorem digit_zero_iff {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (n : ℕ) :
    wordAt b 1 x n = 0 ↔ shift b x n < 1 / (b : ℝ) := by
  have hb' : (0 : ℝ) < b := by positivity
  simp only [wordAt, pow_one]
  rw [Nat.floor_eq_zero, lt_div_iff₀ hb', mul_comm]

private theorem digit_top_iff {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (n : ℕ) :
    wordAt b 1 x n = b - 1 ↔ 1 - 1 / (b : ℝ) ≤ shift b x n := by
  have hb' : (0 : ℝ) < b := by positivity
  have hb₁ : 1 ≤ b := by omega
  have hn := shift_bounds b x n
  simp only [wordAt, pow_one]
  rw [Nat.floor_eq_iff (mul_nonneg hb'.le hn.1), Nat.cast_sub hb₁, Nat.cast_one]
  have hu : (b : ℝ) * shift b x n < b := by nlinarith
  have he : (1 - 1 / (b : ℝ)) * b = b - 1 := by field_simp
  constructor
  · intro h
    have hh : (1 - 1 / (b : ℝ)) * b ≤ shift b x n * b := by linarith [h.1, mul_comm (b : ℝ) (shift b x n)]
    exact le_of_mul_le_mul_right hh hb'
  · intro h
    have hh := mul_le_mul_of_nonneg_right h hb'.le
    exact ⟨by linarith [mul_comm (b : ℝ) (shift b x n)], by linarith⟩

/-- Number of runs of digit `d` that end at one of the first `N` digits. -/
noncomputable def completedRuns (b d : ℕ) (x : ℝ) (N : ℕ) : ℕ :=
  ((range N).filter (fun n => wordAt b 1 x n = d ∧ wordAt b 1 x (n + 1) ≠ d)).card

private theorem charge_next_or_same {N : ℕ} {P : ℕ → Prop} [DecidablePred P]
    (S Q : ℕ → Prop) [DecidablePred S] [DecidablePred Q]
    (h : ∀ n < N, P n → (Q n ∧ S n) ∨ (Q (n + 1) ∧ ¬ S (n + 1))) :
    ((range N).filter P).card ≤ ((range (N + 1)).filter Q).card := by
  let f (n : ℕ) := if S n ∧ Q n then n else n + 1
  have hf {n : ℕ} (hn : n ∈ (range N).filter P) :
      (f n = n ∧ Q n ∧ S n) ∨ (f n = n + 1 ∧ Q (n + 1) ∧ ¬ S (n + 1)) := by
    rw [mem_filter, mem_range] at hn
    by_cases hc : S n ∧ Q n
    · exact Or.inl ⟨ite_eq_left hc, hc.2, hc.1⟩
    · exact Or.inr ⟨ite_eq_right hc, (h n hn.1 hn.2).resolve_left (fun hh => hc ⟨hh.2, hh.1⟩)⟩
  refine card_le_card_of_injOn f ?_ ?_
  · intro n hn
    have hn' := mem_range.mp (mem_filter.mp hn).1
    rcases hf hn with ⟨h₁, h₂, _⟩ | ⟨h₁, h₂, _⟩ <;>
      exact mem_filter.mpr ⟨mem_range.mpr (by omega), by rw [h₁]; exact h₂⟩
  · intro n hn m hm he
    rcases hf hn with ⟨h₁, _, h₂⟩ | ⟨h₁, _, h₂⟩ <;>
      rcases hf hm with ⟨h₃, _, h₄⟩ | ⟨h₃, _, h₄⟩
    · omega
    · have : n = m + 1 := by omega
      exact (h₄ (this ▸ h₂)).elim
    · have : m = n + 1 := by omega
      exact (h₂ (this ▸ h₄)).elim
    · omega

/-- Each completed top-digit run charges a distinct zero of the positive translate. -/
theorem run_top_le_shifted_zero {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (N : ℕ) :
    completedRuns b (b - 1) x N ≤ wordCount b 1 (x + 1 / ((b : ℝ) - 1)) 0 (N + 1) := by
  change _ ≤ ((range (N + 1)).filter
    (fun n => wordAt b 1 (x + 1 / ((b : ℝ) - 1)) n = 0)).card
  let B : ℝ := b
  let c := 1 / (B - 1)
  let d := c / B
  have hB : 2 ≤ B := by dsimp [B]; exact_mod_cast hb
  have hBp : 0 < B := by linarith
  have hc : 0 < c := by dsimp [c]; exact one_div_pos.mpr (by linarith)
  have hc₁ : c ≤ 1 := by dsimp [c]; rw [div_le_iff₀] <;> linarith
  have hd : 0 < d := div_pos hc hBp
  have hconst : 1 - 1 / B + c = 1 + d := by
    dsimp [d, c]
    field_simp [show B - 1 ≠ 0 by linarith, hBp.ne']
    ring
  have hd₁ : d ≤ 1 / B := div_le_div_of_nonneg_right hc₁ hBp.le
  let v := shift b (x + c)
  refine charge_next_or_same (fun i => d ≤ v i) _ ?_
  intro n _ hn
  let u := shift b x n
  let w := shift b x (n + 1)
  have hu : 1 - 1 / B ≤ u := (digit_top_iff hb x n).mp hn.1
  have hw : w < 1 - 1 / B := not_le.mp (fun h => hn.2 ((digit_top_iff hb x (n + 1)).mpr h))
  have hwu : w = B * u - (B - 1) := by
    dsimp [w]
    rw [shift_step]
    change Int.fract (B * u) = _
    have hmul := mul_le_mul_of_nonneg_left hu hBp.le
    have hmul' := mul_lt_mul_of_pos_left (shift_bounds b x n).2 hBp
    change B * u < B * 1 at hmul'
    rw [mul_one] at hmul'
    have he : B * (1 - 1 / B) = B - 1 := by field_simp
    rw [he] at hmul
    have hi : ((b - 1 : ℕ) : ℝ) = B - 1 := by
      simp [B, Nat.cast_sub (show 1 ≤ b by omega)]
    have hr : Int.fract (B * u) = Int.fract (B * u - (((b - 1 : ℕ) : ℤ) : ℝ)) := by simp
    rw [hr, Int.cast_natCast, hi, Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩]
  have hv (i : ℕ) : v i = Int.fract (shift b x i + c) := by
    simpa [v, c, B] using shift_fixed_translate hb x i 1
  have he : u + c = 1 + (w + c) / B := by
    have ht : (1 - 1 / B) * B = B - 1 := by field_simp
    have hdiv : w / B = u - (1 - 1 / B) :=
      (div_eq_iff hBp.ne').mpr (by linarith [sub_mul u (1 - 1 / B) B, mul_comm B u])
    rw [add_div, hdiv]
    linarith
  by_cases h : w + c < 1
  · have hr : 0 ≤ (w + c) / B := div_nonneg (add_nonneg (shift_bounds b x (n + 1)).1 hc.le) hBp.le
    have hlt : (w + c) / B < 1 / B := div_lt_div_of_pos_right h hBp
    have hone : 1 / B ≤ 1 := (div_le_iff₀ hBp).mpr (by linarith)
    have hvn : v n = (w + c) / B := by
      rw [hv, show shift b x n + c = 1 + (w + c) / B from he]
      simpa using (Int.fract_eq_self.mpr ⟨hr, hlt.trans_le hone⟩)
    exact Or.inl ⟨(digit_zero_iff hb _ _).mpr (show v n < 1 / B by rw [hvn]; exact hlt),
      calc
        d ≤ (w + c) / B := div_le_div_of_nonneg_right
          (by have := (shift_bounds b x (n + 1)).1; linarith) hBp.le
        _ = v n := hvn.symm⟩
  · have hsum : w + c - 1 < d := by linarith
    have hvn : v (n + 1) = w + c - 1 := by
      rw [hv]
      change Int.fract (w + c) = _
      rw [← Int.fract_sub_one (w + c)]
      exact Int.fract_eq_self.mpr ⟨by linarith, hsum.trans_le (hd₁.trans ((div_le_iff₀ hBp).mpr (by linarith)))⟩
    exact Or.inr ⟨(digit_zero_iff hb _ _).mpr
        (show v (n + 1) < 1 / B by rw [hvn]; exact hsum.trans_le hd₁),
      not_le.mpr (show v (n + 1) < d by rw [hvn]; exact hsum)⟩

/-- Each completed zero run charges a distinct top digit of the negative translate. -/
theorem run_zero_le_shifted_top {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (N : ℕ) :
    completedRuns b 0 x N ≤ wordCount b 1 (x - 1 / ((b : ℝ) - 1)) (b - 1) (N + 1) := by
  change _ ≤ ((range (N + 1)).filter
    (fun n => wordAt b 1 (x - 1 / ((b : ℝ) - 1)) n = b - 1)).card
  let B : ℝ := b
  let c := 1 / (B - 1)
  let d := c / B
  have hB : 2 ≤ B := by dsimp [B]; exact_mod_cast hb
  have hBp : 0 < B := by linarith
  have hc : 0 < c := by dsimp [c]; exact one_div_pos.mpr (by linarith)
  have hc₁ : c ≤ 1 := by dsimp [c]; rw [div_le_iff₀] <;> linarith
  have hd₁ : d ≤ 1 / B := div_le_div_of_nonneg_right hc₁ hBp.le
  have hc' : c = 1 / B + d := by
    dsimp [d, c]
    field_simp [show B - 1 ≠ 0 by linarith, hBp.ne']
    ring
  let v := shift b (x - c)
  refine charge_next_or_same (fun i => v i < 1 - d) _ ?_
  intro n _ hn
  let u := shift b x n
  let w := shift b x (n + 1)
  have hu : u < 1 / B := (digit_zero_iff hb x n).mp hn.1
  have hw : 1 / B ≤ w := not_lt.mp (fun h => hn.2 ((digit_zero_iff hb x (n + 1)).mpr h))
  have hw₁ : w < 1 := (shift_bounds b x (n + 1)).2
  have hwu : w = B * u := by
    dsimp [w]
    rw [shift_step]
    change Int.fract (B * u) = _
    exact Int.fract_eq_self.mpr ⟨mul_nonneg hBp.le (shift_bounds b x n).1,
      by simpa [mul_comm B u] using (lt_div_iff₀ hBp).mp hu⟩
  have hv (i : ℕ) : v i = Int.fract (shift b x i - c) := by
    simpa [v, c, B, neg_div, sub_eq_add_neg] using shift_fixed_translate hb x i (-1)
  by_cases h : c ≤ w
  · have hul : d ≤ u := (div_le_iff₀ hBp).mpr (by rwa [mul_comm u B, ← hwu])
    have hur : u - c < -d := by linarith
    have hvn : v n = 1 + u - c := by
      rw [hv]
      change Int.fract (u - c) = _
      rw [show u - c = (1 + u - c) - 1 by ring, Int.fract_sub_one]
      exact Int.fract_eq_self.mpr ⟨by linarith [shift_bounds b x n |>.1], by linarith [show 0 < d from div_pos hc hBp]⟩
    exact Or.inl ⟨(digit_top_iff hb _ _).mpr
      (show 1 - 1 / B ≤ v n by rw [hvn]; linarith), by rw [hvn]; linarith⟩
  · have hvn : v (n + 1) = 1 + w - c := by
      rw [hv]
      change Int.fract (w - c) = _
      rw [show w - c = (1 + w - c) - 1 by ring, Int.fract_sub_one]
      exact Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩
    exact Or.inr ⟨(digit_top_iff hb _ _).mpr
      (show 1 - 1 / B ≤ v (n + 1) by rw [hvn]; linarith),
      not_lt.mpr (show 1 - d ≤ v (n + 1) by rw [hvn]; linarith)⟩

private theorem word_append {b : ℕ} (hb : 0 < b) (x : ℝ) (k L : ℕ) :
    wordAt b (L + 1) x k = b * wordAt b L x k + wordAt b 1 x (k + L) := by
  have hp := LambertDisjunctivity.wordAt_prefix hb x k L 1
  have hs := LambertDisjunctivity.wordAt_suffix hb x k L 1
  rw [pow_one] at hp hs
  rw [hp, hs]
  exact (Nat.mod_add_div (wordAt b (L + 1) x k) b).symm.trans (add_comm _ _)

private noncomputable def binaryCell (M : ℕ) (x : ℝ) (n : ℕ) : ℕ := ⌊(M : ℝ) * shift 2 x n⌋₊

private theorem binaryCell_int {M : ℕ} (hM : 0 < M) (x : ℝ) (n : ℕ) :
    (binaryCell M x n : ℤ) = ⌊(M : ℝ) * (2 ^ n * x)⌋ % M := by
  let u := (2 : ℝ) ^ n * x
  change (⌊(M : ℝ) * Int.fract u⌋₊ : ℤ) = ⌊(M : ℝ) * u⌋ % M
  have h₀ : 0 ≤ (M : ℝ) * Int.fract u := mul_nonneg (by positivity) (Int.fract_nonneg _)
  have h₁ : (M : ℝ) * Int.fract u < M :=
    mul_lt_of_lt_one_right (by positivity) (Int.fract_lt_one _)
  rw [Int.natCast_floor_eq_floor h₀]
  have hlo : 0 ≤ ⌊(M : ℝ) * Int.fract u⌋ := Int.floor_nonneg.mpr h₀
  have hhi : ⌊(M : ℝ) * Int.fract u⌋ < (M : ℤ) := Int.floor_lt.mpr (by simpa using h₁)
  conv_rhs =>
    rw [show (M : ℝ) * u = (M : ℝ) * Int.fract u + (((M : ℤ) * ⌊u⌋ : ℤ) : ℝ) by
      simp only [Int.fract, Int.cast_mul, Int.cast_natCast]; ring, Int.floor_add_intCast]
  rw [Int.add_mul_emod_self_left, Int.emod_eq_of_lt hlo hhi]

private theorem binaryCell_lt {M : ℕ} (hM : 0 < M) (x : ℝ) (n : ℕ) :
    binaryCell M x n < M := by
  have hz := Int.emod_lt_of_pos ⌊(M : ℝ) * ((2 : ℝ) ^ n * x)⌋
    (show (0 : ℤ) < M by exact_mod_cast hM)
  rw [← binaryCell_int hM] at hz
  exact_mod_cast hz

private theorem binaryCell_translate {d t : ℕ} (hd : 0 < d) (ht : 0 < t)
    (x : ℝ) (n k : ℕ) :
    binaryCell (d * t) (x + (k : ℝ) / d) n =
      (binaryCell (d * t) x n + t * (2 ^ n * k % d)) % (d * t) := by
  have hd' : (d : ℝ) ≠ 0 := by positivity
  have he : ((d * t : ℕ) : ℝ) * ((2 : ℝ) ^ n * (x + (k : ℝ) / d)) =
      ((d * t : ℕ) : ℝ) * ((2 : ℝ) ^ n * x) + (((t * (2 ^ n * k) : ℕ) : ℤ) : ℝ) := by
    push_cast
    field_simp
  apply Int.natCast_inj.mp
  simp only [Int.natCast_mod, Int.natCast_add, Int.natCast_mul,
    binaryCell_int (Nat.mul_pos hd ht), he, Int.floor_add_intCast]
  set A : ℤ := ⌊((d * t : ℕ) : ℝ) * ((2 : ℝ) ^ n * x)⌋
  set r : ℤ := ((2 ^ n * k : ℕ) : ℤ)
  change (A + (t : ℤ) * r) % ((d : ℤ) * t) =
    (A % ((d : ℤ) * t) + (t : ℤ) * (r % d)) % ((d : ℤ) * t)
  rw [Int.emod_add_emod]
  have hm := (Int.mod_modEq r d).mul_left' (c := (t : ℤ))
  rw [mul_comm (t : ℤ) (d : ℤ)] at hm
  exact (Int.ModEq.rfl.add hm.symm : A + (t : ℤ) * r ≡ A + (t : ℤ) * (r % d) [ZMOD (d : ℤ) * t])

private theorem fifthCell_check : ∀ (j : Fin 80) (r : Fin 5), 0 < r.val →
    (j.val / 5 = 0 ∨ j.val / 5 = 15) →
    ((j.val + 16 * r.val) % 80) / 10 ≠ 0 ∧ ((j.val + 16 * r.val) % 80) / 10 ≠ 7 := by
  decide

private theorem fifth_forces_mixed (x : ℝ) (k n : ℕ) (hk : 0 < k) (hk' : k < 5)
    (h : wordAt 2 3 (x + (k : ℝ) / 5) n = 0 ∨ wordAt 2 3 (x + (k : ℝ) / 5) n = 7) :
    ∀ d < 2, ∃ j < 4, wordAt 2 1 x (n + j) = d := by
  have h4 : wordAt 2 4 x n = binaryCell 80 x n / 5 := by
    unfold wordAt binaryCell
    rw [← Nat.floor_div_natCast]
    norm_num
    ring_nf
  have h3 (y : ℝ) : wordAt 2 3 y n = binaryCell 80 y n / 10 := by
    unfold wordAt binaryCell
    rw [← Nat.floor_div_natCast]
    norm_num
    ring_nf
  have htranslate : binaryCell 80 (x + (k : ℝ) / 5) n =
      (binaryCell 80 x n + 16 * (2 ^ n * k % 5)) % 80 :=
    binaryCell_translate (d := 5) (t := 16) (by decide) (by decide) x n k
  rw [h3, htranslate] at h
  let r := 2 ^ n * k % 5
  have hr : 0 < r := by
    by_contra! hh
    have hd : 5 ∣ 2 ^ n * k := Nat.dvd_of_mod_eq_zero (Nat.eq_zero_of_le_zero hh)
    rcases (show Nat.Prime 5 by decide).dvd_mul.mp hd with hh' | hh'
    · exact (by decide : ¬ 5 ∣ 2) ((show Nat.Prime 5 by decide).dvd_of_dvd_pow hh')
    · exact (not_le.mpr hk') (Nat.le_of_dvd hk hh')
  have hsrc : ¬ (wordAt 2 4 x n = 0 ∨ wordAt 2 4 x n = 15) := by
    rw [h4]
    intro hs
    have hg := fifthCell_check ⟨_, binaryCell_lt (by decide) x n⟩
      ⟨r, Nat.mod_lt _ (by decide)⟩ hr hs
    rcases h with h | h
    · exact hg.1 h
    · exact hg.2 h
  intro d hd
  by_contra! hm
  have hbit (j : ℕ) (hj : j < 4) : wordAt 2 1 x (n + j) = 1 - d := by
    have hlt := wordAt_lt (by decide : 1 ≤ 2) 1 x (n + j)
    have hh := hm j hj
    norm_num at hlt
    omega
  have h0 := hbit 0 (by decide)
  have h1 := hbit 1 (by decide)
  have h2 := hbit 2 (by decide)
  have h3' := hbit 3 (by decide)
  rw [Nat.add_zero] at h0
  have he1 := word_append (by decide : 0 < 2) x n 1
  have he2 := word_append (by decide : 0 < 2) x n 2
  have he3 := word_append (by decide : 0 < 2) x n 3
  change wordAt 2 2 x n = 2 * wordAt 2 1 x n + wordAt 2 1 x (n + 1) at he1
  change wordAt 2 3 x n = 2 * wordAt 2 2 x n + wordAt 2 1 x (n + 2) at he2
  change wordAt 2 4 x n = 2 * wordAt 2 3 x n + wordAt 2 1 x (n + 3) at he3
  exact hsrc (by omega)

private theorem card_charge_four {P Q : ℕ → Prop} [DecidablePred P] [DecidablePred Q]
    (N : ℕ) (h : ∀ n, P n → ∃ j < 4, Q (n + j)) :
    ((range N).filter P).card ≤ 4 * ((range (N + 3)).filter Q).card := by
  let T := (range (N + 3)).filter Q
  have hs : (range N).filter P ⊆ (range 4).biUnion (fun j => T.image (fun t => t - j)) := by
    intro n hn
    obtain ⟨hn', hp⟩ := mem_filter.mp hn
    obtain ⟨j, hj, hQ⟩ := h n hp
    have hnN := mem_range.mp hn'
    exact mem_biUnion.mpr ⟨j, mem_range.mpr hj,
      mem_image.mpr ⟨n + j, mem_filter.mpr ⟨mem_range.mpr (by omega), hQ⟩, by omega⟩⟩
  exact (card_le_card hs).trans (card_biUnion_le.trans (by
    simpa using (sum_le_sum (s := range 4) (fun _ _ =>
      (card_image_le : (T.image _).card ≤ T.card)))))

/-- Every constant three-bit word in a nonzero fifth translate charges both source digits. -/
theorem binary_order3_exclusion_fifth (x : ℝ) (N k : ℕ) (hk : 0 < k) (hk' : k < 5) :
    wordCount 2 3 (x + (k : ℝ) / 5) 0 N + wordCount 2 3 (x + (k : ℝ) / 5) 7 N ≤
      4 * min (wordCount 2 1 x 0 (N + 3)) (wordCount 2 1 x 1 (N + 3)) := by
  let y := x + (k : ℝ) / 5
  have he : wordCount 2 3 y 0 N + wordCount 2 3 y 7 N =
      ((range N).filter (fun n => wordAt 2 3 y n = 0 ∨ wordAt 2 3 y n = 7)).card := by
    change #((range N).filter fun n => wordAt 2 3 y n = 0) +
      #((range N).filter fun n => wordAt 2 3 y n = 7) = _
    rw [filter_or, card_union_of_disjoint]
    rw [disjoint_left]
    intro n h₀ h₇
    have h₀' := (mem_filter.mp h₀).2
    have h₇' := (mem_filter.mp h₇).2
    omega
  change wordCount 2 3 y 0 N + wordCount 2 3 y 7 N ≤ _
  rw [he, ← Nat.mul_min_mul_left]
  exact le_min
    (card_charge_four N (fun n h => fifth_forces_mixed x k n hk hk' h 0 (by decide)))
    (card_charge_four N (fun n h => fifth_forces_mixed x k n hk hk' h 1 (by decide)))

private def cellSignal (j : ℕ) : ℤ := if j < 3 then 1 else -1

private def contrastSign (s i : ℕ) : ℤ := if s / 2 ^ i % 2 = 0 then 1 else -1

private def tripleWeight (s j p : ℕ) : ℤ :=
  contrastSign s 0 * cellSignal j +
  contrastSign s 1 * cellSignal ((j + 2 * (p + 1)) % 6) +
  contrastSign s 2 * cellSignal ((j + 4 * (p + 1)) % 6)

private def triplePotentialStates (s : ℕ) : List ℕ :=
  match s with
  | 1 => [0, 1, 2, 3, 6, 7, 8, 9]
  | 2 => [0, 1, 4, 5, 8, 9, 10, 11]
  | 3 => [0, 1, 4, 5, 6, 7, 8, 9]
  | 4 => [2, 3, 4, 5, 6, 7, 10, 11]
  | 5 => [0, 1, 2, 3, 6, 7, 10, 11]
  | 6 => [2, 3, 4, 5, 8, 9, 10, 11]
  | _ => []

private def triplePotential (s j p : ℕ) : ℤ :=
  if 6 * p + j ∈ triplePotentialStates s then 2 else 0

private theorem triple_edges : ∀ (s : Fin 8) (j : Fin 6) (p e : Fin 2),
    tripleWeight s j p ≤
      1 + triplePotential s ((2 * j.val + e.val) % 6) (1 - p.val) - triplePotential s j p := by
  decide

private theorem binaryCell_step_six (x : ℝ) (n : ℕ) :
    ∃ e : Fin 2, binaryCell 6 x (n + 1) = (2 * binaryCell 6 x n + e.val) % 6 := by
  let t := 6 * ((2 : ℝ) ^ n * x)
  obtain ⟨c, hc, he⟩ := ClassicalDigitObstructions.floor_add_carry t t
  have ht : 6 * ((2 : ℝ) ^ (n + 1) * x) = t + t := by dsimp [t]; rw [pow_succ]; ring
  have hz : (binaryCell 6 x (n + 1) : ℤ) = (2 * (binaryCell 6 x n : ℤ) + c) % 6 := by
    rw [binaryCell_int (by decide), binaryCell_int (by decide)]
    norm_num only [Nat.cast_ofNat]
    rw [ht, he]
    change (⌊t⌋ + ⌊t⌋ + c) % 6 = (2 * (⌊t⌋ % 6) + c) % 6
    omega
  rcases hc with rfl | rfl
  · exact ⟨0, by exact_mod_cast hz⟩
  · exact ⟨1, by exact_mod_cast hz⟩

private noncomputable def binarySignal (x : ℝ) (n : ℕ) : ℤ :=
  if wordAt 2 1 x n = 0 then 1 else -1

private noncomputable def binarySignalSum (x : ℝ) (N : ℕ) : ℤ :=
  ∑ n ∈ range N, binarySignal x n

/-- The average of `(-1)^d` over the first `N` binary digits `d`. -/
noncomputable def binaryA1 (x : ℝ) (N : ℕ) : ℝ :=
  ((∑ n ∈ range N, if wordAt 2 1 x n = 0 then (1 : ℤ) else -1 : ℤ) : ℝ) / (N : ℝ)

private theorem binarySignal_eq_cell (x : ℝ) (n : ℕ) :
    binarySignal x n = cellSignal (binaryCell 6 x n) := by
  have h : wordAt 2 1 x n = binaryCell 6 x n / 3 := by
    unfold wordAt binaryCell
    rw [← Nat.floor_div_natCast]
    norm_num
    ring_nf
  rw [binarySignal, h, cellSignal]
  split_ifs <;> omega

private theorem binaryCell_translate_third (x : ℝ) (n k : ℕ) (hk : k ≤ 2) :
    binaryCell 6 (x + (k : ℝ) / 3) n =
      (binaryCell 6 x n + 2 * (n % 2 + 1) * k) % 6 := by
  have he : binaryCell 6 (x + (k : ℝ) / 3) n =
      (binaryCell 6 x n + 2 * (2 ^ n * k % 3)) % 6 :=
    binaryCell_translate (d := 3) (t := 2) (by decide) (by decide) x n k
  rw [he, Nat.mul_mod, ClassicalDigitObstructions.pairPow_mod]
  have hp : n % 2 ≤ 1 := by omega
  interval_cases k <;> interval_cases (n % 2) <;> norm_num
  omega

private theorem triple_telescope (x : ℝ) (s : Fin 8) (N : ℕ) :
    (∑ n ∈ range N, tripleWeight s (binaryCell 6 x n) (n % 2)) ≤
      (N : ℤ) + triplePotential s (binaryCell 6 x N) (N % 2) -
        triplePotential s (binaryCell 6 x 0) (0 % 2) := by
  induction N with
  | zero => simp
  | succ N ih =>
    obtain ⟨e, he⟩ := binaryCell_step_six x N
    have hp : (N + 1) % 2 = 1 - N % 2 := by omega
    have h := triple_edges s ⟨_, binaryCell_lt (by decide) x N⟩ ⟨N % 2, by omega⟩ e
    have h' : tripleWeight s (binaryCell 6 x N) (N % 2) ≤
        1 + triplePotential s (binaryCell 6 x (N + 1)) ((N + 1) % 2) -
          triplePotential s (binaryCell 6 x N) (N % 2) := by
      rw [he, hp]
      exact h
    rw [sum_range_succ, Nat.cast_succ]
    linarith

private theorem triple_signed_sum (x : ℝ) (s : Fin 8) (N : ℕ) :
    contrastSign s 0 * binarySignalSum x N +
      contrastSign s 1 * binarySignalSum (x + 1 / 3) N +
      contrastSign s 2 * binarySignalSum (x + 2 / 3) N ≤ (N : ℤ) + 2 := by
  have h := triple_telescope x s N
  have hv (n : ℕ) := show triplePotential s (binaryCell 6 x n) (n % 2) = 0 ∨
    triplePotential s (binaryCell 6 x n) (n % 2) = 2 by unfold triplePotential; split_ifs <;> simp
  have he (n : ℕ) : tripleWeight s (binaryCell 6 x n) (n % 2) =
    contrastSign s 0 * binarySignal x n +
      contrastSign s 1 * binarySignal (x + 1 / 3) n +
      contrastSign s 2 * binarySignal (x + 2 / 3) n := by
    rw [binarySignal_eq_cell, binarySignal_eq_cell, binarySignal_eq_cell,
      show (1 : ℝ) = ((1 : ℕ) : ℝ) by norm_num,
      show (2 : ℝ) = ((2 : ℕ) : ℝ) by norm_num,
      binaryCell_translate_third x n 1 (by decide),
      binaryCell_translate_third x n 2 (by decide)]
    unfold tripleWeight
    simp only [mul_one]
    rw [show 2 * (n % 2 + 1) * 2 = 4 * (n % 2 + 1) by ring]
  simp_rw [he, sum_add_distrib, ← mul_sum] at h
  change _ * binarySignalSum x N + _ * binarySignalSum (x + 1 / 3) N +
    _ * binarySignalSum (x + 2 / 3) N ≤ _ at h
  rcases hv N with hp | hp <;> rcases hv 0 with h0 | h0 <;> omega

private theorem choose_triple_sign (a b c : ℤ) :
    ∃ s : Fin 8, contrastSign s 0 * a + contrastSign s 1 * b + contrastSign s 2 * c =
      |a| + |b| + |c| := by
  by_cases ha : 0 ≤ a <;> by_cases hb : 0 ≤ b <;> by_cases hc : 0 ≤ c
  · exact ⟨0, by simp [contrastSign, abs_of_nonneg, ha, hb, hc]⟩
  · exact ⟨4, by simp [contrastSign, abs_of_nonneg, abs_of_neg, ha, hb, lt_of_not_ge hc]⟩
  · exact ⟨2, by simp [contrastSign, abs_of_nonneg, abs_of_neg, ha, lt_of_not_ge hb, hc]⟩
  · exact ⟨6, by simp [contrastSign, abs_of_nonneg, abs_of_neg, ha, lt_of_not_ge hb, lt_of_not_ge hc]⟩
  · exact ⟨1, by simp [contrastSign, abs_of_nonneg, abs_of_neg, lt_of_not_ge ha, hb, hc]⟩
  · exact ⟨5, by simp [contrastSign, abs_of_nonneg, abs_of_neg, lt_of_not_ge ha, hb, lt_of_not_ge hc]⟩
  · exact ⟨3, by simp [contrastSign, abs_of_nonneg, abs_of_neg, lt_of_not_ge ha, lt_of_not_ge hb, hc]⟩
  · exact ⟨7, by simp [contrastSign, abs_of_neg, lt_of_not_ge ha, lt_of_not_ge hb, lt_of_not_ge hc]⟩

/-- The absolute single-bit contrasts of the three third translates have total at most `1 + 2/N`. -/
theorem binary_triple_A1_coboundary (x : ℝ) (N : ℕ) (hN : 0 < N) :
    |binaryA1 x N| + |binaryA1 (x + 1 / 3) N| + |binaryA1 (x + 2 / 3) N| ≤
      1 + 2 / (N : ℝ) := by
  obtain ⟨s, hs⟩ := choose_triple_sign
    (binarySignalSum x N) (binarySignalSum (x + 1 / 3) N) (binarySignalSum (x + 2 / 3) N)
  have ht := triple_signed_sum x s N
  rw [hs] at ht
  have hR : (|(binarySignalSum x N : ℝ)| + |(binarySignalSum (x + 1 / 3) N : ℝ)| +
      |(binarySignalSum (x + 2 / 3) N : ℝ)|) ≤ (N : ℝ) + 2 := by exact_mod_cast ht
  have hP : (0 : ℝ) < N := by positivity
  change |(binarySignalSum x N : ℝ) / N| + |(binarySignalSum (x + 1 / 3) N : ℝ) / N| +
    |(binarySignalSum (x + 2 / 3) N : ℝ) / N| ≤ _
  simp only [abs_div, abs_of_pos hP, ← add_div]
  conv_rhs => rw [show (1 : ℝ) = (N : ℝ) / N from (div_self hP.ne').symm, ← add_div]
  exact div_le_div_of_nonneg_right hR hP.le

section Pade

open GlobalArithmeticBounds ClassicalDigitObstructions

local notation "D" => padeDenominator

private theorem pade_mod_eight (k : ℕ) : D k % 8 = if k % 4 < 2 then 1 else 7 := by
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    rcases k with _ | _ | k
    · decide
    · decide
    rw [padeDenominator, Nat.add_mod, Nat.mul_mod,
      ih (k + 1) (by omega), ih k (by omega)]
    have hk : k % 4 ≤ 3 := by omega
    have h₁ : (k + 1) % 4 = (k % 4 + 1) % 4 := by omega
    have h₂ : (k + 1 + 1) % 4 = (k % 4 + 2) % 4 := by omega
    have h₃ : (4 * (k + 1) + 2) % 8 = (4 * (k % 4 + 1) + 2) % 8 := by omega
    rw [h₁, h₂, h₃]
    interval_cases (k % 4) <;> decide

private theorem emultiplicity_natCast_int (p x : ℕ) :
    emultiplicity (p : ℤ) (x : ℤ) = emultiplicity p x := by
  apply ENat.eq_of_forall_natCast_le_iff
  intro n
  rw [← pow_dvd_iff_le_emultiplicity, ← pow_dvd_iff_le_emultiplicity, ← Int.natCast_pow, Int.ofNat_dvd]

private theorem emultiplicity_two_natCast (x : ℕ) :
    emultiplicity (2 : ℤ) (x : ℤ) = emultiplicity (2 : ℕ) x :=
  emultiplicity_natCast_int 2 x

private theorem emultiplicity_nat_two (x : ℕ) (hx : 0 < x) :
    emultiplicity 2 x = (multiplicity 2 x : ℕ) :=
  (Nat.finiteMultiplicity_iff.mpr ⟨by decide, hx⟩).emultiplicity_eq_multiplicity

private theorem valuation_exact_two_of_factor (a z : ℤ) (s : ℕ)
    (h : a = 2 ^ s * z) (hz : z % 2 = 1) : emultiplicity (2 : ℤ) a = s := by
  rw [h, emultiplicity_mul Int.prime_two, emultiplicity_pow_self (by decide) Int.prime_two.not_isUnit]
  have hv : emultiplicity (2 : ℤ) z = (0 : ℕ) := emultiplicity_eq_coe.mpr
    ⟨by simp, by intro hd; norm_num at hd; omega⟩
  rw [hv]
  simp

private theorem factor_of_exact_two {a : ℤ} {s : ℕ} (h : emultiplicity (2 : ℤ) a = s) :
    ∃ z : ℤ, a = 2 ^ s * z ∧ z % 2 = 1 := by
  obtain ⟨⟨z, hz⟩, hnd⟩ := emultiplicity_eq_coe.mp h
  refine ⟨z, hz, ?_⟩
  by_contra! hc
  have he : z = 2 * (z / 2) := by omega
  apply hnd
  use z / 2
  rw [hz, pow_succ]
  conv_lhs => rw [he]
  ring

private def padeCross (h j : ℕ) : ℤ :=
  (D (j + h + 1) : ℤ) * D j - (D (j + 1) : ℤ) * D (j + h)

private theorem padeCross_step (h j : ℕ) :
    padeCross h (j + 1) =
      4 * (h : ℤ) * ((D (j + h + 1) : ℤ) * D (j + 1)) - padeCross h j := by
  unfold padeCross
  rw [show j + 1 + h + 1 = (j + h) + 2 by omega,
    show j + 1 + h = j + h + 1 by omega]
  rw [padeDenominator, padeDenominator]
  push_cast
  ring

private theorem padeCross_seed {h : ℕ} (hh : 0 < h) (he : h % 2 = 0) :
    emultiplicity (2 : ℤ) (padeCross h 0) =
      (3 + multiplicity 2 h + multiplicity 2 (h + 2) : ℕ) := by
  have hm := ClassicalDigitObstructions.padeDenominator_mono (Nat.le_succ h)
  obtain ⟨a, ha⟩ := padeDenominator_odd (h + 1)
  obtain ⟨b, hb⟩ := padeDenominator_odd h
  have hs : padeCross h 0 = (2 : ℤ) * eulerEvenDenominator h := by
    rw [eulerEvenDenominator, ite_eq_right (by omega : h % 2 ≠ 1)]
    change D h ≤ D (h + 1) at hm
    have heq : D (h + 1) = D h + 2 * ((D (h + 1) - D h) / 2) := by omega
    have heq' : (D (h + 1) : ℤ) = (D h : ℤ) + 2 * ((D (h + 1) - D h) / 2 : ℕ) := by
      exact_mod_cast heq
    simpa [padeCross, padeDenominator] using (sub_eq_iff_eq_add.mpr (heq'.trans (add_comm _ _)))
  have hv := eulerEvenDenominator_valuation_even hh he
  have hD : 0 < eulerEvenDenominator h := by
    rw [eulerEvenDenominator, ite_eq_right (by omega : h % 2 ≠ 1)]
    obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hh.ne'
    have hlt := ClassicalDigitObstructions.padeDenominator_strict j
    change D (j + 1) < D (j + 2) at hlt
    change 0 < (D (j + 2) - D (j + 1)) / 2
    change D (j + 2) = 2 * a + 1 at ha
    change D (j + 1) = 2 * b + 1 at hb
    omega
  have hmul : multiplicity 2 (h * (h + 2)) = multiplicity 2 h + multiplicity 2 (h + 2) := by
    have hm' := emultiplicity_mul (Nat.prime_iff.mp Nat.prime_two) (a := h) (b := h + 2)
    rw [emultiplicity_nat_two _ (by positivity), emultiplicity_nat_two _ hh,
      emultiplicity_nat_two _ (by omega)] at hm'
    exact_mod_cast hm'
  rw [hs, emultiplicity_mul Int.prime_two, emultiplicity_two_natCast,
    emultiplicity_nat_two _ hD, hv, hmul]
  have htwo : emultiplicity (2 : ℤ) 2 = (1 : ℕ) := by
    simpa using emultiplicity_pow_self (p := (2 : ℤ)) (by decide) Int.prime_two.not_isUnit 1
  rw [htwo]
  norm_cast
  omega

private theorem two_multiplicity_pos_of_even {h : ℕ} (hh : 0 < h) (he : h % 2 = 0) :
    0 < multiplicity 2 h := by
  have hd : 2 ^ 1 ∣ h := by norm_num; omega
  have hv := pow_dvd_iff_le_emultiplicity.mp hd
  rw [emultiplicity_nat_two _ hh] at hv
  exact_mod_cast hv

private theorem padeCross_even_factor {h : ℕ} (hh : 0 < h) (he : h % 2 = 0) (j : ℕ) :
    ∃ z : ℤ, padeCross h j = 2 ^ (2 + multiplicity 2 h) * z ∧ z % 2 = j % 2 := by
  let s := multiplicity 2 h
  have hv : emultiplicity (2 : ℤ) (h : ℤ) = s := by
    rw [emultiplicity_two_natCast, emultiplicity_nat_two _ hh]
  obtain ⟨u, hu, huo⟩ := factor_of_exact_two hv
  have hf : 4 * (h : ℤ) = 2 ^ (2 + s) * u := by rw [hu, pow_add]; norm_num; ring
  induction j with
  | zero =>
    obtain ⟨z, hz, _⟩ := factor_of_exact_two (padeCross_seed hh he)
    have hs : 3 + s + multiplicity 2 (h + 2) =
        (2 + s) + (1 + multiplicity 2 (h + 2)) := by omega
    refine ⟨2 ^ (1 + multiplicity 2 (h + 2)) * z, ?_, ?_⟩
    · change padeCross h 0 = 2 ^ (2 + s) * _
      rw [hz, hs, pow_add]
      ring
    · rw [pow_add, pow_one, mul_assoc]
      simp
  | succ j ih =>
    obtain ⟨z, hz, hzo⟩ := ih
    let w : ℤ := u * (D (j + h + 1) * (D (j + 1) : ℤ)) - z
    refine ⟨w, ?_, ?_⟩
    · change padeCross h (j + 1) = 2 ^ (2 + s) * w
      rw [padeCross_step, hf, hz]
      dsimp [w, s]
      ring
    · obtain ⟨a, ha⟩ := padeDenominator_odd (j + h + 1)
      obtain ⟨b, hb⟩ := padeDenominator_odd (j + 1)
      have ha' : ((D (j + h + 1) : ℕ) : ℤ) % 2 = 1 := by omega
      have hb' : ((D (j + 1) : ℕ) : ℤ) % 2 = 1 := by omega
      dsimp [w]
      rw [Int.sub_emod, Int.mul_emod, Int.mul_emod (a := (D (j + h + 1) : ℤ)),
        ha', hb', huo, hzo]
      omega

private theorem pade_ratio_distance_two_even_of_lt {k t : ℕ} (ht : 0 < t) (hk : t < k)
    (he : k % 2 = 0) (ht' : t % 2 = 0) :
    emultiplicity (2 : ℤ)
      ((D k : ℤ) * D (t - 1) - (D t : ℤ) * D (k - 1)) =
      2 + emultiplicity (2 : ℤ) ((k : ℤ) - t) := by
  let h := k - t
  let j := t - 1
  have hpos : 0 < h := by dsimp [h]; omega
  have hpar : h % 2 = 0 := by dsimp [h]; omega
  obtain ⟨z, hz, hzo⟩ := padeCross_even_factor hpos hpar j
  have hje : z % 2 = 1 := by dsimp [j] at hzo; omega
  have hval := valuation_exact_two_of_factor _ z _ hz hje
  have heq : padeCross h j = (D k : ℤ) * D (t - 1) - (D t : ℤ) * D (k - 1) := by
    unfold padeCross
    have h₀ : j + 1 = t := by dsimp [j]; omega
    have h₁ : j + h = k - 1 := by dsimp [j, h]; omega
    have h₂ : j + h + 1 = k := by dsimp [j, h]; omega
    rw [h₂, h₀, h₁]
  have hd : ((k : ℤ) - t) = (h : ℤ) := by dsimp [h]; omega
  rw [← heq, hval, hd, emultiplicity_two_natCast, emultiplicity_nat_two _ hpos]
  simp

private theorem pade_mod_eight_int (k : ℕ) :
    (D k : ℤ) % 8 = if k % 4 < 2 then 1 else 7 := by
  have hv := congrArg (fun n : ℕ => (n : ℤ)) (pade_mod_eight k)
  rw [Int.natCast_mod] at hv
  split_ifs at hv ⊢ <;> exact hv

private theorem pade_product_mod_eight {h : ℕ} (hh : h % 4 = 0) (j : ℕ) :
    ((D (j + h) : ℤ) * D j) % 8 = 1 := by
  rw [Int.mul_emod, pade_mod_eight_int, pade_mod_eight_int, show (j + h) % 4 = j % 4 by omega]
  split_ifs <;> decide

private theorem two_multiplicity_h_add_two {h : ℕ} (he : h % 4 = 0) :
    multiplicity 2 (h + 2) = 1 := by
  have h : emultiplicity 2 (h + 2) = (1 : ℕ) := emultiplicity_eq_coe.mpr
    ⟨by norm_num; omega, by norm_num; omega⟩
  simp [multiplicity, h]

private theorem padeCross_odd_factor {h : ℕ} (hh : 0 < h) (he : h % 4 = 0) (j : ℕ) :
    ∃ z : ℤ, padeCross h (2 * j) = 2 ^ (2 + multiplicity 2 h) * z ∧ z % 8 = 4 := by
  let s := multiplicity 2 h
  have hv : emultiplicity (2 : ℤ) (h : ℤ) = s := by
    rw [emultiplicity_two_natCast, emultiplicity_nat_two _ hh]
  obtain ⟨u, hu, _⟩ := factor_of_exact_two hv
  have hf : 4 * (h : ℤ) = 2 ^ (2 + s) * u := by rw [hu, pow_add]; norm_num; ring
  induction j with
  | zero =>
    have hs := padeCross_seed hh (show h % 2 = 0 by omega)
    rw [two_multiplicity_h_add_two he, show 3 + s + 1 = (2 + s) + 2 by omega] at hs
    obtain ⟨z, hz, ho⟩ := factor_of_exact_two hs
    refine ⟨4 * z, ?_, by omega⟩
    · change padeCross h 0 = 2 ^ (2 + s) * _
      rw [hz, pow_add]
      norm_num
      ring
  | succ j ih =>
    obtain ⟨z, hz, hzo⟩ := ih
    let P (i : ℕ) := (D (i + h) : ℤ) * D i
    have hstep (i : ℕ) : padeCross h (i + 1) = 4 * (h : ℤ) * P (i + 1) - padeCross h i := by
      rw [padeCross_step]
      simp only [P, show i + 1 + h = i + h + 1 by omega]
    let delta := P (2 * j + 1 + 1) - P (2 * j + 1)
    have hd : delta % 8 = 0 := by
      dsimp [delta, P]
      rw [Int.sub_emod, pade_product_mod_eight he, pade_product_mod_eight he]
      decide
    refine ⟨u * delta + z, ?_, ?_⟩
    · rw [show 2 * (j + 1) = 2 * j + 1 + 1 by omega,
        hstep (2 * j + 1), hstep (2 * j), hf, hz]
      dsimp [delta, s]
      ring
    · rw [Int.add_emod, Int.mul_emod _ delta, hd, mul_zero, hzo]
      decide

private theorem pade_ratio_distance_two_odd_of_lt {k t : ℕ} (hk : t < k) (ht : t % 2 = 1)
    (hc : k % 4 = t % 4) :
    emultiplicity (2 : ℤ)
      ((D k : ℤ) * D (t - 1) - (D t : ℤ) * D (k - 1)) =
      4 + emultiplicity (2 : ℤ) ((k : ℤ) - t) := by
  let h := k - t
  let j := (t - 1) / 2
  have hh : 0 < h := by dsimp [h]; omega
  obtain ⟨z, hz, hzo⟩ := padeCross_odd_factor hh (by dsimp [h]; omega) j
  have heq : padeCross h (2 * j) = (D k : ℤ) * D (t - 1) - (D t : ℤ) * D (k - 1) := by
    unfold padeCross
    have h₀ : 2 * j = t - 1 := by dsimp [j]; omega
    rw [h₀, show t - 1 + h + 1 = k by dsimp [h]; omega,
      show t - 1 + 1 = t by omega, show t - 1 + h = k - 1 by dsimp [h]; omega]
  have hfact : padeCross h (2 * j) = 2 ^ (4 + multiplicity 2 h) * (z / 4) := by
    rw [hz, show 4 + multiplicity 2 h = (2 + multiplicity 2 h) + 2 by omega, pow_add]
    have hh' : z = 4 * (z / 4) := by omega
    conv_lhs => rw [hh']
    simp only [pow_add, show (2 : ℤ) ^ 2 = 4 by decide, mul_assoc]
  rw [← heq, valuation_exact_two_of_factor _ _ _ hfact (by omega),
    show (k : ℤ) - t = (h : ℤ) by dsimp [h]; omega,
    emultiplicity_two_natCast, emultiplicity_nat_two _ hh]
  simp

/-- Exact 2-adic distance between Padé ratios at distinct positive even indices. -/
theorem pade_ratio_distance_two_even {k t : ℕ} (hk : 0 < k) (ht : 0 < t) (hne : k ≠ t)
    (he : k % 2 = 0) (ht' : t % 2 = 0) :
    emultiplicity (2 : ℤ)
      ((D k : ℤ) * D (t - 1) - (D t : ℤ) * D (k - 1)) =
      2 + emultiplicity (2 : ℤ) ((k : ℤ) - t) := by
  rcases lt_or_gt_of_ne hne with h | h
  · have hm := pade_ratio_distance_two_even_of_lt hk h ht' he
    rw [show (D k : ℤ) * D (t - 1) - (D t : ℤ) * D (k - 1) =
      -((D t : ℤ) * D (k - 1) - (D k : ℤ) * D (t - 1)) by ring,
      show (k : ℤ) - t = -((t : ℤ) - k) by ring, emultiplicity_neg, emultiplicity_neg]
    exact hm
  · exact pade_ratio_distance_two_even_of_lt ht h he ht'

/-- Exact 2-adic distance on each odd index class modulo four. -/
theorem pade_ratio_distance_two_odd {k t : ℕ} (hne : k ≠ t) (ht : t % 2 = 1)
    (hc : k % 4 = t % 4) :
    emultiplicity (2 : ℤ)
      ((D k : ℤ) * D (t - 1) - (D t : ℤ) * D (k - 1)) =
      4 + emultiplicity (2 : ℤ) ((k : ℤ) - t) := by
  rcases lt_or_gt_of_ne hne with h | h
  · have hm := pade_ratio_distance_two_odd_of_lt h (by omega) hc.symm
    rw [show (D k : ℤ) * D (t - 1) - (D t : ℤ) * D (k - 1) =
      -((D t : ℤ) * D (k - 1) - (D k : ℤ) * D (t - 1)) by ring,
      show (k : ℤ) - t = -((t : ℤ) - k) by ring, emultiplicity_neg, emultiplicity_neg]
    exact hm
  · exact pade_ratio_distance_two_odd_of_lt h ht hc

/-- The first product-seven difference has its 2-adic root at index two. -/
theorem pade_valuation_two_minus_seven {k : ℕ} (hk : 0 < k) (he : k % 2 = 0) :
    emultiplicity (2 : ℤ) ((D k : ℤ) - 7 * D (k - 1)) =
      2 + emultiplicity (2 : ℤ) ((k : ℤ) - 2) := by
  by_cases h : k = 2
  · subst k
    simp [padeDenominator]
  · simpa [padeDenominator] using pade_ratio_distance_two_even hk (by decide : 0 < 2) h he (by decide)

/-- The reciprocal product-seven form has its 2-adic root at index minus two. -/
theorem pade_valuation_two_seven_minus {k : ℕ} (hk : 0 < k) (he : k % 2 = 0) :
    emultiplicity (2 : ℤ) (7 * (D k : ℤ) - D (k - 1)) =
      2 + emultiplicity (2 : ℤ) ((k : ℤ) + 2) := by
  let h := k + 2
  let s := multiplicity 2 h
  have hh : 0 < h := by dsimp [h]; omega
  have hp : h % 2 = 0 := by dsimp [h]; omega
  obtain ⟨z, hz, hzo⟩ := padeCross_even_factor hh hp 0
  have hv : emultiplicity (2 : ℤ) (h : ℤ) = s := by
    rw [emultiplicity_two_natCast, emultiplicity_nat_two _ hh]
  obtain ⟨u, hu, huo⟩ := factor_of_exact_two hv
  have hf : 4 * (h : ℤ) = 2 ^ (2 + s) * u := by rw [hu, pow_add]; norm_num; ring
  let v : ℤ := (D (k + 2) : ℤ) + D (k + 1) - D k
  have heq : 7 * (D k : ℤ) - D (k - 1) = padeCross h 0 - 4 * (h : ℤ) * v := by
    obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk.ne'
    simp only [padeCross, h, v, Nat.zero_add, Nat.succ_sub_one,
      show D 0 = 1 by decide, show D 1 = 1 by decide, Int.natCast_one, mul_one, one_mul]
    change 7 * (D (j + 1) : ℤ) - D j = (D (j + 4) : ℤ) - D (j + 3) -
      4 * ((j + 3 : ℕ) : ℤ) * ((D (j + 3) : ℤ) + D (j + 2) - D (j + 1))
    simp only [show j + 3 = (j + 1) + 2 by omega, padeDenominator]
    push_cast
    ring
  have ho : v % 2 = 1 := by
    obtain ⟨a, ha⟩ := padeDenominator_odd (k + 2)
    obtain ⟨b, hb⟩ := padeDenominator_odd (k + 1)
    obtain ⟨c, hc⟩ := padeDenominator_odd k
    dsimp [v]
    omega
  have hw : (u * v - z) % 2 = 1 := by
    rw [Int.sub_emod, Int.mul_emod, huo, ho, hzo]
    decide
  have hg : 7 * (D k : ℤ) - D (k - 1) = 2 ^ (2 + s) * (-(u * v - z)) := by
    rw [heq, hf, hz]
    dsimp [s]
    ring
  rw [valuation_exact_two_of_factor _ _ _ hg (by omega),
    show (k : ℤ) + 2 = (h : ℤ) by simp [h],
    emultiplicity_two_natCast, emultiplicity_nat_two _ hh]
  simp [s]

private theorem den_ratio_mod_eight (j : ℕ) :
    (D (j + 1) : ℤ) ≡ (-1 : ℤ) ^ j * D j [ZMOD 8] := by
  have e : (j + 1) % 4 = (j % 4 + 1) % 4 := by omega
  have hm (p : ℤ) (hp : p = 1 ∨ p = -1) :
      (p * (D j : ℤ)) % 8 = (p * ((D j : ℤ) % 8)) % 8 := by
    rw [Int.mul_emod p (D j), Int.mul_emod p ((D j : ℤ) % 8), Int.emod_emod]
  have hj : j % 4 = 0 ∨ j % 4 = 1 ∨ j % 4 = 2 ∨ j % 4 = 3 := by omega
  change (D (j + 1) : ℤ) % 8 = ((-1 : ℤ) ^ j * D j) % 8
  rw [pade_mod_eight_int, e]
  rcases hj with hj | hj | hj | hj
  · have h : (-1 : ℤ) ^ j = 1 := (Nat.even_iff.mpr (by omega)).neg_one_pow
    rw [h, one_mul, pade_mod_eight_int, hj]
    decide
  · have h : (-1 : ℤ) ^ j = -1 := (Nat.odd_iff.mpr (by omega)).neg_one_pow
    rw [h, hm _ (Or.inr rfl), pade_mod_eight_int, hj]
    decide
  · have h : (-1 : ℤ) ^ j = 1 := (Nat.even_iff.mpr (by omega)).neg_one_pow
    rw [h, one_mul, pade_mod_eight_int, hj]
    decide
  · have h : (-1 : ℤ) ^ j = -1 := (Nat.odd_iff.mpr (by omega)).neg_one_pow
    rw [h, hm _ (Or.inr rfl), pade_mod_eight_int, hj]
    decide

private theorem odd_square_mod_eight {a : ℤ} (ha : Odd a) : a * a ≡ 1 [ZMOD 8] := by
  obtain ⟨t, ht⟩ := odd_square_sub_one_dvd a ha
  exact Int.modEq_iff_dvd.mpr ⟨-t, by linarith [show a ^ 2 = a * a by ring]⟩

private theorem pade_signed_product_of_eight_dvd (j : ℕ) {a b : ℤ} (hb : Odd b)
    (h : (8 : ℤ) ∣ a * D (j + 1) + b * D j) :
    (-1 : ℤ) ^ j * a * b ≡ -1 [ZMOD 8] := by
  let s := (-1 : ℤ) ^ j
  let d := (D j : ℤ)
  have hd : Odd d := by
    obtain ⟨r, hr⟩ := padeDenominator_odd j
    exact ⟨r, by dsimp [d]; exact_mod_cast hr⟩
  have hpow := Int.modEq_zero_iff_dvd.mpr h
  have h₁ : a * (D (j + 1) : ℤ) + b * d ≡ (s * a + b) * d [ZMOD 8] := by
    have hm := ((den_ratio_mod_eight j).mul_left a).add (Int.ModEq.refl (b * d))
    convert hm using 1
    dsimp [s, d]
    ring
  have h₂ : (s * a + b) * d ≡ 0 [ZMOD 8] := h₁.symm.trans hpow
  have h₃ : (s * a + b) ≡ 0 [ZMOD 8] := by
    have hm := h₂.mul_right d
    rw [zero_mul, mul_assoc] at hm
    have hs := (odd_square_mod_eight hd).mul_left (s * a + b)
    rw [mul_one] at hs
    exact hs.symm.trans hm
  have h₄ := h₃.mul_right b
  rw [zero_mul, add_mul] at h₄
  have h₅ := (odd_square_mod_eight hb).add_left (s * a * b)
  have hm := h₅.symm.trans h₄
  exact Int.modEq_iff_dvd.mpr (by
    have hh := hm.dvd
    convert hh using 1
    ring)

/-- The signed product of the odd Padé coordinates is `-1` modulo eight. -/
theorem pade_odd_coordinates_signed_congruence {n j : ℕ} (hn : 2 ≤ n) {a b : ℤ}
    (_ha : Odd a) (hb : Odd b)
    (h : (2 : ℤ) ^ (n + 1) = a * D (j + 1) + b * D j) :
    (-1 : ℤ) ^ j * a * b ≡ -1 [ZMOD 8] := by
  apply pade_signed_product_of_eight_dvd j hb
  rw [← h, show n + 1 = 3 + (n - 2) by omega, pow_add, show (2 : ℤ) ^ 3 = 8 by decide]
  exact dvd_mul_right _ _

/-- Product-three and product-five forms have 2-adic valuation below three. -/
theorem pade_valuation_two_product_three_or_five_lt_three (j : ℕ) {a b : ℤ} (hb : Odd b)
    (h : |a * b| = 3 ∨ |a * b| = 5) :
    emultiplicity (2 : ℤ) (a * D (j + 1) + b * D j) < 3 := by
  apply lt_of_not_ge
  intro hv
  have hd : (8 : ℤ) ∣ a * D (j + 1) + b * D j :=
    pow_dvd_of_le_emultiplicity (k := 3) hv
  have hz := pade_signed_product_of_eight_dvd j hb hd
  have hz' : ((-1 : ℤ) ^ j * a * b) % 8 = 7 := hz
  simp only [abs_eq (by decide : (0 : ℤ) ≤ 3), abs_eq (by decide : (0 : ℤ) ≤ 5)] at h
  rcases Nat.even_or_odd j with he | ho
  · rw [he.neg_one_pow, one_mul] at hz'
    rcases h with (h | h) | (h | h) <;> rw [h] at hz' <;> norm_num at hz'
  · rw [ho.neg_one_pow, neg_one_mul, neg_mul] at hz'
    rcases h with (h | h) | (h | h) <;> rw [h] at hz' <;> norm_num at hz'

private theorem pade_lower_bound (j : ℕ) : 2 ^ j ≤ D (j + 1) := by
  induction j with
  | zero => decide
  | succ j ih =>
    rw [pow_succ, padeDenominator]
    have h := Nat.mul_le_mul_right (D (j + 1)) (show 2 ≤ 4 * (j + 1) + 2 by omega)
    omega

private theorem pade_seven_size {j : ℕ} (hj : 3 ≤ j) :
    4 * (j + 3 : ℤ) < (D (j + 1) : ℤ) - 7 * D j := by
  have hD : (7 : ℤ) ≤ D j := by
    exact_mod_cast (ClassicalDigitObstructions.padeDenominator_mono (show 2 ≤ j by omega))
  obtain ⟨i, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show j ≠ 0 by omega)
  rw [padeDenominator]
  push_cast at *
  have h := mul_le_mul_of_nonneg_left hD (show (0 : ℤ) ≤ 4 * i - 1 by omega)
  have hp : (0 : ℤ) ≤ D i := by positivity
  nlinarith

private theorem val_pow_two (n : ℕ) : emultiplicity (2 : ℤ) ((2 : ℤ) ^ n) = n :=
  emultiplicity_pow_self (by decide) Int.prime_two.not_isUnit n

private theorem signed_seven_coordinates {a b : ℤ} (h : a * b = 7 ∨ a * b = -7) :
    (|a| = 1 ∧ |b| = 7) ∨ (|a| = 7 ∧ |b| = 1) := by
  have h' : a.natAbs * b.natAbs = 7 := by
    rw [← Int.natAbs_mul]
    rcases h with h | h <;> rw [h] <;> decide
  have hd : a.natAbs ∣ 7 := ⟨_, h'.symm⟩
  rcases (Nat.dvd_prime (by decide : Nat.Prime 7)).mp hd with ha | ha
  · left
    rw [ha, one_mul] at h'
    exact ⟨by rw [← Int.natCast_natAbs, ha]; decide, by rw [← Int.natCast_natAbs, h']; decide⟩
  · right
    rw [ha] at h'
    have hb : b.natAbs = 1 := by omega
    exact ⟨by rw [← Int.natCast_natAbs, ha]; decide, by rw [← Int.natCast_natAbs, hb]; decide⟩

private theorem pade_odd_adjacent_dvd_sixteen {j : ℕ} (hj : 0 < j) (he : j % 2 = 0) :
    (16 : ℤ) ∣ (D (j + 1) : ℤ) - D j := by
  have hv := padeCross_seed hj he
  have hl := two_multiplicity_pos_of_even hj he
  have h : (2 : ℤ) ^ 4 ∣ padeCross j 0 := pow_dvd_of_le_emultiplicity (by
    rw [hv]
    norm_cast
    omega)
  simpa [padeCross, show D 0 = 1 by decide, show D 1 = 1 by decide] using h

private theorem pade_no_plus_seven_power {j n : ℕ} (hj : 3 ≤ j) (he : j % 2 = 0) (hn : 3 ≤ n) :
    ((2 : ℤ) ^ (n + 1) ≠ (D (j + 1) : ℤ) + 7 * D j) ∧
    ((2 : ℤ) ^ (n + 1) ≠ 7 * (D (j + 1) : ℤ) + D j) := by
  obtain ⟨z, hz⟩ := pade_odd_adjacent_dvd_sixteen (by omega : 0 < j) he
  obtain ⟨v, hv⟩ := padeDenominator_odd j
  have hv' : (D j : ℤ) = 2 * (v : ℤ) + 1 := by exact_mod_cast hv
  have h₁ : (D (j + 1) : ℤ) + 7 * D j = (2 : ℤ) ^ 3 * (2 * z + D j) := by
    norm_num
    linarith
  have h₂ : 7 * (D (j + 1) : ℤ) + D j = (2 : ℤ) ^ 3 * (14 * z + D j) := by
    norm_num
    linarith
  have h₁' := valuation_exact_two_of_factor _ _ _ h₁ (by omega)
  have h₂' := valuation_exact_two_of_factor _ _ _ h₂ (by omega)
  constructor <;> intro h
  · rw [← h, val_pow_two] at h₁'
    exact (by omega : n + 1 ≠ 3) (ENat.natCast_inj.mp h₁')
  · rw [← h, val_pow_two] at h₂'
    exact (by omega : n + 1 ≠ 3) (ENat.natCast_inj.mp h₂')

private theorem pade_no_minus_seven_power {j n : ℕ} (hj : 3 ≤ j) (he : j % 2 = 1) :
    ((2 : ℤ) ^ (n + 1) ≠ (D (j + 1) : ℤ) - 7 * D j) ∧
    ((2 : ℤ) ^ (n + 1) ≠ 7 * (D (j + 1) : ℤ) - D j) := by
  have hsize := pade_seven_size hj
  have hD : (0 : ℤ) ≤ D j := by positivity
  have hD' : (0 : ℤ) ≤ D (j + 1) := by positivity
  have h₁ := pade_valuation_two_minus_seven (k := j + 1) (by omega) (by omega)
  have h₂ := pade_valuation_two_seven_minus (k := j + 1) (by omega) (by omega)
  rw [show j + 1 - 1 = j by omega] at h₁ h₂
  have key (r : ℕ) (hr : 0 < r) (hr' : r ≤ j + 3)
      (hval : emultiplicity (2 : ℤ) ((2 : ℤ) ^ (n + 1)) =
        2 + emultiplicity (2 : ℤ) (r : ℤ)) :
      (2 : ℤ) ^ (n + 1) ≤ 4 * (j + 3 : ℤ) := by
    rw [val_pow_two, emultiplicity_two_natCast, emultiplicity_nat_two _ hr,
      ← Nat.cast_ofNat (R := ℕ∞), ← Nat.cast_add] at hval
    have hn := ENat.natCast_inj.mp hval
    have hd : 2 ^ multiplicity 2 r ∣ r := pow_dvd_of_le_emultiplicity (by rw [emultiplicity_nat_two _ hr])
    have hle := (Nat.le_of_dvd hr hd).trans hr'
    rw [hn, pow_add]
    norm_num
    have hle' : (2 : ℤ) ^ multiplicity 2 r ≤ (j : ℤ) + 3 := by exact_mod_cast hle
    linarith
  constructor <;> intro h
  · rw [← h, show ((j + 1 : ℕ) : ℤ) - 2 = ((j - 1 : ℕ) : ℤ) by omega] at h₁
    have hb := key (j - 1) (by omega) (by omega) h₁
    linarith
  · rw [← h, show ((j + 1 : ℕ) : ℤ) + 2 = ((j + 3 : ℕ) : ℤ) by push_cast; ring] at h₂
    have hb := key (j + 3) (by omega) (by omega) h₂
    linarith

/-- Large dyadic coordinates have absolute product at least nine, with signed positive product at least fifteen. -/
theorem pade_dyadic_odd_product_exclusion {j n : ℕ} (hj : 3 ≤ j) (hn : 5 < n)
    {a b : ℤ} (ha : Odd a) (hb : Odd b)
    (h : (2 : ℤ) ^ (n + 1) = a * D (j + 1) + b * D j) :
    |(-1 : ℤ) ^ j * a * b| ≥ 9 ∧
      (0 < (-1 : ℤ) ^ j * a * b → 15 ≤ (-1 : ℤ) ^ j * a * b) := by
  have hcoord : 2 * ((2 ^ n : ℕ) : ℤ) = a * D (j + 1) + b * D j := by
    push_cast
    simpa [pow_succ, mul_comm] using h
  have hq : 32 < (2 ^ n : ℕ) := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mpr hn
  have hmag := odd_coordinates_large hq (by omega : 0 < j) ha hb hcoord
  have hc := pade_odd_coordinates_signed_congruence (by omega : 2 ≤ n) ha hb h
  have hc' : ((-1 : ℤ) ^ j * a * b) % 8 = 7 := hc
  have hs : |(-1 : ℤ) ^ j * a * b| = |a * b| := by
    rw [mul_assoc, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
  have hseven : (-1 : ℤ) ^ j * a * b ≠ 7 := by
    intro heq
    have hmass : (4 * (j + 3 : ℤ)) < (D (j + 1) : ℤ) - 7 * D j := pade_seven_size hj
    have hDp : (0 : ℤ) < D (j + 1) := by exact_mod_cast padeDenominator_pos (j + 1)
    have hdp : (0 : ℤ) < D j := by exact_mod_cast padeDenominator_pos j
    have hpow : (0 : ℤ) < 2 ^ (n + 1) := by positivity
    rcases Nat.even_or_odd j with he | ho
    · rw [he.neg_one_pow, one_mul] at heq
      have hs' := signed_seven_coordinates (Or.inl heq)
      have hsign := pade_no_plus_seven_power hj (Nat.even_iff.mp he) (by omega : 3 ≤ n)
      simp only [abs_eq (by decide : (0 : ℤ) ≤ 1), abs_eq (by decide : (0 : ℤ) ≤ 7)] at hs'
      rcases hs' with ⟨ha', hb'⟩ | ⟨ha', hb'⟩ <;>
        rcases ha' with ha' | ha' <;> rcases hb' with hb' | hb' <;> subst a <;> subst b <;>
        norm_num at heq
      all_goals norm_num at h
      · exact hsign.1 h
      · linarith
      · exact hsign.2 h
      · linarith
    · rw [ho.neg_one_pow, neg_one_mul, neg_mul] at heq
      have hs' := signed_seven_coordinates (Or.inr (by linarith : a * b = -7))
      have hsign := pade_no_minus_seven_power (n := n) hj (Nat.odd_iff.mp ho)
      simp only [abs_eq (by decide : (0 : ℤ) ≤ 1), abs_eq (by decide : (0 : ℤ) ≤ 7)] at hs'
      rcases hs' with ⟨ha', hb'⟩ | ⟨ha', hb'⟩ <;>
        rcases ha' with ha' | ha' <;> rcases hb' with hb' | hb' <;> subst a <;> subst b <;>
        norm_num at heq
      all_goals norm_num at h
      · exact hsign.1 (by linarith)
      · linarith
      · exact hsign.2 (by linarith)
      · linarith
  have hmin : 3 ≤ |(-1 : ℤ) ^ j * a * b| := hs.symm ▸ hmag
  generalize (-1 : ℤ) ^ j * a * b = c at *
  rw [le_abs] at hmin
  constructor
  · rw [ge_iff_le, le_abs]
    omega
  · omega

/-- Any dyadic form at a sufficiently large Padé index has absolute odd-coordinate
product at least nine, independently of its exponent. -/
theorem pade_dyadic_odd_product_large_index {j n : ℕ} (hj : 14 ≤ j)
    {a b : ℤ} (ha : Odd a) (hb : Odd b)
    (h : (2 : ℤ) ^ (n + 1) = a * D (j + 1) + b * D j) :
    9 ≤ |a * b| := by
  by_contra! hab
  have ha' : 1 ≤ |a| := by rw [le_abs]; obtain ⟨z, hz⟩ := ha; omega
  have hbb : |b| < 9 := by
    rw [abs_mul] at hab
    exact (le_mul_of_one_le_left (abs_nonneg b) ha').trans_lt hab
  have hb' : -(7 : ℤ) ≤ b ∧ b ≤ 7 := by
    rw [abs_lt] at hbb
    obtain ⟨z, hz⟩ := hb
    omega
  have hsize := pade_seven_size (show 3 ≤ j by omega)
  have hd : (0 : ℤ) ≤ D j := by positivity
  have hD : (0 : ℤ) ≤ D (j + 1) := by positivity
  have hpos : (0 : ℤ) < (2 : ℤ) ^ (n + 1) := by positivity
  have han : 1 ≤ a := by
    by_contra! hn
    obtain ⟨z, hz⟩ := ha
    have ha0 : a ≤ -1 := by omega
    have h₁ := mul_le_mul_of_nonneg_right ha0 hD
    have h₂ := mul_le_mul_of_nonneg_right hb'.2 hd
    linarith
  have hn : 5 < n := by
    by_contra! hn'
    have hu := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mpr (show n + 1 ≤ 6 by omega)
    have hu' : (2 : ℤ) ^ (n + 1) ≤ 64 := by exact_mod_cast hu
    have h₁ := mul_le_mul_of_nonneg_right han hD
    have h₂ := mul_le_mul_of_nonneg_right hb'.1 hd
    linarith
  have hmag := (pade_dyadic_odd_product_exclusion (show 3 ≤ j by omega) hn ha hb h).1
  rw [mul_assoc, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul] at hmag
  linarith

private theorem dyadic_odd_floors {ε : ℝ} (hε : 0 < ε) :
    ∃ K : ℕ, 0 < K ∧ ∀ n ≥ K, ∀ p : ℤ, Odd p →
      let y := (2 : ℝ) ^ n * ((2 : ℝ) ^ n * Real.exp 1 - p)
      (9 : ℝ) / 2 - ε < |y| ∧ (0 < y → (15 : ℝ) / 2 - ε < y) := by
  let δ := min ε 1
  have hδ : 0 < δ := lt_min hε zero_lt_one
  obtain ⟨K, hK⟩ := exists_nat_gt ((4096 : ℝ) / δ)
  let T := 32 * D (max K 3 + 1) + 33
  refine ⟨T, by dsimp [T]; omega, ?_⟩
  intro n hn p hp y
  have hpow : n < 2 ^ n := Nat.lt_pow_self (by decide)
  have hn' : 5 < n := by dsimp [T] at hn; omega
  have hq : 7 ≤ (2 ^ n : ℕ) := by dsimp [T] at hn; omega
  have hqe : Even (2 ^ n : ℕ) := (show Even (2 : ℕ) by decide).pow_of_ne_zero (by omega)
  by_cases hbig : 8 < |y|
  · refine ⟨by linarith, fun h => ?_⟩
    rw [abs_of_pos h] at hbig
    linarith
  have hsmall : ((2 ^ n : ℕ) : ℝ) * |((2 ^ n : ℕ) : ℝ) * Real.exp 1 - p| ≤ 8 := by
    have h := le_of_not_gt hbig
    dsimp [y] at h
    rw [abs_mul, abs_of_pos (show (0 : ℝ) < 2 ^ n by positivity)] at h
    simpa only [Nat.cast_pow, Nat.cast_ofNat] using h
  obtain ⟨j, a, b, _, ha, hb, hsize, hcoord, herr⟩ :=
    pade_odd_half_integer (U := 8) (by norm_num) hqe hp hq hsmall
  have hj : max K 3 < j := by
    by_contra! h
    have hD := ClassicalDigitObstructions.padeDenominator_mono (Nat.add_le_add_right h 1)
    have hD' : (D (j + 1) : ℝ) ≤ D (max K 3 + 1) := by exact_mod_cast hD
    have hq' : 2 ^ n ≤ 32 * D (max K 3 + 1) := by
      exact_mod_cast (show ((2 ^ n : ℕ) : ℝ) ≤ ((32 * D (max K 3 + 1) : ℕ) : ℝ) by
        push_cast
        norm_num at hsize
        linarith [hsize])
    dsimp [T] at hn
    omega
  have hc : (2 : ℤ) ^ (n + 1) = a * D (j + 1) + b * D j := by
    push_cast at hcoord
    simpa [pow_succ, mul_comm] using hcoord
  let z : ℤ := (-1 : ℤ) ^ j * a * b
  have hz : 9 ≤ |z| ∧ (0 < z → 15 ≤ z) :=
    pade_dyadic_odd_product_exclusion (by omega) hn' ha hb hc
  have hbound : 64 * (8 : ℝ) ^ 2 / ((j : ℝ) + 1) < δ := by
    have hK' := (div_lt_iff₀ hδ).mp hK
    have hj' : (K : ℝ) < j := by exact_mod_cast (show K < j by omega)
    have hm := mul_lt_mul_of_pos_right (show (K : ℝ) < j + 1 by linarith) hδ
    apply (div_lt_iff₀ (by positivity)).mpr
    norm_num
    linarith [mul_comm δ ((j : ℝ) + 1)]
  have hclose : |y - (z : ℝ) / 2| < δ := by
    push_cast at herr
    apply lt_trans ?_ hbound
    simpa [z, y] using herr
  have hzabs : (9 : ℝ) ≤ |(z : ℝ)| := by exact_mod_cast hz.1
  have htri := abs_sub_abs_le_abs_sub ((z : ℝ) / 2) y
  rw [abs_sub_comm] at htri
  have hδ₁ : δ ≤ 1 := min_le_right _ _
  have hδε : δ ≤ ε := min_le_left _ _
  rw [abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 2)] at htri
  refine ⟨by linarith, fun hy => ?_⟩
  have hzpos : 0 < z := by
    by_contra! hzneg
    have hzneg' : (z : ℝ) ≤ 0 := by exact_mod_cast hzneg
    rw [abs_of_nonpos hzneg'] at hzabs
    have hcl := (abs_lt.mp hclose).2
    linarith
  have hz15 : (15 : ℝ) ≤ (z : ℝ) := by exact_mod_cast hz.2 hzpos
  linarith [(abs_lt.mp hclose).1]

private theorem dyadic_reduction (n : ℕ) (p : ℤ) :
    ∃ (m v : ℕ) (P : ℤ), n = m + v ∧ (m = 0 ∨ Odd P) ∧
      eulerDyadicError n p = (4 : ℝ) ^ v * eulerDyadicError m P ∧ (v = 0 → p = P) := by
  induction n generalizing p with
  | zero => exact ⟨0, 0, p, rfl, Or.inl rfl, by simp, fun _ => rfl⟩
  | succ n ih =>
    rcases Int.even_or_odd p with he | ho
    · obtain ⟨p', hp'⟩ := he
      obtain ⟨m, v, P, hm, hP, h, _⟩ := ih p'
      have heq : eulerDyadicError (n + 1) p = 4 * eulerDyadicError n p' := by
        unfold eulerDyadicError
        have hpR : (p : ℝ) = 2 * (p' : ℝ) := by push_cast [hp']; ring
        rw [hpR, pow_succ, show (2 : ℝ) ^ n * 2 * Real.exp 1 - 2 * (p' : ℝ) =
          2 * ((2 : ℝ) ^ n * Real.exp 1 - (p' : ℝ)) by ring, abs_mul, abs_of_pos (by norm_num)]
        ring
      refine ⟨m, v + 1, P, by omega, hP, ?_, fun h => by omega⟩
      rw [heq, h, pow_succ]
      ring
    · exact ⟨n + 1, 0, p, by simp, Or.inr ho, by simp, fun _ => rfl⟩

private theorem dyadic_all_floors {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ p : ℤ,
      let y := (2 : ℝ) ^ n * ((2 : ℝ) ^ n * Real.exp 1 - p)
      (9 : ℝ) / 2 - ε < |y| ∧ (0 < y → (15 : ℝ) / 2 - ε < y) := by
  obtain ⟨K, hK, hodd⟩ := dyadic_odd_floors (lt_min hε zero_lt_one)
  obtain ⟨c, hc, hfin⟩ := eulerDyadicError_finite_floor K
  obtain ⟨V, hV⟩ := pow_unbounded_of_one_lt (8 / c) (by norm_num : (1 : ℝ) < 4)
  refine eventually_atTop.mpr ⟨K + V, ?_⟩
  intro n hn p y
  obtain ⟨m, v, P, hsum, hP, hscale, hP0⟩ := dyadic_reduction n p
  have hY : |y| = eulerDyadicError n p := by
    dsimp [y, eulerDyadicError]
    rw [abs_mul, abs_of_pos (by positivity : 0 < (2 : ℝ) ^ n)]
  by_cases hm : K ≤ m
  · by_cases hv : v = 0
    · have hpn : (9 : ℝ) / 2 - min ε 1 < |y| ∧
          (0 < y → (15 : ℝ) / 2 - min ε 1 < y) := by
        have hPM := hodd m hm P (hP.resolve_left (by omega))
        simpa [show n = m by omega, y, hP0 hv] using hPM
      exact ⟨by linarith [hpn.1, min_le_left ε 1], fun h => by linarith [hpn.2 h, min_le_left ε 1]⟩
    · have hP' := hodd m hm P (hP.resolve_left (by omega))
      have hfour : (4 : ℝ) ≤ 4 ^ v := by
        simpa using pow_le_pow_right₀ (show (1 : ℝ) ≤ 4 by norm_num) (show 1 ≤ v by omega)
      have hlarge : (8 : ℝ) < |y| := by
        rw [hY, hscale]
        have hbase : (3 : ℝ) < eulerDyadicError m P := by
          have h := hP'.1
          rw [abs_mul, abs_of_pos (by positivity : 0 < (2 : ℝ) ^ m)] at h
          unfold eulerDyadicError
          linarith [min_le_right ε 1]
        have hh := mul_le_mul hfour hbase.le (by norm_num : (0 : ℝ) ≤ 3) (by positivity : 0 ≤ (4 : ℝ)^v)
        linarith
      refine ⟨by linarith, fun hy => ?_⟩
      rw [abs_of_pos hy] at hlarge
      linarith
  · have hv : (4 : ℝ) ^ V ≤ 4 ^ v := pow_le_pow_right₀ (by norm_num) (by omega)
    have hf := hfin m (by omega) P
    have hbound := mul_le_mul hv hf hc.le (by positivity : 0 ≤ (4 : ℝ) ^ v)
    have hV' := (div_lt_iff₀ hc).mp hV
    have hlarge : (8 : ℝ) < |y| := by rw [hY, hscale]; linarith
    refine ⟨by linarith, fun hy => ?_⟩
    rw [abs_of_pos hy] at hlarge
    linarith

/-- The eventual scaled dyadic distance of Euler's number has lower limit at least nine halves. -/
theorem euler_dyadic_floor_nine_halves {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, (9 : ℝ) / 2 - ε <
      (2 : ℝ) ^ n * distInt ((2 : ℝ) ^ n * Real.exp 1) := by
  filter_upwards [dyadic_all_floors hε] with n hn
  let x := (2 : ℝ) ^ n * Real.exp 1
  have h₀ := (hn ⌊x⌋).1
  have h₁ := (hn (⌊x⌋ + 1)).1
  change _ < |(2 : ℝ) ^ n * (x - (⌊x⌋ : ℝ))| at h₀
  change _ < |(2 : ℝ) ^ n * (x - ((⌊x⌋ + 1 : ℤ) : ℝ))| at h₁
  have hp : 0 ≤ (2 : ℝ) ^ n := by positivity
  rw [abs_mul, abs_of_nonneg hp, abs_of_nonneg (sub_nonneg.mpr (Int.floor_le x))] at h₀
  have hf : x - ((⌊x⌋ + 1 : ℤ) : ℝ) ≤ 0 := by push_cast; linarith [Int.lt_floor_add_one x]
  rw [abs_mul, abs_of_nonneg hp, abs_of_nonpos hf] at h₁
  have hfc : - (x - ((⌊x⌋ + 1 : ℤ) : ℝ)) = 1 - Int.fract x := by rw [Int.fract]; push_cast; ring
  rw [hfc] at h₁
  change _ < (2 : ℝ) ^ n * distInt x
  rw [distInt, mul_min_of_nonneg _ _ hp]
  exact lt_min h₀ h₁

/-- The eventual signed scaled dyadic error for every integer below the scaled Euler value. -/
theorem euler_dyadic_floor_fifteen_halves_pos {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ p : ℤ, 0 < (2 : ℝ) ^ n * Real.exp 1 - p →
      (15 : ℝ) / 2 - ε < (2 : ℝ) ^ n * ((2 : ℝ) ^ n * Real.exp 1 - p) := by
  filter_upwards [dyadic_all_floors hε] with n hn
  intro p hp
  exact (hn p).2 (mul_pos (by positivity) hp)

private theorem pade_mod_three (k : ℕ) : D k % 3 = if k % 6 < 3 then 1 else 2 := by
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    rcases k with _ | _ | k
    · decide
    · decide
    rw [padeDenominator, Nat.add_mod, Nat.mul_mod, ih (k + 1) (by omega), ih k (by omega)]
    have hk : k % 6 ≤ 5 := by omega
    have h₁ : (k + 1) % 6 = (k % 6 + 1) % 6 := by omega
    have h₂ : (k + 1 + 1) % 6 = (k % 6 + 2) % 6 := by omega
    have h₃ : (4 * (k + 1) + 2) % 3 = (4 * (k % 6 + 1) + 2) % 3 := by omega
    rw [h₁, h₂, h₃]
    interval_cases (k % 6) <;> decide

private theorem pade_mod_three_int (k : ℕ) :
    (D k : ℤ) % 3 = if k % 6 < 3 then 1 else 2 := by
  have hv := congrArg (fun n : ℕ => (n : ℤ)) (pade_mod_three k)
  rw [Int.natCast_mod] at hv
  split_ifs at hv ⊢ <;> exact hv

private def centerQuotient (h j : ℕ) : ℤ :=
  (-1 : ℤ) ^ j * (((h - 1).descFactorial j / j.factorial : ℕ) : ℤ) * ((h + 1).ascFactorial j : ℤ)

private theorem centerQuotient_eq {h j : ℕ} (hj : j < h) :
    (centerQuotient h j : ℚ) =
      (-1 : ℚ) ^ j * (padeCenter (h : ℤ) j : ℚ) / j.factorial := by
  unfold centerQuotient
  rw [padeCenter_factorials hj]
  simp only [Int.cast_mul, Int.cast_pow, Int.cast_neg, Int.cast_one, Int.cast_natCast]
  have he := Nat.div_mul_cancel (Nat.factorial_dvd_descFactorial (h - 1) j)
  have he' : ((((h - 1).descFactorial j / j.factorial : ℕ) : ℚ)) * (j.factorial : ℚ) =
      ((h - 1).descFactorial j : ℚ) := by exact_mod_cast he
  apply (eq_div_iff (by positivity : (j.factorial : ℚ) ≠ 0)).mpr
  linear_combination (-(1 : ℚ)) ^ j * ((h + 1).ascFactorial j : ℚ) * he'

private theorem centerQuotient_tail (h j : ℕ) (hj : 3 ≤ j) : centerQuotient h j % 3 = 0 := by
  have h₁ : 3 ∣ (3 : ℕ).factorial := by decide
  have h₂ := h₁.trans ((Nat.factorial_dvd_factorial hj).trans (Nat.factorial_dvd_ascFactorial (h + 1) j))
  obtain ⟨r, hr⟩ := h₂
  unfold centerQuotient
  rw [hr, Int.natCast_mul, Nat.cast_ofNat]
  exact Int.emod_eq_zero_of_dvd
    ⟨(-1 : ℤ) ^ j * (((h - 1).descFactorial j / j.factorial : ℕ) : ℤ) * r, by ring⟩

private theorem centerQuotient_sum_mod_three {h : ℕ} (hh : 0 < h) (h3 : h % 3 = 0) :
    (∑ j ∈ range h, centerQuotient h j) % 3 = 1 := by
  have hh₃ : 3 ≤ h := by omega
  have hh' : (h : ℤ) % 3 = 0 := by omega
  have h0 : centerQuotient h 0 = 1 := by simp [centerQuotient]
  have h1 : centerQuotient h 1 % 3 = 1 := by
    have heq := centerQuotient_eq (show 1 < h by omega)
    have he : centerQuotient h 1 = -((h : ℤ) * h - 1) := by
      norm_num [padeCenter, prod_range_succ] at heq
      have he' : (centerQuotient h 1 : ℚ) = -((h : ℚ) * h - 1) := by linear_combination heq
      exact_mod_cast he'
    rw [he, neg_sub, Int.sub_emod, Int.mul_emod, hh']
    decide
  have h2 : centerQuotient h 2 % 3 = 2 := by
    have heq := centerQuotient_eq (show 2 < h by omega)
    have he : 2 * centerQuotient h 2 =
        ((h : ℤ) * h - 1) * ((h : ℤ) * h - 4) := by
      norm_num [padeCenter, prod_range_succ] at heq
      have he' : (2 : ℚ) * (centerQuotient h 2 : ℚ) =
          ((h : ℚ) * h - 1) * ((h : ℚ) * h - 4) := by linear_combination 2 * heq
      exact_mod_cast he'
    have hm := congrArg (fun t : ℤ => t % 3) he
    rw [Int.mul_emod 2, Int.mul_emod (a := ((h : ℤ) * h - 1)),
      Int.sub_emod, Int.sub_emod (b := (4 : ℤ)), Int.mul_emod (a := (h : ℤ)), hh'] at hm
    norm_num at hm
    omega
  have hs (m : ℕ) (hm : 3 ≤ m) : (∑ j ∈ range m, centerQuotient h j) % 3 = 1 := by
    induction m with
    | zero => omega
    | succ m ih =>
      by_cases hb : m = 2
      · subst m
        rw [sum_range_succ, sum_range_succ, sum_range_succ, sum_range_zero, zero_add, h0]
        have h₁ : centerQuotient h 1 ≡ 1 [ZMOD 3] := h1
        have h₂ : centerQuotient h 2 ≡ 2 [ZMOD 3] := h2
        exact ((Int.ModEq.refl 1).add h₁).add h₂
      · rw [sum_range_succ, Int.add_emod, ih (by omega), centerQuotient_tail h m (by omega)]
        decide
  exact hs h hh₃

private def ternaryIndexSign (h : ℕ) : ℤ := (-1 : ℤ) ^ h

private theorem pade_three_seed {h : ℕ} (hh : 0 < h) (h3 : h % 3 = 0) :
    ∃ z : ℤ, -((D h : ℤ) + D (h - 1)) = (h : ℤ) * z ∧
      z ≡ 2 * ternaryIndexSign h [ZMOD 3] := by
  let S : ℤ := ∑ j ∈ range h, centerQuotient h j
  have hS : S ≡ 1 [ZMOD 3] := centerQuotient_sum_mod_three hh h3
  refine ⟨2 * ternaryIndexSign h * S, ?_, ?_⟩
  · obtain ⟨i, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hh.ne'
    have he := (padeDenominator_adjacent i).1
    dsimp only at he
    have hv : (S : ℚ) = ∑ j ∈ range (i + 1),
        (-1 : ℚ) ^ j * (padeCenter ((i + 1 : ℕ) : ℤ) j : ℚ) / j.factorial := by
      unfold S
      push_cast
      exact sum_congr rfl (fun j hj => centerQuotient_eq (mem_range.mp hj))
    rw [← hv] at he
    have hs : ((-1 : ℚ) ^ i) ^ 2 = 1 := by rw [← pow_mul, mul_comm, pow_mul]; norm_num
    have hq : -((D (i + 1) : ℚ) + D i) =
        ((i + 1 : ℕ) : ℚ) * (2 * (-1 : ℚ) ^ (i + 1) * S) := by
      rw [pow_succ] at he ⊢
      linear_combination (2 * (-1 : ℚ) ^ i) * he +
        ((D (i + 1) : ℚ) + D i) * hs
    change -((D (i + 1) : ℤ) + D i) =
        ((i + 1 : ℕ) : ℤ) * (2 * (-1 : ℤ) ^ (i + 1) * S)
    exact_mod_cast hq
  · simpa only [mul_one] using hS.mul_left (2 * ternaryIndexSign h)

private def padePrevious (j : ℕ) : ℤ := if j = 0 then -1 else D (j - 1)

private def padeCrossThree (h j : ℕ) : ℤ :=
  (D (j + h) : ℤ) * padePrevious j - (D j : ℤ) * padePrevious (j + h)

private theorem padePrevious_step (j : ℕ) : padePrevious (j + 1) = D j := by
  simp [padePrevious]

private theorem padeThree_recurrence (j : ℕ) :
    (D (j + 1) : ℤ) = (4 * (j : ℤ) + 2) * D j + padePrevious j := by
  cases j with
  | zero => decide
  | succ j =>
    simp only [padePrevious, Nat.succ_ne_zero, Nat.succ_sub_one]
    change (D (j + 2) : ℤ) = (4 * ((j + 1 : ℕ) : ℤ) + 2) * D (j + 1) + D j
    rw [padeDenominator]
    push_cast
    ring

private theorem padeCrossThree_step (h j : ℕ) :
    padeCrossThree h (j + 1) =
      4 * (h : ℤ) * ((D (j + h) : ℤ) * D j) - padeCrossThree h j := by
  unfold padeCrossThree
  rw [show j + 1 + h = (j + h) + 1 by omega, padePrevious_step, padePrevious_step,
    padeThree_recurrence (j + h), padeThree_recurrence j]
  push_cast
  ring

private theorem pade_three_product {h : ℕ} (h3 : h % 3 = 0) (j : ℕ) :
    (D (j + h) : ℤ) * D j ≡ ternaryIndexSign h [ZMOD 3] := by
  have hp : h % 6 = 0 ∨ h % 6 = 3 := by omega
  change ((D (j + h) : ℤ) * D j) % 3 = ternaryIndexSign h % 3
  rw [Int.mul_emod, pade_mod_three_int, pade_mod_three_int]
  rcases hp with hp | hp
  · have hs : ternaryIndexSign h = 1 := (Nat.even_iff.mpr (by omega)).neg_one_pow
    rw [hs, show (j + h) % 6 = j % 6 by omega]
    split_ifs <;> decide
  · have hs : ternaryIndexSign h = -1 := (Nat.odd_iff.mpr (by omega)).neg_one_pow
    rw [hs]
    split_ifs <;> first | decide | omega

private theorem pade_three_factor {h : ℕ} (hh : 0 < h) (h3 : h % 3 = 0) (j : ℕ) :
    ∃ z : ℤ, padeCrossThree h j = (h : ℤ) * z ∧ z ≡ 2 * ternaryIndexSign h [ZMOD 3] := by
  induction j with
  | zero =>
    obtain ⟨z, hz, hzc⟩ := pade_three_seed hh h3
    refine ⟨z, ?_, hzc⟩
    simp [padeCrossThree, padePrevious, hh.ne', show D 0 = 1 by decide]
    linarith
  | succ j ih =>
    obtain ⟨z, hz, hc⟩ := ih
    refine ⟨4 * ((D (j + h) : ℤ) * D j) - z, ?_, ?_⟩
    · rw [padeCrossThree_step, hz]
      ring
    · have hc' := ((pade_three_product h3 j).mul_left 4).sub hc
      convert hc' using 1
      ring

private theorem ternaryIndexSign_cases (h : ℕ) :
    ternaryIndexSign h = 1 ∨ ternaryIndexSign h = -1 := by
  rcases Nat.even_or_odd h with he | ho
  · exact Or.inl he.neg_one_pow
  · exact Or.inr ho.neg_one_pow

private theorem emultiplicity_three_unit (z : ℤ) (h : z % 3 ≠ 0) :
    emultiplicity (3 : ℤ) z = 0 := by
  exact emultiplicity_eq_coe.mpr ⟨by simp, by intro hd; simp at hd; exact h (Int.emod_eq_zero_of_dvd hd)⟩

private theorem emultiplicity_three_factor {x y z : ℤ} (h : x = y * z) (hz : z % 3 ≠ 0) :
    emultiplicity (3 : ℤ) x = emultiplicity (3 : ℤ) y := by
  have hp : Prime (3 : ℤ) := Int.prime_iff_natAbs_prime.mpr (by decide)
  rw [h, emultiplicity_mul hp, emultiplicity_three_unit z hz, add_zero]

private theorem ternary_factor_unit {h : ℕ} {z : ℤ} (hz : z ≡ 2 * ternaryIndexSign h [ZMOD 3]) :
    z % 3 ≠ 0 := by
  change z % 3 = (2 * ternaryIndexSign h) % 3 at hz
  rcases ternaryIndexSign_cases h with h | h <;> rw [hz, h] <;> decide

/-- Exact 3-adic valuation of the sum of consecutive Padé denominators. -/
theorem pade_valuation_three_add {k : ℕ} (hk : 0 < k) :
    emultiplicity (3 : ℤ) ((D k : ℤ) + D (k - 1)) = emultiplicity (3 : ℤ) (k : ℤ) := by
  by_cases hp : k % 3 = 0
  · obtain ⟨z, hz, hzc⟩ := pade_three_seed hk hp
    rw [← emultiplicity_neg]
    exact emultiplicity_three_factor hz (ternary_factor_unit hzc)
  · have h₁ : ((D k : ℤ) + D (k - 1)) % 3 ≠ 0 := by
      rw [Int.add_emod, pade_mod_three_int, pade_mod_three_int]
      split_ifs <;> first | decide | omega
    rw [emultiplicity_three_unit _ h₁, emultiplicity_three_unit _ (by omega)]

/-- Exact 3-adic valuation of the difference, including infinity at index one. -/
theorem pade_valuation_three_sub {k : ℕ} (hk : 0 < k) :
    emultiplicity (3 : ℤ) ((D k : ℤ) - D (k - 1)) =
      emultiplicity (3 : ℤ) ((k : ℤ) ^ 2 - 1) := by
  have hprod : (k : ℤ) ^ 2 - 1 = ((k : ℤ) - 1) * ((k : ℤ) + 1) := by ring
  have hp : Prime (3 : ℤ) := Int.prime_iff_natAbs_prime.mpr (by decide)
  rw [hprod, emultiplicity_mul hp]
  rcases eq_or_lt_of_le (show 1 ≤ k by omega) with rfl | hk'
  · simp [padeDenominator]
  · have hclass : k % 3 = 0 ∨ k % 3 = 1 ∨ k % 3 = 2 := by omega
    rcases hclass with he | he | he
    · have hv : ((D k : ℤ) - D (k - 1)) % 3 ≠ 0 := by
        rw [Int.sub_emod, pade_mod_three_int, pade_mod_three_int]
        split_ifs <;> first | decide | omega
      rw [emultiplicity_three_unit _ hv, emultiplicity_three_unit ((k : ℤ) - 1) (by omega),
        emultiplicity_three_unit ((k : ℤ) + 1) (by omega), zero_add]
    · let h := k - 1
      obtain ⟨z, hz, hc⟩ := pade_three_factor (h := h) (by dsimp [h]; omega)
        (by dsimp [h]; omega) 1
      have hs : padeCrossThree h 1 = (D k : ℤ) - D (k - 1) := by
        rw [padeCrossThree, show 1 + h = k by dsimp [h]; omega]
        simp [padePrevious, hk.ne', show D 0 = 1 by decide, show D 1 = 1 by decide]
      rw [hs, show (h : ℤ) = k - 1 by dsimp [h]; omega] at hz
      rw [emultiplicity_three_factor hz (ternary_factor_unit hc),
        emultiplicity_three_unit ((k : ℤ) + 1) (by omega), add_zero]
    · let h := k + 1
      obtain ⟨z, hz, hc⟩ := pade_three_seed (h := h) (by dsimp [h]; omega) (by dsimp [h]; omega)
      have heq : (D k : ℤ) - D (k - 1) = ((k : ℤ) + 1) * (z + 4 * D k) := by
        have hr := padeThree_recurrence k
        rw [padePrevious, ite_eq_right hk.ne'] at hr
        change -((D (k + 1) : ℤ) + D ((k + 1) - 1)) = ((k + 1 : ℕ) : ℤ) * z at hz
        push_cast at hz
        linear_combination hr + hz
      have hu : (z + 4 * (D k : ℤ)) % 3 ≠ 0 := by
        have he₆ : k % 6 = 2 ∨ k % 6 = 5 := by omega
        change z % 3 = (2 * ternaryIndexSign h) % 3 at hc
        rw [Int.add_emod, hc, Int.mul_emod (a := (4 : ℤ)), pade_mod_three_int]
        rcases he₆ with h₆ | h₆
        · have hsign : ternaryIndexSign h = -1 :=
            (Nat.odd_iff.mpr (by dsimp [h]; omega)).neg_one_pow
          rw [hsign, h₆]
          decide
        · have hsign : ternaryIndexSign h = 1 :=
            (Nat.even_iff.mpr (by dsimp [h]; omega)).neg_one_pow
          rw [hsign, h₆]
          decide
      rw [emultiplicity_three_factor heq hu,
        emultiplicity_three_unit ((k : ℤ) - 1) (by omega), zero_add]

private theorem one_le_abs_cast {z : ℤ} (hz : z ≠ 0) : (1 : ℝ) ≤ |(z : ℝ)| := by
  have h : 1 ≤ |z| := by rw [le_abs]; omega
  exact_mod_cast h

private theorem pade_general_scale (q J : ℕ) (p : ℤ) {U : ℝ}
    (hU : 1 ≤ U) (hq₀ : 7 ≤ q) (_hJ : 1 ≤ J) (hj₀ : D (J + 1) ≤ q)
    (hnz : ∀ i ≥ J, (padeNumerator i : ℤ) * q - (D i : ℤ) * p ≠ 0)
    (hsmall : (q : ℝ) * |(q : ℝ) * Real.exp 1 - p| ≤ U) :
    ∃ k ≥ J, (1 : ℝ) / 4 ≤ (q : ℝ) / padeDenominator (k + 1) ∧
      (q : ℝ) / padeDenominator (k + 1) ≤ 4 * U := by
  have hqR : (0 : ℝ) < q := by exact_mod_cast (show 0 < q by omega)
  obtain ⟨j, hj, hlow, hhigh⟩ := pade_index q hq₀
  have hj' : J + 1 ≤ j := by
    by_contra! h
    have hD' := ClassicalDigitObstructions.padeDenominator_mono (show j + 1 ≤ J + 1 by omega)
    omega
  have hl : (padeDenominator j : ℝ) ≤ q := by exact_mod_cast hlow
  have hh : (q : ℝ) < padeDenominator (j + 1) := by exact_mod_cast hhigh
  have hD (i : ℕ) : (0 : ℝ) < padeDenominator i := by exact_mod_cast padeDenominator_pos i
  by_cases h : (q : ℝ) ≤ 4 * U * padeDenominator j
  · refine ⟨j - 1, by omega, ?_⟩
    rw [show j - 1 + 1 = j by omega]
    exact ⟨(le_div_iff₀ (hD _)).mpr (by linarith), (div_le_iff₀ (hD _)).mpr h⟩
  · refine ⟨j, by omega, ?_, (div_le_iff₀ (hD _)).mpr ?_⟩
    · have ha := one_le_abs_cast (hnz j (by omega))
      push_cast at ha
      have he : (padeNumerator j : ℝ) * q - (padeDenominator j : ℝ) * p =
          (padeDenominator j : ℝ) * ((q : ℝ) * Real.exp 1 - p) -
            (q : ℝ) * ((padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j) := by ring
      rw [he] at ha
      have hb := abs_sub_le ((padeDenominator j : ℝ) * ((q : ℝ) * Real.exp 1 - p)) 0
        ((q : ℝ) * ((padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j))
      simp only [sub_zero, zero_sub, abs_neg] at hb
      rw [abs_mul, abs_mul, abs_of_pos (hD _), abs_of_pos hqR] at hb
      have hsmall' : |(q : ℝ) * Real.exp 1 - p| ≤ U / q := (le_div_iff₀ hqR).mpr (by linarith)
      have hb₁ : (padeDenominator j : ℝ) * |(q : ℝ) * Real.exp 1 - p| < 1 / 4 := by
        apply (mul_le_mul_of_nonneg_left hsmall' (hD _).le).trans_lt
        rw [← mul_div_assoc, div_lt_iff₀ hqR]
        linarith [mul_comm (padeDenominator j : ℝ) U]
      have hb₂ := mul_lt_mul_of_pos_left (pade_error_lt j) hqR
      have hs : 1 ≤ (padeDenominator j : ℝ) * |(q : ℝ) * Real.exp 1 - p| +
          (q : ℝ) * |(padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j| := ha.trans hb
      have hb₂' : (q : ℝ) * |(padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j| <
          2 * ((q : ℝ) / padeDenominator (j + 1)) := by
        convert hb₂ using 1
        ring
      linarith
    · nlinarith [hD (j + 1)]

private theorem pade_numerator_odd (i : ℕ) : Odd (padeNumerator i) := by
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    rcases i with _ | _ | i
    · decide
    · decide
    rw [padeNumerator]
    have he : Even (4 * (i + 1) + 2) := by use 2 * (i + 1) + 1; ring
    exact (he.mul_right _).add_odd (ih i (by omega))

private theorem pade_general_half_integer {q J : ℕ} {p : ℤ} {U : ℝ}
    (hU : 1 ≤ U) (hq₀ : 7 ≤ q) (_hJ : 1 ≤ J) (hj₀ : D (J + 1) ≤ q)
    (hnz : ∀ i ≥ J, (padeNumerator i : ℤ) * q - (D i : ℤ) * p ≠ 0)
    (hsmall : (q : ℝ) * |(q : ℝ) * Real.exp 1 - p| ≤ U) :
    ∃ (k : ℕ) (a b : ℤ), J ≤ k ∧ a ≠ 0 ∧ b ≠ 0 ∧ a % 2 = b % 2 ∧
      (D (k + 1) : ℝ) / 4 ≤ q ∧
      (q : ℝ) ≤ 4 * U * padeDenominator (k + 1) ∧
      2 * (q : ℤ) = a * padeDenominator (k + 1) + b * padeDenominator k ∧
      |(q : ℝ) * ((q : ℝ) * Real.exp 1 - p) - (-1 : ℝ) ^ k * (a : ℝ) * (b : ℝ) / 2| <
        64 * U ^ 2 / ((k : ℝ) + 1) := by
  obtain ⟨k, hk, hrlo, hrhi⟩ := pade_general_scale q J p hU hq₀ _hJ hj₀ hnz hsmall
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
    linear_combination ((q : ℝ) * Real.exp 1 - p + r * (den * Real.exp 1 - padeNumerator (k + 1))) * hdr
  have hr₀ : 0 < r := by dsimp [r]; positivity
  have hY : |Y| ≤ U := by simpa only [Y, abs_mul, abs_of_pos hqR] using hsmall
  have hDrec : (4 * ((k : ℝ) + 1) + 2) * den < padeDenominator (k + 2) := by
    have h := padeDenominator_step k
    dsimp [den]
    exact_mod_cast h
  have hRerr : den * |err| < 2 / (4 * ((k : ℝ) + 1) + 2) := by
    have h := mul_lt_mul_of_pos_left (pade_error_lt (k + 1)) hd
    apply h.trans_le
    rw [← mul_div_assoc, div_le_div_iff₀ (hD _) (by positivity)]
    linarith
  have hv₀ : 0 ≤ v := div_nonneg (hD _).le hd.le
  have hv : v ≤ 1 / (4 * (k : ℝ) + 2) := by
    have hDrec' : (4 * (k : ℝ) + 2) * d < den := by
      obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show k ≠ 0 by omega)
      dsimp [den, d]
      exact_mod_cast padeDenominator_step j
    rw [div_le_div_iff₀ hd (by positivity)]
    linarith
  have hbr : |(b : ℝ)| * r ≤ U + r ^ 2 * (den * |err|) := by
    have h : (s : ℝ) * (b : ℝ) * r = Y - r ^ 2 * den * err := by linarith only [hy]
    have hab := abs_sub_le Y 0 (r ^ 2 * den * err)
    simp only [sub_zero, zero_sub, abs_neg] at hab
    rw [← h, abs_mul ((s : ℝ) * (b : ℝ)) r, abs_mul (s : ℝ) (b : ℝ), hsa, one_mul,
      abs_of_pos hr₀, abs_mul (r ^ 2 * den) err, abs_of_nonneg (mul_nonneg (sq_nonneg r) hd.le)] at hab
    exact hab.trans (add_le_add hY (by rw [mul_assoc]))
  have herr₁ : den * |err| ≤ 1 := hRerr.le.trans (by
    apply (div_le_iff₀ (by positivity)).mpr
    linarith [show (0 : ℝ) ≤ k by positivity])
  have hb₁ : |(b : ℝ)| ≤ 8 * U := by
    have h₁ := mul_le_mul_of_nonneg_left herr₁ (sq_nonneg r)
    have h₂ : U ≤ 4 * U * r := by
      have h := mul_le_mul_of_nonneg_right hrlo (show 0 ≤ 4 * U by linarith)
      linarith
    have h₃ := mul_le_mul_of_nonneg_right hrhi hr₀.le
    have hh : |(b : ℝ)| * r ≤ (8 * U) * r := by nlinarith only [hbr, h₁, h₂, h₃]
    exact le_of_mul_le_mul_right hh hr₀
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
  have hb₂ : (b : ℝ) ^ 2 ≤ (8 * U) ^ 2 := by
    rw [← sq_abs (b : ℝ)]
    exact (sq_le_sq₀ (abs_nonneg _) (by linarith)).mpr hb₁
  have hr₂ : r ^ 2 ≤ (4 * U) ^ 2 := (sq_le_sq₀ hr₀.le (by linarith)).mpr hrhi
  have hvbound : (b : ℝ) ^ 2 * v / 2 ≤ 32 * U ^ 2 / (4 * (k : ℝ) + 2) := by
    have hm := mul_le_mul hb₂ hv hv₀ (sq_nonneg (8 * U))
    calc
      _ ≤ ((8 * U) ^ 2 * (1 / (4 * (k : ℝ) + 2))) / 2 :=
        div_le_div_of_nonneg_right hm (by norm_num)
      _ = _ := by ring
  have herrbound : r ^ 2 * den * |err| ≤ 32 * U ^ 2 / (4 * ((k : ℝ) + 1) + 2) := by
    have hm := mul_le_mul hr₂ hRerr.le (mul_nonneg hd.le (abs_nonneg _)) (sq_nonneg (4 * U))
    calc
      _ ≤ (4 * U) ^ 2 * (2 / (4 * ((k : ℝ) + 1) + 2)) := by simpa only [mul_assoc] using hm
      _ = _ := by ring
  have hkR : (0 : ℝ) ≤ k := by positivity
  have hcompare (d : ℝ) (hd : (k : ℝ) + 1 < d) :
      32 * U ^ 2 / d < 32 * U ^ 2 / ((k : ℝ) + 1) :=
    div_lt_div_of_pos_left (by positivity : 0 < (32 : ℝ) * U ^ 2)
      (by positivity : 0 < (k : ℝ) + 1) hd
  calc
    _ ≤ (b : ℝ) ^ 2 * v / 2 + r ^ 2 * den * |err| := hab
    _ ≤ _ := add_le_add hvbound herrbound
    _ < _ := add_lt_add (hcompare _ (by linarith : (k : ℝ) + 1 < 4 * (k : ℝ) + 2))
      (hcompare _ (by linarith : (k : ℝ) + 1 < 4 * ((k : ℝ) + 1) + 2))
    _ = _ := by ring

private theorem pade_ratio_distance_upper {k l : ℕ} (hk : 0 < k) (hl : 0 < l) (hne : k ≠ l)
    (hclass : (k % 2 = 0 ∧ l % 2 = 0) ∨ (k % 2 = 1 ∧ k % 4 = l % 4)) :
    let W := ((D l : ℤ) * D (k - 1) - (D k : ℤ) * D (l - 1))
    emultiplicity (2 : ℤ) W ≤ 4 + emultiplicity (2 : ℤ) ((l : ℤ) - k) := by
  intro W
  rcases lt_or_gt_of_ne hne with hh | hh
  · rcases hclass with ⟨hk', hl'⟩ | ⟨hk', hl'⟩
    · change emultiplicity (2 : ℤ) ((D l : ℤ) * D (k - 1) - (D k : ℤ) * D (l - 1)) ≤ _
      rw [pade_ratio_distance_two_even_of_lt hk hh hl' hk']
      exact add_le_add_left (by decide : (2 : ℕ∞) ≤ 4) _
    · exact (pade_ratio_distance_two_odd_of_lt hh hk' hl'.symm).le
  · have hW :
        W = -((D k : ℤ) * D (l - 1) - (D l : ℤ) * D (k - 1)) := by dsimp [W]; ring
    rw [hW, emultiplicity_neg]
    have hdist : ((l : ℤ) - k) = -((k : ℤ) - l) := by ring
    rw [hdist, emultiplicity_neg]
    rcases hclass with ⟨hk', hl'⟩ | ⟨hk', hl'⟩
    · rw [pade_ratio_distance_two_even_of_lt hl hh hk' hl']
      exact add_le_add_left (by decide : (2 : ℕ∞) ≤ 4) _
    · exact (pade_ratio_distance_two_odd_of_lt hh (by omega) hl').le

private theorem pade_index_bound {n k : ℕ} (hk : 0 < k) (hb : D k ≤ 4 * 2 ^ n) :
    k ≤ n + 3 := by
  have h := pade_lower_bound (k - 1)
  rw [show k - 1 + 1 = k by omega] at h
  have hpow : 2 ^ (k - 1) ≤ 2 ^ (n + 2) := by
    rw [pow_add, mul_comm]
    exact h.trans hb
  have hk' := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp hpow
  omega

private theorem padic_gap_outgrows_shift {n : ℕ} (hn : 8 ≤ n) : n + 3 < 2 ^ (n - 3) := by
  induction n, hn using Nat.le_induction with
  | base => decide
  | succ n hn ih =>
    rw [show n + 1 - 3 = n - 3 + 1 by omega, pow_succ]
    omega

/-- Two bounded dyadic solutions with the same coordinates and index class have an exponential gap. -/
theorem euler_bounded_scaled_exp_gap {n m k l : ℕ} {a b : ℤ} (hn : 8 ≤ n) (hnm : n < m)
    (hk : 0 < k) (hl : 0 < l) (ha : Odd a) (_hb : Odd b)
    (hclass : (k % 2 = 0 ∧ l % 2 = 0) ∨ (k % 2 = 1 ∧ k % 4 = l % 4))
    (h₁ : a * D k + b * D (k - 1) = (2 : ℤ) ^ (n + 1))
    (h₂ : a * D l + b * D (l - 1) = (2 : ℤ) ^ (m + 1))
    (hsize₁ : D k ≤ 4 * 2 ^ n) (hsize₂ : D l ≤ 4 * 2 ^ m) :
    2 ^ (n - 3) ≤ l ∧ 2 ^ (n - 3) - 3 ≤ m := by
  have hne : k ≠ l := by
    intro he
    rw [he, h₂] at h₁
    have hh : (2 : ℕ) ^ (m + 1) = 2 ^ (n + 1) := by exact_mod_cast h₁
    have hev := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp hh.le
    omega
  let W : ℤ := (D l : ℤ) * D (k - 1) - (D k : ℤ) * D (l - 1)
  have hW : a * W = (2 : ℤ) ^ (m + 1) * D (k - 1) - (2 : ℤ) ^ (n + 1) * D (l - 1) := by
    dsimp [W]
    linear_combination (D (k - 1) : ℤ) * h₂ - (D (l - 1) : ℤ) * h₁
  have hdiv : (2 : ℤ) ^ (n + 1) ∣ a * W := by
    rw [hW, show m + 1 = n + 1 + (m - n) by omega, pow_add (2 : ℤ) (n + 1)]
    rw [mul_assoc]
    exact dvd_sub (dvd_mul_right _ _) (dvd_mul_right _ _)
  have hv := pow_dvd_iff_le_emultiplicity.mp hdiv
  have hao : emultiplicity (2 : ℤ) a = 0 :=
    emultiplicity_eq_coe.mpr ⟨by simp, by obtain ⟨t, ht⟩ := ha; norm_num; omega⟩
  rw [emultiplicity_mul Int.prime_two, hao, zero_add] at hv
  have hdist := hv.trans (pade_ratio_distance_upper hk hl hne hclass)
  let d := ((l : ℤ) - k).natAbs
  have hd : 0 < d := by dsimp [d]; omega
  have hcast : emultiplicity (2 : ℤ) ((l : ℤ) - k) = emultiplicity 2 d := by
    apply ENat.eq_of_forall_natCast_le_iff
    intro i
    rw [← pow_dvd_iff_le_emultiplicity, ← pow_dvd_iff_le_emultiplicity]
    have he : ((2 ^ i : ℕ) : ℤ) = (2 : ℤ) ^ i := by push_cast; rfl
    rw [← he, Int.natCast_dvd]
  rw [hcast, emultiplicity_nat_two _ hd, ← Nat.cast_ofNat (R := ℕ∞), ← Nat.cast_add] at hdist
  have he := ENat.natCast_le_natCast.mp hdist
  have hdivd : 2 ^ (n - 3) ∣ d := pow_dvd_of_le_emultiplicity (by
    rw [emultiplicity_nat_two _ hd]
    exact ENat.natCast_le_natCast.mpr (by omega))
  have hdl := Nat.le_of_dvd hd hdivd
  have hkn := pade_index_bound hk hsize₁
  have hlm := pade_index_bound hl hsize₂
  have hgap := padic_gap_outgrows_shift hn
  dsimp [d] at hdl
  exact ⟨by omega, by omega⟩

private theorem pade_coprime_two (i : ℕ) : Nat.Coprime (D i) 2 :=
  ((Nat.prime_two.coprime_iff_not_dvd).mpr (padeDenominator_odd i).not_two_dvd_nat).symm

private theorem pade_coprime_three (i : ℕ) : Nat.Coprime (D i) 3 := by
  apply ((show Nat.Prime 3 by decide).coprime_iff_not_dvd.mpr ?_).symm
  have h := pade_mod_three i
  split_ifs at h <;> omega

private theorem smooth_padé_nonzero {s u v i : ℕ} (hsi : s < i) (hs : 0 < s) (p : ℤ) :
    let q := s * 2 ^ u * 3 ^ v
    (padeNumerator i : ℤ) * q - (D i : ℤ) * p ≠ 0 := by
  intro q hz
  have he := pade_determinant i
  have hd : (D i : ℤ) ∣ (2 : ℤ) * (-1 : ℤ) ^ i * q := by
    refine ⟨(padeNumerator (i + 1) : ℤ) * q - D (i + 1) * p, ?_⟩
    linear_combination -(q : ℤ) * he - (D (i + 1) : ℤ) * hz
  have hd' : (D i : ℤ) ∣ (2 : ℤ) * q := by
    obtain ⟨r, hr⟩ := hd
    refine ⟨(-1 : ℤ) ^ i * r, ?_⟩
    rcases Nat.even_or_odd i with he | ho
    · rw [he.neg_one_pow] at hr ⊢
      simpa using hr
    · rw [ho.neg_one_pow] at hr ⊢
      linarith
  have hdN : D i ∣ 2 * q := by exact_mod_cast hd'
  have hcop : (D i).Coprime (2 ^ (u + 1) * 3 ^ v) :=
    ((pade_coprime_two i).pow_right _).mul_right ((pade_coprime_three i).pow_right _)
  have hmul : 2 * q = (2 ^ (u + 1) * 3 ^ v) * s := by dsimp [q]; rw [pow_succ]; ring
  rw [hmul] at hdN
  have hlo := Nat.le_of_dvd hs (hcop.dvd_of_dvd_mul_left hdN)
  exact (not_lt_of_ge hlo) (hsi.trans_le (ClassicalDigitObstructions.padeDenominator_unbounded i))

private theorem pade_val_two_complement {j : ℕ} (h : j % 2 = 0 ∨ j % 2 = 1) :
    let F := if j % 2 = 0 then (D (j + 1) : ℤ) + D j else (D (j + 1) : ℤ) - D j
    emultiplicity (2 : ℤ) F = (1 : ℕ) := by
  intro F
  have hd := den_ratio_mod_eight j
  have hp : (D j : ℤ) % 2 = 1 := by obtain ⟨r, hr⟩ := padeDenominator_odd j; omega
  have hv : F % 4 = 2 := by
    rcases h with he | ho
    · have hs : (-1 : ℤ) ^ j = 1 := (Nat.even_iff.mpr he).neg_one_pow
      rw [hs, one_mul] at hd
      have hD := hd.of_dvd (by decide : (4 : ℤ) ∣ 8)
      change (D (j + 1) : ℤ) % 4 = (D j : ℤ) % 4 at hD
      dsimp [F]
      rw [ite_eq_left he]
      omega
    · have hs : (-1 : ℤ) ^ j = -1 := (Nat.odd_iff.mpr ho).neg_one_pow
      rw [hs, neg_one_mul] at hd
      have hD := hd.of_dvd (by decide : (4 : ℤ) ∣ 8)
      change (D (j + 1) : ℤ) % 4 = (-(D j : ℤ)) % 4 at hD
      dsimp [F]
      rw [ite_eq_right (by omega : j % 2 ≠ 0)]
      omega
  exact emultiplicity_eq_coe.mpr ⟨by norm_num; omega, by norm_num; omega⟩

private theorem pade_even_member_two_bound {j : ℕ} (hj : 0 < j) :
    2 ^ multiplicity 2 (eulerEvenDenominator j) ≤ 4 * (j + 1) ^ 2 := by
  by_cases h : j % 2 = 0
  · rw [eulerEvenDenominator_valuation_even hj h, pow_add]
    have hd : 2 ^ multiplicity 2 (j * (j + 2)) ∣ j * (j + 2) := pow_dvd_of_le_emultiplicity
      (by rw [emultiplicity_nat_two _ (by positivity)])
    have hl := Nat.le_of_dvd (by positivity : 0 < j * (j + 2)) hd
    norm_num
    nlinarith
  · rw [eulerEvenDenominator_valuation_odd (by omega : j % 2 = 1), pow_add]
    have hd : 2 ^ multiplicity 2 (j + 1) ∣ j + 1 := pow_dvd_of_le_emultiplicity
      (by rw [emultiplicity_nat_two _ (by positivity)])
    have hl := Nat.le_of_dvd (by positivity : 0 < j + 1) hd
    norm_num
    nlinarith

private theorem pade_adjacent_power_two_bound {j r : ℕ} (hj : 0 < j) (sgn : Bool)
    (hdiv : (2 : ℤ) ^ r ∣ (D (j + 1) : ℤ) + (if sgn then 1 else -1) * D j) :
    2 ^ r ≤ 8 * (j + 1) ^ 2 := by
  obtain ⟨a, ha⟩ := padeDenominator_odd (j + 1)
  obtain ⟨b, hb⟩ := padeDenominator_odd j
  have hD : D j < D (j + 1) := by
    obtain ⟨i, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hj.ne'
    exact ClassicalDigitObstructions.padeDenominator_strict i
  have hE : 0 < eulerEvenDenominator j := by
    rw [eulerEvenDenominator]
    split_ifs <;> omega
  have h₁ (he : j % 2 = 0) : (D (j + 1) : ℤ) - D j = 2 * eulerEvenDenominator j := by
    rw [eulerEvenDenominator, ite_eq_right (by omega : j % 2 ≠ 1)]
    omega
  have hv := pow_dvd_iff_le_emultiplicity.mp hdiv
  have hoc := pade_val_two_complement (j := j) (by omega)
  have hbound : (r : ℕ∞) ≤ (1 + multiplicity 2 (eulerEvenDenominator j) : ℕ) := by
    by_cases he : j % 2 = 0
    · cases sgn
      · norm_num [← sub_eq_add_neg] at hv
        rw [h₁ he, emultiplicity_mul Int.prime_two, emultiplicity_two_natCast,
          emultiplicity_nat_two _ hE, show emultiplicity (2 : ℤ) 2 = 1 by simpa using val_pow_two 1] at hv
        simpa only [Nat.cast_add, Nat.cast_one] using hv
      · simp [he] at hoc
        simp [hoc] at hv
        exact ENat.natCast_le_natCast.mpr (by omega)
    · cases sgn
      · simp [he] at hoc
        simp [← sub_eq_add_neg, hoc] at hv
        exact ENat.natCast_le_natCast.mpr (by omega)
      · have hs : (D (j + 1) : ℤ) + D j = 2 * eulerEvenDenominator j := by
          rw [eulerEvenDenominator, ite_eq_left (by omega : j % 2 = 1)]
          omega
        norm_num at hv
        rw [hs, emultiplicity_mul Int.prime_two, emultiplicity_two_natCast,
          emultiplicity_nat_two _ hE, show emultiplicity (2 : ℤ) 2 = 1 by simpa using val_pow_two 1] at hv
        simpa only [Nat.cast_add, Nat.cast_one] using hv
  have hr := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mpr (ENat.natCast_le_natCast.mp hbound)
  rw [pow_add, pow_one] at hr
  have ht := pade_even_member_two_bound hj
  omega

private theorem pade_adjacent_power_three_bound {j r : ℕ} (hj : 0 < j) (sgn : Bool)
    (hdiv : (3 : ℤ) ^ r ∣ (D (j + 1) : ℤ) + (if sgn then 1 else -1) * D j) :
    3 ^ r ≤ (j + 1) ^ 2 := by
  cases sgn
  · norm_num [← sub_eq_add_neg] at hdiv
    have hv := pow_dvd_iff_le_emultiplicity.mp hdiv
    have hh := pade_valuation_three_sub (k := j + 1) (by omega)
    rw [show j + 1 - 1 = j by omega] at hh
    rw [hh] at hv
    have h := pow_dvd_of_le_emultiplicity hv
    have hZ : (3 : ℤ) ^ r ∣ (((j + 1) ^ 2 - 1 : ℕ) : ℤ) := by
      convert h using 1
      rw [Nat.cast_sub (by nlinarith : 1 ≤ (j + 1) ^ 2)]
      push_cast
      ring
    have hN : 3 ^ r ∣ (j + 1) ^ 2 - 1 := by exact_mod_cast hZ
    have hlt : 1 < (j + 1) ^ 2 := by nlinarith
    exact (Nat.le_of_dvd (Nat.sub_pos_of_lt hlt) hN).trans (Nat.sub_le _ _)
  · norm_num at hdiv
    have hv := pow_dvd_iff_le_emultiplicity.mp hdiv
    have hh := pade_valuation_three_add (k := j + 1) (by omega)
    rw [show j + 1 - 1 = j by omega] at hh
    rw [hh] at hv
    have h := pow_dvd_of_le_emultiplicity hv
    have hN : 3 ^ r ∣ j + 1 := by exact_mod_cast h
    exact (Nat.le_of_dvd (by omega) hN).trans (by nlinarith)

private theorem bounded_coefficient_case {a b : ℤ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hpar : a % 2 = b % 2) (h : |a * b| < 5) :
    (|a| = 1 ∧ |b| = 1) ∨ (|a| = 2 ∧ |b| = 2) ∨
      (|a| = 1 ∧ |b| = 3) ∨ (|a| = 3 ∧ |b| = 1) := by
  have h₁ : 1 ≤ |a| := by rw [le_abs]; omega
  have h₂ : 1 ≤ |b| := by rw [le_abs]; omega
  rw [abs_mul] at h
  have ha' := (le_mul_of_one_le_right (abs_nonneg a) h₂).trans_lt h
  have hb' := (le_mul_of_one_le_left (abs_nonneg b) h₁).trans_lt h
  rw [abs_lt] at ha' hb'
  obtain ⟨haL, haR⟩ := ha'
  obtain ⟨hbL, hbR⟩ := hb'
  interval_cases a <;> interval_cases b
  all_goals norm_num at h
  all_goals norm_num at hpar
  all_goals norm_num at ha
  all_goals norm_num at hb
  all_goals norm_num

private theorem smooth_small_coordinate_bound {s u v j : ℕ} (hs : 0 < s) (hj : 0 < j)
    {a b : ℤ} (ha : a ≠ 0) (hb : b ≠ 0) (hpar : a % 2 = b % 2)
    (hq : 2 * ((s * 2 ^ u * 3 ^ v : ℕ) : ℤ) = a * D (j + 1) + b * D j)
    (hab : |a * b| < 5) :
    s * 2 ^ u * 3 ^ v ≤ 8 * s * (j + 1) ^ 4 := by
  let F := a * (D (j + 1) : ℤ) + b * D j
  have h₂ : (2 : ℤ) ^ (u + 1) ∣ F := by
    refine ⟨(s : ℤ) * 3 ^ v, ?_⟩
    dsimp [F]
    rw [← hq, pow_succ]
    push_cast
    ring
  have h₃ : (3 : ℤ) ^ v ∣ F := by
    refine ⟨2 * (s : ℤ) * 2 ^ u, ?_⟩
    dsimp [F]
    rw [← hq]
    push_cast
    ring
  have hDp : (0 : ℤ) < D (j + 1) := by exact_mod_cast padeDenominator_pos (j + 1)
  have hdp : (0 : ℤ) < D j := by exact_mod_cast padeDenominator_pos j
  have hDD : (D j : ℤ) < D (j + 1) := by
    obtain ⟨i, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hj.ne'
    exact_mod_cast ClassicalDigitObstructions.padeDenominator_strict i
  have hF : 0 < F := by dsimp [F]; rw [← hq]; positivity
  have product_bound (B₂ : 2 ^ u ≤ 8 * (j + 1) ^ 2) (B₃ : 3 ^ v ≤ (j + 1) ^ 2) :
      s * 2 ^ u * 3 ^ v ≤ 8 * s * (j + 1) ^ 4 := by
    have hm := Nat.mul_le_mul B₂ B₃
    convert Nat.mul_le_mul_left s hm using 1 <;> ring
  have small (c : ℤ) (hc : c = 1 ∨ c = 2) (hac : a = c ∨ a = -c) (hbc : b = c ∨ b = -c) :
      2 ^ u ≤ 8 * (j + 1) ^ 2 ∧ 3 ^ v ≤ (j + 1) ^ 2 := by
    have hc' : 0 < c := by omega
    have ha' : a = c := by
      rcases hac with h | h
      · exact h
      · rcases hbc with h' | h' <;> dsimp [F] at hF <;> rw [h, h'] at hF <;> nlinarith
    obtain ⟨sgn, hsgn⟩ : ∃ sgn : Bool, F = c * ((D (j + 1) : ℤ) + (if sgn then 1 else -1) * D j) := by
      rcases hbc with h | h
      · exact ⟨true, by dsimp [F]; rw [ha', h]; ring⟩
      · exact ⟨false, by dsimp [F]; rw [ha', h]; ring⟩
    let w : ℤ := (D (j + 1) : ℤ) + (if sgn then 1 else -1) * D j
    change F = c * w at hsgn
    have h₂' : (2 : ℤ) ^ u ∣ w := by
      rw [hsgn] at h₂
      rcases hc with rfl | rfl
      · rw [one_mul] at h₂
        exact (pow_dvd_pow (2 : ℤ) (by omega : u ≤ u + 1)).trans h₂
      · obtain ⟨t, ht⟩ := h₂
        rw [pow_succ'] at ht
        exact ⟨t, by linarith⟩
    have h₃' : (3 : ℤ) ^ v ∣ w :=
      (show Prime (3 : ℤ) from Int.prime_iff_natAbs_prime.mpr (by decide)).pow_dvd_of_dvd_mul_left v
        (by rcases hc with rfl | rfl <;> decide) (hsgn ▸ h₃)
    exact ⟨pade_adjacent_power_two_bound hj sgn h₂', pade_adjacent_power_three_bound hj sgn h₃'⟩
  have three (ha' : |a| = 1 ∧ |b| = 3 ∨ |a| = 3 ∧ |b| = 1) :
      2 ^ u ≤ 8 * (j + 1) ^ 2 ∧ 3 ^ v ≤ (j + 1) ^ 2 := by
    have hab' : |a * b| = 3 := by rw [abs_mul]; rcases ha' with ha' | ha' <;> rw [ha'.1, ha'.2] <;> decide
    have hbo : Odd b := by
      apply Int.odd_iff.mpr
      rcases ha' with ha' | ha' <;> rw [abs_eq (by decide)] at ha' <;> omega
    have hu : u < 2 := by
      by_contra! h
      have hd : (8 : ℤ) ∣ F := (show (2 : ℤ) ^ 3 ∣ (2 : ℤ) ^ (u + 1) from
        pow_dvd_pow (2 : ℤ) (by omega)).trans h₂
      have hc := pade_signed_product_of_eight_dvd j hbo hd
      have hc' : ((-1 : ℤ) ^ j * a * b) % 8 = 7 := hc
      rw [abs_eq (by decide : (0 : ℤ) ≤ 3)] at hab'
      rcases Nat.even_or_odd j with he | ho
      · rw [he.neg_one_pow, one_mul] at hc'
        rcases hab' with h | h <;> rw [h] at hc' <;> norm_num at hc'
      · rw [ho.neg_one_pow, neg_one_mul, neg_mul] at hc'
        rcases hab' with h | h <;> rw [h] at hc' <;> norm_num at hc'
    have hnd : ¬ (3 : ℤ) ∣ F := by
      intro hd
      have hF' := Int.emod_eq_zero_of_dvd hd
      dsimp [F] at hF'
      rw [Int.add_emod, Int.mul_emod a, Int.mul_emod b, pade_mod_three_int, pade_mod_three_int] at hF'
      simp only [abs_eq (by decide : (0 : ℤ) ≤ 1), abs_eq (by decide : (0 : ℤ) ≤ 3)] at ha'
      rcases ha' with ⟨ha', hb'⟩ | ⟨ha', hb'⟩ <;>
        rcases ha' with ha' | ha' <;> rcases hb' with hb' | hb' <;>
        rw [ha', hb'] at hF' <;> split_ifs at hF' <;> norm_num at hF'
    have hv : v = 0 := by
      by_contra! hv
      have hd : (3 : ℤ) ^ 1 ∣ F := (pow_dvd_pow (3 : ℤ) (show 1 ≤ v by omega)).trans h₃
      exact hnd (by simpa using hd)
    refine ⟨(Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mpr (show u ≤ 1 by omega) |>.trans ?_, ?_⟩
    · nlinarith
    · rw [hv, pow_zero]
      nlinarith
  rcases bounded_coefficient_case ha hb hpar hab with h | h | h | h
  · rw [abs_eq (by decide : (0 : ℤ) ≤ 1), abs_eq (by decide : (0 : ℤ) ≤ 1)] at h
    exact product_bound (small 1 (Or.inl rfl) h.1 h.2).1 (small 1 (Or.inl rfl) h.1 h.2).2
  · rw [abs_eq (by decide : (0 : ℤ) ≤ 2), abs_eq (by decide : (0 : ℤ) ≤ 2)] at h
    exact product_bound (small 2 (Or.inr rfl) h.1 h.2).1 (small 2 (Or.inr rfl) h.1 h.2).2
  · exact product_bound (three (Or.inl h)).1 (three (Or.inl h)).2
  · exact product_bound (three (Or.inr h)).1 (three (Or.inr h)).2

private theorem distInt_eq_abs_integer (x : ℝ) : ∃ p : ℤ, distInt x = |x - (p : ℝ)| := by
  by_cases h : Int.fract x ≤ 1 - Int.fract x
  · exact ⟨⌊x⌋, by rw [distInt, min_eq_left h, abs_of_nonneg (sub_nonneg.mpr (Int.floor_le x)), Int.fract]⟩
  · refine ⟨⌊x⌋ + 1, ?_⟩
    rw [distInt, min_eq_right (le_of_not_ge h), abs_of_nonpos (by push_cast; linarith [Int.lt_floor_add_one x]), Int.fract]
    push_cast
    ring

/-- Along denominators `s * 2^u * 3^v`, the eventual scaled distance of Euler's number
has lower limit at least five halves for every fixed positive cofactor `s`. -/
theorem euler_smooth23_floor_five_halves (s : ℕ) (hs : 0 < s) {ε : ℝ} (hε : 0 < ε) :
    ∃ Q : ℕ, ∀ u v : ℕ, let q := s * 2 ^ u * 3 ^ v
      Q ≤ q → (5 : ℝ) / 2 - ε < (q : ℝ) * distInt ((q : ℝ) * Real.exp 1) := by
  obtain ⟨C, hC⟩ := exists_nat_gt ((576 : ℝ) / ε)
  have hsR : (0 : ℝ) < s := by positivity
  have ht : (0 : ℝ) < 1 / (64 * s) := by positivity
  obtain ⟨G, hG⟩ := eventually_atTop.mp
    ((tendsto_pow_const_div_const_pow_of_one_lt 4 (r := (2 : ℝ)) (by norm_num)).eventually_lt_const ht)
  let J := max (s + 1) (max C G)
  refine ⟨max 7 (D (J + 1)), ?_⟩
  intro u v q hq
  obtain ⟨p, hp⟩ := distInt_eq_abs_integer ((q : ℝ) * Real.exp 1)
  rw [hp]
  by_contra! hsmall
  have hsmall' : (q : ℝ) * |(q : ℝ) * Real.exp 1 - (p : ℝ)| ≤ 3 := by linarith
  have hJ : 1 ≤ J := by dsimp [J]; omega
  obtain ⟨j, a, b, hj, ha, hb, hpar, hlow, _, hcoord, herr⟩ :=
    pade_general_half_integer (U := 3) (by norm_num) (le_trans (le_max_left _ _) hq) hJ
      (le_trans (le_max_right _ _) hq)
      (fun i hi => smooth_padé_nonzero (s := s) (u := u) (v := v)
        (by dsimp [J] at hi; omega) hs p) hsmall'
  have hc : C ≤ j := by dsimp [J] at hj; omega
  have hg : G ≤ j + 1 := by dsimp [J] at hj; omega
  have hbig : (8 : ℝ) * s * ((j : ℝ) + 1) ^ 4 < (D (j + 1) : ℝ) / 4 := by
    have hh := hG (j + 1) hg
    have h₁ := (div_lt_iff₀ (show (0 : ℝ) < (2 : ℝ) ^ (j + 1) by positivity)).mp hh
    have h₂ := (lt_div_iff₀ (show (0 : ℝ) < 64 * s by positivity)).mp (show
      ((j + 1 : ℕ) : ℝ)^4 < ((2 : ℝ) ^ (j + 1)) / (64 * s) by
        simpa only [div_mul_eq_mul_div, one_mul] using h₁)
    have hD : (2 : ℝ) ^ j ≤ D (j + 1) := by exact_mod_cast pade_lower_bound j
    rw [pow_succ (2 : ℝ) j] at h₂
    push_cast at h₂
    nlinarith
  have hproduct : 5 ≤ |a * b| := by
    by_contra! hx
    have hU := smooth_small_coordinate_bound hs (hJ.trans hj) ha hb hpar hcoord hx
    have hUR : (q : ℝ) ≤ 8 * s * ((j : ℝ) + 1) ^ 4 := by
      exact_mod_cast hU
    linarith
  let y := (q : ℝ) * ((q : ℝ) * Real.exp 1 - p)
  let z := (-1 : ℝ) ^ j * (a : ℝ) * (b : ℝ) / 2
  have hB : 64 * (3 : ℝ) ^ 2 / ((j : ℝ) + 1) < ε := by
    have hCe := (div_lt_iff₀ hε).mp hC
    have hcR : (C : ℝ) ≤ j := by exact_mod_cast hc
    have hm := mul_le_mul_of_nonneg_right hcR hε.le
    apply (div_lt_iff₀ (by positivity)).mpr
    norm_num
    nlinarith only [hm, hCe, hε]
  have hz : (5 : ℝ) / 2 ≤ |z| := by
    have hprod : (5 : ℝ) ≤ |(a : ℝ) * (b : ℝ)| := by exact_mod_cast hproduct
    dsimp [z]
    rw [abs_div, mul_assoc, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul,
      abs_of_pos (by norm_num : (0 : ℝ) < 2)]
    linarith
  have hy : |y| ≤ (5 : ℝ) / 2 - ε := by
    simpa only [y, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ q)] using hsmall
  have hh := abs_sub_abs_le_abs_sub z y
  rw [abs_sub_comm] at hh
  have hclose : |y - z| < ε := herr.trans hB
  linarith

private theorem constant_ternary_word (x : ℝ) (n L d : ℕ)
    (hd : ∀ i < L, wordAt 3 1 x (n + i) = d) :
    2 * wordAt 3 L x n + d = d * 3 ^ L := by
  induction L with
  | zero =>
    have h := wordAt_lt (by decide : 1 ≤ 3) 0 x n
    norm_num at h
    omega
  | succ L ih =>
    rw [word_append (by decide : 0 < 3), hd L (by omega), pow_succ]
    have h := ih (fun i hi => hd i (by omega))
    calc
      _ = 3 * (2 * wordAt 3 L x n + d) := by ring
      _ = _ := by rw [h]; ring

private theorem repeated_ternary_distance (x : ℝ) (n d : ℕ) (hd : d < 3)
    (h : ∀ i < n, wordAt 3 1 x (n + i) = d) :
    distInt ((if d = 1 then 2 else 1) * (3 : ℝ) ^ n * x) ≤ 1 / (3 : ℝ) ^ n := by
  let B := (3 : ℝ) ^ n
  let t := shift 3 x n
  let W := wordAt 3 n x n
  have hB : 0 < B := by dsimp [B]; positivity
  have ht := shift_bounds 3 x n
  change 0 ≤ t ∧ t < 1 at ht
  have hW : (W : ℝ) ≤ B * t ∧ B * t < (W : ℝ) + 1 :=
    (Nat.floor_eq_iff (mul_nonneg hB.le ht.1)).mp rfl
  have hEq : (2 : ℝ) * W + d = d * B := by
    dsimp [W, B]
    exact_mod_cast constant_ternary_word x n n d h
  have herr : -(d : ℝ) ≤ (2 * t - (d : ℝ)) * B ∧
      (2 * t - (d : ℝ)) * B < 2 - (d : ℝ) := by
    constructor <;> nlinarith only [hW.1, hW.2, hEq]
  have ht' : t = B * x - (⌊B * x⌋ : ℝ) := rfl
  apply near_iff_distInt_le.mp
  interval_cases d
  · refine ⟨⌊B * x⌋, ?_⟩
    rw [ite_eq_right (by decide : (0 : ℕ) ≠ 1), one_mul]
    change |B * x - (⌊B * x⌋ : ℝ)| ≤ 1 / B
    rw [← ht', abs_of_nonneg ht.1]
    apply (le_div_iff₀ hB).mpr
    norm_num at herr
    nlinarith only [herr.2]
  · refine ⟨2 * ⌊B * x⌋ + 1, ?_⟩
    change |2 * B * x - ((2 * ⌊B * x⌋ + 1 : ℤ) : ℝ)| ≤ 1 / B
    have he : 2 * B * x - ((2 * ⌊B * x⌋ + 1 : ℤ) : ℝ) = 2 * t - 1 := by
      rw [ht']
      push_cast
      ring
    rw [he]
    apply (le_div_iff₀ hB).mpr
    rw [← abs_of_pos hB, ← abs_mul]
    norm_num at herr
    exact abs_le.mpr ⟨herr.1, herr.2.le⟩
  · refine ⟨⌊B * x⌋ + 1, ?_⟩
    rw [ite_eq_right (by decide : (2 : ℕ) ≠ 1), one_mul]
    change |B * x - ((⌊B * x⌋ + 1 : ℤ) : ℝ)| ≤ 1 / B
    have he : B * x - ((⌊B * x⌋ + 1 : ℤ) : ℝ) = t - 1 := by rw [ht']; push_cast; ring
    rw [he, abs_of_nonpos (by linarith [ht.2])]
    apply (le_div_iff₀ hB).mpr
    norm_num at herr
    nlinarith only [herr.1]

/-- Every sufficiently late ternary window at positions `n + 1` through `2*n`
contains a transition. The start `j` is zero-based, so the transition is at
one-based positions `j + 1` and `j + 2`. -/
theorem euler_ternary_window_has_transition :
    ∀ᶠ n : ℕ in atTop, ∃ j : ℕ, n ≤ j ∧ j + 1 < 2 * n ∧
      wordAt 3 1 (Real.exp 1) j ≠ wordAt 3 1 (Real.exp 1) (j + 1) := by
  obtain ⟨Q₁, hQ₁⟩ := euler_smooth23_floor_five_halves 1 (by decide) (show (0 : ℝ) < 1 / 4 by norm_num)
  obtain ⟨Q₂, hQ₂⟩ := euler_smooth23_floor_five_halves 2 (by decide) (show (0 : ℝ) < 1 / 4 by norm_num)
  refine eventually_atTop.mpr ⟨Q₁ + Q₂ + 1, ?_⟩
  intro n hn
  by_contra! h
  let x := Real.exp 1
  let d := wordAt 3 1 x n
  have hd : d < 3 := wordAt_lt (by decide : 1 ≤ 3) 1 x n
  have hconstant (i : ℕ) (hi : i < n) : wordAt 3 1 x (n + i) = d := by
    induction i with
    | zero => simp [d]
    | succ i ih =>
      have hn' := h (n + i) (by omega) (by omega)
      exact hn'.symm.trans (ih (by omega))
  have he := repeated_ternary_distance x n d hd hconstant
  have hnp := Nat.lt_pow_self (a := 3) (n := n) (by decide)
  by_cases hd' : d = 1
  · rw [ite_eq_left hd'] at he
    have hf := hQ₂ 0 n (by norm_num; omega)
    norm_num at hf
    have hmul := mul_le_mul_of_nonneg_left he (by positivity : 0 ≤ 2 * (3 : ℝ) ^ n)
    rw [show 2 * (3 : ℝ) ^ n * (1 / (3 : ℝ) ^ n) = 2 by field_simp] at hmul
    dsimp [x] at hmul
    linarith
  · rw [ite_eq_right hd', one_mul] at he
    have hf := hQ₁ 0 n (by norm_num; omega)
    norm_num at hf
    have hmul := mul_le_mul_of_nonneg_left he (by positivity : 0 ≤ (3 : ℝ) ^ n)
    rw [mul_one_div_cancel (by positivity : (3 : ℝ) ^ n ≠ 0)] at hmul
    dsimp [x] at hmul
    linarith

/-- At least `Nat.log 2 N - C` transitions occur inside the first `N` ternary digits. -/
theorem euler_ternary_transition_count :
    ∃ C : ℕ, ∀ N : ℕ, Nat.log 2 N - C ≤
      ((range (N - 1)).filter (fun j =>
        wordAt 3 1 (Real.exp 1) j ≠ wordAt 3 1 (Real.exp 1) (j + 1))).card := by
  classical
  obtain ⟨K, hK⟩ := eventually_atTop.mp euler_ternary_window_has_transition
  refine ⟨K, fun N => ?_⟩
  by_cases hN : N = 0
  · simp [hN]
  have hchoose (i : ℕ) (hi : K ≤ i) : ∃ j, 2 ^ i ≤ j ∧ j + 1 < 2 ^ (i + 1) ∧
      wordAt 3 1 (Real.exp 1) j ≠ wordAt 3 1 (Real.exp 1) (j + 1) := by
    have hle := Nat.lt_pow_self (a := 2) (n := i) (by decide)
    obtain ⟨j, hj, hj', hj''⟩ := hK (2 ^ i) (by omega)
    exact ⟨j, hj, by simpa [pow_succ, mul_comm] using hj', hj''⟩
  let f (i : ℕ) : ℕ := if hi : K ≤ i then Classical.choose (hchoose i hi) else 0
  have hf (i : ℕ) (hi : i ∈ Ico K (Nat.log 2 N)) :
      2 ^ i ≤ f i ∧ f i + 1 < 2 ^ (i + 1) ∧
        wordAt 3 1 (Real.exp 1) (f i) ≠ wordAt 3 1 (Real.exp 1) (f i + 1) := by
    have hi' := (mem_Ico.mp hi).1
    simpa [f, hi'] using Classical.choose_spec (hchoose i hi')
  rw [← Nat.card_Ico]
  refine card_le_card_of_injOn f ?_ ?_
  · intro i hi
    obtain ⟨_, hfi, hw⟩ := hf i hi
    have hle : 2 ^ (i + 1) ≤ N :=
      ((Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mpr (mem_Ico.mp hi).2).trans
        (Nat.pow_log_le_self 2 hN)
    exact mem_filter.mpr ⟨mem_range.mpr (by omega), hw⟩
  · intro i hi j hj hEq
    by_contra! hn
    rcases lt_or_gt_of_ne hn with hlt | hlt
    · have hle := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mpr (show i + 1 ≤ j by omega)
      have hp := (hf i hi).2.1
      have hq := (hf j hj).1
      omega
    · have hle := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mpr (show j + 1 ≤ i by omega)
      have hp := (hf j hj).2.1
      have hq := (hf i hi).1
      omega

end Pade

private theorem pair_orbit_even_count {v : ℕ → ℝ} {p q : ℝ}
    (h : ∀ n, v (2 * n) = p ∧ v (2 * n + 1) = q) (a c : ℝ) (m : ℕ) :
    ((range (2 * m)).filter (fun n => a ≤ v n ∧ v n < c)).card =
      m * ((if a ≤ p ∧ p < c then 1 else 0) + (if a ≤ q ∧ q < c then 1 else 0)) := by
  simp only [card_filter]
  induction m with
  | zero => simp
  | succ m ih =>
    rw [show 2 * (m + 1) = (2 * m + 1) + 1 by omega,
      sum_range_succ, sum_range_succ, ih, (h m).1, (h m).2, Nat.add_mul]
    omega

private theorem discrepancy_of_pair_orbit {b m : ℕ} (hm : 0 < m) (x : ℝ) {p q : ℝ}
    (hp : 0 ≤ p) (hpq : p < q) (hq : q < 1) (hd : q - p ≤ 1 / 2)
    (h : (∀ n, shift b x (2 * n) = p ∧ shift b x (2 * n + 1) = q) ∨
      (∀ n, shift b x (2 * n) = q ∧ shift b x (2 * n + 1) = p)) :
    radixDiscrepancy b x (2 * m) = 1 - (q - p) := by
  have hf (a c : ℝ) : frequency (shift b x) a c (2 * m) =
      ((if a ≤ p ∧ p < c then 1 else 0) + (if a ≤ q ∧ q < c then 1 else 0)) / 2 := by
    unfold frequency
    have hcount : ((range (2 * m)).filter (fun n => a ≤ shift b x n ∧ shift b x n < c)).card =
        m * ((if a ≤ p ∧ p < c then 1 else 0) + (if a ≤ q ∧ q < c then 1 else 0)) := by
      rcases h with h | h
      · exact pair_orbit_even_count h a c m
      · rw [pair_orbit_even_count h, add_comm]
    rw [hcount]
    have hm' : (m : ℝ) ≠ 0 := by positivity
    push_cast
    split_ifs <;> field_simp
  apply le_antisymm
  · apply csSup_le
    · exact ⟨_, 0, 1, le_rfl, zero_lt_one, le_rfl, rfl⟩
    · rintro _ ⟨a, c, ha, hac, hc, rfl⟩
      rw [hf]
      apply abs_le.mpr
      split_ifs with h₁ h₂ h₂
      · norm_num
        constructor <;> linarith [h₁.1, h₂.2]
      · norm_num
        constructor <;> linarith
      · norm_num
        constructor <;> linarith
      · norm_num
        push Not at h₁ h₂
        by_cases ha₁ : a ≤ p
        · have hc₁ := h₁ ha₁
          constructor <;> linarith
        · by_cases ha₂ : a ≤ q
          · have hc₂ := h₂ ha₂
            constructor <;> linarith
          · constructor <;> linarith
  · apply le_of_forall_pos_le_add
    intro ε hε
    let t := min (1 - q) ε
    have ht : 0 < t := lt_min (by linarith) hε
    have ht₁ : t ≤ 1 - q := min_le_left _ _
    have ht₂ : t ≤ ε := min_le_right _ _
    have hl := DigitMassTransfer.interval_le_radixDiscrepancy b x (2 * m)
      (a := p) (c := q + t) hp (by linarith) (by linarith)
    rw [hf, ite_eq_left ⟨le_rfl, by linarith⟩, ite_eq_left ⟨hpq.le, by linarith⟩] at hl
    norm_num at hl
    have hh := (le_abs_self (1 - (q + t - p))).trans hl
    linarith

/-- The given rational witness and its complementary translate both attain the sharp value
at every positive even prefix length. -/
theorem universal_pair_discrepancy_sharp {b m : ℕ} (hb : 2 ≤ b) (hm : 0 < m) :
    let x : ℝ := 1 / ((b : ℝ) ^ 2 - 1)
    radixDiscrepancy b x (2 * m) = (b : ℝ) / ((b : ℝ) + 1) ∧
      radixDiscrepancy b (x + 1 / ((b : ℝ) + 1)) (2 * m) = (b : ℝ) / ((b : ℝ) + 1) := by
  intro p
  let B : ℝ := b
  let q := B / (B ^ 2 - 1)
  have hB : (2 : ℝ) ≤ B := by dsimp [B]; exact_mod_cast hb
  have hD : 0 < B ^ 2 - 1 := by nlinarith
  have hp : 0 ≤ p := div_nonneg zero_le_one hD.le
  have hpq : p < q := div_lt_div_of_pos_right (by linarith) hD
  have hq : q < 1 := (div_lt_one hD).mpr (by nlinarith)
  have hq' : q = p + 1 / (B + 1) := by
    dsimp [p, q]
    change B / (B ^ 2 - 1) = 1 / (B ^ 2 - 1) + 1 / (B + 1)
    field_simp [hD.ne', show B + 1 ≠ 0 by linarith]
    ring
  have hpstep : Int.fract (B * p) = q := by
    rw [show B * p = q by dsimp [p, q]; ring,
      Int.fract_eq_self.mpr ⟨hp.trans hpq.le, hq⟩]
  have hqstep : Int.fract (B * q) = p := by
    have he : B * q = p + 1 := by
      dsimp [p, q]
      change B * (B / _) = 1 / (B ^ 2 - 1) + 1
      field_simp
      ring
    rw [he, Int.fract_add_one, Int.fract_eq_self.mpr ⟨hp, hpq.trans hq⟩]
  have ho (n : ℕ) : (shift b p (2 * n) = p ∧ shift b p (2 * n + 1) = q) ∧
      (shift b q (2 * n) = q ∧ shift b q (2 * n + 1) = p) := by
    induction n with
    | zero =>
      have h₁ : shift b p 0 = p := by simpa [shift] using Int.fract_eq_self.mpr ⟨hp, hpq.trans hq⟩
      have h₂ : shift b q 0 = q := by simpa [shift] using Int.fract_eq_self.mpr ⟨hp.trans hpq.le, hq⟩
      exact ⟨⟨h₁, by rw [Nat.mul_zero, shift_step, h₁]; exact hpstep⟩,
        ⟨h₂, by rw [Nat.mul_zero, shift_step, h₂]; exact hqstep⟩⟩
    | succ n ih =>
      rw [show 2 * (n + 1) = (2 * n + 1) + 1 by omega]
      change Int.fract ((b : ℝ) * p) = q at hpstep
      change Int.fract ((b : ℝ) * q) = p at hqstep
      simp only [shift_step, ih.1.1, ih.2.1, hpstep, hqstep, and_self]
  have hgap : q - p ≤ 1 / 2 := by
    rw [hq']
    have hh : (1 : ℝ) / (B + 1) ≤ 1 / 2 :=
      one_div_le_one_div_of_le (by norm_num) (by linarith)
    linarith
  have hl := discrepancy_of_pair_orbit hm p hp hpq hq hgap (Or.inl (fun n => (ho n).1))
  have hr := discrepancy_of_pair_orbit hm q hp hpq hq hgap (Or.inr (fun n => (ho n).2))
  have hv : 1 - (q - p) = B / (B + 1) := by
    rw [hq']
    field_simp [show B + 1 ≠ 0 by linarith]
    ring
  exact ⟨hl.trans hv, hq' ▸ hr.trans hv⟩

section PairBound

private theorem discrepancy_concentration {b N : ℕ} (hN : 0 < N) (x δ : ℝ)
    (hbad : 1 - δ + 1 / (N : ℝ) < radixDiscrepancy b x N) :
    ∃ (a w : ℝ) (v : ℕ → ℝ), 0 ≤ w ∧ w < δ ∧
      (∀ n, ∃ z : ℤ, v n = (b : ℝ) ^ n * x - z) ∧
      (1 - δ + w) * (N : ℝ) + 1 <
        (((range N).filter fun i => a ≤ v i ∧ v i < a + w).card : ℝ) := by
  classical
  let L := 1 - δ + 1 / (N : ℝ)
  have hEx : ∃ a c : ℝ, 0 ≤ a ∧ a < c ∧ c ≤ 1 ∧
      L < |frequency (shift b x) a c N - (c - a)| := by
    by_contra! h
    apply (not_le_of_gt hbad)
    apply csSup_le
    · exact ⟨_, 0, 1, le_rfl, zero_lt_one, le_rfl, rfl⟩
    · rintro _ ⟨a, c, ha, hac, hc, rfl⟩
      exact h a c ha hac hc
  obtain ⟨a, c, ha, hac, hc, hI⟩ := hEx
  let f := frequency (shift b x) a c N
  have hNp : (0 : ℝ) < N := by positivity
  have hFreq := frequency_bounds (shift b x) a c N
  have hδ' : (0 : ℝ) < 1 / (N : ℝ) := by positivity
  have hcards : f = (((range N).filter fun i => a ≤ shift b x i ∧ shift b x i < c).card : ℝ) / N := rfl
  rcases lt_abs.mp hI with hI | hI
  · change L < f - (c - a) at hI
    refine ⟨a, c - a, shift b x, sub_nonneg.mpr hac.le, ?_, ?_, ?_⟩
    · dsimp [L] at hI
      linarith [hFreq.2]
    · intro n
      exact ⟨⌊(b : ℝ) ^ n * x⌋, rfl⟩
    · have hv : a + (c - a) = c := by ring
      rw [hv]
      have hh : 1 - δ + (c - a) + 1 / (N : ℝ) < f := by dsimp [L] at hI; linarith
      have hh' := mul_lt_mul_of_pos_right hh hNp
      rw [hcards, div_mul_cancel₀ _ hNp.ne', add_mul, div_mul_cancel₀ _ hNp.ne'] at hh'
      exact hh'
  · change L < -(f - (c - a)) at hI
    let v (n : ℕ) := if shift b x n < a then shift b x n + 1 else shift b x n
    have hvol : 0 ≤ 1 + a - c := by linarith
    have hwidth : 1 + a - c < δ := by dsimp [L] at hI; linarith [hFreq.1]
    refine ⟨c, 1 + a - c, v, hvol, hwidth, ?_, ?_⟩
    · intro n
      dsimp [v]
      split_ifs
      · exact ⟨⌊(b : ℝ) ^ n * x⌋ - 1, by rw [shift, Int.fract]; push_cast; ring⟩
      · exact ⟨⌊(b : ℝ) ^ n * x⌋, rfl⟩
    · have hpred (i : ℕ) : (c ≤ v i ∧ v i < c + (1 + a - c)) ↔
          ¬ (a ≤ shift b x i ∧ shift b x i < c) := by
        have hu := shift_bounds b x i
        unfold v
        split_ifs with h
        · constructor
          · intro _ hs
            linarith [hs.1]
          · intro _
            exact ⟨by linarith [hu.1], by linarith⟩
        · constructor
          · intro hv hs
            linarith [hv.1, hs.2]
          · intro h
            push Not at h
            exact ⟨h (not_lt.mp ‹¬shift b x i < a›), by linarith [hu.2]⟩
      have hc' := card_filter_add_card_filter_not (s := range N) (fun i => a ≤ shift b x i ∧ shift b x i < c)
      have hf : (f * (N : ℝ)) +
          (((range N).filter (fun i => c ≤ v i ∧ v i < c + (1 + a - c))).card : ℝ) = N := by
        rw [hcards, div_mul_cancel₀ _ hNp.ne']
        simp_rw [hpred]
        exact_mod_cast (hc'.trans (card_range N))
      have hh : 1 - δ + (1 + a - c) + 1 / (N : ℝ) < 1 - f := by dsimp [L] at hI; linarith
      have hh' := mul_lt_mul_of_pos_right hh hNp
      rw [add_mul, div_mul_cancel₀ _ hNp.ne', sub_mul, one_mul] at hh'
      linarith

private theorem complementary_sign_lift (b n : ℕ) :
    let δ := 1 / ((b : ℝ) + 1)
    ∃ z : ℤ, (b : ℝ) ^ n * δ = z + (-1 : ℝ) ^ n * δ := by
  intro δ
  have hB : (b : ℝ) + 1 ≠ 0 := by positivity
  have hδ : (b : ℝ) * δ = 1 - δ := by
    dsimp [δ]
    field_simp
    ring
  induction n with
  | zero => exact ⟨0, by simp⟩
  | succ n ih =>
    obtain ⟨t, ht⟩ := ih
    refine ⟨(b : ℤ) * t + (-1 : ℤ) ^ n, ?_⟩
    rw [pow_succ, show (b : ℝ)^n * b * δ = (b : ℝ) * ((b : ℝ)^n * δ) by ring, ht,
      pow_succ]
    push_cast
    linear_combination (-1 : ℝ) ^ n * hδ

private theorem pair_short_arcs_no_adjacent {b : ℕ} (hb : 3 ≤ b) (x : ℝ)
    (v u : ℕ → ℝ) (a c w t : ℝ)
    (hw : w < 1 / ((b : ℝ) + 1)) (ht : t < 1 / ((b : ℝ) + 1))
    (hv : ∀ n, ∃ z : ℤ, v n = (b : ℝ) ^ n * x - z)
    (hu : ∀ n, ∃ z : ℤ, u n = (b : ℝ) ^ n * (x + 1 / ((b : ℝ) + 1)) - z)
    (n : ℕ)
    (h₀ : (a ≤ v n ∧ v n < a + w) ∧ (c ≤ u n ∧ u n < c + t))
    (h₁ : (a ≤ v (n + 1) ∧ v (n + 1) < a + w) ∧ (c ≤ u (n + 1) ∧ u (n + 1) < c + t)) :
    False := by
  let δ := 1 / ((b : ℝ) + 1)
  have hBp : (0 : ℝ) < (b : ℝ) + 1 := by positivity
  have hδ : 0 < δ := one_div_pos.mpr hBp
  have hbR : (3 : ℝ) ≤ b := by exact_mod_cast hb
  have hδ₄ : 4 * δ ≤ 1 := by dsimp [δ]; rw [mul_one_div, div_le_one hBp]; linarith
  obtain ⟨i, hi⟩ := hv n
  obtain ⟨j, hj⟩ := hu n
  obtain ⟨i', hi'⟩ := hv (n + 1)
  obtain ⟨j', hj'⟩ := hu (n + 1)
  obtain ⟨z, hz⟩ := complementary_sign_lift b n
  obtain ⟨z', hz'⟩ := complementary_sign_lift b (n + 1)
  let e := z' - j' + i' - (z - j + i)
  let Δ := u (n + 1) - v (n + 1) - (u n - v n)
  have hΔ : Δ = (e : ℝ) - 2 * (-1 : ℝ) ^ n * δ := by
    change (b : ℝ)^n * δ = _ at hz
    change (b : ℝ)^(n+1) * δ = _ at hz'
    rw [pow_succ (-1 : ℝ) n] at hz'
    dsimp [Δ, e]
    change u n = (b : ℝ)^n * (x + δ) - j at hj
    change u (n+1) = (b : ℝ)^(n+1) * (x + δ) - j' at hj'
    push_cast
    linear_combination hj' - hi' - hj + hi + hz' - hz
  have hlow : -(2 * δ) < Δ := by dsimp [Δ]; linarith [h₀.1.1, h₀.1.2, h₀.2.1, h₀.2.2,
    h₁.1.1, h₁.1.2, h₁.2.1, h₁.2.2]
  have hhigh : Δ < 2 * δ := by dsimp [Δ]; linarith [h₀.1.1, h₀.1.2, h₀.2.1, h₀.2.2,
    h₁.1.1, h₁.1.2, h₁.2.1, h₁.2.2]
  have hx (r : ℤ) (hl : (0 : ℝ) < (r : ℝ)) (hh : (r : ℝ) < 1) : False := by
    have hl' : 0 < r := by exact_mod_cast hl
    have hh' : r < 1 := by exact_mod_cast hh
    omega
  rcases Nat.even_or_odd n with h | h
  · rw [h.neg_one_pow, mul_one] at hΔ
    exact hx e (by linarith) (by linarith)
  · rw [h.neg_one_pow, mul_neg_one] at hΔ
    exact hx (-e) (by push_cast; linarith) (by push_cast; linarith)

/-- The complementary pair bound in bases at least three. -/
theorem universal_pair_discrepancy_le_of_three_le {b N : ℕ} (hb : 3 ≤ b) (hN : 0 < N) (x : ℝ) :
    min (radixDiscrepancy b x N) (radixDiscrepancy b (x + 1 / ((b : ℝ) + 1)) N) ≤
      (b : ℝ) / ((b : ℝ) + 1) + 1 / (N : ℝ) := by
  classical
  let δ := 1 / ((b : ℝ) + 1)
  have hB : (0 : ℝ) < (b : ℝ) + 1 := by positivity
  have he : (b : ℝ) / ((b : ℝ) + 1) = 1 - δ := by dsimp [δ]; field_simp; ring
  rw [he]
  by_contra! h
  obtain ⟨a, w, v, hw₀, hw, hv, hA⟩ := discrepancy_concentration hN x δ (h.trans_le (min_le_left _ _))
  obtain ⟨c, t, u, ht₀, ht, hu, hB'⟩ := discrepancy_concentration hN (x + δ) δ (h.trans_le (min_le_right _ _))
  let A := (range N).filter fun i => a ≤ v i ∧ v i < a + w
  let B := (range N).filter fun i => c ≤ u i ∧ u i < c + t
  have hs : 2 * (A ∩ B).card ≤ N + 1 := by
    apply half_sep _ _ ((inter_subset_left).trans (filter_subset _ _))
    intro n hn hn'
    obtain ⟨hl, hr⟩ := mem_inter.mp hn
    obtain ⟨hl', hr'⟩ := mem_inter.mp hn'
    exact pair_short_arcs_no_adjacent hb x v u a c w t hw ht hv hu n
      ⟨(mem_filter.mp hl).2, (mem_filter.mp hr).2⟩
      ⟨(mem_filter.mp hl').2, (mem_filter.mp hr').2⟩
  have hi := card_union_add_card_inter A B
  have hu' := card_le_card (union_subset (filter_subset _ _) (filter_subset _ _) : A ∪ B ⊆ range N)
  rw [card_range] at hu'
  have hcard : (A.card : ℝ) + B.card ≤ (3 * (N : ℝ) + 1) / 2 := by
    have h : 2 * (A.card + B.card) ≤ 3 * N + 1 := by omega
    have hR : (2 : ℝ) * ((A.card : ℝ) + B.card) ≤ 3 * N + 1 := by exact_mod_cast h
    linarith
  have hδ : δ ≤ 1 / 4 := by
    apply one_div_le_one_div_of_le (by norm_num)
    have hb' : (3 : ℝ) ≤ b := by exact_mod_cast hb
    linarith
  change (1 - δ + w) * (N : ℝ) + 1 < A.card at hA
  change (1 - δ + t) * (N : ℝ) + 1 < B.card at hB'
  have hN' : (0 : ℝ) < N := by positivity
  nlinarith [mul_nonneg hw₀ hN'.le, mul_nonneg ht₀ hN'.le, mul_nonneg (sub_nonneg.mpr hδ) hN'.le]

private theorem count_without_triples {P : ℕ → Prop} [DecidablePred P] (N : ℕ)
    (h : ∀ i, ¬ (P i ∧ P (i + 1) ∧ P (i + 2))) :
    3 * ((range N).filter P).card ≤ 2 * N + 2 := by
  induction N using Nat.strong_induction_on with
  | ind N ih =>
    rcases N with _ | _ | _ | N
    · simp
    · have ht := card_filter_le (range 1) P
      rw [card_range] at ht
      change 3 * ((range 1).filter P).card ≤ _
      omega
    · have ht := card_filter_le (range 2) P
      rw [card_range] at ht
      change 3 * ((range 2).filter P).card ≤ _
      omega
    have ht := ih N (by omega)
    simp only [card_filter, sum_range_succ] at ht ⊢
    have ht' := h N
    by_cases h0 : P N <;> by_cases h1 : P (N + 1) <;> by_cases h2 : P (N + 2) <;>
      simp_all <;> omega

private theorem lifted_step {b : ℕ} {x : ℝ} {v : ℕ → ℝ}
    (hv : ∀ i, ∃ z : ℤ, v i = (b : ℝ) ^ i * x - z) (i : ℕ) :
    ∃ z : ℤ, (b : ℝ) * v i - v (i + 1) = z := by
  obtain ⟨k, hk⟩ := hv i
  obtain ⟨l, hl⟩ := hv (i + 1)
  refine ⟨l - (b : ℤ) * k, ?_⟩
  rw [hk, hl, pow_succ]
  push_cast
  ring

private theorem lifted_fract {b : ℕ} {x : ℝ} {v : ℕ → ℝ}
    (hv : ∀ i, ∃ z : ℤ, v i = (b : ℝ) ^ i * x - z) (i : ℕ) (z : ℤ) :
    Int.fract (v i - (z : ℝ)) = shift b x i := by
  obtain ⟨k, hk⟩ := hv i
  rw [Int.fract_sub_intCast, hk, Int.fract_sub_intCast]
  rfl

private theorem band_forward {r : ℝ} (hl : -(1 / 2) < r) (hr : r < 1 / 2)
    (h : 1 / 4 ≤ Int.fract r ∧ Int.fract r < 1 / 2) : 1 / 4 ≤ r := by
  by_cases h0 : 0 ≤ r
  · rw [Int.fract_eq_self.mpr ⟨h0, by linarith⟩] at h
    exact h.1
  · have he : Int.fract r = r + 1 := by
      rw [← Int.fract_add_one]
      exact Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩
    rw [he] at h
    linarith [h.2]

private theorem band_backward {r : ℝ} (hl : -(1 / 2) < r) (hr : r < 1 / 2)
    (h : 1 / 2 ≤ Int.fract r ∧ Int.fract r < 3 / 4) : r < -(1 / 4) := by
  by_cases h0 : 0 ≤ r
  · rw [Int.fract_eq_self.mpr ⟨h0, by linarith⟩] at h
    linarith [h.1]
  · have he : Int.fract r = r + 1 := by
      rw [← Int.fract_add_one]
      exact Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩
    rw [he] at h
    linarith [h.2]

private def forwardBand (x : ℝ) (n : ℕ) : Prop :=
  1 / 4 ≤ shift 2 x n ∧ shift 2 x n < 1 / 2

private def backwardBand (x : ℝ) (n : ℕ) : Prop :=
  1 / 2 ≤ shift 2 x n ∧ shift 2 x n < 3 / 4

private noncomputable instance (x : ℝ) (n : ℕ) : Decidable (forwardBand x n) :=
  inferInstanceAs (Decidable (1 / 4 ≤ shift 2 x n ∧ shift 2 x n < 1 / 2))

private noncomputable instance (x : ℝ) (n : ℕ) : Decidable (backwardBand x n) :=
  inferInstanceAs (Decidable (1 / 2 ≤ shift 2 x n ∧ shift 2 x n < 3 / 4))

private theorem binary_arc_bands (x : ℝ) (v : ℕ → ℝ) (a w : ℝ)
    (hw : w < 1 / 3) (hv : ∀ i, ∃ z : ℤ, v i = (2 : ℝ) ^ i * x - z)
    (n : ℕ) (h : ∀ i ≤ 2, a ≤ v (n + i) ∧ v (n + i) < a + w) :
    let P := fun i => a ≤ v i ∧ v i < a + w
    ((∀ i, P i → ¬ forwardBand x i) ∨ (∀ i, P i → ¬ backwardBand x i)) ∧
      (w < 1 / 6 → ∀ i, P i → ¬ forwardBand x i ∧ ¬ backwardBand x i) := by
  intro P
  obtain ⟨z, hz⟩ := radix_short_arc_lift_bound (fun i => v (n + i)) (b := 2) (a := a)
    (width := w) (r := 2) (by norm_num) (by decide) (by linarith)
    (fun i hi => ⟨(h i hi).1, (h i hi).2.le⟩)
    (fun i _ => by simpa [Nat.add_assoc] using lifted_step hv (n + i))
  norm_num at hz
  have h0 := h 0 (by decide)
  rw [Nat.add_zero] at h0
  have hr (i : ℕ) (hi : P i) :
      -(4 * w / 3) ≤ v i - (z : ℝ) ∧ v i - (z : ℝ) ≤ 4 * w / 3 := by
    have ha : |v n - (z : ℝ)| ≤ w / 3 := by linarith
    have hh := abs_le.mp ha
    change a ≤ v i ∧ v i < a + w at hi
    constructor <;> linarith [h0.1, h0.2, hi.1, hi.2, hh.1, hh.2]
  have hf (i : ℕ) (hi : P i) (ht : forwardBand x i) : 1 / 4 ≤ v i - (z : ℝ) := by
    have hr' := hr i hi
    apply band_forward (by linarith [hr'.1]) (by linarith [hr'.2])
    rw [lifted_fract hv i z]
    exact ht
  have hb (i : ℕ) (hi : P i) (ht : backwardBand x i) : v i - (z : ℝ) < -(1 / 4) := by
    have hr' := hr i hi
    apply band_backward (by linarith [hr'.1]) (by linarith [hr'.2])
    rw [lifted_fract hv i z]
    exact ht
  constructor
  · by_cases hex : ∃ i, P i ∧ forwardBand x i
    · right
      obtain ⟨i, hi, ht⟩ := hex
      intro j hj hj'
      have hf' := hf i hi ht
      have hb' := hb j hj hj'
      change a ≤ v i ∧ v i < a + w at hi
      change a ≤ v j ∧ v j < a + w at hj
      linarith [hi.2, hj.1]
    · exact Or.inl (fun i hi ht => hex ⟨i, hi, ht⟩)
  · intro hwidth i hi
    have hr' := hr i hi
    exact ⟨fun ht => by linarith [hf i hi ht, hr'.2], fun ht => by linarith [hb i hi ht, hr'.1]⟩

private theorem binary_bit_word (x : ℝ) (n : ℕ) :
    binaryBit x n = decide (wordAt 2 1 x n ≠ 0) := by
  rw [binaryBit, decide_eq_decide]
  simpa only [not_lt, Nat.cast_ofNat] using (not_congr (digit_zero_iff (by decide : 2 ≤ 2) x n)).symm

private theorem binary_band_counts (x : ℝ) (N : ℕ) :
    let A := ((range N).filter (fun i => 1 / 4 ≤ shift 2 x i ∧ shift 2 x i < 1 / 2)).card
    let B := ((range N).filter (fun i => 1 / 2 ≤ shift 2 x i ∧ shift 2 x i < 3 / 4)).card
    ClassicalDigitObstructions.binaryTransitions x N = A + B ∧ |(A : ℤ) - B| ≤ 1 := by
  classical
  intro A B
  have hT (i : ℕ) : ClassicalDigitObstructions.binaryTransition x i =
      (if 1 / 4 ≤ shift 2 x i ∧ shift 2 x i < 3 / 4 then 1 else 0) := by
    have h := transition_iff_bits x i
    rw [binary_bit_word, binary_bit_word, ne_eq, decide_eq_decide] at h
    have h₀ : wordAt 2 1 x i < 2 := wordAt_lt (by decide : 1 ≤ 2) 1 x i
    have h₁ : wordAt 2 1 x (i + 1) < 2 := wordAt_lt (by decide : 1 ≤ 2) 1 x (i + 1)
    unfold ClassicalDigitObstructions.binaryTransition
    have hh : wordAt 2 1 x i ≠ wordAt 2 1 x (i + 1) ↔
        (1 / 4 ≤ shift 2 x i ∧ shift 2 x i < 3 / 4) := by
      rw [h]
      omega
    simp only [hh]
  have hsplit (i : ℕ) :
      (if 1 / 4 ≤ shift 2 x i ∧ shift 2 x i < 3 / 4 then 1 else 0 : ℕ) =
      (if 1 / 4 ≤ shift 2 x i ∧ shift 2 x i < 1 / 2 then 1 else 0) +
      (if 1 / 2 ≤ shift 2 x i ∧ shift 2 x i < 3 / 4 then 1 else 0) := by
    by_cases h₁ : shift 2 x i < 1 / 4
    · have h₁' : ¬ (1 : ℝ) / 4 ≤ shift 2 x i := not_le.mpr h₁
      have h₂' : ¬ (1 : ℝ) / 2 ≤ shift 2 x i := by linarith
      simp only [h₁', h₂', false_and, ite_false, add_zero]
    · have h₁' : (1 : ℝ) / 4 ≤ shift 2 x i := le_of_not_gt h₁
      by_cases h₂ : shift 2 x i < 1 / 2
      · have h₂' : ¬ (1 : ℝ) / 2 ≤ shift 2 x i := not_le.mpr h₂
        have h₃ : shift 2 x i < 3 / 4 := by linarith
        simp only [h₁', h₂, h₂', h₃, and_self, false_and, ite_true, ite_false, add_zero]
      · have h₂' : (1 : ℝ) / 2 ≤ shift 2 x i := le_of_not_gt h₂
        simp only [h₁', h₂, h₂', true_and, and_false, ite_false, zero_add]
  constructor
  · unfold ClassicalDigitObstructions.binaryTransitions
    simp_rw [hT, hsplit, sum_add_distrib, sum_boole]
    rfl
  · let bit (i : ℕ) : ℤ := if 1 / 2 ≤ shift 2 x i then 1 else 0
    have he (i : ℕ) :
        (if 1 / 4 ≤ shift 2 x i ∧ shift 2 x i < 1 / 2 then 1 else 0 : ℤ) -
        (if 1 / 2 ≤ shift 2 x i ∧ shift 2 x i < 3 / 4 then 1 else 0) = bit (i + 1) - bit i := by
      unfold bit
      rw [binary_shift_step]
      by_cases h : shift 2 x i < 1 / 2
      · rw [ite_eq_left h]
        have h' : ¬ 1 / 2 ≤ shift 2 x i := not_le.mpr h
        have hh : 1 / 2 ≤ 2 * shift 2 x i ↔ 1 / 4 ≤ shift 2 x i := by
          constructor <;> intro hl <;> linarith
        simp only [h, h', hh, and_true, false_and, ite_eq_right, not_false_eq_true, sub_zero]
      · rw [ite_eq_right h]
        have h' : 1 / 2 ≤ shift 2 x i := le_of_not_gt h
        have hh : 1 / 2 ≤ 2 * shift 2 x i - 1 ↔ ¬ shift 2 x i < 3 / 4 := by
          constructor <;> intro h <;> linarith
        simp only [h, h', hh, true_and, and_false, ite_eq_right, not_false_eq_true, ite_eq_left]
        split_ifs <;> decide
    have hS := sum_congr rfl (fun i (_ : i ∈ range N) => he i)
    rw [sum_sub_distrib, sum_boole, sum_boole, sum_range_sub] at hS
    change (A : ℤ) - B = bit N - bit 0 at hS
    rw [hS, abs_le]
    dsimp [bit]
    split_ifs <;> decide

private theorem card_add_of_disjoint_predicates {P Q : ℕ → Prop} [DecidablePred P] [DecidablePred Q]
    (N : ℕ) (h : ∀ i, P i → ¬ Q i) :
    ((range N).filter P).card + ((range N).filter Q).card ≤ N := by
  have hd : Disjoint ((range N).filter P) ((range N).filter Q) :=
    disjoint_left.mpr fun i hp hq => h i (mem_filter.mp hp).2 (mem_filter.mp hq).2
  rw [← card_union_of_disjoint hd]
  exact (card_le_card (union_subset (filter_subset _ _) (filter_subset _ _))).trans_eq (card_range N)

private theorem binary_bound_from_transitions (x : ℝ) (N : ℕ) (hN : 0 < N)
    (hT : N ≤ 3 * ClassicalDigitObstructions.binaryTransitions x N + 1) :
    binaryDiscrepancy x N ≤ 2 / 3 + 1 / (N : ℝ) := by
  classical
  by_contra! h
  obtain ⟨a, w, v, hw0, hw, hv, hcard⟩ := discrepancy_concentration (b := 2) hN x (1 / 3)
    (by
      change _ < binaryDiscrepancy x N
      convert h using 1
      ring)
  let P (i : ℕ) := a ≤ v i ∧ v i < a + w
  let F := ((range N).filter P).card
  let A := ((range N).filter (forwardBand x)).card
  let B := ((range N).filter (backwardBand x)).card
  change (1 - 1 / 3 + w) * (N : ℝ) + 1 < F at hcard
  have hN' : (0 : ℝ) < N := by positivity
  have htr : ∃ i, P i ∧ P (i + 1) ∧ P (i + 2) := by
    by_contra hn
    have hh := count_without_triples (P := P) N (fun i hi => hn ⟨i, hi⟩)
    have hh' : 3 * (F : ℝ) ≤ 2 * (N : ℝ) + 2 := by exact_mod_cast hh
    nlinarith [mul_nonneg hw0 hN'.le]
  obtain ⟨i, hi0, hi1, hi2⟩ := htr
  have hi (j : ℕ) (hj : j ≤ 2) : a ≤ v (i + j) ∧ v (i + j) < a + w := by
    interval_cases j
    · simpa using hi0
    · exact hi1
    · exact hi2
  obtain ⟨hmiss, hsmall⟩ := binary_arc_bands x v a w hw hv i hi
  have hC := binary_band_counts x N
  change ClassicalDigitObstructions.binaryTransitions x N = A + B ∧ |(A : ℤ) - B| ≤ 1 at hC
  rw [hC.1] at hT
  have hhT : (N : ℝ) ≤ 3 * ((A : ℝ) + B) + 1 := by exact_mod_cast hT
  have hhC : |(A : ℝ) - B| ≤ 1 := by exact_mod_cast hC.2
  by_cases hwidth : w < 1 / 6
  · have hdis := card_add_of_disjoint_predicates (P := P)
      (Q := fun i => forwardBand x i ∨ backwardBand x i) N (fun j hj ht => by
        rcases ht with ht | ht
        · exact (hsmall hwidth j hj).1 ht
        · exact (hsmall hwidth j hj).2 ht)
    rw [filter_or, card_union_of_disjoint] at hdis
    · change F + (A + B) ≤ N at hdis
      have hdis' : (F : ℝ) + ((A : ℝ) + B) ≤ N := by exact_mod_cast hdis
      nlinarith [mul_nonneg hw0 hN'.le]
    · apply disjoint_left.mpr
      intro j hj hj'
      have h₁ := (mem_filter.mp hj).2
      have h₂ := (mem_filter.mp hj').2
      exact (not_le.mpr h₁.2) h₂.1
  · have hl : (1 / 6 : ℝ) * N ≤ w * N :=
      mul_le_mul_of_nonneg_right (le_of_not_gt hwidth) hN'.le
    rcases hmiss with hmiss | hmiss
    · have hdis : F + A ≤ N := card_add_of_disjoint_predicates N hmiss
      have hdis' : (F : ℝ) + A ≤ N := by exact_mod_cast hdis
      nlinarith [(abs_le.mp hhC).1]
    · have hdis : F + B ≤ N := card_add_of_disjoint_predicates N hmiss
      have hdis' : (F : ℝ) + B ≤ N := by exact_mod_cast hdis
      nlinarith [(abs_le.mp hhC).2]

/-- A base-`b` complementary pair has finite-prefix discrepancy at most
`b/(b+1) + 1/N` in at least one coordinate. -/
theorem universal_pair_discrepancy_le {b N : ℕ} (hb : 2 ≤ b) (hN : 0 < N) (x : ℝ) :
    min (radixDiscrepancy b x N) (radixDiscrepancy b (x + 1 / ((b : ℝ) + 1)) N) ≤
      (b : ℝ) / ((b : ℝ) + 1) + 1 / (N : ℝ) := by
  by_cases h : 3 ≤ b
  · exact universal_pair_discrepancy_le_of_three_le h hN x
  · have hb' : b = 2 := by omega
    subst b
    norm_num only [Nat.cast_ofNat, show (2 : ℝ) + 1 = 3 by norm_num]
    have hT := (ClassicalDigitObstructions.binary_pair_transition_coboundary x N).2.2
    by_cases hx : N ≤ 3 * ClassicalDigitObstructions.binaryTransitions x N + 1
    · exact (min_le_left _ _).trans (binary_bound_from_transitions x N hN hx)
    · have hy : N ≤ 3 * ClassicalDigitObstructions.binaryTransitions (x + 1 / 3) N + 1 := by omega
      exact (min_le_right _ _).trans (binary_bound_from_transitions _ N hN hy)

/-- The lower limiting discrepancy of at least one member of a complementary pair
is at most `b/(b+1)`. -/
theorem universal_pair_liminf_discrepancy_le {b : ℕ} (hb : 2 ≤ b) (x : ℝ) :
    min (liminf (radixDiscrepancy b x) atTop)
      (liminf (radixDiscrepancy b (x + 1 / ((b : ℝ) + 1))) atTop) ≤ (b : ℝ) / ((b : ℝ) + 1) := by
  let y := x + 1 / ((b : ℝ) + 1)
  let L := (b : ℝ) / ((b : ℝ) + 1)
  have hn (z : ℝ) (N : ℕ) : 0 ≤ radixDiscrepancy b z N :=
    (abs_nonneg _).trans (DigitMassTransfer.interval_le_radixDiscrepancy b z N
      (a := 0) (c := 1) le_rfl zero_lt_one le_rfl)
  by_contra! h
  obtain ⟨c, hc, h'⟩ := exists_between h
  have h₁ := eventually_lt_of_lt_liminf (h'.trans_le (min_le_left _ _))
    (isBoundedUnder_of_eventually_ge (.of_forall (hn x)))
  have h₂ := eventually_lt_of_lt_liminf (h'.trans_le (min_le_right _ _))
    (isBoundedUnder_of_eventually_ge (.of_forall (hn y)))
  have hsmall := (tendsto_one_div_atTop_nhds_zero_nat (𝕜 := ℝ)).eventually_lt_const
    (show 0 < c - L by linarith)
  obtain ⟨N, hx, hy, hε, hN⟩ := (h₁.and (h₂.and (hsmall.and (eventually_gt_atTop 0)))).exists
  have hp := universal_pair_discrepancy_le hb hN x
  change min (radixDiscrepancy b x N) (radixDiscrepancy b y N) ≤ L + 1 / (N : ℝ) at hp
  linarith [lt_min hx hy]

end PairBound

end NormalityChecker.ComplementaryRadixBounds
