# Phase 83 · Independent Lean 4 audit G3b: `NormalityChecker/Phase83FieldReduction.lean`

**Verdict: PASS WITH MINOR NOTES.** All 20 public declarations type-check under `-DwarningAsError=true` on Hail. Each depends only on a subset of `[propext, Classical.choice, Quot.sound]`. The file has no `sorry`, `admit`, `axiom` or `native_decide`. The statements match `docs/phase83-fields.md` §§A1, A2 and E. The notes below are documentation and bookkeeping points. None is a mathematical defect.

**Cross-model review is not independent human peer review.** This is an AI audit. It does not change any benchmark status.

- Reviewed commit: `83642843142ef0596e7cece574577320c5c87e6f`, tree `d19972089d99dc2053f770ec81ba73e7edf6f600`. Both were checked with `git rev-parse` before editing.
- Reviewed blob (`git show HEAD:NormalityChecker/Phase83FieldReduction.lean`): 488 lines, LF, SHA-256 `908331f8a76f233262ddf9ad512dfb3e6bcf19f08dd5443a73632b3a06805fcf`.
- Review commit: the commit that adds this file. Its SHA is reported in the hand-off message, since a file cannot name its own commit.

## Evidence labels

| Content | Label |
| --- | --- |
| Every declaration, as a Lean statement | Kernel-verified, with the three standard axioms only |
| The conclusions of `finite_fraction`, `denominator_ne_zero`, `ground_field_descent`, `transcendental_iff_outside`, `outside_iff_nonconstant`, `irrational_iff_transcendental`, `irrational_not_mem`, `log_two_not_mem` | Kernel-verified. They assume `AlgebraicIndependent` as a hypothesis. They do not construct it. |
| `log_two_irrational` | Kernel-verified and **unconditional**. It has no hypotheses. |
| `independent_iff_irrational_rows`, `independent_iff_transcendental_rows` (the latter assumes `AlgebraicIndependent`), `product_character`, `additive_character`, `quotient_character`, `quotient_rows_iff_irrational` | Kernel-verified, algebraic. The section E results assume only `Transcendental F z`. |
| `image_of_outside`, `scalar_equivalences`, `independent_iff_normal_rows`, `rows_iff_ground_rows` | Kernel-verified implications **conditional** on `RationalImages` (the analytic input) and on `AlgebraicIndependent` |
| Existence of an independent log-series family, the proof of `RationalImages` for normality (LS-31), the Weyl criterion, dimension and probability statements | **Not in this file.** These are paper proofs (module docstring). |

## Declaration audit

All declarations sit in `NormalityChecker.Phase83FieldReduction`. "Axioms" lists the output of `#print axioms`.

| # | Declaration | Doc | Hypotheses and non-vacuity | Faithfulness, casts and degenerate cases | Axioms |
| --- | --- | --- | --- | --- | --- |
| 1 | `finite_fraction` | A1(1) | Needs only `x ∈ adjoin F P`. Independence is not assumed. | `n = 0` covers `P = ∅`. If the chosen denominator evaluates to 0, the proof replaces the presentation by `0/1`. So both `q ≠ 0` and `aeval q ≠ 0` really hold, which matches "nonzero both formally and at the tuple". The generators are distinct (`Fin n ↪ P`). | std 3 |
| 2 | `denominator_ne_zero` | A1(1) | `AlgebraicIndependent F (↑ : P → ℝ)`. Satisfiable, e.g. `P = ∅`. | A formally nonzero polynomial does not vanish at an embedded tuple. This is the exact content of "independence rules out poles". | std 3 |
| 3 | `ground_field_descent` | A1(5), A2 | Independence over the larger field `L`, with `[IsScalarTower F L ℝ]`. | Coefficient comparison at one index `d` with `q.coeff d ≠ 0` gives `p.coeff d / q.coeff d ∈ F`. This is the "one nonzero denominator coefficient" of the module docstring. The `x = 0`, `n = 0` and removable-pole cases are handled by `finite_fraction`. | std 3 |
| 4 | `transcendental_iff_outside` | A1(2) | Independence over `F`, `x ∈ adjoin F P`. | The direction "algebraic ⇒ in `F`" applies `ground_field_descent` with `L = algebraicClosure F ℝ`. The direction "in `F` ⇒ not transcendental" is trivial. No assumption on `x ≠ 0`. | std 3 |
| 5 | `outside_iff_nonconstant` | A1(2) | Same. | "Common factors" are covered. Constancy is formal: `p = C c * q`, with `c ∈ F`. Both directions check against `denominator_ne_zero`. `n = 0` is consistent (everything is constant). | std 3 |
| 6 | `RationalImages` (def) | A1–A2 | A `Prop`-valued definition. `N` is an arbitrary predicate and no independence is built in. | Quantifies over distinct generators, formally nonzero `q`, and formally nonconstant `p/q`. The case `n = 0` is vacuous, as it should be, because every pair is constant. The docstring says "nonzero denominators", but the definition only imposes `q ≠ 0` formally. Under independence (which every user supplies) this is the same as non-vanishing at the tuple. See note 1. | std 3 (a def) |
| 7 | `image_of_outside` | A2 (conditional) | Independence and `RationalImages F P N`, `x ∈ adjoin F P`, `x ∉ range (algebraMap F ℝ)`. | Uses `finite_fraction` and `outside_iff_nonconstant`. The conclusion `N x` is exactly the image hypothesis at the chosen presentation. No unproved input is hidden. | std 3 |
| 8 | `irrational_iff_transcendental` | A1(2) | Independence over `ℚ`, `x ∈ adjoin ℚ P`. | `Irrational` is `x ∉ range Rat.cast`. This is `transcendental_iff_outside` at `F = ℚ`. | std 3 |
| 9 | `scalar_equivalences` | A1(2) (conditional) | Independence, `RationalImages ℚ P IsAbsNormal`, and `hrat : ∀ q : ℚ, ¬ IsAbsNormal q`. | The hypotheses are the right ones. `hrat` is needed to go from normal to irrational, and it is stated as an assumption, not proved. `IsAbsNormal` is a free predicate variable, not a project definition. See note 2. The conclusion is irrational ⇔ transcendental ⇔ `IsAbsNormal x` on `adjoin ℚ P`. | std 3 |
| 10 | `irrational_not_mem` | A1(5) | Independence over `L : IntermediateField ℚ ℝ`, `x ∈ L`, `Irrational x`. | Any irrational element of `L` is excluded from `adjoin ℚ P`. If `P` is empty the conclusion is still true, since `adjoin ℚ ∅ = ℚ`. The existence of a `P` independent over `L` is **not** proved here. | std 3 |
| 11 | `log_two_irrational` | A1(5) | **None.** Closed statement `Irrational (Real.log 2)`. | See "log 2 audit" below. | std 3 |
| 12 | `log_two_not_mem` | A1(5) | Independence over `L` and `Real.log 2 ∈ L`. | It is `irrational_not_mem` composed with `log_two_irrational`. The unconditional part is exactly `log_two_irrational`. Independence over `L ∋ log 2` is an input. See note 3. | std 3 |
| 13 | `independent_iff_irrational_rows` | A1(3) | None except `v : Fin m → ℝ`. `m = 0` is consistent: both sides are true. | The relation is cleared over all of `Fin (m+1)`, including the coefficient of 1. The cast of `h i : ℤ` into `ℝ` is faithful, and there is no `Nat` subtraction. The row `h ≠ 0` is a nonzero function. | std 3 |
| 14 | `independent_iff_transcendental_rows` | A1(3) | Independence over `ℚ` and `v : Fin m → adjoin ℚ P`. | Closure of the field under integer rows is by `row_mem`. The step to transcendence is `irrational_iff_transcendental`. | std 3 |
| 15 | `independent_iff_normal_rows` | A1(3) (conditional) | Independence, `RationalImages ℚ P IsAbsNormal`, `hrat`. | This is the **scalar** row test only. The docstring correctly says that joint normality through Weyl stays on paper. | std 3 |
| 16 | `rows_iff_ground_rows` | A2 (conditional) | Independence over `F`, `RationalImages F P N`. | Matches "isolate exactly the integer combinations landing back in `F`". It assumes no exclusion of normal constants in `F`. The forward direction is trivial and the reverse uses `image_of_outside`. | std 3 |
| 17 | `product_character` | E, product | `Transcendental F z`, `a ∈ F`, `a ≠ 0`, `(h, k) ≠ 0`. `F` is an intermediate field of `ℝ/ℚ`. | The statement is about `h z + k (a/z)` with real division. `z ≠ 0` follows from transcendence. This covers `h = 0` and `k = 0`, so each marginal is included. `a ≠ 0` is needed and assumed, as the document says. | std 3 |
| 18 | `additive_character` | E, sum | `Transcendental F z`, `a ∈ F`, `h k : ℤ` arbitrary. | Both parts are correct without side conditions, including `a = 0` and `h = k`. The explicit `(h k : ℤ)` binders shadow the section variables. This is harmless. | std 3 |
| 19 | `quotient_character` | E, quotient | `Transcendental F z`, `a ∈ F`, `(h, k) ≠ 0`. | The vanishing locus is `h ≠ 0 ∧ a = ((-k/h : ℚ) : ℝ)`. The division is carried out in `ℚ` before casting, so there is no truncation. The case `h = 0` is excluded explicitly (`k ≠ 0` then gives a nonzero value). | std 3 |
| 20 | `quotient_rows_iff_irrational` | E, quotient | `Transcendental F z`, `a ∈ F`. | Rational `a = n/d` gives the obstructing row `(d, -n)`. Irrational `a` makes every nonzero row transcendental. This matches "a proportionality with rational coefficient gives a genuine obstruction". | std 3 |

"std 3" means a subset of `[propext, Classical.choice, Quot.sound]`. The Hail output shows all three for every declaration.

## `log_two_irrational` audit

- **Statement.** `Irrational (Real.log 2)`. It is a closed theorem with no hypotheses.
- **Hypotheses used inside.** Only `exp (log 2) = 2` (from Mathlib's `Real.exp_log`) and `log 2 > 0`.
- **Proof structure.**
  - `moment r n = ∫₀ʳ eˣ (x(r−x))ⁿ dx` is positive.
  - `moment_initial` gives `moment 0 = 1` and `moment 1 = 3r − 2`, using `eʳ = 2`. I rechecked `∫ eˣ x(r−x) = 3r − 2` by hand through the antiderivative `eˣ(x(r−x) − (r−2x))`.
  - `moment_rec` is the identity `m_{n+2} + (n+2)(4n+6) m_{n+1} = (n+2)(n+1) r² m_n`.
  - With `r = p/d` and `J_n = dⁿ m_n / n!` this becomes `J_{n+2} = p² J_n − d(4n+6) J_{n+1}`. This is rechecked by hand and agrees with `hrec`.
  - `J_0 = 1` and `J_1 = 3p − 2d` are integers, so every `J_n` is an integer by two-step induction.
  - Every `J_n` is positive.
  - For `n ≥ N > p²`, take the least value of `J` over indices `≥ N`, attained at some `n`. Then `J_{n+1} ≥ J_n`, and `p² ≤ 4n+6 ≤ d(4n+6)` gives `J_{n+2} ≤ 0`, a contradiction.
- **Truncation.** The recurrence is stated in `ℝ` with `(n : ℝ)` casts and no `Nat` subtraction. `Nat.factorial` appears only as a positive real divisor. The `n+2−1 = n+1` rewrite is discharged by `omega`.
- **Separation.** No `RationalImages`, no `AlgebraicIndependent`, and no analytic or probabilistic input appears in its dependency set. The closed `#print axioms` output (std 3) confirms this.
- **Independence from Mathlib.** The proof does not assume any Mathlib irrationality result for `log 2`.

## Imports and hygiene

- The file is a `module` with `public import` of Mathlib modules only (`RingTheory.AlgebraicIndependent.AlgebraicClosure`, `RingTheory.Localization.Module`, `NumberTheory.Real.Irrational`, `Analysis.SpecialFunctions.Log.Basic`, `Tactic.Ring`, `MeasureTheory.Integral.IntervalIntegral.FundThmCalculus`, `Analysis.SpecialFunctions.ExpDeriv`, `Analysis.Calculus.Deriv.Pow`, `Tactic.FieldSimp`, `Tactic.FunProp`, `Tactic.Linarith`). It imports no `NormalityChecker.*` module, so adding it to `NormalityLogSeries` cannot create a cycle.
- No other file references it (grep over `*.lean`, `*.toml`, `*.md`, `*.json`).
- `grep -E '\b(sorry|admit|axiom|native_decide)\b'` finds no matches.
- `set_option autoImplicit false` is on. The only options are that and `@[expose] public section`.
- The private declarations (`moment`, `moment_pos`, `moment_initial`, `moment_rec`, `row_mem`, `laurent_character`) are not part of the public count of 20.

## Notes (none blocking)

1. **`RationalImages` docstring.** It says "nonzero denominators" but quantifies over formally nonzero `q`. Without `AlgebraicIndependent`, `aeval q` could vanish and `N 0` would then be demanded. Every theorem in this file that uses it also assumes independence, so there is no mathematical error. A one-line docstring clarification ("formally nonzero, hence nonvanishing under independence") would prevent misreading by later phases.
2. **`IsAbsNormal` is only a variable name.** `scalar_equivalences` and `independent_iff_normal_rows` quantify over an arbitrary predicate. A reader may take the name as the project's absolute-normality definition. Lean does not prove that this predicate satisfies the hypotheses `RationalImages` or `hrat`. The latter holds for the real notion, since rationals are not absolutely normal, but this is outside the file. Consider renaming it `N`, or say so in the docstring.
3. **Conditional labelling.** `irrational_not_mem` and `log_two_not_mem` assume independence over the larger field `L`. The docstring of `log_two_not_mem` does not label that hypothesis as conditional the way the `RationalImages` results do. The unconditional content is `log_two_irrational` alone. The existence of a family `P` independent over `L ∋ log 2` is a paper input from A1(5). Registry text should keep this distinction.
4. **Section E scope.** `product_character`, `additive_character`, `quotient_character` and `quotient_rows_iff_irrational` prove transcendence over `F` and the exact vanishing loci. They do not prove normality, joint normality or the empirical-measure transfer question in §E ("Stronger test"). Those remain paper or open items. The Lean docstrings do not overclaim.
5. **Build-unit registration.** `NormalityChecker/Phase83FieldReduction.lean` is not yet listed in `docs/data/lean-units.toml`, so it is not in any generated unit library, audit or entry module. This is outside my write scope. The phase owner must register it and run `python3 scripts/lean_units.py sync` and `check` before closing the phase. The `NormalityLogSeries` unit exists. The module-level evidence above does not depend on that registration.
6. **Scope outside this review.** I did not rebuild the whole project, the declaration manifest or the portal. The Hail check below covers this one module only.

## Hail receipt

- Host: `hail` over `ssh -o BatchMode=yes`. WSL was not used. `~/wave3b-timing` and `~/phase83-hail` were not modified.
- The blob was streamed from `git show HEAD:...` into a private `mktemp -d /tmp/p83_g3b_rev.XXXXXX`, with removal by `trap`. Remote SHA-256 was `908331f8a76f233262ddf9ad512dfb3e6bcf19f08dd5443a73632b3a06805fcf`, equal to the local blob. CR count was 0.
- Run from `~/phase83-hail` with `PATH="$HOME/.elan/bin:$PATH"`.
- `lake env lean -DwarningAsError=true $TMP/Phase83FieldReduction.lean` exited with code 0 and printed no warnings or errors.
- A scratch copy of the same file with `#print axioms NormalityChecker.Phase83FieldReduction.<name>` appended for all 20 public declarations printed, for each, `[propext, Classical.choice, Quot.sound]`. Several lines wrapped across lines in the output. The wrapped lines list the same three axioms. No declaration depends on `sorryAx` or any other axiom.
