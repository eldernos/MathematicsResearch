# Effective decay for the fair ternary Cantor law

**Paper proof.** These estimates supply both constants in the selection
argument. They use only the two equal weights and the indicated contraction.
No general self-similar measure theorem is assumed.

Write $e(u)=\exp(2\pi i u)$, $\widehat\mu(s)=\int e(-sx)\,d\mu(x)$,
and let $\mu$ be the law of
$Y=\sum_{j\ge1}2B_j3^{-j}$ for independent fair bits. A word $w$ of
length $n$ has mass $2^{-n}$ and left endpoint $u_w$ given by the partial
sum. Its closed interval is $J_w=[u_w,u_w+3^{-n}]$. Conditional on this
word the law is that of $u_w+3^{-n}Y$. The intervals of one generation
are disjoint, so there are no atoms. Their total length tends to zero.

## An explicit curved-image estimate

Let $H$ be real $C^2$ on $[0,1]$ with $0<c\le |H''|\le D$. Put
$K=130(2+\lceil1/c\rceil)(2+\lceil27D\rceil)$. For every $|\xi|\ge1$,

~~~math
 |\widehat{H_*\mu}(\xi)|\le A|\xi|^{-1/36},
 \qquad A=2(K+108D).
~~~

First consider the normalized Fourier sum
$P_m(s)=2^{-m}\sum_{|w|=m}e(-su_w)$, of period $L=3^m$.
The $Lu_w$ are distinct integers. Orthogonality on one period, also
applied to the derivative with coefficients $-2\pi i u_w$, gives

~~~math
 \int_0^L (|P_m|^2+|P_m'|^2)\,ds
 \le 65L\,2^{-m}.
~~~

On each unit interval $J$, compare with a point where $|P_m|^2$ is at
most its average, integrate the derivative of $P_m$ and use Cauchy–Schwarz.
This bounds the supremum of $|P_m|^2$ by twice the corresponding integral
above on $J$. Thus the sum of the unit suprema over an integer period
is at most $130L\,2^{-m}$. Also $|\widehat\mu|\le |P_m|$ by independence
of the tail.

Take $L^3\le|\xi|<27L^3$ with $m\ge0$ and write $Y=U+L^{-2}V$, where
$U$ is the prefix of length $2m$ and $V$ is an independent copy of $Y$.
Taylor expansion conditional on $U$ gives

~~~math
 |\widehat{H_*\mu}(\xi)|
 \le {\bf E}|P_m(\xi L^{-2}H'(U))|+108D/L .
~~~

Indeed the phase error before exponentiation is at most
$|\xi|D/(2L^4)$, and $2\pi<8$. To use the period bound one must account
for the range of $H'$. The real variable $s(u)=\xi L^{-2}H'(u)$
is monotone with speed at least $cL$, and its range has length at most
$27DL$. Thus it meets at most $2+\lceil27D\rceil$ periods taken half open.
The preimage of any one unit bin **before** reduction modulo $L$ has
length at most $1/(cL)$. It meets at most $2+\lceil1/c\rceil$
level-$m$ intervals (their left endpoints are separated by at least
$1/L$), each carrying prefix probability $2^{-m}$.
Consequently

~~~math
 {\bf E}|P_m(s(U))|^2
 \le K(3/4)^m .
~~~

By Cauchy–Schwarz the first term in the Taylor bound is at most
$K(9/10)^m$, since $\sqrt{3/4}<9/10$ and $\sqrt K\le K$.
For both terms use $L^{-1}\le(9/10)^m$ and
$(9/10)^m\le 3^{1/12}|\xi|^{-1/36}$ from $(9/10)^{12}<1/3$.
Now $3^{1/12}<2$, proving the claim.

For a cylinder on whose whole interval $c_0\le |h''|\le D_0$, $c_0>0$,
apply this estimate to $H(v)=h(u_w+3^{-n}v)$ with
$c=3^{-2n}c_0$, $D=3^{-2n}D_0$. This gives the normalized conditional
bound. For the unnormalized restriction multiply by $2^{-n}$.
Neither the sign of $h'$ nor that of $h''$ affects it.

## From decay to every base

Here is the full second-moment argument in the spirit of
Davenport–Erdős–LeVeque. Let $\nu$ be a probability with
$|\widehat\nu(\xi)|\le A|\xi|^{-\sigma}$ for $|\xi|\ge1$,
$\sigma>0$. Fix integers $b\ge2$, $l\ne0$. Put
$S_N(x)=N^{-1}\sum_{n=0}^{N-1}e(lb^nx)$. For $0\le j<n$,
$|l(b^n-b^j)|\ge 2^{n-1}$. Expanding the square and pairing the two
orders gives, for any $2^{-\sigma}\le r<1$,

~~~math
 \int |S_N|^2\,d\nu
 \le \frac1N+\frac{2A}{N^2}\sum_{n\ge1}n r^{n-1}
 =\frac1N+\frac{2A}{N^2(1-r)^2}
 \le \frac{B}{N},\qquad B=1+\frac{2A}{(1-r)^2}.
~~~

For $1/36$ one can take $r=99/100$ by Bernoulli's inequality.
For a positive finite measure of mass at most $M$, replace the 1 in
$B$ by $M$. By monotone convergence the sum of the squared averages
at $N=j^2$, $j\ge1$, has integral at most $2B$, hence is finite almost
everywhere. Each such average tends to zero. For $j^2\le N<(j+1)^2$
the change in average is at most $2(2j+1)/j^2$ by separating the added
terms and the change of denominator. This proves convergence for all $N$.
Intersect the resulting full sets over the countable pairs $(b,l)$.

For clarity, vanishing of all nonzero character averages gives uniform
distribution on the circle or a finite torus. It gives convergence first
for trigonometric polynomials by linearity, then for continuous periodic
functions by uniform approximation. Indeed convolution with the product
of the kernels $m^{-1}|\sum_{j<m}e(ju)|^2$ gives such polynomials.
Each factor is nonnegative, has integral one by orthogonality and has
integral tending to zero outside every neighborhood of zero by the
geometric sum formula. Uniform continuity proves the approximation.
Sandwich a half-open box indicator by continuous functions with linear
ramps in arbitrarily thin neighborhoods of its faces (on the torus),
whose integral gap tends to zero. Conversely box convergence gives
continuous tests by fine step approximations. In one dimension radix
boxes read precisely the overlapping words in the canonical expansion,
and grid approximation gives all intervals from these boxes. This proves
the normality implication, including the joint criterion used in the notes.
