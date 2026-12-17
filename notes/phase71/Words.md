# When do overlapping word tests detect a rationally shifted Lambert sum?

**Paper proof with external input.** The five arithmetic laws use an external preprint. The word estimates below are deductions from those laws.

## 1. Statement and conventions

Choose a row of the following table. For positive integral $k$ put
$$
X_k=\sum_{\ell\in A}(2^{k\ell}+\sigma)^{-1}.
$$
The last two columns specify the coefficient of the product expansion at each prime power. Here $v\ge0$, $p$ is odd, $f(v)=1+\mathbf1_{v>0}$, and $g(v)$ takes the values $1,0,-2$ for $v=0,1,\ge2$, respectively.

| $A$ | $\sigma$ | at $p^v$ | at $2^v$ |
|---|---:|---:|---:|
| positive integers | −1 | $1+v$ | $1+v$ |
| odd positive integers | −1 | $1+v$ | $1$ |
| squarefree positive integers | −1 | $f(v)$ | $f(v)$ |
| positive integers | +1 | $1+v$ | $1-v$ |
| squarefree positive integers | +1 | $f(v)$ | $g(v)$ |

Let $j,n\ge1$, $q=3^j$, $m=q/3$, $L=2m$, $3\nmid a$, $N=2^n$, $b=\log_2 q$, $\beta=\log_2 3$. Use the fractional-part orbit of $X_k+a/q$ under doubling. Its limiting overlapping $n$-word law $p$ gives
$$
V_n=\tfrac12\sum_w|p(w)-1/N|,\quad
R_n=\max_w |Np(w)-1|,\quad H_n=-\sum_w p(w)\log_2 p(w).
$$
All word limits are taken **first**, for each fixed triple. No sampling length or convergence rate for observed digits is claimed. For digits of the absolute value of a negative sum reflect the law, which permutes words. Entropies are in bits. Write $\ln$ for natural logarithms. Put $\delta=1$ for minus rows and $3/4$ for plus rows. Unless specified otherwise $j\to\infty$.

**Theorem A (location and entropy).**

1. $R_n\le 2N/q$ and $V_n\le N/q$. In fact $V_n\le 3N/(8q)+1/(2m)$. Thus $b-n\to\infty$ gives uniform relative accuracy. The lower bound on the crossing length below needs no stretch hypothesis. For $k\ge j$,
$$
\liminf_j\inf_{k\ge j}V_{\lceil b\rceil+c}
\ \ge\ e^{-\delta\beta}-\tfrac23\,2^{-c}
\qquad (c\ge0\text{ an integer}).
$$
In particular the first length with $V_n>0.1$ lies between $\lfloor b\rfloor-1$ and $\lceil b\rceil+3$ inclusive for all sufficiently large $j$, uniformly in this range of stretches.
2. With $h_k$ the unshifted entropy rate, one has with absolute bounded errors
$$
\min(n,b)+h_k(n-b)_+-O(1)\le H_n
 \le \min\{n,b+n h_k+O(1)\},\qquad
h_k=\frac{\delta\log_2 k+O(1)}k .
$$
For $j,k\to\infty$ and $n/j\to a_0\in(0,\infty)$, $H_n/j\to\min(a_0,\beta)$ and $V_n\to0$ below $\beta$, $V_n\to1$ above $\beta$. Equality allows both TV limits.
3. More precisely $V_n\to1$ whenever
$$
\frac{n(1-h_k)-b}{1+\sqrt{n/k}\,\log_2(2k)}\longrightarrow+\infty .
$$
For fixed $k$, every fixed level $\alpha\in(0,1)$ is exceeded by length $b/(1-h_k)+O_{k,\alpha}(\sqrt b)$, rounding upwards.

**Theorem B (profile).** Section 3 gives an integral formula with uniform error $1/(2m)$ for TV at **all** lengths. Section 4 describes every subsequential bounded-offset profile for both TV and entropy loss. For $r(m)=o(k)$, where $r$ counts binary runs of ones, there is an explicit profile $V_n=G(m/N)+o(1)$ uniformly in $n$. For bounded $j/k$ the general profile uses the empirical binary tails of $m$. It does not require that powers of three have typical binary digits. Section 5 bounds detection at larger offsets by Poisson quantiles.

**Theorem C (delay at fixed or slowly growing stretch).** Put
$$
A_*=\sum_{\ell\ge1}(1-\cos(2\pi/2^\ell)),\qquad
T_j=\frac{\ln j}{k\ln\ln j}.
$$
Suppose $T_j\to\infty$. Uniformly over positive integers $n\le b+\exp(cT_j)$,
$$
\begin{array}{ll}
 R_n\to0 & (0<c<\delta A_*),\\
 V_n\to0,\quad n-H_n\to0 & (0<c<2\delta A_*).
\end{array}
$$
In particular every fixed TV threshold at fixed stretch is delayed beyond any fixed power of $\ln j$ **in additive bits**. This leaves a gap to the upper bound in Theorem A. Neither a linear delay nor an exact fixed-stretch threshold is inferred. Section 6 proves the extra estimate using a linear forms theorem.

## 2. Arithmetic input and passage to the true orbit

Expanding in $B^{-1}=2^{-k}$ gives coefficients $\sum_{\ell\mid d,\,\ell\in A}1$ in the minus cases. The plus cases subtract twice the count with $\ell\mid d/2$, interpreted as zero if $d$ is odd. This proves the table, including the negative sign and the factor $-2$ in the last row. Take independent prime valuations with mass $(1-1/p)p^{-v}$ and multiply the signed odd parts of the local entries, keeping zero as zero. Call the result $U$. Only finitely many odd primes contribute a nontrivial factor almost surely, since only $v\ge2$ can do so. Nonzero values are odd, with probability $\delta$, and $\Pr(U=1)>0$. Each odd prime contributes expected absolute factor at most $1+5/(2p^2)$ by summing $1+v$ from $v=2$ and using 1 below. The sum of reciprocal squares of odd integers from 3 is below $1/4$ by comparison with $1/(d^2-1)$ and telescoping. The expected factor at 2 is at most 2. Thus $\mathbb E|U|\le 2e^{5/8}<4$.

Use Stefan Ringer, [The Erdős–Borwein constant and the digits of Lambert series](https://hexagonmath.org/pdf/2612.01141v1), Definition 3.1, (3.12) and Theorem 3.6, as **external preprint input**. Use the named PDF at the linked host. In his notation $c=2,r=k,t=1,S_0=\{2\}$, all ordinary primes are active, nonzero 2-adic exponents are bounded by $O(v)$ and odd parts grow at most linearly. The phase modulus is one. The mark densities are those above by finite-prime independence in natural density and the summable square-divisibility tail. Formula (3.12) gives independent marked columns of intensity $1/k$ for each pair $(i,\rho)$ with $i\ge1,\ 0\le\rho<k$, weighted by $2^{-ki+\rho}$. Including zero marks before thinning gives exactly the same sum. The exponents $ki-\rho$ enumerate every positive integer once. Thus the base-$B$ orbit has law $\mu_k=\mathcal L(\{T\})$ with
$$
 T=\sum_{i\ge1}2^{-i} S_i,\qquad
 S_i=\sum_{\ell=1}^{P_i} U_{i\ell},\qquad P_i\sim\mathrm{Pois}(1/k),
$$
all counts and marks independent. Here $\mathbb E|T|<4/k$. The law is mixing under doubling as a factor of the independent column shift. The event of one +1 arrival or no arrivals realizes any chosen binary prefix with positive probability, followed by arbitrarily many empty columns. The independent tail can be made smaller in absolute value than any fixed clearance by the first-moment bound. Thus every open arc has positive mass by choosing an interior dyadic point. An ergodic law with an atom would be supported on a periodic orbit, proving atomlessness. Every binary offset of the base-$B$ orbit therefore has the same law. This verifies the input used in the supplied Laws note directly from the named theorem.

Doubling cycles through all $L$ units modulo $q$, since $\operatorname{ord}_3(2)=2$ and $v_3(4^{3^s}-1)=s+1$ by cubing. Along each residue class of orbit time modulo $L$, simultaneous subsequential limits are invariant under doubling to power $L$ and average to $\mu_k$. Ergodicity of this power makes $\mu_k$ extreme, so every residue limit equals it. Consequently the **actual** shifted word law is the dyadic partition of
$$
 Y=\{T+Z\},\qquad Z\sim\nu_q=\mathrm{Unif}\{a'/q:0\le a'<q,\ 3\nmid a'\},
 \qquad Z\ \text{independent of }T .
$$
Atomlessness justifies all half-open cells. Conditioning on an aligned time subcycle instead can change this law. For instance a stride with gcd two with $2m$ sees just one residue modulo three. The phase grid then has $m$ points rather than $2m$. In the regime $j/k\to0$ the projected translations tend to zero, so at fixed offsets where $u=m/N<1/3$ has a positive limit the aligned TV profile is $1-u$ rather than $1-2u$. This follows by applying the interval calculation below to one atom instead of two. A stride divisible by three can shorten the cycle further.

For later use set $g_0(x)=1-\cos(2\pi x)$ and use the positive exponential in Fourier coefficients. Independence and absolute convergence give
$$
 \widehat\mu_k(d)=\exp\!\left(k^{-1}\sum_{i\ge1}\mathbb E(e^{2\pi i dU/2^i}-1)\right),
 \qquad
 -k\ln|\widehat\mu_k(d)|=\sum_{i\ge1}\mathbb E g_0(dU/2^i).
 \tag{1}
$$
In particular $\mu_k$ is nonuniform, so stationarity and subadditivity give $h_k<1$.

## 3. An exact formula and a universal envelope

Use $\rho=\mathcal L(\{mT\})*\nu_3$, extend it periodically with mass one per unit, and put
$$
u=m/N,\qquad F_{\rho,u}(x)=\rho[x,x+u)/u,\qquad
\mathcal V(\rho,u)=\tfrac12\int_0^1|F_{\rho,u}-1|\,dx,\qquad
\mathcal E(\rho,u)=\int_0^1 F_{\rho,u}\log_2 F_{\rho,u}\,dx .
$$
Use $0\log 0=0$. The law of $Y$ is invariant by $1/m$ and projects to $\rho$ under multiplication by $m$. Splitting at period boundaries shows
$$
 Np(i)=F_{\rho,u}(im/N),\qquad 0\le i<N . \tag{2}
$$
The arguments permute the mesh $i/N$ by coprimality. Whole periods cancel from discrepancies. The two atoms of $\nu_3$ have maximal circular interval discrepancy $2/3$ (both require length at least $1/3$, one contributes at most $1/2$, and complements reverse the sign). Averaging translates gives $R_n\le 2/(3u)$ and $V_n\le R_n/2$.

The circular variation of $F$ is at most $2/u$ by integrating moving indicators. The error between a mesh average and the integral of a periodic function of bounded variation is at most its variation divided by $2N$. Indeed use cells centered at mesh points and bound the error on each half-cell by its length times the variation from the center on that side. Consequently
$$
 |V_n-\mathcal V(\rho,u)|\le 1/(2m). \tag{3}
$$
For $u$ bounded below by a positive constant, $F$ is uniformly bounded. Applying the same argument to piecewise linear uniform approximations of $z\log_2 z$ on that bounded range gives $n-H_n=\mathcal E(\rho,u)+o(1)$ uniformly there. If $\rho_i\Rightarrow\rho_\infty$ and $u_i\to u_0>0$, the two integrals converge by dominated convergence, since the moving endpoints avoid limit atoms for almost every $x$.

By convexity, $\mathcal V(\rho,u)\le\mathcal V(\nu_3,u)$. Write $s=\{u\}$, $t=\min(s,1-s)$. Taking complementary arcs if necessary, the residual count in length $t$ is zero for a proportion $(1/3-t)_++(2/3-t)_+$ of starting points. Only zero counts give a deficit for $t\le1/2$. Hence
$$
 G(u)=\mathcal V(\nu_3,u)=\frac{t}{u}\big[(1/3-t)_++(2/3-t)_+\big]\le\frac1{8u}.
 \tag{4}
$$
The maximum of $t(1-2t)$ is $1/8$, and that of $t(2/3-t)$ on the other piece is $1/9$. In particular $G(u)=1-2u$ for $0<u\le1/3$. This proves the improved upper bound in A.

For a lower test, take the cells containing the $L$ grid points. The event of no **nonzero arrival** in the first $n$ columns has probability $e^{-\delta n/k}$. It leaves an independent displacement $T'/N$ with $T'$ a copy of $T$. The chance of crossing a cell edge, conditional on a displacement $z/N$, is at most $3|z|/2+1/L$. Indeed the fractional parts of $NZ$ are the unit residues divided by $q$, and the one-sided interval next to the appropriate edge contains at most $q|z|+1$ points. This works for either sign and is trivial for $|z|\ge1$. Therefore
$$
 V_n\ge e^{-\delta n/k}(1-6/k-1/L)-L/N . \tag{5}
$$
At $n=\lceil b\rceil+c$ this gives A. For example $\beta<8/5$ and $e^{8/5}<5$ by its power series (bound the tail from degree 6 geometrically). Thus at $c=3$ the bound exceeds $0.1$, and at $c=5$ even the proposed weaker $e^{-\delta\beta}-1/16$ exceeds $0.14$ (use $\beta<1.586$, $e^{1.586}<4.89$ by the same test with tail from degree 9). The original open-neighborhood proof also works, charging at most three cells per grid point on $|T'|<1$. At $\lfloor b\rfloor-4\ge1$ the elementary bound gives $1/16$, and at $\lfloor b\rfloor-2$ the improved one gives at most $3/32+o(1)$. Projection to prefixes contracts TV, proving the location claim.

## 4. The transition as a family of limiting curves

Write $\theta_j=\{b\}$ and $\xi_j=\mathcal L(\{mT\})$. Along any subsequence on which $\theta_j\to\theta\in[0,1]$ and $\xi_j\Rightarrow\xi$, simultaneously for every fixed integer $d$ the limits at $n=\lfloor b\rfloor+d$ are
$$
 (V_n,n-H_n)\ \longrightarrow\
 (\mathcal V(\xi*\nu_3,u_d),\mathcal E(\xi*\nu_3,u_d)),
 \qquad u_d=2^{\theta-d}/3 . \tag{6}
$$
This follows from (2)–(3). Compactness ensures that these joint cluster data exhaust the possibilities. As $d\to-\infty$ TV tends to zero. As $d\to+\infty$ its profile limit is the TV distance of $\xi*\nu_3$ from Haar measure. Indeed interval smoothing contracts TV and converges weakly to the measure as the width shrinks. Lower semicontinuity follows by testing continuous functions. Thus for any fixed $0<\alpha<1$, along this subsequence the first crossing offset stays bounded above if the endpoint exceeds $\alpha$, and tends to $+\infty$ if the endpoint is strictly smaller. Indeed in the former case some fixed offset crosses eventually, and in the latter every fixed offset eventually fails. When successive profile values strictly bracket the level, the crossing offset eventually equals the upper of the two. Equality at a boundary needs separate information. This is an iterated limit. It alone does not permit $d$ to grow with $j$.

There is an arithmetic description in the sparse range. Let $D=\lfloor\log_2 m\rfloor+1$ and
$$
 \eta_j=D^{-1}\sum_{i=1}^D \delta_{\{m/2^i\}} .
$$
These are the binary suffixes of $m$ read as fractions with the specified lengths. Any limit is doubling invariant by telescoping. If $D/k\to\tau<\infty$ and $\eta_j\Rightarrow\eta$, then
$$
 \xi=\mathcal L\left(\left\{\sum_{\ell=1}^{P}U_\ell B_\ell\right\}\right),\qquad
 P\sim\mathrm{Pois}(\tau),\quad B_\ell\sim\eta,
 \tag{7}
$$
independently with the original marks. Superpose the first $D$ columns and sample their indices uniformly. The omitted displacement has expected absolute size $<4m/(2^D k)$, tending to zero. Weak convergence in (7) follows by conditioning on finitely many counts and marks and controlling the omitted probability. Only **jointly attained** $(\theta,\tau,\eta)$ are used.

Every Fourier coefficient of (7) is nonzero, and $\widehat\nu_3(1)=-1/2$. The first Fourier coefficient of interval smoothing has multiplier of magnitude $|\sin\pi u|/(\pi u)$. Thus for bounded $j/k$ the limiting TV is zero exactly at integer $u_d$, and the right endpoint is at least $e^{-\delta\tau}$ from the no-arrival atoms. For example if $\eta$ is Haar then each nonzero mark maps it to Haar, so the TV curve is $e^{-\delta\tau}G(u_d)$. This last specialization is conditional. The uniform digit statistics needed for it are not assumed.

More generally, along any sequence the following two characterizations hold.

* $V_{\lfloor b\rfloor+d}-G(u)\to0$ for every fixed $d$ if and only if $r(m)/k\to0$. In this case the approximation holds uniformly over **all** lengths.
* $V_{\lfloor b\rfloor+d}\to0$ for every fixed $d$ if and only if $r(hm)/k\to\infty$ for each fixed positive integer $h$. Here one also has $R_{\lfloor b\rfloor+d}\to0$.

To prove them, writing each run as a difference of powers of two gives $\sum_{i\ge1}\|a'/2^i\|\le 2r(a')$ for any positive integer $a'$, where $\|\cdot\|$ denotes distance to an integer. Hence $\mathbb E\|mT\|\le 2\mathbb E|U|r(m)/k$. Also
$$
 \Pr(|U|=1)(2r(a')-1)\le -k\ln|\widehat\mu_k(a')|
 \le 4\pi\mathbb E|U|r(a').
$$
The lower bound in (1) counts successive fractional bit changes, including the leading zero boundary, each costing at least one for a unit mark. The upper bound uses $g_0(x)\le2\pi\|x\|$.

Thus small run ratio gives $\xi_j\Rightarrow\delta_0$ and (6) gives the maximal curve. Uniformity follows by monotonicity of $V_n$ and the two endpoint limits of $G$ outside any sufficiently large fixed offset range. Conversely, if $\xi*\nu_3$ has three distinct support points, choose disjoint small neighborhoods of them. For sufficiently small $u$, the overlap $\int\min(F,1)$ exceeds $2u$. To see this, restrict the smoothing to each neighborhood of mass $p_i>u$. Its integral is $p_i$ and its supremum at most $p_i/u$, so its overlap is at least $u$. The three smoothed supports are disjoint. This contradicts equality with $1-2u$ at all small $u_d$. Two distinct translates of the pair $\{1/3,2/3\}$ cannot agree, so $\xi$ must be a point mass. Then $|\widehat\mu_k(m)|\to1$ by subsequence compactness, giving necessity.

For the second characterization the endpoint argument gives $\xi*\nu_3$ Haar for every cluster limit. The multipliers of $\nu_3$ are all nonzero. Trigonometric approximation and the two run bounds now give the equivalence. Weak convergence to Haar implies uniform arc discrepancy convergence by a finite mesh, proving the relative assertion via (2). These criteria agree with the supplied Shifts note while identifying what entire word profiles detect.

There is also a finite description for moving windows when $k\to\infty$. Replace $D$ by $n$ in the empirical measure and use $\mathrm{Pois}(n/k)$ in (7), obtaining $\xi^{[n]}$. Then
$$
 |V_n-\mathcal V(\xi^{[n]}*\nu_3,u)|\le 1/(2m)+4/k .
$$
Indeed the discarded displacement in the projected law is $uT'$, and translating a uniform interval of length $u$ by this much costs at most $\min(1,|T'|)$ in TV even after folding. This avoids replacing a varying-resolution statistic by weak convergence.

## 5. Entropy, information fluctuations and the upper side

Let $W_n=\lfloor NT\rfloor\bmod N$ be the unshifted word. The identity
$$
 W_n=\left(\sum_{i=1}^n2^{n-i}S_i+C\right)\bmod N,
 \qquad C=\lfloor T'\rfloor
 \tag{8}
$$
uses a fresh signed tail independent of the columns shown. In particular $\mathbb E|C|\le1+4/k$. For an integer random variable $J$, comparison with $2^{-|z|}/3$ gives $H(J)\le\log_2 3+\mathbb E|J|$. This covers $C$ and the nonzero mark $U^*$ distributed as $U$ given $U\ne0$. The number of nonzero arrivals per column is Poisson with mean $\lambda=\delta/k$. Its entropy is at most $(1+\lambda)\log_2(1+\lambda)-\lambda\log_2\lambda$ by comparison to the geometric law of that mean. Encoding the list of marks gives $H(S_i)\le\delta(\log_2 k)/k+O(1/k)$. Thus (8) gives the proposed entropy upper bound for the unshifted block.

In fact, writing $B_n=H(W_n)$,
$$
 n h_k\le B_n\le n h_k+H(C).
$$
The entropy of the first $n$ bits conditioned on the infinite future is $nh_k$ by the reverse chain rule and stationarity (the successive conditional entropies decrease to the rate by Cesàro averaging). That future is a function of $T'$. By (8) it gives at most $H(C)$ bits of information about $W_n$, since the columns are independent of the tail. For a single bit, conditioning on all later columns leaves parity of $S_1$ up to a known flip. Since nonzero marks are odd, this gives $h_k\ge H_2((1-e^{-2\lambda})/2)$ with $H_2$ binary entropy. Expansion at zero and the column upper bound give the stated asymptotic and $h_k>0$.

For the shifted block, knowing its phase and the unshifted word leaves at most two possibilities, also in reverse. Hence
$$
 B_n-1\le H_n\le\min(n,\log_2 L+B_n+1).
$$
For the lower inequality condition on the independent translation phase and use the reverse one-bit ambiguity. For fixed $j,k$ this proves equality of rates. Conditioning on $T$ gives $H_n\ge\log_2 L$ if $N\ge q$ by grid separation. If $N\le q$, (2) gives $\max p\le 3/N$ and hence $H_n\ge n-\log_2 3$. For $n\ge\lceil b\rceil$ the additional entropy after that length is at least $h_k$ per bit by stationarity of the shifted law. This proves A.2 for entropy.

Here is a quantitative information bound avoiding any uniform ergodic theorem. For a discrete variable $J$ write $I_J=-\log_2 p_J(J)$. If $\mathbb E|J|$ is bounded then $\mathbb E I_J^2$ is bounded uniformly: for $y\ge0$, the probability of $I_J>y$ is at most
$$
 (2\lfloor 2^{y/2}\rfloor+1)2^{-y}+\mathbb E|J|\,2^{-y/2}
$$
by splitting at magnitude $2^{y/2}$. Use this for $C$ and $U^*$. For one column the information is bounded above samplewise by the information of its encoding with count $P$ and $P$ marks. Count information is
$$
 \lambda\log_2 e+P\log_2(1/\lambda)+\log_2(P!).
$$
Since $\log_2(P!)\le P^2$ and $\mathbb E P^a=O_a(\lambda)$ for fixed positive integer $a$ and $\lambda\le1$, squaring and conditioning on $P$ gives $\mathbb E I_{S_i}^2=O(\log_2^2(2k)/k)$.

For any summand $X$ of (8) reduced modulo $N$, let $Z'$ denote the independent rest with mass function $r$, and $p_0$ that of $W_n$. In replacing $I_{W_n}$ by $-\log_2 r(Z')$ the positive part of the difference is at most $I_X$, since $p_0(X+Z')\ge p_X(X)r(Z')$. Its negative part has second moment at most
$$
 C_0\sum_x p_X(x)\sum_z (p_0(x+z)-r(z))_+\le 2C_0\Pr(X\ne0),
$$
using $(\log_2^+ w)^2\le C_0(w-1)_+$ and bounding the TV of a mixture of translates against the translate by $x$ by $\Pr(\widetilde X\ne x)$ for an independent copy. Reducing or scaling the original summand cannot increase its information on a sample. Now use variance tensorization for independent inputs: variance is at most the sum of expected conditional variances given all but one input. This follows by orthogonality of successive reveal increments and Jensen applied to each increment after subtracting the all-but-one conditional mean. Each term is bounded by the squared prediction error just estimated. The columns have $\Pr(X\ne0)\le\lambda$, and the carry costs only a constant. We conclude
$$
 \operatorname{Var}(I_{W_n})\ll 1+(n/k)\log_2^2(2k). \tag{9}
$$

At most $2^{B_n+y}$ words have information at most $B_n+y$. Their shifted images occupy at most $2L$ times as many cells. Therefore for $y>0$
$$
 V_n\ge 1-\operatorname{Var}(I_{W_n})/y^2-2L\,2^{B_n+y-n}.
$$
Taking $y$ half the positive gap $n(1-h_k)-b$ proves A.3, using a sufficiently large constant times $\sqrt b$ for a fixed level at fixed $k$. For the proportional conclusion of A.2 even Markov suffices: $B_n=o(j)$ and a threshold $\sqrt{j(B_n+1)}$ gives $2^{o(j)}$ words of total probability $1-o(1)$. The lower side follows from $R_n$. At equality take $k=j^2$, $n=\lfloor b\pm\sqrt j\rfloor$ and use (5) and the elementary upper bound.

**Logarithmic offsets when $j/k$ is bounded.** Let $n=b+o(j)$ and $j/k\to\gamma<\infty$. For every fixed integer $r\ge0$,
$$
 n-b-r\log_2 j\to+\infty
 \quad\Longrightarrow\quad
 \liminf V_n\ge \Pr(\mathrm{Pois}(\delta\beta\gamma)\le r).
$$
Indeed on at most $r$ nonzero arrivals with magnitudes at most a fixed $M$ there are at most $\sum_{i=0}^r(2Mn)^i$ prefix sums. With probability $1-O(1/k)$ the carry lies in $\{-1,0\}$ by the absolute tail bound. Count the shifted cells as before, then let $M\to\infty$. This proves that for $k\ge j$ every fixed level below one is exceeded by $b+O_\alpha(\log j)$, uniformly (use a Poisson mean bounded by $2\beta$). For $n-b\gg\log j$ in the sense of a diverging ratio, TV tends to one by projection, even if the offset is no longer $o(j)$. The quantile bound is one-sided. Distinct column choices may land in the same projected cells.

## 6. A growing interval of uniformity

We prove Theorem C. The key is to sum **many** Fourier coefficients without multiplying a single-frequency estimate by the full number of frequencies. The rational approximants below select separated digit windows that distinguish all these frequencies simultaneously.

### 6.1. A separation lemma

As external input use the rational case of the linear forms bound recorded by [Y. Bugeaud, B′, Theorem 1.1, (1.2)](https://arxiv.org/pdf/2209.00275). For $R=a'/b'>0$ with positive integer numerator and denominator, integers $v,w$ of size $O(j)$, and nonzero $\Lambda=v\ln 3-w\ln 2-\ln R$, it gives
$$
 \ln|\Lambda|\ge-C(1+\ln\max(a',b'))\ln j.
$$
Use real logarithms and omit a zero logarithm. This is the logarithmic forms estimate of Waldschmidt and Matveev (2000), in the cited normalization with modified height $h^*=\max(1,h)$, $h^*(3)=\ln 3$ and $B$ the maximum of three and the coefficient magnitudes. No independence of the logarithms is required.

Let $s\ge1$ be integral with $\ln(s+1)=o(\ln j)$, $B=2^s$, $W=2s+4$, $D$ as in Section 4. Put $x_t=2^{t-D}m$ for $0\le t\le D-W$. Call a start good if
$$
 \|h x_t\|\ge 2^{1-W}\quad(1\le h\le B).
$$
There exist $J\ge(1-o(1))\ln j/\ln\ln j$ good starts whose intervals $[t,t+W)$ are disjoint.

Indeed at a bad start choose $R_t=a_t/h_t$ with $1\le h_t\le B$, $|x_t-R_t|<2^{1-W}/h_t$. It is positive as $x_t\ge1/2$, and unequal to $x_t$ since the latter has reduced denominator $2^{D-t}>B$. For consecutive bad starts the difference $R_{t+1}-2R_t$ has magnitude below $3\cdot 2^{1-W}<B^{-2}$, so vanishes. If $t$ through $v$ are all bad, transporting the final approximation back gives
$$
 |x_t-R_t|<2^{1-W+t-v},\qquad
 0<|\ln(x_t/R_t)|\ll 2^{-W-v}.
$$
Here $x_t\ge 2^{t-1}$ and $a_t\ll 2^{s+t}$. Apply the quoted bound with coefficients $j-1,D-t$ to get $v\le C_1(t+s+1)\ln j$. Starting at zero take the next good start and skip its $W$ positions, repeating to exhaustion. Each step from search position $t$ to the next search position $t'$ satisfies $t'+W\le C_2(t+W)\ln j$, by the bad-run estimate or immediately when there is no gap. The final unsuccessful search, if needed, satisfies the same inequality with $t'=D-W+1$. Thus $D\le W(C_2\ln j)^{J+1}$. Since $D\asymp j$ and $\ln W=o(\ln j)$ this proves the lemma.

### 6.2. Cost of an injective window

For $z\in[0,1)$ use binary expansions terminating in zeros when available. Set
$$
 E_W(z)=\sum_{a=0}^{W-1}g_0(2^a z).
$$
Suppose points have distinct first $W$ bits and none has a constant word there. For $\lambda'\to\infty$ we claim
$$
 \sum_z e^{-\lambda' E_W(z)}=o(1)
 \quad\text{if}\quad \limsup\frac{\ln W}{\lambda'}<A_* . \tag{10}
$$
Here $A_*=\sum_{i\ge0}(1-\cos(\pi/2^i))=3.3946498\ldots$. The bound is uniform in the points. Index the bits from 0 to $W-1$. Each change at position $a$ between bits $a,a+1$ costs at least one at time $a$. Fix $R\ge2$. Group successive change positions into clusters, keeping adjacent gaps at most $R$ within a cluster. A cluster end $a$ with $R-1\le a\le W-R-1$ is followed by $R$ equal bits opposite to bit $a$. Consequently $\|2^a z\|\ge1/2-2^{-R-1}$. At time $a-i$ this distance is at least $2^{-i}(1/2-2^{-R-1})$. Since $g_0$ increases with distance on $[0,1/2]$, the cost over these $R$ times is at least
$$
 A_R=\sum_{i=0}^{R-1} g_0(2^{-i}(1/2-2^{-R-1}))\longrightarrow A_* .
$$
The groups of $R$ times are disjoint between such ends. For $l$ changes and $v$ interior ends this gives $E_W\ge \epsilon l+(1-\epsilon)A_Rv$ for any $0<\epsilon<1$.

To count words, choose the first bit, then cluster ends and the backward gaps in each cluster. For a specified end, summing over cluster sizes $a\ge1$ costs at most
$$
 K=\sum_{a\ge1}R^{a-1}e^{-\epsilon\lambda'a}
 = e^{-\epsilon\lambda'}/(1-Re^{-\epsilon\lambda'}).
$$
Allowing overlaps only enlarges the sum. At most $2R$ ends are boundary positions. Removing the choice with no changes, the sum in (10) is bounded by
$$
 2\left[(1+K)^{2R}(1+K e^{-(1-\epsilon)A_R\lambda'})^W-1\right].
$$
Choose $R$ large and then $\epsilon$ small with $(1-\epsilon)A_R$ above the limsup. This proves (10), including the contribution of clusters touching the boundary.

### 6.3. Summing the harmonics

Let $p=1$ or $2$ here, and choose $0<c<p\delta A_*$. Put $F_j=\exp(cT_j)$, $s_0=\lceil4F_j\rceil$ and $M=2^{s_0}$. We prove
$$
 \sum_{h=1}^M |\widehat\rho(h)|^p=o(1). \tag{11}
$$
Fix an integer $K_0$ so large that $\delta_0=\Pr(1\le|U|\le K_0)$ satisfies $c<p\delta_0 A_*$. Use the separation lemma with $s=s_0+\lceil\log_2 K_0\rceil$. This is admissible because $\ln(s+1)=O(1+T_j)=o(\ln j)$. For each chosen start $t$ and fixed $1\le l\le K_0$, the points $\{lh x_t\}$, $1\le h\le M$, have distinct $W$-bit words by separation applied to $l|h-h'|$, and neither constant word is possible by separation applied to $lh$.

In (1) with $d=hm$, retain only the disjoint sets $i=D-t-a$ for $0\le a<W$ at the chosen starts, and only marks with $1\le |U|\le K_0$. Since $|\widehat\nu_3(h)|\le1$, this gives
$$
 |\widehat\rho(h)|^p\le
 \exp\left(-\frac{pJ\delta_0}{k}\,
 \mathbb E_{t,l} E_W(\{lh x_t\})\right),
$$
where $t$ is uniform on the selected starts and $l$ has the conditional law of $|U|$ on the retained range. By Jensen this is at most the average of the exponentials. Sum over $h$ and apply (10) with $\lambda'=pJ\delta_0/k\ge(1-o(1))p\delta_0 T_j$ and $\ln W=cT_j+O(1)$. This proves (11).

### 6.4. From harmonics to word probabilities

For $n<b/2$ the elementary relative estimate suffices. Otherwise $N>2M$ eventually, since $F_j=j^{o(1)}$. We have $u\ge 2^{-F_j}/3$ throughout the claimed range. Let $K_M$ be the nonnegative integral-one Fejér kernel
$$
 K_M(x)=M^{-1}\left|\sum_{\ell=0}^{M-1} e^{2\pi i\ell x}\right|^2 .
$$
At $\epsilon=2^{-2F_j}$ its mass outside $\|x\|<\epsilon$ is $\zeta\ll1/(M\epsilon)=o(1)$, by the geometric sum and $|\sin\pi x|\ge 2\|x\|$. Enlarge the real interval $[x,x+u)$ at both ends by $\epsilon$, periodize by summing integer translates, then convolve with $K_M$ and divide by $1-\zeta$. This majorizes its original periodized indicator, since every displacement of size below $\epsilon$ preserves each original membership in the enlargement. Integrate against $\rho$ and divide by $u$ to obtain a trigonometric majorant $P(x)\ge F_{\rho,u}(x)$ of degree $<M$. For $u>1$ use multiplicities in the periodization. Its Fourier coefficients are integrals over the entire enlarged real interval and are bounded by its length. Its constant coefficient is $a=(1+2\epsilon/u)/(1-\zeta)=1+o(1)$ and other coefficients have modulus at most $a|\widehat\rho(h)|$.

For $p=2$, discrete orthogonality on the mesh and (11) give $N^{-1}\sum_i P(i/N)^2=1+o(1)$. By (2) the nonnegative samples of $F$ average to one, so their mean square deviation from one is $o(1)$. This implies TV convergence by Cauchy–Schwarz and $n-H_n=o(1)$ by $\ln z\le z-1$.

For $p=1$ we have $P=1+o(1)$ uniformly. To obtain both sides, convolve the interval **shrunk** by $\epsilon$ on each side with $K_M$. For small displacements its periodized indicator is bounded by the original, and the remaining mass contributes at most $\zeta(u+1)$. Its integral against $\rho$ divided by $u$ is $1+o(1)$ uniformly by (11), since the constant is $1-2\epsilon/u$ and the other coefficients are bounded by $|\widehat\rho(h)|$. We have $\zeta(1+1/u)=o(1)$. This supplies the lower estimate as well, finishing C. We give no numerical onset. In (10) the boundary clusters alone contribute a term of order at most $O_R(e^{-\epsilon\lambda'})$.

## 7. Stress tests, comparison and evidence

* **Coincident phases.** Label the same point zero $L$ times. The phase label has entropy $\log_2 L$ but contributes no positional entropy. Taking $k=j^2$ and $n=\lfloor b/2\rfloor$, the unshifted law has entropy $O(1)$ by (8) and TV tending to one by the no-arrival event and the two likely carry values. Thus neither the lower entropy estimate nor subcritical uniformity follows from label count. The finite-mixture upper estimate survives.
* **Reduced denominator.** Multiplying the numerator by $3^{j-j_0}$ with fixed $j_0\ge1$ and otherwise coprime to 3 gives only $2\cdot3^{j_0-1}$ distinct phases. At fixed stretch, TV tends to one as $n\to\infty$ by (9) and the counting argument with this fixed number of phases. Even with growing denominators, varying a unit numerator alone merely permutes the phases.
* **Alignment.** At $q=9$ the six phases become three for step two and one for step six. At lengths divisible by $L$ one gets a single starting phase. The projection identity (2) need not hold for such sampling. The overlap average uses every orbit-time residue with the same unshifted conditional law.
* **Fixed stretch.** The no-arrival probability in (5) vanishes at bounded offsets. Theorem C proves actual uniformity there, whereas the entropy upper bound alone would not. For each fixed $j,k$ the limit as $n\to\infty$ is nevertheless $V_n\to1$ by (9) and $h_k<1$.
* **No unique critical value.** Even with $r(m)/k\to0$, the phase in (6) matters. At $n=\lfloor b\rfloor$, $u$ ranges in the limit from $1/3$ to $2/3$ by irrationality of $\log_2 3$ and density of irrational rotations. The two endpoint values of $G$ are $1/3$ and $1/6$. There is no single answer at $n/j=\beta$ in the limiting sense.

The chain rule, the two possible cells after translating a prefix, and entropy preservation by finite periodic additions are standard arguments. Ringer's [Lemma A.10 and Remark 9.9](https://hexagonmath.org/pdf/2612.01141v1) treat periodic approximation, normality preservation and entropy under deterministic additions. The supplied Shifts note already establishes the product joining, the exact discrepancy lift and the two run criteria for discrepancy. It describes GF-483 as a rational-shift liminf result, Phase 54 as using primitive-root grids and Paper XIII as treating periodic components. For the related rational shift and primitive-root comparisons see [the earlier shift proof](../phase70/Shifts.md). For related use of digit changes and separated scales in Fourier estimates see [S. Chow and H. Yu, On a conjecture of Velani, §2](https://arxiv.org/pdf/2610.28839), especially their formulation of Stewart intervals. No priority or exhaustive literature claim is intended.

The specialization here is the reduced $3^j$ cycle acting on each of the five signed binary column laws, with word length, denominator and stretch varying **after** the arithmetic limit. The sparse estimates, profiles and fixed-stretch arguments are deductions in this note. Sections 3–5 use no logarithmic forms input. Section 6 additionally uses the quoted linear forms theorem. The arithmetic identification depends throughout on Ringer's preprint. Cross-model review is not independent human peer review.
