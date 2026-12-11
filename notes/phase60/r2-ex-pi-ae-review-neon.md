# Cross-Provider Skeptical Audit Report — Phase 60, Wave II, Exchanges A & E (`R2-Ex-PiAE-Neon`)

- **Auditor:** `R2-Ex-PiAE-Neon` (Gemini 4 Neon, XHigh — cross-provider AI skeptical auditor)
- **Date:** 2026-12-11
- **Audited targets (read-only; zero edits made, zero git commits):**
  1. `notes/phase60/w2-ex-pi-ae-astra.md` (144 lines, 24,961 bytes, pure LF)
  2. `scripts/phase60_w2_ex_pi_ae_astra.py` (269 lines, 10,476 bytes, pure LF)
- **Verdict:** **`Accept`**
- **Findings summary:** 0 Critical, 0 Major, 0 Minor, 3 Nit.
- **Peer-review caveat:** **Cross-provider AI review is not independent human peer review.**

---

## 1. Executive Summary

Every theorem, inequality, quantifier chain, sharp counterexample construction, combinatorial mask proof, and exact finite certificate in `notes/phase60/w2-ex-pi-ae-astra.md` and `scripts/phase60_w2_ex_pi_ae_astra.py` withstands independent skeptical re-derivation, independent AST auditing, and independent dual-mode replay:

1. **Machin crossing $\implies$ confirmed residue `8` and full coefficient $1/\log M$ (§§1–2):** Independently re-derived from the BBP integral and tail bound $0 < \tau_n < \beta_n = 1/[64(n+1)^2]$ and Machin's identity. A crossing $\chi_n = 1$ forces $r_{n+1} = m_{n+1} = 16k + 8 \equiv 8 \pmod{16}$ ($d_{n+1} = +8, g_{n+1} = -8$), which is a confirmed escape for all 15 candidates $h \in \mathcal{H} = \{-7, \dots, 7\}$. Consequently, any $U_h$-quiet contiguous interval $(s, t]$ can cross only at its terminal row $t$, costing at most one row ($t - 1$ vs. $t$) and yielding Eq. (1) with $|e_{t-1} - h/15| \le 943/960 < 1$. Iterating the half-open every-start wait $(s, \nu s + B]$ preserves the **full** coefficient $1/\log M$ ($M = 7.10320533413700172750577342281\ldots$, Zeilberger–Zudilin 2020) for all four counts $C, U, L, W$ with no hidden factor of 2 and no off-by-one slack.
2. **With-Yu proportional-window divergence (§2):** Under Yu v3 Theorem 1.2 (`PiPower.prime_support_bound` with $S = \{2, 3, 5\}$), the constant $B(\nu, \pi)$ and real threshold $T_0(\eta, k)$ are uniform across all 15 symbols $h \in \mathcal{H}$. Thus $U_h(I_T) \ge k$ holds simultaneously for every $h \in \mathcal{H}$ and every real $T \ge T_0(\eta, k)$, ensuring $W(I_T) \to \infty$ (and hence $C, U, L, W \to \infty$) regardless of window-varying or tied modal symbols, and regardless of whether quiet runs end in a crossing or avoid crossings altogether.
3. **Sparse $y_8$ barrier (§4):** Confirmed simultaneously for a single transcendental $y_8 = 3 + 8(y - 3) = 8y - 21$ with $\mu(y_8) = 2$: (a) all-radix divergence $F_b(N; y_8) = N(1 - D_N(y_8; b))/(\log N)^2 \to +\infty$ for every fixed $b \ge 2$; (b) superlogarithmic prefix and proportional-window divergence of $C, U, L, W$ (while staying $o(G(N)\log N)$ on prefixes and $o_\eta(G(T))$ on $I_T$); (c) $D_N(y_8; 2) \to 1$ and $D_N(y_8; 16) \to 1$ via binary spikes at $4t - 3$ and $1 - D_N(y_8; b) = O((\log N)^3/N)$; and (d) eventual disappearance of agreeing nonzero signed increments ($(d'_n, g'_n) \in \{(0, 0), (0, 1), (8, -8)\}$ on all late rows), while the fixed unadjusted Machin evaluation separates $y_8$ from literal $\pi$ via $16^n\pi - H'_n = 16^n(\pi - y_8) + o(1)$.
4. **Euler $e$ sharp mask bound $\lfloor L/2 \rfloor + 1$ (§5):** Independently verified the 4-step injection proof using the $r \in \{1, 2\}$ Spacing Lemma, the explicit sharpness construction attaining $\lfloor L/2 \rfloor + 1$ for every $L \ge 1$ (including $L = 1, 2, 3, 4$), the asymptotic share $1/2$ on $L = J - 1$ interior arrivals normalized by $J$ total jumps, and independent DP confirmation through $L = 20$ (plus sharpness verification through $L = 100$).
5. **Independent script replay & AST audit (§6):** Local `python -I -B` and `python -I -B -O` runs both exited `0` with empty stderr and byte-identical 755-byte stdout whose SHA-256 digests match `w2-ex-pi-ae-astra.md` byte-for-byte. An independent AST walk confirmed zero `ast.Div`, zero `ast.Assert`, zero `float`/`complex` constants or identifiers, strict stdlib imports only, nonnegative integer `**` exponents only, and 3-argument modular `pow` only. Independent Gauss–Legendre $\pi$, exact BBP, and prime-incidence cross-checks reproduce every printed statistic.
6. **Evidence-label discipline & host-name hygiene:** Strict separation of `Kernel-verified`, `Paper proof`, `Paper proof using External input`, `External input` (`published` vs. `preprint`), `Conditional`, `Finite certificate`, and `Open` is maintained throughout. No private host name leaks into any public-facing recommendation (no public-facing recommendation section appears in the note; internal replay mentions of `Hail` are noted as a promotion-hygiene Nit).

---

## 2. Detailed Independent Audit by Target

### Target 1: Machin crossing $\implies$ confirmed residue `8`, Zeilberger–Zudilin $M$, and full $1/\log M$ coefficient (§§1–2)

1. **Elementary identities & BBP tail (`w2-ex-pi-ae-astra.md:9-11`):**
   - Expanding $c_j$ around $1/(8j+4)$ gives
     $$c_j = \frac{4\cdot 3}{(8j+1)(8j+4)} + \frac{1}{(8j+4)(8j+5)} + \frac{2}{(8j+4)(8j+6)},$$
     proving $c_j > 0$ for $j \ge 0$ and $c_j < 15/(64 j^2)$ for $j \ge 1$ (numerator gaps sum to $12 + 1 + 2 = 15$), hence $0 < \tau_n = \sum_{j=n+1}^\infty 16^{n-j}c_j < \frac{15}{64(n+1)^2}\cdot\frac{1}{15} = \frac{1}{64(n+1)^2} = \beta_n$ for all $n \ge 0$.
   - Differentiating $F(x) = 2\log\big((2-x^2)/(x^2-2x+2)\big) + 4\arctan(x-1)$ yields
     $$F'(x) = \frac{16(1-x)}{(2-x^2)(x^2-2x+2)} = \frac{16(1-x)(2+x^2)(x^2+2x+2)}{16 - x^8} = \frac{4 - 2x^3 - x^4 - x^5}{1 - x^8/16}$$
     identically, smooth on $[0, 1]$ with $F(1) - F(0) = 0 - (-\pi) = \pi$. Machin's identity follows from $\tan(2a) = 5/12$, $\tan(4a) = 120/119$ ($4a \in (\pi/4, \pi/2)$), and $\tan(4a - \pi/4) = 1/239$.
   - With $[x] = \lfloor x + 1/2 \rfloor$ (so $x - [x] \in [-1/2, 1/2)$), $e_n = (H_n - r_n) + \tau_n \in (-1/2, 1/2 + \beta_n)$, giving $|e_n| < 1/2 + \beta_n$. Since $0 < \tau_n < \beta_n \le 1/64 < 1$, $\chi_n = m_n - r_n \in \{0, 1\}$ for all $n \ge 0$. For $n \ge 1$, $0 < c_n < 15/64 < 1/2$ gives $|d_n| = |16(H_{n-1}-r_{n-1}) - (H_n-r_n) + c_n| < 8 + 1/2 + 15/64 < 9$, so $d_n \in [-8, 8]$, and similarly $g_n \in [-8, 8]$. Hence for every $n \ge 1$ and every $h \in \mathcal{H} = \{-7, \dots, 7\}$, $r_n \equiv h \pmod{16} \iff d_n = h$, validating $C(I) = \#\{n \in I : d_n \ne 0\}$, $W \le U \le C$, and $W \le L \le C$.

2. **Crossing arithmetic, endpoint ties, and next-row confirmation (`w2-ex-pi-ae-astra.md:26`):**
   - Under $[x] = \lfloor x + 1/2 \rfloor$, $\chi_n = 1$ holds if and only if $H_n < k + 1/2 \le 16^n\pi = H_n + \tau_n$ for some $k \in \mathbb{Z}$, i.e., $16^n\pi = k + 1/2 + u$ with $0 \le u < \tau_n$. Both endpoints are exact: at $u = 0$, $[k+1/2] = k+1$ while $H_n = k+1/2-\tau_n \implies [H_n] = k$ ($\chi_n = 1$); at $u = \tau_n$, $H_n = k+1/2 \implies [H_n] = k+1 = m_n$ ($\chi_n = 0$). (For irrational $\pi$, $u = 0$ cannot occur anyway.)
   - At the very next row $n + 1$:
     $$16^{n+1}\pi = 16k + 8 + 16u, \qquad 0 \le 16u < 16\beta_n = \frac{1}{4(n+1)^2} \le \frac{1}{4}.$$
     Since $16^{n+1}\pi \in [16k + 8, 16k + 8 + 1/4)$, it clears the nearest half-integers $16k + 7.5$ and $16k + 8.5$ by $\ge 1/2$ and $> 1/4$ respectively, so $m_{n+1} = [16^{n+1}\pi] = 16k + 8$ unambiguously (and any Machin enclosure of width $\le 1/4$ certifies $m_{n+1}$; in the verifier `scale = 16**1024` encloses $16^n\pi$ to $O(16^{-832})$ and enforces `nearest(low) == nearest(high)`).
   - For the BBP head at $n + 1$, $0 < \tau_{n+1} < \beta_{n+1} = \frac{1}{64(n+2)^2} \le \frac{1}{256}$, so
     $$H_{n+1} = 16^{n+1}\pi - \tau_{n+1} \in \left(16k + 8 - \frac{1}{256},\ 16k + 8 + \frac{1}{4}\right) \subset \left[16k + 8 - \frac{1}{2},\ 16k + 8 + \frac{1}{2}\right),$$
     forcing $r_{n+1} = [H_{n+1}] = 16k + 8 = m_{n+1}$.
   - Hence $\chi_{n+1} = 0$, $r_{n+1} = m_{n+1} \equiv 8 \pmod{16}$, $d_{n+1} = +8$, and $g_{n+1} = -8$. Because $8 \notin \mathcal{H} \bmod 16$, row $n + 1$ is a **confirmed $h$-escape** for every $h \in \mathcal{H}$.

3. **One-row localization of quiet intervals and Eq. (1) (`w2-ex-pi-ae-astra.md:26,30-38`):**
   - Suppose $(s, t] \cap \mathbb{Z}$ ($s \ge 0, t > s$) has $U_h((s, t]) = 0$. No $n \in \{s+1, \dots, t-1\}$ can cross, since its successor $n + 1 \in (s, t]$ would be a confirmed $h$-escape. Thus $r_n = m_n$ for all $n \in \{s+1, \dots, t-1\}$; since none is a confirmed $h$-escape, $r_n \equiv h \pmod{16}$, hence $d_n = h$ for all $n \in \{s+1, \dots, t-1\}$.
   - Iterating $16 e_{n-1} - e_n = d_n = h$ gives $e_{n-1} - h/15 = \frac{1}{16}(e_n - h/15)$ for $n = s+1, \dots, u$ (with $u = t - 1 \ge s$, including the vacuous $u = s$ case), yielding
     $$\pi - \frac{15 r_s + h}{15\cdot 16^s} = 16^{-u}\left(e_u - \frac{h}{15}\right), \qquad \left|e_u - \frac{h}{15}\right| \le \frac{1}{2} + \frac{1}{64} + \frac{7}{15} = \frac{943}{960} < 1.$$
     Crucially, this uses **no** non-crossing assumption at $s$ or $u$ because $|e_n| < 1/2 + \beta_n \le 1/2 + 1/64$ holds unconditionally even at a crossing. Thus confirmation costs **at most one row** (the final row $t$), shifting the additive constant by $+1$ rather than halving the logarithmic slope.

4. **Zeilberger–Zudilin constant $M$ and exact $1/\log M$ wait-to-count iteration (`w2-ex-pi-ae-astra.md:40-54`):**
   - Verified against Zeilberger–Zudilin (*Moscow J. Combin. Number Theory* 9 (2020), 407–419, p. 13): $B = 11.613890045331\ldots$, $-A = -1.90291648559998\ldots$, and $M = 1 + B/A = 7.10320533413700172750577342281\ldots < u = 7.103205334138$. Independent 50-digit `Decimal` evaluation confirms $10^6/\log M \in (510061.95711423, 510061.95711428) \subset [510061, 510062)$, $10^6/(2\log M) \in [255030, 255031)$, and $10^6/(\log b\,\log M)$ in $[735863, 735864), [464278, 464279), [221517, 221518), [183965, 183966)$ for $b = 2, 3, 10, 16$.
   - For any $\nu > M$, reduction of $p/Q_s$ only strengthens $|\pi - p'/q'| > (q')^{-\nu} \ge Q_s^{-\nu}$ when $q' \ge q_0(\nu)$, while irrationality of $\pi$ gives a positive floor over $q' < q_0(\nu)$ absorbed once $Q_s$ is large. Thus $|\pi - p/Q_s| \ge c Q_s^{-\nu}$ holds for $s \ge s_1(\nu)$ (even with $c = 1$).
   - A $U_h$-quiet $(s, t]$ with $s \ge s_1$ satisfies $c(15\cdot 16^s)^{-\nu} < 16^{-(t-1)}$, i.e., $t - 1 < \nu s + \nu\log_{16}15 - \log_{16}c$. Absorbing early starts $0 \le s < s_1$ via a witness in $(s_1, \nu s_1 + B_1]$ produces an **$h$-independent** constant $B \ge 1$ such that every $s \ge 0$ has a confirmed $h$-escape in the half-open interval $(s, \nu s + B]$.
   - Iterating $w_0 = s_0$, $w_j \in (w_{j-1}, \nu w_{j-1} + B]$ guarantees $w_0 < w_1 < \dots < w_j$ with **zero** extra $+1$ slack per step (because the interval is open on the left and Eq. (1) permits starting at a witness row $s = w_{j-1}$). Exact induction yields $w_j \le \nu^j(s_0 + B/(\nu-1)) - B/(\nu-1) < \nu^j(s_0 + B/(\nu-1))$ (valid since $B \ge 1 > 0$). Setting $s_0 = 0$ gives $U_h([1, N]) \ge \frac{\log N}{\log\nu} - O_{\nu,c,\pi}(1)$ uniformly in $h$, hence Eq. (2) for $W_N$, and Eq. (3) for all four counts $C, U, L, W$ with full coefficient $1/\log M$ as $\nu \downarrow M$.
   - For the finite-$k$ proportional-window bound on line 54 ($M^k < 1+\eta$, $M < \nu < (1+\eta)^{1/k}$), starting at $s_0 = \lceil T \rceil - 1 < T$ forces $w_1 \ge \lceil T \rceil \ge T$ and $w_k \le \nu^k T + \frac{\nu^k - 1}{\nu - 1}B \le (1+\eta)T$ for all real $T \ge \max\!\big(1, \frac{(\nu^k - 1)B}{(\nu - 1)(1 + \eta - \nu^k)}\big)$. **Verified.**

---

### Target 2: With-Yu proportional-window divergence & quantifier audit (§2)

1. **External input pin (`w2-ex-pi-ae-astra.md:56`):**
   - Yu v3 Theorem 1.2 (`PiPower.prime_support_bound`) with $S = \{2, 3, 5\}$ applies directly to $Q_s = 15\cdot 16^s = 2^{4s}\cdot 3\cdot 5$ (all numerators $p \in \mathbb{Z}$, unreduced presentations allowed), yielding $|\pi - p/Q_s| > Q_s^{-(1+\varepsilon)}$ for all sufficiently large $s$ and every fixed $\varepsilon > 0$. For $h = 0$, Eq. (1) reduces to denominator $16^s$, where `PiPower.power_bound` at $b = 16$ suffices.
   - Both quoted Hail log SHA-256 digests (`0538a9f2...` for `yu-axioms.log`, `e159814e...` for `yu-leanchecker.log`) match Track A (`w1-a-allradix-logpi-sol.md:232`) and its independent neon audit (`r1-a-allradix-review-neon.md:94-95`) verbatim.

2. **Exact quantifier chain (`w2-ex-pi-ae-astra.md:58`):**
   - *Prefixes:* $\forall K > 0$, choose fixed $\nu > 1$ with $1/\log\nu > K$ $\implies$ Yu yields $s_1(\nu)$ and hence an $h$-independent $C_0(\nu, \pi)$ with $U_h([1, N]) \ge \frac{\log N}{\log\nu} - C_0(\nu, \pi)$ for all $N \ge 1, h \in \mathcal{H}$ $\implies W_N = \min_{h\in\mathcal{H}} U_h([1, N]) > K\log N$ for all $N \ge N_0(K)$.
   - *Proportional windows:* $\forall \eta > 0,\ \forall k \in \mathbb{N}_{\ge 1}$, choose fixed $\nu \in (1, (1+\eta)^{1/k})$ $\implies$ Yu yields a single $h$-independent wait constant $B = B(\nu, \pi) \ge 1$ $\implies$ set $T_0(\eta, k) = \max\!\big(1, \frac{(\nu^k - 1)B}{(\nu - 1)(1 + \eta - \nu^k)}\big)$. For **every real** $T \ge T_0(\eta, k)$ and **every** $h \in \mathcal{H}$, iterating $k$ times from $s_0 = \lceil T \rceil - 1$ places $k$ distinct confirmed $h$-escapes inside $I_T = [T, (1+\eta)T] \cap \mathbb{Z}$. Hence $W(I_T) = \min_{h\in\mathcal{H}} U_h(I_T) \ge k$ for all real $T \ge T_0(\eta, k)$.
   - *Skeptical edge-case checks:*
     - **Window-varying or tied modal symbols:** Because $U_h(I_T) \ge k$ holds simultaneously for **all 15** symbols $h \in \mathcal{H}$ with the same $T_0(\eta, k)$, choosing the modal symbol independently on each window $I_T$ — or having multi-way ties, or different minimizers for $L(I_T)$ and $W(I_T)$ — cannot evade the bound $C(I_T), U(I_T), L(I_T), W(I_T) \ge W(I_T) \ge k$.
     - **Quiet runs avoiding crossings:** If a $U_h$-quiet run $(s, t]$ avoids crossings entirely (including at $t$), then $d_{s+1} = \dots = d_t = h$, so Eq. (1) holds through $t$ rather than $t - 1$, giving an even sharper approximation error $< 16^{-t} < 16^{-(t-1)}$ and therefore a strictly shorter quiet run. Thus avoiding crossings only helps the bound.
     - **No hidden uniformity:** $T_0(\eta, k)$ depends on fixed $\eta > 0$ and $k$, and no uniformity as $\eta \downarrow 0$ is claimed. **Verified.**

---

### Target 3: Sparse $y_8$ barrier (§4)

We independently audited all four required properties of $y_8 = 3 + 8(y - 3) = 8y - 21$ (and §3's positive-density equivalences Eq. (5) that it obstructs):

- **Property (a) — All-radix normalized gap divergence $F_b(N; y_8) \to +\infty$ (`w2-ex-pi-ae-astra.md:94-100`):**
  - On shell $[2^j, 2^{j+1})$ ($j \ge 4$), $k_j = \max(1, \min(j, \lfloor \sqrt{G(2^{\lfloor j/2 \rfloor})} \rfloor))$ satisfies $k_j \to \infty$ and $k_j \le j$, so each cell has length $L \ge \lfloor 2^j/j \rfloor \ge 4$ and middle-half size $\ge 2$ (and $\gg n/\log n \ge \sqrt{n}$ at scale $n$).
  - Conditioning on all cells outside the $k(n) \to \infty$ complete cells in $(n, \lfloor(1+\epsilon/2)n\rfloor]$ fixes the tail beyond $M = \lfloor(1+\epsilon/2)n\rfloor$, so varying the free cells moves $y$ inside a translate of $[0, 16^{-n}/15]$ on a grid separated by exact nonzero integer multiples of $16^{-M}$. Each $S$-smooth $q \in [16^n, 16^{n+1})$ admits at most $2$ numerators $p$ within $q^{-1-\epsilon}$, each capturing at most one choice vector eventually ($2\cdot 16^{-(1+\epsilon)n} < 16^{-M}$), with conditional probability $\le n^{-k(n)/2}$; multiplying by $O_S((n+1)^{|S|})$ smooth denominators is summable.
  - For unrestricted $q \in [16^n, 16^{n+1})$, free cells in $[2n+3, \lfloor(2+\epsilon/2)n\rfloor]$ confine $y$ to width $\le 16^{-(2n+2)}/15$; enlarging by $16^{-(2+\epsilon)n}$ on each side yields total width $< 16^{-(2n+2)}$ eventually, admitting at most one distinct rational in the entire shell by Farey spacing $1/(q_1 q_2) > 16^{-(2n+2)}$, hence probability $\le n^{-k'(n)/2}$ summable over $n$. Countable intersection over finite $S$, rational $\epsilon \in (0,1)$, and $\mathbb{R} \setminus \overline{\mathbb{Q}}$ (product measure is nonatomic) yields transcendental $y$ with $\mu(y) = 2$ and every finite-$S$ smooth bound.
  - Affine transfer $|y_8 - p/q| = 8|y - (p + 21q)/(8q)|$ (adjoining $2$ to $S$ and halving $\epsilon$) preserves all fixed-$S$ smooth bounds and $\mu(y_8) = 2$. Applying §3's hit recurrence with $Q = (b-1)b^p$ and Phase 56's kernel-verified `tendsto_radix_gap_of_all_waits` (`Phase56ClassicalRecurrence.lean:1181`) gives $F_b(N; y_8) \to +\infty$ for **every** fixed integer $b \ge 2$. **Verified.**
- **Property (b) — Superlogarithmic prefix and proportional-window divergence of $C, U, L, W$ (`w2-ex-pi-ae-astra.md:102-104`):**
  - The BA-269 packet splice preserves $E_n$ at every row and all single-slot principal parts for $3n < p \le 4n$, altering $O(\log N)$ entries, with packet error $|16^n(y_8-\pi) - V_n| \le \frac{16^{a/2}}{2\exp((3/2-o(1))a)} = O(\exp(-cn))$ (exponential margin $\frac{3}{2} - 2\log 2 \approx 0.1137 > 0$). Thus $\tau'_n = 16^n y_8 - H'_n = \tau_n + O(\exp(-cn)) \asymp (n+1)^{-2}$ eventually (using $\tau_n > 16^{-1}c_{n+1} > \frac{1}{192(n+1)^2}$).
  - Middle-half placement ensures consecutive spike gaps $t' - t \gg t/\log t$ (including across shell boundaries), so $\{16^{t-1}y_8\} = 1/2 + \eta_t$ with $0 < \eta_t = o(t^{-A}) < \tau'_{t-1}$ eventually, while $\{16^n y_8\} \le 1/30$ at all other late rows. Hence eventually $r'_n = [H'_n] = \lfloor 16^n y_8 \rfloor$ and $m'_n = [16^n y_8] = r'_n + \mathbf{1}_{n+1 \in \mathcal{P}}$, so each late spike $t$ gives $(d'_{t-1}, g'_{t-1}) = (0, 1)$, $(d'_t, g'_t) = (8, -8)$, and $(0, 0)$ elsewhere.
  - Since spike spacing diverges, $h = 0$ is uniquely modal on long prefixes and late proportional windows, so up to bounded initial/endpoint terms all four counts $C, U, L, W$ equal the spike count, which satisfies $A_N/\log N \to \infty$, $A_N = o(G(N)\log N)$, $A(I_T) \to \infty$, and $A(I_T) = o_\eta(G(T))$ (the delayed argument $2^{\lfloor j/2 \rfloor} \le T$ holds for all shells meeting $I_T$ once $T \ge 1 + \eta$). **Verified.**
- **Property (c) — $D_N(y_8; 2) \to 1$ and $D_N(y_8; 16) \to 1$ (`w2-ex-pi-ae-astra.md:104`):**
  - Because $8\cdot 16^{-t} = 2^{-(4t - 3)}$, base-16 spikes lie at $t$ and base-2 spikes (single `1` bits) lie at **$4t - 3$**. Taking $k = \lceil \log_b N \rceil$ ($b \in \{2, 16\}$) and using the $O((\log N)^2)$ spike count through $N + k$ (from $k_j \le j$), at most $k\cdot O((\log N)^2) = O((\log N)^3)$ shifts in $[0, N)$ see a spike in their next $k$ digits; the rest lie in $[0, b^{-k})$ of length $\le 1/N$. Hence $1 - D_N(y_8; b) = O((\log N)^3/N) \to 0$, proving $D_N(y_8; 2) \to 1$ and $D_N(y_8; 16) \to 1$. **Verified.**
- **Property (d) — Disappearance of agreeing nonzero signed increments & unadjusted Machin separation (`w2-ex-pi-ae-astra.md:104-108`):**
  - On all late rows, $(d'_n, g'_n) \in \{(0, 0), (0, 1), (8, -8)\}$, so $d'_n = g'_n \ne 0$ never occurs eventually.
  - Meanwhile, the fixed unadjusted Machin formula evaluates $\pi$, giving $16^n\pi - H'_n = 16^n(\pi - y_8) + o(1)$, which diverges in magnitude and leaves $(0, \beta_n)$ for all large $n$ since $y_8 \ne \pi$.
  - In §6's finite certificate (`w2-ex-pi-ae-astra.md:125-127`), setting $G = 1$ on $x \le 16$ gives $k_j = 1$ for $j = 4, \dots, 9$ ($\lfloor 9/2 \rfloor = 4$), and placing spikes at $26, 48, 96, 192, 384, 768$ defines a positive-probability cylinder (meeting the probability-one event of §4) with tail $\le 8/(15\cdot 16^{1023})$; independent inspection confirmed all 6 splice entries $[24, 36, 54, 81, 121, 181]$, the transient unwrapped jump $d_{24} \equiv 0 \pmod{16}$ with $|d_{24}| > 8$ causing `(27, 4, 28, 4, 0)` on `1..192`, exact stabilized pairs `{(0, 0), (0, 1), (8, -8)}` giving `(4, 4, 4, 4, 0)` on `25..192`, and all 169 unadjusted Machin tail vetoes on `24..192`. **Verified.**

*(Also verified in §3: Eq. (4) via `Phase56ClassicalRecurrence.lean:1089,1181`, the factor-4 binary/hexadecimal unit conversion on line 72, Eq. (5) including $L_N \le 2W_N + 1$, the exact equivalence $d_n = g_n \iff \chi_{n-1} = \chi_n = 0$, the $O(T/\log T)$ dyadic crossing bound, and uniform $o(N)$ deletion invariance in $h$ on line 90.)*

---

### Target 4: Euler $e$ sharp mask bound $\lfloor L/2 \rfloor + 1$ (§5)

1. **Upper bound (`w2-ex-pi-ae-astra.md:114-116`):**
   - Index interior arrivals by $\{1, \dots, L\}$ ($L \ge 1$) with exterior neighbors $\{0, L+1\}$ and edges $e_i = (i \to i+1)$ ($0 \le i \le L$). Let $\mathcal{M} \subseteq \{1, \dots, L\}$ be the set of marked arrivals (covered and incident to at least one flagged edge), with $|\mathcal{M}| = m$.
   - Map each $i \in \mathcal{M}$ across one incident flagged edge to $\phi(i) \in \{i-1, i+1\} \subseteq \{0, 1, \dots, L+1\}$.
   - If $\phi(i) \in \mathcal{M}$, then $i$ and $\phi(i)$ are two covered vertices in $\{1, \dots, L\}$ at distance $r = 1$ joined by a flagged edge, forbidden by $r = 1$. Hence $\phi(\mathcal{M}) \subseteq (\{1, \dots, L\} \setminus \mathcal{M}) \cup \{0, L+1\}$, a disjoint union of size $(L - m) + 2$.
   - If $i_1 < i_2$ in $\mathcal{M}$ satisfy $\phi(i_1) = \phi(i_2) = y$, then necessarily $y = i_1 + 1 \in \{2, \dots, L-1\}$, $i_2 = i_1 + 2$, and both edges $e_{i_1}, e_{i_1+1}$ are flagged, placing two covered vertices at distance $r = 2$ joined entirely by flagged edges — forbidden by $r = 2$. Hence $\phi$ is injective.
   - Therefore $m \le (L - m) + 2 \implies 2m \le L + 2 \implies m \le \lfloor L/2 \rfloor + 1$ for every $L \ge 1$.
2. **Sharpness & edge cases $L = 1, 2, 3, 4$ (`w2-ex-pi-ae-astra.md:117`):**
   - Cover $C = \{1\} \cup \{2k : 1 \le k \le \lfloor L/2 \rfloor\}$ (size $\lfloor L/2 \rfloor + 1$) and flag $e_{2k}$ for every even $2k \in [0, L]$.
   - Arrival $1$ is incident to flagged $e_0$, and each even $2k \in C$ is incident to flagged $e_{2k}$, so every vertex in $C$ is marked.
   - No flagged edge connects two vertices of $C$ ($e_0$ meets exterior $0$, and for $k \ge 1$, $2k+1 \ge 3$ is odd and not in $C$), so $r = 1$ holds. No two consecutive edges are flagged (only even indices are flagged), so $r = 2$ holds vacuously.
   - Explicit edge-case verification:
     - $L = 1$: $C = \{1\}$, flagged $\{e_0\}$ $\implies m = 1 = \lfloor 1/2 \rfloor + 1$.
     - $L = 2$: $C = \{1, 2\}$, flagged $\{e_0, e_2\}$ $\implies m = 2 = \lfloor 2/2 \rfloor + 1$.
     - $L = 3$: $C = \{1, 2\}$, flagged $\{e_0, e_2\}$ $\implies m = 2 = \lfloor 3/2 \rfloor + 1$.
     - $L = 4$: $C = \{1, 2, 4\}$, flagged $\{e_0, e_2, e_4\}$ $\implies m = 3 = \lfloor 4/2 \rfloor + 1$.
   - Independent dynamic programming confirmed maxima $\lfloor L/2 \rfloor + 1$ for all $L = 1, \dots, 20$, and independent checking verified the Step 4 construction for all $L = 1, \dots, 100$.
3. **Asymptotic share $1/2$ & script bit-mask verification (`w2-ex-pi-ae-astra.md:119,129`, `scripts/phase60_w2_ex_pi_ae_astra.py:215-233`):**
   - In Track E's greedy chain (`w1-e-direct-pie-astra.md:130,163`), $p_0 = \lceil (\log N)^2 \rceil \to \infty$ as $N \to \infty$, so for all sufficiently large horizons $N$ the $r \in \{1, 2\}$ Spacing Lemma holds across all $L = J - 1$ interior arrivals simultaneously, yielding $m/J \le (\lfloor(J-1)/2\rfloor + 1)/J \le 1/2 + 1/(2J) \to 1/2$ (and likewise for actual exceptional flags $E \implies F$).
   - Bit-level verification of `euler_masks()` confirmed exact zero-based encoding of incoming/outgoing edges (`out = flags >> 1`, `either = (flags | out) & mask`), boundary-safe $r = 1$ and $r = 2$ filters (`covered & (covered >> 1) & out` and `covered & (covered >> 2) & two_edges`), and exact total $\sum_{L=1}^{10} 2^L \cdot 2^{L+1} = 2{,}796{,}200$. **Verified.**

---

### Target 5: Independent Script Replay, AST Audit & Arithmetic Cross-Check (§6)

#### 5.1. Independent AST Audit

An independent Python AST walk over `scripts/phase60_w2_ex_pi_ae_astra.py` (10,476 bytes, pure LF) confirmed:
- **Imports (strict stdlib exact-arithmetic allowlist):** `ast`, `sys`, `fractions.Fraction as F`, `math.{isqrt, lcm, prod}`, `pathlib.Path`. Zero float-returning `math`/`cmath`/`decimal`/`statistics` imports; zero dynamic execution (`eval`, `exec`, `compile`, `__import__`).
- **Forbidden nodes & names:** `0` `ast.Div` nodes (covering `/` and `/=`), `0` `ast.Assert` nodes, `0` `float`/`complex` `ast.Constant` literals, `0` `float`/`complex` identifiers in `ast.Name`, `ast.Attribute`, or `ast.alias`.
- **Exponentiation & modular inverse:** All 16 `ast.Pow` (`**`) operations have nonnegative integer exponents (`int`/`Fraction` closed); the sole `pow(...)` call (line 68: `pow(den, -1, 16)`) is the 3-argument integer modular inverse.
- **Exact arithmetic helpers audited line-by-line:** `nearest` (`(2*p+q)//(2*q) = floor(x + 1/2)`), `atan_box` (exact outward alternating-series remainder $\pm 1$ according to parity of stopping index $j$), `machin_box`, `check_residue` (exact centered residue mod odd `den`), `check_waits` (exact $15 r_e + h = 16^{e-s}(15 r_s + h)$ plus successor crossing check), and `log_small`/`log_box`/`reciprocal_bucket` (18-term positive $\operatorname{atanh}$ series + exact geometric tail bound).

#### 5.2. Local Dual-Mode Replay & Digest Parity

Executed locally on Windows 11 (`Windows-11-10.0.26300-SP0`, CPython `3.13.13`, AMD64):

```sh
python -I -B scripts/phase60_w2_ex_pi_ae_astra.py
python -I -B -O scripts/phase60_w2_ex_pi_ae_astra.py
```

| Artifact / Stream | Independent Replay Result | Note (`w2-ex-pi-ae-astra.md:140-142`) | Match |
| --- | --- | --- | --- |
| Script size (pure LF) | 10,476 bytes | 10,476 bytes | Exact |
| Script SHA-256 (before & after) | `05dc1bf4630a9311fe036286897ee12faafb6a2676aae5a7923ad1ec4d853bd4` | `05dc1bf4630a9311fe036286897ee12faafb6a2676aae5a7923ad1ec4d853bd4` | Exact |
| Exit codes (`-I -B` / `-I -B -O`) | `0` / `0` | `0` / `0` | Exact |
| Stdout byte-identical (`-I -B` vs `-I -B -O`) | Yes (755 bytes) | Yes (755 bytes) | Exact |
| Stdout SHA-256 | `a1dc3b93abb8ef0f73ff6b5df4bd5e487249faba6905cbe55d2e124a9f434eb4` | `a1dc3b93abb8ef0f73ff6b5df4bd5e487249faba6905cbe55d2e124a9f434eb4` | Exact |
| Stderr (`-I -B` / `-I -B -O`) | Empty (0 bytes) / Empty (0 bytes) | Empty (0 bytes) | Exact |
| Stderr SHA-256 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Exact |

An independent script using Gauss–Legendre $\pi$ (300-digit `Decimal`, independent of Machin), exact BBP `Fraction` heads, and standalone prime counting confirmed all 8 literal $\pi$ tuples on $N \in \{32, 64, 128, 192\}$ for `first` $\in \{1, 25\}$, `0` literal crossings on $0 \dots 192$, `12` residue-8 rows yielding `180` quiet-word checks, `2,951` prime incidences in $\bigcup_{24 \le n \le 192}(3n, 4n]$, and `169` vetoed rows `24..192`.

---

### Target 6: Evidence-Label Discipline, Provenance & Private Host Name Audit

- **Evidence labels verified:**
  - `Paper proof`: lines 3, 30, 49 (`without December preprints`), 58 (`with Yu`), 64, 70 (`Paper proof using External input`), 74, 94, 112 (`using Track E's spacing lemma`).
  - `External input`: cleanly separated into `External input, published` (Zeilberger–Zudilin 2020, line 47) and `External input, preprint` (Yu v3, line 56).
  - `Conditional`: line 40 (general Diophantine-to-$W_N$ implication, Eq. (2)).
  - `Kernel-verified`: line 70, restricted strictly to the Phase 56 Lean theorems (`NormalityChecker/Phase56ClassicalRecurrence.lean#L1089` and `#L1181`), never applied to the $\pi$ instantiations.
  - `Finite certificate`: line 123 (§6), explicitly scoped on line 129 (`The infinite approximation estimates come from the external theorems.`).
  - `Open`: line 108 (positive upper densities in Eq. (5) for literal $\pi$ under either Diophantine input) and line 119 (attainment on Euler's actual chain).
  - Peer-review caveat: line 144 explicitly states `The paper arguments received author self-review. The cited Wave I audit was a cross-provider AI review. Cross-provider review is not independent human peer review.`
- **Links & git hashes:** Both commit SHAs (`3d2f23779f8f7aca95a7f16a57007949ee0d33fb`, `28da3c13618aadf70d8c002d9a2c02e8aaaef29e`) resolve to valid git commits, and all 12 local links (including every Markdown heading anchor and Lean line anchor `#L1089`, `#L1181`) resolve to existing files and exact targets.
- **Private host name check:** `scripts/phase60_w2_ex_pi_ae_astra.py` contains zero host/machine/user names. `notes/phase60/w2-ex-pi-ae-astra.md` contains no public-facing recommendation section (no README/registry/manuscript draft), zero SSH addresses/IPs/FQDNs, and zero local filesystem paths. The internal build-server alias `Hail` appears only in internal replay provenance lines (5, 56, 138), consistent with `notes/phase60/` internal notes (see Nit 3 for public-promotion hygiene).

---

## 3. Classified Findings

### Critical
None.

### Major
None.

### Minor
None.

### Nit

1. **[Nit] Abstract lead-in evidence tag (`notes/phase60/w2-ex-pi-ae-astra.md:3`):**
   - Line 3 opens with `**Paper proof.**` while naming both Zeilberger–Zudilin's published upper bound and Yu's fixed-prime-support bound in prose. This complies with `docs/research-objectives.md` Rule 4, and §§2–3 already enforce strict separation (`External input, published` vs. `External input, preprint`, and `Paper proof using External input` at line 70). Changing line 3's lead-in to `**Paper proof using External input.**` (and noting Yu's preprint status inline) would make the abstract tag match §§2–3's explicitness.
2. **[Nit] Header cross-reference omits Track E §5 (`notes/phase60/w2-ex-pi-ae-astra.md:5`):**
   - Line 5 links `[Track E, §§1–3](w1-e-direct-pie-astra.md)`, while §5 of this note also relies on Track E §5 (which is linked directly at line 112). Updating line 5 to `§§1–3, §5` would make the header reference list complete.
3. **[Nit] Internal server name `Hail` on provenance lines (`notes/phase60/w2-ex-pi-ae-astra.md:5,56,138`):**
   - No private host name leaks into any public-facing recommendation (this file contains no public-facing recommendation section and no SSH host/IP/path). As a hygiene reminder for Wave III / promotion, any text from §§2 or 6 later adapted into public-facing files (`README.md`, `docs/`, manuscript) should replace `Hail` with generic platform wording (e.g., `Linux x86-64`).

---

## 4. Final Verdict

**Verdict: `Accept`.**

All six audit targets pass independent skeptical verification with 0 Critical, 0 Major, 0 Minor, and 3 optional Nits. The confirmed hexadecimal escape localization (full $1/\log M$ coefficient without factor-two loss), the uniform-in-$h$ with-Yu proportional-window divergence, the simultaneous all-radix / superlogarithmic / $D_N \to 1$ / zero-agreeing-increment $y_8$ barrier with unadjusted Machin separation, the sharp $\lfloor L/2 \rfloor + 1$ Euler mask bound, and the exact dual-mode finite certificate are all rigorously verified. **Cross-provider AI review is not independent human peer review.**
