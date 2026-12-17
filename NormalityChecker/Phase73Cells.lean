module

public import NormalityChecker.Phase73Graph

/-!
# Rational cosine enclosures for ternary cells

Use half-turns as the angular unit. The interval [s/3^k,(s+1)/3^k]
lies in a single monotonicity branch of the cubic at every descent.
An envelope is a finite witness with k rational inversion steps.
-/

@[expose] public section

open Real NormalityChecker.Phase70Cosine

namespace NormalityChecker.Phase73Transfer

def cubic (c : ℚ) : ℚ := 4 * c ^ 3 - 3 * c

theorem cubic_cast (c : ℚ) : (cubic c : ℝ) = T c := by
  unfold cubic T
  push_cast
  rfl

theorem cubic_increasing {x y : ℝ} (hlt : x < y)
    (h : 1/2 ≤ x ∨ y ≤ -(1/2)) : T x < T y := by
  have hxy : 1/4 ≤ x*y := by
    rcases h with h|h
    · nlinarith
    · nlinarith
  have hpos : 0 < 4 * (y-x)^2 + 12*x*y - 3 := by nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr hlt.ne')]
  unfold T
  nlinarith only [mul_pos (sub_pos.mpr hlt) hpos]

theorem cubic_decreasing {x y : ℝ} (hlt : x < y)
    (hl : -(1/2) ≤ x) (hu : y ≤ 1/2) : T y < T x := by
  have hx : x^2 ≤ 1/4 := by nlinarith
  have hy : y^2 ≤ 1/4 := by nlinarith
  have hpos : 0 < 3 - 6 * (x^2 + y^2) + 2 * (y-x)^2 := by
    nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr hlt.ne')]
  unfold T
  nlinarith only [mul_pos (sub_pos.mpr hlt) hpos]

theorem pull_outer {l u a b : ℚ} {x : ℝ}
    (hx : (a : ℝ) ≤ T x ∧ T x ≤ (b : ℝ))
    (hr : (1/2 ≤ x ∧ 1/2 ≤ l ∧ 1/2 ≤ u) ∨
      (x ≤ -(1/2) ∧ l ≤ -(1/2) ∧ u ≤ -(1/2)))
    (hl : cubic l ≤ a) (hu : b ≤ cubic u) : (l : ℝ) ≤ x ∧ x ≤ (u : ℝ) := by
  have hl' := (Rat.cast_le (K := ℝ)).mpr hl
  have hu' := (Rat.cast_le (K := ℝ)).mpr hu
  rw [cubic_cast] at hl' hu'
  constructor
  · by_contra! he
    apply (cubic_increasing he ?_).not_ge (hl'.trans hx.1)
    rcases hr with hr|hr
    · exact Or.inl hr.1
    · right
      simpa using (Rat.cast_le (K := ℝ)).mpr hr.2.1
  · by_contra! he
    apply (cubic_increasing he ?_).not_ge (hx.2.trans hu')
    rcases hr with hr|hr
    · left
      simpa using (Rat.cast_le (K := ℝ)).mpr hr.2.2
    · exact Or.inr hr.1

theorem pull_middle {l u a b : ℚ} {x : ℝ}
    (hx : (a : ℝ) ≤ T x ∧ T x ≤ (b : ℝ))
    (hr : -(1/2) ≤ x ∧ x ≤ 1/2) (hl : -(1/2) ≤ l) (hu : u ≤ 1/2) (hlu : l ≤ u)
    (hl' : b ≤ cubic l) (hu' : cubic u ≤ a) : (l : ℝ) ≤ x ∧ x ≤ (u : ℝ) := by
  have h₁ := (Rat.cast_le (K := ℝ)).mpr hl'
  have h₂ := (Rat.cast_le (K := ℝ)).mpr hu'
  rw [cubic_cast] at h₁ h₂
  constructor
  · by_contra! he
    have hle : (l : ℝ) ≤ 1/2 := by
      have : (u : ℝ) ≤ 1/2 := by simpa using (Rat.cast_le (K := ℝ)).mpr hu
      exact (Rat.cast_le.mpr hlu).trans this
    exact (cubic_decreasing he hr.1 hle).not_ge (hx.2.trans h₁)
  · by_contra! he
    have hle : -(1/2) ≤ (u : ℝ) := by
      have : -(1/2) ≤ (l : ℝ) := by simpa using (Rat.cast_le (K := ℝ)).mpr hl
      exact this.trans (Rat.cast_le.mpr hlu)
    exact (cubic_decreasing he hle hr.2).not_ge (h₂.trans hx.1)

/-- Multiply the half-turn coordinate by three, folding back to [0,1].
A proof supplies rational child endpoints a,b and one branch at each step. -/
def Envelope : ℕ → ℤ → ℚ → ℚ → Prop
  | 0, _, l, u => l = -1 ∧ u = 1
  | k+1, s, l, u =>
    let m : ℤ := 3 ^ k
    l ≤ u ∧ ∃ a b : ℚ,
      (0 ≤ s ∧ s+1 ≤ m ∧ 1/2 ≤ l ∧ cubic l ≤ a ∧ b ≤ cubic u ∧
        Envelope k s a b) ∨
      (m ≤ s ∧ s+1 ≤ 2*m ∧ -(1/2) ≤ l ∧ u ≤ 1/2 ∧ b ≤ cubic l ∧ cubic u ≤ a ∧
        Envelope k (2*m-s-1) a b) ∨
      (2*m ≤ s ∧ s+1 ≤ 3*m ∧ u ≤ -(1/2) ∧ cubic l ≤ a ∧ b ≤ cubic u ∧
        Envelope k (s-2*m) a b)

theorem cos_thirds (x y : ℝ) (h₀ : 0 ≤ x) (h₁ : y ≤ 1) (h : x ≤ y) :
    cos (π*y) ≤ cos (π*x) := by
  apply cos_le_cos_of_nonneg_of_le_pi (by positivity)
  · exact mul_le_of_le_one_right pi_pos.le h₁
  · exact mul_le_mul_of_nonneg_left h pi_pos.le

theorem envelope_sound (k : ℕ) (s : ℤ) (l u : ℚ) (h : Envelope k s l u)
    (t : ℝ) (ht₀ : (s : ℝ) ≤ 3^k*t) (ht₁ : 3^k*t ≤ (s : ℝ)+1) :
    (l : ℝ) ≤ cos (π*t) ∧ cos (π*t) ≤ (u : ℝ) := by
  induction k generalizing s l u t with
  | zero =>
    obtain ⟨rfl,rfl⟩ := h
    push_cast
    exact ⟨neg_one_le_cos _, cos_le_one _⟩
  | succ k ih =>
    rw [Envelope] at h
    obtain ⟨hlu, a, b, hc⟩ := h
    have hm : 0 < (3:ℝ)^k := by positivity
    have h₁ : cos (π*(1/3)) = 1/2 := by rw [show π*(1/3) = π/3 by ring, cos_pi_div_three]
    have h₂ : cos (π*(2/3)) = -(1/2) := by
      rw [show π*(2/3) = π - π/3 by ring, cos_pi_sub, cos_pi_div_three]
    rw [pow_succ] at ht₀ ht₁
    rcases hc with ⟨hs,hs',hl,ha,hb,hc⟩ | ⟨hs,hs',hl,hu,ha,hb,hc⟩ | ⟨hs,hs',hu,ha,hb,hc⟩
    · have hs₀ : (0 : ℝ) ≤ s := by exact_mod_cast hs
      have hs₁ : (s : ℝ)+1 ≤ 3^k := by exact_mod_cast hs'
      have ht : 0 ≤ t := nonneg_of_mul_nonneg_right (hs₀.trans ht₀) (by positivity)
      have ht' : t ≤ 1/3 := le_of_mul_le_mul_left (by linarith) hm
      have he := ih s a b hc (3*t) (by linarith) (by linarith)
      rw [show π*(3*t) = 3*(π*t) by ring, cos_three_mul] at he
      refine pull_outer he (Or.inl ⟨?_, hl, hl.trans hlu⟩) ha hb
      rw [← h₁]
      exact cos_thirds _ _ ht (by norm_num) ht'
    · have hs₀ : (3 : ℝ)^k ≤ s := by exact_mod_cast hs
      have hs₁ : (s : ℝ)+1 ≤ 2*3^k := by exact_mod_cast hs'
      have ht : 1/3 ≤ t := le_of_mul_le_mul_left (by linarith) hm
      have ht' : t ≤ 2/3 := le_of_mul_le_mul_left (by linarith) hm
      have he := ih _ a b hc (2-3*t) (by push_cast; linarith) (by push_cast; linarith)
      rw [show π*(2-3*t) = 2*π - 3*(π*t) by ring, cos_two_pi_sub, cos_three_mul] at he
      refine pull_middle he ⟨?_, ?_⟩ hl hu hlu ha hb
      · rw [← h₂]
        exact cos_thirds _ _ (by linarith) (by norm_num) ht'
      · rw [← h₁]
        exact cos_thirds _ _ (by norm_num) (by linarith) ht
    · have hs₀ : 2*(3 : ℝ)^k ≤ s := by exact_mod_cast hs
      have hs₁ : (s : ℝ)+1 ≤ 3*3^k := by exact_mod_cast hs'
      have ht : 2/3 ≤ t := le_of_mul_le_mul_left (by linarith) hm
      have ht' : t ≤ 1 := le_of_mul_le_mul_left (by linarith) hm
      have he := ih _ a b hc (3*t-2) (by push_cast; linarith) (by push_cast; linarith)
      rw [show π*(3*t-2) = 3*(π*t) - 2*π by ring, cos_sub_two_pi, cos_three_mul] at he
      refine pull_outer he (Or.inr ⟨?_, hlu.trans hu, hu⟩) ha hb
      rw [← h₂]
      exact cos_thirds _ _ (by norm_num) ht' ht

end NormalityChecker.Phase73Transfer
