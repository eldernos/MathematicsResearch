module

public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Algebra.Order.Chebyshev
public import Mathlib.Algebra.Order.Round
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.BigOperators.Field
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.FinCases
public import Mathlib.Tactic.IntervalCases

@[expose] public section

/-!
# Phase 77 · Six-bin score: projection, support, margin, packets

The score argument is independent of the switch identities.

Setting.  A *tag* is `w = u + v` in `Z/6`, where `u`, `v` are the sixth-bins of the two
coordinates of a split `z = s + r`.  For a finite packet `P` of starts,
`N u v = #{n ∈ P | u_n = u, v_n = v}` is the 6×6 table, `colSum N v = Σ_u N u v`,
`diag N w = Σ_v N (w - v) v = #{n ∈ P | w_n = w}` is the raw tag count `b_w`,
`cond N u v = N u v / colSum N v` is the conditional row frequency `p_{u|v}`
(Lean's `x / 0 = 0` makes an empty column harmless), `qv N w = (1/6) Σ_v cond N (w - v) v`
is the diagonal-averaged vector `q_w`, and `score H = 6 Σ_w (H_w - 1/6)^2` is `D(H)`.

What is proved (all with `propext`, `Classical.choice`, `Quot.sound` only):

* Part A: exact within-diagonal variance identity and the projection inequality
  `6 Σ_w (q_w - q'_w)^2 ≤ Σ_{u,v} (p_{u|v} - p'_{u|v})^2` for arbitrary arrays.
* Part B: packet tables, `diag = raw tag count`, `q_w > 0 ↔ b_w > 0`, `b_w ≥ 6 (min col) q_w`;
  the raw-`Q` projection inequality is *false* (explicit finite counter-table).
* Part C: `score` algebra, Fourier form, support cost `6/h - 1`, integer thresholds
  `5 Σ b² < B²` (all six bins) and `4 Σ b² < B²` (any two bins), their sharpness.
* Part D: fixed margin `D ≤ c ⟹ H_w ≥ (1 - √(5c))/6`, attained; count form.
* Part E: deletion transfer `√D(q) ≤ √(6Σ(q-q')²) + √D(q')` and the conditional consequence.
* Part F: real-number layer: even bin forces the ternary digit; lower/upper tags force the
  half; late-packet and macroscopic-window consequences; the nine-slot pool geometry.

What is *not* proved here: any estimate of an actual histogram of the logarithm series, the
deletion estimates for `q'`, and the passage from half-tags to digits `0`/`2` (tail/flip bridge).
Those enter only as explicit hypotheses of the theorems below.
-/

namespace NormalityChecker.Phase77Score

open Finset

/-! ## Part A · diagonal projection -/

/-- Mean of an array over the diagonal `u + v = w` (six cells). -/
noncomputable def proj (f : Fin 6 → Fin 6 → ℝ) (w : Fin 6) : ℝ := (∑ v, f (w - v) v) / 6

theorem proj_sub (f g : Fin 6 → Fin 6 → ℝ) (w : Fin 6) :
    proj (fun u v => f u v - g u v) w = proj f w - proj g w := by
  unfold proj
  rw [Finset.sum_sub_distrib]
  ring

/-- Reindex `Σ_u Σ_v g u v` along the diagonals `u = w - v`. -/
theorem sum_reindex (g : Fin 6 → Fin 6 → ℝ) :
    ∑ u, ∑ v, g u v = ∑ w, ∑ v, g (w - v) v := by
  rw [Finset.sum_comm, Finset.sum_comm (f := fun w v => g (w - v) v)]
  refine Finset.sum_congr rfl fun v _ => ?_
  exact (Equiv.sum_comp (Equiv.subRight v) (fun u => g u v)).symm

theorem sum_sq_sub_mean (a : Fin 6 → ℝ) :
    ∑ v, (a v - (∑ v, a v) / 6) ^ 2 = ∑ v, a v ^ 2 - (∑ v, a v) ^ 2 / 6 := by
  simp only [Fin.sum_univ_six]
  ring

/-- Exact variance identity: the total square of an array is the square of its diagonal means
(weighted by 6) plus the within-diagonal variance. -/
theorem variance_identity (δ : Fin 6 → Fin 6 → ℝ) :
    ∑ u, ∑ v, δ u v ^ 2
      = 6 * ∑ w, proj δ w ^ 2 + ∑ w, ∑ v, (δ (w - v) v - proj δ w) ^ 2 := by
  have key : ∀ w : Fin 6, ∑ v, (δ (w - v) v - proj δ w) ^ 2
      = ∑ v, δ (w - v) v ^ 2 - 6 * proj δ w ^ 2 := by
    intro w
    have h := sum_sq_sub_mean (fun v => δ (w - v) v)
    unfold proj
    beta_reduce at h
    rw [h]
    ring
  rw [sum_reindex (fun u v => δ u v ^ 2)]
  simp only [key, Finset.sum_sub_distrib, ← Finset.mul_sum]
  ring

/-- Projection inequality for arbitrary arrays. -/
theorem projection_inequality (p p' : Fin 6 → Fin 6 → ℝ) :
    6 * ∑ w, (proj p w - proj p' w) ^ 2 ≤ ∑ u, ∑ v, (p u v - p' u v) ^ 2 := by
  have h := variance_identity (fun u v => p u v - p' u v)
  have hnn : 0 ≤ ∑ w, ∑ v, ((fun u v => p u v - p' u v) (w - v) v
      - proj (fun u v => p u v - p' u v) w) ^ 2 :=
    Finset.sum_nonneg fun w _ => Finset.sum_nonneg fun v _ => sq_nonneg _
  have e : ∀ w, proj (fun u v => p u v - p' u v) w = proj p w - proj p' w := proj_sub p p'
  simp only [e] at h
  simp only [e] at hnn
  linarith

/-! ## Part B · tables, conditional frequencies, raw tag counts -/

/-- Column sum `Σ_u N u v`. -/
def colSum (N : Fin 6 → Fin 6 → ℕ) (v : Fin 6) : ℕ := ∑ u, N u v

/-- Raw tag count `b_w = Σ_v N (w - v) v` (all cells with `u + v = w`). -/
def diag (N : Fin 6 → Fin 6 → ℕ) (w : Fin 6) : ℕ := ∑ v, N (w - v) v

/-- Conditional row frequency `p_{u|v}` (an empty column gives `0`). -/
noncomputable def cond (N : Fin 6 → Fin 6 → ℕ) (u v : Fin 6) : ℝ :=
  (N u v : ℝ) / (colSum N v : ℝ)

/-- The diagonal-averaged conditional vector `q_w`. -/
noncomputable def qv (N : Fin 6 → Fin 6 → ℕ) (w : Fin 6) : ℝ := proj (cond N) w

/-- The raw (actual-frequency) vector `Q_w = b_w / B`. -/
noncomputable def rawQ (N : Fin 6 → Fin 6 → ℕ) (w : Fin 6) : ℝ :=
  (diag N w : ℝ) / ((∑ w', diag N w' : ℕ) : ℝ)

theorem cond_nonneg (N : Fin 6 → Fin 6 → ℕ) (u v : Fin 6) : 0 ≤ cond N u v := by
  unfold cond
  positivity

theorem le_colSum (N : Fin 6 → Fin 6 → ℕ) (u v : Fin 6) : N u v ≤ colSum N v :=
  Finset.single_le_sum (f := fun u => N u v) (fun _ _ => Nat.zero_le _) (Finset.mem_univ u)

theorem cond_pos_iff (N : Fin 6 → Fin 6 → ℕ) (u v : Fin 6) : 0 < cond N u v ↔ 0 < N u v := by
  unfold cond
  constructor
  · intro h
    by_contra h0
    have : N u v = 0 := Nat.eq_zero_of_not_pos h0
    simp [this] at h
  · intro h
    have hc : 0 < colSum N v := lt_of_lt_of_le h (le_colSum N u v)
    exact div_pos (Nat.cast_pos.2 h) (Nat.cast_pos.2 hc)

theorem cond_col_sum (N : Fin 6 → Fin 6 → ℕ) (v : Fin 6) (h : 0 < colSum N v) :
    ∑ u, cond N u v = 1 := by
  unfold cond
  rw [← Finset.sum_div]
  have : (colSum N v : ℝ) = ∑ u, (N u v : ℝ) := by unfold colSum; push_cast; rfl
  rw [← this]
  exact div_self (Nat.cast_pos.2 h).ne'

/-- If every column is occupied, `q` is a probability vector (sums to one). -/
theorem sum_qv (N : Fin 6 → Fin 6 → ℕ) (h : ∀ v, 0 < colSum N v) : ∑ w, qv N w = 1 := by
  unfold qv proj
  rw [← Finset.sum_div, ← sum_reindex (fun u v => cond N u v), Finset.sum_comm]
  simp only [cond_col_sum N _ (h _)]
  simp

theorem cast_diag (N : Fin 6 → Fin 6 → ℕ) (w : Fin 6) :
    (diag N w : ℝ) = ∑ v, (N (w - v) v : ℝ) := by
  unfold diag
  push_cast
  rfl

/-- **Support equality**: the conditional vector is positive exactly where the actual count is. -/
theorem qv_pos_iff (N : Fin 6 → Fin 6 → ℕ) (w : Fin 6) : 0 < qv N w ↔ 0 < diag N w := by
  unfold qv proj
  rw [div_pos_iff_of_pos_right (by norm_num : (0:ℝ) < 6)]
  rw [Finset.sum_pos_iff_of_nonneg (fun v _ => cond_nonneg N _ v)]
  constructor
  · rintro ⟨v, _, hv⟩
    have h1 : 0 < N (w - v) v := (cond_pos_iff N _ v).1 hv
    unfold diag
    exact lt_of_lt_of_le h1
      (Finset.single_le_sum (f := fun v => N (w - v) v) (fun _ _ => Nat.zero_le _)
        (Finset.mem_univ v))
  · intro h
    unfold diag at h
    obtain ⟨v, hv, h1⟩ := (Finset.sum_pos_iff_of_nonneg (fun _ _ => Nat.zero_le _) |>.1
      (by simpa using h) : ∃ v ∈ Finset.univ, 0 < N (w - v) v)
    exact ⟨v, hv, (cond_pos_iff N _ v).2 h1⟩

/-- **Actual versus conditional**: `b_w ≥ m · 6 q_w` whenever every column sum is at least `m`. -/
theorem diag_ge_cond (N : Fin 6 → Fin 6 → ℕ) (m : ℝ)
    (hm : ∀ v, m ≤ (colSum N v : ℝ)) (w : Fin 6) :
    m * (6 * qv N w) ≤ (diag N w : ℝ) := by
  have h6 : 6 * qv N w = ∑ v, cond N (w - v) v := by
    unfold qv proj
    ring
  rw [h6, cast_diag, Finset.mul_sum]
  refine Finset.sum_le_sum fun v _ => ?_
  by_cases hc : colSum N v = 0
  · have h0 : N (w - v) v = 0 := Nat.le_zero.1 (hc ▸ le_colSum N (w - v) v)
    simp [cond, h0]
  · have hpos : (0:ℝ) < colSum N v := Nat.cast_pos.2 (Nat.pos_of_ne_zero hc)
    unfold cond
    rw [← mul_div_assoc, div_le_iff₀ hpos]
    rw [mul_comm m]
    exact mul_le_mul_of_nonneg_left (hm v) (Nat.cast_nonneg _)

/-! ### Tables of a packet -/

section Packet

variable (P : Finset ℕ) (f g : ℕ → Fin 6)

/-- The 6×6 table of a packet for the two bin sequences `f` (row, `u_n`) and `g` (column, `v_n`). -/
def tab (u v : Fin 6) : ℕ := (P.filter fun n => f n = u ∧ g n = v).card

/-- Number of starts in `P` with tag `f n + g n = w`. -/
def tagCount (w : Fin 6) : ℕ := (P.filter fun n => f n + g n = w).card

theorem diag_tab (w : Fin 6) : diag (tab P f g) w = tagCount P f g w := by
  unfold diag tab tagCount
  rw [Finset.card_eq_sum_card_fiberwise (f := g) (t := Finset.univ)
    (fun _ _ => Finset.mem_coe.2 (Finset.mem_univ _))]
  refine (Finset.sum_congr rfl fun v _ => ?_).symm
  rw [Finset.filter_filter]
  congr 1
  apply Finset.filter_congr
  intro n _
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨?_, h2⟩
    rw [eq_sub_iff_add_eq, ← h2]
    exact h1
  · rintro ⟨h1, h2⟩
    refine ⟨?_, h2⟩
    rw [h1, h2, sub_add_cancel]

theorem colSum_tab (v : Fin 6) : colSum (tab P f g) v = (P.filter fun n => g n = v).card := by
  unfold colSum tab
  rw [Finset.card_eq_sum_card_fiberwise (f := f) (t := Finset.univ)
    (fun _ _ => Finset.mem_coe.2 (Finset.mem_univ _))]
  refine Finset.sum_congr rfl fun u _ => ?_
  rw [Finset.filter_filter]
  congr 1
  apply Finset.filter_congr
  intro n _
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨h2, h1⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h2, h1⟩

theorem sum_tagCount : ∑ w, tagCount P f g w = P.card := by
  unfold tagCount
  rw [Finset.card_eq_sum_card_fiberwise (f := fun n => f n + g n) (s := P) (t := Finset.univ)
    (fun _ _ => Finset.mem_coe.2 (Finset.mem_univ _))]

end Packet

/-- Both tables are built from the same starts: the shared-packet construction. -/
theorem tab_diag_sum (P : Finset ℕ) (f g : ℕ → Fin 6) :
    ∑ w, diag (tab P f g) w = P.card := by
  simp only [diag_tab]
  exact sum_tagCount P f g

/-! ### The raw `Q` projection inequality is false -/

/-- Same conditional table, different column weights. -/
def ctrlW1 : Fin 6 → Fin 6 → ℕ := fun u _ => if u = 0 then 1 else 0
def ctrlW2 : Fin 6 → Fin 6 → ℕ := fun u v => if u = 0 then (if v = 0 then 2 else 1) else 0

theorem ctrlW_colSum1 (v : Fin 6) : colSum ctrlW1 v = 1 := by
  fin_cases v <;> decide

theorem ctrlW_colSum2 (v : Fin 6) : colSum ctrlW2 v = if v = 0 then 2 else 1 := by
  fin_cases v <;> decide

theorem ctrlW_cond_eq (u v : Fin 6) : cond ctrlW1 u v = cond ctrlW2 u v := by
  unfold cond
  rw [ctrlW_colSum1, ctrlW_colSum2]
  by_cases hu : u = 0 <;> by_cases hv : v = 0 <;> simp [ctrlW1, ctrlW2, hu, hv]

theorem ctrlW_diag1 (w : Fin 6) : diag ctrlW1 w = 1 := by
  fin_cases w <;> decide

theorem ctrlW_diag2 (w : Fin 6) : diag ctrlW2 w = if w = 0 then 2 else 1 := by
  fin_cases w <;> decide

/-- Raw frequencies `Q` differ although every conditional frequency agrees:
`6 Σ_w (Q_w - Q'_w)^2 > 0 = Σ_{u,v} (p_{u|v} - p'_{u|v})^2`.  So the projection
inequality cannot be assumed for raw `Q`; it holds for `q` only. -/
theorem raw_projection_fails :
    (∀ v, 0 < colSum ctrlW1 v) ∧ (∀ v, 0 < colSum ctrlW2 v) ∧
    (∑ u, ∑ v, (cond ctrlW1 u v - cond ctrlW2 u v) ^ 2 = 0) ∧
    0 < 6 * ∑ w, (rawQ ctrlW1 w - rawQ ctrlW2 w) ^ 2 := by
  refine ⟨fun v => by rw [ctrlW_colSum1]; norm_num,
    fun v => by rw [ctrlW_colSum2]; split_ifs <;> norm_num, ?_, ?_⟩
  · simp [ctrlW_cond_eq]
  · have e1 : ∑ w', diag ctrlW1 w' = 6 := by decide
    have e2 : ∑ w', diag ctrlW2 w' = 7 := by decide
    unfold rawQ
    rw [e1, e2]
    simp only [Fin.sum_univ_six, ctrlW_diag1, ctrlW_diag2]
    norm_num

/-! ## Part C · scores, Fourier form, support cost, integer thresholds -/

/-- The finite histogram score `D(H) = 6 Σ_w (H_w - 1/6)^2` (not an interval discrepancy). -/
noncomputable def score (H : Fin 6 → ℝ) : ℝ := 6 * ∑ w, (H w - 1 / 6) ^ 2

theorem score_nonneg (H : Fin 6 → ℝ) : 0 ≤ score H := by
  unfold score
  positivity

theorem score_eq (H : Fin 6 → ℝ) (h : ∑ w, H w = 1) :
    score H = 6 * ∑ w, H w ^ 2 - 1 := by
  unfold score
  simp only [Fin.sum_univ_six] at h ⊢
  linear_combination (-2) * h

/-- Real coordinates of `|A_1|^2` for `A_h = Σ_w H_w ζ^{hw}`, `ζ = exp(2πi/6) = 1/2 + i√3/2`. -/
noncomputable def fourier1 (H : Fin 6 → ℝ) : ℝ :=
  (H 0 + (H 1 - H 2 - H 4 + H 5) / 2 - H 3) ^ 2 + 3 / 4 * (H 1 + H 2 - H 4 - H 5) ^ 2

/-- Real coordinates of `|A_2|^2`. -/
noncomputable def fourier2 (H : Fin 6 → ℝ) : ℝ :=
  (H 0 + H 3 - (H 1 + H 2 + H 4 + H 5) / 2) ^ 2 + 3 / 4 * (H 1 - H 2 + H 4 - H 5) ^ 2

/-- `A_3 = Σ_w (-1)^w H_w`. -/
def fourier3 (H : Fin 6 → ℝ) : ℝ := H 0 - H 1 + H 2 - H 3 + H 4 - H 5

/-- `D(H) = 2|A_1|^2 + 2|A_2|^2 + |A_3|^2` for a unit-mass vector (Parseval on `Z/6`),
checked in real coordinates of the sixth-root basis. -/
theorem score_fourier (H : Fin 6 → ℝ) (h : ∑ w, H w = 1) :
    score H = 2 * fourier1 H + 2 * fourier2 H + fourier3 H ^ 2 := by
  rw [score_eq H h]
  unfold fourier1 fourier2 fourier3
  simp only [Fin.sum_univ_six] at h ⊢
  have e : 6 * (H 0 ^ 2 + H 1 ^ 2 + H 2 ^ 2 + H 3 ^ 2 + H 4 ^ 2 + H 5 ^ 2)
      = (H 0 + H 1 + H 2 + H 3 + H 4 + H 5) ^ 2
        + 2 * ((H 0 + (H 1 - H 2 - H 4 + H 5) / 2 - H 3) ^ 2
            + 3 / 4 * (H 1 + H 2 - H 4 - H 5) ^ 2)
        + 2 * ((H 0 + H 3 - (H 1 + H 2 + H 4 + H 5) / 2) ^ 2
            + 3 / 4 * (H 1 - H 2 + H 4 - H 5) ^ 2)
        + (H 0 - H 1 + H 2 - H 3 + H 4 - H 5) ^ 2 := by ring
  rw [e, h]
  ring

/-- **Support cost.** A unit-mass vector supported on `h` bins has `D ≥ 6/h - 1`. -/
theorem support_cost (H : Fin 6 → ℝ) (S : Finset (Fin 6)) (hS : S.Nonempty)
    (hz : ∀ w ∉ S, H w = 0) (hsum : ∑ w, H w = 1) :
    6 / (S.card : ℝ) - 1 ≤ score H := by
  have h1 : ∑ w ∈ S, H w = 1 := by
    rw [← hsum]
    exact Finset.sum_subset (Finset.subset_univ S) (fun w _ hw => hz w hw)
  have h2 : (∑ w ∈ S, H w) ^ 2 ≤ S.card * ∑ w ∈ S, H w ^ 2 := sq_sum_le_card_mul_sum_sq
  have h3 : ∑ w ∈ S, H w ^ 2 ≤ ∑ w, H w ^ 2 :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ S) (fun _ _ _ => sq_nonneg _)
  have hc : (0 : ℝ) < S.card := Nat.cast_pos.2 hS.card_pos
  rw [score_eq H hsum]
  rw [h1] at h2
  have h4 : 1 ≤ (S.card : ℝ) * ∑ w, H w ^ 2 := by
    have : (S.card : ℝ) * ∑ w ∈ S, H w ^ 2 ≤ S.card * ∑ w, H w ^ 2 :=
      mul_le_mul_of_nonneg_left h3 hc.le
    linarith
  rw [sub_le_sub_iff_right, div_le_iff₀ hc]
  nlinarith

/-- A natural-number histogram with all mass on `S` has `B² ≤ |S| · Σ b²`. -/
theorem sq_le_card_mul (b : Fin 6 → ℕ) (S : Finset (Fin 6)) (hz : ∀ w ∉ S, b w = 0) :
    (∑ w, b w) ^ 2 ≤ S.card * ∑ w, b w ^ 2 := by
  have h1 : ∑ w ∈ S, b w = ∑ w, b w :=
    Finset.sum_subset (Finset.subset_univ S) (fun w _ hw => hz w hw)
  have h2 : (∑ w ∈ S, b w) ^ 2 ≤ S.card * ∑ w ∈ S, b w ^ 2 := sq_sum_le_card_mul_sum_sq
  have h3 : ∑ w ∈ S, b w ^ 2 ≤ ∑ w, b w ^ 2 := Finset.sum_le_sum_of_subset (Finset.subset_univ S)
  rw [h1] at h2
  exact h2.trans (Nat.mul_le_mul_left _ h3)

/-- Any support of the integer histogram has more than `h` bins once `h · Σ b² < B²`. -/
theorem support_card_gt (b : Fin 6 → ℕ) (S : Finset (Fin 6)) (hz : ∀ w ∉ S, b w = 0) (h : ℕ)
    (hlt : h * ∑ w, b w ^ 2 < (∑ w, b w) ^ 2) : h < S.card := by
  by_contra hle0
  have hle := not_lt.1 hle0
  have h1 := sq_le_card_mul b S hz
  have h2 : S.card * ∑ w, b w ^ 2 ≤ h * ∑ w, b w ^ 2 := Nat.mul_le_mul_right _ hle
  exact absurd (lt_of_lt_of_le hlt (h1.trans h2)) (lt_irrefl _)

/-- `5 Σ b² < B²` occupies all six bins (hence all three even bins: each digit). -/
theorem all_bins_of_five (b : Fin 6 → ℕ) (h : 5 * ∑ w, b w ^ 2 < (∑ w, b w) ^ 2) (w : Fin 6) :
    0 < b w := by
  by_contra h0
  have hz : ∀ w' ∉ Finset.univ.erase w, b w' = 0 := by
    intro w' hw'
    have : w' = w := by simpa using hw'
    subst this
    exact Nat.eq_zero_of_not_pos h0
  have h1 := support_card_gt b _ hz 5 h
  rw [Finset.card_erase_of_mem (Finset.mem_univ _)] at h1
  simp at h1

/-- `4 Σ b² < B²` leaves at most one empty bin: every two distinct bins contain an occupied one. -/
theorem pair_of_four (b : Fin 6 → ℕ) (h : 4 * ∑ w, b w ^ 2 < (∑ w, b w) ^ 2) (i j : Fin 6)
    (hij : i ≠ j) : 0 < b i ∨ 0 < b j := by
  by_contra h0
  have h0' := not_or.1 h0
  have hi : b i = 0 := Nat.eq_zero_of_not_pos h0'.1
  have hj : b j = 0 := Nat.eq_zero_of_not_pos h0'.2
  have hz : ∀ w' ∉ (Finset.univ.erase i).erase j, b w' = 0 := by
    intro w' hw'
    simp only [Finset.mem_erase, Finset.mem_univ, and_true, not_and, not_not] at hw'
    by_cases hw : w' = j
    · rw [hw]; exact hj
    · rw [hw'  hw]; exact hi
  have h1 := support_card_gt b _ hz 4 h
  have hj' : j ∈ Finset.univ.erase i := by simp [Ne.symm hij]
  rw [Finset.card_erase_of_mem hj', Finset.card_erase_of_mem (Finset.mem_univ _)] at h1
  simp at h1

/-- The two-sided test `|U - V| < B - b₂ - b₅` is exactly `U > 0 ∧ V > 0`, `U = b₀+b₁`, `V = b₃+b₄`. -/
theorem two_sided_iff (b : Fin 6 → ℕ) :
    |((b 0 + b 1 : ℕ) : ℤ) - ((b 3 + b 4 : ℕ) : ℤ)| < ((∑ w, b w : ℕ) : ℤ) - b 2 - b 5
      ↔ 0 < b 0 + b 1 ∧ 0 < b 3 + b 4 := by
  rw [abs_lt]
  simp only [Fin.sum_univ_six]
  push_cast
  omega

/-- `Q_w = b_w / B`. -/
noncomputable def Qvec (b : Fin 6 → ℕ) (w : Fin 6) : ℝ := (b w : ℝ) / ((∑ w', b w' : ℕ) : ℝ)

theorem sum_Qvec (b : Fin 6 → ℕ) (hB : 0 < ∑ w, b w) : ∑ w, Qvec b w = 1 := by
  unfold Qvec
  rw [← Finset.sum_div]
  have : ((∑ w', b w' : ℕ) : ℝ) = ∑ w', (b w' : ℝ) := by push_cast; rfl
  rw [← this]
  exact div_self (Nat.cast_pos.2 hB).ne'

theorem score_Qvec (b : Fin 6 → ℕ) (hB : 0 < ∑ w, b w) :
    score (Qvec b) = 6 * (∑ w, (b w : ℝ) ^ 2) / ((∑ w, b w : ℕ) : ℝ) ^ 2 - 1 := by
  rw [score_eq _ (sum_Qvec b hB)]
  unfold Qvec
  have hBr : (0 : ℝ) < ((∑ w', b w' : ℕ) : ℝ) := Nat.cast_pos.2 hB
  simp only [div_pow]
  rw [← Finset.sum_div]
  ring

/-- `D(Q) < 1/5 ⟺ 5 Σ b² < B²`. -/
theorem score_lt_fifth_iff (b : Fin 6 → ℕ) (hB : 0 < ∑ w, b w) :
    score (Qvec b) < 1 / 5 ↔ 5 * ∑ w, b w ^ 2 < (∑ w, b w) ^ 2 := by
  have hBr : (0 : ℝ) < ((∑ w', b w' : ℕ) : ℝ) := Nat.cast_pos.2 hB
  rw [score_Qvec b hB, sub_lt_iff_lt_add, div_lt_iff₀ (by positivity)]
  have : (5 * ∑ w, b w ^ 2 < (∑ w, b w) ^ 2) ↔
      ((5 * ∑ w, b w ^ 2 : ℕ) : ℝ) < (((∑ w, b w) ^ 2 : ℕ) : ℝ) := (Nat.cast_lt (α := ℝ)).symm
  rw [this]
  push_cast
  constructor <;> intro h <;> linarith

/-- `D(Q) < 1/2 ⟺ 4 Σ b² < B²`. -/
theorem score_lt_half_iff (b : Fin 6 → ℕ) (hB : 0 < ∑ w, b w) :
    score (Qvec b) < 1 / 2 ↔ 4 * ∑ w, b w ^ 2 < (∑ w, b w) ^ 2 := by
  have hBr : (0 : ℝ) < ((∑ w', b w' : ℕ) : ℝ) := Nat.cast_pos.2 hB
  rw [score_Qvec b hB, sub_lt_iff_lt_add, div_lt_iff₀ (by positivity)]
  have : (4 * ∑ w, b w ^ 2 < (∑ w, b w) ^ 2) ↔
      ((4 * ∑ w, b w ^ 2 : ℕ) : ℝ) < (((∑ w, b w) ^ 2 : ℕ) : ℝ) := (Nat.cast_lt (α := ℝ)).symm
  rw [this]
  push_cast
  constructor <;> intro h <;> linarith

/-! ## Part D · fixed margin -/

/-- **Fixed margin.** `D(H) ≤ c` and unit mass force `H_w ≥ (1 - √(5c))/6` for every `w`. -/
theorem margin_lower (H : Fin 6 → ℝ) (hsum : ∑ w, H w = 1) (c : ℝ) (hc : score H ≤ c)
    (w : Fin 6) : (1 - √(5 * c)) / 6 ≤ H w := by
  set e : Fin 6 → ℝ := fun i => H i - 1 / 6 with he
  have hsum0 : ∑ i, e i = 0 := by
    simp only [he, Fin.sum_univ_six] at hsum ⊢
    linarith
  have hsplit : e w + ∑ i ∈ Finset.univ.erase w, e i = 0 := by
    rw [Finset.add_sum_erase _ _ (Finset.mem_univ w)]
    exact hsum0
  have hsq : e w ^ 2 + ∑ i ∈ Finset.univ.erase w, e i ^ 2 = ∑ i, e i ^ 2 :=
    Finset.add_sum_erase _ (fun i => e i ^ 2) (Finset.mem_univ w)
  have hcs : (∑ i ∈ Finset.univ.erase w, e i) ^ 2
      ≤ 5 * ∑ i ∈ Finset.univ.erase w, e i ^ 2 := by
    have := sq_sum_le_card_mul_sum_sq (s := Finset.univ.erase w) (f := e)
    rw [Finset.card_erase_of_mem (Finset.mem_univ _)] at this
    simpa using this
  have hscore : 6 * ∑ i, e i ^ 2 ≤ c := hc
  have hrest : ∑ i ∈ Finset.univ.erase w, e i = -e w := by linarith
  rw [hrest] at hcs
  have h36 : 36 * e w ^ 2 ≤ 5 * c := by nlinarith
  have hc0 : 0 ≤ 5 * c := by nlinarith [sq_nonneg (e w)]
  have hsq' : (-e w) ^ 2 ≤ (√(5 * c) / 6) ^ 2 := by
    rw [div_pow, Real.sq_sqrt hc0]
    nlinarith
  have habs := abs_le_of_sq_le_sq hsq' (by positivity)
  have : -e w ≤ √(5 * c) / 6 := (le_abs_self _).trans habs
  have hew : e w = H w - 1 / 6 := rfl
  linarith

/-- Counting form of the fixed margin: each tag occurs at least `B (1 - √(5c))/6` times. -/
theorem count_lower (b : Fin 6 → ℕ) (hB : 0 < ∑ w, b w) (c : ℝ) (hc : score (Qvec b) ≤ c)
    (w : Fin 6) : (1 - √(5 * c)) / 6 * ((∑ w', b w' : ℕ) : ℝ) ≤ b w := by
  have h := margin_lower (Qvec b) (sum_Qvec b hB) c hc w
  have hBr : (0 : ℝ) < ((∑ w', b w' : ℕ) : ℝ) := Nat.cast_pos.2 hB
  unfold Qvec at h
  rw [le_div_iff₀ hBr] at h
  exact h

/-- **The margin is sharp**: for `0 ≤ c ≤ 1/5` some nonnegative unit-mass vector attains it. -/
theorem margin_sharp (c : ℝ) (hc0 : 0 ≤ c) (hc1 : c ≤ 1 / 5) (w0 : Fin 6) :
    ∃ H : Fin 6 → ℝ, (∀ w, 0 ≤ H w) ∧ ∑ w, H w = 1 ∧ score H = c ∧
      H w0 = (1 - √(5 * c)) / 6 := by
  obtain ⟨t, htdef⟩ : ∃ t, t = √(5 * c) := ⟨_, rfl⟩
  have ht : t ^ 2 = 5 * c := by rw [htdef]; exact Real.sq_sqrt (by linarith)
  have ht1 : t ≤ 1 := by rw [htdef]; exact Real.sqrt_le_one.2 (by linarith)
  have ht0 : 0 ≤ t := by rw [htdef]; exact Real.sqrt_nonneg _
  rw [← htdef]
  refine ⟨fun w => if w = w0 then (1 - t) / 6 else (1 + t / 5) / 6, ?_, ?_, ?_, ?_⟩
  · intro w
    by_cases h : w = w0
    · simp only [h, ↓reduceIte]; linarith
    · simp only [h, ↓reduceIte]; positivity
  · fin_cases w0 <;> simp [Fin.sum_univ_six] <;> ring
  · unfold score
    fin_cases w0 <;> simp [Fin.sum_univ_six] <;> linear_combination (1 / 5) * ht
  · simp

/-! ### Finite controls (the two sharp limiting histograms and a conditional-versus-diagonal table) -/

/-- `(1,1,0,1,1,1)`: five bins occupied, `5 Σ b² = B²`, bin 2 empty. -/
def ctrlB5 : Fin 6 → ℕ := fun w => if w = 2 then 0 else 1

/-- `(1,1,1,0,0,1)`: four bins occupied, `4 Σ b² = B²`, bins 3 and 4 empty. -/
def ctrlB4 : Fin 6 → ℕ := fun w => if w = 3 ∨ w = 4 then 0 else 1

theorem ctrlB5_equality (m : ℕ) :
    5 * ∑ w, (m * ctrlB5 w) ^ 2 = (∑ w, m * ctrlB5 w) ^ 2 ∧ m * ctrlB5 2 = 0 := by
  constructor
  · simp only [Fin.sum_univ_six, ctrlB5]
    simp
    ring
  · simp [ctrlB5]

theorem ctrlB4_equality (m : ℕ) :
    4 * ∑ w, (m * ctrlB4 w) ^ 2 = (∑ w, m * ctrlB4 w) ^ 2 ∧
      m * ctrlB4 3 + m * ctrlB4 4 = 0 := by
  constructor
  · simp only [Fin.sum_univ_six, ctrlB4]
    simp
    ring
  · simp [ctrlB4]

theorem ctrlB5_score : score (Qvec ctrlB5) = 1 / 5 := by
  have hB : 0 < ∑ w, ctrlB5 w := by decide
  rw [score_Qvec _ hB]
  simp only [Fin.sum_univ_six, ctrlB5]
  norm_num

theorem ctrlB4_score : score (Qvec ctrlB4) = 1 / 2 := by
  have hB : 0 < ∑ w, ctrlB4 w := by decide
  rw [score_Qvec _ hB]
  simp only [Fin.sum_univ_six, ctrlB4]
  norm_num

/-- Table whose conditional columns are four-point uniform. -/
def ctrlN : Fin 6 → Fin 6 → ℕ := fun u v => if (u - v).val ≤ 3 then 1 else 0

theorem ctrlN_colSum (v : Fin 6) : colSum ctrlN v = 4 := by
  fin_cases v <;> decide

theorem ctrlN_diag (w : Fin 6) : diag ctrlN w = 4 := by
  fin_cases w <;> decide

theorem ctrlN_cond (u v : Fin 6) : cond ctrlN u v = (ctrlN u v : ℝ) / 4 := by
  unfold cond
  rw [ctrlN_colSum]
  norm_num

theorem ctrlN_binary (u v : Fin 6) : (ctrlN u v : ℝ) ^ 2 = ctrlN u v := by
  unfold ctrlN
  split_ifs <;> norm_num

/-- `q` is exactly uniform, `Q` is exactly uniform, yet every conditional column has
`6 Σ_u (p_{u|v} - 1/6)^2 = 1/2`: diagonal averaging erases the conditional structure. -/
theorem ctrlN_summary :
    (∀ w, qv ctrlN w = 1 / 6) ∧ (∀ w, rawQ ctrlN w = 1 / 6) ∧
      (∀ v, 6 * ∑ u, (cond ctrlN u v - 1 / 6) ^ 2 = 1 / 2) := by
  refine ⟨?_, ?_, ?_⟩
  · intro w
    have h := cast_diag ctrlN w
    rw [ctrlN_diag] at h
    unfold qv proj
    simp only [ctrlN_cond, ← Finset.sum_div, ← h]
    norm_num
  · intro w
    have hB : ∑ w', diag ctrlN w' = 24 := by decide
    unfold rawQ
    rw [hB, ctrlN_diag]
    norm_num
  · intro v
    have hs : ∑ u, (ctrlN u v : ℝ) = 4 := by
      have := ctrlN_colSum v
      unfold colSum at this
      exact_mod_cast this
    simp only [Fin.sum_univ_six] at hs ⊢
    simp only [ctrlN_cond]
    linear_combination (3 / 8) * (ctrlN_binary 0 v + ctrlN_binary 1 v + ctrlN_binary 2 v
      + ctrlN_binary 3 v + ctrlN_binary 4 v + ctrlN_binary 5 v) - (1 / 8) * hs

/-! ## Part E · deletion transfer -/

/-- Minkowski for the score: `√D(H) ≤ √(6 Σ (H - K)²) + √D(K)`. -/
theorem sqrt_score_triangle (H K : Fin 6 → ℝ) :
    √(score H) ≤ √(6 * ∑ w, (H w - K w) ^ 2) + √(score K) := by
  set a : Fin 6 → ℝ := fun w => H w - K w with ha
  set b : Fin 6 → ℝ := fun w => K w - 1 / 6 with hb
  have hSa : 0 ≤ ∑ w, a w ^ 2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
  have hSb : 0 ≤ ∑ w, b w ^ 2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
  have hscoreK : score K = 6 * ∑ w, b w ^ 2 := rfl
  have hscoreH : score H = 6 * ∑ w, a w ^ 2 + 2 * (6 * ∑ w, a w * b w) + 6 * ∑ w, b w ^ 2 := by
    have : ∀ w, (H w - 1 / 6) ^ 2 = a w ^ 2 + 2 * (a w * b w) + b w ^ 2 := by
      intro w; simp only [ha, hb]; ring
    unfold score
    simp only [this, Finset.sum_add_distrib, ← Finset.mul_sum]
    ring
  set α := √(6 * ∑ w, a w ^ 2) with hα
  set β := √(6 * ∑ w, b w ^ 2) with hβ
  have hα2 : α ^ 2 = 6 * ∑ w, a w ^ 2 := Real.sq_sqrt (by positivity)
  have hβ2 : β ^ 2 = 6 * ∑ w, b w ^ 2 := Real.sq_sqrt (by positivity)
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ a b
  have hab : 6 * ∑ w, a w * b w ≤ α * β := by
    have hsq : (6 * ∑ w, a w * b w) ^ 2 ≤ (α * β) ^ 2 := by
      have e : (α * β) ^ 2 = α ^ 2 * β ^ 2 := mul_pow _ _ _
      rw [e, hα2, hβ2]
      nlinarith [hcs]
    exact (le_abs_self _).trans (abs_le_of_sq_le_sq hsq (by positivity))
  have hle : score H ≤ (α + β) ^ 2 := by
    rw [hscoreH]
    nlinarith [hα2, hβ2]
  rw [hscoreK]
  exact (Real.sqrt_le_left (by positivity)).2 hle

/-- The score of `q` is controlled by the table distance `η` and the score `ε` of the
deleted vector: `D(q) ≤ (√η + √ε)^2`. -/
theorem score_qv_le (N N' : Fin 6 → Fin 6 → ℕ) (ε η : ℝ) (hq' : score (qv N') ≤ ε)
    (hp : ∑ u, ∑ v, (cond N u v - cond N' u v) ^ 2 ≤ η) :
    score (qv N) ≤ (√η + √ε) ^ 2 := by
  have hproj := projection_inequality (cond N) (cond N')
  have h1 : 6 * ∑ w, (qv N w - qv N' w) ^ 2 ≤ η := le_trans hproj hp
  have h2 := sqrt_score_triangle (qv N) (qv N')
  have h3 : √(6 * ∑ w, (qv N w - qv N' w) ^ 2) ≤ √η := Real.sqrt_le_sqrt h1
  have h4 : √(score (qv N')) ≤ √ε := Real.sqrt_le_sqrt hq'
  have h5 : √(score (qv N)) ≤ √η + √ε := by linarith
  calc score (qv N) = √(score (qv N)) ^ 2 := (Real.sq_sqrt (score_nonneg _)).symm
    _ ≤ (√η + √ε) ^ 2 := by
      have := Real.sqrt_nonneg (score (qv N))
      nlinarith

/-- **Conditional support.** If all columns of `N` are occupied and `(√η + √ε)^2 < 1/5`,
every raw tag count `b_w` is positive. -/
theorem diag_pos_of_conditional (N N' : Fin 6 → Fin 6 → ℕ) (ε η : ℝ)
    (hN : ∀ v, 0 < colSum N v) (hq' : score (qv N') ≤ ε)
    (hp : ∑ u, ∑ v, (cond N u v - cond N' u v) ^ 2 ≤ η)
    (hlt : (√η + √ε) ^ 2 < 1 / 5) (w : Fin 6) : 0 < diag N w := by
  have hs := score_qv_le N N' ε η hq' hp
  have hm := margin_lower (qv N) (sum_qv N hN) _ hs w
  have hc0 : 0 ≤ 5 * (√η + √ε) ^ 2 := by positivity
  have h1 : √(5 * (√η + √ε) ^ 2) < 1 := by
    rw [← Real.sqrt_one]
    exact Real.sqrt_lt_sqrt hc0 (by linarith)
  exact (qv_pos_iff N w).1 (lt_of_lt_of_le (by linarith) hm)

/-- **Conditional margin transferred to actual counts**, with column weights at least `m`. -/
theorem diag_margin_of_conditional (N N' : Fin 6 → Fin 6 → ℕ) (ε η m : ℝ) (hm0 : 0 ≤ m)
    (hm : ∀ v, m ≤ (colSum N v : ℝ)) (hN : ∀ v, 0 < colSum N v) (hq' : score (qv N') ≤ ε)
    (hp : ∑ u, ∑ v, (cond N u v - cond N' u v) ^ 2 ≤ η) (w : Fin 6) :
    m * (1 - √(5 * (√η + √ε) ^ 2)) ≤ diag N w := by
  have hs := score_qv_le N N' ε η hq' hp
  have hq := margin_lower (qv N) (sum_qv N hN) _ hs w
  have h := diag_ge_cond N m hm w
  have : m * (1 - √(5 * (√η + √ε) ^ 2)) ≤ m * (6 * qv N w) :=
    mul_le_mul_of_nonneg_left (by linarith) hm0
  linarith

/-! ## Part F · real-number layer: bins, tags, digits, packets -/

/-- Sixth-bin index `⌊6 {t}⌋`, an integer in `[0, 5]`. -/
noncomputable def binZ (t : ℝ) : ℤ := ⌊6 * Int.fract t⌋

theorem binZ_nonneg (t : ℝ) : 0 ≤ binZ t :=
  Int.floor_nonneg.2 (by have := Int.fract_nonneg t; positivity)

theorem binZ_lt (t : ℝ) : binZ t < 6 := by
  unfold binZ
  rw [Int.floor_lt]
  have := Int.fract_lt_one t
  push_cast
  linarith

theorem binZ_le (t : ℝ) : (binZ t : ℝ) ≤ 6 * Int.fract t := Int.floor_le _

theorem lt_binZ (t : ℝ) : 6 * Int.fract t < (binZ t : ℝ) + 1 := Int.lt_floor_add_one _

/-- The sixth-bin as an element of `Z/6`. -/
noncomputable def binF (t : ℝ) : Fin 6 :=
  ⟨(binZ t).toNat, by have := binZ_lt t; have := binZ_nonneg t; omega⟩

theorem binF_val (t : ℝ) : ((binF t).val : ℤ) = binZ t := by
  unfold binF
  exact Int.toNat_of_nonneg (binZ_nonneg t)

/-- The ordinary ternary digit `d_{n+1}(z) = ⌊3 {3^n z}⌋`. -/
noncomputable def digit (z : ℝ) (n : ℕ) : ℤ := ⌊3 * Int.fract (3 ^ n * z)⌋

/-- **Core tag lemma.** If `(⌊6{X}⌋ + ⌊6{Y}⌋) mod 6 = w ≤ 4` then `{X+Y}` lies in `[w/6, (w+2)/6)`.
The two bin remainders `α, β ∈ [0,1)` sum to a number in `[0,2)`. -/
theorem fract_add_tag (X Y : ℝ) (w : ℕ) (hw : w ≤ 4) (htag : (binZ X + binZ Y) % 6 = (w : ℤ)) :
    (w : ℝ) / 6 ≤ Int.fract (X + Y) ∧ Int.fract (X + Y) < ((w : ℝ) + 2) / 6 := by
  have hα0 : 0 ≤ 6 * Int.fract X - (binZ X : ℝ) := by linarith [binZ_le X]
  have hα1 : 6 * Int.fract X - (binZ X : ℝ) < 1 := by linarith [lt_binZ X]
  have hβ0 : 0 ≤ 6 * Int.fract Y - (binZ Y : ℝ) := by linarith [binZ_le Y]
  have hβ1 : 6 * Int.fract Y - (binZ Y : ℝ) < 1 := by linarith [lt_binZ Y]
  obtain ⟨k, hk⟩ : ∃ k : ℤ, binZ X + binZ Y = (w : ℤ) + 6 * k :=
    ⟨(binZ X + binZ Y) / 6, by omega⟩
  have hw0 : (0 : ℝ) ≤ w := Nat.cast_nonneg w
  have hw4 : (w : ℝ) ≤ 4 := by exact_mod_cast hw
  have hfr : Int.fract (X + Y)
      = ((w : ℝ) + (6 * Int.fract X - binZ X) + (6 * Int.fract Y - binZ Y)) / 6 := by
    rw [Int.fract_eq_iff]
    refine ⟨?_, ?_, ⌊X⌋ + ⌊Y⌋ + k, ?_⟩
    · linarith
    · linarith
    · have hk' : (binZ X : ℝ) + binZ Y = w + 6 * k := by exact_mod_cast hk
      have e1 := Int.self_sub_floor X
      have e2 := Int.self_sub_floor Y
      push_cast
      linarith
  rw [hfr]
  constructor <;> linarith

/-- The tag `w_n = u_n + v_n ∈ Z/6` of the split `z = s + r` at start `n`. -/
noncomputable def tagF (s r : ℝ) (n : ℕ) : Fin 6 := binF (3 ^ n * s) + binF (3 ^ n * r)

theorem tagF_val (s r : ℝ) (n : ℕ) :
    ((tagF s r n).val : ℤ) = (binZ (3 ^ n * s) + binZ (3 ^ n * r)) % 6 := by
  unfold tagF
  rw [Fin.val_add]
  push_cast
  rw [binF_val, binF_val]

theorem fract_split_tag (s r : ℝ) (n : ℕ) (hw : (tagF s r n).val ≤ 4) :
    ((tagF s r n).val : ℝ) / 6 ≤ Int.fract (3 ^ n * (s + r)) ∧
      Int.fract (3 ^ n * (s + r)) < (((tagF s r n).val : ℝ) + 2) / 6 := by
  have h := tagF_val s r n
  rw [mul_add]
  exact fract_add_tag _ _ _ hw h.symm

/-- **Even bin forces the digit**: tag `2d` at start `n` gives `d_{n+1}(s+r) = d` (so `d ≤ 2`). -/
theorem digit_of_tag (s r : ℝ) (n d : ℕ) (h : (tagF s r n).val = 2 * d) :
    digit (s + r) n = d := by
  have hlt := (tagF s r n).isLt
  have hb := fract_split_tag s r n (by omega)
  rw [h] at hb
  push_cast at hb
  unfold digit
  rw [Int.floor_eq_iff]
  push_cast
  constructor <;> linarith [hb.1, hb.2]

/-- A lower tag `w ∈ {0,1}` puts `{3^n z}` below `1/2`. -/
theorem fract_lt_half_of_tag (s r : ℝ) (n : ℕ) (h : (tagF s r n).val ≤ 1) :
    Int.fract (3 ^ n * (s + r)) < 1 / 2 := by
  have hb := fract_split_tag s r n (by omega)
  have : ((tagF s r n).val : ℝ) ≤ 1 := by exact_mod_cast h
  linarith [hb.2]

/-- An upper tag `w ∈ {3,4}` puts `{3^n z}` at least `1/2`. -/
theorem half_le_fract_of_tag (s r : ℝ) (n : ℕ) (h3 : 3 ≤ (tagF s r n).val)
    (h4 : (tagF s r n).val ≤ 4) : 1 / 2 ≤ Int.fract (3 ^ n * (s + r)) := by
  have hb := fract_split_tag s r n h4
  have : (3 : ℝ) ≤ ((tagF s r n).val : ℝ) := by exact_mod_cast h3
  linarith [hb.1]

/-! ### Packets of starts -/

/-- Bin sequence of a real number at the scale `3^n`. -/
noncomputable def binSeq (x : ℝ) : ℕ → Fin 6 := fun n => binF (3 ^ n * x)

/-- Raw tag count `b_w` of the packet `P` for the split `s + r`. -/
noncomputable def cnt (s r : ℝ) (P : Finset ℕ) (w : Fin 6) : ℕ := (P.filter fun n => tagF s r n = w).card

theorem cnt_eq_tagCount (s r : ℝ) (P : Finset ℕ) (w : Fin 6) :
    cnt s r P w = tagCount P (binSeq s) (binSeq r) w := rfl

theorem sum_cnt (s r : ℝ) (P : Finset ℕ) : ∑ w, cnt s r P w = P.card :=
  sum_tagCount P (binSeq s) (binSeq r)

theorem cnt_eq_diag (s r : ℝ) (P : Finset ℕ) (w : Fin 6) :
    cnt s r P w = diag (tab P (binSeq s) (binSeq r)) w := by
  rw [diag_tab]
  rfl

/-- Digit `d` is forced at every start with tag `2d`. -/
theorem cnt_le_digit (s r : ℝ) (P : Finset ℕ) (d : ℕ) (hd : d ≤ 2) :
    cnt s r P ⟨2 * d, by omega⟩ ≤ (P.filter fun n => digit (s + r) n = d).card := by
  unfold cnt
  refine Finset.card_le_card fun n hn => ?_
  rw [Finset.mem_filter] at hn ⊢
  refine ⟨hn.1, digit_of_tag s r n d ?_⟩
  rw [hn.2]

/-- **Fixed-margin digit count on a packet.** `D(Q) ≤ c` gives at least `B (1 - √(5c))/6`
starts of each ternary digit `0,1,2`. -/
theorem digit_count_ge (s r : ℝ) (P : Finset ℕ) (hP : 0 < P.card) (c : ℝ)
    (hc : score (Qvec (cnt s r P)) ≤ c) (d : ℕ) (hd : d ≤ 2) :
    (1 - √(5 * c)) / 6 * (P.card : ℝ)
      ≤ ((P.filter fun n => digit (s + r) n = d).card : ℝ) := by
  have hB : 0 < ∑ w, cnt s r P w := by rw [sum_cnt]; exact hP
  have h := count_lower (cnt s r P) hB c hc ⟨2 * d, by omega⟩
  rw [sum_cnt] at h
  exact h.trans (Nat.cast_le.2 (cnt_le_digit s r P d hd))

/-- **Arbitrarily late packets, strict integer test `5 Σ b² < B²`**: every ternary digit of
`s + r` recurs.  The packet hypothesis is an explicit assumption on the actual histogram. -/
theorem late_digit (s r : ℝ)
    (hlate : ∀ N : ℕ, ∃ P : Finset ℕ, (∀ n ∈ P, N ≤ n) ∧
      5 * ∑ w, cnt s r P w ^ 2 < P.card ^ 2)
    (d : ℕ) (hd : d ≤ 2) (N : ℕ) : ∃ n, N ≤ n ∧ digit (s + r) n = d := by
  obtain ⟨P, hPN, hP⟩ := hlate N
  have h5 : 5 * ∑ w, cnt s r P w ^ 2 < (∑ w, cnt s r P w) ^ 2 := by rw [sum_cnt]; exact hP
  have hpos := all_bins_of_five (cnt s r P) h5 ⟨2 * d, by omega⟩
  obtain ⟨n, hn⟩ := Finset.card_pos.1 hpos
  rw [Finset.mem_filter] at hn
  exact ⟨n, hPN n hn.1, digit_of_tag s r n d (by rw [hn.2])⟩

/-- **Arbitrarily late packets, strict test `4 Σ b² < B²`**: both half-sides recur
(`{3^n z} < 1/2` and `{3^n z} ≥ 1/2` at arbitrarily late `n`).  Converting these to the outer
digits `0` and `2` is the separate tail/flip bridge and is not claimed here. -/
theorem late_halves (s r : ℝ)
    (hlate : ∀ N : ℕ, ∃ P : Finset ℕ, (∀ n ∈ P, N ≤ n) ∧
      4 * ∑ w, cnt s r P w ^ 2 < P.card ^ 2) (N : ℕ) :
    (∃ n, N ≤ n ∧ Int.fract (3 ^ n * (s + r)) < 1 / 2) ∧
      (∃ n, N ≤ n ∧ 1 / 2 ≤ Int.fract (3 ^ n * (s + r))) := by
  obtain ⟨P, hPN, hP⟩ := hlate N
  have h4 : 4 * ∑ w, cnt s r P w ^ 2 < (∑ w, cnt s r P w) ^ 2 := by rw [sum_cnt]; exact hP
  constructor
  · rcases pair_of_four (cnt s r P) h4 0 1 (by decide) with h | h
    · obtain ⟨n, hn⟩ := Finset.card_pos.1 h
      rw [Finset.mem_filter] at hn
      exact ⟨n, hPN n hn.1, fract_lt_half_of_tag s r n (by rw [hn.2]; decide)⟩
    · obtain ⟨n, hn⟩ := Finset.card_pos.1 h
      rw [Finset.mem_filter] at hn
      exact ⟨n, hPN n hn.1, fract_lt_half_of_tag s r n (by rw [hn.2]; decide)⟩
  · rcases pair_of_four (cnt s r P) h4 3 4 (by decide) with h | h
    · obtain ⟨n, hn⟩ := Finset.card_pos.1 h
      rw [Finset.mem_filter] at hn
      exact ⟨n, hPN n hn.1, half_le_fract_of_tag s r n (by rw [hn.2]; decide)
        (by rw [hn.2]; decide)⟩
    · obtain ⟨n, hn⟩ := Finset.card_pos.1 h
      rw [Finset.mem_filter] at hn
      exact ⟨n, hPN n hn.1, half_le_fract_of_tag s r n (by rw [hn.2]; decide)
        (by rw [hn.2]; decide)⟩

/-- **Macroscopic windows and positive upper frequency.**  If arbitrarily late packets
`P ⊆ [0, X)` have `|P| ≥ δ X` and fixed score `≤ c ≤ 1/5`, then each digit has
`#{n < Y : d_{n+1} = d} ≥ δ (1 - √(5c))/6 · Y` for arbitrarily large `Y`. -/
theorem upper_frequency (s r : ℝ) (δ c : ℝ) (hc : c ≤ 1 / 5)
    (hmain : ∀ N : ℕ, ∃ (P : Finset ℕ) (X : ℕ), N ≤ X ∧ (∀ n ∈ P, n < X) ∧
      0 < P.card ∧ δ * X ≤ P.card ∧ score (Qvec (cnt s r P)) ≤ c)
    (d : ℕ) (hd : d ≤ 2) (N : ℕ) :
    ∃ Y : ℕ, N ≤ Y ∧ δ * ((1 - √(5 * c)) / 6) * Y
      ≤ (((Finset.range Y).filter fun n => digit (s + r) n = d).card : ℝ) := by
  obtain ⟨P, X, hNX, hsub, hpos, hδ, hscore⟩ := hmain N
  refine ⟨X, hNX, ?_⟩
  have hcount := digit_count_ge s r P hpos c hscore d hd
  have hsq : √(5 * c) ≤ 1 := Real.sqrt_le_one.2 (by linarith)
  have hcoef : 0 ≤ (1 - √(5 * c)) / 6 := by linarith
  have hsubset : (P.filter fun n => digit (s + r) n = d)
      ⊆ (Finset.range X).filter fun n => digit (s + r) n = d := by
    intro n hn
    rw [Finset.mem_filter] at hn ⊢
    exact ⟨Finset.mem_range.2 (hsub n hn.1), hn.2⟩
  have hcard : (((P.filter fun n => digit (s + r) n = d).card : ℕ) : ℝ)
      ≤ (((Finset.range X).filter fun n => digit (s + r) n = d).card : ℝ) :=
    Nat.cast_le.2 (Finset.card_le_card hsubset)
  have hstep : (1 - √(5 * c)) / 6 * (δ * X) ≤ (1 - √(5 * c)) / 6 * (P.card : ℝ) :=
    mul_le_mul_of_nonneg_left hδ hcoef
  nlinarith

/-! ### The nine-slot pool -/

/-- The nine slot indices `j ∈ {0,1,2,5,6,7,10,11,12}`. -/
def slots : Finset ℕ := {0, 1, 2, 5, 6, 7, 10, 11, 12}

/-- The pool of distinct starts `n = M + a + jL`, `0 ≤ a < A`, `j ∈ slots`. -/
def pool (M L A : ℕ) : Finset ℕ := ((Finset.range A) ×ˢ slots).image fun p => M + p.1 + p.2 * L

theorem slots_card : slots.card = 9 := by decide

theorem pool_card (M L A : ℕ) (hA : A ≤ L) : (pool M L A).card = 9 * A := by
  by_cases hA0 : A = 0
  · subst hA0
    simp [pool]
  · have hL : 0 < L := lt_of_lt_of_le (Nat.pos_of_ne_zero hA0) hA
    unfold pool
    rw [Finset.card_image_of_injOn, Finset.card_product, Finset.card_range, slots_card]
    · ring
    · intro p hp q hq hpq
      simp only [Finset.coe_product, Set.mem_prod, Finset.mem_coe, Finset.mem_range] at hp hq
      simp only at hpq
      have h1 : p.1 + p.2 * L = q.1 + q.2 * L := by omega
      have hd1 : (p.1 + p.2 * L) / L = p.2 := by
        rw [Nat.add_mul_div_right _ _ hL, Nat.div_eq_of_lt (lt_of_lt_of_le hp.1 hA)]
        simp
      have hd2 : (q.1 + q.2 * L) / L = q.2 := by
        rw [Nat.add_mul_div_right _ _ hL, Nat.div_eq_of_lt (lt_of_lt_of_le hq.1 hA)]
        simp
      have hj : p.2 = q.2 := by rw [← hd1, ← hd2, h1]
      have ha : p.1 = q.1 := by
        rw [hj] at h1
        omega
      exact Prod.ext ha hj

theorem pool_bounds (M L A : ℕ) (hA : A ≤ L) (n : ℕ) (hn : n ∈ pool M L A) :
    M ≤ n ∧ n < M + 13 * L := by
  unfold pool at hn
  rw [Finset.mem_image] at hn
  obtain ⟨⟨a, j⟩, hp, rfl⟩ := hn
  simp only [Finset.mem_product, Finset.mem_range, slots, Finset.mem_insert,
    Finset.mem_singleton] at hp
  have hj : j ≤ 12 := by omega
  have hjL : j * L ≤ 12 * L := Nat.mul_le_mul_right L hj
  constructor
  · omega
  · simp only
    omega

/-- The ternary pool for the index `k`: `M = 5^k`, `L = 4M/25`, `A = L/2 - 2`. -/
def poolK (k : ℕ) : Finset ℕ := pool (5 ^ k) (4 * 5 ^ k / 25) (4 * 5 ^ k / 25 / 2 - 2)

theorem poolK_facts (k : ℕ) (hk : 3 ≤ k) :
    ∃ e : ℕ, 5 ≤ e ∧ 5 ^ k = 25 * e ∧ (poolK k).card = 9 * (2 * e - 2) ∧
      (∀ n ∈ poolK k, 5 ^ k ≤ n ∧ n < 77 * e) ∧ 77 * e ≤ 6 * (poolK k).card := by
  have hk2 : 5 ^ k = 5 ^ (k - 2) * 25 := by
    rw [show k = (k - 2) + 2 by omega, pow_add]
    simp
  have he : 5 ≤ 5 ^ (k - 2) := by
    calc 5 = 5 ^ 1 := by norm_num
      _ ≤ 5 ^ (k - 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
  set e := 5 ^ (k - 2) with hedef
  have hL : 4 * 5 ^ k / 25 = 4 * e := by omega
  have hdef : poolK k = pool (5 ^ k) (4 * e) (2 * e - 2) := by
    unfold poolK
    rw [hL]
    congr 1
    omega
  have hAL : 2 * e - 2 ≤ 4 * e := by omega
  refine ⟨e, he, by omega, ?_, ?_, ?_⟩
  · rw [hdef, pool_card _ _ _ hAL]
  · intro n hn
    rw [hdef] at hn
    have := pool_bounds _ _ _ hAL n hn
    omega
  · rw [hdef, pool_card _ _ _ hAL]
    omega

/-- **The nine-slot pool is macroscopic and late.** -/
theorem poolK_macroscopic (k : ℕ) (hk : 3 ≤ k) :
    0 < (poolK k).card ∧ (∀ n ∈ poolK k, 5 ^ k ≤ n) ∧
      ∃ X : ℕ, k ≤ X ∧ (∀ n ∈ poolK k, n < X) ∧ (1 / 6 : ℝ) * X ≤ (poolK k).card := by
  obtain ⟨e, he5, hk5, hcard, hbd, hdense⟩ := poolK_facts k hk
  refine ⟨by rw [hcard]; omega, fun n hn => (hbd n hn).1, 77 * e, ?_, fun n hn => (hbd n hn).2, ?_⟩
  · have : k < 5 ^ k := Nat.lt_pow_self (by norm_num)
    omega
  · have : ((77 * e : ℕ) : ℝ) ≤ 6 * ((poolK k).card : ℝ) := by exact_mod_cast hdense
    push_cast at this ⊢
    linarith

/-- **Pool density consequence.**  If at arbitrarily large `k` the histogram of the nine-slot
pool has `D(Q) ≤ c ≤ 1/5`, every ternary digit of `s + r` has upper frequency at least
`(1/6)(1 - √(5c))/6`. -/
theorem pool_upper_frequency (s r c : ℝ) (hc : c ≤ 1 / 5)
    (hpool : ∀ K : ℕ, ∃ k, K ≤ k ∧ 3 ≤ k ∧ score (Qvec (cnt s r (poolK k))) ≤ c)
    (d : ℕ) (hd : d ≤ 2) (N : ℕ) :
    ∃ Y : ℕ, N ≤ Y ∧ (1 / 6 : ℝ) * ((1 - √(5 * c)) / 6) * Y
      ≤ (((Finset.range Y).filter fun n => digit (s + r) n = d).card : ℝ) := by
  refine upper_frequency s r (1 / 6) c hc ?_ d hd N
  intro N'
  obtain ⟨k, hk, hk3, hsc⟩ := hpool N'
  obtain ⟨hpos, -, X, hkX, hsub, hdens⟩ := poolK_macroscopic k hk3
  exact ⟨poolK k, X, hk.trans hkX, hsub, hpos, hdens, hsc⟩

/-- **Strict integer test on the pool**: arbitrarily large `k` with `5 Σ b² < B²` on the pool
makes every ternary digit recur. -/
theorem pool_late_digit (s r : ℝ)
    (hpool : ∀ K : ℕ, ∃ k, K ≤ k ∧ 3 ≤ k ∧ 5 * ∑ w, cnt s r (poolK k) w ^ 2 < (poolK k).card ^ 2)
    (d : ℕ) (hd : d ≤ 2) (N : ℕ) : ∃ n, N ≤ n ∧ digit (s + r) n = d := by
  refine late_digit s r (fun N' => ?_) d hd N
  obtain ⟨k, hk, hk3, hlt⟩ := hpool N'
  obtain ⟨-, hlate, -⟩ := poolK_macroscopic k hk3
  refine ⟨poolK k, fun n hn => ?_, hlt⟩
  have : N' < 5 ^ k := lt_of_le_of_lt hk (Nat.lt_pow_self (by norm_num))
  exact (hlate n hn).trans' this.le

/-! ### Actual values versus conditional hypotheses -/

/-- **From a conditional (deletion) hypothesis to an actual digit.**  Take the table of the
true split `s + r` on the packet `P` and a second table with the *same starts and the same row
bins* but a different column bin sequence `g'` (the deleted or restored coordinate).  If the
deleted vector has score `≤ ε`, the conditional frequencies differ by at most `η` in squared
distance, and `(√η + √ε)² < 1/5`, then every digit of the true `s + r` occurs at a start in `P`.
The hypotheses `hq'`, `hp` are about the second table only; they are not derived here. -/
theorem digit_of_conditional (s r : ℝ) (P : Finset ℕ) (g' : ℕ → Fin 6) (ε η : ℝ)
    (hN : ∀ v, 0 < colSum (tab P (binSeq s) (binSeq r)) v)
    (hq' : score (qv (tab P (binSeq s) g')) ≤ ε)
    (hp : ∑ u, ∑ v, (cond (tab P (binSeq s) (binSeq r)) u v
      - cond (tab P (binSeq s) g') u v) ^ 2 ≤ η)
    (hlt : (√η + √ε) ^ 2 < 1 / 5) (d : ℕ) (hd : d ≤ 2) :
    ∃ n ∈ P, digit (s + r) n = d := by
  have h := diag_pos_of_conditional _ _ ε η hN hq' hp hlt ⟨2 * d, by omega⟩
  rw [← cnt_eq_diag] at h
  obtain ⟨n, hn⟩ := Finset.card_pos.1 h
  rw [Finset.mem_filter] at hn
  exact ⟨n, hn.1, digit_of_tag s r n d (by rw [hn.2])⟩

/-- Counting form: with every column sum at least `m`, digit `d` occurs at least
`m (1 - √(5 (√η+√ε)²))` times on `P`. -/
theorem digit_count_of_conditional (s r : ℝ) (P : Finset ℕ) (g' : ℕ → Fin 6) (ε η m : ℝ)
    (hm0 : 0 ≤ m) (hm : ∀ v, m ≤ (colSum (tab P (binSeq s) (binSeq r)) v : ℝ))
    (hN : ∀ v, 0 < colSum (tab P (binSeq s) (binSeq r)) v)
    (hq' : score (qv (tab P (binSeq s) g')) ≤ ε)
    (hp : ∑ u, ∑ v, (cond (tab P (binSeq s) (binSeq r)) u v
      - cond (tab P (binSeq s) g') u v) ^ 2 ≤ η) (d : ℕ) (hd : d ≤ 2) :
    m * (1 - √(5 * (√η + √ε) ^ 2))
      ≤ ((P.filter fun n => digit (s + r) n = d).card : ℝ) := by
  have h := diag_margin_of_conditional _ _ ε η m hm0 hm hN hq' hp ⟨2 * d, by omega⟩
  rw [← cnt_eq_diag] at h
  exact h.trans (Nat.cast_le.2 (cnt_le_digit s r P d hd))

end NormalityChecker.Phase77Score
