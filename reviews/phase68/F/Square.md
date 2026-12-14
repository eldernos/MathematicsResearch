# Phase 68 · Workstream F1 · Euler's Square $E_2^2$ (`BC-29`)

> Research calculations, including unsuccessful routes. Treat ??3?5 as working hypotheses unless explicitly accepted in [the audit](../Reviews/Square.md). Absolute distortion is bounded above by $O(N)$ only. A matching that leaves little length unmatched need not balance the signed lengths. See [the decision ledger](../Claims.md).

**Standalone deliverable for Brief.md (archived separately) §§1–3, 10–12 · Exact verifier: [square.py](square.py)**
**Baseline snapshot:** `2637db3b8255e4ab45e32ef093d5310ae35d345d` (`research/phase-67-recurring-digits`, checked read-only; no later merged commits supersede `BC-29`, `GF-334`, `GF-187`, or `GF-74`)
**Verification status:** `853,501` exact zero-float integer checks passed on `Hail` under both `python3 -I -B` and `python3 -I -B -O` with byte-identical stdout. Cross-model AI review is not independent human peer review.

---

The main issue is the sign of the *length-weighted* preceding gaps. The argument below does not control it. The original unsupported distortion and higher-moment obstruction claims are withdrawn. [The referee](../Reviews/Square.md) reconstructs the accepted identities and lists the exact limits on the pairing, sharpness and grid arguments.

## 1. Baseline Audit at `2637db3b`: `GF-334`, `GF-187`, and `GF-74`

Read-only inspection at commit `2637db3b8255e4ab45e32ef093d5310ae35d345d` confirms the exact scope of the three baseline results:

- **[GF-334](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/notes/phase44/w1-general-discovery-sol.md#L106-L125) (completed-tail and preceding-gap reduction).**
  **Paper proof.** For any series $X = \sum_{n \ge 0} a_n 2^{-n}$ with polynomially bounded integer coefficients, support count $S_N = o(N)$, cumulative mass $A_N = \sum_{n \le N} |a_n|$ obeying $S_N \log(2 + A_{2N}/S_N) = o(N)$, and final gap meeting $N$ of length $o(N)$, trimming $O(\log(2 + |T_m|))$ right-end shifts per gap reduces constant-word frequencies to the signs of completed tails $T_m = \sum_{j \ge 0} a_{m+j} 2^{-j}$ weighted by preceding gap lengths.
  **External input.** Specializing to $E_2^2$ uses Serre's weight-one CM eigenform identification $a(m) = [q^{12m+1}]\eta(12\tau)^2$ ([Serre 1985](https://doi.org/10.1017/S0017089500006194)), Wirsing's support asymptotic $S(N) \sim C_\eta N (\log N)^{-3/4}$, and the Matomäki–Radziwiłł short-interval gap-moment bound $\sum_{0 < m_i \le N} g_i^\gamma \ll_\gamma N \rho_N^{1-\gamma}$ ($1 < \gamma < 3/2$, `arXiv:2007.04290` Cor. 1.2(ii)) via [GF-29](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/notes/phase23/euler-square-and-higher-order-tower.md) to replace $\operatorname{sgn}(T_{m_i})$ by $s(m_i) = \operatorname{sgn}(a(m_i))$ and reduce binary simple normality to $\lim_{T \to \infty} \limsup_{N \to \infty} \bigl|\int_0^T S(N)^{-1} \sum_{0 < m_i \le N} s(m_i)\mathbf 1_{g_i > u / \rho_N}\,du\bigr| = 0$.
- **[GF-187](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/notes/phase36/w1-cap2-reciprocal-sol.md#L45-L61) (single-cutoff overshoot equivalence).**
  **Paper proof.** Given the external gap-moment bound above, a positive lower limiting overshoot $\liminf_N N^{-1}\sum_{m_i \le N,\, s(m_i)=\sigma} (g_i - H)_+ > 0$ above $H = \lfloor (K \rho_N)^{-1}\rfloor$ for a prescribed sign $\sigma \in \{+, -\}$ holds if and only if there exists a single rational cutoff $u > 1/K$ with $\liminf_N V_{\sigma,N}(u) > 0$, where $V_{\sigma,N}(u) = S(N)^{-1}\#\{0 < m_i \le N : s(m_i) = \sigma,\ \rho_N g_i > u\}$. Simple normality of $E_2^2$ would require positive overshoot for both signs.
  **Finite certificate.** Re-verified verbatim in [square.py](square.py): at $N = 10^6$, $S = 307{,}819$, $H = 1$ at both certified endpoints of $K_{1/2}^\beta$, $W_+ = 500{,}998$, $W_- = 499{,}002$, overshoots $(347{,}057, 345{,}124)$, and $S V_{\pm, 10^6}(1) = (53{,}731, 53{,}459)$.
- **[GF-74](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/notes/phase28/modular-reciprocal-boundaries.md#L29-L155) (unconditional $\beta$-sieve enclosure and Jacobsthal barrier).**
  **External input.** Primary-verified Iwaniec (1980, *Acta Arith.* 36, Thm. 1) at dimension $\kappa = 3/4$, $z = D = X^{1/2 - \varepsilon}$, $s = 1$, combined with Murty–Petersen (2013, Thm. 0.2) / ray-class Siegel–Walfisz and the multiplicative large sieve from [GF-43](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/notes/phase25/euler-square-and-theta-powers.md).
  **Paper proof.** Upgrades the unconditional lower frequency of every constant binary word $d^L$ ($d \in \{0, 1\}$, $L \ge 1$) of $E_2^2$ to $c_* = (4 K_{1/2}^\beta)^{-1}$, extends sharpness of $(4K)^{-1}$ to all $K > 7/4$, and constructs the Jacobsthal doubling-map renewal process attaining $W_+/N \to (4K)^{-1}$ despite vanishing of all four local 2-point sign-pair balances on $(0, (K\rho)^{-1}]$ and local $r$-point vanishing ($r \ge 3$) at diameter $\le (K\rho)^{-1}$.
  **Finite certificate.** Zero-float Boole/Cauchy interval enclosure $K_{1/2}^\beta \in [2.17722061862, 2.17722061865]$ and $c_* \in [0.114825295084, 0.114825295086]$ (bracket consistency and Jacobsthal interval tiling $b_r = a_{r+1}$, width $J_r / 2^{r-1}$, density $1/J_r \le 1$ for $1 \le r \le 30$ re-verified in [square.py](square.py)).

---

## 2. Unweighted versus Gap-Weighted Sign Laws and the Exact Breakdown Point

Let $\omega(k) = k(3k - 1)/2$ ($k \in \mathbb Z$) denote the generalized pentagonal numbers, so $E(q) = \sum_{k \in \mathbb Z} (-1)^k q^{\omega(k)}$. List the nonzero support $U = \{m \ge 0 : a(m) \ne 0\}$ as $0 = m_0 < m_1 < m_2 < \cdots$, with preceding gaps $g_i = m_i - m_{i-1}$ ($i \ge 1$), support count $S(N) = \#\{i \ge 1 : m_i \le N\}$, density $\rho_N = S(N)/N$, sign $s(m) = \operatorname{sgn} a(m) \in \{-1, 0, +1\}$, and shifted series tails $T_j = \sum_{m > j} a(m) 2^{j - m}$, $V_m = a(m) + T_m$.

### Theorem 1.1 (Elementary Quadratic-Form Bijection and Zero-Input Unweighted Raw Bound)

**External input.** Euler's pentagonal number theorem $\prod_{n \ge 1}(1 - q^n) = \sum_{k \in \mathbb Z} (-1)^k q^{k(3k-1)/2}$.

**Paper proof.** For every integer $m \ge 0$, the coefficient $a(m) = [q^m]\prod_{n \ge 1}(1 - q^n)^2$ satisfies the exact lattice representation

$$
a(m) = \sum_{\substack{(u, w) \in \mathbb Z^2 \\ u^2 + 9w^2 = 12m + 1 \\ u \equiv 2 \pmod 3}} (-1)^w,
$$

where $u + w$ is automatically odd. Moreover, with zero analytic inputs, every prefix $N \ge 0$ satisfies

$$
\left|\sum_{0 \le m \le N} a(m)\right| \le \#\{k \in \mathbb Z : \omega(k) \le N\} \le 2 + 2\left\lfloor\sqrt{\frac{2N}{3}}\right\rfloor,
\qquad
\sum_{0 \le m \le N} |a(m)| \le \bigl(\#\{k \in \mathbb Z : \omega(k) \le N\}\bigr)^2 \le \frac{8}{3}N + O(\sqrt N).
$$

*Proof.* For $(k_1, k_2) \in \mathbb Z^2$, note that $12\omega(k) = 6k(3k - 1) = \bigl((6k - 1)^2 - 1\bigr)/2$, so $12\bigl(\omega(k_1) + \omega(k_2)\bigr) + 1 = \bigl((6k_1 - 1)^2 + (6k_2 - 1)^2\bigr)/2$. Setting $u = 3(k_1 + k_2) - 1$ and $w = k_1 - k_2$ gives $u \equiv 2 \pmod 3$, $u^2 + 9w^2 = 12(\omega(k_1) + \omega(k_2)) + 1$, and $(-1)^{k_1 + k_2} = (-1)^w$. Conversely, if $(u, w) \in \mathbb Z^2$ satisfies $u \equiv 2 \pmod 3$ and $u^2 + 9w^2 = 12m + 1$, reducing modulo $4$ forces $u$ and $w$ to have opposite parity; hence $s = (u + 1)/3 \in \mathbb Z$ has the same parity as $w$, so $k_1 = (s + w)/2$ and $k_2 = (s - w)/2$ are integers inverting the map uniquely.

For the raw sum, $\omega(k)$ is strictly increasing for $k \ge 0$ and strictly increasing in $|k|$ for $k \le 0$ ($\omega(-j) = j(3j+1)/2 \ge \frac32 j^2$). Thus for every fixed $k_1$ with $\omega(k_1) \le N$, the set $\{k_2 \in \mathbb Z : \omega(k_2) \le N - \omega(k_1)\}$ is a single interval of consecutive integers $[-K_-, K_+]$, over which $\bigl|\sum_{k_2 = -K_-}^{K_+} (-1)^{k_2}\bigr| \le 1$. Solving $\frac{3k^2 - k}{2} \le N$ gives $-\frac{\sqrt{24N+1}-1}{6} \le k \le \frac{\sqrt{24N+1}+1}{6}$, whose integer count is $1 + \lfloor\frac{\sqrt{24N+1}+1}{6}\rfloor + \lfloor\frac{\sqrt{24N+1}-1}{6}\rfloor \le 2 + 2\lfloor\sqrt{2N/3}\rfloor$ (verified identically for every $0 \le N \le 20{,}000$ in [square.py](square.py)). Squaring the support count gives the $L^1$ bound. $\square$

### Theorem 1.2 (Exact Finite-$N$ Four-Term Digit Decomposition)

**External input.** Transcendence (hence irrationality) of $E_2^2$ (Nesterenko 1996), which ensures $V_m \ne 0$ and $\{2^j E_2^2\} \ne 1/2$ for all $m, j \ge 0$.

**Paper proof.** Let $C_d(N) = \#\{1 \le n \le N : d_n(E_2^2; 2) = d\}$ ($d \in \{0, 1\}$). For every integer $N \ge 1$, write $S = S(N)$ so $m_S \le N < m_{S+1}$, and set $W_\pm(N) = \sum_{1 \le i \le S,\, s(m_i) = \pm 1} g_i$. Then **identically at every finite $N \ge 1$**:

$$
C_0(N) - C_1(N) = \bigl(W_+(N) - W_-(N)\bigr) + \Delta_{\mathrm{flip}}(N) + \Delta_{\mathrm{trim}}(N) + \Delta_{\mathrm{end}}(N),
$$

where:

1. $\Delta_{\mathrm{flip}}(N) := \sum_{i=1}^S \bigl(\operatorname{sgn}(V_{m_i}) - s(m_i)\bigr) g_i$ charges supported indices where $|T_{m_i}| \ge 1$ reverses the series tail sign;
2. $\Delta_{\mathrm{trim}}(N) := \sum_{i=1}^S \sum_{j = m_{i-1}}^{m_i - 1} \bigl((1 - 2 d_{j+1}) - \operatorname{sgn}(V_{m_i})\bigr)$ charges within-gap carry-head positions near each right endpoint $m_i$, satisfying $|\Delta_{\mathrm{trim}}(N)| \le 2 \sum_{i=1}^S \min\bigl(g_i,\, 1 + \lceil\log_2(1 + |V_{m_i}|)\rceil\bigr)$ since for $j < m_i - 1 - \lceil\log_2(1 + |V_{m_i}|)\rceil$ one has $0 < |T_j| = 2^{j - m_i}|V_{m_i}| < 1/2$, forcing $1 - 2 d_{j+1} = \operatorname{sgn}(T_j) = \operatorname{sgn}(V_{m_i})$;
3. $\Delta_{\mathrm{end}}(N) := \sum_{j = m_S}^{N - 1} (1 - 2 d_{j+1})$ charges the uncompleted final gap $[m_S, N)$, satisfying the zero-external-input deterministic bound $|\Delta_{\mathrm{end}}(N)| \le N - m_S < g_{S+1} \le 6\lfloor\sqrt{N/3}\rfloor + 10$ because $m = 3r^2 + r$ has $12m + 1 = (6r + 1)^2 \in 12U + 1$ for every $r \ge 0$ (`GF-29`).

*Proof.* Partition $\{0, 1, \ldots, N - 1\} = \bigsqcup_{i=1}^S [m_{i-1}, m_i) \sqcup [m_S, N)$. On each completed gap $[m_{i-1}, m_i)$, $\sum_{j = m_{i-1}}^{m_i - 1}(1 - 2 d_{j+1}) = s(m_i) g_i + (\operatorname{sgn}(V_{m_i}) - s(m_i)) g_i + \sum_{j = m_{i-1}}^{m_i - 1}((1 - 2 d_{j+1}) - \operatorname{sgn}(V_{m_i}))$. Summing over $1 \le i \le S$ and adding $[m_S, N)$ gives the exact identity. On $[m_{i-1}, m_i)$, $2^j E_2^2 \equiv 2^{j - m_i} V_{m_i} = T_j \pmod 1$; when $0 < T_j < 1/2$, $\{2^j E_2^2\} = T_j < 1/2$ gives $d_{j+1} = 0$, and when $-1/2 < T_j < 0$, $\{2^j E_2^2\} = 1 + T_j > 1/2$ gives $d_{j+1} = 1$, proving the trim bound. For $r = \lfloor\sqrt{N/3}\rfloor$, $m_- = 3r^2 + r$ (or $3(r-1)^2 + (r-1)$ if $3r^2 + r > N$) lies in $U \cap [0, N]$ and the next index $3(r+1)^2 + (r+1) \in U$ exceeds $N$, bounding $g_{S+1} \le (3(r+1)^2 + r + 1) - (3(r-1)^2 + r - 1) = 12r + 2$ (and in fact consecutive values $3t^2 + t$ differ by $6t + 4 \le 6\lfloor\sqrt{N/3}\rfloor + 4 < 6\lfloor\sqrt{N/3}\rfloor + 10$). $\square$

### Theorem 1.3 (Separation of Unweighted Averages and Exact Breakdown Locus)

**External input.** Wirsing's support/sign theorems ($S(N) \sim C_\eta N (\log N)^{-3/4}$, $S_+(N) - S_-(N) = o(S(N))$), the `GF-29` pair sieve, and Matomäki–Radziwiłł's gap moment (`GF-29` eqs. (2)–(4)), which give $\Delta_{\mathrm{flip}}(N) + \Delta_{\mathrm{trim}}(N) + \Delta_{\mathrm{end}}(N) = O_\theta\bigl(N(\log\log N / (\log N)^{3/4})^\theta\bigr)$ for every $0 < \theta < 1/3$.

**Paper proof.** There are three distinct sign averages on $[0, N]$, and unweighted averages fail to control $C_0(N) - C_1(N)$ at a precise algebraic threshold:

1. **Three-tier hierarchy:**
   - *Raw multiplicity sum:* $N^{-1}\sum_{0 \le m \le N} a(m) = O(N^{-1/2}) \to 0$ (Theorem 1.1, zero external inputs).
   - *Unweighted support-sign mean:* $M_{\mathrm{supp}}(N) := S(N)^{-1}\sum_{i=1}^{S(N)} s(m_i) = \bigl(S_+(N) - S_-(N)\bigr)/S(N) \to 0$.
   - *Gap-weighted digit mean:*

     $$
     \frac{W_+(N) - W_-(N)}{N}
     = \underbrace{\frac{m_{S(N)}}{N}\,M_{\mathrm{supp}}(N)}_{\text{unweighted contribution } = o(1)}
     + \underbrace{\frac{1}{S(N)}\sum_{i=1}^{S(N)} s(m_i)\left(\rho_N g_i - \frac{m_{S(N)}}{N}\right)}_{\text{empirical covariance } \operatorname{Cov}_N(s,\, \rho_N g)}.
     $$

2. **Exact breakdown point in horizon $H$ and survival cutoff $u$:** For every integer $H \ge 1$, the truncated gap-weighted sum $B_N(H) := \sum_{i=1}^{S(N)} s(m_i)\min(g_i, H)$ splits identically as

   $$
   B_N(H) = H\bigl(S_+(N) - S_-(N)\bigr) - \sum_{i=1}^{S(N)} s(m_i)(H - g_i)_+
          = \sum_{u=0}^{H-1}\ \sum_{i=1}^{S(N)} s(m_i)\mathbf 1_{g_i > u}.
   $$

   - For every sub-gap horizon $H = o(\rho_N^{-1})$, both $H(S_+ - S_-) = o(N)$ and $\bigl|\sum_i s(m_i)(H - g_i)_+\bigr| \le \sum_{1 \le h < H}(H - h)P_h(N) \ll H^2 N\rho_N^2 = o(N)$ vanish, so $B_N(H) = o(N)$; **however**, the unmeasured tail $B_N(\infty) - B_N(H)$ carries $1 - o(1)$ of the prefix length $N$.
   - At the critical mean-gap scale $H = \lfloor t/\rho_N\rfloor$ ($t > 0$ fixed), the unweighted term $H(S_+ - S_-) = t\,\rho_N^{-1}(S_+ - S_-) = o(N)$ **still vanishes**, while the **first place** unweighted control breaks is the short-gap predecessor-collision defect $\sum_{i=1}^{S(N)} s(m_i)(H - g_i)_+$, whose unsigned majorant jumps to $\frac12 K t^2 N = \Theta(N)$. Equivalently, in the `GF-334` survival integral $\int_0^\infty D_N(u)\,du$ with $D_N(u) = V_{+,N}(u) - V_{-,N}(u)$, unweighted sign balance pins only the single boundary value $D_N(0) = M_{\mathrm{supp}}(N) \to 0$ (and via `GF-53` D1.2 bounds $|D_N(u)| \le \min(\frac12, K u) + o(1)$ near $u = 0^+$), losing all sign cancellation as soon as $u$ reaches $(2K)^{-1} \approx 0.22965$ and losing positivity at $u = K^{-1} \approx 0.45930$.

**Finite certificate (certified $1{,}000{,}000$-bit decomposition and profiles, verified in [square.py](square.py)).** All $1{,}000{,}000$ first binary digits of $E_2^2$ are certified via integer interval bracketing with $128$ guard bits (and independently cross-checked on the first $4{,}096$ bits directly from $\sum_{m=0}^{4224} a(m)2^{-m}$).

| $N$ | $S(N)$ | $S_+ - S_-$ | $\sum_{m \le N} a(m)$ | $\sum_{m \le N} |a(m)|$ | $\sum_{m \le N} a(m)^2$ | $W_+ - W_-$ | $\Delta_{\mathrm{flip}}$ | $\Delta_{\mathrm{trim}}$ | $\Delta_{\mathrm{end}}$ | $C_0(N) - C_1(N)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $1{,}000$ | $481$ | $+5$ | $+7$ | $1{,}061$ | $2{,}605$ | $-4$ | $+30$ | $+14$ | $+4$ | $+44$ |
| $6{,}000$ | $2{,}508$ | $+10$ | $-7$ | $5{,}891$ | $15{,}757$ | $+61$ | $+40$ | $+54$ | $-1$ | $+154$ |
| $20{,}000$ | $7{,}671$ | $+9$ | $-9$ | $18{,}687$ | $52{,}723$ | $-6$ | $+124$ | $+74$ | $-2$ | $+190$ |
| $100{,}000$ | $34{,}787$ | $+33$ | $+3$ | $88{,}065$ | $263{,}365$ | $+512$ | $+238$ | $+44$ | $+4$ | $+798$ |
| $200{,}000$ | $66{,}882$ | $+50$ | $+31$ | $171{,}967$ | $526{,}777$ | $+868$ | $+260$ | $-12$ | $0$ | $+1{,}116$ |
| $500{,}000$ | $159{,}292$ | $+50$ | $+31$ | $417{,}303$ | $1{,}317{,}045$ | $+1{,}268$ | — | — | $0$ | $+1{,}054$ |
| $1{,}000{,}000$ | $307{,}819$ | $+63$ | $+53$ | $816{,}963$ | $2{,}633{,}643$ | $+1{,}996$ | — | — | $0$ | $+648$ |

---

## 3. Multiplicative and Quadratic-Form Gap Pairings and Unmatched-Length Budgets

### Lemma 2.1 (Pairing-With-Charge Identity and Unmatched-Length Criterion)

**Paper proof (zero external inputs).** Let $\Pi : \mathcal M_+ \to \mathcal M_-$ be any bijection between subsets $\mathcal M_+ \subseteq U_+ \cap (0, N]$ and $\mathcal M_- \subseteq U_- \cap (0, N]$, and put $\mathcal E_\pm = (U_\pm \cap (0, N]) \setminus \mathcal M_\pm$, $\mathcal E = \mathcal E_+ \sqcup \mathcal E_-$. Then

$$
W_+(N) - W_-(N) = \sum_{m \in \mathcal M_+} \bigl(g(m) - g(\Pi(m))\bigr) + \sum_{m \in \mathcal E_+} g(m) - \sum_{m \in \mathcal E_-} g(m),
$$

and therefore $|W_+(N) - W_-(N)| \le \mathcal D(\Pi) + \mathcal U(\Pi)$, where $\mathcal D(\Pi) := \sum_{m \in \mathcal M_+} |g(m) - g(\Pi(m))|$ is the paired gap-distortion cost and $\mathcal U(\Pi) := \sum_{m \in \mathcal E} g(m)$ is the unmatched gap-length mass.

1. *When a count saving suffices (`External input`: Matomäki–Radziwiłł $\gamma$-moment, $1 < \gamma < 3/2$):* By Hölder's inequality,

   $$
   \frac{\mathcal U(\Pi)}{N}
   \le \left(\frac{1}{N}\sum_{i=1}^{S(N)} \rho_N^{\gamma - 1} g_i^\gamma\right)^{1/\gamma}
       \left(\frac{|\mathcal E|}{\rho_N N}\right)^{1 - 1/\gamma}
   \ll_\gamma \left(\frac{|\mathcal E|}{S(N)}\right)^{1 - 1/\gamma},
   $$

   so an asymptotically **complete** pairing ($|\mathcal E| = o(S(N))$) automatically forces $\mathcal U(\Pi) = o(N)$.
2. *Why partial count savings fail:* Without $\gamma > 1$, $O(\sqrt N) = o(S(N))$ gaps of length $\asymp \sqrt N$ can carry $\Theta(N)$ length; even **with** all gap moments and all `GF-74` local sieve/sign constraints, an unmatched set of positive proportion $|\mathcal E| = \alpha S(N)$ ($\alpha \in (0, 1/2]$) in the `GF-74` renewal process carries length $2\alpha\bigl(1 - (4K)^{-1}\bigr)N$ (for $\alpha = 1/2$, over $88.5\%$ of the entire prefix $N$).

### Theorem 2.2 (Failure of Local Dilation and Quadratic-Form Shift Pairings)

**Paper proof.** Both natural *local* arithmetic sign-flip mechanisms leave $1 - o(1)$ (or a dominant constant fraction) of total gap length unmatched:

1. **Prime dilation $\Phi_{p_-}(m) = p_- m + (p_- - 1)/12$ ($p_- \equiv 1 \pmod{12}$, $\epsilon_{p_-} = -1$, least choice $p_- = 13$):** While $s(\Phi_{13}(m)) = -s(m)$ holds identically for every $m \in U$ (even when $13 \mid 12m + 1$, by `GF-29` eq. (1)), the image $\Phi_{13}(U \cap [1, \lfloor(N-1)/13\rfloor])$ has size $\sim \frac{1}{13}S(N)$, leaving at least $\bigl(\frac{11}{13} - o(1)\bigr)S(N)$ endpoints unmatched. Furthermore, $g(\Phi_{13}(m_i)) = 13 g_i$ holds only when no intruder $l' \in (13(12m_{i-1}+1), 13(12m_i+1))$ with $13 \nmid l'$ belongs to $12U + 1$; even when intruder-free, $|g_i - 13g_i| = 12 g_i$.
2. **Quadratic-form lattice shift $(u, w) \mapsto (u - 3\operatorname{sgn}(u),\, w + 1)$ ($w$ even $\mapsto w + 1$ odd):** On $12m + 1 = u^2 + 9w^2$ ($u \equiv 2 \pmod 3$, $u$ odd, $w$ even), shifting to $u' = u \mp 3 \equiv 2 \pmod 3$ (even) and $w' = w + 1$ (odd) reverses $(-1)^w \mapsto -(-1)^w$ and changes the index by the exact linear form

   $$
   m' - m = \frac{3w - |u| + 3}{2}.
   $$

   Requiring local comparability $|m' - m| \le H$ restricts $(u, w)$ to the four narrow diagonal strips $\bigl||u| - 3w\bigr| \le 2H + 3$ inside $u^2 + 9w^2 \le 12N + 1$, which contain at most $O(H\sqrt N)$ lattice points. Thus $|\mathcal M_+| = O(H\sqrt N) = o(S(N))$ for every $H = o\bigl(\sqrt N / (\log N)^{3/4}\bigr)$, and by Lemma 2.1 the unmatched set carries $1 - O_\gamma\bigl((H\sqrt N / S(N))^{1 - 1/\gamma}\bigr) = 1 - o(1)$ of the entire prefix length $N$.

### Theorem 2.3 (Asymptotically Complete Top-Split-Prime Rank Involution $\Pi_{\max}$ and Predecessor Decoupling)

**External input.** Prime number theorem with classical de la Vallée Poussin error for the two Frobenius sign classes of primes $p \equiv 1 \pmod{12}$ in the $D_4$ ring class field of discriminant $-144$ ($\pi_\pm(y) = \frac18 \operatorname{li}(y) + O(y\exp(-c\sqrt{\log y}))$), Wirsing's support asymptotic $S_0(Y) \sim (C_\eta/12) Y (\log Y)^{-3/4}$, and Matomäki–Radziwiłł's gap moment (`GF-29` eq. (2)).

**Paper proof.** Let $p_1^+ < p_2^+ < \cdots$ and $p_1^- < p_2^- < \cdots$ list all primes $p \equiv 1 \pmod{12}$ with $\epsilon_p = +1$ ($37, 61, 157, \ldots$) and $\epsilon_p = -1$ ($13, 73, 97, \ldots$) respectively, paired by rank via $\pi(p_k^\pm) = p_k^\mp$. For $m \in U \cap [1, N]$, put $l = 12m + 1$ and $\mathcal O(l) := \{p \equiv 1 \pmod{12} : 2 \nmid v_p(l)\}$. Define $m \in \mathcal M(N)$ and $\Pi_{\max}(m) := (l' - 1)/12$ with $l' = (l / p_{\mathrm{top}}) p_{\mathrm{alt}}$ whenever:
(i) $\mathcal O(l) \ne \varnothing$ with $p_{\mathrm{top}} = \max \mathcal O(l)$ and $p_{\mathrm{alt}} = \pi(p_{\mathrm{top}})$ defined,
(ii) $p_{\mathrm{alt}} > \max\bigl(\mathcal O(l) \setminus \{p_{\mathrm{top}}\}\bigr)$ (with $\max \varnothing = 0$), and
(iii) $l' \le 12N + 1$.

Then:

1. **Exact fixed-point-free sign-reversing involution:** On $\mathcal M(N)$, $\Pi_{\max}\bigl(\Pi_{\max}(m)\bigr) = m$ and $s\bigl(\Pi_{\max}(m)\bigr) = -s(m)$ identically (even when $v_{p_{\mathrm{top}}}(l) \ge 3$ or $v_{p_{\mathrm{alt}}}(l) \ge 2$ is nonzero).
2. **Vanishing unmatched length:** As $N \to \infty$, $|\mathcal E(\Pi_{\max})| = S(N) - |\mathcal M(N)| = o(S(N))$ and $\mathcal U(\Pi_{\max}) = o(N)$; hence binary digit balance reduces losslessly to paired gap differences:

   $$
   f_0(N; E_2^2) - f_1(N; E_2^2) = \frac{1}{N}\sum_{m \in \mathcal M_+(N)} \bigl(g(m) - g(\Pi_{\max}(m))\bigr) + o(1).
   $$

3. **Predecessor-decoupling obstruction:** For every $m \in \mathcal M(N)$ with $p_{\mathrm{top}} > g(m)$ (which holds for $1 - o(1)$ of $U \cap [1, N]$), $\gcd(p_{\mathrm{top}}, 12 g(m)) = 1$, so $p_{\mathrm{top}} \nmid (12m + 1 - 12g(m)) = 12m_{\mathrm{pred}} + 1$. Thus $\Pi_{\max}$ displaces $m$ by $|m - \Pi_{\max}(m)| = |p_{\mathrm{alt}} - p_{\mathrm{top}}|\,(l / (12 p_{\mathrm{top}}))$ without mapping $m_{\mathrm{pred}}$ alongside $m$.

*Proof.* (1) Write $v_{p_{\mathrm{top}}}(l) = 2f + 1$. Since $p_{\mathrm{alt}} \ne p_{\mathrm{top}}$ and $p_{\mathrm{alt}} > \max(\mathcal O(l) \setminus \{p_{\mathrm{top}}\})$, we have $p_{\mathrm{alt}} \notin \mathcal O(l)$, so $v_{p_{\mathrm{alt}}}(l) = 2e$ is even. In $l' = (l/p_{\mathrm{top}})p_{\mathrm{alt}}$, $\mathcal P$-valuations are unchanged (so $l' \in 12U + 1$), $v_{p_{\mathrm{top}}}(l') = 2f$ is even, and $v_{p_{\mathrm{alt}}}(l') = 2e + 1$ is odd; hence $\mathcal O(l') = (\mathcal O(l)\setminus\{p_{\mathrm{top}}\}) \cup \{p_{\mathrm{alt}}\}$, giving $\max \mathcal O(l') = p_{\mathrm{alt}}$, $\pi(p_{\mathrm{alt}}) = p_{\mathrm{top}} > \max(\mathcal O(l')\setminus\{p_{\mathrm{alt}}\})$, $(l'/p_{\mathrm{alt}})p_{\mathrm{top}} = l \le 12N + 1$, and $s((l'-1)/12) = \epsilon_{p_{\mathrm{top}}}\epsilon_{p_{\mathrm{alt}}} s(m) = -s(m)$.

(2) Put $X = 12N + 1$ and $Z = \exp(\sqrt{\log X})$. An endpoint $l \in (12U + 1) \cap (1, X]$ fails (i)–(iii) only if: (a) $\mathcal O(l) = \varnothing$, forcing $l = \square$ ($\le \sqrt X = o(S(N))$ points); (b) $p_{\mathrm{top}} \le Z$, in which case writing $l = w^2 u_Z$ with $u_Z$ $Z$-smooth gives $\le \sum_{w > (\log X)^2} X/w^2 + (\log X)^2 \Psi(X, Z) \ll X/(\log X)^2 + X\exp(-c\sqrt{\log X}\log\log X) = o(S(N))$ points by Rankin's smooth-number bound; or (c) $p_{\mathrm{top}} > Z$, where $\pi_+(p_{\mathrm{top}}) = \pi_-(p_{\mathrm{alt}})$ implies $|p_{\mathrm{alt}}/p_{\mathrm{top}} - 1| \le \eta_X := C\exp(-c'(\log X)^{1/4}) \to 0$. Under (c), failure of (iii) requires $l > X/(1 + \eta_X)$, costing $S_0(X) - S_0(X/(1 + \eta_X)) = (\eta_X + o(1))S_0(X) = o(S(N))$, while failure of (ii) requires a second prime $p_2 \in [(1 - \eta_X)p_{\mathrm{top}}, p_{\mathrm{top}})$ dividing $l$. Splitting at $p_{\mathrm{top}} \le X^{1/3}$ (where $\#\{l \le X \text{ in } \mathcal N : p_2 p_{\mathrm{top}} \mid l\} = S_0(X/(p_2 p_{\mathrm{top}})) \ll S_0(X)/(p_2 p_{\mathrm{top}})$ and $\sum_{p > Z} p^{-1} \sum_{q \in [(1-\eta_X)p, p)} q^{-1} \ll \eta_X \sum_{p > Z} (p\log p)^{-1} \ll \eta_X / \sqrt{\log X} = o(1)$ by Brun–Titchmarsh) and $p_{\mathrm{top}} > X^{1/3}$ (writing $l = m_0 p_2 p_{\mathrm{top}}$ with $m_0 \le 2X^{1/3}$ in $\mathcal N$, giving $\ll \sum_{m_0 \le 2X^{1/3},\, m_0 \in \mathcal N} \eta_X (X/m_0)/(\log X)^2 \ll \eta_X X (\log X)^{-7/4} = o(S(N))$) proves $|\mathcal E(\Pi_{\max})| = o(S(N))$. Lemma 2.1(1) gives $\mathcal U(\Pi_{\max}) = o(N)$, and Theorem 1.2 supplies the frequency reduction. Claim (3) is immediate since $p_{\mathrm{top}} > 12$ and $0 < g(m) < p_{\mathrm{top}}$ imply $p_{\mathrm{top}} \nmid 12 g(m)$. $\square$

**Finite certificate (exact pairing comparison at $N = 200{,}000$, $S = 66{,}882$, $W_+ - W_- = +868$, verified in [square.py](square.py)).**

| Pairing bijection $\Pi$ | Matched pairs $|\mathcal M_+|$ | Unmatched endpoints $|\mathcal E|$ | Unmatched length $\mathcal U(\Pi)$ | Paired distortion $\mathcal D(\Pi)$ | Signed distortion $\sum(g - g\circ\Pi)$ |
|---|---:|---:|---:|---:|---:|
| $\Phi_{13}$ intruder-free ($g(13m+1) = 13g(m)$) | $13$ | $66{,}856$ ($99.96\%$) | $199{,}818$ ($99.91\%$) | $156$ | $-60$ |
| Quadratic-form shift ($|m' - m| \le 12$) | $282$ | $66{,}318$ ($99.16\%$) | $198{,}590$ ($99.29\%$) | $510$ | $-54$ |
| **Top-split-prime involution $\Pi_{\max}$** | **$32{,}686$** | **$1{,}510$ ($2.26\%$)** | **$4{,}255$ ($2.13\%$)** | **$74{,}459$ ($37.23\%$)** | **$+917$** |

---

## 4. Pursuit of Sign Asymmetry versus Balance and Exact Comparison to `GF-74`

We pursued a sign-asymmetry proof on unbounded cuts ($\limsup_N |f_0(N) - 1/2| > 0$) on equal footing with simple normality ($f_0(N) \to 1/2$).

1. **Arithmetic sources of opposite finite-scale biases.** In the form class group $\operatorname{Cl}(-144) \cong \mathbb Z/4\mathbb Z$, positive split primes $p = x^2 + 36y^2$ ($\epsilon_p = +1$, smallest $37$) represent the principal class of order $1$, whereas negative split primes $p = 4x^2 + 9y^2$ ($\epsilon_p = -1$, smallest $13$) represent the ambiguous class of order $2$. In Chebyshev's prime race, quadratic residues bias single primes slightly toward $\epsilon_p = -1$, whereas even-multiplicity products and pure squares $l = (6r+1)^2$ (away from odd powers of $p^2$ with $p \equiv 5 \pmod{12}$) favor $+1$. Across $m_i \le 10^6$, $W_+(m_i) - W_-(m_i)$ changes sign **$281$ times** (all before $m = 25{,}000$), reaching extremal normalized ratios $+73/1505 \approx +0.048505$ and $-48/9694 \approx -0.004952$ on $[10^3, 10^6]$, and standing at $+1{,}996 / 10^6 \approx +0.001996$ ($C_0 - C_1 = +648$, $f_0(10^6) = 0.500324$) at $N = 10^6$ (**Finite certificate**, finite diagnostic only).
2. **Why `GF-74`'s hypotheses allow every limit in $[c_*, 1 - c_*]$.**

### Unproved sketch 3.1 (Sharpness of the `GF-74` Interval $[c_*, 1 - c_*]$ Under Identical Hypotheses)

**Paper proof.** Retain the hypotheses of `GF-74`: support density $S(N) \sim \rho_N N$, sign balance $S_\pm(N) \sim S(N)/2$, residue equidistribution of selected signed endpoints up to level $\theta = 1/2 - \varepsilon$, Iwaniec's dimension-$3/4$ $\beta$-sieve upper bound with constant $K_{1/2}^\beta$, all four local 2-point sign cancellations on $(0, (K_{1/2}^\beta \rho_N)^{-1}]$, local $r$-point vanishing ($r \ge 3$) at diameter $\le (K_{1/2}^\beta \rho_N)^{-1}$, and Matomäki–Radziwiłł gap moments ($1 < \gamma < 3/2$). Then for every $\lambda \in [c_*, 1 - c_*]$, there exists an admissible signed process satisfying every listed hypothesis with $W_+(N)/N \to \lambda$. In particular, neither simple normality ($\lambda = 1/2$) nor simple nonnormality ($\lambda \ne 1/2$) is decidable from those hypotheses.

*Proof.* At the endpoints $\lambda = c_*$ and $\lambda = 1 - c_*$, the `GF-74` F1.3 Jacobsthal doubling-map renewal process (and its sign reversal) satisfies every listed hypothesis. At $\lambda = 1/2$, assigning independent fair signs $s^*(m_i) \in \{\pm 1\}$ to the **actual** support $U$ of $E_2^2$ preserves all pure-support gap moments and sieve bounds identically, satisfies progression and shifted sign cancellation with square-root saving, and obeys $W_+^*(N)/N \to 1/2$ almost surely by Kolmogorov's strong law since $\sum_{m_i \le N} g_i^2 \ll N (\log N)^{3/4}$ (`GF-53` D2.1 Model B transplanted onto $U$). Interpolating on dyadic blocks between the Jacobsthal realization (proportion $\theta_0 \in [0, 1]$ of each block) and its sign-flipped or fair-coin realization achieves every $\lambda \in [c_*, 1 - c_*]$ while preserving the linear/convex upper sieve and moment inequalities. $\square$

### Proposition 3.2 (Why Unsigned Predecessor Sieves—Even at Full Level $\theta = 1$—and Conjectural Unsigned Pair Asymptotics Cannot Reach Simple Normality)

**Paper proof + Finite certificate.** Write $P_h(N) = P_h^{\bullet \to +}(N) + P_h^{\bullet \to -}(N) = \#\{m \le N : m \in U,\ m - h \in U\}$ for the unsigned support-pair count.

1. *Unsigned level-$1$ $\beta$-sieve vs. signed level-$1/2$ $\beta$-sieve:* Sign selection at level $\theta = 1/2$ bounds the triangular predecessor mean of one sign by $\frac12 K_{1/2}^\beta \rho_N^2 N$, whereas omitting sign selection and applying the dimension-$3/4$ $\beta$-sieve to $U$ at **full level $\theta_{\mathrm{uns}} = 1$** bounds the unsigned sum by $K_1^\beta \rho_N^2 N$ with $K_{1/2}^\beta = 2^{3/4} K_1^\beta$. Because

   $$
   \left(\frac{K_{1/2}^\beta / 2}{K_1^\beta}\right)^4 = \frac{(2^{3/4})^4}{2^4} = \frac{1}{2} < 1
   \qquad \bigl(\tfrac12 K_{1/2}^\beta < 1.08862 < 1.2945 < K_1^\beta\bigr),
   $$

   substituting $P_h^{\bullet \to \sigma}(N) \le P_h(N)$ from an unsigned 1-D $\beta$-sieve—even under an Elliott–Halberstam-level $\theta_{\mathrm{uns}} = 1$ hypothesis on unsigned $U$ (and a fortiori from a 2-D dimension-$3/2$ polynomial sieve at $\theta = 1$, where $A_{3/2} > A_1 = 2e^{\gamma_E}$)—yields a strictly **weaker** interval than `GF-74`.
2. *Exact $1/8$ ceiling under conjectural unsigned Hardy–Littlewood pair asymptotics:* Even if one assumes the exact conjectural unsigned pair bound $\frac{2}{H^2}\sum_{1 \le h < H}(H - h)P_h(N) \le (1 + o(1))\rho_N^2 N$ for all $H = \lfloor t/\rho_N\rfloor$, bounding $P_h^{\bullet \to \sigma} \le P_h$ yields at most $\liminf_N W_\sigma/N \ge \sup_{t > 0}(\frac{t}{2} - \frac{t^2}{2}) = \frac18 = 0.125$. This $1/8$ ceiling is **sharp**: in the `GF-74` F1.2 renewal model at $K = 2 > 7/4$ ($L = 7/4$, $g_i \sim \mathrm{Unif}[0, 1/2]$ i.i.d. in $\rho = 1$ units), $W_+/N \to 1/8$, both sign-conditioned bounds $U_\pm(H) \le 2H$ and $T_\pm(H) \le H^2$ hold for all $H > 0$, and the **exact** unsigned pair expectations satisfy $\frac12(U_+(H) + U_-(H)) \le H$ and $\frac12(T_+(H) + T_-(H)) \le \frac12 H^2$ for every $H > 0$—with exact quadratic tangency $H - \frac12(U_+(H) + U_-(H)) = (x - \frac12)^2 = 0$ at $H = L + x = 9/4$ ($x = 1/2$), verified across $1 \le h \le 140$ ($H = h/40 \in (0, 2L]$) in exact integer arithmetic in [square.py](square.py).

### Heuristic 3.3 (Missing Unsifted-Variable Obstruction to BFI Level $> 1/2$ on $B_v$)

**Paper proof (structural diagnosis).** In `GF-43` / `GF-74`, the level $\theta = 1/2$ comes from applying the multiplicative large sieve to $u = p m$ on boxes $p \asymp P \in [X^e, X^b]$, $m \asymp M \approx X/(v^2 P)$, which produces remainder $O(R\sqrt{PM}) = O(R\sqrt X)$. Classical Bombieri–Friedlander–Iwaniec dispersion (1986) surpasses $X^{1/2}$ for $\Lambda * 1$ only because the factor $1$ runs over **all** integers $m \sim M$, allowing Poisson/Voronoi summation in $m$ modulo $q$ to dualize into short Kloosterman sums. In $E_2^2$, by contrast, an endpoint $l = v^2 p m \in 12U + 1$ of prescribed sign requires the cofactor $m$ to lie in the **sifted norm-form semigroup** $\{m \ge 1 : q \mid m \implies q \equiv 1 \pmod{12}\}$ with prescribed sign $\prod_{q^e \parallel m} \epsilon_q^e = \sigma \epsilon_p s_{\mathcal P}(v^2)$, and the predecessor congruence $v^2 p m \equiv 12h \pmod d$ varies over short shifts $1 \le h < H \asymp (\log X)^{3/4} \ll d$. Neither factor $p$ nor $m$ is an unsifted smooth interval sum, blocking direct Poisson/Voronoi dispersion past $\theta = 1/2$.

---

## 5. Why Dense-Source Entropy and Correlation Methods Fail on $E_2^2$

We test both the predictability/entropy/collision framework of Brief.md (archived separately) §4 (B1–B3), the dense multi-window entropy-carry mechanism of Brief.md (archived separately) §9 E1 ([Ringer, `2612.01141v1`](https://hexagonmath.org/2612.01141v1)), and automorphic Rankin–Selberg correlations against $E_2^2$, writing down each failed hypothesis and proving two quantitative obstruction theorems.

### Theorem 4.1 (Collapse of Higher-Memory Predictability, Block Entropy, and Conditional Window Carry Entropy)

**External input.** Membership and rate $1 - D_N(E_2^2; 2) \asymp (\log\log N)/(\log N)^{3/4}$ (`GF-04`, `GF-12`), together with the transition trim bound $T(N) := \#\{1 \le n < N : d_n \ne d_{n+1}\} = O\bigl(N\log\log N / (\log N)^{3/4}\bigr)$ (`GF-29` §2).

**Paper proof.** In base $b = 2$ on $E_2^2$:

1. *Higher-memory predictor collapse (§4 B1):* While memory zero obeys $P_0(N)/N = \max(f_0(N), f_1(N))$, for **every fixed memory $r \ge 1$** the optimal predictor score $P_r(N) = \sum_{w \in \{0,1\}^r} \max_{d \in \{0,1\}} C_N(wd)$ satisfies

   $$
   1 - \frac{T(N)}{N - r} \le \frac{P_r(N)}{N - r} \le 1, \qquad\text{hence}\qquad
   \lim_{N \to \infty} \frac{P_r(N)}{N - r} = 1 \qquad (\forall r \ge 1),
   $$

   independently of whether $f_0(N)$ converges to $1/2$ or to any biased value in $[c_*, 1 - c_*]$. Thus $P_1(N)/(N - 1) \to 1 \ne 1/2$ recovers binary nonnormality via B1 while remaining **completely blind** to simple normality.
2. *Zero entropy rate and finite-state dimension (§4 B2):* For every fixed block width $L \ge 1$, $\sum_{w \notin \{0^L, 1^L\}} f_w(N) \le (L - 1)T(N)/(N - L + 1) = O_L(\log\log N / (\log N)^{3/4})$, so empirical block entropy satisfies $H(N, L) = h_2(f_0(N)) + O_L\bigl((\log\log N)^2 / (\log N)^{3/4}\bigr) \le 1 + o(1)$, forcing $\lim_{L \to \infty} \limsup_{N \to \infty} L^{-1}H(N, L) = 0$ and $\dim_{\mathrm{FS}}(E_2^2; 2) = \operatorname{Dim}_{\mathrm{FS}}(E_2^2; 2) = 0$.
3. *Failed hypotheses of dense-source multi-window entropy transfer (§9 E1):*

| Dense-source object (§9 E1) | Required dense hypothesis | Exact failure on $E_2^2$ |
|---|---|---|
| Active prime coefficient in window $[j, j + W)$ | $\Theta(W)$ nonzero summands hit a typical window | **Lacunary vacuum:** window hit probability is $\le W\rho_N + o(1) = O(W(\log N)^{-3/4}) \to 0$ for fixed $W$. |
| Truncated carry / borrow range | Bounded $O(\log N)$ or $O(1)$ local carry horizon | **Infinite-horizon borrow across gaps:** a single negative coefficient $a(m_i) < 0$ propagates a borrow backward across the entire empty gap $[m_{i-1}, m_i)$ of mean length $\bar g_N \asymp (\log N)^{3/4} \to \infty$. |
| Shared remainder after $j + W$ | Conditioning on tail leaves $> 0$ bits/place of local prime entropy | **Deterministic tail screening:** conditioning on $T_{j+W}$ fixes $d_{j+1}\cdots d_{j+W}$ deterministically on every empty window $[j, j+W] \cap U = \varnothing$, so conditional window entropy is $O(W\rho_N\log(1/\rho_N)) \to 0$. |

*Proof of (1).* On the $N - r$ sliding length-$(r+1)$ starts $i \in \{0, \ldots, N - r - 1\}$, the deterministic memory-$r$ rule that guesses $d_{i+r+1} = d_{i+r}$ (repeating the last symbol of the $r$-history) errs only when $d_{i+r} \ne d_{i+r+1}$, which occurs at most $T(N)$ times. Pointwise maximization over each context $w \in \{0, 1\}^r$ scores at least as high as this fixed rule and at most $N - r$. $\square$

### Partly rejected argument 4.2 (Asymptotic Measure Singularity Between Digit Support and Automorphic $L^2$ Correlations)

Why cannot one replace the non-modular support indicator $\mathbf 1_U(m - h) = \mathbf 1_{a(m-h) \ne 0}$ inside the predecessor expansion $B_N(H) = \sum_{j=0}^{H-1}\sum_{m > j} s(m)\prod_{h=1}^j (1 - \mathbf 1_U(m - h))$ by automorphic polynomial powers $a(m - h)^{2k}$ ($k \ge 1$, accessible to Rankin–Selberg / Hecke spectral methods)?

**External input.** Multiplicativity of $c(12m + 1)$ (`GF-29` §1), Wirsing / Selberg–Delange asymptotics $S_0(X) \sim (C_\eta / 12) X (\log X)^{-3/4}$ and $M_2(X) := \sum_{l \le X} c(l)^2 \sim (C_2 / 12) X$ ($C_2 > 0$), prime number theorem in progressions mod $12$, and Matomäki–Radziwiłł's gap moment (`GF-29` eq. (2)).

**Paper proof.** Let $\omega_1(l) := \#\{p \equiv 1 \pmod{12} : p \mid l\}$ count distinct split prime divisors of $l = 12m + 1$, and define the high-multiplicity subset

$$
\mathcal H_N := \left\{0 < m \le N : m \in U,\ \omega_1(12m + 1) \ge \frac{5}{8}\log\log N\right\}.
$$

As $N \to \infty$, the binary-digit gap measure and the automorphic $L^2$ measure $a(m)^2$ become **mutually singular** across the split $\mathcal H_N$ versus $(U \cap (0, N]) \setminus \mathcal H_N$:

$$
\frac{|\mathcal H_N|}{S(N)} = O\!\left(\frac{1}{\log\log N}\right) \to 0,
\qquad
\frac{1}{N}\sum_{m \in \mathcal H_N} g(m) = O_\gamma\!\left((\log\log N)^{-(1 - 1/\gamma)}\right) \to 0,
$$

whereas

$$
\frac{\sum_{m \in \mathcal H_N} a(m)^2}{\sum_{0 < m \le N} a(m)^2} = 1 - O\!\left(\frac{1}{\log\log N}\right) \to 1
$$

(and a fortiori for every higher even power $a(m)^{2k}$, $k \ge 2$, since $|a(m)| \ge 2^{\omega_1(12m+1)}$ on $U$). Consequently, reversing every sign $s(m)$ on $(U \cap (0, N]) \setminus \mathcal H_N$ reverses $1 - o(1)$ of the binary digit imbalance while altering only $o(1)$ of the Rankin–Selberg $L^2$ norm.

*Proof.* Put $X = 12N + 1$, $Y = X^{1/\log\log X}$, $\omega_{1,Y}(l) = \#\{p \le Y : p \equiv 1 \pmod{12},\ p \mid l\} \le \omega_1(l)$, and $\mu_Y = \sum_{p \le Y,\, p \equiv 1 (12)} p^{-1} = \frac14\log\log X + O(\log\log\log X)$.

1. *Under $\mathbf 1_U$:* Because dividing $l \in \mathcal N = 12U + 1$ by $p \equiv 1 \pmod{12}$ preserves membership in $\mathcal N$, we have the **exact** identity $\#\{l \le X \text{ in } \mathcal N : d \mid l\} = S_0(X/d)$ for every $d \in \{p, pq\}$ ($p \ne q \equiv 1 \pmod{12}$). Split $\omega_1(l) = \omega_{1,Y}(l) + (\omega_{1,X^{1/4}}(l) - \omega_{1,Y}(l)) + (\omega_1(l) - \omega_{1,X^{1/4}}(l))$. For $p, q \le Y$, $\log d / \log X \le 2/\log\log X$, so $(1 - \log d / \log X)^{-3/4} = 1 + O(1/\log\log X)$ uniformly, giving $S_0(X)^{-1}\sum_{l \le X,\, l \in \mathcal N} \omega_{1,Y}(l) = \mu_Y + O(1)$ and $S_0(X)^{-1}\sum_{l \le X,\, l \in \mathcal N}(\omega_{1,Y}(l) - \mu_Y)^2 = O(\mu_Y)$. On the middle band $Y < p, q \le X^{1/4}$, $pq \le X^{1/2}$ gives $S_0(X/p)/S_0(X) \le (2^{3/4} + o(1))/p$ and $S_0(X/(pq))/S_0(X) \le (2^{3/4} + o(1))/(pq)$, so the middle piece has second moment $\ll \bigl(\sum_{Y < p \le X^{1/4}} p^{-1}\bigr)^2 + \sum_{Y < p \le X^{1/4}} p^{-1} = O\bigl((\log\log\log X)^2\bigr) = o(\log\log X)$. Finally, every $l \le X$ satisfies $0 \le \omega_1(l) - \omega_{1,X^{1/4}}(l) \le 3$ pointwise. Combining the three pieces by Cauchy–Schwarz gives mean $\frac14\log\log X + O(\log\log\log X)$ and variance $O(\log\log X)$ on $\mathcal N$. Chebyshev's inequality yields $|\mathcal H_N|/S(N) \ll (\log\log N) / (\frac38\log\log N)^2 = O(1/\log\log N)$, and Lemma 2.1(1) gives the gap-length bound.
2. *Under $c(l)^2$:* At each prime $p \equiv 1 \pmod{12}$, $\sum_{e \ge 0}(e + 1)^2 x^e = (1 + x)/(1 - x)^3$ has exact inverse $(1 - x)^3/(1 + x) = 1 - 4x + 7x^2 + \sum_{r \ge 3}(-1)^r 8 x^r$. Möbius-type inversion at $p$ therefore gives $\sum_{l \le Z,\, p \mid l} c(l)^2 = 4 M_2(Z/p) - 7 M_2(Z/p^2) + 8 M_2(Z/p^3) - \cdots = \bigl(4/p + O(p^{-2})\bigr)M_2(Z) + o(Z/p)$, and similarly factorizes at $pq$ for distinct $p, q \le Y = X^{1/\log\log X}$. Hence under $c(l)^2$-weights, $\omega_{1,Y}(l)$ has mean $4\mu_Y + O(1) = \log\log X + O(\log\log\log X)$ and variance $O(\log\log X)$. Since $\omega_1(l) \ge \omega_{1,Y}(l)$ pointwise, Chebyshev's inequality gives $M_2(X)^{-1}\sum_{l \le X,\, \omega_1(l) < \frac58\log\log N} c(l)^2 \le M_2(X)^{-1}\sum_{l \le X,\, \omega_{1,Y}(l) < \frac58\log\log N} c(l)^2 = O(1/\log\log N)$. $\square$

**Finite certificate (exact predictors and $\omega_1$-singularity at $N = 200{,}000$, verified in [square.py](square.py)).**

- **Predictors ($T(200{,}000) = 75{,}508$):** $P_0 = 100{,}558 / 200{,}000$ ($0.502790$), jumping immediately at $r = 1$ to $P_1 = 124{,}491 / 199{,}999 = 1 - T(200{,}000)/199{,}999$ ($0.622458$), and remaining flat across $r = 2, 3, 4, 5$ (`124490/199998`, `124489/199997`, `124501/199996`, `124508/199995`).
- **$\omega_1(12m + 1)$ distribution across $U \cap [1, 200{,}000]$:**

| Weight on $U \cap [1, 200{,}000]$ | $\omega_1 = 0$ | $\omega_1 = 1$ | $\omega_1 = 2$ | $\omega_1 = 3$ | $\omega_1 = 4$ | Share at $\omega_1 \ge 3$ |
|---|---:|---:|---:|---:|---:|---:|
| Support count $\mathbf 1_U$ (total $66{,}882$) | $383$ | $49{,}809$ | $15{,}816$ | $873$ | $1$ | $1.31\%$ |
| Binary digit gap mass $g(m)\mathbf 1_U$ (total $200{,}000$) | $835$ | $148{,}585$ | $47{,}822$ | $2{,}751$ | $7$ | **$1.38\%$** |
| Automorphic $L^2$ weight $a(m)^2$ (total $526{,}776$) | $383$ | $200{,}164$ | $267{,}541$ | $58{,}432$ | $256$ | **$11.14\%$ ($8.1\times$)** |
| Automorphic $L^4$ weight $a(m)^4$ (total $9{,}874{,}740$) | $383$ | $812{,}560$ | $4{,}887{,}973$ | $4{,}108{,}288$ | $65{,}536$ | **$42.27\%$ ($30.7\times$)** |

---

## 6. Decision

The limiting binary frequency and even the sign of any persistent imbalance remain open. Neither density-one matching of the support nor insensitivity of even moments to signs suffices.

## 7. Standalone Reproduction Receipt (`Hail`)

- **Host & scratch directory:** `Hail` (`Linux Hail 7.0.0-43-generic x86_64`, `Python 3.14.4`), isolated directory `the worker scratch directory`.
- **Verifier:** [square.py](square.py), SHA-256 `4d44c3710ed27e85abae7cf143f1e84c17a79b426899b3432608fd80a8d97b54` (identical on Windows and `Hail`).
- **Commands executed:**
  1. `python3 -I -B the worker scratch directory > the worker scratch directory` (exit code `0`)
  2. `python3 -I -B -O the worker scratch directory > the worker scratch directory` (exit code `0`)
  3. `cmp -s the worker scratch directory the worker scratch directory` (exit code `0`, `STDOUT_BYTE_IDENTICAL=True`)
- **Stdout SHA-256:** `e3324edda206fd8e0be87c81691013f8bd2566a98431041def2915194aaa5b9c` (`ALL_EXACT_CHECKS_PASSED=853501`).
- **Repository & isolation check:** Zero edits, checkouts, commits, or writes in `MathematicsResearch`; zero interaction with the parallel Lambert session; only `F/Square.md` and `F/square.py` written in `Phase68-Review`.
