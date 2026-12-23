module

public import NormalityChecker.Phase87Nonlinear

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase87Nonlinear
open Phase84ConcreteMean Phase85Mesh Phase85Patterns Phase85Deterministic Phase86Det

noncomputable section
open scoped Classical

variable {d H : ℕ}

def pr (i : Fin d) : BoxVec d →L[ℝ] ℝ := ContinuousLinearMap.proj i

private theorem coord (x : BoxVec d) (i j : Fin d) :
    ‖x i • pr j‖ ≤ ‖x‖ := by
  apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _)
  intro y
  change ‖x i * y j‖ ≤ _
  rw [norm_mul]
  exact mul_le_mul (norm_le_pi_norm x i) (norm_le_pi_norm y j) (norm_nonneg _) (norm_nonneg _)

def square (x : BoxVec 1) := x 0 ^ 2
def squareD (x : BoxVec 1) := x 0 • pr (0 : Fin 1) + x 0 • pr (0 : Fin 1)

theorem squareD_apply (x y : BoxVec 1) : squareD x y = 2 * x 0 * y 0 := by
  change x 0 * y 0 + x 0 * y 0 = _
  ring

theorem square_bounds (H : ℕ) : Bounds H square squareD (2 * H) 2 := by
  refine ⟨by positivity, by norm_num, ?_, ?_, ?_⟩
  · intro x _
    have h := (pr (0 : Fin 1)).hasFDerivAt (x := x)
    unfold square
    simp only [sq]
    exact h.mul h
  · intro x hx
    exact (norm_add_le _ _).trans ((add_le_add ((coord x 0 0).trans hx)
      ((coord x 0 0).trans hx)).trans_eq (by ring))
  · intro x y _ _
    have he : squareD x - squareD y = squareD (x - y) := by
      ext
      simp [squareD_apply, mul_sub, sub_mul]
    rw [he]
    exact (norm_add_le _ _).trans ((add_le_add (coord (x-y) 0 0)
      (coord (x-y) 0 0)).trans_eq (by ring))

def mixed (x : BoxVec 3) := x 0 ^ 2 + x 0 * x 1 + x 2

def quadD (x : BoxVec 3) : BoxVec 3 →L[ℝ] ℝ :=
  (x 0 • pr 0 + x 0 • pr 0) + (x 0 • pr 1 + x 1 • pr 0)

def mixedD (x : BoxVec 3) := quadD x + pr (2 : Fin 3)

theorem mixedD_apply (x y : BoxVec 3) :
    mixedD x y = (2 * x 0 + x 1) * y 0 + x 0 * y 1 + y 2 := by
  change x 0 * y 0 + x 0 * y 0 + (x 0 * y 1 + x 1 * y 0) + y 2 = _
  ring

private theorem quad_bound (x : BoxVec 3) : ‖quadD x‖ ≤ 4 * ‖x‖ :=
  (norm_add_le _ _).trans ((add_le_add
    ((norm_add_le _ _).trans (add_le_add (coord x 0 0) (coord x 0 0)))
    ((norm_add_le _ _).trans (add_le_add (coord x 0 1) (coord x 1 0)))).trans_eq (by ring))

theorem mixed_bounds (H : ℕ) : Bounds H mixed mixedD (4 * H + 1) 4 := by
  refine ⟨by positivity, by norm_num, ?_, ?_, ?_⟩
  · intro x _
    have h (i : Fin 3) := (pr i).hasFDerivAt (x := x)
    unfold mixed
    simp only [sq]
    exact (((h 0).mul (h 0)).add ((h 0).mul (h 1))).add (h 2)
  · intro x hx
    have hp : ‖pr (2 : Fin 3)‖ ≤ 1 := by
      apply ContinuousLinearMap.opNorm_le_bound _ (by norm_num)
      intro y
      rw [one_mul]
      exact norm_le_pi_norm y 2
    exact (norm_add_le _ _).trans (add_le_add ((quad_bound x).trans
      (mul_le_mul_of_nonneg_left hx (by norm_num))) hp)
  · intro x y _ _
    have he : mixedD x - mixedD y = quadD (x - y) := by
      ext
      simp [mixedD, quadD, pr]
      ring
    rw [he]
    exact quad_bound _

/-- Exact quadratic remainder including both cross terms with the history. -/
theorem square_expansion (R L U : BoxVec 1) :
    square U = square L + squareD R (U - L) +
      (U 0 - L 0) * ((U 0 - R 0) + (L 0 - R 0)) := by
  simp only [square, squareD_apply, Pi.sub_apply]
  ring

theorem mixed_expansion (R L U : BoxVec 3) :
    mixed U = mixed L + mixedD R (U - L) +
      ((U 0 - L 0) * ((U 0 - R 0) + (L 0 - R 0) + (L 1 - R 1)) +
        (U 0 - R 0) * (U 1 - L 1)) := by
  simp only [mixed, mixedD_apply, Pi.sub_apply]
  ring


def oneClass (i : ℕ) : Fin 1 → ℕ → ℤ := fun _ => singleLabel i

theorem oneClass_bound (i : ℕ) : ∀ k, bounded 1 (oneClass i k) := by
  intro _ j
  simp [oneClass, singleLabel]
  split <;> simp

/-- A verified positive contribution, common to all completions with this first label. -/
theorem first_term {l : ℕ → ℕ} {i u : ℕ} (hl : l 1 = i) (hu : 1 ≤ u) :
    (2 : ℝ) / 3 ≤ through l (singleLabel i) u := by
  have hp (m : ℕ) : 0 ≤ oddTerm l (singleLabel i) m := by
    have := aval_nonneg m
    unfold oddTerm singleLabel
    split
    · split <;> simp [*]
    · exact le_rfl
  have h := single_le_sum (s := range (u+1)) (f := oddTerm l (singleLabel i))
    (fun m _ => hp m) (mem_range.mpr (Nat.lt_succ_of_le hu))
  simpa [oddTerm, singleLabel, hl, aval, through] using h

/-- The true scalar class sum and the frozen approximation at the actual cuts. -/
theorem square_vanish (l : ℕ → ℕ) (B : Mesh) (i : ℕ) (h : ℤ) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∀ S ⊆ B.starts r,
      (∑ n ∈ S with retained B r n,
        ‖phase ((h : ℝ) * (B.b : ℝ)^n * (value l (singleLabel i))^2) -
         phase ((h : ℝ) * (B.b : ℝ)^n *
           ((through l (singleLabel i) (lower B r n))^2 +
            2 * through l (singleLabel i) (3^r - 1) *
              (through l (singleLabel i) (upper B r n) - through l (singleLabel i) (lower B r n))))‖)
         ≤ ε * 3 ^ r := by
  filter_upwards [prefix_vanish B (oneClass_bound i) (square_bounds 1) h hε] with r hr S hS
  have he := hr S hS (fun _ => l) (fun _ => fullVec l (oneClass i)) (fun _ _ _ => Or.inl rfl)
  simpa only [frozen, squareD_apply, square, Pi.sub_apply, fullVec, partialVec, oneClass] using he

theorem mixed_vanish (l : ℕ → ℕ) (B : Mesh) {c : Fin 3 → ℕ → ℤ}
    (hc : ∀ i, bounded H (c i)) (h : ℤ) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∀ S ⊆ B.starts r,
      (∑ n ∈ S with retained B r n,
        ‖phase ((h : ℝ) * (B.b : ℝ)^n * mixed (fullVec l c)) -
         phase ((h : ℝ) * (B.b : ℝ)^n * frozen l B c mixed mixedD r n)‖) ≤ ε * 3 ^ r := by
  filter_upwards [prefix_vanish B hc (mixed_bounds H) h hε] with r hr S hS
  exact hr S hS (fun _ => l) (fun _ => fullVec l c) (fun _ _ _ => Or.inl rfl)

/-- Replacing the lower value by the shell-start value can already fail with zero increment. -/
theorem intercept_control (R L : ℝ) (h : R^2 ≠ L^2) :
    L^2 + 2 * R * (L - L) ≠ R^2 + 2 * R * (L - L) := by
  simpa using Ne.symm h

end
end NormalityChecker.Phase87Nonlinear
