# Many-source collisions for additive prime weights and divisor bits

**Paper proof.** For each fixed integer stretch $k\ge1$ and multiplicity $m\ge2$, there are $\gg_{k,m}x$ source-disjoint groups in $(x/2,x]$ on which $ks-v_2(\tau(s))$ is constant. Each group has diameter $O_k(\sqrt{\log\log x})$. The same assertion holds with every source in a group having any prescribed squarefull part, in which case every corresponding set bit of the ordinary divisor coefficient collides. The proof also works for bounded integer prime weights, including prime counts restricted to fixed residue classes. For the unweighted prime count the retained tuples need only 13 sources for pairs and 30 for triples, compared with 256 in Phase 33. These are ordinary counting statements at every sufficiently large scale. Cross-model review is not independent human peer review. [Phase 33 proof](../phase33/e-star.md) · [Phase 33 review](../phase33/reviews/e-star.md)

## 1. Scalar matching theorem

Let $f(s)=\sum_{p^a\parallel s} f_p(a)$ be integer-valued, with $w(p)=f_p(1)$, $|w(p)|\le W$ and $|f_p(a)-w(p)|\le B(a-1)$ for every $a\ge1$. Fix a progression $s\equiv a_0\pmod M$ such that, for each $p\mid M$, the progression fixes the finite value of $v_p(s)$. A unit class always satisfies this condition, and $M=1$ permits all sources. Assume all weights outside $M$ are multiples of $g\ge1$. For each nonzero weight $w$ assume the limit

~~~math
\alpha_w=\lim_{z\to\infty}\frac{1}{\log\log z}
             \sum_{\substack{p\le z\\w(p)=w}}\frac1p
~~~

exists, and that the weights with $\alpha_w>0$ have gcd $g$. Then for each fixed $k,m$ as above there are $\gg x$ source-disjoint groups of $m$ sources in the progression with equal $ks-f(s)$, of diameter $O(\sqrt{\log\log x})$. Constants may depend on the fixed data. Restricted prime counts and bounded weight assignments on reduced classes of a fixed modulus satisfy the harmonic hypothesis by partial summation from the fixed-modulus prime number theorem. In particular weights 2 and 3 on the classes 1 and 3 modulo 4 give a span-one local law. [Fixed-modulus prime number theorem](https://terrytao.wordpress.com/2009/09/24/the-prime-number-theorem-in-arithmetic-progressions-and-dueling-conspiracies/)

Put $L=\log\log x$, take a fixed integer $K\ge13$, and set $\beta=1/(22K)$, $z=x^\beta$. Define the truncated count $f_z(s)=\sum_{p\le z,\ p\nmid M}w(p)1_{p\mid s}$, its model mean $\mu_z=\sum_{p\le z,\ p\nmid M} w(p)/p$ and its standard deviation $\sigma_z=(\sum_{p\le z,\ p\nmid M}w(p)^2(1/p-1/p^2))^{1/2}$. Write $\ell=\operatorname{lcm}(M,g/\gcd(g,k))$. Fix any $T>0$ and use offsets $i\in\{0,\ell,\ldots,(h-1)\ell\}$, with $h=1+\lfloor 2T\sigma_z/(k\ell)\rfloor$. Sample the base $n$ uniformly in the progression in $(x/2,x-(h-1)\ell]$. Let $b$ be a multiple of $g$ nearest to $\mu_z-k(h-1)\ell/2$. Require $f_z(n+i)=b+ki$ at every selected offset. If $f_M$ is the constant contribution of $p\mid M$, the true arrival at an eligible source is $kn-b-f_M-R_i$, where $R_i=f(n+i)-f_M-f_z(n+i)$.

### Local atoms

The model samples one uniform residue for each prime $p\le z$ outside $M$, independently over primes. A residue can hit several offsets. At any fixed $r$ distinct offsets, set $u_i=(b+ki-\mu_z)/\sigma_z$, $\varphi(u)=e^{-u^2/2}/\sqrt{2\pi}$ and $a_i=g\varphi(u_i)/\sigma_z$. Then the probability of the exact target vector is $(1+o(1))\prod_i a_i$, uniformly in the offsets. The same formula holds on fixing any one prime residue. The variance is asymptotic to $L\sum_w w^2\alpha_w>0$. Off-diagonal covariance for a pair is $O_W(1+\sum_{p\le(h-1)\ell}p^{-1})=o(L)$, since hits at larger primes are disjoint. The sum of third absolute centered moments is $O_{r,W}(L)$. These estimates give the Gaussian characteristic function on bounded sets after scaling.

For domination, use angles for the lattice scaled by $g$. At $p>2((h-1)\ell+r)$ the zero outcome has probability at least $1/2$ and the possible single hit at coordinate $j$ has probability $1/p$. In $1-|\phi_p(\theta)|^2$, pair those outcomes to obtain a lower bound $p^{-1}\sum_j(1-\cos(w(p)\theta_j/g))$. For each positive-density weight the reciprocal sum over these primes is $(\alpha_w+o(1))L$. On $[-\pi,\pi]$, the sum of these cosine deficits with coefficients $\alpha_w$ is $\gg\theta^2$, by the gcd assumption and compactness. Fourier inversion therefore has an integrable Gaussian majorant on the scaled cube. Fixing one prime changes the mean, covariance and target arguments on the normalized scale by $o(1)$ and preserves the bound. Since $|u_i|\le T+o(1)$, the atom is changed by a relative $o(1)$. This relative statement will be used for auxiliary prime powers. [Elementary Mertens estimates, Theorems 13 and 15](https://terrytao.wordpress.com/2014/11/23/254a-notes-1-elementary-multiplicative-number-theory/)

### CRT comparison with a larger cutoff

Let $D$ be the squarefree product of primes $p\le z$, $p\nmid M$, hitting any of the selected offsets, including primes with weight zero. For a $K$-tuple retain only the target patterns with $D\le x^{1/10}$, and denote the retained event by $C_S$. The model satisfies

~~~math
\mathbb E_*[\log D\mid\text{target}]\le(1+o(1))K\log z,
\qquad P_*(C_S)\ge(6/11-o(1))\prod_{i\in S}a_i .
~~~

Indeed the one-prime atom comparison bounds the conditional chance of hitting $p$ by $(1+o(1))K/p$. The weighted Mertens estimate and Markov give the display.

For any family of exact hit patterns with $D\le x^d$, the arithmetic probability is between $(1-\eta)$ and $(1+\eta)$ times its model probability, up to an absolute $O(x^{-c})$ error, with $\eta=1/1000$, in each use below. Here $d=1/10$ for $r=K$, and $d=1/5$ for unions of two $K$-tuples, with $K\le r\le2K$. The single-tuple comparison also allows a test $p^a\mid n+i$, for $p\nmid M$, $p\le\sqrt x$, $a\le\log_2 x$. A test with $p\le z$ refines the prescribed residue modulo $p$ if it is compatible and gives factor $p^{-(a-1)}$. An incompatible pattern contributes zero. A test with $p>z$ gives factor $p^{-a}$. These factors refer to the arithmetic main term for that prescribed pattern. All the absolute error bounds summed over the tests for one coordinate are still $O(x^{-c})$.

Here are the bounds for this comparison. Specify every residue at primes up to a fixed $P$ outside $M$. Choose $P$ so that each successive log-scale band $(z^{2^{-j-1}},z^{2^{-j}}]$ clipped at $P$ has reciprocal-prime mass at most $3/4$, and $r/p\le1/20$ above $P$. The required hit primes impose one residue each. For the remaining primes the forbidden hit mass in a band is at most $3r/4$, and the model avoidance probability $v$ is at least $e^{-r}$ by $-\log(1-t)\le(20/19)t$. Use the even Bonferroni truncation $U_j$ through degree $m_j=4r+2j$ and the odd truncation $B_j$ through $m_j-1$. The expected gap divided by $v$ is at most $e^r(3e/16)^{4r+2j}$. The sum of these gaps is below $1/2000$ for $r\ge13$. The product upper polynomial is $\prod_j U_j$ and the lower polynomial subtracts $\sum_j(U_j-B_j)\prod_{t\ne j}U_t$. The lower inequality follows by telescoping with the true indicators. In the model the relative upper error is at most $\exp(\sum_j t_j)-1$ and the relative lower error is at most $\exp(\sum_j t_j)\sum_j t_j$, with $t_j$ the relative band gaps. Both are smaller than $\eta$.

An expanded monomial has squarefree band modulus $e\le z^{8r+4}$. For each $D,e$ there are $x^{o(1)}$ residue assignments and coefficients counted with multiplicity, by the fixed bound $r^{\omega(D)+\omega(e)}$ and the $O(L)$ bands. The fixed progression and tiny-prime prescriptions only change the constant. CRT counts each compatible residue in the interval up to a normalized $O_M(1/x)$ endpoint error regardless of the size of its modulus. In particular refining one hit residue to a higher prime power does not multiply the number of CRT classes. Summing over $D,e$ gives the union exponent $-1+1/5+(16K+4)/(22K)<0$. For single tuples one can also sum the endpoint errors over all tested primes and powers, because $-1+1/10+(8K+4)/(22K)+1/2<0$. These estimates prove the stated comparison and also apply to tests with $a=1$ and $z<p\le\sqrt x$. The exponent is uniform once $K$ and the fixed data are chosen.

### Omitted corrections, overlaps and disjointness

Write $\gamma=(1+\eta)/(1-\eta)=1001/999$. At most one prime above $\sqrt x$ divides a source. Tests in $z<p\le\sqrt x$ multiply the model mass of the retained event by $1/p$. Hence the conditional mean number of prime factors above $z$ is at most $1+\gamma\log(11K)+o(1)$. Inside $z$, summing the power tests bounds the conditional mean of $\sum_{p\le z,\ p\nmid M}\sum_{a\ge2}1_{p^a\mid n+i}$ by

~~~math
\left(\gamma\,\frac{11}{6}+o(1)\right)\sum_p\frac1{p(p-1)} < 2
~~~

for all large $x$. To see the factor $11/6$, upper bound the mass of the eligible patterns hitting $n+i$ at $p$ by the mass without the $D$ cutoff, $(1+o(1))\prod_{j\in S} a_j/p$. Use the retained lower bound in the denominator, and $\sum_p1/(p(p-1))\le\sum_{n\ge2}1/(n(n-1))=1$. For $p>z$ the event of any square divisibility has unconditioned probability $O_M(z^{-1}+x^{-1/2})$ by elementary counting. Its conditional probability is $o(1)$ after dividing by the retained target mass. On that event the sum of the extra exponents of primes above $z$ is at most $1/\beta$. This proves

~~~math
\mathbb E[|R_i|\mid C_S]\le W(1+\gamma\log(11K))+2B+o(1).
~~~

If all weights are nonnegative and $B=0$, use $R_i\ge0$. With no $m$-fold coincidence, the least possible total of the residuals is $\sum_{j<K}\lfloor j/(m-1)\rfloor$ in the nonnegative case. For signed residuals the least possible sum of absolute values is $\sum_{j<K}\lceil\lfloor j/(m-1)\rfloor/2\rceil$. In each formula fill the lowest-cost integers to their capacity $m-1$. Dividing by $K$ gives a threshold growing linearly in $K$ for fixed $m$. Choose $K$ so the relevant threshold exceeds the conditional mean bound. Markov then leaves a fixed positive fraction of each retained tuple atom with a repeated arrival of multiplicity at least $m$.

The local atom masses satisfy $\max_i a_i=o(1)$ and

~~~math
\lambda=\lim_{x\to\infty}\sum_i a_i
       =\frac{g}{k\ell}\int_{-T}^{T}\varphi(u)\,du>0 .
~~~

Let $Z$ count retained $K$-tuples at a base and let $Z_{\rm ok}$ count successful ones. The first moment has $\liminf\mathbb E Z_{\rm ok}\ge A\lambda^K/K!$ for any $A$ strictly below $(1-\eta)(6/11)$ times the Markov success fraction. If two tuples share $K-t$ offsets, their union has $K+t$ offsets and hit product at most $x^{1/5}$. Summing the uniform upper comparison and the local formula over ordered pairs gives

~~~math
\limsup_{x\to\infty}\mathbb E Z^2
\le (1+\eta)\sum_{t=0}^K\frac{\lambda^{K+t}}{(K-t)!(t!)^2} .
~~~

Indeed the three labeled disjoint sets are the intersection and the two ordered differences. In the associated product of powers of $\sum_i a_i$, tuples with repeated labels contribute $o(1)$ by $\max_i a_i=o(1)$. The total of the additive CRT errors is $o(1)$ because the number of pairs is polynomial in $L$. Cauchy–Schwarz now bounds the proportion of successful bases below by the square of the first-moment bound divided by the second-moment bound, in the liminf. There are $x/(2M)+o(x)$ sampled bases. An eligible source $s$ uniquely determines its base as $s-(f_z(s)-b)/k$. Thus any choices of disjoint groups within each base remain disjoint across all bases. This proves the theorem.

For packing multiple groups at a base, if $h_v$ eligible sources have residual $v$, the number of disjoint $m$-groups is exactly $\sum_v\lfloor h_v/m\rfloor$. For any integer $J\ge1$ and signed residuals, this number multiplied by $m$ is at least the number of eligible sources minus

~~~math
\frac1J\sum_i|R_i|+(m-1)\sum_{v\in\mathbb Z}(1-|v|/J)_+ .
~~~

The inequality follows by weighting each source with $(1-|R_i|/J)_+$ and paying at most $m-1$ ungrouped sources per residual. Use $v\ge0$ for nonnegative remainders. This is an affine conditional lower bound for group counts using the same estimates. The moment computation alone need not give a substantial packing density from this bound.

## 2. Quantitative cases and the ordinary coefficient budget

For $f=\omega$, $W=1$ and $B=0$. At $K=13$ the conditional mean is at most $1+\gamma\log 143+o(1)<5.98$ and the no-pair threshold is $6$. This gives $A=1/800$ in the displayed intensity formula. At $K=30$ the no-triple threshold is $7$ and $1+\gamma\log 330<6.82$. The centered targets integrate the entire Gaussian mass of the chosen symmetric window, and the factorial overlap coefficient replaces a worst-case bound on every local atom. Capping the unweighted window at diameter $\lfloor\sqrt L\rfloor$ gives the same limiting $\lambda$ as $T=k/2$. Taking larger fixed $T$ makes $\lambda$ approach $1/k$, at the cost of allowing a larger fixed multiple of $\sqrt L$. These are explicit asymptotic constants, with no effective onset computed.

For $f(s)=v_2(\tau(s))$, use $f_p(a)=v_2(a+1)$, $w(p)=1$ and $B=1$, since $|v_2(a+1)-1|\le a-1$ for $a\ge2$. The corrections can have either sign, including the contribution $-1$ of an exponent 2 to $R_i$. At $K=36$ the signed no-pair threshold is $9$ and the upper mean is $1+\gamma\log396+\gamma(11/6)+o(1)<8.85$. Higher fixed multiplicities follow by increasing $K$. The same theorem applies to $\Omega$ with $f_p(a)=a$, and to least-bit valuations of other positive multiplicative integer coefficients satisfying the displayed hypotheses.

**Matching every set bit at a fixed squarefull part.** Fix a squarefull integer $u$ (allow $u=1$) and $P_0$ above its prime factors. Use a progression fixing $v_p(s)=v_p(u)$ at $p\mid u$ and with $p\nmid s$ at each remaining $p\le P_0$. Such a progression exists by CRT and has fixed modulus. Run the proof in this progression for $\omega$ outside its modulus. On every retained tuple, the conditional chance that some source is divisible by $p^2$ for some $p>P_0$ is bounded by

~~~math
\left(\gamma\,\frac{11}{6}+o(1)\right)K\sum_{p>P_0}p^{-2}+o(1).
~~~

This uses the same conditioned $a=2$ tests to $z$ and the unconditional tail beyond $z$. For any fixed $m$, first choose $K$ to have a positive Markov success fraction, then choose $P_0$ large enough that this square-exception bound costs less than half that fraction. All sources in each surviving tuple have squarefull part exactly $u$. At such a source $s=ut$ with $t$ squarefree and coprime to $u$, the odd part of $\tau(s)$ equals $\mathrm{odd}(\tau(u))$ and $v_2(\tau(s))=v_2(\tau(u))+\omega(t)$. Thus matched least bits align the full bit profile and give $s_2(\tau(u))$ disjoint raw-bit pairs per selected source pair. Different fixed squarefull parts use disjoint source sets, so any finite collection of these savings can be added. For instance $u=4$ gives two raw-bit pairs at adjacent columns for each matched source pair. [Ordinary carry identity and bit definitions](../phase25/e4-carry-correlations.md)

Write $C=\lim_{x\to\infty}x^{-1}\sum_{s\le x}s_2(\tau(s))\in[1.339103,1.339116]$. By the carry telescope the one-count through column $N$ is $CN/k$ minus the total outgoing carries through that column, plus $o(N)$. Specifically the raw count differs from the sum of the coefficient popcounts through $s=\lfloor N/k\rfloor$ by $O_k(\log^2(N+2))$, since the bit length of $\tau(s)$ is $O(\log(s+2))$ and all shifts are to the left of $ks$. The raw mass at an individual column is $O_k(\log(j+2))$ since each source contributes at most one bit there. Its weighted geometric tail bounds the boundary carry by $O_k(\log(N+2))$. All bit pairs from $s\le\lfloor N/k\rfloor$ are at columns at most $N$. Each pair contributes at least one outgoing carry even when many pairs share a column. The theorem therefore gives $\limsup f_1(E(2^k);2)< C/k$. [Popcount mean and certificate](../phase24/dense-digit-mass-and-lambert.md) · [Carry telescope](../phase25/e4-carry-correlations.md)

To force an upper one-frequency below $1/2$ requires more than $C-k/2$ carries per source in the liminf. This is approximately $0.33911$ per source for $E(4)$ and $0.83911$ for $E(2)$. The explicit matching lower bounds here have a factorially small first-moment factor and fall short of the $E(4)$ threshold. Counting only disjoint pairs of raw bits, even with every higher bit available, can certify at most $C/2$ carries per source by one carry per pair. This is already below the $E(2)$ threshold. A lower bound there must also count further carry generations or use a different statistic. For $E(4)$ a precise target is an all-scale lower bound on $x^{-1}\sum_{j\le2x}\lfloor A_j/2\rfloor$ above $0.339116$, with $A_j$ the number of raw bits. This would suffice without tracking propagated carries. Least-bit matches alone leave the joint occupancies of higher bits and their interactions with incoming carries undetermined. Both single-digit classifications remain open.

For a synthetic Poisson raw occupancy $Y$ of mean $C/2$, the immediate carry mean per source at stretch two would be $2\mathbb E\lfloor Y/2\rfloor=(C-1+e^{-C})/2<0.305$. This follows from $P(Y\text{ odd})=(1-e^{-C})/2$ and the certified interval for $C$. Under that occupancy law even exact raw pair packing would fall short of the threshold. This calculation concerns only the Poisson comparison and suggests testing how much incoming carries contribute at the actual coefficients.

## 3. Entropy on the rare-event scale for truncated counts

**Paper proof.** Now take a smaller cutoff $z=x^{L^{-4}}$. Sample $s$ uniformly in $(x/2,x]$, and let $d$ be uniform and independent on $1\le d\le H$ where $H=O(\sqrt L)$. Then on every sufficiently large scale,

~~~math
I(\omega_z(s);\omega_z(s+d)\mid d)
  =O\left(\frac{(1+\log\log L)^2}{L}\right).
~~~

In particular $H I=o(1)$. This bound is for actual ordinary counts through $z$.

First the two-label arithmetic law through $z$ is within $O(L^{-4})$ in total variation of the residue model, uniformly in $d$. Keep $D\le x^{1/10}$. The unconditional mean of $\log D$ is at most $2\log z+O(1)$ in either law by the weighted Mertens estimate. For the arithmetic law the extra prime-by-prime endpoint errors contribute $O(z\log z/x)$. The discarded mass is $O(L^{-4})$. In the two-sided comparison of Section 1 use two labels and band degrees $m_j=20\lceil\log L\rceil+2j$. The model polynomial relative error is $O(L^{-6})$ by the band gap bound $(e\mu/m_j)^{m_j}e^2$ with $\mu\le3/2$. The band modulus is $z^{40\lceil\log L\rceil+4}=x^{o(1)}$. Counting endpoint errors gives a power saving. The comparison applies to every family of retained patterns, which proves the total variation estimate after discarding the two tails.

In the model put $y=L^4>H$ and let $(W_1,W_2)$ count the contributions of $p\le y$. For $y<p\le z$ through each prime the possible vectors are $(0,0),(1,0),(0,1)$ with respective probabilities $1-2/p,1/p,1/p$. Replace these vectors by two independent Poisson variables with means $1/p$. The cost per prime in total variation is $O(p^{-2})$ by comparing the three probabilities and bounding the Poisson mass of total at least 2. Coupling and summing over primes costs $O(L^{-4})$. The resulting model is $(W_1+X_1,W_2+X_2)$, where the $X_i$ are independent Poisson with mean $\nu=\sum_{y<p\le z}1/p\sim L$ and independent of $(W_1,W_2)$. The $W_i$ have second moment $O((1+\log\log L)^2)$ by independence across primes in each coordinate.

If $X$ has the Poisson law of mean $\nu$, a nonnegative integer shift $j$ satisfies

~~~math
D_{\rm KL}({\cal L}(X+j)\Vert{\cal L}(X))
 =\sum_{a=1}^{j}\mathbb E\log\frac{X+a}{\nu}
 \le\frac{j(j+1)}{2\nu}.
~~~

The inequality uses $\log t\le t-1$. Use the law of $(X_1,X_2)$ as the product reference. Convexity of relative entropy under mixing over $(W_1,W_2)$ gives a bound of $\sum_i \mathbb E[W_i(W_i+1)]/(2\nu)$ for the relative entropy to that reference, which also bounds the mutual information. Clip each coordinate at $\lceil\log_2(2x)\rceil$, leaving the arithmetic counts unchanged. Clipping decreases mutual information and total variation. Each joint alphabet has logarithmic size $O(L)$, so mutual information changes by $O(L^{-3})$ across the two laws at total variation $O(L^{-4})$. Indeed, couple two variables to disagree with probability $\epsilon$ and use conditional entropy at most $h(\epsilon)+\epsilon\log |\mathcal A|$ for each marginal and the pair. This proves the bound uniformly before averaging over $d$.

For the event $\omega_z(s+d)-\omega_z(s)=kd$, let $p$ be its probability and let $b$ use independent arithmetic marginals given $d$. Data processing gives $D_{\rm KL}(\operatorname{Bern}(p)\Vert \operatorname{Bern}(b))\le I$. If $Hb$ is bounded, the inequality $D_{\rm KL}\ge(\sqrt p-\sqrt b)^2$ implies $Hp-Hb=o(1)$. Here $Hb\le1+o(1)$ because the marginal endpoint change costs $O(H^2/x)$ when summed over shifts, and a single pair of samples with the same law can satisfy the equation for at most one $d$. Thus the truncated counts are asymptotically independent at this rare-event intensity, even on every ordinary scale.

More explicitly, if $H/\sqrt L\to h_0>0$, the truncated intensity $Hp$ tends to $(2\sqrt\pi)^{-1}\int_0^{h_0}\exp(-k^2t^2/4)\,dt$. After the endpoint replacement use the independent one-coordinate residue models at total variation cost $O(HL^{-4})$ in $Hb$. The difference of the two independent model sums has mean zero and variance $2L+O(\log L)$. The one-dimensional Fourier argument of Section 1, with empty and single-hit outcomes for the difference, gives the local atom $(4\pi L)^{-1/2}\exp(-(kd)^2/(4L))+o(L^{-1/2})$ uniformly for these shifts. The stated limit follows by a Riemann sum.

### The full-count estimate still needed

For the full variables $U=f(s)$, $V=f(s+d)$, the corresponding sufficient estimate is

~~~math
\sum_{d=1}^H D_{\rm KL}\bigl(P_d\Vert P_d^U\otimes P_d^V\bigr)=o(1),
\qquad P_d={\cal L}(U,V\mid d).
~~~

A weaker event-specific sufficient estimate replaces each divergence by the binary divergence for $V-U=kd$. For the complete law, writing $Q_d=P_d^U\otimes P_d^V$, one sufficient local estimate is $\sum_d\sum_{u,v:Q_d(u,v)>0}(P_d(u,v)-Q_d(u,v))^2/Q_d(u,v)=o(1)$, by $\log t\le t-1$. Bounded omitted corrections alone cannot transfer the truncated estimate by information inequalities. For example let $A,B$ be independent Poisson of mean $L$ and replace $B$ by $B+1_{A\equiv B\pmod 2}$. The two resulting parities are exactly opposite and the first parity has entropy tending to $\log 2$. Thus the new mutual information is at least $\log 2-o(1)$ and the even-gap event is impossible. Both standardized marginals still converge to a Gaussian. The arithmetic question is to control the dependence of the actual corrections on the narrow count atoms or directly to control the rare-event divergence. An all-scale full-information estimate for $f=\Omega$ and $H\asymp\sqrt L$ would, in particular, imply ordinary two-point Chowla at every fixed positive shift. The corresponding summand would be $o(1)$, and projecting to parities and using Pinsker gives the product of the Liouville marginal means plus $o(1)$ on $(x/2,x]$. The marginal means tend to zero from the prime number theorem in the form $\sum_{n\le x}\mu(n)=o(x)$ and the identity $\lambda(n)=\sum_{a^2\mid n}\mu(n/a^2)$. Summation over dyadic subintervals gives the ordinary correlation from 1 to $x$.

Tao's published two-point proof (arXiv v4, 29 July 2016, Theorems 1.2–1.3 and Lemma 3.2) uses logarithmic weights and finds a block length with $I(X_H;Y_H)\le H/(\log H\log\log\log H)$, with $X_H$ a block of multiplicative values and $Y_H$ a prime-residue record. That block information is used with an exponentially small exceptional set of residue records. The rare-event bound here concerns exact count pairs at a prescribed growing shift range in an ordinary dyadic interval. The 2019 Tao–Teräväinen paper (arXiv v2, 26 June 2019, Theorem 1.7 and Corollary 1.8) gives ordinary fixed-shift results outside a logarithmic-density-zero set. The two-point quantitative estimate of Tao–Teräväinen (arXiv v2, 25 April 2026, Theorem 3.1(ii), with §4.5 for the divisor function) allows growing shifts for 1-bounded multiplicative functions under its non-pretentious estimate, outside a quantitatively small exceptional set. Their §4 obtains asymptotics for scalar equality at almost all scales. The preprint provides potential high-frequency inputs for the two-dimensional Fourier law. A full-count entropy application still needs summable relative errors for the joint atoms or a direct rare-event estimate, as well as a separate argument for exceptional scales in an all-scale theorem. [Tao, primary entropy-decrement proof](https://arxiv.org/pdf/1509.05422v4#page=19) · [Published almost-all-scales paper](https://doi.org/10.2140/ant.2019.13.2103) · [Quantitative preprint, Theorem 3.1](https://arxiv.org/html/2512.01739v2#S3) · [Preprint publication record](https://arxiv.org/abs/2512.01739)

## 4. Two exact independent prime marks lose the collision scale

**Paper proof.** Set $F_1(s)=\#\{p\mid s:p\equiv1\pmod4\}$ and $F_2(s)=\#\{p\mid s:p\equiv3\pmod4\}$. For fixed $k_1,k_2$ and $H=O(\sqrt L)$, the largest source-disjoint collection of pairs $s,s+d$ in $(x/2,x]$ with $1\le d\le H$ that simultaneously satisfy $F_j(s+d)-F_j(s)=k_jd$ for both $j$ has size $o(x)$.

Use the two-label total variation comparison just proved through $z=x^{L^{-4}}$. It is a comparison of the full hit-pattern distributions, so it applies to the truncated difference vector. In the model and for $p>2(H+2)$, a prime of one class contributes $+1$ or $-1$ in its own coordinate, each with probability $1/p$, and zero with probability $1-2/p$. The reciprocal mass in each class is asymptotic to $L/2$. Pairing zero with the two unit outcomes gives the Fourier bound $\exp(-cL(\theta_1^2+\theta_2^2))$ on $[-\pi,\pi]^2$, with smaller primes bounded by one in modulus. Inversion gives maximum atom $O(L^{-1})$ uniformly in $d$. The omitted number of prime divisors per source has ordinary mean $O(\log L)$ by Mertens and the interval endpoint error $O(1)$ after summing up to $x$. Hence only $o(x)$ sources omit more than $L^{1/8}$ prime divisors. Remove at most that many disjoint pairs. On the remaining pairs, the difference of the truncated vector must land in a box of $O(L^{1/4})$ atoms about $(k_1d,k_2d)$. Across all $H$ shifts, the number of such candidate pairs is at most $O(xH(L^{-3/4}+L^{-4}))=o(x)$. This supplies an obstruction for two independent exact prime marks at the scalar shift scale. The fixed squarefull part in Section 2 contributes a constant finite mark and avoids this loss.

## 5. Exact controls

The companion program checks the rational cutoff budgets and identity for the overlap coefficient, enumerates CRT hit patterns with shared residues and a prime-power refinement, and checks source disjointness and full-profile matching with actual divisor coefficients at a fixed illustrative cutoff. The program tests the squarefull-part-4 pair $463586983852,463586983860$ by exact trial division of all proposed prime factors and checks the two paired columns. The finite examples test the identities. [Reproduction](../../scripts/phase34_many_source.py)
