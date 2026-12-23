# Rational separation in the odd logarithm partition

**Paper proof.** There is a single deterministic partition of the positive odd
integers with class sums

$$
\widetilde W_i=\sum_{\lambda(m)=i} a_m,\qquad
a_m=\frac{2}{m3^m},\qquad \sum_i\widetilde W_i=\ln 2.
$$

Every nonzero finite integer row $c$, extended by zero, has
$X_c=\sum_i c_i\widetilde W_i$ of irrationality exponent exactly two.
Explicitly, given $c$ and rational $\varepsilon>0$ one can compute a
denominator threshold beyond which $|X_c-p/q|>q^{-2-\varepsilon}$ for
all integers $p$. The same holds for nonconstant rational affine forms
in finitely many of the class sums. The partition also has the full
zero-background LS-44 conclusion for bounded integer columns, including
post-selected columns, relative algebraic independence and absolute
normality of nonconstant rational images on their affine spans. A class
sum can be approximated to $2^{-n}$ in $n^{7+o(1)}$ bit time for fixed
label. Its selector differs from LS-44 at slot 9.

[Fixed LS-44 $W_0$ and its remaining obstacle](Fixed.md) ·
[Selector](selector.py) · [Finite checker](checker.py) · [Replay](Replay.md)

## 1. Guarding a signed row at one block

Fix a row with $H=\max_i |c_i|\ge1$. At a complete block of width $w$
starting at $m$, the labels $0,\ldots,w-1$ must include two distinct
coefficients. Take $u=0$ and the least $v$ with $c_v\ne c_0$.
Use the two permutations with $u,v$ in the first two slots in either
order, placing all remaining labels in increasing order. Write $S$ for
the exact disclosed row sum before $m$. The common placement of the
other $w-2$ labels cancels their entire contribution in the difference
of the candidate block sums. Its magnitude is

$$
|c_u-c_v|(a_m-a_{m+2})>\frac89 a_m .
$$

For every odd $t$, $\sum_{k\ge0}a_{t+2k}\le(9/8)a_t$ by the geometric
series with ratio $1/9$. After a candidate block, the rest of the signed
row lies within $R=(9H/8)a_{m+2w}$ of zero, with no restrictions on
later decisions. Let $J_1,J_2$ be the two closed intervals centered at
the two candidate partial sums including $S$, with radius $R$. Since
$H\le 9^{w-1}$ at an eligible block, $2R\le a_m/4$. The interval gap
exceeds $(8/9-1/4)a_m>a_m/2$. Using an independent tail immediately
after slot $m+2$ would give a radius proportional to $H/81$, losing
this inequality for large heights. The full fixed permutation pays
for that height while keeping the coefficient difference at least one.

All completions are in $I=[S-(9H/8)a_m,S+(9H/8)a_m]$. Both candidate
intervals are also inside $I$, by bounding each known absolute
contribution and the tail separately. Enlarge $I$ by $g=a_m/4$ at both
ends. Two distinct reduced fractions of denominator at most
$Q_m=\lfloor(16Ha_m)^{-1/2}\rfloor$ are at least $1/Q_m^2$ apart
when $Q_m\ge1$. The enlarged length is $(9H/4+1/2)a_m<16Ha_m$.
There is therefore at most one such fraction in the enlarged interval,
including its endpoints. With no such fraction choose the
lexicographically first of the two permutations. Otherwise maximize
the distance of the closed candidate interval to that fraction, breaking
ties lexicographically. The two intervals have gap greater than $2g$,
so at least one has distance greater than $g$. Fractions outside the
enlargement have distance greater than $g$ from $I$. This proves on the
chosen branch, for every continuation,

$$
|X_c-p/q|>a_m/4\qquad (p\in\mathbb Z,\ 1\le q\le Q_m).
$$

The test is exact. To find a minimum-denominator fraction in a closed
rational interval $[L,U]$, return $\lceil L\rceil$ if it is in the interval.
Otherwise $k=\lfloor L\rfloor=\lfloor U\rfloor$, and inversion transforms
the interval to $[1/(U-k),1/(L-k)]$. Recurse and return $k+1/z$ from the
answer $z$. After the first inversion the intervals are positive. In a
positive interval containing an integer, $\lceil L\rceil$ minimizes both
positive numerator and denominator since $p\ge Lq\ge L$. On inversion,
if $z=A/B$ is reduced, the transformed pair is $(kA+B,A)$ and stays
reduced. For nonnegative $k$ both components are coordinatewise
nondecreasing in $A,B$, proving both minima inductively. A possibly
negative initial $k$ still preserves the denominator minimum. In
forward recursion each endpoint follows the Euclidean algorithm.
Reversing endpoints on inversion permutes the two tracks. This covers
negative intervals, integers, singletons and closed endpoints.
Comparing the minimum denominator with $Q_m$ handles both guard cases
without listing rationals. The cap uses an integer square root after
dividing the rational reciprocal by its denominator and flooring.

## 2. One schedule for all finite rows

Set slot 1 to zero and use the [Early selector's schedule and test
semantics](../../phase86/Selection/Early/selector.py) on the actual
history, except at the following reserved blocks. Shell 2 has $N=9$,
width 3 and three complete blocks. Reserve the first block for the
singleton row of label 1. For $3\le r<216$ all blocks have width one.
From $r=216$ use the LS-44 slots with $N=3^r$,
$K=\max(3,\lfloor r^{1/3}\rfloor)$, $w=\lfloor K/3\rfloor$ and
$B=\lfloor N/w\rfloor$ complete blocks. The remainder keeps its fixed
labels $0,1,\ldots,N-Bw-1$.

Index 0 denotes the row $(1)$. For positive index $i$, remove the
leading one from its binary numeral. Parse the remaining string as
unary integers $1^t0$ and decode $2k$ as $k$ and $2k+1$ as $-k-1$.
Skip malformed or empty strings and those ending in a zero coefficient.
Each nonzero finite integer row has such an index after removing trailing
zeros. For $j=0,\ldots,r-1$, the zero-based block rank is
$\lfloor jB/r\rfloor$ and its row index is the 2-adic valuation of $j+1$.
Reserve this block if the decoded row is nonempty, has length strictly
less than $w$, and $H\le9^{w-1}$. The length test ensures a zero label
and a nonzero label are both available. Ranks are distinct since $B\ge r$.
Every unreserved complete block takes the lexicographically first
minimum of the actual Early score. This policy defines all labels from
left to right, independently of the requested last slot.

Fix one encoded row of index $i$ and set $P=2^{i+1}$. Its mesh indices
satisfy $j+1\equiv 2^i\pmod P$. It appears in each shell once
$r\ge P$ and the width and height tests hold. The first index is
$P/2-1$ and the last is at least $r-P$. The start at mesh index $j$
is $N+2w\lfloor jB/r\rfloor$ and differs downwards from
$N+2Nj/r$ by less than $4w$ including the effect of the remainder.
For consecutive reservations $m<m'$ for this row whose earlier shell
is $r$, their spacing within the shell is at most $2NP/r+4w$.
Across its right endpoint the spacing is at most
$2NP/r+4w+3NP/(r+1)$. Since $4w\le N/r$ for $r\ge216$,
in either case $m'/m\le1+6P/r$.

Given rational $\varepsilon>0$ choose an integer $r_*$ at least
$216$, $P$, $24P/\varepsilon$, $6P$, and
$[3\max(2,1+\operatorname{len}(c),1+\lceil\log_9 H\rceil)]^3$.
These bounds persist. Let $m_*$ be the first reservation in shell
$r_*$. For an integer $q>Q_{m_*}$ take the first reservation $m'$ with
$q\le Q_{m'}$ and denote its predecessor by $m$. The caps are
nondecreasing and tend to infinity for the fixed row. In particular
$q>Q_m$ implies $q>(16Ha_m)^{-1/2}$, giving
$a_m>1/(16Hq^2)$. With $\delta=6P/r\le\min(1,\varepsilon/4)$,

$$
a_{m'}\ge a_m^{1+\delta}.
$$

Indeed $m'/m=t\le1+\delta$ and
$\log(1/a_{tm})=tm\log 3+\log(m/2)+\log t
\le t\log(1/a_m)$ since $\log t\le t-1$ and $\log(m/2)\ge1$.
Combining these estimates gives

$$
|X_c-p/q|>\frac{q^{-2-\varepsilon/2}}{4(16H)^2}.
$$

It suffices additionally to require
$q\ge [4(16H)^2]^{\lceil 2/\varepsilon\rceil}$. This is an effective
threshold independent of which unreserved choices were made.
Keeping $\delta$ as a function of $r$ gives the stronger displayed
rate with $\varepsilon/2$ replaced by $12P/(\log_3\log_3 q-2)$
for sufficiently large $q$. Indeed $q\le Q_{m'}$ implies
$\log_3 q\le m'$ and $m'<3^{r+2}$.
The guarded inequalities themselves show irrationality by considering
any fixed rational at all later reservations, and Dirichlet supplies
infinitely many reduced approximations of error less than $1/q^2$.
Thus the exponent is exactly two. Adding rationals and multiplying by
nonzero rationals preserve the exponent. For $Y=(a/b)X_c+c_*/d$
with integer $a\ne0$, $c_*$ and positive integers $b,d$, map $p/q$
under the inverse affine map to the fraction with numerator
$bdp-bc_*q$ and denominator $adq$, moving the sign to its numerator
if needed. Use the bound for $X_c$ at the positive denominator
$|a|dq$, allowing unreduced fractions, and multiply the distance
by $|a|/b$. A smaller exponent overhead for $X_c$ absorbs the
fixed factors with an effective threshold for $Y$.
The lower bound follows from irrationality and Dirichlet.

## 3. Centered potentials and full normality

We use [LS-44 §§1–3](../../phase85/Efficient/README.md#1-the-finite-family)
for the test family, phase error, cuts and conditional forecasts. From
shell 216 the Early code tests $\max(w,3)$ columns to handle its old
labels. It still permutes exactly the $w$ active labels in the current
shell. The only different transient test count comes at $w=2$, where
the number increases by at most $(2K+1)^K$. All past labels enter the
phase, including those chosen by earlier guards. The auxiliary law at
each shell is the full product of uniform permutations conditional on
the actual frozen past. Future guards do not enter this law.

With the LS-44 cuts $l_n,u_n$ and block disclosures $s_n,t_n$, form
$Y_n=Z_n-\mathbb E[Z_n\mid\mathcal F_{s_n}]$ for the rounded phase
$Z_n$. Each grid forecast at a node is the conditional mean of a
prefix sum of $Y_n$. For a new disclosure at block $j$, it changes only
for $s_n<j\le t_n$. If $j\le s_n$ the mean is zero by the tower law.
If $j>t_n$ both terms are already fixed. In the changing range the
increment is a difference of conditional means of $Z_n$, also at
$j=s_n+1$. In computing the lower mean from the prescribed prefix
through $s_n$, enumerate all subsequent permutations through $t_n$
again, including already chosen guard blocks. This uniform average is
taken on the actual new prefix each time. Hence the $8K$ affected
starts per test and the $4$ bound on a one-start increment still
give $32K$ per forecast coordinate. The LS-44 straddler convention
discloses the whole block at its first slot. With $u_n<3N-2(N\bmod w)$,
no retained phase reads a current remainder. Older remainders are
simply part of the disclosed history.

For $T'$ test and grid-prefix pairs, put $d_*=32K\sqrt{T'}$ and
$V_j=\sqrt{\Phi_j}$, the Euclidean norm of the vector of forecasts.
Uniform averaging of the child forecasts gives the parent. Thus the
quadratic mean increment is at most $d_*^2$ and a greedy step gives
$V_j\le\sqrt{V_{j-1}^2+d_*^2}$. At a forced step,
$V_j\le V_{j-1}+d_*$ by the triangle inequality, with no bound needed
on the effect of past guards on the uncentered values. After $g_0$
greedy and $f_0$ forced steps, $V_j\le d_*(\sqrt{g_0}+f_0)$ by induction,
using $\sqrt{(s+f)^2+1}\le\sqrt{s^2+1}+f$ for $s,f\ge0$.
The root is zero. Since $B\le5N/K$ and $f_0\le r$, each true
centered retained prefix, divided by $N$, is bounded by

$$
\sqrt{5120T'K/N}+\frac{32Kr\sqrt{T'}}{N}
+\frac4N\left\lceil\frac{5N}{32r}\right\rceil+\frac{130}{D}.
$$

Here $D$ is the least power of two at least $4096r$. The last two
terms pay at most $4$ for each off-grid observation and $26/D$ per
rounded centered observation. The sufficient asymptotic range of
forced counts is $f_0=o(N/(K\sqrt{T'}))$, leaving room for any
fixed power of $r$. The displayed choice even preserves the inherited
$2/r$ centered bound for $r\ge216$. In that range,

$$
5120T'Kr^2\le5120\cdot132\,r^9(2K+1)^{Kw+K}<N .
$$

Indeed $(Kw+K)\log(2K+1)\le r/6+K^2/2\le r/4$ and
$14+9\log r<r/2$ there. The first term is at most $1/r$.
The second is at most $1/(4r)$ by $16Kr^2\le5N$.
The last two total at most $(5/8+1/16+130/4096)/r$ using $N\ge64r$.
Shell 2 is finite and centered sums vanish for the width-one shells.

To restore means we use [LS-44 §§5–6](../../phase85/Efficient/README.md#5-restoring-the-true-means).
Those estimates need a fixed regularized template $f$, a fixed base
and frequency, a directional gap at the final point, and uniform fresh
permutations in the auxiliary lower-field average. They apply to the
new history as follows. The shell-start vector is within
$3Hd\,3^{-N}/N$ of its final value for **every** label history with
coefficient bound $H$ in dimension $d$. Freezing the slope there
retains a fixed fraction of any positive directional gap for all
sufficiently large shells. The intercept is the exact value at the
lower cut on each disclosed history. Linearizing the fresh part uses
only the derivative bounds and the tail bounds on each completion.
The fresh full block in $(l_n,B_n]$ remains uniform in that auxiliary
average. The witness versus modal-column estimate and real-frequency
mesh bound can therefore be used with their original constants,
regardless of future guards. In the notation of those sections, each
raw shell prefix divided by $N$ has Fourier sum bounded by

$$
2/r+O_r/N+C_MK^{-1/8}
+5(2H+1)^{d/2}/\sqrt w
+40|h|(9GB3^{-K}+27TB^2 3^{-N}9^K/N),
$$

where in this formula $B=Hd$, $G,T$ bound the derivatives and $O_r$
counts omissions. These terms tend to zero for every fixed regular test.
The sum of shell scales through a prefix of length $M$ is at most
$3M\log_3(b)/2$. For any positive target, make the normalized bound
uniformly smaller than the target on all sufficiently late shells.
The earlier shells contribute a fixed finite sum. This proves that the
global Fourier averages tend to zero for every nonzero integer frequency.
Weyl's criterion gives all overlapping word frequencies in every base.

For general columns $v_i$, put $X=\sum_i v_i\widetilde W_i$,
$F=\mathbb Q(\ln2)$ and $A=\ln(2)v_0+\operatorname{span}\{v_i-v_0\}$.
Zero-background coverage eventually includes any fixed test and pair of
witness labels, even for bounded columns chosen after selection.
The [LS-44 descent](../../phase85/Efficient/README.md#7-descent-on-the-selected-partition)
then proves relative algebraic independence of the coordinates on $A$
in a basis of differences. A minimal-degree vanishing polynomial would
have a nonzero derivative at the point along some basis difference,
making the value zero contrary to the regular-point conclusion.
Consequently a nonzero restricted denominator stays nonzero and a
nonconstant rational restriction has a surviving directional derivative.
The same regular-point argument proves its absolute normality.
For a joint tuple, apply this conclusion to each nonconstant integer
character, using the usual torus Weyl criterion. The block counts remain
those of LS-44 and give $\Theta(X_0/(\log X_0)^{1/3})$ occurrences
through $X_0$ for each fixed label. Shell 2 only changes the finite
initial count.

## 4. Bit costs and scope

The old score costs $N^{7+o(1)}$ bit time and $N^{2+o(1)}$ workspace
per shell by the [LS-44 arithmetic account](../../phase85/Efficient/README.md#4-bit-account-independent-of-the-checker).
The extra restrictions at width two occur in finitely many shells.
A scheduled index uses $O(\log r)$ bits and its decoded row uses
$O(\log r)$ bits, a loose bound. There are at most $r$ guards.
An exact row prefix and both intervals can be built with $O(N)$
terms, each with $O(N+\log r)$ bits before summing, so all operands
have $O(N^2)$ bits by product denominators. Generating powers
separately by squaring takes $O(\log N)$ arithmetic operations per
term. With schoolbook arithmetic and quadratic gcd this costs
$O(N^5\log N)$ bit operations per guard. For $L=O(N^2)$-bit inputs
the interval inversion routine has $O(L)$ Euclidean steps and
$O(L)$-bit endpoints. Each reconstructed fraction on a positive
interval minimizes both components there, so either endpoint
bounds its component sizes. The initial possibly negative
translation also preserves the $O(L)$ bit bound.
Schoolbook division, multiplication or gcd bound the work per step
by $O(L^2)$, and $O(L^2)$ bits suffice even if all shifts are stored.
Using the sharper prefix denominator bound below makes this workspace
fit the old one. Integer square root by binary search also uses
$O(L^3)$ bit time. Thus even the loose combined guard time
$O(rN^6+rN^5\log N)$ fits the old shell cost.

For workspace, every prefix denominator divides
$3^{3N}\operatorname{lcm}(1,\ldots,3N)$, which has $O(N)$ bits by
the dyadic binomial coefficient proof in
[LS-66 §4](../../phase87/Separation/Dominance.md#4-guards-and-actual-work).
Each interval adds only a bounded number of slot weights, whose
combined denominators obey the same bound with cutoff $3N+O(w)$.
Using reduced fractions therefore gives $L=O(N)$ for the guard,
including the reciprocal used for the cap. The same bound applies to
numerators by the coefficient bounds. The guard uses $O(N^2)$ workspace
even with the looser estimate for its stack. There is no lexicographic
search over exponentially many denominators. All loops terminate,
with no adaptive precision required.

Summing stages gives cold bit time $m^{7+o(1)}$ and workspace
$m^{2+o(1)}$ in the numeric slot $m$. For $2^{-n}$ accuracy in a
fixed class sum, build the history through slot at most $n+2$, sum
the requested terms and round to $n+1$ fractional bits as in LS-44.
The same complexity bounds hold in $n$ and for any fixed finite row
after adding a constant precision allowance for its height. These
are absolute-error costs. Full exact digit extraction near boundaries
is a separate bit task.

The new exponent statement is simultaneous for finite integer rows.
The proof of the full normality law covers many more patterns, but
there is no guard enumeration here for arbitrary bounded rows or for
nonlinear expressions. For nonlinear irrationality exponents the local
two-box separation would have to hold at the right scale and across
poles or vanishing gradients, with effective row-specific deadlines.
The construction gives no uniform positive badly-approximable constant.
For the fixed original $W_0$, even a finite exponent is open by the
methods in [the fixed-stream audit](Fixed.md).

Prior absolutely normal numbers with exponent two include the
badly approximable numbers obtained using restricted continued
fractions by Queffélec–Ramaré (*L’Enseignement Mathématique* 49,
2003, pp. 335–356). Within this project, GF-94 and GF-101 already give a
computable cap-two generator and a computable real closed tower with
cap-two generators, respectively. The cap applies to the generators
in those statements, while the normality coverage extends to the
specified algebraic images. The present argument uses a single
partition of a specified logarithm series, with an effective
exponent-two result for **every** nonzero finite integer row and
the bounded-column pattern law of LS-44. Its proof uses the earlier
LS-44 arithmetic estimates, not the Fourier decay of the
continued-fraction constructions. It makes no priority claim for
normal numbers with prescribed irrationality exponent.
[Queffélec–Ramaré](https://ramare-olivier.github.io/Maths/contenu.html) ·
[GF-94](../../phase30/arithmetic-applications.md#f5-computable-selection-at-continued-fraction-cap-two) ·
[GF-101](../../phase31/cap-two-fields.md) ·
[Baker–Banaji, Theorem 1.2](https://doi.org/10.1007/s00208-025-03091-z)
