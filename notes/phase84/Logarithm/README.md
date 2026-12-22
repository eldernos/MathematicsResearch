# Binary carries, agreements and the unchanged logarithm

**Verdict for [BC-09](../../../docs/constants/bc-09.md) — no advance on the original digit law.**
For the actual additive pair, the mean carry measures the frequency of
zeros up to a vanishing error. Positive lower density of first-bit
agreements is equivalent to strict upper binary discrepancy of the sum.
These are **Paper proof** deductions from existing inputs. A direct
calculation below separates the initialized logarithm heads from two
rational targets at frequency 3. The proved lower bound tends to zero. Even
retaining the exact reduced denominator, a growing part of the numerator
modulo powers of 3 and a narrow tail interval permits both rational
targets if the rest of the numerator is discarded.

## 1. The pair and the surviving frequencies

Use the [LS-38 hypotheses and event](../../phase83/Factors/README.md#1-one-event-and-three-character-tests).
Fix a countable real field $F$ containing the roster and $\ell=\ln 2$
before the LS-29 draw under schedule (S). Work on the common probability-one
LS-30 and LS-31 event. For every nonempty proper union of classes take
its sum $z$ with weights $2/(m3^m)$ at positive odd $m$. For every $a\in F$
put $w=a-z$. Both choices may be made on this event. At $a=\ell$ this
is the actual complementary sum. For other targets the complement is
taken in the real numbers and can be negative.

For each integer base $b\ge2$ and integer row $(h,k)$ the phase before
multiplication by $b^n$ is

~~~math
hz+kw=(h-k)z+ka.
~~~

When $h\ne k$, LS-31 gives absolute normality of this nonconstant
affine image over $F$, so its Weyl average vanishes in the limit. This
includes both marginal tests. When $h=k\ne0$, at **every** prefix the
average is exactly that of $\exp(2\pi i k b^n a)$. This is
[LS-38](../../../docs/results.md#ls-38), including the joint normality
criterion. The off-diagonal data are identical in the limit for $\ell$
and $1/3$ with the very same $z$. The latter has coefficient one at
$(3,3)$ in every base. One may include any fixed target before the draw.
There is no assertion of a single event over all real targets.

## 2. The signed test

Use representatives in $[0,1)$, so dyadics have terminating expansions.
For $n\ge0$ write $u_n=\{2^nz\}$, $v_n=\{2^nw\}$ and $t_n=\{2^na\}$.
Write $c_n=\lfloor u_n+v_n\rfloor$ and $d_n=\lfloor2t_n\rfloor$,
the latter being digit $n+1$ after the binary point. Let $C_N,D_{1,N}$
be their respective means over $0\le n<N$, $N\ge1$. Put
$D_{0,N}=1-D_{1,N}$.

**Paper proof.** The fractional part of $u_n+v_n$ is $t_n$ even if
$w<0$. At sum one the carry is one and $t_n=0$. At sum zero both are
zero. These exhaust the integral sums. At $t_n=1/2$ the digit is one
and $t_{n+1}=0$. Thus

~~~math
c_n=u_n+v_n-t_n,\qquad d_n=2t_n-t_{n+1}.
~~~

Adding and telescoping yields the exact identity for any real pair

~~~math
C_N+D_{1,N}=\frac1N\sum_{n<N}(u_n+v_n)+\frac{t_0-t_N}{N}.
~~~

For the LS-38 pair each marginal mean tends to $1/2$ by uniform
distribution. Hence $C_N-D_{0,N}\to0$. Simple binary normality of $a$
is equivalent to $C_N\to1/2$. More precisely,

~~~math
\liminf D_{0,N}=\liminf C_N,\qquad
\liminf D_{1,N}=1-\limsup C_N.
~~~

Thus lower frequencies at least $\alpha,\beta$ for zero and one are
equivalent to $\liminf C_N\ge\alpha$ and $\limsup C_N\le1-\beta$,
respectively, with no loss in the constants. This computation avoids
passing the carry through a weak limit at the seam $u+v=1$, which
can support the entire limiting measure.

## 3. The unsigned test

Let $e_n$ indicate $\lfloor2u_n\rfloor=\lfloor2v_n\rfloor$ and $E_N$
be its mean. Write $\|x\|=\min(\{x\},1-\{x\})$ and
$A_N(x)=N^{-1}\sum_{n<N}\|2^n x\|$. Then

~~~math
E_N-2A_N(a)\longrightarrow0.
~~~

**Paper proof.** Take any sequence of prefix lengths tending to infinity.
By weak compactness of probability measures on the circle, along a further
subsequence the empirical laws of $t_n$ converge to some $\mu$.
[LS-38 §3](../../phase83/Factors/README.md#3-the-additive-limit-and-how-to-recover-it)
gives on this same subsequence the pair law in the limit as
$(U,\{T-U\})$, with $U$ uniform and $T$ independently distributed as
$\mu$. Each marginal is uniform, even conditional on any fixed $T=t$
in this construction. The boundary of the union of the two half-open
same-bit squares lies in the lines with a coordinate $0$ or $1/2$ on
the torus. It has measure zero. Weak convergence therefore gives convergence
of the indicator integrals.

For fixed $t$ the lower square requires $0\le u<1/2$ and
$0\le t-u<1/2$ up to null endpoints, since sums there are below one.
The intersection with $(t-1/2,t]$ has length $\min(t,1-t)$.
Subtracting $1/2$ from each coordinate of the upper square gives
the same calculation modulo one. The total length is zero at $t=0$
and one at $t=1/2$. Thus the limiting integral is
$\int 2\|t\|\,d\mu(t)$. The continuous circle function $2\|t\|$
gives the same limit for $2A_N(a)$. If the difference stayed away
from zero on any sequence, its further subsequence just constructed
would contradict that separation. No unique target limit or rate is used.

**Overlap.** Let $D^+(a;2)$ be the limsup of the extreme interval
discrepancy of $t_0,\ldots,t_{N-1}$, the supremum over half-open subintervals
of $[0,1)$ of the absolute difference between empirical mass and length.
[GF-322](../../../docs/results.md#gf-322) already gives, for every real
target, the equivalence of $D^+<1$, positive lower density of overlapping
binary changes and $\liminf A_N(a)>0$. The change criterion is
kernel-verified there and the nearest-integer step is a written deduction.
Consequently

~~~math
\liminf E_N>0\quad\Longleftrightarrow\quad D^+(a;2)<1.
~~~

To check indexing, let $T_N$ count changes $d_n\ne d_{n+1}$ for $n<N$.
Counting only pairs internal to the first $N$ digits changes this by at
most one. Each change has $t_n\in[1/4,3/4)$. Conversely $2\|t_n\|$
is the sum over $j\ge1$ of $2^{-j}$ times the indicator that $d_n$
and $d_{n+j}$ differ, by expanding the tail or its complement. This
indicator is bounded by the number of intervening changes. For lag $j$,
the sum over starts is at most $jT_N+j(j-1)/2$ by shifting the count
by $0,\ldots,j-1$. Hence

~~~math
\frac{T_N}{2N}\le 2A_N(a)\le\frac{2T_N+2}{N}.
~~~

Each digit occurs at least $(T_N-1)/2$ times as a starting digit,
by alternation of the changes. Both lower frequencies are thus at least
$\liminf E_N/4$. The converse fails even for simple normality. Concatenate
$0^j1^j$ for $j=1,2,\ldots$ and include this target in $F$ beforehand.
After $J$ blocks there are $J(J+1)$ bits with perfect balance and fewer
than $2J$ internal changes. The next block costs only $2(J+1)$ bits.

The [dispatch assessment](../../../docs/phase84-logarithm.md)
already proposed both observables. The carry identity uses ordinary
floor arithmetic. The agreement step evaluates a specific discontinuous
test of the existing LS-38 pushforward. Neither step replaces GF-322
or proves a new discrepancy estimate. The [BC-09 survey](../../../docs/constants/bc-09.md)
also lists LS-13 on the diagonal, GF-307 on collective carry and reflected
seams, GF-406 on rational duals and GF-470 on digit partitions. This
comparison uses those survey descriptions only. No priority claim is
made for the carry calculation or the combined criterion.

## 4. Hostile controls

These limits refer to the same LS-38 construction. The three columns
give the means of the carry, target digit and first-bit agreement.

| Target | Carry | Ones | Agreements |
| --- | ---: | ---: | ---: |
| 0 or 1 | 1 | 0 | 0 |
| 1/2 | 1 | 0 | 0 |
| 1/3 | 1/2 | 1/2 | 2/3 |
| 1/5 | 1/2 | 1/2 | 3/5 |
| Binary-normal target | 1/2 | 1/2 | 1/2 |

- For $0,1$ the phase is zero. Since $z$ is irrational, $v_n=1-u_n$
  with $u_n$ neither zero nor half. Every row has carry one and opposite
  bits. For $1/2$ the first phase is half, with digit one and agreement
  one. Its carry is the indicator of $u_0>1/2$. Every later row is as
  for zero. The boundary term is $1/(2N)$.
- For $1/3$ the cycle is $1/3,2/3$, so the digits alternate $0,1$
  and the boundary correction vanishes for even lengths. The finite
  identity gives limiting carry $1/2$ and each fibre has agreement mass
  $2/3$. For $1/5$ the cycle has numerators $1,2,4,3$ over five,
  digits $0,0,1,1$ and agreement masses $2/5,4/5,2/5,4/5$.
- Fix a binary-normal real before the draw, for example a typical
  fair-bit realization as in [LS-38](../../phase83/Factors/README.md#3-the-additive-limit-and-how-to-recover-it).
  Uniform target phases give digit mean $1/2$, hence carry mean $1/2$.
  The agreement integral is $4\int_0^{1/2}t\,dt=1/2$. The paired
  limit is Haar. The periodic $1/3$ passes both positivity tests
  and the carry balance test despite its surviving diagonal.

## 5. A bounded test on the initialized odd heads

Use $M=3^j$, $j\ge1$, and sum over positive odd indices only in the actual truncations

~~~math
f_m=\frac{2}{m3^m},\qquad H_M=\sum_{m\le M} f_m=\frac{P}{Q}
~~~

in lowest terms with $Q>0$. The full sum is $\ell$ by the odd
logarithm series. Consecutive terms have ratio below $1/9$, so

~~~math
f_{M+2}<\ell-H_M<\frac98 f_{M+2}=\frac1{4(M+2)3^M}.
~~~

For $k=1,3$, let $r_{n,k}$ be the least nonnegative residue of
$k2^nP$ modulo $Q$ and put

~~~math
S_k(M)=\sum_{n<M}\frac{\min(r_{n,k},Q-r_{n,k})}{Q}.
~~~

This tests all starts from zero with no change of initialization.
The triangle inequality gives

~~~math
|S_k(M)-M A_M(k\ell)|\le\frac{k(2^M-1)}{4(M+2)3^M}.
~~~

**Paper proof of the separation.** Write $v_3$ for the exponent of
3 on nonzero rationals. The last summand has valuation $-M-j$.
All earlier terms have strictly higher valuation since $m<M$ and
$v_3(m)<j$. The unique minimum survives addition. Hence

~~~math
v_3(Q)=M+j,\qquad v_3(P)=0,\qquad v_3(r_{n,k})=v_3(k).
~~~

Indeed the subtracted multiple of $Q$ has strictly higher valuation
if nonzero. The same holds for $Q-r_{n,k}$. In particular every
distance is at least $k/Q$. If any distance reaches $1/4$ the sum
is at least $1/4$. Otherwise each step exactly doubles the distance.
Thus

~~~math
S_k(M)\ge\min\left(\frac14,\frac{k(2^M-1)}{Q}\right).
~~~

At $k=3$ both exact controls $1,1/3$ have distance zero on every row,
so neither satisfies this strictly positive lower bound with any finite
positive denominator. But $Q\ge M3^M$, so even the displayed bound
tends to zero. This bound alone cannot ensure a positive lower mean.
The valuation is of the **rational phase**, with no valuation asserted
for the real logarithm or a complex Weyl average.

**Open estimate.** For a fixed $k$ seek $\eta>0$ such that the literal
numerator satisfies condition (1) below for every sufficiently large $j$.

~~~math
\#\{0\le n<M: Q/8\le r_{n,k}\le 7Q/8\}\ge\eta M.
~~~

At $k=1$ this is necessary and sufficient for $D^+(\ell;2)<1$.
At $k=3$ it is necessary and sufficient for $D^+(3\ell;2)<1$
and sufficient for $D^+(\ell;2)<1$, since $\|3t\|\le3\|t\|$.
The latter implication cannot be reversed for general targets, as
$1/3$ shows. Frequency 3 deliberately rejects both rational controls.

Indeed (1) gives $S_k(M)\ge\eta M/8$. For $M\le N<3M$ retain
the first $M$ nonnegative true terms and use the error bound above.
This gives $\liminf A_N(k\ell)\ge\eta/24$ and hence
$\liminf E_N\ge\eta/(12k)$ for the original pair. Conversely, by
GF-322, strict upper discrepancy for $k\ell$ gives a positive lower
density of changes in its digits. At each such start the true
distance is at least $1/4$, and the uniform head error for $n<M$
is eventually less than $1/8$. This proves (1). Thus using cutoffs
$3^j$ loses no prefixes for this positivity question. Neither bound
demands exact digit balance, as the period $001$ of $1/7$ shows
for both frequencies. No prescribed ternary recurrence follows from
this argument.

In terms of the original pair this missing estimate is exactly a
one-sided gap for one diagonal. Write $Z_N(k)$ for the mean of
$\exp(2\pi i k2^n(z+w))$ over $n<N$. The chord and tangent bounds
for sine on the first quadrant give
$8\|x\|^2\le1-\cos(2\pi x)\le2\pi^2\|x\|^2$.
By the mean-square inequality and $\|x\|\le1/2$,

~~~math
8A_N(ka)^2\le 1-\Re Z_N(k)\le\pi^2 A_N(ka).
~~~

Thus (1) for the logarithm is equivalent to $\limsup\Re Z_N(k)<1$
at $a=\ell$. Full cancellation would be stronger. For $a=1/3$,
the real part is always $-1/2$ at frequency 1 and always one at
frequency 3. At $a=1$ both real parts are one.

## 6. How much of the numerator can be lost?

**Paper proof of a limitation.** At every sufficiently large cutoff
above, set $L=\lfloor M/12\rfloor$, $K=\lfloor M/24\rfloor$,
$R=M+2K$ and $W=H_R-H_M$. For **each fixed** $a=1,1/3$ there
exists an integer $B$ satisfying the two arithmetic constraints below
and the tail interval (2) in the second display.

~~~math
\gcd(B,Q)=1,\qquad B\equiv P\pmod{3^L},
~~~

~~~math
W+f_{R+2}<a-B/Q<W+\frac98 f_{R+2}.
~~~

The genuine $(\ell,P)$ obeys the same interval by the tail estimate.
These alternate heads preserve the exact reduced denominator and the
numerator modulo $3^L$, also after multiplying both numerators by
$k2^n$. Since $3a$ is integral, their frequency-3 distance sum is
at most $3(2^M-1)/(4(M+2)3^M)$ by (2) and the geometric bound.
They have no guarded hits at that frequency for large $M$. At $a=1$
the same failure holds at frequency 1. This refutes a deduction of
(1) from just these constraints. The alternate numerators are **not**
the initialized sums. They need not obey the exact updates between
cutoffs. The fixed targets and the constraints that survive the
replacement are part of the assertion.

**Size of the denominator.** Every prime $M/3<p\le M$ for large $M$
is odd, and its only odd multiple through $M$ is $p$ itself. The
summand at $p$ alone has negative $p$-valuation, so $p$ divides $Q$.
These primes are different from 3. We give the elementary estimate
needed for their product, using natural logarithms.

Let $\theta(x)$ sum $\log p$ over primes through $x$. For integer $s$,
the primes in $(\lceil s/2\rceil,s]$ divide the central binomial
coefficient of order $s$, which is at most $2^s$. Iterating the
rounded halving until 1 gives
$\theta(s)\le (2s+O(\log s))\log 2$.
The central binomial coefficient of order $M$ is at least
$2^M/(M+1)$ by maximality. For each prime its valuation counts at
most one per prime power through $M$, by subtracting the factorial
floor sums. Primes through $\sqrt M$ therefore contribute at most
$\sqrt M\log M$ to the logarithm, and larger primes occur at most
once. It follows that $\theta(M)\ge M\log 2-o(M)$. Subtraction gives

~~~math
\log(Q/3^{M+j})\ge \theta(M)-\theta(M/3)
\ge M(\log 2)/3-o(M).
~~~

**Finding a reduced numerator.** Substitute $B=P+3^L s$ in (2).
The open interval of allowed real $s$ has length

~~~math
X=\frac{Q f_{R+2}}{8\cdot 3^L}
=\frac{Q}{4(R+2)3^{R+2+L}}.
~~~

Since $2K+L\le M/6$, we obtain

~~~math
\log X\ge M\left(\frac{\log 2}{3}-\frac{\log 3}{6}\right)-o(M).
~~~

The coefficient is positive. The prime 3 is already avoided. Every
other prime dividing $Q$ is at most $M$ by the term denominators,
and excludes just one residue class of $s$ modulo that prime. Their
number $r$ is $o(M)$, since at most $\sqrt M$ are small and the
others number at most $2\theta(M)/\log M$. By the Chinese remainder
theorem each subset imposes one simultaneous class modulo its product.
Inclusion-exclusion counts the survivors with error at most $2^r$
since a single class count differs from interval length divided by
its modulus by at most one. The main term is $X$ times the product
of $1-1/p$ over those primes, at least $X2^{-r}$. This exceeds
the error eventually, proving (2).

This test concerns the odd series at the indicated cutoffs and binary
starts. [BA-160](../../../docs/barriers.md#ba-160) already warns about
protected residues and [BA-294](../../../docs/barriers.md#ba-294)
about retaining reduced denominators in the base-4 Taylor problem.
Here the spare factors of the actual odd-head denominator permit
(2) even with linearly many ternary places fixed in the numerator.
No impossibility for the full initialized sequence is claimed.

## 7. Scope and replay

[CC-05](../../../docs/results.md#cc-05) gives at least
$\lfloor\log_{34}N\rfloor-O(1)$ binary changes.
[GF-524](../../../docs/results.md#gf-524) and
[GF-530](../../../docs/results.md#gf-530) give the all-radix
divergence of $N(1-D_N)/(\log N)^2$ for the logarithm with the pinned
Krisman **External input**. GF-530 also gives witnesses for which
that divergence coexists with discrepancy tending to one.
[GF-587](../../../docs/results.md#gf-587) has open packet hypotheses
for the ternary split. The [occurrence questions](../../../docs/benchmarks/occurrence-benchmarks.toml#L204)
retain their prior status. No Pell recurrence is used. There is no new
positive lower digit frequency, strict discrepancy bound, prescribed
ternary recurrence or exact frequency for the unchanged logarithm.

**Finite certificate.** [checker.py](checker.py) reads [inputs.json](inputs.json).
The control rows specify target, eventual period, mean carry, mean digit
and agreement mass. The checker integrates over each fibre by splitting
at every wrap and half-bit cut and testing the open pieces at their
midpoints. It checks the carry identity at every prefix for fixed rational
splits, including negative complements and exact seams. The row
$a=1,z=1/2,n=0$ has agreement one and fibre mass zero, rejecting
pointwise equality. The normal model uses exact integration of two
affine pieces. For $M=3^j$ the finite split takes indices congruent to
1 modulo 4 against the remaining terms. Its observed agreement count
and its summed fibre mass are distinct tests. The latter is checked
against integer residues. The split is only a finite arithmetic fixture.
The checker verifies the valuations, the lower bound, guarded counts
and explicit alternate numerators at the listed larger cutoffs.
No observed count is asymptotic evidence.

Run from this directory and compare both outputs with
[expected_output.txt](expected_output.txt).

~~~sh
python3 -I -B checker.py | cmp - expected_output.txt
python3 -I -B -O checker.py | cmp - expected_output.txt
~~~

The deductions here are paper proofs. Cross-model review is not
independent human peer review.
