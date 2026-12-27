# Selecting both sides of the exponential law

**Paper proof (B1).** In any nonempty open rational subinterval of $(0,1)$ one can compute a transcendental $x$ such that for **every** nonconstant $R\in\mathbb Q(t)$ and every real $0<e<1$, all four [ranges](README.md) of $y=\{R(x)\}$ satisfy

~~~math
 \lim_{N\to\infty}\frac{\log R_{\rm range}(N,e)}N
 = I(e)=\inf_{0<p<1-e}D_{\rm KL}(p+e\parallel p).
~~~

Here $D_{\rm KL}(q\parallel p)=q\log(q/p)+(1-q)\log((1-q)/(1-p))$. For rational $e$ and rational $\delta>0$ the algorithm returns an onset after which all four normalized logarithms differ from $I(e)$ by less than $\delta$, uniformly computable from the interval, expression, $e,\delta$. Taking the identity gives the requested individual real. The last section extends the construction to countably many generators.

## Rational searches

Use natural logarithms. Enumerate finite rational data by increasing total code size (sum of absolute numerators, positive denominators, list lengths and nonnegative indices, with reduced fractions and explicit exponents), breaking ties lexicographically. For strict real comparisons search at round $h=1,2,\ldots$ through codes of size at most $h$ with interval bounds of precision $2^{-h}$ on each elementary value, accepting only certified strict inequalities. Use exact rational interval arithmetic, refining past zero denominators when their signs are known. This dovetailing avoids waiting on an equality. For sequential choices below freeze each successful result before the next search.

* For $\log u$, $u>0$ rational, sum $2\sum_{i=0}^{m-1}w^{2i+1}/(2i+1)$ with $w=(u-1)/(u+1)$. Add and subtract $2|w|^{2m+1}/((2m+1)(1-w^2))$. For $\exp u$ at $u\ge0$ sum through degree $m$, adding at most $u^{m+1}/((m+1)!(1-u/(m+2)))$ when $m+2>u$. Both tails follow by geometric majorization. Invert for negative arguments. Use the first truncation giving the requested width.
* For $F(p)=D_{\rm KL}(p+e\parallel p)$, [A1 §2](../Frontier/README.md) proves strict convexity, an interior minimizer and continuity of $I$. Search rational $0<l<r<1-e$ with $F'(l)<0<F'(r)$, where
  $F'(p)=\log((p+e)(1-p)/(p(1-p-e)))-e/(p(1-p))$.
  Use the lower endpoint of $F(l)+(r-l)F'(l)$ and upper endpoint of $F(l)$, searching endpoints and precision together until the requested width holds. The tangent bound and arbitrarily close brackets prove termination. This computes the same rate as the parametric inverse in A1, beginning $2e^2+4e^4/9+O(e^6)$. No symmetry assumption enters.

## A pair of finite tests at every length

First work in the target variable $y\in[0,1)$ with Lebesgue measure. Given $(e,\delta)$ choose rational $d,c,r$ with $0<d<e$, $c>0$, $r>1$ and

~~~math
 I(e)-\delta/2<\log r< I(d)-c .
~~~

Set $g=b_0=\lceil4/(e-d)\rceil$ and $k_b$ least positive with $b^{k_b}\ge b_0$. Forbid any extreme failure $D_N(y;b)>e$ with $2\le b\le\lfloor r^N\rfloor$. By [A1 §3, (2)](../Frontier/README.md), the sum of these exceptional measures from $L$ onwards is bounded by

~~~math
 A(L)=g^2\frac{(1+c)^{-L}}{1-(1+c)^{-1}}
 +\sum_{2\le b<b_0}g^2 k_b^2
 \frac{(1+2d^2)^{-\lfloor L/k_b\rfloor}}{1-(1+2d^2)^{-1}} .
~~~

The first term pays for the growing number of large bases. The other terms pay for all residue classes of small-base block starts.

For the opposite test choose rational $s>1$ with $I(e)<\lambda=\log s<I(e)+\delta/2$. Use $H_N=\lceil s^N\rceil$. Forbid the event that **all** $H_N\le b<2H_N$ pass $D_N^*(y;b)\le e$. The following choices make [A2 §§2–4](../Resonance/README.md) effective.

1. Find rational $0<p<1-e$ with $F(p)<\lambda$, then rational $p+e<\tau<1$, $0<u<p/3$ with $v=p-3u/2$ and $D_{\rm KL}(\tau\parallel v)<F(p)+(\lambda-F(p))/3$. This is possible by continuity. Choose rational $1<a<s$ with $D_{\rm KL}(\tau\parallel v)<\log a$.
2. Set $\sigma=(\tau-p-e)/2$. Take the first $\eta=2^{-h}$, $h\ge1$, with $\eta<\sigma/2$ and $\eta<\sigma\exp(-(2\lambda+1)/\sigma)$, using a positive rational lower bound for the second cap (refine until positive). Then $D_{\rm KL}(\sigma\parallel\eta)>2\lambda$ as in A2. Use $K=\lceil1/(u\eta)\rceil$, $C=K^2(31+30K)$, $w=(1-\tau)v/((1+\tau)(1-v))$. Here $u$ is the inner taper margin and $C\ge C_K^*$.
3. For $N\ge\max(3,2+\lceil1/\sigma\rceil,1+\lceil2/(1-\tau)\rceil)$ the retained $N-1$ positions give a passing weight at most $s^{-2(N-1)}$ by A2 Lemma 2.2. Its binomial mean for $b\ge K+1$ satisfies $\mu_N\ge w a^{-N}/N$ by Lemma 2.4. This uses the single binomial term at $\lceil\tau(N-1)\rceil$, including its rounding loss. No unknown asymptotic onset remains.
4. Increase $L$ from the preceding minimum until $H_L\ge2K+2$ and
   ~~~math
   2s^2 L(a/s^2)^L\le w,\qquad
   \rho=(1+1/L)^3 a/s<1.
   ~~~
   The ratio condition makes the first left side decreasing thereafter. Thus a passing weight is at most $\mu_N/2$. A2 Theorem 3.1 and Chebyshev in §4 bound the shell failure by $4C N^2/(H_N\mu_N)\le(4C/w)N^3(a/s)^N$. Summing by successive ratios costs at most
   ~~~math
   U(L)=\frac{4C}{w}\frac{L^3(a/s)^L}{1-(1+1/L)^3 a/s}.
   ~~~
   These rational tests eventually succeed and remain valid as $L$ increases.

Also require $L>4/\delta$. At any requested rational budget $\beta>0$ take the first such $L$ with $A(L)+U(L)<\beta$. This determines the onset. Off all forbidden events from $L$ on, every range at $N\ge L$ lies between $\lfloor r^N\rfloor$ and $2\lceil s^N\rceil$, since the lower cutoff increases and the upper failure occurs already for star at $N$. The rounding costs are bounded by $\log 2/N$ and $\log 4/N$ respectively. This proves the promised slack. Intersect over rational pairs, then squeeze an arbitrary real tolerance by rational tolerances below and above using monotonicity and continuity. Positive rates give absolute normality by A1 §1.

## Computing the finite sets

For each base cut at $y=j/b^i$ for $0\le i<N$, $0\le j\le b^i$, and at $j/(b^i-b^h)$ for $h<i$ and $0\le j\le b^i-b^h$. On each open piece the floors and order of the fractional parts are constant. Write the sorted affine forms as $z_i$, now indexed from 1. The two one-sided errors are the maxima over $i$ of

~~~math
 i/N-z_i,\qquad z_i-(i-1)/N .
~~~

Use the maximum of these maxima for star, their sum for extreme. Thus compare all $2N$ forms or all $N^2$ pair sums with $e$. Cut at isolated equalities, treating identical constants exactly. Evaluate at a midpoint of each resulting interval and separately **at each cut**, using the actual floors, last tied index for the first maximum and first for the second. This handles strict failures, closed passes and zero wraps. A1 §1 or [the calculation here](README.md) proves the formulas by half-open complementation. Take the finite Boolean unions and intersections on the common partition. Closing a finite union adds only finitely many endpoints, hence no mass.

For scale, even the wrap cuts alone in one base include $b^{N-1}+1$ distinct points. A crude count of raw wrap and order cuts through $B$ is

~~~math
 Q(N,B)=\sum_{b=2}^B\left(\sum_{i=0}^{N-1}(b^i+1)
 +\sum_{0\le h<i<N}(b^i-b^h+1)\right).
~~~

At most $(Q+1)(N^2+2N)$ more threshold cuts suffice by working base by base. One may take $B=\max(\lfloor r^N\rfloor,2H_N-1)$. This describes just one length before preimages, padding or overlaps. The algorithm below proves computability without a feasible runtime claim.

## Pullback and exact mass accounting

Use a closed dyadic starting interval $J$ strictly inside the requested interval, chosen at the first possible mesh, leftmost first. Work with **unnormalized** Lebesgue measure there. Enumerate all triples $(P/Q,e,\delta)$ by the code order above, starting at $i=1$, with rational-coefficient polynomials, $Q\ne0$, $H=P'Q-PQ'\ne0$. Zero tests are coefficient tests. A zero derivative means a rational constant (reduce by gcd and use divisibility by the derivative in characteristic zero). Exclude such images from the law. A rational has a fixed congruent-to-one bad base for extreme discrepancy, and a fixed denominator multiple sending all but the first sample to zero for star at large lengths.

Give row $i$ budget $q_i=|J|2^{-i-1}$. Perform these finite operations.

* Subdivide $J$ dyadically into equal closed cells until cells where natural rational interval evaluation of $Q,H$ fails to exclude zero for either have total length $<q_i/8$. This terminates since polynomial interval widths tend uniformly to zero and nonzero polynomials have finitely many roots. Cover these cells by relative open intervals of total length $<q_i/4$, enlarging each end by $q_i/(32(1+n))$ for $n$ such cells. This one-time exclusion handles poles and critical points.
* On each remaining cell $C$, $R=P/Q$ is strictly monotone with $|R'|\ge m_C>0$ given by the lower bound for $|H|$ divided by the squared upper bound for $|Q|$. Bound $|R|$ above by an integer $T_C$ using interval division. For a closed target union in $[0,1]$ use translates by **all** integers from $-T_C-1$ through $T_C$, including both endpoint representatives if necessary. The inverse-length bound from the mean value theorem gives a total multiplier
  $D=1+\sum_C (2T_C+2)/m_C$.
  Choose the test onset $L_i$ above with $\beta=q_i/(4D)$.
* For each $N=L_i+j$, $j\ge0$, close the combined forbidden union and pull back the translated intervals on each safe cell. Intersect first with the exact image interval. Preimages of the clipped ends are computable by monotone bisection with rational equality tests, reversing order on decreasing cells. Include singletons. For $n$ resulting intervals and $t=q_i2^{-j-3}$, bracket each endpoint to width $<t/(8(n+1))$ and extend each outer end by that much again, using relative open intervals. Added length is $<t$ even summed before merging. Empty lists cost zero. Integer translates introduce no positive extra mass at the wrap.

The row costs at most $q_i$ including all padding. Its tail after processing the one-time exclusions and lengths below $V\ge L_i$ costs at most
$D(A(V)+U(V))+q_i2^{-(V-L_i)-2}$.
This tends effectively to zero. Index lookup by a given expression and pair terminates, so its $L_i$ is computable independently of finding the point.

Let $F$ be the compact complement in $J$ of all these open exclusions. It has measure at least $|J|/2$. For a candidate closed interval $J'$ at round $h$ process rows $i\le h$ through lengths below $V_i=L_i+h$. Subtract from $|J'|$ the **exact** length of the finite union clipped to $J'$ (sort rational endpoints and merge overlaps), then subtract the displayed tails and $|J|2^{-h-1}$ for later rows. Cap each displayed tail by its row budget. These rational lower bounds converge to $|F\cap J'|$ by first bounding late rows geometrically and then taking limits on finitely many early rows.

Bisect the current interval, trying both closed halves at each round starting at 1. Keep the first half with strictly positive lower bound, left first on ties. One succeeds by additivity up to a null endpoint. The nested intervals shrink geometrically to a computable point of $F$ by closedness. Every nonzero polynomial occurs as denominator of a nonconstant expression (use $1/Q$ for nonconstant $Q$), so this point is transcendental. Each nonconstant image is also transcendental by clearing an algebraic equation. To extract any finite radix prefix, refine interval evaluation until the scaled image lies strictly between consecutive integers. Irrationality proves termination, also for the identity and integer-part removal.

**Small branch check.** At $N=b=2$, the two points have circular gaps $y,1-y$ and extreme discrepancy $\max(y,1-y)$, including $y=0$. At $e=3/4$ pad the closed failures by $1/64$ in $[0,1]$. The left quarter is entirely covered and rejected. The next quarter has remaining length $15/64$ before future exclusions, hence at least $11/64$ with a future budget $1/16$. This is a miniature mass calculation, separate from the large asymptotic onsets.

## Countably many generators

The same rate and uniform onset conclusion holds for **one uniformly computable sequence** $(x_i)_{i\ge1}$ and all nonconstant rational expressions in finitely many of them. Here are the extra details needed to keep the mass calculations effective.

Use product Lebesgue measure on $J\times[0,1]^{\mathbb N}$ with $J$ the first coordinate. Enumerate finite-support polynomials and select the first nonzero partial $H=(\partial_kP)Q-P\partial_kQ$ per row. The zero-partial test follows by the univariate argument over the remaining function field, one variable at a time. Work in finite boxes including the first and all used coordinates. The unsafe-cell search still terminates. A nonzero polynomial has null zero set by induction and slicing outside the common zero set of its coefficients. Uniform interval convergence therefore makes the total unsafe volume tend to zero. Enlarge the finite unsafe union to relative open boxes by the first common dyadic padding giving total volume below $q_i/4$. On safe boxes the same $D$ works by slicing in coordinate $k$ and integrating over transverse volume at most one per box.

For a finite length, approximate the preimage of the closed translated union on each safe box by dyadic subdivision. Keep boxes whose interval image meets the union, discarding only certified misses. Mark as uncertain kept boxes whose interval image is not contained in the union. Stop when their total volume is below $t/2$. This terminates because the exceptional level sets $P-cQ=0$ for the finitely many boundary values $c$ are null, and on safe boxes interval widths tend uniformly to zero. Enlarge kept closed boxes to relative open boxes by common dyadic padding costing less than $t/2$ in total extra volume. Exact unions use the rectangular grid of all rational endpoints in the finite combined support. Thus all tail and lower-bound rules survive.

Bisect coordinates in order $1,1,2,1,2,3,\ldots$ using the same positive-mass test. Every coordinate shrinks effectively. A forbidden open cylinder containing the limit would contain some whole late box, impossible. Denominator avoidance now gives algebraic independence, and the same digit algorithm applies. This supplies a new selection with the rate for individual field elements outside $\mathbb Q$. It makes no assertion about the rate of joint rectangle discrepancy, continued fractions, irrationality exponents or the label streams of [LS-82](../../phase90/Field/README.md) and [LS-85](../../phase92/FieldLean/README.md).
