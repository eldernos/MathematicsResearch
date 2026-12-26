# Unconditional Same-Selector Multivariate Rational-Field Normality and Irrationality Exponent Two in Lean

**Kernel-verified.** Let $\lambda_{\mathrm{field}}$ be [`NormalityChecker.Phase91Field.fieldLabels`](../../../NormalityChecker/Phase91FieldSpec.lean), and for each non-negative integer class $i \in \mathbb{N}$ define its odd-slot series value on **this single computable stream** by

```math
W_i = \sum_{m \in S_i} \frac{2}{m 3^m},
\qquad
S_i = \{m \ge 1 : m \text{ odd},\ \lambda_{\mathrm{field}}(m) = i\}.
```

Here $(W_0, W_1)$ (`fieldW 0`, `fieldW 1`) are two distinct active field generators, $W_2$ (`fieldW 2`) is the dedicated inactive spare label used by the rational approximation guard once the block width reaches $w_r \ge 3$ ($r \ge 729$), and every class $i \in \mathbb{N}$ occurs infinitely often at odd slots with $W_i > 0$ (`field_infinite_label`, `fieldW_pos`).

On **this exact same concrete computable selector $\lambda_{\mathrm{field}}$**, the Lean 4 kernel unconditionally verifies both halves of the Phase 90/91 multivariate field programme simultaneously (`field_main_theorem` in [`NormalityChecker/Phase91FieldTheorem.lean`](../../../NormalityChecker/Phase91FieldTheorem.lean)):

1. **Algebraic independence, full bivariate rational-field normality, and simultaneous four-tuple word laws:**
   - $(W_0, W_1)$ is algebraically independent over $\mathbb{Q}$ (`field_algIndep : AlgebraicIndependent ℚ ![fieldW 0, fieldW 1]`), proved via strong total-degree descent on the forced-choice score tree **without** assuming that any rational guard ever certifies.
   - For every bivariate polynomial $P \in \mathbb{Q}[x_0, x_1]$ and every integer base $b \ge 2$, $P(W_0, W_1)$ is normal in base $b$ if and only if $\deg P > 0$ (`field_mvPoly_normal_iff`).
   - For **every** nonconstant bivariate rational function $R = P / Q$ with $P, Q \in \mathbb{Q}[x_0, x_1]$, $Q \ne 0$, and $((\partial_0 P) Q - P (\partial_0 Q), (\partial_1 P) Q - P (\partial_1 Q)) \ne (0, 0)$ (`BivNonconstant P Q`), $Q(W_0, W_1) \ne 0$ and $P(W_0, W_1) / Q(W_0, W_1)$ is normal in **every** integer base $b \ge 2$ (`field_mvRat_normal`). In particular, both the product $W_0 W_1$ and the quotient $W_0 / W_1$ are normal in every base $b \ge 2$ (`fieldProd_normal`, `fieldQuot_normal`).
   - For every integer base $b \ge 2$, the four-tuple $(W_0, W_1, W_0 W_1, W_0 / W_1)$ is jointly uniform (`field_four_tuple_uniform`), satisfies the simultaneous four-coordinate base-$b$ word-frequency law (`field_four_tuple_words`), and $(W_0 W_1, W_0 / W_1)$ is pair-normal (`field_prod_quot_pairNormal`); more generally, any finite tuple of bivariate rational functions over a common nonzero denominator $Q$ whose nonzero $\mathbb{Z}$-linear combinations are nonconstant modulo $Q$ is jointly uniform and satisfies the simultaneous word law (`field_mvRat_uniform`, `field_mvRat_words`).

2. **Irrationality exponent two (including explicit closed-form computable onsets for $W_0 W_1$ and $W_0 / W_1$) on the exact same selector:**
   - For $W_0$, $W_1$, $W_0 + W_1$, the product $W_0 W_1$, and the quotient $W_0 / W_1$, the formal proof establishes **explicit closed-form computable denominator onsets** at shell $r_L = 729$:
     - `fieldEffectiveOnset 0 729 1 1 ε` for $W_0$ (`fieldW0_exponent_effective`),
     - `fieldEffectiveOnset 1 729 1 1 ε` for $W_1$ (`fieldW1_exponent_effective`),
     - `fieldEffectiveOnset 4 729 1 1 ε` for $W_0 + W_1$ (`fieldSum_exponent_effective`),
     - `fieldEffectiveOnset 2 729 (2 / 3) 1 ε` for $W_0 W_1$ (`fieldProd_exponent_effective`, `fieldProd_linear_effective`), and
     - `fieldEffectiveOnset 3 729 fieldQuot_c0 fieldQuot_C0 ε` for $W_0 / W_1$ (`fieldQuot_exponent_effective`, `fieldQuot_linear_effective`), where $c_0 = \frac{2/3}{U_{3^{216}}^2}$ and $C_0 = \frac{1}{a_{3^{216}+2}^2}$,
     such that for every rational $\varepsilon > 0$, every $a \in \mathbb{Z}$, and every integer $q \ge q_0$,
     ```math
     \left|W_0 W_1 - \frac{a}{q}\right| > \frac{1}{q^{2+\varepsilon}},
     \qquad
     \left|\frac{W_0}{W_1} - \frac{a}{q}\right| > \frac{1}{q^{2+\varepsilon}}.
     ```
   - For **every** nonconstant bivariate rational image $P(W_0, W_1) / Q(W_0, W_1)$ (`Q ≠ 0`, `BivNonconstant P Q`), the formal proof unconditionally establishes definedness $Q(W_0, W_1) \ne 0$, `ExponentAtMostTwo`, and `Irrational` (`field_mvRat_exponent`), and exposes the explicit closed-form onset `fieldEffectiveOnset i rL c0 C0 ε` from any certified shell $r_L$ (`field_certified_exponent_effective`). Combined with Dirichlet's universal lower bound of $2$ for irrational numbers, every nonconstant rational combination in $\mathbb{Q}(W_0, W_1) \setminus \mathbb{Q}$ is normal in every base $b \ge 2$ and has irrationality exponent $2$.

No external axioms, no `sorry`, no `native_decide` / `Lean.ofReduceBool`, no real-number comparison inside any executable selector function, and no modification of any Phase 90 module enter the proof. Every declaration across all four `Phase91Field*.lean` modules depends only on the standard Lean axioms `[propext, Classical.choice, Quot.sound]`. See [Replay.md](Replay.md) for the Hail build logs, `leanchecker -v` replays, declaration counts, and exhaustive `collectAxioms` audit.

---

## 1. Frozen Selector Specification (`fieldLabels`)

The stream **`NormalityChecker.Phase91Field.fieldLabels`** is a single frozen computable selector, distinct from the unguarded stream `Phase89Joint.jointLabels`, the one-generator polynomial-normal guarded stream `Phase90Guard.guardLabels` (`LS-83`), and the paper selector of `notes/phase90/Field/README.md` (`LS-82`, which used a shell-2 `(2, 1, 0)` seed block, the Early test schedule, a persistent lock dictionary, and a $C^2$ dyadic cutoff spline). All selector parameters are frozen below:

| Parameter | Frozen definition in `Phase91Field` | Comparison with `Phase90Guard` (`LS-83`) & `LS-82` |
| --- | --- | --- |
| Stream & class values | `fieldLabels : ℕ → ℕ`, `fieldW (lbl : ℕ) : ℝ`, `fieldApproximate (lbl u : ℕ) : ℚ` | One stream producing active $(W_0, W_1)$, spare $W_2$, and infinitely many classes $W_i > 0$ ($i \in \mathbb{N}$) |
| Shell geometry | $A_r = 3^r$, $K_r = \max(3, \lfloor\sqrt[3]{r}\rfloor)$, $w_r = \lfloor K_r / 3\rfloor$, $q_r = \lfloor A_r / w_r\rfloor$, `first r j = 3^r + 2*w_r*j`, `place r j t = first r j + 2*t` | Identical shell geometry to `Phase86Det`, `Phase89Joint`, and `Phase90Guard` |
| Width-1 shells ($r < 216$, $w_r = 1$) | Constant identity path `fun _ => 1` (every odd slot $< 3^{216}$ gets label $0$) | No shell-2 seed needed; `field_box0_bounds` gives $W_0 \in [2/3, 25/36]$ |
| Width-2 shells ($216 \le r < 729$, $w_r = 2$) | Active labels $\{0, 1\}$ permuted by greedy `pick` on `fieldScore`; `fieldOverride` returns `none` at every block (including reserved ranks!) because spare inactive label $2$ is not yet present ($w_r < 3$) | Block $0$ of shell $216$ places label $1$ at $3^{216}$ or $3^{216} + 2$, giving explicit closed-form positive bounds $a_{3^{216}+2} \le W_1 \le U_{3^{216}}$ (`field_box1_bounds`) |
| Guarded shells ($r \ge 729$, $w_r \ge 3$) | `descendWith` on `fieldScore r (fieldState r)` with `fieldOverride r (fieldState r)` | Active labels $0, 1$ and inactive spare label $2$ are simultaneously present in every block |
| Permutation orientation & tie-breaking | `view r past x (place r j t) = ((x j).symm t).val` (`p.symm t` is the label at slot offset $t$); `Phase86Det.order` lexicographic order on `List.ofFn p.symm`; `pick` selects first minimum | Identical orientation and tie-breaking to `Phase86Det` and `Phase90Guard` |
| Bivariate rational test menu (`fieldScore`) | `decodeRowBiv` splits `u : Phase86Det.Row r` into two $d_r \times d_r$ integer grids $(P_u, Q_u) \in (\mathrm{BivPoly})^2$ with $d_r = \lfloor\sqrt{w_r / 2}\rfloor$ (`2 * d_r^2 ≤ w_r`) and coefficients in $[-K_r, K_r]$, scoring `bin r (b^n * evalBivRatQ P_u Q_u U_0 U_1)` with total `ℚ` division (`x / 0 = 0`) | **Zero** change to `Phase86Det.Tests r` or `Fintype.card (Tests r)`; `Phase86Det.budget` applies verbatim; eliminates dyadic $C^2$ cutoff splines |
| Reserved block mesh | At most $r$ reserved blocks `rankOf r t = (t * count r) / r` ($0 \le t < r$) via `slotOf r j`, expression index $i = v_2(t + 1) = \mathrm{trailingZeros}(t + 1)$ | Identical dyadic schedule to `Phase90Guard`, with `field_forcedCount_le : fieldForcedCount fieldOverride r ≤ r` |
| Bivariate expression enumeration | `decodeBivExpr` maps $0 \mapsto x_0$, $1 \mapsto x_1$, $2 \mapsto x_0 x_1$, $3 \mapsto x_0 / x_1$, $4 \mapsto x_0 + x_1$, and $n + 5 \mapsto$ total surjective `Nat.unpair`/zigzag decoding of $(\mathrm{BivPoly})^2$ | Total and surjective (`decodeBivExpr_encodeBivExpr`, `decodeBivExpr_surjective`) |
| Exact rational partial-derivative certificate (`bivCertify`) | Evaluates $Q$, $H_0 = (\partial_0 P) Q - P (\partial_0 Q)$, $H_1 = (\partial_1 P) Q - P (\partial_1 Q)$ on $I_0 \times I_1 = [S_0, S_0 + U_m] \times [S_1, S_1 + U_m]$ via `evalBivBox` and `signedBounds`. Declines (`none`) if $0 \in \mathrm{evalBivBox}\;Q$. Otherwise $c_k = \mathrm{boxDistZero}(J_k)/D^2$, $c = \max(c_0, c_1)$ (**unclamped**), $\mathrm{axis} = 1$ if $c_0 < c_1$ else $0$, $C = \max(\mathrm{boxMaxAbs}(J_0), \mathrm{boxMaxAbs}(J_1))/d^2$, requiring $0 < c \land C \le 2c$ | Unclamped $c, C$ (matching `LS-82` §4) is essential for $W_0 / W_1$ where $W_1 \ll 1 \implies |\partial_1(W_0/W_1)| \gg 1$; non-selected partial may vanish; automatic inclusion monotonicity (`bivCertify_mono`) replaces mutable lock state |
| Denominator cap, threat scan & guard candidates | `fieldScale C = max 1 (4 * C)`, `fieldCap C m = Nat.sqrt ⌊1 / (fieldScale C * weightQ m)⌋₊`, `guardMargin c m = c * weightQ m / 4`. `findThreat (L - g) (U + g) Q` scans $q = 1, \ldots, Q$. Candidate `fieldCand0 axis hw` places $(0, 2, 1, 3, \ldots)$ (if $\mathrm{axis}=0$) or $(1, 2, 0, 3, \ldots)$ (if $\mathrm{axis}=1$); `fieldCand1 axis hw` swaps slots $0$ and $1$ to $(2, 0, 1, 3, \ldots)$ or $(2, 1, 0, 3, \ldots)$ (`chooseBranch` picks `fieldCand1` iff `distBox z B0 < distBox z B1`) | Swaps active `axis` exclusively with **inactive spare label $2$** between slots $m$ and $m+2$, holding the other active generator fixed at slot $m+4$ and higher inactive labels $\ge 3$ fixed at $m+6, \ldots$ |
| Guard decline fallback | If $w_r < 3$, `slotOf r j = none`, or `bivCertify = none`, `fieldOverride` returns `none` and `descendWith` executes the ordinary greedy `pick` step | Total computable fallback; never blocks, divides by zero, or corrupts past history |

---

## 2. Step-by-Step Scope, Computability, Effectivity, and Class-Set Dependence

Every definition and theorem in `NormalityChecker/Phase91Field*.lean` operates on or specializes cleanly to the single stream `fieldLabels`:

| Step / declaration | Exact input stream | Computability | Effectivity of bounds / thresholds | Dependence on class set |
| --- | --- | --- | --- | --- |
| `simplex_tail_enclosure`, `biv_simplex_enclosure` | Any stream `l : ℕ → ℕ` | Noncomputable real value `value l`; computable rational bounds `partialQFor`, `tailQ` | Exact closed-form $\ell_1$ simplex bound $\sum_{i \in I} (W_i - S_i) \le U_m = \frac{9}{8} a_m$ for every odd $m$ (no $|I|$ factor) | Valid for any finite set $I \subset \mathbb{N}$ of distinct classes via pairwise indicator disjointness |
| `bivCertify`, `bivCertify_spec`, `bivCertify_mono` | Any rational box pair $I_0 \times I_1 \subset \mathbb{Q}^2$ | Fully computable over `ℚ` (`Option (Fin 2 × ℚ × ℚ)`) | Exact closed-form derivative constants $(c, C)$ with $c \le c'$ and $C' \le C$ on subboxes | Reads active generator boxes $(I_0, I_1)$ only; invariant under all classes $\ge 2$ |
| `fieldCand0`, `fieldCand1`, `evalBivRatR_inactive_invariant` | Block permutations `P r` ($w_r \ge 3$) and any two streams agreeing on labels $\{0, 1\}$ | Computable permutations in `Equiv.Perm (Fin (width r))` | Exact invariance $R(W_0(l_1), W_1(l_1)) = R(W_0(l_2), W_1(l_2))$ whenever $\{m : l_1(m) = 0\} = \{m : l_2(m) = 0\}$ and $\{m : l_1(m) = 1\} = \{m : l_2(m) = 1\}$ | Requires $\ge 3$ classes ($w_r \ge 3$): active $\{0, 1\}$ + inactive spare $2$; classes $\ge 3$ fixed |
| `biv_guard_step_margin` | Any $(W_0, W_1)$ in the post-block completion simplex of the chosen branch | Computable branch selector `fieldGuardDecision` over `ℚ` | Explicit strict margin $|R(W_0, W_1) - a/q| > c a_m / 4$ for all $1 \le q \le \mathrm{fieldCap}\;C\;m$ | Active $\{0, 1\}$ shifted/pinned at $(m, m+2, m+4)$ using spare class $2$ |
| `two_slot_cavg_le`, `biv_tangent_mean_fst/snd` | Any `past : ℕ → ℕ` and shell path `x : Path (P r)` ($w_r \ge 2$) | Analytic bound over `ℂ` / `ℝ` | Explicit shell error `real_mass B D_axis r n + 2 / (width r - 1)` | Conditions one active label in $\{0, 1\}$ and averages the other over the remaining $w_r - 1$ block slots |
| `fieldPerturbed_algIndep`, `fieldPerturbed_mvRat_normal`, `fieldPerturbed_mvRat_words` | `fieldPerturbedLabels ov` for any `ov : Override` with `FieldBudgetSmall ov` | `fieldPerturbedLabels ov` is computable whenever `ov` is computable | Asymptotic Fourier / discrepancy convergence (`Tendsto ... (𝓝 0)`); zero guard-success assumption | Evaluates $(W_0, W_1)$ while preserving all classes $0, \ldots, w_r - 1$ in every block permutation |
| `fieldLabels`, `fieldApproximate`, `fieldOverride` | **Frozen stream `fieldLabels`** (`ov := fieldOverride`) | **Fully computable** (`ℕ → ℕ` and `ℕ → ℕ → ℚ`, zero `noncomputable` dependencies) | Explicit approximation error $|W_i - \mathrm{fieldApproximate}\;i\;u| \le \frac{1}{(u+1)3^u}$ for all $i, u \in \mathbb{N}$ | Produces infinitely many odd slots in **every** class $i \in \mathbb{N}$ (`field_infinite_label`, `fieldW_pos`) |
| `field_box0_bounds`, `field_box1_bounds` | **Frozen stream `fieldLabels`** | Exact rational bounds over `ℚ` | Closed-form bounds $S_0 \in [2/3, 25/36]$ ($m \ge 3$) and $a_{3^{216}+2} \le S_1 \le S_1 + U_m \le U_{3^{216}}$ ($m \ge 3^{729}$) | Uses width-1 history ($r < 216$, class $0$ only) and first width-2 block ($r = 216$, classes $\{0, 1\}$) |
| `fieldW0/W1/Sum/Prod/Quot_exponent_effective` | **Frozen stream `fieldLabels`** | Closed-form computable `fieldEffectiveOnset : ℕ → ℕ → ℚ → ℚ → ℚ → ℕ` | **Closed-form computable threshold** $q_0(\varepsilon)$ certified at $r_L = 729$ | Active $\{0, 1\}$ guarded via inactive spare class $2$ for all $r \ge 729$ |
| `field_certified_exponent_effective` | **Frozen stream `fieldLabels`** | Closed-form computable `fieldEffectiveOnset i rL c0 C0 ε` | **Closed-form computable threshold** from any supplied shell $r_L$ where `bivCertify` returns `some (axis0, c0, C0)` | Active $\{0, 1\}$ + spare class $2$ ($r \ge \max(729, r_L + 1)$) |
| `field_mvRat_exponent` | **Frozen stream `fieldLabels`** | Classical statement (`ExponentAtMostTwo`, `Irrational`) backed by computable `bivCertify` | **Classical existence** (`∃ q0`) in the theorem type; `bivCertify` across $r = 0, 1, \ldots$ is an executable terminating search whose termination is proved via `field_algIndep` + `evalBivBox_tendsto` | Active $\{0, 1\}$ + spare class $2$ |
| `field_main_theorem` | **Frozen stream `fieldLabels`** | Pairs all properties on the **exact same** `fieldLabels` | Closed-form effective onsets for $W_0 W_1$ and $W_0 / W_1$ + full rational-field normality and exponent $2$ on $\mathbb{Q}(W_0, W_1) \setminus \mathbb{Q}$ | All classes $i \in \mathbb{N}$ infinite and positive; $\{0, 1\}$ active; $2$ spare guard label |

---

## 3. Architecture and Exact Top-Level Lean Signatures

```mermaid
flowchart TD
    P86["Phase86DetTree / Bin / Energy / Grid / Normal"] --> Budget["Phase91FieldBudget.lean"]
    P88["Phase88BoxesWords / JointWords + JointWeyl"] --> Budget
    P90B["Phase90GuardBudget.lean"] --> Budget
    P90G["Phase90GuardBridge.lean"] --> Bridge["Phase91FieldBridge.lean"]
    Mathlib["Mathlib: AlgebraicIndependent, MvPolynomial.PDeriv, MeanValue"] --> Bridge
    Mathlib --> Budget
    Bridge --> Budget
    Budget --> Spec["Phase91FieldSpec.lean"]
    P90S["Phase90GuardSpec.lean"] --> Spec
    Spec --> Theorem["Phase91FieldTheorem.lean"]
    P90T["Phase90GuardTheorem.lean"] --> Theorem
```

| Module | Declarations | Key exports & role |
| --- | ---: | --- |
| [`Phase91FieldBridge.lean`](../../../NormalityChecker/Phase91FieldBridge.lean) | 275 | `partialQFor`, `simplex_tail_enclosure`, `biv_simplex_enclosure`, `evalBivRatR_inactive_invariant`, `BivPoly`, `bivWronskian0/1`, `exists_bivPoly_of_mvPolys`, `evalBivBox`, `evalBivBox_mono`, `evalBivBox_tendsto`, `boxDistZero`, `boxMaxAbs`, `bivCertify`, `bivCertify_mono`, `bivCertify_spec`, `fieldCand0`, `fieldCand1`, `fieldScale`, `fieldCap`, `fieldGuardDecision`, `inBivSimplex`, `biv_guard_step_margin`, `bivCertify_W0/W1/Sum/Prod/Quot`, `decodeBivExpr`, `decodeBivExpr_surjective`, `fieldEffectiveStartShell`, `fieldEffectiveOnset`, `field_denominator_coverage_effective` |
| [`Phase91FieldBudget.lean`](../../../NormalityChecker/Phase91FieldBudget.lean) | 244 | `bivDeg`, `decodeRowBiv`, `exists_row_decodeRowBiv`, `fieldScore`, `fieldPerturbedLabels`, `FieldBudgetSmall`, `fieldBudgetSmall_of_eventually_le_r`, `fieldPerturbed_synthesis`, `two_slot_cavg_le`, `biv_tangent_mean_fst/snd`, `field_fourier_of_wronskian_ne`, `field_normal_of_wronskian_ne`, `fieldPerturbed_mvPoly_grad_ne`, `fieldPerturbed_mvPoly_normal_iff`, `fieldPerturbed_algIndep`, `BivNonconstant`, `fieldPerturbed_mvRat_normal`, `fieldPerturbed_mvRat_uniform`, `fieldPerturbed_mvRat_words` |
| [`Phase91FieldSpec.lean`](../../../NormalityChecker/Phase91FieldSpec.lean) | 77 | `fieldOverride`, `fieldChoose`, `fieldState`, `fieldLabels`, `fieldPath`, `fieldW`, `fieldApproximate`, `fieldStable`, `fieldW_series`, `fieldApproximate_error`, `field_infinite_label`, `fieldW_pos`, `field_box0_bounds`, `fieldW0_bounds`, `field_box1_bounds`, `fieldW1_bounds`, `fieldOverride_congr`, `field_forcedCount_le`, `field_budgetSmall`, `field_offer_margin` |
| [`Phase91FieldTheorem.lean`](../../../NormalityChecker/Phase91FieldTheorem.lean) | 77 | `field_algIndep`, `field_mvPoly_normal_iff`, `field_mvRat_normal`, `field_mvRat_uniform`, `field_mvRat_words`, `fieldW0/W1/Sum/Prod/Quot_normal`, `field_four_tuple_uniform`, `field_four_tuple_words`, `field_prod_quot_pairNormal`, `fieldW0_univariate_rational_normal`, `field_certified_exponent_effective`, `fieldW0/W1/Sum/Prod/Quot_exponent_effective`, `fieldProd/Quot_linear_effective`, `field_mvRat_exponent`, `field_main_theorem`, plus 6 kernel-verified replay and control theorems |

### Headline formal types in [`NormalityChecker/Phase91FieldTheorem.lean`](../../../NormalityChecker/Phase91FieldTheorem.lean)

```lean
def fieldLabels (m : ℕ) : ℕ
noncomputable def fieldW (lbl : ℕ) : ℝ
def fieldApproximate (lbl u : ℕ) : ℚ

def BivNonconstant (P Q : MvPolynomial (Fin 2) ℚ) : Prop :=
  MvPolynomial.pderiv 0 P * Q - P * MvPolynomial.pderiv 0 Q ≠ 0 ∨
  MvPolynomial.pderiv 1 P * Q - P * MvPolynomial.pderiv 1 Q ≠ 0

theorem field_algIndep :
    AlgebraicIndependent ℚ ![fieldW 0, fieldW 1]

theorem field_mvRat_normal
    (P Q : MvPolynomial (Fin 2) ℚ) (hQ : Q ≠ 0) (hW : BivNonconstant P Q) :
    MvPolynomial.aeval ![fieldW 0, fieldW 1] Q ≠ 0 ∧
    ∀ b : ℕ, 2 ≤ b →
      NormalIn b (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
                  MvPolynomial.aeval ![fieldW 0, fieldW 1] Q)

theorem field_four_tuple_uniform (b : ℕ) (hb : 2 ≤ b) :
    JointUniform b ![fieldW 0, fieldW 1, fieldW 0 * fieldW 1, fieldW 0 / fieldW 1]

theorem fieldProd_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : fieldEffectiveOnset 2 729 (2 / 3) 1 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |(fieldW 0 * fieldW 1) - (a : ℝ) / (q : ℝ)|

theorem fieldQuot_exponent_effective {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q : ℕ}
    (hq : fieldEffectiveOnset 3 729 fieldQuot_c0 fieldQuot_C0 ε ≤ q) :
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |(fieldW 0 / fieldW 1) - (a : ℝ) / (q : ℝ)|

theorem field_certified_exponent_effective (i rL : ℕ) {p q : BivPoly}
    (hdec : decodeBivExpr i = (p, q)) {axis0 : Fin 2} {c0 C0 : ℚ}
    (hcert : bivCertify p q
      (partialQFor 0 fieldLabels (3 ^ rL - 1),
       partialQFor 0 fieldLabels (3 ^ rL - 1) + tailQ (3 ^ rL))
      (partialQFor 1 fieldLabels (3 ^ rL - 1),
       partialQFor 1 fieldLabels (3 ^ rL - 1) + tailQ (3 ^ rL)) = some (axis0, c0, C0))
    {ε : ℚ} (hε : 0 < ε) (a : ℤ) {q_den : ℕ}
    (hq : fieldEffectiveOnset i rL c0 C0 ε ≤ q_den) :
    (1 : ℝ) / (q_den : ℝ) ^ (2 + (ε : ℝ)) <
      |evalBivRatR p q (fieldW 0) (fieldW 1) - (a : ℝ) / (q_den : ℝ)|

theorem field_mvRat_exponent
    (P Q : MvPolynomial (Fin 2) ℚ) (hQ : Q ≠ 0) (hW : BivNonconstant P Q) :
    MvPolynomial.aeval ![fieldW 0, fieldW 1] Q ≠ 0 ∧
    ExponentAtMostTwo (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
                       MvPolynomial.aeval ![fieldW 0, fieldW 1] Q) ∧
    Irrational (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
                MvPolynomial.aeval ![fieldW 0, fieldW 1] Q)

theorem field_main_theorem :
    (∀ i : ℕ, Set.Infinite {m | m % 2 = 1 ∧ fieldLabels m = i} ∧ 0 < fieldW i) ∧
    AlgebraicIndependent ℚ ![fieldW 0, fieldW 1] ∧
    (∀ b, 2 ≤ b →
      JointUniform b ![fieldW 0, fieldW 1, fieldW 0 * fieldW 1, fieldW 0 / fieldW 1]) ∧
    (∀ ε : ℚ, 0 < ε → ∀ (a : ℤ) (q : ℕ), fieldEffectiveOnset 2 729 (2 / 3) 1 ε ≤ q →
      (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |(fieldW 0 * fieldW 1) - (a : ℝ) / (q : ℝ)|) ∧
    (∀ ε : ℚ, 0 < ε → ∀ (a : ℤ) (q : ℕ),
      fieldEffectiveOnset 3 729 fieldQuot_c0 fieldQuot_C0 ε ≤ q →
      (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |(fieldW 0 / fieldW 1) - (a : ℝ) / (q : ℝ)|) ∧
    (∀ P Q : MvPolynomial (Fin 2) ℚ, Q ≠ 0 → BivNonconstant P Q →
      MvPolynomial.aeval ![fieldW 0, fieldW 1] Q ≠ 0 ∧
      (∀ b, 2 ≤ b → NormalIn b
        (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
         MvPolynomial.aeval ![fieldW 0, fieldW 1] Q)) ∧
      ExponentAtMostTwo
        (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
         MvPolynomial.aeval ![fieldW 0, fieldW 1] Q) ∧
      Irrational
        (MvPolynomial.aeval ![fieldW 0, fieldW 1] P /
         MvPolynomial.aeval ![fieldW 0, fieldW 1] Q))
```

---

## 4. Audit of Key Multivariate Guard and Threshold Controls

### Shared future mass, unclamped scales, and closed-interval uniqueness
- **Positive completion simplex without a factor of $2$ (`simplex_tail_enclosure`, `bivCertify_spec`):** Because each future odd slot $k \ge m$ receives at most one label in $\{0, 1\}$, the remaining tails $\Delta_0 = W_0 - S_0 \ge 0$ and $\Delta_1 = W_1 - S_1 \ge 0$ satisfy $\Delta_0 + \Delta_1 \le U_m = \frac{9}{8} a_m$ simultaneously. Applying the two-step axis-aligned mean-value theorem along the segment $(S_0, S_1) \to (W_0, S_1) \to (W_0, W_1)$ bounds $|R(W_0, W_1) - R(S_0, S_1)| \le C(\Delta_0 + \Delta_1) \le C U_m$ directly (`bivParentImg` half-width $C U_m$, `bivChildImg` half-width $C U_{m+2w}$).
- **Why unclamped $(c, C)$ and `fieldScale C = max 1 (4 * C)` are essential for $W_0 / W_1$:** In one dimension (`Phase90GuardBridge.certify`), $c$ was clamped to $\min(1, h / D^2)$. In two dimensions on our seed-free schedule, $W_1 \le U_{3^{216}} \ll 1$, so for $R(x_0, x_1) = x_0 / x_1$ both $|\partial_1 R| = x_0 / x_1^2 \gg 1$ and $C \gg 1$; clamping $c \le 1$ would violate $C \le 2c$ forever. Leaving $c = \max(c_0, c_1)$ unclamped (`bivCertify`) gives $C / c \le (11/10)^2 / (2/3) = 363/200 \le 2$ at every odd slot $m \ge 3^{729}$ (`bivCertify_Quot`). Using `fieldScale C = max 1 (4 * C)` ensures the enlarged parent interval length satisfies
  ```math
  (U + g) - (L - g) = 2 C U_m + 2 g = \left(\frac{9}{4} C + \frac{c}{2}\right) a_m \le \frac{11}{4} C a_m < 4 C a_m \le \mathrm{fieldScale}(C)\,a_m \le \frac{1}{Q_m^2},
  ```
  so at most one rational of denominator $\le Q_m$ can lie in the closed interval $[L - g, U + g]$ (`unique_rat_in_short_Icc`).
- **Branch separation via inactive spare label $2$ (`fieldCand0_symm_slots`, `fieldCand1_symm_slots`, `biv_guard_step_margin`):** Between `fieldCand0` and `fieldCand1`, the non-selected active coordinate is pinned at slot $m + 4$ (identical increment $a_{m+4}$ on both branches), while the selected active coordinate swaps with **inactive spare label $2$** between slot $m$ and slot $m + 2$. Thus the two branch basepoints differ along `axis` alone by $a_m - a_{m+2} > \frac{7}{8} a_m$. By the one-variable mean-value theorem along `axis` minus the two child radii $2 C U_{m+2w} \le 2 (2c) \frac{a_m}{72} = \frac{c}{18} a_m$, the child images are separated by strictly more than $(\frac{7}{8} - \frac{1}{9}) c a_m = \frac{55}{72} c a_m > \frac{1}{2} c a_m = 2 g$.

### Strict distinction among classical existence, terminating search, and closed-form onset
1. **Closed-form computable onset (`fieldW0_exponent_effective`, `fieldW1_exponent_effective`, `fieldSum_exponent_effective`, `fieldProd_exponent_effective`, `fieldQuot_exponent_effective`, `field_certified_exponent_effective`):** `fieldEffectiveOnset i rL c0 C0 ε` is a total, closed-form, purely arithmetic function in Lean (`ℕ → ℕ → ℚ → ℚ → ℚ → ℕ`). For $W_0$, $W_1$, $W_0 + W_1$, $W_0 W_1$, and $W_0 / W_1$, we supply explicit closed-form rational certificates at $r_L = 729$ with zero search required.
2. **Executable terminating search (`bivCertify` over shells $r = 0, 1, 2, \ldots$):** For any given nonconstant bivariate rational pair $(p, q)$, evaluating `bivCertify p q (I_0 r) (I_1 r)` for $r = 0, 1, 2, \ldots$ is an executable rational algorithm. Its termination is mathematically proved in `field_mvRat_exponent` (using `field_algIndep` to ensure $Q(W_0, W_1) \ne 0$ and $(H_0(W_0, W_1), H_1(W_0, W_1)) \ne (0, 0)$, together with `evalBivBox_tendsto`), and plugging the first certified shell $(r_L, c_0, C_0)$ into `field_certified_exponent_effective` yields an explicit numerical onset $q_0(\varepsilon)$. We do not wrap that unbounded search as a partial/well-founded recursive function inside Lean.
3. **Classical threshold existence (`field_mvRat_exponent`):** The Lean statement `ExponentAtMostTwo (P(W_0, W_1) / Q(W_0, W_1))` asserts `∀ ε : ℚ, 0 < ε → ∃ q0 : ℕ, ...`, which is a classical existential theorem obtained by instantiating `q0 := fieldEffectiveOnset (encodeBivExpr p q) rL cL CL ε` at the proven-existent certifying shell `rL`.

---

## 5. One-Generator `LS-83` Rational-Function Normality Assessment

We independently analyzed strengthening one-generator `LS-83` ([`NormalityChecker/Phase90GuardTheorem.lean`](../../../NormalityChecker/Phase90GuardTheorem.lean)) from polynomial normality `P(guardX)` to rational-function normality `P(guardX) / Q(guardX)` ($P, Q \in \mathbb{Q}[t]$, $Q \ne 0$, $P' Q - P Q' \ne 0$):

1. **Why polynomial normality on unchanged `guardLabels` does not suffice:**
   - Normality of every nonconstant polynomial $P(x)$ does **not** imply normality of $1/x$ or $P(x)/Q(x)$ when $Q \nmid P$: Weyl's criterion for $P(x)/Q(x)$ in base $b$ requires $\frac{1}{N} \sum_{n < N} e(a b^n P(x)/Q(x)) \to 0$ for every $a \in \mathbb{Z} \setminus \{0\}$. Because $b^n$ multiplies the quotient $P(x)/Q(x)$ outside the fraction, $e(a b^n P(x)/Q(x))$ cannot be approximated uniformly across all scales $n \ge 0$ by any fixed polynomial $e(b^n R(x))$ ($R \in \mathbb{Q}[t]$): a Taylor approximation of $P/Q$ of fixed degree $d$ has fixed nonzero error $\delta > 0$ at $x$, which blows up as $b^n \delta \to \infty$ when multiplied by $b^n$.
   - In `Phase90GuardSpec.lean`, `guardLabels` uses `Phase89Joint.jointScore`, which decodes each `u : Phase86Det.Row r` exclusively to a polynomial $\sum_{k < w_r} c_k U^k$ (`evalRow`). No non-polynomial rational test ever enters `jointScore`. Preserving `guardLabels` and all `Phase90Guard*` definitions unchanged (as required) therefore leaves non-polynomial rational normality on `guardLabels` itself uncertified by its test menu.

2. **Exact smallest missing test menu (and why $C^2$ dyadic cutoff splines are unnecessary in exact `ℚ` bin scoring):**
   - In the paper `LS-82` (§2), continuous real expectations used a $C^2$ dyadic pole-cutoff spline $g_a(t)$ to keep derivatives bounded if a partial sum $U$ approached a root of $Q$.
   - In the discrete `Phase86Det` rational bin architecture, however, each test observation is `if bin r (b^n * R_Q(U)) = i then 1 else 0`, where `bin r z = ⌊K_r {z}⌋₊` and rational division in `ℚ` is total (`x / 0 = 0`). Therefore:
     - **Unconditional boundedness without cutoffs:** Every bin indicator lies in $\{0, 1\}$ for **all** block configurations, even if $Q(U_y) = 0$! Hence `bivDelta_abs` ($|\Delta| \le 1$), `bivDelta_inactive`, and the per-step martingale Lipschitz constant $16 K_r$ (`bivTotal_step`) hold unconditionally with **zero** cutoff function.
     - **Automatic eventual pole avoidance:** The polynomial subset $Q_u \equiv 1$ sits inside the same split-row test menu and already proves transcendence (`guard_X_transcendental` in 1D, `field_algIndep` in 2D) before any rational denominator $Q \notin \mathbb{Q}^\times$ is analyzed. Consequently, every nonzero $Q$ satisfies $|Q(X)| > 0$. Since every shell-$r$ pivot-replaced partial sum $U_y$ satisfies $|U_y - X| \le 3 / 3^{3^r} \to 0$, for all sufficiently large shells $r$ every pivot configuration automatically satisfies $|Q(U_y)| \ge |Q(X)| / 2 > 0$, where the elementary algebraic second-order quotient remainder (`biv_rat_error`) applies directly.
   - **Zero-overhead row packing:** Split `u : Phase86Det.Row r` (`Fin (width r) → Fin (2 * K r + 1)`) into two halves of length $d_r = \lfloor w_r / 2 \rfloor$ in 1D (or two $d_r \times d_r$ grids with $d_r = \lfloor\sqrt{w_r / 2}\rfloor$ in 2D), decoding to integer polynomials $(P_u, Q_u)$ and scoring `evalQ P_u U / evalQ Q_u U`. This uses the **exact same** finite index type `Phase86Det.Tests r`, the **exact same** cardinality bound `Phase86Det.budget`, and requires **zero** change to `Phase90GuardBridge.lean`.

3. **Formal verification of the one-generator specialization (`fieldW0_univariate_rational_normal`):**
   - Because changing the score function changes the greedy tie choices, a split-row rational selector defines a new computable stream rather than retroactively altering `Phase90Guard.guardLabels`.
   - On our verified split-row stream `fieldLabels`, specializing `field_mvRat_normal` to univariate polynomials in $X_0$ yields the kernel-verified theorem `fieldW0_univariate_rational_normal` in [`NormalityChecker/Phase91FieldTheorem.lean`](../../../NormalityChecker/Phase91FieldTheorem.lean): for every $P, Q \in \mathbb{Q}[t]$ with $Q \ne 0$ and $P' Q - P Q' \ne 0$, $Q(W_0) \ne 0$ and $P(W_0) / Q(W_0)$ is normal in every integer base $b \ge 2$ (paired with `field_mvRat_exponent` giving `ExponentAtMostTwo` and `Irrational` on the exact same $W_0$).

---

## 6. Concrete Kernel-Verified Witnesses, Declined Guards, and Negative Controls

All six concrete witness and control theorems in [`NormalityChecker/Phase91FieldTheorem.lean`](../../../NormalityChecker/Phase91FieldTheorem.lean) are proved in the Lean 4 kernel without `native_decide`:

1. **`replay_field_prefix_and_LS82_slot3`**: Evaluates `fieldLabels 1 = 0`, `fieldLabels 3 = 0`, `fieldLabels 7 = 0`, `fieldApproximate 0 3 = 56/81`, `fieldApproximate 1 3 = 0`, `fieldApproximate 2 3 = 0`, and verifies `LS-82` §7's exact slot-3 bivariate witness $R(x, y) = (162 x + 162 x y - 31)/162$ at $(m, w, S_0, S_1) = (3, 3, 2/3, 0)$: `bivCertify` returns `some (0, 1, 37/36)`, `fieldCap (37/36) 3 = 3`, `guardMargin 1 3 = 1/162`, `findThreat` locates `some (1/2)`, and `fieldGuardDecision = true` selects $(2, 0, 1)$ with `distBox (1/2) B1 > 1/162` while branch 0 $(0, 2, 1)$ fails (`distBox (1/2) B0 < 1/162`).
2. **`replay_quotient_guard_small_params`**: Direct quotient guard witness at $(m, w, S_0, S_1) = (5, 3, 2/3, 1/3)$ for $R(x, y) = x/y - (S_0 + a_9)/(S_1 + a_5)$ whose partial derivative along the selected axis `axis = 1` is **negative** ($H_1 = -296703^2 x_0 < 0$) and whose unchosen branch center hits $0$: `bivCertify` certifies `(1, 194400/32761, 361/60)`, `findThreat` finds `some 0`, `fieldGuardDecision = true` switches away from $0$ with strict margin, while branch 0 has `distBox 0 B0 = 0`.
3. **`replay_nontrivial_declined_guards`**: Five distinct declined-guard mechanisms triggering greedy fallback (plus recovery after shrinking):
   - **Missing spare inactive label at $r = 216$ ($w_{216} = 2 < 3$)**: `slotOf 216 0 = some 0` (reserved rank!), yet `fieldOverride 216 past 0 x = none`;
   - **Critical diagonal**: $(x - y)^2$ across $x = y$ (`bivCertify = none`);
   - **Gradient ratio violation ($C > 2c$ with $c > 0$)**: $(x - y)^2$ at $S_1 = S_0 + 2 U_9$ declines because $C = 3c > 2c$, then **recovers** (`isSome = true`) at $S_1 = S_0 + 3 U_9$;
   - **Interior pole**: $x / (15309 y - 2)$ (`LS-82` index 4) declines when the pole $y = 2/15309$ lies at the box endpoint, then **recovers** (`isSome = true`) at $m = 15, S_1 = 2/15309 + a_9$;
   - **Constant rational ratio**: $(-3 x y) / (2 x y)$ declines (`H_0 = H_1 = 0`).
4. **`replay_vanishing_other_partial_allowed`**: Confirms $R(x, y) = x + (3y - 1)^2$ at $S_0 = 2/3, S_1 = 1/3, m = 5$ has $0 \in J_1$ (`boxDistZero J1 = 0`) yet certifies cleanly (`isSome = true`) along `axis = 0`.
5. **`replay_inactive_label_invariance_and_counterexample`**: Pairs `evalBivRatR_inactive_invariant` with an explicit certified counterexample to dropping the inactive-label check: at $(m, w, S_0, S_1) = (5, 3, 2/3, 1/9)$, $R(x, y) = x + y - (S_0 + S_1 + a_5 + a_7)$ certifies with `some (0, 1, 1)`. Swapping active `axis = 0` with **active** label $1$ ($(0, 1, 2)$ vs. $(1, 0, 2)$) produces disclosed sums `bad0 = (S_0 + a_5, S_1 + a_7)` and `bad1 = (S_0 + a_7, S_1 + a_5)` with $R(\mathrm{bad}_0) = R(\mathrm{bad}_1) = 0$ (zero branch separation, so **both** candidate boxes hit the threat $0$ with `distBox = 0`!), whereas swapping active `axis = 0` with **inactive** label $2$ ($(0, 2, 1)$ vs. $(2, 0, 1)$) achieves strict avoidance `guardMargin 1 5 < distBox 0 B_chosen`.
6. **`replay_dependent_pair_negative_control`**: Confirms `¬ PairNormalIn b (W_0 * W_1) (W_0 * W_1)` alongside `PairNormalIn b (W_0 * W_1) (W_0 / W_1)` for every base $b \ge 2$.

---

## 7. Honest Scope Boundaries

- **Same-selector guarantee:** Every clause of `field_main_theorem` holds on the single concrete computable stream `NormalityChecker.Phase91Field.fieldLabels`. No normality statement from one selector is ever combined with an approximation statement from another.
- **No polynomial-time bit-complexity claim in Lean:** While `fieldLabels` and `fieldApproximate` are total computable definitions in Lean over exact `ℚ`, their execution traverses the finite `Phase86Det` tree of size $|P_r| = w_r!$ per block; polynomial-time bit complexity is neither claimed nor formalized here.
- **Finite computations & benchmark discipline:** The finite replay evaluations in `Phase91FieldTheorem.lean` certify only their stated finite rational facts and counterexamples. No status in the 50-constant benchmark roster (`BC-01`…`BC-50`) or `arithmetic-families.toml` is changed by this constructed selector.
- **Review boundary:** Cross-model or automated kernel replay is not independent human peer review.
