# Factorial carries preserve information rates

Fix an integer radix $b\ge2$. Let $w$ be the rational digit string of the factorial frontier for $e$ in GF-104, and let $d$ be the canonical radix-$b$ digit string of $e$. If $V(w,d)$ is the set of simultaneous symbolic empirical limits, every $(\mu_w,\mu_d)$ in this set satisfies, for every fixed $L\ge1$,

~~~math
|H_L(\mu_w)-H_L(\mu_d)|\le\log 2,
\qquad
\tfrac12 Q_L(\mu_w)\le Q_L(\mu_d)\le 2 Q_L(\mu_w).
~~~

Here $H_L$ is Shannon entropy in nats and $Q_L=\sum_v\mu[v]^2$ is the with-replacement collision probability. The Shannon entropy rates of the paired measures coincide. On the strings, lower and upper finite-state dimensions coincide respectively. Both empirical collision rates, using either prefix limit first at fixed $L$ and then any large-$L$ limit inferior or superior, likewise coincide. The same results apply to blockwise constant-run replacements with a sublinear number of block and correction boundaries. [Factorial suffix formula](../phase31/classical-innovation-frontiers.md#factorial-suffixes-and-the-rational-digits-of-e)

## Good windows and exact finite losses

Among the $N-L+1$ complete starts of the two strings, discard windows crossing a stage-block boundary or containing the first corrected digit of a block. For $B_N$ block portions, at most $(L-1)(B_N-1)+L B_N\le2 L B_N$ starts are discarded. The first and last block can be cut at arbitrary positions. The GF-104 carry formula applies to the actual end of each cut block. Its proof uses integer division by powers of $b$ and includes composite radices.

On every other start the words are either equal, or are the two extremes $(b-1)^L$ and $0^L$ in the rational and true strings respectively. Coalesce those two words. The coalesced readings agree off the discarded starts, including when the correction suffix has length comparable to the block length. If the discarded fraction is $\epsilon$, the two coalesced empirical laws have total variation at most $\epsilon$. The exact ordered-pair bound from the module gives, in either direction,

~~~math
Q_L(w;N)\le 2Q_L(d;N)+1-(1-\epsilon)^2.
~~~

For the Shannon bound, let $M$ be the common coalesced law at a simultaneous limit. For each original law, its entropy is $H(M)$ plus the conditional contribution from splitting the one two-word cell, between zero and the mass of that cell times $\log 2$. Its collision sum is the collision sum on the other cells plus the sum of squares of that split. A mass $t$ split in two has sum of squares between $t^2/2$ and $t^2$. This proves both inequalities, including at zero cell mass. At a finite prefix the existing exceptional-list entropy bound gives an absolute difference at most

~~~math
H_2(\epsilon)+(1-\epsilon)\log 2+\epsilon L\log b .
~~~

The split inequality and the two-direction collision comparison for a common two-word mass are finite Lean statements. Applying them to the factorial frontier and taking empirical limits are written steps. A limiting example that attains both constants at each $L$ uses equal weights on the two original extreme words for one law and their full mass on one extreme word for the other. It can be realized by alternating sufficiently long constant subblocks and replacing all maximal subblocks by zero at sublinear boundary cost. A linear corrected mass is compatible with information invariance. [Finite Lean inequalities](../../NormalityChecker/InnovationInformation.lean) · [Exact window checks](../../scripts/phase32_certificates.py)

The factorial stage count gives $B_N=O_b(N/\log N)$. Thus $\epsilon$ vanishes for each fixed $L$. Simultaneous symbolic cluster measures exist by compactness and are shift invariant by endpoint cancellation. Every cluster of either marginal has a simultaneous refinement. Diverging $L$ comes after this limit. Since $Q_L>0$ at every fixed length, the logarithmic collision rates differ by at most $(\log 2)/L$ after taking prefix extrema. There is no need to exchange limits with $L$ varying along the original prefixes. The comparison gives the same lower entropy of every paired cluster, so an arithmetic lower entropy bound on the rational blocks would also give an intrinsic positive lower rate for $e$. This arithmetic input remains open.

## Aligned and overlapping entropy extrema

For any digit string let $V$ be the compact set of overlapping empirical limits, $h(\mu)=\lim_{m\to\infty}H_m(\mu)/m$ for $\mu\in V$, and let $\log b$ normalize to base-$b$ information. The lower and upper overlapping block rates are respectively $\inf_{V} h/\log b$ and $\sup_{V} h/\log b$. For fixed $m$, prefix extrema of the $m$-word entropy give extrema of the continuous function $H_m/m$ on $V$. Along $m=2^t$ these functions decrease to $h$ by stationarity. Infima commute in the lower case. In the upper case, choose maximizers along the decreasing sequence and take a cluster point. At each fixed earlier length the continuity and monotonicity bound the limiting sup by its value at that point, and then by $h$ there. For arbitrary large $m$, tiling into length-$k$ pieces gives $H_m/m\le H_k/k+k\log b/m$ uniformly on $V$. This gives the full length limits.

To compare aligned blocks of fixed width $L$, take a subsequence on which both aligned and ordinary empirical measures converge, to $\nu$ and $\mu$. Then $\nu$ is invariant under the $L$-th power of the shift $\sigma$ and $\mu=L^{-1}\sum_{j<L}\sigma_*^j\nu$. At length $tL$ the word entropies of $\nu$ and of each shifted $\nu$ differ by at most $j\log b$, because the two observed windows overlap with $j$ unshared digits on each side. Entropy of their mixture differs from their average by at most $\log L$. Dividing by $tL$ shows that $h(\mu)$ equals the entropy rate per letter of $\nu$ on its aligned blocks. In particular $h(\mu)\le H_L(\nu)/L$.

For any $1\le m\le L$, partition the $L$-word into consecutive $m$-words and leftover ends, using all $m$ offsets of the first whole $m$-word. Subadditivity and the entropy upper bound of $2m\log b$ on the leftover ends give, after averaging over offsets,

~~~math
\frac{H_L(\nu)}L
\le \frac{1}{mL}\sum_{j=0}^{L-m} H_m(\sigma_*^j\nu)+\frac{2m\log b}{L}
\le \frac{H_m(\mu)}m+\frac{2m\log b}L .
~~~

The final inequality adds the nonnegative omitted entropies and uses concavity. Every overlapping subsequence has a refinement with an aligned limit, and every aligned subsequence has the corresponding overlapping limit. The two inequalities therefore compare the lower aligned prefix rate to the lower overlapping prefix rates, and compare the upper rates in the same way. Let $L\to\infty$ with $m$ fixed, then $m\to\infty$. This recovers the aligned finite-state dimension and strong dimension characterizations with the stated order of limits. Bourke–Hitchcock–Vinodchandran and the sources below already establish the finite-state characterizations. The arithmetic application here is the invariance for the factorial stage digits. [Entropy rates and finite-state dimension](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf) · [Arbitrary finite alphabet and block conventions](https://arxiv.org/html/2109.14574v1#S4) · [Rational arithmetic invariance](https://www.cs.ucdavis.edu/~doty/papers/fsdra-icalp.pdf)
