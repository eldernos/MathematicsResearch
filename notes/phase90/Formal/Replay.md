# Hail Replay and Kernel Audit of Phase 90 Package D

**Kernel-verified.** All four modules below were compiled from scratch with fatal warnings (`-DwarningAsError=true`), replayed verbatim with `lake env leanchecker -v`, and checked exhaustively across every declaration (616 total, including private and compiler-generated declarations) on **Hail** in an isolated workspace cloned from the pinned Phase 89 combined checkout (`93ec81ed9aeebbcb9f2ee967a2321b768f01966c`) with its built `.lake` directory copied via `cp -a --reflink=auto` (never mutating any Phase 89 directory).

- **Toolchain:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
- **Worktree base commit:** `f519356f63835d3eddab59d200c8699a36070ed0`
- **Warnings / `sorry` / non-standard axioms:** `0` / `0` / `0`

| Module | Git blob (`--no-filters`) | Declarations checked | `-DwarningAsError=true` | `leanchecker -v` | Allowed axioms only |
| --- | --- | ---: | --- | --- | --- |
| [`NormalityChecker.Phase90GuardBudget`](../../../NormalityChecker/Phase90GuardBudget.lean) | `1d7132dc5a924ae4ac6dda09cb6bc107e520cb5f` | 153 | pass | pass | pass |
| [`NormalityChecker.Phase90GuardBridge`](../../../NormalityChecker/Phase90GuardBridge.lean) | `ceb25acf9de152cbb4b40521b76bad57b3953f46` | 347 | pass | pass | pass |
| [`NormalityChecker.Phase90GuardSpec`](../../../NormalityChecker/Phase90GuardSpec.lean) | `4b209980007c9a3030d02779e3d34bca9083fff4` | 57 | pass | pass | pass |
| [`NormalityChecker.Phase90GuardTheorem`](../../../NormalityChecker/Phase90GuardTheorem.lean) | `77cac1c62d7588d6ee89560c44f07fafb4d0e28b` | 59 | pass | pass | pass |

All **616** declarations passed `Lean.collectAxioms` against `[propext, Classical.choice, Quot.sound]`. Every explicit `#print axioms` command on the main theorems and concrete replays returned only `[propext, Classical.choice, Quot.sound]`.

## Concrete Replay Theorems Checked in the Kernel

All five replay theorems in [`NormalityChecker/Phase90GuardTheorem.lean`](../../../NormalityChecker/Phase90GuardTheorem.lean) are proved inside the Lean kernel (without `native_decide` or `Lean.ofReduceBool`):

1. **`replay_prefix`**: Confirms `guardLabels 1 = 0`, `guardLabels 3 = 0`, `guardLabels 7 = 0`, and `guardApproximate 3 = 56 / 81`.
2. **`replay_non_greedy_forced_choice`**: On a concrete 1-block tree (`q = 1`, `A = Bool`, `T = Unit`) with score `false ↦ 0`, `true ↦ 1`, proves greedy `descend` chooses `false` (energy `0`) while a forced override `descendWith` chooses `true` (energy `1`, `forcedSteps = 1`), strictly differing from greedy.
3. **`replay_failed_guard_tests`**: Confirms `certify` returns `none` (triggering greedy fallback) for:
   - critical point $t^2 - t$ on $[2/5, 3/5]$, and succeeds after shrinking to $[7/12, 3/5]$;
   - pole $1 / (2t - 1)$ on $[2/5, 3/5]$, and succeeds after shrinking to $[7/12, 3/5]$;
   - constant $(t + 1)/(t + 1)$ on $[2/5, 3/5]$;
   - zero denominator $1/0$ on $[2/5, 3/5]$.
4. **`replay_ordinary_greedy_step`**: Proves `slotOf 216 1 = none` and `guardOverride 216 past 1 x = none` for every `past` and `x`, demonstrating an ordinary greedy step at an unreserved block in shell $216$.
5. **`replay_active_guard_and_negative_control`**: At $m = 5$, $w = 2$, $S = 56/81$, for the centered square $R(t) = (1476225 t^2 - 708964)/1476225 = t^2 - (S + a_5)^2$:
   - proves $R(S + a_5) = 0$;
   - proves `certify p q [S, S + tailQ 5] = some (1, 1123/810)` (with cap `guardCap (1123/810) 5 = 14`);
   - proves `findThreat` locates the unique threat `some 0` in the enlarged parent image;
   - proves `guardDecision` returns `true` (switching to branch 1 `cand1`, away from $0$);
   - proves branch 1 satisfies the strict margin `guardMargin 1 5 < distBox 0 B1`, while branch 0 has `distBox 0 B0 = 0` (negative control where the unguarded branch hits $0$ and violates the margin).

## Reproduction Commands (Hail)

From an isolated checkout root on Hail with the repository's `.lake` dependencies built and the four `NormalityChecker/Phase90Guard*.lean` files present, save the Lean audit block below as `../p90-d-audit.lean` with LF line endings and run:

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=4
rm -f .lake/build/lib/lean/NormalityChecker/Phase90Guard*.olean \
      .lake/build/lib/lean/NormalityChecker/Phase90Guard*.ilean
lake env lean --version
for m in Budget Bridge Spec Theorem
do
  f=NormalityChecker/Phase90Guard$m
  o=.lake/build/lib/lean/$f
  git hash-object --no-filters "$f.lean"
  lake env lean -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
done
for m in Budget Bridge Spec Theorem
do
  lake env leanchecker -v NormalityChecker.Phase90Guard$m
done
LEAN_NUM_THREADS=3 lake env lean -DwarningAsError=true ../p90-d-audit.lean 2>&1 | tee ../p90-d-audit.log
sha256sum ../p90-d-audit.lean ../p90-d-audit.log
```

The executed Hail run exited with status `0`, producing:
- `p90-d-audit.lean` SHA-256: `15c69483bd9d50fc74f07b1bd03ad58c86cce3e2b2a36cb6b46b0d3ab2e16ff1`
- `p90-d-audit.log` SHA-256: `4650ff70613dbf3d75769f49196cf3a52980e8de62fb0bec547f3339ec99eead`

### Audit Script (`p90-d-audit.lean`)

```lean
import NormalityChecker.Phase90GuardTheorem
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for m in [`NormalityChecker.Phase90GuardBudget, `NormalityChecker.Phase90GuardBridge,
            `NormalityChecker.Phase90GuardSpec, `NormalityChecker.Phase90GuardTheorem] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    for n in names do
      unless env.contains n do throwError "Missing declaration {n}"
      let axs ← collectAxioms n
      if axs.any (fun a => !allowed.contains a) then
        throwError "Unexpected dependency for {n}: {axs}"
    logInfo m!"Checked {names.size} declarations in {m}."

open NormalityChecker Phase90Guard SimpleNormalityKernel Finset Filter Topology
#check @descendWith_sqrt_energy_le
#check @descendWith_score_le
#check @perturbed_powers_uniform
#check @perturbed_polynomial_normal_iff
#check @perturbed_X_transcendental
#check @unique_rat_in_short_Icc
#check @findThreat_some
#check @findThreat_none
#check @certify_mono
#check @certify_spec
#check @guard_step_margin
#check @approx_iff_linear_form
#check @denominator_coverage_effective
#check guardLabels
#check guardStable
#check guardOverride_congr
#check guard_forcedCount_le
#check guard_budgetSmall
#check @guard_offer_margin
#check @guard_powers_fourier
#check @guard_powers_normal
#check guard_powers_uniform
#check @guard_powers_box
#check @guard_powers_words
#check @guard_powers_inside
#check guard_fourth_uniform
#check @guard_fourth_words
#check guard_polynomial_normal_iff
#check guard_X_transcendental
#check @guard_polynomial_uniform
#check @guard_polynomial_words
#check @guard_certified_exponent_effective
#check @guardX_exponent_effective
#check guardX_exponentAtMostTwo
#check @guardX_linear_effective
#check @guardX_sq_exponent_effective
#check guardX_sq_exponentAtMostTwo
#check guard_rational_image_exponent
#check guard_main_theorem
#check replay_prefix
#check replay_non_greedy_forced_choice
#check replay_failed_guard_tests
#check replay_ordinary_greedy_step
#check replay_active_guard_and_negative_control

#print axioms descendWith_sqrt_energy_le
#print axioms perturbed_powers_uniform
#print axioms guard_step_margin
#print axioms denominator_coverage_effective
#print axioms guard_powers_words
#print axioms guard_polynomial_normal_iff
#print axioms guard_X_transcendental
#print axioms guardX_exponent_effective
#print axioms guardX_sq_exponent_effective
#print axioms guard_rational_image_exponent
#print axioms guard_main_theorem
#print axioms replay_prefix
#print axioms replay_non_greedy_forced_choice
#print axioms replay_failed_guard_tests
#print axioms replay_ordinary_greedy_step
#print axioms replay_active_guard_and_negative_control
```

### Excerpt of Recorded Hail Audit Output

```text
Checked 153 declarations in NormalityChecker.Phase90GuardBudget.
Checked 347 declarations in NormalityChecker.Phase90GuardBridge.
Checked 57 declarations in NormalityChecker.Phase90GuardSpec.
Checked 59 declarations in NormalityChecker.Phase90GuardTheorem.
...
'NormalityChecker.Phase90Guard.descendWith_sqrt_energy_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.perturbed_powers_uniform' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.guard_step_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.denominator_coverage_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.guard_powers_words' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.guard_polynomial_normal_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.guard_X_transcendental' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.guardX_exponent_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.guardX_sq_exponent_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.guard_rational_image_exponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.guard_main_theorem' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.replay_prefix' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.replay_non_greedy_forced_choice' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.replay_failed_guard_tests' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.replay_ordinary_greedy_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase90Guard.replay_active_guard_and_negative_control' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Project-wide integration (`docs/data/lean-units.toml`, `lakefile.toml`, `Audit.lean`, declaration index, registry, and full-suite verification) is separate coordinator work. Cross-model or automated verification is not independent human peer review.
