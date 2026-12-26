# Unconditional Same-Selector Joint Normality and Irrationality Exponent Two in Lean

**Kernel-verified.** Let $\lambda_{\mathrm{guard}}$ be [`NormalityChecker.Phase90Guard.guardLabels`](../../../NormalityChecker/Phase90GuardSpec.lean), with class-zero value

```math
X_{\mathrm{guard}}=\sum_{m\in S}\frac{2}{m3^m},
\qquad S=\{m\ge1:m\text{ odd},\ \lambda_{\mathrm{guard}}(m)=0\}.
```

On this **single concrete computable selector**, the Lean 4 kernel unconditionally verifies both halves of the Phase 89 programme simultaneously:

1. **All-degree joint normality, simultaneous word laws, rational polynomial normality, and transcendence:** For every integer base $b \ge 2$ and every finite dimension $D$, the power tuple $(X_{\mathrm{guard}}, X_{\mathrm{guard}}^2, \ldots, X_{\mathrm{guard}}^D)$ is jointly uniform and satisfies both overlapping and strictly-inside simultaneous word-frequency laws (`guard_powers_uniform`, `guard_powers_box`, `guard_powers_words`, `guard_powers_inside`, `guard_fourth_uniform`, `guard_fourth_words`). For every rational polynomial $P \in \mathbb{Q}[t]$, $P(X_{\mathrm{guard}})$ is normal in base $b$ if and only if $\deg P > 0$ (`guard_polynomial_normal_iff`), $X_{\mathrm{guard}}$ is transcendental over $\mathbb{Q}$ (`guard_X_transcendental`), and every finite tuple of rational polynomials whose nonzero integer combinations are nonconstant is jointly uniform and satisfies the simultaneous word law (`guard_polynomial_uniform`, `guard_polynomial_words`).
2. **Irrationality exponent two for $X_{\mathrm{guard}}$, $X_{\mathrm{guard}}^2$, and every nonconstant rational image $R(X_{\mathrm{guard}})$:**
   - For $X_{\mathrm{guard}}$ and $X_{\mathrm{guard}}^2$, the formal proof gives **explicit closed-form computable onsets** `effectiveOnset 0 216 1 1 ε` and `effectiveOnset 1 216 1 2 ε` (`guardX_exponent_effective`, `guardX_sq_exponent_effective`, `guardX_linear_effective`) such that for every rational $\varepsilon > 0$, every $a \in \mathbb{Z}$, and every $q \ge q_0$,
     ```math
     \left|X_{\mathrm{guard}}-\frac{a}{q}\right| > \frac{1}{q^{2+\varepsilon}},
     \qquad
     \left|X_{\mathrm{guard}}^2-\frac{a}{q}\right| > \frac{1}{q^{2+\varepsilon}}.
     ```
   - For **every** nonconstant rational function $R = P/Q$ with $P, Q \in \mathbb{Q}[t]$, $Q \ne 0$, and $P'Q - PQ' \ne 0$, the formal proof unconditionally establishes definedness $Q(X_{\mathrm{guard}}) \ne 0$, irrationality, and irrationality exponent at most two (`guard_rational_image_exponent`), and exposes an explicit closed-form onset from any certified shell (`guard_certified_exponent_effective`). Combined with Dirichlet's universal lower bound of $2$ for irrational numbers, every nonconstant rational image has irrationality exponent exactly $2$.
   - All conclusions are bundled on the exact same stream in `guard_main_theorem`.

No external axioms, no `sorry`, no arbitrary real comparisons in any computable definition, and no assumption of Package B's theorem enter the proof. Every declaration across all four modules depends only on `[propext, Classical.choice, Quot.sound]`. See [Replay.md](Replay.md) for the Hail build, verbose `leanchecker` replays, and exhaustive axiom audit.

## 1. Frozen Selector Specification (`guardLabels`)

The new stream **`NormalityChecker.Phase90Guard.guardLabels`** is a distinct selector from both `NormalityChecker.Phase89Joint.jointLabels` (which never reserves blocks for rational guards) and the Phase 89 paper selector in `notes/phase89/Guarded/README.md` (which used the Early score schedule, a shell-2 seed block, a persistent lock cache, and continued-fraction threat search). Every parameter of `guardLabels` is frozen below:

| Parameter | Frozen definition in `Phase90Guard` | Comparison with `Phase89Joint` / `Phase89/Guarded` |
| --- | --- | --- |
| Stream & value name | `guardLabels : ℕ → ℕ`, `guardX : ℝ` | Distinct from `Phase89Joint.jointLabels` and `Guarded` |
| Shell geometry | $A = 3^r$, $K = \max(3, \lfloor\sqrt[3]{r}\rfloor)$, $w = \lfloor K/3\rfloor$, $q = \lfloor A/w\rfloor$, slots `first r j = 3^r + 2*w*j`, `place r j t = first r j + 2*t` | Identical to `Phase86Det` / `Phase89Joint` |
| Width-one shells ($r < 216$) | Constant identity path `fun _ => 1` (all odd slots get label $0$) | Identical to `Phase89Joint`; no shell-2 `(2,1,0)` seed |
| Label map direction | `view r past x (place r j t) = ((x j).symm t).val` | Identical to `Phase86Det` / `Phase89Joint` |
| Permutation ordering & tie-breaking | `Phase86Det.order`: lexicographic order on `List.ofFn p.symm`; greedy `pick` takes the first minimum in `univ.sort (· ≤ ·)` | Identical to `Phase86Det` / `Phase89Joint` |
| Test family & scores | `Phase86Det.Tests r` with `Phase89Joint.jointScore r past` (bases $2 \le b \le K+1$, degree-$\le w$ integer rows with $|c_i| \le K$, grid endpoints $j \cdot \mathrm{stride}(r)$ for $0 \le j \le 6K$, $K$ bins on exact rational `partialQ` through `cut r b n`, pivot-centered) | Identical test family and exact `ℚ` scores to `Phase89Joint`, always evaluated on the actual perturbed `past` |
| Precision & rounding | Exact rational `ℚ` throughout (`partialQ`, `weightQ`, `tailQ`, `evalBox`, `evalRatQ`, `certify`, `findThreat`, `distBox`, `jointScore`); bin $\lfloor K \{b^n P(U_y)\} \rfloor$; integer cap $Q_m = \lfloor \sqrt{\lfloor 1 / (2 C a_m) \rfloor} \rfloor$ | Zero floating point; zero `ℝ` comparisons in any executable function |
| Disclosure filtration | Sequential block disclosure $j = 0, 1, \ldots, q-1$ via `descendWith`; `guardOverride r past j x` reads ONLY `past` (shells $< r$) and blocks $< j$ of `x` (proved in `guardOverride_congr`) | Auxiliary conditional means `forecast` retain all earlier disclosed (including forced) choices and average uniformly over unseen future blocks |
| Reserved positions | For $r < 216$: none. For $r \ge 216$: at most $r$ blocks, namely `rankOf r t = (t * count r) / r` for $0 \le t < r$; inverse lookup `slotOf r j` | Matches `Guarded`'s $\lfloor tB/r \rfloor$ mesh; verified injective with `guard_forcedCount_le : forcedCount guardOverride r ≤ r` |
| Expression enumeration | At mesh index $t$, expression index $i = \mathrm{trailingZeros}(t + 1) = v_2(t + 1)$; `decodeExpr` assigns $0 \mapsto t$, $1 \mapsto t^2$, $2 \mapsto 1/(1-t)$, and $n+3 \mapsto$ total surjective `Nat.unpair`/zigzag decoding of all pairs $(p, q) \in (\mathrm{List}\;\mathbb{Z})^2$ | Total and surjective (`decodeExpr_surjective`); no invalid-syntax edge cases |
| Derivative certificate | Fresh exact interval Horner evaluation `certify p q [S, S + tailQ m]` on $Q$ and Wronskian $W = P'Q - PQ'$ via `signedBounds`, yielding $c = \min(1, h/D^2)$, $C = \max(1, H/d^2)$ | No mutable cross-shell lock table needed because `evalBox` and `certify` are inclusion-monotone (`certify_mono`), so certification persists automatically with nondecreasing $c$ and nonincreasing $C$ |
| Guard failure behavior | Whenever `slotOf r j = none` OR `certify p q I_m = none` (pole, critical point, constant expression, zero denominator, or interval overestimation), `guardOverride` returns `none` and `descendWith` executes the ordinary greedy `pick` step | Total fallback to greedy; never blocks or loops |
| Active guard candidates & tie-breaking | Two candidate permutations: `cand0 = 1` (slot $m$ gets label $0$) and `cand1 = Equiv.swap 0 1` (slot $m+2$ gets label $0$). `findThreat (lo - g) (hi + g) Q` scans $q = 1, \ldots, Q$ for $p = \lceil (lo - g) q \rceil \le \lfloor (hi + g) q \rfloor$. If `none`, choose `cand0`; if `some z`, choose `cand1` iff `distBox z B0 < distBox z B1` (ties favor `cand0`) | On every short interval ($U - L < 1/Q^2$), the threatened rational is unique (`unique_rat_in_short_Icc`), so `findThreat` returns the exact same `Option ℚ` as `guarded.py`'s `simplest` |
| Infinite stabilization | `guardLabels m = guardState (Nat.log 3 m + 1) m`; `guardStable` proves `guardLabels m = guardState r m` for all $m < 3^r$ | Identical stabilization interface to `Phase89Joint.jointStable` |

## 2. Type and Dependency Map

```mermaid
flowchart TD
    P86["Phase86DetTree / Bin / Energy / Grid / Normal"] --> Budget["Phase90GuardBudget.lean"]
    P89["Phase89JointBin / Residual / Normal / Words / Polynomial"] --> Budget
    P87["Phase87SquareBin"] --> Bridge["Phase90GuardBridge.lean"]
    Mathlib["Mathlib: MeanValue, Pow.Real, ExponentialBounds, Pairing, Polynomial.Derivative"] --> Bridge
    Budget --> Spec["Phase90GuardSpec.lean"]
    Bridge --> Spec
    Spec --> Theorem["Phase90GuardTheorem.lean"]
```

| Module | Declarations | Key exports & role |
| --- | ---: | --- |
| [`Phase90GuardBudget.lean`](../../../NormalityChecker/Phase90GuardBudget.lean) | 153 | `descendWith`, `forcedSteps`, `descendWith_lt`, `forcedSteps_le_card`, `forced_energy_step`, `descendWith_sqrt_energy_le`, `descendWith_score_le`, `Override`, `BudgetSmall`, `budgetSmall_of_eventually_le_r`, `perturbed_synthesis`, `perturbed_slope_ne`, `perturbed_powers_uniform`, `perturbed_powers_words`, `perturbed_polynomial_normal_iff`, `perturbed_X_transcendental`, `perturbed_polynomial_words` |
| [`Phase90GuardBridge.lean`](../../../NormalityChecker/Phase90GuardBridge.lean) | 347 | `weightQ`, `tailQ`, `tail_enclosure`, `parentBox_nest`, `childBox0`, `childBox1`, `childBox_gap`, `partialQ_block_advance`, `evalBox`, `evalBox_mem`, `evalBox_mono`, `evalBox_tendsto`, `wronskian`, `certify`, `certify_mono`, `certify_spec`, `imageBox_mem`, `imageBox_width_le`, `childImage_sep`, `unique_rat_in_short_Icc`, `findThreat`, `findThreat_some`, `findThreat_none`, `guard_step_margin`, `approx_iff_linear_form`, `certify_exprX`, `certify_exprXSq`, `decodeExpr`, `decodeExpr_surjective`, `exists_int_lists_of_polys`, `rankOf`, `slotOf`, `offer_ratio_within`, `offer_ratio_join`, `weight_rpow_le`, `effectiveStartShell`, `effectiveOnset`, `denominator_coverage_effective` |
| [`Phase90GuardSpec.lean`](../../../NormalityChecker/Phase90GuardSpec.lean) | 57 | `guardOverride`, `guardChoose`, `guardState`, `guardLabels`, `guardX`, `guardApproximate`, `guardStable`, `guardX_series`, `guardApproximate_error`, `guardOverride_congr`, `guard_forcedCount_le`, `guard_budgetSmall`, `descendWith_forced_eq`, `guard_offer_margin` |
| [`Phase90GuardTheorem.lean`](../../../NormalityChecker/Phase90GuardTheorem.lean) | 59 | `guard_powers_fourier`, `guard_powers_normal`, `guard_powers_uniform`, `guard_powers_box`, `guard_powers_words`, `guard_powers_inside`, `guard_fourth_uniform`, `guard_fourth_words`, `guard_polynomial_normal_iff`, `guard_X_transcendental`, `guard_polynomial_uniform`, `guard_polynomial_words`, `ExponentAtMostTwo`, `linear_form_of_approx`, `irrational_of_exponentAtMostTwo`, `guard_certified_exponent_effective`, `guardX_exponent_effective`, `guardX_sq_exponent_effective`, `guard_rational_image_exponent`, `guard_main_theorem`, plus 5 replay theorems |

## 3. Audit of Key Mathematical Details

### Allowed count and locations of forced choices
In `Phase90GuardBudget.lean`, `descendWith_sqrt_energy_le` proves for **any** `override : ℕ → Path A → Option A` on a depth-$q$ tree with per-step forecast bound $L$:

```math
\sqrt{E_0} \le \sqrt{E_k + (k - f_0)\,|s|\,L^2} + f_0\sqrt{|s|}\,L,
```

where $f_0 = \mathrm{forcedSteps}$ counts how many steps took `some a`. For a zero-energy root (`forecast_cancel`), each individual test score satisfies $|f_t(\mathrm{leaf})| \le (\sqrt{q} + f_0)\sqrt{|s|}L$. Combined with `Phase86Det.budget` ($|s|(16K)^2 K^4 \le 3^r$ for $K \ge 20$), `perturbed_synthesis` yields normalized shell error $1/K_r + f_r / (K_r \sqrt{3^r})$. Therefore:
- **Allowed count:** Any schedule with $f_r = o(K_r 3^{r/2})$ preserves all-degree normality, polynomial normality, and transcendence (including the lower-degree derivative descent `perturbed_slope_ne`). In particular, `guard_forcedCount_le` gives $f_r \le r \le 3^{r/2}$, so the forced budget contributes at most $1/K_r \to 0$.
- **Allowed locations:** Completely unrestricted among the `count r` full blocks of shell $r$ (they may be clustered, consecutive, or history-dependent), because the step bound $16 K_r$ holds uniformly at every block $j < \mathrm{count}(r)$ and `tangent_mean` resamples the pivot block independently of how the actual path chose it.
- **Earlier history retention:** Every score `jointScore r (guardState r)` evaluates on the actual perturbed past from shells $< r$, and `descendWith_lt` proves no earlier disclosed block in shell $r$ is ever overwritten, so every conditional mean `forecast` retains all prior forced and greedy choices.

### Audit of weak vs. strict endpoints and the factor $q$
- **Closed (weak) interval enclosures vs. strict separation:** Both `tail_enclosure` ($X \in [S, S + U_m]$) and the enlarged parent image $[L - g, U + g]$ use closed endpoints (`≤`). Uniqueness of a threatened rational (`unique_rat_in_short_Icc`) holds **including closed endpoints** because the interval length is strictly less than $1/Q^2$: $(U + g) - (L - g) \le (\frac{9}{8}C + \frac{c}{2})a_m \le \frac{13}{8} C a_m < 2 C a_m \le 1/Q^2$. Distinct rationals with denominators $\le Q$ are separated by at least $1/Q^2$, so even the two closed endpoints cannot both be threatened.
- **Strict final margin:** For rationals outside closed $[L - g, U + g]$, the inequality $|R(X) - r| > g$ is strictly enforced by $r < L - g$ or $r > U + g$. For the unique rational $z \in [L - g, U + g]$ with $\mathrm{den}(z) \le Q$, the child box gap is strictly $> \frac{7}{8} a_m$ (`childBox_gap`), giving image separation strictly $> \frac{7}{8} c a_m > \frac{1}{2} c a_m = 2g$, so the farther branch has `distBox > g` strictly (`guard_step_margin`).
- **Factor $q$ between approximation error and linear form:** `approx_iff_linear_form` explicitly formalizes $g < |y - a/q| \iff q g < |q y - a|$ for $q > 0$, and `linear_form_of_approx` converts $1/q^{2+\varepsilon} < |y - a/q|$ into $1/q^{1+\varepsilon} < |q y - a|$.

### Honest scope: executable onset vs. eventual existence, and remaining premises
- **For $X_{\mathrm{guard}}$ and $X_{\mathrm{guard}}^2$:** The formal theorems `guardX_exponent_effective` and `guardX_sq_exponent_effective` give **completely explicit, closed-form, computable onsets** (`effectiveOnset 0 216 1 1 ε` and `effectiveOnset 1 216 1 2 ε`), because `certify` succeeds immediately on every interval for $t$ (`certify_exprX`) and on $I_3 = [2/3, 25/36]$ for $t^2$ (`certify_exprXSq`).
- **For general nonconstant $R = P/Q \in \mathbb{Q}(t)$:**
  - `guard_certified_exponent_effective` gives an **explicit closed-form computable onset** `effectiveOnset i rL c0 C0 ε` once any certifying shell `rL` with `certify p q I_{rL} = some (c0, C0)` is supplied.
  - `guard_rational_image_exponent` proves **unconditional existence** of such a certifying shell `rL` (using `guard_X_transcendental` + `evalBox_tendsto`, with zero unproved premises remaining), hence unconditional `ExponentAtMostTwo` and `Irrational` for every nonconstant $R(X_{\mathrm{guard}})$.
  - Because `certify p q I_r` is computable for every $r \in \mathbb{N}$, searching $r = 0, 1, 2, \ldots$ for the first shell where `certify` returns `some (c0, C0)` is a terminating algorithm whose termination is guaranteed by `guard_X_transcendental` and `evalBox_tendsto`; in Lean, `guard_rational_image_exponent` states the classical existential `∃ q0` (via `ExponentAtMostTwo`) rather than a partial recursive search function, while `guard_certified_exponent_effective` exposes the explicit onset formula directly.
- **What is NOT proved here:**
  - Running time / bit complexity bounds are not formalized in Lean (the selector inherits `Phase89Joint`'s exhaustive finite-tree search).
  - Normality of *general rational* images $R(X_{\mathrm{guard}})$ (beyond rational polynomials $P(X_{\mathrm{guard}})$) is not formalized here, since `Phase89Joint` scores polynomial rows rather than regularized rational templates.
  - Multivariate rational fields (Package B) are outside this one-variable formal interface.
  - No claim about any unchanged classical constant (`BC-01`…`BC-50`) follows.
  - Cross-model or automated verification is not independent human peer review.
