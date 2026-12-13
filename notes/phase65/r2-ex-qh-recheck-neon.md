# Phase 65 Wave II Referee Re-Check · `R2-Ex-QH-Recheck-Neon`

- **Audited exchange:** `W2-Ex-QH` (Codex GPT-6.2 Sol, post-revision) on branch `research/phase-65-classical-repetitions`, base `250deacac3e2a771e6ea40e00ef4a8fb92737f57`
- **Audited targets (read-only):** [`notes/phase65/w2-ex-qh-sol.md`](w2-ex-qh-sol.md) and [`scripts/phase65_w2_ex_qh_sol.py`](../../scripts/phase65_w2_ex_qh_sol.py)
- **Prior review checklist:** [`notes/phase65/r2-ex-qh-review-neon.md`](r2-ex-qh-review-neon.md)
- **Referee:** Antigravity Gemini 4 Neon (high) — internal cross-provider AI referee re-check; **this cross-provider AI review is internal review and is not independent human peer review**.
- **Verdict:** **Accept**
- **Remaining finding counts:** **0 Critical / 0 Major / 0 Minor / 0 Nit** (prior `1 Critical / 0 Major / 1 Minor / 2 Nit` — `C1`, `M1`, `N1`, `N2` — all verified closed with zero regressions)

---

## 1. File Fingerprints, Dual-Mode Replay, and Independent AST Audit

### Audited Target Fingerprints (Before and After Replay)

Both audited targets matched their expected SHA-256 digests, had pure-LF line endings (`0` CR bytes, no UTF-8 BOM), and remained byte-identical before and after replay.

| Target | Bytes | LF | CR | BOM | SHA-256 (before & after) | Expected match |
|---|---:|---:|---:|---|---|---|
| `notes/phase65/w2-ex-qh-sol.md` | 25,897 | 257 | 0 | No | `51e8301e4b21f6e7c73e6c45a847444d1e82e76cf0f4330b80ee17c5d1b0082e` | Exact |
| `scripts/phase65_w2_ex_qh_sol.py` | 24,580 | 539 | 0 | No | `c950b93b53472f34f08281feb858e259452896099cc4c5508952187df8b62e34` | Exact |

### Independent Dual-Mode Replay (Windows Repository Root, CPython 3.13.13)

| Command | Exit | Stderr | Stdout bytes | LF | CR | Stdout SHA-256 | Checks |
|---|---:|---:|---:|---:|---:|---|---:|
| `python -I -B scripts/phase65_w2_ex_qh_sol.py` | 0 | 0 B | 763 | 12 | 0 | `27170cb4ee888dffffc4efd9712cb8d6ebf3911c85927885dc17a1df136ebb6f` | 334,489 |
| `python -I -B -O scripts/phase65_w2_ex_qh_sol.py` | 0 | 0 B | 763 | 12 | 0 | `27170cb4ee888dffffc4efd9712cb8d6ebf3911c85927885dc17a1df136ebb6f` | 334,489 |

Both modes exited `0` with empty stderr and byte-identical pure-LF stdout (`763` bytes, `12` LF, `0` CR) matching the expected SHA-256 `27170cb4ee888dffffc4efd9712cb8d6ebf3911c85927885dc17a1df136ebb6f` and reporting `334,489` checks passed (`13` AST rejection fixtures, `20,776` sorted triples, `49,279` retention edges, `30` spike profiles, `4` warm-up starts, `3` old-bound counterexamples repaired, and exact reflected constants `998`, `945`, `65113`). Every hash, byte count, LF count, and check total in §4 of `notes/phase65/w2-ex-qh-sol.md:235-240` matches identically.

### Independent AST Audit of `scripts/phase65_w2_ex_qh_sol.py`

| Audit Category | Count | Details |
|---|---:|---|
| `float` literals (`ast.Constant`) | 0 | Clean |
| `complex` literals (`ast.Constant`) | 0 | Clean |
| True division (`ast.Div`) | 0 | Clean |
| Assertions (`ast.Assert`) | 0 | Clean (`require` raises `ArithmeticError`, surviving `-O`) |
| Banned names (`float`, `complex`, `math`, `cmath`, `decimal`, `Decimal`, `numpy`, `scipy`, `mpmath`, `operator`, `truediv`, `eval`, `exec`, `__import__`) | 0 | Clean |
| Banned attributes (`float`, `complex`, `real`, `imag`, `sqrt`, `pow`, `log`, `exp`, `isclose`, `from_float`, `truediv`) | 0 | Clean |
| Non-literal or negative `ast.Pow` exponents | 0 | Clean |
| Imports | 4 | Strictly `ast`, `fractions.Fraction`, `pathlib.Path`, `sys` |

---

## 2. Closure Audit of All Prior Findings (`C1`, `M1`, `N1`, `N2`)

### `C1` (Critical) — **CLOSED (Verified Airtight)**

- **Sign-independent $e$-step warm-up (`notes/phase65/w2-ex-qh-sol.md:183`):** On each clean run $(a, b]$ ($L_j = 0$, $r_j = 3g w_j \ge 0$, $g = 2^e \in \{2, 8\}$, $K_d = 3g/2$), the first $\min(e, b-a)$ preceding indices in $[a, b)$ are discarded regardless of sign. For every remaining index $a + t$ ($e \le t < b - a$), induction on $T_{a+s} \equiv 2T_{a+s-1} \pmod g$ yields $T_{a+t} \equiv 2^t T_a \equiv 0 \pmod g$.
- **Positive pairing and negative-carry linear bound (`notes/phase65/w2-ex-qh-sol.md:183-190`):**
  - Because $T_j \le 2T_{j-1}$ on clean steps, remaining positive carries form an initial segment; consecutive pairs contribute at least $3g = 2K_d$ with at most one unpaired positive carry discarded per run.
  - On every remaining negative carry ($T_j < 0$ with $g \mid T_j$), $-T_j \ge g = \frac{2}{3} K_d$, hence $K_d \le \frac{3}{2}(-T_j)$ and
    $$
    T_j = -(-T_j) \ge K_d - \frac{5}{2}(-T_j).
    $$
  - Remaining zero carries are charged to $Z_I$; deleted edges ($B$) and discarded warm-up/unpaired indices ($\le (e+1)J$) each satisfy $T_j \ge -(-T_j)_+ \ge -\frac{5}{2}(-T_j)_+$, and any overlap between $Z_I$ and deleted/discarded indices only weakens the right-hand side since $K_d > 0$.
  - Summing over the disjoint partition of $[U, V)$ establishes
    $$
    \sum_{U \le j < V} T_j \ge K_d\bigl(V - U - Z_I - B - (e+1)J\bigr) - \frac{5}{2} D_I^-.
    $$
  - **Independent adversarial fuzzing:** Re-tested the exact doubled integer inequality $2\sum_{U\le j<V} T_j \ge 2K_d(V - U - Z_I - B - (e+1)J) - 5D_I^-$ across `229,520` random mixed-sign multi-run subintervals (including arbitrary unsettled starts, positive-to-negative drops, zero self-loops, and deleted edges) for both $(g, e) = (2, 1)$ and $(8, 3)$ with **0 failures**.
- **Exact arithmetic for $C_f$ (`notes/phase65/w2-ex-qh-sol.md:169-171,199-212`; `scripts/phase65_w2_ex_qh_sol.py:300-338,524-526`):**
  - Geometric moments $m_0 = 1, m_1 = 2, m_2 = 6, m_3 = 26$ give $M_2 = 11$ and $M_3 = 51$, so $M_{d-1}+1 \in \{12, 52\}$ are even and $\frac{5}{2}(M_{d-1}+1) + 1 \in \{31, 131\}$ are exact integers.
  - Independent exact integer recomputation confirms every column of the breakdown table (lines 208–212) and header table (lines 169–171):
    - $\sqrt[3]{2}$ ($d=3, g=2, e=1, K_3=3, A_<=18, A=19$): $3(3\cdot 3 + 2) + 37\cdot 11 + 18\cdot 31 = 33 + 407 + 558 = \mathbf{998}$.
    - $\rho$ ($d=3, g=2, e=1, K_3=3, A_<=17, A=18$): $3(3\cdot 3 + 2) + 35\cdot 11 + 17\cdot 31 = 33 + 385 + 527 = \mathbf{945}$.
    - $\sqrt{2}+\sqrt{3}$ ($d=4, g=8, e=3, K_4=12, A_<=278, A=279$): $12(5\cdot 4 + 4) + 557\cdot 51 + 278\cdot 131 = 288 + 28{,}407 + 36{,}418 = \mathbf{65{,}113}$.
  - The verifier uses exact doubled integer arithmetic via `twice_signed_run_bound` (`scripts/phase65_w2_ex_qh_sol.py:300-301`), verifies integrality of `5 * (moment + 1) // 2` via `divmod` (lines 312–313), enforces `2 * carry_total >= bound` across all $3 \times 4{,}656 = 13{,}968$ intervals (lines 335–336, 533), and explicitly checks `error == {"cuberoot2": 998, "rho": 945, "sqrt2+sqrt3": 65_113}[name]` (lines 524–526).

### `M1` (Minor) — **CLOSED (Verified Complete)**

- `verify_signed_sample` (`scripts/phase65_w2_ex_qh_sol.py:444-465`) checks clean-edge divisibility (`r >= 0 and r % (3 * g) == 0`), verifies settled residues `carry[j] % g == 0` whenever `clean_steps >= e`, and tests every nonempty subinterval against `twice_signed_run_bound`.
- `verify_signed_runs` (`scripts/phase65_w2_ex_qh_sol.py:468-501`) exercises:
  1. Both $(g, e) \in \{(2, 1), (8, 3)\}$ on the mixed path `states` with positive runs, zero loop, negative run, and deleted edge (lines 475–477).
  2. Four non-divisible initial carries `carry = tuple(sign << j for j in range(e + 3))` for `sign in (-1, 1)` and `(g, e) in ((2, 1), (8, 3))`, asserting `all(value % g != 0 for value in carry[:e]) and carry[e] % g == 0` (`4` checks) and verifying every subinterval (lines 478–482).
  3. All three negative-run counterexamples (lines 485–501):
     - $d=3$ pure negative `(-2, -4, -8, -16)`: sum `-14 < -11` (fails old bound), `2 * (-14) = -28 >= -64` (passes repaired bound).
     - $d=3$ mixed positive-to-negative `(1, 2, -2, -4, -8)` (also starting from non-divisible `1`): sum `-3 < 0` (fails old bound), `2 * (-3) = -6 >= -18` (passes repaired bound).
     - $d=4$ pure negative `(-8, -16, -32, -64, -128, -256)`: sum `-248 < -236` (fails old bound), `2 * (-248) = -496 >= -1216` (passes repaired bound).
     Each is verified on all subintervals via `verify_signed_sample` and checked for exact `(total, old_bound, repaired_twice)`, failure of the old bound, and passage of the repaired bound.

### `N1` (Nit) — **CLOSED**

- `notes/phase65/w2-ex-qh-sol.md:220` now links `[Candidate P v7, Theorem B](../../papers/candidate-p-quadratic-binary-digits-v7/paper.tex#L88), [Theorem D](../../papers/candidate-p-quadratic-binary-digits-v7/paper.tex#L97)`.
- Direct file inspection of `papers/candidate-p-quadratic-binary-digits-v7/paper.tex` confirms line `88` is `\begin{mainthm}[Higher degree]\label{thm:B}` and line `97` is `\begin{mainthm}[Interval theorem for ordered position sums]\label{thm:D}`.

### `N2` (Nit) — **CLOSED**

- **Line 22:** Redundant interval qualification removed; now reads `on every integer interval \(I=[a,b)\) with \(0\le a\le b\le n\)`.
- **Line 137:** Degenerate $h=1$ case excluded; now reads `take odd \(h\ge3\)`.
- **Lines 119 & 224:** Explicitly identifies `reflected_walls` (`#L1716`), `regular` (`#L1464`), and `trouble_sum` (`#L1419`) as module-private kernel-verified Lean lemmas; direct inspection of `NormalityChecker/Phase63QuadraticOvershoot.lean` confirms all three `private theorem` declarations sit at exact lines `1716`, `1464`, and `1419`.

---

## 3. Non-Regression, Evidence Labels, and Benchmark Integrity

- **Sections 1, 2, and 3.1:** All previously verified results — including the headline unconditional $\sqrt{2}$ balanced-ternary upgrade $\liminf_{n\to\infty} W_*(n)/n^{1/3} \ge \bigl[6 + \frac{6}{5}(\sqrt[3]{2/3} + \sqrt[3]{1/6})\bigr]^{1/3} > 1.975422$ (and conditional switch bound $> 0.987711$), Q1 reflected retention `1/2` and wall-admissible spike cycles, and the cubic mod-4/mod-2 identities and literal falsifications — remain intact with zero regressions.
- **Repair Ledger (`notes/phase65/w2-ex-qh-sol.md:250-257`):** Every cited line range in both the note and verifier matches the audited files accurately.
- **Evidence discipline & benchmarks:** Evidence labels (`Paper proof`, `Finite certificate`, `Conditional`, `Kernel-verified`, `Lean-supported paper proof`, `External input`, `Open`) remain strictly separated; `notes/phase65/w2-ex-qh-sol.md:224` explicitly states that cross-provider AI review is internal review and not independent human peer review; `git diff --stat` is empty and no permanent benchmark status was altered.

---

## 4. Closure Summary and Final Verdict

| Finding | Prior Severity | Closure Status | Verified Locator |
|---|---|---|---|
| `C1` | Critical | **Closed** | `notes/phase65/w2-ex-qh-sol.md:169-171,181-212`; `scripts/phase65_w2_ex_qh_sol.py:300-338,524-526` |
| `M1` | Minor | **Closed** | `scripts/phase65_w2_ex_qh_sol.py:444-501`; `notes/phase65/w2-ex-qh-sol.md:226` |
| `N1` | Nit | **Closed** | `notes/phase65/w2-ex-qh-sol.md:220` (`#L88`, `#L97`) |
| `N2` | Nit | **Closed** | `notes/phase65/w2-ex-qh-sol.md:22,119,137,224` |

**Final Verdict: `Accept` (`0 Critical / 0 Major / 0 Minor / 0 Nit`).**
