# Phase 79 · Wave 3 · Independent Cross-Provider Lean Review (`Phase79GridRuns.lean`)

- **Reviewed commit:** `55e5b0072f7363f1da1570cfaea4e1f7a1dbe616`
- **Reviewed module:** `NormalityChecker/Phase79GridRuns.lean` (222 lines; 16 public theorems, 2 private helper lemmas, 0 definitions; LF SHA-256 `21b703e70339cf4ba5f6c08d8624ce25ddebb91b643183a71573f4f3be253ada`)
- **Reference documents:** `notes/phase79/Selection/README.md`, `reviews/phase79/B-review.md`, `reviews/phase79/B2-independent.md`, `docs/data/lean-units.toml`, and imported Lean modules (`Basic.lean`, `SimpleNormalityKernel.lean`, `Phase65JointDigits.lean`, `Correlations.lean`, `FourierTest.lean`, `ArithmeticCertificate.lean`)
- **Review notice:** Independent cross-provider Lean audit (Gemini). Cross-model review is not independent human peer review.

---

## Verdict

**PASS — mathematically sound, zero proof defects, zero warnings/errors, standard axioms only, and independent `leanchecker` kernel replay succeeds.**

All 16 public theorems accurately formalize the finite core steps of §§3.1, 3.5, and 4.2 of `notes/phase79/Selection/README.md` without vacuous hypotheses, silent weakening, indexing errors, or `ℕ` underflow/truncation bugs.

**One unit-placement / import cleanup is flagged for phase-close integration (non-blocking for soundness):**
- At `55e5b0072f7363f1da1570cfaea4e1f7a1dbe616`, `Phase79GridRuns.lean` is not yet registered in `docs/data/lean-units.toml`, `NormalityChecker.lean`, or `Audit.lean`.
- Because it imports `NormalityChecker.Phase65JointDigits` (`NormalityGeneral`), **`NormalityGeneral` is the only single unit** in `docs/data/lean-units.toml` that accepts it as written. Yet `Phase65JointDigits` is imported solely for the one-line alias `digit b x m := wordAt b 1 x m` and transitive access to `SimpleNormalityKernel` (`NormalityCore`). Replacing that import with `NormalityChecker.SimpleNormalityKernel` (using `wordAt 3 1 z (A + i)` or a local alias) drops the `NormalityGeneral` dependency and allows `Phase79GridRuns.lean` to live cleanly in `NormalityLogSeries` (matching the `LS` family of Q79) or `NormalitySupplement`.

---

## 1. Independent Hail Compilation, `#print axioms`, and Kernel Replay

Verified on the remote Linux build server **Hail** over SSH (`ssh -o BatchMode=yes hail`, never WSL), using `~/phase78-hail` strictly read-only (at commit `525e33947c84f11e13bcf1907dbb210a83ced760`) with a temporary scratch directory `/tmp/p79_lean_review.XXXXXX` removed via `trap EXIT`.

- **Toolchain:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)` (matches local `lean-toolchain`: `leanprover/lean4:v4.36.0`).
- **Imported-module parity:** `git diff 525e33947c84f11e13bcf1907dbb210a83ced760..55e5b0072f7363f1da1570cfaea4e1f7a1dbe616 -- lean-toolchain NormalityChecker/ArithmeticCertificate.lean NormalityChecker/Phase65JointDigits.lean NormalityChecker/SimpleNormalityKernel.lean NormalityChecker/Basic.lean NormalityChecker/Correlations.lean` is empty.
- **Blob integrity:** Local `git show 55e5b0072f7363f1da1570cfaea4e1f7a1dbe616:NormalityChecker/Phase79GridRuns.lean` (10,005 bytes, LF) and remote copy share SHA-256 `21b703e70339cf4ba5f6c08d8624ce25ddebb91b643183a71573f4f3be253ada`.
- **Forbidden-keyword scan:** 0 occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, or `partial`.

### Execution results

| Check | Command (on Hail, using `/tmp/` scratch) | Result |
| --- | --- | --- |
| Strict compile | `cd ~/phase78-hail && lake env lean -DwarningAsError=true -R "$TMPD" -o "$TMPD/NormalityChecker/Phase79GridRuns.olean" "$TMPD/NormalityChecker/Phase79GridRuns.lean"` | Exit `0`, **0 errors, 0 warnings** |
| `#print axioms` (all 16 public theorems) | `LEAN_PATH="$TMPD:$LEAN_PATH" lean -DwarningAsError=true "$TMPD/AuditP79.lean"` | Exit `0`; every theorem depends ONLY on `[propext, Classical.choice, Quot.sound]` |
| Full constant sweep | `collectAxioms` over `env.header.moduleData[idx].constNames` for `NormalityChecker.Phase79GridRuns` | Exit `0`; **24 / 24 constants** (public, private, generated) use only `[propext, Classical.choice, Quot.sound]` |
| Independent kernel replay | `LEAN_PATH="$TMPD:$LEAN_PATH" leanchecker NormalityChecker.Phase79GridRuns` | Exit `0` |
| Scratch cleanup & Hail cleanliness | `ls -la /tmp/p79*` after run | No `/tmp/p79*` files remain; `~/phase78-hail` HEAD unchanged (`525e33947c84f11e13bcf1907dbb210a83ced760`) |

---

## 2. Imported Definitions and Indexing Alignment

All external symbols appearing in the 16 public signatures were inspected directly against their definitions:

| Symbol | Declaring module (Unit) | Exact definition | Alignment check |
| --- | --- | --- | --- |
| `shift` | `NormalityChecker.Basic` (`NormalityCore`) | `Int.fract ((b : ℝ) ^ n * x)` | Uses `[0, 1)` fractional parts: handles negative `x` via floor reduction and chooses terminating `0`-tails at radix rationals. Matches `Selection/README.md` §1 and `B2-independent.md` §1.3. |
| `wordAt` | `SimpleNormalityKernel` (`NormalityCore`) | `⌊(b : ℝ) ^ L * shift b x n⌋₊` | For `b = 3, L = 1`: `⌊3 * {3^n x}⌋₊`. |
| `digit` | `Phase65JointDigits` (`NormalityGeneral`) | `wordAt b 1 x m` | `digit 3 z (A + i) = ⌊3 * {3^(A + i) z}⌋₊`. Verified against `Phase65JointDigits.fract_eq_tsum_digit`: 0-based index `m` is 1-based ternary place `m + 1`. Thus `i < M` (`0 ≤ i ≤ M - 1`) covers exactly 1-based places `A + 1, ..., A + M`. Matches module docstring (line 10), `Selection/README.md` Lemma 3.3, and `B2-independent.md` Lemma 2.8 (`p = A + 1 + s`, `s = i`). |
| `wordCount` | `SimpleNormalityKernel` (`NormalityCore`) | `((range N).filter fun n => ⌊(b : ℝ)^L * shift b x n⌋₊ = v).card` | `wordCount 3 1 z 1 (A + M)` counts `0 ≤ n < A + M` with `digit 3 z n = 1` (1-based places `1..A + M`). Definitionally matches `digit 3 z n = 1`. |
| `digitFreq` | `SimpleNormalityKernel` (`NormalityCore`) | `wordFreq b 1 x d N = (wordCount b 1 x d N : ℝ) / (N : ℝ)` | Proven equal to `NormalityChecker.frequency (shift 3 z) (1/3) (2/3) N` by `SimpleNormalityKernel.wordFreq_eq_frequency`, matching `NormalityChecker.NormalIn`. |
| `phase` | `NormalityChecker.Correlations` (`NormalityCore`) | `Complex.exp (2 * Real.pi * Complex.I * (x : ℂ))` | Standard $e(x) = e^{2\pi i x}$; satisfies `phase_sub_le` and `phase_fract`. |
| `mean` | `NormalityChecker.Correlations` (`NormalityCore`) | `(∑ n ∈ range N, f n) / (N : ℂ)` | Exact target of `Correlations.normal_of_fourier` and `FourierTest.fourier_of_normal` via `mean (fun n => phase (h * ((b : ℝ)^n * x)))`. |
| `turnDistance` | `ArithmeticCertificate` (`NormalityCore`) | `\|x - round x\|` | Exact distance to the nearest integer $\lVert x \rVert$: Mathlib's `round_le` gives `\|x - round x\| ≤ \|x - z\|` for every `z : ℤ`. |

---

## 3. Exact Type-to-Claim Audit of All 16 Public Theorems

Every public theorem in `NormalityChecker.Phase79GridRuns` was checked for exact fidelity to the claimed mathematical statement, non-vacuity of hypotheses, absence of silent weakening, and behavior on boundary/edge cases.

| # | Theorem (line) | Paper target | Hypotheses & non-vacuity | Edge cases & fidelity notes | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | `digit_zero_of_grid` (L44) | `Selection` Lemma 3.3 ($\eta \ge 0$); `B2-indep` Lemma 2.8(1) | `0 ≤ 3^A * z - r`, `3^A * z - r < 1 / 3^M`, `i < M`. Non-vacuous (e.g. `z = 0, r = 0, A = 0, M = 1, i = 0`). | Covers `3^A * z - r = 0` (terminating grid point), `A = 0`, `r = 0`, negative `z`/`r`. At `M = 0`, `i < 0` is vacuously empty (run of length 0). Strict `< 1 / 3^M` is sharp (equality puts digit `1` at `i = M - 1`). | **PASS** |
| 2 | `digit_two_of_grid` (L56) | `Selection` Lemma 3.3 ($\eta < 0$); `B2-indep` Lemma 2.8(2) | `-(1 / 3^M) < 3^A * z - r`, `3^A * z - r < 0`, `i < M`. Non-vacuous (e.g. `z = -1/9, r = 0, A = 0, M = 1, i = 0`). | Handles borrow across places `≤ A` and negative `z`/`r` via `Int.fract_add_one`, including `A = 0`, `r = 0`. At `M = 0`, empty run. *(Note: `-(1 / 3^M) ≤ 3^A * z - r` would also suffice because `[2/3, 1)` is closed on the left; strict `<` matches Lemma 3.3's symmetric `\|η\| < 3^{-M}`.)* | **PASS** |
| 3 | `digit_ne_one_of_grid` (L70) | `Selection` Lemma 3.3 (both signs); `B2-indep` Lemma 2.8 | `\|3^A * z - r\| < 1 / 3^M`, `i < M`. Non-vacuous. | Combines #1 and #2 by `le_or_gt`; covers all three signs (`η > 0, = 0, < 0`), `A = 0`, `r = 0`, negative `z`, and `M = 0` (empty run). | **PASS** |
| 4 | `count_one_of_grid` (L80) | `Selection` §3.5 ("among the first `B - h` digits at most `A` are ones") | `\|3^A * z - r\| < 1 / 3^M`. Non-vacuous. | Conclusion `wordCount 3 1 z 1 (A + M) ≤ A` matches `M = B - A - h` (`A + M = B - h`). `M = 0` gives `wordCount ... A ≤ A` (valid); `A = 0` gives `wordCount ... M ≤ 0` (meaningful: zero ones in first `M` places); negative `z`, `r = 0` handled. | **PASS** |
| 5 | `freq_one_of_grid` (L92) | `Selection` §3.5 (`≤ A / (B - h)`); `B2-indep` Thm 2.9 | `\|3^A * z - r\| < 1 / 3^M`. Non-vacuous. | Conclusion `digitFreq 3 z 1 (A + M) ≤ (A : ℝ) / ↑(A + M)`. At `A = 0, M = 0`, Lean's `0 / 0 = 0 ≤ 0 / 0 = 0` holds without needing `0 < A + M`. At `A = 0, M > 0`, gives `≤ 0`. At `M = 0, A > 0`, gives `≤ 1`. | **PASS** |
| 6 | `scale_bounds` (L101) | `Selection` §3.1(1); `B2-indep` Prop. 2.1(1)–(2) | `16 ≤ N`. Non-vacuous (`N = 16`). | Proves `2*N - 1 < N^3 ∧ (2*N - 1)^2 < 4*N^2 ∧ 4*N^2 < 5*N^2 ∧ 5*N^2 < N^3`. No `ℕ` subtraction underflow (`2*N ≥ 32`). `N = 0` rightly excluded by `16 ≤ N` (`N_1 = 16`). Covers full slot range up to `2*N - 1`. | **PASS** |
| 7 | `slot_gap` (L111) | `Selection` §3.1(2); `B-review` L44–46; `B2-indep` L92 | `16 ≤ N`, `k ≤ 2 * N - 1`. Non-vacuous (`N = 16, k = 16`). | Proves `k^2 + N^2 < 5*N^2 ∧ k^2 / 4 < 5*N^2 - k^2`. No `ℕ` subtraction underflow (`k^2 < 4*N^2 < 5*N^2`). Crucially, in `ℕ`, floor-division `a / 4 < b` is logically equivalent to real `(a : ℝ) / 4 < (b : ℝ)` (no silent weakening from `ℕ` division). Works for all `0 ≤ k ≤ 2*N - 1`, including `k = 0`. | **PASS** |
| 8 | `adjacent_ratio` (L118) | `Selection` §3.1(2); `B-review` L46; `B2-indep` Prop. 2.2 | `1 / 3^(k^2) ≤ γ k`, `γ (k + 1) ≤ 2 / 3^((k + 1)^2)`. Non-vacuous (`γ n = 3^(-n^2)`). | Proves strict `γ (k + 1) < 1 / 3^(2*k) * γ k` for all `k : ℕ` (including `k = 0` and `k = 1`) from one-sided envelopes alone, covering all transition types (including block boundaries). Takes envelopes as hypotheses; does not require or conclude `0 < γ (k + 1)` (which follows immediately from `hl` at `k + 1`). | **PASS** |
| 9 | `phase_add_bound` (L129) | `Selection` §4.1–4.2 (`\|e(H(x+y)) - e(Hx)\| ≤ 2π\|H\|\|y\|`) | Unconditional (`H : ℤ`, `x y : ℝ`). | `H = 0` gives `0 ≤ 0`; negative `H`, `x`, `y` and `y = 0` all handled cleanly via `\|(H : ℝ)\|` and `\|y\|`. | **PASS** |
| 10 | `phase_add_turn_bound` (L135) | `Selection` §4.2 Lemma 4.2 (`\|e(H(x+y)) - e(Hx)\| ≤ 2π\|H\|‖y‖`) | Unconditional (`H : ℤ`, `x y : ℝ`). | Uses integer frequency `H : ℤ` and `phase_fract` to drop `round y`, absorbing carries and all signs of `H, x, y`. `H = 0` gives `0 ≤ 0`. | **PASS** |
| 11 | `weyl_mean_add_bound` (L144) | `Selection` §4.2 Lemma 4.2 (finite Cesàro estimate) | Unconditional (`H : ℤ`, `x y : ℝ`, `N : ℕ`). | Directly matches the `mean (fun n => phase (H * (3^n * ·))) N` expression of `normal_of_fourier` and `fourier_of_normal`. Edge cases `N = 0` (`0 ≤ 0` under `0 / 0 = 0`), `H = 0`, and negative `H, x, y` all hold cleanly. | **PASS** |
| 12 | `digit_mass_weight` (L157) | `Selection` §4.2 Thm 4.3; `B-review` L82 | Unconditional (`X p : ℕ`). | Exact identity `∑ n ∈ range X, (if n < p then 3^n / 3^p else 0) = (3^(min p X) - 1) / (2 * 3^p)`. Checked at `X = 0` (`0 = 0`), `p = 0` (`0 = 0`), `p = X`, `p < X`, `X < p`. | **PASS** |
| 13 | `digit_mass_weight_le_half` (L167) | `Selection` §4.2 Thm 4.3 (`M(X)/2` weight) | `p ≤ X`. Non-vacuous (`p = 1, X = 1`). | Holds at `p = 0, X = 0` (`0 ≤ 1/2`) and `p = X` (`(3^p - 1) / (2 * 3^p) < 1/2`). | **PASS** |
| 14 | `digit_mass_weight_le_tail` (L174) | `Selection` §4.2 Thm 4.3 (tail discount) | `X < p`. Non-vacuous (`X = 1, p = 2`). | Holds at `X = 0, p ≥ 1` (`0 ≤ 1 / (2 * 3^p)`) and `p = X + 1`. | **PASS** |
| 15 | `digit_mass_sum_le` (L181) | `Selection` §4.2 Thm 4.3 (interchanged finite-support sum) | Unconditional (`X : ℕ`, `s : Finset ℕ`, `μ : ℕ → ℕ`). | Holds for `s = ∅` (`0 ≤ 0`), `X = 0` (`0 ≤ RHS`), `0 ∈ s` (`p = 0` contributes `0` to LHS and `μ 0 / 2 ≥ 0` to RHS), and arbitrary multiplicities `μ p : ℕ` with no digit cap. | **PASS** |
| 16 | `turn_sum_le_digit_mass` (L200) | `Selection` §4.2 Thm 4.3 (finite-support circle-distance estimate) | `∀ p ∈ s, ν p ≤ μ p` (with `ν μ : ℕ → ℕ`, so `0 ≤ ν p` is built into the type). Non-vacuous. | Explicitly cancels every `p ≤ n` via the exact integer `q p = (ν p : ℤ) * 3^(n - p)` and bounds `turnDistance` via `round_le`. Handles arbitrary **`ν p > 2` and unbounded carries** (even when the tail sum exceeds `1`), **`s = ∅`**, **`X = 0`**, and **`0 ∈ s`** (`p = 0` cancels identically as `ν 0 * 3^n ∈ ℤ`). Matches the carry audit of `B-review.md` L80. | **PASS** |

---

## 4. Build-Unit Placement Check (`docs/data/lean-units.toml`)

Inspecting `NormalityChecker/Phase79GridRuns.lean` lines 3–4 against `docs/data/lean-units.toml` and `scripts/lean_units.py`:

- `NormalityChecker.ArithmeticCertificate` belongs to **`NormalityCore`** (`docs/data/lean-units.toml` line 16). It does **not** transitively import `SimpleNormalityKernel`.
- `NormalityChecker.Phase65JointDigits` belongs to **`NormalityGeneral`** (`docs/data/lean-units.toml` line 143).
- In the unit dependency graph (`scripts/lean_units.py graph`), **no unit other than `NormalityGeneral` imports `NormalityGeneral`** (not even `NormalityLogSeries` or `NormalitySupplement`).

### Placement conclusion

1. **As currently written (`55e5b0072f7363f1da1570cfaea4e1f7a1dbe616`):**
   - `python3 scripts/lean_units.py check` currently fails because `Phase79GridRuns` belongs to no unit (expected before phase-close integration).
   - **`NormalityGeneral` is the ONLY single build unit** in `docs/data/lean-units.toml` that `Phase79GridRuns` can legally be placed in without modifying the unit graph or moving `Phase65JointDigits`.
2. **Recommended pre-integration cleanup (optional, strongly advised if Package B registers under family `LS`):**
   - `Phase79GridRuns.lean` uses only **one** declaration from `Phase65JointDigits`—the one-line alias `digit b x m := SimpleNormalityKernel.wordAt b 1 x m`—and obtains `SimpleNormalityKernel` (`NormalityCore`) transitively through `Phase65JointDigits`.
   - Meanwhile, Package B (Q79) belongs to the logarithm-selection (`LS`) family, whose unit is **`NormalityLogSeries`** (`families = ["LS", "MW"]`, `imports = ["NormalityCore"]`). If a new `LS` registry entry cites `Phase79GridRuns`, `scripts/lean_units.py propose` will recommend `NormalityLogSeries`, which is currently forbidden by the `Phase65JointDigits` import.
   - Replacing `public import NormalityChecker.Phase65JointDigits` with `public import NormalityChecker.SimpleNormalityKernel` and stating theorems 1–3 directly in terms of `wordAt 3 1 z (A + i)` (or a local `digit` alias) restricts all imports to **`NormalityCore`**, drops the heavy 2,050-line `Phase65JointDigits` dependency tree, and lets `Phase79GridRuns` be placed cleanly in **`NormalityLogSeries`** (or **`NormalitySupplement`** if left unregistered).

---

## 5. Boundary: Kernel-Verified vs. Paper Proof

To prevent any overstatement of evidence labels at phase close:

### Kernel-verified in `NormalityChecker/Phase79GridRuns.lean`
- **Lemma 3.3 (complete finite digit-run & frequency bound):** Exact grid-to-digit locking for both signs and terminating grid points (`digit_zero_of_grid`, `digit_two_of_grid`, `digit_ne_one_of_grid`), plus finite prefix digit-1 count and frequency bounds (`count_one_of_grid`, `freq_one_of_grid`), aligned with `Basic.shift` and `SimpleNormalityKernel.digitFreq`.
- **§3.1 finite arithmetic inequalities (abstract envelope form):** Scale ordering (`scale_bounds`), slot gap `A - k^2 > N^2` and `k^2 / 4 < A - k^2` (`slot_gap`), and the envelope-to-ratio implication `γ (k + 1) < 3^(-2k) * γ k` (`adjacent_ratio`).
- **§4.2 Lemma 4.2 (finite phase & Weyl-mean perturbation bound):** Pointwise (`phase_add_bound`, `phase_add_turn_bound`) and finite Cesàro (`weyl_mean_add_bound`) bounds in `turnDistance`, matching `normal_of_fourier` / `fourier_of_normal`.
- **§4.2 Theorem 4.3 (finite-support digit-mass perturbation bound, unrestricted carries):** Exact single-place weight (`digit_mass_weight`), head/tail bounds (`digit_mass_weight_le_half`, `digit_mass_weight_le_tail`), interchanged sum (`digit_mass_sum_le`), and finite-support `turnDistance` bound (`turn_sum_le_digit_mass`).

### Remaining Paper proof (and Finite certificate) — NOT formalized in `Phase79GridRuns.lean`
- **B1 (all of §2):** Compactness, $\overline{\dim}_B(U(\mathcal{A})) = 0$, sublinear-budget entropy bound (Prop. 2.2), Cantor structure and non-symmetry / non-$C_\gamma$ proof (Prop. 2.3).
- **B2 concrete construction and refutation (§§3.1–3.5):**
  - Explicit definition of $N_j = 16^{3^{j-1}}$, $A_j = 5N_j^2$, $B_j = N_j^3$, $\delta_{N,m}$, $\gamma_k$, $C_\gamma$, and $y_D$;
  - Proof that the concrete $(\gamma_k)$ satisfies the envelope hypotheses of `adjacent_ratio`, compactness, and $\overline{\dim}_B(C_\gamma) = 0$;
  - **Lemma 3.1** (tower bound $L(N_{j+1}) \le 3 + L(j+1)$ and infinitely many empty intervals $D \cap (N_j, N_{j+1}] = \varnothing$ for admissible $D$);
  - **Proposition 3.2** (symbolic-scale empty-scale cancellation $|y_D - U(D) - r_N 3^{-A}| \le (\frac{N}{2} + 1)3^{-B} < 3^{h-B}$, including earlier scales $P$, rounding errors $e_{N,m}$, repeated future encodings $F$, and omitted tail $E$);
  - Asymptotic step from `freq_one_of_grid` along infinitely many empty scales to `¬ NormalIn 3 (y_D - U(D))`.
- **B2-cost (§3.6):** **Theorem 3.4** ($d_D(X) \ge \log_3(\log_2 X / 4) - j_0(D)$).
- **B3 and B3′ asymptotic normality & sharpness (§§4.1–4.3):**
  - Passage from finite support `s : Finset ℕ` in `turn_sum_le_digit_mass` to infinite series $y = \sum_{p \ge 1} \nu(p) 3^{-p}$ under $M(X) = o(X)$ and convergence $X^{-1} \sum_{n < X} \lVert 3^n y \rVert \to 0$;
  - Combining `weyl_mean_add_bound` with `fourier_of_normal`, `normal_of_fourier`, rational translation invariance ($\mathbb{Q} + \mathcal{Z}$), and `Phase75Normal.all_words` (LS-12) to deduce **Theorem 4.1**, **Lemma 4.2**, **Theorem 4.3**, **Corollary 4.4** (with the Wave 2 interval fix from `reviews/phase79/B-review.md`), and base-$3^t$ normality;
  - **§4.3 sharpness** ($M(B_j) \ge B_j / 2$, $\liminf M(X)/X = 0$).

---

## 6. Defects and Integration Checklist

- **Mathematical / proof defects in `Phase79GridRuns.lean`:** None.
- **Cleanups / integration steps required before phase close:**
  1. Decide unit placement: either place `Phase79GridRuns` in `NormalityGeneral` in `docs/data/lean-units.toml` as-is, **or** (recommended for `LS` alignment) replace `public import NormalityChecker.Phase65JointDigits` with `public import NormalityChecker.SimpleNormalityKernel` (using `wordAt 3 1 z (A + i)` or a local alias) and place it in `NormalityLogSeries` (or `NormalitySupplement`).
  2. Add `import NormalityChecker.Phase79GridRuns` to `NormalityChecker.lean` and add the public declarations to `Audit.lean`.
  3. Run `python3 scripts/lean_units.py sync` and `python3 scripts/lean_units.py check`, followed by full `lake build` and `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` on Hail.
