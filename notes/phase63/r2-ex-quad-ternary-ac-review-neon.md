# Phase 63 Wave II Cross-Provider Review (`R2-Ex-QuadTernary-AC-Neon`)

- **Review ID:** `R2-Ex-QuadTernary-AC-Neon`
- **Reviewer model / harness:** Gemini 4 Neon (XHigh), Antigravity harness
- **Audited deliverable:** `W2-Ex-QuadTernary-AC` (Astra xhigh)
- **Repository / branch:** `eldernos/MathematicsResearch`, branch `research/phase-63-classical-digit-distribution`
- **Verdict:** **Accept with minor fixes** (0 Critical, 0 Major, 1 Minor, 4 Nit)

Cross-provider AI review is internal review, not independent human peer review.

---

## 1. Audited Source Artifacts & Dual-Mode Replay Verification

Both audited targets were verified read-only (unmodified), with pure LF line endings (`0` CR bytes):

| File | Bytes | CR bytes | SHA-256 |
|---|---:|---:|---|
| `notes/phase63/w2-ex-quad-ternary-ac-astra.md` | 39,353 | 0 | `2999f978588baea9d6363fdac88c93f65040d0795b518be1a2876b80fdd8fe48` |
| `scripts/phase63_w2_ex_quad_ternary_ac_astra.py` | 22,271 | 0 | `cbfad4af36d082f6d3452cfb226df7569938cd3617f1448a721071569312d94e` |

### Independent Dual-Mode Replay

Both commands were executed cleanly on Windows CPython without modifying any files:

- `python -I -B scripts/phase63_w2_ex_quad_ternary_ac_astra.py`
  - Exit code: `0`
  - Stdout: `640` bytes, `0` CR bytes, SHA-256 `5348712a71347b2417066db1196dc740e2f7846ff10bd6e9d158eead603a464c`
  - Stderr: `0` bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `python -I -B -O scripts/phase63_w2_ex_quad_ternary_ac_astra.py`
  - Exit code: `0`
  - Stdout: `640` bytes, `0` CR bytes, SHA-256 `5348712a71347b2417066db1196dc740e2f7846ff10bd6e9d158eead603a464c`
  - Stderr: `0` bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

The raw stdout streams are byte-identical across both modes and match the verifier byte count (`22,271`), stdout byte count (`640`), and SHA-256 receipts in §7 bit-for-bit. Every numerical figure in §7's two tables and prose matches the replayed stdout line-for-line.

### Independent AST Audit

An independent `ast.parse` / `ast.walk` inspection of `scripts/phase63_w2_ex_quad_ternary_ac_astra.py` confirmed:

- Zero `float` literals, zero `complex` literals, zero `ast.Div` nodes (`/` or `/=`), zero `ast.Assert` nodes.
- All 14 `ast.BinOp` `ast.Pow` (`**`) nodes use nonnegative integer literal exponents (`2`, `4`, `5`, `10`); zero `ast.AugAssign` with `ast.Pow`.
- Zero dynamic evaluation (`eval`, `exec`, `compile`, `__import__`); `getattr` appears only in `audit()` inspecting fixed AST attribute names.
- Standard-library imports only (`ast`, `collections.Counter`, `fractions.Fraction`, `hashlib.sha256`, `itertools.combinations`, `math.gcd`, `math.isqrt`, `pathlib.Path`, `sys`).
- All 21 AST negative fixtures and 3 active rejection probes (`check(False, ...)`, `separated([2, 3, 4])`, `norm_pair(..., 0)`) are caught specifically as `ValueError` via `rejects()` (no silent `SyntaxError` masking).

---

## 2. Hostile Line-by-Line Mathematical Rederivation

### 2.1 Unconditional $\sqrt{8n/\pi} + n^{1/4}/44$ Binary-Ones Overshoot (§§1–3)

Every step was independently rederived from raw binary digits and checked for off-by-one, double-counting, Cauchy-Schwarz, or direction-of-inequality errors. **No mathematical flaw was found.**

1. **Weighted-rectangle transposition inequality (1) and the `1/6 -> 1/4` exponent jump:**
   - For finite $V \subset \mathbb{Z}$, $r_s = |\{(x,y)\in V^2 : x+y=s\}|$ (including diagonal $x=y$), $|F_s| = r_s$, $d(x) = |\{s \text{ bad} : x \in F_s\}|$, $K_h = \{u \in V : u + h \in V\}$ ($h > 0$), $k_h = |K_h|$.
   - A rectangle $(h, u, v)$ ($h > 0$, $u < v$ in $K_h$) has $d = v - u > 0$, $u, u+h \in K_d$, so $a = k_h \ge 2$ and $b = k_d \ge 2$. Transposition $T(h, u, v) = (d, u, u+h)$ is a genuine involution on all rectangles (fixed points when $d = h$, i.e. $u + h = v$, satisfy $a = b$ and require no distinctness assumption on the four corners).
   - For any third start $x \in K_h \setminus \{u, v\}$, set $s = x + u + h$, $t = x + v + h$. Then $t - s = v - u = d > 0$. Checking all coincidence cases among $\{x, u, x+h, u+h\}$ (with $h > 0$ and $x \ne u$): if $x = u + h$ then $s = 2x = u + (x+h)$ has $\ge 3$ ordered pairs; if $u = x + h$ then $s = 2u = x + (u+h)$ has $\ge 3$ ordered pairs; otherwise all four are distinct and $r_s \ge 4$. Identically $r_t \ge 3$. In every case $\{x, x+h\} \subseteq F_s \cap F_t$ has size 2, so $c_{st} = |F_s \cap F_t| \ge 2$.
   - **Injectivity check:** Since $h > 0$, $x < x + h$, so $(s, t, \{x, x+h\})$ uniquely recovers $x$, $x + h$, $h = (x+h) - x$, $u = s - (x+h)$, and $v = t - (x+h)$.
   - **Dual codegree & upper bound on $L$:** For $w \in F_s \cap F_t$, $(s - w) + (t - s) = t - w \in V$, so $w \mapsto s - w$ injects $F_s \cap F_t$ into $K_{t-s}$; hence $c_{st} \le k_{t-s}$. When $c_{st} \ge 2$, $k_{t-s} - 1 \ge c_{st} - 1 \ge 1$, giving
     $$L = \sum_{\text{rect}} \frac{a-2}{b-1} \le \sum_{\substack{s < t \text{ bad}\\ c_{st} \ge 2}} \frac{\binom{c_{st}}{2}}{k_{t-s} - 1} \le \frac{1}{2} \sum_{s < t \text{ bad}} c_{st} = \frac{1}{2} \sum_{x \in V} \binom{d(x)}{2}.$$
   - **Lower bound on $L$:** For integer $a \ge 2$, $\frac{1}{3} - f(a) = \frac{(a-3)(a-4)}{3a(a-1)} \ge 0$, so $3 f(a) \le 1$. For integers $a, b \ge 2$ not both 2, $\frac{a-2}{b-1} + \frac{b-2}{a-1} \ge 1$ (immediate if one is 2; for $A = a-1 \ge 2, B = b-1 \ge 2$, $\frac{A}{B} + \frac{B}{A} - \frac{1}{A} - \frac{1}{B} \ge 2 - 1 = 1$). Hence $3(f(a) + f(b)) \le 2\big(\frac{a-2}{b-1} + \frac{b-2}{a-1}\big)$ for every rectangle, including $a = b = 2$. Summing over all rectangles (involution $T$ preserves sums even with fixed points) yields $6 \sum_{h>0} (k_h - 2)_+ \le 4 L$, hence $3\sum_{h>0} (k_h - 2)_+ \le 2L \le \sum_{x \in V} \binom{d(x)}{2}$.
   - **Why the exponent jumps from `1/6` to `1/4`:** Keeping the true shift denominator $k_{t-s} - 1$ cancels one factor of $c_{st} - 1$, making the post-deletion excess bound $\frac{\tau}{6}(2A_W + |W|)$ **linear** in $\tau$ rather than quadratic. Under degree cap $\tau$, $\sum_x d(x) = \sum_{r_s \ge 3} r_s \le 2 A_V + |V|$ (since every $r_s \ge 4$ satisfies $r_s \le 2(r_s-2)$, and every $r_s = 3$ is odd, hence has a unique diagonal $s = 2z$ with $z \in V$). Optimizing $\tau A_W$ against $(J/\tau)(A_V - A_W)$ with $J \asymp X^{1/2}$ chooses $\tau \asymp X^{1/4}$, forcing $A(2X) \gtrsim X^{3/4}$ instead of $X^{2/3}$, which yields $n^{1/4}$ against Abel's $A(2X) \lesssim \delta X^{3/4}$.

2. **Deletion inequality (2):**
   - Deleting $x \in U$ with $d_U(x) > \tau$ reduces $A_U$ by $2$ per incident bad sum $s$, except for a shortage of $1$ if $s = 2x$ (diagonal deletion) or if $r_s(U) = 3$ (drops to $1$). Each diagonal is deleted at most once ($\le |V|$), and each sum can leave multiplicity 3 at most once and must have had an original diagonal in $V$ ($\le |V|$). (In fact these two events are mutually exclusive per $z \in V$, so the $+2|V|$ error term is even conservative by a factor of 2.) Telescoping gives $2\tau |V \setminus W| \le A_V - A_W + 2|V|$.
   - Even for non-integer $l > 0$, $C_l(W) = \sum_{1 \le h \le \lfloor l \rfloor} k_h(W) \le 2l + \sum_{h>0} (k_h(W) - 2)_+$, and restoring at most $J - 1 < J$ pairs per deleted vertex yields (2), with disjoint budgets $A_W$ and $A_V - A_W$.

3. **Profile-to-excess (§2, eqs. (3)–(5)):**
   - Under uniform profile (3), $J \le (c\sqrt{2/k} + o(1))\sqrt{X}$ holds by $\sqrt{b} - \sqrt{a} \le \sqrt{b - a}$ for $0 \le a \le b$.
   - Mapping $x \mapsto \sqrt{x/X}$ gives $C_l(V)/X \to c^2 I(1/k)$ with
     $$I(a) = \int_0^{\sqrt{1-a}} \sqrt{u^2+a}\, du + (1 - \sqrt{1-a}) - \frac{1}{2} = \frac{1 - \sqrt{1-a}}{2} + \frac{a}{2}\log\frac{1+\sqrt{1-a}}{\sqrt{a}},$$
     verified by direct differentiation.
   - Using $25/8 < \pi < 22/7$, $1 - \sqrt{1-a} > a/2$, and rational Taylor lower bounds for $\log(\sqrt{k}+\sqrt{k-1})$ ($> 5/3$ for $k=8$, $> 3$ for $k=128$):
     - Row 1 ($c^2 = 8/\pi, k = 8, t = 11/10, \alpha = 1/4$): $c\sqrt{2/8} = \sqrt{2/\pi} < 4/5$, margin $= \frac{25}{264} - \frac{11}{120} = \frac{1}{330} > 0$.
     - Row 2 ($c^2 = 4/\pi, k = 128, t = 1/2, \alpha = 1/100$): $c\sqrt{2/128} = 1/(4\sqrt{\pi}) < 1/7$, margin $= \frac{5}{2816} - \frac{1}{600} = \frac{23}{211200} > 0$.
   - **Abel envelope and deficit step (5):** Writing $\sqrt{i-x} = \int_x^i \frac{dv}{2\sqrt{i-v}}$ gives exact $P(i) \le c \int_0^i \frac{S(v)}{2\sqrt{i-v}}dv + D S(i) \le \mu i + 2c\sqrt{i}\,D + D^2$ (with $\int_0^i \frac{\sqrt{v}}{2\sqrt{i-v}}dv = \frac{\pi i}{4}$ and $\mu = \pi c^2/4$). If $S(i) \le c\sqrt{i} - \epsilon\sqrt{X}$ for some integer $i \le X$, then $S(i) \ge 0 \implies i \ge \epsilon^2 X / c^2 > h := \epsilon^2 X / (4c^2)$. On $[i-h, i]$, monotonicity gives $S(v) = S(\lfloor v \rfloor) \le S(i) \le c\sqrt{v} + D - \epsilon\sqrt{X}/2$ (using $\sqrt{i}-\sqrt{v} \le \sqrt{h} = \epsilon\sqrt{X}/(2c)$), producing an exact integral deficit $c(\epsilon\sqrt{X}/2)\sqrt{h} = \epsilon^2 X / 4$, contradicting $P(i) \ge \mu i - o(X)$.

4. **Ordinary binary ones & quadratic family (§3, eq. (6)):**
   - For $y = \sqrt{2}-1$ ($y^2 + 2y = 1$) and $y = \varphi - 1$ ($y^2 + y = 1$), fractional binary digits $e_i$ ($i \ge 1$) are literally the binary ones of $\sqrt{2}$ and $\varphi$ (NOT the reflected $2 - \sqrt{2}$ and $2 - \varphi$, whose negative linear term $-Hz$ prevents positivity of carries; §3 states this distinction explicitly).
   - For general irrational $0 < y < 1$ with $a y^2 + b y = C$ ($a, C \in \mathbb{Z}_{>0}, b \in \mathbb{Z}_{\ge 0}$, including $b = 0$ and $\sqrt{m} - \lfloor \sqrt{m} \rfloor$ with $a = 1$): $U_i = \sum_{s > i} 2^{i-s}(a r_s + b e_s) \in \mathbb{Z}$ satisfies $1 \le U_i \le a(S(i)+2) + b$. Writing $U_i = \lambda_i + v_i$ with $\lambda_i \in \{1, \dots, 2a\}$ gives $v_i \ge 0$, regular-step doubling $2\lambda_{i-1} - \lambda_i \in \{0, 2a\}$, at most $2S(n)$ exceptional steps, $\sum_{i=0}^{n-1} \lambda_i \ge a\mu n - O_a(S(n)+1)$, $a(r_i - 2)_+ \le 2 v_{i-1}$ on regular steps (and $\le 2 v_{i-1} + 2a \le 2 v_{i-1} + 4a$ on exceptional steps), giving (6): $P(n) \ge \mu n - O(S(n)+1)$ and $A(n) \le 2(P(n) - \mu n) + O(S(n)+1)$.
   - Any fixed $O(1)$ additive constant and initial finite segment are absorbed into $D = \delta(2X)^{1/4} + O(1)$, giving $A(2X) \le (4 c \, 2^{3/4} \delta + o(1)) X^{3/4}$.
   - For any power of 2 ($a = 2^m$), every orbit of $r \mapsto ((2r - 1) \bmod 2a) + 1$ enters the unique fixed point $\{2a\}$, so $\mu = 2$ and $c = \sqrt{8/\pi} < 8/5$. With $2^{3/4} < 27/16$ (since $27^4/16^4 = 531441/65536 > 8$),
     $$4 c \, 2^{3/4} / 44 < 4 \cdot \frac{8}{5} \cdot \frac{27}{16} \cdot \frac{1}{44} = \frac{27}{110} < \frac{1}{4} = \alpha,$$
     contradicting §2 Row 1.
   - **Exact Lean theorem supplying the Abel envelope:** `NormalityChecker.Phase57QuadraticFamily.pairMass_le_abel_envelope` (`NormalityChecker/Phase57QuadraticFamily.lean`, lines 521–546), which proves `binaryPairs a N ≤ 2 * N + 2 * leadingConstant * sqrt N * D + D ^ 2` for `leadingConstant = sqrt (8 / π)`. See Minor finding M1 below regarding citation precision and scope for non-power-of-2 $a$.

---

### 2.2 Reflected Bound $G_{\rm long}(N) > N^{3/4}/27$ & Cofinal Reduction (§4)

Rederived completely under the reflected contrary envelope (7) for $z = 2 - \sqrt{2}$ ($(H,C)=(4,2), e=1$) and $z = 2 - \varphi$ ($(H,C)=(3,1), e=2$). **Every inequality, edge case, and constant holds.**

- **Walls and zero-run persistence:** From $T_i = S_i^{\rm old} - D_i/2^i$ with $D_i = 2^i \sqrt{\Delta}\, t_i + t_i^2 > 0$ and $S_i^{\rm old} < S(i)$, we have $-H < T_i < S(i)$ for all $i \ge 0$. In any consecutive gap $p < R$ with $R - p \ge 3$, if $T_i \le -1$ for $i \in [p, t]$ ($t = R - 3$), then $d_{i+1} = d_{i+2} = 0$ gives $T_{i+2} \le -4 \le -H$, breaching the lower wall. Thus $T_i \ge 0$ on $[p, t]$; any zero $T_m = 0$ forces $T_j = 0$ and $r_j = 0$ for all $j \in (m, t]$, and backward recurrence shows $\{m \in [p, t] : T_m = 0\} = [\max(p, \sigma(t)), t]$ whenever $T_t = 0$. Keeping the true successor $R$ (also when $R > N$) ensures $B_R(N) = [\min(N, t) - \max(p, \sigma(t)) + 1]_+$ counts exactly the clipped deep-zero cuts $\le N$, so $G(N)$ is nondecreasing.
- **Carry bounds (8):** Partitioning negative parts of $s_i = T_i - 2$ gives $\sum_{i=0}^n (s_i)_- = 2 G(n) + O(S(n)+1)$ (the two cuts $\{R-2, R-1\}$ before each new digit contribute $\le 2(H+1)S(n)$, parity cuts $T_i = 1$ contribute $\le 2S(n)$, and $T_i < 0$ is impossible on $[p, R-3]$). Crucially, on $\{i \le n : r_i > 2\}$, at most one deep zero per gap (the start $\max(p, \sigma(t))$) can have $r_i > 0$, so $\sum_{i \le n, r_i > 2} (s_i)_- = O(S(n)+1)$ — keeping the coefficient of $G(n)$ in $A(n)$ at $4$ rather than $6$:
  $$P(n) \ge 2n - 2 G(n) - O(S(n)+1), \qquad A(n) \le 2(P(n) - 2n) + 4 G(n) + O(S(n)+1) \le 4 G(n) + O(n^{3/5}).$$
- **Proof of (9) and refutation sufficiency:** Suppose $G_{\rm long}(N) \le N^{3/4}/27$ on an unbounded sequence of even cuts $N = 2X$. Short weights satisfy $G(N) - G_{\rm long}(N) \le L S(N) = O(N^{1/10} \cdot N^{1/2}) = O(N^{3/5})$, so $G(N) \le N^{3/4}/27 + O(N^{3/5})$. By monotonicity of $G$, $P(i) \ge 2i - 2 G(N) - O(\sqrt{N}) = 2i - o(X)$ uniformly for $0 \le i \le X$, triggering §2's Profile Criterion (3). Then (8) gives
  $$A(2X) \le \left(\frac{4 \cdot 2^{3/4}}{27} + o(1)\right) X^{3/4}, \qquad \frac{4 \cdot 2^{3/4}}{27} < \frac{4 \cdot (27/16)}{27} = \frac{1}{4} = \alpha,$$
  contradicting §2 Row 1. Thus $G_{\rm long}(N) > N^{3/4}/27$ at **every** sufficiently large even $N$, and $G_{\rm long}(N) = o(N^{3/4})$ along any unbounded sequence of even cuts genuinely refutes (7).
- **Exact initialized rows (10)–(11) and cofinal reduction (13):**
  - Identity $T_q = 2^{q - 2p}(W_p(q) - D_p)$ holds for $p \le q < R$ (and $W_p(q) = D_p > 0$ forces $q < 2p$). For large $N$ ($L \ge 2$ and exceeding the fixed initial-gap weight), $p > e$ and $p + e \le q = \sigma(R-3) \le R - 3$, with $r_q = 2 T_{q-1}$ even. When $r_q = 2$, $T_{q-1} = 1$ forces an occupied diagonal $i = (q-1)/2$ (for odd $H = 3$, $e = 2 \implies q - 1 > p \implies d_{q-1} = 0$). Next full column is $\min(\tau_p(q), R + e) \ge R - 2$, so $0 \le V_N(q) - k \le e + 2$.
  - For consecutive gap multiplicities $m_d$ starting through $N$: ordered distinct equal-length gaps $(p_i, R_i), (p_j, R_j)$ map injectively to $(p_i, R_j)$ of sum $p_i + R_j = R_i + p_j \le 2N$ (even for a terminal gap $R_j > N$, since $i < j \implies R_i \le p_j \le N$), giving $\sum_d m_d(m_d - 1) \le 2 A(2N) + S(N)$ (the $+S(N)$ holds because $s = 2x \le 2N \implies x \le N$).
  - On cofinal cuts (12) ($G(2N) \le 2^{16} G(N)$): Filter 1 ($m_{R-p} - 1 \ge 2^{21} k$) drops at most $\frac{2 \cdot 4 \cdot 2^{16}}{2^{21}} G(N) + o(G(N)) = (1/4 + o(1)) G(N)$; Filter 2 ($J(p,q) \ge 32 k$, using disjoint $[p,q] \subseteq [1,N]$) drops at most $A(N)/32 \le (1/8 + o(1)) G(N)$; Filter 3 ($k \le N^{1/4}/512$) drops at most $(8/5) \sqrt{N} \cdot N^{1/4}/512 = (1/320 + o(1)) N^{3/4}$. Remaining weight is at least
    $$\left(\frac{5}{8 \cdot 27} - \frac{1}{320} - o(1)\right) N^{3/4} = \left(\frac{1}{50} + \frac{1}{43200} - o(1)\right) N^{3/4},$$
    confirming (13) is a valid sufficient refutation target with strict rational margin $1/43200$.

---

### 2.3 Ternary Conditional $n^{1/4}/600$ Overshoots for Both Outer Digits (§5)

Rederived completely under eventual ternary avoidance of digit `1` past a genuine cut $M \ge 0$ for $\sqrt{2}$ and $\varphi$. **Completely sound.**

- **Initialization & coordinate preservation:** Counting `2` uses $x$ itself ($x^2 + bx = c_0$); counting `0` uses the exact ternary complement $\tilde{x} = 2 - x$ with floors $\tilde{P}_i = 2 Q_i - 1 - P_i$ (by irrationality), digits $\tilde{d}_i = 2 - d_i$, and coefficients $(-4 - b, c_0 - 4 - 2b)$. Both coordinates retain their exact anchor $(B_M, F_M)$ with $(Q_M x - P_M)^2 + B_M(Q_M x - P_M) = F_M$ — no replacement of $x$ by $2x$ occurs. (As noted, $\tilde{B}_M = -B_M - 2 < 0$, so positive bracket (14) is used only on the original number, while (16)–(17) handle both signs via $|B_M|$.)
- **Mod-4 exclusion of zero ($U_k \not\equiv 0 \pmod 4$):** Verified across all four cases:
  - $\varphi$ and $2 - \varphi$: $Q_M = 3^M$ is odd, $B_M$ is odd, $F_M \equiv 1 \pmod 2$, and $U_k \equiv 3 U_{k-1} - 2 B_M e_k \equiv U_{k-1} \equiv 1 \pmod 2$, so $U_k$ stays odd (never $0 \bmod 4$).
  - $\sqrt{2}$ and $2 - \sqrt{2}$: $B_M$ is even, so $U_k \equiv 3 U_{k-1} \pmod 4$ always, and $F_M \equiv 2 - P_M^2 \equiv 1 \text{ or } 2 \pmod 4$, preserving $\{1, 2, 3\} \bmod 4$.
- **Baseline, walls, and negative carries:** Between occupied digits ($e_k = 0$), $\lambda_k \in \{1, 2, 3\}$ swaps $1 \leftrightarrow 3$ and fixes $2$, giving $\sum_{k=0}^{n-1} \lambda_k \ge 2n - S(n) - 1$. Using $\sum_{j \ge 1} 3^{-j} = 1/2$ and $\sum_{j \ge 1} j 3^{-j} = 3/4$ in (16) gives $-|B_M| \le U_k \le |B_M| + 2 S(k) + 3$. If $U_k \le -1$, $J$ consecutive zeros with $3^J > |B_M|$ force $U_{k+J} \le -3^J < -|B_M|$, impossible; hence $\sum_{k=0}^n (-v_k)_+ = O_M(S(n)+1)$ (including the last $J$ cuts).
- **Eq. (17) and constant `1/600`:** Summing (16) gives $2\sum_{k=0}^{n-1} U_k = 4 P(n) + 2 B_M S(n) + U_n - U_0$, yielding $P(n) \ge n - O_M(S(n)+1)$ (so $\mu = 1 \implies c = \sqrt{4\mu/\pi} = \sqrt{4/\pi}$, half the binary pair density $\mu = 2$) and $\sum_{k=0}^{n-1} (v_k)_+ \le \frac{1}{2}(P(n)-n) + O_M(S(n)+1)$. Pointwise, $(3\lambda_{k-1} - \lambda_k)/4 \le (9-1)/4 = 2$ gives $(r_k - 2)_+ \le 3(v_{k-1})_+ + (-v_k)_+ + |B_M| e_k/2$, hence $A(n) \le \frac{3}{2}(P(n) - n) + O_M(S(n)+1)$.
- Shifting by fixed $M$ absorbs into $O_M(1)$ (via $\sqrt{M+k} \le \sqrt{k} + \sqrt{M}$ and $(M+k)^{1/4} \le k^{1/4} + M^{1/4}$). Applying (5) and (17) with $c = \sqrt{4/\pi} < 8/7$ gives
  $$A(2X) \le \left(\frac{3 c \, 2^{3/4}}{600} + o(1)\right) X^{3/4}, \qquad \frac{3 c \, 2^{3/4}}{600} < \frac{3 \cdot (8/7) \cdot (27/16)}{600} = \frac{27}{2800} < \frac{1}{100} = \alpha,$$
  contradicting §2 Row 2. Both outer digits `0` and `2` independently exceed $\sqrt{4n/\pi} + n^{1/4}/600$ for unbounded $n$.
- Also confirmed: the mod-$8D$ bin equivalence in (15) is valid because genuine bins lie in $[0, 3D)$, so $I_a + I_b - I_c - I_d \in (-6D, 6D)$ meets $8D\mathbb{Z}$ only at $0$.

---

### 2.4 Moving-Prime GCD Transfer & Binary Bin Separation (§6)

Rederived the Schlickewei $p$-adic Subspace Theorem adaptation (**External input**) to binary occupied predecessors $p, p' \in E$ and ternary post-2 cuts. **Sound and cleanly segregated from (1)–(17).**

- **Elementary transport (19):** With $G = X^2 + \beta XY + \gamma Y^2$ ($G = D$ in binary, $-F$ in ternary), $L = 2X + \beta Y$, $L^2 - 4G = \Delta Y^2$, retained cuts satisfy $\gcd(G, r) = 1$, and $G_j = h^2 G_i + w(h L_i + w)$. Writing $d = \gcd(g, w)$ and $g_0 = g/d$, we have $\gcd(g_0, w/d) = 1$ even when $g$ and $w$ share prime powers, forcing $g_0 \mid h L_i + w$ and $g_0 \mid (h L_i + w)(h L_i - w) - 4 h^2 G_i = \Delta Y_j^2 - w^2$.
- **Gradedness, conjugation, and floor independence:** Because $E_a = X_a - \xi Y_a$ and $X_a = E_a + \xi Y_a$ both add strictly higher-weight terms, the high-weight filtration coincides in $(E, Y, V)$ and $(X, Y, V)$, giving pivot excess $\dim K - \dim(K \cap A) - \dim(K \cap B) \ge 0$ at every weight split; Subspace Theorem at $\{\infty, r\}$ forces $K_{\mathbb{Q}(\xi)}$ to be graded. Galois conjugation $\xi \mapsto \xi'$ makes $K_{\mathbb{Q}(\xi)}$ simultaneously graded in $E'_a = E_a + (\xi - \xi') Y_a$; taking lowest $E'$-weight parts gives invariance under $T(P(E,Y,V)) = P(E + c_1 Y, Y, V)$, hence under $T^k$, and Vandermonde interpolation + weight separation gives invariance under every $Y_a \partial_{E_a}$. Applying $\prod (Y_a \partial_{E_a})^{\alpha^*_a}$ to a maximal surviving monomial proves every $(Y, V)$-coefficient of a kernel polynomial in $X$ vanishes on the subsequence, preserving arbitrary relations among $Y$'s.
- **Codimension / rank saving:** Dividing cleared integral evaluations of $U$ by prime-to-$r$ divisor $M_n \ge r^{\epsilon \ell - o(\ell)}$ adds no variable primes to $\{\infty, r\}$ and yields two-place product $\le r^{(d D_* C_* - s\epsilon)\ell + o(\ell)}$ with $s = R_* - d$.
  - Distinct ratios ($\theta_1 < \theta_2$): $R_* \ge (m+1)^2 B(2m)$, $d \le 4 B(4m)$, and dividing each exponent by $m+1$ gives $\le 16$ translates (actually $\le 10$) of degree $\le 2m$, so $B(4m) \le 16 B(2m) \implies d/R_* \le 64/(m+1)^2 = O(m^{-2})$.
  - Equal ratios ($\theta_1 = \theta_2$): $0 < w < h = r^{o(\ell)}$, $V = w/h$, $g_0 \ge r^{\epsilon \ell - o(\ell)}$. Reducing $X \equiv -(\beta Y + V)/2$ and $\Delta Y^2 - V^2 = (L_i - V)(L_i + V) - 4 G_i \equiv 0$ preserves total degree $\le 4m$, giving $d \le 2 B_V(4m)$, while floor independence + $Y$-gradedness gives $R_* \ge (m+1)^2 B_V(2m)$. Minimum rank forces $B_V(k) = 1$ or $k+1$, so $d/R_* \le 4/(m+1)^2 = O(m^{-2})$.
- **Binary bin separation & edge obstruction:** Binary $10$-edges satisfy $D_{p+1} = 4 D_p$, explaining why non-occupied cuts cannot be treated as distinct primitive labels. For binary bins $I_i = \lfloor 2^\ell D_i / 2^i \rfloor$, the auxiliary weight-zero Subspace argument forces $\sum_{a \in \Gamma} \epsilon_a 2^{h_a} = 0$ per equal-ratio group $\Gamma$, and unique representation of sums of two powers of two (including diagonals $2^a + 2^a = 2^{a+1}$, which has binary weight 1 vs weight 2 for $2^c + 2^d$, $c < d$) forces a permutation.

---

### 2.5 Wave III Lean 4 Formalization Candidates (§8)

All proposed Wave III targets were checked for non-vacuity and independence from external arithmetic inputs:

1. **Finite weighted-rectangle & deletion inequalities (1)–(2):** Unconditional, strongly non-vacuous (arbitrary finite $V \subset \mathbb{Z}$), zero external inputs. Note: locally clearing positive denominators in `(a-2)(a-1) + (b-2)(b-1) ≥ (a-1)(b-1)` and summing in `ℚ` makes Lean formalization very clean.
2. **Unconditional $n^{1/4}/44$ binary-ones overshoot (§§2–3, power-of-2 $a$ including $\sqrt{2}, \varphi, \sqrt{m}$):** Unconditional, non-vacuous classical breakthrough superseding the repo's kernel-verified $n^{1/10}$ overshoot (`Phase58SaturationEndpoint.lean`), zero external inputs. Practical Wave III tip: replacing the exact limit $C_l(V)/X \to c^2 I(1/k)$ with a finite Riemann lower grid inside $\Omega_{1/k}$ avoids MeasureTheory overhead while preserving the strict `1/330` margin.
3. **Initialized ternary anchors (16)–(17) and conditional $n^{1/4}/600$ overshoots (§5):** Zero external inputs (no Subspace Theorem or Ridout). Note on vacuity: the global avoidance hypothesis ("no ternary 1 after $M$") is conjectured false, so the eventual implication may ultimately be vacuously true once recurrence of 1 is proved; however, its finite anchor core (eq. (16), mod-4 zero exclusion, baseline, walls, and eq. (17)) is concretely inhabited on genuine stretches of lengths 10 and 11, and the conditional theorem is properly labeled `Conditional`.
4. **Signed reflected gap deduction (9) and cofinal reduction (13) (§4):** Zero external inputs (using only the contrary envelope (7) and A2 §5's elementary/Parseval cofinal cuts (12)). As above, (7) is the contrary hypothesis targeted for refutation, while the finite carry identities (8), (10), (11) and gap multiplicity bound are unconditionally inhabited.
5. **Elementary transport divisibility (19):** Unconditional, non-vacuous, zero external inputs.
6. **Asymptotic gcd (18) and bin separation (§6):** Correctly separated as requiring **External input** (Schlickewei's $p$-adic Subspace Theorem).

---

## 3. Itemized Findings

### Critical
None.

### Major
None.

### Minor
- **M1 (Evidence-label scope & explicit Lean citation in §§0, 3):**
  - Lines 33–34 refer to "the Abel envelope identified in A2 §2" without naming the exact kernel-verified declaration `NormalityChecker.Phase57QuadraticFamily.pairMass_le_abel_envelope` (`NormalityChecker/Phase57QuadraticFamily.lean:521-546`).
  - Furthermore, `pairMass_le_abel_envelope` hardcodes `leadingConstant = sqrt (8 / π)` ($\mu = 2$) and establishes only the upper-bound half of (5), not the intermediate integral inequality used in §2's uniform deficit step or the general-$c$ ($\mu < 2$) version needed in §3 when $a$ is not a power of $2$.
  - **Recommended fix:** Cite `NormalityChecker.Phase57QuadraticFamily.pairMass_le_abel_envelope` explicitly, note that the integral deficit argument in §2 is a paper proof, and clarify inside §3 that while the power-of-2 binary results ($\sqrt{2}, \varphi, \sqrt{m}$) and §4 invoke that Lean theorem (`Lean-supported paper proof`), the non-power-of-2 $a$ extension uses the general-$c$ paper calculation (5) (`Paper proof`).

### Nit
- **N1 (`scripts/phase63_w2_ex_quad_ternary_ac_astra.py:191`):** `norm_pair()` checks `abs(fj - h*h*fi) == abs(word*(h*linear + word))` rather than the exact radix-dependent sign (`+` for binary $D_i = G_i$, `-` for ternary $F_i = -G_i$). Exact signs are already checked separately in `binary()` and `outer_run()`, so this is harmless, though checking the exact sign in `norm_pair()` would make the helper tighter.
- **N2 (`scripts/phase63_w2_ex_quad_ternary_ac_astra.py:478` vs. note line 472):** `outer_run()` checks `t[k] <= abs(linear) + 2*s + 4`, whereas line 472 of the note proves the sharper bound `|B_M| + 2 S(k) + 3` (which holds identically).
- **N3 (`notes/phase63/w2-ex-quad-ternary-ac-astra.md:706-709`):** In §7's binary table, `Reflected ones` + `Ordinary ones` sum to `32,976` (including the 80-bit guard), whereas `Eligible gaps` and `Candidate columns` count gaps starting through `32,896`. Adding "(through 32,976)" vs. "(starting through 32,896)" in the table headers would prevent reader confusion.
- **N4 (`scripts/phase63_w2_ex_quad_ternary_ac_astra.py:87`):** `margins()` checks `Q(2, 3)**5 * 67**5 < 40**4 * 9 * 8` (certifying $4 c K_0 < 1/67$), which is true but not referenced in the prose of §4 or §7.

---

## 4. Structured Verdict

**Verdict: Accept with minor fixes.**

All four core mathematical contributions — (1) the weighted-rectangle transposition inequality and unconditional $\sqrt{8n/\pi} + n^{1/4}/44$ binary-ones overshoot for $\sqrt{2}, \varphi$ (and all power-of-2 $a y^2 + b y = C$, including $\sqrt{m}$), (2) the reflected bound $G_{\rm long}(N) > N^{3/4}/27$ at every sufficiently large even cut under (7) and its cofinal reduction (13), (3) the conditional ternary $\sqrt{4n/\pi} + n^{1/4}/600$ overshoots for both outer digits `0` and `2` under eventual avoidance of `1`, and (4) the moving-prime gcd transfer and binary bin separation under Schlickewei's $p$-adic Subspace Theorem — survive full hostile line-by-line rederivation with zero Critical and zero Major issues, and the standalone exact verifier passes dual-mode replay (`-I -B` and `-I -B -O`) and AST auditing identically. Only Minor finding **M1** (explicit Lean citation and `Paper proof` carve-out for non-power-of-2 $a$ in §3) is recommended before Wave III formalization handoff.
