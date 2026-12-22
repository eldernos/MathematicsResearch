module

public import NormalityChecker.Phase86DetNormal

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase86Det
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns

/-- All-constant integer rows contribute exactly zero to every bin score. -/
theorem constant_control (r b M : ℕ) (z : ℤ) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :
    total r b M (fun _ => z) past i x = 0 := by
  unfold total
  apply sum_eq_zero
  intro n _
  unfold delta
  have he : obsBin r b n (fun _ => z) past i =
      fun _ => obsBin r b n (fun _ => z) past i x := by
    funext y
    rfl
  rw [he, centered_const]

theorem constant_projection (B : Mesh) (z h : ℤ) (r n : ℕ) (l l' : ℕ → ℕ) :
    projection B l (fun _ => z) h r n = projection B l' (fun _ => z) h r n := rfl

theorem normal_union (b : ℕ) (hb : 2 ≤ b) (S : Set ℕ) (hs : S.Nonempty) (ht : Sᶜ.Nonempty) :
    NormalIn b (value labels (S.indicator (fun _ => (1 : ℤ)))) := by
  apply normal_patterns b hb (H := 1)
  · intro i
    by_cases hi : i ∈ S <;> simp [hi]
  · obtain ⟨i,hi⟩ := hs
    obtain ⟨j,hj⟩ := ht
    exact ⟨i, j, by simp [hi, (show j ∉ S from hj)]⟩

/-- Two permutations per block, encoded by the first slot. The second
block is only read through its first slot. Raw start 1 is omitted. -/
def tiny (x : Path (Fin 2)) : ℚ :=
  ∑ n ∈ (range 2).filter (fun n => n ≠ 1),
    centered 0 (fun y => if y n = 0 ∧ y 1 = 0 then 1 else 0) x

theorem tiny_tree :
    forecast 2 tiny 2 (fun _ => 0) = 0 ∧
    forecast 2 tiny 1 (fun _ => 0) = 1/4 ∧
    forecast 2 tiny 1 (fun _ => 1) = -1/4 ∧
    descend 2 univ (fun _ : Unit => tiny) 2 (fun _ => 0) 0 = 0 ∧
    descend 2 univ (fun _ : Unit => tiny) 2 (fun _ => 0) 1 = 1 ∧
    tiny (fun _ => 0) = 1/2 ∧ tiny (fun _ => 1) = 0 := by
  have hu : (univ : Finset (Fin 2)) = {0, 1} := by decide
  have hs : ((univ : Finset (Fin 2)).sort (· ≤ ·)) = [0,1] := by
    rw [hu, sort_insert, sort_singleton] <;> decide
  have ht : (range 2).filter (fun n => n ≠ 1) = {0} := by decide
  simp only [forecast, tiny, ht, centered, avg, Fin.sum_univ_two, Fintype.card_fin,
    sum_singleton, descend, pick, energy, hs, Fintype.sum_unique]
  norm_num [List.argmin, List.argAux, Function.update]

theorem clock_controls :
    clock 3 27 = 27 ∧ clock 9 7 = 14 ∧ clock 2 4 = 2 ∧
    bin 1 (-1/3) = 2 ∧ bin 1 (-1) = 0 ∧
    width 215 = 1 ∧ width 216 = 2 ∧ 3^216 % width 216 = 1 := by
  refine ⟨by decide, by decide, by decide, ?_, ?_, by decide, by decide, by decide⟩ <;>
    norm_num [bin, show K 1 = 3 from by decide, Int.fract]

end NormalityChecker.Phase86Det
