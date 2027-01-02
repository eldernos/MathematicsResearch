module

public import NormalityChecker.LogTwoTransitions
public import NormalityChecker.OrderedComponents

/-! Simultaneous binary observations. N starts permit N+1 bits for the change count. -/
@[expose] public section
open Finset
namespace NormalityChecker.Phase105

private theorem sum_lift (x u v : ℝ) (n : ℕ) :
    ∃ z : ℤ, shift 2 u n + shift 2 v n + shift 2 (x-u-v) n = z + shift 2 x n := by
  let a := ((2 : ℕ) : ℝ)^n
  refine ⟨⌊a*x⌋ - ⌊a*u⌋ - ⌊a*v⌋ - ⌊a*(x-u-v)⌋, ?_⟩
  unfold shift
  dsimp [a]
  push_cast
  unfold Int.fract
  ring

private theorem lift_mem {x s l h : ℝ} {n : ℕ}
    (hs : ∃ z : ℤ, s = z + shift 2 x n)
    (hl : l ≤ s) (hh : s < h) (a : 0 ≤ l) (b : h ≤ 1) :
    l ≤ shift 2 x n ∧ shift 2 x n < h := by
  obtain ⟨z, hz⟩ := hs
  have he : Int.fract s = shift 2 x n := by rw [hz, Int.fract_intCast_add]; simp [shift]
  rw [Int.fract_eq_self.mpr ⟨a.trans hl, hh.trans_le b⟩] at he
  exact he ▸ And.intro hl hh

/-- The same closed interval or its reflection on all three axes. -/
def buffered (x u v : ℝ) (n : ℕ) : Prop :=
  let a := shift 2 u n
  let b := shift 2 v n
  let c := shift 2 (x-u-v) n
  (a ∈ Set.Icc (1/32 : ℝ) (7/32) ∧ b ∈ Set.Icc (1/32 : ℝ) (7/32) ∧
    c ∈ Set.Icc (1/32 : ℝ) (7/32)) ∨
  (a ∈ Set.Icc (25/32 : ℝ) (31/32) ∧ b ∈ Set.Icc (25/32 : ℝ) (31/32) ∧
    c ∈ Set.Icc (25/32 : ℝ) (31/32))

theorem buffered_interior {x u v : ℝ} {n : ℕ} (h : buffered x u v n) :
    (1/2 : ℝ)^2/4 ≤ shift 2 x n ∧ shift 2 x n < 1-(1/2 : ℝ)^2/4 := by
  obtain ⟨z,hz⟩ := sum_lift x u v n
  rcases h with ⟨⟨a,b⟩,⟨c,d⟩,⟨e,f⟩⟩ | ⟨⟨a,b⟩,⟨c,d⟩,⟨e,f⟩⟩
  · exact lift_mem ⟨z,hz⟩ (by linarith) (by linarith) (by norm_num) (by norm_num)
  · refine lift_mem (s := shift 2 u n + shift 2 v n + shift 2 (x-u-v) n - 2)
      ⟨z-2, by push_cast; linarith⟩ ?_ ?_ (by norm_num) (by norm_num) <;> linarith

open Classical in
/-- Count the union, allowing a different pair at every start. -/
theorem buffered_count (x : ℝ) (K : ℕ) (u v : Fin K → ℝ) (N : ℕ) :
    ((range N).filter (fun n => ∃ j, buffered x (u j) (v j) n)).card ≤
      2 + 3 * ((range N).filter (fun n => binaryBit x n ≠ binaryBit x (n+1))).card := by
  apply count_within_steps N 2
  rintro n ⟨j,h⟩
  obtain ⟨lo,hi⟩ := buffered_interior h
  obtain ⟨i,hi,h₁,h₂⟩ := transition_near_interior x 2 n lo hi
  exact ⟨i,hi,(transition_iff_bits x _).mp ⟨h₁,h₂⟩⟩

/-- Lower endpoint of the five-bit cell, with terminating expansions. -/
noncomputable def cell (a : ℝ) : ℝ := (⌊32*a⌋ : ℝ)/32

private theorem cell_bounds (a : ℝ) : cell a ≤ a ∧ a < cell a + 1/32 := by
  unfold cell
  constructor <;> linarith [Int.floor_le (32*a), Int.lt_floor_add_one (32*a)]

def admissible (x u v : ℝ) (n : ℕ) : Prop :=
  let s := cell (shift 2 u n) + cell (shift 2 v n) + cell (shift 2 (x-u-v) n)
  ∃ z : ℤ, z + (1/8 : ℝ) ≤ s ∧ s + 3/32 ≤ z + (7/8 : ℝ)

theorem change_admissible (x u v : ℝ) (n : ℕ)
    (h : binaryBit x n ≠ binaryBit x (n+1)) : admissible x u v n := by
  obtain ⟨lo,hi⟩ := (transition_iff_bits x n).mpr h
  obtain ⟨z,hz⟩ := sum_lift x u v n
  obtain ⟨a,b⟩ := cell_bounds (shift 2 u n)
  obtain ⟨c,d⟩ := cell_bounds (shift 2 v n)
  obtain ⟨e,f⟩ := cell_bounds (shift 2 (x-u-v) n)
  refine ⟨z, ?_, ?_⟩ <;> linarith

theorem admissible_interior {x u v : ℝ} {n : ℕ} (h : admissible x u v n) :
    1/8 ≤ shift 2 x n ∧ shift 2 x n < 7/8 := by
  obtain ⟨z,lo,hi⟩ := h
  obtain ⟨j,hj⟩ := sum_lift x u v n
  obtain ⟨a,b⟩ := cell_bounds (shift 2 u n)
  obtain ⟨c,d⟩ := cell_bounds (shift 2 v n)
  obtain ⟨e,f⟩ := cell_bounds (shift 2 (x-u-v) n)
  refine lift_mem (s := shift 2 u n + shift 2 v n + shift 2 (x-u-v) n - z)
    ⟨j-z, by push_cast; linarith⟩ ?_ ?_ (by norm_num) (by norm_num) <;> linarith

open Classical in
/-- One offset works before all finite families, including horizon-dependent choices. -/
theorem logTwo_all_cells :
    ∃ D : ℕ, ∀ K : ℕ, ∀ u v : Fin K → ℝ, ∀ N : ℕ,
      Nat.log 34 N - D ≤ ((range N).filter (fun n =>
        ∀ j, admissible (Real.log 2) (u j) (v j) n)).card := by
  obtain ⟨D,hD⟩ := logTwo_logarithmic_count
  refine ⟨D, fun K u v N => (hD N).2.trans (card_le_card ?_)⟩
  intro n hn
  obtain ⟨hn,h⟩ := mem_filter.mp hn
  exact mem_filter.mpr ⟨hn,fun j => change_admissible _ _ _ _ h⟩

/-- Includes the initial Taylor term. The second fresh prime is five. -/
noncomputable def logRay (r p : ℕ) : ℝ :=
  ∑' j : ℕ, (1/2 : ℝ)^(r * p^j) / ((r : ℝ)*(p:ℝ)^j)

open Classical in
theorem logTwo_first_pair :
    ∃ D : ℕ, ∀ N : ℕ, Nat.log 34 N - D ≤ ((range N).filter
      (admissible (Real.log 2) (logRay 1 3) (logRay 2 5))).card := by
  obtain ⟨D,hD⟩ := logTwo_logarithmic_count
  refine ⟨D, fun N => (hD N).2.trans (card_le_card ?_)⟩
  intro n hn
  obtain ⟨hn,h⟩ := mem_filter.mp hn
  exact mem_filter.mpr ⟨hn,change_admissible _ _ _ _ h⟩

end NormalityChecker.Phase105
