# Hail Replay and Kernel Audit of Phase 91 Package E

**Kernel-verified.** All four modules below were compiled from scratch with fatal warnings (`-DwarningAsError=true`), replayed verbatim with `lake env leanchecker -v`, and checked exhaustively across every declaration (**673** total, including private and compiler-generated declarations) on **Hail** in an isolated workspace cloned from the pinned Phase 90 baseline with its built `.lake` cache copied via `cp -a --reflink=auto` (leaving all existing Phase 90 modules and shared unit manifests untouched).

- **Toolchain:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
- **Worktree base commit:** `9ef42be62143a77929881658b37caf911b374bc2`
- **Warnings / `sorry` / non-standard axioms:** `0` / `0` / `0`

| Module | Git blob (`--no-filters`) | SHA-256 | Declarations checked | `-DwarningAsError=true` | `leanchecker -v` | Allowed axioms only |
| --- | --- | --- | ---: | --- | --- | --- |
| [`NormalityChecker.Phase91FieldBridge`](../../../NormalityChecker/Phase91FieldBridge.lean) | `bcc361d87202e4589c6c7b34ed266f89df4b976d` | `950a1a1306d920ce77ecddf010d189dcdcb9b5d4671a09e89c142cc76a879116` | 275 | pass | pass | pass |
| [`NormalityChecker.Phase91FieldBudget`](../../../NormalityChecker/Phase91FieldBudget.lean) | `5c84ac253670c72cb70004f73048c53921acba7a` | `84ec0f6750758ab1b7f19b92745ffbaa99bd43be1464b61c14f5a86982c0c66e` | 244 | pass | pass | pass |
| [`NormalityChecker.Phase91FieldSpec`](../../../NormalityChecker/Phase91FieldSpec.lean) | `55f69160806431ef6adde4e72cc3ec4203e1ca19` | `92ffdf4bf399fb9bb4dfb144d4c9803e2d15bc031bf49a86f3cac540c25f3c79` | 77 | pass | pass | pass |
| [`NormalityChecker.Phase91FieldTheorem`](../../../NormalityChecker/Phase91FieldTheorem.lean) | `16c16f986273f595b7adcebbb7e566deec84a4db` | `eed102bbb1e03519f84c848531b7f200bdf3d3b4955cfc8eabf66eb4d9400b27` | 77 | pass | pass | pass |

All **673** declarations passed `Lean.collectAxioms` against `[propext, Classical.choice, Quot.sound]` (zero occurrences of `Lean.ofReduceBool` or `sorryAx`). Every explicit `#print axioms` query on the computable selector, helper theorems, headline theorems, and all six concrete replay and negative-control theorems returned only `[propext, Classical.choice, Quot.sound]`.

---

## Concrete Replay and Negative-Control Theorems Checked in the Kernel

All six witness and control theorems in [`NormalityChecker/Phase91FieldTheorem.lean`](../../../NormalityChecker/Phase91FieldTheorem.lean) are proved inside the Lean 4 kernel (using exact rational reduction and `norm_num`, never `native_decide`):

1. **`replay_field_prefix_and_LS82_slot3`**:
   - Confirms `fieldLabels 1 = 0`, `fieldLabels 3 = 0`, `fieldLabels 7 = 0`, `fieldApproximate 0 3 = 56 / 81`, `fieldApproximate 1 3 = 0`, and `fieldApproximate 2 3 = 0`.
   - Verifies `LS-82` §7's exact slot-3 bivariate witness $R(x, y) = (162 x + 162 x y - 31) / 162$ at $m = 3, w = 3, S_0 = 2/3, S_1 = 0$: `bivCertify` returns `some (0, 1, 37/36)`, `fieldCap (37/36) 3 = 3`, `guardMargin 1 3 = 1/162`, `findThreat` locates `some (1/2)` in the enlarged parent image, and `fieldGuardDecision` returns `true` (selecting $(2, 0, 1)$ via inactive spare label $2$), achieving `guardMargin 1 3 < distBox (1/2) B1` while branch 0 $(0, 2, 1)$ violates the margin (`distBox (1/2) B0 < guardMargin 1 3`).
2. **`replay_quotient_guard_small_params`**:
   - At $m = 5, w = 3, S_0 = 2/3, S_1 = 1/3$, evaluates the centered quotient $R(x, y) = (296703 x - 590500 y) / (296703 y) = x/y - (S_0 + a_9)/(S_1 + a_5)$ whose selected partial derivative (`axis = 1`, $H_1 = -296703^2 x_0 < 0$) is **negative** and whose branch-0 basepoint hits $0$:
   - Proves `bivCertify` returns `some (1, 194400/32761, 361/60)` (`fieldCap = 5`), `findThreat` locates `some 0`, `fieldGuardDecision = true` switches to branch 1 with `guardMargin < distBox 0 B1`, while branch 0 has `distBox 0 B0 = 0`.
3. **`replay_nontrivial_declined_guards`**:
   - Exhibits five distinct declined-guard mechanisms returning `none` (triggering greedy fallback), together with recovery after box shrinking:
     1. **Missing spare inactive label at $r = 216$ ($w_{216} = 2 < 3$)**: block $j = 0$ is a reserved mesh rank (`slotOf 216 0 = some 0`), yet `fieldOverride 216 past 0 x216 = none`;
     2. **Critical diagonal**: $(x - y)^2$ across $x = y$ (`bivCertify = none`);
     3. **Gradient ratio violation ($C > 2c$ with $c > 0$)**: $(x - y)^2$ at $S_1 = 1/3 + 2 U_9$ declines (`C = 3c > 2c`), then **recovers** (`isSome = true`) at $S_1 = 1/3 + 3 U_9$;
     4. **Interior pole**: $x / (15309 y - 2)$ (`LS-82` index 4) declines when $y = 2/15309$ lies at the box endpoint, then **recovers** (`isSome = true`) at $m = 15, S_1 = 2/15309 + a_9$;
     5. **Constant rational ratio**: $(-3 x y) / (2 x y)$ declines (`H_0 = H_1 = 0`).
4. **`replay_vanishing_other_partial_allowed`**:
   - Confirms $R(x, y) = x + (3y - 1)^2$ at $S_0 = 2/3, S_1 = 1/3, m = 5$ has `boxDistZero J1 = 0` ($0 \in J_1$) yet certifies (`isSome = true`) along `axis = 0`.
5. **`replay_inactive_label_invariance_and_counterexample`**:
   - Exhibits a certified counterexample to dropping the inactive-label check: at $m = 5, w = 3, S_0 = 2/3, S_1 = 1/9$, $R(x, y) = x + y - 59671/76545 = x + y - (S_0 + S_1 + a_5 + a_7)$ certifies with `some (0, 1, 1)`. Swapping active `axis = 0` with **active** label $1$ ($(0, 1, 2)$ vs. $(1, 0, 2)$) produces `bad0 = (S_0 + a_5, S_1 + a_7)` and `bad1 = (S_0 + a_7, S_1 + a_5)` with $R(\mathrm{bad}_0) = R(\mathrm{bad}_1) = 0$ and `distBox 0 B_bad0 = distBox 0 B_bad1 = 0` (complete collapse of branch separation!), whereas swapping active `axis = 0` with **inactive** spare label $2$ achieves `guardMargin 1 5 < distBox 0 B_chosen`.
6. **`replay_dependent_pair_negative_control`**:
   - Proves `¬ PairNormalIn b (fieldW 0 * fieldW 1) (fieldW 0 * fieldW 1)` alongside `PairNormalIn b (fieldW 0 * fieldW 1) (fieldW 0 / fieldW 1)` for every integer base $b \ge 2$.

---

## Reproduction Commands (Hail)

From an isolated checkout root on Hail with the repository's `.lake` dependencies built (including `Phase90Guard*.olean`) and the four `NormalityChecker/Phase91Field*.lean` files present, save the Lean audit block below as `../p91-e-audit.lean` with LF line endings and run inside a physical-RAM-capped user scope (`MemoryMax=10G`, `-j2`):

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
rm -f .lake/build/lib/lean/NormalityChecker/Phase91Field*.olean \
      .lake/build/lib/lean/NormalityChecker/Phase91Field*.ilean
lake env lean --version
for m in Bridge Budget Spec Theorem
do
  f=NormalityChecker/Phase91Field$m
  o=.lake/build/lib/lean/$f
  git hash-object --no-filters "$f.lean"
  sha256sum "$f.lean"
  systemd-run --user --scope -p MemoryMax=10G -p MemorySwapMax=0 \
    lake env lean -j2 -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
done
for m in Bridge Budget Spec Theorem
do
  lake env leanchecker -v NormalityChecker.Phase91Field$m
done
systemd-run --user --scope -p MemoryMax=10G -p MemorySwapMax=0 \
  lake env lean -j2 -DwarningAsError=true ../p91-e-audit.lean > ../p91-e-audit.log 2>&1
sha256sum ../p91-e-audit.lean ../p91-e-audit.log
```

The executed Hail verification exited with status `0`, producing:
- `p91-e-audit.lean` SHA-256: `4e5fd5eef8345c9bf8f50ebc6855e22081c3d06789fb65826c0913ffde01d614`
- `p91-e-audit.log` SHA-256: `b340ca8e46f4a99a6b8d6c4a0d71c896960424a755324a921d54e971f418674f`

### Audit Script (`p91-e-audit.lean`)

```lean
import NormalityChecker.Phase91FieldTheorem
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut total := 0
  for m in [`NormalityChecker.Phase91FieldBridge, `NormalityChecker.Phase91FieldBudget,
            `NormalityChecker.Phase91FieldSpec, `NormalityChecker.Phase91FieldTheorem] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    for n in names do
      unless env.contains n do throwError "Missing declaration {n}"
      let axs ← collectAxioms n
      if axs.any (fun a => !allowed.contains a) then
        throwError "Unexpected dependency for {n}: {axs}"
    total := total + names.size
    logInfo m!"Checked {names.size} declarations in {m}."
  logInfo m!"Total declarations checked across all 4 modules: {total}."

open NormalityChecker Phase91Field SimpleNormalityKernel Finset Filter Topology
#check @simplex_tail_enclosure
#check @biv_simplex_enclosure
#check @evalBivRatR_inactive_invariant
#check @bivCertify
#check @bivCertify_mono
#check @bivCertify_spec
#check @fieldCand0
#check @fieldCand1
#check @fieldCap
#check @fieldGuardDecision
#check @inBivSimplex
#check @inBivSimplex_boxMem
#check @biv_guard_step_margin
#check @bivCertify_Prod
#check @bivCertify_Quot
#check @decodeBivExpr
#check @decodeBivExpr_surjective
#check @fieldEffectiveOnset
#check @field_denominator_coverage_effective
#check @bivDeg
#check @decodeRowBiv
#check @exists_row_decodeRowBiv
#check @fieldScore
#check @two_slot_cavg_le
#check @biv_tangent_mean_fst
#check @biv_tangent_mean_snd
#check @fieldPerturbed_algIndep
#check @BivNonconstant
#check @fieldPerturbed_mvRat_normal
#check @fieldPerturbed_mvRat_uniform
#check @fieldPerturbed_mvRat_words
#check @fieldOverride
#check fieldLabels
#check fieldW
#check fieldApproximate
#check @fieldStable
#check @fieldW_series
#check @fieldApproximate_error
#check @field_infinite_label
#check @fieldW_pos
#check @field_box0_bounds
#check @field_box1_bounds
#check fieldW0_bounds
#check fieldW1_bounds
#check @fieldOverride_congr
#check @field_forcedCount_le
#check field_budgetSmall
#check @field_offer_margin
#check field_algIndep
#check @field_mvPoly_normal_iff
#check @field_mvRat_normal
#check @field_mvRat_uniform
#check @field_mvRat_words
#check @fieldW0_normal
#check @fieldW1_normal
#check @fieldSum_normal
#check @fieldProd_normal
#check @fieldQuot_normal
#check @field_four_tuple_uniform
#check @field_four_tuple_words
#check @field_prod_quot_pairNormal
#check @fieldW0_univariate_rational_normal
#check @field_certified_exponent_effective
#check @fieldW0_exponent_effective
#check @fieldW1_exponent_effective
#check @fieldSum_exponent_effective
#check @fieldProd_exponent_effective
#check @fieldProd_linear_effective
#check fieldProd_exponentAtMostTwo
#check fieldQuot_c0
#check fieldQuot_C0
#check @fieldQuot_exponent_effective
#check @fieldQuot_linear_effective
#check fieldQuot_exponentAtMostTwo
#check @field_mvRat_exponent
#check field_main_theorem
#check replay_field_prefix_and_LS82_slot3
#check replay_quotient_guard_small_params
#check @replay_nontrivial_declined_guards
#check replay_vanishing_other_partial_allowed
#check replay_inactive_label_invariance_and_counterexample
#check @replay_dependent_pair_negative_control

#print axioms fieldLabels
#print axioms fieldApproximate
#print axioms simplex_tail_enclosure
#print axioms evalBivRatR_inactive_invariant
#print axioms biv_guard_step_margin
#print axioms field_denominator_coverage_effective
#print axioms two_slot_cavg_le
#print axioms field_algIndep
#print axioms field_mvRat_normal
#print axioms field_four_tuple_uniform
#print axioms field_four_tuple_words
#print axioms fieldW0_univariate_rational_normal
#print axioms fieldProd_exponent_effective
#print axioms fieldQuot_exponent_effective
#print axioms field_certified_exponent_effective
#print axioms field_mvRat_exponent
#print axioms field_main_theorem
#print axioms replay_field_prefix_and_LS82_slot3
#print axioms replay_quotient_guard_small_params
#print axioms replay_nontrivial_declined_guards
#print axioms replay_vanishing_other_partial_allowed
#print axioms replay_inactive_label_invariance_and_counterexample
#print axioms replay_dependent_pair_negative_control
```

### Excerpt of Recorded Hail `leanchecker -v` and Audit Output

```text
replaying NormalityChecker.Phase91FieldBridge
replaying NormalityChecker.Phase91FieldBudget
replaying NormalityChecker.Phase91FieldSpec
replaying NormalityChecker.Phase91FieldTheorem

Checked 275 declarations in NormalityChecker.Phase91FieldBridge.
Checked 244 declarations in NormalityChecker.Phase91FieldBudget.
Checked 77 declarations in NormalityChecker.Phase91FieldSpec.
Checked 77 declarations in NormalityChecker.Phase91FieldTheorem.
Total declarations checked across all 4 modules: 673.
...
'NormalityChecker.Phase91Field.fieldLabels' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.fieldApproximate' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.simplex_tail_enclosure' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.evalBivRatR_inactive_invariant' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.biv_guard_step_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.field_denominator_coverage_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.two_slot_cavg_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.field_algIndep' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.field_mvRat_normal' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.field_four_tuple_uniform' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.field_four_tuple_words' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.fieldW0_univariate_rational_normal' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.fieldProd_exponent_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.fieldQuot_exponent_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.field_certified_exponent_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.field_mvRat_exponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.field_main_theorem' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.replay_field_prefix_and_LS82_slot3' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.replay_quotient_guard_small_params' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.replay_nontrivial_declined_guards' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.replay_vanishing_other_partial_allowed' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.replay_inactive_label_invariance_and_counterexample' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase91Field.replay_dependent_pair_negative_control' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Project-wide integration (`docs/data/lean-units.toml`, `lakefile.toml`, `Audit.lean`, declaration index, registry, and full-suite verification) is separate coordinator work. Cross-model or automated verification is not independent human peer review.
