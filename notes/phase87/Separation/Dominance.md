# Direct separation for linear forms in the odd logarithm series

**Paper proof.** Fix the zero-background [LS-44 selector](../../phase85/Efficient/README.md)
or the [Early selector](../../phase86/Selection/Early/README.md) first. Let
$a_m=2/(m3^m)$ for positive odd $m$, and let $W_i$ sum the weights at slots
of label $i$. Collect repeated labels in $F=a_0+\sum_i c_iW_i$ with integer
$a_0,c_i$ and finite support. Write $b_m=c_{\lambda(m)}$, using zero for
unspecified coefficients. The sum of the weights is $L=\ln 2$.

For a homogeneous form whose first nonzero slot is $m$, let $c=|b_m|$,
and let $B$ bound the magnitudes of the later coefficients opposing the
sign of $b_m$. If $0<B\le8c$, the sign is the sign at $m$ and

~~~math
 |F|>a_m\left(c-\frac B8+\frac{9B}{8(4m+10)}\right).
~~~

At $B=0$ the lower bound is $ca_m$ inclusive. The equality case $B=8c$
has margin of order $a_m/m$. The best bound using only the slot weights
and an interval of coefficients is below. An exact rational cluster
can replace the leading slot, including at larger heights. These bounds
complement [LS-54 §§3–5](../../phase86/Separation/README.md) and
[LS-60 §1](../../phase86/Separation/Transfers.md), which use an analytic
argument for general polynomials. The direct proofs use neither a
Weyl sum nor a numerical approximation to $F$.

## 1. Sharp signed bounds and the constant

Write $T_m=\sum_{j\ge1}a_{m+2j}$ and $R_m=T_m/a_m$. Then

~~~math
R_m=\sum_{j\ge1}\frac{m}{m+2j}9^{-j}<\frac18,\qquad
T_m<\frac98 a_{m+2}=\frac{1}{4(m+2)3^m}.
~~~

After multiplying the form by the sign of $b_m$, the exact worst lower
endpoint inferred from $-B\le b_{m+2j}\le C$ is $ca_m-BT_m$, and the
upper endpoint is $ca_m+CT_m$. Both are attained in the independent-slot
model. In an unrestricted labeling model where each label must recur,
one can approach the endpoints with a long extremal prefix and an
all-label continuation. For a fixed selector its actual assignments
or block constraints can narrow the interval. A zero endpoint is strict
if any later coefficient differs from the extremal value for that
endpoint. In particular an omitted zero class occurs infinitely often
on both selectors.

The identities $\sum j9^{-j}=9/64$ and $\sum j^2 9^{-j}=45/256$
give the sharp asymptotic order of the equality margin. Apply strict
convexity of $x\mapsto1/x$ with weights proportional to $j9^{-j}$:

~~~math
\frac{9}{4m+10}
<1-8R_m=16\sum_{j\ge1}\frac{j}{m+2j}9^{-j}
<\frac{9}{4m}.
~~~

This proves the stated margin. For arbitrary accuracy in $R_m$ sum
any finite number of its terms and bound the remainder by the geometric
tail. If the first possible opposing slot is $m+2h$, only $j\ge h$
can contribute, with sum of their normalized weights less than
$m9^{1-h}/(8(m+2h))$.

Eight is the largest uniform integer height for the first-sign argument
with leading coefficient 1 and unrestricted slots. Taking $-9$ at
$23,25,27,29$ overwhelms a leading $1$ at slot $21$. Also $9R_m>1$
for every odd $m\ge21$, by the upper bound on $1-8R_m$.
In fact such a first term can be canceled exactly in the unrestricted
model with digits $0,-1,\ldots,-9$. Start with residual $a_m<9T_m$.
At slot $n>m$ subtract $k a_n$, taking $k$ to be the lesser of 9
and the floor of the current residual divided by $a_n$. If $k<9$,
the new residual is below $a_n<9T_n$. If $k=9$, the preceding
bound $9(a_n+T_n)$ on the current residual gives the same invariant
with a weak inequality. The residual tends to zero. Keeping a
finite prefix and appending all labels recurrently yields
arbitrarily small absolute values even with prescribed first slot
and bounded coefficients. This obstruction concerns unrestricted
streams with the same weights.

For a constant term use the exact prefix $r=a_0+2b_1/3$. A nonzero
$r$ has $|r|\ge1/3$. With $1\le H=\max_i|c_i|\le8$ the ignored mass is
less than $H/36$, so $F$ has the sign of $r$ and $|F|>1/9$.
If $r=0$, restart at the first occupied slot after 1. For the two
selectors a nonzero collected coefficient guarantees such a slot.
It lies at most at the maximum of 3 and the largest birth among
supported labels, since label zero occurs at 3. A form without class
coefficients uses its integer value. At higher height one can still
use the exact constant-prefix margin with the opposing tail bound.
When the first occupied slot is $m>1$ and $a_0\ne0$, the sign of the
constant is certified as soon as $9Ha_m/8\le|a_0|$.
In particular, for collected height $1\le H\le8$, if $m_*$ bounds
both the births of the supported labels and slot 3, one common
strict bound for nonzero forms is
$\min\{1/9,\,9a_{m_*}/(4m_*+10)\}$. The relevant expression decreases
with the slot and is weakest at leading magnitude 1 and opposing
height 8.

## 2. Clusters and cancellation

Through odd slot $u$ compute the rational prefix $r_u=n_u/D_u$ in
lowest terms, including the constant. A clearing denominator is the
least common multiple of $m3^m$ for occupied slots $m\le u$, with the
empty least common multiple taken as one. If all subsequent coefficients
through $v-2$ are zero, for odd $v>u$, the remaining mass is strictly
less than $9a_v/8$. When $r_u\ne0$, take $B$ to bound the subsequent
opposing coefficients. A nonnegative margin certifies the sign if
$B>0$ and gives

~~~math
 |F|\ge |r_u|-\frac{9B}{8}a_v .
~~~

The inequality is strict for $B>0$. For a positive numerical lower
bound use a strictly positive margin or sharpen the tail. A sufficient
lattice test is $(9B/8)a_v\le1/(2D_u)$, which gives
$|F|\ge1/(2D_u)$. If $r_u=0$, restart at the first surviving slot or
accumulate another cluster. Subtracting a rational boundary only
adds its exact denominator to the prefix calculation.

More generally, an upper bound $T$ for the potential suffix mass
and a coefficient range $[-B,C]$ with $B,C\ge0$ give
$[r_u-BT,r_u+CT]$. On a complete block with a prescribed multiset of
coefficients, match the largest weight to the smallest coefficient
for the minimum, and to the largest for the maximum. Swapping
inverted pairs proves both rules. Independently optimizing each
block gives the exact extrema over the product of permutation spaces
by absolute convergence. These are also bounds on the selected stream.
Use the exact sums of disclosed blocks and an envelope for the
unexamined ones.

The primitive positive multipliers in a canceling pair at $m,m+2$
are $m/g$ and $9(m+2)/g$, where $g=\gcd(m,18)$. This follows by
reducing $a_m/a_{m+2}$. In particular $a_9=11a_{11}$. At height
nine the exact near-cancellation is $a_m-9a_{m+2}=2a_m/(m+2)$.
After exact cancellation one can insert an arbitrarily long zero gap
in the unrestricted labeling model. Also the generic lattice
safeguard need not succeed just by moving the cut. If odd
$u\equiv1\bmod 3$, including slots $u,u-2$ in the common denominator
forces it to be at least $u(u-2)3^u$. Its product with the geometric
tail bound $1/(4(u+2)3^u)$ grows without bound. A reduced denominator
or a larger numerator can still make the cluster usable. The full
signed interval search eventually succeeds for a nonzero form since
the diameter tends to zero.

## 3. Coding and a uniform linear fallback

Use $s(n)=2\max(1,\operatorname{bl}(n))+1$ bits for a natural $n$,
writing $1^k0$ followed by the $k$-bit binary numeral, with $k=1$
for zero. A signed integer adds a sign bit. Encode $d$ distinct
ordered labels, a term count $t$, and each nonzero coefficient and
its exponent tuple in $(z,x_1,\ldots,x_d)$. Each tuple here has
zero $z$ exponent and total degree at most one. The dimension and
labels cost $s(d)+\sum_i s(i)$ bits, the term count costs $s(t)$,
and term $c$ costs $1+s(|c|)+3(d+1)$ bits. Clear rational
coefficients by a positive common denominator $D$, and divide the
separation for the integral form by $D$.

LS-44's internal template instead uses unary fields. A natural $k$
costs $k+1$ bits. The signed code uses $k(c)=2c$ for $c\ge0$ and
$-2c-1$ otherwise. A polynomial with $t$ affine terms costs
$t+1+\sum_c(k(c)+1+d+1+e_c)$ bits, where $e_c$ is the total degree
of the term. Append $d+6$ bits for denominator one and one for
cutoff zero. A string $s$ has template index
$2^{|s|}+\mathrm{int}_2(s)+1$ including the initial projection.
For $x_1-1$ this gives 21 bits and index 3,814,065. The published
uniform budget is deliberately larger.

| Charge | LS-54 §5 fixture | Scalar linear specialization |
|---|---|---|
| Birth and witness | $J=2$ covered by shell $[3(1+J)]^3$ in the bound | Supported class and omitted zero class through $J\le I+1$ |
| Coding | $m=S=4$, $c=29$, $\ell=59$, syntax onset at most $2^{60}$ | First template, the projection, with scalar columns $v_i=c_i$ |
| Derivative and gap | $G=T=4$, $Y=1$ from degree zero | $G=1,T=0$ and an integer slope difference of modulus at least one |
| Grid | $2/r$ after admission | Same bound with integer columns admitted once $K\ge H$ |
| Mean and restoration | $D_*=8$, $U=289380$, $Z=21718127$ | $D_*=2H$, $U=1380+72000H$, $Z=103677+5402570H$ |
| Absolute separation | $M=16\cdot3^{694980064^{24}}$ and $M+2$ bits | Same test with the scalar parameters |

The last column specializes [LS-54 §2](../../phase86/Separation/README.md)
with $d=1$, $A=H$, $J=I+1$, $G=1$, $T=0$, $Y=1$, $b=2$ and $g=4$.
There is no template delay for the projection. An integer constant
has no effect on any of the binary phases. On Early the cutoff
exceeds the restart at 729, so apply [LS-60 §1](../../phase86/Separation/Transfers.md).
For $H\ge1$, $Z<6000000H$ gives a sufficient precision exponent

~~~math
\beta=16\cdot3^{\max\{[3(I+2)]^3,(192000000H)^{24}\}}+2 .
~~~

At $M=\beta-2$ the restored full average has modulus at most $1/4$.
If $|F|\le2^{-M-2}$ then the last tested shift still has absolute
turn at most $1/8$, making the real average greater than $1/2$.
The linear bound has one exponential in the numeric parameters and
at most two in the encoded length. The former recursion already
has finite exponential height in degree one. The savings here are
the projection syntax and the scalar mean and schedule costs.

For $qW_i-p$ the bound uses $H=q$ independently of $p$. Dividing by
$q$ gives $|W_i-p/q|>2^{-\beta}/q$. This is of the form
$2^{-3^{O_i(q^{24})}}/q$ for fixed $i$. The argument leaves a
power lower bound in $1/q$ open. The birth slots tend to infinity
with $i$, so at any fixed $q$ the choices $p=0$ and $i\to\infty$
rule out a strictly positive lower bound uniform in the index.
A fixed-index irrationality exponent with its own denominator
cutoff is a different question. A first test for a stronger result
would be to control reduced prefix denominators and opposing tails
together at cuts depending on $q$.

## 4. Guards and actual work

Take nonnegative integers $\beta,t$ for the gap exponent and target bit count.
Replace a supplied negative gap exponent by zero, weakening the gap to one.
This is needed for $\delta^{-1}\le\delta^{-2}$ in the combined guard.
Suppose $|Q|\ge\delta=2^{-\beta}$ and $|P|\le S$, for example
$S=|a_0(P)|+\max_i|c_i(P)|$. For exact partial-sum approximations
with both absolute errors at most $\varepsilon\le\delta/2$,

~~~math
\left|\frac{\widehat P}{\widehat Q}-\frac{P}{Q}\right|
\le 2\varepsilon(\delta^{-1}+S\delta^{-2}).
~~~

Thus $p=t+2\beta+\operatorname{bl}(4(1+S))$ bits of form accuracy
suffice for quotient error below $2^{-t}$. For an interval $[l,h]$
with $lh>0$ the reciprocal interval is $[1/h,1/l]$ with width
$(h-l)/(lh)$, also when both endpoints are negative. For a ratio,
take the extrema over the four endpoint ratios. An interval
crossing zero gives no finite reciprocal enclosure. A zero
denominator is a pole at the operation where it occurs. The
independence results for both selectors ensure that a nonzero
collected rational linear form does not have value zero.

For a radix boundary at $k/u$, $u=b^n$, test $uP-kQ$. A separation
$\eta$ for that form and $|Q|\le S_Q$ give distance at least
$\eta/(uS_Q)$. Alternatively certify identical floors after scaling
the two endpoints of the signed quotient enclosure by $u$. If a
boundary form vanishes formally, use exact rational output. The
heights of boundary forms may exceed the dominance range.

An odd cutoff $u\ge p+\operatorname{bl}(\max(1,H))$ gives
form error below $2^{-p}$ by $HT_u$. The reciprocal's absolute
condition number is $1/|Q|^2$, and its relative condition number
is one. Evaluating $Q$ from relative errors in the constituents can
still incur cancellation proportional to
$(|a_0(Q)|+\sum_i|c_i(Q)|W_i)/|Q|$.

[LS-44 §4](../../phase85/Efficient/README.md) gives
$u^{7+o(1)}$ bit time and $u^{2+o(1)}$ space for a history pass.
Early inherits these bounds after its finite initialization and
restart. All slot denominators through $u$ divide
$3^u\operatorname{lcm}(1,\ldots,u)$, which has $O(u)$ bits.
For powers of two, the quotient of successive integer LCMs at
$2^j$ and $2^{j-1}$ divides $\binom{2^j}{2^{j-1}}$, by the
factorial valuations at prime powers in $(2^{j-1},2^j]$.
Summing their bit bounds and rounding the cutoff up to a power
of two proves the claim. For a fixed number of forms, a common
denominator pass takes $O(u)$ integer operations on words of
$O(u+\operatorname{bl}(H)+\operatorname{bl}(|a_0|+1))$ bits,
with bit cost at most quadratic in the word length per operation
using grade-school arithmetic and quadratic gcd. Account separately
for construction, input parsing, coefficient lookups and output length.
These bounds use the numeric slot and precision, which can be
exponential in their encoded lengths. A smaller guard does not
by itself speed up the selector.

## 5. Actual selectors and replay

On LS-44 put $N=3^{216}$ and $m=N+2$. On both selectors the first
two permutations at shell 216 are $01,01$. In every test the first
block is in the lower disclosure and has zero forecast. At the
second block the two forecast vectors average to the zero parent
and are opposite, so their squared scores tie. This argument
includes Early's extra old column. In LS-44, $W_1$ starts at $m$,
with second term at $m+4$ and any later term at or after $m+6$.
The same holds for Early's tail of class 1 from shell 216. Either
such tail $E$ satisfies

~~~math
1+\frac{m}{81(m+4)}\le\frac E{a_m}
<1+\frac{m}{81(m+4)}+\frac{9m}{8\cdot729(m+6)} .
~~~

This certifies $\lfloor100a_m/W_1\rfloor=98$ on LS-44 using $N$
as a 343-bit integer and never forming $3^m$. An absolute-error
approximation to the unscaled $1/W_1$ must write an integer
part of $\Theta(N)$ bits. For an absolute-error evaluation via
§4 one may use $\beta=2m+\operatorname{bl}(m)$ since $W_1\ge a_m$.
Births for general positive $i$ occur
at shell $[3(i+1)]^3$ on LS-44, with the same rule on Early
for $i\ge3$. This gives $qW_i\to0$ for any fixed $q$.

Early's class 1 has exactly three initial slots $11,15,21$
before shell 216. Put $P_*/Q_*=a_{11}+a_{15}+a_{21}$ in lowest
terms. The actual positive residual $Q_*W_1-P_*$ is exactly
$Q_*E$ for the tail above. Here $P_*=12512666$ and
$Q_*=12081707949465$ (44 bits). Its unscaled reciprocal has the
same output-length obstruction as $1/W_1$ on LS-44. In contrast
the reciprocal of Early's unshifted class sum admits $\beta=20$.
Retaining just the first slot in the
subtracted rational gives the modest control

~~~math
(11\cdot3^{11})W_1-2=(11\cdot3^{11})(a_{15}+a_{21}+E).
~~~

The latter positive denominator admits $\beta=6$. For target error
$2^{-20}$ in the reciprocal, §4's uniform accuracy budgets are
64 bits for the unshifted Early reciprocal and 36 bits for the
single-slot control, since the numerator is one. The checker also
certifies these reciprocal values by intervals taken directly at
slot 101, where no late shell work is needed.

The checker exhausts the 216 shell-two completions with rational
Machin and direct Taylor sums and recovers all three greedy choices.
It computes reciprocal floors for Early $W_1$ and the single-slot
control, and independently reproduces the LS-44 $W_0$ reciprocal of
LS-54 §5 at two cuts and on its dyadic approximation. At the same
scale the floors of $10^{10}/W_0$ are 14426950408 for LS-44 and
14426973992 for Early. The checker also tests a negative denominator.
It derives the §5 symbolic constants without
materializing the final scale. These are finite computations.
Cross-model review is not independent human peer review.

Base **90e2b497e79f985eae9718085112eb0fa12d9626**, tree
**73474434db33eda8664c182ddb5f3aca87d7ee5a**. Copy
[checker.py](checker.py) and [expected.txt](expected.txt) to a fresh
scratch directory on Hail and run

~~~sh
set -eu
python3 -I -B checker.py > plain
python3 -I -B -O checker.py > opt
cmp plain opt
cmp plain expected.txt
sha256sum checker.py plain opt expected.txt
~~~

Both modes exited zero on Hail under Python 3.14.4, in 0.34 s
and 0.38 s respectively. The 591 LF output bytes matched
[expected.txt](expected.txt). The output SHA-256 is
**803276c42d912c39751ebf9160c6f8898737c4a6e963fe55c512bfe2b408ceb3**.
