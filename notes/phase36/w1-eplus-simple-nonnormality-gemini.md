# Unconditional Binary Simple Nonnormality and the Exact Asymptotic 1/3 Digit Law of Signed Lambert Series $E_+(2^k)$

Phase 36, Wave I — Track D+ (repaired per [R6 review](reviews/r6-eplus-asymmetry-sol.md)). Baseline commit `4f395ec6d521132d9c0a890c9ed2c083138691c0`. Companion zero-float verification and rational certificate script: [`scripts/phase36_eplus_asymmetry.py`](../../scripts/phase36_eplus_asymmetry.py) (standard library only, AST-checked for zero `float` literals, zero `float()` calls, and zero `math` imports; `python -B scripts/phase36_eplus_asymmetry.py` exits with code `0` in ~5 s, incrementing **34,972 check counters**: **28,707 `[exact]`**, **6,258 `[encl]`**, and **7 `[finite]`**).

**Scope, evidence separation, and benchmark disclaimer.**
- Every infinite distributional theorem below (Theorems 1, 2, 3, and Propositions 1–3) is an unconditional **Paper proof** whose sole external analytic input is classical elementary Mertens estimates ($\sum_{p \le x} p^{-1} = \log\log x + M_0 + O(1/\log x)$ and $\sum_{p \le x} (\log p)/p = \log x + O(1)$). Both the upper Selberg square-weight sieve and the lower band-Bonferroni sieve are proved completely self-contained here; **zero** published sieve textbooks, Halász, Bombieri–Vinogradov, Selberg–Delange, Maynard–Tao, Tao–Teräväinen preprints, or GRH hypotheses are used.
- Every numerical constant and explicit $k_0$ threshold in Theorem 2 is a **Finite certificate** computed exclusively with exact integers and `fractions.Fraction` with directed outward rounding (zero floats anywhere in the script, enforced by a built-in AST audit).
- The 6,000-bit prefix frequencies in §6.2 are isolated **Finite measurements** (`[finite]`) only; they are never used inside any proof and serve strictly to illustrate the finite-scale $1/4$ illusion versus the proved asymptotic limit $1/3$.
- Any cross-model review of this note is **not** independent human peer review (`AGENTS.md`, `docs/research-objectives.md`).
- **Benchmark stability:** Nothing in this note modifies `docs/benchmarks/classical-constants.toml` (`BC-01`…`BC-50`), `docs/registry/`, `README.md`, or `site/`. In particular, binary simple normality of $E_+(2)$ (`BC-39`), $E_+(4)$, $E_+(8)$, and $E_+(2^k)$ for $1 \le k \le 77$ remains **Open**.

---

## Results at a Glance

| Theorem | Main Statement | Evidence Label | External Inputs |
| --- | --- | --- | --- |
| **Theorem 1** (§3) | **Exact asymptotic $1/3$ law and asymmetric seam limit for $E_+(2^k)$:** For every fixed binary word $w \in \{0, 1\}^L$ ($L \ge 1$), $\lim_{k \to \infty} \liminf_{N \to \infty} f_w(E_+(2^k); N) = \lim_{k \to \infty} \limsup_{N \to \infty} f_w(E_+(2^k); N) = \frac{2}{3}\mathbf{1}_{w = 0^L} + \frac{1}{3}\mathbf{1}_{w = 1^L}$. In particular, $\lim_{k \to \infty} f_1(E_+(2^k); 2) = \frac{1}{3} < \frac{1}{2}$ (breaking the $0 \leftrightarrow 1$ symmetry barrier `BA-23` of NAF/signed-digit weight methods). | Paper proof | Elementary Mertens estimates |
| **Theorem 2** (§4) | **Explicit certified binary simple nonnormality:** $E_+(2^k)$ is unconditionally **not simply normal in base $2$ for every integer $k \ge 78$** (and $E_+^*(2^k) = \sum_{n \ge 1} \mu^2(n)(2^{kn}+1)^{-1}$ for **every $k \ge 76$**), with certified ladder $k_0 = 713$ (deg 3), $127$ (deg 5), $87$ (deg 7), $80$ (deg 9), **$78$** (deg 11). At $k = 78$, $0.243439 \le \liminf f_1 \le \limsup f_1 \le 0.499198 < \frac{1}{2}$; at $k = 100$, $\liminf f_1 \ge 0.260153 > \frac{1}{4}$ (unconditionally refuting the finite-scale $1/4$ illusion). | Paper proof + Finite certificate | Elementary Mertens estimates |
| **Theorem 3** (§5) | **General signed Lambert families & dyadic-rational spectrum:** Exact large-$k$ double-limit digit-1 laws and unconditional binary simple nonnormality ($k \ge k_0$) for: (a) odd-modulus coprime $E_+^{(M)}(2^k)$ ($\to 1/3$, contrasting with symmetric $E_{+, \rm odd}(2^k)$ at $M = 2 \to 1/2$; the cubic-character $L_\pm(2^k)$ seam limit remains **Open**); (b) signed squarefree $E_+^*(2^k)$ ($\to 1/3$, $k \ge 76$); (c) higher-order $\sum_{n \ge 1} \tau_{2^s-1}(n)(2^{kn}+1)^{-1}$ ($\to (2^{2^s}-1)^{-1}$); (d) general radix $E_{+,b}^*(b^k)$ ($b \ge 3$, $\to \frac{3}{4}\delta_{0^\infty} + \frac{1}{4}\delta_{(b-1)^\infty}$); and (e) finite $\mathbb{Z}$-linear combinations $\sum_{j=0}^{r+1} c_j E(2^{2^j k})$ realizing every dyadic rational $p/2^r \in (0, 1)$. | Paper proof + Finite certificate | Elementary Mertens estimates |

**Historical context and why `BA-23` is broken.** All previous unconditional nonnormality proofs for $E_+(2^k)$ (`GF-40`, `GF-44`, `GF-51`, `GF-65`, `GF-66`, `GF-69`) bounded the signed-digit / NAF weight $\sigma_{1, \lambda}$, which is invariant under flipping $0 \leftrightarrow 1$ runs (`BA-23`, Phase 25 Theorem B3.1) and therefore could never separate $f_1$ from $1/2$ in base $2$ — not even for $k = 10^{10}$. Here we exploit the **actual sign asymmetry** of the Lambert coefficients $c_+(m) = (1 - v_2(m))\tau(\operatorname{odd}(m))$ (positive density $1/2$ on odd $m$, vanishing density $1/4$ on $m \equiv 2 \pmod 4$, negative density $1/4$ on $4 \mid m$) together with exact multivariate local Gaussian factorial moments for $q_0(m) = km - \omega_{(P, z]}(m) - v_2(c_+(m_{\le P}))$ and odd-degree integer nonpositivity polynomials. Crucially, in the iterated limit $N \to \infty$ followed by $k \to \infty$, $\omega_{(P, z]}(m)$ decoheres the deterministic mod-4 ordering of sources so that the rescaled arrival statistics match two independent Poisson processes of intensities $\lambda_+ = 1/(2k)$ (positive) and $\lambda_- = 1/(4k)$ (negative), shifting the double-limit binary digit-1 frequency from the finite-scale $1/4$ illusion to the exact competition ratio $\frac{\lambda_-}{\lambda_+ + \lambda_-} = \frac{1}{3}$ (and already certifying $\liminf_{N \to \infty} f_1(E_+(2^{100}); N) \ge 0.260153 > 1/4$ at fixed $k = 100$).

---

## 1. Exact Signed Coefficient Law, Compact Packets, and Deterministic Digit Forcing

### 1.1 Exact signed coefficients and multiplicative odd-part majorant

For $k \ge 1$, expanding $(2^{kn} + 1)^{-1} = \sum_{r \ge 1} (-1)^{r-1} 2^{-knr}$ yields the exact absolutely convergent series

```math
E_+(2^k) = \sum_{n \ge 1} \frac{1}{2^{kn} + 1} = \sum_{m \ge 1} c_+(m)\, 2^{-km},
\qquad
c_+(m) = \sum_{t \mid m} (-1)^{t - 1} = \bigl(1 - v_2(m)\bigr)\, \tau\bigl(\operatorname{odd}(m)\bigr).
```

Indeed, writing $m = 2^a r$ with $r = \operatorname{odd}(m)$ odd and $a = v_2(m) \ge 0$, the divisors of $m$ are $2^j d$ ($0 \le j \le a$, $d \mid r$): the $j = 0$ divisors are odd (contributing $+\tau(r)$) and the $1 \le j \le a$ divisors are even (contributing $-a\,\tau(r)$). Thus:
- **$m$ odd** ($v_2(m) = 0$, density $1/2$): $c_+(m) = +\tau(m) > 0$;
- **$m \equiv 2 \pmod 4$** ($v_2(m) = 1$, density $1/4$): $c_+(m) = 0$;
- **$4 \mid m$** ($v_2(m) \ge 2$, density $1/4$): $c_+(m) = -(v_2(m) - 1)\tau(\operatorname{odd}(m)) < 0$.

For every nonzero $c_+(m)$, write $c_+(m) = 2^{v_2(c_+(m))} U_+(m)$ where $U_+(m) = \operatorname{sign}(c_+(m))\operatorname{odd}(|c_+(m)|)$ is an odd signed integer, and set $U_+(m) = 0$ when $c_+(m) = 0$. Define the actual least-bit column $q(m) := km - v_2(c_+(m))$ whenever $c_+(m) \ne 0$.

**Lemma 1.1 (Uniform linear odd-part majorant; Paper proof + Finite certificate).**
The function $m \mapsto |U_+(m)|$ is multiplicative, with $|U_+(2^a)| = \mathbf{1}_{a \ne 1}\operatorname{odd}(|1 - a|)$ and $|U_+(p^e)| = \operatorname{odd}(e + 1)$ for odd primes $p$. Write $g = \mu * |U_+|$ (so $g(p) = 0$ for every odd prime $p$, $g(p^e) = \operatorname{odd}(e+1) - \operatorname{odd}(e)$ for $p > 2, e \ge 2$, and $g(2^e) = |U_+(2^e)| - |U_+(2^{e-1})|$). Then for every $X \ge 1$,

```math
\sum_{m \le X} |U_+(m)| \le H_0 X, \qquad
H_0 := \sum_{d \ge 1} \frac{|g(d)|}{d} = \left(1 + \sum_{e \ge 1} \frac{|g(2^e)|}{2^e}\right) \prod_{p > 2} \left(1 + \sum_{e \ge 2} \frac{|\operatorname{odd}(e+1) - \operatorname{odd}(e)|}{p^e}\right) < \infty.
```

Moreover, the natural means $C_{U, \rm odd} = \lim_{X \to \infty} X^{-1}\sum_{m \le X} \operatorname{odd}(\tau(\operatorname{odd}(m)))$ and $C_{U, +} = \lim_{X \to \infty} X^{-1} \sum_{m \le X} |U_+(m)|$ exist unconditionally, and $\beta_{\rm odd} := \limsup_{X \to \infty} (X/2)^{-1} \sum_{m \le X,\, 2 \nmid m} \lfloor \log_2 U_+(m) \rfloor \le \frac{1}{2}(C_{U, \rm odd} - 1)$. Pure-rational Euler-product arithmetic through $p \le 10{,}000$ in `scripts/phase36_eplus_asymmetry.py` certifies:

```math
C_{U, \rm odd} \le 1.402570 < 1.4026, \qquad
C_{U, +} \le 1.220408 < 1.2205, \qquad
\beta_{\rm odd} \le 0.201285 < 0.2013, \qquad
H_0 \le 3.463604 < 3.5.
```

*Proof.* Since $|U_+(m)| = \sum_{d \mid m} g(d) \le \sum_{d \mid m} |g(d)|$, summing over $m \le X$ gives $\sum_{m \le X} |U_+(m)| \le \sum_{d \le X} |g(d)| \lfloor X/d \rfloor \le H_0 X$. For odd $p$, $|g(p^2)| = 2$, $|g(p^3)| = 2$, and $|g(p^e)| \le e + 1$ for $e \ge 4$, so $\sum_{e \ge 2} |g(p^e)| p^{-e} < 3/p^2$ for all $p \ge 5$, proving convergence of $H_0$ and of $C_{U, +}, C_{U, \rm odd}$ by dominated convergence on $\sum_d g(d)\lfloor X/d \rfloor / X$. For every odd integer $U \ge 1$ with $2^m \le U < 2^{m+1}$ ($m \ge 1$), $U \ge 2^m + 1$ gives $(U - 1)/2 \ge 2^{m-1} \ge m = \lfloor \log_2 U \rfloor$ (also exact at $U = 1$), yielding $\beta_{\rm odd} \le (C_{U, \rm odd} - 1)/2$. The four rational enclosures follow from finite sums through $p \le 10{,}000$ and $\sum_{p > P_c} p^{-2} < (2(P_c - 1))^{-1}$ for even $P_c \ge 6$. $\square$

### 1.2 Good sources, approximate columns, and deterministic digit forcing

Fix $k \ge 1$, a word length $L \ge 1$, a prime cutoff $P \ge 5$, small-prime exponent caps $\mathbf{e} = (e_p)_{p \le P}$ with $e_p \ge 2$, and real parameters $0 < \beta < \gamma < 1$. Put $Q_0 := \prod_{p \le P} p^{e_p + 1}$. Given a prefix length $N$ (sufficiently large), set $M := \lfloor N/k \rfloor$, $z := M^\beta$, and for $m \in [1, M]$ define:
- $m_{\le P} := \prod_{p \le P} p^{v_p(m)}$,
- $U(m) := \omega_{(P, z]}(m) = \#\{p \in (P, z] : p \mid m\}$,
- $D(m) := \prod_{p \in (P, z],\, p \mid m} p$ (the middle-prime hit product),
- $\omega_{>z}(m) := \#\{p > z : p \mid m\}$.

Define the periodic admissible set and the **good source set** $\mathcal{G}_+ = \mathcal{G}_+(M)$ by

```math
\mathcal{A} := \bigl\{m \in [1, M] : m \not\equiv 2 \pmod 4 \text{ and } v_p(m) \le e_p\ \forall p \le P\bigr\},
```

```math
\mathcal{G}_+ := \bigl\{m \in \mathcal{A} : p^2 \nmid m\ \forall p > P,\text{ and } D(m) \le M^\gamma\bigr\},
```

and partition $\mathcal{G}_+ = \mathcal{G}_{\rm odd} \sqcup \mathcal{G}_4$ according to whether $2 \nmid m$ or $4 \mid m$. Note that $\mathcal{A}$ is periodic modulo $Q_0$, with exact residue densities

```math
\alpha_{\rm odd} := \frac{1}{2} \prod_{2 < p \le P} \bigl(1 - p^{-e_p - 1}\bigr), \qquad
\alpha_4 := \left(\frac{1}{4} - 2^{-e_2 - 1}\right) \prod_{2 < p \le P} \bigl(1 - p^{-e_p - 1}\bigr), \qquad
\alpha_+ := \alpha_{\rm odd} + \alpha_4.
```

For every $m \in \mathcal{G}_+$, since $m$ is squarefree above $P$, we have the **exact factorization**

```math
c_+(m) = U_+(m_{\le P}) \cdot 2^{v_2(c_+(m_{\le P})) + U(m) + \omega_{>z}(m)},
```

where $V_0(m) := v_2(c_+(m_{\le P}))$ depends **only on $m \bmod Q_0$** and is bounded by $O_{P, \mathbf{e}}(1)$. Define the **approximate column** of $m \in \mathcal{G}_+$ by

```math
q_0(m) := k m - U(m) - V_0(m),
```

so that the true least-bit column satisfies $q(m) = q_0(m) - \omega_{>z}(m) \le q_0(m)$ and

```math
c_+(m)\, 2^{-km} = U_+(m_{\le P})\, 2^{-(q_0(m) - \omega_{>z}(m))}.
```

Fix integer parameters $\Delta \ge 0$ and $H \ge 1$. For any $m \in \mathcal{G}_+$ and $h \in \{1, \dots, H\}$, put $j := q_0(m) - h$ and define:
1. the **local competitor count**
   $$X(m, h) := \#\bigl\{m' \in \mathcal{G}_+ \setminus \{m\} : q_0(m') \in [q_0(m) - h,\, q_0(m) + \Delta]\bigr\};$$
2. the **minimum safe gap** $b_L(m) := \lfloor \log_2 |U_+(m_{\le P})| \rfloor + \omega_{>z}(m) + L$;
3. for every integer column $q \in [1, N]$, the **far good tail** and **bad-source tail**
   $$E_{\rm far}(q) := \sum_{\substack{m' \in \mathcal{G}_+ \\ q_0(m') > q + \Delta}} |U_+(m')|\, 2^{\omega_{>z}(m')}\, 2^{q - q_0(m')}, \qquad
   E_{\rm bad}(q) := \sum_{\substack{m' \ge 1,\ m' \notin \mathcal{G}_+ \\ c_+(m') \ne 0,\ q(m') > q}} |U_+(m')|\, 2^{q - q(m')}.$$

**Proposition 1.2 (Deterministic digit forcing and injectivity; Paper proof, zero external inputs).**
Let $x = E_+(2^k) = \sum_{n \ge 1} d_n(x; 2) 2^{-n}$ and let $\tau_{\rm far}, \tau_{\rm bad} > 0$ satisfy $\tau_{\rm far} + \tau_{\rm bad} < \frac{1}{2}$. Fix any pair $(m, h)$ with $m \in \mathcal{G}_+$, $1 \le h \le H$, and $1 \le j = q_0(m) - h \le N - L + 1$. Suppose:
1. $X(m, h) = 0$;
2. $h \ge b_L(m)$;
3. no bad source $m' \notin \mathcal{G}_+$ ($c_+(m') \ne 0$) has $q(m') \in [j, q_0(m)]$;
4. $E_{\rm far}(q_0(m)) < \tau_{\rm far}$ and $E_{\rm bad}(q_0(m)) < \tau_{\rm bad}$.

Then:
- *(Digit forcing.)* If $m \in \mathcal{G}_{\rm odd}$, then $d_j d_{j+1} \cdots d_{j+L-1} = 0^L$. If $m \in \mathcal{G}_4$, then $d_j d_{j+1} \cdots d_{j+L-1} = 1^L$.
- *(Injectivity across all isolated pairs.)* The map $(m, h) \mapsto j = q_0(m) - h$ is **injective** on the set of all pairs $(m, h) \in \mathcal{G}_+ \times \{1, \dots, H\}$ satisfying condition (1) alone (even across signs). In particular, each column $q \in [1, N]$ satisfies $q = q_0(m)$ for **at most one** source $m \in \mathcal{G}_+$ having $X(m, h) = 0$ for some $h \ge 1$.

*Proof.* Multiply $x = \sum_{m' \ge 1} c_+(m') 2^{-km'}$ by $2^{j-1}$ and partition all nonzero sources $m' \ge 1$:
- If $m' \in \mathcal{G}_+$ and $q_0(m') \le j - 1$, then $j - 1 - q_0(m') + \omega_{>z}(m') \ge 0$, so $c_+(m') 2^{j - 1 - km'} = U_+(m'_{\le P}) 2^{j - 1 - q_0(m') + \omega_{>z}(m')} \in \mathbb{Z}$.
- If $m' \notin \mathcal{G}_+$ and $q(m') \le j - 1$, then $c_+(m') 2^{j - 1 - km'} = U_+(m') 2^{j - 1 - q(m')} \in \mathbb{Z}$.
- By (1), the only $m' \in \mathcal{G}_+$ with $j \le q_0(m') \le q_0(m) + \Delta$ is $m' = m$.
- By (3), no $m' \notin \mathcal{G}_+$ has $j \le q(m') \le q_0(m)$.
- The remaining sources ($m' \in \mathcal{G}_+$ with $q_0(m') > q_0(m) + \Delta$, and $m' \notin \mathcal{G}_+$ with $q(m') > q_0(m)$) contribute $2^{-h - 1} \delta$ where $|\delta| \le E_{\rm far}(q_0(m)) + E_{\rm bad}(q_0(m)) < \tau_{\rm far} + \tau_{\rm bad} < \frac{1}{2}$ by (4).

Hence

```math
2^{j-1} x \equiv 2^{-h - 1} \Bigl(U_+(m_{\le P})\, 2^{\omega_{>z}(m)} + \delta\Bigr) \pmod{1},
\qquad |\delta| < \frac{1}{2}.
```

Write $U = |U_+(m_{\le P})| \ge 1$ and $w = \omega_{>z}(m) \ge 0$. By (2), $h \ge \lfloor \log_2 U \rfloor + w + L$, so $U \cdot 2^w \le 2^{h + 1 - L} - 1$, and therefore $U \cdot 2^w + |\delta| < 2^{h + 1 - L}$. Since $U \cdot 2^w - |\delta| > 1 - \frac{1}{2} = \frac{1}{2} > 0$:
- when $m \in \mathcal{G}_{\rm odd}$ ($U_+(m_{\le P}) = +U$), $\{2^{j-1} x\} \in (2^{-h-2}, 2^{-L}) \subset [0, 2^{-L})$, forcing $d_j \cdots d_{j+L-1} = 0^L$;
- when $m \in \mathcal{G}_4$ ($U_+(m_{\le P}) = -U$), $\{2^{j-1} x\} \in (1 - 2^{-L}, 1 - 2^{-h-2}) \subset [1 - 2^{-L}, 1)$, forcing $d_j \cdots d_{j+L-1} = 1^L$.

For injectivity, suppose $(m_1, h_1)$ and $(m_2, h_2)$ both satisfy (1) and $q_0(m_1) - h_1 = q_0(m_2) - h_2 = j$. Without loss of generality $q_0(m_1) \le q_0(m_2)$. If $m_1 \ne m_2$, then $m_1 \in \mathcal{G}_+ \setminus \{m_2\}$ satisfies $j \le q_0(m_1) \le q_0(m_2) \le q_0(m_2) + \Delta$, contradicting $X(m_2, h_2) = 0$. Thus $m_1 = m_2$ and $h_1 = h_2$. Similarly, if $m_1 \ne m_2$ had $q_0(m_1) = q_0(m_2) = q$, then $m_2 \in [q - h, q + \Delta]$ for every $h \ge 1$, contradicting $X(m_1, h) = 0$. $\square$

### 1.3 Linear-in-tail exception budgets (zero Cauchy–Schwarz loss)

For $u > 0$, define the entire exponential integral $\operatorname{Ein}(u) := \int_0^u \frac{e^t - 1}{t}\, dt = \sum_{n=1}^\infty \frac{u^n}{n \cdot n!}$. By Mertens' first theorem $\sum_{p \le t} (\log p)/p = \log t + O(1)$ and partial summation, for every fixed $n \ge 1$, $\sum_{p \le z} (\log p)^n / p = \frac{1}{n}(\log z)^n + O_n((\log z)^{n-1})$; expanding $p^{u/\log z} - 1 = \sum_{n \ge 1} \frac{u^n}{n!}(\log p / \log z)^n$ gives

```math
\sum_{P < p \le z} \frac{p^{u/\log z} - 1}{p} = \operatorname{Ein}(u) + o_{u, P}(1) \qquad (M \to \infty).
```

Put $T_{\rm ch}(\rho, J; u) := \exp(-\rho u + J \operatorname{Ein}(u))$ for $\rho > 0$, $J \ge 1$, $u > 0$.

**Lemma 1.3 (Linear tail budgets for bad sources, far good tails, and short gaps; Paper proof; External input: elementary Mertens estimates).**
For fixed $k, L, H, \Delta, P, \mathbf{e}, \beta, \gamma, u > 0$, as $N \to \infty$ ($M = \lfloor N/k \rfloor$):
1. *(Chernoff tail on $D(m) > M^\gamma$.)*
   $$\limsup_{M \to \infty} \frac{1}{M} \#\{m \le M : D(m) > M^\gamma\} \le T_{\rm ch}(\gamma/\beta, 1; u),$$
   $$\limsup_{M \to \infty} \frac{1}{M} \sum_{\substack{m \le M,\ p^2 \nmid m\ (\forall p > P) \\ D(m) > M^\gamma}} |U_+(m)| \le H_0\, T_{\rm ch}(\gamma/\beta, 1; u).$$
2. *(Bad-source density and $E_{\rm bad}$ mass.)* Let $\mathcal{B}(M) := \{m \in [1, M] : c_+(m) \ne 0,\, m \notin \mathcal{G}_+\}$, and set $\eta_{P, \mathbf{e}} := \sum_{p > P} p^{-2} + \sum_{p \le P} p^{-e_p - 1}$ and $\tilde\eta_{P, \mathbf{e}} := H_0 \bigl(4\sum_{p > P} p^{-2} + \sum_{p \le P} \sum_{e > e_p} (e+1) p^{-e}\bigr)$. Then
   $$\limsup_{M \to \infty} \frac{|\mathcal{B}(M)|}{M} \le T_{\rm ch}(\gamma/\beta, 1; u) + \eta_{P, \mathbf{e}}, \qquad
   \limsup_{M \to \infty} \frac{1}{M} \sum_{q = 1}^{N} E_{\rm bad}(q) \le H_0\, T_{\rm ch}(\gamma/\beta, 1; u) + \tilde\eta_{P, \mathbf{e}}.$$
   In particular, the fraction of columns $j \in [1, N]$ violating condition (3) of Proposition 1.2 is at most $\frac{H+1}{k}(T_{\rm ch}(\gamma/\beta, 1; u) + \eta_{P, \mathbf{e}}) + o(1)$, and the fraction of isolated pairs $(m, h)$ violating $E_{\rm bad}(q_0(m)) < \tau_{\rm bad}$ is at most $\frac{H}{k \tau_{\rm bad}}(H_0 T_{\rm ch}(\gamma/\beta, 1; u) + \tilde\eta_{P, \mathbf{e}}) + o(1)$.
3. *(Far good tail $E_{\rm far}$.)*
   $$\limsup_{M \to \infty} \frac{1}{M} \sum_{q = 1}^{N} E_{\rm far}(q) \le 2^{-\Delta} \frac{C_{U, +}}{\beta}.$$
   Consequently, the fraction of isolated pairs $(m, h)$ violating $E_{\rm far}(q_0(m)) < \tau_{\rm far}$ is at most $\frac{H}{k \tau_{\rm far}} 2^{-\Delta} \frac{C_{U, +}}{\beta} + o(1)$.
4. *(Short-gap failures $h < b_L(m)$.)*
   $$\limsup_{N \to \infty} \frac{1}{N} \sum_{m \in \mathcal{G}_{\rm odd}} \bigl(b_L(m) - 1\bigr) \le \frac{1}{2k}\bigl(\beta_{\rm odd} + \log(1/\beta) + L - 1\bigr),$$
   $$\limsup_{N \to \infty} \frac{1}{N} \sum_{m \in \mathcal{G}_4} \bigl(b_L(m) - 1\bigr) \le \frac{1}{k}\left(\frac{C_{U, +} - \frac{1}{2}}{2} + \frac{\log(1/\beta) + L - 1}{4}\right).$$

*Proof.*
(1) Set $\alpha = u / \log z$. Since $D(m)$ is squarefree on $(P, z]$, $D(m)^\alpha = \sum_{d \mid m,\, P(d) \subset (P, z]} \mu^2(d) \prod_{p \mid d} (p^\alpha - 1)$ with nonnegative terms. Summing over all $m \le M$ uses $\lfloor M/d \rfloor \le M/d$ with **zero** $+1$ endpoint error, giving $\sum_{m \le M} D(m)^\alpha \le M \prod_{P < p \le z} (1 + (p^\alpha - 1)/p) \le M \exp(\operatorname{Ein}(u) + o(1))$. On integers $m$ squarefree above $P$, writing $m = d r$ forces $\gcd(d, r) = 1$, hence $|U_+(dr)| = |U_+(r)|$ (since $d$ is odd squarefree); applying Lemma 1.1 to $\sum_{r \le M/d} |U_+(r)| \le H_0 M/d$ gives the second bound with zero $+1$ error. Markov's inequality at $M^{\gamma\alpha} = \exp((\gamma/\beta) u)$ proves (1).

(2) Partition $\mathcal{B}(M)$ into $\{p^2 \mid m \text{ for some } p > P\}$, $\{v_p(m) > e_p \text{ for some } p \le P\}$, and the remaining $D(m) > M^\gamma$ set. For the first two sets, factoring $m = p^e r$ with $p \nmid r$ and applying Lemma 1.1 yields $\sum_{m \le M,\, p^e \parallel m} |U_+(m)| \le (e + 1) H_0 M / p^e$, giving $\eta_{P, \mathbf{e}}$ and $\tilde\eta_{P, \mathbf{e}}$ (using $\sum_{e \ge 2} (e+1) p^{-e} = \frac{3p-2}{p(p-1)^2} < 4/p^2$ for $p \ge 5$). For $E_{\rm bad}$, $\sum_{q=1}^N E_{\rm bad}(q) \le \sum_{m' \in \mathcal{B}(M)} |U_+(m')| + \sum_{m' > M} |U_+(m')| \sum_{1 \le q < q(m'),\, q \le N} 2^{q - q(m')}$. For $m' > M$ with $q(m') \le N$, $km' - \log_2 |c_+(m')| \le N$ forces $m' \le M + O_k(\log M)$ (only $O_k(\log M)$ terms, each contributing $\le |c_+(m')| \le 2(1 + \log_2 m')\sqrt{m'} = O(M^{3/4})$ by the elementary divisor bound $\tau(n) \le 2\sqrt{n}$), giving $O_k(M^{3/4}\log M) = o(M)$ and ruining at most $O_{k, H}(\log M) = o(N)$ columns in condition (3). For $m' > M$ with $q(m') > N$, the geometric sum is $\le 2^{N + 1 - q(m')} |U_+(m')| = 2|c_+(m')| 2^{N - km'} \ll (M + r)^{3/4} 2^{-k(r-1)}$ ($r = m' - M \ge 1$), whose sum over $r \ge 1$ is $O(M^{3/4}) = o(M)$. Markov on $q \in [1, N]$ and Proposition 1.2's uniqueness of isolated $m$ per column $q$ finish (2).

(3) Summing $2^{q - q_0(m')}$ over $q < q_0(m') - \Delta$ gives $< 2^{-\Delta}$. On $m' \in \mathcal{G}_+$ ($m'$ squarefree above $z$), $2^{\omega_{>z}(m')} = \sum_{d \mid m',\, P^-(d) > z} \mu^2(d)$ and $|U_+(dr)| = |U_+(r)|$, so
$$\sum_{m' \in \mathcal{G}_+} |U_+(m')| 2^{\omega_{>z}(m')} \le \sum_{\substack{d \le M \\ P^-(d) > z}} \mu^2(d) \sum_{r \le M/d} |U_+(r)|.$$
Fix any $\varepsilon' > 0$ and choose $R_0$ large enough that $\sum_{r \le X} |U_+(r)| \le (C_{U, +} + \varepsilon') X$ for all $X \ge R_0$. Terms with $M/d \ge R_0$ contribute at most $(C_{U, +} + \varepsilon') M \prod_{z < p \le M} (1 + 1/p) \le (C_{U, +} + \varepsilon') \frac{M}{\beta}(1 + o(1))$ by Mertens' second theorem ($\sum_{z < p \le M} 1/p = \log(1/\beta) + o(1)$). Terms with $M/d < R_0$ have $r \le R_0$ (finitely many $r$), and for each $r \le R_0$ the count of $d \le M/r$ with $P^-(d) > z$ is $o(M)$ (for any fixed $y$, $P^-(d) > y$ has density $\prod_{p \le y} (1 - 1/p) \to 0$ as $y \to \infty$ by elementary CRT and divergence of $\sum 1/p$). Letting $\varepsilon' \downarrow 0$ yields (3).

(4) For $m \in \mathcal{G}_{\rm odd}$, $\sum_{m \in \mathcal{G}_{\rm odd}} \lfloor \log_2 U_+(m) \rfloor \le \frac{1}{2}(\beta_{\rm odd} + o(1)) M$ by Lemma 1.1, and $\sum_{m \le M,\, 2 \nmid m} \omega_{>z}(m) = \sum_{z < p \le M} (\frac{M}{2p} + O(1)) = (\frac{1}{2}\log(1/\beta) + o(1)) M$. For $m \in \mathcal{G}_4$, $\sum_{m \le M,\, 4 \mid m} \lfloor \log_2 |U_+(m)| \rfloor \le \frac{1}{2}\sum_{m \le M,\, 4 \mid m} (|U_+(m)| - 1) \le \frac{1}{2}(C_{U, +} - \frac{1}{2} + o(1)) M$ (since odd $m$ contribute at least $\frac{1}{2} M$ to $\sum |U_+(m)|$), and $\sum_{m \le M,\, 4 \mid m} \omega_{>z}(m) = (\frac{1}{4}\log(1/\beta) + o(1)) M$. Dividing by $N = kM + O(1)$ proves (4). $\square$

---

## 2. Exact $J$-Tuple Multivariate Local Gaussian Factorial Moment Theorem

Fix $k \ge 1$, $H \ge 1$, $\Delta \ge 0$, $P, \mathbf{e}, \beta, \gamma$, and an integer moment order $j \ge 1$ ($J := j + 1 \ge 2$). Set $L_{\rm log} := \log\log M$ and define the interior source range $I_{\rm int} := (M_1, M_2]$ where $M_1 := \lceil (2 \log_2 M + H + \Delta + 2)/k \rceil$ and $M_2 := M - \lceil (2 \log_2 M + H + \Delta + 2)/k \rceil$. For $m_0 \in \mathcal{G}_+ \cap I_{\rm int}$, every $h \in \{1, \dots, H\}$ puts $1 \le q_0(m_0) - h \le N - L + 1$ for all large $M$.

For each fixed $h \in \{1, \dots, H\}$ and each target class $\mathcal{C} \in \{\mathcal{G}_{\rm odd}, \mathcal{G}_4\}$ (with residue density $\alpha_{\mathcal{C}} \in \{\alpha_{\rm odd}, \alpha_4\}$), consider the $j$-th falling-factorial moment sum

```math
F_j(\mathcal{C}; h) := \sum_{m_0 \in \mathcal{C} \cap I_{\rm int}} X(m_0, h)^{\underline{j}}
= \sum_{m_0 \in \mathcal{C} \cap I_{\rm int}}
  \#\Bigl\{(m_1, \dots, m_j) \in (\mathcal{G}_+ \setminus \{m_0\})^j \text{ distinct} :
  q_0(m_i) - q_0(m_0) \in [-h, \Delta]\ \forall i\Bigr\}.
```

### 2.1 Reduction to $O(\log\log M)$ shifts and exact residue bijection

Write $d_0 := 0$ and $d_i := m_i - m_0 \in \mathbb{Z} \setminus \{0\}$ ($1 \le i \le j$), with $0, d_1, \dots, d_j$ pairwise distinct, and $t_i := q_0(m_i) - q_0(m_0) \in [-h, \Delta]$. For fixed $(m_0, \mathbf{d}, \mathbf{t})$, the mapping $(m_0, m_1, \dots, m_j) \mapsto (m_0, \mathbf{d}, \mathbf{t})$ is a bijection onto solutions of

```math
U(m_0 + d_i) - U(m_0) = k d_i - t_i - \bigl(V_0(m_0 + d_i) - V_0(m_0)\bigr) \qquad (1 \le i \le j).
```

**Lemma 2.1 (Truncation to $|d_i| \le D_0 = O(\log\log M)$; Paper proof, zero external inputs).**
Set $D_0 := \lceil (10 L_{\rm log} + H + \Delta + 2 V_{\max})/k \rceil$, where $V_{\max} := \max_{r \bmod Q_0} V_0(r) = O_{P, \mathbf{e}}(1)$. The total number of tuples $(m_0, m_1, \dots, m_j)$ contributing to $F_j(\mathcal{C}; h)$ with $\max_{1 \le i \le j} |d_i| > D_0$ is $O_{j, k, H, \Delta, P, \mathbf{e}}(M (\log M)^{3 - 10\ln 2}) = o(M)$.

*Proof.* Any contributing tuple with some $|d_i| > D_0$ has $W := \max_{0 \le a \le j} \omega(m_a) > 10 L_{\rm log}$, since $0 \le U(m_a) \le \omega(m_a)$ and $0 \le V_0(m_a) \le V_{\max}$. Let $a^* \in \{0, \dots, j\}$ attain $W = \omega(m_{a^*})$. For every $b \in \{0, \dots, j\}$, $|q_0(m_b) - q_0(m_{a^*})| \le H + \Delta$, so $k|m_b - m_{a^*}| \le |U(m_b) - U(m_{a^*})| + V_{\max} + H + \Delta \le W + V_{\max} + H + \Delta$. Hence for fixed $m^* = m_{a^*}$ with $\omega(m^*) = W$, at most $J \cdot (2(W + V_{\max} + H + \Delta) + 1)^j \ll_{j, H, \Delta, P, \mathbf{e}} (W + 1)^j$ tuples occur. Summing over all $m^* \le M$ with $\omega(m^*) > 10 L_{\rm log}$ and using $(W+1)^j \ll_j 2^W$, $4^{\omega(m)} \le \tau_4(m)$, and $\sum_{m \le M} \tau_4(m) \ll M (\log M)^3$:
$$\sum_{\substack{m^* \le M \\ \omega(m^*) > 10 L_{\rm log}}} (\omega(m^*) + 1)^j \ll_j 2^{-10 L_{\rm log}} \sum_{m^* \le M} 4^{\omega(m^*)} \ll_j M (\log M)^{3 - 10 \ln 2} = o(M),$$
since $3 - 10 \ln 2 < -3.93 < 0$. $\square$

For $|d_i| \le D_0$, since $D_0 = O(L_{\rm log}) \ll M_1, M - M_2$, every $m_0 \in I_{\rm int}$ automatically satisfies $m_0 + d_i \in [1, M]$ for all $i$. Fix residues $r_0 \bmod Q_0$ and $\mathbf{a} = (a_1, \dots, a_j) \in (\mathbb{Z}/Q_0\mathbb{Z})^j$ such that $r_0 \in \mathcal{C} \bmod Q_0$ and $r_0 + a_i \in \mathcal{A} \bmod Q_0$ ($1 \le i \le j$). Then for $m_0 \equiv r_0 \pmod{Q_0}$ and $d_i \equiv a_i \pmod{Q_0}$, the shift $c_i(r_0, a_i) := V_0(r_0 + a_i) - V_0(r_0)$ is fixed, and the change of variables $(r_0, a_1, \dots, a_j) \mapsto (r_0, r_0 + a_1, \dots, r_0 + a_j)$ is a bijection on $(\mathbb{Z}/Q_0\mathbb{Z})^J$, so the sum of $Q_0^{-J}$ over all admissible $(r_0, \mathbf{a})$ equals **identically** $\alpha_{\mathcal{C}} \alpha_+^j$.

### 2.2 Multivariate local Gaussian limit and Cramér far-tail bound

Fix pairwise distinct $\mathbf{d} = (0, d_1, \dots, d_j)$ with $|d_i| \le D_0$. In the **independent prime-residue model**, sample $X_p$ uniformly and independently from $\mathbb{Z}/p\mathbb{Z}$ for each prime $p \in (P, z]$. Put $Y_{p, i} := \mathbf{1}_{X_p \equiv -d_i \pmod p}$ ($0 \le i \le j$), $\mathbf{Z}_p := (Y_{p, 1} - Y_{p, 0}, \dots, Y_{p, j} - Y_{p, 0}) \in \{-1, 0, 1\}^j$, and $\mathbf{S}_{\mathbf{d}} := \sum_{P < p \le z} \mathbf{Z}_p \in \mathbb{Z}^j$.

Put $\Delta(\mathbf{d}) := \prod_{0 \le a < b \le j} |d_b - d_a| \le (2 D_0)^{\binom{J}{2}}$, $\mathcal{P}_{\rm bad}(\mathbf{d}) := \{p \in (P, z] : p \mid \Delta(\mathbf{d})\}$, and $\mathcal{P}_{\rm good}(\mathbf{d}) := (P, z] \setminus \mathcal{P}_{\rm bad}(\mathbf{d})$. Since $\omega(\Delta(\mathbf{d})) \le \log_2 \Delta(\mathbf{d}) = O_J(\log L_{\rm log})$,
$$\sum_{p \in \mathcal{P}_{\rm bad}(\mathbf{d})} \frac{1}{p} = O_J(\log\log\log L_{\rm log}) = o(L_{\rm log}), \qquad E_{\rm good}(\mathbf{d}) := \sum_{p \in \mathcal{P}_{\rm good}(\mathbf{d})} \frac{1}{p} = (1 + o(1)) L_{\rm log}$$
uniformly for all $\mathbf{d} \in [-D_0, D_0]^j$. Let $\Sigma_0 := I_j + \mathbf{1}\mathbf{1}^T$ (which is positive definite with $\det(\Sigma_0) = j + 1$), and write the $j$-dimensional centered Gaussian density of covariance $L_{\rm log} \Sigma_0$:

```math
g_{L_{\rm log}}(\mathbf{u}) := \frac{1}{(2\pi L_{\rm log})^{j/2}\sqrt{j + 1}} \exp\!\left(-\frac{1}{2 L_{\rm log}} \mathbf{u}^T \Sigma_0^{-1} \mathbf{u}\right).
```

**Proposition 2.2 (Uniform multivariate local Gaussian law, Cramér tail, and conditioned Chernoff bound; Paper proof; External input: elementary Mertens estimates).**
Assume $P \ge 20 J$. Then uniformly over all pairwise distinct $\mathbf{d} \in [-D_0, D_0]^j$:
1. *(Uniform local Gaussian asymptotic.)* Uniformly in all $\mathbf{u} \in \mathbb{Z}^j$,
   $$P_*(\mathbf{S}_{\mathbf{d}} = \mathbf{u}) = g_{L_{\rm log}}(\mathbf{u}) + o_j(L_{\rm log}^{-j/2}).$$
2. *(One-prime perturbation.)* For every fixed $A > 0$, uniformly on the bulk box $\|\mathbf{u}\|_\infty \le A \sqrt{L_{\rm log}}$, every prime $p_0 \in (P, z]$ (good or bad) and every $i \in \{0, \dots, j\}$ satisfy
   $$P_*\bigl(Y_{p_0, i} = 1 \mid \mathbf{S}_{\mathbf{d}} = \mathbf{u}\bigr) = \bigl(1 + o_{j, A}(1)\bigr) \frac{1}{p_0}.$$
3. *(Conditioned Chernoff bound.)* For every fixed $A > 0$ and $u > 0$ (assuming $P \ge 20(J + e^u)$), putting $\alpha = u/\log z$ and $D_*(m_0 + d_i) := \prod_{P < p \le z} p^{Y_{p, i}}$, uniformly on $\|\mathbf{u}\|_\infty \le A \sqrt{L_{\rm log}}$ and $i \in \{0, \dots, j\}$,
   $$\mathbb{E}_*\bigl[D_*(m_0 + d_i)^\alpha \mid \mathbf{S}_{\mathbf{d}} = \mathbf{u}\bigr] \le \bigl(1 + o_{j, A, u}(1)\bigr) \exp\bigl(\operatorname{Ein}(u)\bigr),$$
   and hence $P_*(D_*(m_0 + d_i) > M^\gamma \mid \mathbf{S}_{\mathbf{d}} = \mathbf{u}) \le (1 + o_{j, A, u}(1)) T_{\rm ch}(\gamma/\beta, 1; u)$.
4. *(Uniform multivariate Cramér exponential tail.)* Uniformly for all $\mathbf{u} \in \mathbb{Z}^j$,
   $$P_*(\mathbf{S}_{\mathbf{d}} = \mathbf{u}) \ll_j L_{\rm log}^{-j/2} \exp\!\left(-\frac{\|\mathbf{u}\|_1}{2j \sqrt{L_{\rm log}}}\right).$$

*Proof.*
(1) By Fourier inversion, $P_*(\mathbf{S}_{\mathbf{d}} = \mathbf{u}) = (2\pi)^{-j} \int_{[-\pi, \pi]^j} e^{-i \boldsymbol{\theta} \cdot \mathbf{u}} \prod_{p \in (P, z]} \phi_p(\boldsymbol{\theta})\, d\boldsymbol{\theta}$, where $\phi_p(\boldsymbol{\theta}) = \mathbb{E}[e^{i \boldsymbol{\theta} \cdot \mathbf{Z}_p}]$. For every $p \in (P, z]$ (good or bad), $\mathbb{E}[\mathbf{Z}_p] = \mathbf{0}$. For every good prime $p \in \mathcal{P}_{\rm good}(\mathbf{d})$, the $J$ congruence classes $-d_0, \dots, -d_j \pmod p$ are pairwise distinct, so $\mathbf{Z}_p$ takes each $\mathbf{e}_\ell$ ($1 \le \ell \le j$) and $-\mathbf{1}$ with probability $1/p$, and $\mathbf{0}$ with probability $1 - J/p \ge 19/20 > 1/2$. Pairing $\mathbf{0}$ with $\mathbf{e}_\ell$ in $1 - |\phi_p(\boldsymbol{\theta})|^2 = \sum_{\mathbf{v}, \mathbf{w}} p_{\mathbf{v}} p_{\mathbf{w}} (1 - \cos(\boldsymbol{\theta} \cdot (\mathbf{v} - \mathbf{w})))$ yields $|\phi_p(\boldsymbol{\theta})|^2 \le 1 - p^{-1} \sum_{\ell=1}^j (1 - \cos \theta_\ell)$, so $|\phi_p(\boldsymbol{\theta})| \le \exp(-\frac{1}{2p}\sum_{\ell=1}^j (1 - \cos\theta_\ell))$. Using $|\phi_p(\boldsymbol{\theta})| \le 1$ for bad primes and $1 - \cos\theta \ge \frac{2}{\pi^2}\theta^2$ on $[-\pi, \pi]$,
$$\left|\prod_{p \in (P, z]} \phi_p(\boldsymbol{\theta})\right| \le \exp\!\left(-\frac{E_{\rm good}(\mathbf{d})}{\pi^2} \|\boldsymbol{\theta}\|_2^2\right).$$
Substituting $\boldsymbol{\theta} = \mathbf{y} / \sqrt{L_{\rm log}}$ gives the uniform integrable majorant $\exp(-\frac{1}{2\pi^2}\|\mathbf{y}\|_2^2)$ on $\mathbb{R}^j$. On every compact ball $\|\mathbf{y}\|_2 \le R$, for $p \in \mathcal{P}_{\rm good}(\mathbf{d})$, $\operatorname{Cov}(\mathbf{Z}_p) = p^{-1}(I_j + \mathbf{1}\mathbf{1}^T) = p^{-1}\Sigma_0$ and $\phi_p(\mathbf{y}/\sqrt{L_{\rm log}}) = \exp(-\frac{1}{2pL_{\rm log}} \mathbf{y}^T \Sigma_0 \mathbf{y} + O_j(\frac{\|\mathbf{y}\|_2^3}{p L_{\rm log}^{3/2}} + \frac{\|\mathbf{y}\|_2^4}{p^2 L_{\rm log}^2}))$, while bad primes satisfy $|\phi_p(\mathbf{y}/\sqrt{L_{\rm log}}) - 1| \ll_j \|\mathbf{y}\|_2^2 / (p L_{\rm log})$ and contribute total log-error $O_j(\|\mathbf{y}\|_2^2 (\log\log\log L_{\rm log}) / L_{\rm log}) = o(1)$. Hence $\prod_p \phi_p(\mathbf{y}/\sqrt{L_{\rm log}}) \to \exp(-\frac{1}{2} \mathbf{y}^T \Sigma_0 \mathbf{y})$ uniformly on compact sets, and Fourier inversion gives (1).

(2) Conditioned on $Y_{p_0, i} = 1$ (probability $1/p_0$), $\mathbf{Z}_{p_0} = \mathbf{v}_{p_0} \in \{-1, 0, 1\}^j$ is deterministic and independent of $\{X_p : p \ne p_0\}$. Removing one prime $p_0$ changes $\prod_p \phi_p(\mathbf{y}/\sqrt{L_{\rm log}})$ by $1 + O_j(\|\mathbf{y}\|_2^2/(p_0 L_{\rm log}))$ and shifts $\mathbf{u}/\sqrt{L_{\rm log}}$ by $O_j(L_{\rm log}^{-1/2}) = o(1)$. Since $g_1(\mathbf{u}/\sqrt{L_{\rm log}}) \gg_{j, A} 1$ uniformly on $\|\mathbf{u}\|_\infty \le A\sqrt{L_{\rm log}}$, (1) gives (2).

(3) By Fourier inversion, $\mathbb{E}_*[D_*(m_0 + d_i)^\alpha \mathbf{1}_{\mathbf{S}_{\mathbf{d}} = \mathbf{u}}] = (\prod_{P < p \le z} M_{p, \alpha}) (2\pi)^{-j} \int_{[-\pi, \pi]^j} e^{-i \boldsymbol{\theta} \cdot \mathbf{u}} \prod_p \tilde{\phi}_p(\boldsymbol{\theta})\, d\boldsymbol{\theta}$, where $M_{p, \alpha} = 1 + (p^\alpha - 1)/p$ and $\tilde{\phi}_p(\boldsymbol{\theta}) = M_{p, \alpha}^{-1} \mathbb{E}[p^{\alpha Y_{p, i}} e^{i \boldsymbol{\theta} \cdot \mathbf{Z}_p}]$. For the tilted vector $\widetilde{\mathbf{Z}}_p$, $\|\mathbb{E}[\widetilde{\mathbf{Z}}_p]\|_\infty \le (p^\alpha - 1)/p$, whose sum over $(P, z]$ is $\operatorname{Ein}(u) + o(1) = O_u(1) = o(\sqrt{L_{\rm log}})$; the covariance sum is still $L_{\rm log}\Sigma_0 + O_{j, u}(\log\log\log L_{\rm log} + 1)$. Since $P \ge 20(J + e^u)$, for every good prime $M_{p, \alpha} \le 21/20$, $\widetilde{\mathbb{P}}(\widetilde{\mathbf{Z}}_p = \mathbf{0}) \ge \frac{19/20}{21/20} > 1/2$, and $\widetilde{\mathbb{P}}(\widetilde{\mathbf{Z}}_p = \mathbf{e}_\ell) \ge 1/(2p)$, giving $|\tilde{\phi}_p(\boldsymbol{\theta})| \le \exp(-\frac{1}{4p}\sum_{\ell=1}^j (1 - \cos\theta_\ell))$. Dominated convergence yields $(2\pi)^{-j}\int = g_{L_{\rm log}}(\mathbf{u}) + o_{j, u}(L_{\rm log}^{-j/2})$; dividing by (1) on $\|\mathbf{u}\|_\infty \le A\sqrt{L_{\rm log}}$ and noting $\prod_p M_{p, \alpha} \le \exp(\operatorname{Ein}(u) + o(1))$ proves (3).

(4) Shift the contour $\boldsymbol{\theta} \mapsto \boldsymbol{\theta} - i \boldsymbol{\lambda}$ with $\lambda_\ell := \frac{\operatorname{sign}(u_\ell)}{2j \sqrt{L_{\rm log}}}$ ($1 \le \ell \le j$), so $-\boldsymbol{\lambda} \cdot \mathbf{u} = -\frac{\|\mathbf{u}\|_1}{2j \sqrt{L_{\rm log}}}$ and $|\boldsymbol{\lambda} \cdot \mathbf{Z}_p| \le \frac{1}{2\sqrt{L_{\rm log}}} \le 1$ (for large $M$). For every $p \in (P, z]$ (good or bad), $\mathbb{E}[\mathbf{Z}_p] = \mathbf{0}$, $\Pr(\mathbf{Z}_p \ne \mathbf{0}) \le J/p$, and $e^x \le 1 + x + x^2$ ($|x| \le 1$) give
$$M_p(\boldsymbol{\lambda}) := \mathbb{E}[e^{\boldsymbol{\lambda} \cdot \mathbf{Z}_p}] \le 1 + \frac{J}{4 p L_{\rm log}} \le \exp\!\left(\frac{J}{4 p L_{\rm log}}\right) \implies \prod_{P < p \le z} M_p(\boldsymbol{\lambda}) \le e^{J/2}.$$
For every good prime $p \in \mathcal{P}_{\rm good}(\mathbf{d})$, the tilted probabilities satisfy $\tilde{p}_{\mathbf{0}} \ge 1/2$ and $\tilde{p}_{\mathbf{e}_\ell} \ge 1/(4p)$, so $|\psi_p^{(\boldsymbol{\lambda})}(\boldsymbol{\theta})| \le \exp(-\frac{1}{8p}\sum_{\ell=1}^j (1 - \cos\theta_\ell))$. Integrating over $[-\pi, \pi]^j$ bounds the integral by $O_j(L_{\rm log}^{-j/2})$, proving (4). $\square$

### 2.3 Self-contained two-sided CRT comparison and the $J$-tuple moment theorem

For fixed $\mathbf{d} \in [-D_0, D_0]^j$, each prime $p \in (P, z]$ partitions $\{0, \dots, j\}$ into $s_p \le J$ distinct residue classes $-d_i \pmod p$ (with $s_p = J$ for $p \in \mathcal{P}_{\rm good}(\mathbf{d})$). Every $m_0 \equiv r_0 \pmod{Q_0}$ determines an exact **hit pattern** on $(P, z]$ specifying the joint hit product $D_{\rm joint}(m_0; \mathbf{d}) := \prod_{p \in (P, z],\, p \mid \prod_{i=0}^j (m_0 + d_i)} p$ and which of the $s_p$ hitting classes $m_0$ occupies for each $p \mid D_{\rm joint}$. Every tuple in $\mathcal{G}_+^J$ satisfies $D_{\rm joint} \le \prod_{i=0}^j D(m_0 + d_i) \le M^{J\gamma}$.

- **Upper comparison (self-contained Chernoff–Selberg square-weight sieve):** For any $y_J > 0$ with $J\gamma + 2 y_J < 1$, put $Y = M^{y_J}$. For a fixed hit pattern with $D_{\rm joint} \le M^{J\gamma}$, every remaining prime $p \in (P, z] \setminus \{p \mid D_{\rm joint}\}$ forbids $s_p \le J$ residue classes, so $g(p) := s_p/p \le J/p$ and $h(p) := g(p)/(1 - g(p))$. Setting $H_Y := \sum_{v \le Y} h(v)$ (over squarefree $v$ of remaining primes), expanding $(\sum_{d \le Y} \lambda_d \mathbf{1}_{d \mid n})^2$ gives main-term quadratic form $\sum_{d_1, d_2 \le Y} \lambda_{d_1} \lambda_{d_2} g([d_1, d_2]) = \sum_{v \le Y} z_v^2 / h(v)$ via $z_v := \sum_{v \mid d \le Y} \lambda_d g(d)$ (since $g([d_1, d_2]) = g(d_1) g(d_2) \sum_{v \mid (d_1, d_2)} 1/h(v)$). Choosing $z_v := \mu(v) h(v) / H_Y$ achieves main form $H_Y^{-1}$, and Möbius inversion gives $\lambda_v = \frac{\mu(v) h(v)}{g(v) H_Y} \sum_{m \le Y/v,\, (m, v) = 1} h(m)$ with $\lambda_1 = 1$ and $|\lambda_v| \le 1$ (since $h(v) \sum_{m \le Y/v,\, (m, v) = 1} h(m) \le g(v) H_Y$ by factoring $g(v)/h(v) = \prod_{p \mid v}(1 - g(p))$ and including divisors of $v$). The CRT remainder per hit pattern is at most $(\sum_{v \le Y} J^{\omega(v)})^2 \ll_J Y^2 (\log M)^{2J}$ (matching `GF-106`, `notes/phase31/reviews/ordinary-e4.md` lines 66–77). Summing over all $\ll_J M^{J\gamma} (\log M)^J$ hit patterns with $D_{\rm joint} \le M^{J\gamma}$ yields total CRT remainder $O_J(M^{J\gamma + 2 y_J} (\log M)^{3J}) = o(M)$ (even summed over $O(L_{\rm log}^j)$ shifts $\mathbf{d}$). Meanwhile, $H_Y / H_\infty = \Pr(T \le Y)$ where $T$ retains each remaining prime independently with probability $g(p) \le J/p$. Applying Chernoff at $\alpha = u / \log z$ ($u > 0$) gives
  $$\Pr(T > Y) \le Y^{-\alpha} \prod_{P < p \le z} \bigl(1 + g(p)(p^\alpha - 1)\bigr) \le T_{\rm ch}(y_J / \beta, J; u)\,(1 + o(1)).$$
  Hence, whenever $T_{\rm ch}(y_J/\beta, J; u) < 1$, the limiting upper sieve factor is at most $(1 - T_{\rm ch}(y_J/\beta, J; u))^{-1} = 1 + \frac{T_{\rm ch}}{1 - T_{\rm ch}}$.

- **Lower comparison (self-contained band-Bonferroni sieve):** Fix a band ratio $r > 1$ and an even starting degree $m_0 \ge 2$, and set $m_t := m_0 + 2t$ ($t \ge 0$). Partition $(P, z]$ into log-scale bands $I_t := (z^{r^{-t-1}}, z^{r^{-t}}] \cap (P, z]$ ($0 \le t \le T_{\rm band} = O(L_{\rm log})$). For any $\varepsilon_P > 0$, choosing $P$ sufficiently large ensures by Mertens' second theorem that $\sum_{p \in I_t} 1/p \le \log r + \varepsilon_P$ for every $t$ and $-\log(1 - s_p/p) \le (1 + \varepsilon_P) s_p/p$ for all $p > P$. Thus in band $t$, the forbidden mass is $\mu_t \le \mu := J(\log r + \varepsilon_P)$ and the model avoidance probability is $v_t = \prod_{p \in I_t,\, p \nmid D_{\rm joint}} (1 - s_p/p) \ge e^{-(1 + \varepsilon_P)\mu}$. Let $E_t$ count forbidden primes in $I_t$ dividing $\prod_{i=0}^j (m_0 + d_i)$, $I_t^{\rm av} := \mathbf{1}_{E_t = 0}$, and put the even/odd Bonferroni truncations $U_t := \sum_{a=0}^{m_t} (-1)^a \binom{E_t}{a} \ge I_t^{\rm av}$ and $B_t := \sum_{a=0}^{m_t - 1} (-1)^a \binom{E_t}{a} \le I_t^{\rm av}$. Since $U_t \ge 0$ (as $m_t$ is even) and $U_t - B_t = \binom{E_t}{m_t}$, telescoping gives the **pointwise** inequalities
  $$\prod_t U_t - \sum_t (U_t - B_t) \prod_{s \ne t} U_s \le \prod_t I_t^{\rm av} \le \prod_t U_t.$$
  In the model, $\delta_t := \mathbb{E}_*[U_t - B_t]/v_t \le e^{(1 + \varepsilon_P)\mu} \mu^{m_t} / m_t!$. Putting $S_{\rm bonf} := \sum_{t=0}^\infty e^{(1 + \varepsilon_P)\mu} \mu^{m_t} / m_t!$, the lower model factor is at least $1 - e^{S_{\rm bonf}} S_{\rm bonf}$ and the upper model factor is at most $e^{S_{\rm bonf}}$. Every expanded monomial has squarefree band modulus $e$ with
  $$\log e \le \sum_{t=0}^{\infty} (m_0 + 2t) r^{-t} \log z = E_{\rm band}(r, m_0) \log z, \qquad E_{\rm band}(r, m_0) := \frac{m_0}{1 - r^{-1}} + \frac{2 r^{-1}}{(1 - r^{-1})^2}.$$
  Provided $J\gamma + (E_{\rm band}(r, m_0) + 1) \beta < 1$, summing the $O(1)$ CRT endpoint error over all $D_{\rm joint} \le M^{J\gamma}$, all $e \le M^{E_{\rm band}\beta}$, all $J^{\omega(D_{\rm joint}) + \omega(e)} = M^{o(1)}$ residue assignments, all $O(L_{\rm log})$ telescoping terms, all $O(L_{\rm log}^j)$ shifts $\mathbf{d}$, **and** all primes $P < p \le z = M^\beta$ in the $p^2$-exclusion test yields total CRT remainder $O(M^{J\gamma + (E_{\rm band} + 1)\beta + o(1)}) = o(M)$.

**Proposition 2.3 (Exact $J$-tuple factorial moment bounds; Paper proof; External input: elementary Mertens estimates).**
Fix $k, H, \Delta, h \in \{1, \dots, H\}$, $j \ge 1$ ($J = j + 1$), $\mathcal{C} \in \{\mathcal{G}_{\rm odd}, \mathcal{G}_4\}$, and parameters $P, \mathbf{e}, \beta, \gamma$ with $P \ge 20(J + e^{u_0})$ sufficiently large for slack $\varepsilon_P > 0$.
1. *(Upper bound for any $j \ge 1$.)* If $J\gamma + 2 y_J < 1$ and $t_J := T_{\rm ch}(y_J / \beta, J; u_J) < 1$, then
   $$\limsup_{M \to \infty} \frac{F_j(\mathcal{C}; h)}{M} \le \frac{1}{1 - t_J} \cdot \alpha_{\mathcal{C}} \left(\frac{\alpha_+ (h + \Delta + 1)}{k}\right)^j.$$
2. *(Lower bound for any $j \ge 1$.)* If $J\gamma + (E_{\rm band}(r, m_0) + 1) \beta < 1$ with band-Bonferroni error $\eta_{\rm bonf} := e^{S_{\rm bonf}} S_{\rm bonf}$ and $u_0 > 0$, then
   $$\liminf_{M \to \infty} \frac{F_j(\mathcal{C}; h)}{M} \ge \left(1 - \eta_{\rm bonf} - J\, T_{\rm ch}(\gamma/\beta, 1; u_0) - \frac{2 e^{S_{\rm bonf}} J}{P}\right) \alpha_{\mathcal{C}} \left(\frac{\alpha_+ (h + \Delta + 1)}{k}\right)^j.$$

*Proof.*
(1) Truncate to $|d_i| \le D_0$ via Lemma 2.1 (error $o(M)$). Fix admissible $(r_0, \mathbf{a}) \bmod Q_0$, $\mathbf{t} \in [-h, \Delta]^j$, and $\mathbf{d} \equiv \mathbf{a} \pmod{Q_0}$ ($0, d_1, \dots, d_j$ distinct, $|d_i| \le D_0$). Drop $p^2 \nmid (m_0 + d_i)$ ($p > P$) and keep only $D_{\rm joint} \le M^{J\gamma}$. Apply the Chernoff–Selberg upper sieve and extend the nonnegative hit-pattern sum to all patterns matching $\mathbf{S}_{\mathbf{d}} = \mathbf{u}(\mathbf{d}, \mathbf{t})$, giving count $\le (\frac{1}{1 - t_J} + o(1)) \frac{M}{Q_0} P_*(\mathbf{S}_{\mathbf{d}} = \mathbf{u}(\mathbf{d}, \mathbf{t})) + \text{rem}$. Split $\mathbf{d}$ into the bulk box $\|\mathbf{d}\|_\infty \le A\sqrt{L_{\rm log}}$ and its complement. By Proposition 2.2(4), the tail $\|\mathbf{d}\|_\infty > A\sqrt{L_{\rm log}}$ sums over $\mathbf{d}$ to $O_j(k^{-j} e^{-k A / (2j)})$. On the bulk box, Proposition 2.2(1) gives $P_*(\mathbf{S}_{\mathbf{d}} = k\mathbf{d} - \mathbf{t} - \mathbf{c}) = g_{L_{\rm log}}(k\mathbf{d}) + o_j(L_{\rm log}^{-j/2})$; the forbidden hyperplanes ($d_i = 0$ or $d_a = d_b$) contribute $O_{j, A}(L_{\rm log}^{-1/2}) = o(1)$, and the lattice Riemann sum over $\mathbf{d} \equiv \mathbf{a} \pmod{Q_0}$ converges to $Q_0^{-j} \int_{[-A, A]^j} g_1(k\mathbf{x})\, d\mathbf{x} \le (k Q_0)^{-j}$ (since $\int_{\mathbb{R}^j} g_1(\mathbf{y})\, d\mathbf{y} = 1$, independent of $\det(\Sigma_0) = j + 1$!). Summing over the $(h + \Delta + 1)^j$ choices of $\mathbf{t}$ and all admissible $(r_0, \mathbf{a})$ (whose $Q_0^{-J}$ weights sum to $\alpha_{\mathcal{C}} \alpha_+^j$), then letting $A \to \infty$, proves (1).

(2) Restrict $\mathbf{d}$ to the bulk box $\|\mathbf{d}\|_\infty \le A\sqrt{L_{\rm log}}$. Let $\mathcal{H}_{\rm good}(\mathbf{d}, \mathbf{u})$ be the exact hit patterns on $(P, z]$ satisfying BOTH $\mathbf{S}_{\mathbf{d}} = \mathbf{u}$ AND $D(m_0 + d_i) \le M^\gamma$ for all $0 \le i \le j$ (hence $D_{\rm joint} \le M^{J\gamma}$). Apply the band-Bonferroni lower bound to $\mathcal{H}_{\rm good}(\mathbf{d}, \mathbf{u})$, giving count $\ge (1 - \eta_{\rm bonf}) \frac{M}{Q_0} P_*(\mathcal{H}_{\rm good}(\mathbf{d}, \mathbf{u})) - \text{rem}$. By Proposition 2.2(3) and union bound over $0 \le i \le j$, $P_*(\mathcal{H}_{\rm good}(\mathbf{d}, \mathbf{u})) \ge (1 - J\, T_{\rm ch}(\gamma/\beta, 1; u_0) - o(1)) P_*(\mathbf{S}_{\mathbf{d}} = \mathbf{u})$. Now subtract tuples where $p^2 \mid (m_0 + d_i)$ for some $p > P$ and $0 \le i \le j$:
- For $P < p \le z$: on any pattern in $\mathcal{H}_{\rm good}(\mathbf{d}, \mathbf{u})$ with $p \mid (m_0 + d_i)$, refining $m_0 \equiv -d_i \pmod p$ to $m_0 \equiv -d_i \pmod{p^2}$ fixes a unique compatible residue modulo $p^2$ (multiplying the CRT main term by $1/p$ without increasing the number of CRT classes). Applying the band-Bonferroni upper product $\prod_t U_t$ (factor $\le e^{S_{\rm bonf}}$), summing over $P < p \le z$ and $0 \le i \le j$, and using Proposition 2.2(2) ($P_*(Y_{p, i} = 1 \mid \mathbf{S}_{\mathbf{d}} = \mathbf{u}) = (1 + o(1))/p$) bounds the total removed main term by $(e^{S_{\rm bonf}} + o(1)) \frac{M}{Q_0} P_*(\mathbf{S}_{\mathbf{d}} = \mathbf{u}) \cdot J \sum_{p > P} p^{-2} \le \frac{2 e^{S_{\rm bonf}} J}{P} \frac{M}{Q_0} P_*(\mathbf{S}_{\mathbf{d}} = \mathbf{u})$, while the summed CRT remainder is $O(M^{J\gamma + (E_{\rm band} + 1)\beta + o(1)}) = o(M)$.
- For $p > z$: for each fixed $\mathbf{d}$, at most $J \sum_{z < p \le \sqrt{M}} M/p^2 \le J M^{1 - \beta}$ values of $m_0$ satisfy $p^2 \mid (m_0 + d_i)$ for some $p > z$; summed over all $O(L_{\rm log}^j)$ shifts $\mathbf{d}$, this removes at most $O_J(L_{\rm log}^j M^{1 - \beta}) = o(M)$ tuples.

Evaluating the bulk-box Riemann sum as in (1), summing over $\mathbf{t}$ and $(r_0, \mathbf{a})$, and letting $A \to \infty$ (since $\int_{[-kA, kA]^j} g_1(\mathbf{y})\, d\mathbf{y} \to 1$) proves (2). $\square$

---

## 3. Theorem 1: Exact Asymptotic $1/3$ Law and Convergence to $\frac{2}{3}\delta_{0^\infty} + \frac{1}{3}\delta_{1^\infty}$

For any real $x$, word length $L \ge 1$, word $w \in \{0, 1\}^L$, and $N \ge L$, write $f_w(x; N) := \frac{1}{N - L + 1} \#\{1 \le j \le N - L + 1 : d_j \cdots d_{j+L-1}(x; 2) = w\}$, and write $f_1(x; N) := f_{(1)}(x; N)$.

**Theorem 1 (Unconditional exact asymptotic $1/3$ law and seam convergence of $E_+(2^k)$; Paper proof; External input: elementary Mertens estimates).**
For every fixed integer $L \ge 1$ and every binary word $w \in \{0, 1\}^L$,

```math
\lim_{k \to \infty} \liminf_{N \to \infty} f_w\bigl(E_+(2^k); N\bigr)
= \lim_{k \to \infty} \limsup_{N \to \infty} f_w\bigl(E_+(2^k); N\bigr)
= \frac{2}{3}\, \mathbf{1}_{w = 0^L} + \frac{1}{3}\, \mathbf{1}_{w = 1^L}.
```

In particular:
1. *(Exact $1/3$ digit-1 law.)* $\lim_{k \to \infty} \liminf_{N \to \infty} f_1(E_+(2^k); N) = \lim_{k \to \infty} \limsup_{N \to \infty} f_1(E_+(2^k); N) = \frac{1}{3}$.
2. *(Asymmetric weak limit.)* Every subsequential weak limit $\mu_k$ of the symbolic empirical measures of $E_+(2^k)$ converges weakly as $k \to \infty$ to the asymmetric seam mixture $\frac{2}{3}\delta_{0^\infty} + \frac{1}{3}\delta_{1^\infty}$.
3. *(Unconditional binary simple nonnormality.)* For all sufficiently large $k$ (made fully explicit as $k \ge 78$ in Theorem 2), $E_+(2^k)$ is **not simply normal in base $2$**.

*Proof.* Fix $L \ge 1$ and any $\varepsilon \in (0, 1/100)$. Choose parameters in strict linear order (none depending on $N$ or $M$):
1. Choose $T > 0$ large enough that $e^{-3T/4} < \varepsilon/10$.
2. Choose an integer $r \ge 2$ large enough that $(3T/4)^{2r+1} / (2r+1)! < \varepsilon/10$, and put $J_{\max} := 2r$ and $\eta_{\rm mom} := \frac{\varepsilon}{100(1 + e^{3T/4})}$.
3. Use the odd-degree Bonferroni polynomial $B_{2r-1}(x) := \sum_{j=0}^{2r-1} \frac{(-1)^j}{j!} x^{\underline{j}}$, which satisfies $B_{2r-1}(0) = 1$ and $B_{2r-1}(n) = -\binom{n - 1}{2r - 1} \le 0$ for all integers $n \ge 1$.
4. Set $\gamma := \frac{1}{4 J_{\max}}$ (so $J\gamma \le 1/4$ for all $J \le J_{\max}$), $y_J := 1/4$ (so $J\gamma + 2 y_J \le 3/4 < 1$), $r_{\rm band} := 2$, and choose $m_0$ even sufficiently large that $\eta_{\rm bonf} < \eta_{\rm mom}/4$ for all $2 \le J \le J_{\max}$ (at slack $\varepsilon_P = 1/100$).
5. Choose $u_0 \ge 1$ and then $\beta > 0$ small enough that: $J_{\max}\gamma + (E_{\rm band}(2, m_0) + 1)\beta < 1$; $J_{\max} T_{\rm ch}(\gamma/\beta, 1; u_0) < \eta_{\rm mom}/4$; $T_{\rm ch}(1/(4\beta), J_{\max}; u_0) < \eta_{\rm mom}/8$; and $(1 + 4 H_0) T \cdot T_{\rm ch}(\gamma/\beta, 1; u_0) < \varepsilon/40$ (fixing $\tau_{\rm bad} = 1/4$, $\tau_{\rm far} = 1/5$, so $\tau_{\rm bad} + \tau_{\rm far} = 9/20 < 1/2$).
6. Choose $P$ and $\mathbf{e} = (e_p)_{p \le P}$ large enough that $\alpha_{\rm odd} \ge \frac{1}{2}(1 - \frac{\eta_{\rm mom}}{8 J_{\max}})$, $\alpha_4 \ge \frac{1}{4}(1 - \frac{\eta_{\rm mom}}{8 J_{\max}})$, $\alpha_+ \ge \frac{3}{4}(1 - \frac{\eta_{\rm mom}}{8 J_{\max}})$, $\frac{2 e^{S_{\rm bonf}} J_{\max}}{P} < \eta_{\rm mom}/4$, the band Mertens slack holds with $\varepsilon_P \le 1/100$, and $T(\eta_{P, \mathbf{e}} + 4\tilde\eta_{P, \mathbf{e}}) < \varepsilon/40$.
7. Choose $\Delta \ge 1$ large enough that $\frac{T}{\tau_{\rm far}} 2^{-\Delta} \frac{C_{U, +}}{\beta} < \varepsilon/20$.
8. Finally choose $k_0 = k_0(L, \varepsilon)$ large enough that for every $k \ge k_0$, setting $H := \lfloor T k \rfloor - \Delta - 1 \ge 1$, both the short-gap loss $\frac{1}{k}(C_{U, +} + \log(1/\beta) + L) < \varepsilon/20$ and the Riemann discretization error between $\frac{1}{2k}\sum_{h=1}^H (\frac{3(h + \Delta + 1)}{4k})^j$ and $\frac{2}{3}\int_0^{3T/4} t^j\, dt$ are at most $\frac{\eta_{\rm mom}}{4} (3T/4)^{j+1}/(j+1)$ for all $0 \le j \le 2r - 1$.

Now fix any $k \ge k_0$ and let $N \to \infty$. By Proposition 1.2 (injectivity + digit forcing) and $B_{2r-1}(X) \le \mathbf{1}_{X = 0}$,

```math
f_{0^L}\bigl(E_+(2^k); N\bigr)
\ge \frac{1}{N} \sum_{h=1}^{H} \sum_{j=0}^{2r-1} \frac{(-1)^j}{j!} F_j(\mathcal{G}_{\rm odd}; h)
  - \text{(short-gap, bad-source, and far-tail losses)} - o(1).
```

Apply Proposition 2.3(2) to every even $j \in \{0, 2, \dots, 2r - 2\}$ (for $j = 0$, $F_0(\mathcal{G}_{\rm odd}; h) = |\mathcal{G}_{\rm odd} \cap I_{\rm int}| \ge (\alpha_{\rm odd} - T_{\rm ch} - \eta_{P, \mathbf{e}} - o(1)) M$) and Proposition 2.3(1) to every odd $j \in \{1, 3, \dots, 2r - 1\}$, together with Lemma 1.3 for all subtracted losses:

```math
\liminf_{N \to \infty} f_{0^L}\bigl(E_+(2^k); N\bigr)
\ge \frac{2}{3} \int_0^{3T/4} \sum_{j=0}^{2r-1} \frac{(-t)^j}{j!}\, dt
  - \frac{2}{3} \eta_{\rm mom} \sum_{j=0}^{2r-1} \frac{(3T/4)^{j+1}}{(j+1)!} - \frac{\varepsilon}{5}.
```

Since $\sum_{j=0}^{2r-1} \frac{(-t)^j}{j!} \ge e^{-t} - \frac{t^{2r}}{(2r)!}$ on $t \ge 0$, the integral is at least $1 - e^{-3T/4} - \frac{(3T/4)^{2r+1}}{(2r+1)!} \ge 1 - \frac{\varepsilon}{5}$, giving $\liminf_{N \to \infty} f_{0^L}(E_+(2^k); N) \ge \frac{2}{3} - \varepsilon$. Repeating the identical calculation with $\mathcal{C} = \mathcal{G}_4$ (density $\alpha_4 \approx \frac{1}{4} = \frac{1}{2}\alpha_{\rm odd}$) gives $\liminf_{N \to \infty} f_{1^L}(E_+(2^k); N) \ge \frac{1}{3} - \varepsilon$.

Finally, since $\sum_{w \in \{0, 1\}^L} f_w(E_+(2^k); N) = 1$ for every $N \ge L$, these two lower bounds force simultaneously for every $k \ge k_0(L, \varepsilon)$:
- $\limsup_{N \to \infty} f_{0^L}(E_+(2^k); N) \le 1 - (\frac{1}{3} - \varepsilon) = \frac{2}{3} + \varepsilon$;
- $\limsup_{N \to \infty} f_{1^L}(E_+(2^k); N) \le 1 - (\frac{2}{3} - \varepsilon) = \frac{1}{3} + \varepsilon$;
- $\limsup_{N \to \infty} f_w(E_+(2^k); N) \le 2\varepsilon$ for every $w \in \{0, 1\}^L \setminus \{0^L, 1^L\}$.

Since $\varepsilon > 0$ was arbitrary, letting $k \to \infty$ completes the proof of Theorem 1. $\square$

---

## 4. Theorem 2: Explicit Certified Thresholds ($k_0 = 78$ for $E_+(2^k)$, $k_0 = 76$ for $E_+^*(2^k)$)

To make $k_0$ as small as rigorously possible for binary simple nonnormality ($\liminf_{N \to \infty} f_0(E_+(2^k); N) > \frac{1}{2}$), we replace the Bonferroni polynomial $B_{2r-1}(x)$ (which wastes all roots at $x = 1, \dots, 2r - 1$) by **integer-root nonpositivity polynomials**

```math
q_{2r-1}(x) := (1 - x) \prod_{i=1}^{r-1} \frac{(x - a_i)(x - a_i - 1)}{a_i (a_i + 1)}
= \sum_{j=0}^{2r-1} c_j\, x^{\underline{j}},
```

where $2 \le a_1 < a_2 < \cdots < a_{r-1}$ are integers. For every integer $n \ge 1$, $1 - n \le 0$ and each consecutive-integer product $(n - a_i)(n - a_i - 1) \ge 0$, so $q_{2r-1}(0) = 1$ and $q_{2r-1}(n) \le 0$ for **all** $n \in \mathbb{Z}_{\ge 1}$. For instance, at degree $3$ with $(a_1, a_1 + 1) = (3, 4)$:

```math
q_3(x) = \frac{(1 - x)(x - 3)(x - 4)}{12} = 1 - x + \frac{5}{12} x^{\underline{2}} - \frac{1}{12} x^{\underline{3}},
\qquad
\frac{2}{3} \int_0^2 \left(1 - t + \frac{5}{12} t^2 - \frac{1}{12} t^3\right) dt = \frac{14}{27} = 0.518518\ldots > \frac{1}{2},
```

already doubling the margin of $(1 - x)(x - 17/5)^2 / (17/5)^2$ ($0.508367\ldots$) at degree $3$.

**Certification across all $k \ge k_0$.** Fix a degree-$(2r - 1)$ polynomial $q_{2r-1}(x) = \sum_{j=0}^{2r-1} c_j x^{\underline{j}}$ with certified alternating signs $(-1)^j c_j \ge 0$, together with explicit rational parameters $(\Delta, t_{\max}, \gamma, \beta, u_0, (u_J)_{J \text{ even}}, (r_J, m_{0,J})_{J \text{ odd}})$, $\tau_{\rm bad} = 1/100$, $\tau_{\rm far} = 489/1000$ ($\tau_{\rm bad} + \tau_{\rm far} = 499/1000 < 1/2$), and finite-$(P, \mathbf{e})$ slack $\varepsilon_P = 10^{-7}$. (Individual values of $b_1(m)$ depend on $m_{\le P}$ and the caps determine which sources enter $\mathcal{G}_+$, while the *mean bound* for the short-gap loss in Lemma 1.3(4) is independent of $(P, \mathbf{e})$ because $U_+(m_{\le P}) = U_+(m)$ on good sources; hence for each fixed $k \ge k_0$ we choose $P$ and $\mathbf{e}$ sufficiently large before $N \to \infty$ so that all small-prime and $p^2$-tail terms lie strictly within $\varepsilon_P$.) For the signed squarefree series $E_+^*(2^k) = \sum_{n \ge 1} \mu^2(n)/(2^{kn} + 1)$, the three explicit substitutions are: (i) exact coefficient $c_+^*(2^a r) = 2^{\omega(r)}$ ($a = 0$), $0$ ($a = 1$), $-2^{\omega(r) + 1}$ ($a \ge 2$); (ii) valuation correction $V_0^*(m) = \omega_{\le P}(\operatorname{odd}(m)) + \mathbf{1}_{4 \mid m}$; and (iii) pointwise stripped magnitude $|U_+^*(m)| = 1$ on nonzero sources, permitting $C_{U, +} = 1$, $\beta_{\rm odd} = 0$, and $H_0 = 1$. Put $H(k) := \lfloor \frac{4}{3} t_{\max} k \rfloor - \Delta - 1$ and define the exact discrete moments $M_j(k) := \frac{1}{2k} \sum_{h=1}^{H(k)} (\frac{3(h + \Delta + 1)}{4k})^j$. By Propositions 1.2 and 2.3 and Lemma 1.3:

```math
\liminf_{N \to \infty} f_0\bigl(E_+(2^k); N\bigr)
\ge \sum_{j=0}^{2r-1} c_j \bigl(1 + (-1)^{j+1}\varepsilon_j\bigr) M_j(k)
  - \frac{\beta_{\rm odd} + \log(1/\beta) + 2\varepsilon_P}{2k}
  - \frac{H(k)}{k} \cdot \frac{2^{-\Delta} C_{U, +}(1 + \varepsilon_P)}{\tau_{\rm far}\,\beta}
  - \frac{H(k) + 1}{k} \cdot \text{bad\_coeff}.
```

To certify **all** integers $k \ge k_0$ simultaneously without gaps:
1. For a crossover integer $K_{\rm tail}$, monotonicity of $t \mapsto t^j$ on $[0, \infty)$ yields the **closed-form monotone lower bound** valid simultaneously for **all** $k \ge K_{\rm tail}$:
   - for even $j$ ($c_j \ge 0$): $M_j(k) \ge \frac{2}{3(j+1)}\bigl((t_{\max} - \frac{3}{4K_{\rm tail}})^{j+1} - (\frac{3(\Delta + 1)}{4K_{\rm tail}})^{j+1}\bigr)$ (right-endpoint Riemann comparison);
   - for odd $j$ ($c_j \le 0$): $M_j(k) \le \frac{2}{3(j+1)} t_{\max}^{j+1} + \frac{1}{2K_{\rm tail}} t_{\max}^j$ (left-endpoint comparison plus top term);
   - $H(k)/k \le \frac{4}{3} t_{\max}$ and $(H(k)+1)/k \le \frac{4}{3} t_{\max} + 1/K_{\rm tail}$.
2. For every individual integer $k \in [k_0, K_{\rm tail} - 1]$, we evaluate the exact finite sum $M_j(k)$ directly in pure `fractions.Fraction` arithmetic.

**Theorem 2 (Explicit binary simple nonnormality and certified asymptotic brackets; Paper proof + Finite certificate; External input: elementary Mertens estimates).**
1. *(Unconditional explicit threshold for $E_+(2^k)$.)* For **every integer $k \ge 78$**, $E_+(2^k)$ is **not simply normal in base $2$**, with $\limsup_{N \to \infty} f_1(E_+(2^k); N) \le 0.499198 < \frac{1}{2}$ (outward-rounded ceiling of the certified rational upper bound).
2. *(Unconditional explicit threshold for $E_+^*(2^k)$.)* For **every integer $k \ge 76$**, $E_+^*(2^k) = \sum_{n \ge 1} \mu^2(n)/(2^{kn} + 1)$ is **not simply normal in base $2$**, with $\limsup_{N \to \infty} f_1(E_+^*(2^k); N) \le 0.499155 < \frac{1}{2}$.
3. *(Certified degree ladder.)* Every entry of the following table is certified in pure zero-float rational arithmetic in [`scripts/phase36_eplus_asymmetry.py`](../../scripts/phase36_eplus_asymmetry.py) for **all** $k \ge k_0$:

| Series & Polynomial | Roots $(a_i, a_i + 1)$ | $k_0$ | $\Delta$ | $t_{\max}$ | $\gamma$ | $1/\beta$ | Certified $\min_{k \ge k_0} \liminf f_0$ | Tail bound ($k \ge K_{\rm tail}$) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $E_+(2^k)$, deg 3 | $(3, 4)$ | **$713$** | $19$ | $2$ | $3/20$ | $60$ | $\ge 0.500440$ ($k = 713$) | $\ge 0.505321$ ($k \ge 1200$) |
| $E_+(2^k)$, deg 5 | $(2, 3, 6, 7)$ | **$127$** | $17$ | $2.66$ | $1/10$ | $80$ | $\ge 0.500829$ ($k = 127$) | $\ge 0.543601$ ($k \ge 400$) |
| $E_+(2^k)$, deg 7 | $(2, 3, 5, 6, 9, 10)$ | **$87$** | $17$ | $3.60$ | $7/100$ | $105$ | $\ge 0.500033$ ($k = 87$) | $\ge 0.546396$ ($k \ge 350$) |
| $E_+(2^k)$, deg 9 | $(2, 3, 5, 6, 8, 9, 11, 12)$ | **$80$** | $18$ | $4.38$ | $11/200$ | $150$ | $\ge 0.500626$ ($k = 80$) | $\ge 0.506491$ ($k \ge 350$) |
| $E_+(2^k)$, deg 11 | $(2, 3, 5, 6, 8, 9, 11, 12, 14, 15)$ | **$78$** | $19$ | $5.10$ | $11/240$ | $170$ | **$\ge 0.500802$** ($k = 78$) | $\ge 0.596105$ ($k \ge 1500$) |
| $E_+^*(2^k)$, deg 3 | $(3, 4)$ | **$698$** | $18$ | $2$ | $3/20$ | $60$ | $\ge 0.500442$ ($k = 698$) | $\ge 0.505339$ ($k \ge 1200$) |
| $E_+^*(2^k)$, deg 11 | $(2, 3, 5, 6, 8, 9, 11, 12, 14, 15)$ | **$76$** | $18$ | $5.10$ | $11/240$ | $170$ | **$\ge 0.500845$** ($k = 76$) | $\ge 0.593447$ ($k \ge 1500$) |

4. *(Certified two-sided asymptotic brackets & refutation of the $1/4$ illusion.)* Applying the degree-11 certificate simultaneously to $\mathcal{G}_{\rm odd}$ (giving $\liminf f_0$) and $\mathcal{G}_4$ (giving $\liminf f_1$) certifies (with directed downward lower bounds and upward upper bounds):

| Stretch $k$ | Certified $\liminf_{N \to \infty} f_1(E_+(2^k); N) \ge$ | Certified $\limsup_{N \to \infty} f_1(E_+(2^k); N) \le$ | Key Consequence |
| --- | --- | --- | --- |
| $78$ | $0.243439$ | $0.499198$ | Simply nonnormal in base $2$ ($< 1/2$) |
| $100$ | **$0.260153$** | $0.467461$ | **Strictly $> 1/4$** (refutes $1/4$ illusion) |
| $200$ | $0.291122$ | $0.408532$ | Brackets $1/3 = 0.333333\ldots$ |
| $500$ | $0.310569$ | $0.371441$ | Tightening around $1/3$ |
| $2000$ | $0.320549$ | $0.352384$ | Within $0.02$ of $1/3$ |

---

## 5. Theorem 3: Generalizations to Signed Lambert Families and the Dyadic-Rational Frequency Spectrum

The signed-packet competition mechanism applies to any radix-$b$ series $F = \sum_{m \ge 1} a(m) b^{-km}$ (using base-$b$ fractional-part digits $\{F\}$, including when $F < 0$) whose coefficients satisfy:
- **(S1) Periodic sign & support:** outside a finite prime set $p \le P$ and higher prime powers $p^2 \mid m$ ($p > P$), $\operatorname{sign}(a(m)) \in \{+, -, 0\}$ is determined by $m \bmod Q_0$ with limiting positive density $\lambda_+ > 0$ and negative density $\lambda_- > 0$ (putting $\lambda_{\rm tot} := \lambda_+ + \lambda_-$);
- **(S2) Additive radix valuation on primes:** for every prime $p > P$, $a(m)$ is divisible by $b^{\alpha}$ when $p \parallel m$ for a fixed integer $\alpha \ge 1$, so $v_b(a(m)) = \alpha \omega_{(P, z]}(m) + \alpha \omega_{>z}(m) + V_0(m_{\le P})$ on integers squarefree above $P$;
- **(S3) Multiplicative envelope for the $b$-stripped part:** writing $|a(m)| = b^{v_b(a(m))} |U(m)|$, $|a(m)| \ll m^{3/4}$ and $|U(m)| \le G(m)$ for a multiplicative function $G \ge 1$ with $G(p) = 1$ outside finitely many primes and polynomial growth $G(p^e) \ll e^C$ uniformly in $p$ and $e \ge 1$.

*Verification of the general transfer.* By (S3), $H_G := \sum_{d \ge 1} |(\mu * G)(d)| / d < \infty$ supplies the uniform linear bound $\sum_{m \le X} G(m) \le H_G X$, and on integers $m = dr$ squarefree above $P$ (with $d$ supported on counted primes $p > P$), $G(dr) = G(r)$. Hence the weighted Chernoff bound, the convergent prime-power exception tails $\sum_{p > P} \sum_{e \ge 2} G(p^e) p^{-e}$ and $\sum_{p \le P} \sum_{e > e_p} G(p^e) p^{-e}$, the far-good expansion $\prod_{z < p \le M}(1 + (b^\alpha - 1)/p) \le (1 + o(1)) \beta^{-(b^\alpha - 1)}$ (suppressed by $b^{-\Delta}$ as $\Delta$ is chosen after $\beta$), and the short-gap bound $\lfloor \log_b |U(m)| \rfloor \le G(m)$ plus mean $\alpha \log(1/\beta)$ for $\alpha \omega_{>z}(m)$ all transfer verbatim. For radix-$b$ forcing, scaling by $b^{j-1}$ factors out $b^{-h-1}$; setting $A := |U| b^{\alpha \omega_{>z}}$ and $h \ge \lfloor \log_b |U| \rfloor + \alpha \omega_{>z} + L$ yields $1 \le A \le b^{h+1-L} - 1$, so any signed tail error $|\delta| < 1/2$ forces $0^L$ (positive) or $(b-1)^L$ (negative), with column geometric sums bounded by $1/(b-1)$ (bad sources) and $b^{-\Delta}/(b-1)$ (far good sources).

For the $J$-tuple lattice count when $\alpha \ge 1$, fix $r_0 \bmod Q_0$ and $\mathbf{a} \bmod Q_0$, set $c_i := V_0(r_0 + a_i) - V_0(r_0)$ and $g := \gcd(k Q_0, \alpha)$. The congruence $k d_i - t_i - c_i \equiv 0 \pmod{\alpha}$ with $d_i \equiv a_i \pmod{Q_0}$ is solvable precisely when $t_i \equiv k a_i - c_i \pmod g$, in which case admissible $d_i$ form a single residue class modulo $Q_0 \alpha / g$. With Gaussian step $k/\alpha$ in $d_i$, each allowed $t_i$ contributes mass $g/(k Q_0)$, so across the integer window $W := h + \Delta + 1$ the exact count of allowed $t_i$ gives total weight $(W + O(g))/(k Q_0)$ per coordinate. After summing over $H = O(k)$, replacing the product of congruence-dependent widths by $W^j$ incurs an $O_{j, \alpha, T}(1/k)$ error, which vanishes as $k \to \infty$ (while at $\alpha = 1$ in Theorem 2, $g = 1$ and the width is exactly $W$). This yields the universal iterated large-$k$ word law

```math
\lim_{k \to \infty} \liminf_{N \to \infty} f_w\bigl(F(b^k); N\bigr)
= \lim_{k \to \infty} \limsup_{N \to \infty} f_w\bigl(F(b^k); N\bigr)
= \frac{\lambda_+}{\lambda_+ + \lambda_-}\, \mathbf{1}_{w = 0^L}
+ \frac{\lambda_-}{\lambda_+ + \lambda_-}\, \mathbf{1}_{w = (b - 1)^L}
\qquad (\forall w \in \{0, \dots, b - 1\}^L).
```

**Theorem 3 (Generalized signed Lambert families and dyadic-rational frequency spectrum; Paper proof + Finite certificate; External input: elementary Mertens estimates).**
1. *(Odd-modulus coprime signed Lambert series.)* For every odd integer $M \ge 1$, let $E_+^{(M)}(2^k) := \sum_{\gcd(n, M) = 1} (2^{kn} + 1)^{-1} = \sum_{m \ge 1} c_+^{(M)}(m) 2^{-km}$. Then $c_+^{(M)}(m) = (1 - v_2(m)) \tau^{(M)}(\operatorname{odd}(m))$ has $\lambda_+ = 1/2$, $\lambda_- = 1/4$, $\alpha = 1$ (on $p \nmid 2M$), and exact double limit $\lim_{k \to \infty} f_1(E_+^{(M)}(2^k); 2) = \frac{1}{3}$. Hence $E_+^{(M)}(2^k)$ is unconditionally **not simply normal in base $2$** for all $k \ge k_0(M)$.
2. *(Sharp contrast: symmetric even-modulus series and open cubic-character question.)*
   - For the odd-index signed Lambert series $E_{+, \rm odd}(2^k) := \sum_{n \text{ odd}} (2^{kn} + 1)^{-1}$ ($M = 2$), $c_{+, \rm odd}(m) = (-1)^{m-1}\tau(\operatorname{odd}(m))$ has genuinely periodic sign with $\lambda_+ = \lambda_- = 1/2$ and $\alpha = 1$, giving $\lim_{k \to \infty} f_w(E_{+, \rm odd}(2^k); 2) = \frac{1}{2}\mathbf{1}_{w = 0^L} + \frac{1}{2}\mathbf{1}_{w = 1^L}$ (in particular $f_1 \to 1/2$, proving non-2-normality at large $k$ without proving binary simple nonnormality).
   - *(Open remark on cubic characters.)* For a primitive cubic Dirichlet character $\chi \bmod q$ (`GF-31`), the six-entry phase profiles of $L_+(2^k)$ (signs $+, +, -, -, -, +$) and $L_-(2^k)$ (signs $0, +, +, 0, -, -$) are sign-symmetric, but each unramified nonsplit prime $\chi(p) = \omega^{\pm 1}$ occurring to exponent $1$ flips the phase parity modulo $2$ independently of any fixed congruence class modulo $Q_0$ (as pointed out in [R6](reviews/r6-eplus-asymmetry-sol.md)). Determining the large-$k$ seam law of $L_\pm(2^k)$ therefore requires a joint signed local-moment estimate incorporating the center phase parity and remains **Open**.
3. *(Higher-order alternating divisor series.)* For every integer $s \ge 1$, put $r = 2^s$ and $F_{2^k, +}(\tau_{r-1}) := \sum_{n \ge 1} \tau_{r-1}(n)/(2^{kn} + 1)$. Writing $m = 2^a u$ ($u$ odd), its $m$-th coefficient is $\bigl(\binom{a + r - 2}{r - 2} - \binom{a + r - 2}{r - 1}\bigr)\tau_r(u) = \binom{a + r - 2}{r - 2}(1 - \frac{a}{r - 1})\tau_r(u)$, which is positive for $0 \le a \le r - 2$ ($\lambda_+ = 1 - 2^{-(r-1)}$), zero for $a = r - 1$, and negative for $a \ge r$ ($\lambda_- = 2^{-r}$), with $\alpha = s$ ($\tau_r(p) = 2^s$) and polynomial prime-power envelope in (S3). Hence
   $$\lim_{k \to \infty} f_1\bigl(F_{2^k, +}(\tau_{2^s - 1}); 2\bigr) = \frac{1}{2^{2^s} - 1} \qquad \left(\frac{1}{3},\; \frac{1}{15},\; \frac{1}{255},\; \ldots\right),$$
   proving unconditional binary simple nonnormality for every $s \ge 1$ and all $k \ge k_0(s)$.
4. *(General-radix weighted signed squarefree Lambert series.)* For every integer radix $b \ge 3$, $E_{+, b}^*(b^k) := \sum_{n \ge 1} \mu^2(n)(b - 1)^{\omega(n)}/(b^{kn} + 1)$ has exact $m$-th coefficient $+b^{\omega(r)}$ ($m$ odd, density $1/2$), $+(b - 2)b^{\omega(r)} > 0$ ($m \equiv 2 \pmod 4$, density $1/4$), and $-b^{\omega(r) + 1} < 0$ ($4 \mid m$, density $1/4$), with $\alpha = 1$ and bounded $b$-stripped part $\le b$ (even for composite $b$). Hence $\lim_{k \to \infty} f_w(E_{+, b}^*(b^k); b) = \frac{3}{4}\mathbf{1}_{w = 0^L} + \frac{1}{4}\mathbf{1}_{w = (b-1)^L}$, distinguishing the $0^\infty$ and $(b-1)^\infty$ seam masses cleanly.
5. *(Dense dyadic-rational asymptotic frequency spectrum.)* Given any $r \ge 1$ and any prescribed sign sequence $S(0), S(1), \dots, S(r) \in \{-1, 0, +1\}$ (extended by $S(a) = S(r)$ for $a \ge r$ and $S(a) = 0$ for all $a < 0$) with $S$ not identically zero, define $c_j := S(j) - 2 S(j - 1) + S(j - 2) \in \mathbb{Z}$ for $0 \le j \le r + 1$. Then the finite $\mathbb{Z}$-linear combination $F_S(2^k) := \sum_{j=0}^{r+1} c_j E(2^{2^j k})$ has $m$-th coefficient $S(v_2(m))\,\tau(\operatorname{odd}(m))$ (verified identically by second differences), with $\lambda_\pm = \sum_{a < r:\, \pm S(a) > 0} 2^{-a-1} + \mathbf{1}_{\pm S(r) > 0} 2^{-r}$. In particular, setting $S(a) \in \{-1, +1\}$ with no zeros realizes **every dyadic rational $p/2^r \in (0, 1)$** as the double limit $\lim_{k \to \infty} f_1(F_S(2^k); 2)$, proving unconditional binary simple nonnormality for every $p/2^r \ne 1/2$ and all $k \ge k_0(S)$.

---

## 6. Adversarial Self-Audit, Residual Obstructions, and Verification Scope

### 6.1 Where the method stops and what remains open

1. **Gap $1 \le k \le 77$ for $E_+(2^k)$ (including $E_+(8)$, $E_+(4)$, and `BC-39` $E_+(2)$):**
   Our explicit threshold $k_0 = 78$ bottoms out near $78$ across degrees $9$–$13$ under the chosen parameter budgets: the Markov far-tail buffer $\Delta = 18$–$19$ shifts the isolation window $[q_0(m) - h, q_0(m) + \Delta]$ by $\Delta + 1 \approx 20$, costing $\frac{\Delta + 1}{2k} \approx \frac{10}{k}$ in the $0$-digit lower bound, while the $\omega_{>z}(m)$ short-gap loss costs $\frac{\log(1/\beta)}{2k} \approx \frac{2.6}{k}$, for a combined $O(1/k)$ cost of $\approx \frac{12.6}{k}$. Since the maximum possible margin above $1/2$ is $\frac{2}{3} - \frac{1}{2} = \frac{1}{6} \approx 0.1667$, this gives an estimated floor near $k \approx 12.6 / 0.1667 \approx 75$ for the chosen Markov-buffer and band-Bonferroni budgets, without replacing the global Markov buffer $\Delta$ by a **local carry-sign analysis** of the $\Delta$ columns immediately to the right of $q_0(m)$ (or by reducing $1/\beta$ using a tighter lower-bound sieve than elementary band-Bonferroni). In particular, binary simple normality of $E_+(8)$ ($k = 3$), $E_+(4)$ ($k = 2$), and $E_+(2)$ ($k = 1$, `BC-39`) remains **Open**.
2. **Exact convergence of $f_1(E_+(2^k); N)$ as $N \to \infty$ for a *fixed* $k$:**
   Theorem 1 proves that $\liminf_{N \to \infty} f_1(E_+(2^k); N)$ and $\limsup_{N \to \infty} f_1(E_+(2^k); N)$ both tend to $1/3$ as $k \to \infty$, and Theorem 2 gives explicit two-sided brackets for every $k \ge 78$. Whether the single limit $\lim_{N \to \infty} f_1(E_+(2^k); N)$ exists for a fixed $k$ (e.g. $k = 100$) remains **Open** (this is strictly stronger than binary simple nonnormality and would require controlling the exact distribution of local packet collisions).
3. **Key subtleties verified during adversarial audit:**
   - *Common $2^{-h}$ rescaling in Proposition 1.2:* At $j = q_0(m) - h$ with $h \asymp k$, the target term is $2^{-h-1} U_+(m_{\le P}) 2^{\omega_{>z}(m)}$. Factoring out $2^{-h-1}$ reduces tail control to $E_{\rm far}(q_0(m)) + E_{\rm bad}(q_0(m)) < 1/2$ at scale $1$ (depending only on $q_0(m)$, independent of $h$), avoiding any $2^h = 2^{\Theta(k)}$ Markov blowup. Note the distinct test windows: good competitors are excluded on $[q_0(m) - h, q_0(m) + \Delta]$, while bad sources are excluded by their true least-bit column $q(m') \in [q_0(m) - h, q_0(m)]$ with a separate right-tail bound $E_{\rm bad}(q_0(m)) < \tau_{\rm bad}$.
   - *Bad primes $p \mid \Delta(\mathbf{d})$ for $J \ge 3$:* Unlike GF-106 ($J = 2$), primes dividing $d_b - d_a$ ($a, b \ge 1$) do not cancel in $U(m_0 + d_i) - U(m_0)$. Retaining them inside the independent residue model preserves $\mathbb{E}[\mathbf{Z}_p] = \mathbf{0}$, contributes $O_J(\log\log\log L_{\rm log}) = o(L_{\rm log})$ to the covariance, and still satisfies $s_p \le J$ in both the Selberg and band-Bonferroni sieves.
   - *Zero-$+1$ Chernoff sums:* Expanding $D(m)^\alpha$ over all $m \le M$ (without congruence mod $Q_0$) avoids any $+1$ endpoint sum; for $m \in \mathcal{G}_{\rm odd}$ at $j = 0$, bounding $\#\{m \le M : 2 \nmid m, D(m) > M^\gamma\} \le \#\{m \le M : D(m) > M^\gamma\}$ pays only a safe factor of $2$.
   - *Strict separation of $P, \mathbf{e}$ from the short-gap mean bound and $\Delta$:* Absorbing $V_0(m) = v_2(c_+(m_{\le P}))$ into $q_0(m)$ and bounding the short-gap sum $\sum (b_L(m) - 1)$ directly by Lemma 1.3(4) (whose upper bound is independent of $(P, \mathbf{e})$) decouples $P$ and $\mathbf{e}$ from the $O(1/k)$ budget, allowing $k_0$ to drop from $> 10^{10}$ to $78$.

### 6.2 Isolated finite measurements (`[finite]`): the finite-scale $1/4$ illusion

The following exact 6,000-bit prefix digit-1 frequencies of $E_+(2^k)$ were computed in `scripts/phase36_eplus_asymmetry.py` by pure integer enclosures of $\sum (2^{kn} + 1)^{-1}$. They are **Finite measurements only** and play zero role in any proof.

| Stretch $k$ | First $6{,}000$ bits: ones count | Finite prefix $f_{1, 6000}$ (`[finite]`) | Proved asymptotic $\liminf / \limsup$ (Thms. 1–2) |
| --- | --- | --- | --- |
| $1$ ($E_+(2)$) | $2{,}954$ | $0.49233$ | Open (`BC-39`) |
| $2$ ($E_+(4)$) | $2{,}396$ | $0.39933$ | Open |
| $3$ ($E_+(8)$) | $1{,}993$ | $0.33216$ | Open |
| $4$ ($E_+(16)$) | $1{,}850$ | $0.30833$ | Open |
| $8$ ($E_+(256)$) | $1{,}679$ | $0.27983$ | Open |
| $16$ | $1{,}589$ | $0.26483$ | Open |
| $32$ | $1{,}542$ | $0.25700$ | Open (finite scale near $1/4$; double limit as $N \to \infty$ then $k \to \infty$ is $1/3$) |

At $N = 6{,}000$ and $k = 32$, $\sqrt{\log\log(6000/32)} \approx 1.29 \ll 32$, so $\omega(m)$ has not yet decohered the deterministic mod-4 pattern $(+, 0, +, -, \dots)$ whose gaps produce $1$s on only $1/4$ of positions. Only at astronomically large $N$ ($\sqrt{\log\log(N/k)} \gg k$) does $\omega$-decoherence take over: Theorem 1 proves that the inner $N$-envelopes converge to $1/3$ in the double limit $N \to \infty$ followed by $k \to \infty$, and Theorem 2 already certifies $\liminf_{N \to \infty} f_1(E_+(2^{100}); N) \ge 0.260153 > 1/4$ at fixed $k = 100$.

### 6.3 Verification ledger

Running `python -B scripts/phase36_eplus_asymmetry.py` (standard library only, with an AST check for zero `float` literals, zero explicit `float()` calls, and zero `math` imports, and exact `int`/`Fraction` operands verified across all configured computations) exits with status `0` and increments **34,972 check counters**:
- **28,707 `[exact]`:** coefficient identities for $E_+(2^k)$ ($m \le 4000$), $E_+^*(2^k)$ ($m \le 2000$), $E_+^{(M)}(2^k)$ ($M \in \{3, 5, 7, 15\}$), $E_{+, \rm odd}(2^k)$, $F_{2^k, +}(\tau_{2^s - 1})$ ($s = 1, 2, 3$), $E_{+, b}^*(b^k)$ ($b \in \{3, 4, 5, 10\}$), dyadic-rational linear combinations $\sum c_j E(2^{2^j k})$, $\lfloor \log_2 U \rfloor \le (U - 1)/2$ ($U \le 10{,}001$), deterministic digit forcing and sharpness across both signs, injectivity on finite schedules, $\det(I_j + \mathbf{1}\mathbf{1}^T) = j + 1$ ($1 \le j \le 12$), and Bonferroni polynomials $B_{2r-1}$ ($1 \le r \le 6$).
- **6,258 `[encl]`:** outward-rounded rational Euler-product bounds for $C_{U, \rm odd}, C_{U, +}, \beta_{\rm odd}, H_0$ (with explicit rational assertions against the published ceilings); exact falling-factorial identities and integer nonpositivity through $n = 200$ for $q_3, q_5, q_7, q_9, q_{11}$; rational Chernoff, Selberg, and band-Bonferroni sieve bounds; exact finite-sum plus all-$k \ge K_{\rm tail}$ monotone certificates establishing $k_0 = 713, 127, 87, 80, 78$ for $E_+(2^k)$ and $k_0 = 698, 76$ for $E_+^*(2^k)$; and outward-rounded two-sided asymptotic brackets at $k \in \{78, 100, 200, 500, 2000\}$ (each explicitly asserted against the published decimals).
- **7 `[finite]`:** isolated exact integer enclosures of the first 6,000 fractional binary bits of $E_+(2^k)$ for $k \in \{1, 2, 3, 4, 8, 16, 32\}$.
