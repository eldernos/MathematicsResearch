module

public import NormalityChecker.Phase87SquareMesh

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase87Square
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly

open Function
open scoped Classical

/-- At a singleton, averaging a permutation gives exactly a uniform slot. -/
theorem uniform_slot {r : ℕ} (i : Fin (width r)) (f : Fin (width r) → ℂ) :
    cavg (fun a : P r => f (a i)) = (width r : ℂ)⁻¹ * ∑ t, f t := by
  have he (t : Fin (width r)) : ∑ a : P r, f (a t) = ∑ a : P r, f (a i) := by
    simpa using (Equiv.sum_comp (Equiv.mulRight (Equiv.swap i t))
      (fun a : P r => f (a i)))
  have ht : (width r : ℂ) * (∑ a : P r, f (a i)) =
      (Fintype.card (P r) : ℂ) * ∑ t, f t := by
    calc
      _ = ∑ t, ∑ a : P r, f (a t) := by simp only [he, sum_const, card_univ,
          Fintype.card_fin, nsmul_eq_mul]
      _ = _ := by
        rw [sum_comm]
        simp only [Equiv.sum_comp, sum_const, card_univ, nsmul_eq_mul]
  have hw := wpos r
  have hp := Fintype.card_pos (α := P r)
  unfold cavg
  rw [← div_eq_inv_mul, div_eq_div_iff (by exact_mod_cast hp.ne') (by exact_mod_cast hw.ne'),
    mul_comm, mul_comm _ (Fintype.card (P r) : ℂ)]
  exact ht

theorem block_zero (r j : ℕ) (a : P r) :
    blockValue r j (singleLabel 0) a = aval (place r j (a ⟨0,wpos r⟩).val) := by
  unfold blockValue
  rw [← Equiv.sum_comp a (fun t => (singleLabel 0 (a.symm t).val : ℝ) *
    aval (place r j t.val))]
  simp only [Equiv.symm_apply_apply]
  rw [sum_eq_single (⟨0,wpos r⟩ : Fin (width r))]
  · simp [singleLabel]
  · intro t _ ht
    have h : t.val ≠ 0 := fun e => ht (Fin.ext e)
    simp [singleLabel, h]
  · simp

/-- An arbitrary constant and real slope. The slope will be twice the final
class sum times the signed test frequency. -/
noncomputable def tangent (r b n : ℕ) (D z : ℝ) (past : ℕ → ℕ) (x : Path (P r)) :=
  phase (z + D * ((b : ℝ)^n * through (view r past x) (singleLabel 0) (cut r b n)))

theorem tangent_mean (B : Mesh) (hb : 2 ≤ B.b) (r n : ℕ) (D z : ℝ)
    (past : ℕ → ℕ) (x : Path (P r)) :
    ‖cavg (fun a => tangent r B.b n D z past (update x (pivot r (clock B.b n)) a))‖ ≤
      real_mass B D r n := by
  by_cases hn : n ∈ safeSet B r
  · obtain ⟨hl,hu⟩ := safe_geom B hn
    obtain ⟨hj,_,_,hp⟩ := geometry hl hu
    let j := pivot r (B.tick n)
    have hcut : ∀ t < width r, place r j t ≤ cut r B.b n := by
      intro t ht
      unfold cut
      rw [clock_eq B hb]
      have := hp t ht
      unfold j
      omega
    let y := z + D * ((B.b : ℝ)^n * (through (view r past x) (singleLabel 0)
      (cut r B.b n) - blockValue r j (singleLabel 0) (x j)))
    let f := fun t : ℕ => phase (D * ((B.b : ℝ)^n * aval (place r j t)))
    have he (a : P r) : tangent r B.b n D z past (update x j a) =
        phase y * f (a ⟨0,wpos r⟩).val := by
      unfold tangent y f
      rw [← phase_add, ← block_zero]
      congr 1
      rw [add_assoc, ← mul_add, ← mul_add]
      congr 3
      linarith [change_block hj hcut (singleLabel 0) past x a]
    rw [clock_eq B hb, ← real_mesh_block B D hn]
    change ‖cavg (fun a => tangent r B.b n D z past (update x j a))‖ ≤
      ‖(width r : ℂ)⁻¹ * ∑ t ∈ range (width r), f t‖
    simp only [he, cavg, ← mul_sum, mul_div_assoc, norm_mul, norm_phase, one_mul]
    have ht := uniform_slot (r := r) ⟨0,wpos r⟩ (fun t => f t.val)
    rw [Fin.sum_univ_eq_sum_range] at ht
    rw [← norm_mul, ← ht]
    exact le_rfl
  · rw [real_mass, ite_eq_right hn]
    exact cavg_bound fun _ => (norm_phase _).le

end NormalityChecker.Phase87Square
