# Phase 61 R1-F1-LeanComp-Neon · Cross-Provider Read-Only Hail Lean Audit

- **Auditor:** `R1-F1-LeanComp-Neon` (Gemini 4 Neon, XHigh, cross-provider read-only auditor)
- **Audited deliverables:**
  - `scripts/phase61_lean_compositions/pi_composition/Phase61PiComposition.lean`
  - `scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean`
  - `scripts/phase61_lean_compositions/run_compositions.sh`
  - `scripts/phase61_lean_compositions/check_replay.py`
  - `scripts/phase61_lean_compositions/README.md`
  - `notes/phase61/w1-f1-lean-compositions-sol.md` (authored by Sol XHigh)
- **Verdict:** **Accept**
- **Findings summary:** `0 Critical`, `0 Major`, `0 Minor`, `2 Nit`
- **Review notice:** Cross-provider AI review is not independent human peer review.

---

## Executive Summary

An independent, strictly read-only audit and clean Hail replay of `scripts/phase61_lean_compositions/` and `notes/phase61/w1-f1-lean-compositions-sol.md` passed every item on the Phase 61 verification checklist:

1. **Definition faithfulness (Critical check — PASS):** Every definition in `Phase61LogComposition.lean` (Lean 4.34.1)—all 7 theorem-visible/interface definitions (`shift`, `frequency`, `radixDiscrepancy`, `distInt`, `RadixHitWait`, `LogSmoothBound`, `Base4LagHits`) and all 5 internal proof definitions (`Near`, `sampleDisc`, `arcCount`, `RadixApprox`, `EveryStartHitWait`)—matches the repository's Lean 4.36.0 declarations character-for-character after line-ending normalization. An independent cross-toolchain Lean probe further confirmed identical elaborated definitions for `Int.fract`, `Real.log`, `shift`, `frequency`, `radixDiscrepancy`, `distInt`, `RadixHitWait`, `LogSmoothBound`/`MuBLog.StatementB`, and `Base4LagHits` across Mathlib `fc4f59e577fe` (4.36.0) and Mathlib `d13f23b723b8` (4.34.1).
2. **Genuine upstream imports and zero shortcuts (PASS):** `Phase61PiComposition.lean` directly imports `Main` (`PiPower.prime_support_bound`, Yu commit `96ae451c6e9d88c68289832334c981ebd6b1bf74`) and `NormalityChecker.Phase60AllRadixDiscrepancy` with zero axioms or adapter hacks. `Phase61LogComposition.lean` directly imports `MuBLog.Final` (`MuBLog.theoremB`, Krisman commit `7c531763a45e8d40ad13b902afd3579614e035c6`). Source scans found zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `trustCompiler`, `skipKernelTC`, `sorryAx`, `unsafe`, `partial`, `implemented_by`, `extern`, `opaque`, or `set_option` in either driver, and zero code occurrences across all tracked `.lean` files in Yu (873 files), Krisman including `vendor/rational_log` (912 files), and `~/phase38-full-gate` (342 files).
3. **Independent clean replay on Hail (PASS):** Copying `scripts/phase61_lean_compositions/` into a fresh read-only (`chmod -R a-w`) source directory under `~/p61-r1-f1-audit/src/` and running `run_compositions.sh` into `~/p61-r1-f1-audit/out/` against `~/p60-ext-replay/yu`, `~/p60-ext-replay/krisman`, and `~/phase38-full-gate` exited `0`, elaborated cleanly under `-DwarningAsError=true`, passed `leanchecker -v` for every target, printed strictly `[propext, Classical.choice, Quot.sound]` for all 12 `#print axioms` declarations (plus all 11 intermediate public theorems in `Phase61LogComposition.lean` checked via independent probe), and reproduced both `.olean` files, both `lean.log` files, and both `leanchecker.log` files **bit-for-bit** against the SHA-256 hashes in `notes/phase61/w1-f1-lean-compositions-sol.md`. Additional `leanchecker -v` checks on `NormalityChecker.{Basic, BinaryDiscrepancy, SharpTranslation, SimpleNormalityKernel, Phase56ClassicalRecurrence}` and `MuBLog.{Arith.Main, Param.Main, Cor.Main}` also exited `0`. The temporary audit directory `~/p61-r1-f1-audit/` was cleanly deleted after verification.
4. **Zero side effects and SHA-256 parity (PASS):** Pre-run and post-run `git rev-parse HEAD`, `git diff --quiet HEAD --`, `git status --short`, and `sha256sum` checks confirmed zero modified tracked files in `~/p60-ext-replay/yu`, `~/p60-ext-replay/krisman`, `~/phase38-full-gate`, and all `.lake/packages/*` dependencies, and 100% SHA-256 parity for all 5 delivered files, all 8 pinned input files, and all 8 Sol replay outputs on Hail.

---

## Checklist Verification Details

### 1. Definition Faithfulness (Lean 4.34.1 Port vs. Lean 4.36.0 Repository)

Line-by-line comparison of `scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean` against `NormalityChecker/*.lean` confirmed exact character-for-character equality (after CRLF/LF normalization) for all 12 `def` declarations in the driver:

| Definition | Repository Source (Lean 4.36.0) | Log Driver (Lean 4.34.1) | Exact Text Match | Elaborated Term Match (4.36.0 vs 4.34.1) |
| --- | --- | --- | --- | --- |
| `shift` | `NormalityChecker/Basic.lean:15` | `Phase61LogComposition.lean:23` | Yes | Yes (`fun b x n => Int.fract (↑b ^ n * x)`) |
| `frequency` | `NormalityChecker/Basic.lean:18-19` | `Phase61LogComposition.lean:26-27` | Yes | Yes (`fun u a c N => ↑{i ∈ Finset.range N \| a ≤ u i ∧ u i < c}.card / ↑N`) |
| `radixDiscrepancy` | `NormalityChecker/BinaryDiscrepancy.lean:11-13` | `Phase61LogComposition.lean:30-32` | Yes | Yes (`sSup {d \| ∃ a c, 0 ≤ a ∧ a < c ∧ c ≤ 1 ∧ d = \|frequency (shift b x) a c N - (c - a)\|}`) |
| `Near` | `NormalityChecker/Phase18Synthetic.lean:510` | `Phase61LogComposition.lean:34` | Yes | Internal helper (verbatim) |
| `distInt` | `NormalityChecker/SimpleNormalityKernel.lean:90-91` | `Phase61LogComposition.lean:37-38` | Yes | Yes (`fun y => min (Int.fract y) (1 - Int.fract y)`) |
| `sampleDisc` | `NormalityChecker/SharpTranslation.lean:28-29` | `Phase61LogComposition.lean:100-101` | Yes | Internal helper (verbatim) |
| `arcCount` | `NormalityChecker/SharpTranslation.lean:74-75` | `Phase61LogComposition.lean:114-115` | Yes | Internal helper (verbatim) |
| `RadixHitWait` | `NormalityChecker/Phase56ClassicalRecurrence.lean:856-858` | `Phase61LogComposition.lean:214-216` | Yes | Yes (`∀ p, ∃ t, p ≤ t ∧ ↑t ≤ η * ↑p + C ∧ 1 / (↑b + 1) ≤ distInt (↑b ^ t * ((↑b - 1) * x))`) |
| `RadixApprox` | `NormalityChecker/Phase60AllRadixDiscrepancy.lean:17-21` | `Phase61LogComposition.lean:563-567` | Yes | Internal helper (verbatim) |
| `LogSmoothBound` | `NormalityChecker/Phase60AllRadixDiscrepancy.lean:30-34` | `Phase61LogComposition.lean:570-574` | Yes | Yes (definitionally equal to `MuBLog.StatementB`) |
| `EveryStartHitWait` | `NormalityChecker/Phase60AllRadixDiscrepancy.lean:345-347` | `Phase61LogComposition.lean:716-718` | Yes | Internal helper (verbatim) |
| `Base4LagHits` | `NormalityChecker/Phase60AllRadixDiscrepancy.lean:490-491` | `Phase61LogComposition.lean:804-805` | Yes | Yes (`fun x => {n \| 1 / 5 ≤ distInt (3 * 4 ^ n * x)}`) |

Key semantic checks verified across both toolchains:
- **Half-open intervals `[a, c) ⊆ [0, 1)`:** Both definitions use `0 ≤ a ∧ a < c ∧ c ≤ 1` and filter `a ≤ u i ∧ u i < c`.
- **Start index `n = 0`:** Both use `Finset.range N = {0, 1, ..., N - 1}` with `shift b x n = Int.fract ((b : ℝ) ^ n * x)`.
- **Underlying Mathlib definitions:** Direct `#print Int.fract` and `#print Real.log` probes in Lean 4.36.0 (`fc4f59e577fe`) and Lean 4.34.1 (`d13f23b723b8`) produced identical definitions:
  - `Int.fract`: `fun {α} [Ring α] [LinearOrder α] [FloorRing α] a => a - ↑⌊a⌋`
  - `Real.log`: `fun x => if hx : x = 0 then 0 else Real.expOrderIso.symm ⟨|x|, ⋯⟩`
- **Closed theorem statements:** No weakened quantifiers or hidden extra hypotheses appear in any of the 5 closed π theorems (`Phase61PiComposition.lean:10-33`) or 5 closed logarithm theorems (`Phase61LogComposition.lean:809-887`). Every `Finset ℕ` hit witness (`S.card = m`) guarantees `m` pairwise distinct natural indices in `(T, (1 + η) * T]` or `(q / 2, ⌊5q / 8⌋]`. Scope claims in `README.md` and `w1-f1-lean-compositions-sol.md` match the formal statements accurately (including stating `4/17` folded hits only for π and `1/5` hits for both π and `ln 2`).

---

### 2. Genuine Upstream Imports & Zero Shortcuts

- **π driver (`Phase61PiComposition.lean`):**
  - Imports `Main` (resolved from `~/p60-ext-replay/yu/.lake/build/lib/lean`) and `NormalityChecker.Phase60AllRadixDiscrepancy` (resolved from `~/phase38-full-gate/.lake/build/lib/lean`).
  - `yu_piSmoothBound : SmoothBound Real.pi := PiPower.prime_support_bound` typechecks directly by definitional equality with Yu's pinned `PiPower.prime_support_bound` (`yu/lean/Main.lean:28-31`, commit `96ae451c6e9d88c68289832334c981ebd6b1bf74`).
  - Verified that `~/phase38-full-gate` (`dc66de084ebdd7c1cdebc60345387cb59e72e637`) has zero diff against Phase 61 starting commit `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43` across `NormalityChecker/`, `lean-toolchain`, `lakefile.*`, and `lake-manifest.json` (the only changes between those commits are `notes/phase60/CHECKPOINT.md` and `notes/phase60/verification.md`).
- **Logarithm driver (`Phase61LogComposition.lean`):**
  - Imports `MuBLog.Final` (resolved from `~/p60-ext-replay/krisman/.lake/build/lib/lean` plus vendored path package `vendor/rational_log/.lake/build/lib/lean`, tracked inside `krisman` at commit `7c531763a45e8d40ad13b902afd3579614e035c6`).
  - `krisman_logSmoothBound : LogSmoothBound := MuBLog.theoremB` typechecks directly by definitional equality with `MuBLog.StatementB` (`MuBLog/Statements.lean:51-55`).
  - Lag cofactor handling (`radixApprox_lag_affine_log`, lines 832–840) applies `krisman_logSmoothBound` with `g = b - 1` (`2 ≤ b ⇒ g ≠ 0`), scaled coefficients `(g : ℚ) * u`, `(g : ℚ) * v`, prime support `S = b.primeFactors`, and denominators `q = b ^ p`, establishing `RadixApprox b (((b : ℝ) - 1) * ((u : ℝ) * Real.log (s : ℝ) + (v : ℝ)))` cleanly.
- **Banned-token audit:**
  - Regex scan for `\b(sorry|admit|axiom|native_decide|ofReduceBool|trustCompiler|skipKernelTC|sorryAx|unsafe|partial|implemented_by|extern|opaque|set_option)\b` returned **0 hits** in `Phase61PiComposition.lean` (42 lines) and **0 hits** in `Phase61LogComposition.lean` (896 lines).
  - Across tracked upstream `.lean` files: **0 hits** in Yu (873 files); only comment strings in Krisman (5 comment lines across 912 files) and `phase38-full-gate` (10 comment/logInfo lines across 342 files).

---

### 3. Independent Clean Replay on Hail

`scripts/phase61_lean_compositions/` was copied from the local workspace into `~/p61-r1-f1-audit/src/phase61_lean_compositions/`, locked read-only (`chmod -R a-w ~/p61-r1-f1-audit/src`), verified for SHA-256 identity, and executed:

```bash
bash -n ~/p61-r1-f1-audit/src/phase61_lean_compositions/run_compositions.sh
bash ~/p61-r1-f1-audit/src/phase61_lean_compositions/run_compositions.sh \
  ~/p61-r1-f1-audit/out \
  ~/p60-ext-replay/yu \
  ~/p60-ext-replay/krisman \
  ~/phase38-full-gate
```

**Observed results (all exit `0`):**

| Step | Toolchain / Target | Wall Time | Exit |
| --- | --- | ---: | ---: |
| `bash -n run_compositions.sh` | Shell syntax check | < 0.1 s | 0 |
| `check_replay.py definitions` | 7 interface definitions vs `NormalityChecker` | < 0.2 s | 0 |
| `lean -DwarningAsError=true -o Phase61PiComposition.olean` | Lean 4.36.0 (`611c117b`) | 3.75 s | 0 |
| `leanchecker -v Main` | Lean 4.36.0 | 5.63 s | 0 |
| `leanchecker -v NormalityChecker.Phase60AllRadixDiscrepancy` | Lean 4.36.0 | 4.66 s | 0 |
| `leanchecker -v Phase61PiComposition` | Lean 4.36.0 | 5.62 s | 0 |
| `lean -DwarningAsError=true -o Phase61LogComposition.olean` | Lean 4.34.1 (`5045d005`) | 9.23 s | 0 |
| `leanchecker -v MuBLog.Statements` | Lean 4.34.1 | 5.95 s | 0 |
| `leanchecker -v MuBLog.Final` | Lean 4.34.1 | 6.00 s | 0 |
| `leanchecker -v Phase61LogComposition` | Lean 4.34.1 | 6.67 s | 0 |

**Complete `#print axioms` output (identical in both drivers):**
- **Lean 4.36.0 (`Phase61PiComposition.lean`):**
  - `PiPower.prime_support_bound`: `[propext, Classical.choice, Quot.sound]`
  - `Phase61.PiComposition.yu_piSmoothBound`: `[propext, Classical.choice, Quot.sound]`
  - `Phase61.PiComposition.pi_all_radix_discrepancy_gap`: `[propext, Classical.choice, Quot.sound]`
  - `Phase61.PiComposition.pi_affine_all_radix_discrepancy_gap`: `[propext, Classical.choice, Quot.sound]`
  - `Phase61.PiComposition.pi_base4_proportional_window_hits`: `[propext, Classical.choice, Quot.sound]`
  - `Phase61.PiComposition.pi_base4_folded_proportional_window_hits`: `[propext, Classical.choice, Quot.sound]`
- **Lean 4.34.1 (`Phase61LogComposition.lean`):**
  - `MuBLog.theoremB`: `[propext, Classical.choice, Quot.sound]`
  - `Phase61.LogComposition.krisman_logSmoothBound`: `[propext, Classical.choice, Quot.sound]`
  - `Phase61.LogComposition.log_affine_all_radix_discrepancy_gap`: `[propext, Classical.choice, Quot.sound]`
  - `Phase61.LogComposition.log2_all_radix_discrepancy_gap`: `[propext, Classical.choice, Quot.sound]`
  - `Phase61.LogComposition.log2_base4_proportional_window_hits`: `[propext, Classical.choice, Quot.sound]`
  - `Phase61.LogComposition.log2_base4_Wq_hits`: `[propext, Classical.choice, Quot.sound]`
- **Independent probe of all 11 intermediate public theorems in `Phase61LogComposition.lean`** (`near_iff_distInt_le`, `radixDiscrepancy_eq_sampleDisc`, `sampleDisc_le_of`, `interval_eq_arc_excess`, `radix_gap_mass_of_wait`, `eventually_radix_gap_of_wait`, `tendsto_radix_gap_of_all_waits`, `exists_radix_approx_of_nonhits`, `radixHitWait_of_radixApprox`, `tendsto_radix_gap_of_radixApprox`, `tendsto_proportional_window_hits`): all 11 print strictly `[propext, Classical.choice, Quot.sound]`.

**Additional kernel replay checks:**
- Direct upstream modules `NormalityChecker.Basic`, `NormalityChecker.BinaryDiscrepancy`, `NormalityChecker.SharpTranslation`, `NormalityChecker.SimpleNormalityKernel`, `NormalityChecker.Phase56ClassicalRecurrence` (4.36.0) and `MuBLog.Arith.Main`, `MuBLog.Param.Main`, `MuBLog.Cor.Main` (4.34.1) were also replayed with `leanchecker -v` and all exited `0`.
- A bounded `leanchecker --fresh` test on `Phase61PiComposition` reached its 240 s timeout because `--fresh` re-verifies all transitive Mathlib modules from scratch; `w1-f1-lean-compositions-sol.md` accurately scopes its kernel replay claim as "`leanchecker` replayed each listed module against its compiled imports."
- `~/p61-r1-f1-audit/` was cleanly removed (`chmod -R u+w ~/p61-r1-f1-audit && rm -rf ~/p61-r1-f1-audit`) and confirmed absent (`test ! -e ~/p61-r1-f1-audit`).

---

### 4. Zero Side Effects & SHA-256 Parity

**Checkout tracked-file cleanliness (verified both before and after audit replay):**

| Checkout | `HEAD` | `git diff --quiet HEAD --` | `.lake/packages/*` Manifest & Cleanliness |
| --- | --- | --- | --- |
| `~/p60-ext-replay/yu` | `96ae451c6e9d88c68289832334c981ebd6b1bf74` | Clean (`0`) | 9/9 packages exact pin, clean (`0`) |
| `~/p60-ext-replay/krisman` | `7c531763a45e8d40ad13b902afd3579614e035c6` | Clean (`0`) | 9/9 git packages exact pin, clean (`0`); `OAI017ReviewDelivery` (`vendor/rational_log`) tracked inside `krisman` |
| `~/phase38-full-gate` | `dc66de084ebdd7c1cdebc60345387cb59e72e637` | Clean (`0`) | 9/9 packages exact pin, clean (`0`), identical to `yu` |

*(Pre-existing untracked files in those checkouts—Phase 60 audit scripts in `yu`/`krisman` and `NormalityChecker/Phase61DiscrepancySharpness.lean` in `phase38-full-gate`—were completely unchanged before and after the run.)*

**SHA-256 parity against `notes/phase61/w1-f1-lean-compositions-sol.md`:**

| Category / File | Reported SHA-256 (Sol) | Independently Observed SHA-256 | Parity |
| --- | --- | --- | --- |
| `pi_composition/Phase61PiComposition.lean` | `fc5d9d39191247474d23bde1d5fd1947b23eb8e8bee46ebcc802ec2b4b1ae686` | `fc5d9d39191247474d23bde1d5fd1947b23eb8e8bee46ebcc802ec2b4b1ae686` | Exact (LF) |
| `log_composition/Phase61LogComposition.lean` | `e1a949cf1cd046099e45af4990f2808b2da46b1d38f8e71f67193fdd5f5ea177` | `e1a949cf1cd046099e45af4990f2808b2da46b1d38f8e71f67193fdd5f5ea177` | Exact (LF) |
| `run_compositions.sh` | `a86797c139ee8b6b3fe54bc42753fa5daf99b3892e92485380a95451a670069f` | `a86797c139ee8b6b3fe54bc42753fa5daf99b3892e92485380a95451a670069f` | Exact (LF) |
| `check_replay.py` | `f1f90ae92939a96ad470bb547e9a9d6c2250aad734233cacd2cac34752098c47` | `f1f90ae92939a96ad470bb547e9a9d6c2250aad734233cacd2cac34752098c47` | Exact (LF) |
| `README.md` | `dbdddff3aff1a14e6e6beba34ff9ecf31b47bda729358362e288f4411dce752f` | `dbdddff3aff1a14e6e6beba34ff9ecf31b47bda729358362e288f4411dce752f` | Exact (LF) |
| `Phase61PiComposition.olean` (fresh audit replay) | `c1909456adda8a47d4de7dd9563501a4c4ae4d9e12fe8170b696c269411245c9` | `c1909456adda8a47d4de7dd9563501a4c4ae4d9e12fe8170b696c269411245c9` | Bit-for-bit |
| `pi/.../lean.log` (fresh audit replay) | `8a20af8963b0ee7cc2f9ceb6235101be86abdcb0390049b6ca71a5925c30d5d9` | `8a20af8963b0ee7cc2f9ceb6235101be86abdcb0390049b6ca71a5925c30d5d9` | Bit-for-bit |
| `pi/.../leanchecker.log` (fresh audit replay) | `b5ba1067703fd5eec783588437e986be299c6c16c440a999b0eab5bb1751c0a9` | `b5ba1067703fd5eec783588437e986be299c6c16c440a999b0eab5bb1751c0a9` | Bit-for-bit |
| `Phase61LogComposition.olean` (fresh audit replay) | `2fc7998a865e70fa75b621cbf02665df8baca4b4d582386430866087194bfaac` | `2fc7998a865e70fa75b621cbf02665df8baca4b4d582386430866087194bfaac` | Bit-for-bit |
| `krisman/.../lean.log` (fresh audit replay) | `8edf7976fc12e471f0b0e4bcb722b2f282821c470d20752a2ea30f0c1eb84586` | `8edf7976fc12e471f0b0e4bcb722b2f282821c470d20752a2ea30f0c1eb84586` | Bit-for-bit |
| `krisman/.../leanchecker.log` (fresh audit replay) | `80e474f2f32543608864c28e13df47ce15e0c5435c6eebc23ec05f75a391dab2` | `80e474f2f32543608864c28e13df47ce15e0c5435c6eebc23ec05f75a391dab2` | Bit-for-bit |
| `p60-ext-replay/yu/lean/Main.lean` | `019248d6d36532d60cc9d5f34a822e5b8c4bce23dd6fa07c01a4fdc221681afb` | `019248d6d36532d60cc9d5f34a822e5b8c4bce23dd6fa07c01a4fdc221681afb` | Exact |
| `p60-ext-replay/krisman/MuBLog/Final.lean` | `4457c1e2246ec2bf9104230951a0889100e0d745eae9f889d184149e073aa9f5` | `4457c1e2246ec2bf9104230951a0889100e0d745eae9f889d184149e073aa9f5` | Exact |
| `p60-ext-replay/krisman/MuBLog/Statements.lean` | `4154ebbb3dddddcacc19f76a5855145d96c0c9f9f524fe54702cf724c6d5c7de` | `4154ebbb3dddddcacc19f76a5855145d96c0c9f9f524fe54702cf724c6d5c7de` | Exact |
| `phase38-full-gate/NormalityChecker/Basic.lean` | `14fa9eeb0430cba5706e962a092d454cad5f8ab4336cc2bb5e9323b9b4be1325` | `14fa9eeb0430cba5706e962a092d454cad5f8ab4336cc2bb5e9323b9b4be1325` | Exact |
| `phase38-full-gate/NormalityChecker/BinaryDiscrepancy.lean` | `06ed9c7eed4fb428d92d295846e12cc25ab26ef8ed6a9ba4e3eff5750cf33066` | `06ed9c7eed4fb428d92d295846e12cc25ab26ef8ed6a9ba4e3eff5750cf33066` | Exact |
| `phase38-full-gate/NormalityChecker/SimpleNormalityKernel.lean` | `bae3c28f737d1044023ac5797204714de450a3b9586a45c9f0c9cadb199aec75` | `bae3c28f737d1044023ac5797204714de450a3b9586a45c9f0c9cadb199aec75` | Exact |
| `phase38-full-gate/NormalityChecker/Phase56ClassicalRecurrence.lean` | `f14139f53eab51a1b89f46c67b4c5eb136d6a71b5256d167ca64088168a37034` | `f14139f53eab51a1b89f46c67b4c5eb136d6a71b5256d167ca64088168a37034` | Exact |
| `phase38-full-gate/NormalityChecker/Phase60AllRadixDiscrepancy.lean` | `798faad04b99cfd484c3c2879dc6820305857ff07e946efd6f7f396ecc90961c` | `798faad04b99cfd484c3c2879dc6820305857ff07e946efd6f7f396ecc90961c` | Exact |

All 8 Hail receipt files under `~/p61-lean-compositions/{pi/replay.pIg6q6,krisman/replay.mlcV6t}/` and Sol's relocated output hashes/timings under `~/p61-lean-compositions/relocated output/` were also spot-checked directly on Hail and matched `notes/phase61/w1-f1-lean-compositions-sol.md` verbatim.

---

## Classified Findings

### Critical
None.

### Major
None.

### Minor
None.

### Nit

1. **[Nit] Source-level banned-token regex omits `trustCompiler` and `skipKernelTC` (`scripts/phase61_lean_compositions/check_replay.py:82`):**
   - `check_replay.py:82` scans driver sources for `\b(?:sorry|admit|axiom|native_decide|ofReduceBool|sorryAx)\b`, omitting `trustCompiler` and `skipKernelTC`.
   - **Why non-blocking:** Neither token appears in either audited driver, and both are already enforced at the kernel level (`Lean.trustCompiler` is rejected by the `#print axioms` allowlist; `debug.skipKernelTC` cannot bypass the subsequent standalone `leanchecker -v` replay). Adding `trustCompiler|skipKernelTC` to the regex is purely optional defense-in-depth.

2. **[Nit] Minor defensive edge cases in runner path/manifest checks (`scripts/phase61_lean_compositions/run_compositions.sh:69`, `scripts/phase61_lean_compositions/check_replay.py:42`):**
   - `check_replay.py:51-52` rejects colons in checkout search paths, while `run_compositions.sh:69` prepends `$directory` (derived from `WORK_DIR`) to `LEAN_PATH` without checking for a colon in `WORK_DIR`.
   - `check_replay.py:42-44` indexes `p["rev"]` for every package when comparing `yu` and `normality` manifests, which assumes neither checkout introduces a `type == "path"` dependency (currently true for both 4.36.0 checkouts; only `krisman` uses a path package, where `normality` is `None`).
   - **Why non-blocking:** Neither affects the pinned inputs or normal Unix replay directories.

---

## Verdict

**Accept.** Both closed Lean compositions (`Phase61PiComposition.lean` on Lean 4.36.0 and `Phase61LogComposition.lean` on Lean 4.34.1), the relocatable runner and validator (`run_compositions.sh`, `check_replay.py`, `README.md`), and the Hail receipt (`notes/phase61/w1-f1-lean-compositions-sol.md`) are sound, faithfully aligned with the repository's `radixDiscrepancy`/`distInt`/`RadixHitWait` definitions, cleanly replayable without side effects, and bit-for-bit reproducible on Hail.

*Cross-provider AI review is not independent human peer review.*
