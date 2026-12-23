# Precision for linear forms in the odd logarithm series

**Paper proof.** Fix the [zero-background LS-44 selector](../../phase85/Efficient/README.md).
Let $W_i$ be the sum of $2/(m3^m)$ over positive odd slots $m$ bearing
label $i$. For distinct labels $i_j\le I$, consider

~~~math
 F=a_0+\sum_{j=1}^d a'_j W_{i_j}
~~~

with integer coefficients of absolute value at most $H\ge1$.
Combine like labels and delete zero terms first. Suppose $d>0$.
Put $c_{i_j}=a'_j$ and $c_i=0$ elsewhere. Let $J$ be the first
label whose coefficient differs from $c_0$, so $1\le J\le I+1$.
Set $r=\max(6,3(J+1),H)^3$, $N=3^r$. Then

~~~math
 |F|>3^{-(N+\lceil128N/r\rceil+2)}\ge 2^{-3N}.
~~~

The same holds for [Early](../../phase86/Selection/Early/README.md)
on its own stream. The [proof and stronger choices](Linear.md)
also give a sufficient stage bounded by the maximum of $27(J+1)^3$
and $2^{O((\log(2H))^{2/3})}$. Only the nonconstant coefficients
count toward this height. With a fixed label $i$ this gives
$|W_i-p/q|>2^{-3\cdot3^{q^{o(1)}}}/q$ for all positive denominators
as $q$ grows, uniformly in the integer $p$. A finite irrationality
exponent remains open. [Linear §4](Linear.md#4-total-error-and-reach)
gives a much stronger bound for denominators with a large ternary factor,
including an explicit $O(n/\log n)$ excess over digit length for ternary
extraction.

A nonzero integer alone has gap one. A zero form is detected by collection.
The proof handles bounded integer rows of infinite support too, provided
a disagreement is given. For an all-equal row the value is a multiple of
$\ln 2$ plus the constant. Use the separate [coefficient estimate](../../phase86/Separation/Log.md)
if needed. No assertion here concerns normality of that total.

## 1. Where the precision went

Use the [LS-54 §1 encoding](../../phase86/Separation/README.md).
Give the dimension, sorted labels, term count and collected terms in
lexicographic order, each term with a signed coefficient and its full
tuple of nonnegative exponents. Each magnitude of binary length $s$
uses $s$ ones, a zero and its canonical binary digits, with one digit
for zero and a separate sign bit for signed fields. A linear exponent
tuple is zero or a unit vector. The selector itself uses its original
unary syntax. The following comparison concerns the default prescriptions,
with no claim of optimality for either one.

| Cost | LS-54 §§2–3 at degree one | [Ternary proof](Linear.md) |
| --- | --- | --- |
| Columns and births | Unit columns in dimension $d$, spare zero at $I+1$, $K\ge3(I+2)$ | First differing pair $0,J$, $K\ge3(J+1)$. Later labels outside the shell only cost a tail. |
| Coding | $m=2^{d+1}$, $S=mH$, $c=1+m(2H+d+4)$, stage at least $2^{2c+2}$ | Projection with column cap $K$ or $k$ digit rows plus two constant rows, code length $2k^2+10k+8$ |
| Derivative | Degree zero in the recursive call, $Y=1$, generic bounds $G=T=S$ | Actual integer difference of magnitude at least one, exact linear observation even in the digit template |
| Separation threshold | $K\ge12Td^2Y$ for variation, $D_*=\max(1,2dG)$ | No slope variation, $120H\le3^K$ pays for truncation |
| Centered grid | At most $2N/r$ per retained prefix | Same grid and same charge, twice for an interval |
| Mean | Mode multiplicity and real mesh collected in $Z$, $K\ge(32Z)^8$ | One interchange in a full fresh block, mean contribution below $0.72$ on intervals of length at least $128N/r$ |
| Conversion | Full binary average through $M=16\cdot3^{r_0}$, exponent $M+2$ | First such ternary interval in one shell, exponent at most $3N$ |

For clarity, the LS-54 stage in the table is the maximum of the coding
threshold and the cube of the largest lower bound on $K$ including
$6,d,1$. At $d=D=H=I=1$ the [§5 example](../../phase86/Separation/README.md#5-scale-controls-and-limitations)
has $J_{\rm old}=2$, $m=S=G=T=4$, $c=29$, length $59$ and $D_*=8$.
Substitution gives $U=289380$ and $Z=21718127$. The two sums are

~~~math
 U=2(18+36\cdot17+6(3000\cdot8+10)),
~~~
~~~math
 Z=8827+75U+40(1+36+108).
~~~

Here $8827=12+1080\cdot8+100+25\cdot3$.
Since $32Z>2^{29}$, $(32Z)^8$ dominates $48,9,6$ and its cube exceeds
$2^{60}$. Thus the old exponent is $16\cdot3^{(32Z)^{24}}+2$.
See the [exact checker and replay](../../phase86/Separation/README.md#6-replay).
For either singleton in this box $J=1$, so $r=216$ and $3\cdot3^{216}$
bits suffice for the new gap, prior to evaluation guards. The old
degree-one recursion already ended after one derivative. The savings
come from test inclusion and the mean calculation. They give no
fixed-height theorem as polynomial degree grows.

For an input of length $s$, $H,I<2^s$, so even the simple prescription
is at most doubly exponential in $s$, singly exponential in a polynomial
in the numerical parameters. The compressed choice improves the
dependence on height for fixed labels. These formulas can be kept
symbolic. Computing the indicated powers to print the resulting
precision in binary can itself be expensive.

## 2. What cannot be made uniform

For LS-44 at $i\ge1$ set $r=[3(i+1)]^3$, $N=3^r$. No slot before
$N$ has label $i$, and it occurs in the first block. Consequently

~~~math
 \frac{2}{(N+2i)3^{N+2i}}\le W_i\le \frac9{4N3^N}.
~~~

The upper bound sums the entire odd geometric progression. This makes
the leading term $N\log_2 3$ in the new bit bound asymptotically sharp
in the worst case of late labels at bounded height. In particular
choosing $q=3^a$ and then $i$ with $N>2a$ makes $qW_i$ small even
against the integer zero. Taking $N$ arbitrarily large for each $q$
rules out any positive uniform lower bound, including one of power
type with a common onset for all integer pairs. These comparisons with
$0/q$ use unreduced fractions. For fixed $i$ the late-birth argument stops
at one finite scale.

There is also a nonzero rational close to the original $W_0$.
Let $N=3^{216}$ and $S$ be the odd sum through $N-2$. This is rational
with denominator dividing $(N-2)!\,3^{N-2}$. Then
$0<W_0-S\le9/(4N3^N)$, since label zero occurs again. More generally
a partial sum of a fixed leaf through $m$ has denominator dividing
$m!\,3^m$ and positive omitted tail at most $3^{-m}/(m+1)$.
Smallness in the slot variable does not establish exceptionally good
approximation in the **reduced denominator**, or a lower bound against
other rationals. Conversely, for a fixed irrational leaf, two of the
$Q+1$ fractional parts of $jW_i$ for $0\le j\le Q$ share a bin among
$Q$ equal half-open bins. Hence $0<|qW_i-p|<1/Q$ for some
$1\le q\le Q$. The height dependence cannot disappear.

Early puts label 1 at 11 and label 2 at 13. It uses three old columns
in its two-label stages and takes the LS-44 rules with its own history
from stage 729. Its late births agree with the schedule for $i\ge3$.
A history change need not be a rational displacement. For a genuine
finite edit with displacement vector $\Delta$ and $D\Delta$ integral,
apply the bound to $DF+\sum_j a'_j D\Delta_{i_j}$ on the old stream
and add the binary length of $D>0$ to the gap exponent. This covers
[Seed](../../phase86/Separation/Transfers.md#1-two-uses-of-the-cube-root-schedule)
with $D=1215$. A rational constant translation of denominator $D$
uses the same clearing rule. An arbitrary real translate could cancel
the value exactly. [Wide and WideFast](../../phase86/Separation/Transfers.md)
have different score families and widths. No transfer of (1) to them
is used.

## 3. Signed evaluation and poles

Write $P,Q$ for collected affine integer forms. For each $F$ put
$H_F=\max_i |c_i|$ over its label coefficients, zero for a constant,
and $V_F=|a_0|+H_F$. Since the total slot mass is below one,
$|F|\le V_F$. Truncation at slot $m$ gives an exact rational center
$\widehat F$ with absolute error at most

~~~math
 E_F=H_F\,3^{-m}/(m+1)\le H_F 2^{-m}.
~~~

This uses the disjoint labels. If rounding leaves separately to error
$2^{-m}$, use the sum of the absolute label coefficients instead.
To decide the sign given $|F|\ge2^{-\beta}$ take
$m=\beta+1+\mathrm{bl}(\max(1,H_F))$, where $\mathrm{bl}$ is binary
length. Use the interval $[\widehat F-E_F,\widehat F+E_F]$.

Check all original divisors before cancellation, including below a zeroth
power. Reject an identically zero $Q$. For any proved gap
$|Q|\ge2^{-\beta}$ with $\beta\ge0$, and target error $2^{-t}$, $t\ge0$,
put $C=\max(1,H_Q,H_P+V_P H_Q)$. One sufficient slot cutoff is

~~~math
 m=t+2\beta+\mathrm{bl}(2C).
~~~

Indeed $|\widehat Q|\ge2^{-\beta-1}$. Writing
$x=P/Q$ and $\widehat x=\widehat P/\widehat Q$, subtraction gives

~~~math
 |\widehat x-x|
 \le 2^{1-m}(2^\beta H_P+2^{2\beta} V_P H_Q)<2^{-t}.
~~~

Use the center plus and minus $2^{-t}$ or the extremes of all four
endpoint ratios when the denominator interval misses zero. Inversion
reverses the two endpoints on either side of zero. The reciprocal has
absolute derivative magnitude $1/|Q|^2$ and relative condition number
one with respect to $Q$. Cancellation in forming $Q$ can still be
severe. Under separate relative leaf errors the relative condition
factor for $Q$ is $\sum_i |c_i|W_i/|Q|$ with the constant exact.
The two gap charges above concern **absolute** output accuracy.

For base $b\ge2$ and $u=b^n$, proportional affine pairs give exact
rational outputs by division. Otherwise $uP-kQ$ is a nonzero form
for every integer $k$. For the nearest $k$ to $uP/Q$ use
$|k|\le uV_P2^\beta+1$. Compute a common exponent $\beta'$ by §1
with label cap $I$, witness cap $I+1$ and nonconstant height cap

~~~math
 H'=\max(1,u H_P+(uV_P2^\beta+1)H_Q).
~~~

Use $r_1$ or the explicit $r_k$ formula of [Linear §1](Linear.md#1-statement-and-numerical-choices)
at this cap. A constant nonzero difference has gap one as well.
Thus the distance to the grid is at least $2^{-\beta'}/(uV_Q)$.
Use $t=\beta'+\mathrm{bl}(uV_Q)+2$ above, take the unique floor after
scaling and reduce modulo $u$, also for negative inputs. This bound
can be far larger than the direct ternary guard in Linear §4.

For fixed expressions a single label pass through the shell of $m$
and exact sums over $m!\,3^m$ retain the
[LS-44 §4](../../phase85/Efficient/README.md#4-bit-account-independent-of-the-checker)
and [Early §5](../../phase86/Selection/Early/README.md#5-field-cost-and-comparisons)
upper bounds of $m^{7+o(1)}$ bit time and $m^{2+o(1)}$ space.
For varying inputs of length $s$, even a linear search through the
coefficient list per slot and schoolbook operations on
$O(s+m\log(m+2))$ bits add at most $O((s+m\log(m+2))^3)$ time for
the two truncated forms and their ratio, apart from requested output
formatting. Each slot uses a constant number of long multiplications
and divisions after the lookup. The precision gain does not improve
the exponent in the numerical slot index. At late labels even the
integer part of the reciprocal can demand doubly exponential output
length, as in [LS-49 §7.2](../../phase85/Field/README.md).

## 4. A cancellation and a boundary in the same example

**Finite certificate with a paper tail argument.** Take
$D=11\cdot3^{11}$ and $Q=DW_1-2$. On Early the truncation through 11
vanishes exactly. Through 15 it becomes $22/(15\cdot81)>1/64$ and
later terms are nonnegative. On LS-44 the same form is between
$-2$ and $-1$ by the birth bound. Since $22/1215>2^{-6}$, the closed gap with $\beta=6$ works on both.
For $P=1,t=20$ the preceding prescription gives $m=54$.
[Early §2](../../phase86/Selection/Early/README.md#2-early-and-the-first-strict-choice)
gives exactly slots $11,15,21$ for label 1 through 54. LS-44 has none.

Save the following as `example.py` in a temporary directory and run
`python3 -I -B example.py` and `python3 -I -B -O example.py`.

~~~python
from fractions import Fraction as F

def check(ok):
    if not ok:
        raise ArithmeticError

d = 11 * 3**11
t = 20
m = t + 2*6 + (2*d).bit_length()
check(m == 54)
for name, slots, sign in (("Early", (11, 15, 21), 1), ("LS-44", (), -1)):
    R = sum((F(2*d, j*3**j) for j in slots), F(-2))
    E = F(d, (m+1)*3**m)
    check(sign*R-E > F(1, 64))
    lo, hi = 1/(R+E), 1/(R-E)
    check(lo < hi and hi-lo < F(1, 2**t))
    a, b = (x*2**t // 1 for x in (lo, hi))
    if sign > 0:
        check(a == b)
    else:
        check(R == -2)
        check(a+1 == b and 2**t/R == b)
    print(name, m, a, b)
check(F(2*d, 11*3**11)-2 == 0)
~~~

Both modes on Hail with Python 3.14.4 gave the two endpoint floors
after multiplication by $2^{20}$.

~~~text
Early 54 57853307 57853307
LS-44 54 -524289 -524288
~~~

On Early the floor is settled. On LS-44 the symmetric enclosure
straddles the grid point $-1/2$ even with a tiny width. The true
$Q>-2$ because label 1 occurs later, hence $1/Q<-1/2$ and the floor
is the lower candidate $-524289$. Absolute precision alone would
have missed the strict side of this boundary. No late choices were
computed in this check.

The proofs use the selectors at base
`fb8d7fbefbe091c517bdfbc01f02783171a3085d`.
They are paper arguments. Cross-model review is not independent
human peer review.
