# Phase 82 B · Normality on the affine space of a partition

**Theorem (B0, Paper proof).** Fix a countable real field $F$ containing
$\ell=\ln 2$, a compact set $C\subset\mathbb R$ of upper box dimension zero,
and any schedule (S) below. Use the [LS-29 permutation law](../../phase81/Partitions/README.md#1-definitions-and-quantifier-order).
With probability one, the following holds simultaneously. Choose **after seeing the partition**
any $d,H\ge1$ integral and any sequence of integer columns $v_i\in[-H,H]^d$.
For labels $i\ge0$ put

~~~math
a_m=\frac{2}{m3^m},\qquad W_i=\sum_{\lambda(m)=i}a_m,\qquad
X=\sum_i v_i W_i,\qquad V=\mathrm{span}_{\mathbb R}\{v_i-v_0:i\ge0\},
\qquad A=\ell v_0+V .
~~~

Here and below slot indices $m$ are positive odd integers. The odd log series
sums to $\ell$ by subtracting the two log series at $\pm1/3$.
Thus the sums converge absolutely and $X\in A$. For **every**
$P\in F[x_1,\ldots,x_d]$ nonconstant on $A$ and every $y\in C_0=C\cup\{0\}$,
**$y+P(X)$ is absolutely normal**. All values inside $P$ are actual reals.
Normality means uniform distribution of the fractional parts of $b^n(y+P(X))$
for every integer $b\ge2$, equivalently the usual block frequencies by testing
base-$b$ intervals. Section 6 gives the joint and rational versions.
Section 7 gives a separate net argument extending $F$ to $F(C)$ under the
same schedule.

The proof starts with regular points and derives algebraic independence in
affine coordinates by descent. It uses neither A3 nor C. Compared with
[LS-29 Theorem 5.1 and Corollary 5.2](../../phase81/Partitions/README.md#5-b4b-the-reduction-theorem)
the pattern may enter a nonlinear function before the background is added.
The law and hence the density-zero class counts are unchanged. The
[LS-28 §3](../../phase81/Selector/README.md#3-common-moving-block-lemma)
mesh is rebuilt below for real projections. **Open here** are transfer
to (S′), the all-thin problem and normality of $\ell$. No priority claim
or benchmark change is intended.

## 1. The law and the regular-point test (Paper proof)

For $r\ge1$ take $N=3^r$ and fix internal nets of $C_0$ of radius $3^{-4N}$
and minimum size $\exp H_r$. Thus $H_r=o(N)$ by upper box dimension zero
(use half the radius for external covers). Take nondecreasing positive
integers $K=K_r$ satisfying

~~~math
K\to\infty,\qquad K\le r/4\ \text{eventually},\qquad
K(H_r+\log N+1)=o(N). \tag{S}
~~~

Such schedules exist by taking the integer part of the tail infimum of
$\min(r/4,\sqrt{N/(H_r+\log N+1)})$, raised to at least 1.
Set $w=\max(1,\lfloor K/3\rfloor)$, $q_0=\lfloor N/w\rfloor$,
$s_0=N-q_0w$, $E=3N-2s_0$. Split $N,N+2,\ldots,3N-2$ into
$q_0$ consecutive full blocks of $w$ slots followed by $s_0$ slots
starting at $E$. In each full block independently permute labels
$0,\ldots,w-1$ uniformly, once for all observations and bases.
Assign the remainder labels $0,\ldots,s_0-1$ in order, even if the entire
shell is a remainder. Set $\lambda(1)=0$. Every fixed label eventually
occurs once in every full block. All labels through this shell are below
$w$ by monotonicity, including early oversized widths.

Fix $b\ge2$, $h\in\mathbb Z\setminus\{0\}$, write $e(t)=\exp(2\pi it)$,
$\alpha=\log_3 b>1/2$, and take integers $n\ge0$ with $N\le x=\alpha n<3N$.
Define

~~~math
B_n=2\lfloor(x-r)/2\rfloor,\quad \theta_n=x-r-B_n\in[0,2),\quad
l_n=B_n-2K,\quad u_n=B_n+K.
~~~

Retain $l_n\ge N$ and $u_n<E$. This consecutive range costs at most
$O_b(r+K+w+1)$ omitted starts **in any prefix**, since omitted starts
have $x<N+r+2K+2$ or $x\ge3N-2s_0-K$. Work on late shells with $K\ge3$
and $w>\max(u,v)$ for any fixed witness labels $u,v$. In slot coordinates
the $K$ odds in $(l_n,B_n]$ start at $a=(l_n+1-N)/2$. The first multiple
of $w$ at least $a$ lies at most $w-1$ slots later, so the block $J_n$
starting there fits since $2w-1\le K$. Its indices $m=B_n-(2i+1)$
give a reversed interval $I_n$ of $w$ consecutive integers in $[0,K)$.
Let $\mathcal F_t$ reveal entire permutations beginning at or before $t$.
Then $J_n$ is fresh at $l_n$ and included by $u_n$.

**Regular-point assertion B1.** For fixed $d,H,P,b,h,u,v$ and rational
$\eta>0$, the averages through $0\le n<M$ of $e(hb^n(y+P(X)))$ tend
to zero uniformly in $y\in C_0$ and in sequences satisfying

~~~math
|\nabla P(X)\cdot(v_u-v_v)|\ge\eta . \tag{1}
~~~

This is an implication on a common event constructed in §5. The premise
can depend on the entire future. No probability is taken conditional on (1).

## 2. Exact intercept and frozen slope (B2, Paper proof)

Write $X_t=\sum_{m\le t}a_m v_{\lambda(m)}$, $R=X_{N-1}$, $L=X_{l_n}$
and $D=X_{u_n}-L$ (the increment $\Delta_n$). First test single-label
indicator coordinates. For a square the fresh coefficient is $2R_i$,
and the error after subtracting $L_i^2+2R_iD_i$ is
$2(L_i-R_i)D_i+D_i^2$. At $R_i=0$ this coefficient gives no cancellation,
even if the square increment is positive. For $x_i x_j$ the two coefficients
are $R_j,R_i$ and the error is
$(L_i-R_i)D_j+(L_j-R_j)D_i+D_iD_j$. For $z(\ell-z)$, using one union
coordinate, the slope is $\ell-2R$ and the error is
$-2(L-R)D-D^2$. The slope changes sign at $\ell/2$ and vanishes there.
Indeed the index 1 alone decides the side for a true union, since
$2/3>\ell/2$. In Euclidean norm on the box $[-H\ell,H\ell]^d$,
gradient and Hessian operator bounds for the three tests are respectively
$(2H\ell,2)$, $(\sqrt2 H\ell,1)$ for distinct coordinates, and
$((1+2H)\ell,2)$.

Generally take $G,T$ bounding gradient norm and Hessian operator norm
there. For $P=\sum c_\nu x^\nu$, one may sum
$|c_\nu| k U^{k-1}$ and $|c_\nu| k(k-1) U^{k-2}$ respectively over degrees
$k=|\nu|\ge1,2$, with $U=\max(1,H\ell)$, by bounding the sums of
absolute entries. The box contains every partial sum and all joining
segments. Integrating the derivative on $L+tD$, $0\le t\le1$, gives

~~~math
P(X_{u_n})=P(L)+\nabla P(R)\cdot D+E_n,\qquad
|E_n|\le T(\|L-R\|+\|D\|/2)\|D\|.
~~~

Put $B=H\sqrt d$. The scalar tail after $t$ is at most $3^{-t}/(t+1)$
by summing over all integers. Hence
$\|L-R\|+\|D\|\le 3B3^{-N}/N$, also bounding $\|X-R\|$.
Since $3^{x-l_n}=N3^{\theta_n}9^K$ and $3^{x-u_n}=N3^{\theta_n-K}$,

~~~math
b^n\|D\|\le9B9^K,\quad b^n|E_n|\le27TB^2 3^{-N}9^K/N,\quad
b^n|P(X)-P(X_{u_n})|\le9GB3^{-K}.
~~~

These last two errors vanish since $9^K\le\sqrt N$ eventually. Multiply
by $2\pi|h|$ for phases. Under (1), the frozen projection has magnitude
at least $\eta/2$ eventually, uniformly, since its change is at most
$2BT\|X-R\|$.

The intercept $P(L)$ is known at the lower cut. Replacing it by $P(R)$
would discard increments from the start of the shell. For example take
all columns 1 and $P(t)=t^2$. For $x$ near $2N$ the scaled difference
is at least $3^x(4/3)a_N$, which grows exponentially. Even a regular
example uses the indicator of label 0, whose first current slot is at
most $N+2w-2$, giving the same bound with $a_{N+2w-2}$. Large size
alone gives no phase control. In the linear term only, increments from
a block straddling $l_n$ are already revealed and join the known phase.

## 3. Real-frequency moving blocks (B3, deterministic Paper proof)

For every fixed $\delta>0$ and $C_*\ge1$ we have, on retained starts,

~~~math
M_n(\xi)=\frac1w\sum_{m\in J_n}e(\xi b^n a_m),\qquad
\sup_{|\xi|\ge\delta,\ |\xi|9^K\le C_*\sqrt N}
\sum_n |M_n(\xi)|\ll_{b,\delta,C_*} NK^{-1/8}. \tag{2}
~~~

Read this as a bound for every allowed frequency when the range is
nonempty. Taking $C_*=\max(1,D_*)$ includes the entire fixed range
$\delta\le|\xi|\le D_*$ eventually (once $9^K\le\sqrt N$). Taking $C_*=1$ permits the requested growing
range. The frequency is fixed **across the sum**.

Put $v=x/N$ locally in this section and $t_n=3^{\theta_n}/v$.
Since $3^{x-m}=3N3^{\theta_n}9^i$, replacing $1/m$ by $1/x$ gives
$e(6\xi9^i t_n)$. Using $|x-m|\le r+2K+2$ and $x,m\ge N$, the mean error
is at most

~~~math
\frac{108\pi|\xi|(r+2K+2)}{wN}\sum_{i<K,\ i\ge0}9^i .
~~~

Fix any integer interval $I\subset[0,K)$, allowing the empty interval.
Write $p(s)=\sum_{i\in I}e(6\cdot9^i s)$. Distinct integer frequencies
give $\int_0^1|p|^2=|I|\le K$, and $|p'|\le12\pi(9^K-1)/8$.
On any subinterval of $[1/3,9]$, change variables $s=\xi t$, reversing
the bounds for negative $\xi$. There are at most $9|\xi|$ complete
periods and at most two incomplete pieces each bounded in integral by
$K$. Thus the integral of $|p(\xi t)|^2$ in $t$ is at most
$(9+2/|\xi|)K$. This is where separation from zero enters.

Put $Q=\lfloor\sqrt N\rfloor$. Binning the $Q+1$ fractional parts of
$j\alpha/2$, $0\le j\le Q$, into $Q$ equal bins gives $1\le q\le Q$
and $a'\in\mathbb Z$ with $|q\alpha-2a'|\le2/Q$. On $n=z+qk$,
$0\le z<q$, define the spacing and constants

~~~math
\Delta=\alpha q/N,\qquad A'=(\alpha-2a'/q)N/\alpha,\qquad
c=2a'z/q-r,\qquad \Delta(1+|A'|)\le(\alpha+4)/\sqrt N .
~~~

Then $c+A'v=x-r-2a'k$. On $[1,3]$ reduce $c+A'v$ to $\theta(v)\in[0,2)$
modulo 2, and put $T(v)=3^{\theta(v)}/v$, $G(v)=|p(\xi T(v))|^2$.
This interpolates the samples exactly. There are at most $|A'|+2$
resets including endpoints if $A'\ne0$, and none otherwise. Between
resets $1/3\le T\le9$, $T'=Tg$ where $g=A'\log 3-1/v$ and
$g'=1/v^2\ge1/9$.

* For $|A'|\ge2$, $|g|\ge |A'|/2$. Substituting $T$ bounds each
  piece's integral by $6(9+2/\delta)K/|A'|$, hence $O_\delta(K)$ in total.
* Otherwise $|g|<K^{-1/2}$ occupies length at most $18K^{-1/2}$
  charged at height $K^2$. The remaining bounded number of monotone
  pieces have $|T'|\ge K^{-1/2}/3$. Thus even with a stationary point
  the integral is $O_\delta(K^{3/2})$.

The smooth derivative of $G$ is $O(|\xi|K9^K(1+|A'|))$. Add $2K^2$
per reset to total variation, covering exact mesh hits from either side.
The error between $\Delta\sum G$ on this residue and the integral is
at most $\Delta$ times total variation plus $3\Delta K^2$, by charging
oscillation on each interval between samples and covering the two gaps
and last sample separately. An empty mesh costs at most $\Delta K^2$.
Since $K\le9^K$ and $|\xi|\ge\delta$, the error is
$O_{b,\delta}(|\xi|K9^K/\sqrt N)$. Summing using $q/\Delta=N/\alpha$ gives

~~~math
\sum_{N\le\alpha n<3N}|p(\xi t_n)|^2
\ll_{b,\delta} N(K^{3/2}+|\xi|K9^K/\sqrt N).
~~~

Round both endpoints of the half-open $I_n$ down to the grid
$\lfloor jK/J\rfloor$, $0\le j\le J$. Even collapse to an empty interval
changes at most $2\lceil K/J\rceil$ terms. The maximum squared rounded
sum is bounded by the sum of squares for at most $(J+1)^2$ fixed intervals.
Cauchy–Schwarz over at most $4N+1$ starts, with $w\ge K/5$, gives

~~~math
\frac1N\sum_n|M_n(\xi)|\ll_{b,\delta}
\frac{|\xi|(r+2K+2)9^K}{wN}+\frac1J+\frac1K+
(J+1)\left(K^{-1/4}+\sqrt{\frac{|\xi|9^K}{K\sqrt N}}\right).
~~~

Taking $J=\lceil K^{1/8}\rceil$ proves (2), as $r/\sqrt N$ decays
exponentially. This proof permits varying the complete block with the
start. It supplies no bound of this order for the sum of pointwise
suprema over a growing frequency range.

## 4. Sampling with a frozen real projection (B3, Paper proof)

For a deterministic restriction of the columns to $[0,w)$ and fixed $y'$
let $Z_n=e(hb^n(y'+P(X_{u_n})))$ and
$A_n=\mathbb E(Z_n\mid\mathcal F_{l_n})$. Take the version given on
every past by finite averaging of all fresh permutations through $u_n$.
This is well-defined because all active labels are below $w$. Write
$g=\nabla P(R)$, common to the shell and known at every retained lower cut.
By §2 the error in $A_n$ from using $P(L)+g\cdot D$ is uniformly
$O_{P,d,H,h}(3^{-N}9^K)$, even on completions failing (1).
After this replacement the phase factors into a known unit and independent
block factors. A block cut at the top contributes only its slots up to
$u_n$ and its mean has modulus at most one. The whole $J_n$ contributes
the factor with turns $h b^n a_m\,g\cdot v_{\lambda(m)}$.

Suppose the frozen pair gap is at least $\eta/2$. Choose a most frequent
**column** $c$ among the $w$ labels, breaking ties lexicographically.
Its multiplicity $f$ is at least $w/(2H+1)^d$. By the triangle inequality
at least one $i_*\in\{u,v\}$ satisfies $|g\cdot(v_{i_*}-c)|\ge\eta/4$.
Take the first passing label. These choices use the fixed restriction and
the past only, preceding any exposure of the fresh permutation.

As in [LS-29 §3](../../phase81/Partitions/README.md#3-b4a-the-finite-sampling-lemma),
expose positions of labels outside the $f$ copies of $c$ and $i_*$.
The remaining $s=f+1$ positions form a uniform subset $S$, since each
subset admits $(w-s)!$ exposed injections with $s!$ completions each.
The exceptional label is now uniform on $S$. Assigning the baseline
$c$ throughout $S$ contributes a known unit along with the exposed
positions. The auxiliary conditional mean is this unit times
$s^{-1}\sum_{m\in S}z_m$, where

~~~math
z_m=e(\xi b^n a_m),\qquad \xi=h\,g\cdot(v_{i_*}-c),\qquad
\mu=w^{-1}\sum_{m\in J_n}z_m=M_n(\xi).
~~~

Average the complex conditional mean back over exposures before bounding
the modulus. By Cauchy–Schwarz its squared modulus is at most

~~~math
\mathbb E_S\left|\frac1s\sum_{m\in S}z_m\right|^2
=|\mu|^2+\frac{w-s}{s(w-1)}(1-|\mu|^2)\le|\mu|^2+1/s.
~~~

Indeed diagonal and distinct ordered pairs have inclusion probabilities
$s/w$ and $s(s-1)/(w(w-1))$. This covers $s=w$ and gives a modulus
loss at most $(2H+1)^{d/2}/\sqrt w$. The estimate need not hold for a
particular exposed subset.

On any path passing (1), eventually bound the remaining $|M_n|$ by the
maximum over $a\in[-2H,2H]^d\cap\mathbb Z^d$ with $|g\cdot a|\ge\eta/4$,
at frequencies $h g\cdot a$. The list is common to the shell, of size
at most $(4H+1)^d$, and the absolute frequencies lie between
$|h|\eta/4$ and $2|h|BG$. Sum the maximum by summing the nonnegative
bounds over that list and apply (2) once per entry. This proves
$\sum_{\rm retained}|A_n|=o(N)$ uniformly on the stratum, including
the sampling and linearization costs. There is no observation-dependent
choice of the slope in (2).

## 5. Concentration and passage to the limit (B4, Paper proof)

Use the **actual** $Z_n$ of §4, with $y'$ a deterministic net point,
for every deterministic restriction, including those failing all
separation tests. The differences $Z_n-A_n$ are bounded by 2, measurable
at $\mathcal F_{u_n}$ and centered at $\mathcal F_{l_n}$. On progressions
of step $8K$, the increase of $B_n$ is at least $8K\alpha-2\ge3K$
eventually. Thus $u_n\le l_{n+8K}$. The tower property gives martingale
partial sums at the successive upper fields, starting at zero at the first
lower field. No independence between progressions is needed.

If some retained shell prefix has modulus exceeding $\varepsilon N$ for
the centered sum, one progression prefix exceeds $\varepsilon N/(8K)$
and one signed real or imaginary component exceeds
$\varepsilon N/(8\sqrt2 K)$. Each progression has at most
$(4N+1)/(8K)+1\le N/K$ terms eventually. **External input**,
[Zhao, MIT 18.226 (Fall 2022), Theorem 9.2.8, PDF p. 4](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=4),
bounds the one-sided real tail at $t>0$ by $\exp(-t^2/(2\sum c_i^2))$
with absolute increment bounds $c_i=2$. Each nonempty progression
prefix has a unique last observation. Union over these endpoints, four
signs/components, net points and restrictions gives shell failure probability

~~~math
\le 4(4N+1)\exp\left(H_r+dw\log(2H+1)-\frac{\varepsilon^2 N}{1024K}\right).
~~~

No slope net or future gate enters. Since $Kw=O(r^2)$, (S) makes this
eventually at most $\exp(-\varepsilon^2 N/(2048K))$, summable in $r$.
The probability of any failure after shell $r$ is bounded by the tail of
this series. Intersect the resulting probability-one events over
$d,H,b,h,P$ and rational $\varepsilon>0$, also over witness labels and
rational thresholds if desired. Countability uses the fixed $F$.

Now fix an outcome there. Evaluate the estimates at the restriction of
any chosen infinite sequence. This substitution into a simultaneous
inequality never conditions on adaptive columns. For $y\in C_0$ take
$|y-y'|\le3^{-4N}$. The actual full phase differs from $Z_n(y')$ by
at most $2\pi|h|(3^{-N}+9GB3^{-K})$ by §2 and $b^n<3^{3N}$.
For every shell prefix the modulus of the full sum on (1) is at most

~~~math
O_b(r+K+w+1)+(4N+1)2\pi|h|(3^{-N}+9GB3^{-K})
+\varepsilon N+\sum_{\rm retained}|A_n(y')|.
~~~

By §4 and arbitrary rational $\varepsilon$ this is uniformly $o(N)$.
Charge all observations before the late shells by their fixed count.
If $3^j\le\alpha M<3^{j+1}$ the remaining complete shells and last
partial shell have total scale $\sum_{r\le j}3^r\le3\alpha M/2$.
Dividing by $M$ proves B1. This event works for all integer bases with
one law. Uniformity is for each fixed test and separated stratum.
For example, letting a singleton label be born arbitrarily late makes
its sum arbitrarily small at any given horizon, obstructing unrestricted
uniform decay.

## 6. Degree descent and consequences (B4 and B0, Paper proof)

Work on the event of §5. Fix the columns and write $p=\ell v_0$.
If $k=\dim V=0$, $A$ is a point and there is no nonconstant restriction.
Otherwise choose a matrix $U$ whose $k$ columns are a basis selected from
$v_i-v_0$. A nonsingular row minor gives a rational left inverse $B_0$.
Thus $X=p+Ut$ with $t=B_0(X-p)$, and $P(p+UT)$ is a polynomial over
$F$ in $k$ variables. A nonconstant restriction means precisely a
nonconstant polynomial in these coordinates.

Suppose some nonzero $Q\in F[T_1,\ldots,T_k]$ vanishes at $t$. Take one
of least total degree. Its degree is positive. In characteristic zero some
partial derivative is a nonzero polynomial of smaller degree and so has
nonzero value at $t$. Lift $Q$ to $P_Q(x)=Q(B_0(x-p))$ over $F$.
The derivative of $P_Q$ at $X$ in the corresponding basis direction
$v_i-v_0$ is exactly this partial derivative, by $B_0U=I$. Choose a
positive rational threshold below its modulus. Section 5 applied to
$P_Q$ at $y=0$ would give cancellation even for $b=2,h=1$, whereas
$P_Q(X)=0$ gives every term 1. This contradiction proves algebraic
independence of $t$ over $F$. For full rank it also gives independence
of $X$, since the coordinate change is invertible over $F$. For lower
rank the only polynomial relations are those vanishing identically on
$A$.

Every nonconstant restriction now has a nonzero polynomial partial whose
value at $t$ cannot vanish. The corresponding column gap passes (1) for
some rational threshold, so §5 applies again, now for every $y$.
There is no assumption that the original function was regular. Only the
least-degree relation was forced to be regular before independence was
known. **Conditional cross-check:** if independence in these coordinates
were supplied by A3, the last paragraph alone would suffice. The argument
above has no such dependency.

**Consequences in order.**

1. For distinct labels $i_1,\ldots,i_d$ use columns equal to the corresponding
   unit vectors and zero elsewhere. A spare label supplies the zero vector,
   so $A=\mathbb R^d$. This gives $W_i^2$, $W_iW_j$ and all nonconstant
   polynomials in every such finite tuple.
2. For a nonempty proper label set take indicator columns. Both 0 and 1
   occur, so $A=\mathbb R$. Its sum $z$ gives every nonconstant $P(z)$,
   including $z^2$ and $z(\ell-z)$. The exhaustive pair has affine line
   $x_1+x_2=\ell$. Its product restricts nontrivially, its sum is constant.
3. The general conclusion is the theorem at the start. Repeated coordinates
   kill the difference polynomial. A constant restriction may give a normal
   or a nonnormal value, and the theorem makes no converse claim. In
   particular the all-ones pattern gives no information on $\ell$.
4. For $P_1,\ldots,P_m$ require every combination $\sum_j a_jP_j$ with
   $0\ne a\in\mathbb Z^m$ to be nonconstant on $A$. In each integer base
   the vector $b^n(P_1(X),\ldots,P_m(X))$ is uniformly distributed modulo
   one. Indeed every nonzero integer character has mean tending to zero
   by the scalar theorem at $y=0,h=1$. This is precisely the criterion
   of [Kuipers and Niederreiter, Wiley 1974, Ch. 1 §6, Theorem 6.2, Eq. (6.2), p. 48](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=64)
   (**External input**, also used in dimension one). Starting at $n=0$
   changes no limit. Distinct monomials of positive total degree in the
   independent affine coordinates pass by uniqueness of coefficients,
   for example $t_1,t_1^2,t_1t_2$ when $k\ge2$. Constant terms within
   polynomials are allowed. A standalone constant or repeated observable
   fails the hypothesis. For $(z,\ell-z)$ the equal-coefficient tests are
   exactly the scalar tests for $\ell$ and all other tests pass. Thus joint
   uniformity of this pair in a given base is equivalent on our event to
   normality of $\ell$ in that base.

### 6.1. Rational functions off their poles (B0(5), Paper proof)

Let $f=P/Q$ over $F$, with denominator nonzero as a polynomial on $A$
and restriction nonconstant as a rational function. Independence gives
$Q(X)\ne0$. Some tangent partial of the quotient has nonzero polynomial
numerator after restriction. Indeed over the field of the other variables,
a reduced fraction $a/b$ with zero derivative in one variable satisfies
$a'b=ab'$. For nonzero $a$, coprimality forces $a$ to divide $a'$ and
$b$ to divide $b'$, forcing both constant in that variable by degree and
characteristic zero. Applying this to each variable successively proves
the assertion. Independence makes the nonzero numerator nonzero at $t$.

To justify the regular-point step, localize to $|Q(X)|\ge\rho$ for
rational $\rho>0$. For all inputs use the globally defined function
$f_\rho=P\,g_\rho(Q)$, where $g_\rho(s)=1/s$ for $|s|\ge\rho/2$,
and on the intervening interval take the degree-at-most-five polynomial
matching values and first two derivatives at both ends. The six linear
conditions are invertible since their homogeneous kernel requires two
triple roots. Thus $f_\rho$ is $C^2$ with bounded derivatives on our box,
equals $f$ near the point, and is defined on every completion in §4.
Sections 2–5 use only these bounds and the countability of the test family.
Intersect also over $P,Q,\rho$ before choosing columns. This proves
absolute normality of $y+f(X)$ for every $y\in C_0$, with no uniformity
as the distance to a pole goes to zero. The character argument likewise
works for lists satisfying the rational nonconstancy test.

## 7. Coefficients generated by the background (Paper proof)

There is a stronger version for the **fixed** compact set used in (S).
Replace $F$ in the theorem and §6 by $F(C)$, even if uncountable.
Here is the additional argument needed before descent.

Every finite coefficient list uses finitely many parameters
$\tau\in C_0^j$ ($j\ge 1$, padding parameter-free observables or $C=\varnothing$
with $\tau_1=0\in C_0$) and rational operations over $F$. For any polynomial
over $F(C)$, clearing its common nonzero $F[C]$-coefficient denominator $Q(\tau)$
writes it as $P(x,\tau)/Q(\tau)$; more generally, after descent over $F(C)$,
any rational function $\tilde P(x)/\tilde Q(x)$ over $F(C)$ with $\tilde Q(X)\ne 0$
clears the nonzero $F[C]$-denominators $D_1(\tau),D_2(\tau)$ of the coefficients
of $\tilde P,\tilde Q$ to write as $P(x,\tau)/Q(x,\tau)$ with polynomials $P,Q$
over $F$ and $Q(X,\tau)=\tilde Q(X)D_1(\tau)D_2(\tau)\ne 0$.
There are countably many templates $(j,P,Q,\rho)$, where we use exactly
the regularization of §6.1. On the product of the spatial box and a
closed bounded parameter box containing $C_0^j$, each regularized template
has uniform first and second derivative bounds, including derivatives in
the parameters.

Use product nets for $\tau$ and $y$ in §5. The log cost becomes
$(j+1)H_r+dw\log(2H+1)$, still admissible for each fixed template.
To transfer **centered** phases to arbitrary parameters, the sup norm
change of a truncated phase on all permutations is
$O_{h,\mathrm{template},d,H,C}(3^{3N}3^{-4N})$ by the parameter gradient
bound and $\|\tau-\tau'\|\le\sqrt j\,3^{-4N}$. The finite conditional
average changes by at most the same amount. This transfers concentration
without requiring a net point to pass any derivative or denominator test.
Apply §§2–4 at the **actual** parameters with uniform derivative bounds,
using only their spatial gradients and the same fixed positive threshold.
Intersect over templates and the other countable tests. Thus the regular
assertion holds simultaneously for all polynomials over $F(C)$, which
justifies the same least-degree argument over that field and then the
rational conclusion. There is no countable intersection over its elements.

For a different prescribed compact parameter set the same proof needs
its own nets with log size $H'_r$ satisfying $K H'_r=o(N)$ at this
resolution, for example by choosing the schedule for the union in advance.
Upper box dimension zero alone gives only $H'_r=o(N)$ for an unrelated
schedule. **Open here** is dispensing with such extra control for an
unrelated fixed compact set. Arbitrary fields chosen after the partition
are impossible even if countable. Adjoining $W_0$ would allow the
nonconstant test $x-W_0$ at $x=W_0$. Likewise an adaptive background
could cancel a tested value.

## 8. G3 targets, controls and replay

**Open Lean targets.** These are candidate signatures, without a claim
of elaboration or proof. The first combines the local quadratic remainder
and the slope change in §2. Obtaining its two analytic hypotheses from
the Hessian bound is separate. The second uses scalar projections of the
two labels and the mode. The last records the exact sign for a square.

~~~lean
import Mathlib.Analysis.Normed.Operator.NormedSpace

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

def FrozenTaylorTarget : Prop :=
  ∀ (P : E → ℝ) (g : E → E →L[ℝ] ℝ) (R L D : E) (T : ℝ),
    0 ≤ T →
    |P (L + D) - P L - g L D| ≤ T / 2 * ‖D‖ ^ 2 →
    ‖g L - g R‖ ≤ T * ‖L - R‖ →
    |P (L + D) - P L - g R D| ≤ T * (‖L - R‖ + ‖D‖ / 2) * ‖D‖

def ProjectedLabelTarget : Prop :=
  ∀ (a b c η : ℝ), 0 < η → η / 2 ≤ |a - b| →
    η / 4 ≤ |a - c| ∨ η / 4 ≤ |b - c|

def SquareFreezeTarget : Prop :=
  ∀ (R L D : ℝ),
    (L + D)^2 - L^2 - 2 * R * D = 2 * (L - R) * D + D^2
~~~

**Finite certificate.** [Checker](checker.py) · [inputs](inputs.json) ·
[expected LF output](expected_output.txt). Run from this folder.

~~~sh
python3 -I -B checker.py | cmp - expected_output.txt
python3 -I -B -O checker.py | cmp - expected_output.txt
~~~

The small fixture uses $r=3$, $K=12$, $n=57$, $b=3$, widths $4,4,4,5$
and identity permutations except for the enumerated block. These early
widths test the law and finite identities, outside the eventual size
condition. The lower cut 30 straddles the block starting at 27. The fresh
block is $35,37,39,41$ and the upper cut 66 precedes the remainder at 75.
The first label outside the restriction appears at 89. The checker compares
all prefixes through this change, brackets $\ell$ by the truncated series
and tail, checks both signs and the critical midpoint, and tests the affine
sum and repeated-coordinate difference. A fixed slot and a worst leftover
subset of three equal signs in a balanced six-slot population show why
pointwise exposure cannot replace averaging.

For both signed frequency tests the checker fixes every other permutation,
enumerates all 24 placements and groups them by the auxiliary injection.
It compares formal distributions of rational turns modulo one for the
conditional means and of pair differences for squared moduli. Equality
of these measures implies the required exponential identities by linearity.
The rational slope and integer columns give a genuinely nonintegral
projected gap. The square test separately compares the exact truncated
phase and the linearization with its true lower intercept. Their squared
mean moduli differ by at most four times $\pi$ times the maximum absolute
turn error, since both means have modulus at most one. They need not agree
at this early shell.

Numerical intervals use $16\arctan(1/5)-4\arctan(1/239)=\pi$
(by the tangent addition law with the angle divided by four in the first
quadrant), alternating remainders, symmetry, a rational lower rounding of
the radian argument with unit Lipschitz loss and the order-31 Taylor
polynomial of cosine with remainder at most $x^{32}/32!$. All interval
endpoints are rounded outwards. These finite checks establish no limit.
The read-only engine catalog reported a missing data root and no databases,
so no engine certificate was queried or used.

**Strongest objection and next test.** A restriction chosen after seeing
the permutation need not leave a single fresh slot conditionally uniform.
The proof only computes conditional expectations for deterministic
restrictions, with explicit versions on every history. Its pathwise
substitution depends on the full restriction count and the shell-wide
slope. A useful next test is to reconstruct the two-observation conditional
moment at a chunk's first lower cut, including a later intercept containing
the earlier block. Section 4 alone does not authorize removing that intercept
at the earlier cut. No slower-width conclusion is used here.

Built with AI assistance for [Phase 82 B](../../../docs/phase82-dispatch.md#b--polynomial-and-nonlinear-normality)
from commit `464dd94ba8af0211262d246bb9f5babe14c28a72`
(tree `2dd2e96fe4ac168cc94969c15735370463f939a2`).
Cross-model review is not independent human peer review.
