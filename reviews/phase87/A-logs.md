# Phase 87 A2 · Binary visits for logarithms of positive rationals

**Verdict — proved as written. Paper proof.** For each fixed
$x=\ln(a/b)$ with distinct positive integers $a,b$, each fixed
$0<\rho<1$ and all sufficiently large integers $N$, simultaneously
for integers $r\ge0$ with $2^r\le N^\rho$, put $L=\log N$,
$l=\log L$ and $P=\lceil N^{(1+\rho)/2}\rceil$. With the
[binary heights](../../notes/phase87/Visits/README.md) I obtain

~~~math
 \#\{P\le n<N:\ \|2^n x\|\ge c_r\}
 \gg_{x,\rho}\frac{L^{5/4}}{(r+1)l^{3/4}} .
~~~

The two moving lower thresholds, the simultaneous literal heads for
$\ln 2$, and the separate bit and transition counts pass. No decisive
counterexample to the stated quantifiers emerged. The last section gives
stronger deductions for separate review.

I checked HEAD `ceab862599982a9eccddbad03e973cf2b1293771` (tree
`6bdaa01505dcb60d0d9ac430b2adafa59145f53d`) against AGENTS and
[dispatch A2](../../docs/phase87-dispatch.md). [RationalLogs](../../notes/phase87/Visits/RationalLogs.md)
has blob `6bd6fdaad70825f97c8923c6c75188ca72e39935`.
With `git ls-tree HEAD notes/phase87/Visits/` and path-limited
`git diff` I confirmed [Frequency](../../notes/phase87/Visits/Frequency.md)
is unchanged since `44b4727d` and the waiting note since `3ee49e17`.
I compared the [interpolation](A2-interpolation.md),
[determinant](A2-determinant.md), [full](A2-full.md) and
[waiting](A1-check.md) reviews. Independent agent audit with the proofs
visible, 22 December 2026. Cross-model review is not independent human
peer review. No computation, Lean verification, priority assessment
or provisional theorem enters this verdict.

| Obligation | Status | Dependency |
| --- | --- | --- |
| Full rank with the new centres | Passed | Frequency §3, classical geometry |
| Integral lower and analytic upper bounds | Passed | Frequency §4 with the two explicit changes below |
| All depths and both margins | Passed | Frequency §§2, 5 and the height product |
| Literal heads and digits | Passed | Waiting note's tails and elementary binary coding |
| Effective last exception, density, normality, ternary recurrence | Out of scope | No such implication |

## Rank and parameter checks

I use $\vartheta$ for the weight ratio in Frequency, reserving $\theta$
for the limiting height. Multiplicative coordinates $(a/b)^j$ are
distinct even in decreasing order. Their sizes never enter the following
argument. The additive coordinates may coincide.

* At a general smooth point of a persistent component, the coordinate
  slice and the frame times both parametrize normal directions. The
  low-cost Taylor coefficients vanish along the component, so varying
  the initial point with the times on the slice preserves vanishing.
  Flooring in the open simplex gives length at least
  $\delta^k/(k!\prod_B v_i)$. The isolated zero persists for $k$
  generic combinations by successive dimension cuts. Passing to those
  combinations enlarges the quotient. The pure-power substitution is
  free of rank $\prod_A(aw_i)$ with $a$ here a common weight denominator.
  [Isolated Bézout with multiplicities, slide 5](https://homepages.math.uic.edu/~jan/Talks/uwo.pdf#page=5)
  gives the upper length $T^k/\prod_A w_i$ for this square local complete
  intersection. The slide sketches the theorem. The interpolation review
  also gives a local algebra proof. Take integer $T$ as in the application,
  or bound the substituted degree by $\lfloor aT\rfloor$.
* Variable $Y$ makes the positive directions span the normal quotient.
  Exchanging one for a nonzero image of $D_0$ gives ratio
  $\vartheta^{k-1}w_i/v_0$. In the tangent case the flow gives a vanishing
  exponential polynomial in the time. Successive leading exponentials
  separate its polynomial coefficients, so translation with $Y$ fixed
  stays locally on the unique component. The positive images sum to zero.
  A positive basis alone cannot do this, so a further positive vector
  exchanges with a basis member. Orienting the exchange gives ratio
  $\vartheta^k w_{\rm larger}/w_{\rm smaller}$. Both ratios violate (5)
  by (3). This reasoning concerns the reduced tangent space.
* For a violating curve with variable $Y$, the auxiliary polynomial
  exists by the strict volume margin. Differentiating through cost
  $\sigma T$ leaves branch orders totalling at least
  $(1+2\sigma)T\sum h_P>Td_W$ unless the derivative vanishes on the curve.
  Backward nesting forces equal adjacent components of dimensions between
  1 and $m$, hence the persistence just excluded. Constant $Y$ allows
  only one centre, where a nonconstant coordinate gives the factor
  $1/\vartheta>1+\sigma$ by counting its zeros and poles.
* The pure powers attain the maximal poles on the normalized curve.
  The truncated logarithm changes the ideal generators only modulo
  $t^{R/v_0}$, giving branch orders $Rh_P$. Thus (6) tests strict
  transforms, while the [blow-up twist](https://stacks.math.columbia.edu/tag/01OF)
  is $-E$ and positive on contracted curves. For $b'$ large, twisting
  the ideal to global generation and using the product embedding makes
  $b'A-E$ ample. In the expression for $A-E$ in terms of
  $A-(1+\sigma)E$ and $b'A-E$, the coefficients are $b'-1$ and
  $\sigma$ divided by $b'(1+\sigma)-1$. Both are positive, so
  [Lazarsfeld, Corollary 1.4.10](https://www.math.stonybrook.edu/~roblaz/Reprints/Laz.PAG.Chapt1.pdf#page=49)
  applies on the projective scheme. The Rees algebra over each Noetherian
  affine is generated in degree one and finite as its own module.
  [Stacks 30.14.3](https://stacks.math.columbia.edu/tag/01YR) therefore
  recovers ordinary ideal powers eventually. The degree-one Leray
  injection and [Serre vanishing](https://stacks.math.columbia.edu/tag/01XO)
  give surjectivity modulo these powers and lifting from the ambient
  embedding. Since $I^n$ lies inside the order-$\ge nR$ ideal, the
  requested jets are covered. I checked these classical source statements
  at the linked locations. No uniform onset in $H=nR$ is required.

Write $t=t_0$, $X=A(1-\eta)$. The volume ratio is at most
$e^{3/20}/2$, and $\sigma=o(t)$ suffices for the fibre. Directly,

~~~math
 \nu(X-\vartheta)-(1-X)
 =92t^2-694t^3+496t^4-400t^5 .
~~~

Each of $CB,B/(C\vartheta),CA,A/B$ is at most $1-t^2/2$ eventually.
Their $m$th powers are at most $t^{50}$ and $K\ge C^m/2$. Hence (8)
holds. The factorial in (3) costs $O(m\log m)$ in the logarithm.
Rounding leaves successive ratios at least $R_d\log(2)/2>L_*$ and
$(1+\log D+\log K)/w_*=O(t^{10})$. The local change and its inverse
preserve the filtration since $v_0T_i\ge Fw_i>w_i/\vartheta$.
The simplex limits in (10) are $2(m+1)KA^m=o(\eta)$ and
$\eta^2(B/A)^m/(2(m+1))\to\infty$. All this precedes any dependence
of the large-degree threshold on the proposed tuple.

## Arithmetic and analytic checks

One wording fix in RationalLogs would help. The $q_i$ are **multiples**
of powers of two. Already $r=0$ gives $D=6$. The formulas use the
correct multiples and integer shifts. Real shifts would allow exact
zeros at $v=\log_2(k/(D|x|))$ for arbitrarily large positive integers $k$.

After column and row scaling, a label $(j,a',l')$ has column factor
$a^{jh}b^{j(h_*-h)}$ times the integral binomials and powers of $jp_i$.
In particular $h=0,h_*$ both work, including $a=1$ or $b=1$.
The scalar retains $\prod q_i^{a'_i-\beta_i}$ with nonnegative
exponents. The lcm powers suffice since $a'_i-\beta_i\le H/w_i$.
New prime powers above $\lceil n/2\rceil$ contribute carries to the
central binomial coefficient, giving the lcm recursion and cost
$4Fm/v_0$. Repeated labels kill the determinant term. By (10) at
least $(1-\eta)M$ contributing labels have
$e(a')\log2\ge AH-H/w_*$. Subtract the row powers before summing
terms, then recover them on undoing the scaling. This leaves (11)
with additional loss

~~~math
 \frac{h_*\log b}{MH}\sum_{\rm rows} j\le\frac{K\log b}{w_0}.
~~~

No coprimality is needed, including for even $b,D$. The most dangerous
sign error here would be to count the new row factor as a gain.

For the original unscaled matrix, $z_j=jx+\log(1+t')$ gives
$e^{z_j}=(a/b)^j(1+t')$. The signed corrections are
$j(p_i/q_i-x)$ and $G_i-\log(1+t')$. Their bounds are
$K e^{\nu-\nu w_i}/D$ and $\log2$ on the half circle. Tail selections
spend $w\cdot\gamma\le H/F$. With $C_x=4(1+|x|)$ the normalized
argument has modulus below $1/2$, also for $x<0$. The column binomial
costs at most $2^{|\alpha|}$, so the total positive terms in (12) become

~~~math
 \frac{\nu}{F}+\frac{2\log2}{v_0}+\frac{C_xK}{w_0}
 +\frac{\log(8C_x K^2)+\nu}{w_*}+o_H(1).
~~~

The coefficient vector here forgets $j$. Distinct pairs $(a',l')$
force either the exponent $-\nu(X-\vartheta)$ or, using half the
geometric decay, a saving at least
$(\log2)(\eta^2 M/(HN_A)-1/H)/4>2$. The unused decay sums absolutely.
Polynomial choices per row and $M!$ cost $O_{\rm data}(M\log H)$ in log.
First fix $d,D$ and the tuple, then pass to the unbounded rank heights.
The remaining losses together are
$O_{a,b}(t^3+t^{10}+t^{45}\log(1/t))=o(t^2)$ uniformly in (7).
This excludes both branches. For $a=b$ the centres coincide and the
conclusion fails since every shift is zero.

## From approximations to visits and bits

The first retained sample is the return left. Its new coordinate
is right, and a midpoint can only be terminal. Inverse contractions
and halving give (2) with denominator dividing $D2^v$ since
$\prod_{i=0}^r(2^{2^i}+1)=2^{2^{r+1}}-1$. The nearest-integer sign
works on either side of zero. Clip the last advance to the miss interval
after forming the approximation. For spacing $u$ and advance $B$, the
long case $B\ge v/d+u+\log_2D$ gives every exceptional integer through
$h=\lfloor(v+B-u-\log_2D)/(1+1/d)\rfloor\ge v$ by clearing (2).
Even at equality $v+B<(1+1/d)(h+1)+v/d\le4h$. Enlarging each greedy
interval on the right by four covers all such pieces together, even
across several intervals. Their logarithmic measure is at most
$m\log(4R_d)=O(d^4\log^3d)$. Short pieces each cost at most $2/d$.

With $d=\lfloor\lambda L^{1/4}/l^{3/4}\rfloor$ we have
$m\log m=O(\sqrt{Ll})$ and $\log D=O(2^r)$, so both cutoffs are
at most $N^{\rho+o(1)}<P$ uniformly. The hit units cost at most $H_r/P$,
and at most $H_r+1$ miss intervals including both ends cost at most
$4(r+1)(H_r+1)/d$ outside the cover. Choosing $\lambda$ small compared
with the available fraction $(1-\rho)/2$ leaves $H_r+1\gg_\rho dL/(r+1)$.
Even at maximal depth this tends to infinity, so subtracting one is safe.

At each fixed depth the same argument also recovers the gap conclusion
of Frequency §5. The logarithm of the initial cutoff costs $O_r(m\log m)$.
After that cutoff each gap between successive hits spends at most
$(4r+5)/d$ outside the cover, including its hit unit. Thus gaps exceeding
$e$ times their positive starting index, $0<e\le1$, number at most
$O_{x,r}(e^{-5}\log^3(2/e))$ over the entire orbit. Indeed take
$d=\lceil 4(4r+5)/e\rceil$ for small $e$, so each such gap spends at
least $e/4$ from the combined initial and cover budget by
$\log(1+e)\ge e/2$. Clip a straddling gap at the cutoff and start a
fresh decomposition there. Monotonicity handles larger $e$. Relative
gaps therefore tend to zero at each fixed depth.

The product tail starting at $q=2^{-2^r}$ lies between
$(1-q)(1-q^2/(1-q^2))$ and $1-q$. Thus $0<\theta-c_r<q^2$.
The least dyadic $2^r\ge1+\log_2(1/\epsilon)$ loses less than
$\epsilon/4$. The two depths are $O_A(l)$ and $O_\delta(L)$,
respectively, taking any fixed $\delta<\rho<1$ in the latter case.
They give the asserted orders $L^{5/4}/l^{7/4}$ and $L^{1/4}/l^{3/4}$.
Reflection gives $3y-1$ for the tripled distance at $1/3\le y\le1/2$,
including $61/257$ at $106/257$. For $\ln 2$, $N=3^j$, the literal
tail bound after either multiplier is below $3(2/3)^N/N=o(\epsilon)$
in both ranges, so Lipschitz continuity preserves both tests on both heads.

Hits lie inside $(1/4,3/4)$ in fractional part. Thus bits $n+1,n+2$
differ. Drop a possible $n=N-1$ and count **all** changes. Their two
directions differ in count by at most one by telescoping, regardless
of the subset selected by hits. Their first bits count distinct
occurrences of each digit. This proves the separate claims for either
sign of $x$ with no assertion about the direction at selected hits.

## Further deductions for separate review

**A common set of windows for rational affine transforms.** Fix $x$ as
above. Allow real $S\ge 2^r$, put $T=\log(N/S)$ and assume $T$ large.
On $[\lceil\sqrt{NS}\rceil,N)$ one can find at least

~~~math
 c_x\frac{T^{5/4}}{(r+1)(\log T)^{3/4}}-1
~~~

disjoint integer windows, each containing a level-$c_r$ hit for **every**
$z=(p x+q)/w$ with $p,q,w$ integers, $1\le |p|,w\le2^S$.
Starts may differ. In fact $x$ and $2x$ cannot hit together when
$c_r>1/3$, since $y\ge c_r$ gives $1-2y<c_r$.

For the window bound, the exception cover works for the **union** over integer
multipliers $1\le D'\le D_{\max}$ above $U_d(1+\log D_{\max})$.
Given separated witnesses choose one $D_i$ at each shift and set
$q_i=D_i2^{v_i}$. In the lower bound the scalar retains the same
power of two and an integral $\prod D_i^{a'_i-\beta_i}$. Undoing row
scaling gives nonnegative contributions from $D_i$, and each column
pays at most $H\log D_{\max}/w_*$ beyond $H$. The analytic bound
already drops each $1/D_i$. Rank uses arbitrary additive centres.
Thus the same contradiction and greedy cover apply once for this union.

Use $D_{\max}=2^{\lceil S\rceil}D$ and
$d=\lfloor\lambda T^{1/4}/(\log T)^{3/4}\rfloor$.
Clearing a run for $z$ at integer $k\ge v$ gives

~~~math
 \|\,|p|D2^k x\|\le wD\,2^{k-v-B+u}
~~~

because $qD2^k$ is integral. Use $\log_2(wD)$ in both the run test
and the formula for $h$. Both cutoffs hold uniformly since
$\log D_{\max}=O(S)$, $\log U_d=o(T)$ and $\sqrt{NS}=S e^{T/2}$.
All long pieces for all choices lie in one enlarged cover of log
measure $\le T/32$ for small fixed $\lambda$. No sum over transforms
is needed.

Put $P'=\lceil\sqrt{NS}\rceil$ and $W=16(r+1)/d$. Use successive
endpoints $\lceil P'e^{jW}\rceil$ for
$0\le j\le\lfloor\log(N/P')/W\rfloor$. Each half-open window has log length
$W+O(1/P')\ge3W/4$. If even one transform misses throughout, its
short pieces cost at most $W/4$, so at least $W/2$ lies in the common
cover. At most $T/(16W)$ windows fail. Since $\log(N/P')=T/2+o(1)$,
this leaves at least $T/(4W)-1$ good windows, as claimed.

**Margins closer to the endpoint.** For any fixed $4/5<\alpha<1$ take
$S=4N\exp(-L^\alpha)$ and the least dyadic $2^r\ge1+N\exp(-L^\alpha)$.
Then $2^r\le S$ eventually, $T=L^\alpha-\log4$ and $r+1=O(L)$.
Already for the original $x$ this yields

~~~math
 \gg_{x,\alpha} L^{5\alpha/4-1}/l^{3/4}
 \quad\text{hits at}\quad
 \theta-2^{-N\exp(-L^\alpha)} .
~~~

The count diverges and the exponent of $N$ in the tolerance tends to
one from below. The literal comparison still works because
$N\exp(-L^\alpha)=o(N)$. At exponent exactly one this choice gives
no available logarithmic window. Neither this deduction nor the pinned
claim proves a crossing at $\theta$ or controls the last exception.
