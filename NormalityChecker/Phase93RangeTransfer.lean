module

public import NormalityChecker.Phase93RangeCore
public import NormalityChecker.Phase88Boxes
public import Mathlib.Algebra.Polynomial.AlgebraMap
public import Mathlib.Algebra.Polynomial.Degree.Domain
public import Mathlib.Algebra.Polynomial.Degree.Operations
public import Mathlib.Data.Fintype.Pi

/-!
# Phase 93 Package D — Bounded-Frequency Resonance Transfer & Rational-Image Collapse

Kernel-verified formalization of the two algebraic/analytic transfer pillars of Phase 93:

1. **Substantive core of Package A2 (Bounded-frequency base independence & resonance reduction)**:
   - Single-base zero-relation uniqueness (`zero_radix_relation_of_lt_base`,
     `zero_ico_radix_relation_of_lt_base`) for `b ≥ K + 1`, and balanced-digit frequency
     injectivity (`injective_radix_freq_of_two_mul_lt`) for `b ≥ 2K + 1`.
   - Exact tensor trigonometric polynomial integration on `[0, 1]`
     (`integral_tensorTrigPoly_eq_const`) and **exact integral factorization / zero covariance
     outside the bounded-degree resonance set** (`integral_tensorTrigPoly_mul_eq_mul_const`,
     `integral_tensorTrigPoly_mul_factors`, `covariance_tensorTrigPoly_eq_zero`, and the
     `Ico 1 N` formulation `integral_ico_tensorTrigPoly_mul_factors`).
   - **Leading-power necessary resonance inequality** (`leading_power_resonance_inequality`):
     for any `K ≥ 1`, `N ≥ 2`, and `b, c ≥ H ≥ K + 1`, any nontrivial relation
     `∑_{1 ≤ r < N} h_r b^r + ∑_{1 ≤ s < N} k_s c^s = 0` (`|h_r|, |k_s| ≤ K`) has both rows
     nonzero, top occupied powers `i, j ∈ [1, N - 1]` with opposite leading signs `h_i * k_j < 0`,
     and `|u b^i - v c^j| < (K / (H - 1)) (b^i + c^j)` (hence `≤`) for `u = |h_i|, v = |k_j| ∈ [1, K]`.

2. **Substantive core of Packages D2 & C2 (Character necessity, rational collapse, and power separation)**:
   - Complete multidimensional Weyl equivalence (`fourier_of_jointUniform`,
     `scalar_normal_of_jointUniform`, `jointUniform_iff_scalar_normal`): for `b ≥ 2`,
     `JointUniform b x ↔ ∀ t : Fin m → ℤ, t ≠ 0 → NormalIn b (∑ j, t_j x_j)`.
   - Exact obstructions for rational constants (`not_normalIn_rat`,
     `not_jointUniform_of_rat_linear_comb`) and non-normal irrational constants
     (`not_jointUniform_of_not_normal_comb`).
   - **All-rational-image character collapse** (`univariate_rat_image_collapse_iff` and
     Weyl-average form `jointUniform_rat_tuple_of_weyl`), plus **all-polynomial vs. joint-power
     collapse** (`all_poly_normal_iff_jointUniform_powers`).
   - **Exact algebraic non-containment witnesses** in `Polynomial ℚ`:
     `monomial_ne_const_add_mul_sq_sub` / `monomial_not_in_span_sq_sub`
     (`∀ k ≥ 1, ∀ a c : ℚ, c ≠ 0 → X^k ≠ C a + C c * (X^2 - X)`), Laurent extension
     `one_ne_monomial_mul_const_add_sq_sub`, reciprocal polynomial separation
     `poly_not_in_span_inv`, and the D2 separation transfer theorem
     `powers_normal_not_jointUniform_of_sq_sub_span`.
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory intervalIntegral
open scoped Topology

namespace NormalityChecker.Phase93Range

/-! ## 1. Package A2 Core: Zero-Relation Uniqueness, Tensor Factorization, and Leading-Power Bound -/

/-- Single-base zero-relation uniqueness (Package A2 Lemma 2.3(1)):
for `b ≥ K + 1`, the only vector `h : Fin d → ℤ` with `|h_i| ≤ K` satisfying
`∑_{i < d} h_i b^(i + 1) = 0` is `h = 0`. -/
theorem zero_radix_relation_of_lt_base {d K b : ℕ} (hb : K + 1 ≤ b)
    {h : Fin d → ℤ} (hK : ∀ i : Fin d, |h i| ≤ (K : ℤ))
    (hsum : ∑ i : Fin d, h i * (b : ℤ) ^ (i.val + 1) = 0) :
    h = 0 := by
  induction d with
  | zero =>
    funext i
    exact Fin.elim0 i
  | succ d ih =>
    have hb_pos : (0 : ℤ) < (b : ℤ) := by exact_mod_cast (show 0 < b by omega)
    have hb_ne : (b : ℤ) ≠ 0 := hb_pos.ne'
    rw [Fin.sum_univ_succ] at hsum
    simp only [Fin.val_zero, Fin.val_succ, zero_add] at hsum
    have hfactor : h 0 * (b : ℤ) ^ 1 +
        ∑ j : Fin d, h j.succ * (b : ℤ) ^ (j.val + 1 + 1) =
        (b : ℤ) * (h 0 + (b : ℤ) * ∑ j : Fin d, h j.succ * (b : ℤ) ^ j.val) := by
      have hsum_rew : ∑ j : Fin d, h j.succ * (b : ℤ) ^ (j.val + 1 + 1) =
          (b : ℤ) * ((b : ℤ) * ∑ j : Fin d, h j.succ * (b : ℤ) ^ j.val) := by
        rw [mul_sum, mul_sum]
        refine sum_congr rfl fun j _ => ?_
        rw [pow_succ, pow_succ]
        ring
      rw [hsum_rew, pow_one]
      ring
    rw [hfactor] at hsum
    have hinner : h 0 + (b : ℤ) * ∑ j : Fin d, h j.succ * (b : ℤ) ^ j.val = 0 :=
      (mul_eq_zero.mp hsum).resolve_left hb_ne
    have hdvd : (b : ℤ) ∣ h 0 := by
      refine ⟨-(∑ j : Fin d, h j.succ * (b : ℤ) ^ j.val), ?_⟩
      linarith
    have hnat_lt : (h 0).natAbs < ((b : ℤ)).natAbs := by
      have hbounds := abs_le.mp (hK 0)
      have hle_nat : (h 0).natAbs ≤ K := by
        rcases Int.natAbs_eq (h 0) with h0_eq | h0_eq <;> omega
      simpa using Nat.lt_of_le_of_lt hle_nat (by omega : K < b)
    have hh0 : h 0 = 0 := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hdvd hnat_lt
    have htail_sum : ∑ j : Fin d, h j.succ * (b : ℤ) ^ (j.val + 1) = 0 := by
      rw [hh0, zero_add] at hinner
      have hrew : (b : ℤ) * ∑ j : Fin d, h j.succ * (b : ℤ) ^ j.val =
          ∑ j : Fin d, h j.succ * (b : ℤ) ^ (j.val + 1) := by
        rw [mul_sum]
        refine sum_congr rfl fun j _ => ?_
        rw [pow_succ]
        ring
      rwa [← hrew]
    have htail_zero : (fun j : Fin d => h j.succ) = 0 :=
      ih (fun j => hK j.succ) htail_sum
    funext i
    refine Fin.cases hh0 (fun j => ?_) i
    exact congrFun htail_zero j

/-- `Ico 1 N` form of single-base zero-relation uniqueness (`1 ≤ i < N`, `b ≥ K + 1`). -/
theorem zero_ico_radix_relation_of_lt_base {K N b : ℕ} (hb : K + 1 ≤ b)
    {h : ℕ → ℤ} (hK : ∀ i ∈ Ico 1 N, |h i| ≤ (K : ℤ))
    (hsum : ∑ i ∈ Ico 1 N, h i * (b : ℤ) ^ i = 0) :
    ∀ i ∈ Ico 1 N, h i = 0 := by
  by_cases hN : N ≤ 1
  · intro i hi
    have := mem_Ico.mp hi
    omega
  · let d := N - 1
    let g : Fin d → ℤ := fun j => h (j.val + 1)
    have hgK : ∀ j : Fin d, |g j| ≤ (K : ℤ) := fun j => by
      exact hK (j.val + 1) (mem_Ico.mpr ⟨by omega, by omega⟩)
    have hg_sum : ∑ j : Fin d, g j * (b : ℤ) ^ (j.val + 1) = 0 := by
      rw [← hsum]
      refine sum_bij (fun (j : Fin d) _ => j.val + 1) ?_ ?_ ?_ ?_
      · intro j _; exact mem_Ico.mpr ⟨by omega, by omega⟩
      · intro j₁ _ j₂ _ heq; exact Fin.ext (by omega)
      · intro i hi
        obtain ⟨h1, h2⟩ := mem_Ico.mp hi
        exact ⟨⟨i - 1, by omega⟩, mem_univ _, by dsimp; omega⟩
      · intro j _; rfl
    have hg0 := zero_radix_relation_of_lt_base hb hgK hg_sum
    intro i hi
    obtain ⟨h1, h2⟩ := mem_Ico.mp hi
    have hj := congrFun hg0 ⟨i - 1, by omega⟩
    simpa [g, show i - 1 + 1 = i by omega] using hj

/-- Balanced-digit frequency injectivity for `b ≥ 2K + 1` (Package A2 Lemma 2.3(2)). -/
theorem injective_radix_freq_of_two_mul_lt {d K b : ℕ} (hb : 2 * K + 1 ≤ b)
    {h₁ h₂ : Fin d → ℤ}
    (hK₁ : ∀ i : Fin d, |h₁ i| ≤ (K : ℤ))
    (hK₂ : ∀ i : Fin d, |h₂ i| ≤ (K : ℤ))
    (heq : ∑ i : Fin d, h₁ i * (b : ℤ) ^ (i.val + 1) =
           ∑ i : Fin d, h₂ i * (b : ℤ) ^ (i.val + 1)) :
    h₁ = h₂ := by
  have hdiff_K : ∀ i : Fin d, |(h₁ - h₂) i| ≤ ((2 * K : ℕ) : ℤ) := by
    intro i
    change |h₁ i - h₂ i| ≤ _
    have h1 := hK₁ i
    have h2 := hK₂ i
    push_cast
    exact (abs_sub _ _).trans (by linarith)
  have hdiff_sum : ∑ i : Fin d, (h₁ - h₂) i * (b : ℤ) ^ (i.val + 1) = 0 := by
    have hrew : (∑ i : Fin d, (h₁ - h₂) i * (b : ℤ) ^ (i.val + 1)) =
        (∑ i : Fin d, h₁ i * (b : ℤ) ^ (i.val + 1)) -
        (∑ i : Fin d, h₂ i * (b : ℤ) ^ (i.val + 1)) := by
      rw [← sum_sub_distrib]
      refine sum_congr rfl fun i _ => by change (h₁ i - h₂ i) * _ = _; ring
    rw [hrew, heq, sub_self]
  have hz := zero_radix_relation_of_lt_base hb hdiff_K hdiff_sum
  funext i
  have hi : h₁ i - h₂ i = 0 := congrFun hz i
  linarith

/-- Bounded coordinate-frequency box `{-K, ..., K}^d`. -/
def freqBox (d K : ℕ) : Finset (Fin d → ℤ) :=
  Fintype.piFinset (fun _ : Fin d => Icc (-(K : ℤ)) (K : ℤ))

theorem mem_freqBox_iff {d K : ℕ} {h : Fin d → ℤ} :
    h ∈ freqBox d K ↔ ∀ i : Fin d, |h i| ≤ (K : ℤ) := by
  unfold freqBox
  rw [Fintype.mem_piFinset]
  refine forall_congr' fun i => ?_
  rw [mem_Icc, abs_le]

theorem zero_mem_freqBox (d K : ℕ) : (0 : Fin d → ℤ) ∈ freqBox d K := by
  rw [mem_freqBox_iff]
  intro i
  simp

/-- Radix frequency integer `∑_{i < d} h_i b^(i + 1)` associated to `h : Fin d → ℤ`. -/
def radixFreq (d b : ℕ) (h : Fin d → ℤ) : ℤ :=
  ∑ i : Fin d, h i * (b : ℤ) ^ (i.val + 1)

@[simp] theorem radixFreq_zero (d b : ℕ) : radixFreq d b 0 = 0 := by
  simp [radixFreq]

/-- Bounded-degree tensor trigonometric polynomial along powers `b^1, ..., b^d`
(modeling `W_b(x)` in Package A2 Lemma 2.2(1) with `d = N - 1`). -/
noncomputable def tensorTrigPoly (d K b : ℕ) (α : (Fin d → ℤ) → ℂ) (x : ℝ) : ℂ :=
  ∑ h ∈ freqBox d K, α h * phase ((radixFreq d b h : ℝ) * x)

/-- Exact integral of a single integer character `x ↦ exp(2πi m x)` over `[0, 1]`. -/
theorem integral_phase_int (m : ℤ) :
    (∫ x in (0 : ℝ)..1, phase ((m : ℝ) * x)) = if m = 0 then 1 else 0 := by
  have hcoe : ∀ x : ℝ, phase ((m : ℝ) * x) =
      (fourier (T := (1 : ℝ)) m) ((x : ℝ) : AddCircle (1 : ℝ)) := by
    intro x
    rw [fourier_coe_apply, phase]
    congr 1
    push_cast
    ring
  simp_rw [hcoe]
  change Weyl.cInt (fourier (T := (1 : ℝ)) m) = _
  split_ifs with hm
  · subst hm
    exact Weyl.cInt_fourier_zero
  · exact Weyl.cInt_fourier_ne m hm

private lemma continuous_phase_int_mul (m : ℤ) :
    Continuous (fun x : ℝ => phase ((m : ℝ) * x)) := by
  unfold phase
  fun_prop

private lemma continuous_finsetSum {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Continuous (f i)) :
    Continuous (fun x : ℝ => ∑ i ∈ s, f i x) := by
  induction s using Finset.induction_on with
  | empty =>
    simpa using (continuous_const : Continuous (fun _ : ℝ => (0 : ℂ)))
  | @insert a s ha ih =>
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := by
      funext x
      exact sum_insert ha
    rw [hrew]
    exact (hf a (mem_insert_self a s)).add (ih fun i hi => hf i (mem_insert_of_mem hi))

private lemma intervalIntegral_sum_of_continuous {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Continuous (f i)) :
    (∫ x in (0 : ℝ)..1, ∑ i ∈ s, f i x) = ∑ i ∈ s, ∫ x in (0 : ℝ)..1, f i x := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have ha_int : IntervalIntegrable (f a) volume 0 1 :=
      (hf a (mem_insert_self a s)).intervalIntegrable 0 1
    have hs_int : IntervalIntegrable (fun x : ℝ => ∑ i ∈ s, f i x) volume 0 1 :=
      (continuous_finsetSum s f (fun i hi => hf i (mem_insert_of_mem hi))).intervalIntegrable 0 1
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := by
      funext x
      exact sum_insert ha
    rw [hrew, intervalIntegral.integral_add ha_int hs_int,
        sum_insert ha, ih (fun i hi => hf i (mem_insert_of_mem hi))]

/-- For every `b ≥ K + 1`, the integral of a degree-`≤ K` tensor trigonometric polynomial over
`[0, 1]` equals its constant Fourier term `α 0` identically (Package A2 Lemma 2.3(1)). -/
theorem integral_tensorTrigPoly_eq_const {d K b : ℕ} (hb : K + 1 ≤ b)
    (α : (Fin d → ℤ) → ℂ) :
    (∫ x in (0 : ℝ)..1, tensorTrigPoly d K b α x) = α 0 := by
  unfold tensorTrigPoly
  have hsum_int :
      (∫ x in (0 : ℝ)..1, ∑ h ∈ freqBox d K, α h * phase ((radixFreq d b h : ℝ) * x)) =
      ∑ h ∈ freqBox d K, ∫ x in (0 : ℝ)..1, α h * phase ((radixFreq d b h : ℝ) * x) :=
    intervalIntegral_sum_of_continuous (freqBox d K)
      (fun h x => α h * phase ((radixFreq d b h : ℝ) * x))
      (fun h _ => continuous_const.mul (continuous_phase_int_mul (radixFreq d b h)))
  rw [hsum_int]
  simp_rw [intervalIntegral.integral_const_mul, integral_phase_int]
  rw [Finset.sum_eq_single (0 : Fin d → ℤ)]
  · simp [radixFreq_zero]
  · intro h hh hne
    have hfreq_ne : radixFreq d b h ≠ 0 := fun hzero =>
      hne (zero_radix_relation_of_lt_base hb (mem_freqBox_iff.mp hh) hzero)
    simp [hfreq_ne]
  · intro hnot
    exact (hnot (zero_mem_freqBox d K)).elim

/-- Absence of nontrivial bounded-degree mixed radix relations between bases `b` and `c`. -/
def NoBoundedResonance (d K b c : ℕ) : Prop :=
  ∀ h ∈ freqBox d K, ∀ k ∈ freqBox d K,
    radixFreq d b h + radixFreq d c k = 0 → h = 0 ∧ k = 0

/-- **Bounded-frequency base independence outside the resonance set** (Package A2 §3):
If `(b, c)` satisfies `NoBoundedResonance d K b c`, then the mixed integral of any two
degree-`≤ K` tensor trigonometric polynomials over `[0, 1]` equals `α 0 * β 0`. -/
theorem integral_tensorTrigPoly_mul_eq_mul_const {d K b c : ℕ}
    (hno : NoBoundedResonance d K b c)
    (α β : (Fin d → ℤ) → ℂ) :
    (∫ x in (0 : ℝ)..1, tensorTrigPoly d K b α x * tensorTrigPoly d K c β x) = α 0 * β 0 := by
  have hexpand : ∀ x : ℝ, tensorTrigPoly d K b α x * tensorTrigPoly d K c β x =
      ∑ p ∈ freqBox d K ×ˢ freqBox d K,
        (α p.1 * β p.2) * phase (((radixFreq d b p.1 + radixFreq d c p.2 : ℤ) : ℝ) * x) := by
    intro x
    unfold tensorTrigPoly
    rw [Finset.sum_mul_sum, ← Finset.sum_product']
    refine sum_congr rfl fun p _ => ?_
    have hph : phase ((radixFreq d b p.1 : ℝ) * x) * phase ((radixFreq d c p.2 : ℝ) * x) =
        phase (((radixFreq d b p.1 + radixFreq d c p.2 : ℤ) : ℝ) * x) := by
      rw [← phase_add]
      congr 1
      push_cast
      ring
    calc
      (α p.1 * phase ((radixFreq d b p.1 : ℝ) * x)) *
          (β p.2 * phase ((radixFreq d c p.2 : ℝ) * x))
          = (α p.1 * β p.2) *
            (phase ((radixFreq d b p.1 : ℝ) * x) * phase ((radixFreq d c p.2 : ℝ) * x)) := by ring
      _ = (α p.1 * β p.2) * phase (((radixFreq d b p.1 + radixFreq d c p.2 : ℤ) : ℝ) * x) := by
        rw [hph]
  simp_rw [hexpand]
  have hsum_int :
      (∫ x in (0 : ℝ)..1, ∑ p ∈ freqBox d K ×ˢ freqBox d K,
        (α p.1 * β p.2) * phase (((radixFreq d b p.1 + radixFreq d c p.2 : ℤ) : ℝ) * x)) =
      ∑ p ∈ freqBox d K ×ˢ freqBox d K,
        ∫ x in (0 : ℝ)..1,
          (α p.1 * β p.2) * phase (((radixFreq d b p.1 + radixFreq d c p.2 : ℤ) : ℝ) * x) :=
    intervalIntegral_sum_of_continuous (freqBox d K ×ˢ freqBox d K)
      (fun p x => (α p.1 * β p.2) * phase (((radixFreq d b p.1 + radixFreq d c p.2 : ℤ) : ℝ) * x))
      (fun p _ => continuous_const.mul
        (continuous_phase_int_mul (radixFreq d b p.1 + radixFreq d c p.2)))
  rw [hsum_int]
  simp_rw [intervalIntegral.integral_const_mul, integral_phase_int]
  rw [Finset.sum_eq_single ((0 : Fin d → ℤ), (0 : Fin d → ℤ))]
  · simp [radixFreq_zero]
  · intro p hp hne
    obtain ⟨hp1, hp2⟩ := mem_product.mp hp
    have hsum_ne : radixFreq d b p.1 + radixFreq d c p.2 ≠ 0 := by
      intro hz
      obtain ⟨h1, h2⟩ := hno p.1 hp1 p.2 hp2 hz
      exact hne (Prod.ext h1 h2)
    simp [hsum_ne]
  · intro hnot
    exact (hnot (mem_product.mpr ⟨zero_mem_freqBox d K, zero_mem_freqBox d K⟩)).elim

/-- **Exact expectation factorization and zero covariance outside the resonance set**:
for `b, c ≥ K + 1` with `NoBoundedResonance d K b c`, the integral of the product equals the
product of the integrals, and the centered covariance over `[0, 1]` vanishes identically. -/
theorem integral_tensorTrigPoly_mul_factors {d K b c : ℕ}
    (hb : K + 1 ≤ b) (hc : K + 1 ≤ c) (hno : NoBoundedResonance d K b c)
    (α β : (Fin d → ℤ) → ℂ) :
    (∫ x in (0 : ℝ)..1, tensorTrigPoly d K b α x * tensorTrigPoly d K c β x) =
      (∫ x in (0 : ℝ)..1, tensorTrigPoly d K b α x) *
      (∫ x in (0 : ℝ)..1, tensorTrigPoly d K c β x) := by
  rw [integral_tensorTrigPoly_mul_eq_mul_const hno α β,
      integral_tensorTrigPoly_eq_const hb α,
      integral_tensorTrigPoly_eq_const hc β]

theorem covariance_tensorTrigPoly_eq_zero {d K b c : ℕ}
    (hb : K + 1 ≤ b) (hc : K + 1 ≤ c) (hno : NoBoundedResonance d K b c)
    (α β : (Fin d → ℤ) → ℂ) :
    (∫ x in (0 : ℝ)..1,
      (tensorTrigPoly d K b α x - α 0) * (tensorTrigPoly d K c β x - β 0)) = 0 := by
  let Pb : ℝ → ℂ := tensorTrigPoly d K b α
  let Pc : ℝ → ℂ := tensorTrigPoly d K c β
  have hcont_b : Continuous Pb :=
    continuous_finsetSum _ _ fun h _ =>
      continuous_const.mul (continuous_phase_int_mul (radixFreq d b h))
  have hcont_c : Continuous Pc :=
    continuous_finsetSum _ _ fun k _ =>
      continuous_const.mul (continuous_phase_int_mul (radixFreq d c k))
  let g1 : ℝ → ℂ := fun x => Pb x * Pc x
  let g2 : ℝ → ℂ := fun x => -(β 0) * Pb x
  let g3 : ℝ → ℂ := fun x => -(α 0) * Pc x
  let g4 : ℝ → ℂ := fun _ => α 0 * β 0
  have hg1 : IntervalIntegrable g1 volume 0 1 := (hcont_b.mul hcont_c).intervalIntegrable 0 1
  have hg2 : IntervalIntegrable g2 volume 0 1 := (continuous_const.mul hcont_b).intervalIntegrable 0 1
  have hg3 : IntervalIntegrable g3 volume 0 1 := (continuous_const.mul hcont_c).intervalIntegrable 0 1
  have hg4 : IntervalIntegrable g4 volume 0 1 := continuous_const.intervalIntegrable 0 1
  have hexp : (fun x : ℝ => (Pb x - α 0) * (Pc x - β 0)) =
      (fun x : ℝ => (g1 x + g2 x) + (g3 x + g4 x)) := by
    funext x
    dsimp [g1, g2, g3, g4]
    ring
  change (∫ x in (0 : ℝ)..1, (Pb x - α 0) * (Pc x - β 0)) = 0
  rw [hexp,
      intervalIntegral.integral_add (hg1.add hg2) (hg3.add hg4),
      intervalIntegral.integral_add hg1 hg2,
      intervalIntegral.integral_add hg3 hg4]
  dsimp [g1, g2, g3, g4, Pb, Pc]
  rw [intervalIntegral.integral_const_mul,
      intervalIntegral.integral_const_mul,
      intervalIntegral.integral_const,
      integral_tensorTrigPoly_mul_eq_mul_const hno α β,
      integral_tensorTrigPoly_eq_const hb α,
      integral_tensorTrigPoly_eq_const hc β]
  simp
  ring

/-- `N`-indexed (`1 ≤ i ≤ N - 1`, `N ≥ 2`) resonance-free factorization wrapper matching the
dispatch equation `∑_{i=1}^{N-1} h_i b^i + ∑_{j=1}^{N-1} k_j c^j = 0`. -/
theorem integral_ico_tensorTrigPoly_mul_factors {N K b c : ℕ}
    (_hK : 1 ≤ K) (_hN : 2 ≤ N) (hb : K + 1 ≤ b) (hc : K + 1 ≤ c)
    (hno_ico : ∀ h ∈ freqBox (N - 1) K, ∀ k ∈ freqBox (N - 1) K,
      (∑ i : Fin (N - 1), h i * (b : ℤ) ^ (i.val + 1)) +
      (∑ j : Fin (N - 1), k j * (c : ℤ) ^ (j.val + 1)) = 0 → h = 0 ∧ k = 0)
    (α β : (Fin (N - 1) → ℤ) → ℂ) :
    (∫ x in (0 : ℝ)..1,
      tensorTrigPoly (N - 1) K b α x * tensorTrigPoly (N - 1) K c β x) =
    (∫ x in (0 : ℝ)..1, tensorTrigPoly (N - 1) K b α x) *
    (∫ x in (0 : ℝ)..1, tensorTrigPoly (N - 1) K c β x) :=
  integral_tensorTrigPoly_mul_factors hb hc hno_ico α β

private lemma natAbs_cast_real (z : ℤ) : ((z.natAbs : ℕ) : ℝ) = |(z : ℝ)| := by
  rw [← Int.cast_natCast, Int.natCast_natAbs, Int.cast_abs]

private lemma geom_sum_ico_one (b : ℝ) {i : ℕ} (hi : 1 ≤ i) :
    (b - 1) * (∑ r ∈ Ico 1 i, b ^ r) = b ^ i - b := by
  induction i, hi using Nat.le_induction with
  | base => simp
  | succ m hm ih =>
    rw [Nat.Ico_succ_right_eq_insert_Ico hm, sum_insert right_notMem_Ico, mul_add, ih, pow_succ]
    ring

/-- **Leading-power necessary resonance inequality** (Package A2 Theorem 3.1(1)–(2)):
For `K ≥ 1`, `N ≥ 2`, and integer bases `b, c ≥ H ≥ K + 1`, if `(h, k)` is any nontrivial
bounded-coefficient pair (`|h_r|, |k_s| ≤ K` on `1 ≤ r, s < N`) satisfying
`∑_{r=1}^{N-1} h_r b^r + ∑_{s=1}^{N-1} k_s c^s = 0`, then **both** `h` and `k` have nonzero
entries in `[1, N - 1]`, and their maximum occupied indices `i, j ∈ [1, N - 1]` satisfy
`h_i * k_j < 0`, `1 ≤ |h_i| ≤ K`, `1 ≤ |k_j| ≤ K`, and the strict (hence also non-strict) bound
`|u b^i - v c^j| < (K / (H - 1)) * (b^i + c^j)` with `u = |h_i|, v = |k_j|`. -/
theorem leading_power_resonance_inequality {K N H b c : ℕ}
    (hK : 1 ≤ K) (_hN : 2 ≤ N) (hH : K + 1 ≤ H) (hb : H ≤ b) (hc : H ≤ c)
    {h k : ℕ → ℤ}
    (hh_bdd : ∀ r ∈ Ico 1 N, |h r| ≤ (K : ℤ))
    (hk_bdd : ∀ s ∈ Ico 1 N, |k s| ≤ (K : ℤ))
    (hne : (∃ r ∈ Ico 1 N, h r ≠ 0) ∨ (∃ s ∈ Ico 1 N, k s ≠ 0))
    (hrel : (∑ r ∈ Ico 1 N, h r * (b : ℤ) ^ r) + (∑ s ∈ Ico 1 N, k s * (c : ℤ) ^ s) = 0) :
    ∃ i ∈ Ico 1 N, ∃ j ∈ Ico 1 N,
      h i ≠ 0 ∧ (∀ r ∈ Ico (i + 1) N, h r = 0) ∧
      k j ≠ 0 ∧ (∀ s ∈ Ico (j + 1) N, k s = 0) ∧
      h i * k j < 0 ∧
      1 ≤ (h i).natAbs ∧ (h i).natAbs ≤ K ∧
      1 ≤ (k j).natAbs ∧ (k j).natAbs ≤ K ∧
      |((h i).natAbs : ℝ) * (b : ℝ) ^ i - ((k j).natAbs : ℝ) * (c : ℝ) ^ j| <
        ((K : ℝ) / ((H : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) ∧
      |((h i).natAbs : ℝ) * (b : ℝ) ^ i - ((k j).natAbs : ℝ) * (c : ℝ) ^ j| ≤
        ((K : ℝ) / ((H : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by
  -- Step 1: Neither row can vanish identically on `Ico 1 N`.
  let Sh := (Ico 1 N).filter (fun r => h r ≠ 0)
  let Sk := (Ico 1 N).filter (fun s => k s ≠ 0)
  have hSh_ne : Sh.Nonempty := by
    rcases hne with ⟨r, hr, hr0⟩ | ⟨s, hs, hs0⟩
    · exact ⟨r, mem_filter.mpr ⟨hr, hr0⟩⟩
    · by_contra hemp
      rw [not_nonempty_iff_eq_empty] at hemp
      have hh0 : ∑ r ∈ Ico 1 N, h r * (b : ℤ) ^ r = 0 := by
        refine sum_eq_zero fun r hr => ?_
        have hr_zero : h r = 0 := by
          by_contra hnz
          have : r ∈ Sh := mem_filter.mpr ⟨hr, hnz⟩
          rw [hemp] at this
          exact notMem_empty r this
        simp [hr_zero]
      rw [hh0, zero_add] at hrel
      exact hs0 (zero_ico_radix_relation_of_lt_base (hH.trans hc) hk_bdd hrel s hs)
  have hSk_ne : Sk.Nonempty := by
    rcases hne with ⟨r, hr, hr0⟩ | ⟨s, hs, hs0⟩
    · by_contra hemp
      rw [not_nonempty_iff_eq_empty] at hemp
      have hk0 : ∑ s ∈ Ico 1 N, k s * (c : ℤ) ^ s = 0 := by
        refine sum_eq_zero fun s hs => ?_
        have hs_zero : k s = 0 := by
          by_contra hnz
          have : s ∈ Sk := mem_filter.mpr ⟨hs, hnz⟩
          rw [hemp] at this
          exact notMem_empty s this
        simp [hs_zero]
      rw [hk0, add_zero] at hrel
      exact hr0 (zero_ico_radix_relation_of_lt_base (hH.trans hb) hh_bdd hrel r hr)
    · exact ⟨s, mem_filter.mpr ⟨hs, hs0⟩⟩
  -- Step 2: Extract top occupied powers `i = Sh.max'` and `j = Sk.max'`.
  let i := Sh.max' hSh_ne
  let j := Sk.max' hSk_ne
  have hi_mem_Sh : i ∈ Sh := max'_mem Sh hSh_ne
  have hj_mem_Sk : j ∈ Sk := max'_mem Sk hSk_ne
  obtain ⟨hi_ico, hi_ne⟩ := mem_filter.mp hi_mem_Sh
  obtain ⟨hj_ico, hj_ne⟩ := mem_filter.mp hj_mem_Sk
  have hi_above : ∀ r ∈ Ico (i + 1) N, h r = 0 := by
    intro r hr
    obtain ⟨hr1, hr2⟩ := mem_Ico.mp hr
    by_contra hnz
    have hr_Sh : r ∈ Sh := mem_filter.mpr ⟨mem_Ico.mpr ⟨by omega, hr2⟩, hnz⟩
    have hle := le_max' Sh r hr_Sh
    dsimp [i] at hr1
    omega
  have hj_above : ∀ s ∈ Ico (j + 1) N, k s = 0 := by
    intro s hs
    obtain ⟨hs1, hs2⟩ := mem_Ico.mp hs
    by_contra hnz
    have hs_Sk : s ∈ Sk := mem_filter.mpr ⟨mem_Ico.mpr ⟨by omega, hs2⟩, hnz⟩
    have hle := le_max' Sk s hs_Sk
    dsimp [j] at hs1
    omega
  -- Step 3: Split sums at `i` and `j` and bound lower geometric tails in `ℝ`.
  have hsum_h_split : (∑ r ∈ Ico 1 N, h r * (b : ℤ) ^ r) =
      (∑ r ∈ Ico 1 i, h r * (b : ℤ) ^ r) + h i * (b : ℤ) ^ i := by
    obtain ⟨hi1, hiN⟩ := mem_Ico.mp hi_ico
    rw [← sum_Ico_consecutive _ hi1 hiN.le,
        ← sum_Ico_consecutive _ (Nat.le_succ i) (Nat.succ_le_of_lt hiN)]
    have hsing : ∑ r ∈ Ico i (i + 1), h r * (b : ℤ) ^ r = h i * (b : ℤ) ^ i := by simp
    have hrest : ∑ r ∈ Ico (i + 1) N, h r * (b : ℤ) ^ r = 0 :=
      sum_eq_zero fun r hr => by simp [hi_above r hr]
    rw [hsing, hrest, add_zero]
  have hsum_k_split : (∑ s ∈ Ico 1 N, k s * (c : ℤ) ^ s) =
      (∑ s ∈ Ico 1 j, k s * (c : ℤ) ^ s) + k j * (c : ℤ) ^ j := by
    obtain ⟨hj1, hjN⟩ := mem_Ico.mp hj_ico
    rw [← sum_Ico_consecutive _ hj1 hjN.le,
        ← sum_Ico_consecutive _ (Nat.le_succ j) (Nat.succ_le_of_lt hjN)]
    have hsing : ∑ s ∈ Ico j (j + 1), k s * (c : ℤ) ^ s = k j * (c : ℤ) ^ j := by simp
    have hrest : ∑ s ∈ Ico (j + 1) N, k s * (c : ℤ) ^ s = 0 :=
      sum_eq_zero fun s hs => by simp [hj_above s hs]
    rw [hsing, hrest, add_zero]
  have htop_eq_R : (h i : ℝ) * (b : ℝ) ^ i + (k j : ℝ) * (c : ℝ) ^ j =
      -(∑ r ∈ Ico 1 i, (h r : ℝ) * (b : ℝ) ^ r) -
       (∑ s ∈ Ico 1 j, (k s : ℝ) * (c : ℝ) ^ s) := by
    have hR : ((∑ r ∈ Ico 1 N, h r * (b : ℤ) ^ r +
                ∑ s ∈ Ico 1 N, k s * (c : ℤ) ^ s : ℤ) : ℝ) = 0 := by
      exact_mod_cast hrel
    rw [hsum_h_split, hsum_k_split] at hR
    push_cast at hR
    linarith
  have hH_sub_pos : (0 : ℝ) < (H : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (H : ℝ) := by exact_mod_cast (show 2 ≤ H by omega)
    linarith
  have hb_sub_pos : (0 : ℝ) < (b : ℝ) - 1 := by
    have : (H : ℝ) ≤ (b : ℝ) := by exact_mod_cast hb
    linarith
  have hc_sub_pos : (0 : ℝ) < (c : ℝ) - 1 := by
    have : (H : ℝ) ≤ (c : ℝ) := by exact_mod_cast hc
    linarith
  have hK_pos : (0 : ℝ) < (K : ℝ) := by exact_mod_cast (show 0 < K by omega)
  have hb_pos : (0 : ℝ) < (b : ℝ) := by linarith
  have hc_pos : (0 : ℝ) < (c : ℝ) := by linarith
  have htail_b : |∑ r ∈ Ico 1 i, (h r : ℝ) * (b : ℝ) ^ r| <
      ((K : ℝ) / ((H : ℝ) - 1)) * (b : ℝ) ^ i := by
    have hi1 : 1 ≤ i := (mem_Ico.mp hi_ico).1
    have hiN : i < N := (mem_Ico.mp hi_ico).2
    have h1 : |∑ r ∈ Ico 1 i, (h r : ℝ) * (b : ℝ) ^ r| ≤
        ∑ r ∈ Ico 1 i, (K : ℝ) * (b : ℝ) ^ r := by
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun r hr => ?_)
      rw [abs_mul, abs_of_pos (pow_pos hb_pos r)]
      have hhr : |(h r : ℝ)| ≤ (K : ℝ) := by
        exact_mod_cast hh_bdd r (mem_Ico.mpr ⟨(mem_Ico.mp hr).1, (mem_Ico.mp hr).2.trans hiN⟩)
      exact mul_le_mul_of_nonneg_right hhr (by positivity)
    rw [← mul_sum] at h1
    have hgeom : ∑ r ∈ Ico 1 i, (b : ℝ) ^ r = ((b : ℝ) ^ i - (b : ℝ)) / ((b : ℝ) - 1) := by
      rw [eq_div_iff hb_sub_pos.ne', mul_comm]
      exact geom_sum_ico_one (b : ℝ) hi1
    rw [hgeom] at h1
    have hstrict : (K : ℝ) * (((b : ℝ) ^ i - (b : ℝ)) / ((b : ℝ) - 1)) <
        ((K : ℝ) / ((b : ℝ) - 1)) * (b : ℝ) ^ i := by
      have hlt_num : (b : ℝ) ^ i - (b : ℝ) < (b : ℝ) ^ i := by linarith
      calc
        (K : ℝ) * (((b : ℝ) ^ i - (b : ℝ)) / ((b : ℝ) - 1))
            < (K : ℝ) * ((b : ℝ) ^ i / ((b : ℝ) - 1)) :=
          mul_lt_mul_of_pos_left ((div_lt_div_iff_of_pos_right hb_sub_pos).mpr hlt_num) hK_pos
        _ = ((K : ℝ) / ((b : ℝ) - 1)) * (b : ℝ) ^ i := by ring
    have hmono : ((K : ℝ) / ((b : ℝ) - 1)) * (b : ℝ) ^ i ≤
        ((K : ℝ) / ((H : ℝ) - 1)) * (b : ℝ) ^ i := by
      refine mul_le_mul_of_nonneg_right ?_ (by positivity)
      exact div_le_div_of_nonneg_left hK_pos.le hH_sub_pos
        (by linarith [show (H : ℝ) ≤ (b : ℝ) by exact_mod_cast hb])
    exact (h1.trans_lt hstrict).trans_le hmono
  have htail_c : |∑ s ∈ Ico 1 j, (k s : ℝ) * (c : ℝ) ^ s| <
      ((K : ℝ) / ((H : ℝ) - 1)) * (c : ℝ) ^ j := by
    have hj1 : 1 ≤ j := (mem_Ico.mp hj_ico).1
    have hjN : j < N := (mem_Ico.mp hj_ico).2
    have h1 : |∑ s ∈ Ico 1 j, (k s : ℝ) * (c : ℝ) ^ s| ≤
        ∑ s ∈ Ico 1 j, (K : ℝ) * (c : ℝ) ^ s := by
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun s hs => ?_)
      rw [abs_mul, abs_of_pos (pow_pos hc_pos s)]
      have hks : |(k s : ℝ)| ≤ (K : ℝ) := by
        exact_mod_cast hk_bdd s (mem_Ico.mpr ⟨(mem_Ico.mp hs).1, (mem_Ico.mp hs).2.trans hjN⟩)
      exact mul_le_mul_of_nonneg_right hks (by positivity)
    rw [← mul_sum] at h1
    have hgeom : ∑ s ∈ Ico 1 j, (c : ℝ) ^ s = ((c : ℝ) ^ j - (c : ℝ)) / ((c : ℝ) - 1) := by
      rw [eq_div_iff hc_sub_pos.ne', mul_comm]
      exact geom_sum_ico_one (c : ℝ) hj1
    rw [hgeom] at h1
    have hstrict : (K : ℝ) * (((c : ℝ) ^ j - (c : ℝ)) / ((c : ℝ) - 1)) <
        ((K : ℝ) / ((c : ℝ) - 1)) * (c : ℝ) ^ j := by
      have hlt_num : (c : ℝ) ^ j - (c : ℝ) < (c : ℝ) ^ j := by linarith
      calc
        (K : ℝ) * (((c : ℝ) ^ j - (c : ℝ)) / ((c : ℝ) - 1))
            < (K : ℝ) * ((c : ℝ) ^ j / ((c : ℝ) - 1)) :=
          mul_lt_mul_of_pos_left ((div_lt_div_iff_of_pos_right hc_sub_pos).mpr hlt_num) hK_pos
        _ = ((K : ℝ) / ((c : ℝ) - 1)) * (c : ℝ) ^ j := by ring
    have hmono : ((K : ℝ) / ((c : ℝ) - 1)) * (c : ℝ) ^ j ≤
        ((K : ℝ) / ((H : ℝ) - 1)) * (c : ℝ) ^ j := by
      refine mul_le_mul_of_nonneg_right ?_ (by positivity)
      exact div_le_div_of_nonneg_left hK_pos.le hH_sub_pos
        (by linarith [show (H : ℝ) ≤ (c : ℝ) by exact_mod_cast hc])
    exact (h1.trans_lt hstrict).trans_le hmono
  have htop_bound : |(h i : ℝ) * (b : ℝ) ^ i + (k j : ℝ) * (c : ℝ) ^ j| <
      ((K : ℝ) / ((H : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by
    rw [htop_eq_R]
    have hrew : -(∑ r ∈ Ico 1 i, (h r : ℝ) * (b : ℝ) ^ r) -
        (∑ s ∈ Ico 1 j, (k s : ℝ) * (c : ℝ) ^ s) =
        -((∑ r ∈ Ico 1 i, (h r : ℝ) * (b : ℝ) ^ r) +
          (∑ s ∈ Ico 1 j, (k s : ℝ) * (c : ℝ) ^ s)) := by ring
    rw [hrew, abs_neg]
    exact (abs_add_le _ _).trans_lt (by linarith [htail_b, htail_c])
  -- Step 4: Deduce opposite signs `h i * k j < 0` even at the sharp boundary `H = K + 1`.
  have hratio_le1 : (K : ℝ) / ((H : ℝ) - 1) ≤ 1 := by
    rw [div_le_one hH_sub_pos]
    have : (K : ℝ) + 1 ≤ (H : ℝ) := by exact_mod_cast hH
    linarith
  have hbi_pos : (0 : ℝ) < (b : ℝ) ^ i := pow_pos hb_pos i
  have hcj_pos : (0 : ℝ) < (c : ℝ) ^ j := pow_pos hc_pos j
  have htop_lt_sum : |(h i : ℝ) * (b : ℝ) ^ i + (k j : ℝ) * (c : ℝ) ^ j| <
      (b : ℝ) ^ i + (c : ℝ) ^ j :=
    htop_bound.trans_le (by nlinarith)
  have hopp : h i * k j < 0 := by
    rcases lt_or_gt_of_ne hi_ne with hi_neg | hi_pos <;>
    rcases lt_or_gt_of_ne hj_ne with hj_neg | hj_pos
    · exfalso
      have h1 : (h i : ℝ) ≤ -1 := by exact_mod_cast (by omega : h i ≤ -1)
      have h2 : (k j : ℝ) ≤ -1 := by exact_mod_cast (by omega : k j ≤ -1)
      have hneg_sum : (h i : ℝ) * (b : ℝ) ^ i + (k j : ℝ) * (c : ℝ) ^ j ≤
          -((b : ℝ) ^ i + (c : ℝ) ^ j) := by nlinarith
      have habs_ge : (b : ℝ) ^ i + (c : ℝ) ^ j ≤
          |(h i : ℝ) * (b : ℝ) ^ i + (k j : ℝ) * (c : ℝ) ^ j| := by
        have := neg_le_abs ((h i : ℝ) * (b : ℝ) ^ i + (k j : ℝ) * (c : ℝ) ^ j)
        linarith
      linarith
    · exact mul_neg_of_neg_of_pos hi_neg hj_pos
    · exact mul_neg_of_pos_of_neg hi_pos hj_neg
    · exfalso
      have h1 : (1 : ℝ) ≤ (h i : ℝ) := by exact_mod_cast (by omega : 1 ≤ h i)
      have h2 : (1 : ℝ) ≤ (k j : ℝ) := by exact_mod_cast (by omega : 1 ≤ k j)
      have hpos_sum : (b : ℝ) ^ i + (c : ℝ) ^ j ≤
          (h i : ℝ) * (b : ℝ) ^ i + (k j : ℝ) * (c : ℝ) ^ j := by nlinarith
      have habs_ge : (b : ℝ) ^ i + (c : ℝ) ^ j ≤
          |(h i : ℝ) * (b : ℝ) ^ i + (k j : ℝ) * (c : ℝ) ^ j| :=
        hpos_sum.trans (le_abs_self _)
      linarith
  have hu_bounds : 1 ≤ (h i).natAbs ∧ (h i).natAbs ≤ K := by
    refine ⟨Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hi_ne), ?_⟩
    have hbounds := abs_le.mp (hh_bdd i hi_ico)
    rcases Int.natAbs_eq (h i) with hi_eq | hi_eq <;> omega
  have hv_bounds : 1 ≤ (k j).natAbs ∧ (k j).natAbs ≤ K := by
    refine ⟨Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hj_ne), ?_⟩
    have hbounds := abs_le.mp (hk_bdd j hj_ico)
    rcases Int.natAbs_eq (k j) with hj_eq | hj_eq <;> omega
  have habs_rewrite :
      |((h i).natAbs : ℝ) * (b : ℝ) ^ i - ((k j).natAbs : ℝ) * (c : ℝ) ^ j| =
      |(h i : ℝ) * (b : ℝ) ^ i + (k j : ℝ) * (c : ℝ) ^ j| := by
    have hhi_abs : ((h i).natAbs : ℝ) = |(h i : ℝ)| := natAbs_cast_real (h i)
    have hkj_abs : ((k j).natAbs : ℝ) = |(k j : ℝ)| := natAbs_cast_real (k j)
    rw [hhi_abs, hkj_abs]
    rcases lt_or_gt_of_ne hi_ne with hi_neg | hi_pos
    · have hj_pos : 0 < k j := by nlinarith
      have hiR : (h i : ℝ) < 0 := by exact_mod_cast hi_neg
      have hjR : (0 : ℝ) < (k j : ℝ) := by exact_mod_cast hj_pos
      rw [abs_of_neg hiR, abs_of_pos hjR, ← abs_neg]
      congr 1; ring
    · have hj_neg : k j < 0 := by nlinarith
      have hiR : (0 : ℝ) < (h i : ℝ) := by exact_mod_cast hi_pos
      have hjR : (k j : ℝ) < 0 := by exact_mod_cast hj_neg
      rw [abs_of_pos hiR, abs_of_neg hjR]
      congr 1; ring
  rw [← habs_rewrite] at htop_bound
  exact ⟨i, hi_ico, j, hj_ico, hi_ne, hi_above, hj_ne, hj_above, hopp,
    hu_bounds.1, hu_bounds.2, hv_bounds.1, hv_bounds.2, htop_bound, htop_bound.le⟩

/-! ## 2. Package D2 / C2 Core: Multidimensional Character Necessity, Collapse, and Separations -/

/-- Multidimensional Weyl necessity: `JointUniform b x` forces every nonzero integer frequency
vector `t : Fin m → ℤ` to have vanishing Fourier mean along the simultaneous base-`b` shifts. -/
theorem fourier_of_jointUniform {b m : ℕ} {x : Fin m → ℝ}
    (hju : JointUniform b x) {t : Fin m → ℤ} (ht : t ≠ 0) :
    Tendsto (mean (fun n => phase (∑ j : Fin m, (t j : ℝ) * ((b : ℝ) ^ n * x j))))
      atTop (𝓝 0) := by
  classical
  obtain ⟨j0, hj0⟩ := Function.ne_iff.mp ht
  change t j0 ≠ 0 at hj0
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  rw [Metric.tendsto_atTop]
  intro ε hε
  let S : ℝ := ∑ j : Fin m, |(t j : ℝ)|
  obtain ⟨q, hq⟩ := exists_nat_gt (max (4 * Real.pi * S / ε) ((t j0).natAbs : ℝ) + 1)
  have hq_gt_max : max (4 * Real.pi * S / ε) ((t j0).natAbs : ℝ) < (q : ℝ) := by linarith
  have hq_gt_bound : 4 * Real.pi * S / ε < (q : ℝ) := (le_max_left _ _).trans_lt hq_gt_max
  have hq_gt_abs : (t j0).natAbs < q := by
    have hR : ((t j0).natAbs : ℝ) < (q : ℝ) := (le_max_right _ _).trans_lt hq_gt_max
    exact_mod_cast hR
  have hq_pos : 0 < q := lt_of_le_of_lt (Nat.zero_le _) hq_gt_abs
  let : NeZero q := ⟨hq_pos.ne'⟩
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq_pos
  have hχ0 : (t j0 : ZMod q) ≠ 0 := by
    intro e
    exact hj0 (Int.eq_zero_of_dvd_of_natAbs_lt_natAbs
      ((ZMod.intCast_zmod_eq_zero_iff_dvd ..).mp e) (by simpa using hq_gt_abs))
  let u (n : ℕ) (j : Fin m) : ℝ := shift b (x j) n
  let a (n : ℕ) (j : Fin m) : ℕ := ⌊u n j * (q : ℝ)⌋₊
  have huni (n : ℕ) (j : Fin m) : 0 ≤ u n j ∧ u n j < 1 :=
    ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩
  have ha (n : ℕ) (j : Fin m) : a n j < q :=
    (Nat.floor_lt (mul_nonneg (huni n j).1 hqr.le)).mpr
      (by simpa using mul_lt_mul_of_pos_right (huni n j).2 hqr)
  have bin (n : ℕ) (j : Fin m) (v : ℕ) :
      a n j = v ↔ (v : ℝ) / q ≤ u n j ∧ u n j < ((v : ℝ) + 1) / q := by
    rw [div_le_iff₀ hqr, lt_div_iff₀ hqr]
    exact Nat.floor_eq_iff (mul_nonneg (huni n j).1 hqr.le)
  let χ (z : Fin m → ZMod q) : ℂ :=
    ∏ j : Fin m, ZMod.stdAddChar ((t j : ZMod q) * z j)
  have integral : ∑ z : Fin m → ZMod q, χ z = 0 := by
    dsimp [χ]
    rw [(Fintype.prod_sum (fun (j : Fin m) (w : ZMod q) =>
          ZMod.stdAddChar ((t j : ZMod q) * w))).symm]
    refine prod_eq_zero (mem_univ j0) ?_
    exact AddChar.sum_eq_zero_of_ne_one (ZMod.isPrimitive_stdAddChar q hχ0)
  let lo (z : Fin m → ZMod q) (j : Fin m) : ℝ := ((z j).val : ℝ) / q
  let hi (z : Fin m → ZMod q) (j : Fin m) : ℝ := (((z j).val : ℝ) + 1) / q
  have weight (z : Fin m → ZMod q) :
      Tendsto (fun N => χ z * ((rectangleFrequency u (lo z) (hi z) N : ℝ) : ℂ))
        atTop (𝓝 (χ z * ((∏ j : Fin m, (hi z j - lo z j) : ℝ) : ℂ))) := by
    have hbox := hju (lo z) (hi z)
      (fun j => by dsimp [lo]; positivity)
      (fun j => by dsimp [lo, hi]; gcongr; linarith)
      (fun j => by
        dsimp [hi]
        exact (div_le_one hqr).mpr (by exact_mod_cast Nat.succ_le_of_lt (ZMod.val_lt (z j))))
    exact (tendsto_const_nhds (x := χ z)).mul
      (Complex.continuous_ofReal.continuousAt.tendsto.comp hbox)
  have hvol (z : Fin m → ZMod q) : (∏ j : Fin m, (hi z j - lo z j)) = (1 / (q : ℝ)) ^ m := by
    have hdiff : ∀ j : Fin m, hi z j - lo z j = 1 / (q : ℝ) := fun j => by dsimp [lo, hi]; ring
    simp [hdiff]
  simp_rw [hvol] at weight
  have sumzero := tendsto_finsetSum univ fun z _ => weight z
  rw [← sum_mul, integral, zero_mul] at sumzero
  let g (n : ℕ) : ℂ := χ (fun j => (a n j : ZMod q))
  have hg : Tendsto (mean g) atTop (𝓝 0) := by
    refine sumzero.congr fun N => ?_
    have decomp (z : Fin m → ZMod q) :
        χ z * ((rectangleFrequency u (lo z) (hi z) N : ℝ) : ℂ) =
          (∑ i ∈ range N, if (fun j => (a i j : ZMod q)) = z then χ z else 0) / (N : ℂ) := by
      unfold rectangleFrequency
      push_cast
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      have eqn (i : ℕ) : ((fun j => (a i j : ZMod q)) = z) ↔
          (∀ j : Fin m, lo z j ≤ u i j ∧ u i j < hi z j) := by
        rw [funext_iff]
        refine forall_congr' fun j => ?_
        rw [← (ZMod.val_injective q).eq_iff, ZMod.val_natCast_of_lt (ha i j), bin i j (z j).val]
      simp_rw [eqn]
      ring
    simp_rw [decomp]
    rw [← sum_div, sum_comm]
    simp [mean, g]
  let f (n : ℕ) : ℂ := phase (∑ j : Fin m, (t j : ℝ) * ((b : ℝ) ^ n * x j))
  have err (n : ℕ) : ‖f n - g n‖ ≤ ε / 2 := by
    have hf_eq : f n = phase (∑ j : Fin m, (t j : ℝ) * u n j) := by
      dsimp [f, u, shift]
      rw [phase, Complex.ofReal_sum, mul_sum, Complex.exp_sum,
          phase, Complex.ofReal_sum, mul_sum, Complex.exp_sum]
      refine prod_congr rfl fun j _ => ?_
      have hp := phase_fract (t j) ((b : ℝ) ^ n * x j)
      unfold phase at hp
      simpa [mul_assoc] using hp.symm
    have hg_eq : g n = phase (∑ j : Fin m, (t j : ℝ) * ((a n j : ℝ) / q)) := by
      dsimp [g, χ]
      rw [phase, Complex.ofReal_sum, mul_sum, Complex.exp_sum]
      refine prod_congr rfl fun j _ => ?_
      have ech := ZMod.stdAddChar_coe (N := q) (t j * (a n j : ℤ))
      change ZMod.stdAddChar ((t j : ZMod q) * (a n j : ZMod q)) = _
      have hcast : ((t j * (a n j : ℤ) : ℤ) : ZMod q) = (t j : ZMod q) * (a n j : ZMod q) := by
        push_cast; rfl
      rw [← hcast, ech]
      congr 1
      push_cast
      ring
    rw [hf_eq, hg_eq]
    refine (phase_sub_le _ _).trans ?_
    have hdiff_sum : (∑ j : Fin m, (t j : ℝ) * u n j) -
        (∑ j : Fin m, (t j : ℝ) * ((a n j : ℝ) / q)) =
        ∑ j : Fin m, (t j : ℝ) * (u n j - (a n j : ℝ) / q) := by
      rw [← sum_sub_distrib]
      exact sum_congr rfl fun j _ => by ring
    rw [hdiff_sum]
    have hsum_le : |∑ j : Fin m, (t j : ℝ) * (u n j - (a n j : ℝ) / q)| ≤ S * (1 / (q : ℝ)) := by
      dsimp [S]
      rw [sum_mul]
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => ?_)
      obtain ⟨hlo, hhi⟩ := (bin n j (a n j)).mp rfl
      rw [abs_mul, abs_of_nonneg (sub_nonneg.mpr hlo)]
      have hd : u n j - (a n j : ℝ) / q ≤ 1 / (q : ℝ) := by rw [add_div] at hhi; linarith
      exact mul_le_mul_of_nonneg_left hd (abs_nonneg _)
    refine (mul_le_mul_of_nonneg_left hsum_le (by positivity)).trans ?_
    have hbound := (div_lt_iff₀ hε).mp hq_gt_bound
    have hrew : 2 * Real.pi * (S * (1 / (q : ℝ))) = (2 * Real.pi * S) / (q : ℝ) := by ring
    rw [hrew, div_le_iff₀ hqr]
    linarith
  obtain ⟨N₀, hN₀⟩ := eventually_atTop.mp
    ((tendsto_zero_iff_norm_tendsto_zero.mp hg).eventually_lt_const (half_pos hε))
  refine ⟨max 1 N₀, fun N hN => ?_⟩
  have hN' : (0 : ℝ) < N :=
    by exact_mod_cast (lt_of_lt_of_le zero_lt_one ((le_max_left ..).trans hN))
  have dist : ‖mean f N - mean g N‖ ≤ ε / 2 := by
    rw [mean, mean, ← sub_div, ← sum_sub_distrib, norm_div, Complex.norm_natCast, div_le_iff₀ hN']
    refine (norm_sum_le _ _).trans ((sum_le_sum fun i _ => err i).trans_eq ?_)
    simp [mul_comm]
  have tri := norm_add_le (mean f N - mean g N) (mean g N)
  rw [sub_add_cancel] at tri
  rw [Real.dist_eq, sub_zero, abs_of_nonneg (norm_nonneg _)]
  change ‖mean f N‖ < ε
  linarith [hN₀ N ((le_max_right ..).trans hN)]

/-- **Exact character necessity**: if `x : Fin m → ℝ` is `JointUniform b` (`b ≥ 2`), then every
nonzero integer linear combination `∑ j, t_j x_j` is `NormalIn b`. -/
theorem scalar_normal_of_jointUniform {b m : ℕ} (hb : 2 ≤ b) {x : Fin m → ℝ}
    (hju : JointUniform b x) {t : Fin m → ℤ} (ht : t ≠ 0) :
    NormalIn b (∑ j : Fin m, (t j : ℝ) * x j) := by
  refine normal_of_fourier hb _ fun h hh => ?_
  have hht : (fun j : Fin m => h * t j) ≠ 0 := by
    obtain ⟨j0, hj0⟩ := Function.ne_iff.mp ht
    intro hzero
    exact mul_ne_zero hh hj0 (congrFun hzero j0)
  have hf := fourier_of_jointUniform hju hht
  refine hf.congr fun N => ?_
  congr 1
  funext n
  congr 1
  rw [mul_sum, mul_sum]
  refine sum_congr rfl fun j _ => ?_
  push_cast
  ring

/-- **Complete multidimensional Weyl character `iff`** for simultaneous base-`b` shifts (`b ≥ 2`). -/
theorem jointUniform_iff_scalar_normal {b m : ℕ} (hb : 2 ≤ b) (x : Fin m → ℝ) :
    JointUniform b x ↔ ∀ t : Fin m → ℤ, t ≠ 0 → NormalIn b (∑ j : Fin m, (t j : ℝ) * x j) :=
  ⟨fun hju _ ht => scalar_normal_of_jointUniform hb hju ht,
   JointWeyl.rectangle_of_scalar_normal x⟩

/-- No rational number is normal in any integer base `b ≥ 2`. -/
theorem not_normalIn_rat {b : ℕ} (hb : 2 ≤ b) (q : ℚ) : ¬ NormalIn b (q : ℝ) := by
  intro hnq
  have hn0 : NormalIn b (0 : ℝ) := by
    have htr := (normal_add_rat_iff hb (q : ℝ) (-q)).mpr hnq
    have hz : (q : ℝ) + ((-q : ℚ) : ℝ) = 0 := by push_cast; ring
    rwa [hz] at htr
  have h1 := hn0.2 1 1 zero_lt_one (by rw [pow_one]; omega)
  have h0 : Tendsto (fun _ : ℕ => (0 : ℝ)) atTop (𝓝 (1 / (b : ℝ) ^ 1)) := by
    refine h1.congr fun N => ?_
    unfold frequency
    rw [filter_eq_empty_iff.mpr]
    · simp
    · intro i _ h
      have hs0 : shift b 0 i = 0 := by simp [shift]
      have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (by omega : 0 < b)
      have hlo : (0 : ℝ) < ((1 : ℕ) : ℝ) / (b : ℝ) ^ 1 := by
        simpa using div_pos one_pos hb_pos
      linarith [h.1, hs0]
  have heq : (0 : ℝ) = 1 / (b : ℝ) ^ 1 := tendsto_nhds_unique tendsto_const_nhds h0
  have hpos : (0 : ℝ) < 1 / (b : ℝ) ^ 1 := by
    rw [pow_one]; exact div_pos one_pos (by exact_mod_cast (by omega : 0 < b))
  linarith

/-- Any nonzero integer linear combination whose value is **not** base-`b` normal (including any
non-normal irrational constant!) obstructs `JointUniform b`. -/
theorem not_jointUniform_of_not_normal_comb {b m : ℕ} (hb : 2 ≤ b) {x : Fin m → ℝ}
    {t : Fin m → ℤ} (ht : t ≠ 0) {α : ℝ}
    (hcomb : ∑ j : Fin m, (t j : ℝ) * x j = α) (hnot : ¬ NormalIn b α) :
    ¬ JointUniform b x := by
  intro hju
  exact hnot (hcomb ▸ scalar_normal_of_jointUniform hb hju ht)

/-- In particular, any nonzero integer linear combination equal to a rational constant `q : ℚ`
obstructs `JointUniform b` in every base `b ≥ 2`. -/
theorem not_jointUniform_of_rat_linear_comb {b m : ℕ} (hb : 2 ≤ b) {x : Fin m → ℝ}
    {t : Fin m → ℤ} (ht : t ≠ 0) (q : ℚ)
    (hcomb : ∑ j : Fin m, (t j : ℝ) * x j = (q : ℝ)) :
    ¬ JointUniform b x :=
  not_jointUniform_of_not_normal_comb hb ht hcomb (not_normalIn_rat hb q)

/-- If every nonconstant polynomial in `Polynomial ℚ` is base-`b` normal at `x`, then `x` is
transcendental over `ℚ` (no nonzero `Q : Polynomial ℚ` vanishes at `x`). -/
theorem aeval_ne_zero_of_all_poly_normal {b : ℕ} (hb : 2 ≤ b) {x : ℝ}
    (hpoly : ∀ P : Polynomial ℚ, 1 ≤ P.natDegree → NormalIn b (Polynomial.aeval x P))
    {Q : Polynomial ℚ} (hQ : Q ≠ 0) :
    Polynomial.aeval x Q ≠ 0 := by
  intro hzero
  by_cases hdeg : 1 ≤ Q.natDegree
  · have hn := hpoly Q hdeg
    rw [hzero] at hn
    exact not_normalIn_rat hb 0 (by simpa using hn)
  · have hd0 : Q.natDegree = 0 := by omega
    rw [Polynomial.eq_C_of_natDegree_eq_zero hd0] at hQ hzero
    have hc_ne : Q.coeff 0 ≠ 0 := fun hc => hQ (by simp [hc])
    rw [Polynomial.aeval_C, eq_ratCast, Rat.cast_eq_zero] at hzero
    exact hc_ne hzero

/-- Cleared-denominator numerator for component `j` of a univariate rational tuple `(P_l / Q_l)`. -/
noncomputable def polyClearedNum {m : ℕ}
    (P Q : Fin m → Polynomial ℚ) (j : Fin m) : Polynomial ℚ :=
  P j * ∏ l ∈ univ.erase j, Q l

/-- Common denominator `∏_l Q_l` of a univariate rational tuple. -/
noncomputable def polyClearedDen {m : ℕ}
    (Q : Fin m → Polynomial ℚ) : Polynomial ℚ :=
  ∏ l : Fin m, Q l

/-- **All-rational-image character collapse** (Package D2 Collapse):
If every nonconstant univariate rational function `A / B ∈ ℚ(t) \ ℚ` is base-`b` normal at `x`,
then `x` avoids all poles (`aeval x (Q j) ≠ 0`) and **every** finite rational-function tuple
`(P_0(x)/Q_0(x), ..., P_{m-1}(x)/Q_{m-1}(x))` satisfies `JointUniform b` **if and only if**
no nonzero integer linear combination is a constant rational function over `ℚ`. -/
theorem univariate_rat_image_collapse_iff {b m : ℕ} (hb : 2 ≤ b) {x : ℝ}
    (hrat : ∀ A B : Polynomial ℚ, B ≠ 0 → (∀ c : ℚ, A ≠ Polynomial.C c * B) →
      NormalIn b (Polynomial.aeval x A / Polynomial.aeval x B))
    (P Q : Fin m → Polynomial ℚ) (hQ : ∀ j : Fin m, Q j ≠ 0) :
    (∀ j : Fin m, Polynomial.aeval x (Q j) ≠ 0) ∧
    (JointUniform b (fun j : Fin m =>
      Polynomial.aeval x (P j) / Polynomial.aeval x (Q j)) ↔
      (∀ t : Fin m → ℤ, t ≠ 0 → ∀ c : ℚ,
        ∑ j : Fin m, Polynomial.C (t j : ℚ) * polyClearedNum P Q j ≠
          Polynomial.C c * polyClearedDen Q)) := by
  have hpoly : ∀ A : Polynomial ℚ, 1 ≤ A.natDegree → NormalIn b (Polynomial.aeval x A) := by
    intro A hA
    have hnc : ∀ c : ℚ, A ≠ Polynomial.C c * 1 := by
      intro c heq
      rw [mul_one] at heq
      rw [heq, Polynomial.natDegree_C] at hA
      omega
    have hn := hrat A 1 one_ne_zero hnc
    simpa using hn
  have hQx : ∀ j : Fin m, Polynomial.aeval x (Q j) ≠ 0 :=
    fun j => aeval_ne_zero_of_all_poly_normal hb hpoly (hQ j)
  have hDen_ne : polyClearedDen Q ≠ 0 := by
    unfold polyClearedDen
    exact prod_ne_zero_iff.mpr fun j _ => hQ j
  have hDenx_ne : Polynomial.aeval x (polyClearedDen Q) ≠ 0 :=
    aeval_ne_zero_of_all_poly_normal hb hpoly hDen_ne
  have hcomp_eq (j : Fin m) :
      Polynomial.aeval x (polyClearedNum P Q j) / Polynomial.aeval x (polyClearedDen Q) =
        Polynomial.aeval x (P j) / Polynomial.aeval x (Q j) := by
    unfold polyClearedNum polyClearedDen
    rw [← mul_prod_erase univ Q (mem_univ j), map_mul, map_mul]
    have hrest_ne : Polynomial.aeval x (∏ l ∈ univ.erase j, Q l) ≠ 0 := by
      rw [map_prod]
      exact prod_ne_zero_iff.mpr fun l _ => hQx l
    exact mul_div_mul_right _ _ hrest_ne
  have hcomb_eval (t : Fin m → ℤ) :
      Polynomial.aeval x (∑ j : Fin m, Polynomial.C (t j : ℚ) * polyClearedNum P Q j) /
        Polynomial.aeval x (polyClearedDen Q) =
      ∑ j : Fin m, (t j : ℝ) * (Polynomial.aeval x (P j) / Polynomial.aeval x (Q j)) := by
    rw [map_sum, Finset.sum_div]
    refine sum_congr rfl fun j _ => ?_
    rw [map_mul, Polynomial.aeval_C, eq_ratCast, Rat.cast_intCast, mul_div_assoc, hcomp_eq j]
  refine ⟨hQx, ?_⟩
  rw [jointUniform_iff_scalar_normal hb]
  constructor
  · intro hall t ht c hconst
    have hn := hall t ht
    rw [← hcomb_eval t, hconst, map_mul, Polynomial.aeval_C, eq_ratCast,
        mul_div_cancel_right₀ _ hDenx_ne] at hn
    exact not_normalIn_rat hb c hn
  · intro hnc t ht
    rw [← hcomb_eval t]
    exact hrat _ (polyClearedDen Q) hDen_ne (hnc t ht)

/-- Direct Weyl-average rational-tuple collapse via `Phase88Boxes.rectangle_of_weyl`:
if every nonzero integer combination of `(R_0, ..., R_{m-1})` has vanishing base-`b` Weyl averages
at frequency `1` (which already covers all nonzero integer multiples `h • t`), then `(R_0, ..., R_{m-1})`
is `JointUniform b`. -/
theorem jointUniform_rat_tuple_of_weyl {b m : ℕ} (R : Fin m → ℝ)
    (hweyl : ∀ t : Fin m → ℤ, t ≠ 0 →
      Tendsto (mean (fun n => phase ((b : ℝ) ^ n * ∑ j : Fin m, (t j : ℝ) * R j)))
        atTop (𝓝 0)) :
    JointUniform b R := by
  intro a c ha hac hc
  have H : ∀ t : Fin m → ℤ, t ≠ 0 →
      Tendsto (mean (fun n => phase (∑ j : Fin m, (t j : ℝ) * ((b : ℝ) ^ n * R j))))
        atTop (𝓝 0) := by
    intro t ht
    refine (hweyl t ht).congr fun N => ?_
    congr 1; funext n; congr 1
    rw [mul_sum]
    exact sum_congr rfl fun j _ => by ring
  simpa [shift] using
    Phase88Boxes.rectangle_of_weyl (fun n j => (b : ℝ) ^ n * R j) H a c ha hac hc

/-- **All-polynomial vs. joint-power collapse** (Package D1/D2):
Every nonconstant rational-coefficient polynomial `P ∈ ℚ[t] \ ℚ` is base-`b` normal at `x`
**if and only if** every finite positive-power tuple `(x, x^2, ..., x^d)` is `JointUniform b`. -/
theorem all_poly_normal_iff_jointUniform_powers {b : ℕ} (hb : 2 ≤ b) (x : ℝ) :
    (∀ P : Polynomial ℚ, 1 ≤ P.natDegree → NormalIn b (Polynomial.aeval x P)) ↔
      (∀ d : ℕ, JointUniform b (fun k : Fin d => x ^ (k.val + 1))) := by
  constructor
  · intro hpoly d
    rw [jointUniform_iff_scalar_normal hb]
    intro t ht
    let P_t : Polynomial ℚ :=
      ∑ k : Fin d, Polynomial.C (t k : ℚ) * Polynomial.X ^ (k.val + 1)
    have hsum_coeff : ∀ (s : Finset (Fin d)) (n : ℕ),
        (∑ j ∈ s, Polynomial.C (t j : ℚ) * Polynomial.X ^ (j.val + 1)).coeff n =
        ∑ j ∈ s, (Polynomial.C (t j : ℚ) * Polynomial.X ^ (j.val + 1)).coeff n := by
      intro s n
      induction s using Finset.induction_on with
      | empty => simp
      | @insert a s ha ih =>
        rw [sum_insert ha, Polynomial.coeff_add, sum_insert ha, ih]
    have hcoeff : ∀ k : Fin d, P_t.coeff (k.val + 1) = (t k : ℚ) := by
      intro k
      dsimp [P_t]
      rw [hsum_coeff]
      simp_rw [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow]
      rw [Finset.sum_eq_single k]
      · simp
      · intro j _ hne
        have hval_ne : k.val ≠ j.val := fun h => hne (Fin.ext h.symm)
        simp [hval_ne]
      · intro hnot; exact (hnot (mem_univ k)).elim
    obtain ⟨k0, hk0⟩ := Function.ne_iff.mp ht
    have hcoeff_ne : P_t.coeff (k0.val + 1) ≠ 0 := by
      rw [hcoeff k0]
      exact_mod_cast hk0
    have hdeg : 1 ≤ P_t.natDegree :=
      (show 1 ≤ k0.val + 1 by omega).trans (Polynomial.le_natDegree_of_ne_zero hcoeff_ne)
    have heval : Polynomial.aeval x P_t = ∑ k : Fin d, (t k : ℝ) * x ^ (k.val + 1) := by
      dsimp [P_t]
      rw [map_sum]
      refine sum_congr rfl fun k _ => ?_
      rw [map_mul, map_pow, Polynomial.aeval_C, Polynomial.aeval_X, eq_ratCast, Rat.cast_intCast]
    simpa [heval] using hpoly P_t hdeg
  · intro hpow P hdeg
    let d : ℕ := P.natDegree
    have hd1 : 1 ≤ d := hdeg
    let D : ℕ := ∏ k : Fin d, (P.coeff (k.val + 1)).den
    have hD_pos : 0 < D := prod_pos fun k _ => (P.coeff (k.val + 1)).pos
    have hD_dvd : ∀ k : Fin d, (P.coeff (k.val + 1)).den ∣ D :=
      fun k => dvd_prod_of_mem (fun j : Fin d => (P.coeff (j.val + 1)).den) (mem_univ k)
    let m_k : Fin d → ℕ := fun k => D / (P.coeff (k.val + 1)).den
    let t : Fin d → ℤ := fun k => (P.coeff (k.val + 1)).num * Nat.cast (m_k k)
    have ht_real : ∀ k : Fin d, (t k : ℝ) = (D : ℝ) * ((P.coeff (k.val + 1) : ℚ) : ℝ) := by
      intro k
      let q : ℚ := P.coeff (k.val + 1)
      have htk : (t k : ℝ) = (q.num : ℝ) * (m_k k : ℝ) := by
        dsimp only [t, q]
        rw [Int.cast_mul, Int.cast_natCast]
      have hDR : (D : ℝ) = (q.den : ℝ) * (m_k k : ℝ) := by
        have hmul : q.den * m_k k = D := Nat.mul_div_cancel' (hD_dvd k)
        exact_mod_cast hmul.symm
      have hqR : (q : ℝ) = (q.num : ℝ) / (q.den : ℝ) := by
        exact_mod_cast (Rat.num_div_den q).symm
      have hden_ne : (q.den : ℝ) ≠ 0 := by exact_mod_cast q.den_nz
      change (t k : ℝ) = (D : ℝ) * (q : ℝ)
      calc
        (t k : ℝ) = (q.num : ℝ) * (m_k k : ℝ) := htk
        _ = ((q.den : ℝ) * ((q.num : ℝ) / (q.den : ℝ))) * (m_k k : ℝ) := by
          rw [mul_div_cancel₀ _ hden_ne]
        _ = ((q.den : ℝ) * (m_k k : ℝ)) * ((q.num : ℝ) / (q.den : ℝ)) := by ring
        _ = (D : ℝ) * (q : ℝ) := by rw [← hDR, ← hqR]
    let k_top : Fin d := ⟨d - 1, by omega⟩
    have hP_ne : P ≠ 0 := fun h0 => by simp [d, h0] at hd1
    have htop_coeff_ne : P.coeff d ≠ 0 := by
      change P.coeff P.natDegree ≠ 0
      rw [Polynomial.coeff_natDegree]
      exact Polynomial.leadingCoeff_ne_zero.mpr hP_ne
    have ht_ne : t ≠ 0 := by
      intro ht0
      have htk := congrFun ht0 k_top
      have hR : (t k_top : ℝ) = 0 := by rw [htk]; simp
      rw [ht_real k_top, show k_top.val + 1 = d by dsimp [k_top]; omega] at hR
      have hD_ne : (D : ℝ) ≠ 0 := by exact_mod_cast hD_pos.ne'
      have hcoeff0 : ((P.coeff d : ℚ) : ℝ) = 0 := (mul_eq_zero.mp hR).resolve_left hD_ne
      exact htop_coeff_ne (Rat.cast_eq_zero.mp hcoeff0)
    have hn_comb := scalar_normal_of_jointUniform hb (hpow d) ht_ne
    have hsum_eq : (∑ k : Fin d, (t k : ℝ) * x ^ (k.val + 1)) =
        (D : ℝ) * (Polynomial.aeval x P - ((P.coeff 0 : ℚ) : ℝ)) := by
      simp_rw [ht_real, mul_assoc]
      rw [← mul_sum]
      congr 1
      rw [Polynomial.aeval_eq_sum_range]
      rw [show P.natDegree + 1 = d + 1 from rfl, Finset.sum_range_succ']
      simp only [pow_zero, Rat.smul_one_eq_cast]
      have hfin : (∑ i ∈ range d, ((P.coeff (i + 1) : ℚ) : ℝ) * x ^ (i + 1)) =
          ∑ k : Fin d, ((P.coeff (k.val + 1) : ℚ) : ℝ) * x ^ (k.val + 1) := by
        rw [Fin.sum_univ_eq_sum_range (fun i => ((P.coeff (i + 1) : ℚ) : ℝ) * x ^ (i + 1)) d]
      have hsub : (∑ i ∈ range d, P.coeff (i + 1) • x ^ (i + 1)) + ((P.coeff 0 : ℚ) : ℝ) -
          ((P.coeff 0 : ℚ) : ℝ) =
          ∑ i ∈ range d, ((P.coeff (i + 1) : ℚ) : ℝ) * x ^ (i + 1) := by
        rw [add_sub_cancel_right]
        refine sum_congr rfl fun i _ => ?_
        rw [Algebra.smul_def, Algebra.algebraMap_eq_smul_one, Rat.smul_one_eq_cast]
      rw [hsub, hfin]
    rw [hsum_eq] at hn_comb
    have hn_shifted : NormalIn b (Polynomial.aeval x P - ((P.coeff 0 : ℚ) : ℝ)) :=
      (normal_mul_nat_iff hb hD_pos _).mp hn_comb
    have hn_P := (normal_add_rat_iff hb (Polynomial.aeval x P - ((P.coeff 0 : ℚ) : ℝ))
      (P.coeff 0)).mpr hn_shifted
    simpa using hn_P

/-! ## 3. Exact Algebraic Non-Containment Witnesses in `Polynomial ℚ` (Separating D2 Levels) -/

/-- **No positive power monomial lies in `ℚ + ℚ · (X^2 - X)`**:
Even including `c = 0`, evaluating at the two roots `0` and `1` of `X^2 - X` forces `0 = a` and
`1 = a`, an immediate contradiction in `ℚ`. -/
theorem monomial_ne_const_add_mul_sq_sub {k : ℕ} (hk : 1 ≤ k) (a c : ℚ) :
    (Polynomial.X : Polynomial ℚ) ^ k ≠
      Polynomial.C a + Polynomial.C c * (Polynomial.X ^ 2 - Polynomial.X) := by
  intro heq
  have hev0 := congrArg (Polynomial.eval 0) heq
  have hev1 := congrArg (Polynomial.eval 1) heq
  have hk0 : k ≠ 0 := by omega
  simp [zero_pow hk0] at hev0 hev1
  linarith

/-- Explicit `c ≠ 0` signature requested for Package D2/C2:
`∀ k ≥ 1, ∀ a c : ℚ, c ≠ 0 → X^k ≠ C a + C c * (X^2 - X)` in `Polynomial ℚ`. -/
theorem monomial_not_in_span_sq_sub (k : ℕ) (hk : 1 ≤ k) (a c : ℚ) (_hc : c ≠ 0) :
    (Polynomial.X : Polynomial ℚ) ^ k ≠
      Polynomial.C a + Polynomial.C c * (Polynomial.X ^ 2 - Polynomial.X) :=
  monomial_ne_const_add_mul_sq_sub hk a c

/-- Negative / Laurent powers `t^(-k)` (`k ≥ 1`) also avoid `ℚ + ℚ · (t^2 - t)` in `ℚ(t)`:
cleared-denominator identity `1 ≠ X^k * (C a + C c * (X^2 - X))` in `Polynomial ℚ`. -/
theorem one_ne_monomial_mul_const_add_sq_sub {k : ℕ} (hk : 1 ≤ k) (a c : ℚ) :
    (1 : Polynomial ℚ) ≠
      Polynomial.X ^ k * (Polynomial.C a + Polynomial.C c * (Polynomial.X ^ 2 - Polynomial.X)) := by
  intro heq
  have hev0 := congrArg (Polynomial.eval 0) heq
  have hk0 : k ≠ 0 := by omega
  simp [zero_pow hk0] at hev0

/-- Every nonconstant polynomial `P ∈ ℚ[t] \ ℚ` (`1 ≤ P.natDegree`) avoids the reciprocal
exception span `ℚ + ℚ · t⁻¹`: cleared-denominator identity `X * P ≠ C a * X + C c`. -/
theorem poly_not_in_span_inv (P : Polynomial ℚ) (hP : 1 ≤ P.natDegree) (a c : ℚ) :
    Polynomial.X * P ≠ Polynomial.C a * Polynomial.X + Polynomial.C c := by
  intro heq
  have hP0 : P ≠ 0 := fun h => by simp [h] at hP
  have hdeg_lhs : (Polynomial.X * P).natDegree = 1 + P.natDegree := by
    rw [Polynomial.natDegree_mul Polynomial.X_ne_zero hP0, Polynomial.natDegree_X]
  have hdeg_rhs : (Polynomial.C a * Polynomial.X + Polynomial.C c).natDegree ≤ 1 := by
    refine (Polynomial.natDegree_add_le _ _).trans (max_le ?_ ?_)
    · exact (Polynomial.natDegree_mul_le (p := Polynomial.C a) (q := Polynomial.X)).trans
        (by simp [Polynomial.natDegree_C, Polynomial.natDegree_X])
    · simp [Polynomial.natDegree_C]
  rw [heq] at hdeg_lhs
  omega

/-- **Kernel-verified D2 separation bridge (`P_pow ⊊ J_pow`)**:
For any real `X_*` satisfying Package C's classification for `f(t) = t^2 - t` (every polynomial
outside `ℚ + ℚ(t^2 - t)` is absolutely normal at `X_*`, while `X_*^2 - X_*` fails base `3`),
**every individual positive power `X_*^k` (`k ≥ 1`) is normal in every integer base `b ≥ 2`**,
**yet the pair `(X_*, X_*^2)` is NOT `JointUniform 3`**! -/
theorem powers_normal_not_jointUniform_of_sq_sub_span {X : ℝ}
    (hpass : ∀ P : Polynomial ℚ,
      (∀ a c : ℚ, P ≠ Polynomial.C a + Polynomial.C c * (Polynomial.X ^ 2 - Polynomial.X)) →
      AbsoluteNormal (Polynomial.aeval X P))
    (hfail : ¬ NormalIn 3 (X ^ 2 - X)) :
    (∀ k : ℕ, 1 ≤ k → AbsoluteNormal (X ^ k)) ∧
    ¬ JointUniform 3 ![X, X ^ 2] := by
  refine ⟨fun k hk => ?_, ?_⟩
  · have hp := hpass (Polynomial.X ^ k) (monomial_ne_const_add_mul_sq_sub hk)
    simpa using hp
  · intro hju
    let t : Fin 2 → ℤ := ![-1, 1]
    have ht : t ≠ 0 := by
      intro h0
      have := congrFun h0 1
      dsimp [t] at this
      omega
    have hn := scalar_normal_of_jointUniform (by decide : 2 ≤ 3) hju ht
    have hcomb : (∑ j : Fin 2, (t j : ℝ) * (![X, X ^ 2] j)) = X ^ 2 - X := by
      simp [Fin.sum_univ_two, t]
      ring
    rw [hcomb] at hn
    exact hfail hn

end NormalityChecker.Phase93Range
