# Phase 83 · Independent Lean 4 audit G3c: `NormalityChecker/Phase83AnalyticAlgebraic.lean`

**Verdict: PASS WITH MINOR NOTES.** All 12 public declarations type-check under `-DwarningAsError=true` on Hail. Each depends only on a subset of `[propext, Classical.choice, Quot.sound]`. The file has no `sorry`, `admit`, `axiom` or `native_decide`. The statements match the scalar parts of Package C §3.1(2) and Package B §§2, 4, with the scope limits listed under *Notes*. None of the notes is a mathematical defect.

**Cross-model review is not independent human peer review.** This is an AI audit. It does not change any benchmark status.

- Reviewed commit: `dc443f6f82630098479c11bf1b4abbb8345d1f14`, tree `b38f15a075176937802d5f18941a8624286ff78a`. Both were checked with `git rev-parse` before editing.
- Reviewed blob (`git show HEAD:NormalityChecker/Phase83AnalyticAlgebraic.lean`): 220 lines, LF, SHA-256 `462c23d70589f0157a1a918a795e9a45d9544f29528fdbb176fa78b3ffc94cee`. The same hash was computed on Hail from the streamed bytes.
- Review commit: the commit that adds this file. Its SHA is reported in the hand-off message, since a file cannot name its own commit.
- The Windows working-tree copy has a different SHA-256 (`3b227a56…`) because it is checked out with CRLF. The blob is the audited object.

## Evidence labels

| Content | Label |
| --- | --- |
| Every declaration, as a Lean statement | Kernel-verified, with the three standard axioms only |
| `partialY_eval_ne_zero`, `partialT_eval_ne_zero` | Kernel-verified. They assume `Irreducible Φ`, `0 < Φ.natDegree`, `Transcendental F t` and `aevalAeval t α Φ = 0`. `partialT_eval_ne_zero` also assumes `partialT Φ ≠ 0`. They do not construct any of these. |
| `algebraic_branch_derivative` | Kernel-verified. It assumes a branch `g` that is differentiable at `t` and a root identity on a neighbourhood. It does not construct `g` (no implicit function theorem). |
| `derivative_descent` | Kernel-verified, **conditional** on the regular-point test `hregular` and the non-flatness hypothesis `hnonflat`, both abstract inputs. |
| Prop 2.1 (existence of Φ), Lemma 2.3 (charts), Theorem 1.2 (real closure), the multivariate `J_act` and gradient statements, the cutoff construction and the regular theorem B1 | **Not in this file.** Paper proofs. |

## Declaration audit

All declarations sit in `NormalityChecker.Phase83AnalyticAlgebraic`. "std 3" means a subset of `[propext, Classical.choice, Quot.sound]`. The Hail output lists all three for each declaration.

### Part I (algebraic; Package C §3.1(2))

| # | Declaration | Hypotheses and non-vacuity | Faithfulness, characteristic, truncation | Axioms |
| --- | --- | --- | --- | --- |
| 1 | `partialT` (def) | `Φ : F[T][Y]`, `F` any field. | `swap ∘ derivative ∘ swap` is the formal T-derivative of the coefficients. The private lemma `partialT_monomial` shows `partialT (monomial n p) = monomial n p.derivative`, which confirms the intent. | std 3 |
| 2 | `partialT_natDegree_lt` | `partialT Φ ≠ 0`. Satisfiable, e.g. `Φ = Y - T`. | The T-degree is `(swap Φ).natDegree`. Strict decrease holds because the derivative of `swap Φ` is nonzero, so `natDegree (swap Φ) ≠ 0`. This needs no characteristic assumption, and `hT` is the only guard. No `Nat` subtraction. | std 3 |
| 3 | `partialY_ne_zero` | `[CharZero F]`, `0 < Φ.natDegree`. | In characteristic 0, `Φ.derivative ≠ 0` iff `natDegree ≠ 0`. This is the only place where characteristic 0 is needed for non-vanishing. | std 3 |
| 4 | `partialY_coprime` | `[CharZero F]`, `Irreducible Φ` in `F[T][Y]`, `0 < Φ.natDegree`. Satisfiable, e.g. `Φ = Y² - T`. | The private lemma `fraction_coprime` uses `Irreducible.isPrimitive` (positive degree is needed to rule out the constant case), then Gauss's lemma `irreducible_iff_irreducible_map_fraction_map` to `F(T)[Y]`. A nonzero `Φ'` of smaller degree cannot be a multiple of `Φ`, so `¬Φ ∣ Φ'` and the images are coprime in the principal ideal domain `F(T)[Y]`. Irreducibility is essential and is used. | std 3 |
| 5 | `partialT_coprime` | `Irreducible Φ`, `0 < Φ.natDegree`, `partialT Φ ≠ 0`. No `CharZero`. | Divisibility in `F[T][Y]` transfers through `swap`, and the T-degree would then fail to drop. Same Gauss step as 4. Without `hT` the conclusion fails (`Φ ∣ 0`), so the hypothesis is not decorative. Characteristic 0 is not needed here, because `hT` replaces it. | std 3 |
| 6 | `exists_bezout_of_coprime` | `IsCoprime` of the two images over `RatFunc F`, with `Φ Ψ` arbitrary. | `IsLocalization.integerNormalization` clears denominators of both Bézout coefficients. It gives `U Φ + V Ψ = C R` with `R = a b ≠ 0` (each factor is a non-zero-divisor). The map-injectivity step is `Polynomial.map_injective` composed with `IsFractionRing.injective`. No truncation. It yields some nonzero `R ∈ F[T]`, not specifically the Sylvester resultant. See note 2. | std 3 |
| 7 | `partialY_eval_ne_zero` | `[CharZero F]`, `Irreducible Φ`, `0 < Φ.natDegree`, `Transcendental F t`, `aevalAeval t α Φ = 0`. Satisfiable, e.g. `Φ = Y - T` with `α = t = π` over `ℚ`. | The private lemma `eval_ne_zero_of_coprime` applies `aevalAeval t α` to the Bézout identity. `Φ ↦ 0`, and `Ψ ↦ 0` would force `aeval t R = 0`, which transcendence excludes. `aevalAeval t α (C R) = aeval t R` by `aevalAeval_C`. This is the scalar form of "∂_YΦ(t, α) ≠ 0". | std 3 |
| 8 | `partialT_eval_ne_zero` | As 7, plus `partialT Φ ≠ 0`, and no `CharZero`. | Same mechanism with `partialT_coprime`. This is the scalar form of "∂_{T_j}Φ(t, α) ≠ 0". | std 3 |
| 9 | `algebraic_branch_derivative` | `[CharZero F]`, `Irreducible Φ`, `0 < Φ.natDegree`, `partialT Φ ≠ 0`, `Transcendental F t`, `g` differentiable at `t` with `g t = α`, and `Φ(x, g x) = 0` on a neighbourhood `s ∈ 𝓝 t`. Satisfiable, e.g. `Φ = Y - T`, `g = id`, `t = π`. | The private lemma `hasDerivAt_aevalAeval` proves the chain rule `d/dx Φ(x, g x) = Φ_T + Φ_Y · g'` by induction on `Φ` (additivity, then monomials; `Nat` cast handled by `map_natCast`). The neighbourhood identity is turned into an eventual equality with the constant `0`, so the derivative is `0` (`HasDerivAt.unique`). The conclusion `deriv g t = -Φ_T / Φ_Y` is real division, with `Φ_Y ≠ 0` from 7. The product `deriv g t ≠ 0` uses 8. Root hypothesis at `t` itself is derived (`hval ▸ hroot t`). This matches Package C §3.1(2) "∂g/∂x_j(t) = −∂_{T_j}Φ(t, α)/∂_YΦ(t, α) ≠ 0" for one variable. | std 3 |

### Part II (analytic; Package B §§2, 4)

| # | Declaration | Hypotheses and non-vacuity | Faithfulness, noncircularity | Axioms |
| --- | --- | --- | --- | --- |
| 10 | `derivative_descent` | `N : ℝ → Prop` abstract, `hzero : ¬ N 0`, `hregular : ∀ m, iteratedDeriv (m+1) f t ≠ 0 → N (iteratedDeriv m f t)`, `hnonflat : ∃ k > 0, iteratedDeriv k f t ≠ 0`. Satisfiable, e.g. `N x := x ≠ 0` and `f = exp`. | Take the least `k = m + 1` from `Nat.find`. If `m > 0`, minimality gives `iteratedDeriv m f t = 0`, and `hregular m` gives `N 0`, contradicting `hzero`. So `m = 0`, and `deriv f t ≠ 0 ∧ N (f t)` follows from `iteratedDeriv_succ`. **Noncircular.** The conclusion `N (f t)` is derived only from `hregular` at the predecessor, never assumed. The regular-point test is an input, not a consequence. This is the scalar content of B4: "if k > 1, the regular test on the predecessor forces a zero limit … Consequently k = 1". `iteratedDeriv` carries the junk value `0` for non-differentiable points, but every use is guarded by `≠ 0`, so no junk is exploited. | std 3 |
| 11 | `iteratedDeriv_cutoff` | `χ =ᶠ[𝓝 t] 1`, no smoothness. Satisfiable, e.g. `χ = 1`. | `EventuallyEq.iteratedDeriv_eq` applied to `χ * f =ᶠ f`. Uses the pointwise product `(χ * f) x = χ x * f x`. The jet (all orders `m`, including `m = 0`) agrees at the centre. | std 3 |
| 12 | `deriv_cutoff` | Same. | Special case `m = 1` via `iteratedDeriv_succ`. | std 3 |

Private declarations (`partialT_monomial`, `fraction_coprime`, `eval_ne_zero_of_coprime`, `aevalAeval_monomial_real`, `hasDerivAt_aevalAeval`) are not part of the public count of 12.

## Axiom summary

Every one of the 12 public declarations reports `depends on axioms: [propext, Classical.choice, Quot.sound]` (the def `partialT` too). There is no extra axiom, no `sorryAx`, and no `Lean.ofReduceBool` (which `native_decide` would add). `grep -nE '\b(sorry|admit|axiom|native_decide)\b'` on the streamed blob returns no match (exit 1).

## Imports and hygiene

- The file is a `module`. Its `public import` lines are `Mathlib.Algebra.Polynomial.Bivariate`, `Mathlib.Analysis.Calculus.Deriv.Polynomial`, `Mathlib.Analysis.Calculus.Deriv.Pow`, `Mathlib.Analysis.Calculus.IteratedDeriv.Lemmas`, `Mathlib.FieldTheory.RatFunc.Basic`, `Mathlib.RingTheory.Algebraic.Basic` and `Mathlib.RingTheory.Polynomial.GaussLemma`. The plain imports are `Mathlib.Tactic.LinearCombination` and `Mathlib.Tactic.Ring`. It imports no `NormalityChecker.*` module, so adding it to `NormalityLogSeries` cannot create a cycle.
- A grep over `*.lean`, `*.toml`, `*.md` and `*.json` finds no other file naming `Phase83AnalyticAlgebraic`. The unit sync (`lean-units.toml`, generated entries) has not yet been run for it.
- `set_option autoImplicit false` is on. The only other option-like content is `@[expose] public section`.

## Hail receipt (21 December 2026)

- Access: `ssh -o BatchMode=yes hail`. No WSL. `~/wave3b-timing` was not touched, and `~/phase83-hail` was only read. `Linux 7.0.0-43-generic`, toolchain `leanprover/lean4:v4.36.0` from `~/phase83-hail/lean-toolchain`.
- The module bytes came from `git show HEAD:…` by stdin into a private `mktemp -d /tmp/p83_g3c_rev.XXXXXX`, removed by `trap … EXIT`. A first, aborted attempt with a malformed script left one directory whose name had a trailing carriage return. I removed it by hand. `ls -d /tmp/p83_g3c_*` now reports no match.
- SHA-256 on Hail: `462c23d70589f0157a1a918a795e9a45d9544f29528fdbb176fa78b3ffc94cee`. This equals the local blob hash.
- Four Mathlib modules had no cached `.olean` in `~/phase83-hail/.lake/packages/mathlib/.lake/build/lib/lean`: `Mathlib.Algebra.Polynomial.Derivation`, `Mathlib.RingTheory.Derivation.DifferentialRing`, `Mathlib.RingTheory.Derivation.MapCoeffs` and `Mathlib.Algebra.Polynomial.Bivariate`. I built them into the scratch dir, which held a symbolic-link overlay of the cached `Mathlib/` tree, so that Lean's root lookup found both. All four built with exit 0.
- `lean --root=<scratch> -DwarningAsError=true -o <scratch>/out/Phase83AnalyticAlgebraic.olean Phase83AnalyticAlgebraic.lean`: **exit 0**, no warnings or errors.
- A scratch file `import Phase83AnalyticAlgebraic` plus `#print axioms` for all 12 declarations, also with `-DwarningAsError=true`: **exit 0**, output as in the axiom summary.

## Notes (none blocking)

1. **One-variable scope.** Package C §3.1(2) is stated for `Φ ∈ F[T_1,…,T_k,Y]` with `k ≥ 1` and every `j ∈ J_act(Φ)`. The Lean file treats a single variable `T` and its partial. The multivariate reduction (freezing the other coordinates, or working over `F(T_{≠j})`), the construction of an `i_*` with `∇g · (ṽ_{i_*} − ṽ_0) ≠ 0`, and Prop 2.1 / Lemma 2.3 remain paper proofs. The module docstring says "scalar nonvanishing step", which is accurate.
2. **Bézout constant versus resultant.** The paper names `R_j = Res_Y(Φ, ∂_{T_j}Φ)`. Lean proves the existence of some nonzero `R ∈ F[T]` with `UΦ + V∂Φ = C R`. This is all the nonvanishing argument uses. A reader looking for the Sylvester resultant, or for the explicit discriminant locus in the paper's examples (`4(T_1 − c)² = 0`), will not find it in Lean.
3. **`hT : partialT Φ ≠ 0` and irreducibility are inputs.** In the paper, "`Φ ∉ F[Y]`" is derived from `α ∉ F` through Theorem 1.2(1) (real closedness). In Lean `hT` is a hypothesis. In characteristic 0 it is equivalent to positive T-degree. The equivalence is not proved here and is not needed. Irreducible over `F[T][Y]` with positive Y-degree is the Lean form of "primitive irreducible", and the two agree for one variable.
4. **Differentiability of the branch is assumed.** `algebraic_branch_derivative` takes `DifferentiableAt ℝ g t` as given and does not derive it from `Φ_Y ≠ 0` (the implicit function theorem is not formalized here). It is therefore a statement about a branch already known to be differentiable. This matches the paper, where `g_𝔠` comes from the chart construction.
5. **Descent is one-dimensional and abstract in `N`.** `derivative_descent` quantifies `hregular` over every order `m`, so the regular-point test must be available for each derivative value of the same `f`. The paper obtains this from the ambient derivative `P_*` of §3 and handles multi-indices `β` and a direction `j`. The Lean file contains only the scalar bookkeeping, as its docstring says. Only the single instance `m = (least order) − 1` is used. `N` is a free predicate. A downstream user should not read it as the project's normality predicate.
6. **`[CharZero F]` is redundant next to `[Algebra F ℝ]`.** A field with an algebra structure over `ℝ` has characteristic 0. Harmless, and it keeps the declarations usable without the algebra instance (3, 4).
7. **Unit registration.** The module is not yet in `docs/data/lean-units.toml` or the registry. Per `AGENTS.md`, run `python3 scripts/lean_units.py sync` and `check` after adding it, and register the results with the label *Kernel-verified* for the Lean statements only, with the paper-level steps above kept at *Paper proof*.
