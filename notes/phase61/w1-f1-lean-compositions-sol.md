# Phase 61 W1-F1 · Closed Lean compositions

**Kernel-verified.** The [π driver](../../scripts/phase61_lean_compositions/pi_composition/Phase61PiComposition.lean#L13) proves the normalized all-radix discrepancy gap diverges for π and every nonconstant rational-affine image of π. It also proves proportional-window hit divergence at the base-four thresholds 1/5 and 4/17. The [logarithm driver](../../scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean#L843) proves the all-radix gap for ln 2 and for nonconstant rational-affine images of logs of positive rationals other than 1. It proves base-four one-fifth hit divergence in proportional windows and in `W_q = (q/2, ⌊5q/8⌋]`.

The π driver passes Yu’s proof term directly to the Phase 60 bridge. The logarithm driver ports the Phase 56 packing and Phase 60 recurrence into Lean 4.34.1 and uses Krisman’s proof term to supply the approximation bound there. For the lag cofactor `g = b - 1`, the latter applies Theorem B with coefficients `g*u, g*v` and the prime factors of `b`, so the denominators are `b^p`. These external inputs are the pinned declarations linked below. Cross-model review is not independent human peer review.

## Discrepancy definition comparison

| Source | Declaration |
| --- | --- |
| [Repository, Lean 4.36.0](../../NormalityChecker/BinaryDiscrepancy.lean#L11) | `NormalityChecker.radixDiscrepancy` |
| [Driver, Lean 4.34.1](../../scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean#L30) | `Phase61.LogComposition.radixDiscrepancy` |

**Repository declaration**

```lean
noncomputable def radixDiscrepancy (b : ℕ) (x : ℝ) (N : ℕ) : ℝ :=
  sSup {d | ∃ a c : ℝ, 0 ≤ a ∧ a < c ∧ c ≤ 1 ∧
    d = |frequency (shift b x) a c N - (c-a)|}
```

**Driver declaration**

```lean
noncomputable def radixDiscrepancy (b : ℕ) (x : ℝ) (N : ℕ) : ℝ :=
  sSup {d | ∃ a c : ℝ, 0 ≤ a ∧ a < c ∧ c ≤ 1 ∧
    d = |frequency (shift b x) a c N - (c-a)|}
```

The two helper definitions also match verbatim. In both environments, `shift` takes the fractional part of the radix power times `x`. The filter starts at index zero, includes the left endpoint and excludes the right endpoint. It divides the count by `N`, with the same Lean division convention at `N = 0`. The supremum takes the absolute interval error for every pair of endpoints with `0 ≤ a < c ≤ 1`. [Repository helpers](../../NormalityChecker/Basic.lean#L15) · [Driver helpers](../../scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean#L23)

```lean
noncomputable def shift (b : ℕ) (x : ℝ) (n : ℕ) : ℝ := Int.fract ((b : ℝ) ^ n * x)

noncomputable def frequency (u : ℕ → ℝ) (a c : ℝ) (N : ℕ) : ℝ :=
  ((range N).filter (fun i => a ≤ u i ∧ u i < c)).card / (N : ℝ)
```

The replay compared the complete declaration text, with line endings normalized, for `shift`, `frequency`, `radixDiscrepancy`, `distInt`, `RadixHitWait`, `LogSmoothBound` and `Base4LagHits`. All seven matched.

## Hail replay

- π used `leanprover/lean4:v4.36.0` (Lean commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Yu was pinned at `96ae451c6e9d88c68289832334c981ebd6b1bf74`. The built repository checkout was `dc66de084ebdd7c1cdebc60345387cb59e72e637`. Its Lean sources and Lake configuration match the Phase 61 starting revision `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43`. [Yu's pinned declaration](https://github.com/YinkaiYu/pi-base-b-irrationality-exponent/blob/96ae451c6e9d88c68289832334c981ebd6b1bf74/lean/Main.lean)
- The logarithm driver used `leanprover/lean4:v4.34.1` (Lean commit `5045d0056413266e57c625dcd7c365b10e377c52`) and Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. Krisman was pinned at `7c531763a45e8d40ad13b902afd3579614e035c6`. [Krisman's pinned declaration](https://github.com/telaviv/log-base-b-irrationality-exponent/blob/7c531763a45e8d40ad13b902afd3579614e035c6/MuBLog/Final.lean)

The replay reused the upstream builds and the built Phase 60 module. Both upstream checkouts passed a tracked-file cleanliness check before and after replay. `leanchecker` replayed each listed module against its compiled imports.

```bash
ssh hail
export PATH="$HOME/.elan/bin:$PATH"
cd ~/p61-lean-compositions
bash -n phase61_lean_compositions/run_compositions.sh
bash phase61_lean_compositions/run_compositions.sh . ~/p60-ext-replay/yu ~/p60-ext-replay/krisman ~/phase38-full-gate
```

The syntax check and runner both exited 0. The following commands ran from `pi/replay.pIg6q6` and `krisman/replay.mlcV6t`, respectively, with the runner’s manifest-derived `LEAN_PATH`. The initial 4.36.0 checker invocation with three targets exited 139. The runner invokes the checker once per target.

| Command | Wall time | Exit |
| --- | ---: | ---: |
| `lake +leanprover/lean4:v4.36.0 env lean -DwarningAsError=true -o Phase61PiComposition.olean Phase61PiComposition.lean` | 3.69 s | 0 |
| `lake +leanprover/lean4:v4.36.0 env leanchecker -v Main` | 6.02 s | 0 |
| `lake +leanprover/lean4:v4.36.0 env leanchecker -v NormalityChecker.Phase60AllRadixDiscrepancy` | 4.79 s | 0 |
| `lake +leanprover/lean4:v4.36.0 env leanchecker -v Phase61PiComposition` | 6.41 s | 0 |
| `lake +leanprover/lean4:v4.34.1 env lean -DwarningAsError=true -o Phase61LogComposition.olean Phase61LogComposition.lean` | 10.05 s | 0 |
| `lake +leanprover/lean4:v4.34.1 env leanchecker -v MuBLog.Statements` | 6.61 s | 0 |
| `lake +leanprover/lean4:v4.34.1 env leanchecker -v MuBLog.Final` | 6.74 s | 0 |
| `lake +leanprover/lean4:v4.34.1 env leanchecker -v Phase61LogComposition` | 7.93 s | 0 |

The following relocation run also exited 0 and reproduced both compiled module hashes and both axiom logs byte for byte. The π driver compiled in 4.10 s and replayed in 6.10 s. The logarithm driver compiled in 10.17 s and replayed in 7.67 s.

```bash
mkdir -p 'relocated source'
cp -r phase61_lean_compositions 'relocated source/'
bash 'relocated source/phase61_lean_compositions/run_compositions.sh' 'relocated output' \
  ~/p60-ext-replay/yu ~/p60-ext-replay/krisman ~/phase38-full-gate
```

## Complete axiom output

**Lean 4.36.0**

```text
'PiPower.prime_support_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase61.PiComposition.yu_piSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase61.PiComposition.pi_all_radix_discrepancy_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase61.PiComposition.pi_affine_all_radix_discrepancy_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase61.PiComposition.pi_base4_proportional_window_hits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase61.PiComposition.pi_base4_folded_proportional_window_hits' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
```

**Lean 4.34.1**

```text
'MuBLog.theoremB' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase61.LogComposition.krisman_logSmoothBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase61.LogComposition.log_affine_all_radix_discrepancy_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase61.LogComposition.log2_all_radix_discrepancy_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase61.LogComposition.log2_base4_proportional_window_hits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Phase61.LogComposition.log2_base4_Wq_hits' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The axiom allowlist and driver source checks passed. The source scan found zero `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool` or `sorryAx` tokens.

## SHA-256

Delivered files under `scripts/phase61_lean_compositions/`:

```text
fc5d9d39191247474d23bde1d5fd1947b23eb8e8bee46ebcc802ec2b4b1ae686  pi_composition/Phase61PiComposition.lean
e1a949cf1cd046099e45af4990f2808b2da46b1d38f8e71f67193fdd5f5ea177  log_composition/Phase61LogComposition.lean
a86797c139ee8b6b3fe54bc42753fa5daf99b3892e92485380a95451a670069f  run_compositions.sh
f1f90ae92939a96ad470bb547e9a9d6c2250aad734233cacd2cac34752098c47  check_replay.py
dbdddff3aff1a14e6e6beba34ff9ecf31b47bda729358362e288f4411dce752f  README.md
```

Hail replay outputs relative to `~/p61-lean-compositions/`:

```text
c1909456adda8a47d4de7dd9563501a4c4ae4d9e12fe8170b696c269411245c9  pi/replay.pIg6q6/Phase61PiComposition.olean
8a20af8963b0ee7cc2f9ceb6235101be86abdcb0390049b6ca71a5925c30d5d9  pi/replay.pIg6q6/lean.log
b5ba1067703fd5eec783588437e986be299c6c16c440a999b0eab5bb1751c0a9  pi/replay.pIg6q6/leanchecker.log
1c193471126d1c44230e2bcc4006fe5f98e1173216673af040e08ad83574457b  pi/replay.pIg6q6/replay.log
2fc7998a865e70fa75b621cbf02665df8baca4b4d582386430866087194bfaac  krisman/replay.mlcV6t/Phase61LogComposition.olean
8edf7976fc12e471f0b0e4bcb722b2f282821c470d20752a2ea30f0c1eb84586  krisman/replay.mlcV6t/lean.log
80e474f2f32543608864c28e13df47ce15e0c5435c6eebc23ec05f75a391dab2  krisman/replay.mlcV6t/leanchecker.log
b3d7ae780dde5bb7dbeede8cd7cc11b3c1f332194994ac5508a3276382be4003  krisman/replay.mlcV6t/replay.log
```

Pinned input sources relative to the Hail home directory:

```text
019248d6d36532d60cc9d5f34a822e5b8c4bce23dd6fa07c01a4fdc221681afb  p60-ext-replay/yu/lean/Main.lean
4457c1e2246ec2bf9104230951a0889100e0d745eae9f889d184149e073aa9f5  p60-ext-replay/krisman/MuBLog/Final.lean
4154ebbb3dddddcacc19f76a5855145d96c0c9f9f524fe54702cf724c6d5c7de  p60-ext-replay/krisman/MuBLog/Statements.lean
14fa9eeb0430cba5706e962a092d454cad5f8ab4336cc2bb5e9323b9b4be1325  phase38-full-gate/NormalityChecker/Basic.lean
06ed9c7eed4fb428d92d295846e12cc25ab26ef8ed6a9ba4e3eff5750cf33066  phase38-full-gate/NormalityChecker/BinaryDiscrepancy.lean
bae3c28f737d1044023ac5797204714de450a3b9586a45c9f0c9cadb199aec75  phase38-full-gate/NormalityChecker/SimpleNormalityKernel.lean
f14139f53eab51a1b89f46c67b4c5eb136d6a71b5256d167ca64088168a37034  phase38-full-gate/NormalityChecker/Phase56ClassicalRecurrence.lean
798faad04b99cfd484c3c2879dc6820305857ff07e946efd6f7f396ecc90961c  phase38-full-gate/NormalityChecker/Phase60AllRadixDiscrepancy.lean
```
