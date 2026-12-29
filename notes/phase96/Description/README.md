# How many bits name a failing base?

**Phase 96 A · Paper proof.** Almost surely, the shortest program naming *any* base that fails a discrepancy scan at horizon $N$ costs $a(\varepsilon)N+o(N)$ bits given $N$. The same rate holds if the machine has time to copy the first instantaneous star winner. For a computable point one fixed program suffices eventually without a time bound. Even some noncomputable points with binary prefix complexity of rate one have this last property.

Under Lebesgue measure the plain cost has a tight window of constant width in probability. At fixed tolerance the extreme scan saves $\log_2 N$ bits in its center relative to star. Restricting to self-delimiting programs can add the cost of specifying the center itself.

[Model and inputs](#1-model-and-inputs) · [Metric law](#2-a1-one-event-for-the-four-scans) · [Individual points](#3-a1-what-a-fixed-program-can-do) · [Windows](#4-a2-the-six-lebesgue-windows) · [Coding](#5-a2-changing-the-code) · [Certificates](#6-a3-certifying-a-failure) · [Tradeoffs](#7-a3-tradeoffs-and-changes-of-model) · [Finite interface](#8-finite-interface-for-h)

## 1. Model and inputs

Represent the circle by $[0,1)$. At integer base $b\ge2$ take $y_i=\{b^ix\}$ for $0\le i<M$, with terminating expansions at endpoints. For an ordinary half-open interval $J=[u,v)$ let $E_M(J)$ be its sample fraction minus $v-u$. Star discrepancy $D_M^\star$ takes the supremum of $|E_M|$ over initial intervals, extreme $D_M$ over all intervals. Equivalently take positive excess over initial and terminal intervals for star, or circular arcs for extreme, by complementation. A third test takes just $E_M(J)$ on one prescribed rational-endpoint interval of length $p>0$.

Failure means **strictly greater** than $0<\varepsilon<1$. Equality passes. Require $M=N$ for instantaneous failure, some $M\ge N$ at the same base and tolerance for persistent failure. Write $F$ for the least failing integer base of the chosen test, infinity if absent. In natural order starting at two, rank is $F-1$. Failure events are Borel by rational approximation of interval endpoints from below, keeping zero fixed, and countable unions over lengths.

Use natural logarithms for rates. Put

~~~math
D(q\Vert p)=q\ln(q/p)+(1-q)\ln((1-q)/(1-p)),
~~~

~~~math
I(\varepsilon)=\inf_{0<p<1-\varepsilon}D(p+\varepsilon\Vert p),
\qquad a(\varepsilon)=I(\varepsilon)/\ln 2 .
~~~

The function $I$ is finite, continuous and at least $2\varepsilon^2$ by [GF-684 §1](../../phase95/Index/README.md). Use $L=I(\varepsilon)$ for the scans and $L=D(p+\varepsilon\Vert p)$ for fixed positive excess, where we require $p+\varepsilon<1$.

Fix an optimal plain partial computable description machine $U(w,N)$ with finite binary program $w$ (empty allowed) and auxiliary $N\ge1$ in canonical binary. Require a halt with exactly one ordinary binary base, leading one included. Divergence, incomplete or invalid answers give no base. There is a fixed literal branch of length $c_U$ copying the remaining bits in linear time. Charge bit steps on a deterministic machine with separate input and output tapes, including writing the entire output. The test and tolerance enter the success predicate only. There are no free tables, advice, oracle for $x$ or abbreviated outputs. Let $\mathcal F$ be the set of failing bases. Define $\ell_2(n)=1+\lfloor\log_2 n\rfloor$ for positive integers.

~~~math
C_x(N,\varepsilon)=\min\{|w|: U(w,N)\in\mathcal F\}
                 =\min_{b\in\mathcal F} C_U(b\mid N).
~~~

Use infinity for an empty minimum. Programs can vary with $N$. Write $C_x^t$ when the run must finish within $t(N)$ steps. Two optimal plain machines simulate each other at additive constant description cost independent of the target, horizon and success predicate. Taking minima preserves both inequalities, including common infinities. No fixed-clock simulation overhead follows from optimality.

| Prior input | Use |
|---|---|
| [GF-674 lower §§4–6](../../phase94/Fourier/Lower/README.md) and [upper §§2–5](../../phase94/Fourier/Upper/README.md) | Natural ranges, with a fresh Fourier constant for each fixed margin |
| [GF-684 §§2, 5–7](../../phase95/Index/README.md) | Predetermined sets, arbitrary distinct lists and rank versus base |
| [GF-685 B1–B2](../../phase95/Order/README.md) | Polynomial Weyl proof, certified box search and least star winner |
| [GF-678 §§2, 4, 7](../../phase94/FirstFailure/README.md) | Restricted shells, entropy minimum, digit cells and small bases |
| [GF-690 §§1, 6](../../phase95/Fluctuations/README.md) | Six Lebesgue tests and the late rank tail |
| [Frozen A0 §§1, 3–7](../../../reviews/phase96/A0-blind.md) | Independent first pass and objections, checked below |

The closest previous laws concern ranks and locations. The new step is to control the entire image of short descriptions, with no restriction on the numerical size of that image.

## 2. A1. One event for the four scans

For Lebesgue measure, and separately for every circle probability $\mu$ with integer Fourier tail

~~~math
\forall A>0\ \exists H_A\ \forall H\ge H_A,\qquad
\sup_{|h|\ge H}|\widehat\mu(h)|\le e^{-A\sqrt{\ln H}}
~~~

there is one full-measure event on which, for all four scans and every fixed real tolerance,

~~~math
\lim_{N\to\infty} C_x(N,\varepsilon)/N
=\lim_{N\to\infty} C_x^t(N,\varepsilon)/N=a(\varepsilon)
~~~

for every clock admitting the literal bound below. Polynomial Fourier decay suffices. A single prescribed decay constant is outside this argument.

**Counting.** At each $N$ put $S_\ell(N)$ equal to all valid outputs at lengths through $\ell$, empty for $\ell<0$. For $\ell\ge0$,

~~~math
|S_\ell(N)|\le\sum_{j=0}^{\ell}2^j=2^{\ell+1}-1.
~~~

These sets depend only on $U,N,\ell$. One cannot in general decide halting or tell when a dovetailed enumeration is complete. The predetermined finite-set theorem has no such effectiveness hypothesis. Each hit event is a finite union, regardless of how long any run takes. Choosing the shortest successful program after seeing $x$ still selects from this fixed set.

For rational $0<r<a(\varepsilon)$ choose $\lambda$ with $r\ln 2<\lambda<I(\varepsilon)$. Then $|S_{\lfloor rN\rfloor}(N)|\le2e^{rN\ln2}\le\lceil e^{\lambda N}\rceil$ eventually. Apply GF-684 §6 to one set per horizon. To see the persistence step explicitly, at observation length $M$ take the union of these sets for **all** $N\le M$. Its size is $O_r(e^{rM\ln2})$ by geometric summation. GF-684 §2 covers the small numerical bases through $\lceil e^{\lambda M}\rceil$ with intermediate slack. Its whole-block bound (3) covers the remaining union summably without an upper cutoff. Thus almost surely for every sufficiently large $N$, the same $S_{\lfloor rN\rfloor}(N)$ passes extreme at every $M\ge N$. Checking only programs run on input $M$ would miss earlier outputs. All four costs exceed $\lfloor rN\rfloor$.

**Literal upper bound.** Let $J_*$ be the first instantaneous star rank and $F_*=J_*+1$ its base. GF-684 gives $\ln J_*/N\to I(\varepsilon)$, so $F_*$ is eventually finite and $0<\ln F_*-\ln J_*\le\ln2$. In particular, a prefix of $m$ bases is $2,\ldots,m+1$. The literal code costs exactly

~~~math
c_U+\ell_2(F_*)=c_U+1+\lfloor\log_2 F_*\rfloor.
~~~

This includes the new leading bit when $J_*=2^j-1$. The output succeeds in all four tests. For each scan its own finite winner also satisfies $C_x\le C_U(F\mid N)\le c_U+1+\lfloor\log_2 F\rfloor$.

Intersect these comparisons for rational tolerances and rational lower rates, with the natural rank law. For any real tolerance use a smaller rational for the lower bound and a larger rational for the upper bound, then continuity of $I$. Cost increases weakly with tolerance. This same Borel event has measure one under each stated law. Countably many prescribed machines can be included as well. Onsets may depend on the machine, tolerance, point and slack.

On this event the actual literal code at the desired real tolerance has length $(a(\varepsilon)+o(1))N$ by the simultaneous rank law. Whenever this run eventually fits, the timed cost lies between the unrestricted cost and that length. Its runtime is at most $A_U(1+\ell_2(N)+\ell_2(F_*))$ for a fixed constant. Thus $t(N)/N\to\infty$ suffices. This pointwise sandwich works for **all** adequate clocks without a measure intersection over clocks. Their onsets can differ. A polynomial in the binary input length alone cannot even write the typical least base eventually.

### Fixed positive interval at first order

For completeness the fixed-interval extension proposed in A0 §3.4 works with the following substitutions. For $J=[u,u+p)$ the first-order rate in bits is $L/\ln2$ for both conventions. The scan lower bound alone could lose the difference between $L$ and $I$.

* Below $L$ choose $\lambda$ above the desired program rate in natural units, then $0<d<\varepsilon$, $\rho<D(p+d\Vert p)$ and $0<\delta<\varepsilon-d$ with $(1-\delta)\rho>\lambda$. After dropping $\lfloor\delta M\rfloor$ observations from a failure at length $M$, the remaining frequency still exceeds $p+d$. Apply the single-arc majorant of GF-684 §2 with that $d$ and $\rho$. The fixed bases pass by GF-674 lower Lemma 1. The shorter blocks through the cutoff and the one block beyond it use only the same mean, degree and coefficient bounds as in GF-684 §2. The preceding union over $N\le M$ therefore gives persistent passage.
* Above $L$ fix $\lambda>L$ and use the given $p$ in GF-684 §3. Its strict slack permits the same choices of taper width and success threshold. Translate the taper by $u$, retaining its mean, degree and coefficient bounds. Passage on $J$ gives exactly the count bound used in (4) there. The partner count and variance in §§4–5 are unchanged, so an instantaneous positive hit occurs among the first $\lceil e^{\lambda N}\rceil$ bases eventually. Copy it. Rational squeezing uses continuity of $D(p+\varepsilon\Vert p)$ on the feasible interval, and rational endpoints give only countably many tests.

These substitutions concern only the leading exponent.

## 3. A1. What a fixed program can do

For each computable irrational $x$ build its enclosure algorithm into one program. At $N=1$ return two as a placeholder. At $N\ge2$ search for

~~~math
0<\{b^ix\}<1/N\qquad(1\le i<N).
~~~

For a nonzero integer row $h$, the polynomial $x\sum_{i=1}^{N-1}h_i b^i$ in the variable $b$ has irrational leading coefficient. Polynomial Weyl equidistribution (proved in GF-685 B1 by differencing) gives the open box density $N^{1-N}>0$. At stage $s$ try $2\le b\le s+2$ using a closed rational enclosure of $x$ of width at most $2^{-s}$. Each scaled enclosure must lie strictly between an integer and that integer plus $1/N$. Use the floor of the lower bound and check both inequalities. At any true hit the finitely many distances to the boundaries are positive, so refinement eventually certifies one.

Even if $y_0$ misses, $[0,1/N)$ gives

~~~math
D_N^\star\ge (N-1)/N-1/N=1-2/N .
~~~

Hence the **same** program succeeds eventually for all four scans at each fixed real tolerance, with $N>2/(1-\varepsilon)$ sufficient. This proves $C_x(N,\varepsilon)=O_x(1)$ with no clock assertion. A smaller tolerance failure need not fail a larger tolerance. No tolerance comparison enters this search.

For $x=a/q$ in lowest terms take $b=2q$. The direction is $q\mid b$, since $b\mid q$ need not make $bx$ integral (take $x=1/6,b=2$). All positive times are zero, giving $D_N^\star\ge1-1/N$ by shrinking the initial interval. The rational and irrational programs are separate, with no rationality decision from a general name.

**Short horizons.** At $N=1$ instantaneous extreme is one as a supremum, and star is $\max(x,1-x)$ in every base. At $N=2$ the concentration bound alone gives zero. In fact the star supremum over bases is again $\max(x,1-x)$, by the two sorted jumps, approaching either side with the second point below or above $x$ for irrational $x$. For rationals a base congruent to one modulo $q$ repeats $x$, attaining this bound. Repetition also gives extreme one, as does taking the second point arbitrarily close to $x$ in the supremum for irrationals. Thus instantaneous star can be impossible even at equality. Both persistent tests admit a later witness even from these horizons, by using the construction at a sufficiently large $M$. No instantaneous exception proves persistent absence.

For computable irrational $x$ and fixed rational tolerance GF-685 B2 computes even the least instantaneous star winner, first testing $\max(1-1/N,x,1-x)>\varepsilon$ for existence, then comparing the irrational sorted-jump candidates against the rational tolerance. The box search need not minimize the base. In general a persistent witness gives no decision of passage at all later lengths for each smaller base.

For fixed positive excess, $p+\varepsilon\ge1$ precludes strict failure. Otherwise an open rational subinterval inside $J$ in every positive coordinate gives the computable irrational search with excess at least $1-1/N-p$ eventually above tolerance. Concentrating near zero may give the wrong sign. For instance $x=0$ never has positive excess on $[1/2,3/4)$, even when feasible by length alone. For negative excess, concentration in the complement suffices eventually when $\varepsilon<p$, the necessary feasibility condition.

### Prefix precision and a converse that fails

Given a box hit $b$ above at $N\ge2$, put $\delta_i=\min(y_i,1/N-y_i)$ for $1\le i<N$. For $m$ bits let $z=\lfloor2^m x\rfloor 2^{-m}$. The exact certificate criterion is that each $[b^i z,b^i(z+2^{-m})]$ lie strictly in one target interval. A sufficient integer precision, retaining strictness at powers of two, is

~~~math
m=1+\left\lfloor\max_{1\le i<N}\log_2(b^i/\delta_i)\right\rfloor.
~~~

Indeed $2^{-m}b^i<\delta_i$. This is the least integer meeting these width inequalities, though a particular enclosure may work sooner. Decode a plain description of the binary prefix $x{\upharpoonright}m$ given $N$, retaining leading zeros. Its string length supplies $m$. Search all bases from two using that enclosure alone. For $\varepsilon<1-2/N$ this proves

~~~math
C_x(N,\varepsilon)\le C_{\rm str}(x{\upharpoonright}m\mid N)+O(1)\le m+O(1)
~~~

with a fixed optimal plain string decoder. No bits for $b$ or $m$ are separately needed. The width for a desired output accuracy $2^{-s}$ alone needs $s+\lceil(N-1)\log_2 b\rceil$ bits by this propagation rule. Boundary slack can cost more. A typical lower bound therefore constrains prefixes **that suffice for the certificate**, without identifying their length with $N$.

In fact bounded naming cost is compatible with full binary prefix complexity rate. For every $N\ge2$ let $d_N=2^{N^2}$ and force zeros at binary positions $i d_N+1$ through $i d_N+\lceil\log_2 N\rceil$ for $1\le i<N$. The set of positions is computable and has density zero. Through $d_K\le m<d_{K+1}$ there are at most $O(K^2\log K)$ forced positions. Fill the rest with independent fair bits. Almost surely the expansion is nonterminating and not eventually one. The fixed program outputting $2^{d_N}$ puts every positive-time sample through $N-1$ below $1/N$. If $f(m)$ positions are free through $m$, the probability of conditional plain prefix complexity given $m$ below $f(m)-3\lceil\log_2 m\rceil$ is at most $2m^{-3}$ by counting. Borel–Cantelli and literal copying give complexity divided by $m$ tending to one, also unconditionally. Such points are noncomputable. Even a single algorithm for cheap answers at every large horizon does not recover the digits.

## 4. A2. The six Lebesgue windows

Fix one test and tolerance. Under Lebesgue measure, with $h_N=e^{NL}N^{-\alpha}$, both time conventions give

~~~math
C_x(N,\varepsilon)=\log_2 h_N+O_{\Pr}(1).
~~~

| Test | $\alpha$ | Center in bits |
|---|---|---|
| Fixed positive | $-1/2$ | $NL/\ln2+\tfrac12\log_2 N$ |
| Star | $0$ | $Na(\varepsilon)$ |
| Extreme | $1$ | $Na(\varepsilon)-\log_2 N$ |

### Uniform single-base estimate, including arbitrarily large outputs

Here is the detail needed for [A0 §7](../../../reviews/phase96/A0-blind.md). Let $G_b$ denote the event of failure at $b$. For some $0<\gamma<L$, $\eta>0$ and $B<\infty$, the probability of any persistent failure below $e^{\gamma N}$ is $O(e^{-\eta N})$, and

~~~math
\sup_{b\ge e^{\gamma N}}
\Pr(G_b)\le B/h_N.
\tag{1}
~~~

There is **no upper cutoff** in (1). We give the proof behind GF-678 §7 and GF-690 §1 to separate it from the location estimates on shells.

**Small bases.** Under Lebesgue measure the first base-$b$ digits at times $0,\ldots,n-1$ are independent uniform digits, by cylinder lengths. Cover a circular arc of length $v$ by intersecting digit cells. The success probability $v'$ lies in $[v,v+2/b]$, and the covering count is binomial. For a fixed fine mesh, round a failing arc outward, losing less than $\varepsilon/4$ in excess. For sufficiently large bases the cell error is also below $\varepsilon/4$. A finite union of binomial Chernoff bounds at gap $\varepsilon/2$ gives $O(e^{-c_0 n})$ uniformly for extreme, hence for every test. Choose a fixed integer $l$ with $2^l$ above this base threshold. Split times modulo $l$ for any base. One nonempty residue class must fail on the same arc. Each class has base $b^l$ and uniform starting point $\{b^j x\}$, and length at least $\lfloor n/l\rfloor$. A union over residues and $n\ge N$ gives $O(e^{-cN})$ for every base, for some $c>0$. Take $\gamma<\min(c,L)$. The small-base union follows.

**Fixed interval.** Now let $b\ge e^{\gamma N}$ and $N\le n\le3N$. Then $2n/b\le6Ne^{-\gamma N}=o(1)$ **uniformly**, however large $b$ is. For the fixed interval retain the exact threshold $\lfloor n(p+\varepsilon)\rfloor+1$ even at an integer tie. At probability $p'=p+O(1/b)$ every binomial mass is at most $e^{O(n/b)}$ times its value at $p$, by the product formula. Stirling at the threshold and the decreasing successive mass ratios bounded away from one give $O(n^{-1/2}e^{-nL})$.

**Scans.** For scans round the positive arc outward on mesh $1/n$. For large $n$ its rounded length $v$ is less than one since its original length is below $1-\varepsilon$. The covering count must exceed $n(v+\varepsilon)-2$. Use at most two orientations per length for star and $n$ starts for extreme. Write $\Phi(v)=D(v+\varepsilon\Vert v)$. By GF-678 §4 its unique minimum $v_*$ is interior with positive curvature. Near $v_*$ the binomial parameter differs from $v$ by $o(1/n)$ and the least required count divided by $n$ differs from $v+\varepsilon$ by $O(1/n)$. Stirling and the same ratio bound on this compact neighborhood give at most

~~~math
B_1 n^{-1/2}e^{-nI(\varepsilon)-c_1 n(v-v_*)^2}
~~~

per arc. Away from it a uniform entropy gap gives $O(e^{-n(I(\varepsilon)+c_2)})$ by Chernoff. Indeed, discard impossible counts, use continuity through threshold one and the strict gap at $1-\varepsilon$, and near zero use $D(q\Vert v')\ge q\ln(1/v')-\ln2$ with $q\ge\varepsilon/2$. Thus a sequence approaching either endpoint cannot remove the gap. Summing the Gaussian over the mesh costs $O(\sqrt n)$ by integral comparison. This yields $O(n^\alpha e^{-nL})$ in both scans.

**Later lengths.** For $n>3N$ one cannot keep assuming $n/b$ is small. Fix $L/2<\rho<L$. For scans choose $0<d<\varepsilon$ with $I(d)>\rho$ and a fixed mesh losing less than $\varepsilon-d$. For each rounded length $v$ the threshold $n(v+d)$ suffices as a necessary lower bound on the count. Discard $v+d\ge1$ for this strict inequality. On the remaining finite grid $D(v+d\Vert v')>\rho$ for all sufficiently large $b$, by continuity. For the single positive interval simply use $D(p+\varepsilon\Vert p')>\rho$ at the original threshold. Thus the long tail sums to $O(e^{-3\rho N})$. The shorter range sums to $O(N^\alpha e^{-NL})$ by geometric decay. This proves (1) for persistence, hence also instantaneously.

The GF-678 shell argument estimates a **late** location through a void probability. The single-base bound used for an early description only improves in its cell error as $b$ grows, even past $\exp(\exp N)$. No independence across bases is used here.

### Tails and almost sure slack

For any predetermined finite set $S$ of bases, (1) gives

~~~math
\Pr\left(\bigcup_{b\in S}G_b\right)
\le O(e^{-\eta N})+B|S|/h_N .
\tag{2}
~~~

Take $\ell=\lceil\log_2 h_N-u\rceil-1$. The strict lower tail uses precisely programs through $\ell$, so for **all** $u\ge0$,

~~~math
\Pr\{C_x<\log_2 h_N-u\}
\le 2B\,2^{-u}+O(e^{-\eta N}).
\tag{3}
~~~

A negative cutoff gives the empty event. Conversely GF-690 §6 bounds the probability that rank exceeds $\lfloor t h_N\rfloor$ by $O(t^{-1}+N^{-5})$ for $1\le t\le N^A$, any fixed $A>0$. Otherwise $F\le t h_N+1\le2t h_N$ eventually. Copying this test's own winner gives

~~~math
\Pr\{C_x>\log_2 h_N+\log_2 t+c_U+2\}
=O(t^{-1}+N^{-5}).
\tag{4}
~~~

Taking fixed $t=2^u$, then sending $u$ to infinity, proves tightness. Also $C_x=\log_2 F+O_{\Pr}(1)$ by the rank window. The upper code for extreme here must exploit its own center. Copying only the star winner would lose $\log_2 N$.

Any deterministic losses $u_N\ge0$ with $\sum_N 2^{-u_N}<\infty$ give eventual almost sure error at most $u_N+c_U+2$ by (3), (4) and Borel–Cantelli, using $t=\min(2^{u_N},N^2)$ in (4). In particular $(1+\zeta)\log_2 N$ works for every $\zeta>0$. Countably many fixed tests may be intersected. Tightness alone gives neither bounded almost sure error nor a limit distribution. These probability estimates are for Lebesgue measure only.

## 5. A2. Changing the code

**Machine and lattice.** Make a new optimal machine accept only programs with a fixed $d$-bit header followed by an old program. It retains linear literal copying and shifts every finite cost by exactly $d$. Thus any centered subsequential limit translates by $d$. Optimal machines in general give bounded differences, which need not be constant. Even for one machine, convergence of the centered law would require convergence of $\exp(-2\pi\mathrm i\log_2 h_N)$ by testing the character at frequency one, since cost is integral. The negligible event of infinity may be assigned any finite integer. The ratio of successive phases forces $L/\ln2$ integral. If it is integral and $\alpha\ne0$, taking $N=2^{2j}$ and $N=2^{2j+1}$ separates phases for $\alpha=-1/2$, and $N=2^{2j}$ and $\lfloor2^{2j+1/2}\rfloor$ do so for $\alpha=1$. This leaves the integer-rate star case and subsequential laws undecided by this obstruction.

**Conditional prefix-free programs.** Use an optimal machine with prefix-free halting domain separately at each given $N$. Write $K_x$ for the minimum $K(b\mid N)$ over successful bases. The tolerance and center are still absent from the inputs. Kraft gives at most $2^\ell$ programs through length $\ell$. A self-delimiting length followed by the literal bits costs an extra $O(\log N)$ at a linear-length winner, so the first-order law persists. At the finer scale Kraft alone does not justify A0 §1.1's proposed constant-width conclusion about the plain center. In fact for $m=\lfloor\log_2 h_N\rfloor$,

~~~math
K_x(N,\varepsilon)=m+K(m\mid N)+O_{\Pr}(1).
\tag{5}
~~~

For the upper bound send a shortest prefix description of $m$ then a fixed number $m+d$ of raw bits, padding the base on the left and removing padding on decode. For any desired tail probability choose a fixed positive integer $d$ large enough by the rank window. The decoder cost may depend on $d$. For integer parameters such as $m$ use a fixed computable encoding of nonnegative integers, for instance the base $m+2$.

For the lower bound let $A_l$ count valid prefix programs through length $l$ at the given $N$. Whenever $A_l\ge2^j$ for $j\ge0$,

~~~math
K(j\mid N)\le l-j+O(1).
\tag{6}
~~~

Indeed enumerate each such pair once by dovetailing and request a code for $j$ of length $l-j+2$. The total requested weight is at most $\tfrac12\sum_l 2^{-l}A_l\le1$, since each program contributes twice its Kraft weight to that sum before the factor $1/2$. Allocate online from a free binary tree, initially the root. Take a longest free node of length at most the request length, split down to that length, retaining unused siblings. Free nodes have distinct lengths by this choice. If no node fits, the finite free weight is strictly less than the request by geometric summation, a contradiction. This supplies a uniform partial prefix machine for (6) at each $N$.

Take a large integer $u$, $l=m+K(m\mid N)-u$ and $j=m-\lfloor u/2\rfloor$, nonnegative for sufficiently large $N$ at fixed $u$. If $A_l\ge2^j$, (6) and appending a self-delimiting encoding of $\lfloor u/2\rfloor$ give

~~~math
K(m\mid N)\le K(m\mid N)-u+\lfloor u/2\rfloor+O(\log(u+2)),
~~~

impossible for large $u$. Thus (2) bounds this lower tail by $O(2^{-\lfloor u/2\rfloor})+O(e^{-\eta N})$. This proves (5).

In particular a computable rate $L/\ln2$ gives $K(m\mid N)=O(1)$ by computing the center to within one and specifying a bounded correction, avoiding any decision of exact equality. For arbitrary real tolerances such boundedness is not automatic. At each $N$ there are at most $2^d$ integers with conditional prefix cost at most $d$. Any $2^d+1$ distinct slopes at a common $\alpha$ give distinct floors eventually, so at most $2^d$ slopes can have this eventual bound. Take the union over $d$. The feasible slopes are uncountable by continuity and nonconstancy. Thus for some fixed tolerances the conditional prefix window about the plain center fails. If the center is supplied free as well, fixed-length payloads restore that window by the same counting and copying arguments.

For **unconditional** plain cost the lower count still holds and a literal needs no $N$, so the plain windows persist. For unconditional prefix cost the proof of (5) with the condition dropped throughout gives correction $K(m)$, unbounded as $m\to\infty$. This separates the conditioning conventions.

## 6. A3. Certifying a failure

Use a separate optimal plain tuple decoder with the same input $N$ and no access to $x$. Define $C_x^{\mathrm{cert}}(N,\varepsilon)$ as the minimum length of a program returning a valid tuple $(b,M,u,v,s,\delta)$. Encode integers unambiguously, fractions in reduced form. Require a valid base, the appropriate horizon, rational $0\le u<v\le1$, sign $s\in\{-1,1\}$ and rational $\delta>0$ with

~~~math
s E_M([u,v))>\varepsilon+\delta .
~~~

Star requires $u=0$, the fixed test its prescribed interval and positive sign. Rational approximation from below preserves finite sample membership, so strict scan failure always admits such a certificate. Projecting the base gives $C_x\le C_x^{\mathrm{cert}}+O(1)$. A certificate does not rule out smaller winners.

**Checker contract.** The checker separately receives the test and trusted rational enclosures of $x$ and $\varepsilon$ to requested precision, with exact rational data for rational $x$ to resolve endpoint ties. For irrational $x$ refine until each $b^i x$ is strictly between consecutive integers and the fractional part separates from the rational endpoints. For rational $x$ use exact floors and half-open comparisons. Count all $M$ observations, then require strict excess over a certified upper bound for $\varepsilon$ plus $\delta$. Every valid tuple is eventually accepted. With rational tolerance exact comparison also decides invalidity. An arbitrary real name may leave equality unresolved. One may instead demand a finite precision transcript and reject unresolved checks at that precision. Correctness of the supplied names is a premise. The description charge counts all program bits for producing the tuple. Generator output length and checking time are separate from this minimum. In a timed version charge all generator steps including output, and report checker steps separately including oracle queries, answer bits, exact arithmetic and, when names are computed, name evaluation. Free checker access is never passed back to the generator. A self-contained source or transcript would incur its own description charge.

For a computable irrational the box program can also return $M=N$, $[0,1/N)$, positive sign and margin $1/N$ for all sufficiently large $N$ at each fixed tolerance. The rational multiple works too. On the metric event of §2, refined by a countable intersection, certification has the same leading scan rate. To see the upper bound, choose a rational $r$ with $\varepsilon<r<1$ and rational $\lambda>I(r)$. In GF-684 §3 choose a **rational** trial length $p$ with $D(p+r\Vert p)<\lambda'$ for some $I(r)<\lambda'<\lambda$ by continuity. Its implication (4) uses only that the count in $[0,p)$ is at most $N(p+r)$, so GF-684 §5 actually forces positive excess above $r$ there among the first $\lceil e^{\lambda N}\rceil$ bases eventually. Encode that base literally with the fixed interval and any fixed rational margin below $r-\varepsilon$ in the decoder. Intersect the countably many chosen comparisons and let $\lambda$ and the tolerance approach their targets. Projection supplies the lower bound. This proves $C_x^{\mathrm{cert}}(N,\varepsilon)/N\to a(\varepsilon)$ under the laws of §2. No constant-width certification conclusion is needed.

For a concrete checker example take $x=1/3,b=3,M=6$. Five samples are zero, so $[0,1/6)$ has excess $2/3$. It certifies tolerance $1/2$ with margin $1/12$ but fails the strict margin check at $1/6$. The same tuple witnesses persistence from $N=2$.

## 7. A3. Tradeoffs and changes of model

**Advice and indices.** Fix a partial computable decoder $V(w,z,N)$ returning one base. For a successful pair put $d=|z|$. If $d=d(N)$ is prescribed computably, concatenate $wz$, splitting off exactly the last $d$ bits. A constant interpreter gives

~~~math
C_x(N,\varepsilon)\le |w|+d+c_V .
~~~

Here and below interpreter constants include the chosen splitting convention. For unrestricted $d$ prepend the gamma code of $d+1$, namely $\lfloor\log_2(d+1)\rfloor$ zeros followed by the ordinary binary integer. This adds exactly $2\lfloor\log_2(d+1)\rfloor+1$ bits. For a trial $1\le j\le k(N)$ with computable cap use $d=\lceil\log_2 k(N)\rceil$ bits for $j-1$ including padding, empty when $k=1$. Reject unused indices. Without a cap, send the binary $j$ with the variable-length rule, or use the entire plain payload for $j$ when the trial decoder is fixed. These bounds charge all nonuniform information needed to select the output.

**Lists and sharpness.** Let a fixed list machine return at most $k(N)\ge1$ bases per halting description, successful if any fails. Through length $\ell$ there are at most $k(N)(2^{\ell+1}-1)$ candidates. For a fixed computable schedule, appending the successful index gives pointwise savings at most $\lceil\log_2 k(N)\rceil+O(1)$ over single-output cost. The counting bound itself holds even for a prescribed noncomputable cap. Free variable side information for the decoder may require a larger union. In particular an arbitrary unannounced index length needs parsing if it is concatenated with a variable program.

For a matching example let $k=2^{d(N)}$ with computable $d(N)$, say $\lfloor\sqrt N\rfloor$. Interpret a plain string as a high part $h$ and list $2+kh,\ldots,1+k(h+1)$. The block containing $F$ has $h=\lfloor(F-2)/k\rfloor$, encodable in at most $\max(0,\lceil\log_2 F\rceil-d)$ bits, using empty for zero. The low $d$ bits of $F-2$ as advice recover the winner exactly. Thus in the Lebesgue windows the optimal list cost is $\log_2 h_N-d+O_{\Pr}(1)$ by (2) and the rank bound, and the two-part recovery uses $\log_2 h_N+O_{\Pr}(1)$ total bits. This shows sharp savings even with a growing cap.

**What remains predetermined?**

* Varying descriptions at each horizon is already allowed. A subexponential menu of predetermined families still costs only $o(N)$ in log cardinality at first order. More generally count the entire union, including all possible advice strings. A large menu can consume the rate slack.
* Restricting to a prescribed base family only shrinks the image. For an infinite computable injection of ranks into bases, encode the first failing **rank** and run the list algorithm. GF-684 and GF-690 §6 give the same leading scan costs and Lebesgue windows as above, without a clock bound. For increasing families with $H^{\theta+o(1)}$ members in large dyadic shells, $0<\theta\le1$, GF-678 and GF-684 §7 give numerical log rate $I/\theta$. Literal copying alone then gives upper rate $a/\theta$. A noncomputable family need not admit the rank decoder. Predetermination alone does not justify that code.
* With $\varepsilon_N$ changing, keep that horizon's tolerance at every later witnessing length. The output sets remain predetermined. If $\varepsilon_N\to e\in(0,1)$ the simultaneous A1 law squeezes the normalized costs between fixed nearby tolerances, even for a point-dependent sequence. At zero the rate tends to zero by the upper squeeze, and at one it tends to infinity in the extended sense since $I(r)\ge r\ln(1/(1-r))-\ln2$. No uniform additive window follows. For example $\varepsilon_N=1/(4N)$ makes every base fail star by a jump of size at least $1/N$, so the extreme formula with its $-\log_2 N$ correction cannot hold uniformly (use $p=1/2$ to get $NI(\varepsilon_N)=O(1/N)$).
* With at most $d$ adaptive binary replies from $x$ per program, a deterministic computation tree has at most $2^d$ halting leaves. Count all transcripts before sampling, with queries determined by previous replies. The same argument works when this extra cost fits the slack. Unbounded free reads destroy the cardinality guarantee. A single oracle program can run §3 for every irrational, and the adaptive singleton containing the winner itself is useless for a lower bound. A free target-dependent machine or uncharged table poses the same problem. Only the choice **within** a controlled predetermined union is harmless.

## 8. Finite interface for H

Fix $N$ and a test. These are sufficient hypotheses for a formal finite transfer.

1. Give an optional valid base for each finite binary word. For $\ell\ge0$ let $S_\ell$ be the image of present outputs through $\ell$. Alternatively assume a set containing every such output and explicitly assume its size bound. For the actual image, counting words gives $|S_\ell|\le2^{\ell+1}-1\le2^{\ell+1}$ without injectivity. A timed subimage inherits the cap.
2. Given a failure predicate, a successful word through $\ell$ implies a hit in $S_\ell$. For the exact image the converse holds. No hit implies cost $>\ell$, including infinity. Given a failing integer $F\ge2$ and a word producing it of length $c+1+\lfloor\log_2 F\rfloor$, cost is at most this length. For a timed minimum require this word to meet the deadline.
3. Given measurable failure events, one exceptional event of mass at most $s$ covering all small-base failures, and probability at most $v$ for each remaining base, the hit probability is at most $s+v|S_\ell|$ for a fixed set. With $v=B/h$, $h>0$ and $2^\ell\le h2^{-u}$ this is at most $s+2B2^{-u}$. The empty negative cutoff needs no exponent conversion. Persistence may be incorporated in the given events.

The growth estimates, measurability, machine semantics and literal runtime remain paper premises for this interface. No halting decision, unrestricted complexity computation, benchmark change or formal verification is claimed. Cross-model review is not independent human peer review.

## 9. Finite certificate

[verify.py](verify.py) checks exact bounded identities and example witnesses against [expected.txt](expected.txt). Run in a fresh directory containing the script and compare stdout byte for byte, requiring zero exit status and empty stderr.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

The checks cover finite word counts, literal widths, list and advice splitting, both possible zeroth-point memberships when feasible, rational controls, strict box enclosures and witness margins, with deliberate corruptions. They do not test an infinite limit or compute a shortest unrestricted program.
