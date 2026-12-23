# Hail replay of the joint powers proof

**Kernel-verified.** The five modules below were compiled and replayed on Hail from a detached full-history checkout of dispatch `44e76ecf6e7057de095171fda54229e70e298da3`, tree `045d59237d26884a4271377d211244062034fa08`, with the indicated source files added. Lean 4.36.0, Linux x86-64, compiler commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The dependencies came from a private `cp -a --reflink=auto` copy of the Phase 88 lock checkout's built `.lake`. The dispatch agrees with `dee9ec83ea` on NormalityChecker, the Lake manifest and lean-toolchain. An interrupted scratch copy was replaced by a fresh copy before testing. Earlier development outputs for the five modules were moved aside before the final sequential compilation.

| Module suffix | Git blob | Declarations checked | Fatal-warning compile | Kernel replay |
| --- | --- | ---: | --- | --- |
| Bin | `1d937c318cee6cf5c13148867ba63eca68062544` | 60 | pass | pass |
| Residual | `e7aab621239a69e37a39587d475df3edeb569946` | 40 | pass | pass |
| Normal | `d2b540e855eb635740cf057c6d0dddc6c1aee41a` | 24 | pass | pass |
| Words | `568c4f5045460b239ab22f608c427ce7262a72c6` | 11 | pass | pass |
| Polynomial | `e2119553616b4777c94fa8fefb48c728ce386c18` | 15 | pass | pass |

All 150 declarations, including private and generated names, passed the axiom check below. Each of the four explicit `#print axioms` commands returned only `[propext, Classical.choice, Quot.sound]`. There were no warnings in the final compiles or audit. All five verbose kernel replays exited successfully. Project-wide integration, registry, build units, indexes and full-suite verification are separate coordinator work.

## Reproduction

From the checkout root on Hail with the pinned dependencies built, save the Lean block below as `../audit.lean` with LF endings. Use a dedicated scratch checkout.

```bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=4
lake env lean --version
for m in Bin Residual Normal Words Polynomial
do
  f=NormalityChecker/Phase89Joint$m
  o=.lake/build/lib/lean/$f
  git hash-object --no-filters "$f.lean"
  lake env lean -DwarningAsError=true -o "$o.olean" -i "$o.ilean" "$f.lean"
done
for m in Bin Residual Normal Words Polynomial
do
  lake env leanchecker -v NormalityChecker.Phase89Joint$m
done
LEAN_NUM_THREADS=3 lake env lean -DwarningAsError=true ../audit.lean 2>&1 | tee ../audit.log
sha256sum ../audit.lean ../audit.log
```

The audit file and output had SHA-256 hashes `8896032b609872dce09e0684386c05fba20cfa00a24dda3e75998aa4bc3ccca6` and `bc8f94bd6da50337de47b113e775494a879c332dd599ba63b11e8d3d6b41ee35` respectively.

The exact partial sum through slot 3 is 2/3 + 2/81 = 56/81. An initial `decide` on the entire rational sum did not reduce. The final control checks the labels by reduction and then expands the sum and normalizes the arithmetic. These finite checks only test the convention and the implementation. The signed mixed mode, word limit, diagonal failure and zero character are checked as theorems.

```lean
import NormalityChecker.Phase89JointPolynomial
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for m in [`NormalityChecker.Phase89JointBin, `NormalityChecker.Phase89JointResidual,
            `NormalityChecker.Phase89JointNormal, `NormalityChecker.Phase89JointWords,
            `NormalityChecker.Phase89JointPolynomial] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    for n in names do
      unless env.contains n do throwError "Missing declaration {n}"
      let axs ← collectAxioms n
      if axs.any (fun a => !allowed.contains a) then
        throwError "Unexpected dependency for {n}: {axs}"
    logInfo m!"Checked {names.size} declarations in {m}."

open NormalityChecker Phase89Joint SimpleNormalityKernel Finset Filter Topology
#check jointLabels
#check jointStable
#check X_series
#check approximate_error
#check @slope_ne
#check @powers_fourier
#check @powers_normal
#check powers_uniform
#check @powers_box
#check @powers_words
#check @powers_inside
#check fourth_uniform
#check @fourth_words
#check polynomial_normal_iff
#check X_transcendental
#check @polynomial_uniform
#check @polynomial_words
#print axioms powers_fourier
#print axioms powers_words
#print axioms polynomial_words
#print axioms X_transcendental

example : X = Phase85Deterministic.value jointLabels (Phase85Patterns.singleLabel 0) := rfl
example : approximate 3 = 56/81 ∧ approximate 3 ≠ 2/3 := by
  have h1 : jointLabels 1 = 0 := by decide
  have h3 : jointLabels 3 = 0 := by decide
  norm_num [approximate, Phase87Square.partialQ, sum_range_succ, Phase85Patterns.singleLabel, h1, h3]
example (b : ℕ) (hb : 2 ≤ b) :
    NormalIn b (X + -2 * X^2 + -1 * X^4) := by
  have h := powers_normal b hb ![1,-2,0,-1] (by decide)
  simpa [Fin.sum_univ_succ, add_assoc] using h

example : Tendsto (fun N : ℕ => (((range N).filter (fun n =>
    wordAt 2 1 X n = 1 ∧ wordAt 2 0 (X^2) n = 0 ∧
    wordAt 2 2 (X^3) n = 2 ∧ wordAt 2 3 (X^4) n = 3)).card : ℝ) / N)
    atTop (𝓝 (1/64)) := by
  have h := fourth_words 2 le_rfl (k := 1) (l := 0) (m := 2) (p := 3)
    (u := 1) (v := 0) (w := 2) (y := 3) (by decide) (by decide) (by decide) (by decide)
  norm_num at h ⊢
  exact h

example (b : ℕ) (hb : 2 ≤ b) : NormalIn b X ∧ ¬ Phase88Boxes.PairNormalIn b X X :=
  diagonal_control b hb
example (b : ℕ) : Tendsto (mean (full b (0 : Fin 4 → ℤ))) atTop (𝓝 1) := zero_mode b
```

The full [proof outline and statement guide](README.md) distinguishes the same-stream derivative induction from the generic criterion and the polynomial extension.
