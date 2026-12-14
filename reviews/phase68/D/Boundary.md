# Which approximation inputs can force a digit?

**Paper proof.** The signed test needs a sign estimate. Even imposing the full finite-prime rational-approximation inequalities on every rational affine image does not suffice. This is stronger than testing just powers of the radix. It also gives a clean interpretation of [the detailed audit](../Reviews/Spread.md).

## A global avoiding orbit with restricted rational approximation

Fix $b\ge3$ and a digit to omit. Put the independent uniform distribution on infinite words over the other $b-1$ symbols. The resulting probability on $[0,1]$ is atomless and has mass comparable to $r^\delta$ on radius-$r$ balls about its support for $0<r\le1$, where $\delta=\log_b(b-1)$. Compare with the cylinder one level finer than $r$ for the lower bound and a bounded number of cylinders one level coarser for the upper. Nonconstant rational affine images satisfy the same estimates with different constants.

For any such image, finite prime sets $P,D$ and $\epsilon>0$, almost every point $x$ in it satisfies, eventually for every $q$ and every $p\ne0$,
$$
|x-p/q|>s_P(|p|)s_D(q)q^{-2-\epsilon},
$$
where $s_S(n)$ is the part supported on the primes in $S$. It suffices to prove this for reduced fractions. Cancelling a factor $g$ multiplies the smooth-parts product by at most $g^2$ in the reverse direction, so the unreduced allowed radius is smaller by at least $g^{-\epsilon}$. Finitely many fixed reduced centers are harmless away from those rationals. The support is bounded. A bad approximation must have $|p|=O(q)$ since its radius is at most $|p|q^{-1-\epsilon}$.

Group $2^j\le q<2^{j+1}$ by the two exact smooth parts $a,d$. There are polynomially many groups in $j$. Two different rational centers in one group differ by at least $\sigma=ad/2^{2j+2}$ because the cross determinant is divisible by $ad$, even for overlapping prime sets. The test radius is at most $4\sigma\,2^{-\epsilon j}$. Centers with a test ball meeting the support admit nearby support points separated by at least $\sigma/2$ eventually. Disjoint balls of radius a fixed small multiple of $\min(\sigma,1)$ at those points bound their number by $O(\min(\sigma,1)^{-\delta})$. Since $\sigma$ is bounded, the union has mass $O(2^{-\epsilon\delta j})$ per group. Sum over $j$ and apply Borel–Cantelli, then intersect over the countable affine data, prime sets and reciprocal integer exponents.

One can also impose bad approximability on a large subset by the regular subtree in [the reviewer proof](../Reviews/Spread.md). The unpruned distribution already gives almost surely maximal entropy *on the restricted alphabet*, by the law of large numbers on aligned disjoint blocks and the finitely many shifted partitions for each length. It does not follow that every binary-normal coding has the simultaneous approximation property. The proof gives a common full-measure set. To block an inference to the outer trits of a target $x$, apply the construction to $2x$ and take the rational affine image $x=y/2$. To block a specified digit directly, omit it in the expansion of $x$ itself.

## Several cuts of actual series

Use the initialized Taylor head $H(n)$ of $4^n\log 2$ through $2n$ or the BBP head of $16^n\pi$ through $n$ as in [Phase 67](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/reviews/phase67/LP/proof.md). Let $n_1<\cdots<n_t=J$, with $t$ and the absolute integer coefficients $c_i$ bounded. For every suffix assume $K_j=\sum_{i\ge j}c_i b^{n_i-n_j}\ne0$. This holds, for instance, for nonzero coefficients of magnitude below $b$ by reduction modulo $b$. Then the odd part of the reduced denominator of $\sum c_i H(n_i)$ has logarithm at least
$$
\left(\frac{A/2}{(1+\log 2)^{t-1}}-o(1)\right)J,
$$
where $A=2$ for the Taylor head and $A=4$ for the BBP head. There is no bound on the span of these cuts. The proof uses the prime number theorem for fixed residue classes, an **External input**.

For Taylor take the primes in $(J,2J]$. For BBP take primes $1,5\bmod8$ in $(4J+3,8J+5]$. Every such prime appears in exactly one denominator at its first contributing cut $j$ and in that same denominator at every later cut. For BBP, $2p>8J+6$ and the coefficient is 4 or $-1$. It survives exactly when $p\nmid K_j$. The primes allocated to cut $j$ have total log mass $AJ(x_j-\max(1/2,x_{j-1}))_++o(J)$ with $x_j=n_j/J$ and $x_0=0$. Endpoints shifted by bounded integers cost $O(\log J)$. Errors are uniform since the number of cuts is bounded. The maximum loss at this cut is $(1-x_j)J\log b+O(1)$.

Put $d_i=1-x_{t-i}$ and $s_i$ equal to the surviving log mass at cut $t-i+1$ divided by $AJ$. Until $d_i$ first reaches $1/2$, one has $\min(d_i,1/2)\le (1+\log 2)d_{i-1}+s_i+o(1)$. Iteration and disjointness give the claim. This is a logarithmic cost of a reduced **denominator**. It gives no positive fraction of real separations without information on the numerator.

Zero suffix sums change the problem. A zero total sum of the powers cancels the whole real input. A zero proper suffix can strip the high scales, leaving only a rational end correction. No estimate proportional to the largest cut may be inferred without checking those suffixes. The stronger constants and examples in the review are supplementary. For the claimed statement above only the original two prime windows are needed.

For a real relation with integral coefficients summing to zero, if its circular distance from an integer is at least $\eta$, then some pair of its endpoints is separated by at least $2\eta/\sum |c_i|$. Transport the positive integer units of coefficient to the negative units in pairs and use the triangle inequality on the circle. A positive proportion of such tuples with bounded endpoint multiplicity and bounded coefficient mass would yield a matching of linear size by greedy selection. Neither input is proved for $\log 2$ or $\pi$.
