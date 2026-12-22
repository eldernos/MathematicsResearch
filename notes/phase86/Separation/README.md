# How many bits suffice to separate a polynomial from zero?

**Paper proof.** Fix the zero-background [LS-44 selector](../../phase85/Efficient/README.md)
at [the dispatch base](Interface.md). Write $L=\ln 2$ and
$W_i=\sum_{\lambda(m)=i}2/(m3^m)$ over positive odd $m$, so $\sum_iW_i=L$.
For **every** choice of distinct labels $i_1,\ldots,i_d\le I$ and
every nonzero integer polynomial $P$ of total degree at most $D$ and
coefficient height at most $H$,

$$
 |P(W_{i_1},\ldots,W_{i_d})|\ge 2^{-B(d,D,H,I)}.
$$

Section 3 gives $B$ by primitive recursion with no call to the selector,
no enclosure of $P(W)$ and no zero oracle. It also gives a version allowing
$L$ as one additional variable, using [an elementary exponential estimate](Log.md).
Section 4 gives a precision for every defined quotient and every radix
boundary. For a fixed nonconstant rational function of the leaves over
$\mathbb Q(L)$, any rational $0<\epsilon\le1$ admits an explicit cutoff
above which $(n+\lceil\epsilon n\rceil)\log_2 b$ bits plus fixed guards
suffice for the first $n$ fractional digits in base $b$.

These bounds are very large. Even the linear example in §5 uses an exponent
far beyond a birth-time estimate. There is no speedup claim, Lean verification
of this argument, priority claim or benchmark change. Cross-model review is
not independent human peer review.

## 1. What was known and what is encoded

[LS-49 §§2–7](../../phase85/Field/README.md) proves symbolic nonvanishing,
a decision procedure and fixed-expression evaluation. Its preliminary
precision was obtained by doubling until divisor intervals excluded zero.
Its §7.3 gives eventual twice-length extraction via digit frequencies.
Here is a baseline even for a uniform bound. Enumerate the finite lists of
distinct indices and nonzero coefficient tables in the box. For each,
evaluate on shrinking rational enclosures using the odd series through
slot $p+2$ and tail $3^{-(p+2)}/(p+3)$. Stop when each interval misses
zero, take the minimum distance and round down to a power of two.
Termination follows from LS-49 and continuity. One can likewise maximize
over all defined trees of bounded encoding length. This gives no growth
estimate by itself. We replace the stopping test by **one bounded Fourier
test at each degree**. Only the bounds in [LS-44 §§1–6](../../phase85/Efficient/README.md)
are needed from that construction.

All parameters are integers, $D,I,d\ge0$, $H\ge1$. Use binary numerals
with no redundant leading zeros, an explicit sign for signed integers and
delimiters or a length prefix. For instance prefix each magnitude of bit
length $k$ (zero has length one here) by $1^k0$. Encode a polynomial by
dimension, label list, term count and a lexicographically ordered list of
nonzero signed coefficients and nonnegative exponent tuples, combining
equal monomials first. Height means maximum absolute coefficient.
Trees use fixed distinct four-bit prefix tags for rational, leaf, $L$,
sum, difference, product, quotient and power, with a reduced signed
numerator and positive denominator, label or natural exponent as applicable.
Count every occurrence and every bit. This external encoding differs from
the selector's unary templates. Repeated labels denote the same variable.

Clear rational denominators by a common positive integer $c$. A bound for
$cP$ costs an additional $\operatorname{bl}(c)$ bits for $P$, where
$\operatorname{bl}(u)$ is the bit length of a positive integer.
For coefficients in $\mathbb Q(L)$, encode ratios of integer polynomials
in a formal $z$, check denominators symbolically and multiply through by
their product $C(z)$. Use the **expanded** degree and height, including
$z$, for $CP$. Pay $\operatorname{bl}(\|C\|_1)$ extra bits since
$|C(L)|\le\|C\|_1$ (sum of absolute coefficients). [Log.md](Log.md)
certifies that the formally nonzero denominators survive.

## 2. An integer cutoff for a full average

Here are the constants used throughout. Let $d\ge1$, $A\ge1$,
$v_i\in[-A,A]^d\cap\mathbb Z^d$, $X=\sum_i v_i W_i$, $F=dA$.
Use an LS-44 template $f$ of code length at most $\ell$,
gradient and Hessian norm bounds $G,T$ on the box (nonnegative integers),
and a witness
$|\nabla_x f(X)\cdot(v_u-v_v)|\ge1/Y$ for $u,v\le J$, $Y\ge1$.
Here and below the template freezes $z=L$. Fix integers $b,g\ge2$.
Define $\mathcal M(d,A,J,\ell,G,T,Y,b,g)$ by

$$
\begin{aligned}
 D_* &= \max(1,2FG),\\
 U &= 2(18+36(9+8Y)+(b+4)(3000D_*+10)),\\
 Z &= 12+1080D_*+100+75U+25(2A+1)^d
          +40(1+9GF+27TF^2),\\
 K_0 &= \max(6,d,A,3(1+J),12TF^2Y,(4bgZ)^8),\\
 r_0 &= \max(K_0^3,2^{\ell+1}),\qquad
 \mathcal M=4g\,3^{r_0}.
\end{aligned}
$$

Then for **every** $M\ge\mathcal M$,

$$
 \left|M^{-1}\sum_{0\le n<M}\exp(2\pi i b^n f(X))\right|\le 1/g.
$$

**Check against LS-44.** For $r\ge r_0$, $N=3^r$,
$K=\lfloor\sqrt[3]r\rfloor$, $w=\lfloor K/3\rfloor$.
We have $w>J$, $K\ge d,A$, $r\ge b,216$ and all strings of length
at most $\ell$ occur among the $r-1$ binary strings following the
projection. The restriction to the first $w$ columns covers every
earlier label. The slope variation bound $6TF^2 3^{-N}/N\le1/(2Y)$
holds since $N\ge K$. This uses the actual point only to bound
the slope gap, never to condition the completion law.

In LS-44 §3 the centered retained prefix costs at most $2/r$ in units of
$N$. To recover the true sum, charge $10r/N$ for omissions (§1),
the moving-block mean bound of §5 with $h=1$, $\delta=1/(4Y)$,
and the truncation and linearization errors of §6. In detail the full
cost is at most

$$
 \frac2r+\frac{10r}{N}
 +(1080D_*+100+15\sqrt{5U})K^{-1/8}
 +5\sqrt{(2A+1)^d/w}
 +40(3^{-N}+9GF3^{-K}+27TF^2 3^{-N}9^K/N).
$$

The first two terms sum to at most $12/K$ since $N\ge r^2$.
Use $w\ge K/5$, $9^K\le N$, $3^{-K}\le1/K$ and
$\sqrt{5U}\le5U$. The result is at most $ZK^{-1/8}\le1/(4bg)$.
This step needs the nonzero real frequency mesh in LS-44 §5 even at
base two. Small centered sums alone allow all the original phases to be one.

With $\alpha=\log_3 b>1/2$, at most $2\cdot3^{r_0}$
starts precede these shells, including shift zero. Up to the last
possibly partial shell the sum of shell scales is at most $3\alpha M/2$
when any tested shell occurs. Divide by $M$ and use $\alpha<b$ to
get $1/(2g)+3/(8g)<1/g$. All estimates hold for the same computed stream.

**Template accounting.** For degree $D$ and height $H$, put

$$
 m=(D+1)^{d+1},\qquad S=mH,\qquad
 c=1+m(2H+D+d+3).
$$

A polynomial takes at most $c$ bits internally. Its term count costs
at most $m+1$, a signed coefficient at most $2H+1$ and the $d+1$
exponents together at most $D+d+1$. Indeed the length is
$\sum_{j=0}^d(e_j+1)=d+1+\sum_j e_j$ and the **total** degree
condition gives $\sum_j e_j\le D$. The box count $m$ bounds the
number of terms, but only monomials in this simplex are encoded.
At $d=D=H=1$ the longest collected polynomial uses $1,z,x_1$
with coefficients one. It takes 21 bits. Two copies with cutoff
index 2 take 45 bits, below the 61-bit budget. The product $zx_1$
has degree two and is excluded. Two polynomials and cutoff index
$j$ therefore take at most $2c+j+1$. On the box each polynomial has
bounds for value and sums of absolute first and second partials

$$
 (V,G,T)=SA^D(1,D,D^2).
$$

Indeed each differentiation costs at most a degree factor after summing
over coordinates. For a polynomial alone take denominator one, $j=0$.
The regularized inverse is exactly one there, including equality at
the seam. The selector may use larger internal bounds for its rounding.
Only true derivatives enter the restoration estimate above.

## 3. Degree recursion and the affine chart

First consider a more general input with $d,A,J$ as in §2. Suppose the
differences of columns among labels $0,\dots,J$ span **all** column
differences. After selection the columns may even be chosen using the
whole stream. The estimate needs this finite witness bound, without
requiring the infinite array to be computable.

Choose an anchor $a\le J$ and form a matrix $U_0$ of independent
$v_i-v_a$ by greedy exact elimination through $J$. Test the restriction

$$
 R(z,t)=P(z,zv_a+U_0 t).
$$

This is a finite integer calculation. For total degree $\le D$,
$\|R\|_1\le S(2(d+1)A)^D$ by substitution, and
$\|R(z,0)\|_1\le SA^D$. The columns give independent coordinates
on the affine space at $L$, since $X-Lv_a$ lies in their span
by absolute convergence. If coordinates are wanted, invert a nonsingular
row minor and ignore the other rows. The bound uses no inverse.
A nonzero $R$ stays nonzero as a polynomial in $t$ at $L$ by
[the coefficient estimate](Log.md), applied to a nonzero coefficient.
If $R=0$ the original value is exactly zero.

Use mode $q=1$ in general. Mode $q=0$ is available when the anchor
column is zero and $P$ has no $z$. Let $\mathcal L(D,h)$ denote
the exponent from [Log.md](Log.md). At fixed $d,A,J,q$ define
$E(D,H)$ as follows, recomputing $S,c,G,T$ from §2 at each call.

* Set $E(0,H)=0$.
* For $D\ge1$ put $E_c=0$ in mode zero and
  $E_c=\mathcal L(D,SA^D)$ in mode one. Set

$$
\begin{aligned}
 H' &= 2AdDH, \qquad Y=2^{E(D-1,H')},\\
 M &= \mathcal M(d,A,J,2c+1,G,T,Y,2,4),\\
 E(D,H)&=\max(E_c,M+2).
\end{aligned}
$$

**Claim.** If $R\ne0$ then $|P(L,X)|\ge2^{-E(D,H)}$.

**Proof.** Degree zero gives a nonzero integer. If $R$ is independent
of $t$, use $R(z,0)$ and $E_c$. In mode zero this is the nonzero
integer $P(0,0)$. This case includes rank zero.

Otherwise some $\partial_{t_k} R$ is nonzero in characteristic zero.
It is the restriction of the integer polynomial
$P'=(v_i-v_a)\cdot\nabla_x P$ for that basis column. Its degree is
at most $D-1$, and each output coefficient sums at most $d$ terms of
size at most $2ADH$. Thus the induction hypothesis gives precisely
the gap $1/Y$ at the chosen point. Apply §2 with $f=P$, even if
$P(L,X)$ might a priori be zero. If $|P(L,X)|\le2^{-M-2}$, the
**largest** tested shift $M-1$ still gives absolute turns at most $1/8$.
Every real part is then at least $\cos(\pi/4)>1/2$, contradicting
the full average bound $1/4$. This proves the claim. No estimate on
the value being separated entered the choice of shell.

**Specialization.** Set $A=1,J=I+1$, take $v_{i_k}=e_k$, every other
column zero, and anchor at $I+1$. Even if label zero occurs in the
list, the matrix can be the identity. Thus $B(d,D,H,I)=E(D,H)$ in
mode zero. Write $B_L$ for mode one with an extra formal variable.
For $d=0$ use $B=0$, $B_L=\mathcal L(D,H)$. For the identity chart
one may replace $H'$ by $DH$ since each chosen derivative has one term
per coefficient. All parameters in the displayed default bound are
independent of the particular coefficients and labels inside their caps.
The formulas use bounded integer arithmetic operations, powers and
factorials with a degree recursion (equivalently compute all successive
heights first and unwind the finite list). They are primitive recursive.

**Limit on uniformity.** Dropping $J$ without any replacement fails
already for a single nonzero column at an arbitrarily late label.
For an arbitrary program returning columns, a finite initial segment
need not certify the full span. For the all-ones row $X=L$, the
restriction of $x-z$ is zero and $x$ restricts to $z$. There is
no cancellation witness. No conclusion here settles normality or
digit frequencies for the unchanged logarithm.

## 4. Explicit evaluation and radix boundaries

Follow [LS-49 §3](../../phase85/Field/README.md) inside out. Keep
an integer polynomial pair $P,Q$ without cancellation, starting from
the numerator and denominator of each rational, or a variable over one.
Use cross multiplication for addition and subtraction, componentwise
products, and invert the second pair at division **after** checking its
numerator for formal zero. Check the base of every power, including
exponent zero. Apply the same rules on the chart for column inputs,
testing restrictions for zero. Below we state the cost for class leaves.

For a defined pair use common caps $D,H$ and the §2 count $S$.
Write $\beta=B$ or $B_L$ at these caps as appropriate,
$\delta=2^{-\beta}$ and $C=\max(1,DS)$.
Approximate each input within $2^{-p}$ by its partial sum through
slot $p+2$, rounded **down** on the grid $2^{-p-1}$, still in $[0,1]$.
The series tail is below $2^{-p-1}$. Compute the two polynomials
exactly on these dyadics. Both errors are at most $C2^{-p}$ by
the gradient bound on the unit cube. Thus for

$$
 p=t+2\beta+\operatorname{bl}(2C(1+S)),\qquad t\ge0,
$$

$|\widehat Q|\ge\delta/2$ and

$$
 \left|\widehat P/\widehat Q-P/Q\right|
 \le 2C2^{-p}(\delta^{-1}+S\delta^{-2})<2^{-t}.
$$

Use the exact rational center plus or minus $2^{-t}$ for an enclosure.
For a final dyadic approximation to $2^{-n}$ take $t=n+1$ and round
the center down at $n+1$ fractional bits. The polynomial values have
common denominator $2^{D(p+1)}$ and scaled absolute numerators at most
$S2^{D(p+1)}$. This is a direct alternative to determining the preliminary
interval parameters of LS-49. It preserves the fixed-expression
$n^{7+o(1)}$ time and $n^{2+o(1)}$ space upper bounds of LS-44/49
by using a single label pass for the fixed leaves and polynomially many
elementary bit operations of degree at most three for the rounded sums
and fixed arithmetic (for example sum through slot $p+2$ with common
denominator $(p+2)!\,3^{p+2}$). It gives no small uniform cost in tree size.

**Size alone.** If the input has $s\ge1$ bits, $d\le s$,
$I<2^s$ (use zero for an empty list). Initialize $D_0=1,H_0=2^s$.
For $s$ rounds replace
$(D_j,H_j)$ by $(2^s D_j,2H_j^{2^s})$.
These bound total degree and coefficient one-norm for each component
through depth $j+1$, by submultiplicativity and the two cross products.
They also cover binary powers and zero exponents. Use the resulting
caps for all nodes, padding with unused variables if needed, or maximize
over $0\le d\le s$ with $I=2^s$. Thus the bit budget can be fixed
before inspecting any divisor. Actual expanded data usually save much more.

**All positions, including the coefficient field.** Output rational values
by exact Euclidean division, with terminating zeros. Otherwise put
$x=P/Q$, $b\ge2$, $n\ge1$, $u=b^n$ and
$K=u S2^\beta+1$. A nearest integer $k$ to $ux$ has $|k|\le K$.
The polynomial $uP-kQ$ is formally nonzero by irrationality,
with height at most $(u+K)H$. Put $\beta'$ equal to the corresponding
$B$ or $B_L$ with just this increased height. Then

$$
 \operatorname{dist}(x,u^{-1}\mathbb Z)\ge 2^{-\beta'}/(uS).
$$

Use $t=\beta'+\operatorname{bl}(uS)+2$ above, so even the enclosure
width is smaller than that distance. Take the unique floor of $ux$
and reduce modulo $u$ for the fractional digits, including negative
values and leading zeros. This terminates also for irrational
$\mathbb Q(L)$ outputs. Their normality verdict stays **OPEN_F**.

**Eventually near one bit of precision per binary digit.** Suppose the
formal quotient depends on some class variable $x_i$. The polynomial
$R_i=Q\partial_iP-P\partial_iQ$ is nonzero for some $i$, by the
one-variable quotient rule in characteristic zero (reduce the fraction
first to see that a vanishing derivative forces both coprime factors
to divide their derivatives). Take $D\ge1$ and let $\rho$ be the
separation exponent at degree $2D$, height $2DS^2$, same labels
and mode. This covers $R_i$ by the coefficient one-norm bound.
Use the LS-44 regularized fraction with $j=\beta+1$,
$a=2^{-j}$, so it agrees locally with the quotient. Its gap against
the spare zero column is at least $1/Y$ with $Y=S^2 2^\rho$.
For explicit derivative bounds put $G_0=DS,T_0=D^2S$ and use
[LS-44 §2](../../phase85/Efficient/README.md) on the unit box,

$$
\begin{aligned}
 V_1&=7/a,\quad G_1=17G_0/a^2,\quad T_1=38G_0^2/a^3+17T_0/a^2,\\
 G_*&=G_0V_1+SG_1,\qquad T_*=T_0V_1+2G_0G_1+ST_1.
\end{aligned}
$$

For rational $0<\epsilon\le1$ set $g=\lceil16/\epsilon\rceil$ and

$$
 n_0=\max\bigl(\lceil8/\epsilon\rceil,
 \mathcal M(d,1,I+1,2c+j+1,G_*,T_*,Y,b,g)\bigr).
$$

Let $n\ge n_0$, $h=\lceil\epsilon n\rceil$. If $x$ were within
$b^{-n-h}$ of $k/b^n$, then at shifts $n,\ldots,n+h-3$ the distance
to an integer would be at most $b^{-3}\le1/8$. Since $\cos(\pi/4)>2/3$, the real sum over
all $h$ shifts exceeds $2(h-2)/3-2\ge h/4$ for $h\ge8$.
Yet subtracting the two prefix sums bounds its modulus by
$(2n+h)/g\le3h/16$, a contradiction.
Thus the distance exceeds $b^{-n-h}$. Take
$t=\operatorname{bl}(b^{n+h})+2$ in the quotient rule.
This is an explicit sufficient cutoff. It does not locate the first
actual change of digit or improve the proved time exponent.

## 5. Scale, controls and limitations

* **A symbolic instance.** At $d=D=H=I=1$ in mode zero,
  $J=2$, $m=S=4$, $G=T=4$, $c=29$, $\ell=59$, $Y=1$.
  Thus $D_*=8$, $U=289380$, $Z=21718127$ and
  $B=16\cdot3^{(32\cdot21718127)^{24}}+2$.
  The [checker](checker.py) verifies the dominant term of the maximum
  and the rational cost inequalities without constructing $3^{r_0}$.
  Even $x-1$ is covered. A mere bound on the size of a leaf would
  not generally control such a difference.
* **Births and powers.** For $i\ge1$, put $w=i+1$,
  $N=3^{(3w)^3}$. The first block contains the leaf once and no
  earlier slot does. Thus with $a_m=2/(m3^m)$,
  $a_{N+2(w-1)}\le W_i\le9a_N/8$ by the geometric tail.
  In particular $3N/2<-\log_2 W_i<3(N+2w)$, using
  $2^{3/2}<3<4$ and $m<2^m$. For $W_i^D$ multiply these costs
  by $D$. For $(L-W_0)^D$ the same bounds apply at $i=1$ since
  the complement contains $W_1$ and starts no earlier.
  This is cancellation between order-one inputs. Even over the
  rationals one may choose $k=\lfloor2^p W_0\rfloor$ after
  selection. Then $0<2^p W_0-k<1$, and the unscaled difference
  $W_0-k/2^p$ requires paying the clearing denominator. Taking the
  fractional parts of $jW_0$ for $0\le j\le2^p$ and choosing two
  in the same one of $2^p$ equal half-open bins also gives
  $0<|qW_0-k'|<2^{-p}$ with $1\le q\le2^p$ and $|k'|\le2^p$.
  The dependence on height cannot be dropped.
* **A short actual calculation.** $W_0\ge2/3$ from slot one.
  For $1/W_0$ this gives $\beta=1$ directly. At $t=40$ the §4
  formula gives $p=48$ with $D=H=d=1$. The odd slots through 50
  all carry label zero. The resulting interval proves
  $\lfloor10^{10}/W_0\rfloor=14426950408$, independently checked
  against the series through 100 with both tails bounded. Only this
  finite prefix is certified. No adaptive choice was simulated.
* **Formal tests.** $1/(W_1-W_1)$ stays undefined under a zeroth
  power. The expanded polynomial $(W_0-W_1)(W_0+W_1)-W_0^2+W_1^2$
  is identically zero. $W_0(1+W_0)/((1+W_0)W_0)=1$ is rational,
  while $(L^2-1)/(L-1)=L+1$ is irrational in the coefficient field
  and unclassified here for normality. $L-W_0$ depends on a leaf
  and is absolutely normal by LS-44. For complementary indicator
  columns the chart is $(z-t,t)$, so their sum is the constant
  row and their difference has derivative $-2$. Infinite post-selection
  is permitted in §3 only with the stated span hypothesis for the bound.
* **Finite edits.** If only finitely many slots are reassigned after
  the run, add the rational vector $\Delta$ of gains minus losses.
  For example assigning slots $1,3,5$ to $0,1,2$ gives changes
  $(-32,30,2)/1215$ on those labels and zero elsewhere.
  They sum to zero. On pattern sums the displacement is a sum of
  rational multiples of column differences and so preserves the chart.
  For leaves, with $c\Delta$ integral, substitute $x+\Delta$ in
  $P$ and multiply by $c^D$ for $c\ge1$. The new integer polynomial
  has the same degree bound, height at most
  $S(c+\|c\Delta\|_\infty)^D$ by the binomial theorem and is
  nonzero by inverse translation. Add $D\operatorname{bl}(c)$ to
  the resulting exponent. Apply the same substitution to both
  components of a quotient and test all original divisions.
  This proves transfer for such edits only. Recomputing later
  forecasts with a different past or changing the width schedule
  requires separate evidence.

**Failed shortcuts and first open implication.** Qualitative
nonvanishing does not supply a growth bound. Conditioning the
completion law on a derivative gap would change the means.
A degree-independent lower bound on the derivative fails already
for powers of late leaves. Even formal nonconstancy in ambient
variables can disappear on the chart. The recursion avoids these
problems but feeds the entire previous precision exponentially back
into the mesh cost. Can one replace this iteration by a bound of
fixed exponential height as $D$ varies, even for $d=1$, $I=0$ over
the rationals? Nothing here rules that out. Practical extraction
and the unchanged constant's digit distribution remain separate questions.

## 6. Replay

**Finite certificate.** In a clean directory containing the two files
[checker.py](checker.py) and [expected_output.txt](expected_output.txt),
run the following. The congruence fixtures use small coprime composite
orders to test the integer residue in [Log.md](Log.md), including a
zero root and repeated roots. They do not test the asymptotic error
estimate or certify the infinite selector.

~~~sh
set -e
python3 -I -B checker.py >plain & a=$!
python3 -I -B -O checker.py >opt & b=$!
wait "$a"
wait "$b"
cmp plain opt
cmp plain expected_output.txt
sha256sum checker.py plain opt expected_output.txt
~~~

On Hail with Python 3.14.4 both processes exited zero and matched
the same 608 bytes. SHA-256 of the checker is
`639b5a5b88a29f292e3349ebe83f08ea1ae4e6c85a663c30e2c993183c90a48b`
and of each output is
`d21c0a85c5cb8e875ab52b4d7fdc754e77d5c0c747c5888c45ecfb56a4fc2615`.

The [first review](../../../reviews/phase86/C-review.md) proposed larger
encoding and remainder bounds. The calculation in §2 uses total degree
and the [remainder calculation](Log.md) retains the factor *C* raised
to the power *h* in the denominator. Both estimates therefore stand.
The new unary tests exercise the previously untested syntax directly.
See also the [coefficient review](../../../reviews/phase86/C-coefficients.md).
