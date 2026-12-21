# Phase 81 · Wave 3 · Package F · Lean type-to-claim review

**Reviewed commit:** `514716eb18ab3e6a973d84bdf258d837ff8645ea`. `git rev-parse HEAD` returned this value before any edit, and the worktree was clean.
**Reviewed file:** `NormalityChecker/Phase81AnalyticDeform.lean` (SHA-256 `d3b513b103db5808a97f3d74056a6928f627fc222e6cf315efb941afce944b21`).
**Compared against:** `notes/phase81/Analytic/README.md` and `notes/phase81/Analytic/Candidates.lean`.
**Verdict: PASS.** There are no mathematical or type-level defects. Four non-blocking notes are listed below.

**Evidence scope.** This is an independent AI review of the Lean statements against the paper claims, together with a kernel compilation on Hail. **Cross-model review is not independent human peer review.** "Kernel-verified" below applies only to the exact Lean statements, not to the README paper proofs about asymptotics, the exponential multiplier or branch structure. The Lean module proves exact finite identities over ℚ. It contains no analytic remainder and uses no transcendence input. No benchmark status is touched.

## Declaration audit

Notation: *d*ⱼ = (2*j*−1)!!, *a*ₙ = *n*!/(2*n*+1)!!.

| Declaration | Lean meaning | Hypotheses and Nat-trap check | Alignment with Package F | Result |
|---|---|---|---|---|
| `oddDoubleFactorial j` | ∏ᵢ<ⱼ (2*i*+1) over ℚ, which is *d*ⱼ; empty product is 1 | The cast happens before the arithmetic, so no Nat subtraction or division occurs | Matches *d*ⱼ in the README. It was `oddProduct` in `Candidates.lean`; the rename is harmless | OK |
| `fall n j` | ∏ᵢ<ⱼ (*n*−*i*) with the subtraction in ℚ | Cast to ℚ first, so no truncation. For *j* > *n* the value is 0, and the later `/ fall` would then be junk 0. Every use is guarded by *j* ≤ *n* | Matches *n*↓*j* | OK |
| `wallis n` | *n*! / (2*n*+1)!! over ℚ, using `oddDoubleFactorial (n+1)` | Division is in ℚ and the denominator is positive (`wallis_pos`) | Matches *a*ₙ | OK |
| `centeredCoeff n j` | Σₖ≤ⱼ C(*j*,*k*)(−2)ʲ⁻ᵏ *a*ₙ₋ₖ | `j - k` has *k* ≤ *j* by `range (j+1)`, so it is exact. `n - k` is truncating, but every theorem requires *j* ≤ *n*, so *k* ≤ *n*. The docstring states "when *j* ≤ *n*" | The coefficient of *z*ⁿ in (*z*−2)ʲ*F* | OK |
| `triangularCoeff b n` | Σₖ≤ₙ *b*ₖ *a*ₙ₋ₖ | `range (n+1)` gives *k* ≤ *n*, so `n - k` is exact | The Cauchy product coefficient of *BF*. The bound on the *b* support is a theorem hypothesis, so the definition has no hidden truncation | OK |
| `truncatedJet b K j` | Σₖ≤K *b*ₖ C(*k*,*j*) 2ᵏ⁻ʲ | The exponent `k - j` truncates when *k* < *j*, but then C(*k*,*j*) = 0, so the term vanishes. This is correct | The Taylor coefficient of order *j* at 2 of the degree-*K* polynomial, as in `Candidates.lean` | OK |
| `oddDoubleFactorial_pos` | 0 < *d*ⱼ | None | Supporting lemma | OK |
| `wallis_pos` | 0 < *a*ₙ | None | Supporting lemma; justifies the division by `wallis n` | OK |
| `fall_pos` | 0 < *n*↓*j* | Requires *j* ≤ *n*. The guard is necessary and sharp, because `fall n j = 0` for *j* > *n* | Supporting lemma; justifies the division by `fall n j` | OK |
| `centeredCoeff_fall` | (*z*−2)ʲ*F* coefficient over *a*ₙ equals *d*ⱼ / *n*↓*j*, for *j* ≤ *n* | The single hypothesis *j* ≤ *n* is exactly the one in `Candidates.lean`. It is satisfiable and does not block any meaningful case | Matches the README statement of the centered expansion, with the types of `Candidates.lean` | OK |
| `centeredCoeff_diagonal` | At *n* = *j*, the ratio is *d*ⱼ / *j*! | No hypothesis. Rests on `fall j j = j!`, proved by induction | Matches the diagonal *d*ⱼ/*j*! in the README (F4) | OK |
| `triangularCoeff_fall` | For *K* ≤ *n* and *b*ₖ = 0 when *k* > *K*, the ratio is Σⱼ≤K jetⱼ · *d*ⱼ/*n*↓*j* | The hypotheses are *K* ≤ *n* and the support bound. They are satisfiable, for example any polynomial with *K* ≤ *n*, and they are exactly those of `Candidates.lean`. `Candidates.lean` writes `truncatedCoeff` for the same convolution; the shipped file calls it `triangularCoeff` | Matches the candidate type. The README itself says the theorem is for the polynomial part and that the entire multiplier is handled in the paper, not here | OK |
| `triangularCoeff_derivatives` | The same identity written as (*d*ⱼ/*j*!)·(*j*!·jetⱼ) / *n*↓*j* | Parses as ((*d*ⱼ/*j*!)·(*j*!·jetⱼ))/fall. *j*! ≠ 0 is proved internally. Hypotheses: *r* ≤ *n* and the support bound | *j*!·jetⱼ is the *j*th derivative at 2 of the truncated polynomial. Algebraically this is *d*ⱼ *B*⁽ʲ⁾(2) / (*j*! *n*↓*j*), as in the README *c*ₙ/*a*ₙ display, but it is exact for polynomials only; the Lean statement does not mention *B*⁽ʲ⁾ | OK |
| `triangularCoeff_zero` | For constant *b*, the ratio equals *b*₀ | The hypothesis is only the support condition. It holds for every *n*, since *K* = 0 ≤ *n* | Order 0 | OK |
| `triangularCoeff_one` | For affine *b* and *n* ≥ 1, the ratio equals *b*₀ + 2*b*₁ + *b*₁/*n* | Needs *n* ≥ 1, which is both necessary (otherwise `b 1 / n` is junk) and used for `K ≤ n`. Hand check: jet₀ = *b*₀ + 2*b*₁, jet₁ = *b*₁, *n*↓1 = *n*, *d*₁ = 1 | Order 1 | OK |

Private helpers (`odd_factor_pos`, `pascal_sum`, `translate`, `translate_succ`, `centeredCoeff_succ`, `odd_succ`, `wallis_step`, `fall_head`, `centered_mul_fall`, `monomial`, `monomial_fall`) were read and compile. They contain no unguarded Nat subtraction. Each use of `n - k` is either under `k ≤ n` or reduced by `Nat.succ_sub` and `Nat.add_sub_add_right`.

No definition carries a hidden vacuous hypothesis: every hypothesis is satisfiable by a nonzero example. The sanity point *n* = *j* = 1 gives `centeredCoeff 1 1 = −2/3 + 1 = 1/3 = wallis 1`, so the ratio is 1 = *d*₁/1. There is no `sorry`, no `axiom`, no `native_decide` and no `Nat.sub`-dependent conclusion.

## Non-blocking notes

1. **Scope.** The Lean results are exact finite identities for *polynomial* multipliers. The *O*(*n*⁻ʳ⁻¹) and *o*(*n*⁻ʳ) remainders, the exponential multiplier exp(−*z*), the *F*(1) = π/2 identity, the optimal-weight claim, the rational range, the order-four obstruction and the 2- and 3-adic tables remain at their README labels (Paper proof, Finite certificate or Open). They are not kernel-verified. The README line "justifies the use of these coefficients despite the convolution endpoint" is paper reasoning that relies on this finite lemma, not on a Lean result about entire functions.
2. **Stale README sentence.** `notes/phase81/Analytic/README.md` (the *Lean candidates* paragraph) still says the candidate statements are "supplied as propositions for Wave 3, with proofs to be formalized". The shipped module proves them under the final names `centeredCoeff_fall` and `triangularCoeff_fall`. Update the wording at the closing step, together with the registry entry and the theorem manifest, or label it as describing the dispatch state. This is a documentation matter and not a Lean defect.
3. **Renames between `Candidates.lean` and the module.** `oddProduct` is now `oddDoubleFactorial`; `truncatedCoeff` is now `triangularCoeff`; the `Prop` definitions became theorems. Statements are otherwise identical (same guards, same conclusions). The registry should cite the shipped names.
4. **Build unit.** `NormalityGeneral` is the right unit: the module imports only Mathlib, is self-contained and does not interact with the other units. Registration in `docs/data/lean-units.toml`, `NormalityChecker.lean` and `Audit.lean` is owned by Wave 4 and is deliberately **not** counted as a defect here. `docs/data/lean-units.toml` currently contains no entry for this module.

## Hail receipt

Run on `hail` over `ssh -o BatchMode=yes` (no WSL). The file was copied to a private `mktemp -d /tmp/p81F-review.*` directory and removed on exit; `~/phase80-hail` was used read-only, only as the environment for `lake env lean`, and `~/wave3b-timing` was not touched.

- Toolchain: Lean 4.36.0 (x86_64-unknown-linux-gnu, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`); Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- Uploaded file SHA-256 on Hail: `d3b513b1…944b21`, identical to the committed file.
- `grep -c sorry`: 0.
- `lake env lean -DwarningAsError=true` on the module alone: exit 0, no output (no warnings).
- The same compile with `#print axioms` appended for all 15 public declarations (`oddDoubleFactorial`, `fall`, `wallis`, `centeredCoeff`, `triangularCoeff`, `truncatedJet`, `oddDoubleFactorial_pos`, `wallis_pos`, `fall_pos`, `centeredCoeff_fall`, `centeredCoeff_diagonal`, `triangularCoeff_fall`, `triangularCoeff_derivatives`, `triangularCoeff_zero`, `triangularCoeff_one`): exit 0 with `-DwarningAsError=true`. Every one reports exactly `[propext, Classical.choice, Quot.sound]`. No `sorryAx` and no other axiom appears.
- This compile checks the file against the pinned Mathlib of `~/phase80-hail`. It is not `lake build` of the unit, which is Wave 4's closing step.
