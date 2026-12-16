module

public import NormalityChecker.Phase76Union

@[expose] public section

open NormalityChecker

/-! Further consequences of Phase76Union.all_unions.
Reconstructs: (i) rational scalars and shifts by Wall-type invariance already in the pinned library,
(ii) a single partition whose finite integer combinations of unions of *positive* labels
indexed by an almost disjoint family are normal and nonzero. No new axioms. -/
open Phase75Bridge Phase76Partition NormalityChecker Filter Finset
noncomputable section
namespace NormalityChecker.Phase76UnionForms

/-- 0 is not normal in any base b ≥ 2. -/
theorem not_normal_zero {b : ℕ} (hb : 2 ≤ b) : ¬ NormalIn b 0 := by
  intro h
  have H := h.2 1 0 one_pos (by simpa using (by omega : 0 < b))
  have hb' : (0:ℝ) < b := by exact_mod_cast (show 0 < b by omega)
  have e : ∀ N : ℕ, 0 < N → frequency (shift b 0) (((0:ℕ):ℝ) / (b:ℝ)^1) ((((0:ℕ):ℝ)+1) / (b:ℝ)^1) N = 1 := by
    intro N hN
    unfold frequency shift
    have : ((range N).filter fun i => ((0:ℕ):ℝ) / (b:ℝ)^1 ≤ Int.fract ((b:ℝ)^i * 0) ∧
        Int.fract ((b:ℝ)^i * 0) < (((0:ℕ):ℝ)+1) / (b:ℝ)^1) = range N := by
      apply filter_true_of_mem
      intro i _
      simp only [mul_zero, Int.fract_zero, Nat.cast_zero, zero_div, le_refl, zero_add, true_and]
      positivity
    rw [this, card_range]
    exact div_self (by exact_mod_cast hN.ne')
  have H2 : Tendsto (fun N : ℕ => (1:ℝ)) atTop (nhds (1 / (b:ℝ)^1)) :=
    H.congr' (by filter_upwards [eventually_gt_atTop 0] with N hN using e N hN)
  have h1 : (1:ℝ) = 1 / (b:ℝ)^1 := tendsto_nhds_unique tendsto_const_nhds H2
  rw [pow_one, eq_div_iff hb'.ne', one_mul] at h1
  have : (b:ℝ) = 1 := h1
  have : b = 1 := by exact_mod_cast this
  omega

theorem rational_forms {w : ℕ → ℕ} {X : ℕ → ℝ} (hw : Monotone w) (ht : Tendsto w atTop atTop)
    (hz : ∃ i, X i = 0) :
    ∃ D : ℕ → Set ℕ, Part D ∧
      ∀ (r : ℚ), r ≠ 0 → ∀ c : ℕ → ℤ, Bounded c → (∃ l, c l ≠ c 0) →
        ∀ i b : ℕ, 3 ≤ b → 3 ∣ b →
          NormalIn b ((r:ℝ) * (X i + ∑' l, (c l:ℝ) * subsum (D l))) := by
  obtain ⟨D, hD, -, -, -, -, hN, -⟩ := Phase76Union.all_unions hw ht hz
  exact ⟨D, hD, fun r hr c hc hn i b hb h3 =>
    (ExpansionArchitecture.normal_mul_rat_iff (by omega) hr _).mpr (hN c hc hn i b hb h3)⟩

/-- Integer combinations of unions of positive labels over a finite family S k (k ∈ s):
if some member has a label outside every other member (and outside {0}), the combination
with coefficient vector n is normal whenever it has a nonzero coefficient there. -/
theorem union_combo {w : ℕ → ℕ} {X : ℕ → ℝ} (hw : Monotone w) (ht : Tendsto w atTop atTop)
    (hz : ∃ i, X i = 0) :
    ∃ D : ℕ → Set ℕ, Part D ∧
      ∀ (ι : Type) (s : Finset ι) (S : ι → Set ℕ) (n : ι → ℤ), (∀ k ∈ s, 0 ∉ S k) →
        (∃ k ∈ s, n k ≠ 0 ∧ ∃ i ∈ S k, ∀ k' ∈ s, k' ≠ k → i ∉ S k') →
        ∀ b : ℕ, 3 ≤ b → 3 ∣ b →
          NormalIn b (∑ k ∈ s, (n k:ℝ) * subsum (⋃ i ∈ S k, D i)) := by
  classical
  obtain ⟨D, hD, -, -, -, hS, hN, -⟩ := Phase76Union.all_unions hw ht hz
  refine ⟨D, hD, ?_⟩
  intro ι s S n h0 ⟨k0, hk0, hn0, i0, hi0, hout⟩ b hb h3
  let c : ℕ → ℤ := fun i => ∑ k ∈ s, if i ∈ S k then n k else 0
  have hc : Bounded c := by
    refine ⟨∑ k ∈ s, (n k).natAbs, fun i => ?_⟩
    calc (c i).natAbs ≤ ∑ k ∈ s, (if i ∈ S k then n k else 0).natAbs := Int.natAbs_sum_le _ _
      _ ≤ ∑ k ∈ s, (n k).natAbs := sum_le_sum fun k _ => by split <;> simp
  have hc0 : c 0 = 0 := sum_eq_zero fun k hk => by simp [h0 k hk]
  have hci : c i0 = n k0 := by
    unfold c
    rw [sum_eq_single k0]
    · simp [hi0]
    · intro k hk hne
      simp [hout k hk hne]
    · intro h; exact absurd hk0 h
  have hnz : ∃ l, c l ≠ c 0 := ⟨i0, by rw [hci, hc0]; exact hn0⟩
  have hsum : (∑ k ∈ s, (n k:ℝ) * subsum (⋃ i ∈ S k, D i)) = ∑' l, (c l:ℝ) * subsum (D l) := by
    have hk (k : ι) : subsum (⋃ i ∈ S k, D i) = ∑' i, (flag (S k) i : ℝ) * subsum (D i) :=
      union_sum hD (S k)
    have hs (k : ι) : Summable fun i => (flag (S k) i : ℝ) * subsum (D i) :=
      weighted ⟨1, fun i => by unfold flag; split <;> simp⟩ hD
    simp_rw [hk, ← tsum_mul_left]
    rw [← Summable.tsum_finsetSum (fun k _ => (hs k).mul_left _)]
    apply tsum_congr
    intro l
    unfold c
    push_cast
    rw [sum_mul]
    refine sum_congr rfl fun k _ => ?_
    unfold flag
    split <;> simp
  rw [hsum]
  obtain ⟨i, hi⟩ := hz
  simpa [hi] using hN c hc hnz i b hb h3

end NormalityChecker.Phase76UnionForms
