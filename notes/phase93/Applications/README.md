# How far away can the first failing base be?

**Paper proof · 27 December 2026.** Fix an irrational real $x$, a positive integer $N$ and $0<\epsilon<1$. The first failing integer base $F$ exists. At two samples the sharp uniform bound is

~~~math
 F(x,2,\epsilon)\le \left\lceil\frac1{1-\epsilon}\right\rceil .
~~~

For more samples we give both a bound using finitely many distances to integers and a uniform bound needing no arithmetic data. In particular they work for the **unchanged** six constants below. This controls a failure at a given cutoff. It gives no asymptotic passing range.

## Convention and the two-point bound

Use the [dispatch convention](../../../docs/phase93-dispatch.md). The samples are $\{b^n x\}$ for $0\le n<N$, and $D_N$ is the supremum of the absolute difference between empirical mass and length over half-open intervals in $[0,1)$. We may maximize positive excess on circular half-open arcs instead. A negative excess changes sign on taking the complement, and every wrapping arc has an ordinary interval as complement. Shrinking an arc onto its first and last sample includes the latter by a right limit. Thus a span strictly less than $1-\epsilon$ containing all the points forces failure, even across zero.

Let $F$ be the minimum $b\ge2$ with $D_N(x;b)>\epsilon$. Then $B_x=F-1$ and $B_x^*(N,\epsilon)=\inf_{M\ge N}B_x(M,\epsilon)\le F-1$. The star here means persistence. For one point $D_1=1$ and $F=2$. For rational $x=p/q$ the base $q+1$ always fails by coincidence.

Write $\|t\|$ for distance to the nearest integer. Two points give exactly $D_2=1-\|(b-1)x\|$ since the best two-point arc has limiting length their shorter distance, and one point gives at most $1/2$. Write $m=\lceil1/(1-\epsilon)\rceil$. Among $0,x,\ldots,(m-1)x$ modulo one a circular gap is at most $1/m$, strictly less for irrational $x$ since equality throughout would give a rational grid. Subtract the indices to obtain $1\le q<m$ and take $b=q+1$. Conversely choose an irrational sufficiently near $1/(m-1)$ when $m>2$. For every $1\le q\le m-2$ the distance at the center is at least $1/(m-1)>1-\epsilon$, so every earlier base passes in a neighborhood. For $m=2$ sharpness is automatic. The singular parameter is the **remaining width** $1-\epsilon$, with no Diophantine loss. For $\epsilon\le1/2$ two irrational samples always fail in base two.

## An explicit polynomial Weyl bound

This is an elementary application of Fourier smoothing and van der Corput differencing, without a priority claim. For every integer $N\ge2$ (including $N=2$ as a deliberately loose independent check), define

~~~math
 d=N-1,\quad r=(1-\epsilon)/4,\quad
 K=\lceil8d/r^{d+1}\rceil,\quad
 t_0=r^d/4,\quad t_{j+1}=t_j^2/4,\quad T=t_{d-1}.
~~~

~~~math
 L=\lceil1/T\rceil,\qquad Q=d!\,K L^{d-1},\qquad
 0<\Delta\le\min_{1\le q\le Q}\|qx\|.
~~~

Then the first bad base satisfies

~~~math
 F(x,N,\epsilon)\le B_{\max}
 =1+\left\lceil\frac1{2\Delta T}\right\rceil .
~~~

With $|x-p/q|\ge c q^{-\mu}$ for **all** integers $p$ and $q\ge1$, $\mu\ge2$, take $\Delta=c Q^{1-\mu}$. A reduced-fraction estimate suffices by reduction. For fixed tolerance and such fixed data this formula grows doubly exponentially in $N$, since $T=4(t_0/4)^{2^{d-1}}$ and $\log B_{\max}=O_{\epsilon,c,\mu}(d^2 2^d)$. With an oracle alone the finite minimum may be far smaller. No denominator beyond $Q$, asymptotic Weyl constant or unspecified choice of good approximant is needed.

**Proof.** Average over the $M=B_{\max}-1$ consecutive integers $2,\ldots,M+1$. This removes the useless base one. First consider every nonzero integer frequency vector $h$ of height at most $K$ and the polynomial

~~~math
 P(b)=x\sum_{i=1}^d h_i b^i,\qquad k=\max\{i:h_i\ne0\}.
~~~

We claim the modulus of the mean of $\exp(2\pi iP(b))$ is at most $t_0$. For a sum on any subinterval of these integers normalize by the original $M$ even after differencing. Write $A$ for its normalized modulus and $A_s$ for that of its correlation at shift $s$ on the overlap. Zero extension and Cauchy–Schwarz applied to $L$ translated copies give

~~~math
 A^2\le\frac{M+L-1}{M}
 \left(\frac1L+\frac2{L^2}\sum_{s=1}^{L-1}(L-s)A_s\right)
 \le 2/L+2\max_s A_s .
~~~

Indeed the sum of the translates has support of size at most $M+L-1$, diagonal squared norm at most $LM$, and each off-diagonal inner product has modulus $M A_s$. We used $\Delta\le1/2$, hence $M\ge L$. After $k-1$ positive shifts the phase is linear with slope $qx$ where

~~~math
 1\le |q|=k!\,|h_k|\,s_1\cdots s_{k-1}\le Q .
~~~

This includes $k=1$ with an empty product. A geometric sum on any interval has normalized modulus at most $1/(2M\|qx\|)\le T\le t_{k-1}$ by the sine bound. Empty overlaps give zero. Descending from depth $j+1$ to $j$ costs at most $2/L+2t_{j+1}\le4t_{j+1}=t_j^2$ before taking the square root. This proves the claim uniformly in the actual degree.

For the box test use the periodic tent $g(u)=\max(0,1-\|u\|/r)$. It is the circular convolution of the centered interval indicator of length $r$ with itself divided by $r$. Its Fourier coefficients are nonnegative, with mean $r$ and other coefficients $\sin^2(\pi h r)/(r\pi^2 h^2)$. They sum to one by absolute convergence and evaluation at zero. The product

~~~math
 \prod_{i=1}^d g(b^i x-x)
~~~

has constant Fourier term $r^d$ in the torus variables, and total absolute coefficient mass one. Translation by $x$ only changes phases. Frequencies outside the height cutoff cost at most $2d/(rK)\le t_0$ by the integral bound for the inverse-square tail. The remaining nonconstant terms cost at most $t_0$ by the polynomial estimate. The mean is at least $r^d/2>0$. Thus some base has every point within circular distance $r$ of the **fixed zeroth sample** $\{x\}$. The open arc has length $2r<1-\epsilon$, proving strict failure. This argument concerns extreme discrepancy only.

At $d=1$ this gives the elementary linear Fourier cap with $K=\lceil8/r^2\rceil$, $T=r/4$, hence $B_{\max}=1+\lceil 2 K^{\mu-1}/(c r)\rceil$ under the stated arithmetic input. The sharp two-point argument is substantially cheaper. In contrast, [Package A's target](../../../docs/phase93-dispatch.md) is $\log B_x/N\to I(\epsilon)$ for Lebesgue-almost every $x$ at fixed tolerance, with $I$ the infimum of binary relative entropy from $p+\epsilon$ to $p$ over $0<p<1-\epsilon$ using natural logs. That exponential scale is a metric comparison, nowhere assumed in the bound.

### A uniform cap even without arithmetic data

There is a useful alternative when the minimum above is tiny. Put $S=1+(Q+1)+\cdots+(Q+1)^{d-1}$. Then for every integer $N\ge2$ and **every real** $x$,

~~~math
 F(x,N,\epsilon)\le 1+\max\{Q,\lceil S/(2rT)\rceil\}.
~~~

Indeed if some $1\le q\le Q$ has $\|qx\|<r/S$, take $b=q+1$. For every $1\le i\le d$,

~~~math
 \|(b^i-1)x\|\le(1+b+\cdots+b^{i-1})\|qx\|<r .
~~~

This is already a bad base. Otherwise the Fourier proof applies with $\Delta=r/S$, even for rational $x$. Thus the possible small divisor in the Weyl estimate supplies its own witness. At fixed tolerance this uniform bound still has $\log B_{\max}^{\rm unif}=O_\epsilon(d^3 2^d)$. No oracle is required to compute the cap itself for rational tolerance.

## Arithmetic inputs and termination

For rational tolerance and an oracle giving arbitrarily narrow rational enclosures of a promised irrational, approximate all $qx$ through $Q$ until their closed enclosures avoid integers. The smallest distance of those intervals to the integers is a usable rational $\Delta$. For real tolerance given by enclosures one may first replace it by a strictly larger rational below one for an upper bound. An eventual exponent alone supplies neither an onset nor a numerical $c$. Given an effective onset, take the minimum of the tail constant and finitely many positive lower bounds for the earlier scaled errors, rounding down.

* For $\sqrt2$ and $\varphi=(1+\sqrt5)/2$ take $c=1/4,\ \mu=2$. The monic quadratic evaluated at $p/q$ has magnitude at least $q^{-2}$. Within distance one of the chosen root the other factor has magnitude below four. Farther away the bound is immediate.
* Euler's continued fraction $e=[2;1,2,1,1,4,1,\ldots]$ yields effective $2+\delta$ for each rational $\delta>0$. For convergent denominators $q_j\le q<q_{j+1}$ with $q_0=1$ choose the last applicable $j$. Best approximation gives $\|qx\|\ge\|q_jx\|>1/(q_j+q_{j+1})$. Since $q_j\ge2^{(j-1)/2}$ and $a_{j+1}\le2(j+1)$ the denominator is at most $(6+4\log_2 q)q$. For example $c=1/(6+8/\delta)$ works by $\log q\le q^\delta/\delta$ and $\log 2>1/2$.
* **External input, for context only.** [Marcovecchio, Theorem 1.1](https://www.impan.pl/shop/publication/transaction/download/product/82234) gives $\mu(\ln2)<3.57455391$ and [Zeilberger–Zudilin](https://msp.org/moscow/2020/9-4/moscow-v9-n4-p06-s.pdf) gives $\mu(\pi)<7.103205334138$ after outward rounding. [Bondareva–Luchin–Salikhov](https://www.mathnet.ru/eng/cheb619), Theorem 1 and Corollary 1, report $\mu(\ln3)\le5.116201$ by setting $(h_1,h_2,h)=(0,q,-p)$ and dividing by $q$. Preserve the weak inequality and the [numerical proof caveat](../../phase87/Transfer/Sources.md) recorded alongside the [later audit](../../phase89/Analytic/Literature.md). No explicit global constant is inferred from these citations. The oracle route applies unconditionally to all six numbers.

**Faster search in practice.** Dovetail bases and increasing precision, testing rational half-open intervals for strictly positive or negative excess beyond tolerance. For example certify positive excess by counting only samples enclosed strictly inside. Negative excess uses samples certified outside the closed interval. Such witnesses exist by perturbing endpoints with slack, since irrational samples avoid rational boundaries. At stage $s$ test bases and endpoint denominators through $s$ with input width at most $2^{-s}$. Skip unresolved wraps. Some test terminates by the theorem, even without computing $B_{\max}$. This gives an upper bound without deciding equality. To recover the **first** failure for rational tolerance one may instead resolve bases in order. For distinct irrational-orbit points any optimizing arc with different endpoint samples gives a rational minus an irrational span. A singleton contributes $1/N$, strictly beaten by the shortest gap between adjacent points for $N>1$ since these points cannot form a regular grid. Thus equality to rational tolerance is impossible here. This stronger algorithm need not work at arbitrary computable real thresholds.

## What the six original constants support

Read the [standing dossiers](../../../docs/benchmarks/classical-constants.toml) with $D^+=\limsup_N D_N$ at a **fixed** base. None of these dossiers establishes even $D^+<1$ in a base. Such a bound would give eventual passage for tolerances above it, leaving smaller tolerances and the other bases unresolved. For example $1/3$ in base two alternates between $1/3$ and $2/3$, so its limiting discrepancy is $\max(1/2,1-1/3)=2/3$. The weaker divergence of $N(1-D_N)/(\log N)^2$ even permits $D_N\to1$, as in the [sharpness construction](../../phase61/w1-p1-sharpness-twosided-astra.md). A single failure in base two at the starting cutoff already makes $B_x^*=1$ there.

| Unchanged values | Relevant established controls | Missing implication |
| --- | --- | --- |
| π (BC-08), ln 2 (BC-09), ln 3 (BC-10) | [GF-524](../../phase60/w1-a-allradix-logpi-sol.md) gives the displayed divergence for each fixed base via a kernel-verified bridge with external inputs. [CC-90/91](../../phase88/Radices/SharedFibre.md), paper proof, give at least order $G=(\log N)^{3/2}/\log\log N$ adjacent changes uniformly in integer bases and $N(1-D_N)\gg G\log N/\log b$ for $2\le b\le N/G$. | Even this uniform lower bound on the gap divided by $N$ tends to zero. Splitting a logarithm into selected normal subseries gives no transfer back to the sum. |
| e (BC-16) | [GF-556](../../phase65/w3-lean-decimal-effective-sol.md) ([paper note](../../phase65/w1-e1-decimal-effective-opus.md)), kernel-verified, gives a decimal change at some $n<j<2n$ for every integer $n\ge2$, and at least $2+\lfloor\log_2(N-2)\rfloor$ changes through $N\ge3$. | A transition count of logarithmic size does not supply positive density, let alone uniform word frequencies. |
| √2 (BC-01), φ (BC-04) | [GF-542](../../phase63/w1-a1-quad-transport-sol.md), kernel-verified overshoot, gives more than $\sqrt{8n/\pi}+n^{1/4}/44$ fractional binary ones for arbitrarily large $n$. | This is a subsequence count with sublinear threshold. It gives no control near half density at every cutoff. |

[CC-94](../../phase89/Applications/README.md) retains the first 40 binary shifts of each input. [CC-95](../../phase89/Applications/Deadlines.md) adds explicit later run deadlines giving at least order $(\log N)^2$ eventually for $N(1-D_N)$ in base two, without closing the density gap. Three further tests constrain proposed deductions for ln 2. They concern **other reals**.

1. [GF-648](../../phase90/Logarithms/README.md) tests the literal exclusion $\|D2^v x\|>2^{-v/d}$ for all integers $d\ge2,D\ge1,v\ge20d(1+\log_2 D)$. With $D=1,d=\lfloor v/20\rfloor,v\ge400$ this forces distance above $2^{-21}$ and rules out constant 21-bit windows there. It forces positive lower transition density and prevents normality. The Fibonacci Sturmian examples still have complexity $k+1$.
2. [BA-351](../../../docs/barriers.md) includes the different superlinear onset $8d(\log_2\log_2 d+2)$ at $D=1$. Slow growing gaps permit zero transition density here. The fixed-$D$ eventual extension has no claimed uniform linear onset.
3. [GF-632](../../phase89/Sparse/README.md) permits exceptions under a scalar budget. Its sparse example has order $G$ binary changes and $N(1-D_N)$ of order $G\log N$. [GF-633/634](../../phase89/Sparse/Backgrounds.md) give shared arbitrarily long prefixes with contrasting limits and a separate example with discrepancy limit set $[0,1]$. Such budgets do not force ordinary density.

## Finite certificate and replay

[verify.py](verify.py) computes enclosures afresh. Integer square roots certify the quadratic brackets. Use the factorial series through 40 with tail below $2/41!$, the odd series for $2\,\mathrm{atanh}((n-1)/(n+1))$ through power 159 with geometric tail, and Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ with 32 alternating terms per arctangent. The identity follows by double-angle tangents giving $120/119$ after two doublings and tangent one after subtraction, in the first quadrant.

For sorted points $y_i$ indexed from zero the discrepancy is $\max_i((i+1)/N-y_i)+\max_i(y_i-i/N)$, the oscillation of the empirical CDF minus identity including one-sided limits. Enclose each maximum after verifying wraps and ordering, and cross-check the midpoint independently by all oriented spans between samples. [expected.txt](expected.txt) rounds bounds outward in billionths, including an upper bound for **every** earlier base when present. The linear check uses $K=2048$ and $\Delta$ from midpoint distance minus propagated radius, verifying the geometric-sum and Fourier-tail budgets by rational comparisons.

| First failing base at tolerance 3/4 | N = 2 | N = 3 | N = 4 |
| --- | --- | --- | --- |
| √2 | 3 | 4 | 4 |
| φ | 3 | 11 | 11 |
| e | 4 | 11 | 26 |
| ln 2 | 4 | 11 | 33 |
| ln 3 | 2 | 9 | 9 |
| π | 2 | 7 | 29 |

Run from this directory. Both streams must equal the checked-in bytes. The last command must reject a mismatched certificate. Additional internal controls test altered tolerance, equality, ties, a reversed enclosure and an unresolved wrap.

~~~sh
python3 -I -B verify.py --check expected.txt
python3 -I -B -O verify.py --check expected.txt
python3 -I -B verify.py --check verify.py
~~~

**Local replay, 27 December 2026.** On Windows x86-64, CPython 3.13.13, both isolated interpreter modes exited 0 with empty stderr and identical 1,131-byte LF stdout, SHA-256 `6098ae67b0e0224e9aa7f54941603c658e21e3907d6bf4c94c31a5732a51d6c2`. The mismatched input exited 1 with empty stdout in both modes. The verifier SHA-256 before and after was `d1e5a6e9d960385c47483e1a42fa94fe8955f0ed8ef45025ac0a73fc4b285d77`. The execution base for both notes was `2729126c93dd62330b8a0d5fc197c58bbbe244a7`.

These are 18 finite first failures only. No benchmark status changes, asymptotic lower range or claim of nonnormality follow. No part depends on a new estimate from any paused arithmetic investigation.
