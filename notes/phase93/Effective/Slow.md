# Arbitrarily late failures in powers of two

**Paper proof (B2).** Given an open rational interval in $(0,1)$ and any unbounded nondecreasing computable schedule $f$ on positive integers, one can compute an absolutely normal $x$ there and increasing integers $N_j$ and $b_j=2^{r_j}$ such that

~~~math
 D_{N_j}^*(x;b_j)>1-2^{-j},\qquad
 b_j<f(N_j),\qquad \log b_j/N_j<1/j.
~~~

The star here is star **discrepancy**. Hence for every fixed real $0<\epsilon<1$ and **all four** [ranges](README.md) $R$, eventually along this same sequence

~~~math
 1\le R_x(N_j,\epsilon)<b_j<f(N_j),\qquad
 \liminf_{N\to\infty} N^{-1}\log R_x(N,\epsilon)=0.
~~~

The extra constraint on $N_j$ matters for fast schedules. In fact the failures persist as upper bounds on the persistent ranges at **every earlier start** with that tolerance. All four ranges still diverge for each fixed tolerance. The same subsequence gives the upper bounds for tolerances tending to zero, whether frozen at the start or retested at each length (at the start itself the tests agree). There is no corresponding divergence claim for moving tolerances.

## What stays protected

Maintain a closed rational interval $J$ and a finite list of protections $(a,e,L)$ with integer base $a\ge2$, rational tolerance $0<e<1$ and integer onset $L$. Each protects **every** length $M\ge L$. Use the [A1 grid test, §3](../Frontier/README.md) with $d=e/2$, $g=b_0=\lceil4/(e-d)\rceil$, least $k\ge1$ with $a^k\ge b_0$. At length $M$ mark all depth $M+k-1$ base-$a$ cylinders on which some covered grid arc has selected-block frequency $>p+d$ in a nonempty residue class modulo $k$, with $p$ the fraction of selected cells. Forbid their open interiors. Off the rational endpoints this includes every extreme failure. The mass charged is at most

~~~math
 g^2 k(1+2d^2)^{-\lfloor M/k\rfloor}\le C v^{-M},
 \qquad C=g^2 k(1+2d^2),
~~~

where $v=1+2^{-h}$ for the first positive $h$ with $v^k<1+2d^2$. This follows by splitting disjoint digit blocks as in A1. All onsets and constants are stored per protection.

The invariant is a certified positive rational lower bound $m$ on the Lebesgue measure of $J$ minus **all** forbidden interiors (call the remainder $F$). Start with any closed dyadic interval strictly inside the given interval, the empty list and $m=|J|$. For any rational subinterval, compute lower bounds by subtracting the exact clipped finite union through $M<U$ and the sum over protections of $C v^{-\max(U,L)}/(1-1/v)$. These converge to the actual remaining mass as $U$ increases. In particular positive intersection in measure is semidecidable.

## Forcing a long bad prefix while keeping the invariant

At stage $j\ge1$ set $s=j+2$. Except for its **first** digit, constrain each of the first $N$ digits in base $b=2^r$ to the first $b/2^s$ values, with $r>s$. Equivalently fix to zero the first $s$ bits of binary blocks 2 through $N$ of width $r$. Let $\nu$ be uniform Lebesgue measure conditioned on these constraints alone, of original probability $2^{-s(N-1)}$. It agrees with Lebesgue measure on depth-$r$ dyadic cells and is absolutely continuous for each finite $N$.

Here is the essential uniform estimate. A depth-$t$ binary cylinder has probability at most $2^{-t}2^{st/r}$, since at most $\lfloor t/r\rfloor$ constrained blocks have begun. A base-$a$ cylinder of depth $u=M+k-1$ has length $w=a^{-u}$. Take the least $t$ with $2^t\ge a^u$. The intersecting dyadic cells have total length at most $w+2\cdot 2^{-t}\le3w$. Put $A$ equal to the least integer with $2^A\ge a$, so $t\le Au$. For each protection fix $z=(1+v)/2$. Require $z^r\ge 2^{sA}$, an integer-power comparison achievable simultaneously for the finite list. Thus each such cylinder costs at most $3wz^u$ under $\nu$. Summing over the marked cylinders bounds the probability of an old forbidden event by

~~~math
 3Cz^{k-1}(z/v)^M .
~~~

This bound is uniform in the forced length, including lengths far beyond the forced digits. It works even for $a=2$ and for every old power of two. The gain comes from spacing the forced bits widely compared with each earlier tolerance.

1. Choose the least integer $U\ge1$ for which the sum of the last geometric bounds over the list and $M\ge\max(U,L)$ is below $m/4$. Delete only the earlier forbidden intervals from $J$ to form a finite union $G$ of closed intervals of mass at least $m$.
2. Increase $r>s$ beyond the preceding exponent (initially zero), satisfying all the power comparisons and $2c\,2^{-r}<m/4$, where $c$ counts components of $G$. Whole depth-$r$ cells inside $G$ lose at most two cells per component. Therefore $\nu(G)>3m/4$ and $\nu(F)>m/2$ **for any finite forced length**.
3. With this $b$ fixed, choose $N=N_j>N_{j-1}$ (initially zero) with $N>jr$, $N>2^{j+2}$ and $f(N)>b$. For computable real values one can search increasing $N$ using approximations within $1/2$ and demanding the lower endpoint exceed $b$. This terminates. Then $\log b/N<1/j$, and for the interval $[0,2^{-s})$ at least $N-1$ samples are inside, giving excess at least $1-1/N-2^{-s}>1-2^{-j}$.
4. The finite union of constrained depth-$rN$ cylinders meets $F$ in Lebesgue mass greater than $2^{-s(N-1)}m/2$. Remove their endpoints, the endpoints of $J$ and the first $j$ rationals in $[0,1]$ ordered by reduced denominator then numerator. Search for a closed dyadic subinterval inside one remaining open piece, length at most $2^{-j}$, with positive certified remaining mass. Try mesh depths and union cutoffs up to $h$ for $h=1,2,\ldots$, in increasing order, leftmost first. The open pieces are covered by such cells up to a null set, so some finite certificate succeeds. Keep that interval and its positive lower bound $m'$.
5. Add protections for $2\le a\le j+1$ at tolerance $1/(j+1)$, with the first common onset $L>N$ whose new geometric tails sum to less than $m'/2$. Keep **all** old protections and set $m=m'/2$ on the chosen interval. This proves the invariant for the next stage.

The nested intervals give a computable irrational limit. Each forbidden interior once installed misses the limit since every subsequent interval meets its closed complement and diameters shrink. No rational cylinder endpoint can spoil the digit tests. Thus every fixed base passes arbitrarily small fixed tolerances from their recorded onsets, which proves absolute normality by [A1 §1](../Frontier/README.md). The forced finite prefixes also survive. The full tail argument in steps 1–2 is needed because density alone gives no intersection guarantee.

## Quantifiers and separation

For any finite binary word, use its open cylinder for this algorithm and [B1](Selection.md). Both answers are computable and absolutely normal. Their lower exponential rates differ at **every** fixed tolerance since $I(\epsilon)>0$. This proves distinctness without needing to predict the first differing digit. Neither construction needs a convergence oracle.

For an arbitrary, possibly noncomputable, unbounded nondecreasing schedule, the same choices give existence, with the search in step 3 relative to the schedule. The computable theorem chooses a witness **after** the schedule is given. Indeed for this witness the recorded onsets give a computable divergent persistent lower schedule at any fixed rational tolerance by running maxima over finite base lists and capping the certified range at $N$. Thus it could not defeat every computable divergent schedule there. Compare [Becher–Slaman, Theorem 4 and Remark 2.4](https://arxiv.org/pdf/1311.0333v1) on slow fixed-base convergence and delays at shrinking tolerances, and the [source comparison](../Sources/README.md). Here the tolerance can stay fixed and the exceptional base changes.
