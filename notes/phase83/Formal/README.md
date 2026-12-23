# Phase 83 · Formalization Companion (`G3`)

This companion indexes all **59** public declarations proved in Lean 4 during Phase 83 across three new modules in the `NormalityLogSeries` build unit:

1. [`NormalityChecker/Phase83ShellAssembly.lean`](../../../NormalityChecker/Phase83ShellAssembly.lean) — **27** public declarations (867 lines; deterministic shell-rate assembly `O_α(N/K^{1/8})`, explicit safe-start exclusion count, Borel–Cantelli + countable intersection `ae_forall_eventually_notMem`, summability of `shellFailureBound` under `Schedule` `(S)`, simultaneous centered shell-prefix vanishing, and the shell-to-all-prefix passage `ae_tendsto_prefix_avg_of_azuma` conditional on `hmean`). Audited in [`G3a-lean-review.md`](../../../reviews/phase83/G3a-lean-review.md) (`REVISE` on two signature quantifiers), repaired centrally (`82b2212b`), and rechecked **PASS** in [`G3a-lean-recheck-1.md`](../../../reviews/phase83/G3a-lean-recheck-1.md).
2. [`NormalityChecker/Phase83FieldReduction.lean`](../../../NormalityChecker/Phase83FieldReduction.lean) — **20** public declarations (488 lines; finite-generator rational representation, denominator nonvanishing, ground-field descent, `Irrational ↔ Transcendental ↔ IsAbsNormal` equivalences on `K_0 = ℚ(P)`, unconditional kernel-verified proof of `Irrational (Real.log 2)` via a positive integral recurrence, `log_two_not_mem`, joint integer-row equivalences for `K_0` and `K_1`, and Package E multiplicative/additive/quotient transcendence and vanishing-locus classifications). Independently audited **PASS WITH MINOR NOTES** in [`G3b-lean-review.md`](../../../reviews/phase83/G3b-lean-review.md).
3. [`NormalityChecker/Phase83AnalyticAlgebraic.lean`](../../../NormalityChecker/Phase83AnalyticAlgebraic.lean) — **12** public declarations (220 lines; Part I: bivariate `partialT` degree drop, characteristic-0 `partialY_coprime` and `partialT_coprime`, Bézout elimination `exists_bezout_of_coprime`, `partialY_eval_ne_zero`, `partialT_eval_ne_zero`, and `algebraic_branch_derivative` showing `HasDerivAt g (-E(partialT Φ)/E(Φ.derivative)) t ∧ deriv g t ≠ 0`; Part II: noncircular scalar `derivative_descent` and smooth-cutoff `iteratedDeriv_cutoff` / `deriv_cutoff`). Independently audited **PASS WITH MINOR NOTES** in [`G3c-lean-review.md`](../../../reviews/phase83/G3c-lean-review.md).

**Evidence scope and boundaries.** Every declaration listed below is **Kernel-verified** in Lean 4 (`Lean 4.36.0`, `Lake 5.0.0`, compiled with `-DwarningAsError=true` on Hail, zero `sorry`/`admit`/`axiom`/`native_decide`, depending exclusively on subsets of `[propext, Classical.choice, Quot.sound]`). The prose arguments supplying the concrete infinite-product probability law, conditional-mean control `hmean`, existence of the independent log-series generating family `P`, analytic rational-image normality predicate, multivariate branch/chart atlas, and multidimensional Weyl interpretation remain **Paper proof** (or **Lean-supported paper proof** where the named formal cores are imported). Cross-model review is not independent human peer review.

---

## 1. Module summary and Hail audit provenance

| Module | Build unit | Lines | Public decls | Independent audit | Axiom footprint | Remaining paper hypotheses |
| --- | --- | ---: | ---: | --- | --- | --- |
| [`Phase83ShellAssembly.lean`](../../../NormalityChecker/Phase83ShellAssembly.lean) | `NormalityLogSeries` | 867 | 27 | [`G3a-lean-review.md`](../../../reviews/phase83/G3a-lean-review.md) → [`G3a-lean-recheck-1.md`](../../../reviews/phase83/G3a-lean-recheck-1.md) (`PASS`) | `[propext, Classical.choice, Quot.sound]` | Concrete product probability space, filtration, net/restriction index, retained-block selection, upper trim, conditional-mean control `hmean`, and finite-list frequency maximum |
| [`Phase83FieldReduction.lean`](../../../NormalityChecker/Phase83FieldReduction.lean) | `NormalityLogSeries` | 488 | 20 | [`G3b-lean-review.md`](../../../reviews/phase83/G3b-lean-review.md) (`PASS WITH MINOR NOTES`) | `[propext, Classical.choice, Quot.sound]` | Existence of algebraically independent generating family `P`, analytic `RationalImages` normality predicate, and multidimensional Weyl interpretation (`log_two_irrational` is unconditional!) |
| [`Phase83AnalyticAlgebraic.lean`](../../../NormalityChecker/Phase83AnalyticAlgebraic.lean) | `NormalityLogSeries` | 220 | 12 | [`G3c-lean-review.md`](../../../reviews/phase83/G3c-lean-review.md) (`PASS WITH MINOR NOTES`) | `[propext, Classical.choice, Quot.sound]` | Multivariable coordinate reduction, implicit-function existence/smoothstep atlas (C §§2–3), analytic nonflatness, mixed-derivative dictionary, and common B1 event (B §§1–4) |

---

## 2. Declaration crosswalk

### 2.1 `NormalityChecker.Phase83ShellAssembly` (27 declarations)

- **Shell geometry & deterministic rate (12):** `shellStarts`, `safeStarts`, `slotValue`, `blockMean`, `shellConst`, `card_Ico_ceil_le`, `mem_shellStarts`, `card_shellStarts_le`, `card_unsafe_le`, `safe_slot_ge`, `nat_le_sqrt_three_pow`, `shell_block_mean_le`, `shell_total_le` (13 incl. defs).
- **Borel–Cantelli, `(S)` summability, and simultaneous Azuma event (5):** `ae_eventually_notMem_of_summable`, `ae_forall_eventually_notMem`, `Schedule`, `shellFailureBound`, `summable_shellFailureBound`, `ae_eventually_shell_centered_small` (6 incl. `Schedule`/`shellFailureBound`).
- **Shell-to-all-prefix passage & eventual rate vanishing (8):** `shellCut`, `shellStarts_eq`, `shellCut_succ_sub_le`, `tendsto_prefix_avg_of_shell_prefix_small`, `ae_tendsto_prefix_avg`, `ae_tendsto_prefix_avg_of_azuma`, `shell_rate_div_tendsto`, `shell_total_eventually_small`.

### 2.2 `NormalityChecker.Phase83FieldReduction` (20 declarations)

- **Field generation, scalar equivalences & `ln 2` exclusion (12):** `finite_fraction`, `denominator_ne_zero`, `ground_field_descent`, `transcendental_iff_outside`, `outside_iff_nonconstant`, `RationalImages` (def), `image_of_outside`, `irrational_iff_transcendental`, `scalar_equivalences`, `irrational_not_mem`, `log_two_irrational` (*unconditional*), `log_two_not_mem`.
- **Joint character reductions (4):** `independent_iff_irrational_rows`, `independent_iff_transcendental_rows`, `independent_iff_normal_rows`, `rows_iff_ground_rows`.
- **Package E factorization characters (4):** `product_character`, `additive_character`, `quotient_character`, `quotient_rows_iff_irrational`.

### 2.3 `NormalityChecker.Phase83AnalyticAlgebraic` (12 declarations)

- **Part I — Algebraic branch separability & derivative nonvanishing (9):** `partialT` (def), `partialT_natDegree_lt`, `partialY_ne_zero`, `partialY_coprime`, `partialT_coprime`, `exists_bezout_of_coprime`, `partialY_eval_ne_zero`, `partialT_eval_ne_zero`, `algebraic_branch_derivative`.
- **Part II — Analytic derivative descent & smooth-cutoff agreement (3):** `derivative_descent`, `iteratedDeriv_cutoff`, `deriv_cutoff`.
