module

public import NormalityChecker.Phase103FlagCore

/-! A common translation for the dyadic labels of one half-open arc.
Real lifts describe the closed support, including the extra δ on each side.
Taking the fractional part projects each lift to the circle. -/

@[expose] public section
noncomputable section
namespace NormalityChecker.Phase103

def gridCenter {l : ℕ} (θ : ℝ) (x : Grid l) : ℝ := θ + x.val * radius l

def gridSupport {l : ℕ} (θ δ : ℝ) (x : Grid l) : Set ℝ :=
  Set.Icc (gridCenter θ x - radius l - δ) (gridCenter θ x + radius l + δ)

def arcHit (v z : ℝ) : Prop := Int.fract z ∈ Set.Ico 0 v

private theorem arc_interval {a b v : ℝ} (hv : 0 < v) (hv' : v < 1)
    (ha : a < 1) (hb : 0 < b) (hab : a ≤ b) :
    ((∃ z ∈ Set.Icc a b, arcHit v z) ↔ a < v ∨ 1 ≤ b) ∧
    ((∀ z ∈ Set.Icc a b, arcHit v z) ↔ 0 ≤ a ∧ b < v) := by
  have proj (z : ℝ) (hz : 0 ≤ z) (hz' : z < 1) : arcHit v z ↔ z < v := by
    simp [arcHit, Int.fract_eq_self.mpr ⟨hz, hz'⟩, hz]
  constructor
  · constructor
    · rintro ⟨z, ⟨h, h'⟩, hz⟩
      by_cases h₁ : 1 ≤ b
      · exact Or.inr h₁
      left
      by_contra! h₂
      exact (h₂.trans h).not_gt ((proj z (by linarith) (by linarith)).mp hz)
    · rintro (h | h)
      · refine ⟨max a 0, ⟨le_max_left .., max_le hab hb.le⟩, ?_⟩
        exact (proj _ (le_max_right ..) (max_lt ha zero_lt_one)).mpr (max_lt h hv)
      · exact ⟨1, ⟨ha.le, h⟩, by simp [arcHit, hv]⟩
  · constructor
    · intro H
      constructor
      · by_contra! h
        let t := max (a + 1) v
        have ht : t < 1 := max_lt (by linarith) hv'
        have ht' : v ≤ t := le_max_right ..
        have ht'' : a + 1 ≤ t := le_max_left ..
        have hit := H (t - 1) ⟨by linarith, by linarith⟩
        unfold arcHit at hit
        rw [Int.fract_sub_one] at hit
        exact ht'.not_gt ((proj t (hv.le.trans ht') ht).mp hit)
      · by_contra! h
        have hit := H (max a v) ⟨le_max_left .., max_le hab h⟩
        exact (le_max_right a v).not_gt
          ((proj _ (hv.le.trans (le_max_right ..)) (max_lt ha hv')).mp hit)
    · rintro ⟨h, h'⟩ z ⟨hz, hz'⟩
      exact (proj z (h.trans hz) (hz'.trans_lt (h'.trans hv'))).mpr (hz'.trans_lt h')

private theorem grid_slack {N : ℕ} (hN : 3 ≤ N) :
    4 * (1 / (N : ℝ)^12) < radius (terminal N) := by
  have hn : 1 < N ^ 10 := one_lt_pow₀ (by omega) (by decide)
  have hp : 0 < terminal N := Nat.clog_pos (by decide) hn
  have h : 2 ^ terminal N < 2 * N ^ 10 := by
    calc
      _ = 2 * 2 ^ (terminal N).pred := by rw [← pow_succ']; exact congrArg (2 ^ ·) (Nat.succ_pred_eq_of_pos hp).symm
      _ < _ := Nat.mul_lt_mul_of_pos_left (Nat.pow_pred_clog_lt_self 2 hn) (by decide)
  have h' : (2 : ℝ) ^ terminal N < 2 * (N : ℝ) ^ 10 := by exact_mod_cast h
  have hsq : (8 : ℝ) < (N : ℝ)^2 := by
    have : (3 : ℝ) ≤ N := by exact_mod_cast hN
    nlinarith
  unfold radius
  rw [← mul_div_assoc, div_lt_div_iff₀ (by positivity) (by positivity), show 12 = 2 + 10 by rfl,
    pow_add]
  linarith [mul_lt_mul_of_pos_right hsq (show 0 < (N : ℝ)^10 by positivity)]

private theorem quarter_shift (v r δ : ℝ) (hd : 0 < δ) (h : 4 * δ < r) :
    ∃ θ : ℝ, δ < θ ∧ θ < r - δ ∧ ∀ k : ℤ, δ < |v - (θ + k * r)| := by
  by_cases H : ∀ k : ℤ, δ < |v - (r / 4 + k * r)|
  · exact ⟨r / 4, by linarith, by linarith, H⟩
  push Not at H
  obtain ⟨j, hj⟩ := H
  obtain ⟨h₁, h₂⟩ := abs_le.mp hj
  refine ⟨3 * r / 4, by linarith, by linarith, fun k => ?_⟩
  by_contra! hk
  obtain ⟨h₃, h₄⟩ := abs_le.mp hk
  have hr : 0 < r := by linarith
  rcases le_or_gt j k with h' | h'
  · linarith [mul_le_mul_of_nonneg_right (Int.cast_le.mpr h' : (j : ℝ) ≤ k) hr.le]
  · have h'' : (k : ℝ) + 1 ≤ j := by exact_mod_cast (show k + 1 ≤ j by omega)
    linarith [mul_le_mul_of_nonneg_right h'' hr.le]

/-- Separation at a single level suffices for all three labels. -/
theorem grid_labels {l : ℕ} {v θ δ : ℝ} (hv : 0 < v) (hv' : v < 1)
    (hd : 0 < δ) (ht : δ < θ) (ht' : θ < radius l - δ)
    (sep : ∀ j : ℕ, δ < |v - (θ + j * radius l)|) (x : Grid l) :
    (possible (cut v θ l) x ↔ ∃ z ∈ gridSupport θ δ x, arcHit v z) ∧
    (certain (cut v θ l) x ↔ ∀ z ∈ gridSupport θ δ x, arcHit v z) ∧
    (active (cut v θ l) x ↔ (∃ z ∈ gridSupport θ δ x, arcHit v z) ∧
      ∃ z ∈ gridSupport θ δ x, ¬ arcHit v z) := by
  have hr : 0 < radius l := by unfold radius; positivity
  have cmp (j : ℕ) : j < cut v θ l ↔ θ + j * radius l < v := by
    rw [cut, Nat.lt_ceil, radius, ← mul_div_assoc, mul_one, add_comm, ← lt_sub_iff_add_lt,
      div_lt_iff₀ (by positivity)]
  have side (j : ℕ) : θ + j * radius l + δ < v ∨ v < θ + j * radius l - δ := by
    rcases lt_abs.mp (sep j) with h | h
    · left; linarith
    · right; linarith
  let a := gridCenter θ x - radius l - δ
  let b := gridCenter θ x + radius l + δ
  have unit : ((2^l : ℕ) : ℝ) * radius l = 1 := by
    push_cast
    unfold radius
    field_simp
  have hx : x.val + 1 ≤ 2^l := x.isLt
  have upper : ((x.val : ℝ) + 1) * radius l ≤ 1 := by
    exact (mul_le_mul_of_nonneg_right (by exact_mod_cast hx) hr.le).trans_eq unit
  have low : 0 ≤ (x.val : ℝ) * radius l := by positivity
  have interval := arc_interval (a := a) (b := b) hv hv'
    (by unfold a gridCenter; linarith) (by unfold b gridCenter; linarith)
    (by unfold a b gridCenter; linarith)
  have left_zero : 0 ≤ a ↔ 0 < x.val := by
    unfold a gridCenter
    by_cases h : x.val = 0
    · simp [h]; linarith
    have h' : (1 : ℝ) ≤ x.val := by exact_mod_cast (show 1 ≤ x.val by omega)
    exact iff_of_true (by linarith [mul_le_mul_of_nonneg_right h' hr.le]) (by omega)
  have right_one : 1 ≤ b ↔ x.val + 1 = 2^l := by
    unfold b gridCenter
    by_cases h : x.val + 1 = 2^l
    · rw [← h] at unit
      push_cast at unit
      exact iff_of_true (by linarith) h
    have h' : (x.val : ℝ) + 2 ≤ ((2^l : ℕ) : ℝ) := by
      exact_mod_cast (show x.val + 2 ≤ 2^l by omega)
    exact iff_of_false (by linarith [mul_le_mul_of_nonneg_right h' hr.le]) h
  have left_v : a < v ↔ x.val ≤ cut v θ l := by
    unfold a gridCenter
    cases x.val with
    | zero => simp; linarith
    | succ j =>
      rw [Nat.succ_le_iff, cmp]
      push_cast
      rcases side j with h | h
      · exact iff_of_true (by linarith) (by linarith)
      · exact iff_of_false (by linarith) (by linarith)
  have right_v : b < v ↔ x.val + 1 < cut v θ l := by
    unfold b gridCenter
    rw [cmp]
    have h := side (x.val + 1)
    push_cast at h ⊢
    rcases h with h | h
    · exact iff_of_true (by linarith) (by linarith)
    · exact iff_of_false (by linarith) (by linarith)
  rw [left_zero, right_one, left_v, right_v] at interval
  refine ⟨interval.1.symm, interval.2.symm, ?_⟩
  rw [active, show possible (cut v θ l) x ↔ _ from interval.1.symm,
    show certain (cut v θ l) x ↔ _ from interval.2.symm]
  simp only [not_forall, exists_prop, gridSupport, a, b]

/-- One translation works simultaneously for every level through the terminal
grid, in particular for all levels starting at five. The padding is N⁻¹².
The statement concerns membership of individual supports only. -/
theorem exists_grid_translation {N : ℕ} (hN : 3 ≤ N) {v : ℝ} (hv : 0 < v) (hv' : v < 1) :
    let δ := 1 / (N : ℝ)^12
    let lf := terminal N
    ∃ θ : ℝ, δ < θ ∧ θ < radius lf - δ ∧
      (∀ k : ℤ, δ < |v - (θ + k * radius lf)|) ∧
      ∀ l ≤ lf, ∀ x : Grid l,
        (possible (cut v θ l) x ↔ ∃ z ∈ gridSupport θ δ x, arcHit v z) ∧
        (certain (cut v θ l) x ↔ ∀ z ∈ gridSupport θ δ x, arcHit v z) ∧
        (active (cut v θ l) x ↔ (∃ z ∈ gridSupport θ δ x, arcHit v z) ∧
          ∃ z ∈ gridSupport θ δ x, ¬ arcHit v z) := by
  intro δ lf
  have hd : 0 < δ := by unfold δ; positivity
  obtain ⟨θ, ht, ht', sep⟩ := quarter_shift v (radius lf) δ hd (grid_slack hN)
  refine ⟨θ, ht, ht', sep, fun l hl => grid_labels hv hv' hd ht ?_ ?_⟩
  · have h : radius lf ≤ radius l := by
      unfold radius
      exact one_div_le_one_div_of_le (by positivity) (pow_le_pow_right₀ (by norm_num) hl)
    linarith
  · intro j
    have h := sep ((j : ℤ) * 2 ^ (lf - l))
    have eq : (2 : ℝ) ^ (lf - l) * radius lf = radius l := by
      unfold radius
      rw [show (2 : ℝ) ^ lf = 2 ^ (lf - l) * 2 ^ l by
        rw [← pow_add, Nat.sub_add_cancel hl]]
      field_simp
    push_cast at h
    rw [mul_assoc, eq] at h
    exact h

end NormalityChecker.Phase103
end
