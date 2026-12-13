# Phase 65 R3-Lean-DecimalEffective-Neon Referee Report

**Verdict — Accept.** Critical 0 · Major 0 · Minor 0 · Nit 2.

- **Reviewer role:** R3-Lean-DecimalEffective-Neon (Antigravity Gemini 4 Neon, cross-provider read-only Hail Lean 4 audit).
- **Branch & base commit:** `research/phase-65-classical-repetitions` at `250deacac3e2a771e6ea40e00ef4a8fb92737f57`.
- **Audited targets (strictly read-only):**
  - [`NormalityChecker/Phase65DecimalEulerEffective.lean`](../../NormalityChecker/Phase65DecimalEulerEffective.lean) (SHA-256 `edb2eddf75ab579f4ec29a26010c030ef28064fcd6562c0a6053bb34966c148e`, 40,285 bytes, 809 lines, 0 CR bytes, no BOM, trailing LF).
  - [`notes/phase65/w3-lean-decimal-effective-sol.md`](w3-lean-decimal-effective-sol.md) (SHA-256 `8f3cc99b6fa4993781caace3e65f9c094520a5b945de6bbd50f3e65a69fc200d`, 36,093 bytes, 513 lines, 0 CR bytes, no BOM, trailing LF).
- **Reference context:** [`notes/phase65/w1-e1-decimal-effective-opus.md`](w1-e1-decimal-effective-opus.md), [`notes/phase65/r1-e1-decimal-effective-review-sol.md`](r1-e1-decimal-effective-review-sol.md), and upstream Lean sources (`Basic.lean`, `SimpleNormalityKernel.lean`, `ConvergenceDynamics.lean`, `GlobalArithmeticBounds.lean`, `ClassicalDigitObstructions.lean`, `ComplementaryRadixBounds.lean`, `Phase64DecimalEuler.lean`).
- **Evidence & review disclosure:** All 34 public source theorems, 4 public definitions, and 7 generated equational theorems in `NormalityChecker.Phase65DecimalEulerEffective` are **Kernel-verified** in Lean 4.36.0 on Hail (replayed by standalone `leanchecker` and re-elaborated read-only from raw source via `--stdin`). **Cross-provider AI review is internal review and is not independent human peer review.**
- **Benchmark scope:** No change to [`BC-16`](../../docs/benchmarks/classical-constants.toml#L397). The formalized theorems concern adjacent decimal digit changes and a restricted-denominator Diophantine floor `(9·10^n)‖9·10^n e‖ > 418/5`; normality, simple normality, disjunctivity, discrepancy, and digit frequencies of *e* remain **Open**.

---

## 1. Findings Summary and Actionable Fixes

Counts: **Critical 0 / Major 0 / Minor 0 / Nit 2**.

| ID | Severity | Locator | Finding | Actionable Fix |
|---|---|---|---|---|
| N1 | Nit | [`Phase65DecimalEulerEffective.lean:5–8`](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L5-L8) | Line 8 (`import all NormalityChecker.GlobalArithmeticBounds`) does not access any `private` declaration from `GlobalArithmeticBounds` (`padeDenominator`, `padeDenominator_pos`, and `padeDenominator_odd` are all public and already transitively imported via `Phase64DecimalEuler`). The other three `import all` directives (`Phase64DecimalEuler`, `ComplementaryRadixBounds`, `ClassicalDigitObstructions`) genuinely pull private upstream helpers (`form`, `noCoincidence`, `coordinates`, `repeatedBound`, `padePrevious_step`, `pade_general_scale`, `pade_numerator_odd`, `pade_index_bound`, `distInt_eq_abs_integer`, `padeDenominator_step`, `padeDenominator_mono`), leaving all public signatures in `Phase65DecimalEulerEffective` 100% public-only but coupling proofs to private upstream names (matching Phase 64 R3 note N1). | Optional Wave IV cleanup: drop `import all NormalityChecker.GlobalArithmeticBounds` (keep the three used `import all` imports while Phase 64 files remain frozen; if upstream wrappers are later added, switch to ordinary imports). No mathematical or soundness impact. |
| N2 | Nit | [`w3-lean-decimal-effective-sol.md:3,126–214`](w3-lean-decimal-effective-sol.md#L126-L214) | The Wave III verification receipt accurately inventories and `#print axioms`-audits all 41 public theorems (`34` source + `7` generated equational theorems), which transitively covers the four public definitions (`latticeProfile`, `taylorNum`, `affineComp`, `digitCert`) through their `.eq_*` lemmas, but does not directly list `#check` / `#print axioms` on the four public definitions themselves. (Our independent Hail audit verified all 4 public definitions, both `.match_1` helpers, and all 157 module constants directly with zero disallowed axioms.) | When wiring `NormalityChecker.Phase65DecimalEulerEffective` into `NormalityChecker.lean` and `Audit.lean` during Wave IV integration, include `#print axioms` entries for the 4 public definitions alongside the 34 public source theorems, matching the Phase 64 convention in `Audit.lean`. |

---

## 2. Hash, Git State, and Source Hygiene Audit

### 2.1 Local and Hail byte identity

| Check | Local (`C:\Users\chaos\MathematicsResearch`) | Hail (`~/phase38-full-gate`) | Expected | Status |
|---|---|---|---|---|
| Git HEAD | `250deacac3e2a771e6ea40e00ef4a8fb92737f57` (`research/phase-65-classical-repetitions`) | `250deacac3e2a771e6ea40e00ef4a8fb92737f57` (detached `HEAD`) | `250deacac3e2a771e6ea40e00ef4a8fb92737f57` | PASS |
| Tracked files modified | 0 (`git status --short` lists untracked Phase 65 files only) | 0 (`?? NormalityChecker/Phase65DecimalEulerEffective.lean` only; `git diff --stat` empty) | 0 tracked changes | PASS |
| SHA-256 (`Phase65DecimalEulerEffective.lean`) | `edb2eddf75ab579f4ec29a26010c030ef28064fcd6562c0a6053bb34966c148e` | `edb2eddf75ab579f4ec29a26010c030ef28064fcd6562c0a6053bb34966c148e` | `edb2eddf75ab579f4ec29a26010c030ef28064fcd6562c0a6053bb34966c148e` | PASS (exact match) |
| Byte length | 40,285 | 40,285 | 40,285 | PASS |
| Line count / LF / CR / BOM | 809 lines, 809 LF, 0 CR, no BOM, ends with LF | 809 lines, 809 LF, 0 CR, no BOM, ends with LF | 809 lines, 0 CR | PASS |

All four relative Markdown links in `notes/phase65/w3-lean-decimal-effective-sol.md` (`../../docs/benchmarks/classical-constants.toml#L397`, `w1-e1-decimal-effective-opus.md`, `r1-e1-decimal-effective-review-sol.md`, `../../NormalityChecker/Phase65DecimalEulerEffective.lean`) resolve to existing repository targets, and line 397 of `docs/benchmarks/classical-constants.toml` is indeed `id = "BC-16"`.

### 2.2 Forbidden token and option scan

A full regex scan of `NormalityChecker/Phase65DecimalEulerEffective.lean` found **zero** occurrences of:
- `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `partial`, `opaque`, `extern`, `dbg_trace`, `elab`, `macro`, `trustCompiler`, `ofReduceBool`, `sorryAx`, `decide +revert`;
- `set_option` (zero occurrences anywhere in the file — not even `maxHeartbeats` or `debug`).

Finite arithmetic comparisons (`decimal_tail_size_4028:318`, `decimal_tail_size_4602:324`) and all 13 `digitCert` checks (`lines 611–683`) use `decide +kernel`, which reduces directly inside the Lean kernel without invoking the compiler trust axioms.

---

## 3. Read-Only Hail Kernel Replay and Axiom Audit

All Hail commands were executed strictly read-only over SSH with pure-LF bash stdin (`export PATH="$HOME/.elan/bin:$PATH"; export LC_ALL=C.UTF-8; cd "$HOME/phase38-full-gate"`), with zero `lake build` calls and zero file writes.

- **Toolchain on Hail:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`, `Lake version 5.0.0-src+611c117 (Lean version 4.36.0)`.
- **Prebuilt `.olean` freshness:** `.lake/build/lib/lean/NormalityChecker/Phase65DecimalEulerEffective.olean` (96,304 bytes, SHA-256 `6fe8acb3569f567bcdb4c8d40d39d9999bb94c2e2c0a8ef4333734eeac2621d3`, mtime `2026-12-13 06:27:32.662620538 -0600`) is newer than `NormalityChecker/Phase65DecimalEulerEffective.lean` (mtime `2026-12-13 06:27:24.564426770 -0600`).
- **Standalone kernel replay:**
  - `lake env leanchecker NormalityChecker.Phase65DecimalEulerEffective` -> **`elapsed=6.06 s exit=0`** (empty stderr/stdout).
- **Read-only raw-source re-elaboration (ruling out any `.olean`/source drift without touching disk):**
  - `lake env lean --stdin < NormalityChecker/Phase65DecimalEulerEffective.lean` -> **`elapsed=7.29 s exit=0`** with **zero errors, zero warnings, and zero info messages**. Post-run `.olean` SHA-256 (`6fe8acb3569f567bcdb4c8d40d39d9999bb94c2e2c0a8ef4333734eeac2621d3`), mtime (`1797164852`), and `git status --short` were verified completely unchanged.
- **Exhaustive module constant inventory & `Lean.collectAxioms` audit (`elapsed=2.97 s exit=0`):**
  - `TOTAL_MODULE_CONSTS = 157`: `41` public theorems (`34` source + `7` generated equational theorems), `6` public defs (`latticeProfile`, `taylorNum`, `affineComp`, `digitCert`, plus `affineComp.match_1`, `taylorNum.match_1`), `101` private constants, `9` internal constants.
  - `CUSTOM_AXIOMS_IN_MOD = #[]`
  - `OPAQUES_IN_MOD = #[]`
  - `BAD_AXIOM_DECLS_ALL = #[]` across **all 157 constants** (public, private, and internal).
- **Explicit downstream `#check` + `#print axioms` (`lake env lean --stdin`, `elapsed=2.66 s exit=0`):**
  - Importing only `NormalityChecker.Phase65DecimalEulerEffective` (no `import all`), every one of the 4 public defs and 41 public theorems resolved and typechecked cleanly, confirming that zero upstream private identifiers leak into public signatures.
  - Exact axiom-subset distribution across the 41 public theorems matches `w3-lean-decimal-effective-sol.md:126` identically:
    - `{propext, Classical.choice, Quot.sound}`: **34** theorems (`32` source theorems + `latticeProfile.eq_1` + `NormalityChecker.ConvergenceDynamics.intPrefix.eq_1`).
    - `{propext, Quot.sound}`: **2** theorems (`affineComp_fst`, `affineComp_fst_add_snd`).
    - `{propext}`: **1** theorem (`digitCert.eq_1`).
    - `{}` (no axioms): **4** theorems (`affineComp.eq_1`, `affineComp.eq_2`, `taylorNum.eq_1`, `taylorNum.eq_2`).
  - Public definitions: `latticeProfile` uses `{propext, Classical.choice, Quot.sound}`; `digitCert` uses `{propext}`; `taylorNum`, `affineComp`, `taylorNum.match_1`, and `affineComp.match_1` use `{}` (no axioms).
  - **Zero** occurrences of `Lean.ofReduceBool`, `Lean.trustCompiler`, `sorryAx`, or any custom axiom anywhere in the module or its transitive dependencies.

---

## 4. Statement-Faithfulness and Vacuity Audit

### 4.1 Meaning of `wordAt 10 1 (Real.exp 1) j` and `distInt`

Direct inspection of upstream definitions confirms:
- [`Basic.lean:15`](../../NormalityChecker/Basic.lean#L15): `shift b x n = Int.fract ((b : ℝ) ^ n * x)`.
- [`SimpleNormalityKernel.lean:65–66`](../../NormalityChecker/SimpleNormalityKernel.lean#L65-L66): `wordAt b L x n = ⌊(b : ℝ) ^ L * shift b x n⌋₊`.
- [`ConvergenceDynamics.lean:39–53`](../../NormalityChecker/ConvergenceDynamics.lean#L39-L53): `(wordAt b L x n : ℤ) = ⌊(b : ℝ)^(n + L) * x⌋ - (b : ℤ)^L * ⌊(b : ℝ)^n * x⌋`.

Hence `wordAt 10 1 (Real.exp 1) j = ⌊10 · {10^j e}⌋₊ = ⌊10^(j+1) e⌋ - 10⌊10^j e⌋` is literally the `(j + 1)`-st greedy fractional decimal digit `d_{j+1}` of `e = Real.exp 1 = 2.7182818284…` (`j = 0 ↦ 7`, `j = 1 ↦ 1`, `j = 2 ↦ 8`, `j = 3 ↦ 2`). Similarly, [`SimpleNormalityKernel.lean:90–91`](../../NormalityChecker/SimpleNormalityKernel.lean#L90-L91) defines `distInt y = min (Int.fract y) (1 - Int.fract y)`, which is literally `‖y‖`, the exact distance to the nearest integer.

### 4.2 Window index bounds (`euler_decimal_change_all_n`, `euler_decimal_window_*`)

In [`Phase65DecimalEulerEffective.lean:725–727`](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L725-L727):
```lean
theorem euler_decimal_change_all_n {n : ℕ} (hn : 2 ≤ n) :
    ∃ j, n ≤ j ∧ j + 1 < 2 * n ∧
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1)
```
Translating zero-based `j` to one-based position `m = j + 1` (so `d_m = wordAt 10 1 e j` and `d_{m+1} = wordAt 10 1 e (j + 1)`):
- `n ≤ j` is equivalent to `n + 1 ≤ m` (i.e., `n < m`).
- `j + 1 < 2 * n` is equivalent to `m < 2 * n`, i.e., `m + 1 ≤ 2 * n`.

Thus **both** `d_m` and `d_{m+1}` lie inside `{d_{n+1}, …, d_{2n}}`, matching Wave I Theorem 1 (`n < m < 2n`, `d_m ≠ d_{m+1}`) and Phase 64's `euler_decimal_window_has_transition` ([`Phase64DecimalEuler.lean:1365–1367`](../../NormalityChecker/Phase64DecimalEuler.lean#L1365-L1367)) exactly. Boundary checks confirm zero off-by-one bugs:
- `n = 2`: `2 ≤ j ∧ j + 1 < 4` forces `j = 2` uniquely, comparing `(d_3, d_4) = (8, 2)` inside `{d_3, d_4}` (also attested explicitly by `euler_decimal_change_at_two`).
- `n = 3`: `3 ≤ j ∧ j + 1 < 6` gives `j ∈ {3, 4}`, comparing `(d_4, d_5)` or `(d_5, d_6)` inside `{d_4, d_5, d_6}`; `euler_decimal_window_finite` supplies `j = 4`, `(d_5, d_6) = (8, 1)`.
- `n = 1` is rightly excluded (`1 ≤ j ∧ j + 1 < 2` is empty, since `{d_2}` is a singleton).

### 4.3 Change-count theorem (`euler_decimal_change_count`) and sharpness at `N = 3, 4`

In [`Phase65DecimalEulerEffective.lean:740–742`](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L740-L742):
```lean
theorem euler_decimal_change_count {N : ℕ} (hN : 3 ≤ N) :
    2 + Nat.log 2 (N - 2) ≤ ((Finset.range (N - 1)).filter fun j =>
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1)).card
```
- The first `N` fractional decimal digits of `e` occupy zero-based indices `{0, …, N - 1}` (one-based `{1, …, N}`), so their `N - 1` adjacent pairs `(j, j + 1)` are indexed precisely by `j ∈ Finset.range (N - 1)`.
- Because `3 ≤ N`, we have `1 ≤ N - 2`, so `Nat.log 2 (N - 2)` evaluates strictly on positive inputs and equals `⌊log₂(N - 2)⌋` (never hitting the degenerate `Nat.log 2 0 = 0` branch).
- The proof cleanly constructs a strictly monotone injection `F : Finset.range (L + 2) → Finset.range (N - 1)` mapping `0 ↦ 0` (`7 ≠ 1`), `1 ↦ 1` (`1 ≠ 8`), and `m + 2 ↦ g m ∈ [2^m + 1, 2^(m+1)]` obtained from `euler_decimal_change_all_n` at `n = 2^m + 1 ≥ 2`. The intervals `[2^m + 1, 2^(m+1)]` are pairwise disjoint and strictly above `1`, with `2^(m+1) ≤ 2^L ≤ N - 2 < N - 1` for `m < L`.
- Sharpness is kernel-verified at both advertised endpoints:
  - `euler_decimal_change_count_at_three` (`lines 787–795`): `Finset.range 2` over digits `7, 1, 8` gives card `= 2 = 2 + ⌊log₂ 1⌋`.
  - `euler_decimal_change_count_at_four` (`lines 799–807`): `Finset.range 3` over digits `7, 1, 8, 2` gives card `= 3 = 2 + ⌊log₂ 2⌋`.
  - Independent exact Python verification also confirmed `T(N) ≥ 2 + ⌊log₂(N - 2)⌋` across all `3 ≤ N ≤ 4099` with equality at `N = 3, 4`.

### 4.4 Explicit Padé floor `418/5` (`n ≥ 4602`), sharp lattice profile, and private helpers

- `euler_decimal_floor_418_fifths_of_4602` (`lines 378–381`):
  ```lean
  theorem euler_decimal_floor_418_fifths_of_4602 {n : ℕ} (hn : 4602 ≤ n) :
      (418 : ℝ) / 5 < (9 * (10 : ℝ) ^ n) * distInt ((9 * (10 : ℝ) ^ n) * Real.exp 1)
  ```
  Single natural-number hypothesis `4602 ≤ n` (completely non-vacuous) with strict inequality matching `C(9·10^n) > 418/5`. This strictly strengthens Wave I Theorem 2 (which proved `n ≥ 50005` symbolically and `n ≥ 41682` via exact `D_10001`), while `euler_decimal_floor_418_fifths` (`lines 384–386`) additionally exports the `50005` cutoff requested by Appendix A.
- `latticeProfile` (`lines 43–46`), `convex_profile_le_max` (`lines 50–76`), and `pade_lattice_half_integer_sharp` (`lines 87–231`):
  - Exact algebraic identity `(U/r + 2r/K₂)² / (2 K₁) + 2 r² / K₂ = latticeProfile U k r` (`K₁ = 4k + 2`, `K₂ = 4k + 6`) verified.
  - `pade_lattice_half_integer_sharp` keeps the exact six hypotheses of `ComplementaryRadixBounds.pade_general_half_integer` (`1 ≤ U`, `7 ≤ q`, `1 ≤ J`, `D_{J+1} ≤ q`, noncoincidence for `i ≥ J`, `q|qe - p| ≤ U`) and replaces the slack `64 U² / (k + 1)` conclusion with `< max (latticeProfile U k (1/4)) (latticeProfile U k (4*U))`.
- Independent exact rational checks of the private profile and denominator bounds:
  - `U = 81, J = 1104` (`profile_81`, `decimal_tail_size_4028`): `max(g_{1104}(1/4), g_{1104}(324)) = g_{1104}(324) ≈ 47.478987 ≤ 95/2 = 47.5` (fails at `J = 1103`: `47.521973 > 47.5`), and `4419^1105 ≤ 9·10^4028` (fails at `4027`).
  - `U = 418/5, J = 1244` (`profile_418`, `decimal_tail_size_4602`): `max(g_{1244}(1/4), g_{1244}(1672/5)) = g_{1244}(1672/5) ≈ 44.890966 ≤ 449/10 = 44.9` (fails at `J = 1243`: `44.927038 > 44.9`), and `4979^1245 ≤ 9·10^4602` (fails at `4601`).
  - `decimal_growth_explicit` (`lines 293–310`) via `pow_square_bound` (`65536 * n^2 ≤ 2^n` for `n ≥ 64`) cleanly supplies both `129 * (4i + 3) < 2^n` and `8 * i^2 < 2^(n - 8)` for `0 < i`, `D_i ≤ 4 · 9 · 10^n` with no weakening.
  - Private `decimal_engine` (`lines 329–375`) invokes `noCoincidence` (using `hs129 : q|qe - p| ≤ 129`) and `coordinates (B := 257)` at shifted index `k + 1` with `form a b (k + 1) = 2 * q`, matching Phase 64's `evenFloor` faithfully.

### 4.5 Finite decimal digit witnesses and tail overlap

Independent exact integer arithmetic in Python (`M = 1600`, Taylor enclosure `⌊A_M · 10^4100 / M!⌋ = ⌊(A_M + 1) · 10^4100 / M!⌋`) recomputed all 4,100 fractional decimal digits of `e` and verified all **13** `euler_decimal_digit_pair_*` theorems (`euler_decimal_digit_pair_1` for the change count, plus the **12** window-covering pairs `_3` through `_4065`):

| Theorem | One-based places | Zero-based `(i, i+1)` | Digits `(d₁, d₂)` | `(fuel, M, P)` | Covered `n` in `euler_decimal_window_finite` | Verified |
|---|---|---|---|---|---|---|
| `euler_decimal_digit_pair_1` | 1, 2 | `(0, 1)` | `(7, 1)` | `(11, 8, 2)` | Change count & sharpness | PASS |
| `euler_decimal_digit_pair_3` | 3, 4 | `(2, 3)` | `(8, 2)` | `(11, 10, 4)` | `n = 2` (and change count) | PASS |
| `euler_decimal_digit_pair_5` | 5, 6 | `(4, 5)` | `(8, 1)` | `(11, 12, 6)` | `3 ≤ n ≤ 4` | PASS |
| `euler_decimal_digit_pair_9` | 9, 10 | `(8, 9)` | `(8, 4)` | `(11, 15, 10)` | `5 ≤ n ≤ 8` | PASS |
| `euler_decimal_digit_pair_17` | 17, 18 | `(16, 17)` | `(3, 5)` | `(11, 22, 18)` | `9 ≤ n ≤ 16` | PASS |
| `euler_decimal_digit_pair_33` | 33, 34 | `(32, 33)` | `(2, 4)` | `(11, 33, 34)` | `17 ≤ n ≤ 32` | PASS |
| `euler_decimal_digit_pair_65` | 65, 66 | `(64, 65)` | `(2, 4)` | `(11, 53, 66)` | `33 ≤ n ≤ 64` | PASS |
| `euler_decimal_digit_pair_128` | 128, 129 | `(127, 128)` | `(9, 6)` | `(11, 87, 129)` | `65 ≤ n ≤ 127` | PASS |
| `euler_decimal_digit_pair_255` | 255, 256 | `(254, 255)` | `(4, 8)` | `(11, 148, 256)` | `128 ≤ n ≤ 254` | PASS |
| `euler_decimal_digit_pair_509` | 509, 510 | `(508, 509)` | `(1, 5)` | `(11, 259, 510)` | `255 ≤ n ≤ 508` | PASS |
| `euler_decimal_digit_pair_1017` | 1017, 1018 | `(1016, 1017)` | `(4, 3)` | `(11, 458, 1018)` | `509 ≤ n ≤ 1016` | PASS |
| `euler_decimal_digit_pair_2033` | 2033, 2034 | `(2032, 2033)` | `(7, 8)` | `(11, 821, 2034)` | `1017 ≤ n ≤ 2032` | PASS |
| `euler_decimal_digit_pair_4065` | 4065, 4066 | `(4064, 4065)` | `(2, 3)` | `(11, 1486, 4066)` | `2033 ≤ n ≤ 4064` | PASS |

- `digitCert_sound` (`lines 530–601`) rigorously proves that `digitCert fuel M P d₁ d₂ = true` with `1 ≤ M ≤ 2^fuel` and `2 ≤ P` yields `wordAt 10 1 (Real.exp 1) (P - 2) = d₁ ∧ wordAt 10 1 (Real.exp 1) (P - 1) = d₂` via `exp_one_taylor_enclosure`, `affineComp_fst`, `affineComp_fst_add_snd`, and `wordAt_eq_prefix_sub`.
- **Zero-gap overlap:** `euler_decimal_window_finite` covers `2 ≤ n ≤ 4064` (`n < 4065`) contiguously with zero gaps, and `euler_decimal_window_tail_4028` covers `n ≥ 4028`. The two regimes overlap on all 37 integers `4028 ≤ n ≤ 4064`. `euler_decimal_change_all_n` joins them at `n < 4065` vs `4065 ≤ n` (`≥ 4028`).

### 4.6 Complete public declaration faithfulness checklist

All 34 public source theorems and 4 public definitions in `NormalityChecker/Phase65DecimalEulerEffective.lean` match their descriptions in `notes/phase65/w3-lean-decimal-effective-sol.md` and satisfy or strengthen the Wave I claims in `notes/phase65/w1-e1-decimal-effective-opus.md`:

- **Sharp lattice & convexity (`lines 43–231`):** `latticeProfile`, `convex_profile_le_max`, `pade_lattice_half_integer_sharp` — faithful, non-vacuous.
- **Explicit growth & denominator size (`lines 264–325`):** `padeDenominator_succ_le_pow`, `decimal_growth_explicit`, `decimal_tail_size_4028`, `decimal_tail_size_4602` — faithful, non-vacuous.
- **Effective floor & window tails (`lines 378–404`):** `euler_decimal_floor_418_fifths_of_4602`, `euler_decimal_floor_418_fifths`, `euler_decimal_window_tail_4028`, `euler_decimal_window_tail_50005` — faithful, non-vacuous, strict improvements over Wave I symbolic cutoffs.
- **Taylor enclosure & binary-splitting certificate engine (`lines 409–601`):** `taylorNum`, `taylorNum_div_factorial`, `exp_one_taylor_enclosure`, `affineComp`, `affineComp_fst`, `affineComp_fst_add_snd`, `digitCert`, `digitCert_sound` — faithful, non-vacuous.
- **Certified digit pairs (`lines 608–683`):** `euler_decimal_digit_pair_{1,3,5,9,17,33,65,128,255,509,1017,2033,4065}` — all 13 faithful and independently confirmed.
- **End-to-end windows & logarithmic count (`lines 696–807`):** `euler_decimal_window_finite`, `euler_decimal_change_all_n`, `euler_decimal_change_at_two`, `euler_decimal_change_count`, `euler_decimal_change_count_at_three`, `euler_decimal_change_count_at_four` — faithful, non-vacuous, sharp at `N = 3, 4`.

---

## 5. Post-Audit Read-Only Integrity Check

No existing repository file was modified locally or on Hail (`~/phase38-full-gate`), no `lake build` was run, and no commit was created. The only new file created by this audit is this pure-LF report (`notes/phase65/r3-lean-decimal-effective-review-neon.md`).
