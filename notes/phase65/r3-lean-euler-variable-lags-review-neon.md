# Referee Report R3-Lean-EulerVariableLags-Neon: Cross-Provider Read-Only Hail Lean 4 Audit

- **Referee:** `R3-Lean-EulerVariableLags-Neon` (Antigravity Gemini 4 Neon, xhigh) — cross-provider AI referee.
- **Notice:** Cross-provider AI review is internal review and **not independent human peer review**.
- **Lane & Branch:** Phase 65, Wave III Lean 4 formalization (`NormalityChecker/Phase65EulerVariableLags.lean`, authored by OpenAI Sol) on branch `research/phase-65-classical-repetitions` (HEAD `250deacac3e2a771e6ea40e00ef4a8fb92737f57`), audited strictly read-only on Windows and remote Linux build server `Hail` (`~/phase38-full-gate`, Lean 4.36.0 / Lake 5.0.0-src+611c117).
- **Audited Targets (strictly read-only, verified byte-identical before and after all checks):**
  1. [Phase65EulerVariableLags.lean](../../NormalityChecker/Phase65EulerVariableLags.lean) (`54,341` bytes, `1,100` LF, `0` CR, no BOM, SHA-256 `09a7a08203dcc7635ea6929268a3cb460a4f69d9ee2880369eb8e06c1ad5d22f`)
  2. [w3-lean-euler-variable-lags-sol.md](w3-lean-euler-variable-lags-sol.md) (`29,007` bytes, `404` LF, `0` CR, no BOM, SHA-256 `4b80d4ff92d7361638ef87285c5fa610a3834db4595f8f03e0824fb50a4afb5f`)
- **Upstream Spec Cross-Checked Against:**
  - [w1-e2-euler-lags-astra.md](w1-e2-euler-lags-astra.md) (Appendix B1/B2 & GF-469 linear 2-adic sharpening)
  - [w2-ex-e1e2-astra.md](w2-ex-e1e2-astra.md) (explicit chord tails in bases 2, 4, 6, 10, eventual even-base exclusion, signed last-index estimate, and decimal reverse transfer $C(9 \cdot 10^n) > 418/5$ for $n \ge 449$)
  - Prior Wave I & II blueprint reviews: [r1-e2-euler-lags-review-neon.md](r1-e2-euler-lags-review-neon.md) and [r2-ex-e1e2-review-neon.md](r2-ex-e1e2-review-neon.md)

## Verdict & Finding Counts

**Verdict: Accept.**

| Severity | Count | Summary |
|---|---:|---|
| **Critical** | 0 | None |
| **Major** | 0 | None |
| **Minor** | 0 | None |
| **Nit** | 4 | `n1` (receipt broken fragment anchor `#decimal-c1`); `n2` (`euler_even_base_variable_lag_eventually` omits explicit `1 ≤ w` guard, vacuous only at `w = 0`); `n3` (`base6_c0` and `base10_c0` sharp size thresholds `j = 6, 5` are vacuous on `j ≤ 9` and non-vacuous for all `j ≥ 10`); `n4` (receipt source scan omits `extern`/`set_option` note and audits 32 public declarations rather than all 244 module constants) |

All 29 public source declarations (4 public definitions + 25 public theorems, plus 3 generated `.eq_1` equations = 32 public compiled declarations) and all 244 total module constants (public, internal, private, and generated) pass independent standalone `leanchecker` replay on Hail (`exit=0`, `6.360 s`), depend strictly on subsets of `{propext, Classical.choice, Quot.sound}` (`BAD_AXIOMS=0`), faithfully capture the mathematical claims of Appendix B1, Appendix B2, GF-469 linear 2-adic sharpening, all nine target-chord radix tails, the eventual even-base exclusion, and the two-sided decimal reverse transfer $C(9 \cdot 10^n) > 418/5$ for every $n \ge 449$, and were independently verified non-vacuous via concrete witness instantiation on Hail (`exit=0`, `5.447 s`).

---

## 1. Byte-Exact Identity & Forbidden-Token Scan

### 1.1 Pre- and Post-Audit File Fingerprints (Local Windows & Remote Hail)

| Target | Host | Bytes | LF | CR | BOM | SHA-256 (before & after) | Expected Match |
|---|---|---:|---:|---:|---|---|---|
| `NormalityChecker/Phase65EulerVariableLags.lean` | Windows | 54,341 | 1,100 | 0 | No | `09a7a08203dcc7635ea6929268a3cb460a4f69d9ee2880369eb8e06c1ad5d22f` | Exact, unmodified |
| `NormalityChecker/Phase65EulerVariableLags.lean` | Hail | 54,341 | 1,100 | 0 | No | `09a7a08203dcc7635ea6929268a3cb460a4f69d9ee2880369eb8e06c1ad5d22f` | Exact, unmodified |
| `.lake/build/lib/lean/NormalityChecker/Phase65EulerVariableLags.olean` | Hail | — | — | — | — | `4b6e404c88836048e300226cad339b5b34d389d8ff4712bdb5c47fe539187d83` | Exact, matches receipt |
| `notes/phase65/w3-lean-euler-variable-lags-sol.md` | Windows | 29,007 | 404 | 0 | No | `4b80d4ff92d7361638ef87285c5fa610a3834db4595f8f03e0824fb50a4afb5f` | Exact, unmodified |

Hail `git rev-parse HEAD` verified as `250deacac3e2a771e6ea40e00ef4a8fb92737f57` and `git status --short` verified completely unchanged before and after every Hail invocation (only the four pre-existing untracked Phase 65 `.lean` files: `Phase65DecimalEulerEffective.lean`, `Phase65EulerVariableLags.lean`, `Phase65HigherDegreeCarry.lean`, `Phase65SharpParity.lean`).

### 1.2 Forbidden & Audit-Sensitive Token Scan (`Phase65EulerVariableLags.lean`)

| Token / Pattern | Count | Locations & Assessment |
|---|---:|---|
| `sorry`, `admit`, `axiom`, `native_decide` | 0 | Clean |
| `unsafe`, `implemented_by`, `extern`, `partial` | 0 | Clean |
| `local instance`, `lcProof`, `ofReduceBool`, `trustCompiler` | 0 | Clean |
| `set_option` | 2 | L690 (`set_option maxRecDepth 4096 in` for `base2_c2`), L702 (`set_option maxRecDepth 4096 in` for `base2_c3`) — strictly scoped to single declarations for kernel reduction of `padePair 255` and `padePair 1023`; benign |
| `noncomputable` | 2 | L32 (`cost`), L35 (`chord`) — both return `ℝ` via `distInt`/`Real.exp`/`latticeProfile`; entirely proper |
| `decide +kernel` | 10 | L676, L687, L699, L712, L724, L735, L748, L760, L772 (the nine `(padePair J).1 ≤ (b-1)*b^(j₀-1)` size checks) and L1059 (`(padePair 184).1 ≤ 4*(9*10^449)`) — reduces inside the Lean kernel (not compiler/VM), introducing zero compiler axioms |

---

## 2. Independent Read-Only Hail Kernel Replay & Exhaustive Axiom Audit

All Hail checks ran strictly read-only in `~/phase38-full-gate` via `ssh hail "tr -d '\r' | bash -s"` without invoking `lake build` or writing any files on Hail.

### 2.1 Standalone `leanchecker` Replay

- **Command:** `lake env leanchecker NormalityChecker.Phase65EulerVariableLags`
- **Toolchain:** `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`, `Lake version 5.0.0-src+611c117 (Lean version 4.36.0)`
- **Result:** `exit=0`, `elapsed=6.360 s`, empty stdout and stderr (`<>`).

### 2.2 Exhaustive All-Constant Axiom & Safety Audit (244 Constants via `import all`)

Using `module` + `import all NormalityChecker.Phase65EulerVariableLags` piped to `lake env lean --stdin`, we enumerated **every** constant with `env.getModuleIdxFor? name == some idx` (including public, internal, private, equation, macro, unexpander, and tactic-lifted `_proof_` constants) and ran `Lean.collectAxioms` and `ConstantInfo` safety inspection on every single one (`elapsed=3.134 s`, `exit=0`):

- **Total constants owned by module:** `244` (`32` public, `1` internal `NormalityChecker.Phase65EulerVariableLags.chord._proof_1`, `211` private/generated).
- **Non-standard axioms (`BAD_AXIOMS`):** **`0`**. Every single one of the 244 constants depends strictly on a subset of `{propext, Classical.choice, Quot.sound}`:
  - `21` constants: `[(none)]` (axiom-free, including `cap`, `cap.eq_1`, `indexBound`, `padePair`, `padePair.eq_1`, `padePair.eq_2`, `padePair_eq`, etc.)
  - `13` constants: `[propext]`
  - `140` constants: `[Quot.sound, propext]`
  - `70` constants: `[Classical.choice, Quot.sound, propext]`
- **Constant kind & safety inspection:** `243` safe theorems/definitions (`thm` / `defn(safe)`), `0` `axiomInfo`, `0` `unsafe`, `0` `opaque`. The single `defn(partial)` entry is Lean 4's standard compiler-only recursive helper `_private.NormalityChecker.Phase65EulerVariableLags.0.NormalityChecker.Phase65EulerVariableLags.padePair._unsafe_rec` (axiom-free); an independent dependency graph scan (`info.getUsedConstantsAsSet`) confirmed **`REFS=0`** — **zero** of the other 243 constants in the module reference `padePair._unsafe_rec`.

### 2.3 Verbatim Condensed Hail Audit Transcript

~~~text
=== GIT BEFORE ===
250deacac3e2a771e6ea40e00ef4a8fb92737f57
?? NormalityChecker/Phase65DecimalEulerEffective.lean
?? NormalityChecker/Phase65EulerVariableLags.lean
?? NormalityChecker/Phase65HigherDegreeCarry.lean
?? NormalityChecker/Phase65SharpParity.lean
=== HAIL FILE FINGERPRINTS ===
09a7a08203dcc7635ea6929268a3cb460a4f69d9ee2880369eb8e06c1ad5d22f  NormalityChecker/Phase65EulerVariableLags.lean
4b6e404c88836048e300226cad339b5b34d389d8ff4712bdb5c47fe539187d83  .lake/build/lib/lean/NormalityChecker/Phase65EulerVariableLags.olean
bytes=54341 lf=1100 cr=0 bom=False
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
=== LEANCHECKER REPLAY ===
leanchecker stdout/stderr: <>
leanchecker exit=0 elapsed=6.360 s
=== EXHAUSTIVE ALL-CONSTANT AXIOM AUDIT (import all) ===
TOTAL_CONSTANTS=244 PUB=32 PRIV=211 INTERNAL=1
BAD_KINDS=1
  BAD_KIND: _private.NormalityChecker.Phase65EulerVariableLags.0.NormalityChecker.Phase65EulerVariableLags.padePair._unsafe_rec -> defn(partial)
BAD_AXIOMS=0
AXIOM_BUCKET: 21 x [(none)]
AXIOM_BUCKET: 70 x [Classical.choice, Quot.sound, propext]
AXIOM_BUCKET: 140 x [Quot.sound, propext]
AXIOM_BUCKET: 13 x [propext]
axiom_audit elapsed=3.134 s
=== NON-VACUITY, DEPENDENCY, AND SIGNATURE AUDIT ===
NON_SAFE_CONSTANTS=1
  TARGET=_private.NormalityChecker.Phase65EulerVariableLags.0.NormalityChecker.Phase65EulerVariableLags.padePair._unsafe_rec REFS=0
ALL_NONVACUITY_WITNESSES_VERIFIED
nonvac_audit elapsed=5.447 s
=== FINAL HAIL HASHES & GIT STATUS ===
09a7a08203dcc7635ea6929268a3cb460a4f69d9ee2880369eb8e06c1ad5d22f  NormalityChecker/Phase65EulerVariableLags.lean
4b6e404c88836048e300226cad339b5b34d389d8ff4712bdb5c47fe539187d83  .lake/build/lib/lean/NormalityChecker/Phase65EulerVariableLags.olean
?? NormalityChecker/Phase65DecimalEulerEffective.lean
?? NormalityChecker/Phase65EulerVariableLags.lean
?? NormalityChecker/Phase65HigherDegreeCarry.lean
?? NormalityChecker/Phase65SharpParity.lean
~~~

---

## 3. Hostile Mathematical Faithfulness & Non-Vacuity Audit

### 3.1 Targeted Verification of the Five Mandatory Audit Questions

1. **Upstream Definition Faithfulness (`multiplicity`/`padicValNat`, `2^v ∣ q`, `3 ∣ q`, nearest-integer distance, `wordAt`, fractional digits):**
   - `padeDenominator` (`D`) and `padeNumerator` (`E`) match `GlobalArithmeticBounds.lean:971` and `ClassicalDigitObstructions.lean:30` (`D 0 = D 1 = E 0 = 1`, `E 1 = 3`, $V_{k+2} = (4(k+1)+2)V_{k+1} + V_k$). `eulerEvenDenominator` (`GlobalArithmeticBounds.lean:977`) matches $V_t = (Q_{t+1} + Q_t)/2$ (odd $t$) and $(Q_{t+1} - Q_t)/2$ (even $t$).
   - `multiplicity 2 n` on positive `n : ℕ` coincides with `padicValNat 2 n` (verified via `emultiplicity_nat_two` in `twoPart_le` and `GlobalArithmeticBounds.lean:1447,1610`). Divisibility hypotheses `2^v ∣ q` and `B = 17 → 3 ∣ q` use exact `ℕ` divisibility (`∣`).
   - `distInt y := min (Int.fract y) (1 - Int.fract y)` (`SimpleNormalityKernel.lean:90`) is proven equivalent to the exact two-sided distance to the nearest integer (`near_iff_distInt_le`, `distInt_le_integer`, `distInt_eq_abs_integer`). Thus `cost q = (q : ℝ) * distInt ((q : ℝ) * Real.exp 1)` is faithfully $C(q) = q \|q e\|$.
   - `wordAt b L x n := ⌊(b : ℝ)^L * shift b x n⌋₊` (`SimpleNormalityKernel.lean:65`, `Basic.lean:15` `shift b x n := Int.fract ((b : ℝ)^n * x)`) faithfully encodes the length-$L$ base-$b$ fractional digit block starting at 1-based position $n + 1$ in the floor expansion.
   - `chord U J := max (latticeProfile U J (1/4)) (latticeProfile U J (4*U))` matches $G_J(U) = \max\{g_J(U, 1/4), g_J(U, 4U)\}$ in `w2-ex-e1e2-astra.md` §2.2 identically (verified algebraically against `Phase65DecimalEulerEffective.lean:43-46`).
   - Both Wave I blueprint guards (`m2`: `h₁₀ := by intro h; omega`; `m3`: quadratic `coincidence_sq` rather than linear `Phase64DecimalEuler.noCoincidence`, plus scoped `open Phase63DoublingWindowDiscrepancy (distInt_le_integer)` avoiding the private `hits` collision) are cleanly implemented.

2. **Exactness of GF-469 Cutoffs 16 and 32 (No Off-by-One in $k$ vs $k+1$ or Parity):**
   - Checked `evenDen_linear` (`t > 0`, $2^{v_2(V_t)} \le 8(t+2)$, attained with equality at $t = 2^m - 2, m \ge 2$), `adjacent_power_two_linear` (`j > 0`, $2^r \mid D_{j+1} \pm D_j \Rightarrow 2^r \le 16(j+2)$, attained at $j = 2, r = 6, \text{sgn} = \text{false}$), and `hand_linear`/`coordinates_linear` at `k ≥ 5` with `2^(v+1) ∣ a D_k + h D_{k-1} = 2q`.
   - When `h = ±a` (`a > 0, a^2 < B`), $2^{v_2(a)} \le 2$ ($B=9$) or $4$ ($B=17$), and `adjacent_core_bound` applied at $j = k - 1 \ge 4$ yields $2^{v_2(D_k \pm D_{k-1})} \le 16((k-1)+2) = 16(k+1)$, so dividing $2^{v+1}$ by $2$ gives $2^v \le 16(k+1)$ ($B=9$) and $2^v \le 32(k+1)$ ($B=17$). For the two seven forms ($k \ge 6$ even), $2^{v+1} \le 4(k+2) \Rightarrow 2^v \le 2(k+2) < 16(k+1)$.
   - Positivity $a > 0$ at $k \ge 5$ is sharp ($Q_4 = 1001 < 16 \cdot 71 = 16 Q_3$ fails at $k=4, B=17$, while $4k-2 \ge 18 > 16$ holds for all $k \ge 5$). At $k = 5, B = 9$, `cap B * (k+1) = 96 < 2^v` forces $v \ge 7$, hence $256 = 2^8 \mid 2^{v+1} \mid 2q$ without losing a single bit.
   - Index plumbing in `euler_general_floor_linear` and `euler_general_chord`: `hJ : 4 ≤ J` gives $j \ge 4 \Rightarrow k := j + 1 \ge 5$, and `D (j+1) ≤ 4*q` with `indexBound q H` gives $k = j + 1 \le H \Rightarrow \text{cap } B \cdot (k+1) \le \text{cap } B \cdot (H+1) < 2^v$. Zero off-by-one.
   - Both constants `16` and `32` and strict `<` are sharp for general denominators (attained by $k = 2^m - 1$, odd $m$, $q_9 = Q_k - Q_{k-1}$, $q_{17} = 2 q_9$).

3. **Nine Explicit Chord Tails Across Bases 2, 4, 6, 10 (Exactness & Non-Vacuity):**
   - Independently re-verified all nine `(b, c, B, cap B, w, J, j₀)` tuples in exact rational arithmetic (`fractions.Fraction`) against `w2-ex-e1e2-astra.md` §3.2 ("Target chord $J, j$" column):
     - Every `J` is the exact sharp minimum (`chord(b^c, J) ≤ B/2 - b^c`, and `J - 1` fails whenever `J > 4`).
     - Every `j₀` is the exact sharp minimum for `D (J+1) ≤ (b-1)*b^(j₀-1)` (`j₀ - 1` fails in all 9 cases).
     - All nine were concretely instantiated on Hail via `lake env lean --stdin` with zero `sorry`:
       - `base2_c0` (`J=4, j₀=16`): non-vacuous already at `(j=16, i=7, H=5)`.
       - `base2_c1` (`J=12, j₀=57`): non-vacuous already at `(j=57, i=8, H=13)`.
       - `base2_c2` (`J=255, j₀=2192`): non-vacuous already at `(j=2192, i=13, H=256)` (verified in Lean at `j=2192, i=20, H=4387`).
       - `base2_c3` (`J=1023, j₀=10812`, `Even (j-i)`): non-vacuous already at `(j=10812, i=16, H=1024)` (verified in Lean at `j=10812, i=20, H=21627`).
       - `base4_c0` (`J=4, j₀=8`): non-vacuous already at `(j=8, i=4, H=5)`.
       - `base4_c1` (`J=27, j₀=76`): non-vacuous already at `(j=76, i=5, H=28)` (verified in Lean at `j=76, i=8, H=307`).
       - `base6_c0` (`J=4, j₀=6`): sharp size threshold at `j=6`; start test `32*(H+1) < 2^i` is first satisfiable at `(j=10, i=9, H=7)` and non-vacuous for all `j ≥ 10` (see `n3`).
       - `base6_c1` (`J=114, j₀=330`): non-vacuous already at `(j=330, i=12, H=115)` (verified in Lean at `j=330, i=16, H=1983`).
       - `base10_c0` (`J=4, j₀=5`): sharp size threshold at `j=5`; start test `32*(H+1) < 2^i` is first satisfiable at `(j=10, i=9, H=9)` and non-vacuous for all `j ≥ 10` (see `n3`).

4. **Eventual Even-Base Exclusion (`euler_even_base_variable_lag_eventually`):**
   - For **every** even base $b \ge 2$, taking $w = 1$ (or $w = v_2(b) \ge 1$) satisfies `2^w ∣ b`, yielding a uniform threshold $N$ such that for every $j \ge N$ and **every** $i < j$ (hence every lag $r = j - i \ge 1$, from $r = 1$ up to $r = j - i_0(j)$) meeting `16*(b*j + 4) < 2^(i*w)`, `wordAt b j (Real.exp 1) i ≠ wordAt b j (Real.exp 1) j`.
   - Non-vacuity was machine-checked parametrically on Hail for **all** even $b \ge 2$ (`hb : 2 ≤ b`, `heven : 2 ∣ b`) by showing that for every $j \ge \max(N, 16b + 100)$, $i = j - 1$ satisfies `16*(b*j + 4) < 2^((j-1)*1)` (and likewise every $i \in (\frac{1}{w}\log_2(16(bj+4)), j)$). (See `n2` for the harmless `w = 0` boundary.)

5. **Decimal Reverse Transfer (`euler_decimal_floor_418_fifths_of_449`):**
   - Statement: `∀ {n : ℕ}, 449 ≤ n → (418 : ℝ)/5 < cost (9*10^n)`.
   - Unfolding `cost` and `distInt` genuinely proves that for **every** $n \ge 449$ and **every** integer $p \in \mathbb{Z}$ (including the exact nearest integer $p$ on **either** side of $9 \cdot 10^n e$, not merely one sign),
     $$(9 \cdot 10^n)\,|9 \cdot 10^n e - p| > \frac{418}{5}.$$
   - Confirmed both in the source proof (`signed_coordinates` assumes two-sided `q * |q*e - p| ≤ U` and disposes of both $h < 0$ and $h > 0$ via `(abs_le.mp hY).1` and `(abs_le.mp hY).2`) and by a direct Hail check deriving `∀ {n : ℕ} (hn : 449 ≤ n) (p : ℤ), (418 : ℝ)/5 < ((9*10^n : ℕ) : ℝ) * |((9*10^n : ℕ) : ℝ)*Real.exp 1 - (p : ℝ)|`.
   - Exactness of the threshold `n = 449` and signed index `k = 185` re-verified independently: $257^2 = 66049 > 329566/5$ fails at $k = 184$ and $\le 331362/5$ passes at $k = 185$; $Q_{185} > 36 \cdot 10^{448}$ fails at $n = 448$ and $Q_{185} \le 36 \cdot 10^{449}$ passes at $n = 449$. Reusing Phase 64's `handBound`, `checked (B := 257)`, `decimalMods`, `noException`, and `reject_sound` at `k ≥ 185 ≥ 3` and `n ≥ 449 ≥ 64 ≥ 8` is completely valid because `signed_coordinates` directly proves `0 < a` without needing `positiveCoord`'s `260 ≤ k` guard.

### 3.2 Line-by-Line Faithfulness & Non-Vacuity Table (All 29 Public Source Declarations + 3 `.eq_1`)

| Line | Public Declaration | Spec Correspondence | Faithfulness & Non-Vacuity Verdict |
|---:|---|---|---|
| 28 | `cap` (+ `cap.eq_1`) | $A_9 = 16, A_{17} = 32$ (W1 §1.3, W2 §2.2) | **Faithful.** Exact on constrained domain `B = 9 ∨ B = 17`; axiom-free. |
| 30 | `indexBound` | $K(q) = \max\{k : Q_k \le 4q\} \le H$ (W1 §1.1, W2 §7) | **Faithful.** Exact predicate; axiom-free. |
| 32 | `cost` (+ `cost.eq_1`) | $C(q) = q\|qe\|$ (W1 p. 1, W2 §1) | **Faithful.** Uses exact two-sided `distInt`. |
| 35 | `chord` (+ `chord.eq_1`) | $G_J(U) = \max\{g_J(U, 1/4), g_J(U, 4U)\}$ (W2 §2.2) | **Faithful.** Matches `latticeProfile` algebraically. |
| 50 | `evenDen_linear` | $2^{v_2(V_t)} \le 8(t+2)$ for $t > 0$ (W1 §1.3, GF-469) | **Faithful & sharp.** Equality witnessed at `t = 2` on Hail. |
| 71 | `adjacent_power_two_linear` | $2^r \mid Q_{j+1} \pm Q_j \Rightarrow 2^r \le 16(j+2)$ (W1 §1.3) | **Faithful & sharp.** Equality witnessed at `j = 2, r = 6, sgn = false` on Hail. |
| 120 | `coincidence_sq` | Eq. (1) $Q_t \le q$ and $2^{2v} \le (4t+3) q |qe - p|$ (W1 §1.1, W2 §2.1) | **Faithful & non-vacuous.** Retains quadratic $2^{2v}$; witnessed at `q = 14, v = 1, t = 2, p = 38` on Hail. |
| 159 | `linear_cut_coincidence_sq` | $(B/2)(4H+3) < 2^{2v}$ from `cap B * (H+1) < 2^v` (W1 §1.3) | **Faithful & non-vacuous.** Witnessed for both `B = 9` (`H=5, v=7`) and `B = 17` (`H=5, v=8`) on Hail. |
| 311 | `coordinates_linear` | $|ah| \ge B$ for $k \ge 5$, `cap B * (k+1) < 2^v` (W1 §1.3, W2 §3.1) | **Faithful, sharp & non-vacuous.** Witnessed for `B = 9` (`q=40576, v=7`) and `B = 17` (`q=243456, v=8`) on Hail. |
| 392 | `euler_general_floor` | Appendix B1 Eq. (3) original finite floor (W1 §1.2) | **Faithful & non-vacuous.** Exact parameter match; witnessed at `B=9, J=260, q=2^3000, H=3003` on Hail. |
| 421 | `euler_general_floor_linear` | Appendix B1 Eq. (4) linear cutoff, error $16B^2/(J+1)$ (W1 §1.3) | **Faithful & non-vacuous.** Strict `<`; witnessed with positive LHS at `B=9, J=300, q=2^4000, H=4003` on Hail. |
| 456 | `euler_general_chord` | Direct chord transfer `chord U J ≤ B/2 - U → U < cost q` (W2 §2.2) | **Faithful & non-vacuous.** Witnessed at `B=9, J=4, U=1, q=2^15, H=18` on Hail. |
| 479 | `wordAt_dist` | Equal length-$L$ words $\Rightarrow b^L \|(b^j - b^i)x\| < 1$ (W1 §2.1, W2 §3.2) | **Faithful & non-vacuous.** Witnessed at `b=2, i=0, j=1, L=0` on Hail. |
| 524 | `euler_variable_lag_of_floor` | $b^c \le C(b^j - b^i) \Rightarrow \text{wordAt } b\,(j-c)\,e\,i \ne \text{wordAt } b\,(j-c)\,e\,j$ (W1 §2.1) | **Faithful & non-vacuous.** Witnessed at `b=2, i=7, j=16, c=0` on Hail. |
| 546 | `euler_variable_lag` | Uniform chord variable-lag exclusion (W2 §3.2, §7) | **Faithful & non-vacuous.** Witnessed at `b=2, i=7, j=16, c=0, B=9, H=5, w=1, J=4` on Hail. |
| 566 | `euler_variable_lag_eventually` | Uniform eventual exclusion for $b^c < B/2$ (W1 §2.2) | **Faithful & non-vacuous.** Witnessed for `b=4, c=1, B=17, w=2` on Hail. |
| 605 | `radix_index_bound` | $Q_k < 4 b^j \Rightarrow k \le b j + 3$ (W1 §2.2) | **Faithful & non-vacuous.** Valid for all `b, j, k` with `0 < k`. |
| 614 | `euler_even_base_variable_lag_eventually` | Uniform even-base exclusion at length $j$, `16*(b*j+4) < 2^(i*w)` (W1 §2.2) | **Faithful & non-vacuous** for all even `b ≥ 2` with `1 ≤ w ≤ v_2(b)` (verified parametrically on Hail; see `n2` for `w = 0`). |
| 668 | `euler_variable_lag_base2_c0` | Base 2, $c=0$, $J=4$, $j \ge 16$, $2^i > 16(H+1)$ (W2 §3.2) | **Faithful, sharp & non-vacuous.** Witnessed at `(j=16, i=7, H=5)` on Hail. |
| 680 | `euler_variable_lag_base2_c1` | Base 2, $c=1$, $J=12$, $j \ge 57$, $2^i > 16(H+1)$ (W2 §3.2) | **Faithful, sharp & non-vacuous.** Witnessed at `(j=57, i=8, H=13)` on Hail. |
| 692 | `euler_variable_lag_base2_c2` | Base 2, $c=2$, $J=255$, $j \ge 2192$, $2^i > 16(H+1)$ (W2 §3.2) | **Faithful, sharp & non-vacuous.** Witnessed at `(j=2192, i=20, H=4387)` on Hail. |
| 704 | `euler_variable_lag_base2_c3` | Base 2, $c=3$, even $j-i$, $J=1023$, $j \ge 10812$, $2^i > 32(H+1)$ (W2 §3.2) | **Faithful, sharp & non-vacuous.** Witnessed at `(j=10812, i=20, H=21627)` on Hail. |
| 716 | `euler_variable_lag_base4_c0` | Base 4, $c=0$, $J=4$, $j \ge 8$, $4^i > 32(H+1)$ (W2 §3.2) | **Faithful, sharp & non-vacuous.** Witnessed at `(j=8, i=4, H=5)` on Hail. |
| 728 | `euler_variable_lag_base4_c1` | Base 4, $c=1$, $J=27$, $j \ge 76$, $4^i > 32(H+1)$ (W2 §3.2) | **Faithful, sharp & non-vacuous.** Witnessed at `(j=76, i=8, H=307)` on Hail. |
| 739 | `euler_variable_lag_base6_c0` | Base 6, $c=0$, $J=4$, $j \ge 6$, $2^i > 32(H+1)$ (W2 §3.2) | **Faithful & non-vacuous for all $j \ge 10$.** Witnessed at `(j=10, i=9, H=7)` on Hail (see `n3`). |
| 752 | `euler_variable_lag_base6_c1` | Base 6, $c=1$, $J=114$, $j \ge 330$, $2^i > 32(H+1)$ (W2 §3.2) | **Faithful, sharp & non-vacuous.** Witnessed at `(j=330, i=16, H=1983)` on Hail. |
| 764 | `euler_variable_lag_base10_c0` | Base 10, $c=0$, $J=4$, $j \ge 5$, $2^i > 32(H+1)$ (W2 §3.2) | **Faithful & non-vacuous for all $j \ge 10$.** Witnessed at `(j=10, i=9, H=9)` on Hail (see `n3`). |
| 994 | `euler_signed_floor` | Signed last-index floor $B^2 \le (4k-2)(B - 2U) \Rightarrow U < C(q)$ (W2 §2.3) | **Faithful & non-vacuous.** Witnessed at `B=9, k=5, U=9/4, q=2^13, v=13` on Hail. |
| 1054 | `euler_decimal_floor_418_fifths_of_449` | $C(9 \cdot 10^n) > 418/5$ for every $n \ge 449$ (W2 §6) | **Faithful, exact & non-vacuous.** Two-sided nearest-integer bound verified on Hail for all $n \ge 449$ and all $p \in \mathbb{Z}$. |

---

## 4. Verification Receipt & Evidence-Label Audit (`w3-lean-euler-variable-lags-sol.md`)

- **Evidence labels & scope discipline:** Strictly separates `Kernel-verified`, `Finite certificate`, `Paper proof`, and `Open` (lines 3–9), preserves `BC-16` unchanged, and explicitly discloses that cross-model review is internal review and not independent human peer review.
- **Link check:** All 6 relative file links resolve; 5 of 6 fragment anchors match (1 broken fragment anchor `#decimal-c1` recorded as `n1`).
- **Signatures & hashes:** All 32 public compiled signatures and SHA-256 digests (`09a7a082...` source, `4b6e404c...` Hail `.olean`) match our independent Hail inspection verbatim.

---

## 5. Structured Findings Table

| ID | Severity | Location | Finding | Optional Suggestion |
|---|---|---|---|---|
| `n1` | Nit | [w3-lean-euler-variable-lags-sol.md:7](w3-lean-euler-variable-lags-sol.md#L7) | The link `[Wave II decimal scope](w2-ex-e1e2-astra.md#decimal-c1)` targets `#decimal-c1`, which is not a Markdown heading (`**Decimal \(c=1\).**` at line 31 is bold prose). | Update the fragment to `#L31` or `#4-the-extra-decimal-row-and-its-sparse-exceptions` if editing the receipt later. |
| `n2` | Nit | [Phase65EulerVariableLags.lean:614-617](../../NormalityChecker/Phase65EulerVariableLags.lean#L614-L617) | `euler_even_base_variable_lag_eventually` omits an explicit `1 ≤ w` hypothesis; at `w = 0` (odd `b`), `16*(b*j+4) < 2^0` is vacuously false. For every even `b ≥ 2`, `w = v_2(b) ≥ 1` satisfies `2^w ∣ b` and makes the theorem genuinely non-vacuous for all large `j` and all $i > \frac{1}{w}\log_2(16(bj+4))$. | Harmless and sound as stated; optionally note `w ≥ 1` in the docstring (the receipt at line 24 already states `w ≥ 1`). |
| `n3` | Nit | [Phase65EulerVariableLags.lean:739-742,764-767](../../NormalityChecker/Phase65EulerVariableLags.lean#L739-L742) | In `euler_variable_lag_base6_c0` (`6 ≤ j`) and `euler_variable_lag_base10_c0` (`5 ≤ j`), the lower bounds `6` and `5` are the exact sharp size thresholds for $Q_5 \le (b-1)b^{j-1}$ matching `w2-ex-e1e2-astra.md` §3.2, but the start test `32*(H+1) < 2^i` has no solution `i < j` until `j = 10` (`(j=10, i=9, H=7)` in base 6 and `(j=10, i=9, H=9)` in base 10; non-vacuous for all `j ≥ 10`). | Sound and faithful to the Wave II table; no code change needed. |
| `n4` | Nit | [w3-lean-euler-variable-lags-sol.md:50,114](w3-lean-euler-variable-lags-sol.md#L50) | Line 50 omits `extern` (`0` hits) and `set_option` (`2` benign scoped `maxRecDepth 4096 in` lines at L690, L702); line 114's axiom audit covers the `32` public non-internal declarations rather than all `244` module constants (all `244` independently confirmed axiom-clean on Hail). | Optionally note the two scoped `maxRecDepth` lines if revising the receipt. |

---

*End of referee report. All audited files and Hail state were confirmed byte-identical before and after this read-only audit. Cross-provider AI review is internal review and is not independent human peer review.*
