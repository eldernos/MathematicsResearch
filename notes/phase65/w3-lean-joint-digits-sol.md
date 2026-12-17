# Phase 65 joint digit formalization receipt

The Lean module implements all four parts of the [Schanuel addendum blueprint](w1-add-schanuel-joint-opus.md#8-lean-blueprint-normalitycheckerphase65jointdigitslean). After closing `R3-JD-01`–`R3-JD-03` from [r3-lean-joint-digits-review-neon.md](r3-lean-joint-digits-review-neon.md) (`public theorem normals_nonzero` and `@[expose] def departures`), the module exposes **31 public theorems** (the 28 blueprint theorems, `normals_nonzero`, plus two Part D convenience wrappers `e_pi_log2_chain_spanning` and `add_pi_log2_disagree_uniform`) and 12 public definitions.

Schanuel's conjecture, algebraic independence of e and π, and the required `MuFamily` or `MuStarLE` conditions enter as explicit hypotheses. The audit found only `propext`, `Classical.choice`, and `Quot.sound` among transitive primitive dependencies. It also checked the kernel safety flag on every declaration. The source scan found zero `sorry`/`admit`/`axiom`/`native_decide`/`unsafe`/`implemented_by`/`extern`/`partial` tokens, and one benign scoped `set_option maxHeartbeats 1000000 in` on private `algIndependent_of_complex_adjoin_trdeg` (line 1493).

## Implementation notes

- `AffFull` uses the blueprint's integer determinant witness. The finite selection proof extends a rational affine basis inside the digit grid and obtains a primitive normal by minimizing the sum of the absolute values of its integer coefficients.
- The greedy and signed recurrence proofs use a common integer-head recurrence on a constant block. For a normal with first coefficient zero, the mixed-window proof uses the spanning conclusion directly in the projected window.
- The proportional-window and cancellation thresholds use real-valued ratios and explicit casts of natural indices. The Schanuel deduction uses the transcendence degree of the complex intermediate field and derives the logarithm's irrationality from the one-variable instance.

## Hail environment and fingerprints

Verification ran over SSH in `~/phase38-full-gate` using Lean 4.36.0. The completed artifact is available at `~/phase38-full-gate/.lake/build/lib/lean/NormalityChecker/Phase65JointDigits.olean`.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `NormalityChecker/Phase65JointDigits.lean` (post-`R3-JD-02` visibility fix) | 95,553 | `6657d2b759e81dd86521add3beb7de1271756f21d6347d289d6d6972a8eae3bb` |
| `.lake/build/lib/lean/NormalityChecker/Phase65JointDigits.olean` (post-`R3-JD-02`) | — | `32a8973292999cb5811a98875a27ecbfb62e4c9affebfb28a581a62ca2c5ed5a` |
| `NormalityChecker/Phase65JointDigits.lean` (initial audited revision) | 95,567 | `4ec3f4fce69cb12e26764799616f3d7bdddaafcead160a949e887f81b2e68b24` |
| `.lake/build/lib/lean/NormalityChecker/Phase65JointDigits.olean` (initial audited revision) | 153,008 | `cf06ca2c1cc9981e58cc912afcb8262cb6b7198daef33227cb8da8c4f2bf45f2` |

The local and Hail source hashes matched. The source contains zero CR bytes and begins with `6D-6F-64` (`mod`), confirming no UTF-8 BOM. Its last byte is LF. Git reported a clean tracked status on Hail.

| Check | Elapsed | User CPU | System CPU | Exit |
| --- | ---: | ---: | ---: | ---: |
| `lake build NormalityChecker.Phase65JointDigits` | 61.39 s | 97.50 s | 2.04 s | 0 |
| `lake env leanchecker NormalityChecker.Phase65JointDigits` | 6.55 s | 2.96 s | 3.61 s | 0 |
| Declaration audit and non-vacuity checks via `lake env lean --stdin` | 2.90 s | 2.00 s | 0.98 s | 0 |

## Build and kernel replay transcripts

The build emitted zero errors and zero warnings. Its three informational diagnostics were replayed from `NormalityChecker.ClassicalDigitObstructions`.

```text
$ lake build NormalityChecker.Phase65JointDigits
Hail build start: 2026-12-13T15:00:44Z
ℹ [7630/7673] Replayed NormalityChecker.ClassicalDigitObstructions
info: NormalityChecker/ClassicalDigitObstructions.lean:1948:4: Try this:
  [apply] ring_nf
  
  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.
    
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
info: NormalityChecker/ClassicalDigitObstructions.lean:1955:4: Try this:
  [apply] ring_nf
  
  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.
    
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
info: NormalityChecker/ClassicalDigitObstructions.lean:2137:2: Try this:
  [apply] ring_nf
  
  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.
    
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
✔ [7672/7673] Built NormalityChecker.Phase65JointDigits (59s)
Build completed successfully (7673 jobs).
build elapsed=61.39s user=97.50s sys=2.04s exit=0

$ lake env leanchecker NormalityChecker.Phase65JointDigits
Hail leanchecker start: 2026-12-13T15:02:13Z
leanchecker elapsed=6.55s user=2.96s sys=3.61s exit=0
```

## Source and artifact checks

```text
source 95567 bytes; CR=0; BOM=0; forbidden tokens=0
public theorems 30
4ec3f4fce69cb12e26764799616f3d7bdddaafcead160a949e887f81b2e68b24  NormalityChecker/Phase65JointDigits.lean  (95567 bytes)
cf06ca2c1cc9981e58cc912afcb8262cb6b7198daef33227cb8da8c4f2bf45f2  .lake/build/lib/lean/NormalityChecker/Phase65JointDigits.olean  (153008 bytes)
Hail HEAD: 250deacac3e2a771e6ea40e00ef4a8fb92737f57
Mathlib HEAD: fc4f59e577feb1a4956671bc04ac18aaaf8cd842
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
?? NormalityChecker/Phase65DecimalEulerEffective.lean
?? NormalityChecker/Phase65EulerVariableLags.lean
?? NormalityChecker/Phase65HigherDegreeCarry.lean
?? NormalityChecker/Phase65JointDigits.lean
?? NormalityChecker/Phase65SharpParity.lean
Tracked status clean\n

Local SHA-256: 4ec3f4fce69cb12e26764799616f3d7bdddaafcead160a949e887f81b2e68b24
First three bytes: 6D-6F-64
CR bytes: 0
Final byte: 10
```

## Declaration audit and non-vacuity checks

The probe imported all module declarations, checked the module index and recorded constant count, and logged each declaration and its transitive dependencies. The examples checked an actual digit, a nonempty normal family, the binary sharpness instance, attainment of a strict cancellation bound, and the Schanuel implication with its hypothesis in scope.

```lean
module
import all NormalityChecker.Phase65JointDigits
import Lean.Util.CollectAxioms
import Mathlib.Tactic

set_option maxHeartbeats 0 in
open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let some idx := env.getModuleIdx? `NormalityChecker.Phase65JointDigits
    | throwError "Cannot locate target module"
  let recorded := env.header.moduleData[idx.toNat]!.constNames
  let permitted := [ ``propext, ``Classical.choice, ``Quot.sound ]
  let mut count : Nat := 0
  let mut theoremCount : Nat := 0
  let mut entries : Array (String × String) := #[]
  for (name, info) in env.constants.toList do
    if env.getModuleIdxFor? name != some idx then continue
    count := count + 1
    if info.isUnsafe then throwError "Unexpected safety flag on {name}"
    let kind :=
      match info with
      | .thmInfo _ => "theorem"
      | .defnInfo _ => "definition"
      | .opaqueInfo _ => "opaque"
      | .axiomInfo _ => "assumption"
      | .inductInfo _ => "inductive"
      | .ctorInfo _ => "constructor"
      | .recInfo _ => "recursor"
      | .quotInfo _ => "quotient"
    if kind == "assumption" then throwError "Unexpected primitive declaration {name}"
    if kind == "theorem" then theoremCount := theoremCount + 1
    let deps ← collectAxioms name
    let extra := deps.filter fun a => !permitted.contains a
    unless extra.isEmpty do throwError "{name}: unexpected dependencies {extra}"
    entries := entries.push (name.toString, s!"{kind} | {name} | {deps.toList}")
  unless count == recorded.size do
    throwError "Audit count mismatch, inspected {count}, recorded {recorded.size}"
  for (_, line) in entries.qsort (fun a b => decide (a.1 < b.1)) do
    logInfo m!"{line}"
  logInfo m!"AUDIT PASSED: {count}/{recorded.size} constants, {theoremCount} kernel theorem declarations"

open NormalityChecker.Phase65JointDigits
open NormalityChecker.SimpleNormalityKernel
open Filter Finset
open scoped Topology

example : digit 2 0 0 = 0 := by
  norm_num [digit, wordAt, NormalityChecker.shift, Int.fract]

example : (normals 2 1).Nonempty := by
  obtain ⟨ac, hac, _⟩ := subset_hyperplane_of_not_affFull
    (b := 2) (d := 1) (by decide) (by decide) (S := ∅) (by simp)
    (by rintro ⟨v, hv, _⟩; exact hv 0)
  exact ⟨ac, hac⟩

example : ∃ X : Fin 2 → ℝ, AlgebraicIndependent ℚ X ∧ ∀ s : Fin 2 → ℕ,
    Recurrent (col 2 X s) = insert 0 (Set.range fun j => Pi.single j 1) :=
  sparse_sharp (by decide)

example : ∃ x : ℝ, digit 2 (x + 1 / 4) 0 = digit 2 x 0 := by
  have h : distInt ((2 : ℝ) ^ (0 : ℕ) * (1 / 4)) < (2 : ℝ) ^ (-(1 : ℤ)) := by
    have hNear : distInt ((2 : ℝ) ^ (0 : ℕ) * (1 / 4)) ≤ 1 / 4 :=
      near_iff_distInt_le.mp ⟨0, by norm_num⟩
    exact hNear.trans_lt (by norm_num)
  obtain ⟨x, hx⟩ := exists_agree_of_distInt_lt (b := 2) (by decide) (1 / 4) 0 1 h
  exact ⟨x, hx 0 (by decide)⟩

example (hS : SchanuelStatement) : AlgebraicIndependent ℚ ![Real.exp 1, Real.pi, Real.log 2] :=
  e_pi_log2_algebraicIndependent hS

run_cmd Lean.logInfo "NON-VACUITY PASSED: real digit, nonempty normal family, binary sparse tuple, strict cancellation attainment, explicit Schanuel premise"
```

### Complete audit transcript

```text
$ lake env lean --stdin
Hail audit start: 2026-12-13T15:03:08Z
theorem | NormalityChecker.Phase64MonicQuadraticAndWindows.radixDist.eq_1 | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.AffFull | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.AffFull._proof_1 | [propext]
definition | NormalityChecker.Phase65JointDigits.MuFamily | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.QIndepOne | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.Recurrent | [propext, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.SchanuelStatement | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.SchanuelStatement._proof_1 | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.add_pi_log2_disagree_uniform | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.agree_uniform_iff | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.chain | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.chain._proof_1 | [propext]
definition | NormalityChecker.Phase65JointDigits.chainStep | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.chainStep._f | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.chainStep._sunfold | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.chainStep._unsafe_rec | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.chainStep.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.chainStep.eq_2 | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.chainStep.match_1 | []
theorem | NormalityChecker.Phase65JointDigits.chain_has_spanning_window | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.col | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.col.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.curvePeriod_window_multiplicity | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.departures | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.departures_div_log_tendsto | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.diffHead_abs_lt | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.diffHead_step | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.digit | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.digit.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.disagree_div_log_uniform | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.distInt_lower_of_muStarLE | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.distInt_lt_of_agree | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.e_pi_columns | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.e_pi_log2_algebraicIndependent | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.e_pi_log2_chain_spanning | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.eventually_mem_recurrent | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.exists_hyperplane_of_not_affFull | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.fract_eq_tsum_digit | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.monomial_columns | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.normals | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.obstruction | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.qIndepOne_of_independentModAlgebraic | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.radixDist_le_of_window | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.recurrent_affFull | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.recurrent_affFull_signed | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.sparse_sharp | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.subset_hyperplane_of_not_affFull | [propext, Classical.choice, Quot.sound]
definition | NormalityChecker.Phase65JointDigits.windowCols | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.window_affFull | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.window_affFull_of_mixed | [propext, Classical.choice, Quot.sound]
theorem | NormalityChecker.Phase65JointDigits.window_multiplicity | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.affFull_iff_affineSpan | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.affFull_iff_affineSpan._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.affFull_mono | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.affFull_off_hyperplane | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.affineIndependent_ratCol_iff | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.agree_uniform_iff._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.algIndependent_of_complex_adjoin_trdeg | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chainEnd | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_10 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_11 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_12 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_13 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_14 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_3 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_4 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_5 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_6 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_7 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_8 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.chain_has_spanning_window_threshold._proof_1_9 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.cons_col_dot | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.deficient_of_card | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.departures.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.departures_div_log_tendsto._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.departures_div_log_tendsto._proof_1_3 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.departures_div_log_tendsto._proof_1_4 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_head | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_lt | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_lt._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_ofDigits | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_ofDigits._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_zero_of_head | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_zero_of_head._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_zero_of_head._proof_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_zero_of_head._proof_1_3 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.digit_zero_of_head._proof_1_4 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.disagree_div_log_uniform._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.disagree_div_log_uniform._proof_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.distInt_le_abs | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.distInt_lower_of_muStarLE._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.distInt_lt_of_agree._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.distInt_lt_of_agree._proof_1_2 | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.dotLinear | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.dotLinear._proof_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.dotLinear._proof_2 | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.dotPlane | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.editedDigits | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.editedDigits.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.endpoint_le | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.endpoint_mono | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventual_chain_geometry | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventual_chain_geometry._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventual_fixed_window | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_mem_recurrent_of_finite | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_off_plane | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_off_plane._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_radix_beats_constant | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_radix_beats_constant._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_radix_beats_constant._simp_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.eventually_sparse_gap | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_1 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_2 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_3 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_4 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_5 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_6 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_agree_of_distInt_lt._simp_1_7 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_algIndependent_in | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_distInt_eq | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_grid_normal | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_grid_normal._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_int_scale | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_primitive_normal | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.exists_primitive_normal._simp_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis._proof_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis._proof_1_3 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis._proof_1_4 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.extend_grid_basis._proof_1_5 | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid._proof_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid.eq_1 | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.gridBases | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid_affFull | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid_affFull._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.grid_affFull._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.head_const_block | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.head_const_block._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.head_const_block._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.head_error | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.leading_ne_zero_of_overlap | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.lt_endpoint_add_one | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.mem_dotPlane | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.mem_grid | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.no_sparse_edit | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.no_sparse_edit._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.no_sparse_edit._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.no_sparse_edit._proof_1_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.normals._proof_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.normals.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.normals_nonzero | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.not_countable_range_subsets | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_17 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_18 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_19 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_20 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_21 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_22 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_23 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_24 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_25 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_26 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_27 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_4 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_5 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._proof_1_9 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._simp_1_15 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction._simp_1_16 | []
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction.match_1_10 | []
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction.match_1_13 | []
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.obstruction.match_1_7 | []
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_lt_one_of_small | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_lt_one_of_small._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_lt_one_of_small._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_lt_one_of_small._proof_1_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_2 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_3 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_4 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_5 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_6 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_7 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ofDigits_step._simp_1_8 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.planes_agree_of_overlap | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.planes_agree_of_overlap._simp_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_10 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_11 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_12 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_13 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_14 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_15 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_16 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_17 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_18 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_4 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_5 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_6 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_7 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_8 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.prefixCount_growth._proof_1_9 | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.primitiveNormal | []
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_algebraicIndependent | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_2 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_3 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_4 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_5 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_6 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_7 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.qIndepOne_of_muStar_all._simp_1_8 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.radixDist_le_of_window._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.radixDist_le_of_window._simp_1_3 | [propext, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ratCol | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.ratCol_injective | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._proof_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._proof_1_4 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._proof_1_5 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_10 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_11 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_12 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_6 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_7 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_8 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.recurrent_affFull_signed._simp_1_9 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.scaled_error_tendsto | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.scaled_error_tendsto._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.schanuel_exp_one | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.schanuel_log_two_irrational | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.schanuel_log_two_irrational._proof_1_1 | [propext, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits._proof_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits._proof_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits._proof_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits._proof_4 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits.eq_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits_small | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits_small._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits_small._proof_1_3 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparseDigits_small._proof_1_5 | [propext, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparsePlace | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparsePlace.eq_1 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparsePlace_injective | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparsePlace_injective._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_positions_distinct | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_positions_distinct._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_real_injective | [propext, Classical.choice, Quot.sound]
definition | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_real_injective.match_1_1 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_sharp._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_sharp._proof_1_2 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_sharp._proof_1_3 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.sparse_sharp._proof_1_4 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.weighted_error | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.weighted_error._simp_1_1 | []
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_affFull._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_affFull._proof_1_2 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_affFull_of_mixed._proof_1_1 | [propext, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_in_grid | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_1 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_14 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_15 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_16 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_17 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_18 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_19 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_20 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_21 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_5 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._proof_1_6 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_10 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_11 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_12 | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_13 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_7 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_8 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_multiplicity._simp_1_9 | [propext]
theorem | _private.NormalityChecker.Phase65JointDigits.0.NormalityChecker.Phase65JointDigits.window_spans_zero | [propext, Classical.choice, Quot.sound]
theorem | _private.NormalityChecker.Phase65JointDigits.0.Real.ofDigitsTerm.eq_1 | [propext, Classical.choice, Quot.sound]
AUDIT PASSED: 288/288 constants, 258 kernel theorem declarations
NON-VACUITY PASSED: real digit, nonempty normal family, binary sparse tuple, strict cancellation attainment, explicit Schanuel premise
audit elapsed=2.90s user=2.00s sys=0.98s exit=0
```
