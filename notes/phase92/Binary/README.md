# Binary Champernowne cross-piece ties: two-sided rigidity, 2-adic/mod-$d$ exclusions, and remaining obstruction

**Outcome (c) — Paper proof with exact finite certificate (sharp structural exclusions + exact remaining obstruction).** We analyze cross-piece ties $G_t(L_r) + \beta_r = G_t(L_s) + \beta_s = (1 + t)\Psi(t)$ ($L_r < L_s$) at any hypothetical rational minimizing cut $t = a / q \in I$ ($q = 2^p d$, $d > 1$ odd, $P = \mathrm{ord}_d(2)$, $Q = \mathrm{ord}((1+t) \bmod 2) \in \{q, 2q\}$) of the binary Champernowne discrepancy profile $\Psi(t) = \max_{z \in [0, 1]} H(t, z)$, preserving the localized Phase 90/91 enclosures $I \times J$ and $q_t, q_z > 2^{66\,068\,480}$ of [GF-650](../../phase91/Binary/README.md) without merely extending the $67\,108\,864$-bit common prefix.

**Main results.**
1. **Pure periodicity & two-sided rigidity (Theorems 1–2).** At any rational minimizing cut $t \in I$, the branch-state map $T_t$ is bijective on its attractor, forcing **every** active endpoint $z \in Z(t)$ and **every** intermediate $G_t$-slope $z^{(j)}$ on $[L_{\min}, L_{\max}]$ to be **purely periodic in base 2** (binary preperiod $0$, exact minimal period $Q$, odd reduced denominator dividing $2^Q - 1$) and to agree with the reference periodic cycle $w$ of $T = 167809/520192$ on **both** its first $N(\delta) \ge N = 2^{26} = 67\,108\,864$ bits (forward Archimedean lock) **and** its last $N_{\mathrm{back}}(\delta) = N(\delta) - 40 \ge 67\,108\,824$ bits (backward 2-adic lock $z \equiv w \pmod{2^{N_{\mathrm{back}}(\delta)}}$ in $\mathbb{Z}_2$).
2. **Unconditional 2-adic cross-piece tie identity (Theorem 3).** For every pair of tied active endpoints $z_r < z_s$ (adjacent or nonadjacent, regardless of the number of $G_t$-kinks), the weighted barycenter $b_{r, s} = -\Delta\beta / \Delta L$ of all intervening breakpoints satisfies
   ~~~math
   2^p \Delta L \cdot (b_{r, s} - w)
   = 2^p \sum_{k = r + 1}^{s} w_k (b_k - w) \equiv 0 \pmod{2^{N_{\mathrm{back}}(\delta)}}
   ~~~
   in the 2-adic integers $\mathbb{Z}_2$. This unconditionally eliminates:
   - **all odd-preperiodic-count ties** ($|S_{\mathrm{pre}}| \equiv 1 \pmod 2$), and in particular **every adjacent preperiodic tie** ($S_{\mathrm{pre}} = \{i\}, S_{\mathrm{cyc}} = \emptyset$);
   - **purely preperiodic / mesh-only ties** below double-exponent denominators: $S_{\mathrm{cyc}} = \emptyset$ forces $2^{\min(p - \max S_{\mathrm{pre}},\, N_{\mathrm{back}}(\delta))} \mid |S_{\mathrm{pre}}|$ ($|S_{\mathrm{pre}}| \ge 2$ even) and $2^{p - i_{\min}} d > 2^{2N - R - 41} = 2^{133\,177\,303}$ (hence $q > 2^{133\,177\,343}$), and if the entire hull $\mathrm{conv}(Z(t))$ avoids cyclic breakpoints then opposite drifts force a mesh point $j/P \in (z_{\min}, z_{\max})$ and hence **$P > 2^{66\,068\,480}$** (an exponential jump over $P > 66\,068\,480$);
   - **late-cyclic adjacent ties** ($S_{\mathrm{pre}} = \emptyset, S_{\mathrm{cyc}} = \{\ell\}$ with $k = P - \ell < N_{\mathrm{back}}(\delta)$) whose $M = N_{\mathrm{back}}(\delta) - k$ preceding cyclic binary digits of $t$ fail to match the last $M$ bits of the $R$-cycle of $w$ bit-for-bit (forcing `100` for $M \ge 3$ and `(100)^{19}` with 58th-bit break `1` for $M \ge 58$), and forces $d \cdot 2^{P - \ell_{\min}} > 2^{133\,177\,303}$ for all purely cyclic ties.
3. **Unconditional modulo-$d$ cyclic-count congruence (Theorem 4).** Every cross-piece tie satisfies
   ~~~math
   |S_{\mathrm{cyc}}| \cdot (2^Q - 1)
   \equiv P \sum_{(m, \theta) \in \mathcal{M}(r, s)} 2^{Q - m - \ell_\theta} m_\theta \pmod d.
   ~~~
   For every prime $r \mid \gcd(d, P)$ with $\mathrm{ord}_r(2) \nmid Q$, $r^{\min(v_r(d),\, v_r(P))} \mid |S_{\mathrm{cyc}}|$; in particular, **every adjacent cyclic tie ($|S_{\mathrm{cyc}}| = 1$) is eliminated** whenever $\gcd(d, P)$ has such a prime factor (including all non-Fermat, non-Wieferich prime powers $d = r^e, e \ge 2$, and all purely periodic $p = 0$, odd-$a$ cuts with any non-Wieferich prime power $d = r^e, e \ge 2$).
4. **Strict local-minimum cusp barrier & exact remaining obstruction (Theorem 5).** Any non-dyadic rational cut with opposite nonzero active drifts is a **strict local V-minimum** of $\Psi$ with $\Psi(t^* + \delta) - \Psi(t^*) \ge \Omega(|\delta|\log_2(1/|\delta|)) > 0$ on both sides, excluding all local-perturbation and second-variation routes. The **exact remaining obstruction** to uniform cross-piece exclusion is an **early-index cyclic tie** with $P - \ell \ge N_{\mathrm{back}}(\delta)$ (where $2^{P - \ell}$ saturates the 2-adic congruence) and $\gcd(d, P)$-compatible multiplicity (e.g. $\gcd(d, P) = 1$). Even if uniform cross-piece exclusion were later proved to force irrational $(t^*, z^*)$, irrationality of $(t^*, z^*)$ alone would still **not** imply irrationality of $M$ or uniqueness of $t^*$.

**Scope and evidence.** Base commit: `6f91ee813486a2f5225b896e62853064495a87d4`. Inputs: Phase 90 localization $I \times J$ ([GF-646](../../phase90/Extremizers/README.md)), Phase 90 twin certificate and candidate cascade ([GF-645](../../phase90/Profile/README.md)), and Phase 91 branch recursion and local no-tie theorem ([GF-650](../../phase91/Binary/README.md)). No Lean claim is made here. Cross-model review is **not** independent human peer review. Finite computations certify only their stated finite facts.

---

## 0. Sharp written discriminator (before computation)

Before running any new calculation, we isolate why naive cross-piece exclusion routes fail and where a genuine arithmetic discriminator lives:

1. **Why pure Archimedean secant-slope / subgradient bracketing cannot exclude cross-piece ties.** On $[L_r, L_s]$, $G_t(L) = \max_z (C(t, z) + L z)$ is convex with subdifferential $\partial G_t(L) = \mathrm{conv}(Z_t^*(L))$ monotone in $L$. For any tie $G_t(L_s) - G_t(L_r) = -\Delta\beta = b_{r, s}\Delta L$, the tie condition is equivalent to $\frac{1}{\Delta L}\int_{L_r}^{L_s} z^*(L)\,dL = b_{r, s}$. Because $z_r < b_{r+1} \le b_{r, s} \le b_s < z_s$, **both** the weighted barycenter $b_{r, s}$ and the average subgradient lie strictly inside $(z_r, z_s)$. Whenever $L_\theta \in (L_r, L_s)$ is a $G_t$-kink where $z^*(L)$ jumps across $(z_-, z_+)$, sliding $L_\theta$ inside $(L_r, L_s)$ sweeps the secant slope across $(z_r, z_s)$ — realized literally at the genuine twin tie $t = 1/3$ (§6.1).
2. **Why local perturbation / second-variation arguments fail on the common cylinder.** At any rational cut $t^*$ whose active endpoints have opposite nonzero periodic drifts $d(z_-) < 0 < d(z_+)$, shifting $t^*$ by $+\delta$ raises $H(\cdot, z_+)$ at rate $+\frac{d(z_+)}{1+t^*}\delta\log_2(1/\delta)$, while shifting by $-\delta$ raises $H(\cdot, z_-)$ at rate $+\frac{-d(z_-)}{1+t^*}|\delta|\log_2(1/|\delta|)$ (§5.1). Local descent of one peak never descends the upper envelope $\Psi = \max_z H$ when an opposing peak rises.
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

Also record the $\delta$-parameterized slope separation: put $\delta = |t - T| > 0$ and $n_0 = \lfloor \log_2(1 / (100\delta)) \rfloor \ge 39$. Since $2^i \delta \le 1/100$ for $0 \le i \le n_0$ while every orbit point of $T$ lies at distance $> 1/100$ from $\{0, 1\} \cup J$, **every breakpoint $b_k \in J$ has orbit index $i_k \ge n_0 + 1 \ge 40$**, whence

~~~math
0 < \Delta L \le \sum_{i = n_0 + 1}^{\infty} 2^{-i} = 2^{-n_0} < 200 \delta.
~~~

Furthermore, $|L - L_0| \le (n_0 + 1)\delta + 400\delta = (n_0 + 401)\delta$ (since each tail term $(u_i - \mathbf{1}_{u_i > z}) - (u_i^{(T)} - \mathbf{1}_{u_i^{(T)} > w})$ lies in $(-2, 2)$ and $\sum_{i = n_0 + 1}^\infty 2^{-i} \cdot 2 = 2^{1 - n_0} < 400\delta$), giving the $\delta$-dependent forward common-prefix length $N(\delta) = \lfloor \rho / \delta \rfloor - n_0 - 404 \ge N = 67\,108\,864$ without materializing any giant objects.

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

**Theorem 1 (Attractor bijectivity and pure periodicity).** *Let $t = a / (2^p d) \in I$ be a rational minimizing cut, with $Q = \mathrm{ord}(h \bmod 2) \in \{q, 2q\}$. For every tilt $L \in [L_{\min}, L_{\max}]$ whose forward orbit avoids $\{\alpha(t), \beta(t)\}$ (in particular, every active tilt $L_r$ and every non-kink tilt on $[L_{\min}, L_{\max}]$), we have $\Lambda_Q(L) = L$. Consequently:*
1. *Every active endpoint $z \in Z(t)$ is **purely periodic in base 2** (binary preperiod $0$) with exact minimal period $Q$ and **odd** reduced denominator dividing $2^Q - 1$.*
2. *Every intermediate $G_t$-slope $z^*(L)$ ($L \in [L_{\min}, L_{\max}] \setminus \Xi$) is purely periodic with period dividing $Q$ and odd denominator dividing $2^Q - 1$.*

**Theorem 2 (Two-sided common-word rigidity).** *Under the hypotheses of Theorem 1, set $N_{\mathrm{back}} = N - 40 = 67\,108\,824$ (and $N_{\mathrm{back}}(\delta) = N(\delta) - 40$). For every $L \in [L_{\min}, L_{\max}] \setminus \Xi$:*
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

Second, for any $L \in [L_{\min}, L_{\max}]$, convexity gives $|L - L_0| < 2^{-36}$ (and $|L - L_0| \le (n_0 + 401)\delta$). Fix any $0 \le k \le N_{\mathrm{back}}$ (respectively $N_{\mathrm{back}}(\delta)$) and define for $0 \le j \le k + 40$ the backward reference shadow

~~~math
x_{-j} := x_{-j}^{(T)}(L_0) + (L - L_0) - j(t - T),
~~~

where $x_{-j}^{(T)}(L_0) = \Lambda_{(-j) \bmod R}^{(T)}(L_0)$ walks backwards around the $R$-cycle of $L_0$. For every $0 \le j \le k + 40$,

~~~math
|x_{-j} - x_{-j}^{(T)}(L_0)| + 3|t - T| \le 2^{-36} + (j + 3) E \le 2^{-36} + (N + 3) E < \rho
~~~

(and identically with $(n_0 + 401 + j + 3)\delta < \rho$ for $j \le N_{\mathrm{back}}(\delta) + 40$). Hence every $x_{-j}$ lies strictly inside $U_t$ in the exact same branch interval as $x_{-j}^{(T)}(L_0)$ does in $U_T$, strictly away from $\alpha(t)$ and $\beta(t)$. Starting at $z_0 := x_{-(k + 40)} \in U_t$, the forward trajectory $T_t^m(z_0) = x_{-(k + 40 - m)}$ ($0 \le m \le 40$) never hits a threshold and terminates at $T_t^{40}(z_0) = x_{-k}$.

Third, since $L$ avoids $\{\alpha(t), \beta(t)\}$, its orbit lies in $U_t$ with $\Lambda_{Q}(L) \equiv L \pmod 2$. Moreover $Q \ge d > 2^{66\,068\,480} > N_{\mathrm{back}} + 40$. Take $k = 0$ first: both $z_0 = x_{-40} \in U_t$ and $w_0 := \Lambda_{Q - 40}(L) \in U_t$ have equal phase modulo $2$ ($w_0 \equiv L + (Q - 40) h \equiv L - 40 h \equiv z_0 \pmod 2$). Under $T_t$, the phase modulo $2$ rotates by $+h$ at every step regardless of branch choices; by GF-650's 40-step synchronization check (`[CHECK 05]` verifies that $(-0.90, -0.55)$ and $(1.10, 1.45)$ lie strictly inside $[\alpha+h-4, \alpha)$ and $(\beta, \alpha+h]$ across all of $I$ with circular gap $+ 80 E < 7/20$), at some step $s \in \{0, \dots, 39\}$ the common phase enters $(-0.90, -0.55) \pmod 2$ and both trajectories merge to the exact same point $T_t^{s + 1}(w_0) = T_t^{s + 1}(z_0) = x_{-(39 - s)}$. Because the remaining steps $x_{-(39 - s)} \to \dots \to x_0 = L$ never hit a threshold, there is zero ambiguity after step $s + 1$, forcing $\Lambda_Q(L) = T_t^{40}(w_0) = T_t^{40}(z_0) = L$. (As an independent corroboration, `[CHECK 05]` also verifies directly that $L - 2$ has no $22$-step preimage in $U_t$ anywhere in $I$, since $x_{21} = L_0 + 5 - 21 t$ falls strictly inside the empty image gap $(\beta + h - 4,\, \alpha + 2h - 4)$ with margin $> 4/1000 \gg 2^{-36} + 25 E$.)

For active $z \in Z(t)$, GF-650 A1 gives $s h \in 2\mathbb{Z}$ for its minimal period $s$, so $Q \mid s$ and hence $s = Q$. Now repeat the exact same 40-step synchronization comparison for any $1 \le k \le N_{\mathrm{back}}(\delta)$ using $z_0 = x_{-(k + 40)}$ and $w_0 = \Lambda_{Q - k - 40}(L) \in U_t$ (valid since $\Lambda_Q(L) = L$ and $Q > k + 40$): this forces $\Lambda_{Q - k}(L) = x_{-k}$. Writing $z^*(L) = N_L / (2^Q - 1)$ and $w = W_R / (2^R - 1)$, we have $N_L = \sum_{k = 1}^{Q} b_{Q - k}(L) 2^{k - 1}$ and $W_R = \sum_{k = 1}^{R} b_{R - k}(w) 2^{k - 1}$. In $\mathbb{Z}_2$, since $Q > N_{\mathrm{back}}(\delta)$,

~~~math
z^*(L) = \frac{N_L}{2^Q - 1} \equiv -N_L \equiv -\sum_{k = 1}^{N_{\mathrm{back}}(\delta)} b_{R - 1 - ((k - 1) \bmod R)}(w) 2^{k - 1} \equiv w \pmod{2^{N_{\mathrm{back}}(\delta)}}.
~~~

Subtracting across any kink $\xi_j$ gives $z^{(j + 1)} - z^{(j)} \equiv 0 \pmod{2^{N_{\mathrm{back}}(\delta)}}$. $\square$

---

## 3. Exact 2-adic cross-piece tie identity and eliminated classes 1–3

Let $z_r < z_s$ be two tied active endpoints at a rational minimizing cut $t = a / (2^p d) \in I$.

**Lemma 3.1 (Exact piecewise-affine integration of $G_t$).** *On $[L_r, L_s]$, $G_t$ is continuous, convex, and piecewise affine with a finite kink set $\Xi \cap (L_r, L_s) = \{\xi_1 < \dots < \xi_M\}$ avoiding $L_r, L_s$. Putting $\xi_0 = L_r$, $\xi_{M + 1} = L_s$, and writing $z^{(j)}$ for the constant maximizing slope on $(\xi_{j - 1}, \xi_j)$ ($z^{(1)} = z_r$, $z^{(M + 1)} = z_s$), we have the exact rational identity*

~~~math
-\Delta\beta = G_t(L_s) - G_t(L_r) = \Delta L \cdot z_r + \sum_{j = 1}^{M} (L_s - \xi_j)\bigl(z^{(j + 1)} - z^{(j)}\bigr).
~~~

*Moreover, every kink $\xi_j$ satisfies $2^p \xi_j \in \mathbb{Z}_2$ (i.e., $v_2(\xi_j) \ge -p$), and $2^p L_s \in \mathbb{Z}_2$.*

*Proof.* Define $\Xi$ to be the set of tilts $L \in [L_r, L_s]$ for which some $0 \le i < Q$ and optimal prefix $(k_0, \dots, k_{i-1})$ satisfy $\Lambda_i(L) \in \{\alpha(t), \beta(t)\}$. Because $\sum_{j < i} k_j \in 2\mathbb{Z} \cap [0, 4i]$, $\Xi$ is finite, and $L_r, L_s \notin \Xi$ by GF-650's local no-tie theorem. On each open interval $(\xi_{j - 1}, \xi_j)$, no threshold is hit for $0 \le i < Q$, so the optimal actions $k_0, \dots, k_{Q - 1}$ are constant; by Theorem 1, $\Lambda_Q(L) = L$, so the entire periodic orbit and maximizer $z^{(j)}$ are constant on $(\xi_{j - 1}, \xi_j)$. Integrating $G_t'(L) = z^{(j)}$ across $[L_r, L_s]$ and summing by parts gives the exact identity. For 2-adic integrality: each kink satisfies $\xi_j = \theta(t) - m_j h + K_j$ with $m_\theta \in \{5, 28760941\}$ odd and $2^p t = a / d \in \mathbb{Z}_2$, so $2^p \xi_j \in \mathbb{Z}_2$; in $L_s$, preperiodic terms $2^{-i}(u_i - \mathbf{1})$ satisfy $2^p \cdot 2^{-i} u_i = c_i / d \in \mathbb{Z}_2$ and $2^{p - i} \in 2\mathbb{Z}$, while cyclic terms have factors $2^{P - \ell}/(2^p B)$ with $P - \ell \ge 1$ and $B$ odd, so $2^p L_s \in \mathbb{Z}_2$. $\square$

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
  1. Putting $\ell_{\min} = \min S_{\mathrm{cyc}}$, the exact same Archimedean vs. 2-adic comparison gives
     ~~~math
     d \cdot 2^{P - \ell_{\min}} > 2^{N(\delta) + N_{\mathrm{back}}(\delta) - R - 1} \ge 2^{133\,177\,303}.
     ~~~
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

*where $\mathcal{M}(r, s)$ is the finite multiset of threshold merge events $(m, \theta) \in [N, Q - N_{\mathrm{back}}] \times \{\alpha, \beta\}$ across all $G_t$-kinks $\xi_j \in (L_r, L_s)$. Consequently, for every prime $r \mid \gcd(d, P)$ satisfying $\mathrm{ord}_r(2) \nmid Q$,*

~~~math
r^{\min(v_r(d),\, v_r(P))} \;\Big|\; |S_{\mathrm{cyc}}|.
~~~

*Proof.* Multiply Lemma 3.1 by the integer $B q (2^Q - 1)$ and reduce every integer term modulo $d$.
1. **LHS:** $B q (-\Delta\beta) = B \sum_{i \in S_{\mathrm{pre}}} c_i + \sum_{\ell \in S_{\mathrm{cyc}}} 2^{P - \ell} c_{p + \ell}$. Since $d \mid B$ and $2^{P - \ell} c_{p + \ell} \equiv 2^{P - \ell} \cdot 2^\ell a = 2^P a \equiv a \pmod d$, the LHS is congruent to $(2^Q - 1) |S_{\mathrm{cyc}}| a \pmod d$.
2. **First RHS term:** $(B q \Delta L) N_r \equiv 0 \pmod d$, because $B q \Delta L = d B \sum_{i \in S_{\mathrm{pre}}} 2^{p - i} + d \sum_{\ell \in S_{\mathrm{cyc}}} 2^{P - \ell}$ is divisible by $d$.
3. **Kink terms:** At each kink $\xi_j \in (L_r, L_s)$, $\Lambda_i(\xi_j) \pmod 2$ rotates by $h$ with exact period $Q$, so during one period $[0, Q)$ it can hit $\alpha(t)$ at most once and $\beta(t)$ at most once (and by Theorem 2 neither merge block can enter $[0, N)$ or $[Q - N_{\mathrm{back}}, Q)$, while all intermediate merge steps lie inside the coarse brackets away from $\alpha, \beta$, making any two merge blocks disjoint). Hence $(2^Q - 1)(z^{(j + 1)} - z^{(j)}) = \sum_{(m, \theta) \in \mathcal{M}_j} D_\theta 2^{Q - m - \ell_\theta} = \sum_{(m, \theta) \in \mathcal{M}_j} m_\theta 2^{Q - m - \ell_\theta}$ using $D_\theta = m_\theta$. For each $(m, \theta) \in \mathcal{M}_j$, $m_\theta \xi_j = u_\theta + v_\theta t - m_\theta (m h - K_{j, m})$ with $K_{j, m} \in 2\mathbb{Z}$, so
   ~~~math
   B q m_\theta (L_s - \xi_j)
   = m_\theta (B q L_s) - B q u_\theta - B v_\theta a + B m_\theta m (q + a) - B q m_\theta K_{j, m}
   \equiv m_\theta P a \pmod d,
   ~~~
   since $d \mid B$ kills the last four terms and $B q L_s \equiv 2^P P a \equiv P a \pmod d$ (GF-650; directly re-checked in `[CHECK 02]`).

Summing over $j = 1, \dots, M$ and canceling $a$ ($\gcd(a, d) = 1$) yields the congruence. If a prime $r \mid \gcd(d, P)$ has $\mathrm{ord}_r(2) \nmid Q$, then $r \nmid (2^Q - 1)$ while $r^{\min(v_r(d),\, v_r(P))}$ divides both $d$ and the RHS, forcing $r^{\min(v_r(d),\, v_r(P))} \mid |S_{\mathrm{cyc}}|$. $\square$

- **Class 4 eliminated (Prime-power / shared-factor adjacent cyclic ties):** No adjacent cyclic tie ($|S_{\mathrm{cyc}}| = 1$) can occur at any rational cut $t = a / (2^p d) \in I$ for which $\gcd(d, P)$ has a prime factor $r$ with $\mathrm{ord}_r(2) \nmid Q$. In particular, this eliminates adjacent cyclic ties for every non-Fermat, non-Wieferich prime power $d = r^e$ ($e \ge 2$, any $p \ge 0$, since $\mathrm{ord}_r(2) \mid (r - 1)$ has an odd prime factor not dividing $2^{p+1} r^e$) and for every purely periodic $p = 0$, odd-$a$ cut with any non-Wieferich prime power $d = r^e$ ($e \ge 2$, since $Q = r^e$ is coprime to $r - 1$).

---

## 5. Local-minimum cusp barrier, method comparison, and exact remaining obstruction

### 5.1 Theorem 5 (Strict local-minimum cusp barrier)

**Theorem 5.** *Let $t^* = a / (2^p d) \in (0, 1)$ be any non-dyadic rational cut whose active set $Z(t^*)$ avoids $\{u_k\} \cup \{j / P\} \cup \{0, 1\}$ and contains endpoints $z_-, z_+$ with opposite nonzero periodic drifts $d(z_-) < 0 < d(z_+)$. Then $t^*$ is a strict local V-minimum of $\Psi$, with*

~~~math
\liminf_{\delta \to 0^+} \frac{\Psi(t^* + \delta) - \Psi(t^*)}{\delta \log_2(1 / \delta)} \ge \frac{d(z_+)}{1 + t^*} > 0,
\qquad
\liminf_{\delta \to 0^-} \frac{\Psi(t^* + \delta) - \Psi(t^*)}{|\delta| \log_2(1 / |\delta|)} \ge \frac{-d(z_-)}{1 + t^*} > 0.
~~~

*Proof.* By GF-650 A1's fixed-$V$ increment expansion, $(1 + t^* + \delta)(H(t^* + \delta, z) - H(t^*, z)) = \delta (n d(z) + O(1))$ with $n = \lfloor \log_2(\eta / |\delta|) \rfloor$ uniformly near $z_\pm$. Because $\Psi(t^* + \delta) \ge \max(H(t^* + \delta, z_+), H(t^* + \delta, z_-))$ and $H(t^*, z_+) = H(t^*, z_-) = \Psi(t^*)$, evaluating at $z_+$ for $\delta > 0$ and at $z_-$ for $\delta < 0$ gives both lower limits immediately. $\square$

### 5.2 Verdict across all five candidate methods

| Method tested | Outcome | Mechanism / reason |
| --- | --- | --- |
| Secant-slope bracketing of $G_t$ | **Insufficient alone** | Both $b_{r, s}$ and $\frac{G_t(L_s)-G_t(L_r)}{L_s-L_r}$ lie strictly in $(z_r, z_s)$; sliding a kink $L_\theta \in (L_r, L_s)$ sweeps $(z_r, z_s)$ (realized at $t = 1/3$). |
| Subgradient range integration | **Feeds Theorems 3–4** | Exact piecewise-affine sum-by-parts (Lemma 3.1) converts the integral into a finite rational sum with explicit kink denominators. |
| First-split & two-sided branch comparison | **Proves Theorems 1–2** | 40-step backward synchronization locks every slope to $w$ on $N_{\mathrm{back}} = 67\,108\,824$ trailing bits and forces pure periodicity of period $Q$. |
| Periodic-denominator 2-adic & mod-$d$ arithmetic | **Proves Theorems 3–4** | Eliminates Classes 1–4 (all odd preperiodic counts, all adjacent preperiodic ties, late-cyclic adjacent ties failing the backward $w$-lock, prime-power/shared-factor adjacent cyclic ties) and doubles the denominator exponent for purely preperiodic / late-cyclic separation. |
| Local second-variation / return-map perturbation | **Blocked (Theorem 5)** | Any opposite-drift rational cut is a strict local V-minimum of $\Psi$ with $\Omega(|\delta|\log_2(1/|\delta|))$ rise on both sides; no local perturbation lowers the envelope. |

### 5.3 Exact remaining obstruction and first unsupplied premise

**Remaining obstruction (early-index cyclic cross-piece ties).** All four structural theorems (Theorems 1–4) and the local cusp barrier (Theorem 5) are simultaneously survived by a hypothetical rational cut $t = a / (2^p d) \in I$ with $d > 2^{66\,068\,480}$, $P > N_{\mathrm{back}}(\delta) + n_0$, and $\gcd(d, P) = 1$ (or $r \mid |S_{\mathrm{cyc}}|$ for every obstructing prime $r$), where an **early** cyclic iterate $u_{p + \ell} \in (z_r, z_s)$ with $n_0 < p + \ell \le p + P - N_{\mathrm{back}}(\delta)$ separates $z_r < u_{p + \ell} < z_s$ with $d(z_r) > 0 > d(z_s)$:
- Because $P - \ell \ge N_{\mathrm{back}}(\delta)$, the cyclic weight $w(u_{p + \ell}) = 2^{P - \ell} / (2^p B)$ automatically supplies $N_{\mathrm{back}}(\delta)$ factors of $2$, satisfying Theorem 3 identically.
- Because both forward and backward orbits of $L \in [L_r, L_s]$ depart from the reference $R$-cycle of $w$ at distance $\approx \rho / \delta \approx N(\delta)$ from $0 \pmod Q$, a $G_t$-kink can occur near $Q - N(\delta)$, saturating the backward 2-adic lock at $N_{\mathrm{back}}(\delta)$.
- Because $\gcd(d, P) = 1$ (e.g. prime $d$), Theorem 4 imposes no divisibility on $|S_{\mathrm{cyc}}| = 1$.
- Because $d(z_r) > 0 > d(z_s)$, Theorem 5 makes $t$ a strict local V-minimum, so ruling it out as a global minimum requires a **non-local** competitor $t'$ outside the local cusp neighborhood.

**First unsupplied premise.** A global mechanism that either (i) controls the exact sum of kink terms $\sum_{j=1}^M (L_s - \xi_j)(z^{(j+1)} - z^{(j)})$ beyond the backward synchronization depth $N_{\mathrm{back}}(\delta)$ (for early-index cyclic breakpoints with $P - \ell \ge N_{\mathrm{back}}(\delta)$ and $\gcd(d, P) = 1$), or (ii) exhibits a non-local competitor $t' \in I$ beating $\Psi(t)$ for every rational cut $t \in I$ supporting an opposite-drift early-cyclic tie. Even if such a premise later established uniform cross-piece exclusion and hence irrationality of $(t^*, z^*)$, irrationality of $(t^*, z^*)$ alone would still **not** imply irrationality of $M$ or uniqueness of $t^*$.

---

## 6. Mandatory stress tests

All stress tests are verified with exact integer/rational arithmetic in [verify.py](verify.py):

1. **Genuine twin tie at $t = 1/3$ (`[CHECK 03]`).**
   - Orbit: $p = 0, P = 2$, breakpoints $b_1 = 1/3$ ($w_1 = 4/3$) and $b_2 = 2/3$ ($w_2 = 2/3$). Supporting lines: Piece 0 $(-10/9, 0)$, Piece 1 $(2/9, -4/9)$, Piece 2 $(8/9, -8/9)$.
   - Adjacent tie Piece 0 $\leftrightarrow$ Piece 1: $z_0 = 2/7$, $z_1 = 4/7$, $C(1/3, 2/7) = C(1/3, 4/7) = 16/21$, $G_{1/3}(-10/9) + 0 = G_{1/3}(2/9) - 4/9 = 4/9$. Single kink $L_\theta = 0 \in (-10/9, 2/9)$, secant slope $\frac{4/9}{4/3} = 1/3 = \frac{5}{6}(2/7) + \frac{1}{6}(4/7)$.
   - **Why our exclusions do not falsely reject $t = 1/3$:** (a) $t = 1/3 \notin I$ ($\Psi(1/3) = 1/3 > U$), so the $I$-specific backward $w$-lock does not apply — indeed $v_2(-\Delta\beta) = 2$ matches $v_2((L_1 - L_\theta)(z_1 - z_0)) = v_2((2/9)(2/7)) = 2$ only because $v_2(z_1 - z_0) = 1$; (b) Theorem 4's modulo-$3$ congruence ($d = 3, P = 2, Q = 3, |S_{\mathrm{cyc}}| = 1, \gcd(3, 2) = 1$) holds identically: $1 \cdot (2^3 - 1) = 7 \equiv 1 \equiv 2 \cdot 2^1 \cdot 1 = 4 \pmod 3$; (c) both drifts are positive ($2/7$ and $1/14$), failing the opposite-drift criterion of Theorem 5; (d) $S_{\mathrm{pre}} = \emptyset$ has even cardinality $0$.
   - **Nonadjacent Piece 0 $\leftrightarrow$ Piece 2:** $\Delta L = 2$, $-\Delta\beta = 8/9$, weighted barycenter $b_{0, 2} = 4/9 \in (1/3, 2/3)$, while Piece 2 scores strictly below $4/9$ ($8/21$ at $4/7$, $8/27$ at $2/3$).

2. **Phase 90/91 51-period cut $t_4$, 62-period endpoint $z_4$, and Level-5 cut $t_5$ (`[CHECK 02]`, `[CHECK 04]`).**
   - $t_4 = 23245095652971679 / 72057594037927904$: $p = 5$, $P = 51$, $\gcd(d_4, 51) = 1$, all $56$ breakpoints clear $J$ by $> 1/100$ (so $J$ lies in a single sweep piece); $29/51 < Z_L$ gives uniform positive drift $d > 0$ on $J$ (strict descent for $\delta < 0$). Its paired 62-period endpoint $z_4$ has branch counts $(41, 20, 1)$, positive cost drift $62 t_4 - 20 > 0$, and period $62 \ne Q(t_4) = 2 q_{t_4}$ (refuted as a maximizer both by GF-650 A1 and by Theorem 1).
   - $t_5 = 0.b_5^2 B_{51}^{13}\overline{b_9 b_7^7}$: $p = 624$, $P = 58$, $\gcd(d_5, 58) = 1$, all $682$ breakpoints clear $J$ by $> 1/100$ (single sweep piece on $J$); $33/58 > Z_R$ gives uniform negative drift $d < 0$ on $J$ (strict descent for $\delta > 0$). Together $T < t_5 < t_4$ have uniform drifts $d_T < 0$, $d_{t_5} < 0$, $d_{t_4} > 0$, bracketing a minimizer inside $(t_5, t_4)$.

3. **Preperiod, C-kink, wrap, and boundary guards (`[CHECK 02]`, `[CHECK 04]`, `[CHECK 06]`).**
   - Exact denominator disjointness and $B q (-\Delta\beta) \equiv |S_{\mathrm{cyc}}| a \pmod d$, $B q (-\Delta\beta) \equiv |S_{\mathrm{pre}}| \pmod 2$ checked across all pairs of pieces on $1/3$, $5/12$, $7/40$, and $T$ ($190$ pairs on $T$ alone).
   - Phase 90 C-kink guard verified at $t_0 = 1/3, z_0 = 1283/1536$ (C-breakpoint $131/384 = 1/3 + 2^{-7}$ causing residual jump from $563/4608$ at $m = 3$ to $-589/4608$ for $m \ge 4$).
   - Wrap continuity verified at $t = T, z = 1/2$ vs. out-of-domain discontinuity $> 1/10$ at $t = 5/4, z = 1/2$.
   - Prime-power Theorem 4 controls verified at $d = 49$ ($p = 0, 2$: $7 \mid |S_{\mathrm{cyc}}|$), $d = 9$ ($p = 0, a$ odd: $3 \mid |S_{\mathrm{cyc}}|$, contrasting with $p = 1$ where $3 \mid (2^{36} - 1)$ permits $|S_{\mathrm{cyc}}| = 1$).

---

## 7. Early `Profile 2.0` scope verdict

- **Keep GF-650's cross-piece tie caveat:** Because early-index cyclic cross-piece ties ($P - \ell \ge N_{\mathrm{back}}(\delta)$, $\gcd(d, P)$-compatible) remain uneliminated, `Profile 2.0` **must not** claim unconditional irrationality of $(t^*, z^*)$.
- **Editorial recommendation:** The already-reviewed `Profile 2.0` candidate baseline is mathematically sound and complete and does **not** need to be held waiting for full cross-piece elimination. Optionally (at coordinator/owner discretion, without delaying the release queue), `Profile 2.0` may incorporate Theorems 1–5 as a clean strengthening within the same caveat scope: pure periodicity of active endpoints, two-sided $67\,108\,824$-bit 2-adic rigidity, complete elimination of odd-preperiodic-count and adjacent preperiodic ties, modulo-$d$ prime-power adjacent-cyclic exclusion, and the local-minimum cusp barrier — while preserving explicitly that early-index cyclic cross-piece ties, irrationality of $(t^*, z^*)$, irrationality of $M$, and uniqueness of $t^*$ remain **Open**.

---

## 8. Exact replay and artifact hashes

[verify.py](verify.py) uses only standard-library exact integer and `Fraction` arithmetic, enforces an AST self-audit (LF-only, zero `assert`, zero `/` true-division, zero `float`/`complex`), and rejects 8/8 deliberate corruptions. Run both commands from the repository root and compare stdout byte-for-byte with [expected.txt](expected.txt):

~~~sh
python3 -I -B notes/phase92/Binary/verify.py
python3 -I -B -O notes/phase92/Binary/verify.py
~~~

| File | Bytes | SHA-256 (LF) |
| --- | --- | --- |
| [verify.py](verify.py) | `25922` | `f2edf506d287c02630e26547b73f427faeb02c1db32febfda0455b76623de2b6` |
| [expected.txt](expected.txt) | `671` | `6dca7c11dac657cb0b2bceb8cc93c9f469e093e78e13321a98ef729f2e76d39f` |
| [.gitattributes](.gitattributes) | `14` | `a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9` |
