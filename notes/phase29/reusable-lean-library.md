# Phase 29 Track E4: Reusable Lean 4 Digit-Distribution Library Map & Worked Examples

**Baseline:** Lean 4 / Mathlib `v4.36.0` (built, axiom-audited, and independently replayed via `leanchecker` on remote Linux host `hail`, never WSL).\
**Scope:** Promotes and extends the audited 18-edge infrastructure inventory of `GF-75` ([notes/phase28/applications-and-demonstrations.md](../phase28/applications-and-demonstrations.md#g4-lean-4-software-infrastructure)) into a developer-oriented reusable library map covering the Phase 20–29 additions (`Base256Lambert`, `ReciprocalPeriodicity`, `PellOstrowskiOrbit`, and the new Phase 29 modules `ModularHyperbolaBijection` and `ConstraintSynthesis`).\
**Honesty note:** This document catalogues audited Lean 4 modules inside this repository and identifies credible candidates for future upstream extraction to Mathlib or standalone Lean packages. It makes no claim of upstream Mathlib acceptance. **Cross-model review is not independent human peer review.**

---

## 1. Core Reusable Subsystems and Dependency Graph

Arrows point from an imported foundation module to downstream consumers. All listed modules compile with zero `sorry`, zero warnings, and standard axioms (`propext`, `Classical.choice`, `Quot.sound`) only.

```text
1. Digit Sums, Carry Normalization & NAF Signed-Digit Arithmetic
   HigherOrderTower ──▶ DigitMassTransfer ──▶ NafGeometricTransfer ──▶ LambertDisjunctivity
   Phase22Cores ─────────────────────────────▶ NafGeometricTransfer
   CharacterLambertTransfer ─────────────────────────────────────────▶ LambertDisjunctivity
   NafGeometricTransfer + LambertDisjunctivity + ExpansionArchitecture ──▶ Base256Lambert

2. Carry Gauges, Rational Prefixes & Finite-Ring Reciprocal Periodicity
   HigherOrderTower, FourierTest, RationalWeights ──▶ ExpansionArchitecture ──▶ ReciprocalPeriodicity
   RetirementDenominator (shifted rational prefixes & reduced denominators)

3. Extreme Discrepancy Geometry, Weyl Criterion & Joint Box Uniformity
   Analysis/Weyl (Apache-2.0 port of Trevor Morris)
   Basic ──▶ RectangleFrequency ──▶ JointWeyl ──▶ StonehamJoint, LocalizedJoint
   SharpTranslation ──▶ DiscrepancyGeometry (1 − D_N pseudometric & Lipschitz bounds)
   SharpDiscrepancy, JointWeyl ──▶ Phase17DiscrepancyBounds

4. Determinant & Prime-Local Valuation Arithmetic
   Correlations ──▶ ToeplitzDeterminants (orbit Gram matrices, Cauchy–Binet, block PSD bounds)
   LogTwo ────────▶ HankelDeterminants (prime-local rank-defect determinant valuation v_p(det H) ≥ −rank)

5. Ostrowski / Pell Dynamics, Modular Hyperbolas & Distributional Constraint Synthesis (Phases 28–29)
   PellOstrowskiOrbit (Pell–Ostrowski readout, k_Pell = 1 ground-density equivalence, doubling descent/dwell)
   ModularHyperbolaBijection (zero-Kloosterman modular-hyperbola bijection, transfer-operator monotonicity & certificate lemma)
   ConstraintSynthesis (finite-word stationary distributions, exact rational LP Farkas dual soundness, compactness/finite-intersection, E*(4) carry-transfer theorem)
```

---

## 2. Reusable API Inventory by Mathematical Domain

| Domain | Module(s) | Key Reusable Declarations | Upstream Extraction Readiness |
| --- | --- | --- | --- |
| **Carry & Digit-Sum Arithmetic** | [`DigitMassTransfer.lean`](../../NormalityChecker/DigitMassTransfer.lean) | `digitSum_add_add_carries`, `digitSum_add_le`, `nonzeroDigits_add_le`, `signedWeight_add_le`, `transitions_add_le` | **High** — self-contained integer/natural arithmetic; only needs alignment with Mathlib `Nat.digits` conventions. |
| **Canonical Non-Adjacent Form (NAF)** | [`NafGeometricTransfer.lean`](../../NormalityChecker/NafGeometricTransfer.lean), [`ExpansionArchitecture.lean`](../../NormalityChecker/ExpansionArchitecture.lean) | `nafDigit`, `nafDigit_mul_nafDigit_succ`, `nafWeight_eq_signedWeight`, `nine_mul_blockWeightSum`, `blockWeight_average` | **High** — completely independent of Lambert series; directly usable in signed-digit / cryptographic-arithmetic formalizations. |
| **Carry-Gauge Telescoping** | [`ExpansionArchitecture.lean`](../../NormalityChecker/ExpansionArchitecture.lean) | `gauge_partial_sum`, `carry_gauge_iff`, `gauge_unique`, `subproduct_expand` | **High** — algebraic telescoping identity over any field with $b \ne 0$. |
| **Word Planting & Radix Transport** | [`LambertDisjunctivity.lean`](../../NormalityChecker/LambertDisjunctivity.lean), [`Base256Lambert.lean`](../../NormalityChecker/Base256Lambert.lean) | `wordAt_lambertSeries_of_planted`, `disjunctive_two_pow_iff`, `normalIn_of_normalIn_pow` | **Medium** — `disjunctive_two_pow_iff` and `normalIn_of_normalIn_pow` are general; planting lemmas use local `lambertSeries` conventions. |
| **Discrepancy Pseudometric & Joint Weyl** | [`DiscrepancyGeometry.lean`](../../NormalityChecker/DiscrepancyGeometry.lean), [`JointWeyl.lean`](../../NormalityChecker/JointWeyl.lean), [`Analysis/Weyl.lean`](../../NormalityChecker/Analysis/Weyl.lean) | `discDist_triangle`, `discDist_eq_zero_iff`, `radixDiscrepancy_lipschitz`, `rectangle_of_scalar_normal`, `equidistributed_of_weyl` | **Medium–High** — clean abstract discrepancy API; benefits from standardizing extreme vs. star discrepancy conventions. |
| **Prime-Local Matrix Rank Valuation** | [`HankelDeterminants.lean`](../../NormalityChecker/HankelDeterminants.lean) | `int_pow_dvd_det_of_rank_le`, `ratMatrix_det_padicValRat_ge_neg_rank_of_int`, `ratMatrix_det_padicValRat_ge_neg_rank` | **High** — general $p$-adic matrix rank-defect valuation bound once decoupled from `LogTwo`. |
| **Finite Gram & Cauchy–Binet Inequalities** | [`ToeplitzDeterminants.lean`](../../NormalityChecker/ToeplitzDeterminants.lean) | `posSemidef_det_fromBlocks_le`, `det_mul_eq_sum_powersetCard`, `orbitGram_det_eq_cauchy_binet`, `oneSubAlphaI_add_alphaJ_det` | **High** — general finite-matrix linear algebra over Mathlib `Matrix`. |
| **Finite-Ring Power-Series Periodicity** | [`ReciprocalPeriodicity.lean`](../../NormalityChecker/ReciprocalPeriodicity.lean) | Hensel root lifting over `ZMod (p^t)`, exact LTE minimal period & onset theorems (`recipCoeff_composite_minimalPeriod_and_onset`) | **Medium** — modular Hensel/LTE periodicity engine reusable for rational/automatic power series modulo $p^t$. |
| **Pell–Ostrowski Orbit Dynamics** | [`PellOstrowskiOrbit.lean`](../../NormalityChecker/PellOstrowskiOrbit.lean) | `pell_bit_readout`, `sqrtTwo_discrepancy_iff_ground_density`, `pell_doubling_descent_ge_three`, `pell_doubling_max_dwell_three` | **Medium** — reusable template for quadratic-irrational Ostrowski doubling systems. |
| **Modular Hyperbola & Transfer Operators** | [`ModularHyperbolaBijection.lean`](../../NormalityChecker/ModularHyperbolaBijection.lean) | Zero-Kloosterman bijection horizontal-strip count ($\le \lfloor H \rfloor + 1$ and exact equality on $[1, q-1]$), continuant supermultiplicativity, Mayer transfer-operator Certificate Lemma & grid-certificate soundness | **High** — general number-theoretic & dynamical-systems primitives with zero external inputs. |
| **Rational LP Farkas & Constraint Synthesis** | [`ConstraintSynthesis.lean`](../../NormalityChecker/ConstraintSynthesis.lean) | Finite-word stationary polytopes, exact rational Farkas dual-certificate soundness, compactness/finite-intersection principle, combined-constraint impossibility theorems, `E*(4)` elementary carry-transfer theorem | **High** — reusable certified rational-LP verification kernel for symbolic dynamics & ergodic optimization. |

---

## 3. Worked Examples (Reproducible on `hail` via `lake env lean --stdin`)

### Example 1: Carry-Sum Identity and NAF Non-Adjacency
```lean
import NormalityChecker.DigitMassTransfer
import NormalityChecker.NafGeometricTransfer

open NormalityChecker

-- Base-2 digit sum plus carry count equals sum of digit sums:
example :
    DigitMassTransfer.digitSum 2 (7 + 3) + DigitMassTransfer.carries 2 0 7 3 =
    DigitMassTransfer.digitSum 2 7 + DigitMassTransfer.digitSum 2 3 := by
  simpa using DigitMassTransfer.digitSum_add_add_carries 2 7 3 (by decide)

-- Canonical NAF never has two adjacent nonzero digits:
example (a : ℤ) (i : ℕ) :
    NafGeometricTransfer.nafDigit a i * NafGeometricTransfer.nafDigit a (i + 1) = 0 :=
  NafGeometricTransfer.nafDigit_mul_nafDigit_succ a i
```

### Example 2: Prime-Local Matrix Rank-Defect Valuation & Discrepancy Triangle Inequality
```lean
import NormalityChecker.DiscrepancyGeometry
import NormalityChecker.HankelDeterminants
import NormalityChecker.Base256Lambert

open NormalityChecker

-- Finite discrepancy pseudometric triangle inequality:
#check DiscrepancyGeometry.discDist_triangle

-- General p-adic valuation lower bound v_p(det H) ≥ -rank(p H mod p):
#check HankelLogTwo.ratMatrix_det_padicValRat_ge_neg_rank_of_int

-- Power-radix transfer: NormalIn (b^r) x → NormalIn b x:
#check NormalityChecker.normalIn_of_normalIn_pow
```

### Example 3: Carry-Gauge Equivalence & Quadratic-Field Normality Invariance
```lean
import NormalityChecker.ExpansionArchitecture

open NormalityChecker

-- Telescoping carry-gauge identity over any field with b ≠ 0:
#check ExpansionArchitecture.gauge_partial_sum

-- Full rational-affine normality invariance: NormalIn b x ↔ NormalIn b (r * x + q):
#check ExpansionArchitecture.normal_affine_rat_iff

-- Complete equivalence of all irrational elements of ℚ(√D):
#check ExpansionArchitecture.quadratic_field_all_irrationals_equiv
```

---

## 4. Verification and Audit Workflow

To audit any theorem above against the exact pinned toolchain (`v4.36.0`) on a Linux build host (`hail:~/math-research-build` in this workspace):

```sh
export PATH="$HOME/.elan/bin:$PATH"
lake build
lake env lean Audit.lean
lake env leanchecker NormalityChecker.ModularHyperbolaBijection
lake env leanchecker NormalityChecker.ConstraintSynthesis
```

The module imports bring every public theorem into the axiom scan in [Audit.lean](../../Audit.lean) and indexed in [docs/theorems.md](../../docs/theorems.md) and [docs/data/declarations.json](../../docs/data/declarations.json).
