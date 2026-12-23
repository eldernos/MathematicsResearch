module

public import NormalityChecker.Phase87Nonlinear

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase87Nonlinear
open Phase84ConcreteMean Phase85Mesh Phase85Patterns Phase85Deterministic Phase86Det

noncomputable section
open scoped Classical

variable {d r n : ℕ} (B : Mesh) (c : Fin d → ℕ → ℤ) (past : ℕ → ℕ)

def blockNo (r m : ℕ) := index r m / width r

private theorem first_le {m : ℕ} (hm : 3^r ≤ m) : first r (blockNo r m) ≤ m := by
  have h := Nat.div_add_mod (index r m) (width r)
  unfold first blockNo index
  unfold index at h
  omega

private theorem complete {m : ℕ} (hm : m < remainderStart r) (hl : 3^r ≤ m) :
    blockNo r m < count r := by
  have h := Nat.div_add_mod (3^r) (width r)
  unfold remainderStart at hm
  unfold blockNo count
  apply (Nat.div_lt_iff_lt_mul (wpos r)).mpr
  rw [Nat.mul_comm]
  unfold index
  omega

/-- Full permutations enter the filtration at their first slot, including equality. -/
def agrees (u : ℕ) (x y : Path (P r)) :=
  ∀ j < count r, first r j ≤ u → x j = y j

theorem visible {u : ℕ} {x y : Path (P r)} (h : agrees u x y) :
    partialVec (view r past x) c u = partialVec (view r past y) c u := by
  funext i
  unfold partialVec through
  refine sum_congr rfl fun m hm => ?_
  have he : view r past x m = view r past y m := by
    by_cases hl : m < 3^r
    · simp [view, hl]
    by_cases hj : blockNo r m < count r
    · have hx := h _ hj ((first_le (le_of_not_gt hl)).trans (Nat.le_of_lt_succ (mem_range.mp hm)))
      unfold blockNo at hx
      simp only [view, hl, ite_false, hx]
    · unfold blockNo at hj
      simp only [view, hl, ite_false, hj]
  rw [oddTerm, oddTerm, he]

theorem earlier (x : Path (P r)) :
    partialVec (view r past x) c (3^r-1) = partialVec past c (3^r-1) := by
  funext i
  unfold partialVec through
  refine sum_congr rfl fun m hm => ?_
  have h : m < 3^r := by
    have := mem_range.mp hm
    have hp : 0 < 3^r := by positivity
    omega
  simp [oddTerm, view, h]

/-- Each slice uses just one permutation. Even indices have zero weight.
    The upper endpoint is included and no invisible suffix is evaluated. -/
def slice (r j a u : ℕ) (σ : P r) : BoxVec d :=
  fun i => ∑ m ∈ Ico (a+1) (u+1) with blockNo r m = j,
    oddTerm (view r (fun _ => 0) (fun _ => σ)) (c i) m

theorem split_window (x : Path (P r)) {a u : ℕ} (ha : 3^r ≤ a) (hau : a ≤ u)
    (hu : u < remainderStart r) :
    partialVec (view r past x) c u - partialVec (view r past x) c a =
      ∑ j ∈ range (count r), slice c r j a u (x j) := by
  funext i
  rw [Finset.sum_apply]
  simp only [Pi.sub_apply, partialVec, through, slice]
  rw [← sum_Ico_eq_sub _ (Nat.succ_le_succ hau)]
  simp only [sum_filter]
  rw [sum_comm]
  refine sum_congr rfl fun m hm => ?_
  obtain ⟨hm₁, hm₂⟩ := mem_Ico.mp hm
  have hl : 3^r ≤ m := by omega
  have hj := complete (r := r) (m := m) (by omega) hl
  rw [sum_ite_eq (range (count r)) (blockNo r m), ite_eq_left (mem_range.mpr hj)]
  simp [oddTerm, view, not_lt.mpr hl, blockNo]

theorem slice_hidden {j a u : ℕ} (hu : u < first r j) (σ : P r) (ha : 3^r ≤ a) :
    slice c r j a u σ = 0 := by
  funext i
  apply sum_eq_zero
  intro m hm
  obtain ⟨hm, hj⟩ := mem_filter.mp hm
  obtain ⟨hm₁, hm₂⟩ := mem_Ico.mp hm
  have hf := first_le (r := r) (m := m) (by omega)
  rw [hj] at hf
  omega


variable (f : BoxVec d → ℝ) (g : BoxVec d → BoxVec d →L[ℝ] ℝ) (h : ℤ)

def factorAt (r n j : ℕ) (σ : P r) :=
  phase ((h : ℝ) * (B.b : ℝ)^n *
    g (partialVec past c (3^r-1)) (slice c r j (lower B r n) (upper B r n) σ))

def known (r n : ℕ) (x : Path (P r)) :=
  phase ((h : ℝ) * (B.b : ℝ)^n * f (partialVec (view r past x) c (lower B r n))) *
    ∏ j ∈ range (count r) with first r j ≤ lower B r n, factorAt B c past g h r n j (x j)

theorem known_norm (x : Path (P r)) (n : ℕ) : ‖known B c past f g h r n x‖ = 1 := by
  simp [known, factorAt, norm_prod, norm_phase]

theorem known_agrees {x y : Path (P r)} (he : agrees (lower B r n) x y) :
    known B c past f g h r n x = known B c past f g h r n y := by
  unfold known
  rw [visible c past he]
  congr 1
  refine prod_congr rfl fun j hj => ?_
  rw [he j (mem_range.mp (mem_filter.mp hj).1) (mem_filter.mp hj).2]

/-- A lower straddler contributes to the known phase, and only fresh blocks
    meeting the inclusive window remain. No independence is assumed. -/
theorem factor_frozen (hn : retained B r n) (x : Path (P r)) :
    phase ((h : ℝ) * (B.b : ℝ)^n * frozen (view r past x) B c f g r n) =
      known B c past f g h r n x *
      ∏ j ∈ range (count r) with lower B r n < first r j ∧ first r j ≤ upper B r n,
        factorAt B c past g h r n j (x j) := by
  have hl : 3^r ≤ lower B r n := by have := hn.1; unfold lower; omega
  have hu : lower B r n ≤ upper B r n := by unfold lower upper; omega
  let A := (range (count r)).filter fun j => ¬ first r j ≤ lower B r n
  let F := fun j => factorAt B c past g h r n j (x j)
  have he : ∏ j ∈ A, F j =
      ∏ j ∈ range (count r) with lower B r n < first r j ∧ first r j ≤ upper B r n, F j := by
    symm
    apply prod_subset
    · intro j hj
      obtain ⟨hj, hj₁, _⟩ := mem_filter.mp hj
      exact mem_filter.mpr ⟨hj, not_le.mpr hj₁⟩
    intro j hj hk
    obtain ⟨hj, hj₁⟩ := mem_filter.mp hj
    have h₁ : upper B r n < first r j :=
      lt_of_not_ge fun ht => hk (mem_filter.mpr ⟨hj, lt_of_not_ge hj₁, ht⟩)
    simp [F, factorAt, slice_hidden c h₁ _ hl, phase]
  rw [frozen, earlier c past x, split_window c past x hl hu hn.2,
    map_sum, mul_add, phase_add, mul_sum, phase_sum]
  unfold known
  rw [mul_assoc (phase _) _ _, ← he]
  congr 1
  exact (prod_filter_mul_prod_filter_not (range (count r))
    (fun j => first r j ≤ lower B r n) F).symm

/-- The designated block is fresh and is read completely. -/
theorem fresh_pivot (hs : n ∈ B.starts r) (hn : retained B r n) :
    let j := pivot r (B.tick n)
    j < count r ∧ lower B r n < first r j ∧ ∀ t < width r, place r j t ≤ upper B r n := by
  obtain ⟨hj, hf, _, ht⟩ := geometry hn.1 (B.mem_starts.mp hs).2
  refine ⟨hj, ?_, fun t h => ?_⟩
  · have hp : 0 < 3^r := by positivity
    have := hn.1
    unfold lower
    omega
  · have := ht t h
    unfold upper
    omega

theorem slice_full {j a u : ℕ} (hj : j < count r) (ha : 3^r ≤ a)
    (hf : a < first r j) (hu : ∀ t < width r, place r j t ≤ u) (σ : P r) (i : Fin d) :
    slice c r j a u σ i = blockValue r j (c i) σ := by
  unfold slice blockValue
  symm
  refine sum_of_injOn (fun t : Fin (width r) => place r j t.val) ?_ ?_ ?_ ?_
  · intro t _ s _ e
    simp only [place] at e
    exact Fin.ext (by omega)
  · intro t _
    have hi : index r (place r j t.val) = t.val + width r * j := by
      unfold index place first
      omega
    refine mem_filter.mpr ⟨mem_Ico.mpr ⟨?_, Nat.lt_succ_of_le (hu _ t.isLt)⟩, ?_⟩
    · dsimp only [place]
      omega
    simp [blockNo, hi, Nat.add_mul_div_left _ _ (wpos r), Nat.div_eq_of_lt t.isLt]
  · intro m hm h
    obtain ⟨hm, he⟩ := mem_filter.mp hm
    obtain ⟨hm₁, _⟩ := mem_Ico.mp hm
    unfold oddTerm
    split
    next ho =>
      exfalso
      apply h
      refine ⟨⟨index r m % width r, Nat.mod_lt _ (wpos r)⟩, mem_univ _, ?_⟩
      have hd := Nat.div_add_mod (index r m) (width r)
      unfold blockNo at he
      rw [he] at hd
      have hp := odd_pow3 r
      dsimp only [place, first]
      unfold index at *
      omega
    · rfl
  · intro t _
    have ho : place r j t.val % 2 = 1 := by
      have hp := odd_pow3 r
      unfold place first
      omega
    simp only [oddTerm, ho, ite_true, view_place r _ _ hj]

open Function

/-- Resampling one fresh block in the frozen character leaves only its own
    permutation average in modulus. This permits arbitrary other permutations. -/
theorem resample {j : ℕ} (hn : retained B r n) (hj : j < count r)
    (hl : lower B r n < first r j) (hu : first r j ≤ upper B r n) (x : Path (P r)) :
    ‖cavg (fun σ => phase ((h : ℝ) * (B.b : ℝ)^n *
      frozen (view r past (update x j σ)) B c f g r n))‖ =
    ‖cavg (factorAt B c past g h r n j)‖ := by
  let J := (range (count r)).filter fun k =>
    lower B r n < first r k ∧ first r k ≤ upper B r n
  have hj' : j ∈ J := mem_filter.mpr ⟨mem_range.mpr hj, hl, hu⟩
  let Z := known B c past f g h r n x *
    ∏ k ∈ J.erase j, factorAt B c past g h r n k (x k)
  have hz : ‖Z‖ = 1 := by simp [Z, known_norm, norm_prod, factorAt, norm_phase]
  have he (σ : P r) : phase ((h : ℝ) * (B.b : ℝ)^n *
      frozen (view r past (update x j σ)) B c f g r n) =
      Z * factorAt B c past g h r n j σ := by
    have hk : agrees (lower B r n) (update x j σ) x := by
      intro k _ hkl
      exact update_of_ne (by intro he; subst k; omega) _ _
    rw [factor_frozen B c past f g h hn, known_agrees B c past f g h hk,
      ← mul_prod_erase J _ hj', update_self]
    have he : ∏ k ∈ J.erase j, factorAt B c past g h r n k (update x j σ k) =
        ∏ k ∈ J.erase j, factorAt B c past g h r n k (x k) := by
      refine prod_congr rfl fun k hk' => ?_
      rw [update_of_ne (mem_erase.mp hk').1]
    rw [he]
    unfold Z
    ring
  simp only [cavg, he, ← mul_sum, mul_div_assoc, norm_mul, hz, one_mul]

/-- The true finite nonlinear observation, averaged over one fresh block.
    Estimating the real-frequency block average is a separate problem. -/
theorem resample_error {H j : ℕ} {G T : ℝ} (hc : ∀ i, bounded H (c i))
    (hd : Bounds H f g G T) (hr : 12 ≤ r) (hn : retained B r n) (hj : j < count r)
    (hl : lower B r n < first r j) (hu : first r j ≤ upper B r n) (x : Path (P r)) :
    ‖cavg (fun σ => phase ((h : ℝ) * (B.b : ℝ)^n *
      f (partialVec (view r past (update x j σ)) c (upper B r n))))‖ ≤
    ‖cavg (factorAt B c past g h r n j)‖ + cost H G T h r := by
  let a := fun σ => view r past (update x j σ)
  let F := fun σ => phase ((h : ℝ) * (B.b : ℝ)^n * f (partialVec (a σ) c (upper B r n)))
  let A := fun σ => phase ((h : ℝ) * (B.b : ℝ)^n * frozen (a σ) B c f g r n)
  have he : ‖cavg F - cavg A‖ ≤ cost H G T h r := by
    rw [cavg, cavg, ← sub_div, ← sum_sub_distrib]
    exact cavg_bound (f := fun σ => F σ - A σ)
      fun σ => phase_error (a σ) B hc hd h hr hn (Or.inr rfl)
  have ht := norm_add_le (cavg F - cavg A) (cavg A)
  rw [sub_add_cancel] at ht
  rw [← resample B c past f g h hn hj hl hu x, add_comm]
  exact ht.trans (add_le_add he le_rfl)

set_option exponentiation.threshold 730 in
/-- An actual retained ternary start with both straddlers. The next slot of
    the last block is invisible even though its first slot equals the upper cut. -/
theorem straddler_control :
    let A := radix 3 (by decide)
    let n := 3^729 + 750
    n ∈ A.starts 729 ∧ retained A 729 n ∧ width 729 = 3 ∧
    first 729 0 ≤ lower A 729 n ∧ lower A 729 n < place 729 0 2 ∧
    place 729 0 2 ≤ upper A 729 n ∧ first 729 5 = upper A 729 n ∧
    upper A 729 n < place 729 5 1 ∧ 5 < count 729 := by
  intro A n
  have ht : A.tick n = n := by
    rw [← clock_eq A (show 2 ≤ A.b by decide)]
    exact Nat.log_pow (by decide : 1 < 3) n
  rw [A.mem_starts, retained, lower, upper, ht]
  have hp : 1000 ≤ 3^729 := le_trans (by decide : 1000 ≤ 3^7)
    (Nat.pow_le_pow_right (by decide) (by decide))
  unfold n Bc remainderStart place first count
  rw [pow3_succ, show width 729 = 3 by decide, show K 729 = 9 by decide]
  have ho := odd_pow3 729
  omega

end
end NormalityChecker.Phase87Nonlinear
