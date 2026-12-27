# How many bases pass at once?

**Paper proof · Phase 93 A1.** For almost every real in the unit interval, simultaneously for every real $0<\epsilon<1$, every $0<\lambda<I(\epsilon)$ and all sufficiently large $N$, **every** base from 2 through $\lfloor e^{\lambda N}\rfloor$ passes extreme and star discrepancy at tolerance $\epsilon$ at **every** length $M\ge N$. The rate starts at $2\epsilon^2+4\epsilon^4/9+O(\epsilon^6)$. The [shrinking tolerance proof](Shrinking.md) gives the lower bound down to $N\epsilon_N^2/\log\log N\to\infty$.

The baseline below uses Weyl's polynomial equidistribution argument. The range estimate uses only digit cylinders, binomial tails and summable unions. The shrinking version adds a maximal estimate. Neither proof needs the matching upper bound (A2), effective selection (B), a singular measure estimate or numerical data. This is a Lebesgue theorem. It supplies no particular computable witness, no assertion for every element of a field, and no conclusion about an unchanged named constant. Cross-model review is not independent human peer review.

## 1. Ranges and limits

Write $y_n=T_b^nx=\{b^nx\}$ for $0\le n<N$, $b\ge2$ integral, $N\ge1$. Use the terminating expansion at radix endpoints. For a half-open set $J$ of length $|J|$ let $E(J)=N^{-1}\#\{n:y_n\in J\}-|J|$. Put

~~~math
D_N(x;b)=\sup_{0\le u\le v\le1}|E([u,v))|,\qquad
D_N^*(x;b)=\sup_{0\le v\le1}|E([0,v))|.
~~~

An arc is the projection modulo one of $[s,s+\ell)$ with $0\le\ell\le1$. Its complement is the projection of $[s+\ell,s+1)$, including the shared cut on exactly one side even at a sample point. Their excesses sum to zero. A wrapping arc is the complement of an ordinary interval, and empty and full arcs have excess zero. Thus **the supremum of positive excess over arcs equals** $D_N$. Indeed either sign on an interval is represented, and every arc gives one of these signed values. For star use only initial intervals and their terminal complements. In particular $D_N^*\le D_N$. Also $E([u,v))=F(v)-F(u)$ for $F(t)=E([0,t))$, giving $D_N=\sup F-\inf F\le2D_N^*$. Only the first comparison enters the rate proof.

For sorted samples $z_1\le\cdots\le z_N$, $\sup F=\max_i(i/N-z_i)$ and $-\inf F=\max_i(z_i-(i-1)/N)$. Between jumps $F$ decreases with slope $-1$. Use the right limit at the last tied index for the former and the value at the first tied index for the latter. Both maxima are nonnegative by the end indices. This also proves measurability, including equality cases. The sum gives extreme discrepancy and the larger gives star discrepancy.

For extreme discrepancy write $B_x(N,\epsilon)$ for the supremum of integers $B\ge1$ passing $D_N\le\epsilon$ for every $2\le b\le B$. Write $B_x^*(N,\epsilon)$ for the same test requiring $D_M\le\epsilon$ for every $M\ge N$ with **the same tolerance**. Use $S_x,S_x^*$ for the two ranges built from star discrepancy. Suppress $x$ where clear. For either pair $R,R^*$ let $\Delta_N(b)$ denote its discrepancy. Then

~~~math
R(N,\epsilon)=\min\{b\ge2:\Delta_N(b)>\epsilon\}-1,\qquad
R^*(N,\epsilon)=\inf_{M\ge N}R(M,\epsilon).
~~~

Here $\min\varnothing=\infty$ and $\infty-1=\infty$. Indeed the admissible bounds are an initial segment ending just before the first strict failure. Intersection of these segments over later lengths gives the second formula, or equivalently stop before the first base failing at any later length. Failure at two gives 1. All ranges are nondecreasing in tolerance, persistence is nondecreasing in starting length and never exceeds the instantaneous range, and $B\le S$, $B^*\le S^*$ by test inclusion.

Neither instantaneous range is monotone in length. At $x=1/21$, $\epsilon=5/14$, lengths 5 and 7 fail even star at two ($44/105$ and $8/21$). At length 6 the extreme errors at bases 2, 3 and 4 are $5/14,13/42,4/7$ and the star errors are $13/42,11/42,10/21$. Thus both ranges read $1,3,1$, counting equality as a pass. The sorted-sample formulas give these entries directly from residues of $b^n$ modulo 21.

Normality at one base means every width-$k$ word has limiting frequency $b^{-k}$ among overlapping starts. These are exactly the $b$-adic cells of width $b^{-k}$ by the digit convention. Convergence of either error to zero implies the cell limits by the two comparisons. Conversely, at fixed width all unions of cells converge uniformly because the menu is finite. Rounding intervals inwards and outwards costs at most two cells in length, so letting $k$ grow gives $D_N\to0$. Absolute normality means this for each fixed base. Taking the largest of finitely many onsets proves divergence of each persistent range, hence also each instantaneous range, for every rational tolerance in $(0,1)$. Conversely divergence of **any one** of the four ranges for all such tolerances eventually includes each fixed base with arbitrarily small error. This proves all equivalences.

### A fixed finite sample

For rational $x$ of denominator $d$, take $b\equiv1\bmod d$, $b\ge2$. All samples equal $t=\{x\}$, hence arbitrarily short intervals have mass one. For $N=1$ this holds for every base and every $x$. For irrational $x$ and $N\ge2$, the vector $(\{bx\},\ldots,\{b^{N-1}x\})$ is equidistributed as integer $b$ varies. Indeed every nonzero integer frequency yields a polynomial $P(b)=x\sum_{j=1}^{N-1}h_jb^j$ with irrational leading coefficient.

For completeness, write $w_b=\exp(2\pi iP(b))$. Its mean tends to zero by the geometric sum in degree one. In higher degree average the translates $w_{b+r}$ for $1\le r\le H$, changing the mean over $L$ bases by at most $2H/L$. Cauchy–Schwarz bounds the squared modulus of the new mean by the mean squared modulus of the translate average. Expanding gives diagonal $1/H$ and terms with phases $P(b+r)-P(b+s)$ for $r\ne s$, of lower positive degree with irrational leading coefficient. Induction then $H\to\infty$ proves cancellation. This proves the Weyl criterion's hypothesis. To see its use, trigonometric polynomials now average to their integrals. Continuous periodic functions are uniformly approximated by convolving with products of the kernels $H^{-1}|\sum_{r=0}^{H-1}e^{2\pi iru}|^2$, nonnegative of integral one and uniformly $O(1/H)$ away from zero modulo one by the geometric sum. Uniform continuity gives the approximation. Continuous upper and lower ramps in arbitrarily thin strips around box faces squeeze box frequencies to volume.

Choose an ordinary interval of arbitrarily small positive length containing **the fixed zeroth sample** $t$. Its $(N-1)$-fold product has positive volume, so some base puts all remaining samples there. Consequently $\sup_{b\ge2}D_N(x;b)=1$ for every $x,N$. No attainment is needed. For irrational $x$ and $N>1$ the samples are distinct (a repeat would make $x$ rational), so arcs short enough contain at most one point and longer arcs have excess bounded away from one. Thus each individual extreme error is strictly below one.

In fact for all $x,N$,

~~~math
\sup_{b\ge2}D_N^*(x;b)=\max\{t,1-t,1-1/N\}.
~~~

An initial interval containing $t$ has excess at most $1-t$, and one missing it has excess at most $1-1/N$. For terminal intervals the bounds are $t$ and $1-1/N$. Clustering all samples near $t$ gives at least $\max(t,1-t)$ in the supremum. Clustering the last $N-1$ near zero gives at least $1-1/N$, by equidistribution or a multiple of $d$ for rationals. In particular at $N=1$ an interior $t$ obstructs one. For an absolutely normal real both errors have $\sup_b\lim_N=0$ but $\lim_N\sup_b=1$.

## 2. The entropy minimum

All logarithms are natural. For $0<e<1$ (here $e$ denotes tolerance), let $q=p+e$ and

~~~math
f_e(p)=q\log(q/p)+(1-q)\log((1-q)/(1-p)),\qquad
I(e)=\inf_{0<p<1-e} f_e(p).
~~~

With $0\log0=0$ the limits at the left and right endpoints are $+\infty$ and $-\log(1-e)$ respectively. Complementing both Bernoulli laws gives $f_{-e}(1-p)=f_e(p)$ on the corresponding domains, so the signed minimum is even. There is **no** reflection symmetry about $(1-e)/2$ for fixed positive $e$, as already seen from the unequal limits.

~~~math
f'_e(p)=\log\frac{q(1-p)}{p(1-q)}-\frac{e}{p(1-p)},\qquad
f''_e(p)=e^2\left(\frac1{qp^2}+\frac1{(1-q)(1-p)^2}\right)>0 .
~~~

The derivative goes from $-\infty$ to $+\infty$ (at zero the reciprocal dominates the logarithm). The unique zero $p_*$ is interior and gives a strict minimum, below the right endpoint value. At $p=(1-e)/2$ the value is $e\log((1+e)/(1-e))$ but the derivative is $4(\int_0^e du/(1-u^2)-e/(1-e^2))<0$ since the integrand increases strictly. Thus $p_*>(1-e)/2$. The other proposed expression $\log 2-h_e((1-e)/2)$, with $h_e$ binary entropy in nats, compares $(1+e)/2$ to $1/2$, a displacement of only $e/2$.

The Hessian of the divergence in $(q,p)$ has quadratic form

~~~math
\frac{(dq-(q/p)dp)^2}{q}+
\frac{(dq-((1-q)/(1-p))dp)^2}{1-q}.
~~~

It is positive definite when $q\ne p$. Hence along a segment between two distinct minimizing pairs with positive displacements the divergence is strictly convex. The interpolated pair is feasible for the interpolated displacement, proving strict convexity of $I$. The implicit function theorem at the simple zero gives analyticity on $(0,1)$ and differentiation at the minimum gives $I'(e)=\log(q(1-p)/(p(1-q)))>0$ there. The second derivative in $q$ at fixed $p$ is $1/(q(1-q))\ge4$, and both value and first derivative vanish at $q=p$. Thus $I(e)\ge2e^2>0$. The midpoint upper bound gives continuity at zero with $I(0)=0$. For $e\uparrow1$, $f_e(p)\ge -\log 2+e\log(1/(1-e))$ by the entropy bound (maximized at $1/2$) and $p<1-e$. In particular $I(1^-)=+\infty$.

### Exact parametric formula and Taylor series

For $t>0$ put

~~~math
P(t)=\frac1t-\frac1{\exp(t)-1},\qquad
E(t)=tP(t)(1-P(t)),\qquad
I(E(t))=t(P(t)+E(t))-\log(1+P(t)(\exp(t)-1)).
~~~

Indeed at the minimum $t=I'(e)=e/(p(1-p))$, while the odds equation gives $q=p\exp(t)/(1+p(\exp(t)-1))$. Subtract $p$ and solve to obtain $p=P(t)$ and $e=E(t)$. Conversely $P(t)>0$ since $\exp(t)>1+t$, and $P(t)<1$ since $1-\exp(-t)<t$. The odds formula then gives $P(t)<q<1$ and the same stationarity equation. Uniqueness gives a bijection onto $0<e<1$, and substitution gives the displayed value. This formula uses the inverse of $E$ when the tolerance is specified.

At zero $P$ has a removable singularity, $P(-t)=1-P(t)$, and series division gives $P(t)=1/2-t/12+t^3/720-t^5/30240+O(t^7)$. Thus $E(t)=t/4-t^3/144+t^5/4320+O(t^7)$ has a local analytic odd inverse $T$. For an exact convergent series near zero put $a_1=4$ and for $j\ge2$ put $a_j=-4[z^j]E(\sum_{i<j}a_i z^i)$, where brackets extract a coefficient. Equating coefficients of $E(T(z))=z$ proves the recursion. Integrating $T=I'$ gives

~~~math
I(e)=\sum_{j\ge1}\frac{a_j}{j+1}e^{j+1}
=2e^2+\frac49 e^4+\frac{32}{135}e^6+\frac{7072}{42525}e^8+O(e^{10}).
~~~

### Certified evaluation

For rational $e$, search pairs of interior rational endpoints with strictly opposite derivative signs, using increasingly accurate logarithm bounds in parallel. Arbitrarily short such brackets exist. On $[l,r]$ the minimum lies between $f_e(l)+(r-l)f'_e(l)$ and $f_e(l)$ by convexity. These bounds converge as the bracket shrinks. For rational $x>0$, put $u=(x-1)/(x+1)$. Truncating $2\sum_{i\ge0}u^{2i+1}/(2i+1)$ after $m$ terms incurs absolute error at most $2|u|^{2m+1}/((2m+1)(1-u^2))$ by geometric summation. This proves uniform computability on rational inputs without testing equality of logarithms.

## 3. Passing ranges and effective exceptional sets

Let $\mathbb P$ denote Lebesgue measure on $[0,1)$. For integer $b\ge2$ every string of $h$ digits specifies a half-open cylinder of measure $b^{-h}$. Thus the digits are independent uniform, also on any disjoint sets of positions by summing over unused digits. The first $k$ digits at start $n$ encode $A_n=\lfloor b^k y_n\rfloor$, so $A_n/b^k\le y_n<(A_n+1)/b^k$. At $k=1$ these are independent for all starts. At general $k$ the starts in each residue class modulo $k$ use disjoint blocks. The full orbit points need no independence assumption.

For $m$ independent Bernoulli trials of mean $p$, the probability of an average strictly above $p+d$ is at most $\exp(-m I(d))$ for $0<d<1$. It vanishes for $p=0$ or $p+d\ge1$. Otherwise apply Markov to the exponential of the sum with multiplier $t=\log((p+d)(1-p)/(p(1-p-d)))>0$. Independence gives the bound $(1-p+p\exp(t))^m\exp(-mt(p+d))=\exp(-m f_d(p))$. This proof also yields the simpler bound $\exp(-2md^2)$.

### One grid for all bases

Choose $0<d<\epsilon$ and integers $g,b_0\ge2$ with $2/g+2/b_0\le\epsilon-d$. For example take both equal to $\lceil4/(\epsilon-d)\rceil$. Use

~~~math
k_b=\min\{k\ge1:b^k\ge b_0\},\qquad h=b^{k_b}.
~~~

If $D_M>\epsilon$, some arc $[s,s+\ell)$ has count fraction greater than $\ell+\epsilon$, so $\ell<1-\epsilon$. On the real line round the left end down and right end up to multiples of $1/g$, then project modulo one. The resulting arc $[a,c)$ has length at most $\ell+2/g<1$, with at most $g^2$ choices (start modulo one and integer grid length). For each choice select the blocks with indices

~~~math
\lfloor ha\rfloor,\ldots,\lceil hc\rceil-1\pmod h .
~~~

These cover the arc by half-open cells, also when it crosses zero. An endpoint on a cell boundary causes no loss. The selected probability $p$ is at most $c-a+2/h\le\ell+\epsilon-d<1$. Hence a failure forces selected frequency strictly above $p+d$. Equivalently we used the digit approximation with outward rounding, paying only for **grid arcs**. Negative interval errors were already included by complementation. The same cover works for star.

A weighted average above $p+d$ has some nonempty residue class above $p+d$. Each such class has size at least $\lfloor M/k_b\rfloor$. A union bound therefore gives, for **all** $M\ge1$,

~~~math
\mathbb P(D_M(x;b)>\epsilon)
\le g^2 k_b\exp(-I(d)\lfloor M/k_b\rfloor).
\tag{1}
~~~

This allows a vacuous bound when $M<k_b$. In particular $k_b=1$ throughout $b\ge b_0$. For the small bases one can replace $I(d)$ by $2d^2$. No comparison between different bases was used.

### All later lengths and Package B

Fix $0<\lambda<I(\epsilon)$ and choose $d<\epsilon$ with $\lambda<I(d)$ by continuity. Union over all $M\ge L$ and $2\le b\le\lfloor\exp(\lambda M)\rfloor$. The large bases cost at most $g^2\sum_{M\ge L}\exp(-M(I(d)-\lambda))$. At each small base sum (1), with at most $k_b$ lengths per possible floor. For any $0<c\le I(d)-\lambda$ the **total exceptional measure** is bounded by

~~~math
g^2\frac{(1+c)^{-L}}{1-(1+c)^{-1}}
+\sum_{2\le b<b_0}g^2 k_b^2
\frac{(1+2d^2)^{-\lfloor L/k_b\rfloor}}{1-(1+2d^2)^{-1}} .
\tag{2}
~~~

Indeed $\exp(-u)\le(1+u)^{-1}$ for positive $u$. For rational inputs with strict slack, enumerate rational $d,c>0$ and precision together until $d<\epsilon$ and the certified lower bound in §2 exceeds $\lambda+c$. Formula (2) is then rational and tends to zero, so increasing integer $L$ until it fits a rational budget terminates. If desired choose rational $r>1$ with $\lambda<\log r<I(d)-c$ by the same search (reducing $c$ first). The exact integer cutoff $\lfloor r^M\rfloor$ is larger or equal and (2) still holds, since the large-base calculation uses $\log r$ in place of $\lambda$. One may forbid the actual grid block excesses above $p+d$ in any nonempty class directly. Include only choices with cell probability below one, and use only grid lengths below one. The very same union bound covers these tests, which depend on $M+k_b-1$ digits and have rational cylinder endpoints. Formula (2) charges even the small bases outside the cutoff.

Taking $L\to\infty$ proves almost sure eventual passage. For each successful $x$ and $N\ge L$, **every** $M\ge N$ passes through $\lfloor\exp(\lambda M)\rfloor\ge\lfloor\exp(\lambda N)\rfloor$. Thus the same guarantee holds for $B^*$ and hence $B,S^*,S$. Intersect over rational tolerances and rational admissible rates. For any real pair, choose a smaller rational tolerance whose rate still exceeds $\lambda$, then a strictly larger rational rate below that value. Monotonicity transfers passage on this one event. Taking logarithms (the floor costs at most $\log 2$ eventually) and increasing $\lambda$ to $I(\epsilon)$ gives $\liminf N^{-1}\log R(N,\epsilon)\ge I(\epsilon)$ for all four ranges. No assertion at the exact exponential cutoff or about a matching upper bound follows here.

## 4. Scope and replay

[Phase 88](../../phase88/Radices/SharedFibre.md) bounds the gap from maximum discrepancy for specified inputs. [Phase 89](../../phase89/Persistence/README.md) uses arithmetic recurrences to certify later lengths. The [cap-two field](../../phase33/cap-two.md) fixes the base in its asymptotic bound and [Phase 92 profiles](../../phase92/Radices/README.md) change the Champernowne number with the radix. Here a single typical input is tested across a growing range. No priority claim is made.

**Finite certificate.** [verify.py](verify.py) contains all inputs, rational logarithm enclosures, series checks, endpoint and residue tests, and deliberate mutations. From this directory compare each stdout byte for byte with [expected.txt](expected.txt), with exit zero and empty stderr.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

The optional argument is a transcript path to check before emitting output. A changed byte must fail. Finite examples certify only the indicated calculations. Source base `2729126c93dd62330b8a0d5fc197c58bbbe244a7` (tree `a7c2391d5ffd0ce8aa57152630cb7d30c71c1c5b`). Obtain the local package commit with `git log -1 --format=%H -- notes/phase93/Frontier` from the repository root on the submission branch.
