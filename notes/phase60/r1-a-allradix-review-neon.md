# Phase 60 Track A Cross-Provider Skeptical Audit (`R1-A-AllRadixLogPi-Neon`)

**Verdict: `Accept with minor fixes`** (0 Critical, 0 Major, 3 Minor, 2 Nit).

**Provenance notice.** This report is a cross-provider AI audit (`R1-A-AllRadixLogPi-Neon`, Gemini 4 Neon) performed strictly read-only against the Phase 60 Track A note, its exact Python verifier, and the isolated Hail replay checkouts. **Cross-provider AI review is not independent human peer review.**

**Audited targets (read-only; zero edits made, zero git commits):**
1. [`notes/phase60/w1-a-allradix-logpi-sol.md`](w1-a-allradix-logpi-sol.md)
2. [`scripts/phase60_w1_a_allradix_sol.py`](../../scripts/phase60_w1_a_allradix_sol.py)
3. Hail `~/p60-ext-replay/` (read-only inspection and `lake env lean --stdin` / `lake env leanchecker -v` re-verification only)

---

## Executive Summary

All core mathematical theorems, external Lean replays, registry novelty boundaries, Wave II handoffs, and exact Python certificates in [`w1-a-allradix-logpi-sol.md`](w1-a-allradix-logpi-sol.md) and [`scripts/phase60_w1_a_allradix_sol.py`](../../scripts/phase60_w1_a_allradix_sol.py) withstand independent skeptical audit:

- **A1 (Hail external replay — PASS):** Both isolated Hail checkouts retain their exact pinned Git `HEAD` SHAs with zero modifications to tracked files. Independent forbidden-token scans (including `ofReduceBool`, `sorryAx`, `trustCompiler`, `skipKernelTC`, `extern`, and suspicious `set_option` directives) across all 912 tracked `.lean` files in Krisman and all 873 tracked `.lean` files in Yu found zero non-comment occurrences. Independent `lake env lean --stdin` type and `#print axioms` checks confirmed exact declaration types and ONLY `[propext, Classical.choice, Quot.sound]` for `MuBLog.StatementB`, `MuBLog.theoremB`, `MuBLog.theoremB_linear`, `PiPower.prime_support_bound`, and `PiPower.power_bound`. Independent `lake env leanchecker -v` re-runs exited 0 on `MuBLog.Statements MuBLog.Final` (Krisman) and `Main` (Yu). GitHub API comparison confirmed 0 subsequent commits on Krisman `master` and exactly the 4 non-proof metadata/doc commits reported on Yu `main`.
- **A2 (All-radix discrepancy bridge — PASS):** Independent re-derivation of the nonhit radix recurrence (§1), Krisman/Yu specializations including full rational-affine classes and sign/unreduced-numerator handling (§2), every-start waiting bound `(1 + ε)p + C`, type-exact compatibility with `NormalityChecker.Phase56ClassicalRecurrence.tendsto_radix_gap_of_all_waits`, paper packing summary, 718-record registry comparison (`GF-402`, `GF-501`, `GF-495`, `CC-19`, `GF-441`, `GF-447`, `GF-522`, `GF-72`, `CC-05`, `OB-05`, `OB-10`, `OB-07`, `OB-12`), quantifier order, and evidence-label separation all check out.
- **A3 (Local handoffs to B and E — PASS with minor exposition fix):** The general proportional-window and superlogarithmic counting lemma, $1/5$ lag count, both restored Taylor heads $U_n^{(r)}$ ($r \in \{1, 3\}$), the $4/17$ two-run dynamics and denominator-15 approximation, rounded hexadecimal BBP heads for $\pi$, and the $\{2, 3\}$-smooth enclosure agreement on $W_q$ are all mathematically sound. One minor exposition omission in §4 (`w1-a-allradix-logpi-sol.md:104`) leaves $0 < X - f < 2^{-t}$ implicit when placing $X = R + S$ inside the shifted bracket.
- **Script replay & AST audit (PASS):** Local `python -I -B` and `python -I -B -O` replays both exited 0 with empty stderr and byte-identical 177-byte ASCII stdout matching every SHA-256 digest reported in §8; independent AST inspection found zero `ast.Assert`, zero `ast.Div`, and zero `float`/`complex` literals, names, or attributes.

---

## Findings Register

| ID | Severity | Location | Summary |
|---|---|---|---|
| **F-01** | **Minor** | [`w1-a-allradix-logpi-sol.md:104`](w1-a-allradix-logpi-sol.md#L104), [`L119`](w1-a-allradix-logpi-sol.md#L119) | §4 omits the Phase 59 inequality $0 < X - f < 2^{-t}$ needed to place $X = R + S$ (not merely $R + s_q$) inside $(s_q + x_-, s_q + x_+)$ so that $\|X - (s_q + k/2^{w+2})\| < E_q$ with the exact displayed constant $E_q$. |
| **F-02** | **Minor** | [`w1-a-allradix-logpi-sol.md:203-204`](w1-a-allradix-logpi-sol.md#L203-L204) | §7's documented 6-token grep list omits `ofReduceBool` (though `#print axioms` already catches `Lean.ofReduceBool`/`Lean.trustCompiler`/`sorryAx`, and our independent Hail scan confirmed 0 occurrences). |
| **F-03** | **Minor** | [`w1-a-allradix-logpi-sol.md:177`](w1-a-allradix-logpi-sol.md#L177), [`L195`](w1-a-allradix-logpi-sol.md#L195) | Wave III Lean blueprint note: `Phase60AdapterCheck.lean` proves `RadixApprox b (↑g * x)` for `g : ℕ`, `0 < g` (needing a 1-line `Nat.cast_sub` cast for `((b : ℝ) - 1) * x`), and does not yet formalize the rational-affine adapter `u * x + v` ($u, v \in \mathbb{Q}, u \ne 0$) needed if Wave III covers the headline affine class in Lean. |
| **F-04** | **Nit** | [`w1-a-allradix-logpi-sol.md:78`](w1-a-allradix-logpi-sol.md#L78) | The restored Taylor head recurrence $U_t^{(r)} = 4^{t-p} U_p^{(r)}$ holds for $p$ past the line 76 cutoff (explicitly $p \ge 9$ for $r = 3$, $p \ge 3$ for $r = 1$); adding "(for $p \ge 9$)" makes line 78 self-contained. |
| **F-05** | **Nit** | [`w1-a-allradix-logpi-sol.md:197`](w1-a-allradix-logpi-sol.md#L197) | Unlike `Phase60AdapterCheck.lean` and `Phase60NonhitCheck.lean` (archived and hashed at line 195), the same-environment test importing `Main` is not preserved as a file/log under `~/p60-ext-replay/`. Independent stdin replay on Hail confirmed it passes with `[propext, Classical.choice, Quot.sound]`. |

### Detailed Discussion of Findings

- **F-01 (`Minor`, `w1-a-allradix-logpi-sol.md:104, 119`):** Line 104 displays only $f - s_q - 2^{1-3q}/(3q) < R < f - s_q + 2^{-t}$ and then concludes that for a boundary $k/2^{w+2}$ between the endpoints, the distance from $s_q + k/2^{w+2}$ to $X$ is at most the bracket width $E_q = (2/(3q) + 1/16)2^{-3q}$. Adding $s_q$ to the displayed bracket places $R + s_q$ (not $X = R + S$) inside $(f - 2^{1-3q}/(3q), f + 2^{-t})$. The stated inequality $|X - (s_q + k/2^{w+2})| < E_q$ is **true**, because Phase 59 B1's anchor satisfies $0 < X - f < 2^{-t}$ ([`w1-b1-log-short-hits-sol.md:76`](../phase59/w1-b1-log-short-hits-sol.md#L76)), which puts $X \in (f, f + 2^{-t}) \subset (f - 2^{1-3q}/(3q), f + 2^{-t})$ directly. (Even without $0 < X - f < 2^{-t}$, adding $S - s_q < 2^{1-3q}/(3q)$ would only change $2/(3q)$ to $4/(3q)$, still giving $< 2^{-3q}$ for $q \ge 9$ since $4/27 + 1/16 = 91/432 < 1$.) Explicitly citing $0 < X - f < 2^{-t}$ in line 104—and noting on line 119 that B2's alternative anchor also satisfies $0 < X - f < 2^{-t_*}$ (or $|X - (R+s_q)| = S - s_q = O(2^{-3q})$)—makes the step airtight on first reading.
- **F-02 (`Minor`, `w1-a-allradix-logpi-sol.md:203-204`):** Line 203 lists six tokens (`axiom`, `sorry`, `admit`, `native_decide`, `unsafe`, `implemented_by`) and omits `ofReduceBool`. Our independent Hail scan checked `\b(sorry|sorryAx|admit|axiom|native_decide|ofReduceBool|implemented_by|unsafe|trustCompiler|skipKernelTC|extern)\b` plus substring checks for `(sorryAx|ofReduceBool|implemented_by|native_decide|trustCompiler|skipKernelTC)` and suspicious `set_option` directives; all returned zero non-comment hits in both repositories. Updating line 203 to record `ofReduceBool` aligns the note with the audit checklist.
- **F-03 (`Minor`, `w1-a-allradix-logpi-sol.md:177, 195`):** Accurate as written regarding what `Phase60AdapterCheck.lean` checks, but for Wave III implementation note two small adapter gaps: (i) composing `radixApprox_of_smoothBound` (for `g : ℕ`, `0 < g`) with `radixHitWait_of_radixApprox` (which expects `((b : ℝ) - 1) * x`) requires the one-line cast `Nat.cast_sub (by omega)` at `g = b - 1`; (ii) formalizing the full rational-affine classes $u \log s + v$ and $u \pi + v$ (rather than only $\ln 2$ and $\pi$) requires a rational-affine adapter covering $u = A/d$ ($A \in \mathbb{Z} \setminus \{0\}$) and $v = B/d$, which is proved on paper in §2 but not yet prototyped in `Phase60AdapterCheck.lean`.
- **F-04 (`Nit`, `w1-a-allradix-logpi-sol.md:78`):** Explicitly note the $p \ge 9$ cutoff (already implied by "for all large $n$" in line 76 and "all large $p$" in line 84): $3(2/(2n+1) + 1/(2n+2)) = 53/102 > 1/2$ at $n = 8$, and $177/380 < 1/2$ for all $n \ge 9$.
- **F-05 (`Nit`, `w1-a-allradix-logpi-sol.md:197`):** `adapter-build.log` and `adapter-check.log` on Hail are identical 213-byte logs checking only `radixApprox_of_smoothBound`, so the same-environment test importing `Main` is not saved as a replay artifact on Hail. We independently executed that exact test via `lake env lean --stdin` in `~/p60-ext-replay/yu` and confirmed `RadixApprox 2 Real.pi` and `RadixApprox 4 (3 * Real.pi)` both typecheck from `PiPower.prime_support_bound` with `[propext, Classical.choice, Quot.sound]`.

---

## Detailed Audit Results

### A1. Independent Read-Only Hail Verification of Upstream External Pins

All checks were executed strictly read-only on Hail (`~/p60-ext-replay/`) without creating or editing any files.

#### 1. Git pins, working-tree cleanliness, toolchains, and Mathlib pins

| Check | Krisman (`~/p60-ext-replay/krisman`) | Yu (`~/p60-ext-replay/yu`) | Match note? |
|---|---|---|---|
| `git rev-parse HEAD` | `7c531763a45e8d40ad13b902afd3579614e035c6` | `96ae451c6e9d88c68289832334c981ebd6b1bf74` | Exact |
| Tracked modifications (`git status --short`) | None (`?? Phase60KrismanAudit.lean` only) | None (`?? Phase60{AdapterCheck,MathlibApi,NonhitCheck,YuAudit}.lean` only) | Exact |
| `lean-toolchain` & `lean --version` | `v4.34.1`, commit `5045d0056413266e57c625dcd7c365b10e377c52` | `v4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` | Exact |
| Mathlib pin (`lake-manifest.json` & `.lake/packages/mathlib`) | `d13f23b723b8a846827a245b89c10fc7d3f11612` | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (matches local repo `lake-manifest.json:8`) | Exact |
| Tracked `.lean` count | 912 | 873 | Exact |
| Local `lake build` compilation scope | 881 upstream/vendored modules compiled from source (1,313.31 s); 8,907 cached Mathlib files decompressed (99.54 s) | 872 upstream/vendored modules compiled from source (2,116.44 s); 9,116 cached Mathlib files decompressed (75.96 s) | Exact |

#### 2. Independent forbidden-token and `set_option` scan

Scanning all tracked `.lean` files via Python on Hail for:
- Whole-word regex `\b(sorry|sorryAx|admit|axiom|native_decide|ofReduceBool|implemented_by|unsafe|trustCompiler|skipKernelTC|extern)\b`
- Substring regex `(sorryAx|ofReduceBool|implemented_by|native_decide|trustCompiler|skipKernelTC)`
- Suspicious `set_option` regex `set_option\s+.*(skip|kernel|trust|sorry|unsafe|compiler|debug)`

Results:
- **Krisman (912 files):** 5 whole-word matches, 0 substring matches, 0 suspicious `set_option` matches. Inspecting surrounding lines confirmed all 5 matches lie strictly inside `/-! ... -/` module docstrings (`vendor/rational_log/AdapterAxiomAudit.lean:23`, `DistinctMultiplicativeAmple.lean:14`, `DistinctMultiplicativeGlobal.lean:13`, `DistinctMultiplicativeStatement.lean:8`, `Round2MainTypeChecker.lean:6`).
- **Yu (873 files):** 0 whole-word matches, 0 substring matches, 0 suspicious `set_option` matches.

#### 3. Independent `#check`, `#print axioms`, `leanchecker`, and log-hash verification

Running `lake env lean --stdin` directly inside each Hail checkout confirmed:
- **Krisman (`Lean 4.34.1`):**
  - `MuBLog.StatementB : Prop`, unfolding to:
    `∀ (s : ℚ), 0 < s → s ≠ 1 → ∀ (u : ℚ), u ≠ 0 → ∀ (v : ℚ) (S : Finset ℕ) (ε : ℝ), 0 < ε → ∃ Q, ∀ (q : ℕ), Q ≤ q → q.primeFactors ⊆ S → ∀ (p : ℤ), ↑q ^ (-(1 + ε)) < |↑u * Real.log ↑s + ↑v - ↑p / ↑q|`
  - `MuBLog.theoremB : MuBLog.StatementB`
  - `MuBLog.theoremB_linear : MuBLog.StatementB_linear`
  - Axioms for all three: `[propext, Classical.choice, Quot.sound]`.
  - Independent `lake env leanchecker -v MuBLog.Statements MuBLog.Final`: exited 0 (`replaying MuBLog.Final`, `replaying MuBLog.Statements`).
- **Yu (`Lean 4.36.0`):**
  - `PiPower.prime_support_bound (S : Finset ℕ) (hS : ∀ r ∈ S, Nat.Prime r) (ε : ℝ) (hε : 0 < ε) : ∀ᶠ (q : ℕ) in Filter.atTop, q.primeFactors ⊆ S → ∀ (p : ℤ), ↑q ^ (-(1 + ε)) < |Real.pi - ↑p / ↑q|`
  - `PiPower.power_bound (b : ℕ) (hb : 2 ≤ b) (ε : ℝ) (hε : 0 < ε) : ∀ᶠ (n : ℕ) in Filter.atTop, ∀ (p : ℤ), ↑(b ^ n) ^ (-(1 + ε)) < |Real.pi - ↑p / ↑(b ^ n)|`
  - Axioms for both: `[propext, Classical.choice, Quot.sound]`.
  - Independent `lake env leanchecker -v Main`: exited 0 (`replaying Main`).
  - Independent re-run of `lake env lean Phase60AdapterCheck.lean` and `lake env lean Phase60NonhitCheck.lean`: both exited 0 with `[propext, Classical.choice, Quot.sound]`.
  - Independent same-environment test (`import Main` + `radixApprox_of_smoothBound` applied to `PiPower.prime_support_bound` at `(b=2, g=1)` and `(b=4, g=3)`): both `RadixApprox 2 Real.pi` and `RadixApprox 4 (3 * Real.pi)` exited 0 with `[propext, Classical.choice, Quot.sound]`.

All reported SHA-256 digests under `~/p60-ext-replay/` match verbatim:
- `krisman-axioms.log`: `db2573bbec7af3202bca535058346cf8716d37adf8b5cf5483c03a1d0e3ea978`
- `krisman-leanchecker.log`: `848f7826d990ae1d107276223fe40f820e202685de1e328838406aae18946485`
- `yu-axioms.log`: `0538a9f25289f44165b1cbb2d0edc965bd568ff9a619718e32ed1d09ad7ba71c`
- `yu-leanchecker.log`: `e159814ea5aa587331297f6fa4644918f5c86603aeca1dda8b6ce03492a9102c`
- `yu/Phase60AdapterCheck.lean`: `3fe42deb7fba4e812176d999fc1582fc1c6e69f8f1d4244763220db5101f54ca`
- `yu/Phase60NonhitCheck.lean`: `4c275c412f46f7fa56af936b50851031eb083fa2c04b082fb17add71342b5194`

#### 4. Subsequent upstream commits & kernel boundary separation

- **Upstream commits since pins (verified via GitHub Compare API):**
  - `telaviv/log-base-b-irrationality-exponent`: `identical` (`ahead_by: 0`) from `7c53176...` to `master`.
  - `YinkaiYu/pi-base-b-irrationality-exponent`: `ahead_by: 4` (`76f2f26`, `e7983df`, `c6867a0`, `9b4e219`) from `96ae451...` to `9b4e219...`, modifying ONLY `CITATION.cff`, `README.md`, `docs/README.md`, `paper/main.html`, and `scripts/export_paper.py`. Lean sources, toolchain, Lake files, and TeX are untouched.
- **Kernel-boundary honesty:** Correctly separated throughout §§6–7:
  - Lean 4.34.1 kernel checks Krisman's leaf (`MuBLog.theoremB`) during `lake build` (compiling all 881 upstream/vendored modules against cached Mathlib) plus `leanchecker -v MuBLog.Statements MuBLog.Final` (module-level replay against compiled imports, not `--fresh` Mathlib replay).
  - Lean 4.36.0 kernel checks Yu's leaves (`PiPower.prime_support_bound`, `PiPower.power_bound`) similarly during `lake build` + `leanchecker -v Main`, and separately checks this repository's `Phase56ClassicalRecurrence.tendsto_radix_gap_of_all_waits` and the Hail scratch bridge theorems (`Phase60AdapterCheck.lean`, `Phase60NonhitCheck.lean`).
  - The note explicitly acknowledges (line 179, line 181) that no end-to-end single-environment kernel proof of the named-constant discrepancy theorem is yet in the repository, and therefore classifies the combined named-constant theorem as **Paper proof using External input** (and **Conditional** when separated from the external leaves).

---

### A2. Independent Mathematical Re-Derivation of the All-Radix Discrepancy Bridge

1. **Nonhit radix recurrence (§1, lines 13–24) — VERIFIED.**
   - With $b \ge 2$, $g = b - 1 \ge 1$, $z = gx$, $s_b = 1/(b+1) \le 1/3 < 1/2$, $y_j = \{b^j x\}$, we have $y_{j+1} - y_j \equiv b^j z \pmod{\mathbb{Z}}$ and $\|y\| = \mathrm{distInt}(y) = \min(\{y\}, 1 - \{y\})$.
   - If $\|b^j z\| < s_b$ for all $j \in [p, t]$ ($0 \le p \le t$), each nearest integer $m_j$ is unique (since $2s_b \le 2/3 < 1$) and $e_j = b^j z - m_j$ satisfies $|e_j| < s_b$. On each internal edge $p \le j < t$, the integer $m_{j+1} - b m_j = b e_j - e_{j+1}$ satisfies $|b e_j - e_{j+1}| < (b+1)s_b = 1$, hence vanishes: $m_{j+1} = b m_j$, $e_{j+1} = b e_j$.
   - Inductively $m_t = b^{t-p} M$ ($M = m_p$), so $|z - M/b^p| = b^{-t}|b^t z - m_t| = b^{-t}|e_t| < s_b b^{-t}$.
   - **Edge cases verified:** $b = 2$ ($s_2 = 1/3$, strict inequality $< 3 \cdot (1/3) = 1$ holds); $p = 0$ ($b^0 = 1$, $M = m_0$); $t = p$ (zero edges, holds directly); negative $z$ or $M \le 0$ (signed error symmetric); unreduced $M/b^p$ (accepted by both upstream leaves since both quantify `∀ p : ℤ`); uniqueness of $M$ ($|M_1 - M_2| < 2s_b b^{p-t} \le 2/3 < 1$); strictness at boundary ($z = s_b$ gives $e_0 = +s_b, m_0 = 0$ and $e_1 = -s_b, m_1 = 1$, breaking $m_1 = b m_0$).

2. **Krisman specialization (§2, line 36) — VERIFIED.**
   - For $x = u \log s + v$ ($s, u, v \in \mathbb{Q}$, $s > 0$, $s \ne 1$, $u \ne 0$), $z = g x = (gu)\log s + gv$ has $gu \in \mathbb{Q} \setminus \{0\}$ since $g \ge 1$. Applying `MuBLog.theoremB` with $(s, gu, gv)$, $S = b.\mathrm{primeFactors}$, and $\epsilon > 0$ yields $Q$ such that for all $p$ with $b^p \ge Q$ and all $M \in \mathbb{Z}$, $|z - M/b^p| > b^{-(1+\epsilon)p}$ (taking $c = 1$).
   - Clearing denominators by $L \in \mathbb{Z}_{>0}$ reduces any nonzero $\sum c_i \log r_i + v$ to $(1/L)\log(\prod r_i^{Lc_i}) + v$ with $\prod r_i^{Lc_i} \ne 1$. Degenerate cases ($u = 0$ or $s = 1$) are accurately described as rational with eventually periodic finite-phase orbits (without falsely claiming all rationals fail the discrepancy limit).

3. **Yu specialization (§2, lines 38–46) — VERIFIED.**
   - For $x = u\pi + v$ ($u, v \in \mathbb{Q}, u \ne 0$), writing $gu = A/d$, $gv = B/d$ ($d \ge 1$, $A, B \in \mathbb{Z}$, $A \ne 0$), $Q = |A| b^p$, and $P = \operatorname{sgn}(A)(dM - Bb^p) \in \mathbb{Z}$ gives identically
     $$\left|z - \frac{M}{b^p}\right| = \frac{|A|}{d}\left|\pi - \frac{P}{Q}\right| > \frac{|A|^{-\epsilon}}{d} b^{-(1+\epsilon)p}$$
     for all large $p$ via `PiPower.prime_support_bound` on $S = (b|A|).\mathrm{primeFactors}$ (covering both signs of $A$, arbitrary shifts $v$, unreduced $P/Q$, and $b = 2$ where $g = 1$ also permits `PiPower.power_bound`).

4. **Every-start waiting bound & Phase 56 Lean compatibility (§2, lines 48–60; §6, lines 134–176) — VERIFIED.**
   - Choosing $H \in \mathbb{N}$ with $s_b b^{-H} \le c$ and $t = \lceil \lambda p \rceil + H \ge p$ for $p \ge p_0$ forces a hit in $[p, t]$ (otherwise (1) yields $|z - M/b^p| < s_b b^{-t} \le c b^{-\lambda p}$, contradicting (2)). Early starts $0 \le p < p_0$ reuse the hit from $p_0$, giving $p \le j \le (1+\epsilon)p + C$ with $C = \lceil \lambda p_0 \rceil + H + 1 \ge 0$ (and `Phase60NonhitCheck.lean` uses the equally valid $C = \lambda p_0 + H + 1$).
   - **Type compatibility verified against [`NormalityChecker/Phase56ClassicalRecurrence.lean:856-858,1181-1185`](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L856-L858):** `RadixHitWait`, `distInt` ([`SimpleNormalityKernel.lean:90`](../../NormalityChecker/SimpleNormalityKernel.lean#L90)), and `tendsto_radix_gap_of_all_waits` match the note's §6 blueprint verbatim; `radixDiscrepancy` ([`BinaryDiscrepancy.lean:11`](../../NormalityChecker/BinaryDiscrepancy.lean#L11), [`Basic.lean:18`](../../NormalityChecker/Basic.lean#L18)) uses half-open intervals `[a, c)` as stated on line 3.
   - **Paper packing summary (lines 57–59):** Verified $N(1 - D_N) = \inf_I (N\ell + M(I))$, $(N-1)/2$ bound without adjacent pairs, $\|b^j z\| \le b\ell$ with an adjacent pair, predecessor exclusion for $\ell \le L_K = s_b b^{-(K+1)}$ (strict margin factor $b$), induction $t_i \le B_K(\lambda^i - 1)$, strict fit $B_K \lambda^J < N - 1$ for $J = \lceil \log_\lambda((N-1)/B_K) \rceil - 1$, $N L_K \ge X^3$ for $K = \lfloor \log_b(s_b N/X^3) \rfloor - 1$, and exact quantifier order (fix $b, x$, fix $\epsilon > 0$ for target $A$, then take $N$ large; ineffective cutoff).

5. **Registry novelty comparison & evidence labels (§5, lines 123–130) — VERIFIED.**
   - Parsed all 11 TOML files under `docs/registry/`: exact count **718** records (`AC:11, CC:50, CR:7, DS:11, GF:523, LS:10, MW:10, OP:22, papers:15, ST:35, SY:24`).
   - Verified every cited registry entry (`GF-501`, `GF-495`, `CC-19`, `GF-402`, `GF-348`, `GF-441`, `GF-447`, `GF-522`, `GF-72`, `CC-05`, `GF-508`, `GF-515`, `GF-516`, `GF-521`) and occurrence benchmark (`OB-05`, `OB-10`, `OB-07`, `OB-12` in [`docs/benchmarks/occurrence-benchmarks.toml`](../../docs/benchmarks/occurrence-benchmarks.toml#L98)) plus the zero-external-input $\ln 2$ fallback coefficient $1/(\log b \log(\log(180)/\log(4/3)))$ from [`LogTwoLinearForms.lean:154-218`](../../NormalityChecker/LogTwoLinearForms.lean#L154-L218) (where `Nat.lcmUpto m ≤ 3^m` is proved from Mathlib `WeakPNT`).
   - Verified all 25 local relative file links and section/line anchors in `w1-a-allradix-logpi-sol.md` exist and resolve accurately.
   - Evidence labels strictly obey repository policy; no benchmark status changes are made or claimed.

---

### A3. Independent Audit of Local Handoffs to B and E

1. **General counting & proportional-window lemma (§3, lines 63–67) — VERIFIED.**
   - Prefix count: $p_{j+1} \le \rho p_j + 1 \implies p_{j+1} \le \rho^j(p_* + 1/(\rho-1)) - 1/(\rho-1)$ checks by induction (base $j=0$ exact); gives $\ge (\log N)/\log \rho - O_\rho(1)$ hits, hence superlogarithmic as $\rho \to 1^+$.
   - Proportional window $[T, (1+\eta)T]$ (and open-left $(T, (1+\eta)T]$): partitioning into $m$ equal half-open subintervals yields right/left endpoint ratio $\ge 1 + \eta/(m(1+\eta))$; picking $1 < \rho < 1 + \eta/(m(1+\eta))$ gives $m$ distinct hits for large $T$.
   - For $W_q$: in base-4 starts $n$ ($q < 2n \le 5q/4$), $W_q = (q/2, \lfloor 5q/8 \rfloor] \cap \mathbb{Z}$; taking $T = q/2$ and $0 < \eta < 1/4$ puts $(1+\eta)T < \lfloor 5q/8 \rfloor$ eventually. Discarding the final row for internal pairs loses at most 1 hit.
   - Specialization to $x = \ln 2$, $b = 4$, $z = 3\ln 2$, $s_4 = 1/5$ yields both $\#\{n \le N : \|3\cdot 4^n \ln 2\| \ge 1/5\}/\log N \to \infty$ and proportional-window / $W_q$ divergence.

2. **Both restored Taylor heads $U_n^{(r)}$ ($r \in \{1, 3\}$, lines 69–84) — VERIFIED (with Nit F-04).**
   - $0 < t_i = 2^i \ln 2 - H_i < 1/(i+1)$ verified.
   - $r(H_{2n+2} - 4H_{2n}) = r(2/(2n+1) + 1/(2n+2)) < 1/2$ holds for all $n \ge 9$ ($r=3$) and $n \ge 3$ ($r=1$). With $\eta_n = rH_{2n} - U_n^{(r)} \in [-1/2, 1/2)$, $|U_{n+1}^{(r)} - 4U_n^{(r)}| < 1/2 + 5/2 = 3$ (even at half-integer ties $\eta_n = -1/2$), forcing $U_{n+1}^{(r)} = 4U_n^{(r)}$ when $U_{n+1}^{(r)} \equiv 0 \pmod 4$.
   - Quiet run $p+1, \dots, t$ (for $p \ge 9$) gives $|X - U_p^{(r)}/(r4^p)| = 4^{-t}|t_{2t} + \eta_t/r| \le 4^{-t}(t_{2t} + 1/(2r))$, contradicting Krisman on primes dividing $4r$ at $t = \lceil \nu p \rceil + H$ for any $\nu > 1$ and large $p$.

3. **The $4/17$ lag two-run proof (lines 86–92) — VERIFIED.**
   - For $a_j = \|3\cdot 4^j X\| < 4/17$, $4a_j < 16/17 < 1$ so $a_{j+1} = \min(4a_j, 1 - 4a_j)$ with no $4a_j = 1/2$ tie inside the quiet interval.
   - Fold followed by multiplication gives $1 = 4a_j + a_{j+2}/4 < (17/4)(4/17) = 1$, contradiction; hence unique junction $u \in [p, t]$.
   - Multiplication run ($p \to u$): $|X - M/(3\cdot 4^p)| = a_u 4^{-u}/3 < (4/51) 4^{-u}$.
   - Fold run ($u \to t$): $a_{j+1} - 1/5 = -4(a_j - 1/5)$; with $3\cdot 4^u X - M' = \sigma a_u$ ($\sigma \in \{\pm 1\}$), $|X - (5M'+\sigma)/(15\cdot 4^u)| = 4^{-t}|a_t - 1/5|/3 \le 4^{-t}/15$ (exact even when $u = p$, $t = u$, or $a_t = 0$).
   - Krisman on $\{2, 3\}$ and $\{2, 3, 5\}$ at $1 < \nu < \sqrt{1+\epsilon}$ bounds $u \le \nu p + C_1$ and $t \le \nu u + C_2 \implies t \le \nu^2 p + \nu C_1 + C_2$ for large $p$ (and automatically $u \ge p$ large), yielding (3) and both counting limits. Boundary counterexamples $4/17, 1/17, 4/17$ and $31/128, 1/32, 1/8$ verified.

4. **Rounded hexadecimal BBP heads for $\pi$ (lines 94–100, 121) — VERIFIED.**
   - Verified $0 < \tau_n < 1/(64(n+1)^2)$ for all $n \ge 0$, $|H_{n+1}^\pi - 16H_n^\pi| = |16\tau_n - \tau_{n+1}| < 1/4 < 1$, rounding defect $|r_{n+1} - 16r_n| < 1 + 17/2 = 19/2 < 16$, so inactive $r_{n+1} \equiv 0 \pmod{16}$ gives $r_{n+1} = 16r_n$.
   - Quiet run $p+1, \dots, t$ gives $|\pi - r_p/16^p| = 16^{-t}|\tau_t + \eta_t| < 16^{-t}(1/64 + 1/2) < 16^{-t}$, contradicted by `PiPower.power_bound 16` at $t = \lceil \nu p \rceil$ for any $\nu > 1$ and large $p$.
   - Phase 59 readout caveats (`w2-ex-log-pie-astra.md:151, 159`) accurately cited: $O(\log^2(2N))$ ordinary ambiguity can exceed guaranteed $\omega(\log N)$ counts, while the finer-grid $\le 1$-changed-row bound preserves proportional-window divergence.

5. **$\{2, 3\}$-smooth enclosure agreement on $W_q$ (§4, lines 104–119) — VERIFIED (with Minor F-01).**
   - Verified $t = e + \lfloor \log_2 E^* \rfloor + 5 \ge 3q + 4$, $w = 2\lfloor 5q/8 \rfloor$, $w + 2 > 5q/4 > q \ge 3^j$, so $3^j 2^{3^j} \mid Q = q 2^{w+2}$ for all $1 \le j \le a$, placing $s_q + k/2^{w+2} \in Q^{-1}\mathbb{Z}$.
   - Verified $q^2 \le 2^q$ for $q \ge 4$ by induction, $Q^3 \le 2^{21q/4 + 6} < 2^{6q}$ for all $q \ge 9$ ($6q - (21q/4 + 6) = 3q/4 - 6 \ge 3/4 > 0$), $E_q = (2/(3q) + 1/16)2^{-3q} < 2^{-3q}$, and $Q^3 E_q^2 < 1$ (with $Q^{-3/2} = 2^{-(15/8+o(1))q}$).
   - Krisman at $\epsilon = 1/2$ on $\{2, 3\}$ excludes any boundary $k/2^{w+2}$ for large $q = 3^a$, proving eventual endpoint floor agreement on $W_q$ (and ruling out infinitely many disagreeing windows under $O(2^{-3q})$ widths). Full-packet depth $e+2$ contrast $2^{-9q/2 + o(q)}$ verified.

---

### Independent Script Replay & AST Audit

Executed locally on Windows (CPython `3.13.13`, AMD64) against [`scripts/phase60_w1_a_allradix_sol.py`](../../scripts/phase60_w1_a_allradix_sol.py):

| Check | Observed | Note (§8) | Status |
|---|---|---|---|
| Script size & SHA-256 | `10,887` bytes, `c8d6154b8215c2f027d4b9c17ead486d28a7ad68e4acb9bd35f98e8f684ef3d8` | `10,887` bytes, `c8d6154b...4ef3d8` | Exact match |
| `python -I -B` exit / stderr | Exit `0`, `0` bytes (`e3b0c442...855`) | Exit `0`, `0` bytes (`e3b0c442...855`) | Exact match |
| `python -I -B -O` exit / stderr | Exit `0`, `0` bytes (`e3b0c442...855`) | Exit `0`, `0` bytes (`e3b0c442...855`) | Exact match |
| Stdout bytes & SHA-256 (both modes) | `177` ASCII bytes, `13526f3afbc30e6d5a77916499e3c093c5258f1ca2e4a6e2082b89f945f2de78`, byte-identical | `177` ASCII bytes, `13526f3a...2de78`, byte-identical | Exact match |
| Independent AST audit | `0` `ast.Assert`, `0` `ast.Div`, `0` `float`/`complex` literals/names/attributes, `0` dynamic `eval`/`exec`/`getattr` | Zero float/complex/Div/assert | PASS |

Observed stdout (both modes):
```text
AST rejection controls: 10
Nonhit intervals: 69776
Packing restarts: 924; rational orbit comparisons: 27
Strict folded intervals with an edge: 21868
Smooth enclosure packets: 7
```

Line-by-line inspection of `nearest`, `check_radix_runs`, `arc_cost`, `check_packing`, `check_folded_runs`, and `check_smooth_enclosure` confirmed exact integer/rational semantics throughout (including `arc_cost` accurately computing $\inf_I (N\ell + M(I))$ over all circular half-open arcs, including ties and negative lifts in `nearest`).

---

## Verdict

**`Accept with minor fixes`** (0 Critical, 0 Major, 3 Minor, 2 Nit). The Phase 60 Track A flagship theorem, Hail external replays, mathematical derivations, Wave II handoffs, registry comparisons, and finite verifier are mathematically and computationally sound; addressing Minor findings **F-01** and **F-02** in the note (and noting **F-03** for Wave III Lean integration) will make the record completely self-contained. **Cross-provider AI review is not independent human peer review.**
