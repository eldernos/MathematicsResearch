# Referee Report R2-Ex-E1E2-Neon: Effective Euler Repetitions at Variable Lags and Reverse Transfer

- **Referee:** R2-Ex-E1E2-Neon (Antigravity Gemini 4 Neon, xhigh) — cross-provider AI referee.
- **Notice:** Cross-provider AI review is internal review and **not independent human peer review**.
- **Lane & Branch:** Phase 65, Wave II Exchange `W2-Ex-E1E2` (authored by Codex GPT-6.3 Astra) on branch `research/phase-65-classical-repetitions` (base `250deacac3e2a771e6ea40e00ef4a8fb92737f57`).
- **Audited Targets (read-only, verified unmodified before and after replay):**
  1. [w2-ex-e1e2-astra.md](w2-ex-e1e2-astra.md) (`41,386` bytes, `431` LF, `0` CR, no BOM, SHA-256 `9126e0c28a187e97a637769efd526814eaf129db451a8f5754f9e927f54c211b`)
  2. [phase65_w2_ex_e1e2_astra.py](../../scripts/phase65_w2_ex_e1e2_astra.py) (`16,809` bytes, `455` LF, `0` CR, no BOM, SHA-256 `4772f2421577621df2fed0a6403b6c8b0ac8d3dd535552b9a20a0a48a621d695`)

## Verdict & Finding Counts

**Verdict: Accept.**

| Severity | Count | Summary |
|---|---|---|
| **Critical** | 0 | None |
| **Major** | 0 | None |
| **Minor** | 0 | None |
| **Nit** | 4 | `n1` (line 394 heading anchor missing `-5` suffix); `n2` (minor Lean line-anchor offsets at lines 157, 298); `n3` (script stdout prints `K_b(N)` where note writes `H_b(N)`); `n4` (line 15 "exactly" vs §1.1 superset list, already clarified at lines 54 and 69) |

Every mathematical argument — the direct chord transfer (§2.2), the new signed last-index estimate (§2.3), all ten variable-lag rows across bases 2, 4, 6, and 10 (§1, §3), the periodic and constant-run corollaries (§1.2), the decimal $c=1$ reduction to two Padé forms and four residue pairs modulo $D = \mathrm{lcm}(1, \dots, 64)$ with $K_2 > K_1^{5/4}$ spacing (§4), the single-candidate-per-$j$ isolation and $O((\log X)^2)$ strip/total count (§5), the all-index reverse transfer $C(9 \cdot 10^n) > 418/5$ for every $n \ge 2$ (§6), the finite exception census through $j = 65536$ (§1.1), and the Wave III Lean 4 blueprint (`Phase65EulerVariableLags.lean`, §7) — survived hostile independent re-derivation and independent replay with zero Critical, Major, or Minor defects.

---

## 1. File Fingerprints, Independent Replay, and AST Audit

### 1.1 Pre- and Post-Replay Fingerprints

| File | Bytes | LF | CR | BOM | SHA-256 (before & after replay) | Match |
|---|---|---|---|---|---|---|
| `notes/phase65/w2-ex-e1e2-astra.md` | 41,386 | 431 | 0 | No | `9126e0c28a187e97a637769efd526814eaf129db451a8f5754f9e927f54c211b` | Exact, unmodified |
| `scripts/phase65_w2_ex_e1e2_astra.py` | 16,809 | 455 | 0 | No | `4772f2421577621df2fed0a6403b6c8b0ac8d3dd535552b9a20a0a48a621d695` | Exact, unmodified |

Normalized digest check on `w2-ex-e1e2-astra.md` (replacing the 64 hex digits at line 429 with 64 ASCII `0`s): `50fb4fca247f5fd98ded9579c00477345bdb9a549eb26bf42e519eb750bfc6f3` — **exact match**.

### 1.2 Independent Replay (Windows, Repo Root)

Both commands were executed from `C:\Users\chaos\MathematicsResearch`:

- `python -I -B scripts/phase65_w2_ex_e1e2_astra.py`
- `python -I -B -O scripts/phase65_w2_ex_e1e2_astra.py`

| Metric | `-I -B` | `-I -B -O` | Expected | Status |
|---|---|---|---|---|
| Exit code | `0` | `0` | `0` | Pass |
| Elapsed (ms) | `8235.9` | `8349.2` | — | Pass |
| `stderr` bytes | `0` | `0` | `0` | Pass |
| `stderr` SHA-256 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | empty | Pass |
| `stdout` bytes | `4,573` | `4,573` | `4,573` | Pass |
| `stdout` LF / CR | `71` / `0` | `71` / `0` | `71` / `0` (pure LF) | Pass |
| `stdout` SHA-256 | `374aeefdab6b1be34d8aea11b7580c3bfdf763799a9164e743de907e485e139c` | `374aeefdab6b1be34d8aea11b7580c3bfdf763799a9164e743de907e485e139c` | exact match | Pass (byte-identical) |

### 1.3 Independent AST and Exact-Arithmetic Audit

An independent `ast.parse` / `ast.walk` inspection of `scripts/phase65_w2_ex_e1e2_astra.py` confirmed:

- `0` `float` or `complex` `ast.Constant` literals; `0` `float`/`complex` `ast.Name` references; `0` `float`/`complex` `ast.Attribute` accesses; `0` banned imports.
- `0` `ast.Div` (true-division) operators; `0` `ast.Assert` statements (every check goes through `check()`, raising `Failure`, so `-O` strips nothing).
- Imports restricted strictly to `ast`, `hashlib`, `math`, `sys`, `fractions.Fraction`, and `pathlib.Path`. Every `math.*` call is restricted to integer-returning `{'factorial', 'gcd', 'isqrt', 'lcm'}`.
- All `36` `ast.Pow` (`**`) nodes and `4` `pow()` calls were audited individually: every exponent is a provably nonnegative integer (on `int` or `Fraction`), and the four `pow(10, ..., m)` calls are 3-argument modular exponentiations returning `int`.
- All 11 source negative fixtures plus the 5 behavioral negative fixtures (explicit failure under `-O`, negative gap in `chord_j` and `signed_k`, insufficient-precision `digits`, wrong-length `verify_triple`) execute and pass under both modes.

---

## 2. Ultra-Skeptical Mathematical Re-Derivation

### 2.1 Explicit Variable-Lag Exclusions in Bases 2, 4, 6, and 10 (§1–§3)

- **Core Padé arithmetic & coincidence Eq. (1) (§2.1):** Verified directly: $Q_0=Q_1=E_0=1$, $E_1=3$, $Q_{-1}=-1$, $V_{k+1}=(4k+2)V_k+V_{k-1}$ ($k \ge 1$), $E_{k+1}Q_k - E_k Q_{k+1} = 2(-1)^k$, $1 \le Q_{k+1}|R_k| < 2$, $(-1)^k R_k > 0$, $4k+2 < Q_{k+1}/Q_k \le 4k+3$ ($k \ge 1$), and $(Q_k, 30) = 1$ (initial blocks $1,1,1 \bmod 3$ and $1,1,2,1,1 \bmod 5$). Since $q < b^j$, $K(q) = \max\{k : Q_k \le 4q\} \le H_b(j) = \max\{k : Q_k < 4b^j\}$ always. At any coincidence $P/q = E_t/Q_t$ ($t \ge 1$, while $t=0$ is impossible since $|qe - q| > 1.7q > 1/2$), coprimality gives $q = g Q_t, P = g E_t, t \le K$, and $C(q) = g^2 Q_t |R_t| \ge g^2 / (4t+3)$. Keeping the quadratic factor $g^2$ is decisive at the linear cut.
- **Direct chord transfer Eq. (2) (§2.2):** Verified algebraic identity $g_J(U, x) = \frac{(U/x + 2x/n)^2}{2m} + \frac{2x^2}{n} = \text{latticeProfile}(U, J, x)$ (with $m = 4J+2, n = 4J+6$), convexity in $z = x^2$ (`convex_profile_le_max`), strict antitonicity in $J$, $Q_{J+1} \ge Q_5 = 18089 \ge 7$, $2^{2v} > 256(K+1)^2 > \frac{17}{2}(4K+3)$ for noncoincidence, and $2^v > 16(K+1) \ge 96 \Rightarrow 2^v \ge 128 \Rightarrow 256 \mid 2q$. Strictness of $C(q) > U$ even at the boundary $G_J(U) = B/2 - U$ holds because `pade_lattice_half_integer_sharp` yields a strict `<` error bound.
- **New signed estimate at the last index $k = K$ (§2.3, Eq. (3)–(4)):** Re-derived every step from scratch without assuming $Q_{J+1} \le q$:
  - With $s = (-1)^{k-1}$, $u = q/Q_k \ge 1/4$, $z = Q_{k-1}/Q_k \in (0, 1/A)$ ($A = 4k-2$, valid for all $k \ge 2$ since $Q_k = (4k-2)Q_{k-1} + Q_{k-2}$ and $Q_{k-2} \ge 1$), $w = -s Q_k R_k = Q_k |R_k| \in (0, 2/(A+4))$, and $wu = q|R_k| < 2q/Q_{k+1} < 1/2$ (from $4q < Q_{k+1}$): determinant inversion gives $2u = a + hz$, $2P = a E_k + h E_{k-1}$, $a \equiv h \pmod 2$, and the exact identity $s q (qe - P) = hu - wu^2$.
  - From (3), $A(M-2U) \ge M^2 \ge 8U(M-2U)$ (by $(M-4U)^2 \ge 0$), so $A \ge 8U$. Noncoincidence gives $a \ne 0, h \ne 0$ (both $k-1, k \ge 1$). Since $|h| \le U/u + wu < 4U + 1/2$, $a \le -1$ forces $h = (2u-a)/z > 3A/2 \ge 12U > 4U + 1/2$ (for $U \ge 1$), contradiction; hence $a \ge 1$.
  - Assuming $a|h| \ge M$:
    1. If $h > 0$: $t = hu > ha/2 \ge M/2$, and $wu^2 < u/2 \le t/2$ gives $C(q) = t - wu^2 > t/2$, so $t < 2U$ (already contradictory if $M \ge 4U$). On $[0, 2U]$, $t - 2t^2/(A+4)$ has derivative $1 - 4t/(A+4) \ge 1 - 8U/(A+4) > 0$, so $C(q) > t - 2t^2/(A+4) \ge M/2 - M^2/(2(A+4)) > M/2 - M^2/(2A) \ge U$, contradiction.
    2. If $h = -d < 0$ ($d \ge 1$): $s q(qe - P) = -(du + wu^2) < 0$ gives $C(q) = du + wu^2 > du$, hence $d < 4U$. Substituting $u = (a - dz)/2$ gives $C(q) > ad/2 - d^2/(2A)$. For $d \le M$ this is $> M/2 - M^2/(2A) \ge U$; for $M < d < 4U$, $a \ge 1$ and monotonicity of $d/2 - d^2/(2A)$ on $[0, 4U]$ (derivative $1/2 - d/A \ge 0$ since $A \ge 8U$) give the same contradiction.
  - Thus $a > 0, h \ne 0, |ah| < M$. Eq. (4) follows cleanly for $K \ge 5$ with $4K-2 \ge 2B$ (giving $U = B/2 - B^2/(2(4K-2)) \ge B/4 \ge 9/4 > 1$).
- **Modular sweeps, valuation bounds, and all ten rows (§3.1–§3.3):**
  - Independently re-verified all 10 rows of the §3.2 table (`oldJ`, `fixedJ`, `targetJ`, `target_j0`, `chordM_J`, `chordM_j0`, `signedK`, `signed_j0`), plus the line 207 chord-branch uniqueness inequalities $4k-2 > M-1$ and $2(M-1)(Q_k + Q_{k-1}) < Q_{k+1}$ at every listed chord index (and all larger $k$).
  - Checked GF-469 2-adic bounds (`8(k+1)` for $M=4$, `16(k+1)` for $M \in \{7, 9, 16\}$, `32(k+1)` for $M \in \{17, 23\}$), the odd-prime parity factor two ($2 p^{v_p(\text{core})} \le k+1$ using that even $k$ or both $k \mp 1$ at odd $k$ are positive even integers and $p \in \{3, 5\}$ divides at most one neighbor), and the mixed seven-row bounds ($2 \cdot 5^{v_5(q)} \le k+2$; $4 \cdot 5^{v_5(q)} \le k+2 \Rightarrow 2 \cdot 5^{v_5(q)} \le k+1$ when $v_2(q) \ge 3$; and $5 \cdot 2^{v_2(q)} \le 2(k+2)$ when $5 \mid q$, which applies to base 6 via $5 \mid 6^r - 1$ without requiring a 3-adic second-root lemma).
  - **Zero gap between $j \le 65536$ and $j > 65536$:** For every row, $j \le 65536$ is exhaustively covered by §1.1, while for $j > 65536$, $4q \ge 4(b-1)b^{65536} \ge 4b^{65536}$ gives $K(q) \ge H_b(65536) \in \{5091, 9516, 12007, 15079\} \gg \max(\text{signed } k) = 73$ (and even replacing $H$ by $K$ forces $i \ge 13 \ge 4$ in base 6, $c=1$ and $i \ge 6 \ge 4$ in base 10, $c=1$, automatically discharging the small-scale $i \ge 4$ guard of line 207). Every coincidence bound (1) and required modulus (`8`, `(4,3)`, `16`, `(16,3)`, `(32,3)`) was verified for every row, including at the small boundary $k = 3$ for the four $c=0$ rows.
  - **Simpler column & §1.2 corollaries:** Independently confirmed $H_b(65536) = 5091, 9516, 12007, 15079$, $d(H_b(65536)+3) < 65536$, and $4H_b(65536)+2 \ge b^d$ for $d = 12, 6, 5, 4$. Induction yields $H_b(j) \le H_b(N) + t + 1$ on $N + td < j \le N + (t+1)d$, hence $d(H_b(j)+2) < j$ for all $j > 65536$, so every non-strict simpler test strictly implies its sharper test for all $j > 65536$. All three constant-run bullets in §1.2 (`i - 1` for binary $i \ge 2$ except $i = 2, 5$ with lengths $2, 6$; `i` for quaternary and senary $i \ge 1$; `i - 1` for decimal $i \ge 2$) are exact.

### 2.2 Single-Candidate Isolation and $O((\log X)^2)$ Count Across All Starts (§5, §5.1)

- **Rational test (7):** Using $Q_t \ge 2b^j$ gives $q|e - E_t/Q_t| < 2b^j/Q_t^2 \le b^{-j}/2 \le b^{c-j}/2$, so (7) is necessary for $L \ge j - c$ and implies $\|qe\| < 3b^{c-j}$.
- **Universal lower bound $C(y) \ge 1/(4H+8) > 1/j$ for $1 \le y < b^j$ ($j > N$):** Verified completely, including the boundary $k = K(y) = 1$: $sy(ye-P) = hu - wu^2$ holds algebraically for all $k \ge 0$, with $u \ge 1/4$ and $0 < wu < 1/2$. If $h = 0$, Eq. (1) gives $C(y) \ge 1/(4k+3) \ge 1/(4H+3)$; if $h \ne 0$, $|h - wu| > 1/2$ gives $C(y) = u|h - wu| > 1/8 > 1/(4H+8)$. Since $d \ge 4$ in all four bases, $4H+8 = 4(H+2) \le d(H+2) < j$.
- **At most one surviving start per $j > 65536$ (no hidden exception inside the strip):**
  - Confirmed $2^{j/4} > 60j$ for all $j \ge N$ (via $2^N > (60(N+1))^4$ and $2 N^4 > (N+1)^4$), which strictly exceeds every simpler test, forcing every strip index to obey $i \le j/4$. Since at most one index ($i_*$ for decimal $c=1$) can lie outside the uniform strip, for any two survivors $0 \le i_1 < i_2 < j$ we must have $i_1 \le j/4$ (including $i_1 = 0$).
  - Subcase $i_2 \le 3j/4$: $y = q_1 - q_2 = b^{i_2} - b^{i_1} \in (0, b^{3j/4})$ gives $C(y) < 6 b^c \cdot b^{-j/4} \le 60 \cdot 2^{-j/4} < 1/j$, contradiction.
  - Subcase $i_2 > 3j/4$ ($r_2 = j - i_2 \in [1, j/4)$): exact identity $y = b^{r_2} q_2 - (b^{r_2}-1) q_1 = b^{i_1}(b^{r_2}-1) \in (0, b^{j/2})$ gives $\|ye\| < 6 b^{r_2+c-j}$ and $C(y) < 6 b^c \cdot b^{i_1 + 2r_2 - j} < 60 \cdot 2^{-j/4} < 1/j$, contradiction.
- **$O(\log X)$ distinct lags and $O((\log X)^2)$ candidates through $X$ (§5.1):**
  - On $(T, 5T/4]$ ($T \ge N$, not required to be integral), let $t = \min(j_1, j_2) > T \ge N$. Failure of the simpler test in every row implies $2^{i_\ell} < 4 j_\ell < 5t$ (verified row-by-row: max coefficient is $8/3 < 4$). From $2^t > (5t)^{32}$ ($t \ge N$), $x = \max(i_1, i_2) < t/32$. If $r_2 - r_1 = \delta > 0$, then $\delta < 5t/4 - (t - x) = t/4 + x$, and $y = b^{x-i_2} q_2 - b^{x-i_1+\delta} q_1 = b^x(b^\delta - 1) \in (0, b^t)$ satisfies $C(y) < 6 b^{2x+2\delta+c-t} < 60 \cdot 2^{-3t/8} < 1/t$, contradiction.
  - Covering $(N, X]$ by at most $1 + \lfloor \log_{5/4}(X/N) \rfloor$ intervals gives at most one strip lag per interval, at most $1 + \lfloor \log_2(4X) \rfloor$ starts per interval, and combining with §1.1 and §4's $O(\log\log X)$ pairs yields $O(\log X)$ distinct lags and $O((\log X)^2)$ pairs per row.

### 2.3 Decimal $c = 1$ Reduction, 24-Lift Independent Replay, and Open Scope (§4)

- **Two Padé forms & four residue pairs mod $D = \mathrm{lcm}(1, \dots, 64)$:**
  - Verified $17 Q_k + Q_{k-1} = -F(-k)$ where $F(k) = Q_k + 17 Q_{k-1}$, and confirmed that the second orientation maps $(i, r)$ to $((i+r) \bmod d, (-r) \bmod d)$ in Eq. (6).
  - **Independent replay:** Parsed all `24` lifts (`303` reported modulus entries) from verifier stdout and replayed every lift in **reverse modulus order** for **both** orientations `Q_k + 17 Q_{k-1}` and `17 Q_k + Q_{k-1}` directly from the recurrence (checking oddness, $10^d \equiv 1 \pmod m$, and exact period $2m$). Both orientations independently reduced all 16 top lifts from `720720` to the exact four pairs $\{(0, 1), (d/2, 1), (1, d-1), (d/2 + 1, d-1)\}$.
  - Verified CRT combination: because $1 \not\equiv -1 \pmod{720720}$, the sign of $r \bmod 720720$ is locked across all 16 top lifts $d_f = 720720 \cdot f$, with $\mathrm{lcm}(d_f) = D = 1182266884102822267511361600$ and $\mathrm{lcm}(d_f / 2) = D / 2 = 591133442051411133755680800$. Combined with E1's exclusion of $r = 1$ ($i \ge 2$) and $i \ge 6$ above the start test for $j > 65536$, this forces $r > 1$ and $i \ge D/2$.
- **Exact per-$j$ adjustment and $K_2 > K_1^{5/4}$ spacing:** Verified $k_{\max} - k_{\min} \le 1$ (at most one even $k$), disjoint mod-5 constraints ($k \equiv 3 \bmod 5$ for $(1, 17)$ and $k \equiv 2 \bmod 5$ for $(17, 1)$, unifying to $x \equiv 3 \bmod 5$ after orientation), the signed shift-law translation by a multiple of $M = 2^{m+1} 5^m$ preserving $M \mid \Delta'$ and yielding $10^m / 2 \mid x - y$, and the crucial monotonicity $K_1 < K_2 \Rightarrow 2 \cdot 5^{i_2} > K_2 + 1 > K_1 + 1 \Rightarrow 2 \cdot 5^{\min(i_1, i_2)} > K_1 + 1$, giving $K_2 > (2^{m-2}-1)(K_1+1) > K_1^{5/4}$ ($m \ge D/2 > 10$) and $O(\log\log X)$ pairs.
- **Honest Open status:** Correctly states why odd-modulus image sieves stop ($F(\pm 1) = \pm 18$ hits $2(10-1) = 18$ at every odd modulus coprime to $10$), why Phase 64's Jacobi argument for $9 \cdot 10^i$ does not transfer to $10^r - 1$, and leaves unrestricted elimination of decimal $c = 1$ explicitly **Open**.

### 2.4 Hostile Check on Reverse Transfer: $C(9 \cdot 10^n) > 418/5$ for EVERY $n \ge 2$ (§6)

- **Why 2-adic sharpening alone leaves E1's chord cutoffs unchanged:** Confirmed directly against [Phase65DecimalEulerEffective.lean](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L293-L325): `decimal_growth_explicit` already holds for every $n \ge 64$, whereas E1's chord cutoffs ($n \ge 4028, 4602$ with power envelope; $n \ge 3548, 4062$ with exact $Q_{J+1}$) are determined solely by $G_J(U) \le 257/2 - U$ ($J = 1104, 1244$) and $Q_{J+1} \le 9 \cdot 10^n$. Tightening the 2-adic bound only moves the already-subordinate growth base below 64; $B = 17$ ($17/2 = 8.5$) cannot reach $81$ or $418/5$.
- **New signed proof & relaxation of $k \ge 260$ to $k \ge 175, 185$:**
  - Verified Eq. (3) at $M = 257$: for $U = 81$, $(4k-2)(95) \ge 66049 \iff k \ge 175$ ($k=174$ gives $65930 < 66049$, $k=175$ gives $66310$); for $U = 418/5$, $(4k-2)(449/5) \ge 66049 \iff k \ge 185$ ($k=184$ gives $329566/5$, $k=185$ gives $331362/5$).
  - Audited every single lemma in [Phase64DecimalEuler.lean](../../NormalityChecker/Phase64DecimalEuler.lean) invoked to exclude $175 \le k < 260$:
    * `positiveCoord` (`:1117`) is bypassed because §2.3 already proves $a > 0$ (and $4k-2 \ge 698 > 256$ suffices anyway);
    * `checked` (`:574`), `hit` (`:262`), and `reject_sound` (`:299`) have **no** lower bound on $k$;
    * `handBound` (`:984`) and `noException` (`:1131`) require only `3 ≤ k` (and `decimalMods` (`:642`) / `noException` require `8 ≤ n`), all satisfied for $k \ge 175$ and $n \ge 421 \ge 64 \ge 8$.
  - No new Jacobi hypothesis is added, and `decimal_growth_explicit` ($n \ge 64$) discharges both noncoincidence and `handBound`.
- **Zero-gap overlap check across every $n \ge 2$:**
  - Independently computed $Q_{175}, Q_{185}, Q_{260}, Q_{1105}, Q_{1245}, Q_{10001}$ and verified exact strict inequalities:
    * $36 \cdot 10^{420} < Q_{175} \le 36 \cdot 10^{421}$ (signed $U = 81$ tail starts at $n = 421$);
    * $36 \cdot 10^{448} < Q_{185} \le 36 \cdot 10^{449}$ (signed $U = 418/5$ tail starts at $n = 449$);
    * $36 \cdot 10^{669} < Q_{260} \le 36 \cdot 10^{670}$ (fallback keeping `k ≥ 260` starts at $n = 670$);
    * $9 \cdot 10^{3547} < Q_{1105} \le 9 \cdot 10^{3548}$, $9 \cdot 10^{4061} < Q_{1245} \le 9 \cdot 10^{4062}$, and $9 \cdot 10^{41681} < Q_{10001} \le 9 \cdot 10^{41682}$.
  - Independently computed $e$ via binary-splitting Taylor sum at $m = 1600$ (distinct from the verifier's $m = 1500$) and certified exact nearest-integer cells for every $0 \le n \le 455$:
    * $C(9) \approx 4.180828 \le 81 < 418/5$ ($n = 0$ fails);
    * $C(90) \approx 31.917189 \le 81 < 418/5$ ($n = 1$ fails);
    * $C(900) \approx 408.281052 > 418/5 = 83.6$, and $\min_{2 \le n \le 455} C(9 \cdot 10^n) = C(900) > 408.28$.
  - Finite check covers `0..420` (for $81$) and `0..448` (for $418/5$); analytic tail covers $n \ge 421$ and $n \ge 449$ respectively — **exact adjacency, zero off-by-one gap, every $n \ge 2$ genuinely covered**. Also verified the constant-block reduction $9\{10^n e\} - d = 10^{-n}(9\{10^{2n} e\} - d) \Rightarrow C(9 \cdot 10^n) \le 81$.

### 2.5 Independent Finite-Exception Census Through $j = 65536$ (§1.1)

Independently computed $131,080$ fractional digits of $e$ in bases `2, 4, 6, 10` using a binary-splitting Taylor sum at $m = 34500$ (distinct from Astra's $m = 34000$) and recursive divide-and-conquer base conversion, then ran an exhaustive scan through $j = 65536$ using a different bucket split (brute-force for $j \le 23$, 20-digit prefix buckets for $24 \le j \le 65536$):

- All four `131,080`-byte digit digests matched the verifier's SHA-256 values identically (`4aa0279e...`, `5a2edecc...`, `c346112c...`, `ccb1b638...`).
- Confirmed the exact exception tables:
  * Base 2: $c=0 \to \{(0,3,4)\}$; $c=1 \to \{(0,2,1),(0,3,4),(1,4,3),(5,6,5)\}$; $c=2 \to \{(0,3,4),(2,3,1),(1,4,3),(5,6,5)\}$; $c=3 \to \{(1,4,3),(2,5,2),(5,6,5),(5,7,4),(6,7,4)\}$ (with only `(5,7,4)` having even lag).
  * Base 4 ($c=0, 1$) and Base 6 ($c=0, 1$): zero exceptions.
  * Base 10: $c=0 \to \emptyset$; $c=1 \to \{(1,5,4)\}$ (`1828|1` vs `1828|4`).
- Verified the start-test status of the listed entries (see `n4`): under the simpler test only `(5,6,5)`, `(2,3,1)`, `(5,7,4)`, and `(1,5,4)` pass; under the sharper test only `(1,5,4)` passes.

---

## 3. Wave III Lean 4 Blueprint Audit (§7)

Checked every import, visibility modifier, namespace open, notation, definition, theorem signature, and implementation note in §7 (`NormalityChecker/Phase65EulerVariableLags.lean`) against the live Lean codebase:

1. **R1-E2 review corrections verified incorporated:**
   - `m2`: Line 396 explicitly specifies `h₁₀ := by intro h; omega` for `Phase64DecimalEuler.coordinates`.
   - `m3`: `coincidence_sq` (lines 339–343) explicitly proves the quadratic Eq. (1) bound `(2 : ℝ)^(2*v) ≤ (4*t + 3) * (q * |q * exp 1 - p|)` instead of reusing linear `noCoincidence`, and line 320 restricts the Phase 63 open to `open Phase63DoublingWindowDiscrepancy (distInt_le_integer)`, cleanly avoiding the `hits` collision (`Phase63DoublingWindowDiscrepancy.hits` vs private `Phase64DecimalEuler.hits`).
2. **Visibility & transitive public imports:** Verified that every symbol appearing in public signatures (`padeDenominator`, `padeNumerator`, `distInt`, `latticeProfile`, `eulerEvenDenominator`, `wordAt`, `multiplicity`) is public and transitively exported by `public import NormalityChecker.Phase65DecimalEulerEffective`. Zero declaration name collisions occur across all six opened namespaces plus `distInt_le_integer`.
3. **Direct Lean 4.36.0 elaboration check (Hail, read-only `--stdin`):** Piped the exact §7 module header, opens, notations, definitions, all 10 theorem signatures (with temporary `sorry` bodies in stdin only; zero files written or modified), and `#check` queries for all 24 referenced helper declarations directly into `lake env lean --stdin` on Hail (`~/phase38-full-gate`, Lean 4.36.0). **Result: exit code `0`, zero errors, zero name collisions**, confirming full syntactic, visibility, and type compatibility with `Phase64DecimalEuler.lean`, `Phase65DecimalEulerEffective.lean`, `ComplementaryRadixBounds.lean`, `ClassicalDigitObstructions.lean`, `GlobalArithmeticBounds.lean`, `SimpleNormalityKernel.lean`, and `Phase63DoublingWindowDiscrepancy.lean`. (No Lean proofs were written or claimed; this checks blueprint readiness only.)

---

## 4. Evidence Labels, Benchmarks, and Links Audit (§8)

- **Canonical evidence labels:** Strictly separates all seven canonical labels (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`) in §8 and inline section headers. Confirmed local `NormalityChecker/Phase65DecimalEulerEffective.lean` matches the cited Hail SHA-256 `edb2eddf75ab579f4ec29a26010c030ef28064fcd6562c0a6053bb34966c148e` (`40,285` bytes).
- **Benchmark & peer-review discipline:** Confirmed zero modifications to `docs/benchmarks/classical-constants.toml` (`BC-16` remains completely unchanged; normality of $e$ remains open), zero registry or Lean file edits, and explicit disclosure on line 431 that cross-model review is internal review and not independent human peer review.
- **Link audit:** Checked all 34 local markdown links in `w2-ex-e1e2-astra.md`. All 34 target files exist and 33 of 34 anchors resolve (one heading slug mismatch in `n1` and two slight line-offset anchors in `n2`).

---

## 5. Structured Findings Table

| ID | Severity | Location | Finding | Actionable Fix |
|---|---|---|---|---|
| `n1` | Nit | `notes/phase65/w2-ex-e1e2-astra.md:394` | Anchor `[review corrections m2 and m3](r1-e2-euler-lags-review-neon.md#5-wave-iii-lean-4-blueprint-audit)` omits the trailing `-5` produced by GitHub Markdown from `## 5. Wave III Lean 4 Blueprint Audit (§5)`. | Change the fragment to `#5-wave-iii-lean-4-blueprint-audit-5` if revising the note. |
| `n2` | Nit | `notes/phase65/w2-ex-e1e2-astra.md:157,298` | Line-anchor precision: `Phase64DecimalEuler.lean#L529` lands on `private def hand` rather than `small9`/`small17` at `#L555-L556`; `#L1190` lands on line 2 (`push_cast at he`) of the `B = 257` branch beginning at `#L1189`. | Optionally update to `#L555-L556` and `#L1189` if revising. |
| `n3` | Nit | `scripts/phase65_w2_ex_e1e2_astra.py:148` | Stdout prints `K_b(N) strict upper scale` using E2's older symbol `K_b(N)`, whereas the note standardizes on `H_b(N)` (lines 10, 214). | Leave untouched to preserve the frozen verifier hash, or rename to `H_b(N)` if the script is ever re-cut. |
| `n4` | Nit | `notes/phase65/w2-ex-e1e2-astra.md:15` | Line 15 writes "whenever either start test passes, subject to **exactly** the finite exceptions in §1.1", whereas §1.1 lists all exceptions through $j = 65536$ regardless of start test (lines 54 and 69 already note that several listed entries fail the start tests; only `(5,6,5)`, `(2,3,1)`, `(5,7,4)`, and `(1,5,4)` pass the simpler test, and only `(1,5,4)` passes the sharper test). | Optionally replace "exactly" with "at most" on line 15 if revising the prose. |

---

*End of referee report. Cross-provider AI review is internal review and is not independent human peer review.*
