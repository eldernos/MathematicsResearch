# Phase 97 Package I · Independent Formal and Hail Lean 4.36 Audit

**Overall verdict — ACCEPT WITH MINOR NOTES.** `0` Blocker · `0` Major · `3` Minor.

Every theorem and definition in `NormalityChecker/Phase97Complexity.lean` and `NormalityChecker/Phase97DepthBounds.lean` compiles cleanly on `Hail` under Lean 4.36.0 (`-DwarningAsError=true` and `lake build --wfail`, zero warnings, zero errors), passes individual external kernel replay via `lake env leanchecker -v` (exit `0` on each module), and depends exclusively on the three standard Lean axioms `[propext, Classical.choice, Quot.sound]` across all `184` module constants (`0` `sorry` / `sorryAx`, `0` custom `axiom`, `0` `native_decide`, `0` `Lean.ofReduceBool`). Both modules drop cleanly into `NormalityLogSeries` (`476` modules across `7` acyclic units under `scripts/lean_units.py check`), repair `reviews/phase97/C-review.md` `m2` and `m5`, and match `notes/phase97/Formal/README.md` and `notes/phase97/Formal/Replay.md` across all `76` public source declarations and `46` indexed theorems without silent weakening or overstated scope. Three minor API-cohesion notes (`m1`–`m3`) are recorded below for future consolidation; none affects soundness or requires blocking integration.

| Component | Verdict | Blocker | Major | Minor | Decisive check |
| --- | --- | ---: | ---: | ---: | --- |
| `Phase97Complexity` | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 (`m2`) | Exact circular perturbation (including `N = 0` and negative `x`), `3/8` two-gap separation, `C-review` `m2` paired star wrap control, `(N + 1)`-bit codec bijection, `(1 / N + 2)`-query oracle search, and `C-review` `m5` monotone inactive stream padding |
| `Phase97DepthBounds` | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 2 (`m1`, `m3`) | Numeric cap vs. clock sandwich, four-scan lattice, non-vacuous underpowered-clock control (`3` vs. `⊤`), earlier-input persistent union, finite coordinate-erasure domination, FTC Bernoulli KL contraction `I(ε) ≤ r² I(ε/r)`, and unaligned integer/real mesh density transfer |
| `HailReplay` | **ACCEPT** | 0 | 0 | 0 | Disposable clean build (`8,284` jobs, `--wfail`), `-DwarningAsError=true` (`0` warnings), two `leanchecker -v` replays (both exit `0`), `Audit/NormalityLogSeries.lean` (`6,744` constants), exhaustive `184`-constant `collectAxioms` scan, `6`-theorem anti-vacuity challenge suite, and verified staging deletion + cache immutability |
| `DocsScope` | **ACCEPT** | 0 | 0 | 0 | Exact `76`-declaration correspondence in `Formal/README.md`, exact count and SHA-256 reproduction in `Formal/Replay.md`, explicit boundary separating finite/analytic Lean theorems from Turing bit-time accounting, sorted-integer surrogate equivalence, point selection, and conditional `P ≠ NP` hypotheses |

**Reviewed pins.** Worktree base and initial `HEAD`: `1f1f8744673eb5d0ceab6b8b1daf483fffe13f98`. Package I introduction commit: `5eb828d245163e8619382e07979a64890582e1dc` (five owned files added, `1,203` insertions, zero shared files touched; recorded Package I builder base in `Replay.md:3`: `e6a3fe1a828b197e4335cd75298e80ff6d5e1794`).

**Evidence and review boundary.** **Kernel-verified** applies strictly to the Lean 4.36 implications under their explicit hypotheses. Surrounding applications in Packages A, B, and D remain **Lean-supported paper proofs**; Package C's complexity-class implication remains **Conditional**; executable checks in `Replay.md` and `verify.py` scripts are **Finite certificates** covering tested finite inputs only; unconditional complexity-class separations and fixed-base normality of classical constants remain **Open**. All 50 `BC-01`…`BC-50` and 27 `BF` benchmark statuses are unchanged. Cross-model review and automated kernel replay are not independent human peer review.

---

## Minor Findings and Resolution Tests

**`m1` · Minor (`NormalityChecker/Phase97DepthBounds.lean:221, 314–316` vs. `NormalityChecker/Phase94FourierLower.lean:1389–1394`) — Local redefinition of binary relative entropy and `I(d)` without a bridge lemma to `Phase94Fourier.{bernoulliKL, bernoulliRateI}`.**
`Phase97Depth.kl` and `Phase97Depth.I` define $D_{\mathrm{KL}}(q \Vert p)$ and $I(d) = \inf_{0 < p < 1 - d} D_{\mathrm{KL}}(p + d \Vert p)$ locally, although `Phase94Fourier.bernoulliKL` and `Phase94Fourier.bernoulliRateI` (used upstream by `Phase96Cost.binaryRateA` in `Phase96DescriptionCost.lean:990`) are already transitively imported via `Phase96DescriptionCost`. In our independent Hail challenge suite (`§3.3` below), we verified in the Lean kernel that `kl q p = bernoulliKL q p` holds by `rfl` and `∀ d : ℝ, Phase97Depth.I d = Phase94Fourier.bernoulliRateI d` holds unconditionally for all `d : ℝ`, yielding `(1 / 8 : ℝ) ≤ I (1 / 4)` via `Phase94Fourier.two_mul_sq_le_bernoulliKL`. There is zero mathematical divergence.
* *Resolution test (optional consolidation):* Export a 3-line bridge `theorem I_eq_bernoulliRateI (d : ℝ) : I d = Phase94Fourier.bernoulliRateI d` (or alias `kl` to `bernoulliKL`) when downstream Lean proofs combine `I_dilate` / `I_ratio_monotone` with `binaryRateA`, `convexOn_bernoulliRateI`, or `continuousOn_bernoulliRateI`.

**`m2` · Minor (`NormalityChecker/Phase97Complexity.lean:448–480` and `notes/phase97/Formal/README.md:3–7, 42, 44`) — Two small API-ergonomics omissions (`search_two_gap` minimality conjunct and `decideTuple` positive well-formed reduction).**
1. `Formal/README.md:3–7` accurately summarizes the module's combined result that under a $> 1/2$ true extreme failure and quadratic precision $N(N - 1) + 5$, prefix search with an exact $3/8$ oracle returns the **least base passing that approximate test**, with true extreme discrepancy $> 5/16$ in $N + 2$ queries. In `Phase97Complexity.lean`, the bundled theorem `search_two_gap` (`lines 448–466`) outputs `(prefixSearchFromOracle N oracle).1 = some b`, `AcceptsTwoGap N b xHat`, `5 / 16 < radixDiscrepancy b x N`, and query count `N + 2`, leaving the minimality conjunct `∀ a, AcceptsTwoGap N a xHat → b ≤ a` to a two-line combination with `prefixSearchFromOracle_spec_and_least_winner` (`lines 405–444`) and `hp`.
2. `decideTuple` (`lines 469–472`) is paired with its malformed-input rejection theorem `decideTuple_reject` (`lines 474–480`), without a companion positive-parse lemma `1 ≤ N → z.length ≤ N + 1 → decideTuple pred (List.replicate N true ++ false :: z) = prefixCompletionDecider N (pred N) z` (upstream `stripUnaryOnes_replicate_append` at `Phase96SlotScheduler.lean:239` is `private`). Non-triviality of `stripUnaryOnes` is already kernel-verified by `parseSlotWord_slotWord` (`Phase96SlotScheduler.lean:292`) and confirmed directly on `decideTuple` in our Hail challenge suite.
* *Resolution test (optional ergonomics):* When extending the tuple or search API, add `∀ a, AcceptsTwoGap N a xHat → b ≤ a` directly to `search_two_gap` and expose the 4-line inductive positive equation for `decideTuple` on `List.replicate N true ++ false :: z`.

**`m3` · Minor (`NormalityChecker/Phase97DepthBounds.lean:166–183` vs. `notes/phase97/ThreeRates/README.md:94–100, 136–139, 322–329`) — `persistent_failure_mem` leaves the witnessing horizon existential inside `IsPersistentExtremeFailure`.**
`persistent_failure_mem` (`lines 179–183`) takes an external upper index `N ≥ m` (`1 ≤ m`) and proves `∃ b ∈ persistentOutputs U t B N (fun _ => L), IsPersistentExtremeFailure x m ε b` (matching `Formal/README.md:59` verbatim). When charging persistent errors at the *witnessing* observation length `M ≥ m` as in `ThreeRates/README.md` §§3 and 10, one instead unpacks `IsPersistentExtremeFailure x m ε b` (`∃ M ≥ m, ε < radixDiscrepancy b x M`) first and applies membership in `persistentOutputs U t B M L` at horizon `M` (whenever `L ≤ L m`), yielding `IsExtremeFailure x M ε b`. Both facts follow immediately from `cappedTimedDescCost_le_iff` (`lines 104–124`).
* *Resolution test (optional ergonomics):* Add a companion corollary extracting `∃ M ≥ m, ∃ b ∈ persistentOutputs U t B M L, IsExtremeFailure x M ε b` under `1 ≤ m` and `cappedTimedDescCost U t B .PE x m ε ≤ (L m : ℕ∞)`.

---

## 1. Base Pin, Build-Unit Acyclicity, and Repository Hygiene

1. **Exact base and file-ownership audit:**
   - Verified `HEAD == 1f1f8744673eb5d0ceab6b8b1daf483fffe13f98`. Commit `5eb828d245163e8619382e07979a64890582e1dc` introduced solely the five allocated Package I paths (`NormalityChecker/Phase97Complexity.lean`, `NormalityChecker/Phase97DepthBounds.lean`, `notes/phase97/Formal/.gitattributes`, `notes/phase97/Formal/README.md`, `notes/phase97/Formal/Replay.md`), with zero modifications to `lakefile.toml`, `Audit.lean`, `docs/data/lean-units.toml`, `NormalityChecker.lean`, `NormalityLogSeries.lean`, or any prior Lean module.
   - All five Git blobs at `1f1f8744673eb5d0ceab6b8b1daf483fffe13f98` contain **`0` CR bytes** (`\r`, byte `0x0D`) and **`0` local, host, user, worktree, or private filesystem paths**:

| Owned Package I File | Git Blob SHA-1 | LF Bytes | Blob CR Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| `NormalityChecker/Phase97Complexity.lean` | `c0e28b9d582f8148b067d579dbcfab5bd58f441c` | 26,555 | 0 | `cbc4e43405563272b7dfde57d2d87a5ecbe435e349542009579292886c78b598` |
| `NormalityChecker/Phase97DepthBounds.lean` | `0660f5b1da94ad8c570b10d47c64efa2b9314e1e` | 19,312 | 0 | `f400a8815af01e7ff1abb51f17422ab5a2d43f091dad977b578aadc3ebe816a5` |
| `notes/phase97/Formal/.gitattributes` | `6313b56c57848efce05faa7aa7e901ccfc2886ea` | 19 | 0 | `d60f352d0db1404c70afb4bb8b2ca3fd1c610572aa40720e8a0b7baa7885418c` |
| `notes/phase97/Formal/README.md` | `8b5eedc59013aadd0f5d2bed9b049625b21470cd` | 12,442 | 0 | `4ca98b7768043fb0070fa0cae36c783675d231679d40bd27f0f8d8695a5d09eb` |
| `notes/phase97/Formal/Replay.md` | `60dcf53e357ccf533076012cc19947d86e0af302` | 7,639 | 0 | `935726a67efd1bfd40819b98bd15e308d89142f3e5a3921b854a9773f2b20a18` |

   Both Lean file digests match `Replay.md:21–22` byte-for-byte, and all five digests reproduced identically locally and on `Hail`.

2. **Import graph and `NormalityLogSeries` acyclicity:**
   - `NormalityChecker.Phase97Complexity` imports only `NormalityChecker.Phase96DescriptionCost` (`NormalityLogSeries`).
   - `NormalityChecker.Phase97DepthBounds` imports only `NormalityChecker.Phase96DescriptionCost`, `Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus`, and `Mathlib.Analysis.SpecialFunctions.Log.Deriv`.
   - Neither module imports the other or any unit entry module. Adding `"Phase97Complexity"` and `"Phase97DepthBounds"` to `NormalityLogSeries` inside the disposable `Hail` staging directory and running `python3 -B scripts/lean_units.py sync` followed by `python3 -B scripts/lean_units.py check` and `graph` succeeded with zero errors: **`476` modules across `7` acyclic units** (`NormalityLogSeries`: `85` modules, `24` imports of `NormalityCore`, `0` cross-unit violations), and regenerated `lakefile.toml`, `NormalityLogSeries.lean`, and `Audit/NormalityLogSeries.lean` cleanly.

---

## 2. Independent Hail Lean 4.36 Verification

All builds, kernel replays, unit audits, and axiom/declaration inspections were executed remotely on `Hail` (Linux x86-64, Lean `4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, Lake `5.0.0-src+611c117`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`; WSL was never used). An exact raw-blob `git -c core.autocrlf=false archive` of `1f1f8744673eb5d0ceab6b8b1daf483fffe13f98` was unpacked into a fresh PID-isolated disposable staging directory `$STAGE`, with `lean-toolchain` and `lake-manifest.json` verified byte-identical to the read-only Phase 92 dependency cache `$CACHE`, read-only `.lake/packages` hardlinked (`cp -al`) and `.lake/build` + `.lake/config` isolated so `$CACHE` could not be mutated, and `0` pre-existing `Phase97*` build artifacts present prior to compilation.

1. **Clean compilation and fatal-warning verification:**
   - `lake build --wfail NormalityChecker.Phase97Complexity NormalityChecker.Phase97DepthBounds NormalityLogSeries` built `Phase93RangeCore` through `Phase97DepthBounds` (`5.2 s`), `Phase97Complexity` (`7.8 s`), and `NormalityLogSeries` (`4.2 s`) from scratch (**`8,284` jobs**, `194.83 s` wall time, exit `0`, `0` warnings, `0` errors).
   - Direct source elaborations `lake env lean -DwarningAsError=true NormalityChecker/Phase97Complexity.lean` (`8.18 s`) and `lake env lean -DwarningAsError=true NormalityChecker/Phase97DepthBounds.lean` (`5.19 s`) both exited `0` with empty diagnostic output.

2. **Independent `leanchecker -v` kernel replay:**
   - `lake env leanchecker -v NormalityChecker.Phase97Complexity` printed `replaying NormalityChecker.Phase97Complexity` and exited `0` (`9.19 s`).
   - `lake env leanchecker -v NormalityChecker.Phase97DepthBounds` printed `replaying NormalityChecker.Phase97DepthBounds` and exited `0` (`8.94 s`).

3. **Exhaustive `Lean.collectAxioms` and declaration-count audit:**
   - Source scans confirmed `0` occurrences of `sorry`, `sorryAx`, `admit`, `axiom`, `unsafe`, `partial def`, `implemented_by`, `extern`, `native_decide`, `ofReduceBool`, or `trustCompiler` in either module.
   - Running the generated unit audit `lake env lean -DwarningAsError=true Audit/NormalityLogSeries.lean` passed across all **`6,744` constants in `85` modules** of `NormalityLogSeries`.
   - Our independent `IndependentAudit.lean` inspected every constant in `env.header.moduleData[idx].constNames` of both modules before applying any visibility filter (noting Lean 4.36's standard code-generator runtime helper `Scan.ctorIdx._impl` on the 4-constructor `inductive Scan`, which uses `0` axioms and is never referenced by kernel proofs), verifying zero custom `.axiomInfo` constants, zero unexpected axioms, and exact reproduction of every count in `notes/phase97/Formal/Replay.md:8–11`:

| Module | Source public | Indexed theorems | Visible public | Private source | Generated | Total audited | `0` axioms | `[propext]` | `[propext, Quot.sound]` | `[propext, Quot.sound, Classical.choice]` | Forbidden / extra axioms |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Phase97Complexity` | 33 | 18 | 40 | 10 | 62 | 105 | 12 | 20 | 22 | 51 | 0 |
| `Phase97DepthBounds` | 43 | 28 | 63 | 0 | 36 | 79 | 27 | 1 | 6 | 45 | 0 |
| **Total** | **76** | **46** | **103** | **10** | **98** | **184** | **39** | **21** | **28** | **96** | **0** |

4. **Cleanup and cache-immutability confirmation:**
   - After verification, `$STAGE` and the temporary upload archive were deleted and verified absent (`test ! -e "$STAGE" && test ! -L "$STAGE"` plus a separate SSH check confirming zero remaining staging or temporary paths on `Hail`).
   - A full recursive relative-path, inode, link-count, byte-size, and timestamp SHA-256 digest over `$CACHE` was recorded before staging and after cleanup; both digests equaled `e93cab4837e58073963d62ba404fe07bbfa790c29127e9ecaf727f4f03d50959`, confirming zero modifications to `$CACHE`.

---

## 3. Mathematical and Anti-Vacuity Audit of Theorem Statements

### 3.1 Module 1 — `NormalityChecker/Phase97Complexity.lean` (`lines 1–568`)

1. **Circular distance, perturbation geometry, and `N = 0` / negative-`x` / wrap-around behavior (`lines 17–153`):**
   - `circleDist u v = min (Int.fract (u - v)) (1 - Int.fract (u - v))` (`line 17`) equals $\min_{k \in \mathbb{Z}} |u - v - k|$ for **all** `u, v : ℝ` (not merely `[0, 1)`), and `circleDist_fract_le` (`lines 30–42`) proves `circleDist (Int.fract u) (Int.fract v) ≤ |u - v|` unconditionally, including when `u` and `v` have opposite signs and wrap across `0 ≡ 1`.
   - `abs_seqDiscrepancy_sub_le_two_mul_of_circleDist` (`lines 98–113`) splits `N = 0` (`lines 103–104`, where empty empirical frequencies vanish identically so `seqDiscrepancy u 0 = seqDiscrepancy v 0 = 1` and `|1 - 1| = 0 ≤ 2 * δ`) before invoking `Phase93Range.seqDiscrepancy_eq_sSup_arcExcess` for `1 ≤ N`, directly resolving the `N = 0` boundary flagged in `reviews/phase97/C-review.md` `m5`. In `perturb_le` (`lines 57–96`), the full-circle wrap branch `1 < l + 2 * δ` uses `arcFrequency ≤ 1` and `0 ≤ seqDiscrepancy v N`, while `l + 2 * δ ≤ 1` shifts the arc start to `Int.fract (s - δ)` and preserves strict right-endpoint half-openness.
   - `twoGapPrecision N = N * (N - 1) + 5` (`line 115`), `twoGap_sample_error_and_circleDist_le` (`lines 117–131`), `AcceptsTwoGap` (`lines 133–134`), and `twoGap_perturbation_and_separation` (`lines 136–153`) hold for all `N, b : ℕ` with `b ≤ 2 ^ N` and arbitrary `x, xHat : ℝ` (negative `x` included, because `shift b x i = Int.fract (b^i * x) ∈ [0, 1)`). At `N = 0`, `2 ^ 0 = 1` leaves no `2 ≤ b ≤ 1`, so `AcceptsTwoGap 0 b xHat` is cleanly `False`. At `N ≥ 1`, `b^i ≤ 2^(N(N-1))` for all `0 ≤ i < N` (including `i = 0` and `N = 1`, where `twoGapPrecision 1 = 5`), giving sample movement `≤ 1/32`, extreme discrepancy shift `≤ 1/16`, completeness (`> 1/2 ⇒ > 7/16 > 3/8`), soundness (`AcceptsTwoGap ⇒ > 5/16 > 1/4`), and contrapositive rejection (`≤ 1/4 ⇒ ≤ 5/16` and `¬ AcceptsTwoGap`, with strict `3/8` tie rejection).
   - **Paired star cut-instability control (`lines 157–221`):** `seqStar`, `seqStar_shift`, `triple`, and `wrap_control` align the two 3-tuples in matched index order `(1/3, 1/3, 63/64)` and `(1/3, 1/3, 1/64)` (repairing `reviews/phase97/C-review.md` `m2`), proving pairwise `circleDist ≤ 1/32`, `seqStar = 1/3` vs. `2/3` (`|ΔD_3^*| = 1/3`, via anchored cuts approaching `1/3` from above), and `|ΔD_3| ≤ 1/16`.

2. **Fixed-width `(N + 1)`-bit codec, prefix oracle search, and tuple syntax (`lines 225–480`):**
   - `padBits`, `decodePaddedBase`, `decode_reject_iff`, `padBits_spec`, and `decodePaddedBase_iff` (`lines 225–286`) prove an exact partial bijection between `(N + 1)`-bit binary words and `[2, 2^N]`, rejecting wrong lengths, `0`, `1`, and integers `> 2^N` while retaining the top endpoint `b = 2^N` (`bitLen (2^N) = N + 1`).
   - `prefixCompletionDecider`, `Winner`, and `prefixCompletionDecider_iff` (`lines 288–303`) specify exact prefix completability over `programsOfLen (N + 1 - z.length)`.
   - `extendPrefixWithLog` and `prefixSearchFromOracle` (`lines 306–318`) query `[]` first (`1` call, returning `(none, [[]])` immediately on `false`) and otherwise query `z ++ [false]` across `N + 1` levels (`N + 2` total calls, every logged query having length `≤ N + 1` for **any** `oracle` by `prefixSearchFromOracle_query_bounds`, `lines 337–343`, and passing the final candidate through `decodePaddedBase N` so even an inconsistent oracle cannot emit an out-of-range integer).
   - `prefixSearchFromOracle_spec_and_least_winner` (`lines 405–444`) and `search_two_gap` (`lines 448–466`) establish exact emptiness characterization, least-winner optimality (via `zero_before_one` at the first differing MSB), and end-to-end two-gap soundness from any true `> 1/2` base in `[2, 2^N]` (see `m2` for the unbundled minimality conjunct).
   - `decideTuple` and `decideTuple_reject` (`lines 469–480`) reuse `Phase96Cost.stripUnaryOnes` on `1^N 0 z` and reject missing `0` delimiters, `N = 0`, and `z.length > N + 1`.
   - **Comparison with `notes/phase97/Complexity/README.md` §4:** Package I implements both options of `docs/phase97-dispatch.md` §I.1 (the two-gap perturbation/rank chain and the explicit `(N + 2)`-query prefix-completion search) while parameterizing over an abstract `pred : ℕ → Bool` rather than formalizing C §4.1's `mergeSort` integer-oscillation verifier `execTwoGapAccept`. `Formal/README.md:48` discloses this boundary explicitly, with zero overclaiming of polynomial bit time or `P ≠ NP`.

3. **Repaired finite-stream padding and trial-index deadline (`lines 484–568`):**
   - `entry`, `ValidList`, `paddedRequests`, `paddedRequests_sparse`, and `padding_inactive` (`lines 484–537`) implement the exact `reviews/phase97/C-review.md` `m5` repair: for `1 ≤ u ≤ xs.length`, `paddedRequests xs u = (s_u, b_u - 1)` (`2 ≤ b_u ⇒ 1 ≤ t_u`), and for `u > xs.length`, `paddedRequests xs u = (S + 4 * (u - xs.length), 1)` where `S = (entry xs xs.length).1` (`S = 0` when `xs = []`). Because `S` is even and `S ≥ 4 * xs.length`, padded slots remain even, strictly increasing (even after large slots such as `S = 16` at `u = 1`), `≥ 4 * u ≥ 4`, and globally inactive (`2 * 1 = 2 < 4 ≤ s_u`).
   - `extremeTrialIndex_streamLocalPerm_le_of_acceptsTwoGap` (`lines 539–548`) and `search_list_rank` (`lines 550–566`) connect accepted two-gap searches directly to `Phase96Cost.streamLocalPerm_master` clause 7 and `Phase95Order.extremeTrialIndex` at tolerance `1/4`, allowing repeated target bases across horizons and requiring only predicate soundness `Winner N pred b → 3 / 8 < radixDiscrepancy b xHat N` in `search_list_rank`.

### 3.2 Module 2 — `NormalityChecker/Phase97DepthBounds.lean` (`lines 1–418`)

1. **Separated numeric caps and clocks, monotonicity lattice, and underpowered-clock control (`lines 18–162`):**
   - `Scan`, `fails`, `bit_cap_iff`, `cappedFailure`, `cappedPlainDescCost`, and `cappedTimedDescCost` (`lines 18–49`) model numeric base caps `b ≤ B N` independently of step clocks `t N`, with `bit_cap_iff` (`lines 30–40`) translating `k`-bit paper budgets (`bitLen b ≤ k ↔ b ≤ 2 ^ k - 1` for `2 ≤ b`, valid down to `k = 0, 1` where both sides are `False`).
   - `constrained_sandwich`, `cappedTimedDescCost_antitone_clock`, `antitone_cap`, `capped_mono_eps`, `FourBounds`, `capped_four_scans`, `cappedTimedDescCost_le_iff`, and `capped_literal` (`lines 51–130`) verify all monotonicity, four-scan lattice (`PE ≤ E ≤ S`, `PE ≤ PS ≤ S`), finite-run witness, and literal-branch upper inequalities of `notes/phase97/Depth/README.md` §6 items 1–2.
   - `insufficient_time` (`lines 133–141`) proves that under `ChargesOutputBits U` (`bitLen r.base ≤ r.steps`), if every failing base `2 ≤ b ≤ B N` has `t N < bitLen b`, then `cappedTimedDescCost U t B scan x N ε = ⊤` across **all** programs (literal or non-literal; when `B N = 2^k - 1` already excludes all failing bit lengths, the premise holds vacuously and the cost is likewise `⊤`).
   - **Non-vacuity of `underpowered_control` (`lines 143–162`):** At `x = 0, N = 1, ε = 1/2, B = 2` on `referenceLiteralMachine`, base `2` genuinely fails (`D_1(0; 2) = 1 > 1/2`), `plainDescCost` and `cappedPlainDescCost` are finite and `≤ 3` (in fact `= 3`, realized by `[false, true, false]`), `t = 1 < bitLen 2 = 2` forces `cappedTimedDescCost = ⊤`, and `t = 4` restores `≤ 3` (`= 3`).

2. **Persistent earlier-input union and finite coordinate-erasure domination (`lines 166–215`):**
   - `persistentOutputs`, `persistentOutputs_card`, `persistentOutputs_uniform`, and `persistent_failure_mem` (`lines 166–183`) bound `⋃_{1 ≤ m ≤ N} {b ∈ timedOutputs U (t m) m (L m) : b ≤ B m}` by `∑_{m=1}^N (2^(L m + 1) - 1)` and `N * (2^(L + 1) - 1)` without assuming clock or cap monotonicity in the input horizon (see `m3` regarding extraction of the witnessing horizon `M ≥ m`).
   - `clearBits`, `prefix_domination`, and `schedule_domination` (`lines 187–215`) inject `{v : Fin P → Bool | clearBits W v ∈ E}` into `(↥W → Bool) × E` via `v ↦ (v|_W, clearBits W v)`, proving preimage cardinality `≤ 2^|W| · |E|` and schedule sum `≤ |s| · 2^H · |E|`, matching `notes/phase97/ThreeRates/README.md` §2 Eq. (1) and §10 verbatim.

3. **Bernoulli relative-entropy integral, segment contraction, and mesh density transfer (`lines 221–418`):**
   - `kl`, `segment`, `contract`, `kernel`, `segment_mem`, `kernel_integrable`, and `kl_integral` (`lines 221–276`) prove $D_{\mathrm{KL}}(q \Vert p) = \int_0^1 \frac{(1 - t)(q - p)^2}{z(t)(1 - z(t))}\,dt$ for $0 < p < q < 1$ via Mathlib's FTC (`intervalIntegral.integral_eq_sub_of_hasDerivAt`) applied to $F(t) = q \ln z(t) + (1 - q) \ln(1 - z(t))$.
   - `contract_mem`, `contract_segment`, `contract_variance`, and `kl_contract` (`lines 278–312`) verify $C_r(z)(1 - C_r(z)) - z(1 - z) = (1 - r^2)(z - 1/2)^2 \ge 0$ and $D_{\mathrm{KL}}(C_r(q) \Vert C_r(p)) \le r^2 D_{\mathrm{KL}}(q \Vert p)$ for $0 < r \le 1$ and $0 < p < q < 1$.
   - `values`, `I`, `values_bddBelow`, `I_contract`, `I_dilate`, and `I_ratio_monotone` (`lines 314–359`) check both nonemptiness (via midpoint $p = (1 - d)/2 \in (0, 1 - d)$) and `BddBelow` (lower bound `0` from `kl_integral`) at every `csInf` step—avoiding Mathlib's `sInf ∅ = 0` junk value—and prove $I(rd) \le r^2 I(d)$, $I(\epsilon) \le r^2 I(\epsilon / r)$ ($0 < \epsilon < r \le 1$), and weak monotonicity of $d \mapsto I(d)/d^2$ on $(0, 1)$ with **zero circular premises**, matching `notes/phase97/PrefixGame/README.md` §2 Eq. (2) and §7 Target 1.
   - `meshHits`, `meshHits_bound`, and `meshHits_density` (`lines 365–416`) inject `{k ∈ [jPG, (j+1)PG) : k % (QG) ∈ S}` into `range (P / Q + 1) ×ˢ S` via `k ↦ ((k - jPG) / (QG), k % (QG))` using `Nat.ModEq.add_left_cancel`, proving `Q * n ≤ (P + Q) * S.card` (`0 < Q`, `0 < G`, arbitrary `P, j : ℕ` and arbitrary `S : Finset ℕ`) and `(n : ℝ) / (P * G) ≤ (1 + Q / P) * S.card / (Q * G)` (`0 < P`), matching `PrefixGame/README.md` §3 Eq. (3) and §7 Target 2 without requiring period alignment of `jPG` or `S ⊆ range (QG)`.

### 3.3 Independent Kernel Anti-Vacuity Challenge Suite (`ChallengeTests.lean` on `Hail`)

In addition to auditing the source proofs, we elaborated an independent 6-theorem test file `ChallengeTests.lean` on `Hail` under `lake env lean -DwarningAsError=true` (`exit 0`, zero `native_decide`):

1. **`kl_eq_bernoulliKL` & `I_eq_bernoulliRateI`:** Verified `Phase97Depth.kl = Phase94Fourier.bernoulliKL` (`rfl`) and `∀ d : ℝ, Phase97Depth.I d = Phase94Fourier.bernoulliRateI d`.
2. **`I_quarter_pos_and_dilate_nonvacuous`:** Proved `(1 / 8 : ℝ) ≤ I (1 / 4) ∧ I (1 / 4) ≤ (1 / 2 : ℝ) ^ 2 * I (1 / 2)`, confirming strict positivity and non-vacuity of `I_dilate`.
3. **`negative_x_wrap_search_two_gap`:** Instantiated `search_two_gap` at `N = 1` on opposite-sign inputs `x = -1/128` (`shift 2 x 0 = 127/128`) and `xHat = 1/128` straddling `0 ≡ 1` (`|x - xHat| = 1/64 ≤ 2^(-5)`), verifying `(prefixSearchFromOracle 1 oracle).1 = some 2`, `AcceptsTwoGap 1 2 xHat`, `5/16 < radixDiscrepancy 2 x 1`, least-winner minimality `∀ a, AcceptsTwoGap 1 a xHat → 2 ≤ a`, and query log length `3`.
4. **`empty_and_duplicate_validList_controls`:** Instantiated `ValidList []`, `padding_inactive` on `[]`, duplicate-target `ValidList [(16, 2), (20, 2)]` (`paddedRequests ... 3 = (24, 1)`), four malformed `decideTuple` rejections (`[]`, `[true, true]`, `[false]`, oversized `[true, false, false, false, false]`), and positive `decideTuple` acceptance on `[true, false]`.
5. **`underpowered_exact_and_gap_controls`:** Proved exact equality `plainDescCost referenceLiteralMachine (IsExtremeFailure 0 1 (1 / 2)) 1 = 3` and constructed `fastTwoStepMachine` (`[] ↦ ⟨2, 2⟩`, satisfying `ChargesOutputBits`) separating the output-speed impossibility regime `t = 1` (`cappedTimedDescCost = ⊤`) from the 2-step literal-overhead gap `t = 2` (`fastTwoStepMachine` cost `= 0` vs. `referenceLiteralMachine` cost `= ⊤`, verifying `Depth/README.md` §6 item 3).
6. **`replay_examples_kernel_verified`:** Re-verified all six `#eval` expressions of `notes/phase97/Formal/Replay.md:112–126` as kernel theorems via `decide`.

---

## 4. Documentation and Scope Audit (`notes/phase97/Formal/README.md` & `Replay.md`)

- **Complete theorem-to-text correspondence:** Every one of the `76` public source declarations (`33` in `Phase97Complexity.lean`, `43` in `Phase97DepthBounds.lean`) appears by exact identifier in the correspondence tables of `Formal/README.md` (`lines 37–46`, `54–60`, `67–70`), with accurate hypotheses and conclusions (including `N = 0` empty-frequency agreement, matched-order `(1/3, 1/3, 63/64)` vs. `(1/3, 1/3, 1/64)` star cuts from above, strict `3/8` tie rejection, one-based `ValidList` padding `(S + 4(u - R), 1)`, numeric base cap `2^k - 1` translation, weak monotonicity `MonotoneOn` of `I(d)/d^2`, and arbitrary-offset `meshHits_bound`).
- **Markdown and link integrity:** Zero unescaped vertical bars `|` appear inside Markdown table cells (avoiding Phase 96 `H5` table-cell truncation), and all relative links and section anchors in `Formal/README.md` and `Formal/Replay.md` resolve cleanly.
- **Honest scope and peer-review disclaimers:** `Formal/README.md` (`lines 11–18, 25, 48, 62, 71`) and `Formal/Replay.md` (`lines 3, 143`) strictly separate **Kernel-verified** Lean statements from **Lean-supported paper proofs** (Packages A, B, D), **Conditional** complexity implications (Package C), and **Finite certificates** (`Examples.lean`), explicitly noting that C §4.1's sorted-integer surrogate equivalence, Turing bit-time bounds, point constructions, measurable-event density transfers, strict ratio increase of `I(d)/d^2`, and permanent J2 unit/manifest registration lie outside Package I, and explicitly stating in both files that automated replay and cross-model review are not independent human peer review.
