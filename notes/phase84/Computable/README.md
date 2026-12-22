# Phase 84 A · A computable partition of the odd logarithm series

**Theorem (Paper proof).** There is a total algorithm giving a label
$\lambda(m)\in\mathbb N$ for every positive odd integer $m$. Each class
$D_i$ is infinite and $\sup_i\#(D_i\cap[1,X])/X\to0$. Write

$$
a_m=\frac{2}{m3^m},\qquad W_i=\sum_{m\in D_i}a_m,\qquad
\ell=\sum_i W_i=\ln 2,\qquad F=\mathbb Q(\ell).
$$

The identity follows by subtracting the log series at $\pm1/3$.
After the algorithm has been fixed, choose **any** bounded nonconstant
integer sequence $c$. Then $\sum_i c_iW_i$ is normal in ternary and in
every other integer base at least two. This includes every nonempty proper
union of classes, even when the choice depends on the labels.

More generally choose any positive integers $d,H$ and any columns
$v_i\in[-H,H]^d\cap\mathbb Z^d$. Put

$$
X=\sum_i v_iW_i,\quad p=\ell v_0,\quad
V=\mathrm{span}_{\mathbb R}\{v_i-v_0:i\ge0\},\quad A=p+V.
$$

The affine coordinates of $X$ in any basis of column differences from
$v_0$ are algebraically independent over $F$. For every polynomial over
$F$ nonconstant on $A$, its value at $X$ is absolutely normal. The same
holds for a rational function $P/Q$ nonconstant on $A$ provided
$Q|_A$ is not identically zero. In particular $Q(X)\ne0$ in this case.

The default background is zero. Given in advance a uniformly computable
list of reals or the effective covers in §3, one can construct a partition
for which **all** these normality conclusions also hold after adding any
one of the given backgrounds. The algorithm can depend on the presentation.
No normality conclusion for the unpartitioned sum follows.

| Claim | Evidence |
|---|---|
| Termination, counts, every-history concentration, simultaneous linear and nonlinear conclusions, deterministic descent and computable path | Paper proof, §§1–6 |
| Centered modulus and separated Fourier and word moduli with the stated inputs | Paper proof, §§3–5 |
| Two frozen histories, finite conditional laws, precision, cuts and arithmetic controls | Finite certificate, §8 |
| Normality of the unchanged logarithm, practical computation at nontrivial widths, full Lean verification of this extraction | Open here |

[LS-28 §7](../../phase81/Selector/README.md#7-extraction-rates-and-effectiveness)
minimizes over choices of one position per block.
[LS-29](../../phase81/Partitions/README.md#1-definitions-and-quantifier-order)
uses permutations and arbitrary post-selected patterns.
[LS-31](../../phase82/Nonlinear/README.md) adds affine descent and rational
functions almost surely. Here the passage to a computable outcome uses
a finite product **for each fixed history**, exhaustive restrictions, and
total test functions. We give numerical majorants for the moving-block
argument and for digit frequencies. All proof steps below are on paper.

## 1. Schedule and observation cuts

Set $\lambda(1)=0$. For $r=1,2,\ldots$ put

$$
N=3^r,\quad K=\max(3,\lfloor r/4\rfloor),\quad w=\max(1,\lfloor K/3\rfloor),
\quad q=\lfloor N/w\rfloor,\quad s=N-qw,\quad E=3N-2s.
$$

Shell $r$ consists of $N+2k$ for $0\le k<N$. In the first $q$ consecutive
blocks of $w$ slots, write a permutation of $0,\ldots,w-1$ in slot order
(the inverse of the label-to-slot bijection). Label $E+2j$ by $j$ for
$0\le j<s$. Use identity permutations for $r<12$. In particular the
special slot and the last odd slot $3N-2$ each have one owner.
Here $1\le w\le K\le N$. Every label below $w$ appears in every full
block and no higher label has appeared yet. Label zero starts at 1,
and $i\ge1$ first appears in the first block at stage $12(i+1)$.
This proves infinitude. For $3^r\le x<3^{r+1}$ and $t=\lfloor r/2\rfloor$,
the count of any label is at most

$$
1+\sum_{j=1}^r(1+3^j/w_j)
\le 1+r+\tfrac32\sqrt{x}+\frac{3x}{2w_{t+1}}.
$$

This includes an incomplete final shell and proves uniform density zero.

For base $b\ge2$, $\alpha=\log_3 b>1/2$. Observation starts are the
integers $n\ge0$ with $N\le x=\alpha n<3N$. There are at most $4N+1$
and $n<6N$. Define

$$
B_n=2\lfloor(x-r)/2\rfloor,\quad \theta_n=x-r-B_n,\quad
l_n=B_n-2K,\quad u_n=B_n+K.
$$

Retain $l_n\ge N$ and $u_n<E$. These starts form an interval. Omissions
have $x<N+r+2K+2$ or $x\ge3N-2s-K$, costing at most
$O_r=2(r+3K+2w+2)+2$ starts in **any** prefix. Membership uses
$3^N\le b^n<3^{3N}$. Find the largest even $B$ with $3^{r+B}\le b^n$
by integer comparisons, clearing any negative exponent. These rules
include equality at the lower edge.

The $K$ odds in $(l_n,B_n]$ start at slot $(l_n+1-N)/2$. Round this
slot up to a multiple of $w$ to start $J_n$, a full block fitting there
because $2w-1\le K$. Its indices are $m=B_n-(2i+1)$ for a reversed
interval $I_n\subset[0,K)$ of $w$ integers. This also works at $w=1$,
where no decay is promised.

## 2. A finite score and one algorithm

Write $e(t)=\exp(2\pi it)$ and $X_t=\sum_{m\le t}a_m v_{\lambda(m)}$
over odd slots. At stage $r$ use every $2\le b\le r$, $1\le |h|\le r$,
$1\le d\le r$, and **all** $w$ columns in $[-r,r]^d\cap\mathbb Z^d$,
including constant restrictions. This one height bound subsumes all
$H\le r$. For each $d$ use $r$ templates as follows.

Include the first coordinate, then use the first $r-1$ finite binary
strings in length-lexicographic order as descriptions, with invalid
descriptions replaced by the zero function. One precise encoding uses
unary naturals (ones followed by a zero), signed integers encoded by
$2k$ for $k\ge0$ and $-2k-1$ for $k<0$. A polynomial is a term count
followed by that many signed coefficients each followed by $d+1$ natural
exponents, in the variables $(z,x_1,\ldots,x_d)$. Read two such integer
polynomials $P,Q$ followed by a natural $j$, consuming the string exactly.
Set $a=2^{-j}$ and evaluate

$$
f(x)=P(\ell,x)g_a(Q(\ell,x)),\qquad
g_a(t)=
\begin{cases}
1/t & |t|\ge a,\\
(3z-3z^3+z^5)/a,\quad z=t/a & |t|<a.
\end{cases}
$$

The inner polynomial at $z=\pm1$ has values $\pm1$, derivatives $-1$
and second derivatives $\pm2$. Thus the two jets agree through order two.
On the entire line bounds for the function and its first two derivatives
are $7/a,17/a^2,38/a^3$. Every polynomial or rational function over $F$
has a quotient description after clearing coefficient denominators
nonzero at $\ell$ and rational denominators. For a polynomial its new
denominator can depend on $z$ alone. All sufficiently small $a$ give the
true function near any point with nonzero denominator. Even a description
with identically zero denominator gives a total test. Negative signs,
zero coefficients and division therefore require no zero test in $F$.
No enumeration of just the valid fractions is needed.

Take a finite list of $m_r$ rational centers $y'$ including zero (§3).
Freeze **every** earlier permutation. On the finite product of current
permutations use the independent uniform law. Let $\mathcal F_t$ reveal
the whole of each block whose **first** odd slot is at most $t$.
For a deterministic test (including center and restriction), use

$$
Z_n=e(hb^n(y'+f(X_{u_n}))),\qquad
A_n=\mathbb E[Z_n\mid\mathcal F_{l_n}],\qquad Y_n=Z_n-A_n.
$$

At a candidate, $A_n$ is the average over all permutations on blocks
starting in $(l_n,u_n]$, retaining all earlier blocks, also the rest
of a lower straddler. For the upper straddler permute the **whole**
block and read only slots through $u_n$. Later blocks integrate out.
All atoms have positive probability. The auxiliary law is essential.
Conditioning under a point mass on the candidate would give zero scores
even for disastrous choices.

~~~text
label(m):
    reject unless m is positive and odd
    if m = 1 return 0
    for r = 1 through the unique R with 3^R <= m < 3^(R+1):
        compute the schedule and deterministic remainder
        if r < 12: freeze identity blocks and continue
        build the ordered lists above and retained starts for each base
        for each current tuple in lexicographic order:
            score = 0
            for each test:
                S = 0
                for n in increasing retained order:
                    S += approximate Z_n - average of approximate completion phases
                    score = max(score, approximate norm(S/N))
            record score
        freeze the first tuple attaining the smallest recorded rational score
    return the slot's frozen label
~~~

Empty prefixes have score zero. To make the arithmetic deterministic,
take $D$ the least power of two at least $4096r$. Use the bound $G_z$
for the absolute derivative in $z$ on $[0,1]\times[-r,r]^d$ from §4.
Replace $\ell$ by its partial series through the least nonnegative $t$
with $r3^{3N}(1+G_z)3^{-t}\le1/D$. The scalar tail after $t$ is at most
$3^{-t}/(t+1)$ by summing over all integers above $t$. Thus turns change
by at most $1/D$. Evaluate the resulting rational exactly, including
the branch comparison, then reduce modulo one. Use
$\pi=16\arctan(1/5)-4\arctan(1/239)$ (tangent addition gives tangent
one for the quarter angle in the first quadrant). Take the least common
series length making the sum of weighted alternating remainder bounds
at most $1/(2D)$. Round radians down to multiples of $1/D$.
Use the least Taylor degree $k\ge7$ with $7^{k+1}/(k+1)!\le1/D$
for the imaginary exponential, rounding each component down to the
same grid. The argument is below 7. The phase error is at most
$(8+1+1+1+2)/D$ by unit Lipschitz continuity in radians.
Average exactly and round each prefix norm down on this grid by integer
square root. Hence the maximum differs from the true score by at most
$(2\cdot5\cdot13+1)/D<1/(4r)$. Minima of the approximations give additive
error at most $1/(2r)$, in particular at most $1/r$. No late-stage
inequality is a stopping condition. Each query repeats a finite,
history-consistent computation.

**Cost.** Put $C_r=(w!)^q$ and
$T_r=2r(r-1)m_r\,r\sum_{d=1}^r(2r+1)^{dw}$. At most
$L_r=\min(q,\lceil3K/(2w)\rceil)$ fresh blocks start in the cut interval.
One direct implementation uses at most
$C_rT_r(4N+1)(1+(w!)^{L_r})$ phase evaluations per searched stage.
Sum through $R$ for a slot, plus cover production and parsing. For zero
background even naive recomputation uses polynomial bit cost in $N$
per phase and associated bookkeeping. Indeed $j$, term counts, total
degrees and coefficient bit lengths are at most $r+1$, so the bounds
in §4 have polynomial bit length in $r$, and $t=O(N+\mathrm{poly}(r))$.
Unreduced products of the slot denominators have $O((N+t)^2)$ bits.
Rational polynomial and reciprocal evaluation use polynomially many
operations on polynomial-length integers, as do the Taylor steps
(degree $O(\log D+1)$). Dyadic coordinate approximants and divisors
dividing $(w!)^{L_r}$ keep prefix arithmetic polynomial in $N$.
Thus for zero background the exhaustive loop takes
$\exp(\Theta(m\log\log m))$ bit time as odd $m\to\infty$,
since $\log C_R=\Theta(3^R\log w_R)$ by bounding the largest half
of the factorial factors, and $3^R\le m<3^{R+1}$. This is a cost of
this algorithm only. Arbitrary input procedures have their own costs.

## 3. Every frozen history and the entropy budget

On each such finite space $Y_n$ is measurable at $u_n$, bounded by 2
and centered at $l_n$. Both cuts are nondecreasing. For **every** base
$B_{n+8K}-B_n\ge8K\alpha-2\ge3K$ for $K\ge3$. Consequently
$u_n\le l_{n+8K}$. A residue class of retained starts modulo $8K$
gives martingale differences at successive upper fields, starting at
the first lower field, by iterated finite averaging. Skipping starts
only increases the cut separation. There are at most
$(4N+1)/(8K)+1\le N/K$ terms per progression for $r\ge12$.

If a centered prefix exceeds $\epsilon N$ in modulus, a progression
prefix exceeds $\epsilon N/(8K)$, hence a signed real or imaginary
component exceeds $\epsilon N/(8\sqrt2 K)$. For each signed component
increment $U$, convexity on $[-2,2]$ and conditional centering bound
its conditional exponential moment by $\cosh(2t)\le\exp(2t^2)$
by the power series. Iteration and Markov at $t=z/(4k)$ give the
one-sided Azuma bound $\exp(-z^2/(8k))$ at level $z>0$ after $k>0$
terms. Each nonempty progression prefix has **one** last start,
so the exact union prefactor before bounding start counts is

$$
4(2r)m_r\,r\left(\sum_{d=1}^r(2r+1)^{dw}\right)
\sum_{b=2}^r \#\{\text{retained starts for }b\}.
$$

The 4 accounts for components and directions, $2r$ for signed
frequencies, and the free $r$ for template slots per dimension.
Neither an extra progression count nor an extra height sum is needed.
Empty tests and empty prefixes cannot fail. Thus for any past

$$
\Pr(\text{some failure})\le
P_r\exp(-\epsilon^2 N/(1024K)),\qquad
P_r=4(4N+1)T_r,\quad
T_r\le 2r(r-1)m_r r^2(2r+1)^{rw}.
$$

For zero use $m_r=1$. For a prescribed uniformly computable sequence
use zero and approximations within $3^{-4N}$ to its first $r$ terms,
so $m_r=r+1$ counting duplicates. Every fixed list index is eventually
covered. For these cases $\log P_r=O(r^2\log r)$, and $\epsilon=1/r$
gives exponent at most $\log P_r-3^r/(256r^3)$, using $4K\le r$
only from stage 12. Explicitly for $r\ge32$,
$\log P_r\le10r^3$ by $4N+1\le5N$, $w\le r$,
$\log(2r+1)\le r$ and $\log(r+1)\le r$.
Also $3^r>2560r^6$ at 32 and thereafter by the successive ratios.
Thus a candidate exists for every past and the frozen choice has
centered error divided by $N$ at most $2/r$ **for all tests and prefixes**
from stage 32. This is a computable centered modulus.

For a compact background suppose a total algorithm supplies rational
covers at radius $3^{-4N}$, including zero among the centers, with
$K\log m_r=o(N)$ for our specified schedule. Include every center.
Let $L$ be the binary length of $P_r$ and take
$\epsilon_r=\sqrt{1024K(L+1)/N}$. Then the bound is strictly below one
and the chosen error is at most $\epsilon_r+1/r\to0$. The score search
does not even need to compute the square root. A modulus for this bound
requires control of the entropy tail, supplied for example by a certified
modulus for $K\log m_r/N$. Mere computability of the covers need not
give such a modulus. The fixed schedule does not presume that box
dimension zero implies this stronger charge.

**Separate slower schedule if only $\log m_r=o(N)$ is certified.**
For this variant alone cap the specified $K$ by
$\max(3,\lfloor\sqrt{N/(\mathrm{bitlength}(m_r)+r)}\rfloor)$.
This is computable, tends to infinity and pays the charge since
$K(\mathrm{bitlength}(m_r)+r)/N\to0$. Widths may decrease.
Use $\bar w=\max_{j\le r}w_j$ in **restriction counts and enumeration**
instead of $w$, leaving current blocks at width $w$. Then
$\bar w\le\max(1,\lfloor r/12\rfloor)$ and the same prefactor with
$\bar w$ in the exponent suffices. All analytic estimates use the
current $K,w$. For counts, discard finitely many early shells, then
bound $1/w_j$ by an arbitrarily small constant in the geometric sum.
Every fixed label still appears eventually in every full block.
Birth formulas and the fixed-schedule rates are not asserted for this
variant.

**Diagonal obstruction.** As in [BA-315](../../../docs/barriers.md#ba-315),
list all decidable odd subsets $D_j$ set-theoretically, $j\ge1$.
Take zero and the negatives of their tails after slot $j$. This is
compact, covered by at most $j+1$ balls of radius $3^{-j}$ (hence
upper box dimension zero by interpolation). Every computable partition
has a decidable class whose sum plus its assigned background is rational,
with a finite orbit modulo one. Reflection accounts for the plus sign.
There is no such theorem for arbitrary compact sets of box dimension
zero. Even a computable singleton can defeat a partition **if chosen
afterwards**, by negating $W_0$.

## 4. Restoring the means with explicit constants

Fix a template $f$, $d,H,b,h$, labels $u,v$ and rational $\eta>0$.
Only now impose on the actual infinite columns the condition

$$
|\nabla f(X)\cdot(v_u-v_v)|\ge\eta .
$$

All ensuing estimates are uniform on this stratum. Fix a shell testing
these data with $w>\max(u,v)$. For derivative bounds on
$[0,1]\times[-H,H]^d$, use triples bounding absolute value, sum of
absolute first partials, and sum of absolute second partials. For a
monomial of degree $k$ and coefficient $c$ use
$|c|H^k(1,k,k(k-1))$ and add. For $g_a(Q)$ take
$(7/a,17Q_1/a^2,38Q_1^2/a^3+17Q_2/a^2)$ using the triple of $Q$.
For a product of triples $U,V$ use
$(U_0V_0,U_1V_0+U_0V_1,U_2V_0+2U_1V_1+U_0V_2)$.
Take the last two entries of the resulting triple as $G,T$ bounding
Euclidean gradient and Hessian operator norms. This also supplies
$G_z=G$ in §2 with $H=r$. Use $(H,1,0)$ for the first coordinate.
Write $B=Hd$ as an upper bound on column norm.

### Exact intercept, one common slope

Put $R=X_{N-1}$, $L=X_{l_n}$, $D=X_{u_n}-L$, and $g=\nabla f(R)$.
The box contains all sums and segments since $\ell<1$. The tail gives
$\|L-R\|+\|D\|,\|X-R\|\le3B3^{-N}/N$.
Since $3^{x-l_n}=N3^{\theta_n}9^K$ and
$3^{x-u_n}=N3^{\theta_n-K}$,

$$
b^n\|D\|\le9B9^K,\qquad
b^n|f(X)-f(X_{u_n})|\le9GB3^{-K}.
$$

Integrate the gradient from $L$ to $L+D$. Replacing $f(X_{u_n})$
by $f(L)+g\cdot D$ costs at most
$T(\|L-R\|+\|D\|/2)\|D\|$, so the scaled error is bounded by
$27TB^2 3^{-N}9^K/N$ on **every completion**. The exact intercept
$f(L)$ matters. For the square of the label-zero sum near $x=2N$,
$b^n(L^2-R^2)\ge b^n(4/3)a_{N+2w-2}$ grows without bound.
Freezing the intercept at $R$ would lose this error control.
The slope is common to the shell. Its pair gap is at least $\eta/2$
once $6TB^2 3^{-N}/N\le\eta/2$.

### Finite population

After linearizing, the known phase includes the lower straddler.
The remaining independent block means have modulus at most one,
including a partial upper block. Keep only the factor for $J_n$.
Among the current $w$ columns choose a mode $c$ of multiplicity
$f_0\ge w/(2H+1)^d$. One of the two witnesses $i=u,v$ has
$|g\cdot(v_i-c)|\ge\eta/4$ by the triangle inequality. A merely
different column could be orthogonal to $g$. Fix the mode and witness
throughout the shell. Expose the positions of all labels except the
$f_0$ copies and the witness. The remaining $s'=f_0+1$ positions form
a uniform subset $S$ of the block by permutation symmetry. Conditional
on that exposure the witness is uniform there. Putting the mode on
all of $S$ leaves a known unit times the average over $S$ of

$$
z_m=e(\xi b^na_m),\quad \xi=h g\cdot(v_i-c),\quad
M_n(\xi)=w^{-1}\sum_{m\in J_n} z_m .
$$

By Cauchy–Schwarz the squared modulus **after averaging back** is at
most the mean square of this subset average, equal to

$$
|M_n(\xi)|^2+\frac{w-s'}{s'(w-1)}(1-|M_n(\xi)|^2).
$$

Indeed diagonal and distinct ordered pairs occur with probabilities
$s'/w$ and $s'(s'-1)/(w(w-1))$. Here $w\ge2$ and $s'=w$ is allowed.
The modulus loss is at most $(2H+1)^{d/2}/\sqrt w$.
For the ternary single-indicator test the unique one is uniform on
the entire block, giving exactly $|M_n(-1)|$ at $h=-1$ for that factor.
For general linear patterns use their actual differences.

### Moving blocks

Here are explicit constants for the real-frequency estimate of
[LS-31 §3](../../phase82/Nonlinear/README.md#3-real-frequency-moving-blocks-b3-deterministic-paper-proof).
They apply to **one fixed frequency across the sum**, with
$\delta=|h|\eta/4\le|\xi|\le D_*=\max(1,2|h|BG)$.
For $r\ge12$ define

$$
C=9+2/\delta,\qquad
U=2\big(18+36C+(b+4)(3000D_*+10)\big),\qquad
C_M=1080D_*+100+15\sqrt{5U}.
$$

We show $\sum_{\rm retained}|M_n(\xi)|/N\le C_M K^{-1/8}$.
Let $v'=x/N$, $t_n=3^{\theta_n}/v'$. Replacing $1/m$ by $1/x$ gives
turns $6\xi9^i t_n$ on $I_n$. Since $|x-m|\le r+2K+2$ and $x,m\ge N$,
the phase error averaged within each block is at most
$108\pi D_*(r+2K+2)9^K/(8wN)$ by the geometric sum. Summing over
at most $5N$ starts and dividing by $N$ costs at most
$1080D_* K^{-1/8}$ since $9^K\le\sqrt N$, $r+2K+2\le2r$,
and $r^2\le\sqrt N$ from 12 onwards (check 12 and successive ratios).

For any fixed integer interval $I\subset[0,K)$ put
$P_I(s)=\sum_{i\in I}e(6\cdot9^i s)$. Its squared modulus integrates to
$|I|\le K$ over a period by orthogonality, and $|P_I'|\le6\cdot9^K$.
On any subinterval of $[1/3,9]$ the integral of $|P_I(\xi t)|^2$
is at most $CK$ by changing variable, using full periods and at most
two partial ones, reversing bounds for negative frequency.

Bin the $Q_0+1$ fractional parts of $j\alpha/2$ for $0\le j\le Q_0$
into $Q_0=\lfloor\sqrt N\rfloor$ equal bins. Subtraction yields
$1\le q'\le Q_0$ and integer $a'$ with $|q'\alpha-2a'|\le2/Q_0$.
On $n=z+q'k$, $0\le z<q'$, set

$$
\Delta=\alpha q'/N,\qquad A'=(\alpha-2a'/q')N/\alpha,\qquad
c'=2a'z/q'-r,\qquad
\Delta(1+|A'|)\le(b+4)/\sqrt N .
$$

At the mesh points $v'=x/N$, $c'+A'v'=x-r-2a'k$.
For $v'\in[1,3]$ let $\theta$ be $c'+A'v'$ reduced modulo 2 to
$[0,2)$ and $\mathcal T=3^\theta/v'$.
For $\mathcal G=|P_I(\xi \mathcal T)|^2$ there are at most $|A'|+2$ resets, none
for zero slope. Between resets the logarithmic derivative of $\mathcal T$
is $\psi=A'\log 3-1/v'$ with derivative at least $1/9$.

If $|A'|\ge2$, then $|\psi|\ge|A'|/2$. Substituting $\mathcal T$ on each
piece bounds its integral of $\mathcal G$ by $6CK/|A'|$, hence the sum by
$15CK$. Otherwise $|\psi|<K^{-1/2}$ occupies length at most
$18K^{-1/2}$ charged at height $K^2$, and the remaining at most
ten pieces have absolute derivative of $\mathcal T$ at least $K^{-1/2}/3$.
Thus the integral is at most $(18+36C)K^{3/2}$ in either case.

Here $1/3\le\mathcal T\le9$ on every piece.
The smooth variation is at most $3000D_* K9^K(1+|A'|)$ since
$|d\mathcal T/dv'|\le18(1+|A'|)$ and the interval length is 2.
Charge $2K^2$ per reset for either endpoint convention.
The error of $\Delta\sum \mathcal G$ against the integral is bounded by
$\Delta$ times total variation plus $3\Delta K^2$ by integrating
oscillation between successive samples and charging the two gaps and
last sample. An empty mesh costs at most $\Delta K^2$.
Using $K\le9^K\le\sqrt N$, the error is at most
$(b+4)(3000D_*+10)K$. Summing the residue bounds with
$q'/\Delta=N/\alpha\le2N$ proves

$$
\sum_{N\le\alpha n<3N}|P_I(\xi t_n)|^2\le NU K^{3/2}.
$$

Round both endpoints of each half-open $I_n$ down to the grid
$\lfloor jK/J\rfloor$, $0\le j\le J=\lceil K^{1/8}\rceil$.
At most $2\lceil K/J\rceil$ terms change, even for a collapsed interval.
Since $w\ge K/5$ the normalized summed error is at most $100K^{-1/8}$.
Bound the squared maximum over rounded intervals by the sum over
at most $(J+1)^2$ choices. Cauchy–Schwarz over starts costs at most
$\sqrt{5U}(J+1)K^{3/4}/w\le15\sqrt{5U}K^{-1/8}$.
This proves the stated bound without a frequency chosen separately
at each observation.

## 5. Full prefixes, moduli and words

Let $e_r$ denote the selected centered bound in §3. For any prefix
of actual shell starts, the modulus of the sum of
$e(hb^n(y+f(X)))$ divided by $N$ is at most

$$
E_r=e_r+O_r/N+C_M K^{-1/8}
+5(2H+1)^{d/2}/\sqrt w
+40|h|\left(3^{-N}+9GB3^{-K}+27TB^2 3^{-N}9^K/N\right).
$$

Indeed the background replacement costs at most $3^{-N}$ in scaled
input since $b^n<3^{3N}$. Apply the upper-tail bound to the actual
phase, split the retained truncated sum into centered part and means,
then apply the linearization bound to the means and §4 to their main
term. We used $2\pi<8$, at most $5N$ starts and charged omitted starts
at one each. The restriction of the chosen infinite pattern is among
the tested arrays, regardless of how it was chosen. No event has been
conditioned on the final derivative.

Here is a full modulus for zero or a fixed list entry. For a requested
Fourier error $\gamma>0$ take a stage $r_0$ at least
$32,b,|h|,d,H$, the one-based template index, the one-based list
index if needed and $12(1+\max(u,v))$. Increase until
$6TB^2 3^{-N}/N\le\eta/2$ and the bound above with
$e_r=2/r$, $O_r/N$ replaced by $10r/N$ and $9^K/N$ by 1 is strictly
below $\gamma/(3b)$. These majorants are nonincreasing, tend to zero
and use only algebraic comparisons for rational inputs. For instance,
use outward rational bounds of error below $\gamma/(12b)$ for the
entire majorant at each step. For compact covers with a modulus,
reserve half the shell budget for $e_r$ using its tail certificate.
For the slower variant require also a certified lower growth bound
on $K$ and hence $w$ for all subsequent stages (obtainable from a
modulus for $(\mathrm{bitlength}(m_r)+r)/N$ by the cap formula).

Fewer than or equal to $2\cdot3^{r_0}$ observations precede this
range, including $n=0$. For $3^j\le\alpha M<3^{j+1}$ the sum of the
scales through the last possibly incomplete shell is at most
$3\alpha M/2$. Thus every
$M\ge\lceil4\cdot3^{r_0}/\gamma\rceil$ has Fourier average of
modulus at most $\gamma$. Without a tail modulus the same argument
still proves convergence. In the linear case use $d=1$, the first
coordinate and any fixed disagreeing pair with $\eta=1$.

**Digit frequencies.** For rational $0<\epsilon<1$ set
$\tau=\epsilon/8$ and $L=\lceil(4/(\epsilon\tau))^2\rceil$.
Apply the preceding modulus for $1\le |h|<L$ at
$\gamma=\epsilon/(8L)$ and take the maximum cutoff.
For any half-open interval of the circle, bound its indicator above
and below by $[0,1]$-valued ramps of Lipschitz constant $1/\tau$
using distance to the interval and to its complement respectively
(upper $\max(0,1-\mathrm{dist}/\tau)$, lower
$\min(1,\mathrm{dist}/\tau)$). Each integral differs from the length
by at most $2\tau$. Convolve each ramp with
$L^{-1}|\sum_{j=0}^{L-1}e(jt)|^2$. This nonnegative kernel has integral
one by orthogonality, degree $L-1$, and second moment in circular
distance at most $1/(4L)$ by the geometric sum and
$|\sin\pi t|\ge2|t|$ on $[-1/2,1/2]$. Thus the uniform smoothing
error is at most $1/(2\tau\sqrt L)$ by Cauchy–Schwarz.
The convolved coefficients have modulus at most one and the constant
term is the ramp integral. Interval discrepancy is therefore at most
$2\tau+1/(2\tau\sqrt L)+2L\gamma<\epsilon$.
This includes each base-$b$ word cylinder with $M$ overlapping starts
and the terminating convention. For words wholly inside an initial
digit string use its length minus the word length plus one as $M$.

These rates require fixed data including quantitative separation.
For a computable pattern with a supplied height bound and a promised
nonconstant rational restriction with valid denominator, one can
also find this data by dovetailing strict interval witnesses for
$|Q(\ell,X)|>a$ and a nonzero directional derivative over pairs
and dyadic thresholds, using §6 and the tails. For arbitrary
post-selected patterns there need be no such effective input.
At any proposed common horizon a singleton label can be born so late
that all those iterates are in the first digit interval. Thus even
binary unions admit no uniform such rate without a witness constraint.

## 6. Deterministic descent and paths

Fix the single computed partition. Absolute convergence gives
$X-p\in V$, which is closed. If $V=0$ there is no nonconstant
restriction. Otherwise choose a matrix $U$ of independent differences
$v_{j_s}-v_0$ spanning $V$ and a rational left inverse $B_0$ by a
nonsingular row minor. Then $X=p+Ut$ with $t=B_0(X-p)$.
Suppose a nonzero polynomial over $F$ vanishes at $t$ and choose
one, $Q_0$, of least total degree. Its degree is positive. In
characteristic zero some partial is a nonzero polynomial of smaller
degree and has nonzero value there. The lift $Q_0(B_0(x-p))$ is a
polynomial over $F$. Its derivative at $X$ along the corresponding
column difference equals this partial. Take a template agreeing
locally with the lift as in §2 and any rational positive gap smaller
than the derivative modulus. Section 5 at $y=0,b=2,h=1$ contradicts
the constant phase one. This proves independence for these coordinates.
It uses no second random outcome or probability-one assertion.

Now a nonzero denominator polynomial on $A$ stays nonzero at $X$.
In affine variables a nonconstant rational function has a partial
with nonzero numerator. Indeed over the field of the other variables
a reduced nonzero fraction $a_0/b_0$ with derivative zero satisfies
$a_0'b_0=a_0b_0'$. Coprimality forces each polynomial to divide its
derivative, hence both are constant in that variable by degree and
characteristic zero. Eliminate variables successively if all partials
vanish. Independence makes the nonzero numerator stay nonzero at $t$.
A sufficiently small regularization radius now gives the correct
value and derivative near $X$, so §§4–5 apply. No division at a pole
is asserted. For complementary indicators $A$ is the line
$x_1+x_2=\ell$. The product is nonconstant, the sum is constant and
the denominator $x_1+x_2-\ell$ is invalid. Repeated coordinates
likewise kill their difference.

Label a finite binary string $\sigma$ by
$2^{|\sigma|}-1+\mathrm{int}_2(\sigma)$, including the empty string
at zero. For each infinite path take the sum over its prefix labels.
Any finite tuple of distinct paths has a depth separating them with
a spare string. The columns at that depth contain all unit vectors
and zero, so the affine space has full rank and all such tuples are
algebraically independent over $F$. The all-zero path gives the
explicit computable irrational

$$
\sum_{\substack{m\ge1\ {\rm odd}\\ \lambda(m)+1\ {\rm a\ power\ of}\ 2}}
\frac{2}{m3^m}.
$$

Indeed the predicate is decidable and the discarded tail is at most
$3^{-t}/(t+1)$ after slot $t$. Its value is transcendental over $F$
and absolutely normal. The same computation is uniform relative to
a path oracle. Injectivity and uncountability preclude computability
of every path sum.

As [Phase 83 Fields §2.5](../../phase83/Fields/README.md#25-step-5-exclusion-of-ln-2-and-computability)
and [BA-325](../../../docs/barriers.md#ba-325) warn, any field
containing all computable reals contains $W_0$ for a computable
partition. The nonconstant test $x-W_0$ at that singleton fails.
A uniform enumeration of all computable reals with uniform approximation
is itself impossible. Starting with $[0,1]$, keep a closed outer third
certified to avoid the next listed real by refining intervals until
one third is disjoint. The computable limit misses the whole list.
Our fixed field and total descriptions avoid both obstructions.

## 7. Interface with Package B

For each fixed deterministic test and **every** earlier permutation
tuple, take the finite product and first-slot filtration of §2.
For every center, restriction and candidate use the atom averages there.
The bound in §3 is a probability over that finite product alone.
It controls all $0\le t\le D_r$ with
$D_r=s_{r+1}-s_r$, $s_r=\lceil3^r/\alpha\rceil$, by taking retained
starts in $[s_r,s_r+t)$. Divide by $3^r$, including at partial
prefixes. For ternary $s_r=N$, $D_r=2N$, $x=n$.
The block factor in §4 uses $J_n$ wholly beyond the lower field,
even if another block straddles it.

For comparison with
[Phase83ShellAssembly](../../../NormalityChecker/Phase83ShellAssembly.lean#L743)
one can instead put all permutations on the product space and reveal
whole blocks by first slot globally. For a retained start the finite
atom formula gives a version on every history since all previous shells
are revealed. For a fixed test family indexed countably as in that
theorem, use the following conventions.

* Take $K_0=w_0=1$ **only for the auxiliary observation shell zero**
  with physical slot 1 deterministic. The search starts at $r=1$.
  The unmodified $K=3$ at zero would make the two capacity inequalities
  incompatible. Note that Package B ([Phase84ConcreteMean.lean](../../../NormalityChecker/Phase84ConcreteMean.lean))
  uses `Kc r = max 1 (r / 4)`, which agrees with $K_0 = 1$ at $r = 0$ and
  with $K_r = \lfloor r/4\rfloor$ on every $r \ge 12$, while taking
  `Kc r ∈ {1, 2}` rather than $3$ on the finite prefix $1 \le r \le 11$
  (affecting only $3 \le n < 3^{12}$, harmless for Cesàro limits). With
  $c_r=\lfloor N/K\rfloor$, $c_rK\le N$ and
  $4N+1\le8Kc_r$. Check $r=0,1$ directly ($c=1$ in both), then
  $8Kc_r\ge8N-8(K-1)$ suffices since $N\ge3K$ for $r\ge2$.
  For a fixed linear height use $w$ and net size $m_r$ with
  entropy $\log m_r$. For fixed $d$ the $d$-column count can instead
  be charged by multiplying net size by $(2H+1)^{(d-1)w}$ and taking
  its log, still admissible. The growing search family uses §3 directly.
* For every local index $k\ge0$ compute the raw cuts at $n=s_r+k$.
  Clamp each to $[0,3N-1]$. These are monotone and nested at step
  $8K$ even beyond the actual starts. At zero, $B_{n+8}-B_n$
  is even and at least $8\alpha-2>2$, hence at least 4.
  Use the genuine phase through the clamped upper cut on **all**
  starts, including discarded ones. This is measurable by that cut,
  has modulus one and requires no labels beyond the current restriction.
  On omitted starts charge one for each mean and at most two for each
  centered term if passing from the retained estimate to this convention.
  Thus the sum of mean moduli on actual starts is bounded by $O_r$
  plus the retained §4 bounds times $N$ (with the linearization phase
  error included). For the designated linear test this holds for every
  history once its fixed pair is active.
* For a fixed pattern and center sequence let the designated index
  select the actual deterministic restriction and center at each shell.
  Define $W(n)$ for $\alpha n\ge1$ by stitching exactly these clamped
  phases on the unique shell containing $n$, and choose any unit value
  before that. This gives the required equality **for every outcome**
  and $k<D_r$. The infinite phase generally depends on unrevealed
  blocks and cannot be substituted in that equality.
  For every shell prefix the sum of absolute transfer errors is at most
  $2O_r+40N|h|(3^{-N}+9GB3^{-K})$ whenever the center covers $y$,
  by §4 and modulus one on discarded starts. This is $o(N)$, hence
  gives $o(M)$ globally by the geometric summation of §5.
  The countable almost-sure assembly alone would give neither the
  every-past selection nor the post-selected uncountable conclusion.

## 8. Finite certificate and limits

[Checker](checker.py) · [inputs](inputs.json) · [expected output](expected_output.txt)

The toy search uses the exact ternary shell $N=9$ and cuts $K=3$
with **artificial width two** so that all 16 current tuples can be
enumerated. The true width here is one. Shell 1 has a frozen pair
and remainder, first biased in reverse order, then in forward order.
The lower cut 10 reveals the block starting at 9, and the upper cut
21 reads only one slot of its last block. For each candidate, prefix
increment, signed frequency, pattern and observable, the checker
compares the multiset law of rational turns modulo one under direct
completion to grouping all candidates by visible slots, up to the
irrelevant multiplicity. The nonlinear test uses a signed square
times a regularized reciprocal. Constant tests give exact prefix ties,
opposite signs give conjugate sums, and the two histories give different
winners. Replacing conditional laws by point masses would fail the
nonzero-increment control. Separate controls check actual schedule
births, empty shells, capacities, signed coefficient intervals, reciprocal
joins and a rejected zero-containing denominator enclosure.

For these rational turns the checker uses 24 terms of each arctangent
series from §2, floors radians on the $2^{-36}$ grid, and evaluates
the degree-63 Taylor polynomial by integer arithmetic. In grid units
the angle error is below two, the Taylor error below one and coordinate
rounding costs less than two in norm. Six units suffice per phase.
The checker takes integer square roots after maximizing squared norms,
with one final grid unit allowed for rounding. The precision test
includes both the phase and its conditional average. These controls
are finite only.

On Hail with Python 3.14.4, in a private temporary directory under
/tmp removed by an exit trap, both commands succeeded and both outputs
matched each other and the expected 454 LF bytes, SHA-256
`e25ebf2a38fad08ccfafd960fac6ada1130e73065e09832425b92915cfae0b6e`.

~~~sh
python3 -I -B checker.py > plain
python3 -I -B -O checker.py > opt
cmp plain opt && cmp plain expected_output.txt
~~~

**Strongest objection.** A final derivative or label witness can
encode the chosen history. Conditioning the probability argument on
that witness would invalidate the fresh-block law. The search includes
even constant and singular restrictions and never filters on the
derivative. The gap is used only to bound already defined atom averages
on the selected trajectory. A useful next formal test is equality of
the finite completion formula with the conditional expectation for a
lower straddler and a partial upper block. No missing paper lemma is
needed for the stated theorem. This note does not verify that identity
in Lean or claim a practical evaluator.

Prepared with AI assistance from base
`0038506b2c787044850f7ccb90923564ae89d94f`.
Cross-model review is not independent human peer review.
