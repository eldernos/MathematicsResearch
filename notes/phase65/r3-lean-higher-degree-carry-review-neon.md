# Phase 65 · R3-Lean-HigherDegreeCarry-Neon Referee Report

**Referee:** R3-Lean-HigherDegreeCarry-Neon (Antigravity Gemini 4 Neon, Google). Cross-provider relative to the author.
**Author under review:** Phase 65 Wave III (`NormalityChecker/Phase65HigherDegreeCarry.lean`, Codex Sol, OpenAI).
**Branch & base commit:** `research/phase-65-classical-repetitions`, HEAD `250deacac3e2a771e6ea40e00ef4a8fb92737f57` (identical on local Windows host and Hail Linux `~/phase38-full-gate`, zero tracked files modified).
**Scope:** Strictly read-only audit and Hail kernel replay. No existing file was modified locally or on Hail, `lake build` was not executed, no commit was made, and no subagents were spawned. This referee report is the sole file created.

> **Cross-provider AI review is internal review and is not independent human peer review.** It establishes no priority and changes no permanent benchmark status (`BC-01`–`BC-50`), registry entry, or evidence label.

## Verdict: Accept

| Critical | Major | Minor | Nit |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 3 |

- **Exact byte parity & clean hygiene:** `NormalityChecker/Phase65HigherDegreeCarry.lean` matches byte-for-byte locally and on Hail (SHA-256 `a4486ebd571514b329e9b02ea0466761b437fd3ae7a6b73ed1e9a44bf4d1f2f0`, 62,682 bytes, 1,362 LF, 0 CR, no BOM) with zero forbidden tokens and zero `set_option` directives.
- **Read-only Hail kernel replay passed cleanly:** Standalone `lake env leanchecker NormalityChecker.Phase65HigherDegreeCarry` exited `0`, and read-only source elaboration (`lake env lean --stdin < NormalityChecker/Phase65HigherDegreeCarry.lean`) exited `0` with zero errors and zero warnings while leaving the prebuilt `.olean` byte-identical and untouched (SHA-256 `299ddfa7b7640c1f9557117337833d4afe7e74b4072e13fdb5cf96bdf4728a68`, mtime `1797166924`, 115,000 bytes).
- **Exhaustive axiom audit passed across all 227 module-owned constants:** Independent `Lean.collectAxioms` over every declaration attributed to `NormalityChecker.Phase65HigherDegreeCarry` (59 public namespace declarations, 1 cross-namespace lazily generated equational lemma `ConvergenceDynamics.intPrefix.eq_1`, and 167 private/internal helper constants) plus explicit `#check` and `#print axioms` on all 44 source-level public declarations confirmed **0** `unsafe`, `partial`, `axiom`, or `opaque` declarations and **0** disallowed axioms; every declaration depends only on a subset of `{propext, Classical.choice, Quot.sound}`.
- **Statement faithfulness & non-vacuity verified:** All three classical roots, their `(0, 1)` fractional-part polynomial equations, the greedy binary digit/column indexing, the total-index carry recurrence and dyadic-prefix remainder correction, the all-interval lower bounds `(K_d, C_f) ∈ {(3, 116), (3, 104), (12, 5747)}`, the sharp `3/4` excess-retention theorem with both closed-cycle sharpness witnesses, and both exact rational power comparisons are faithful to `w1-h-higher-degree-sol.md` and non-vacuous. Scope boundaries are respected honestly: weak-limit transfer and the `GF-496` 435-leaf quadratic sector cover stay explicitly outside Lean's kernel-verified claims.

---

## 1. Hash, File Hygiene, and Forbidden-Token Audit

### Audited Targets (Read-Only Inventory)

| File | Host | Bytes | LF | CR | BOM | SHA-256 |
|---|---|---:|---:|---:|---|---|
| `NormalityChecker/Phase65HigherDegreeCarry.lean` | Local (Windows) | 62,682 | 1,362 | 0 | absent | `a4486ebd571514b329e9b02ea0466761b437fd3ae7a6b73ed1e9a44bf4d1f2f0` |
| `NormalityChecker/Phase65HigherDegreeCarry.lean` | Hail (`~/phase38-full-gate`) | 62,682 | 1,362 | 0 | absent | `a4486ebd571514b329e9b02ea0466761b437fd3ae7a6b73ed1e9a44bf4d1f2f0` |
| `notes/phase65/w3-lean-higher-degree-carry-sol.md` | Local (Windows) | 30,938 | 438 | 0 | absent | `43bce58b66bc622e3e5a9ab043bc82423f38bdd09c8d8f655d2fb16d3d2232a6` |
| `notes/phase65/w1-h-higher-degree-sol.md` | Local (Windows) | 24,666 | 145 | 0 | absent | `0379173c6dae3548eb8a6fdd34f070ac1b1b4ef2ed9fee6ff0a51d0d39fc9e1d` |

- **Byte match:** Exact SHA-256 and length match between local Windows source, Hail source, and the expected SHA-256 (`a4486ebd...f2f0`).
- **Source declaration counts:** 44 public source-level declarations (16 `def`, 28 `theorem`) and 53 `private` declarations, matching the Wave III receipt (`w3-lean-higher-degree-carry-sol.md:32`).
- **Forbidden-token & metaprogramming scan** (run independently both locally and on Hail):
  - `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `partial`, `set_option`, `opaque`, `extern`, `csimp`, `dbg_trace`, `Lean.ofReduceBool`, `Lean.trustCompiler`, `attribute`, `instance`, `macro`, `elab`, `syntax`, `notation`: **0 hits**.
  - Kernel `decide` appears 15 times on small concrete arithmetic/case subgoals (no `native_decide`); `Classical.choose` / `Classical.choose_spec` appear 2 times (`plastic` definition and `plastic_data`).

---

## 2. Read-Only Hail Kernel Replay & Exhaustive Axiom Audit

All Hail commands were piped as pure-LF scripts via stdin over `ssh hail` against `/home/eldernos/phase38-full-gate` under `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)` on `2026-12-13T13:05Z`.

| Check | Command (Read-Only) | Result |
|---|---|---|
| Git state (before & after) | `git rev-parse HEAD` & `git status --porcelain --untracked-files=no` | HEAD `250deacac3e2a771e6ea40e00ef4a8fb92737f57`; zero tracked modifications before and after |
| Prebuilt `.olean` integrity (before & after) | `stat -c '%Y %s %n'` & `sha256sum .lake/build/lib/lean/NormalityChecker/Phase65HigherDegreeCarry.olean` | Identical before and after: mtime `1797166924`, 115,000 bytes, SHA-256 `299ddfa7b7640c1f9557117337833d4afe7e74b4072e13fdb5cf96bdf4728a68` |
| Standalone kernel replay | `lake env leanchecker NormalityChecker.Phase65HigherDegreeCarry` | Exit `0`, empty stderr/stdout |
| Read-only source elaboration | `lake env lean --stdin < NormalityChecker/Phase65HigherDegreeCarry.lean` | Exit `0`, 0 errors, 0 warnings |
| Exhaustive `Lean.collectAxioms` (module-wide) | MetaM traversal over all constants with `env.getModuleIdxFor? n == some modIdx` | **227** constants checked: `BAD_KIND_COUNT=0`, `BAD_AXIOM_COUNT=0`, exit `0` |
| Explicit `#check` & `#print axioms` | Generated script across all 44 source-level public declarations | Exit `0`; all 44 signatures verified and axioms strictly within `{propext, Classical.choice, Quot.sound}` |

### Breakdown of the 227 Module-Owned Constants

1. **59 non-private declarations in namespace `NormalityChecker.Phase65HigherDegreeCarry`:** exact 1-to-1 match with the 59 entries listed in `w3-lean-higher-degree-carry-sol.md:69-127` (44 source public declarations + 13 `.eq_1` equational lemmas + 2 `cbrtTwo._proof_{1,2}`).
   - Zero axioms (`[]`): `cubicTwoCoeffs`, `plasticCoeffs`, `quarticCoeffs`, `potential` (and their `.eq_1`).
   - `[propext]`: `cbrtTwo._proof_1`, `cbrtTwo._proof_2`.
   - `[propext, Quot.sound]`: `reduced_pair`.
   - `[propext, Classical.choice, Quot.sound]`: all remaining 48 declarations.
2. **1 cross-namespace lazily generated equational lemma:** `NormalityChecker.ConvergenceDynamics.intPrefix.eq_1` (emitted when `unfold intPrefix` ran on `ConvergenceDynamics.intPrefix`); verified safe with axioms `[propext, Classical.choice, Quot.sound]`.
3. **167 private/internal constants:** 53 source `private` declarations plus compiler/tactic auxiliary proofs (`._proof_1_*`, `._simp_1_*`, `binaryCoefficient.match_1.*`, `liftedPotential.eq_1`); all 167 verified safe with zero axioms outside `{propext, Classical.choice, Quot.sound}`.

---

## 3. Statement-Faithfulness & Vacuity Audit

### 3.1 Classical Constants and Fractional-Part Equations (L1072–L1263)

| Constant | Lean Definition | Fractional-Part Theorem | Verification |
|---|---|---|---|
| $\sqrt[3]{2}$ (`BC-05`) | `cbrtTwo := (2 : ℝ) ^ ((1 : ℝ) / 3)` (L1115) | `cbrtTwo_fractional_polynomial` (L1205): $y = \sqrt[3]{2} - 1 \in (0, 1)$, $y^3 + 3y^2 + 3y = 1$ | Exact `Real.rpow` cube root; `cbrtTwo_data` proves $1 < \sqrt[3]{2} < 2$ and $\text{cbrtTwo}^3 = 2$. Matches `cubicTwoCoeffs _ = 3` and `C = 1`. Non-degenerate. |
| Plastic $\rho$ (`BC-06`) | `plastic := Classical.choose plastic_exists` (L1139) | `plastic_unique` (L1157): $\forall x : \mathbb{R},\; x^3 = x + 1 \leftrightarrow x = \rho$; `plastic_fractional_polynomial` (L1217): $y = \rho - 1 \in (0, 1)$, $y^3 + 3y^2 + 2y = 1$ | Uniquely characterizes $\rho$ over all of $\mathbb{R}$ via `plastic_root_gt_one` and cubic factorization; matches `plasticCoeffs = (2, 3)` and `C = 1`. Non-degenerate. |
| $\sqrt{2} + \sqrt{3}$ (`BC-07`) | `sqrtTwoAddSqrtThree := Real.sqrt 2 + Real.sqrt 3` (L1172) | `sqrtTwoAddSqrtThree_fractional_polynomial` (L1229): $y = \sqrt{2}+\sqrt{3} - 3 \in (0, 1)$, $y^4 + 12y^3 + 44y^2 + 48y = 8$ | Exact Mathlib `Real.sqrt`; $7/5 + 8/5 = 3 < x < 4$ and $(x^2 - 5)^2 = 24 \implies x^4 - 10x^2 + 1 = 0$; matches `quarticCoeffs = (48, 44, 12)` and `C = 8`. Non-degenerate. |

- `polyValue_irrational` (L1072): proves `Irrational y` for any `y ∈ (0, 1)` solving a monic integer polynomial `polyValue d b y = c` with `0 < d`, using `IsIntegrallyClosed` on `ℤ` (rational root theorem) to force `y ∈ ℤ`, contradicting `0 < y < 1`. Sound and non-vacuous for all $d \ge 2$.

### 3.2 Greedy Binary Digits, Ordered Tuples, Carry Recurrence, and Prefix Correction (L32–L613, L1265–L1360)

- **Index alignment (zero off-by-one shift verified):**
  - From `Basic.lean:15` and `SimpleNormalityKernel.lean:65–70`, `shift 2 x n = Int.fract (2^n * x)` and `wordAt 2 1 x n = ⌊2 * shift 2 x n⌋₊` is the $(n+1)$-th 1-based greedy binary fractional digit $a_{n+1}$ (0-based `n = 0` gives $a_1 = \lfloor 2\{x\} \rfloor_+$).
  - `onePositions y N` (L32) maps `{i ∈ range N | wordAt 2 1 y i = 1}` via `Nat.succ` to $\{k \in \{1, \dots, N\} : a_k = 1\} = E \cap [1, N]$, and `card_onePositions` (L45) proves `(onePositions y N).card = wordCount 2 1 y 1 N`, matching $S(N)$.
  - `orderedColumn y h j` (L75) counts `(tuples (onePositions y j) h j).card`, i.e., ordered $h$-tuples in $E$ (with repetitions) summing to $j$. Because all $i \in E$ satisfy $i \ge 1$, `tuples_cutoff` (L64) shows cutoff $j$ equals cutoff $N$ for every $N \ge j$, and `ordered_hasSum` (L283) directly certifies $\sum_{j=0}^{\infty} c_j^{(h)} 2^{-j} = y^h$ for $y \in [0, 1)$, confirming exact 1-based exponent alignment.
  - `wordAt_fract`, `wordCount_fract`, and `orderedColumn_fract` (L1265–L1283) correctly identify digits, counts, and ordered columns of `Int.fract x` and `x`, so the named constant theorems apply directly to `cbrtTwo`, `plastic`, and `sqrtTwoAddSqrtThree`.
- **Carry recurrence & total-index vs dyadic-prefix correction:**
  - `carry` (L91) satisfies `carry_zero : T 0 = C` and `carry_succ : T (j + 1) = 2 * T j - R (j + 1)`, where `R j = weightedColumn y d b j = orderedColumn y d j + lowerColumn y d b j`.
  - `carry_eq_truncated_columns` (L337) proves $T_j = 2^j(C - \sum_{n=0}^j R_n 2^{-n})$ (with $R_0 = 0$ for $d > 0$).
  - `carry_tail_hasSum` (L352) proves $T_j = \sum_{k=0}^\infty R_{j+k+1} 2^{-(k+1)}$.
  - `carry_eq_prefix_remainder_add` (L458) proves the exact correction identity between the integer carry and the scaled dyadic-prefix remainder:
    $$T_j = 2^j\left(C - f\left(\frac{\lfloor 2^j y \rfloor}{2^j}\right)\right) + 2^j \sum_{n=j+1}^{dj} \frac{\text{prefixColumn}(y, d, b, j, n)}{2^n}.$$
  - `cbrtTwo_prefix_remainder_at_two` (L1328) certifies at $j = 2$ for $y = \{\sqrt[3]{2}\}$ (where $z_2 = 1/4$, $f(1/4) = 61/64$, $r = 4(1 - 61/64) = 3/16$, while $T_2 = 1$) that $r = 3/16 < T_2$, cleanly documenting the correction to the brief's dyadic-prefix equality.
  - `carry_pos` (L478) proves $1 \le T_j$ for irrational $y \in [0, 1)$ directly via strict monotonicity of `polyValue` on $z_j < y$ and nonnegativity of the prefix-overflow sum.
  - `carry_cap` (L588) proves $T_j \le M_{d-1}(1 + \sum_{h=0}^{d-2} b_h)(1 + S(j)^{d-1})$ with exact moments $M_2 = 11$ and $M_3 = 51$ (`half_moment`, L559), yielding $A_f = 77, 66, 5355$ for the three constants.

### 3.3 All-Interval Lower Bounds and Non-Vacuity (L847–L1068, L1285–L1316)

- **Index correspondence between `Ico U V` and `Ioc U V`:** `charge_interval` (L847) sums step $j \to j+1$ over `j ∈ Ico U V` (consuming `R (j + 1)` and `r (j + 1)`), with unsettled-step set `loss := range e ∪ ((B ×ˢ range (e + 1)).image fun p => p.1 + p.2 - 1)` of size $\le e + (e + 1)|B|$, ensuring every `j ∉ loss` satisfies $j \ge e$ and `j + 1 - i ∉ B` for all $0 \le i \le e$ so `run_dvd` yields $2^e \mid T_j$ and $3 \cdot 2^e \mid R_{j+1}$. Then `sum_succ_Ico` (L957) shifts `∑ j ∈ Ico U V, f (j + 1)` cleanly to `∑ j ∈ Ioc U V, f j`, matching $\sum_{U < j \le V} r_j$ with zero off-by-one error.
- **Exact quantifier order & subtraction safety:** All three concrete theorems (`cbrtTwo_interval_lower` L1286, `plastic_interval_lower` L1297, `sqrtTwoAddSqrtThree_interval_lower` L1308) have exact signature:
  ```lean
  ∀ {U V : ℕ}, U ≤ V →
    K_d * (V - U) ≤ (∑ j ∈ Finset.Ioc U V, orderedColumn x d j) +
      C_f * (1 + wordCount 2 1 x 1 V ^ (d - 1))
  ```
  with `(K_d, C_f) = (3, 116)`, `(3, 104)`, `(12, 5747)`. Because `U ≤ V` is explicit, `V - U` in `ℕ` is untruncated. Both general branches (`k = 1, e = 1` and `k = 2, e = 3`) of `interval_lower` and `interval_excess` are directly instantiated by the three concrete theorems, proving non-vacuity inside the module.
- **Independent arithmetic verification of `herror`:** In `interval_lower` (L1022–L1024), the charge proof's error LHS evaluates to `358 ≤ 464 = 4·116` (for $\sqrt[3]{2}$), `332 ≤ 416 = 4·104` (for $\rho$), and `12998 ≤ 22988 = 4·5747` (for $\sqrt{2}+\sqrt{3}$), matching the W1-H headline constants `116, 104, 5747` cleanly (while the charge proof actually supports tighter constants `90, 83, 3250`).

### 3.4 Sharp `3/4` Excess Retention and Cycle Sharpness Witnesses (L102–L192, L770–L794, L971–L1014)

- `potential` (L102): $D(1) = 4$, $D(4) = -2$, $0$ otherwise; matches W1-H §3 verbatim.
- `reduced_charge` (L112) and `reduced_excess_interval` (L147): for any positive reduced chain $v_{j+1} = 2 v_j - 3 w_j$ ($v_j \ge 1, w_j \ge 0$),
  $$6(V - U) + 9 \sum_{j \in [U, V)} \max(w_j - 1, 0) + 2(v_U - v_V) - D(v_U) + D(v_V) \le 12 \sum_{j \in [U, V)} w_j.$$
  Dividing by 4 gives $\frac{3}{2}(V-U) + \frac{3}{4}\sum 3(w_j - 1)_+ + \text{boundary} \le \sum 3w_j$, with exact cancellation of boundary terms whenever $v_U = v_V$. The 0-based step-weight convention (`Ico U V` for `v (j + 1) = 2 * v j - 3 * w j`) is documented explicitly in the docstring (L146).
- `interval_excess` (L971): lifts this to the polynomial carry system with $g = 2^e$, $3g = d!$, $6g = 4 K_d$, yielding
  $$6g(V - U) + 3 \sum_{U < j \le V} \max(r_j - d!, 0) \le 4 \sum_{U < j \le V} r_j + \text{explicit } O_f(1 + S(V)^{d-1}).$$
  Dividing by 4 retains exactly $\frac{3}{4}$ of the excess above $d!$, matching W1-H §3.
- `reduced_sharp_cycles` (L169): witnesses BOTH periodic positive chains (valid for all `j : ℕ`):
  1. **2-step baseline cycle:** $v_j = 1, 2, 1, \dots$ (`v 2 = v 0`), $w_j = 0, 1, \dots$, $\sum_{j < 2} w_j = 1$, $\sum_{j < 2} (w_j - 1)_+ = 0$. Attains equality $6 \cdot 2 + 9 \cdot 0 = 12 \cdot 1$ with zero excess.
  2. **4-step positive-excess cycle:** $v_j = 2^{j \bmod 4}$ ($1 \to 2 \to 4 \to 8 \to 1$, `v 4 = v 0`), $w_j = 0, 0, 0, 5, \dots$, $\sum_{j < 4} w_j = 5$, $\sum_{j < 4} (w_j - 1)_+ = 4 > 0$. Attains equality $6 \cdot 4 + 9 \cdot 4 = 60 = 12 \cdot 5$ with positive excess.
- `reduced_excess_coefficient_le` (L783): deduces `c ≤ 3 / 4` from any `c : ℝ` satisfying the exact-boundary 4-step reduced-chain inequality, witnessed by `reduced_sharp_cycles.2`.

### 3.5 Radical Comparisons & Scope Honesty (L8–L18, L1319–L1324; `w3-lean-higher-degree-carry-sol.md`)

- `cubic_radical_comparison` (L1319): `(1513653 / 1000000 : ℝ) ^ 3 < 867 / 250` ($867/250 = 3 \cdot 289/250$; independently verified maximal at 6 decimals since $1.513654^3 > 867/250$).
- `quartic_radical_comparison` (L1323): `(1936180 / 1000000 : ℝ) ^ 4 < 1756683 / 125000` ($1756683/125000 = 12 \cdot 585561/500000$; independently verified maximal at 6 decimals since $1.936181^4 > 1756683/125000$).
- **Scope honesty:** Both the Lean module header (`Phase65HigherDegreeCarry.lean:15-17`) and the Wave III receipt (`w3-lean-higher-degree-carry-sol.md:3,20`) explicitly restrict the `Kernel-verified` claim to the finite carry, fractional-part, excess-retention, cycle, and rational comparison theorems, while keeping the weak-limit transfer (`Paper proof`) and `GF-496` 435-leaf quadratic sector cover (`Finite certificate`) outside Lean. All 5 markdown links in `w3-lean-higher-degree-carry-sol.md` resolve cleanly to existing files and headings.

---

## 4. Structured Findings Table

| ID | Severity | Location | Finding | Actionable Fix |
|---|---|---|---|---|
| **N1** | Nit | `notes/phase65/w3-lean-higher-degree-carry-sol.md:20` | States *"Cross-model review is internal AI review only."* without the standing-rule phrase *"not independent human peer review"* (and omits an explicit "no benchmark status changes" note, relying on the linked `w1-h-higher-degree-sol.md`). | Update the sentence to *"Cross-model review is internal AI review only and is not independent human peer review."* and optionally add *"No permanent benchmark status changes."* |
| **N2** | Nit | `NormalityChecker/Phase65HigherDegreeCarry.lean:3` | `public import NormalityChecker.Phase57QuadraticFamily` has zero direct symbol references in the file; only its transitive public import `NormalityChecker.ClassicalDigitBounds` is used. | Narrow L3 to `public import NormalityChecker.ClassicalDigitBounds` if touched in a future cleanup wave (no soundness effect). |
| **N3** | Nit | `notes/phase65/w3-lean-higher-degree-carry-sol.md:30,32,68-128` | The receipt's namespace enumeration covers all 59 public declarations in `NormalityChecker.Phase65HigherDegreeCarry`, which is accurate as described, but does not mention the 1 cross-namespace lazily generated equational lemma (`NormalityChecker.ConvergenceDynamics.intPrefix.eq_1`) attributed to the module in its `.olean` (verified safe with `[propext, Classical.choice, Quot.sound]` by this audit). | In future receipt scripts, also report the module-index total (`env.getModuleIdxFor? n == some modIdx`) alongside the namespace listing for full transparency. |

---

## 5. Non-Blocking Suggestions for Wave IV / Later Phases

- **Tighter charge constants & named excess theorems:** `interval_excess` yields tighter explicit error constants `(90, 83, 3250)` than the W1-H pairing constants `(116, 104, 5747)` instantiated in `*_interval_lower`; Wave IV or a follow-up cleanup could optionally expose named `*_interval_excess` theorems and the elementary all-$N$ lower bound $S(N) \ge (K_d N)^{1/d} - C_f$ (via $U = 0$ and binomial expansion, needing no measure theory).
- **Asymptotic sharpness corollary:** Because `reduced_sharp_cycles.2` is periodic over all `j : ℕ`, repeating the 4-cycle $m$ times immediately shows no coefficient $c > 3/4$ can hold even up to an arbitrary additive $O(1)$ error, strengthening `reduced_excess_coefficient_le` beyond the exact-boundary length-4 statement if ever needed.

---

*Audit completed read-only on `2026-12-13`. All audited target files and the Hail `.olean` were confirmed unchanged. Cross-provider AI review is internal review and is not independent human peer review.*
