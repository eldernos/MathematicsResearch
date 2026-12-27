# Uniform Finite-Dimensional Normal Fields in Lean 4 on One Computable Selector

**Kernel-verified.** Let $\lambda_{\mathrm{mv}}$ be the **single total computable selector** [`NormalityChecker.Phase92Field.mvFieldLabels`](../../../NormalityChecker/Phase92FieldSpec.lean) (`ℕ → ℕ`, defined with **no** dimension parameter $d$ and **no** label-injection parameter $\iota$), and for every non-negative integer class $i \in \mathbb{N}$ define its odd-slot series value on **this single stream** by

```math
W_i = \sum_{m \in S_i} \frac{2}{m 3^m},
\qquad
S_i = \{m \ge 1 : m \text{ odd},\ \lambda_{\mathrm{mv}}(m) = i\}.
```

Unlike the bivariate formalization [`Phase91Field`](../../phase91/FieldLean/README.md) (`LS-84`), where active generators were fixed to $\{0, 1\}$ and label $2$ was permanently reserved as a fixed global spare label (preventing queries whose support included label $2$), $\lambda_{\mathrm{mv}}$ treats **every** class $i \in \mathbb{N}$ symmetrically as an available field generator ($W_i > 0$, `mvField_infinite_label`, `mvFieldW_pos`) and dynamically computes a fresh inactive spare label $\mathrm{freshSpare}(\mathrm{vars}) = \max(\mathrm{vars}) + 1 \notin \mathrm{vars}$ outside the finite variable support of each scheduled rational expression once the growing block width $w_r = \lfloor \max(3, \lfloor\sqrt[3]{r}\rfloor) / 3 \rfloor$ exceeds $\mathrm{freshSpare}(\mathrm{vars})$.

On **this one frozen computable selector $\lambda_{\mathrm{mv}}$**, the Lean 4 kernel unconditionally verifies the full finite-dimensional rational-field theorem over $\mathbb{Q}$ (`mvField_main_theorem` in [`NormalityChecker/Phase92FieldTheorem.lean`](../../../NormalityChecker/Phase92FieldTheorem.lean)):

1. **Arbitrary-dimension algebraic independence and rational-field normality over $\mathbb{Q}$:**
   - For **every** arity $d \in \mathbb{N}$ (including $d = 0$) and **every** injective label map $\iota : \mathrm{Fin}\;d \hookrightarrow \mathbb{N}$, the tuple $(W_{\iota(0)}, \dots, W_{\iota(d-1)})$ is algebraically independent over $\mathbb{Q}$ (`mvField_algIndep`), proved by strong total-degree descent on the forced-choice score tree **without** assuming that any rational guard ever succeeds.
   - For every $P \in \mathbb{Q}[X_0, \dots, X_{d-1}]$ and every integer base $b \ge 2$, $P(W_{\iota(0)}, \dots, W_{\iota(d-1)})$ is normal in base $b$ if and only if $\deg P > 0$ (`mvField_mvPoly_normal_iff`).
   - For **every** nonzero $Q \in \mathbb{Q}[X_0, \dots, X_{d-1}]$ and **every** nonconstant rational function $P / Q$ — characterized equivalently either by nonvanishing of at least one formal partial Wronskian $(\partial_k P) Q - P (\partial_k Q) \ne 0$ (`MvRatNonconstant P Q`) or by non-proportionality $\forall c \in \mathbb{Q},\ P \ne c Q$ (`mvRatNonconstant_iff_not_const_mul`) — the denominator satisfies $Q(W_{\iota(0)}, \dots, W_{\iota(d-1)}) \ne 0$ and the quotient $P(W \circ \iota) / Q(W \circ \iota)$ is normal in **every** integer base $b \ge 2$ (`mvField_mvRat_normal`, `mvField_mvRat_normal_of_not_const_mul`).

2. **Exact base-independent joint character `iff` criterion for finite rational tuples:**
   - For **every** $d, m \in \mathbb{N}$, **every** injective $\iota : \mathrm{Fin}\;d \hookrightarrow \mathbb{N}$, **every** tuple of rational functions $(P_0 / Q_0, \dots, P_{m-1} / Q_{m-1})$ over $\mathbb{Q}[X_0, \dots, X_{d-1}]$ with $Q_j \ne 0$, and **every** integer base $b \ge 2$, the evaluated tuple $(P_0(W \circ \iota)/Q_0(W \circ \iota), \dots, P_{m-1}(W \circ \iota)/Q_{m-1}(W \circ \iota))$ is jointly uniform (`JointUniform b`) **if and only if** no nonzero integer vector $t \in \mathbb{Z}^m \setminus \{0\}$ makes $\sum_{j < m} t_j (P_j / Q_j)$ a constant rational function over $\mathbb{Q}$ (`mvField_mvRat_jointUniform_iff`), in which case it satisfies the simultaneous arbitrary-length base-$b$ word-frequency law (`mvField_mvRat_words`).

3. **Irrationality and exact irrationality exponent $2$ on the exact same selector:**
   - Dirichlet's finite pigeonhole approximation theorem (`dirichlet_approx_finite`) and universal lower exponent bound $\mu(y) \ge 2$ for every irrational real $y$ (`dirichlet_exponent_at_least_two`) are proved separately in [`NormalityChecker/Phase92FieldBridge.lean`](../../../NormalityChecker/Phase92FieldBridge.lean) and paired with `ExponentAtMostTwo` in `IrrationalityExponentTwo`.
   - For **every** $d \in \mathbb{N}$, **every** injective $\iota : \mathrm{Fin}\;d \hookrightarrow \mathbb{N}$, and **every** nonconstant rational function $P / Q$ ($Q \ne 0$, $\forall c \in \mathbb{Q},\ P \ne c Q$), the evaluated image $y = P(W \circ \iota) / Q(W \circ \iota)$ satisfies $Q(W \circ \iota) \ne 0$, `ExponentAtMostTwo y`, `Irrational y`, and `IrrationalityExponentTwo y` (`mvField_mvRat_exponent`, `mvField_mvRat_exponent_of_not_const_mul`).
   - Four distinct levels of denominator-onset effectivity are kept strictly separate in Lean: **(a)** explicit closed-form thresholds (including the 3-variable product $W_0 W_1 W_2$ and 3-variable quotient $(W_0 W_2) / W_1$ certified symbolically at $r_L = 1728$ with dynamically computed fresh spare label $3$), **(b)** the verified effective certificate-to-onset map `mvEffectiveOnset`, **(c)** the total computable bounded shell search `mvSearchCertUpTo` with unconditional termination theorem `mvField_sparse_certify_terminates`, and **(d)** the classical existential threshold in `ExponentAtMostTwo`.

All older modules (`Phase90Guard*`, `Phase91Field*`) and their label streams (`guardLabels`, `fieldLabels`) remain completely untouched. Across all **698** declarations in `NormalityChecker/Phase92Field{Bridge,Budget,Spec,Theorem}.lean`, there are zero compiler warnings (`-DwarningAsError=true`), zero `sorry`, zero `native_decide` / `Lean.ofReduceBool`, and only the standard Lean axioms `[propext, Classical.choice, Quot.sound]`. See [Replay.md](Replay.md) for the clean-from-scratch Hail build timings, `leanchecker -v` replays, file hashes, exact `#check` signatures, and `collectAxioms` audit.

---

## 1. Witness Identity Audit and Elimination of "Two Active, One Inactive"

A family of selectors $\lambda_d$ indexed by dimension $d$, a single stream with a fixed spare label $s_0$ that queries must avoid, a guard restricted to monomials/products, a conditional bridge taking affine derivative bounds as external hypotheses, and **one** dimension-free stream $\lambda_{\mathrm{mv}}$ covering every finite injection $\iota : \mathrm{Fin}\;d \hookrightarrow \mathbb{N}$ have strictly different mathematical scopes. Every occurrence of the Phase 91 "two active, one inactive" pattern was identified and replaced as follows:

| Phase 91 bivariate assumption (`Phase91Field*`) | Phase 92 dimension-free replacement (`Phase92Field*`) | Key declarations |
| --- | --- | --- |
| Dense $d_r \times d_r$ 2-variable coefficient grid `BivPoly = List (List ℤ)` decoded via `bivDeg r = ⌊√(w_r/2)⌋` | Arbitrary-support sparse integer polynomials `SparsePoly = List (ℤ × List ℕ)` over `ℕ`-indexed variables, packed via length-prefixed zero-padded chunks `encodeSparseChunk` / `decodeRowSparse` into the **unchanged** `Phase86Det.Row r` (`Tests r` and `Phase86Det.budget` unchanged!) | `SparsePoly`, `encodeSparseChunk`, `decodeRowSparse`, `exists_row_decodeRowSparse` |
| Fixed active coordinates `{0, 1}` and fixed global spare label `2` (`3 ≤ width r`, `r ≥ 729`) | Finite deduplicated active support `vars = activeVars p q : List ℕ` and dynamically computed fresh inactive spare label `freshSpare vars = listMaxNat vars + 1` (`freshSpare vars ∉ vars`, `∀ v ∈ vars, v < freshSpare vars`), guarded once `freshSpare vars < width r` (permanently true for $r \ge (3(\mathrm{spare}+1))^3$) | `activeVars`, `freshSpare`, `lt_freshSpare`, `freshSpare_not_mem`, `spare_lt_width_of_cube` |
| Hardcoded 3-element permutations `(0, 2, 1)` vs `(2, 0, 1)` and `(1, 2, 0)` vs `(2, 1, 0)` (`fieldCand0`, `fieldCand1`) | Arity-parametric permutations `mvCand0 hw axis spare` and `mvCand1 hw axis spare` (`2 ≤ w`) placing `(axis, spare)` at slot offsets `(0, 1)` vs `(1, 0)` while fixing **every** other label $\ell \notin \{\mathrm{axis}, \mathrm{spare}\}$ (both active non-axis variables and all other inactive labels) at identical slot offsets $\ge 2$ | `mvCand0`, `mvCand1`, `mvCand0_apply_slots`, `mvCand1_apply_slots`, `blockChildSums` |
| 2-step MVT on $I_0 \times I_1$ and 2-variable completion simplex $\Delta_0 + \Delta_1 \le U_m$ | Recursive interval evaluation `evalSparseBox` + `scanWronskians` over `activeVars p q`, $k$-step axis-aligned MVT along deduplicated `activeVars p q` against the dimension-free $\ell_1$ simplex $\sum_{v \in I} (W_v - S_v) \le U_m$, and full-block weight identity $(\sum_{t < w} a_{m+2t}) + U_{m+2w} < U_m$ | `evalSparseBox`, `scanWronskians`, `mvCertify`, `mvCertify_mono`, `mvCertify_spec`, `sum_block_weights_add_tail_lt`, `mv_guard_step_margin` |
| Two-slot permutation conditioning `two_slot_cavg_le` with error $2 / (w_r - 1)$ | Arbitrary finite-set multi-slot conditioning `multi_slot_cavg_le`: right-multiplying `Perm (Fin w)` by `Equiv.swap i_star u` for all $u \in \mathrm{univ} \setminus J$ fixes every $j \in J = I \setminus \{\ell_*\}$ and bounds the pivot average by $\lvert w^{-1} \sum_t f_*(t)\rvert + \frac{2|J|}{w - |J|}$ | `multi_slot_cavg_le`, `mv_tangent_mean` |
| Bivariate quadratic remainder `biv_poly_error` / `biv_rat_error` and 2-variable degree descent | Arbitrary-support monomial/polynomial/quotient Taylor remainder (`vars_prod_quad`, `sparse_poly_error`, `sparse_rat_error`) with Cauchy-Schwarz factor $|I|^2 \cdot \mathrm{cost}(\cdot, r) \to 0$, proving `AlgebraicIndependent ℚ (mvPerturbedW ov ∘ ι)` for every $d \in \mathbb{N}$ and injective $\iota : \mathrm{Fin}\;d \to \mathbb{N}$ | `sparse_rat_error`, `mv_fourier_of_wronskian_ne`, `mvPerturbed_mvPoly_grad_ne`, `mvPerturbed_algIndep` |
| Common-denominator sufficiency `field_mvRat_uniform` only | Cleared-denominator arbitrary-tuple **iff** theorem `mvField_mvRat_jointUniform_iff` pairing `JointWeyl.rectangle_of_scalar_normal` with the UFD equivalence `mvRatNonconstant_iff_not_const_mul` and the explicit zero-visit half-open box obstruction `not_jointUniform_of_rat_comb` | `mvRatNonconstant_iff_not_const_mul`, `not_jointUniform_of_rat_comb`, `mvField_mvRat_jointUniform_iff` |

---

## 2. Four Strictly Separated Levels of Denominator-Onset Effectivity

Following §E.1 of the Phase 92 specification, the formalization keeps four distinct notions of irrationality-exponent effectivity separate at the type level:

| Level | Lean declaration(s) | Exact mathematical & computational status |
| --- | --- | --- |
| **(a) Explicit closed-form onset** | `mvW0_exponent_effective` ($W_0$, $\mathrm{spare}=1, r_L=216$), `mvProd2_exponent_effective` ($W_0 W_1$, $\mathrm{spare}=2, r_L=729$), `mvQuot2_exponent_effective` ($W_0 / W_1$, $\mathrm{spare}=2, r_L=729$), `mvProd3_exponent_effective` ($W_0 W_1 W_2$, dynamic $\mathrm{spare}=3, r_L=1728$), `mvQuot3_exponent_effective` ($(W_0 W_2)/W_1$, dynamic $\mathrm{spare}=3, r_L=1728$) | Total closed-form arithmetic formula `mvEffectiveOnset i spare rL c0 C0 ε : ℕ` with symbolically proved certificates (`mvCertify_Prod3`, `mvCertify_Quot3`, `tailQ_pow729_le_weightQ_pow216`); **zero search** and **zero reduction of giant powers** $3^{216}, 3^{729}, 3^{1728}$ |
| **(b) Verified effective certificate-to-onset algorithm** | `mvField_certified_exponent_effective` | Total computable map taking any expression code `i` (`decodeSparseExpr i = (p, q)`) and any certified shell `rL` (`mvCertifyAtShell p q rL = some (axis0, c0, C0)`) to the guaranteed threshold `mvEffectiveOnset i (freshSpare (activeVars p q)) rL c0 C0 ε` |
| **(c) Terminating computable certificate search** | `mvCertifyAtShell`, `mvSearchCertUpTo`, `mvSearchCertUpTo_sound`, `mvSearchCertUpTo_complete`, `mvField_sparse_certify_terminates` | `mvSearchCertUpTo p q R` is a total computable bounded search over shells $0 \le r \le R$; `mvField_sparse_certify_terminates` proves unconditionally (using `mvField_algIndep` + `evalSparseBox_tendsto` + `wronskian_ne_zero_mem_activeVars`) that a certifying shell $r_L$ exists for every nonconstant rational pair. **No polynomial bit-complexity claim is made from termination alone** |
| **(d) Existential onset & exact exponent $2$** | `mvField_mvRat_exponent`, `mvField_mvRat_exponent_of_not_const_mul`, `IrrationalityExponentTwo` | Classical `∀ ε > 0, ∃ q0, ...` (`ExponentAtMostTwo`) paired with `Irrational` and Dirichlet's separately proved `dirichlet_exponent_at_least_two` (`∀ q0, ∃ a q, q0 ≤ q ∧ 1 ≤ q ∧ |y - a/q| < 1/q^2`) |

---

## 3. Module Architecture and Headline Lean Signatures

```mermaid
flowchart TD
    P86["Phase86Det + Phase88JointWords + JointWeyl"] --> Budget["Phase92FieldBudget.lean (198 decls)"]
    P90["Phase90Guard{Bridge,Budget,Spec,Theorem}"] --> Bridge["Phase92FieldBridge.lean (316 decls)"]
    P91["Phase91FieldBridge"] --> Bridge
    Mathlib["Mathlib: MvPolynomial.{PDeriv,Rename,Equiv}, UniqueFactorization, AlgebraicIndependent"] --> Bridge
    Bridge --> Budget
    Budget --> Spec["Phase92FieldSpec.lean (86 decls)"]
    P90 --> Spec
    Spec --> Theorem["Phase92FieldTheorem.lean (98 decls)"]
```

| Module | Declarations | Key exports & role |
| --- | ---: | --- |
| [`Phase92FieldBridge.lean`](../../../NormalityChecker/Phase92FieldBridge.lean) | 316 | `SparsePoly`, `activeVars`, `freshSpare`, `lt_freshSpare`, `freshSpare_not_mem`, `evalSparseRatR_inactive_invariant`, `pderiv_rename_of_injective`, `rename_injective`, `exists_sparsePolys_of_mvPolys`, `MvRatNonconstant`, `mvRatNonconstant_iff_not_const_mul`, `evalSparseBox`, `scanWronskians`, `mvCertify`, `mvCertify_mono`, `mvCertify_spec`, `mvCand0`, `mvCand1`, `blockChildSums`, `mvGuardDecision`, `inMvSimplex`, `sum_block_weights_add_tail_lt`, `mv_guard_step_margin`, `decodeSparseExpr`, `mvCertify_Prod3`, `mvCertify_Quot3`, `spare_lt_width_of_cube`, `mvEffectiveStartShell`, `mvEffectiveOnset`, `mv_denominator_coverage_effective`, `dirichlet_approx_finite`, `dirichlet_exponent_at_least_two`, `IrrationalityExponentTwo` |
| [`Phase92FieldBudget.lean`](../../../NormalityChecker/Phase92FieldBudget.lean) | 198 | `encodeSparseChunk`, `decodeSparseChunk`, `decodeRowSparse`, `exists_row_decodeRowSparse`, `mvFieldScore`, `mvPerturbedLabels`, `MvFieldBudgetSmall`, `multi_slot_cavg_le`, `mv_tangent_mean`, `sparse_poly_error`, `sparse_rat_error`, `mv_fourier_of_wronskian_ne`, `mv_normal_of_wronskian_ne`, `mvPerturbed_mvPoly_grad_ne`, `mvPerturbed_mvPoly_normal_iff`, `mvPerturbed_algIndep`, `mvPerturbed_mvRat_normal`, `not_jointUniform_of_rat_comb`, `tupleClearedNum`, `tupleClearedDen`, `mvPerturbed_mvRat_jointUniform_iff`, `mvPerturbed_mvRat_words` |
| [`Phase92FieldSpec.lean`](../../../NormalityChecker/Phase92FieldSpec.lean) | 86 | `mvOverride`, `mvChoose`, `mvState`, `mvFieldLabels`, `mvFieldPath`, `mvFieldW`, `mvFieldApproximate`, `mvFieldStable`, `mvFieldW_series`, `mvFieldApproximate_error`, `mvField_infinite_label`, `mvFieldW_pos`, `mv_box0_bounds`, `mv_box1_bounds`, `mv_box2_bounds`, `tailQ_pow729_le_weightQ_pow216`, `mvOverride_congr`, `mv_forcedCount_le`, `mv_budgetSmall`, `mv_offer_margin` |
| [`Phase92FieldTheorem.lean`](../../../NormalityChecker/Phase92FieldTheorem.lean) | 98 | `mvField_algIndep`, `mvField_mvPoly_normal_iff`, `mvField_mvRat_normal`, `mvField_mvRat_normal_of_not_const_mul`, `mvField_mvRat_jointUniform_iff`, `mvField_mvRat_words`, `mvShellBoxes`, `mvCertifyAtShell`, `mvSearchCertUpTo`, `mvSearchCertUpTo_sound`, `mvField_certified_exponent_effective`, `mvW0/Prod2/Quot2/Prod3/Quot3_exponent_effective`, `mvField_sparse_certify_terminates`, `mvField_mvRat_exponent`, `mvField_mvRat_exponent_of_not_const_mul`, `mvField_main_theorem`, plus 6 kernel-verified sanity replays and negative controls |

### Headline formal types

```lean
def mvFieldLabels (m : ℕ) : ℕ
noncomputable def mvFieldW (lbl : ℕ) : ℝ
def mvFieldApproximate (lbl u : ℕ) : ℚ

def IrrationalityExponentTwo (y : ℝ) : Prop :=
  ExponentAtMostTwo y ∧
  ∀ q0 : ℕ, ∃ (a : ℤ) (q : ℕ), q0 ≤ q ∧ 1 ≤ q ∧ |y - (a : ℝ) / (q : ℝ)| < 1 / (q : ℝ) ^ 2

theorem mvField_algIndep {d : ℕ} (ι : Fin d → ℕ) (hι : Function.Injective ι) :
    AlgebraicIndependent ℚ (fun k : Fin d => mvFieldW (ι k))

theorem mvField_mvRat_normal_of_not_const_mul {d : ℕ} {ι : Fin d → ℕ}
    (hι : Function.Injective ι) (P Q : MvPolynomial (Fin d) ℚ) (hQ : Q ≠ 0)
    (hnc : ∀ c : ℚ, P ≠ MvPolynomial.C c * Q) :
    MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q ≠ 0 ∧
    ∀ b : ℕ, 2 ≤ b →
      NormalIn b (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                  MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q)

theorem mvField_mvRat_exponent_of_not_const_mul {d : ℕ} {ι : Fin d → ℕ}
    (hι : Function.Injective ι) (P Q : MvPolynomial (Fin d) ℚ) (hQ : Q ≠ 0)
    (hnc : ∀ c : ℚ, P ≠ MvPolynomial.C c * Q) :
    MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q ≠ 0 ∧
    ExponentAtMostTwo (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                       MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) ∧
    Irrational (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q) ∧
    IrrationalityExponentTwo (MvPolynomial.aeval (fun k => mvFieldW (ι k)) P /
                              MvPolynomial.aeval (fun k => mvFieldW (ι k)) Q)

theorem mvField_mvRat_jointUniform_iff {d m : ℕ} {ι : Fin d → ℕ}
    (hι : Function.Injective ι) (b : ℕ) (hb : 2 ≤ b)
    (P Q : Fin m → MvPolynomial (Fin d) ℚ) (hQ : ∀ j, Q j ≠ 0) :
    JointUniform b (fun j : Fin m =>
      MvPolynomial.aeval (fun k => mvFieldW (ι k)) (P j) /
      MvPolynomial.aeval (fun k => mvFieldW (ι k)) (Q j)) ↔
    (∀ t : Fin m → ℤ, t ≠ 0 → ∀ c : ℚ,
      ∑ j : Fin m, MvPolynomial.C (t j : ℚ) * tupleClearedNum P Q j ≠
        MvPolynomial.C c * tupleClearedDen Q)
```

---

## 4. Edge Cases, Sanity Replays, and Negative Controls

All six concrete sanity-check and control theorems in [`NormalityChecker/Phase92FieldTheorem.lean`](../../../NormalityChecker/Phase92FieldTheorem.lean) are verified inside the Lean 4 kernel without `native_decide`:

1. **`replay_three_var_prod_and_quot_spare3` (3-variable product $W_0 W_1 W_2$ & quotient $(W_0 W_2) / W_1$ with dynamic `freshSpare = 3`):** Verifies `mvFieldLabels 1 = 0`, `mvFieldApproximate 0 3 = 56/81`, `freshSpare [0, 1, 2] = 3`, `freshSpare [0, 2, 1] = 3`, all-base normality and `IrrationalityExponentTwo` of both $W_0 W_1 W_2$ and $(W_0 W_2) / W_1$, and replays an active width-4 guard step on `mvExprQuot3` ($(x_0 x_2) / x_1$) at $m = 5$: `mvCertify` selects `axis = 1` (where the partial Wronskian $H_1 = -x_0 x_2 < 0$ is strictly negative), branch 0 hits the threat $1$ (`distBox 1 B0 = 0`), `findThreat` locates `some 1`, and `mvGuardDecision = true` swaps `axis = 1` with dynamically computed `spare = 3` while keeping non-axis active coordinates $0$ and $2$ fixed at slots $11$ and $9$, achieving `guardMargin c 5 < distBox 1 B1`.
2. **`replay_nonconsecutive_injection_1_4_7` (Nonconsecutive label injection $\iota = [1, 4, 7]$ with dynamic `freshSpare = 8`):** Verifies `AlgebraicIndependent ℚ (mvFieldW ∘ ![1, 4, 7])`, definedness ($W_4 \ne 0$), all-base normality, irrationality, and `IrrationalityExponentTwo` of $(W_1 W_7) / W_4$, and confirms `activeVars = [1, 7, 4]`, `freshSpare = 8`, and `mvCertify = some (4, 576/361, 625/324)`.
3. **`replay_arity_zero_and_redundant_variable` ($d = 0$ empty arity & redundant/cancelling variable names):** Verifies `AlgebraicIndependent ℚ (mvFieldW ∘ Fin.elim0)` and `∀ P0 Q0 : MvPolynomial (Fin 0) ℚ, ¬ MvRatNonconstant P0 Q0` at $d = 0$ (`mvCertify (sparseConst 5) (sparseConst 2) = none`), together with $d = 3$, $P = (X_0 + 1) X_2$, $Q = X_0 + 1$ (where $X_1$ is unused and $X_0 + 1$ cancels so both $\partial_0(P/Q)$ and $\partial_1(P/Q)$ vanish identically, yet $\partial_2$ certifies all-base normality, `IrrationalityExponentTwo`, and `mvCertify` along `axis = 2` with `freshSpare = 3` despite `boxDistZero J_0 = 0`).
4. **`replay_nontrivial_declined_guards` (Six declined-guard mechanisms + recovery):** Verifies (i) dynamic spare unavailability at $r = 729$ for reserved slot $t = 7$ (`decodeSparseExpr (trailingZeros 8) = mvExprProd3`, `freshSpare = 3`, `slotOf 729 (rankOf 729 7) = some 7`, yet `mvOverride 729 past (rankOf 729 7) x729 = none` because `width 729 = 3`, followed by permanent availability `3 < width 1728`), (ii) critical hyperplane $(x_0 - x_2)^2$ across $x_0 = x_2$, (iii) gradient ratio violation $C = 3c > 2c$ and subsequent recovery at $S_2 = S_0 + 3 U_3$, (iv) endpoint pole $x_0 / (15309 x_2 - 2)$ at $x_2 = 2/15309$ and recovery at $m = 5, S_2 = 2/15309 + a_3$, and (v) constant rational ratio $(-3 x_0 x_2) / (2 x_0 x_2)$ with nonempty syntactic `activeVars = [0, 2]`.
5. **`replay_inactive_label_invariance_and_counterexample` (Arbitrary-arity inactive invariance + 3-variable counterexample):** Pairs `evalSparseRatR_inactive_invariant` with an explicit certified 3-variable width-4 counterexample $R(x_0, x_1, x_2) = x_0 + x_1 + x_2 - (S_0 + S_1 + S_2 + a_3 + a_5 + a_7)$ (`mvCertify = some (0, 1, 1)`): swapping `axis = 0` with active coordinate $1$ collapses both branches to $R = 0$ (`distBox 0 B_bad0 = distBox 0 B_bad1 = 0`), whereas swapping with dynamically computed `freshSpare = 3` achieves `guardMargin 1 3 < distBox 0 B_chosen`.
6. **`replay_joint_character_iff_control` (Joint character `iff` positive & negative controls):** Proves `JointUniform b ![W_0, W_1, W_0 W_1 W_2, (W_0 W_2) / W_1]` for every $b \ge 2$, and contrasts it with `![W_0 / W_1, (W_0 + W_1) / W_1]`, where **both** coordinates are individually normal in every base $b \ge 2$ yet satisfy $1 \cdot (W_0 / W_1) - 1 \cdot ((W_0 + W_1) / W_1) = -1 \in \mathbb{Q}$ and therefore fail `JointUniform b` in every base $b \ge 2$.

---

## 5. Scope Boundaries and Open Premises Outside This Formalization

- **Base field $\mathbb{Q}$ vs. larger coefficient fields:** Every theorem proved here is unconditional over the rational base field $\mathbb{Q}$ (`MvPolynomial (Fin d) ℚ`). Extending rational-field normality from $\mathbb{Q}(W_{\iota(0)}, \dots, W_{\iota(d-1)})$ to transcendental coefficient extensions such as $\mathbb{Q}(\ln 2)(W_{\iota(0)}, \dots, W_{\iota(d-1)})$ is a distinct open problem subject to the $\ln 2$ determinant/cross-base barriers (`BA-351`, `BA-355`) and is neither claimed nor attempted here.
- **Computability vs. polynomial bit-complexity:** `mvFieldLabels`, `mvFieldApproximate`, `mvEffectiveOnset`, and `mvSearchCertUpTo` are total computable Lean definitions over exact `ℕ`/`ℤ`/`ℚ`. As in Phases 86–91, greedy tree evaluation inspects $|P_r| = w_r!$ permutations per block and `mvSearchCertUpTo` performs an unbounded shell scan whose termination is proved via `mvField_algIndep`; polynomial-time bit complexity is not formalized in Lean and is never inferred from termination alone.
- **Benchmarks and review discipline:** Finite replay evaluations certify only their stated finite rational facts and counterexamples, and change no status in `BC-01`…`BC-50` or `arithmetic-families.toml`. Cross-model or automated kernel verification is not independent human peer review.
