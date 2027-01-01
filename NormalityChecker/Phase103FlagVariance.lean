module

public import NormalityChecker.Phase102Partners

/-! A finite second-moment estimate for success events on a common probability space.
The reference count is the nominal mass `B.card * a`, so only a lower bound for
the first moment and an upper bound for the second moment are needed. -/

@[expose] public section
set_option autoImplicit false

open Finset MeasureTheory NormalityChecker.Phase102Partners

namespace NormalityChecker.Phase103

/-- Integrate the pointwise inequality
`t² 𝟙{S = 0} + 2tS ≤ S² + t²` for the number `S` of successes. -/
private lemma failure_moment_le {Ω : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) [IsProbabilityMeasure μ] (B : Finset ℕ)
    (E : ℕ → Set Ω) (hE : ∀ b ∈ B, MeasurableSet (E b)) (t : ℝ) :
    t ^ 2 * μ.real {x | ∀ b ∈ B, x ∉ E b} + 2 * t * (∑ b ∈ B, μ.real (E b)) ≤
      (∑ p ∈ B ×ˢ B, μ.real (E p.1 ∩ E p.2)) + t ^ 2 := by
  classical
  let F := {x | ∀ b ∈ B, x ∉ E b}
  have hF : MeasurableSet F := by
    simp only [F, Set.ofPred_forall]
    exact MeasurableSet.iInter fun b => MeasurableSet.iInter fun hb => (hE b hb).compl
  let I (A : Set Ω) := A.indicator (1 : Ω → ℝ)
  have hi (A : Set Ω) (hA : MeasurableSet A) : Integrable (I A) μ :=
    (integrable_const (1 : ℝ)).indicator hA
  have hi₁ (b : ℕ) (hb : b ∈ B) := hi _ (hE b hb)
  have hi₂ (p : ℕ × ℕ) (hp : p ∈ B ×ˢ B) :=
    hi _ ((hE p.1 (mem_product.mp hp).1).inter (hE p.2 (mem_product.mp hp).2))
  have hpt : (fun x => t ^ 2 * I F x + 2 * t * (∑ b ∈ B, I (E b) x)) ≤
      fun x => (∑ p ∈ B ×ˢ B, I (E p.1 ∩ E p.2) x) + t ^ 2 := by
    intro x
    have hsq : (∑ p ∈ B ×ˢ B, I (E p.1 ∩ E p.2) x) = (∑ b ∈ B, I (E b) x) ^ 2 := by
      rw [sq, sum_mul_sum, ← sum_product']
      refine sum_congr rfl fun p _ => ?_
      by_cases hb : x ∈ E p.1 <;> by_cases hc : x ∈ E p.2 <;>
        simp [I, hb, hc]
    dsimp only
    rw [hsq]
    by_cases hx : x ∈ F
    · have hz : (∑ b ∈ B, I (E b) x) = 0 :=
        sum_eq_zero fun b hb => Set.indicator_of_notMem (hx b hb) _
      rw [hz]
      simp [I, hx]
    · have hz : I F x = 0 := Set.indicator_of_notMem hx _
      rw [hz]
      linarith only [sq_nonneg ((∑ b ∈ B, I (E b) x) - t)]
  have hs := (integrable_finsetSum B hi₁).const_mul (2 * t)
  have hp := integrable_finsetSum (B ×ˢ B) hi₂
  have hf := (hi F hF).const_mul (t ^ 2)
  have h := integral_mono (hf.add hs) (hp.add (integrable_const (t ^ 2))) hpt
  simp only [Pi.add_apply] at h
  rw [integral_add hf hs, integral_add hp (integrable_const _), integral_const_mul,
    integral_const_mul, integral_finsetSum B hi₁, integral_finsetSum _ hi₂, integral_const] at h
  have he₁ : (∑ b ∈ B, ∫ x, I (E b) x ∂μ) = ∑ b ∈ B, μ.real (E b) :=
    sum_congr rfl fun b hb => integral_indicator_one (hE b hb)
  have he₂ : (∑ p ∈ B ×ˢ B, ∫ x, I (E p.1 ∩ E p.2) x ∂μ) =
      ∑ p ∈ B ×ˢ B, μ.real (E p.1 ∩ E p.2) :=
    sum_congr rfl fun p hp' => integral_indicator_one
      ((hE p.1 (mem_product.mp hp').1).inter (hE p.2 (mem_product.mp hp').2))
  rw [he₁, he₂, show (∫ x, I F x ∂μ) = μ.real F from integral_indicator_one hF] at h
  simpa [F] using h

/-- A failure bound for actual bases with the Phase 102 partner polynomial.
Only distinct nonexceptional pairs need a two-event estimate. The extra `1`
in the polynomial pays for the entire diagonal even when `N ≤ 2`. -/
theorem measureReal_no_success_le {Ω : Type*} [MeasurableSpace Ω]
    (μ : Measure Ω) [IsProbabilityMeasure μ] {N K H : ℕ}
    (hK : 1 ≤ K) (hH : 4 * K + 2 ≤ H) (B : Finset ℕ) (hne : B.Nonempty)
    (hB : ∀ b ∈ B, H ≤ b) (E : ℕ → Set Ω) (hE : ∀ b ∈ B, MeasurableSet (E b))
    {a δ : ℝ} (ha : 0 < a) (hδ : 0 ≤ δ) (hδ' : δ ≤ 1 / 2)
    (hs : ∀ b ∈ B, a * (1 - δ) ≤ μ.real (E b) ∧ μ.real (E b) ≤ a * (1 + δ))
    (hp : ∀ b ∈ B, ∀ c ∈ B, b ≠ c → (b, c) ∉ exceptionalPairs N K H B →
      μ.real (E b ∩ E c) ≤ a ^ 2 * (1 + δ)) :
    μ.real {x | ∀ b ∈ B, x ∉ E b} ≤
      3 * δ + (3 / 2) * (1 + 2 * (1 + 32 * (K : ℝ)) * K ^ 2 * N ^ 2) / (B.card * a) := by
  classical
  let m := (B.card : ℝ)
  let P := 1 + 2 * (1 + 32 * (K : ℝ)) * K ^ 2 * N ^ 2
  have hm : 0 < m := Nat.cast_pos.mpr (card_pos.mpr hne)
  let D := B.image (fun b => (b, b)) ∪ exceptionalPairs N K H B
  have hD : (((B ×ˢ B) ∩ D).card : ℝ) ≤ P * m := by
    have hnat : ((B ×ˢ B) ∩ D).card ≤ (1 + 2 * (1 + 32 * K) * K ^ 2 * N ^ 2) * B.card := by
      rw [add_mul, one_mul]
      exact (card_le_card inter_subset_right).trans ((card_union_le _ _).trans
        (Nat.add_le_add card_image_le (card_exceptionalPairs_le hK hH B hB)))
    dsimp only [P, m]
    exact_mod_cast hnat
  have hfirst : m * a * (1 - δ) ≤ ∑ b ∈ B, μ.real (E b) := by
    simpa only [sum_const, nsmul_eq_mul, m, mul_assoc] using
      (sum_le_sum (s := B) fun b hb => (hs b hb).1)
  have hsecond : (∑ p ∈ B ×ˢ B, μ.real (E p.1 ∩ E p.2)) ≤
      (m * a) ^ 2 * (1 + δ) + P * m * (3 / 2 * a) := by
    calc
      _ ≤ ∑ p ∈ B ×ˢ B, (a ^ 2 * (1 + δ) + if p ∈ D then 3 / 2 * a else 0) := by
        refine sum_le_sum ?_
        rintro ⟨b, c⟩ hbc
        obtain ⟨hb, hc⟩ := mem_product.mp hbc
        by_cases hd : (b, c) ∈ D
        · rw [ite_eq_left hd]
          refine (measureReal_mono Set.inter_subset_left).trans ((hs b hb).2.trans ?_)
          have hsingle : a * (1 + δ) ≤ 3 / 2 * a := by
            rw [mul_comm a]
            exact mul_le_mul_of_nonneg_right (by linarith) ha.le
          exact hsingle.trans (le_add_of_nonneg_left (by positivity))
        · rw [ite_eq_right hd, add_zero]
          refine hp b hb c hc ?_ (fun he => hd (mem_union_right _ he))
          rintro rfl
          exact hd (mem_union_left _ (mem_image.mpr ⟨b, hb, rfl⟩))
      _ = (m * a) ^ 2 * (1 + δ) + (((B ×ˢ B) ∩ D).card : ℝ) * (3 / 2 * a) := by
        rw [sum_add_distrib, sum_ite_mem, sum_const, sum_const, nsmul_eq_mul,
          nsmul_eq_mul, card_product, Nat.cast_mul]
        unfold m
        ring
      _ ≤ _ := add_le_add le_rfl (mul_le_mul_of_nonneg_right hD (by positivity))
  have h := (failure_moment_le μ B E hE (m * a)).trans (add_le_add hsecond le_rfl)
  have ht := mul_le_mul_of_nonneg_left hfirst (show 0 ≤ 2 * (m * a) by positivity)
  change _ ≤ 3 * δ + (3 / 2) * P / (m * a)
  apply le_of_mul_le_mul_left _ (show 0 < (m * a) ^ 2 by positivity)
  rw [mul_add, sq, mul_assoc (m * a) (m * a) (_ / _),
    mul_div_cancel₀ _ (mul_pos hm ha).ne']
  linarith only [h, ht]

end NormalityChecker.Phase103
