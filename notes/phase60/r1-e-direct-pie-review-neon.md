# Cross-Provider Skeptical Audit Report — Phase 60, Wave I, Track E (`R1-E-DirectPiE-Neon`)

- **Auditor:** `R1-E-DirectPiE-Neon` (cross-provider AI skeptical auditor)
- **Date:** 2026-12-11
- **Audited targets (read-only):**
  1. `notes/phase60/w1-e-direct-pie-astra.md` (218 lines)
  2. `scripts/phase60_w1_e_direct_pie_astra.py` (594 lines, 23,027 bytes)
- **Verdict:** **Accept with minor fixes**
- **Findings summary:** 0 Critical, 0 Major, 4 Minor, 2 Nit.
- **Peer-review caveat:** **Cross-provider AI review is not independent human peer review.**

---

## 1. Executive Summary

Every core theorem, asymptotic equivalence, sharp obstruction construction, and exact finite certificate in `notes/phase60/w1-e-direct-pie-astra.md` and `scripts/phase60_w1_e_direct_pie_astra.py` holds up under independent mathematical re-derivation, independent AST inspection, and independent dual-mode replay. In particular:

1. For $\pi$, the same-row BBP/Machin crossing law (Eq. (1)), the factor-two common-witness bound (Eq. (2)), the binary discrepancy equivalence $\limsup C_N/N > 0 \iff D^-(\pi;2) < 1$, the hexadecimal modal-escape equivalence $\limsup L_N/N > 0 \iff D^-(\pi;16) < 1$ (Eq. (3)), and the periodic signed-word mismatch approximation (Eq. (4)) are all rigorously proved with exact constants.
2. For the Section 3 sparse obstruction ($y$ and its eight-spike affine transform $y_8 = 3 + 8(y - 3)$), all three target claims — asymptotic factor $1/2$ with zero eventually agreeing nonzero signed increments, **every** fixed finite-$S$ smooth-denominator lower bound $|y_8 - p/q| > q^{-1-\epsilon}$, and exact ordinary irrationality exponent $\mu(y_8) = 2$ (plus transcendence, exact BA-269 prefix lcm / single-slot principal-part preservation, and Item 3 discrepancy asymptotics) — **hold simultaneously**. The Farey-shell conditional spacing argument collapsing all $15 \cdot 16^n$ unrestricted denominators in $[16^n, 16^{n+1})$ to at most one candidate rational per shell is sound.
3. For Euler's $e$, the signed four-column CF flag $F(u)$ (Eq. (5)), the exact lower natural density `17/224` and upper natural density `136/343` of the added annuli $[\frac{8}{7}8^j, \frac{7}{4}8^j]$, the Spacing Lemma for $r \in \{1, 2\}$ across all mixed and annulus ratios (and the variable-annulus generalization), the combinatorial upper bounds (`1/3` both, `1/2` incoming or outgoing, `2/3` either, all normalized by all greedy jumps $J$), and the six guarded BA-264 control reconstructions / literal Euler all-carry box vetoes are all verified.
4. Independent local replay under both `python -I -B` and `python -I -B -O` exits 0 with empty stderr and byte-identical 1,153-byte stdout whose SHA-256 digests match the note byte-for-byte; an independent AST audit confirms zero `float`/`complex` literals or references, zero `ast.Div`, and zero `ast.Assert`.

No Critical or Major defects were found. Four Minor issues (one encoding glitch `1?96`, one omitted standard evidence label on the Yu/Track A3 paragraph, an informative boundary-artifact observation on the `either`-endpoint 6-arrival mask check — together with a short proof showing the already-proved $r \in \{1, 2\}$ Spacing Lemma actually sharpens the `either` asymptotic cap from `2/3` to `1/2` — and a prose precision point regarding `translated_rows` counting Machin-only `raw` vs union $V_R$) and two Nits are itemized in Section 4.

---

## 2. Independent Mathematical Re-Derivation

### 2.1. $\pi$: Same-row BBP/Machin comparison, crossings, and factor-two bound (§1)

- **BBP tail and odd reduced denominators (`w1-e-direct-pie-astra.md:11-13`):**
  Writing
  $$c_j = \left(\frac{2}{8j+1}-\frac{2}{8j+4}\right)+\left(\frac{1}{8j+1}-\frac{1}{8j+5}\right)+\left(\frac{1}{8j+1}-\frac{1}{8j+6}\right) = \frac{6}{(8j+1)(8j+4)}+\frac{4}{(8j+1)(8j+5)}+\frac{5}{(8j+1)(8j+6)}$$
  confirms $0 < c_j < \frac{15}{64j^2}$ for $j \ge 1$, whence $0 < \tau_n = \sum_{j=n+1}^\infty 16^{n-j}c_j < \frac{15}{64(n+1)^2}\cdot\frac{1}{15} = \frac{1}{64(n+1)^2} = \beta_n$ for all $n \ge 0$. Also $-\frac{2}{8j+4} - \frac{1}{8j+6} = -\frac{3j+2}{(2j+1)(4j+3)}$, so the factor of $2$ cancels identically in every reduced $c_j$, making $E_n$ odd for all $n \ge 0$. Since $A_n = E_n H_n = E_n r_n + a_n$ with $|a_n| \le (E_n-1)/2$ and $A_n = 16(E_n H_{n-1}) + E_n c_n \equiv E_n c_n \pmod{16}$ (and directly $A_0 = E_0 c_0$), we obtain $r_n \equiv E_n^{-1}(E_n c_n - a_n) \pmod{16}$ for all $n \ge 0$.
- **Signed increment bounds (`w1-e-direct-pie-astra.md:15`):**
  From $d_n = 16(H_{n-1}-r_{n-1})-(H_n-r_n)+c_n$ with $|H_k-r_k| < 1/2$ and $0 < c_n < 15/64$ ($n \ge 1$), $|d_n| < 16(1/2)+1/2+15/64 < 9$, so $d_n \in [-8,8]$. Similarly $|g_n| < 8.5 < 9$, so $g_n \in [-8,8]$. Thus $d_n \ne 0 \iff r_n \not\equiv 0 \pmod{16}$, each $h \in [-7,7]$ is uniquely identified mod 16, and only residue $8 \pmod{16}$ splits into $\pm 8$.
- **Crossing behavior, Eq. (1), and Eq. (2) (`w1-e-direct-pie-astra.md:17-39`):**
  Because $0 < \tau_n < \beta_n \le 1/64$, $\chi_n = m_n - r_n \in \{0, 1\}$, and $\chi_n = 1$ iff $16^n\pi = k + 1/2 + u$ with $0 \le u < \tau_n$. Then $16^{n+1}\pi = 16k + 8 + 16u$ with $0 \le 16u < 1/4$, while $0 < \tau_{n+1} < 1/256$; hence $r_{n+1} = m_{n+1} = 16k + 8$, $\chi_{n+1} = 0$, $d_{n+1} = +8$, and $g_{n+1} = -8$. More generally, for any $j \ge 1$ with $16^j\beta_n \le 1/2$, $16^{n+j}\pi = (16^j k + 8\cdot 16^{j-1}) + 16^j u$ has fractional part $16^j u \in [0, 1/2)$ and $16^j u - \tau_{n+j} \in (-1/2, 1/2)$, so $\chi_{n+j} = 0$. This separates crossings in $[M, 2M]$ by $\gg \log(2M)$, yielding $O(M/\log(2M))$ crossings on $[M, 2M]$.
  Telescoping $d_n - g_n = 16\chi_{n-1} - \chi_n$ over $[a, b]$ yields Eq. (1): $\sum_{n=a}^b (d_n - g_n) = 15\sum_{n=a}^b \chi_n + 16(\chi_{a-1}-\chi_b)$.
  For any residue set $R \ni 8$, every row $n \in [a, b]$ counted in $V_R$ but not in $U_R$ must satisfy $\chi_n = 1$; if $n < b$, its successor $n+1 \in [a, b]$ has $\chi_{n+1} = 0$ and $r_{n+1} = m_{n+1} \equiv 8 \pmod{16} \in R$, hence is a distinct common witness. Thus $V_R - U_R \le U_R + \mathbf{1}_{\chi_b=1}$, proving Eq. (2): $U_R \le V_R \le 2U_R + 1$ (without $+1$ when $\chi_b = 0$). **Verified.**

### 2.2. $\pi$: Binary and hexadecimal discrepancy equivalences and periodic-word mismatches (§2)

- **Circular vs. interval extreme discrepancy (`w1-e-direct-pie-astra.md:43,203`):**
  For any circular arc $I \subset \mathbb{R}/\mathbb{Z}$, complementing $I \leftrightarrow I^c$ negates $\frac{\#(I)}{N} - |I|$ and one of $I, I^c$ avoids $0$, so extreme interval discrepancy on $[0,1)$ equals circular-arc discrepancy and equals $1 - \inf_I(|I| + \#\mathrm{outside}(I)/N)$. On sorted $0 \le x_0 \le \dots \le x_{N-1} < 1$, this equals $\frac{1}{N} + \max_i(\frac{i}{N}-x_i) - \min_i(\frac{i}{N}-x_i)$, matching `discrepancy()` (`phase60_w1_e_direct_pie_astra.py:121-136`). **Verified.**
- **Binary equivalence (`w1-e-direct-pie-astra.md:45-59`):**
  From $d_n = 16e_{n-1} - e_n$ with $e_n = 16^n\pi - r_n$, we have $\|16^n\pi\| \le |e_n| \le \|16^n\pi\| + 2\beta_n$ for all $n$. Summing $16|e_{n-1}| - |e_n| \le |d_n| \le 16|e_{n-1}| + |e_n|$ over $n=1,\dots,N$ gives
  $$\sum_{n=1}^N |d_n| \ge 15 S_N + (\pi-3) - \left(\frac{1}{2}+\frac{1}{64}\right) > 15 S_N - \frac{3}{2},$$
  $$\sum_{n=1}^N |d_n| \le 17 S_N + 17 \cdot \frac{2}{64}\cdot\frac{\pi^2}{6} + \left(\frac{1}{2}+\frac{1}{64}\right) - (\pi-3) < 17 S_N + 1.26 < 17 S_N + \frac{3}{2}.$$
  Combined with $C_N \le \sum_{n=1}^N |d_n| \le 8 C_N$, this matches line 49. On the $4N$ binary shifts $0,\dots,4N-1$, the disjoint pairs $(4n, 4n+1)$ ($0 \le n \le N-1$) satisfy $\|2^{4n+1}\pi - 2^{4n}\pi\| = \|16^n\pi\|$. Any circular arc $I$ with $M$ outside points satisfies $S_N \le N|I| + M/2 \le 4N(|I| + M/(4N))$, giving $1 - D_{4N}(\pi;2) \ge S_N/(4N)$ (in fact $\ge S_N/(2N)$; see Nit 2). Conversely, if $C_N/N \to 0$, then $S_N/N \to 0$; for arbitrary $M \ge 4$ and $N = \lceil M/4\rceil$, $\|2^{4n+j}\pi\| \le 8\|16^n\pi\|$ ($0 \le j < 4$) implies $\#\{0 \le m < M : \|2^m\pi\| \ge \varepsilon\} \le 32 S_N/\varepsilon = o(M)$, so $1 - D_M(\pi;2) \le 2\varepsilon + o(1)$ for every $\varepsilon > 0$, hence $D^-(\pi;2) = 1$. Equation (2) gives $U_{\{1,\dots,15\}} \le C_N \le 2U_{\{1,\dots,15\}} + 1$, preserving $\limsup > 0$. **Verified.**
- **Hexadecimal equivalence, Eq. (3) (`w1-e-direct-pie-astra.md:61-77`):**
  - *Lower bound:* For an arc $I$ of length $\ell < 1/64$ with $M$ outside points among $x_0,\dots,x_{N-1}$: if no adjacent pair lies in $I$, then $N-M \le (N+1)/2$, so $2M+1 \ge N \ge L_N$, giving $M/N \ge (L_N-1)/(2N)$. Otherwise, an inside pair $(x_n, x_{n+1})$ satisfies $\|15v\| \le 17\ell/2$, placing $v$ within $17\ell/30$ of a unique $h/15 \bmod 1$ ($h \in [-7,7]$) and every inside $x \in I$ within $\ell/2 + 17\ell/30 = 16\ell/15 < 1/60$ of $h/15$. Since $16\ell/15 + \beta_n < 1/60 + 1/64 = 31/960 < 1/30 \le 1/2 - |h|/15$ (even at $n=0$), no inside row crosses, so $e_n = h/15 + \delta_n$ with $|\delta_n| \le 16\ell/15$. On every inside-inside edge, $|d_{n+1}-h| = |16\delta_n-\delta_{n+1}| \le 17\cdot 16\ell/15 < 17/60 < 1$, forcing $d_{n+1} = h$. At most $2M$ internal edges plus the terminal index $n=N$ fail, so $L_N \le 2M+1$, proving $\min(1/64, (L_N-1)/(2N)) \le 1 - D_N(\pi;16)$.
  - *Upper bound:* Pick $h \in [-7,7]$ attaining $L_N$. Whenever $n+k \le N$ and $d_{n+1}=\dots=d_{n+k}=h$, iterating $e_{m-1}-h/15 = \frac{1}{16}(e_m - h/15)$ gives $|e_n - h/15| = 16^{-k}|e_{n+k}-h/15| \le 16^{-k}(1/2 + 1/64 + 7/15) = \frac{943}{960}\cdot 16^{-k} < 16^{-k}$. At most $k L_N + (k-1) \le k L_N + k$ starts fail or exceed $N-k$, placing the rest in one arc of length $2\cdot 16^{-k}$. Sending $N \to \infty$ then $k \to \infty$ yields $\limsup L_N/N > 0 \iff D^-(\pi;16) < 1$. The irrational model $1/15 + y$ concentrates at $1/15$ in base 16 ($D^-(x;16)=1$, $L_N/N \to 0$) and at $\{1/15, 2/15, 4/15, 8/15\}$ with weight $1/4$ each in base 2 ($D^-(x;2) = 11/20 < 1$, $C_N/N \to 1$). **Verified.**
- **Periodic signed-word mismatches, Eq. (4) (`w1-e-direct-pie-astra.md:79-87`):**
  A quiet interval $s < n \le t$ ($s \ge h$) with $d_n = d_{n-h}$ agrees with a rational $\alpha$ of denominator dividing $Q = (16^h-1)16^s$, giving $|\pi - \alpha| \le (1/2 + 1/64 + 8/15)16^{-t} = \frac{1007}{960}16^{-t} < 2\cdot 16^{-t}$. With Zeilberger–Zudilin ($\nu = 7.104$), handling finitely many small reduced denominators by irrationality of $\pi$ gives $t \le \nu s + O_h(1)$ and $P_h(N) \ge \log N/\log(7.104) - O_h(1)$. Under Yu / Track A3 (fixed prime support $S_h$ of $(16^h-1)16^s$), $t \le (1+\varepsilon)s + O_{h,\varepsilon}(1)$ gives consecutive mismatch ratio $\to 1$, $P_h(N)/\log N \to \infty$, and $P_h(cN)-P_h(N) \to \infty$; deleting the $O(\log N)$ / $O_c(1)$ spikes of BA-269 and BA-275 preserves both orders. **Verified** (see Minor 2 on the missing formal evidence tag on line 87).

### 2.3. $\pi$: Rigorous audit of the Section 3 sparse control ($y$ and $y_8$)

We specifically audited whether all three claimed properties — **(A) asymptotic factor $1/2$ (and zero eventually agreeing nonzero signed increments)**, **(B) every fixed finite-$S$ smooth-denominator bound**, and **(C) ordinary irrationality exponent $\mu = 2$** — hold **simultaneously** for the constructed target $y_8 = 3 + 8(y - 3)$:

1. **Cell partition & deterministic spike counts (`w1-e-direct-pie-astra.md:104-110`):**
   On shell $[2^j, 2^{j+1})$ ($j \ge 4$), $k_j = \max\{1, \min(j, \lfloor\sqrt{G(2^{\lfloor j/2\rfloor})}\rfloor)\}$ satisfies $1 \le k_j \le j$, $k_j \to \infty$, and $2^j/k_j \ge 2^j/j \ge 4$ for all $j \ge 4$, so every cell has length $L \ge 4$ and its middle half has size $\ge 2$ (and $\ge L/2 - 1$ asymptotically). Because $2^{\lfloor j/2\rfloor} \le N$ eventually even for the largest shell intersecting $(N, cN]$ (since $j_1 \le j_0 + \lceil\log_2 c\rceil + 1 \implies \lfloor j_1/2\rfloor \le j_0$ for large $j_0$), the delayed argument of $G$ gives $k_j \le \sqrt{G(N)}+1$ across $(N, cN]$ and $[1, N]$, yielding $C_y(N)/\log N \to \infty$, $C_y(N) = o(G(N)\log N)$, and on $(N, cN]$ count $\to \infty$ and $o(G(N))$ deterministically for every realization.
2. **Smooth-denominator bounds for every finite $S$ (`w1-e-direct-pie-astra.md:112-114`):**
   Fix finite $S$ and rational $0 < \epsilon < 1$. On shell $16^n \le q < 16^{n+1}$, let $\mathcal{C}_n$ be the $t = t(n)$ complete cells inside $[n+1, M]$ with $M = \lfloor (1+\epsilon/2)n\rfloor$. By the proportional-window argument, $t(n) \to \infty$. Every $C \in \mathcal{C}_n$ lies in a shell $j$ with $2^j \in (\frac{n+1}{2}, 2n)$, so its middle half has size $\gg n/\log n \ge \sqrt{n}$ for large $n$. Conditioning on all cells outside $\mathcal{C}_n$, $y$ ranges in an interval $J$ of length $< \sum_{r=n+1}^\infty 16^{-r} = 16^{-n}/15$, and distinct cell selections differ by $\ge 16^{-M}$ by uniqueness of $\{0,1\}$-digit base-16 expansions. For any $q \in [16^n, 16^{n+1})$, $q(16^{-n}/15 + 2q^{-1-\epsilon}) < 16/15 + o(1) < 2$, so at most $2$ numerators $p$ can approach $J$ within $q^{-1-\epsilon}$, and each approximation window of width $2q^{-1-\epsilon} \le 2\cdot 16^{-(1+\epsilon)n} < 16^{-M}$ (eventually) captures at most one cell selection. Hence the bad probability per $q$ is $\le 2n^{-t(n)/2}$ uniformly in the conditioning. There are $O_S((n+1)^{|S|})$ $S$-smooth denominators in $[16^n, 16^{n+1})$. Since $t(n) \to \infty$, $(n+1)^{|S|} n^{-t(n)/2} \le n^{-2}$ eventually, so Borel–Cantelli holds.
3. **Unrestricted denominators and $\mu(y) = 2$ (`w1-e-direct-pie-astra.md:116`):**
   On shell $16^n \le q < 16^{n+1}$, take the $t'(n) \to \infty$ complete cells $\mathcal{C}'_n$ inside $[2n+3, M']$ with $M' = \lfloor(2+\epsilon/2)n\rfloor$. Again every middle half has size $\gg n/\log n \ge \sqrt{n}$. Conditioning on all cells outside $\mathcal{C}'_n$ fixes an interval $J'$ of width $< 16^{-(2n+2)}/15$ independent of $\mathcal{C}'_n$. Enlarging $J'$ by $16^{-(2+\epsilon)n} \ge q^{-2-\epsilon}$ at each end yields length $16^{-(2n+2)}/15 + 2\cdot 16^{-(2+\epsilon)n} < 16^{-(2n+2)}$ for all large $n$. Since any two *distinct* rationals with denominators $< 16^{n+1}$ satisfy $|p_1/q_1 - p_2/q_2| \ge 1/(q_1 q_2) > 16^{-(2n+2)}$, at most **one** distinct rational $\alpha$ in the entire denominator shell $[16^n, 16^{n+1})$ can lie in the enlarged interval (determined purely by the conditioned cells). Its approximation window $[\alpha - 16^{-(2+\epsilon)n}, \alpha + 16^{-(2+\epsilon)n}]$ has width $2\cdot 16^{-(2+\epsilon)n} < 16^{-M'}$ eventually, admitting at most one selection in $\mathcal{C}'_n$, with probability $\le n^{-t'(n)/2}$. Summing over $n$ and taking the countable intersection over finite $S$, rational $\epsilon \in (0,1)$, and the complement of countable $\overline{\mathbb{Q}}$ (probability $1$ since base-16 expansions with digits in $\{0,1\}$ are unique and every cell has $\ge 2$ choices, making the product measure atomless) proves that with probability $1$, $y$ is transcendental, satisfies every fixed-$S$ smooth bound, and satisfies $\mu(y) = 2$ (Dirichlet gives $\ge 2$).
4. **Discrepancy Item 3 (`w1-e-direct-pie-astra.md:95-100,122`):**
   Taking $K = \lceil \log_b N \rceil$ and arc $[0, b^{-K})$ yields $1 - D_N(y; b) \le N^{-1}(1 + K\cdot O((\sqrt{G(N)}+1)\log N)) = o(G(N)(\log N)^2/N)$ and independently $O((\log N)^3/N) \to 0$ via $k_j \le j$. Conversely, applying greedy every-start packing with $q = (b-1)b^p$ to Item 1 ($\|(b-1)b^p y\| > c_\epsilon b^{-\epsilon p}$ for $p \ge p_0(\epsilon)$) gives $N(1-D_N(y; b)) \ge \Omega_\epsilon((\log N)^2)$ with coefficient diverging as $\epsilon \downarrow 0$, so $N(1-D_N(y; b))/(\log N)^2 \to \infty$.
5. **Simultaneous verification for $y_8 = 3 + 8(y - 3)$ (`w1-e-direct-pie-astra.md:124-126`):**
   - *Diophantine persistence:* $|y_8 - p/q| = 8|y - (p+21q)/(8q)|$. For any finite $S$, extending to $S' = S \cup \{2\}$ preserves $|y_8 - p/q| > q^{-1-\epsilon}$ for all sufficiently large $S$-smooth $q$; similarly $\mu(y_8) = 2$ and $y_8$ is transcendental.
   - *BA-269 splice error vs. $\tau_n$:* On packet $[a, b)$ ($b = \lfloor 3a/2\rfloor$), $g_a = \prod_{b < p \le 3a} p$ divides $E_{a-1}$, preserves $E_n$ and all single-slot principal parts $3n < p \le 4n$ for every target $y_8$, and satisfies $|16^n(y_8-\pi) - V_n| \le \frac{16^{n-a}}{2g_a} \le \exp(-(\frac{3}{2}-2\log 2-o(1))a) = O(\exp(-cn))$ (margin $\frac{3}{2}-2\log 2 \approx 0.1137 > 0$, confirmed against Phase 58 Eq. (8)). Hence $\tau'_n = 16^n y_8 - H'_n = \tau_n + O(\exp(-cn))$, while $c_{n+1} > \frac{4}{8(n+1)+1}-\frac{4}{8(n+1)+4}$ gives $\tau_n \asymp (n+1)^{-2}$, so $0 < \tau'_n \asymp (n+1)^{-2}$ eventually.
   - *Crossings and factor $1/2$:* Because every spike lies in the middle half of a cell of length $\ge \lfloor 2^j/j\rfloor$, consecutive spikes $t < t'$ (even across shell boundaries) satisfy $t' - t \gg t/\log(2t)$. Thus before each late spike $t$, $\{16^{t-1}y_8\} = 1/2 + \eta_t$ with $0 < \eta_t \le \frac{8}{15}16^{-(t'-t)} = o(t^{-A})$ for every fixed $A > 0$, hence $\eta_t < \tau'_{t-1}$ eventually. At every other late row ($n \ne t-1$), $\{16^n y_8\} \le \sum_{m=2}^\infty 8\cdot 16^{-m} = 1/30$ and $\tau'_n \to 0$. Therefore, on **every** sufficiently late row, $r'_n = [H'_n] = \lfloor 16^n y_8 \rfloor$, while $m'_n = [16^n y_8] = r'_n + \mathbf{1}_{n+1 \in \mathcal{P}}$. Hence each late spike $t$ produces $\chi'_{t-1} = 1$, $d'_{t-1} = 0$, $g'_{t-1} = 1$, $\chi'_t = 0$, $d'_t = +8$, $g'_t = -8$, and all other late increments vanish. Consequently $U = \#(\text{late spikes})$, $V = 2U$ (up to boundary terms), Eq. (1) equals $15$ per complete pair, and **zero** sufficiently late rows satisfy $d'_n = g'_n \ne 0$. **All three claims hold simultaneously. Verified.**

### 2.4. Euler's $e$: Signed CF flag, off-dyadic density `17/224`, Spacing Lemma, packing caps, and BA-264 controls (§4–§5)

- **Signed CF flag $F(u)$ and Eq. (5) (`w1-e-direct-pie-astra.md:130-152`):**
  With $b \ge 2$, $s = 1/(b+1)$, $a = b-1$, $0 < \delta \le 1/8$, $\alpha = 1-\delta/2$, $Q = ab^u$, $T = b^{\alpha u}$, $\gamma_u = bs\,b^{-(1-\delta)u}$, and $q_k \le T < q_{k+1}$, let $l = \lfloor (k+2)/3\rfloor$. Checking all three residue classes of $k \bmod 3$ confirms that one of $a_{k+2}, a_{k+3}, a_{k+4}$ equals $2(l+1) > 2l$, so $q_{k+5} \ge q_{k+4} \ge 2(l+1)q_{k+1} > 2l T$. Thus
  $$|I_u| = \frac{Q}{q_{k+4}q_{k+5}} \le \frac{a b^u}{4 l^2 b^{(2-\delta)u}} = \frac{a}{4bs\,l^2}\gamma_u,$$
  giving $E(u) \implies F(u) \implies v_u \le \gamma_u(1 + O_b(l^{-2}))$ identically to Eq. (5). Before a hit ($v_r < s$), $b v_r < bs = 1 - s$, so wrapping past $1/2$ yields $\|b v_r\| = 1 - b v_r > s$, an immediate hit; hence $b^{t(u)-u}v_u \in [s, bs)$ (including $t(u)=u$), giving $t(u) \ge (2-\delta)u - O_b(1)$ whenever $F(u)$ holds. Choosing the first $q_i \ge 2Q$ gives $q_i = O(Q\log(2Q))$ and $|Qe - m| \ge (1 - Q/q_{i+1})/q_i \ge 1/(2q_i)$, proving $t(u) \le 2u + O_b(\log(2u))$. **Verified.**
- **Euler triple recurrence & scale Eq. (6) (`w1-e-direct-pie-astra.md:156-163`):**
  Induction on $m \ge 1$ using $a_{3m+2} = 2(m+1)$, $a_{3m+3} = a_{3m+4} = 1$ proves $(q_{3m-1}, q_{3m}, q_{3m+1}) = ((D_{m+1}-D_m)/2, (D_{m+1}+D_m)/2, D_{m+1})$ with $D_0 = D_1 = 1$, $D_{m+1} = (4m+2)D_m + D_{m-1}$. From $4m+2 < D_{m+1}/D_m \le 4m+3$, summing logarithms and applying Stirling gives $\log D_m = f(m) + O(\log(2m))$ with $f(t) = t\log t + (\log 4 - 1)t$, $f'(t) = \log(4t)$, and $f(2^r t) - 2^r f(t) = 2^r r t\log 2$. Hence $Au = f(\lambda) + O(\log(2\lambda))$ uniformly over $\lambda \in \text{labels}(k) \cup \text{labels}(k+1)$, and on bounded shift ratios $\lambda'/\lambda = (p_{i+r}/p_i)(1+o(1))$ uniformly for $p_i \ge p_0 = \lceil X^2\rceil$ (where $\lambda \gg X^2/\log X$). **Verified.**
- **Exact densities `17/224` and `136/343` (`w1-e-direct-pie-astra.md:165-174`):**
  The intervals $A_i = [\frac{8}{7}8^i, \frac{7}{4}8^i]$ ($i \ge 1$) are disjoint and have length $|A_i| = (\frac{7}{4} - \frac{8}{7})8^i = \frac{17}{28}8^i$.
  - Just before $A_j$ (at $\frac{8}{7}8^j + O(1)$): cumulative integer count is $\sum_{i=1}^{j-1}|A_i| + O(j) = \frac{17}{28}\cdot\frac{8^j-8}{7} + O(j) = \frac{17}{196}8^j + O(j)$, giving lower natural density $\frac{17/196}{8/7} = \frac{17}{224}$.
  - At the right end of $A_j$ (at $\frac{7}{4}8^j + O(1)$): cumulative integer count is $\frac{17}{196}(8^{j+1}-8) + O(j) = \frac{34}{49}8^j + O(j)$, giving upper natural density $\frac{34/49}{7/4} = \frac{136}{343}$.
  The narrow dyadic family has density $0$, leaving both densities unchanged. **Verified.**
- **Spacing Lemma and variable annulus (`w1-e-direct-pie-astra.md:175-187`):**
  - *Dyadic–dyadic:* If $T_1 \le 2^{r-1}T_0$, then $2^{r-1} < (15/8)^r$ ($1 < 15/8$, $2 < 225/64$) contradicts $p_{i+r}/p_i \ge (2-\delta)^r - o(1)$. If $T_1 \ge 2^r T_0$, uniform monotonicity of $t \mapsto f(t) - c_N t$ ($c_N = \kappa + o(1)$) yields $r\log 2 \le 2\kappa + o(1) + O_b(X/T_0)$, impossible since $\kappa < (\log 2)/2$ and $X/T_0 \ll (\log X)/X \to 0$.
  - *Mixed cases:* $2^z[8/7, 7/4]$ and $2^z[4/7, 7/8] = 2^{z-1}[8/7, 7/4]$ have upper endpoint $7/4 < 15/8$ for $z \le 0$ (resp. $z \le 1$), interval $[16/7, 7/2]$ strictly between $2$ and $225/64$ (margin $1/64$) at $z = 1$ (resp. $z = 2$), and lower endpoint $32/7 > 4$ above.
  - *Annulus–annulus:* $8^z[32/49, 49/32]$ avoids $(49/32, 256/49)$, which strictly contains both $[15/8, 2]$ and $[225/64, 4]$.
  - *Variable annulus $[\frac{2}{\omega}, \omega]8^j$:* Condition $\sqrt{2} < \omega < (2-\delta)^2/2$ is nonempty iff $0 < \delta < 2 - 2^{3/4}$; mixed endpoints satisfy $\omega < 2-\delta$, $4/\omega > 2$, $2\omega < (2-\delta)^2$, $8/\omega > 4$; annulus–annulus endpoints satisfy $\omega^2/2 < \omega < 2-\delta$ and $16/\omega^2 > 4$; log-fraction is $\log(\omega^2/2)/\log 8 \to 1/3$ as $\delta \downarrow 0, \omega \uparrow 2$. **Verified.**
- **Combinatorial packing caps `1/2`, `1/2`, `1/3`, `2/3` (`w1-e-direct-pie-astra.md:7,185,205`):**
  All shares count interior arrivals $1 \le i < J$ with denominator $J$ (all greedy jumps, where $J \ge \log_2(N/X^2) - O_b(1) \to \infty$):
  - Incoming-only ($C(i)\wedge F(p_{i-1})$): no two consecutive marks (by $r=1$) $\implies \limsup \le 1/2$.
  - Outgoing-only ($C(i)\wedge F(p_i)$): no two consecutive marks (by $r=1$) $\implies \limsup \le 1/2$.
  - Both endpoints ($C(i)\wedge F(p_{i-1})\wedge F(p_i)$): gaps $\ge 3$ (by $r=1, 2$) $\implies \limsup \le 1/3$.
  - Either endpoint ($C(i)\wedge(F(p_{i-1})\vee F(p_i))$): no three consecutive marks (by $r=1$) $\implies \limsup \le 2/3$.
  - Replacing any $F$ by $E$ preserves every bound because $E \implies F$.
  - **Audit strengthening note (see Minor 3):** Using *both* $r=1$ and $r=2$ from the already-proved Spacing Lemma actually strengthens the `either`-endpoint cap from `2/3` to `1/2` (maximum on $L$ arrivals is $\lfloor L/2 \rfloor + 1$).
- **Six guarded BA-264 Euler controls (`w1-e-direct-pie-astra.md:205`, `scripts/phase60_w1_e_direct_pie_astra.py:416-573`):**
  Hensel root reconstruction mod $3^n$ across all 6 residue classes of $k \bmod 6$ is algebraically exact (`unit ≡ 1 (mod 3)` in every class); running the greedy chain from $p_0 = 1932, K = 27$ on each cylinder reproduces the 6 BA-264 edges, passes all 24 strict endpoint/parameter tests ($\delta = 1/2, 1/8$) and 12 own signed CF boxes ($\alpha = 3/4, 15/16$). On the literal Euler CF columns, `z = (Q*h + q//2) % q - q//2` yields the exact minimum of $|Qh - mq|$ over all $m \in \mathbb{Z}$ (for both even and odd $q$), so `B < q and 2*abs(z) > B` certifies that all 12 boxes reject **every** incoming carry already at the first coordinate, and all 12 endpoints fail $F$ (and $E$) at $\delta = 1/8$. **Verified.**
- **Wave II conditional formula (`w1-e-direct-pie-astra.md:193`):**
  Combining the outgoing share $\le 1/2$ on covered arrivals with a hypothetical share $\le \eta < 1/2$ outside (7) yields total exceptional share $\theta \le 1/2 + \eta < 1$ and $J \ge (1-o(1))\log N / [(1-\theta)\log(2-\delta) + \theta\log 2]$, giving the stated conditional leading coefficient $1/\{\log b[(1-\theta)\log(2-\delta)+\theta\log 2]\}$, with threshold-straddling intervals paying the ordinary rate $\log(2-\delta)$ by Eq. (5). **Verified.**

---

## 3. Independent Script Replay & AST Audit

### 3.1. Independent AST Audit

An independent Python AST walk over `scripts/phase60_w1_e_direct_pie_astra.py` confirmed:
- Zero `ast.Div` nodes (covering both `/` and `/=`).
- Zero `ast.Assert` nodes.
- Zero `float` or `complex` `ast.Constant` values.
- Zero `float` or `complex` identifiers in `ast.Name`, `ast.Attribute`, or `ast.alias` nodes.

Manual inspection of the script further confirmed that only exact integer `math` functions (`isqrt`, `lcm`, `prod`) are imported, every `pow(...)` call uses the 3-argument integer modular-inverse form, and every `**` expression uses non-negative integer exponents, ensuring zero runtime `float`/`complex` creation.

### 3.2. Local Replay Results

Executed locally on Windows 11 (`Windows-11-10.0.26300-SP0`, CPython `3.13.13`, AMD64) with both required invocations:

```sh
python -I -B scripts/phase60_w1_e_direct_pie_astra.py
python -I -B -O scripts/phase60_w1_e_direct_pie_astra.py
```

| Artifact / Stream | Independent Replay Result | Note (`w1-e-direct-pie-astra.md:216-218`) | Match |
| --- | --- | --- | --- |
| Script size | 23,027 bytes | 23,027 bytes | Exact |
| Script SHA-256 | `7b90f95a6662f6e35d31bbaf566493650b15c5973cf93cea5130bf6dfcd8d2f6` | `7b90f95a6662f6e35d31bbaf566493650b15c5973cf93cea5130bf6dfcd8d2f6` | Exact |
| Exit codes (`-I -B` / `-I -B -O`) | `0` / `0` | `0` / `0` | Exact |
| Stdout byte-identical (`-I -B` vs `-I -B -O`) | Yes (1,153 bytes) | Yes (1,153 bytes) | Exact |
| Stdout SHA-256 | `5d32027a553f26a4c1472f6edb98c594a9bc8e4311dfe8db6e2e41990a75cd17` | `5d32027a553f26a4c1472f6edb98c594a9bc8e4311dfe8db6e2e41990a75cd17` | Exact |
| Stderr (`-I -B` / `-I -B -O`) | Empty (0 bytes) / Empty (0 bytes) | Empty (0 bytes) | Exact |
| Stderr SHA-256 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Exact |

All 16 stdout lines match every numerical claim in `notes/phase60/w1-e-direct-pie-astra.md:200-205` (with the minor clarifications noted in Section 4).

---

## 4. Classified Findings

### Critical
None.

### Major
None.

### Minor

1. **[Minor] Encoding glitch `1?96` in finite certificate summary**
   - **Location:** `notes/phase60/w1-e-direct-pie-astra.md:205`
   - **Detail:** The sentence reads `Of the auxiliary literal shifts 1?96, one is exceptional.` The literal `?` appears to be a mangled en-dash (`1–96`, matching `24–107` on line 204) or `1..96` (matching stdout `early exceptions 1..96 1`).
   - **Fix:** Replace `1?96` with `1–96` (or `1..96`).

2. **[Minor] Missing formal evidence label on the Track A3 / Yu paragraph**
   - **Location:** `notes/phase60/w1-e-direct-pie-astra.md:87`
   - **Detail:** Line 85 explicitly separates external dependence via `**Paper proof using External input.**`, whereas line 87 uses only the informal lead-in `**With Track A3 and Yu.**` without one of the repository's formal evidence labels (`Paper proof using External input` / `Conditional` / `External input`). Because Yu v3 is an external preprint rather than an unconditional published/kernel-verified input, strict evidence separation requires an explicit formal tag here as well.
   - **Fix:** Change `**With Track A3 and Yu.**` to e.g. `**Paper proof using External input (Track A3 and Yu).**` (or `**Conditional / External input (Track A3 and Yu).**`).

3. **[Minor] Six-arrival mask attainment of `4/6 = 2/3` for `either` is an open-boundary artifact under $r \in \{1, 2\}$, and the full $r \in \{1, 2\}$ Spacing Lemma actually sharpens the `either` asymptotic cap to `1/2`**
   - **Location:** `notes/phase60/w1-e-direct-pie-astra.md:7,185,205` and `scripts/phase60_w1_e_direct_pie_astra.py:343-355`
   - **Detail:**
     - The note's stated bound `limsup <= 2/3` for `either` is **mathematically true** and rigorously proved on line 185 using only the $r = 1$ Spacing Lemma (under $r = 1$ alone, $2/3$ is the exact asymptotic cap).
     - However, the script (`phase60_w1_e_direct_pie_astra.py:343-344`) enforces **both** $r = 1$ and $r = 2$, and under $r \in \{1, 2\}$ together, an independent Karp maximum-mean-cycle computation over the 16-state automaton proves that the exact asymptotic cap for `either` is **`1/2`**, not `2/3`, with finite-length maximum $\lfloor L/2 \rfloor + 1$ (confirmed for $L = 1,\dots,14$: `1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8`).
     - Elementary proof of $\sum_{i=1}^{J-1} M_{\mathrm{either}}(i) \le \lfloor (J-1)/2 \rfloor + 1$ under $r \in \{1,2\}$: if two consecutive arrivals $(i, i+1)$ are both marked, $r=1$ forces $F(p_i)=0$, hence $F(p_{i-1})=F(p_{i+1})=1$ and $M(i+2)=0$. If $M(i+3)=1$, then $r=2$ on $(i+1, i+3)$ forces $F(p_{i+2})=0$, hence $F(p_{i+3})=1$ and $M(i+4)=0$, reproducing the identical exit state at $i+3$ after spending 2 slots for 1 mark. Thus every adjacent marked pair must be followed (before any subsequent adjacent marked pair) by two consecutive unmarked arrivals, bounding the total marks by $\lfloor (J-1)/2 \rfloor + 1$.
     - Exhaustive inspection confirms that all 5 six-arrival masks attaining `4 = 6*(2/3)` in `euler_scale()` require `flags[0] == flags[6] == 1` and `selected[0] == selected[5] == 1` (the $+1$ open-boundary term of $\lfloor 6/2 \rfloor + 1 = 4$); none can tile periodically.
   - **Fix:** Clarify on line 205 that `4/6` is achieved on open 6-arrival blocks (and implies the $2/3$ bound by 6-block tiling, while $2/3$ is tight under $r=1$ alone), or optionally strengthen the `either` bound in lines 7 and 185 from `2/3` to `1/2` using the 4-line $r \in \{1, 2\}$ argument above.

4. **[Minor] `translated_rows` 120/128 factor-two count tests Machin-only active rows `raw` rather than the union $V_R$ of Eq. (2)**
   - **Location:** `notes/phase60/w1-e-direct-pie-astra.md:39,202` and `scripts/phase60_w1_e_direct_pie_astra.py:173-176`
   - **Detail:** In `translated_rows()`, `raw = sum(m % 16 != 0 for m in real[:2])` counts only Machin (`real`) active rows, attaining `raw == 2 * common` on 120/128 fixtures (the 8 excluded fixtures are $k \equiv 15 \pmod{16}$, where $m = k+1 \equiv 0 \pmod{16}$ while $r = k \equiv 15 \pmod{16}$). For the union count $V_R$ in Eq. (2) (`m % 16 != 0 or r % 16 != 0`), all 128/128 fixtures attain $V_R = 2 U_R$ (and 8 of the 120 have $k \equiv 0 \pmod{16}$, realizing line 39's specific 0-and-1 example, while 112 have both residues nonzero but distinct at row 1).
   - **Fix:** Clarify on line 202 that the 120/128 count tests the Machin-only active count (`m % 16 != 0`) against common witnesses (while the union $V_R$ attains $2U_R$ on all 128 fixtures).

### Nit

1. **[Nit] Counter variable `neg` printed as `"unadjusted vetoes"` in `sparse_replay`**
   - **Location:** `scripts/phase60_w1_e_direct_pie_astra.py:221-225`
   - **Detail:** Line 221 unconditionally enforces `16**n * lo - head > Fraction(1, 64*(n+1)**2)` on all 84 rows `24..107`, so all 84 rows genuinely fail the unadjusted Machin window. However, the integer printed under `"unadjusted vetoes", neg` is incremented by `neg += int(lift < 0)` at line 223 rather than counting the veto check at line 221. Because all three tested targets satisfy $y < \pi$, both counts equal 84, but separating the veto counter from the lift-sign counter would improve code clarity.

2. **[Nit] Slightly conservative outside-endpoint charging factor in binary lower bound**
   - **Location:** `notes/phase60/w1-e-direct-pie-astra.md:53`
   - **Detail:** Line 53 writes that for the pairs at starts $4n$ on the $4N$ binary shifts, "each outside endpoint is charged at most twice at cost at most $1/2$", giving $1 - D_{4N}(\pi;2) \ge S_N/(4N)$. Because the pairs $(4n, 4n+1)$ are pairwise disjoint, each outside point belongs to at most *one* pair (yielding $S_N \le N|I| + M/2$ and $1 - D_{4N}(\pi;2) \ge S_N/(2N) \ge S_N/(4N)$). The stated inequality holds strictly as written.

---

## 5. Evidence-Label & Provenance Checklist

- **Evidence labels present:** `Paper proof` (lines 5, 7, 17, 45, 61, 85, 91, 134, 156), `External input` (lines 11, 85, 132), `Conditional` (line 193), `Open` (line 196), `Finite certificate` (section header line 198, explicitly scoped on lines 200, 204, 205). One gap noted in Minor 2 (line 87).
- **Benchmark discipline:** Line 196 explicitly records `No benchmark status changes.` and keeps all open questions clearly labeled `Open`.
- **Peer-review caveat:** Line 196 explicitly records `The new arguments have author self-review. Cross-provider review is not independent human peer review.`
- **Referenced Phase 59 commits & relative links:** Both commit hashes on line 3 (`28da3c13618aadf70d8c002d9a2c02e8aaaef29e`, `3d2f23779f8f7aca95a7f16a57007949ee0d33fb`) resolve to valid commits, and all 9 local file links in `notes/phase60/w1-e-direct-pie-astra.md` point to existing files.

---

## 6. Final Verdict

**Verdict: `Accept with minor fixes`.**

All mathematical proofs (including the simultaneous factor-$1/2$, all-smooth-denominator, and $\mu = 2$ properties of $y_8$, and the `17/224` off-dyadic Euler extension with its packing bounds and 6 guarded controls) and all exact finite computations are verified. Addressing the four Minor items (especially fixing the `1?96` typo on line 205 and adding an explicit evidence tag on line 87) will polish the note without requiring changes to the core mathematical arguments or script results. Cross-provider AI review is not independent human peer review.
