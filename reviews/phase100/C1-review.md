# Phase 100 Wave 2 Track C1 · Independent formal, controls and Hail Lean audit

**ACCEPT · 0 Blocker · 0 Major · 0 Minor**

**2026-12-30.** Reviewed commit `06831cd0cb24a5a8220df8d70c89cbbd59de1dbe`. This is an informed adversarial review of Track C after reading the Phase 100 dispatch §§ C.2, C.4 and C.5, the frozen C0 first pass, the Lean module and the owner note. Cross-model review is not independent human peer review. Lean kernel checking is not independent human peer review. Finite arithmetic checks cover only the tested inputs.

The search-free strict-half construction and the unsteered mixed construction both carry an integer height bound on the same witness that meets the discrepancy inequality. The four concrete specializations for √2 and φ use the explicit constants `K = 24, 60, 13, 12` and assume only the stated horizon.

| Component | Verdict | Decisive check |
|---|---|---|
| Strict-half height | ACCEPT | `quadratic_irrational_strict_half_bounded` places `b ≤ 2^(K N (⌈log₂(N+1)⌉+1))` inside the shared existential with the exact `1/(4N)` star margin. |
| Mixed height | ACCEPT | `NormNegOneUnitData.unsteered_bounded` places `b ≤ 2^(K N²)` inside the shared existential with the below-endpoint margin `3/4 − 13/(16N)`. |
| Concrete-Roots | ACCEPT | `sqrt_two_strict_half_bounded`, `phi_strict_half_bounded`, `sqrt_two_unsteered_three_quarters_bounded` and `phi_unsteered_three_quarters_bounded` use `K = 24, 60, 13, 12` and no extra arithmetic hypotheses. |
| C0 height predicate | ACCEPT | Dropping the height conjunct, substituting unrestricted existence, or changing `K = 24` to `23` is a type mismatch. The bound is part of the advertised theorem. |
| Controls | ACCEPT | Isolated verifier runs match the 5,133-byte transcript. Negative, nonmonic, sign, aliasing, order-of-choice, both √34 denominators, extreme-versus-star and time-four fixtures fail for the named reasons. |
| Docs-Scope | ACCEPT | The note states the Weyl objection, keeps the Lean claims at height plus discrepancy, and leaves runtime, steering and fixed-base statements at their earlier evidence levels. |
| Hail-Replay | ACCEPT | Isolated Lean 4.36.0 build, warning-as-error compile, kernel replay and exhaustive axiom audit passed. Scratch directories were removed. |

## Intended assertion

C0 required that a changing-base discrepancy theorem bind an explicit height, a named construction, or a deterministic resource bound inside the formal predicate. Dispatch § C.2 asks for the exact strict-half margin for every real quadratic irrational and every `N ≥ 3`. Dispatch § C.4 asks for a Lean theorem connecting the successful base to an explicit recurrence index and an integer size bound, with a second option of the unsteered mixed quadratic bit bound and its below-endpoint margin. Dispatch § C.5 asks for independent finite controls, including negative and nonmonic inputs, a wrong sign, insufficient frequency spacing, steering before the final index, both √34 denominators, a star-versus-extreme split, and a time-four check.

Observations are the fractional parts of `bⁱ x` for `0 ≤ i < N`, including time zero. Star discrepancy tests initial intervals `[0, c)`. Extreme discrepancy tests every half-open interval, equivalently positive excess on circular arcs. Equality with a stated tolerance would pass; the theorems prove a strict excess.

The unrestricted Weyl supremum remains the C0 baseline: for irrational `x` and fixed `N ≥ 2`, `sup_b D_N(x; b) = 1` and `sup_b D_N^*(x; b) = max((N−1)/N, {x}, 1−{x})`. That argument supplies no cut-off of the sizes proved here.

## Strict-half height

The D0 generator still returns the Phase 99 witness. `d0_height` bounds that same integer by `R^((2 d.toNat + 2) N)` whenever the two rounded scales satisfy the displayed factor bound. `QuadraticUnitData.strict_half_of_budget` converts a dyadic budget `4 F ≤ 2^(3s)` into

```
∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
  b ≤ 2 ^ ((2 * d.toNat + 2) * s * N * (Nat.clog 2 (N + 1) + 1)) ∧
  ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b x N ∧
  1 / 2 < starDiscrepancy b x N
```

The general theorem `quadratic_irrational_strict_half_bounded` assumes only `1 ≤ A`, irrationality of `x`, and the quadratic equation. The constant `K` precedes the universal quantifier on `N`. The margin remains the Phase 99 charge `1/(4N)`, and `half_lt_margin` still lifts it strictly above `1/2` for `N ≥ 3`. The sharper `1/(8N)` charge of the steered construction is not used.

Independent arithmetic recovered the two concrete budgets. For √2, `d = 2`, `t₁ = 6` and gap `2√2`, the left side of the budget is about `3546.35 ≤ 2^12`, and `(2·2+2)·4 = 24`. For φ the module uses the integral unit `9 + 4√5` with `d = 5` and `t₁ = 18`; the left side is about `17183.70 ≤ 2^15`, and `(2·5+2)·5 = 60`. Both specializations then apply `strict_half_of_budget` with those values of `s`.

## Mixed height

`odd_above` selects the least odd index whose unit power exceeds the unsteered threshold and pays at most a factor `u²`. `bounded_index` converts the dyadic hypotheses on `u² (32 G + 1)` and `4 A` into `u^k ≤ 2^((r+j+1) N)`. With `q = 1` and even scale `m ≤ 3N/2`, `unsteered_of_budget` accepts any `K` satisfying `j + 3(r+j+1) ≤ 2K` and returns

```
∀ N : ℕ, 2 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ b ≤ 2 ^ (K * N ^ 2) ∧
  3 / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b x N
```

The designated set remains `{0 ≤ i < N : 4 ∤ i}`. The theorem approaches three quarters from below. It asserts neither a star bound nor the endpoint `3/4 + 1/(8N)`.

For √2, `u = 1+√2`, `r = 5` and `j = 2` give `2 + 3(5+2+1) = 26 ≤ 26`, so `K = 13`. For φ, `u = φ`, `r = 4` and `j = 2` give `2 + 3(4+2+1) = 23 ≤ 24`, so `K = 12`. Independent floating checks of the two mixed budgets sat strictly below `2^10` and `2^8`. The compiled proofs discharge those budgets by the same square-root bounds used in the module.

## Concrete roots and negative types

Independent definitional comparison confirmed the four advertised types:

```
∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
  b ≤ 2 ^ (24 * N * (Nat.clog 2 (N + 1) + 1)) ∧
  ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) <
    starDiscrepancy b (Real.sqrt 2) N ∧
  1 / 2 < starDiscrepancy b (Real.sqrt 2) N
```

and the same shape with `K = 60` and `phi`. The mixed specializations are

```
∀ N : ℕ, 2 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ b ≤ 2 ^ (13 * N ^ 2) ∧
  3 / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 2) N
```

and the same shape with `K = 12` and `phi`. None of the four statements carries a unit, Pell, budget or steering binder.

Three mismatched signatures were compiled against the √2 declarations and rejected: the strict-half conclusion with the height conjunct removed; the mixed conclusion with the height conjunct removed; and the strict-half conclusion with `K = 23`. Rejection of a mismatched signature is a statement check. It is not a refutation of a stronger unrestricted-base conjecture, which C0 already records as a classical Weyl corollary.

## Note, locators and scope

`notes/phase100/QuadraticSize/README.md` states the two kernel-verified height theorems, defines the samples and both discrepancies, and records the four explicit constants. The five-point √2 example was reconstructed independently: the D0 indices `m = 2`, `a = 17`, `c = 12`, `k = 13` give the printed 169-bit base, and the five orbit cells match the transcript. Times 1, 2 and 3 lie in `[0, 1/20)`. The mixed √2 and both φ five-point orbits likewise match.

The note answers the C0 objection in ordinary language. The successful integers come from trace recurrences with controlled indices. Qualitative Weyl equidistribution is cited as the reason a bare existential would be idle, and the note makes no priority claim.

The Lean module proves the two integer inequalities and the accompanying discrepancy statements. Bit-operation counts, the GF-714 search ceiling, the steered `3/4 + 1/(8N)` bound, the one-sided star upgrade and any fixed-base conclusion remain at the evidence levels named in the note. A height bound is not treated as a runtime theorem. Changing the base at every horizon gives no fixed-base normality statement and no benchmark change.

The Lean, note, verifier and expected-output Git blobs contain 0 CR bytes and match the SHA-256 values recorded in the note, including Lean `88ec5f5b9849ae89e1494fe4f54b59cfda684749eb61fe687b95d27cdef2b20e` and expected stdout `1810901e831fb26fa9531aefe22e292b760fea4a8f58e3e29c4c36387e28a3fc`. None of the four audited files contains a private path, host path or local filesystem URI.

## Independent verifier replay

The verifier was copied into isolated scratch on Windows and on the remote Linux build server. Each host ran

- `python3 -I -B verify.py`
- `python3 -I -B -O verify.py`
- `python3 -I -B verify.py --self-test`
- `python3 -I -B -O verify.py --self-test`

Windows used CPython 3.12.2. The Linux host used CPython 3.14.4. Every run exited 0 with empty stderr and 0 CR bytes. Both ordinary runs matched `expected.txt` byte for byte: 5,133 bytes, SHA-256 `1810901e831fb26fa9531aefe22e292b760fea4a8f58e3e29c4c36387e28a3fc`. Both self-tests rejected the eight built-in corruptions for the specified reasons. An independent AST walk found no float or complex literals, no `float`/`complex`/`eval`/`exec` names, no true division and no `assert`.

Scratch mutations of a floating literal, a broken √2 height constant, a false D0 margin, a broken mixed height constant, and a disabled time-four counterfactual each exited nonzero for the intended `Invalid` reason on both hosts.

The finite transcript checks the four numerical Lean height bounds at the listed horizons. Those measurements remain finite certificates.

## Independent Hail replay

The reviewed tree was rebuilt in an isolated Lean 4.36.0 directory. Only the shared package cache was copied. Mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` matched `lake-manifest.json`. The shared cache directory was left unmodified.

- `lake build --wfail NormalityChecker.Phase99StrictHalf NormalityChecker.Phase99MixedTraces`
- `lake env lean -DwarningAsError=true -o .lake/build/lib/lean/NormalityChecker/Phase100QuadraticSize.olean NormalityChecker/Phase100QuadraticSize.lean`
- `lake env leanchecker -v NormalityChecker.Phase100QuadraticSize`

The dependency build completed 7,595 jobs. The new module compiled with zero warnings. Kernel replay of the new module succeeded.

An independent consumer compared the two general bounded theorems and the four concrete specializations by direct assignment to the expected types above. An exhaustive `Lean.collectAxioms` walk over every constant of `NormalityChecker.Phase100QuadraticSize` found only `{propext, Classical.choice, Quot.sound}`. The walk reported 11 source-public theorems, 11 manifest-indexable theorems, 13 user-visible names after excluding private names and `Name.isInternalDetail`, and 62 total declarations, of which 60 are theorems. The weaker `Name.isInternal` exclusion gives 18. The `sorryAx` count was 0.

The scratch directory was deleted. A subsequent existence check confirmed that the directory was absent.

## Remaining integration

This commit adds the public module and the owner note. Library-root import, build-unit registration, owner-replay identifiers and registry entries remain for later integration. Those omissions are outside the four audited files. They do not alter the kernel statements.

## Evidence labels

`quadratic_irrational_strict_half_bounded`, `NormNegOneUnitData.unsteered_bounded`, and the four √2 and φ specializations are kernel-verified Lean theorems. The worked orbits and control transcript are finite certificates of the listed inputs. The bit-operation estimates, the GF-714 search ceiling, the steered extreme bound above three quarters, and the paper star and norm-minus-two arguments remain at the evidence levels named in the note.

Cross-model review is not independent human peer review. Lean kernel checking is not independent human peer review.
