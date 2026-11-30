module

public import NormalityChecker.BinaryDiscrepancy
public import NormalityChecker.NafGeometricTransfer
public import Mathlib.Data.Nat.Bitwise
public import Mathlib.Data.Nat.PrimeFin
public import Mathlib.Algebra.Order.Floor.Semifield
public import Mathlib.Topology.Compactness.Compact
public import Mathlib.Topology.Algebra.Monoid
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Tactic

/-! # Phase 29 Track D Part 2: Distributional Constraint Synthesis, Combined-Constraint Theorems, `E*(4)` Carry Transfer & Toy Cryptographic Bridge

Kernel-checked formalization of Phase 29 Track D Priorities #1, #2, and #6 (plus the Track E3
finite-seed Walsh–Fourier / Plancherel bridge). Every theorem depends only on the standard Lean
axioms `propext`, `Classical.choice`, and `Quot.sound` (zero `sorry`, zero external axioms).

1. **Priority #1 — Stationary Finite-Word Distributions, Rational LP Farkas Dual Soundness,
   Real-Orbit Telescoping, and Compactness / Finite-Intersection Principle (Track A1 & A3):**
   - `WordDist b k`, `wordPrefix`, `wordSuffix`, `IsStationary`, `isStationary_iff_marginals`,
     `IsStationary.sum_potential_diff_eq_zero`: finite-word probability distributions on
     `Fin (b ^ k)` and exact flow conservation (left-marginal = right-marginal).
   - `farkas_lower_bound`, `farkas_infeasible`, `farkas_lower_bound_rat`, `farkas_infeasible_rat`:
     exact real and rational LP Farkas dual-certificate soundness over stationary word
     distributions.
   - `wordAtFin`, `wordPrefix_wordAtFin`, `wordSuffix_wordAtFin`, `orbit_telescoping_wordFreq_bound`:
     universal finite-prefix orbit telescoping lifting pointwise potential inequalities on
     `Fin (b ^ (k + 1))` directly to `SimpleNormalityKernel.wordFreq` inequalities with explicit
     `O(1 / N)` boundary error.
   - `compact_finite_intersection_empty_iff`, `compact_common_model_of_finite_subfamilies`,
     `compact_badSet_exclusion_iff`, `compact_quantitative_gap`, `StationaryPolytope`,
     `isCompact_stationaryPolytope`: compactness and finite-intersection synthesis principle
     (Theorem A1.2) and compactness of the shift-consistent polytope `𝒫_b(k + 1)`.

2. **Priority #2 — Combined-Constraint Synergy Theorems A5.3, A5.1, and A5.2 + Explicit
   Separate-Insufficiency Countermodels:**
   - **Theorem A5.3 (NAF Upper Bound + Digit-`1` Lower Bound ⟹ Forced `1111` Runs):**
     `nafPotential`, `naf_digitOne_pointwise` (16-case `decide`), `stationary_naf_digitOne_bound`,
     `wordFreq_1111_ge_of_naf_and_digitOne`, `liminf_wordFreq_1111_ge_of_naf_and_digitOne`,
     `liminf_wordFreq_1111_ge_of_nafDensityLE`, `erdosBorweinPlus_64_wordFreq_1111_ge_of_digitOne`,
     plus both separate countermodels (`a53_countermodel_naf_only_dist`,
     `a53_countermodel_digitOne_only_dist`, `a53_countermodel_naf_only_real`,
     `a53_countermodel_digitOne_only_real`).
   - **Theorem A5.1 (Digit-Mass Upper Bound + Zero-Run Exclusion ⟹ Positive Transitions &
     `D⁺(x; 2) < 1`):** `a51Potential3`, `a51_level3_pointwise`, `stationary_a51_level3_bound`,
     `transitionFrequency_ge_of_digit_and_zeroRun`, `transitionDensity_ge_of_digit_and_zeroRun`,
     `asymptoticDiscrepancy_lt_one_of_digit_and_zeroRun`, plus the explicit non-dyadic sparse
     series `sparseSquareSeries` and both separate countermodels
     (`a51_countermodel_digitOne_only`, `a51_countermodel_zeroRun_only`).
   - **Theorem A5.2 (Coupled Scaling `3 {2^n y} ≡ {2^n x} (mod 1)` ⟹ Positive Transitions &
     `D⁺(x; 2) < 1`):** `carry3`, `carry3_transducer_step`, `g23Next`, `g23_step_eq`,
     `g23_complement_automorphism`, `g23_word_001_or_110_forces_x_transition`,
     `shift_three_mul_transition_of_001_or_110`, `transitionFrequency_coupled_three_ge`,
     `transitionDensity_coupled_three_ge`, `asymptoticDiscrepancy_lt_one_of_coupled_three`,
     plus both separate countermodels (`a52_countermodel_y_trans_only`,
     `a52_countermodel_torsion_only`) and sharp witness `y = 1/5, x = 3/5`
     (`a52_sharp_witness_one_fifth`).

3. **Priority #6 — `E*(4)` Elementary Carry-Transfer Deduction (Stage 0.2 `audit-e-star-4.md`):**
   - `omegaDistinct`, `EStarFour`, `SimplyNormalIn`, `PubC`, `AveragedCollision` (isolated formal
     hypothesis slot for Tao–Teräväinen `arXiv:2512.01739v2`), `PrefixIdentity`, `arrival`,
     `ExcessToCarry`.
   - Reusable combinatorial & probabilistic lemmas: `floor_half_ge_posPart_sub_one_div_two`,
     `sum_sq_le_pos_card_mul_sum_sq`, `second_moment_pos_prob_ge`.
   - Main theorems: `eStarFour_digitFreq_frequently_le` (explicit quantitative deficit
     `cStar ^ 2 / (8 * (cStar + Ctri))` along `N = 2 ^ (j + 1)`) and
     `eStarFour_not_simplyNormal_of_averagedCollision` (`¬ SimplyNormalIn 2 EStarFour`).

4. **Track E3 Optional Bridge — Finite-Seed Walsh–Fourier Distinguishers & Plancherel Identity:**
   - `unifProb`, `genProb`, `distAdv`, `pointProb`, `tvDist`, `parityBit`, `walshCoeff`,
     `collisionProb`.
   - `distAdv_le_tvDist`, `wordBias_gives_distAdv`, `unifProb_parityBit_eq_half`,
     `walshBias_gives_distAdv`, `collisionProb_eq_walsh_sum`,
     `collisionProb_eq_inv_card_add_nonzero_walsh`, `collisionProb_ge_inv_card`.
-/

@[expose] public section

open Finset Filter
open scoped Topology

namespace NormalityChecker.ConstraintSynthesis

open NormalityChecker SimpleNormalityKernel NafGeometricTransfer DigitMassTransfer

/-! ## Section 1: Finite-Word Stationary Distributions & Rational LP Farkas Dual Soundness -/

section StationaryFarkas

/-- A finite-word probability distribution on length-`k` words in base `b`
(encoded as `Fin (b ^ k)` in big-endian radix order). -/
structure WordDist (b k : ℕ) where
  prob : Fin (b ^ k) → ℝ
  nonneg : ∀ w, 0 ≤ prob w
  sum_eq_one : ∑ w : Fin (b ^ k), prob w = 1

/-- Lift an exact rational probability vector on `Fin (b ^ k)` into `WordDist b k`. -/
def WordDist.ofRat {b k : ℕ} (q : Fin (b ^ k) → ℚ) (hnn : ∀ w, 0 ≤ q w)
    (hsum : ∑ w : Fin (b ^ k), q w = 1) : WordDist b k where
  prob w := (q w : ℝ)
  nonneg w := by exact_mod_cast hnn w
  sum_eq_one := by
    have h : ((∑ w : Fin (b ^ k), q w : ℚ) : ℝ) = (1 : ℝ) := by exact_mod_cast hsum
    simpa [Rat.cast_sum] using h

/-- Expectation of a word observable `f : Fin (b ^ k) → ℝ` under `p : WordDist b k`. -/
def WordDist.expect {b k : ℕ} (p : WordDist b k) (f : Fin (b ^ k) → ℝ) : ℝ :=
  ∑ w : Fin (b ^ k), p.prob w * f w

/-- Length-`k` prefix `w₀ ⋯ w_{k-1}` of a length-`(k + 1)` base-`b` word `w` (`w / b`). -/
def wordPrefix {b k : ℕ} (hb : 0 < b) (w : Fin (b ^ (k + 1))) : Fin (b ^ k) :=
  ⟨w.val / b, (Nat.div_lt_iff_lt_mul hb).mpr (by rw [← pow_succ]; exact w.isLt)⟩

/-- Length-`k` suffix `w₁ ⋯ w_k` of a length-`(k + 1)` base-`b` word `w` (`w mod b^k`). -/
def wordSuffix {b k : ℕ} (hb : 0 < b) (w : Fin (b ^ (k + 1))) : Fin (b ^ k) :=
  ⟨w.val % b ^ k, Nat.mod_lt w.val (pow_pos hb k)⟩

/-- Stationarity (exact flow conservation) on `WordDist b (k + 1)`: for every length-`k` word `u`,
the total probability of words with prefix `u` equals the total probability of words with suffix
`u`. -/
def IsStationary {b k : ℕ} (hb : 0 < b) (p : WordDist b (k + 1)) : Prop :=
  ∀ u : Fin (b ^ k),
    ∑ w ∈ Finset.univ.filter (fun w => wordPrefix hb w = u), p.prob w =
      ∑ w ∈ Finset.univ.filter (fun w => wordSuffix hb w = u), p.prob w

/-- Appending a trailing digit `a` to a length-`k` word `u` gives `u · b + a < b ^ (k + 1)`. -/
def appendDigit {b k : ℕ} (u : Fin (b ^ k)) (a : Fin b) : Fin (b ^ (k + 1)) :=
  ⟨u.val * b + a.val, by
    calc
      u.val * b + a.val < u.val * b + b := Nat.add_lt_add_left a.isLt _
      _ = (u.val + 1) * b := (Nat.succ_mul u.val b).symm
      _ ≤ b ^ k * b := Nat.mul_le_mul_right b u.isLt
      _ = b ^ (k + 1) := by rw [← Nat.pow_succ]⟩

/-- Prepending a leading digit `a` to a length-`k` word `u` gives `a · b^k + u < b ^ (k + 1)`. -/
def prependDigit {b k : ℕ} (a : Fin b) (u : Fin (b ^ k)) : Fin (b ^ (k + 1)) :=
  ⟨a.val * b ^ k + u.val, by
    calc
      a.val * b ^ k + u.val < a.val * b ^ k + b ^ k := Nat.add_lt_add_left u.isLt _
      _ = (a.val + 1) * b ^ k := (Nat.succ_mul a.val (b ^ k)).symm
      _ ≤ b * b ^ k := Nat.mul_le_mul_right (b ^ k) a.isLt
      _ = b ^ (k + 1) := by rw [← Nat.pow_succ']⟩

/-- Flow-conservation stationarity is equivalent to the explicit digit-marginal equation
`∑_a p(u a) = ∑_a p(a u)` for every length-`k` word `u`. -/
theorem isStationary_iff_marginals {b k : ℕ} (hb : 0 < b) (p : WordDist b (k + 1)) :
    IsStationary hb p ↔
      ∀ u : Fin (b ^ k),
        ∑ a : Fin b, p.prob (appendDigit u a) = ∑ a : Fin b, p.prob (prependDigit a u) := by
  have hpref : ∀ u : Fin (b ^ k),
      ∑ w ∈ Finset.univ.filter (fun w => wordPrefix hb w = u), p.prob w =
        ∑ a : Fin b, p.prob (appendDigit u a) := by
    intro u
    symm
    refine Finset.sum_bij (fun a _ => appendDigit u a) ?_ ?_ ?_ ?_
    · intro a _
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      ext
      simp only [wordPrefix, appendDigit]
      rw [mul_comm u.val b, Nat.mul_add_div hb, Nat.div_eq_of_lt a.isLt, add_zero]
    · intro a₁ _ a₂ _ h
      have hval : u.val * b + a₁.val = u.val * b + a₂.val := congrArg Fin.val h
      exact Fin.ext (by omega)
    · intro w hw
      have hwu : w.val / b = u.val := congrArg Fin.val (Finset.mem_filter.mp hw).2
      refine ⟨⟨w.val % b, Nat.mod_lt w.val hb⟩, Finset.mem_univ _, ?_⟩
      ext
      simp only [appendDigit, ← hwu]
      rw [mul_comm]
      exact Nat.div_add_mod w.val b
    · intro _ _
      rfl
  have hsuff : ∀ u : Fin (b ^ k),
      ∑ w ∈ Finset.univ.filter (fun w => wordSuffix hb w = u), p.prob w =
        ∑ a : Fin b, p.prob (prependDigit a u) := by
    intro u
    symm
    have hbk : 0 < b ^ k := pow_pos hb k
    refine Finset.sum_bij (fun a _ => prependDigit a u) ?_ ?_ ?_ ?_
    · intro a _
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      ext
      simp only [wordSuffix, prependDigit]
      rw [Nat.mul_add_mod_of_lt u.isLt]
    · intro a₁ _ a₂ _ h
      have hval : a₁.val * b ^ k + u.val = a₂.val * b ^ k + u.val := congrArg Fin.val h
      have hmul : a₁.val * b ^ k = a₂.val * b ^ k := by omega
      exact Fin.ext (Nat.eq_of_mul_eq_mul_right hbk hmul)
    · intro w hw
      have hwu : w.val % b ^ k = u.val := congrArg Fin.val (Finset.mem_filter.mp hw).2
      have hdiv : w.val / b ^ k < b := by
        rw [Nat.div_lt_iff_lt_mul hbk, ← pow_succ']
        exact w.isLt
      refine ⟨⟨w.val / b ^ k, hdiv⟩, Finset.mem_univ _, ?_⟩
      ext
      simp only [prependDigit, ← hwu]
      rw [mul_comm]
      exact Nat.div_add_mod w.val (b ^ k)
    · intro _ _
      rfl
  constructor <;> intro h u
  · rw [← hpref u, ← hsuff u]; exact h u
  · rw [hpref u, hsuff u]; exact h u

/-- Under any stationary distribution `p`, every coboundary `Φ(suffix w) - Φ(prefix w)` has zero
expectation. -/
theorem IsStationary.sum_potential_diff_eq_zero {b k : ℕ} (hb : 0 < b)
    {p : WordDist b (k + 1)} (hp : IsStationary hb p) (Φ : Fin (b ^ k) → ℝ) :
    ∑ w : Fin (b ^ (k + 1)), p.prob w * (Φ (wordSuffix hb w) - Φ (wordPrefix hb w)) = 0 := by
  have hsplit : ∀ f : Fin (b ^ (k + 1)) → Fin (b ^ k),
      ∑ w : Fin (b ^ (k + 1)), p.prob w * Φ (f w) =
        ∑ u : Fin (b ^ k), (∑ w ∈ Finset.univ.filter (fun w => f w = u), p.prob w) * Φ u := by
    intro f
    rw [← Finset.sum_fiberwise_of_maps_to (t := Finset.univ) (g := f) (fun _ _ => Finset.mem_univ _)]
    refine Finset.sum_congr rfl fun u _ => ?_
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun w hw => ?_
    rw [(Finset.mem_filter.mp hw).2]
  simp_rw [mul_sub, Finset.sum_sub_distrib, hsplit (wordSuffix hb), hsplit (wordPrefix hb)]
  rw [sub_eq_zero]
  refine Finset.sum_congr rfl fun u _ => by rw [hp u]

/-- **LP Farkas Lower-Bound Soundness (real form):** if nonnegative multipliers `μ` and a potential
`Φ` satisfy the pointwise dual inequality
`c + ∑_i μ_i (g_i(w) - rhs_i) + (Φ(suffix w) - Φ(prefix w)) ≤ obj(w)` for all `w`,
then every stationary distribution obeying `E_p[g_i] ≥ rhs_i` satisfies `E_p[obj] ≥ c`. -/
theorem farkas_lower_bound {b k m : ℕ} (hb : 0 < b)
    {p : WordDist b (k + 1)} (hp : IsStationary hb p)
    (obj : Fin (b ^ (k + 1)) → ℝ) (g : Fin m → Fin (b ^ (k + 1)) → ℝ) (rhs : Fin m → ℝ)
    (hcons : ∀ i : Fin m, rhs i ≤ p.expect (g i))
    (c : ℝ) (μ : Fin m → ℝ) (hμ : ∀ i : Fin m, 0 ≤ μ i) (Φ : Fin (b ^ k) → ℝ)
    (hdual : ∀ w : Fin (b ^ (k + 1)),
      c + (∑ i : Fin m, μ i * (g i w - rhs i)) + (Φ (wordSuffix hb w) - Φ (wordPrefix hb w)) ≤
        obj w) :
    c ≤ p.expect obj := by
  have hsum_le :
      ∑ w : Fin (b ^ (k + 1)),
        p.prob w *
          (c + (∑ i : Fin m, μ i * (g i w - rhs i)) +
            (Φ (wordSuffix hb w) - Φ (wordPrefix hb w))) ≤
      p.expect obj := by
    unfold WordDist.expect
    exact Finset.sum_le_sum fun w _ => mul_le_mul_of_nonneg_left (hdual w) (p.nonneg w)
  have h1 : ∑ w : Fin (b ^ (k + 1)), p.prob w * c = c := by
    rw [← Finset.sum_mul, p.sum_eq_one, one_mul]
  have h2 :
      ∑ w : Fin (b ^ (k + 1)), p.prob w * (∑ i : Fin m, μ i * (g i w - rhs i)) =
        ∑ i : Fin m, μ i * (p.expect (g i) - rhs i) := by
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => ?_
    have : ∀ w : Fin (b ^ (k + 1)),
        p.prob w * (μ i * (g i w - rhs i)) = μ i * (p.prob w * g i w - p.prob w * rhs i) := by
      intro w; ring
    simp_rw [this, ← Finset.mul_sum, Finset.sum_sub_distrib, ← Finset.sum_mul, p.sum_eq_one,
      one_mul]
    rfl
  have h3 := hp.sum_potential_diff_eq_zero hb Φ
  have hnn : 0 ≤ ∑ i : Fin m, μ i * (p.expect (g i) - rhs i) :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hμ i) (sub_nonneg.mpr (hcons i))
  have hlhs :
      ∑ w : Fin (b ^ (k + 1)),
        p.prob w *
          (c + (∑ i : Fin m, μ i * (g i w - rhs i)) +
            (Φ (wordSuffix hb w) - Φ (wordPrefix hb w))) =
      c + ∑ i : Fin m, μ i * (p.expect (g i) - rhs i) := by
    simp_rw [mul_add, Finset.sum_add_distrib]
    rw [h1, h2, h3, add_zero]
  linarith

/-- **LP Farkas Infeasibility Soundness (real form):** if nonnegative multipliers `μ` and a
potential `Φ` satisfy `∑_i μ_i g_i(w) + (Φ(suffix w) - Φ(prefix w)) < ∑_i μ_i rhs_i` for every
`w`, then no stationary distribution satisfies `E_p[g_i] ≥ rhs_i` for all `i`. -/
theorem farkas_infeasible {b k m : ℕ} (hb : 0 < b)
    (g : Fin m → Fin (b ^ (k + 1)) → ℝ) (rhs : Fin m → ℝ)
    (μ : Fin m → ℝ) (hμ : ∀ i : Fin m, 0 ≤ μ i) (Φ : Fin (b ^ k) → ℝ)
    (hdual : ∀ w : Fin (b ^ (k + 1)),
      (∑ i : Fin m, μ i * g i w) + (Φ (wordSuffix hb w) - Φ (wordPrefix hb w)) <
        ∑ i : Fin m, μ i * rhs i) :
    ¬ ∃ p : WordDist b (k + 1), IsStationary hb p ∧ ∀ i : Fin m, rhs i ≤ p.expect (g i) := by
  rintro ⟨p, hp, hcons⟩
  have hpos_exists : ∃ w₀ : Fin (b ^ (k + 1)), 0 < p.prob w₀ := by
    by_contra hno
    push Not at hno
    have hzero : ∑ w : Fin (b ^ (k + 1)), p.prob w = 0 :=
      Finset.sum_eq_zero fun w _ => le_antisymm (hno w) (p.nonneg w)
    linarith [p.sum_eq_one]
  obtain ⟨w₀, hw₀⟩ := hpos_exists
  have hlt :
      ∑ w : Fin (b ^ (k + 1)),
        p.prob w * ((∑ i : Fin m, μ i * g i w) + (Φ (wordSuffix hb w) - Φ (wordPrefix hb w))) <
      ∑ w : Fin (b ^ (k + 1)), p.prob w * (∑ i : Fin m, μ i * rhs i) := by
    refine Finset.sum_lt_sum ?_ ⟨w₀, Finset.mem_univ w₀, ?_⟩
    · intro w _
      exact mul_le_mul_of_nonneg_left (hdual w).le (p.nonneg w)
    · exact mul_lt_mul_of_pos_left (hdual w₀) hw₀
  have hlhs :
      ∑ w : Fin (b ^ (k + 1)),
        p.prob w * ((∑ i : Fin m, μ i * g i w) + (Φ (wordSuffix hb w) - Φ (wordPrefix hb w))) =
      ∑ i : Fin m, μ i * p.expect (g i) := by
    simp_rw [mul_add, Finset.sum_add_distrib]
    rw [hp.sum_potential_diff_eq_zero hb Φ, add_zero]
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => ?_
    have : ∀ w : Fin (b ^ (k + 1)), p.prob w * (μ i * g i w) = μ i * (p.prob w * g i w) := by
      intro w; ring
    simp_rw [this, ← Finset.mul_sum]
    rfl
  have hrhs :
      ∑ w : Fin (b ^ (k + 1)), p.prob w * (∑ i : Fin m, μ i * rhs i) =
        ∑ i : Fin m, μ i * rhs i := by
    rw [← Finset.sum_mul, p.sum_eq_one, one_mul]
  have hge : ∑ i : Fin m, μ i * rhs i ≤ ∑ i : Fin m, μ i * p.expect (g i) :=
    Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hcons i) (hμ i)
  linarith

/-- **Exact Rational LP Farkas Lower-Bound Soundness:** a pointwise rational dual certificate
`(c, μ, Φ)` checked over `ℚ` certifies the real lower bound `(c : ℝ) ≤ E_p[obj]` for EVERY real
stationary distribution `p : WordDist b (k + 1)`. -/
theorem farkas_lower_bound_rat {b k m : ℕ} (hb : 0 < b)
    {p : WordDist b (k + 1)} (hp : IsStationary hb p)
    (obj : Fin (b ^ (k + 1)) → ℚ) (g : Fin m → Fin (b ^ (k + 1)) → ℚ) (rhs : Fin m → ℚ)
    (hcons : ∀ i : Fin m, (rhs i : ℝ) ≤ p.expect (fun w => (g i w : ℝ)))
    (c : ℚ) (μ : Fin m → ℚ) (hμ : ∀ i : Fin m, 0 ≤ μ i) (Φ : Fin (b ^ k) → ℚ)
    (hdual : ∀ w : Fin (b ^ (k + 1)),
      c + (∑ i : Fin m, μ i * (g i w - rhs i)) + (Φ (wordSuffix hb w) - Φ (wordPrefix hb w)) ≤
        obj w) :
    (c : ℝ) ≤ p.expect (fun w => (obj w : ℝ)) := by
  refine farkas_lower_bound hb hp (fun w => (obj w : ℝ)) (fun i w => (g i w : ℝ))
    (fun i => (rhs i : ℝ)) hcons (c : ℝ) (fun i => (μ i : ℝ))
    (fun i => by exact_mod_cast hμ i) (fun u => (Φ u : ℝ)) (fun w => ?_)
  have hcast :
      ((c + (∑ i : Fin m, μ i * (g i w - rhs i)) +
        (Φ (wordSuffix hb w) - Φ (wordPrefix hb w)) : ℚ) : ℝ) ≤ (obj w : ℝ) := by
    exact_mod_cast hdual w
  simpa [Rat.cast_add, Rat.cast_sub, Rat.cast_mul, Rat.cast_sum] using hcast

/-- **Exact Rational LP Farkas Infeasibility Soundness:** a pointwise strict rational certificate
`(μ, Φ)` over `ℚ` rules out every real stationary distribution `p : WordDist b (k + 1)`. -/
theorem farkas_infeasible_rat {b k m : ℕ} (hb : 0 < b)
    (g : Fin m → Fin (b ^ (k + 1)) → ℚ) (rhs : Fin m → ℚ)
    (μ : Fin m → ℚ) (hμ : ∀ i : Fin m, 0 ≤ μ i) (Φ : Fin (b ^ k) → ℚ)
    (hdual : ∀ w : Fin (b ^ (k + 1)),
      (∑ i : Fin m, μ i * g i w) + (Φ (wordSuffix hb w) - Φ (wordPrefix hb w)) <
        ∑ i : Fin m, μ i * rhs i) :
    ¬ ∃ p : WordDist b (k + 1), IsStationary hb p ∧
        ∀ i : Fin m, (rhs i : ℝ) ≤ p.expect (fun w => (g i w : ℝ)) := by
  refine farkas_infeasible hb (fun i w => (g i w : ℝ)) (fun i => (rhs i : ℝ))
    (fun i => (μ i : ℝ)) (fun i => by exact_mod_cast hμ i) (fun u => (Φ u : ℝ)) (fun w => ?_)
  have hcast :
      (((∑ i : Fin m, μ i * g i w) + (Φ (wordSuffix hb w) - Φ (wordPrefix hb w)) : ℚ) : ℝ) <
        ((∑ i : Fin m, μ i * rhs i : ℚ) : ℝ) := by
    exact_mod_cast hdual w
  simpa [Rat.cast_add, Rat.cast_sub, Rat.cast_mul, Rat.cast_sum] using hcast

/-! ### Real-Orbit Finite-Prefix Telescoping Engine -/

/-- The length-`L` base-`b` word read at shift `n` packaged as an element of `Fin (b ^ L)`. -/
noncomputable def wordAtFin (b L : ℕ) (hb : 1 ≤ b) (x : ℝ) (n : ℕ) : Fin (b ^ L) :=
  ⟨wordAt b L x n, wordAt_lt hb L x n⟩

/-- One base-`b` shift step: `shift b x (n + 1) = Int.fract (b * shift b x n)`. -/
theorem shift_succ_eq_fract_mul (b : ℕ) (x : ℝ) (n : ℕ) :
    shift b x (n + 1) = Int.fract ((b : ℝ) * shift b x n) := by
  unfold shift
  rw [pow_succ', mul_assoc]
  set y : ℝ := (b : ℝ) ^ n * x
  have hsum : y = (⌊y⌋ : ℝ) + Int.fract y := by
    rw [add_comm]
    exact (Int.fract_add_floor y).symm
  have hy : (b : ℝ) * y = (b : ℝ) * (⌊y⌋ : ℝ) + (b : ℝ) * Int.fract y := by
    conv_lhs => rw [hsum]
    exact mul_add _ _ _
  rw [hy]
  have hint : (b : ℝ) * (⌊y⌋ : ℝ) = (((b : ℤ) * ⌊y⌋ : ℤ) : ℝ) := by norm_cast
  rw [hint, Int.fract_intCast_add]

/-- The prefix of `wordAt b (k + 1) x n` is `wordAt b k x n`. -/
theorem wordPrefix_wordAtFin {b k : ℕ} (hb : 1 ≤ b) (x : ℝ) (n : ℕ) :
    wordPrefix (by omega : 0 < b) (wordAtFin b (k + 1) hb x n) = wordAtFin b k hb x n := by
  ext
  simp only [wordPrefix, wordAtFin, wordAt]
  have hb0 : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  rw [← Nat.floor_div_natCast]
  congr 1
  rw [pow_succ]
  field_simp [hb0.ne']

/-- The suffix of `wordAt b (k + 1) x n` is `wordAt b k x (n + 1)`. -/
theorem wordSuffix_wordAtFin {b k : ℕ} (hb : 1 ≤ b) (x : ℝ) (n : ℕ) :
    wordSuffix (by omega : 0 < b) (wordAtFin b (k + 1) hb x n) = wordAtFin b k hb x (n + 1) := by
  ext
  simp only [wordSuffix, wordAtFin, wordAt]
  have ht0 : 0 ≤ (b : ℝ) * shift b x n :=
    mul_nonneg (by exact_mod_cast (show 0 ≤ b by omega)) (Int.fract_nonneg _)
  have hdecomp : (b : ℝ) * shift b x n =
      (⌊(b : ℝ) * shift b x n⌋₊ : ℝ) + shift b x (n + 1) := by
    rw [shift_succ_eq_fract_mul]
    have hfloor : (⌊(b : ℝ) * shift b x n⌋₊ : ℝ) =
        (⌊(b : ℝ) * shift b x n⌋ : ℝ) := by
      exact_mod_cast Int.natCast_floor_eq_floor ht0
    rw [hfloor]
    have hfr := (Int.fract_add_floor ((b : ℝ) * shift b x n)).symm
    rw [add_comm] at hfr
    exact hfr
  have hnn : 0 ≤ (b : ℝ) ^ k * shift b x (n + 1) :=
    mul_nonneg (pow_nonneg (by exact_mod_cast (show 0 ≤ b by omega)) _) (Int.fract_nonneg _)
  have hmul : (b : ℝ) ^ (k + 1) * shift b x n =
      (b : ℝ) ^ k * shift b x (n + 1) +
        ((b ^ k * Nat.floor ((b : ℝ) * shift b x n) : ℕ) : ℝ) := by
    rw [pow_succ, mul_assoc]
    conv_lhs => arg 2; rw [hdecomp]
    rw [mul_add, add_comm]
    push_cast
    ring
  rw [hmul, Nat.floor_add_natCast hnn]
  have hlt : ⌊(b : ℝ) ^ k * shift b x (n + 1)⌋₊ < b ^ k := wordAt_lt hb k x (n + 1)
  rw [Nat.add_comm, Nat.mul_comm, Nat.mul_add_mod_of_lt hlt]

/-- Weighted sum of `wordFreq` equals the empirical average along `wordAtFin`. -/
theorem sum_wordFreq_mul_eq_avg {b L : ℕ} (hb : 1 ≤ b) (x : ℝ) (N : ℕ) (f : Fin (b ^ L) → ℝ) :
    ∑ w : Fin (b ^ L), wordFreq b L x w.val N * f w =
      (∑ n ∈ Finset.range N, f (wordAtFin b L hb x n)) / (N : ℝ) := by
  have hfiber :
      ∑ n ∈ Finset.range N, f (wordAtFin b L hb x n) =
        ∑ w : Fin (b ^ L), (wordCount b L x w.val N : ℝ) * f w := by
    rw [← Finset.sum_fiberwise_of_maps_to (t := Finset.univ)
      (g := fun n => wordAtFin b L hb x n) (fun _ _ => Finset.mem_univ _)]
    refine Finset.sum_congr rfl fun w _ => ?_
    have hcongr :
        ∑ n ∈ (Finset.range N).filter (fun n => wordAtFin b L hb x n = w),
          f (wordAtFin b L hb x n) =
        ∑ _n ∈ (Finset.range N).filter (fun n => wordAtFin b L hb x n = w), f w :=
      Finset.sum_congr rfl fun n hn => by rw [(Finset.mem_filter.mp hn).2]
    rw [hcongr, Finset.sum_const, nsmul_eq_mul]
    congr 1
  rw [hfiber, Finset.sum_div]
  refine Finset.sum_congr rfl fun w _ => ?_
  unfold wordFreq
  ring

/-- **Universal Finite-Prefix Orbit Telescoping Lemma:**
any pointwise coboundary inequality `g w + (Φ(suffix w) - Φ(prefix w)) ≤ f w` on `Fin (b ^ (k+1))`
with bounded potential `M_lo ≤ Φ u ≤ M_hi` lifts directly to an exact finite-sample `wordFreq`
inequality with boundary error `(M_hi - M_lo) / N`. -/
theorem orbit_telescoping_wordFreq_bound {b k : ℕ} (hb : 1 ≤ b) (x : ℝ) {N : ℕ} (hN : 0 < N)
    (f g : Fin (b ^ (k + 1)) → ℝ) (Φ : Fin (b ^ k) → ℝ) (M_lo M_hi : ℝ)
    (hΦ : ∀ u : Fin (b ^ k), M_lo ≤ Φ u ∧ Φ u ≤ M_hi)
    (hpt : ∀ w : Fin (b ^ (k + 1)),
      g w + (Φ (wordSuffix (by omega : 0 < b) w) - Φ (wordPrefix (by omega : 0 < b) w)) ≤ f w) :
    (∑ w : Fin (b ^ (k + 1)), wordFreq b (k + 1) x w.val N * g w) - (M_hi - M_lo) / (N : ℝ) ≤
      ∑ w : Fin (b ^ (k + 1)), wordFreq b (k + 1) x w.val N * f w := by
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  rw [sum_wordFreq_mul_eq_avg hb x N g, sum_wordFreq_mul_eq_avg hb x N f, ← sub_div]
  refine div_le_div_of_nonneg_right ?_ hNr.le
  have hsum :
      ∑ n ∈ Finset.range N,
        (g (wordAtFin b (k + 1) hb x n) +
          (Φ (wordAtFin b k hb x (n + 1)) - Φ (wordAtFin b k hb x n))) ≤
      ∑ n ∈ Finset.range N, f (wordAtFin b (k + 1) hb x n) := by
    refine Finset.sum_le_sum fun n _ => ?_
    have h := hpt (wordAtFin b (k + 1) hb x n)
    rwa [wordSuffix_wordAtFin hb x n, wordPrefix_wordAtFin hb x n] at h
  rw [Finset.sum_add_distrib, Finset.sum_range_sub (fun n => Φ (wordAtFin b k hb x n)) N] at hsum
  have hlo := (hΦ (wordAtFin b k hb x N)).1
  have hhi := (hΦ (wordAtFin b k hb x 0)).2
  linarith

end StationaryFarkas

/-! ## Section 2: Compactness & Finite-Intersection Principle (Theorem A1.2) -/

section CompactnessPrinciple

/-- **Theorem A1.2(1) (Compactness & Finite-Intersection Reduction):**
for a compact model space `K` and any family `{C_i}` of closed constraint sets, the joint
intersection `K ∩ ⋂ i, C i` is empty if and only if some finite subcollection `F` already has
empty intersection `K ∩ ⋂ i ∈ F, C i = ∅`. -/
theorem compact_finite_intersection_empty_iff {X ι : Type*} [TopologicalSpace X]
    {K : Set X} (hK : IsCompact K) (C : ι → Set X) (hC : ∀ i, IsClosed (C i)) :
    (K ∩ ⋂ i, C i = ∅) ↔ ∃ F : Finset ι, K ∩ ⋂ i ∈ F, C i = ∅ := by
  simp_rw [← Set.disjoint_iff_inter_eq_empty]
  constructor
  · exact fun h => hK.elim_finite_subfamily_closed C hC h
  · rintro ⟨F, hF⟩
    exact hF.mono_right fun x hx => by
      simp only [Set.mem_iInter] at hx
      simp only [Set.mem_iInter₂]
      intro i _
      exact hx i

/-- **Common-Model Compactness Principle (contrapositive of Theorem A1.2(1)):**
if every finite subfamily of closed constraints admits a common model in the compact space `K`,
then all constraints simultaneously admit a global common model in `K`. -/
theorem compact_common_model_of_finite_subfamilies {X ι : Type*} [TopologicalSpace X]
    {K : Set X} (hK : IsCompact K) (C : ι → Set X) (hC : ∀ i, IsClosed (C i))
    (hfin : ∀ F : Finset ι, (K ∩ ⋂ i ∈ F, C i).Nonempty) :
    (K ∩ ⋂ i, C i).Nonempty := by
  by_contra hno
  rw [Set.not_nonempty_iff_eq_empty] at hno
  obtain ⟨F, hF⟩ := (compact_finite_intersection_empty_iff hK C hC).mp hno
  exact (Set.not_nonempty_iff_eq_empty.mpr hF) (hfin F)

/-- **Closed Bad-Set Exclusion Principle (Theorem A1.2(1) with explicit bad set `B`):**
a closed bad set `B` is disjoint from `K ∩ ⋂ i, C i` if and only if it is already disjoint from
`K ∩ ⋂ i ∈ F, C i` for some finite subcollection `F`. -/
theorem compact_badSet_exclusion_iff {X ι : Type*} [TopologicalSpace X]
    {K B : Set X} (hK : IsCompact K) (hB : IsClosed B)
    (C : ι → Set X) (hC : ∀ i, IsClosed (C i)) :
    (K ∩ B ∩ ⋂ i, C i = ∅) ↔ ∃ F : Finset ι, K ∩ B ∩ ⋂ i ∈ F, C i = ∅ :=
  compact_finite_intersection_empty_iff (hK.inter_right hB) C hC

/-- **Theorem A1.2(2) (Quantitative Positive Gap Principle):**
if `g : X → ℝ` is continuous and nonnegative on the compact space `K`, and its zero locus
`B_g = {x | g x = 0}` is disjoint from `K ∩ ⋂ i, C i`, then there exist a finite subcollection
`F : Finset ι` and a strictly positive constant `δ > 0` such that `g x ≥ δ` on all of
`K ∩ ⋂ i ∈ F, C i`. -/
theorem compact_quantitative_gap {X ι : Type*} [TopologicalSpace X]
    {K : Set X} (hK : IsCompact K) (C : ι → Set X) (hC : ∀ i, IsClosed (C i))
    {g : X → ℝ} (hg : Continuous g) (hgnn : ∀ x ∈ K, 0 ≤ g x)
    (hdisj : K ∩ {x | g x = 0} ∩ ⋂ i, C i = ∅) :
    ∃ (F : Finset ι) (δ : ℝ), 0 < δ ∧ ∀ x ∈ K ∩ ⋂ i ∈ F, C i, δ ≤ g x := by
  have hBg : IsClosed {x | g x = 0} := isClosed_eq hg continuous_const
  obtain ⟨F, hF⟩ := (compact_badSet_exclusion_iff hK hBg C hC).mp hdisj
  set KF : Set X := K ∩ ⋂ i ∈ F, C i
  have hKF_closed : IsClosed (⋂ i ∈ F, C i) :=
    isClosed_biInter fun i _ => hC i
  have hKF_compact : IsCompact KF := hK.inter_right hKF_closed
  by_cases hne : KF.Nonempty
  · obtain ⟨x₀, hx₀, hmin⟩ := hKF_compact.exists_isMinOn hne hg.continuousOn
    have hx₀_ne : g x₀ ≠ 0 := by
      intro hz
      have hmem : x₀ ∈ K ∩ {x | g x = 0} ∩ ⋂ i ∈ F, C i := ⟨⟨hx₀.1, hz⟩, hx₀.2⟩
      rw [hF] at hmem
      exact hmem
    have hpos : 0 < g x₀ := lt_of_le_of_ne (hgnn x₀ hx₀.1) (Ne.symm hx₀_ne)
    exact ⟨F, g x₀, hpos, fun x hx => hmin hx⟩
  · refine ⟨F, 1, zero_lt_one, fun x hx => ?_⟩
    exact absurd ⟨x, hx⟩ hne

/-- The shift-consistent word polytope `𝒫_b(k + 1)` inside `Fin (b ^ (k + 1)) → ℝ`. -/
def StationaryPolytope (b k : ℕ) (hb : 0 < b) : Set (Fin (b ^ (k + 1)) → ℝ) :=
  {p | (∀ w, 0 ≤ p w) ∧ (∑ w : Fin (b ^ (k + 1)), p w = 1) ∧
    ∀ u : Fin (b ^ k),
      ∑ w ∈ Finset.univ.filter (fun w => wordPrefix hb w = u), p w =
        ∑ w ∈ Finset.univ.filter (fun w => wordSuffix hb w = u), p w}

/-- The shift-consistent word polytope `𝒫_b(k + 1)` is compact in the product topology. -/
theorem isCompact_stationaryPolytope (b k : ℕ) (hb : 0 < b) :
    IsCompact (StationaryPolytope b k hb) := by
  have hbox : IsCompact (Set.pi Set.univ fun _ : Fin (b ^ (k + 1)) => Set.Icc (0 : ℝ) 1) :=
    isCompact_univ_pi fun _ => isCompact_Icc
  have hclosed : IsClosed (StationaryPolytope b k hb) := by
    have hEq : StationaryPolytope b k hb =
        {p : Fin (b ^ (k + 1)) → ℝ | ∀ w, 0 ≤ p w} ∩
        {p | ∑ w : Fin (b ^ (k + 1)), p w = 1} ∩
        {p | ∀ u : Fin (b ^ k),
          ∑ w ∈ Finset.univ.filter (fun w => wordPrefix hb w = u), p w =
            ∑ w ∈ Finset.univ.filter (fun w => wordSuffix hb w = u), p w} := by
      ext p
      simp only [StationaryPolytope, Set.mem_inter_iff, Set.mem_ofPred_eq]
      exact ⟨fun h => ⟨⟨h.1, h.2.1⟩, h.2.2⟩, fun h => ⟨h.1.1, h.1.2, h.2⟩⟩
    rw [hEq]
    refine IsClosed.inter (IsClosed.inter ?_ ?_) ?_
    · rw [show {p : Fin (b ^ (k + 1)) → ℝ | ∀ w, 0 ≤ p w} =
          ⋂ w : Fin (b ^ (k + 1)), {p | 0 ≤ p w} by ext p; simp]
      exact isClosed_iInter fun w => isClosed_le continuous_const (continuous_apply w)
    · exact isClosed_eq (continuous_finsetSum _ fun w _ => continuous_apply w) continuous_const
    · rw [show {p : Fin (b ^ (k + 1)) → ℝ | ∀ u : Fin (b ^ k),
            ∑ w ∈ Finset.univ.filter (fun w => wordPrefix hb w = u), p w =
              ∑ w ∈ Finset.univ.filter (fun w => wordSuffix hb w = u), p w} =
          ⋂ u : Fin (b ^ k), {p |
            ∑ w ∈ Finset.univ.filter (fun w => wordPrefix hb w = u), p w =
              ∑ w ∈ Finset.univ.filter (fun w => wordSuffix hb w = u), p w} by ext p; simp]
      exact isClosed_iInter fun u =>
        isClosed_eq
          (continuous_finsetSum (Finset.univ.filter fun w => wordPrefix hb w = u)
            fun w _ => continuous_apply w)
          (continuous_finsetSum (Finset.univ.filter fun w => wordSuffix hb w = u)
            fun w _ => continuous_apply w)
  refine hbox.of_isClosed_subset hclosed ?_
  · intro p hp w _
    refine ⟨hp.1 w, ?_⟩
    have hle : p w ≤ ∑ v : Fin (b ^ (k + 1)), p v :=
      Finset.single_le_sum (fun v _ => hp.1 v) (Finset.mem_univ w)
    linarith [hp.2.1]

end CompactnessPrinciple

/-! ## Section 3: Asymptotic Helper Lemmas & Non-Dyadic Sparse Countermodel Engine -/

section HelpersAndSparseSeries

/-- Every binary word frequency lies in `[0, 1]`. -/
private lemma wordFreq_bounded_above (b L : ℕ) (x : ℝ) (v : ℕ) :
    IsBoundedUnder (· ≤ ·) atTop (wordFreq b L x v) :=
  isBoundedUnder_of_eventually_le (.of_forall fun N => (wordFreq_bounds b L x v N).2)

private lemma wordFreq_cobounded_ge (b L : ℕ) (x : ℝ) (v : ℕ) :
    IsCoboundedUnder (· ≥ ·) atTop (wordFreq b L x v) :=
  isCoboundedUnder_ge_of_le _ fun N => (wordFreq_bounds b L x v N).2

private lemma wordFreq_bounded_below (b L : ℕ) (x : ℝ) (v : ℕ) :
    IsBoundedUnder (· ≥ ·) atTop (wordFreq b L x v) :=
  isBoundedUnder_of_eventually_ge (.of_forall fun N => (wordFreq_bounds b L x v N).1)

private lemma freq_bounded_above (u : ℕ → ℝ) (a c : ℝ) :
    IsBoundedUnder (· ≤ ·) atTop (frequency u a c) :=
  isBoundedUnder_of_eventually_le (.of_forall fun N => (frequency_bounds u a c N).2)

private lemma freq_bounded_below (u : ℕ → ℝ) (a c : ℝ) :
    IsBoundedUnder (· ≥ ·) atTop (frequency u a c) :=
  isBoundedUnder_of_eventually_ge (.of_forall fun N => (frequency_bounds u a c N).1)

private lemma freq_cobounded_ge (u : ℕ → ℝ) (a c : ℝ) :
    IsCoboundedUnder (· ≥ ·) atTop (frequency u a c) :=
  isCoboundedUnder_ge_of_le _ fun N => (frequency_bounds u a c N).2

/-- Explicit non-dyadic sparse series `∑_{k ≥ 0} 2^{-(k + 2)^2}` whose binary orbit concentrates
at `0` with `O(√N)` excursions (used to construct explicit separate countermodels in `ℝ` for
Theorems A5.1, A5.2, and A5.3). -/
noncomputable def sparseSquareSeries : ℝ :=
  ∑' k : ℕ, (1 / 2 : ℝ) ^ ((k + 2) ^ 2)

private lemma summable_sparseSquare :
    Summable fun k : ℕ => (1 / 2 : ℝ) ^ ((k + 2) ^ 2) := by
  refine Summable.of_nonneg_of_le (fun k => by positivity) (fun k => ?_)
    (summable_geometric_of_lt_one (by norm_num) (by norm_num : (1 / 2 : ℝ) < 1))
  have hle : k ≤ (k + 2) ^ 2 := by nlinarith
  exact pow_le_pow_of_le_one (by norm_num) (by norm_num) hle

private lemma sparseSquare_next_index (n : ℕ) :
    ∃ k : ℕ, n < (k + 2) ^ 2 ∧ ∀ j < k, (j + 2) ^ 2 ≤ n := by
  have hex : ∃ k : ℕ, n < (k + 2) ^ 2 := ⟨n, by nlinarith⟩
  classical
  refine ⟨Nat.find hex, Nat.find_spec hex, fun j hj => ?_⟩
  exact Nat.le_of_not_lt (Nat.find_min hex hj)

private lemma sq_add_two_mul_le (m k : ℕ) :
    (k + 2) ^ 2 + 2 * m ≤ (m + k + 2) ^ 2 := by
  have hm : m ≤ m * (k + 2) := Nat.le_mul_of_pos_right m (by omega)
  have h2m : 2 * m ≤ 2 * (m * (k + 2)) := Nat.mul_le_mul_left 2 hm
  have hsq : (m + k + 2) ^ 2 = (k + 2) ^ 2 + 2 * (m * (k + 2)) + m ^ 2 := by ring
  rw [hsq]
  exact le_trans (Nat.add_le_add_left h2m _) (Nat.le_add_right _ _)

/-- Exact tail formula for `shift 2 sparseSquareSeries n`: for every `n`, `shift 2 y n` equals the
strictly positive tail `T_n ∈ (0, 2/3]`, bounded by `(4/3) * 2^{-((k+2)^2 - n)}`. -/
theorem shift_sparseSquareSeries_bounds (n : ℕ) :
    ∃ k : ℕ, n < (k + 2) ^ 2 ∧ (∀ j < k, (j + 2) ^ 2 ≤ n) ∧
      0 < shift 2 sparseSquareSeries n ∧
      shift 2 sparseSquareSeries n ≤ (4 / 3 : ℝ) * (1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n) := by
  obtain ⟨k, hk_gt, hk_min⟩ := sparseSquare_next_index n
  refine ⟨k, hk_gt, hk_min, ?_⟩
  have hsplit := (summable_sparseSquare.sum_add_tsum_nat_add k).symm
  have hhead_int : ∃ z : ℤ,
      ((2 : ℕ) : ℝ) ^ n * ∑ j ∈ Finset.range k, (1 / 2 : ℝ) ^ ((j + 2) ^ 2) = (z : ℝ) := by
    refine ⟨∑ j ∈ Finset.range k, (2 : ℤ) ^ (n - (j + 2) ^ 2), ?_⟩
    rw [Finset.mul_sum, Int.cast_sum]
    refine Finset.sum_congr rfl fun j hj => ?_
    have hle : (j + 2) ^ 2 ≤ n := hk_min j (Finset.mem_range.mp hj)
    have hmul : ((2 : ℕ) : ℝ) ^ n * (1 / 2 : ℝ) ^ ((j + 2) ^ 2) =
        ((2 : ℕ) : ℝ) ^ (n - (j + 2) ^ 2) := by
      have hsplit : n = n - (j + 2) ^ 2 + (j + 2) ^ 2 := (Nat.sub_add_cancel hle).symm
      rw [hsplit, pow_add, mul_assoc, ← mul_pow]
      have : ((2 : ℕ) : ℝ) * (1 / 2 : ℝ) = 1 := by norm_num
      rw [this, one_pow, mul_one]
      have hexp : n - (j + 2) ^ 2 + (j + 2) ^ 2 - (j + 2) ^ 2 = n - (j + 2) ^ 2 := by
        omega
      rw [hexp]
    have hcast : (((2 : ℤ) ^ (n - (j + 2) ^ 2) : ℤ) : ℝ) =
        ((2 : ℕ) : ℝ) ^ (n - (j + 2) ^ 2) := by
      norm_cast
    rw [hmul, hcast]
  set T : ℝ := ∑' m : ℕ, (1 / 2 : ℝ) ^ ((m + k + 2) ^ 2 - n) with hT_def
  have htail_eq :
      ((2 : ℕ) : ℝ) ^ n * ∑' m : ℕ, (1 / 2 : ℝ) ^ ((m + k + 2) ^ 2) = T := by
    rw [← tsum_mul_left]
    refine tsum_congr fun m => ?_
    have hle : n ≤ (m + k + 2) ^ 2 := by
      have : (k + 2) ^ 2 ≤ (m + k + 2) ^ 2 := Nat.pow_le_pow_left (by omega) 2
      omega
    have hpow : (1 / 2 : ℝ) ^ ((m + k + 2) ^ 2) =
        (1 / 2 : ℝ) ^ n * (1 / 2 : ℝ) ^ ((m + k + 2) ^ 2 - n) := by
      rw [← pow_add, Nat.add_sub_cancel' hle]
    rw [hpow, ← mul_assoc, ← mul_pow]
    norm_num
  have hT_summable : Summable fun m : ℕ => (1 / 2 : ℝ) ^ ((m + k + 2) ^ 2 - n) := by
    refine Summable.of_nonneg_of_le (fun m => by positivity) (fun m => ?_)
      ((summable_geometric_of_lt_one (by norm_num) (by norm_num : (1 / 4 : ℝ) < 1)).mul_left
        ((1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n)))
    have hexp : (k + 2) ^ 2 - n + 2 * m ≤ (m + k + 2) ^ 2 - n := by
      have h1 : (k + 2) ^ 2 + 2 * m ≤ (m + k + 2) ^ 2 := sq_add_two_mul_le m k
      omega
    calc (1 / 2 : ℝ) ^ ((m + k + 2) ^ 2 - n)
        ≤ (1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n + 2 * m) :=
          pow_le_pow_of_le_one (by norm_num) (by norm_num) hexp
      _ = (1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n) * ((1 / 2 : ℝ) ^ 2) ^ m := by
          rw [pow_add, pow_mul]
      _ = (1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n) * (1 / 4 : ℝ) ^ m := by norm_num
  have hT_pos : 0 < T := by
    have h0 : (1 / 2 : ℝ) ^ ((0 + k + 2) ^ 2 - n) ≤ T :=
      hT_summable.le_tsum 0 (fun m _ => by positivity)
    exact lt_of_lt_of_le (by positivity) h0
  have hT_upper : T ≤ (4 / 3 : ℝ) * (1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n) := by
    have hle := hT_summable.tsum_le_tsum (fun m => by
      have hexp : (k + 2) ^ 2 - n + 2 * m ≤ (m + k + 2) ^ 2 - n := by
        have h1 : (k + 2) ^ 2 + 2 * m ≤ (m + k + 2) ^ 2 := sq_add_two_mul_le m k
        omega
      calc (1 / 2 : ℝ) ^ ((m + k + 2) ^ 2 - n)
          ≤ (1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n + 2 * m) :=
            pow_le_pow_of_le_one (by norm_num) (by norm_num) hexp
        _ = (1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n) * (1 / 4 : ℝ) ^ m := by
            rw [pow_add, pow_mul]; norm_num)
      ((summable_geometric_of_lt_one (by norm_num) (by norm_num : (1 / 4 : ℝ) < 1)).mul_left
        ((1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n)))
    rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)] at hle
    linarith
  have hT_lt_one : T < 1 := by
    have h1 : (1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n) ≤ 1 / 2 := by
      have : 1 ≤ (k + 2) ^ 2 - n := by omega
      calc (1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n) ≤ (1 / 2 : ℝ) ^ 1 :=
            pow_le_pow_of_le_one (by norm_num) (by norm_num) this
        _ = 1 / 2 := pow_one _
    linarith
  have hshift_eq : shift 2 sparseSquareSeries n = T := by
    unfold shift sparseSquareSeries
    obtain ⟨z, hz⟩ := hhead_int
    rw [hsplit, mul_add, hz, htail_eq, Int.fract_intCast_add]
    exact Int.fract_eq_self.mpr ⟨hT_pos.le, hT_lt_one⟩
  rw [hshift_eq]
  exact ⟨hT_pos, hT_upper⟩

/-- For `-sparseSquareSeries`, every binary shift equals `1 - shift 2 sparseSquareSeries n`. -/
theorem shift_neg_sparseSquareSeries (n : ℕ) :
    shift 2 (-sparseSquareSeries) n = 1 - shift 2 sparseSquareSeries n := by
  obtain ⟨_, _, _, hpos, _⟩ := shift_sparseSquareSeries_bounds n
  unfold shift at hpos ⊢
  rw [mul_neg, Int.fract_neg (ne_of_gt hpos)]

/-- For any threshold `M`, the frequency of shifts `n < N` where
`shift 2 sparseSquareSeries n ≥ (1 / 2) ^ M` tends to `0` as `N → ∞`. -/
theorem sparseSquareSeries_tail_tendsto_zero (M : ℕ) :
    Tendsto
      (fun N : ℕ =>
        (((Finset.range N).filter fun n =>
          (1 / 2 : ℝ) ^ M ≤ shift 2 sparseSquareSeries n).card : ℝ) / (N : ℝ))
      atTop (𝓝 0) := by
  have hcard : ∀ N : ℕ,
      ((Finset.range N).filter fun n =>
        (1 / 2 : ℝ) ^ M ≤ shift 2 sparseSquareSeries n).card ≤
      (M + 1) * (Nat.sqrt (N + M + 1) + 1) := by
    intro N
    set Q := Nat.sqrt (N + M + 1) + 1
    have hsub :
        (Finset.range N).filter (fun n => (1 / 2 : ℝ) ^ M ≤ shift 2 sparseSquareSeries n) ⊆
          (Finset.range Q).biUnion (fun k => Finset.Ico ((k + 2) ^ 2 - (M + 1)) ((k + 2) ^ 2)) := by
      intro n hn
      obtain ⟨hnN, hge⟩ := Finset.mem_filter.mp hn
      have hn_lt : n < N := Finset.mem_range.mp hnN
      obtain ⟨k, hk_gt, _, _, hup⟩ := shift_sparseSquareSeries_bounds n
      have hdiff : (k + 2) ^ 2 - n ≤ M + 1 := by
        by_contra hbig
        push Not at hbig
        have hpow : (1 / 2 : ℝ) ^ ((k + 2) ^ 2 - n) ≤ (1 / 2 : ℝ) ^ (M + 2) :=
          pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
        have hstep : (1 / 2 : ℝ) ^ (M + 2) = (1 / 4 : ℝ) * (1 / 2 : ℝ) ^ M := by
          rw [pow_add]; ring
        have hpos : (0 : ℝ) < (1 / 2 : ℝ) ^ M := by positivity
        linarith
      have hk_sq : k * k ≤ N + M + 1 := by
        have : k * k ≤ (k + 2) ^ 2 := by nlinarith
        omega
      have hk_lt : k < Q := by
        have hle : k ≤ Nat.sqrt (N + M + 1) := Nat.le_sqrt.mpr hk_sq
        omega
      refine Finset.mem_biUnion.mpr ⟨k, Finset.mem_range.mpr hk_lt, Finset.mem_Ico.mpr ⟨?_, hk_gt⟩⟩
      omega
    calc ((Finset.range N).filter fun n => (1 / 2 : ℝ) ^ M ≤ shift 2 sparseSquareSeries n).card
        ≤ ((Finset.range Q).biUnion
            (fun k => Finset.Ico ((k + 2) ^ 2 - (M + 1)) ((k + 2) ^ 2))).card :=
          Finset.card_le_card hsub
      _ ≤ ∑ k ∈ Finset.range Q, (Finset.Ico ((k + 2) ^ 2 - (M + 1)) ((k + 2) ^ 2)).card :=
          Finset.card_biUnion_le
      _ ≤ ∑ _k ∈ Finset.range Q, (M + 1) := by
          refine Finset.sum_le_sum fun k _ => ?_
          rw [Nat.card_Ico]
          omega
      _ = (M + 1) * Q := by rw [Finset.sum_const, Finset.card_range, smul_eq_mul, mul_comm]
  rw [Metric.tendsto_atTop]
  intro ε hε
  set c : ℝ := ε / (2 * ((M : ℝ) + 1))
  have hc : 0 < c := by positivity
  obtain ⟨K, hK⟩ := exists_nat_gt (max ((M : ℝ) + 1) (2 / c ^ 2 + 1 / c))
  refine ⟨max K 1, fun N hN => ?_⟩
  have hNpos : 0 < N := by omega
  have hNr : (0 : ℝ) < N := by exact_mod_cast hNpos
  have hNK : (K : ℝ) ≤ (N : ℝ) := by exact_mod_cast (le_trans (le_max_left K 1) hN)
  have hN_gt1 : (M : ℝ) + 1 < N := lt_of_le_of_lt (le_max_left _ _) (hK.trans_le hNK)
  have hN_gt2 : 2 / c ^ 2 + 1 / c < N := lt_of_le_of_lt (le_max_right _ _) (hK.trans_le hNK)
  have hsqrt_le : (Nat.sqrt (N + M + 1) : ℝ) ≤ c * N := by
    have hsq_nat : Nat.sqrt (N + M + 1) * Nat.sqrt (N + M + 1) ≤ N + M + 1 := Nat.sqrt_le _
    have hsq : (Nat.sqrt (N + M + 1) : ℝ) ^ 2 ≤ (N : ℝ) + M + 1 := by
      rw [sq]; exact_mod_cast hsq_nat
    have hc2 : 2 < c ^ 2 * N := by
      have h1 : 2 / c ^ 2 < N := by
        have : 0 < 1 / c := by positivity
        linarith
      exact (div_lt_iff₀ (by positivity : (0 : ℝ) < c ^ 2)).mp h1 |>.trans_eq (mul_comm _ _)
    have hquad : (N : ℝ) + M + 1 ≤ (c * N) ^ 2 := by
      have : (c * N) ^ 2 = (c ^ 2 * N) * N := by ring
      nlinarith
    exact le_of_sq_le_sq (hsq.trans hquad) (by positivity)
  have hone_le : (1 : ℝ) < c * N := by
    have h1 : 1 / c < N := by
      have : 0 < 2 / c ^ 2 := by positivity
      linarith
    exact (div_lt_iff₀ hc).mp h1 |>.trans_eq (mul_comm _ _)
  rw [Real.dist_eq, sub_zero, abs_of_nonneg (by positivity)]
  rw [div_lt_iff₀ hNr]
  have hc_cast : (((Finset.range N).filter fun n =>
      (1 / 2 : ℝ) ^ M ≤ shift 2 sparseSquareSeries n).card : ℝ) ≤
      ((M : ℝ) + 1) * ((Nat.sqrt (N + M + 1) : ℝ) + 1) := by
    exact_mod_cast hcard N
  have hmul_eq : ((M : ℝ) + 1) * (2 * (c * N)) = ε * N := by
    dsimp only [c]
    have hMpos : (0 : ℝ) < (M : ℝ) + 1 := by positivity
    field_simp [hMpos.ne']
  nlinarith

/-- Any sequence whose shift lies in `[0, 1/2^M)` with frequency tending to `1` (or in
`(1 - 1/2^M, 1)` with frequency tending to `1`) has `asymptoticDiscrepancy = 1`. -/
theorem asymptoticDiscrepancy_eq_one_of_sparseSquare :
    asymptoticDiscrepancy sparseSquareSeries = 1 ∧
      asymptoticDiscrepancy (-sparseSquareSeries) = 1 := by
  have hzero_tr : Tendsto (transitionFrequency sparseSquareSeries) atTop (𝓝 0) := by
    refine squeeze_zero (fun N => (frequency_bounds _ _ _ N).1) (fun N => ?_)
      (sparseSquareSeries_tail_tendsto_zero 2)
    unfold transitionFrequency frequency
    refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg N)
    exact_mod_cast Finset.card_le_card fun n hn => by
      obtain ⟨hnN, h1, _⟩ := Finset.mem_filter.mp hn
      exact Finset.mem_filter.mpr ⟨hnN, by norm_num; linarith⟩
  have hneg_tr : Tendsto (transitionFrequency (-sparseSquareSeries)) atTop (𝓝 0) := by
    refine squeeze_zero (fun N => (frequency_bounds _ _ _ N).1) (fun N => ?_)
      (sparseSquareSeries_tail_tendsto_zero 2)
    unfold transitionFrequency frequency
    refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg N)
    exact_mod_cast Finset.card_le_card fun n hn => by
      obtain ⟨hnN, _, h2⟩ := Finset.mem_filter.mp hn
      rw [shift_neg_sparseSquareSeries] at h2
      exact Finset.mem_filter.mpr ⟨hnN, by norm_num; linarith⟩
  have hD_one : ∀ z : ℝ, Tendsto (transitionFrequency z) atTop (𝓝 0) →
      asymptoticDiscrepancy z = 1 := by
    intro z hz
    have hle : asymptoticDiscrepancy z ≤ 1 := by
      unfold asymptoticDiscrepancy
      exact limsup_le_of_le (isCoboundedUnder_le_of_le _ fun N => (discrepancy_bounds z N).1)
        (.of_forall fun N => (discrepancy_bounds z N).2)
    have hge : ¬ asymptoticDiscrepancy z < 1 := by
      rw [discrepancy_lt_one_iff_transitions]
      unfold transitionDensity
      rw [hz.liminf_eq]
      exact lt_irrefl 0
    linarith
  exact ⟨hD_one _ hzero_tr, hD_one _ hneg_tr⟩

end HelpersAndSparseSeries

/-! ## Section 4: Theorem A5.3 — NAF Upper Bound + Digit-`1` Lower Bound ⟹ Forced `1111` Runs -/

section TheoremA53

/-- Exact 16-case integer potential `Φ : Fin 8 → ℤ` for Theorem A5.3 on length-4 binary words. -/
def nafPotential : Fin 8 → ℤ := ![0, -3, -3, -3, -1, -4, -2, 0]

/-- Pointwise 16-case certificate for Theorem A5.3 (verified directly by `decide`):
`2·1_{1111}(w) - 2·1_{w₀=1}(w) + 3·1_{[3/16,13/16)}(w) - (Φ(suffix w) - Φ(prefix w)) ≥ 0`. -/
theorem naf_digitOne_pointwise (w : Fin 16) :
    0 ≤ (if w.val = 15 then (2 : ℤ) else 0) -
        (if 8 ≤ w.val then 2 else 0) +
        (if 3 ≤ w.val ∧ w.val < 13 then 3 else 0) -
        (nafPotential (wordSuffix (by decide : 0 < 2) (k := 3) w) -
          nafPotential (wordPrefix (by decide : 0 < 2) (k := 3) w)) := by
  decide +revert

/-- Exact potential bounds `-4 ≤ nafPotential u ≤ 0` for all `u : Fin 8`. -/
theorem nafPotential_bounds (u : Fin 8) : -4 ≤ nafPotential u ∧ nafPotential u ≤ 0 := by
  fin_cases u <;> decide

/-- **Theorem A5.3 (stationary `WordDist 2 4` form via Farkas dual soundness):**
for every stationary length-4 binary distribution `p`, if `p([3/16, 13/16)) ≤ 2ρ` and
`p(1***) ≥ α`, then `p(1111) ≥ α - 3ρ`. -/
theorem stationary_naf_digitOne_bound {p : WordDist 2 4}
    (hp : IsStationary (by decide : 0 < 2) (k := 3) p) {ρ α : ℝ}
    (hnaf : ∑ w : Fin 16, p.prob w * (if 3 ≤ w.val ∧ w.val < 13 then (1 : ℝ) else 0) ≤ 2 * ρ)
    (h1 : α ≤ ∑ w : Fin 16, p.prob w * (if 8 ≤ w.val then (1 : ℝ) else 0)) :
    α - 3 * ρ ≤ p.prob ⟨15, by decide⟩ := by
  have hobj : p.expect (fun w : Fin 16 => if w.val = 15 then (1 : ℝ) else 0) =
      p.prob ⟨15, by decide⟩ := by
    unfold WordDist.expect
    rw [Finset.sum_eq_single ⟨15, by decide⟩]
    · simp
    · intro w _ hw
      have hne : w.val ≠ 15 := fun h => hw (Fin.ext h)
      simp [hne]
    · intro h; exact absurd (Finset.mem_univ _) h
  rw [← hobj]
  refine farkas_lower_bound (by decide : 0 < 2) (k := 3) (m := 2) hp
    (fun w => if w.val = 15 then (1 : ℝ) else 0)
    (fun i w => match i with
      | ⟨0, _⟩ => if 8 ≤ w.val then (1 : ℝ) else 0
      | ⟨1, _⟩ => -(if 3 ≤ w.val ∧ w.val < 13 then (1 : ℝ) else 0))
    (fun i => match i with
      | ⟨0, _⟩ => α
      | ⟨1, _⟩ => -(2 * ρ))
    (fun i => by
      fin_cases i
      · exact h1
      · unfold WordDist.expect
        simp only [mul_neg, Finset.sum_neg_distrib, neg_le_neg_iff]
        exact hnaf)
    (α - 3 * ρ)
    (fun i => match i with
      | ⟨0, _⟩ => (1 : ℝ)
      | ⟨1, _⟩ => (3 / 2 : ℝ))
    (fun i => by fin_cases i <;> norm_num)
    (fun u => (nafPotential u : ℝ) / 2)
    (fun w => ?_)
  have hpt : (0 : ℝ) ≤ (if w.val = 15 then (2 : ℝ) else 0) -
      (if 8 ≤ w.val then 2 else 0) +
      (if 3 ≤ w.val ∧ w.val < 13 then 3 else 0) -
      ((nafPotential (wordSuffix (by decide : 0 < 2) (k := 3) w) : ℝ) -
        (nafPotential (wordPrefix (by decide : 0 < 2) (k := 3) w) : ℝ)) := by
    have h := naf_digitOne_pointwise w
    have hcast : (0 : ℝ) ≤ (((if w.val = 15 then (2 : ℤ) else 0) -
        (if 8 ≤ w.val then 2 else 0) +
        (if 3 ≤ w.val ∧ w.val < 13 then 3 else 0) -
        (nafPotential (wordSuffix (by decide : 0 < 2) (k := 3) w) -
          nafPotential (wordPrefix (by decide : 0 < 2) (k := 3) w)) : ℤ) : ℝ) := by
      exact_mod_cast h
    push_cast at hcast
    split_ifs at hcast ⊢ <;> linarith
  simp only [Fin.sum_univ_two]
  split_ifs at hpt ⊢ <;> linarith

/-- **Theorem A5.3 (exact finite-sample real-orbit inequality):**
for every `x : ℝ` and every `N > 0`,
`f_1(N; x) - (3/2) · F_N([3/16, 13/16); x) - 2 / N ≤ f_{1111}(N; x)`. -/
theorem wordFreq_1111_ge_of_naf_and_digitOne (x : ℝ) {N : ℕ} (hN : 0 < N) :
    digitFreq 2 x 1 N - (3 / 2 : ℝ) * frequency (shift 2 x) (3 / 16) (13 / 16) N - 2 / (N : ℝ) ≤
      wordFreq 2 4 x 15 N := by
  have htel := orbit_telescoping_wordFreq_bound (b := 2) (k := 3) (by decide) x hN
    (f := fun w : Fin 16 => if w.val = 15 then (1 : ℝ) else 0)
    (g := fun w : Fin 16 =>
      (if 8 ≤ w.val then (1 : ℝ) else 0) - (3 / 2 : ℝ) * (if 3 ≤ w.val ∧ w.val < 13 then 1 else 0))
    (Φ := fun u : Fin 8 => (nafPotential u : ℝ) / 2)
    (M_lo := -2) (M_hi := 0)
    (fun u => by
      obtain ⟨hlo, hhi⟩ := nafPotential_bounds u
      have hlo' : (-4 : ℝ) ≤ (nafPotential u : ℝ) := by exact_mod_cast hlo
      have hhi' : (nafPotential u : ℝ) ≤ 0 := by exact_mod_cast hhi
      constructor <;> linarith)
    (fun w => by
      have h := naf_digitOne_pointwise w
      have hcast : (0 : ℝ) ≤ (((if w.val = 15 then (2 : ℤ) else 0) -
          (if 8 ≤ w.val then 2 else 0) +
          (if 3 ≤ w.val ∧ w.val < 13 then 3 else 0) -
          (nafPotential (wordSuffix (by decide : 0 < 2) (k := 3) w) -
            nafPotential (wordPrefix (by decide : 0 < 2) (k := 3) w)) : ℤ) : ℝ) := by
        exact_mod_cast h
      push_cast at hcast
      split_ifs at hcast ⊢ <;> linarith)
  have hrhs : ∑ w : Fin 16, wordFreq 2 4 x w.val N * (if w.val = 15 then (1 : ℝ) else 0) =
      wordFreq 2 4 x 15 N := by
    rw [Finset.sum_eq_single ⟨15, by decide⟩]
    · simp
    · intro w _ hw
      have hne : w.val ≠ 15 := fun h => hw (Fin.ext h)
      simp [hne]
    · intro h; exact absurd (Finset.mem_univ _) h
  have h1_sum : ∑ w : Fin 16, wordFreq 2 4 x w.val N * (if 8 ≤ w.val then (1 : ℝ) else 0) =
      digitFreq 2 x 1 N := by
    have hre : ∑ w : Fin 16, wordFreq 2 4 x w.val N * (if 8 ≤ w.val then (1 : ℝ) else 0) =
        ∑ v ∈ Finset.Ico 8 16, wordFreq 2 4 x v N := by
      have hite : ∀ w : Fin 16,
          wordFreq 2 4 x w.val N * (if 8 ≤ w.val then (1 : ℝ) else 0) =
            if 8 ≤ w.val then wordFreq 2 4 x w.val N else 0 := by
        intro w; split_ifs <;> ring
      simp_rw [hite]
      rw [← Finset.sum_filter]
      refine Finset.sum_bij (fun w _ => w.val) ?_ ?_ ?_ ?_
      · intro w hw
        exact Finset.mem_Ico.mpr ⟨(Finset.mem_filter.mp hw).2, w.isLt⟩
      · intro w₁ _ w₂ _ h; exact Fin.ext h
      · intro v hv
        obtain ⟨hv1, hv2⟩ := Finset.mem_Ico.mp hv
        exact ⟨⟨v, hv2⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hv1⟩, rfl⟩
      · intro w _; simp
    rw [hre, sum_wordFreq_eq_frequency (by decide : 1 ≤ 2)]
    unfold digitFreq
    rw [wordFreq_eq_frequency (by decide : 1 ≤ 2)]
    norm_num
  have hnaf_sum :
      ∑ w : Fin 16, wordFreq 2 4 x w.val N * (if 3 ≤ w.val ∧ w.val < 13 then (1 : ℝ) else 0) =
        frequency (shift 2 x) (3 / 16) (13 / 16) N := by
    have hre :
        ∑ w : Fin 16, wordFreq 2 4 x w.val N * (if 3 ≤ w.val ∧ w.val < 13 then (1 : ℝ) else 0) =
          ∑ v ∈ Finset.Ico 3 13, wordFreq 2 4 x v N := by
      have hite : ∀ w : Fin 16,
          wordFreq 2 4 x w.val N * (if 3 ≤ w.val ∧ w.val < 13 then (1 : ℝ) else 0) =
            if 3 ≤ w.val ∧ w.val < 13 then wordFreq 2 4 x w.val N else 0 := by
        intro w; split_ifs <;> ring
      simp_rw [hite]
      rw [← Finset.sum_filter]
      refine Finset.sum_bij (fun w _ => w.val) ?_ ?_ ?_ ?_
      · intro w hw
        exact Finset.mem_Ico.mpr (Finset.mem_filter.mp hw).2
      · intro w₁ _ w₂ _ h; exact Fin.ext h
      · intro v hv
        obtain ⟨hv1, hv2⟩ := Finset.mem_Ico.mp hv
        exact ⟨⟨v, by omega⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hv1, hv2⟩, rfl⟩
      · intro w _; simp
    rw [hre, sum_wordFreq_eq_frequency (by decide : 1 ≤ 2)]
    norm_num
  have hlhs :
      ∑ w : Fin 16,
        wordFreq 2 4 x w.val N *
          ((if 8 ≤ w.val then (1 : ℝ) else 0) -
            (3 / 2 : ℝ) * (if 3 ≤ w.val ∧ w.val < 13 then 1 else 0)) =
      digitFreq 2 x 1 N - (3 / 2 : ℝ) * frequency (shift 2 x) (3 / 16) (13 / 16) N := by
    have hrew : ∀ w : Fin 16,
        wordFreq 2 4 x w.val N *
          ((if 8 ≤ w.val then (1 : ℝ) else 0) -
            (3 / 2 : ℝ) * (if 3 ≤ w.val ∧ w.val < 13 then 1 else 0)) =
        wordFreq 2 4 x w.val N * (if 8 ≤ w.val then (1 : ℝ) else 0) -
          (3 / 2 : ℝ) *
            (wordFreq 2 4 x w.val N * (if 3 ≤ w.val ∧ w.val < 13 then (1 : ℝ) else 0)) := by
      intro w; ring
    simp_rw [hrew, Finset.sum_sub_distrib, ← Finset.mul_sum, h1_sum, hnaf_sum]
  have h4 : (3 : ℕ) + 1 = 4 := rfl
  simp only [h4] at htel
  have htwo : (0 - (-2 : ℝ)) / (N : ℝ) = 2 / (N : ℝ) := by ring
  rw [← hlhs, ← hrhs, ← htwo]
  exact htel

/-- **Theorem A5.3 (asymptotic form):**
if `limsup F_N([3/16, 13/16); x) ≤ 2ρ` and `liminf f_1(N; x) ≥ α`, then
`liminf f_{1111}(N; x) ≥ α - 3ρ`. -/
theorem liminf_wordFreq_1111_ge_of_naf_and_digitOne (x : ℝ) {ρ α : ℝ}
    (hnaf : limsup (frequency (shift 2 x) (3 / 16) (13 / 16)) atTop ≤ 2 * ρ)
    (h1 : α ≤ liminf (digitFreq 2 x 1) atTop) :
    α - 3 * ρ ≤ liminf (wordFreq 2 4 x 15) atTop := by
  refine (le_liminf_iff (wordFreq_cobounded_ge 2 4 x 15) (wordFreq_bounded_below 2 4 x 15)).mpr ?_
  intro b hb
  set δ : ℝ := (α - 3 * ρ - b) / 3
  have hδ : 0 < δ := by dsimp only [δ]; linarith
  have hev1 := eventually_lt_of_lt_liminf (show α - δ < liminf (digitFreq 2 x 1) atTop by linarith)
    (wordFreq_bounded_below 2 1 x 1)
  have hevNaf := eventually_lt_of_limsup_lt
    (show limsup (frequency (shift 2 x) (3 / 16) (13 / 16)) atTop < 2 * ρ + (2 / 3) * δ by linarith)
    (freq_bounded_above (shift 2 x) (3 / 16) (13 / 16))
  have hevErr := (tendsto_const_div_atTop_nhds_zero_nat (2 : ℝ)).eventually_lt_const hδ
  filter_upwards [hev1, hevNaf, hevErr, eventually_ge_atTop 1] with N hN1 hNaf hErr hNpos
  have hfin := wordFreq_1111_ge_of_naf_and_digitOne x (by omega : 0 < N)
  have hlow : b < digitFreq 2 x 1 N -
      (3 / 2) * frequency (shift 2 x) (3 / 16) (13 / 16) N - 2 / (N : ℝ) := by
    have h3 : (3 : ℝ) * δ = α - 3 * ρ - b := by
      dsimp only [δ]; ring
    nlinarith
  exact hlow.trans_le hfin

/-- **Theorem A5.3 (`NafDensityLE` bridge):**
any real number `x` with prefix NAF density `NafDensityLE x ρ` and `liminf f_1(N; x) ≥ α` obeys
`liminf f_{1111}(N; x) ≥ α - 3ρ`. -/
theorem liminf_wordFreq_1111_ge_of_nafDensityLE {x ρ α : ℝ}
    (hnaf : NafDensityLE x ρ) (h1 : α ≤ liminf (digitFreq 2 x 1) atTop) :
    α - 3 * ρ ≤ liminf (wordFreq 2 4 x 15) atTop := by
  refine liminf_wordFreq_1111_ge_of_naf_and_digitOne x ?_ h1
  refine (limsup_le_iff (isCoboundedUnder_le_of_le _ fun N => (frequency_bounds _ _ _ N).1)
    (freq_bounded_above _ _ _)).mpr ?_
  intro y hy
  have hε : 0 < (y - 2 * ρ) / 2 := by linarith
  filter_upwards [eventually_frequency_le_of_nafDensity hnaf (s := 1) (r := 2) le_rfl (by norm_num)
    6 hε] with N hN
  have hmono := frequency_mono_interval (shift 2 x) (N := N)
    (a := (3 : ℝ) / 16) (c := (13 : ℝ) / 16)
    (a' := 2 / (3 * 2 ^ (1 * 2)) + (2⁻¹ : ℝ) ^ 6) (c' := 1 - 2 / (3 * 2 ^ (1 * 2)))
    (by norm_num) (by norm_num)
  rw [pow_one] at hN
  push_cast at hN
  linarith

/-- **Concrete application to `E_+(64)` (`erdosBorweinPlusPow 6`):**
combining `GF-44`'s kernel-verified NAF density bound for `E_+(64)` with `liminf f_1 ≥ 1/2`
forces `liminf f_{1111}(N; E_+(64)) ≥ 63 / 2000 > 0`. -/
theorem erdosBorweinPlus_64_wordFreq_1111_ge_of_digitOne
    (h1 : (1 / 2 : ℝ) ≤ liminf (digitFreq 2 (erdosBorweinPlusPow 6) 1) atTop) :
    (63 / 2000 : ℝ) ≤ liminf (wordFreq 2 4 (erdosBorweinPlusPow 6) 15) atTop := by
  have hbound := liminf_wordFreq_1111_ge_of_nafDensityLE (erdosBorweinPlusPow_nafDensityLE (k := 6)
    (by decide)) h1
  have hmean : ePlusMean / (6 : ℕ) ≤ 937 / 6000 := by
    have hle := ePlusMean_le
    norm_num at hle ⊢
    linarith
  linarith

/-! ### Theorem A5.3 Separate-Insufficiency Countermodels -/

/-- Countermodel (a) in `WordDist 2 4`: `δ_{0000}` is stationary, satisfies `p([3/16, 13/16)) = 0 ≤ 2ρ`
for every `ρ ≥ 0`, yet `p(1111) = 0`. -/
theorem a53_countermodel_naf_only_dist {ρ : ℝ} (hρ : 0 ≤ ρ) :
    ∃ p : WordDist 2 4, IsStationary (by decide : 0 < 2) (k := 3) p ∧
      (∑ w : Fin 16, p.prob w * (if 3 ≤ w.val ∧ w.val < 13 then (1 : ℝ) else 0) ≤ 2 * ρ) ∧
      p.prob ⟨15, by decide⟩ = 0 := by
  let q : Fin 16 → ℚ := fun w => if w.val = 0 then 1 else 0
  have hnn : ∀ w : Fin 16, 0 ≤ q w := fun w => by dsimp [q]; split_ifs <;> norm_num
  have hsum : ∑ w : Fin 16, q w = 1 := by
    dsimp [q]
    rw [Finset.sum_eq_single (0 : Fin 16)]
    · simp
    · intro w _ hw
      have : (w : ℕ) ≠ 0 := fun h => hw (Fin.ext h)
      simp [this]
    · intro h
      exact absurd (Finset.mem_univ _) h
  let p : WordDist 2 4 := WordDist.ofRat q hnn hsum
  refine ⟨p, ?_, ?_, ?_⟩
  · rw [isStationary_iff_marginals]
    intro u
    fin_cases u <;> simp [p, WordDist.ofRat, q, appendDigit, prependDigit, Fin.sum_univ_two]
  · have hzero :
        ∑ w : Fin 16, p.prob w * (if 3 ≤ w.val ∧ w.val < 13 then (1 : ℝ) else 0) = 0 := by
      refine Finset.sum_eq_zero fun w _ => ?_
      dsimp [p, WordDist.ofRat, q]
      split_ifs with h0 hI
      · omega
      · norm_num
      · norm_num
      · norm_num
    linarith
  · simp [p, WordDist.ofRat, q]

/-- Countermodel (b) in `WordDist 2 4`: the uniform cycle `{0111, 1110, 1101, 1011}` is stationary,
satisfies `p(1***) = 3/4 ≥ α` for every `α ≤ 3/4`, yet `p(1111) = 0`. -/
theorem a53_countermodel_digitOne_only_dist {α : ℝ} (hα : α ≤ 3 / 4) :
    ∃ p : WordDist 2 4, IsStationary (by decide : 0 < 2) (k := 3) p ∧
      (α ≤ ∑ w : Fin 16, p.prob w * (if 8 ≤ w.val then (1 : ℝ) else 0)) ∧
      p.prob ⟨15, by decide⟩ = 0 := by
  let q : Fin 16 → ℚ := fun w =>
    if w.val = 7 ∨ w.val = 14 ∨ w.val = 13 ∨ w.val = 11 then 1 / 4 else 0
  have hnn : ∀ w : Fin 16, 0 ≤ q w := fun w => by dsimp [q]; split_ifs <;> norm_num
  have hsum1 : ∑ w : Fin 16, q w = 1 := by
    dsimp [q]
    rw [Fin.sum_univ_eq_sum_range (fun n =>
      if n = 7 ∨ n = 14 ∨ n = 13 ∨ n = 11 then (1 : ℚ) / 4 else 0)]
    norm_num [Finset.sum_range_succ, Finset.sum_range_zero]
  let p : WordDist 2 4 := WordDist.ofRat (b := 2) (k := 4) q hnn hsum1
  refine ⟨p, ?_, ?_, ?_⟩
  · rw [isStationary_iff_marginals]
    intro u
    fin_cases u <;>
      simp [p, WordDist.ofRat, q, appendDigit, prependDigit, Fin.sum_univ_two]
  · have hval :
        ∑ w : Fin 16, p.prob w * (if 8 ≤ w.val then (1 : ℝ) else 0) = (3 / 4 : ℝ) := by
      simp only [p, WordDist.ofRat, q]
      rw [Fin.sum_univ_eq_sum_range (fun n =>
        (((if n = 7 ∨ n = 14 ∨ n = 13 ∨ n = 11 then (1 : ℚ) / 4 else 0) : ℚ) : ℝ) *
          (if 8 ≤ n then (1 : ℝ) else 0))]
      norm_num [Finset.sum_range_succ, Finset.sum_range_zero]
    linarith
  · dsimp [p, WordDist.ofRat]; simp [q]

/-- Real-orbit countermodel (a) for Theorem A5.3: `x = 0` obeys `NafDensityLE 0 ρ` (for every
`ρ ≥ 0`) and `limsup F_N([3/16, 13/16); 0) = 0 ≤ 2ρ`, yet `liminf f_{1111}(N; 0) = 0`. -/
theorem a53_countermodel_naf_only_real {ρ : ℝ} (hρ : 0 ≤ ρ) :
    NafDensityLE 0 ρ ∧
      limsup (frequency (shift 2 0) (3 / 16) (13 / 16)) atTop ≤ 2 * ρ ∧
      liminf (wordFreq 2 4 0 15) atTop = 0 := by
  have hshift0 : ∀ n, shift 2 0 n = 0 := fun n => by simp [shift]
  have hnaf0 : ∀ N, frequency (shift 2 0) (3 / 16) (13 / 16) N = 0 := by
    intro N
    unfold frequency
    have hfilt : (Finset.range N).filter (fun i => (3 / 16 : ℝ) ≤ shift 2 0 i ∧
        shift 2 0 i < 13 / 16) = ∅ := by
      ext i
      simp [hshift0 i]
    rw [hfilt]; simp
  have h15 : ∀ N, wordFreq 2 4 0 15 N = 0 := by
    intro N
    unfold wordFreq wordCount
    have hfilt : (Finset.range N).filter
        (fun n => ⌊((2 : ℕ) : ℝ) ^ 4 * shift 2 0 n⌋₊ = 15) = ∅ := by
      ext n
      simp only [Finset.mem_filter, Finset.notMem_empty, iff_false, not_and]
      intro _
      simp [hshift0, Nat.floor_zero]
    rw [hfilt, Finset.card_empty, Nat.cast_zero, zero_div]
  refine ⟨?_, ?_, ?_⟩
  · intro ρ' hρ'
    filter_upwards [eventually_ge_atTop 1] with M hM
    simp only [mul_zero, Int.floor_zero, Int.natAbs_zero, signedWeight_zero]
    have hle : (0 : ℝ) ≤ ρ' * (M : ℝ) :=
      mul_nonneg (hρ.trans (le_of_lt hρ')) (Nat.cast_nonneg M)
    exact_mod_cast hle
  · have ht : Tendsto (frequency (shift 2 0) (3 / 16) (13 / 16)) atTop (𝓝 0) :=
      (tendsto_congr' (.of_forall hnaf0)).mpr tendsto_const_nhds
    rw [ht.limsup_eq]; linarith
  · have ht : Tendsto (wordFreq 2 4 0 15) atTop (𝓝 0) :=
      (tendsto_congr' (.of_forall h15)).mpr tendsto_const_nhds
    exact ht.liminf_eq

private lemma shift_seven_fifteenths (n : ℕ) :
    shift 2 (7 / 15 : ℝ) n =
      match n % 4 with
      | 0 => 7 / 15
      | 1 => 14 / 15
      | 2 => 13 / 15
      | _ => 11 / 15 := by
  induction n with
  | zero =>
    unfold shift
    simp only [pow_zero, one_mul, Nat.zero_mod]
    exact Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩
  | succ n ih =>
    rw [binary_shift_step, ih]
    have hmod : (n + 1) % 4 = (n % 4 + 1) % 4 := by omega
    rw [hmod]
    rcases (show n % 4 = 0 ∨ n % 4 = 1 ∨ n % 4 = 2 ∨ n % 4 = 3 by omega) with h | h | h | h <;>
      rw [h] <;> norm_num

/-- Real-orbit countermodel (b) for Theorem A5.3: `x = 7 / 15 = (0111)^∞` obeys
`liminf f_1(N; 7/15) = 3/4 ≥ α` for every `α ≤ 3/4`, yet `f_{1111}(N; 7/15) = 0` for all `N`. -/
theorem a53_countermodel_digitOne_only_real {α : ℝ} (hα : α ≤ 3 / 4) :
    α ≤ liminf (digitFreq 2 (7 / 15 : ℝ) 1) atTop ∧
      liminf (wordFreq 2 4 (7 / 15 : ℝ) 15) atTop = 0 := by
  have h15 : ∀ N, wordFreq 2 4 (7 / 15 : ℝ) 15 N = 0 := by
    intro N
    unfold wordFreq wordCount
    have hfilt : (Finset.range N).filter
        (fun n => ⌊((2 : ℕ) : ℝ) ^ 4 * shift 2 (7 / 15 : ℝ) n⌋₊ = 15) = ∅ := by
      ext n
      simp only [Finset.mem_filter, Finset.notMem_empty, iff_false, not_and]
      intro _
      rw [shift_seven_fifteenths n]
      rcases (show n % 4 = 0 ∨ n % 4 = 1 ∨ n % 4 = 2 ∨ n % 4 = 3 by omega) with h | h | h | h
      · have heq : ⌊((2 : ℕ) : ℝ) ^ 4 * (7 / 15 : ℝ)⌋₊ = 7 := by
          rw [Nat.floor_eq_iff (by norm_num)]; norm_num
        simp only [h, heq]; decide
      · have heq : ⌊((2 : ℕ) : ℝ) ^ 4 * (14 / 15 : ℝ)⌋₊ = 14 := by
          rw [Nat.floor_eq_iff (by norm_num)]; norm_num
        simp only [h, heq]; decide
      · have heq : ⌊((2 : ℕ) : ℝ) ^ 4 * (13 / 15 : ℝ)⌋₊ = 13 := by
          rw [Nat.floor_eq_iff (by norm_num)]; norm_num
        simp only [h, heq]; decide
      · have heq : ⌊((2 : ℕ) : ℝ) ^ 4 * (11 / 15 : ℝ)⌋₊ = 11 := by
          rw [Nat.floor_eq_iff (by norm_num)]; norm_num
        simp only [h, heq]; decide
    rw [hfilt, Finset.card_empty, Nat.cast_zero, zero_div]
  have h1_count : ∀ N, 3 * (N / 4) ≤ wordCount 2 1 (7 / 15 : ℝ) 1 N := by
    intro N
    have hsub : ((Finset.range (N / 4)).biUnion fun q =>
        ({4 * q + 1, 4 * q + 2, 4 * q + 3} : Finset ℕ)) ⊆
        (Finset.range N).filter (fun n => ⌊(2 : ℝ) ^ 1 * shift 2 (7 / 15 : ℝ) n⌋₊ = 1) := by
      intro n hn
      obtain ⟨q, hq, hnq⟩ := Finset.mem_biUnion.mp hn
      have hq' : q < N / 4 := Finset.mem_range.mp hq
      simp only [Finset.mem_insert, Finset.mem_singleton] at hnq
      refine Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), ?_⟩
      rcases hnq with rfl | rfl | rfl
      · rw [shift_seven_fifteenths, show (4 * q + 1) % 4 = 1 by omega]
        exact (Nat.floor_eq_iff (by norm_num)).mpr (by norm_num)
      · rw [shift_seven_fifteenths, show (4 * q + 2) % 4 = 2 by omega]
        exact (Nat.floor_eq_iff (by norm_num)).mpr (by norm_num)
      · rw [shift_seven_fifteenths, show (4 * q + 3) % 4 = 3 by omega]
        exact (Nat.floor_eq_iff (by norm_num)).mpr (by norm_num)
    have hcard_eq : ((Finset.range (N / 4)).biUnion fun q =>
        ({4 * q + 1, 4 * q + 2, 4 * q + 3} : Finset ℕ)).card = 3 * (N / 4) := by
      rw [Finset.card_biUnion]
      · have h3 : ∀ q : ℕ, ({4 * q + 1, 4 * q + 2, 4 * q + 3} : Finset ℕ).card = 3 := fun q => by
          rw [Finset.card_insert_of_notMem (by simp),
            Finset.card_insert_of_notMem (by simp), Finset.card_singleton]
        simpa only [h3, Finset.sum_const, Finset.card_range, smul_eq_mul] using
          (mul_comm (N / 4) 3)
      · intro q₁ _ q₂ _ hne
        change Disjoint _ _
        rw [Finset.disjoint_left]
        intro n hn₁ hn₂
        simp only [Finset.mem_insert, Finset.mem_singleton] at hn₁ hn₂
        omega
    unfold wordCount
    calc 3 * (N / 4) = ((Finset.range (N / 4)).biUnion fun q =>
            ({4 * q + 1, 4 * q + 2, 4 * q + 3} : Finset ℕ)).card := hcard_eq.symm
      _ ≤ ((Finset.range N).filter
            (fun n => ⌊(2 : ℝ) ^ 1 * shift 2 (7 / 15 : ℝ) n⌋₊ = 1)).card :=
          Finset.card_le_card hsub
  have hlim_ge : (3 / 4 : ℝ) ≤ liminf (digitFreq 2 (7 / 15 : ℝ) 1) atTop := by
    refine (le_liminf_iff (wordFreq_cobounded_ge 2 1 (7 / 15 : ℝ) 1)
      (wordFreq_bounded_below 2 1 (7 / 15 : ℝ) 1)).mpr ?_
    intro b hb
    have hgap : 0 < 3 / 4 - b := by linarith
    filter_upwards [(tendsto_const_div_atTop_nhds_zero_nat (3 : ℝ)).eventually_lt_const hgap,
      eventually_ge_atTop 1] with N hErr hN1
    have hNr : (0 : ℝ) < N := by exact_mod_cast hN1
    have h4 : (N : ℝ) - 3 ≤ 4 * ((N / 4 : ℕ) : ℝ) := by
      have hNle : N ≤ 4 * (N / 4) + 3 := by omega
      have hcast : (N : ℝ) ≤ 4 * ((N / 4 : ℕ) : ℝ) + 3 := by exact_mod_cast hNle
      linarith
    have hc : ((3 * (N / 4) : ℕ) : ℝ) ≤ (wordCount 2 1 (7 / 15 : ℝ) 1 N : ℝ) :=
      Nat.cast_le.mpr (h1_count N)
    unfold wordFreq
    have hdiv : (3 / 4 : ℝ) - 3 / (N : ℝ) ≤ (3 * ((N / 4 : ℕ) : ℝ)) / (N : ℝ) := by
      rw [le_div_iff₀ hNr, sub_mul, div_mul_cancel₀ _ hNr.ne']
      linarith
    push_cast at hc
    have hmono := div_le_div_of_nonneg_right hc hNr.le
    linarith
  refine ⟨hα.trans hlim_ge, ?_⟩
  have ht : Tendsto (wordFreq 2 4 (7 / 15 : ℝ) 15) atTop (𝓝 0) :=
    (tendsto_congr' (.of_forall h15)).mpr tendsto_const_nhds
  exact ht.liminf_eq

end TheoremA53

/-! ## Section 5: Theorem A5.1 — Digit-Mass Upper Bound + Zero-Run Exclusion ⟹ `D⁺(x; 2) < 1` -/

section TheoremA51

/-- Exact `L = 3` integer potential `θ : Fin 4 → ℤ` for Theorem A5.1 (`θ(u) = 1_{u₀=1} + 1_{u=01}`). -/
def a51Potential3 : Fin 4 → ℤ := ![0, 1, 1, 1]

/-- Pointwise 8-case Farkas certificate for Theorem A5.1 at `L = 3` (verified by `decide`):
`τ(w) + (θ(suffix w) - θ(prefix w)) ≥ 1 - 1_{000}(w) - 1_{w₀=1}(w)`. -/
theorem a51_level3_pointwise (w : Fin 8) :
    (1 : ℤ) - (if w.val = 0 then 1 else 0) - (if 4 ≤ w.val then 1 else 0) ≤
      (if 2 ≤ w.val ∧ w.val < 6 then 1 else 0) +
        (a51Potential3 (wordSuffix (by decide : 0 < 2) (k := 2) w) -
          a51Potential3 (wordPrefix (by decide : 0 < 2) (k := 2) w)) := by
  decide +revert

/-- **Theorem A5.1 (`L = 3` stationary `WordDist 2 3` form via Farkas dual soundness):**
if `p(1**) ≤ α` and `p(000) ≤ 1 - β`, then `τ(p) ≥ β - α`. -/
theorem stationary_a51_level3_bound {p : WordDist 2 3}
    (hp : IsStationary (by decide : 0 < 2) (k := 2) p) {α β : ℝ}
    (h1 : ∑ w : Fin 8, p.prob w * (if 4 ≤ w.val then (1 : ℝ) else 0) ≤ α)
    (h0 : p.prob ⟨0, by decide⟩ ≤ 1 - β) :
    β - α ≤ ∑ w : Fin 8, p.prob w * (if 2 ≤ w.val ∧ w.val < 6 then (1 : ℝ) else 0) := by
  have h0_exp : p.expect (fun w : Fin 8 => if w.val = 0 then (1 : ℝ) else 0) =
      p.prob ⟨0, by decide⟩ := by
    unfold WordDist.expect
    rw [Finset.sum_eq_single ⟨0, by decide⟩]
    · simp
    · intro w _ hw
      have hne : w.val ≠ 0 := fun h => hw (Fin.ext h)
      simp [hne]
    · intro h; exact absurd (Finset.mem_univ _) h
  refine farkas_lower_bound (by decide : 0 < 2) (k := 2) (m := 2) hp
    (fun w => if 2 ≤ w.val ∧ w.val < 6 then (1 : ℝ) else 0)
    (fun i w => match i with
      | ⟨0, _⟩ => -(if 4 ≤ w.val then (1 : ℝ) else 0)
      | ⟨1, _⟩ => -(if w.val = 0 then (1 : ℝ) else 0))
    (fun i => match i with
      | ⟨0, _⟩ => -α
      | ⟨1, _⟩ => -(1 - β))
    (fun i => by
      fin_cases i
      · unfold WordDist.expect
        simp only [mul_neg, Finset.sum_neg_distrib, neg_le_neg_iff]
        exact h1
      · unfold WordDist.expect
        simp only [mul_neg, Finset.sum_neg_distrib, neg_le_neg_iff]
        change p.expect (fun w : Fin 8 => if w.val = 0 then (1 : ℝ) else 0) ≤ 1 - β
        rwa [h0_exp])
    (β - α)
    (fun _ => (1 : ℝ))
    (fun _ => zero_le_one)
    (fun u => -(a51Potential3 u : ℝ))
    (fun w => ?_)
  have h := a51_level3_pointwise w
  have hcast :
      (((1 : ℤ) - (if w.val = 0 then 1 else 0) - (if 4 ≤ w.val then 1 else 0) : ℤ) : ℝ) ≤
      (((if 2 ≤ w.val ∧ w.val < 6 then (1 : ℤ) else 0) +
        (a51Potential3 (wordSuffix (by decide : 0 < 2) (k := 2) w) -
          a51Potential3 (wordPrefix (by decide : 0 < 2) (k := 2) w)) : ℤ) : ℝ) := by
    exact_mod_cast h
  push_cast at hcast
  simp only [Fin.sum_univ_two]
  split_ifs at hcast ⊢ <;> linarith

/-- Dyadic shift lemma: if `1 / 2^(j + 2) ≤ shift 2 x n < 1 / 2^(j + 1)`, then `shift 2 x (n + j)`
lies in the `01`-transition cylinder `[1/4, 1/2)`. -/
private lemma shift_in_01_after_zeroRun (x : ℝ) (j : ℕ) :
    ∀ n : ℕ, 1 / (2 : ℝ) ^ (j + 2) ≤ shift 2 x n → shift 2 x n < 1 / (2 : ℝ) ^ (j + 1) →
      (1 / 4 : ℝ) ≤ shift 2 x (n + j) ∧ shift 2 x (n + j) < 1 / 2 := by
  induction j with
  | zero =>
    intro n hl hu
    norm_num at hl hu
    exact ⟨hl, hu⟩
  | succ j ih =>
    intro n hl hu
    have hlt_half : shift 2 x n < 1 / 2 := by
      have hle : (1 : ℝ) / (2 : ℝ) ^ (j + 1 + 1) ≤ 1 / 2 := by
        refine one_div_le_one_div_of_le (by norm_num) ?_
        calc (2 : ℝ) = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ (j + 1 + 1) := pow_le_pow_right₀ (by norm_num) (by omega)
      linarith
    have hstep : shift 2 x (n + 1) = 2 * shift 2 x n := by
      rw [binary_shift_step, ite_eq_left hlt_half]
    have hl' : 1 / (2 : ℝ) ^ (j + 2) ≤ shift 2 x (n + 1) := by
      rw [hstep]
      have : (2 : ℝ) ^ (j + 1 + 2) = 2 * (2 : ℝ) ^ (j + 2) := by
        rw [show j + 1 + 2 = (j + 2) + 1 by omega, pow_succ']
      rw [this] at hl
      have hp : (0 : ℝ) < (2 : ℝ) ^ (j + 2) := by positivity
      have := mul_le_mul_of_nonneg_left hl (by norm_num : (0 : ℝ) ≤ 2)
      field_simp [hp.ne'] at this ⊢
      linarith
    have hu' : shift 2 x (n + 1) < 1 / (2 : ℝ) ^ (j + 1) := by
      rw [hstep]
      have : (2 : ℝ) ^ (j + 1 + 1) = 2 * (2 : ℝ) ^ (j + 1) := by
        rw [show j + 1 + 1 = (j + 1) + 1 by omega, pow_succ']
      rw [this] at hu
      have hp : (0 : ℝ) < (2 : ℝ) ^ (j + 1) := by positivity
      have := mul_lt_mul_of_pos_left hu (by norm_num : (0 : ℝ) < 2)
      field_simp [hp.ne'] at this ⊢
      linarith
    simpa [show n + (j + 1) = (n + 1) + j by omega] using ih (n + 1) hl' hu'

/-- 1-bit telescoping: the number of `01` transitions exceeds the number of `10` transitions by at
most `1`, so `2 · #{01} ≤ #{transitions} + 1`. -/
private lemma two_mul_zeroOne_le_transitions_add_one (x : ℝ) (N : ℕ) :
    2 * ((Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 1 / 2).card ≤
      ((Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 3 / 4).card + 1 := by
  let b : ℕ → ℤ := fun n => if binaryBit x n then 1 else 0
  have hstep : ∀ n : ℕ,
      (if (1 / 4 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 1 / 2 then (1 : ℤ) else 0) -
        (if (1 / 2 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 3 / 4 then (1 : ℤ) else 0) =
      b (n + 1) - b n := by
    intro n
    simp only [b, binaryBit, decide_eq_true_eq]
    rw [binary_shift_step]
    by_cases h : shift 2 x n < 1 / 2
    · have hn : ¬ (1 / 2 : ℝ) ≤ shift 2 x n := not_le.mpr h
      have heq : ((1 / 2 : ℝ) ≤ 2 * shift 2 x n) ↔ (1 / 4 : ℝ) ≤ shift 2 x n := by
        constructor <;> intro ht <;> linarith
      simp only [h, hn, ite_true, ite_false, and_true, false_and, heq, sub_zero]
    · have hn : (1 / 2 : ℝ) ≤ shift 2 x n := le_of_not_gt h
      have heq : ((1 / 2 : ℝ) ≤ 2 * shift 2 x n - 1) ↔ ¬ shift 2 x n < 3 / 4 := by
        rw [not_lt]
        constructor <;> intro ht <;> linarith
      simp only [h, hn, ite_true, ite_false, and_false, true_and, heq]
      by_cases hh : shift 2 x n < 3 / 4
      · rw [ite_eq_left hh, ite_eq_right (not_not_intro hh)]
      · rw [ite_eq_right hh, ite_eq_left hh]
        decide
  have htel :
      (((Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 1 / 2).card : ℤ) -
        (((Finset.range N).filter fun n => (1 / 2 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 3 / 4).card : ℤ) =
      b N - b 0 := by
    rw [Finset.card_filter, Finset.card_filter]
    push_cast
    rw [← Finset.sum_sub_distrib]
    exact (Finset.sum_congr rfl fun n _ => hstep n).trans (Finset.sum_range_sub b N)
  have hb_diff : b N - b 0 ≤ 1 := by
    dsimp only [b]; split_ifs <;> omega
  have hdisj : Disjoint
      ((Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 1 / 2)
      ((Finset.range N).filter fun n => (1 / 2 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 3 / 4) := by
    rw [Finset.disjoint_left]
    intro n h1 h2
    linarith [(Finset.mem_filter.mp h1).2.2, (Finset.mem_filter.mp h2).2.1]
  have hunion :
      ((Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 1 / 2) ∪
      ((Finset.range N).filter fun n => (1 / 2 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 3 / 4) =
      (Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 3 / 4 := by
    ext n
    simp only [Finset.mem_union, Finset.mem_filter]
    constructor
    · rintro (⟨hn, h1, h2⟩ | ⟨hn, h1, h2⟩) <;> exact ⟨hn, by linarith, by linarith⟩
    · rintro ⟨hn, h1, h2⟩
      by_cases hmid : shift 2 x n < 1 / 2
      · exact Or.inl ⟨hn, h1, hmid⟩
      · exact Or.inr ⟨hn, le_of_not_gt hmid, h2⟩
  have htot := Finset.card_union_of_disjoint hdisj
  rw [hunion] at htot
  omega

/-- **Theorem A5.1 (exact finite-sample inequality for every `L ≥ 2` and `N > 0`):**
`(2 / (L - 1)) * (1 - f_{0^L}(N; x) - f_1(N; x)) - (L - 1) / N ≤ τ_N(x; 2)`. -/
theorem transitionFrequency_ge_of_digit_and_zeroRun (x : ℝ) {L : ℕ} (hL : 2 ≤ L) {N : ℕ}
    (hN : 0 < N) :
    (2 : ℝ) / ((L : ℝ) - 1) * (1 - wordFreq 2 L x 0 N - digitFreq 2 x 1 N) - ((L : ℝ) - 1) / N ≤
      transitionFrequency x N := by
  let A : ℕ → Finset ℕ := fun j =>
    (Finset.range N).filter fun n =>
      1 / (2 : ℝ) ^ (j + 2) ≤ shift 2 x n ∧ shift 2 x n < 1 / (2 : ℝ) ^ (j + 1)
  let Z := (Finset.range N).filter fun n => shift 2 x n < 1 / (2 : ℝ) ^ L
  let O := (Finset.range N).filter fun n => (1 / 2 : ℝ) ≤ shift 2 x n
  let U := (Finset.range (L - 1)).biUnion A
  have hZ_card : Z.card = wordCount 2 L x 0 N := by
    unfold wordCount
    congr 1
    ext n
    simp only [Z, Finset.mem_filter]
    have hB : (0 : ℝ) < ((2 : ℕ) : ℝ) ^ L := by positivity
    constructor <;> rintro ⟨hn, h⟩ <;> refine ⟨hn, ?_⟩
    · rw [Nat.floor_eq_zero, ← lt_div_iff₀' hB]
      exact h
    · rw [Nat.floor_eq_zero] at h
      exact (lt_div_iff₀' hB).mpr h
  have hO_card : O.card = wordCount 2 1 x 1 N := by
    unfold wordCount
    congr 1
    ext n
    simp only [O, Finset.mem_filter]
    have ha : 0 ≤ (2 : ℝ) * shift 2 x n :=
      mul_nonneg (by norm_num) (Int.fract_nonneg _)
    have hlt : shift 2 x n < 1 := Int.fract_lt_one _
    norm_num only [pow_one, Nat.cast_ofNat, Nat.floor_eq_iff ha]
    constructor <;> rintro ⟨hn, h⟩ <;> refine ⟨hn, ?_⟩
    · exact ⟨by linarith, by linarith⟩
    · linarith [h.1]
  have hcover : Finset.range N ⊆ Z ∪ O ∪ U := by
    intro n hn
    by_cases h1 : (1 / 2 : ℝ) ≤ shift 2 x n
    · exact Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hn, h1⟩))
    · by_cases h0 : shift 2 x n < 1 / (2 : ℝ) ^ L
      · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨hn, h0⟩))
      · push Not at h1 h0
        -- Find the largest `j < L - 1` with `1 / 2^(j + 2) ≤ shift 2 x n`, or equivalently the
        -- smallest `j` with `1 / 2^(j + 2) ≤ shift 2 x n`.
        have hex : ∃ j : ℕ, 1 / (2 : ℝ) ^ (j + 2) ≤ shift 2 x n :=
          ⟨L - 2, by rwa [show L - 2 + 2 = L by omega]⟩
        classical
        let j := Nat.find hex
        have hj_ge : 1 / (2 : ℝ) ^ (j + 2) ≤ shift 2 x n := Nat.find_spec hex
        have hj_le : j ≤ L - 2 := Nat.find_min' hex (by rwa [show L - 2 + 2 = L by omega])
        have hj_lt : shift 2 x n < 1 / (2 : ℝ) ^ (j + 1) := by
          rcases Nat.eq_zero_or_pos j with hj0 | hjpos
          · rw [hj0]; simpa using h1
          · have hmin := Nat.find_min hex (show j - 1 < j by omega)
            rw [show j - 1 + 2 = j + 1 by omega] at hmin
            exact lt_of_not_ge hmin
        exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr
          ⟨j, Finset.mem_range.mpr (by omega), Finset.mem_filter.mpr ⟨hn, hj_ge, hj_lt⟩⟩)
  have hN_le : N ≤ wordCount 2 L x 0 N + wordCount 2 1 x 1 N + ∑ j ∈ Finset.range (L - 1), (A j).card := by
    calc N = (Finset.range N).card := (Finset.card_range N).symm
      _ ≤ (Z ∪ O ∪ U).card := Finset.card_le_card hcover
      _ ≤ (Z ∪ O).card + U.card := Finset.card_union_le _ _
      _ ≤ Z.card + O.card + U.card := by linarith [Finset.card_union_le Z O]
      _ ≤ Z.card + O.card + ∑ j ∈ Finset.range (L - 1), (A j).card := by
          linarith [Finset.card_biUnion_le (s := Finset.range (L - 1)) (t := A)]
      _ = wordCount 2 L x 0 N + wordCount 2 1 x 1 N + ∑ j ∈ Finset.range (L - 1), (A j).card := by
          rw [hZ_card, hO_card]
  let T01 := (Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 1 / 2
  have hA_le : ∀ j ∈ Finset.range (L - 1), (A j).card ≤ T01.card + j := by
    intro j _
    let B := (A j).image (fun n => n + j)
    have hB_card : B.card = (A j).card :=
      Finset.card_image_of_injective _ fun a b h => Nat.add_right_cancel h
    have hB_sub : B ⊆ T01 ∪ Finset.Ico N (N + j) := by
      intro m hm
      obtain ⟨n, hn, rfl⟩ := Finset.mem_image.mp hm
      obtain ⟨hnN, hl, hu⟩ := Finset.mem_filter.mp hn
      have hnlt : n < N := Finset.mem_range.mp hnN
      by_cases hlt : n + j < N
      · exact Finset.mem_union_left _ (Finset.mem_filter.mpr
          ⟨Finset.mem_range.mpr hlt, shift_in_01_after_zeroRun x j n hl hu⟩)
      · exact Finset.mem_union_right _ (Finset.mem_Ico.mpr ⟨by omega, by omega⟩)
    calc (A j).card = B.card := hB_card.symm
      _ ≤ (T01 ∪ Finset.Ico N (N + j)).card := Finset.card_le_card hB_sub
      _ ≤ T01.card + (Finset.Ico N (N + j)).card := Finset.card_union_le _ _
      _ = T01.card + j := by rw [Nat.card_Ico]; omega
  have hsum_j : 2 * ∑ j ∈ Finset.range (L - 1), j = (L - 1) * (L - 2) := by
    have h := Finset.sum_range_id_mul_two (L - 1)
    rw [mul_comm] at h
    simpa [show L - 1 - 1 = L - 2 by omega] using h
  have hsum_A : 2 * ∑ j ∈ Finset.range (L - 1), (A j).card ≤
      (L - 1) * (2 * T01.card) + (L - 1) * (L - 2) := by
    have h1 : ∑ j ∈ Finset.range (L - 1), (A j).card ≤
        ∑ j ∈ Finset.range (L - 1), (T01.card + j) := Finset.sum_le_sum hA_le
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, smul_eq_mul] at h1
    rw [← mul_assoc, mul_comm (L - 1) 2, mul_assoc, ← hsum_j, ← mul_add]
    exact Nat.mul_le_mul_left 2 h1
  have htr := two_mul_zeroOne_le_transitions_add_one x N
  let T := (Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 3 / 4
  have hnat : 2 * N ≤ 2 * wordCount 2 L x 0 N + 2 * wordCount 2 1 x 1 N +
      (L - 1) * T.card + (L - 1) * (L - 1) := by
    have h2 : (L - 1) * (2 * T01.card) ≤ (L - 1) * (T.card + 1) :=
      Nat.mul_le_mul_left (L - 1) htr
    have h3 : (L - 1) * (T.card + 1) + (L - 1) * (L - 2) =
        (L - 1) * T.card + (L - 1) * (L - 1) := by
      have : L - 1 = (L - 2) + 1 := by omega
      nlinarith
    omega
  have hreal : (2 : ℝ) * (N : ℝ) ≤
      2 * (wordCount 2 L x 0 N : ℝ) + 2 * (wordCount 2 1 x 1 N : ℝ) +
      ((L : ℝ) - 1) * (T.card : ℝ) + ((L : ℝ) - 1) * ((L : ℝ) - 1) := by
    have hcast : ((2 * N : ℕ) : ℝ) ≤
        ((2 * wordCount 2 L x 0 N + 2 * wordCount 2 1 x 1 N +
          (L - 1) * T.card + (L - 1) * (L - 1) : ℕ) : ℝ) := by exact_mod_cast hnat
    push_cast [Nat.cast_sub (show 1 ≤ L by omega)] at hcast
    linarith
  have hLpos : (0 : ℝ) < (L : ℝ) - 1 := by
    have : (2 : ℝ) ≤ L := by exact_mod_cast hL
    linarith
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  unfold transitionFrequency frequency digitFreq wordFreq
  rw [sub_le_iff_le_add]
  have hmul := (div_le_iff₀ (mul_pos hLpos hNr)).mpr (show
      2 * ((N : ℝ) - (wordCount 2 L x 0 N : ℝ) - (wordCount 2 1 x 1 N : ℝ)) ≤
        ((T.card : ℝ) / (N : ℝ) + ((L : ℝ) - 1) / (N : ℝ)) * (((L : ℝ) - 1) * (N : ℝ)) by
    field_simp [hNr.ne']
    linarith)
  have hrew : (2 : ℝ) / ((L : ℝ) - 1) *
      (1 - (wordCount 2 L x 0 N : ℝ) / (N : ℝ) - (wordCount 2 1 x 1 N : ℝ) / (N : ℝ)) =
      2 * ((N : ℝ) - (wordCount 2 L x 0 N : ℝ) - (wordCount 2 1 x 1 N : ℝ)) /
        (((L : ℝ) - 1) * (N : ℝ)) := by
    field_simp [hLpos.ne', hNr.ne']
  rw [hrew]
  exact hmul

/-- **Theorem A5.1 (asymptotic transition-density lower bound):**
if `limsup f_1(N; x) ≤ α` and `limsup f_{0^L}(N; x) ≤ 1 - β` (`L ≥ 2`), then
`liminf τ_N(x; 2) ≥ 2(β - α) / (L - 1)`. -/
theorem transitionDensity_ge_of_digit_and_zeroRun (x : ℝ) {L : ℕ} (hL : 2 ≤ L) {α β : ℝ}
    (h1 : limsup (digitFreq 2 x 1) atTop ≤ α)
    (h0 : limsup (wordFreq 2 L x 0) atTop ≤ 1 - β) :
    2 * (β - α) / ((L : ℝ) - 1) ≤ transitionDensity x := by
  have hLpos : (0 : ℝ) < (L : ℝ) - 1 := by
    have : (2 : ℝ) ≤ L := by exact_mod_cast hL
    linarith
  unfold transitionDensity
  refine (le_liminf_iff (freq_cobounded_ge (shift 2 x) (1 / 4) (3 / 4))
    (freq_bounded_below (shift 2 x) (1 / 4) (3 / 4))).mpr ?_
  intro b hb
  set δ : ℝ := (2 * (β - α) / ((L : ℝ) - 1) - b) / 3
  have hδ : 0 < δ := by dsimp only [δ]; linarith
  set η : ℝ := δ * ((L : ℝ) - 1) / 2
  have hη : 0 < η := by positivity
  have hev1 := eventually_lt_of_limsup_lt (show limsup (digitFreq 2 x 1) atTop < α + η by linarith)
    (wordFreq_bounded_above 2 1 x 1)
  have hev0 := eventually_lt_of_limsup_lt
    (show limsup (wordFreq 2 L x 0) atTop < 1 - β + η by linarith)
    (wordFreq_bounded_above 2 L x 0)
  have hevErr := (tendsto_const_div_atTop_nhds_zero_nat ((L : ℝ) - 1)).eventually_lt_const hδ
  filter_upwards [hev1, hev0, hevErr, eventually_ge_atTop 1] with N hN1 hN0 hErr hNpos
  have hfin := transitionFrequency_ge_of_digit_and_zeroRun x hL (by omega : 0 < N)
  have hstep :
      (2 : ℝ) / ((L : ℝ) - 1) * (β - α - 2 * η) ≤
        (2 : ℝ) / ((L : ℝ) - 1) * (1 - wordFreq 2 L x 0 N - digitFreq 2 x 1 N) :=
    mul_le_mul_of_nonneg_left (by linarith) (by positivity)
  have hcancel : (2 : ℝ) / ((L : ℝ) - 1) * (β - α - 2 * η) =
      2 * (β - α) / ((L : ℝ) - 1) - 2 * δ := by
    dsimp only [η]
    field_simp [hLpos.ne']
  change b < transitionFrequency x N
  linarith [show δ = (2 * (β - α) / ((L : ℝ) - 1) - b) / 3 from rfl]

/-- **Theorem A5.1 (strict discrepancy bound `D⁺(x; 2) < 1`):**
under `limsup f_1 ≤ α`, `limsup f_{0^L} ≤ 1 - β` (`L ≥ 2`, `α < β`), we obtain
`D⁺(x; 2) ≤ max(7/8, 1 - 2(β - α)/(L - 1)) < 1`. -/
theorem asymptoticDiscrepancy_lt_one_of_digit_and_zeroRun (x : ℝ) {L : ℕ} (hL : 2 ≤ L) {α β : ℝ}
    (h1 : limsup (digitFreq 2 x 1) atTop ≤ α)
    (h0 : limsup (wordFreq 2 L x 0) atTop ≤ 1 - β) (hαβ : α < β) :
    asymptoticDiscrepancy x ≤ max (7 / 8 : ℝ) (1 - 2 * (β - α) / ((L : ℝ) - 1)) ∧
      asymptoticDiscrepancy x < 1 := by
  have hLpos : (0 : ℝ) < (L : ℝ) - 1 := by
    have : (2 : ℝ) ≤ L := by exact_mod_cast hL
    linarith
  have htr := transitionDensity_ge_of_digit_and_zeroRun x hL h1 h0
  have hD := asymptoticDiscrepancy_le_transitions x
  have hbound : asymptoticDiscrepancy x ≤ max (7 / 8 : ℝ) (1 - 2 * (β - α) / ((L : ℝ) - 1)) :=
    hD.trans (max_le_max_left _ (by linarith))
  have hpos : (0 : ℝ) < 2 * (β - α) / ((L : ℝ) - 1) := div_pos (by linarith) hLpos
  exact ⟨hbound, hbound.trans_lt (max_lt (by norm_num) (by linarith))⟩

/-! ### Theorem A5.1 Separate-Insufficiency Countermodels -/

/-- Countermodel (a) for Theorem A5.1: `sparseSquareSeries` obeys `limsup f_1 = 0 ≤ α` (for every
`α ≥ 0`), yet `transitionDensity = 0` and `asymptoticDiscrepancy = 1`. -/
theorem a51_countermodel_digitOne_only {α : ℝ} (hα : 0 ≤ α) :
    limsup (digitFreq 2 sparseSquareSeries 1) atTop ≤ α ∧
      transitionDensity sparseSquareSeries = 0 ∧
      asymptoticDiscrepancy sparseSquareSeries = 1 := by
  have h1_zero : Tendsto (digitFreq 2 sparseSquareSeries 1) atTop (𝓝 0) := by
    refine squeeze_zero (fun N => (wordFreq_bounds 2 1 sparseSquareSeries 1 N).1) (fun N => ?_)
      (sparseSquareSeries_tail_tendsto_zero 1)
    unfold digitFreq wordFreq wordCount
    refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg N)
    exact_mod_cast Finset.card_le_card fun n hn => by
      obtain ⟨hnN, hfl⟩ := Finset.mem_filter.mp hn
      refine Finset.mem_filter.mpr ⟨hnN, ?_⟩
      have hnn : 0 ≤ (((2 : ℕ) : ℝ) ^ 1) * shift 2 sparseSquareSeries n :=
        mul_nonneg (by positivity) (Int.fract_nonneg _)
      have hle := Nat.floor_le hnn
      have hfl' : ⌊((2 : ℕ) : ℝ) ^ 1 * shift 2 sparseSquareSeries n⌋₊ = 1 := by
        simpa only [Nat.cast_pow] using hfl
      rw [hfl'] at hle
      norm_num at hle ⊢
      linarith
  have htr_zero : Tendsto (transitionFrequency sparseSquareSeries) atTop (𝓝 0) := by
    refine squeeze_zero (fun N => (frequency_bounds _ _ _ N).1) (fun N => ?_)
      (sparseSquareSeries_tail_tendsto_zero 2)
    unfold transitionFrequency frequency
    refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg N)
    exact_mod_cast Finset.card_le_card fun n hn => by
      obtain ⟨hnN, h1, _⟩ := Finset.mem_filter.mp hn
      exact Finset.mem_filter.mpr ⟨hnN, by norm_num; linarith⟩
  refine ⟨?_, ?_, asymptoticDiscrepancy_eq_one_of_sparseSquare.1⟩
  · rw [h1_zero.limsup_eq]; exact hα
  · unfold transitionDensity; exact htr_zero.liminf_eq

/-- Countermodel (b) for Theorem A5.1: `-sparseSquareSeries` obeys `limsup f_{0^L} = 0 ≤ 1 - β`
(for every `L ≥ 1` and `β ≤ 1`), yet `transitionDensity = 0` and `asymptoticDiscrepancy = 1`. -/
theorem a51_countermodel_zeroRun_only {L : ℕ} (hL : 1 ≤ L) {β : ℝ} (hβ : β ≤ 1) :
    limsup (wordFreq 2 L (-sparseSquareSeries) 0) atTop ≤ 1 - β ∧
      transitionDensity (-sparseSquareSeries) = 0 ∧
      asymptoticDiscrepancy (-sparseSquareSeries) = 1 := by
  have h0_zero : Tendsto (wordFreq 2 L (-sparseSquareSeries) 0) atTop (𝓝 0) := by
    refine squeeze_zero (fun N => (wordFreq_bounds 2 L (-sparseSquareSeries) 0 N).1) (fun N => ?_)
      (sparseSquareSeries_tail_tendsto_zero 1)
    unfold wordFreq wordCount
    refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg N)
    exact_mod_cast Finset.card_le_card fun n hn => by
      obtain ⟨hnN, hfl⟩ := Finset.mem_filter.mp hn
      refine Finset.mem_filter.mpr ⟨hnN, ?_⟩
      have hlt : (2 : ℝ) ^ L * shift 2 (-sparseSquareSeries) n < 1 := by
        exact_mod_cast Nat.floor_eq_zero.mp hfl
      have h2L : (2 : ℝ) ≤ (2 : ℝ) ^ L := by
        calc (2 : ℝ) = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ L := pow_le_pow_right₀ (by norm_num) hL
      have hnn : 0 ≤ shift 2 (-sparseSquareSeries) n := Int.fract_nonneg _
      have hle_half : shift 2 (-sparseSquareSeries) n < 1 / 2 := by
        linarith [mul_le_mul_of_nonneg_right h2L hnn]
      rw [shift_neg_sparseSquareSeries] at hle_half
      norm_num
      linarith
  have htr_zero : Tendsto (transitionFrequency (-sparseSquareSeries)) atTop (𝓝 0) := by
    refine squeeze_zero (fun N => (frequency_bounds _ _ _ N).1) (fun N => ?_)
      (sparseSquareSeries_tail_tendsto_zero 2)
    unfold transitionFrequency frequency
    refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg N)
    exact_mod_cast Finset.card_le_card fun n hn => by
      obtain ⟨hnN, _, h2⟩ := Finset.mem_filter.mp hn
      rw [shift_neg_sparseSquareSeries] at h2
      exact Finset.mem_filter.mpr ⟨hnN, by norm_num; linarith⟩
  refine ⟨?_, ?_, asymptoticDiscrepancy_eq_one_of_sparseSquare.2⟩
  · rw [h0_zero.limsup_eq]; linarith
  · unfold transitionDensity; exact htr_zero.liminf_eq

end TheoremA51

/-! ## Section 6: Theorem A5.2 — Coupled Orbit `3 {2^n y} ≡ {2^n x} (mod 1)` & 3-State Transducer -/

section TheoremA52

/-- The 3-state carry `c_n = ⌊3 · shift 2 y n⌋₊ ∈ {0, 1, 2}` for the coupled orbit `3 y ≡ x (mod 1)`. -/
noncomputable def carry3 (y : ℝ) (n : ℕ) : ℕ :=
  ⌊3 * shift 2 y n⌋₊

theorem carry3_lt_three (y : ℝ) (n : ℕ) : carry3 y n < 3 := by
  unfold carry3
  have hlt : shift 2 y n < 1 := Int.fract_lt_one _
  exact (Nat.floor_lt (mul_nonneg (by norm_num) (Int.fract_nonneg _))).mpr
    (by change (3 : ℝ) * shift 2 y n < ((3 : ℕ) : ℝ); norm_num; linarith)

/-- Exact fractional-part coupling: `3 * shift 2 y n = carry3 y n + shift 2 x n` whenever
`3 * y - x = m` (`m : ℤ`). -/
theorem three_mul_shift_eq_carry3_add {x y : ℝ} {m : ℤ} (hxy : 3 * y - x = m) (n : ℕ) :
    3 * shift 2 y n = (carry3 y n : ℝ) + shift 2 x n := by
  have hfr : Int.fract (3 * shift 2 y n) = shift 2 x n := by
    simp only [shift, Nat.cast_ofNat]
    have hv := Int.fract_add_floor ((2 : ℝ) ^ n * y)
    have hmul : (2 : ℝ) ^ n * x = 3 * ((2 : ℝ) ^ n * y) - (((2 : ℤ) ^ n * m : ℤ) : ℝ) := by
      push_cast; linarith [show (2 : ℝ) ^ n * (3 * y - x) = (2 : ℝ) ^ n * (m : ℝ) by rw [hxy]]
    have he : 3 * Int.fract ((2 : ℝ) ^ n * y) =
        (2 : ℝ) ^ n * x + (((2 : ℤ) ^ n * m - 3 * ⌊(2 : ℝ) ^ n * y⌋ : ℤ) : ℝ) := by
      push_cast at hmul ⊢
      linarith
    rw [he, Int.fract_add_intCast]
  have hnn : 0 ≤ 3 * shift 2 y n := mul_nonneg (by norm_num) (Int.fract_nonneg _)
  rw [← hfr, carry3, natCast_floor_eq_intCast_floor hnn, add_comm]
  exact (Int.fract_add_floor _).symm

/-- **Theorem A4.1 (exact 3-state carry transducer law on real orbits):**
whenever `3 * y - x = m` (`m : ℤ`), every step obeys `2 * c_n + d_x(n) = 3 * d_y(n) + c_{n+1}`. -/
theorem carry3_transducer_step {x y : ℝ} {m : ℤ} (hxy : 3 * y - x = m) (n : ℕ) :
    2 * carry3 y n + wordAt 2 1 x n = 3 * wordAt 2 1 y n + carry3 y (n + 1) := by
  have hstep_real : ∀ z : ℝ, 2 * shift 2 z n = (wordAt 2 1 z n : ℝ) + shift 2 z (n + 1) := by
    intro z
    have hnn : 0 ≤ 2 * shift 2 z n := mul_nonneg (by norm_num) (Int.fract_nonneg _)
    rw [wordAt, pow_one, shift_succ_eq_fract_mul]
    norm_num only [Nat.cast_ofNat]
    rw [natCast_floor_eq_intCast_floor hnn, add_comm]
    exact (Int.fract_add_floor _).symm
  have h1 := three_mul_shift_eq_carry3_add hxy n
  have h2 := three_mul_shift_eq_carry3_add hxy (n + 1)
  have hx := hstep_real x
  have hy := hstep_real y
  have heq : (2 * carry3 y n + wordAt 2 1 x n : ℝ) = (3 * wordAt 2 1 y n + carry3 y (n + 1) : ℝ) := by
    linarith
  exact_mod_cast heq

/-- Deterministic 3-state carry transducer `G_{2,3}` step `(c, d_x) ↦ (d_y, c')`. -/
def g23Next (c : Fin 3) (dx : Fin 2) : Fin 2 × Fin 3 :=
  (⟨(2 * c.val + dx.val) / 3, by omega⟩, ⟨(2 * c.val + dx.val) % 3, by omega⟩)

/-- Every `G_{2,3}` edge satisfies `2 * c + d_x = 3 * d_y + c'`. -/
theorem g23_step_eq (c : Fin 3) (dx : Fin 2) :
    2 * c.val + dx.val = 3 * (g23Next c dx).1.val + (g23Next c dx).2.val := by
  decide +revert

/-- Exact complement automorphism of `G_{2,3}`:
`(c, d_x, d_y, c') ↦ (2 - c, 1 - d_x, 1 - d_y, 2 - c')`. -/
theorem g23_complement_automorphism (c : Fin 3) (dx : Fin 2) :
    let r := g23Next c dx
    let rc := g23Next ⟨2 - c.val, by omega⟩ ⟨1 - dx.val, by omega⟩
    rc.1.val = 1 - r.1.val ∧ rc.2.val = 2 - r.2.val := by
  decide +revert

/-- **Finite 24-path verification of Theorem A4.2(2) on `G_{2,3}`:**
across ALL 3 carry states and ALL 8 length-3 `x`-bit words, whenever the emitted 3-bit `y`-word is
`001` or `110`, we necessarily have `d_x(0) ≠ d_x(1)` (a same-index transition in `x`). -/
theorem g23_word_001_or_110_forces_x_transition (c₀ : Fin 3) (dx₀ dx₁ dx₂ : Fin 2) :
    let s₁ := g23Next c₀ dx₀
    let s₂ := g23Next s₁.2 dx₁
    let s₃ := g23Next s₂.2 dx₂
    ((s₁.1.val = 0 ∧ s₂.1.val = 0 ∧ s₃.1.val = 1) ∨
      (s₁.1.val = 1 ∧ s₂.1.val = 1 ∧ s₃.1.val = 0)) →
    dx₀ ≠ dx₁ := by
  decide +revert

/-- **Pointwise real-orbit transition lift (Theorem A4.2(2)):**
whenever `3 * y - x = m` (`m : ℤ`), every occurrence of `001` (`wordAt = 1`) or `110`
(`wordAt = 6`) in `y` at position `n` forces a transition `1/4 ≤ shift 2 x n < 3/4` at the exact
same index `n`. -/
theorem shift_three_mul_transition_of_001_or_110 {x y : ℝ} {m : ℤ} (hxy : 3 * y - x = m) (n : ℕ)
    (hy : wordAt 2 3 y n = 1 ∨ wordAt 2 3 y n = 6) :
    (1 / 4 : ℝ) ≤ shift 2 x n ∧ shift 2 x n < 3 / 4 := by
  have hcouple := three_mul_shift_eq_carry3_add hxy n
  have hnn : 0 ≤ shift 2 y n := Int.fract_nonneg _
  rcases hy with h1 | h6
  · have hbounds := (Nat.floor_eq_iff (mul_nonneg (by norm_num : (0 : ℝ) ≤ 2 ^ 3) hnn)).mp h1
    have hc : carry3 y n = 0 := by
      unfold carry3
      exact (Nat.floor_eq_iff (by linarith)).mpr (by norm_num at hbounds ⊢; constructor <;> linarith)
    rw [hc] at hcouple
    norm_num at hbounds hcouple
    constructor <;> linarith
  · have hbounds := (Nat.floor_eq_iff (mul_nonneg (by norm_num : (0 : ℝ) ≤ 2 ^ 3) hnn)).mp h6
    have hc : carry3 y n = 2 := by
      unfold carry3
      exact (Nat.floor_eq_iff (by linarith)).mpr (by norm_num at hbounds ⊢; constructor <;> linarith)
    rw [hc] at hcouple
    norm_num at hbounds hcouple
    constructor <;> linarith

/-- Exact integer potential `Φ(u) = 1_{u=00} + 1_{u=11}` on `Fin 4` for the 1-step `00`/`11`
telescoping bridge of Theorem A4.2(3) / A5.2. -/
def a52Potential : Fin 4 → ℤ := ![1, 0, 0, 1]

/-- Exact 8-case coboundary identity on `Fin 8` (verified by `decide`):
`(1_{011} + 1_{100}) - (Φ(suffix w) - Φ(prefix w)) = 1_{001} + 1_{110}`. -/
theorem a52_telescoping_pointwise (w : Fin 8) :
    (if w.val = 3 ∨ w.val = 4 then (1 : ℤ) else 0) +
      ((-a52Potential (wordSuffix (by decide : 0 < 2) (k := 2) w)) -
        (-a52Potential (wordPrefix (by decide : 0 < 2) (k := 2) w))) =
    (if w.val = 1 ∨ w.val = 6 then (1 : ℤ) else 0) := by
  decide +revert

/-- **Theorem A5.2 (exact finite-sample coupled transition inequality):**
for any `x, y : ℝ` with `3 * y - x = m` (`m : ℤ`) and any `N > 0`,
`τ_N(y; 2) - f_{010}(N; y) - f_{101}(N; y) - 1 / N ≤ τ_N(x; 2)` (and hence also with `- 2 / N`). -/
theorem transitionFrequency_coupled_three_ge {x y : ℝ} {m : ℤ} (hxy : 3 * y - x = m)
    {N : ℕ} (hN : 0 < N) :
    transitionFrequency y N - wordFreq 2 3 y 2 N - wordFreq 2 3 y 5 N - 1 / (N : ℝ) ≤
      transitionFrequency x N := by
  have htel := orbit_telescoping_wordFreq_bound (b := 2) (k := 2) (by decide) y hN
    (f := fun w : Fin 8 => if w.val = 1 ∨ w.val = 6 then (1 : ℝ) else 0)
    (g := fun w : Fin 8 => if w.val = 3 ∨ w.val = 4 then (1 : ℝ) else 0)
    (Φ := fun u : Fin 4 => -(a52Potential u : ℝ))
    (M_lo := -1) (M_hi := 0)
    (fun u => by fin_cases u <;> simp [a52Potential])
    (fun w => by
      have h := a52_telescoping_pointwise w
      have hcast :
          (((if w.val = 3 ∨ w.val = 4 then (1 : ℤ) else 0) +
            ((-a52Potential (wordSuffix (by decide : 0 < 2) (k := 2) w)) -
              (-a52Potential (wordPrefix (by decide : 0 < 2) (k := 2) w))) : ℤ) : ℝ) =
          (((if w.val = 1 ∨ w.val = 6 then (1 : ℤ) else 0) : ℤ) : ℝ) := by exact_mod_cast h
      push_cast at hcast
      split_ifs at hcast ⊢ <;> linarith)
  have hlhs :
      ∑ w : Fin 8, wordFreq 2 3 y w.val N * (if w.val = 3 ∨ w.val = 4 then (1 : ℝ) else 0) =
        wordFreq 2 3 y 3 N + wordFreq 2 3 y 4 N := by
    rw [Fin.sum_univ_eight]; simp
  have hrhs :
      ∑ w : Fin 8, wordFreq 2 3 y w.val N * (if w.val = 1 ∨ w.val = 6 then (1 : ℝ) else 0) =
        wordFreq 2 3 y 1 N + wordFreq 2 3 y 6 N := by
    rw [Fin.sum_univ_eight]; simp
  have htr_y : transitionFrequency y N =
      wordFreq 2 3 y 2 N + wordFreq 2 3 y 3 N + wordFreq 2 3 y 4 N + wordFreq 2 3 y 5 N := by
    have hsum := sum_wordFreq_eq_frequency (b := 2) (L := 3) (by decide) y 2 6 N
    have hico : ∑ v ∈ Finset.Ico 2 6, wordFreq 2 3 y v N =
        wordFreq 2 3 y 2 N + wordFreq 2 3 y 3 N + wordFreq 2 3 y 4 N + wordFreq 2 3 y 5 N := by
      have : Finset.Ico 2 6 = {2, 3, 4, 5} := by decide
      rw [this]
      simp [add_assoc]
    rw [hico] at hsum
    unfold transitionFrequency
    norm_num at hsum
    exact hsum.symm
  have hlift : wordFreq 2 3 y 1 N + wordFreq 2 3 y 6 N ≤ transitionFrequency x N := by
    unfold wordFreq wordCount transitionFrequency frequency
    push_cast only [Nat.cast_ofNat]
    rw [← add_div, ← Nat.cast_add]
    refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg N)
    have hdisj : Disjoint
        ((Finset.range N).filter fun n => ⌊(2 : ℝ) ^ 3 * shift 2 y n⌋₊ = 1)
        ((Finset.range N).filter fun n => ⌊(2 : ℝ) ^ 3 * shift 2 y n⌋₊ = 6) := by
      rw [Finset.disjoint_left]
      intro n h1 h6
      have := (Finset.mem_filter.mp h1).2
      have := (Finset.mem_filter.mp h6).2
      omega
    rw [← Finset.card_union_of_disjoint hdisj]
    exact_mod_cast Finset.card_le_card fun n hn => by
      rcases Finset.mem_union.mp hn with h1 | h6
      · obtain ⟨hnN, h⟩ := Finset.mem_filter.mp h1
        have hw : wordAt 2 3 y n = 1 := by
          simpa only [wordAt, Nat.cast_pow] using h
        exact Finset.mem_filter.mpr ⟨hnN, shift_three_mul_transition_of_001_or_110 hxy n (Or.inl hw)⟩
      · obtain ⟨hnN, h⟩ := Finset.mem_filter.mp h6
        have hw : wordAt 2 3 y n = 6 := by
          simpa only [wordAt, Nat.cast_pow] using h
        exact Finset.mem_filter.mpr ⟨hnN, shift_three_mul_transition_of_001_or_110 hxy n (Or.inr hw)⟩
  norm_num only [Nat.reduceAdd, sub_neg_eq_add, zero_add] at htel
  have htel' : wordFreq 2 3 y 3 N + wordFreq 2 3 y 4 N - 1 / (N : ℝ) ≤
      wordFreq 2 3 y 1 N + wordFreq 2 3 y 6 N := by
    calc
      _ = (∑ w : Fin 8, wordFreq 2 3 y w.val N *
          (if w.val = 3 ∨ w.val = 4 then (1 : ℝ) else 0)) - 1 / (N : ℝ) := by rw [hlhs]
      _ ≤ ∑ w : Fin 8, wordFreq 2 3 y w.val N *
          (if w.val = 1 ∨ w.val = 6 then (1 : ℝ) else 0) := htel
      _ = _ := hrhs
  linarith

/-- **Theorem A5.2 (asymptotic transition-density lift):**
if `3 * y - x = m`, `τ₀ ≤ transitionDensity y`, and
`limsup (f_{010}(N; y) + f_{101}(N; y)) ≤ γ`, then `τ₀ - γ ≤ transitionDensity x`. -/
theorem transitionDensity_coupled_three_ge {x y : ℝ} {m : ℤ} (hxy : 3 * y - x = m) {τ₀ γ : ℝ}
    (ht : τ₀ ≤ transitionDensity y)
    (h3 : limsup (fun N => wordFreq 2 3 y 2 N + wordFreq 2 3 y 5 N) atTop ≤ γ) :
    τ₀ - γ ≤ transitionDensity x := by
  have hsum_bdd : IsBoundedUnder (· ≤ ·) atTop
      (fun N => wordFreq 2 3 y 2 N + wordFreq 2 3 y 5 N) :=
    isBoundedUnder_of_eventually_le (a := (2 : ℝ)) (.of_forall fun N => by
      linarith [(wordFreq_bounds 2 3 y 2 N).2, (wordFreq_bounds 2 3 y 5 N).2])
  unfold transitionDensity
  refine (le_liminf_iff (freq_cobounded_ge (shift 2 x) (1 / 4) (3 / 4))
    (freq_bounded_below (shift 2 x) (1 / 4) (3 / 4))).mpr ?_
  intro b hb
  set δ : ℝ := (τ₀ - γ - b) / 3
  have hδ : 0 < δ := by dsimp only [δ]; linarith
  have hev_t := eventually_lt_of_lt_liminf
    (show τ₀ - δ < transitionDensity y by linarith)
    (freq_bounded_below (shift 2 y) (1 / 4) (3 / 4))
  have hev_3 := eventually_lt_of_limsup_lt
    (show limsup (fun N => wordFreq 2 3 y 2 N + wordFreq 2 3 y 5 N) atTop < γ + δ by linarith)
    hsum_bdd
  have hev_err := (tendsto_const_div_atTop_nhds_zero_nat (1 : ℝ)).eventually_lt_const hδ
  filter_upwards [hev_t, hev_3, hev_err, eventually_ge_atTop 1] with N hNt hN3 hErr hNpos
  have hfin := transitionFrequency_coupled_three_ge hxy (by omega : 0 < N)
  change τ₀ - δ < transitionFrequency y N at hNt
  change b < transitionFrequency x N
  linarith [show δ = (τ₀ - γ - b) / 3 from rfl]

/-- **Theorem A5.2 (strict discrepancy bound `D⁺(x; 2) < 1`):**
whenever `3 * y ≡ x (mod 1)`, `τ(y) ≥ τ₀`, and `f_{010}(y) + f_{101}(y) ≤ γ < τ₀`,
we obtain `D⁺(x; 2) ≤ max(7/8, 1 - (τ₀ - γ)) < 1`. -/
theorem asymptoticDiscrepancy_lt_one_of_coupled_three {x y : ℝ} {m : ℤ} (hxy : 3 * y - x = m)
    {τ₀ γ : ℝ} (ht : τ₀ ≤ transitionDensity y)
    (h3 : limsup (fun N => wordFreq 2 3 y 2 N + wordFreq 2 3 y 5 N) atTop ≤ γ)
    (hγ : γ < τ₀) :
    asymptoticDiscrepancy x ≤ max (7 / 8 : ℝ) (1 - (τ₀ - γ)) ∧ asymptoticDiscrepancy x < 1 := by
  have htr := transitionDensity_coupled_three_ge hxy ht h3
  have hbound : asymptoticDiscrepancy x ≤ max (7 / 8 : ℝ) (1 - (τ₀ - γ)) :=
    (asymptoticDiscrepancy_le_transitions x).trans (max_le_max_left _ (by linarith))
  exact ⟨hbound, hbound.trans_lt (max_lt (by norm_num) (by linarith))⟩

/-! ### Theorem A5.2 Separate-Insufficiency Countermodels & Sharp Witness -/

private lemma shift_one_third (n : ℕ) :
    shift 2 (1 / 3 : ℝ) n = if n % 2 = 0 then 1 / 3 else 2 / 3 := by
  induction n with
  | zero =>
    unfold shift
    simp only [pow_zero, one_mul, Nat.zero_mod, ↓reduceIte]
    exact Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩
  | succ n ih =>
    rw [binary_shift_step, ih]
    by_cases h : n % 2 = 0
    · have h1 : (n + 1) % 2 ≠ 0 := by omega
      simp [h, h1]; norm_num
    · have h1 : (n + 1) % 2 = 0 := by omega
      simp [h, h1]; norm_num

private lemma tendsto_transitionFrequency_zero : Tendsto (transitionFrequency 0) atTop (𝓝 0) := by
  refine (tendsto_congr' (.of_forall fun N => ?_)).mpr tendsto_const_nhds
  unfold transitionFrequency frequency
  have hf : (Finset.range N).filter (fun i => (1 / 4 : ℝ) ≤ shift 2 0 i ∧
      shift 2 0 i < 3 / 4) = ∅ := by
    ext i
    simp [shift]
    norm_num
  rw [hf]
  simp

private lemma asymptoticDiscrepancy_zero : asymptoticDiscrepancy 0 = 1 := by
  have hle : asymptoticDiscrepancy 0 ≤ 1 :=
    limsup_le_of_le (isCoboundedUnder_le_of_le _ fun N => (discrepancy_bounds 0 N).1)
      (.of_forall fun N => (discrepancy_bounds 0 N).2)
  have hge : ¬ asymptoticDiscrepancy 0 < 1 := by
    rw [discrepancy_lt_one_iff_transitions]
    unfold transitionDensity
    rw [tendsto_transitionFrequency_zero.liminf_eq]
    exact lt_irrefl 0
  linarith

/-- Countermodel (a) for Theorem A5.2 (`GF-73` 3-torsion trap): `y = 1/3, x = 0` obeys
`3 * y - x = 1 ∈ ℤ` and `transitionDensity y = 1 ≥ τ₀` (for every `τ₀ ≤ 1`), yet
`transitionDensity x = 0` and `asymptoticDiscrepancy x = 1`. -/
theorem a52_countermodel_y_trans_only {τ₀ : ℝ} (hτ : τ₀ ≤ 1) :
    3 * (1 / 3 : ℝ) - 0 = (1 : ℤ) ∧
      τ₀ ≤ transitionDensity (1 / 3 : ℝ) ∧
      transitionDensity 0 = 0 ∧
      asymptoticDiscrepancy 0 = 1 := by
  have htr_one : ∀ N ≥ 1, transitionFrequency (1 / 3 : ℝ) N = 1 := by
    intro N hN
    unfold transitionFrequency frequency
    have hfilt : (Finset.range N).filter
        (fun i => (1 / 4 : ℝ) ≤ shift 2 (1 / 3 : ℝ) i ∧ shift 2 (1 / 3 : ℝ) i < 3 / 4) =
        Finset.range N := by
      ext i
      simp only [Finset.mem_filter, and_iff_left_iff_imp]
      intro _
      rw [shift_one_third i]
      split_ifs <;> norm_num
    rw [hfilt, Finset.card_range, div_self (by exact_mod_cast (show N ≠ 0 by omega))]
  have ht1 : Tendsto (transitionFrequency (1 / 3 : ℝ)) atTop (𝓝 1) := by
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with N hN
    exact (htr_one N hN).symm
  refine ⟨by norm_num, ?_, ?_, asymptoticDiscrepancy_zero⟩
  · unfold transitionDensity; rw [ht1.liminf_eq]; exact hτ
  · unfold transitionDensity; exact tendsto_transitionFrequency_zero.liminf_eq

/-- Countermodel (b) for Theorem A5.2: `y = 0, x = 0` obeys `3 * y - x = 0 ∈ ℤ` and
`limsup (f_{010}(y) + f_{101}(y)) = 0 ≤ γ` (for every `γ ≥ 0`), yet `transitionDensity x = 0` and
`asymptoticDiscrepancy x = 1`. -/
theorem a52_countermodel_torsion_only {γ : ℝ} (hγ : 0 ≤ γ) :
    3 * (0 : ℝ) - 0 = (0 : ℤ) ∧
      limsup (fun N => wordFreq 2 3 0 2 N + wordFreq 2 3 0 5 N) atTop ≤ γ ∧
      transitionDensity 0 = 0 ∧
      asymptoticDiscrepancy 0 = 1 := by
  have hz : ∀ v : ℕ, 1 ≤ v → ∀ N, wordFreq 2 3 0 v N = 0 := by
    intro v hv N
    unfold wordFreq wordCount
    simp [shift, show 0 ≠ v by omega]
  have ht : Tendsto (fun N => wordFreq 2 3 0 2 N + wordFreq 2 3 0 5 N) atTop (𝓝 0) := by
    simp [hz 2 (by decide), hz 5 (by decide)]
  refine ⟨by norm_num, ?_, ?_, asymptoticDiscrepancy_zero⟩
  · rw [ht.limsup_eq]; exact hγ
  · unfold transitionDensity; exact tendsto_transitionFrequency_zero.liminf_eq

private lemma shift_one_fifth (n : ℕ) :
    shift 2 (1 / 5 : ℝ) n =
      match n % 4 with
      | 0 => 1 / 5
      | 1 => 2 / 5
      | 2 => 4 / 5
      | _ => 3 / 5 := by
  induction n with
  | zero =>
    unfold shift; simp only [pow_zero, one_mul, Nat.zero_mod]
    exact Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩
  | succ n ih =>
    rw [binary_shift_step, ih, show (n + 1) % 4 = (n % 4 + 1) % 4 by omega]
    rcases (show n % 4 = 0 ∨ n % 4 = 1 ∨ n % 4 = 2 ∨ n % 4 = 3 by omega) with h | h | h | h <;>
      rw [h] <;> norm_num

private lemma shift_three_fifths (n : ℕ) :
    shift 2 (3 / 5 : ℝ) n =
      match n % 4 with
      | 0 => 3 / 5
      | 1 => 1 / 5
      | 2 => 2 / 5
      | _ => 4 / 5 := by
  induction n with
  | zero =>
    unfold shift; simp only [pow_zero, one_mul, Nat.zero_mod]
    exact Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩
  | succ n ih =>
    rw [binary_shift_step, ih, show (n + 1) % 4 = (n % 4 + 1) % 4 by omega]
    rcases (show n % 4 = 0 ∨ n % 4 = 1 ∨ n % 4 = 2 ∨ n % 4 = 3 by omega) with h | h | h | h <;>
      rw [h] <;> norm_num

/-- **Sharpness witness for Theorem A5.2:** `y = 1/5 = (0011)^∞`, `x = 3/5 = (1001)^∞` satisfy
`3 * y - x = 0`, `f_{010}(y) = f_{101}(y) = 0`, and `τ(y) = τ(x) = 1/2` (zero slack). -/
theorem a52_sharp_witness_one_fifth :
    3 * (1 / 5 : ℝ) - 3 / 5 = (0 : ℤ) ∧
      (∀ N, wordFreq 2 3 (1 / 5 : ℝ) 2 N = 0 ∧ wordFreq 2 3 (1 / 5 : ℝ) 5 N = 0) ∧
      Tendsto (transitionFrequency (1 / 5 : ℝ)) atTop (𝓝 (1 / 2)) ∧
      Tendsto (transitionFrequency (3 / 5 : ℝ)) atTop (𝓝 (1 / 2)) := by
  have hno : ∀ N, wordFreq 2 3 (1 / 5 : ℝ) 2 N = 0 ∧ wordFreq 2 3 (1 / 5 : ℝ) 5 N = 0 := by
    intro N
    have hv : ∀ v : ℕ, (v = 2 ∨ v = 5) → wordFreq 2 3 (1 / 5 : ℝ) v N = 0 := by
      intro v hv
      unfold wordFreq wordCount
      push_cast only [Nat.cast_ofNat]
      have hf : (Finset.range N).filter (fun n => ⌊(2 : ℝ) ^ 3 * shift 2 (1 / 5 : ℝ) n⌋₊ = v) = ∅ := by
        ext n
        simp only [Finset.mem_filter, Finset.notMem_empty, iff_false, not_and]
        intro _ hfl
        have hnn : 0 ≤ (2 : ℝ) ^ 3 * shift 2 (1 / 5 : ℝ) n :=
          mul_nonneg (by positivity) (Int.fract_nonneg _)
        have hf_bounds := (Nat.floor_eq_iff hnn).mp hfl
        rw [shift_one_fifth n] at hf_bounds
        rcases (show n % 4 = 0 ∨ n % 4 = 1 ∨ n % 4 = 2 ∨ n % 4 = 3 by omega) with h | h | h | h <;>
          rw [h] at hf_bounds <;>
          rcases hv with rfl | rfl <;> norm_num at hf_bounds
      rw [hf]; simp
    exact ⟨hv 2 (Or.inl rfl), hv 5 (Or.inr rfl)⟩
  have hper : ∀ (z : ℝ) (P : ℕ → Prop) [DecidablePred P],
      (∀ n, ((1 / 4 : ℝ) ≤ shift 2 z n ∧ shift 2 z n < 3 / 4) ↔ P (n % 4)) →
      ((Finset.range 4).filter P).card = 2 →
      Tendsto (transitionFrequency z) atTop (𝓝 (1 / 2)) := by
    intro z P _ hP hP2
    have hcount : ∀ N, 2 * (N / 4) ≤
        ((Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 z n ∧ shift 2 z n < 3 / 4).card ∧
        ((Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 z n ∧ shift 2 z n < 3 / 4).card ≤
          2 * (N / 4) + 3 := by
      intro N
      set S := (Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 z n ∧ shift 2 z n < 3 / 4
      set B := (Finset.range (N / 4)).biUnion fun q => ((Finset.range 4).filter P).image (fun r => 4 * q + r)
      have hB_card : B.card = 2 * (N / 4) := by
        rw [Finset.card_biUnion]
        · have h1 : ∀ q, (((Finset.range 4).filter P).image (fun r => 4 * q + r)).card = 2 := by
            intro q
            rw [Finset.card_image_of_injective _ (fun a b h => by omega), hP2]
          simpa only [h1, Finset.sum_const, Finset.card_range, smul_eq_mul] using
            (mul_comm (N / 4) 2)
        · intro q₁ _ q₂ _ hne
          change Disjoint _ _
          rw [Finset.disjoint_left]
          intro n hn₁ hn₂
          obtain ⟨r₁, hr₁, rfl⟩ := Finset.mem_image.mp hn₁
          obtain ⟨r₂, hr₂, heq⟩ := Finset.mem_image.mp hn₂
          have := Finset.mem_range.mp (Finset.mem_filter.mp hr₁).1
          have := Finset.mem_range.mp (Finset.mem_filter.mp hr₂).1
          omega
      have hB_sub : B ⊆ S := by
        intro n hn
        obtain ⟨q, hq, hnr⟩ := Finset.mem_biUnion.mp hn
        obtain ⟨r, hr, rfl⟩ := Finset.mem_image.mp hnr
        have hq' := Finset.mem_range.mp hq
        obtain ⟨hr4, hPr⟩ := Finset.mem_filter.mp hr
        have hr4' := Finset.mem_range.mp hr4
        refine Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), ?_⟩
        rw [hP, show (4 * q + r) % 4 = r by omega]
        exact hPr
      have hS_sub : S ⊆ B ∪ Finset.Ico (4 * (N / 4)) N := by
        intro n hn
        obtain ⟨hnN, htr⟩ := Finset.mem_filter.mp hn
        have hn' := Finset.mem_range.mp hnN
        by_cases hlt : n < 4 * (N / 4)
        · refine Finset.mem_union_left _ (Finset.mem_biUnion.mpr ⟨n / 4, Finset.mem_range.mpr (by omega), ?_⟩)
          refine Finset.mem_image.mpr ⟨n % 4, Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), ?_⟩, by omega⟩
          exact (hP n).mp htr
        · exact Finset.mem_union_right _ (Finset.mem_Ico.mpr ⟨by omega, hn'⟩)
      refine ⟨hB_card ▸ Finset.card_le_card hB_sub, ?_⟩
      calc S.card ≤ (B ∪ Finset.Ico (4 * (N / 4)) N).card := Finset.card_le_card hS_sub
        _ ≤ B.card + (Finset.Ico (4 * (N / 4)) N).card := Finset.card_union_le _ _
        _ ≤ 2 * (N / 4) + 3 := by rw [hB_card, Nat.card_Ico]; omega
    rw [Metric.tendsto_atTop]
    intro ε hε
    obtain ⟨K, hK⟩ := exists_nat_gt (6 / ε)
    refine ⟨max K 1, fun N hN => ?_⟩
    have hN1 : 1 ≤ N := le_trans (le_max_right K 1) hN
    have hNr : (0 : ℝ) < N := by exact_mod_cast hN1
    have hNK : (K : ℝ) ≤ N := by exact_mod_cast (le_trans (le_max_left K 1) hN)
    have h6 : 6 / (N : ℝ) < ε := by
      rw [div_lt_iff₀ hNr]
      have := (div_lt_iff₀ hε).mp hK
      nlinarith
    obtain ⟨hlo, hhi⟩ := hcount N
    have hlo' : (2 * ((N / 4 : ℕ) : ℝ)) ≤
        (((Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 z n ∧ shift 2 z n < 3 / 4).card : ℝ) := by
      exact_mod_cast hlo
    have hhi' : (((Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 z n ∧ shift 2 z n < 3 / 4).card : ℝ) ≤
        2 * ((N / 4 : ℕ) : ℝ) + 3 := by exact_mod_cast hhi
    have hq1 : (N : ℝ) - 3 ≤ 4 * ((N / 4 : ℕ) : ℝ) := by
      have hNle : (N : ℝ) ≤ 4 * ((N / 4 : ℕ) : ℝ) + 3 := by
        exact_mod_cast (show N ≤ 4 * (N / 4) + 3 by omega)
      linarith
    have hq2 : 4 * ((N / 4 : ℕ) : ℝ) ≤ N := by
      exact_mod_cast (by omega : 4 * (N / 4) ≤ N)
    rw [Real.dist_eq, abs_lt]
    unfold transitionFrequency frequency
    constructor
    · have : (1 / 2 : ℝ) - 6 / (N : ℝ) <
          (((Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 z n ∧ shift 2 z n < 3 / 4).card : ℝ) / (N : ℝ) := by
        rw [lt_div_iff₀ hNr, sub_mul, div_mul_cancel₀ _ hNr.ne']
        linarith
      linarith
    · have : (((Finset.range N).filter fun n => (1 / 4 : ℝ) ≤ shift 2 z n ∧ shift 2 z n < 3 / 4).card : ℝ) / (N : ℝ) <
          (1 / 2 : ℝ) + 6 / (N : ℝ) := by
        rw [div_lt_iff₀ hNr, add_mul, div_mul_cancel₀ _ hNr.ne']
        linarith
      linarith
  refine ⟨by norm_num, hno, ?_, ?_⟩
  · refine hper (1 / 5 : ℝ) (fun r => r = 1 ∨ r = 3) (fun n => ?_) (by decide)
    rw [shift_one_fifth n]
    rcases (show n % 4 = 0 ∨ n % 4 = 1 ∨ n % 4 = 2 ∨ n % 4 = 3 by omega) with h | h | h | h <;>
      rw [h] <;> norm_num
  · refine hper (3 / 5 : ℝ) (fun r => r = 0 ∨ r = 2) (fun n => ?_) (by decide)
    rw [shift_three_fifths n]
    rcases (show n % 4 = 0 ∨ n % 4 = 1 ∨ n % 4 = 2 ∨ n % 4 = 3 by omega) with h | h | h | h <;>
      rw [h] <;> norm_num

end TheoremA52

/-! ## Section 7: Priority #6 — `E*(4)` Elementary Carry-Transfer Deduction (`audit-e-star-4.md`) -/

section EStarFourTransfer

/-- Distinct-prime counting function `ω(n) = #{p prime : p ∣ n}`. -/
def omegaDistinct (n : ℕ) : ℕ := (Nat.primeFactors n).card

/-- `E*(4) = ∑_{m ≥ 1} 2^{ω(m)} / 4^m`. -/
noncomputable def EStarFour : ℝ :=
  ∑' m : ℕ, if m = 0 then 0 else (2 : ℝ) ^ omegaDistinct m / (4 : ℝ) ^ m

/-- Base-`b` simple normality: every digit `d < b` has asymptotic frequency `1 / b`. -/
def SimplyNormalIn (b : ℕ) (x : ℝ) : Prop :=
  ∀ d : ℕ, d < b →
    Tendsto (fun N : ℕ => SimpleNormalityKernel.digitFreq b x d N) atTop (𝓝 ((1 : ℝ) / b))

/-- `GF-51` C3.1 (`PUB(C)`): pairwise collision upper bound with absolute constant `Ctri`. -/
def PubC (Ctri : ℝ) : Prop :=
  0 ≤ Ctri ∧ ∀ᶠ x : ℕ in atTop,
    let L := Real.log (Real.log (x : ℝ))
    let Icard := x - x / 2
    ∀ d d' : ℕ, 1 ≤ d ∧ d < d' ∧ (d' : ℝ) ≤ Real.sqrt L →
      (((Finset.Ioc (x / 2) x).filter fun n =>
          omegaDistinct (n + d) - omegaDistinct n = 2 * d ∧
          omegaDistinct (n + d') - omegaDistinct n = 2 * d').card : ℝ) ≤
        Ctri * (Icard : ℝ) / L

/-- Isolated formal external hypothesis slot for Tao–Teräväinen (`arXiv:2512.01739v2`,
Theorem 3.1(ii)): ordinary shift-averaged collision intensity `cStar` along a natural-density-one
set `G` of dyadic exponents. -/
def AveragedCollision (cStar : ℝ) : Prop :=
  ∃ G : Set ℕ,
    (Tendsto (fun J : ℕ =>
        ((@Finset.filter ℕ (· ∈ G) (fun j => Classical.propDecidable (j ∈ G))
          (Finset.range J)).card : ℝ) / (J : ℝ)) atTop (𝓝 1)) ∧
    Tendsto (fun j : ℕ =>
      let x : ℕ := 2 ^ j
      let L := Real.log (Real.log (x : ℝ))
      let H := Nat.floor (Real.sqrt L)
      (((Finset.Ioc (x / 2) x).card : ℝ)⁻¹) *
        ∑ d ∈ Finset.Icc 1 H,
          (((Finset.Ioc (x / 2) x).filter fun n =>
            omegaDistinct (n + d) - omegaDistinct n = 2 * d).card : ℝ))
      (atTop ⊓ principal G) (𝓝 cStar)

/-- `GF-41` Theorem 4.1(a): on prefix length `N ≥ 2`, the binary frequency of digit `1` in `E*(4)`
equals `1/2 - K(N) / N` up to `O(log N / N)`. -/
def PrefixIdentity (K : ℕ → ℝ) : Prop :=
  ∃ C : ℝ, ∀ N : ℕ, 2 ≤ N →
    |SimpleNormalityKernel.digitFreq 2 EStarFour 1 N - (1 / 2 - K N / (N : ℝ))| ≤
      C * Real.log (N : ℝ) / (N : ℝ)

/-- Arrival multiplicity `r_q = #{n ≤ q : ω(n) ≤ 2 n ∧ 2 n - ω(n) = q}`. -/
def arrival (q : ℕ) : ℕ :=
  ((Finset.range (q + 1)).filter fun n =>
    omegaDistinct n ≤ 2 * n ∧ 2 * n - omegaDistinct n = q).card

/-- Floor-recurrence carry bound of `GF-41`: twice the carry sum `K(N)` dominates the total
positive excess `∑_{1 ≤ q ≤ N} (r_q - 1)₊` (encoded in `ℕ` by truncated subtraction `arrival q - 1`)
up to `log N`. -/
def ExcessToCarry (K : ℕ → ℝ) : Prop :=
  ∀ N : ℕ, 2 ≤ N →
    (∑ q ∈ Finset.Icc 1 N, ((arrival q - 1 : ℕ) : ℝ)) ≤ 2 * K N + Real.log (N : ℝ)

/-- Pure combinatorial arrival-multiplicity lemma: `⌊r / 2⌋ ≥ (r - 1)₊ / 2` for every `r : ℕ`. -/
theorem floor_half_ge_posPart_sub_one_div_two (r : ℕ) :
    max ((r : ℝ) - 1) 0 / 2 ≤ ((r / 2 : ℕ) : ℝ) ∧
      ((r - 1 : ℕ) : ℝ) / 2 ≤ ((r / 2 : ℕ) : ℝ) := by
  have hnat : r - 1 ≤ 2 * (r / 2) := by omega
  have hcast : ((r - 1 : ℕ) : ℝ) ≤ 2 * ((r / 2 : ℕ) : ℝ) := by exact_mod_cast hnat
  have hmax : max ((r : ℝ) - 1) 0 = ((r - 1 : ℕ) : ℝ) := by
    rcases r with _ | r
    · simp
    · rw [Nat.add_sub_cancel]
      have : (0 : ℝ) ≤ (r : ℝ) := Nat.cast_nonneg r
      rw [Nat.cast_succ, add_sub_cancel_right, max_eq_left this]
  rw [hmax]
  constructor <;> linarith

/-- Finite Cauchy–Schwarz second-moment inequality: for any nonnegative `Y` on a finite set `s`,
`(∑_{a ∈ s} Y a)^2 ≤ #{a ∈ s : Y a > 0} · ∑_{a ∈ s} (Y a)^2`. -/
theorem sum_sq_le_pos_card_mul_sum_sq {α : Type*} (s : Finset α) (Y : α → ℝ)
    (hY : ∀ a ∈ s, 0 ≤ Y a) :
    (∑ a ∈ s, Y a) ^ 2 ≤
      ((s.filter fun a => 0 < Y a).card : ℝ) * ∑ a ∈ s, (Y a) ^ 2 := by
  set sp := s.filter fun a => 0 < Y a
  have hsum1 : ∑ a ∈ s, Y a = ∑ a ∈ sp, (1 : ℝ) * Y a := by
    simp only [one_mul, sp]
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl fun a ha => ?_
    by_cases hpos : 0 < Y a
    · simp [hpos]
    · have hz : Y a = 0 := le_antisymm (le_of_not_gt hpos) (hY a ha)
      simp [hz]
  have hsum2 : ∑ a ∈ sp, (Y a) ^ 2 ≤ ∑ a ∈ s, (Y a) ^ 2 :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _) (fun a _ _ => sq_nonneg _)
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq sp (fun _ => (1 : ℝ)) Y
  have hones : ∑ _a ∈ sp, (1 : ℝ) ^ 2 = (sp.card : ℝ) := by
    simp
  rw [hsum1]
  calc (∑ a ∈ sp, (1 : ℝ) * Y a) ^ 2
      ≤ (∑ _a ∈ sp, (1 : ℝ) ^ 2) * ∑ a ∈ sp, (Y a) ^ 2 := hcs
    _ = (sp.card : ℝ) * ∑ a ∈ sp, (Y a) ^ 2 := by rw [hones]
    _ ≤ (sp.card : ℝ) * ∑ a ∈ s, (Y a) ^ 2 :=
        mul_le_mul_of_nonneg_left hsum2 (Nat.cast_nonneg _)

/-- **Paley–Zygmund / Cauchy–Schwarz Second-Moment Lower Bound:**
`Pr_s(Y > 0) ≥ (E_s[Y])^2 / E_s[Y^2]` for every nonnegative `Y` on a nonempty finite set `s`. -/
theorem second_moment_pos_prob_ge {α : Type*} (s : Finset α) (Y : α → ℝ)
    (hY : ∀ a ∈ s, 0 ≤ Y a) (hs : 0 < s.card)
    (hE2 : 0 < (∑ a ∈ s, (Y a) ^ 2) / (s.card : ℝ)) :
    ((∑ a ∈ s, Y a) / (s.card : ℝ)) ^ 2 / ((∑ a ∈ s, (Y a) ^ 2) / (s.card : ℝ)) ≤
      ((s.filter fun a => 0 < Y a).card : ℝ) / (s.card : ℝ) := by
  have hsr : (0 : ℝ) < s.card := by exact_mod_cast hs
  rw [div_le_iff₀ hE2]
  have hcs := sum_sq_le_pos_card_mul_sum_sq s Y hY
  have hmul := div_le_div_of_nonneg_right hcs (sq_nonneg (s.card : ℝ))
  have hrew : (((s.filter fun a => 0 < Y a).card : ℝ) * ∑ a ∈ s, (Y a) ^ 2) / (s.card : ℝ) ^ 2 =
      (((s.filter fun a => 0 < Y a).card : ℝ) / (s.card : ℝ)) *
        ((∑ a ∈ s, (Y a) ^ 2) / (s.card : ℝ)) := by
    field_simp [hsr.ne']
  rw [hrew] at hmul
  rw [div_pow]
  exact hmul

/-- Every natural number `n` satisfies `ω(n) ≤ n`. -/
theorem omegaDistinct_le_self (n : ℕ) : omegaDistinct n ≤ n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [omegaDistinct]
  · unfold omegaDistinct
    have hsub : n.primeFactors ⊆ Finset.Icc 1 n := by
      intro p hp
      obtain ⟨hprime, hdvd, _⟩ := Nat.mem_primeFactors.mp hp
      exact Finset.mem_Icc.mpr ⟨hprime.one_le, Nat.le_of_dvd hn hdvd⟩
    calc n.primeFactors.card ≤ (Finset.Icc 1 n).card := Finset.card_le_card hsub
      _ = n := by rw [Nat.card_Icc]; omega

/-- Elementary pairing identity on any finite set `A : Finset ℕ`:
`A.card ^ 2 = A.card + 2 * #{(d, d') ∈ A × A : d < d'}`. -/
private lemma card_sq_eq_card_add_two_mul_lt (A : Finset ℕ) :
    A.card ^ 2 = A.card + 2 * ((A ×ˢ A).filter fun p => p.1 < p.2).card := by
  let S_eq := (A ×ˢ A).filter fun p => p.1 = p.2
  let S_lt := (A ×ˢ A).filter fun p => p.1 < p.2
  let S_gt := (A ×ˢ A).filter fun p => p.2 < p.1
  have hcard_eq : S_eq.card = A.card := by
    refine Finset.card_bij (fun p _ => p.1) ?_ ?_ ?_
    · intro p hp; exact (Finset.mem_product.mp (Finset.mem_filter.mp hp).1).1
    · intro p₁ hp₁ p₂ hp₂ h
      have h1 := (Finset.mem_filter.mp hp₁).2
      have h2 := (Finset.mem_filter.mp hp₂).2
      exact Prod.ext h (by omega)
    · intro a ha
      exact ⟨(a, a), Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨ha, ha⟩, rfl⟩, rfl⟩
  have hcard_gt : S_gt.card = S_lt.card := by
    refine Finset.card_bij (fun p _ => (p.2, p.1)) ?_ ?_ ?_
    · intro p hp
      obtain ⟨hmem, hlt⟩ := Finset.mem_filter.mp hp
      obtain ⟨h1, h2⟩ := Finset.mem_product.mp hmem
      exact Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨h2, h1⟩, hlt⟩
    · intro p₁ _ p₂ _ h
      exact Prod.ext (congrArg Prod.snd h) (congrArg Prod.fst h)
    · intro p hp
      obtain ⟨hmem, hlt⟩ := Finset.mem_filter.mp hp
      obtain ⟨h1, h2⟩ := Finset.mem_product.mp hmem
      exact ⟨(p.2, p.1), Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨h2, h1⟩, hlt⟩, rfl⟩
  have hd1 : Disjoint S_eq S_lt := by
    rw [Finset.disjoint_left]; intro p h1 h2
    have := (Finset.mem_filter.mp h1).2; have := (Finset.mem_filter.mp h2).2; omega
  have hd2 : Disjoint (S_eq ∪ S_lt) S_gt := by
    rw [Finset.disjoint_left]; intro p h1 h2
    have hgt := (Finset.mem_filter.mp h2).2
    rcases Finset.mem_union.mp h1 with ha | hb
    · have := (Finset.mem_filter.mp ha).2; omega
    · have := (Finset.mem_filter.mp hb).2; omega
  have hunion : (S_eq ∪ S_lt) ∪ S_gt = A ×ˢ A := by
    ext ⟨a, b⟩
    simp only [S_eq, S_lt, S_gt, Finset.mem_union, Finset.mem_filter]
    constructor
    · rintro ((⟨h, _⟩ | ⟨h, _⟩) | ⟨h, _⟩) <;> exact h
    · intro h
      rcases lt_trichotomy a b with hlt | heq | hgt
      · exact Or.inl (Or.inr ⟨h, hlt⟩)
      · exact Or.inl (Or.inl ⟨h, heq⟩)
      · exact Or.inr ⟨h, hgt⟩
  have htot := Finset.card_union_of_disjoint hd2
  rw [Finset.card_union_of_disjoint hd1, hunion, Finset.card_product, hcard_eq, hcard_gt] at htot
  change A.card ^ 2 = A.card + 2 * S_lt.card
  rw [sq]
  omega

/-- Counting strictly ordered pairs in `Finset.Icc 1 H`: `2 * #{1 ≤ d < d' ≤ H} ≤ H ^ 2`. -/
private lemma two_mul_ordered_pairs_Icc_le_sq (H : ℕ) :
    2 * (((Finset.Icc 1 H) ×ˢ (Finset.Icc 1 H)).filter fun p => p.1 < p.2).card ≤ H ^ 2 := by
  have h := card_sq_eq_card_add_two_mul_lt (Finset.Icc 1 H)
  rw [Nat.card_Icc] at h
  have : H + 1 - 1 = H := by omega
  rw [this] at h
  omega

/-- Collision-to-excess injection: every `n ∈ (x/2, x]` admitting a forward collision `n + d`
(`d ≥ 1`, `ω(n + d) - ω(n) = 2 d`) lies strictly below the maximum arrival in its column
`q = 2n - ω(n) ∈ [1, 2x]`, hence the count of such `n` is bounded by `∑_{q=1}^{2x} (arrival q - 1)`. -/
private lemma pos_collision_card_le_sum_excess (x H : ℕ) :
    (((Finset.Ioc (x / 2) x).filter fun n =>
        0 < ((Finset.Icc 1 H).filter fun d => omegaDistinct (n + d) - omegaDistinct n = 2 * d).card).card) ≤
      ∑ q ∈ Finset.Icc 1 (2 * x), (arrival q - 1) := by
  let S := (Finset.Ioc (x / 2) x).filter fun n =>
    0 < ((Finset.Icc 1 H).filter fun d => omegaDistinct (n + d) - omegaDistinct n = 2 * d).card
  let col : ℕ → ℕ := fun n => 2 * n - omegaDistinct n
  have hmaps : ∀ n ∈ S, col n ∈ Finset.Icc 1 (2 * x) := by
    intro n hn
    obtain ⟨hnI, _⟩ := Finset.mem_filter.mp hn
    obtain ⟨hn_lo, hn_hi⟩ := Finset.mem_Ioc.mp hnI
    have hω := omegaDistinct_le_self n
    refine Finset.mem_Icc.mpr ⟨?_, ?_⟩
    · dsimp only [col]; omega
    · dsimp only [col]; omega
  rw [Finset.card_eq_sum_card_fiberwise hmaps]
  refine Finset.sum_le_sum fun q _ => ?_
  set Fq := S.filter fun n => col n = q
  by_cases hne : Fq.Nonempty
  · let Aq := (Finset.range (q + 1)).filter fun m =>
      omegaDistinct m ≤ 2 * m ∧ 2 * m - omegaDistinct m = q
    have hFq_sub_Aq : ∀ n ∈ Fq, n ∈ Aq ∧ ∃ m ∈ Aq, n < m := by
      intro n hn
      obtain ⟨hnS, hcol⟩ := Finset.mem_filter.mp hn
      obtain ⟨hnI, hpos⟩ := Finset.mem_filter.mp hnS
      obtain ⟨d, hd⟩ := Finset.card_pos.mp hpos
      obtain ⟨hdI, hdiff⟩ := Finset.mem_filter.mp hd
      obtain ⟨hd1, _⟩ := Finset.mem_Icc.mp hdI
      have hωn := omegaDistinct_le_self n
      have hωnd := omegaDistinct_le_self (n + d)
      have hω_eq : omegaDistinct (n + d) = omegaDistinct n + 2 * d := by omega
      have hcol_nd : 2 * (n + d) - omegaDistinct (n + d) = q := by
        dsimp only [col] at hcol
        omega
      have hn_mem : n ∈ Aq :=
        Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by dsimp only [col] at hcol; omega),
          by omega, hcol⟩
      have hnd_mem : n + d ∈ Aq :=
        Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), by omega, hcol_nd⟩
      exact ⟨hn_mem, n + d, hnd_mem, by omega⟩
    obtain ⟨n₀, hn₀⟩ := hne
    have hAq_ne : Aq.Nonempty := ⟨n₀, (hFq_sub_Aq n₀ hn₀).1⟩
    let mmax := Aq.max' hAq_ne
    have hsub : Fq ⊆ Aq.erase mmax := by
      intro n hn
      obtain ⟨hn_mem, m, hm_mem, hnm⟩ := hFq_sub_Aq n hn
      have hm_le : m ≤ mmax := Finset.le_max' Aq m hm_mem
      exact Finset.mem_erase.mpr ⟨by omega, hn_mem⟩
    have herase : (Aq.erase mmax).card = Aq.card - 1 :=
      Finset.card_erase_of_mem (Finset.max'_mem Aq hAq_ne)
    exact (Finset.card_le_card hsub).trans_eq herase
  · rw [Finset.not_nonempty_iff_eq_empty.mp hne, Finset.card_empty]
    exact Nat.zero_le _

/-- Elementary quadratic-vs-exponential bound: `k ^ 2 ≤ 2 ^ (k + 1)` for every `k : ℕ`. -/
private lemma sq_le_two_pow_succ (k : ℕ) : k ^ 2 ≤ 2 ^ (k + 1) := by
  induction k with
  | zero => norm_num
  | succ k ih =>
    rcases k with _ | _ | _ | k
    · norm_num
    · norm_num
    · norm_num
    · have hk : 2 * (k + 3) + 1 ≤ (k + 3) ^ 2 := by
        calc
          2 * (k + 3) + 1 ≤ (2 * (k + 3) + 1) + (k * k + 4 * k + 2) :=
            Nat.le_add_right _ _
          _ = (k + 3) ^ 2 := by ring
      calc (k + 4) ^ 2 = (k + 3) ^ 2 + (2 * (k + 3) + 1) := by ring
        _ ≤ 2 * (k + 3) ^ 2 := by omega
        _ ≤ 2 * 2 ^ (k + 3 + 1) := Nat.mul_le_mul_left 2 ih
        _ = 2 ^ (k + 4 + 1) := (pow_succ' 2 (k + 3 + 1)).symm

/-- `log (2 ^ (j + 1)) / 2 ^ (j + 1) → 0` as `j → ∞`. -/
private lemma tendsto_log_two_pow_div_two_pow :
    Tendsto (fun j : ℕ => Real.log ((2 ^ (j + 1) : ℕ) : ℝ) / ((2 ^ (j + 1) : ℕ) : ℝ))
      atTop (𝓝 0) := by
  refine squeeze_zero (fun j => ?_) (fun j => ?_)
    ((tendsto_const_div_atTop_nhds_zero_nat (2 * Real.log 2)).comp (tendsto_add_atTop_nat 1))
  · exact div_nonneg (Real.log_nonneg (by
      have : 1 ≤ 2 ^ (j + 1) := Nat.one_le_pow _ _ (by decide)
      exact_mod_cast this)) (Nat.cast_nonneg _)
  · simp only [Function.comp_apply, Nat.cast_pow, Nat.cast_ofNat, Real.log_pow]
    have hlog2 : 0 ≤ Real.log 2 := Real.log_nonneg (by norm_num)
    have hj1 : (0 : ℝ) < (j + 1 : ℕ) := by positivity
    have hsq : (((j + 1 : ℕ) : ℝ)) ^ 2 ≤ 2 * (2 : ℝ) ^ (j + 1) := by
      have h := sq_le_two_pow_succ (j + 1)
      have hnat : (j + 1) ^ 2 ≤ 2 * 2 ^ (j + 1) :=
        h.trans_eq (pow_succ' 2 (j + 1))
      exact_mod_cast hnat
    rw [div_le_div_iff₀ (by positivity) hj1]
    have hrew : ((j + 1 : ℕ) : ℝ) * Real.log 2 * ((j + 1 : ℕ) : ℝ) =
        (((j + 1 : ℕ) : ℝ) ^ 2) * Real.log 2 := by ring
    rw [hrew]
    have := mul_le_mul_of_nonneg_right hsq hlog2
    linarith

/-- A set `G : Set ℕ` with natural density `1` is infinite, so `atTop ⊓ principal G` is `NeBot`. -/
private lemma neBot_atTop_inf_principal_of_density_one {G : Set ℕ}
    (hG : Tendsto (fun J : ℕ =>
      ((@Finset.filter ℕ (· ∈ G) (fun j => Classical.propDecidable (j ∈ G))
        (Finset.range J)).card : ℝ) / (J : ℝ)) atTop (𝓝 1)) :
    Filter.NeBot (atTop ⊓ principal G) := by
  classical
  rw [Filter.neBot_iff]
  intro hbot
  have hempty : ∀ᶠ j : ℕ in atTop, j ∉ G := by
    have hmem : (∅ : Set ℕ) ∈ atTop ⊓ principal G := by rw [hbot]; exact Filter.mem_bot
    rw [Filter.mem_inf_principal] at hmem
    exact Filter.Eventually.mono hmem fun _ hj hjG => hj hjG
  obtain ⟨M, hM⟩ := eventually_atTop.mp hempty
  have hle_M : ∀ J : ℕ,
      (((Finset.range J).filter fun j => j ∈ G).card : ℝ) /
        (J : ℝ) ≤ (M : ℝ) / (J : ℝ) := by
    intro J
    refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg J)
    have hsub : (Finset.range J).filter (fun j => j ∈ G) ⊆ Finset.range M := by
      intro j hj
      have hjG : j ∈ G := (Finset.mem_filter.mp hj).2
      refine Finset.mem_range.mpr ?_
      by_contra hge
      exact hM j (Nat.le_of_not_lt hge) hjG
    exact_mod_cast (Finset.card_le_card hsub).trans_eq (Finset.card_range M)
  have h0 : Tendsto (fun J : ℕ => (M : ℝ) / (J : ℝ)) atTop (𝓝 0) :=
    tendsto_const_div_atTop_nhds_zero_nat (M : ℝ)
  have h1_le_0 : (1 : ℝ) ≤ 0 := le_of_tendsto_of_tendsto hG h0 (.of_forall hle_M)
  linarith

/-- **Priority #6 Quantitative Deficit Theorem for `E*(4)`:**
from `PubC Ctri`, `AveragedCollision cStar` (`cStar > 0`), `PrefixIdentity K`, and
`ExcessToCarry K`, for every `ε > 0` there are infinitely many dyadic exponents `j` with
`digitFreq 2 EStarFour 1 (2 ^ (j + 1)) ≤ 1/2 - cStar^2 / (8 * (cStar + Ctri)) + ε`. -/
theorem eStarFour_digitFreq_frequently_le
    {Ctri cStar : ℝ} (K : ℕ → ℝ)
    (hC : 0 < cStar) (hPub : PubC Ctri) (hColl : AveragedCollision cStar)
    (hId : PrefixIdentity K) (hEx : ExcessToCarry K) :
    ∀ ε : ℝ, 0 < ε →
      ∃ᶠ j : ℕ in atTop,
        SimpleNormalityKernel.digitFreq 2 EStarFour 1 (2 ^ (j + 1)) ≤
          1 / 2 - cStar ^ 2 / (8 * (cStar + Ctri)) + ε := by
  obtain ⟨G, hG_dens, hG_tend⟩ := hColl
  have hNeBot : Filter.NeBot (atTop ⊓ principal G) :=
    neBot_atTop_inf_principal_of_density_one hG_dens
  obtain ⟨C_id, hC_id⟩ := hId
  -- Pull back `PubC` and `L > 1` along `j ↦ 2 ^ j` on `atTop` (hence on `atTop ⊓ principal G`).
  have hpow_top : Tendsto (fun j : ℕ => (2 : ℕ) ^ j) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by decide)
  have hPub_j : ∀ᶠ j : ℕ in atTop,
      let x : ℕ := 2 ^ j
      let L := Real.log (Real.log (x : ℝ))
      let Icard := x - x / 2
      ∀ d d' : ℕ, 1 ≤ d ∧ d < d' ∧ (d' : ℝ) ≤ Real.sqrt L →
        (((Finset.Ioc (x / 2) x).filter fun n =>
            omegaDistinct (n + d) - omegaDistinct n = 2 * d ∧
            omegaDistinct (n + d') - omegaDistinct n = 2 * d').card : ℝ) ≤
          Ctri * (Icard : ℝ) / L :=
    hpow_top.eventually hPub.2
  have hL_top : Tendsto (fun j : ℕ => Real.log (Real.log ((2 ^ j : ℕ) : ℝ))) atTop atTop := by
    have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have hinner : Tendsto (fun j : ℕ => Real.log ((2 ^ j : ℕ) : ℝ)) atTop atTop := by
      have heq : (fun j : ℕ => Real.log ((2 ^ j : ℕ) : ℝ)) = fun j : ℕ => (j : ℝ) * Real.log 2 := by
        ext j; simp [Real.log_pow]
      rw [heq]
      exact Tendsto.atTop_mul_const hlog2 tendsto_natCast_atTop_atTop
    exact Real.tendsto_log_atTop.comp hinner
  have hL_pos : ∀ᶠ j : ℕ in atTop, 0 < Real.log (Real.log ((2 ^ j : ℕ) : ℝ)) :=
    hL_top.eventually (Filter.eventually_gt_atTop 0)
  -- Let `E j` denote the averaged collision intensity at dyadic scale `2 ^ j`.
  let E : ℕ → ℝ := fun j =>
    let x : ℕ := 2 ^ j
    let L := Real.log (Real.log (x : ℝ))
    let H := Nat.floor (Real.sqrt L)
    (((Finset.Ioc (x / 2) x).card : ℝ)⁻¹) *
      ∑ d ∈ Finset.Icc 1 H,
        (((Finset.Ioc (x / 2) x).filter fun n =>
          omegaDistinct (n + d) - omegaDistinct n = 2 * d).card : ℝ)
  have hE_tend : Tendsto E (atTop ⊓ principal G) (𝓝 cStar) := hG_tend
  have hden_pos : 0 < cStar + Ctri := by linarith [hPub.1]
  have hratio_tend : Tendsto (fun j => (E j) ^ 2 / (8 * (E j + Ctri)))
      (atTop ⊓ principal G) (𝓝 (cStar ^ 2 / (8 * (cStar + Ctri)))) := by
    exact (hE_tend.pow 2).div (tendsto_const_nhds.mul (hE_tend.add tendsto_const_nhds))
      (by positivity)
  have herr_tend : Tendsto
      (fun j : ℕ => (|C_id| + 1 / 2) *
        (Real.log ((2 ^ (j + 1) : ℕ) : ℝ) / ((2 ^ (j + 1) : ℕ) : ℝ)))
      (atTop ⊓ principal G) (𝓝 0) := by
    have h0 := (tendsto_log_two_pow_div_two_pow.const_mul (|C_id| + 1 / 2))
    rw [mul_zero] at h0
    exact h0.mono_left inf_le_left
  intro ε hε
  have h1 : ∀ᶠ j in atTop ⊓ principal G, 0 < E j :=
    hE_tend.eventually (lt_mem_nhds hC)
  have h2 : ∀ᶠ j in atTop ⊓ principal G,
      cStar ^ 2 / (8 * (cStar + Ctri)) - ε / 2 < (E j) ^ 2 / (8 * (E j + Ctri)) :=
    hratio_tend.eventually (lt_mem_nhds (by linarith))
  have h3 : ∀ᶠ j in atTop ⊓ principal G,
      (|C_id| + 1 / 2) * (Real.log ((2 ^ (j + 1) : ℕ) : ℝ) / ((2 ^ (j + 1) : ℕ) : ℝ)) < ε / 2 :=
    herr_tend.eventually (gt_mem_nhds (by linarith))
  have hall : ∀ᶠ j in atTop ⊓ principal G,
      SimpleNormalityKernel.digitFreq 2 EStarFour 1 (2 ^ (j + 1)) ≤
        1 / 2 - cStar ^ 2 / (8 * (cStar + Ctri)) + ε := by
    filter_upwards [hPub_j.filter_mono inf_le_left, hL_pos.filter_mono inf_le_left,
      (eventually_ge_atTop 2).filter_mono inf_le_left, h1, h2, h3] with
      j hjPub hjL hj2 hjEpos hjRatio hjErr
    set x : ℕ := 2 ^ j
    set L : ℝ := Real.log (Real.log (x : ℝ))
    set H : ℕ := Nat.floor (Real.sqrt L)
    set I : Finset ℕ := Finset.Ioc (x / 2) x
    set N : ℕ := 2 ^ (j + 1)
    have hN_eq : N = 2 * x := by dsimp [N, x]; rw [pow_succ']
    have hN2 : 2 ≤ N := by
      have : 2 ^ 1 ≤ 2 ^ (j + 1) := Nat.pow_le_pow_right (by decide) (by omega)
      simpa [N] using this
    have hx_even : 2 * (x / 2) = x := by
      have : x = 2 * 2 ^ (j - 1) := by
        dsimp [x]; rw [← pow_succ', show j - 1 + 1 = j by omega]
      omega
    have hIcard_eq : I.card = x - x / 2 := Nat.card_Ioc (x / 2) x
    have hIcard_half : 2 * I.card = x := by omega
    have hIcard_pos : 0 < I.card := by
      have : 4 ≤ x := by
        calc 4 = 2 ^ 2 := by norm_num
          _ ≤ 2 ^ j := Nat.pow_le_pow_right (by decide) hj2
      omega
    have hIr : (0 : ℝ) < I.card := by exact_mod_cast hIcard_pos
    have hNr : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
    let Y : ℕ → ℕ := fun n =>
      ((Finset.Icc 1 H).filter fun d => omegaDistinct (n + d) - omegaDistinct n = 2 * d).card
    -- Step 1: First moment `∑_{n ∈ I} Y n = I.card * E j`.
    have hS1_eq : ∑ n ∈ I, (Y n : ℝ) = (I.card : ℝ) * E j := by
      have hcomm : ∑ n ∈ I, Y n =
          ∑ d ∈ Finset.Icc 1 H,
            ((I.filter fun n => omegaDistinct (n + d) - omegaDistinct n = 2 * d).card) := by
        simp_rw [Y, Finset.card_filter]
        exact Finset.sum_comm
      have hcast : ∑ n ∈ I, (Y n : ℝ) =
          ∑ d ∈ Finset.Icc 1 H,
            (((I.filter fun n => omegaDistinct (n + d) - omegaDistinct n = 2 * d).card : ℕ) : ℝ) := by
        exact_mod_cast hcomm
      rw [hcast]
      dsimp only [E]
      change _ = (I.card : ℝ) * (((I.card : ℝ)⁻¹) * _)
      rw [← mul_assoc, mul_inv_cancel₀ hIr.ne', one_mul]
    -- Step 2: Second moment `∑_{n ∈ I} (Y n)^2 ≤ ∑_{n ∈ I} Y n + Ctri * I.card`.
    have hS2_le : ∑ n ∈ I, ((Y n : ℝ) ^ 2) ≤ (I.card : ℝ) * (E j + Ctri) := by
      have hpair_nat : ∀ n ∈ I,
          (Y n) ^ 2 = Y n +
            2 * (((Finset.Icc 1 H ×ˢ Finset.Icc 1 H).filter fun p => p.1 < p.2).filter fun p =>
              omegaDistinct (n + p.1) - omegaDistinct n = 2 * p.1 ∧
              omegaDistinct (n + p.2) - omegaDistinct n = 2 * p.2).card := by
        intro n _
        have h := card_sq_eq_card_add_two_mul_lt
          ((Finset.Icc 1 H).filter fun d => omegaDistinct (n + d) - omegaDistinct n = 2 * d)
        rw [h]
        apply congrArg (fun s : Finset (ℕ × ℕ) => Y n + 2 * s.card)
        ext ⟨d, d'⟩
        simp only [Finset.mem_filter, Finset.mem_product]
        tauto
      have hsum_nat : ∑ n ∈ I, (Y n) ^ 2 = ∑ n ∈ I, Y n +
          2 * ∑ p ∈ (Finset.Icc 1 H ×ˢ Finset.Icc 1 H).filter (fun p => p.1 < p.2),
            (I.filter fun n =>
              omegaDistinct (n + p.1) - omegaDistinct n = 2 * p.1 ∧
              omegaDistinct (n + p.2) - omegaDistinct n = 2 * p.2).card := by
        rw [Finset.sum_congr rfl hpair_nat, Finset.sum_add_distrib, ← Finset.mul_sum]
        congr 2
        simp_rw [Finset.card_filter]
        exact Finset.sum_comm
      have hsum_real : ∑ n ∈ I, ((Y n : ℝ) ^ 2) = ∑ n ∈ I, (Y n : ℝ) +
          2 * ∑ p ∈ (Finset.Icc 1 H ×ˢ Finset.Icc 1 H).filter (fun p => p.1 < p.2),
            (((I.filter fun n =>
              omegaDistinct (n + p.1) - omegaDistinct n = 2 * p.1 ∧
              omegaDistinct (n + p.2) - omegaDistinct n = 2 * p.2).card : ℕ) : ℝ) := by
        exact_mod_cast hsum_nat
      have hpair_bound :
          2 * ∑ p ∈ (Finset.Icc 1 H ×ˢ Finset.Icc 1 H).filter (fun p => p.1 < p.2),
            (((I.filter fun n =>
              omegaDistinct (n + p.1) - omegaDistinct n = 2 * p.1 ∧
              omegaDistinct (n + p.2) - omegaDistinct n = 2 * p.2).card : ℕ) : ℝ) ≤
          Ctri * (I.card : ℝ) := by
        have hterm : ∀ p ∈ (Finset.Icc 1 H ×ˢ Finset.Icc 1 H).filter (fun p => p.1 < p.2),
            (((I.filter fun n =>
              omegaDistinct (n + p.1) - omegaDistinct n = 2 * p.1 ∧
              omegaDistinct (n + p.2) - omegaDistinct n = 2 * p.2).card : ℕ) : ℝ) ≤
            Ctri * (I.card : ℝ) / L := by
          intro p hp
          obtain ⟨hprod, hlt⟩ := Finset.mem_filter.mp hp
          obtain ⟨hd1, hd2⟩ := Finset.mem_product.mp hprod
          have hd1_ge : 1 ≤ p.1 := (Finset.mem_Icc.mp hd1).1
          have hd2_le : (p.2 : ℝ) ≤ Real.sqrt L := by
            have h1 : (p.2 : ℝ) ≤ (H : ℝ) := by exact_mod_cast (Finset.mem_Icc.mp hd2).2
            exact h1.trans (Nat.floor_le (Real.sqrt_nonneg L))
          have hpub := hjPub p.1 p.2 ⟨hd1_ge, hlt, hd2_le⟩
          rwa [← hIcard_eq] at hpub
        have hsum_le := Finset.sum_le_sum hterm
        rw [Finset.sum_const, nsmul_eq_mul] at hsum_le
        have hpairs_le : (2 : ℝ) *
            ((((Finset.Icc 1 H ×ˢ Finset.Icc 1 H).filter fun p => p.1 < p.2).card : ℕ) : ℝ) ≤ L := by
          have hnat := two_mul_ordered_pairs_Icc_le_sq H
          have hcast : (2 : ℝ) *
              ((((Finset.Icc 1 H ×ˢ Finset.Icc 1 H).filter fun p => p.1 < p.2).card : ℕ) : ℝ) ≤
              (H : ℝ) ^ 2 := by exact_mod_cast hnat
          have hHsq : (H : ℝ) ^ 2 ≤ L := by
            have hle := Nat.floor_le (Real.sqrt_nonneg L)
            have hsq := pow_le_pow_left₀ (Nat.cast_nonneg H) hle 2
            rwa [Real.sq_sqrt hjL.le] at hsq
          exact hcast.trans hHsq
        have hfac_nn : 0 ≤ Ctri * (I.card : ℝ) / L := div_nonneg (mul_nonneg hPub.1 hIr.le) hjL.le
        calc 2 * ∑ p ∈ (Finset.Icc 1 H ×ˢ Finset.Icc 1 H).filter (fun p => p.1 < p.2), _
            ≤ 2 * ((((Finset.Icc 1 H ×ˢ Finset.Icc 1 H).filter fun p => p.1 < p.2).card : ℕ) : ℝ) *
                (Ctri * (I.card : ℝ) / L) := by
              rw [mul_assoc]; exact mul_le_mul_of_nonneg_left hsum_le (by norm_num)
          _ ≤ L * (Ctri * (I.card : ℝ) / L) := mul_le_mul_of_nonneg_right hpairs_le hfac_nn
          _ = Ctri * (I.card : ℝ) := mul_div_cancel₀ _ hjL.ne'
      rw [hsum_real, hS1_eq]
      linarith
    -- Step 3: Cauchy–Schwarz lower bound on `#{n ∈ I : Y n > 0}`.
    set Spos := I.filter fun n => 0 < Y n
    have hSpos_eq : (I.filter fun n => (0 : ℝ) < (Y n : ℝ)) = Spos := by
      ext n; simp [Spos]
    have hCS := sum_sq_le_pos_card_mul_sum_sq I (fun n => (Y n : ℝ)) (fun n _ => Nat.cast_nonneg _)
    rw [hSpos_eq, hS1_eq] at hCS
    have hSpos_ge : (I.card : ℝ) * ((E j) ^ 2 / (E j + Ctri)) ≤ (Spos.card : ℝ) := by
      have hden : 0 < E j + Ctri := by linarith [hPub.1]
      have hmul : ((I.card : ℝ) * E j) ^ 2 ≤ (Spos.card : ℝ) * ((I.card : ℝ) * (E j + Ctri)) :=
        hCS.trans (mul_le_mul_of_nonneg_left hS2_le (Nat.cast_nonneg _))
      rw [mul_div_assoc', div_le_iff₀ hden]
      nlinarith
    -- Step 4: Collision-to-excess injection + `ExcessToCarry`.
    have hcol_le : (Spos.card : ℝ) ≤ ∑ q ∈ Finset.Icc 1 N, ((arrival q - 1 : ℕ) : ℝ) := by
      rw [hN_eq]
      exact_mod_cast pos_collision_card_le_sum_excess x H
    have hex_N := hEx N hN2
    have hK_ge : (E j) ^ 2 / (8 * (E j + Ctri)) - Real.log (N : ℝ) / (2 * (N : ℝ)) ≤
        K N / (N : ℝ) := by
      have hIN : (I.card : ℝ) / (2 * (N : ℝ)) = 1 / 8 := by
        have h1 : (N : ℝ) = 2 * (x : ℝ) := by exact_mod_cast hN_eq
        have h2 : (x : ℝ) = 2 * (I.card : ℝ) := by exact_mod_cast hIcard_half.symm
        rw [h1, h2]
        field_simp [hIr.ne']
        ring
      have hcomb : (I.card : ℝ) * ((E j) ^ 2 / (E j + Ctri)) ≤ 2 * K N + Real.log (N : ℝ) :=
        hSpos_ge.trans (hcol_le.trans hex_N)
      have hdiv := div_le_div_of_nonneg_right hcomb (by positivity : (0 : ℝ) ≤ 2 * (N : ℝ))
      have hl : (I.card : ℝ) * ((E j) ^ 2 / (E j + Ctri)) / (2 * (N : ℝ)) =
          (E j) ^ 2 / (8 * (E j + Ctri)) := by
        have : (I.card : ℝ) * ((E j) ^ 2 / (E j + Ctri)) / (2 * (N : ℝ)) =
            ((I.card : ℝ) / (2 * (N : ℝ))) * ((E j) ^ 2 / (E j + Ctri)) := by ring
        rw [this, hIN, div_mul_div_comm, one_mul]
      have hr : (2 * K N + Real.log (N : ℝ)) / (2 * (N : ℝ)) =
          K N / (N : ℝ) + Real.log (N : ℝ) / (2 * (N : ℝ)) := by
        field_simp [hNr.ne']
      rw [hl, hr] at hdiv
      linarith
    -- Step 5: Combine with `PrefixIdentity K` to bound `digitFreq 2 EStarFour 1 N`.
    have hid := (abs_le.mp (hC_id N hN2)).2
    have hlog_nn : 0 ≤ Real.log (N : ℝ) := Real.log_nonneg (by exact_mod_cast (show 1 ≤ N by omega))
    have hC_le_abs : C_id * Real.log (N : ℝ) / (N : ℝ) ≤ |C_id| * (Real.log (N : ℝ) / (N : ℝ)) := by
      rw [mul_div_assoc]
      exact mul_le_mul_of_nonneg_right (le_abs_self C_id) (div_nonneg hlog_nn hNr.le)
    have hlog_half : Real.log (N : ℝ) / (2 * (N : ℝ)) = (1 / 2) * (Real.log (N : ℝ) / (N : ℝ)) := by
      ring
    linarith
  -- Extract `∃ᶠ j in atTop` from `∀ᶠ j in atTop ⊓ principal G` using `NeBot`.
  rw [Filter.frequently_atTop]
  intro M
  have hmem : ∀ᶠ j in atTop ⊓ principal G,
      M ≤ j ∧ SimpleNormalityKernel.digitFreq 2 EStarFour 1 (2 ^ (j + 1)) ≤
        1 / 2 - cStar ^ 2 / (8 * (cStar + Ctri)) + ε :=
    ((Filter.eventually_ge_atTop M).filter_mono inf_le_left).and hall
  exact hmem.exists

/-- **Priority #6 Headline Theorem (`audit-e-star-4.md` Track D Target):**
combining `PubC`, the isolated external hypothesis `AveragedCollision cStar` (`cStar > 0`),
`PrefixIdentity K`, and `ExcessToCarry K` proves `¬ SimplyNormalIn 2 EStarFour`. -/
theorem eStarFour_not_simplyNormal_of_averagedCollision
    {Ctri cStar : ℝ} (K : ℕ → ℝ)
    (hC : 0 < cStar) (hPub : PubC Ctri) (hColl : AveragedCollision cStar)
    (hId : PrefixIdentity K) (hEx : ExcessToCarry K) :
    ¬ SimplyNormalIn 2 EStarFour := by
  intro hSN
  have hden : 0 < cStar + Ctri := by linarith [hPub.1]
  set δ : ℝ := cStar ^ 2 / (8 * (cStar + Ctri))
  have hδ : 0 < δ := div_pos (sq_pos_of_pos hC) (by positivity)
  have hfreq := eStarFour_digitFreq_frequently_le K hC hPub hColl hId hEx (δ / 2) (half_pos hδ)
  have hpow_top : Tendsto (fun j : ℕ => (2 : ℕ) ^ (j + 1)) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by decide : (1 : ℕ) < 2)).comp (tendsto_add_atTop_nat 1)
  have htend : Tendsto (fun j : ℕ => SimpleNormalityKernel.digitFreq 2 EStarFour 1 (2 ^ (j + 1)))
      atTop (𝓝 (1 / 2 : ℝ)) := by
    simpa only [Function.comp_def, Nat.cast_ofNat] using (hSN 1 (by decide)).comp hpow_top
  have hev : ∀ᶠ j : ℕ in atTop,
      1 / 2 - δ / 2 < SimpleNormalityKernel.digitFreq 2 EStarFour 1 (2 ^ (j + 1)) :=
    htend.eventually (lt_mem_nhds (by linarith))
  obtain ⟨j, hj_le, hj_gt⟩ := (hfreq.and_eventually hev).exists
  linarith

end EStarFourTransfer

/-! ## Section 8: Track E3 Bridge — Finite-Seed Walsh–Fourier Distinguishers & Plancherel Identity -/

section ToyCryptoBridge

/-- Uniform probability of a Boolean test `A` on `Fin N` (exact rational). -/
def unifProb {N : ℕ} (A : Fin N → Bool) : ℚ :=
  ((Finset.univ.filter fun y : Fin N => A y = true).card : ℚ) / (N : ℚ)

/-- Induced probability that a test `A` accepts `G s` for uniform `s : Fin (2 ^ n)`. -/
def genProb {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (A : Fin (2 ^ ℓ) → Bool) : ℚ :=
  unifProb (fun s : Fin (2 ^ n) => A (G s))

/-- Exact distinguishing advantage of `A` between `G(U_n)` and `U_ℓ`. -/
def distAdv {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (A : Fin (2 ^ ℓ) → Bool) : ℚ :=
  |genProb G A - unifProb A|

/-- Exact point-mass probability `p_G(y) = Pr[G(U_n) = y]`. -/
def pointProb {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (y : Fin (2 ^ ℓ)) : ℚ :=
  ((Finset.univ.filter fun s : Fin (2 ^ n) => G s = y).card : ℚ) / (2 ^ n : ℚ)

/-- Exact total variation distance `TV(G(U_n), U_ℓ)`. -/
def tvDist {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) : ℚ :=
  (∑ y : Fin (2 ^ ℓ), |pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)|) / 2

/-- Bitwise parity `⟨α, y⟩ mod 2` for `α, y : Fin (2 ^ ℓ)`. -/
def parityBit {ℓ : ℕ} (α y : Fin (2 ^ ℓ)) : Bool :=
  (((Finset.range ℓ).filter fun i => ((α.val >>> i) &&& (y.val >>> i) &&& 1) = 1).card % 2) == 1

/-- Exact Walsh–Fourier coefficient `p_hat(α) = E[(-1)^⟨α, G(U_n)⟩]`. -/
def walshCoeff {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (α : Fin (2 ^ ℓ)) : ℚ :=
  (∑ s : Fin (2 ^ n), if parityBit α (G s) then (-1 : ℚ) else 1) / (2 ^ n : ℚ)

/-- Exact with-replacement collision probability `∑_y p_h(y)^2`. -/
def collisionProb {n m : ℕ} (h : Fin (2 ^ n) → Fin (2 ^ m)) : ℚ :=
  ∑ y : Fin (2 ^ m), (pointProb h y) ^ 2

private lemma sum_pointProb {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) :
    ∑ y : Fin (2 ^ ℓ), pointProb G y = 1 := by
  unfold pointProb
  rw [← Finset.sum_div, ← Nat.cast_sum]
  have hfib := Finset.card_eq_sum_card_fiberwise (s := (Finset.univ : Finset (Fin (2 ^ n))))
    (t := (Finset.univ : Finset (Fin (2 ^ ℓ)))) (f := G) (fun _ _ => Finset.mem_univ _)
  rw [← hfib, Finset.card_univ, Fintype.card_fin]
  simp

private lemma genProb_eq_sum_pointProb {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ))
    (A : Fin (2 ^ ℓ) → Bool) :
    genProb G A = ∑ y ∈ Finset.univ.filter (fun y : Fin (2 ^ ℓ) => A y = true), pointProb G y := by
  unfold genProb unifProb pointProb
  rw [← Finset.sum_div, ← Nat.cast_sum, Nat.cast_pow, Nat.cast_ofNat]
  congr 2
  have hfib := Finset.card_eq_sum_card_fiberwise
    (s := Finset.univ.filter fun s : Fin (2 ^ n) => A (G s) = true)
    (t := Finset.univ.filter fun y : Fin (2 ^ ℓ) => A y = true) (f := G)
    (fun s hs => Finset.mem_filter.mpr ⟨Finset.mem_univ _, (Finset.mem_filter.mp hs).2⟩)
  rw [hfib]
  refine Finset.sum_congr rfl fun y hy => ?_
  congr 1
  ext s
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  have hAy : A y = true := (Finset.mem_filter.mp hy).2
  constructor
  · exact fun h => h.2
  · intro h; exact ⟨h ▸ hAy, h⟩

/-- **Universal TV upper bound on any Boolean distinguisher:** `Adv_A(G) ≤ TV(G(U_n), U_ℓ)`. -/
theorem distAdv_le_tvDist {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (A : Fin (2 ^ ℓ) → Bool) :
    distAdv G A ≤ tvDist G := by
  let S := Finset.univ.filter fun y : Fin (2 ^ ℓ) => A y = true
  let T := Finset.univ.filter fun y : Fin (2 ^ ℓ) => A y ≠ true
  have hunif : unifProb A = ∑ _y ∈ S, (1 : ℚ) / (2 ^ ℓ : ℚ) := by
    unfold unifProb
    rw [Nat.cast_pow, Nat.cast_ofNat, Finset.sum_const, nsmul_eq_mul, mul_one_div]
  have hdiff_S : genProb G A - unifProb A =
      ∑ y ∈ S, (pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)) := by
    rw [genProb_eq_sum_pointProb, hunif, Finset.sum_sub_distrib]
  have hsum_all : ∑ y : Fin (2 ^ ℓ), (pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)) = 0 := by
    rw [Finset.sum_sub_distrib, sum_pointProb, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul, mul_one_div, Nat.cast_pow, Nat.cast_ofNat,
      div_self (by positivity), sub_self]
  have hsplit : ∑ y ∈ S, (pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)) +
      ∑ y ∈ T, (pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)) = 0 := by
    rw [← hsum_all]
    exact Finset.sum_filter_add_sum_filter_not Finset.univ (fun y => A y = true) _
  have hdiff_T : -(genProb G A - unifProb A) =
      ∑ y ∈ T, (pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)) := by linarith
  have h1 : |genProb G A - unifProb A| ≤
      ∑ y ∈ S, |pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)| := by
    rw [hdiff_S]; exact Finset.abs_sum_le_sum_abs _ _
  have h2 : |genProb G A - unifProb A| ≤
      ∑ y ∈ T, |pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)| := by
    rw [← abs_neg, hdiff_T]; exact Finset.abs_sum_le_sum_abs _ _
  have hsplit_abs :
      ∑ y ∈ S, |pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)| +
        ∑ y ∈ T, |pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)| =
      ∑ y : Fin (2 ^ ℓ), |pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)| :=
    Finset.sum_filter_add_sum_filter_not Finset.univ (fun y => A y = true) _
  unfold distAdv tvDist
  linarith

/-- **Fixed-word bias yields a direct distinguisher with identical advantage.** -/
theorem wordBias_gives_distAdv {n ℓ k : ℕ}
    (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (W : Fin (2 ^ ℓ) → Fin (2 ^ k)) (w : Fin (2 ^ k))
    (hW : unifProb (fun y => decide (W y = w)) = (1 : ℚ) / (2 ^ k : ℚ)) :
    distAdv G (fun y => decide (W y = w)) =
      |genProb G (fun y => decide (W y = w)) - (1 : ℚ) / (2 ^ k : ℚ)| := by
  unfold distAdv
  rw [hW]

private lemma bit_and_eq_one_iff (a y i : ℕ) :
    ((a >>> i) &&& (y >>> i) &&& 1) = 1 ↔ a.testBit i = true ∧ y.testBit i = true := by
  have h0 : ∀ n : ℕ, n % 2 = 1 ↔ n.testBit 0 = true := fun n => by
    rw [Nat.testBit_zero]; simp
  rw [Nat.and_one_is_mod, h0, Nat.testBit_and, Nat.testBit_shiftRight, Nat.testBit_shiftRight,
    add_zero, Bool.and_eq_true]

private lemma parityBit_eq_testBit {ℓ : ℕ} (α y : Fin (2 ^ ℓ)) :
    parityBit α y =
      ((((Finset.range ℓ).filter fun i =>
          α.val.testBit i = true ∧ y.val.testBit i = true).card % 2) == 1) := by
  unfold parityBit
  have hf := Finset.filter_congr (s := Finset.range ℓ)
    (fun i _ => bit_and_eq_one_iff α.val y.val i)
  rw [hf]

private lemma parityBit_symm {ℓ : ℕ} (α y : Fin (2 ^ ℓ)) :
    parityBit α y = parityBit y α := by
  rw [parityBit_eq_testBit, parityBit_eq_testBit]
  have hf : ((Finset.range ℓ).filter fun i => α.val.testBit i = true ∧ y.val.testBit i = true) =
      ((Finset.range ℓ).filter fun i => y.val.testBit i = true ∧ α.val.testBit i = true) :=
    Finset.filter_congr fun _ _ => and_comm
  rw [hf]

private lemma parityBit_zero_left {ℓ : ℕ} (y : Fin (2 ^ ℓ)) :
    parityBit ⟨0, pow_pos (by decide) ℓ⟩ y = false := by
  rw [parityBit_eq_testBit]
  simp

private lemma card_filter_xor_mod_two (S : Finset ℕ) (P Q : ℕ → Prop)
    [DecidablePred P] [DecidablePred Q] :
    (S.filter fun i => P i ≠ Q i).card % 2 =
      ((S.filter P).card + (S.filter Q).card) % 2 := by
  induction S using Finset.induction_on with
  | empty => simp
  | insert a S ha ih =>
    have hc (R : ℕ → Prop) [DecidablePred R] :
        ((insert a S).filter R).card = (S.filter R).card + (if R a then 1 else 0) := by
      rw [Finset.filter_insert]
      split_ifs
      · rw [Finset.card_insert_of_notMem (fun h => ha (Finset.mem_filter.mp h).1)]
      · rw [add_zero]
    rw [hc (fun i => P i ≠ Q i), hc P, hc Q]
    simp only [ne_eq, eq_iff_iff] at ih
    by_cases hP : P a <;> by_cases hQ : Q a <;> norm_num [hP, hQ] <;> omega

private lemma parityBit_xor {ℓ : ℕ} (α y z : Fin (2 ^ ℓ)) :
    parityBit α ⟨y.val ^^^ z.val, Nat.xor_lt_two_pow y.isLt z.isLt⟩ =
      xor (parityBit α y) (parityBit α z) := by
  rw [parityBit_eq_testBit, parityBit_eq_testBit, parityBit_eq_testBit]
  have heq :
      ((Finset.range ℓ).filter fun i =>
        α.val.testBit i = true ∧ (y.val ^^^ z.val).testBit i = true) =
      ((Finset.range ℓ).filter fun i =>
        (α.val.testBit i = true ∧ y.val.testBit i = true) ≠
          (α.val.testBit i = true ∧ z.val.testBit i = true)) := by
    refine Finset.filter_congr fun i _ => ?_
    rw [Nat.testBit_xor]
    cases α.val.testBit i <;> cases y.val.testBit i <;> cases z.val.testBit i <;> decide
  rw [heq, card_filter_xor_mod_two]
  set a := ((Finset.range ℓ).filter fun i => α.val.testBit i = true ∧ y.val.testBit i = true).card
  set b := ((Finset.range ℓ).filter fun i => α.val.testBit i = true ∧ z.val.testBit i = true).card
  rcases Nat.mod_two_eq_zero_or_one a with ha | ha <;>
  rcases Nat.mod_two_eq_zero_or_one b with hb | hb
  · have : (a + b) % 2 = 0 := by omega
    simp [ha, hb, this]
  · have : (a + b) % 2 = 1 := by omega
    simp [ha, hb, this]
  · have : (a + b) % 2 = 1 := by omega
    simp [ha, hb, this]
  · have : (a + b) % 2 = 0 := by omega
    simp [ha, hb, this]

private lemma exists_testBit_lt_of_ne_zero {ℓ : ℕ} (α : Fin (2 ^ ℓ)) (hα : α.val ≠ 0) :
    ∃ j < ℓ, α.val.testBit j = true := by
  by_contra hno
  push Not at hno
  apply hα
  apply Nat.eq_of_testBit_eq
  intro j
  rw [Nat.zero_testBit]
  by_cases hj : j < ℓ
  · cases h : α.val.testBit j
    · rfl
    · exact absurd h (hno j hj)
  · exact Nat.testBit_lt_two_pow (lt_of_lt_of_le α.isLt
      (Nat.pow_le_pow_right (by decide) (Nat.le_of_not_lt hj)))

/-- **Exact uniform parity balance:** for every nonzero Walsh mask `α`, `Pr_{U_ℓ}[⟨α, Y⟩ = 1] = 1/2`. -/
theorem unifProb_parityBit_eq_half {ℓ : ℕ} (α : Fin (2 ^ ℓ)) (hα : α.val ≠ 0) :
    unifProb (parityBit α) = (1 : ℚ) / 2 := by
  obtain ⟨j, hj, hαj⟩ := exists_testBit_lt_of_ne_zero α hα
  let e : Fin (2 ^ ℓ) := ⟨2 ^ j, Nat.pow_lt_pow_right (by decide) hj⟩
  have hpe : parityBit α e = true := by
    rw [parityBit_eq_testBit]
    have hfilt : ((Finset.range ℓ).filter fun i =>
        α.val.testBit i = true ∧ (2 ^ j).testBit i = true) = {j} := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_singleton, Nat.testBit_two_pow]
      constructor
      · rintro ⟨_, _, hij⟩; exact (of_decide_eq_true hij).symm
      · rintro rfl; exact ⟨hj, hαj, by simp⟩
    rw [hfilt, Finset.card_singleton]
    rfl
  let flip : Fin (2 ^ ℓ) → Fin (2 ^ ℓ) := fun y =>
    ⟨y.val ^^^ e.val, Nat.xor_lt_two_pow y.isLt e.isLt⟩
  have hflip_inv : ∀ y, flip (flip y) = y := fun y => by
    ext; simp [flip, Nat.xor_assoc]
  have hflip_par : ∀ y, parityBit α (flip y) = !(parityBit α y) := fun y => by
    dsimp [flip]
    rw [parityBit_xor, hpe]
    cases parityBit α y <;> rfl
  let S := Finset.univ.filter fun y : Fin (2 ^ ℓ) => parityBit α y = true
  let T := Finset.univ.filter fun y : Fin (2 ^ ℓ) => parityBit α y ≠ true
  have hcard_eq : S.card = T.card := by
    refine Finset.card_bij (fun y _ => flip y) ?_ ?_ ?_
    · intro y hy
      have h1 : parityBit α y = true := (Finset.mem_filter.mp hy).2
      refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
      rw [hflip_par, h1]; decide
    · intro y₁ _ y₂ _ h
      have := congrArg flip h
      rwa [hflip_inv, hflip_inv] at this
    · intro z hz
      have h1 : parityBit α z ≠ true := (Finset.mem_filter.mp hz).2
      have hzf : parityBit α z = false := by cases h : parityBit α z <;> simp_all
      refine ⟨flip z, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩, hflip_inv z⟩
      rw [hflip_par, hzf]; rfl
  have hsum : S.card + T.card = 2 ^ ℓ := by
    simpa [S, T] using
      Finset.card_filter_add_card_filter_not (s := (Finset.univ : Finset (Fin (2 ^ ℓ))))
        (fun y => parityBit α y = true)
  have h2S : (2 : ℚ) * (S.card : ℚ) = (2 ^ ℓ : ℚ) := by
    have : 2 * S.card = 2 ^ ℓ := by omega
    exact_mod_cast this
  unfold unifProb
  rw [Nat.cast_pow, Nat.cast_ofNat]
  change (S.card : ℚ) / (2 ^ ℓ : ℚ) = 1 / 2
  rw [div_eq_div_iff (by positivity) (by norm_num)]
  linarith

/-- **Exact Walsh–Fourier parity distinguisher identity (`Theorem 1(2)`):**
for every nonzero mask `α`, `Adv_{parity_α}(G) = |walshCoeff G α| / 2`. -/
theorem walshBias_gives_distAdv {n ℓ : ℕ}
    (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (α : Fin (2 ^ ℓ)) (hα : α.val ≠ 0) :
    distAdv G (parityBit α) = |walshCoeff G α| / 2 := by
  have hwalsh : walshCoeff G α = 1 - 2 * genProb G (parityBit α) := by
    unfold walshCoeff genProb unifProb
    let S := Finset.univ.filter fun s : Fin (2 ^ n) => parityBit α (G s) = true
    let T := Finset.univ.filter fun s : Fin (2 ^ n) => parityBit α (G s) ≠ true
    have hsum_split :
        ∑ s : Fin (2 ^ n), (if parityBit α (G s) then (-1 : ℚ) else 1) =
          (T.card : ℚ) - (S.card : ℚ) := by
      rw [← Finset.sum_filter_add_sum_filter_not Finset.univ
        (fun s => parityBit α (G s) = true)]
      have hS : ∑ s ∈ S, (if parityBit α (G s) then (-1 : ℚ) else 1) = -(S.card : ℚ) := by
        have : ∑ s ∈ S, (if parityBit α (G s) then (-1 : ℚ) else 1) = ∑ _s ∈ S, (-1 : ℚ) :=
          Finset.sum_congr rfl fun s hs => by simp [(Finset.mem_filter.mp hs).2]
        rw [this, Finset.sum_const, nsmul_eq_mul]; ring
      have hT : ∑ s ∈ T, (if parityBit α (G s) then (-1 : ℚ) else 1) = (T.card : ℚ) := by
        have : ∑ s ∈ T, (if parityBit α (G s) then (-1 : ℚ) else 1) = ∑ _s ∈ T, (1 : ℚ) :=
          Finset.sum_congr rfl fun s hs => by
            have hne := (Finset.mem_filter.mp hs).2
            cases h : parityBit α (G s) <;> simp_all
        rw [this, Finset.sum_const, nsmul_eq_mul]; ring
      change (∑ s ∈ S, _) + (∑ s ∈ T, _) = _
      rw [hS, hT]; ring
    have hcard_tot : (S.card : ℚ) + (T.card : ℚ) = (2 ^ n : ℚ) := by
      have h := Finset.card_filter_add_card_filter_not
        (s := (Finset.univ : Finset (Fin (2 ^ n)))) (fun s => parityBit α (G s) = true)
      have hnat : S.card + T.card = 2 ^ n := by simpa [S, T] using h
      exact_mod_cast hnat
    rw [hsum_split, Nat.cast_pow, Nat.cast_ofNat]
    change ((T.card : ℚ) - (S.card : ℚ)) / (2 ^ n : ℚ) = 1 - 2 * ((S.card : ℚ) / (2 ^ n : ℚ))
    have hne : (2 ^ n : ℚ) ≠ 0 := by positivity
    field_simp [hne]
    linarith
  unfold distAdv
  rw [unifProb_parityBit_eq_half α hα, hwalsh]
  have heq : genProb G (parityBit α) - 1 / 2 = -(1 - 2 * genProb G (parityBit α)) / 2 := by ring
  rw [heq, abs_div, abs_neg, abs_of_pos (by norm_num : (0 : ℚ) < 2)]

private def walshChar {m : ℕ} (α y : Fin (2 ^ m)) : ℚ :=
  if parityBit α y then (-1 : ℚ) else 1

private lemma walshChar_mul {m : ℕ} (α y z : Fin (2 ^ m)) :
    walshChar α y * walshChar α z =
      walshChar α ⟨y.val ^^^ z.val, Nat.xor_lt_two_pow y.isLt z.isLt⟩ := by
  unfold walshChar
  rw [parityBit_xor]
  cases parityBit α y <;> cases parityBit α z <;> norm_num

private lemma walshChar_orthogonality {m : ℕ} (y z : Fin (2 ^ m)) :
    ∑ α : Fin (2 ^ m), walshChar α y * walshChar α z = if y = z then (2 ^ m : ℚ) else 0 := by
  simp_rw [walshChar_mul]
  let d : Fin (2 ^ m) := ⟨y.val ^^^ z.val, Nat.xor_lt_two_pow y.isLt z.isLt⟩
  have hsym : ∀ α : Fin (2 ^ m), walshChar α d = walshChar d α := fun α => by
    unfold walshChar; rw [parityBit_symm]
  change ∑ α : Fin (2 ^ m), walshChar α d = _
  simp_rw [hsym]
  by_cases hyz : y = z
  · subst hyz
    have hd0 : d = ⟨0, pow_pos (by decide) m⟩ := by ext; simp [d]
    rw [ite_eq_left rfl, hd0]
    have h1 : ∀ α : Fin (2 ^ m), walshChar ⟨0, pow_pos (by decide) m⟩ α = 1 := fun α => by
      unfold walshChar; rw [parityBit_zero_left]; rfl
    simp only [h1, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
      mul_one, Nat.cast_pow, Nat.cast_ofNat]
  · rw [ite_eq_right hyz]
    have hd_ne : d.val ≠ 0 := by
      intro h0
      apply hyz
      apply Fin.ext
      change y.val ^^^ z.val = 0 at h0
      simpa [Nat.xor_assoc] using congrArg (fun t : ℕ => t ^^^ z.val) h0
    have hunif := unifProb_parityBit_eq_half d hd_ne
    unfold unifProb at hunif
    let S := Finset.univ.filter fun α : Fin (2 ^ m) => parityBit d α = true
    let T := Finset.univ.filter fun α : Fin (2 ^ m) => parityBit d α ≠ true
    have hsplit : ∑ α : Fin (2 ^ m), walshChar d α = (T.card : ℚ) - (S.card : ℚ) := by
      rw [← Finset.sum_filter_add_sum_filter_not Finset.univ (fun α => parityBit d α = true)]
      have hS : ∑ α ∈ S, walshChar d α = -(S.card : ℚ) := by
        have : ∑ α ∈ S, walshChar d α = ∑ _α ∈ S, (-1 : ℚ) :=
          Finset.sum_congr rfl fun α hα => by unfold walshChar; simp [(Finset.mem_filter.mp hα).2]
        rw [this, Finset.sum_const, nsmul_eq_mul]; ring
      have hT : ∑ α ∈ T, walshChar d α = (T.card : ℚ) := by
        have : ∑ α ∈ T, walshChar d α = ∑ _α ∈ T, (1 : ℚ) :=
          Finset.sum_congr rfl fun α hα => by
            unfold walshChar
            have hne := (Finset.mem_filter.mp hα).2
            cases h : parityBit d α <;> simp_all
        rw [this, Finset.sum_const, nsmul_eq_mul]; ring
      change (∑ α ∈ S, _) + (∑ α ∈ T, _) = _
      rw [hS, hT]; ring
    have htot : (S.card : ℚ) + (T.card : ℚ) = (2 ^ m : ℚ) := by
      have h := Finset.card_filter_add_card_filter_not
        (s := (Finset.univ : Finset (Fin (2 ^ m)))) (fun α => parityBit d α = true)
      have hnat : S.card + T.card = 2 ^ m := by simpa [S, T] using h
      exact_mod_cast hnat
    have h2S : (2 : ℚ) * (S.card : ℚ) = (2 ^ m : ℚ) := by
      rw [Nat.cast_pow, Nat.cast_ofNat] at hunif
      have hne : (2 ^ m : ℚ) ≠ 0 := by positivity
      have := (div_eq_div_iff hne (by norm_num)).mp hunif
      change (S.card : ℚ) * 2 = (1 : ℚ) * 2 ^ m at this
      linarith
    linarith

private lemma walshCoeff_eq_sum_pointProb {n m : ℕ} (h : Fin (2 ^ n) → Fin (2 ^ m))
    (α : Fin (2 ^ m)) :
    walshCoeff h α = ∑ y : Fin (2 ^ m), pointProb h y * walshChar α y := by
  unfold walshCoeff pointProb
  have hfib : ∑ s : Fin (2 ^ n), walshChar α (h s) =
      ∑ y : Fin (2 ^ m), ((Finset.univ.filter fun s : Fin (2 ^ n) => h s = y).card : ℚ) *
        walshChar α y := by
    rw [← Finset.sum_fiberwise_of_maps_to (t := Finset.univ) (g := h) (fun _ _ => Finset.mem_univ _)]
    refine Finset.sum_congr rfl fun y _ => ?_
    have hc : ∑ s ∈ Finset.univ.filter (fun s => h s = y), walshChar α (h s) =
        ∑ _s ∈ Finset.univ.filter (fun s => h s = y), walshChar α y :=
      Finset.sum_congr rfl fun s hs => by rw [(Finset.mem_filter.mp hs).2]
    rw [hc, Finset.sum_const, nsmul_eq_mul]
  change (∑ s : Fin (2 ^ n), walshChar α (h s)) / (2 ^ n : ℚ) = _
  rw [hfib, Finset.sum_div]
  refine Finset.sum_congr rfl fun y _ => by ring

private lemma walshCoeff_zero {n m : ℕ} (h : Fin (2 ^ n) → Fin (2 ^ m)) :
    walshCoeff h ⟨0, pow_pos (by decide) m⟩ = 1 := by
  change (∑ s : Fin (2 ^ n), walshChar ⟨0, pow_pos (by decide) m⟩ (h s)) / (2 ^ n : ℚ) = 1
  have h1 (y : Fin (2 ^ m)) : walshChar ⟨0, pow_pos (by decide) m⟩ y = 1 := by
    rw [walshChar, parityBit_zero_left]
    rfl
  simp only [h1, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one,
    Nat.cast_pow, Nat.cast_ofNat, div_self (by positivity : (2 ^ n : ℚ) ≠ 0)]

/-- **Walsh–Plancherel Collision-Probability Identity (`Theorem 3`):**
`Coll(h) = 2^{-m} · ∑_α (walshCoeff h α)^2`. -/
theorem collisionProb_eq_walsh_sum {n m : ℕ} (h : Fin (2 ^ n) → Fin (2 ^ m)) :
    collisionProb h =
      ((1 : ℚ) / (2 ^ m : ℚ)) * ∑ α : Fin (2 ^ m), (walshCoeff h α) ^ 2 := by
  have hsum : ∑ α : Fin (2 ^ m), (walshCoeff h α) ^ 2 = (2 ^ m : ℚ) * collisionProb h := by
    have hexp : ∀ α : Fin (2 ^ m),
        (walshCoeff h α) ^ 2 =
          ∑ y : Fin (2 ^ m), ∑ z : Fin (2 ^ m),
            pointProb h y * pointProb h z * (walshChar α y * walshChar α z) := by
      intro α
      rw [sq, walshCoeff_eq_sum_pointProb, Finset.sum_mul]
      refine Finset.sum_congr rfl fun y _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun z _ => by ring
    simp_rw [hexp]
    rw [Finset.sum_comm]
    have hinner : ∀ y : Fin (2 ^ m),
        ∑ α : Fin (2 ^ m), ∑ z : Fin (2 ^ m),
            pointProb h y * pointProb h z * (walshChar α y * walshChar α z) =
          (2 ^ m : ℚ) * (pointProb h y) ^ 2 := by
      intro y
      rw [Finset.sum_comm]
      have hterm : ∀ z : Fin (2 ^ m),
          ∑ α : Fin (2 ^ m), pointProb h y * pointProb h z * (walshChar α y * walshChar α z) =
            if y = z then (2 ^ m : ℚ) * (pointProb h y) ^ 2 else 0 := by
        intro z
        rw [← Finset.mul_sum, walshChar_orthogonality]
        split_ifs with hyz
        · subst hyz; ring
        · ring
      simp_rw [hterm]
      rw [Finset.sum_eq_single y]
      · simp
      · intro z _ hzy; simp [Ne.symm hzy]
      · intro hy; exact absurd (Finset.mem_univ y) hy
    simp_rw [hinner, ← Finset.mul_sum]
    rfl
  rw [hsum]
  have hne : (2 ^ m : ℚ) ≠ 0 := by positivity
  field_simp [hne]

/-- **Walsh–Plancherel Collision-Bias Decomposition:**
`Coll(h) = 2^{-m} + 2^{-m} · ∑_{α ≠ 0} (walshCoeff h α)^2`. -/
theorem collisionProb_eq_inv_card_add_nonzero_walsh {n m : ℕ} (h : Fin (2 ^ n) → Fin (2 ^ m)) :
    collisionProb h =
      (1 : ℚ) / (2 ^ m : ℚ) +
        ((1 : ℚ) / (2 ^ m : ℚ)) *
          ∑ α ∈ Finset.univ.erase ⟨0, pow_pos (by decide) m⟩, (walshCoeff h α) ^ 2 := by
  rw [collisionProb_eq_walsh_sum]
  have hsplit := Finset.add_sum_erase Finset.univ (fun α : Fin (2 ^ m) => (walshCoeff h α) ^ 2)
    (Finset.mem_univ ⟨0, pow_pos (by decide) m⟩)
  rw [← hsplit, walshCoeff_zero, one_pow, mul_add, mul_one]

/-- **Uniform Collision Floor:** `2^{-m} ≤ Coll(h)` for every finite compression map `h`. -/
theorem collisionProb_ge_inv_card {n m : ℕ} (h : Fin (2 ^ n) → Fin (2 ^ m)) :
    (1 : ℚ) / (2 ^ m : ℚ) ≤ collisionProb h := by
  rw [collisionProb_eq_inv_card_add_nonzero_walsh]
  have hnn : 0 ≤ ((1 : ℚ) / (2 ^ m : ℚ)) *
      ∑ α ∈ Finset.univ.erase ⟨0, pow_pos (by decide) m⟩, (walshCoeff h α) ^ 2 :=
    mul_nonneg (by positivity) (Finset.sum_nonneg fun α _ => sq_nonneg _)
  linarith

end ToyCryptoBridge

end NormalityChecker.ConstraintSynthesis
