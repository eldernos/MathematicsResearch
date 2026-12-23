# A sharp signed discrepancy profile for binary Champernowne

**Paper proof.** Let $x=0.11011100101\ldots$ in base two be obtained by concatenating the positive binary integers. For the first $N$ shifts starting at zero let $D_N$ denote extreme interval discrepancy and $D_N^*$ star discrepancy. Then

~~~math
 \limsup_{N\to\infty}(\log_2 N)D_N
 =\limsup_{N\to\infty}(\log_2 N)D_N^*=\frac23 .
~~~

The partial-width profile (1) is the binary specialization
$\Phi_{2,1+t}(z)$ of [GF-564, Phase 65, Theorems A–C](../../phase65/w1-x-wildcard-opus.md).
That result already establishes the all-base profile and gives 2/3
at the ends of complete binary widths. The additional step here is
its sign throughout each binary width. This identifies both
discrepancies with one leading profile and gives the exact limsup. A finite grid certificate also gives $D_N<1/94$ at **every** $N\ge63\cdot2^{64}+1$. The latter implication uses only the initial grid bound and exact succession **after** that cutoff. We give an independent seed-free proof for the usual number and identify where a finite history is indispensable for the larger class.

[Becher and Graus](https://arxiv.org/abs/2407.13114) give an elementary discrepancy argument and discuss Schiffer's earlier order theorem. The order $1/\log N$ itself is old. Our calculation keeps signed errors for partial widths, including the digits borrowed from the next integer. For the earlier order theorem see also [Schiffer, Theorem 1](https://doi.org/10.4064/aa-47-2-175-186).
We make no global priority claim. The [literature review](../../../reviews/phase89/Literature.md)
predates this sign proof. The original survey could not access the 1975 paper by Shiokawa and Uchiyama.
A later [volume scan](https://real-j.mtak.hu/7423/) resolves the comparison.
Their Theorem 1 on p. 10 uses all fixed-width words including leading
zeros and the count of zeros minus ones. That is a different expansion
and a single test endpoint. GF-564 already gives the uniform profile
approximation and the extreme limit set, with a star-discrepancy
remark. The new assertion concerns the sign at partial widths. See [the coarser all-base argument](Champernowne.md) and [review of its seed comparison](../../../reviews/phase89/CG.md).

## Definitions and bounds for the profile

Let $C_N(x_0)$ count shifts in $[0,x_0)$ and set $H_N(x_0)=C_N(x_0)-Nx_0$. Thus $ND_N$ is the oscillation (supremum minus infimum) of $H_N$ on the closed unit interval. Star discrepancy uses the supremum of its absolute value. In what follows $z$ denotes the endpoint $x_0$, not the number being expanded. Put

~~~math
 T(z)=\sum_{i\ge0}2^{-i}\|2^iz\|,\quad
 K(y,z)=\min(y,z)-yz,\quad
 B(t,y)=\min(t,(2y-1)_+)-ty .
~~~

The first function is the Takagi function. On $0\le t,z\le1$ define

~~~math
 F(t,z)=-T(z)+\sum_{d\ge0}2^{-d}B(t,\{2^dz\})
                 +\sum_{j\ge0}2^{-j}K(\{2^jt\},z).
 \tag{1}
~~~

Both summands involving fractional parts vanish at the two ends of the wrapped argument. The series converge uniformly by geometric comparison, giving a continuous function. For $y\le1/2$ one has $B=-ty$, and for $y\ge1/2$ one has $B=-t(1-y)+K(t,2y-1)$. Consequently $B(t,y)\ge-t\|y\|$. It can be positive:
$B(1/2,3/4)=1/8$. Discarding it to obtain an upper bound, as in
the first draft, would be incorrect. The following argument uses
the [independent sign estimate](../../../reviews/phase89/Sharp.md).
There is also a [doubling-orbit proof](../../../reviews/phase89/Profile.md).

Put $g(y)=2y(1-y)$. At or below $1/2$ the cost $\|y\|-B(t,y)$ is at
least y. Above $1/2$ the maximum of B in t occurs at $t=2y-1$,
where it is $(2y-1)(1-y)$. Thus the cost there is at least
$2(1-y)^2$. Subtracting $g(y)-g(\{2y\})/2$ from the respective
lower bounds leaves $y(1-2y)$ on the first half and zero on the
second. Multiply these inequalities along $y=\{2^dz\}$ by
$2^{-d}$ and sum. The g terms through $d=m-1$ sum to $g(z)-2^{-m}g(\{2^m z\})$, with vanishing last term.
The combined cost in the first two series of (1) is therefore at
least $g(z)$. The positive K series is at most $g(z)$ since
$K(y,z)\le z(1-z)$. We have proved $F\le0$.

To bound T above, pair consecutive summands and use $\|z\|+\|2z\|/2\le1/2$. Summing the geometric majorant gives $T(z)\le(1/2)/(1-1/4)=2/3$. Equality holds at $z=1/3$. Thus
$-(1+t)T(z)\le F(t,z)\le0$, with zero at both endpoints. Moreover $F(0,z)=-T(z)$ and $F(1,z)=-2T(z)$.

## Finite formula with a supplied initial histogram

Write $T_u=(u-1)2^u+1$ for the total digit length through width u, distinct from the function T. Fix $k\ge1$, $Q=2^k$, $u\ge k-1$ and $N_0=T_u$. Suppose the expansion after digit $N_0$ consists of the consecutive integers starting at $2^u$. No condition on the earlier digits is needed. The certificate stores the histogram of k-words at the first $N_0$ starts, including $k-1$ actual lookahead digits. At each grid endpoint $z=i/Q$ define the residual

~~~math
 \Delta(z)=H_{N_0}(z)+2^u T(z).
~~~

Choose the unique $r>u$ with $T_{r-1}\le N<T_r$, put $L=2^{r-1}$ and write $N=T_{r-1}+rA+f$, with $0\le f<r$ and $0\le A<L$. Let $t=A/L$. For all grid endpoints simultaneously,

~~~math
 \left|H_N(z)-\Delta(z)-L F(t,z)\right|\le Q+3r+2 .
 \tag{2}
~~~

**Complete widths.** At width $s\ge k$ the count of a k-word w is $2^{s-k}(\#1(w)+(s-k)/2)$ by the [internal and successor count](Champernowne.md#initialization-with-a-finite-certificate). For each digit position $i+1$, starting with $i=0$, the integral of that bit minus $1/2$ on $[0,z)$ equals $-2^{-i-1}\|2^iz\|$ by splitting into its periods. Integrating the centered counts gives $-2^{s-1}T(z)$ since higher terms vanish on the grid. From widths $u+1$ to $r-1$ this gives $H_{T_{r-1}}(z)=\Delta(z)-LT(z)$ exactly.

**Whole integers in the last width.** Index the consecutive integers by $n=L,\ldots,L+A-1$. A starting position has d digits left in n, including that position. The f remaining starts will cost at most f in total. We may take $0\le z<1$, since the endpoint 1 gives zero identically.

- At $d=r$ with $r\ge k$ the count is the number of $n<2Lz$, since the threshold is an exact multiple of a leading cylinder. Its centered value is $L B(t,z)$.
- At $k\le d<r$, put $q=2^d$. Membership means $n\bmod q<qz$, with integer threshold. The range starts at a multiple of q. Complete q-cycles have zero excess, and the remainder contributes exactly $qK(\{A/q\},z)$. These are the terms with $0\le j\le r-1-k$ in the last sum of (1), after multiplying by L. The omitted tail is bounded by $Q/2$, since $K\le1/4$.
- At $1\le d<k$, write $qz=a+y$ with $a$ an integer and $0\le y<1$. The point is in the interval if its residue is below a, or if its residue equals a and the successor begins below y. In this partial width even the last successor has width r, because $A<L$. The second test is exactly $n+1<2Ly$ since y is a grid value at depth $k-d$. There are $P$ eligible initial integers with $|P-L\min(t,(2y-1)_+)|\le1$. The number among them in the specified residue differs from $P/q$ by at most one. The count with residue below a differs from $Aa/q$ by at most $q/4$ by the same K formula. Subtracting $Az$ gives $(L/q)B(t,y)$ within $q/4+2$. This keeps the actual successor, including the outgoing carry for the last start of any shorter prefix.

Summing the errors gives (2), since $\sum_{d=1}^{k-1}2^d<Q$ and $k\le r$. The terms of B with $d\ge k$ vanish. For $N=N_0$ the same formula uses $A=f=0$.

## Every later cutoff

Suppose the oscillation of the certified residual is bounded by W. By (2), the range of the centered counts on the grid is at most $W+2(Q+3r+2)+(2/3)L(1+t)$. Inner and outer grid intervals bracket any half-open interval with length error at most $2/Q$, including short intervals with an empty inner bracket. As $N\ge(r-2)L(1+t)$, for $u\ge2$ we obtain

~~~math
 D_N\le \frac{2}{3(r-2)}
  +\frac{W+2(Q+3r+2)}{(r-2)2^{r-1}}+\frac2Q .
 \tag{3}
~~~

All terms are nonincreasing in r. In particular at $u=64,k=16$ the single sufficient test $W\le2^{40}$ implies $D_N<1/94$ thereafter. The [exact check](profile.py) calculates W using the width-15 string with fifteen lookahead digits, then the complete-width identity transports it unchanged to width 64. This calculation uses no literal enumeration of the width-64 digits. Indeed $W\le T_{15}+(2/3)2^{15}$ already suffices for the actual generator. The [finite replay](profile_expected.txt) also gives the comparison at width 32.

The same theorem applies if those first $T_{64}$ digits came from another source and only the subsequent integer succession is known. For this class a small W matters. With the initial string replaced by zeros, at least $N_0-1$ points start with two zeros, so $D_{N_0}\ge3/4-1/N_0$, and even the next doubling retains at least $N_0-1$ such starts, giving $D_{2N_0}\ge1/4-1/(2N_0)$. Yet the post-cut rule and initial integer of that rule are identical. For the true Champernowne number one can instead rely entirely on succession from width one. For the ordinary number GF-564, Theorem A, even gives the
mesh-free bound $2/(3(r-2))+(2r^2+6r)/((r-2)2^{r-1})$ for
$r\ge3$ after applying the sign result. The certificate is useful
when only future succession and a finite initial statistic are
given. It does not improve this earlier error estimate for the
fully specified number. At fixed k the mesh term in (3) does not decay.

## Exact asymptotic envelope

For the true number take $k=\lfloor r/2\rfloor$ and $u=k-1$ anew at each large r. Now $|\Delta|\le T_u+2^u=O(k2^k)$. The normalized error in (2), after division by L, tends to zero uniformly on the grid. Between adjacent grid endpoints the uncentered count is monotone. The extra error for $H_N/L$ is at most $N/(LQ)=O(r/Q)$ besides the modulus of continuity of F in z. This proves uniform approximation over all endpoints, with $t=A/L$ even when f is nonzero. Also $N/L=r(1+t)-2+O(r/L)$ and $\log_2N=r+O(\log r)$. Consequently both $(\log_2N)D_N$ and $(\log_2N)D_N^*$ differ by $o(1)$ from

~~~math
 \Psi(t)=\frac{-\min_{0\le z\le1} F(t,z)}{1+t}.
~~~

Every $t\in[0,1]$ is approached by such cuts, including 1 by $A=L-1$. Hence both limit sets equal the image of this continuous function. The upper bound $2/3$ is attained at 0 and 1. For $0<t<1$ the contribution $K(t,z)$ is strictly positive at each interior z, so $\Psi(t)<2/3$. At $z=1/2$ we have $F(t,1/2)=-(1+t)/2+T(t)/2$, giving $\Psi(t)\ge1/6$. In particular the scaled discrepancy does not converge, and the same leading constant holds for star and extreme discrepancy at each relative cut.

The course of the proof matters. The initialized bound propagates a fixed histogram. The limit formula instead varies the grid and uses all complete widths. Neither statement transfers to an arithmetic constant lacking these successor counts.
