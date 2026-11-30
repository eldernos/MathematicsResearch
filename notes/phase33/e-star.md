# A fixed all-prefix digit deficit for the squarefree-index Lambert value

**Theorem (paper proof).** Let $\omega(s)$ be the number of distinct prime divisors, $q(s)=2s-\omega(s)$ and $H=\lfloor\sqrt{\log\log x}\rfloor$. For every sufficiently large integer $x$, the interval $(x/2,x]$ contains at least $c x$ pairwise source-disjoint pairs $s,s+d$ with $1\le d\le H$ and $q(s+d)=q(s)$, for an absolute $c>0$. Consequently there exists $\delta_0>0$ such that for every sufficiently long binary prefix of

~~~math
E^*(4)=\sum_{m\ge1}\frac{\mu(m)^2}{4^m-1}
      =\sum_{s\ge1}2^{-q(s)}
~~~

its one-frequency is at most $1/2-\delta_0$. In particular this number is simply nonnormal in base two. The argument uses elementary CRT sieving, the reciprocal-prime Mertens estimates, Fourier inversion for a product of independent finite distributions and the existing raw-bit carry identity. No numerical value for $c$ is claimed. Cross-model review is not independent human peer review. [GF-41 carry identity](../phase25/e4-carry-correlations.md) · [Earlier published-input vanishing deficit](../phase27/lambert-frontier-continuation.md) · [Earlier external-preprint fixed deficit along dyadic scales](../phase30/arithmetic-applications.md#f1-where-the-fixed-deficit-for-e4-comes-from)

## Why a group of sources can force an exact equality

Set $K=256$, $\beta=1/(10^6K^2)$, $z=x^\beta$, $L=\log\log x$, $b_0=\lfloor L\rfloor$ and $\omega_z(s)=\sum_{p\le z}1_{p\mid s}$. Sample the integer $n$ uniformly in $(x/2,x-H]$. For a $K$-element set $S\subset\{0,\ldots,H-1\}$ require the exact truncated atoms

~~~math
A_S:\qquad \omega_z(n+i)=b_0+2i\qquad(i\in S).
~~~

All these sources have the same truncated arrival $2n-b_0$. Their true arrivals equal $2n-b_0-R_i$, where $R_i=\omega(n+i)-\omega_z(n+i)\ge0$. Distinct true arrivals would require $\sum_{i\in S}R_i\ge K(K-1)/2$. We shall bound the arithmetic conditional mean of that sum on a retained part of $A_S$ by $40K$. This leaves a positive fraction of tuples with a collision. A second moment converts successful tuples to a positive proportion of base integers $n$.

## The model local atoms

Fix any $r\le2K$ distinct offsets $i_1,\ldots,i_r$ in the indicated range. At each $p\le z$ sample a uniform residue modulo $p$, independently across primes. An offset hits if this residue equals $-i_j\bmod p$. Thus several labels may hit at the same small prime, and the product of per-label Bernoulli laws would give incorrect local weights. Write $P_*$ for this model and $A$ for the specified vector of targets $b_0+2i_j$. Uniformly in the offsets, putting $y_j=(b_0+2i_j-L)/\sqrt L$, one has

~~~math
 P_*(A)=L^{-r/2}\left((2\pi)^{-r/2}
         \exp\left(-\frac12\sum_{j=1}^r y_j^2\right)+o(1)\right).
~~~

The same asymptotic holds after fixing the outcome at any one prime, uniformly over its choice and residue. Indeed each coordinate mean is $\sum_{p\le z}1/p=L+O_\beta(1)$. Its variance is $L+O_\beta(1)$. For two distinct labels the primes $p>H$ give covariance $-1/p^2$. Smaller primes cost at most $O(\sum_{p\le H}1/p)=o(L)$. The sum of the third absolute centered moments of the fixed-dimensional vector increments is $O_r(L)$. Taylor expansion of the centered characteristic functions on the scale $1/\sqrt L$ therefore gives the standard $r$-dimensional Gaussian on bounded sets, uniformly. For $p>2(H+r)$ the $r$ hit classes are disjoint and the empty outcome has probability at least $1/2$. Pairing this empty outcome with each hit in the squared modulus gives a product bound

~~~math
 |\phi(\theta)|\le \exp\left(-c L\sum_{j=1}^r(1-\cos\theta_j)\right),
 \qquad\theta\in[-\pi,\pi]^r,
~~~

for all large $x$, using $\sum_{2(H+r)<p\le z}1/p\sim L$. Fourier inversion and Gaussian domination give the stated local formula. Fixing one prime deletes one bounded random vector and adds a fixed one, preserving all estimates. Since $|y_j|\le2+o(1)$, the main factor has a positive lower bound depending on $r$. In particular the ratio of the fixed-prime atom to the unrestricted atom is $1+o(1)$.

Let $D$ be the product of primes $p\le z$ hitting at least one of these offsets. On $A$, the preceding one-prime comparison gives

~~~math
 \mathbb E_*[\log D\mid A]\le(1+o(1))r\sum_{p\le z}\frac{\log p}{p}
  =(1+o(1))r\beta\log x.
~~~

Here the model probability of hitting at a given $p$ is at most $r/p$. Thus when $r=K$, keeping $D\le x^{1/12}$ retains more than $0.99P_*(A)$ for all sufficiently large $x$, by Markov. The cutoff is applied to the full hit product, including the small primes.

## A two-sided CRT comparison at a polynomial cutoff

For these $r$ offsets prescribe the exact hit primes through $z$, with the particular residue at each hit prime. Let $\mathcal C$ be **any** family of such patterns with $D\le x^{1/6}$. The arithmetic probability of their union lies between $0.99P_*(\mathcal C)-O(x^{-1/2})$ and $1.01P_*(\mathcal C)+O(x^{-1/2})$ for all sufficiently large $x$. Constants may depend on the fixed $K$. For a further test $p'\mid n+i$ with $z<p'\le x^{1/10}$ the same upper comparison has model mass $P_*(\mathcal C)/p'$. **The sum of the absolute remainder bounds over those test primes is $O(x^{-1/2})$.** These bounds hold uniformly in the offsets, their target counts, and the choice of $\mathcal C$.

To prove the comparison, handle primes up to a fixed $P>4K$ by specifying the exact residues at every one of them. Choose $P$ large enough that $\sum_{w<p\le w^2}1/p\le2$ for $w\ge P$, by Mertens. Refining the patterns at these finitely many small primes costs a constant. At the hit primes greater than $P$, the pattern imposes one CRT class. At each remaining prime prohibit the $\nu(p)\le r$ classes hit by some offset. Enlarge $P$ to $P>4K+2$ so $\nu(p)/p<1/2$. Split the remaining sieve primes into bands

~~~math
 z^{\,2^{-j-1}}<p\le z^{\,2^{-j}},\qquad j=0,1,\ldots,
~~~

clipped at $P$. Each band has $\mu_j=\sum \nu(p)/p\le 2r$, also in the final clipped band. Its independent avoidance mass $v_j=\prod (1-\nu(p)/p)$ is at least $e^{-4r}$. Use the even Bonferroni polynomial $U_j$ through degree $m_j=2\lceil 50r+j\rceil$ in the number of forbidden hits in the band, and the odd polynomial $B_j$ through degree $m_j-1$. They satisfy $U_j\ge 1_{\rm avoid}\ge B_j$, $U_j\ge0$, and their difference is the nonnegative degree-$m_j$ binomial. Its model mean is bounded by $(e\mu_j/m_j)^{m_j}$. Dividing by $v_j$, the sum over all $j$ of these relative gaps is less than $10^{-3}$, since $2er/m_j\le e/50$ and $m_j\ge100r+2j$.

Use the upper polynomial $\prod_j U_j$ and the lower polynomial

~~~math
 \prod_j U_j-\sum_j(U_j-B_j)\prod_{k\ne j}U_k .
~~~

The lower inequality follows by telescoping the difference of two products of nonnegative upper bounds and true indicators. In the model the bands are independent after the required hit-prime and tiny-prime residues have been fixed. Their polynomial expectations bound $\prod v_j$ within the factors $0.99,1.01$, by the summed relative gaps and $\prod(1+t_j)\le e^{\sum t_j}$ for $t_j\ge0$. The same reasoning holds after one supplementary prime test outside the bands.

Every polynomial monomial tests a squarefree modulus $e\le z^{\sum_j m_j2^{-j}}\le z^{200r+8}<x^{1/100}$. There are $O(\log\log x)$ bands. Each $e$ occurs with coefficient of absolute value at most one plus the number of bands, since its primes determine their bands. On expanding forbidden residue classes, it has at most $r^{\omega(e)}$ choices. The specified hit pattern above $P$ has at most $r^{\omega(D)}$ choices for fixed $D$, times the constant from the tiny primes. Each CRT residue modulo the product of the imposed moduli is counted in the sampling interval with normalized error $O(1/x)$. Summing over $D\le x^{1/6}$, $e\le x^{1/100}$, and even over every supplementary $p'\le x^{1/10}$ costs at most

~~~math
 x^{-1+1/6+1/100+1/10+o(1)}=O(x^{-1/2}).
~~~

Indeed $r^{\omega(v)}\ll_{r,\epsilon} v^\epsilon$ for each fixed $\epsilon>0$ by separating primes below $r^{1/\epsilon}$. The exact main terms are the product-model weights by CRT. This proves the comparison, including the aggregate remainder for the later prime tests.

## Completing the collisions and counting the bases

Take $\mathcal C_S=A_S\cap\{D\le x^{1/12}\}$. The comparison and the model local formula give $P(\mathcal C_S)\gg_K L^{-K/2}$ uniformly in $S$, and $P(\mathcal C_S)\ge0.99P_*(\mathcal C_S)-O(x^{-1/2})$. Each $n+i\le x$ has at most ten prime divisors greater than $x^{1/10}$. On the remaining range sum the supplementary-test comparison and divide by $P(\mathcal C_S)$. Mertens gives, uniformly in $S$ and $i\in S$,

~~~math
 \mathbb E[R_i\mid\mathcal C_S]
 \le10+\frac{1.01}{0.99}\log\!\left(\frac{1}{10\beta}\right)+o(1)<40.
~~~

The uniform additive sieve error stays negligible after division, since $K$ is fixed. Distinct residual counts would require their average to be at least $(K-1)/2=127.5$. By Markov more than half the retained arithmetic tuples contain a repeated residual count for all large $x$.

Let $Z(n)$ count the $K$-subsets satisfying $\mathcal C_S$ and $Z_{\rm ok}(n)$ the successful ones with a repeated $R_i$. Since $\binom HK\asymp_K L^{K/2}$, the preceding first moment gives $\mathbb E Z_{\rm ok}\gg_K1$. For a pair of retained sets let $r=|S_1\cup S_2|\le2K$. On their intersection the union hit product is at most $x^{1/6}$ and every offset in the union satisfies its original exact truncated atom. The upper comparison and local formula bound its probability by $O_K(L^{-r/2})$. There are $O_K(H^r)$ such pairs. Summing gives $\mathbb E Z^2=O_K(1)$. Cauchy–Schwarz yields $P(Z_{\rm ok}>0)\ge(\mathbb E Z_{\rm ok})^2/\mathbb E Z^2\gg_K1$.

A source $s=n+i$ satisfying its truncated target determines the base exactly:

~~~math
 n=s-\frac{\omega_z(s)-b_0}{2}.
~~~

Thus choosing one colliding pair from each successful base gives source-disjoint pairs. Their shifts are between 1 and $H$ and both members lie in $(x/2,x]$. This proves the asserted ordinary-count intensity on every sufficiently large interval of that form. If several selected pairs land at one column, its number of raw unit bits is at least twice their number. Its outgoing carry is at least the number of pairs. All selected arrivals have column $q(s)\le2x$. Summing the nonnegative carry contributions in GF-41 gives at least $cx$ outgoing carries through $2x$. The raw number of terms through a binary prefix of length $N$ is $N/2+O(\log N)$ and the boundary carry is $O(\log N)$ by the same identity. Take $x=\lfloor N/2\rfloor$ to obtain the uniform digit-frequency deficit, decreasing the fixed constant to absorb both errors.

## Arbitrary fixed multiplicity and a base-three application

Fix integers $k\ge1$ and $m\ge2$. The same proof gives $\gg_{k,m}x$ source-disjoint groups of $m$ indices inside $(x/2,x]$, each of diameter at most $H$, with a common true arrival $ks-\omega(s)$. Use the targets $b_0+ki$. Then $|y_i|\le k+o(1)$ in the model local formula and each retained source again determines its base $n=s-(\omega_z(s)-b_0)/k$. In the absence of an $m$-fold repetition the minimum possible residual sum is $\sum_{j=0}^{K-1}\lfloor j/(m-1)\rfloor$. Choose a fixed $K\ge256$ so its average exceeds $11+(1.01/0.99)\log(10^5 K^2)$. This is possible because the former grows linearly in $K$ for fixed $m$. The same $\beta=1/(10^6K^2)$ and CRT budgets apply. Markov leaves a fixed positive probability of an $m$-fold coincidence.

For $m=3$ one can retain $K=256$ since the minimum residual average is $63.5>40$. With $k=1$ this yields a second simple-nonnormality conclusion, in radix three, for

~~~math
 X_3=\sum_{m\ge1}\frac{\mu(m)^2\,2^{\omega(m)}}{3^m-1}
     =\sum_{s\ge1}3^{-(s-\omega(s))}.
~~~

The second expression follows by summing the squarefree divisor weights, giving one factor $1+2=3$ per distinct prime. There is one ternary unit per source. Through column $N$ the unit count is $N+O(\log N)$ since $\omega(s)\le\log_2 s$. Each individual column likewise receives $O(\log(N+2))$ arrivals at index $N$, which bounds its incoming carry from the full geometrically weighted tail by $O(\log(N+2))$. If column $j$ receives $A_j$ bits, its ternary digit $d_j$ and incoming carry $c_j$ satisfy $A_j+c_j=d_j+3c_{j-1}$. At a column receiving $v$ selected source-disjoint triples, $c_{j-1}\ge v$. With $x=N$ all selected columns are at most $N$, so summing the recurrence gives $\sum_{j\le N}d_j\le N-2cN+O(\log N)$ for a fixed $c>0$. Every simply normal ternary expansion has limiting mean digit one. Thus $X_3$ is simply nonnormal in base three.

## High frequencies and the information budget

On $I=(x/2,x]$, let $Y(s)$ count $d\in[1,H]$ with $\omega(s+d)-\omega(s)=2d$. The theorem gives $\mathbb E_I Y\ge c_1>0$ for all large $x$. Fourier inversion and the known unconditional low-arc calculation therefore give a lower bound $-c_*+c_1-o(1)$ for the normalized real high-arc sum on $|\theta|\ge L^{-1/3}$, where $c_*=(2\sqrt\pi)^{-1}\int_0^1 e^{-u^2}\,du$. This is a signed aggregate bound. The asymptotic $\mathbb E_IY\to c_*$ on the previous density-one dyadic scales continues to have the preprint evidence label. [Low arc and Fourier identity](../phase30/arithmetic-applications.md#f1-where-the-fixed-deficit-for-e4-comes-from)

For an entropy-decrement formulation at a fixed dyadic exponent $j$, take $x=2^j$, draw $s$ uniformly in $I$ and $d$ independently and uniformly in $\{1,\ldots,H\}$. Record $U=\omega(s)$ and $V=\omega(s+d)$. Let $P$ be this law and let $Q$ have the same shift law with the two actual conditional marginal laws sampled independently given $d$. For $B=\{V-U=2d\}$ put $p=P(B)$ and $b=Q(B)$. The information loss on retaining only $1_B$ gives, in nats,

~~~math
 H I_P(U;V\mid d)\ \ge\
 H\left(p\log\frac{p}{b}+(1-p)\log\frac{1-p}{1-b}\right).
~~~

Here $Hp=\mathbb E_I Y$. This is also a scale-averaged process if $j$ is first sampled uniformly from the integer band $J\le j<2J$ and retained as part of the conditioning record. Conditional on $j$ the sampling measure is ordinary interval counting. The resulting marginal source mass at $s$ in that dyadic interval is $1/(J|I|)$. Factors $H$ in the displayed bound are to be multiplied *before* averaging over $j$.

The independent comparator already has a positive collision intensity using only the one-dimensional Erdős–Kac theorem. In each of the $H$ shifted marginal laws the endpoint change has total variation $O(H/x)$. Replacing it by the law of an independent $U'$ on the same $I$ therefore costs $O(H^2/x)$ in $Hb$. The latter then counts the probability that $U'-U$ is positive, even and at most $2H$. Restrict both samples to $|U-L|\le H$. Their mass tends to $m=P(|G|\le1)>0$ for a standard normal $G$, using the ordinary Erdős–Kac theorem at both endpoints of $I$. Their same-parity joint mass is at least $m^2/2-o(1)$. The tie probability is $o(1)$ since convergence after scaling to a continuous law implies a vanishing maximum atom. Symmetry leaves $\liminf Hb\ge m^2/4$. Also $Hb\le1+o(1)$. If $Hp\to0$ along a subsequence, the binary relative entropy above times $H$ is $Hb-o(1)$ by expansion at $p,b=O(1/H)$ with $Hb$ bounded below. Thus a liminf of $H I_P(U;V\mid d)$ below $m^2/4$ would already force a positive collision intensity on a subsequence. Pinsker's square-root bound loses the rare-event scale here. The tuple proof supplies the positive collisions without requiring a small mutual information bound for the complete pair. [Erdős–Kac and its ordinary normalization](https://tenenb.perso.math.cnrs.fr/PPP/Ramanujan%26PNT.pdf)

Tao's 2016 entropy-decrement proof treats logarithmically weighted pairs for fixed affine shifts. The published Tao–Teräväinen almost-all-scales work gives unweighted fixed-shift statements with an exceptional set of logarithmic density zero. Neither statement gives the displayed conditional information estimate for the increasing shift range. The arXiv record for the later quantitative correlation result still lists v2, revised April 25, 2026, with no journal reference. Its Theorem 3.1(ii) is the separate input for the earlier $c_*$ asymptotic. [Tao, version 4](https://arxiv.org/abs/1509.05422v4) · [Published almost-all-scales paper and journal reference](https://arxiv.org/abs/1809.02518) · [Quantitative theorem 3.1](https://arxiv.org/html/2512.01739v2#S3) · [Publication record checked November 30, 2026](https://arxiv.org/abs/2512.01739)

## Finite verification

The accompanying exact program checks the rational budgets for the sieve degree, remainder exponent and residual mean. It exercises the pointwise product Bonferroni inequality on 4,096 configurations. It also checks the truncated target, unique base and completed pair identities for actual prime counts at $x=2^{15},2^{17}$ with illustrative choices $z=61,H=8,b_0=1$. These small examples verify identities and bookkeeping. The asymptotic proof above supplies the limiting digit deficit. [Reproduction](../../scripts/phase33_e_star.py)
