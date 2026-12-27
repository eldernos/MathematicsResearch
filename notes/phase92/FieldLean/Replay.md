# Hail Replay and Kernel Audit of Phase 92 Package E

**Kernel-verified.** All four modules below were compiled cleanly from scratch with fatal warnings (`-DwarningAsError=true`), replayed verbatim with `lake env leanchecker -v`, and audited exhaustively across every declaration (**698** total, including private and compiler-generated declarations) on **Hail** under `systemd-run --user --scope -p MemoryMax=10G -p MemorySwapMax=0` with `-j2` (never WSL, leaving all existing `.lean` files, `Audit.lean`, `lakefile.toml`, and `docs/data/lean-units.toml` untouched).

- **Toolchain:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
- **Worktree base commit:** `6f91ee813486a2f5225b896e62853064495a87d4`
- **Warnings / `sorry` / `native_decide` / non-standard axioms:** `0` / `0` / `0` / `0`

| Module | Git blob (`--no-filters`) | SHA-256 | Clean compile (`-j2`) | Declarations checked | `-DwarningAsError=true` | `leanchecker -v` | Allowed axioms only |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| [`NormalityChecker.Phase92FieldBridge`](../../../NormalityChecker/Phase92FieldBridge.lean) | `2e11d0936faf12806f9b0d5b8e05354d9df63ad3` | `f85fbd4833ee1107a87874dd7b29ea4431d616c5411bc579eead899c479a2c77` | 48.54 s | 316 | pass | pass | pass |
| [`NormalityChecker.Phase92FieldBudget`](../../../NormalityChecker/Phase92FieldBudget.lean) | `6b0a347c78aff6baa05308d55733bee171f5faf3` | `37d7c5e43bf25a72299339c3ae0e55b415debabb7ba5727b5898d136d42fb56b` | 13.69 s | 198 | pass | pass | pass |
| [`NormalityChecker.Phase92FieldSpec`](../../../NormalityChecker/Phase92FieldSpec.lean) | `63498aefdce690d6a6c204bc2e674305613db2fa` | `12667f99a804d8ec2fce8d6f7cfd1c163d2caa848a5a41af0514845f6a177576` | 6.11 s | 86 | pass | pass | pass |
| [`NormalityChecker.Phase92FieldTheorem`](../../../NormalityChecker/Phase92FieldTheorem.lean) | `43353ca4a60df7c9ce3d13483d57965793186ada` | `3fad4b8f57a7b91127103ad30340baad9885b91d25c05b587ea5142b86bfae8d` | 20.70 s | 98 | pass | pass | pass |

All **698** declarations passed `Lean.collectAxioms` against `[propext, Classical.choice, Quot.sound]` (zero occurrences of `Lean.ofReduceBool` or `sorryAx`; purely structural functions such as `freshSpare` depend on zero axioms).

---

## Reproduction Commands (Hail)

From an isolated checkout root on Hail with the repository's `.lake` dependencies built (including `Phase90Guard*.olean` and `Phase91Field*.olean`) and the four `NormalityChecker/Phase92Field*.lean` files present, save the Lean audit block below as `../p92-e-audit.lean` with LF line endings and run inside a physical-RAM-capped user scope (`MemoryMax=10G`, `-j2`):

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
rm -f .lake/build/lib/lean/NormalityChecker/Phase92Field*.olean \
      .lake/build/lib/lean/NormalityChecker/Phase92Field*.ilean
lake env lean --version
for m in Bridge Budget Spec Theorem
do
  f=NormalityChecker/Phase92Field$m
  o=.lake/build/lib/lean/$f
  git hash-object --no-filters "$f.lean"
  sha256sum "$f.lean"
  systemd-run --user --scope -p MemoryMax=10G -p MemorySwapMax=0 \
    --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
    lake env lean -j2 -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
done
for m in Bridge Budget Spec Theorem
do
  lake env leanchecker -v NormalityChecker.Phase92Field$m
done
systemd-run --user --scope -p MemoryMax=10G -p MemorySwapMax=0 \
  --setenv=LEAN_NUM_THREADS=2 --setenv=PATH="$PATH" \
  lake env lean -j2 -DwarningAsError=true ../p92-e-audit.lean > ../p92-e-audit.log 2>&1
sha256sum ../p92-e-audit.lean ../p92-e-audit.log
```

The executed Hail verification exited with status `0`, producing:
- `p92-e-audit.lean` SHA-256: `ee0c1fc75711f08e73bb4b0627737bde910791dde27886c5a990084a08afa42b`
- `p92-e-audit.log` SHA-256: `e95f270a661758517a78b53c46d2679f5f05c4755162badd9dd92c8941230838`

### Audit Script (`p92-e-audit.lean`)

```lean
import NormalityChecker.Phase92FieldTheorem
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut total := 0
  for m in [`NormalityChecker.Phase92FieldBridge, `NormalityChecker.Phase92FieldBudget,
            `NormalityChecker.Phase92FieldSpec, `NormalityChecker.Phase92FieldTheorem] do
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

open NormalityChecker Phase92Field Phase91Field Phase90Guard SimpleNormalityKernel Finset Filter Topology
#check @activeVars
#check @freshSpare
#check @lt_freshSpare
#check @freshSpare_not_mem
#check @evalSparseRatR_inactive_invariant
#check @MvRatNonconstant
#check @mvRatNonconstant_iff_not_const_mul
#check @mvCertify
#check @mvCertify_mono
#check @mvCertify_spec
#check @mvCand0
#check @mvCand1
#check @mvGuardDecision
#check @inMvSimplex
#check @mv_guard_step_margin
#check @mvCertify_Prod3
#check @mvCertify_Quot3
#check @decodeSparseExpr
#check @decodeSparseExpr_surjective
#check @spare_lt_width_of_cube
#check @mvEffectiveStartShell
#check @mvEffectiveOnset
#check @mv_denominator_coverage_effective
#check @dirichlet_approx_finite
#check @dirichlet_exponent_at_least_two
#check @IrrationalityExponentTwo
#check @irrationalityExponentTwo_of_exponentAtMostTwo
#check @decodeRowSparse
#check @exists_row_decodeRowSparse
#check @mvFieldScore
#check @multi_slot_cavg_le
#check @mv_tangent_mean
#check @mvPerturbed_algIndep
#check @mvPerturbed_mvRat_normal
#check @not_jointUniform_of_rat_comb
#check @tupleClearedNum
#check @tupleClearedDen
#check @mvPerturbed_mvRat_jointUniform_iff
#check @mvPerturbed_mvRat_words
#check @mvOverride
#check mvFieldLabels
#check mvFieldW
#check mvFieldApproximate
#check @mvFieldStable
#check @mvFieldW_series
#check @mvFieldApproximate_error
#check @mvField_infinite_label
#check @mvFieldW_pos
#check @mv_box0_bounds
#check @mv_box1_bounds
#check @mv_box2_bounds
#check tailQ_pow729_le_weightQ_pow216
#check @mvOverride_congr
#check @mv_forcedCount_le
#check mv_budgetSmall
#check @mv_offer_margin
#check @mvField_algIndep
#check @mvField_mvPoly_normal_iff
#check @mvField_mvRat_normal
#check @mvField_mvRat_normal_of_not_const_mul
#check @mvField_mvRat_jointUniform_iff
#check @mvField_mvRat_words
#check @mvShellBoxes
#check @mvCertifyAtShell
#check @mvSearchCertUpTo
#check @mvSearchCertUpTo_sound
#check @mvSearchCertUpTo_complete
#check @mvField_certified_exponent_effective
#check @mvW0_exponent_effective
#check @mvProd2_exponent_effective
#check @mvQuot2_exponent_effective
#check @mvProd3_exponent_effective
#check @mvQuot3_exponent_effective
#check @mvField_sparse_certify_terminates
#check @mvField_mvRat_exponent
#check @mvField_mvRat_exponent_of_not_const_mul
#check mvField_main_theorem
#check replay_three_var_prod_and_quot_spare3
#check replay_nonconsecutive_injection_1_4_7
#check replay_arity_zero_and_redundant_variable
#check @replay_nontrivial_declined_guards
#check replay_inactive_label_invariance_and_counterexample
#check @replay_joint_character_iff_control

#print axioms mvFieldLabels
#print axioms mvFieldApproximate
#print axioms mvFieldW
#print axioms freshSpare
#print axioms evalSparseRatR_inactive_invariant
#print axioms mvRatNonconstant_iff_not_const_mul
#print axioms mv_guard_step_margin
#print axioms mv_denominator_coverage_effective
#print axioms dirichlet_approx_finite
#print axioms dirichlet_exponent_at_least_two
#print axioms multi_slot_cavg_le
#print axioms not_jointUniform_of_rat_comb
#print axioms mvField_algIndep
#print axioms mvField_mvPoly_normal_iff
#print axioms mvField_mvRat_normal
#print axioms mvField_mvRat_normal_of_not_const_mul
#print axioms mvField_mvRat_jointUniform_iff
#print axioms mvField_mvRat_words
#print axioms mvField_certified_exponent_effective
#print axioms mvW0_exponent_effective
#print axioms mvProd2_exponent_effective
#print axioms mvQuot2_exponent_effective
#print axioms mvProd3_exponent_effective
#print axioms mvQuot3_exponent_effective
#print axioms mvField_sparse_certify_terminates
#print axioms mvField_mvRat_exponent
#print axioms mvField_mvRat_exponent_of_not_const_mul
#print axioms mvField_main_theorem
#print axioms replay_three_var_prod_and_quot_spare3
#print axioms replay_nonconsecutive_injection_1_4_7
#print axioms replay_arity_zero_and_redundant_variable
#print axioms replay_nontrivial_declined_guards
#print axioms replay_inactive_label_invariance_and_counterexample
#print axioms replay_joint_character_iff_control
```

---

## Verbatim Hail `leanchecker -v`, `#check` Types, and `#print axioms` Output

```text
replaying NormalityChecker.Phase92FieldBridge
replaying NormalityChecker.Phase92FieldBudget
replaying NormalityChecker.Phase92FieldSpec
replaying NormalityChecker.Phase92FieldTheorem

Checked 316 declarations in NormalityChecker.Phase92FieldBridge.
Checked 198 declarations in NormalityChecker.Phase92FieldBudget.
Checked 86 declarations in NormalityChecker.Phase92FieldSpec.
Checked 98 declarations in NormalityChecker.Phase92FieldTheorem.
Total declarations checked across all 4 modules: 698.

NormalityChecker.Phase92Field.mvFieldLabels (m : ℕ) : ℕ
NormalityChecker.Phase92Field.mvFieldW (lbl : ℕ) : ℝ
NormalityChecker.Phase92Field.mvFieldApproximate (lbl u : ℕ) : ℚ
@mvField_algIndep : ∀ {d : ℕ} (ι : Fin d → ℕ), Function.Injective ι → AlgebraicIndependent ℚ fun k => mvFieldW (ι k)
@mvField_mvPoly_normal_iff : ∀ {d : ℕ} {ι : Fin d → ℕ},
  Function.Injective ι →
    ∀ (b : ℕ),
      2 ≤ b →
        ∀ (P : MvPolynomial (Fin d) ℚ), NormalIn b ((MvPolynomial.aeval fun k => mvFieldW (ι k)) P) ↔ 0 < P.totalDegree
@mvField_mvRat_normal : ∀ {d : ℕ} {ι : Fin d → ℕ},
  Function.Injective ι →
    ∀ (P Q : MvPolynomial (Fin d) ℚ),
      Q ≠ 0 →
        MvRatNonconstant P Q →
          (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q ≠ 0 ∧
            ∀ (b : ℕ),
              2 ≤ b →
                NormalIn b
                  ((MvPolynomial.aeval fun k => mvFieldW (ι k)) P / (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q)
@mvField_mvRat_normal_of_not_const_mul : ∀ {d : ℕ} {ι : Fin d → ℕ},
  Function.Injective ι →
    ∀ (P Q : MvPolynomial (Fin d) ℚ),
      Q ≠ 0 →
        (∀ (c : ℚ), P ≠ MvPolynomial.C c * Q) →
          (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q ≠ 0 ∧
            ∀ (b : ℕ),
              2 ≤ b →
                NormalIn b
                  ((MvPolynomial.aeval fun k => mvFieldW (ι k)) P / (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q)
@mvField_mvRat_jointUniform_iff : ∀ {d m : ℕ} {ι : Fin d → ℕ},
  Function.Injective ι →
    ∀ (b : ℕ),
      2 ≤ b →
        ∀ (P Q : Fin m → MvPolynomial (Fin d) ℚ),
          (∀ (j : Fin m), Q j ≠ 0) →
            ((JointUniform b fun j =>
                (MvPolynomial.aeval fun k => mvFieldW (ι k)) (P j) /
                  (MvPolynomial.aeval fun k => mvFieldW (ι k)) (Q j)) ↔
              ∀ (t : Fin m → ℤ),
                t ≠ 0 →
                  ∀ (c : ℚ), ∑ j, MvPolynomial.C ↑(t j) * tupleClearedNum P Q j ≠ MvPolynomial.C c * tupleClearedDen Q)
mvField_certified_exponent_effective : ∀ (i rL : ℕ) {p q : SparsePoly},
  decodeSparseExpr i = (p, q) →
    ∀ {axis0 : ℕ} {c0 C0 : ℚ},
      mvCertifyAtShell p q rL = some (axis0, c0, C0) →
        ∀ {ε : ℚ},
          0 < ε →
            ∀ (a : ℤ) {q_den : ℕ},
              mvEffectiveOnset i (freshSpare (activeVars p q)) rL c0 C0 ε ≤ q_den →
                1 / ↑q_den ^ (2 + ↑ε) < |evalSparseRatR p q mvFieldW - ↑a / ↑q_den|
@mvProd3_exponent_effective : ∀ {ε : ℚ},
  0 < ε →
    ∀ (a : ℤ) {q : ℕ},
      mvEffectiveOnset 3 3 1728 mvProd3_c0 mvProd3_C0 ε ≤ q →
        1 / ↑q ^ (2 + ↑ε) < |mvFieldW 0 * mvFieldW 1 * mvFieldW 2 - ↑a / ↑q|
@mvQuot3_exponent_effective : ∀ {ε : ℚ},
  0 < ε →
    ∀ (a : ℤ) {q : ℕ},
      mvEffectiveOnset 4 3 1728 mvQuot3_c0 mvQuot3_C0 ε ≤ q →
        1 / ↑q ^ (2 + ↑ε) < |mvFieldW 0 * mvFieldW 2 / mvFieldW 1 - ↑a / ↑q|
mvField_sparse_certify_terminates : ∀ (p q : SparsePoly),
  evalSparseR q mvFieldW ≠ 0 →
    (∃ lbl_star, evalSparseR (sparseWronskian lbl_star p q) mvFieldW ≠ 0) →
      ∃ rL axL cL CL, mvCertifyAtShell p q rL = some (axL, cL, CL) ∧ (mvSearchCertUpTo p q rL).isSome = true
@dirichlet_exponent_at_least_two : ∀ {y : ℝ},
  Irrational y → ∀ (q0 : ℕ), ∃ a q, q0 ≤ q ∧ 1 ≤ q ∧ |y - ↑a / ↑q| < 1 / ↑q ^ 2
@mvField_mvRat_exponent : ∀ {d : ℕ} {ι : Fin d → ℕ},
  Function.Injective ι →
    ∀ (P Q : MvPolynomial (Fin d) ℚ),
      Q ≠ 0 →
        MvRatNonconstant P Q →
          (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q ≠ 0 ∧
            ExponentAtMostTwo
                ((MvPolynomial.aeval fun k => mvFieldW (ι k)) P / (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q) ∧
              Irrational
                  ((MvPolynomial.aeval fun k => mvFieldW (ι k)) P / (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q) ∧
                IrrationalityExponentTwo
                  ((MvPolynomial.aeval fun k => mvFieldW (ι k)) P / (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q)
NormalityChecker.Phase92Field.mvField_main_theorem :
  (∀ (i : ℕ), {m | m % 2 = 1 ∧ mvFieldLabels m = i}.Infinite ∧ 0 < mvFieldW i) ∧
    (∀ (d : ℕ) (ι : Fin d → ℕ), Function.Injective ι → AlgebraicIndependent ℚ fun k => mvFieldW (ι k)) ∧
      (∀ (d : ℕ) (ι : Fin d → ℕ),
          Function.Injective ι →
            ∀ (P Q : MvPolynomial (Fin d) ℚ),
              Q ≠ 0 →
                (∀ (c : ℚ), P ≠ MvPolynomial.C c * Q) →
                  (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q ≠ 0 ∧
                    (∀ (b : ℕ),
                        2 ≤ b →
                          NormalIn b
                            ((MvPolynomial.aeval fun k => mvFieldW (ι k)) P /
                              (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q)) ∧
                      ExponentAtMostTwo
                          ((MvPolynomial.aeval fun k => mvFieldW (ι k)) P /
                            (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q) ∧
                        Irrational
                            ((MvPolynomial.aeval fun k => mvFieldW (ι k)) P /
                              (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q) ∧
                          IrrationalityExponentTwo
                            ((MvPolynomial.aeval fun k => mvFieldW (ι k)) P /
                              (MvPolynomial.aeval fun k => mvFieldW (ι k)) Q)) ∧
        (∀ (d m : ℕ) (ι : Fin d → ℕ),
            Function.Injective ι →
              ∀ (b : ℕ),
                2 ≤ b →
                  ∀ (P Q : Fin m → MvPolynomial (Fin d) ℚ),
                    (∀ (j : Fin m), Q j ≠ 0) →
                      ((JointUniform b fun j =>
                          (MvPolynomial.aeval fun k => mvFieldW (ι k)) (P j) /
                            (MvPolynomial.aeval fun k => mvFieldW (ι k)) (Q j)) ↔
                        ∀ (t : Fin m → ℤ),
                          t ≠ 0 →
                            ∀ (c : ℚ),
                              ∑ j, MvPolynomial.C ↑(t j) * tupleClearedNum P Q j ≠
                                MvPolynomial.C c * tupleClearedDen Q)) ∧
          (∀ (ε : ℚ),
              0 < ε →
                ∀ (a : ℤ) (q : ℕ),
                  mvEffectiveOnset 3 3 1728 mvProd3_c0 mvProd3_C0 ε ≤ q →
                    1 / ↑q ^ (2 + ↑ε) < |mvFieldW 0 * mvFieldW 1 * mvFieldW 2 - ↑a / ↑q|) ∧
            ∀ (ε : ℚ),
              0 < ε →
                ∀ (a : ℤ) (q : ℕ),
                  mvEffectiveOnset 4 3 1728 mvQuot3_c0 mvQuot3_C0 ε ≤ q →
                    1 / ↑q ^ (2 + ↑ε) < |mvFieldW 0 * mvFieldW 2 / mvFieldW 1 - ↑a / ↑q|

'NormalityChecker.Phase92Field.mvFieldLabels' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvFieldApproximate' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvFieldW' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.freshSpare' does not depend on any axioms
'NormalityChecker.Phase92Field.evalSparseRatR_inactive_invariant' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvRatNonconstant_iff_not_const_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mv_guard_step_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mv_denominator_coverage_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.dirichlet_approx_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.dirichlet_exponent_at_least_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.multi_slot_cavg_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.not_jointUniform_of_rat_comb' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvField_algIndep' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvField_mvPoly_normal_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvField_mvRat_normal' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvField_mvRat_normal_of_not_const_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvField_mvRat_jointUniform_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvField_mvRat_words' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvField_certified_exponent_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvW0_exponent_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvProd2_exponent_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvQuot2_exponent_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvProd3_exponent_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvQuot3_exponent_effective' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvField_sparse_certify_terminates' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvField_mvRat_exponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvField_mvRat_exponent_of_not_const_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.mvField_main_theorem' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.replay_three_var_prod_and_quot_spare3' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.replay_nonconsecutive_injection_1_4_7' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.replay_arity_zero_and_redundant_variable' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.replay_nontrivial_declined_guards' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.replay_inactive_label_invariance_and_counterexample' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase92Field.replay_joint_character_iff_control' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Project-wide unit integration (`docs/data/lean-units.toml`, `lakefile.toml`, `Audit.lean`, declaration index, registry, and full-suite verification) is separate coordinator work. Cross-model or automated verification is not independent human peer review.
