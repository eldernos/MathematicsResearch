# Separation and digit precision on four other partitions

**Paper proof.** Fix **one** of [Seed or Early](../Selection/Early/README.md)
or [Wide or WideFast](../Selection/Wide/README.md). Write $W_i$ for its
sum of $2/(m3^m)$ over positive odd slots bearing label $i$, and
$L=\sum_i W_i=\ln 2$. Given distinct labels at most $I$, a nonzero
integer polynomial $P$ in their $d$ sums and optionally $L$, of total
degree at most $D$ and height at most $H\ge1$, satisfies

~~~math
 |P|\ \ge\ 2^{-\beta}.
~~~

Here are sufficient exponents. They are primitive recursive in the caps,
independent of the labels and coefficients inside them. No precision search
at $P$ or evaluation of a selector enters the formulas. Use the binary
encoding, coefficient clearing and conventions of
[C §§1–3](README.md), including $B_L$ in place of $B$ when $L$ is present.
For $d=0$ use zero for integers and [Log](Log.md) for $L$ alone.

| Algorithm | Exponent for $d>0$ | Reason |
|---|---|---|
| Seed | $B(d,D,S\,1247^D,I)+11D$, $S=(D+1)^{d+1}H$ | Rational substitution on the old run |
| Early | $B(d,D,H,I)$ | Uniformity in the history, with the same onset |
| Wide | $E(D,H)$ of §4 | Its own slot forecasts and full means |
| WideFast | Same rule with its own §3 parameters | Automatic coverage for finite singleton stacks |

For each selector this gives explicit guards for every defined quotient,
every radix boundary and, for nonconstant rational images, eventual
precision within any prescribed positive relative excess over digit
length (§5). The Wide results also cover **joint** lists, including
ordinary leaves at 2, 3 and paired 5 together, with rational coefficients
or coefficients in **one** of the fields in §2. Wide additionally covers
periodic lists. General endpoint fields require more information.

The nearest results are [LS-49](../../phase85/Field/README.md) and
[C](README.md) for zero-background LS-44. C already gives the finite-edit
argument. The new precision steps here are the restart check, a bounded
cutoff for Wide's different means, and descent that can change the leading
source. No mixed tuple across selectors is asserted.

## 1. Two uses of the cube-root schedule

Allow also $X=\sum_i v_iW_i$ for integer columns of dimension $d$ and
height $\le A$, with $d,A\ge1$. Supply $J$ such that differences among
labels through $J$ span all differences. Use C's affine restriction
$x=zv_a+Ut$ at $z=L$, with $a\le J$ and a basis of differences from
that anchor through $J$. Demand nonzero restriction, not just a nonzero
ambient polynomial. Use C's $E$ in the chosen mode for these inputs.

* **Seed.** Run LS-44 with its own labels throughout, returning $0,1,2$
  at $1,3,5$. Freeze even a post-selected array on both sides. The
  change in $X$ is
  $\Delta=(30(v_1-v_0)+2(v_2-v_0))/1215$. It lies in the direction
  space, so translation has an inverse on the chart. The polynomial
  $1215^D P(z,x+\Delta)$ is integral with height at most
  $S(1215+64A)^D$, by the coefficient one-norm on each binomial.
  Apply C to this new height, adding $11D$ since $1215<2^{11}$.
  For distinct leaves the numerator of the displacement has entries
  among $-32,30,2,0$, giving the table. Use the actual expanded height
  or a smaller common denominator if convenient. The embedded leaf
  field is unchanged. For quotients translate **both** components with
  the same clearing factor and use the resulting old-stream pair for
  §5, choosing the splice **after** clearing. A splice inside its inner
  branch need not survive rescaling with the old cutoff. Nor is the
  change in a square generally rational.
* **Early.** Its shell two blocks are 012, 120, 102. Forcing the middle
  block to 012 changes the last winner to 021. From stage 3 to 215
  the new labels are forced, then through 728 the score reads three
  columns but permutes two labels. At 729 the width is three and all
  old labels fit. Apply the [restart lemma, §3](../Selection/Early/README.md)
  from 729. Every call to C's $\mathcal M$ already uses $r_0\ge729$
  by $(4bgZ)^8>9$. The centered $2/r$ estimate holds for the frozen
  history. The intercept through the lower cut is retained, the slope
  at shell start is common, and the slope variation and truncation
  use only slots from the current shell onward. Thus every charge of
  C §2 applies on this trajectory, including the real-frequency bound
  for the mean and the early starts charged before $r_0$. C §§3–4
  now apply verbatim. More generally for the stated restart at $R$
  take $\max(R,r_0)$ **inside every call**. The proof gives no
  eventual equality of labels or equality of embedded fields.

For distinct leaves take $A=1$, unit columns, spare zero at $J=I+1$.
For both constructions labels 1 and 2 violate the old birth formula.
Only labels $i\ge3$ retain first shell $[3(i+1)]^3$. This is the
[B1 review's correction](../../../reviews/phase86/B1-review.md),
incorporated in the pinned text. The [computation audit](../../../reviews/phase86/B1-computation.md)
checks the early choices, with no inference about late cancellation.

## 2. Which Wide coordinates and coefficients?

Use exactly [Wide §§1–2](../Selection/Wide/README.md). The two algorithms
use their own widths, slot-by-slot minimizers, product observations and
smallest-label ties. Each uses a single stream across its sources.
An ordinary list uses distinct integer radices $j\ge2$, with weights
$2/(mj^m)$ or, at 5 instead of its logarithm, the single signed pair
$(-1)^{(m-1)/2}(16/(m5^m)-4/(m239^m))$. WideFast requires $j\le239$.
On Wide one may instead use period $p$, distinct $(j,a)$, weight
$1/(mj^m)$ on $(m-1)/2\equiv a\bmod p$ and zero elsewhere. First
refine overlapping inputs to the same list and combine repetitions.
For example an ordinary logarithm is twice the sum of its residue
components. Do not treat these as additional independent variables.

For each source $s$ with total $S_s$ take columns $v_{s,i}$ of bounded
integer height, and the corresponding vector $X_s$ of weighted sums.
Require the finite span certificate through $J$ separately per source.
On WideFast also supply a shell $r_f$ from which (1) of Wide §1 holds
for the **whole stack** on every shell. On Wide set $r_f=1$.
No computability of the columns is needed for the inequality.

Choose columns of a difference basis $U_s$ from one anchor $v_{s,a}$.
Select independent **rows** with projection $R_s$ so that $R_s U_s$
is square invertible. Use actual inputs $y_s=R_s X_s$. Then

~~~math
 X_s=C_s y_s + (1-C_sR_s)v_{s,a} S_s,\qquad
 C_s=U_s(R_sU_s)^{-1}.
~~~

Here $1$ denotes the identity matrix. In rank zero retain only the
total term. This follows by subtracting the anchor and solving on the
span. It gives a bijective parametrization with rational matrices and
independent directions in each block. Projection cannot increase the
reordering count, since it maps each set of reorderings onto the new
one. Crucially there is **no** endpoint charge on a full-rank block,
even if the anchor is nonzero. A zero anchor also removes the offset.

Substitute these formulas, combine, and clear denominators. Use the
**new** expanded caps. Concretely, take a common positive denominator
$c$ of all entries of the linear substitutions, including offset
coefficients, and multiply a degree-$D$ polynomial by $c^D$.
If $B_0$ bounds $c$ and all cleared linear-form one-norms, the result
has one-norm at most the old one-norm times $B_0^D$. Pay
$D\operatorname{bl}(c)$ on dividing back. For coefficient denominators
multiply by their product $C(z)$ first and pay
$\operatorname{bl}(\|C\|_1 16^{\deg C})$ as well. Ratios can keep
common factors. These operations can be done just by expanding the
finite input. When an endpoint offset remains, it counts as a
coefficient variable even if the original polynomial was rational.

**Unconditional base cases.** Use integers alone, or one formal endpoint
$z$ equal to any one ordinary logarithm $\log((j+1)/(j-1))$, or $\pi$.
The endpoint need not be an assigned input. For $L$ use [Log](Log.md).
Here is a direct extension giving an exponent $\Lambda(D,H)$ in the
other cases. Use zero at degree zero. For a logarithm write $e^z=u/v$
in lowest terms, $u>v\ge1$, and put $(k,h)=(D,H)$. For $\pi$ use
$(k,h)=(2D,(D+1)H^2)$. Define

~~~math
\begin{aligned}
R&=k(h+1),\qquad m=2^k,\qquad V=(2hR)^{m+1},\\
B&=(u+v)^k\quad\text{for a logarithm},\qquad B=2^k\quad\text{for }\pi,\\
C&=BR3^R,\qquad t=4CV^2,\qquad n=(m+1)(1+2thVB),\\
\Lambda&=\operatorname{bl}(2n! V^n B3^{Rk}).
\end{aligned}
~~~

For $\pi$ add $\operatorname{bl}((D+1)H4^D)$ to $\Lambda$.

Indeed for a nonconstant integer $P$ apply the root construction of
Log §§1–3 to $P$ at the logarithm, or to the nonzero integer polynomial
$P(ix)P(-ix)$ at $x=i\pi$ (even, with the displayed caps). Use factors
$u e^{-\alpha}-v$ or $e^{-\alpha}+1$, respectively, over roots
$\alpha$ counted with multiplicities. Both vanish at the target argument.
The sum of absolute subset coefficients is at most $B$. At subset sum
zero the coefficient is nonzero, by the empty term modulo $u$ in the
first case and positivity in the second. The weights depend only on
subset size, so integral symmetry after scaling by the positive leading
coefficient $s$ is unchanged. In Log's notation
$|A(0)|\le V$ and $p_0=1+2t|sA(0)c_0|$ gives auxiliary degree
$\le mp_0-1<n$. The same unit residue modulo $p_0$ and error
$CV^{p_0}/(p_0-1)!<1/2$ give product modulus at least
$1/(2n!V^n)$. On the segments to the target the real part is at least
$-R$, so the product is at most $B3^{Rk}$ times the absolute polynomial
value by integration of each factor. Finally $|P(-\pi)|\le(D+1)H4^D$.
This proves the stated bounds, including formal nonvanishing. It does
not give joint separation at several endpoints.

**Conditional extension.** For a finite endpoint list it suffices to
supply a bound $\Lambda(D,H)$ for every **nonzero value** of an integer
polynomial in that list. This also decides zero by approximating to
less than a quarter of the gap using the series. Alternatively supply
zero decisions and bounds just for the finitely many coefficient tests
actually needed. Mere formal collection does not decide the general
case, for example the radix-3 logarithm minus twice its period-one
total. The larger qualitative field in Wide §1 supplies no such budget
by itself.

## 3. A Wide cutoff with no search

Here $d\ge1$ bounds the total retained dimension, $A\ge1$ bounds
column height, $Q\ge2$ bounds **assigned** radices, and $p=1$ for
ordinary inputs. Use positive integer caps. Fix a legal template of
length at most $\ell$, with gradient and Hessian absolute sums bounded
by $G,U$ on the box of radius $16A$, including endpoint derivatives.
At the actual point suppose a difference through $J$ on a source of
the **least assigned radix** $q$ has derivative of modulus at least
$1/Y$. Fix base $b\ge2$ and target $1/g$, $g\ge2$.

Define the following constants, with $M=1$ for ordinary tests and
$M=6bgpP_0$ for periodic tests. This is a fixed window multiplier for
this tolerance, even when the selector tests many other windows.

~~~math
\begin{aligned}
 P_0&=2Q+1,\quad T=16dA,\quad D_*=\max(1,2dAG),\quad B_*=(2A+1)^d,\\
 C_*&=10^7 p Q^6(b+4)(1+D_*+4Y)\cdot17,\\
 Z&=10+8Q+2+2M^2 C_*\\
 &\quad+MP_0(768D_*Q^3+1+B_*)\\
 &\quad+P_0\big(8(GTQ^2+1+UT^2Q^3)+8GTQ^2(Q+1)+20\big),\\
 J_*&=\max(64^3,d^3,\operatorname{bl}(A)^3,24QM),\\
 W&=\max(2,J+1,(6bgZ)^2),\\
 r_0&=\max(256,r_f,b,Q,p,M,2^{\ell+1},2^{2^{J_*}},
           4dAU(T+1)Y,(192W)^2),\\
 \mathcal W&=2g(Q3^{r_0}+1).
\end{aligned}
~~~

Then for **every** $m\ge\mathcal W$ the modulus of the full average
of $e(b^n f)$, $0\le n<m$, is at most $1/g$, where
$e(t)=\exp(2\pi i t)$. Dimension and radix upper bounds may be retained
after dropping inputs. The actual clock must always be recomputed.

**Verification.** For $r\ge r_0$, $N=3^r$, $J_r=\operatorname{bl}(\operatorname{bl}(r))$
is at least $J_*$. The dimension, height, base, assignments, period,
window, first $r$ strings and coverage all fit. By Wide §§2–3,
$\sqrt r/192\le w\le r$ (use $J_r\le\sqrt r$ here), so $w\ge W$,
and the centered **product** cost is at most $10/r^2$.
With $L_w=3Mw$, Wide gives $4L_w\log_3 q\le24MrQ/J_r\le r$.
On WideFast use $M=1$, $239^{12}<3^{96}$ and the actual radix.
Thus $q^{2L_w}\le\sqrt N$, $L_w\le r$ (since $4\log_3 2>1$).
The grid denominator $D_g\ge4096r^3(1+3rK)$, $K=3w$, gives

~~~math
 2dAU(Tq^{1-N}/N+1/D_g)\le 2dAU(T+1)/r\le1/(2Y).
~~~

The endpoint approximation used by the selector is at least as
accurate as needed for its own template by Wide §2. The last display
uses only the resulting $1/D_g$ endpoint error. No conditioning on
the slope is allowed.

Apply [Wide §4, (4)–(6)](../Selection/Wide/README.md) including the
display **before** (6). In units of $N$ the residual is zero for
ordinary tests and at most $P_0(1-1/p)^M\le P_0 p/M\le1/(6bg)$
otherwise, by $(1-1/p)^M\le e^{-M/p}$. All other costs together are
at most $Z/\sqrt w$. Here is the account.

* The mesh uses $\delta=1/(4Y)$ and $c_q\le16$.
  $MC_*\sqrt{L_w}/w\le2M^2 C_*/\sqrt w$.
  With $s\le2r$, $(5/239)^N\le1/N$ and $N\ge r^4$, the term $E_1$
  costs at most $768D_*Q^3 r/\sqrt N$. Sampling adds
  $1/w+\sqrt{B_*/w}$. Multiply these last three errors by $MP_0$.
* Omissions cost at most $(8Q+2)r/N$ since the tail has $<w$ slots.
  In $B_r$ use $q^{-L_w}\le1/w$ and $q^{-N}q^{2L_w}\le1$.
  In $F_r$ use $(q/(q+1))^N\le(Q+1)/N$ by the binomial theorem.
  The two product roundings cost $20(1+3L_w)/D_g\le20/r$.
  The last line of costs in $Z$ includes the start-count multiplier
  for these restoration terms.

This gives $1/(3bg)$ per raw shell prefix. With $\alpha=\log_q b$
the sum of tested shell scales is at most $3\alpha m/2$ and at most
$Q3^{r_0}+1$ starts precede them. Since $\alpha\le b$ the two charges
after division are each at most $1/(2g)$. This step uses the true
lower-cut intercept and uncentered means. A zero row has centered
error zero and full average one.

**Optional smaller onset.** Instead of $(192W)^2$ use the first
$r$ with $w_r\ge W$ by bounded search up to that number, since widths
never decrease. WideFast can use $96W$ directly. Likewise the first
$J_r\ge J_*$ occurs at $2^{2^{J_*-1}-1}$. These are effective integers
even though the budget alone makes them impractical.

## 4. Descent and coverage

Use the projected variables of §2. For $e$ endpoint variables let
$h_z$ be the exact unary length of the endpoint header, including
the count. By the [LS-47 §6 decoder](../../phase85/Mixed/README.md)
it is $e+1$ plus the lengths of the tuples $(0,j),(1,5)$ or
$(2,j,p',a')$, each field $k$ costing $k+1$. With no endpoints it
is one bit, with just $L$ it is seven. Use

~~~math
\begin{aligned}
 m_0&=(D+1)^{d+e},\quad S=m_0 H,\quad V=S(16A)^D,\\
 c&=1+m_0(2H+D+d+e+2),\qquad \ell(j)=h_z+2c+j+1.
\end{aligned}
~~~

The term count costs $m_0+1$, a coefficient at most $2H+1$, and
the exponents at most $D+d+e$ by **total** degree. This covers
two collected polynomials and cutoff $j$. It also covers fewer inputs.
The value and derivative sums of each polynomial are bounded by
$(V,DV,D^2V)$ by termwise differentiation.

Set $E(0,H)=0$. For $D\ge1$ let $E_c=\Lambda(D,H)$ for endpoints
and zero for integers alone. If there are no inputs return $E_c$.
Otherwise keep all caps except degree and height fixed and use

~~~math
\begin{aligned}
 Y&=2^{E(D-1,2AdDH)},\\
 E(D,H)&=\max\{E_c,\,2+\mathcal W(\ell(0),DV,D^2V,Y,2,4)\}.
\end{aligned}
~~~

The six displayed arguments of $\mathcal W$ are $\ell,G,U,Y,b,g$,
with the other §3 parameters implicit. For singleton charts use
$DH$ in place of $2AdDH$ if desired.

To prove the bound, specialize endpoint coefficients and collect in
$y$. If the result is zero the value is exactly zero. A nonzero
constant uses the coefficient at $y=0$. Otherwise remove all absent
blocks by setting their variables to zero in the integer polynomial.
This keeps the specialized polynomial and the caps. Among the remaining
sources choose one of minimum radix on which it depends. Some partial
in that block is nonzero. Since projected differences span the block,
some directional derivative along an actual pair through $J$ is
nonzero as a polynomial. Its integer lift has degree at most $D-1$
and each coefficient sums at most $d$ terms of size $\le2ADH$.
Thus the previous bound gives the required gap at this very point.
Use §3 with denominator one and cutoff zero. If the value had
modulus $\le2^{-\mathcal W-2}$, even shift $\mathcal W-1$ would
have at most $1/8$ turn in absolute value. Every real part would
exceed $1/2$, impossible. This proves the induction. Keeping an
absent radix 2 in a test of $x_2-x_2+x_3$ would have left no witness
on the required source.

**Uniform singleton parameters.** For $d$ distinct source-label pairs,
labels $\le I$, take $A=1,J=I+1$ and the identity charts with spare
zero, including for label zero. There are at most $d$ exceptional
letters (positions) among the stacked columns. Modulus one in
WideFast (1) costs at most $w^d\le2^{16w}$ for $w\ge d^2$ since
$\log_2 w\le2\sqrt w$. Take $r_f=96\max(1,d^2)$, regardless of
coincidences of labels across sources. For the opening table take
$Q=3,p=1$ and ordinary inputs. For at most $2^{16}$ letters take
$r_f=1$. More generally if the stack repeats with period $a$ from
label $k$ on, take $r_f=\max(a^2,96\max(1,k^2))$ by the same
exception count within residues. Projection preserves all these bounds.
An eventual coverage promise with no onset gives only a conditional
numerical cutoff in this argument.

The formulas above consist of bounded operations and a finite list of
heights unwound by degree. Hence they are primitive recursive in the
unconditional cases. For a size-only bound on singleton trees, use
[C §4](README.md)'s depth iteration on one-norms, treating endpoints
as inputs. Count source identifiers as well as labels in the encoding
(use the same binary naturals with a tag for the list type and period
and residue when needed). Maximize over the finite encodings of the
given length, expanding any refinements and substitutions first.
Arbitrary infinite row programs need supplied bounds, including $J$.

## 5. Divisions, digits and an effective onset for nonconstant images

Work inside out with integer polynomial pairs $P,Q$ in the chosen
coordinates. In this section $Q$ denotes the denominator. Keep the
assigned radix cap of §3 separately. Reject every zero divisor on restriction before cancellation,
also below exponent zero. Keep common caps $D,H$, write $V$ for the
§4 value bound and $\beta$ for the denominator exponent. The following
uses projected coordinates for Wide. For Seed use the old translated
pair and for Early the restarted pair. On those two use C's code
length, $\mathcal M$, $V=SA^D$ and §1 exponents for the underlying
run, with $A=1$ for leaves. For general cube-root charts retain the
ambient variables, testing identities on the chart.

**Precision.** For errors $\le2^{-l}$ at each argument inside the box,
the polynomial errors are at most $C2^{-l}$, $C=\max(1,DV)$.
Truncate through $l+6+\operatorname{bl}(A)$, using the absolute tail
$16A2^{-h}$ past slot $h$, round to grid $2^{-l-1}$ and clip to the
box. This also works for signed sources. Put

~~~math
 l=t+2\beta+\operatorname{bl}(2C(1+V)).
~~~

Then $|\widehat Q|\ge2^{-\beta-1}$ and the rational center
$\widehat P/\widehat Q$ has error at most
$2C2^{-l}(2^\beta+V2^{2\beta})<2^{-t}$ by subtraction.
This requires access to the columns to evaluate sums. For rational
outputs use exact division with terminating zeros. Otherwise put
$u=b^n$, $K=uV2^\beta+1$. A nearest integer $k$ to $uP/Q$ has
$|k|\le K$, and $uP-kQ$ is nonzero on restriction. Its exponent
$\beta'$ at height $(u+K)H$ yields distance at least
$2^{-\beta'}/(uV)$ from the grid $u^{-1}\mathbb Z$. Thus
$t=\beta'+\operatorname{bl}(uV)+2$ gives a unique floor, reduced
modulo $u$ for fractional digits. In the unconditional cases
proportionality over the rationals after chart substitution decides
rationality. With several endpoints this branch needs a supplied
rationality decision or a promised irrational output.

**Near digit length.** Assume the quotient depends on a free coordinate.
For Wide remove absent blocks of the fraction before choosing its clock.
To eliminate one block, expand numerator and denominator in its variables
and choose any matching coefficient pair for which the denominator
coefficient survives as a polynomial in the others. Equality of the
fraction to one independent of this block gives equality coefficient by
coefficient after cross multiplication. This avoids substituting zero
in a denominator such as $xy/y$. Repeat as necessary and use the
denominator bound for the **resulting** pair. Work with that pair also
for evaluation, after checking all original divisions. For Seed and
Early there is just one source.

Choose a basis difference $v$ on a least present source with
$R=Q\partial_v P-P\partial_v Q$ nonzero on restriction. Such a
direction exists by the quotient rule in characteristic zero on the
free coordinates, since these differences span. Use the exponent
$\rho$ for degree $2D$, height $4AD S^2$ with $S$ the term-count
bound times height, since each directional derivative has one-norm
$\le2ADS$. Take $D\ge1$, $j=\beta+1$, $a=2^{-j}$ and
$Y=V^2 2^\rho$. The spliced fraction agrees locally with the quotient
and its directional gap is at least $1/Y$. For the template use
$G_0=DV$, $U_0=D^2V$ and the product rules of
[LS-44 §2](../../phase85/Efficient/README.md),

~~~math
\begin{aligned}
 G_1&=17G_0/a^2,\quad U_1=38G_0^2/a^3+17U_0/a^2,\\
 G&=7G_0/a+VG_1,\qquad U=7U_0/a+2G_0G_1+VU_1.
\end{aligned}
~~~

For rational $0<\epsilon\le1$ take $g=\lceil16/\epsilon\rceil$ and
$n_0$ the maximum of $\lceil8/\epsilon\rceil$ and the appropriate
full-prefix cutoff with these parameters, code length $\ell(j)$
(or $2c+j+1$ from C §2), base $b$ and tolerance $1/g$.
For $n\ge n_0$, $h=\lceil\epsilon n\rceil$, distance at most
$b^{-n-h}$ from a boundary would put the first $h-2$ of the shifts
$n,\ldots,n+h-1$ within $1/8$ turn of zero. Their full run has real
sum $>2(h-2)/3-2\ge h/4$, but subtraction of prefixes gives modulus
$\le(2n+h)/g\le3h/16$. Hence $t=\operatorname{bl}(b^{n+h})+2$
suffices. This argument makes no such near-length promise for an
irrational constant restriction.

For fixed singleton expressions this replaces interval doubling by
predetermined guards. The cost in the requested precision, or eventually
digit length for a fixed nonconstant image and base, inherits the
[B1 §5](../Selection/Early/README.md) bounds $n^{7+o(1)}$ time and
$n^{2+o(1)}$ space on Seed and Early. On Wide and WideFast one can
count directly as in the [cost audit §§6,8](../../../reviews/phase86/B2-cost.md).
There are $N^{1+\sigma+o(1)}$ visits with $\sigma=0,\log_3(2)/6$
respectively. In increasing slot order maintain the numerator over
$m!\,j^m$ by multiplying by $mj$ and adding the slot coefficient
times $(m-1)!$. A history scan takes $N^{1+o(1)}$ such small-multiplier
steps on $N^{1+o(1)}$ bits. Increment the lower history as starts
increase, with only polynomially many in $r$ affected starts per trial
and test. Their turns each take polynomially many schoolbook operations
on that bit length, the grid products use $O(r^2\log r)$ bits and
the local count tables cost $N^{o(1)}$. Thus visits cost at most
$N^{2+o(1)}$ each. The forecast tape takes $N^{\sigma+o(1)}$ bits.
One label pass and the same factorial recurrence through $O(n)$ slots
for fixed leaves give $n^{3+\sigma+o(1)}$ time and $n^{1+o(1)}$ space,
including exact fixed polynomial arithmetic and long division. These
are asymptotic bounds in numerical precision with potentially enormous
fixed constants. No revised cost for a legacy selector is needed.

## 6. Controls and limits

* The all-label row gives $X_s=S_s$. Its rank and displacement are
  zero, $x-S_s$ is a forbidden divisor and $x$ reduces to a coefficient.
  For complementary indicators $x+y=S_s$, shifting just one coordinate
  can destroy that pole. The actual Seed shifts cancel. $xy$ restricts
  to $x(S_s-x)$ and is nonconstant. $(x+y)/(x+y)=1$ when $S_s\ne0$,
  but $((x+y-S_s)/(x+y-S_s))^0$ remains undefined.
  $(L^2-1)/(L-1)=L+1$ has no normality verdict here. Unequal character
  coefficients of complementary indicators cancel in the Weyl average,
  while equal coefficients require information on the total.
* The span bound $J$ cannot be omitted without a substitute. On each stream
  the birth slots tend to infinity. For any proposed finite prefix
  choose a later singleton after inspecting the labels. Its positive
  logarithm sum is at most the entire remaining tail, making all
  phases in the prefix arbitrarily close to one. A finite sample of
  zero columns cannot certify rank zero. Likewise at fixed labels
  $W_0-\lfloor 2^k W_0\rfloor/2^k$ can be arbitrarily small, so
  denominator clearing matters.
* A failure of automatic WideFast coverage can occur even with a finite
  span witness. At $w=96\cdot2^{40}$, $r=96w$, give the first $w$
  labels distinct integer letters $0,\ldots,w-1$ and set later letters
  to zero. Each allowed modulus has each residue count $n\ge2^{20}$.
  Thus $n!>(n/4)^n\ge2^{18n}$ by integrating $\log x$ from 1 to $n$.
  Every modulus fails there, despite $J=1$ and eventual coverage.
  For infinite failures, among words on $2^{17}$ symbols the accepted
  fraction is at most $\sqrt r(w+1)^{\sqrt r\,2^{17}}2^{-w}$ by
  counting histograms. The sum over sufficiently late shells is less
  than one, so some infinite sequence fails on all those shells by
  the union bound under uniform independent letters. This is a failure
  of test inclusion, with no converse about normality.
* **First missing implications.** For a general endpoint list the
  first descent step that cannot be budgeted here is specialization
  and separation of the surviving endpoint coefficients. A qualitative
  independence statement for free variables gives no such estimate.
  For unrestricted WideFast columns even eventual inclusion of the
  required test can fail as just shown. Combining streams would need
  an estimate for a character using two different selectors, which
  the individual estimates do not supply. Seed and LS-44 themselves satisfy exact rational
  differences, defeating a blanket independence assertion. No digit
  distribution result follows for an unchanged total, and no benchmark
  status changes.

## 7. Exact finite replay and pins

**Finite certificate.** [transfers.py](transfers.py) uses only the
proved initial labels and rational inequalities. It certifies the
following floors of $10^{41}/W_0$.

| Stream | Floor |
|---|---|
| Seed | 149967817206301406690369773848359533384835 |
| Early | 144269739924542185271128540211991395925765 |
| Wide | 144269504088896340735992468100189213742665 |
| WideFast | 144269504088896340735992468100189213742664 |

For Wide the first width two is at stage four. The first block ties
to identity, so slot 83 has label 1. The tail alone leaves two possible
floors. Exactly one of 85 and 87 has label zero. Add at least the
smaller weight and at most the larger plus $3^{-87}/88$ to the sum
through 81. This resolves the ambiguity without running the next
decision. The other rows use known labels through 101. The checker
also exercises the code header, a linear cutoff, direction and pole
controls, coefficient collisions and subclass restrictions. It does
not run a full late-stage selection or test an infinite conclusion.

For the linear Wide example $x+1$ with $d=A=D=H=I=1$, no endpoints,
$Q=3$, $b=2$, $g=4$, one has $G=U=32$, $Y=1$, $C_*=51307020000000$
and $Z=102614062966532$. The same caps work for WideFast.
The dominant term is $r_0=2^{2^{64^3}}$, so the default exponent
is $8(3\cdot3^{r_0}+1)+2$. The unary template takes
$1+3+4+5+2+4+1=20$ bits within the 28-bit cap. The first local
control expected 17 and failed. Counting the numerator term-count
field corrects the check without changing the bound.

From a clean directory with LF copies of the checker and
[fixture](transfers_expected.txt), run

~~~sh
set -e
python3 -I -B transfers.py >plain & a=$!
python3 -I -B -O transfers.py >opt & b=$!
wait "$a"
wait "$b"
cmp plain opt
cmp plain transfers_expected.txt
wc -c plain
sha256sum transfers.py plain opt transfers_expected.txt
~~~

On Hail, Python 3.14.4 exited zero in both modes. The checker SHA-256
was `fdfc893365bfc535516b3885e884c92c040ede023dbae6dcdc72fbe0768e14fb`.
Both outputs and the fixture had 407 bytes and SHA-256
`965e53ee44d62b703f19ba6917614cd1b60a791d4525cce95cbacfd023c43e49`.
Changing the Wide floor's last digit from 5 to 4 failed comparison.

Base `02472f79a3478797ef51a2d3c4df86a4dc789519`, Early tree
`b34ced94`, Wide tree `92d98111`, Separation tree `2122d3fb`.
The [Wide mathematical review](../../../reviews/phase86/B2-review.md)
covers §§1–4 before the cost clarifications. The
[C recheck](../../../reviews/phase86/C-recheck-1.md) resolves the
[first review](../../../reviews/phase86/C-review.md) objections by
total degree and the retained factor $C^h$ in the factorial comparison.
Use the recheck's degree inequality in reading the
[coefficient review](../../../reviews/phase86/C-coefficients.md).
These reviews concern the inputs to this note. Cross-model review
is not independent human peer review.
