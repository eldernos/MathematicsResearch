# Phase 100 Wave 2 Track A · Independent formal, translation and Hail Lean audit

**ACCEPT · 0 Blocker · 0 Major · 0 Minor**

**2026-12-30.** Reviewed commit `311de9a65640007a99ac07e1a998334fea5436f7`. This is an informed adversarial review of Track A after reading the Phase 100 dispatch §A, the frozen A0 first pass, the Lean module and the owner note. Cross-model review is not independent human peer review. Lean kernel checking is not independent human peer review. Finite arithmetic checks cover only the tested inputs.

The two general steering closures, the three concrete roots, and both quadratic norm bridges survive. Qualitative Weyl steering supplies existence of a changing base only.

| Component | Verdict | Decisive check |
|---|---|---|
| General-Closures | ACCEPT | `oppositeNorm_strict` and `normNegTwo_strict` need compatible data, irrationality and `5 ≤ N`. No steering multiplier remains. |
| Concrete-Roots | ACCEPT | `sqrt34_strict`, `sqrt34_strict_three` and `sqrt3_strict` assume only `5 ≤ N`. The two √34 proofs use distinct records and share one conclusion type. |
| Norm-Bridges | ACCEPT | Coordinate hypotheses produce compatible order data. Abstract field membership stays on paper, as the note states. |
| Negative-Controls | ACCEPT | Wrong steering sign, missing `5 ≤ N`, and star-for-extreme substitution are each rejected as type mismatches. |
| Docs-Scope | ACCEPT | The note matches A0, keeps extreme discrepancy, and withholds bit-size, runtime, star and fixed-base claims. |
| Hail-Replay | ACCEPT | Isolated Lean 4.36.0 build, warning-as-error compile, kernel replay and exhaustive axiom audit passed. Scratch directories were removed. |

## Intended assertion

A0 asked which signed quartic steering premises in GF-719 can be removed from the verified Phase 99 inputs. For each natural horizon `N ≥ 5`, both constructions for √34 and the construction for √3 should give an integer base `b ≥ 2` with extreme interval discrepancy strictly above `3/4 + 1/(8N)`. The two general deductions need irrational `x` and the corresponding compatible records. Dispatch §A also asks for a field-to-data bridge if feasible, otherwise an exact paper remainder, and for negative checks of a wrong sign, a missing horizon restriction and a star-for-extreme substitution.

Observations are the fractional parts of `bⁱ x` for `0 ≤ i < N`, including time zero. Extreme discrepancy tests every half-open interval `[s, t)` in `[0, 1)`. Star discrepancy tests initial intervals `[0, c)`. Equality with the stated tolerance would pass; the theorems prove a strict excess.

## General closures

`exists_small_fract_fourth` returns `q ≥ 1` with fractional part in `(0, w)` for irrational β and positive `w`. The module takes `w = 1/(32N)`.

For opposite norms the signed coefficient is `−12 d⁴ A⁴ x`. The proof obtains irrationality of `12 d⁴ A⁴ x` from `Irrational.intCast_mul` and then applies `Irrational.neg`. In the printed proof term, the fourth-power window is therefore the negative window required by `OppositeNormData.conditional_steered_discrepancy`. For norm `−2` the coefficient is `+12 d⁴ A⁴ x`, matching `NormNegTwoData.conditional_steered_discrepancy`. Both `d` and `A` are at least 1, so the integer multiplier is nonzero.

Independent definitional comparison confirmed the A0 types:

```
∀ {x : ℝ} {D : QuadraticUnitData x} {O : QuadraticOrderData D},
  OppositeNormData O → Irrational x → ∀ {N : ℕ}, 5 ≤ N →
    ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N
```

and the same shape with `NormNegTwoData O`. Neither type contains `q` or a steering window. A0's zero-target objection remains answered: the records alone do not give a positive fractional part, and both general theorems keep `Irrational x`.

The Phase 99 designated set is `{1 ≤ i < N : 4 ∤ i} ∪ {4}`. Its cardinality is `N − ⌈N/4⌉ + 1`, and `4H ≥ 3N + 1` for `N ≥ 5`. Independent arithmetic for `5 ≤ N ≤ 40` recovered that count and the inequality `H/N − 1/(8N) ≥ 3/4 + 1/(8N)`, with equality at `N = 5`. The circular estimate is strict, including that endpoint.

## Concrete roots

The three concrete theorems have the A0 types, with no unit, order or steering binder:

```
∀ {N : ℕ}, 5 ≤ N →
  ∃ b : ℕ, 2 ≤ b ∧ (3 : ℝ) / 4 + 1 / (8 * (N : ℝ)) <
    radixDiscrepancy b (Real.sqrt 34) N
```

and the same statement with `Real.sqrt 3`. The printed proofs instantiate `sqrt34OppNormFive` (`α = 3 + √34`, `d = 5`, coefficient `−7500√34`), `sqrt34OppNormThree` (`α = 5 + √34`, `d = 3`, coefficient `−972√34`) and `sqrt3NormNegTwo` (`t = 1 + √3`, coefficient `+12√3`). Irrationality of √34 and √3 is proved inside the module. Type equality alone does not record which √34 denominator was used; the printed proof terms do. No relation between the two √34 bases is asserted.

The earlier H-24, H-25 and H-29 declarations remain conditional. The new names are distinct unconditional specializations.

## Norm bridges

`exists_sqrt_order` builds `QuadraticUnitData` and `QuadraticOrderData` for `ℤ[√D]` from `D ≥ 2`, nonsquare `D`, `A ≥ 1` and `A x = m + n √D`. Absolute values of a Pell solution give a unit `u > 1` of trace at least 4. The generator has trace 0. Irrationality of `x` uses nonsquare `D` and `n ≠ 0`.

For rational norm `−1`, the integer equation `a² − D b² = −d²` with `d ≥ 1` produces an opposite-norm witness of denominator `d`. For rational norm `−2`, `p² − D q² = −2 r²` with `r ≥ 1` produces `t = z/r` and `h = t²/2`, cleared by `d = 2 r²`. Independent comparison confirmed both coordinate theorems and both square-root specializations. The note correctly leaves the passage from abstract field membership to these coordinates on paper, and it makes no claim for a field lacking both witnesses.

## Negative controls

Three mismatched signatures were compiled against the new declarations and rejected:

- opposite-norm conclusion with a positive steering coefficient `+12 A⁴ x q⁴`;
- `sqrt34_strict` with the hypothesis `5 ≤ N` removed;
- `sqrt3_strict` with `Phase93Range.starDiscrepancy` in place of `radixDiscrepancy`.

The identifier `radixStarDiscrepancy` is absent from the library; the project's star predicate is `starDiscrepancy`. Rejection of a mismatched signature is a statement check. It is not a refutation of a stronger star or unrestricted-horizon conjecture.

## Note, locators and scope

`notes/phase100/SteeringClosure/README.md` states the kernel-verified changing-base extreme bound, defines the samples and extreme discrepancy, and records the signed coefficients. The worked radius argument matches the Phase 99 window: time-four error below `2ε` with `ε = 1/(32N)`, complementary interval, and the `N = 5` equality before strictness. Line locators for the new theorems, the Phase 99 conditional implications, `exists_small_fract_fourth` and the declaration filter agree with the source.

The note keeps the A0 limits. Qualitative steering gives no polynomial search ceiling for `q`, no output bit-length bound, no search-free runtime, and no cap `b ≤ 2ᴺ`. The circular argument allows hits on both sides of zero. A star bound above `3/4 + 3/(16N)` needs a separate one-sided estimate. The excess tends to zero. Changing the base at every horizon gives no fixed-base normality statement and no benchmark change.

The README working copy and Git blob contain 0 CR bytes. The Lean blob contains 0 CR bytes. Neither audited file contains a private path, host path or local filesystem URI.

## Independent Hail replay

The reviewed tree was rebuilt in an isolated Lean 4.36.0 directory. Only the shared package cache was copied. Mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` matched `lake-manifest.json`.

- `lake build --wfail NormalityChecker.Phase99OppositeNorms NormalityChecker.Phase99WeylSteering`
- `lake env lean -DwarningAsError=true -o .lake/build/lib/lean/NormalityChecker/Phase100SteeringClosure.olean NormalityChecker/Phase100SteeringClosure.lean`
- `lake env leanchecker -v NormalityChecker.Phase100SteeringClosure`

The import compile succeeded. The new module compiled with zero warnings. Kernel replay of the new module succeeded.

An independent consumer compared the two general theorems, the three concrete roots and both coordinate bridges by reflexivity against the A0 and coordinate types. An exhaustive `Lean.collectAxioms` walk over every constant of `NormalityChecker.Phase100SteeringClosure` found only `{propext, Classical.choice, Quot.sound}`. The walk reported 10 source-public theorems, 10 manifest-indexable theorems, 10 user-visible names and 40 total declarations. The `sorryAx` count was 0. The loaded import closure contained 27 project modules besides the new module.

The scratch directory was deleted. A subsequent existence check confirmed that the directory was absent.

## Remaining integration

This commit adds the public module and the owner note. Library-root import, build-unit registration, owner-replay identifiers and registry entries remain for later integration. Those omissions are outside the two audited files. They do not alter the kernel statements.

## Evidence labels

`oppositeNorm_strict`, `normNegTwo_strict`, `sqrt34_strict`, `sqrt34_strict_three`, `sqrt3_strict`, `quadratic_strict_of_norm_neg_one`, `quadratic_strict_of_norm_neg_two` and the two square-root specializations are kernel-verified Lean theorems. The translation from abstract field membership to integer coordinates remains a paper deduction, as the note states. Bit complexity, search-free runtime, the one-sided star upgrade and any fixed-base claim remain at their earlier evidence levels.

Cross-model review is not independent human peer review. Lean kernel checking is not independent human peer review.
