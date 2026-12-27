# Binary Champernowne cross-piece ties: two-sided rigidity, 2-adic/mod-$d$ exclusions, and residual configurations

**Outcome (c) — Paper proof with exact finite certificate (sharp structural exclusions + complete residual classification).** We analyze cross-piece ties $G_t(L_r) + \beta_r = G_t(L_s) + \beta_s = (1 + t)\Psi(t)$ ($L_r < L_s$) at any hypothetical rational minimizing cut $t = a / q \in I$ ($q = 2^p d$, $d > 1$ odd, $P = \mathrm{ord}_d(2)$, $Q = \mathrm{ord}((1+t) \bmod 2) \in \{q, 2q\}$) of the binary Champernowne discrepancy profile $\Psi(t) = \max_{z \in [0, 1]} H(t, z)$, preserving the localized Phase 90/91 enclosures $I \times J$ and $q_t, q_z > 2^{66\,068\,480}$ of [GF-650](../../phase91/Binary/README.md) without merely extending the $67\,108\,864$-bit common prefix.

**Main results.**
1. **Pure periodicity & two-sided rigidity (Theorems 1–2).** At any rational minimizing cut $t \in I$ ($\delta = |t - T| > 0$), the variable budget satisfies $N(\delta) = \lfloor \rho / \delta \rfloor - n_0 - 404 \ge N = 2^{26} = 67\,108\,864$ and $N(\delta) < \frac{36}{127} q < Q$, with $N_{\mathrm{back}}(\delta) = N(\delta) - 40 \ge 67\,108\,824$. For every tilt $L \in [L_{\min}, L_{\max}]$ avoiding thresholds on its first $Q$ steps (in particular every active tilt $L_r$ and every non-kink tilt), $\Lambda_Q(L) = L$, forcing **every** active endpoint $z \in Z(t)$ and **every** intermediate non-kink $G_t$-slope $z^*(L)$ on $[L_{\min}, L_{\max}]$ to be **purely periodic in base 2** (binary preperiod $0$, exact minimal period $Q$, odd reduced denominator dividing $2^Q - 1$) and to agree with the reference periodic cycle $w$ of $T = 167809/520192$ on **both** its first $N(\delta)$ bits (forward Archimedean lock) **and** its last $N_{\mathrm{back}}(\delta)$ bits (backward 2-adic lock $z \equiv w \pmod{2^{N_{\mathrm{back}}(\delta)}}$ in $\mathbb{Z}_2$).
2. **Unconditional 2-adic cross-piece tie identity (Theorem 3).** For every pair of tied active endpoints $z_r < z_s$ (adjacent or nonadjacent, regardless of the number of $G_t$-kinks), the weighted barycenter $b_{r, s} = -\Delta\beta / \Delta L$ of all intervening breakpoints satisfies
   ~~~math
   2^p \Delta L \cdot (b_{r, s} - w)
   = 2^p \sum_{k = r + 1}^{s} w_k (b_k - w) \equiv 0 \pmod{2^{N_{\mathrm{back}}(\delta)}}
   ~~~
   in the 2-adic integers $\mathbb{Z}_2$. This unconditionally eliminates:
   - **all odd-preperiodic-count ties** ($|S_{\mathrm{pre}}| \equiv 1 \pmod 2$), and in particular **every adjacent preperiodic tie** ($S_{\mathrm{pre}} = \{i\}, S_{\mathrm{cyc}} = \emptyset$);
   - **purely preperiodic / mesh-only ties** below double-exponent denominators: $S_{\mathrm{cyc}} = \emptyset$ forces $2^{\min(p - \max S_{\mathrm{pre}},\, N_{\mathrm{back}}(\delta))} \mid |S_{\mathrm{pre}}|$ ($|S_{\mathrm{pre}}| \ge 2$ even) and $2^{p - i_{\min}} d > 2^{2N - R - 41} = 2^{133\,177\,303}$ (hence $q > 2^{133\,177\,343}$), and if the entire hull $\mathrm{conv}(Z(t))$ avoids cyclic breakpoints then opposite drifts force a mesh point $a_0/P \in (z_{\min}, z_{\max})$ and hence **$P > 2^{N(\delta) - R} \ge 2^{66\,068\,480}$** (an exponential jump over $P > 66\,068\,480$);
   - **late-cyclic adjacent ties** ($S_{\mathrm{pre}} = \emptyset, S_{\mathrm{cyc}} = \{\ell\}$ with $k = P - \ell < N_{\mathrm{back}}(\delta)$) whose $M = N_{\mathrm{back}}(\delta) - k$ preceding cyclic binary digits of $t$ fail to match the last $M$ bits of the $R$-cycle of $w$ bit-for-bit (forcing `100` for $M \ge 3$ and `1(100)^{19}` for $M \ge 58$), and forces the product bound $d \cdot 2^{P - \ell_{\min}} > 2^{133\,177\,303}$ for all purely cyclic ties (with no uniform doubled exponent for $d$ alone).
3. **Unconditional modulo-$d$ cyclic-count congruence (Theorem 4).** Every cross-piece tie at a rational minimizing cut $t = a/(2^p d) \in I$ satisfies
   ~~~math
   |S_{\mathrm{cyc}}| \cdot (2^Q - 1)
   \equiv P \sum_{(m, \theta) \in \mathcal{M}(r, s)} 2^{Q - m - \ell_\theta} m_\theta \pmod d.
   ~~~
   For every prime $r \mid \gcd(d, P)$ satisfying the **explicit order condition $\mathrm{ord}_r(2) \nmid Q$**, the prime power $r^{\min(v_r(d),\, v_r(P))}$ divides $|S_{\mathrm{cyc}}|$. In particular, at any rational minimizing cut $t \in I$, **every adjacent cyclic tie ($|S_{\mathrm{cyc}}| = 1$) is eliminated** whenever $\gcd(d, P)$ has a prime factor $r$ with $\mathrm{ord}_r(2) \nmid Q$ — including every non-Wieferich prime power $d = r^e$ ($e \ge 2$, any $p \ge 0$) whose order $\mathrm{ord}_r(2)$ has an **odd prime factor**, and every purely periodic $p = 0$, odd-$a$ rational minimizing cut with any non-Wieferich prime power $d = r^e$ ($e \ge 2$). Non-Fermat primes dividing a Fermat number can still have power-of-2 order — e.g., the non-Fermat, non-Wieferich control $r = 641 \mid 2^{32} + 1$ has $\mathrm{ord}_{641}(2) = 64$, so at $p = 5$ ($Q = 64d$) the order test fails for arbitrarily large $e$ (§4).
4. **Strict local-minimum cusp barrier & complete residual classification (Theorem 5, §5.3).** Any non-dyadic rational cut with opposite nonzero active drifts is a **strict local V-minimum** of $\Psi$ with $\Psi(t^* + \delta) - \Psi(t^*) \ge \Omega(|\delta|\log_2(1/|\delta|)) > 0$ on both sides, ruling out sufficiently small local descent at the cut (without ruling out every global or return-map argument or proving that any tie exists). Five residual cross-piece tie families survive Theorems 1–5 (§5.3): (R1) even purely preperiodic sets meeting the divisibility and size bounds, (R2) early-index cyclic singletons ($P - \ell \ge N_{\mathrm{back}}(\delta)$), (R3) late-index cyclic singletons passing the $w$-digit lock, (R4) multi-cyclic sets, and (R5) mixed preperiodic-plus-cyclic sets — all subject to the full Theorems 3–4 congruences and global score comparison. Even if uniform cross-piece exclusion were later proved to force irrational $(t^*, z^*)$, irrationality of $(t^*, z^*)$ alone would still **not** imply irrationality of $M$ or uniqueness of $t^*$.

**Scope and evidence.** Revision base commit: `3a3681e353995275841821367d748ce356ffc386` (revised after [D-review.md](../../../reviews/phase92/D-review.md)). Inputs: Phase 90 localization $I \times J$ ([GF-646](../../phase90/Extremizers/README.md)), Phase 90 twin certificate and candidate cascade ([GF-645](../../phase90/Profile/README.md)), and Phase 91 branch recursion and local no-tie theorem ([GF-650](../../phase91/Binary/README.md)). No Lean claim is made here. Cross-model review is **not** independent human peer review. Finite computations certify only their stated finite facts and supply no universal proof.

---

## 0. Sharp written discriminator (before computation)

Before running any new calculation, we isolate why naive cross-piece exclusion routes fail and where a genuine arithmetic discriminator lives:

1. **Why pure Archimedean secant-slope / subgradient bracketing cannot exclude cross-piece ties.** On $[L_r, L_s]$, $G_t(L) = \max_z (C(t, z) + L z)$ is convex with subdifferential $\partial G_t(L) = \mathrm{conv}(Z_t^*(L))$ monotone in $L$. For any tie $G_t(L_s) - G_t(L_r) = -\Delta\beta = b_{r, s}\Delta L$, the tie condition is equivalent to $\frac{1}{\Delta L}\int_{L_r}^{L_s} z^*(L)\,dL = b_{r, s}$. Because $z_r < b_{r+1} \le b_{r, s} \le b_s < z_s$, **both** the weighted barycenter $b_{r, s}$ and the average subgradient lie strictly inside $(z_r, z_s)$. Endpoint monotonicity of $\partial G_t$ alone does not rule out exact equality of this integral with $b_{r, s}$ — indeed a genuine adjacent cyclic tie occurs at $t = 1/3$ with $z_0 = 2/7 < 1/3 < 4/7 = z_1$, where $G_{1/3}$ is **not** a single-kink two-line function on $[-10/9, 2/9]$ (as $G_{1/3}(0) \ge C(1/3, 2/5) = 176/225 > 16/21$, §6.1).
2. **Why local perturbation / second-variation descent fails on the common cylinder.** At any rational cut $t^*$ whose active endpoints have opposite nonzero periodic drifts $d(z_-) < 0 < d(z_+)$, shifting $t^*$ by $+\delta$ raises $H(\cdot, z_+)$ at rate $+\frac{d(z_+)}{1+t^*}\delta\log_2(1/\delta)$, while shifting by $-\delta$ raises $H(\cdot, z_-)$ at rate $+\frac{-d(z_-)}{1+t^*}|\delta|\log_2(1/|\delta|)$ (§5.1). Sufficiently small local perturbations around $t^*$ never descend the upper envelope $\Psi = \max_z H$ when an opposing peak rises.
3. **Where the genuine discriminator lives: exact piecewise-affine integration + backward attractor rigidity + periodic-denominator arithmetic.** Because $t \in \mathbb{Q} \cap I$ is rational, $G_t$ is **exact piecewise affine** on $[L_r, L_s]$ with finite kink set $\{\xi_1 < \dots < \xi_M\}$, and every kink's merge-block jump $D_\theta$ equals the threshold denominator $m_\theta$ ($D_\alpha = 5 = m_\alpha$, $D_\beta = 28760941 = m_\beta$). Combining this exact identity with **backward** 40-step synchronization along the attractor of $T_t$ locks every slope $z^{(j)}$ **2-adically** to $w \pmod{2^{N_{\mathrm{back}}(\delta)}}$ and every kink jump to $0 \pmod{2^{N_{\mathrm{back}}(\delta)}}$, collapsing the entire unknown kink sum modulo $2^{N_{\mathrm{back}}(\delta)}$ (Theorem 3) while simultaneously exposing an exact modulo-$d$ divisibility constraint on $|S_{\mathrm{cyc}}|$ (Theorem 4).

---

## 1. Conditional structure at a rational minimizing cut

Keep the exact notation of [GF-650](../../phase91/Binary/README.md): $Sx = \{2x\}$, $h = 1 + t$, $c_t(y) = \min(y, 1-y) - \min(t, (2y-1)_+) + ty$, $K(u, z) = \min(u, z) - uz$, $C(t, z) = \sum_{i \ge 0} 2^{-i} c_t(S^i z)$, $W(t, z) = \sum_{i \ge 0} 2^{-i} K(S^i t, z)$, $A = C - W$, $H = A/(1+t)$, $\Psi(t) = \max_z H(t, z)$, $Z(t) = \{z : H(t, z) = \Psi(t)\}$, $M = \min_t \Psi(t)$, $D = 2^{50}$,

~~~math
I = [T_L, T_R] = \left[\frac{363204619577674}{D},\; \frac{363204619577687}{D}\right], \qquad
J = [Z_L, Z_R] = \left[\frac{640229913544984}{D},\; \frac{640229913545000}{D}\right],
~~~

$T = 167809/520192 \in I$, $E = \max(T - T_L, T_R - T)$, $U = 0.33145574521817042 > M$, and $w = W_R/(2^R - 1)$ the unique active endpoint at $T$ ($R = 1\,040\,384$, $L_0 = 1496319/8258048$, $\rho = 36/66064384$, $N = 2^{26} = 67\,108\,864$).

### 1.1 Exact breakpoint partition: preperiodic vs. cyclic disjointness

Let $t = a / q \in (0, 1)$ be any non-dyadic rational in lowest terms, with $q = 2^p d$, $p \ge 0$, $d > 1$ odd, $P = \mathrm{ord}_d(2) \ge 2$, and $B = 2^P - 1$ (odd, $d \mid B$). Write $u_k = S^k t = \{2^k t\}$.

**Proposition 1.1 (Disjointness, reduced denominators, and weights).**
1. The preperiodic iterates $u_0, \dots, u_{p-1}$ are pairwise distinct; each $u_i = c_i / (2^{p - i} d)$ has **exact reduced denominator** $2^{p - i} d$ (even) and **odd numerator** $c_i = a \bmod (2^{p - i} d)$ coprime to $d$, and appears once in $(u_k)_{k \ge 0}$ with sweep weight $w(u_i) = 2^{-i}$.
2. The cyclic iterates $u_p, \dots, u_{p + P - 1}$ are pairwise distinct; each $u_{p + \ell} = c_{p + \ell} / d$ has **exact reduced denominator** $d$ (odd) with $c_{p + \ell} = (2^\ell a) \bmod d$ coprime to $d$, and appears at $p + \ell + m P$ ($m \ge 0$) with total geometric sweep weight $w(u_{p + \ell}) = \frac{2^{-(p + \ell)}}{1 - 2^{-P}} = \frac{2^{P - \ell}}{2^p B}$.
3. The preperiodic and cyclic sets are completely disjoint (even vs. odd reduced denominators), giving exactly $K = p + P$ distinct breakpoints $0 = b_0 < b_1 < \dots < b_K < b_{K + 1} = 1$ with total weight $\sum_{k = 1}^{K} w_k = 2$.

*Proof.* Since $\gcd(a, 2^p d) = 1$, when $p \ge 1$ the numerator $a$ is odd and $\gcd(a, d) = 1$. For $0 \le i < p$, $2^i t = a / (2^{p - i} d)$, so $c_i = a \bmod (2^{p - i} d)$ is odd (as $2^{p - i} d$ is even) and satisfies $\gcd(c_i, d) = \gcd(a, d) = 1$. Thus the reduced denominator of $u_i$ is $2^{p - i} d$, strictly decreasing in $i$, proving pairwise distinctness of preperiodic points and disjointness from cyclic points (whose denominators divide odd $d$). For $0 \le \ell < P$, $u_{p + \ell} = \{2^\ell a / d\} = c_{p + \ell} / d$ with $\gcd(c_{p + \ell}, d) = \gcd(2^\ell a, d) = 1$, so every cyclic iterate has exact reduced denominator $d$, and minimality of $P = \mathrm{ord}_d(2)$ makes them pairwise distinct. The weights sum to $(2 - 2^{1 - p}) + 2^{-p}(2 - 2^{1 - P})/(1 - 2^{-P}) = 2$. $\square$

### 1.2 Supporting lines, convex envelope $G_t$, and weighted barycenter

On each closed sweep piece $I_r = [b_r, b_{r + 1}]$ ($0 \le r \le K$), the negative sweep is affine, $-W(t, z) = L_r z + \beta_r$, with

~~~math
L_r = \sum_{k = 1}^{K} w_k b_k - \sum_{k = r + 1}^{K} w_k, \qquad
\beta_r = -\sum_{k = 1}^{r} w_k b_k.
~~~

Convexity gives $-W(t, z) = \max_{0 \le r \le K} (L_r z + \beta_r)$ on $[0, 1]$, and hence

~~~math
(1 + t) \Psi(t) = \max_{0 \le r \le K} \bigl( G_t(L_r) + \beta_r \bigr), \qquad
G_t(L) = \max_{z \in [0, 1]} \bigl( C(t, z) + L z \bigr).
~~~

For any two distinct pieces $0 \le r < s \le K$, set $\Delta L = L_s - L_r$ and $-\Delta\beta = -(\beta_s - \beta_r)$. Then

~~~math
\Delta L = \sum_{k = r + 1}^{s} w_k > 0, \qquad
-\Delta\beta = \sum_{k = r + 1}^{s} w_k b_k > 0, \qquad
b_{r, s} := \frac{-\Delta\beta}{\Delta L} = \frac{\sum_{k = r + 1}^{s} w_k b_k}{\sum_{k = r + 1}^{s} w_k}.
~~~

- **Adjacent pieces ($s = r + 1$):** the supporting lines intersect at the single separating breakpoint $b_{r, r + 1} = b_{r + 1}$.
- **Nonadjacent pieces ($s > r + 1$):** the supporting lines intersect at the **weighted barycenter** $b_{r, s} \in (b_{r + 1}, b_s)$ of all intervening breakpoints, with weights $w_k$ accounting for both preperiodic ($2^{-i}$) and cyclic ($2^{P-\ell}/(2^p B)$) jumps.

A genuine cross-piece tie between $r < s$ at $t$ requires $G_t(L_r) + \beta_r = G_t(L_s) + \beta_s = (1 + t)\Psi(t)$, equivalently

~~~math
\frac{G_t(L_s) - G_t(L_r)}{L_s - L_r} = b_{r, s},
~~~

with active maximizers $z_r \in Z_t^*(L_r) \cap (b_r, b_{r + 1})$ and $z_s \in Z_t^*(L_s) \cap (b_s, b_{s + 1})$ (open interiors by GF-650 A1).

### 1.3 Opposite-drift hull dichotomy: cyclic residue vs. mesh point

At a rational minimizing cut $t = a / (2^p d) \in I$, GF-650 establishes: $t \ne T$, $Z(t) \subset J$ is finite with $|Z(t)| \ge 2$, disjoint from $\{u_k\} \cup \{j / P\} \cup \mathbb{Z}[1/2]$; active endpoints are pairwise separated by sweep breakpoints; every rational in $\mathrm{conv}(Z(t))$ has reduced denominator $> 2^{N - R} = 2^{66\,068\,480}$ (so $d > 2^{66\,068\,480}$ and $P > 66\,068\,480$); and $Z(t)$ contains endpoints of opposite nonzero periodic drifts $d(z) = z - a(z) / P$, where $a(z) = \#\{0 \le \ell < P : u_{p + \ell} < z\}$.

For any two active endpoints $z_r < z_s$, let $S_{\mathrm{pre}} = \{0 \le i < p : z_r < u_i < z_s\}$ and $S_{\mathrm{cyc}} = \{0 \le \ell < P : z_r < u_{p + \ell} < z_s\}$, and put $c = |S_{\mathrm{cyc}}|$. Then

~~~math
d(z_s) - d(z_r) = (z_s - z_r) - \frac{c}{P}.
~~~

This yields a sharp structural dichotomy for the full active hull $\mathrm{conv}(Z(t)) = [z_{\min}, z_{\max}]$:

- **Mesh-point regime ($S_{\mathrm{cyc}} = \emptyset$ on $[z_{\min}, z_{\max}]$).** Across preperiodic breakpoints, $a(z) = a_0$ is constant, so $d(z) = z - a_0 / P$ increases strictly with slope $+1$. Opposite drifts force $d(z_{\min}) < 0 < d(z_{\max})$, hence $z_{\min} < a_0 / P < z_{\max}$. Because $a_0 / P \in \mathrm{conv}(Z(t))$ has denominator dividing $P$, GF-650's hull bound forces **$P > 2^{N(\delta) - R} \ge 2^{66\,068\,480}$** (not merely $P > 66\,068\,480$). In addition, $S_{\mathrm{pre}} \ne \emptyset$ must separate $z_{\min}$ and $z_{\max}$, activating Theorem 3's parity and double-exponent bounds below.
- **Cyclic-drop regime ($c = |S_{\mathrm{cyc}}| \ge 1$ between some active pair $z_r < z_s$).** Whenever $P \le 2^{N(\delta)}$ (or more generally $z_s - z_r < c / P$), we have $d(z_s) < d(z_r)$, so opposite drifts take the reversed orientation **$d(z_r) > 0 > d(z_s)$**, and when $c = 1$ the single cyclic residue drops $d(z)$ across zero with **no mesh point $j/P$ required in $(z_r, z_s)$**.

Also record the $\delta$-parameterized slope separation and explicit variable budget: put $\delta = |t - T| \in (0, E]$ and $n_0 = \lfloor \log_2(1 / (100\delta)) \rfloor \ge 39$ (since $2^{39} E < 1/100$). For $0 \le i \le n_0$, $2^i \delta \le 1/100$ while every orbit point of $T$ lies at distance $> 1/100$ from $\{0, 1\} \cup J$, so **every breakpoint $b_k \in J$ has orbit index $i_k \ge n_0 + 1 \ge 40$**, whence

~~~math
0 < \Delta L \le \sum_{i = n_0 + 1}^{\infty} 2^{-i} = 2^{-n_0} < 200 \delta.
~~~

Furthermore, for any active slope $L_r$ (and hence by convexity for every intermediate tilt $L \in [L_{\min}, L_{\max}]$), the indicators $\mathbf{1}_{u_i > z}$ and $\mathbf{1}_{u_i^{(T)} > w}$ agree for $0 \le i \le n_0$ (contributing at most $(n_0 + 1)\delta$), while each tail term $(u_i - \mathbf{1}_{u_i > z}) - (u_i^{(T)} - \mathbf{1}_{u_i^{(T)} > w})$ for $i \ge n_0 + 1$ lies strictly in $(-2, 2)$ and $\sum_{i = n_0 + 1}^\infty 2^{-i} \cdot 2 = 2^{1 - n_0} < 400\delta$, giving the **strict** inequality

~~~math
|L - L_0| < (n_0 + 401)\delta \qquad \bigl(L \in [L_{\min}, L_{\max}]\bigr).
~~~

Define the $\delta$-dependent forward and backward budgets

~~~math
N(\delta) := \lfloor \rho / \delta \rfloor - n_0 - 404, \qquad
N_{\mathrm{back}}(\delta) := N(\delta) - 40.
~~~

Three exact properties hold unconditionally for every rational cut $t = a / q \in I \setminus \{T\}$ (`[CHECK 05]`):
1. **Strict clearance through $j = N(\delta)$:** For every $0 \le j \le N(\delta)$, the strict tail bound gives $|L - L_0| + (j + 3)\delta < (n_0 + 404 + j)\delta \le \lfloor \rho / \delta \rfloor \delta \le \rho$ (strict even at the floor endpoint $j = N(\delta)$, with additional margin because the measured four-boundary minimum is $\frac{181}{5} / 66064384 > 36 / 66064384 = \rho$). Forward agreement through $j = N(\delta)$ justifies replacing the fixed $N$ by $N(\delta)$ in $|z - w| \le 2^{-N(\delta)}$ and the rational hull denominator bound $> 2^{N(\delta) - R}$.
2. **Uniform lower bound $N(\delta) \ge N = 2^{26} = 67\,108\,864$:** For $n_0 \le 40$, $\delta \le E = 549 / 71494644084506624$ gives $\lfloor \rho / \delta \rfloor \ge \lfloor \rho / E \rfloor = 70\,963\,703$, so $N(\delta) \ge 70\,963\,703 - 40 - 404 = 70\,963\,259 > N$. For $n_0 \ge 41$, $100\delta \le 2^{-n_0}$ gives $\rho / \delta \ge 100\rho\, 2^{n_0}$, which already yields $\lfloor 100\rho\, 2^{41} \rfloor - 41 - 404 = 119\,829\,382 > N$ and increases at every step $n_0 \mapsto n_0 + 1$.
3. **Strict upper bound $N(\delta) < Q$:** Because $t = a / q$ and $T = 167809 / 520192$ are distinct reduced fractions, $\delta \ge 1 / (520192\, q)$. Since $66064384 = 127 \cdot 520192$,
   ~~~math
   N(\delta) < \frac{\rho}{\delta} \le \frac{36}{127 \cdot 520192} \cdot 520192\, q = \frac{36}{127} q < q \le Q.
   ~~~

---

## 2. Attractor bijectivity, pure periodicity, and two-sided rigidity

Recall from [GF-650](../../phase91/Binary/README.md) that for $t \in I$ the optimal action thresholds are

~~~math
\alpha(t) = \frac{3 - 7t}{5}, \qquad
\beta(t) = \frac{4108699 + 83543707 t}{28760941},
~~~

with invariant interval $U_t = [\alpha(t) + h - 4,\, \alpha(t) + h]$ (length $4$) and branch-state map $T_t(x) = x + h - k(x)$, where $k(x) = 0, 4, 2$ on $[\alpha+h-4, \alpha)$, $(\alpha, \beta)$, $(\beta, \alpha+h]$ respectively. At the thresholds $\alpha(t), \beta(t)$, the merge pairs `(0,2,4,0,0)` vs. `(4,0,0,0,2)` (length $\ell_\alpha = 5$) and `(4,0,0)^9` vs. `2(4,0,0)^8 02` (length $\ell_\beta = 27$) have identical rewards and terminal states, with all intermediate steps strictly inside the coarse brackets away from $\alpha, \beta$.

Notice an exact structural identity (`[CHECK 05]`): converting the action words to emitted binary words (`0` for action $0$, `1` for actions $4, 2$), the integer bit-word differences equal the exact threshold denominators:

~~~math
D_\alpha = (10001)_2 - (01100)_2 = 17 - 12 = 5 = m_\alpha,
~~~
~~~math
D_\beta = (1(100)^8 01)_2 - ((100)^9)_2 = 105456785 - 76695844 = 28760941 = m_\beta.
~~~

**Theorem 1 (Attractor bijectivity and pure periodicity).** *Let $t = a / (2^p d) \in I$ be a rational minimizing cut, with $Q = \mathrm{ord}(h \bmod 2) \in \{q, 2q\}$. For every tilt $L \in [L_{\min}, L_{\max}]$ whose **first $Q$ steps** $\Lambda_0(L), \dots, \Lambda_{Q - 1}(L)$ avoid $\{\alpha(t), \beta(t)\}$ (i.e., $L \notin \Xi$; in particular, every active tilt $L_r$ by GF-650's local no-tie theorem), we have $\Lambda_Q(L) = L$, so the trajectory repeats periodically and avoids $\{\alpha(t), \beta(t)\}$ for all $i \ge 0$. Consequently:*
1. *Every active endpoint $z \in Z(t)$ is **purely periodic in base 2** (binary preperiod $0$) with exact minimal period $Q$ and **odd** reduced denominator dividing $2^Q - 1$.*
2. *Every intermediate non-kink $G_t$-slope $z^*(L)$ ($L \in [L_{\min}, L_{\max}] \setminus \Xi$) is purely periodic in base 2 with exact minimal period $Q$ and odd reduced denominator dividing $2^Q - 1$.*

**Theorem 2 (Two-sided common-word rigidity).** *Under the hypotheses of Theorem 1, with $N_{\mathrm{back}}(\delta) = N(\delta) - 40 \ge N_{\mathrm{back}} = N - 40 = 67\,108\,824$, for every $L \in [L_{\min}, L_{\max}] \setminus \Xi$:*
1. *For every $1 \le k \le N_{\mathrm{back}}(\delta)$, the state $\Lambda_{Q - k}(L)$ equals the reference-cycle shadow $x_{-k}^{(T)}(L_0) + (L - L_0) - k(t - T)$ and emits the exact same action and binary digit as step $R - 1 - ((k - 1) \bmod R)$ of the $R$-cycle of $w$.*
2. *In the 2-adic integers $\mathbb{Z}_2$, every such slope $z^*(L)$ satisfies*
   ~~~math
   z^*(L) \equiv w \pmod{2^{N_{\mathrm{back}}(\delta)}},
   ~~~
   *and across every $G_t$-kink $\xi_j \in (L_{\min}, L_{\max})$ the slope jump satisfies*
   ~~~math
   z^{(j + 1)} - z^{(j)} \equiv 0 \pmod{2^{N_{\mathrm{back}}(\delta)}}.
   ~~~
3. *Explicitly, the last $64$ bits of the $R$-cycle of $w$ are `0010001` followed by `(100)^{19}` (`[CHECK 05]`), so in $\mathbb{Z}_2$ every active endpoint $z \in Z(t)$ satisfies $7 z \equiv 4 \pmod{2^{57}}$ (in particular $v_2(z) = 2$ exactly) and $7 z \not\equiv 4 \pmod{2^{58}}$.*

*Proof of Theorems 1 and 2.* First, `[CHECK 05]` certifies over the full $R = 1\,040\,384$ cycle of $L_0$ at $T$ that every state $x_i^{(T)}(L_0)$ has distance at least $\rho = 36 / 66064384$ from **all four** boundaries $\alpha(T), \beta(T), \alpha(T) + h_T - 4, \alpha(T) + h_T$ (the actual minima are $\frac{181}{5}, > 1.89 \times 10^7, \frac{454}{5}, \frac{181}{5}$ in units of $1/66064384$). All four boundaries have $t$-slope magnitude strictly below $3$ ($|{-7/5}|, 83543707/28760941, |{-2/5}| < 3$).

Second, fix any $L \in [L_{\min}, L_{\max}]$ whose first $Q$ steps $\Lambda_0(L), \dots, \Lambda_{Q - 1}(L)$ avoid $\{\alpha(t), \beta(t)\}$. For any $0 \le k \le N_{\mathrm{back}}(\delta)$ and $0 \le j \le k + 40$, define the backward reference shadow

~~~math
x_{-j} := x_{-j}^{(T)}(L_0) + (L - L_0) - j(t - T),
~~~

where $x_{-j}^{(T)}(L_0) = \Lambda_{(-j) \bmod R}^{(T)}(L_0)$ walks backwards around the $R$-cycle of $L_0$. By the strict variable budget of §1.3, for every $0 \le j \le N(\delta) = N_{\mathrm{back}}(\delta) + 40$,

~~~math
|x_{-j} - x_{-j}^{(T)}(L_0)| + 3|t - T| < (n_0 + 401)\delta + (j + 3)\delta = (n_0 + 404 + j)\delta \le \rho
~~~

(and the fixed-$N$ comparison $2^{-36} + (j + 3) E < \rho$ likewise holds through $j = N$). Hence every $x_{-j}$ ($0 \le j \le N(\delta)$) lies strictly inside $U_t$ in the exact same branch interval as $x_{-j}^{(T)}(L_0)$ does in $U_T$, strictly away from $\alpha(t)$ and $\beta(t)$. Starting at $z_0 := x_{-(k + 40)} \in U_t$, the forward trajectory $T_t^m(z_0) = x_{-(k + 40 - m)}$ ($0 \le m \le 40$) never hits a threshold and terminates at $T_t^{40}(z_0) = x_{-k}$.

Third, because the first $Q$ steps of $L$ avoid $\{\alpha(t), \beta(t)\}$, the finite orbit $\Lambda_0(L), \dots, \Lambda_Q(L)$ is uniquely defined in $U_t$ with $\Lambda_Q(L) \equiv L + Q h \equiv L \pmod 2$, and §1.3 proves $Q > N(\delta) = N_{\mathrm{back}}(\delta) + 40 > 40$. Take $k = 0$ first: both $z_0 = x_{-40} \in U_t$ and $w_0 := \Lambda_{Q - 40}(L) \in U_t$ have equal phase modulo $2$ ($w_0 \equiv L + (Q - 40) h \equiv L - 40 h \equiv z_0 \pmod 2$). Under $T_t$, the phase modulo $2$ rotates by $+h$ at every step regardless of branch choices; by GF-650's 40-step synchronization check (`[CHECK 05]` verifies that $-0.55 - 2 < \alpha+h-4 < -0.90 < -0.55 < \alpha$ and $\beta < 1.10 < 1.45 < \alpha+h < 1.10 + 2$ across all of $I$, excluding any third lift of $(-0.90, -0.55) \pmod 2$ throughout the arc, with circular gap $+ 80 E < 7/20$), at some step $s \in \{0, \dots, 39\}$ the common phase enters $(-0.90, -0.55) \pmod 2$ and both trajectories merge to the exact same point $T_t^{s + 1}(w_0) = T_t^{s + 1}(z_0) = x_{-(39 - s)}$. Because the remaining steps $x_{-(39 - s)} \to \dots \to x_0 = L$ never hit a threshold, there is zero ambiguity after step $s + 1$, forcing $\Lambda_Q(L) = T_t^{40}(w_0) = T_t^{40}(z_0) = L$. (As an independent corroboration, `[CHECK 05]` also verifies that all $21$ backward steps from $L_0 - 2$ have unique preimages in $U_t$ with branch margins $> 1/1000$ and that $x_{21} = L_0 + 5 - 21 t$ falls strictly inside the empty image gap $(\beta + h - 4,\, \alpha + 2h - 4)$ with all three step-22 preimages excluded by margin $> 4/1000 \gg 2^{-36} + 25 E$, so $L - 2$ has no $22$-step preimage in $U_t$ throughout $I$.)

Since $\Lambda_Q(L) = L$, the trajectory repeats with period dividing $Q$ and avoids thresholds for all $i \ge 0$, so $z^*(L)$ is purely periodic of period dividing $Q$. Moreover, for every $L \in [L_{\min}, L_{\max}] \setminus \Xi$, $z^*(L)$ maximizes $C(t, z) + L z$; in GF-650 A1's endpoint-variation expansion, the finite linear tilt $L z$ contributes only $O(|\epsilon|)$ and cannot cancel a nonzero logarithmic mean $n m_\pm$, so the same zero-mean slope condition gives $s h \in 2\mathbb{Z}$ for the minimal period $s$ of $z^*(L)$, forcing $Q \mid s \mid Q$ and hence $s = Q$. Now repeat the exact same 40-step synchronization comparison for any $1 \le k \le N_{\mathrm{back}}(\delta)$ using $z_0 = x_{-(k + 40)}$ and $w_0 = \Lambda_{Q - k - 40}(L) \in U_t$ (valid since $\Lambda_Q(L) = L$ and $Q > N(\delta) = N_{\mathrm{back}}(\delta) + 40 \ge k + 40$): this forces $\Lambda_{Q - k}(L) = x_{-k}$. Writing $z^*(L) = N_L / (2^Q - 1)$ and $w = W_R / (2^R - 1)$, we have $N_L = \sum_{k = 1}^{Q} b_{Q - k}(L) 2^{k - 1}$ and $W_R = \sum_{k = 1}^{R} b_{R - k}(w) 2^{k - 1}$. In $\mathbb{Z}_2$, right-edge concatenation gives $w = -W_R(1 + 2^R + 2^{2R} + \cdots)$ and (since $Q > N_{\mathrm{back}}(\delta)$)

~~~math
z^*(L) = \frac{N_L}{2^Q - 1} \equiv -N_L \equiv -\sum_{k = 1}^{N_{\mathrm{back}}(\delta)} b_{R - 1 - ((k - 1) \bmod R)}(w) 2^{k - 1} \equiv w \pmod{2^{N_{\mathrm{back}}(\delta)}},
~~~

requiring no $R \mid Q$ hypothesis. Subtracting across any kink $\xi_j$ gives $z^{(j + 1)} - z^{(j)} \equiv 0 \pmod{2^{N_{\mathrm{back}}(\delta)}}$. $\square$

---

## 3. Exact 2-adic cross-piece tie identity and eliminated classes 1–3

Let $z_r < z_s$ be two tied active endpoints at a rational minimizing cut $t = a / (2^p d) \in I$.

**Lemma 3.1 (Exact piecewise-affine integration of $G_t$).** *On $[L_r, L_s]$, $G_t$ is continuous, convex, and piecewise affine with a finite kink set $\Xi \cap (L_r, L_s) = \{\xi_1 < \dots < \xi_M\}$ avoiding $L_r, L_s$. Putting $\xi_0 = L_r$, $\xi_{M + 1} = L_s$, and writing $z^{(j)}$ for the constant maximizing slope on $(\xi_{j - 1}, \xi_j)$ ($z^{(1)} = z_r$, $z^{(M + 1)} = z_s$), we have the exact rational identity*

~~~math
-\Delta\beta = G_t(L_s) - G_t(L_r) = \Delta L \cdot z_r + \sum_{j = 1}^{M} (L_s - \xi_j)\bigl(z^{(j + 1)} - z^{(j)}\bigr).
~~~

*Moreover, every kink $\xi_j$ satisfies $2^p \xi_j \in \mathbb{Z}_2$ (i.e., $v_2(\xi_j) \ge -p$), and $2^p L_s \in \mathbb{Z}_2$.*

*Proof.* Define $\Xi$ to be the set of tilts $L \in [L_r, L_s]$ for which some $0 \le i < Q$ and optimal prefix $(k_0, \dots, k_{i-1})$ satisfy $\Lambda_i(L) \in \{\alpha(t), \beta(t)\}$. Because $\sum_{j < i} k_j \in 2\mathbb{Z} \cap [0, 4i]$, $\Xi$ is finite, and $L_r, L_s \notin \Xi$ by GF-650's local no-tie theorem. On each open interval $(\xi_{j - 1}, \xi_j)$, no threshold is hit for $0 \le i < Q$, so the optimal action sequence $(k_0, \dots, k_{Q - 1})$ is constant on $(\xi_{j - 1}, \xi_j)$ (while the branch states $\Lambda_i(L)$ translate linearly with $L$); by Theorem 1, $\Lambda_Q(L) = L$, so the entire periodic action sequence, emitted bit sequence, and maximizing slope $z^{(j)}$ are constant on $(\xi_{j - 1}, \xi_j)$. Integrating $G_t'(L) = z^{(j)}$ across $[L_r, L_s]$ and summing by parts gives the exact identity. For 2-adic integrality: each kink satisfies $\xi_j = \theta(t) - m_j h + K_j$ with $m_\theta \in \{5, 28760941\}$ odd and $2^p t = a / d \in \mathbb{Z}_2$, so $2^p \xi_j \in \mathbb{Z}_2$; in $L_s$, preperiodic terms $2^{-i}(u_i - \mathbf{1})$ satisfy $2^p \cdot 2^{-i} u_i = c_i / d \in \mathbb{Z}_2$ and $2^{p - i} \in 2\mathbb{Z}$, while cyclic terms have factors $2^{P - \ell}/(2^p B)$ with $P - \ell \ge 1$ and $B$ odd, so $2^p L_s \in \mathbb{Z}_2$. $\square$

**Theorem 3 (Unconditional 2-adic cross-piece tie identity).** *For any two tied active endpoints $z_r < z_s$ at any rational minimizing cut $t = a / (2^p d) \in I$, the congruence holds in $\mathbb{Z}_2$:*

~~~math
2^p \bigl(-\Delta\beta - w \cdot \Delta L\bigr)
= 2^p \Delta L \cdot (b_{r, s} - w)
\equiv 0 \pmod{2^{N_{\mathrm{back}}(\delta)}}.
~~~

*Equivalently, clearing the odd denominator $d B$ in $\mathbb{Z}_2$,*

~~~math
B \sum_{i \in S_{\mathrm{pre}}} \bigl(c_i - 2^{p - i} d w\bigr)
+ \sum_{\ell \in S_{\mathrm{cyc}}} 2^{P - \ell} \bigl(c_{p + \ell} - d w\bigr)
\equiv 0 \pmod{2^{N_{\mathrm{back}}(\delta)}}.
~~~

*Proof.* Multiply Lemma 3.1 by $2^p$. By Lemma 3.1, $2^p \Delta L \in 2\mathbb{Z}_2 \subset \mathbb{Z}_2$ and every $2^p (L_s - \xi_j) \in \mathbb{Z}_2$. By Theorem 2, $z_r \equiv w \pmod{2^{N_{\mathrm{back}}(\delta)}}$ and every $z^{(j + 1)} - z^{(j)} \equiv 0 \pmod{2^{N_{\mathrm{back}}(\delta)}}$ in $\mathbb{Z}_2$. Reducing modulo $2^{N_{\mathrm{back}}(\delta)}$ kills the entire kink sum and leaves $2^p (-\Delta\beta) \equiv (2^p \Delta L) w \pmod{2^{N_{\mathrm{back}}(\delta)}}$. Substituting $\Delta L = \sum_{i \in S_{\mathrm{pre}}} 2^{-i} + \frac{1}{2^p B}\sum_{\ell \in S_{\mathrm{cyc}}} 2^{P - \ell}$ and $-\Delta\beta = \frac{1}{2^p d}\sum_{i \in S_{\mathrm{pre}}} c_i + \frac{1}{2^p d B}\sum_{\ell \in S_{\mathrm{cyc}}} 2^{P - \ell} c_{p + \ell}$ and multiplying by the odd integer $d B$ gives the expanded congruence. $\square$

### Eliminated classes and elevated bounds from Theorem 3

- **Class 1 (Odd preperiodic count — ALL adjacent preperiodic ties eliminated).** Reducing Theorem 3 modulo $2$: $B$ is odd, every $c_i$ ($i \in S_{\mathrm{pre}}$) is odd (Proposition 1.1), every $p - i \ge 1$, every $P - \ell \ge 1$, and $w \in 4\mathbb{Z}_2$. Hence
  ~~~math
  |S_{\mathrm{pre}}| = \#\{0 \le i < p : z_r < u_i < z_s\} \equiv 0 \pmod 2.
  ~~~
  In particular, **no two tied active endpoints at a rational minimizing cut can lie in adjacent sweep pieces separated by a preperiodic breakpoint** ($|S_{\mathrm{pre}}| = 1, S_{\mathrm{cyc}} = \emptyset$).

- **Class 2 (Purely preperiodic separation: $S_{\mathrm{cyc}} = \emptyset, S_{\mathrm{pre}} \ne \emptyset$).** Here $B$ cancels from Theorem 3, leaving $\sum_{i \in S_{\mathrm{pre}}} (c_i - 2^{p - i} d w) \equiv 0 \pmod{2^{N_{\mathrm{back}}(\delta)}}$.
  1. Put $i_{\max} = \max S_{\mathrm{pre}} < p$ and $k_{\min} = p - i_{\max} \ge 1$. For every $i \in S_{\mathrm{pre}}$, $c_i = a - \lfloor a / (2^{p - i} d)\rfloor 2^{p - i} d \equiv a \pmod{2^{k_{\min}}}$ while $2^{p - i} d w \equiv 0 \pmod{2^{k_{\min}}}$. Since $a$ is odd,
     ~~~math
     2^{\min(k_{\min},\, N_{\mathrm{back}}(\delta))} \;\Big|\; |S_{\mathrm{pre}}|.
     ~~~
  2. By GF-650 ("Which side of the reference?"), every $u_i \in (z_r, z_s)$ lies strictly on the same side of $w$ (matching $\mathrm{sgn}(t - T)$), so $\Omega = \sum_{i \in S_{\mathrm{pre}}} 2^{-i}(u_i - w) \ne 0$, and $I_\Omega^{\mathrm{pre}} = 2^p d (2^R - 1)|\Omega|$ is a positive integer divisible by $2^{N_{\mathrm{back}}(\delta)}$. Meanwhile, $|u_i - w| \le 2^{-N(\delta)}$ and $\sum_{i \in S_{\mathrm{pre}}} 2^{p - i} < 2^{p - i_{\min} + 1}$ ($i_{\min} = \min S_{\mathrm{pre}} \ge n_0 + 1 \ge 40$). Comparing 2-adic and Archimedean bounds gives $2^{N_{\mathrm{back}}(\delta)} \le I_\Omega^{\mathrm{pre}} < 2^R \cdot 2^{p - i_{\min} + 1} d \cdot 2^{-N(\delta)}$, hence
     ~~~math
     2^{p - i_{\min}} d > 2^{N(\delta) + N_{\mathrm{back}}(\delta) - R - 1} \ge 2^{2N - R - 41} = 2^{133\,177\,303},
     \qquad
     q = 2^p d > 2^{133\,177\,343},
     ~~~
     **doubling the GF-650 exponent** (and $q > 2^{2N(\delta) - R - 41} / (100\delta)$ as a function of $\delta$).

- **Class 3 (Purely cyclic separation $S_{\mathrm{pre}} = \emptyset, S_{\mathrm{cyc}} \ne \emptyset$, and backward $w$-digit lock on late adjacent cyclic ties).** Again $B$ cancels from Theorem 3, leaving $\sum_{\ell \in S_{\mathrm{cyc}}} 2^{P - \ell}(c_{p + \ell} - d w) \equiv 0 \pmod{2^{N_{\mathrm{back}}(\delta)}}$.
  1. Putting $\ell_{\min} = \min S_{\mathrm{cyc}}$, the exact same Archimedean vs. 2-adic comparison gives the product bound
     ~~~math
     d \cdot 2^{P - \ell_{\min}} > 2^{N(\delta) + N_{\mathrm{back}}(\delta) - R - 1} \ge 2^{133\,177\,303}
     ~~~
     (controlling the product $d \cdot 2^{P - \ell_{\min}}$, with no uniform doubled exponent for $d$ alone).
  2. For an **adjacent cyclic tie** ($S_{\mathrm{cyc}} = \{\ell\}, S_{\mathrm{pre}} = \emptyset$) with $k = P - \ell < N_{\mathrm{back}}(\delta)$, set $M = N_{\mathrm{back}}(\delta) - k \ge 1$. Dividing out $2^k$ leaves $c_{p + \ell} \equiv d w \pmod{2^M}$ in $\mathbb{Z}_2$. Iterating the cyclic doubling recurrence $c_{p + \ell} = 2 c_{p + \ell - 1} - b_{p + \ell - 1} d$ backwards $M$ steps (indices modulo $P$) yields
     ~~~math
     c_{p + \ell} \equiv -d \sum_{j = 1}^{M} b_{p + (\ell - j \bmod P)} 2^{j - 1} \pmod{2^M},
     ~~~
     while $w \equiv -\sum_{j = 1}^{M} w_{R - 1 - ((j - 1) \bmod R)} 2^{j - 1} \pmod{2^M}$. Canceling the odd modulus $d$ forces **exact bit-for-bit equality** of the $M$ cyclic binary digits of $t$ immediately preceding position $p + \ell$ with the last $M$ binary digits of the $R$-periodic cycle of $w$:
     ~~~math
     b_{p + (\ell - j \bmod P)} = w_{R - 1 - ((j - 1) \bmod R)} \qquad (1 \le j \le M).
     ~~~
     In particular, for $P - \ell \le N_{\mathrm{back}}(\delta) - 3$ the three preceding cyclic bits must be `100` (forcing $v_2(c_{p + \ell}) = 2$ and eliminating all odd numerators and all $v_2 \ne 2$); for $P - \ell \le N_{\mathrm{back}}(\delta) - 58$ the preceding 58 cyclic bits must be `1(100)^{19}` (`[CHECK 05]`, `[CHECK 06]`).

---

## 4. Exact modulo-$d$ cyclic-count congruence and eliminated class 4

**Theorem 4 (Modulo-$d$ cyclic-count congruence).** *For any two tied active endpoints $z_r < z_s$ at any rational minimizing cut $t = a / (2^p d) \in I$,*

~~~math
|S_{\mathrm{cyc}}| \cdot (2^Q - 1)
\equiv P \sum_{(m, \theta) \in \mathcal{M}(r, s)} 2^{Q - m - \ell_\theta} m_\theta \pmod d,
~~~

*where $\mathcal{M}(r, s)$ is the finite multiset of threshold merge events $(m, \theta)$ with $\theta \in \{\alpha, \beta\}$ and $N(\delta) \le m \le Q - N_{\mathrm{back}}(\delta) - \ell_\theta$ across all $G_t$-kinks $\xi_j \in (L_r, L_s)$. Consequently, for every prime $r \mid \gcd(d, P)$ satisfying $\mathrm{ord}_r(2) \nmid Q$,*

~~~math
r^{\min(v_r(d),\, v_r(P))} \;\Big|\; |S_{\mathrm{cyc}}|.
~~~

*Proof.* Multiply Lemma 3.1 by the integer $B q (2^Q - 1)$ and reduce every integer term modulo $d$.
1. **LHS:** $B q (-\Delta\beta) = B \sum_{i \in S_{\mathrm{pre}}} c_i + \sum_{\ell \in S_{\mathrm{cyc}}} 2^{P - \ell} c_{p + \ell}$. Since $d \mid B$ and $2^{P - \ell} c_{p + \ell} \equiv 2^{P - \ell} \cdot 2^\ell a = 2^P a \equiv a \pmod d$, the LHS is congruent to $(2^Q - 1) |S_{\mathrm{cyc}}| a \pmod d$.
2. **First RHS term:** $(B q \Delta L) N_r \equiv 0 \pmod d$, because $B q \Delta L = d B \sum_{i \in S_{\mathrm{pre}}} 2^{p - i} + d \sum_{\ell \in S_{\mathrm{cyc}}} 2^{P - \ell}$ is divisible by $d$.
3. **Kink terms:** At each kink $\xi_j \in (L_r, L_s)$, use the two one-sided itineraries: $\Lambda_i(\xi_j) \pmod 2$ rotates by $h$ with exact period $Q$, so during one period $[0, Q)$ it can hit $\alpha(t)$ at most once and $\beta(t)$ at most once. Strict shadow clearance passes to the one-sided limits on both $[0, N(\delta))$ and $[Q - N_{\mathrm{back}}(\delta), Q)$, while both the initial action and the terminal action of each merge pair differ (`0` vs `4` and `0` vs `2` for $\alpha$; `4` vs `2` and `0` vs `2` for $\beta$) and all intermediate merge steps lie inside the coarse brackets away from $\alpha, \beta$. Hence no merge block can overlap $[0, N(\delta))$, overlap $[Q - N_{\mathrm{back}}(\delta), Q)$, straddle the seam $0 \equiv Q \pmod Q$, or overlap another merge block; every event satisfies $N(\delta) \le m \le Q - N_{\mathrm{back}}(\delta) - \ell_\theta$ (in particular $Q - m - \ell_\theta \ge N_{\mathrm{back}}(\delta) > 0$). Thus $(2^Q - 1)(z^{(j + 1)} - z^{(j)}) = \sum_{(m, \theta) \in \mathcal{M}_j} D_\theta 2^{Q - m - \ell_\theta} = \sum_{(m, \theta) \in \mathcal{M}_j} m_\theta 2^{Q - m - \ell_\theta}$ using $D_\theta = m_\theta$. For each $(m, \theta) \in \mathcal{M}_j$, $m_\theta \xi_j = u_\theta + v_\theta t - m_\theta (m h - K_{j, m})$ with $K_{j, m} \in 2\mathbb{Z}$, so
   ~~~math
   B q m_\theta (L_s - \xi_j)
   = m_\theta (B q L_s) - B q u_\theta - B v_\theta a + B m_\theta m (q + a) - B q m_\theta K_{j, m}
   \equiv m_\theta P a \pmod d,
   ~~~
   since $d \mid B$ kills the last four terms and $B q L_s \equiv 2^P P a \equiv P a \pmod d$ (GF-650; directly re-checked on finite samples in `[CHECK 02]`).

Summing over $j = 1, \dots, M$ and canceling $a$ ($\gcd(a, d) = 1$) yields the congruence. If a prime $r \mid \gcd(d, P)$ has $\mathrm{ord}_r(2) \nmid Q$, then $r \nmid (2^Q - 1)$ while $r^{\min(v_r(d),\, v_r(P))}$ divides both $d$ and the RHS, forcing $r^{\min(v_r(d),\, v_r(P))} \mid |S_{\mathrm{cyc}}|$. $\square$

- **Class 4 eliminated (Order-qualified prime-power / shared-factor cyclic ties at rational minimizing cuts):** The proof applies strictly to **rational minimizing cuts** $t = a / (2^p d) \in I$ (not arbitrary rational cuts in $I$). Whenever $\gcd(d, P)$ has a prime factor $r$ satisfying the explicit order condition **$\mathrm{ord}_r(2) \nmid Q$**, Theorem 4 forces the **prime-power** divisibility $r^{\min(v_r(d),\, v_r(P))} \mid |S_{\mathrm{cyc}}|$, and in particular **eliminates every adjacent cyclic tie ($|S_{\mathrm{cyc}}| = 1$)**. For a non-Wieferich prime power $d = r^e$ ($e \ge 2$), $P = \mathrm{ord}_r(2) \cdot r^{e - 1}$ and $\gcd(d, P) = r^{e - 1}$; the order condition $\mathrm{ord}_r(2) \nmid Q$ holds unconditionally in two sharp subcases:
  1. **$\mathrm{ord}_r(2)$ has an odd prime factor** (equivalently, $\mathrm{ord}_r(2)$ is not a power of $2$, i.e., $r$ does not divide any Fermat number $2^{2^m} + 1$): since $\mathrm{ord}_r(2) \mid (r - 1)$ is coprime to $r$ and has an odd prime factor, $\mathrm{ord}_r(2) \nmid 2^{p + 1} r^e$, so $r^{e - 1} \mid |S_{\mathrm{cyc}}|$ for **every** $p \ge 0$ and both parities of $a$.
  2. **Purely periodic $p = 0$, odd-$a$ rational minimizing cuts:** here $Q = r^e$ is odd and coprime to $r - 1$, while $\mathrm{ord}_r(2) > 1$ divides $r - 1$, so $\mathrm{ord}_r(2) \nmid Q$ and $r^{e - 1} \mid |S_{\mathrm{cyc}}|$ for **every** non-Wieferich prime power $d = r^e$ ($e \ge 2$).
- **Exact non-Fermat, non-Wieferich control ($r = 641$, `[CHECK 06]`, `[CHECK 07]`):** Replacing "$\mathrm{ord}_r(2)$ has an odd prime factor" by "non-Fermat" is **false**, because a non-Fermat prime can divide a Fermat number. Take $r = 641$ (prime by trial division through $25$): $2^{32} \equiv -1 \pmod{641}$ gives $\mathrm{ord}_{641}(2) = 64 = 2^6$ (a power of $2$), while $2^{640} \bmod 641^2 = 257683 \ne 1$ confirms $641$ is non-Wieferich, so $P = 64 \cdot 641^{e - 1}$ for $d = 641^e$. With $p = 5$ and $a$ odd, $Q = 64 d$ satisfies $\mathrm{ord}_{641}(2) = 64 \mid Q$ (in fact $P \mid Q$), so the only shared prime $641$ fails the order test for arbitrarily large $e$ (concretely, $t = 1117099111433081 / (2^5 \cdot 641^5) = 1117099111433081 / 3462901399654432 \in I$ is reduced with $e = 5$, refuting the naive non-Fermat premise without asserting any tie there). By contrast, at $p \le 4$ (e.g. $p = 4$ with $Q = 32 d$) or $p = 0$ with $a$ odd ($Q = d$), $64 \nmid Q$ holds and forces $641^{e - 1} \mid |S_{\mathrm{cyc}}|$.

---

## 5. Local-minimum cusp barrier, method comparison, and residual classification

### 5.1 Theorem 5 (Strict local-minimum cusp barrier)

**Theorem 5.** *Let $t^* = a / (2^p d) \in (0, 1)$ be any non-dyadic rational cut whose active set $Z(t^*)$ avoids $\{u_k\} \cup \{j / P\} \cup \{0, 1\}$ and contains endpoints $z_-, z_+$ with opposite nonzero periodic drifts $d(z_-) < 0 < d(z_+)$. Then $t^*$ is a strict local V-minimum of $\Psi$, with*

~~~math
\liminf_{\delta \to 0^+} \frac{\Psi(t^* + \delta) - \Psi(t^*)}{\delta \log_2(1 / \delta)} \ge \frac{d(z_+)}{1 + t^*} > 0,
\qquad
\liminf_{\delta \to 0^-} \frac{\Psi(t^* + \delta) - \Psi(t^*)}{|\delta| \log_2(1 / |\delta|)} \ge \frac{-d(z_-)}{1 + t^*} > 0.
~~~

*Proof.* By GF-650 A1's fixed-$V$ increment expansion, $(1 + t^* + \delta)(H(t^* + \delta, z) - H(t^*, z)) = \delta (n d(z) + O(1))$ with $n = \lfloor \log_2(\eta / |\delta|) \rfloor$ uniformly near $z_\pm$. Because $\Psi(t^* + \delta) \ge \max(H(t^* + \delta, z_+), H(t^* + \delta, z_-))$ and $H(t^*, z_+) = H(t^*, z_-) = \Psi(t^*)$, evaluating at $z_+$ for $\delta > 0$ and at $z_-$ for $\delta < 0$ gives both lower limits immediately. $\square$

*Scope of Theorem 5.* This cusp rules out sufficiently small local perturbation / descent of $\Psi$ at the specified opposite-drift rational cut $t^*$. It does **not** rule out every global or return-map argument, nor does it prove that any rational minimizing tie exists.

### 5.2 Verdict across all five candidate methods

| Method tested | Outcome | Mechanism / reason |
| --- | --- | --- |
| Secant-slope bracketing of $G_t$ | **Insufficient alone** | Both $b_{r, s}$ and the average subgradient $\frac{G_t(L_s)-G_t(L_r)}{L_s-L_r}$ lie strictly in $(z_r, z_s)$; monotonicity of $\partial G_t$ alone does not forbid equality (a genuine adjacent tie occurs at $t = 1/3$ with $z_0 = 2/7 < 1/3 < 4/7 = z_1$, where $G_{1/3}$ strictly exceeds the two-line intersection: $G_{1/3}(0) \ge C(1/3, 2/5) = 176/225 > 16/21$). |
| Subgradient range integration | **Feeds Theorems 3–4** | Exact piecewise-affine sum-by-parts (Lemma 3.1) converts the integral into a finite rational sum with explicit kink denominators. |
| First-split & two-sided branch comparison | **Proves Theorems 1–2** | 40-step backward synchronization locks every slope to $w$ on $N_{\mathrm{back}}(\delta) \ge 67\,108\,824$ trailing bits and forces pure periodicity of exact minimal period $Q$. |
| Periodic-denominator 2-adic & mod-$d$ arithmetic | **Proves Theorems 3–4** | Eliminates Classes 1–4 (all odd preperiodic counts, all adjacent preperiodic ties, late-cyclic adjacent ties failing the backward $w$-lock, order-qualified shared-prime/prime-power adjacent cyclic ties at rational minimizing cuts), doubles the denominator exponent for purely preperiodic separation ($q > 2^{133\,177\,343}$), and forces the product bound $d \cdot 2^{P - \ell_{\min}} > 2^{133\,177\,303}$ for purely cyclic separation (with no uniform doubled exponent for $d$ alone). |
| Local perturbation / second-variation descent | **Locally blocked (Theorem 5)** | Any opposite-drift rational cut is a strict local V-minimum of $\Psi$ with $\Omega(|\delta|\log_2(1/|\delta|))$ rise on both sides; sufficiently small local perturbations cannot lower $\Psi$ at $t^*$ (does not rule out every global or return-map argument, nor prove a tie exists). |

### 5.3 Complete classification of unexcluded residual configurations and missing global comparison

Every pair of tied active endpoints $z_r < z_s$ at a hypothetical rational minimizing cut $t = a / (2^p d) \in I$ (with opposite nonzero drifts across $Z(t)$) must satisfy GF-650's hull bounds ($d > 2^{66\,068\,480}$, $P > 66\,068\,480$, $i_k \ge n_0 + 1 \ge 40$ for all $b_k \in J$), Theorems 1–2, Theorem 3's 2-adic congruence modulo $2^{N_{\mathrm{back}}(\delta)}$ (forcing $|S_{\mathrm{pre}}|$ even), and Theorem 4's full merge congruence modulo $d$ (in particular the **prime-power** divisibility $r^{\min(v_r(d),\, v_r(P))} \mid |S_{\mathrm{cyc}}|$, not merely radical divisibility, for every shared prime $r \mid \gcd(d, P)$ with $\mathrm{ord}_r(2) \nmid Q$). Partitioning all possible pairs $(S_{\mathrm{pre}}, S_{\mathrm{cyc}}) \ne (\emptyset, \emptyset)$ with $|S_{\mathrm{pre}}|$ even leaves **five** unexcluded residual cross-piece tie families:

- **(R1) Purely preperiodic sets ($S_{\mathrm{cyc}} = \emptyset$, $|S_{\mathrm{pre}}| \ge 2$ even):** Surviving when $2^{\min(p - i_{\max},\, N_{\mathrm{back}}(\delta))} \mid |S_{\mathrm{pre}}|$, $2^{p - i_{\min}} d > 2^{N(\delta) + N_{\mathrm{back}}(\delta) - R - 1} \ge 2^{133\,177\,303}$ (hence $q > 2^{133\,177\,343}$), the full Theorem 3 sum vanishes modulo $2^{N_{\mathrm{back}}(\delta)}$, the full Theorem 4 kink sum vanishes modulo $d$, and (if $S_{\mathrm{cyc}} = \emptyset$ across the entire hull $\mathrm{conv}(Z(t))$) a mesh point $a_0 / P \in (z_{\min}, z_{\max})$ forces $P > 2^{N(\delta) - R} \ge 2^{66\,068\,480}$.
- **(R2) Early-index cyclic singletons ($S_{\mathrm{pre}} = \emptyset$, $S_{\mathrm{cyc}} = \{\ell\}$ with $P - \ell \ge N_{\mathrm{back}}(\delta)$):** One prominent unresolved scenario (not the only one). Here $2^{P - \ell} \equiv 0 \pmod{2^{N_{\mathrm{back}}(\delta)}}$ makes the lone cyclic summand vanish automatically in Theorem 3 (and $d \cdot 2^{P - \ell} > 2^{133\,177\,303}$ holds automatically once $P - \ell \ge N_{\mathrm{back}}(\delta)$). No shared prime $r \mid \gcd(d, P)$ may satisfy $\mathrm{ord}_r(2) \nmid Q$; coprimality $\gcd(d, P) = 1$ (or $\mathrm{ord}_r(2) \mid Q$ for every shared prime, as in the $r = 641, p = 5$ arithmetic control) removes only the shared-prime divisibility test, while the **full** Theorem 4 merge congruence modulo $d$ remains necessary.
- **(R3) Late-index cyclic singletons ($S_{\mathrm{pre}} = \emptyset$, $S_{\mathrm{cyc}} = \{\ell\}$ with $P - \ell < N_{\mathrm{back}}(\delta)$):** Surviving when $d \cdot 2^{P - \ell} > 2^{N(\delta) + N_{\mathrm{back}}(\delta) - R - 1} \ge 2^{133\,177\,303}$, the $M = N_{\mathrm{back}}(\delta) - (P - \ell)$ cyclic binary digits of $t$ preceding $p + \ell$ match the last $M$ bits of the $R$-cycle of $w$ bit-for-bit, and the full Theorem 4 merge congruence holds (with no obstructing shared prime $r \mid \gcd(d, P)$ satisfying $\mathrm{ord}_r(2) \nmid Q$).
- **(R4) Multi-cyclic sets ($S_{\mathrm{pre}} = \emptyset$, $|S_{\mathrm{cyc}}| \ge 2$):** Any combination of early and/or late cyclic residues satisfying $d \cdot 2^{P - \ell_{\min}} > 2^{N(\delta) + N_{\mathrm{back}}(\delta) - R - 1}$, the aggregate Theorem 3 congruence modulo $2^{N_{\mathrm{back}}(\delta)}$, the full Theorem 4 merge congruence modulo $d$, and the **prime-power** divisibility $r^{\min(v_r(d),\, v_r(P))} \mid |S_{\mathrm{cyc}}|$ for every obstructing shared prime $r$. Note that any early cyclic summand ($P - \ell \ge N_{\mathrm{back}}(\delta)$) vanishes modulo $2^{N_{\mathrm{back}}(\delta)}$ individually, which says nothing about any remaining late cyclic summands.
- **(R5) Mixed preperiodic + cyclic sets ($|S_{\mathrm{pre}}| \ge 2$ even, $|S_{\mathrm{cyc}}| \ge 1$):** Any mixed configuration satisfying the aggregate Theorem 3 congruence modulo $2^{N_{\mathrm{back}}(\delta)}$, the full Theorem 4 merge congruence modulo $d$, and the prime-power divisibility $r^{\min(v_r(d),\, v_r(P))} \mid |S_{\mathrm{cyc}}|$ for every obstructing shared prime $r$. Again, any early cyclic summand vanishes modulo $2^{N_{\mathrm{back}}(\delta)}$ individually without constraining the remaining preperiodic or late-cyclic summands, and cancellations may occur between preperiodic and late-cyclic terms.

*Clearance-scale caveat.* The clearance estimate of §1.3 and Theorems 1–2 provides only a **lower bound** ($N(\delta)$ forward, $N_{\mathrm{back}}(\delta)$ backward) on agreement with the reference cycle $w$, with **no proof** that orbits depart at that scale or that any $G_t$-kink attains that bound.

**Missing global comparison (first unsupplied premise).** The missing step is still a global mechanism establishing equality or strict separation of the top piece scores $\max_{0 \le r \le K} (G_t(L_r) + \beta_r)$ across **all** surviving opposite-drift configurations (R1)–(R5) — whether by controlling the exact kink sum $\sum_{j=1}^M (L_s - \xi_j)(z^{(j+1)} - z^{(j)})$ beyond the backward synchronization depth $N_{\mathrm{back}}(\delta)$ and the modulo-$d$ merge congruence, or by exhibiting a non-local competitor $t' \in I$ beating $\Psi(t)$ for every rational cut $t \in I$ supporting one of (R1)–(R5). Even if uniform cross-piece exclusion were later proved and forced irrationality of $(t^*, z^*)$, irrationality of $(t^*, z^*)$ alone would still **not** imply irrationality of $M$ or uniqueness of $t^*$.

---

## 6. Mandatory stress tests

All finite stress tests below are verified with exact integer/rational arithmetic in [verify.py](verify.py); these finite diagnostics certify only their tested finite inputs and supply no universal proof.

1. **Genuine twin tie at $t = 1/3$ (`[CHECK 03]`).**
   - Orbit: $p = 0, P = 2$, breakpoints $b_1 = 1/3$ ($w_1 = 4/3$) and $b_2 = 2/3$ ($w_2 = 2/3$). Supporting lines: Piece 0 $(-10/9, 0)$, Piece 1 $(2/9, -4/9)$, Piece 2 $(8/9, -8/9)$.
   - Adjacent tie Piece 0 $\leftrightarrow$ Piece 1: $z_0 = 2/7$, $z_1 = 4/7$, $C(1/3, 2/7) = C(1/3, 4/7) = 16/21$, $G_{1/3}(-10/9) + 0 = G_{1/3}(2/9) - 4/9 = 4/9$ (using GF-645's upper certificate $\Psi(1/3) = 1/3$). The secant identity holds: $\frac{G_{1/3}(2/9) - G_{1/3}(-10/9)}{4/3} = \frac{4/9}{4/3} = 1/3 = \frac{5}{6}(2/7) + \frac{1}{6}(4/7)$, corresponding algebraically to the intersection $(0, 16/21)$ of the two endpoint supporting lines $16/21 + \frac{2}{7} L$ and $16/21 + \frac{4}{7} L$.
   - **Exact $z = 2/5$ control (refuting a single-kink V-shape):** At $t = 1/3$, the doubling orbit of $2/5$ is $2/5 \to 4/5 \to 3/5 \to 1/5$ with $c_{1/3}$-costs $(8, 2, 6, 4)/15$, whence
     ~~~math
     G_{1/3}(0) \ge C(1/3, 2/5) = \frac{8 + 2/2 + 6/4 + 4/8}{15(1 - 2^{-4})} = \frac{176}{225} = \frac{16}{21} + \frac{32}{1575} > \frac{16}{21}.
     ~~~
     Thus $G_{1/3}(0)$ strictly exceeds the two-line intersection $16/21$, so $G_{1/3}$ is **not** a single-kink two-line function switching at $L = 0$ (and no single-kink merge interpretation applies there).
   - **Why our exclusions do not falsely reject $t = 1/3$:** (a) $t = 1/3 \notin I$ ($\Psi(1/3) = 1/3 > U$), so the $I$-localized branch recursion, backward $w$-lock, and merge-sum formulas of Theorems 1–4 do not apply here (indeed $v_2(-\Delta\beta) = 2$ while $v_2(\Delta L \cdot z_0) = 3$, giving $v_2(-\Delta\beta - \Delta L \cdot z_0) = 2$, and structurally $\gcd(d, P) = \gcd(3, 2) = 1$ and $|S_{\mathrm{pre}}| = 0$ is even); (b) both active drifts are positive ($2/7$ and $1/14$), failing the opposite-drift hypothesis of Theorem 5.
   - **Nonadjacent Piece 0 $\leftrightarrow$ Piece 2:** $\Delta L = 2$, $-\Delta\beta = 8/9$, weighted barycenter $b_{0, 2} = 4/9 \in (1/3, 2/3)$, while Piece 2 scores strictly below $4/9$ ($8/21$ at $4/7$, $8/27$ at $2/3$).

2. **Phase 90/91 51-period cut $t_4$, 62-period endpoint $z_4$, and Level-5 cut $t_5$ (`[CHECK 02]`, `[CHECK 04]`).**
   - $t_4 = 23245095652971679 / 72057594037927904$: $p = 5$, $P = 51$, $\gcd(d_4, 51) = 1$, all $56$ breakpoints clear $J$ by $> 1/100$ (so $J$ lies in a single sweep piece); $29/51 < Z_L$ gives uniform positive drift $d > 0$ on $J$ (strict descent for $\delta < 0$). Its paired 62-period endpoint $z_4$ has branch counts $(41, 20, 1)$, positive cost drift $62 t_4 - 20 > 0$, and period $62 < Q(t_4) = 2 q_{t_4}$; because Theorem 1 assumes a minimizing cut, the independent rejection of $z_4$ as a maximizer at $t_4$ comes from **GF-650 A1**.
   - $t_5 = 0.b_5^2 B_{51}^{13}\overline{b_9 b_7^7}$: $p = 624$, $P = 58$, $\gcd(d_5, 58) = 1$, all $682$ breakpoints clear $J$ by $> 1/100$ (single sweep piece on $J$); $33/58 > Z_R$ gives uniform negative drift $d < 0$ on $J$ (strict descent for $\delta > 0$). Together $T < t_5 < t_4$ have uniform drifts $d_T < 0$, $d_{t_5} < 0$, $d_{t_4} > 0$: the opposite endpoint descent signs at $t_5$ and $t_4$ exclude both endpoints from minimizing $\Psi$ on $[t_5, t_4]$, so by compactness $\Psi$ attains an **interior local minimum** in $(t_5, t_4)$. **No global bracketing** of the global minimizer $t^*$ follows from these signs alone.

3. **Finite orbit, C-kink, wrap, 2-adic, and Theorem 4 controls (`[CHECK 02]`, `[CHECK 04]`, `[CHECK 06]`, `[CHECK 07]`).**
   - Orbit, breakpoint disjointness, exact denominator law, and total-weight-2 checks run on six cuts (`1/3`, `5/12`, `7/40`, `T`, `t4`, `t5`; `sweep_pieces` constructs exact weights using $2^P - 1$ for all six). All-pairs barycenter, $B q L_r \equiv P a \pmod d$, $B q (-\Delta\beta) \equiv |S_{\mathrm{cyc}}| a \pmod d$, and $B q (-\Delta\beta) \equiv |S_{\mathrm{pre}}| \pmod 2$ checks run on the four cuts with $P \le 20$ (`1/3`, `5/12`, `7/40`, `T`, $190$ pairs on `T`), while `t4` ($P = 51$) and `t5` ($P = 58$) receive the per-residue modular congruence check.
   - Phase 90 C-kink guard verified at $t_0 = 1/3, z_0 = 1283/1536$ (C-breakpoint $131/384 = 1/3 + 2^{-7}$) on the finite residual samples $m = 3, 4, 5$ ($563/4608$ at $m = 3$ jumping to $-589/4608$ at $m = 4, 5$).
   - Finite-truncation wrap diagnostics at $z = 1/2$: 40-term partial sum continuity check at $t = T$ vs. 10-term out-of-domain discontinuity $> 1/10$ at $t = 5/4$.
   - Backward cyclic 2-adic digit identity verified on four sample cuts (`1/3`, `13/35`, `T`, `t4`) for $\ell < \min(P, 12)$ and $M = \min(40, 2P)$.
   - Theorem 4 controls verified at $d = 49 = 7^2$ ($p = 0, 2$: $7 \mid |S_{\mathrm{cyc}}|$), $d = 343 = 7^3$ (prime-power multiplicity $49 \mid |S_{\mathrm{cyc}}|$, rejecting radical-only $7$), $d = 9 = 3^2$ ($p = 0$, odd $a$: $3 \mid |S_{\mathrm{cyc}}|$, contrasting with $p = 1$ where $3 \mid (2^{36} - 1)$ permits $|S_{\mathrm{cyc}}| = 1$), and the non-Fermat, non-Wieferich control $r = 641$ ($e = 5, p = 5$ reduced in $I$ with $64 \mid Q$ and $P \mid Q$; at $d = 641^2$, $p = 5$ removes the shared-prime obstruction while $p = 4$ and $p = 0$ odd-$a$ force $641 \mid |S_{\mathrm{cyc}}|$).
   - Synthetic sign checks illustrate Theorem 5's opposite-drift vs. same-drift rates.

---

## 7. Early `Profile 2.0` scope verdict

- **Keep GF-650's cross-piece tie caveat:** Because all five residual cross-piece tie families (R1)–(R5) remain uneliminated, `Profile 2.0` **must not** claim unconditional irrationality of $(t^*, z^*)$.
- **Editorial recommendation:** The already-reviewed `Profile 2.0` candidate baseline is mathematically sound and complete and does **not** need to be held waiting for full cross-piece elimination. Optionally (at coordinator/owner discretion, without delaying the release queue), `Profile 2.0` may incorporate Theorems 1–5 as a clean strengthening within the same caveat scope: pure periodicity of active endpoints, two-sided $67\,108\,824$-bit 2-adic rigidity, complete elimination of odd-preperiodic-count and adjacent preperiodic ties, order-qualified modulo-$d$ prime-power cyclic divisibility at rational minimizing cuts, and the local-minimum cusp barrier — while preserving explicitly that the residual cross-piece tie families (R1)–(R5), uniform cross-piece exclusion, irrationality of $(t^*, z^*)$, irrationality of $M$, and uniqueness of $t^*$ remain **Open**.

---

## 8. Exact replay and artifact hashes

[verify.py](verify.py) uses only standard-library exact integer and `Fraction` arithmetic, enforces an AST self-audit (LF-only, zero `assert`, zero `/` true-division, zero `float`/`complex`), and rejects 11/11 deliberate corruptions. Run both commands from the repository root and compare stdout byte-for-byte with [expected.txt](expected.txt):

~~~sh
python3 -I -B notes/phase92/Binary/verify.py
python3 -I -B -O notes/phase92/Binary/verify.py
~~~

| File | Bytes | SHA-256 (LF) |
| --- | --- | --- |
| [verify.py](verify.py) | `30267` | `03f4f4b547d0da2ff23edc4299120af869ce272346edc145574ac1d26a81c813` |
| [expected.txt](expected.txt) | `771` | `79ef60df3d8e63e0fcc6e87db0e996ff27932b5b51e48c6d513c5aec432ed551` |
| [.gitattributes](.gitattributes) | `14` | `a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9` |
