# Replaying the Phase 98 headline theorems

This guide lets a reader compile the proofs, see the exact statements, and check which axioms they use. It covers the upper test, the two-sided laws and the quadratic trace theorem. The mathematical scope is in the [ledger](README.md).

The shortest genuine check is steps 1–3 below. If step 3 exits with status 0, Lean has accepted each listed theorem in the form printed, and each proof depends only on Lean's three standard axioms. Reading the printed statement remains your job: a checker cannot tell whether it says what a paper claims.

## 1. Get a clean checkout

Use a Linux machine with `git` and `elan`; this project uses its build server Hail. Set `REV` to the full commit that contains this file.

```sh
git clone https://github.com/eldernos/MathematicsResearch.git p98-replay
cd p98-replay
git checkout --detach "$REV"
git status --short
lake exe cache get
```

`git status` should print nothing. The last command downloads compiled Mathlib files for the revision fixed in `lake-manifest.json`. The toolchain is fixed in `lean-toolchain` as Lean 4.36.0.

## 2. Build the three headline modules

```sh
lake build --wfail \
  NormalityChecker.Phase98UpperTest \
  NormalityChecker.Phase98HeadlineClosures \
  NormalityChecker.Phase98QuadraticTrace
```

Lake also builds every project module they import. The last line should begin `Build completed successfully`. Any warning is an error here.

## 3. Print the statements and their axioms

```sh
lake env lean -DwarningAsError=true notes/phase98/UpperTest/OwnerReplay.lean
echo "exit status $?"
```

[OwnerReplay.lean](OwnerReplay.lean) imports only modules of this repository and adds no theorem. It does four things.

1. It passes `upperTaperTestHypothesis_rat` to the exact hypothesis that the Phase 95 and Phase 96 laws ask for.
2. It prints eight statements with `#check`.
3. It prints the axioms of the same eight theorems.
4. It compares each axiom list with the expected one. This last part prints nothing when it passes.

The expected exit status is 0. The complete expected output is in §7.

## 4. Replay with the kernel checker

These two runs are independent and can share the machine.

```sh
lake env leanchecker -v NormalityChecker.Phase98UpperTest &
A=$!
lake env leanchecker -v NormalityChecker.Phase98HeadlineClosures &
B=$!
wait "$A" && wait "$B"
echo "exit status $?"
```

Expected: one line `replaying …` for each module, and status 0.

## 5. Audit every declaration

Step 3 looks at eight theorems. This step looks at every declaration of the two new modules, including private and generated ones. The file goes into `.lake`, which Git ignores.

```sh
cat > .lake/p98-a4b-audit.lean <<'LEAN'
import NormalityChecker.Phase98UpperTest
import NormalityChecker.Phase98HeadlineClosures
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for m in [`NormalityChecker.Phase98UpperTest, `NormalityChecker.Phase98HeadlineClosures] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    let mut pub : Array Name := #[]
    let mut used : NameSet := {}
    for n in names do
      unless env.contains n do throwError "Missing declaration {n}"
      if !n.isInternalDetail && !isPrivateName n then pub := pub.push n
      for a in ← collectAxioms n do
        unless allowed.contains a do throwError "Unauthorized axiom {a} in {n}"
        used := used.insert a
    logInfo m!"{m}: {names.size} declarations checked, {pub.size} public, axioms {used.toList}"
    for n in pub.qsort Name.lt do logInfo m!"{n}"
LEAN
lake env lean -DwarningAsError=true .lake/p98-a4b-audit.lean
echo "exit status $?"
```

Expected status 0 and this output:

```text
NormalityChecker.Phase98UpperTest: 10 declarations checked, 8 public, axioms [Quot.sound, Classical.choice, propext]
NormalityChecker.Phase98Upper.bernoulliRateI_eq_zero_of_one_le
NormalityChecker.Phase98Upper.fourierCoeff_volume_Ico_eq_zero
NormalityChecker.Phase98Upper.isProbabilityMeasure_volume_Ico
NormalityChecker.Phase98Upper.not_upperTaperTestHypothesis_of_one_le
NormalityChecker.Phase98Upper.rate_inequalities_alone_insufficient
NormalityChecker.Phase98Upper.retainedUpperPoly_eq_bernoulliTailEval
NormalityChecker.Phase98Upper.upperTaperTestHypothesis_of_lt
NormalityChecker.Phase98Upper.upperTaperTestHypothesis_rat
NormalityChecker.Phase98HeadlineClosures: 30 declarations checked, 20 public, axioms [Quot.sound,
 Classical.choice,
 propext]
NormalityChecker.Phase98Headlines.ae_lebesgue_descCost_twoSided_law
NormalityChecker.Phase98Headlines.ae_lebesgue_naturalOrder_twoSided_law
NormalityChecker.Phase98Headlines.ae_lebesgue_orderFree_twoSided_law
NormalityChecker.Phase98Headlines.ae_lebesgue_referenceLiteralMachine_starCost_law
NormalityChecker.Phase98Headlines.ae_polyDecay_twoSided_laws
NormalityChecker.Phase98Headlines.ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond
NormalityChecker.Phase98Headlines.ae_subexponential_orderFree_twoSided_trialIndex_law_uncond
NormalityChecker.Phase98Headlines.ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond
NormalityChecker.Phase98Headlines.baseRange_eq_trialIndex_naturalBaseList
NormalityChecker.Phase98Headlines.base_one_list_fails
NormalityChecker.Phase98Headlines.constant_list_fails
NormalityChecker.Phase98Headlines.constant_list_law_false
NormalityChecker.Phase98Headlines.four_baseRanges_eq_naturalOrder_trialIndices
NormalityChecker.Phase98Headlines.half_le_starDiscrepancy_base_one
NormalityChecker.Phase98Headlines.lebesgue_unitInterval_fourier_zero
NormalityChecker.Phase98Headlines.naturalOrder_endpoints
NormalityChecker.Phase98Headlines.persistentBaseRange_eq_persistentTrialIndex_naturalBaseList
NormalityChecker.Phase98Headlines.subexponential_fourier_of_eventual_poly_decay
NormalityChecker.Phase98Headlines.subexponential_fourier_of_poly_decay
NormalityChecker.Phase98Headlines.tolerance_one_fails
```

## 6. What the statements say

Write *I*(*ε*) for `bernoulliRateI ε`, the infimum of the Bernoulli divergence *D*(*p* + *ε* ‖ *p*) over 0 < *p* < 1 − *ε*. The arrow `scaledLogRange R → I(ε)` means that (log *R*(*N*))/*N* tends to *I*(*ε*), with log ∞ = ∞.

| Theorem | In words |
|---|---|
| `upperTaperTestHypothesis_of_lt` | If 0 < *ε* < 1 and *I*(*ε*) < *λ*′ < *λ*, the test assumed in Phase 95 exists. |
| `not_upperTaperTestHypothesis_of_one_le` | If *ε* ≥ 1 and *λ*′ < 2*λ*, that test does not exist. |
| `ae_subexponential_orderFree_twoSided_trialIndex_law_uncond` | Fix a probability measure whose Fourier coefficients eventually beat exp(−*A*√(log \|*h*\|)) for every *A* > 0. Fix a list of distinct bases, each at least 2. Almost every *x* is absolutely normal, and for all *ε* in (0, 1) the index of the first failing base in the list grows at rate *I*(*ε*), for all four discrepancy tests. |
| `ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond` | The same for the largest *B* such that all bases from 2 to *B* pass. |
| `ae_lebesgue_naturalOrder_twoSided_law` | The same for almost every *x* in [0, 1), with no hypotheses. |
| `ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond` | For an abstract machine with a literal-copy code, the shortest program naming a failing base has length about *N* *I*(*ε*)/ln 2. With a clock, the clock must eventually allow the literal copy of the first failing base. |
| `quadratic_irrational_discrepancy` | Let *x* be an irrational root of *Ax*² + *Bx* + *C* with integer coefficients and *A* ≥ 1. For every *ε* < 1/2 and every large *N*, some base *A*·*T_k* gives *x* star and extreme discrepancy above *ε*. The base changes with *N*. |
| `sqrt_two_eventually` | The same for √2, with traces starting 2, 6, 34. This is the unconditional √2 statement of the module; it contains no declaration called `sqrt_two_discrepancy_uncond`. |

Each check has a limited meaning.

| Check | What it establishes | What it does not |
|---|---|---|
| `lake build --wfail` | Lean elaborates the modules and all their project imports without a warning | That a statement matches a printed claim |
| `#check` | The statement exactly as Lean holds it | The meaning of the definitions it names |
| `#print axioms` with its guard | The axioms behind eight complete proofs | Anything about other theorems |
| `leanchecker` | The kernel accepts the compiled declarations of the two modules again | A second kernel, or a fresh replay of Mathlib |
| Declaration audit | No declaration of the two modules uses another axiom | Coverage of the rest of the repository, which `Audit.lean` handles |

None of these checks is independent human peer review.

## 7. Expected output of step 3

The run on Hail printed the following. The SHA-256 of the whole output is `372e32d851152951f6d9e7d5da6fc51be86bde5bca11e6281c56646319d93524`.

Statements:

```text
@NormalityChecker.Phase98Upper.upperTaperTestHypothesis_of_lt : ∀ {ε lam lam' : ℝ},
  0 < ε →
    ε < 1 →
      NormalityChecker.Phase94Fourier.bernoulliRateI ε < lam' →
        lam' < lam → NormalityChecker.Phase95Order.UpperTaperTestHypothesis ε lam lam'
@NormalityChecker.Phase98Upper.not_upperTaperTestHypothesis_of_one_le : ∀ {ε lam lam' : ℝ},
  1 ≤ ε → lam' < 2 * lam → ¬NormalityChecker.Phase95Order.UpperTaperTestHypothesis ε lam lam'
NormalityChecker.Phase98Headlines.ae_subexponential_orderFree_twoSided_trialIndex_law_uncond : ∀
  (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ],
  (∀ (A : ℝ),
      0 < A →
        ∃ H_A,
          1 ≤ H_A ∧
            ∀ (h : ℤ),
              H_A ≤ |↑h| → ‖NormalityChecker.Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * √(Real.log |↑h|))) →
    ∀ (L : ℕ → ℕ),
      (∀ (i j : ℕ), 1 ≤ i → 1 ≤ j → L i = L j → i = j) →
        (∀ (j : ℕ), 1 ≤ j → 2 ≤ L j) →
          ∃ Ω,
            MeasurableSet Ω ∧
              μ Ω = 1 ∧
                ∀ x ∈ Ω,
                  NormalityChecker.Phase93Range.AbsoluteNormal x ∧
                    ∀ ε ∈ Set.Ioo 0 1,
                      Filter.Tendsto
                          (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                            NormalityChecker.Phase95Order.persistentExtremeTrialIndex L x N ε)
                          Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε)) ∧
                        Filter.Tendsto
                            (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                              NormalityChecker.Phase95Order.extremeTrialIndex L x N ε)
                            Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε)) ∧
                          Filter.Tendsto
                              (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                                NormalityChecker.Phase95Order.persistentStarTrialIndex L x N ε)
                              Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε)) ∧
                            Filter.Tendsto
                              (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                                NormalityChecker.Phase95Order.starTrialIndex L x N ε)
                              Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε))
NormalityChecker.Phase98Headlines.ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond : ∀
  (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ],
  (∀ (A : ℝ),
      0 < A →
        ∃ H_A,
          1 ≤ H_A ∧
            ∀ (h : ℤ),
              H_A ≤ |↑h| → ‖NormalityChecker.Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * √(Real.log |↑h|))) →
    ∃ Ω,
      MeasurableSet Ω ∧
        μ Ω = 1 ∧
          ∀ x ∈ Ω,
            NormalityChecker.Phase93Range.AbsoluteNormal x ∧
              ∀ ε ∈ Set.Ioo 0 1,
                Filter.Tendsto
                    (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                      NormalityChecker.Phase93Range.persistentExtremeBaseRange x N ε)
                    Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε)) ∧
                  Filter.Tendsto
                      (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                        NormalityChecker.Phase93Range.extremeBaseRange x N ε)
                      Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε)) ∧
                    Filter.Tendsto
                        (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                          NormalityChecker.Phase93Range.persistentStarBaseRange x N ε)
                        Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε)) ∧
                      Filter.Tendsto
                        (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                          NormalityChecker.Phase93Range.starBaseRange x N ε)
                        Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε))
NormalityChecker.Phase98Headlines.ae_lebesgue_naturalOrder_twoSided_law : ∃ Ω,
  MeasurableSet Ω ∧
    (MeasureTheory.volume.restrict (Set.Ico 0 1)) Ω = 1 ∧
      ∀ x ∈ Ω,
        NormalityChecker.Phase93Range.AbsoluteNormal x ∧
          ∀ ε ∈ Set.Ioo 0 1,
            Filter.Tendsto
                (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                  NormalityChecker.Phase93Range.persistentExtremeBaseRange x N ε)
                Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε)) ∧
              Filter.Tendsto
                  (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                    NormalityChecker.Phase93Range.extremeBaseRange x N ε)
                  Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε)) ∧
                Filter.Tendsto
                    (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                      NormalityChecker.Phase93Range.persistentStarBaseRange x N ε)
                    Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε)) ∧
                  Filter.Tendsto
                    (NormalityChecker.Phase94Fourier.scaledLogRange fun N =>
                      NormalityChecker.Phase93Range.starBaseRange x N ε)
                    Filter.atTop (nhds ↑(NormalityChecker.Phase94Fourier.bernoulliRateI ε))
NormalityChecker.Phase98Headlines.ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond : ∀
  (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ],
  (∀ (A : ℝ),
      0 < A →
        ∃ H_A,
          1 ≤ H_A ∧
            ∀ (h : ℤ),
              H_A ≤ |↑h| → ‖NormalityChecker.Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * √(Real.log |↑h|))) →
    ∀ {U : NormalityChecker.Phase96Cost.DescriptionMachine} (lit : NormalityChecker.Phase96Cost.LiteralBranch U),
      ∃ Ω,
        MeasurableSet Ω ∧
          μ Ω = 1 ∧
            ∀ x ∈ Ω,
              NormalityChecker.Phase93Range.AbsoluteNormal x ∧
                ∀ ε ∈ Set.Ioo 0 1,
                  Filter.Tendsto
                      (NormalityChecker.Phase96Cost.scaledDescCost fun N =>
                        NormalityChecker.Phase96Cost.plainPersistentExtremeCost U x N ε)
                      Filter.atTop (nhds ↑(NormalityChecker.Phase96Cost.binaryRateA ε)) ∧
                    Filter.Tendsto
                        (NormalityChecker.Phase96Cost.scaledDescCost fun N =>
                          NormalityChecker.Phase96Cost.plainExtremeCost U x N ε)
                        Filter.atTop (nhds ↑(NormalityChecker.Phase96Cost.binaryRateA ε)) ∧
                      Filter.Tendsto
                          (NormalityChecker.Phase96Cost.scaledDescCost fun N =>
                            NormalityChecker.Phase96Cost.plainPersistentStarCost U x N ε)
                          Filter.atTop (nhds ↑(NormalityChecker.Phase96Cost.binaryRateA ε)) ∧
                        Filter.Tendsto
                            (NormalityChecker.Phase96Cost.scaledDescCost fun N =>
                              NormalityChecker.Phase96Cost.plainStarCost U x N ε)
                            Filter.atTop (nhds ↑(NormalityChecker.Phase96Cost.binaryRateA ε)) ∧
                          ∀ (t : ℕ → ℕ),
                            (∀ᶠ (N : ℕ) in Filter.atTop,
                                ∀ (F : ℕ),
                                  NormalityChecker.Phase93Range.firstBadBase
                                        (fun M b => NormalityChecker.Phase93Range.starDiscrepancy b x M) N ε =
                                      ↑F →
                                    lit.stepBound N F ≤ t N) →
                              Filter.Tendsto
                                  (NormalityChecker.Phase96Cost.scaledDescCost fun N =>
                                    NormalityChecker.Phase96Cost.timedPersistentExtremeCost U t x N ε)
                                  Filter.atTop (nhds ↑(NormalityChecker.Phase96Cost.binaryRateA ε)) ∧
                                Filter.Tendsto
                                    (NormalityChecker.Phase96Cost.scaledDescCost fun N =>
                                      NormalityChecker.Phase96Cost.timedExtremeCost U t x N ε)
                                    Filter.atTop (nhds ↑(NormalityChecker.Phase96Cost.binaryRateA ε)) ∧
                                  Filter.Tendsto
                                      (NormalityChecker.Phase96Cost.scaledDescCost fun N =>
                                        NormalityChecker.Phase96Cost.timedPersistentStarCost U t x N ε)
                                      Filter.atTop (nhds ↑(NormalityChecker.Phase96Cost.binaryRateA ε)) ∧
                                    Filter.Tendsto
                                      (NormalityChecker.Phase96Cost.scaledDescCost fun N =>
                                        NormalityChecker.Phase96Cost.timedStarCost U t x N ε)
                                      Filter.atTop (nhds ↑(NormalityChecker.Phase96Cost.binaryRateA ε))
@NormalityChecker.Phase98Quadratic.quadratic_irrational_discrepancy : ∀ {x : ℝ} {A : ℕ} {B C : ℤ},
  1 ≤ A →
    Irrational x →
      ↑A * x ^ 2 + ↑B * x + ↑C = 0 →
        ∃ t₁,
          3 ≤ t₁ ∧
            ∀ (ε : ℝ),
              0 < ε →
                ε < 1 / 2 →
                  ∃ N₀,
                    ∀ N ≥ N₀,
                      ∃ k,
                        1 ≤ k ∧
                          2 ≤ A * (NormalityChecker.Phase98Quadratic.traceSeq t₁ k).toNat ∧
                            ε <
                                NormalityChecker.Phase93Range.starDiscrepancy
                                  (A * (NormalityChecker.Phase98Quadratic.traceSeq t₁ k).toNat) x N ∧
                              ε <
                                NormalityChecker.radixDiscrepancy
                                  (A * (NormalityChecker.Phase98Quadratic.traceSeq t₁ k).toNat) x N
@NormalityChecker.Phase98Quadratic.sqrt_two_eventually : ∀ {ε : ℝ},
  0 < ε →
    ε < 1 / 2 →
      ∃ N₀,
        ∀ N ≥ N₀,
          ∃ k,
            1 ≤ k ∧
              2 ≤ (NormalityChecker.Phase98Quadratic.traceSeq 6 k).toNat ∧
                ε <
                    NormalityChecker.Phase93Range.starDiscrepancy (NormalityChecker.Phase98Quadratic.traceSeq 6 k).toNat
                      (√2) N ∧
                  ε < NormalityChecker.radixDiscrepancy (NormalityChecker.Phase98Quadratic.traceSeq 6 k).toNat (√2) N
```

Axioms:

```text
'NormalityChecker.Phase98Upper.upperTaperTestHypothesis_of_lt' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase98Upper.not_upperTaperTestHypothesis_of_one_le' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase98Headlines.ae_subexponential_orderFree_twoSided_trialIndex_law_uncond' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase98Headlines.ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase98Headlines.ae_lebesgue_naturalOrder_twoSided_law' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase98Headlines.ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase98Quadratic.quadratic_irrational_discrepancy' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase98Quadratic.sqrt_two_eventually' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 8. How failures appear

Five small files were compiled in a separate temporary directory on Hail, outside the repository. The directory was deleted afterwards. No file with an added axiom was committed.

| Test file | Change | Exit status | Message |
|---|---|---|---|
| `missing.lean` | Asks for `upperTaperTestHypothesis_of_lt_renamed` | 1 | ``Unknown constant `NormalityChecker.Phase98Upper.upperTaperTestHypothesis_of_lt_renamed` `` |
| `weakened.lean` | Omits the premise *ε* < 1 | 1 | `Application type mismatch`, with expected type `ε < 1` |
| `bogus_print.lean` | Proves the structure from an added false axiom and only prints the axioms | **0** | `'stub' depends on axioms: [bogus, propext, Classical.choice, Quot.sound]` |
| `bogus_guard.lean` | The same file with the comparison used in `OwnerReplay.lean` | 1 | ``Docstring on `#guard_msgs` does not match generated message`` |
| `bogus_audit.lean` | The same file with the test used in step 5 | 1 | `Unauthorized axiom bogus in stub` |

The third row matters. `#print axioms` reveals an extra axiom but does not fail, so a script that looks only at the exit status would miss it. The guards and the audit do fail.

To repeat the missing-name test in a clean checkout:

```sh
printf '%s\n' 'import NormalityChecker.Phase98UpperTest' \
  '#print axioms NormalityChecker.Phase98Upper.upperTaperTestHypothesis_of_lt_renamed' \
  > .lake/missing.lean
lake env lean .lake/missing.lean
echo "exit status $?"
```

Expected status 1.

## 9. Receipt

- **Base:** `131edca0378e0bb0dec8c891feed8376292803e9`.
- **Machine and toolchain:** Hail, Linux 7.0.0-56-generic, `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- **Isolation:** a fresh checkout of the base with the files below added. All project modules were compiled there. The compiled Mathlib packages were copied from an earlier checkout with the same manifest, so `lake exe cache get` was not exercised in this run.

| File | Git blob | SHA-256 |
|---|---|---|
| [Phase98UpperTest.lean](../../../NormalityChecker/Phase98UpperTest.lean) | `a95556903a98eee179ccda1a17dd7a8980f18646` | `68343cd8f7c04cc4f34d6865e87032653013fc365f8f619b18d40c1ff2fc53ee` |
| [Phase98HeadlineClosures.lean](../../../NormalityChecker/Phase98HeadlineClosures.lean) | `9f41d8ac2b7537b471a2f5a0e3406356f383b7ed` | `ae4d326bcf573eb65b3a4efe680782e415b15edbab1c552ac648a6e663a495ae` |
| [OwnerReplay.lean](OwnerReplay.lean) | `35d02e04e44902c5d4eca8e1951d97e6e3024b69` | `9d401b11f05c2bfd96bcf261f96f9f3aa1cc9f37a2139588173226da335d0524` |

| Check | Status |
|---|---|
| `lake build --wfail` of the two new modules | 0 |
| `lean -DwarningAsError=true` on each new module | 0, no output |
| `leanchecker -v` on each new module, run separately | 0 |
| Audit of 10 + 30 = 40 declarations, 28 public | 0, only the three standard axioms |
| `OwnerReplay.lean` | 0 |

The repository's full verification suite was not part of this run.
