module

public import NormalityChecker.Phase86DetMesh

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase86Det
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns

open Function
open scoped Classical

noncomputable def cavg {A : Type} [Fintype A] (f : A → ℂ) := (∑ a, f a) / Fintype.card A

theorem cavg_bound {A : Type} [Fintype A] [Nonempty A] {f : A → ℂ} {R : ℝ}
    (h : ∀ a, ‖f a‖ ≤ R) : ‖cavg f‖ ≤ R := by
  have hp := Fintype.card_pos (α := A)
  rw [cavg, norm_div, Complex.norm_natCast, div_le_iff₀ (by positivity)]
  refine (norm_sum_le _ _).trans ((sum_le_card_nsmul _ _ _ (fun a _ => h a)).trans_eq ?_)
  rw [card_univ, nsmul_eq_mul, mul_comm]

noncomputable def actual (r b n : ℕ) (c : ℕ → ℤ) (past : ℕ → ℕ) (x : Path (P r)) :=
  phase (turn r b n c (view r past x) : ℝ)

theorem actual_eq (r b n : ℕ) (c : ℕ → ℤ) (past : ℕ → ℕ) (x : Path (P r)) :
    actual r b n c past x =
      phase ((b : ℝ)^n * through (view r past x) c (cut r b n)) := by
  simp [actual, turn, through, oddTerm, aval, Rat.cast_sum, apply_ite]

noncomputable def blockValue (r j : ℕ) (c : ℕ → ℤ) (a : P r) :=
  ∑ t : Fin (width r), (c (a.symm t).val : ℝ) * aval (place r j t.val)

theorem change_block {r j u : ℕ} (hj : j < count r)
    (hu : ∀ t < width r, place r j t ≤ u)
    (c : ℕ → ℤ) (past : ℕ → ℕ) (x : Path (P r)) (a : P r) :
    through (view r past (update x j a)) c u - through (view r past x) c u =
      blockValue r j c a - blockValue r j c (x j) := by
  unfold through blockValue
  rw [← sum_sub_distrib, ← sum_sub_distrib]
  symm
  refine sum_of_injOn (fun t : Fin (width r) => place r j t.val) ?_ ?_ ?_ ?_
  · intro t _ s _ e
    simp only [place] at e
    exact Fin.ext (by omega)
  · intro t _
    exact mem_range.mpr (Nat.lt_succ_of_le (hu _ t.isLt))
  · intro m _ h
    unfold oddTerm
    split
    next ho =>
      have he : view r past (update x j a) m = view r past x m := by
        unfold view
        split
        · rfl
        next hm =>
          have hne : index r m / width r ≠ j := by
            intro he
            apply h
            refine ⟨⟨index r m % width r, Nat.mod_lt _ (wpos r)⟩, mem_univ _, ?_⟩
            have hd := Nat.div_add_mod (index r m) (width r)
            rw [he] at hd
            have hp := odd_pow3 r
            dsimp only [place, first]
            unfold index at *
            omega
          simp only [update_of_ne hne]
      rw [he, sub_self]
    · simp
  · intro t _
    have ho : place r j t.val % 2 = 1 := by
      have hp := odd_pow3 r
      unfold place first
      omega
    simp only [oddTerm, ho, ite_true, view_place r past _ hj, update_self]

noncomputable def angle (r j b n : ℕ) (t : Fin (width r)) : ℝ :=
  2*Real.pi * ((b : ℝ)^n * aval (place r j t.val))

theorem block_phase (r j b n : ℕ) (c : ℕ → ℤ) (a : P r) :
    phase ((b : ℝ)^n * blockValue r j c a) =
      Phase82ExposureMartingale.phase (fun i => c i.val) (angle r j b n) a := by
  unfold blockValue phase Phase82ExposureMartingale.phase
  rw [← Equiv.sum_comp a (fun t => (c (a.symm t).val : ℝ) * aval (place r j t.val))]
  simp only [Equiv.symm_apply_apply]
  have he : ∑ i, (c i.val : ℝ) * angle r j b n (a i) =
      2 * Real.pi * ((b : ℝ) ^ n * ∑ i, (c i.val : ℝ) * aval (place r j (a i).val)) := by
    rw [mul_sum, mul_sum]
    apply sum_congr rfl
    intro i _
    unfold angle
    ring
  rw [he]
  congr 1
  push_cast
  ring

theorem factor {r j b n : ℕ} (hj : j < count r)
    (hu : ∀ t < width r, place r j t ≤ cut r b n)
    (c : ℕ → ℤ) (past : ℕ → ℕ) (x : Path (P r)) :
    ‖cavg (fun a => actual r b n c past (update x j a))‖ =
    ‖(∑ a : P r, Phase82ExposureMartingale.phase (fun i => c i.val) (angle r j b n) a) /
      (width r).factorial‖ := by
  let z := (b : ℝ)^n * (through (view r past x) c (cut r b n) - blockValue r j c (x j))
  have he (a : P r) : actual r b n c past (update x j a) =
      phase z * Phase82ExposureMartingale.phase (fun i => c i.val) (angle r j b n) a := by
    rw [actual_eq, ← block_phase, ← phase_add]
    congr 1
    unfold z
    rw [← mul_add]
    congr 1
    linarith [change_block hj hu c past x a]
  have hcard : Fintype.card (P r) = (width r).factorial := by
    unfold P
    rw [Fintype.card_perm, Fintype.card_fin]
  simp only [cavg, he, hcard, ← mul_sum, mul_div_assoc, norm_mul, norm_phase, one_mul]

variable (B : Mesh)

theorem mean_bound (hb : 2 ≤ B.b) {H r : ℕ} {c : ℕ → ℤ} (hc : bounded H c)
    (hw : 2 ≤ width r) (hv : ∃ i j : Fin (width r), c i.val ≠ c j.val)
    (n : ℕ) (past : ℕ → ℕ) (x : Path (P r)) :
    ‖cavg (fun a => actual r B.b n c past (update x (pivot r (clock B.b n)) a))‖ ≤
      majorant B H r n := by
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
    rw [clock_eq B hb, factor hj hcut]
    obtain ⟨D,hD,hd,hm⟩ := Phase82ExposureMartingale.norm_avg_phase_le hw
      (fun i => c i.val) (fun i => hc i.val) hv (angle r j B.b n)
    have he : ‖(width r : ℂ)⁻¹ * ∑ t, Phase82ExposureMartingale.slotPhase D
        (angle r j B.b n) t‖ = mass B D r n := by
      rw [← mesh_block B D hn, ← Fin.sum_univ_eq_sum_range
        (fun t => phase ((D : ℝ) * ((B.b : ℝ)^n * aval (place r j t))))]
      congr 2
      refine sum_congr rfl fun i _ => ?_
      unfold Phase82ExposureMartingale.slotPhase angle phase
      congr 1
      push_cast
      ring
    rw [he] at hm
    exact hm.trans (single_mass B (mem_insert_of_mem
      (show D ∈ freqs H from mem_erase.mpr ⟨hD,mem_Icc.mpr (abs_le.mp hd)⟩)) r n)
  · have ht := single_mass B (H := H) (mem_insert_self 1 _) r n
    simp only [mass, hn, ite_false] at ht
    exact (cavg_bound (R := 1) fun _ => (norm_phase _).le).trans
      ((le_add_of_nonneg_right (Real.sqrt_nonneg _)).trans ht)

end NormalityChecker.Phase86Det
