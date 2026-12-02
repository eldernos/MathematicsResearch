# Phase 39 · Track E · Moment cancellation in logarithm prefixes

**Paper proof.** A five-term dyadic identity for $\ln 2$ cancels the first
power moment and has exact odd-denominator rate $1/6$ nats per bit of absolute
precision ($\approx 0.240$ bits per bit). Its shifted radix depth has limsup $1$ per bit. Both asymptotic rates
strictly improve on the Phase 38 common-cutoff identities I3 and I5 (the finite sample at $N=96$ shows 16 vs 15 odd bits for I5, so the odd-bit advantage over I5 is asymptotic). For
arbitrary cancellation order $r$, there are identities on exactly $r+1$
nodes, the smallest possible support. A separate, uniformly contracting
family with growing $r$ achieves sublinear odd-denominator cost and has
proved superlinear radix depth on an explicit aligned schedule.

This note uses the labels **Paper proof**, **Finite certificate**,
**External input**, and **Open**. The prime number theorem, the
Bang–Zsigmondy primitive divisor theorem where indicated, and the
irrationality exponent input to CC-50 are external inputs. The new
deductions have written proofs. Cross-model review is not independent
human peer review. The finite computations are arithmetic measurements
and give no digit-frequency estimates. Base commit: `62524d8`.

## 1. Common-cutoff identity and prime bands

**Paper proof.** Merge repeated nodes and discard zero nodes and zero
coefficients. Write $x_i\in\mathbb Q$, $0<|x_i|<1$, $a_i\in\mathbb Q$,
$s_j=\sum_i a_i x_i^j$, and
```math
 P_M=\sum_{n=1}^M\frac{(-1)^{n-1}s_n}{n},\qquad P_0=0.
```
The value constraint is $\sum_i a_i\ln(1+x_i)=\ln 2$. If $D$ is a
common coefficient denominator, exponentiation gives
$\prod_i(1+x_i)^{Da_i}=2^D$. Positivity is essential to the converse.
Unique factorization gives the equivalent rational-linear system
$\sum_i a_i v_p(1+x_i)=\mathbf1_{p=2}$ on all primes in the factors and
at 2. Taylor expansion is absolutely convergent. With
$R=\max_i|x_i|$ and $B=\sum_i|a_i|$, the following bound holds for
every identity, including when the identity depends on $M$:
```math
 |\ln2-P_M|\le \frac{B R^{M+1}}{(M+1)(1-R)}. \tag{1}
```

Let $b$ be a common denominator of the nodes. A good prime is odd and
does not divide $Db$. Reduction is in $\mathbb Z_{(p)}$, so a node
numerator may be divisible by $p$. Fermat gives $x_i^{jp}\equiv x_i^j$
and $s_{jp}\equiv s_j\pmod p$. This part needs no cutoff restriction.
If $p^2>M$, then $h=\lfloor M/p\rfloor<p$. Every term of $pP_M$
whose index is coprime to $p$ reduces to zero. The terms at indices
$jp$ have denominator $j$ after multiplication by $p$ and
$(-1)^{jp-1}=(-1)^{j-1}$ because $p$ is odd. Hence
```math
 pP_M\equiv P_h\pmod p,\qquad
 v_p(\operatorname{den}P_M)=\mathbf1_{P_h\not\equiv0\ (p)}. \tag{2}
```
Here $\operatorname{den}$ always denotes the positive reduced
denominator. In particular, $s_1=\cdots=s_r=0$ cancels every good prime
with $p>\sqrt M$ in $(M/(r+1),M]$. If $M\ge(r+1)^2$,
the whole interval meets the square condition. Vanishing of the first
$r$ prefixes is equivalent by differences to vanishing of the first
$r$ moments. A prime in a band with $P_h\ne0$ can still cancel at
finite $M$ if it divides the reduced numerator of $P_h$.

**Paper proof using the prime number theorem.** Let $q_M^{\rm good}$ be
the part of the reduced denominator supported on good primes. For a
fixed identity define
```math
 \alpha=\sum_{\substack{h\ge1\\P_h\ne0}}\frac{1}{h(h+1)}.
```
Then $\ln q_M^{\rm good}=\alpha M+o(M)$. Indeed, each fixed band
$(M/(h+1),M/h]$ with $P_h\ne0$ contributes
$M/(h(h+1))+o(M)$ by the prime number theorem, since its numerator
excludes finitely many primes. Bands with $P_h=0$ contribute zero
above $\sqrt M$. The sum over unexamined bands $h>H$ is at most
$\vartheta(M/(H+1))+O(\sqrt M\log M)$, where $\vartheta(X)$
sums $\ln p$ over primes $p\le X$.
The error bounds all prime powers at $p\le\sqrt M$ because
$\operatorname{den}(P_M)\mid D b^M L_M$ for
$L_M=\operatorname{lcm}(1,\dots,M)$. Pass first to $M\to\infty$ and
then to $H\to\infty$.

Since $P_h\to\ln2>0$, only finitely many $P_h$ vanish. Thus $\alpha$
is a positive rational recoverable by an exact finite search with (1).
For example, take $H$ so the bound at $H$ is less than $1/2$ and
use $\ln 2>1/2$ to discard all later zeros. For any $r$ certified
initial zeros, $\alpha\le 1/(r+1)$. If the first nonzero moment is
at $j$, then $\alpha\ge1/(j(j+1))$. The target remains nonzero for
every fixed identity however large its cancellation order.

For dyadic nodes, every excluded odd prime comes from $D$ and can
contribute at most $v_p(D)+v_p(L_M)$. Thus $\ln q_M=\alpha M+o(M)$
for the entire odd part. For general nodes the exact accounting is
```math
 \ln q_M =\alpha M+o(M)
    +\sum_{\substack{p\mid b\\p\ {\rm odd}}}
         v_p(\operatorname{den}P_M)\ln p. \tag{3}
```
The finite set of node-denominator primes can contribute at linear
scale. Shifting by a power of 2 changes none of these odd valuations.

## 2. Search, rank and minimum support

**Paper proof.** Stack the prime-exponent rows with $r$ rows
$(x_i^j)_i$, $1\le j\le r$, and let $A$ be the resulting matrix and
$u$ the target vector, with $u_2=1$ in the prime rows and zero
elsewhere. Feasibility is $\operatorname{rank}(A)=\operatorname{rank}[A|u]$.
An inconsistent row is certified by a rational vector $w$ with
$w^\top A=0$, $w^\top u\ne0$. If a coefficient denominator $d$
is prescribed, clear the matrix denominators and impose the resulting
integer system on $d a$. With rational heights
$H(a)=\max_i\max(|\operatorname{num}a_i|,\operatorname{den}a_i)$,
exact row reduction instead lets one enumerate the reduced heights of free
coordinates and reconstruct pivots. Filtering the full vector by height
and support is complete, since every solution's free coordinates already
satisfy those bounds. Bounds on the argument magnitude and convergence
enter by restricting the candidate nodes to $0<|x|\le R_0<1$.
Distinct reduced fractions with numerator and denominator bounds give a
finite rational alphabet that includes odd and mixed denominators.

If $m$ nodes are active, the first $m$ moment rows form an invertible
matrix, obtained by multiplying the columns of a Vandermonde matrix by
the nonzero $x_i$. This forces $m\ge r+1$. Equality is attained for
every $r$ using $x_i=2^{-i}-1$ for $1\le i\le r+1$.
With $Q(t)=\prod_i(t-x_i)$, take $w_i=(x_iQ'(x_i))^{-1}$.
Lagrange interpolation, by taking the leading coefficient of the
interpolant to $t^{j-1}$, gives $\sum_i w_i x_i^j=0$ for
$1\le j\le r$. Also
```math
 \sum_i w_i\ln(1+x_i)
 =\int_0^1\frac{(-t)^r}{\prod_i(1+t x_i)}\,dt\ne0.
```
In fact $\ln(1+x)/x=\int_0^1(1+t x)^{-1}\,dt$ and partial fractions
of $1/Q$ at $-1/t$ give the displayed sum. Each $\ln(1+x_i)=-i\ln2$,
so dividing the weights by the nonzero rational $-\sum_i i w_i$
normalizes the target. This attains exact order $r$ by Vandermonde.
The same construction gives unbounded $r$ even on dyadic nodes.
Its radius $1-2^{-(r+1)}$ approaches 1, which makes this construction
unsuitable as a uniform precision estimate for a growing $r$.

**Paper proof using Bang–Zsigmondy.** On the pure minus alphabet
$x_k=-2^{-k}$, the prior Phase 38 rank theorem uses the primitive
prime divisor of $2^k-1$ at the last active index $k>6$ to rule out
that index. The primes 5 and 31 force $a_4=a_5=0$. Valuations at
3, 7 and 2 give $a_2=-2a_6$, $a_3=-a_6$, $a_1=a_6-1$.
The equation $s_1=0$ forces $a_6=-32/7$, giving
$s_2=-673/896$. This proves maximum order 1 at unrestricted height
and support on that alphabet. The retained vector has support 4
and height 64. [Phase 38 rank theorem](../phase38/w1-rewrite-log2-sonnet.md#4-c3a-the-rank-2-theorem)

**Finite certificate.** The verifier computes exact ranks, unique
solutions at maximum order, and checks the dual inconsistency witness
one order higher. The triples below give maximum order, minimum support
at that order, and minimum height at that order. Uniqueness makes the
two minima absolute within the specified alphabet.

- $x=-2^{-k}$, $1\le k\le6$: $(1,4,64)$.
- $x=\pm2^{-k}$, $1\le k\le6$: $(4,8,304374808)$.
- $x=j/64$, $0<|j|\le8$: $(1,5,46)$.

**Paper proof.** Global height 1 is attained at order 1 with broader
denominators. Take $x=\pm1/7,\pm5/7$ with weights $+1,+1,-1,-1$,
respectively. The first moment vanishes by symmetry and the product
ratio is $(1-1/49)/(1-25/49)=2$. Its nonzero moments start at order 2.
Height 1 requires support at least 3 for order 1: two nodes with unit
signed coefficients and $s_1=0$ must be opposite with the same sign
of coefficient. The only way their product or its inverse could
equal 2 would require $x^2=1/2$.

## 3. Local cost, precision and a two-cost improvement

**Paper proof.** For an arbitrary fixed identity let
$K_p=\max_i\max(0,-v_p(x_i))$. The actual reduced denominators satisfy
```math
 \limsup_{M\to\infty}\frac{v_p(\operatorname{den}P_M)}{M}=K_p. \tag{4}
```
The upper bound $K_p M+O(\log M)$ follows from the denominator
divisibility with $b$ the least common node denominator. For the
lower bound when $K_p>0$, put $u_i=p^{K_p}x_i$, and let $I$ be
the indices with $p$-adic unit $u_i$. These units are distinct and
nonzero. The unit sum $F(n)=\sum_{i\in I}a_i u_i^n$ is nonzero for
some positive $n_0$ by the Vandermonde argument. Choose a sufficiently
large power of $p$ so that after clearing $p$-denominators of $a_i$,
the valuation of $F(n_0)$ is determined by its residue. Powers of the
units are periodic modulo that power. On an infinite progression through
$n_0$, $v_p(F(n))$ therefore stays constant. The other terms of
$p^{K_p n}s_n$ have valuations tending to infinity, so
$v_p(s_n)=-K_p n+O(1)$ there. Since
$P_n-P_{n-1}=(-1)^{n-1}s_n/n$, at least one of $P_n,P_{n-1}$ has
denominator depth at least $K_p n-O(1)$ on this progression.
This proves a limsup for reduced prefixes, including when the deepest
nodes tie. It also proves that arbitrarily large depth witnesses recur
with bounded gaps for a fixed identity.

For absolute precision put $\kappa=\log_2(1/R)$.
In fact $-\log_2|\ln2-P_M|=\kappa M+O(\log M)$ for a fixed identity.
For each term the integral remainder is
$(-1)^M x_i^{M+1}\int_0^1 t^M/(1+x_i t)\,dt$.
On a fixed parity of $M$ the maximal-modulus terms reduce, after removing
the common factor $(-1)^M R^{M+1}$, to $\int_0^1 t^M f(t)\,dt$
with $f(t)$ a nonzero combination of $1/(1+Rt)$ and $1/(1-Rt)$.
If $f(1)\ne0$, the leading term is $f(1)/(M+1)$. Otherwise
$f'(1)\ne0$, since the values and first derivatives of the two
functions at 1 are linearly independent. The leading term is then
$-f'(1)/((M+1)(M+2))$. The error in the latter expansion is
$O(M^{-3})$ by Taylor's theorem under the integral. Smaller nodes
contribute exponentially less. This justifies using all common cutoffs
with $N=\lfloor\kappa M\rfloor$ for precision-normalized rates.

Write $2^N P_M=A/(2^e q)$ in lowest terms with $q$ odd.
Then $e=\max(0,v_2(\operatorname{den}P_M)-N)$.
For dyadic nodes the actual normalized metrics are
```math
 \frac{\ln q}{N}\longrightarrow\frac{\alpha}{\kappa},
 \qquad
 \limsup\frac eN=\max(0,K_2/\kappa-1),
 \qquad
 \log_2|A|=N+e+\log_2 q+O(1). \tag{5}
```
The last formula follows from $P_M\to\ln2$ and also holds for general
rational nodes. The period of the eventual binary rational orbit is
$\operatorname{ord}_q(2)$ after $e$ doublings, with period 1 for $q=1$.
Coefficient height is fixed for (5). The pure dyadic trade-off is
strict: $K_2\ge\kappa$, and equality requires every active node to
be one of $\pm2^{-K_2}$. Indeed a reduced dyadic node at depth $k$
has $|x|\ge2^{-k}\ge2^{-K_2}$. The two factors $2^{K_2}\pm1$ are
relatively prime odd numbers. For $K_2\ge2$ both exceed 1 and the
prime equations force both coefficients to vanish. For $K_2=1$ the
positive node is excluded by 3 and the negative node alone gives the
ordinary Taylor expansion. Hence every fixed dyadic common-cutoff
identity with $r\ge1$ pays a positive limsup radix depth. In particular,
a moment-cancelling dyadic identity cannot improve the odd cost of
a native zero-linear-depth control such as CC-01 while matching its
zero linear-depth rate. This assertion concerns common Taylor cutoffs.
[CC-01 registry](../../docs/registry/CC.toml)

The odd-denominator example in §2 illustrates the role of the hypothesis.
It has $\kappa=\log_2(7/5)$ and zero **actual** shifted depth for
all sufficiently large $M$, since $v_2(\operatorname{den}P_M)
\le\log_2 M$. Its nonzero Taylor terms occur at every even index, with
positive sign. Hence $\alpha=1/2$, and (3)–(4) give an odd rate limsup
$(1/2+\ln7)/\kappa$, charging the fixed odd axis.

**Paper proof and finite certificate.** The unique five-term grid
identity in §2 is
```math
 2=(63/64)^{44}(15/16)^{-2}(35/32)^2(7/8)^{-46}(9/8)^{-43}.
 \tag{6}
```
Prime factorization verifies the product, and direct substitution gives
$s_1=0$. At $n\ge2$ the signed Taylor numerator after multiplying
by $8^n$ gets $46-43(-1)^{n-1}$ from the two outer nodes.
The negative contributions from the other nodes are bounded by
$2(3/4)^n+44/8^n<3$. Hence all terms at $n\ge2$ are positive.
Thus $\alpha=1/2$, $\kappa=3$, $K_2=6$, and (5) gives
$(\ln q/N,\limsup e/N)=(1/6,1)$, interpreting the first component
as a limit. I3 and I5 each have positive prefixes at all indices:
each negative argument has negative weight, and the positive argument
has a positive alternating prefix with positive weight. For both
identities $\alpha=1$, $R>2^{-6}$ and $R^2>2^{-K_2}$ by exact
rational comparisons. Their odd rates $1/\kappa$ exceed $1/6$
and their radix-depth limsups exceed 1. This is a strict improvement in
both asymptotic costs for these controls. Identity (6) uses more nodes
and greater coefficient height. Its tail converges more slowly per term
than either control.

There is also a matching depth on a dense precision schedule for these
three examples. In each case the deepest argument is unique. Take
$M$ just above a desired analytic cutoff and divisible by a power
$2^\ell>2\log_2 M$, with $2^\ell=O(\log M)$.
For $1\le j<2^\ell$, $v_2(M-j)=v_2(j)<\ell$, and for
$j\ge2^\ell$ the term at $M-j$ loses at least $K_2 2^\ell$
in denominator slope, exceeding any index-denominator gain.
The deepest node dominates $s_n$ for all sufficiently large $n$,
and finitely many early terms are negligible in this comparison.
The endpoint summand is therefore the unique term of lowest valuation.
Its exact shifted depth is
$K_2 M+v_2(M)-v_2(a_*)-N$ when this is positive, where $a_*$ is its
coefficient at the deepest node. The logarithmic padding does not change
the rates. The argument applies to the adaptive family below with
uniform bounds on the onset of deepest-node dominance.

**Finite certificate.** At shift $N=96$ the script encloses $\ln 2$
by a longer positive Taylor sum and its certified tail. For (6) at
$M=32$ it gives at least 100 bits of absolute precision, odd
denominator bit length 16, depth 99, shifted numerator bit length 210,
height 46 and period 60. At $M=22,20$ the I3 and I5 samples give
respectively at least 103 and 107 bits, odd bit lengths 20 and 15,
depths 190 and 184, numerator bit lengths 306 and 295, heights 9 and 12
and periods 360 in both cases. The $7$-denominator sample at $M=200$
gives at least 103 bits, odd bit length 675, depth 0, numerator bit
length 770 and height 1. The script prints its exact period. These
numbers describe individual prefixes at different cutoffs.

## 4. A uniformly controlled growing-order family

**Paper proof.** For $1\le i\le r$, put $t_i=2^{-(i+2)}$,
$c=-1/4$ and $z_i=c+(1+c)t_i$. The identity
$(1+t_i)(1+c)=1+z_i$ supplies a zero log relation.
Start from $-\ln(1-1/2)$, and add these zero relations with weights
$b_i$. The moment equations for the $b_i$ read
```math
 G_j(t)=t^j+c^j-(c+(1+c)t)^j,\qquad
 \sum_{i=1}^r b_iG_j(t_i)=(-1/2)^j,\quad 1\le j\le r .
```
The polynomials $G_j$ have zero constant term and leading coefficient
$1-(3/4)^j\ne0$ at degree $j$. They form a basis of the span of
$t,\ldots,t^r$. Evaluation at distinct nonzero nodes is invertible,
giving rational weights for every $r$. All auxiliary nodes have modulus
at most $1/4$. The base node $-1/2$ keeps coefficient $-1$ and
is the unique maximal node. If $i_*$ is the greatest active index,
then the deepest node is uniquely $z_{i_*}$, at depth $K=i_*+4$.
Each active relation gives two distinct nodes and there are at most
two additional nodes. Minimal support gives $i_*\ge\lfloor r/2\rfloor$,
and $i_*\ge1$ by the moment system.

Multiply the $j$-th equation by $2^{(r+4)j}$ to obtain integers.
Cramer's rule and the permutation expansion of the determinant give
a common denominator at most
```math
 T_r=r!\,3^r\,2^{(r+4)r(r+1)/2}.
```
The integer numerators of the $b_i$ on this denominator are at most
$T_r$ in absolute value. The aggregated coefficient at $c$ is
$\sum_i b_i$. Consequently $D\le T_r$, $H(a)\le rT_r$ and
$B\le1+3rT_r$. The $r$-th moment equation also gives
$B-1\ge 2^r$, since the auxiliary nodes have modulus at most $1/4$.
In particular $H(a)\ge2^r/(2r+1)$.
For each **fixed** $r$, $\ln q/N\to \alpha_r\in(0,1/(r+1)]$,
$\kappa=1$, and the depth limsup is $K-1$. These statements
take $M\to\infty$ with the identity fixed.

Now take $r=\lfloor N^{1/12}\rfloor$ for the **growing** schedule
and use the exact $B$ of the resulting identity. Set
$M_0=N+\operatorname{bitlength}(\operatorname{num} B)$.
Round $M_0$ up to a multiple $M$ of the least power of 2 strictly
greater than $2\operatorname{bitlength}(M_0)$. Thus
$M=N+O(r^3+\log N)$ and (1) gives
```math
 2^N|\ln2-P_M|\le \frac{1}{M+1}.
```
The positive base-node tail is between
$2^{-(M+1)}/(M+1)$ and $2^{-M}/(M+1)$.
The sum of auxiliary tails is $O(B\,4^{-M}/(M+1))$, uniformly
negligible here since $\log B=O(r^3)=o(M)$.
The actual absolute precision is $M+\log_2(M+1)+O(1)$.
After shifting it supplies a precision window of
$M-N+\log_2(M+1)+O(1)=O(r^3+\log N)$ bits.

Use (2) at $p>\sqrt M$. Good primes above $M/(r+1)$ cancel.
Each excluded odd coefficient-denominator prime in this range costs
at most one extra copy beyond $D$. Small primes contribute at most
$O(\sqrt M\log M)$ beyond $D$. With the prime number theorem this gives
$\ln q=O(M/r+\sqrt M\log M+\log D)=O(N^{11/12})$.

A uniform lower bound uses a whole interval of adjacent bands.
Choose an integer $L\asymp r^3$ with $L\ge\log_2(4B)+2$, using the
uniform determinant bound. By (1), $P_h$ is positive and bounded
for $L\le h\le 2L$. The good primes in
$(M/(2L+1),M/L]$ all satisfy $p^2>M$ for large $N$.
They persist except for divisors of the numerators of those $P_h$.
From $\operatorname{den} P_h\mid D2^{K h} L_h$ and bounded $|P_h|$,
the total logarithmic weight of such excluded primes is
$O(L\log D+K L^2)=O(r^7)$, using $\ln L_h=O(h)$.
Coefficient exclusions cost $O(\log D)$ more. The ordinary prime
number theorem gives the full interval logarithmic weight
$(1/2+o(1))M/L$, which dominates the exclusions. Thus
$\ln q=\Omega(N^{3/4})$, simultaneously with the sublinear upper bound.
This proof uses a proportional interval and needs no estimate for primes
in short intervals.

The 2-adic lower bound is also uniform. Every nonzero coefficient
has $|v_2(a_i)|=O(r^3)$ from the determinant bounds. For $n\ge M/2$,
the slope gap of at least one between the deepest node and all others
dominates these coefficient valuations. Thus
$v_2(s_n)=v_2(a_*)-K n$ there. For $n<M/2$, the denominator
depth of $s_n/n$ is at most $KM/2+O(r^3+\log M)$.
The alignment argument of §3 applies to the remaining terms, so
```math
 e=K M+v_2(M)-v_2(a_*)-N=\Theta(rN).
```
In particular $\log_2|A|=N+e+\log_2 q+O(1)=\Theta(N^{13/12})$
and $\log H(a)=O(r^3)=o(N)$. These are reduced-denominator and
numerator costs for this schedule. The sublinear odd bound by itself
would miss the main cost of this construction.

## 5. Periods, applicability and overlap

**Paper proof.** There is a fixed band of proportional length in
every fixed identity, because some $P_h\ne0$. In the growing
family the surviving primes include a positive proportion in
$(M/(2L+1),M/L]$, by the logarithmic count in §4.
For either case let $X$ be the upper endpoint of such an interval
and $\Pi=\operatorname{ord}_q(2)$. For a common local order $d$
the primes divide $2^d-1$, so there are $O(d/\log X)$ possibilities
in a proportional interval. They also lie in the progression $1\bmod d$,
giving $O(X/d)$. The smaller bound is $O(\sqrt{X/\log X})$.
Since each local order divides $\Pi$, the surviving
$\gg X/\log X$ primes force
$\tau(\Pi)\gg\sqrt{X/\log X}$.
For completeness, if $u=\ln \Pi$, the primes up to $u^{1/2}$
contribute $O(\sqrt u\log(u+2))$ to $\ln\tau(\Pi)$. The larger
primes contribute at most $2(\ln 2)u/\ln u$ by summing their exponents.
It follows that $\ln\Pi\gg\ln X\log\log X$. This is superpolynomial
in $N$ for both schedules, since $X\asymp N$ for fixed identities
and $X\asymp N^{3/4}$ for the adaptive family. Also $\Pi\le q$
by Euler's theorem. This is the BA-10 count at the surviving band.
[Order-count proof in the repository](../phase19/taylor-periods.md)

- **CC-50.** For $\mu'>\mu(\ln2)$, CC-50 gives
  $T\le(\mu'-1)N+\mu'\log_2 \operatorname{den}(2^N P_M)+O(1)$.
  The incomplete-orbit application needs a window $T\ge q^\delta$
  even when only the odd part is charged, and fixed off-base support.
  In this work the good-prime lower rate is positive at every fixed
  identity, and the adaptive lower bound is $\Omega(N^{3/4})$ for
  $\ln q$. The precision windows are logarithmic for the fixed
  analytic clock and $O(r^3+\log N)$ on the growing clock. Thus
  $T\ge q^\delta$ fails in both cases, even before losing any
  precision by waiting out the preperiod. The full-denominator CC-50
  inequality applies directly. **External input:** a finite
  irrationality exponent is sufficient for that inequality.
  [CC-50 proof](../phase17/classical-approximants.md) ·
  [Marcovecchio, The Rhin–Viola method for log 2](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/139/2/82234/the-rhin-8211-viola-method-for-log-2)
- **AC-01.** The analytic approximants can have shifted error tending
  to zero. Their native denominators contain growing primes and exceed
  a polynomial in any block length $T\le N^{O(1)}$, even on the
  odd part. Thus they cannot be the required fixed-support,
  polynomial-denominator block models. AC-01 also permits separate
  approximate models, for which one needs the block-average
  shadowing estimate on most prescribed blocks. Equations (1)–(6)
  supply no such estimate. [AC-01 registry](../../docs/registry/AC.toml)
- **LS-01.** Its kernel-verified dichotomy is for unsigned full
  multiplicative support on the semigroup of a fixed finite prime set
  with the specified coefficients $1/(m^s b^m)$.
  A finite set of logarithmic nodes or a finite list of cancelled
  bands does not give that hypothesis. The five-term example
  has every index $n\ge2$ active, and the odd-denominator example
  has every even index active. In particular the index support has
  unbounded prime factors in each case, besides the difference in
  weights. [LS-01 registry](../../docs/registry/LS.toml)

**Overlap audit.** Each single component is an integral of a simple
pole. Put $a=-1/x_i$ and $P(t)=t$, so $c=P(a)=a$. Its normalized
GF-72 prefix is
```math
 S_M(t;a)=\int_0^1\frac{1-(t/a)^M}{a-t}\,dt
          =\sum_{n=1}^M\frac{a^{-n}}{n}.
```
Thus the log prefix on $x_i$ is exactly $-S_M(t;a)$.
For rational $a=u/v$ in lowest terms one can instead use
$1-(vt/u)^M$ against $v/(u-vt)$; the expansion and its formal
Frobenius reduction take place away from primes dividing $u$.
For integral $a$ the GF-72 degree condition is $p^2>M$ and every
band is quiet because $\deg P=1$. Its identity
$pS_M\equiv S_{\lfloor M/p\rfloor}$ gives exactly (2) by linearity.
This is the rational-pole extension of the same calculation.
GF-60 develops more flexible kernels, including other polynomial
degrees and independent schedules. Its prime-band controls and
joint clearing bounds apply to a broader kernel problem than the
common Taylor cutoff. The shared Frobenius congruence and
fixed-schedule positive-denominator mechanism are prior work.
The low-order subtraction of canceled prime mass also has a direct
precedent in the fixed unbalanced trace formula of Phase 16 §2:
when its clock reduces to a common index, the integral of $x^{-2}$
over the nonzero bands becomes the sum in §1. Its proof already uses
a consecutive-prefix difference for a 2-adic limsup lower bound.
The extension here is an exact odd-band limit for arbitrary fixed
rational weights and nodes off the denominator primes, systematic
moment synthesis and rank certificates, the two-cost witness, and
uniform estimates with an increasing cancellation order.
[GF-60 proof](../phase27/classical-expansion-discovery.md) ·
[GF-72 proof](../phase28/classical-expansion-exploitation.md) ·
[Phase 16 unbalanced trace proof](../phase16/nonflat-approximants.md)

BA-04 is a **Lean-supported paper proof** about adaptive balanced
algebraic trace sources evaluated at their homogeneous precision cutoffs.
For a balanced source with integral roots $2^{a/e}\zeta$, an
individual rational root can only be a signed integral power of 2.
The controls with nonunit reduced odd numerators in the nodes need
unbalanced radii after rescaling to such roots. Even a sum of atoms
with pure dyadic powers at different moduli has distinct natural
precision cutoffs in the balanced formulation. Replacing those by
a common slow cutoff changes its prefixes. Thus (6) and the growing
construction do not contradict the $5/12$ restriction. GF-72's
adaptive telescoping construction has a different aligned kernel
schedule and a combined-cost upper bound. A sublinear odd cost with
superlinear radix depth does not strengthen that combined-cost result.
GF-138 and GF-182 use prime-centered linear forms and actual dyadic
bounds tied to specified Taylor and atanh trajectories. The present
prefix estimates do not yield a sharper dyadic irrationality
exponent or transfer their trajectory-specific digit bounds.
[BA-04 atlas](../../docs/atlas/barriers.toml) ·
[GF-138 proof](../phase34/log-two.md) ·
[GF-182 proof](../phase36/w1-log2-analytic-sol.md)

**Open.** The sharp global height at order $r\ge2$ is undetermined,
as is the best joint frontier with mixed denominators or with
different cutoffs at different nodes. Formula (4) supplies individual
local limsups and does not synchronize the bad odd-prime axes in (3).
For growing order, an identity with sublinear *total shifted*
denominator cost in this common-cutoff model, or a lower bound that
rules it out, remains open. Any use of AC-01 would still need a
fixed-support block model at the actual digit scale. Normality,
nonnormality and strict discrepancy bounds for $\ln2$ remain open
here.

**Reproduction.** Run `python -B scripts/phase39_moment_logs_sol.py`.
The standard-library checker verifies the prime equations, exact
rational products for the explicit controls, dual rank witnesses,
sampled large-prime bands, actual radix depths, period minimality and
rational error enclosures. Its AST audit checks for float and complex
literals, restricts true division to `Fraction` and disallows the
usual float constructors in computations. The asymptotic claims are
proved above. [Exact verifier](../../scripts/phase39_moment_logs_sol.py)
