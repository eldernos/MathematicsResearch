module

public import Mathlib.Tactic
public import Mathlib.NumberTheory.Real.Irrational

@[expose] public section

/-!
# Phase 77 · orientation tags, switches and centered polygons

For a real `z` and a cut `n` write
`ph z n = {3^n z}`, `trit z n = ⌊3 ph z n⌋` (the ordinary floor digit `d_{n+1}(z)`),
`bin z n = ⌊6 ph z n⌋` (the true sixth-bin), and `Up z n :↔ 1/2 ≤ ph z n` (upper half).
For a split `z = s + r` the six-bin tag is `tag s r n = (⌊6{3^n s}⌋ + ⌊6{3^n r}⌋) mod 6`.

Scope.  Every statement holds for **every** real `z` and **every** split, except where an
`Irrational` (or `ph ≠ 1/2`) hypothesis is displayed.  Nothing here is specific to the
logarithmic series of Phase 76, to the packet clock, or to any arithmetic estimate: these are
exact bridges between tags/switches/polygons and the actual floor digits.  No statement asserts
that any specific constant has recurring digits.

* §1 six-bin reduction: `bin ∈ {tag, tag+1 mod 6}`; even tag `2d` forces digit `d`;
  lower tag `{0,1}` forces `ph < 1/2`; upper tag `{3,4}` forces `ph ≥ 1/2`.
* §2 switches: an upward switch has old phase in `[1/6,1/3)` (digit 0, bin 1, lower tag);
  a downward switch has old phase in `[2/3,5/6)` (digit 2, bin 4, upper tag).
* §3 recurrence equivalences, all reals: digit 0 recurs ↔ lower half recurs; digit 2 recurs ↔
  strict upper half recurs; switches recur ↔ both halves recur ↔ both outer digits recur.
* §4 exact finite flip count: `Sw = Up + Dn`, `Up − Dn = σ_N − σ_0`, `Up ≤ C₀`, `Dn ≤ C₂`.
* §5 half orientation: `bin(x/2) = 3·(⌊3^n x⌋ mod 2) + trit x`, `Up(x/2) ↔ ⌊3^n x⌋` odd,
  switch of `x/2` at `n` ↔ `trit x n = 1`, `Sw(x/2;N) = C₁(x;N)`.
* §6 centered polygons: closed sums are integers, vanish on an open half-arc, and an explicit
  four-cut polygon has sum `±1` at any up/down switch pair; hence nonzero closed polygons on
  arbitrarily late cuts ↔ both outer digits recur (and, at `x/2`, ↔ the middle digit of `x` recurs).
-/

set_option autoImplicit false

open Finset
open scoped Classical

noncomputable section

namespace NormalityChecker.Phase77Tag

/-! ## Definitions -/

/-- The phase `{3^n z}`. -/
def ph (z : ℝ) (n : ℕ) : ℝ := Int.fract ((3:ℝ) ^ n * z)

/-- The ordinary floor digit `d_{n+1}(z) = ⌊3{3^n z}⌋`. -/
def trit (z : ℝ) (n : ℕ) : ℤ := ⌊3 * ph z n⌋

/-- The true sixth-bin `⌊6{3^n z}⌋`. -/
def bin (z : ℝ) (n : ℕ) : ℤ := ⌊6 * ph z n⌋

/-- Upper half (boundary `1/2` counted as upper). -/
def Up (z : ℝ) (n : ℕ) : Prop := 1 / 2 ≤ ph z n

/-- Six-bin tag of a split `z = s + r`: `w_n = (u_n + v_n) mod 6`. -/
def tag (s r : ℝ) (n : ℕ) : ℤ := (⌊6 * ph s n⌋ + ⌊6 * ph r n⌋) % 6

/-- A lower tag `w ∈ {0,1}`. -/
def LowerTag (s r : ℝ) (n : ℕ) : Prop := tag s r n = 0 ∨ tag s r n = 1

/-- An upper tag `w ∈ {3,4}`. -/
def UpperTag (s r : ℝ) (n : ℕ) : Prop := tag s r n = 3 ∨ tag s r n = 4

/-- A switch (flip) of the half indicator between cuts `n` and `n+1`. -/
def Switch (z : ℝ) (n : ℕ) : Prop := ¬ (Up z n ↔ Up z (n + 1))

/-- Upward switch: lower half to upper half. -/
def UpSw (z : ℝ) (n : ℕ) : Prop := ¬ Up z n ∧ Up z (n + 1)

/-- Downward switch: upper half to lower half. -/
def DnSw (z : ℝ) (n : ℕ) : Prop := Up z n ∧ ¬ Up z (n + 1)

/-- `P` holds at arbitrarily late indices. -/
def Recurs (P : ℕ → Prop) : Prop := ∀ N : ℕ, ∃ n, N ≤ n ∧ P n

/-! ## Basic phase facts -/

lemma ph_nonneg (z : ℝ) (n : ℕ) : 0 ≤ ph z n := Int.fract_nonneg _
lemma ph_lt_one (z : ℝ) (n : ℕ) : ph z n < 1 := Int.fract_lt_one _

lemma ph_succ (z : ℝ) (n : ℕ) : ph z (n + 1) = 3 * ph z n - trit z n := by
  have h1 : (3:ℝ) ^ (n + 1) * z
      = 3 * Int.fract ((3:ℝ) ^ n * z) + ((3 * ⌊(3:ℝ) ^ n * z⌋ : ℤ) : ℝ) := by
    have := Int.floor_add_fract ((3:ℝ) ^ n * z)
    push_cast
    rw [pow_succ]
    linarith
  unfold ph trit
  rw [h1, Int.fract_add_intCast]
  unfold ph
  exact (Int.self_sub_floor _).symm

/-- `⌊3^{n+1} z⌋ = 3⌊3^n z⌋ + d_{n+1}(z)`. -/
lemma floor_succ (z : ℝ) (n : ℕ) :
    ⌊(3:ℝ) ^ (n + 1) * z⌋ = 3 * ⌊(3:ℝ) ^ n * z⌋ + trit z n := by
  have h1 : (3:ℝ) ^ (n + 1) * z
      = 3 * Int.fract ((3:ℝ) ^ n * z) + ((3 * ⌊(3:ℝ) ^ n * z⌋ : ℤ) : ℝ) := by
    have := Int.floor_add_fract ((3:ℝ) ^ n * z)
    push_cast
    rw [pow_succ]
    linarith
  rw [h1, Int.floor_add_intCast]
  unfold trit ph
  ring

lemma trit_eq_iff (z : ℝ) (n : ℕ) (d : ℤ) :
    trit z n = d ↔ (d : ℝ) ≤ 3 * ph z n ∧ 3 * ph z n < d + 1 := by
  unfold trit; rw [Int.floor_eq_iff]

lemma trit_zero_iff (z : ℝ) (n : ℕ) : trit z n = 0 ↔ ph z n < 1 / 3 := by
  rw [trit_eq_iff]; push_cast
  have := ph_nonneg z n
  constructor
  · intro h; linarith [h.2]
  · intro h; constructor <;> linarith

lemma trit_one_iff (z : ℝ) (n : ℕ) : trit z n = 1 ↔ 1 / 3 ≤ ph z n ∧ ph z n < 2 / 3 := by
  rw [trit_eq_iff]; push_cast
  constructor
  · intro h; constructor <;> linarith [h.1, h.2]
  · intro h; constructor <;> linarith [h.1, h.2]

lemma trit_two_iff (z : ℝ) (n : ℕ) : trit z n = 2 ↔ 2 / 3 ≤ ph z n := by
  rw [trit_eq_iff]; push_cast
  have := ph_lt_one z n
  constructor
  · intro h; linarith [h.1]
  · intro h; constructor <;> linarith

lemma trit_cases (z : ℝ) (n : ℕ) : trit z n = 0 ∨ trit z n = 1 ∨ trit z n = 2 := by
  have h0 : 0 ≤ trit z n := Int.floor_nonneg.mpr (by linarith [ph_nonneg z n])
  have h3 : trit z n < 3 := by
    unfold trit
    rw [Int.floor_lt]; push_cast; linarith [ph_lt_one z n]
  omega

lemma bin_le (z : ℝ) (n : ℕ) : (bin z n : ℝ) ≤ 6 * ph z n := Int.floor_le _
lemma lt_bin (z : ℝ) (n : ℕ) : 6 * ph z n < bin z n + 1 := Int.lt_floor_add_one _

lemma bin_range (z : ℝ) (n : ℕ) : 0 ≤ bin z n ∧ bin z n < 6 := by
  constructor
  · exact Int.floor_nonneg.mpr (by linarith [ph_nonneg z n])
  · unfold bin; rw [Int.floor_lt]; push_cast; linarith [ph_lt_one z n]

lemma tag_range (s r : ℝ) (n : ℕ) : 0 ≤ tag s r n ∧ tag s r n < 6 := by
  unfold tag; omega

/-- The digit is the bin halved: `d_{n+1} = ⌊bin/2⌋`. -/
lemma trit_of_bin (z : ℝ) (n : ℕ) (d : ℤ) (h1 : 2 * d ≤ bin z n) (h2 : bin z n ≤ 2 * d + 1) :
    trit z n = d := by
  have a : ((2 * d : ℤ) : ℝ) ≤ bin z n := by exact_mod_cast h1
  have b : (bin z n : ℝ) ≤ ((2 * d + 1 : ℤ) : ℝ) := by exact_mod_cast h2
  push_cast at a b
  rw [trit_eq_iff]
  constructor <;> linarith [bin_le z n, lt_bin z n]

lemma trit_eq_bin_div (z : ℝ) (n : ℕ) : trit z n = bin z n / 2 :=
  trit_of_bin z n _ (by omega) (by omega)

lemma ph_lt_half_of_bin (z : ℝ) (n : ℕ) (h : bin z n ≤ 2) : ph z n < 1 / 2 := by
  have : (bin z n : ℝ) ≤ 2 := by exact_mod_cast h
  linarith [lt_bin z n]

lemma half_le_of_bin (z : ℝ) (n : ℕ) (h : 3 ≤ bin z n) : 1 / 2 ≤ ph z n := by
  have : (3 : ℝ) ≤ bin z n := by exact_mod_cast h
  linarith [bin_le z n]

lemma bin_eq_of (z : ℝ) (n : ℕ) (b : ℤ) (h1 : (b : ℝ) ≤ 6 * ph z n) (h2 : 6 * ph z n < b + 1) :
    bin z n = b := by
  unfold bin; rw [Int.floor_eq_iff]; exact ⟨h1, h2⟩

/-! ## §1 Six-bin reduction for an arbitrary split -/

/-- `{3^n (s+r)} = {{3^n s} + {3^n r}}`, recorded as an integer correction `j ∈ {-1, 0}`. -/
lemma ph_add (s r : ℝ) (n : ℕ) :
    ∃ j : ℤ, ph (s + r) n = ph s n + ph r n + j ∧ (j = 0 ∨ j = -1) := by
  have hs := Int.floor_add_fract ((3:ℝ) ^ n * s)
  have hr := Int.floor_add_fract ((3:ℝ) ^ n * r)
  have hz := Int.floor_add_fract ((3:ℝ) ^ n * (s + r))
  set j : ℤ := ⌊(3:ℝ) ^ n * s⌋ + ⌊(3:ℝ) ^ n * r⌋ - ⌊(3:ℝ) ^ n * (s + r)⌋ with hj
  have e : ph (s + r) n = ph s n + ph r n + j := by
    unfold ph; rw [hj]; push_cast
    have : (3:ℝ) ^ n * (s + r) = (3:ℝ) ^ n * s + (3:ℝ) ^ n * r := by ring
    linarith
  refine ⟨j, e, ?_⟩
  have a1 := ph_nonneg s n; have a2 := ph_lt_one s n
  have b1 := ph_nonneg r n; have b2 := ph_lt_one r n
  have c1 := ph_nonneg (s + r) n; have c2 := ph_lt_one (s + r) n
  have l : (-2 : ℝ) < j := by linarith
  have u : (j : ℝ) < 1 := by linarith
  have l' : -2 < j := by exact_mod_cast l
  have u' : j < 1 := by exact_mod_cast u
  omega

/-- **Six-bin reduction.** For any split `z = s + r`, the true bin is the tag or the next bin:
the two bin remainders sum to a number in `[0,2)`. -/
theorem bin_tag (s r : ℝ) (n : ℕ) :
    bin (s + r) n = tag s r n ∨ bin (s + r) n = (tag s r n + 1) % 6 := by
  obtain ⟨j, e, hj⟩ := ph_add s r n
  set u := ⌊6 * ph s n⌋ with hu
  set v := ⌊6 * ph r n⌋ with hv
  set β := bin (s + r) n with hβ
  have u1 : (u : ℝ) ≤ 6 * ph s n := Int.floor_le _
  have u2 : 6 * ph s n < u + 1 := Int.lt_floor_add_one _
  have v1 : (v : ℝ) ≤ 6 * ph r n := Int.floor_le _
  have v2 : 6 * ph r n < v + 1 := Int.lt_floor_add_one _
  have b1 := bin_le (s + r) n
  have b2 := lt_bin (s + r) n
  rw [← hβ] at b1 b2
  have r1 : (β : ℝ) < ((u + v + 6 * j + 2 : ℤ) : ℝ) := by push_cast; linarith
  have r2 : ((u + v + 6 * j : ℤ) : ℝ) < (β : ℝ) + 1 := by push_cast; linarith
  have i1 : β < u + v + 6 * j + 2 := by exact_mod_cast r1
  have i2 : u + v + 6 * j < β + 1 := by exact_mod_cast r2
  have hb := bin_range (s + r) n
  rw [← hβ] at hb
  unfold tag
  rw [← hu, ← hv]
  omega

/-- An even tag `2d` forces the digit `d`. -/
theorem trit_of_tag_even (s r : ℝ) (n : ℕ) (d : ℤ) (hd0 : 0 ≤ d) (hd2 : d ≤ 2)
    (h : tag s r n = 2 * d) : trit (s + r) n = d := by
  have := bin_tag s r n
  have hb := bin_range (s + r) n
  apply trit_of_bin <;> omega

/-- A lower tag `w ∈ {0,1}` puts the true phase below `1/2`. -/
theorem lt_half_of_lowerTag (s r : ℝ) (n : ℕ) (h : LowerTag s r n) : ph (s + r) n < 1 / 2 := by
  unfold LowerTag at h
  have := bin_tag s r n
  have hb := bin_range (s + r) n
  apply ph_lt_half_of_bin; omega

/-- An upper tag `w ∈ {3,4}` puts the true phase at least `1/2`. -/
theorem half_le_of_upperTag (s r : ℝ) (n : ℕ) (h : UpperTag s r n) : Up (s + r) n := by
  unfold UpperTag at h
  have := bin_tag s r n
  have hb := bin_range (s + r) n
  apply half_le_of_bin; omega

/-! ## §2 Switch directions, digits and old tags -/

lemma upSw_range (z : ℝ) (n : ℕ) (h : UpSw z n) : 1 / 6 ≤ ph z n ∧ ph z n < 1 / 3 := by
  obtain ⟨h1, h2⟩ := h
  unfold Up at h1 h2
  rw [ph_succ] at h2
  rcases trit_cases z n with t | t | t
  · have := (trit_zero_iff z n).1 t
    rw [t] at h2; push_cast at h2
    constructor <;> linarith
  · have := (trit_one_iff z n).1 t
    rw [t] at h2; push_cast at h2
    exfalso; linarith
  · have := (trit_two_iff z n).1 t
    exfalso; linarith

lemma dnSw_range (z : ℝ) (n : ℕ) (h : DnSw z n) : 2 / 3 ≤ ph z n ∧ ph z n < 5 / 6 := by
  obtain ⟨h1, h2⟩ := h
  unfold Up at h1 h2
  rw [ph_succ] at h2
  rcases trit_cases z n with t | t | t
  · have := (trit_zero_iff z n).1 t
    exfalso; linarith
  · have := (trit_one_iff z n).1 t
    rw [t] at h2; push_cast at h2
    exfalso; linarith
  · have := (trit_two_iff z n).1 t
    rw [t] at h2; push_cast at h2
    constructor <;> linarith

/-- An upward switch at `n` forces the actual digit `d_{n+1} = 0`. -/
theorem trit_zero_of_upSw (z : ℝ) (n : ℕ) (h : UpSw z n) : trit z n = 0 :=
  (trit_zero_iff z n).2 (upSw_range z n h).2

/-- A downward switch at `n` forces the actual digit `d_{n+1} = 2`. -/
theorem trit_two_of_dnSw (z : ℝ) (n : ℕ) (h : DnSw z n) : trit z n = 2 :=
  (trit_two_iff z n).2 (dnSw_range z n h).1

lemma bin_of_upSw (z : ℝ) (n : ℕ) (h : UpSw z n) : bin z n = 1 := by
  have := upSw_range z n h
  apply bin_eq_of <;> push_cast <;> linarith

lemma bin_of_dnSw (z : ℝ) (n : ℕ) (h : DnSw z n) : bin z n = 4 := by
  have := dnSw_range z n h
  apply bin_eq_of <;> push_cast <;> linarith

/-- For any split, the old tag of an upward switch is a lower tag. -/
theorem lowerTag_of_upSw (s r : ℝ) (n : ℕ) (h : UpSw (s + r) n) : LowerTag s r n := by
  have hb := bin_of_upSw _ n h
  have := bin_tag s r n
  have := tag_range s r n
  unfold LowerTag; omega

/-- For any split, the old tag of a downward switch is an upper tag. -/
theorem upperTag_of_dnSw (s r : ℝ) (n : ℕ) (h : DnSw (s + r) n) : UpperTag s r n := by
  have hb := bin_of_dnSw _ n h
  have := bin_tag s r n
  have := tag_range s r n
  unfold UpperTag; omega

lemma switch_iff (z : ℝ) (n : ℕ) : Switch z n ↔ UpSw z n ∨ DnSw z n := by
  unfold Switch UpSw DnSw
  by_cases a : Up z n <;> by_cases b : Up z (n + 1) <;> simp [a, b]

/-! ## §3 Recurrence equivalences (every real) -/

/-- If digit `0` is absent from `N` on, the phases stay in the upper half from `N` on. -/
lemma up_of_no_zero (z : ℝ) (N : ℕ) (h : ∀ m, N ≤ m → trit z m ≠ 0) :
    ∀ m, N ≤ m → Up z m := by
  intro m hm
  unfold Up
  by_contra hlt
  rw [not_le] at hlt
  set ε := 1 / 2 - ph z m with hε
  have hε0 : 0 < ε := by linarith
  have key : ∀ k : ℕ, 1 / 2 - ph z (m + k) = 3 ^ k * ε := by
    intro k
    induction k with
    | zero => simp [hε]
    | succ k ih =>
      have hpos : 0 < (3:ℝ) ^ k * ε := by positivity
      have hlow : ph z (m + k) < 1 / 2 := by linarith
      have hne : trit z (m + k) ≠ 0 := h (m + k) (by omega)
      have h13 : 1 / 3 ≤ ph z (m + k) := by
        by_contra c; rw [not_le] at c; exact hne ((trit_zero_iff z _).2 c)
      have t1 : trit z (m + k) = 1 := (trit_one_iff z _).2 ⟨h13, by linarith⟩
      rw [show m + (k + 1) = (m + k) + 1 by omega, ph_succ, t1, pow_succ]
      push_cast
      linarith
  obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (1 / ε) (by norm_num : (1:ℝ) < 3)
  have h1 : 1 < (3:ℝ) ^ k * ε := by
    rw [div_lt_iff₀ hε0] at hk; linarith
  have := key k
  linarith [ph_nonneg z (m + k)]

/-- If digit `2` is absent from `N` on, the phases stay at most `1/2` from `N` on. -/
lemma le_half_of_no_two (z : ℝ) (N : ℕ) (h : ∀ m, N ≤ m → trit z m ≠ 2) :
    ∀ m, N ≤ m → ph z m ≤ 1 / 2 := by
  intro m hm
  by_contra hlt
  rw [not_le] at hlt
  set ε := ph z m - 1 / 2 with hε
  have hε0 : 0 < ε := by linarith
  have key : ∀ k : ℕ, ph z (m + k) - 1 / 2 = 3 ^ k * ε := by
    intro k
    induction k with
    | zero => simp [hε]
    | succ k ih =>
      have hpos : 0 < (3:ℝ) ^ k * ε := by positivity
      have hhi : 1 / 2 < ph z (m + k) := by linarith
      have hne : trit z (m + k) ≠ 2 := h (m + k) (by omega)
      have h23 : ph z (m + k) < 2 / 3 := by
        by_contra c; rw [not_lt] at c; exact hne ((trit_two_iff z _).2 c)
      have t1 : trit z (m + k) = 1 := (trit_one_iff z _).2 ⟨by linarith, h23⟩
      rw [show m + (k + 1) = (m + k) + 1 by omega, ph_succ, t1, pow_succ]
      push_cast
      linarith
  obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (1 / ε) (by norm_num : (1:ℝ) < 3)
  have h1 : 1 < (3:ℝ) ^ k * ε := by
    rw [div_lt_iff₀ hε0] at hk; linarith
  have := key k
  linarith [ph_lt_one z (m + k)]

/-- A phase exactly `1/2` is fixed: all later phases are `1/2`. -/
lemma half_forever (z : ℝ) (m : ℕ) (h : ph z m = 1 / 2) : ∀ k, ph z (m + k) = 1 / 2 := by
  intro k
  induction k with
  | zero => simpa using h
  | succ k ih =>
    have t1 : trit z (m + k) = 1 := (trit_one_iff z _).2 ⟨by linarith, by linarith⟩
    rw [show m + (k + 1) = (m + k) + 1 by omega, ph_succ, t1, ih]
    norm_num

/-- **Digit 0 recurs iff the lower half recurs** (every real). -/
theorem recurs_zero_iff (z : ℝ) :
    Recurs (fun n => trit z n = 0) ↔ Recurs (fun n => ph z n < 1 / 2) := by
  constructor
  · intro h N
    obtain ⟨n, hn, t⟩ := h N
    exact ⟨n, hn, by linarith [(trit_zero_iff z n).1 t]⟩
  · intro h N
    by_contra c
    have c' : ∀ m, N ≤ m → trit z m ≠ 0 := fun m hm ht => c ⟨m, hm, ht⟩
    obtain ⟨n, hn, hl⟩ := h N
    have := up_of_no_zero z N c' n hn
    unfold Up at this; linarith

/-- **Digit 2 recurs iff the strict upper half recurs** (every real). -/
theorem recurs_two_iff (z : ℝ) :
    Recurs (fun n => trit z n = 2) ↔ Recurs (fun n => 1 / 2 < ph z n) := by
  constructor
  · intro h N
    obtain ⟨n, hn, t⟩ := h N
    exact ⟨n, hn, by linarith [(trit_two_iff z n).1 t]⟩
  · intro h N
    by_contra c
    have c' : ∀ m, N ≤ m → trit z m ≠ 2 := fun m hm ht => c ⟨m, hm, ht⟩
    obtain ⟨n, hn, hl⟩ := h N
    have := le_half_of_no_two z N c' n hn
    linarith

/-- Boundary counterexample for the non-strict upper half: `z = 1/2` is always `Up`,
but its digit `2` never occurs. -/
theorem half_boundary_counterexample :
    (∀ n, Up (1 / 2) n) ∧ ∀ n, trit (1 / 2) n ≠ 2 := by
  have h0 : ph (1 / 2) 0 = 1 / 2 := by
    unfold ph; rw [pow_zero, one_mul, Int.fract_eq_iff]
    exact ⟨by norm_num, by norm_num, 0, by norm_num⟩
  have hall : ∀ n, ph (1 / 2) n = 1 / 2 := fun n => by
    simpa using half_forever (1 / 2) 0 h0 n
  refine ⟨fun n => by unfold Up; rw [hall n], fun n t => ?_⟩
  have := (trit_two_iff _ n).1 t
  rw [hall n] at this; norm_num at this

/-- Irrational numbers never have phase exactly `1/2`. -/
lemma ph_ne_half_of_irrational (z : ℝ) (hz : Irrational z) (n : ℕ) : ph z n ≠ 1 / 2 := by
  intro h
  have e := Int.floor_add_fract ((3:ℝ) ^ n * z)
  have e' : (3:ℝ) ^ n * z = ⌊(3:ℝ) ^ n * z⌋ + 1 / 2 := by unfold ph at h; linarith
  apply hz
  refine ⟨((⌊(3:ℝ) ^ n * z⌋ : ℚ) + 1 / 2) / 3 ^ n, ?_⟩
  have h3 : (3:ℝ) ^ n ≠ 0 := by positivity
  push_cast
  rw [← e']
  field_simp

/-- Discrete intermediate value: a predicate false at `a` and true at `a + d` switches on
in between. -/
lemma exists_turn_on (P : ℕ → Prop) (a : ℕ) :
    ∀ d : ℕ, ¬ P a → P (a + d) → ∃ n, a ≤ n ∧ n < a + d ∧ ¬ P n ∧ P (n + 1) := by
  intro d
  induction d with
  | zero => intro h0 h1; exact absurd h1 h0
  | succ d ih =>
    intro h0 h1
    by_cases hd : P (a + d)
    · obtain ⟨n, h1', h2', h3', h4'⟩ := ih h0 hd
      exact ⟨n, h1', by omega, h3', h4'⟩
    · exact ⟨a + d, by omega, by omega, hd, by simpa [Nat.add_assoc] using h1⟩

/-- Switches recur iff both halves recur (every real). -/
theorem recurs_switch_iff_halves (z : ℝ) :
    Recurs (Switch z) ↔ Recurs (fun n => ¬ Up z n) ∧ Recurs (Up z) := by
  constructor
  · intro h
    refine ⟨fun N => ?_, fun N => ?_⟩
    · obtain ⟨n, hn, s⟩ := h N
      by_cases a : Up z n
      · exact ⟨n + 1, by omega, fun b => s ⟨fun _ => b, fun _ => a⟩⟩
      · exact ⟨n, hn, a⟩
    · obtain ⟨n, hn, s⟩ := h N
      by_cases a : Up z n
      · exact ⟨n, hn, a⟩
      · refine ⟨n + 1, by omega, ?_⟩
        by_contra b
        exact s ⟨fun x => absurd x a, fun x => absurd x b⟩
  · rintro ⟨hl, hu⟩ N
    obtain ⟨a, ha, hla⟩ := hl N
    obtain ⟨b, hb, hub⟩ := hu a
    obtain ⟨n, h1, _, h3, h4⟩ := exists_turn_on (Up z) a (b - a) hla (by
      rw [show a + (b - a) = b by omega]; exact hub)
    exact ⟨n, by omega, fun e => h3 (e.2 h4)⟩

/-- Upward and downward switches each recur when switches recur. -/
theorem recurs_upSw_dnSw (z : ℝ) (h : Recurs (Switch z)) :
    Recurs (UpSw z) ∧ Recurs (DnSw z) := by
  obtain ⟨hl, hu⟩ := (recurs_switch_iff_halves z).1 h
  refine ⟨fun N => ?_, fun N => ?_⟩
  · obtain ⟨a, ha, hla⟩ := hl N
    obtain ⟨b, hb, hub⟩ := hu a
    obtain ⟨n, h1, _, h3, h4⟩ := exists_turn_on (Up z) a (b - a) hla (by
      rw [show a + (b - a) = b by omega]; exact hub)
    exact ⟨n, by omega, h3, h4⟩
  · obtain ⟨a, ha, hua⟩ := hu N
    obtain ⟨b, hb, hlb⟩ := hl a
    obtain ⟨n, h1, _, h3, h4⟩ := exists_turn_on (fun k => ¬ Up z k) a (b - a)
      (by simpa using hua) (by rw [show a + (b - a) = b by omega]; exact hlb)
    exact ⟨n, by omega, by simpa using h3, h4⟩

/-- **Flip equivalence for all cuts (every real).** Switches of the half indicator recur iff
both outer digits `0` and `2` recur. No irrationality hypothesis is needed. -/
theorem recurs_switch_iff_outer (z : ℝ) :
    Recurs (Switch z) ↔ Recurs (fun n => trit z n = 0) ∧ Recurs (fun n => trit z n = 2) := by
  constructor
  · intro h
    obtain ⟨hU, hD⟩ := recurs_upSw_dnSw z h
    exact ⟨fun N => by obtain ⟨n, hn, s⟩ := hU N; exact ⟨n, hn, trit_zero_of_upSw z n s⟩,
      fun N => by obtain ⟨n, hn, s⟩ := hD N; exact ⟨n, hn, trit_two_of_dnSw z n s⟩⟩
  · rintro ⟨h0, h2⟩
    apply (recurs_switch_iff_halves z).2
    refine ⟨fun N => ?_, fun N => ?_⟩
    · obtain ⟨n, hn, t⟩ := h0 N
      exact ⟨n, hn, by unfold Up; linarith [(trit_zero_iff z n).1 t]⟩
    · obtain ⟨n, hn, t⟩ := h2 N
      exact ⟨n, hn, by unfold Up; linarith [(trit_two_iff z n).1 t]⟩

/-! ### Tag consequences for the original digits (any split) -/

/-- Arbitrarily late lower tags force digit `0` to recur (every real, any split). -/
theorem recurs_zero_of_lowerTag (s r : ℝ) (h : Recurs (LowerTag s r)) :
    Recurs (fun n => trit (s + r) n = 0) :=
  (recurs_zero_iff _).2 fun N => by
    obtain ⟨n, hn, t⟩ := h N; exact ⟨n, hn, lt_half_of_lowerTag s r n t⟩

/-- Arbitrarily late upper tags force digit `2` to recur, provided no phase equals `1/2`
(e.g. irrational `s + r`; see `half_boundary_counterexample` for why this is needed). -/
theorem recurs_two_of_upperTag (s r : ℝ) (hz : ∀ n, ph (s + r) n ≠ 1 / 2)
    (h : Recurs (UpperTag s r)) : Recurs (fun n => trit (s + r) n = 2) :=
  (recurs_two_iff _).2 fun N => by
    obtain ⟨n, hn, t⟩ := h N
    exact ⟨n, hn, lt_of_le_of_ne (half_le_of_upperTag s r n t) (Ne.symm (hz n))⟩

theorem recurs_two_of_upperTag_irrational (s r : ℝ) (hz : Irrational (s + r))
    (h : Recurs (UpperTag s r)) : Recurs (fun n => trit (s + r) n = 2) :=
  recurs_two_of_upperTag s r (ph_ne_half_of_irrational _ hz) h

/-- **Two-sided tag test (every real, any split).** Lower and upper tags each at arbitrarily
late cuts force infinitely many switches, hence both outer digits recur. -/
theorem outer_of_two_sided_tags (s r : ℝ) (hl : Recurs (LowerTag s r))
    (hu : Recurs (UpperTag s r)) :
    Recurs (Switch (s + r)) ∧ Recurs (fun n => trit (s + r) n = 0) ∧
      Recurs (fun n => trit (s + r) n = 2) := by
  have hs : Recurs (Switch (s + r)) := (recurs_switch_iff_halves _).2
    ⟨fun N => by
      obtain ⟨n, hn, t⟩ := hl N
      exact ⟨n, hn, by unfold Up; linarith [lt_half_of_lowerTag s r n t]⟩,
     fun N => by
      obtain ⟨n, hn, t⟩ := hu N
      exact ⟨n, hn, half_le_of_upperTag s r n t⟩⟩
  exact ⟨hs, (recurs_switch_iff_outer _).1 hs⟩

/-- Arbitrarily late even tags `2d` force digit `d` to recur. -/
theorem recurs_digit_of_even_tag (s r : ℝ) (d : ℤ) (hd0 : 0 ≤ d) (hd2 : d ≤ 2)
    (h : Recurs (fun n => tag s r n = 2 * d)) : Recurs (fun n => trit (s + r) n = d) :=
  fun N => by
    obtain ⟨n, hn, t⟩ := h N
    exact ⟨n, hn, trit_of_tag_even s r n d hd0 hd2 t⟩

/-! ## §4 Exact finite flip count -/

/-- `C_d(z;N)`: number of digits equal to `d` among `d_1,…,d_N`. -/
def C (z : ℝ) (d : ℤ) (N : ℕ) : ℕ := ((range N).filter (fun n => trit z n = d)).card
/-- Switches among cuts `0,…,N`. -/
def SwC (z : ℝ) (N : ℕ) : ℕ := ((range N).filter (Switch z)).card
/-- Upward switches among cuts `0,…,N`. -/
def UpC (z : ℝ) (N : ℕ) : ℕ := ((range N).filter (UpSw z)).card
/-- Downward switches among cuts `0,…,N`. -/
def DnC (z : ℝ) (N : ℕ) : ℕ := ((range N).filter (DnSw z)).card

/-- Even-tag counts are bounded by the corresponding digit counts. -/
theorem even_tag_count_le (s r : ℝ) (d : ℤ) (hd0 : 0 ≤ d) (hd2 : d ≤ 2) (N : ℕ) :
    ((range N).filter (fun n => tag s r n = 2 * d)).card ≤ C (s + r) d N := by
  unfold C
  apply Finset.card_le_card
  intro n hn
  rw [Finset.mem_filter] at hn ⊢
  exact ⟨hn.1, trit_of_tag_even s r n d hd0 hd2 hn.2⟩

lemma UpC_le_C0 (z : ℝ) (N : ℕ) : UpC z N ≤ C z 0 N := by
  unfold UpC C
  apply Finset.card_le_card
  intro n hn
  rw [Finset.mem_filter] at hn ⊢
  exact ⟨hn.1, trit_zero_of_upSw z n hn.2⟩

lemma DnC_le_C2 (z : ℝ) (N : ℕ) : DnC z N ≤ C z 2 N := by
  unfold DnC C
  apply Finset.card_le_card
  intro n hn
  rw [Finset.mem_filter] at hn ⊢
  exact ⟨hn.1, trit_two_of_dnSw z n hn.2⟩

lemma SwC_eq (z : ℝ) (N : ℕ) : SwC z N = UpC z N + DnC z N := by
  unfold SwC UpC DnC
  rw [Finset.card_filter, Finset.card_filter, Finset.card_filter, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun n _ => ?_
  unfold Switch UpSw DnSw
  by_cases a : Up z n <;> by_cases b : Up z (n + 1) <;> simp [a, b]

lemma UpC_sub_DnC (z : ℝ) (N : ℕ) :
    (UpC z N : ℤ) - DnC z N = (if Up z N then 1 else 0) - (if Up z 0 then 1 else 0) := by
  have hU : (UpC z N : ℤ) = ∑ n ∈ range N, (if UpSw z n then (1 : ℤ) else 0) := by
    unfold UpC; rw [Finset.card_filter]; push_cast; rfl
  have hD : (DnC z N : ℤ) = ∑ n ∈ range N, (if DnSw z n then (1 : ℤ) else 0) := by
    unfold DnC; rw [Finset.card_filter]; push_cast; rfl
  rw [hU, hD, ← Finset.sum_sub_distrib]
  rw [← Finset.sum_range_sub (fun n => if Up z n then (1 : ℤ) else 0) N]
  refine Finset.sum_congr rfl fun n _ => ?_
  unfold UpSw DnSw
  by_cases a : Up z n <;> by_cases b : Up z (n + 1) <;> simp [a, b]

/-- **Exact finite flip count (every real `z`, every `N`).**
`Sw = Up + Dn`, `Up − Dn = σ_N − σ_0 ∈ {−1,0,1}`, `Up ≤ C₀`, `Dn ≤ C₂`, and therefore
`Sw ≤ 2·min(C₀, C₂) + 1`. -/
theorem flip_count (z : ℝ) (N : ℕ) :
    SwC z N = UpC z N + DnC z N ∧
    (UpC z N : ℤ) - DnC z N = (if Up z N then 1 else 0) - (if Up z 0 then 1 else 0) ∧
    UpC z N ≤ C z 0 N ∧ DnC z N ≤ C z 2 N ∧
    SwC z N ≤ 2 * min (C z 0 N) (C z 2 N) + 1 := by
  have h1 := SwC_eq z N
  have h2 := UpC_sub_DnC z N
  have h3 := UpC_le_C0 z N
  have h4 := DnC_le_C2 z N
  refine ⟨h1, h2, h3, h4, ?_⟩
  by_cases a : Up z N <;> by_cases b : Up z 0 <;> simp [a, b] at h2 <;> omega

/-! ## §5 Half orientation: `z = x/2` -/

/-- Exact half-scale phase, including the integer carry:
`{3^n x/2} = (⌊3^n x⌋ mod 2)/2 + {3^n x}/2`. -/
lemma ph_half (x : ℝ) (n : ℕ) :
    ph (x / 2) n = ((⌊(3:ℝ) ^ n * x⌋ % 2 : ℤ) : ℝ) / 2 + ph x n / 2 := by
  set f := ⌊(3:ℝ) ^ n * x⌋ with hf
  have hdm := Int.mul_ediv_add_emod f 2
  have hp0 : 0 ≤ f % 2 := Int.emod_nonneg f (by norm_num)
  have hp1 : f % 2 < 2 := Int.emod_lt_of_pos f (by norm_num)
  have hp : ((f % 2 : ℤ) : ℝ) = 0 ∨ ((f % 2 : ℤ) : ℝ) = 1 := by
    rcases (by omega : f % 2 = 0 ∨ f % 2 = 1) with h | h <;> simp [h]
  have e := Int.floor_add_fract ((3:ℝ) ^ n * x)
  have a0 := ph_nonneg x n
  have a1 := ph_lt_one x n
  unfold ph at a0 a1 ⊢
  rw [Int.fract_eq_iff]
  refine ⟨?_, ?_, f / 2, ?_⟩
  · rcases hp with h | h <;> rw [h] <;> linarith
  · rcases hp with h | h <;> rw [h] <;> linarith
  · have hc0 : ((f : ℤ) : ℝ) = ((2 * (f / 2) + f % 2 : ℤ) : ℝ) := by exact_mod_cast hdm.symm
    have hc : ((f : ℤ) : ℝ) = ((f % 2 : ℤ) : ℝ) + 2 * ((f / 2 : ℤ) : ℝ) := by
      rw [hc0]; push_cast; ring
    rw [← hf] at e
    have : (3:ℝ) ^ n * (x / 2) = ((3:ℝ) ^ n * x) / 2 := by ring
    rw [this]
    linarith

/-- **Half-scale bins with carries:** `bin(x/2) = 3·(⌊3^n x⌋ mod 2) + d_{n+1}(x)`. -/
theorem bin_half (x : ℝ) (n : ℕ) :
    bin (x / 2) n = 3 * (⌊(3:ℝ) ^ n * x⌋ % 2) + trit x n := by
  unfold bin trit
  rw [ph_half]
  have : 6 * (((⌊(3:ℝ) ^ n * x⌋ % 2 : ℤ) : ℝ) / 2 + ph x n / 2)
      = 3 * ph x n + ((3 * (⌊(3:ℝ) ^ n * x⌋ % 2) : ℤ) : ℝ) := by push_cast; ring
  rw [this, Int.floor_add_intCast]
  ring

/-- The half indicator of `x/2` is the parity of `⌊3^n x⌋`. -/
theorem up_half_iff (x : ℝ) (n : ℕ) : Up (x / 2) n ↔ ⌊(3:ℝ) ^ n * x⌋ % 2 = 1 := by
  have hb := bin_half x n
  have ht := trit_cases x n
  have hr := bin_range (x / 2) n
  constructor
  · intro h
    have : 3 ≤ bin (x / 2) n := by
      by_contra c; rw [not_le] at c
      have := ph_lt_half_of_bin (x / 2) n (by omega)
      unfold Up at h; linarith
    omega
  · intro h
    exact half_le_of_bin (x / 2) n (by omega)

/-- **Half switch = middle digit:** the half indicator of `x/2` flips between `n` and `n+1`
exactly when `d_{n+1}(x) = 1`. -/
theorem switch_half_iff (x : ℝ) (n : ℕ) : Switch (x / 2) n ↔ trit x n = 1 := by
  unfold Switch
  rw [up_half_iff, up_half_iff, floor_succ]
  have := trit_cases x n
  constructor
  · intro h; omega
  · intro h; omega

/-- **Exact half count:** the number of switches of `x/2` among cuts `0,…,N` equals `C₁(x;N)`. -/
theorem SwC_half (x : ℝ) (N : ℕ) : SwC (x / 2) N = C x 1 N := by
  unfold SwC C
  congr 1
  exact Finset.filter_congr fun n _ => switch_half_iff x n

/-- Half-scale count consequence: `C₁(x;N) ≤ 2·min(C₀(x/2;N), C₂(x/2;N)) + 1`, with the exact
decomposition `C₁(x;N) = Up + Dn` of `x/2`. -/
theorem middle_count_half (x : ℝ) (N : ℕ) :
    C x 1 N = UpC (x / 2) N + DnC (x / 2) N ∧
    C x 1 N ≤ 2 * min (C (x / 2) 0 N) (C (x / 2) 2 N) + 1 := by
  have h := flip_count (x / 2) N
  rw [SwC_half] at h
  exact ⟨h.1, h.2.2.2.2⟩

/-- The middle digit of `x` recurs iff both parities of `⌊3^n x⌋` recur, iff both outer digits
of `x/2` recur. -/
theorem recurs_middle_iff (x : ℝ) :
    (Recurs (fun n => trit x n = 1) ↔ Recurs (Switch (x / 2))) ∧
    (Recurs (fun n => trit x n = 1) ↔
      Recurs (fun n => ⌊(3:ℝ) ^ n * x⌋ % 2 = 0) ∧ Recurs (fun n => ⌊(3:ℝ) ^ n * x⌋ % 2 = 1)) ∧
    (Recurs (fun n => trit x n = 1) ↔
      Recurs (fun n => trit (x / 2) n = 0) ∧ Recurs (fun n => trit (x / 2) n = 2)) := by
  have e1 : Recurs (fun n => trit x n = 1) ↔ Recurs (Switch (x / 2)) := by
    constructor
    · intro h N; obtain ⟨n, hn, t⟩ := h N; exact ⟨n, hn, (switch_half_iff x n).2 t⟩
    · intro h N; obtain ⟨n, hn, t⟩ := h N; exact ⟨n, hn, (switch_half_iff x n).1 t⟩
  refine ⟨e1, ?_, e1.trans (recurs_switch_iff_outer _)⟩
  rw [e1, recurs_switch_iff_halves]
  have p : ∀ n, (¬ Up (x / 2) n ↔ ⌊(3:ℝ) ^ n * x⌋ % 2 = 0) := fun n => by
    rw [up_half_iff]; omega
  constructor
  · rintro ⟨a, b⟩
    exact ⟨fun N => by obtain ⟨n, hn, t⟩ := a N; exact ⟨n, hn, (p n).1 t⟩,
      fun N => by obtain ⟨n, hn, t⟩ := b N; exact ⟨n, hn, (up_half_iff x n).1 t⟩⟩
  · rintro ⟨a, b⟩
    exact ⟨fun N => by obtain ⟨n, hn, t⟩ := a N; exact ⟨n, hn, (p n).2 t⟩,
      fun N => by obtain ⟨n, hn, t⟩ := b N; exact ⟨n, hn, (up_half_iff x n).2 t⟩⟩

/-- Half-scale tags read parities: for the halved split `x/2 = s/2 + r/2`, a lower tag forces
`⌊3^n x⌋` even and an upper tag forces it odd. -/
theorem parity_of_half_tags (s r : ℝ) (n : ℕ) :
    (LowerTag (s / 2) (r / 2) n → ⌊(3:ℝ) ^ n * (s + r)⌋ % 2 = 0) ∧
    (UpperTag (s / 2) (r / 2) n → ⌊(3:ℝ) ^ n * (s + r)⌋ % 2 = 1) := by
  have e : s / 2 + r / 2 = (s + r) / 2 := by ring
  constructor
  · intro h
    have h1 := lt_half_of_lowerTag _ _ n h
    rw [e] at h1
    have : ¬ Up ((s + r) / 2) n := by unfold Up; linarith
    rw [up_half_iff] at this; omega
  · intro h
    have h1 := half_le_of_upperTag _ _ n h
    rw [e] at h1
    exact (up_half_iff _ n).1 h1

/-- **Two-sided test at `x/2` alone gives the middle digit of `x`** (every real, any split):
lower and upper tags of the halved split each at arbitrarily late cuts force `d = 1` to recur. -/
theorem middle_of_two_sided_half_tags (s r : ℝ) (hl : Recurs (LowerTag (s / 2) (r / 2)))
    (hu : Recurs (UpperTag (s / 2) (r / 2))) : Recurs (fun n => trit (s + r) n = 1) := by
  have e : s / 2 + r / 2 = (s + r) / 2 := by ring
  have h := (outer_of_two_sided_tags _ _ hl hu).1
  rw [e] at h
  exact (recurs_middle_iff (s + r)).1.2 h

/-! ## §6 Centered displacements and closed polygons -/

/-- Centered representative `⟨t⟩ = t − ⌊t + 1/2⌋ ∈ [−1/2, 1/2)`. -/
def cen (t : ℝ) : ℝ := t - ⌊t + 1 / 2⌋

lemma cen_eq (t : ℝ) (k : ℤ) (h1 : -(1 / 2) ≤ t - k) (h2 : t - k < 1 / 2) : cen t = t - k := by
  unfold cen
  have : ⌊t + 1 / 2⌋ = k := by rw [Int.floor_eq_iff]; constructor <;> linarith
  rw [this]

lemma cen_add_int (t : ℝ) (k : ℤ) : cen (t + k) = cen t := by
  unfold cen
  rw [show t + k + 1 / 2 = (t + 1 / 2) + k by ring, Int.floor_add_intCast]
  push_cast; ring

/-- Centered displacement between cuts `a` and `b`: `⟨(3^b − 3^a) z⟩`. -/
def edge (z : ℝ) (a b : ℕ) : ℝ := cen (((3:ℝ) ^ b - 3 ^ a) * z)

lemma edge_eq (z : ℝ) (a b : ℕ) : edge z a b = cen (ph z b - ph z a) := by
  unfold edge ph
  have ea := Int.floor_add_fract ((3:ℝ) ^ a * z)
  have eb := Int.floor_add_fract ((3:ℝ) ^ b * z)
  have : ((3:ℝ) ^ b - 3 ^ a) * z
      = (Int.fract ((3:ℝ) ^ b * z) - Int.fract ((3:ℝ) ^ a * z))
        + ((⌊(3:ℝ) ^ b * z⌋ - ⌊(3:ℝ) ^ a * z⌋ : ℤ) : ℝ) := by
    push_cast; linarith
  rw [this, cen_add_int]

/-- Centered sum along the cut sequence `c 0, c 1, …, c m`. -/
def poly (z : ℝ) (c : ℕ → ℕ) (m : ℕ) : ℝ := ∑ i ∈ range m, edge z (c i) (c (i + 1))

/-- A closed polygon has integer centered sum: exactly minus the sum of rounding integers. -/
theorem poly_int (z : ℝ) (c : ℕ → ℕ) (m : ℕ) (hc : c m = c 0) :
    poly z c m = -∑ i ∈ range m,
      ((⌊((3:ℝ) ^ c (i + 1) - 3 ^ c i) * z + 1 / 2⌋ : ℤ) : ℝ) := by
  unfold poly edge cen
  rw [Finset.sum_sub_distrib]
  have : ∑ i ∈ range m, ((3:ℝ) ^ c (i + 1) - 3 ^ c i) * z = 0 := by
    have := Finset.sum_range_sub (fun i => (3:ℝ) ^ c i * z) m
    rw [hc, sub_self] at this
    rw [← this]; refine Finset.sum_congr rfl fun i _ => ?_; ring
  rw [this]; ring

/-- Without centering, every closed polygon sum of exact phase differences vanishes. -/
theorem uncentered_zero (z : ℝ) (c : ℕ → ℕ) (m : ℕ) (hc : c m = c 0) :
    ∑ i ∈ range m, (ph z (c (i + 1)) - ph z (c i)) = 0 := by
  rw [Finset.sum_range_sub (fun i => ph z (c i)) m, hc, sub_self]

/-- **Open half-arc vanishing.** If every phase of a closed cut polygon has a lift in one
open interval of length `1/2`, the centered sum is zero. -/
theorem poly_zero_of_arc (z : ℝ) (c : ℕ → ℕ) (m : ℕ) (hc : c m = c 0) (a : ℝ)
    (h : ∀ i, i ≤ m → ∃ k : ℤ, a < ph z (c i) + k ∧ ph z (c i) + k < a + 1 / 2) :
    poly z c m = 0 := by
  have h' : ∀ i, ∃ k : ℤ, i ≤ m → a < ph z (c i) + k ∧ ph z (c i) + k < a + 1 / 2 := by
    intro i
    by_cases hi : i ≤ m
    · obtain ⟨k, hk⟩ := h i hi; exact ⟨k, fun _ => hk⟩
    · exact ⟨0, fun h => absurd h hi⟩
  choose k hk using h'
  set y : ℕ → ℝ := fun i => ph z (c i) + k i with hy
  have hedge : ∀ i, i < m → edge z (c i) (c (i + 1)) = y (i + 1) - y i := by
    intro i hi
    rw [edge_eq]
    have a1 := hk i (by omega)
    have a2 := hk (i + 1) (by omega)
    have := cen_eq (ph z (c (i + 1)) - ph z (c i)) (k i - k (i + 1))
      (by push_cast; linarith) (by push_cast; linarith)
    rw [this, hy]; push_cast; ring
  unfold poly
  rw [Finset.sum_congr rfl fun i hi => hedge i (Finset.mem_range.mp hi),
    Finset.sum_range_sub y m]
  have b0 := hk 0 (by omega)
  have bm := hk m le_rfl
  rw [hc] at bm
  have d1 : ((k m - k 0 : ℤ) : ℝ) < 1 := by push_cast; linarith
  have d2 : (-1 : ℝ) < ((k m - k 0 : ℤ) : ℝ) := by push_cast; linarith
  have e1 : k m - k 0 < 1 := by exact_mod_cast d1
  have e2 : -1 < k m - k 0 := by exact_mod_cast d2
  have : k m = k 0 := by omega
  rw [hy]; simp only; rw [hc, this]; ring

/-- All phases in the lower half `[0,1/2)`: centered closed sum zero. -/
theorem poly_zero_of_lower (z : ℝ) (c : ℕ → ℕ) (m : ℕ) (hc : c m = c 0)
    (h : ∀ i, i ≤ m → ph z (c i) < 1 / 2) : poly z c m = 0 := by
  obtain ⟨i0, hi0, hmax⟩ := Finset.exists_max_image (range (m + 1)) (fun i => ph z (c i))
    ⟨0, by simp⟩
  have hM : ph z (c i0) < 1 / 2 := h i0 (by simp at hi0; omega)
  apply poly_zero_of_arc z c m hc ((ph z (c i0) - 1 / 2) / 2)
  intro i hi
  have := hmax i (by simp; omega)
  exact ⟨0, by push_cast; linarith [ph_nonneg z (c i)], by push_cast; linarith⟩

/-- All phases in the upper half `[1/2,1)`: centered closed sum zero. -/
theorem poly_zero_of_upper (z : ℝ) (c : ℕ → ℕ) (m : ℕ) (hc : c m = c 0)
    (h : ∀ i, i ≤ m → Up z (c i)) : poly z c m = 0 := by
  obtain ⟨i0, hi0, hmax⟩ := Finset.exists_max_image (range (m + 1)) (fun i => ph z (c i))
    ⟨0, by simp⟩
  have hM : ph z (c i0) < 1 := ph_lt_one z _
  apply poly_zero_of_arc z c m hc (ph z (c i0) / 2)
  intro i hi
  have := hmax i (by simp; omega)
  have hu := h i hi
  unfold Up at hu
  exact ⟨0, by push_cast; linarith, by push_cast; linarith⟩

/-- A nonzero closed centered sum meets both halves. -/
theorem meets_both_of_poly_ne_zero (z : ℝ) (c : ℕ → ℕ) (m : ℕ) (hc : c m = c 0)
    (h : poly z c m ≠ 0) :
    (∃ i, i ≤ m ∧ ph z (c i) < 1 / 2) ∧ (∃ i, i ≤ m ∧ Up z (c i)) := by
  constructor
  · by_contra hn
    apply h; apply poly_zero_of_upper z c m hc
    intro i hi
    by_contra hu
    exact hn ⟨i, hi, by unfold Up at hu; linarith⟩
  · by_contra hn
    apply h; apply poly_zero_of_lower z c m hc
    intro i hi
    by_contra hl
    exact hn ⟨i, hi, by unfold Up; linarith⟩

/-- The four-cut witness polygon `n → m → n+1 → m+1 → n`. -/
def wit (n m : ℕ) (i : ℕ) : ℕ :=
  if i = 0 then n else if i = 1 then m else if i = 2 then n + 1 else if i = 3 then m + 1 else n

/-- **Explicit witness.** At an upward switch `n` and a downward switch `m` the centered sum of
the closed polygon `n → m → n+1 → m+1 → n` is `+1` if `{3^m z} − {3^n z} < 1/2` and `−1`
otherwise; in particular it is nonzero. -/
theorem poly_wit (z : ℝ) (n m : ℕ) (hn : UpSw z n) (hm : DnSw z m) :
    (ph z m - ph z n < 1 / 2 → poly z (wit n m) 4 = 1) ∧
    (1 / 2 ≤ ph z m - ph z n → poly z (wit n m) 4 = -1) := by
  have rn := upSw_range z n hn
  have rm := dnSw_range z m hm
  have Pn : ph z (n + 1) = 3 * ph z n := by
    rw [ph_succ, trit_zero_of_upSw z n hn]; push_cast; ring
  have Qm : ph z (m + 1) = 3 * ph z m - 2 := by
    rw [ph_succ, trit_two_of_dnSw z m hm]; push_cast; ring
  have hsum : poly z (wit n m) 4 = edge z n m + edge z m (n + 1) + edge z (n + 1) (m + 1)
      + edge z (m + 1) n := by
    unfold poly wit
    simp [Finset.sum_range_succ]
  rw [hsum, edge_eq, edge_eq, edge_eq, edge_eq, Pn, Qm]
  set p := ph z n
  set q := ph z m
  have e2 : cen (3 * p - q) = 3 * p - q := by
    have := cen_eq (3 * p - q) 0 (by push_cast; linarith) (by push_cast; linarith)
    simpa using this
  have e4 : cen (p - (3 * q - 2)) = p - (3 * q - 2) := by
    have := cen_eq (p - (3 * q - 2)) 0 (by push_cast; linarith) (by push_cast; linarith)
    simpa using this
  rw [e2, e4]
  constructor
  · intro h
    have e1 : cen (q - p) = q - p := by
      have := cen_eq (q - p) 0 (by push_cast; linarith) (by push_cast; linarith)
      simpa using this
    have e3 : cen (3 * q - 2 - 3 * p) = 3 * q - 2 - 3 * p + 1 := by
      have := cen_eq (3 * q - 2 - 3 * p) (-1) (by push_cast; linarith) (by push_cast; linarith)
      rw [this]; push_cast; ring
    rw [e1, e3]; ring
  · intro h
    have e1 : cen (q - p) = q - p - 1 := by
      have := cen_eq (q - p) 1 (by push_cast; linarith) (by push_cast; linarith)
      rw [this]; push_cast; ring
    have e3 : cen (3 * q - 2 - 3 * p) = 3 * q - 2 - 3 * p := by
      have := cen_eq (3 * q - 2 - 3 * p) 0 (by push_cast; linarith) (by push_cast; linarith)
      simpa using this
    rw [e1, e3]; ring

lemma poly_wit_ne_zero (z : ℝ) (n m : ℕ) (hn : UpSw z n) (hm : DnSw z m) :
    poly z (wit n m) 4 ≠ 0 := by
  have := poly_wit z n m hn hm
  by_cases h : ph z m - ph z n < 1 / 2
  · rw [this.1 h]; norm_num
  · rw [this.2 (by linarith)]; norm_num

/-- Nonzero closed centered polygons occur on arbitrarily late cuts. -/
def PolyRecurs (z : ℝ) : Prop :=
  ∀ N : ℕ, ∃ (c : ℕ → ℕ) (m : ℕ), c m = c 0 ∧ (∀ i, i ≤ m → N ≤ c i) ∧ poly z c m ≠ 0

/-- **Centered-polygon equivalence for all cuts (every real).** Nonzero closed centered polygons
on arbitrarily late cuts exist iff switches recur iff both outer digits `0` and `2` recur. -/
theorem polyRecurs_iff (z : ℝ) :
    (PolyRecurs z ↔ Recurs (Switch z)) ∧
    (PolyRecurs z ↔ Recurs (fun n => trit z n = 0) ∧ Recurs (fun n => trit z n = 2)) := by
  have key : PolyRecurs z ↔ Recurs (Switch z) := by
    constructor
    · intro h
      apply (recurs_switch_iff_halves z).2
      refine ⟨fun N => ?_, fun N => ?_⟩
      · obtain ⟨c, m, hc, hN, hp⟩ := h N
        obtain ⟨i, hi, hl⟩ := (meets_both_of_poly_ne_zero z c m hc hp).1
        exact ⟨c i, hN i hi, by unfold Up; linarith⟩
      · obtain ⟨c, m, hc, hN, hp⟩ := h N
        obtain ⟨i, hi, hu⟩ := (meets_both_of_poly_ne_zero z c m hc hp).2
        exact ⟨c i, hN i hi, hu⟩
    · intro h N
      obtain ⟨hU, hD⟩ := recurs_upSw_dnSw z h
      obtain ⟨n, hn, sn⟩ := hU N
      obtain ⟨m, hm, sm⟩ := hD N
      refine ⟨wit n m, 4, by simp [wit], fun i _ => ?_, poly_wit_ne_zero z n m sn sm⟩
      unfold wit; split_ifs <;> omega
  exact ⟨key, key.trans (recurs_switch_iff_outer z)⟩

/-- **Half-scale polygons and the middle digit (every real).** Nonzero closed centered polygons
of `x/2` on arbitrarily late cuts exist iff the digit `1` of `x` recurs. -/
theorem polyRecurs_half_iff (x : ℝ) :
    PolyRecurs (x / 2) ↔ Recurs (fun n => trit x n = 1) :=
  (polyRecurs_iff (x / 2)).1.trans (recurs_middle_iff x).1.symm

end NormalityChecker.Phase77Tag
