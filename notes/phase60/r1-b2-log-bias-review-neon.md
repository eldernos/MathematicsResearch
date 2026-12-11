# Phase 60 Track B2 · Cross-Provider Skeptical Audit (`R1-B2-LogBias-Neon`)

- **Audited files (read-only):**
  1. [w1-b2-log-bias-sol.md](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md) (`202`+ lines, 213 lines total)
  2. [phase60_w1_b2_log_sol.py](C:/Users/chaos/MathematicsResearch/scripts/phase60_w1_b2_log_sol.py) (499 lines, 20,501 bytes)
- **Auditor:** `R1-B2-LogBias-Neon`
- **Verdict:** **`Accept with minor fixes`** (0 Critical, 0 Major, 1 Minor, 4 Nits)
- **Peer-review caveat:** Cross-provider AI review is **not** independent human peer review. Finite certificates establish finite numerical facts only and change no benchmark status.

---

## 1. Executive Summary

Both the mathematical note and the standalone exact verifier withstand skeptical, line-by-line re-derivation and independent replay:

- Every main inequality in §§1–3—the finite and asymptotic raw-residue discrepancy ceilings (1)–(2) for both multipliers $b \in \{1, 3\}$, the dual-representation numerator enclosure (3), the exact Fourier inversion (4) and sharp character bounds, the single-prefix rounded-word formula (5) with at most one ambiguous row and explicit $\lceil M/(h+1) \rceil$ half-boundary replacement budget, the sharp conditional-entropy Fano bound (6) and its inverse $p_*(\eta)$ with elementary lower bound, the conditional collision Parseval identity (7), and the local discrepancy transfer (8) for both surplus and deficit—re-derives cleanly with exact signs, rounding conventions, boundary endpoints, and constants.
- All three same-core controls (`BA-268`, $4S + 1/3$, and the explicit Cantor control $4S + Y$) have independently verified limiting joint laws, conditional entropies ($\log_2 3$, $\log_2 3 - 2/3$, and $1$ bit), collision probabilities ($1/3$, $5/9$, and $1/2$), and raw-residue distributions—including exact independent re-solution of the Cantor 1/24-grid CDF system giving $(1/16, 1/4, 7/16, 1/4)$ for $b = 1$ and $(13/48, 1/4, 11/48, 1/4)$ for $b = 3$.
- Observable hygiene is clean throughout: raw rounded-head residues $P_n^{(b)} = [b Y_{2n}^0] \bmod 4$, restored Taylor heads $U_n^{(b)} = [b H_{2n}] \bmod 4$, short-hit comparisons $d(Y_i^0) - L_n$, and genuine remainder-label pairs $(C_n, L_n) = (d(4^n R), d(3 \cdot 4^n S))$ are kept strictly separate.
- Local replay of `phase60_w1_b2_log_sol.py` in both `-I -B` and `-I -B -O` modes exited `0` with empty stderr, byte-identical 9,263-byte ASCII/LF stdout, and exact SHA-256 matches to the note. An independent AST scan confirmed zero `float`/`complex` literals or references, zero `ast.Div`, and zero `assert`; an independent 500-digit `Decimal` replay for $q \in \{9, 27, 81\}$ confirmed every literal observable, match count, collision fraction, and entropy bracket.

The single **Minor** finding (`M1`) is a localized modulus-phrasing slip in the `BA-268` raw-residue proof ([w1-b2-log-bias-sol.md:153](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L153)): it states the phase is $-bG_i + O(1/q)$ **modulo one** at the terminal row, whereas determining the mod-4 residue $[bY_i'] \bmod 4$ at the internal terminal row $i = 2n+2$ requires the congruence **modulo 4**, $bY_i' \equiv -bG_i + O(1/q) \pmod 4$ (equivalently $-bG_{2n} + O(1/q) \pmod 1$ at the first start $2n$). The theorem statement itself is completely true and the fix is one sentence.

---

## 2. Independent Mathematical Re-derivation

### 2.1 Section 1 — Objects, clock stability, and discrepancy ceilings (1)–(2)
([w1-b2-log-bias-sol.md:7-48](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L7-L48))

- **Packet geometry and tails (lines 9–16):** For $q = 3^a \ge 9$, $B_q = \{n : q < 2n < 3q\}$ spans $n \in [(q+1)/2, (3q-1)/2]$ with $|B_q| = q$, $M = q - 1$, $N = (3q+1)/2$, giving $M/N \to 2/3$. On $W_q$ ($2n \le w = 2\lfloor 5q/8 \rfloor$), $M = \lfloor 5q/8 \rfloor - (q+1)/2$ and $N = 1 + \lfloor 5q/8 \rfloor$, giving $M/N \to (1/8)/(5/8) = 1/5$. Since $q < i < 3q$, the core indices up to $i$ are precisely $\{3^j : 3 \le 3^j \le q\}$, so $Y_i^0 = H_i - G_i$, $t_i = \sum_{k > i} 2^{i-k}/k$, and $\tau_i = t_i - 2^i(S - s_q)$ satisfy $0 < \tau_i < t_i < \frac{1}{i+1} \sum_{m \ge 1} 2^{-m} = \frac{1}{i+1}$. **Verified.**
- **Label invariance on $B_q$ (line 22):** Write $12 G_i = \sum_{j=1}^{a-1} 4 \cdot 2^{i-3^j}/3^{j-1} + 4 \cdot 2^{i-q}/(q/3)$. Because $q \ge 9$ and $3 \nmid 4 \cdot 2^{i-q}$, $12 G_i$ is a non-integer with denominator $q/3$, so $\lceil 12 G_i \rceil - 12 G_i \ge 3/q$. For $i \le 3q - 1$, the next core term contributes $12 \cdot 2^{i-3q}/(3q) = 4 \cdot 2^{i-3q}/q \le 2/q$, and the tail from $9q \ge 3q+2$ is bounded by $12 \sum_{k \ge 3q+2} 2^{i-k}/k < \frac{12}{3q+2}\sum_{m \ge 3} 2^{-m} = \frac{3}{3q+2}$. Since $\frac{2}{q} + \frac{3}{3q+2} < \frac{3}{q}$, $\lfloor 12 \cdot 2^i S \rfloor = \lfloor 12 G_i \rfloor$, so $L_n = d(3 \cdot 4^n S) = d(3 G_{2n})$ on all of $B_q$. **Verified.**
- **Clock structure (line 24):** $m_n = q G_{2n} \in \mathbb{Z}$ satisfies $m_n \equiv 2^{2n-q} \equiv 2 \pmod 3$ (odd exponent $2n - q$) and $m_{n+1} = 4 m_n$. Since $\operatorname{ord}_q(4) = q/3$ and $\operatorname{ord}_{q/3}(4) = q/9$, on $B_q$ the clock $\{b G_{2n}\}$ covers a single equally spaced coset of size $q/3$ (multiplicity 3) for $b = 1$, or size $q/9$ (multiplicity 9) for $b = 3$. Preimages of a circular arc under $x \mapsto 3x \bmod 1$ decompose into at most 3 arcs, so $E_3 \le 3 E_1 = O(\sqrt{q}\log^2(2q))$. Omitting the final row shifts the count error on an arc $I$ of length $\ell$ by $\ell - \mathbf{1}_{\text{last} \in I} \in [-1, 1]$, costing at most $1$. **Verified.**
- **Exact derivation of (1) and (2) (lines 26–47):**
  - Complementing arcs swaps negative and positive discrepancy: if an arc $I$ of length $\ell$ misses $Nv$ of the first $N$ points, $1 - (\ell + v) = \#(I)/N - \ell = -(\#(I^c)/N - |I^c|)$, so $\inf_I (\ell + v) = 1 - D_N(X; 4)$.
  - On an internal pair $(n, n+1)$, $G_{2n+2} = 4 G_{2n}$, so $b Y_{2n+2}^0 = 4 b \lfloor 4^n X \rfloor + 4(b x_n - b G_{2n} - b t_{2n+2}/4)$, giving $P_{n+1}^{(b)} = [4(b x_n - b G_{2n} - b t_{2n+2}/4)] \bmod 4$.
  - With $0 < t_{2n+2}/4 < \frac{1}{4(2n+3)} \le \frac{1}{4(q+4)} < \frac{1}{4(q+2)}$, a good pair with lift $\tilde{x}_n \in [u, u+\ell]$ has $z = b\tilde{x}_n - b t_{2n+2}/4 \in (z_{\min}, z_{\max})$ where $z_{\min} = bu - \frac{b}{4(q+2)}$, $z_{\max} = b(u+\ell)$, width $W = b\ell + \frac{b}{4(q+2)}$.
  - Under half-up rounding $[y] = \lfloor y + 1/2 \rfloor$, $[4(z-g)] \equiv a \pmod 4 \iff \exists m \in \mathbb{Z},\; m + \frac{a-1/2}{4} \le z - g < m + \frac{a+1/2}{4} \iff g \in \bigl(z - \frac{a+1/2}{4}, z - \frac{a-1/2}{4}\bigr] \pmod 1$. Taking the union over $z \in (z_{\min}, z_{\max})$ gives an arc of length $\min(1, 1/4 + W)$; taking the intersection gives length $\max(0, 1/4 - W)$.
  - Hence $M(1/4 - W) - E_b - Nv \le F_a \le M(1/4 + W) + E_b + Nv$, yielding
    $$|F_a - M/4| \le bM\ell + Nv + E_b + \frac{bM}{4(q+2)} \le \max(bM, N)(\ell + v) + E_b + \frac{bM}{4(q+2)}.$$
    Taking the infimum over arcs gives (1). The same argument holds for any cyclic interval of $s \in \{1, 2, 3\}$ consecutive residues with $sM/4$ in place of $M/4$.
  - Dividing by $M$ along a subsequence with $M/N \to \rho > 0$ (where $E_b/M = O(\log^2(2q)/(\rho\sqrt{q})) \to 0$) yields $D^-(X; 4) \le 1 - \frac{\delta}{\max(b, 1/\rho)} = 1 - \min(1/b, \rho)\delta$, i.e., (2):
    - On $W_q$ ($\rho = 1/5$): $\min(1, 1/5) = \min(1/3, 1/5) = 1/5 \implies D^-(\ln 2; 4) \le 1 - \delta/5$ for **both** $b = 1$ and $b = 3$.
    - On $B_q$ ($\rho = 2/3$): $\min(1, 2/3) = 2/3$ for $b = 1$ and $\min(1/3, 2/3) = 1/3$ for $b = 3$, giving gaps $2\delta/3$ and $\delta/3$.
    - For $M \ge \kappa q$: $N \le (3q+1)/2 \implies \liminf M/N \ge 2\kappa/3 \implies$ gap $\ge \min(1/b, 2\kappa/3)\delta$. **Verified.**

### 2.2 Section 2 — Numerator enclosure (3), Fourier test (4), and single terminal prefix (5)
([w1-b2-log-bias-sol.md:49-91](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L49-L91))

- **Enclosure (3) and companion log identity (lines 51–66):** Since $Y_i^0 = 2^i X - G_i - T_{i,t} - \sum_{k > t} 2^{i-k}/k$ with $0 < \sum_{k > t} 2^{i-k}/k < 2^{i-t}/(t+1)$, (3) holds strictly. Multiplying by $E_i \mid E^*$ with $t = e + \lceil \log_2 E^* \rceil + 5$ and $f^+ - f^- < 2^{-t}$ bounds the width by $E^* 2^{e-t}(1 + \frac{1}{t+1}) \le 2^{-5}(1 + \frac{1}{t+1}) < 1/16 < 1/2$, so shifting by $+1/2$ uniquely pins the integer $J_i = E_i Y_i^0$.
  - For $2\operatorname{atanh}(1/3)$ truncated at $m = \lfloor (t+3)/3 \rfloor$ terms: $3m \ge t + 1$, so the geometric tail $\frac{3}{4(2m+1)9^m} < \frac{3}{4(2m+1)8^m} \le \frac{3}{8(2m+1)} 2^{-t} < 2^{-t}$.
  - Companion identity: $\frac{9}{8} \cdot (\frac{27}{25})^2 \cdot (\frac{10}{9})^4 = \frac{2^4 \cdot 3^8 \cdot 5^4}{2^3 \cdot 3^8 \cdot 5^4} = 2$, and $\ln(9/8) = 2\operatorname{atanh}(1/17)$, $2\ln(27/25) = 4\operatorname{atanh}(1/26)$, $4\ln(10/9) = 8\operatorname{atanh}(1/19)$, with strict geometric tail bound $\frac{2k d^2}{(2m+1) d^{2m+1}(d^2 - 1)}$.
  - Clearance: $bJ_i/E_i - (2m+1)/2 = (2bJ_i - (2m+1)E_i)/(2E_i)$, so any non-tie has clearance $\ge 1/(2E_i)$. Reducing $2bJ_i + E_i \bmod 8E_i$ and taking $\lfloor \cdot / (2E_i) \rfloor$ computes $\lfloor bJ_i/E_i + 1/2 \rfloor \bmod 4$. **Verified.**
- **Fourier inversion (4) (lines 68–75):** With $\zeta = i$, $A_1 = (F_0 - F_2) + i(F_1 - F_3)$, $A_2 = F_0 - F_1 + F_2 - F_3$, DFT inversion gives $4F_a - M = 2\Re(\zeta^{-a} A_1) + (-1)^a A_2$. Using $\max(|u+v|, |u-v|) = |u| + |v|$ on $\{0, 2\}$ and $\{1, 3\}$ yields the exact identity $\max_a |4F_a - M| = 2\max(|\Re A_1|, |\Im A_1|) + |A_2|$. Thus $|A_1|/M \ge \sigma \implies \max_a |F_a/M - 1/4| \ge \frac{2(|A_1|/\sqrt{2})}{4M} \ge \frac{\sigma}{2\sqrt{2}}$, and $|A_2|/M \ge \sigma \implies \max_a |F_a/M - 1/4| \ge \frac{\sigma}{4}$. **Verified.**
- **Half-boundary replacement bound and single-ambiguity prefix (5) (lines 77–90):**
  - Since $b 2^i R - b Y_i^0 = b \tau_i \in (0, b/(q+2))$ and $b/(q+2) \le 3/11 < 1/2$, $Q_i^{(b)} = [b 2^i R]$ can differ from $[b Y_i^0]$ only by $+1$, precisely when $\{b 2^i R\} = 1/2 + \varepsilon$ with $0 \le \varepsilon < b/(q+2)$.
  - At offset $j \ge 1$, $\{b 2^{i+2j} R\} = \{4^j(m + 1/2 + \varepsilon)\} = \{4^j \varepsilon\}$. If $4^{h+1} b \le q + 2$, then for $1 \le j \le h$, $4^j \varepsilon < \frac{4^h b}{q+2} \le \frac{1}{4}$, strictly excluding another jump (which requires fractional part $\ge 1/2$). Consecutive replacements are separated by $> h$, so any $M$ consecutive rows contain at most $\lceil M/(h+1) \rceil$ replacements. Since $h = \Theta(\log q)$, this error is sublinear, so $P_{n+1}^{(b)}$ has the same asymptotic frequency on proportional windows as $[4 b 4^n R] \bmod 4 = \lfloor 4(b 4^n R + 1/8) \rfloor \bmod 4 = d(b 4^n R + 1/8)$ on first starts $n$.
  - With $e = 3q - 1$ and $0 < S - s_q < 2^{1-3q}/(3q)$, scaling by $b 2^{e+1} = b 2^{3q}$ gives core-tail width $< \frac{2b}{3q} \le \frac{2}{9} < 1$, so an open enclosure of width $< 1$ yields either 1 integer $A$ or 2 adjacent integers $A, A+1$.
  - For $A = \lfloor b 2^{e+1} R \rfloor$, $\frac{A + 2^{e-i}}{2^{e+1-i}} \le b 2^i R + \frac{1}{2} < \frac{A + 1 + 2^{e-i}}{2^{e+1-i}}$ has no integer in its interior, proving (5): $Q_i^{(b)} = \lfloor (A + 2^{e-i}) / 2^{e+1-i} \rfloor$.
  - Adjacent candidates $A$ and $A+1$ disagree at row $i$ iff $A + 1 + 2^{e-i} \equiv 0 \pmod{2^{e+1-i}} \iff A + 1 \equiv 2^{e-i} \pmod{2^{e+1-i}}$, which for $A + 1 \ne 0$ uniquely fixes $e - i = v_2(A+1)$ (and has no solution when $A + 1 = 0$). Hence at most one row anywhere on $B_q$ is ambiguous, and its index is explicit.
  - Triangle inequality on the candidate word gives the conditional threshold $\delta M + 1 + \lceil M/(h+1) \rceil$ (and $4\times$ this threshold for $4F_a - M$ in (4)). **Verified.**

### 2.3 Section 3 — Conditional entropy (6), inverse $p_*(\eta)$, collision criterion (7), and discrepancy transfer (8)
([w1-b2-log-bias-sol.md:92-135](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L92-L135))

- **Binary-entropy Fano bound (6) and equality conditions (lines 94–102):** With $I = \mathbf{1}_{C=L}$, $H(C \mid L) = H(I \mid L) + H(C \mid I, L) \le H(I) + (1-p)\log_2 3 = h_2(p) + (1-p)\log_2 3 = f(p)$. Equality holds iff $H(I \mid L) = H(I)$ (match flag independent of $L$) and $H(C \mid I=0, L=l) = \log_2 3$ for every positive-mass miss column (conditional distribution uniform $(1/3, 1/3, 1/3)$ on complementary cells), including $p \in \{0, 1\}$ with empty conditions dropped. Every rational $p = a/b$ is attained by a single column with cell counts $(3a, b-a, b-a, b-a)$. **Verified.**
- **Inverse $p_*(\eta)$ and elementary lower bound (lines 104–110):** $f'(p) = \log_2((1-p)/(3p))$, strictly positive on $(0, 1/4)$, zero at $p = 1/4$ where $f(1/4) = 2 = \log_2 3 + \log_2(4/3)$, and strictly negative on $(1/4, 1)$. Thus for $0 < \eta \le \log_2(4/3)$, $f(p) \ge \log_2 3 + \eta$ excludes all $p < p_*(\eta)$ (and also $p > p^*(\eta)$ on the decreasing branch; see `N2`), forcing $p \ge p_*(\eta)$, sharp by equality in (6). For the elementary lower bound: using $-(1-p)\ln(1-p) \le p$ (equivalent to $\ln(1/x) \le 1/x - 1$) and $e < 3$,
  $$f(p) - \log_2 3 \le p\log_2\frac{e}{3p} < p\log_2\frac{1}{p}\quad (p > 0).$$
  Since $\eta \le \log_2(4/3) < 1/2$, $u = \log_2(2/\eta) > 2$, so $p_0 = \eta/(2u) < 1/8 < 1/4$ lies on the increasing branch and satisfies $p_0 \log_2(1/p_0) = \frac{\eta(u + \log_2 u)}{2u} < \eta$ (as $\log_2 u < u$). Hence $p_*(\eta) > \frac{\eta}{2\log_2(2/\eta)}$. **Verified.**
- **Conditional collision probability (7) (lines 112–121):** Parseval on $\mathbb{Z}/4\mathbb{Z}$ gives $\sum_c P(c \mid l)^2 = \frac{1 + 2|m_1(l)|^2 + |m_2(l)|^2}{4}$; averaging over $w_l$ gives (7). Jensen on convex $-\log_2$ gives $H(C \mid L) \ge -\log_2 K$. For $K \le 5/16$, $H(C \mid L) \ge \log_2(16/5) = \log_2 3 + \log_2(16/15)$. For $U_{\mathrm{off}}$, $K = 1/3$ and $p = 0$, proving sharpness of the $K < 1/3$ barrier. **Verified.**
- **Local discrepancy transfer (8) and deficit detection (lines 123–132):**
  - If $1 - D_N < 1/4$, choose an arc lift $[u, u+\ell]$ missing $Nv$ of the first $N$ points with $\ell + v < 1/4$. At most $2Nv < N/2$ adjacent pairs $(x_n, x_{n+1})$ are spoiled, so for $N \ge 3$ some pair $(x_n, x_{n+1})$ has lifts $x, y \in [u, u+\ell]$ with $4x - y = k \in \mathbb{Z}$. Then $c = k/3$ is a fixed point of $t \mapsto 4t \pmod 1$ satisfying $u - \ell/3 \le c \le u + 4\ell/3$, so $H = \operatorname{hull}([u, u+\ell] \cup \{c\})$ has length $\le 4\ell/3$.
  - Writing $t' = \{4^n S - c\}$ leaves $3t' \equiv 3 \cdot 4^n S \pmod 1$ unchanged; on the 12 intervals $(j/12, (j+1)/12)$, $(d(-t'), d(3t')) = (3 - \lfloor j/3 \rfloor, j \bmod 4)$ visits each of the 12 off-diagonal cells exactly once, so $P_J(C^0, L) \to U_{\mathrm{off}}$.
  - For good $n$, $C_n \ne C_n^0$ forces $H - 4^n S$ to contain a quarter integer $m/4$, placing $\{4^n S\}$ in one of four intervals of length $\le 4\ell/3$ each. With the uniform $O(1/q)$ core-tail bound on $B_q$ ($2^{2n}(S - s_q) < 1/(3q)$) and clock error $4 E_1/|J| = o(1)$, the coupling disagreement rate satisfies $r \le (16/3)\ell + vN/|J| + o(1) \le \max(16/3, N/|J|)(\ell + v) + o(1)$, uniformly in the arc.
  - Because $s/\max(16/3, 1/\rho) \le 3/16 < 1/4$, prefixes with $1 - D_N \ge 1/4$ already satisfy (8). Testing the diagonal gives $s \ge p$, and on both $W_q$ ($1/\rho = 5 < 16/3$) and $B_q$ ($1/\rho = 3/2 < 16/3$), $\max(16/3, 1/\rho) = 16/3$, yielding gap $3 p_*(\eta)/16$.
  - For entropy deviations of either sign: chain rule plus (6) applied to $(C, C^0)$ gives $|H(C \mid L) - H(C^0 \mid L)| \le \max(H(C \mid C^0), H(C^0 \mid C)) \le h_2(r) + r\log_2 3 = g(r) = f(1 - r)$. Since $g$ increases strictly on $[0, 3/4]$ from $0$ to $2$ and exceeds $\log_2 3$ on $(3/4, 1]$, $g(r) \ge \eta$ implies $r \ge g^{-1}(\eta)$ on the $[0, 3/4]$ branch, giving gap $g^{-1}(\eta)/\max(16/3, 1/\rho)$ (at most $(3/4)/(16/3) = 9/64 < 1/4$, so the $1 - D_N \ge 1/4$ fallback still holds). **Verified.**

### 2.4 Section 4 — Same-core controls
([w1-b2-log-bias-sol.md:136-183](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L136-L183))

1. **`BA-268` (lines 142–154):**
   - $i_0 = q + 1$, $r = \lceil i_0/3 \rceil = q/3 + 1 < i_0$, $g = \operatorname{lcm}(1, \dots, r)$ stripped of $\{2, 3, 5, 7\}$, $v = 9 \prod_{i_0 < p < 3q} p$. Clearly $\gcd(v, g) = 1$ (primes dividing $g$ are $\le r < i_0$ and $\ne 3$).
   - **Binomial-lcm bound:** By Kummer's theorem, for every prime $p$, $v_p(\binom{r}{k}) \le \lfloor \log_p r \rfloor = v_p(\operatorname{lcm}(1,\dots,r))$, so $\binom{r}{k} \mid \operatorname{lcm}(1, \dots, r)$ for all $0 \le k \le r$ (also checked exhaustively for $1 \le r \le 60$). Summing $2^r = \sum_{k=0}^r \binom{r}{k} \le (r+1)\operatorname{lcm}(1,\dots,r)$ and dividing by at most $r^4$ for the four maximal prime powers of $2, 3, 5, 7$ gives $g \ge 2^r / ((r+1)r^4)$. On $W_q$, $w - i_0 \le q/4 - 1$ while $r > q/3$, so $\|2^i X'\| \le 2^{i-i_0}/(2g) = O(r^5 2^{-q/12}) = o(1/q)$.
   - **Lattice preservation:** Every prime power dividing $g$ is $\le r < i_0$ and coprime to 3, so $g \mid E_i$, making $E_i 2^i \Delta = 2^{i-i_0}(E_i/g)z \in \mathbb{Z}$ divisible by $v$ throughout $B_q$, while $Y'_{i+2} - 4 Y'_i = Y^0_{i+2} - 4 Y^0_i$.
   - **Early-window genuine table:** On $W_q$, $2^i(S - s_q) < 2^{1 + 5q/4 - 3q}/(3q) = o(1/q)$, so $2^i R' = -G_i + \mathbb{Z} + o(1/q)$. Since $4 G_i$ has denominator $q$ and is non-integral, $G_i$ clears quarter boundaries by $\ge 1/(4q)$, forcing $(C_n, L_n) = (d(-\{G_{2n}\}), d(3\{G_{2n}\}))$ for all sufficiently large $q$—hence eventually zero matches, limiting law $U_{\mathrm{off}}$, and $H(C \mid L) \to \log_2 3$.
   - **Early-window raw residues:** Uniform for both $b \in \{1, 3\}$ because $b Y'_{2n+2} = 4b(2^{2n} X') - 4b G_{2n} - b t_{2n+2} \equiv -b G_{2n+2} + O(1/q) \pmod 4$, and at most $O(1)$ clock points on $W_q$ lie within $O(1/q)$ of a half-integer. *(See Finding `M1` regarding the "modulo one" phrasing on line 153.)* **Theorem verified.**
2. **Fixed translate $4S + 1/3$ (lines 155–166):**
   - $R' = 3S + 1/3$; $4^n X' \equiv 4^{n+1} S + 1/3 \pmod 1$ is base-4 normal by Stoneham's theorem. With $t_n = \{3 \cdot 4^n S\}$, $C_n = d(t_n + 1/3)$ and $L_n = d(t_n)$. On $[l/4, (l+1)/4)$, $t + 1/3$ lands in $[(l+1)/4, (l+2)/4)$ on measure $2/12$ and in $[(l+2)/4, (l+3)/4)$ on measure $1/12$, giving $\Pr(C=c, L=l) \to (2\mathbf{1}_{c \equiv l+1} + \mathbf{1}_{c \equiv l+2})/12$, $p = 0$ everywhere, uniform marginals, $H(C \mid L) \to h_2(1/3) = \log_2 3 - 2/3$, and $K \to (4+1)/9 = 5/9$. For both $b \in \{1, 3\}$, $\{b(t_n + 1/3)\}$ is equidistributed mod 1 (with $b = 3$ giving $\{9 G_{2n}\} + O(1/q)$, discrepancy $\le 3 E_3$), so raw limiting vectors are uniform $(1/4, 1/4, 1/4, 1/4)$. **Verified.**
3. **Explicit Cantor control $4S + Y$ (lines 167–181):**
   - For any $Y \in \{1, 2\}_4^\mathbb{N}$, $\{4^n Y\} \in [1/3, 2/3]$, so $4(t + \{4^n Y\}) \in [l + 4/3, l + 11/3) \subset (l+1, l+4)$, giving $C_n \ne L_n$ everywhere (including endpoints).
   - For the explicit digit map $f(0)=f(1)=1$, $f(2)=f(3)=2$ on $T = \{3S\}$, $V = t + Y(t) \stackrel{d}{=} (a + V')/4$ with $a \sim \operatorname{Unif}\{1, 2, 4, 5\}$ independent of $V'$. Support is contained in $[1/3, 5/3]$, with first-digit intervals $I_1 = [4/12, 8/12]$, $I_2 = [7/12, 11/12]$, $I_4 = [13/12, 17/12]$, $I_5 = [16/12, 20/12]$. At most two intervals overlap at any point (and $(11/12, 13/12)$ is an open gap), so $\sup_x \Pr(V = x) \le \frac{1}{2} \sup_y \Pr(V = y) \implies$ atomless; $6 - \{1,2,4,5\} = \{1,2,4,5\} \implies$ symmetric about $1$, so $\Pr(\lfloor V' \rfloor = 0) = \Pr(V' < 1) = 1/2$.
   - Conditional on $L = l$, $C = (l + f(l) + \lfloor V' \rfloor) \bmod 4$ is uniform on two values, giving $H(C \mid L) \to 1$ bit and $K \to 1/2$. Local packet convergence follows from clock equidistribution, continuity of $t \mapsto t + Y(t)$ off the measure-zero set $\mathbb{Z}[1/4]$, and the Portmanteau theorem since $\operatorname{Law}(V)$ has no atoms.
   - **Independent exact CDF re-derivation:** Solving $4 F(k/24) = \sum_{a \in \{1,2,4,5\}} F((4k - 24a)/24)$ on $k \in \{9, \dots, 39\}$ (confirmed max interior image count $= 2$, hence sup-norm contraction factor $\le 1/2$ and unique solution) independently reproduces $F(7/8) = 15/32$, $F(9/8) = 17/32$, and exact raw limiting vectors:
     - $b = 1$: $(1/16, 1/4, 7/16, 1/4)$ (bias $\delta = 3/16$ on residues $0, 2$),
     - $b = 3$: $(13/48, 1/4, 11/48, 1/4)$ (bias $\delta = 1/48$ on residues $0, 2$). **Verified.**

### 2.5 Evidence labels and observable separation
- Labels checked across all sections: `Paper proof` (lines 3, 24, 51, 79, 94, 112, 123, 144, 157, 169), `Conditional` (lines 90, 104, plus explicit conditional qualification on line 132), `External input` (line 138, Stoneham's theorem with Bailey–Borwein citation), `Finite certificate` (line 186), and `Open` (lines 134, 213).
- Finite counts are never elevated to asymptotic claims (explicitly disclaimed at lines 190 and 213), benchmark invariance is stated, and the peer-review caveat appears explicitly at line 213.
- Zero conflation between raw rounded-head residues, restored Taylor heads, short-hit differences, and genuine remainder-label pairs (lines 18–20, 75, 140, 182, 210–211).

---

## 3. Independent Script Replay, Exact-Arithmetic & AST Audit

### 3.1 Dual-mode replay and digest verification
Executed locally on Windows AMD64 with CPython 3.13.13:

| Check | Mode 1 (`python -I -B`) | Mode 2 (`python -I -B -O`) | Note ([lines 202–204](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L202-L204)) | Match |
|---|---|---|---|---|
| Exit code | `0` | `0` | `0` | Exact |
| Script bytes / SHA-256 | `20501` / `07306c2de706a483dc2f1b6b7e575d0236753cce59598658fe1b07760edb4b09` | same | `20,501` / same | Exact |
| Stdout bytes / SHA-256 | `9263` / `98d987eeaefc830cc8df04af1faa33b44a837fc804eef79116dda62d2cbc0ffa` | same | `9,263` / same | Exact |
| Stderr bytes / SHA-256 | `0` / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | same | `0` / same | Exact |
| Byte-identical stdout & pure LF ASCII | `True` (`Contains CR: False`) | `True` | ASCII with LF | Exact |

### 3.2 Independent AST & exact-arithmetic audit
An independent Python AST scan of [phase60_w1_b2_log_sol.py](C:/Users/chaos/MathematicsResearch/scripts/phase60_w1_b2_log_sol.py) confirmed:
- **Zero** `ast.Assert`, **zero** `ast.Div` (including augmented `/=`), **zero** `float`/`complex` `ast.Constant` literals, **zero** references to `float`, `complex`, `Decimal`, `math.log*`, `exp`, `sqrt`, `truediv`, `eval`, `exec`, `compile`, or `__import__`.
- **Imports only:** `ast`, `functools.cache`, `fractions.Fraction`, `math.{gcd, isqrt, lcm, prod}`, `pathlib.Path`, `sys`.
- **Exponentiations:** All 17 `ast.Pow` sites use non-negative integer exponents on `int` or `Fraction`; the sole `pow(...)` call is 3-argument modular inverse `pow(prime_product, -1, grid)` (line 157), returning exact `int`.
- **Pure-rational logarithm & entropy bracketing ([lines 162–225](C:/Users/chaos/MathematicsResearch/scripts/phase60_w1_b2_log_sol.py#L162-L225)):**
  - `log2_integer(value)` scales `value` by `power = 1 << (value.bit_length() - 1)` into $[1, 2)$, computes $v = (\text{value} - \text{power})/(\text{value} + \text{power}) \in (0, 1/3)$, and brackets $\ln(\text{value}/\text{power}) = 2\operatorname{atanh}(v)$ and $\ln 2 = 2\operatorname{atanh}(1/3)$ in `small_log(v)` via 16 exact rational Taylor terms plus the strict geometric upper tail $2 v^{33} / (33(1 - v^2))$ (inverting fractions via `F(d.denominator, d.numerator)` without `ast.Div`).
  - Ratio bounds use conservative cross-endpoints (`ln_lower / two_upper` floored, `ln_upper / two_lower` ceiled at scale $2^{21}$); `log_linear` swaps `(low, high)` on negative coefficients and divides by `size` via floor / negated-floor-ceiling.
  - `entropy(table)` verifies Eq. (6) directly in exact integers via $\bigl(\prod_l n_l^{n_l}\bigr) h^h m^m \le \bigl(\prod_{c,l} n_{c,l}^{n_{c,l}}\bigr) N^N 3^m$ (lines 207–208), verifies Parseval identity (7) in exact `Fraction` (line 222), and checks `surplus[0] > 0` whenever $K \le 5/16$ (lines 223–224).
- **Strict open-interval discipline:** All 9 `interval_floor` call sites (lines 112, 156, 252, 355, 358, 361, 369, 380, 391) and `terminal_words` (line 307) operate on strictly open enclosures $(a, b)$, where `floor(a) == ceil(b) - 1` is both necessary and sufficient for a constant floor throughout $(a, b)$.
- **Spacing loop check ([lines 400–404](C:/Users/chaos/MathematicsResearch/scripts/phase60_w1_b2_log_sol.py#L400-L404)):** Starting at `h = 0`, `while 4**(h + 1) * 4 * b <= q + 2: h += 1` increments `h` to `h_next = h + 1` iff $4^{h_{\text{next}}+1} b \le q + 2$, exactly implementing the note's definition of $h$.
- **Ceiling check coverage ([lines 244–283](C:/Users/chaos/MathematicsResearch/scripts/phase60_w1_b2_log_sol.py#L244-L283)):** 5 packets $\times$ 4 origins $\times$ 2 windows minus the 4 single-start `q=9, W` cases $= 36$ windows $\times$ 2 multipliers $\times$ 4 residues $= 288$ exact instances verified; `in_arc` uses $(s, s+L] \bmod 1$, safely containing the open union arc and contained in the closed intersection arc.

### 3.3 Independent cross-check of Section 5 numbers and 500-digit `Decimal` replay
- Every quantitative claim in [w1-b2-log-bias-sol.md:188-191](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L188-L191) was parsed and verified programmatically against the replayed stdout: complete-packet match counts `2, 12, 24, 56, 192`, early-window match counts `0, 0, 3, 6, 26`, collision fractions `13/45` and `497366/1726725` ($\le 5/16$), `q=243` literal vs `BA-268` vectors and match counts (`52` on `B`, `0` on `W`), `q=729` literal `W` counts `(30, 22, 18, 20)` with excess `1/12` and Fourier triple `(12, 2, 6)`, signed surpluses `4F_0 - M = 2, -5, 3, 30`, `q=243, 729` complete-packet `b=1` vectors `(52, 54, 74, 62)` and `(198, 172, 184, 174)`, zero boundary ties, and rounding change totals `0, 2, 0, 1, 1` ($b=1$) and `2, 3, 1, 2, 1` ($b=3$).
- An independent from-scratch 500-digit `Decimal` + exact `Fraction` implementation for $q \in \{9, 27, 81\}$ matched every raw count vector, entry residue, match count, exact collision fraction, and verified that every floating-point `2**21 * (H(C|L) - log2(3))` lay strictly inside the script's certified integer brackets.

---

## 4. Classified Findings

### Critical
None.

### Major
None.

### Minor
- **M1 — Imprecise modulus in `BA-268` raw-residue proof** ([w1-b2-log-bias-sol.md:153](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L153)):
  - *Quote:* "Its phase is $-bG_i+O(1/q)$ modulo one at the terminal row, and only $O(1)$ clock rows are within $O(1/q)$ of a half integer."
  - *Issue:* Knowing $b Y_i' \equiv -b G_i + O(1/q) \pmod 1$ at the terminal row $i = 2n+2$ bounds the distance to a half-integer, but modulo 1 alone does not determine the mod-4 residue $[b Y_i'] \bmod 4$.
  - *Correction:* On every internal terminal row $i = 2n+2 \ge i_0 + 2$, $2^{i-2} X' = 2^{2n} X'$ lies within $o(1/q)$ of an integer, so $2^i X' = 4 \cdot 2^{i-2} X'$ lies within $o(1/q)$ of a multiple of $4$, yielding $b Y_i' \equiv -b G_i + O(1/q) \pmod 4$ at the terminal row (equivalently the mod-1 circle phase $b Y_i'/4 \equiv -b G_{2n} + O(1/q) \pmod 1$ at the first start $2n$). The uniformity conclusion is completely valid once "modulo one" is tightened to "modulo 4" (or attributed to the first start).

### Nits
- **N1 — Clock terminology reuse** ([w1-b2-log-bias-sol.md:153,157,171](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L153-L171)): Line 153 uses $t = \{G_i\}$, while lines 157 and 171 use $t = \{3 \cdot 4^n S\}$, and line 171 calls this *"the core clock"* rather than *"the tripled core clock"*. Clarifying *"tripled core clock"* in line 171 eliminates minor notation ambiguity.
- **N2 — Brief exposition tightenings in §3** ([w1-b2-log-bias-sol.md:104,132](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L104-L132)):
  1. At line 104, noting explicitly that $f$ decreases on $[1/4, 1]$ (so $H(C \mid L) \ge \log_2 3 + \eta$ forces $p \in [p_*(\eta), p^*(\eta)]$, hence in particular $p \ge p_*(\eta)$) makes the inversion remark self-contained.
  2. At line 132, noting that $g^{-1}(\eta)/\max(16/3, 1/\rho) \le (3/4)/(16/3) = 9/64 < 1/4$ confirms explicitly that the $1 - D_N \ge 1/4$ fallback handles the entropy-deficit bound identically to (8).
- **N3 — Defensive script checks** ([phase60_w1_b2_log_sol.py:117,258](C:/Users/chaos/MathematicsResearch/scripts/phase60_w1_b2_log_sol.py#L117)):
  1. Line 117 (`cantor_interval`): strictness of the open interval $( (3\cdot\text{target}+1)/(3\cdot 4^d), (3\cdot\text{target}+2)/(3\cdot 4^d) )$ relies on Stoneham's theorem (the base-4 tail of $3S$ is neither all $\{0,1\}$ nor all $\{2,3\}$). Mathematically valid; checking two additional digits of $3S$ would make the strictness locally self-certifying without external input.
  2. Line 258 (`verify_ceiling`): `floor(q * clock[n])` omits an explicit `require((q * clock[n]).denominator == 1, ...)` check unlike lines 365 and 373 (mathematically guaranteed since $q G_{2n} \in \mathbb{Z}$).
- **N4 — Elliptical comment on open-interval floors** ([phase60_w1_b2_log_sol.py:390](C:/Users/chaos/MathematicsResearch/scripts/phase60_w1_b2_log_sol.py#L390) & [w1-b2-log-bias-sol.md:191](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L191)): The comment `# Includes exact endpoints if an interval certifies their floor.` is slightly misleading because `interval_floor` requires `lower < upper` and `floor(lower) == ceil(upper) - 1`, which certifies strict interior clearance from any integer boundary (an exact half-integer tie $b 2^i R = m + 1/2$ cannot be certified by an open enclosure). Execution is sound because all enclosures are strictly open and no ties occur.

---

## 5. Verdict

**`Accept with minor fixes`**

The mathematical derivations, control computations, observable distinctions, evidence labels, and standalone exact verifier are rigorous and independently reproducible. Fixing `M1` (changing *"modulo one"* to *"modulo 4"* at the terminal row in [w1-b2-log-bias-sol.md:153](C:/Users/chaos/MathematicsResearch/notes/phase60/w1-b2-log-bias-sol.md#L153), optionally addressing `N1`–`N4`) brings the note to full publication-grade precision.

*Provenance note: This report is a cross-provider AI audit (`R1-B2-LogBias-Neon`) with independent exact replay and AST verification; it is not independent human peer review.*
