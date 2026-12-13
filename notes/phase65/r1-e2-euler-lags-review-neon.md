# Referee Report R1-E2-EulerLags-Neon: Euler's Number at Variable Lags and Large Prime-Power Denominators

- **Referee:** R1-E2-EulerLags-Neon (Antigravity Gemini 4 Neon, xhigh) — cross-provider AI referee.
- **Notice:** Cross-provider AI review is internal review and **not independent human peer review**.
- **Lane & Branch:** Phase 65, Wave I, `W1-E2-EulerLags` (authored by Codex GPT-6.3 Astra, building on Opus 5.5's exact verifier) on branch `research/phase-65-classical-repetitions` (base `250deacac3e2a771e6ea40e00ef4a8fb92737f57`).
- **Audited Targets (read-only, verified unmodified before and after replay):**
  1. [w1-e2-euler-lags-astra.md](w1-e2-euler-lags-astra.md) (`51,345` bytes, `430` LF, `0` CR, no BOM, SHA-256 `76ef08a0c01661ae61ca516757c5747fbe2dd49d34f5b80fd4fc6d689a872fed`)
  2. [phase65_w1_e2_euler_lags_opus.py](../../scripts/phase65_w1_e2_euler_lags_opus.py) (`49,981` bytes, `1,215` LF, `0` CR, no BOM, pure ASCII, SHA-256 `9614e97e10b77d94880fd7eea2722f3e8a1d36f792ef1f05731259fffaf80a0f`)

## Verdict & Finding Counts

**Verdict: Accept with minor fixes.**

| Severity | Count | Summary |
|---|---|---|
| **Critical** | 0 | None |
| **Major** | 0 | None |
| **Minor** | 3 | `m1` (§3.5 arbitrary-prime coincidence monotonicity step); `m2` (§5 Lean blueprint `h₁₀ := by omega` elaboration); `m3` (§5 Lean blueprint `noCoincidence` quadratic-factor warning for Eq. (4)) |
| **Nit** | 4 | `n1` (script Step-2 bound `578` vs note `514`); `n2` (script auxiliary check `9` vs `129` and `bitlen` vs `ln`); `n3` (§3.6 factor `4` uses $q \ge \frac{1}{2}b^j$); `n4` (line-82 anchor points to `hand` at L529 rather than `small9`/`small17` at L555–556) |

Every primary and secondary theorem across Appendix B1 (both (3) and the sharper (4)), Appendix B2 (variable-lag exclusion, GF-469 linear 2-adic sharpening, sharpness of `16` and `32`, target-specific cuts, and the 5-adic proof), Appendix B3 (uniform-in-$U$ explicit count over all multipliers at once, direct $D=1$ cross-check, arbitrary-prime reduced-fraction extension, $\ell \nmid P$ injectivity refutation, conditional obstruction, and all-lags payoff), §4 literature audit, §6 GF-550 record correction, and §7 exact finite replay survived hostile re-derivation with zero Critical or Major defects.

---

## 1. File Fingerprints, Independent Replay, and AST Audit

### 1.1 Pre- and Post-Replay Fingerprints

| File | Bytes | LF | CR | BOM | SHA-256 (before & after replay) | Match |
|---|---|---|---|---|---|---|
| `notes/phase65/w1-e2-euler-lags-astra.md` | 51,345 | 430 | 0 | No | `76ef08a0c01661ae61ca516757c5747fbe2dd49d34f5b80fd4fc6d689a872fed` | Exact, unmodified |
| `scripts/phase65_w1_e2_euler_lags_opus.py` | 49,981 | 1,215 | 0 | No | `9614e97e10b77d94880fd7eea2722f3e8a1d36f792ef1f05731259fffaf80a0f` | Exact, unmodified |

Normalized digest check on `w1-e2-euler-lags-astra.md` (replacing the 64-hex digest at line 426 with 64 ASCII `0`s): `513a3e3cb1008308fd46b19732938490ab4e911fba0fe9942936984fc7c5d727` — **exact match**.

### 1.2 Independent Replay (Windows, Repo Root)

Both commands were executed cleanly from `C:\Users\chaos\MathematicsResearch`:

- `python -I -B scripts/phase65_w1_e2_euler_lags_opus.py`
- `python -I -B -O scripts/phase65_w1_e2_euler_lags_opus.py`

| Metric | `-I -B` | `-I -B -O` | Expected | Status |
|---|---|---|---|---|
| Exit code | `0` | `0` | `0` | Pass |
| `stderr` bytes | `0` | `0` | `0` | Pass |
| `stdout` bytes | `13,693` | `13,693` | `13,693` | Pass |
| `stdout` LF / CR | `157` / `0` | `157` / `0` | pure LF | Pass |
| `stdout` SHA-256 | `5b5095bff4b12236faecdc9350f0ffeaac1507306fe0d9f2b5df6710a3890ef2` | `5b5095bff4b12236faecdc9350f0ffeaac1507306fe0d9f2b5df6710a3890ef2` | exact match | Pass (byte-identical) |
| Post-audit checks | `5,145,940` | `5,145,940` | `5,145,940` | Pass |

### 1.3 Independent AST and Exact-Arithmetic Audit

An independent `ast.parse` / `ast.walk` inspection of `scripts/phase65_w1_e2_euler_lags_opus.py` confirmed:

- `0` `float` or `complex` `ast.Constant` literals; `0` `float`/`complex` `ast.Name` references; `0` `float`/`complex` `ast.Attribute` accesses.
- `0` `ast.Div` (true-division) operators; `0` `ast.Assert` statements (every verification calls `check`, raising `ArithmeticError`, so `-O` strips nothing).
- Imports restricted strictly to `{'ast', 'sys', 'fractions'}`; source is pure ASCII (`all(b < 128)`) with `0` CR bytes.
- Every `ast.Pow` (`**`) node was audited individually: all integer bases use provably nonnegative integer exponents; the sole signed exponent `Fraction(b) ** (j - ell)` (line 885) acts on a `Fraction` (exact), and `pow(prev, -1, 5)` (line 938) is modular inversion returning `int`.
- The enclosure $A/m! < e < (A+1)/m!$ ($m = 4000, 400$) is valid because the tail multiplied by $m!$ is strictly bounded by $\sum_{s \ge 1}(m+1)^{-s} = 1/m < 1$. `c_bounds`, `c_lt`, `c_ge`, `c_floor` (certifying both `lo` and `hi` endpoints via `(lo * mul) // f == (hi * mul - 1) // f`), `check_coordinate` (testing both enclosure endpoints for the affine residual), and `j0_upper` (64-factor block-product upper bound with $\lambda = \lfloor 1024 \log_2 b \rfloor / 1024 \le \log_2 b$) are all mathematically rigorous. Every numerical entry in §7 of the note matches stdout verbatim.

---

## 2. Ultra-Skeptical Mathematical Re-Derivation

### 2.1 Appendix B1: Finite General-Denominator Interface (§1.1–§1.3)

- **Common Padé arithmetic (§1.1):** With $Q_0=Q_1=E_0=1, E_1=3$ and $V_{k+1} = (4k+2)V_k + V_{k-1}$ ($k \ge 1$), induction confirms oddness of $Q_k$, $E_{k+1}Q_k - E_kQ_{k+1} = 2(-1)^k$ (`pade_determinant`), hence $(E_k, Q_k) = 1$, $4k-2 < Q_k/Q_{k-1} \le 4k-1$ for $k \ge 2$ (equality at $k=2$: $7/1 = 7$), $Q_{t+1} \le (4t+3)Q_t$ for all $t \ge 1$ (equality at $t=1$), $Q_k \ge 2^{k-1}$ for $k \ge 1$, and $1 \le Q_{k+1}|R_k| < 2$. For $q \ge 1$, $4q \le 2^{H-1}$ implies $H \ge 3$ and $2^{K-1} \le Q_K \le 4q \le 2^{H-1}$, so $K(q) \le H$.
- **Coincidence Eq. (1):** $P/q = E_0/Q_0 = 1$ is impossible for $q \ge 1$ since $qe > 2.7 q$. For $P/q = E_t/Q_t$ ($t \ge 1$), coprimality gives $q = g Q_t, P = g E_t$ with $g = (P, q)$ and $t \le K$, so $C(q) = g^2 Q_t |R_t| \ge g^2 Q_t / Q_{t+1} \ge g^2 / (4t+3)$. Exact.
- **Half-integer reduction Eq. (2):** Verified directly against `pade_general_half_integer` ([ComplementaryRadixBounds.lean:1592](../../NormalityChecker/ComplementaryRadixBounds.lean#L1592)), with index shift $k = k_{\text{Lean}} + 1$ and $h = b_{\text{Lean}}$. Re-deriving the error term directly: $q(qe-P) - s a h / 2 = s h^2 z / 2 + u^2 Q_k R_k$ with $u = q/Q_k \in [1/4, 4U]$, $|h| \le U/u + u Q_k |R_k| \le 4U + 4U = 8U$, $z = Q_{k-1}/Q_k < 1/(4k-2)$, and $Q_k|R_k| < 2/(4k+2)$, yielding $\frac{32U^2}{4k-2} + \frac{32U^2}{4k+2} < \frac{64U^2}{k}$ for all $k \ge 2$. Exact.
- **Requested finite theorem Eq. (3) (§1.2):** Under $B \in \{9, 17\}$, $B=17 \Rightarrow 3 \mid q$, $q \ge 7$, $J \ge 260$, $v \ge 8$, $Q_{J+1} \le q$, $2^v \mid q$, $4q \le 2^{H-1}$, $129(4H+3) < 2^v$, and $8H^2 < 2^{v-8}$:
  - If $C(q) \ge B/2$, (3) holds immediately.
  - Otherwise $C(q) < B/2 \le 17/2 < 129$. Setting $U = 129$, oddness of $Q_t$ puts $2^v \mid g$ in any coincidence, forcing $C(q) \ge 2^{2v}/(4H+3) > 129$, contradiction.
  - Applying (2) produces $261 \le J+1 \le k \le K \le H$ and $F(k) = 2q$. Every hypothesis of `Phase64DecimalEuler.coordinates` ([Phase64DecimalEuler.lean:1145](../../NormalityChecker/Phase64DecimalEuler.lean#L1145)) is met (its `B = 257 → q = 9 * 10^v` branch is vacuous because $B \in \{9, 17\}$), giving $|ah| \ge B$. Reverse triangle inequality yields $C(q) > B/2 - 64 \cdot 129^2/(J+1)$.
  - Positivity cutoffs re-checked: $9/2 > 1065024/(J+1) \iff J+1 > 236672 \iff J \ge 236672$; $17/2 > 1065024/(J+1) \iff J+1 > 125296.94\ldots \iff J \ge 125296$. Exact.
- **Sharper finite theorem Eq. (4) (§1.3) — edge-case audit:** Under $A_9 = 16, A_{17} = 32$, $q \ge 7$, $J \ge 4$, $Q_{J+1} \le q$, $2^v \mid q$, and $A_B(K+1) < 2^v$:
  - **Small $J$ and $256 \mid 2q$:** $Q_5 \le Q_{J+1} \le q < 4q \Rightarrow K \ge 5$, so $2^v > A_B(K+1) \ge 16 \cdot 6 = 96 \Rightarrow 2^v \ge 128$ ($v \ge 7$), hence $256 = 2^8 \mid 2q = F(k)$ even when $v = 7$ (valid for $B = 9, K = 5$).
  - **Noncoincidence at $U = B/2$:** $2^{2v} > (16(K+1))^2 = 256(K+1)^2 > \frac{17}{2}(4K+3) \ge (B/2)(4K+3)$ for all $K \ge 0$, so (1) excludes every coincidence when $C(q) < B/2$.
  - **Error term $16 B^2 / (J+1)$:** Applying (2) with $U = B/2 \ge 9/2 \ge 1$ yields $64 U^2 / k = 64 (B^2/4) / k = 16 B^2 / k \le 16 B^2 / (J+1)$. Exact.
  - **Positivity $a > 0$:** Under $|ah| < B \le 17$, $|a|, |h| \le 16$; since $k \ge J+1 \ge 5$, $Q_k / Q_{k-1} > 4k - 2 \ge 18 > 16$, so $a \le -1$ would force $2q = a Q_k + h Q_{k-1} < 0$, contradiction.
  - **Modular reduction:** Both `Phase64DecimalEuler.small9`/`small17` (valid for all $k \ge 0$) and the script's independent two-period sweep over $k \in [3, 3+4m)$ ($m \in \{8, 3, 256\}$) eliminate every non-`hand` triple, confirming totals $(80, 10, 68, 0, 2)$ for $B=9$ and $(200, 18, 164, 16, 2)$ for $B=17$.
  - **Lean-faithful `strip` threshold:** $256 \cdot 16 = 4096$, so $4096(H+1) < 2^v$ automatically implies $v \ge 13 \ge 8$, $129(4H+3) = 516H + 387 < 4096(H+1) < 2^v$, and $16(k+1) < 2^{v-8}$. Confirmed.

### 2.2 Appendix B2, GF-469 2-Adic Sharpening, and 5-Adic Proof (§1.3, §2.1–§2.4)

- **HOSTILE CHECK on GF-469 2-adic sharpening (§1.3, lines 84–100):**
  Let $t = k - 1 \ge 4$ ($k \ge 5$) and $V_t = \text{eulerEvenDenominator}(t)$. Checking every surviving `hand` shape:
  1. **Diagonal ($h = \pm a$, $a^2 < B$):**
     - *$t$ odd ($k$ even):* $Q_k + Q_{k-1} = 2 V_t$ with $v_2(V_t) = 1 + v_2(k)$ (`eulerEvenDenominator_valuation_odd`), so $2^{v_2(Q_k + Q_{k-1})} = 4 \cdot 2^{v_2(k)} \le 4k < 16(k+1)$. The complementary sign $Q_k - Q_{k-1}$ has $v_2 = 1$ (`pade_val_two_complement`), so $2^{v_2} = 2 < 16(k+1)$.
     - *$t > 0$ even ($k$ odd):* $Q_k - Q_{k-1} = 2 V_t$ with $v_2(V_t) = 2 + v_2(t(t+2))$ (`eulerEvenDenominator_valuation_even`). Write $t = 2m$ ($m \ge 1$); then $t+2 = 2(m+1)$. Because $(t+2) - t = 2 \not\equiv 0 \pmod 4$, **exactly one** of $t, t+2$ is $2 \bmod 4$ (having $v_2 = 1$), leaving no unguarded exceptional family. Hence $2^{v_2(t(t+2))} = 2 \cdot 2^{\max(v_2(t), v_2(t+2))} \le 2(t+2)$ (with equality iff $t = 2^m - 2, m \ge 2$), giving $2^{v_2(V_t)} \le 8(t+2) = 8(k+1)$ and $2^{v_2(Q_k - Q_{k-1})} \le 16(k+1)$. The complementary sign $Q_k + Q_{k-1}$ has $v_2 = 1$ (`pade_val_two_complement`).
     - *Common factor $a$ and division by $2$:* From $2q = a(Q_k \pm Q_{k-1})$, $2^{v_2(q)} = 2^{v_2(a)} \cdot 2^{v_2(Q_k \pm Q_{k-1})-1} \le 2^{v_2(a)} \cdot 8(k+1)$. For $B=9$, $a \in \{1, 2\} \Rightarrow 2^{v_2(a)} \le 2 \Rightarrow 2^{v_2(q)} \le 16(k+1)$. For $B=17$, $a \in \{1, 2, 3, 4\} \Rightarrow 2^{v_2(a)} \le 4 \Rightarrow 2^{v_2(q)} \le 32(k+1)$.
  2. **Seven forms ($k \ge 6$ even, $(a, h) \in \{(1, -7), (7, -1)\}$):** Since $7 g_0^2 < B \le 17$ forces $g_0 = 1$, no larger scalar multiple arises, and $k = 2$ (where $Q_2 - 7Q_1 = 0$) is excluded by $k \ge 5$. By `pade_valuation_two_minus_seven` and `pade_valuation_two_seven_minus`, $v_2(Q_k - 7Q_{k-1}) = 2 + v_2(k-2)$ and $v_2(7Q_k - Q_{k-1}) = 2 + v_2(k+2)$. After dividing by $2$, $2^{v_2(q)} \le 2(k+2) < 16(k+1)$ for all $k \ge 5$.
  - **Sharpness of `16`, `32`, and strict `<`:** For $k = 2^m - 1$ with odd $m \ge 3$, $q_9 = Q_k - Q_{k-1}$ and $q_{17} = 2 q_9$ satisfy: (i) $Q_k < 4 q_9 < 4 q_{17} < 8 Q_k < Q_{k+1}$, so $K(q_9) = K(q_{17}) = k$; (ii) $k \equiv 1 \pmod 6 \Rightarrow Q_k \equiv Q_{k-1} \equiv 1 \pmod 3 \Rightarrow 3 \mid q_{17}$; (iii) $t = 2^m - 2 \equiv 2 \pmod 4 \Rightarrow 2^{v_2(q_9)} = 16(k+1)$ and $2^{v_2(q_{17})} = 32(k+1)$; (iv) using $P_9 = E_k - E_{k-1}$ and $Q_k R_{k-1} - Q_{k-1} R_k = 2$, $q_9(q_9 e - P_9) = -2 + O(1/k) \to -2$, so $C(q_9) \to 2 < 9/2$ and $C(q_{17}) \to 8 < 17/2$, while $J = k - 2$ satisfies $Q_{J+1} = Q_{k-1} < q_9 < q_{17}$ and $B/2 - 16 B^2/(J+1) \to B/2$. Both constants and strict inequality are **sharp** for general denominators.
- **Variable-lag reduction & B2 boundary cases (§2.1–§2.3):**
  - Half-open cylinder agreement of $L \ge 0$ digits gives $|\{b^j x\} - \{b^i x\}| < b^{-L}$ (strict), hence $C(q) < (1 - b^{-r}) b^{j-L} < b^{j-L}$ for $q = b^j - b^i = b^i(b^r - 1)$.
  - Period equivalence: for $j \ge c$, $L_x(i, i+r) \ge j - c$ compares $d_{i+1+t} = d_{i+1+r+t}$ for $0 \le t < j - c$, which is exact period $r$ on $[i+1, 2i+2r-c]$ (empty and vacuously true at $j = c$).
  - Boundary checks: (i) $b^{j-1} \le (b-1)b^{j-1} \le q < b^j$ holds for every $b \ge 2$ and $0 \le i < j$ (equality $q = b^{j-1}$ at $b=2, i=j-1$); (ii) $b^{j-1} \ge Q_{J+1} \ge Q_5 = 18089 > 8 \ge b^c$ guarantees $q \ge 7$ and $j - c \ge 2$; (iii) $v_2(q) = i v_2(b)$ since $b^r - 1$ is odd for even $b, r \ge 1$; (iv) $3 \mid q$ rules verified exhaustively: always if $b \equiv 1 \pmod 3$, iff $i > 0$ if $b \equiv 0 \pmod 3$ (automatic once $2^{iw} > A_B(K_b(j)+1)$), iff $r$ is even if $b \equiv 2 \pmod 3$; (v) $i = 0$ gives odd $q = b^j - 1$ (properly kept outside the conclusion); (vi) $i = j - 1$ ($r = 1$) works uniformly; (vii) base checks: $b=2$ allows $c=2$ ($r$ odd) and $c=3$ ($r$ even), $b=4$ allows $c=1$, $b=10$ allows $c=0$ (and `GF-547`'s $257/2$ floor does not substitute to general $10^r - 1$).
  - Asymptotic strip width: $Q_k/Q_{k-1} \in (4k-2, 4k-1]$ gives $\log Q_k = k\log k + O(k)$, so $K_b(j) = \max\{k : Q_k < 4 b^j\} \sim j\log b / \log j$ and $\log_2(A_B(K_b(j)+1)) = \log_2 j - \log_2 \log_2 j + O_b(1)$. Dividing by $w = v_2(b)$ reduces the logarithmic coefficient from $2$ (Eq. (3)) to $1$ (Eq. (4)), leaving strip width $(\log_2 j - \log_2 \log_2 j + O_b(1))/v_2(b)$.
  - Target-specific cuts (§2.3): $J = 128 T^2 - 1$ makes $64 T^2 / k \le 1/2$, so $C(q) < T \Rightarrow |ah| < 2T + 1 \Rightarrow |ah| \le 2T$. Checking $T \in \{1, 2, 4, 6, 8\}$: for $T=1$, equal parity forces $a=1, h=\pm 1$ (cap $8$); for $T=2, 4$, $a \le 2$ (cap $16$); for $T=6$ ($3 \mid q$), $a^2 \le 12 \Rightarrow a \in \{1, 2, 3\}$ with $2^{v_2(a)} \le 2$ (cap $16$); for $T=8$, $a \le 4$ (cap $32$). Also $4q = 2F(k) < 34 Q_k < 64 Q_k < Q_{k+1}$ for $k \ge 128$, uniquely pinning $K(q) = k$.
  - Any-base $T=1$ test Eq. (7): for $p \in \{2, 3, 5\}$ dividing any $b \ge 2$, $p^{iv_p(b)} > A(p)(K_b(j)+1)$ excludes coincidences via $(K+1)^2 > 4K+3$ ($K \ge 128$) and excludes $2q = Q_k \pm Q_{k-1}$ via exact $p$-adic valuations (since $p \in \{3, 5\}$ divides at most one of $k-1, k+1$).
- **5-adic proof (§2.4):** Re-derived completely. Extending $Q_{-n-1} = -Q_n$ preserves the recurrence on $\mathbb{Z}$; $X_t = Q_{t+u}Q_{t-1} - Q_t Q_{t+u-1}$ satisfies $X_{t+1} = 4u Q_{t+u} Q_t - X_t$; $S(u) - S(u-1) = -\eta X_0$ yields the exact sign $X_0 = 2 u \eta \sum_{n=0}^{u-1} (-1)^n \binom{u-1}{n} \prod_{s=1}^n (u+s)$ (since the consecutive products share $2j-1$ factors and their remaining endpoints differ by $2j$). For $5 \mid u, u > 0$, terms $n \ge 5$ vanish mod $5$, giving $\sum_{n=0}^4 n! = 34 \equiv 4 \pmod 5$ and $X_0/(u\eta) \equiv 3 \pmod 5$; via `padeDenominator_shift_congr_signed`, $z_{t+1} \equiv 4 Q_t^2 - z_t \pmod 5$ cycles through $3, 1, 3, 3, 1 \bmod 5$ (all units, forwards and backwards). Anchoring $\rho_t = Q_t/Q_{t-1}$ at $0, 1, -1, 2, -2$ ($\rho = -1, 1, 1, 7, 1/7$, residues $4, 1, 2, 3, 1 \bmod 5$) proves all four 5-adic valuation formulas for $k \ge 2$, and the guard $(K+2)^2 > (B/2)(4K+3)$ for $2^7 \mid q, 5^{v_5(q)} > K+2$ is exact.

### 2.3 Appendix B3: Uniform-in-$U$ Near-Hit Count (§3.1–§3.6)

- **HOSTILE CHECK on uniformity in $U$ and every constant in (8)–(11):**
  - **Step 1 (§3.1, Eq. (10) & (11)):** For $Q \ge 1$, $t = K(Q) \ge 1$, $Q|R_s| < 1/2$ for $s \in \{t, t+1\}$, determinant forces $Q E_s - P' Q_s \ne 0$ for at least one $s$, so $Q_s |Qe - P'| > 1/2$ with $Q_s \le 4Q(4t+3)$ and $t \le \log_2 Q + 3$. Applying to $Q = q/g$ gives $g^2 < 8U(4H_q + 15) \le 64 U H_q$ for $H_q \ge 4$. Since $H_q \ge C_0 U \log_2(2U) \ge 600 U$ ($U \ge 1$), $g < \sqrt{64/600} H_q < H_q$. For $\ell \in \{2, 3, 5\}$, $\ell \nmid Q_t$ for all $t$, so coincidences force $2^{\theta H_q^\alpha} \le \ell^{v_\ell(q)} \le g < H_q$, contradicting $\theta H_q^\alpha > \log_2 H_q$.
  - **Verification of Eq. (11):** Writing $\log_2(H/c_*) = \frac{2}{\alpha}\log_2(H^{\alpha/2}) + \log_2(1/c_*) \le \frac{2}{\alpha} H^{\alpha/2} + \frac{1}{c_*} \le \frac{3}{\alpha c_*} H^{\alpha/2}$ (valid since $H \ge 600 > 1$ and $0 < \alpha, c_* \le 1$). The second inequality $\frac{3}{\alpha c_*} H^{\alpha/2} \le \alpha c_* H^\alpha$ holds iff $H \ge (3/(\alpha^2 c_*^2))^{2/\alpha}$, which is strictly implied by $H \ge C_0 = \max(600, (32/(\alpha^2 c_*^2))^{2/\alpha})$. Moreover $c_* H^\alpha \ge 1024/(\alpha^4 c_*^3) \ge 1024 > 1$. Checked symbolically and numerically across extreme grids ($\alpha \in [10^{-3}, 1]$, $\theta \in [10^{-4}, 10^5]$, $D \in [1, 192]$).
  - **Step 2 (§3.2):** Applying (2) with $J = 1$ ($q \ge 2^{600} \ge 7$): if $k < 64U$, $Q_k \le \prod_{1 \le t < k}(4t+3) < (4k)^{k-1} < (256U)^{64U}$ (valid for all real $U \ge 1$), so $H_q < \log_2(4U) + 64U\log_2(256U) \le 2 U \log_2(2U) + 512 U \log_2(2U) = 514 U \log_2(2U) < 600 U \log_2(2U) \le H_q$, contradiction. Thus $k \ge 64U$, $|ah| < 4U$, $k \le H_q + 3$, and the signed pair count is $4 \sum_{a=1}^{\lfloor 4U \rfloor} \lfloor 4U/a \rfloor \le 16U H_{\lfloor 4U \rfloor} \le 16U(1 + \ln(4U))$ for every real $U \ge 1$. Each triple $(a, h, k)$ determines $q = F(k)/2$ uniquely.
  - **Step 3 (§3.3, adjugate bound on $m$ and $d$):** On $k = s + \ell^2 t$ ($1 \le s \le \ell^2, t \ge 0$), normalizing $(a', h') = (a, h)/\ell^w$ ($w = \min(v_\ell(a), v_\ell(h)) < \log_\ell(4U) \le \log_2(4U)$) gives $f(t) = (-1)^k F(k)/\ell^w \in \mathbb{Z}_\ell\langle t \rangle$ with termwise valuation lower bound $B_n = \lfloor 2n/\ell \rfloor + \lfloor 2n/\ell^2 \rfloor - v_\ell(n!) > \sigma n - 2$ and $B_n \ge 0$ for all $n \ge 0$ and all primes $\ell \ge 2$ ($\sigma = (\ell^2 - 2)/(\ell^2(\ell - 1)) > 0$). Strict monotonicity of $Q_s/Q_{s-1}$ from $s = 1$ guarantees $\Delta_s = Q_s Q_{s+\ell^2-1} - Q_{s+\ell^2} Q_{s-1} < 0$. Multiplying $(f(0), f(1))^T$ by the integral adjugate shows $m = \min_j v_\ell(c_j) \le v_\ell(\Delta_s) \le M_\ell$, **completely independent of $(a, h)$ and $U$**. Every term $n > (M_\ell + 2)/\sigma$ has $B_n > M_\ell \ge m$, so $d = \max\{j : v_\ell(c_j) = m\} \le 2\lfloor(M_\ell+2)/\sigma\rfloor = d_\ell$, also **completely independent of $(a, h)$ and $U$**. Furthermore $\sigma \le 1/2 \Rightarrow d_\ell \ge 4M_\ell + 8 > M_\ell$ for all primes $\ell$.
  - **Step 4 (§3.4, divided differences, $d=0$, two-step growth, $1 + \log^* X$):**
    - Using $H \ge 600 U > 4U$, $M \le D$, $c_* H^\alpha \ge 1$, (11), and $\theta \ge 4Dc_*$, $\log_2(4U) + M < \log_2 H + D \le 2 D c_* H^\alpha \le \theta H^\alpha / 2$, so $A - m \ge \theta H^\alpha / 2 > 0$.
    - For $d = 0$, $v_\ell(f(t)) = m < A$ at every integer $t$, excluding even a single hit.
    - For $d \ge 1$, the divided difference on $d+1$ distinct integral nodes $t_0, \dots, t_d$ sends $t^n$ to $0$ ($n < d$), $1$ ($n = d$), and an integer $h_{n-d}(t_0, \dots, t_d) \in \mathbb{Z}$ ($n > d$), so $v_\ell(\Delta(f)) = m$ exactly. Ultrametric pigeonhole gives $i \ne j$ with $v_\ell(t_i - t_j) \ge (A - m)/d \ge \theta H^\alpha / (2D) \ge 2 c_* H^\alpha$, hence $H' + 3 > |k_i - k_j| = \ell^2 |t_i - t_j| \ge 2^{2c_* H^\alpha}$. Since $2^{c_* H^\alpha} \ge H \ge 600$, $H' \ge 2^{c_* H^\alpha}$.
    - Splitting by ordinal mod $d$ gives $d$ sublists obeying $H' \ge 2^{c_* H^\alpha}$; in **two** steps, $H'' \ge 2^{c_* 2^{\alpha c_* H^\alpha}} \ge 2^H$ directly from (11). Taking alternate entries yields at most $2d \le 2D$ lists per $(a, h, s)$. Every nonempty list starts at $y_0 \ge 600 > 1$ and satisfies $y_{r+1} \ge 2^{y_r}$, so $\log_2^{(m-1)} X \ge y_0 > 1 \Rightarrow m \le \log^* X < 1 + \log^* X$ (and $0 \le 1 + \log^* X$ for empty lists). Summing yields (9).
    - **Direct $D=1$ cross-check for $\ell \in \{2, 3, 5\}$:** Re-verified completely. With $D = 1$, $c_* = \min(1, \theta/4)$, $\log_2(4U) + 4 < 2 \log_2 H \le 2 c_* H^\alpha$, and the pairwise cross-determinant formulas (`pade_ratio_distance_two_even`/`odd` mod 4 at $\ell=2$, `pade_three_factor` mod 3 at $\ell=3$, §2.4 mod 5 at $\ell=5$) yield $v_\ell(k - l) \ge \theta H^\alpha - \log_2(4U) - 4 \ge 2 c_* H^\alpha$, replacing $2D\ell^2$ by $2m_\ell$ ($m_2=4, m_3=3, m_5=5$).
  - **Step 5 (§3.5, arbitrary primes $\ell \notin \{2, 3, 5\}$ & reduced fractions):**
    - Noncoincident hits work verbatim for every prime $\ell$. Palindrome $Q_{\ell-1-t} \equiv Q_t \pmod \ell$ follows from `padeDenominator_shift_congr_signed` at $(-t-1) + \ell$ and $Q_{-t-1} = -Q_t$; Padé-unit primes ($\ell \nmid Q_t$ for $0 \le t \le (\ell-1)/2$, e.g. $17, 19$) satisfy unrestricted (8)–(9).
    - Coincident hits at non-unit primes ($7, 11, 13, \dots$): counting one representative per distinct reduced Padé fraction uses the `(1, 0)` group ($+1$ in (9)). **Minor finding `m1`:** because $v_\ell(Q_{t_i}) \ge \theta H_{q_i}^\alpha - \log_2 H_{q_i}$ has a height-dependent $-\log_2 H_{q_i}$ term, one cannot substitute $H_{q_i} \ge H$ directly into both terms before applying (11); the argument holds by applying (11) at each $H_{q_i}$ individually to obtain $v_\ell(Q_{t_i}) - m \ge \theta H_{q_i}^\alpha / 2 \ge \theta H^\alpha / 2$ (equivalently, $\theta x^\alpha - \log_2 x$ is strictly increasing for $x \ge C_0$ since $\alpha \theta C_0^\alpha \ge 4096 > 1/\ln 2$).
    - Refutation of $\ell \nmid P$ injectivity ($19/7 = 38/14 = E_2/Q_2$, both nearest with $7 \nmid P$ and $C < 10$) and the conditional obstruction ($\Theta_\ell(\sqrt{k})$ hits at $U = 1$ with $\ell \nmid P$ if $v_\ell(Q_k) \ge \theta(\log_2(Q_k\sqrt{k}))^\alpha$) are verified and honestly scoped.
  - **Payoff over all lags (§3.6):** Injectivity of $(i, j) \mapsto b^j - b^i$ via the largest power of the **whole base** $b$, $v_\ell(q) = i v_\ell(b) \ge \theta H_q^\alpha$, uniform $O_{b,\alpha}(U\log(2U)(1+\log^* X))$ count above $j \ge 1 + C_0 U \log_2(2U)/\log_2 b$, trivial early-pair cost $O_{b,\alpha}((U\log(2U))^2)$, contrast with `GF-550` fixed-period sparsity, elementary determinant spacing (**Nit `n3`:** $q'/q + q/q' \le 4 b^{j'-j}$ holds for all $b \ge 2$ via $\frac{1}{2}b^j \le (1-b^{-1})b^j \le q < b^j$, slightly sharper than line 306's $b^{j-1} \le q < b^j$), and the Fibonacci word counterexample ($f_n f_{n-1}$ vs $f_{n-1} f_n$ agreeing except on the last two letters, giving $\Theta(F_n)$ pairs with $i \ge j^\alpha, L \ge j$) are all verified.

---

## 3. Literature Audit & Paşol–Zaharescu (2019) (§4)

Independent web and formula checks confirmed the cited statements and scope boundaries in §4:

- **C. S. Davis (1978)** (*J. Austral. Math. Soc. A* **25**, 497–502, Theorem 1): $\liminf C(q)\log q / \log\log q = 1/2$ over unrestricted denominators. Combining with (5) gives $L_e(i, j) < j + \log_b j - \log_b\log j + O_b(1)$ (including $i=0$), with a floor tending to $0$, not a positive half-integer floor or $\log^*$ count. Accurate.
- **DLMF 18.34.1 & Elsner–Komatsu–Shiokawa (2007/2009):** Checking $y_k(x; a) = {}_2F_0(-k, k+a-1; -; -x/2)$ at $a = 2, x = -2$ directly recovers $y_k(-2; 2) = \sum_{j=0}^k \frac{(-1)^j}{j!}\prod_{u=1-j}^j (k+u) = S(k) = (-1)^k Q_k$. Accurate.
- **V. Paşol & A. Zaharescu (2019)** (*Math. Z.* **292**, 499–511): under $q_0 = 0, q_1 = 1$, $Q_k = q_{3k-1}$ ($k \ge 1$) matches $q_2 = 1, q_5 = 7, q_8 = 71, q_{11} = 1001$, splitting into $q_{6u-1}$ (even $k$) and $q_{6u+2}$ (odd $k$). Astra candidly acknowledges their odd-prime local analyticity and Strassmann discussion as a real overlap, while correctly separating what the present note adds (uniform-in-$(a, h)$ degree bound $d_\ell$, explicit height count (9), and inclusion of $\ell = 2$).
- **B. Adamczewski (arXiv:1205.0961)** and **Y. Bugeaud & D. H. Kim (arXiv:1510.00282 / Ann. SNS Pisa 2017; arXiv:1510.00279 / Trans. AMS 2019; arXiv:2510.02059v2 / Math. Scand. 132 (2026), 319–333):** Bibliographic records, complexity/return-time distinctions ($p(n)$ and first-return $r(n)$ vs additive all-pair exclusion with a small-$i$ strip), and non-improvement of $r(n)$ or $p(n)$ are accurately stated.
- **Priority honesty:** Line 340 explicitly records **partial or adjacent results only** and declares that historical priority is **not established**, noting bounded search coverage without full MathSciNet/zbMATH or paywalled full-text verification. Appropriate and honest.

---

## 4. GF-550 §4 Record Correction Audit (§6)

Direct inspection of [notes/phase64/w1-e2-euler-allbases-astra.md](../phase64/w1-e2-euler-allbases-astra.md#L95-L104), [notes/phase64/r1-e2-euler-allbases-review-opus.md](../phase64/r1-e2-euler-allbases-review-opus.md#L126-L141), and [docs/registry/GF.toml](../../docs/registry/GF.toml#L8509-L8516) confirms:

1. In Phase 64, line 13 (headline) and `GF.toml` lines 8514–8515 were updated for R1-E2 M1, **but line 103 of `w1-e2-euler-allbases-astra.md` still retains the unpatched stale claim** ("The looser $O_{b,s,U}(\log(2+n_0))$ also suffices... In fact the same argument for $\log\log(3+n_0)$ gives $O_{b,s,U}(1+\log\log(3+X))$ unrestricted shifts").
2. Astra's verbatim replacement paragraph (line 387) accurately resolves both R1-E2 **M1** and **m1**: it keeps $b^{2(n-n_0)} C_{n_0} \le U \Rightarrow n - n_0 = O_{b,s,U}(\log(2+n_0))$, sums to $O_{b,s,U}(\log(2+X))$ via exponential doubling of $\log(2+n_0)$ on finitely many lists of first occurrences, correctly states the uniform $O_{b,s}(U\log(2U)(1+\log^* X))$ scope (primitive $b \nmid P_n$, plus $n=0$ at cost $1$; unrestricted when $\gcd(b, 30) > 1$), and explicitly leaves the unrestricted $O_{b,s,U}(1+\log\log(3+X))$ bound for bases prime to $30$ **Open**.
3. Astra also correctly flags that `GF.toml` line 8514's fixed-center window sentence ("is $O_{b,C}(1 + \log^* X)$") omits the $\gcd(b, 30) > 1$ qualifier proved in Phase 64 §5 (where general bases give $O_{b,H}(\log(2X))$).

---

## 5. Wave III Lean 4 Blueprint Audit (§5)

All 39 local file and line-anchor links in `w1-e2-euler-lags-astra.md` were programmatically checked against the workspace: every file exists and every declaration/heading resolves (with one minor line offset in `n4`). Compatibility of the proposed `NormalityChecker/Phase65EulerVariableLags.lean` with `Phase64DecimalEuler.lean`, `ComplementaryRadixBounds.lean`, `GlobalArithmeticBounds.lean`, `ClassicalDigitObstructions.lean`, `SimpleNormalityKernel.lean`, and `Phase63DoublingWindowDiscrepancy.lean` was checked declaration by declaration:

- **Module header & `import all` pattern:** Matches `Phase64DecimalEuler.lean` and `Phase65DecimalEulerEffective.lean` (`module`, `public import`, `import all` for private helpers, `@[expose] public section`). Across all six opened namespaces, there is exactly **one** private-declaration name collision: `hits` (`Phase63DoublingWindowDiscrepancy.lean:72` vs `Phase64DecimalEuler.lean:200`). Since the blueprint uses `hit`/`passes`/`row`/`checked` rather than `hits`, it will not conflict unless Wave III unfolds `passes`; even cleaner is opening only `Phase63DoublingWindowDiscrepancy (distInt_le_integer)` rather than the whole namespace.
- **Step 1–2 (`euler_general_floor`, lines 365–375):** Every referenced declaration exists with matching signature (`pade_lower_bound` at `ComplementaryRadixBounds.lean:933`, `distInt_eq_abs_integer` at `ComplementaryRadixBounds.lean:2079`, `noCoincidence` at `Phase64DecimalEuler.lean:1043`, `pade_general_half_integer` at `ComplementaryRadixBounds.lean:1592` with 11 destructured fields matching `⟨t,a,h,ht,ha,hh,hpar,hl,hu,hcoord,herr⟩`).
- **Step 3 (`coordinates`, line 376) — Minor finding `m2`:** `h₁₀` in `Phase64DecimalEuler.coordinates` has implication type `B = 257 → q = 9 * 10^n`. In Lean 4, `h₁₀ := by omega` fails because `omega` does not introduce an implication; use `h₁₀ := by intro h; omega` (or `fun _ => by omega`). The remaining arguments (`hb := by omega`, `hg`, and `by rw [form, padePrevious_step]; exact hcoord.symm`) match `Phase64DecimalEuler.lean:1228–1232`.
- **Step 4 (GF-469 linear bound & Eq. (4), line 377) — Minor finding `m3`:**
  - The low-risk linear version (`2 ^ multiplicity 2 (eulerEvenDenominator t) ≤ 8*(t+2)` via `t % 4` splitting, updating `pade_adjacent_power_two_bound` to `16*(t+2)`, and mirroring `handBound` with `2^(v-8) ≤ 16*(k+1)`) is clean and directly compatible with `ComplementaryRadixBounds.lean:1895` and `Phase64DecimalEuler.lean:984`.
  - **Important Wave III guard for Eq. (4):** To reach $A_B(K+1) < 2^v$ with error $16B^2/(J+1)$, Wave III **cannot** simply parameterize `Phase64DecimalEuler.noCoincidence` ([Phase64DecimalEuler.lean:1043–1081](../../NormalityChecker/Phase64DecimalEuler.lean#L1043-L1081)) by `U := (B : ℝ)/2`, because `noCoincidence` discards one factor of $g \ge 2^v$ (via `hm : (D i : ℝ) ≤ q`) and therefore requires $(B/2)(4K+3) < 2^v$, which is **false** under Eq. (4)'s sharp hypothesis whenever $16(K+1) < 2^v \le 18K + 13.5$ ($B=9, K \ge 2$) or $32(K+1) < 2^v \le 34K + 25.5$ ($B=17, K \ge 4$). Wave III must prove the quadratic Eq. (1) bound directly (keeping both factors of $2^v$ so `2^(2v) > (B/2)(4K+3)`).
- **Steps 5–6 (word lemma & B2 specialization, lines 378–379):** Fully compatible with `SimpleNormalityKernel.wordAt` (`:65`), `SimpleNormalityKernel.wordAt_lt` (`:184`), `ComplementaryRadixBounds.shift_bounds` (`:25`), `ComplementaryRadixBounds.word_append` (`:236`), and `Phase63DoublingWindowDiscrepancy.distInt_le_integer` (`:225`).

---

## 6. Structured Findings Table

| ID | Severity | Location | Finding | Actionable Fix |
|---|---|---|---|---|
| `m1` | Minor | `notes/phase65/w1-e2-euler-lags-astra.md:296` | In §3.5 (arbitrary-prime coincidences via `(1, 0)`), $v_\ell(Q_{t_i}) \ge \theta H_{q_i}^\alpha - \log_2 H_{q_i}$ has a height-dependent negative term $-\log_2 H_{q_i}$, so substituting $H_{q_i} \ge H$ before applying (11) goes the wrong way. The conclusion is true because applying (11) at each $H_{q_i}$ gives $v_\ell(Q_{t_i}) - m \ge \theta H_{q_i}^\alpha / 2 \ge \theta H^\alpha / 2$ (equivalently, $\theta x^\alpha - \log_2 x$ is strictly increasing for $x \ge C_0$). | Add one clarifying sentence in §3.5 stating that (11) is applied at each $H_{q_i}$ individually to get $v_\ell(Q_{t_i}) - m \ge \theta H_{q_i}^\alpha / 2 \ge \theta H^\alpha / 2$ before the divided-difference step. |
| `m2` | Minor | `notes/phase65/w1-e2-euler-lags-astra.md:376` | Lean blueprint Step 3 writes `h₁₀ := by omega` for `coordinates`'s implication parameter `B = 257 → q = 9 * 10^n`; `omega` does not auto-introduce implications in Lean 4. | Replace `h₁₀ := by omega` with `h₁₀ := by intro h; omega` (or `fun _ => by omega`). |
| `m3` | Minor | `notes/phase65/w1-e2-euler-lags-astra.md:377` | Lean blueprint Step 4 correctly calls for proving (1) for `U := (B : ℝ)/2`, but should explicitly warn that `Phase64DecimalEuler.noCoincidence` drops one factor of $2^v$ and fails when $A_B(K+1) < 2^v \le (B/2)(4K+3)$. Also `open Phase63DoublingWindowDiscrepancy Phase64DecimalEuler` after `import all` introduces one private collision on `hits`. | Add a one-line Wave III note to prove the quadratic $2^{2v} > (B/2)(4K+3)$ coincidence lemma directly rather than refactoring linear `noCoincidence`, and open only `Phase63DoublingWindowDiscrepancy (distInt_le_integer)`. |
| `n1` | Nit | `scripts/phase65_w1_e2_euler_lags_opus.py:1095-1102` | Step-2 sanity check asserts `<= 578 U floor(log2 2U)` (leftover draft constant) rather than the note's tighter proved constant `514` (line 217; max observed ratio is `414.00` at $U=1$). | Optionally tighten `578` to `514` if revising the verifier in a later wave. |
| `n2` | Nit | `scripts/phase65_w1_e2_euler_lags_opus.py:684,1106` | Line 684 checks `9*(4*h+3) < 2**vl` rather than the note's stated `129*(4*h+3) < 2**vl` (line 98; both hold); line 1106 checks the looser `16*u*(1+bitlen(4u))` rather than `16*u*(1+ln(4u))` (line 220; proved analytically). | Optionally strengthen line 684 to `129*(4*h+3) < 2**vl` if the script is revisited. |
| `n3` | Nit | `notes/phase65/w1-e2-euler-lags-astra.md:316-317` | The elementary determinant bound $U(q'/q + q/q') \le 4 U b^{j'-j}$ holds for all $b \ge 2$ via $\frac{1}{2}b^j \le (1-b^{-1})b^j \le q < b^j$, slightly sharper than line 306's $b^{j-1} \le q < b^j$ (which gives $2b \cdot b^{j'-j}$ for $b \ge 3$). | State $\frac{1}{2}b^j \le q < b^j$ explicitly on line 317 to make the factor `4` self-contained. |
| `n4` | Nit | `notes/phase65/w1-e2-euler-lags-astra.md:82` | The anchor `Phase64DecimalEuler.lean#L529` lands on `private def hand` rather than `small9`/`small17` at lines 555–556. | Optionally point to `#L555-L556` (or label the link `hand, small9 and small17`). |

---

*End of referee report. Cross-provider AI review is internal review and is not independent human peer review.*
