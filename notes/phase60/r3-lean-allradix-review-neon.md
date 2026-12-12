# Phase 60 Lean 4 All-Radix Discrepancy Audit (`R3-Lean-AllRadix-Neon`)

**Verdict: `Accept`** (0 Critical, 0 Major, 0 Minor, 2 Nit).

**Provenance notice.** This is a read-only cross-provider Hail Lean 4 audit (`R3-Lean-AllRadix-Neon`, Gemini 4 Neon) of the Phase 60 Wave III all-radix discrepancy module and its verification receipt. **Cross-provider AI review is not independent human peer review.**

**Audited targets (read-only; zero edits to audited files, zero git commits):**
1. [`NormalityChecker/Phase60AllRadixDiscrepancy.lean`](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean)
2. [`notes/phase60/w3-lean-allradix-sol.md`](w3-lean-allradix-sol.md)
3. Reference comparison: [`NormalityChecker/Phase56ClassicalRecurrence.lean`](../../NormalityChecker/Phase56ClassicalRecurrence.lean), [`notes/phase60/w1-a-allradix-logpi-sol.md`](w1-a-allradix-logpi-sol.md)
4. Hail environments: `~/phase38-full-gate` (clean single-module rebuild and `leanchecker`), `~/p60-ext-replay/yu/`, `~/p60-ext-replay/krisman/`, and archived replay logs (read-only)

---

## Executive Summary

All six audit checklist items pass without any Critical, Major, or Minor defects:

1. **SHA-256 parity & forbidden-token scan — PASS.** Local Windows and Hail copies of `NormalityChecker/Phase60AllRadixDiscrepancy.lean` are byte-identical (**35,845 bytes**, **722 lines**, pure LF, SHA-256 `798faad04b99cfd484c3c2879dc6820305857ff07e946efd6f7f396ecc90961c`). Full word and substring scans found **0** occurrences (including in comments) of `sorry`, `sorryAx`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `ofReduceBool`, `trustCompiler`, `skipKernelTC`, `extern`, or `set_option`.
2. **Independent clean Hail rebuild & `leanchecker` — PASS.** Removing only `Phase60AllRadixDiscrepancy`'s own build artifacts under `.lake/build/lib/lean/NormalityChecker/` and `.lake/build/ir/NormalityChecker/`, `lake build NormalityChecker.Phase60AllRadixDiscrepancy` rebuilt the module from scratch (`✔ [7638/7639] Built NormalityChecker.Phase60AllRadixDiscrepancy (2.6s)`, 7,639 jobs, wall time `4.27 s`, exit `0`, zero warnings/errors; only 3 pre-existing replayed `info:` notes from upstream `ClassicalDigitObstructions.lean`). Both `lake env leanchecker -v NormalityChecker.Phase60AllRadixDiscrepancy` (`5.43 s`) and `lake env leanchecker NormalityChecker.Phase60AllRadixDiscrepancy` exited `0` with zero warnings or errors.
3. **Independent exhaustive `#print axioms` audit — PASS.** Programmatic enumeration of the compiled module environment confirmed **97** total constants (`41` user-defined public declarations = `34` theorems + `7` definitions, `4` Lean-auto-generated `._proof_*` lemmas, and `52` private constants). All `97` constants have **0** disallowed axioms. Direct `#print axioms` via `lake env lean --stdin` confirmed every one of the 41 public declarations depends only on `[propext, Classical.choice, Quot.sound]`, matching [`w3-lean-allradix-sol.md:15-55`](w3-lean-allradix-sol.md#L15-L55) in exact count, names, order, and axiom lists.
4. **Mathematical faithfulness & non-vacuity — PASS.** Line-by-line inspection and live Lean 4.36.0 non-vacuity instantiation tests verified exact definitional identity of `SmoothBound Real.pi` with Yu's `PiPower.prime_support_bound` and `LogSmoothBound` with Krisman's `MuBLog.StatementB`, faithful nonhit recurrence and every-start waiting transfer into `Phase56ClassicalRecurrence.tendsto_radix_gap_of_all_waits` (using exact `NormalityChecker.radixDiscrepancy`), signed rational-affine adapters for arbitrary `u ≠ 0` (positive and negative) and `v : ℚ`, all 10 explicit base corollaries (`b ∈ {2, 3, 4, 10, 16}`) for `Real.log 2` and `Real.pi`, superlogarithmic prefix counts, open-left proportional windows `(T, (1 + η)T]` including `W_q = (q/2, ⌊5q/8⌋]`, and the base-4 `4/17` two-wait folded lag bound (`Base4FoldedLagHits`).
5. **External replay composition check — PASS.** Both `~/p60-ext-replay/yu` (`96ae451c6e9d88c68289832334c981ebd6b1bf74`, Lean 4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`) and `~/p60-ext-replay/krisman` (`7c531763a45e8d40ad13b902afd3579614e035c6`, Lean 4.34.1, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`) have zero modified tracked files (`0`-byte `git diff HEAD`). Cited log digests match verbatim. Independent read-only stdin runs confirmed Yu live composition against the freshly rebuilt bridge `.olean` (`exit 0`, `3.83 s`) and Krisman verbatim `LogSmoothBound` acceptance (`exit 0`, `5.06 s`), each using only `[propext, Classical.choice, Quot.sound]`. The receipt cleanly separates what the repository's Lean 4.36.0 kernel certifies from the external Yu and Krisman replays.
6. **Repository cleanliness — PASS.** `NormalityChecker.lean`, `Audit.lean`, `lake-manifest.json`, and `lean-toolchain` are completely untouched (`0`-byte `git diff HEAD` on both Windows and Hail; identical Git blob SHAs on both hosts).

---

## Findings Register

| ID | Severity | Location | Summary |
|---|---|---|---|
| **F-01** | **Nit** | [`w3-lean-allradix-sol.md:61`](w3-lean-allradix-sol.md#L61) | Unlike Yu's composition check (archived in `~/p60-ext-replay/yu/phase60-pi-composition.log`), Krisman's verbatim `LogSmoothBound` stdin check has no separate archived log file under `~/p60-ext-replay/` (only the earlier `krisman-leanchecker.log` and `krisman-axioms.log` are archived). Line 61 transparently describes it as a stdin check, and our independent Hail stdin replay confirmed it passes cleanly (`exit 0`, `5.06 s`). |
| **F-02** | **Nit** | [`w3-lean-allradix-sol.md:7,11,63`](w3-lean-allradix-sol.md#L7) | Minor receipt precision notes: (i) line 11's "including ..." list omits naming `trustCompiler` and `skipKernelTC` (both confirmed 0 hits in our scan); (ii) line 7 notes Hail's HEAD `3d2f2377...` without mentioning that local Windows HEAD is `28da3c13...` (which adds only two Phase 59 markdown receipt files with zero Lean/Lake/toolchain changes); (iii) line 63's phrase "unconditional π composition was checked in the external Yu environment" denotes eliminating `SmoothBound Real.pi` inside Yu's external checkout (still `External input` relative to this repo, as already framed by the `## External input and composition` heading). |

No `Critical`, `Major`, or `Minor` findings were identified.

---

## Detailed Audit Results

### 1. Local vs. Hail Parity & Forbidden-Token Scan

| Check | Local Windows | Hail (`~/phase38-full-gate`) | Status |
|---|---|---|---|
| File size / lines / EOL | `35,845` bytes / `722` lines / `0` CRLF | `35,845` bytes / `722` lines / pure LF | Exact match |
| SHA-256 | `798faad04b99cfd484c3c2879dc6820305857ff07e946efd6f7f396ecc90961c` | `798faad04b99cfd484c3c2879dc6820305857ff07e946efd6f7f396ecc90961c` | Exact match |
| Git HEAD | `28da3c13618aadf70d8c002d9a2c02e8aaaef29e` | `3d2f23779f8f7aca95a7f16a57007949ee0d33fb` | Diff is 2 Phase 59 receipt `.md` files only |
| Toolchain / Mathlib pin | `leanprover/lean4:v4.36.0` / `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` | `Lean 4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) / `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` | Exact match |
| Forbidden-token scan | `0` hits across `sorry`, `sorryAx`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `ofReduceBool`, `trustCompiler`, `skipKernelTC`, `extern`, `set_option` | Byte-identical source | PASS |

### 2. Clean Hail Rebuild & Kernel Replay (`leanchecker`)

On Hail inside `~/phase38-full-gate` (`export PATH="$HOME/.elan/bin:$PATH"`):

1. Removed only `Phase60AllRadixDiscrepancy`'s own build artifacts (`.olean`, `.olean.private`, `.olean.server`, `.ilean`, `.ir`, `.ir.sig`, `.trace`, `.c`, `.setup.json`, and `.hash` files under `.lake/build/lib/lean/NormalityChecker/Phase60AllRadixDiscrepancy.*` and `.lake/build/ir/NormalityChecker/Phase60AllRadixDiscrepancy.*`); no other `.lake` files were touched.
2. `lake build NormalityChecker.Phase60AllRadixDiscrepancy`:
   - Recompiled module cleanly: `✔ [7638/7639] Built NormalityChecker.Phase60AllRadixDiscrepancy (2.6s)`.
   - `Build completed successfully (7639 jobs).`
   - `elapsed=4.27s user=9.97s system=1.79s exit=0`.
   - Zero warnings and zero errors; zero diagnostics from `Phase60AllRadixDiscrepancy.lean` (the only informational output was 3 pre-existing replayed `info:` messages from upstream `NormalityChecker/ClassicalDigitObstructions.lean:1948,1955,2137`).
3. `lake env leanchecker -v NormalityChecker.Phase60AllRadixDiscrepancy`:
   - Printed `replaying NormalityChecker.Phase60AllRadixDiscrepancy`.
   - `elapsed=5.43s user=1.97s system=3.48s exit=0`.
4. `lake env leanchecker NormalityChecker.Phase60AllRadixDiscrepancy`:
   - Exited `0` with empty stdout/stderr.

### 3. Exhaustive `#print axioms` & Environment Declaration Audit

Two independent checks were executed via `lake env lean --stdin` inside `~/phase38-full-gate`:

- **Compiled-environment reflection (`Lean.Environment` + `Lean.collectAxioms`):**
  - `TOTAL_CONSTS=97 PUBLIC=45 PRIVATE=52`
  - The 45 non-private constants consist of the exact **41** user-defined public declarations (`34` theorems, `7` definitions) plus **4** Lean-auto-generated auxiliary proof terms (`Base4LagHits._proof_1`, `Base4LagHits._proof_2`, `Base4LagHits._proof_3`, `Base4FoldedLagHits._proof_1`, each depending only on `[propext]`).
  - The 52 private constants consist of the 11 user-defined `private theorem`s plus Lean private elaboration helpers.
  - Across all **97** constants in the module: `ALL_97_CONSTS_CHECKED=97 BAD=0` (every constant uses only a subset of `{propext, Classical.choice, Quot.sound}`).
- **Direct `#print axioms` on all 41 public declarations:**
  - Verified exact 1-to-1 name and order agreement between `NormalityChecker/Phase60AllRadixDiscrepancy.lean` and the 41 lines in [`w3-lean-allradix-sol.md:15-55`](w3-lean-allradix-sol.md#L15-L55).
  - Every single one of the 41 public declarations reported exactly `[propext, Classical.choice, Quot.sound]`.

### 4. Mathematical Faithfulness & Non-Vacuity Audit

Line-by-line audit of [`NormalityChecker/Phase60AllRadixDiscrepancy.lean`](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean) against [`NormalityChecker/Phase56ClassicalRecurrence.lean`](../../NormalityChecker/Phase56ClassicalRecurrence.lean) and [`notes/phase60/w1-a-allradix-logpi-sol.md`](w1-a-allradix-logpi-sol.md):

1. **Upstream interface definitions (`L17-34`) — FAITHFUL & EXACT:**
   - `RadixApprox b z`: `∀ ε > 0, ∃ c > 0, ∀ᶠ p in atTop, ∀ M : ℤ, c * b^(-(1+ε)*p) ≤ |z - M / b^p|`. Matches `w1-a-allradix-logpi-sol.md` Eq. (2) and §6 blueprint verbatim; allows unreduced/negative/zero `M : ℤ` and arbitrary `c > 0` depending on `ε`.
   - `SmoothBound x`: `∀ S : Finset ℕ, (∀ r ∈ S, Nat.Prime r) → ∀ ε > 0, ∀ᶠ q in atTop, q.primeFactors ⊆ S → ∀ M : ℤ, q^(-(1+ε)) < |x - M / q|`. Definitionally identical to Yu's `PiPower.prime_support_bound` (`~/p60-ext-replay/yu/lean/Main.lean:109-112`) at `x = Real.pi`.
   - `LogSmoothBound`: `∀ s : ℚ, 0 < s → s ≠ 1 → ∀ u : ℚ, u ≠ 0 → ∀ v : ℚ, ∀ S : Finset ℕ, ∀ ε > 0, ∃ Q : ℕ, ∀ q, Q ≤ q → q.primeFactors ⊆ S → ∀ p : ℤ, q^(-(1+ε)) < |(u * Real.log s + v) - p / q|`. Definitionally identical to Krisman's `MuBLog.StatementB` (`~/p60-ext-replay/krisman/MuBLog/Statements.lean:44-48`). Zero weakened quantifiers and zero extra hypotheses.

2. **Nonhit recurrence, waiting transfer & Phase 56 composition (`L38-171`) — FAITHFUL & NON-VACUOUS:**
   - `exists_radix_approx_of_nonhits` (`L44-103`): uses `SimpleNormalityKernel.distInt` and `near_iff_distInt_le`; covers `b ≥ 2` (including `b = 2`), `p = 0`, `t = p`, signed `z`, and strict nonhit `< 1 / (b + 1)`; integer defect `|n - b*m| < b*s + s = 1` forces `n = b*m` inductively, giving `|z - M / b^p| < (1 / (b + 1)) / b^t`.
   - `radixHitWait_of_radixApprox` (`L106-164`): matches `Phase56ClassicalRecurrence.RadixHitWait b x (1 + ε) C` (`Phase56ClassicalRecurrence.lean:856-858`) with `C := (1 + ε) * p₀ + H + 1 ≥ 0` covering every start `p : ℕ` (including `0 ≤ p < p₀` via `max p p₀`) and equality `1 / (b + 1) ≤ distInt ...` as a hit.
   - `tendsto_radix_gap_of_radixApprox` (`L167-171`): composes directly in one term with `Phase56ClassicalRecurrence.tendsto_radix_gap_of_all_waits`, targeting the exact repository `NormalityChecker.radixDiscrepancy b x N` (`BinaryDiscrepancy.lean:11-13`, half-open intervals `[a, c)`, definitionally equal to `binaryDiscrepancy` at `b = 2`).

3. **Fixed-cofactor & signed rational-affine adapters (`L175-340`, `L672-720`) — FAITHFUL & NON-VACUOUS:**
   - `radixApprox_of_smoothBound_int_affine` (`L201-239`) uses `g := A.natAbs > 0`, `A * A.sign = g` (`Int.mul_sign_self`), and `P := A.sign * (d * M - B * b^p)` on `S = g.primeFactors ∪ b.primeFactors`, giving the exact identity `((A*x + B)/d) - M/b^p = (A/d)*(x - P/(g*b^p))` and positive constant `c = (g/d) * g^(-(1+ε)) = g^(-ε)/d` for both `A > 0` and `A < 0`.
   - Public wrappers `radixApprox_of_smoothBound_mul_nat`, `radixApprox_of_smoothBound_affine`, `radixApprox_lag_of_smoothBound_affine`, `tendsto_radix_gap_of_smoothBound`, `tendsto_radix_gap_affine_of_smoothBound`, `smoothBound_affine_log_of_logSmoothBound`, `tendsto_radix_gap_of_logSmoothBound`, `tendsto_radix_gap_log2_of_smoothBound`, `tendsto_radix_gap_log2_of_logSmoothBound`, `tendsto_radix_gap_pi_of_smoothBound`, and `tendsto_radix_gap_pi_affine_of_smoothBound` cover all nonzero `u : ℚ` (both signs), arbitrary `v : ℚ`, and arbitrary `0 < s ≠ 1` (`s < 1` and `s > 1`).
   - Explicit concrete corollaries (`L672-720`) instantiate both `Real.log 2` (from `LogSmoothBound`) and `Real.pi` (from `SmoothBound Real.pi`) across all five bases `b = 2, 3, 4, 10, 16`.
   - Independent stdin non-vacuity checks in `~/phase38-full-gate` (`exit 0`) confirmed concrete instantiations with negative slopes and `s < 1` (e.g., `u = -3/4, s = 1/2, v = 5/6` in base 10; `u = -5/3, v = 2/11` for `π` in base 7).

4. **Superlogarithmic prefix counts, proportional windows & `W_q` (`L345-547`) — FAITHFUL & NON-VACUOUS:**
   - `EveryStartHitWait A` (`L345-347`) and `hitCount A N` (`L350-352`, inclusive prefix `[0, N]` via `range (N + 1)`) match `w1-a-allradix-logpi-sol.md` §3 and `w3-lean-allradix-sol.md:3`.
   - `exists_geometric_hits` (`L354-391`) builds a strictly increasing hit sequence `f` with `f k + D ≤ r^(k+1) * (p + D)` for `D = (r + C)/(r - 1) > 0`; `tendsto_hitCount_div_log` (`L394-443`) proves `(hitCount A N : ℝ) / Real.log N → ∞`; `tendsto_proportional_window_hits` (`L446-485`) produces `m` distinct hits (`S : Finset ℕ, S.card = m`) inside `(T, (1 + η) * T]` for every `η > 0, m : ℕ` and all large `T`.
   - `Base4LagHits x := {n | 1 / 5 ≤ distInt (3 * 4^n * x)}` (`L490-491`) specializes via `base4LagHitWait_of_smoothBound` to prefix counts, proportional windows, and `W_q`: `tendsto_base4Lag_Wq_hits_of_smoothBound` (`L530-541`) sets `T = q/2, η = 1/4` and uses `Nat.le_floor` to obtain `(q : ℝ)/2 < n` and `n ≤ ⌊5 * (q : ℝ) / 8⌋₊`, for both general `SmoothBound x` and `Real.log 2` from `LogSmoothBound`.

5. **Base-4 `4/17` folded lag waiting bound (`L551-668`) — FAITHFUL & NON-VACUOUS:**
   - `Base4FoldedLagHits x := {n | 4 / 17 ≤ distInt (3 * 4^n * x)}` (`L625-626`).
   - `distInt_nat_mul_distInt` (`L556-569`), `distInt_four_mul` (`L571-577`), and `distInt_five_mul_lt` (`L579-587`: for `13/68 < d < 4/17`, `5*d - 1 ∈ (-3/68, 3/17) ⊂ (-1/5, 1/5)`) are algebraically exact.
   - `quiet_fold_run` (`L589-622`): from `a q ≥ 1/5 > 1/8` and `a j < 4/17` on `[q, t + 1]`, induction proves `a j > 1/8` on `[q, t]` (since a fold yields `a (j+1) > 1/17`, and a subsequent multiplication `a (j+1) ≤ 1/8` would give `a (j+2) = 4 * a (j+1) > 4/17`, contradiction), whence `a (t+1) = 1 - 4 * a t < 4/17 ⇒ 13/68 < a t < 4/17 ⇒ distInt (5 * 4^t * z) < 1/5`.
   - `base4FoldedLagHitWait_of_smoothBound` (`L629-668`): composes `base4LagHitWait_of_smoothBound` (cofactor 3, slope `1 + δ`) with `radixHitWait_of_radixApprox` on `5 * x` (cofactor 15, slope `1 + δ`, `δ = min (ε/4) 1`) to guarantee a `4/17` hit in `[p, t + 1]` with `t + 1 ≤ (1 + ε) * p + ((1 + δ)*C + D + 1)`. Independent stdin checks confirmed direct composition with `tendsto_hitCount_div_log` and `tendsto_proportional_window_hits`.

### 5. External Replay Composition Check (Read-Only on Hail)

| Check | Yu (`~/p60-ext-replay/yu`) | Krisman (`~/p60-ext-replay/krisman`) | Status |
|---|---|---|---|
| Git HEAD | `96ae451c6e9d88c68289832334c981ebd6b1bf74` | `7c531763a45e8d40ad13b902afd3579614e035c6` | Exact match |
| Tracked modifications (`git diff HEAD \| wc -c`) | `0` bytes (untracked Phase 60 scratch/logs only) | `0` bytes (untracked `Phase60KrismanAudit.lean` only) | Clean |
| Toolchain / Mathlib | `v4.36.0` / `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` | `v4.34.1` / `d13f23b723b8a846827a245b89c10fc7d3f11612` | Exact match |
| Archived log SHA-256 | `yu/phase60-pi-composition.log`: `3e7d956184bdd1b3e50a3654b5ab2dca28780ed79249415fd776a5225c79282b` (`Phase60PiComposition.lean`: `e0704f51...febc2`, bridge hash `798faad0...961c`) | `krisman-leanchecker.log`: `848f7826d990ae1d107276223fe40f820e202685de1e328838406aae18946485` | Exact match |
| Independent live stdin replay | Imported `Main` + freshly rebuilt `NormalityChecker.Phase60AllRadixDiscrepancy`; checked `SmoothBound Real.pi`, `tendsto_radix_gap_pi_of_smoothBound`, `tendsto_radix_gap_pi_affine_of_smoothBound`, and `base4FoldedLagHitWait_of_smoothBound`; exit `0` in `3.83 s`, `[propext, Classical.choice, Quot.sound]` | Imported `MuBLog.Final`; checked `MuBLog.theoremB` directly against verbatim `LogSmoothBound`; exit `0` in `5.06 s`, `[propext, Classical.choice, Quot.sound]` | PASS |

**Evidence-boundary separation:** [`notes/phase60/w3-lean-allradix-sol.md`](w3-lean-allradix-sol.md) accurately distinguishes:
- Repository Lean 4.36.0 kernel verification of the parameterized bridge (`NormalityChecker/Phase60AllRadixDiscrepancy.lean`, zero external dependencies, importing only `Phase56ClassicalRecurrence`);
- External Yu Lean 4.36.0 environment composition (`Main` + compiled bridge `.olean` on identical Lean 4.36.0 and Mathlib pins);
- External Krisman Lean 4.34.1 environment type-check and kernel replay (`MuBLog.theoremB : LogSmoothBound` on Lean 4.34.1 / Mathlib `d13f23b7...`, separate from the repo's 4.36.0 build).

### 6. Protected Repository Files Check

Verified zero modifications to `NormalityChecker.lean`, `Audit.lean`, `lake-manifest.json`, and `lean-toolchain` on both local Windows and Hail `~/phase38-full-gate` (`git diff HEAD` empty on both hosts; identical Git blob SHAs across hosts: `NormalityChecker.lean` `bd18c009...`, `Audit.lean` `e2b1952e...`, `lake-manifest.json` `879a27b4...`, `lean-toolchain` `00f84835...`).

---

## Verdict

**`Accept`** (0 Critical, 0 Major, 0 Minor, 2 Nit). `NormalityChecker/Phase60AllRadixDiscrepancy.lean` cleanly compiles and passes `leanchecker` on Hail with standard axioms only, faithfully formalizes the Phase 60 all-radix discrepancy bridge, rational-affine adapters, named-constant corollaries, counting/window theorems, and `4/17` folded wait theorem, and its verification receipt [`notes/phase60/w3-lean-allradix-sol.md`](w3-lean-allradix-sol.md) accurately records all hashes, declarations, and kernel-vs-external evidence boundaries. **Cross-provider AI review is not independent human peer review.**
