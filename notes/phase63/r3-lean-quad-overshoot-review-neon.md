# Phase 63 Wave III Cross-Provider Hail Lean 4 Audit (`R3-Lean-QuadraticOvershoot-Neon`)

**Reviewer:** Gemini 4 Neon (xhigh) — cross-provider read-only audit of Astra's Wave III Lean 4 formalization.  
**Evidence discipline:** Cross-provider AI review is internal review, not independent human peer review. Kernel replay and `#print axioms` certify logical validity inside Lean's kernel under standard axioms; semantic faithfulness against the paper statements and repository digit conventions was judged by line-by-line inspection and independent in-memory Lean cross-checks, and should be re-checked by human referees.

**Audited targets (read-only; unmodified locally and on Hail):**
1. `NormalityChecker/Phase63QuadraticOvershoot.lean` (1,826 lines, 87,787 bytes, 0 CR bytes, SHA-256 `708ac9a49277478c34a623a11ee5e935a24e6e47a17576f0f29cb2e52d605b00`)
2. `notes/phase63/w3-lean-quad-overshoot-astra.md` (261 lines, 16,239 bytes, 0 CR bytes, SHA-256 `4f9b4fc45d445075455ba79d4c27095823a4f16eb83faf700ed1ae0f4c0bc767`)

**Paper & repository baselines compared:**
- `notes/phase63/w2-ex-quad-ternary-ac-astra.md` (Wave II §§1–4, §8)
- `notes/phase63/w1-a2-quad-dyadic-astra.md` (Wave I A2 §§1–4)
- `NormalityChecker/Phase57QuadraticFamily.lean`, `NormalityChecker/ClassicalDigitBounds.lean`, `NormalityChecker/SimpleNormalityKernel.lean`, `NormalityChecker/Basic.lean`

---

## Verdict: **Accept**

Both audited Wave III deliverables are clean, faithful, non-vacuous, and independently verified on Hail:
- Local Windows and Hail Linux copies of `NormalityChecker/Phase63QuadraticOvershoot.lean` match byte-for-byte (`87,787` bytes, `1,826` LF, `0` CR, SHA-256 `708ac9a49277478c34a623a11ee5e935a24e6e47a17576f0f29cb2e52d605b00`). Direct and transitive project imports (`Phase57QuadraticFamily.lean`, `ClassicalDigitBounds.lean`, `SimpleNormalityKernel.lean`, `Basic.lean`) plus `lean-toolchain`, `lakefile.toml`, and `lake-manifest.json` match between local and Hail (byte-for-byte or after LF normalization for CRLF-checked-out tracked files).
- Independent read-only Hail replay under `flock /tmp/p63-lake.lock` passes `lake env leanchecker NormalityChecker.Phase63QuadraticOvershoot` (exit 0, silent, 0 warnings/errors, 6.826 s wall) and direct read-only source elaboration `lake env lean NormalityChecker/Phase63QuadraticOvershoot.lean` without `-o` (exit 0, silent, 0 warnings/errors, 10.273 s wall).
- Environment-level inspection of the built module (`modData.constNames`) confirms **297 total module constants** and **exactly 27 public (non-private, non-internal) declarations** (13 `def` + 14 `theorem`), matching Astra's receipt 1-to-1. Every single one of the 297 constants in the module — as well as all 9 key upstream theorems imported from `Phase57QuadraticFamily` and `ClassicalDigitBounds` — depends **exclusively** on a subset of `{propext, Classical.choice, Quot.sound}` (`BAD_AXIOM_COUNT_ALL=0`). In particular, the 64-cell lower-Riemann-sum table uses `decide +kernel` (kernel reduction, zero `Lean.ofReduceBool` / `Lean.trustCompiler` dependency).
- Forbidden-token scan confirms **0 hits** (both whole-word and substring) across `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, `opaque`, `set_option`, `trustCompiler`, `Lean.ofReduceBool`, `Lean.trustCompiler`, `Quot.lift`, `Classical.choose`.
- **Headline classical theorem convention & anti-vacuity audit passed completely:** All four unconditional $\sqrt{8n/\pi} + n^{1/4}/44$ binary-ones overshoot theorems (`dyadic_binaryOnes_overshoot_quarter`, `sqrt_nat_binaryOnes_overshoot_quarter`, `sqrt2_binaryOnes_overshoot_quarter`, `phi_binaryOnes_overshoot_quarter`) use `SimpleNormalityKernel.wordCount 2 1 x 1 n` directly, which we independently proved in Lean matches the ordinary greedy binary fractional digit convention `(wordAt 2 1 x k : ℤ) = ⌊2^(k+1) * x⌋ % 2` starting at fractional position `1` (zero off-by-one shift), counts ordinary binary **ones** (`wordAt 2 1 (√2) = 0, 1, ...` and `wordAt 2 1 φ = 1, 0, ...`, with zero reflected-vs-ordinary confusion), uses genuine real `rpow` exponent `(1 / 4 : ℝ)`, and carries no vacuous hypotheses or external arithmetic inputs.
- **Reflected conditional bound audit passed completely:** `reflected_carry_bound`, `deep_iff_pass`, and `reflected_long_eventually` faithfully match Wave II §4's contrary envelope and long-gap weight $G_{\rm long}(N) > N^{3/4}/27$ on every sufficiently large even cut $N = 2X$, including the exact successor $R > N$ beyond the truncation cut and zero contribution from the initial pre-digit segment `k = 0`. Evidence labels cleanly separate `Kernel-verified` (unconditional ordinary overshoots) from `Conditional` (reflected implication).

There are **0 Critical** and **0 Major** findings. Two non-blocking **Minor** items document standard Wave IV integration and evidence-boundary discipline, and four **Nits** note optional polish.

---

## 1. Independent Read-Only Hail Replay, Hashes & Hygiene Audit

### 1.1 Environment, Toolchain & File Integrity

| Item | Local (`C:\Users\chaos\MathematicsResearch`) | Hail (`~/phase38-full-gate`) | Match |
| --- | --- | --- | --- |
| Git branch / `HEAD` | `research/phase-63-classical-digit-distribution` / `03e83e6d96c58511c3ecadd76b2fac546b3adad3` | `p62-math` / `063adf6c1a58aeb3a56ecfaf7587659876b9ebe2` (tracked worktree clean) | Matches receipt |
| `lean-toolchain` | `leanprover/lean4:v4.36.0` (LF SHA-256 `582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`) | `582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a` | Exact (LF) |
| `lakefile.toml` | LF SHA-256 `a482316895e1df65e7e4670ed1f5a22e26bb1f7885f1d820eb55585b3c73b189` | `a482316895e1df65e7e4670ed1f5a22e26bb1f7885f1d820eb55585b3c73b189` | Exact (LF) |
| `lake-manifest.json` | LF SHA-256 `aa7e89e9b70777b6a02b6991832c040ce062934b74a8377b6e2d7586e8de6a13` | `aa7e89e9b70777b6a02b6991832c040ce062934b74a8377b6e2d7586e8de6a13` | Exact (LF) |
| `lake env lean --version` | — | `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)` | Matches receipt |
| `Phase63QuadraticOvershoot.lean` | 87,787 bytes, 1,826 LF, **0 CR**, SHA-256 `708ac9a49277478c34a623a11ee5e935a24e6e47a17576f0f29cb2e52d605b00` | 87,787 bytes, 1,826 LF, **0 CR**, SHA-256 `708ac9a49277478c34a623a11ee5e935a24e6e47a17576f0f29cb2e52d605b00` | Exact (byte-for-byte) |
| `notes/phase63/w3-lean-quad-overshoot-astra.md` | 16,239 bytes, 261 LF, **0 CR**, SHA-256 `4f9b4fc45d445075455ba79d4c27095823a4f16eb83faf700ed1ae0f4c0bc767` | — | Pure LF verified |
| `Phase57QuadraticFamily.lean` | 104,281 bytes, 2,067 LF, **0 CR**, SHA-256 `16e3d58f0fbded06d0b3b3c3a1df2388a90f9fea86ddcb17437ac6060ba75d69` | 104,281 bytes, 2,067 LF, **0 CR**, SHA-256 `16e3d58f0fbded06d0b3b3c3a1df2388a90f9fea86ddcb17437ac6060ba75d69` | Exact (byte-for-byte) |
| `ClassicalDigitBounds.lean` | 151,526 bytes, **0 CR**, SHA-256 `ed9821cfa8ab875d665cd26c2221500b6026665e9cc2d93a0eb48762dae1d016` | 151,526 bytes, **0 CR**, SHA-256 `ed9821cfa8ab875d665cd26c2221500b6026665e9cc2d93a0eb48762dae1d016` | Exact (byte-for-byte) |
| `SimpleNormalityKernel.lean` | LF SHA-256 `bae3c28f737d1044023ac5797204714de450a3b9586a45c9f0c9cadb199aec75` | Raw/LF SHA-256 `bae3c28f737d1044023ac5797204714de450a3b9586a45c9f0c9cadb199aec75` | Exact (LF) |
| `Basic.lean` | LF SHA-256 `14fa9eeb0430cba5706e962a092d454cad5f8ab4336cc2bb5e9323b9b4be1325` | Raw/LF SHA-256 `14fa9eeb0430cba5706e962a092d454cad5f8ab4336cc2bb5e9323b9b4be1325` | Exact (LF) |

Artifact freshness verified on Hail (`~/phase38-full-gate`):
- `NormalityChecker/Phase63QuadraticOvershoot.lean`: 87,787 bytes, mtime `2026-12-12 13:27:37.171418757 -0600` (`19:27:37 UTC`)
- `.lake/build/lib/lean/NormalityChecker/Phase63QuadraticOvershoot.olean`: 109,544 bytes, mtime `2026-12-12 13:27:49.467711244 -0600`
- `.lake/build/lib/lean/NormalityChecker/Phase63QuadraticOvershoot.olean.private`: 8,393,960 bytes, mtime `2026-12-12 13:27:49.731717524 -0600`

### 1.2 Independent Hail Execution Log (All Lean Commands Wrapped in `flock /tmp/p63-lake.lock`)

| Command (in `~/phase38-full-gate`, read-only) | Exit | Wall | User | System | Result |
| --- | ---: | ---: | ---: | ---: | --- |
| `lake env leanchecker NormalityChecker.Phase63QuadraticOvershoot` | 0 | 6.826 s | 3.407 s | 3.448 s | Kernel replay passed cleanly, silent (0 warnings/errors) |
| `lake env lean NormalityChecker/Phase63QuadraticOvershoot.lean` (no `-o`) | 0 | 10.273 s | 63.772 s | 1.569 s | Direct source elaboration & kernel check: 0 warnings, 0 errors |
| `lake env lean --stdin` (`Lean.collectAxioms` on all 297 module constants + 9 upstream theorems + `#print axioms` on all 27 public decls) | 0 | 5.52 s | 4.52 s | 1.32 s | `ALL_MODULE_CONSTS=297`, `PUBLIC_DECLS=27`, `UNION_AXIOMS=[Quot.sound, Classical.choice, propext]`, `BAD_AXIOM_COUNT_ALL=0` |
| `lake env lean --stdin` (9 independent semantic, convention & non-vacuity proofs + environment audit) | 0 | 5.60 s | 4.67 s | 1.33 s | `ENV_AUDIT_OK total=297 public=27 bad=0`, `ALL_INDEPENDENT_AUDIT_CHECKS_PASSED` |

### 1.3 Forbidden-Token Scan

Both local Windows regex scan (whole-word `\b...\b` and raw substring) and Hail `grep -En` scan of `NormalityChecker/Phase63QuadraticOvershoot.lean` returned **0 hits** for all checked tokens:
- `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, `opaque`, `set_option`, `local instance`, `scoped instance`, `trustCompiler`, `Lean.ofReduceBool`, `Lean.trustCompiler`, `Quot.lift`, `Classical.choose`.
- The 64-cell lower-Riemann-sum table (`width_sum` L806, `width_spec` L816) uses `decide +kernel`, which reduces purely in the Lean kernel with no compiler-trust axiom.

---

## 2. Definition Faithfulness & Anti-Vacuity Audit

### 2.1 Binary Digit Convention & Ordinary-vs-Reflected Verification (Critical Check)

All imported definitions were verified both in source files and via `#print` on Hail:
- `NormalityChecker.shift b x n := Int.fract ((b : ℝ) ^ n * x)` (`Basic.lean:15`).
- `NormalityChecker.SimpleNormalityKernel.wordAt b L x n := ⌊(b : ℝ) ^ L * shift b x n⌋₊` (`SimpleNormalityKernel.lean:65`).
- `NormalityChecker.SimpleNormalityKernel.wordCount b L x v N := ((range N).filter fun n => ⌊(b : ℝ) ^ L * shift b x n⌋₊ = v).card` (`SimpleNormalityKernel.lean:69`).
- `NormalityChecker.ClassicalDigitBounds.binaryCoefficient y` maps `0 ↦ 0` and `n + 1 ↦ (wordAt 2 1 y n : ℤ)` (`ClassicalDigitBounds.lean:550`).
- `NormalityChecker.ClassicalDigitBounds.binaryOnes a N := ∑ j ∈ range N, a (j + 1)` (`ClassicalDigitBounds.lean:1585`), bridged by `Phase57QuadraticFamily.binaryOnes_eq_one_count : binaryOnes (binaryCoefficient x) N = ↑(wordCount 2 1 x 1 N)`.
- `NormalityChecker.ClassicalDigitBounds.goldenRatio := (1 + sqrt 5) / 2` (`ClassicalDigitBounds.lean:1693`).

Independent Lean proofs executed on Hail (zero `sorry`) established:
1. **Exact greedy fractional binary digit match (`0`-shift free):** For every `x : ℝ` and `k : ℕ`, `(wordAt 2 1 x k : ℤ) = ⌊(2 : ℝ) ^ (k + 1) * x⌋ % 2`. Hence `n ∈ range N` (`0 ≤ n < N`) indexes genuine fractional positions `1, 2, ..., N` with **zero off-by-one shift**.
2. **Ordinary binary ones confirmed (no reflected confusion):**
   - `wordAt 2 1 (Real.sqrt 2) 0 = 0 ∧ wordAt 2 1 (Real.sqrt 2) 1 = 1` (matching $\sqrt{2} = 1.01101\dots_2$, whereas reflected $2 - \sqrt{2} = 0.10010\dots_2$ begins `1, 0`).
   - `wordAt 2 1 goldenRatio 0 = 1 ∧ wordAt 2 1 goldenRatio 1 = 0` (matching $\varphi = 1.10011\dots_2$, whereas reflected $2 - \varphi = 0.01100\dots_2$ begins `0, 1`).
   - Conversely, `binaryOnes (binaryCoefficient (2 - Real.sqrt 2)) N = wordCount 2 1 (Real.sqrt 2) 0 N` and `binaryOnes (binaryCoefficient (2 - goldenRatio)) N = wordCount 2 1 goldenRatio 0 N`, confirming that `reflected_long_eventually` applied to $z = 2 - \sqrt{2}$ and $z = 2 - \varphi$ genuinely governs the binary **zeros** of $\sqrt{2}$ and $\varphi$ (ones of $2 - x$), matching Wave II §4 verbatim.
3. **Real `rpow` exponent check:** The threshold `sqrt (8 * (n : ℝ) / π) + (n : ℝ) ^ (1 / 4 : ℝ) / 44` uses `Real.rpow` with real exponent `1 / 4 = 0.25` (verified directly in the type and by `monic_unbounded` L1170–1172), not natural integer division `1 / 4 = 0`.

### 2.2 Public Definitions (13/13 Audited Line-by-Line)

| # | Line | Definition | Faithfulness & edge-case check |
| ---: | ---: | --- | --- |
| 1 | L25 | `fiber V s` | `V.filter fun x => x ≤ s ∧ s - x ∈ V`. Explicit `x ≤ s` prevents `ℕ`-subtraction underflow when `0 ∈ V` and `x > s`. `fiber_coeff` (L309) verifies `(fiber V s).card = squareCoefficient a s` (ordered pairs including diagonal). |
| 2 | L28 | `bad V x` | `V.filter fun y => 2 < (fiber V (x + y)).card`. By injectivity of `y ↦ x + y`, `(bad V x).card` equals the number of bad sums incident with `x`, one per sum (`degree`, L355). Exact match to $d(x)$ in W2 §1. |
| 3 | L31 | `starts V h` | `V.filter fun u => u + h ∈ V`. Exact match to $K_h$ in W2 §1. |
| 4 | L33 | `closePairs V l` | `∑ h ∈ Icc 1 l, ((starts V h).card : ℝ)`. `close_rows` (L59) verifies equality with $\#\{(u, v) \in V^2 : u < v \le u + l\}$. Exact match to $C_l(V)$ in W2 §1. |
| 5 | L36 | `extra k` | `↑(k - 2 : ℕ)`. Exact $(k - 2)_+ = \max(0, k - 2)$. |
| 6 | L39 | `excess V M` | `∑ s ∈ range (M + 1), extra (fiber V s).card`. Exact $A_V = \sum_{s \le M} (r_s - 2)_+$ whenever `M` bounds all pair sums of `V`. |
| 7 | L456 | `near V l x` | `V.filter fun u => u ≤ x + l ∧ x ≤ u + l`. Exact closed neighbourhood $V \cap [x - l, x + l]$ (including `x` itself), avoiding `ℕ`-subtraction underflow when `x < l`. |
| 8 | L987 | `columnExcess a N` | `∑ i ∈ range N, max 0 (squareCoefficient a (i + 1) - 2)`. Exact $A(N) = \sum_{s=1}^N (r_s - 2)_+$ with full ordered columns (including diagonals). |
| 9 | L1327 | `bitValue a` | `∑' i : ℕ, (a i : ℝ) / 2 ^ i`. Exact value $\sum_{i \ge 1} a_i 2^{-i} \in [0, 1]$ when `a 0 = 0` and `0 ≤ a i ≤ 1` (`value_sum`, L1329). |
| 10 | L1454 | `deep a T i` | `if T i = 0 ∧ a (i + 1) = 0 ∧ a (i + 2) = 0 then 1 else 0`. Tests the infinite bit sequence `a` at `i + 1` and `i + 2` (including past truncation cut `N`). |
| 11 | L1458 | `gapWeight a T N` | `∑ i ∈ range (N + 1), deep a T i`. Exact $G(N)$ for reflected carries (see §2.3 item 5 below). |
| 12 | L1551 | `gapPart a T N k` | `∑ i ∈ range (N + 1) with binaryOnes a i = k, deep a T i`. Groups deep zero-carry cuts by occupied predecessor count `k = S(i)`. |
| 13 | L1555 | `longGapWeight a T N` | `∑ k ∈ Icc 0 (binaryOnes a N) with (N : ℝ) ^ (1 / 10 : ℝ) / 100 < gapPart a T N k, (gapPart a T N k : ℝ)`. Strict `>` threshold $L = N^{1/10}/100$; exact match to $G_{\rm long}(N)$ in W2 §4. |

### 2.3 Public Theorems (14/14 Audited for Faithfulness & Non-Vacuity)

1. **Finite transposition & excess counting (`reciprocal_transposition` L298, `excess_count` L529):**
   - `reciprocal_transposition`: assumes only `hV : ∀ x ∈ V, x ≤ M` (arbitrary `Finset ℕ`, empty or containing `0`). Proves `3 * ∑ h ∈ Icc 1 M, extra (starts V h).card ≤ ∑ x ∈ V, ((bad V x).card : ℝ) * ((bad V x).card - 1 : ℝ) / 2`. Note that `d * (d - 1) / 2` evaluates cleanly to `0` at `d = 0` and `d = 1`, and equals $\binom{d}{2}$ for all `d : ℕ`. Exact match to W2 §1 (1).
   - `excess_count`: assumes `0 < τ`, `0 ≤ J`, `∀ u ∈ V, ∀ v ∈ V, u + v ≤ M`, `∀ x ∈ V, ((near V l x).card : ℝ) ≤ J`. Iteratively deletes vertices of current recomputed degree `> τ` (`prune` L477, via `Finset.strongInductionOn`), tracking the diagonal-bonus potential `cost` (which actually yields slack `+|V|` before relaxing to `+2|V|`), and returns `W ⊆ V` satisfying W2 §1 (2) verbatim with disjoint excess budgets `excess W M` and `excess V M - excess W M`.
2. **Uniform Abel deficit & Row 1 (`abel_profile_deficit` L717, `uniform_abel_profile` L746, `row_one_excess` L1080):**
   - `abel_profile_deficit`: proves `(binaryPairs a N : ℝ) + (c * z) ^ 2 ≤ c ^ 2 * (π * N / 4) + 2 * c * sqrt N * D + D ^ 2` from `a 0 = 0`, `a ≥ 0`, `c > 0`, `D ≥ 0`, `z > 0`, upper envelope `binaryOnes a j ≤ c * sqrt j + D` (`j ≤ N`), and deficit `binaryOnes a N + 2 * c * z ≤ c * sqrt N`, via clean layer-cake integration (`layer_sum_le`, `quarter_circle_integral`) with no endpoint singularity.
   - `uniform_abel_profile`: upgrades `abel_profile_deficit` to uniform little-oh control `|(binaryOnes a i : ℝ) - c * sqrt i| ≤ ε * sqrt (X k)` for all `i ≤ X k` along any `X k → ∞` and any `c > 0`, under `D k / √(X k) → 0` and `E k / X k → 0`. Exact match to W2 §2 (5) → (3).
   - `row_one_excess`: explicit finite Row 1 bound: for `q ≥ 10^16`, `(X : ℝ) = (q ^ 2) ^ 2` (`q : ℝ` need not be an integer), `binaryOnes a i ≤ leadingConstant * sqrt i + q` and `2 * i - q ^ 3 ≤ binaryPairs a i` (`i ≤ X`), concludes `q ^ 3 / 4 < columnExcess a (2 * X)`. Uses the 64-cell lower Riemann sum (`totalWidth 64 = 556163`, kernel-reduced via `decide +kernel`), giving `closePairs ≥ 0.344 q^4` against the `excess_count` upper bound `≤ 0.3417 q^4 + O(q^3)` at `l = ⌈X/8⌉`, `τ = 11q/10`, `J = 0.805 q^2`.
3. **Headline unconditional $\sqrt{8n/\pi} + n^{1/4}/44$ binary-ones overshoot theorems (L1230–1298):**
   - `dyadic_binaryOnes_overshoot_quarter` (L1230): for any irrational `y` with `0 < y < 1`, `r b C : ℕ`, `0 < C`, `2^r * y^2 + b * y = C`, and every `N : ℕ`, proves `∃ n ≥ N, sqrt (8 * (n : ℝ) / π) + (n : ℝ) ^ (1 / 4 : ℝ) / 44 < (wordCount 2 1 y 1 n : ℝ)`. Independently instantiated on Hail in the nonmonic `b = 0` case `y = √2 / 2`, `r = 1, b = 0, C = 1`, confirming zero division by `b` and full non-vacuity.
   - `sqrt_nat_binaryOnes_overshoot_quarter` (L1264): for every `m : ℕ` with `0 < m` and `¬ IsSquare m`, proves the same strict inequality for `wordCount 2 1 (Int.fract (sqrt m)) 1 n`.
   - `sqrt2_binaryOnes_overshoot_quarter` (L1274) and `phi_binaryOnes_overshoot_quarter` (L1291): zero hypotheses beyond `(N : ℕ)`, proving the strict inequality for `wordCount 2 1 (sqrt 2) 1 n` and `wordCount 2 1 goldenRatio 1 n` respectively.
   - Proof chain audited end-to-end: `column_balance` (L1102, combining Phase 57 `interval_carry_stability` with `2 * max 0 (z - 2) = |z - 2| + z - 2`) → `no_flat_profile` (L1122, combining `row_one_excess` with Phase 57 `pairMass_le_abel_envelope` at allowance `17q/625` using `2^(1/4) ≤ 119/100` and `4 * (8/5) * (71/50) * (17/625) = 0.2471936 < 1/4`) → `monic_unbounded` (L1154, tolerating arbitrary additive constant `K`) → `shifted_monic` (L1198, scaling by `2^r` and translating via `root_translate_positive`, `coefficients_fract`, and `binary_count_dyadic_shift` while preserving the exact constant `1/44`).
4. **Global carry-wall uniqueness (`carry_walls_root` L1347, `carry_walls_unique` L1389):**
   - `carry_walls_root`: assumes `a 0 = 0`, `∀ i, 0 ≤ a i ∧ a i ≤ 1`, and `∀ n, -H < quadraticCarry a H C n ∧ quadraticCarry a H C n < binaryOnes a n` (with `quadraticCarry a H C 0 = -C` by definition in `ClassicalDigitBounds.lean:640`). Unrolls `(T n) * 2^(-n) = -C - ∑_{i ≤ n} (r_i - H a_i)/2^i`, squeezes `(T n) * 2^(-n) → 0` via `-H < T n < S(n) ≤ n`, and equates the limit via Cauchy product `convolution_hasSum` to force `bitValue a ^ 2 - H * bitValue a + C = 0`.
   - `carry_walls_unique`: adds `2 ≤ H` and deduces `bitValue a = bitValue b` from `(v_a - v_b)(v_a + v_b - H) = 0` and `v_a, v_b ≤ 1` (cleanly handling the boundary `H = 2`, where `v_a + v_b = 2` forces `v_a = v_b = 1`).
   - Independently verified non-vacuous in Lean on Hail (`H = 2, C = 1`, `a(n) = 1` for `n ≥ 1`, where `T n = n - 1` satisfies `-2 < n - 1 < n` for all `n`).
5. **Conditional reflected $N^{3/4}/27$ long-weight bound (`reflected_carry_bound` L1530, `deep_iff_pass` L1584, `reflected_long_eventually` L1773):**
   - `reflected_carry_bound`: proves exact finite charge `columnExcess a N ≤ 2 * (binaryPairs a N - 2 * N) + 4 * gapWeight a T N + 98 * binaryOnes a N + 84` under `0 ≤ H ≤ 4`, `0 < C`, `∀ n, -H < T n`, and endpoint `T N ≤ binaryOnes a N + 2`. The constants `98 = 2 + 24 * 4` and `84 = 12 + 24 * 3` match the telescoping of `reflected_step` (L1499) and `trouble_sum` (L1419) exactly.
   - `deep_iff_pass`: under `0 ≤ a i ≤ 1`, `H ≤ 4`, `∀ n, -H < T n`, and actual next occupied position `R > i` (`a R = 1`, `∀ j ∈ (i, R), a j = 0`), proves `deep a T i = 1 ↔ i + 3 ≤ R ∧ T (R - 3) = 0 ∧ ∀ j, i < j → j ≤ R - 3 → squareCoefficient a j = 0`. Notice `H ≤ 4` is sharp (`-H < T (j + 2) ≤ 4 T j` forces `0 ≤ T j` precisely for `H ≤ 4`).
   - **Exact equivalence with Wave II §4's $B_R(N)$ and $G_{\rm long}(N)$ (including successor $R > N$ beyond the cut):**
     - First, every real root `z ∈ [0, 1)` of `z^2 - H z + C = 0` with `0 < H ≤ 4` and `0 < C` is automatically irrational (by the Rational Root Theorem, the only integer in `[0, 1)` is `0`, which forces `C = 0`; the exact three solutions are `(H, C) ∈ {(3, 1), (4, 1), (4, 2)}` giving `2 - φ`, `2 - √3`, `2 - √2`), so every occupied position `p_k` has a genuine finite successor `R = p_{k+1}` (possibly `R > N`).
     - Second, our independent Lean checks on Hail proved:
       1. `gapPart a (quadraticCarry a H C) N 0 = 0` whenever `C > 0`, `a 0 = 0`, `a ≥ 0` (the pre-first-digit segment `k = 0` has strictly negative carry throughout and never enters `gapWeight` or `longGapWeight`).
       2. For consecutive occupied positions `0 < p < R`, `binaryOnes a i = binaryOnes a p ↔ p ≤ i ∧ i < R`. Intersecting with `i ∈ range (N + 1)` gives `[p, min(N, R - 1)]`, on which `deep_iff_pass` identifies `deep a T i = 1` with `T (R - 3) = 0` and `max(p, σ(R - 3)) ≤ i ≤ min(N, R - 3)`. Hence `gapPart a T N k` equals $B_{p_{k+1}}(N) = [\min(N, R - 3) - \max(p, \sigma(R - 3)) + 1]_+$ if $T_{R-3} = 0$ and `0` otherwise — **including the terminal gap where `R > N`**, because `deep` inspects the true infinite sequence `a` and `T`!
   - `reflected_long_eventually`: generalizes W2 §4 (7) to any fixed `K ≥ 0, D ≥ 0` (`S_z(n) ≤ √(8n/π) + K n^(1/10) + D` eventually), derives `-H < T n` and `T n ≤ S(n) + 2` internally from the quadratic equation (`reflected_walls` L1716, no extra carry assumptions needed), and proves `((2 * X : ℕ) : ℝ) ^ (3 / 4 : ℝ) / 27 < longGapWeight ... (2 * X)` for all sufficiently large `X` (using `2^(3/4) ≤ 1.682` and `4 * (1.682/27) = 0.249185... < 1/4`). Independently instantiated on Hail for both `z = 2 - √2` (`H = 4, C = 2`) and `z = 2 - φ` (`H = 3, C = 1`).

### 2.4 Line-Link & Prose Audit of `notes/phase63/w3-lean-quad-overshoot-astra.md`

All 21 source line links in `w3-lean-quad-overshoot-astra.md` (to `Phase63QuadraticOvershoot.lean`, `Phase57QuadraticFamily.lean`, and `ClassicalDigitBounds.lean`) were checked against exact line numbers and match verbatim. All reported SHA-256 hashes, byte counts, LF/CR counts, Lean version string, and `#print axioms` outputs match our independent local and Hail measurements. Evidence labels (`Kernel-verified` vs `Conditional`) and scope disclaimers ("Cross-model review is not independent human peer review", reflected envelope open) are accurate and rigorous.

---

## 3. Itemized Findings

### Critical
None.

### Major
None.

### Minor (Non-Blocking for Wave III; Required at Wave IV Integration)

- **M1. Module not yet wired into `NormalityChecker.lean` or `Audit.lean`.**  
  As expected for an isolated Wave III lane (`w3-lean-quad-overshoot-astra.md` L172 explicitly records that no shared file was changed), `NormalityChecker.lean` does not yet `public import NormalityChecker.Phase63QuadraticOvershoot` and `Audit.lean` does not yet list `#print axioms` entries for its 27 public declarations.  
  *Action at Wave IV:* add `public import NormalityChecker.Phase63QuadraticOvershoot` to `NormalityChecker.lean`, add `#print axioms` lines to `Audit.lean`, refresh the theorem index (`NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean`), and run the full Hail gate (`lake build`, `Audit.lean`, `leanchecker`, `scripts/verify.sh`).

- **M2. Strict evidence-label boundary for unformalized Wave II (`w2-ex-quad-ternary-ac-astra.md`) claims at Wave IV registration.**  
  Both audited files accurately delineate what is kernel-verified vs. conditional. When updating `docs/registry/`, `docs/benchmarks/`, `README.md`, and the manuscript at Wave IV, ensure the following Wave II claims — which are **not** formalized in `Phase63QuadraticOvershoot.lean` — retain their `Paper proof`, `Conditional`, or `External input` labels (never `Kernel-verified`):
  - General non-power-of-two leading coefficient $a y^2 + b y = C$ ($\mu < 2$, W2 §3).
  - Table Row 2 ($c^2 = 4/\pi$, $\alpha = 1/100$) and the conditional ternary $\sqrt{4n/\pi} + n^{1/4}/600$ outer-digit overshoots (W2 §§2, 5).
  - Exact initialized rows (10)–(11) and the cofinal reduced refutation target (13) (W2 §4).
  - Moving-prime gcd transfer (18)–(19) and binary bin separation under Schlickewei's $p$-adic Subspace Theorem (W2 §6, **External input**).

### Nits

- **N1. Benign domain-guard parameters (`_hy₁`, `_hC`, `hm`).**  
  In `dyadic_binaryOnes_overshoot_quarter` (L1230), `_hy₁ : y < 1` and `_hC : 0 < C` are unused in the proof (as `w3-lean-quad-overshoot-astra.md` L69–73 explicitly notes); similarly, `hm : 0 < m` in `sqrt_nat_binaryOnes_overshoot_quarter` (L1264) is implied by `hn : ¬ IsSquare m` (since `IsSquare 0`). Retaining them matches the stated mathematical domain cleanly and introduces no vacuity.
- **N2. Optional bundled `gapPart` interval-length lemma.**  
  `deep_iff_pass` (L1584) certifies the exact pointwise equivalence, while `gapPart a T N 0 = 0` (for `C > 0`) and the fiber identity `binaryOnes a i = k ↔ p_k ≤ i ∧ i < R` are verified in prose (and now confirmed by our independent Lean script). Optionally exporting a bundled `gapPart_eq_clipped_interval` lemma in a future cleanup would expose the exact $B_R(N)$ formula directly in the public API.
- **N3. Third reflected polynomial `(H, C) = (4, 1)` and upper-wall distinction.**  
  `reflected_long_eventually` (L1773) covers all three integer roots in `[0, 1)` with `0 < H ≤ 4, 0 < C`: `(4, 2)` ($2 - \sqrt{2}$), `(3, 1)` ($2 - \varphi$), and also `(4, 1)` ($2 - \sqrt{3}$); Astra's note L150–151 mentions the two target reflected rows `(4, 2)` and `(3, 1)`. Also, `reflected_walls` (L1716) establishes the geometric upper bound `T n ≤ S(n) + 2` needed for `reflected_long_eventually` rather than the strict upper wall `T n < S(n)` used in `carry_walls_root` / `carry_walls_unique` (already noted cleanly in `w3-lean-quad-overshoot-astra.md` L134–137).
- **N4. Environment-based declaration enumeration vs. source-line `sed`.**  
  `w3-lean-quad-overshoot-astra.md` L202 uses `sed -nE "s/^(def|theorem) ..."` to build its `#print axioms` list, which happened to capture all 27 public declarations in this module (confirmed via full `modData.constNames` inspection: 297 total constants, exactly 27 public declarations). Using environment enumeration in Wave IV audit checks prevents silently missing `abbrev`, `noncomputable def`, or `lemma` declarations in future modules.

---

## 4. Complete Axiom Audit Table (All 27 Public Declarations + Module Union + Upstream Inputs)

Independently verified on Hail (`~/phase38-full-gate`, Lean `4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) via both `Lean.collectAxioms` across all **297** constants in `NormalityChecker.Phase63QuadraticOvershoot` and literal `#print axioms` on every public declaration via `lake env lean --stdin`.

### 4.1 All 27 Public Declarations (Source Order)

| # | Line | Kind | Declaration (`NormalityChecker.Phase63QuadraticOvershoot.*`) | Axioms |
| ---: | ---: | --- | --- | --- |
| 1 | L25 | `def` | `fiber` | `propext`, `Classical.choice`, `Quot.sound` |
| 2 | L28 | `def` | `bad` | `propext`, `Classical.choice`, `Quot.sound` |
| 3 | L31 | `def` | `starts` | `propext`, `Classical.choice`, `Quot.sound` |
| 4 | L33 | `def` | `closePairs` | `propext`, `Classical.choice`, `Quot.sound` |
| 5 | L36 | `def` | `extra` | `propext`, `Classical.choice`, `Quot.sound` |
| 6 | L39 | `def` | `excess` | `propext`, `Classical.choice`, `Quot.sound` |
| 7 | L298 | `theorem` | `reciprocal_transposition` | `propext`, `Classical.choice`, `Quot.sound` |
| 8 | L456 | `def` | `near` | `propext`, `Quot.sound` |
| 9 | L529 | `theorem` | `excess_count` | `propext`, `Classical.choice`, `Quot.sound` |
| 10 | L717 | `theorem` | `abel_profile_deficit` | `propext`, `Classical.choice`, `Quot.sound` |
| 11 | L746 | `theorem` | `uniform_abel_profile` | `propext`, `Classical.choice`, `Quot.sound` |
| 12 | L987 | `def` | `columnExcess` | `propext`, `Classical.choice`, `Quot.sound` |
| 13 | L1080 | `theorem` | `row_one_excess` | `propext`, `Classical.choice`, `Quot.sound` |
| 14 | L1230 | `theorem` | `dyadic_binaryOnes_overshoot_quarter` | `propext`, `Classical.choice`, `Quot.sound` |
| 15 | L1264 | `theorem` | `sqrt_nat_binaryOnes_overshoot_quarter` | `propext`, `Classical.choice`, `Quot.sound` |
| 16 | L1274 | `theorem` | `sqrt2_binaryOnes_overshoot_quarter` | `propext`, `Classical.choice`, `Quot.sound` |
| 17 | L1291 | `theorem` | `phi_binaryOnes_overshoot_quarter` | `propext`, `Classical.choice`, `Quot.sound` |
| 18 | L1327 | `def` | `bitValue` | `propext`, `Classical.choice`, `Quot.sound` |
| 19 | L1347 | `theorem` | `carry_walls_root` | `propext`, `Classical.choice`, `Quot.sound` |
| 20 | L1389 | `theorem` | `carry_walls_unique` | `propext`, `Classical.choice`, `Quot.sound` |
| 21 | L1454 | `def` | `deep` | *(none)* |
| 22 | L1458 | `def` | `gapWeight` | `propext`, `Classical.choice`, `Quot.sound` |
| 23 | L1530 | `theorem` | `reflected_carry_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| 24 | L1551 | `def` | `gapPart` | `propext`, `Classical.choice`, `Quot.sound` |
| 25 | L1555 | `def` | `longGapWeight` | `propext`, `Classical.choice`, `Quot.sound` |
| 26 | L1584 | `theorem` | `deep_iff_pass` | `propext`, `Classical.choice`, `Quot.sound` |
| 27 | L1773 | `theorem` | `reflected_long_eventually` | `propext`, `Classical.choice`, `Quot.sound` |

### 4.2 Full-Module Union & Key Upstream Dependencies

| Scope / Constant | Axioms | Nonstandard |
| --- | --- | ---: |
| Union across all 297 constants in `NormalityChecker.Phase63QuadraticOvershoot` (public + private + internal) | `propext`, `Classical.choice`, `Quot.sound` | 0 |
| `Phase57QuadraticFamily.interval_carry_stability` | `propext`, `Classical.choice`, `Quot.sound` | 0 |
| `Phase57QuadraticFamily.pairMass_le_abel_envelope` | `propext`, `Classical.choice`, `Quot.sound` | 0 |
| `Phase57QuadraticFamily.root_translate_positive` | `propext`, `Classical.choice`, `Quot.sound` | 0 |
| `Phase57QuadraticFamily.binaryOnes_eq_one_count` | `propext`, `Classical.choice`, `Quot.sound` | 0 |
| `Phase57QuadraticFamily.binary_count_dyadic_shift` | `propext`, `Classical.choice`, `Quot.sound` | 0 |
| `ClassicalDigitBounds.quadraticTail_hasSum` | `propext`, `Classical.choice`, `Quot.sound` | 0 |
| `ClassicalDigitBounds.binaryCoefficient_hasSum` | `propext`, `Classical.choice`, `Quot.sound` | 0 |
| `ClassicalDigitBounds.binaryPairs_eq_triangle` | `propext`, `Classical.choice`, `Quot.sound` | 0 |
| `ClassicalDigitBounds.squareCoefficient_even_of_no_diagonal` | `propext`, `Classical.choice`, `Quot.sound` | 0 |

---

*Cross-provider AI review is internal review, not independent human peer review.*
