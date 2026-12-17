module

public import NormalityChecker.Phase76Partition
public import NormalityChecker.Phase76Pool

@[expose] public section

open NormalityChecker

/-! Compose the two stage constructions using the same rank in the same tuple.
The choice precedes quantification over every bounded integer pattern and every union. -/
open Phase75Bridge Phase75Normal Phase76Partition NormalityChecker
open Filter Finset
open scoped Topology Classical
noncomputable section
namespace NormalityChecker.Phase76Union
variable {K : ℕ → ℕ} {X : ℕ → ℝ}

def ranks (z : Phase76Pool.Path K) (s l : ℕ) :=
  if e : l < K s then z s ⟨l,e⟩ else 0

lemma inPool {z : Phase76Pool.Path K} (hz : ∀ j, z j ∈ Phase76Pool.draws K j)
    {s i : ℕ} (hi : i < K s) :
    ranks z s i ∈ choices s ∧ ranks z s i % K s = i := by
  have h := Fintype.mem_piFinset.mp (hz s) (⟨i,hi⟩ : Fin (K s))
  rw [ranks, dite_eq_left hi]
  exact mem_filter.mp h

def realize (z : Phase76Pool.Path K) (hz : ∀ j, z j ∈ Phase76Pool.draws K j) :
    Picks K where
  rank := ranks z
  valid := fun _ _ hi => (inPool hz hi).1
  unique := by
    intro s i k hi hk e
    have e1 := (inPool hz hi).2
    rw [e] at e1
    exact e1.symm.trans (inPool hz hk).2

lemma same (z : Phase76Pool.Path K) (hz : ∀ j, z j ∈ Phase76Pool.draws K j)
    (a : ℕ → ℤ) (j i : ℕ) :
    partialValue (realize z hz) (X (i-1)) a (j+2) =
    Phase76Pool.prefixValue (fun n => X (n-1)) z a j i := by
  unfold partialValue Phase76Pool.prefixValue
  congr 1
  refine sum_congr rfl fun s _ => ?_
  unfold batch Phase76Pool.part Phase76Pool.weighted
  refine sum_congr rfl fun l _ => ?_
  simp only [mark, indexAt, realize, ranks, dite_eq_left l.isLt, Phase75Bridge.piece]

theorem exists_grid (hd : ∀ j, K j ≤ j+1) (hm : Monotone K) (X : ℕ → ℝ) :
    ∃ P : Picks K, Grid P X := by
  obtain ⟨q,he⟩ := Phase76Pool.rational_reader K (fun n => X (n-1))
  have hz := fun j => (Phase76Pool.lookahead hd he j).1
  refine ⟨realize _ hz, Eventually.of_forall fun j k b h i hs a ha _ hn r hr hr' => ?_⟩
  rw [same]
  have hp : (0:ℝ) < radius j := by exact_mod_cast (show 0 < radius j from
    lt_of_lt_of_le (by decide : 0 < 32) (radius_ge j))
  refine (Phase76Pool.grid hd hm he hs hr hr' ha hn).trans ?_
  field_simp
  norm_num

/-- All nonconstant bounded integer patterns simultaneously, including all
proper nonempty unions. No upper estimate on the original logarithm assumed. -/
theorem all_unions {w : ℕ → ℕ} (hw : Monotone w) (ht : Tendsto w atTop atTop)
    (hz : ∃ i, X i = 0) :
    ∃ D : ℕ → Set ℕ, Part D ∧ (∀ i, 0 < subsum (D i)) ∧
      HasSum (fun i => subsum (D i)) (Real.log 2) ∧
      (∀ x : ℝ, 1 ≤ x → (∀ i, Phase75Bridge.count (D (i+1)) x ≤ logStar x) ∧
        Phase75Bridge.count (⋃ i, D (i+1)) x ≤ logStar x * w (max 1 (logStar x))) ∧
      (∀ c : ℕ → ℤ, Bounded c → Summable (fun i => (c i:ℝ) * subsum (D i))) ∧
      (∀ c : ℕ → ℤ, Bounded c → (∃ l, c l ≠ c 0) →
        ∀ i b : ℕ, 3 ≤ b → 3 ∣ b → NormalIn b (X i + ∑' l, (c l:ℝ) * subsum (D l))) ∧
      (∀ S : Set ℕ, S.Nonempty → S ≠ Set.univ → ∀ b : ℕ, 3 ≤ b → 3 ∣ b →
        NormalIn b (subsum (⋃ i ∈ S, D i))) :=
  A_if_grid hw ht hz (exists_grid (fun _ => min_le_left _ _) (width_mono hw) _)

end NormalityChecker.Phase76Union
