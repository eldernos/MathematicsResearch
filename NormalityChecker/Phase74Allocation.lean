module

public import Mathlib.Algebra.Order.Floor.Ring
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Complex.Exponential
public import Mathlib.Analysis.SpecialFunctions.ExpDeriv
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
public import Mathlib.NumberTheory.Real.Irrational
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.IntervalCases
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Allocation of occupied balanced ternary positions

Cut n precedes fractional position n+1. Thus `corr z n` is b_{n+1}, and
`trit z n` is the greedy digit at that same position. The window with cut a
and width w contains the positions a+1 through a+w, including both ends.
-/

noncomputable section
namespace NormalityChecker.Phase74Allocation

def phase (z : ℝ) (n : ℕ) : ℝ := 3 ^ n * z

def A (z : ℝ) (n : ℕ) : ℤ := ⌊phase z n + 1 / 2⌋

def rem (z : ℝ) (n : ℕ) : ℝ := phase z n - A z n

def corr (z : ℝ) (n : ℕ) : ℤ := A z (n+1) - 3 * A z n

def trit (z : ℝ) (n : ℕ) : ℤ := ⌊3 * Int.fract (phase z n)⌋

def side (z : ℝ) (n : ℕ) : ℤ := if rem z n < 0 then -1 else 1

/-- The two occupied places are consecutive in the occupied subsequence. -/
def Next (z : ℝ) (i j : ℕ) : Prop :=
  i < j ∧ corr z i ≠ 0 ∧ corr z j ≠ 0 ∧ ∀ k, i < k → k < j → corr z k = 0

variable {z : ℝ} {i j : ℕ}

theorem phase_succ (z : ℝ) (n : ℕ) : phase z (n+1) = 3 * phase z n := by
  simp only [phase, pow_succ]
  ring

theorem trit_floor (z : ℝ) (n : ℕ) :
    trit z n = ⌊phase z (n+1)⌋ - 3 * ⌊phase z n⌋ := by
  rw [trit, Int.fract, mul_sub, phase_succ, ← Int.floor_sub_intCast]
  push_cast
  rfl

theorem rem_bounds (hz : Irrational z) (n : ℕ) :
    -(1/2 : ℝ) < rem z n ∧ rem z n < 1/2 ∧ rem z n ≠ 0 := by
  have hi : Irrational (phase z n) := by
    simpa only [phase, Nat.cast_pow, Nat.cast_ofNat] using
      hz.natCast_mul (m := 3 ^ n) (by positivity)
  have ht : Irrational (2 * phase z n) := by
    simpa using hi.natCast_mul (m := 2) (by decide)
  have h := ht.ne_int (2 * A z n - 1)
  push_cast at h
  have hl : (A z n : ℝ) ≤ phase z n + 1 / 2 := Int.floor_le _
  have hu : phase z n + 1 / 2 < (A z n : ℝ) + 1 := Int.lt_floor_add_one _
  unfold rem
  exact ⟨by by_contra he; apply h; linarith, by linarith, sub_ne_zero.mpr (hi.ne_int _)⟩

theorem balance (z : ℝ) (n : ℕ) :
    3 * rem z n = (corr z n : ℝ) + rem z (n+1) := by
  simp only [rem, corr, phase_succ]
  push_cast
  ring

theorem side_cases (z : ℝ) (n : ℕ) : side z n = -1 ∨ side z n = 1 := by
  unfold side
  split <;> simp

theorem corr_cases (hz : Irrational z) (n : ℕ) :
    corr z n = -1 ∨ corr z n = 0 ∨ corr z n = 1 := by
  obtain ⟨hl, hu, _⟩ := rem_bounds hz n
  obtain ⟨hl', hu', _⟩ := rem_bounds hz (n+1)
  have hb := balance z n
  have h : (-2 : ℤ) < corr z n ∧ corr z n < 2 := by
    exact_mod_cast (show (-2 : ℝ) < corr z n ∧ (corr z n : ℝ) < 2 from
      ⟨by linarith, by linarith⟩)
  omega

theorem side_occupied (hz : Irrational z) (h : corr z i ≠ 0) :
    side z i = corr z i := by
  obtain ⟨hl, hu, _⟩ := rem_bounds hz (i+1)
  have hb := balance z i
  rcases corr_cases hz i with he | he | he
  · rw [he] at hb ⊢
    norm_num at hb
    exact ite_eq_left (by linarith : rem z i < 0)
  · exact (h he).elim
  · rw [he] at hb ⊢
    norm_num at hb
    exact ite_eq_right (by linarith : ¬rem z i < 0)

theorem side_zero (h : corr z i = 0) : side z (i+1) = side z i := by
  have hb := balance z i
  rw [h, Int.cast_zero, zero_add] at hb
  have hs : rem z (i+1) < 0 ↔ rem z i < 0 := by constructor <;> intro <;> linarith
  simp only [side, hs]

theorem side_gap (hij : i ≤ j) (h : ∀ k, i ≤ k → k < j → corr z k = 0) :
    side z j = side z i := by
  induction j, hij using Nat.le_induction with
  | base => rfl
  | succ j hij ih =>
    rw [side_zero (h j hij (by omega))]
    exact ih fun k hk hkj => h k hk (by omega)

/-- Irrationality rules out a final occupied place, however long the gap. -/
theorem occupied_after (hz : Irrational z) (a : ℕ) :
    ∃ j, a ≤ j ∧ corr z j ≠ 0 := by
  by_contra! h
  have grow (m : ℕ) : rem z (a+m) = 3 ^ m * rem z a := by
    induction m with
    | zero => simp
    | succ m ih =>
      have hb := balance z (a+m)
      rw [h _ (by omega), Int.cast_zero, zero_add] at hb
      rw [← Nat.add_assoc, ← hb, ih, pow_succ]
      ring
  have hp := abs_pos.mpr (rem_bounds hz a).2.2
  obtain ⟨m, hm⟩ := pow_unbounded_of_one_lt ((1/2) / |rem z a|) (by norm_num : (1 : ℝ) < 3)
  have hu : |rem z (a+m)| < 1/2 :=
    abs_lt.mpr ⟨(rem_bounds hz _).1, (rem_bounds hz _).2.1⟩
  rw [grow, abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 3 ^ m)] at hu
  exact (not_lt_of_ge hu.le) ((div_lt_iff₀ hp).mp hm)

theorem next_exists (hz : Irrational z) (h : corr z i ≠ 0) : ∃ j, Next z i j := by
  classical
  have he := occupied_after hz (i+1)
  obtain ⟨hle, hn⟩ := Nat.find_spec he
  refine ⟨Nat.find he, hle, h, hn, ?_⟩
  intro k hik hkj
  by_contra hk
  exact (Nat.not_le.mpr hkj) (Nat.find_min' he ⟨hik, hk⟩)

/-- The same sign bit corrects the two ordinary floors. -/
theorem floors (hz : Irrational z) (n : ℕ) :
    2 * ⌊phase z n⌋ = 2 * A z n + side z n - 1 ∧
    2 * ⌊phase (2*z) n⌋ = 4 * A z n + side z n - 1 := by
  obtain ⟨hl, hu, _⟩ := rem_bounds hz n
  have hd : phase (2*z) n = 2 * phase z n := by unfold phase; ring
  rw [hd]
  unfold side
  split
  · have h₁ : ⌊phase z n⌋ = A z n - 1 := by
      rw [Int.floor_eq_iff]
      push_cast
      unfold rem at *
      constructor <;> linarith
    have h₂ : ⌊2 * phase z n⌋ = 2 * A z n - 1 := by
      rw [Int.floor_eq_iff]
      push_cast
      unfold rem at *
      constructor <;> linarith
    omega
  · have h₁ : ⌊phase z n⌋ = A z n := by
      rw [Int.floor_eq_iff]
      unfold rem at *
      constructor <;> linarith
    have h₂ : ⌊2 * phase z n⌋ = 2 * A z n := by
      rw [Int.floor_eq_iff]
      push_cast
      unfold rem at *
      constructor <;> linarith
    omega

theorem local_allocation (hz : Irrational z) (n : ℕ) :
    (trit z n = 1 ↔ corr z n ≠ 0 ∧ side z n = side z (n+1)) ∧
    (trit (2*z) n = 1 ↔ corr z n ≠ 0 ∧ side z n ≠ side z (n+1)) := by
  have h := floors hz n
  have h' := floors hz (n+1)
  have hs := side_cases z n
  have ht := side_cases z (n+1)
  have h₀ : corr z n = 0 → side z (n+1) = side z n := side_zero
  have h₁ : corr z n ≠ 0 → side z n = corr z n := side_occupied hz
  rw [trit_floor, trit_floor]
  unfold corr at *
  omega

theorem allocation (hz : Irrational z) (h : Next z i j) :
    (trit z i = 1 ↔ corr z i = corr z j) ∧
    (trit (2*z) i = 1 ↔ corr z i ≠ corr z j) := by
  obtain ⟨hij, hi, hj, gap⟩ := h
  have ha := local_allocation hz i
  rw [side_gap (show i+1 ≤ j from hij) gap |>.symm, side_occupied hz hi,
    side_occupied hz hj] at ha
  simpa only [hi, ne_eq, not_false_eq_true, true_and] using ha

/-! ## Ordinary and parity-weighted sums -/

/-- `plain` selects z, `twisted` selects 2z. -/
inductive Target where
  | plain
  | twisted

open Target

def coord (t : Target) (z : ℝ) : ℝ :=
  match t with
  | plain => z
  | twisted => 2*z

/-- Integer-valued (-1)^m, including negative exponents. -/
def parity (m : ℤ) : ℤ := if m % 2 = 0 then 1 else -1

def step (t : Target) (z : ℝ) (n : ℕ) : ℤ :=
  match t with
  | plain => corr z n
  | twisted => parity (A z (n+1)) * corr z n

/-- Sign of the next nonzero summand, looking forward from cut n. -/
def dir (t : Target) (z : ℝ) (n : ℕ) : ℤ :=
  match t with
  | plain => side z n
  | twisted => -(parity (A z n)) * side z n

theorem parity_cases (m : ℤ) : parity m = 1 ∨ parity m = -1 := by
  unfold parity
  split <;> simp

theorem parity_step (hz : Irrational z) (n : ℕ) :
    parity (A z (n+1)) = if corr z n = 0 then parity (A z n) else -parity (A z n) := by
  have h := corr_cases hz n
  unfold parity corr at *
  split_ifs <;> omega

theorem dir_cases (t : Target) (z : ℝ) (n : ℕ) :
    dir t z n = -1 ∨ dir t z n = 1 := by
  cases t with
  | plain => exact side_cases z n
  | twisted =>
    rcases parity_cases (A z n) with h | h <;>
      rcases side_cases z n with g | g <;> norm_num [dir, h, g]

theorem empty_step (t : Target) (hz : Irrational z) (h : corr z i = 0) :
    step t z i = 0 ∧ dir t z (i+1) = dir t z i ∧ trit (coord t z) i ≠ 1 := by
  have hp := parity_step hz i
  have ha := local_allocation hz i
  cases t <;> simp [step, dir, coord, hp, h, side_zero h, ha.1, ha.2]

theorem occupied_step (t : Target) (hz : Irrational z) (h : corr z i ≠ 0) :
    step t z i = dir t z i ∧
    (trit (coord t z) i = 1 ↔ dir t z i = dir t z (i+1)) := by
  have hp := parity_step hz i
  rw [ite_eq_right h] at hp
  have ha := local_allocation hz i
  cases t with
  | plain => exact ⟨(side_occupied hz h).symm, ha.1.trans (and_iff_right h)⟩
  | twisted =>
    refine ⟨by simp only [step, dir, hp, side_occupied hz h], ?_⟩
    rw [coord, ha.2, and_iff_right h]
    rcases parity_cases (A z i) with g | g <;>
      rcases side_cases z i with u | u <;>
      rcases side_cases z (i+1) with v | v <;> norm_num [dir, hp, g, u, v]

def window (f : ℕ → ℤ) (a w : ℕ) : ℤ := ∑ k ∈ Finset.range w, f (a+k)

/-- D(a,a+w) for plain, D'(a,a+w) for twisted. -/
def signed (t : Target) (z : ℝ) (a w : ℕ) : ℤ := window (step t z) a w

theorem window_head (f : ℕ → ℤ) (a w : ℕ) :
    window f a (w+1) = f a + window f (a+1) w := by
  unfold window
  rw [Finset.sum_range_succ', add_comm, Nat.add_zero]
  simp only [Nat.add_assoc, Nat.add_comm 1]

theorem window_last (f : ℕ → ℤ) (a w : ℕ) :
    window f a (w+1) = window f a w + f (a+w) := Finset.sum_range_succ _ _

theorem plain_telescope (z : ℝ) (a w : ℕ) :
    signed plain z a w = A z (a+w) - A z a - 2 * window (A z) a w := by
  unfold signed
  induction w with
  | zero => simp [window]
  | succ w ih =>
    rw [window_last, ih, window_last, ← Nat.add_assoc, step, corr]
    ring

variable {a w b : ℕ}

theorem gap_sum (t : Target) (hz : Irrational z)
    (h : ∀ k, a ≤ k → k < a+w → corr z k = 0) :
    signed t z a w = 0 ∧ dir t z (a+w) = dir t z a := by
  induction w with
  | zero => simp [signed, window]
  | succ w ih =>
    obtain ⟨hs, hd⟩ := ih fun k hk hk' => h k hk (by omega)
    obtain ⟨hs', hd', _⟩ := empty_step t hz (h (a+w) (by omega) (by omega))
    unfold signed at *
    rw [window_last, hs, hs', ← Nat.add_assoc, hd', hd]
    simp

/-- A hit gives a two-correction window, allowing any number of intervening zeros. -/
theorem pair_sum (t : Target) (hz : Irrational z) (h : Next z i j) :
    (trit (coord t z) i = 1 ↔ |signed t z i (j-i+1)| = 2) := by
  obtain ⟨hij, hi, hj, gap⟩ := h
  obtain ⟨si, hit⟩ := occupied_step t hz hi
  have sj := (occupied_step t hz hj).1
  have he : i+1+(j-(i+1)) = j := by omega
  obtain ⟨hs, hd⟩ := gap_sum t hz (a := i+1) (w := j-(i+1))
    (fun k hk hk' => gap k hk (by omega))
  rw [he] at hd
  unfold signed at *
  rw [hit, window_last, show i+(j-i) = j by omega, show j-i = j-(i+1)+1 by omega,
    window_head, hs, si, sj, hd]
  rcases dir_cases t z i with u | u <;>
    rcases dir_cases t z (i+1) with v | v <;> norm_num [u, v]

/-! ## Counts with both endpoints inside the window -/

open scoped Classical

def HasPair (t : Target) (z : ℝ) (b i : ℕ) : Prop :=
  trit (coord t z) i = 1 ∧ ∃ j, j < b ∧ Next z i j

/-- This predicate compares successive occupied corrections, even across gaps. -/
def Matches (t : Target) (z : ℝ) (i j : ℕ) : Prop :=
  match t with
  | plain => corr z i = corr z j
  | twisted => corr z i ≠ corr z j

theorem match_iff (t : Target) (hz : Irrational z) (h : Next z i j) :
    trit (coord t z) i = 1 ↔ Matches t z i j := by
  cases t with
  | plain => exact (allocation hz h).1
  | twisted => exact (allocation hz h).2

theorem internal_signs (t : Target) (hz : Irrational z) (b i : ℕ) :
    HasPair t z b i ↔ ∃ j, j < b ∧ Next z i j ∧ Matches t z i j := by
  constructor
  · rintro ⟨hh, j, hj, hp⟩
    exact ⟨j, hj, hp, (match_iff t hz hp).mp hh⟩
  · rintro ⟨j, hj, hp, hh⟩
    exact ⟨(match_iff t hz hp).mpr hh, j, hj, hp⟩

def pairBit (t : Target) (z : ℝ) (b i : ℕ) : ℤ :=
  if HasPair t z b i then 1 else 0

/-- Count the earlier endpoints of matching pairs wholly in the window. -/
def internal (t : Target) (z : ℝ) (a w : ℕ) : ℤ :=
  window (pairBit t z (a+w)) a w

/-- All greedy ones, including a possible hit at the final occupied place. -/
def hits (x : ℝ) (a w : ℕ) : ℤ :=
  window (fun i => if trit x i = 1 then 1 else 0) a w

theorem internal_head (t : Target) (z : ℝ) (a w : ℕ) :
    internal t z a (w+1) = pairBit t z (a+(w+1)) a + internal t z (a+1) w := by
  unfold internal
  rw [window_head, show a+1+w = a+(w+1) by omega]

theorem internal_nonneg (t : Target) (z : ℝ) (a w : ℕ) : 0 ≤ internal t z a w := by
  unfold internal window
  exact Finset.sum_nonneg fun k _ => by unfold pairBit; split <;> omega

theorem next_before (hz : Irrational z) (hi : corr z i ≠ 0)
    (h : ∃ k, i < k ∧ k < b ∧ corr z k ≠ 0) : ∃ j, j < b ∧ Next z i j := by
  obtain ⟨k, hik, hkb, hk⟩ := h
  obtain ⟨j, hj⟩ := next_exists hz hi
  refine ⟨j, ?_, hj⟩
  by_contra hn
  exact hk (hj.2.2.2 k hik (by omega))

/-- The sign at the left cut absorbs one endpoint. A matching first step
costs one only if there is a later occupied step in the same window. -/
theorem oriented_bound (t : Target) (hz : Irrational z) (a w : ℕ) :
    |2 * signed t z a w - dir t z a| ≤ 2 * internal t z a w + 1 := by
  rw [abs_le]
  induction w generalizing a with
  | zero =>
    have hd := dir_cases t z a
    simp only [signed, internal, window, Finset.range_zero, Finset.sum_empty]
    omega
  | succ w ih =>
    have ht := ih (a+1)
    have hn := internal_nonneg t z (a+1) w
    have hd := dir_cases t z a
    have hd' := dir_cases t z (a+1)
    have hb : 0 ≤ pairBit t z (a+(w+1)) a := by unfold pairBit; split <;> omega
    rw [internal_head]
    unfold signed at *
    rw [window_head]
    by_cases h : corr z a = 0
    · obtain ⟨hs, he, _⟩ := empty_step t hz h
      omega
    obtain ⟨hs, he⟩ := occupied_step t hz h
    by_cases hdif : dir t z a = dir t z (a+1)
    · by_cases hl : ∃ k, a < k ∧ k < a+(w+1) ∧ corr z k ≠ 0
      · have hp : HasPair t z (a+(w+1)) a := ⟨he.mpr hdif, next_before hz h hl⟩
        have ho : pairBit t z (a+(w+1)) a = 1 := ite_eq_left hp
        omega
      · have hg := (gap_sum t hz (a := a+1) (w := w)
          (fun k hk hk' => by by_contra hk₀; exact hl ⟨k, hk, by omega, hk₀⟩)).1
        unfold signed at hg
        omega
    · omega

theorem interval_bound (t : Target) (hz : Irrational z) (a w : ℕ) :
    |signed t z a w| - 1 ≤ internal t z a w := by
  have ho := abs_le.mp (oriented_bound t hz a w)
  have hd := dir_cases t z a
  rw [sub_le_iff_le_add, abs_le]
  omega

/-- A last occupied step contributes to the digit count precisely when it
is itself a hit. Its successor then lies outside the window. -/
def LastHit (t : Target) (z : ℝ) (a w : ℕ) : Prop :=
  ∃ i, a ≤ i ∧ i < a+w ∧ trit (coord t z) i = 1 ∧
    ∀ k, i < k → k < a+w → corr z k = 0

theorem hit_occupied (t : Target) (hz : Irrational z)
    (h : trit (coord t z) i = 1) : corr z i ≠ 0 :=
  fun he => (empty_step t hz he).2.2 h

theorem exact_count (t : Target) (hz : Irrational z) (a w : ℕ) :
    hits (coord t z) a w = internal t z a w + if LastHit t z a w then 1 else 0 := by
  induction w generalizing a with
  | zero =>
    have h : ¬LastHit t z a 0 := by rintro ⟨i, hi, hi', _⟩; omega
    simp [hits, internal, window, h]
  | succ w ih =>
    have h := ih (a+1)
    unfold hits at *
    rw [window_head, h, internal_head]
    have he : a+1+w = a+(w+1) := by omega
    have ht : LastHit t z (a+1) w → LastHit t z a (w+1) := by
      rintro ⟨i, hi, hi', hu, hv⟩
      rw [he] at hi' hv
      exact ⟨i, by omega, hi', hu, hv⟩
    have hf : LastHit t z a (w+1) → ¬LastHit t z (a+1) w →
        trit (coord t z) a = 1 ∧ ∀ k, a < k → k < a+(w+1) → corr z k = 0 := by
      rintro ⟨i, hi, hi', hu, hv⟩ hn
      by_cases hai : i = a
      · subst i
        exact ⟨hu, hv⟩
      · rw [← he] at hi' hv
        exact (hn ⟨i, by omega, hi', hu, hv⟩).elim
    by_cases hh : trit (coord t z) a = 1
    · have hc := hit_occupied t hz hh
      by_cases hp : HasPair t z (a+(w+1)) a
      · obtain ⟨j, hj, hnext⟩ := hp.2
        have hl : LastHit t z a (w+1) ↔ LastHit t z (a+1) w := by
          refine ⟨fun hg => ?_, ht⟩
          by_contra hn
          exact hnext.2.2.1 ((hf hg hn).2 j hnext.1 hj)
        simp only [pairBit, hp, hh, hl, ↓reduceIte]
        omega
      · have hg (k : ℕ) (hk : a < k) (hk' : k < a+(w+1)) : corr z k = 0 := by
          by_contra hn
          exact hp ⟨hh, next_before hz hc ⟨k, hk, hk', hn⟩⟩
        have hl : LastHit t z a (w+1) := ⟨a, le_rfl, by omega, hh, hg⟩
        have hn : ¬LastHit t z (a+1) w := by
          rintro ⟨i, hi, hi', hu, _⟩
          exact hit_occupied t hz hu (hg i hi (by omega))
        simp [pairBit, hp, hh, hl, hn, add_comm]
    · have hp : ¬HasPair t z (a+(w+1)) a := fun h' => hh h'.1
      have hl : LastHit t z a (w+1) ↔ LastHit t z (a+1) w := by
        refine ⟨fun hg => ?_, ht⟩
        by_contra hn
        exact hh (hf hg hn).1
      simp [pairBit, hp, hh, hl]

theorem prefix_bound (t : Target) (hz : Irrational z) (N : ℕ) :
    |signed t z 0 N| - 1 ≤ hits (coord t z) 0 N := by
  rw [exact_count t hz]
  have hb := interval_bound t hz 0 N
  split <;> omega

theorem threshold (t : Target) (hz : Irrational z)
    (h : 2 ≤ |signed t z a w|) :
    ∃ i j, a ≤ i ∧ j < a+w ∧ Next z i j ∧ trit (coord t z) i = 1 := by
  by_contra hn
  have h₀ : internal t z a w = 0 := by
    unfold internal window pairBit
    apply Finset.sum_eq_zero
    intro k _
    apply ite_eq_right
    rintro ⟨hu, j, hj, hp⟩
    exact hn ⟨a+k, j, by omega, hj, hp, hu⟩
  have hb := interval_bound t hz a w
  omega

/-- The threshold is equivalent to a hit when one may choose the window
after any prescribed cut. No lower bound for the frequency is assumed. -/
theorem after_cut_iff (t : Target) (hz : Irrational z) (m : ℕ) :
    (∃ i, m ≤ i ∧ trit (coord t z) i = 1) ↔
    ∃ a w, m ≤ a ∧ 2 ≤ |signed t z a w| := by
  constructor
  · rintro ⟨i, hi, hh⟩
    obtain ⟨j, hj⟩ := next_exists hz (hit_occupied t hz hh)
    exact ⟨i, j-i+1, hi, ((pair_sum t hz hj).mp hh).ge⟩
  · rintro ⟨a, w, ha, hw⟩
    obtain ⟨i, _, hi, _, _, hh⟩ := threshold t hz hw
    exact ⟨i, ha.trans hi, hh⟩

def Recurrent (x : ℝ) : Prop := ∀ m : ℕ, ∃ i, m ≤ i ∧ trit x i = 1

def Late (t : Target) (z : ℝ) : Prop := ∀ m : ℕ, ∃ a w, m ≤ a ∧ 2 ≤ |signed t z a w|

theorem recurrent_iff (t : Target) (hz : Irrational z) :
    Recurrent (coord t z) ↔ Late t z := forall_congr' (after_cut_iff t hz)

/-- Both tests for the same central coordinate, and the test for its double. -/
theorem central_tests (hz : Irrational z) :
    (Recurrent z ↔ Late plain z) ∧ (Recurrent z ↔ Late twisted (z/2)) ∧
    (Recurrent (2*z) ↔ Late twisted z) := by
  have hh : Irrational (z/2) := by simpa using hz.div_natCast (m := 2) (by decide)
  refine ⟨recurrent_iff plain hz, ?_, recurrent_iff twisted hz⟩
  simpa only [coord, mul_div_cancel₀ z (by norm_num : (2 : ℝ) ≠ 0)] using recurrent_iff twisted hh

/-- Exact failure mode. All sufficiently late successive occupied signs must
alternate for plain, or stay constant for twisted. -/
theorem avoidance (t : Target) (hz : Irrational z) :
    ¬Late t z ↔ ∃ m, ∀ i j, m ≤ i → Next z i j → ¬Matches t z i j := by
  rw [← recurrent_iff t hz, Recurrent, not_forall]
  constructor
  · rintro ⟨m, hm⟩
    exact ⟨m, fun i _ hi hp hh => hm ⟨i, hi, (match_iff t hz hp).mpr hh⟩⟩
  · rintro ⟨m, hm⟩
    refine ⟨m, ?_⟩
    rintro ⟨i, hi, hh⟩
    obtain ⟨j, hp⟩ := next_exists hz (hit_occupied t hz hh)
    exact hm i j hi hp ((match_iff t hz hp).mp hh)

/-! ## Specialization to Euler's number without an irrationality assumption -/

private def partialExp (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.range (n+1), (1 : ℝ) ^ k / k.factorial

private theorem integral_partial (n : ℕ) :
    ∃ p : ℤ, (n.factorial : ℝ) * partialExp n = p := by
  induction n with
  | zero => exact ⟨1, by simp [partialExp]⟩
  | succ n ih =>
    obtain ⟨p, hp⟩ := ih
    refine ⟨(n+1 : ℤ) * p + 1, ?_⟩
    have hs : partialExp (n+1) = partialExp n + 1 / (n+1).factorial := by
      unfold partialExp
      rw [Finset.sum_range_succ, one_pow]
    rw [hs, mul_add, mul_one_div_cancel (by positivity : ((n+1).factorial : ℝ) ≠ 0),
      Nat.factorial_succ]
    push_cast
    rw [mul_assoc, hp]

private theorem euler_tail (n : ℕ) (hn : 0 < n) :
    0 < (n.factorial : ℝ) * (Real.exp 1 - partialExp n) ∧
    (n.factorial : ℝ) * (Real.exp 1 - partialExp n) < 1 := by
  have hf : (0 : ℝ) < n.factorial := by positivity
  constructor
  · apply mul_pos hf
    apply sub_pos.mpr
    refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num : (0 : ℝ) ≤ 1) (n+1+1))
    rw [Finset.sum_range_succ]
    exact lt_add_of_pos_right _ (by positivity)
  · have h := Real.exp_bound' (by norm_num : (0 : ℝ) ≤ 1) le_rfl (Nat.succ_pos n)
    rw [one_pow] at h
    have hh := mul_le_mul_of_nonneg_left (sub_le_iff_le_add'.mpr h) hf.le
    apply lt_of_le_of_lt hh
    rw [Nat.factorial_succ]
    push_cast
    have hx : (1 : ℝ) ≤ n := by exact_mod_cast hn
    field_simp
    nlinarith

theorem euler_irrational : Irrational (Real.exp 1) := by
  rw [irrational_iff_ne_rational]
  intro p q hq he
  let n := q.natAbs
  have hn : 0 < n := Int.natAbs_pos.mpr hq
  have hd : q ∣ (n.factorial : ℤ) :=
    Int.natAbs_dvd.mp (Int.natCast_dvd_natCast.mpr (Nat.dvd_factorial hn le_rfl))
  obtain ⟨k, hk⟩ := hd
  have hi : (n.factorial : ℝ) * Real.exp 1 = ↑(k*p) := by
    have hq' : (q : ℝ) ≠ 0 := by exact_mod_cast hq
    have hk' : (n.factorial : ℝ) = (q : ℝ) * k := by exact_mod_cast hk
    rw [he, hk', Int.cast_mul]
    field_simp
  obtain ⟨m, hm⟩ := integral_partial n
  have ht := euler_tail n hn
  rw [mul_sub, hi, hm] at ht
  have hc : 0 < k*p - m ∧ k*p - m < 1 := by exact_mod_cast ht
  omega

theorem euler_tests :
    (Recurrent (Real.exp 1) ↔ Late plain (Real.exp 1)) ∧
    (Recurrent (Real.exp 1) ↔ Late twisted (Real.exp 1 / 2)) ∧
    (Recurrent (2 * Real.exp 1) ↔ Late twisted (Real.exp 1)) :=
  central_tests euler_irrational

/-! ## Initialized Padé rows and the actual value of exp(1) -/

namespace Pade

open MeasureTheory intervalIntegral

def row (u v : ℕ) : ℕ → ℕ
  | 0 => u
  | 1 => v
  | n+2 => (4*n+6) * row u v (n+1) + row u v n

def P := row 1 3

def Q := row 1 1

theorem P_rec (n : ℕ) : P (n+2) = (4*n+6) * P (n+1) + P n := by
  unfold P
  rw [row]

theorem Q_rec (n : ℕ) : Q (n+2) = (4*n+6) * Q (n+1) + Q n := by
  unfold Q
  rw [row]

private def W (n : ℕ) (x : ℝ) : ℝ := (x*(1-x))^n / n.factorial

private def V (n : ℕ) (x : ℝ) : ℝ := (1-2*x) * W n x

private def J (n : ℕ) : ℝ := ∫ x in (0 : ℝ)..1, W n x * Real.exp x

private theorem W_deriv (n : ℕ) (x : ℝ) : HasDerivAt (W (n+1)) (V n x) x := by
  have hg : HasDerivAt (fun y : ℝ => y * (1-y)) (1-2*x) x := by
    convert (hasDerivAt_id' x).mul ((hasDerivAt_const x (1 : ℝ)).fun_sub (hasDerivAt_id' x))
      using 1
    ring
  unfold W
  convert (hg.fun_pow (n+1)).div_const ((n+1).factorial : ℝ) using 1
  rw [Nat.factorial_succ, Nat.add_sub_cancel]
  unfold V W
  push_cast
  field_simp

private theorem V_deriv (n : ℕ) (x : ℝ) :
    HasDerivAt (V (n+1)) (W n x - (4*(n : ℝ)+6) * W (n+1) x) x := by
  have hl : HasDerivAt (fun y : ℝ => 1-2*y) (-2) x := by
    simpa using! (hasDerivAt_const x (1 : ℝ)).fun_sub ((hasDerivAt_id' x).const_mul 2)
  convert! hl.fun_mul (W_deriv n x) using 1
  have hw : ((n : ℝ)+1) * W (n+1) x = x*(1-x) * W n x := by
    unfold W
    rw [Nat.factorial_succ, pow_succ]
    push_cast
    field_simp
  unfold V
  linear_combination -4 * hw

private theorem J_zero : J 0 = Real.exp 1 - 1 := by
  have h := integral_eq_sub_of_hasDerivAt (a := (0 : ℝ)) (b := 1)
    (f := Real.exp) (f' := Real.exp) (fun x _ => Real.hasDerivAt_exp x)
    (Real.continuous_exp.intervalIntegrable _ _)
  simpa [J, W] using h

private theorem J_one : J 1 = 3 - Real.exp 1 := by
  have hd (x : ℝ) : HasDerivAt (fun y => (W 1 y - V 0 y - 2) * Real.exp y)
      (W 1 x * Real.exp x) x := by
    have hv : HasDerivAt (V 0) (-2) x := by
      rw [show V 0 = fun y => 1-2*y by ext y; simp [V, W]]
      simpa using! (hasDerivAt_const x (1 : ℝ)).fun_sub ((hasDerivAt_id' x).const_mul 2)
    convert (((W_deriv 0 x).fun_sub hv).sub_const 2).mul (Real.hasDerivAt_exp x) using 1
    ring
  have h := integral_eq_sub_of_hasDerivAt (a := (0 : ℝ)) (b := 1)
    (f' := fun x => W 1 x * Real.exp x) (fun x _ => hd x)
    (by apply Continuous.intervalIntegrable; unfold W; fun_prop)
  unfold J
  rw [h]
  norm_num [W, V]
  ring

private theorem J_rec (n : ℕ) :
    J (n+2) = J n - (4*(n : ℝ)+6) * J (n+1) := by
  have hd (x : ℝ) :
      HasDerivAt (fun y => (W (n+2) y - V (n+1) y) * Real.exp y)
        (W (n+2) x * Real.exp x -
          (W n x * Real.exp x - (4*(n : ℝ)+6) * (W (n+1) x * Real.exp x))) x := by
    convert ((W_deriv (n+1) x).fun_sub (V_deriv n x)).mul (Real.hasDerivAt_exp x) using 1
    ring
  have hw (m : ℕ) : IntervalIntegrable (fun x => W m x * Real.exp x) volume 0 1 := by
    apply Continuous.intervalIntegrable
    unfold W
    fun_prop
  have h := integral_eq_sub_of_hasDerivAt (a := (0 : ℝ)) (b := 1)
    (f' := fun x => W (n+2) x * Real.exp x -
      (W n x * Real.exp x - (4*(n : ℝ)+6) * (W (n+1) x * Real.exp x))) (fun x _ => hd x)
    ((hw _).sub ((hw _).sub ((hw _).const_mul _)))
  rw [integral_sub (hw _) ((hw _).sub ((hw _).const_mul _)),
    integral_sub (hw _) ((hw _).const_mul _), intervalIntegral.integral_const_mul] at h
  have he (m : ℕ) : W (m+1) 0 = 0 ∧ W (m+1) 1 = 0 := by simp [W]
  rw [V, V, (he (n+1)).1, (he (n+1)).2, (he n).1, (he n).2] at h
  unfold J
  linarith

private theorem J_nonneg (n : ℕ) : 0 ≤ J n := by
  apply intervalIntegral.integral_nonneg (by norm_num)
  intro x hx
  have h₀ := hx.1
  have h₁ : 0 ≤ 1-x := sub_nonneg.mpr hx.2
  unfold W
  positivity

def det (k : ℕ) : ℤ := P (k+1) * (Q k : ℤ) - P k * (Q (k+1) : ℤ)

def err (k : ℕ) : ℝ := (Q k : ℝ) * Real.exp 1 - P k

theorem det_next (k : ℕ) : det (k+1) = -det k := by
  unfold det
  rw [P_rec, Q_rec]
  push_cast
  ring

theorem err_next (k : ℕ) : err (k+2) = (4*(k : ℝ)+6) * err (k+1) + err k := by
  unfold err
  rw [P_rec, Q_rec]
  push_cast
  ring

private theorem init (k : ℕ) :
    (det k = 2 ∧ err k = J k ∧ err (k+1) = -J (k+1)) ∨
    (det k = -2 ∧ err k = -J k ∧ err (k+1) = J (k+1)) := by
  induction k with
  | zero =>
    left
    rw [J_zero, J_one]
    norm_num [det, err, P, Q, row]
  | succ k ih =>
    rw [det_next, err_next, J_rec]
    rcases ih with ⟨hd, h, h'⟩ | ⟨hd, h, h'⟩
    · right
      rw [hd, h, h']
      exact ⟨rfl, rfl, by ring⟩
    · left
      rw [hd, h, h']
      exact ⟨by norm_num, rfl, by ring⟩

theorem det_cases (k : ℕ) : det k = 2 ∨ det k = -2 :=
  (init k).imp And.left And.left

theorem bracket (k : ℕ) :
    (0 ≤ err k ∧ err (k+1) ≤ 0) ∨ (err k ≤ 0 ∧ 0 ≤ err (k+1)) := by
  have h := J_nonneg k
  have h' := J_nonneg (k+1)
  rcases init k with ⟨_, e, e'⟩ | ⟨_, e, e'⟩
  · left; constructor <;> linarith
  · right; constructor <;> linarith

theorem error_bound (k : ℕ) : |err k| * (Q (k+1) : ℝ) ≤ 2 := by
  have h : err k * Q (k+1) - err (k+1) * Q k = (det k : ℝ) := by
    unfold err det
    push_cast
    ring
  have hd : |(det k : ℝ)| = 2 := by
    rcases det_cases k with he | he <;> norm_num [he]
  rw [← hd, ← h]
  rcases bracket k with ⟨h₀, h₁⟩ | ⟨h₀, h₁⟩
  · rw [abs_of_nonneg h₀]
    apply le_trans _ (le_abs_self _)
    have ht := mul_nonpos_of_nonpos_of_nonneg h₁ (Nat.cast_nonneg (α := ℝ) (Q k))
    linarith
  · rw [abs_of_nonpos h₀]
    apply le_trans _ (neg_le_abs _)
    have ht := mul_nonneg h₁ (Nat.cast_nonneg (α := ℝ) (Q k))
    linarith

theorem Q_mono (k : ℕ) : Q k ≤ Q (k+1) := by
  cases k with
  | zero => decide
  | succ k =>
    rw [Q_rec, add_mul]
    omega

theorem Q_large (k : ℕ) : k+1 ≤ Q (k+1) := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [Q_rec, add_mul]
    omega

theorem Q_period (k : ℕ) : Q (k+6) % 3 = Q k % 3 := by
  induction k using Nat.twoStepInduction with
  | zero => decide
  | one => decide
  | more k ih ih' =>
    rw [show k+2+6 = k+6+2 by omega, Q_rec (k+6), Q_rec k,
      Nat.add_mod, Nat.add_mod (_ * Q (k+1)), Nat.mul_mod, Nat.mul_mod (4*k+6),
      show (4*(k+6)+6)%3 = (4*k+6)%3 by omega, ih,
      show k+6+1 = k+1+6 by omega, ih']

theorem Q_unit (k : ℕ) : Nat.Coprime 3 (Q k) := by
  have hm : Q k % 3 ≠ 0 := by
    induction k using Nat.strong_induction_on with
    | ind k ih =>
      by_cases hk : k < 6
      · interval_cases k <;> decide
      · obtain ⟨m, rfl⟩ : ∃ m, k = m+6 := ⟨k-6, by omega⟩
        rw [Q_period]
        exact ih m (by omega)
  exact (Nat.Prime.coprime_iff_not_dvd (by decide : Nat.Prime 3)).mpr
    (fun h => hm (Nat.mod_eq_zero_of_dvd h))

theorem Q_lower {k : ℕ} (hk : 2 ≤ k) : 4 < Q k := by
  induction k, hk using Nat.le_induction with
  | base => decide
  | succ k _ ih => exact lt_of_lt_of_le ih (Q_mono k)

theorem Q_next {k c : ℕ} (hk : 2 ≤ k) (hc : c ≤ Q k) : 4*c < Q (k+1) := by
  have hq := Q_lower hk
  obtain ⟨m, rfl⟩ : ∃ m, k = m+1 := ⟨k-1, by omega⟩
  rw [Q_rec, add_mul]
  omega

/-- No row numerator lies on the relevant half-integer boundary. -/
theorem no_tie {k : ℕ} (hk : 2 ≤ k) (i : ℕ) (b : ℤ) :
    2 * (3 : ℤ)^i * P k ≠ b * Q k := by
  intro he
  have hd : (Q k : ℤ) ∣ 2 * (3 : ℤ)^i * det k := by
    refine ⟨2 * 3^i * P (k+1) - b * Q (k+1), ?_⟩
    unfold det
    linear_combination -(Q (k+1) : ℤ) * he
  have h₁ : (Q k : ℤ) ∣ 4 * (3 : ℤ)^i := by
    rcases det_cases k with h | h
    · rw [h, show 2 * (3 : ℤ)^i * 2 = 4 * 3^i by ring] at hd
      exact hd
    · rw [h, show 2 * (3 : ℤ)^i * -2 = -(4 * 3^i) by ring] at hd
      exact dvd_neg.mp hd
  have h₂ : Q k ∣ 4 * 3^i := by exact_mod_cast h₁
  have h₃ : Q k ∣ 4 := ((Q_unit k).pow_left i).symm.dvd_of_dvd_mul_right h₂
  exact (Nat.not_le.mpr (Q_lower hk)) (Nat.le_of_dvd (by decide) h₃)

/-- The approximation error in twice the scaled numerator is below one unit. -/
theorem margin {k i : ℕ} (hk : 2 ≤ k) (hi : 3^i ≤ Q k) :
    |2 * (3 : ℝ)^i * err k| < 1 := by
  have hn : 4 * (3 : ℝ)^i < Q (k+1) := by exact_mod_cast Q_next hk hi
  have hp : (0 : ℝ) < Q (k+1) := lt_trans (by positivity) hn
  have hb := mul_le_mul_of_nonneg_left (error_bound k) (by positivity : (0 : ℝ) ≤ 2 * 3^i)
  rw [abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 2 * 3^i)]
  apply lt_of_mul_lt_mul_right _ hp.le
  linarith

/-- Integer calculation of the nearest integer to 3^i exp(1)/d.
The full denominator is retained, including the factor two for d = 2. -/
def rounded (d k i : ℕ) : ℤ :=
  (2 * (3 : ℤ)^i * P k + (d : ℤ) * Q k) / (2 * (d : ℤ) * Q k)

theorem rounding_gap {d k : ℕ} (hd : 0 < d) (hk : 2 ≤ k) (i : ℕ) :
    rounded d k i * (2 * (d : ℤ) * Q k) + 1 ≤ 2 * (3 : ℤ)^i * P k + (d : ℤ) * Q k ∧
    2 * (3 : ℤ)^i * P k + (d : ℤ) * Q k + 1 ≤ (rounded d k i + 1) * (2 * (d : ℤ) * Q k) := by
  have hq := Q_lower hk
  have hp : 0 < 2 * (d : ℤ) * Q k := by positivity
  have hl := Int.ediv_mul_le (2 * (3 : ℤ)^i * P k + (d : ℤ) * Q k) hp.ne'
  have hu := Int.lt_ediv_add_one_mul_self (2 * (3 : ℤ)^i * P k + (d : ℤ) * Q k) hp
  have he : rounded d k i * (2 * (d : ℤ) * Q k) ≠ 2 * (3 : ℤ)^i * P k + (d : ℤ) * Q k := by
    intro h
    apply no_tie hk i (2 * d * rounded d k i - d)
    linear_combination -h
  unfold rounded at *
  omega

theorem floor_exact {d k i : ℕ} (hd : 0 < d) (hk : 2 ≤ k) (hi : 3^i ≤ Q k) :
    A (Real.exp 1 / d) i = rounded d k i := by
  have hq := Q_lower hk
  have hp : (0 : ℝ) < 2 * (d : ℝ) * Q k := by positivity
  have hg := rounding_gap hd hk i
  have hg' : (rounded d k i : ℝ) * (2 * (d : ℝ) * Q k) + 1 ≤
      2 * (3 : ℝ)^i * P k + (d : ℝ) * Q k ∧
      2 * (3 : ℝ)^i * P k + (d : ℝ) * Q k + 1 ≤
        ((rounded d k i : ℝ) + 1) * (2 * (d : ℝ) * Q k) := by exact_mod_cast hg
  have hm := abs_lt.mp (margin hk hi)
  have he : (phase (Real.exp 1 / d) i + 1/2) * (2 * (d : ℝ) * Q k) =
      (2 * (3 : ℝ)^i * P k + (d : ℝ) * Q k) + 2 * 3^i * err k := by
    unfold phase err
    field_simp
    ring
  rw [A, Int.floor_eq_iff]
  constructor
  · apply le_of_mul_le_mul_right _ hp
    rw [he]
    linarith
  · apply lt_of_mul_lt_mul_right _ hp.le
    rw [he]
    linarith

/-- Overlap consistency uses the initialized pair on both rows. -/
theorem coupled {d k i : ℕ} (hd : 0 < d) (hk : 2 ≤ k) (hi : 3^i ≤ Q k) :
    rounded d (k+1) i = rounded d k i := by
  rw [← floor_exact hd (by omega : 2 ≤ k+1) (hi.trans (Q_mono k)), floor_exact hd hk hi]

/-- The following finite sums use integer arithmetic alone. -/
def rowStep (t : Target) (d k i : ℕ) : ℤ :=
  let b := rounded d k (i+1) - 3 * rounded d k i
  match t with
  | plain => b
  | twisted => parity (rounded d k (i+1)) * b

def rowSum (t : Target) (d k a w : ℕ) : ℤ := window (rowStep t d k) a w

theorem row_exact (t : Target) {d k a w : ℕ} (hd : 0 < d) (hk : 2 ≤ k)
    (hw : 3^(a+w) ≤ Q k) :
    rowSum t d k a w = signed t (Real.exp 1 / d) a w := by
  unfold signed rowSum window
  refine Finset.sum_congr rfl ?_
  intro r hr
  have hr' := Finset.mem_range.mp hr
  have hf (i : ℕ) (hi : i ≤ a+w) : A (Real.exp 1 / d) i = rounded d k i :=
    floor_exact hd hk ((Nat.pow_le_pow_right (by decide : 0 < 3) hi).trans hw)
  cases t <;> simp only [step, corr, rowStep, hf (a+r) (by omega), hf (a+r+1) (by omega)]

theorem row_coupled (t : Target) {d k a w : ℕ} (hd : 0 < d) (hk : 2 ≤ k)
    (hw : 3^(a+w) ≤ Q k) :
    rowSum t d (k+1) a w = rowSum t d k a w := by
  rw [row_exact t hd (by omega : 2 ≤ k+1) (hw.trans (Q_mono k)), row_exact t hd hk hw]

theorem row_bound (t : Target) {d k a w : ℕ} (hd : 0 < d) (hk : 2 ≤ k)
    (hw : 3^(a+w) ≤ Q k) :
    |rowSum t d k a w| - 1 ≤ internal t (Real.exp 1 / d) a w := by
  rw [row_exact t hd hk hw]
  exact interval_bound t (euler_irrational.div_natCast hd.ne') a w

def RowLate (t : Target) (d : ℕ) : Prop :=
  ∀ m : ℕ, ∃ k a w, 2 ≤ k ∧ m ≤ a ∧ 3^(a+w) ≤ Q k ∧ 2 ≤ |rowSum t d k a w|

theorem row_iff (t : Target) {d : ℕ} (hd : 0 < d) :
    Recurrent (coord t (Real.exp 1 / d)) ↔ RowLate t d := by
  rw [recurrent_iff t (euler_irrational.div_natCast hd.ne')]
  constructor
  · intro h m
    obtain ⟨a, w, ha, hw⟩ := h m
    let k := 3^(a+w) + 2
    have hk : 2 ≤ k := Nat.le_add_left _ _
    have hq : 3^(a+w) ≤ Q k := le_trans (by omega : 3^(a+w) ≤ 3^(a+w)+2) (Q_large (3^(a+w)+1))
    exact ⟨k, a, w, hk, ha, hq, by rw [row_exact t hd hk hq]; exact hw⟩
  · intro h m
    obtain ⟨k, a, w, hk, ha, hq, hw⟩ := h m
    exact ⟨a, w, ha, by rw [← row_exact t hd hk hq]; exact hw⟩

/-- No free phases or generic denominator parameters remain in these three tests.
The existential row and window inequalities themselves are open. -/
theorem euler_row_tests :
    (Recurrent (Real.exp 1) ↔ RowLate plain 1) ∧
    (Recurrent (Real.exp 1) ↔ RowLate twisted 2) ∧
    (Recurrent (2 * Real.exp 1) ↔ RowLate twisted 1) := by
  refine ⟨?_, ?_, ?_⟩
  · simpa [coord] using row_iff plain (d := 1) (by decide)
  · simpa only [coord, Nat.cast_ofNat, mul_div_cancel₀ (Real.exp 1) (by norm_num : (2 : ℝ) ≠ 0)]
      using row_iff twisted (d := 2) (by decide)
  · simpa [coord] using row_iff twisted (d := 1) (by decide)

/-- Row 5 reaches cut 8. The three tests can each see a finite success.
The first and third windows give a hit in e, the second one a hit in 2e. -/
theorem examples :
    3^8 ≤ Q 5 ∧ rowSum plain 1 5 2 2 = 2 ∧ rowSum twisted 1 5 0 3 = -2 ∧
    rowSum twisted 2 5 2 6 = -5 := by
  decide +kernel

theorem example_transfer :
    signed plain (Real.exp 1) 2 2 = 2 ∧ signed twisted (Real.exp 1) 0 3 = -2 ∧
    signed twisted (Real.exp 1 / 2) 2 6 = -5 := by
  have h₁ := row_exact plain (d := 1) (k := 5) (a := 2) (w := 2)
    (by decide) (by decide) (by decide)
  have h₂ := row_exact twisted (d := 1) (k := 5) (a := 0) (w := 3)
    (by decide) (by decide) (by decide)
  have h₃ := row_exact twisted (d := 2) (k := 5) (a := 2) (w := 6)
    (by decide) (by decide) examples.1
  simp only [Nat.cast_one, div_one] at h₁ h₂
  simp only [Nat.cast_ofNat] at h₃
  exact ⟨h₁.symm.trans examples.2.1, h₂.symm.trans examples.2.2.1, h₃.symm.trans examples.2.2.2⟩

end Pade

end NormalityChecker.Phase74Allocation
