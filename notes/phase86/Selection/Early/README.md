# Early classes in the odd series for ln 2

**Theorem (Paper proof).** There are two computable partitions, Seed and
Early, of the positive odd integers into infinite classes indexed by the
nonnegative integers. Seed puts 1, 3, 5 in classes 0, 1, 2. Early first
puts 1, 11, 13 in those classes and makes a strict choice among six
permutations at 15, 17, 19. For either partition write

~~~math
a_m=\frac{2}{m3^m},\qquad W_i=\sum_{\lambda(m)=i} a_m,\qquad
\ell=\sum_i W_i=\ln 2,\qquad F=\mathbb Q(\ell).
~~~

The identity follows by integrating $2/(1-t^2)$ from 0 to $1/3$.
After selecting the partition, take **any** positive integers $d,H$ and
sequence $v_i\in[-H,H]^d\cap\mathbb Z^d$, even one chosen with knowledge
of all the labels. Put

~~~math
X=\sum_i v_iW_i,\qquad p=\ell v_0,\qquad
V=\mathrm{span}_{\mathbb R}\{v_i-v_0:i\ge0\},\qquad A=p+V.
~~~

In any basis formed from column differences the coordinates of $X-p$
are algebraically independent over $F$. For polynomials $P,Q$ over $F$
with $Q|_A$ nonzero as a polynomial, $Q(X)\ne0$. If $P/Q$ is nonconstant
on $A$ its value at $X$ is absolutely normal. In particular this gives
normality in every integer base at least two for every bounded
nonconstant integer pattern, including the indicator of any nonempty
proper set of labels. We use normality in the sense of uniform distribution
modulo one of $b^n x$ for $n\ge0$, equivalently the usual overlapping
word frequencies.

[Interface](Interface.md) · [Reference algorithm](selector.py) ·
[Trace and certified digits](Certificate.md) · [Exhaustive check](replay.py)

The nearest prior construction is [LS-44 §§1–7](../../../phase85/Efficient/README.md)
at base `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`. Its first
positive label occurs in shell 216. Its §8 checks a local phase there
and two artificial trees. Here a small tree actually sets labels of
an infinite construction. The two proofs distinguish editing the output
from continuing with a different input history. The improvement is early
access to nonzero terms and a verifiable adaptive choice. The asymptotic
bounds and the late guarantee of cancellation come from LS-44.

## 1. Finite reassignment and Seed

Let $(a_{s,m})$ be any finite collection of absolutely summable rational
weight sequences on the same slots, allowing signs and zero terms. Fix
two labellings agreeing off a finite set $J$. For each source $s$ let
$S_s$ denote the total and use its own bounded integer columns $v_{s,i}$
and associated spaces $V_s,A_s=S_sv_{s,0}+V_s$. Primes indicate the
new labelling. Then

~~~math
d_{s,i}=W'_{s,i}-W_{s,i}
=\sum_{m\in J}a_{s,m}
 \big(1_{\lambda'(m)=i}-1_{\lambda(m)=i}\big),\qquad
\sum_i d_{s,i}=0,
~~~
~~~math
\Delta_s=X'_s-X_s
=\sum_{m\in J}a_{s,m}(v_{s,\lambda'(m)}-v_{s,\lambda(m)})
\in V_s\cap\mathbb Q^{d_s}.
~~~

Indeed all unchanged terms cancel by absolute convergence. Only finitely
many $d_{s,i}$ can be nonzero. For any fixed columns the joint displacement
belongs to the product direction space, and summing compatible vectors
places the displacement in the sum of the spaces. If a pattern depends on
the new partition, freeze that same pattern on both sides of the identity.
There is no universal shift independent of the pattern.

In **Seed** first run the zero-background LS-44 algorithm unchanged,
retaining its original history for all later scores. Return labels 0, 1, 2
at slots 1, 3, 5 instead. All had label zero, so the only changes are
$(-a_3-a_5,a_3,a_5)$ in those three class sums. For the corresponding
edits on the respective [LS-47 §§1,6](../../../phase85/Mixed/README.md)
or [LS-50 §7](../../../phase85/Common/README.md) partitions the inputs
are as follows. For the LS-50 §7.4 selector we transfer only the linear
marginal conclusion.

| Total | Term moved to class 1 | Term moved to class 2 |
|---|---|---|
| $\ln 3$ | $1/12$ | $1/80$ |
| $\ln 2$ | $2/81$ | $2/1215$ |
| $\pi$ | $-16/(3\cdot5^3)+4/(3\cdot239^3)$ | $16/(5\cdot5^5)-4/(5\cdot239^5)$ |

More generally the logarithm at radix $q$ uses $2/(3q^3),2/(5q^5)$.
Both terms of a Machin pair move together. The edits on other selectors
are separate corollaries and require the corresponding original theorem.

**Affine restrictions and poles.** Translation by $\Delta$ carries $A$
bijectively onto itself. With a basis matrix $U$ of column differences,
an invertible row minor gives a rational left inverse $L$. Thus
$X=p+Ut$ becomes $X'=p+U(t+L\Delta)$ with $L\Delta$ rational.
Substitution by this translation is an automorphism of the polynomial
ring over $F$, with inverse the opposite translation. It preserves
algebraic independence, identically zero restrictions and constancy
of rational functions on $A$. Apply LS-44 to $P(x+\Delta),Q(x+\Delta)$
on the old partition. This proves both the nonvanishing and normality
claims for Seed. In rank zero the displacement vanishes. The same
argument works on the product space of LS-47, character by character,
with its own coefficient field and hypotheses. It does not upgrade a
marginal statement to a joint one.

The actual shift matters. For complementary coordinates $x+y=\ell$,
$x+y-\ell$ vanishes identically and is inadmissible as a divisor, while
$xy$ is nonconstant there. An arbitrary rational shift of just $x$
could remove that pole by leaving the affine space. Also $(x+c)^2-x^2$
need not be rational, even for rational $c$. Translation of the **input**
handles nonlinear maps. For an expression tree every divisor must pass
its own test before cancellation, so $0/0$ remains undefined.

**Direct check for rational output shifts.** For any tuple $x$ jointly
normal in base $b$ and rational tuple $c$, the sequence $b^n c$ modulo
one is eventually periodic, by the finite residue dynamics on a common
denominator. Write $k$ for a period. For any nonzero integer row $h$ set
$z_n=\exp(2\pi i b^n h\cdot x)$. Inside any residue class modulo $k$,
replacing $z_n$ by $J^{-1}\sum_{j<J}z_{n+jk}$ changes its mean up to $M$
by $O(Jk/M)$ for fixed $J,k$. Cauchy–Schwarz bounds the squared modulus
of the new mean by the mean square on that class, at most $k+o(1)$ times
the mean square over all starts. The latter tends to $1/J$ since each
off-diagonal term has nonzero integer row $(b^{jk}-b^{ik})h$.
Letting $J$ increase proves cancellation on each residue class. The
extra phase from $c$ is constant there apart from finitely many starts.
The character criterion gives joint normality of $x+c$, and using $-c$
gives the converse. This also covers the scalar case. For nonlinear
images we instead test each nonconstant character on the affine space.
Constant characters retain exactly their original values there.

## 2. Early and the first strict choice

Write $N=3^r$, $K=\max(3,\lfloor r^{1/3}\rfloor)$, $w=\lfloor K/3\rfloor$.
Shell $r\ge1$ consists of $N+2j$ for $0\le j<N$. The usual blocks have
$w$ slots each with a permutation of $0,\ldots,w-1$. Assign the final
$N\bmod w$ slots consecutive labels from zero. Early forces 0 at 1 and
through shell 1. In shell 2 only, set $w=3$ and keep $K=3$. Use the
single test $b=3,h=1,v_i=i$ for $0\le i<3$, with the identity function.
Its phases are those of a bounded pattern, for example extend by zero.

Here are the exact LS-44 conventions used in both the small shell and
the continuation. For $N\le n\log_3 b<3N$, let $B$ be the greatest even
integer with $3^{r+B}\le b^n$. Keep only starts with
$l=B-2K\ge N$ and $u=B+K<3N-2(N\bmod w)$. Disclose an entire block at
its first slot. Write $s,t$ for the number disclosed through $l,u$,
respectively. Read through $u$ **inclusively**. On the auxiliary uniform
product of current permutations let $Z_n$ be the rounded phase of

~~~math
hb^n f\left(\sum_{m\le u}a_m v_{\lambda(m)}\right)
~~~

in turns, with odd indices understood. Put $Y_n=Z_n-\mathbb E_s Z_n$,
where $\mathbb E_j$ freezes the past and the first $j$ blocks. At a node
of depth $j$ score the sum of squared moduli of the forecasts
$\mathbb E_j\sum_{n\text{ in prefix}}Y_n$, over tests and distinct
retained lengths $\lfloor kL/(32r)\rfloor$, $0\le k\le32r$, where $L$
is the retained count for that test. Choose the smallest score, then
the lexicographically first permutation in slot order.

The root and every node with $j\le s$ contribute zero for that start,
by averaging over all intervening blocks. Otherwise subtract the mean
with just $s$ blocks fixed from the mean with $\min(j,t)$ fixed. Each
mean enumerates all completions up to block $t$ afresh. Every such
completion has the same number of extensions. Keeping the chosen
continuation in the subtracted mean would erase the signal.

For shell 2, $n=18,\ldots,25$ survive, with
$u=19,19,21,21,23,23,25,25$. The lower counts are 1 for the first six
and 2 for the last two. Every prefix occurs on the grid. Use denominator
$D=8192$ and [LS-44 §2](../../../phase85/Efficient/README.md) rounding
as detailed in the [certificate](Certificate.md). The chosen blocks are

| Slots | Permutation | Reason |
|---|---|---|
| 9, 11, 13 | 012 | All forecasts zero, first tie |
| 15, 17, 19 | 120 | Unique minimum |
| 21, 23, 25 | 102 | Unique minimum, changes to 021 if block two is forced to 012 |

Thus the first positive labels in Early are assigned on a tie. The
first strict decision follows in the second block. The table describes
an intentionally small initial family. No claim about asymptotic
cancellation uses this shell's score.

In the unchanged LS-44 construction, width one forces all labels before
stage 216. In **every** width-two shell, $l\ge N$ gives $s\ge1$, so
the first block ties at zero. The two children at block two have
opposite forecast vectors since their mean is the zero parent.
Their squared scores tie as well. Thus even at stage 216 neither of
the first two blocks is a strict decision. A nonzero leaf score in
LS-44 §8 cannot locate its first strict minimum.

## 3. Restarting on the realized history

Early uses the original schedule from shell 3 onward. Stages 3 through
215 are forced. At stages 216 through 728 the width is two. In the
LS-44 test list increase the number of **columns** from two to three,
testing every possible old column 2 as well. Keep two new labels per
permutation. From 729 use LS-44 verbatim with the Early past. Thus the
two algorithms even have different data dependencies. No eventual
agreement of the streams is needed.

More explicitly, use the zero center, $2\le b\le r$, $1\le |h|\le r$,
$1\le d\le K$ and all integer columns of height at most $K$. For each
dimension use the projection and the first $r-1$ binary strings in
length-lexicographic order, including the empty string. Use the unary
polynomial syntax, totalized reciprocal and exact precision rules of
[LS-44 §§1–2](../../../phase85/Efficient/README.md). In the reference
code removing the leading 1 of indices $1,\ldots,r-1$ enumerates the
strings. Invalid strings give zero. The sum through the specified
cutoff replaces $\ell$ in coefficients, the outer reciprocal is used
at equality, and reduced turns are rounded down after multiplication
by the rational Machin approximation to $2\pi$. Horner evaluation of
the exponential Taylor polynomial uses the recurrence $z\gets1+ixz/j$
in descending $j$, starting at 1. Both components are floored in grid
units. Scoring in these units multiplies every potential by $D^2$.
The minimum of pairs (score, permutation) implements the stated tie
rule. Past slots are read from stored labels, including the changed
block data in Early. Each finite request is consistent with all longer
ones since no choice depends on the requested horizon.

**Restart lemma.** In fact, prescribe arbitrarily all labels before
shell $R\ge216$, provided they are below $w_R$. Then execute LS-44
from $R$ with that history. The independence, nonvanishing and
normality conclusions and the separated bounds below hold uniformly
over such histories, starting the bounds no earlier than $R$.

*Proof.* Widths from $R$ onward never decrease. The list therefore
tests all past columns. Each truncated coordinate stays in $[-H,H]$
because $\sum a_m<1$. Fixing the past leaves exactly the same uniform
product on current blocks. For $T'$ test-prefix pairs each step
changes at most $8K$ observations per pair, since a change requires
$l<m_j\le u$ for the first slot $m_j$ of this block and the real
start spacing exceeds $1/2$. The two phase averages differ by at most
4. Expanding the squared norms cancels the cross term on averaging
over children. The minimum thus increases potential by at most
$1024T'K^2$ per block from zero. The final score in phase units is
at most $5120T'NK$ since $w\ge K/5$. The grid gaps cost at most
$4\lceil5N/(32r)\rceil$ in a sum. Rounding costs at most $26/D$ per
centered observation with $D$ the least power of two at least $4096r$.
Consequently the true centered sum on every retained prefix divided
by $N$ is bounded by

~~~math
\sqrt{5120T'K/N}+\frac4N\left\lceil\frac{5N}{32r}\right\rceil
+\frac{130}{D}<2/r .
~~~

For the last inequality use [LS-44 §3](../../../phase85/Efficient/README.md).
It also holds for Early's extra column at $216\le r<729$. There
$6\le K\le8$ and $T'\le66 r^4 K(2K+1)^{3K}$, so
$5120T'Kr^2\le337920 r^6\cdot64\cdot17^{24}<3^r$ at 216 and thereafter
by successive ratios. The remaining two terms total less than $1/r$.
At stages 32 through 215 centered terms vanish by uniqueness, for
any readable columns. For Early use the restart lemma at $R=729$.

For the uncentered means [LS-44 §5](../../../phase85/Efficient/README.md)
uses the history only through the exact intercept at the lower cut,
the gradient at the shell start and the bound on the remaining tail.
The first is retained without approximation in the true linearization,
the second is common to the shell, and the third concerns slots from
$N$ on. A fresh full current block exists inside the lower window by
$2w-1\le K$. Conditional sampling of the mode and witness on that block
is unchanged. The moving-frequency estimate is uniform in the separated
slope and uses only the clock and slots. Thus §4 below applies on the
new trajectory. In particular no smallness of $b^n$ times the **old**
prefix displacement has been assumed.

For clarity, the descent of LS-44 §7 works again on this trajectory.
Write $t=L(X-p)$ as in §1. A least-degree nonzero polynomial over $F$
vanishing at $t$ would have a nonzero partial of smaller degree that
does not vanish there. Its lift via $L(x-p)$ has a nonzero derivative
along a basis difference. Clearing coefficient denominators and
choosing a sufficiently small reciprocal cutoff gives a tested template
agreeing locally with the lift. Section 4 forces cancellation at its
value zero, impossible. Thus the coordinates are independent. A nonzero
denominator restriction survives evaluation. A nonconstant rational
restriction has some nonzero partial, since in one variable over the
field of the others a reduced fraction with zero derivative has both
parts dividing their derivatives and hence constant. The numerator
of that partial survives by independence. A locally exact template
therefore gives the desired normality. This proves the restart lemma
and the theorem. $\square$

## 4. Effective bounds on every prefix

Fix a template $f$, dimension $d$, height $H$, base $b$, nonzero integer
frequency $h$, two labels $u,v$ and a positive rational $\eta$ with
$|\nabla f(X)\cdot(v_u-v_v)|\ge\eta$. All bounds are uniform on these
data. Let $G,T$ bound the gradient and Hessian on the fixed box by
[LS-44 §2](../../../phase85/Efficient/README.md), $B=Hd$,
$\delta=|h|\eta/4$ and $D_*=\max(1,2|h|BG)$. Put

~~~math
C=9+2/\delta,\qquad U=2(18+36C+(b+4)(3000D_*+10)),
\qquad C_M=1080D_*+100+15\sqrt{5U}.
~~~

Begin at the maximum of $R,b,|h|$, the one-based template index,
$\max(d,H)^3$ and $[3(1+\max(u,v))]^3$, using $R=729$ for Early.
When $6TB^2 3^{-N}/N\le\eta/2$ the shell-start slope still separates
the two columns by at least $\eta/2$. For every prefix of the starts
$N\le n\log_3 b<3N$ the modulus of the sum of the **full** phases
$\exp(2\pi i h b^n f(X))$, divided by $N$, is at most

~~~math
\frac2r+\frac{10r}{N}+C_M K^{-1/8}+
\frac{5(2H+1)^{d/2}}{\sqrt w}
+40|h|\left(3^{-N}+9GB3^{-K}+27TB^2 3^{-N}\right).
~~~

Indeed [LS-44 §§5–6](../../../phase85/Efficient/README.md) charge the
omissions, the real-frequency block mean, the sampling loss and the
truncation and linearization errors in that order after the centered
term. We used $9^K/N\le1$. This is $O(r^{-1/24})$ for fixed data.
For rational $0<\gamma\le1$ increase $r$ until the gap test holds
and the bound is strictly below $\gamma/(3b)$, using algebraic
comparisons. These majorants decrease weakly to zero. With this $r_0$,
all $M\ge\lceil4\cdot3^{r_0}/\gamma\rceil$ have Fourier average of
modulus at most $\gamma$. At most $2\cdot3^{r_0}$ earlier starts
include zero, and subsequent shell sizes sum to at most
$3M\log_3(b)/2$. For rational word-frequency tolerance $0<\epsilon<1$,
use $\tau=\epsilon/8$, $L_0=\lceil(4/(\epsilon\tau))^2\rceil$,
$\gamma=\epsilon/(8L_0)$ and the maximum of these cutoffs for
$1\le|h|<L_0$, by the arc approximation in LS-44 §6.

**Seed on a separated stratum.** Use $R=216$ on the original history.
There are only finitely many displacements from §1 at fixed $d,H$,
enumerable from the three columns. Compose the desired template with
each of these translations. A rational translation can spoil the
integer syntax of a regularized quotient. The following finite list
avoids assuming that its cutoff rescales to a dyadic number.

For a projection take the translated affine polynomial. For a template
$P g_a(Q)$ substitute the translation in both polynomials. Include the
inner polynomial branch extended everywhere, with rational coefficients
cleared by a constant denominator, and an outer template formed by
multiplying both translated polynomials by the same positive integer
clearing denominators and keeping cutoff $a$. On $|Q|\ge a$ in the
translated argument the latter gives the exact fraction. On $|Q|<a$
the inner polynomial gives the value and derivative, and the jets
agree at equality. A polynomial with constant integer denominator
at least one uses cutoff 1. Thus at the actual point one of this finite
list has the required value and derivative. Take maxima of the template
indices and derivative bounds for the list. This gives the displayed
full-prefix bound on Seed, without claiming its altered history would
have passed the original centered tests.

For computable columns with supplied height one can search by strict
interval tests for a denominator bound and derivative witness when
nonconstancy is promised. Arbitrary adaptive columns supply no such
effective information. There is no common onset over all nonconstant
height-one patterns. A late singleton has its entire first prescribed
finite orbit arbitrarily close to zero, by the series tail. Early access
to classes 1 and 2 does not improve the separation condition.

## 5. Field, cost and comparisons

The field $\mathbb Q(W_0,W_1,\ldots)$ of Seed is literally the old
LS-44 field, via the rational substitutions of §1 in both directions.
For Early no equality of embedded fields is asserted. For either, take
any finite tuple of distinct classes. Its indicator columns include
zero from an omitted label and every unit vector, so the theorem gives
algebraic independence over $F$. Each field has countably infinite
transcendence degree and meets $F$ in $\mathbb Q$. Indeed a rational
fraction in the symbols equal to a scalar in $F$ would have proportional
numerator and denominator by independence, and comparing a nonzero
coefficient makes the scalar rational.

Consequently [LS-49 §§2–4](../../../phase85/Field/README.md) apply.
The interval and digit arguments in §§7.1 and 7.3 and Corollary 7.4(1)–(3)
use H1 from the costs below, H2 from our theorem and H3 from §4.
The birth hypothesis H4 and §7.5 fail for the early labels 1 and 2.
The explicit-output obstruction in §7.2 still follows using labels
at least 3.
For finite rational expression trees in the class symbols test each
division by polynomial identity after clearing earlier defined
denominators. Decide equality by cross multiplication and rationality
by proportionality. Every irrational value in this field is absolutely
normal. A finite tuple is jointly normal in one base, equivalently all
bases, exactly when its entries together with 1 are rationally linearly
independent. Clear denominators and compare coefficients to decide this.
Dependence gives an integer character with integral value after scaling.
Otherwise every nonzero integer row is irrational and the theorem gives
its cancellation. Adjoining $\ell$ leaves nonrational constant restrictions
in $F$ outside this normality decision.

**Work in the numerical index.** The original LS-44 and both variants
have the following upper bounds with schoolbook arithmetic. At shell
$r$ there are $N^{o(1)}$ tests and grid lengths and $(w!)^8=N^{o(1)}$
local completions per mean. At most $Nw!$ trials with $O(N)$ starts
each give $N^{2+o(1)}$ phase visits. The extra column is confined to
finitely many shells. As in [LS-44 §4](../../../phase85/Efficient/README.md),
products of slot denominators have $O(N^2)$ bits and the template
operations increase this by a polynomial factor in $r$. Rescanning at
most $O(N)$ slots costs $N^{5+o(1)}$ bit operations per visit. Mean
denominators divide $D(w!)^8$ and scores use its square. Storing labels,
one test, its cuts and the current trial suffices. A streaming cut
rescan as in LS-44 also suffices. These bounds concern an unbounded
integer implementation of the algorithm, without diagnostic traces.
The Python reference is subject to machine and container size limits.

* Cold query at odd $m$ or one stream through $m$ costs at most
  $m^{7+o(1)}$ bit time and $m^{2+o(1)}$ bits of space by geometric
  summation. This is an amortized upper bound $m^{6+o(1)}$ per emitted
  label through $m$, with no uniform delay claim.
* For a fixed defined expression, precision $2^{-n}$ costs at most
  $n^{7+o(1)}$ time and $n^{2+o(1)}$ space. Take slots through
  $n+O_e(1)$ and use the tail $3^{-t}/(t+1)$ past $t$. Find a fixed
  guard precision by doubling until each divisor interval excludes
  zero. Subsequent intersected intervals have uniformly bounded
  magnitudes and reciprocal derivatives, so each operation multiplies
  input widths by at most a fixed constant. For a fixed normal output
  the same exponents suffice for the first $n$ digits in a fixed base.
  Use §4 with tolerance $1/12$. Eventually a run of one digit in
  positions $n+1,\ldots,2n$ would have count at most $n/b+3n/12<n$,
  by subtracting the two prefix estimates. Thus width strictly below
  $b^{-2n}$ separates the boundary. Earlier digits can be found by
  refinement, rational values by division. No uniform bound in the
  expression length follows.
* For $3^r\le X_0<3^{r+1}$ each class count through $X_0$ is at most
  $10+r+3\sqrt{X_0}/2+3X_0/(2w_{\lfloor r/2\rfloor+1})$ with the
  **original** widths. Charge up to nine edited slots, then count at
  most $1+3^j/w_j$ per shell and split at $\lfloor r/2\rfloor$.
  For each fixed label the preceding full shell eventually contributes
  at least $\lfloor3^{r-1}/w_{r-1}\rfloor$. Thus each fixed count and
  also the supremum have order $X_0/(\log X_0)^{1/3}$. For labels
  $i\ge3$ the first appearance remains in the first block of shell
  $[3(i+1)]^3$.

[LS-50 §7.4](../../../phase85/Common/README.md) has the same cold
and streaming upper bounds and count orders for its own three-source
marginal selector. Its centered estimate is below $2/r$ from 216,
with marginal restoration on fixed disagreement strata by Proposition
7.1 and Lemma 3.1 there. [LS-47 §§3–6](../../../phase85/Mixed/README.md)
has the same count orders, polynomial cold and cumulative time and
space, and joint conclusions on its own selector. Its centered
surrogate grid bound is $16K^3\sqrt{NT'}$ with its own $T'$.
Periodic windows can expose $O(K)$ blocks, and restoration there takes
a shell limsup before increasing the number of witness blocks. We
import neither a numerical periodic onset nor a joint conclusion from
a marginal estimate. For either selector summing the stage costs once
gives the streaming bounds, and fixed defined expressions in its three
ordinary sources inherit the approximation cost by the same interval
argument using geometric tails $O(2^{-t})$. This alone says nothing
about digit extraction for unclassified values. Equal widths do not
identify any two computed streams.

**Limits and first open implication.** A constant row has $V=0$ and
returns a multiple of the total. In particular the all-ones row gives
exactly $\ell$ in both constructions, while the zero row has centered
score zero and full phase one. For complementary nonempty unions every
unequal integer row cancels. Equal rows show that joint normality of
the pair in a base is equivalent to normality of $\ell$ in that base,
still open here. The first unresolved selection question is whether
the original LS-44 score distinguishes its third block at stage 216.
A local completion with nonzero centered norm does not decide that
comparison. Early's finite optimization gives no improved asymptotic
cost, no earlier proved Fourier onset and no digit theorem for the
unchanged logarithm. Cross-model review is not independent human peer
review.
