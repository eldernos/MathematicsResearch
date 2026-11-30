# Quantitative audit of the ordinary Lambert value E(4)

**Verdict — confirmed with one formula correction.** For the binary digits of $x=E(4)=\sum_{m\ge1}(4^m-1)^{-1}$, the lower frequencies of both $01$ and $10$ are at least $2^{-17}$. Their sum gives transition lower density at least $2^{-16}$ and the stronger extreme interval discrepancy bound $D^+(x;2)\le 1-2^{-16}$. These are **Paper proof** results. The malformed coprimality condition in the square weight is recoverable, with no downgrade to the numerical conclusions. Binary simple normality remains **Open**. Reviewed at commit 25f7151. [Referee report](ordinary-e4.md) · [Phase 31, F4](../lambert-reciprocal.md)

## 1. Optimal upper-sieve weights — correct after inversion

Fix a positive shift $a$. For a retained pair $m,m+a$, prescribe the coprime products $u_1,u_2$ of their respective primes in $(P_0,z]$ that do not divide $a$. This prescribes one residue class modulo $q=u_1u_2$. Let $P$ be the product of the primes in $(P_0,z]$ coprime to $aq$. Each excludes the two distinct roots $0,-a$. Put $g(p)=2/p$, $h(p)=g(p)/(1-g(p))$ and extend both functions multiplicatively to divisors of $P$, with value 1 at 1. Set $\mathcal D=\{d:d\mid P,\ d\le Y\}$ and $H_Y=\sum_{d\in\mathcal D}h(d)$. The cutoff $P_0=128$ ensures $p>2$. At $p=2$ an odd shift covers both residues and $h(2)$ would be undefined. For an even shift the two roots coincide there, and primes dividing the shift have already been removed from the difference of prime counts.

Write $W(t)=(\sum_{d\in\mathcal D,\,d\mid t}\lambda_d)^2$, with real weights and $\lambda_1=1$. It majorizes the coprimality indicator pointwise. For $t=m(m+a)$ its main quadratic form is $Q=\sum_{d,e\in\mathcal D}\lambda_d\lambda_e g([d,e])$, where brackets denote the least common multiple. Put $z_l=\sum_{d\in\mathcal D,\,l\mid d}\lambda_d g(d)$. Expanding $1/g(\gcd(d,e))=\sum_{l\mid\gcd(d,e)}1/h(l)$ gives $Q=\sum_l z_l^2/h(l)$. Inversion at 1 gives $\sum_l\mu(l)z_l=1$, so Cauchy–Schwarz gives $Q\ge 1/H_Y$. Equality uniquely requires $z_l=\mu(l)h(l)/H_Y$. Inverting at each $d$ gives the signed optimal weights

~~~math
\lambda_d=
\frac{\mu(d)h(d)}{g(d)H_Y}
\sum_{\substack{b\mid P,\ b\le Y/d\\ \gcd(b,d)=1}}h(b)
\qquad(d\in\mathcal D).
~~~

Take $\lambda_d=0$ off $\mathcal D$. The coprimality restriction comes from writing a squarefree multiple of $d$ as $db$. For each admitted $b$ and $e\mid d$, the products $eb$ all belong to $\mathcal D$ and $\gcd(eb,d)=e$ recovers the pair. Their total mass is the inner sum times $\sum_{e\mid d}h(e)=h(d)/g(d)$. It is at most $H_Y$, proving $|\lambda_d|\le1$.

## 2. The factor 48/47 and the CRT remainder — confirmed

For $H_\infty=\prod_{p\mid P}(1-g(p))^{-1}$, independent inclusion of each $p$ with probability $g(p)$ gives its random product $T$ the law $\Pr(T=d)=h(d)/H_\infty$. With $Y=M^{3/16}$ and $z=M^\eta$, the prime sum $\sum_{p\le z}(\log p)/p=\log z+O(1)$ gives $\mathbb E\log T\le 2\eta\log M+O(1)$ uniformly in the deleted primes. Markov's inequality at $\log Y$ gives $H_Y/H_\infty\ge 1-32\eta/3-O(1/\log M)$. At $\eta=1/512$ this is $47/48-O(1/\log M)$. The upper main term is thus bounded by $(48/47+o(1))(M/q)\prod_{p\mid P}(1-2/p)$. The error term matters in a finite-$M$ estimate.

For $l=[d,e]$, CRT gives $2^{\omega(l)}$ residue classes modulo $ql$ within the selected progression for which $l\mid m(m+a)$. Counting through $M$ differs from $(M/q)g(l)$ by at most $2^{\omega(l)}$. The absolute remainder after expanding the square is bounded by

~~~math
\sum_{d,e\in\mathcal D}2^{\omega([d,e])}
\le \left(\sum_{d\le Y}2^{\omega(d)}\right)^2
\ll Y^2(1+\log Y)^2 .
~~~

Here $2^{\omega(d)}\le\tau(d)$. Good pairs have $q\le M^{1/4}$, giving $O(M^{1/4}\log M)$ ordered factorizations in all per shift. There are $O(\log\log M)$ shifts below the shift cutoff and the triangular weights are bounded for fixed window parameters. The total error is $O(M^{5/8}(\log M)^3\log\log M)=o(M)$.

## 3. Finite rational checks of the actual weights — passed

**Finite certificate.** On Hail I used exact fractions on each subset of $\{3,5,7\}$ and on the two further sets $\{5,7,11\}$ and $\{131,137,139\}$. For each product $P$, take the distinct cutoffs $s$ and $\max(1,s-1)$ for $s\mid P$. All 76 cases satisfied the signed inversion, the coefficient bound, the product law, and the independent optimality test $\sum_e\lambda_e g([d,e])=0$ for $d>1$, with $1/H_Y$ at $d=1$. A separate test rejected 2 and enumerated its two residues for each shift parity.

For $P=105$, $Y=15$, the divisors $1,3,5,7,15$ have weights $(27,-25,-25,-7,25)/27$, with $H_Y=27/5$. The first two checks below can be reproduced by evaluating $W(n(n+1))$ for $0\le n<105$.

- The full-period mean is $5/27$, while the fraction surviving the sieve is $1/7$. Conditional on $3\mid n(n+1)$ the mean is $10/729$, and conditional on avoidance of 3 it is $385/729$. Their mixture with probabilities $2/3,1/3$ recovers $5/27$.
- Conditioning instead on $\gcd(n,105)=1$ gives mean $515/1458$. Only $-1$ is a root among the $p-1$ allowed residues at each prime. The kernel of this conditional form is $\prod_{p\mid[d,e]}1/(p-1)$. In the actual CRT progression the unassigned primes are unrestricted and the upper form uses $\prod_{p\mid[d,e]}2/p$. The sieve supplies an upper bound on joint arithmetic counts.
- For $1\le n\le54321$, $11\mid n$, $13\mid n+1$, direct counting gives 380 progression members and 53 survivors. The sum of the squares is $16828/243$, its main term is $(54321/143)(5/27)=90535/1287$, and their signed difference is $-38041/34749$. The absolute CRT envelope using the five supported divisors is $11^2=121$. For $\{131,137,139\}$ at $Y=139$, the exact relative factor is $H_\infty/H_Y=2494633/2493021$.

## 4. Window coverage — confirmed for all prefixes

Take $k=2$, $P_0=128$, $K=256$, $\eta=1/512$, $B=768$ and $G=8192$. Write $M=\lfloor N/k\rfloor$. Excluding large squared prime divisors costs at most $\sum_{n>128}n^{-2}\le1/128$. The small-prime displacement has mean at most $\sum_{j=1}^{127}1/j<6$, so the cutoff $K$ costs at most $6/256$. Excluding middle-prime products above $M^{1/8}$ costs at most $8\eta+o(1)$ by the logarithmic prime sum. Thus the retained lower fraction is at least $a_0=61/64$.

Let $Z$ count retained anchors $km-v_2(\tau(m))$ in a length-$G$ window with uniform start in the first $N$ columns. The first moment has liminf at least $a_0G/k$. For the second moment the diagonal costs at most $G/k$ in the limit. In a retained pair the displacement outside the middle primes lies in $[0,B]$ at each source, since at most $\lfloor1/\eta\rfloor$ prime factors exceed $z$ and each is simple. Their difference therefore enlarges the triangular overlap width to $U=G+B$. For $L=\log\log M$, shifts above $a_*=\lceil(10L+U)/k\rceil$ cost $o(M)$ before normalization. The later source $n$ then has $\omega(n)>10L$, occurs in $O_{G,B,k}(1+\omega(n))$ shifts, and $\sum_{n\le M}4^{\omega(n)}\le\sum_{n\le M}\tau_4(n)\ll M(\log M)^3$. The tail gains a factor $2^{-10L}$ by bounding $1+\omega(n)\ll2^{\omega(n)}$.

For $a\le a_*$ the factor $q^{-1}\prod_{p\mid P}(1-2/p)$ is exactly the independent model probability of the prescribed pair of prime sets. Extending the nonnegative sum to all choices gives a signed prime count $S_a$ with local probabilities $1/p,1-2/p,1/p$ on $-1,0,1$ at $P_0<p\le z$, $p\nmid a$. The sum of $1/p$ over these primes is $L+o(L)$ uniformly. For fixed integer $t$, Fourier inversion gives a Gaussian mass $(4\pi L)^{-1/2}\exp(-(ka-t)^2/(4L))+o(L^{-1/2})$ uniformly for $a\le A\sqrt L$ with fixed $A$. The characteristic product rescaled by $v=y/\sqrt L$ tends to $e^{-y^2}$ and is dominated by $e^{-c y^2}$ on $|y|\le\pi\sqrt L$. Tilting by $1/\sqrt L$ keeps the moment generating function bounded and the inversion integral $O(L^{-1/2})$ since each tilted variable has mass bounded below at zero and mass $\gg1/p$ on the two signs. This bounds the remaining sum by $O_k(e^{-kA})$ for fixed $t$. Integrating the Gaussian on the positive half-line thus gives $\sum_{1\le a\le a_*}\Pr(S_a=ka-t)\to1/(2k)$.

The two orders of each pair cancel this factor of two. The triangular weights sum to $U^2$, and division by $N=kM+O(1)$ supplies the second $1/k$. Thus $\limsup\mathbb E Z^2\le G/k+(48/47)U^2/k^2$. Cauchy–Schwarz gives the occupied-window lower fraction

~~~math
\liminf_{N\to\infty}\Pr(Z>0)
\ge \frac{(61/64)^2}{2/8192+(48/47)(35/32)^2}
=\frac{174887}{235247}.
~~~

## 5. Word frequencies and discrepancy — confirmed and strengthened

For the ordinary coefficients $\tau(n)$, a dead column has no arriving bit and zero incoming carry from the entire tail. The carry identity bounds the upper nondead fraction by $C/2$, where $C$ is the mean of the binary popcount of $\tau(n)$. On Hail the Phase 24 coefficient certificate reproduced $1.339103\le C\le1.339116$. Each anchor is a genuine set bit of $\tau(n)$. If the window following a dead zero contains an anchor, the carry identity forces a one within its next $G$ digits. Subtracting the nondead upper fraction leaves a lower fraction of charges at least

~~~math
\frac{174887}{235247}-\frac{1339116}{2000000}
=\frac1{16}+\frac{1336275837}{117623500000}.
~~~

Only the last $G$ zeros of a run can be charged. Discarding incomplete windows and the boundary runs costs $O(G)$ charges. Each remaining run supplies one start of each orientation. Dividing $1/16$ by $8192$ gives $2^{-17}$ for each liminf. The start sets for $01$ and $10$ are disjoint, even when their two-digit windows overlap. Their union gives the transition count, up to one final start in the orbit convention. Writing $\rho$ for the transition lower density, the kernel-verified transfer $D^+\le\max(2/3,1-\rho)$ gives $D^+(E(4);2)\le1-2^{-16}$. The earlier one-orientation discrepancy bound is valid and weaker. [Phase 24 coefficient certificate](../../../scripts/phase24_digit_mass.py) · [Sharp discrepancy transfer](../../../NormalityChecker/SharpDiscrepancy.lean#L137)

**Longer words — confirmed.** For each fixed $r\ge2$, the zero runs shorter than $r$ cost at most $(r-1)/r$ times the fraction of length-$r$ windows meeting a one, up to a prefix endpoint term. The Phase 31 coefficient check reproduced the constant in the upper bound $(r+0.436088)/k$ for this window fraction. At $k=r+1$ the resulting positive margin $\delta$ satisfies $k\delta=0.224796+0.436088/r$. For arbitrary desired coverage the same sieve permits $P_0,K$ large, then $\eta$ small and $G$ large compared with $B,k$ before taking the prefix limit. A fixed $G(r,k)$ with empty fraction below $\delta/2$ gives positive lower frequencies for $0^r1$ and $10^r$ at every $k\ge r+1$. The explicit $2^{-17}$ above concerns $r=1,k=2$. [Window and carry checks](../../../scripts/phase31_lambert_reciprocal.py)

**Additional finite checks.** Exact upward rounding of the review's shorter Euler products gave $1.415223$ for the popcount majorant and $2.111057$ for the mean odd part, also confirming the weaker $2^{-18}$ per orientation. Independently enclosing the original reciprocal sum at $4093+32$ bits and enumerating raw divisor-count bits reproduced 1,369 dead columns, 1,120 internal $01$ starts and 1,119 internal $10$ starts in the first 4,093 digits of $E(4)$. These are finite measurements. Cross-model review is not independent human peer review.
