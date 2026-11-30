# The prescribed Taylor state for ln 2

At the offset-two Taylor state of $x=\ln 2$, the dyadic mean hypothesis $2^{-k}\sum_{8\le n<2^k}\theta_n\le 0.8265+o(1)$ would imply $D^+(x;2)\le 0.9999$ on ordinary prefixes. The hypothesis is **Open**.

A new **Paper proof** using the prime-centered forms of GF-72 gives the bare dyadic exponent $K=3.376665$, improving $3.377684$. In particular, for every $\epsilon>0$ and all sufficiently large $n$,
$$
\min_{\ell\in\mathbb Z}|\theta_n+R_n-\ell|\ge 2^{-(K-1+\epsilon)n}.
$$
For the collision $Q_4(N)$ of the last two bits of the rational integer prefix, this gives $\liminf N(1-Q_4(N))/\log_2N\ge 2/\log_2 K>1.13921$. The proportional windows of length $n$ containing a nonneutral step have lower density at least $200000/475333>0.420757$. The prime number theorem is an **External input**. Rational enclosures for the constants and computations on the prescribed state are **Finite certificate** evidence. [GF-72, Theorem D3.1](../phase28/classical-expansion-exploitation.md) · [GF-120](../phase33/log-two.md)

## Taylor state and the dyadic mean

Let $B=2^k\le n<2B$, $m=n-k+2$, $S_m=\sum_{j=1}^m2^{-j}/j$, $P_n+\theta_n=2^nS_m$, and $R_n=2^n(x-S_m)$, where $P_n$ is the integer part. The initial condition at $n=8$ is $(P_8,\theta_8)=(177,23/105)$. Write $y_n=\{2^nx\}$, $d_n=\lfloor 2y_n\rfloor$ and $c_n=\mathbf 1_{y_n<R_n}$. The outgoing innovation and forcing are
$$
a_n=P_{n+1}-2P_n=\lfloor2\theta_n+\beta_n\rfloor,\qquad
\theta_{n+1}=2\theta_n+\beta_n-a_n,\qquad R_{n+1}=2R_n-\beta_n .
$$
Here $\beta_n=B/(4(m+1))$ except at $n=2B-1$, where $m(n+1)=m(n)$ and $\beta_n=0$. GF-88 gives $1/8<R_n<4/15$ for $n\ge8$. The term $a_n=1$ is neutral, and $c_n=1$ implies $d_n=0$. [GF-88 calibration and recurrence](../phase30/log-two-innovations.md) · [GF-99 signed mean](../phase31/log-two-arithmetic.md#4-the-signed-mean-and-the-rational-phase-mass)

Let $V(N)=\#\{8\le n<N:R_n\le y_n<1/2\}$. On every interval $[s,t)$ with $s\ge8$, the carry identity $a_n=d_n+2c_n-c_{n+1}$ and the rational recurrence give
$$
\begin{aligned}
\sum_{s\le n<t}(1-a_n)&=V(t)-V(s)+c_t-c_s,\\
\sum_{s\le n<t}a_n&=\sum_{s\le n<t}(\theta_n+\beta_n)+\theta_s-\theta_t.
\end{aligned}
$$
Every visit in $V$ starts a true word $01$ or $001$, so it lies on one of the last two zeros of a run. Each completed zero run has one change entering it and one leaving it. The changes alternate, so the number of zero runs is at most $(\chi_N+1)/2$ up to a bounded endpoint error, where $\chi_N$ counts binary digit changes up to $N$. Thus $V(N)\le\chi_N+O(1)$. The upper bound in CC-04 is $D^+(x;2)\le\max(2/3,1-\liminf\chi_N/N)$. [CC-04](../../NormalityChecker/SharpDiscrepancy.lean)

On $[B,2B)$ the forcing sum is $(B/4)\ln 2+O(k+1)$. Indeed, away from the hold the summand differs from $B/(4n)$ by $O(k/B)$, and the hold changes one bounded term. Summing completed blocks gives $B^{-1}\sum_{8\le n<B}\beta_n=(\ln 2)/4+O(k^2/B)$. Thus the proposed mean bound $0.8265=1653/2000$ gives
$$
\liminf_{k\to\infty}\frac{V(2^k)}{2^k}
\ \ge\ \delta=\frac{347}{2000}-\frac{\ln 2}{4}.
$$
The exact neutral real orbit $\theta_n=1-R_n$ has dyadic mean $1-(\ln 2)/4+o(1)$ by the same two identities. For $B\le N<2B$, monotonicity gives $V(N)/N\ge V(B)/(2B)$. Therefore
$$
D^+(x;2)\le 1-\frac{\delta}{2}=\frac{3653}{4000}+\frac{\ln 2}{8}<0.9999 .
$$
In this formula $1-\delta/2>2/3$. The strict numerical inequality only requires $\delta/2>1/10000$. Use $\ln 2<1733/2500$, which follows by taking the first three terms of $2\sum_{j\ge0}3^{-(2j+1)}/(2j+1)$ and bounding the tail by $2/[7\cdot3^7(1-1/9)]$. The exact replay separately encloses $\delta/2$ from below by $0.000106602429$ using a finer series bound. A small improvement uses both dyadic endpoints. For every $0<b<\delta$, eventually $V(N)\ge\max(bB,2bB-(2B-N))$, since $V$ increases by at most one per step. Division by $N$ and minimization at $N=(2-b)B$ give ordinary lower density at least $\delta/(2-\delta)$.

## Approach 1. Prime-centered approximation on the actual phase

For a real shift $2^n x$ the distance to an integer is exactly $\|\theta_n+R_n\|$. GF-72 D3.1 applies to the actual sum from which this phase is taken. Use its proportions $(A,B_0,C)=(3/4,3/4,1/2)$, with $B_0$ denoting the exponent proportion in that theorem, and prime scale $\lambda=916371/10^6$. If $p$ is the first prime above $\lfloor\lambda n\rfloor$, choose $b=\lfloor 3p/4\rfloor$, $c=\lfloor p/2\rfloor$, $a=p-b+c$ and $M_0=a-c=p-b$. Then $M_0<n$ for all sufficiently large $n$. The final term in the integration-by-parts expansion has a simple $p$-pole in the rational coefficient, surviving the Lucas content division. An integer comparison value has no such pole. As in GF-72, the positive margin clears the tail, so the rational coefficient yields an Archimedean lower bound. The argument works even for comparison values with denominator dividing $\operatorname{lcm}(1,\ldots,\lfloor\alpha n\rfloor)$ for any fixed $\alpha<\lambda$.

The Lucas content exponent $\Delta$ is the integral of $u^{-2}$ over $2\{3u/4\}<\{u/2\}$. It is a union of translates by $4j$ of $(4/3,2)$ and $(8/3,3)$, up to endpoints. On each interval in the partition with cuts $0,1,4/3,2,8/3,3,4$, substituting the constant integer parts gives this description directly. For $(a_0,b_0)$ equal to either active interval, the contribution from period $j$ is $f(j)=1/(4j+a_0)-1/(4j+b_0)$. For every integer $M\ge1$,
$$
\frac{b_0-a_0}{4(4M+b_0)}
\ \le\ \sum_{j\ge M}f(j)\
\le f(M)+\frac{b_0-a_0}{4(4M+a_0)} .
$$
Indeed $f$ is positive decreasing, and on $[M,\infty)$ it lies between $(b_0-a_0)/(4u+b_0)^2$ and $(b_0-a_0)/(4u+a_0)^2$. This enclosure recovers the leading term of the tail on both sides. The exact script with $M=500$ gives $\Delta\in[0.350224180346,0.350224464491]$. Its saddle enclosures use the two roots $(13\pm\sqrt{73})/8$ in GF-72, with $g_I\ge1.232893800884$ and $g_A\le1.321231077635$. Substitution gives
$$
\lambda(g_I+\Delta-1+(\ln 2)/4)-\ln 2>2\cdot10^{-7},
\qquad
1+\lambda\left(\frac{1+g_A-\Delta}{\ln 2}-\frac14\right)
\le3.376664890133<K.
$$
This changes the tail certification and the prime scale in GF-72. It uses the same integral and witnesses. [GF-72 proof and certified expressions](../phase28/classical-expansion-exploitation.md) · [Exact enclosure](../../scripts/phase34_log_two.py)

For the actual state, a constant-digit run $[s,t)$ of leading bits of $y_n$ has $2^{-(t-s+1)}<\|y_s\|<2^{-(t-s)}$. The lower bound on $\|y_s\|$ forces $t/s\le K+\epsilon$ at every sufficiently late run start. By the counting proof of GF-120, the upper density of all-neutral windows of length $\lceil\eta n\rceil$ is at most $(1-\eta/(K-1))_+$. For $\eta=1$ its complement has the claimed lower bound. Also $\liminf\chi_N/\log_2N\ge1/\log_2K$. If $u_N$ is the fraction of $P_n\bmod4\ne3$ on $8\le n<N$, GF-120 gives $(N-8)u_N\ge\chi_N-O(1)$. Along a subsequence where $N(1-Q_4(N))/\log_2N$ is bounded, $Q_4\to1$ and the other three atoms have individually bounded mass away from one, so $u_N\to0$. The inequality $1-Q_4\ge2u_N(1-u_N)$ then yields the claimed two-bit coefficient. This collision is on the **prescribed** orbit. [GF-120 run and residue proofs](../phase33/log-two.md)

## Approach 2. Exact counts in a grid of rational initial phases

Take $B=2^k$ with $k\ge4$, $s=B+k$, $h=B/4$, $W=2h$. Every sampled $n\in[s,s+W)$ lies in the block, has $m(n)\ge B$, and satisfies $R_n<B/[4(m(n)+1)]<1/4$. Set $Q$ equal to the odd part of $\operatorname{lcm}(1,\ldots,\lfloor m(s)/2\rfloor)$. Consider the $Q$ rational seeds $z_j=\{\theta_s+j/Q\}$ for $0\le j<Q$, with $j=0$ the prescribed state. Follow the exact Taylor forcing from each seed. The perturbation at shift $n$ is $2^{n-s}j/Q$ modulo one. It is integral at every prime $p>m(s)/2$, including later entering primes and the paired top-band primes of GF-99 for $s\le n<t$. The rational grid thus tests variation conditional on these residues. [GF-99 paired-prime proof and reset controls](../phase31/log-two-arithmetic.md#7-global-run-coverage-and-the-remaining-reset-models)

Let $\theta'_n$ be one of the orbits and $y'_n=\{\theta'_n+R_n\}$. The latter doubles modulo one, and the signed-deficit identity applies to it by taking $c'_n=\mathbf1_{y'_n<R_n}$. At each of the disjoint two-bit slots starting at $s,s+2,\ldots,s+2h-2$, the word $01$ contributes to its visit count $V'$ on the block segment. Let $X$ count those slots. Then
$$
\sum_{s\le n<s+W}(1-a'_n)\ \ge\ V'-1\ \ge\ X-1.
$$
Each length-$W$ binary cylinder contains $Q2^{-W}+O(1)$ points of the translated grid of $y'_s$, with absolute error less than one. On a uniform binary word of length $W$ the slots give a binomial $X$ with parameters $h,1/4$. Since $\mathbb E 2^{-X}=(7/8)^h$, the fraction of grid seeds with $X<h/8$ is at most
$$
(1+2^W/Q)\,2^{h/8}(7/8)^h\ <\ (1+2^W/Q)(24/25)^h.
$$
The prime number theorem gives $\log Q=B/2+o(B)$, so this fraction tends exponentially to zero. This argument uses disjoint slots of a single starting phase and an interval count on the grid.

The same grid contains exponentially many all-neutral seeds. By the weighted integer-prefix identity of GF-99, a $W$-step all-neutral history is exactly one starting interval,
$$
\frac{2^W-1-F_{s,W}}{2^W}\ \le z_j<
\frac{2^W-F_{s,W}}{2^W},\qquad
F_{s,W}=\sum_{i=0}^{W-1}2^{W-1-i}\beta_{s+i}.
$$
The length is $2^{-W}$, and $F_{s,W}=2^W R_s-R_{s+W}$ with the residual bounds puts both endpoints inside $[0,1]$. The grid count is $Q2^{-W}+O(1)=\exp(((1-\ln 2)/2+o(1))B)$. On these seeds $V'\le1$, so $X\le1$. Dividing a weighted ternary prefix equality by two from the last position backwards is what enforces all the neutral labels. Substituting the two low bits of a prefix or an exact rational-phase collision would test different events. In GF-112 the adjacent labels form a stationary two-letter collision test after endpoint pooling. In GF-120 the logarithmic-lag character cancels the seed before its $5/16$ collision law is calculated, and that law is therefore unchanged on the real neutral control.

The gap between the two grid estimates is a localization problem. The exact initial numerator picks one element of the grid, and counting its exceptional elements gives no estimate on the location of that element. The top-band data permit both high signed deficit and completely neutral windows. To reach the dyadic target by this approach, it would suffice to show $X\ge B/32$ on the **actual** orbit in at least one of the seven blocks immediately preceding each sufficiently large dyadic endpoint. Such a block ends below the endpoint, and its visits give normalized dyadic mass at least $1/4096>\delta$. The useful arithmetic target is a bound for disjoint slot failures or for the signed rational floor sum on the actual coupled starts. Any use of residues from early primes across windows must retain the initial numerator and its evolution. [GF-112 adjacent labels](../phase32/coupled-information.md#sharp-two-letter-collision-certificate) · [GF-120 low bits and lag law](../phase33/log-two.md)

## Conditional exponent-two consequence

Assume $\mu(\ln 2)=2$ in the ordinary irrationality-exponent sense. For every $\epsilon>0$ and sufficiently large $n$, $\|2^n x\|\ge2^{-(1+\epsilon)n}$. Indeed, compare $x$ to the nearest integer over $2^n$ using the bound for exponent $2+\epsilon$. Reduction of the denominator can only strengthen the lower bound. Bounded reduced denominators are excluded eventually since the nearest dyadic approximants tend to the irrational $x$. This gives $t\le(2+\epsilon)s$ for sufficiently late constant-digit runs as above. The GF-120 profile with $K=2$ gives upper density $(1-\eta)_+$ for the all-neutral starts of windows of length $\lceil\eta n\rceil$, and eventual absence for each $\eta>1$. At $\eta=1$ the complement has natural density one.

For a direct check at the critical length, a neutral window $[n,2n)$ gives $|\theta_n+R_n-1|<2^{-n}$ by iterating the neutral recurrence. Hence its run satisfies $2^{-J-1}<\|y_n\|<2^{-n}$, where $J=t-n$ is the remaining constant length. This implies $t\ge2n$. In a late eligible run with $t\le(2+\epsilon)s$, starts lie in $[s,t/2]$, giving at most $\epsilon s/2+1$ selected indices. Each completed eligible run also has $t-s\ge s$, so the sum of their starting indices up to a cutoff $N$ is at most $N$. The last partial run adds at most $\epsilon N/2+1$. Taking the run starts large compared with $1/\epsilon$ absorbs the unit rounding losses, and then letting $\epsilon\downarrow0$ proves the density assertion independently. The two-bit logarithmic collision coefficient would become $2/\log_2 2=2$.

For scope, $\kappa=\sum_{j\ge0}2^{-2^j}$ is badly approximable and has $O(\log N)$ binary digit changes. The exponent-two number $16\kappa$ has a $1$ at each sufficiently late position $s=2^j-4$ and its next $1$ at $2s+4$. Thus at those $s$, its true phase lies in $[0,2^{-s-3})$. Set the initial phase of the same forced recurrence to $\{2^8(16\kappa)-R_8\}$. For the next $s$ outgoing steps from such a position, its doubling phase remains below $1/16$, so GF-88's event partition gives neutral labels throughout. This control has infinitely many critical-length neutral starts, zero limiting innovation density, and $D^+=1$. A density-one statement about long windows and an exponent-two input both allow sparse innovations. [GF-28 Kempner–Shallit control](../phase22/classical-targets-and-recon.md) · [Phase 33 preprint status](../consolidation-phase33/external-inputs.md)

The exponent-two input also allows the **maximal dyadic mean** with one common seed and the exact forcing. Use $x^\#=\kappa/8$, whose late ones lie at digit positions $B+3$, and start at $\{2^8x^\#-R_8\}$. Every possible late visit to $[R_n,1/2)$ must start $01$ at $n=B+1$ or $001$ at $n=B$. The first phase is less than $1/4+2^{-B-1}$, while GF-88 gives $R_{B+1}>B/[4(B+5-k)]\ge1/4+1/(4B)$ for $k\ge6$. The second phase is less than $1/8+2^{-B-2}<1/4<R_B$. Thus both types of visit are excluded for large $B$. The signed visit count is bounded, and the two telescopes give the real neutral orbit's dyadic mean $1-(\ln 2)/4+o(1)$, even though there are infinitely many digit transitions. Adding a dyadic rational to $x^\#$ can match any prescribed finite binary prefix and preserves its exponent and the subsequent doubling orbit from that prefix onward. This obstruction uses a changed real seed. [GF-88 tail brackets](../phase30/log-two-innovations.md#1-tail-calibration-at-every-fixed-offset) · [GF-99 signed mean](../phase31/log-two-arithmetic.md#4-the-signed-mean-and-the-rational-phase-mass)

The exponent-two application to $\ln 2$ is **Conditional**. Liu, Jiang and Zhang, arXiv v3 (5 November 2026), Theorem 1 at $r=2$, claims the requisite eventual bound for each exponent greater than two. This note takes the hypothesis explicitly. The verification status of its determinant proof and any formal supplement requires a separate audit. [Pinned version](https://arxiv.org/abs/2610.10192v3)

## Exact replay and remaining targets

Run `python3 -B scripts/phase34_log_two.py` from the repository root. On Hail, the signed identity agreed at every shift $8\le n<8192$ with carries read from an independent outward $2\,\mathrm{atanh}(1/3)$ enclosure. At $N=64,256,1024,4096,8192$ the visit counts were $16,76,328,1357,2711$. The phase mean at $8192$, normalized by $8192$, lies in $[494394,494395]/10^6$. On the segment $s=4108,\ W=2048$ the prescribed state gave 616 visits, including 249 of the 1024 disjoint slots. At $s=20,\ W=8$, direct simulation confirmed the interval count for the full 315-seed grid. These observations certify finite samples. [Replay](../../scripts/phase34_log_two.py)

A fixed positive collision gap, the $0.8265$ dyadic inequality, positive lower word frequencies and strict discrepancy below one for the actual $x$ remain **Open**. The refined comparison excludes slightly more proportional-length windows. To get a fixed-width gap from approximation bounds would require new simultaneous information on many windows of the same arithmetic orbit. To get one from the grid count would require an anchored estimate placing the actual numerator outside enough of the exceptional seed sets. Cross-model review is not independent human peer review.
