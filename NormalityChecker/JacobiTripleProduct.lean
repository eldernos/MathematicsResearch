module

public import NormalityChecker.EulerCubeCoverage
public import Mathlib.Combinatorics.Enumerative.Pentagonal.EulerFunction
import Mathlib.Analysis.SpecialFunctions.Log.Summable
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Analysis.Calculus.Deriv.ZPow
import Mathlib.Analysis.Calculus.SmoothSeries
import Mathlib.Analysis.Normed.Group.Tannery
import Mathlib.Tactic
import Mathlib.Analysis.Normed.Module.MultipliableUniformlyOn
import Mathlib.Order.Filter.AtTopBot.Interval

/-!
# Jacobi's triple product and the Euler product at real arguments

The internal complex-variable proofs (namespace `QseriesFormalization`) are adapted from Chapters 2–4
of the Lean formalization
[`xiangyazi24/invitation-to-qseries-lean`](https://github.com/xiangyazi24/invitation-to-qseries-lean/tree/e8c905a0f6b3e7ddcb32fefeea79f7bf51ef3b10)
(commit `e8c905a0f6b3e7ddcb32fefeea79f7bf51ef3b10`), Copyright © 2026 Xiang Huang, licensed under the
Apache License 2.0, which is reproduced at the end of this file. That formalization follows Hei-Chi
Chan, *An Invitation to q-Series* (World Scientific, 2011), Chapters 2–4. Modifications by the
MathematicsResearch contributors (2026): port to Lean 4.36 and the module system, removal of unused
material, and the new real-variable and radix specializations in the final section, which are not
part of the upstream work.

The finite q-binomial identity implies the triple product by dominated convergence.
Differentiation in the Laurent variable then gives the triangular series.
The pentagonal identity uses mathlib's independent proof.
-/

namespace NormalityChecker.JacobiTripleProduct

namespace QseriesFormalization

def triangular (n : Nat) : Nat :=
  n * (n + 1) / 2

section CommRing

variable {R : Type*} [CommRing R]

def qPochhammer (q : R) : Nat → R
  | 0 => 1
  | Nat.succ n => qPochhammer q n * (1 - q ^ (Nat.succ n))

def qPoch (a q : R) : Nat → R
  | 0 => 1
  | Nat.succ n => qPoch a q n * (1 - a * q ^ n)

@[simp] theorem qPochhammer_zero (q : R) : qPochhammer q 0 = 1 := rfl

@[simp] theorem qPochhammer_succ (q : R) (n : Nat) :
    qPochhammer q (Nat.succ n) = qPochhammer q n * (1 - q ^ (Nat.succ n)) := rfl

@[simp] theorem qPoch_zero (a q : R) : qPoch a q 0 = 1 := rfl

@[simp] theorem qPoch_succ (a q : R) (n : Nat) :
    qPoch a q (Nat.succ n) = qPoch a q n * (1 - a * q ^ n) := rfl

@[simp] theorem qPoch_q_eq_qPochhammer (q : R) (n : Nat) : qPoch q q n = qPochhammer q n := by
  induction n with
  | zero =>
      rfl
  | succ n ih =>
      rw [qPoch_succ, qPochhammer_succ, ih, pow_succ]
      ring

end CommRing

section CommSemiring

variable {R : Type*} [CommSemiring R]

def natSum (f : Nat → R) : Nat → R
  | 0 => f 0
  | Nat.succ n => natSum f n + f (Nat.succ n)

@[simp] theorem natSum_zero (f : Nat → R) : natSum f 0 = f 0 := rfl

@[simp] theorem natSum_succ (f : Nat → R) (n : Nat) :
    natSum f (Nat.succ n) = natSum f n + f (Nat.succ n) := rfl

def gaussianBinom (q : R) : Nat → Nat → R
  | 0, 0 => 1
  | 0, Nat.succ _ => 0
  | Nat.succ _, 0 => 1
  | Nat.succ n, Nat.succ k =>
      gaussianBinom q n (Nat.succ k) + q ^ (n - k) * gaussianBinom q n k

@[simp] theorem gaussianBinom_zero_right (q : R) (n : Nat) : gaussianBinom q n 0 = 1 := by
  cases n <;> rfl

@[simp] theorem gaussianBinom_zero_left_succ (q : R) (k : Nat) :
    gaussianBinom q 0 (Nat.succ k) = 0 := rfl

end CommSemiring

namespace PartI

/-! ### Symmetric partial sums and convergence of the product factors -/

namespace Ch02

section InfiniteForms

open Filter

open scoped Topology

noncomputable def jacobiInfiniteProduct (q z : ℂ) : ℂ :=
  ∏' n : ℕ+, (1 - q ^ (2 * n.val)) *
    (1 + z * q ^ (2 * n.val - 1)) *
    (1 + z⁻¹ * q ^ (2 * n.val - 1))

def jacobiProductEvenFactor (q : ℂ) (n : ℕ) : ℂ :=
  1 - q ^ (2 * (n + 1))

def jacobiProductOddFactor (q c : ℂ) (n : ℕ) : ℂ :=
  1 + c * q ^ (2 * (n + 1) - 1)

noncomputable def jacobiProductNatFactor (q z : ℂ) (n : ℕ) : ℂ :=
  jacobiProductEvenFactor q n * jacobiProductOddFactor q z n *
    jacobiProductOddFactor q z⁻¹ n

noncomputable def jacobiProductPartial (q z : ℂ) (N : ℕ) : ℂ :=
  ∏ n ∈ Finset.range N, jacobiProductNatFactor q z n

theorem jacobiProductPartial_eq_qPoch (q z : ℂ) (N : ℕ) :
    jacobiProductPartial q z N =
      qPoch (q ^ 2) (q ^ 2) N * qPoch (-(z * q)) (q ^ 2) N *
        qPoch (-(z⁻¹ * q)) (q ^ 2) N := by
  induction N with
  | zero =>
      simp [jacobiProductPartial]
  | succ N ih =>
      rw [jacobiProductPartial, Finset.prod_range_succ]
      change jacobiProductPartial q z N * jacobiProductNatFactor q z N =
        qPoch (q ^ 2) (q ^ 2) (N + 1) * qPoch (-(z * q)) (q ^ 2) (N + 1) *
          qPoch (-(z⁻¹ * q)) (q ^ 2) (N + 1)
      rw [ih]
      have heven : q ^ 2 * (q ^ 2) ^ N = q ^ (2 * (N + 1)) := by
        rw [show q ^ 2 * (q ^ 2) ^ N = (q ^ 2) ^ (N + 1) by
          rw [pow_succ]
          ring]
        rw [pow_mul]
      have hodd : z * q * (q ^ 2) ^ N = z * q ^ (2 * (N + 1) - 1) := by
        rw [show z * q * (q ^ 2) ^ N = z * (q * (q ^ 2) ^ N) by ring]
        rw [show q * (q ^ 2) ^ N = q ^ (2 * (N + 1) - 1) by
          rw [show 2 * (N + 1) - 1 = 1 + 2 * N by omega]
          rw [pow_add, pow_mul]
          simp]
      have hoddInv : z⁻¹ * q * (q ^ 2) ^ N = z⁻¹ * q ^ (2 * (N + 1) - 1) := by
        rw [show z⁻¹ * q * (q ^ 2) ^ N = z⁻¹ * (q * (q ^ 2) ^ N) by ring]
        rw [show q * (q ^ 2) ^ N = q ^ (2 * (N + 1) - 1) by
          rw [show 2 * (N + 1) - 1 = 1 + 2 * N by omega]
          rw [pow_add, pow_mul]
          simp]
      simp [jacobiProductNatFactor, jacobiProductEvenFactor, jacobiProductOddFactor,
        heven, hodd, hoddInv]
      ring

theorem jacobiInfiniteProduct_eq_tprod_natFactor (q z : ℂ) :
    jacobiInfiniteProduct q z = ∏' n : ℕ, jacobiProductNatFactor q z n := by
  rw [jacobiInfiniteProduct]
  rw [tprod_pnat_eq_tprod_succ (f := fun m : ℕ => (1 - q ^ (2 * m)) *
    (1 + z * q ^ (2 * m - 1)) * (1 + z⁻¹ * q ^ (2 * m - 1)))]
  simp [jacobiProductNatFactor, jacobiProductEvenFactor, jacobiProductOddFactor]

noncomputable def jacobiInfiniteSeries (q z : ℂ) : ℂ :=
  ∑' n : ℤ, z ^ n * q ^ (n ^ 2)

noncomputable def jacobiSeriesSymmetricPartial (q z : ℂ) (N : ℕ) : ℂ :=
  ∑ n ∈ Finset.Icc (-(N : ℤ)) (N : ℤ), z ^ n * q ^ (n ^ 2)

noncomputable def jacobiSeriesSymmetricPairTerm (q z : ℂ) (n : ℕ) : ℂ :=
  z ^ (-(((n + 1 : ℕ) : ℤ))) * q ^ ((-(((n + 1 : ℕ) : ℤ))) ^ 2) +
    z ^ (((n + 1 : ℕ) : ℤ)) * q ^ ((((n + 1 : ℕ) : ℤ)) ^ 2)

noncomputable def jacobiSeriesSymmetricPairNormMajorant (q z : ℂ) (n : ℕ) : ℝ :=
  ‖z ^ (-(((n + 1 : ℕ) : ℤ))) * q ^ ((-(((n + 1 : ℕ) : ℤ))) ^ 2)‖ +
    ‖z ^ (((n + 1 : ℕ) : ℤ)) * q ^ ((((n + 1 : ℕ) : ℤ)) ^ 2)‖

noncomputable def jacobiSeriesSymmetricPairPartial (q z : ℂ) (N : ℕ) : ℂ :=
  ∑ n ∈ Finset.range N, jacobiSeriesSymmetricPairTerm q z n

@[simp] theorem jacobiSeriesSymmetricPartial_zero (q z : ℂ) :
    jacobiSeriesSymmetricPartial q z 0 = 1 := by
  simp [jacobiSeriesSymmetricPartial]

theorem jacobiSeriesSymmetricPartial_succ (q z : ℂ) (N : ℕ) :
    jacobiSeriesSymmetricPartial q z (N + 1) =
      jacobiSeriesSymmetricPartial q z N + jacobiSeriesSymmetricPairTerm q z N := by
  simp only [jacobiSeriesSymmetricPartial, jacobiSeriesSymmetricPairTerm]
  norm_num only [Int.natCast_add, Int.natCast_one]
  rw [Finset.Icc_succ_succ N N]
  have hdisj : Disjoint (Finset.Icc (-(N : ℤ)) (N : ℤ))
      ({-((N : ℤ) + 1), (N : ℤ) + 1} : Finset ℤ) := by
    rw [Finset.disjoint_iff_ne]
    intro a ha b hb
    simp [Finset.mem_Icc] at ha hb
    rcases hb with hb | hb <;> omega
  rw [Finset.sum_union hdisj]
  rw [Finset.sum_pair (by omega)]

theorem jacobiSeriesSymmetricPartial_eq_one_add_pairPartial (q z : ℂ) (N : ℕ) :
    jacobiSeriesSymmetricPartial q z N =
      1 + jacobiSeriesSymmetricPairPartial q z N := by
  induction N with
  | zero =>
      simp [jacobiSeriesSymmetricPairPartial]
  | succ N ih =>
      rw [jacobiSeriesSymmetricPartial_succ, ih]
      simp [jacobiSeriesSymmetricPairPartial, Finset.sum_range_succ]
      ring

theorem summable_jacobiSeries_nat (q z : ℂ) (hq : ‖q‖ < 1) :
    Summable fun n : ℕ => z ^ n * q ^ (n * n) := by
  refine Summable.of_norm_bounded_eventually (g := fun n : ℕ => ((1 / 2 : ℝ) ^ n))
    ?hgeom ?hbound
  · exact summable_geometric_of_norm_lt_one (by norm_num : ‖(1 / 2 : ℝ)‖ < 1)
  · have hqpow : Tendsto (fun n : ℕ => ‖q‖ ^ n) atTop (𝓝 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one (norm_nonneg q) hq
    have hscale : Tendsto (fun n : ℕ => ‖z‖ * ‖q‖ ^ n) atTop (𝓝 0) := by
      simpa using (tendsto_const_nhds.mul hqpow :
        Tendsto (fun n : ℕ => ‖z‖ * ‖q‖ ^ n) atTop (𝓝 (‖z‖ * 0)))
    have hev_atTop : ∀ᶠ n : ℕ in atTop, ‖z‖ * ‖q‖ ^ n ≤ (1 / 2 : ℝ) :=
      hscale.eventually (eventually_le_nhds (by norm_num : (0 : ℝ) < 1 / 2))
    have hev : ∀ᶠ n : ℕ in cofinite, ‖z‖ * ‖q‖ ^ n ≤ (1 / 2 : ℝ) := by
      rw [Filter.eventually_cofinite]
      rcases Filter.eventually_atTop.mp hev_atTop with ⟨N, hN⟩
      refine (Set.finite_lt_nat N).subset ?_
      intro n hn
      simp only [Set.mem_ofPred_eq] at hn ⊢
      by_contra hlt
      exact hn (hN n (le_of_not_gt hlt))
    filter_upwards [hev] with n hn
    have hbase_nonneg : 0 ≤ ‖z‖ * ‖q‖ ^ n :=
      mul_nonneg (norm_nonneg z) (pow_nonneg (norm_nonneg q) n)
    have hnorm : ‖z ^ n * q ^ (n * n)‖ = (‖z‖ * ‖q‖ ^ n) ^ n := by
      rw [norm_mul, norm_pow, norm_pow, pow_mul, mul_pow]
    rw [hnorm]
    exact pow_le_pow_left₀ hbase_nonneg hn n

theorem summable_jacobiInfiniteSeries_terms (q z : ℂ) (hq : ‖q‖ < 1) :
    Summable fun n : ℤ => z ^ n * q ^ (n ^ 2) := by
  rw [summable_int_iff_summable_nat_and_neg]
  constructor
  · exact (summable_jacobiSeries_nat q z hq).congr fun n => by
      have hsq : ((n : ℤ) ^ 2) = ((n * n : ℕ) : ℤ) := by
        norm_num [sq, Int.natCast_mul]
      rw [zpow_natCast, hsq, zpow_natCast]
  · exact (summable_jacobiSeries_nat q z⁻¹ hq).congr fun n => by
      have hsq : (-(n : ℤ)) ^ 2 = ((n * n : ℕ) : ℤ) := by
        norm_num [sq, Int.natCast_mul]
      rw [hsq, zpow_natCast]
      simp [zpow_neg, zpow_natCast, inv_pow]

theorem summable_norm_mul_geometric_complex (c r : ℂ) (hr : ‖r‖ < 1) :
    Summable fun n : ℕ => ‖c * r ^ n‖ := by
  exact summable_norm_iff.mpr ((summable_geometric_of_norm_lt_one hr).mul_left c)

private theorem summable_norm_jacobiProduct_first_tail (q : ℂ) (hq : ‖q‖ < 1) :
    Summable fun k : ℕ => ‖-q ^ (2 * (k + 1))‖ := by
  have hq2 : ‖q ^ 2‖ < 1 := by
    rw [norm_pow]
    exact pow_lt_one₀ (norm_nonneg q) hq (by norm_num)
  have h := summable_norm_mul_geometric_complex (-(q ^ 2)) (q ^ 2) hq2
  refine h.congr fun k => ?_
  congr 1
  rw [show -q ^ 2 * (q ^ 2) ^ k = -((q ^ 2) ^ (k + 1)) by
    rw [pow_succ]
    ring]
  rw [pow_mul]

private theorem summable_norm_jacobiProduct_odd_tail (q c : ℂ) (hq : ‖q‖ < 1) :
    Summable fun k : ℕ => ‖c * q ^ (2 * (k + 1) - 1)‖ := by
  have hq2 : ‖q ^ 2‖ < 1 := by
    rw [norm_pow]
    exact pow_lt_one₀ (norm_nonneg q) hq (by norm_num)
  have h := summable_norm_mul_geometric_complex (c * q) (q ^ 2) hq2
  refine h.congr fun k => ?_
  congr 1
  have hexp : 2 * (k + 1) - 1 = 2 * k + 1 := by omega
  rw [hexp]
  rw [show c * q * (q ^ 2) ^ k = c * q ^ (2 * k + 1) by
    have hqpow : q * (q ^ 2) ^ k = q ^ (2 * k + 1) := by
      rw [← pow_mul]
      rw [show 2 * k + 1 = 1 + 2 * k by omega, pow_add]
      simp
    rw [show c * q * (q ^ 2) ^ k = c * (q * (q ^ 2) ^ k) by ring, hqpow]]

theorem multipliable_jacobiProductEvenFactor (q : ℂ) (hq : ‖q‖ < 1) :
    Multipliable fun n : ℕ => jacobiProductEvenFactor q n := by
  have h := multipliable_one_add_of_summable (summable_norm_jacobiProduct_first_tail q hq)
  simpa [jacobiProductEvenFactor, sub_eq_add_neg] using h

theorem jacobiProductEvenFactor_ne_zero (q : ℂ) (hq : ‖q‖ < 1) (n : ℕ) :
    jacobiProductEvenFactor q n ≠ 0 := by
  intro hzero
  have hqpow_lt : ‖q ^ (2 * (n + 1))‖ < 1 := by
    rw [norm_pow]
    exact pow_lt_one₀ (norm_nonneg q) hq (by omega)
  have h_eq : q ^ (2 * (n + 1)) = 1 := by
    have hzero' : 1 - q ^ (2 * (n + 1)) = 0 := by
      simpa [jacobiProductEvenFactor] using hzero
    linear_combination -hzero'
  rw [h_eq, norm_one] at hqpow_lt
  norm_num at hqpow_lt

theorem qPochhammer_qsq_eq_jacobiProductEvenPartial (q : ℂ) (N : ℕ) :
    qPochhammer (q ^ 2) N =
      ∏ n ∈ Finset.range N, jacobiProductEvenFactor q n := by
  induction N with
  | zero =>
      simp [jacobiProductEvenFactor]
  | succ N ih =>
      rw [qPochhammer_succ, Finset.prod_range_succ, ← ih]
      congr 1
      simp [jacobiProductEvenFactor]
      rw [pow_mul]

theorem tendsto_qPoch_qsq (q : ℂ) (hq : ‖q‖ < 1) :
    Tendsto (fun N : ℕ => qPoch (q ^ 2) (q ^ 2) N) atTop
      (𝓝 (∏' n : ℕ, jacobiProductEvenFactor q n)) := by
  have h := (multipliable_jacobiProductEvenFactor q hq).tendsto_prod_tprod_nat
  simpa [qPochhammer_qsq_eq_jacobiProductEvenPartial] using h

theorem tprod_jacobiProductEvenFactor_ne_zero (q : ℂ) (hq : ‖q‖ < 1) :
    (∏' n : ℕ, jacobiProductEvenFactor q n) ≠ 0 := by
  refine tprod_one_add_ne_zero_of_summable (f := fun n : ℕ => -q ^ (2 * (n + 1))) ?_ ?_
  · intro n
    simpa [jacobiProductEvenFactor, sub_eq_add_neg] using
      jacobiProductEvenFactor_ne_zero q hq n
  · simpa using summable_norm_jacobiProduct_first_tail q hq

theorem multipliable_jacobiProductOddFactor (q c : ℂ) (hq : ‖q‖ < 1) :
    Multipliable fun n : ℕ => jacobiProductOddFactor q c n := by
  have h := multipliable_one_add_of_summable (summable_norm_jacobiProduct_odd_tail q c hq)
  simpa [jacobiProductOddFactor] using h

theorem multipliable_jacobiProductNatFactor (q z : ℂ) (hq : ‖q‖ < 1) :
    Multipliable fun n : ℕ => jacobiProductNatFactor q z n := by
  have h0 := multipliable_jacobiProductEvenFactor q hq
  have h1 := multipliable_jacobiProductOddFactor q z hq
  have h2 := multipliable_jacobiProductOddFactor q z⁻¹ hq
  exact ((h0.mul h1).mul h2).congr fun n => by
    simp [jacobiProductNatFactor, mul_assoc]

theorem hasProd_jacobiProductNatFactor (q z : ℂ) (hq : ‖q‖ < 1) :
    HasProd (fun n : ℕ => jacobiProductNatFactor q z n) (jacobiInfiniteProduct q z) := by
  have h := (multipliable_jacobiProductNatFactor q z hq).hasProd
  rw [jacobiInfiniteProduct_eq_tprod_natFactor q z]
  exact h

theorem tendsto_jacobiProductPartial (q z : ℂ) (hq : ‖q‖ < 1) :
    Tendsto (fun N : ℕ => jacobiProductPartial q z N) atTop
      (𝓝 (jacobiInfiniteProduct q z)) := by
  have h := (hasProd_jacobiProductNatFactor q z hq).tendsto_prod_nat
  simpa [jacobiProductPartial] using h

theorem hasSum_jacobiInfiniteSeries_terms (q z : ℂ) (hq : ‖q‖ < 1) :
    HasSum (fun n : ℤ => z ^ n * q ^ (n ^ 2)) (jacobiInfiniteSeries q z) :=
  (summable_jacobiInfiniteSeries_terms q z hq).hasSum

theorem tendsto_jacobiSeriesSymmetricPartial (q z : ℂ) (hq : ‖q‖ < 1) :
    Tendsto (fun N : ℕ => jacobiSeriesSymmetricPartial q z N) atTop
      (𝓝 (jacobiInfiniteSeries q z)) := by
  have hsum := hasSum_jacobiInfiniteSeries_terms q z hq
  exact hsum.comp Finset.tendsto_Icc_neg


theorem tendsto_jacobiSeriesSymmetricPairPartial (q z : ℂ) (hq : ‖q‖ < 1) :
    Tendsto (fun N : ℕ => jacobiSeriesSymmetricPairPartial q z N) atTop
      (𝓝 (jacobiInfiniteSeries q z - 1)) := by
  have h : Tendsto (fun N : ℕ => jacobiSeriesSymmetricPartial q z N - (1 : ℂ)) atTop
      (𝓝 (jacobiInfiniteSeries q z - 1)) :=
    (tendsto_jacobiSeriesSymmetricPartial q z hq).sub tendsto_const_nhds
  have hcongr : (fun N : ℕ => jacobiSeriesSymmetricPartial q z N - 1) =
      fun N : ℕ => jacobiSeriesSymmetricPairPartial q z N := by
    funext N
    rw [jacobiSeriesSymmetricPartial_eq_one_add_pairPartial]
    ring
  simpa [hcongr] using h

theorem summable_jacobiSeriesSymmetricPairTerm_neg (q z : ℂ) (hq : ‖q‖ < 1) :
    Summable fun n : ℕ =>
      z ^ (-(((n + 1 : ℕ) : ℤ))) * q ^ ((-(((n + 1 : ℕ) : ℤ))) ^ 2) := by
  have h := (summable_nat_add_iff 1).mpr (summable_jacobiSeries_nat q z⁻¹ hq)
  refine h.congr fun n => ?_
  rw [← zpow_natCast (z⁻¹) (n + 1), inv_zpow']
  rw [show ((n + 1) * (n + 1)) = (n + 1) ^ 2 by ring]
  rw [← zpow_natCast q ((n + 1) ^ 2)]
  rw [show ((-(((n + 1 : ℕ) : ℤ))) ^ 2) = (((n + 1) ^ 2 : ℕ) : ℤ) by
    norm_num [sq, Int.natCast_mul]
    ring]

theorem summable_jacobiSeriesSymmetricPairTerm_pos (q z : ℂ) (hq : ‖q‖ < 1) :
    Summable fun n : ℕ =>
      z ^ (((n + 1 : ℕ) : ℤ)) * q ^ ((((n + 1 : ℕ) : ℤ)) ^ 2) := by
  have h := (summable_nat_add_iff 1).mpr (summable_jacobiSeries_nat q z hq)
  refine h.congr fun n => ?_
  rw [← zpow_natCast z (n + 1)]
  rw [show ((n + 1) * (n + 1)) = (n + 1) ^ 2 by ring]
  rw [← zpow_natCast q ((n + 1) ^ 2)]
  rw [show ((((n + 1 : ℕ) : ℤ)) ^ 2) = (((n + 1) ^ 2 : ℕ) : ℤ) by
    norm_num [sq, Int.natCast_mul]]

theorem summable_jacobiSeriesSymmetricPairTerm (q z : ℂ) (hq : ‖q‖ < 1) :
    Summable fun n : ℕ => jacobiSeriesSymmetricPairTerm q z n := by
  have hneg := summable_jacobiSeriesSymmetricPairTerm_neg q z hq
  have hpos := summable_jacobiSeriesSymmetricPairTerm_pos q z hq
  simpa [jacobiSeriesSymmetricPairTerm] using hneg.add hpos

theorem summable_jacobiSeriesSymmetricPairNormMajorant (q z : ℂ) (hq : ‖q‖ < 1) :
    Summable fun n : ℕ => jacobiSeriesSymmetricPairNormMajorant q z n := by
  have hneg := (summable_jacobiSeriesSymmetricPairTerm_neg q z hq).norm
  have hpos := (summable_jacobiSeriesSymmetricPairTerm_pos q z hq).norm
  simpa [jacobiSeriesSymmetricPairNormMajorant] using hneg.add hpos

theorem hasSum_jacobiSeriesSymmetricPairTerm (q z : ℂ) (hq : ‖q‖ < 1) :
    HasSum (fun n : ℕ => jacobiSeriesSymmetricPairTerm q z n)
      (jacobiInfiniteSeries q z - 1) := by
  have hsumm := summable_jacobiSeriesSymmetricPairTerm q z hq
  exact (hsumm.hasSum_iff_tendsto_nat).mpr (by
    simpa [jacobiSeriesSymmetricPairPartial] using
      tendsto_jacobiSeriesSymmetricPairPartial q z hq)

theorem hasSum_jacobiSeriesSymmetricPairTerm_tail (q z : ℂ) (hq : ‖q‖ < 1) (M : ℕ) :
    HasSum (fun n : ℕ => jacobiSeriesSymmetricPairTerm q z (n + M))
      (jacobiInfiniteSeries q z - jacobiSeriesSymmetricPartial q z M) := by
  have hfull := hasSum_jacobiSeriesSymmetricPairTerm q z hq
  have htail :
      HasSum (fun n : ℕ => jacobiSeriesSymmetricPairTerm q z (n + M))
        ((jacobiInfiniteSeries q z - 1) -
          ∑ n ∈ Finset.range M, jacobiSeriesSymmetricPairTerm q z n) :=
    (hasSum_nat_add_iff' M).mpr hfull
  convert htail using 1
  rw [jacobiSeriesSymmetricPartial_eq_one_add_pairPartial]
  simp [jacobiSeriesSymmetricPairPartial]
  ring

theorem tsum_jacobiSeriesSymmetricPairTerm_tail (q z : ℂ) (hq : ‖q‖ < 1) (M : ℕ) :
    (∑' n : ℕ, jacobiSeriesSymmetricPairTerm q z (n + M)) =
      jacobiInfiniteSeries q z - jacobiSeriesSymmetricPartial q z M :=
  (hasSum_jacobiSeriesSymmetricPairTerm_tail q z hq M).tsum_eq

private theorem jacobiInfiniteProduct_zero_factor (z : ℂ) (n : ℕ+) :
    (1 - (0 : ℂ) ^ (2 * n.val)) *
      (1 + z * (0 : ℂ) ^ (2 * n.val - 1)) *
      (1 + z⁻¹ * (0 : ℂ) ^ (2 * n.val - 1)) = 1 := by
  have hnpos : 0 < n.val := n.property
  have heven : 2 * n.val ≠ 0 := by omega
  have hodd : 2 * n.val - 1 ≠ 0 := by omega
  simp [heven, hodd]

theorem jacobiInfiniteProduct_zero (z : ℂ) : jacobiInfiniteProduct 0 z = 1 := by
  rw [jacobiInfiniteProduct]
  rw [show (fun n : ℕ+ => (1 - (0 : ℂ) ^ (2 * n.val)) *
      (1 + z * (0 : ℂ) ^ (2 * n.val - 1)) *
      (1 + z⁻¹ * (0 : ℂ) ^ (2 * n.val - 1))) = (fun _ : ℕ+ => (1 : ℂ)) by
    funext n
    exact jacobiInfiniteProduct_zero_factor z n]
  exact tprod_one

theorem jacobiInfiniteSeries_zero (z : ℂ) : jacobiInfiniteSeries 0 z = 1 := by
  rw [jacobiInfiniteSeries]
  rw [tsum_eq_single (0 : ℤ)]
  · simp
  · intro n hn
    have hs : n ^ 2 ≠ 0 := pow_ne_zero 2 hn
    rw [zero_zpow (n ^ 2) hs]
    simp

theorem jacobiTripleProduct_q_zero (z : ℂ) :
    jacobiInfiniteProduct 0 z = jacobiInfiniteSeries 0 z := by
  rw [jacobiInfiniteProduct_zero, jacobiInfiniteSeries_zero]

end InfiniteForms

end Ch02

/-! ### The finite q-binomial theorem and Gaussian coefficients -/

namespace Ch03

section CommSemiring

variable {R : Type*} [CommSemiring R]

def qBinomialLHS (q x : R) : Nat → R
  | 0 => 1
  | Nat.succ n => qBinomialLHS q x n * (1 + x * q ^ n)

def qBinomialTerm (q x : R) (n k : Nat) : R :=
  gaussianBinom q n k * q ^ (k * (k - 1) / 2) * x ^ k

def qBinomialRHS (q x : R) (n : Nat) : R :=
  natSum (fun k => qBinomialTerm q x n k) n

@[simp] theorem qBinomialLHS_zero (q x : R) : qBinomialLHS q x 0 = 1 := rfl

@[simp] theorem qBinomialRHS_zero (q x : R) : qBinomialRHS q x 0 = 1 := by
  simp [qBinomialRHS, qBinomialTerm]

lemma natSum_congr_le {f g : Nat → R} :
    ∀ n, (∀ k, k ≤ n → f k = g k) → natSum f n = natSum g n
  | 0, h => by simp [h 0 (by omega)]
  | Nat.succ n, h => by
      rw [natSum_succ, natSum_succ]
      rw [natSum_congr_le n (fun k hk => h k (by omega))]
      rw [h (Nat.succ n) (by omega)]

lemma natSum_add (f g : Nat → R) :
    ∀ n, natSum (fun k => f k + g k) n = natSum f n + natSum g n
  | 0 => by simp
  | Nat.succ n => by
      rw [natSum_succ, natSum_succ, natSum_succ, natSum_add f g n]
      ring

lemma natSum_mul_right (f : Nat → R) (a : R) :
    ∀ n, natSum (fun k => f k * a) n = natSum f n * a
  | 0 => by simp
  | Nat.succ n => by
      rw [natSum_succ, natSum_succ, natSum_mul_right f a n]
      ring

lemma natSum_mul_left (a : R) (f : Nat → R) :
    ∀ n, natSum (fun k => a * f k) n = a * natSum f n
  | 0 => by simp
  | Nat.succ n => by
      rw [natSum_succ, natSum_succ, natSum_mul_left a f n]
      ring

theorem natSum_eq_sum_range (f : ℕ → R) (N : ℕ) :
    natSum f N = ∑ n ∈ Finset.range (N + 1), f n := by
  induction N with
  | zero =>
      simp [natSum]
  | succ N ih =>
      rw [natSum_succ, ih]
      simp [Finset.sum_range_succ, Nat.add_assoc]

lemma natSum_succ_shift (f : Nat → R) :
    ∀ n, natSum f (Nat.succ n) = f 0 + natSum (fun k => f (Nat.succ k)) n
  | 0 => by simp
  | Nat.succ n => by
      rw [natSum_succ, natSum_succ_shift f n, natSum_succ]
      ring

@[simp] lemma gaussianBinom_eq_zero_of_lt (q : R) :
    ∀ {n k : Nat}, n < k → gaussianBinom q n k = 0
  | 0, 0, h => by omega
  | 0, Nat.succ k, _ => by rfl
  | Nat.succ n, 0, h => by omega
  | Nat.succ n, Nat.succ k, h => by
      simp [gaussianBinom, gaussianBinom_eq_zero_of_lt q (n := n) (k := Nat.succ k) (by omega),
        gaussianBinom_eq_zero_of_lt q (n := n) (k := k) (by omega)]

@[simp] lemma gaussianBinom_self (q : R) :
    ∀ n : Nat, gaussianBinom q n n = 1
  | 0 => by simp
  | Nat.succ n => by
      simp [gaussianBinom, gaussianBinom_self q n]

lemma qBinomialTerm_zero (q x : R) (n : Nat) :
    qBinomialTerm q x n 0 = 1 := by
  simp [qBinomialTerm]

lemma qBinomialTerm_succ_row_succ (q x : R) (n k : Nat) :
    qBinomialTerm q x (Nat.succ n) (Nat.succ k) =
      gaussianBinom q n (Nat.succ k) * q ^ ((Nat.succ k) * k / 2) * x ^ Nat.succ k +
        (q ^ (n - k) * gaussianBinom q n k) * q ^ ((Nat.succ k) * k / 2) *
          x ^ Nat.succ k := by
  simp [qBinomialTerm, gaussianBinom, Nat.succ_eq_add_one]
  ring

lemma qBinomialTerm_succ_eq_shift_part (q x : R) (n k : Nat) :
    gaussianBinom q n (Nat.succ k) * q ^ ((Nat.succ k) * k / 2) * x ^ Nat.succ k =
      qBinomialTerm q x n (Nat.succ k) := by
  simp [qBinomialTerm]

lemma qBinomialTerm_mul_part (q x : R) (n k : Nat) (hk : k ≤ n) :
    (q ^ (n - k) * gaussianBinom q n k) * q ^ ((Nat.succ k) * k / 2) * x ^ Nat.succ k =
      qBinomialTerm q x n k * (x * q ^ n) := by
  have htri : (Nat.succ k) * k / 2 = k * (k - 1) / 2 + k := by
    simpa [Nat.succ_eq_add_one] using Nat.triangle_succ k
  simp [qBinomialTerm, pow_succ, htri]
  rw [pow_add]
  have hn : n - k + k = n := Nat.sub_add_cancel hk
  calc
    q ^ (n - k) * gaussianBinom q n k * (q ^ (k * (k - 1) / 2) * q ^ k) *
          (x ^ k * x) =
        gaussianBinom q n k * q ^ (k * (k - 1) / 2) * x ^ k *
          (x * (q ^ (n - k) * q ^ k)) := by
      ring
    _ = gaussianBinom q n k * q ^ (k * (k - 1) / 2) * x ^ k * (x * q ^ n) := by
      rw [← pow_add, hn]

lemma qBinomialRHS_eq_one_add_shift (q x : R) :
    ∀ n : Nat,
      qBinomialRHS q x n =
        1 + natSum (fun k => qBinomialTerm q x n (Nat.succ k)) n
  | 0 => by
      simp [qBinomialRHS, qBinomialTerm]
  | Nat.succ n => by
      rw [qBinomialRHS, natSum_succ_shift]
      simp [qBinomialTerm]

lemma qBinomialRHS_succ_eq_one_add_shift (q x : R) (n : Nat) :
    qBinomialRHS q x (Nat.succ n) =
      1 + natSum (fun k => qBinomialTerm q x (Nat.succ n) (Nat.succ k)) n := by
  rw [qBinomialRHS, natSum_succ_shift]
  simp [qBinomialTerm_zero]

lemma natSum_shift_qBinomialTerm_eq_tail (q x : R) (n : Nat) :
    natSum (fun k => qBinomialTerm q x n (Nat.succ k)) n =
      natSum (fun k =>
        gaussianBinom q n (Nat.succ k) * q ^ ((Nat.succ k) * k / 2) * x ^ Nat.succ k) n := by
  exact natSum_congr_le n (fun k _ => by rw [qBinomialTerm_succ_eq_shift_part])

lemma qBinomialRHS_succ (q x : R) (n : Nat) :
    qBinomialRHS q x (Nat.succ n) = qBinomialRHS q x n * (1 + x * q ^ n) := by
  rw [qBinomialRHS_succ_eq_one_add_shift q x n]
  rw [natSum_congr_le n (fun k _ => qBinomialTerm_succ_row_succ q x n k)]
  rw [natSum_add]
  rw [← natSum_shift_qBinomialTerm_eq_tail q x n]
  rw [natSum_congr_le n (fun k hk => qBinomialTerm_mul_part q x n k hk)]
  rw [natSum_mul_right]
  change
    1 + (natSum (fun k => qBinomialTerm q x n (Nat.succ k)) n +
      qBinomialRHS q x n * (x * q ^ n)) =
        qBinomialRHS q x n * (1 + x * q ^ n)
  rw [qBinomialRHS_eq_one_add_shift q x n]
  ring

theorem finiteQBinomialTheorem (q x : R) (n : Nat) :
    qBinomialLHS q x n = qBinomialRHS q x n := by
  induction n with
  | zero =>
      simp
  | succ n ih =>
      rw [qBinomialLHS, qBinomialRHS_succ, ih]

end CommSemiring

section CommRing

variable {R : Type*} [CommRing R]

lemma qPochhammer_eq_pred_mul (q : R) {n : Nat} (hn : 0 < n) :
    qPochhammer q n = qPochhammer q (n - 1) * (1 - q ^ n) := by
  cases n with
  | zero => omega
  | succ n =>
      simp

theorem gaussianBinom_mul_qPochhammer_eq (q : R) :
    ∀ n m, m ≤ n →
      gaussianBinom q n m * qPochhammer q m * qPochhammer q (n - m) =
        qPochhammer q n
  | 0, m, hm => by
      have : m = 0 := by omega
      subst m
      simp
  | Nat.succ n, 0, _ => by
      simp
  | Nat.succ n, Nat.succ k, hkm => by
      rcases Nat.eq_or_lt_of_le (Nat.le_of_succ_le_succ hkm) with hk_eq | hk_lt
      · subst k
        simp [gaussianBinom_self]
      · have hskn : Nat.succ k ≤ n := by omega
        have hkn : k ≤ n := by omega
        have hleft := gaussianBinom_mul_qPochhammer_eq q n (Nat.succ k) hskn
        have hright := gaussianBinom_mul_qPochhammer_eq q n k hkn
        have hsub_succ : Nat.succ n - Nat.succ k = n - k := by omega
        have hsub_pred : n - Nat.succ k = n - k - 1 := by omega
        have hpoch_tail :
            qPochhammer q (n - k) =
              qPochhammer q (n - Nat.succ k) * (1 - q ^ (n - k)) := by
          rw [qPochhammer_eq_pred_mul q (n := n - k) (by omega)]
          rw [hsub_pred]
        have hpow :
            q ^ (n - k) * q ^ Nat.succ k = q ^ Nat.succ n := by
          rw [← pow_add]
          congr 1
          omega
        simp only [gaussianBinom, hsub_succ, qPochhammer_succ]
        rw [hpoch_tail]
        calc
          (gaussianBinom q n (Nat.succ k) + q ^ (n - k) * gaussianBinom q n k) *
                (qPochhammer q k * (1 - q ^ Nat.succ k)) *
                (qPochhammer q (n - Nat.succ k) * (1 - q ^ (n - k))) =
              (gaussianBinom q n (Nat.succ k) * qPochhammer q (Nat.succ k) *
                    qPochhammer q (n - Nat.succ k)) * (1 - q ^ (n - k)) +
                q ^ (n - k) *
                  (gaussianBinom q n k * qPochhammer q k * qPochhammer q (n - k)) *
                  (1 - q ^ Nat.succ k) := by
            rw [qPochhammer_succ, hpoch_tail]
            ring
          _ = qPochhammer q n * (1 - q ^ (n - k)) +
                q ^ (n - k) * qPochhammer q n * (1 - q ^ Nat.succ k) := by
            rw [hleft, hright]
          _ = qPochhammer q n * (1 - q ^ Nat.succ n) := by
            calc
              qPochhammer q n * (1 - q ^ (n - k)) +
                    q ^ (n - k) * qPochhammer q n * (1 - q ^ Nat.succ k) =
                  qPochhammer q n * (1 - q ^ (n - k) * q ^ Nat.succ k) := by
                ring
              _ = qPochhammer q n * (1 - q ^ Nat.succ n) := by
                rw [hpow]
          _ = qPochhammer q (Nat.succ n) := by
            rw [qPochhammer_succ]

theorem gaussianBinom_center_add_mul_qPochhammer_eq (q : R) (n r : Nat) (hr : r ≤ n) :
    gaussianBinom q (2 * n) (n + r) * qPochhammer q (n + r) *
        qPochhammer q (n - r) =
      qPochhammer q (2 * n) := by
  have h := gaussianBinom_mul_qPochhammer_eq q (2 * n) (n + r) (by omega)
  simpa [show 2 * n - (n + r) = n - r by omega] using h

theorem gaussianBinom_center_sub_mul_qPochhammer_eq (q : R) (n r : Nat) (hr : r ≤ n) :
    gaussianBinom q (2 * n) (n - r) * qPochhammer q (n - r) *
        qPochhammer q (n + r) =
      qPochhammer q (2 * n) := by
  have h := gaussianBinom_mul_qPochhammer_eq q (2 * n) (n - r) (by omega)
  simpa [show 2 * n - (n - r) = n + r by omega] using h

theorem qPoch_add (q a : R) (m n : Nat) :
    qPoch a q (m + n) = qPoch a q m * qPoch (a * q ^ m) q n := by
  induction n with
  | zero =>
      simp
  | succ n ih =>
      rw [Nat.add_succ, qPoch_succ, ih, qPoch_succ]
      rw [pow_add]
      ring

theorem qPoch_split (q a : R) (n k : Nat) (hk : k ≤ n) :
    qPoch a q n = qPoch a q k * qPoch (a * q ^ k) q (n - k) := by
  have hsum : k + (n - k) = n := by omega
  simpa [hsum] using qPoch_add q a k (n - k)

lemma qBinomialLHS_neg_eq_qPoch (q z : R) :
    ∀ n : Nat, qBinomialLHS q (-z) n = qPoch z q n
  | 0 => by
      simp [qBinomialLHS]
  | Nat.succ n => by
      rw [qBinomialLHS, qPoch_succ, qBinomialLHS_neg_eq_qPoch q z n]
      ring

theorem qBinomialTheorem_chanForm (q z : R) (n : Nat) :
    qPoch z q n =
      natSum (fun k => gaussianBinom q n k * q ^ (k * (k - 1) / 2) * (-1 : R) ^ k * z ^ k) n := by
  have h := finiteQBinomialTheorem q (-z) n
  rw [qBinomialLHS_neg_eq_qPoch q z n] at h
  calc
    qPoch z q n = qBinomialRHS q (-z) n := h
    _ = natSum
        (fun k => gaussianBinom q n k * q ^ (k * (k - 1) / 2) * (-1 : R) ^ k * z ^ k) n := by
      unfold qBinomialRHS qBinomialTerm
      exact natSum_congr_le n (fun k _ => by
        rw [show (-z) ^ k = (-1 : R) ^ k * z ^ k by
          rw [show -z = (-1 : R) * z by ring]
          rw [mul_pow]]
        ring)

end CommRing

/-! ### Limits and uniform bounds for the Gaussian coefficients -/

section ComplexLimits

open Filter

open scoped Topology

theorem qPochhammer_qsq_ne_zero (q : ℂ) (hq : ‖q‖ < 1) (N : ℕ) :
    qPochhammer (q ^ 2) N ≠ 0 := by
  rw [Ch02.qPochhammer_qsq_eq_jacobiProductEvenPartial]
  exact Finset.prod_ne_zero_iff.mpr fun n _ => Ch02.jacobiProductEvenFactor_ne_zero q hq n

theorem qPoch_mul_gaussian_center_add_eq_ratio (q : ℂ) (hq : ‖q‖ < 1)
    (N r : ℕ) (hr : r ≤ N) :
    qPoch (q ^ 2) (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N + r) =
      (qPoch (q ^ 2) (q ^ 2) N * qPoch (q ^ 2) (q ^ 2) (2 * N)) /
        (qPoch (q ^ 2) (q ^ 2) (N + r) * qPoch (q ^ 2) (q ^ 2) (N - r)) := by
  have hcenter := gaussianBinom_center_add_mul_qPochhammer_eq (q ^ 2) N r hr
  have hden :
      qPochhammer (q ^ 2) (N + r) * qPochhammer (q ^ 2) (N - r) ≠ 0 := by
    exact mul_ne_zero (qPochhammer_qsq_ne_zero q hq (N + r))
      (qPochhammer_qsq_ne_zero q hq (N - r))
  simp only [qPoch_q_eq_qPochhammer]
  rw [eq_div_iff hden]
  rw [show qPochhammer (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N + r) *
      (qPochhammer (q ^ 2) (N + r) * qPochhammer (q ^ 2) (N - r)) =
      qPochhammer (q ^ 2) N *
        (gaussianBinom (q ^ 2) (2 * N) (N + r) * qPochhammer (q ^ 2) (N + r) *
          qPochhammer (q ^ 2) (N - r)) by ring]
  rw [hcenter]

theorem qPoch_mul_gaussian_center_sub_eq_ratio (q : ℂ) (hq : ‖q‖ < 1)
    (N r : ℕ) (hr : r ≤ N) :
    qPoch (q ^ 2) (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N - r) =
      (qPoch (q ^ 2) (q ^ 2) N * qPoch (q ^ 2) (q ^ 2) (2 * N)) /
        (qPoch (q ^ 2) (q ^ 2) (N - r) * qPoch (q ^ 2) (q ^ 2) (N + r)) := by
  have hcenter := gaussianBinom_center_sub_mul_qPochhammer_eq (q ^ 2) N r hr
  have hden :
      qPochhammer (q ^ 2) (N - r) * qPochhammer (q ^ 2) (N + r) ≠ 0 := by
    exact mul_ne_zero (qPochhammer_qsq_ne_zero q hq (N - r))
      (qPochhammer_qsq_ne_zero q hq (N + r))
  simp only [qPoch_q_eq_qPochhammer]
  rw [eq_div_iff hden]
  rw [show qPochhammer (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N - r) *
      (qPochhammer (q ^ 2) (N - r) * qPochhammer (q ^ 2) (N + r)) =
      qPochhammer (q ^ 2) N *
        (gaussianBinom (q ^ 2) (2 * N) (N - r) * qPochhammer (q ^ 2) (N - r) *
          qPochhammer (q ^ 2) (N + r)) by ring]
  rw [hcenter]

private theorem exists_qPoch_qsq_norm_bound (q : ℂ) (hq : ‖q‖ < 1) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ n : ℕ, ‖qPoch (q ^ 2) (q ^ 2) n‖ ≤ B := by
  have hlim := (Ch02.tendsto_qPoch_qsq q hq).norm
  have hbdd : BddAbove (Set.range fun n : ℕ => ‖qPoch (q ^ 2) (q ^ 2) n‖) :=
    hlim.bddAbove_range
  rcases hbdd with ⟨B, hB⟩
  refine ⟨max B 0, le_max_right _ _, fun n => ?_⟩
  exact (hB (Set.mem_range_self n)).trans (le_max_left _ _)

private theorem exists_qPoch_qsq_inv_norm_bound (q : ℂ) (hq : ‖q‖ < 1) :
    ∃ D : ℝ, 0 ≤ D ∧ ∀ n : ℕ, ‖(qPoch (q ^ 2) (q ^ 2) n)⁻¹‖ ≤ D := by
  let A : ℂ := ∏' n : ℕ, Ch02.jacobiProductEvenFactor q n
  have hA_ne : A ≠ 0 := Ch02.tprod_jacobiProductEvenFactor_ne_zero q hq
  have hlim : Tendsto (fun n : ℕ => qPoch (q ^ 2) (q ^ 2) n) atTop (𝓝 A) := by
    simpa [A] using Ch02.tendsto_qPoch_qsq q hq
  have hinv := (hlim.inv₀ hA_ne).norm
  have hbdd : BddAbove (Set.range fun n : ℕ => ‖(qPoch (q ^ 2) (q ^ 2) n)⁻¹‖) :=
    hinv.bddAbove_range
  rcases hbdd with ⟨D, hD⟩
  refine ⟨max D 0, le_max_right _ _, fun n => ?_⟩
  exact (hD (Set.mem_range_self n)).trans (le_max_left _ _)

theorem exists_qPoch_mul_gaussian_center_norm_bound (q : ℂ) (hq : ‖q‖ < 1) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ N r : ℕ, r ≤ N →
      ‖qPoch (q ^ 2) (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N + r)‖ ≤ C ∧
      ‖qPoch (q ^ 2) (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N - r)‖ ≤ C := by
  rcases exists_qPoch_qsq_norm_bound q hq with ⟨B, hB_nonneg, hB⟩
  rcases exists_qPoch_qsq_inv_norm_bound q hq with ⟨D, hD_nonneg, hD⟩
  refine ⟨B * B * D * D, by positivity, fun N r hr => ?_⟩
  have hnum : ‖qPoch (q ^ 2) (q ^ 2) N * qPoch (q ^ 2) (q ^ 2) (2 * N)‖ ≤ B * B := by
    rw [norm_mul]
    exact mul_le_mul (hB N) (hB (2 * N)) (norm_nonneg _) hB_nonneg
  have hnum_nonneg : 0 ≤ B * B := mul_nonneg hB_nonneg hB_nonneg
  have hden_add :
      ‖(qPoch (q ^ 2) (q ^ 2) (N + r) * qPoch (q ^ 2) (q ^ 2) (N - r))⁻¹‖ ≤
        D * D := by
    rw [mul_inv_rev, norm_mul]
    exact mul_le_mul (hD (N - r)) (hD (N + r)) (norm_nonneg _) hD_nonneg
  have hden_sub :
      ‖(qPoch (q ^ 2) (q ^ 2) (N - r) * qPoch (q ^ 2) (q ^ 2) (N + r))⁻¹‖ ≤
        D * D := by
    rw [mul_inv_rev, norm_mul]
    exact mul_le_mul (hD (N + r)) (hD (N - r)) (norm_nonneg _) hD_nonneg
  constructor
  · rw [qPoch_mul_gaussian_center_add_eq_ratio q hq N r hr]
    rw [div_eq_mul_inv, norm_mul]
    calc
      ‖qPoch (q ^ 2) (q ^ 2) N * qPoch (q ^ 2) (q ^ 2) (2 * N)‖ *
          ‖(qPoch (q ^ 2) (q ^ 2) (N + r) * qPoch (q ^ 2) (q ^ 2) (N - r))⁻¹‖
          ≤ (B * B) * (D * D) :=
        mul_le_mul hnum hden_add (norm_nonneg _) hnum_nonneg
      _ = B * B * D * D := by ring
  · rw [qPoch_mul_gaussian_center_sub_eq_ratio q hq N r hr]
    rw [div_eq_mul_inv, norm_mul]
    calc
      ‖qPoch (q ^ 2) (q ^ 2) N * qPoch (q ^ 2) (q ^ 2) (2 * N)‖ *
          ‖(qPoch (q ^ 2) (q ^ 2) (N - r) * qPoch (q ^ 2) (q ^ 2) (N + r))⁻¹‖
          ≤ (B * B) * (D * D) :=
        mul_le_mul hnum hden_sub (norm_nonneg _) hnum_nonneg
      _ = B * B * D * D := by ring

theorem tendsto_qPoch_qsq_two_mul (q : ℂ) (hq : ‖q‖ < 1) :
    Tendsto (fun N : ℕ => qPoch (q ^ 2) (q ^ 2) (2 * N)) atTop
      (𝓝 (∏' n : ℕ, Ch02.jacobiProductEvenFactor q n)) := by
  have h2idx : Tendsto (fun N : ℕ => 2 * N) atTop atTop := by
    exact tendsto_atTop_mono (f := fun N : ℕ => N) (g := fun N => 2 * N)
      (fun N => Nat.le_mul_of_pos_left N (by norm_num : 0 < 2)) tendsto_id
  exact (Ch02.tendsto_qPoch_qsq q hq).comp h2idx

theorem tendsto_qPoch_mul_gaussian_center_add (q : ℂ) (hq : ‖q‖ < 1) (r : ℕ) :
    Tendsto (fun N : ℕ =>
      qPoch (q ^ 2) (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N + r)) atTop
      (𝓝 1) := by
  let A : ℂ := ∏' n : ℕ, Ch02.jacobiProductEvenFactor q n
  have hA_ne : A ≠ 0 := Ch02.tprod_jacobiProductEvenFactor_ne_zero q hq
  have hN : Tendsto (fun N : ℕ => qPoch (q ^ 2) (q ^ 2) N) atTop (𝓝 A) := by
    simpa [A] using Ch02.tendsto_qPoch_qsq q hq
  have h2N : Tendsto (fun N : ℕ => qPoch (q ^ 2) (q ^ 2) (2 * N)) atTop
      (𝓝 A) := by
    simpa [A] using tendsto_qPoch_qsq_two_mul q hq
  have hadd : Tendsto (fun N : ℕ => qPoch (q ^ 2) (q ^ 2) (N + r)) atTop
      (𝓝 A) := by
    exact hN.comp (tendsto_add_atTop_nat r)
  have hsub : Tendsto (fun N : ℕ => qPoch (q ^ 2) (q ^ 2) (N - r)) atTop
      (𝓝 A) := by
    exact hN.comp (tendsto_sub_atTop_nat r)
  have hratio : Tendsto (fun N : ℕ =>
      (qPoch (q ^ 2) (q ^ 2) N * qPoch (q ^ 2) (q ^ 2) (2 * N)) /
        (qPoch (q ^ 2) (q ^ 2) (N + r) * qPoch (q ^ 2) (q ^ 2) (N - r))) atTop
      (𝓝 ((A * A) / (A * A))) := by
    exact (hN.mul h2N).div (hadd.mul hsub) (mul_ne_zero hA_ne hA_ne)
  have heq : (fun N : ℕ =>
      qPoch (q ^ 2) (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N + r)) =ᶠ[atTop]
      (fun N : ℕ =>
        (qPoch (q ^ 2) (q ^ 2) N * qPoch (q ^ 2) (q ^ 2) (2 * N)) /
          (qPoch (q ^ 2) (q ^ 2) (N + r) * qPoch (q ^ 2) (q ^ 2) (N - r))) := by
    filter_upwards [eventually_ge_atTop r] with N hNge
    exact qPoch_mul_gaussian_center_add_eq_ratio q hq N r hNge
  have hlim : Tendsto (fun N : ℕ =>
      (qPoch (q ^ 2) (q ^ 2) N * qPoch (q ^ 2) (q ^ 2) (2 * N)) /
        (qPoch (q ^ 2) (q ^ 2) (N + r) * qPoch (q ^ 2) (q ^ 2) (N - r))) atTop
      (𝓝 1) := by
    simpa [hA_ne] using hratio
  exact hlim.congr' heq.symm

theorem tendsto_qPoch_mul_gaussian_center_sub (q : ℂ) (hq : ‖q‖ < 1) (r : ℕ) :
    Tendsto (fun N : ℕ =>
      qPoch (q ^ 2) (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N - r)) atTop
      (𝓝 1) := by
  let A : ℂ := ∏' n : ℕ, Ch02.jacobiProductEvenFactor q n
  have hA_ne : A ≠ 0 := Ch02.tprod_jacobiProductEvenFactor_ne_zero q hq
  have hN : Tendsto (fun N : ℕ => qPoch (q ^ 2) (q ^ 2) N) atTop (𝓝 A) := by
    simpa [A] using Ch02.tendsto_qPoch_qsq q hq
  have h2N : Tendsto (fun N : ℕ => qPoch (q ^ 2) (q ^ 2) (2 * N)) atTop
      (𝓝 A) := by
    simpa [A] using tendsto_qPoch_qsq_two_mul q hq
  have hadd : Tendsto (fun N : ℕ => qPoch (q ^ 2) (q ^ 2) (N + r)) atTop
      (𝓝 A) := by
    exact hN.comp (tendsto_add_atTop_nat r)
  have hsub : Tendsto (fun N : ℕ => qPoch (q ^ 2) (q ^ 2) (N - r)) atTop
      (𝓝 A) := by
    exact hN.comp (tendsto_sub_atTop_nat r)
  have hratio : Tendsto (fun N : ℕ =>
      (qPoch (q ^ 2) (q ^ 2) N * qPoch (q ^ 2) (q ^ 2) (2 * N)) /
        (qPoch (q ^ 2) (q ^ 2) (N - r) * qPoch (q ^ 2) (q ^ 2) (N + r))) atTop
      (𝓝 ((A * A) / (A * A))) := by
    exact (hN.mul h2N).div (hsub.mul hadd) (mul_ne_zero hA_ne hA_ne)
  have heq : (fun N : ℕ =>
      qPoch (q ^ 2) (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N - r)) =ᶠ[atTop]
      (fun N : ℕ =>
        (qPoch (q ^ 2) (q ^ 2) N * qPoch (q ^ 2) (q ^ 2) (2 * N)) /
          (qPoch (q ^ 2) (q ^ 2) (N - r) * qPoch (q ^ 2) (q ^ 2) (N + r))) := by
    filter_upwards [eventually_ge_atTop r] with N hNge
    exact qPoch_mul_gaussian_center_sub_eq_ratio q hq N r hNge
  have hlim : Tendsto (fun N : ℕ =>
      (qPoch (q ^ 2) (q ^ 2) N * qPoch (q ^ 2) (q ^ 2) (2 * N)) /
        (qPoch (q ^ 2) (q ^ 2) (N - r) * qPoch (q ^ 2) (q ^ 2) (N + r))) atTop
      (𝓝 1) := by
    simpa [hA_ne] using hratio
  exact hlim.congr' heq.symm

theorem tendsto_qPoch_mul_gaussian_center_pair (q z : ℂ) (hq : ‖q‖ < 1) (r : ℕ) :
    Tendsto (fun N : ℕ =>
      qPoch (q ^ 2) (q ^ 2) N *
        (gaussianBinom (q ^ 2) (2 * N) (N - (r + 1)) *
            z ^ (-(((r + 1 : ℕ) : ℤ))) * q ^ ((-(((r + 1 : ℕ) : ℤ))) ^ 2) +
          gaussianBinom (q ^ 2) (2 * N) (N + (r + 1)) *
            z ^ (((r + 1 : ℕ) : ℤ)) * q ^ ((((r + 1 : ℕ) : ℤ)) ^ 2))) atTop
      (𝓝 (Ch02.jacobiSeriesSymmetricPairTerm q z r)) := by
  have hneg := (tendsto_qPoch_mul_gaussian_center_sub q hq (r + 1)).mul_const
    (z ^ (-(((r + 1 : ℕ) : ℤ))) * q ^ ((-(((r + 1 : ℕ) : ℤ))) ^ 2))
  have hpos := (tendsto_qPoch_mul_gaussian_center_add q hq (r + 1)).mul_const
    (z ^ (((r + 1 : ℕ) : ℤ)) * q ^ ((((r + 1 : ℕ) : ℤ)) ^ 2))
  convert hneg.add hpos using 1
  · ext N
    ring
  · simp [Ch02.jacobiSeriesSymmetricPairTerm]

noncomputable def gaussianWeightedPairTerm (q z : ℂ) (N r : ℕ) : ℂ :=
  gaussianBinom (q ^ 2) (2 * N) (N - (r + 1)) *
      z ^ (-(((r + 1 : ℕ) : ℤ))) * q ^ ((-(((r + 1 : ℕ) : ℤ))) ^ 2) +
    gaussianBinom (q ^ 2) (2 * N) (N + (r + 1)) *
      z ^ (((r + 1 : ℕ) : ℤ)) * q ^ ((((r + 1 : ℕ) : ℤ)) ^ 2)

theorem tendsto_qPoch_mul_gaussianWeightedPairTerm (q z : ℂ) (hq : ‖q‖ < 1)
    (r : ℕ) :
    Tendsto (fun N : ℕ =>
      qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTerm q z N r) atTop
      (𝓝 (Ch02.jacobiSeriesSymmetricPairTerm q z r)) := by
  simpa [gaussianWeightedPairTerm] using tendsto_qPoch_mul_gaussian_center_pair q z hq r

noncomputable def gaussianWeightedPairPartial (q z : ℂ) (N M : ℕ) : ℂ :=
  ∑ r ∈ Finset.range M, gaussianWeightedPairTerm q z N r

noncomputable def gaussianWeightedPairTail (q z : ℂ) (N M K : ℕ) : ℂ :=
  ∑ r ∈ Finset.Ico M K, gaussianWeightedPairTerm q z N r

noncomputable def gaussianWeightedTailSummand (q z : ℂ) (N M k : ℕ) : ℂ :=
  if M + k < N then
    qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTerm q z N (M + k)
  else
    0

theorem exists_gaussianWeightedTailSummand_pairMajorant_bound (q z : ℂ)
    (hq : ‖q‖ < 1) (M : ℕ) :
    ∃ C : ℝ, 0 ≤ C ∧
      ∀ᶠ N in atTop, ∀ k,
        ‖gaussianWeightedTailSummand q z N M k‖ ≤
          C * Ch02.jacobiSeriesSymmetricPairNormMajorant q z (k + M) := by
  rcases exists_qPoch_mul_gaussian_center_norm_bound q hq with ⟨C, hC_nonneg, hC⟩
  refine ⟨C, hC_nonneg, Eventually.of_forall fun N k => ?_⟩
  by_cases hlt : M + k < N
  · have hMk : M + k = k + M := by omega
    have hoff : k + M + 1 ≤ N := by omega
    have hcoeff := hC N (k + M + 1) hoff
    let negTerm : ℂ :=
      z ^ (-(((k + M + 1 : ℕ) : ℤ))) * q ^ ((-(((k + M + 1 : ℕ) : ℤ))) ^ 2)
    let posTerm : ℂ :=
      z ^ (((k + M + 1 : ℕ) : ℤ)) * q ^ ((((k + M + 1 : ℕ) : ℤ)) ^ 2)
    let coeffNeg : ℂ :=
      qPoch (q ^ 2) (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N - (k + M + 1))
    let coeffPos : ℂ :=
      qPoch (q ^ 2) (q ^ 2) N * gaussianBinom (q ^ 2) (2 * N) (N + (k + M + 1))
    have hterm :
        qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTerm q z N (k + M) =
          coeffNeg * negTerm + coeffPos * posTerm := by
      dsimp [coeffNeg, coeffPos, negTerm, posTerm]
      simp [gaussianWeightedPairTerm]
      ring
    rw [gaussianWeightedTailSummand, ite_eq_left hlt, hMk, hterm]
    calc
      ‖coeffNeg * negTerm + coeffPos * posTerm‖
          ≤ ‖coeffNeg * negTerm‖ + ‖coeffPos * posTerm‖ :=
        norm_add_le _ _
      _ ≤ C * ‖negTerm‖ + C * ‖posTerm‖ := by
        have hneg : ‖coeffNeg * negTerm‖ ≤ C * ‖negTerm‖ := by
          rw [norm_mul]
          exact mul_le_mul_of_nonneg_right hcoeff.2 (norm_nonneg _)
        have hpos : ‖coeffPos * posTerm‖ ≤ C * ‖posTerm‖ := by
          rw [norm_mul]
          exact mul_le_mul_of_nonneg_right hcoeff.1 (norm_nonneg _)
        exact add_le_add
          hneg hpos
      _ = C * Ch02.jacobiSeriesSymmetricPairNormMajorant q z (k + M) := by
        dsimp [negTerm, posTerm]
        rw [Ch02.jacobiSeriesSymmetricPairNormMajorant]
        rw [mul_add]
        norm_num [Int.natCast_add]
  · rw [gaussianWeightedTailSummand, ite_eq_right hlt, norm_zero]
    exact mul_nonneg hC_nonneg (by
      rw [Ch02.jacobiSeriesSymmetricPairNormMajorant]
      positivity)

theorem tendsto_gaussianWeightedTailSummand (q z : ℂ) (hq : ‖q‖ < 1)
    (M k : ℕ) :
    Tendsto (fun N : ℕ => gaussianWeightedTailSummand q z N M k) atTop
      (𝓝 (Ch02.jacobiSeriesSymmetricPairTerm q z (M + k))) := by
  have hbase := tendsto_qPoch_mul_gaussianWeightedPairTerm q z hq (M + k)
  refine hbase.congr' ?_
  filter_upwards [eventually_gt_atTop (M + k)] with N hN
  simp [gaussianWeightedTailSummand, hN]

theorem qPoch_mul_gaussianWeightedPairTail_eq_shiftedRange_sum (q z : ℂ)
    (N M : ℕ) :
    qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTail q z N M N =
      ∑ k ∈ Finset.range (N - M),
        qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTerm q z N (M + k) := by
  simp only [gaussianWeightedPairTail, Finset.mul_sum]
  rw [Finset.sum_Ico_eq_sum_range]

theorem qPoch_mul_gaussianWeightedPairTail_eq_shiftedTailSummand_sum (q z : ℂ)
    (N M : ℕ) :
    qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTail q z N M N =
      ∑ k ∈ Finset.range (N - M), gaussianWeightedTailSummand q z N M k := by
  rw [qPoch_mul_gaussianWeightedPairTail_eq_shiftedRange_sum]
  refine Finset.sum_congr rfl ?_
  intro k hk
  have hklt : k < N - M := by simpa using hk
  have hMN : M + k < N := by omega
  simp [gaussianWeightedTailSummand, hMN]

theorem tsum_gaussianWeightedTailSummand (q z : ℂ) (N M : ℕ) :
    (∑' k : ℕ, gaussianWeightedTailSummand q z N M k) =
      qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTail q z N M N := by
  rw [tsum_eq_sum (s := Finset.range (N - M))]
  · rw [qPoch_mul_gaussianWeightedPairTail_eq_shiftedTailSummand_sum]
  · intro k hk
    have hkge : N - M ≤ k := by simpa using hk
    have hnot : ¬ M + k < N := by omega
    simp [gaussianWeightedTailSummand, hnot]

theorem gaussianWeightedPairPartial_eq_add_tail (q z : ℂ) {N M : ℕ} (hMN : M ≤ N) :
    gaussianWeightedPairPartial q z N N =
      gaussianWeightedPairPartial q z N M + gaussianWeightedPairTail q z N M N := by
  simp only [gaussianWeightedPairPartial, gaussianWeightedPairTail]
  exact (Finset.sum_range_add_sum_Ico _ hMN).symm

theorem tendsto_qPoch_mul_gaussianWeightedPairPartial (q z : ℂ) (hq : ‖q‖ < 1)
    (M : ℕ) :
    Tendsto (fun N : ℕ =>
      qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairPartial q z N M) atTop
      (𝓝 (Ch02.jacobiSeriesSymmetricPairPartial q z M)) := by
  simpa [gaussianWeightedPairPartial, gaussianWeightedPairTerm,
    Ch02.jacobiSeriesSymmetricPairPartial, Finset.mul_sum]
    using tendsto_finsetSum (Finset.range M)
      (fun r _ => tendsto_qPoch_mul_gaussian_center_pair q z hq r)

noncomputable def gaussianWeightedSymmetricPartial (q z : ℂ) (N M : ℕ) : ℂ :=
  gaussianBinom (q ^ 2) (2 * N) N + gaussianWeightedPairPartial q z N M

theorem gaussianWeightedSymmetricPartial_eq_add_tail (q z : ℂ) {N M : ℕ} (hMN : M ≤ N) :
    gaussianWeightedSymmetricPartial q z N N =
      gaussianWeightedSymmetricPartial q z N M + gaussianWeightedPairTail q z N M N := by
  simp only [gaussianWeightedSymmetricPartial]
  rw [gaussianWeightedPairPartial_eq_add_tail q z hMN]
  ring

theorem tendsto_qPoch_mul_gaussianWeightedSymmetricPartial (q z : ℂ)
    (hq : ‖q‖ < 1) (M : ℕ) :
    Tendsto (fun N : ℕ =>
      qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedSymmetricPartial q z N M) atTop
      (𝓝 (Ch02.jacobiSeriesSymmetricPartial q z M)) := by
  have hzero := tendsto_qPoch_mul_gaussian_center_add q hq 0
  have hpairs := tendsto_qPoch_mul_gaussianWeightedPairPartial q z hq M
  convert hzero.add hpairs using 1
  · ext N
    simp [gaussianWeightedSymmetricPartial]
    ring
  · rw [Ch02.jacobiSeriesSymmetricPartial_eq_one_add_pairPartial]

noncomputable def gaussianWeightedLaurentSummand (q z : ℂ) (N k : ℕ) : ℂ :=
  gaussianBinom (q ^ 2) (2 * N) k * z ^ ((k : Int) - (N : Int)) *
    q ^ (((k : Int) - (N : Int)) ^ 2)

theorem gaussianWeightedSymmetricPartial_eq_weightedLaurentNatSum (q z : ℂ) (N : ℕ) :
    gaussianWeightedSymmetricPartial q z N N =
      natSum (gaussianWeightedLaurentSummand q z N) (2 * N) := by
  rw [natSum_eq_sum_range]
  rw [show 2 * N + 1 = N + (N + 1) by omega]
  rw [Finset.sum_range_add]
  rw [Finset.sum_range_succ']
  rw [← Finset.sum_range_reflect (gaussianWeightedLaurentSummand q z N) N]
  simp only [gaussianWeightedSymmetricPartial, gaussianWeightedPairPartial,
    gaussianWeightedPairTerm, gaussianWeightedLaurentSummand]
  rw [Finset.sum_add_distrib]
  have hleft :
      (∑ j ∈ Finset.range N,
        gaussianBinom (q ^ 2) (2 * N) (N - 1 - j) *
          z ^ ((↑(N - 1 - j) : Int) - ↑N) * q ^ (((↑(N - 1 - j) : Int) - ↑N) ^ 2)) =
      ∑ r ∈ Finset.range N,
        gaussianBinom (q ^ 2) (2 * N) (N - (r + 1)) *
          z ^ (-(((r + 1 : ℕ) : ℤ))) * q ^ ((-(((r + 1 : ℕ) : ℤ))) ^ 2) := by
    refine Finset.sum_congr rfl ?_
    intro r hr
    have hrlt : r < N := by simpa using hr
    have hidx : N - 1 - r = N - (r + 1) := by omega
    have hcast : ((N - (r + 1) : ℕ) : ℤ) - (N : ℤ) =
        -(((r + 1 : ℕ) : ℤ)) := by
      omega
    rw [hidx, hcast]
  have hright :
      (∑ k ∈ Finset.range N,
        gaussianBinom (q ^ 2) (2 * N) (N + (k + 1)) *
          z ^ ((↑(N + (k + 1)) : Int) - ↑N) * q ^ (((↑(N + (k + 1)) : Int) - ↑N) ^ 2)) =
      ∑ r ∈ Finset.range N,
        gaussianBinom (q ^ 2) (2 * N) (N + (r + 1)) *
          z ^ (((r + 1 : ℕ) : ℤ)) * q ^ ((((r + 1 : ℕ) : ℤ)) ^ 2) := by
    refine Finset.sum_congr rfl ?_
    intro r _
    have hcast : ((N + (r + 1) : ℕ) : ℤ) - (N : ℤ) = (((r + 1 : ℕ) : ℤ)) := by
      omega
    rw [hcast]
  rw [hleft, hright]
  simp
  ring

end ComplexLimits

/-! ### Finite triple product and passage to the bilateral sum -/

section FiniteJTP

open Filter

open scoped Topology

variable {R : Type*} [Field R]

def finiteJTPSummand (q z : R) (n k : Nat) : R :=
  let l : Int := (k : Int) - (n : Int)
  gaussianBinom q (2 * n) k *
    q ^ ((l * (l - 1) / 2).toNat) *
    (-z) ^ l

def finiteJTPRHS (q z : R) (n : Nat) : R :=
  natSum (fun k => finiteJTPSummand q z n k) (2 * n)

lemma triangular_succ_add (n : Nat) :
    triangular (Nat.succ n) = triangular n + Nat.succ n := by
  simpa [triangular, Nat.succ_eq_add_one, Nat.mul_comm, Nat.mul_left_comm,
    Nat.mul_assoc] using Nat.triangle_succ (Nat.succ n)

lemma qPoch_succ_front (a q : R) (n : Nat) :
    qPoch a q (Nat.succ n) = (1 - a) * qPoch (a * q) q n := by
  have h := qPoch_add q a 1 n
  simpa [qPoch, Nat.one_add, pow_one, mul_comm, mul_left_comm, mul_assoc] using h

lemma one_sub_div_qpow_succ (q z : R) (hz : z ≠ 0) (hq : q ≠ 0) (n : Nat) :
    1 - z / q ^ Nat.succ n =
      (-z) * (q ^ Nat.succ n)⁻¹ * (1 - z⁻¹ * q ^ Nat.succ n) := by
  have hqpow : q ^ Nat.succ n ≠ 0 := pow_ne_zero _ hq
  field_simp [hz, hqpow]
  ring

lemma qPoch_substitute_div_qpow (q z : R) (hz : z ≠ 0) (hq : q ≠ 0) :
    ∀ n : Nat,
      qPoch (z / q ^ n) q n =
        (-z) ^ n * (q ^ triangular n)⁻¹ * qPoch (z⁻¹ * q) q n
  | 0 => by
      simp [triangular]
  | Nat.succ n => by
      have hqpow : q ^ n ≠ 0 := pow_ne_zero _ hq
      have hqpow_succ : q ^ Nat.succ n ≠ 0 := pow_ne_zero _ hq
      calc
        qPoch (z / q ^ Nat.succ n) q (Nat.succ n)
            = (1 - z / q ^ Nat.succ n) *
                qPoch ((z / q ^ Nat.succ n) * q) q n := by
              rw [qPoch_succ_front]
        _ = (1 - z / q ^ Nat.succ n) * qPoch (z / q ^ n) q n := by
              have harg : (z / q ^ Nat.succ n) * q = z / q ^ n := by
                rw [pow_succ]
                field_simp [hq, hqpow]
              rw [harg]
        _ = ((-z) * (q ^ Nat.succ n)⁻¹ * (1 - z⁻¹ * q ^ Nat.succ n)) *
              qPoch (z / q ^ n) q n := by
              rw [one_sub_div_qpow_succ q z hz hq n]
        _ = ((-z) * (q ^ Nat.succ n)⁻¹ * (1 - z⁻¹ * q ^ Nat.succ n)) *
              ((-z) ^ n * (q ^ triangular n)⁻¹ * qPoch (z⁻¹ * q) q n) := by
              rw [qPoch_substitute_div_qpow q z hz hq n]
        _ = (-z) ^ Nat.succ n * (q ^ triangular (Nat.succ n))⁻¹ *
              qPoch (z⁻¹ * q) q (Nat.succ n) := by
              rw [qPoch_succ, triangular_succ_add]
              rw [pow_add]
              field_simp [hz, hq, hqpow, hqpow_succ]
              rw [pow_succ (-z) n, pow_succ q n]
              ring_nf

lemma qPoch_substitute_div_qpow_two_mul (q z : R) (hz : z ≠ 0) (hq : q ≠ 0)
    (n : Nat) :
    qPoch (z / q ^ n) q (2 * n) =
      (-z) ^ n * (q ^ triangular n)⁻¹ *
        (qPoch (z⁻¹ * q) q n * qPoch z q n) := by
  have hsplit := qPoch_split q (z / q ^ n) (2 * n) n (by omega)
  have hqpow : q ^ n ≠ 0 := pow_ne_zero _ hq
  have harg : (z / q ^ n) * q ^ n = z := by
    field_simp [hqpow]
  calc
    qPoch (z / q ^ n) q (2 * n)
        = qPoch (z / q ^ n) q n * qPoch ((z / q ^ n) * q ^ n) q (2 * n - n) := hsplit
    _ = qPoch (z / q ^ n) q n * qPoch z q n := by
          rw [harg]
          congr 1
          congr 1
          omega
    _ = (-z) ^ n * (q ^ triangular n)⁻¹ *
          (qPoch (z⁻¹ * q) q n * qPoch z q n) := by
          rw [qPoch_substitute_div_qpow q z hz hq n]
          ring

theorem qPoch_reflection_two_mul_shifted (q z : R) (hq : q ≠ 0) (hz : z ≠ 0)
    (n : Nat) :
    qPoch (z / q ^ n) q (2 * n) * q ^ triangular n =
      (-z) ^ n * qPoch (z⁻¹ * q) q n * qPoch z q n := by
  have hqtri : q ^ triangular n ≠ 0 := pow_ne_zero _ hq
  rw [qPoch_substitute_div_qpow_two_mul q z hz hq n]
  field_simp [hqtri]

private lemma neg_z_zpow_shift (z : R) (hz : z ≠ 0) (n k : Nat) :
    (-z) ^ (n : Nat) * (-z) ^ ((k : Int) - (n : Int)) = (-z) ^ (k : Nat) := by
  have hnz : (-z : R) ≠ 0 := neg_ne_zero.mpr hz
  rw [← zpow_natCast (-z) n, ← zpow_natCast (-z) k, ← zpow_add₀ hnz]
  congr 1
  ring

private lemma int_l_mul_l_sub_one_div_two_nonneg (l : Int) : 0 ≤ l * (l - 1) / 2 := by
  apply Int.ediv_nonneg _ (by omega)
  nlinarith [sq_nonneg (2 * l - 1)]

private lemma int_two_dvd_mul_pred (l : Int) : (2 : Int) ∣ l * (l - 1) := by
  rcases Int.even_or_odd l with ⟨m, hm⟩ | ⟨m, hm⟩
  · exact ⟨m * (l - 1), by rw [hm]; ring⟩
  · exact ⟨l * m, by rw [hm]; ring⟩

private lemma finiteJTP_exponent_shift (n k : Nat) :
    ((((k : Int) - (n : Int)) * (((k : Int) - (n : Int)) - 1) / 2).toNat) + n * k =
      k * (k - 1) / 2 + triangular n := by
  set l : Int := (k : Int) - (n : Int)
  have hl_nn : 0 ≤ l * (l - 1) / 2 := int_l_mul_l_sub_one_div_two_nonneg l
  apply Nat.cast_injective (R := Rat)
  have hE_cast :
      (((((l * (l - 1) / 2 : Int).toNat) : Nat) : Rat) =
        (l : Rat) * ((l : Rat) - 1) / 2) := by
    have hto_int : (((l * (l - 1) / 2 : Int).toNat : Int) = l * (l - 1) / 2) :=
      Int.toNat_of_nonneg hl_nn
    have hto_rat :
        (((((l * (l - 1) / 2 : Int).toNat) : Nat) : Rat) =
          ((l * (l - 1) / 2 : Int) : Rat)) := by
      exact_mod_cast hto_int
    rw [hto_rat]
    rw [Int.cast_div (int_two_dvd_mul_pred l)
      (by norm_num : ((2 : Int) : Rat) ≠ 0)]
    push_cast
    ring
  have hk_cast :
      (((k * (k - 1) / 2 : Nat) : Rat) =
        (k : Rat) * ((k : Rat) - 1) / 2) := by
    rw [← Nat.choose_two_right k]
    rw [Nat.cast_choose_two Rat k]
  have htri_cast :
      ((triangular n : Nat) : Rat) = (n : Rat) * ((n : Rat) + 1) / 2 := by
    rw [show triangular n = Nat.choose (n + 1) 2 by
      rw [Nat.choose_two_right]
      simp [triangular, Nat.mul_comm]]
    rw [Nat.cast_choose_two Rat (n + 1)]
    push_cast
    ring
  simp only [Nat.cast_add, Nat.cast_mul]
  rw [hE_cast, hk_cast, htri_cast]
  subst l
  push_cast
  ring

private lemma summand_shift (q z : R) (hz : z ≠ 0) (hq : q ≠ 0) (n k : Nat) :
    (-z) ^ n * finiteJTPSummand q z n k =
      gaussianBinom q (2 * n) k * q ^ (k * (k - 1) / 2) * (-1) ^ k *
        (z / q ^ n) ^ k * q ^ (triangular n) := by
  simp only [finiteJTPSummand]
  set l : Int := (k : Int) - (n : Int)
  have hqn : q ^ n ≠ 0 := pow_ne_zero _ hq
  have hqnk : q ^ (n * k) ≠ 0 := pow_ne_zero _ hq
  have hqtri : q ^ (triangular n) ≠ 0 := pow_ne_zero _ hq

  have hzpow : (-z) ^ n * (-z) ^ l = (-z) ^ k := neg_z_zpow_shift z hz n k

  have hneg_z_k : (-z : R) ^ k = (-1 : R) ^ k * z ^ k := by
    rw [show (-z : R) = (-1 : R) * z from by ring, mul_pow]

  have hdiv_k : (z / q ^ n) ^ k = z ^ k / q ^ (n * k) := by
    rw [div_pow, ← pow_mul]

  have hexp := finiteJTP_exponent_shift n k





  rw [hdiv_k]
  field_simp [hqn, hqnk, hqtri]
  calc
    (-z) ^ n * gaussianBinom q (2 * n) k * q ^ (l * (l - 1) / 2).toNat *
          (-z) ^ l * q ^ (n * k)
        = gaussianBinom q (2 * n) k * ((-1 : R) ^ k * z ^ k) *
            (q ^ (l * (l - 1) / 2).toNat * q ^ (n * k)) := by
          rw [show (-z) ^ n * gaussianBinom q (2 * n) k *
              q ^ (l * (l - 1) / 2).toNat * (-z) ^ l * q ^ (n * k) =
              gaussianBinom q (2 * n) k * q ^ (l * (l - 1) / 2).toNat *
                ((-z) ^ n * (-z) ^ l) * q ^ (n * k) by ring]
          rw [hzpow, hneg_z_k]
          ring
    _ = gaussianBinom q (2 * n) k * ((-1 : R) ^ k * z ^ k) *
            q ^ ((l * (l - 1) / 2).toNat + n * k) := by
          rw [pow_add]
    _ = gaussianBinom q (2 * n) k * ((-1 : R) ^ k * z ^ k) *
            q ^ (k * (k - 1) / 2 + triangular n) := by
          rw [show (l * (l - 1) / 2).toNat + n * k =
            k * (k - 1) / 2 + triangular n from by simpa [l] using hexp]
    _ = gaussianBinom q (2 * n) k * q ^ (k * (k - 1) / 2) *
          (-1 : R) ^ k * z ^ k * q ^ triangular n := by
          rw [pow_add]
          ring

theorem finiteJTPSummand_qsq_neg_zq (q z : ℂ) (hq : q ≠ 0) (n k : Nat) :
    finiteJTPSummand (q ^ 2) (-(z * q)) n k =
      gaussianBinom (q ^ 2) (2 * n) k * z ^ ((k : Int) - (n : Int)) *
        q ^ (((k : Int) - (n : Int)) ^ 2) := by
  simp only [finiteJTPSummand]
  set l : Int := (k : Int) - (n : Int)
  have hl_nonneg : 0 ≤ l * (l - 1) / 2 := int_l_mul_l_sub_one_div_two_nonneg l
  have htwo : (2 : Int) ∣ l * (l - 1) := int_two_dvd_mul_pred l
  have hpow : (q ^ 2) ^ (l * (l - 1) / 2).toNat = q ^ (l * (l - 1)) := by
    have hto : (((l * (l - 1) / 2).toNat : Int) = l * (l - 1) / 2) :=
      Int.toNat_of_nonneg hl_nonneg
    rw [← zpow_natCast (q ^ 2) (l * (l - 1) / 2).toNat]
    rw [hto]
    change (q ^ (2 : ℤ)) ^ (l * (l - 1) / 2) = q ^ (l * (l - 1))
    rw [← zpow_mul q (2 : ℤ) (l * (l - 1) / 2)]
    congr 1
    have hdiv := Int.ediv_mul_cancel htwo
    omega
  rw [hpow]
  rw [show -(-(z * q)) = z * q by ring]
  rw [mul_zpow]
  rw [show gaussianBinom (q ^ 2) (2 * n) k * q ^ (l * (l - 1)) * (z ^ l * q ^ l) =
      gaussianBinom (q ^ 2) (2 * n) k * z ^ l * (q ^ (l * (l - 1)) * q ^ l) by
    ring]
  rw [← zpow_add₀ hq]
  congr 2
  ring

theorem finiteJTPRHS_qsq_neg_zq (q z : ℂ) (hq : q ≠ 0) (n : Nat) :
    finiteJTPRHS (q ^ 2) (-(z * q)) n =
      natSum (fun k =>
        gaussianBinom (q ^ 2) (2 * n) k * z ^ ((k : Int) - (n : Int)) *
          q ^ (((k : Int) - (n : Int)) ^ 2)) (2 * n) := by
  unfold finiteJTPRHS
  exact natSum_congr_le (2 * n) fun k _ => finiteJTPSummand_qsq_neg_zq q z hq n k

private lemma finiteJTPRHS_mul_neg_z_pow (q z : R) (hz : z ≠ 0) (hq : q ≠ 0) (n : Nat) :
    (-z) ^ n * finiteJTPRHS q z n =
      qPoch (z / q ^ n) q (2 * n) * q ^ (triangular n) := by
  rw [qBinomialTheorem_chanForm q (z / q ^ n) (2 * n)]
  simp only [finiteJTPRHS]

  rw [← natSum_mul_left ((-z) ^ n)
    (fun k => finiteJTPSummand q z n k) (2 * n)]
  rw [← natSum_mul_right
    (fun k => gaussianBinom q (2 * n) k * q ^ (k * (k - 1) / 2) *
      (-1) ^ k * (z / q ^ n) ^ k) (q ^ triangular n) (2 * n)]
  exact natSum_congr_le (2 * n) fun k _ => summand_shift q z hz hq n k

theorem finite_jacobi_triple_product (q z : R) (hz : z ≠ 0) (hq : q ≠ 0) (n : Nat) :
    qPoch z q n * qPoch (z⁻¹ * q) q n = finiteJTPRHS q z n := by
  have hnz : (-z) ^ n ≠ 0 := pow_ne_zero _ (neg_ne_zero.mpr hz)
  have hrefl := qPoch_reflection_two_mul_shifted q z hq hz n
  have hsum := finiteJTPRHS_mul_neg_z_pow q z hz hq n



  have h : (-z) ^ n * finiteJTPRHS q z n =
      (-z) ^ n * (qPoch z q n * qPoch (z⁻¹ * q) q n) := by
    rw [hsum, hrefl]; ring
  exact (mul_left_cancel₀ hnz h).symm

theorem jacobiProductPartial_eq_qPoch_mul_finiteJTPRHS (q z : ℂ)
    (hq : q ≠ 0) (hz : z ≠ 0) (n : Nat) :
    Ch02.jacobiProductPartial q z n =
      qPoch (q ^ 2) (q ^ 2) n * finiteJTPRHS (q ^ 2) (-(z * q)) n := by
  rw [Ch02.jacobiProductPartial_eq_qPoch]
  have hparam : (-(z * q))⁻¹ * q ^ 2 = -(z⁻¹ * q) := by
    field_simp [hq, hz]
  have hfinite := finite_jacobi_triple_product (q ^ 2) (-(z * q))
    (neg_ne_zero.mpr (mul_ne_zero hz hq)) (pow_ne_zero 2 hq) n
  rw [hparam] at hfinite
  rw [← hfinite]
  ring

theorem jacobiProductPartial_eq_qPoch_mul_weightedLaurentSum (q z : ℂ)
    (hq : q ≠ 0) (hz : z ≠ 0) (n : Nat) :
    Ch02.jacobiProductPartial q z n =
      qPoch (q ^ 2) (q ^ 2) n *
        natSum (fun k =>
          gaussianBinom (q ^ 2) (2 * n) k * z ^ ((k : Int) - (n : Int)) *
            q ^ (((k : Int) - (n : Int)) ^ 2)) (2 * n) := by
  rw [jacobiProductPartial_eq_qPoch_mul_finiteJTPRHS q z hq hz n]
  rw [finiteJTPRHS_qsq_neg_zq q z hq n]

theorem jacobiProductPartial_eq_qPoch_mul_gaussianWeightedSymmetricPartial (q z : ℂ)
    (hq : q ≠ 0) (hz : z ≠ 0) (N : Nat) :
    Ch02.jacobiProductPartial q z N =
      qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedSymmetricPartial q z N N := by
  rw [jacobiProductPartial_eq_qPoch_mul_weightedLaurentSum q z hq hz N]
  rw [gaussianWeightedSymmetricPartial_eq_weightedLaurentNatSum]
  congr 1

theorem jacobiProductPartial_eq_qPoch_mul_fixedSymmetricPartial_add_tail (q z : ℂ)
    (hq : q ≠ 0) (hz : z ≠ 0) {N M : Nat} (hMN : M ≤ N) :
    Ch02.jacobiProductPartial q z N =
      qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedSymmetricPartial q z N M +
        qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTail q z N M N := by
  rw [jacobiProductPartial_eq_qPoch_mul_gaussianWeightedSymmetricPartial q z hq hz N]
  rw [gaussianWeightedSymmetricPartial_eq_add_tail q z hMN]
  ring

theorem jacobiTripleProduct_of_gaussianWeightedTail_tendsto (q z : ℂ)
    (hq_norm : ‖q‖ < 1) (hq : q ≠ 0) (hz : z ≠ 0) (M : Nat)
    (htail :
      Tendsto (fun N : ℕ =>
        qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTail q z N M N) atTop
        (𝓝 (Ch02.jacobiInfiniteSeries q z - Ch02.jacobiSeriesSymmetricPartial q z M))) :
    Ch02.jacobiInfiniteProduct q z = Ch02.jacobiInfiniteSeries q z := by
  have hproduct := Ch02.tendsto_jacobiProductPartial q z hq_norm
  have hcore := tendsto_qPoch_mul_gaussianWeightedSymmetricPartial q z hq_norm M
  have hsum :
      Tendsto (fun N : ℕ =>
        qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedSymmetricPartial q z N M +
          qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTail q z N M N) atTop
        (𝓝 (Ch02.jacobiInfiniteSeries q z)) := by
    have h := hcore.add htail
    simpa using h
  have hdecomp :
      (fun N : ℕ => Ch02.jacobiProductPartial q z N) =ᶠ[atTop]
        (fun N : ℕ =>
          qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedSymmetricPartial q z N M +
            qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTail q z N M N) := by
    filter_upwards [eventually_ge_atTop M] with N hMN
    exact jacobiProductPartial_eq_qPoch_mul_fixedSymmetricPartial_add_tail q z hq hz hMN
  have hproduct_to_series : Tendsto (fun N : ℕ => Ch02.jacobiProductPartial q z N) atTop
      (𝓝 (Ch02.jacobiInfiniteSeries q z)) :=
    hsum.congr' hdecomp.symm
  exact tendsto_nhds_unique hproduct hproduct_to_series

theorem jacobiTripleProduct_of_gaussianWeightedTail_tendsto_tsum (q z : ℂ)
    (hq_norm : ‖q‖ < 1) (hq : q ≠ 0) (hz : z ≠ 0) (M : Nat)
    (htail :
      Tendsto (fun N : ℕ =>
        qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTail q z N M N) atTop
        (𝓝 (∑' n : ℕ, Ch02.jacobiSeriesSymmetricPairTerm q z (n + M)))) :
    Ch02.jacobiInfiniteProduct q z = Ch02.jacobiInfiniteSeries q z := by
  refine jacobiTripleProduct_of_gaussianWeightedTail_tendsto q z hq_norm hq hz M ?_
  simpa [Ch02.tsum_jacobiSeriesSymmetricPairTerm_tail q z hq_norm M] using htail

theorem jacobiTripleProduct_of_gaussianWeightedTail_dominated (q z : ℂ)
    (hq_norm : ‖q‖ < 1) (hq : q ≠ 0) (hz : z ≠ 0) (M : Nat)
    (bound : ℕ → ℝ) (h_sum : Summable bound)
    (h_bound :
      ∀ᶠ N in atTop, ∀ k,
        ‖gaussianWeightedTailSummand q z N M k‖ ≤ bound k) :
    Ch02.jacobiInfiniteProduct q z = Ch02.jacobiInfiniteSeries q z := by
  have htail_tsum :
      Tendsto (fun N : ℕ => ∑' k : ℕ, gaussianWeightedTailSummand q z N M k) atTop
        (𝓝 (∑' k : ℕ, Ch02.jacobiSeriesSymmetricPairTerm q z (k + M))) := by
    exact tendsto_tsum_of_dominated_convergence h_sum
      (fun k => by
        simpa [Nat.add_comm] using tendsto_gaussianWeightedTailSummand q z hq_norm M k)
      h_bound
  have htail :
      Tendsto (fun N : ℕ =>
        qPoch (q ^ 2) (q ^ 2) N * gaussianWeightedPairTail q z N M N) atTop
        (𝓝 (∑' k : ℕ, Ch02.jacobiSeriesSymmetricPairTerm q z (k + M))) :=
    htail_tsum.congr' (Eventually.of_forall fun N =>
      tsum_gaussianWeightedTailSummand q z N M)
  refine jacobiTripleProduct_of_gaussianWeightedTail_tendsto_tsum q z hq_norm hq hz M ?_
  simpa [Nat.add_comm] using htail

theorem jacobiTripleProduct_of_gaussianWeightedTail_norm_le_pairMajorant (q z : ℂ)
    (hq_norm : ‖q‖ < 1) (hq : q ≠ 0) (hz : z ≠ 0) (M : Nat) (C : ℝ)
    (h_bound :
      ∀ᶠ N in atTop, ∀ k,
        ‖gaussianWeightedTailSummand q z N M k‖ ≤
          C * Ch02.jacobiSeriesSymmetricPairNormMajorant q z (k + M)) :
    Ch02.jacobiInfiniteProduct q z = Ch02.jacobiInfiniteSeries q z := by
  have hmajorant : Summable fun r : ℕ =>
      Ch02.jacobiSeriesSymmetricPairNormMajorant q z r :=
    Ch02.summable_jacobiSeriesSymmetricPairNormMajorant q z hq_norm
  have hshift : Summable fun k : ℕ =>
      Ch02.jacobiSeriesSymmetricPairNormMajorant q z (k + M) := by
    exact (summable_nat_add_iff M).mpr hmajorant
  exact jacobiTripleProduct_of_gaussianWeightedTail_dominated q z hq_norm hq hz M
    (fun k => C * Ch02.jacobiSeriesSymmetricPairNormMajorant q z (k + M))
    (hshift.mul_left C) h_bound

theorem jacobiTripleProduct_via_finiteJTP (q z : ℂ) (hq_norm : ‖q‖ < 1) (hz : z ≠ 0) :
    Ch02.jacobiInfiniteProduct q z = Ch02.jacobiInfiniteSeries q z := by
  by_cases hq : q = 0
  · subst q
    exact Ch02.jacobiTripleProduct_q_zero z
  · rcases exists_gaussianWeightedTailSummand_pairMajorant_bound q z hq_norm 0 with
      ⟨C, _hC_nonneg, hbound⟩
    exact jacobiTripleProduct_of_gaussianWeightedTail_norm_le_pairMajorant q z hq_norm hq hz 0 C
      hbound

end FiniteJTP

end Ch03

namespace Ch02

theorem jacobiTripleProduct (q z : ℂ) (hq : ‖q‖ < 1) (hz : z ≠ 0) :
    jacobiInfiniteProduct q z = jacobiInfiniteSeries q z :=
  Ch03.jacobiTripleProduct_via_finiteJTP q z hq hz

end Ch02

/-! ### Differentiation of the triple product at its simple zero -/

namespace Ch04

section Theorem43

open scoped Topology

open Filter

noncomputable def jacobiSeriesT (Q : ℂ) (n : ℤ) : ℂ → ℂ :=
  fun z => z ^ n * Q ^ (n ^ 2)

noncomputable def jacobiSeriesT' (Q : ℂ) (n : ℤ) : ℂ → ℂ :=
  fun z => (n : ℂ) * z ^ (n - 1) * Q ^ (n ^ 2)

theorem hasDerivAt_jacobiSeriesT (Q : ℂ) (n : ℤ) {z : ℂ} (hz : z ≠ 0) :
    HasDerivAt (jacobiSeriesT Q n) (jacobiSeriesT' Q n z) z := by
  simp only [jacobiSeriesT']
  have h := (hasDerivAt_zpow n z (Or.inl hz)).mul_const (Q ^ (n ^ 2))
  exact h

theorem summable_jacobiSeriesT'_boundNat (Q : ℂ) (hQ : ‖Q‖ < 1) (R : ℝ) :
    Summable (fun n : ℕ => (n : ℝ) * R ^ (n + 1) * ‖Q‖ ^ (n * n)) := by
  have hQnn : 0 ≤ ‖Q‖ := norm_nonneg _
  by_cases hRzero : R = 0
  · refine summable_zero.congr ?_
    intro n
    simp [hRzero, pow_succ, mul_zero, zero_mul]

  have habsR : 0 < |R| := abs_pos.mpr hRzero
  have hQ_pow_tendsto : Tendsto (fun n : ℕ => ‖Q‖ ^ n) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one hQnn hQ
  have hε_pos : 0 < 1 / (2 * |R|) := by positivity
  obtain ⟨N, hN⟩ := Metric.tendsto_atTop.mp hQ_pow_tendsto (1 / (2 * |R|)) hε_pos
  have hN' : ∀ n ≥ N, ‖Q‖ ^ n ≤ 1 / (2 * |R|) := by
    intro n hn
    have hball := hN n hn
    rw [Real.dist_eq, sub_zero, abs_of_nonneg (pow_nonneg hQnn n)] at hball
    exact hball.le

  set g : ℕ → ℝ := fun n => (n : ℝ) * |R| * (1 / 2 : ℝ) ^ n
  have hg_summable : Summable g := by
    have base : Summable (fun n : ℕ => (n : ℝ) ^ 1 * (1 / 2 : ℝ) ^ n) :=
      summable_pow_mul_geometric_of_norm_lt_one (R := ℝ) 1
        (r := (1 / 2 : ℝ)) (by rw [Real.norm_eq_abs]; norm_num)
    have base' : Summable (fun n : ℕ => (n : ℝ) * (1 / 2 : ℝ) ^ n) := by
      simpa using base
    have := base'.mul_right |R|
    refine this.congr fun n => ?_
    simp [g]; ring
  refine hg_summable.of_norm_bounded_eventually ?_
  rw [Nat.cofinite_eq_atTop]
  refine Filter.eventually_atTop.mpr ⟨N, fun n hn => ?_⟩

  rw [Real.norm_eq_abs]
  have habs_n : |((n : ℝ))| = (n : ℝ) := abs_of_nonneg (Nat.cast_nonneg n)
  have habs_pow : |R ^ (n + 1)| = |R| ^ (n + 1) := abs_pow R (n + 1)
  have habs_Q : |‖Q‖ ^ (n * n)| = ‖Q‖ ^ (n * n) :=
    abs_of_nonneg (pow_nonneg hQnn (n * n))
  have habs_f : |(n : ℝ) * R ^ (n + 1) * ‖Q‖ ^ (n * n)| =
      (n : ℝ) * |R| ^ (n + 1) * ‖Q‖ ^ (n * n) := by
    rw [abs_mul, abs_mul, habs_n, habs_pow, habs_Q]
  rw [habs_f]

  have hQ_pow_le : ‖Q‖ ^ (n * n) ≤ (‖Q‖ ^ N) ^ n := by
    rw [← pow_mul]
    exact pow_le_pow_of_le_one hQnn hQ.le (Nat.mul_le_mul_right n hn)

  have hRQ_le_half : |R| * ‖Q‖ ^ N ≤ 1 / 2 := by
    calc |R| * ‖Q‖ ^ N
        ≤ |R| * (1 / (2 * |R|)) := by
          exact mul_le_mul_of_nonneg_left (hN' N le_rfl) habsR.le
      _ = 1 / 2 := by field_simp

  have hpow_RQ_le : (|R| * ‖Q‖ ^ N) ^ n ≤ (1 / 2 : ℝ) ^ n := by
    apply pow_le_pow_left₀ (by positivity) hRQ_le_half n

  calc (n : ℝ) * |R| ^ (n + 1) * ‖Q‖ ^ (n * n)
      ≤ (n : ℝ) * |R| ^ (n + 1) * (‖Q‖ ^ N) ^ n := by
        apply mul_le_mul_of_nonneg_left hQ_pow_le
        exact mul_nonneg (Nat.cast_nonneg n) (pow_nonneg habsR.le _)
    _ = (n : ℝ) * |R| * (|R| * ‖Q‖ ^ N) ^ n := by
        rw [pow_succ, mul_pow]; ring
    _ ≤ (n : ℝ) * |R| * (1 / 2 : ℝ) ^ n := by
        apply mul_le_mul_of_nonneg_left hpow_RQ_le
        exact mul_nonneg (Nat.cast_nonneg n) habsR.le
    _ = g n := by simp [g]

theorem summable_jacobiSeriesT'_boundInt (Q : ℂ) (hQ : ‖Q‖ < 1) (R : ℝ) :
    Summable (fun n : ℤ =>
      (n.natAbs : ℝ) * R ^ (n.natAbs + 1) * ‖Q‖ ^ (n.natAbs * n.natAbs)) := by
  rw [summable_int_iff_summable_nat_and_neg]
  refine ⟨?_, ?_⟩
  · refine (summable_jacobiSeriesT'_boundNat Q hQ R).congr fun n => ?_
    simp
  · refine (summable_jacobiSeriesT'_boundNat Q hQ R).congr fun n => ?_
    simp [Int.natAbs_neg]

private lemma norm_zpow_le_pow_natAbs {y : ℂ} (hy : y ≠ 0) {R : ℝ}
    (hR1 : ‖y‖ ≤ R) (hR2 : ‖y‖⁻¹ ≤ R) (k : ℤ) :
    ‖y‖ ^ k ≤ R ^ k.natAbs := by
  have hy_pos : 0 < ‖y‖ := norm_pos_iff.mpr hy
  by_cases hk : 0 ≤ k
  · have hcast : ((k.natAbs : ℕ) : ℤ) = k := Int.natAbs_of_nonneg hk
    have hrw : ‖y‖ ^ k = ‖y‖ ^ k.natAbs := by
      conv_lhs => rw [← hcast]
      rw [zpow_natCast]
    rw [hrw]
    exact pow_le_pow_left₀ (norm_nonneg _) hR1 k.natAbs
  · push Not at hk
    have hnk_nonneg : 0 ≤ -k := by linarith
    have h_natAbs_eq : (-k).natAbs = k.natAbs := Int.natAbs_neg k
    have hcast : (((-k).natAbs : ℕ) : ℤ) = -k := Int.natAbs_of_nonneg hnk_nonneg
    have hk_eq : k = -((k.natAbs : ℕ) : ℤ) := by
      rw [← h_natAbs_eq, hcast]; ring
    have hrw : ‖y‖ ^ k = (‖y‖⁻¹) ^ k.natAbs := by
      conv_lhs => rw [hk_eq]
      rw [zpow_neg, zpow_natCast, ← inv_pow]
    rw [hrw]
    exact pow_le_pow_left₀ (by positivity) hR2 k.natAbs

theorem norm_jacobiSeriesT'_le (Q : ℂ) (n : ℤ) {y : ℂ} {R : ℝ}
    (hy_ne : y ≠ 0) (hyR : ‖y‖ ≤ R) (hyR' : ‖y‖⁻¹ ≤ R) :
    ‖jacobiSeriesT' Q n y‖ ≤
      (n.natAbs : ℝ) * R ^ (n.natAbs + 1) * ‖Q‖ ^ (n.natAbs * n.natAbs) := by
  have hy_pos : 0 < ‖y‖ := norm_pos_iff.mpr hy_ne
  have hR_pos : 0 < R := lt_of_lt_of_le hy_pos hyR

  have hR_ge_one : 1 ≤ R := by
    have hprod : ‖y‖ * ‖y‖⁻¹ ≤ R * R := mul_le_mul hyR hyR' (by positivity) hR_pos.le
    rw [mul_inv_cancel₀ hy_pos.ne'] at hprod
    nlinarith [hR_pos]

  simp only [jacobiSeriesT', norm_mul]

  have hn_norm : ‖(n : ℂ)‖ = (n.natAbs : ℝ) := by
    rw [Complex.norm_intCast, ← Int.cast_abs, ← Nat.cast_natAbs]
  rw [hn_norm]

  have h_y : ‖y ^ (n - 1)‖ ≤ R ^ (n.natAbs + 1) := by
    rw [norm_zpow]
    have hb := norm_zpow_le_pow_natAbs hy_ne hyR hyR' (n - 1)

    have hle : (n - 1).natAbs ≤ n.natAbs + 1 := by omega
    calc ‖y‖ ^ (n - 1) ≤ R ^ (n - 1).natAbs := hb
      _ ≤ R ^ (n.natAbs + 1) :=
        pow_le_pow_right₀ hR_ge_one hle

  have h_Q : ‖Q ^ (n ^ 2)‖ = ‖Q‖ ^ (n.natAbs * n.natAbs) := by
    have hsq_nonneg : (0 : ℤ) ≤ n ^ 2 := sq_nonneg n
    have hnatAbs_eq : (n ^ 2).natAbs = n.natAbs * n.natAbs := by
      rw [sq, Int.natAbs_mul]
    have hsq_eq : ((n.natAbs * n.natAbs : ℕ) : ℤ) = n ^ 2 := by
      rw [← hnatAbs_eq, Int.natAbs_of_nonneg hsq_nonneg]
    rw [show (n^2 : ℤ) = ((n.natAbs * n.natAbs : ℕ) : ℤ) from hsq_eq.symm,
        zpow_natCast, norm_pow]
  rw [h_Q]

  have h_nonneg : 0 ≤ (n.natAbs : ℝ) * ‖Q‖ ^ (n.natAbs * n.natAbs) :=
    mul_nonneg (Nat.cast_nonneg _) (pow_nonneg (norm_nonneg _) _)
  have h_yQ_bound :
      (n.natAbs : ℝ) * ‖y ^ (n - 1)‖ * ‖Q‖ ^ (n.natAbs * n.natAbs) ≤
      (n.natAbs : ℝ) * R ^ (n.natAbs + 1) * ‖Q‖ ^ (n.natAbs * n.natAbs) := by
    have hn_nonneg : 0 ≤ (n.natAbs : ℝ) := Nat.cast_nonneg _
    have hQ_nonneg : 0 ≤ ‖Q‖ ^ (n.natAbs * n.natAbs) := pow_nonneg (norm_nonneg _) _
    nlinarith [h_y, norm_nonneg (y ^ (n - 1))]


  convert h_yQ_bound using 1

theorem hasDerivAt_jacobiInfiniteSeries (Q : ℂ) (hQ : ‖Q‖ < 1) {y : ℂ} (hy : y ≠ 0) :
    HasDerivAt (fun z => Ch02.jacobiInfiniteSeries Q z)
      (∑' n : ℤ, jacobiSeriesT' Q n y) y := by
  have hy_pos : 0 < ‖y‖ := norm_pos_iff.mpr hy

  set r : ℝ := ‖y‖ / 2 with hr_def
  have hr_pos : 0 < r := half_pos hy_pos

  set R : ℝ := max (3 * ‖y‖ / 2) (2 / ‖y‖) with hR_def
  have hR_le_norm : 3 * ‖y‖ / 2 ≤ R := le_max_left _ _
  have hR_le_inv : 2 / ‖y‖ ≤ R := le_max_right _ _
  have hR_pos : 0 < R := lt_of_lt_of_le (by positivity : (0 : ℝ) < 3 * ‖y‖ / 2) hR_le_norm

  let t : Set ℂ := Metric.ball y r
  have ht_open : IsOpen t := Metric.isOpen_ball
  have ht_y : y ∈ t := Metric.mem_ball_self hr_pos
  have ht_preconn : IsPreconnected t := (convex_ball y r).isPreconnected

  have h_ball_norm : ∀ z ∈ t, ‖z‖ ≤ 3 * ‖y‖ / 2 ∧ ‖y‖ / 2 ≤ ‖z‖ := by
    intro z hz
    rw [Metric.mem_ball, dist_eq_norm] at hz
    have h_upper : ‖z‖ ≤ ‖y‖ + r := by
      have := norm_le_norm_add_norm_sub' y z
      have h' : ‖z - y‖ = ‖y - z‖ := norm_sub_rev z y
      have h1 : ‖z‖ ≤ ‖y‖ + ‖z - y‖ := by
        have := norm_sub_norm_le z y
        linarith
      linarith [hz.le]
    have h_lower : ‖y‖ - r ≤ ‖z‖ := by
      have h1 : ‖y‖ - ‖z‖ ≤ ‖y - z‖ := norm_sub_norm_le y z
      have h' : ‖y - z‖ = ‖z - y‖ := norm_sub_rev y z
      rw [h'] at h1
      linarith [hz.le]
    refine ⟨?_, ?_⟩
    · simp only [hr_def] at h_upper; linarith
    · simp only [hr_def] at h_lower; linarith

  have h_ball_ne : ∀ z ∈ t, z ≠ 0 := by
    intro z hz hz_zero
    have hzn := (h_ball_norm z hz).2
    rw [hz_zero, norm_zero] at hzn
    linarith
  have h_ball_inv : ∀ z ∈ t, ‖z‖⁻¹ ≤ R := by
    intro z hz
    have h_lower := (h_ball_norm z hz).2
    have h_z_pos : 0 < ‖z‖ := lt_of_lt_of_le (half_pos hy_pos) h_lower
    have : ‖z‖⁻¹ ≤ (‖y‖ / 2)⁻¹ := by
      exact inv_anti₀ (half_pos hy_pos) h_lower
    have heq : (‖y‖ / 2)⁻¹ = 2 / ‖y‖ := by
      rw [inv_div]
    rw [heq] at this
    linarith [hR_le_inv]
  have h_ball_le_R : ∀ z ∈ t, ‖z‖ ≤ R := by
    intro z hz
    have h_upper := (h_ball_norm z hz).1
    linarith [hR_le_norm]

  refine hasDerivAt_tsum_of_isPreconnected
    (u := fun n : ℤ =>
      (n.natAbs : ℝ) * R ^ (n.natAbs + 1) * ‖Q‖ ^ (n.natAbs * n.natAbs))
    (g := fun n => jacobiSeriesT Q n)
    (g' := fun n => jacobiSeriesT' Q n)
    (summable_jacobiSeriesT'_boundInt Q hQ R)
    ht_open ht_preconn ?_ ?_ ht_y ?_ ht_y
  ·
    intro n z hz
    exact hasDerivAt_jacobiSeriesT Q n (h_ball_ne z hz)
  ·
    intro n z hz
    exact norm_jacobiSeriesT'_le Q n (h_ball_ne z hz)
      (h_ball_le_R z hz) (h_ball_inv z hz)
  ·
    have := Ch02.summable_jacobiInfiniteSeries_terms Q y hQ
    exact this.congr (fun n => rfl)

theorem hasDerivAt_oneAddInvMul_negQ {Q : ℂ} (hQ_ne : Q ≠ 0) :
    HasDerivAt (fun z : ℂ => 1 + z⁻¹ * Q) (-Q⁻¹) (-Q) := by
  have hnegQ_ne : (-Q : ℂ) ≠ 0 := neg_ne_zero.mpr hQ_ne

  have h1 : HasDerivAt (fun z : ℂ => z⁻¹) (-((-Q : ℂ) ^ 2)⁻¹) (-Q) := hasDerivAt_inv hnegQ_ne

  have h2 : HasDerivAt (fun z : ℂ => z⁻¹ * Q) (-((-Q : ℂ) ^ 2)⁻¹ * Q) (-Q) := h1.mul_const Q

  have h3 : HasDerivAt (fun z : ℂ => 1 + z⁻¹ * Q) (-((-Q : ℂ) ^ 2)⁻¹ * Q) (-Q) :=
    h2.const_add 1

  have hval : -((-Q : ℂ) ^ 2)⁻¹ * Q = -Q⁻¹ := by
    have hsq : (-Q : ℂ) ^ 2 = Q ^ 2 := by ring
    rw [hsq]; field_simp
  rw [← hval]
  exact h3

theorem hasDerivAt_mul_of_left_vanish {g R : ℂ → ℂ} {g' x : ℂ}
    (hg : HasDerivAt g g' x) (hg0 : g x = 0) (hR : ContinuousAt R x) :
    HasDerivAt (fun z => g z * R z) (g' * R x) x := by
  rw [hasDerivAt_iff_tendsto_slope]
  have h_slope_g : Tendsto (fun y => (y - x)⁻¹ • (g y - g x)) (𝓝[≠] x) (𝓝 g') := by
    rw [hasDerivAt_iff_tendsto_slope] at hg
    exact hg
  have h_slope_g' : Tendsto (fun y => (y - x)⁻¹ • g y) (𝓝[≠] x) (𝓝 g') := by
    refine h_slope_g.congr' ?_
    filter_upwards with y
    rw [hg0]; simp
  have hR_lim : Tendsto R (𝓝[≠] x) (𝓝 (R x)) :=
    (hR.tendsto).mono_left nhdsWithin_le_nhds

  have h_mul : Tendsto (fun y => (y - x)⁻¹ • (g y * R y - g x * R x))
      (𝓝[≠] x) (𝓝 (g' * R x)) := by
    refine (h_slope_g'.mul hR_lim).congr' ?_
    filter_upwards with y
    rw [hg0]; simp; ring
  exact h_mul

private theorem summable_norm_jacobiProduct_odd_tail_shifted
    (Q c : ℂ) (hQ : ‖Q‖ < 1) :
    Summable fun n : ℕ => ‖c * Q ^ (2 * (n + 2) - 1)‖ := by

  have h_geom : Summable fun n : ℕ => ‖c‖ * ‖Q‖ ^ (2 * n + 3) := by
    have hQnn : 0 ≤ ‖Q‖ := norm_nonneg _
    have h_base : Summable fun n : ℕ => ‖Q‖ ^ n :=
      summable_geometric_of_lt_one hQnn hQ

    have h_sq : Summable fun n : ℕ => (‖Q‖ ^ 2) ^ n := by
      refine summable_geometric_of_lt_one (by positivity) ?_
      calc ‖Q‖ ^ 2 = ‖Q‖ * ‖Q‖ := by ring
        _ < 1 * 1 := mul_lt_mul' hQ.le hQ hQnn one_pos
        _ = 1 := one_mul 1
    have h_scaled : Summable fun n : ℕ => ‖Q‖ ^ 3 * (‖Q‖ ^ 2) ^ n :=
      h_sq.mul_left _
    have h_pow_eq : ∀ n : ℕ, ‖Q‖ ^ (2 * n + 3) = ‖Q‖ ^ 3 * (‖Q‖ ^ 2) ^ n := by
      intro n
      rw [show 2 * n + 3 = 3 + 2 * n from by ring, pow_add, pow_mul]
    refine (h_scaled.mul_left ‖c‖).congr fun n => ?_
    rw [h_pow_eq n]
  refine h_geom.congr fun n => ?_
  rw [norm_mul, norm_pow]
  have h_exp : 2 * (n + 2) - 1 = 2 * n + 3 := by omega
  rw [h_exp]

theorem multipliable_jacobiProductOddFactor_shifted
    (Q c : ℂ) (hQ : ‖Q‖ < 1) :
    Multipliable fun n : ℕ => 1 + c * Q ^ (2 * (n + 2) - 1) :=
  multipliable_one_add_of_summable
    (summable_norm_jacobiProduct_odd_tail_shifted Q c hQ)

private theorem jacobiProductOddFactor_zinv_zero (Q z : ℂ) :
    Ch02.jacobiProductOddFactor Q z⁻¹ 0 = 1 + z⁻¹ * Q := by
  simp [Ch02.jacobiProductOddFactor]

private theorem jacobiProductOddFactor_zinv_succ (Q z : ℂ) (k : ℕ) :
    Ch02.jacobiProductOddFactor Q z⁻¹ (k + 1) = 1 + z⁻¹ * Q ^ (2 * (k + 2) - 1) := by
  simp [Ch02.jacobiProductOddFactor]

theorem multipliable_jacobiProductOddFactor_zinv_shifted
    (Q z : ℂ) (hQ : ‖Q‖ < 1) :
    Multipliable fun k : ℕ => Ch02.jacobiProductOddFactor Q z⁻¹ (k + 1) := by
  have h := multipliable_jacobiProductOddFactor_shifted Q z⁻¹ hQ
  refine h.congr fun k => ?_
  exact (jacobiProductOddFactor_zinv_succ Q z k).symm

theorem tprod_jacobiProductOddFactor_zinv_split (Q z : ℂ) (hQ : ‖Q‖ < 1) :
    (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z⁻¹ k) =
      (1 + z⁻¹ * Q) *
        (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z⁻¹ (k + 1)) := by
  have h := tprod_eq_zero_mul'
    (multipliable_jacobiProductOddFactor_zinv_shifted Q z hQ)
  rw [jacobiProductOddFactor_zinv_zero] at h
  exact h

theorem jacobiInfiniteProduct_eq_triple_tprod (Q z : ℂ) (hQ : ‖Q‖ < 1) :
    Ch02.jacobiInfiniteProduct Q z =
      (∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) *
      (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z k) *
      (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z⁻¹ k) := by
  have h_even := Ch02.multipliable_jacobiProductEvenFactor Q hQ
  have h_z := Ch02.multipliable_jacobiProductOddFactor Q z hQ
  have h_zinv := Ch02.multipliable_jacobiProductOddFactor Q z⁻¹ hQ
  have hP_triple : HasProd
      (fun k : ℕ => Ch02.jacobiProductEvenFactor Q k *
                    Ch02.jacobiProductOddFactor Q z k *
                    Ch02.jacobiProductOddFactor Q z⁻¹ k)
      ((∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) *
       (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z k) *
       (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z⁻¹ k)) :=
    (h_even.hasProd.mul h_z.hasProd).mul h_zinv.hasProd
  rw [Ch02.jacobiInfiniteProduct_eq_tprod_natFactor]
  exact hP_triple.tprod_eq

theorem jacobiInfiniteProduct_factor_at_zeroOdd (Q z : ℂ) (hQ : ‖Q‖ < 1) :
    Ch02.jacobiInfiniteProduct Q z = (1 + z⁻¹ * Q) *
      ((∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) *
       (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z k) *
       (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z⁻¹ (k + 1))) := by
  rw [jacobiInfiniteProduct_eq_triple_tprod Q z hQ,
      tprod_jacobiProductOddFactor_zinv_split Q z hQ]
  ring

private theorem jacobiProductOddFactor_negQ_eq_even (Q : ℂ) (k : ℕ) :
    Ch02.jacobiProductOddFactor Q (-Q) k = Ch02.jacobiProductEvenFactor Q k := by
  show 1 + -Q * Q ^ (2 * (k + 1) - 1) = 1 - Q ^ (2 * (k + 1))
  have hexp : 2 * (k + 1) = (2 * (k + 1) - 1) + 1 := by omega
  rw [show Q ^ (2 * (k + 1)) = Q ^ (2 * (k + 1) - 1) * Q by rw [← pow_succ, ← hexp]]
  ring

private theorem jacobiProductOddFactor_invNegQ_succ_eq_even
    (Q : ℂ) (hQ : Q ≠ 0) (k : ℕ) :
    Ch02.jacobiProductOddFactor Q (-Q)⁻¹ (k + 1) = Ch02.jacobiProductEvenFactor Q k := by
  simp only [Ch02.jacobiProductOddFactor, Ch02.jacobiProductEvenFactor]

  have hinv : (-Q : ℂ)⁻¹ = -Q⁻¹ := by
    rw [neg_inv]
  rw [hinv]

  have hexp : 2 * (k + 1 + 1) - 1 = 2 * (k + 1) + 1 := by omega
  rw [hexp, pow_add, pow_one]
  have hQ_pow : Q⁻¹ * (Q ^ (2 * (k + 1)) * Q) = Q ^ (2 * (k + 1)) := by
    field_simp
  linear_combination -hQ_pow

theorem tprod_jacobiProductOddFactor_negQ
    (Q : ℂ) :
    (∏' k : ℕ, Ch02.jacobiProductOddFactor Q (-Q) k) =
      ∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k := by
  refine tprod_congr fun k => ?_
  exact jacobiProductOddFactor_negQ_eq_even Q k

theorem tprod_jacobiProductOddFactor_invNegQ_shifted
    (Q : ℂ) (hQ : Q ≠ 0) :
    (∏' k : ℕ, Ch02.jacobiProductOddFactor Q (-Q)⁻¹ (k + 1)) =
      ∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k := by
  refine tprod_congr fun k => ?_
  exact jacobiProductOddFactor_invNegQ_succ_eq_even Q hQ k

theorem jacobiProductMod_at_negQ (Q : ℂ) (hQ : Q ≠ 0) :
    ((∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) *
     (∏' k : ℕ, Ch02.jacobiProductOddFactor Q (-Q) k) *
     (∏' k : ℕ, Ch02.jacobiProductOddFactor Q (-Q)⁻¹ (k + 1))) =
      (∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) ^ 3 := by
  rw [tprod_jacobiProductOddFactor_negQ Q,
      tprod_jacobiProductOddFactor_invNegQ_shifted Q hQ]
  ring

theorem jacobiSeriesT'_at_negQ (Q : ℂ) (hQ : Q ≠ 0) (n : ℤ) :
    jacobiSeriesT' Q n (-Q) =
      (n : ℂ) * (-1) ^ (n - 1) * Q ^ (n ^ 2 + n - 1) := by
  simp only [jacobiSeriesT']
  have h1 : (-Q : ℂ) ^ (n - 1) = (-1) ^ (n - 1) * Q ^ (n - 1) := by
    rw [show (-Q : ℂ) = (-1 : ℂ) * Q from by ring]
    rw [mul_zpow]
  have hQ_mul : Q ^ (n - 1) * Q ^ (n ^ 2) = Q ^ (n ^ 2 + n - 1) := by
    rw [← zpow_add₀ hQ]
    congr 1; ring
  rw [h1]
  rw [show (n : ℂ) * ((-1) ^ (n - 1) * Q ^ (n - 1)) * Q ^ (n ^ 2) =
          (n : ℂ) * (-1) ^ (n - 1) * (Q ^ (n - 1) * Q ^ (n ^ 2)) from by ring]
  rw [hQ_mul]

theorem jacobiSeriesT'_pair_at_negQ (Q : ℂ) (hQ : Q ≠ 0) (n : ℕ) :
    jacobiSeriesT' Q n (-Q) + jacobiSeriesT' Q (-(1 + (n : ℤ))) (-Q) =
      -Q⁻¹ * ((-1) ^ n * (2 * (n : ℂ) + 1) * Q ^ ((n : ℕ) * (n + 1))) := by





  rw [jacobiSeriesT'_at_negQ Q hQ n,
      jacobiSeriesT'_at_negQ Q hQ (-(1 + n))]

  have h_n_exp : ((n : ℤ) ^ 2 + (n : ℤ) - 1 : ℤ) = ((n * (n + 1) : ℕ) : ℤ) - 1 := by
    push_cast; ring
  have h_neg1n : (-1 : ℂ) ^ ((n : ℤ) - 1) = -((-1) ^ n : ℂ) := by
    have : ((n : ℤ) - 1 : ℤ) = (n : ℤ) + (-1 : ℤ) := by ring
    rw [this, zpow_add₀ (by norm_num : (-1 : ℂ) ≠ 0), zpow_neg, zpow_one]
    have hn_nat : ((-1 : ℂ)) ^ ((n : ℤ)) = (-1 : ℂ) ^ n := by
      rw [zpow_natCast]
    rw [hn_nat]; ring


  have h_neg_n_exp : ((-(1 + (n : ℤ))) ^ 2 + (-(1 + (n : ℤ))) - 1 : ℤ) =
      ((n * (n + 1) : ℕ) : ℤ) - 1 := by
    push_cast; ring

  have h_neg1_paired : (-1 : ℂ) ^ (-(1 + (n : ℤ)) - 1) = ((-1) ^ n : ℂ) := by
    have : (-(1 + (n : ℤ)) - 1 : ℤ) = -((n : ℤ) + 2) := by ring
    rw [this, zpow_neg]
    have heq : (-1 : ℂ) ^ ((n : ℤ) + 2) = (-1 : ℂ) ^ n := by
      have : ((n : ℤ) + 2 : ℤ) = ((n + 2 : ℕ) : ℤ) := by push_cast; ring
      rw [this, zpow_natCast]
      rw [show (n + 2 : ℕ) = n + 1 + 1 from rfl, pow_succ, pow_succ]
      ring
    rw [heq]
    rcases Nat.even_or_odd n with he | ho
    · rw [he.neg_one_pow]; simp
    · rw [ho.neg_one_pow]; simp

  have h_neg_n_cast : ((-(1 + (n : ℤ)) : ℤ) : ℂ) = -(1 + (n : ℂ)) := by push_cast; ring
  rw [h_n_exp, h_neg_n_exp, h_neg1n, h_neg1_paired, h_neg_n_cast]

  have h_Q_split : Q ^ (((n * (n + 1) : ℕ) : ℤ) - 1) = Q ^ ((n * (n + 1) : ℕ)) * Q⁻¹ := by
    rw [zpow_sub₀ hQ, zpow_one, zpow_natCast, div_eq_mul_inv]
  rw [h_Q_split]
  push_cast
  ring

theorem summable_jacobiSeriesT'_at (Q : ℂ) (hQ : ‖Q‖ < 1) {y : ℂ} (hy : y ≠ 0) :
    Summable fun n : ℤ => jacobiSeriesT' Q n y := by
  have hy_pos : 0 < ‖y‖ := norm_pos_iff.mpr hy
  set R : ℝ := max ‖y‖ ‖y‖⁻¹ + 1 with hR_def
  have hR_pos : 0 < R := by
    have h1 : 0 ≤ max ‖y‖ ‖y‖⁻¹ := le_max_iff.mpr (Or.inl hy_pos.le)
    linarith
  have hyR : ‖y‖ ≤ R := by
    have h1 : ‖y‖ ≤ max ‖y‖ ‖y‖⁻¹ := le_max_left _ _
    linarith
  have hyR' : ‖y‖⁻¹ ≤ R := by
    have h1 : ‖y‖⁻¹ ≤ max ‖y‖ ‖y‖⁻¹ := le_max_right _ _
    linarith
  refine (summable_jacobiSeriesT'_boundInt Q hQ R).of_norm_bounded ?_
  intro n
  exact norm_jacobiSeriesT'_le Q n hy hyR hyR'

theorem summable_jacobiSeriesT'_negQ_nat (Q : ℂ) (hQ : ‖Q‖ < 1) (hQ_ne : Q ≠ 0) :
    Summable fun n : ℕ => jacobiSeriesT' Q n (-Q) := by
  have hnegQ_ne : (-Q : ℂ) ≠ 0 := neg_ne_zero.mpr hQ_ne
  have h := summable_jacobiSeriesT'_at Q hQ hnegQ_ne
  rw [summable_int_iff_summable_nat_and_neg] at h
  exact h.1

theorem summable_jacobiSeriesT'_negQ_neg (Q : ℂ) (hQ : ‖Q‖ < 1) (hQ_ne : Q ≠ 0) :
    Summable fun n : ℕ => jacobiSeriesT' Q (-((n : ℤ) + 1)) (-Q) := by
  have hnegQ_ne : (-Q : ℂ) ≠ 0 := neg_ne_zero.mpr hQ_ne
  have h := summable_jacobiSeriesT'_at Q hQ hnegQ_ne


  have h_comp : Summable fun n : ℕ => jacobiSeriesT' Q (Int.negSucc n) (-Q) :=
    h.comp_injective (i := Int.negSucc) (@Int.negSucc.inj)
  refine h_comp.congr fun n => ?_
  rfl

theorem tsum_jacobiSeriesT'_negQ_paired (Q : ℂ) (hQ : ‖Q‖ < 1) (hQ_ne : Q ≠ 0) :
    (∑' n : ℤ, jacobiSeriesT' Q n (-Q)) =
      ∑' n : ℕ, (jacobiSeriesT' Q n (-Q) + jacobiSeriesT' Q (-((n : ℤ) + 1)) (-Q)) := by
  have h_nat := summable_jacobiSeriesT'_negQ_nat Q hQ hQ_ne
  have h_neg := summable_jacobiSeriesT'_negQ_neg Q hQ hQ_ne
  have hs_nat : HasSum (fun n : ℕ => jacobiSeriesT' Q n (-Q))
      (∑' n : ℕ, jacobiSeriesT' Q n (-Q)) := h_nat.hasSum
  have hs_neg : HasSum (fun n : ℕ => jacobiSeriesT' Q (-((n : ℤ) + 1)) (-Q))
      (∑' n : ℕ, jacobiSeriesT' Q (-((n : ℤ) + 1)) (-Q)) := h_neg.hasSum
  have hs_int : HasSum (fun n : ℤ => jacobiSeriesT' Q n (-Q))
      ((∑' n : ℕ, jacobiSeriesT' Q n (-Q)) +
       ∑' n : ℕ, jacobiSeriesT' Q (-((n : ℤ) + 1)) (-Q)) :=
    HasSum.of_nat_of_neg_add_one hs_nat hs_neg
  rw [hs_int.tsum_eq, ← h_nat.tsum_add h_neg]

theorem tsum_jacobiSeriesT'_negQ_closed (Q : ℂ) (hQ : ‖Q‖ < 1) (hQ_ne : Q ≠ 0) :
    (∑' n : ℤ, jacobiSeriesT' Q n (-Q)) =
      -Q⁻¹ * ∑' n : ℕ,
        ((-1) ^ n * (2 * (n : ℂ) + 1) * Q ^ (n * (n + 1))) := by
  rw [tsum_jacobiSeriesT'_negQ_paired Q hQ hQ_ne]
  rw [← tsum_mul_left]
  refine tsum_congr fun n => ?_
  have h := jacobiSeriesT'_pair_at_negQ Q hQ_ne n
  rw [show (-((n : ℤ) + 1) : ℤ) = -(1 + (n : ℤ)) from by ring]
  exact h

theorem hasDerivAt_jacobiInfiniteProduct (Q : ℂ) (hQ : ‖Q‖ < 1) {y : ℂ} (hy : y ≠ 0) :
    HasDerivAt (fun z => Ch02.jacobiInfiniteProduct Q z)
      (∑' n : ℤ, jacobiSeriesT' Q n y) y := by
  have h_series := hasDerivAt_jacobiInfiniteSeries Q hQ hy
  refine h_series.congr_of_eventuallyEq ?_
  have h_mem : y ∈ ({0} : Set ℂ)ᶜ := hy
  have h_open : IsOpen (({0} : Set ℂ)ᶜ) := isOpen_compl_singleton
  filter_upwards [h_open.mem_nhds h_mem] with z hz
  have hz_ne : z ≠ 0 := hz
  exact Ch02.jacobiTripleProduct Q z hQ hz_ne

theorem continuousAt_jacobiProductOddFactor_z_tprod (Q : ℂ) (hQ : ‖Q‖ < 1) :
    ContinuousAt (fun z : ℂ => ∏' k : ℕ, Ch02.jacobiProductOddFactor Q z k) (-Q) := by

  set K : Set ℂ := Metric.closedBall (-Q) 1
  have hK_compact : IsCompact K := isCompact_closedBall _ _
  have hK_mem : (-Q : ℂ) ∈ K := Metric.mem_closedBall_self zero_le_one

  set u : ℕ → ℝ := fun k => (‖Q‖ + 2) * ‖Q‖ ^ (2 * k + 1)
  have hQnn : 0 ≤ ‖Q‖ := norm_nonneg _
  have hu_summable : Summable u := by
    have h_sq : Summable fun k : ℕ => (‖Q‖ ^ 2) ^ k := by
      refine summable_geometric_of_lt_one (by positivity) ?_
      calc ‖Q‖ ^ 2 = ‖Q‖ * ‖Q‖ := by ring
        _ < 1 * 1 := mul_lt_mul' hQ.le hQ hQnn one_pos
        _ = 1 := one_mul 1
    have h_scaled : Summable fun k : ℕ => ‖Q‖ * (‖Q‖ ^ 2) ^ k := h_sq.mul_left _
    have h_pow_eq : ∀ k : ℕ, ‖Q‖ ^ (2 * k + 1) = ‖Q‖ * (‖Q‖ ^ 2) ^ k := by
      intro k; rw [show 2 * k + 1 = 1 + 2 * k from by ring, pow_add, pow_one, pow_mul]
    refine ((h_scaled.mul_left (‖Q‖ + 2)).congr fun k => ?_)
    simp only [u]
    rw [h_pow_eq k]

  have h_bound : ∀ᶠ k in atTop, ∀ z ∈ K, ‖z * Q ^ (2 * (k + 1) - 1)‖ ≤ u k := by
    refine Filter.eventually_atTop.mpr ⟨0, fun k _ z hz => ?_⟩
    have hz_norm : ‖z‖ ≤ ‖Q‖ + 1 := by
      rw [Metric.mem_closedBall, dist_eq_norm] at hz
      have h := norm_sub_norm_le z (-Q)
      have : ‖-Q‖ = ‖Q‖ := norm_neg Q
      linarith
    have h_exp : 2 * (k + 1) - 1 = 2 * k + 1 := by omega
    rw [norm_mul, norm_pow, h_exp]
    have hQ_pow : ‖Q‖ ^ (2 * k + 1) = ‖Q‖ ^ (2 * k + 1) := rfl
    calc ‖z‖ * ‖Q‖ ^ (2 * k + 1)
        ≤ (‖Q‖ + 1) * ‖Q‖ ^ (2 * k + 1) :=
          mul_le_mul_of_nonneg_right hz_norm (pow_nonneg hQnn _)
      _ ≤ (‖Q‖ + 2) * ‖Q‖ ^ (2 * k + 1) := by
          apply mul_le_mul_of_nonneg_right
          · linarith
          · exact pow_nonneg hQnn _

  have h_cts : ∀ k : ℕ, ContinuousOn (fun z : ℂ => z * Q ^ (2 * (k + 1) - 1)) K := by
    intro k
    fun_prop

  have h_uniform := Summable.hasProdUniformlyOn_nat_one_add (R := ℂ) hK_compact
    hu_summable h_bound h_cts

  have h_continuousOn : ContinuousOn
      (fun z => ∏' k : ℕ, (1 + z * Q ^ (2 * (k + 1) - 1))) K := by
    have h_uniformly := h_uniform.tendstoUniformlyOn
    refine h_uniformly.continuousOn (Filter.Frequently.of_forall fun s => ?_)
    exact continuousOn_finsetProd _ fun i _ => by fun_prop

  have hK_nhds : K ∈ 𝓝 (-Q : ℂ) := by
    apply Metric.closedBall_mem_nhds
    exact one_pos

  have h_continuousAt : ContinuousAt
      (fun z => ∏' k : ℕ, (1 + z * Q ^ (2 * (k + 1) - 1))) (-Q) :=
    h_continuousOn.continuousAt hK_nhds

  have h_eq : (fun z : ℂ => ∏' k : ℕ, Ch02.jacobiProductOddFactor Q z k) =
      fun z => ∏' k : ℕ, (1 + z * Q ^ (2 * (k + 1) - 1)) := by
    funext z
    refine tprod_congr fun k => ?_
    simp [Ch02.jacobiProductOddFactor]
  rw [h_eq]
  exact h_continuousAt

theorem continuousAt_jacobiProductOddFactor_zinv_shifted_tprod
    (Q : ℂ) (hQ : ‖Q‖ < 1) (hQ_ne : Q ≠ 0) :
    ContinuousAt
      (fun z : ℂ => ∏' k : ℕ, Ch02.jacobiProductOddFactor Q z⁻¹ (k + 1)) (-Q) := by
  have hQnn : 0 ≤ ‖Q‖ := norm_nonneg _
  have hQ_pos : 0 < ‖Q‖ := norm_pos_iff.mpr hQ_ne

  set r : ℝ := ‖Q‖ / 2 with hr_def
  have hr_pos : 0 < r := half_pos hQ_pos
  set K : Set ℂ := Metric.closedBall (-Q) r
  have hK_compact : IsCompact K := isCompact_closedBall _ _

  set u : ℕ → ℝ := fun k => 2 * ‖Q‖ ^ (2 * k + 2)
  have hu_summable : Summable u := by
    have h_sq : Summable fun k : ℕ => (‖Q‖ ^ 2) ^ k := by
      refine summable_geometric_of_lt_one (by positivity) ?_
      calc ‖Q‖ ^ 2 = ‖Q‖ * ‖Q‖ := by ring
        _ < 1 * 1 := mul_lt_mul' hQ.le hQ hQnn one_pos
        _ = 1 := one_mul 1
    have h_scaled : Summable fun k : ℕ => ‖Q‖ ^ 2 * (‖Q‖ ^ 2) ^ k := h_sq.mul_left _
    have h_pow_eq : ∀ k : ℕ, ‖Q‖ ^ (2 * k + 2) = ‖Q‖ ^ 2 * (‖Q‖ ^ 2) ^ k := by
      intro k; rw [show 2 * k + 2 = 2 + 2 * k from by ring, pow_add, pow_mul]
    refine ((h_scaled.mul_left 2).congr fun k => ?_)
    simp only [u]
    rw [h_pow_eq k]

  have hK_ne_zero : ∀ z ∈ K, z ≠ 0 := by
    intro z hz hz_zero
    rw [Metric.mem_closedBall, dist_eq_norm, hz_zero, zero_sub, neg_neg] at hz
    linarith
  have hK_inv_bound : ∀ z ∈ K, ‖z⁻¹‖ ≤ 2 / ‖Q‖ := by
    intro z hz
    have hz_ne := hK_ne_zero z hz
    rw [Metric.mem_closedBall, dist_eq_norm] at hz
    have h_lower : ‖Q‖ / 2 ≤ ‖z‖ := by
      have h := norm_sub_norm_le (-Q) z
      have h' : ‖-Q‖ = ‖Q‖ := norm_neg Q
      have hsub : ‖-Q - z‖ = ‖z - (-Q)‖ := norm_sub_rev (-Q) z
      rw [hsub] at h
      rw [h'] at h
      linarith
    have hz_pos : 0 < ‖z‖ := lt_of_lt_of_le (half_pos hQ_pos) h_lower
    rw [norm_inv]
    rw [show (2 : ℝ) / ‖Q‖ = (‖Q‖ / 2)⁻¹ from by rw [inv_div]]
    exact inv_anti₀ (half_pos hQ_pos) h_lower

  have h_bound : ∀ᶠ k in atTop, ∀ z ∈ K,
      ‖z⁻¹ * Q ^ (2 * (k + 2) - 1)‖ ≤ u k := by
    refine Filter.eventually_atTop.mpr ⟨0, fun k _ z hz => ?_⟩
    have hz_inv_bound : ‖z⁻¹‖ ≤ 2 / ‖Q‖ := hK_inv_bound z hz
    have h_exp : 2 * (k + 2) - 1 = 2 * k + 3 := by omega
    rw [norm_mul, norm_pow, h_exp]
    calc ‖z⁻¹‖ * ‖Q‖ ^ (2 * k + 3)
        ≤ (2 / ‖Q‖) * ‖Q‖ ^ (2 * k + 3) :=
          mul_le_mul_of_nonneg_right hz_inv_bound (pow_nonneg hQnn _)
      _ = 2 * (‖Q‖ ^ (2 * k + 3) / ‖Q‖) := by ring
      _ = 2 * ‖Q‖ ^ (2 * k + 2) := by
          congr 1
          rw [show 2 * k + 3 = (2 * k + 2) + 1 from rfl, pow_succ]
          field_simp

  have h_cts : ∀ k : ℕ, ContinuousOn (fun z : ℂ => z⁻¹ * Q ^ (2 * (k + 2) - 1)) K := by
    intro k
    refine ContinuousOn.mul ?_ continuousOn_const
    exact continuousOn_inv₀.mono (fun z hz => hK_ne_zero z hz)

  have h_uniform := Summable.hasProdUniformlyOn_nat_one_add (R := ℂ) hK_compact
    hu_summable h_bound h_cts
  have h_continuousOn : ContinuousOn
      (fun z => ∏' k : ℕ, (1 + z⁻¹ * Q ^ (2 * (k + 2) - 1))) K := by
    refine h_uniform.tendstoUniformlyOn.continuousOn (Filter.Frequently.of_forall fun s => ?_)
    refine continuousOn_finsetProd _ fun i _ => ?_
    refine ContinuousOn.add continuousOn_const ?_
    exact h_cts i
  have hK_nhds : K ∈ 𝓝 (-Q : ℂ) := Metric.closedBall_mem_nhds _ hr_pos
  have h_continuousAt : ContinuousAt
      (fun z => ∏' k : ℕ, (1 + z⁻¹ * Q ^ (2 * (k + 2) - 1))) (-Q) :=
    h_continuousOn.continuousAt hK_nhds

  have h_eq : (fun z : ℂ => ∏' k : ℕ, Ch02.jacobiProductOddFactor Q z⁻¹ (k + 1)) =
      fun z => ∏' k : ℕ, (1 + z⁻¹ * Q ^ (2 * (k + 2) - 1)) := by
    funext z
    refine tprod_congr fun k => ?_
    simp [Ch02.jacobiProductOddFactor]
  rw [h_eq]
  exact h_continuousAt

theorem continuousAt_jacobiProductMod (Q : ℂ) (hQ : ‖Q‖ < 1) (hQ_ne : Q ≠ 0) :
    ContinuousAt (fun z : ℂ =>
      (∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) *
      (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z k) *
      (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z⁻¹ (k + 1))) (-Q) := by
  have h1 : ContinuousAt (fun _ : ℂ => ∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) (-Q) :=
    continuousAt_const
  have h2 := continuousAt_jacobiProductOddFactor_z_tprod Q hQ
  have h3 := continuousAt_jacobiProductOddFactor_zinv_shifted_tprod Q hQ hQ_ne
  exact (h1.mul h2).mul h3

theorem hasDerivAt_jacobiInfiniteProduct_at_negQ_product
    (Q : ℂ) (hQ : ‖Q‖ < 1) (hQ_ne : Q ≠ 0) :
    HasDerivAt (fun z : ℂ => Ch02.jacobiInfiniteProduct Q z)
      (-Q⁻¹ * (∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) ^ 3) (-Q) := by

  set R : ℂ → ℂ := fun z =>
    (∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) *
    (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z k) *
    (∏' k : ℕ, Ch02.jacobiProductOddFactor Q z⁻¹ (k + 1)) with hR_def
  have h_R_at : R (-Q) = (∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) ^ 3 := by
    simp only [R]
    exact jacobiProductMod_at_negQ Q hQ_ne
  have h_R_cont : ContinuousAt R (-Q) :=
    continuousAt_jacobiProductMod Q hQ hQ_ne
  have h_g_deriv : HasDerivAt (fun z : ℂ => 1 + z⁻¹ * Q) (-Q⁻¹) (-Q) :=
    hasDerivAt_oneAddInvMul_negQ hQ_ne
  have h_g_zero : (fun z : ℂ => 1 + z⁻¹ * Q) (-Q) = 0 := by
    show 1 + (-Q : ℂ)⁻¹ * Q = 0
    field_simp
    ring
  have h_factored_deriv :
      HasDerivAt (fun z => (1 + z⁻¹ * Q) * R z) (-Q⁻¹ * R (-Q)) (-Q) :=
    hasDerivAt_mul_of_left_vanish h_g_deriv h_g_zero h_R_cont
  rw [h_R_at] at h_factored_deriv

  have h_eq_on : (fun z : ℂ => Ch02.jacobiInfiniteProduct Q z) =ᶠ[𝓝 (-Q)]
      (fun z => (1 + z⁻¹ * Q) * R z) := by
    have h_open : IsOpen (({0} : Set ℂ)ᶜ) := isOpen_compl_singleton
    have h_mem : (-Q : ℂ) ∈ ({0} : Set ℂ)ᶜ := neg_ne_zero.mpr hQ_ne
    filter_upwards [h_open.mem_nhds h_mem] with z hz
    have hz_ne : z ≠ 0 := hz
    simp only [R]
    rw [jacobiInfiniteProduct_factor_at_zeroOdd Q z hQ]

  exact h_factored_deriv.congr_of_eventuallyEq h_eq_on

theorem jacobiIdentity_Q (Q : ℂ) (hQ : ‖Q‖ < 1) (hQ_ne : Q ≠ 0) :
    (∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) ^ 3 =
      ∑' n : ℕ, ((-1) ^ n * (2 * (n : ℂ) + 1) * Q ^ (n * (n + 1))) := by
  have hnegQ_ne : (-Q : ℂ) ≠ 0 := neg_ne_zero.mpr hQ_ne

  have h_deriv_series :
      HasDerivAt (fun z => Ch02.jacobiInfiniteProduct Q z)
        (∑' n : ℤ, jacobiSeriesT' Q n (-Q)) (-Q) :=
    hasDerivAt_jacobiInfiniteProduct Q hQ hnegQ_ne

  have h_deriv_product :
      HasDerivAt (fun z => Ch02.jacobiInfiniteProduct Q z)
        (-Q⁻¹ * (∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k) ^ 3) (-Q) :=
    hasDerivAt_jacobiInfiniteProduct_at_negQ_product Q hQ hQ_ne

  have h_eq := h_deriv_series.unique h_deriv_product

  rw [tsum_jacobiSeriesT'_negQ_closed Q hQ hQ_ne] at h_eq


  have hnegQ_inv_ne : (-Q⁻¹ : ℂ) ≠ 0 := neg_ne_zero.mpr (inv_ne_zero hQ_ne)
  have h := mul_left_cancel₀ hnegQ_inv_ne h_eq
  exact h.symm

private theorem Q_pow_eq_q_pow_halved (Q q : ℂ) (hQ_sq : Q ^ 2 = q) (n : ℕ) :
    Q ^ (n * (n + 1)) = q ^ (n * (n + 1) / 2) := by
  have h_even : Even (n * (n + 1)) := Nat.even_mul_succ_self n
  obtain ⟨m, hm⟩ := h_even
  have hm_eq : n * (n + 1) = 2 * m := by linarith
  have h_div : n * (n + 1) / 2 = m := by omega
  rw [h_div, hm_eq, pow_mul, hQ_sq]

theorem jacobiIdentity (q : ℂ) (hq : ‖q‖ < 1) :
    (∏' k : ℕ, (1 - q ^ (k + 1))) ^ 3 =
      ∑' n : ℕ, ((-1) ^ n * (2 * (n : ℂ) + 1) * q ^ (n * (n + 1) / 2)) := by
  by_cases hq_ne : q = 0
  ·
    subst hq_ne

    have hL : (∏' k : ℕ, (1 - (0 : ℂ) ^ (k + 1))) ^ 3 = 1 := by
      have h_each : ∀ k : ℕ, (1 - (0 : ℂ) ^ (k + 1)) = 1 := by
        intro k; rw [zero_pow (Nat.succ_ne_zero k)]; ring
      rw [tprod_congr h_each, tprod_one]
      ring
    rw [hL]

    have h_sum : (∑' n : ℕ, ((-1) ^ n * (2 * (n : ℂ) + 1) * (0 : ℂ) ^ (n * (n + 1) / 2))) = 1 := by
      rw [tsum_eq_single 0]
      · simp
      · intro n hn
        have hn_pos : 0 < n := Nat.pos_of_ne_zero hn
        have h_div_pos : 0 < n * (n + 1) / 2 := by
          have : 1 * 2 ≤ n * (n + 1) := by
            apply Nat.mul_le_mul
            · exact hn_pos
            · omega
          omega
        rw [zero_pow (Nat.pos_iff_ne_zero.mp h_div_pos)]
        ring
    rw [h_sum]
  ·
    obtain ⟨Q, hQ_sq⟩ := IsAlgClosed.exists_pow_nat_eq q (n := 2) (by norm_num)
    have hQ_ne : Q ≠ 0 := by
      intro hQ_zero
      apply hq_ne
      rw [← hQ_sq, hQ_zero]; ring
    have hQ_norm : ‖Q‖ < 1 := by
      have : ‖Q‖ ^ 2 = ‖q‖ := by
        rw [← norm_pow, hQ_sq]
      nlinarith [norm_nonneg Q, sq_nonneg ‖Q‖]

    have h_Q := jacobiIdentity_Q Q hQ_norm hQ_ne

    have h_LHS_eq : ∏' k : ℕ, Ch02.jacobiProductEvenFactor Q k =
        ∏' k : ℕ, (1 - q ^ (k + 1)) := by
      refine tprod_congr fun k => ?_
      simp only [Ch02.jacobiProductEvenFactor]
      have hpow : Q ^ (2 * (k + 1)) = q ^ (k + 1) := by
        rw [pow_mul, hQ_sq]
      rw [hpow]

    have h_RHS_eq :
        (∑' n : ℕ, ((-1) ^ n * (2 * (n : ℂ) + 1) * Q ^ (n * (n + 1)))) =
        ∑' n : ℕ, ((-1) ^ n * (2 * (n : ℂ) + 1) * q ^ (n * (n + 1) / 2)) := by
      refine tsum_congr fun n => ?_
      rw [Q_pow_eq_q_pow_halved Q q hQ_sq n]
    rw [← h_LHS_eq, ← h_RHS_eq]
    exact h_Q

end Theorem43

end Ch04

end PartI

end QseriesFormalization

/-! ### Real identities and radix specializations -/

open EulerPentagonal

private theorem cast_tprod {ι : Type*} (f : ι → ℝ) :
    ((∏' i, f i : ℝ) : ℂ) = ∏' i, (f i : ℂ) :=
  Topology.IsClosedEmbedding.map_tprod f (g := Complex.ofRealHom)
    Complex.isometry_ofReal.isClosedEmbedding

/-- Jacobi's bilateral triple product for a real nome and a nonzero Laurent variable. -/
public theorem jacobi_triple_product {q z : ℝ} (hq : |q| < 1) (hz : z ≠ 0) :
    (∏' n : ℕ+, (1 - q ^ (2 * n.val)) *
        (1 + z * q ^ (2 * n.val - 1)) * (1 + z⁻¹ * q ^ (2 * n.val - 1))) =
      ∑' k : ℤ, z ^ k * q ^ (k ^ 2) := by
  apply Complex.ofReal_injective
  rw [cast_tprod, Complex.ofReal_tsum]
  push_cast
  exact QseriesFormalization.PartI.Ch02.jacobiTripleProduct q z
    (by simpa [Real.norm_eq_abs] using hq) (by exact_mod_cast hz)

/-- Jacobi's cube identity, indexed by the triangular numbers. -/
public theorem jacobi_cube_identity {q : ℝ} (hq : |q| < 1) :
    (∏' n : ℕ, (1 - q ^ (n + 1))) ^ 3 =
      ∑' k : ℕ, (-1 : ℝ) ^ k * (2 * (k : ℝ) + 1) * q ^ triNum k := by
  apply Complex.ofReal_injective
  rw [Complex.ofReal_pow, cast_tprod, Complex.ofReal_tsum]
  push_cast
  exact QseriesFormalization.PartI.Ch04.jacobiIdentity q (by simpa [Real.norm_eq_abs] using hq)

private theorem pent_nat (k : ℕ) : pentagonal (k : ℤ) = pentMinus k := by
  cases k <;> grind [pentagonal_def, pentMinus]

private theorem pent_neg (k : ℕ) : pentagonal (-(k : ℤ)) = pentPlus k := by
  grind [pentagonal_neg, pentPlus]

/-- Euler's pentagonal number theorem for a real nome:
`∏_{n ≥ 1} (1 - qⁿ) = 1 + ∑_{j ≥ 1} (-1)^j (q^{j(3j-1)/2} + q^{j(3j+1)/2})`. -/
public theorem euler_pentagonal_theorem {q : ℝ} (hq : |q| < 1) :
    (∏' n : ℕ, (1 - q ^ (n + 1))) =
      1 + ∑' k : ℕ, (-1 : ℝ) ^ (k + 1) *
        (q ^ pentMinus (k + 1) + q ^ pentPlus (k + 1)) := by
  rw [← eulerFunction_eq_tprod (by simpa [Real.norm_eq_abs] using hq)]
  have hs := (hasSum_eulerFunction_pentagonal (x := q)
    (by simpa [Real.norm_eq_abs] using hq)).nat_add_neg
  have h := hs.summable.sum_add_tsum_nat_add 1
  rw [hs.tsum_eq] at h
  simp only [Finset.sum_range_one, Nat.cast_zero, neg_zero, Int.negOnePow_zero,
    pentagonal_def 0] at h
  simp only [Int.negOnePow_neg, Int.coe_negOnePow_natCast, pent_nat, pent_neg,
    ← mul_add] at h
  norm_num at h
  linarith

private theorem coeff_match (n : ℕ) :
    (PowerSeries.pentagonalSeries ℝ).coeff n = (pentCoeff n : ℝ) := by
  classical
  by_cases hn : n ∈ Set.range pentagonal
  · obtain ⟨k, rfl⟩ := hn
    rw [PowerSeries.coeff_pentagonalSeries_pentagonal]
    obtain ⟨k, rfl | rfl⟩ := k.eq_nat_or_neg
    · cases k with
      | zero => norm_num [pentagonal_def, pentCoeff_zero]
      | succ k =>
        rw [pent_nat, pentCoeff_pentMinus (Nat.succ_pos k), Int.coe_negOnePow_natCast]
    · cases k with
      | zero => norm_num [pentagonal_def, pentCoeff_zero]
      | succ k =>
        rw [pent_neg, pentCoeff_pentPlus (Nat.succ_pos k), Int.negOnePow_neg,
          Int.coe_negOnePow_natCast]
  · rw [PowerSeries.coeff_pentagonalSeries_eq_zero ℝ hn]
    have h0 : n ≠ 0 := fun h => hn ⟨0, by simp [h, pentagonal_def]⟩
    have h : ¬ ∃ k ≥ 1, pentMinus k = n ∨ pentPlus k = n := by
      rintro ⟨k, _, hk | hk⟩
      · exact hn ⟨k, (pent_nat k).trans hk⟩
      · exact hn ⟨-k, (pent_neg k).trans hk⟩
    simp [pentCoeff, h0, h]

private theorem radix_lt_one {b : ℕ} (hb : 2 ≤ b) : |(b : ℝ)⁻¹| < 1 := by
  have h : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  rw [abs_of_pos (inv_pos.mpr (by linarith))]
  exact inv_lt_one_of_one_lt₀ h

/-- Identification with the signed coefficient series used by the discrepancy theorem. -/
public theorem eulerProduct_eq_eulerPentagonalSum (b : ℕ) (hb : 2 ≤ b) :
    (∏' n : ℕ, (1 - (b : ℝ)⁻¹ ^ (n + 1))) = eulerPentagonalSum b := by
  rw [← eulerFunction_eq_tprod (by simpa [Real.norm_eq_abs] using radix_lt_one hb),
    eulerFunction_def]
  exact tsum_congr fun n => by rw [coeff_match, inv_pow, ← div_eq_mul_inv]

/-- Identification with the triangular coefficient series used for binary word coverage. -/
public theorem eulerProduct_cube_eq_eulerCubeSum (b : ℕ) (hb : 2 ≤ b) :
    (∏' n : ℕ, (1 - (b : ℝ)⁻¹ ^ (n + 1))) ^ 3 = eulerCubeSum b := by
  classical
  rw [jacobi_cube_identity (radix_lt_one hb)]
  unfold eulerCubeSum CoefficientTransfer.coeffSeries
  rw [← triNum_strictMono.injective.tsum_eq
    (f := fun m => (jacobiCubeCoeff m : ℝ) / (b : ℝ) ^ m) (by
      intro m hm
      by_contra h
      have hz : jacobiCubeCoeff m = 0 := dite_eq_right h
      exact hm (by simp [hz]))]
  refine tsum_congr fun k => ?_
  have hex : ∃ j, triNum j = triNum k := ⟨k, rfl⟩
  simp [jacobiCubeCoeff, hex, triNum_strictMono.injective hex.choose_spec, div_eq_mul_inv]

/-- Equivalent product of cubed factors. -/
public theorem eulerProduct_cubed_factors_eq_eulerCubeSum (b : ℕ) (hb : 2 ≤ b) :
    (∏' n : ℕ, (1 - (b : ℝ)⁻¹ ^ (n + 1)) ^ 3) = eulerCubeSum b := by
  have hp := (hasProd_eulerFunction (x := (b : ℝ)⁻¹)
    (by simpa [Real.norm_eq_abs] using radix_lt_one hb)).multipliable.hasProd
  exact (hp.pow 3).tprod_eq.trans (eulerProduct_cube_eq_eulerCubeSum b hb)

/-- Exact binary word coverage of the cube of Euler's product. -/
public theorem eulerCube2_product_coverage_exact (N L : ℕ) (hL : 5 ≤ L) :
    (∀ w < 2 ^ L, ∃ n, n + L ≤ N ∧ SimpleNormalityKernel.wordAt 2 L
      ((∏' j : ℕ, (1 - (2 : ℝ)⁻¹ ^ (j + 1))) ^ 3) n = w) ↔
        EulerCubeCoverage.exactCoverageThreshold L ≤ N := by
  rw [show (∏' j : ℕ, (1 - (2 : ℝ)⁻¹ ^ (j + 1))) ^ 3 = eulerCubeSum 2 from
    eulerProduct_cube_eq_eulerCubeSum 2 (by decide)]
  exact EulerCubeCoverage.eulerCube2_coverage_exact_iff_wordAt N L hL

end NormalityChecker.JacobiTripleProduct

/-
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
-/
