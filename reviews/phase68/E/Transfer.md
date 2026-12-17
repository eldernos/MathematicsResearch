# Phase 68 · Workstream E (E1–E2) · Transfer Obstructions, Exact Joint Carry Entropy, and Representation Search

> The source comparison is a transfer attempt only. The earlier mapping table is diagnostic. Use the corrected ?1.3 and [external review](../Reviews/Transfer.md) for its limits. See [the decision ledger](../Claims.md).

**Scope.** Standalone research report for Workstream E1–E2 under Brief.md (archived separately) §§1–3, 9, 11–12.
**Baseline pin (read-only).** `MathematicsResearch` commit `2637db3b8255e4ab45e32ef093d5310ae35d345d` (`research/phase-67-recurring-digits`). No repository edits, git writes, checkouts, or delegations were performed.
**External mechanism source (mechanism only).** Stefan Ringer, *The Erdős–Borwein constant and the digits of Lambert series* (`hexagon:2612.01141v1`), primary LaTeX sources (`paper/overview.tex`, `paper/sections/arithmetic_framework.tex`, `paper/sections/independent_bases.tex`, `paper/sections/resonance.tex`, `paper/sections/normality_proofs.tex`) and statement map `lean/LambertDigits/Paper.lean` at commit `c71cbfc0124c4b0a50bb669d94f092af56ac11f6`. The separate Lambert audit (`BC-37`–`BC-39`, `BF-18`, `BF-26`) is left strictly untouched; no proposed Lambert conclusion is assumed as an established benchmark change here.
**Companion verifier.** [transfer.py](transfer.py) (portable stdlib-only Python, zero floating-point operations, zero `assert`, zero `/` or `**`, 1,224 exact integer/`Fraction` checks, byte-identical stdout under `python3 -I -B` and `python3 -I -B -O`).
**Review provenance.** Self-checked by this worker only; cross-model AI review is not independent human peer review.

---

The accepted core consists of the joint carry identity, the finite carry sets and the actual series comparisons below. The independent [review](../Reviews/Transfer.md) narrows several claims. No status from the separate Lambert work is used.

## 1. E1 · Anatomy of Ringer's Mechanism and Non-Lambert Transfer Audit

### 1.1 Exact Mechanism in Ringer (`2612.01141v1`)

From `arithmetic_framework.tex`, `independent_bases.tex`, `resonance.tex`, and `normality_proofs.tex` (Proposition `prop:frame`, Lemmas `lem:structure`, `lem:var`, `lem:Frest`, `lem:tail`, `lem:model`, and Theorems `thm:I`, `thm:zero`), Ringer's normality/nonnormality engine for $\alpha = \sum_{n\ge 1} u(n) B^{-n}$ rests on **five tightly coupled structural pillars**:

1. **Integer coefficients with polynomial growth and uniform local multiplicativity ($\mathcal{M}^\sharp(a_1,\dots,a_r)$).** Because $u(n) \in \mathbb{Z}$, shifting by $B^m$ removes all indices $n \le m$ modulo $1$ completely: $B^m\alpha \equiv X_m = \sum_{j\ge 1} u(m+j)B^{-j} \pmod 1$. There is **zero global rational head**. Moreover $|u(n)| \le C_u K_*^{\Omega(n)}$ yields a fractional moment $\eta_0 = \log(3/2)/\log K_* \in (0,1]$ such that $\sum_{n\le x}|u(n)|^{\eta_0} \ll x e^{A(x)/2}$ (`lem:active-mean`).
2. **Finite active prime-value labels (prime-identity erasure).** Outside a finite exceptional set $S_0$, primes $p$ are partitioned into finitely many active classes $\mathcal{P}_i$ with *constant* first-power values $G_p(1) = a_i \in \mathbb{Z}_{\ge 2}$ and inactive primes with $G_p(1) = 1$, with divergent reciprocal sum $A(Y) = 2 + \sum_i \sum_{p\le Y, p\in\mathcal{P}_i} 1/p \to \infty$. Consequently (`lem:structure`), on a middle prime window $\mathcal{P}(\lambda, N) = \{p : \lambda^{12} < p \le N^{1/\lambda^4}\}$,
   $$g(m_d+j) = \prod_i a_i^{Z_{t,i}(n)}\, c_{d,t}(s, W_t),$$
   where $Z_{t,i}(n) = \sum_{p\in\mathcal{P}^{(i)}}\mathbf{1}_{p\mid n+t}$ depends **only on the counts** of middle primes—not on which primes divide $n+t$.
3. **Resonant vs. independent dichotomy.**
   - *Independent regime (`thm:I`):* If the classes $\mathcal{I}$ with $a_i, B$ multiplicatively independent carry positive lower mass share $\liminf \sum_{i\in\mathcal{I}} A_i(x)/A(x) > 0$, then the mantissas of $a_i^z B^{-j}$ scatter across thin cells; a decreasing-size local atom bound yields gain $G_s(W,\eta^*) \ge (1-o(1)) M\ell\log_2 B$.
   - *Resonant regime (`thm:zero`):* If every $a_i = c^{\mathsf{t}_i}$ and $B = c^{\mathsf{r}}$, then heights $x = \mathsf{r}j - \sum_i \mathsf{t}_i \omega_i^*(n+j)$ are exact integers, producing zero blocks of frequency $\ge e^{-(\delta(g)+\epsilon)L}$ (forcing nonnormality whenever $\delta(g) < \log B$, e.g. every resonant $B \ge 3$).
4. **Many-window multiplication-table amortization (`prop:frame`, `lem:Frest`).** Sample one $n \in (DY, 2DY]$ in a residue class $s \bmod L^*$ ($D = \lfloor e^{\sqrt{\log\lambda}}\rfloor$, $M = |\mathbb{Z}\cap(D/2,D]| \asymp D/2$) and read $M$ dilated windows $m_d = \lceil n/d \rceil$ of length $\ell = \lfloor \lambda^2 \rfloor$. The read offsets $\mathcal{R}_s = \{t \in [0, D(L'+1)] : \exists d\in\mathcal{D},\, d\mid s+t\}$ have average density $\rho_{\rm div}(D) \le C_E(\log D)^{-1/16} \to 0$ (Ford/Erdős multiplication table). Each read offset's shared remainder $W_t = ((V_{t,i})_i, Q_t, E_t^{\rm cap})$ costs only $O(\log\nu)$ bits (`lem:var`), so the total joint remainder cost is
   $$\frac{1}{L^*}\sum_s H_{N,s}(W) \ll M\ell\cdot \rho_{\rm div}(D)\log\nu = o(M\ell).$$
   Meanwhile, unshared rough sites (density $\varrho \asymp 1/\log D$) each deliver $\gtrsim \log D$ digits of entropy via independent Poisson counts $Z^*_{t,i}$ (coupling error $4\lambda^{-4}$).
5. **Truncated tail/carry recovery (`lem:tail`, eq. `frame:recovery`).** Truncating each window at $L' = \ell + H_0$ ($H_0 = \lceil 4\lambda/(\eta_0\log B)\rceil = o(\ell)$) leaves tail $|\sum_{j>L'} u(m_d+j)B^{-j}| < B^{-\ell}$ off an event of probability $\le 1/\nu$, so each true word determines its truncated model word up to at most $3$ carry choices, costing $\le 1 + 2M + \nu^{-1} M\ell\log_2 B = o(M\ell)$ bits.

---

### 1.2 Target Selection and Exact Source-to-Target Mapping

We map Ringer's seven objects onto two open, strictly non-Lambert roster constants:

- **Leader target (`BC-09`): $\ln 2$**, examined in both its classical binary expansion $\ln 2 = \sum_{n\ge 1} \frac{1}{n 2^n}$ ($B=2$, base-4 aligned) and its classical ternary expansion $\ln 2 = 2\operatorname{atanh}(1/3) = \sum_{k\ge 0} \frac{2}{(2k+1)3^{2k+1}}$ ($B=3$).
- **Second non-Lambert candidate (`BC-31`): Euler's fourth power $E_2^4 = \prod_{k\ge 1}(1-2^{-k})^4 = \sum_{n\ge 0} a_4(n) 2^{-n}$** ($B=2$). Writing $\eta(6\tau)^4 = q\prod_{k\ge 1}(1-q^{6k})^4 = \sum_{m\ge 1} c(m) q^m$, we have $a_4(n) = c(6n+1)$. This is a weight-$2$, level-$36$ CM Hecke newform (associated to the elliptic curve $y^2 = x^3 + 1$ with CM by $\mathbb{Z}[\omega]$), **not** a Lambert series. It is the sharpest possible non-Lambert stress test because it **satisfies** Ringer's integrality, exact multiplicativity (on $m = 6n+1$), and polynomial-growth hypotheses, isolating the exact mechanism boundary.

| Ringer source object | `BC-09`: $\ln 2 = \sum_{n\ge 1} \frac{1}{n 2^n}$ (and $2\operatorname{atanh}(1/3)$) | `BC-31`: $E_2^4 = \sum_{n\ge 0} c(6n+1) 2^{-n}$ |
|---|---|---|
| **1. Arithmetic coefficient & active prime values** | $u(n) = 1/n \in \mathbb{Q}\setminus\mathbb{Z}$ (or $2/(2k+1)$ in base $3$). **Not integer** and **not multiplicative in $G_p(1) = a_i$**: dividing by $p$ shrinks magnitude by $p^{-1}$, depending on the *value* of $p$ itself rather than a fixed integer $a_i \ge 2$. | $c(m)$ for $m = 6n+1$ is an **exact integer multiplicative function** with $c(p) = 0$ for $p \equiv 2 \pmod 3$, $c(p) = 2a_p$ ($p = a_p^2 + 3b_p^2$, $a_p \equiv 1 \pmod 3$) for $p \equiv 1 \pmod 3$, and $c(p^v) = c(p)c(p^{v-1}) - p c(p^{v-2})$. **Fails finite active values**: $|c(p)| \le 2\sqrt{p}$ takes unbounded signed values and vanishes on half the primes ($\delta(c) = 0$). |
| **2. Shifted position or height** | Shifting by $b^m$ does **not** clear $n \le m$: $b^m \ln 2 = H_m + \tau_m$ retains a **global rational head** $H_m$ with odd denominator $q_m = \operatorname{odd}(\operatorname{lcm}(1,\dots,m)) = \exp(m + o(m))$. The tail $\tau_m \sim c/m$ is smooth and monotone, with zero local prime-height variation. | **Passes cleanly**: $c(6n+1) \in \mathbb{Z}$ clears $n \le m$ modulo $1$ identically ($2^m E_2^4 \equiv \sum_{j\ge 1} c(6(m+j)+1)2^{-j} \pmod 1$). However, the shifted bit-height of term $n$ is $n - \log_2|c(6n+1)| \approx n - \frac12\log_2(6n+1)$, shifting backward by $\Theta(\log n)$ bits rather than Ringer's $O(\log\log n)$ heights. |
| **3. Random sample** | Uniform cut $m \in (Y, 2Y]$, or $M$ dilated cuts $m_d = \lceil n/d \rceil$ for $n \in (DY, 2DY]$ with exact weights $1/(DY)$ (or $\mu_N$). | Uniform $m \in (Y, 2Y]$, or $M$ dilated positions $m_d = \lceil n/d \rceil$ with $6(m_d+j)+1 = \frac{6n+6t_d+6dj+d}{d}$ (linear form $6(n+t_d+dj)+d$ in $n$). |
| **4. Independent comparison data** | **Fails at the full series:** $H_m$ is a single deterministic rational sum over all $k \le m$; no independent Poisson coupling governs $\{H_{m_d}\}_{d\in\mathcal{D}}$. **Partial substitute:** splitting off a Stoneham normal core ($S = \alpha(2,3)$ in base 4, or $S = 2\alpha(3,5)$ in base 3) provides a provably normal marginal ($H(S_\ell) \to \ell\log_2 b$), but with **no joint independence** from the remaining tail $R$. | Prime divisibility $Z_t(n) = \sum_{p\in\mathcal{P}} \mathbf{1}_{p\mid 6(n+t)+d}$ *does* couple to independent Poisson variables by `lem:model`, **but** the coefficient $c(6(m_d+j)+1)$ is **not** determined by the count $Z_t$: knowing $p \mid m$ leaves $c(p) = 2a_p \in [-2\sqrt{p}, 2\sqrt{p}]$ (sign and magnitude) uncoupled from the count model. |
| **5. Shared remainder** | For $X = S + R$, the remainder $R$ is an infinite non-lacunary tail whose words $\mathbf{R} = (R^{(1)},\dots,R^{(M)})$ across $M$ windows have no proved joint entropy bound below $M\ell\log_2 b$; by Theorem 1.1 below, an avoiding remainder only needs $H(\mathbf{R}) \ge M\ell\log_2(b/(b-1))$. | Conditioning on Ringer's count $Z_t$ forces $W_t$ to record the **actual values** $c(p) = 2a_p$ of every active prime $p \in \mathcal{P}(\lambda, N)$ dividing $6(m_d+j)+1$. Since $p > \lambda^{12}$ up to $N^{1/\lambda^4}$ has $\Theta(\log p)$ bits of identity information, $H(W_t) = \Omega(\log N / \lambda^4)$ bits per prime divisor, blowing up $H(W)/(M\ell) \to \infty$ (violating $H(W) = o(M\ell)$). |
| **6. Truncated carry** | At cut $m$, tail $\tau_m \in [\tau_m^-, \tau_m^+]$ has width $\frac{1}{36(m+2)}$ (ternary $2\operatorname{atanh}(1/3)$) or $O(m^{-1})$ (binary). In a $k$-summand split $X = S + R_1 + \dots + R_{k-1}$, incoming carries $c \in \{0,\dots,k-1\}$ expand avoiding sets to $V_\ell^{(k)}(A)$ (Theorem 1.2). | Because $|c(6n+1)| \le \tau(6n+1)\sqrt{6n+1}$ (elementary CM bound: at most $\tau(m)$ ideals of norm $m$ in $\mathbb{Z}[\omega]$, each of modulus $\sqrt{m}$), the tail $\sum_{j > L'} |c(6(m+j)+1)| 2^{-j} \ll \sqrt{m+L'}\,2^{-L'}$ **does** decay geometrically after $H_0 \approx \frac12\log_2 m$ guard bits! Yet $H_0 = \Theta(\log Y) \gg \ell = (\log\log Y)^2$ violates Ringer's $H_0 = o(\ell)$ window condition! |
| **7. Local to global conclusion** | Blocked: without a proved bound $H(\mathbf{R},\mathbf{C}) < H(\mathbf{S}) - M\ell\log_2(b-1)$ on infinitely many cuts, single- or multi-window entropy cannot cross the missing-digit threshold. | Blocked on **both** ends: Ringer's normality route fails by prime-identity entropy & $H_0 \gg \ell$, while the $E_2^2$ sparsity route (`GF-04`/`GF-12`) fails because burst width $\frac12\log_2 n$ exceeds the Landau–Wirsing mean gap $\asymp \sqrt{\log n}$, creating $\Theta(\sqrt{\log n}) \to \infty$ overlapping signed bursts per bit column. |

---

### 1.3 What fails in the fourth-power transfer

The coefficients at $m=6n+1$ of the weight-two CM form are multiplicative in $m$, not in $n$. Split primes need not contribute the same first-prime value. For instance the values at 7 and 13 are $-4$ and $2$. Thus the proposed prime count alone does not determine the coefficient. This is a failure of that factorization. It does not lower-bound the joint entropy of the unexplained terms. The draft also assumed typical two-sided square-root coefficient sizes on the whole support and used them to assert a necessary guard width and a burst-overlap law. Those claims are withdrawn. See [the detailed critique](../Reviews/Transfer.md).

## 2. Exact Joint Multi-Window Carry Entropy & Scope Countermodels

To answer E1's core operational question—*can counting jointly across $M$ windows before conditioning on a shared remainder push ternary entropy above $1$ bit per place, and when can a single shared hidden variable cancel every prediction?*—we establish three exact theorems.

### 2.1 Theorem 1.1 · Exact Multi-Window Joint Carry-Entropy Conservation and Fano Recurrence Criterion

**Theorem 1.1 (Paper proof).**
Fix an integer base $b \ge 3$, a digit $d_* \in \{0,\dots,b-1\}$, $A = \{0,\dots,b-1\}\setminus\{d_*\}$, and a real decomposition $X = S + R$ ($S, R \in [0, 1)$). Let $(\Omega, \mathbb{P})$ be any finite probability space of sample indices, and let $m_1, \dots, m_M : \Omega \to \mathbb{Z}_{\ge 0}$ be $M \ge 1$ window starts of common length $\ell \ge 1$. For each $d \in \{1,\dots,M\}$, let
$$S^{(d)} = \bigl\lfloor b^\ell \{b^{m_d} S\} \bigr\rfloor,\quad R^{(d)} = \bigl\lfloor b^\ell \{b^{m_d} R\} \bigr\rfloor,\quad X^{(d)} = \bigl\lfloor b^\ell \{b^{m_d} X\} \bigr\rfloor \in \mathbb{Z}/b^\ell\mathbb{Z},$$
and let $C^{(d)} = \bigl\lfloor \{b^{m_d+\ell} S\} + \{b^{m_d+\ell} R\} \bigr\rfloor \in \{0, 1\}$ be the exact incoming carry from positions beyond $m_d + \ell$. Set $\mathbf{S} = (S^{(d)})_{d=1}^M$, $\mathbf{R} = (R^{(d)})_{d=1}^M$, $\mathbf{X} = (X^{(d)})_{d=1}^M$, $\mathbf{C} = (C^{(d)})_{d=1}^M$. All entropies are in bits.

1. **Exact Conservation Law.** For every $d$, $X^{(d)} \equiv S^{(d)} + R^{(d)} + C^{(d)} \pmod{b^\ell}$. Because $\mathbf{S} \mapsto \mathbf{X}$ is a bijection given $(\mathbf{R}, \mathbf{C})$, we have $H(\mathbf{S}, \mathbf{R}, \mathbf{C}) = H(\mathbf{X}, \mathbf{R}, \mathbf{C})$, and therefore identically:
   $$H(\mathbf{X}) - H(\mathbf{S}) = H(\mathbf{R}, \mathbf{C} \mid \mathbf{S}) - H(\mathbf{R}, \mathbf{C} \mid \mathbf{X}).$$
   Equivalently, on a uniform sample $\Omega$ of size $N$, letting $\Pi(U) = \prod_u c_U(u)^{c_U(u)}$ (where $c_U(u) = \#\{\omega \in \Omega : U(\omega) = u\}$), $\Pi(\mathbf{S},\mathbf{R},\mathbf{C}) = \Pi(\mathbf{X},\mathbf{R},\mathbf{C})$ holds as an exact integer identity.
2. **Operational Multi-Window Recurrence Threshold.** Let $q_d = \mathbb{P}(X^{(d)} \notin A^\ell)$ be the probability that window $d$ contains digit $d_*$, and $\bar q = \frac{1}{M}\sum_{d=1}^M q_d$. Define the **joint carry-adjusted excess per place**
   $$\Delta := \frac{H(\mathbf{S}) - H(\mathbf{R}) - H(\mathbf{C} \mid \mathbf{R})}{M\ell} - \log_2(b - 1).$$
   Then
   $$\Delta \le \frac{h_2(\bar q)}{\ell} + \bar q\,\log_2\!\left(\frac{b}{b-1}\right).$$
   In particular, **$\Delta > 0$ strictly forces $\bar q > 0$** (at least one sampled window must contain $d_*$). Moreover, for a $k$-summand decomposition ($C^{(d)} \in \{0,\dots,k-1\}$), $H(\mathbf{C} \mid \mathbf{R}) \le M\log_2 k$, so if $\mathbf{R}$ is determined by a shared hidden variable $W$, then
   $$\frac{H(\mathbf{S})}{M\ell} - \frac{H(W)}{M\ell} - \frac{\log_2 k}{\ell} > \log_2(b-1) \quad\Longrightarrow\quad \bar q > 0.$$
   For ternary $b = 3$, $\log_2(b-1) = 1$, so the exact sufficient threshold is $H(\mathbf{S}) - H(\mathbf{R}, \mathbf{C}) > M\ell$ bits (**strictly more than $1$ bit per ternary place after charging $(\mathbf{R}, \mathbf{C})$ jointly once**).

*Proof.* (1) $b^{m_d+\ell} X = b^{m_d+\ell} S + b^{m_d+\ell} R$ implies $\lfloor b^\ell \{b^{m_d} X\} \rfloor \equiv \lfloor b^\ell \{b^{m_d} S\} \rfloor + \lfloor b^\ell \{b^{m_d} R\} \rfloor + \lfloor \{b^{m_d+\ell} S\} + \{b^{m_d+\ell} R\} \rfloor \pmod{b^\ell}$. Thus $(\mathbf{S}, \mathbf{R}, \mathbf{C}) \leftrightarrow (\mathbf{X}, \mathbf{R}, \mathbf{C})$ is a bijection, giving $H(\mathbf{S}, \mathbf{R}, \mathbf{C}) = H(\mathbf{X}, \mathbf{R}, \mathbf{C})$; expanding both sides by the chain rule yields the identity.
(2) By subadditivity and conditioning, $H(\mathbf{X}) \ge H(\mathbf{X} \mid \mathbf{R}, \mathbf{C}) = H(\mathbf{S} \mid \mathbf{R}, \mathbf{C}) \ge H(\mathbf{S}) - H(\mathbf{R}, \mathbf{C}) = H(\mathbf{S}) - H(\mathbf{R}) - H(\mathbf{C} \mid \mathbf{R})$. On the upper side, conditioning $X^{(d)}$ on the indicator $E_d = \mathbf{1}_{X^{(d)} \notin A^\ell}$ (with $\mathbb{P}(E_d=1) = q_d$) gives
$$H(X^{(d)}) \le h_2(q_d) + (1 - q_d)\ell\log_2(b-1) + q_d\log_2\bigl(b^\ell - (b-1)^\ell\bigr) \le h_2(q_d) + \ell\log_2(b-1) + q_d\ell\log_2\!\left(\frac{b}{b-1}\right).$$
Summing over $d=1,\dots,M$, using $H(\mathbf{X}) \le \sum_{d=1}^M H(X^{(d)})$ and concavity of $h_2$, and dividing by $M\ell$ yields the bound. If $\bar q = 0$, the right-hand side is $0$, contradicting $\Delta > 0$. $\square$

---

### 2.2 Theorem 1.2 · Exact Interior-vs-Outer Carry-Set Cardinality Law

When carries are unknown ($C^{(d)} \in \{0, 1\}$), an avoiding window $X^{(d)} \in A^\ell$ restricts the sum $S^{(d)} + R^{(d)} \bmod b^\ell$ to the **carry-expanded avoiding set**
$$V_\ell^{(2)}(A) := A^\ell \cup (A^\ell - 1) \pmod{b^\ell},$$
whose complement $P_\ell^{(2)}(A) := (\mathbb{Z}/b^\ell\mathbb{Z}) \setminus V_\ell^{(2)}(A)$ is the set of **carry-protected shifts** (shifts where $X^{(d)}$ is guaranteed to contain $d_*$ regardless of the incoming carry).

**Theorem 1.2 (Exact Interior-vs-Outer Carry Penalty; Paper proof).**
For every base $b \ge 3$, every omitted digit $d_* \in \{0,\dots,b-1\}$, and every window length $\ell \ge 1$:
$$|V_\ell^{(2)}(A)| = \begin{cases} b\,(b-1)^{\ell-1} & \text{if } d_* \in \{0,\, b-1\} \text{ (outer digit)}, \\[6pt] \dfrac{(b-1)^{\ell+1} - 1}{b - 2} & \text{if } 1 \le d_* \le b - 2 \text{ (interior digit)}. \end{cases}$$
In particular, for **ternary middle trit $d_* = 1$** ($b = 3$, $A = \{0, 2\}$):
- $|V_\ell^{(2)}(\{0,2\})| = 2^{\ell+1} - 1$, whereas for outer trits $d_* \in \{0, 2\}$, $|V_\ell^{(2)}(A)| = 3\cdot 2^{\ell-1}$.
- At $\ell = 1$, both outer and interior trits give $|V_1^{(2)}(A)| = 3$ (zero carry-protected single-trit shifts). At $\ell = 2$, outer trits already leave $9 - 6 = 3$ carry-protected shifts, whereas middle trit $d_* = 1$ leaves only $9 - 7 = 2$ carry-protected shifts ($\{4, 5\} \bmod 9$).

*Proof of Theorem 1.2.* Since $|V_\ell^{(2)}(A)| = 2(b-1)^\ell - |A^\ell \cap (A^\ell - 1) \bmod b^\ell|$, we count $x = x_1\cdots x_\ell \in A^\ell$ such that $x + 1 \bmod b^\ell \in A^\ell$.
- If $d_* = 0$ ($0 \notin A$): $x_\ell = b-1$ forces last digit $0 \notin A$ in $x+1$, impossible. Thus $x_\ell \in \{1,\dots,b-2\}$ ($b-2$ choices) and the prefix $x_1\cdots x_{\ell-1} \in A^{\ell-1}$ is arbitrary, giving overlap $(b-2)(b-1)^{\ell-1}$ and $|V_\ell^{(2)}| = (2(b-1)-(b-2))(b-1)^{\ell-1} = b(b-1)^{\ell-1}$.
- If $d_* = b-1$ ($b-1 \notin A$): $x_\ell = b-1$ cannot occur; $x_\ell \in \{0,\dots,b-3\}$ ($b-2$ choices), giving the same overlap $(b-2)(b-1)^{\ell-1}$ and $|V_\ell^{(2)}| = b(b-1)^{\ell-1}$.
- If $1 \le d_* \le b-2$ (both $0, b-1 \in A$): either $x = (b-1)^\ell$ (so $x+1 \equiv 0^\ell \in A^\ell$, $1$ overlap), or $x$ ends in $u(b-1)^k$ for some $0 \le k \le \ell-1$ with $u \in A \setminus \{b-1, d_*-1\}$ ($b-3$ choices, since $u+1 \in A$ excludes $d_*-1$ and $b-1$) and arbitrary prefix in $A^{\ell-1-k}$ (giving $x+1$ ending in $(u+1)0^k \in A^{k+1}$). Summing gives overlap $1 + (b-3)\sum_{j=0}^{\ell-1}(b-1)^j = 1 + \frac{b-3}{b-2}((b-1)^\ell - 1)$, whence
  $$|V_\ell^{(2)}(A)| = 2(b-1)^\ell - 1 - \frac{b-3}{b-2}\bigl((b-1)^\ell - 1\bigr) = \frac{(b-1)^{\ell+1} - 1}{b-2}. \quad\square$$

**Operational consequence.** For every $\ell \ge 2$, omitting an interior digit is **strictly easier to hide behind carries** than omitting an outer digit:
$$\frac{|V_\ell^{(2)}(A_{\rm int})|}{|V_\ell^{(2)}(A_{\rm out})|} \longrightarrow \frac{(b-1)^2}{b(b-2)} > 1.$$
For ternary $b = 3$, this ratio tends to **$4/3$** (an extra $\log_2(4/3) \approx 0.41504$ bits of carry slack per window for middle trit $1$ relative to outer trits $0, 2$). At $\ell = 2$ for ternary middle trit $1$, $k$-summand splits ($c \in \{0,\dots,k-1\}$) leave $|P_2^{(k)}(\{0,2\})| = 5, 2, 1, 0$ protected shifts out of $9$ for $k = 1, 2, 3, 4$ (verified by brute force in [transfer.py](transfer.py), 50 exact checks across $b \in \{3,4,5\}$). Thus splitting a ternary target into $k \ge 4$ summands completely extinguishes length-2 carry-protected shifts.

---

### 2.3 Theorem 1.3 · Exact Ternary Normal-Core Split of $\ln 2$ and Shared-Hidden-Variable Countermodels

**Proposition 1.3a (Exact ternary Stoneham decomposition of $\ln 2$; Paper proof + External input).**
From $\ln 2 = 2\operatorname{atanh}(1/3) = \sum_{k\ge 0} \frac{2}{(2k+1)3^{2k+1}}$, extracting the odd powers $2k+1 = 5^j$ ($j \ge 1$) yields the exact positive decomposition
$$\ln 2 = S + R_{\rm tern}, \qquad S := 2\alpha(3, 5) = \sum_{j \ge 1} \frac{2}{5^j\,3^{5^j}}, \qquad R_{\rm tern} := \sum_{\substack{m \ge 1\text{ odd}\\ m \notin \{5^j : j\ge 1\}}} \frac{2}{m\,3^m}.$$
Because $\gcd(3, 5) = 1$, $\alpha(3, 5)$ is normal in base $3$ (Stoneham 1973; Bailey–Crandall 2002; **External input**), and multiplication by $2$ preserves base-$3$ normality (`normal_affine_rat_iff`, **Kernel-verified** in baseline). Hence the core $S$ unconditionally reveals $\log_2 3 \approx 1.58496 > 1$ bit per ternary place on every sufficiently long prefix—exceeding the $1$-bit missing-trit threshold by $\log_2(3/2) \approx 0.58496$ bits/trit. More generally, any finite set of primes $p_1,\dots,p_r \ge 5$ yields pairwise disjoint base-$3$ normal subseries $2\alpha(3, p_i)$ inside $\ln 2$.

**Theorem 1.3b (Three Shared-Hidden-Variable Cancellation Countermodels; Paper proof + Finite certificate).**
Even when the normal core $S$ reveals full entropy $\log_2 b$ per place on all $M$ windows simultaneously, **the remainder $R$ alone—or a single shared hidden variable $W$ generating $R$—can extinguish the target digit completely unless an arithmetic upper bound strictly caps $H(\mathbf{R}, \mathbf{C})$**:

1. **Zero-carry deterministic avoider on the true core $S = 2\alpha(3,5)$ (base $3$, $d_* = 1$).** Define $R_{\rm zc} = \sum_{j\ge 1} r_j 3^{-j}$ by $r_j = \mathbf{1}_{s_j = 1}$ where $s_j \in \{0,1,2\}$ are the ternary digits of $S$. Then $s_j + r_j \in \{0, 2\}$ for every $j \ge 1$, so **every carry vanishes identically ($C^{(d)} \equiv 0$, $H(\mathbf{C}) = 0$)**, $X = S + R_{\rm zc}$ omits trit $1$ completely, and $H(R_{\rm zc})/N \to h_2(1/3) = \log_2 3 - 2/3 \approx 0.91830$ bits/trit. Certified on the exact first $160$ trits of $2\alpha(3,5)$ (which contain $54$ ones) and verified against the exact integer conservation law $\Pi(\mathbf{S},\mathbf{R},\mathbf{C}) = \Pi(\mathbf{X},\mathbf{R},\mathbf{C})$ on $M=2$ dilated windows in [transfer.py](transfer.py).
2. **Exact capacity-achieving single-hidden-variable countermodel (base $4$, $A = \{0, 2\}$, $M \ge 1$).** Let $\mathbf{S} = (S^{(1)},\dots,S^{(M)})$ be uniform on $(\mathbb{Z}/4^\ell\mathbb{Z})^M$ ($H(\mathbf{S}) = 2M\ell$ bits). Define a single shared hidden variable $W \in (\{0,1\}^\ell)^M$ recording the parity of each base-$4$ digit of $\mathbf{S}$, and set $\mathbf{R} = W$, $\mathbf{C} = \mathbf{0}$. Then $\mathbf{X} = \mathbf{S} + \mathbf{R} \bmod 4^\ell$ is uniform on $\{0,2\}^{M\ell}$, $H(\mathbf{X}) = M\ell$, $H(\mathbf{R},\mathbf{C}) = H(W) = M\ell = M\ell\log_2(4/2)$, and $I(\mathbf{X}; \mathbf{R}, \mathbf{C}) = 0$. This **attains exact equality** in Theorem 1.1: $H(\mathbf{X}) = H(\mathbf{S}) - H(\mathbf{R}, \mathbf{C})$ (verified in exact integers for $M=2, \ell=1$ in [transfer.py](transfer.py)).
3. **Subsum-cancellation countermodel (base $3$, $M \ge 1$).** Let $\mathbf{S}_1, \mathbf{S}_2$ be independent uniform cores on $(\mathbb{Z}/3^\ell\mathbb{Z})^M$ (modeling two independent normal subfamilies, e.g. $2\alpha(3,5)$ and $2\alpha(3,7)$). Every proper subsum $\mathbf{S}_1$, $\mathbf{S}_2$, and $\mathbf{S}_1 + \mathbf{S}_2 \bmod 3^\ell$ is exactly uniform on $(\mathbb{Z}/3^\ell\mathbb{Z})^M$ (revealing $\log_2 3 > 1$ bit/trit). Yet adding the single shared remainder $r_j = \mathbf{1}_{(s_{1,j}+s_{2,j})\bmod 3 = 1}$ yields $\mathbf{X} \in \{0,2\}^{M\ell}$ with zero occurrences of trit $1$ (verified on all $81$ states for $M=2, \ell=1$ in [transfer.py](transfer.py)).

The countermodels show that the normal core alone does not force the result. A suitable joint conditional entropy saving would suffice. Failure of this sufficient test does not rule out other mechanisms.

## 3. E2 · Representation Search for $\ln 2$ and $\pi$ Through the Final Addition

We contrast four exact representations of $\ln 2$ alongside BBP $\pi$, separating normal subfamilies, pure-radix $K_b$ subseries, and the actual infinite remainder, and proving two general obstructions plus an exact carry-invariance comparison.

### 3.1 Four-Way Representation Comparison for $\ln 2$ (and BBP $\pi$)

| Representation | Exact identity & decomposition | Precision slope $\kappa$ (bits/step) | Odd denom. slope $\rho$ (nat/bit) | Clearing delay $\delta$ | Tail sign & $r=0$ width $\Delta_N^{(0)}$ | Unavoidable carry choices in split |
|---|---|---|---|---|---|---|
| **R1 · Classical binary** (`BC-09`) | $\ln 2 = \sum_{n\ge 1} \frac{1}{n 2^n} = \alpha(2,3) + \sum_{a\ge 0}\frac{1}{2^{a+2^a}} + R_{\rm bin}$ | $1$ | $1$ | $0$ | Positive monotone; $\Delta_N^{(0)} = O(N^{-1})$ | $2$ (2-way) or $3$ (3-way) |
| **R2 · Classical ternary** ($2\operatorname{atanh}(1/3)$) | $\ln 2 = \sum_{k\ge 0}\frac{2}{(2k+1)3^{2k+1}} = 2\alpha(3,5) + \sum_{a\ge 0}\frac{2}{3^{a+3^a}} + R_{\rm tern}$ | $\log_2 3$ (1 trit/step) | $1/\ln 3 \approx 0.9102$ (trits/trit) | $0$ | Positive monotone; $\Delta_N^{(0)} = \frac{1}{36(N+2)}$ | $2$ (2-way: $|V_\ell^{(2)}| = 2^{\ell+1}-1$) |
| **R3 · 2-node signed** (CC-01 class) | $\ln 2 = -2\ln(1-\frac{1}{4}) + \ln(1+\frac{1}{8}) = 2\sum \frac{1}{k 4^k} + \sum \frac{(-1)^{k-1}}{k 8^k}$ | $6$ (cuts $3m, 2m$) | $1/2$ | $0$ | Signed oscillating; $\Delta_m^{(0)} = O(m^{-1})$ | Signed carry $\{-1,0,1\}$; $L_1$ weight $= 3$ |
| **R4 · Phase 42 searched** (24-node witness) | $\ln 2 = \sum_{i=1}^{24} a_i \ln(1 + j_i/2^{k_i})$, cutoffs $h_i n$ ($h_i \in \{1,2\}$) | $14$ | $1/14$ | **$4/7$** ($K=22$) | Signed oscillating; nonzero parity tails | $24$ signed nodes, $\sum |a_i| = 41{,}778$, $C_2 = -6318$ |
| **R5 · BBP $\pi$** (`BC-08`, base $16$) | $\pi = \sum_{k\ge 0} 16^{-k}\!\left(\frac{4}{8k+1}-\frac{2}{8k+4}-\frac{1}{8k+5}-\frac{1}{8k+6}\right)$ | $4$ (1 hex/step) | $\approx 1/2$ (odd $8k+r$) | $0$ | Positive monotone ($c_k > 0$); $\Delta_N^{(0)} = O(N^{-2})$ | $1$ single positive tail (no sub-split needed for direct cuts) |

*Key structural takeaway from contrasting classical (R1, R2, R5) against searched (R3, R4):*
The Phase 42 24-node searched representation (R4) reduces the odd-denominator growth rate $\rho$ by **$14\times$** (from $1$ to $1/14$), beating CC-01's $1/2$ combined rate. However, **through the final addition** it pays three steep costs: (i) a linear binary clearing delay $\delta = 4/7$ ($K=22$ vs. $\kappa=14$), so $2^{14n} S_n$ is not cleared modulo $q_n$ until $8n$ bits later; (ii) a huge signed weight norm $\sum |a_i| = 41{,}778$, making individual node subsums cancel violently; and (iii) **it still cannot remove the exponential odd-denominator barrier**, as Theorem 2.1 proves for *every* finite logarithmic representation.

---

### 3.2 Theorem 2.1 · Universal Positive Odd-Denominator Floor for All Finite Log Representations

**Theorem 2.1 (Universal Exponential Odd-Denominator Floor; Paper proof + External input).**
Let $\ln 2 = \sum_{i=1}^k a_i \ln(1 + x_i)$ be **any** finite rational logarithmic identity with $a_i \in \mathbb{Q}\setminus\{0\}$, $x_i \in \mathbb{Q}$ satisfying $0 < |x_i| < 1$, and positive integer cutoff slopes $h_i \ge 1$. Let $S_n = \sum_{i=1}^k a_i \sum_{j=1}^{h_i n} \frac{(-1)^{j-1} x_i^j}{j}$. Set
$$M_1 := \sum_{i=1}^k \frac{|a_i|}{1 - |x_i|},\qquad s_{\max} := \max_{1\le i\le k} |x_i| < 1,\qquad h_{\min} := \min_{1\le i\le k} h_i,$$
and choose any integer $m_0 \ge 1$ such that $\frac{M_1 s_{\max}^{m_0+1}}{m_0+1} < \frac{1}{3}$ (since $\ln 2 > \frac{2}{3}$, $\frac{1}{3} < \frac{1}{2}\ln 2$). Define $t_0 := h_{\min} / m_0 > 0$. Then:
1. For every $t \in (0, t_0]$, the Phase 40/42 prime-band function $R(t) = \sum_{i=1}^k a_i \sum_{j=1}^{\lfloor h_i/t \rfloor} \frac{(-1)^{j-1} x_i^j}{j}$ satisfies $R(t) > \frac{1}{2}\ln 2 > \frac{1}{3} > 0$, hence **$R(t) \ne 0$ identically on $(0, t_0]$**.
2. Consequently, by the prime-band Fermat reduction and the Prime Number Theorem (**External input**), the odd denominator $q_n = \operatorname{den}_{\rm odd}(S_n)$ satisfies
   $$\liminf_{n\to\infty} \frac{\ln q_n}{n} \ge t_0 > 0.$$

*Proof.* For any $t \in (0, t_0]$, every node has $\lfloor h_i / t \rfloor \ge \lfloor h_{\min}/t_0 \rfloor = m_0$. Using the exact geometric remainder bound for $\ln(1+x_i)$,
$$|R(t) - \ln 2| \le \sum_{i=1}^k |a_i|\sum_{j > \lfloor h_i/t \rfloor} \frac{|x_i|^j}{j} \le \sum_{i=1}^k \frac{|a_i|\,|x_i|^{m_0+1}}{(m_0+1)(1 - |x_i|)} \le \frac{M_1 s_{\max}^{m_0+1}}{m_0+1} < \frac{1}{3} < \frac{\ln 2}{2}.$$
Hence $R(t) > \frac{1}{2}\ln 2 > 0$ on $(0, t_0]$. On every sub-interval $I = (t_1, t_2] \subset (0, t_0]$ where $\lfloor h_i / t \rfloor$ is constant for all $i$, $R(t)$ is a single nonzero rational number $r_I \ne 0$. For every odd prime $p \in (t_1 n, t_2 n]$ with $p^2 > n \max_i h_i$ not dividing the finitely many coefficient/node denominators or the numerator of $r_I$, Fermat's Little Theorem gives $p S_n \equiv r_I \not\equiv 0 \pmod p$, so $p \mid q_n$. Summing $\ln p$ over all such cells in $(\epsilon, t_0]$ via PNT and letting $\epsilon \downarrow 0$ gives $\liminf_{n\to\infty} (\ln q_n)/n \ge t_0$. $\square$

*Finite certificate ([transfer.py](transfer.py)):* For Phase 42's 24-node witness, exact rational arithmetic verifies $\prod_{i=1}^{24}(1+x_i)^{a_i} = 2$, vanishing top-group first moment, $C_2 = -6318$, $\sum |a_i| = 41{,}778$, and exact tail $< 1/3$ at both $t_0 = 1/3$ and $t = 1$ (confirming $\alpha \ge 1$, matching $\rho = 1/14$).

---

### 3.3 Theorem 2.2 · Exact Carry-Invariant Positions Under All Admissible Tail Completions

For ternary $\ln 2 = 2\operatorname{atanh}(1/3)$ at odd cuts $N = 2m+1$, write $3^N \ln 2 = H^{\rm tern}_N + \tau^{\rm tern}_N$ with
$$H^{\rm tern}_N = \sum_{k=0}^m \frac{2\cdot 3^{N-(2k+1)}}{2k+1},\qquad \tau^{\rm tern}_N = \sum_{r\ge 1} \frac{2}{(N+2r)\,3^{2r}}.$$
Because every term is positive and $N+2r \ge N+2$, we have the **exact $r=0$ certified tail enclosure**
$$\tau_N^- := \frac{2}{9(N+2)} < \tau^{\rm tern}_N < \frac{2}{N+2}\sum_{r\ge 1} 9^{-r} = \frac{1}{4(N+2)} =: \tau_N^+, \qquad \Delta_N^{(0)} := \tau_N^+ - \tau_N^- = \frac{1}{36(N+2)}.$$
Therefore:
- **Sign invariance (for Phase 68's S1 observable $u_N = \sin(\pi 3^N \ln 2)$):** The parity of $\lfloor 3^N \ln 2 \rfloor$ is invariant under *all* admissible tail completions $\tau \in [\tau_N^-, \tau_N^+]$ whenever $\lfloor H^{\rm tern}_N + \tau_N^- \rfloor = \lfloor H^{\rm tern}_N + \tau_N^+ \rfloor$ (equivalently $\{H^{\rm tern}_N + \tau_N^-\} < 1 - \frac{1}{36(N+2)}$).
- **$L$-trit cylinder invariance:** The $L$-trit word after position $N$ is invariant under all admissible completions whenever $\lfloor 3^L(H^{\rm tern}_N + \tau_N^-) \rfloor = \lfloor 3^L(H^{\rm tern}_N + \tau_N^+) \rfloor$ (width $3^L / (36(N+2))$).
- **BBP $\pi$ comparison:** With $\tau_N^- = \frac{1}{16} c_{N+1}$ and $\tau_N^+ = \frac{1}{(8N+9)(8N+12)}$, the $r=0$ width is $\Delta_N^{(0)} = O(N^{-2})$.

*Finite certificate ([transfer.py](transfer.py), 81 exact checks):* Across the $50$ odd cuts $N = 3, 5, \dots, 101$ of ternary $\ln 2$, **50/50** cuts are sign-invariant, **50/50** are 1-trit carry-invariant (certifying $20$ finite hits of trit $1$), and **50/50** are 2-trit carry-invariant with zero extra tail terms ($r=0$). Across $N = 1,\dots,30$ of BBP $\pi$, **30/30** cuts are 1-hex-digit carry-invariant with $r=0$. *(Finite measurements only—these certify individual cuts without proving an infinite lower bound on hits, because the rational head denominator $Q_N \asymp e^N$ places $H_N$ on a grid of mesh $e^{-N} \ll \Delta_N^{(0)}$.)*

---

### 3.4 Multi-cut comparison

The unlimited sparse-grid claim fails. Common padding moves the relevant prime window. The example at cuts 4 and 10 and the prime 5 in [the audit](../Reviews/Transfer.md) explains the issue. Use the repaired [arbitrary-span result](../D/Boundary.md) with all suffix hypotheses checked.

## 4. Reproducibility & Verification Receipt

All load-bearing finite certificates and exact algebraic checks live in [transfer.py](transfer.py) (portable relative paths only; zero external dependencies; zero floating-point arithmetic; AST self-audit rejecting floats, `assert`, `/`, `**`, `eval`, `exec`).

- **Script SHA-256:** `faca5415e259cdcfa0cfc548614e5c704d3ca37f0d4669f43cdd8040e3c0be31`
- **Commands executed (Windows Python 3.12.2 & Hail Linux `the worker scratch directory`):**
  - Windows: `python3 -I -B transfer.py` and `python3 -I -B -O transfer.py` → both exit code `0`, `TOTAL_EXACT_CHECKS 1224 EXIT_OK`, stdout **byte-identical**.
  - Hail Linux (`the worker scratch directory`): `python3 -I -B transfer.py > out1.txt && python3 -I -B -O transfer.py > out2.txt && cmp -s out1.txt out2.txt` → exit code `0`, `HAIL_BYTE_IDENTICAL=True`, matching SHA-256 and byte-identical stdout.
- **Summary of exact stdout:**
  ```text
  self_audit fixtures= 11 live_guards=4 zero_float=OK
  carry_sets checks= 50 outer=b*(b-1)^(L-1) interior=((b-1)^(L+1)-1)/(b-2)
  joint_entropy checks= 13 stoneham_1s= 54 exact_conservation=OK
  e2_fourth checks= 1035 nonzero_501= 343 zeros_p2mod3= 158 distinct_c_p= 36 max_abs_cp= 106 overlap_band_min_max= 1/7 sum_cov= 1603
  representations checks= 7 p42_L1= 41778 p42_C2= -6318 tail_t1_lt_1_3=OK
  carry_invariant checks= 81 ln2_tern_50_sign_t1_t2= 50/50/50 ln2_cert_trit1_hits= 20 pi_bbp_30_hex= 30
  scut_retention checks= 23 bbp_top_primes_retained= 3
  TOTAL_EXACT_CHECKS 1224 EXIT_OK
  ```
- **Read-only baseline check:** `git -C MathematicsResearch rev-parse HEAD` confirmed unchanged at `2637db3b8255e4ab45e32ef093d5310ae35d345d`. No files outside `E/Transfer.md` and `E/transfer.py` were created or modified.
