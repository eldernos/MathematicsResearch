module

public import NormalityChecker.SimpleNormalityKernel
public import Mathlib.Algebra.Order.Floor.Semifield

/-!
# Phase 78 · Package C · exceptional multipliers in translated intervals

Kernel-checked core of Package C (`notes/phase78/Multipliers/README.md`, §§C1–C3).

Conventions.  `wordAt b L y n = ⌊b^L · {b^n y}⌋₊` is the length-`L` word read after skipping
`n` fractional digits; fractional parts are used for every real `y` (negative included), and
leading zeros are kept (a word is a code in `[0, b^L)`).

* §1 `common_cut_strict`, `common_cut` (C1): for irrational `x` and every `Q ≥ 1`, `N`, there is a
  cut `n ≥ N` with `‖q b^n x‖ > 1/((b+1)Q)` (resp. `≥`) for all `1 ≤ q ≤ Q`.
* §2 `cut_card`, `eventual_card` (C2): finite injection of a set of multipliers of diameter `≤ Q`
  into any finite set of allowed length-`k` codes, `b^k ≥ (b+1)Q`.
* §3 `wordAt_subword` (C2 subword bridge): the length-`L` word at cut `n + i` is the offset-`i`
  subword of the length-`k` word at cut `n` (`i + L ≤ k`).
* §4 forbidden-word language: `ContainsWord`, `avoidingCodes`, `eventually_mem_avoidingCodes`,
  `eventual_avoid_finset_card`, `interval_avoid_card` (and the `M-1` and logarithmic variants),
  and the union bound `eventual_avoid_any_card`.
* §5 single digits (C3 upper bound): `card_avoidingCodes_digit : card = (b-1)^k`,
  `interval_avoid_digit_card`; binary recurrence `binary_digit_frequently`,
  `binary_exceptional_eq_empty`.

Scope.  Everything is a kernel-verified statement for all reals / irrationals as displayed.
Nothing here asserts a lower bound (the matching constructions of C3 are not formalized here).
-/

@[expose] public section

set_option autoImplicit false

open Finset Filter

namespace NormalityChecker.Phase78Multipliers

open NormalityChecker NormalityChecker.SimpleNormalityKernel

/-! ## §0 Helper facts on shifts -/

private theorem shift_add (b : ℕ) (x : ℝ) (n i : ℕ) :
    shift b x (n + i) = Int.fract ((b : ℝ) ^ i * shift b x n) := by
  have h : (b : ℝ) ^ i * shift b x n =
      (b : ℝ) ^ (n + i) * x - (((b : ℤ) ^ i * ⌊(b : ℝ) ^ n * x⌋ : ℤ) : ℝ) := by
    unfold shift Int.fract; push_cast; rw [pow_add]; ring
  rw [h, Int.fract_sub_intCast]
  rfl

private theorem irrational_pow_mul {b : ℕ} (hb : 1 ≤ b) {x : ℝ} (hx : Irrational x) (n : ℕ) :
    Irrational ((b : ℝ) ^ n * x) := by
  have h : ((b ^ n : ℕ) : ℝ) * x = (b : ℝ) ^ n * x := by push_cast; ring
  rw [← h]
  exact hx.natCast_mul (pow_ne_zero n (by omega))

/-! ## §1 C1 · simultaneous separation -/

/-- **C1.**  For irrational `x`, `Q ≥ 1` and every start `N`, some cut `n ≥ N` separates
`q b^n x` from every integer by more than `1/((b+1)Q)` for all `1 ≤ q ≤ Q`; this is the
non-strict form. -/
theorem common_cut {b Q : ℕ} (hb : 2 ≤ b) (hQ : 0 < Q)
    {x : ℝ} (hx : Irrational x) (N : ℕ) :
    ∃ n : ℕ, N ≤ n ∧ ∀ q : ℕ, 0 < q → q ≤ Q → ∀ a : ℤ,
      1 ≤ (((b : ℝ) + 1) * Q) * |(q : ℝ) * ((b : ℝ) ^ n * x) - a| := by
  by_contra hcon
  push Not at hcon
  have hb0 : (0 : ℝ) < b := by exact_mod_cast (show 0 < b by omega)
  have hQ0 : (0 : ℝ) < Q := by exact_mod_cast hQ
  have hD : (0 : ℝ) < ((b : ℝ) + 1) * Q := by positivity
  choose! q hq0 hqQ a ha using hcon
  -- signed error at each cut
  set y : ℕ → ℝ := fun n => (b : ℝ) ^ n * x with hy
  -- step: the determinant vanishes
  have hstep : ∀ n, N ≤ n → (b : ℤ) * (q (n + 1) : ℤ) * a n = (q n : ℤ) * a (n + 1) := by
    intro n hn
    have h1 := ha n hn
    have h2 := ha (n + 1) (by omega)
    have hq1 : (1 : ℝ) ≤ q n := by exact_mod_cast hq0 n hn
    have hr1 : (1 : ℝ) ≤ q (n + 1) := by exact_mod_cast hq0 (n + 1) (by omega)
    have hqQ1 : (q n : ℝ) ≤ Q := by exact_mod_cast hqQ n hn
    have hrQ1 : (q (n + 1) : ℝ) ≤ Q := by exact_mod_cast hqQ (n + 1) (by omega)
    have hy1 : (b : ℝ) ^ (n + 1) * x = (b : ℝ) * ((b : ℝ) ^ n * x) := by ring
    rw [hy1] at h2
    set Y : ℝ := (b : ℝ) ^ n * x
    set D : ℝ := ((b : ℝ) + 1) * Q with hDdef
    set u : ℝ := |(q n : ℝ) * Y - (a n : ℝ)|
    set v : ℝ := |(q (n + 1) : ℝ) * ((b : ℝ) * Y) - (a (n + 1) : ℝ)|
    have hu0 : 0 ≤ u := abs_nonneg _
    have hv0 : 0 ≤ v := abs_nonneg _
    have hkey : ((b : ℝ) * (q (n + 1) : ℝ) * (a n : ℝ) - (q n : ℝ) * (a (n + 1) : ℝ)) =
        (q n : ℝ) * ((q (n + 1) : ℝ) * ((b : ℝ) * Y) - (a (n + 1) : ℝ)) -
          (b : ℝ) * (q (n + 1) : ℝ) * ((q n : ℝ) * Y - (a n : ℝ)) := by ring
    have hbound : |(b : ℝ) * (q (n + 1) : ℝ) * (a n : ℝ) - (q n : ℝ) * (a (n + 1) : ℝ)| < 1 := by
      rw [hkey]
      have habs : |(q n : ℝ) * ((q (n + 1) : ℝ) * ((b : ℝ) * Y) - (a (n + 1) : ℝ)) -
          (b : ℝ) * (q (n + 1) : ℝ) * ((q n : ℝ) * Y - (a n : ℝ))| ≤
          (q n : ℝ) * v + (b : ℝ) * (q (n + 1) : ℝ) * u := by
        have h := abs_sub (((q n : ℝ)) * ((q (n + 1) : ℝ) * ((b : ℝ) * Y) - (a (n + 1) : ℝ)))
          ((b : ℝ) * (q (n + 1) : ℝ) * ((q n : ℝ) * Y - (a n : ℝ)))
        simp only [abs_mul, Nat.abs_cast] at h
        exact h
      have hvD : D * v < 1 := h2
      have huD : D * u < 1 := h1
      have hsum : D * ((q n : ℝ) * v + (b : ℝ) * (q (n + 1) : ℝ) * u) < D := by
        have e1 : D * ((q n : ℝ) * v) = (q n : ℝ) * (D * v) := by ring
        have e2 : D * ((b : ℝ) * (q (n + 1) : ℝ) * u) = (b : ℝ) * (q (n + 1) : ℝ) * (D * u) := by
          ring
        have hbr : (b : ℝ) * (q (n + 1) : ℝ) ≤ (b : ℝ) * Q := by
          exact mul_le_mul_of_nonneg_left hrQ1 hb0.le
        have t1 : (q n : ℝ) * (D * v) < (q n : ℝ) * 1 :=
          mul_lt_mul_of_pos_left hvD (by linarith)
        have t2 : (b : ℝ) * (q (n + 1) : ℝ) * (D * u) < (b : ℝ) * (q (n + 1) : ℝ) * 1 :=
          mul_lt_mul_of_pos_left huD (by positivity)
        rw [mul_add, e1, e2]
        have : (q n : ℝ) * 1 + (b : ℝ) * (q (n + 1) : ℝ) * 1 ≤ D := by
          rw [hDdef]; nlinarith
        linarith
      have : ((q n : ℝ) * v + (b : ℝ) * (q (n + 1) : ℝ) * u) < 1 := by
        by_contra hge
        push Not at hge
        nlinarith
      exact habs.trans_lt this
    have hz : |(((b : ℤ) * (q (n + 1) : ℤ) * a n - (q n : ℤ) * a (n + 1) : ℤ) : ℝ)| < 1 := by
      push_cast
      exact hbound
    have hz' : |((b : ℤ) * (q (n + 1) : ℤ) * a n - (q n : ℤ) * a (n + 1))| < 1 := by
      exact_mod_cast hz
    have : (b : ℤ) * (q (n + 1) : ℤ) * a n - (q n : ℤ) * a (n + 1) = 0 := by
      have := abs_lt.mp hz'
      omega
    linarith
  -- error recursion
  set e : ℕ → ℝ := fun n => (b : ℝ) ^ n * x - (a n : ℝ) / (q n : ℝ) with hedef
  have hqpos : ∀ n, N ≤ n → (0 : ℝ) < q n := fun n hn => by exact_mod_cast hq0 n hn
  have herec : ∀ n, N ≤ n → e (n + 1) = (b : ℝ) * e n := by
    intro n hn
    have h := hstep n hn
    have hr := hqpos (n + 1) (by omega)
    have hq := hqpos n hn
    have h' : (b : ℝ) * (q (n + 1) : ℝ) * (a n : ℝ) = (q n : ℝ) * (a (n + 1) : ℝ) := by
      exact_mod_cast h
    simp only [hedef]
    rw [pow_succ]
    field_simp
    linear_combination h'
  have hebound : ∀ n, N ≤ n → |e n| < 1 := by
    intro n hn
    have hq := hqpos n hn
    have h1 := ha n hn
    have hq1 : (1 : ℝ) ≤ q n := by exact_mod_cast hq0 n hn
    have hD1 : (1 : ℝ) ≤ ((b : ℝ) + 1) * Q := by
      have : (1 : ℝ) ≤ Q := by exact_mod_cast hQ
      nlinarith
    have hu : |(q n : ℝ) * ((b : ℝ) ^ n * x) - (a n : ℝ)| < 1 := by
      by_contra hge
      push Not at hge
      nlinarith [abs_nonneg ((q n : ℝ) * ((b : ℝ) ^ n * x) - (a n : ℝ))]
    have : e n = ((q n : ℝ) * ((b : ℝ) ^ n * x) - (a n : ℝ)) / (q n : ℝ) := by
      simp only [hedef]; field_simp
    rw [this, abs_div, abs_of_pos hq, div_lt_one hq]
    linarith
  have hepow : ∀ j : ℕ, e (N + j) = (b : ℝ) ^ j * e N := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      rw [← add_assoc, herec _ (by omega), ih, pow_succ]; ring
  have heN : e N ≠ 0 := by
    intro h0
    have hq := hqpos N le_rfl
    have : (b : ℝ) ^ N * x = (a N : ℝ) / (q N : ℝ) := by
      simp only [hedef] at h0; linarith
    apply (irrational_pow_mul (b := b) (by omega) hx N)
    exact ⟨(a N : ℚ) / (q N : ℚ), by push_cast; rw [this]⟩
  have hpos : 0 < |e N| := abs_pos.mpr heN
  obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt (1 / |e N|)
    (by exact_mod_cast (show 1 < b by omega) : (1 : ℝ) < b)
  have h1 := hebound (N + j) (by omega)
  rw [hepow, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ (b : ℝ) ^ j)] at h1
  have := (div_lt_iff₀ hpos).mp hj
  linarith

/-- **C1, strict form.**  Irrationality removes the equality case. -/
theorem common_cut_strict {b Q : ℕ} (hb : 2 ≤ b) (hQ : 0 < Q)
    {x : ℝ} (hx : Irrational x) (N : ℕ) :
    ∃ n : ℕ, N ≤ n ∧ ∀ q : ℕ, 0 < q → q ≤ Q → ∀ a : ℤ,
      1 < (((b : ℝ) + 1) * Q) * |(q : ℝ) * ((b : ℝ) ^ n * x) - a| := by
  obtain ⟨n, hn, h⟩ := common_cut hb hQ hx N
  refine ⟨n, hn, fun q hq hqQ a => ?_⟩
  have h1 := h q hq hqQ a
  rcases h1.lt_or_eq with hlt | heq
  · exact hlt
  · exfalso
    have hD : (0 : ℝ) < ((b : ℝ) + 1) * Q := by
      have : (0 : ℝ) < Q := by exact_mod_cast hQ
      positivity
    have hq0 : (0 : ℝ) < q := by exact_mod_cast hq
    set D : ℝ := ((b : ℝ) + 1) * Q with hDdef
    have habs : |(q : ℝ) * ((b : ℝ) ^ n * x) - a| = 1 / D :=
      (eq_div_iff hD.ne').mpr (by rw [mul_comm]; exact heq.symm)
    have hirr := irrational_pow_mul (by omega : 1 ≤ b) hx n
    rcases abs_eq (by positivity : (0 : ℝ) ≤ 1 / D) |>.mp habs with h2 | h2
    · apply hirr
      refine ⟨((a : ℚ) + 1 / ((b + 1 : ℚ) * Q)) / q, ?_⟩
      have : (b : ℝ) ^ n * x = ((a : ℝ) + 1 / D) / q := by
        rw [eq_div_iff hq0.ne']; linarith
      rw [this, hDdef]; push_cast; ring
    · apply hirr
      refine ⟨((a : ℚ) - 1 / ((b + 1 : ℚ) * Q)) / q, ?_⟩
      have : (b : ℝ) ^ n * x = ((a : ℝ) - 1 / D) / q := by
        rw [eq_div_iff hq0.ne']; linarith
      rw [this, hDdef]; push_cast; ring

/-! ## §2 C2 · finite injection -/

/-- **C2, one cut.**  Multipliers of diameter `≤ Q` whose length-`k` codes at a separating cut
lie in `A` number at most `|A|`, when `b^k ≥ (b+1) Q`. -/
theorem cut_card {b Q k n : ℕ} (hb : 2 ≤ b) (_hQ : 0 < Q)
    (hk : (b + 1) * Q ≤ b ^ k) {x : ℝ}
    (hcut : ∀ q : ℕ, 0 < q → q ≤ Q → ∀ a : ℤ,
      1 ≤ (((b : ℝ) + 1) * Q) * |(q : ℝ) * ((b : ℝ) ^ n * x) - a|)
    (S A : Finset ℕ)
    (hdiam : ∀ m ∈ S, ∀ l ∈ S, m - l ≤ Q)
    (hmem : ∀ m ∈ S, wordAt b k ((m : ℝ) * x) n ∈ A) :
    S.card ≤ A.card := by
  refine Finset.card_le_card_of_injOn (fun m => wordAt b k ((m : ℝ) * x) n) hmem ?_
  -- key: two multipliers `l < m` with equal codes contradict the cut
  have key : ∀ m ∈ S, ∀ l ∈ S, l < m →
      wordAt b k ((m : ℝ) * x) n = wordAt b k ((l : ℝ) * x) n → False := by
    intro m hm l hl hlm heq
    have hq0 : 0 < m - l := by omega
    have hqQ : m - l ≤ Q := hdiam m hm l hl
    set y : ℝ := (b : ℝ) ^ n * x with hy
    have hsm : shift b ((m : ℝ) * x) n = Int.fract ((m : ℝ) * y) := by
      unfold shift; rw [hy]; congr 1; ring
    have hsl : shift b ((l : ℝ) * x) n = Int.fract ((l : ℝ) * y) := by
      unfold shift; rw [hy]; congr 1; ring
    have hbk : (0 : ℝ) < (b : ℝ) ^ k := pow_pos (by exact_mod_cast (show 0 < b by omega)) k
    unfold wordAt at heq
    rw [hsm, hsl] at heq
    have hu0 : 0 ≤ (b : ℝ) ^ k * Int.fract ((m : ℝ) * y) :=
      mul_nonneg hbk.le (Int.fract_nonneg _)
    have hv0 : 0 ≤ (b : ℝ) ^ k * Int.fract ((l : ℝ) * y) :=
      mul_nonneg hbk.le (Int.fract_nonneg _)
    -- equal floors imply difference < 1
    have hfl : ∀ s t : ℝ, 0 ≤ s → 0 ≤ t → ⌊s⌋₊ = ⌊t⌋₊ → |s - t| < 1 := by
      intro s t hs ht h
      have h1 := Nat.floor_le hs
      have h2 := Nat.lt_floor_add_one s
      have h3 := Nat.floor_le ht
      have h4 := Nat.lt_floor_add_one t
      rw [h] at h1 h2
      rw [abs_lt]; constructor <;> linarith
    have hdiff := hfl _ _ hu0 hv0 heq
    rw [← mul_sub, abs_mul, abs_of_pos hbk] at hdiff
    -- the cut applied to `q = m - l` and `a = ⌊m y⌋ - ⌊l y⌋`
    have h1 := hcut (m - l) hq0 hqQ (⌊(m : ℝ) * y⌋ - ⌊(l : ℝ) * y⌋)
    have hexpr : ((m - l : ℕ) : ℝ) * y - ((⌊(m : ℝ) * y⌋ - ⌊(l : ℝ) * y⌋ : ℤ) : ℝ) =
        Int.fract ((m : ℝ) * y) - Int.fract ((l : ℝ) * y) := by
      rw [Nat.cast_sub hlm.le]; unfold Int.fract; push_cast; ring
    rw [hexpr] at h1
    have hDk : ((b : ℝ) + 1) * Q ≤ (b : ℝ) ^ k := by exact_mod_cast hk
    have hab := abs_nonneg (Int.fract ((m : ℝ) * y) - Int.fract ((l : ℝ) * y))
    have : (((b : ℝ) + 1) * Q) * |Int.fract ((m : ℝ) * y) - Int.fract ((l : ℝ) * y)| < 1 := by
      calc (((b : ℝ) + 1) * Q) * |Int.fract ((m : ℝ) * y) - Int.fract ((l : ℝ) * y)|
          ≤ (b : ℝ) ^ k * |Int.fract ((m : ℝ) * y) - Int.fract ((l : ℝ) * y)| :=
            mul_le_mul_of_nonneg_right hDk hab
        _ < 1 := hdiff
    linarith
  intro m hm l hl heq
  by_contra hne
  rcases lt_or_gt_of_ne hne with h | h
  · exact key l hl m hm h heq.symm
  · exact key m hm l hl h heq

/-- **C2, eventual form.**  If every multiplier in `S` (diameter `≤ Q`, `x` irrational) has its
length-`k` code in `A` at all late cuts, then `|S| ≤ |A|`. -/
theorem eventual_card {b Q k : ℕ} (hb : 2 ≤ b) (hQ : 0 < Q)
    (hk : (b + 1) * Q ≤ b ^ k) {x : ℝ} (hx : Irrational x)
    (S A : Finset ℕ)
    (hdiam : ∀ m ∈ S, ∀ l ∈ S, m - l ≤ Q)
    (hmem : ∀ m ∈ S, ∀ᶠ n : ℕ in atTop, wordAt b k ((m : ℝ) * x) n ∈ A) :
    S.card ≤ A.card := by
  have hall : ∀ᶠ n : ℕ in atTop, ∀ m ∈ S, wordAt b k ((m : ℝ) * x) n ∈ A :=
    (Filter.eventually_all_finset S).mpr hmem
  obtain ⟨N, hN⟩ := Filter.eventually_atTop.mp hall
  obtain ⟨n, hn, hcut⟩ := common_cut hb hQ hx N
  exact cut_card hb hQ hk hcut S A hdiam (hN n hn)

/-! ## §3 The subword-offset bridge -/

/-- **Subword bridge (all reals, leading zeros kept).**  For `i + L ≤ k`, the length-`L` word at
cut `n + i` is the offset-`i` subword of the length-`k` word at cut `n`. -/
theorem wordAt_subword {b : ℕ} (hb : 2 ≤ b) {i L k : ℕ} (n : ℕ) (hiL : i + L ≤ k) (y : ℝ) :
    (wordAt b k y n / b ^ (k - i - L)) % b ^ L = wordAt b L y (n + i) := by
  have hb0 : (0 : ℝ) < b := by exact_mod_cast (show 0 < b by omega)
  set t : ℝ := shift b y n with ht
  have ht0 : 0 ≤ t := Int.fract_nonneg _
  have hkey : (b : ℝ) ^ k = (b : ℝ) ^ (k - i - L) * ((b : ℝ) ^ i * (b : ℝ) ^ L) := by
    rw [← pow_add, ← pow_add, show k - i - L + (i + L) = k by omega]
  -- step 1: division by `b^(k-i-L)` floors `b^(i+L) t`
  have h1 : wordAt b k y n / b ^ (k - i - L) = ⌊(b : ℝ) ^ i * (b : ℝ) ^ L * t⌋₊ := by
    unfold wordAt
    rw [← Nat.floor_div_natCast]
    congr 1
    have hst : shift b y n = t := rfl
    rw [Nat.cast_pow, hst, hkey]
    field_simp
  -- step 2: split off the integer part `⌊b^i t⌋`
  set s : ℝ := (b : ℝ) ^ i * t with hs
  have hs0 : 0 ≤ s := mul_nonneg (pow_nonneg hb0.le i) ht0
  have h2 : (b : ℝ) ^ i * (b : ℝ) ^ L * t = (b : ℝ) ^ L * s := by rw [hs]; ring
  have h3 : shift b y (n + i) = Int.fract s := by rw [shift_add, hs]
  have h4 : wordAt b L y (n + i) = ⌊(b : ℝ) ^ L * Int.fract s⌋₊ := by
    unfold wordAt; rw [h3]
  have h5 : (b : ℝ) ^ L * s = (b : ℝ) ^ L * Int.fract s + (((b ^ L * ⌊s⌋₊ : ℕ)) : ℝ) := by
    have e : ((⌊s⌋₊ : ℕ) : ℝ) = ((⌊s⌋ : ℤ) : ℝ) := by
      rw [← Int.natCast_floor_eq_floor hs0]; push_cast; rfl
    have : s = Int.fract s + (⌊s⌋₊ : ℝ) := by
      rw [e]; unfold Int.fract; ring
    push_cast
    nth_rewrite 1 [this]
    ring
  rw [h1, h2, h5, Nat.floor_add_natCast (mul_nonneg (pow_nonneg hb0.le L) (Int.fract_nonneg _)),
    ← h4]
  have hlt := wordAt_lt (b := b) (by omega) L y (n + i)
  rw [Nat.add_mul_mod_self_left]
  exact Nat.mod_eq_of_lt hlt

/-! ## §4 Forbidden-word language -/

/-- The length-`k` code `c` contains the length-`L` word `w` at offset `i` (`i + L ≤ k`). -/
def ContainsWordAt (b k : ℕ) (L w c i : ℕ) : Prop :=
  i + L ≤ k ∧ (c / b ^ (k - i - L)) % b ^ L = w

/-- The length-`k` code `c` contains the length-`L` word `w` at some offset. -/
def ContainsWord (b k : ℕ) (L w c : ℕ) : Prop := ∃ i, ContainsWordAt b k L w c i

open scoped Classical in
/-- Codes of `[0, b^k)` containing no word `(L, w) ∈ F` as a subword (every start tested,
overlaps included).  Words longer than `k` impose no condition. -/
noncomputable def avoidingCodes (b k : ℕ) (F : Finset (ℕ × ℕ)) : Finset ℕ :=
  (Finset.range (b ^ k)).filter fun c => ∀ p ∈ F, ¬ ContainsWord b k p.1 p.2 c

theorem mem_avoidingCodes {b k : ℕ} {F : Finset (ℕ × ℕ)} {c : ℕ} :
    c ∈ avoidingCodes b k F ↔ c < b ^ k ∧ ∀ p ∈ F, ¬ ContainsWord b k p.1 p.2 c := by
  classical
  unfold avoidingCodes
  simp only [Finset.mem_filter, Finset.mem_range]

theorem avoidingCodes_mono {b k : ℕ} {F G : Finset (ℕ × ℕ)} (h : F ⊆ G) :
    avoidingCodes b k G ⊆ avoidingCodes b k F := by
  intro c hc
  rw [mem_avoidingCodes] at hc ⊢
  exact ⟨hc.1, fun p hp => hc.2 p (h hp)⟩

/-- A multiplier that eventually avoids every word of `F` eventually has its length-`k` code in
`avoidingCodes b k F`. -/
theorem eventually_mem_avoidingCodes {b : ℕ} (hb : 2 ≤ b) (k : ℕ) (F : Finset (ℕ × ℕ)) (y : ℝ)
    (hF : ∀ p ∈ F, ∀ᶠ n : ℕ in atTop, wordAt b p.1 y n ≠ p.2) :
    ∀ᶠ n : ℕ in atTop, wordAt b k y n ∈ avoidingCodes b k F := by
  have hshift : ∀ p ∈ F, ∀ᶠ n : ℕ in atTop, ∀ i : ℕ, i ≤ k → wordAt b p.1 y (n + i) ≠ p.2 := by
    intro p hp
    obtain ⟨N, hN⟩ := Filter.eventually_atTop.mp (hF p hp)
    exact Filter.eventually_atTop.mpr ⟨N, fun n hn i _ => hN (n + i) (by omega)⟩
  filter_upwards [(Filter.eventually_all_finset F).mpr hshift] with n hn
  rw [mem_avoidingCodes]
  refine ⟨?_, ?_⟩
  · unfold wordAt
    have := wordAt_lt (b := b) (by omega) k y n
    exact this
  · rintro ⟨L, w⟩ hp ⟨i, hiL, hw⟩
    have hbr := wordAt_subword hb (L := L) n hiL y
    exact hn (L, w) hp i (by simp only at hiL ⊢; omega) (by rw [← hbr]; exact hw)

/-- Finite-set form: multipliers of diameter `≤ Q`, each eventually avoiding every word of `F`,
number at most `|avoidingCodes b k F|` once `b^k ≥ (b+1) Q`. -/
theorem eventual_avoid_finset_card {b Q k : ℕ} (hb : 2 ≤ b) (hQ : 0 < Q)
    (hk : (b + 1) * Q ≤ b ^ k) {x : ℝ} (hx : Irrational x)
    (F : Finset (ℕ × ℕ)) (S : Finset ℕ)
    (hdiam : ∀ m ∈ S, ∀ l ∈ S, m - l ≤ Q)
    (havoid : ∀ m ∈ S, ∀ p ∈ F, ∀ᶠ n : ℕ in atTop, wordAt b p.1 ((m : ℝ) * x) n ≠ p.2) :
    S.card ≤ (avoidingCodes b k F).card :=
  eventual_card hb hQ hk hx S _ hdiam fun m hm =>
    eventually_mem_avoidingCodes hb k F _ (havoid m hm)

private theorem card_le_of_subset_Ico {S : Finset ℕ} {H M : ℕ} (hS : S ⊆ Finset.Ico H (H + M)) :
    S.card ≤ M := by
  have := Finset.card_le_card hS
  simpa using this

private theorem diam_of_subset_Ico {S : Finset ℕ} {H M : ℕ} (hS : S ⊆ Finset.Ico H (H + M)) :
    ∀ m ∈ S, ∀ l ∈ S, m - l ≤ M - 1 := by
  intro m hm l hl
  have h1 := Finset.mem_Ico.mp (hS hm)
  have h2 := Finset.mem_Ico.mp (hS hl)
  omega

/-- **C2 for intervals.**  For `S ⊆ {H, …, H + M - 1}` consisting of multipliers that eventually
avoid every word of `F`, and `b^k ≥ (b+1) M`: `|S| ≤ min (M, |avoidingCodes b k F|)`. -/
theorem interval_avoid_card {b M H k : ℕ} (hb : 2 ≤ b) (hM : 1 ≤ M)
    (hk : (b + 1) * M ≤ b ^ k) {x : ℝ} (hx : Irrational x)
    (F : Finset (ℕ × ℕ)) (S : Finset ℕ) (hS : S ⊆ Finset.Ico H (H + M))
    (havoid : ∀ m ∈ S, ∀ p ∈ F, ∀ᶠ n : ℕ in atTop, wordAt b p.1 ((m : ℝ) * x) n ≠ p.2) :
    S.card ≤ min M (avoidingCodes b k F).card := by
  refine le_min (card_le_of_subset_Ico hS) ?_
  refine eventual_avoid_finset_card (Q := M) hb (by omega) hk hx F S ?_ havoid
  intro m hm l hl
  have := diam_of_subset_Ico hS m hm l hl
  omega

/-- Sharper form for `M ≥ 2`: only `b^k ≥ (b+1) (M - 1)` is needed. -/
theorem interval_avoid_card_pred {b M H k : ℕ} (hb : 2 ≤ b) (hM : 2 ≤ M)
    (hk : (b + 1) * (M - 1) ≤ b ^ k) {x : ℝ} (hx : Irrational x)
    (F : Finset (ℕ × ℕ)) (S : Finset ℕ) (hS : S ⊆ Finset.Ico H (H + M))
    (havoid : ∀ m ∈ S, ∀ p ∈ F, ∀ᶠ n : ℕ in atTop, wordAt b p.1 ((m : ℝ) * x) n ≠ p.2) :
    S.card ≤ min M (avoidingCodes b k F).card :=
  le_min (card_le_of_subset_Ico hS)
    (eventual_avoid_finset_card (Q := M - 1) hb (by omega) hk hx F S
      (diam_of_subset_Ico hS) havoid)

/-- The displayed choice `k = 1 + ⌊log_b ((b+1) M)⌋` satisfies `b^k > (b+1) M`. -/
theorem lt_pow_one_add_log {b M : ℕ} (hb : 2 ≤ b) :
    (b + 1) * M < b ^ (1 + Nat.log b ((b + 1) * M)) := by
  have := Nat.lt_pow_succ_log_self (show 1 < b by omega) ((b + 1) * M)
  rw [Nat.add_comm 1 (Nat.log b ((b + 1) * M))]
  exact this

/-- **C2 with the displayed `k = 1 + ⌊log_b((b+1)M)⌋`.** -/
theorem interval_avoid_card_log {b M H : ℕ} (hb : 2 ≤ b) (hM : 1 ≤ M) {x : ℝ}
    (hx : Irrational x) (F : Finset (ℕ × ℕ)) (S : Finset ℕ) (hS : S ⊆ Finset.Ico H (H + M))
    (havoid : ∀ m ∈ S, ∀ p ∈ F, ∀ᶠ n : ℕ in atTop, wordAt b p.1 ((m : ℝ) * x) n ≠ p.2) :
    S.card ≤ min M (avoidingCodes b (1 + Nat.log b ((b + 1) * M)) F).card :=
  interval_avoid_card hb hM (lt_pow_one_add_log hb).le hx F S hS havoid

/-- **Union bound.**  Multipliers eventually avoiding *at least one* word of `F` number at most
`min (M, ∑_{p ∈ F} |avoidingCodes b k {p}|)`. -/
theorem eventual_avoid_any_card {b M H k : ℕ} (hb : 2 ≤ b) (hM : 1 ≤ M)
    (hk : (b + 1) * M ≤ b ^ k) {x : ℝ} (hx : Irrational x)
    (F : Finset (ℕ × ℕ)) (S : Finset ℕ) (hS : S ⊆ Finset.Ico H (H + M))
    (havoid : ∀ m ∈ S, ∃ p ∈ F, ∀ᶠ n : ℕ in atTop, wordAt b p.1 ((m : ℝ) * x) n ≠ p.2) :
    S.card ≤ min M (∑ p ∈ F, (avoidingCodes b k {p}).card) := by
  classical
  refine le_min (card_le_of_subset_Ico hS) ?_
  have hcard : (F.biUnion fun p => avoidingCodes b k {p}).card ≤
      ∑ p ∈ F, (avoidingCodes b k {p}).card := Finset.card_biUnion_le
  refine le_trans ?_ hcard
  refine eventual_card (Q := M) hb (by omega) hk hx S _ ?_ ?_
  · intro m hm l hl
    have := diam_of_subset_Ico hS m hm l hl
    omega
  · intro m hm
    obtain ⟨p, hp, hev⟩ := havoid m hm
    have h1 := eventually_mem_avoidingCodes hb k {p} ((m : ℝ) * x)
      (fun q hq => by rw [Finset.mem_singleton] at hq; subst hq; exact hev)
    filter_upwards [h1] with n hn
    exact Finset.mem_biUnion.mpr ⟨p, hp, hn⟩

/-! ## §5 Single digits -/

private theorem containsWord_one_succ {b k a c : ℕ} :
    ContainsWord b (k + 1) 1 a c ↔ ContainsWord b k 1 a (c / b) ∨ c % b = a := by
  constructor
  · rintro ⟨i, hi, h⟩
    by_cases hik : i = k
    · subst hik
      right
      simpa using h
    · left
      refine ⟨i, by omega, ?_⟩
      have e : k + 1 - i - 1 = (k - i - 1) + 1 := by omega
      rw [e, pow_succ', ← Nat.div_div_eq_div_mul] at h
      simpa using h
  · rintro (⟨i, hi, h⟩ | h)
    · refine ⟨i, by omega, ?_⟩
      have e : k + 1 - i - 1 = (k - i - 1) + 1 := by omega
      rw [e, pow_succ', ← Nat.div_div_eq_div_mul]
      simpa using h
    · exact ⟨k, by omega, by simpa using h⟩

private theorem avoid_digit_zero {b a : ℕ} :
    avoidingCodes b 0 {(1, a)} = {0} := by
  ext c
  rw [mem_avoidingCodes]
  simp only [pow_zero, Nat.lt_one_iff, Finset.mem_singleton, forall_eq]
  constructor
  · exact fun h => h.1
  · rintro rfl
    refine ⟨rfl, ?_⟩
    rintro ⟨i, hi, _⟩
    omega

/-- Exact count for a single forbidden digit: `(b-1)^k` codes of length `k` avoid it. -/
theorem card_avoidingCodes_digit {b a : ℕ} (hb : 2 ≤ b) (ha : a < b) (k : ℕ) :
    (avoidingCodes b k {(1, a)}).card = (b - 1) ^ k := by
  induction k with
  | zero => rw [avoid_digit_zero]; simp
  | succ k ih =>
    have hb0 : 0 < b := by omega
    have hcard : (avoidingCodes b (k + 1) {(1, a)}).card =
        (avoidingCodes b k {(1, a)} ×ˢ ((Finset.range b).erase a)).card := by
      refine Finset.card_nbij' (fun c => (c / b, c % b)) (fun p => b * p.1 + p.2) ?_ ?_ ?_ ?_
      · intro c hc
        rw [Finset.mem_coe, mem_avoidingCodes] at hc
        simp only [Finset.mem_coe, Finset.mem_product, Finset.mem_erase, Finset.mem_range,
          mem_avoidingCodes]
        refine ⟨⟨?_, ?_⟩, ?_, Nat.mod_lt _ hb0⟩
        · rw [Nat.div_lt_iff_lt_mul hb0]
          have := hc.1
          rwa [pow_succ] at this
        · intro q hq hcont
          apply hc.2 q hq
          have hq' : q = (1, a) := by simpa using hq
          subst hq'
          exact containsWord_one_succ.mpr (Or.inl hcont)
        · intro h
          apply hc.2 (1, a) (by simp)
          exact containsWord_one_succ.mpr (Or.inr h)
      · intro p hp
        simp only [Finset.mem_coe, Finset.mem_product, Finset.mem_erase, Finset.mem_range,
          mem_avoidingCodes] at hp
        rw [Finset.mem_coe, mem_avoidingCodes]
        obtain ⟨⟨hp1, hp2⟩, hp3, hp4⟩ := hp
        have hdiv : (b * p.1 + p.2) / b = p.1 := by
          rw [Nat.mul_add_div hb0, Nat.div_eq_of_lt hp4, add_zero]
        have hmod : (b * p.1 + p.2) % b = p.2 := by
          rw [Nat.mul_add_mod_self_left, Nat.mod_eq_of_lt hp4]
        refine ⟨?_, ?_⟩
        · calc b * p.1 + p.2 < b * p.1 + b := by omega
            _ = b * (p.1 + 1) := by ring
            _ ≤ b * b ^ k := Nat.mul_le_mul_left _ hp1
            _ = b ^ (k + 1) := by ring
        · intro q hq hcont
          have hq' : q = (1, a) := by simpa using hq
          subst hq'
          rcases containsWord_one_succ.mp hcont with h | h
          · rw [hdiv] at h
            exact hp2 (1, a) (by simp) h
          · rw [hmod] at h
            exact hp3 h
      · intro c hc
        simp only [Nat.div_add_mod]
      · intro p hp
        simp only [Finset.mem_coe, Finset.mem_product, Finset.mem_erase, Finset.mem_range,
          mem_avoidingCodes] at hp
        obtain ⟨_, _, hp4⟩ := hp
        ext
        · simp only [Nat.mul_add_div hb0, Nat.div_eq_of_lt hp4, add_zero]
        · simp only [Nat.mul_add_mod_self_left, Nat.mod_eq_of_lt hp4]
    rw [hcard, Finset.card_product, ih, Finset.card_erase_of_mem (Finset.mem_range.mpr ha),
      Finset.card_range, pow_succ]

/-- **C3 upper bound.**  Multipliers in an interval eventually avoiding one digit `a < b`
number at most `min (M, (b-1)^k)` for any admissible `k`. -/
theorem interval_avoid_digit_card {b M H k a : ℕ} (hb : 2 ≤ b) (ha : a < b) (hM : 1 ≤ M)
    (hk : (b + 1) * M ≤ b ^ k) {x : ℝ} (hx : Irrational x)
    (S : Finset ℕ) (hS : S ⊆ Finset.Ico H (H + M))
    (havoid : ∀ m ∈ S, ∀ᶠ n : ℕ in atTop, wordAt b 1 ((m : ℝ) * x) n ≠ a) :
    S.card ≤ min M ((b - 1) ^ k) := by
  have := interval_avoid_card hb hM hk hx {(1, a)} S hS
    (fun m hm p hp => by rw [Finset.mem_singleton] at hp; subst hp; exact havoid m hm)
  rwa [card_avoidingCodes_digit hb ha] at this

/-- The same with the displayed `k = 1 + ⌊log_b((b+1)M)⌋`. -/
theorem interval_avoid_digit_card_log {b M H a : ℕ} (hb : 2 ≤ b) (ha : a < b) (hM : 1 ≤ M)
    {x : ℝ} (hx : Irrational x) (S : Finset ℕ) (hS : S ⊆ Finset.Ico H (H + M))
    (havoid : ∀ m ∈ S, ∀ᶠ n : ℕ in atTop, wordAt b 1 ((m : ℝ) * x) n ≠ a) :
    S.card ≤ min M ((b - 1) ^ (1 + Nat.log b ((b + 1) * M))) :=
  interval_avoid_digit_card hb ha hM (lt_pow_one_add_log hb).le hx S hS havoid

/-! ### Binary recurrence -/

private theorem wordAt_two_one (y : ℝ) (n : ℕ) :
    wordAt 2 1 y n = if (1 : ℝ) / 2 ≤ shift 2 y n then 1 else 0 := by
  unfold wordAt
  have h0 : 0 ≤ shift 2 y n := Int.fract_nonneg _
  have h1 : shift 2 y n < 1 := Int.fract_lt_one _
  split_ifs with h
  · rw [Nat.floor_eq_iff (by push_cast; positivity)]
    push_cast
    constructor <;> linarith
  · rw [Nat.floor_eq_iff (by push_cast; positivity)]
    push_cast
    constructor <;> linarith

private theorem shift_two_succ (y : ℝ) (n : ℕ) :
    shift 2 y (n + 1) = Int.fract (2 * shift 2 y n) := by
  simpa using shift_add 2 y n 1

/-- In base two, every positive multiple of an irrational has each digit infinitely often. -/
theorem binary_digit_frequently {x : ℝ} (hx : Irrational x) {m a : ℕ} (hm : 0 < m) (ha : a < 2)
    (N : ℕ) : ∃ n : ℕ, N ≤ n ∧ wordAt 2 1 ((m : ℝ) * x) n = a := by
  by_contra hcon
  push Not at hcon
  set y : ℝ := (m : ℝ) * x with hy
  have hyirr : Irrational y := hx.natCast_mul (by omega)
  have hirr : ∀ j : ℕ, Irrational ((2 : ℝ) ^ j * y) := fun j => by
    have := irrational_pow_mul (b := 2) (by omega) hyirr j
    simpa using this
  have h0 : ∀ n, 0 ≤ shift 2 y n := fun n => Int.fract_nonneg _
  have h1 : ∀ n, shift 2 y n < 1 := fun n => Int.fract_lt_one _
  have hne : ∀ n, shift 2 y n ≠ 0 := by
    intro n h
    have hz : Int.fract ((2 : ℝ) ^ n * y) = 0 := h
    unfold Int.fract at hz
    exact (hirr n).ne_int ⌊(2 : ℝ) ^ n * y⌋ (by linarith)
  rcases (by omega : a = 0 ∨ a = 1) with rfl | rfl
  · -- digit 0 avoided: `shift ≥ 1/2` from `N` on; the distance to `1` doubles
    have hge : ∀ n, N ≤ n → (1 : ℝ) / 2 ≤ shift 2 y n := by
      intro n hn
      have := hcon n hn
      rw [wordAt_two_one] at this
      split_ifs at this with hh
      · exact hh
      · exact absurd rfl this
    have hd : ∀ j : ℕ, 1 - shift 2 y (N + j) = 2 ^ j * (1 - shift 2 y N) := by
      intro j
      induction j with
      | zero => simp
      | succ j ih =>
        have hge' := hge (N + j) (by omega)
        rw [← add_assoc, shift_two_succ]
        have hf : Int.fract (2 * shift 2 y (N + j)) = 2 * shift 2 y (N + j) - 1 := by
          rw [Int.fract_eq_iff]
          refine ⟨by linarith, by linarith [h1 (N + j)], 1, by push_cast; ring⟩
        rw [hf, pow_succ]
        linarith
    obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt (1 / (1 - shift 2 y N))
      (by norm_num : (1 : ℝ) < 2)
    have hpos : 0 < 1 - shift 2 y N := by linarith [h1 N]
    have := (div_lt_iff₀ hpos).mp hj
    have h2 := hd j
    have h3 := h0 (N + j)
    nlinarith
  · -- digit 1 avoided: `shift < 1/2` from `N` on; the shift doubles
    have hlt : ∀ n, N ≤ n → shift 2 y n < 1 / 2 := by
      intro n hn
      have := hcon n hn
      rw [wordAt_two_one] at this
      split_ifs at this with hh
      · exact absurd rfl this
      · exact not_le.mp hh
    have hd : ∀ j : ℕ, shift 2 y (N + j) = 2 ^ j * shift 2 y N := by
      intro j
      induction j with
      | zero => simp
      | succ j ih =>
        have hlt' := hlt (N + j) (by omega)
        rw [← add_assoc, shift_two_succ]
        have hf : Int.fract (2 * shift 2 y (N + j)) = 2 * shift 2 y (N + j) := by
          rw [Int.fract_eq_self]
          exact ⟨by linarith [h0 (N + j)], by linarith⟩
        rw [hf, pow_succ, ih]
        ring
    have hpos : 0 < shift 2 y N := lt_of_le_of_ne (h0 N) (hne N).symm
    obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt (1 / shift 2 y N)
      (by norm_num : (1 : ℝ) < 2)
    have := (div_lt_iff₀ hpos).mp hj
    have h2 := hd j
    have h3 := hlt (N + j) (by omega)
    nlinarith

/-- Frequently form of `binary_digit_frequently`. -/
theorem binary_digit_frequently' {x : ℝ} (hx : Irrational x) {m a : ℕ} (hm : 0 < m) (ha : a < 2) :
    ∃ᶠ n : ℕ in atTop, wordAt 2 1 ((m : ℝ) * x) n = a :=
  Filter.frequently_atTop.mpr fun N => binary_digit_frequently hx hm ha N

/-- **C3, binary case.**  The set of positive multipliers that eventually avoid a binary digit
is empty, so every such exceptional set has cardinality `0`. -/
theorem binary_exceptional_eq_empty {x : ℝ} (hx : Irrational x) {a : ℕ} (ha : a < 2)
    (S : Finset ℕ) (hpos : ∀ m ∈ S, 0 < m)
    (havoid : ∀ m ∈ S, ∀ᶠ n : ℕ in atTop, wordAt 2 1 ((m : ℝ) * x) n ≠ a) :
    S = ∅ := by
  refine Finset.eq_empty_of_forall_notMem fun m hm => ?_
  obtain ⟨N, hN⟩ := Filter.eventually_atTop.mp (havoid m hm)
  obtain ⟨n, hn, h⟩ := binary_digit_frequently hx (hpos m hm) ha N
  exact hN n hn h

/-- Cardinality form of `binary_exceptional_eq_empty`. -/
theorem binary_exceptional_card_eq_zero {x : ℝ} (hx : Irrational x) {a : ℕ} (ha : a < 2)
    (S : Finset ℕ) (hpos : ∀ m ∈ S, 0 < m)
    (havoid : ∀ m ∈ S, ∀ᶠ n : ℕ in atTop, wordAt 2 1 ((m : ℝ) * x) n ≠ a) :
    S.card = 0 := by
  rw [binary_exceptional_eq_empty hx ha S hpos havoid]; rfl

end NormalityChecker.Phase78Multipliers
