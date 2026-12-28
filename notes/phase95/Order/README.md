# Which bases does a computable search reach first?

**Phase 95 B1–B2 · Paper proof.** Every computable irrational admits a computable permutation of the integer bases in which a discrepancy failure occurs within $O(\log N)$ trials at every sufficiently large sample length $N$. One order works for all four tests and every fixed tolerance. Conversely, given **any** computable permutation, one can construct a computable irrational with positive lower rates in that order.

There is a sharp output-size constraint. Suppose the four natural rates of a computable irrational equal $I(\epsilon)$ at a rational tolerance. Under $b_j\le Cj^d$, integer $d\ge1$, the minimum lower index rate for each test is $I(\epsilon)/d$. A single computable permutation realizes the four **limits**, even simultaneously at every rational tolerance satisfying the hypothesis. Its inverse is linearly bounded.

[Tests](#tests-and-rates) · [Search](#b1-searching-for-a-concentrated-orbit) · [Quantifiers](#which-choice-can-be-made-first) · [Deadlines](#b2-the-cost-of-reaching-a-failure) · [Scheduler interface](#finite-interface-for-formalization) · [Finite checks](#finite-certificate)

## Tests and rates

Represent the circle by $[0,1)$. At an integer base $b\ge2$ the observations are $y_i=\{b^i x\}$ for $0\le i<N$, $N\ge1$, with terminating expansions at radix endpoints. For a half-open interval $A=[u,v)$, $0\le u\le v\le1$, put

~~~math
E_N(A)=N^{-1}\#\{i<N:y_i\in A\}-(v-u).
~~~

Extreme discrepancy $D_N$ is the supremum of $|E_N(A)|$ over all such intervals. Star discrepancy $D_N^\star$ restricts to $u=0$. Fix $0<\epsilon<1$. Equality passes. For a list $\mathcal L=(b_j)_{j\ge1}$ of distinct bases, each entry in the table denotes the **least index** satisfying the indicated condition, with empty minimum $+\infty$.

| Test | Failure at index j |
|---|---|
| Instantaneous star | $D_N^\star(x;b_j)>\epsilon$ |
| Instantaneous extreme | $D_N(x;b_j)>\epsilon$ |
| Persistent star | $D_M^\star(x;b_j)>\epsilon$ for some $M\ge N$ |
| Persistent extreme | $D_M(x;b_j)>\epsilon$ for some $M\ge N$ |

Write $J=J_{\mathcal L,x}(N,\epsilon)$ for the index of the test in use. Persistent extreme gives the smallest index and instantaneous star the largest, by inclusion. The length of the preceding passing prefix is $J-1$, zero at first-trial failure. The base $b_J$ and the largest base through trial $J$ can differ. Let $F$ be the least **numerical** failing base among all integers at least two for the same test. In natural order $b_j=j+1$, so $J=F-1$. We take lower and upper rates of $(\log J)/N$, with natural logarithms. A positive finite natural rate is equivalently the same limit for $(\log F)/N$.

For $0<p,q<1$ define

~~~math
D(q\Vert p)=q\log(q/p)+(1-q)\log((1-q)/(1-p)),
\qquad I(r)=\inf_{0<p<1-r}D(p+r\Vert p).
~~~

The second derivative in $q$ is at least four and the value and slope vanish at $q=p$, so $I(r)\ge2r^2$. It is finite by taking $p=(1-r)/2$. It is continuous on $(0,1)$ by convexity. Indeed each term $a\log(a/b)$ has second differential $(da-(a/b)db)^2/a$, and interpolating two feasible pairs interpolates their displacements.

## B1. Searching for a concentrated orbit

### Existence and certification

For every irrational $x$, integer $L\ge2$ and $0<w<1$, infinitely many bases satisfy

~~~math
0<\{b^i x\}<w\qquad(1\le i<L).
~~~

Here the variable is the integer **base**. For any nonzero integral row $h=(h_1,\ldots,h_{L-1})$, the polynomial $P(b)=x\sum_i h_i b^i$ has irrational leading coefficient. Polynomial Weyl equidistribution therefore gives density $w^{L-1}$ in this open box.

For completeness, write $e(t)=\exp(2\pi\mathrm i t)$. For a linear polynomial with irrational slope the averages of $e(P(b))$ vanish in the limit by the geometric sum. Induct on degree. Replace each summand by the mean of its next $H$ translates, changing an average of length $B$ by at most $2H/B$. Cauchy–Schwarz bounds the squared modulus of the new average by the average squared modulus of the translate means. Expanding, the diagonal contributes $1/H$. Every off-diagonal average tends to zero by induction since $P(b+r)-P(b+s)$ has leading coefficient the old one times the degree times $r-s\ne0$. Let $B$ and then $H$ tend to infinity. Thus every nonconstant character has limiting mean zero. Trigonometric polynomials approximate continuous functions on the torus uniformly (Stone–Weierstrass), and continuous ramps above and below the box indicator have integrals arbitrarily close to its volume. This also proves the assertion for any open product box.

A computable name gives closed rational enclosures for $x$ of width at most $2^{-t}$ on input $t$. For rational $w$, at round $t$ test every unused $2\le b\le t+2$ with the round's enclosure. Require each enclosure multiplied by $b^i$ to lie strictly inside some $(a_i,a_i+w)$ with $a_i$ integral, determined by the floor of its lower endpoint. Take the least certified base in the first successful round. Each actual hit has a positive minimum margin for its finitely many coordinates. Its enclosures eventually certify it. Only finitely many bases have been used at any search, so dovetailing terminates. This is an oracle-free program once the name is supplied.

### All lengths and all targets in a given family

At stages $j=2,3,\ldots$ use $L=2^j$ and $w=1/j$. Append one fresh hit and then the least unused integer at least two. Every output is new. After $k$ least-unused steps every integer from 2 through $k+1$ has appeared, by induction, proving surjectivity. Simulating until position $n$ computes the output there, and searching the outputs computes the inverse.

For every $1\le N\le L$ at least $N-1$ points lie in $[0,1/j)$. The zeroth point $\{x\}$ is unrestricted. Hence

~~~math
D_N^\star(x;b)\ \ge\ E_N([0,1/j))\ \ge\ 1-\frac1N-\frac1j.
~~~

For large $N$ take $j=\lceil\log_2 N\rceil$. The bound tends to one, so eventually it strictly exceeds any fixed tolerance. The distinguished trial is $2j-3$. This proves the claimed bound on **each** $J$ for all sufficiently large $N$ and hence rate zero since $J\ge1$. The permutation never consults $\epsilon$.

For a nonempty finite list of $r$ computable irrationals, make one fresh search for each member before the single least-unused step. Through stage $j$ the count is $(r+1)(j-1)$. For a sequence with one total enclosure algorithm on inputs (member, precision), serve members 1 through $j$ and then take one filler. The count is $\sum_{k=2}^j(k+1)=O(j^2)$. Each fixed member is served at every sufficiently late stage, yielding $O((\log N)^2)$ for that member. Separate bases avoid any joint rational independence assumption. Repeated names cause no difficulty.

For $x=a/q$ with $q\ge1$, a base divisible by $q$ (take 2 for $q=1$) gives zero at every positive time. Letting the right endpoint of the initial interval tend to zero gives $D_N^\star\ge1-1/N$. In **every** permutation its fixed position bounds all four indices eventually. Thus rational members can be appended to the conclusions without a search for strict positive coordinates. This case distinction presupposes the input promise, with no test of rationality on arbitrary names.

### Defeating a prescribed schedule

Let $s(N)$ be any computable nondecreasing divergent schedule. Let $A_j$ be the deterministic cumulative number of outputs through stage $j$ in the chosen construction. Set $L_1=1$. Recursively find integers $L_j>L_{j-1}$, $L_j\ge2^j$, with

~~~math
s(L_j)> (j+1)A_{j+1}.
~~~

Dovetail strict lower certifications if the values are computable reals. Replace the horizon at stage $j$ by $L_j$. For $L_{j-1}<N\le L_j$, $j\ge3$, one has $s(N)>jA_j$ and the same discrepancy bound. Thus eventually $J\le A_j<s(N)/j$ for each fixed member and tolerance. In particular $J=o(s(N))$ and the previous logarithmic or squared logarithmic bound still holds since $N>2^{j-1}$. The inverse threshold is paid **one stage in advance**.

The order may depend on $s$. For a computable absolutely normal irrational and any computable permutation, instantaneous star $J$ tends to infinity at a fixed rational tolerance, by eventual passage of every finite prefix. It is finite and computable for all sufficiently large lengths by the explicit cutoff and comparison below. Starting beyond that cutoff, successively search for strictly increasing $N_k$ with $J(N_k)>k^2$. Set $s(N)=1$ before $N_1$ and $s(N)=k$ on $[N_k,N_{k+1})$. Now $J(N_k)/s(N_k)>k$. Such computable absolutely normal inputs exist, for example by [GF-664](../../phase93/Effective/Selection.md). Thus even the single-target theorem cannot in general interchange the schedule and permutation quantifiers.

## Which choice can be made first?

### No universal computable defeating permutation

Here is a direct obstruction independent of any effective two-sided index law. Fix a computable list of distinct bases. We construct a computable irrational with a positive lower rate in that list at **every** fixed tolerance. A measure-one argument alone would not supply such a point.

For each $r\ge1$ put $\eta=2^{-r}$, $G=8/\eta$, $\ell=r+3$. At base $b$ split the $N$ samples by time modulo $\ell$. Each row starts at a uniform point under Lebesgue measure (multiplication by $b^a$ modulo one preserves length) and proceeds in base $B=b^\ell\ge G$. If $D_N>\eta$, some nonempty row has absolute interval error $>\eta$ by weighted averaging. Replace a deficit by positive excess on the complementary circular arc. Round the arc outwards to the grid of denominator $G$, enlarging its length by at most $2/G$, then cover by whole half-open base-$B$ first-digit cells, costing at most $2/B$. On some one of at most $G^2$ grid arcs the resulting cell union has row frequency greater than its measure $p$ by more than $\eta/2$.

Row digits are independent uniforms by cylinder lengths. For row length $m$ the probability of this excess is at most $\exp(-m\eta^2/2)$. Indeed Markov applied to the exponential of the count gives $(1-p+pe^t)^m e^{-tmq}$ at $q=p+\eta/2$, minimized at $e^t=q(1-p)/(p(1-q))$ when $0<p<q<1$. Use $D(q\Vert p)\ge2(q-p)^2$, with impossible strict events discarded. Each event is a finite union of rational digit cylinders pulled back under the starting multiplier. Close the cylinders, adding only null endpoints. These computable finite closed covers of failure have total length per base at most

~~~math
\ell G^2 \exp(-N\eta^2/(4\ell))\qquad(N\ge2\ell),
~~~

since $m\ge N/(2\ell)$. No independence between rows is needed. Put $K=8\ell/\eta^2$ and test the first $2^{\lfloor N/K\rfloor}$ positions. The cover at length $N$ has measure at most $\ell G^2\,2^{-\lfloor N/K\rfloor}$. From $N=Kt$ onward the sum is bounded by $2K\ell G^2\,2^{-t}$. Choose $t=t_r\ge1$ making this less than $2^{-r-2}$.

The complement $S$ in $[0,1]$ of all these closed covers has positive measure. For every closed rational interval $Q$, the length of $Q\cap S$ is computable uniformly. Truncate the $r$ sum by the geometric budgets and the remaining length sums by their displayed tails, then use finite rational interval arithmetic. To choose a point, enumerate all individual finite closed covers used above and all rational singletons. Starting with $[0,1]$, at step $n$ search inside the preceding interval's interior for a closed rational subinterval of length at most $2^{-n}$ avoiding the first $n$ enumerated sets and having positive intersection measure with $S$. Positivity is semidecidable, so dovetail the candidates. Deleting those finitely many closed sets and endpoints preserves the positive residual measure, and the remaining open region is covered by countably many such intervals. This proves termination. The nested limit is computable, irrational and outside every cover, even if $S$ itself is not closed.

For each $r$ and all $N\ge Kt_r$ the tested prefix passes extreme discrepancy at $\eta$, also persistently because the prefixes grow. Thus all four lower rates are at least $(\log 2)/K$ there. Given any fixed tolerance choose $\eta$ below it. In particular no computable permutation defeats all computable irrationals, and the family theorem cannot use a uniform enumeration containing every computable irrational. There is a uniform **procedure given a name**. If computability of the permutation is dropped, one can fix an abstract enumeration of the countably many computable irrationals and run the family existence argument, obtaining one order for that entire set.

### Almost sure versus pointwise

For context, here is the metric comparison deduced from [GF-674 lower, §§3–6](../../phase94/Fourier/Lower/README.md) and [upper, §§2–5](../../phase94/Fourier/Upper/README.md). These paper lemmas are used only in this comparison. [GF-678, §§2–3](../../phase94/FirstFailure/README.md) treats restricted shells and power lists. For an arbitrary **fixed** injective list, Lebesgue almost surely all four index rates equal $I(\epsilon)$ at every fixed tolerance. The same holds separately for each circle probability with Fourier tail $T(H)=\sup_{|h|\ge H}|\widehat\mu(h)|$ over integer frequencies satisfying, for **every** $A>0$, eventually $T(H)\le e^{-A\sqrt{\log H}}$.

To see the transfer, put $M=\lceil e^{\lambda N}\rceil$. For $0<\lambda<I(\epsilon)$ the natural lower theorem with intermediate exponent handles bases through $M$. For the at most $M$ larger bases in the prefix, the lower grid and block lemmas bound each extreme failure by a fixed grid factor times

~~~math
e^{-\rho(N-s)}+C^N T(M^s),\qquad
s=\lfloor\delta N\rfloor,\quad (1-\delta)\rho>\lambda
~~~

with fixed positive $\delta,\rho$ chosen there. The union is summable since $\log(M^s)$ grows quadratically. Nesting gives persistence.

For $\lambda>I(\epsilon)$ retain the $m\ge M/2$ prefix bases at least $H=\lfloor M/2\rfloor$. The upper test has degree bound $K$, cut $s=\lfloor\delta N\rfloor$ for its own fixed $\delta>0$, weights in $[0,1]$, constant coefficient $a\ge e^{-\lambda' N}$ eventually for some $I(\epsilon)<\lambda'<\lambda$, and weight at most $e^{-2\lambda N}$ on star passage. Its single and far-pair moment errors are at most $(6K)^{2N}T(H^{s-1})\le e^{-4\lambda N}$ eventually. This uses only the lower bound on bases and the frequency cutoff. For Lebesgue the errors vanish.

For clarity, the shell restriction in the near-pair count can be removed. Orient by value $b\ge c\ge H$. Two nonzero coefficient rows with combined frequency of modulus below $H^{s-1}$ have highest powers $b^i,c^k$ with leading magnitudes $u,v$ in $[1,K]$. Lower terms cost at most $K(b^i+c^k)/(c-1)$, and the residual is at most $(b^i+c^k)/(2c)$. Thus eventually signs oppose and

~~~math
|ub^i-vc^k|\le \frac{2K}{c-1}(ub^i+vc^k).
~~~

For fixed $b,i,k,u,v$ write $z=(ub^i/v)^{1/k}$. Taking logs of the ratio gives $|\log(z/c)|\le8K/(k(c-1))$ for large $H$, hence $|z-c|\le32K/k$ by the mean value theorem. There are $O_K(1)$ possible smaller partners per choice. Doubling counts at most $O_K(mN^2)$ ordered near pairs including diagonals. Near products cost at most the single expectation $O(a)$. Thus the variance of the sum divided by its squared mean is $O_K(N^2/(ma)+e^{-4\lambda N}/a^2)$, summable. Chebyshev and Borel–Cantelli give a sum above $ma/2$ eventually, incompatible with passage at every retained base. Instantaneous star failure suffices. Rational squeezing in tolerance and exponent by continuity gives the assertion.

Intersect over the countably many computable permutations. This requires no effective enumeration. For each measure the intersection still has full measure, yet **contains no computable point** by B1 and the rational case. Even for arbitrary irrational targets, choosing the order after seeing the point changes the quantifiers, since the box existence proof alone permits a tailored, possibly noncomputable, order.

### Comparisons with effective tests

These primary works give context only (**External input** for comparison). The proofs here use none of their classification results.

* In A. Church, *On the Concept of a Random Sequence* (1940), the decision to select a place uses past information before seeing the digit at that place. Here a base can qualify through a test of the very orbit to be reported. We choose whole bases and keep the entire orbit prefix.
* For computable randomness, see C. P. Schnorr, *Zufälligkeit und Wahrscheinlichkeit* (1971), and J. Rute, *Computable randomness and betting for computable probability spaces*. The ordinary binary test excludes unbounded success of computable nonnegative fair martingales on successive prefixes. A program for a computable irrational computes its binary digits by enclosure refinement, so doubling on its predicted bits and going broke on a mistake already wins. B1 supplies a different statistic and a quantitative trial bound.
* For permutation betting see L. Bienvenu, R. Hölzl, T. Kräling and W. Merkle, *Separations of non-monotonic randomness notions*. A computable permutation there can change the order in which **positions of one bit string** are read. Here trial $j$ changes the multiplication map to $t\mapsto\{b_jt\}$, repeatedly starting from the same point. Even the zeroth coordinate is shared. No equivalence of randomness notions is asserted.
* [Becher and Slaman](https://arxiv.org/abs/1311.0333), especially Theorem 4, study normality across bases and delayed discrepancy convergence in a fixed base. [Lutz and Mayordomo](https://arxiv.org/abs/1611.05911) give efficient construction of an absolutely normal number. B1 is compatible with absolute normality because its failing base may keep changing.
* Base change asks which limiting digit properties transfer between representations. For instance full normality in $b$ is equivalent to full normality in $b^k$ for positive integers $k$ (D. D. Wall, *Normal Numbers*, 1949, and J. E. Maxfield, *Normal k-tuples*, 1953, discussed in [Phase 93 Geometry](../../phase93/Geometry/README.md)). At $1/3$ the alternating binary digits are simply normal while the constant base-four digit 1 is not. B1 changes the order of tests with the point fixed and gives no digit conversion algorithm.

In particular **no conclusion about ordinary base-2 normality of any classical constant follows**, and no natural rate for such a constant is assumed as a known fact.

## B2. The cost of reaching a failure

Fix an integer $d\ge1$. In this section the point $x$ is a computable irrational. At the tolerance under consideration assume the four natural rates exist and equal $I=I(\epsilon)$. This is a hypothesis on that point, with examples supplied by [GF-664](../../phase93/Effective/Selection.md). No onset or modulus of convergence is input to the algorithm.

### Necessary cost

For each test on any permutation, including a noncomputable one, the first failing base in numerical order and the position $\pi(b)$ of base $b$ satisfy, whenever $F$ is finite,

~~~math
F\le b_J,\qquad J\le\pi(F).
~~~

Thus $b_j\le Cj^d$ gives $\liminf N^{-1}\log J\ge I/d$. A bound $\pi(b)\le C'b^a$ gives $\limsup N^{-1}\log J\le aI$. These arguments apply separately to persistent failure since $F$ and $J$ then minimize over the same set of bases. There is no need to decide persistent passage by computer.

### Computing the first instantaneous star failure

Let $f_N$ be $F$ for instantaneous star. For a rational tolerance we compute $f_N$, allowing infinity. A finite-length exception matters here. At $N=1$ the statistic is $\max(z,1-z)$ for $z=\{x\}$ in **every** base. A search for a strict failure can run forever.

Sort the $N$ points as $z_1<\dots<z_N$. They are irrational, with no tie because $(b^i-b^k)x$ cannot be integral for $i\ne k$. Floors and sorting terminate by enclosure refinement. Between jumps the initial-interval excess decreases with slope $-1$. At a sample the value excludes that point and the right limit includes it. Thus

~~~math
D_N^\star=\max_{1\le k\le N}\max\left(\frac{k}{N}-z_k,\ z_k-\frac{k-1}{N}\right).
~~~

Every candidate is irrational and can be compared with the rational tolerance by refinement. No comparison between different candidates is required. This is the star formula of [GF-678 §8](../../phase94/FirstFailure/README.md).

In fact the supremum over all bases at this length is

~~~math
U_N=\max(1-1/N,z,1-z).
~~~

In the first family $k<N$ gives at most $1-1/N$ and $k=N$ gives at most $1-z$. In the second, $k>1$ gives at most $1-1/N$ and $k=1$ gives at most $z$. To approach $1-1/N$ put all positive times near zero by the box lemma. To realize $1-z$ put them all below $z$, and to realize $z$ put them all above $z$. The one-point case is immediate. Therefore return infinity exactly when $U_N\le\epsilon$, decidable even at equality of the rational term. Otherwise test bases consecutively from two. Existence and termination follow from the supremum and the finite comparisons. In particular $N>1/(1-\epsilon)$ always suffices for finiteness.

Use the total target $t_N=f_N$ when finite and $t_N=2$ otherwise. A dummy only schedules a base, with **no failure claim** at that length. There are finitely many dummies. The distinction also makes the construction total when tolerances approach one across different tasks.

### One tolerance and all lengths

Let $R_d(t)$ be the least positive integer $r$ with $r^d\ge t$. Compute by integer search. Start at $m_0=0$ and put

~~~math
m_N=\max\bigl(m_{N-1}+2,\ 2R_d(t_N)\bigr).
~~~

At position $m_N$ output $t_N$ if still unused. At every other step, including a collision at $m_N$, output the least unused base. Computing the next request before filling the gap is permissible because the search is total. The gap of at least two forces at least $\lceil j/2\rceil$ filler steps through position $j$. A filler at $j$ is at most $j+1$, since only $j-1$ bases have been used. At a fresh request $t_N\le(m_N/2)^d$. Thus $b_j\le2j^d$, and every base $b$ appears by $2(b-1)$ by the filler induction. No duplication is possible. In particular the minimum holds for every specified $C\ge2$, and $C<2$ cannot allow even the first trial.

At every length with finite $f_N$, that base occurs **by** $m_N$, including when an earlier request or filler took it. All four first indices are then at most $m_N$. Unrolling gives

~~~math
m_N=\max\left(2N,\ \max_{1\le i\le N}\{2R_d(t_i)+2(N-i)\}\right)
\le 2N+2\max_{i\le N}R_d(t_i).
~~~

No monotonicity of $f_N$ is assumed. For each $\delta>0$, $t_i\le A_\delta e^{(I+\delta)i}$ for all $i$ by absorbing the finite prefix. Since $R_d(t)\le1+t^{1/d}$, the upper rate is at most $(I+\delta)/d$. Let $\delta$ decrease to zero and apply the necessary cost. This proves a **minimum of the lower rates** and realizes it as a limit for every test. The proof covers $d=1$ without change. Natural order itself attains the minimum in that case.

### One permutation for every rational tolerance

Enumerate the reduced rationals $\epsilon_k\in(0,1)$ by denominator and then numerator, $k\ge1$. Write $t_{k,N}$ for the corresponding total target. Reserve all odd positions for fillers. The positive even slots split uniquely into progressions

~~~math
P_k=\{2^k(2h-1):h\ge1\},\qquad \Delta_k=2^{k+1}.
~~~

With $m_{k,0}=0$ let $m_{k,N}$ be the first element of $P_k$ strictly after $m_{k,N-1}$ and at least $2R_d(t_{k,N})$. Each such slot exists. At trial $j$ even, its exact power of two identifies the only possible task stream. Compute that stream up to the first deadline at least $j$, which terminates by strict increase. Honor a fresh request at equality and fill otherwise. Thus no sorting or comparison of infinitely many future requests is needed. A large target in one stream cannot block the positions assigned to any other. The cap, inverse bound and collision argument are unchanged.

Rounding to the next available slot costs at most $\Delta_k$ beyond the maximum of the previous deadline and the new threshold. Consequently

~~~math
m_{k,N}\le N\Delta_k+2\max_{i\le N}R_d(t_{k,i}).
~~~

For each fixed $k$ the additive term has zero exponential rate. Hence **one** computable order, depending on $x,d$, realizes the four limits $I(\epsilon_k)/d$ at every rational tolerance with the natural-rate hypothesis. Other streams need no rate assumption. If the hypothesis holds at every rational tolerance, sandwiching $J$ at each real tolerance by the indices at neighboring rationals and using continuity gives all real tolerances on the same order. There is no uniform onset as $k$ varies.

### Distortions and more general caps

* A polynomial inverse alone gives the upper comparison above, with no positive lower guarantee even under the natural law. B1 for one point has $\pi(b)\le2(b-1)$ and rate zero. The B2 minimizers meet this same inverse bound. If both directions have subpower distortion, in the sense $b_j\le j^{1+o(1)}$ and $\pi(b)\le b^{1+o(1)}$, both comparisons squeeze the rate to $I$. A forward bound alone of this form gives the lower bound $I$, attained by natural order.
* For a nondecreasing integer cap $g(j)$ the necessary and sufficient feasibility condition is $g(j)\ge j+1$ at every $j$, by counting the first $j$ distinct bases and testing natural order. Suppose this holds and $g$ is computable. Write $r(t)=\min\{j:g(j)\ge t\}$. Replace $2R_d(t)$ by $r(t)$ throughout either scheduler. The exact cap holds even for fillers. For each stream with the natural-rate hypothesis this gives the sharp pair

~~~math
\liminf_N\frac{\log J}{N}=\frac{I}{u},\qquad
\limsup_N\frac{\log J}{N}=\frac{I}{l},
~~~

~~~math
u=\limsup_j\frac{\log g(j)}{\log j},\quad
l=\liminf_j\frac{\log g(j)}{\log j},
~~~

where $I/\infty=0$. Both right sides are lower bounds for the corresponding quantities in **every** admissible order.

Indeed $F\le g(J)$ and $J\to\infty$ give the lower bound for the liminf when $u<\infty$, with zero automatic otherwise. Fix $0<\delta<I$. At $N=\lceil\log g(j)/(I-\delta)\rceil$ the natural limit gives $F>g(j)$ eventually, so $J>j$. Take a subsequence realizing $l$ and then $\delta\downarrow0$ for the limsup lower bound.

For the scheduler, the deadline is at most $N\Delta_k+r(\max_{i\le N}t_{k,i})$ (use 2 for the single-stream spacing). For every $0<a<l$ eventually $g(j)\ge j^a$, giving limsup at most $(I+\delta)/a$ by the running maximum bound. Send $a$ up to $l$ and $\delta$ to zero. For the liminf use $N=\lfloor\log g(j)/(I+\delta)\rfloor$. Eventually every $i\le N$ has $t_{k,i}\le g(j)$, since $t_{k,i}\le e^{(I+\delta)i}$ for all sufficiently large $i$ and the finite prefix is bounded. Thus $J\le j+N\Delta_k$. Along a subsequence realizing $u$, the logarithmic rate is at most $(I+\delta)/u$ since $\log N/N\to0$. This proves both equalities, including arbitrarily irregular jumps of a nondecreasing cap.

In particular any cap eventually exceeding every fixed power gives zero limits. Even if such a computable cap oscillates, provided $g(j)\ge j+1$ everywhere, use the first allowed progression slot after the preceding deadline with $g(j)\ge t$. For every fixed $a>0$ all slots $j\ge j_a$ satisfy $g(j)\ge j^a$. The deadlines are therefore bounded by $N\Delta_k+j_a+\max_{i\le N}\lceil t_{k,i}^{1/a}\rceil$, giving rate zero. No effective value of $j_a$ is required. We make no general inverse-threshold claim for oscillating caps.

### What is being charged?

The input trial $j$ and the output base are in ordinary binary. The programs use the name of $x$ built into their descriptions, without extra advice. The count $J$ charges only the emitted trials through first failure. The work of finding those trials, including all rejected bases, is outside that count. Under the polynomial cap the output uses at most $1+\log_2 C+d\log_2 j$ bits. Conversely at a failure $b_J\ge F$ requires at least $(I-o(1))N/\log 2$ bits under the natural hypothesis. Multiplying an enclosure by $b^{N-1}$ amplifies its width by that factor. A requested width $2^{-p}$ there can be obtained with $p+\lceil(N-1)\log_2 b\rceil$ bits of input precision, but boundary certification can require further refinement. Neither a polynomial running time nor an efficient inverse algorithm follows. In particular the polynomial cap does not bound the cost of determining the next deadline.

## Finite interface for formalization

Here is a common scheduler specification for Package H. It needs no analysis, convergence or search oracle. Use one-based slots and actual bases, or translate both by subtracting 1 from slots and 2 from bases.

1. Input a stream of optional requests $q(j)$, each present value at least two. Maintain a finite set $S_0=\varnothing$. At $j\ge1$ choose $q(j)$ if present and outside $S_{j-1}$, otherwise the least missing base in $[2,j+1]$. Insert the output into $S_{j-1}$ to obtain $S_j$. The bounded search succeeds by cardinality.
2. Inductively $|S_j|=j$, all outputs are distinct, $S_i\subseteq S_j$ for $i\le j$, and any present $q(j)$ belongs to $S_j$. After $h$ actual least-missing steps, $[2,h+1]$ is covered. In particular, if odd slots are blank then $\pi(b)\le2(b-1)$. A cap at least $j+1$ that bounds each present request bounds every output.
3. For the single stream, $m_0=0$ and $m_i=\max(m_{i-1}+2,2r_i)$, $r_i^d\ge t_i\ge2$, imply even deadlines, $m_i\ge2i$, and $m_i\le 2i+2\max_{h\le i}r_h$. Request $t_i$ only at $m_i$. Thus deciding slot $j$ needs at most $\lfloor j/2\rfloor$ requests. Membership $t_i\in S_{m_i}$ transfers any predicate true of $t_i$ to an output position at most $m_i$. No injectivity of targets is a premise.
4. Independently, for $j\ge2$, $1\le N\le L$, if all observations at times $1,\ldots,L-1$ belong to $[0,1/j)$, then their initial-interval count through time $N-1$, including time zero, is at least $N-1$. For rational tolerance $a/c$ with $c>0$, the sufficient strict integer test is $c(j(N-1)-N)>aNj$. This implication assumes the concentration certificate, leaving its construction to B1.

These are paper interfaces. They make no assertion about which statements have been kernel-verified. Cross-model review is not independent human peer review.

## Finite certificate

[verify.py](verify.py) and [expected.txt](expected.txt) check the following finite instances only.

* Enumerate the 625 length-four target streams over $\{2,3,7,10,17\}$ at each $d=1,2,3,4$. Check integer roots, exact deadlines against the unrolled formula, cap, freshness, collisions, prefix coverage, inverse and target positions. Repeated requests are legal. Re-emitting the same base is an error.
* For $x=\sqrt2$ compute the first instantaneous star failure through length eight at the first four rational tolerances. A dash records a proof of absence via $U_N$, including equality $U_3=2/3$. Each finite search must finish by base 5000. For $S=2^{128}$, the integer square root of $2(Sb^i)^2$ reduced modulo $S$ gives the lower grid numerator of $\{b^i\sqrt2\}$. The upper numerator is one greater. Sorted enclosures must separate, and after multiplying the discrepancy margin by $cNS$ for tolerance $a/c$, its absolute value at the lower grid must exceed the possible error $cN$. Test all 32 requests together at each $d=1,2,3$. Slots without a request in this finite experiment are filled, including slots belonging to streams outside the experiment.
* On grids of denominator $4j$, take every possible zeroth point and all tails with numerators in $\{1,2,3\}$ for $2\le j\le8$, $1\le N\le5$. Compare ranks with direct counts on both sides of jumps and check the concentration bound. At $x=19/24$, base 9, the first four numerators over 24 are $19,3,3,3$. The actual star discrepancy is $60/96$, below the spurious $3/4$ obtained by assuming four hits in $[0,1/4)$. Further negative controls include a missing filler, a duplicate output, a missed request, colliding streams and failure at equality.

Copy the verifier alone to a fresh scratch directory and run both modes. Compare raw stdout to the transcript, then copy the transcript beside the verifier for the explicit checks.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
~~~

Each positive run must exit zero with empty stderr and the same 473 LF bytes, SHA-256 `94a861a004b4bae7438758301748cce670f234e6d30125d102edef2af42eba81`. Changing one transcript byte must yield nonzero exit and empty stdout in check mode. These tests certify no infinite permutation, asymptotic rate or digit law for $\sqrt2$.
