import NormalityChecker.Phase56ClassicalRecurrence

/-!
# Phase 68 · S1: exact coding of ternary digit 1 by the sign of `sin (π 3^j y)`

Standalone file. It imports the frozen Phase 56 module only for the target predicate
`Phase56ClassicalRecurrence.TernaryRecurs` (and its digit reader `wordAt 3 1`), so that the
recurrence statement proved here is literally the project's existing one.

For irrational `y`:

* `u y j = sin (π · 3^j · y)` and `p y j = ⌊3^j · y⌋`.
* `digit_eq_one_iff_parity` : the one-based fractional trit `d_{j+1}(y)` (`wordAt 3 1 y j`)
  equals `1` iff `p y j` and `p y (j+1)` have different parity.
* `flip_iff` : `u y j * u y (j+1) < 0 ↔ d_{j+1}(y) = 1`  (sign flip ⇔ trit 1).
* `abs_u_ge_of_digit_one` : at a flip start, `√3/2 ≤ |u y j|`.
* `V_sub_abs_S_eq` : `V_{a,m} - |S_{a,m}| = 2 · min (P_{a,m}, Q_{a,m})` (positive / negative mass).
* `band_flip` : `|S_{a,m}| < V_{a,m}` forces `d_{j+1} = 1` for some `a ≤ j`, `j + 1 < m`,
  i.e. at a one-based position in `a+1, …, m-1`.
* `unbounded_iff_recurs` (main theorem) :
  `(∀ C, ∃ N, C < V_{0,N} - |S_{0,N}|) ↔ TernaryRecurs y 1`.
* `bounded_of_not_recurs` : if trit 1 is absent from index `A` on, `V_{0,N} - |S_{0,N}| ≤ 2A`
  for every `N`.
* `mass_ge_of_flip_starts` : for every `K` there is `N` with `K · √3 ≤ V_{0,N} - |S_{0,N}|`
  (quantitative form of the forward direction; each new pair of opposite-sign flip starts
  adds at least `√3`).
* `two_harmonic_band` (item 3) : no trit `1` at one-based positions `a+1, …, m` gives
  `√2 B_{a,m} - |S_{a,m}| ≤ 1/4`, where `B_{a,m} = ∑ u_j²`;
  `two_harmonic_bounded_of_not_recurs`, `recurs_of_two_harmonic_unbounded` : prefix forms.
-/

open Finset Real

namespace Phase68.Sign

open NormalityChecker NormalityChecker.SimpleNormalityKernel
open NormalityChecker.Phase56ClassicalRecurrence

/-- `u_j(y) = sin (π 3^j y)`. -/
noncomputable def u (y : ℝ) (j : ℕ) : ℝ := Real.sin (π * ((3 : ℝ) ^ j * y))

/-- Integer prefix `p_j(y) = ⌊3^j y⌋`. -/
noncomputable def p (y : ℝ) (j : ℕ) : ℤ := ⌊(3 : ℝ) ^ j * y⌋

/-- Signed band sum `S_{a,m} = ∑_{a ≤ j < m} u_j`. -/
noncomputable def S (y : ℝ) (a m : ℕ) : ℝ := ∑ j ∈ Ico a m, u y j

/-- Absolute band sum `V_{a,m} = ∑_{a ≤ j < m} |u_j|`. -/
noncomputable def V (y : ℝ) (a m : ℕ) : ℝ := ∑ j ∈ Ico a m, |u y j|

/-- Positive mass `P_{a,m} = ∑ max(u_j, 0)`. -/
noncomputable def P (y : ℝ) (a m : ℕ) : ℝ := ∑ j ∈ Ico a m, max (u y j) 0

/-- Negative mass `Q_{a,m} = ∑ max(-u_j, 0)`. -/
noncomputable def Q (y : ℝ) (a m : ℕ) : ℝ := ∑ j ∈ Ico a m, max (-u y j) 0

/-! ## Elementary sign identity -/

/-- `sin (π x) = ± sin (π {x})`, with sign `+` iff `⌊x⌋` is even. -/
theorem sin_pi_mul_eq (x : ℝ) :
    Real.sin (π * x) =
      (if Even ⌊x⌋ then 1 else -1) * Real.sin (π * Int.fract x) := by
  have hx : x = Int.fract x + (⌊x⌋ : ℝ) := by rw [Int.fract]; ring
  rcases Int.even_or_odd ⌊x⌋ with ⟨k, hk⟩ | ⟨k, hk⟩
  · have he : Even ⌊x⌋ := ⟨k, hk⟩
    simp only [he, ↓reduceIte, one_mul]
    conv_lhs => rw [hx, hk]
    rw [show π * (Int.fract x + ((k + k : ℤ) : ℝ)) = π * Int.fract x + (k : ℝ) * (2 * π) by
      push_cast; ring]
    exact Real.sin_add_int_mul_two_pi _ _
  · have he : ¬ Even ⌊x⌋ := by rw [Int.not_even_iff_odd]; exact ⟨k, hk⟩
    simp only [he, ↓reduceIte]
    conv_lhs => rw [hx, hk]
    rw [show π * (Int.fract x + ((2 * k + 1 : ℤ) : ℝ)) =
        (π * Int.fract x + π) + (k : ℝ) * (2 * π) by push_cast; ring,
      Real.sin_add_int_mul_two_pi, Real.sin_add_pi]
    ring

theorem fract_ne_zero_of_irrational {y : ℝ} (hy : Irrational y) (j : ℕ) :
    Int.fract ((3 : ℝ) ^ j * y) ≠ 0 := by
  intro h
  rw [Int.fract_eq_iff] at h
  obtain ⟨-, -, z, hz⟩ := h
  have hirr : Irrational ((3 : ℝ) ^ j * y) := by
    have := hy.natCast_mul (m := 3 ^ j) (by positivity)
    simpa using this
  exact hirr ⟨(z : ℚ), by push_cast; linarith⟩

theorem sin_fract_pos {y : ℝ} (hy : Irrational y) (j : ℕ) :
    0 < Real.sin (π * Int.fract ((3 : ℝ) ^ j * y)) := by
  have h0 : 0 < Int.fract ((3 : ℝ) ^ j * y) :=
    lt_of_le_of_ne (Int.fract_nonneg _) (fract_ne_zero_of_irrational hy j).symm
  have h1 := Int.fract_lt_one ((3 : ℝ) ^ j * y)
  apply Real.sin_pos_of_pos_of_lt_pi
  · exact mul_pos Real.pi_pos h0
  · nlinarith [Real.pi_pos]

theorem u_eq (y : ℝ) (j : ℕ) :
    u y j = (if Even (p y j) then 1 else -1) * Real.sin (π * Int.fract ((3 : ℝ) ^ j * y)) :=
  sin_pi_mul_eq _

/-- The sign of `u_j` is the parity of `⌊3^j y⌋`. -/
theorem u_pos_iff {y : ℝ} (hy : Irrational y) (j : ℕ) : 0 < u y j ↔ Even (p y j) := by
  have h := sin_fract_pos hy j
  rw [u_eq]
  split_ifs with he
  · simp [he, h]
  · simp only [he, iff_false, not_lt]; linarith

theorem u_neg_iff {y : ℝ} (hy : Irrational y) (j : ℕ) : u y j < 0 ↔ ¬ Even (p y j) := by
  have h := sin_fract_pos hy j
  rw [u_eq]
  split_ifs with he
  · simp only [he, not_true_eq_false, iff_false, not_lt]; linarith
  · simp only [he, not_false_eq_true, iff_true]; linarith

theorem u_ne_zero {y : ℝ} (hy : Irrational y) (j : ℕ) : u y j ≠ 0 := by
  by_cases he : Even (p y j)
  · exact ((u_pos_iff hy j).2 he).ne'
  · exact ((u_neg_iff hy j).2 he).ne

theorem abs_u_eq (y : ℝ) {hy : Irrational y} (j : ℕ) :
    |u y j| = Real.sin (π * Int.fract ((3 : ℝ) ^ j * y)) := by
  have h := sin_fract_pos hy j
  rw [u_eq]; split_ifs <;> simp [abs_of_pos h]

theorem abs_u_le_one (y : ℝ) (j : ℕ) : |u y j| ≤ 1 := Real.abs_sin_le_one _

/-! ## The digit and the carry -/

/-- The Phase 56 digit reader is the floor-coded trit: `wordAt 3 1 y j = ⌊3 {3^j y}⌋`. -/
theorem wordAt_eq (y : ℝ) (j : ℕ) :
    wordAt 3 1 y j = ⌊3 * Int.fract ((3 : ℝ) ^ j * y)⌋₊ := by
  simp [wordAt, shift]

theorem digit_lt_three (y : ℝ) (j : ℕ) : wordAt 3 1 y j < 3 := by
  rw [wordAt_eq, Nat.floor_lt (by positivity)]
  have := Int.fract_lt_one ((3 : ℝ) ^ j * y)
  push_cast; linarith

/-- Exact carry: `p_{j+1} = 3 p_j + d_{j+1}`. -/
theorem p_succ (y : ℝ) (j : ℕ) : p y (j + 1) = 3 * p y j + (wordAt 3 1 y j : ℤ) := by
  have hf := Int.fract_nonneg ((3 : ℝ) ^ j * y)
  have hnat : ((⌊3 * Int.fract ((3 : ℝ) ^ j * y)⌋₊ : ℕ) : ℤ) =
      ⌊3 * Int.fract ((3 : ℝ) ^ j * y)⌋ := Int.natCast_floor_eq_floor (by positivity)
  rw [wordAt_eq, hnat, p, p]
  rw [show (3 : ℝ) ^ (j + 1) * y =
      3 * Int.fract ((3 : ℝ) ^ j * y) + ((3 * ⌊(3 : ℝ) ^ j * y⌋ : ℤ) : ℝ) by
    rw [Int.fract]; push_cast; ring, Int.floor_add_intCast]
  ring

/-- Trit 1 at one-based position `j+1` ⇔ the parities of `⌊3^j y⌋` and `⌊3^{j+1} y⌋` differ. -/
theorem digit_eq_one_iff_parity (y : ℝ) (j : ℕ) :
    wordAt 3 1 y j = 1 ↔ ¬ (Even (p y j) ↔ Even (p y (j + 1))) := by
  rw [p_succ]
  have hd := digit_lt_three y j
  generalize wordAt 3 1 y j = d at hd ⊢
  generalize p y j = q
  simp only [Int.even_iff]
  interval_cases d <;> omega

/-- **Flip equivalence.** For irrational `y`, `u_j` and `u_{j+1}` have opposite signs exactly
when the ordinary one-based ternary digit `d_{j+1}(y)` equals `1`. -/
theorem flip_iff {y : ℝ} (hy : Irrational y) (j : ℕ) :
    u y j * u y (j + 1) < 0 ↔ wordAt 3 1 y j = 1 := by
  rw [digit_eq_one_iff_parity, mul_neg_iff, u_pos_iff hy, u_neg_iff hy, u_pos_iff hy,
    u_neg_iff hy]
  tauto

/-- **Mass at a flip start.** If `d_{j+1}(y) = 1` then `√3/2 ≤ |u_j|`. -/
theorem abs_u_ge_of_digit_one {y : ℝ} (hy : Irrational y) {j : ℕ}
    (h : wordAt 3 1 y j = 1) : √3 / 2 ≤ |u y j| := by
  rw [abs_u_eq y (hy := hy)]
  rw [wordAt_eq, Nat.floor_eq_iff (by positivity [Int.fract_nonneg ((3 : ℝ) ^ j * y)])] at h
  set f := Int.fract ((3 : ℝ) ^ j * y)
  obtain ⟨h1, h2⟩ := h
  norm_num at h1 h2
  have hf1 : 1 / 3 ≤ f := by linarith
  have hf2 : f < 2 / 3 := by linarith
  have hpi := Real.pi_pos
  rw [← Real.sin_pi_div_three]
  rcases le_total f (1 / 2) with hle | hle
  · apply Real.sin_le_sin_of_le_of_le_pi_div_two <;> nlinarith
  · rw [← Real.sin_pi_sub (π * f)]
    apply Real.sin_le_sin_of_le_of_le_pi_div_two <;> nlinarith

/-! ## Positive / negative masses -/

theorem V_sub_abs_S_eq (y : ℝ) (a m : ℕ) :
    V y a m - |S y a m| = 2 * min (P y a m) (Q y a m) := by
  have hV : V y a m = P y a m + Q y a m := by
    rw [V, P, Q, ← sum_add_distrib]
    refine sum_congr rfl fun j _ => ?_
    rcases le_total 0 (u y j) with h | h
    · rw [abs_of_nonneg h, max_eq_left h, max_eq_right (by linarith)]; ring
    · rw [abs_of_nonpos h, max_eq_right h, max_eq_left (by linarith)]; ring
  have hS : S y a m = P y a m - Q y a m := by
    rw [S, P, Q, ← sum_sub_distrib]
    refine sum_congr rfl fun j _ => ?_
    rcases le_total 0 (u y j) with h | h
    · rw [max_eq_left h, max_eq_right (by linarith)]; ring
    · rw [max_eq_right h, max_eq_left (by linarith)]; ring
  rw [hV, hS]
  rcases le_total (P y a m) (Q y a m) with h | h
  · rw [min_eq_left h, abs_of_nonpos (by linarith)]; ring
  · rw [min_eq_right h, abs_of_nonneg (by linarith)]; ring

theorem P_nonneg_terms (y : ℝ) (j : ℕ) : 0 ≤ max (u y j) 0 := le_max_right _ _
theorem Q_nonneg_terms (y : ℝ) (j : ℕ) : 0 ≤ max (-u y j) 0 := le_max_right _ _

theorem P_mono (y : ℝ) {N M : ℕ} (h : N ≤ M) : P y 0 N ≤ P y 0 M :=
  sum_le_sum_of_subset_of_nonneg (Ico_subset_Ico_right h) fun j _ _ => P_nonneg_terms y j

theorem Q_mono (y : ℝ) {N M : ℕ} (h : N ≤ M) : Q y 0 N ≤ Q y 0 M :=
  sum_le_sum_of_subset_of_nonneg (Ico_subset_Ico_right h) fun j _ _ => Q_nonneg_terms y j

/-! ## Parity transport -/

/-- Discrete intermediate value step: a parity change from `a` to `b` passes a flip start
`i ∈ [a, b)` whose own parity is the initial one. -/
theorem exists_flip_between (y : ℝ) (e : Prop) {a b : ℕ} (hab : a ≤ b)
    (ha : Even (p y a) ↔ e) (hb : ¬ (Even (p y b) ↔ e)) :
    ∃ i, a ≤ i ∧ i < b ∧ (Even (p y i) ↔ e) ∧ wordAt 3 1 y i = 1 := by
  induction b, hab using Nat.le_induction with
  | base => exact absurd ha hb
  | succ b hab ih =>
    by_cases hb' : Even (p y b) ↔ e
    · refine ⟨b, hab, Nat.lt_succ_self b, hb', ?_⟩
      rw [digit_eq_one_iff_parity]; tauto
    · obtain ⟨i, h1, h2, h3, h4⟩ := ih hb'
      exact ⟨i, h1, by omega, h3, h4⟩

/-- If trit 1 recurs, flip starts of each prescribed parity occur arbitrarily late. -/
theorem flip_start_of_parity {y : ℝ} (h : TernaryRecurs y 1) (e : Prop) (A : ℕ) :
    ∃ i, A ≤ i ∧ (Even (p y i) ↔ e) ∧ wordAt 3 1 y i = 1 := by
  obtain ⟨j1, hj1, hd1⟩ := h A
  by_cases h1 : Even (p y j1) ↔ e
  · exact ⟨j1, hj1, h1, hd1⟩
  · have h1' : Even (p y (j1 + 1)) ↔ e := by
      have := (digit_eq_one_iff_parity y j1).1 hd1; tauto
    obtain ⟨j2, hj2, hd2⟩ := h (j1 + 1)
    by_cases h2 : Even (p y j2) ↔ e
    · exact ⟨j2, by omega, h2, hd2⟩
    · obtain ⟨i, hi1, -, hi3, hi4⟩ := exists_flip_between y e hj2 h1' h2
      exact ⟨i, by omega, hi3, hi4⟩

/-- If trit 1 does not occur at indices `≥ A`, the parity of `p_j` is frozen from `A` on. -/
theorem parity_frozen (y : ℝ) {A : ℕ} (h : ∀ j, A ≤ j → wordAt 3 1 y j ≠ 1) :
    ∀ j, A ≤ j → (Even (p y j) ↔ Even (p y A)) := by
  intro j hj
  induction j, hj using Nat.le_induction with
  | base => exact Iff.rfl
  | succ j hj ih =>
    have := mt (digit_eq_one_iff_parity y j).2 (h j hj)
    tauto

/-! ## Forward direction: recurrence ⇒ unbounded two-signed mass -/

theorem P_unbounded {y : ℝ} (hy : Irrational y) (h : TernaryRecurs y 1) (K : ℕ) :
    ∃ N, (K : ℝ) * (√3 / 2) ≤ P y 0 N := by
  induction K with
  | zero => exact ⟨0, by simp [P]⟩
  | succ K ih =>
    obtain ⟨N, hN⟩ := ih
    obtain ⟨i, hi, he, hd⟩ := flip_start_of_parity h True N
    have hpos : 0 < u y i := (u_pos_iff hy i).2 (he.2 trivial)
    · refine ⟨i + 1, ?_⟩
      have hsub : insert i (Ico 0 N) ⊆ Ico 0 (i + 1) := by
        intro x hx; simp only [mem_insert, mem_Ico] at hx ⊢; omega
      have hnot : i ∉ Ico 0 N := by simp; omega
      have hle := sum_le_sum_of_subset_of_nonneg hsub
        (fun j _ _ => P_nonneg_terms y j)
      rw [sum_insert hnot] at hle
      have hm : √3 / 2 ≤ max (u y i) 0 := by
        rw [max_eq_left hpos.le]
        have := abs_u_ge_of_digit_one hy hd
        rwa [abs_of_pos hpos] at this
      unfold P at hN ⊢
      push_cast
      linarith

theorem Q_unbounded {y : ℝ} (hy : Irrational y) (h : TernaryRecurs y 1) (K : ℕ) :
    ∃ N, (K : ℝ) * (√3 / 2) ≤ Q y 0 N := by
  induction K with
  | zero => exact ⟨0, by simp [Q]⟩
  | succ K ih =>
    obtain ⟨N, hN⟩ := ih
    obtain ⟨i, hi, he, hd⟩ := flip_start_of_parity h False N
    have hneg : u y i < 0 := (u_neg_iff hy i).2 fun h' => he.1 h'
    refine ⟨i + 1, ?_⟩
    have hsub : insert i (Ico 0 N) ⊆ Ico 0 (i + 1) := by
      intro x hx; simp only [mem_insert, mem_Ico] at hx ⊢; omega
    have hnot : i ∉ Ico 0 N := by simp; omega
    have hle := sum_le_sum_of_subset_of_nonneg hsub
      (fun j _ _ => Q_nonneg_terms y j)
    rw [sum_insert hnot] at hle
    have hm : √3 / 2 ≤ max (-u y i) 0 := by
      rw [max_eq_left (by linarith)]
      have := abs_u_ge_of_digit_one hy hd
      rwa [abs_of_neg hneg] at this
    unfold Q at hN ⊢
    push_cast
    linarith

/-- Quantitative forward direction: if ternary 1 recurs in `y`, then for every `K` some prefix
has `K √3 ≤ V_{0,N} - |S_{0,N}|`. -/
theorem mass_ge_of_flip_starts {y : ℝ} (hy : Irrational y) (h : TernaryRecurs y 1) (K : ℕ) :
    ∃ N, (K : ℝ) * √3 ≤ V y 0 N - |S y 0 N| := by
  obtain ⟨N1, h1⟩ := P_unbounded hy h K
  obtain ⟨N2, h2⟩ := Q_unbounded hy h K
  refine ⟨max N1 N2, ?_⟩
  rw [V_sub_abs_S_eq]
  have hP := P_mono y (le_max_left N1 N2)
  have hQ := Q_mono y (le_max_right N1 N2)
  have : (K : ℝ) * (√3 / 2) ≤ min (P y 0 (max N1 N2)) (Q y 0 (max N1 N2)) :=
    le_min (by linarith) (by linarith)
  linarith

/-! ## Reverse direction: no late trit 1 ⇒ bounded -/

theorem V_le_card (y : ℝ) (a m : ℕ) : V y a m ≤ (m - a : ℕ) := by
  calc V y a m ≤ ∑ _j ∈ Ico a m, (1 : ℝ) := sum_le_sum fun j _ => abs_u_le_one y j
    _ = (m - a : ℕ) := by simp

/-- If trit 1 is absent from index `A` on, then `V_{0,N} - |S_{0,N}| ≤ 2A` for all `N`. -/
theorem bounded_of_not_recurs {y : ℝ} (hy : Irrational y) {A : ℕ}
    (h : ∀ j, A ≤ j → wordAt 3 1 y j ≠ 1) (N : ℕ) :
    V y 0 N - |S y 0 N| ≤ 2 * A := by
  have hfz := parity_frozen y h
  rcases le_total N A with hNA | hAN
  · have h1 := V_le_card y 0 N
    have h2 : (0 : ℝ) ≤ |S y 0 N| := abs_nonneg _
    have h3 : ((N - 0 : ℕ) : ℝ) ≤ A := by simp; exact_mod_cast hNA
    have h4 : (0 : ℝ) ≤ A := by positivity
    linarith
  · -- split at `A`
    have hsplitS : S y 0 N = S y 0 A + S y A N := by
      unfold S; rw [sum_Ico_consecutive _ (Nat.zero_le A) hAN]
    have hsplitV : V y 0 N = V y 0 A + V y A N := by
      unfold V; rw [sum_Ico_consecutive _ (Nat.zero_le A) hAN]
    -- tail has constant sign, so `|S_{A,N}| = V_{A,N}`
    have htail : |S y A N| = V y A N := by
      by_cases hev : Even (p y A)
      · have hnn : ∀ j ∈ Ico A N, 0 ≤ u y j := fun j hj =>
          ((u_pos_iff hy j).2 ((hfz j (mem_Ico.1 hj).1).2 hev)).le
        rw [S, V, abs_of_nonneg (sum_nonneg hnn)]
        exact sum_congr rfl fun j hj => (abs_of_nonneg (hnn j hj)).symm
      · have hnp : ∀ j ∈ Ico A N, u y j ≤ 0 := fun j hj =>
          ((u_neg_iff hy j).2 (fun h' => hev ((hfz j (mem_Ico.1 hj).1).1 h'))).le
        rw [S, V, abs_of_nonpos (sum_nonpos hnp), ← sum_neg_distrib]
        exact sum_congr rfl fun j hj => (abs_of_nonpos (hnp j hj)).symm
    have hS1 : |S y 0 A| ≤ V y 0 A := abs_sum_le_sum_abs _ _
    have hV1 : V y 0 A ≤ A := by simpa using V_le_card y 0 A
    have htri : |S y A N| ≤ |S y 0 N| + |S y 0 A| := by
      rw [hsplitS]
      calc |S y A N| = |(S y 0 A + S y A N) - S y 0 A| := by ring_nf
        _ ≤ |S y 0 A + S y A N| + |S y 0 A| := abs_sub _ _
    rw [hsplitV]
    linarith

/-! ## Main equivalence -/

/-- **S1, item 1.** For irrational `y`, the two-signed mass `V_{0,N} - |S_{0,N}|` of
`u_j = sin (π 3^j y)` is unbounded in `N` iff the ternary digit `1` recurs in `y`
(project predicate `TernaryRecurs y 1`: `∀ K, ∃ n ≥ K, d_{n+1}(y) = 1`). -/
theorem unbounded_iff_recurs {y : ℝ} (hy : Irrational y) :
    (∀ C : ℝ, ∃ N, C < V y 0 N - |S y 0 N|) ↔ TernaryRecurs y 1 := by
  constructor
  · intro hU K
    by_contra hK
    push Not at hK
    obtain ⟨N, hN⟩ := hU (2 * K)
    have := bounded_of_not_recurs hy (A := K) (fun j hj => hK j hj) N
    linarith
  · intro h C
    obtain ⟨K, hK⟩ := exists_nat_gt (C / √3)
    obtain ⟨N, hN⟩ := mass_ge_of_flip_starts hy h K
    have h3 : (0 : ℝ) < √3 := by positivity
    refine ⟨N, ?_⟩
    have : C < K * √3 := by rwa [div_lt_iff₀ h3] at hK
    linarith

/-! ## Single bands (item 2) -/

/-- **S1, item 2.** A band with `|S_{a,m}| < V_{a,m}` contains a trit `1` at a one-based
position `j+1` with `a+1 ≤ j+1 ≤ m-1`. -/
theorem band_flip {y : ℝ} (hy : Irrational y) {a m : ℕ} (h : |S y a m| < V y a m) :
    ∃ j, a ≤ j ∧ j + 1 < m ∧ wordAt 3 1 y j = 1 := by
  have hneg : ∃ i ∈ Ico a m, u y i < 0 := by
    by_contra hc
    push Not at hc
    have : V y a m = S y a m := sum_congr rfl fun j hj => abs_of_nonneg (hc j hj)
    rw [this] at h
    exact (lt_irrefl _ (lt_of_le_of_lt (le_abs_self _) h))
  have hpos : ∃ i ∈ Ico a m, 0 < u y i := by
    by_contra hc
    push Not at hc
    have : V y a m = -S y a m := by
      rw [V, S, ← sum_neg_distrib]; exact sum_congr rfl fun j hj => abs_of_nonpos (hc j hj)
    rw [this] at h
    exact (lt_irrefl _ (lt_of_le_of_lt (neg_le_abs _) h))
  obtain ⟨i1, hi1, hu1⟩ := hneg
  obtain ⟨i2, hi2, hu2⟩ := hpos
  rw [mem_Ico] at hi1 hi2
  have hp1 := (u_neg_iff hy i1).1 hu1
  have hp2 := (u_pos_iff hy i2).1 hu2
  rcases lt_trichotomy i1 i2 with hlt | heq | hgt
  · obtain ⟨i, h1, h2, -, h4⟩ :=
      exists_flip_between y False hlt.le (by simpa using hp1) (by simpa using hp2)
    exact ⟨i, by omega, by omega, h4⟩
  · subst heq; exact absurd hp2 hp1
  · obtain ⟨i, h1, h2, -, h4⟩ :=
      exists_flip_between y True hgt.le (by simpa using hp2) (by simpa using hp1)
    exact ⟨i, by omega, by omega, h4⟩

/-- Arbitrarily late two-signed bands suffice for recurrence. -/
theorem recurs_of_late_bands {y : ℝ} (hy : Irrational y)
    (h : ∀ A, ∃ a m, A ≤ a ∧ |S y a m| < V y a m) : TernaryRecurs y 1 := by
  intro K
  obtain ⟨a, m, ha, hb⟩ := h K
  obtain ⟨j, hj1, -, hj⟩ := band_flip hy hb
  exact ⟨j, by omega, hj⟩

/-! ## Two-harmonic substitute (item 3) -/

/-- `B_{a,m} = ∑_{a ≤ j < m} u_j^2`. -/
noncomputable def B (y : ℝ) (a m : ℕ) : ℝ := ∑ j ∈ Ico a m, u y j ^ 2

theorem u_succ (y : ℝ) (j : ℕ) : u y (j + 1) = 3 * u y j - 4 * u y j ^ 3 := by
  rw [u, u, ← Real.sin_three_mul, pow_succ]; ring_nf

/-- Telescoping bound for any orbit of `v ↦ 3v - 4v³` that stays positive on `[a, m)`:
`∑ (√2 v_j² - v_j) ≤ (v_a - v_m)/4`, using
`√2 v² - v = -v (v - 1/√2)² + (v - (3v - 4v³))/4`. -/
theorem tele_bound (v : ℕ → ℝ) (hv : ∀ j, v (j + 1) = 3 * v j - 4 * v j ^ 3) {a m : ℕ}
    (ham : a ≤ m) (hpos : ∀ j, a ≤ j → j < m → 0 < v j) :
    ∑ j ∈ Ico a m, (√2 * v j ^ 2 - v j) ≤ (v a - v m) / 4 := by
  induction m, ham using Nat.le_induction with
  | base => simp
  | succ m ham ih =>
    rw [sum_Ico_succ_top ham]
    have ih' := ih fun j h1 h2 => hpos j h1 (by omega)
    have hm := hpos m ham (Nat.lt_succ_self m)
    have h2 : √2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    have key : √2 * v m ^ 2 - v m = -(v m * (√2 * v m - 1) ^ 2) / 2 + (v m - v (m + 1)) / 4 := by
      rw [hv m]; ring_nf; rw [h2]; ring
    have : 0 ≤ v m * (√2 * v m - 1) ^ 2 := mul_nonneg hm.le (sq_nonneg _)
    linarith

/-- **S1, item 3.** If no trit `1` occurs at one-based positions `a+1, …, m`, then
`√2 B_{a,m} - |S_{a,m}| ≤ 1/4`. -/
theorem two_harmonic_band {y : ℝ} (hy : Irrational y) {a m : ℕ} (ham : a ≤ m)
    (h : ∀ j, a ≤ j → j < m → wordAt 3 1 y j ≠ 1) :
    √2 * B y a m - |S y a m| ≤ 1 / 4 := by
  have hfz : ∀ j, a ≤ j → j ≤ m → (Even (p y j) ↔ Even (p y a)) := by
    intro j hj hjm
    induction j, hj using Nat.le_induction with
    | base => exact Iff.rfl
    | succ j hj ih =>
      have := mt (digit_eq_one_iff_parity y j).2 (h j hj (by omega))
      have := ih (by omega)
      tauto
  by_cases hev : Even (p y a)
  · have hpos : ∀ j, a ≤ j → j ≤ m → 0 < u y j := fun j h1 h2 =>
      (u_pos_iff hy j).2 ((hfz j h1 h2).2 hev)
    have ht := tele_bound (u y) (u_succ y) ham fun j h1 h2 => hpos j h1 h2.le
    have hS : |S y a m| = S y a m :=
      abs_of_nonneg (sum_nonneg fun j hj => (hpos j (mem_Ico.1 hj).1 (mem_Ico.1 hj).2.le).le)
    have hsum : √2 * B y a m - |S y a m| = ∑ j ∈ Ico a m, (√2 * u y j ^ 2 - u y j) := by
      rw [hS, B, S, mul_sum, ← sum_sub_distrib]
    have h1 : u y a ≤ 1 := le_trans (le_abs_self _) (abs_u_le_one y a)
    have h2 := hpos m ham le_rfl
    linarith
  · have hneg : ∀ j, a ≤ j → j ≤ m → 0 < -u y j := fun j h1 h2 => by
      have := (u_neg_iff hy j).2 (fun h' => hev ((hfz j h1 h2).1 h')); linarith
    have ht := tele_bound (fun j => -u y j) (fun j => by rw [u_succ]; ring) ham
      fun j h1 h2 => hneg j h1 h2.le
    have hS : |S y a m| = ∑ j ∈ Ico a m, -u y j := by
      rw [S, abs_of_nonpos (sum_nonpos fun j hj =>
        (neg_pos.1 (hneg j (mem_Ico.1 hj).1 (mem_Ico.1 hj).2.le)).le), sum_neg_distrib]
    have hsum : √2 * B y a m - |S y a m| = ∑ j ∈ Ico a m, (√2 * (-u y j) ^ 2 - -u y j) := by
      rw [hS, B, mul_sum, ← sum_sub_distrib]; simp only [neg_sq]
    have h1 : -u y a ≤ 1 := le_trans (neg_le_abs _) (abs_u_le_one y a)
    have h2 := hneg m ham le_rfl
    linarith

/-- Prefix form of item 3: if trit `1` is absent from index `A` on, then
`√2 B_{0,N} - |S_{0,N}| ≤ (√2 + 1) A + 1/4` for every `N`. -/
theorem two_harmonic_bounded_of_not_recurs {y : ℝ} (hy : Irrational y) {A : ℕ}
    (h : ∀ j, A ≤ j → wordAt 3 1 y j ≠ 1) (N : ℕ) :
    √2 * B y 0 N - |S y 0 N| ≤ (√2 + 1) * A + 1 / 4 := by
  have hs : (0 : ℝ) ≤ √2 := Real.sqrt_nonneg 2
  have hBcard : ∀ a m, B y a m ≤ (m - a : ℕ) := fun a m => by
    calc B y a m ≤ ∑ _j ∈ Ico a m, (1 : ℝ) := sum_le_sum fun j _ => by
          have := abs_u_le_one y j
          nlinarith [abs_nonneg (u y j), sq_abs (u y j)]
      _ = (m - a : ℕ) := by simp
  have hA : (0 : ℝ) ≤ A := by positivity
  rcases le_total N A with hNA | hAN
  · have h1 := hBcard 0 N
    have h3 : ((N - 0 : ℕ) : ℝ) ≤ A := by simp; exact_mod_cast hNA
    have := mul_le_mul_of_nonneg_left (h1.trans h3) hs
    nlinarith [abs_nonneg (S y 0 N)]
  · have hband := two_harmonic_band hy hAN fun j hj _ => h j hj
    have hsplitS : S y 0 N = S y 0 A + S y A N := by
      unfold S; rw [sum_Ico_consecutive _ (Nat.zero_le A) hAN]
    have hsplitB : B y 0 N = B y 0 A + B y A N := by
      unfold B; rw [sum_Ico_consecutive _ (Nat.zero_le A) hAN]
    have hS1 : |S y 0 A| ≤ A := by
      have h1 : |S y 0 A| ≤ V y 0 A := abs_sum_le_sum_abs _ _
      have h2 := V_le_card y 0 A
      simp only [Nat.sub_zero] at h2
      linarith
    have hB1 : √2 * B y 0 A ≤ √2 * A :=
      mul_le_mul_of_nonneg_left (by simpa using hBcard 0 A) hs
    have htri : |S y A N| ≤ |S y 0 N| + |S y 0 A| := by
      rw [hsplitS]
      calc |S y A N| = |(S y 0 A + S y A N) - S y 0 A| := by ring_nf
        _ ≤ |S y 0 A + S y A N| + |S y 0 A| := abs_sub _ _
    rw [hsplitB]
    nlinarith

/-- An unbounded positive excess `√2 B_{0,N} - |S_{0,N}|` forces recurrence of trit `1`. -/
theorem recurs_of_two_harmonic_unbounded {y : ℝ} (hy : Irrational y)
    (hU : ∀ C : ℝ, ∃ N, C < √2 * B y 0 N - |S y 0 N|) : TernaryRecurs y 1 := by
  intro K
  by_contra hK
  push Not at hK
  obtain ⟨N, hN⟩ := hU ((√2 + 1) * K + 1 / 4)
  have := two_harmonic_bounded_of_not_recurs hy (A := K) (fun j hj => hK j hj) N
  linarith

end Phase68.Sign

#print axioms Phase68.Sign.flip_iff
#print axioms Phase68.Sign.abs_u_ge_of_digit_one
#print axioms Phase68.Sign.V_sub_abs_S_eq
#print axioms Phase68.Sign.bounded_of_not_recurs
#print axioms Phase68.Sign.mass_ge_of_flip_starts
#print axioms Phase68.Sign.unbounded_iff_recurs
#print axioms Phase68.Sign.band_flip
#print axioms Phase68.Sign.recurs_of_late_bands
#print axioms Phase68.Sign.two_harmonic_band
#print axioms Phase68.Sign.two_harmonic_bounded_of_not_recurs
#print axioms Phase68.Sign.recurs_of_two_harmonic_unbounded
