# Countably many hidden failures among powers

**Phase 95 C2 · Paper proof.** Fix any uniformly computable array of injective base lists and adjoin natural order. In every nonempty rational open interval there is a computable transcendental $x$ such that among **all** finite tuples of distinct nonzero integer powers of $x$, the ones that fail joint normality in base three are precisely those containing a whole triple

~~~math
 \{3m-2,3m-1,3m\},\qquad m=1,2,\ldots .
~~~

All remaining nonempty tuples have the exact multidimensional box rate under every list in that array. Every failed tuple has base-three star discrepancy above the **same positive constant** infinitely often. The construction forces the unweighted sum on each triple to fail simple normality.

More generally replace the triples by any **computably locally finite** antichain of finite subsets of $\mathbb Z\setminus\{0\}$ of size at least two. This means an algorithm on input $n\ne0$ returns the complete finite list of members containing $n$. There is a common lower bound for excluded tuples containing a forbidden set of size at most $r$, for each fixed $r$. The general construction uses ordinary sums on positive intervals and allows signs on negative intervals. Section 3 also gives a variant with integer weights for every decidable antichain, without local finiteness.

The point and an onset for each allowed tuple, array row, rational tolerance and positive rational rate error are computable from these data. There is separately a probability law giving these failures and rates almost surely for any **predetermined countable** collection of lists, with no computability needed for those lists. It is fixed independently of the lists. We prove the rate transfer for the original [GF-676](../../../phase94/Typicality/README.md) laws as well. The effective choice can change when adding lists.

The starting revision is `caf691c4b4bb2b1939b10053eec561615b89a4ec`. The [C1 review](../../../../reviews/phase95/C1-review.md) covers the finite corollary and its inputs. The countable construction and the changes of order below require separate arguments.

[Separation](#1-quantitative-separation) · [Arbitrary order](#2-box-rates-in-arbitrary-order) · [Infinite supports](#3-which-infinite-lists-can-be-localized) · [Measure](#4-one-measure-for-all-stages) · [Selection](#5-effective-arrays-and-the-selected-point) · [Scope](#6-terminology-and-priority) · [Replay](#7-finite-certificate)

## Conventions

For $z\in\mathbb R^D$, $D\ge1$, sample $\{b^i z\}$ coordinatewise for $0\le i<N$, using terminating radix expansions. Joint normality in base $b$ means convergence to volume on every half-open axis-parallel box in $[0,1)^D$. Equivalently, all synchronized tuples of equal-length digit words have their uniform frequencies, by testing radix boxes and bracketing by finite unions of them. Write $D_N,D_N^\star$ for the supremum of absolute empirical error over all boxes and over products of initial intervals, respectively. Rational endpoints suffice by approximation from below with zero fixed.

Fix an infinite list $\mathcal L=(b_j)_{j\ge1}$ of distinct integers at least two. Instantaneous extreme and instantaneous star indices are the least $j$ at which $D_N$ or $D_N^\star$, respectively, is **strictly** greater than the given $\epsilon$. Persistent extreme and persistent star take the least $j$ with such a failure at **some** length $M\ge N$ at that base and tolerance. Equality passes, the empty minimum is infinity and the passing prefix has length $J-1$ (zero on first-trial failure). Neither $b_J$ nor the maximum base tried is the index. Persistent extreme is smallest and instantaneous star largest. For $z=(x^n)_{n\in S}$ write $J_{\mathcal L,S,x}$ for any of these indices. The full box law requires for each and every fixed real $0<\epsilon<1$,

~~~math
 \lim_{N\to\infty}N^{-1}\log J_{\mathcal L,S,x}(N,\epsilon)
 =I(\epsilon)=\inf_{0<p<1-\epsilon}D(p+\epsilon\Vert p),
 \qquad D(q\Vert p)=q\log(q/p)+(1-q)\log((1-q)/(1-p)).
~~~

Logs are natural. The second derivative in $q$ is at least four and value and slope vanish at $q=p$, so $I(\epsilon)\ge2\epsilon^2$. Joint convexity of relative entropy follows by adding the two terms with second differentials of the form $(da-(a/b)db)^2/a$ for $a\log(a/b)$. Interpolating feasible pairs proves convexity of the finite function $I$, hence continuity in the interior. At rational $\epsilon$ it is computable. The derivative in $p$ along $q=p+\epsilon$ tends to $-\infty$ and $+\infty$ at the two ends, and strict convexity follows from the same second differentials. Bracket its zero by strict signs on rational endpoints and bound the minimum by a tangent and a sampled value.

A single list only tests its own bases. Natural order among the lists implies joint normality in every base by eventual passage at each rational tolerance. The empty tuple is allowed by convention. Repetition or exponent zero gives a constant integer projection and spoils joint uniformity. For nonempty subtuples the index is squeezed between that for the whole tuple and that for any retained singleton by extending boxes with full sides. Thus with full singleton laws the full-law family must be downward closed.

## 1. Quantitative separation

### One sum at every length

Let $r=k+1\ge2$, $f(t)=t+\cdots+t^r$. On $[0,1]$ this is strictly increasing with $f'\ge1$, $f''\ge2$ and image $[0,r]$. Use $x=f^{-1}(Y)$ with $Y$ a fair ternary Cantor variable having digits 0 and 2. Section 5 selects a transcendental such $x$ with all eligible rates. For transcendental $x$, $Y$ is irrational, so every shift avoids $[1/3,2/3)$. Set $w=1/(3r)$. The half-open box

~~~math
 [1/3,1/3+w)\times[0,w)^{r-1}
~~~

forces the sum into $[1/3,2/3)$ without wrap. Thus every length in base three satisfies

~~~math
 D_N\ge (3r)^{-r},\qquad D_N^\star\ge \tfrac12(3r)^{-r}.
~~~

Indeed only the first side requires a difference of two anchored boxes. These are certified floors, with no optimality claim. They extend to every larger tuple by full sides. At any tolerance strictly below the star floor all four indices are at most the position of three whenever it is listed. Every proper nonempty subtuple passes the full law by the missing Laurent coefficient. This all-length example chooses its branch deliberately. Arbitrary rational rescaling of $Y$ need not preserve a missing digit.

### Several sums on subsequences

Write $F(t)=\sum_{n\in T}a_nt^n$ with nonzero integer coefficients, $r=|T|$, $W=\sum|a_n|$. For any empirical distribution on the $r$ coordinates, suppose the projection $\{\sum a_n z_n\}$ has absolute error at least $\Delta>0$ on an interval. Complement a deficit to get positive excess on a circle arc. Under volume this projection is uniform by conditioning on one coordinate. Cover the preimage by all grid cells of side $1/m$ meeting it. The projection of their union lies within circular distance $W/m$ of the arc, so its volume exceeds the arc length by at most $2W/m$. Summing errors over at most $m^r$ disjoint cells and differencing anchored boxes gives

~~~math
 D_N^\star\ \ge\ \frac{\Delta-2W/m}{(2m)^r}.
 \tag{1}
~~~

This also applies on any superset of $T$. A scalar witness does not directly give the same box tolerance.

For the [several-map construction](../../../phase94/Typicality/Selection.md) and §4 below, infinitely many $d$ for each prescribed map give $d$ ternary zeros after place $8d$. If $E_n$ is the signed error for $[0,1/3)$ in the projected orbit, then $9E_{9d}-8E_{8d}=2/3$, so one absolute error is at least $2/51$. A stronger one-sided witness comes from the $d-3$ starts of four zeros within the block. At $N=9d$ the excess on $[0,1/81)$ is at least $(d-3)/(9d)-1/81>1/12$ for $d\ge22$. With $m=48W$ we obtain

~~~math
 D_{9d}^\star>\frac{1}{24(96W)^r}.
 \tag{2}
~~~

Thus for unit signs and $r\le r_0$ use $1/(24(96r_0)^{r_0})$ uniformly, including across infinitely many triples. For finitely many maps take the minimum. The subsequences can depend on the map. At tolerances up to (2)'s floor on a list containing three, both persistent indices are bounded at every length by its position and both instantaneous indices have lower log rate zero. This argument supplies neither an all-length omitted box nor an instantaneous upper limit of zero. No failure is inferred on a list omitting three. The weight dependence here is explicit.

**A dimension-free floor is impossible for unbounded minimal sizes.** For a minimal exclusion of size $r$, all proper nonempty subtuples are jointly normal in base three. Let $\delta_N$ be the maximum extreme discrepancy there over these finitely many proper subtuples. Then $\delta_N\to0$ by finite grid approximation. For any box, replace each side longer than $1/2$ by its complement in the circle, one at a time. At each flip the sum of the two signed errors is an error on a proper subtuple with sides that are unions of at most two intervals. Thus absolute errors change by at most $2^{r-1}\delta_N$. In the final product all side lengths are at most $1/2$. Its empirical mass is bounded by that of its projection onto $r-1$ sides, at most $2^{1-r}+2^{r-1}\delta_N$, and its own volume is at most $2^{-r}$. Consequently

~~~math
 \limsup_N D_N\le 2^{1-r}.
~~~

This upper bound on each minimal tuple precludes any common positive subsequence floor for a pattern with arbitrarily large minimal exclusions. It uses no estimate uniform in $r$ for convergence of the proper marginals.

## 2. Box rates in arbitrary order

Here is the measure hypothesis precisely. For each fixed integer degree $K\ge1$, allow a countable cover up to null sets by regions of positive cutoff weight, with weights in $[0,1]$. On each, let $\nu$ be the weighted image law of the tuple on the torus, of mass at most one. Write $e(u)=\exp(2\pi i u)$ and $\widehat\nu(\xi)=\int e(-\xi\cdot z)\,d\nu$. For some $0<\kappa\le1/2$ require, uniformly on the indicated integer frequencies,

~~~math
 \xi=t(h+v),\quad t\ge1,\quad h\in\mathbb Z^D,\quad
 1\le\|h\|_\infty\le K,\quad\|v\|_\infty\le\kappa,
 \qquad |\widehat\nu(\xi)|\le T(t).
 \tag{3}
~~~

Here $T$ is nonincreasing, bounded by one, and for **each** $A>0$ eventually $T(t)\le\exp(-A\sqrt{\log t})$. A polynomial bound $Ct^{-\sigma}$ with $\sigma>0$ suffices after capping by one. A global vector envelope in sup norm implies (3) by $\|\xi\|_\infty\ge t/2$. Haar measure works, as do the localized GF-676 laws. For a Lebesgue source and tuples of rational functions independent modulo constants, remove poles and the finitely many zeros of each required first derivative, localize on compact subintervals, and integrate by parts using §4's derivative bound to get exponent one. Small perturbations preserve the finitely many strict margins. For unbounded source intervals exhaust by compact intervals.

**Qualification about the same measures.** A scalar envelope on the input $x$ alone does not suffice for an arbitrary nonlinear tuple. Even $x=\sqrt{1+Y}$ has polynomial decay by the curved-image estimate in §5, whereas $x^2$ fails base three. Nor can one infer (3) from scalar asymptotic rates on each integer ray. We use it on the actual tuple images. No uniform constants over a cover are needed since a weighted null set is null where the weight is positive, by taking weights at least $1/n$.

### Lower bound for the index

Fix $D,\epsilon$ and rational $r>1$ with $\log r<I(\epsilon)$, reusing $r$ here as a growth factor. Choose rational $d,\delta,\rho>0$ and integer $g$ so

~~~math
 d+\delta+2D/g<\epsilon,\qquad
 \log r<(1-\delta)\rho,\qquad \rho<I(d).
~~~

Enlarge an excess box to the $1/g$ grid, or shrink a deficit box and take its complement. The volume cost is at most $2D/g$ by face strips. Discarding $s=\lfloor\delta N\rfloor$ observations changes empirical mass by at most $\delta$. A failure thus gives excess $>d$ on the remainder for some grid set $G$ of volume $0<p<1-d$. Use all $J_0$ such boxes and complements. In any partition of that remainder some block has this excess for that $G$.

For $q=p+d$, $a=q(1-p)/(p(1-q))$, choose a common $0<\gamma<d/2$ with $a^{-q}(1+(a-1)(p+\gamma))<e^{-\rho}$, possible since at zero loss the expression is $\exp(-D(q\Vert p))$. Obtain a polynomial $1_G\le U_G\le2$ of mean at most $p+\gamma$ by enlarging on the torus by $u>0$ in sup norm, convolving with the product of order-$M$ Fejér kernels and adding $\gamma/2$. Indeed $4Du<\gamma/2$ suffices for the face strips and $D/(4Mu^2)<\gamma/2$ for the missing mass, since the kernel $M^{-1}|\sum_{j<M}e(jt)|^2$ has integral one and is at most $1/(4Mu^2)$ at distance at least $u$ by the geometric sum. Set $Q_G=a^{-q}(1+(a-1)U_G)$. It has mean below $e^{-\rho}$ and dominates $a^{1_G-q}$. Fix common coordinate degree $K\ge1$ and absolute Fourier coefficient sum bound $C\ge1$ **before** using (3).

For $b\ge b_0>K+1$ with $K/(b_0-1)\le\kappa$, the product of $Q_G(b^i z)$ over a block of $\ell$ retained positions is at least one on excess. A nonzero row gives

~~~math
 \xi=\sum h_i b^i=b^j(h_j+v),\qquad
 \|v\|_\infty\le K/(b-1),
~~~

where $j$ is the highest occupied index. Its lowest occupied vector also prevents cancellation modulo $b$ after division by the corresponding power. Thus the integral is at most

~~~math
 e^{-\rho\ell}+C^\ell T(b^s). \tag{4}
~~~

For the first $\lfloor r^N\rfloor$ entries with $b>r^N$ take a single block. The summed second term is at most $r^NC^N T(r^{Ns})$, exponentially small by choosing $A\sqrt{\delta\log r/2}>\log(rC)+1$. For $b_0\le b\le r^N$ set $u=\log(bN)$, $l=\lceil Bu\rceil$ with $B>5/\rho$. Use one block if $N-s\le l$, otherwise use blocks of length $l$, merging the final short remainder into the preceding block. Every length is eventually at most $2(B+1)u$. Since $s\ge\delta N/2$ eventually,

~~~math
 u/\sqrt{s\log b}\le\sqrt{2/\delta}\,(\sqrt{\log r}+1/\sqrt{\log 2}).
~~~

Choose $A$ larger than this bound times $2(B+1)\log C+5$. The second term is then at most $(bN)^{-5}$ uniformly, as is the first on blocks built from full lengths $l$. The unsplit first terms across the entire prefix cost at most $r^Ne^{-\rho(N-s)}$. The remaining total is bounded by a constant times $N\sum_{b\ge2}(bN)^{-5}$, summable. This is the [Package A block argument](../../Index/README.md) with a vector leading digit.

For the finitely many smaller bases and $0<\|h\|_\infty\le K$, write $S_n=n^{-1}\sum_{i<n}e(b^i h\cdot z)$. Expansion gives

~~~math
 \int |S_n|^2 d\nu\le B_0/n,\qquad B_0=1+2\sum_{l\ge1}lT(2^{l-1})<\infty,
~~~

using $b^l-b^i\ge2^{l-1}$ for $i<l$. Summability follows even with $A=1$ eventually. At squares $j^2$ sum the squares of the moduli over these bases and directions and divide by $\theta^2$ with $\theta=d/(8(2K+1)^D)$. Call this test $Z_j$. Its integral is at most $C_0/j^2$ with $C_0=\theta^{-2} b_0 (2K+1)^D B_0$. Below one it bounds every grid mass at that square by $p+\gamma+d/4$ using the coefficient bound $2(2K+1)^D$ for $U_G$. Until the next square the mass changes by at most $2(2j+1)/j^2<d/4$ eventually. This rules out failure, since full-sample failure forces grid excess $>d$ as well.

Summability and the union bound on tails give eventual passage almost surely. Later lengths have longer nested prefixes, hence the persistent extreme index exceeds $\lfloor r^N\rfloor$ eventually.

### Near pairs at different scales

Use integer $K\ge1$, $H\ge4K+2$, $1\le s<N$. For bases $b\ge c\ge H$, a near witness consists of two nonzero vector rows of coordinate size at most $K$ at times $s,\ldots,N-1$ with combined frequency of sup norm **strictly** below $H^{s-1}$. Pick a coordinate where the combined frequency is nonzero, or any active coordinate if it vanishes identically. Both rows must be active there, since a single nonzero scalar row has modulus at least $H^s$ by divisibility. Use the highest indices $i,j$ **in that coordinate**, possibly different from the vector tops. The two tails cost at most $K(b^i+c^j)/(c-1)$, and $H^{s-1}\le(b^i+c^j)/(2c)$. The leading signs oppose, and with their magnitudes $u,v\in[1,K]$,

~~~math
 |ub^i-vc^j|\le\theta_c(ub^i+vc^j),\qquad
 \theta_c=2K/(c-1)<1/2.
~~~

The ratio of larger to smaller is at most $1+4\theta_c$. With $z=(ub^i/v)^{1/j}$ this ratio is $(\max(z,c)/\min(z,c))^j$, hence $j|z-c|\le4c\theta_c\le16K$ by Bernoulli. For fixed $b,i,j,u,v$ this leaves at most $1+32K$ integers $c$. The centers do not depend on the coordinate. The ordered near count among $m$ distinct bases is at most $QmN^2$, $Q=2(1+32K)K^2$, counting the diagonal and both orientations. There is no converse degree bound for larger partners. Already $b=10^j+\sum_{l=1}^{j-1}d_l10^l$ for $d_l\in\{-1,0,1\}$ gives $3^{j-1}$ distinct exact partners of 10 with $s=K=1$, $N=j+1$, $j\ge3$.

### Upper bound for the index

Only the first axis is needed. In particular **far vector sums need not point into any of the cones in (3)**. We never apply (3) to such sums. A scalar star failure on the first axis is a box star failure by full sides.

Choose rational $R>1$ with $\log R>I(\epsilon)$ and $1<a<R$, $p,\tau,u>0$ so $p+\epsilon<\tau<1$, $v=p-2u>0$ and $D(\tau\Vert v)<\log a$, possible by continuity. Take $0<\delta_+<1$ and $k>0$ with $(p+\epsilon)/(1-\delta_+)<\tau-k$. Choose $\zeta>0$ with $2\zeta^k<1/(2a)$. Convolve $1_{[u,p-u]}$ with a Fejér kernel of degree $K_+\ge1$ large enough for the result $\psi$ to be at most $\zeta$ outside $[0,p)$ by the kernel bound above. It has mean $v$ and values in $[0,1]$.

Reset $s=\lfloor\delta_+N\rfloor$, $n=N-s$. For each base let $W_b$ be the probability of at least $\lceil\tau n\rceil$ successes in independent auxiliary trials of probabilities $\psi(b^i z_1)$ at the retained positions. On star passage fewer than $(\tau-k)n$ positions are inside the interval, so a union bound gives $W_b\le2^n\zeta^{kn}<(2a)^{-n}$. As a polynomial in $n$ separate circle variables this has absolute coefficient sum at most $C_+^n$, $C_+=2K_++1$, since it lies in $[0,1]$. Its constant coefficient is the rational binomial tail $\mu$ with parameter $v$. Eventually $\mu\ge a^{-n}$ effectively. Choose $\tau'>\tau$ and $1<a'<a$ with $D(\tau'\Vert v)<\log a'$, require $1/n<\tau'-\tau$, and use $y=\lceil\tau n\rceil/n$. At parameter $y$ the term at $ny$ is modal by adjacent ratios and hence at least $1/(n+1)$. Changing to $v$ multiplies it by $e^{-nD(y\Vert v)}\ge(a')^{-n}$. Require $(n+1)(a'/a)^n\le1$ past the point of decreasing successive ratios.

Keep bases at least $H=\lfloor\lceil R^N\rceil/2\rfloor$ from the first $\lceil R^N\rceil$ entries. There are $m\ge R^N/2$ of them. Use the near lemma with $K_+$ and write $Q=2(1+32K_+)K_+^2$. Center at $\mu$, removing the zero row. With $E=C_+^{2n}T(H^{s-1})$, the integrated centered product for a far pair has modulus at most $E$ by (3) along $\pm e_1$. Also $\int W_b\,d\nu\le\mu+E$, so a near pair costs at most $2\mu+E$ using $|W_c-\mu|\le1$. No normalization by local mass is needed. The continuous test

~~~math
 U_N=\frac{4}{m^2\mu^2}\left(\sum_b(W_b-\mu)\right)^2
~~~

is at least one on passage of the entire prefix. Its integral is at most

~~~math
 \frac{8QN^2}{m\mu}+\frac{4QN^2E}{m\mu^2}+\frac{4E}{\mu^2}.
 \tag{5}
~~~

Here $\log H^{s-1}\ge(\delta_+\log R)N^2/4$ eventually. Choose $A\sqrt{\delta_+\log R}/2>2\log C_++2\log a+\log 2$ to obtain $E\le(2a^2)^{-N}$. All three terms are summable. This proves eventual instantaneous star failure in the prefix almost surely.

Intersect over rational tolerances, rational growth factors on opposite sides, prescribed lists, tuples and localizations. Monotonicity in tolerance and continuity of $I$ squeeze every fixed real tolerance. This proves all four limits, without exchanging a supremum over directions with a limit.

## 3. Which infinite lists can be localized?

Let $\mathcal A$ be the forbidden antichain and $F_T(t)=\sum_{n\in T}a_{T,n}t^n$ with nonzero integer weights. Call a finite tuple $\mathbf R$ over $\mathbb Q(t)$ eligible if no nontrivial rational combination is constant or belongs to any $\mathbb Q+\mathbb Q F_T$. Clearing denominators gives the equivalent integer test. For monomials on $S$, multiplying by a power of $t$ and comparing coefficients gives ineligibility exactly when some $T\subseteq S$. In fact the constant term must vanish, and a nonzero multiplier forces every term of $T$. Conversely take those weights extended by zero. Each $F_T$ is non-affine. Test the union one space at a time, since taking its span would introduce extra cancellations.

**Decision algorithm.** Even a membership decider for $\mathcal A$ suffices. For powers test all subsets of $S$. For rational expressions first test independence with 1 by clearing a common polynomial denominator $Q$ and computing coefficient rank. If $F_T$ lies in this span then $QF_T$ is polynomial of degree at most the maximum $B$ of the cleared degrees including $Q$. The extreme Laurent coefficients cannot cancel, so $\min T\ge-\mathrm{ord}_0Q$ and $\max T\le B-\deg Q$. Test the finitely many candidate subsets of this integer interval omitting zero and compare ranks. A complete incidence algorithm gives a membership decider by querying one element.

Local finiteness **without** effective completion is insufficient. Enumerate $\{2e+1,2e+2\}$ just when machine $e$ halts on blank input. Every vertex occurs at most once, but testing eligibility on that pair would decide halting. For infinite overlap use $\{1,2e+2\}$ for the same machines, with infinitely many trivial halting programs. Conversely the full star of all those pairs is decidable. Thus infinite overlap alone implies neither undecidability nor an obstruction to a weighted construction.

### An effective separation condition

On a compact rational interval $J$ of positive length avoiding zero, require all $F_T',F_T''$ to be nonzero. Also require an algorithm that, given $B>0$, lists a finite exceptional family outside which

~~~math
 \inf_{t\in J}|t F_T''(t)/F_T'(t)|>B. \tag{6}
~~~

The individual margins may tend to zero. Here are three ways to meet the condition inside the requested interval.

1. **Unweighted disjoint triples.** Write $F=t^n P$, $n=3m-2$, $P=1+t+t^2\ge3/4$. On any initial compact subinterval away from zero,
   $tF'=t^n(nP+tP')$ and $t^2F''=t^n(n(n-1)P+2ntP'+t^2P'')$.
   If $C\ge1$ bounds $|tP'/P|,|t^2P''/P|$, the first bracket divided by $P$ lies in $[n-C,n+C]$ and the second is at least $n(n-1)-2nC-C$. For $n\ge 8(C+1)$ their ratio is at least $n/4$. Avoid the finitely many early derivative roots by effective shrinking. This works even on negative intervals.
2. **Computably locally finite supports.** Choose the sign $\sigma$ of an initial subinterval so $u=\sigma t$ ranges in $[a,b]$ with $0<a<b<1$ or $1<a<b$. Use $F_T=\sum u^n$. Write $q=\min_{n\in T}|n|$. For $q\ge2$,
   $t^2 F_T''=\sum n(n-1)u^n\ge(q-1)\sum |n|u^n\ge(q-1)|tF_T'|$.
   To ensure $tF_T'\ne0$ for large $q$, if $a>1$ the entire negative contribution in absolute value is at most $\sum_{j\ge1}j a^{-j}=a/(a-1)^2$, whereas any positive term is at least $q$. If $b<1$ all positives total at most $b/(1-b)^2$ and any negative term has magnitude at least $q$. One-sign supports are immediate. The supports with $q$ below any fixed cutoff are obtained from finitely many complete incidence lists. Shrink away from the finitely many early derivative roots as before. This proves (6) with unit signs, preserving (2)'s uniformity.
3. **Decidable antichains with arbitrary overlap.** Choose $p\in T$ maximizing $|p|$, breaking ties by the smaller integer, so $p\ne1$ (including $T=\{-1,1\}$). Write $F_T=A_T t^p+G$ with the other terms of weight one. Compute a positive integer $A_T$ by interval bounds on the initial compact interval away from zero so $|tG'|,|t^2G''|\le A_T|pt^p|/4$. Then $F_T'$ never vanishes and $|tF_T''/F_T'|\ge(4|p-1|-1)/5>0$. Bounded $|p|$ gives only finitely many subsets to decide. This version prescribes the supports of failures with changed weights, so (2) uses the actual $W$.

For an empty family use uniform measure on $J$ and no density changes. All strict interval choices can be found by searching rational subdivisions with rational interval enclosures. A finite collection of nonzero rational functions has only finitely many poles and zeros, and subdivisions converge locally away from poles.

### Local certificates for mixed directions

For each eligible tuple and degree $K$ enumerate rational intervals $J'\subset\mathrm{int}(J)$ with a cutoff $\chi$ equal to one on the middle third, linear down to zero at the ends and zero outside. For each $S=h\cdot\mathbf R$ in (3) require no component poles and $|S'|$ bounded below by a positive rational. Use upper bounds on component derivatives through order two to retain half the lower margins for $S=(h+v)\cdot\mathbf R$ with small rational radius $\kappa$. Compute a common bound $B$ on $|tS''/S'|$ there. Apply (6) with $B+1$. For the finite exceptional maps certify nonvanishing of

~~~math
 S''F_T'-S'F_T''
 \tag{7}
~~~

for the unperturbed directions, then reduce $\kappa$ further to preserve half these margins by linearity. For all other maps the ratio gap exceeds one, hence (7) has magnitude at least $|S' F_T'|/\max_J|t|$. The lower bound on $|F_T'|$ here is computed only when that map is used.

Enumerate **finite certificates** of the bounds, including proposed $B$, subdivision and radius, so no failed search stalls another. To see coverage, at a transcendental point first choose a neighborhood with bounded ratios and first derivatives separated from zero. Freeze that bound and the resulting finite exceptions before shrinking further. For every unperturbed direction (7) is a nonzero rational function, since otherwise $S'/F_T'$ is constant and $S\in\mathbb Q+\mathbb Q F_T$ by evaluating at regular rational points. Thus the point avoids all remaining defects and lies inside a certified plateau. This proves coverage without intersecting infinitely many open neighborhoods. Include the identity phase $S(t)=t$ with weight one on all of $J$ first, for which (7) is $-F_T''$.

## 4. One measure for all stages

We give the construction to make explicit how the constants of [GF-676 §8](../../../phase94/Typicality/Selection.md) depend on the list. In successive finite rounds scan the first $1,2,\ldots$ finite support descriptions in a fixed effective enumeration. Each description scanned is a stage $j\ge1$. If it is absent from the family, set $w_j=w_{j-1}$ and impose no support condition. Every member therefore recurs infinitely often without testing emptiness. Enumerate certificates independently of this schedule. At each active stage with current map $F$, protect the first $j$ certificates, including the identity.

Start with $w_0=1/|J|$. Let $\psi$ be the normalized product of cubed distances to the endpoints on $[1/4,3/4]$, zero elsewhere. For $L=3^{d_j}$ let $p_L$ be the periodization of $L\psi(Lu)$ and set $w_j=w_{j-1}p_L(L^8 F)$. We choose strictly increasing positive $d_j$ so for every protected phase, uniformly over its perturbations and all real $\xi$,

~~~math
 \left|\int_{J'}\chi e(-\xi S)(w_j-w_{j-1})\,dt\right|
 \le 2^{-j-2}\max(1,|\xi|)^{-1/16}.
 \tag{8}
~~~

The bump has mean one after periodization. Its supremum and derivative supremum are bounded by $CL,CL^2$ respectively, and its off-zero Fourier coefficient sum by $CL^2$ by two integrations by parts using $\|p_L''\|_1=L^2\|\psi''\|_1$. The series converges absolutely to the function by Fejér approximation. Rational $C$ is computable from the polynomial.

For each harmonic $k\ne0$, substitute $u=F(t)$, with endpoints reordered, $H=S\circ F^{-1}$, $V=(\chi w_{j-1}/|F'|)\circ F^{-1}$. We have $|H'|\le M$ with $M\ge1$ and $|H''|\ge c>0$ by (7) divided by $(F')^3$. Put $A_0=\sup|V|+\int|V'|$, $T=|k|L^8$. The phase is $\phi=kL^8u-\xi H$. Where $\phi'$ is monotone with modulus at least $h$, integration by parts costs at most $4A_0/h$ by the variation of $1/\phi'$. For $|\xi|\le T/(2M)$ take $h=T/2$. Otherwise $|\phi''|\ge cT/(2M)$ with fixed sign. The set $|\phi'|<\sqrt T$ has length at most $4M/(c\sqrt T)$, leaving at most two intervals with $h=\sqrt T$. Thus the integral costs at most $(8+4M/c)A_0/\sqrt T$. Summing the coefficients gives $C_j L^{-2}$.

For $|\xi|\ge1$ integrate instead in $t$ with $U=\chi(w_j-w_{j-1})$. The bound is

~~~math
 \frac{2\sup|U/S'|+|J'|\sup|(U/S')'|}{|\xi|}
 \le C_j L^{10}/|\xi|.
~~~

Piecewise derivatives suffice since the interior boundary terms cancel. The power ten includes $L^8$ from the argument and $L^2$ from the bump derivative. In particular if $P,P'$ bound the previous density and its derivative, new bounds are $PCL$ and $P'CL+PCL^{10}\sup_J|F'|$. For $V$ the derivative in $u$ costs another division by $\inf|F'|$ after differentiating the quotient. Bound its variation by interval length times the derivative bound. Degrees, coefficient heights, powers of $1/\min_J|t|$, inverse derivative margins, cutoff slopes and **the entire prior density cost** therefore enter a computable finite maximum $C_j\ge1$ before choosing $L$. No uniform height bound is assumed.

Multiply both estimates by $\max(1,|\xi|)^{1/16}$. Below $L^{16}$ the first costs $C_j/L$ and above it the second costs $C_j/L^5$. Take $L\ge2^{j+2} C_j$. This proves (8) with an exponent independent of stage. Merely increasing $L$ without the ratio gap would not justify this step.

At frequency zero the masses stay in $[3/4,5/4]$. The identity estimates give Cauchy Fourier integrals at all real frequencies with effective geometric tails. On the compact interval this gives a unique weak limit $\lambda_0$ by subsequential compactness and uniform trigonometric approximation. For computability extend a continuous test with known modulus periodically across a unit gap by linear interpolation. Convolve on this enlarged period with a Fejér kernel, using the modulus near zero and the kernel bound of §2 on the complement to control the uniform error. Compute coefficients and finite-stage integrals by quadrature with moduli, and use the geometric tail for the finitely many real frequencies. Normalize by the computable mass to obtain $\lambda$. The identity estimate plus integration of $w_0$ gives power decay. Averaging $\widehat\lambda(\xi)e(\xi t)$ on $[-T,T]$ tends to zero by decay and to $\lambda(\{t\})$ by bounded convergence, proving atomlessness.

For certificate $i$, integrate $\chi w_{i-1}$ by parts as above to get $B_i/|\xi|$ with computable $B_i$ uniform in its directions. Add (8) from $i$ onward and normalize. This proves (3) with exponent $1/16$ and prefactor $2(B_i+1)$ on the **limit** law. For the empty family the initial density alone suffices. This step explains why an arbitrarily late entry still gives an effective onset. Every later density after stage $j$ obeys the closed constraint

~~~math
 L^8 F(t)\in\mathbb Z+[1/(4L),3/(4L)].
 \tag{9}
~~~

Thus so does the limit almost surely, simultaneously for all stages. This forces the stated zero block, including for negative values. Simple normality would give $d_j/3+o(d_j)$ zeros there by prefix subtraction. Together with §2 and atomlessness this proves the metric assertions. For general ineligible rational tuples the obstructing integer projection is rational or a nonconstant rational affine image of a failing map. To recall the ordinary normality transfer, integer multiplication preserves uniformity by characters. Conversely a subsequential orbit limit before nonzero integer multiplication is invariant under tripling and maps to uniform measure if the multiple is normal. It gives any arc mass at most the absolute multiplier times its length, so has bounded density. Its Fourier coefficients vanish at infinity, and invariance makes each nonzero coefficient equal to those at all tripled frequencies, hence zero. Clearing denominators and ignoring integer translations proves both directions for rational affine changes. No missing digit or rate is transferred this way.

## 5. Effective arrays and the selected point

### The single inverse branch and the original laws

For §1 work on the fair Cantor code with inverse $g=f^{-1}$. More generally for the original branch use $z(y)=\mathbf R(g(a+qy))$, rational $a,q$, $q\ne0$, on a compact regular image segment. The first two derivatives of $h\cdot z$ are $q S'/f'$ and $q^2(S''f'-S'f'')/(f')^3$ at the inverse point, $S=h\cdot\mathbf R$. As in §3, for fixed $K$ the finitely many defects are algebraic in the inverse variable for eligible tuples. Cover transcendental codes by prefix cylinders whose entire closed hulls avoid defects and poles. Enumerate certificates by interval bounds and monotone bisection, allowing endpoint equality at rational targets. Reduce $\kappa$ using component derivative bounds. In a level-$n$ cylinder substitute $y=u+3^{-n}Y$, obtaining $0<c\le|H''|\le B$ for every perturbed phase on $[0,1]$, with the two curvature bounds scaled by $3^{-2n}$.

Here is a proof of the [curved Cantor estimate](../../../phase93/Images/Decay.md). Write $P_m(s)$ for the Fourier average on the $2^m$ prefix values of length $m$, $L=3^m$. It has period $L$ and dominates the modulus of the full transform in absolute value by independence. Orthogonality gives $\int_0^L(|P_m|^2+|P_m'|^2)\le65L2^{-m}$ since the prefix values are distinct multiples of $1/L$ in $[0,1]$. On each unit bin the squared supremum costs at most twice the integral there by starting at a point below the mean square and using Cauchy–Schwarz on the derivative. For $L^3\le|\xi|<27L^3$ condition on the prefix $U$ of length $2m$. Taylor expansion of $H(U+L^{-2}Y)$ costs at most $108B/L$ in the exponential, leaving an average bounded by $\mathbb E|P_m(\xi L^{-2}H'(U))|$. The argument varies monotonically with speed at least $cL$ and range at most $27BL$. It meets at most $2+\lceil27B\rceil$ periods. Each unit bin pulls back to length at most $1/(cL)$, meeting at most $2+\lceil1/c\rceil$ level-$m$ hulls of probability $2^{-m}$ each. Thus the squared average in the Cauchy–Schwarz bound costs at most $C(3/4)^m$ with $C=130(2+\lceil27B\rceil)(2+\lceil1/c\rceil)$. Since $(9/10)^{12}<1/3$, the resulting bound is $2(C+108B)|\xi|^{-1/36}$ for $|\xi|\ge1$. This gives (3) on the unnormalized cylinder as well.

For the original finite-list GF-676 box construction, take every listed map as exceptional in §3 and use its certified common regular interval. Its [Selection §8](../../../phase94/Typicality/Selection.md) already protects the neighborhoods needed for the lower test, which uses exactly the same grid and degree choices here with changed base sets. Equivalently, for a given target error use one of its rational rows with smaller error and reuse its entire lower test parameters. The upper test only uses the first axis. Thus **the same laws** work metrically, without assuming that an old selected point passes new orders.

### Computable budgets

Use any uniformly total computable array of lists. If necessary replace each invalid entry (below two or already used) by the least unused base at least two, scanning from the start in that row. This preserves all injections, needs no decision about an infinite program and makes the finite prefixes nested. Include natural order. Syntactic primitive recursive programs and machines with explicit polynomial clocks and default outputs give such arrays. There is no effective enumeration assumed of all total computable programs. Repair is primitive recursive on primitive recursive input by bounded search through $j+1$ at step $j$, with no polynomial time claim in the bit length of $j$.

For a rational tolerance and positive rational error $\eta$ choose the rational $r,R$ of §2 with $I-\eta/2<\log r<I<\log R<I+\eta/2$. All strict choices are computable by dovetailing rational parameters and precision. For (3) with computable polynomial data $A_0t^{-\sigma}$ enlarge $b_0$ so $rCb_0^{-\sigma\delta/2}<1$. Take the sum $L_N$ of whole retained block products over grid sets and entries $b\ge b_0$ among the first $\lfloor r^N\rfloor$. From (4), for $s\ge\delta N/2$,

~~~math
 \int L_N\,d\nu\le J_0(1+A_0)\alpha^N,\qquad
 \max(r e^{-(1-\delta)\rho}, rCb_0^{-\sigma\delta/2})<\alpha<1 .
~~~

For $Z_j$ use $B_0\le1+2A_0/(1-\omega)^2$ with $2^{-\sigma}<\omega<1$. For (5) require $s-1\ge\delta_+N/2$, $H\ge4K_++2$ and $C_+^2H^{-\sigma\delta_+/2}\le1/(2a^2)$, using the upper cut. These hold permanently past computable thresholds. Then $E\le A_0(2a^2)^{-N}$. With $S_L(t)=L^2t^L/(1-(1+1/L)^2t)$, the combined integral tail of $L_N,U_N$ for $N\ge L$ and $Z_j$ for $j\ge L$ is bounded by

~~~math
 T_L=\frac{J_0(1+A_0)\alpha^L}{1-\alpha}
 +16Q S_L(a/R)+8QA_0 S_L(1/(2R))
 +8A_0 2^{-L}+\frac{C_0}{L-1}.
 \tag{10}
~~~

Use $L\ge2$ above all thresholds with both denominators positive, bounding the successive ratios of $N^2t^N$ by $(1+1/L)^2t$. This includes the near-pair error. Constants can be rounded outward to rationals. For a general universal envelope the metric proof alone provides no computable thresholds. Sufficient replacements are effective uniform cone radii and thresholds for each requested $A$, plus computable local measures, covers and test moduli as below. For example take a fixed rational $r_1>r$ and apply the small-block scheme of §2 through $r_1^N$, using a rational approximation to $\log(bN)$ from above within one to choose each integer block length, enlarging its constant bound accordingly. The resulting polynomial tail by integral comparison and geometric tails are effective. For the square estimate group $l-1$ between consecutive squares, bounding the tail by a polynomial times a geometric progression. The onsets must be uniform in the bases actually searched, with no need for a common onset across tuples or rows.

Each individual test is a computable continuous function, multiplied by the cutoff and extended by zero off its interval. For a Cantor cylinder extend by linear ramps to zero within the adjacent gaps of width at least $3^{-n}$, using half that width, with no ramp needed outside $[0,1]$. Elsewhere on the Cantor support the extended test is zero. Coefficients come from integrals over rational boxes, and frequencies, finite product bounds, derivative bounds and cutoff slopes give moduli. A product of length $n$ has at most $(2K+1)^{Dn}$ raw Fourier rows, and the auxiliary polynomial at most $(2K_++1)^n$ after collecting its trials. Writing the binary bases and forming $b^i$ (at most $1+i\log_2 b$ bits for $i\ge1$) are additional costs. No efficiency follows. Cantor integrals are computed by prefix averages with the modulus at $3^{-n}$, and §4 supplies integrals for changing densities.

### Choosing a point

Enumerate rows $i\ge1$ fairly over eligible tuples, rational tolerance and error, array index and matching local certificates. Include one support row per active stage of §4. This is a fair interleaving of finite computations, independent of decisions about future exclusions. For each ordinary row choose strictly increasing integers $L(i,l)$, $l\ge1$, above the thresholds with $L>4/\eta$ and $T_L\le 2^{-i-5}/l^2$. Let $F_{il}$ be $2^{i+5}$ times the sum of its three localized tests over indices $L(i,l)$ through $L(i,l+1)-1$, using square **indices** for $Z$. Thus $\int F_{il}\le1/l^2$. For a support row let every $F_{il}$ be the distance to the periodic set in (9) evaluated at $L^8 F(t)$, of integral zero. Repeating these rows enforces exact membership.

Enumerate real algebraic numbers by polynomial root isolation (square-free reduction, derivative recursion and bisection suffice). Center continuous tents $V_i$ of height four there, finding dyadic radii by strict integral comparisons until $\int V_i<2^{-i-2}$, possible by atomlessness. The potential

~~~math
 \Phi=\sum_i V_i+\sum_i2^{-i-2}\sum_{l\ge1} F_{il}
~~~

has integral at most $3/4$ since $\sum l^{-2}\le2$. Outside $i\le I_0,l\le J_0$ the integral tail is at most $3\cdot2^{-I_0-2}+1/(4J_0)$, valid on every subinterval by positivity. Integrate finite terms over rational intervals by sandwiching indicators with linear ramps and refining, since endpoints have zero mass.

Starting with the whole interval, bisect (use the two Cantor children on code space). At step $n\ge1$ take a child $D_n$ with $\int_{D_n}\Phi<(1+\sum_{j=1}^n2^{-j})\lambda(D_n)$ by dovetailing strict comparisons, breaking simultaneous successes to the left. Additivity and the previous strict bound ensure a positive-mass success. Diameters vanish effectively. Every finite partial sum at the nested point is at most two by continuity and the local averages. Hence $\Phi\le2$, excluding algebraic points and enforcing (9). In code space the inverse point is also transcendental by the defining rational equation.

For a requested row find a matching cylinder or a cutoff value strictly above $1/2$ by parallel search at this point. Coverage proves termination. Since $F_{il}\le2^{i+3}$, each unweighted test in that row is below one throughout the groups. At $N\ge L(i,1)^2$ all four indices are between $\lfloor r^N\rfloor+1$ and $\lceil R^N\rceil$, giving the required strict error including rounding. Repeated small-base tests are paid for by the row weights. No discontinuous discrepancy comparison enters the selector.

This is a point for **each given array**. A common onset even over all finite permutations of natural order is impossible, since a failure can be moved first at every sufficiently large length. For a computable transcendental $x$, at each $N\ge5$ even a tailored computable permutation can put a base with instantaneous scalar star failure at tolerance $1/2$ within the first $2N$ trials. Indeed $(\{bx\},\ldots,\{b^{N-1}x\})$ as $b$ varies is uniformly distributed. Each nonzero integer character gives a polynomial phase of irrational leading coefficient. Its averages vanish by induction from the geometric sum. For degree at least two, replace the average by that of $H$ consecutive translates at cost $O(H/M)$ over $M$ bases. Cauchy–Schwarz and expansion give an upper bound for the limsup of the squared modulus at most $1/H$ because each off-diagonal difference has lower degree and irrational leading coefficient. Let $H$ increase and use trigonometric approximation of box indicators from both sides. Thus search for an unused base with all these entries strictly inside $(0,1/8)$, then append the least unused base as well. Computable strict comparisons suffice, and $(N-1)/N-1/8>1/2$. Starting at $N=5$ gives the rank bound and surjectivity. All four index rates there are zero. This tailored order cannot be primitive recursive for a point selected with the primitive recursive array.

## 6. Terminology and priority

**External input for comparison only.** This comparison uses the repository's [GF-676 source notes](../../../phase94/Typicality/README.md), [Phase 93 audit](../../../phase93/Sources/README.md) and [publication record](../../Results.md). It is an informed comparison of the indicated statements, without a fresh external search or a claim of exhaustive priority. Cross-model review is not independent human peer review.

* Manai's [2026 preserver paper, v1, Theorems 1.1–1.4 and §4.1](https://arxiv.org/pdf/2609.24665v1) already uses a curved inverse and a bad output in the study of operations preserving normality. [Temur, Theorem 1 and §§2–4](https://doi.org/10.5281/zenodo.23031283) constructs a computable absolutely normal input with a reciprocal failing simple normality. Those precedents matter for §1 and selection. Here a specified collection of *joint tests* fails at one input even though every individual nonzero power has the full law.
* Banaji–Yu's [quantitative Theorem 1.1 and Example 1.3](https://arxiv.org/pdf/2503.07508v3) ([2026 journal version](https://doi.org/10.1007/s42543-026-00134-5)) and [qualitative Theorem 1.3](https://arxiv.org/pdf/2606.09743v2) address decay for curved images and analytic vector nondegeneracy under their respective hypotheses. Here one needs only finite neighborhoods at each localization, but must retain their estimates under infinitely many prescribed changes of density.
* [Becher–Slaman, Theorems 2 and 5](https://arxiv.org/pdf/1311.0333v1) prescribe base spectra, and [Becher–Bugeaud–Slaman, Theorem 1](https://www-2.dc.uba.ar/staff/becher/papers/simply.pdf) treat simple normality in powers of bases. Here the exponents label powers of the **number**. Synchronized joint normality amounts to product frequencies for digit blocks at the same positions. In unrestricted digit constructions one can take independent uniform streams and their digitwise sum modulo the radix. Any proper subtuple has product law by solving for an omitted stream, while the whole tuple obeys a relation at each position. Taking overlapping block frequencies follows by the strong law on each residue class modulo the block length. That construction imposes no ordinary-power relation. Finite-state independence via shufflers (Álvarez–Becher–Carton, discussed in [Phase 91](../../../phase91/Distance/README.md)) asks about other readings of streams. Algebraic independence is different again, since the powers here satisfy polynomial identities.
* Fixed scalar laws on every nonzero integer projection give qualitative joint uniformity in each tested base by characters and trigonometric approximation. At a **common tolerance** normalized area on $[0,1/2)^2$ gives all nonzero integer projections density at most two, by integer dilation of one uniform coordinate and convolution. Thus their interval discrepancy is at most $1/2$ by complementation, yet that anchored square has excess $3/4$. This is a distributional obstruction to the direct estimate. The sharp box conclusion uses (3)–(5). Even fixed dimension is essential to the proof. In dimension $2N$ the first $2N$ powers of $0<x<1/4$ have last coordinate below $2^{-N}$ throughout the first $N$ binary samples. This spoils even star passage at tolerance $1/2$ for large $N$, including for a point with every fixed tuple allowed. No moving tolerance is asserted either.
* The posted [Field with Corollary C, v1](https://www.alphaxiv.org/abs/2612.logarithm-subsums-normality-irrationality-exponent) concerns selected logarithm subsums and their digit geometry ([edition scope](../../../../reviews/phase93/Publication.md)). [LS-82](../../../phase90/Field/README.md) gives algebraic independence even over $\mathbb Q(\log 2)$, with absolute normality and irrationality exponent two for nonconstant rational expressions over $\mathbb Q$ in finitely many generators and the joint criterion modulo constants. [LS-85](../../../phase92/FieldLean/README.md) has its own kernel-verified selector over $\mathbb Q$. Both algorithms remain frozen. [C1](../README.md) identifies finite downward-closed patterns from GF-676. C2 adds the explicit floors, countably many simultaneous obstructions, arbitrary trial order and array onsets for newly selected points. We infer no exponential law for either original stream, no irrationality exponent for our witnesses and no digit law for $\log 2$.

## 7. Finite certificate

[verify.py](verify.py) uses only integer and rational arithmetic. It subtracts the two anchored volumes in §1 for $k=1,2,3,4$, checks the four-zero threshold through $d=200$ and checks grid losses through weight 64. The two incidence algorithms treat triples and the overlapping family $\{-i,i,i+1\}$ for $i\ge1$. They are compared with exhaustive subset decisions on twelve and eleven labels, respectively, with further large-index examples. The common-prefix tests exhibit ambiguity if enumeration can continue after an arbitrary finite cutoff. Undecidability itself is the reduction in §3.

The derivative inequalities are sampled for the triple factor with $C=3$ on $[1,2]$ and for signed Laurent examples. The eight stages use synthetic prior costs to test both scale inequalities. For vector rows the script exhausts all nonzero two-coordinate rows at positions 3 and 4 with digits from $-1$ through 1 over eight bases, including $10^9$ and $10^{12}$. It compares direct and Horner evaluation, checks leading tails, tests every oriented pair, and clears roots by integer powers in the width estimate. Counts of exact and interior witnesses refer to row pairs, while the ordered count refers to base pairs. Extra controls test strict boundary exclusion, the reverse orientation, the dimension trap and the scalar versus box discrepancy gap.

In a fresh directory containing just the verifier and [expected.txt](expected.txt), run

~~~sh
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

Both modes must exit zero with empty stderr and stdout byte-identical to the transcript. Replacing its final LF by an exclamation mark must give exit one and no stdout. The finite checks certify no infinite law, selected digits or runtime bound. The extensions here are paper proofs, without Lean verification.
