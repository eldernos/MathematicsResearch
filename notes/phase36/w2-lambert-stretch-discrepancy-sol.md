# Binary discrepancy bounds for ordinary E(4), E(8) and E(16)

For an integer $Q>1$ let $E(Q)=\sum_{n\ge1}(Q^n-1)^{-1}$. Write $D^+(x;2)$ for the limsup of the extreme interval discrepancy of $\{2^jx\}$, $0\le j<N$, tested on half-open intervals of $[0,1)$. The lower frequency of a word is its liminf over all prefixes.

**Paper proof.** For ordinary $E(4)$, $E(8)$ and $E(16)$, respectively, each of `01` and `10` has lower frequency at least $11102/10^6$, $25078/10^6$ and $31343/10^6$. The upper discrepancies satisfy

~~~math
\begin{aligned}
D^+(E(4);2)&\le \frac{24349641781}{26214400000}<0.929,\\
D^+(E(8);2)&\le \frac{111175689}{128000000}<0.869,\\
D^+(E(16);2)&\le \frac{27003721}{32000000}<0.844.
\end{aligned}
~~~

**Finite certificate.** The companion script verifies the constants with integers and rational numbers. The arithmetic inputs are the published prime Mertens estimates used in GF-106, the GF-36 popcount mean, and GF-106's square-weight comparison and local inversion. The bounds are unconditional and concern the unsigned series in radix 2. Binary simple normality of $E(4)$ remains **Open**. Cross-model review is not independent human peer review. [Exact replay](../../scripts/phase36_w2_lambert_discrepancy.py) · [GF-106 pair comparison](../phase31/reviews/ordinary-e4.md#independent-square-weight-proof-with-a-numerical-constant) · [GF-36 mean](../phase24/dense-digit-mass-and-lambert.md)

## Retaining a second bit

Fix $k\ge2$, set $M=\lfloor N/k\rfloor$ and write $E(2^k)=\sum_{n\ge1}\tau(n)2^{-kn}$, with $\tau$ the divisor count. The least set bit of source $n$ is at $q(n)=kn-v_2(\tau(n))$. Fix $P=65536$, an exponent cap of 24, and $z=M^{1/J}$ with $J$ fixed. A source is capped if $v_p(n)<24$ for all $p\le P$. Keep a capped source if it has no square divisor $p^2$ with $p>P$ and its product of prime divisors in $(P,z]$ is at most $M^{1/8}$.

For capped sources put $F(n)=\sum_{p\le P}v_2(1+v_p(n))$ and let $s(n)$ be the largest set-bit index of the odd part of $\prod_{p\le P}(1+v_p(n))$ reduced modulo 32. Then $0\le s(n)\le4$. Both $F$ and $s$ are periodic on the capped set with a common fixed modulus supported on the primes through $P$. Write $U(n)$ and $Y(n)$ for the numbers of distinct prime divisors in $(P,z]$ and $(z,M]$, respectively. At a kept source the columns $q(n)$ and $q(n)-s(n)$ really are set bits, and their approximations $q_0(n)=kn-F(n)-U(n)-4$ and $q_0(n)-s(n)$ undergo the same translation $4-Y(n)$. When $s(n)=0$ this uses one bit.

For a width $G$ use $w_i=\min(2i-1,2(G-i)+1,\mathrm{cap})$ on $1\le i\le G$ and zero elsewhere. At a window starting after $j$, a source with $i=q_0(n)-j$ and mark $s$ contributes the larger of $w_i$ and $w_{i-s}$. In the corrected count it contributes the larger of those weights whose corresponding true bit stays in the window. Define $L_s=\sum_i\max(w_i,w_{i-s})$ and $B_s=\sum_i\max(w_i,w_{i-s})^2$. For the weights used below the sum over starts of the score lost under any shift $h$ is at most $h^2$, for every $s\in\{0,1,2,3,4\}$. The check enumerates $|h|\le G+s$ and uses $L_s\le(G+s+1)^2$ for larger shifts. Counting the maximum once per source gives a bigger witness in the first moment while accounting for both bits in the diagonal term.

Let $p_s$ be the period density of capped sources of mark $s$, and write $L_*=\sum_s p_sL_s$, $B_*=\sum_s p_sB_s$, $L_{\max}=\max_s L_s$. The exact CRT distribution of the odd part modulo 32 is the multiplicative convolution, over $p\le P$, of the valuations $0\le e<24$ having masses $(1-1/p)p^{-e}$ and residues $\operatorname{odd}(e+1)\bmod32$. The certificate rounds each convolution down on a $2^{-56}$ grid, using the rounded-down lower masses for $L_*^{\rm lo}$ in the first moment and adding the total missing mass $(1-\sum_s p_s^{\rm lower})$ at $L_{\max}$ (respectively $\max_s B_s$) to form $L_*^{\rm up}$ and $B_*^{\rm up}$ in the second moment. This also covers the cap exclusions in the second-moment constants.

## Occupancy at fixed stretch

Let $\epsilon$ bound the upper fraction of sources whose middle product exceeds $M^{1/8}$, $S$ be an upper sieve factor, and $A$ bound $\limsup_M M^{-1}\sum_{n\le M}(4-Y(n))^2$. The lower mean corrected score and the upper mean square before correction, with windows averaged over $0\le j<N$, satisfy

~~~math
\liminf_N \mathbb E_N Z_j\ge\frac{L_*-(P^{-1}+\epsilon)L_{\max}-A}{k},\qquad
\limsup_N\mathbb E_N (Z_j^*)^2\le\frac{B_*}{k}+S\frac{L_*^2}{k^2}.
~~~

For the first inequality each interior capped source supplies $L_s$ across all starts before exclusions and displacements. Large-prime squares exclude at most a fraction $\sum_{m>P}m^{-2}\le P^{-1}$. Charge product exceptions at $L_{\max}$ each and the displacements over all sources using the edge bound. A bounded number of initial sources and at most $O_k(\log M)$ end sources affect these mean estimates. All parameters are fixed before $N\to\infty$.

For the second inequality the same-source term is at most $\sum_s M p_s B_s+o(M)$ before division by $N$. For the distinct-source term, fix the residues $a,b$ of the two sources modulo the mark period $D$, and separate the source pairs by a positive distance $d\equiv b-a\pmod D$. If their approximate columns differ by $h$, the overlap of their two kernels is a nonnegative finite autocorrelation with total mass $L_{s(a)}L_{s(b)}$ when summed over $h$. The upper comparison in GF-106 for the ordered argument $kd+F(a)-F(b)-h$ applies on the progression of the first source (handling shared middle primes $p\mid d$ in the uniform local inversion, where $p\mid d$ leaves $U(n+d)-U(n)$ unchanged and enters the $O(\omega(d)/P)=o(1)$ relative perturbation). All middle moduli are coprime to $D$. Its CRT main-term count has prefactor $M/D$, and summing the absolute CRT errors over the fixed progressions and $d=O(\log\log M)$ is $o(M)$. On the progression of $d$, the GF-106 Gaussian atom sum tends to $1/(2kD)$, uniformly for the finitely many fixed arguments after subtracting $kd$. This is the one-sided Gaussian Riemann sum with mesh $kD/\sqrt{\log\log M}$, with the same exponential tilt for the tail. Beyond the logarithmic cutoff, a contributing pair forces more than $10\log\log M$ middle factors in its later source, up to a fixed additive constant, and the GF-106 divisor-moment estimate gives $o(M)$. Summing over $a,b,h$, doubling the positive separations, and dividing by $N\sim kM$ gives $S L_*^2/k^2$. This accounts for coincident approximate columns as well. [GF-106 Gaussian normalization](../phase31/reviews/ordinary-e4.md#the-factor-of-two-in-the-second-moment) · [GF-144 weighted comparison](../phase34/lambert-discrepancy.md#weighted-occupancy-of-the-ordinary-least-bit-arrivals)

For the numerical losses let $B(t)=\sum_{m\ge1}t^m/(m!m)$. Weighted prime Mertens and expansion of the positive prime-product moment give $\epsilon\le\exp(B(t)-tJ/8)$. In the GF-106 square-weight sieve the missing main-term proportion from products above $M^{3/16}$ is at most $\exp(2B(t)-3tJ/16)$ in the limit, since the inclusion probabilities are at most $2/p$. These estimates are uniform over the compared progressions and shifts. They keep the same square-weight support and CRT errors. Use $t=11/4$ and $19/8$, respectively. [Exponential sieve truncation](w1-lambert-ordinary-sol.md#3-exponential-sieve-truncation-and-quantitative-recovery)

The first moment of $Y$ tends to $\mu=\log J$. For the second factorial moment, use the prime pairs $p,q>z$ with $pq\le M$ and the bound $1/(pq)$ for their density. Partition the logarithmic coordinates into cells $(i/1024,(i+1)/1024]$, starting at $i=\lceil1024/J\rceil$. Each cell has limiting harmonic mass $\log(1+1/i)\ge2/(2i+1)$. Ordered cell pairs with $i+j\ge1024$ consist entirely of impossible prime products. Subtracting a rational lower sum $V$ for their mass from $\mu^2$ yields $\limsup\mathbb E_M(4-Y)^2\le\mu+(4-\mu)^2-V$. This displacement estimate uses the full source average. [Wave I displacement estimate](w1-lambert-ordinary-sol.md#4-the-discrepancy-calculation)

Cauchy–Schwarz and $0\le Z_j\le Z_j^*$ now give lower occupancy $O$ for true raw windows whenever

~~~math
O\le\frac{(L_*-(P^{-1}+\epsilon)L_{\max}-A)^2}{kB_*+S L_*^2}
~~~

and the displayed numerator before squaring is positive. For $k=2,3,4$ take $(G,\mathrm{cap},J)=(16,19/2,44),(11,7,43),(10,6,42)$. The corresponding upper $\epsilon$ are $243,343,483$ in millionths. One may take $S=(1-s_0)^{-1}$ with $s_0=75,117,182$ in millionths, and $A=22367,22241,22143$ in ten-thousandths. The resulting $O$ strictly exceeds $1.339116/k+(G-1)c$ for the respective transition floor $c$ in the theorem.

## From carry charges to the interval bound

Let $R_j$ count raw bits with multiplicity, $d_j$ be the canonical binary digits, and $c_j=\lfloor\sum_{i\ge1}2^{-i}R_{j+i}\rfloor$ the carries. The recurrence $R_j+c_j=d_j+2c_{j-1}$ gives $N^{-1}\sum_{j<N}(d_{j+1}+c_j)=C/k+o(1)$ with $C\le1.339116$. The end carry is $O_k(\log(N+2))$ by the full geometric tail. An occupied raw window after $j$ either contains a completed one or has $c_j\ge1$. Indeed with $c_j=0$ and $G$ output zeros, the recurrence forces the entire raw window to be empty. The output-hit starts are the ones and the last $\min(m,G-1)$ zero starts of each complete zero run of length $m$, up to bounded boundary terms for this capped count.

The exact B2 accounting leaves an extra charge of $N^{-1}\sum (c_j-1)_+$ and the fraction with $c_j\ge1,d_{j+1}=1$. Both are nonnegative. Keeping just this sign information gives $\sum_m\min(m,G-1)\ge (O-C/k-o(1))N$. Thus each transition liminf is at least $c$. For $1\le r\le G-1$, take the last $\min(m,r)$ zeros of each run and the last one of the following one run. They are distinct phases at circle distance at least $2^{-r-1}$ from zero. Their number per run is at least $(r+1)\min(m,G-1)/(G-1)$, so their lower density is at least $(r+1)c$. The synthesis uses no numerical lower bound on either extra B2 charge. [B2 exact chain](w1-lambert-structural-sonnet.md#1-the-exact-stationary-calculus-track-b)

For an arc of length $\ell<1/3$ containing $H$ consecutive doubling phases, lift the phases to the arc. The integers $2v_i-v_{i+1}$ must all be the same, because their range has length at most $3\ell$. The distance of $v_0$ to this integer is at most $\ell/(2^{H-1}-1)$, so the whole arc has circle distance at most $\ell/(1-2^{1-H})$ from zero. Without such a chain there is at least one excluded phase per disjoint block of $H$ shifts. Consequently whenever $\ell<(1-2^{1-H})2^{-r-1}$, the excluded fraction is at least $\min(1/H,(r+1)c)-o(1)$. This argument also applies to open or half-open choices of the short arc. [GF-118 short-arc argument](../phase33/ordinary-lambert.md#a-sharper-binary-bound-for-e4)

For each $\ell$ take the maximum of these lower bounds for $2\le H\le32$ and $1\le r\le6$, using zero when no test applies. An interval excess has gap from one at least this maximum plus $\ell$. The minimum is attained at a threshold or at zero because between thresholds the maximum is constant. Test the strict inequalities at their breakpoints. Lengths $\ell\ge1/4$ already have gap at least $1/4$. There are finitely many tests, so the $o(1)$ is uniform in the arc. Passing to the half-open circle complement controls interval deficits as well, establishing the bound for the two-sided extreme interval discrepancy $D^+$. Exact evaluation gives the three fractions in the theorem.

## Comparison with earlier bounds

GF-42 supplies strict upper binary discrepancy at $k\ge3$. GF-106, GF-118, GF-144 and GF-164 quantify the ordinary $E(4)$ case, with the last giving $D^+\le9705969/10240000<0.94785$. Wave I Track B gives $D^+(E(4);2)<0.9305$ and $10776/10^6$ for the transitions. GF-114's $D^+(E(8);4)\le1-3/80000$ concerns radix 4. The new estimates strengthen the registered upper binary bounds for $E(4)$, $E(8)$ and $E(16)$, and improve Wave I's $E(4)$ estimate. Sonnet's suggested $E(8)$ transfer was conditional and its $0.01671$ floor (below $1/59$) alone cannot certify $0.9$ by a transition-only argument. Here the proved $E(8)$ transition floor is $25078/10^6 > 1/59$, and the discrepancy proof uses the full capped run count. [Registry](../../docs/results.md) · [Wave I ordinary Lambert note](w1-lambert-ordinary-sol.md) · [R4 review](reviews/r4-sonnet-tracks-be-sol.md) · [R7 review](reviews/r7-stretch-closure-sonnet.md)
