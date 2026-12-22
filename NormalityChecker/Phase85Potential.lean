module

public import NormalityChecker.Correlations

@[expose] public section
set_option autoImplicit false
open Finset

namespace NormalityChecker.Phase85Potential

variable {A T : Type*}

/-- Sum over uniform children of one node, before dividing by the number of children. -/
theorem square_sum (S : Finset A) (z : ℂ) (d : A → ℂ) (hd : ∑ a ∈ S, d a = 0) :
    ∑ a ∈ S, ‖z + d a‖ ^ 2 = S.card * ‖z‖ ^ 2 + ∑ a ∈ S, ‖d a‖ ^ 2 := by
  have h (a : A) : ‖z + d a‖ ^ 2 = ‖z‖ ^ 2 + ‖d a‖ ^ 2 +
      (2 * z.re * (d a).re + 2 * z.im * (d a).im) := by
    simp only [Complex.sq_norm, Complex.normSq_apply, Complex.add_re, Complex.add_im]
    ring
  simp_rw [h]
  rw [sum_add_distrib, sum_add_distrib, sum_add_distrib, sum_const, nsmul_eq_mul,
    ← mul_sum, ← mul_sum, ← Complex.re_sum, ← Complex.im_sum, hd]
  simp

noncomputable def potential (tests : Finset T) (f : T → ℂ) :=
  ∑ t ∈ tests, ‖f t‖ ^ 2

/-- No independence between tests is required. Each increment has zero sum
over the same candidate set. -/
theorem potential_sum (S : Finset A) (tests : Finset T) (f : T → ℂ) (d : A → T → ℂ)
    (hd : ∀ t ∈ tests, ∑ a ∈ S, d a t = 0) :
    ∑ a ∈ S, potential tests (fun t => f t + d a t) =
      S.card * potential tests f + ∑ a ∈ S, potential tests (d a) := by
  unfold potential
  rw [sum_comm, mul_sum, sum_comm (s := S) (t := tests), ← sum_add_distrib]
  exact sum_congr rfl fun t ht => square_sum S (f t) (fun a => d a t) (hd t ht)

/-- A minimizing child increases the quadratic potential by at most
the number of tests times the squared bound on each forecast change. -/
theorem greedy_step (S : Finset A) (hne : S.Nonempty) (tests : Finset T)
    (f : T → ℂ) (d : A → T → ℂ) (hd : ∀ t ∈ tests, ∑ a ∈ S, d a t = 0)
    (L : ℝ) (hL : ∀ a ∈ S, ∀ t ∈ tests, ‖d a t‖ ≤ L) :
    ∃ a ∈ S, (∀ b ∈ S, potential tests (fun t => f t + d a t) ≤
      potential tests (fun t => f t + d b t)) ∧
      potential tests (fun t => f t + d a t) ≤ potential tests f + tests.card * L ^ 2 := by
  obtain ⟨a, ha, hm⟩ := S.exists_min_image (fun a => potential tests (fun t => f t + d a t)) hne
  refine ⟨a, ha, hm, ?_⟩
  have hs : 0 < (S.card : ℝ) := by exact_mod_cast card_pos.mpr hne
  apply le_of_mul_le_mul_left _ hs
  rw [mul_add, ← nsmul_eq_mul, ← sum_const]
  refine (sum_le_sum hm).trans ?_
  rw [potential_sum S tests f d hd]
  apply add_le_add_right
  rw [← nsmul_eq_mul, ← sum_const]
  refine sum_le_sum fun b hb => ?_
  unfold potential
  rw [← nsmul_eq_mul, ← sum_const]
  exact sum_le_sum fun t ht => pow_le_pow_left₀ (norm_nonneg _) (hL b hb t ht) 2

end NormalityChecker.Phase85Potential
