# Phase 61 Wave I · Cross-Provider Skeptical Review (`R1-D1-EulerQuad-Neon`)

- **Reviewer:** `R1-D1-EulerQuad-Neon` (`gemini-4-neon`, `xhigh`)
- **Audited targets (strictly read-only; unmodified):**
  - `notes/phase61/w1-d1-euler-quad-astra.md` (`23,002` bytes, pure LF, authored by Astra `xhigh`)
  - `scripts/phase61_w1_d1_euler_quad_astra.py` (`12,514` bytes, pure LF, SHA-256 `7cf07859eefb4ff3b1aabbb4c71ccffa82450bd24137484f50b6dd4e4fc467a7`)
- **Base Phase 60 verification receipt:** `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43` (verified present in local git history)
- **Verdict:** **`Accept`** (0 `Critical`, 0 `Major`, 2 `Minor`, 4 `Nit`; no mandatory fixes blocking Wave II handoff)
- **Review provenance:** **Cross-provider AI review is not independent human peer review.**

---

## Executive Summary

All four mathematical components of `notes/phase61/w1-d1-euler-quad-astra.md` and every finite verification check in `scripts/phase61_w1_d1_euler_quad_astra.py` withstand adversarial line-by-line scrutiny:

1. **Euler's $e$ (§1):** The sampling countermodel (Eqs. (1)–(3)) genuinely constructs a single real orbit $x$ per $(b, \delta)$ obeying the global waiting envelope $t(u) \le 2u + O_b(1)$ and querying the actual Euler continued-fraction denominator labels at $b^{\alpha p_i}$, with exactly zero covered interior arrivals for all sufficiently large $N$ and greedy exceptional share $\theta \to 1$. The two-endpoint signed edge test (Eqs. (4)–(5)) rigorously yields $\theta \le 1 - \eta/2$ from an edge-rejection share $\eta$, and the finite certificate of **10,863** certified ordinary departures at $b = 2, \delta = 1/8, N = 32,768$ was independently confirmed at higher (64-bit) fractional precision.
2. **Reflected quadratics $2 - \sqrt{2}$ and $2 - \varphi$ (§§2–3):** The exact old-pair quadratic identity Eq. (6), the asymptotic and finite ($R = 525,680$, $\lfloor 256\{(F_R - 1)^2/2^R\}\rfloor = 18 < 32$) rejections of `BA-279`, the iterated forward-column forcing lemma, and the exact zero-carry reconstruction Eq. (8) (via Eqs. (7), (9), (10)) with error $\le p_{\mathrm{first}} + 2S(N)$ are mathematically airtight, including all edge cases ($R = 4$, $S(p) = 1$, clipped terminal gaps, and fresh-pair multiplicity when $k \ge R$).
3. **Revised $\Theta(N^{3/4})$ obstruction (§4, Eqs. (11)–(13)):** Ruthlessly audited and confirmed **sound**. The apparent paradox—simultaneously achieving balanced residue counts in every class modulo the growing modulus $M_i = \lfloor N_i^{1/4}/4 \rfloor$ (Eq. (11)), equidistribution modulo every fixed integer $m$, AND empty sumset tails $(R - (M_i + t + 2), R) \cap (E + E) = \varnothing$—is cleanly resolved by working modulo $4M_i$: setting $e_j \equiv M_i + (j \bmod M_i) \pmod{4M_i}$ cycles uniformly through all residues modulo $M_i$ while trapping moved points in $[M_i, 2M_i - 1] \pmod{4M_i}$, whose pairwise sums lie in $[2M_i, 4M_i - 2] \pmod{4M_i}$ and completely miss $[0, 2M_i - 1] \cup \{4M_i - 1\} \pmod{4M_i}$. Both the pigeonhole-difference proof of Eq. (11) (which even yields a quantitative $O(M_i^{-1/3})$ relative error) and the uniform van der Corput / Weyl differencing proof of fixed-modulus equidistribution are complete and valid.
4. **Independent replay, AST audit, and evidence discipline:** Dual-mode replays (`-I -B` and `-I -B -O`) on both Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 (`memfd_create`) exited `0` with empty stderr, byte-identical stdout, and exact source and stdout SHA-256 parity. An independent AST walk found zero `float`/`complex` literals or names, zero `ast.Div`, zero `ast.Assert`, only approved stdlib imports, and strictly nonnegative integer exponents on all 13 `ast.Pow` nodes. Both open targets ($\theta < 1$ for literal $e$; D2 $J_0(N) = o(N^{3/5})$ for $2 - \sqrt{2}$ and $2 - \varphi$) remain strictly labeled `Open`.

---

## Checklist 1 · Euler's $e$ (§1)

### 1(a). Sampling Countermodel (Eqs. (1)–(3)) — **PASS**

- **Setup and spike dynamics:** Fix $b \ge 2$, $0 < \delta \le 1/8$, $\alpha = 1 - \delta/2$, $a = b - 1$, $s = 1/(b+1)$, $q = 33/32$, $t_j = \lfloor \log_q j \rfloor$, $c = \frac{9\log 2}{8\alpha\log b}$, and for sufficiently large fixed $j_0$,
  $$n_j = \big\lfloor c q^{t_j} 2^{j - t_j} \big\rfloor, \qquad a x = \sum_{j \ge j_0} b^{-n_j}.$$
  For $j \ge 32$, $\log_q(j+1) - \log_q j < 1$, so $t_{j+1} - t_j \in \{0, 1\}$.
  - When $t_{j+1} = t_j$ (doubling), $c q^{t_{j+1}} 2^{j+1-t_{j+1}} = 2 \cdot c q^{t_j} 2^{j-t_j}$, so $2 n_j \le n_{j+1} \le 2 n_j + 1$.
  - When $t_{j+1} = t_j + 1$ (reset), $j - t_j$ stays constant while $q^{t_j}$ multiplies by $q = 33/32$, so $n_{j+1} = q n_j + O(1)$.
  - Hence $n_{j+1} - n_j \ge (q - 1) n_j - O(1) = \frac{1}{32} n_j - O(1) \to \infty$.
- **Exact hits and global waiting envelope:** For $u < n_{j_0} - 1$, $t(u) = n_{j_0} - 1 = O_b(1)$. For $n_j \le u \le n_{j+1} - 2$, $\{a b^u x\} = b^{u - n_{j+1}}(1 + o(1)) \le b^{-2}(1 + o(1)) < \frac{1}{b+1} = s$ (even at $b = 2$, $1/4 < 1/3$ with margin $1/12$). At $u = n_{j+1} - 1$, $\{a b^u x\} = \frac{1}{b} + \varepsilon$ with exponentially small $\varepsilon > 0$; for $b = 2$, $\|1/2 + \varepsilon\| = 1/2 - \varepsilon > 1/3 = s$, and for $b \ge 3$, $1/b + \varepsilon > 1/(b+1) = s$. Moreover, $n_{j+1} \le 2 n_j + 1$ yields $t(u) = n_{j+1} - 1 \le 2 n_j \le 2 u$ for all $u \ge n_{j_0}$ (strictly stronger than $t(u) \le 2u + O_b(1)$).
- **Chain alignment and departure share:** At horizon $N$, $X = \log N$, $p_0 = \lceil X^2 \rceil$, $K = \lfloor \log_b(s N / X^3) \rfloor - 1 = O_b(X) = o(p_0)$. Once $N$ is large enough that $p_0 > n_{j_0}$ and $K < \frac{1}{32} p_0 - O(1)$, the first hit $t(p_0) = n_{j_1} - 1$ gives $p_1 = n_{j_1} + K - 1 \in (n_{j_1}, n_{j_1 + 1} - 1)$, and by induction every interior arrival $p_i$ ($1 \le i < J$) has the exact form $u = n_j + K - 1$ ($j = j_1 + i - 1$).
  - At $u = n_j + K - 1$, $v(u) = b^{u - n_{j+1}}(1 + o(1))$ uniformly across the chain (since $n_j \ge p_0 \to \infty$).
  - At every doubling step ($t_{j+1} = t_j$), $n_{j+1} - (2 - \delta)u = \delta n_j - (2 - \delta)(K - 1) + O(1) \to +\infty$ uniformly, forcing $v(u) < \gamma(u)$ (strictly exceptional).
  - At every reset step ($t_{j+1} = t_j + 1$), $q = 33/32 < 15/8 \le 2 - \delta$, forcing $v(u) > \gamma(u)$ (strictly ordinary).
  - Up to $p_J \ge N - 1$, $n_{j_{\mathrm{end}} - 1} < N$ gives $j_{\mathrm{end}} = O_b(\log N)$ and $J \asymp_b \log N$, while the number of resets is at most $t_{j_{\mathrm{end}}} = \lfloor \log_q j_{\mathrm{end}} \rfloor = O_b(\log\log N)$. Including at most one possible ordinary start $p_0$, all but $O_b(\log\log N)$ of the $J$ departures are exceptional, so the double-exceptional interior-arrival share tends to $1$.
- **Euler label scale and zero window coverage (Eqs. (2)–(3)):** From $D_0 = D_1 = 1$, $D_{m+1} = (4m + 2)D_m + D_{m-1}$, and $(q_{3m-1}, q_{3m}, q_{3m+1}) = ((D_{m+1}-D_m)/2, (D_{m+1}+D_m)/2, D_{m+1})$, summing $\log(D_{m+1}/D_m) = \log(4m) + O(1/m)$ gives Eq. (2):
  $$\alpha u \log b = \lambda \log \lambda + (\log 4 - 1)\lambda + O(\log(2\lambda)).$$
  For $u = n_j + K - 1$ with $j \ge j_1 \to \infty$ uniformly in $N$: $\alpha u \log b = \frac{9\log 2}{8} q^{t_j} 2^{j - t_j}(1 + o(1))$ and $\log \lambda = j \log 2 + O(\log j) = j\log 2 \cdot (1 + o(1))$ uniformly, inverting Eq. (2) to
  $$\frac{\lambda}{2^{j - t_j}} = \frac{9}{8}\frac{q^{t_j}}{j}(1 + o(1)) \in \left[\frac{12}{11} - o(1),\ \frac{9}{8} + o(1)\right],$$
  since $q^{t_j}/j \in (32/33, 1]$ and $(9/8)(32/33) = 12/11$. Because $1 < 12/11 < 9/8 < 8/7$ (margins $1/11$ and $1/56$), for all sufficiently large $N$ every allowed label $\lambda$ of $q_k, q_{k+1}$ lies inside a fixed compact subinterval of $(1, 8/7) \cdot 2^d$ ($d = j - t_j$).
  - Every dyadic tube $|\lambda - 2^r| \le \kappa 2^r / \log(2^r)$ has relative width $o(1)$ and is missed uniformly.
  - Every annulus $[(8/7)8^r, (7/4)8^r] = [(8/7)2^{3r}, (7/4)2^{3r}]$ is missed across all octaves: if $3r \ge d$, $\lambda < (8/7)2^d \le (8/7)8^r$; if $3r \le d - 1$, $\lambda > 2^d \ge 2 \cdot 8^r > (7/4)8^r$.
- **Scope honesty:** Line 39 explicitly notes that $x$ uses its own signed remainders and the true Euler denominator label scale without enforcing Euler's signed numerators.
- **Finite compressed binary control (`sampling_control`, $N = 2^{68100}$, $65000 \le j \le 68000$):** Verified exact. At $b = 2, \delta = 1/8$, $c = \frac{9}{8 \cdot (15/16)} = 6/5$ exactly. Using $m^m < (4/e)^m m^m < D_{m+1} < (8m)^m$ for $m \ge 1$:
  - With $M = \text{lower} + 4 = 17 \cdot 2^{d-4} + 4 < 2^{d+1}$, $8M < 2^{d+4}$ so `16*(d+4)*(lower+4) < 15*p` proves $q_{3M+1} = D_{M+1} < 2^{(15/16)p} < q_{k+1}$, forcing $k \ge 3M + 1$ and every allowed label $\lambda \ge M > 17 \cdot 2^d / 16$.
  - With $U = \text{upper} - 4 = 73 \cdot 2^{d-6} - 4 > 2^d$, `15*p < 16*d*(upper-4)` proves $q_k \le 2^{(15/16)p} < 2^{dU} < U^U < D_{U+1} = q_{3U+1}$, forcing $k + 1 \le 3U + 1$ and every allowed label $\lambda \le U + 2 = \text{upper} - 2 < 73 \cdot 2^d / 64 < (8/7)2^d$ (since $73/64 = 511/448 < 512/448 = 8/7$).
  - Independent verification confirmed $p_0 = 2,228,153,702$, $K = 68,050$, a unique reset at $j = 66,740 \to 66,741$ ($t: 360 \to 361$, $d = 66,380$ constant), $3,000$ strict exceptional doublings (`8*(gap-2) > 7*old_p` implies $v(\text{old\_p}) < 2^{1-\text{gap}} < \frac{1}{2} 2^{-(7/8)\text{old\_p}} < \gamma(\text{old\_p})$), and `p.bit_length()` $\in [64656, 67657]$ throughout. (See `Minor 1` below for two hardening details on the script check.)

### 1(b). Two-Endpoint Signed Edge Test (Eqs. (4)–(5)) — **PASS**

- Let $\varepsilon_u = a b^u e - m_u \in I_u$ and $\varepsilon_v = a b^v e - m_v \in I_v$ with $C = m_v - b^{v-u} m_u$. Then $b^{v-u}\varepsilon_u = C + \varepsilon_v$, i.e., $\varepsilon_u = b^{u-v}(C + \varepsilon_v)$. Since $\gamma(u) = \frac{b}{b+1} b^{-(1-\delta)u} < 1/2$ for all $b \ge 2, \delta \le 1/8, u \ge 1$, a double exception requires $\varepsilon_u \in I_u \cap (-\gamma(u), \gamma(u))$ and $\varepsilon_v \in I_v \cap (-\gamma(v), \gamma(v))$, hence nonemptiness of Eq. (4).
- Among the $J - 1$ eligible edges $p_i \to p_{i+1}$ ($0 \le i \le J - 2$, whose successors $p_{i+1}$ are departures), let $D$ count nonempty tests. Each of the $J - 1 - D$ rejected edges contains an ordinary endpoint in $\{p_0, \dots, p_{J-1}\}$, and every vertex in the path has degree at most $2$, giving at least $\lceil (J - 1 - D)/2 \rceil$ ordinary departures (or $\ge M_{\mathrm{match}}$ for any disjoint matching of rejected edges).
- Thus the exceptional departure count satisfies $E_{\mathrm{exc}} \le J - \frac{J - 1 - D}{2} = \frac{J + 1 + D}{2}$. Dividing by $J \to \infty$ gives $\limsup E_{\mathrm{exc}}/J \le \frac{1 + d}{2} = \theta$ when $\limsup D/(J-1) \le d < 1$ (equivalently $\theta = 1 - \eta/2$ when the rejected-edge share has liminf $\ge \eta$).
- **Eq. (5) derivation verified:** Ordinary departures satisfy $t(p_i) < (2 - \delta)p_i$, so $p_{i+1}/p_i \le (2 - \delta)(1 + O_b(X/p_0))$; exceptional departures satisfy $p_{i+1}/p_i \le 2(1 + O_b(X/p_0))$. Taking logs from $p_0$ to $p_J \ge N - 1$ yields
  $$X - O(\log X) \le J\big[(1 - \theta_N)\log(2 - \delta) + \theta_N \log 2 + O_b(1/X)\big],$$
  which directly gives $\liminf J/X \ge 1/[(1 - \theta)\log(2 - \delta) + \theta \log 2]$ without needing an a priori upper bound on $J$, and disjoint greedy packing with $K/X \to 1/\log b$ yields Eq. (5).

### 1(c). Literal $e$ Certificate at $N = 32,768$ (`10,863` Ordinary Departures) — **PASS**

- `chain_parameters(15)` brackets $\log 2 = 2\operatorname{atanh}(1/3)$ with a rigorous geometric remainder bound $\frac{9}{4(2\cdot 18 + 1)3^{37}}$ and certifies exact $(p_0, K) = (109, 2)$.
- `e_cell(precision)` uses the exact factorial tail $0 < e - \sum_{k=0}^n \frac{1}{k!} < \frac{1}{n!}$ ($n \ge 1$) and verifies equality of floored lower and upper endpoints, certifying $\lfloor 2^{\text{precision}} e \rfloor$ with zero error.
- `row(u)` shifts `head` to a 48-bit fractional window (`precision - v - 48 = 48 >= 0` at `v = 32768`), certifies every hit/non-hit decision against $s = 1/3$, and certifies every departure ordinary via `7*p >= 8*48` and `amin > 0` (so $\|2^p e\| > 2^{-48} > \frac{2}{3} 2^{-(7/8)p} = \gamma(p)$).
- The first 128 departures are independently cross-checked against Euler CF convergents $h_{k+4}/q_{k+4}, h_{k+5}/q_{k+5}$ bracketing $2^{(15/16)p}$ at $q_k \le 2^{(15/16)p} < q_{k+1}$, and all 10,863 steps verify moving-residue transport consistency with $0 < |C| < 2^K$.
- **Independent verification:** An independent 64-bit-window factorial-enclosure script confirmed `jumps = 10863`, `stop = 32768`, maximum wait `16`, and minimum departure phase distance $\ge 2^{-17}$ (attained at $p = 31684$), vastly above $\gamma(p) \le \frac{2}{3} 2^{-95.375}$. (See `Minor 2` below for the stdout `"edges"` vs `"departures"` label nuance.)

---

## Checklist 2 · $\sqrt{2}$ and $\varphi$ (D2, §§2–4)

### 2(a). Exact Quadratic Identity (Eq. (6)) and Zero-Carry Recovery (Eqs. (7)–(10)) — **PASS**

- **Eq. (6):** For $z = (H - \sqrt{\Delta})/2$ with $(H, C, \Delta) \in \{(4, 2, 8), (3, 1, 5)\}$ and consecutive $p < R < V$ in $E$, $y = (F_R - 1)2^{-R} = z - (1 + u_R)2^{-R}$ satisfies
  $$\sum_s a_s 2^{R - s} = \frac{(F_R - 1)^2}{2^R} = H(F_R - 1) - C 2^R + D_R, \qquad D_R = \sqrt{\Delta}(1 + u_R) + 2^{-R}(1 + u_R)^2,$$
  identically. With $L = \min(R, V - R)$, $u_R < 2^{1 - L}$ and $2\sqrt{8} + 4 < 9.66 < 10$ give $0 < D_R - \sqrt{\Delta} < 10 \cdot 2^{-L}$. For $L \ge 8$, $2 + 1/8 < \sqrt{5} < \sqrt{8} < 2 + 7/8 - 10/256$ (exact square check: $(363/128)^2 = 131769/16384 > 8$), forcing $1/8 < \{D_R\} < 7/8$.
- **Forward-column forcing (line 76):** If $a_s = 0$ on $(R + h, R + k]$ with $k = 2h + \lceil \log_2 S(p) \rceil + 5$ and $L \ge 2h + 8$, then $q_h = \sum_{s \le R+h} a_s 2^{R-s} - H(F_R - 1) + C 2^R \in 2^{-h}\mathbb{Z}$ satisfies $0 \le D_R - q_h \le S(p) \sum_{j \ge k+1} 2^{-j} = S(p) 2^{-k} \le \frac{1}{32} 2^{-2h}$, whence $|\sqrt{\Delta} - q_h| < (\frac{10}{256} + \frac{8}{256})2^{-2h} = \frac{9}{128} 2^{-2h} < \frac{1}{7} 2^{-2h}$. Since $\Delta \in \{5, 8\}$ is nonsquare, $|4^h \Delta - (2^h q_h)^2| \ge 1$ and $\sqrt{\Delta} + q_h < 2\sqrt{8} + 1 < 7$, giving the opposite inequality $|\sqrt{\Delta} - q_h| > 2^{-2h}/7$, a contradiction.
- **Eqs. (7)–(10) zero-carry recovery:**
  - Every gap $p < R$ with $R - p \ge 3$ has $R \ge 4$ (as $p \ge 1$) and $d_{R-2} = d_{R-1} = 0, d_R = 1$.
  - From $T_{R-1} = \sum_{s > R-1} r_s 2^{R-1-s} - H u_{R-1} > -H \ge -4$ and $T_{R-1} \le 4 T_{R-3}$, integrality forces $T_{R-3} \ge 0$.
  - Three recurrence steps give $8 T_{R-3} = T_R - H + W_R$. Combining with $T_R = H F_R - C 2^R - \sum_{s \le R} r_s 2^{R-s}$ and $r_s = a_s$ for all $s \le R$ (as $(p, R) \cap E = \varnothing$ forces any $j + k \le R$ with $j, k \ge 1$ to satisfy $j, k \le p$) yields Eq. (9):
    $$W_R + \sum_{j > 0} a_{R+j} 2^{-j} = 8 T_{R-3} + D_R.$$
  - Since $R \ge 4$, $2 < \sqrt{5} < D_R < 2\sqrt{8} + 1/4 < 5.91 < 7$, and the truncation tail satisfies $0 \le \sum_{j > h_R} a_{R+j} 2^{-j} < S(p) 2^{-h_R} \le 1$ (strict because $a_s = 0$ for $s > 2p$), so $T_{R-3} = 0 \iff 1 < U_R(h_R) < 7$ (valid even at $S(p) = 1, h_R = 0$, e.g. $p = 1, R = 4$ for $2 - \sqrt{2}$ where $W_4 = U_4(0) = 4 = D_4$).
  - Inside $[p, R - 3]$: if $T_m = 0$, then $T_s = 2T_{s-1} - r_s \le 2 T_{s-1}$ forces $T_{R-3} \le 0$; combined with $T_{R-3} \ge 0$, this forces $T_{R-3} = 0$ and $r_s = 0$ for all $m < s \le R - 3$, and conversely. Thus the exact zero set in $[p, R - 3] \cap [0, N]$ when $T_{R-3} = 0$ is $[\max(p, \sigma(R - 3)), \min(N, R - 3)]$, of exact cardinality $B_R(N) = [\min(N, R - 3) - \max(p, \sigma(R - 3)) + 1]_+$ (including clipped gaps where $p \le N < R - 3$).
  - Accounting for $[0, p_{\mathrm{first}} - 1]$ ($\le p_{\mathrm{first}}$ zeros) and at most $2$ remaining cuts ($\{R-2, R-1\}$ or $[p, R)$ of length $\le 2$) across each of the $S(N)$ consecutive gaps with $p \le N$ proves $0 \le J_0(N) - \sum \mathbf{1}_{1 < U_R(h_R) < 7} B_R(N) \le p_{\mathrm{first}} + 2 S(N)$ (Eq. (8)).
  - At $L \ge 8$ and $h = h_R + 6$, the two nonnegative errors are $< 10/256$ and $< 1/64$, giving $|U_R(h) - 8 T_{R-3} - \sqrt{\Delta}| < 1/16$ (Eq. (10)), excluding integer-valued scores at every carry level.
  - **Code check (`quadratic`):** Verified exact `prefix` formula, overflow-free packed convolution (`width = end.bit_length()` ensures $r_j \le \text{end} - 1 < 2^{\text{width}}$ for $0 \le j \le \text{end}$), and exact `fresh` pair count `sum(2 if i < R else 1 for i in range(1, k+1) if i in support and R+k-i in support)` — specifically verified even when $k \ge R$ (which occurs at $R = 4, k = 6$ for $2 - \sqrt{2}$), because any pair $(i, j)$ summing to $R + k$ with $j \ge R$ has $i \le k$, visiting pairs with $i < R \le j$ once with weight $2$ and pairs with $i, j \ge R$ once per ordered pair with weight $1$.

### 2(b). Quadratic-Identity Rejection of `BA-279` — **PASS**

- **Asymptotic rejection:** On an upper-half gap $p < R < V$ in `BA-279`'s snapped window $(K'_i, N_i]$ (`notes/phase60/w1-d-gcd-lit-neon.md`, §4.5), every old pair $(e_1, e_2)$ ($e_1, e_2 \le p$) either has an index $\le K'_i$ (giving $e_1 + e_2 \le K'_i + p < R - M_i$) or has both indices $> K'_i$ (making $e_1, e_2, R$ all multiples of $M_i$, so $e_1 + e_2 \equiv 0 \pmod{M_i}$). Thus $a_s = 0$ on $(R, R + M_i)$, bounding the post-$R$ tail by $\sum_{s \ge R + M_i} a_s 2^{R-s} \le 2 S(p) 2^{-M_i} \ll N_i^{1/2} 2^{-N_i^{1/4}/4} \to 0$ (and $U_R(h_R + 6) = W_R \in \mathbb{Z}$ once $h_R + 6 < M_i$), contradicting $\{D_R\} \in (1/8, 7/8)$ as $L = \min(R, V - R) \to \infty$.
- **Finite first-stage witness (`original_support`):** Uses the exact `BA-279` first-stage parameters $N_1 = 2^{20}$, $M_1 = 8$, $K_1 = 256$, $K'_1 = 264$, Machin outward-bracketed $\pi/8$ (16 alternating terms, ending on negative $j = 15$, certified at every $j$), yielding $(p, R, V) = (524776, 525680, 526592)$ with $V - R = 912 \ge 8$ and $\lfloor 256 \{(F_R - 1)^2 / 2^R\} \rfloor = 18 < 32$ (consistent with $a_{R+8} = 18$), contradicting Eq. (6) for every continuation of that prefix with next gap $\ge 8$.

### 2(c). Ruthless Audit of the Revised $\Theta(N^{3/4})$ Obstruction (§4, Eqs. (11)–(13)) — **PASS**

Every potential failure mode of this construction was explicitly stress-tested:

1. **Mechanism reconciling balanced mod-$M_i$ counts with empty tails $(R - M_i, R) \cap (E + E) = \varnothing$:**
   - Parameters: $b_j = \lfloor \pi j^2 / 8 \rfloor$ ($j \ge 2$), $M_1$ sufficiently large ($M_1 \ge 5$ suffices for all finite inequalities), $M_{i+1} = (i + 1)(4 M_i)^8$, $N_i = (4 M_i)^4$ (so $M_i = \lfloor N_i^{1/4}/4 \rfloor$ exactly), $K_i = \lfloor 3\sqrt{N_i}/4 \rfloor = 12 M_i^2$, $K'_i = K_i + 4 M_i$.
   - For $K'_i < b_j \le N_i$, $b_j$ moves left by at most $4 M_i - 1$ to the largest $e_j \le b_j$ satisfying
     $$e_j \equiv M_i + (j \bmod M_i) \pmod{4 M_i}. \tag{13}$$
   - **Why both properties coexist:** Reducing Eq. (13) modulo $M_i$ gives $e_j \equiv j \pmod{M_i}$, which cycles uniformly across all $M_i$ residue classes as $j$ runs through the moved block. Simultaneously, modulo $4 M_i$, every moved point lies in $[M_i, 2M_i - 1]$, so the sum of any two moved points lies in $[2M_i, 4M_i - 2] \pmod{4 M_i}$, completely avoiding $[0, 2M_i - 1] \cup \{4M_i - 1\} \pmod{4 M_i}$.
2. **Disjoint windows, zero collisions, $O(1)$ counting error, and global $\Theta(\sqrt{p})$ gaps:**
   - Windows $(K_i, N_i]$ are widely disjoint since $K_{i+1} = 12 M_{i+1}^2 \gg (4 M_i)^4 = N_i$.
   - At the lower boundary $b_j > K'_i > 12 M_i^2$, $b_j - b_{j-1} > \frac{2}{C_*}\sqrt{12 M_i^2} - \frac{\pi}{8} - 1 = \sqrt{6\pi}\,M_i - 1.393 > 4.341 M_i - 1.393 > 4 M_i$ (for $M_i \ge 5$). Thus $e_j > b_j - 4 M_i > b_{j-1} \ge e_{j-1}$ strictly, so $[e_j, b_j]$ are pairwise disjoint and at most one point crosses any cut $n \ge 1$.
   - Combining $S_b(n) \le S_E(n) \le S_b(n) + 1$ with $S_b(n) = \lceil C_* \sqrt{n+1} \rceil - 2$ gives $-2 < S_E(n) - C_* \sqrt{n} < 1$, hence $|S_E(n) - C_* \sqrt{n}| \le 2$ for every $n \ge 0$.
   - Gap change is $< 4 M_i$; at the lower boundary $p \ge 12 M_i^2 - O(M_i)$, so $4 M_i / \sqrt{p} \le 2/\sqrt{3} + o(1) \approx 1.1547 < 1.2533 \approx 2/C_*$, guaranteeing $R - p = \Theta(\sqrt{p})$ globally, and $4 M_i = N_i^{1/4} = O(p^{1/4})$ on $[N_i/2, N_i]$.
3. **Balanced residue classes modulo growing $M = M_i$ (Eq. (11)):**
   - Total points through $N_i$ are $S(N_i) = J_N - 1 = 16 C_* M^2 + O(1)$, so bin mean is $S(N_i)/M = 16 C_* M + O(1/M) \asymp M$.
   - The moved block $[J_0, J_N]$ has length $L = S(N_i) - (J_0 - 2)$, where $J_0 - 1 \le C_* \sqrt{K'_i + 1} = (2\sqrt{3} C_* + o(1))M \le C_1 M$ ($C_1 = 6$). Since $e_j \equiv j \pmod M$ on consecutive $j$'s, every bin receives $L/M + O(1) = S(N_i)/M - O(1)$ from the moved block.
   - Earlier modified stages ($b_j \le N_{i-1}$) contribute at most $O(\sqrt{N_{i-1}}) = O(M_{i-1}^2) = O(M_i^{1/4}) = o(M_i)$ total points.
   - **Critical stress-test (earlier untouched points $2 \le j \le C_1 M$):** There are $\sim 5.53 M$ such points—of the same order as a single bin's mean! Line 152's pigeonhole-difference argument closes this cleanly: if some bin $r$ had $|A| \ge \varepsilon M$ elements in $[2, C_1 M]$, at least $\frac{\varepsilon}{2} M - 1$ consecutive index gaps in $A$ would be $\le H = \lceil 2 C_1/\varepsilon \rceil$, so some fixed $h \in [1, H]$ would satisfy $b_{j+h} - b_j \equiv 0 \pmod M$ for $\gg_\varepsilon M$ values of $j \in [2, C_1 M]$. Since $0 < b_{j+h} - b_j = \frac{\pi}{8}(2hj + h^2) + (\theta_j - \theta_{j+h}) \le (\frac{\pi}{4} C_1 h) M + O_h(1)$ with $|\theta_j - \theta_{j+h}| < 1$, only $O_h(1)$ multiples $m M$ are in range, and for each fixed $m$, $j$ is trapped in an open interval of length $\frac{8}{\pi h} < 3$ ($\le 3$ integers), giving at most $O_h(1)$ solutions—contradiction uniformly in $r$. (Optimizing $H \asymp M^{1/3}$ even yields an explicit $O(M^{2/3})$ bound per bin and relative error $O(M^{-1/3}) = O(N_i^{-1/12})$.)
4. **Equidistribution modulo every fixed integer $m$ as $n \to \infty$ (line 154):**
   - For fixed $m \ge 1$, $i \mid M_i \mid M_{i+1}$ ensures $m \mid M_i$ for all $i \ge \max(2, m)$, so late moved blocks satisfy $e_j \equiv j \pmod m$.
   - On untouched baseline blocks, $b_j \equiv r \pmod m \iff \{(\pi/(8m)) j^2\} \in [r/m, (r+1)/m)$. For any $k \in \mathbb{Z} \setminus \{0\}$ and fixed shift count $H$, shifting an interval $[A+1, A+L]$ by $h \in \{1, \dots, H\}$ incurs $O(H/L)$ boundary error uniformly in $A$; Cauchy–Schwarz on the shifted average gives $1/H$ from the diagonal ($h = h'$) plus $H(H-1)$ geometric sums with ratio $\exp(2\pi i \cdot 2k(h - h') \pi / (8m)) \ne 1$ (by irrationality of $\pi$), each bounded by $2/(L|1 - z_{h,h'}|) = o_{k,H}(1)$ independently of $A$. Sending $L \to \infty$, then $H \to \infty$, and bracketing $\mathbf{1}_{[r/m, (r+1)/m)}$ by trigonometric polynomials establishes uniform equidistribution on all long untouched blocks.
   - By super-double-exponential lacunarity ($M_{i+1} \ge M_i^8$), there are $O(\log\log J') = o(J')$ block boundaries up to index $J'$; early moved blocks and short blocks of length $< L_0$ contribute $o(J')$ terms. Strict monotonicity of $e_j$ transfers index-prefix equidistribution to all position prefixes $e \le n$.
5. **Empty tails, Eq. (12) lower bound, sharpness, and failure of saturation / Eq. (9):**
   - Boundary-point subtlety checked: any $e \in E$ with $K'_i < e < R \le N_i$ automatically has $K'_i < b_j \le N_i$ (as unmoved points beyond $N_i$ exceed $N_i \ge R$), so it IS a moved point satisfying Eq. (13). Any pair $(e_1, e_2)$ with $e_1, e_2 < R$ and at least one index $\le K'_i$ satisfies $e_1 + e_2 \le p + K'_i$.
   - On the upper half $[N_i/2, N_i]$, $R - p \ge (\frac{\sqrt{\pi}}{2} - o(1))\sqrt{N_i} \approx 0.8862\sqrt{N_i}$, strictly exceeding $K'_i + 2M_i + 2 = 0.75\sqrt{N_i} + 6 M_i + 2$ (for $M_i \ge 5$). Writing $R \bmod 4M_i = M_i + t$ ($0 \le t < M_i$), every pair sum $e_1 + e_2 < R$ is $\le R - (M_i + t + 2)$: if both $> K'_i$, $e_1 + e_2 \bmod 4M_i \in [2M_i, 4M_i - 2]$ cannot hit $[R - (M_i + t + 1), R - 1]$ (residues $\{4M_i - 1\} \cup [0, M_i + t - 1]$); if one $\le K'_i$, $e_1 + e_2 \le p + K'_i < R - (2M_i + 2) < R - (M_i + t + 2)$.
   - Thus for EVERY fixed $g \ge 1$, $\sigma(R - g) \le \sigma(R - 1) \le R - (M_i + t + 2)$ (and $p < R - (M_i + t + 2)$), contributing $\ge M_i + t + 2$ per upper-half gap. Across $C_*(1 - 1/\sqrt{2})\sqrt{N_i} + O(1)$ consecutive $j$'s cycling through $t \in [0, M_i - 1]$, the mean of $M_i + t + 2$ is $\frac{3}{2} M_i + O(1)$, yielding
     $$\liminf_i \frac{\Phi_g(N_i)}{N_i^{3/4}} \ge \frac{3 C_*}{8}\left(1 - \frac{1}{\sqrt{2}}\right). \tag{12}$$
   - Upper bound $\Phi_g(N) = O_g(N^{3/4})$ (line 158), non-saturation $\Lambda(0, N_i) \ge (1 - o(1)) N_i$ (using $2 S(K'_i) S(N_i) = O(N_i^{3/4})$ on the $N_i/2$ residues in $[0, 2M_i - 1] \pmod{4M_i}$), and $U_R(h_R + 6) = 0$ on the $1 - o(1)$ fraction of upper-half gaps with $t + h_R + 6 < M_i$ (violating Eq. (9)) are all verified exact.
   - **Independent brute-force check at $N = 2^{24}$:** Confirmed $|S_E(n) - C_*\sqrt{n}| \le 2$ for every $1 \le n \le 2^{24}$, zero sumset elements in $(R - (M + t + 2), R)$ across 60 sampled upper gaps (first 30 and last 30), and actual attainment of the exact boundary $R - (M + t + 2) \in E + E$ on 10 of those 60 gaps.

---

## Checklist 3 · Independent Replay & AST Audit

### 3(a). Independent AST Audit — **PASS**

An independent `ast.walk` of `scripts/phase61_w1_d1_euler_quad_astra.py` (`12,514` bytes, pure LF) confirmed:
- **Approved imports only:** `ast`, `collections.Counter`, `fractions.Fraction`, `math.isqrt`, `pathlib.Path`.
- **Forbidden constructs:** `0` `ast.Div`, `0` `ast.Assert`, `0` `float`/`complex` constants, `0` `float`/`complex`/`eval`/`exec`/`compile`/`__import__` names, `0` `__float__`/`__complex__`/`__truediv__` attributes.
- **Exponentiation safety:** All 13 `ast.Pow` expressions (`mass ** 5`, `N ** 3`, `3 ** (2*terms+1)`, `x ** 3`, `cols[index+1][1] ** 16`, `(-1) ** j`, `3 ** (2*j+1)`, `q ** (2*j+1)`, `q ** (2*n+1)`, `(centered-unit) ** 2`, `(centered+unit) ** 2`, `(F-1) ** 2`, `(16*unit) ** 2`) apply strictly nonnegative integer exponents to `int` or `Fraction`, preventing any implicit float coercion.

### 3(b). Dual-Mode Replay & SHA-256 Parity — **PASS**

| Environment | Command | Exit | Stderr | Stdout bytes | Stdout SHA-256 |
| :--- | :--- | ---: | ---: | ---: | :--- |
| Windows CPython 3.13.13 | `python -I -B scripts/phase61_w1_d1_euler_quad_astra.py` | `0` | `0 B` | `1,194` (CRLF) / `1,181` (LF) | `2fc33872d844a8c8a839e8700a65495f48924fad84b938bf7f7a70a3f5f83b43` (LF) |
| Windows CPython 3.13.13 | `python -I -B -O scripts/phase61_w1_d1_euler_quad_astra.py` | `0` | `0 B` | `1,194` (CRLF) / `1,181` (LF) | Byte-identical to `-I -B` (`53d3ce37393ced64dca0e1eed9f80c9e1719978699cf95baf7fef1620c5e0447` raw CRLF) |
| Hail Linux CPython 3.14.4 (`memfd_create`) | `python3 -I -B <memfd>` | `0` | `0 B` | `1,181` (LF) | `2fc33872d844a8c8a839e8700a65495f48924fad84b938bf7f7a70a3f5f83b43` |
| Hail Linux CPython 3.14.4 (`memfd_create`) | `python3 -I -B -O <memfd>` | `0` | `0 B` | `1,181` (LF) | `2fc33872d844a8c8a839e8700a65495f48924fad84b938bf7f7a70a3f5f83b43` |

- **Source SHA-256:** `7cf07859eefb4ff3b1aabbb4c71ccffa82450bd24137484f50b6dd4e4fc467a7` — exact parity with line 181 of `w1-d1-euler-quad-astra.md`.
- **Stdout SHA-256:** `2fc33872d844a8c8a839e8700a65495f48924fad84b938bf7f7a70a3f5f83b43` — exact parity with line 181 of `w1-d1-euler-quad-astra.md`.
- Every numerical figure quoted in lines 74 and 169–181 of the note (`8`, `1,181`, `109`, `2`, `10,863`, `32,768`, `128`, `3,000`, `1`, `3,001`, `{1,4,6,9,10}`, `{5,12,21}`, `493`, `523`, `524776`, `525680`, `526592`, `18`, `404..413`, `813..822`, `1630..1639`, `48,783`, `379,079`, `2,986,789`, `19,613`, `30,630`) matches stdout verbatim, and all internal markdown links and heading anchors resolve cleanly.

---

## Checklist 4 · Evidence-Label Discipline — **PASS**

- **Open targets strictly preserved:** Line 3 opens with `**Open.**` for both a positive lower share of ordinary departures ($\theta < 1$) for literal $e$ and $J_0(N) = o(N^{3/5})$ at Candidate P endpoint cuts for $2 - \sqrt{2}$ and $2 - \varphi$; line 57 reaffirms *"No unconditional gain for $e$ follows"*; line 160 reaffirms *"The joint implication using all-scale saturation and the genuine quadratic identities remains open. Neither abstract construction supplies any value of $J_0$ for a quadratic root."*
- **Strict separation of evidence classes:** `Paper proof`, `Conditional`, `Finite certificate`, and `Open` are cleanly distinguished throughout; line 179 explicitly scopes the three one-stage fixtures of Eq. (13) as finite witnesses while attributing the infinite statements to the paper proofs; line 181 states *"Cross-model review is not independent human peer review. The finite counts provide no benchmark promotion."*
- **No benchmark promotion:** Neither the 50-constant roster nor `docs/registry` was mutated.

---

## Classified Findings

### Critical
*None.*

### Major
*None.*

### Minor

1. **Minor 1 (`scripts/phase61_w1_d1_euler_quad_astra.py`, lines 145 and 149 — `sampling_control` horizon/tube boundary checks):**
   Line 149 checks `p.bit_length() <= 68100`, which verifies $p \le 2^{68100} - 1 = N - 1$ rather than strict interiority $p_0 < p < N - 1$ (though independently verified `p.bit_length()` lies in `[64656, 67657]`, vastly inside $(p_0, N - 1)$ with $p_0 = 2,228,153,702$). Likewise, line 145 traps every label in $(17 \cdot 2^d / 16, 73 \cdot 2^d / 64)$ while leaving the elementary tube-separation check $1/(2d) < 1/16$ (trivially satisfied since $d \ge 64,639$) outside the code. Optional hardening: check `start < p < (1 << 68100) - 1` and `d > 8`.
2. **Minor 2 (`scripts/phase61_w1_d1_euler_quad_astra.py`, line 125 — stdout `"edges"` count $J$ vs. prose $J - 1$ eligible edges):**
   In `literal_euler()`, `jumps` counts all $J = 10,863$ departures (and all $10,863$ jump steps including the terminal step $p_{10862} \to p_{10863} = 32,768$), whereas §1 line 49 defines $J - 1 = 10,862$ eligible edges (excluding the terminal step because $p_J$ is not a departure). Line 176 of the note accurately writes *"All **10,863** departures ... were certified ordinary"*, while stdout prints `"edges ordinary 10863 10863"`. Also note that because every single departure at $N = 32,768$ is already individually certified ordinary (`amin > 0`), the three-way intersection Eq. (4) is trivially empty at its first factor and is not separately evaluated as a three-interval intersection (line 176 honestly states *"tests signed transport on every edge"*).

### Nit

1. **Nit 1 (`notes/phase61/w1-d1-euler-quad-astra.md`, line 152 — explicit $L/M = S(N)/M - O(1)$ link):**
   Line 152 notes that the moved block gives each bin the block mean to within $1$ and that earlier baseline indices run through $j \le C_1 M$. Explicitly stating that the moved-block mean $L/M$ equals $S(N)/M - O(1)$ (absorbing the $O(1) = o(M)$ shift into the relative error) would make the passage to Eq. (11) completely self-contained.
2. **Nit 2 (`notes/phase61/w1-d1-euler-quad-astra.md`, line 154 — `"squared average"` wording):**
   In the van der Corput differencing paragraph, *"Cauchy–Schwarz bounds the squared average by $1/H + o_{k,H}(1)$"* refers to the squared *shifted* average (after paying the $O(H/L)$ shift cost), with the fixed modulus $m$ implicit in the $o_{k,H}(1)$ subscript. Completely standard and clear, just slightly compressed.
3. **Nit 3 (`notes/phase61/w1-d1-euler-quad-astra.md`, line 156 — $O(M^2/\sqrt{N})$ error simplification):**
   At $N = (4M)^4$, the mean-$t$ remainder $O(M^2/\sqrt{N})$ is simply $O(1)$ (which is $o(M)$); noting $= O(1)$ makes immediate why it drops out of $\frac{3}{2}M + O(1)$.
4. **Nit 4 (`notes/phase61/w1-d1-euler-quad-astra.md`, line 178 & `scripts/phase61_w1_d1_euler_quad_astra.py`, line 15 — clipped-gap coverage & embedded AST import allowlist):**
   At $N = 9$, the terminal gap $(9, 10)$ has length $1$ for both roots (so it separates zeros $9$ and $10$ for $2 - \sqrt{2}$ without clipping an interior point of a gap), whereas clipped gaps of length $\ge 3$ occur at $N = 512$ (`(511, 514)` for $2 - \sqrt{2}$; `(512, 517)` for $2 - \varphi$) and $N = 4096$ (`(4094, 4097)` for $2 - \varphi$), all with rejected gates $T_{R-3} > 0$; exercising a clipped *passing* deep gate (e.g. $N = 4$ for $2 - \varphi$ on `(3, 8)` where $T_5 = 0, B_8(4) = 0$) is optional. Separately, `audit()` does not itself enforce an import allowlist or inspect `ast.Pow` exponents (both independently verified clean above).

---

## Final Verdict

**`Accept`.** Zero mathematical errors, zero proof gaps, exact dual-mode cross-platform replay and SHA-256 parity, and exemplary evidence-label discipline. Ready for Wave II handoff without blocking revisions.

*Cross-provider AI review is not independent human peer review.*
