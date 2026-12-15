module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

/-! # Finite arrival mixtures

A law is a mass function. A further jump acts by averaging right translates.
The first two terms in the mixture are centered together at their combined mass.
The last term has a full first jump followed by an arbitrary independent displacement.
No positivity of the three weights beyond nonnegativity is needed.

The cyclic grid formulas are finite identities for equal-width cells. Identifying a
particular jump process or passing to a limiting word law is a separate step.
-/

@[expose] public section

set_option autoImplicit false
noncomputable section
open Finset

namespace NormalityChecker.Phase72Mixture

variable {G : Type*} [Fintype G]

/-- Masses with respect to counting measure. -/
structure Law (G : Type*) [Fintype G] where
  mass : G → ℝ
  nonneg : ∀ x, 0 ≤ mass x
  total : ∑ x, mass x = 1

/-- Probabilities of zero, one and at least two arrivals. -/
structure Weights where
  p0 : ℝ
  p1 : ℝ
  p2 : ℝ
  h0 : 0 ≤ p0
  h1 : 0 ≤ p1
  h2 : 0 ≤ p2
  total : p0 + p1 + p2 = 1

/-- Half the counting-measure L¹ norm, also for signed and unnormalized inputs. -/
def halfL1 (f : G → ℝ) : ℝ := (∑ x, |f x|) / 2

theorem halfL1_add_le (f g : G → ℝ) :
    halfL1 (fun x => f x + g x) ≤ halfL1 f + halfL1 g := by
  unfold halfL1
  rw [← add_div, ← sum_add_distrib]
  exact div_le_div_of_nonneg_right (sum_le_sum fun x _ => abs_add_le (f x) (g x)) (by norm_num)

theorem halfL1_scale (f : G → ℝ) {c : ℝ} (hc : 0 ≤ c) :
    halfL1 (fun x => c * f x) = c * halfL1 f := by
  simp only [halfL1, abs_mul, abs_of_nonneg hc, ← mul_sum, mul_div_assoc]

/-- Every event tests a zero-total vector with loss at most its half-L¹ norm. -/
theorem event_le_halfL1 (f : G → ℝ) (hf : ∑ x, f x = 0) (A : Finset G) :
    |∑ x ∈ A, f x| ≤ halfL1 f := by
  classical
  have hc : ∑ x ∈ Aᶜ, f x = -(∑ x ∈ A, f x) := by
    linarith [A.sum_add_sum_compl f]
  have h := abs_sum_le_sum_abs f Aᶜ
  rw [hc, abs_neg] at h
  unfold halfL1
  rw [← A.sum_add_sum_compl]
  linarith [abs_sum_le_sum_abs f A]

/-- If the signs are known, one event computes the full norm. -/
theorem halfL1_eq_event (f : G → ℝ) (hf : ∑ x, f x = 0) (A : Finset G)
    (hin : ∀ x ∈ A, 0 ≤ f x) (hout : ∀ x ∉ A, f x ≤ 0) :
    halfL1 f = ∑ x ∈ A, f x := by
  classical
  have hA : ∑ x ∈ A, |f x| = ∑ x ∈ A, f x :=
    sum_congr rfl fun x hx => abs_of_nonneg (hin x hx)
  have hC : ∑ x ∈ Aᶜ, |f x| = -(∑ x ∈ Aᶜ, f x) := by
    rw [← sum_neg_distrib]
    exact sum_congr rfl fun x hx => abs_of_nonpos (hout x (mem_compl.mp hx))
  unfold halfL1
  rw [← A.sum_add_sum_compl, hA, hC]
  linarith [A.sum_add_sum_compl f]

variable [AddGroup G]

/-- The uniform probability on the group. -/
def uniform (G : Type*) [Fintype G] [AddGroup G] : Law G where
  mass _ := (Fintype.card G : ℝ)⁻¹
  nonneg _ := by positivity
  total := by
    have hp : 0 < (Fintype.card G : ℝ) := by exact_mod_cast Fintype.card_pos
    rw [sum_const, card_univ, nsmul_eq_mul, mul_inv_cancel₀ hp.ne']

def centered (P : Law G) (x : G) : ℝ := P.mass x - (uniform G).mass x

def tv (P : Law G) : ℝ := halfL1 (centered P)

theorem sum_centered (P : Law G) : ∑ x, centered P x = 0 := by
  simp only [centered, sum_sub_distrib, P.total, (uniform G).total, sub_self]

/-- The signed averaging operator, with displacement law J. -/
def shiftAvg (f : G → ℝ) (J : Law G) (x : G) : ℝ :=
  ∑ y, J.mass y * f (x - y)

theorem sum_shiftAvg (f : G → ℝ) (J : Law G) : ∑ x, shiftAvg f J x = ∑ x, f x := by
  unfold shiftAvg
  rw [sum_comm]
  calc
    _ = ∑ y, J.mass y * ∑ x, f x := by
      refine sum_congr rfl fun y _ => ?_
      rw [← mul_sum, ← (Equiv.subRight y).sum_comp f]
      rfl
    _ = _ := by rw [← sum_mul, J.total, one_mul]

/-- Law after an independent jump. In additive notation the outcome is X + Y. -/
def conv (P J : Law G) : Law G where
  mass := shiftAvg P.mass J
  nonneg x := sum_nonneg fun y _ => mul_nonneg (J.nonneg y) (P.nonneg (x - y))
  total := (sum_shiftAvg P.mass J).trans P.total

theorem centered_conv (P J : Law G) : centered (conv P J) = shiftAvg (centered P) J := by
  funext x
  change (∑ y, J.mass y * P.mass (x - y)) - (Fintype.card G : ℝ)⁻¹ =
    ∑ y, J.mass y * (P.mass (x - y) - (Fintype.card G : ℝ)⁻¹)
  simp only [mul_sub, sum_sub_distrib, ← sum_mul, J.total, one_mul]

theorem abs_shiftAvg_le (f : G → ℝ) (J : Law G) (x : G) :
    |shiftAvg f J x| ≤ shiftAvg (fun z => |f z|) J x := by
  unfold shiftAvg
  refine (abs_sum_le_sum_abs _ _).trans ?_
  exact sum_le_sum fun y _ => by rw [abs_mul, abs_of_nonneg (J.nonneg y)]

theorem halfL1_shiftAvg_le (f : G → ℝ) (J : Law G) :
    halfL1 (shiftAvg f J) ≤ halfL1 f := by
  unfold halfL1
  apply div_le_div_of_nonneg_right _ (by norm_num)
  exact (sum_le_sum fun x _ => abs_shiftAvg_le f J x).trans_eq (sum_shiftAvg _ J)

theorem tv_conv_le (P J : Law G) : tv (conv P J) ≤ tv P := by
  unfold tv
  rw [centered_conv]
  exact halfL1_shiftAvg_le _ _

/-- Supremum contraction in pointwise form, applicable to masses or centered errors. -/
theorem shiftAvg_le {f : G → ℝ} (J : Law G) {B : ℝ} (h : ∀ x, f x ≤ B) (x : G) :
    shiftAvg f J x ≤ B := by
  calc
    _ ≤ ∑ y, J.mass y * B :=
      sum_le_sum fun y _ => mul_le_mul_of_nonneg_left (h (x - y)) (J.nonneg y)
    _ = B := by rw [← sum_mul, J.total, one_mul]

theorem abs_centered_conv_le (P J : Law G) {B : ℝ} (h : ∀ x, |centered P x| ≤ B) (x : G) :
    |centered (conv P J) x| ≤ B := by
  rw [centered_conv]
  exact (abs_shiftAvg_le _ _ _).trans (shiftAvg_le J h x)

/-- The uncentered contribution of the zero- and one-arrival cases. -/
def kept (w : Weights) (P J : Law G) (x : G) : ℝ :=
  w.p0 * P.mass x + w.p1 * (conv P J).mass x

theorem kept_nonneg (w : Weights) (P J : Law G) (x : G) : 0 ≤ kept w P J x :=
  add_nonneg (mul_nonneg w.h0 (P.nonneg x)) (mul_nonneg w.h1 ((conv P J).nonneg x))

theorem sum_kept (w : Weights) (P J : Law G) : ∑ x, kept w P J x = w.p0 + w.p1 := by
  simp only [kept, sum_add_distrib, ← mul_sum, P.total, (conv P J).total, mul_one]

/-- Center the retained terms at their own total mass. -/
def partialError (w : Weights) (P J : Law G) (x : G) : ℝ :=
  kept w P J x - (w.p0 + w.p1) * (uniform G).mass x

theorem sum_partialError (w : Weights) (P J : Law G) :
    ∑ x, partialError w P J x = 0 := by
  simp only [partialError, sum_sub_distrib, sum_kept, ← mul_sum, (uniform G).total,
    mul_one, sub_self]

/-- R is the conditional law of all displacements after the first jump in the
two-or-more case. Its effect is independent of the base and first jump. -/
def mixture (w : Weights) (P J R : Law G) : Law G where
  mass x := kept w P J x + w.p2 * (conv (conv P J) R).mass x
  nonneg x := add_nonneg (kept_nonneg w P J x)
    (mul_nonneg w.h2 ((conv (conv P J) R).nonneg x))
  total := by
    rw [sum_add_distrib, sum_kept, ← mul_sum, (conv (conv P J) R).total, mul_one, w.total]

theorem centered_mixture (w : Weights) (P J R : Law G) :
    centered (mixture w P J R) =
      fun x => partialError w P J x + w.p2 * centered (conv (conv P J) R) x := by
  funext x
  change kept w P J x + w.p2 * (conv (conv P J) R).mass x - (uniform G).mass x =
    kept w P J x - (w.p0 + w.p1) * (uniform G).mass x +
      w.p2 * ((conv (conv P J) R).mass x - (uniform G).mass x)
  rw [show w.p0 + w.p1 = 1 - w.p2 by linarith [w.total]]
  ring

/-- Jointly evaluate the zero- and one-arrival errors. The residual costs at most
its weight times the one-arrival TV, even for an arbitrary further jump law. -/
theorem tv_mixture_le (w : Weights) (P J R : Law G) :
    tv (mixture w P J R) ≤ halfL1 (partialError w P J) + w.p2 * tv (conv P J) := by
  unfold tv
  rw [centered_mixture]
  refine (halfL1_add_le _ (fun x => w.p2 * centered (conv (conv P J) R) x)).trans ?_
  rw [halfL1_scale _ w.h2]
  exact add_le_add_right (mul_le_mul_of_nonneg_left (tv_conv_le _ _) w.h2) _

/-- The symmetric estimate bounds the error of the same partial sweep from below. -/
theorem partial_le_tv_mixture_add (w : Weights) (P J R : Law G) :
    halfL1 (partialError w P J) ≤ tv (mixture w P J R) + w.p2 * tv (conv P J) := by
  let F := centered (mixture w P J R)
  let T := centered (conv (conv P J) R)
  have he : partialError w P J = fun x => F x + w.p2 * (-T x) := by
    funext x
    dsimp only [F, T]
    rw [centered_mixture]
    ring
  rw [he]
  refine (halfL1_add_le F (fun x => w.p2 * (-T x))).trans ?_
  rw [halfL1_scale (fun x => -T x) w.h2]
  have hT : halfL1 (fun x => -T x) = tv (conv (conv P J) R) := by
    simp only [halfL1, abs_neg, T, tv]
  rw [hT]
  exact add_le_add_right (mul_le_mul_of_nonneg_left (tv_conv_le _ _) w.h2) _

/-- Pointwise cap, useful when testing the signs of a centered sweep. -/
theorem mixture_mass_le (w : Weights) (P J R : Law G) {B : ℝ}
    (h : ∀ x, (conv P J).mass x ≤ B) (x : G) :
    (mixture w P J R).mass x ≤ kept w P J x + w.p2 * B :=
  add_le_add_right (mul_le_mul_of_nonneg_left (shiftAvg_le R h x) w.h2) _

/-- An event lower bound using only the retained, uncentered mass. Charge uniform
mass once on the whole event. No sign assumption or residual TV payment is needed. -/
theorem event_lower (w : Weights) (P J R : Law G) (A : Finset G) :
    (∑ x ∈ A, kept w P J x) - (∑ x ∈ A, (uniform G).mass x) ≤ tv (mixture w P J R) := by
  rw [← sum_sub_distrib]
  have h := event_le_halfL1 _ (sum_centered (mixture w P J R)) A
  refine le_trans ?_ ((le_abs_self _).trans h)
  refine sum_le_sum fun x _ => sub_le_sub
    (le_add_of_nonneg_right (mul_nonneg w.h2 ((conv (conv P J) R).nonneg x))) le_rfl

/-- Centered contribution of arbitrary submasses a of the first jump. Subtracting
the reference inside the sum centers the answer at the mass actually retained. -/
def jumpError (P : Law G) (a : G → ℝ) (x : G) : ℝ :=
  ∑ y, a y * centered P (x - y)

theorem jumpError_eq (P : Law G) (a : G → ℝ) (x : G) :
    jumpError P a x = (∑ y, a y * P.mass (x - y)) - (∑ y, a y) * (uniform G).mass x := by
  simp only [jumpError, centered, uniform, mul_sub, sum_sub_distrib, ← sum_mul]

theorem halfL1_jumpError_le (P : Law G) (a : G → ℝ) (ha : ∀ y, 0 ≤ a y) :
    halfL1 (jumpError P a) ≤ (∑ y, a y) * tv P := by
  have hsum : ∑ x, |jumpError P a x| ≤ (∑ y, a y) * ∑ z, |centered P z| := by
    calc
      _ ≤ ∑ x, ∑ y, a y * |centered P (x - y)| := by
        refine sum_le_sum fun x _ => (abs_sum_le_sum_abs _ _).trans ?_
        exact sum_le_sum fun y _ => by rw [abs_mul, abs_of_nonneg (ha y)]
      _ = _ := by
        rw [sum_comm, sum_mul]
        refine sum_congr rfl fun y _ => ?_
        rw [← mul_sum, ← (Equiv.subRight y).sum_comp (fun z => |centered P z|)]
        rfl
  unfold tv halfL1
  rw [← mul_div_assoc]
  exact div_le_div_of_nonneg_right hsum (by norm_num)

/-- Sweep only certified first-jump submasses a. The omitted mass costs at
most the base TV times that mass for each branch involving a first jump.
The inequality only needs a pointwise lower bound, even for signed a. -/
theorem tv_mixture_le_submass (w : Weights) (P J R : Law G) (a : G → ℝ)
    (hJ : ∀ y, a y ≤ J.mass y) :
    tv (mixture w P J R) ≤
      halfL1 (fun x => w.p0 * centered P x + w.p1 * jumpError P a x) +
        w.p2 * halfL1 (jumpError P a) + (w.p1 + w.p2) * (1 - ∑ y, a y) * tv P := by
  let b := fun y => J.mass y - a y
  have hb : ∀ y, 0 ≤ b y := fun y => sub_nonneg.mpr (hJ y)
  have he : centered (conv P J) = fun x => jumpError P a x + jumpError P b x := by
    funext x
    rw [centered_conv]
    simp only [shiftAvg, jumpError, b, sub_mul, sum_sub_distrib, add_sub_cancel]
  have htail := halfL1_jumpError_le P b hb
  rw [show ∑ y, b y = 1 - ∑ y, a y by simp only [b, sum_sub_distrib, J.total]] at htail
  have hfirst : tv (conv P J) ≤ halfL1 (jumpError P a) + (1 - ∑ y, a y) * tv P := by
    rw [tv, he]
    exact (halfL1_add_le _ _).trans (add_le_add_right htail _)
  let F := fun x => w.p0 * centered P x + w.p1 * jumpError P a x
  have hpart : partialError w P J = fun x => F x + w.p1 * jumpError P b x := by
    funext x
    have hx := congrFun he x
    dsimp only [centered] at hx
    dsimp only [F, partialError, kept, centered]
    rw [show (conv P J).mass x = jumpError P a x + jumpError P b x + (uniform G).mass x
      by linarith [hx]]
    ring
  refine (tv_mixture_le w P J R).trans ?_
  rw [hpart]
  have h := halfL1_add_le F (fun x => w.p1 * jumpError P b x)
  rw [halfL1_scale _ w.h1] at h
  have h1 := mul_le_mul_of_nonneg_left htail w.h1
  have h2 := mul_le_mul_of_nonneg_left hfirst w.h2
  change _ ≤ halfL1 F + _ + _
  linarith

/-- The same lower masses may be used directly in the event bound. -/
theorem event_lower_submass (w : Weights) (P J R : Law G) (a : G → ℝ)
    (hJ : ∀ y, a y ≤ J.mass y) (A : Finset G) :
    (∑ x ∈ A, (w.p0 * P.mass x + w.p1 * ∑ y, a y * P.mass (x - y))) -
      (∑ x ∈ A, (uniform G).mass x) ≤ tv (mixture w P J R) := by
  refine le_trans (sub_le_sub ?_ le_rfl) (event_lower w P J R A)
  refine sum_le_sum fun x _ => add_le_add_right (mul_le_mul_of_nonneg_left ?_ w.h1) _
  exact sum_le_sum fun y _ => mul_le_mul_of_nonneg_right (hJ y) (P.nonneg _)

section Atoms

variable {ι : Type*} [Fintype ι] [DecidableEq G]

/-- Push a finite list of weighted atoms onto the group, summing collisions. -/
def atoms (d : ι → G) (a : ι → ℝ) (ha : ∀ i, 0 ≤ a i) (ht : ∑ i, a i = 1) :
    Law G where
  mass x := ∑ i, if d i = x then a i else 0
  nonneg x := sum_nonneg fun i _ => by split <;> simp [ha i]
  total := by
    rw [sum_comm]
    simpa using ht

theorem shiftAvg_atoms (f : G → ℝ) (d : ι → G) (a : ι → ℝ)
    (ha : ∀ i, 0 ≤ a i) (ht : ∑ i, a i = 1) (x : G) :
    shiftAvg f (atoms d a ha ht) x = ∑ i, a i * f (x - d i) := by
  simp only [shiftAvg, atoms, sum_mul, ite_mul, zero_mul]
  rw [sum_comm]
  simp

end Atoms

section Boxes

variable [DecidableEq G]

/-- Uniform law on a nonempty set of cells. A disjoint union of equal-height
boxes is represented by taking A to be the union of their supports. -/
def box (A : Finset G) (hA : A.Nonempty) : Law G where
  mass x := if x ∈ A then (A.card : ℝ)⁻¹ else 0
  nonneg x := by split <;> positivity
  total := by
    have hp : 0 < (A.card : ℝ) := by exact_mod_cast card_pos.mpr hA
    rw [← sum_filter, filter_mem_eq_inter, univ_inter, sum_const, nsmul_eq_mul,
      mul_inv_cancel₀ hp.ne']

/-- When the no-jump contribution covers the reference on A and the entire
one-jump contribution is small enough off A, no sorting of endpoints is needed. -/
theorem box_partial_eq (w : Weights) (J : Law G) (A : Finset G) (hA : A.Nonempty)
    (hin : (w.p0 + w.p1) * (Fintype.card G : ℝ)⁻¹ ≤ w.p0 * (A.card : ℝ)⁻¹)
    (hout : w.p1 * (A.card : ℝ)⁻¹ ≤ (w.p0 + w.p1) * (Fintype.card G : ℝ)⁻¹) :
    halfL1 (partialError w (box A hA) J) = ∑ x ∈ A, partialError w (box A hA) J x := by
  apply halfL1_eq_event _ (sum_partialError _ _ _)
  · intro x hx
    apply sub_nonneg.mpr
    refine le_trans ?_ (le_add_of_nonneg_right (mul_nonneg w.h1 ((conv (box A hA) J).nonneg x)))
    simpa only [box, uniform, ite_eq_left hx] using hin
  · intro x hx
    have hcap : ∀ z, (box A hA).mass z ≤ (A.card : ℝ)⁻¹ := by
      intro z
      simp only [box]
      split
      · exact le_rfl
      · positivity
    apply sub_nonpos.mpr
    unfold kept
    rw [show (box A hA).mass x = 0 from ite_eq_right hx, mul_zero, zero_add]
    exact (mul_le_mul_of_nonneg_left (shiftAvg_le J hcap x) w.h1).trans hout

end Boxes

section CyclicGrid

variable {D : ℕ} [NeZero D]

/-- Half the average absolute deviation of a density constant on D cells,
each of length 1/D. The argument f gives the mass of each cell, c the
reference density (one for a full law, the kept mass for a partial law). -/
def gridNorm (f : ZMod D → ℝ) (c : ℝ) : ℝ :=
  (∑ x, |(D : ℝ) * f x - c|) / D / 2

theorem gridNorm_eq (f : ZMod D → ℝ) (c : ℝ) :
    gridNorm f c = halfL1 (fun x => f x - c * (uniform (ZMod D)).mass x) := by
  have hp : 0 < (D : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne D)
  have he (x : ZMod D) :
      |(D : ℝ) * f x - c| = (D : ℝ) * |f x - c * (uniform (ZMod D)).mass x| := by
    simp only [uniform, ZMod.card]
    rw [← abs_of_pos hp, ← abs_mul, abs_of_pos hp, mul_sub,
      mul_left_comm (D : ℝ) c, mul_inv_cancel₀ hp.ne', mul_one]
  simp only [gridNorm, he, ← mul_sum, mul_div_cancel_left₀ _ hp.ne', halfL1]


/-- Group equal-height cells by any finite segment labels. A cyclic interval
crossing zero may have one label or two. The heights H are in density units,
so each segment contributes its cell count times the absolute deviation. -/
theorem gridNorm_segments {ι : Type*} [Fintype ι] [DecidableEq ι]
    (f : ZMod D → ℝ) (c : ℝ) (segment : ZMod D → ι) (H : ι → ℝ)
    (h : ∀ x, (D : ℝ) * f x = H (segment x)) :
    gridNorm f c =
      (∑ i, ((univ.filter fun x => segment x = i).card : ℝ) * |H i - c|) / D / 2 := by
  have hseg (i : ι) : ((univ.filter fun x => segment x = i).card : ℝ) * |H i - c| =
      ∑ x, if segment x = i then |H i - c| else 0 := by
    rw [← sum_filter, sum_const, nsmul_eq_mul]
  simp only [gridNorm, hseg, h]
  rw [sum_comm]
  simp

/-- With reference equal to the total mass, positive excess alone gives the
same answer. This is the version of a sweep that discards negative heights. -/
theorem gridNorm_positive (f : ZMod D → ℝ) (c : ℝ) (hc : ∑ x, f x = c) :
    gridNorm f c = ∑ x, max (f x - c / D) 0 := by
  classical
  let F (x : ZMod D) := f x - c / D
  have hF : ∑ x, F x = 0 := by
    have hp : 0 < (D : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne D)
    simp only [F, sum_sub_distrib, hc, sum_const, card_univ, ZMod.card, nsmul_eq_mul,
      mul_div_cancel₀ _ hp.ne', sub_self]
  let A := univ.filter fun x => 0 ≤ F x
  have hin : ∀ x ∈ A, 0 ≤ F x := fun _ hx => (mem_filter.mp hx).2
  have hout : ∀ x ∉ A, F x ≤ 0 := by
    intro x hx
    exact le_of_not_ge fun h => hx (mem_filter.mpr ⟨mem_univ _, h⟩)
  have hnorm : gridNorm f c = halfL1 F := by
    rw [gridNorm_eq]
    simp only [F, uniform, ZMod.card, div_eq_mul_inv]
  rw [hnorm, halfL1_eq_event F hF A hin hout]
  unfold A
  rw [sum_filter]
  refine sum_congr rfl fun x _ => ?_
  change (if 0 ≤ F x then F x else 0) = max (F x) 0
  split
  · exact (max_eq_left ‹_›).symm
  · exact (max_eq_right (le_of_not_ge ‹_›)).symm

theorem gridNorm_mass (P : Law (ZMod D)) : gridNorm P.mass 1 = tv P := by
  simp only [gridNorm_eq, one_mul]
  rfl

/-- In density units, convolution translates the height table cyclically. -/
theorem grid_conv_height (P J : Law (ZMod D)) (x : ZMod D) :
    (D : ℝ) * (conv P J).mass x = ∑ y, J.mass y * ((D : ℝ) * P.mass (x - y)) := by
  change (D : ℝ) * (∑ y, J.mass y * P.mass (x - y)) = _
  rw [mul_sum]
  exact sum_congr rfl fun y _ => mul_left_comm _ _ _

/-- A cyclic step-function bound in the units of a cell sweep. -/
theorem grid_mixture_le (w : Weights) (P J R : Law (ZMod D)) :
    gridNorm (mixture w P J R).mass 1 ≤
      gridNorm (kept w P J) (w.p0 + w.p1) + w.p2 * gridNorm (conv P J).mass 1 := by
  rw [gridNorm_mass, gridNorm_mass, gridNorm_eq]
  exact tv_mixture_le w P J R

theorem grid_event_lower (w : Weights) (P J R : Law (ZMod D)) (A : Finset (ZMod D)) :
    (∑ x ∈ A, kept w P J x) - (A.card : ℝ) / D ≤ gridNorm (mixture w P J R).mass 1 := by
  rw [gridNorm_mass]
  simpa only [uniform, ZMod.card, sum_const, nsmul_eq_mul, div_eq_mul_inv] using
    event_lower w P J R A

end CyclicGrid

end NormalityChecker.Phase72Mixture
