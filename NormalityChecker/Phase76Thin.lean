module

public import NormalityChecker.Phase76Union

@[expose] public section

open NormalityChecker

/-! The finite-form portion of the thin partition, without algebraic independence.
The same grid construction can use the sparse columns or the repaired partition. -/
open Phase75Bridge Phase76Partition NormalityChecker
open Filter Finset
open scoped Topology Classical
noncomputable section
namespace NormalityChecker.Phase76Thin

def withShifts (X : ℕ → ℝ) (f : ℕ → ℚ) (n : ℕ) :=
  X (Nat.unpair n).1 + (f (Nat.unpair n).2 : ℝ)

theorem finite_forms (X : ℕ → ℝ) :
    ∃ D : ℕ → Set ℕ, Part D ∧ (∀ i, 0 < subsum (D i)) ∧
      HasSum (fun i => subsum (D i)) (Real.log 2) ∧
      (∀ i x, 1 ≤ x → Phase75Bridge.count (D i) x ≤ max 1 (logStar x)) ∧
      ∀ (s : Finset ℕ) (c : ℕ → ℤ), (∃ l ∈ s, c l ≠ 0) →
        ∀ i b : ℕ, 3 ≤ b → 3 ∣ b →
          NormalIn b (X i + ∑ l ∈ s, (c l : ℝ) * subsum (D l)) := by
  obtain ⟨g,hg⟩ := exists_injective_nat ℚ
  let f := Function.invFun g
  have hf : Function.LeftInverse f g := Function.leftInverse_invFun hg
  have hm : Monotone stair := fun _ _ h => Nat.succ_le_succ h
  obtain ⟨P,hP⟩ := Phase76Union.exists_grid (K := stair) (fun _ => le_rfl) hm (withShifts X f)
  obtain ⟨part, pos, total, count, repair⟩ := B_result P
  refine ⟨B P,part,pos,total,count,?_⟩
  intro s c hn i b hb h3
  choose q hq using repair
  let r : ℚ := ∑ l ∈ s, (c l : ℚ) * q l
  let a : ℕ → ℤ := fun l => if l ∈ s then c l else 0
  have hbd : Bounded a := by
    refine ⟨∑ l ∈ s, (c l).natAbs,fun l => ?_⟩
    by_cases hl : l ∈ s
    · simp only [a,ite_eq_left hl]
      exact single_le_sum (f := fun u => (c u).natAbs) (fun _ _ => Nat.zero_le _) hl
    · simp [a,hl]
  obtain ⟨l,hl,hnz⟩ := hn
  have hn' : ∃ m, a m ≠ 0 := ⟨l, by simpa [a,hl] using hnz⟩
  have n := normal P hm stair_top hP hbd hn' (Nat.pair i (g r)) hb h3
  have key : withShifts X f (Nat.pair i (g r)) = X i + r := by
    simp only [withShifts, Nat.unpair_pair, hf r]
  have ht : (∑' j, (a j : ℝ) * subsum (col P j)) =
      ∑ j ∈ s, (c j : ℝ) * subsum (col P j) := by
    rw [tsum_eq_sum (s := s) (fun j hj => by simp [a,hj])]
    exact sum_congr rfl (fun j hj => by simp [a,hj])
  have hr : (r:ℝ) = ∑ j ∈ s, (c j:ℝ) * (q j:ℝ) := by
    simp [r]
  have he : (∑ j ∈ s, (c j:ℝ) * subsum (B P j)) =
      (∑ j ∈ s, (c j:ℝ) * subsum (col P j)) + r := by
    rw [hr, ← sum_add_distrib]
    exact sum_congr rfl fun j _ => by rw [(hq j).1, mul_add]
  unfold full at n
  rw [key,ht,add_assoc,add_comm (r:ℝ),← he] at n
  exact n

end NormalityChecker.Phase76Thin
