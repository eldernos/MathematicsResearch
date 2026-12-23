# Binary returns with one right run per depth

**Paper proof.** Write $y_n=\|2^n x\|$ for the distance to the nearest
integer. For integers $r\ge0$ put $s=2^r$ and define

~~~math
P_r=\prod_{i=0}^{r-1}(1-2^{-2^i}),\qquad
c_r=\frac12-\frac{P_r}{4(1+2^{-s})},\qquad
\theta=\frac12-\frac14\prod_{i\ge0}(1-2^{-2^i}).
~~~

For $x=\ln 2$ and every sufficiently large integer $N$, there is a
start $0\le n<N$ satisfying both

~~~math
y_n\ge\theta-\epsilon,\qquad
\|3\cdot2^nx\|\ge3\theta-1-3\epsilon
~~~

with $\epsilon=2^{-N^\delta}$ for each **fixed**
$0<\delta<\log_6 2$. With the [published input below](#arithmetic-for-ln-2)
the range extends to $0<\delta<\log_{3.57455391}2$, including
$\epsilon=2^{-\sqrt N}$. For each fixed $A>0$ and
$\epsilon=N^{-A}$ there are at least a positive constant times
$\log N/\log\log N$ such starts. At $N=3^j$ the same starts can be
required to pass both tests on both [literal heads](#literal-heads).
These are lower thresholds. The distance may overshoot $\theta$.

The nearest predecessor [CC-76](../../phase86/Logarithm/Moving.md)
used the [finite return map](../../phase86/Logarithm/Literal.md)
and allowed two runs at every depth. Its open upper endpoint
$\log_{36}2$ doubles with the same arithmetic input. The polynomial
count has the same order as before. For $1/3\le y_n\le1/2$, symmetry
and $1\le3y_n\le3/2$ give $\|3\cdot2^nx\|=3y_n-1$ exactly.
Thus the two tests describe a single event at these levels.
In particular $c_3=106/257$ forces $61/257$ at the triple.

## Uniform waiting theorem

Fix a real $x$, a real $\nu>2$ and a positive integer $Q_0$ such that

~~~math
|x-P/Q|>Q^{-\nu}
~~~

for all integers $P$ and all integers $Q\ge Q_0$, including unreduced
representations. Set $p_*=\lceil\log_2 Q_0\rceil$,
$D=3\nu+1$ and $C_\nu=D(\nu-1)/(\nu(\nu-2))$.
For every integer $r\ge0$ and integers $p_*\le p\le t$, if
$y_n<c_r$ throughout $p\le n\le t$, then

~~~math
t+1<\nu^{r+2}(p+C_\nu).
~~~

In fact the terminal singleton gives the stronger
$t+1<\nu^{r+1}(p+C_\nu)$. For $\nu=6$, $C_6=95/24<4$.
In particular the requested $6^{r+2}(p+4)$ replaces
$36^{r+1}(p+4)$, saving a factor $6^r$ even before that final step.

### Heights and the return

Use $F_b(w)=b\min(w,1-w)$, $a_b=b/(b+1)$, $d_b=(b-1)/(b+1)$
for integers $b\ge2$. Define the ceiling at remaining depth $k$ by

~~~math
h_b(0)=a_b,\qquad
h_b(k+1)=1-\frac1{2b}+\frac{d_b}{b}
\left(h_{b^2}(k)-\frac12\right).
~~~

The heights increase strictly. The first step uses
$1-1/(2b)>a_b$ and $h_{b^2}(0)>1/2$, and each further difference
is a positive multiple of the preceding difference at slope $b^2$.
Substitution of 1 for the smaller-depth height gives the strict
upper bound $1-1/(b(b+1))$ at positive depth, by induction.
Also

~~~math
2h_b(k)-1=(b-1)\left(1-
\frac{\prod_{j=0}^{k-1}(1-b^{-2^j})}{1+b^{-2^k}}\right).
~~~

At zero this is $d_b$. In the recurrence for $2h_b(k+1)-1$,
substitute the formula at $b^2,k$ into
$(b-1)/b+(d_b/b)(2h_{b^2}(k)-1)$. The product acquires the
factor $1-1/b$, proving the identity. Hence $h_2(r)=2c_r$.
Doubling and folding gives $2y_{n+1}=F_2(2y_n)$.

Take a nonempty finite trajectory below $h=h_b(k)$ in $[0,1]$.
Read its maximal initial run on the left ($w<1/2$), possibly empty,
then its maximal run on the right ($w\ge1/2$). Stop if exhausted,
including when there was only a left run. A midpoint can only be
last since its image is $b/2\ge1$. At $k=0$ every right sample must
be last, since $w<a_b$ gives $b(1-w)>a_b$. Equality at the ceiling
is excluded throughout. For example $x=3/17$ has distances cycling
through $3,6,5,7$ divided by 17, attaining $c_2=7/17$.

Otherwise $k>0$ and the first unconsumed sample $w_0$ is left,
immediately after a right sample. Put $\ell=b(1-h)$. Then

~~~math
\frac1{b+1}<\ell<w_0<\frac12.
~~~

Retain $w_0$ and every second sample thereafter. Every retained $w$
lies in $(\ell,a_b]$. Indeed if its successor exists, then
$F_b(w)\ge a_b$ since both $w$ and $1-w$ are at least $1/(b+1)$.
This successor is below $h$, so its own successor, if present,
lies in $(\ell,a_b]$. This also covers an unpaired last step.

Set $T_b(w)=(b-(b+1)w)/(b-1)=1/2+(1/2-w)/d_b$.
It sends $a_b$ to zero and $\ell$ to $h_{b^2}(k-1)$ by the
recurrence, reversing the inequalities. Thus the transformed
samples are in $[0,h_{b^2}(k-1))$. For consecutive retained samples
the second is $b-b^2\min(w,1-w)$, and

~~~math
T_b(b-b^2\min(w,1-w))
=b^2\frac{(b+1)\min(w,1-w)-1}{b-1}
=F_{b^2}(T_b(w)).
~~~

Crucially the first retained sample is **the return itself**.
Thus $T_b(w_0)>1/2$ even for a singleton. Each descended trajectory
starts on the right. There is just one possible initial left run
overall and at most one charged right run per depth.

### A symbolic control attaining the run count

The bound $r+2$ on **nonempty runs** is attained for every $r$.
At depth $r$ start with any singleton strictly between $1/2$ and
$a_{2^s}$. Lift a child trajectory starting strictly right to its
parent of slope $b$ by applying $T_b^{-1}(z)=a_b-d_bz$ to each entry,
giving $w_0,w_1,\ldots$ in $(\ell,a_b]$ with $w_0<1/2$.
Prepend $1-w_0/b$ and insert $1-w_{j+1}/b$ between each successive
pair $w_j,w_{j+1}$. All inserted entries are in $[a_b,h)$ and map
to their following entries. The displayed algebraic identity and
injectivity of $T_b$ give $F_b(w_j)=1-w_{j+1}/b$ for each pair.
The parent starts strictly right, returns at its second entry and
has twice the child length. After $r$ lifts the length is $s$.
Prepend half the initial value at slope 2 to add one left sample.
This gives all $r+2$ runs, each a singleton, on an actual finite
binary trajectory by taking $x$ equal to half its first coordinate.
It proves no optimality for the *length* of a wait under arithmetic
restrictions.

### From a branch run to a rational approximation

At depth $i$ the original times have spacing $u=2^i$ and $b=2^u$.
Let a run have $m\ge2$ samples starting at time $v$. Its branch
fixes $f=0$ or $f=a_b$. Each of the first $m-1$ steps multiplies
the absolute displacement from $f$ by $b$. The last displacement
is at most one, so the first is at most $2^{-u(m-1)}$.
Replace the first coordinate by $f$ and undo all earlier changes.
Each inverse $T_B^{-1}$ contracts by $d_B$ and sends a number with
denominator dividing $q$ to one with denominator dividing $(B+1)q$.
Starting from a divisor of $b+1$ and iterating backwards, the
resulting centre for $2y_v$ has denominator dividing

~~~math
\prod_{j=0}^i(2^{2^j}+1)=2^{2u}-1
~~~

by repeated difference of squares. Write $2^v x=L\pm y_v$ with
$L$ a nearest integer. Substituting half the centre for $y_v$ with
the same sign and dividing by $2^v$ gives an integer $P$ with

~~~math
Q=2^{v+1}(2^{2u}-1),\qquad
|x-P/Q|\le 2^{-v-1-u(m-1)}\le 2^{-v-u(m-1)}.
~~~

Since $Q\ge2^p\ge Q_0$ at **every** depth and $Q<2^{v+1+2u}$,
comparison with the strict arithmetic lower bound yields

~~~math
v+um<\nu v+(2\nu+1)u+\nu\le\nu v+Du.
~~~

For $m=0,1$ the same final strict inequality holds directly because
$v\ge0$, $u\ge1$ and $D>1$. An empty run advances no time.
A theorem restricted to a fixed finite set of denominator primes
would require additional justification here as $u$ grows.

### Charging the next time

Each string contains **all** samples in its progression up through
$t$. At descent we keep the first unconsumed time $v+um$ and then
take every second sample. This preserves the assertion by induction.
If instead the run is terminal, $t$ is at most $u-1$ past its last
sample, so $t+1\le v+um$. This convention covers an odd terminal gap.

Use real upper bounds for next times, beginning after the only
possible initial left run. Set

~~~math
v_0=\nu p+D,\qquad v_{i+1}=\nu v_i+D2^i\quad(0\le i\le r).
~~~

The run inequalities give $t+1\le v_{r+1}$, padding after early
termination by the same increasing bounds. If the left run used
all samples then $t+1\le v_0$ already. For $0\le j\le r+1$,

~~~math
v_j=\nu^{j+1}\left(p+\frac D\nu+
\frac D{\nu^2}\sum_{i=0}^{j-1}(2/\nu)^i\right)
=\nu^{j+1}(p+C_\nu)-\frac{D2^j}{\nu-2}.
~~~

This gives the stated strict estimate at $j=r+1$. Moreover, if
reached, depth $r$ has at most one right sample and no further return.
Hence $t+1\le v_r+2^r$ even at $r=0$ and after early termination.
Since $D/(\nu-2)>1$, the formula at $j=r$ proves the stronger
estimate. No substitution $\nu=2$ is justified.

## Deadlines and counting

Set $q=2^{-s}\le1/2$. The infinite product defining $\theta$
is positive by summability of the losses (each sufficiently late
tail is bounded below by one minus their sum). For the tail starting
with $1-q$, the product is at most $1-q$ and at least
$1-q-q^2/(1-q^2)$ by summing over all positive even powers after
the first term. Thus

~~~math
0<\theta-c_r
=\frac{P_r}4\left(\frac1{1+q}-\prod_{j\ge0}(1-q^{2^j})\right)
\le\frac14\left(\frac{q^2}{1+q}+\frac{q^2}{1-q^2}\right)<2^{-2s}.
~~~

For $0<\epsilon\le1$ choose the least power of two
$s\ge1+\log_2(1/\epsilon)$. Then $\theta-c_r<\epsilon^2/4\le\epsilon/4$.
Use even the larger waiting factor $R=\nu^{r+2}=\nu^2s^{\log_2\nu}$.
Start at a fixed integer $p_0\ge\max(1,p_*,C_\nu)$ and take
$p_{j+1}=\lceil3Rp_j\rceil$. A quiet half-open window
$[p_j,p_{j+1})$ would imply $p_{j+1}<R(p_j+C_\nu)\le2Rp_j$,
impossible. Freeze the depth for the entire count at a given $N$.
As $p_{j+1}\le4Rp_j$, at least

~~~math
\left\lfloor\frac{\log(N/p_0)}{\log(4R)}\right\rfloor
~~~

disjoint windows end by $N\ge p_0$. Discard any incomplete last
window. Each full window gives a start with $y_n\ge c_r\ge c_0=1/3$,
so the triple identity applies.

For fixed $r$ this gives $\gg\log N$ hits at $c_r$. For
$\epsilon=N^{-A}$, $s<2(1+A\log_2 N)$ makes the denominator
$O_{A,\nu}(\log\log N)$, giving the stated lower count.
For $\epsilon=2^{-N^\delta}$, $s<2(1+N^\delta)$ gives
$R=O_\nu(N^{\delta\log_2\nu})=o(N)$ if $0<\delta<\log_\nu 2$,
so even the rounded first deadline fits eventually. This argument
does not cover the endpoint using that $\nu$.

## Arithmetic for ln 2

**Elementary input, paper proof.** Here is a derivation of $\nu=6$
using the [earlier integral](../../phase86/Logarithm/Literal.md)
with an elementary least-common-multiple bound. Put
$L_m=\mathrm{lcm}(1,\ldots,m)$, $L_0=1$. For $m\ge1$ write

~~~math
B_m=\frac{m!\lfloor m/30\rfloor!}
{\lfloor m/2\rfloor!\lfloor m/3\rfloor!\lfloor m/5\rfloor!}.
~~~

In the factorial valuation sum for any prime, the contribution
at power $d$ of that prime is, for $a=\lfloor m/d\rfloor$,

~~~math
a+\lfloor a/30\rfloor-\lfloor a/2\rfloor
-\lfloor a/3\rfloor-\lfloor a/5\rfloor.
~~~

It is periodic modulo 30 and nonnegative, since on $0\le a<30$
the three subtracted floors sum to at most $29a/30$.
It is at least one for $1\le a\le5$. Hence
$L_m$ divides $B_m L_{\lfloor m/6\rfloor}$, counting each prime
power up through $m$ once. Comparing the sum of logarithms with
the integral of $\log t$ gives $\log(m!)=m\log m-m+O(\log(m+1))$.
Consequently $\log B_m=\lambda m+O(\log(m+1))$ with
$30\lambda=\log(2^{15}3^{10}5^6/30)$. Iterating the divisibility
for $O(\log(m+1))$ steps gives

~~~math
\log L_m\le\frac65\lambda m+O(\log^2(m+1)).
~~~

Since $2^{15}3^{10}5^6/30<(31/10)^{25}$, eventually
$L_m<(31/10)^m$.

For a large integer $Q$ take $m=\lceil(8/7)\log_2 Q\rceil$ and set

~~~math
I_m=\int_1^2(3-z-2/z)^m\,\frac{dz}{z}=A\ln 2+B/L_m.
~~~

Here $A,B$ are integers. The constant Laurent coefficient $A$
has absolute value at most $6^m$ by the sum of absolute coefficients.
For an exponent $-i<0$ the coefficient contains $2^i$, clearing
the endpoint denominator, and integration of either nonconstant
power leaves at most a divisor of $L_m$ in the denominator.
The kernel $(z-1)(2-z)/z$ is nonnegative and attains its maximum
$3-2\sqrt2<172/1000$ at $\sqrt2$. It exceeds $1/6$ on a fixed
subinterval. Thus $I_m\gg6^{-m}$ and $0<QL_m I_m<1/2$ eventually,
since $Q\le2^{7m/8}$ and
$2^7((31/10)(172/1000))^8<1$.

The distance of $QL_m I_m$ to the integer $L_m AP+QB$ is at
least $QL_m I_m$. Cancelling $QL_m$ yields
$6^m|\ln 2-P/Q|\ge I_m$ for every integer $P$. Therefore the error
is $\gg36^{-m}>Q^{-6}$ for all sufficiently large $Q$, with the
fixed implicit constant absorbed because $36^8<2^{42}$.
This argument needs no outside irrationality measure.

**External input, published.** R. Marcovecchio,
[The Rhin–Viola method for log 2, Acta Arith. 139 (2009), p. 147,
Theorem 1.1, equation (1)](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1)
gives $\mu(\ln 2)<3.57455391$. The preceding definition quantifies
over all integer numerators and all sufficiently large integer
denominators for each positive exponent excess. Take the excess
$3.57455391-\mu(\ln 2)>0$. This gives exactly the required strict
inequality with $\nu=3.57455391$. Even a reduced-denominator version
would suffice for irrational $x$, since large reduced denominators
give the bound by monotonicity and the finitely many smaller
denominators give positive minimum distance separately.
As $2<\nu<4$, $\delta=1/2$ lies strictly in the allowed range.
No numerical onset is inferred.

## Literal heads

For $N=3^j$ with integer $j\ge1$ take the
[frozen cuts](../../phase86/Logarithm/Interface.md)
$M=N+2\lfloor N/24\rfloor$ (odd) and $U=\lceil M\log_2 3\rceil$.
The two heads are

~~~math
X=\sum_{i=1}^U\frac1{i2^i},\qquad
Y=\sum_{i=0}^{(M-1)/2}\frac{2}{(2i+1)3^{2i+1}}.
~~~

Their infinite sums equal $x=\ln 2$ by integrating the geometric
series for $1/(1-z)$ up to $1/2$ and $2/(1-z^2)$ up to $1/3$,
respectively, starting at zero. Bounding the denominators in the
tails by their first omitted indices and summing the geometric factors,

~~~math
0<x-X<\frac{2^{-U}}{U+1},\qquad
0<x-Y<\frac{3^{-M}}{4(M+2)}.
~~~

For $H=X,Y$, $k=1,3$ and $0\le n<N$, the signed error
$k2^n(H-x)$ is negative with magnitude below $3(2/3)^N/M$,
using $U\ge M\ge N$ and $2^{-U}\le3^{-M}$. This is below
$\epsilon/2$ eventually in both regimes since $\delta<1$.
Nearest-integer distance is 1-Lipschitz, including across folds.
At each selected start the true pair exceeds
$\theta-\epsilon/4$ and $3\theta-1-3\epsilon/4$ respectively,
so both heads simultaneously pass the two original inequalities.

## Scope and finite replay

The argument improves guaranteed accuracy. It proves neither
a crossing at $\theta$ nor positive lower density, normality,
or recurrence of any particular ternary digit. The separate [frequency proof](Frequency.md) obtains a count growing faster than $\log N$ at the fixed $106/257$ for $\ln 2$ by bounding the total length of exceptional runs. Even the improved published
exponent alone cannot force this for the whole class.

Indeed for the [GF-28](../../../docs/results.md#gf-28) control
$x=\sum_{j\ge0}2^{-2^j}$ the next one is one place ahead at
$n=2^j-1$, where the distance tends to $1/2$. At other late starts
the fractional part is at most $1/4+o(1)$ by the diverging gaps.
Thus for each $1/3<c<1/2$ there are exactly $\log_2 N+O_c(1)$
hits at level $c$ below $N$. For the least power of two $D'$ with
$2^{D'}>4Q$, truncating through position $D'$ gives an odd numerator
over $2^{D'}$, hence separation at least $1/(Q2^{D'})$ from $P/Q$.
The tail is at most $2\cdot 2^{-2D'}<1/(2Q2^{D'})$, and
$2^{D'}\le(4Q)^2$ by minimality. This gives error greater than
$1/(32Q^3)$, enough for either exponent. GF-28 records the stronger
bad-approximability property. No sharpness for moving targets follows.

**Finite certificate.** [checker.py](checker.py) uses exact rational
arithmetic. For $r=1,\ldots,5$ it takes all initial folded values
$a/q$ for $0\le a\le q$ and $q=257,509,1024$, stopping before the
first forbidden sample or at 60 samples. It audits the 7,343 nonempty
prefixes, including actual indices and unfolded approximations.
The designs use the singleton $a_{2^s}-1/(8\cdot2^s)$ with and
without a leading left run through depth five. Further tests cover
endpoints, the terminal gap, integral constants and rounded deadlines.
From this directory compare with [expected.txt](expected.txt) using

~~~sh
python3 -I -B checker.py > normal.txt && cmp normal.txt expected.txt
python3 -I -B -O checker.py > optimized.txt && cmp optimized.txt expected.txt
~~~

These checks are finite. The general conclusions rest on the paper
proof. Cross-model review is not independent human peer review.
