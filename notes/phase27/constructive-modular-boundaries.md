# Constructive normality, reciprocal spectra, Euler's square and nonlinear boundaries (Phase 27, Track F: F1–F4)

**Headline.**

1. **F1, the elementary cap $M=13$ is closed.** An exact eigenfunction certificate gives $\Sigma(13,10848,s)>1$ at $s=17/18+1/40000$. So the zero-external-input rectangle regime of [GF-54](../phase26/constructive-normality-and-reciprocal-spectra.md) reaches $F_{13}$, with $q\lVert qx\rVert>1/15$. Together with the re-certified barrier $\mathcal H^{17/18}(F_{12})=0$, the exact optimal cap of that regime is $13$.
2. **F1, new counting mechanisms break $M\le 7$ for polynomials and reach $M=4$ in degree one.** A slanted-strip modular-hyperbola lemma (Lemma F1.3) lets the two-block large sieve tile the hyperbola curve by tangent parallelograms instead of rectangles. The Kloosterman error exponent improves from $(1+\rho)/2$ to $(1+2\rho)/3$, and the Frostman threshold drops from $(5-\rho)/(2(3-\rho))$ to $(4-\rho)/(5-2\rho)$. The resulting numbers $x$ are Turing-computable and badly approximable, and $R(x)$ is absolutely normal for every nonconstant $R\in\mathbb Q(X)$: polynomials in F1.5, rational functions in F1.8. Their cap is **$7$** with the Weil–Estermann input (threshold $7/8$) and **$11$** with no external input (threshold $13/14$). For absolute normality of $x$ alone (degree one) the strip is horizontal and its $p$-range is a complete residue system. So $p\mapsto-\bar p\pmod q$ is a bijection, and a strip of height $W_0$ holds at most $W_0+1$ points. This count uses no Kloosterman sum and no external input, and gives threshold $3/4$. The exact certificate $\Sigma(4,90,39/50)>1$ then gives a computable absolutely normal $x\in F_4$ with $q\lVert qx\rVert>1/6$. The cross-provider review of this note found this degree-one count; it replaces the caps $8$ and $5$ of the first version. Exact barrier certificates show that each cap is optimal for its counting regime: $M\le10$ and $M\le6$ are out of reach for tangent strips, and $M\le3$ for the degree-one horizontal strip ($\mathcal H^{3/4}(F_3)=0$). An invariance theorem shows that multi-block and higher-moment versions of the large sieve have exactly the two-block thresholds: the counting geometry, not the number of blocks, is what matters.
3. **F2, the iterated $\Phi_6/\Phi_3$ mechanism cannot realize $\delta_{1/2}$ in base $3$.** The reciprocal multipliers of $\Phi_6/\Phi_3$ are $\pm1$, which are isometries about $1/2$. So the band-edge defects created at the first scale survive forever on a set of positive lower density. Theorem F2.1 proves this for every band-regime schedule whose first scale satisfies the positivity hypothesis $3^{l_1}>3^{a+2}y_0$. It gives the explicit density $16/(75\,l_1)$ at distance $\ge 3^{-a-1}-3y_0 3^{-l_1}>0$ from $1/2$. Exact data confirm that the reciprocal defect mass stalls near $2.4/l_1$. The $x$-side cycle mean is non-monotone: it decreases exactly through $k=5$ and then turns upward in a validated Monte Carlo. Conjecture E1.C stays open beyond isometric factors. Eighteen signed-power-of-$3$ factors, such as $\Phi_{15}/\Phi_{30}$, escape the barrier.
4. **F3, Euler's square: no bilinear input is missing.** The $\beta$-sieve's remainder is the linear sum $\sum_{d<D}\lvert r_d\rvert$, already controlled unconditionally at level $X^{1/2}$. The improvement $1/(3\pi)\approx0.10610\to A_{\rm Sel}/(3\pi A_{3/4})\approx0.11483$ for `BC-29` therefore depends only on two items: the exact published statement of the $\beta$-sieve in dimension $3/4$ (not re-read here), and a rigorous enclosure $A_{3/4}<A_{\rm Sel}$. A new adjoint-function characterization of $(\beta_\kappa,A_\kappa)$ uses the boundary condition $F-f=o(s^{-2\kappa})$, without which $\beta$ is not determined. It is verified exactly at $\kappa=1$ and $\kappa=1/2$. At $\kappa=3/4$ it gives $\beta=1.3981115$ and $A=2.2020138$, agreeing with the independent Phase 26 solver.
5. **F4, a correction about the restricted shape.** The Leinonen–Leinonen–Matala-aho shape $d^s/N$ approximates $E_{1/d}(1/d)=P_d$. Runs of $P_b$ need the transposed shape $A/((b-1)b^n)$. So the hoped-for $\tfrac{2}{\sqrt3}N$ run bound for $P_2$ **does not follow**, which corrects the open-question remark in GF-55 §10. The finite exclusion for the equality-boundary cube improves from $v\le6.636\times10^{24}$ to $C_1(3)^3\ne u/v$ for all $1\le v\le 9.715\times10^{36}$.

> **Evidence and review policy.** Labels (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`) are kept strictly separate. Finite digit statistics, cycle means of rational approximants and Monte Carlo runs are finite measurements only and establish nothing asymptotic. **Cross-model review is not independent human peer review.** No statement in this note changes any benchmark status in `BC-01`…`BC-50`. The new caps concern constructed numbers, not classical constants, and the Euler-square improvement remains conditional.

## 0. Scope, notation and labels

$F_M$ is the set of $x\in(0,1)$ with all partial quotients in $\{1,\dots,M\}$. $\Sigma(M,L,s)=\sum_{\mathbf u\in\{1..M\}^L}(q_L+p_L)(\mathbf u)^{-2s}=(\mathcal L_s^L\mathbf 1)(1)$, where $\mathcal L_sh(x)=\sum_{a\le M}(a+x)^{-2s}h(1/(a+x))$ ([GF-54](../phase26/constructive-normality-and-reciprocal-spectra.md) E2.1). $\rho=\rho_{\rm Klo}$ is the Kloosterman exponent of [GF-46](../phase25/nonlinear-and-badly-approx.md) Lemma 2.1: $\rho=3/4$ is elementary, from the fourth-moment bound (2.1), and $\rho=1/2$ uses Weil 1948 and Estermann 1961. $\tau$ is the divisor function and $\lVert\cdot\rVert$ the distance to $\mathbb Z$. $M_b=\{z:\frac1N\sum_{n<N}\lVert b^nz\rVert\to0\}$ and $\mathcal R_b$ are as in GF-54 E1. All logarithms are natural.

| # | Result | Label | Objectives |
|---|---|---|---|
| F1.1 | Second-order grid certificate for $\mathcal L_sh\gtrless\lambda h$ | Paper proof | infrastructure |
| **F1.2** | **$\Sigma(13,10848,340009/360000)>1$: the elementary rectangle regime reaches $M=13$, its exact optimum** | Paper proof + Finite certificate (zero external inputs) | **1, 3, 4** |
| F1.3 | Slanted-strip modular-hyperbola lemma; horizontal strips by the bijection $p\mapsto-\bar p$ | Paper proof (part (b) uses Weil 1948 and Estermann 1961) | infrastructure |
| **F1.4** | **Tangent-strip Fourier decay, threshold $(4-\rho)/(5-2\rho)$ ($r\ge2$); degree one by the bijection count, threshold $3/4$ with no input** | Paper proof | **1, 3** |
| **F1.5** | **Computable caps: polynomial normality $M=11$ (no input) and $M=7$ (Weil–Estermann); absolute normality $M=4$ (no input)** | Paper proof + Finite certificate | **1, 3** |
| F1.6 | Barriers $M\le10$, $\le6$ (tangent strips), $\le12$, $\le7$ (rectangles), $\le3$ (degree-one horizontal strip), and the square-root limit of completion for slanted strips | Paper proof + Finite certificate | **4** |
| F1.7 | Multi-block and Hölder-moment invariance: the exact $k$-block threshold equals the two-block threshold | Paper proof | **4** |
| F1.8 | Rational functions $R=P/Q$: pole-free case directly, general case by cylinder-localized pole avoidance; caps $11$ and $7$; polynomial normality forces transcendence | Paper proof + Finite certificate | 1, 4 |
| F2.0 | Reduction: $\delta_{1/2}\in\mathcal R_3$ iff some odd-parity $z\in M_3$ has $2/z\in M_3$ | Paper proof | 3 |
| **F2.1** | **Isometric defect barrier: no isometric band schedule (in particular iterated $\Phi_6/\Phi_3$) realizes $\delta_{1/2}$** | Paper proof + Finite certificate | **4** |
| F2.2 | Exact $x$-side identity; exact cycle data to $k=5$; Monte Carlo reversal | Paper proof; Finite certificate; heuristic | 3 |
| F2.3 | Classification of the 798 factors of the E1.3A(2) family: 30 isometric, 18 signed-power-of-$3$ | Finite certificate | 4 |
| F3.1 | $\beta$-sieve hypotheses for `BC-29`: no bilinear remainder needed. Adjoint characterization of $(\beta_\kappa,A_\kappa)$ | Paper proof (given the $\beta$-sieve system); exact checks at $\kappa=1,\tfrac12$; float value at $\kappa=\tfrac34$ | 3, 4 |
| F3.2 | $\Theta_3(1/2)^3=12(\mathcal H_4-2\mathcal H)(1/2)$; exact check of Gauss–Hurwitz for $n\le400$; representation inertness | External input + Finite certificate; Paper proof | 3, 4 |
| **F4.1** | **Shape transposition: the LLM 2016 restricted-shape theorem does not bound runs of $P_b$** | Paper proof + External input (quoted) | **4** |
| F4.2 | $C_1(3)^3\ne u/v$ for $1\le v\le9.715\times10^{36}$ | Finite certificate | 2, 4 |

---

## F1. Computable badly approximable normal numbers

### F1.0 Correction to the brief: the true size of $\dim_HF_{13}-17/18$

The brief quoted $\dim_HF_{13}\approx0.9498$. That is not $\dim_HF_{13}=0.944534$. It is within $10^{-3}$ of $\dim_HF_{14}=0.948891$ but matches no $\dim_HF_M$ to four digits. (The first version of this note identified it with $\dim_HF_{14}$, which the table contradicted; review Minor-2.) The script prints the following Chebyshev–Nyström values (section F1.0; float measurement, `[finite]`, agreeing with Phase 26):

| $M$ | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\dim_HF_M$ | 0.705661 | 0.788946 | 0.836829 | 0.867619 | 0.888955 | 0.904553 | 0.925738 | 0.933235 | 0.939392 | **0.944534** | 0.948891 | 0.952626 |

So the admissible window above $17/18=0.944444\ldots$ has width about $9.0\times10^{-5}$. The brief's suggested values $s=35/37$, $53/56$ and $17/18+1/1000$ all exceed $\dim_HF_{13}$ and cannot work. We use $s=17/18+1/40000=340009/360000$, where the leading eigenvalue is about $1.000127$.

### F1.1 Second-order grid certificate (Paper proof)

**Lemma F1.1.** Let $h(x)=\sum_{k\le d}c_kT_k(2x-1)$ with rational $c_k$. Put $H_0=\sum\lvert c_k\rvert$, $H_1=2\sum k^2\lvert c_k\rvert$ and $H_2=\frac43\sum k^2(k^2-1)\lvert c_k\rvert$, which bound $\lvert h\rvert,\lvert h'\rvert,\lvert h''\rvert$ on $[0,1]$ by Markov's inequalities $\lvert T_k'\rvert\le k^2$ and $\lvert T_k''\rvert\le k^2(k^2-1)/3$. Let $C_2=\big(\sum_{a\le M}a^{-3}\big)(6H_0+6H_1+H_2)+\lambda H_2$. If $f=\mathcal L_sh-\lambda h$ satisfies $f(i/K)\ge C_2/(8K^2)$ for $0\le i\le K$ and $1/2\le s<1$, then $\mathcal L_sh\ge\lambda h$ on $[0,1]$. The same holds with $f=\lambda h-\mathcal L_sh$ and $\le$.

*Proof.* With $y=1/(a+x)$, the branch $g_a=y^{2s}h(y)$ has
$$g_a''=2s(2s+1)y^{2s+2}h(y)+(4s+2)y^{2s+3}h'(y)+y^{2s+4}h''(y),$$
so $\lvert g_a''\rvert\le a^{-3}(6H_0+6H_1+H_2)$, since $y\le1/a$ and $2s+2\ge3$. Hence $\lvert f''\rvert\le C_2$. On each $[x_i,x_{i+1}]$, $f$ exceeds its chord minus $\frac{C_2}{2}(x-x_i)(x_{i+1}-x)\ge-\frac{C_2}{8K^2}$, and the chord is at least $\min(f(x_i),f(x_{i+1}))$. $\square$

Combined with the certificate lemma of GF-54 E2.1 in the form $\Sigma(M,L,s)\ge\lambda^Lh(1)/\max h$ (lower), respectively $\Sigma(M,L,s)\le\lambda^Lh(1)/\min h$ (upper), and with supermultiplicativity of $\Sigma$ in $L$, an upper certificate with $\lambda<1$ gives $\Sigma(M,L,s)\le\lambda^L<1$ for **every** $L$. Moreover $\mathcal H^s(F_M)=0$, so $F_M$ carries no measure with $\mu(I)\le C\lvert I\rvert^s$. The second-order bound replaces the first-order monotonicity grid of GF-54, which would have needed about $10^5$ nodes at $M=13$, by $513$ nodes.

*Exact evaluation.* $(n/K)^{-2s}$ is enclosed in directed-rounding fixed point at $2^{-112}$. The script sums $\log(n/K)$ through $2\operatorname{atanh}(1/(2n-1))$ increments and evaluates $\exp$ with range reduction by $\ln2=2\operatorname{atanh}(1/3)$. The value $h(K/n)$ is the exact integer $\sum_kC_kT_k((2K-n)/n)\,n^d$. The candidate coefficients come from a float Chebyshev power iteration and are rounded to integers over $2^{60}$ before any check.

### F1.2 Theorem: the elementary cap $M=13$ (Paper proof + Finite certificate; zero external inputs)

**Certificate C1.** For $M=13$, $s=340009/360000$, $K=512$ and $\lambda=5000317/5000000$, the minimum of $f(i/K)$ is $0.0000318>C_2/(8K^2)=0.0000085$. Hence $\mathcal L_sh\ge\lambda h$, and
$$\Sigma(13,10848,340009/360000)\ \ge\ \lambda^{10848}\frac{h(1)}{\max h}\ >\ 1 .$$
$L=10848$ is the least even length for which this certificate works.

**Parameters.** $s>17/18$, and $(\alpha,\beta,\theta)=(4/9,\ 1/36+1/160000,\ 1/400000)$ satisfies all five strict inequalities of GF-46 (2.5) with $\rho=3/4$, for $r=1,2,3,7$. The margins are exactly $m_{\rm lin}=1/40000$, $m_A=7/800000$ and $m_B=19/800000$, and $\eta_{1}=1/160000$.

**Theorem F1.2.** There is a Turing machine whose output $x=[0;a_1,a_2,\dots]$ has $1\le a_n\le13$, satisfies $q\lVert qx\rVert>1/15$ for every $q\ge1$, and has $P(x)$ absolutely normal for every nonconstant $P\in\mathbb Q[X]$. The proof uses no external input. Since $\mathcal H^{17/18}(F_{12})=0$ (certificate B5, $\lambda=248783/250000$, re-certified independently of GF-54), the exact optimal cap of the elementary rectangle regime of GF-46/GF-54 is $13$.

*Proof.* GF-54 Theorem E2.2 with $(13,10848,340009/360000)$ in place of $(14,344,18/19)$. GF-46 uses $L$ only through evenness, $B_{M,L}\le2(M+1)^L$ and stopping-time independence, and the G1-corrected weight rule of GF-54 E3 applies verbatim. $\square$

*Computability, not practicality.* Each selection step ranges over $13^{10848}$ blocks, a number with $12085$ decimal digits, and $B_{13,10848}$ is of the same size. The construction is computable in principle only.

### F1.3 Lemma: slanted strips on the modular hyperbola (Paper proof)

**Lemma F1.3.** Let $q\ge2$, let $I$ be an integer interval of length $L\le q$, and let $m,X\in\mathbb R$ and $H>0$. Put
$$N=\#\{(p,q')\in I\times\mathbb Z:\ \gcd(p,q)=1,\ X+mp\le q'\le X+mp+H,\ pq'\equiv-1\ (\mathrm{mod}\ q)\}.$$
Then

(a) $N\le\frac{\pi^2}{4}\frac{LH}{q}+\frac{\pi^2}{2}\tau(q)^2q^{3/4}(3+\log q)$, using only the elementary bound (2.1);

(b) $N\le\frac{\pi^2}{4}\frac{LH}{q}+\frac{\pi^2}{4}\tau(q)^2q^{1/2}(3+\log q)$, using Estermann's bound (inputs Weil 1948, Estermann 1961);

(c) if $m=0$ (a horizontal strip), then $N\le\lfloor H\rfloor+1$, with no exponential sum and no input; if moreover $I=[1,q-1]$, then $N=\#\{q'\in[X,X+H]:\gcd(q',q)=1\}$ exactly.

*Proof of (c).* The map $p\mapsto-\bar p$ is a bijection of $(\mathbb Z/q\mathbb Z)^\times$. So each $q'$ coprime to $q$ determines $p\bmod q$, hence at most one $p$ in an interval of length $L\le q$, and exactly one $p\in[1,q-1]$. A strip of height $H$ contains at most $\lfloor H\rfloor+1$ integers $q'$. $\square$

*Proof of (a) and (b).* Write $\operatorname{sinc}(t)=\sin(\pi t)/(\pi t)$ for the normalized sinc function, with $\operatorname{sinc}(0)=1$. Let $\varphi(x)=\frac{\pi^2}8\operatorname{sinc}^2\!\big(\frac{x-1/2}2\big)$. Then $\varphi\ge0$, and $\varphi\ge1$ on $[0,1]$ because $\operatorname{sinc}^2(1/4)=8/\pi^2$. Its transform is $\hat\varphi(\xi)=\frac{\pi^2}4e(-\xi/2)\max(0,1-2\lvert\xi\rvert)$, supported in $\lvert\xi\rvert\le\frac12$ with $\lvert\hat\varphi\rvert\le\pi^2/4$. For fixed $p$ coprime to $q$, Poisson summation over $q'\equiv-\bar p$ gives
$$\sum_{q'\equiv-\bar p}\varphi\Big(\frac{q'-X-mp}{H}\Big)=\frac Hq\sum_{\lvert\nu\rvert\le q/(2H)}\hat\varphi\Big(\frac{\nu H}{q}\Big)e\Big(\frac{-\nu(\bar p+X+mp)}{q}\Big).$$
Sum over $p\in I$. The term $\nu=0$ gives at most $\frac{\pi^2}{4}LH/q$. For $\nu\ne0$, complete the incomplete Kloosterman sum with the linear phase $\alpha=-\nu m/q$:
$$\Big\lvert\sum_{p\in I}^{*}e\Big(\frac{-\nu\bar p}{q}+\alpha p\Big)\Big\rvert\le\frac1q\sum_{u\bmod q}\lvert S(u,\nu;q)\rvert\min\Big(L,\frac1{2\lVert\alpha-u/q\rVert}\Big)\le\max_u\lvert S(u,\nu;q)\rvert\,(3+\log q).$$
Here the points $\alpha-u/q$ form a shifted grid of mesh $1/q$, so the sum of minima is at most $2L+q(1+\log q)$. By (2.1), $\lvert S(u,\nu;q)\rvert\le2\tau(q)\gcd(\nu,q)^{1/4}q^{3/4}$, and $\sum_{0<\lvert\nu\rvert\le V}\gcd(\nu,q)^{1/4}\le2V\sum_{d\mid q}d^{-3/4}\le2V\tau(q)$ with $V=q/(2H)$. Multiplying out gives (a). Estermann's bound $\tau(q)\gcd^{1/2}q^{1/2}$ gives (b) in the same way. $\square$

The script checks (a) and (b) exactly on 240 random slanted strips over ten moduli; the largest ratio of count to Weil majorant is $0.3591$. It checks (c) on 120 random horizontal strips and, with equality, on 120 complete strips $I=[1,q-1]$. For $m=0$ and $I=[1,q-1]$, parts (a) and (b) are far from sharp. The inner sum in their proof is then already complete: it is the Ramanujan sum $c_q(\nu)$, with $\lvert c_q(\nu)\rvert\le\gcd(\nu,q)$, and (c) gives an $O(1)$ count outright. The first version of this note applied (a)–(b) to exactly that complete case (degree one in F1.4), which inflated an $O(1)$ count to $q^{3/4}$ or $q^{1/2}$; review finding CRITICAL-2 corrected this. What is new in (a)–(b) is that the strip may be slanted at any real slope, or be short, with an error of the same size as for rectangles. For such strips the completed sums $S(u,\nu;q)$ with $u\ne0$ do occur.

### F1.4 Theorem: tangent-strip Fourier decay (Paper proof)

We modify GF-46 Theorem 2.3 in Steps 4 and 5 only. Steps 1–3 (excision, two-block linearization and the Frostman large sieve (2.6)) are unchanged.

**Step 4′ (degree $r\ge2$).** Fix $q\in[R_1,B_0R_1]$ and treat together all components, at most $r$ of them, of $\{t\in[0,1]:\xi P'(t)\ge\delta\lvert\xi\rvert\}$. GF-46 shows that each admissible $(p,q')$ lies in the band $F_q(p)-W_0\le q'\le F_q(p)$ with $F_q(x)=y_{\mathbf b}^{-1}\big(\sqrt{\xi P'(x/q)/u'}-q\big)$. Write $L_P^{(3)}=\sum_jj(j-1)(j-2)\lvert c_j\rvert$. Using $u'\ge u_{\min}/4$, $\lvert P'\rvert\ge\delta$, $y_{\mathbf b}\ge1/(M+1)$, $R_1\le q$ and $\delta^{-1}\le\delta^{-2}$, one gets the bound below. The last inequality needs $\delta\le1$, which holds because $\delta=\lvert\xi\rvert^{-\theta}$ with $\theta>0$ when $r\ge2$.
$$\lvert F_q''(x)\rvert\le\frac{S_2}{q},\qquad S_2:=4(M+1)B_0\big(L_P^{(3)}+L_P^2\big)\delta^{-2}.$$
Cover each component by windows of length $L'=\lceil q^{(2+\rho)/3}\rceil\le q$. All components together need at most $q/L'+r$ windows. On a window starting at $p_j$, the band lies in the slanted strip about the tangent line at $p_j$ of height $W_0+S_2L'^2/q$. Lemma F1.3 then gives, for each $q$,
$$\#\le\frac{\pi^2}{4}(r+1)W_0+(r+1)\Big[\pi^2S_2+c_K\tau(q)^2(3+\log q)\Big]q^{(1+2\rho)/3},$$
with $c_K=\pi^2/2$ (elementary) or $\pi^2/4$ (Weil–Estermann). We used $L'^2/q\le4q^{(1+2\rho)/3}$ and $q/L'\le q^{(1-\rho)/3}$. The rectangle tiling of GF-46 instead gives the exponent $(1+\rho)/2$, and $(1+2\rho)/3<(1+\rho)/2$ for $\rho<1$.

**Step 4′ (degree $r=1$, including $X-S$): the bijection count, no input.** Here $F_q$ is constant. So for fixed $q$ the admissible pairs lie in one horizontal strip $F_q-W_0\le q'\le F_q$, with $p\in[1,q-1]$ and $pq'\equiv-1\pmod q$. By Lemma F1.3(c),
$$\#\le W_0+1 .$$
Equivalently, for fixed $q$ the value $q'$ determines $p$, and $(p,q)$ determines the cylinder $\mathbf a$ (GF-46 Lemma 2.2(4)). No exponential sum, no $\tau(q)$, no logarithm and no external input appear; in the bookkeeping this is the exponent $\rho=0$. The first version applied Lemma F1.3(a)–(b) here and obtained an error $q^{3/4}$ or $q^{1/2}$ (review finding CRITICAL-2, which supplied this argument).

**Step 5′ (bookkeeping, $r\ge2$).** Sum over $q\in[R_1,B_0R_1]$ and both signs, using $w(\mathbf a)\le R_1^{-2s}$, $\sum_{q\le X}\tau(q)^2\le X(1+\log X)^3$ (from $\tau^2=2^\omega*\tau$) and $3+\log q\le\log(27q)$. This gives
$$N(\Delta)\le\frac{\pi^2}{2}(r+1)B_0R_1^{1-2s}W_0+2(r+1)B_0^2R_1^{\frac{4+2\rho}3-2s}\Big[\pi^2S_2+c_K\log(27B_0R_1)^4\Big].$$
Then multiply by $T^{1-s}\le2\bar M_P\lvert\xi\rvert^{(1-2\alpha)(1-s)}$.

- *The $W_0$ term.* It has the exponent $2\alpha+2\beta+\frac32\theta-s=-m_A$ of GF-46, and it is bounded by GF-46's constant $K_A^{(0)}(P)$ because $\pi^2/2<64$.
- *The Kloosterman term.* It has exponent $1-s-\frac{2(1-\rho)}3\alpha$, plus $2\theta$ from $S_2\le S_3\lvert\xi\rvert^{2\theta}$ with $S_3=4(M+1)B_0(L_P^{(3)}+L_P^2)$. The total is $-m_B^{\rm tan}$, where $m_B^{\rm tan}:=\frac{2(1-\rho)}3\alpha-(1-s)-2\theta$.
- *The logarithm.* It occurs to the **fourth** power: three factors come from $\tau^2$ and one from Lemma F1.3. So it is absorbed with $\varepsilon=m_B^{\rm tan}/8$, instead of GF-46's $\varepsilon=m_B/2$ for a single logarithm. From $\log(27B_0\lvert\xi\rvert)\le\frac8{m_B^{\rm tan}}(27B_0\lvert\xi\rvert)^{m_B^{\rm tan}/8}$ and $R_1\le\lvert\xi\rvert$ we get $\log(27B_0R_1)^4\le(216B_0/m_B^{\rm tan})^4\lvert\xi\rvert^{m_B^{\rm tan}/2}$.

Using $\pi^2<10$ and $c_K\le\pi^2/2<5$, it follows that
$$N(\Delta)T^{1-s}\le2\bar M_P\big(K_A^{(0)}(P)+K_B^{(0)}(P)\big)\lvert\xi\rvert^{-2\eta},\qquad K_B^{(0)}(P):=2(r+1)B_0^2\Big(10\,S_3+5\Big(\frac{216B_0}{m_B^{\rm tan}}\Big)^4\Big)\in\mathbb Q_{>0}.$$
The thresholds $X_1,X_2,X_3,X_5$ of GF-46 Step 5 are kept. $X_4$ is no longer needed, since $L'\le q$ for every $q$.

**Step 5′ ($r=1$).** Summing $W_0+1$ over the at most $B_0R_1$ values of $q$, and doubling for the two signs, gives $N(\Delta)\le2B_0R_1^{1-2s}(W_0+1)$. The $W_0$ term is as in GF-46. The other term satisfies $2B_0R_1^{1-2s}T^{1-s}\le2\bar M_P\cdot2B_0\lvert\xi\rvert^{1-s-\alpha}$. Its exponent is $-m_B^{\rm lin}$ with $m_B^{\rm lin}:=\alpha-(1-s)$, and there is no logarithm to absorb. So $K_B^{(0)}=2B_0$. Thus:

**Theorem F1.4.** (2.4) holds with explicit computable rational majorants whenever $(\alpha,\beta,\theta)$ satisfies the system $(2.5^{\rm tan})$. This is GF-46 (2.5) with the third inequality replaced by
$$\tfrac{2(1-\rho)}3\alpha>1-s+2\theta\quad(r\ge2),\qquad\alpha>1-s,\ \theta=0\quad(r=1).$$
The decay exponent is $\eta=\min\{m_{\rm lin},2\alpha s,\frac{s\theta}{r-1},\frac{m_A}2,\frac{m_B^{\rm tan}}4\}$ for $r\ge2$, and $\eta_1=\min\{m_{\rm lin},\frac{m_A}2,\frac{m_B^{\rm lin}}2\}$ for $r=1$. The system is feasible if and only if
$$s>s^*_{\rm tan}(\rho)=\frac{4-\rho}{5-2\rho}\quad(r\ge2),\qquad s>\frac34\quad(r=1,\ \text{no external input}).$$

*Proof of the threshold.* The first two inequalities force $\alpha<s-\frac12$. The new third one forces $\alpha>\frac{3(1-s)}{2(1-\rho)}$ (respectively $\alpha>1-s$). The resulting interval is nonempty exactly at the stated thresholds. A horizontal count with error $q^\rho$ would give the threshold $s^*_{\rm lin}(\rho)=\frac{3-\rho}{2(2-\rho)}$, and the bijection count realizes $\rho=0$, where $s^*_{\rm lin}(0)=3/4$. The script checks the collapse at $s^*$, infeasibility at $s^*-10^{-4}$ and explicit feasibility at $s^*+10^{-4}$ for $\rho=0,\frac1{100},\dots,\frac{99}{100}$ in all three geometries. It also checks $s^*_{\rm lin}<s^*_{\rm tan}<s^*_{\rm rect}$ and monotonicity in $\rho$. $\square$

| $\rho$ | rectangle (GF-46) | tangent strip, all $P$ | horizontal strip, $\deg P=1$ |
|---|---|---|---|
| $3/4$ (elementary) | $17/18=0.9444$ | $13/14=0.9286$ | $3/4$ (bijection count; $\rho$ not used) |
| $1/2$ (Weil–Estermann) | $9/10$ | $7/8=0.875$ | $3/4$ |
| $0$ (hypothetical) | $5/6$ | $4/5$ | $3/4$ |

The first version listed $9/10$ and $5/6$ in the last column, from the black-box use of Lemma F1.3(a)–(b). These values are superseded.

### F1.5 Theorem: new computable caps (Paper proof + Finite certificate)

| Certificate | $(M,s)$ | $\lambda$ | even $L$ with $\Sigma>1$ | digits of $M^L$ | regime and parameters $(\alpha,\beta,\theta)$ |
|---|---|---|---|---|---|
| C2 | $(11,\,93/100)$ | $2507777/2500000$ | $220$ | $230$ | tangent, elementary; $(17/40,31/800,1/5000)$ |
| C3 | $(7,\,22/25)$ | $10080301/10000000$ | $84$ | $71$ | tangent, Weil–Estermann; $(37/100,27/400,1/1000)$ |
| C6 | $(4,\,39/50)$ | $5035301/5000000$ | $90$ | $55$ | degree one, bijection count ($\rho=0$, no input); $(13/50,1/8,0)$ |

All margins are exact positive rationals.

- *C2 and C3.* The tangent margins do not depend on $r\ge2$ (checked for $r=2,3,7$). The exponents are $\eta(r=2)=13/120000$ and $1/3000$; in general $\eta$ contains $s\theta/(r-1)$. The same $(\alpha,\beta)$ with $\theta=0$ also satisfy the degree-one bijection system, which covers the degree-one test functions of the same construction ($\eta_1=1/800$ and $1/400$).
- *C6.* The margins are $m_{\rm lin}=1/50$, $m_A=1/100$, $m_B^{\rm lin}=1/25$ and $\gamma_1=\gamma_5=23/100$, and $\eta_1=1/200$. Also $39/50<4/5=s^*_{\rm tan}(0)$, so this measure supports no tangent-strip argument even with a hypothetical $\rho=0$.

Certificate C6 and its parameters come from the cross-provider review (finding CRITICAL-2); the script re-certifies them exactly. C6 replaces C4 ($\Sigma(8,292,451/500)>1$) and C5 ($\Sigma(5,430,167/200)>1$) of the first version. Those two certificates supported only the withdrawn black-box degree-one route and have been removed from the script.

**Theorem F1.5.** There are Turing machines computing $x=[0;a_1,a_2,\dots]$ such that:

1. $a_n\le11$, $q\lVert qx\rVert>1/13$ for all $q$, and every $P(x)$, $P\in\mathbb Q[X]$ nonconstant, is absolutely normal. **No external input** is used.
2. $a_n\le\mathbf 7$, $q\lVert qx\rVert>1/9$, and every $P(x)$ is absolutely normal. This uses Weil 1948 and Estermann 1961. It goes **below the GF-54 barrier $M\le7$**, which was a barrier for rectangle tiling only.
3. $a_n\le\mathbf 4$, $q\lVert qx\rVert>1/6$, and $x$ is absolutely normal. **No external input** is used. The all-prime series $Z=x-\lfloor x-S\rfloor$ of GF-46 Theorem 2.4(3) inherits $q\lVert qZ\rVert>1/6$.

Parts (1) and (2) extend to all nonconstant rational functions (F1.8). Part (3) supersedes the first version's caps $8$ (no input) and $5$ (Weil–Estermann) for absolute normality.

*Proof.* GF-46 Theorem 2.4 uses Theorem 2.3 only through the explicit majorants $(\eta,\bar\xi_0,\bar C)$ and the block measure. For (1)–(2) substitute Theorem F1.4 with the certified triples C2 and C3. Degree-one test triples use the bijection system with the same $(\alpha,\beta)$ and $\theta=0$. For (3), restrict the selection potential to the test triples $(X,b,h)$ and $(X-S,b,h)$, all of degree one, and use the $r=1$ bijection system with C6. The block measure is the one given by $\Sigma(4,90,39/50)>1$; $L=90$ is even, as GF-46 requires. By Wall's theorem, absolute normality of $x$ gives normality of $ax+c$ for all rational $a\ne0$ and $c$. $\square$

*Remark (priority and practicality).* Existence of badly approximable normal numbers is classical: Kaufman 1980 for $M\ge3$, and Queffélec–Ramaré 2003 for $M=2$ (dimension above $1/2$). The contribution here is computability with explicit rational constants and explicit caps. The machines are not practical: the alphabets have between $55$ and $12085$ digits, and block $m$ costs doubly exponential time in $m$ (GF-54 E3). No formal MathSciNet or zbMATH search has been made, so priority is provisional.

### F1.6 Barriers and the limit of completion methods (Paper proof + Finite certificate)

| Barrier | Certificate ($\lambda<1$) | Consequence |
|---|---|---|
| tangent strip, elementary: $M\le10$ | B1: $\mathcal L_{13/14}h\le\frac{498667}{500000}h$ on $F_{10}$ | $\mathcal H^{13/14}(F_{10})=0$ |
| tangent strip, Weil–Estermann: $M\le6$ | B2: $\mathcal L_{7/8}h\le\frac{31053}{31250}h$ on $F_6$ | $\mathcal H^{7/8}(F_6)=0$ |
| rectangle, elementary: $M\le12$ | B5: $\mathcal L_{17/18}h\le\frac{248783}{250000}h$ on $F_{12}$ | $\mathcal H^{17/18}(F_{12})=0$ |
| rectangle, Weil–Estermann (GF-54 regime): $M\le7$ | B3: $\mathcal L_{9/10}h\le\frac{990313}{10^6}h$ on $F_7$ | $\mathcal H^{9/10}(F_7)=0$ |
| degree-one horizontal strip (bijection, no input): $M\le3$ | B6: $\mathcal L_{3/4}h\le\frac{969123}{10^6}h$ on $F_3$ | $\mathcal H^{3/4}(F_3)=0$ |

B6 is new; with C6 it shows that the degree-one cap $4$ is optimal for its counting regime. Certificate B4 ($\mathcal H^{5/6}(F_4)=0$) and the role of B3 as a degree-one barrier belonged to the withdrawn black-box route; B4 is removed and B3 is kept only as the rectangle Weil–Estermann barrier.

**Theorem F1.6.** (a) *Polynomial and rational caps.* The caps $13$ (rectangle, elementary), $11$ (tangent strip, elementary, threshold $13/14$) and $7$ (tangent strip, Weil–Estermann, threshold $7/8$) are optimal for their regimes, by B5, B1 and B2. Tangent strips are forced for $r\ge2$ because the hyperbola band is genuinely curved. In that family every input with $\rho\ge1/2$ has $s^*_{\rm tan}\ge7/8$, because the threshold increases with $\rho$. For short slanted strips, completion produces complete Kloosterman sums $S(u,\nu;q)$ with $u\ne0$, and for some $u$ these have size $\asymp q^{1/2}$. So $\rho=1/2$ is the limit of any count obtained by completion, and polynomial caps $M\le6$ are out of reach of every completion-based tangent-strip argument. Even a hypothetical $\rho=0$ gives $s^*_{\rm tan}=4/5>\dim_HF_4$.

(b) *Degree-one cap.* The cap $4$ of F1.5(3) is optimal for the two-block horizontal-strip architecture of GF-46 Step 4. That architecture bounds $N(\Delta)$ by $R_1^{-2s}$ times a per-$q$ count, uniform in the window $[u,u+\Delta]$, summed over all integers $q\in[R_1,B_0R_1]$. A bound uniform in $u$ is at least $1$ for every $q$ that occurs, because some window contains a point. So the bijection count $W_0+1$, with exponent $\rho=0$, cannot be improved within the architecture. The threshold $s^*_{\rm lin}(\rho)$ increases with $\rho$, with $s^*_{\rm lin}(0)=3/4$, and $\mathcal H^{3/4}(F_3)=0$ (B6). By the mass distribution principle, no measure on $F_3$ has a Frostman exponent $s\ge3/4$.

The first version of this theorem also asserted that absolute-normality caps $M\le4$ are beyond every completion-based argument, and that $M=4$ would need $\rho<0.27$. That was false (review CRITICAL-2). In degree one the strip spans a complete residue system, the exponential sum in the proof of Lemma F1.3 is a Ramanujan sum, and the count is elementary.

The thresholds $(4-\rho)/(5-2\rho)$ also come out of a whole-curve stationary-phase count, done heuristically in the course of this work, so tangent tiling seems to be the natural limit of the Kloosterman-curve method. This remark is not a theorem.

### F1.7 Multi-block and higher-moment large sieves: exact invariance (Paper proof; Objective 4)

Call a decay argument of class $\mathfrak S(k,m)$ if it does the following:

- it writes $x=T_{\mathbf a_1\cdots\mathbf a_{k-1}}(y)$ with $\mathbf a_i\in\mathcal W(\lvert\xi\rvert^{\alpha_i})$ and $y$ partitioned by $\mathcal W(\lvert\xi\rvert^\beta)$;
- it linearizes on the last block;
- it bounds $S_{\mathbf b}$ by Hölder's inequality with exponent $2m$;
- it bounds $\sum_{\mathbf a}w\lvert g(\Lambda_{\mathbf a})\rvert^{2m}\le N(\Delta)\lVert g\rVert_\infty^{2m-2}\sum_k\sup\lvert g\rvert^2$, followed by Gallagher's inequality and the Frostman energy $T^{1-s}$;
- it counts frequencies with rectangles, tangent strips or horizontal strips.

**Theorem F1.7.** For every $k\ge2$ and $m\ge1$, an argument of class $\mathfrak S(k,m)$ gives $\lvert\widehat{P_*\mu}(\xi)\rvert\ll(N(\Delta)T^{1-s})^{1/(2m)}$. The concatenated cylinder $\mathbf a_1\cdots\mathbf a_{k-1}$ has denominator in $[\prod R_i,\,2^{k-2}B_0^{k-1}\prod R_i]$, because $q(\mathbf u)q(\mathbf v)\le q(\mathbf u\mathbf v)=q(\mathbf u)q(\mathbf v)+q'(\mathbf u)p(\mathbf v)\le2q(\mathbf u)q(\mathbf v)$. So $N(\Delta)$ is the two-block count with $\alpha=\sum\alpha_i$, up to constants depending on $k$. Hence the exact $k$-block threshold equals the two-block threshold in each counting geometry: $s^*_{k,m}(\rho)=\frac{5-\rho}{2(3-\rho)}$ for rectangles, $\frac{4-\rho}{5-2\rho}$ for tangent strips and $\frac{3-\rho}{2(2-\rho)}$ for horizontal strips. In degree one the bijection count gives $\rho=0$ for horizontal strips unconditionally, since it applies to the concatenated cylinder for each fixed $q$. So the $k$-block degree-one threshold is $3/4$, independent of any Kloosterman bound.

*Proof.* Without additive-energy input, $\lVert g\rVert_\infty\le w(\mathbf b)$ is the only control on $g$. Hölder's inequality over $\mathbf b$, with $\lvert\mathcal W_2\rvert\le2B_0^2\Delta$, cancels $\Delta$ exactly as in (2.6) and leaves the $1/(2m)$-th power of the two-block quantity. Only the sign of its exponent matters. $\square$

So more blocks lower no threshold. Below $M=7$ (polynomials and rational functions) or $M=4$ (degree one), an effective argument must count only frequencies coming from cylinders of $F_M$, not all rationals in a box. That is the step behind the $\dim>1/2$ threshold of Queffélec–Ramaré and Jordan–Sahlsten, and behind spectral-gap methods (Dolgopyat type: Sahlsten–Stevens, Algom–Rodriguez Hertz–Wang, Baker–Banaji). None of these is available here with explicit rational constants. The computable cap $M=2$ remains **Open**.

### F1.8 Rational functions $R=P/Q$ (Target 3; Paper proof + Finite certificate)

*Transcendence.* If $P(x)$ is normal for every nonconstant $P\in\mathbb Q[X]$, then $x$ is transcendental: for algebraic $x$ with minimal polynomial $P_0$, $P_0(x)=0$ is not normal. In particular $Q(x)\ne0$ for every nonzero $Q\in\mathbb Q[X]$, so every $R(x)$, $R\in\mathbb Q(X)$, is defined at the numbers of F1.5(1)–(2).

*Poles do lie in $F_M$.* $R=1/(X^2+X-1)$ has its pole at $\phi^{-1}=[0;1,1,1,\dots]$, the fixed point of $T_{(1,1)}$. The script checks $(2+t)^2Q(T_{(1,1)}(t))=Q(t)$ exactly, so this pole lies in every all-ones cylinder and in $F_M$ for every $M$. Rational poles such as $1/2=[0;1,1]$ of $1/(2X-1)$ lie at cylinder endpoints. On a cylinder that meets a pole three things go wrong: $\sup\lvert R'\rvert=\infty$, $\lvert S_N(x;R)\rvert^2$ is discontinuous, and endpoint evaluation may divide by zero. So the global Lipschitz discretization of GF-46 Theorem 2.4 Step 3 and the global continuity used in its Step 4 both fail. The first version of this proposition ignored this, overlooked the blow-up of $\sup\lvert R'\rvert$ near poles in the decay proof, and wrongly included the degree-one caps (review CRITICAL-1).

The repair has two parts. Part (A) treats rational functions without poles on $[0,1]$ directly. Part (B) reduces every nonconstant $R$ to part (A) by localizing the test functions to pole-free cylinders, as in Track C's Theorem C5.B ([reciprocal-stoneham-and-algebras.md](reciprocal-stoneham-and-algebras.md), §5.2).

**Proposition F1.8(A) (pole-free rational functions; Paper proof).** Let $R=P/Q\in\mathbb Q(X)$ be nonconstant and non-affine, in lowest terms, with no zero of $Q$ on $[0,1]$. Let $(M,s,\rho)$ and $(\alpha,\beta,\theta)$ be as in C2 or C3. Then (2.4) holds with $R$ in place of $P$, with explicit computable rational $\bar C(R)$ and $\bar\xi_0(R)$ and with
$$\eta_R=\min\Big\{m_{\rm lin},\,2\alpha s,\,\frac{s\theta}{\max(1,\deg N)},\,\frac{m_A}2,\,\frac{m_B^{\rm tan}}4\Big\},\qquad N:=P'Q-PQ' .$$
If $R$ is affine, it is a degree-one polynomial and Theorem F1.4 with $r=1$ applies.

*Proof.* Sturm sequences certify that $Q$ has no zero on $[0,1]$. Adaptive bisection with a Lipschitz bound then gives a rational $c_Q>0$ with $\lvert Q\rvert\ge c_Q$ on $[0,1]$. Write $R'=N/Q^2$, $R''=N_2/Q^3$ and $R'''=N_3/Q^4$, with $N_2=N'Q-2NQ'$ and $N_3=N_2'Q-3N_2Q'$. Let $\lVert g\rVert$ be the sum of the absolute values of the coefficients of $g$, which bounds $\sup_{[0,1]}\lvert g\rvert$. Then
$$M_R:=\frac{\lVert N\rVert}{c_Q^2},\qquad L_R:=\frac{\lVert N_2\rVert}{c_Q^3},\qquad L_R^{(3)}:=\frac{\lVert N_3\rVert}{c_Q^4}$$
are rational upper bounds for $\sup_{[0,1]}\lvert R'\rvert$, $\sup_{[0,1]}\lvert R''\rvert$ and $\sup_{[0,1]}\lvert R'''\rvert$. They do not depend on $\xi$, so nothing blows up. Run GF-46 Theorem 2.3 with Steps 4′ and 5′ of F1.4 and the following substitutions.

- *Step 1 (critical points).* On $[0,1]$, $\lvert R'\rvert\ge\lvert N\rvert/\lVert Q\rVert^2$. If $\deg N\ge1$, write $N=n_*\prod_{i\le\deg N}(t-\tau_i)$. Then $\lvert R'(t)\rvert<\delta$ forces $\lvert t-\operatorname{Re}\tau_i\rvert<(\lVert Q\rVert^2\delta/\lvert n_*\rvert)^{1/\deg N}$ for some $i$. The excised mass is therefore at most $\deg N\cdot C_F\big(2(\lVert Q\rVert^2\delta/\lvert n_*\rvert)^{1/\deg N}\big)^s+4\deg N\cdot R_1^{-2s}$, which gives the term $s\theta/\deg N$ in $\eta_R$. If $N=n_0$ is constant, then $\lvert R'\rvert\ge\lvert n_0\rvert/\lVert Q\rVert^2$, and nothing is excised once $\delta\le\lvert n_0\rvert/\lVert Q\rVert^2$. This adds the threshold $X_6=\max(1,\lceil\lVert Q\rVert^2/\lvert n_0\rvert\rceil)^{\lceil1/\theta\rceil}$ to $\bar\xi_0(R)$.
- *Steps 2–3.* $M_P$ and $L_P$ become $M_R$ and $L_R$, so $E_{\rm lin}\le\pi(L_R+2M_R)\lvert\xi\rvert R_1^{-2}R_2^{-4}$ and $U=M_R\lvert\xi\rvert R_1^{-2}$.
- *Step 4′.* $\Delta'=L_R\lvert\xi\rvert R_1^{-4}$, $W_0$ carries $M_R^{1/2}$, and $S_2=4(M+1)B_0(L_R^{(3)}+L_R^2)\delta^{-2}$. The boundary points of $\{\xi R'\ge\delta\lvert\xi\rvert\}$ are roots of $N\mp\delta Q^2$. This polynomial is not identically zero, since $R'$ is not constant, and its degree is at most $D_R:=\max(\deg N,2\deg Q)$. So there are at most $r_R:=D_R+1$ components, and $r_R$ replaces $r$ in the window count $q/L'+r$ and in the factors $r+1$.
- *Step 5′.* The constants are those of F1.4 with these replacements. The exponents are unchanged, because $M_R$, $L_R$ and $L_R^{(3)}$ are constants. Every strict inequality of $(2.5^{\rm tan})$ therefore holds with the same margins. The tangent margins do not depend on $r\ge2$ (the script checks $r=2,3,7$), so C2 and C3 serve every $R$. $\square$

**Proposition F1.8(B) (all nonconstant $R\in\mathbb Q(X)$; Paper proof + Finite certificate).** Let $(M,s,\rho)$ be as in C2 (no external input) or C3 (Weil–Estermann). There is a Turing machine computing $x=[0;a_1,a_2,\dots]$ with all $a_n\le M$ and $q\lVert qx\rVert>1/(M+2)$ for all $q$, such that $R(x)$ is absolutely normal for **every** nonconstant $R\in\mathbb Q(X)$, including those with poles in $[0,1]\cap F_M$. So rational functions have the caps $11$ (no input, $q\lVert qx\rVert>1/13$) and $7$ (Weil–Estermann, $q\lVert qx\rVert>1/9$). The degree-one cap $4$ of F1.5(3) is **not** claimed for rational functions: at $s=39/50<4/5$ no tangent-strip system is feasible. The rectangle cap $13$ of F1.2 is superseded a fortiori, since $F_{11}\subset F_{13}$.

*Proof.* We follow the proof of GF-46 Theorem 2.4, localized as in Track C's Theorem C5.B.

- *Enumeration.* Enumerate computably all quadruples $e=(R_e,\mathbf a_e,b_e,h_e)$ with the following entries. $R_e=P_e/Q_e$ is nonconstant, in lowest terms. $\mathbf a_e$ is a block word, the empty word allowed, such that $Q_e$ has no zero on the closed rational interval $\overline{I_{\mathbf a_e}}$; this is decidable by Sturm sequences. Finally $b_e\ge2$ and $h_e\ge1$. Polynomials appear with the empty word, and $(X-S,\emptyset,b,h)$ is included as in GF-46.
- *Localized test functions.* $\varphi_{e,N}(x)=\mathbf 1_{I_{\mathbf a_e}}(x)\,\lvert S_N(x;e)\rvert^2$, with $S_N(x;e)=\frac1N\sum_{n<N}e(h_eb_e^nR_e(x))$.
- *Step 1 (moment bound).* Exact self-similarity $\mu|_{I_{\mathbf a}}=w(\mathbf a)(T_{\mathbf a})_*\mu$ (GF-46 Lemma 2.2(4)) gives $\int\varphi_{e,N}\,d\mu=w(\mathbf a_e)\int\lvert S_N(R_e\circ T_{\mathbf a_e})\rvert^2d\mu$. The map $T_{\mathbf a}(t)=(p_n+p_{n-1}t)/(q_n+q_{n-1}t)$ is Möbius. So $R_e\circ T_{\mathbf a_e}=\tilde P/\tilde Q$ with $\tilde Q(t)=(q_n+q_{n-1}t)^DQ_e(T_{\mathbf a_e}(t))$ and $D=\max(\deg P_e,\deg Q_e)$; it is nonconstant and has no pole on $[0,1]$. Proposition F1.8(A) applies to it (or F1.4 with $r=1$ if it is affine). Together with the DEL step of GF-46 this gives a rational $\bar K_e$ with $\int\varphi_{e,N}\,d\mu\le\bar K_e/N$.
- *Step 2* is unchanged: $J_e=\lfloor2^{e+3}\bar K_e\rfloor+1$, $\Psi=\sum_e\sum_{j\ge J_e}\varphi_{e,j^2}$ and $\int\Psi\,d\mu<\frac14$.
- *Step 3 (conditional expectations, with explicit cylinder alignment).* Fix a block cylinder $I_{\mathbf c}$ and a rational $\delta>0$. Truncation in $e$ and $j$ (budget $\delta/2$) is unchanged and fixes $E$, $J$ and $\mathcal F$. Put $M_e:=M_{R_e\circ T_{\mathbf a_e}}(q_n+q_{n-1})^2$, where $M_{R_e\circ T_{\mathbf a_e}}$ is the constant of F1.8(A). It bounds $\sup_{\overline{I_{\mathbf a_e}}}\lvert R_e'\rvert$, because $\lvert T_{\mathbf a}'(t)\rvert=(q_n+q_{n-1}t)^{-2}\ge(q_n+q_{n-1})^{-2}$. So on $\overline{I_{\mathbf a_e}}$ the function $\lvert S_{j^2}(\cdot;e)\rvert^2$ has the finite rational Lipschitz constant $\bar L_{e,j}=16h_eb_e^{j^2}M_e$. Choose the refinement depth $d$, in blocks, with
$$d\ \ge\ \max\Big(1,\ \max_{e\le E}\lvert\mathbf a_e\rvert-\lvert\mathbf c\rvert\Big)\qquad\text{and}\qquad\bar L_{\rm tot}(5/8)^{2(dL-1)}<\delta/6 .$$
Every sub-cylinder $\mathbf c\mathbf v$ is then at least as long as each $\mathbf a_e$, so exactly one of two cases occurs. In the first, $\mathbf c\mathbf v$ extends $\mathbf a_e$. Then $\overline{I_{\mathbf c\mathbf v}}\subseteq\overline{I_{\mathbf a_e}}$, where $R_e$ has no pole and the Lipschitz constant $\bar L_{e,j}$ is finite. The value $R_e(x_{\mathbf c\mathbf v})$ at a rational endpoint is an exactly computable rational. In the second case the two words are incomparable. The closed cylinders then share at most an endpoint, so $\varphi_{e,j^2}=0$ $\mu$-almost everywhere on $I_{\mathbf c\mathbf v}$, because $\mu$ has no atoms, and we use the value $0$. Either way the discretization error summed over $\mathcal F$ is $<\delta/6$, and no sub-cylinder meeting a pole of $R_e$ is ever evaluated. The truncation of $S$ and the rational trigonometric evaluation keep their budgets $\delta/6$. The selection rule is unchanged: $B_m=1-2^{-m-1}$, $\delta_m=2^{-m-4}$, with the G1-corrected weights of GF-54 E3.
- *Step 4 (two-stage limit).* $\Psi_T=\sum_{e\le T}\sum_{J_e\le j\le T}\varphi_{e,j^2}$ is continuous at every point that is not an endpoint of some $I_{\mathbf a_e}$ with $e\le T$. These endpoints are rational and the selected $x$ is irrational, so $\Psi_T(x)\le1$ for all $T$ and $\Psi(x)\le1$.
  - *Stage 1.* The quadruples with the empty word and polynomial $R_e$ show that every nonconstant $P(x)$ is normal, so $x$ is transcendental.
  - *Stage 2.* Let $R=P/Q$ be nonconstant. Then $Q(x)\ne0$, so the finitely many real zeros of $Q$ are at positive distance from $x$. The selected cylinders $I_m\ni x$ shrink to $x$, so some selected block cylinder $I_{\mathbf a}$ has $x$ in its interior and $\overline{I_{\mathbf a}}$ free of zeros of $Q$. The quadruple $(R,\mathbf a,b,h)$ is enumerated for every $b,h$, and $\mathbf 1_{I_{\mathbf a}}(x)=1$, so $S_N(x;R,b,h)\to0$. Weyl's criterion gives absolute normality of $R(x)$. $\square$

The review proposed a different repair: Frostman excision of pole neighbourhoods inside Step 3, and tracking the blow-up $M_R\ll\lvert\xi\rvert^{2(\deg Q)\theta'}$ through the decay proof. Localization makes both unnecessary, because every transported function is pole-free with $\xi$-independent constants.

*Finite certificate (script, section F1.F).*

- *Pole tests.* The functions are $1/(X^2+X-1)$, $1/(2X-1)$ and $(X^3-2X+1)/(5X^2-5X+1)$. They are tested against all words of length $2$ over $\{1,\dots,11\}$ and of length $4$ over $\{1,\dots,6\}$: $4251$ pairs. Two independent Sturm tests agree on every pair, one on the transported denominator over $[0,1]$ and one on $Q$ over the closed cylinder.
- *Which cylinders meet a pole.* Exactly the continued-fraction prefixes of the poles. For the third function, whose poles are $[0;1,2,1,1,\dots]$ and $[0;3,1,1,\dots]$, these are $(1,2)$, $(3,1)$, $(1,2,1,1)$ and $(3,1,1,1)$. The rational pole $1/2$ meets only the closed cylinder $(1,1)$, at its endpoint.
- *Transported constants.* For each of the $359$ pole-free length-$2$ cylinders the script computes the rational constants $(c_Q,M_R,L_R,L_R^{(3)})$ of $R\circ T_{\mathbf a}$. At $9$ rational points each, it checks exactly the transport identity $(R\circ T_{\mathbf a})'=R'(T_{\mathbf a})\,T_{\mathbf a}'$, the three majorants, and the Lipschitz transfer $\lvert R'\rvert\le M_e$ on $\overline{I_{\mathbf a}}$.
- *Alignment and examples.* The dichotomy of Step 3 (nested or interior-disjoint) is checked on $4096$ pairs of words. Constants are also computed for two functions with no pole on $[0,1]$, one of them the non-affine Möbius map $(2X+1)/(X+3)$.

Computability in principle is unchanged; in practice each $R$ adds its constants to $\bar\xi_0$, which is already astronomically large. *Coordination with Track C (C5).* Track C's Theorem C5.B proves the same localization for all algebraic functions in the rectangle regimes of GF-46/GF-54 ($M=100,14,8$). F1.8(B) specializes it to rational functions at the tangent-strip caps $11$ and $7$. Tangent strips need the third-derivative bound $L_R^{(3)}$, which Track C's admissibility data do not include; for rational functions it is finite after localization. Nothing here depends on Track C's output beyond this shared architecture.

---

## F2. Reciprocal spectra: base-$3$ $\delta_{1/2}$

### F2.0 Reduction lemma (Paper proof)

**Lemma F2.0.** $\delta_{1/2}\in\mathcal R_3$ if and only if there is an irrational $z\in M_3$ whose nearest integers $C_n=\operatorname{round}(3^nz)$ are odd for a set of $n$ of density one, and such that $2/z\in M_3$.

*Proof.* Put $z=2y$ and $x=1/y=2/z$. Since $\operatorname{dist}(t,\tfrac12\mathbb Z)=\min(\lVert t\rVert,\lVert t-\frac12\rVert)$ and $\lVert2t\rVert=2\operatorname{dist}(t,\tfrac12\mathbb Z)$, the convergence $\nu_N(y;3)\to\delta_{1/2}$ is equivalent to $z\in M_3$ with $3^ny$ near odd halves in density one, that is, $C_n$ odd. $\square$

If instead $1/z\in M_3$, as in GF-45 witnesses with $\alpha=1$, the parity condition is the whole difficulty. Within a run the parity is propagated ($C_{n+1}=3C_n$), and it can change only at run breaks.

### F2.1 Theorem: the isometric defect barrier (Paper proof + Finite certificate)

Call a periodic band operation $G\equiv1\pmod2$ **isometric** if all its reciprocal multipliers satisfy $S_j\in\{\pm1\}$. Then $\lVert S_jt-\frac12\rVert=\lVert t-\frac12\rVert$, because $-\frac12\equiv\frac12$. $\Phi_6/\Phi_3$ is isometric, with $S=(1,-1,1)$ of period $3$, $g=(1,-2,2,0,-2,2,0,\dots)$ and $T=(1,3,5,5,3,1)$.

**Theorem F2.1.** Let $y_0=A/(2\cdot3^a)$ with $A>0$ odd and $3\nmid A$. Let $y_k=y_{k-1}G_k(3^{-l_k})$ with isometric factors $G_k=N_k/D_k$, where $N_k,D_k\in\mathbb Z[u]$ have equal degree, constant term $1$ and leading coefficients prime to $3$. This holds for every factor $\Phi_m(\pm v)/\Phi_m(\mp v)$ of F2.3 and for products of such factors. Let $G_1$ have $S$-period $P_1$, and let $\varrho_1$ denote the proportion of $j\bmod P_1$ with $g^{(1)}_{j+1}\ne0$. Assume the band regime: $l_1\ge a+1$, $P_1l_1\mid l_2$, $l_{k-1}\mid l_k$ with $l_k>l_{k-1}$, $P_{y_{k-1}}\mid l_k$, and
$$\vartheta:=\sum_{k\ge2}\frac{(k-1)l_1}{l_k}<\varrho_1 .$$
Let $y=\lim y_k$ and $Y=\sup_k\lvert y_k\rvert$, and assume the **positivity hypothesis**
$$3^{l_1}>3^{a+2}\,Y,\qquad\text{equivalently}\qquad c_*:=3^{-a-1}-3Y3^{-l_1}>0 .$$
Then the set
$$\Big\{n:\ \big\lVert3^ny-\tfrac12\big\rVert\ge c_*\Big\}$$
has lower density at least $(\varrho_1-\vartheta)/(2l_1)>0$. In particular $\nu_N(1/x;3)\not\to\delta_{1/2}$ for $x=1/y$. Indeed, the closed set $\{t:\lVert t-\frac12\rVert\ge c_*\}$ has $\delta_{1/2}$-measure $0$, but the $\liminf$ of its $\nu_N$-measure is at least $(\varrho_1-\vartheta)/(2l_1)>0$. Weak convergence to $\delta_{1/2}$ would force the $\limsup$ to be $0$ on this closed set (portmanteau theorem). For $G_k=\Phi_6/\Phi_3$ with $l_k\ge6l_{k-1}$ one has $\varrho_1=\frac23$ and $\vartheta\le\frac6{25}$. Also $Y=y_0$, because each factor $G_k(3^{-l_k})$ lies in $(0,1)$. The hypothesis then reads $3^{l_1}>3^{a+2}y_0$, and the density is at least $16/(75\,l_1)$.

*Why the positivity hypothesis is needed (review MAJOR-1).* Without it the distance bound can be vacuous, and then the corollary does not follow. For $y_0=5/2$, $l_1=2$ and $l_k=2\cdot6^{k-1}$, every other hypothesis holds, but $c_*=\frac13-\frac{15}2\cdot\frac19=-\frac12$. The certified schedule $y_0=5/2$, $l_1=8$ has $3^8=6561>22.5$, so the instances below are unaffected.

*Proof.* (i) *Exact band identity* (GF-54 E1.2(a), mod $1$). For $n=jl_k+m$ with $m\ge a$, $3^ny_k\equiv S^{(k)}_j3^ny_{k-1}+R_k(n)$, where $R_k(n)=\sum_{i>j}g^{(k)}_i3^{m-(i-j)l_k}y_{k-1}$. Since $\lvert g_i\rvert\le2$, $\lvert R_k(n)\rvert\le3Y3^{-d_k(n)}$ with $d_k(n)=l_k-(n\bmod l_k)$. The condition $m\ge a$ holds at every stage $k$ for the residues used below. First, with $d=\deg N_k=\deg D_k$, the integer $3^{l_kd}N_k(3^{-l_k})$ is congruent mod $3$ to the leading coefficient of $N_k$, and likewise for $D_k$; with equal degrees, $G_k(3^{-l_k})=N_k^*/D_k^*$ with integers $N_k^*,D_k^*$ prime to $3$. So $v_3(\operatorname{den}y_k)=a$ for all $k$, and the base-$3$ preperiod stays $a$. Second, survivors have $n\equiv-1\pmod{l_1}$ and $l_1\mid l_k$, so $n\bmod l_k\ge l_1-1\ge a$.

(ii) *Step-one defects.* Take $n\equiv-1\pmod{l_1}$ with $j_1=\lfloor n/l_1\rfloor$ in the good classes. Then $R_1(n)=\pm2y_03^{-1}+E$ with $\lvert E\rvert\le y_03^{-l_1}$. Here $2y_0/3=A/3^{a+1}$ has $\lVert A/3^{a+1}\rVert\ge3^{-a-1}$, and since $\{3^ny_0\}=\frac12$, we get $\lVert3^ny_1-\frac12\rVert=\lVert R_1(n)\rVert$.

(iii) *Isometry.* By (i), $\lVert3^ny_k-\frac12\rVert\ge\lVert3^ny_{k-1}-\frac12\rVert-\lvert R_k(n)\rvert$.

(iv) *Survivors.* Require $d_k(n)\ge(k-1)l_1+1$ for every $k\ge2$. Among residues mod $l_k$ that are $\equiv-1\pmod{l_1}$ and in good classes ($\varrho_1l_k/l_1$ of them), at most $k-1$ fail this. So survivors have density at least $(\varrho_1-\vartheta)/l_1$. On survivors, $\sum_{k\ge2}\lvert R_k\rvert\le\frac32Y3^{-l_1}$, so $\lVert3^ny-\frac12\rVert\ge3^{-a-1}-3Y3^{-l_1}=c_*$, passing to the limit in $k$ pointwise. By the positivity hypothesis $c_*>0$, so this is a genuine defect.

(v) *Lower density.* For $N\in[l_K,l_{K+1})$, the conditions with $k\le K$ are periodic mod $l_K$, and $\lfloor N/l_K\rfloor l_K\ge N/2$. The condition at $k=K+1$ removes at most $K$ points. For $k\ge K+2$ and $n<l_{K+1}\le l_k/2$ we have $d_k(n)\ge l_k/2$, and $l_k/2\ge(k-1)l_1+1$ for all large $k$ because $(k-1)l_1/l_k\to0$ (the series $\vartheta$ converges). So these conditions hold automatically once $K$ is large. $\square$

*Finite certificate (script).* The script makes the following exact checks:

- the band identity at 180 random positions for $k=1,2,3$, with $R_k(n)$ summed in closed form using the period $3$ of $g$;
- for $y_0=5/2$ ($a=0$; schedule $8,48,288,1728,10368$) and $K=3,4$, every survivor $n<l_{K+1}$ satisfies $\lVert3^ny_K-\frac12\rVert\ge\frac13-7.5\cdot3^{-8}=0.332190\ldots>0$. There are $137$ and $822$ survivors, with density $0.07928\ge32/600-K/l_{K+1}$;
- a second instance with $a=2$: $y_0=7/18$, schedule $4,24,144,864$, and $3^4=81>81\cdot\frac7{18}$. For $K=2,3$ the $23$ and $137$ survivors satisfy $\lVert3^ny_K-\frac12\rVert\ge\frac1{27}-\frac76\cdot3^{-4}=0.022633\ldots>0$, with densities $0.15972$ and $0.15856$;
- in both instances, $y_k$ decreases (so $Y=y_0$), $v_3(\operatorname{den}y_k)=a$ for every computed $k$, every survivor has $n\bmod l_k\ge a$ for all $k\le K$, and the positivity hypothesis holds;
- the equivalence $c_*>0\iff3^{l_1}>3^{a+2}Y$ on $160$ triples $(A,a,l_1)$, and the review's vacuous case $c_*=-\frac12$.

### F2.2 Exact data, and the $x$ side

**Exact identity (Paper proof).** In the band regime,
$$3^nx_K\equiv\Big(\prod_{k\le K}T^{(k)}_{j_k(n)}\Big)3^nx_0+E_K(n),\qquad E_K(n)=\sum_kR^x_k(n)\prod_{k<k'\le K}T^{(k')}_{j_{k'}(n)}\pmod 1 .$$
Since $T\in\{1,3,5\}$, tracking errors are multiplied by about $15^{1/3}$ per step. The near-zero cloud created by the bands with $T_j=5$ therefore spreads out after $K-k\approx1.2\,d$ further steps.

**Exact cycle data ($x_0=2/5$, $y_0=5/2$, $l_k=8\cdot6^{k-1}$; finite statements only).**

| $k$ | $l_k$ | $M(x_k)$ | share with $\lVert3^nx_k\rVert\ge\frac1{10}$ | mean $\lVert3^ny_k-\frac12\rVert$ | share $\ge\frac1{10}$ |
|---|---|---|---|---|---|
| 1 | 8 | 0.197501 | 0.66666 | 0.087959 | 0.25000 |
| 2 | 48 | 0.159026 | 0.52777 | 0.102617 | 0.29166 |
| 3 | 288 | 0.140055 | 0.45833 | 0.105060 | 0.29861 |
| 4 | 1728 | 0.130910 | 0.42824 | 0.105467 | 0.29976 |
| 5 | 10368 | 0.128352 | 0.42322 | 0.105535 | 0.29996 |

The reciprocal side stalls, as Theorem F2.1 requires. Exploratory runs with first scale $l_1=12$ and $30$, made while preparing this note and not reproduced by the script, gave shares near $0.20\approx2.4/12$ and $0.080\approx2.4/30$, so the stall level seems to scale like $1/l_1$. The $x$-side decrements roughly halve at each step. *Heuristic* (Monte Carlo through the exact identity, seeded, $6000$ samples; it reproduces the exact values for $k\le5$ to within sampling error): $M(x_K)$ reaches its minimum near $K=5$ ($\approx0.13$) and then **increases**, to $0.1795$ at $K=12$, toward the Lebesgue mean $1/4$. So the brief's question "does $M(x_k)\to0$?" has the answer that, for this schedule, it appears not, and the rigorous obstruction holds on the reciprocal side anyway.

### F2.3 Classification of the E1.3A(2) family (Finite certificate)

The family has odd $m\le15$, $r\le3$, one or two components, and **798** factors in total (as in GF-54). Each satisfies $G\equiv1\pmod2$, and each flagged factor is checked over a full period of $S$, which divides $\operatorname{lcm}(2^{r_i}m_i)$:

- **30 isometric factors.** These are all $18$ single components $\Phi_m(-v)/\Phi_m(v)$ with $v=u^{2^{r-1}}$ (this includes $\Phi_6/\Phi_3$ and $\Phi_{2m}/\Phi_m$ for every odd $m\le13$), and $12$ products, for example $\Phi_6\Phi_{18}/(\Phi_3\Phi_9)$. Theorem F2.1 covers every schedule of isometric factors, subject to its hypotheses.
- **18 signed-power-of-$3$ factors**, with all $S_j\in\pm3^{\mathbb N}$ and some $\lvert S_j\rvert=3$. An example is $\Phi_{15}/\Phi_{30}$, with $S_j\in\{1,-1,3\}$ (period $30$) and $T_j\in\{-7,-5,-1,1,3,5\}$ (period $15$). The values $-3$ and $7$ never occur. The script checks both periods and both attained sets exactly on the first $60$ terms. With signs allowed, the GF-54 question (is there a factor with every $S_j$ a power of $3$?) is trivially answered by $\Phi_6/\Phi_3$, since $\pm1=\pm3^0$. These $18$ factors answer it positively in the non-trivial signed form, with every $S_j\in\pm3^{\mathbb N}$ and some $\lvert S_j\rvert\ge3$. The unsigned variant stays **Open** in this family.

These factors are *repair-capable*: $3\big(\tfrac12\pm\tfrac13\big)\equiv\tfrac12$, so a band with $S_j=3$ erases exact triadic defects. The same bands amplify non-triadic tracking errors by $3$, so whether a mixed schedule realizes $\delta_{1/2}$ is **Open**. Conjecture E1.C ($\delta_{1/2}\notin\mathcal R_3$) is unresolved. What is now proved is that its band-construction route needs non-isometric, repair-capable factors.

### F2.4 Other reciprocal items

These are recorded without new theorems.

- *Simultaneous radices.* $M_b=M_{b^k}$, and each fixed $k$ is handled by GF-54 E1.5. A single witness for all $k$ stays **Open**: the early period factors persist.
- *One-sided atoms.* The split $\alpha^\pm$ stays **Open**. The union of the two adjacent cylinders is exact (GF-54 E1.4).
- *Rates.* The heuristic rate $(\log\log N)^{-(1-\alpha)}$ of GF-54 is not improved.
- *Badly approximable witnesses.* $M_b\cap\mathrm{Bad}\ne\emptyset$ by Shallit–Kmošek (External input). A badly approximable GF-45 witness with law $\mu_\alpha$, $0<\alpha<1$, stays **Open**.

---

## F3. Euler's square and the theta cube

### F3.1 $E_2^2$ (`BC-29`): the $\beta$-sieve route

**What GF-53 needs (D1.3(b), D1.5).** GF-53 needs an upper-bound sieve of dimension $\kappa=3/4$ with weights $\lvert\lambda_d\rvert\le1$, with $F(s)=As^{-\kappa}$ at $s=1$, and with remainder controlled at level $X^{1/2}$ by GF-43's estimate (1). Then the lower frequency is $A_{\rm Sel}/(3\pi A)$ with $A_{\rm Sel}=2^{3/4}e^{3\gamma/4}\Gamma(7/4)=2.3830258\ldots$.

**Hypothesis audit.** We check the hypotheses one at a time.

1. *Remainder.* The Rosser–Iwaniec $\beta$-sieve has weights $\lambda^\pm_d=\mu(d)\mathbf 1_{\mathcal D^\pm}(d)\in\{0,\pm1\}$. Its remainder is $R^\pm=\sum_{d\in\mathcal D^\pm}\lvert r_d\rvert\le\sum_{d<D,\,d\mid P(z)}\lvert r_d\rvert$: linear in $r_d$, with no well-factorable or bilinear structure. GF-43's estimate (1) bounds even $\sum3^{\omega(d)}\lvert r_d\rvert$ at level $X^{1/2-\varepsilon}$ unconditionally, which covers this weaker sum. Well-factorable (bilinear) remainders, as in Iwaniec 1980b for the linear sieve, are needed only to go **beyond** level $X^{1/2}$. That is the separate level hypothesis D1.5(1), not part of the $\beta$-sieve route. **No bilinear-remainder input is missing.**
2. *Density hypothesis.* The condition $\Omega(\kappa)$ with $\kappa=3/4$ holds by Mertens' theorem in progressions mod $12$, since three of the four reduced classes are sifted.
3. *Sifting range.* The bound is used at $s=1\le\beta_{3/4}+1$, inside the range where $F(s)=As^{-\kappa}$.
4. *The theorem itself (H1).* The $\beta$-sieve for dimension $\kappa\in(1/2,1)$ is stated in Iwaniec, *Acta Arith.* 36 (1980), and in Friedlander–Iwaniec, *Opera de Cribro*, Ch. 11. The defining system is $s^\kappa F(s)=A$ for $0<s\le\beta+1$; $f(s)=0$ for $0<s\le\beta$; $(s^\kappa F)'=\kappa s^{\kappa-1}f(s-1)$ for $s>\beta+1$; $(s^\kappa f)'=\kappa s^{\kappa-1}F(s-1)$ for $s>\beta$; and the boundary condition
$$F(s)=1+O(e^{-s}),\qquad f(s)=1+O(e^{-s})\qquad(s\to\infty).$$
Lemma F3.1 uses only the consequence $F,f\to1$ with $F(s)-f(s)=o(s^{-2\kappa})$. The weaker condition $F,f\to1$, which the first version of this item stated, does not determine $\beta$ (review MAJOR-2). The review integrated the system numerically at $\kappa=1$, $\beta=5/2$ and found $F,f\to1$ with $s^2(F-f)(s)\to C\approx2.4\ne0$; this computation is not reproduced by the script. The script proves the matching algebraic fact exactly: at $\kappa=1$ the defect of the $\beta$-equation of Lemma F3.1 equals $A(\beta-2)$ for every $\beta>1$, so it vanishes only at $\beta=2$. At $\beta=5/2$ this gives $A/2\approx2.32$, consistent with the review's $C$. **This exact statement was not re-read here:** both primary sources returned HTTP 403 in this session. It is recalled, not verified.
5. *The constant (H2′).* We need $A_{3/4}<A_{\rm Sel}$, a margin of $7.6\%$.

**Lemma F3.1 (adjoint characterization; Paper proof, given the system in item 4 including its boundary condition).** Let
$$p_\kappa(s)=\int_0^\infty e^{-sx-\kappa\,\mathrm{Ein}(x)}\,dx,\qquad q_\kappa(s)=s^{2\kappa-1}+\frac{1}{\Gamma(1-2\kappa)}\int_0^\infty e^{-sx}x^{-2\kappa}\big(e^{\kappa\,\mathrm{Ein}(x)}-1\big)\,dx\quad(\tfrac12<\kappa<1),$$
with $\mathrm{Ein}(x)=\int_0^x(1-e^{-t})t^{-1}dt$, and $q_{1/2}=1$, $q_1(s)=s-1$. These solve $(sp)'=\kappa p(s)-\kappa p(s+1)$ and $(sq)'=\kappa q(s)+\kappa q(s+1)$. The second equation is first proved for $\kappa<0$, where the unnormalized integral $\int_0^\infty e^{-sx}x^{-2\kappa}e^{\kappa\mathrm{Ein}(x)}dx$ converges and the boundary term at $x=0$ in the integration by parts vanishes. It extends by analytic continuation in $\kappa$, since the normalized form above is analytic for $\operatorname{Re}\kappa<1$. Put
$$I(t)=\kappa\int_\beta^tu^{\kappa-1}(u-1)^{-\kappa}du,\qquad\Psi_0(t)=t^{-\kappa}(1-I(t)),\qquad\Phi_0(t)=t^{-\kappa}(1+I(t)),$$
so that $F-f=A\Psi_0$ and $F+f=A\Phi_0$ on $[\beta,\beta+1]$. Then $\beta=\beta_\kappa$ is a root of
$$(\beta+1)q_\kappa(\beta+1)\Psi_0(\beta+1)=\kappa\int_\beta^{\beta+1}q_\kappa(t+1)\Psi_0(t)\,dt,$$
and $A=A_\kappa$ is then given by
$$A\Big[(\beta+1)p_\kappa(\beta+1)\Phi_0(\beta+1)+\kappa\int_\beta^{\beta+1}p_\kappa(t+1)\Phi_0(t)\,dt\Big]=2 .$$

*Proof.* The unnormalized functions $\Phi=F+f$ and $\Psi=F-f$ satisfy $(s^\kappa u)'=\pm\kappa s^{\kappa-1}u(s-1)$ for $s>\beta+1$. The pairings $\langle u,p\rangle(s)=sp(s)u(s)+\kappa\int_{s-1}^sp(t+1)u(t)dt$ and $\langle u,q\rangle(s)=sq(s)u(s)-\kappa\int_{s-1}^sq(t+1)u(t)dt$ have zero derivative there. As $s\to\infty$, $sp(s)\to1$ and $\Phi\to2$, so $\langle\Phi,p\rangle=2$. Also $q_\kappa(s)\sim s^{2\kappa-1}$, so the boundary condition $\Psi=o(s^{-2\kappa})$ gives $sq(s)\Psi(s)\to0$ and $\int_{s-1}^sq(t+1)\Psi(t)dt\to0$. Hence $\langle\Psi,q\rangle=0$. Evaluate both pairings at $s=\beta+1$, where $F=At^{-\kappa}$ and $f=At^{-\kappa}I(t)$ on $[\beta,\beta+1]$, and divide by $A$. $\square$

That the root $\beta_{3/4}$ is unique in the relevant range is part of (H2′) below; it is only checked numerically here.

*Exact checks (script).* The first version of this paragraph rested on literal self-equalities in the script (review Minor-6); these are replaced by the following computations.

- *Adjoint equations.* The equations for $q_1(s)=s-1$ and $q_{1/2}=1$ are checked by exact polynomial arithmetic, and $q_1$ is checked not to solve the $p$-equation.
- *$\kappa=1$, every $\beta$.* Here $I(t)=\ln(t-1)-\ln(\beta-1)$. The script computes both sides of the $\beta$-equation in the formal basis $(1,\ln\beta,\ln(\beta-1))$, using the antiderivative $2u-u\ln u$ of $1-\ln u$, whose derivative it verifies symbolically. The defect equals $\beta-2$, times $A$, for each $\beta\in\{3/2,2,5/2,3,4\}$. At $\beta=2$ this is the identity $2A(1-\ln2)=A(2-2\ln2)$, and $A=2e^\gamma$ is the known value.
- *$\kappa=\frac12$, $\beta=1$.* The substitution $t=\cosh^2v$ turns $I(t)=\ln(\sqrt t+\sqrt{t-1})$ into $v$ and $t^{-1/2}dt$ into $2\sinh v\,dv$. The script verifies symbolically that $(2-v)e^v-ve^{-v}$ is an antiderivative of $(1-v)(e^v-e^{-v})$. With $w_1=\ln(1+\sqrt2)$ it checks $e^{w_1}e^{-w_1}=1$, $\cosh w_1=\sqrt2$ and $\sinh w_1=1$ in $\mathbb Q(\sqrt2)$. It then evaluates both sides to $A\sqrt2(1-w_1)$; the known value is $A=2\sqrt{e^\gamma/\pi}$.

*Float evaluation (`[finite]`, not a certificate).* Quadrature of Lemma F3.1 gives $\beta_{3/4}=1.3981115$ and $A_{3/4}=2.2020138$. The quadrature uses Simpson's rule, the substitution $x=u^{1/(2(1-\kappa))}$ in $q_\kappa$, which makes the integrand regular for every $\kappa\in(\frac12,1)$, and a Richardson-extrapolated trapezoid for $I$. These values agree to all printed digits with the review's independent high-resolution values $1.398111529$ and $2.202013838$. The same code gives $\kappa=1$: $(2.0000000,\ 3.5621448)$ against $2e^\gamma=3.5621448$, and $\kappa=\frac12$: $A=1.5059401$ against $1.5058990$. The latter error comes from the $\sqrt{t-1}$ endpoint. The first version hard-coded the $\kappa=3/4$ integrand and used an uncorrected trapezoid labelled "Richardson-corrected", giving $1.3981124$ and $2.2020143$ (review Minor-6). The values agree with the independent delay-differential solver of GF-53 ($1.3981$, $2.2020$). Implied bound: $A_{\rm Sel}/(3\pi A_{3/4})=0.11483$.

**Verdict (rigorous diagnosis).** The improvement over $1/(3\pi)$ is **not** blocked by any arithmetic input: no bilinear remainder, no level beyond $X^{1/2}$ and no GRH is needed. It is **Conditional** exactly on two non-arithmetic items. The first is (H1), a primary-source check that the published $\beta$-sieve theorem covers $\kappa=3/4$ with the system above. The second is (H2′), an interval-arithmetic enclosure of $(\beta_{3/4},A_{3/4})$ through Lemma F3.1 showing $A_{3/4}<2.3830$ (current value $2.2020$, uniqueness of the root included). Once both are done, the bound $\liminf f_{0^L},f_{1^L}\ge0.1148$ for `BC-29` becomes a Paper proof with External input. Until then nothing changes. Even a perfect sieve leaves class $\mathfrak B$ capped at $1/(4\kappa_2)$ (GF-53 D1.3), so simple normality is out of reach of this route.

### F3.2 $\Theta_3(1/2)^3$ (`BC-35`): the class-number representation

By Gauss–Hurwitz, $r_3(n)=12(H(4n)-2H(n))$ with $H(0)=-1/12$ (External input). Hence
$$\Theta_3(1/2)^3=12\big(\mathcal H_4(1/2)-2\mathcal H(1/2)\big),\qquad\mathcal H(q)=\sum_{n\ge0}H(n)q^n,\quad\mathcal H_4(q)=\sum_{n\ge0}H(4n)q^n .$$
Here $\mathcal H$ is Zagier's mock modular form of weight $3/2$. The script verifies Gauss–Hurwitz and $r_3(4n)=r_3(n)$ exactly for $1\le n\le400$, with $H$ computed from reduced forms with weights $1/2$ and $1/3$.

*Representation inertness (Paper proof, Objective 4).* Any expression of $\Theta_3(1/2)^3$ as a finite $\mathbb Z[1/2]$-combination of series $\sum c(n)2^{-n}$, whose coefficients are fixed finite linear combinations of values $r_3(n')$, determines and is determined by $(r_3(n))$ up to such recombination. This covers the recombined Gauss–Hurwitz identity $r_3(n)=12(H(4n)-2H(n))$, the $4$-adic tower $r_3(4n)=r_3(n)$, and $8q^3\psi(q^8)^3$. It does **not** cover $\mathcal H(1/2)$ or $\mathcal H_4(1/2)$ separately (review Minor-7). For $n\equiv7\pmod8$, $r_3(4^an)=0$ for all $a$ but $H(n)>0$, and these terms cancel only in the combination $H(4n)-2H(n)$. The script checks $r_3(n)=0<H(n)$ and $H(4n)=2H(n)$ for the $50$ values $n\equiv7\pmod8$ with $n\le400$. So the statement says nothing about the two class-number series individually. Within its scope, GF-53 D3.2 applies verbatim: Legendre, $2$-adic, scaling and size data are compatible with every value in an interval. Such representations cannot by themselves decide binary digit frequencies. A different input would be needed. One candidate is an effective irrationality measure $\mu(\Theta_3(1/2)^3)<\infty$, which by CC-50 gives runs at most $(\mu-1+\varepsilon)N$ and so $\gg\log N$ transitions. We did not locate a published effective measure for this number, so no digit consequence is claimed. Status: **Open**.

---

## F4. Partition constants and the equality-boundary cube

### F4.1 Theorem: shape transposition for $P_b$ (Paper proof + External input)

*Quoted statement* (read from arXiv:1412.4115v1 HTML, Theorem 2; the PDF was not decoded). Let $E_q(t)=\sum_kt^k/(q;q)_k=\prod_{k\ge0}(1-q^kt)^{-1}$, with $q=1/d$, $\lvert d\rvert\ge2$, and $t=u/v$, $0<\lvert t\rvert<1$. Then $\lvert E_q(t)-d^s/N\rvert\ge C_2(2\lvert N\rvert)^{-(2+1/(3+2\sqrt3)+\varepsilon_2)}$ for $s\in\mathbb Z^+$ and $\lvert N\rvert\ge82836$, with an effective $C_2$ and $\varepsilon_2\to0$.

**Theorem F4.1.**

1. For $t=q=1/d$, $E_q(q)=1/(q;q)_\infty=P_d$, the partition constant. The script checks the identity $\sum_kq^k/(q;q)_k=\sum p(n)q^n$ exactly to degree $80$. So the theorem bounds $\lvert P_d-d^s/N\rvert$, with the power of $d$ in the **numerator**.
2. A run of length $L$ of a digit $c$ after position $n$ in base $b$ is equivalent to $\lvert P_b-A/((b-1)b^n)\rvert\le b^{-n-L}$, with the power of $b$ in the **denominator** (exact lemma, checked on 300 random strings).
3. Since $\lvert E_d-N/d^s\rvert\asymp\lvert P_d-d^s/N\rvert$, the LLM theorem controls the runs of $E_d$, not of $P_d$. The digits of $E_d$ are already explicit by the pentagonal theorem.

Hence the LLM restricted-shape exponent **gives no sharpening** of the $P_2$ run bound $\frac43N$ of GF-55. The suggestion in GF-55 §10, Question 3 ("for $b=2$ the shape is exactly $2^N/A$") conflates $E_b$ with $E_q(q)=P_b$. It is an open-question remark, not a theorem, so no registry statement is affected. Its correction is recorded here for the next registry or notes pass; per this track's constraints, no registry file was edited.

*What a $b$-adic variant would need.* This paragraph is a heuristic explanation, not a theorem. The needed statement is the transposed restricted bound $\lvert P_b-A/((b-1)b^n)\rvert\ge b^{-n(1+\lambda)}$ with $\lambda<\frac13$. By GF-55 Prop. 2.6, any bound $\lambda=o(1)$ is a $b$-adic Ridout property for $E_b$. In $q$-Padé forms, $d$-power content cancels against a $d$-power numerator, which is the source of the LLM gain. A $d$-power denominator gains only through $d$-adic valuations of combinations $Q_nA-P_n(b-1)b^n$, and no $q$-series analogue of the $p$-adic Subspace input of Ridout is known. **Open.**

### F4.2 $C_1(3)^3$: extended finite exclusion (Finite certificate)

With $X=C_1(3)^3=\sum_mc_m4^{-m}$, where $c_m=\sum_{i^3+j^3+k^3=m}3^{-v_3(ijk)}$ over ordered triples, the GF-55 test reads as follows. If $X=u/v$, then $T_M=4^MX-R_M\ge1/(v3^{e_M})$. Using $c_m\le m$ for the tail, the script certifies:

- GF-55's shift $M=3331$ (gap to $3377$, $e_M=6$) is reproduced: exclusion $v\le6.636\times10^{24}$;
- the best shift up to $M=60000$ is $M=48229$, with next support point $48296$ (gap $67$) and $e_M=7$. **$C_1(3)^3\ne u/v$ for every integer $1\le v\le9.715\times10^{36}$.**

This is a finite statement only. Irrationality of $C_1(3)^3$ stays **Open**. The exact barrier of GF-55 Thm 3.5 is unchanged: denominator-only and low-residue proofs need gap exponent $1$ in $\log M$ against Ghidelli's $\frac12$. The observed gap $67\approx6.2\log M$ is consistent with any exponent (finite measurement). The residue-boosted phase condition on Ghidelli's gaps (GF-46 Thm 1.3(3)) remains the live route. Its required input is joint control of the gap length, the depth $e_M\le s\log_3M$ and the numerator $A_M\bmod3^{e_M}$. We found no new handle on it.

---

## Reproduction and certificate counts

```sh
python -B scripts/phase27_constructive_modular.py
```

On Windows (Python 3.13, run directly, no WSL), the script exits **0** in about **9.5 s** (internal timer $9.0$–$9.5$ s). Last run's counts:

| Section | `[exact]` | `[encl]` | Content |
|---|---|---|---|
| F1.A | 6 202 | 0 | thresholds (collapse, infeasibility and feasibility on 100 values of $\rho$ in 3 geometries), 400 random exponent identities, Hölder invariance |
| F1.B | 0 | 18 | directed-rounding $\ln/\exp$ self-tests |
| F1.C | 22 128 | 2 569 | 9 eigenfunction certificates C1–C3, C6, B1–B3, B5, B6: the range $1/2\le s<1$, grid inequalities, positivity, $\Sigma>1$ at the stated $L$ and minimality of $L$ |
| F1.D | 32 | 0 | strict parameter systems and $\eta$: rectangle for $r=1,2,3,7$; tangent for $r=2,3,7$ plus the degree-one bijection system; C6 margins |
| F1.E | 960 | 0 | 240 slanted strips against both majorants; Lemma F1.3(c) on 120 horizontal and 120 complete strips |
| F1.F | 18 411 | 0 | rational functions: 4 251 pole tests, 359 transported pole-free cylinders (constants, transport identity, majorants, Lipschitz transfer), 4 096 alignment pairs, 2 pole-free examples |
| F2 | 3 475 | 0 | multiplier patterns ($S$ and $T$ of $\Phi_{15}/\Phi_{30}$ included); exact cycle data to $k=5$; 180 band identities; 1 119 survivors in two instances (band regime and defect inequality); positivity hypothesis (160 equivalences and the review's counterexample); classification of 798 factors |
| F3 | 866 | 0 | adjoint equations; the $\kappa=1$ $\beta$-family; the $\kappa=\frac12$ identity; Gauss–Hurwitz and $r_3(4n)=r_3(n)$ for $n\le400$; 50 cancellations at $n\equiv7\pmod8$ |
| F4 | 304 | 0 | $E_q(q)$ series identity; 300 run-shape checks; $C_1(3)^3$ exclusion |
| AST | 1 | 0 | zero-float self-check |
| **Total** | **52 379** | **2 587** | **54 966 assertions** |

Section F1.0 prints the float dimension table and asserts nothing.

**AST zero-float cleanliness.** The script parses itself and checks the 70 functions outside the `_float_` zone, which contain all 107 `EX`/`EN` call sites. Its printed line is `70 exact-zone functions scanned, 107 EX/EN call sites: no float literal, float(), math.* (except gcd) or '/' outside qdiv`. These functions contain no float or complex literal, no `float()` or `complex()` call, no `math.*` other than `gcd`, and no true division `/` outside the Fraction helper `qdiv`. None of their 81 power expressions (`**` and `pow`) has a negative or non-integer literal exponent; 3-argument `pow` is modular. Floats appear only in five functions:

- `_float_cheb_eig`: candidate coefficients, rounded to integers before checking;
- `_float_dimH`: the F1.0 dimension table, `[finite]`;
- `_float_mc_xside`: `[heuristic]`;
- `_float_Ein` and `_float_beta_sieve`: `[finite]`.

Decimals printed for exact quantities are rendered from Fractions by integer arithmetic. Two guards make the primitives self-checking. `certify` asserts Lemma F1.1's hypothesis $1/2\le s<1$. `exp_neg` raises an error unless the reduced argument meets the tail-bound condition $2r\le n$ before it truncates the series.

## External inputs ledger

| Input | Used for | Status here |
|---|---|---|
| Weil (1948), Estermann (1961) | Lemma F1.3(b); cap $7$ for polynomials and rational functions (F1.5(2), F1.8(B)) | External input |
| GF-46 Lemmas 2.1–2.2, Theorems 2.3–2.4; GF-54 E2.1 and E3 | Frameworks modified in F1 | repository (Paper proof) |
| Track C, Theorem C5.B (this phase) | cylinder-localized architecture of F1.8(B) | repository (Paper proof) |
| Wall (1949) | normality of $ax+c$ from that of $x$ | classical |
| Gauss–Hurwitz $r_3=12(H(4n)-2H(n))$ | F3.2 | External input + Finite certificate |
| Rosser–Iwaniec $\beta$-sieve (Iwaniec 1980; Friedlander–Iwaniec 2010, Ch. 11) | F3.1 (H1) | **not re-read; Conditional** |
| Leinonen–Leinonen–Matala-aho (2016), Theorem 2 | F4.1, quoted from arXiv v1 HTML | External input (quoted) |
| Ghidelli (2020); Shallit (1979), Kmošek (1979) | comparison (F4.2); $M_b\cap$ Bad (F2.4) | External input |

## Required reporting elements

- **Labels.** Each result carries one label in the table of §0. Finite certificates (C1–C3, C6, B1–B3, B5, B6, the F1.F checks, F2 data, F4.2) prove only the finite statements stated. The theorems built on them are Paper proofs.
- **Finite versus asymptotic.** The cycle means and the Monte Carlo of F2.2, the float eigenvalues and dimensions of F1.0, and the float $\beta$-sieve constants of F3.1 are finite measurements. They support no limiting claim.
- **Conditional results.** The Euler-square improvement (F3.1) is Conditional on (H1) and (H2′) and changes no benchmark.
- **Benchmarks.** No status of `BC-01`…`BC-50` changes. `BC-29` and `BC-35` remain as recorded.
- **Review.** This note was revised after an independent cross-provider adversarial review, [track-f-review.md](reviews/track-f-review.md). Its verdict was `REPAIR REQUIRED`, with 2 Critical, 2 Major and 8 Minor findings. Every finding is addressed (see the revision log below). The degree-one bijection count, the parameters of C6 and the barrier exponent $3/4$ were found by that review. **Cross-model review is not independent human peer review.**
- **Corrections recorded.**
  - $\dim_HF_{13}\approx0.944534$. The brief's $0.9498$ is not $\dim_HF_{13}$ and matches no $\dim_HF_M$ to four digits.
  - The GF-55 §10 Q3 shape conflation (F4.1).
  - From the review: the false degree-one barrier $M\le4$ of the first version (now $M=4$ is achieved and $M\le3$ is the barrier), the unjustified first version of F1.8, and the missing hypotheses in F2.1 and F3.1.

  None of these affects an existing registry statement.
- **Proposed registry text.** Identifiers are to be assigned by the orchestrator, and no registry file was edited.
  - *F1:* "Exact $M=13$ elementary cap ($\Sigma(13,10848,340009/360000)>1$); slanted-strip hyperbola lemma and tangent-strip Fourier decay with threshold $(4-\rho)/(5-2\rho)$; computable badly approximable numbers with $R(x)$ absolutely normal for every nonconstant $R\in\mathbb Q(X)$, caps $11$ (no input) and $7$ (Weil–Estermann); degree-one bijection count (threshold $3/4$, no input) and a computable badly approximable absolutely normal $x\in F_4$ ($\Sigma(4,90,39/50)>1$, $q\lVert qx\rVert>1/6$); optimal barriers $10/6$ (tangent), $12/7$ (rectangle) and $3$ (degree one); $k$-block invariance."
  - *F2:* "Isometric defect barrier for base-3 $\delta_{1/2}$; classification of the E1.3A(2) family."
  - *F4:* "LLM shape transposition; $C_1(3)^3$ exclusion to $9.715\times10^{36}$."

## Revision log (cross-provider review of the first version)

The findings are those of [track-f-review.md](reviews/track-f-review.md). The review is a cross-model review, not independent human peer review.

| Finding | Repair in this version |
|---|---|
| **CRITICAL-1** (F1.8) | The first version claimed global pole excision. It is replaced by F1.8(A), which treats pole-free $R$ with $\xi$-independent rational $M_R$, $L_R$ and $L_R^{(3)}$, and F1.8(B), which treats every nonconstant $R$ by cylinder-localized test functions as in Track C's C5.B. F1.8(B) has explicit depth alignment in Step 3 and a two-stage Step 4: polynomial normality, then transcendence, then $Q(x)\ne0$, then a pole-free cylinder. The scope is restricted to the caps $11$ and $7$; the degree-one cap $4$ is excluded. Script section F1.F is new. |
| **CRITICAL-2** (F1.4–F1.6, degree one) | The review's bijection $p\mapsto-\bar p$ gives the count $W_0+1$ (Lemma F1.3(c), F1.4 Step 4′), with $\rho=0$ and no input, and so the threshold $3/4$. New certificate C6, $\Sigma(4,90,39/50)>1$, with parameters $(13/50,1/8,0)$, gives the cap $M=4$ and $q\lVert qx\rVert>1/6$. New barrier B6, $\mathcal H^{3/4}(F_3)=0$, shows $M=4$ is optimal for the horizontal-strip architecture. C4, C5 and B4 are removed. The tangent-strip caps $11$ and $7$ and barriers $10$ and $6$ are unchanged. |
| **MAJOR-1** (F2.1) | Added $A>0$, the positivity hypothesis $3^{l_1}>3^{a+2}Y$, the portmanteau argument for the corollary, and the justification $v_3(\operatorname{den}y_k)=a$ and $n\bmod l_k\ge a$. The script checks these on a second instance ($a=2$), 160 equivalences and the review's counterexample. |
| **MAJOR-2** (F3.1) | Added the boundary condition $F,f=1+O(e^{-s})$, of which $F-f=o(s^{-2\kappa})$ is used, to item 4 and Lemma F3.1. Analytic continuation now starts from $\kappa<0$. The script proves exactly that the $\kappa=1$ defect is $A(\beta-2)$. `BC-29` stays Conditional on (H1) and (H2′). |
| Minor-1 | AST counts are now quoted from the script output: 70 functions, 107 call sites, 81 power expressions. |
| Minor-2 | Corrected the $\dim_HF_{14}$ prose. The dimension table is now printed by the script (F1.0). |
| Minor-3 | Defined $\operatorname{sinc}$. Step 4′ treats all components together and states $\delta\le1$. Step 5′ absorbs the fourth power of the logarithm with $\varepsilon=m_B^{\rm tan}/8$ and gives an explicit $K_B^{(0)}(P)$. |
| Minor-4 | Added the factor $2^{k-2}$ in F1.7. |
| Minor-5 | The attained set $T_j\in\{-7,-5,-1,1,3,5\}$ for $\Phi_{15}/\Phi_{30}$ is checked by the script. |
| Minor-6 | F3.1 notation is now $\Psi_0,\Phi_0$ versus $\Psi,\Phi$. Non-tautological exact checks replace the literal self-equalities. `_float_beta_sieve` has a general-$\kappa$ integrand and a real Richardson step. |
| Minor-7 | The scope of F3.2's inertness excludes $\mathcal H$ and $\mathcal H_4$ separately; the script checks the cancellation at $n\equiv7\pmod8$. |
| Minor-8 | Added the guards in `certify` ($1/2\le s<1$) and `exp_neg` (tail bound), and the AST checks for `**`/`pow` exponents and for complex literals and calls. |

## Open problems

1. **Computable cap below $7$ (polynomials and rational functions) or $4$ (degree one).** By Theorems F1.6–F1.7 this needs Cantor-aware frequency counting, that is, an effective Queffélec–Ramaré, Jordan–Sahlsten or Dolgopyat-type argument with explicit rational constants. In degree one, $M=3$ is excluded for the present architecture because $\dim_HF_3\approx0.7057<3/4$. The cap $M=2$ is open.
2. **Hyperbola points near smooth curves** with error $q^{\rho}$ *uniformly along the whole curve*. This would give the threshold $(3-\rho)/(2(2-\rho))$ for all degrees, hence polynomial caps $5$ (Weil) and $8$ (elementary). An $O(1)$ error, as in the degree-one bijection count, would give $3/4$ and the polynomial cap $4$.
3. **Conjecture E1.C in base 3.** Can repair-capable factors (F2.3) be scheduled to realize $\delta_{1/2}$? Is there an obstruction for all band operations, or a non-band construction via Lemma F2.0?
4. **(H1) and (H2′) for `BC-29`.** Check the primary source, and enclose $A_{3/4}$ by interval arithmetic through Lemma F3.1. This is the only remaining step to an unconditional $0.1148$.
5. **A transposed restricted-shape theorem** for $P_b$ (F4.1), or any $b$-adic Ridout property for $E_b$.
6. **Irrationality of $C_1(3)^3$** via residue-boosted phase control.

## References

- R. Kaufman, Continued fractions and Fourier transforms, *Mathematika* 27 (1980) 262–267.
- M. Queffélec, O. Ramaré, Analyse de Fourier des fractions continues à quotients restreints, *Enseign. Math.* 49 (2003) 335–356.
- T. Jordan, T. Sahlsten, Fourier transforms of Gibbs measures for the Gauss map, *Math. Ann.* 364 (2016).
- A. Weil, On some exponential sums, *Proc. Nat. Acad. Sci.* 34 (1948); T. Estermann, On Kloosterman's sum, *Mathematika* 8 (1961) 83–86.
- D. Wall, Normal numbers, PhD thesis, Berkeley (1949).
- H. Iwaniec, Rosser's sieve, *Acta Arith.* 36 (1980) 171–202; A new form of the error term in the linear sieve, *Acta Arith.* 37 (1980) 307–320.
- J. Friedlander, H. Iwaniec, *Opera de Cribro*, AMS Colloq. Publ. 57 (2010).
- L. Leinonen, M. Leinonen, T. Matala-aho, On approximation measures of $q$-exponential function, *Int. J. Number Theory* 12 (2016) 287–303; arXiv:1412.4115.
- D. Ghidelli, On rational approximation of a geometric sum of cubes, arXiv:1910.05076; *J. London Math. Soc.* (2020).
- D. Zagier, Nombres de classes et formes modulaires de poids 3/2, *C. R. Acad. Sci. Paris* 281 (1975).
- Repository: GF-43, GF-45, GF-46, GF-53, GF-54, GF-55; CC-50.
