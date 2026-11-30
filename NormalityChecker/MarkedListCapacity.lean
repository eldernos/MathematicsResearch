module

public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Finset.Powerset

/-! # Heterogeneous list capacities

At a fixed mark, the good part of each true-word row is supported on a list of
arithmetic labels. The good mass of any set of rows is bounded by the most mass
that their combined capacity can cover in the full arithmetic marginal.
-/

@[expose] public section

open Finset

namespace NormalityChecker.MarkedListCapacity

/-- The maximum mass of a subset of at most `K` columns. The empty subset
is admissible, including when `K = 0` or the column type is empty. -/
noncomputable def columnMassEnvelope {β : Type*} [Fintype β] (a : β → ℝ) (K : ℕ) : ℝ :=
  ((univ : Finset β).powerset.filter (fun cols => cols.card ≤ K)).sup'
    (nonempty_def.mpr ⟨∅, mem_filter.mpr ⟨mem_powerset.mpr (empty_subset _), by simp⟩⟩)
    (fun cols => ∑ v ∈ cols, a v)

/-- An upper bound for the envelope is exactly a bound for all admissible column subsets. -/
theorem columnMassEnvelope_le_iff {β : Type*} [Fintype β] (a : β → ℝ) (K : ℕ) (M : ℝ) :
    columnMassEnvelope a K ≤ M ↔ ∀ cols : Finset β, cols.card ≤ K → ∑ v ∈ cols, a v ≤ M := by
  rw [columnMassEnvelope, sup'_le_iff]
  simp only [mem_filter, mem_powerset, subset_univ, true_and]

/-- For any selected true rows, add their exceptional mass to the lesser of the
total good mass and the arithmetic column envelope at the sum of their capacities.
The good and exceptional tables use the same normalization, which may be arbitrary. -/
theorem selectedRowMass_le {α β : Type*} [Fintype α] [Fintype β]
    (g e : α → β → ℝ) (hg : ∀ r v, 0 ≤ g r v) (he : ∀ r v, 0 ≤ e r v)
    (rows : Finset α) (allowed : α → Finset β) (capacity : α → ℕ)
    (support : ∀ r ∈ rows, ∀ v, v ∉ allowed r → g r v = 0)
    (size : ∀ r ∈ rows, (allowed r).card ≤ capacity r) :
    (∑ r ∈ rows, ∑ v, (g r v + e r v)) ≤
      (∑ r ∈ rows, ∑ v, e r v) +
        min (∑ r, ∑ v, g r v)
          (columnMassEnvelope (fun v => ∑ r, (g r v + e r v)) (∑ r ∈ rows, capacity r)) := by
  classical
  let cols := rows.biUnion allowed
  have hcols : cols.card ≤ ∑ r ∈ rows, capacity r :=
    card_biUnion_le.trans (sum_le_sum size)
  have goodTotal : (∑ r ∈ rows, ∑ v, g r v) ≤ ∑ r, ∑ v, g r v :=
    sum_le_sum_of_subset_of_nonneg (subset_univ rows) (fun r _ _ => sum_nonneg fun v _ => hg r v)
  have goodEnvelope : (∑ r ∈ rows, ∑ v, g r v) ≤
      columnMassEnvelope (fun v => ∑ r, (g r v + e r v)) (∑ r ∈ rows, capacity r) := by
    calc
      (∑ r ∈ rows, ∑ v, g r v) = ∑ r ∈ rows, ∑ v ∈ cols, g r v := by
        refine sum_congr rfl (fun r hr => ?_)
        symm
        exact sum_subset (subset_univ cols) (fun v _ hv =>
          support r hr v (fun ha => hv (mem_biUnion.mpr ⟨r, hr, ha⟩)))
      _ = ∑ v ∈ cols, ∑ r ∈ rows, g r v := sum_comm
      _ ≤ ∑ v ∈ cols, ∑ r, (g r v + e r v) := by
        refine sum_le_sum (fun v _ => ?_)
        exact (sum_le_sum_of_subset_of_nonneg (subset_univ rows) (fun r _ _ => hg r v)).trans
          (sum_le_sum (fun r _ => le_add_of_nonneg_right (he r v)))
      _ ≤ _ := (columnMassEnvelope_le_iff _ _ _).mp le_rfl cols hcols
  calc
    (∑ r ∈ rows, ∑ v, (g r v + e r v)) =
        (∑ r ∈ rows, ∑ v, e r v) + ∑ r ∈ rows, ∑ v, g r v := by
      simp only [sum_add_distrib, add_comm]
    _ ≤ _ := add_le_add le_rfl (le_min goodTotal goodEnvelope)

/-- For a probability law at one mark, the selected rows have mass at most
`ε + min (1 - ε) A(K)`, where `ε` is the full exceptional mass and `A(K)` is the
arithmetic column envelope at the selected rows' total capacity `K`. -/
theorem selectedRowMass_le_exception_add_min {α β : Type*} [Fintype α] [Fintype β]
    (g e : α → β → ℝ) (hg : ∀ r v, 0 ≤ g r v) (he : ∀ r v, 0 ≤ e r v)
    (rows : Finset α) (allowed : α → Finset β) (capacity : α → ℕ)
    (support : ∀ r ∈ rows, ∀ v, v ∉ allowed r → g r v = 0)
    (size : ∀ r ∈ rows, (allowed r).card ≤ capacity r)
    (total : (∑ r, ∑ v, g r v) + (∑ r, ∑ v, e r v) = 1) :
    let ε := ∑ r, ∑ v, e r v
    (∑ r ∈ rows, ∑ v, (g r v + e r v)) ≤
      ε + min (1 - ε)
        (columnMassEnvelope (fun v => ∑ r, (g r v + e r v)) (∑ r ∈ rows, capacity r)) := by
  dsimp only
  rw [← eq_sub_of_add_eq total]
  exact (selectedRowMass_le g e hg he rows allowed capacity support size).trans
    (add_le_add
      (sum_le_sum_of_subset_of_nonneg (subset_univ rows) (fun r _ _ => sum_nonneg fun v _ => he r v))
      le_rfl)

end NormalityChecker.MarkedListCapacity
