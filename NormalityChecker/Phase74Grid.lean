module

public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Analysis.SpecialFunctions.Sqrt
public import Mathlib.Algebra.Order.Chebyshev
public import Mathlib.Data.Int.Interval
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Algebra.BigOperators.Field

@[expose] public section

/-!
# Phase 74 · A3 grid transfer

Kernel statement of the A3 "shrinking-window" implication: from a displacement
`QY ≡ QX + δ (mod Q)` with `X = fract z`, a grid value outside the explicitly
allowed residue set forces a genuine ternary digit of `z` in the next window.

* `trit z k`  : the `k`-th ternary digit after the point of `z`, `⌊3^k z⌋ mod 3`.
* `dig r i`   : base-3 digit `i` (least significant first) of an integer residue.
* `win z m`   : `w = ⌊Q · fract z⌋`, the next `m` trits read as an integer.

Both signs (target 2 on `U = ⌊QY⌋`, target 0 on `V₋ = ⌊QY - 1/2⌋ mod Q`) and the
wrap (`B_d ∪ (B_d + 1) mod Q`, all three `d`) are proved, together with the
`2^m` / `2^(m+1) - 1` counts, the Cauchy–Schwarz collision bound, and the
specialization to odd Pell rows with the integer numerator `2Qsp² + (Q+2)s`.
Nothing here proves the open arithmetic target (`E < 1/K` at late rows).
-/

namespace NormalityChecker.Phase74Grid

open Finset

/-! ## Digits -/

/-- The `k`-th ternary digit after the point of `z` (meaningful for `k ≥ 1`). -/
noncomputable def trit (z : ℝ) (k : ℕ) : ℤ := ⌊(3 : ℝ) ^ k * z⌋ % 3

/-- Base-3 digit `i` (least significant first) of an integer. -/
def dig (r : ℤ) (i : ℕ) : ℤ := r / 3 ^ i % 3

/-- The window integer `w = ⌊3^m · fract z⌋`. -/
noncomputable def win (z : ℝ) (m : ℕ) : ℤ := ⌊(3 : ℝ) ^ m * Int.fract z⌋

/-- `r` is an `m`-trit word omitting the digit `d`. -/
def Omits (m : ℕ) (d r : ℤ) : Prop := 0 ≤ r ∧ r < 3 ^ m ∧ ∀ i < m, dig r i ≠ d

lemma floor_pow_div (a : ℝ) (i : ℕ) : ⌊a⌋ / (3 : ℤ) ^ i = ⌊a / (3 : ℝ) ^ i⌋ := by
  have h := Int.floor_div_natCast a (3 ^ i)
  push_cast at h
  exact h.symm

lemma trit_shift (z : ℝ) (m k : ℕ) : trit ((3 : ℝ) ^ m * z) k = trit z (m + k) := by
  unfold trit
  rw [← mul_assoc, ← pow_add, add_comm k m]

lemma win_eq (z : ℝ) (m : ℕ) : win z m = ⌊(3 : ℝ) ^ m * z⌋ - 3 ^ m * ⌊z⌋ := by
  unfold win
  rw [Int.fract, mul_sub]
  have : (3 : ℝ) ^ m * (⌊z⌋ : ℝ) = ((3 ^ m * ⌊z⌋ : ℤ) : ℝ) := by push_cast; ring
  rw [this, Int.floor_sub_intCast]

lemma win_nonneg (z : ℝ) (m : ℕ) : 0 ≤ win z m :=
  Int.floor_nonneg.mpr (mul_nonneg (by positivity) (Int.fract_nonneg z))

lemma win_lt (z : ℝ) (m : ℕ) : win z m < 3 ^ m := by
  unfold win
  rw [Int.floor_lt]
  push_cast
  have := Int.fract_lt_one z
  have h3 : (0 : ℝ) < 3 ^ m := by positivity
  nlinarith

/-- The digits of the window integer are the genuine next trits. -/
lemma win_digit (z : ℝ) {m i : ℕ} (hi : i < m) : dig (win z m) i = trit z (m - i) := by
  unfold dig trit
  rw [win_eq]
  obtain ⟨k, rfl⟩ : ∃ k, m = i + (k + 1) := ⟨m - i - 1, by omega⟩
  have hk : i + (k + 1) - i = k + 1 := by omega
  rw [hk]
  have h3i : (3 : ℤ) ^ i ≠ 0 := by positivity
  have e1 : ⌊(3 : ℝ) ^ (i + (k + 1)) * z⌋ - 3 ^ (i + (k + 1)) * ⌊z⌋
      = ⌊(3 : ℝ) ^ (i + (k + 1)) * z⌋ + (3 * (-(3 ^ k * ⌊z⌋))) * 3 ^ i := by ring
  rw [e1, Int.add_mul_ediv_right _ _ h3i, floor_pow_div]
  have e2 : (3 : ℝ) ^ (i + (k + 1)) * z / 3 ^ i = 3 ^ (k + 1) * z := by
    rw [pow_add, mul_assoc, mul_div_cancel_left₀ _ (by positivity)]
  rw [e2, Int.add_mul_emod_self_left]

lemma win_omits (z : ℝ) (m : ℕ) (d : ℤ) (h : ∀ k, 1 ≤ k → k ≤ m → trit z k ≠ d) :
    Omits m d (win z m) :=
  ⟨win_nonneg z m, win_lt z m, fun i hi => by
    rw [win_digit z hi]; exact h _ (by omega) (by omega)⟩

/-! ## The four following trits pin the fractional part -/

lemma small_avoid2 : ∀ a : ℕ, a < 81 → (∀ i < 4, a / 3 ^ i % 3 ≠ 2) → a ≤ 40 := by decide

lemma small_avoid0 : ∀ a : ℕ, a < 81 → (∀ i < 4, a / 3 ^ i % 3 ≠ 0) → 40 ≤ a := by decide

lemma natCast_dig (n i : ℕ) : dig (n : ℤ) i = ((n / 3 ^ i % 3 : ℕ) : ℤ) := by
  unfold dig; push_cast; rfl

lemma fract_lt_of_avoid2 (t : ℝ) (h : ∀ k, 1 ≤ k → k ≤ 4 → trit t k ≠ 2) :
    Int.fract t < 41 / 81 := by
  have h0 := win_nonneg t 4
  have h1 := win_lt t 4
  obtain ⟨n, hn⟩ : ∃ n : ℕ, (n : ℤ) = win t 4 := ⟨_, Int.toNat_of_nonneg h0⟩
  have hd : ∀ i < 4, n / 3 ^ i % 3 ≠ 2 := fun i hi => by
    have := (win_omits t 4 2 h).2.2 i hi
    rw [← hn, natCast_dig] at this
    exact_mod_cast this
  have hn81 : n < 81 := by have := h1; rw [← hn] at this; norm_num at this; exact_mod_cast this
  have h40 := small_avoid2 n hn81 hd
  have hlt := Int.lt_floor_add_one ((3 : ℝ) ^ 4 * Int.fract t)
  rw [← win, ← hn] at hlt
  have : (n : ℝ) ≤ 40 := by exact_mod_cast h40
  push_cast at hlt
  linarith

lemma le_fract_of_avoid0 (t : ℝ) (h : ∀ k, 1 ≤ k → k ≤ 4 → trit t k ≠ 0) :
    40 / 81 ≤ Int.fract t := by
  have h0 := win_nonneg t 4
  have h1 := win_lt t 4
  obtain ⟨n, hn⟩ : ∃ n : ℕ, (n : ℤ) = win t 4 := ⟨_, Int.toNat_of_nonneg h0⟩
  have hd : ∀ i < 4, n / 3 ^ i % 3 ≠ 0 := fun i hi => by
    have := (win_omits t 4 0 h).2.2 i hi
    rw [← hn, natCast_dig] at this
    exact_mod_cast this
  have hn81 : n < 81 := by have := h1; rw [← hn] at this; norm_num at this; exact_mod_cast this
  have h40 := small_avoid0 n hn81 hd
  have hle := Int.floor_le ((3 : ℝ) ^ 4 * Int.fract t)
  rw [← win, ← hn] at hle
  have : (40 : ℝ) ≤ n := by exact_mod_cast h40
  push_cast at hle
  linarith

/-! ## The displacement and its two grids -/

lemma fract_mul_fract (z : ℝ) (m : ℕ) :
    Int.fract ((3 : ℝ) ^ m * Int.fract z) = Int.fract ((3 : ℝ) ^ m * z) := by
  rw [Int.fract_eq_fract]
  exact ⟨-(3 ^ m * ⌊z⌋), by rw [Int.fract]; push_cast; ring⟩

lemma QX_eq (z : ℝ) (m : ℕ) :
    (3 : ℝ) ^ m * Int.fract z = win z m + Int.fract ((3 : ℝ) ^ m * z) := by
  rw [win, ← fract_mul_fract, Int.floor_add_fract]

/-- Any representative of `QY ≡ QX + δ (mod Q)`: floors agree modulo `Q`. -/
lemma floor_Y_sub {z δ Y : ℝ} {m : ℕ} {k : ℤ}
    (hY : Y = (3 : ℝ) ^ m * Int.fract z + δ + (3 : ℝ) ^ m * k) (c : ℝ) :
    ⌊Y - c⌋ % 3 ^ m = (win z m + ⌊Int.fract ((3 : ℝ) ^ m * z) + δ - c⌋) % 3 ^ m := by
  have e : Y - c = (Int.fract ((3 : ℝ) ^ m * z) + δ - c) + ((win z m + 3 ^ m * k : ℤ) : ℝ) := by
    rw [hY, QX_eq]; push_cast; ring
  rw [e, Int.floor_add_intCast]
  have : ⌊Int.fract ((3 : ℝ) ^ m * z) + δ - c⌋ + (win z m + 3 ^ m * k)
      = (win z m + ⌊Int.fract ((3 : ℝ) ^ m * z) + δ - c⌋) + 3 ^ m * k := by ring
  rw [this, Int.add_mul_emod_self_left]

lemma floor_mod_self {Y : ℝ} {m : ℕ} (h0 : 0 ≤ Y) (h1 : Y < (3 : ℝ) ^ m) :
    ⌊Y⌋ % 3 ^ m = ⌊Y⌋ := by
  apply Int.emod_eq_of_lt (Int.floor_nonneg.mpr h0)
  rw [Int.floor_lt]; exact_mod_cast h1

/-- **Sign +, target 2.** If the next `m+4` trits avoid 2 then `U = w ∈ B₂`. -/
theorem U_eq_win_of_avoid2 {z δ Y : ℝ} {m : ℕ} {k : ℤ}
    (hY : Y = (3 : ℝ) ^ m * Int.fract z + δ + (3 : ℝ) ^ m * k)
    (h0 : 0 ≤ Y) (h1 : Y < (3 : ℝ) ^ m) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 40 / 81)
    (h : ∀ i, 1 ≤ i → i ≤ m + 4 → trit z i ≠ 2) :
    ⌊Y⌋ = win z m ∧ Omits m 2 ⌊Y⌋ := by
  have hf : Int.fract ((3 : ℝ) ^ m * z) < 41 / 81 :=
    fract_lt_of_avoid2 _ fun i hi1 hi2 => by rw [trit_shift]; exact h _ (by omega) (by omega)
  have he : ⌊Int.fract ((3 : ℝ) ^ m * z) + δ - 0⌋ = 0 := by
    rw [Int.floor_eq_iff]; push_cast
    constructor <;> linarith [Int.fract_nonneg ((3 : ℝ) ^ m * z)]
  have hw : ⌊Y⌋ = win z m := by
    have := floor_Y_sub hY 0
    rw [he, add_zero, Int.emod_eq_of_lt (win_nonneg z m) (win_lt z m), sub_zero,
      floor_mod_self h0 h1] at this
    exact this
  exact ⟨hw, hw ▸ win_omits z m 2 fun i hi1 hi2 => h i hi1 (by omega)⟩

/-- **Sign −, target 0.** If the next `m+4` trits avoid 0 then `V₋ = w ∈ B₀`,
where `V₋ = ⌊QY - 1/2⌋ mod Q` (the reduction handles the wrap at `Q`). -/
theorem V_eq_win_of_avoid0 {z δ Y : ℝ} {m : ℕ} {k : ℤ}
    (hY : Y = (3 : ℝ) ^ m * Int.fract z + δ + (3 : ℝ) ^ m * k)
    (hδ0 : 1 / 162 ≤ δ) (hδ1 : δ ≤ 1 / 2)
    (h : ∀ i, 1 ≤ i → i ≤ m + 4 → trit z i ≠ 0) :
    ⌊Y - 1 / 2⌋ % 3 ^ m = win z m ∧ Omits m 0 (⌊Y - 1 / 2⌋ % 3 ^ m) := by
  have hf : 40 / 81 ≤ Int.fract ((3 : ℝ) ^ m * z) :=
    le_fract_of_avoid0 _ fun i hi1 hi2 => by rw [trit_shift]; exact h _ (by omega) (by omega)
  have he : ⌊Int.fract ((3 : ℝ) ^ m * z) + δ - 1 / 2⌋ = 0 := by
    rw [Int.floor_eq_iff]; push_cast
    constructor <;> linarith [Int.fract_lt_one ((3 : ℝ) ^ m * z)]
  have hw : ⌊Y - 1 / 2⌋ % 3 ^ m = win z m := by
    rw [floor_Y_sub hY, he, add_zero, Int.emod_eq_of_lt (win_nonneg z m) (win_lt z m)]
  exact ⟨hw, hw ▸ win_omits z m 0 fun i hi1 hi2 => h i hi1 (by omega)⟩

/-- **Wrap.** For `0 ≤ δ < 1`, `U ∈ {w, (w+1) mod Q}`. -/
theorem U_eq_win_or_succ {z δ Y : ℝ} {m : ℕ} {k : ℤ}
    (hY : Y = (3 : ℝ) ^ m * Int.fract z + δ + (3 : ℝ) ^ m * k)
    (h0 : 0 ≤ Y) (h1 : Y < (3 : ℝ) ^ m) (hδ0 : 0 ≤ δ) (hδ1 : δ < 1) :
    ⌊Y⌋ = win z m ∨ ⌊Y⌋ = (win z m + 1) % 3 ^ m := by
  have hY' := floor_Y_sub hY 0
  rw [sub_zero, sub_zero, floor_mod_self h0 h1] at hY'
  have hf0 := Int.fract_nonneg ((3 : ℝ) ^ m * z)
  have hf1 := Int.fract_lt_one ((3 : ℝ) ^ m * z)
  have hlo : 0 ≤ ⌊Int.fract ((3 : ℝ) ^ m * z) + δ⌋ := Int.floor_nonneg.mpr (by linarith)
  have hhi : ⌊Int.fract ((3 : ℝ) ^ m * z) + δ⌋ < 2 := by
    rw [Int.floor_lt]; push_cast; linarith
  rcases (by omega : ⌊Int.fract ((3 : ℝ) ^ m * z) + δ⌋ = 0 ∨
      ⌊Int.fract ((3 : ℝ) ^ m * z) + δ⌋ = 1) with he | he
  · left; rw [hY', he, add_zero, Int.emod_eq_of_lt (win_nonneg z m) (win_lt z m)]
  · right; rw [hY', he]

/-! ## The allowed sets `B_d` and their sizes -/

/-- `B_d`: the `m`-trit words omitting `d`, as residues in `[0, 3^m)`. -/
def B (m : ℕ) (d : ℤ) : Finset ℤ :=
  (Finset.Ico (0 : ℤ) (3 ^ m)).filter fun r => ∀ i < m, dig r i ≠ d

/-- The wrap set `B_d ∪ (B_d + 1 mod Q)`. -/
def Bwrap (m : ℕ) (d : ℤ) : Finset ℤ := B m d ∪ (B m d).image fun r => (r + 1) % 3 ^ m

lemma mem_B {m : ℕ} {d r : ℤ} : r ∈ B m d ↔ Omits m d r := by
  simp only [B, Finset.mem_filter, Finset.mem_Ico, Omits, and_assoc]

lemma card_B_le (m : ℕ) {d : ℤ} (hd : d ∈ ({0, 1, 2} : Finset ℤ)) : #(B m d) ≤ 2 ^ m := by
  induction m with
  | zero =>
    calc #(B 0 d) ≤ #(Finset.Ico (0 : ℤ) (3 ^ 0)) := Finset.card_filter_le _ _
      _ = 2 ^ 0 := by simp
  | succ m ih =>
    have hsub : B (m + 1) d ⊆ ((B m d) ×ˢ (({0, 1, 2} : Finset ℤ).erase d)).image
        fun p => 3 * p.1 + p.2 := by
      intro r hr
      rw [mem_B] at hr
      obtain ⟨h0, h1, hdig⟩ := hr
      rw [Finset.mem_image]
      refine ⟨(r / 3, r % 3), ?_, ?_⟩
      · rw [Finset.mem_product, Finset.mem_erase, mem_B]
        have hq : (3 : ℤ) ^ (m + 1) = 3 * 3 ^ m := pow_succ' 3 m
        refine ⟨⟨Int.ediv_nonneg h0 (by norm_num), ?_, fun i hi => ?_⟩, ?_, ?_⟩
        · rw [hq] at h1; omega
        · have := hdig (i + 1) (by omega)
          rwa [dig, pow_succ', ← Int.ediv_ediv_of_nonneg (by norm_num)] at this
        · have := hdig 0 (by omega); simpa [dig] using this
        · simp only [Finset.mem_insert, Finset.mem_singleton]; omega
      · simp only; omega
    have hcard : #(({0, 1, 2} : Finset ℤ).erase d) = 2 := by
      rw [Finset.card_erase_of_mem hd]; rfl
    calc #(B (m + 1) d) ≤ #(((B m d) ×ˢ (({0, 1, 2} : Finset ℤ).erase d)).image
          fun p => 3 * p.1 + p.2) := Finset.card_le_card hsub
      _ ≤ #((B m d) ×ˢ (({0, 1, 2} : Finset ℤ).erase d)) := Finset.card_image_le
      _ = #(B m d) * 2 := by rw [Finset.card_product, hcard]
      _ ≤ 2 ^ m * 2 := Nat.mul_le_mul_right 2 ih
      _ = 2 ^ (m + 1) := (pow_succ 2 m).symm

lemma dig_zero (i : ℕ) : dig 0 i = 0 := by simp [dig]

lemma dig_one {i : ℕ} : dig 1 i = 0 ∨ dig 1 i = 1 := by
  unfold dig
  rcases i with _ | i
  · right; rfl
  · left
    have : (1 : ℤ) / 3 ^ (i + 1) = 0 :=
      Int.ediv_eq_zero_of_lt (by norm_num) (one_lt_pow₀ (by norm_num) (by omega))
    rw [this]; rfl

/-- Digits of `3^m - c` below the top are all 2 when `1 ≤ c ≤ 3^i`. -/
lemma dig_pow_sub {m i : ℕ} {c : ℤ} (hc1 : 1 ≤ c) (hc : c ≤ 3 ^ i) (him : i < m) :
    dig (3 ^ m - c) i = 2 := by
  unfold dig
  obtain ⟨k, rfl⟩ : ∃ k, m = i + (k + 1) := ⟨m - i - 1, by omega⟩
  have hpos : (0 : ℤ) < 3 ^ i := by positivity
  have hk : (1 : ℤ) ≤ 3 ^ k := one_le_pow₀ (by norm_num)
  have e : (3 : ℤ) ^ (i + (k + 1)) - c = (3 ^ i - c) + (3 * 3 ^ k - 1) * 3 ^ i := by ring
  rw [e, Int.add_mul_ediv_right _ _ hpos.ne', Int.ediv_eq_zero_of_lt (by omega) (by omega),
    zero_add]
  omega

lemma Bwrap_inter_nonempty {m : ℕ} (hm : 1 ≤ m) {d : ℤ} (hd : d ∈ ({0, 1, 2} : Finset ℤ)) :
    (B m d ∩ (B m d).image fun r => (r + 1) % 3 ^ m).Nonempty := by
  have hQ : (3 : ℤ) ≤ 3 ^ m := by
    calc (3 : ℤ) = 3 ^ 1 := by norm_num
      _ ≤ 3 ^ m := pow_le_pow_right₀ (by norm_num) hm
  simp only [Finset.mem_insert, Finset.mem_singleton] at hd
  -- each `B_d` contains two residues consecutive on the circle `ℤ/Q`
  obtain ⟨x, hx, hx1⟩ : ∃ x, x ∈ B m d ∧ (x + 1) % 3 ^ m ∈ B m d := by
    rcases hd with rfl | rfl | rfl
    · -- d = 0 : (22…21, 22…22)
      refine ⟨3 ^ m - 2, mem_B.mpr ⟨by omega, by omega, fun i hi => ?_⟩, ?_⟩
      · rcases i with _ | i
        · unfold dig
          obtain ⟨k, rfl⟩ : ∃ k, m = k + 1 := ⟨m - 1, by omega⟩
          rw [pow_succ]; simp
        · rw [dig_pow_sub (by norm_num) (by
            calc (2 : ℤ) ≤ 3 ^ 1 := by norm_num
              _ ≤ 3 ^ (i + 1) := pow_le_pow_right₀ (by norm_num) (by omega)) hi]
          norm_num
      · rw [show (3 : ℤ) ^ m - 2 + 1 = 3 ^ m - 1 by ring, Int.emod_eq_of_lt (by omega) (by omega)]
        exact mem_B.mpr ⟨by omega, by omega, fun i hi => by
          rw [dig_pow_sub le_rfl (one_le_pow₀ (by norm_num)) hi]; norm_num⟩
    · -- d = 1 : (22…22, 00…00), the wrap
      refine ⟨3 ^ m - 1, mem_B.mpr ⟨by omega, by omega, fun i hi => ?_⟩, ?_⟩
      · rw [dig_pow_sub le_rfl (one_le_pow₀ (by norm_num)) hi]; norm_num
      · rw [show (3 : ℤ) ^ m - 1 + 1 = 3 ^ m by ring, Int.emod_self]
        exact mem_B.mpr ⟨le_rfl, by omega, fun i _ => by rw [dig_zero]; norm_num⟩
    · -- d = 2 : (00…00, 00…01)
      refine ⟨0, mem_B.mpr ⟨le_rfl, by omega, fun i _ => by rw [dig_zero]; norm_num⟩, ?_⟩
      rw [zero_add, Int.emod_eq_of_lt (by norm_num) (by omega)]
      exact mem_B.mpr ⟨by norm_num, by omega, fun i _ => by
        rcases dig_one (i := i) with h | h <;> rw [h] <;> norm_num⟩
  exact ⟨(x + 1) % 3 ^ m, Finset.mem_inter.mpr ⟨hx1, Finset.mem_image_of_mem _ hx⟩⟩

/-- At most `2^(m+1) - 1` residues are compatible with a missing digit `d`. -/
theorem card_Bwrap_le {m : ℕ} (hm : 1 ≤ m) {d : ℤ} (hd : d ∈ ({0, 1, 2} : Finset ℤ)) :
    #(Bwrap m d) ≤ 2 ^ (m + 1) - 1 := by
  have h1 := Finset.card_union_add_card_inter (B m d) ((B m d).image fun r => (r + 1) % 3 ^ m)
  have h2 : #((B m d).image fun r => (r + 1) % 3 ^ m) ≤ #(B m d) := Finset.card_image_le
  have h3 := (Bwrap_inter_nonempty hm hd).card_pos
  have h4 := card_B_le m hd
  have h5 : 2 ^ (m + 1) = 2 * 2 ^ m := pow_succ' 2 m
  unfold Bwrap
  omega

/-- **Wrap, all three digits.** A missing digit `d` in the next `m` trits puts
`U` in `B_d ∪ (B_d + 1)`; contrapositively `U` outside it exhibits `d`. -/
theorem exists_trit_of_U_not_mem_Bwrap {z δ Y : ℝ} {m : ℕ} {k : ℤ}
    (hY : Y = (3 : ℝ) ^ m * Int.fract z + δ + (3 : ℝ) ^ m * k)
    (h0 : 0 ≤ Y) (h1 : Y < (3 : ℝ) ^ m) (hδ0 : 0 ≤ δ) (hδ1 : δ < 1) (d : ℤ)
    (hU : ⌊Y⌋ ∉ Bwrap m d) : ∃ i, 1 ≤ i ∧ i ≤ m ∧ trit z i = d := by
  by_contra hne
  push Not at hne
  have hw : win z m ∈ B m d := mem_B.mpr (win_omits z m d fun i h1 h2 => hne i h1 h2)
  apply hU
  unfold Bwrap
  rcases U_eq_win_or_succ hY h0 h1 hδ0 hδ1 with h | h
  · exact Finset.mem_union_left _ (h ▸ hw)
  · exact Finset.mem_union_right _ (h ▸ Finset.mem_image_of_mem _ hw)

theorem exists_two_of_U_not_omits {z δ Y : ℝ} {m : ℕ} {k : ℤ}
    (hY : Y = (3 : ℝ) ^ m * Int.fract z + δ + (3 : ℝ) ^ m * k)
    (h0 : 0 ≤ Y) (h1 : Y < (3 : ℝ) ^ m) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 40 / 81)
    (hU : ⌊Y⌋ ∉ B m 2) : ∃ i, 1 ≤ i ∧ i ≤ m + 4 ∧ trit z i = 2 := by
  by_contra hne
  push Not at hne
  exact hU (mem_B.mpr (U_eq_win_of_avoid2 hY h0 h1 hδ0 hδ1 hne).2)

theorem exists_zero_of_V_not_omits {z δ Y : ℝ} {m : ℕ} {k : ℤ}
    (hY : Y = (3 : ℝ) ^ m * Int.fract z + δ + (3 : ℝ) ^ m * k)
    (hδ0 : 1 / 162 ≤ δ) (hδ1 : δ ≤ 1 / 2)
    (hV : ⌊Y - 1 / 2⌋ % 3 ^ m ∉ B m 0) : ∃ i, 1 ≤ i ∧ i ≤ m + 4 ∧ trit z i = 0 := by
  by_contra hne
  push Not at hne
  exact hV (mem_B.mpr (V_eq_win_of_avoid0 hY hδ0 hδ1 hne).2)

/-! ## Collision bound on a finite collection of rows -/

/-- Cauchy–Schwarz in counts: `(#rows in A)² ≤ #A · Σ_r c_r²`. -/
theorem sq_card_in_le {ι : Type*} (R : Finset ι) (b : ι → ℤ) (A : Finset ℤ) :
    #(R.filter fun i => b i ∈ A) ^ 2 ≤
      #A * ∑ r ∈ R.image b, #(R.filter fun i => b i = r) ^ 2 := by
  classical
  set S := R.filter fun i => b i ∈ A
  set T := A ∩ R.image b
  have hST : ∀ i ∈ S, b i ∈ T := fun i hi => by
    rw [Finset.mem_filter] at hi
    exact Finset.mem_inter.mpr ⟨hi.2, Finset.mem_image_of_mem _ hi.1⟩
  have hfib : ∀ r, #(S.filter fun i => b i = r) ≤ #(R.filter fun i => b i = r) :=
    fun r => Finset.card_le_card (Finset.filter_subset_filter _ (Finset.filter_subset _ _))
  calc #S ^ 2 = (∑ r ∈ T, #(S.filter fun i => b i = r)) ^ 2 := by
        rw [Finset.card_eq_sum_card_fiberwise hST]
    _ ≤ #T * ∑ r ∈ T, #(S.filter fun i => b i = r) ^ 2 := sq_sum_le_card_mul_sum_sq
    _ ≤ #A * ∑ r ∈ R.image b, #(R.filter fun i => b i = r) ^ 2 := by
        apply Nat.mul_le_mul (Finset.card_le_card Finset.inter_subset_left)
        calc ∑ r ∈ T, #(S.filter fun i => b i = r) ^ 2
            ≤ ∑ r ∈ T, #(R.filter fun i => b i = r) ^ 2 :=
              Finset.sum_le_sum fun r _ => Nat.pow_le_pow_left (hfib r) 2
          _ ≤ ∑ r ∈ R.image b, #(R.filter fun i => b i = r) ^ 2 :=
              Finset.sum_le_sum_of_subset Finset.inter_subset_right

/-- Fraction form: at least `1 - √(K E)` of the rows lie outside `A`, where
`E = Σ_r p_r²` and `p_r` is the fraction of rows in bin `r`. -/
theorem frac_outside {ι : Type*} (R : Finset ι) (hR : R.Nonempty) (b : ι → ℤ)
    (A : Finset ℤ) (K : ℕ) (hK : #A ≤ K) :
    1 - Real.sqrt (K * ∑ r ∈ R.image b, ((#(R.filter fun i => b i = r) : ℝ) / #R) ^ 2)
      ≤ (#(R.filter fun i => b i ∉ A) : ℝ) / #R := by
  classical
  have hN : (0 : ℝ) < #R := by exact_mod_cast hR.card_pos
  have hsplit := Finset.card_filter_add_card_filter_not (s := R) (fun i => b i ∈ A)
  have hsq := sq_card_in_le R b A
  set cin := #(R.filter fun i => b i ∈ A)
  have hin : (cin : ℝ) / #R ≤
      Real.sqrt (K * ∑ r ∈ R.image b, ((#(R.filter fun i => b i = r) : ℝ) / #R) ^ 2) := by
    apply le_trans (le_abs_self _) (Real.abs_le_sqrt _)
    rw [div_pow, div_le_iff₀ (by positivity)]
    simp_rw [div_pow, ← Finset.sum_div]
    rw [mul_div_assoc', div_mul_cancel₀ _ (by positivity)]
    calc (cin : ℝ) ^ 2 ≤ #A * ∑ r ∈ R.image b, (#(R.filter fun i => b i = r) : ℝ) ^ 2 := by
          exact_mod_cast hsq
      _ ≤ K * ∑ r ∈ R.image b, (#(R.filter fun i => b i = r) : ℝ) ^ 2 := by
          apply mul_le_mul_of_nonneg_right (by exact_mod_cast hK)
          exact Finset.sum_nonneg fun _ _ => by positivity
  have hfrac : (cin : ℝ) / #R + (#(R.filter fun i => b i ∉ A) : ℝ) / #R = 1 := by
    rw [← add_div, div_eq_one_iff_eq hN.ne']; exact_mod_cast hsplit
  linarith

/-- Strict energy `K · Σ c_r² < N²` (i.e. `E < 1/K`) forces a row outside `A`. -/
theorem exists_outside_of_energy {ι : Type*} (R : Finset ι) (b : ι → ℤ) (A : Finset ℤ)
    (h : #A * ∑ r ∈ R.image b, #(R.filter fun i => b i = r) ^ 2 < #R ^ 2) :
    ∃ i ∈ R, b i ∉ A := by
  by_contra hne
  push Not at hne
  have : R.filter (fun i => b i ∈ A) = R := Finset.filter_true_of_mem hne
  have := sq_card_in_le R b A
  rw [‹R.filter (fun i => b i ∈ A) = R›] at this
  omega

/-- More than `#A` occupied bins forces a row outside `A`. -/
theorem exists_outside_of_bins {ι : Type*} [DecidableEq ι] (R : Finset ι) (b : ι → ℤ)
    (A : Finset ℤ) (h : #A < #(R.image b)) : ∃ i ∈ R, b i ∉ A := by
  by_contra hne
  push Not at hne
  have : R.image b ⊆ A := fun r hr => by
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hr; exact hne i hi
  exact absurd (Finset.card_le_card this) (not_le.mpr h)

/-! ## Specialization to odd Pell rows -/

/-- `(1 + √2)^n = p_n + q_n √2`. -/
def pell : ℕ → ℕ × ℕ
  | 0 => (1, 0)
  | n + 1 => ((pell n).1 + 2 * (pell n).2, (pell n).1 + (pell n).2)

theorem pell_norm (n : ℕ) : ((pell n).1 : ℤ) ^ 2 - 2 * ((pell n).2 : ℤ) ^ 2 = (-1) ^ n := by
  induction n with
  | zero => simp [pell]
  | succ n ih => simp only [pell]; push_cast; rw [pow_succ]; linear_combination (-1 : ℤ) * ih

theorem pell_eq (n : ℕ) : ((pell n).1 : ℝ) + (pell n).2 * Real.sqrt 2 = (1 + Real.sqrt 2) ^ n := by
  have h2 := Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
  induction n with
  | zero => simp [pell]
  | succ n ih =>
    simp only [pell]; push_cast; rw [pow_succ, ← ih]; linear_combination (-((pell n).2 : ℝ)) * h2

/-- The integer numerator of `QY` over `2M`: `2Qsp² + (Q+2)s`. -/
def num (p j m : ℕ) : ℤ := 2 * 3 ^ m * 3 ^ j * (p : ℤ) ^ 2 + (3 ^ m + 2) * 3 ^ j

/-- `U = ⌊QY⌋`, computed from integers only. -/
def Ugrid (p q j m : ℕ) : ℤ :=
  num p j m % (2 * 3 ^ m * ((p : ℤ) * q)) / (2 * ((p : ℤ) * q))

/-- `V₋ = ⌊QY - 1/2⌋ mod Q`, computed from integers only. -/
def Vgrid (p q j m : ℕ) : ℤ :=
  (num p j m % (2 * 3 ^ m * ((p : ℤ) * q)) - (p : ℤ) * q) / (2 * ((p : ℤ) * q)) % 3 ^ m

/-- The displacement `δ = τ + Qτ/(2(p+√2q)²)` with `τ = s/M`. -/
noncomputable def disp (p q j m : ℕ) : ℝ :=
  (3 : ℝ) ^ j / (p * q) + (3 : ℝ) ^ m * ((3 : ℝ) ^ j / (p * q)) / (2 * (p + Real.sqrt 2 * q) ^ 2)

/-- Hypotheses of one selected odd Pell row: norm `-1`, the finite log test
`3⁶ s⁸ ≤ M⁸ < 3⁷ s⁸` with `s = 3^j`, and `1 ≤ m ≤ j`. -/
structure Row (p q j m : ℕ) : Prop where
  norm : (p : ℤ) ^ 2 - 2 * (q : ℤ) ^ 2 = -1
  qpos : 0 < q
  logLo : 3 ^ 6 * (3 ^ j) ^ 8 ≤ (p * q) ^ 8
  logHi : (p * q) ^ 8 < 3 ^ 7 * (3 ^ j) ^ 8
  mpos : 1 ≤ m
  mle : m ≤ j

lemma Row.ppos {p q j m : ℕ} (h : Row p q j m) : 0 < p := by
  rcases Nat.eq_zero_or_pos p with hp | hp
  · have := h.norm; subst hp; push_cast at this; omega
  · exact hp

/-- The signed identity: `num/(2M) = Q·s√2 + δ`. -/
theorem num_identity {p q j m : ℕ} (h : Row p q j m) :
    (num p j m : ℝ) / (2 * (p * q)) = (3 : ℝ) ^ m * ((3 : ℝ) ^ j * Real.sqrt 2) + disp p q j m := by
  have hp : (0 : ℝ) < p := by exact_mod_cast h.ppos
  have hq : (0 : ℝ) < q := by exact_mod_cast h.qpos
  have hs2 := Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
  have hnorm : (p : ℝ) ^ 2 - 2 * (q : ℝ) ^ 2 = -1 := by exact_mod_cast h.norm
  have ha : 0 < (p : ℝ) + Real.sqrt 2 * q := by positivity
  have hab : ((p : ℝ) + Real.sqrt 2 * q) * (p - Real.sqrt 2 * q) = -1 := by
    linear_combination hnorm - (q : ℝ) ^ 2 * hs2
  have hinv : 1 / ((p : ℝ) + Real.sqrt 2 * q) ^ 2 = (p - Real.sqrt 2 * q) ^ 2 := by
    rw [div_eq_iff (by positivity)]
    linear_combination (-(((p : ℝ) + Real.sqrt 2 * q) * (p - Real.sqrt 2 * q)) + 1) * hab
  have hd : disp p q j m = (3 : ℝ) ^ j / (p * q) +
      (3 : ℝ) ^ m * ((3 : ℝ) ^ j / (p * q)) / 2 * (1 / ((p : ℝ) + Real.sqrt 2 * q) ^ 2) := by
    unfold disp; field_simp
  rw [hd, hinv]
  unfold num
  push_cast
  field_simp
  linear_combination (3 : ℝ) ^ m * hnorm - (3 : ℝ) ^ m * (q : ℝ) ^ 2 * hs2

/-- `1/3 < δ < 0.484` on every selected row. -/
theorem disp_bounds {p q j m : ℕ} (h : Row p q j m) :
    1 / 3 < disp p q j m ∧ disp p q j m < 0.484 := by
  have hp : (0 : ℝ) < p := by exact_mod_cast h.ppos
  have hq : (0 : ℝ) < q := by exact_mod_cast h.qpos
  have hM : (0 : ℝ) < p * q := by positivity
  have hs : (0 : ℝ) < 3 ^ j := by positivity
  have hs2 := Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
  have hsq0 := Real.sqrt_nonneg 2
  have hsqlo : (1.4 : ℝ) < Real.sqrt 2 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  set τ := (3 : ℝ) ^ j / (p * q) with hτ
  have hlo : (3 : ℝ) ^ 6 * ((3 : ℝ) ^ j) ^ 8 ≤ ((p : ℝ) * q) ^ 8 := by exact_mod_cast h.logLo
  have hhi : ((p : ℝ) * q) ^ 8 < (3 : ℝ) ^ 7 * ((3 : ℝ) ^ j) ^ 8 := by exact_mod_cast h.logHi
  have hτ0 : 0 < τ := by positivity
  have hτ8lo : 1 / 3 ^ 7 < τ ^ 8 := by
    rw [hτ, div_pow, lt_div_iff₀ (by positivity)]; linarith
  have hτ8hi : τ ^ 8 ≤ 1 / 3 ^ 6 := by
    rw [hτ, div_pow, div_le_iff₀ (by positivity)]; linarith
  have hτlo : 1 / 3 < τ := by
    by_contra hc; push Not at hc
    have := pow_le_pow_left₀ hτ0.le hc 8
    norm_num at this hτ8lo; linarith
  have hτhi : τ < 0.44 := by
    by_contra hc; push Not at hc
    have := pow_le_pow_left₀ (by norm_num) hc 8
    norm_num at this hτ8hi; linarith
  -- `Q ≤ s ≤ M` and `(p + √2 q)² ≥ 4√2 M ≥ 5M`
  have hQs : (3 : ℝ) ^ m ≤ 3 ^ j := pow_le_pow_right₀ (by norm_num) h.mle
  have hsM : (3 : ℝ) ^ j ≤ p * q := by
    by_contra hc; push Not at hc
    have := pow_lt_pow_left₀ hc (by positivity) (by norm_num : (8 : ℕ) ≠ 0)
    nlinarith
  have ha2 : 5 * ((p : ℝ) * q) ≤ ((p : ℝ) + Real.sqrt 2 * q) ^ 2 := by
    nlinarith [sq_nonneg ((p : ℝ) - Real.sqrt 2 * q), mul_pos hp hq]
  have hQ0 : (0 : ℝ) < 3 ^ m := by positivity
  have hfrac0 : 0 < (3 : ℝ) ^ m * τ / (2 * ((p : ℝ) + Real.sqrt 2 * q) ^ 2) := by positivity
  have hfrac1 : (3 : ℝ) ^ m * τ / (2 * ((p : ℝ) + Real.sqrt 2 * q) ^ 2) ≤ τ / 10 := by
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    nlinarith
  unfold disp
  rw [← hτ]
  constructor <;> [linarith; linarith]

/-- The rational representative `Y = r/(2M)` with `r = num mod 2QM`, its floors,
and the displacement identity `Y = Q·fract(s√2) + δ + Q k`. -/
theorem row_Y {p q j m : ℕ} (h : Row p q j m) :
    ∃ (Y : ℝ) (k : ℤ),
      Y = (3 : ℝ) ^ m * Int.fract ((3 : ℝ) ^ j * Real.sqrt 2) + disp p q j m + (3 : ℝ) ^ m * k ∧
      0 ≤ Y ∧ Y < (3 : ℝ) ^ m ∧ ⌊Y⌋ = Ugrid p q j m ∧ ⌊Y - 1 / 2⌋ % 3 ^ m = Vgrid p q j m := by
  have hp := h.ppos
  have hq := h.qpos
  set M : ℤ := (p : ℤ) * q with hMdef
  have hM : 0 < M := by positivity
  set D : ℤ := 2 * 3 ^ m * M with hD
  have hDpos : 0 < D := by positivity
  set r := num p j m % D with hr
  have hr0 : 0 ≤ r := Int.emod_nonneg _ hDpos.ne'
  have hr1 : r < D := Int.emod_lt_of_pos _ hDpos
  have hrdef : r = num p j m - D * (num p j m / D) := Int.emod_def _ _
  have hMR : (0 : ℝ) < 2 * (p * q) := by positivity
  set z : ℝ := (3 : ℝ) ^ j * Real.sqrt 2
  refine ⟨(r : ℝ) / (2 * (p * q)), ⌊z⌋ - num p j m / D, ?_, ?_, ?_, ?_, ?_⟩
  · have hid := num_identity h
    have hz : (⌊z⌋ : ℝ) + Int.fract z = 3 ^ j * Real.sqrt 2 := Int.floor_add_fract z
    rw [hrdef]
    push_cast
    rw [sub_div, hid, hD, hMdef]
    push_cast
    field_simp
    linear_combination (-(3 : ℝ) ^ m) * hz
  · positivity
  · rw [div_lt_iff₀ hMR]
    have : (r : ℝ) < D := by exact_mod_cast hr1
    rw [hD, hMdef] at this; push_cast at this; linarith
  · have := Int.floor_div_natCast (r : ℝ) (2 * (p * q))
    push_cast at this
    rw [this, Int.floor_intCast]
    rfl
  · have e : (r : ℝ) / (2 * (p * q)) - 1 / 2 = ((r - M : ℤ) : ℝ) / ((2 * (p * q) : ℕ) : ℝ) := by
      rw [hMdef]; push_cast; field_simp
    rw [e, Int.floor_div_natCast, Int.floor_intCast]
    unfold Vgrid; push_cast; rfl

/-! ### End-to-end statements on actual Pell rows and actual trits of √2 -/

/-- **Target 2 (sign +).** On a selected odd Pell row, if the integer grid value
`U = ⌊(num mod 2QM)/(2M)⌋` has a digit 2, then a 2 occurs among the trits
`j+1, …, j+m+4` of `√2`. -/
theorem pell_two {p q j m : ℕ} (h : Row p q j m) (hU : Ugrid p q j m ∉ B m 2) :
    ∃ i, 1 ≤ i ∧ i ≤ m + 4 ∧ trit (Real.sqrt 2) (j + i) = 2 := by
  obtain ⟨Y, k, hY, h0, h1, hUY, -⟩ := row_Y h
  obtain ⟨hδ0, hδ1⟩ := disp_bounds h
  obtain ⟨i, hi1, hi2, hi⟩ :=
    exists_two_of_U_not_omits hY h0 h1 (by linarith) (by linarith) (hUY ▸ hU)
  exact ⟨i, hi1, hi2, by rw [← trit_shift]; exact hi⟩

/-- **Target 0 (sign −).** If the integer grid value `V₋` has a digit 0, a 0
occurs among the trits `j+1, …, j+m+4` of `√2`. -/
theorem pell_zero {p q j m : ℕ} (h : Row p q j m) (hV : Vgrid p q j m ∉ B m 0) :
    ∃ i, 1 ≤ i ∧ i ≤ m + 4 ∧ trit (Real.sqrt 2) (j + i) = 0 := by
  obtain ⟨Y, k, hY, -, -, -, hVY⟩ := row_Y h
  obtain ⟨hδ0, hδ1⟩ := disp_bounds h
  obtain ⟨i, hi1, hi2, hi⟩ :=
    exists_zero_of_V_not_omits hY (by linarith) (by linarith) (hVY ▸ hV)
  exact ⟨i, hi1, hi2, by rw [← trit_shift]; exact hi⟩

/-- **Every digit, with wrap.** If `U ∉ B_d ∪ (B_d + 1 mod Q)`, then `d` occurs
among the trits `j+1, …, j+m` of `√2`. -/
theorem pell_wrap {p q j m : ℕ} (h : Row p q j m) (d : ℤ) (hU : Ugrid p q j m ∉ Bwrap m d) :
    ∃ i, 1 ≤ i ∧ i ≤ m ∧ trit (Real.sqrt 2) (j + i) = d := by
  obtain ⟨Y, k, hY, h0, h1, hUY, -⟩ := row_Y h
  obtain ⟨hδ0, hδ1⟩ := disp_bounds h
  obtain ⟨i, hi1, hi2, hi⟩ :=
    exists_trit_of_U_not_mem_Bwrap hY h0 h1 (by linarith) (by linarith) d (hUY ▸ hU)
  exact ⟨i, hi1, hi2, by rw [← trit_shift]; exact hi⟩

/-- **Collection form.** On any finite collection of selected rows, if the
`U`-grid occupies a bin outside `B₂` (e.g. more than `2^m` bins, or energy
`2^m · Σ c_r² < N²`), then some row exhibits a genuine 2 of `√2` in its window. -/
theorem pell_collection_two {ι : Type*} (R : Finset ι) (p q j : ι → ℕ) (m : ℕ)
    (hrow : ∀ i ∈ R, Row (p i) (q i) (j i) m)
    (hE : #(B m 2) * ∑ r ∈ R.image (fun i => Ugrid (p i) (q i) (j i) m),
        #(R.filter fun i => Ugrid (p i) (q i) (j i) m = r) ^ 2 < #R ^ 2) :
    ∃ i ∈ R, ∃ t, 1 ≤ t ∧ t ≤ m + 4 ∧ trit (Real.sqrt 2) (j i + t) = 2 := by
  obtain ⟨i, hi, hout⟩ := exists_outside_of_energy R _ (B m 2) hE
  exact ⟨i, hi, pell_two (hrow i hi) hout⟩

/-- The Pell recursion supplies the norm hypothesis on odd rows. -/
theorem pell_row_norm {n : ℕ} (hn : Odd n) :
    ((pell n).1 : ℤ) ^ 2 - 2 * ((pell n).2 : ℤ) ^ 2 = -1 := by
  rw [pell_norm, hn.neg_one_pow]

/-! ### Non-vacuity on the first selected row `n = 47` (`≡ 11 mod 12`, `j = 73`)

These are single finite instances; they say nothing about late rows. -/

theorem pell47 : pell 47 = (489133282872437279, 345869461223138161) := by norm_num [pell]

theorem row47 (m : ℕ) (hm1 : 1 ≤ m) (hm : m ≤ 73) :
    Row 489133282872437279 345869461223138161 73 m :=
  ⟨by norm_num, by norm_num, by norm_num, by norm_num, hm1, hm⟩

/-- `U = 11 = (102)₃` at `m = 3` has a digit 2, so a genuine 2 occurs among the
trits `74, …, 80` of `√2`. -/
theorem sqrt2_two_row47 : ∃ i, 1 ≤ i ∧ i ≤ 3 + 4 ∧ trit (Real.sqrt 2) (73 + i) = 2 := by
  have hU : Ugrid 489133282872437279 345869461223138161 73 3 = 11 := by
    norm_num [Ugrid, num]
  refine pell_two (row47 3 (by norm_num) (by norm_num)) ?_
  rw [hU, mem_B]
  intro h
  exact h.2.2 0 (by norm_num) (by norm_num [dig])

/-- `V₋ = 3 = (10)₃` at `m = 2` has a digit 0, so a genuine 0 occurs among the
trits `74, …, 79` of `√2`. -/
theorem sqrt2_zero_row47 : ∃ i, 1 ≤ i ∧ i ≤ 2 + 4 ∧ trit (Real.sqrt 2) (73 + i) = 0 := by
  have hV : Vgrid 489133282872437279 345869461223138161 73 2 = 3 := by
    norm_num [Vgrid, num]
  refine pell_zero (row47 2 (by norm_num) (by norm_num)) ?_
  rw [hV, mem_B]
  intro h
  exact h.2.2 0 (by norm_num) (by norm_num [dig])

end NormalityChecker.Phase74Grid
