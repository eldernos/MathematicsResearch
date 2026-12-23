# A quantitative gap from maximal radix discrepancy

See the [Lean implication](Lean.md) and the [stronger arithmetic application](../Radices/SharedFibre.md). The earlier budget below is sufficient for the original target.

**Paper proof.** Let $D_N(x;b)$ be the supremum, over half-open intervals in
$[0,1)$, of the absolute difference between the interval length and the fraction
of the $N$ points $\{b^n x\}$, $0\le n<N$, lying in it. Set $L=\log N$,
$l=\log L$ and $F(N)=L^{5/4}/l^{3/4}$. For each positive rational $s\ne1$,

~~~math
 N(1-D_N(\log s;2))\gg_s L F(N)=\frac{L^{9/4}}{l^{3/4}}.
~~~

The binary proof selects $\gg_s F(N)$ hits at distance at least $106/257$ from
the nearest integer, even within $[\lceil\sqrt N\rceil,N)$ and separated by
$\lfloor(\log_2 N)/2\rfloor$. The same discrepancy exponent holds in every
fixed radix for each fixed $x=u\log s+v$ with $u,v$ rational and $u\ne0$.
Section 5 gives the uniform range $2\le b\le N/F(N)$ with the explicit radix
factor $1/\log b$. Section 6 proves the corresponding implication for $\pi$
from Darling's Theorem C, treated as an **External input**. All asymptotic
statements here are for every sufficiently large integer $N$ in the stated
range. Logs without a subscript are natural.

The base is `fa73d60f7b49455953a164a74c8ae4d362bd58f6`, tree
`d253c449a7068a8b7b47f140abb39c8c93aa76f1`.

## 1. The excess budget and selection

Write $y_n=\|(b-1)b^n x\|$ and call $n$ a hit if $y_n\ge c_b$, where
$0<c_b\le1/2$. For any infinite sequence of positive hits $n_j$ in increasing
order set $g_j=n_{j+1}-n_j$, $\ell_j=\log(n_{j+1}/n_j)$ and $t_+=\max(t,0)$.
The transfer assumes a constant $C>0$ and a nonnegative budget $E(d)$ such that
for every sufficiently large integer $d$ and every integer $J\ge1$,

~~~math
 \sum_{j\le J}(\ell_j-C/d)_+\le E(d). \tag{1}
~~~

Fix integers $n_1\le P<N$ and $1\le K\le P$. Select the first hit in
$[P,N)$, then the earliest hit at least $K$ beyond each selection. Write $M$
for the number selected. Delete $[n,\min(n+K,N))$ for each selected $n$.
These windows are disjoint as half-open intervals. A hit at $P$ starts a
window there, adjacent windows cause an empty wait, and a hit at $N$ cannot
be selected. Every nonempty component $[a,z)$ of the remainder contains no
hit, so $n_j<a<z\le n_{j+1}$ for one original gap. In the initial wait the
left hit may be below $P$. In the terminal wait the right hit may exceed $N$.
If $M=0$ the whole range is such a wait. Between any two nonempty waits
there is a selected hit at the start of a deleted window. The two waits
therefore charge distinct original gaps. More generally a partition with
several disjoint pieces in the same gap can charge their union once, since
its logarithmic length is at most the original gap length.

The log length of each deleted window is at most $\log(1+K/P)\le K/P$.
Each of at most $M+1$ waits costs at most $C/d$ plus its charged excess.
The gaps charged are a finite subset of one prefix, including the gap that
crosses $N$ if needed. Thus, with $T=\log(N/P)$,

~~~math
 T\le M K/P+(M+1)C/d+E(d),\qquad
 M\ge\frac{T-E(d)-C/d}{K/P+C/d}. \tag{2}
~~~

Equivalently, (2) follows from the local hypothesis that the summed log
length of any finite collection of disjoint hit-free integer intervals in
$[P,N)$ is at most $C/d$ per interval plus $E(d)$ in total. This version
does not require a hit before $P$ or after $N$. The proof also works when
deleting disjoint cells of length at most $K$ that cover all hits. For the
all-prefix hypothesis, two nonempty waits separated by such an occupied
cell still charge distinct gaps.

**Binary input.** At $c_b=106/257$ for radix $b=2$ (depth three), CC-79 supplies (1) with $C=17$ and
$E(d)\ll d^4(\log d)^3$. Its uniformity is in
$J$ as well as in all sufficiently large integers $d$. In detail, the
arithmetic cutoff $P_d$ there has $\log P_d=O(d^4(\log d)^3)$ at fixed depth
$r=3$. Charge all log length below $P_d$, including the left portion of a
crossing gap, to $\log P_d$. On or above $P_d$, the hit unit costs at most
$1/d$ if present. The remaining quiet segment has at most eight runs, with
cost at most $2/d$ per small run. All large runs, across the entire prefix,
cost at most (13) in total. In particular one can apply the run reduction
afresh to the clipped quiet segment of the crossing gap. The entire
prefix obeys (1), even if its last right endpoint is beyond the desired
observation time. The same proof bounds each finite interval in a
hypothetical infinite quiet tail, contradicting unbounded log length.
[CC-79, §5, (13)–(14)](../../phase87/Visits/Frequency.md#5-packing-disjoint-waits-and-deriving-1)

For $x=\log s$, CC-80 changes the centers and charges the extra integer and analytic factors in
CC-79's determinant. Its exception theorem still holds for the fixed
multiplier $D=131070$ of depth three, at all sufficiently large $d$ depending
on $s$. The packing above uses only this theorem and the unchanged binary
quiet-run identity. It therefore gives (1), including the crossing gap,
with $C=17$ for each $s$ and $E(d)\ll_s d^4(\log d)^3$. CC-80's stated
count by itself would not establish this excess estimate.
[CC-80](../../phase87/Visits/RationalLogs.md#changing-the-centres)

**Choosing $d$.** For any $E$, choose an admissible integer $d=d(N)$ with
$E(d)\le T/2$ and $C/d\le T/4$. Then (2) gives $M\ge T/(4(K/P+C/d))$.
If $dK/P\le C$ this is at least $dT/(8C)$. More generally $dK/P=O(C)$
suffices, with the corresponding constant. The exact inequality still
applies with larger spacings. Replacing $K/P$ by $\log(1+K/P)$ can further
improve it. This is a bound on total deleted log time, separate from the
pointwise fact $\ell_j\to0$ that follows by applying (1) at each fixed $d$.
The budget does not locate the last gap exceeding a specified tolerance.

For $P=\lceil\sqrt N\rceil$, $T=L/2+o(1)$. If
$E(d)\le B d^a(\log d)^\gamma$ with fixed $a>0$ and real $\gamma$, take

~~~math
 d=\left\lfloor\lambda L^{1/a}/l^{\gamma/a}\right\rfloor . \tag{3}
~~~

Indeed $E(d)/L\le B\lambda^a a^{-\gamma}(1+o(1))$. A fixed sufficiently
small $\lambda>0$ makes $E(d)\le T/2$. Thus $M\gg dL$ for all integer
$1\le K\ll P/d$, including every fixed multiple of $L$ for large $N$.
The visit lower bound is $L^{1+1/a}/l^{\gamma/a}$, also for that spacing
range. Taking $(a,\gamma)=(4,3)$ in (3) gives $F(N)$. The same clock proof
works with $P=\lceil N^\alpha\rceil$ for fixed $0<\alpha<1$, using
$T=(1-\alpha)L+o(1)$.

## 2. Circular arcs and two disjoint-block arguments

An arc $I$ of length $w\in[0,1]$ and start $a$ consists of the points with
$\{z-a\}<w$. Its complement starts at $a+w$ modulo one and has length
$1-w$. This includes the empty and full circle. The complement reverses
the signed excess, with no endpoint correction. Every wrapping arc is the
complement of a linear interval, so if $O(I)$ counts the sampled indices
outside $I$, then

~~~math
 N(1-D_N(x;b))=\inf_I (O(I)+Nw). \tag{4}
~~~

If consecutive orbit points at $i,i+1$ are both in $I$, their representatives
relative to $a$ differ in absolute value by less than $w$, so $y_i<w$.
Here $\{b^{i+1}x\}-\{b^ix\}\equiv (b-1)b^ix\pmod1$. For $n\ge i$ we have
$y_n\le b^{n-i}y_i$ by multiplying a nearest integer. These observations
hold across the cut at zero.

**Predecessor windows.** Take integer $K\ge2$ and use the disjoint $K$-index
windows $[n-K,n)$ preceding the selections from §1. Each is in $[0,N)$.
Let $\eta=c_b/(2b^K)$. For a short arc, $w\le\eta$, a pair contained in
one of those windows would give $y_n<b^K\eta=c_b/2$, contradicting the
hit. Hence in each window at most $\lceil K/2\rceil$ indices lie in $I$,
by pairing adjacent positions, with one unpaired position if $K$ is odd.
Each short arc therefore pays $M\lfloor K/2\rfloor$ outside. Each long
arc pays at least $N\eta$ in length. Equation (4) gives the finite bound

~~~math
 N(1-D_N(x;b))\ge\min\{M\lfloor K/2\rfloor,Nc_b/(2b^K)\}. \tag{5}
~~~

For the binary fixed threshold one may take $\eta=1/(4\cdot2^K)$ since
$2^K\eta=1/4<106/257$. With $K=\lfloor(\log_2 N)/2\rfloor$ the second term
is at least $\sqrt N/4$, and the first term is $\gg_s L F(N)$. In particular
one outside point per window would only give $F(N)$ via this argument.

**Fixed partition instead of greedy.** For $K\ge3$, set
$k=\lfloor(K+1)/2\rfloor$. Partition from $P$ into full cells of $k$ indices,
discarding the final remainder of fewer than $k$ indices for this selection
step. The truncated endpoint $N'$ satisfies $N-k<N'\le N$. Delete all cells
with a hit. If $H$ cells are occupied, apply (2) to this deletion with
length $k$ and endpoint $N'$ to get $H\gg d L$ under (3) and $k\ll P/d$.
For each occupied cell use the immediately preceding $k$ indices, including
$[P-k,P)$ for the first cell. These blocks are distinct and disjoint.
If one contains more than $\lceil k/2\rceil$ visits to a short arc, it
contains a consecutive pair. If the preceding block starts at $a-k$ and
the latest hit of the current cell is $a+k-1$, propagation from the pair
costs at most $2k-1\le K$ shifts. This contradicts that hit. Thus short
arcs pay $H\lfloor k/2\rfloor$ outside. Long arcs pay the same length
cost as before, counted at $N$. This proves the same order when $K$ grows,
with no inference that the occupied cell sits within a quiet interval.

**General rate.** With $P=\lceil\sqrt N\rceil$, $K\ge2$, $dK/P=O(C)$,
$C/d\le T/4$ and $E(d)\le T/2$, (5) gives order $K d L/C$ whenever
$Nc_b/b^K\gg KdL/C$,
with the constant interpreted uniformly over the range under study.
At fixed $b,c_b,C$ and $K=\lfloor L/(2\log b)\rfloor$, (3) meets these
conditions, since $K d L$ is polylogarithmic and $N/b^K\ge\sqrt N$.
The discrepancy exponent is $2+1/a$ with denominator $l^{\gamma/a}$.
For growing radix the same $K$ requires $b\le N^{1/4}$ to ensure $K\ge2$.
In that range $K\asymp L/\log b$. A sufficient uniform length condition is
$c_b\sqrt N\gg dL^2/(C\log b)$. One may instead check the exact length term
in (5). If $K$ is too small for predecessors, use spacing two on
$[P,N-1)$ and the disjoint pairs $[n,n+2)$ starting at the selected hits.
A short arc of length $c_b/2$ cannot contain both points of such a pair.
The analogue of (5) is $\min\{M,Nc_b/2\}$, with $M$ from (2) at $N-1$.
This option only needs the budget and $Nc_b\gg dL/C$ to retain order $dL/C$.

These are finite inequalities when their inputs are given. Asymptotic
constants need the bound on $E$, a threshold for its admissible $d$, and
the spacing and length comparisons. A computable numerical onset would
require supplying numerical bounds for all of these and, for the global
version, an upper bound on $n_1$. No numerical onset is certified here.

## 3. Separate extraction using only a relative-gap tail bound

The CC-79 tail bound is $\#\{j\le J:g_j>e n_j\}\ll_s e^{-5}\log^3(2/e)$, uniformly in $J$ and
$0<e\le1$. For CC-80 it follows by the same conversion from (1), taking
$17/d\le\log(1+e)/2$ and charging each such gap at least half
$\log(1+e)$. Consider this tail bound and a uniform bound $\ell_j\le L_0$
as the inputs to a separate selection proof. Both hold at the pin. A tail
bound only for $e\le1$ without any maximal-length control would permit an
arbitrarily large individual logarithmic gap.
[CC-79, §5](../../phase87/Visits/Frequency.md#5-packing-disjoint-waits-and-deriving-1)

For $0<t\le1/2$, the count of $\ell_j>t$ satisfies the same upper bound
with $t$ in place of $e$, since $e=e^t-1\ge t$. For $t>1/2$ it is
bounded until it vanishes at $L_0$. In decreasing order, the $r$-th length
in any finite prefix is therefore at most
$A r^{-1/5}\log^{3/5}(2r)$. Indeed substitute this candidate into the tail
bound, choose $A$ large, and enlarge $A$ for the bounded ranks. If the
candidate is at most $1/2$, then $\log(2/t)\ll\log(2r)$ and the count is
less than $r$. Summing the largest $R$ lengths costs at most
$O_s(R^{4/5}\log^{3/5}(2R))$ by the sum of $r^{-1/5}$. Thus the greedy
partition gives, with $R=M+1$,

~~~math
 T\le MK/P+O_s(R^{4/5}\log^{3/5}(2R)). \tag{6}
~~~

For $P=\lceil\sqrt N\rceil$, $K=O(P L/F(N))$, an assumption
$R\le\epsilon F(N)$ makes the first term $O(\epsilon L)$ and the second
$O_s(\epsilon^{4/5}L)$, using $F(N)^{4/5}l^{3/5}=L$. Small enough
$\epsilon>0$ contradicts $T\sim L/2$. This yields the same $F(N)$ and
spacing order as (2), with no power or logarithmic loss. Equivalently,
integrating the tail from $t$ to $L_0$ recovers an excess cost
$O_s(t^{-4}\log^3(2/t))$. Charging each long gap the constant $L_0$ would
instead pay order $t^{-5}\log^3(2/t)$ and give only
$L^{6/5}/l^{3/5}$ for the visits. Neither derivation locates the last
exceptional gap.

## 4. Uniform arithmetic input for rational logarithms

The following specialization reuses CC-79 §§3–4 and CC-80's rational
centers. For $\xi=\log s$, $s>0$ rational and $s\ne1$, put

~~~math
 \mathcal E_{d,b}(D)=\{j\ge1:\|D b^j\xi\|\le b^{-j/d}\}.
~~~

For every sufficiently large $d$ depending on $s$, the same $m,R_d,U_d$
as in CC-79 §4 cover these exceptions above $U_d(1+\log D)$ by fewer than
$m$ intervals $[u,R_du)$, uniformly in **every** integer $b\ge2$ and
$D\ge1$. Here $m=O(d^2\log d)$ and $\log R_d,\log U_d=O(d^2\log^2 d)$.
The logarithmic centers remain $s^j$, where this center index is the row
index of the interpolation problem. They are unrelated to the observation
radix $b$. The following changes justify that uniformity.

- In the excluded tuple use $q_i=D b^{v_i}$, $w_i=\lceil v_i\log b\rceil$
  and $\nu=1+1/d$. Then $|\xi-p_i/q_i|\le e^{-\nu v_i\log b}/D$.
  The comparisons $v_i\log b\le w_i\le v_i\log b+1$ imply
  $w_{i+1}/w_i\ge(v_{i+1}/v_i)/(1+1/\log2)$, so the ratio $R_d=10L_*$
  still supplies (3) of CC-79. Also $w_*\ge v_1\log2$, so the same $U_d$
  supplies its first weight bound and the estimate
  $(1+\log D+\log K_0)/w_*=O(t_0^{10})$, with $K_0$ the number of centers.
  The rank and simplex counts use those weights after the tuple is fixed.
- In the integer determinant of CC-79 §4, keep the row scaling of CC-80
  for $s=a_s/b_s$, namely the factors $b_s^{j h_*}$ with
  $h_*=\lfloor H/w_0\rfloor$. Then $a_s^{jh}b_s^{j(h_*-h)}$ is integral.
  Every nonzero multilinear term has distinct labels, and at least
  $(1-\eta)M_0$ of them have $w\cdot a>AH$ in the notation of CC-79.
  Each such label has
  $e(a)\log b=\sum_i v_i a_i\log b>AH-H/w_*$.
  The integer scalar of each row is divisible by $b^{e(a)-e(\beta)}$.
  Thus the same integer power of $b$, with exponent at least
  $\max(0,\lceil(1-\eta)M_0(AH-H/w_*)/\log b-\sum e(\beta)\rceil)$,
  divides every term and their sum. This works for composite $b$ and for
  factors of $b$ shared with $D$ or $a_s b_s$. No cancellation or coprimality is
  needed. Undoing the scaling cancels the row exponents and incurs the
  same column loss $H(1+\log D/w_*)$ per column. The extra rational-center
  cost in (11) is at most $K_0\log b_s/w_0$ as in CC-80.
- In CC-79's analytic upper bound the signed errors obey
  $|j(p_i/q_i-\xi)|\le K_0 e^{\nu-\nu w_i}$, by the rounding estimate.
  The exact identity is $e^{j\xi+\log(1+t)}=s^j(1+t)$. With radius
  $4(1+|\xi|)K_0$ the geometric decay of the coefficient expansion and
  both collision counts hold with the bounds of CC-80. The center costs
  are $o(t_0^2)$ for fixed $s$, uniformly in $D,b$ by the previous weight
  bounds. For any particular tuple the degree limit is taken with all
  weights and centers fixed. This limit needs no estimate uniform in the
  degree over tuples. The uniform outer bounds are exactly what compares
  (11) and (12) with the positive margin in (8).

Thus CC-79's contradiction excludes the tuple at the same cutoffs. Greedy
selection of the least exceptional integer above the cutoff, then the least
one at least $R_d$ times as large, gives the cover. This argument uses the
paper's interpolation theorem, including its classical algebraic geometry
and analytic inputs. The underlying preprint methods are credited in CC-79
and in §7 below. No theorem about $\pi$ or a smooth-denominator bound for
logarithms is used in this arithmetic input.

## 5. Quiet runs, fixed and growing radices

Let $x=u\xi+v$, with $u,v$ rational and $u\ne0$. Fix a positive integer
$Q$ such that $Qu,Qv$ are integers. Put $c_b=1/(b+1)$ and
$D=|Qu|(b-1)$. For every integer $z\ge1$,

~~~math
 \|D b^z\xi\|=\|Q(b-1)b^z x\|\le Q\|(b-1)b^z x\|. \tag{7}
~~~

Equality on the left uses integral translation and sign invariance.
Suppose all indices from $p$ through $t$ are quiet, strictly below $c_b$.
The signed nearest-integer errors $e_z$ for $(b-1)b^z x$ satisfy
$e_{z+1}=b e_z$: their difference is an integer of absolute value less
than $(b+1)c_b=1$. Equality at $c_b$ is a hit. In particular (7) is less
than $Q c_b b^{z-t}$ on that run. Choose a nonnegative integer $A_0$ with
$b^{A_0}\ge Q c_b$, which can be done boundedly in terms of $Q$ alone.
Write $h=\lfloor(t-A_0)/(1+1/d)\rfloor$. If $h<p$, the log length
$\log((t+1)/p)$ is at most $2/d$ for $p\ge d(A_0+1)$. Otherwise every
integer from $p$ to $h$ is in $\mathcal E_{d,b}(D)$. For $d\ge2$ and
$p\ge\max(2,d(A_0+1))$, we have
$t+1<(1+1/d)(h+1)+A_0+1\le 2h+5/2\le4h$.
The large run $[p,t+1)$ is consequently covered by dilating the upper
endpoint of each arithmetic covering interval by four. The integer segments
$[z,z+1)$ and the final segment $[h,4h)$ fit in the corresponding dilated
intervals. Distinct quiet runs may use the very same exceptional intervals.
If the runs themselves are disjoint, their **total** large-run log length
is at most $m\log(4R_d)=O_s(d^4(\log d)^3)$.

For any fixed $b$ this also supplies (1) with $C=3$ by charging initial
time below the cutoff to its log length and adding at most $1/d$ for a
hit unit per gap. Infinitely many positive hits follow as in §1. The local
version uses $C=2$ without any cutoff-crossing cost, provided $P$ is at least

~~~math
 \max\{U_d(1+\log D),\ d(A_0+1),\ 2\}. \tag{8}
~~~

This includes every fixed radix $2,3,10$, any power or composite radix, and
all the affine logs above. More precisely, for each fixed $x$ of this form
there are positive constants $A_x,N_x$ such that for all integers
$N\ge N_x$ and $2\le b\le N/F(N)$,

~~~math
 N(1-D_N(x;b))\ge A_x\,\frac{L}{\log b}\,F(N). \tag{9}
~~~

Indeed use (3) at $(4,3)$ and $P=\lceil\sqrt N\rceil$. For $b\le N$,
$\log D=O_x(1+L)$ and $\log U_d=O(\sqrt{Ll})$, so (8) holds uniformly.
The local budget fits $T/2$ with a single choice of $\lambda$ and onset,
also with $N-1$ in place of $N$. If $b\le N^{1/4}$, use (5). Here
$N c_b/(2b^K)\ge\sqrt N/(2(b+1))\gg N^{1/4}$, so the length term dominates
the target uniformly. For $N^{1/4}< b\le N/F(N)$, use the forward pairs
of §2. There are $\gg_x F(N)$ such pairs, $N c_b/2\ge F(N)/4$, and
$1\le L/\log b<4$. All these counts concern each radix separately.
For any fixed $\kappa>0$ the same proof permits $b\le\kappa N/F(N)$
with a constant depending on $\kappa$. The exact dependence on $b$ in
the length cost is essential. Uniform hit budgets for larger radices
alone give only the minimum with that cost.

At the threshold used here a hit also implies that the next two digits
differ. In fact if they are both $a$, the phase lies in
$[a(b+1)/b^2,(a(b+1)+1)/b^2)$, and its displacement after multiplication
by $b-1$ from the integer $a$ is at most $(b-1)/b^2<1/(b+1)$.
The converse can fail. These change counts cannot prescribe a nonbinary
digit or generally a directed transition. At the binary threshold of §1,
each hit is a change since the phase lies strictly between $1/4$ and $3/4$.
The two directions alternate among all changes, so each occurs at least of
order $F(N)$ in the binary prefix, allowing loss of one at the right end.

## 6. Conditional transfer to π

**Conditional.** Use Darling's Theorem C as stated for written pairs and
a fixed common radix. It excludes $m$ pairs
with $q=Db^z$, $D\le q^\delta$, error at most $q^{-(1+\delta+1/h)}$,
first rounded weight $w=\lceil\log q\rceil>T_D$, and successive weights
strictly increasing by factors greater than $T_D$. Its $h$ is a power of
two, $m=O(h^2\log h)$ and $\log T_D=O(h^2\log^2 h)$ by its (3). No reduced
fraction or distinct rational-value condition is imposed in Theorem C.
[Darling, Theorem C, §2](https://hexagonmath.org/pdf/2612.03143v1#page=2)

For $x=\pi$, use $D=b-1$, $c_b=1/(b+1)$. For each $d\ge2$ choose the
least dyadic $h\ge8d$, so $8d\le h<16d$, and set $\delta=1/h$.
For $z\ge h$, $D\le b\le q^\delta$. If
$\|D b^z\pi\|\le b^{-z/d}$, the written pair with a nearest numerator has

~~~math
 |\pi-p/q|\le b^{-z/d}/q\le q^{-1-2/h},
~~~

because $q\le b^{z+1}$ and $2(z+1)/h\le z/d$. Also
$z\log b\le w\le(z+1)\log b+1\le4z\log b$ for $z\ge1$.
Thus $z_1\ge\max(h,4T_D)$ ensures $w_1>T_D$ and ratios of indices at
least $8T_D$ ensure strictly greater weight ratios than $T_D$. The same
greedy exclusion gives a cover by fewer than $m$ intervals of ratio
$8T_D$. The proof of §5 with $Q=1$, $A_0=0$ then gives the quiet-run
budget with the same exponent and uniform cutoffs. It proves (9) for
$\pi$ conditional on Theorem C, in particular the fixed-base discrepancy
bound with exponent $9/4$. This argument depends on the tuple exclusion,
independently of the digit-change conclusion in Darling's Theorem D.

## 7. Comparisons, failure controls and scope

- **Previous binary and all-radix bounds.** CC-19 already gives the
  unconditional, kernel-verified $\gg (\log N)^2$ binary gap mass for
  $\log 2$, using its ordinary approximation bound. The Phase 56 theorem
  `radix_gap_mass_of_wait` proves a finite packing consequence of a supplied
  every-start linear wait. The earlier manuscript already proves (4), the
  adjacent-pair argument and even exclusion of whole hit blocks if the arc
  contains any consecutive pair in the prefix. The geometry here is a local
  version of that argument. The new quantitative input is the extraction
  using a summed excess budget, which allows long individual waits. The
  ordinary finite-measure coefficient in the manuscript is unconditional
  when its finite exponent is established. Its algebraic application uses
  the published Ridout theorem. [CC-19](../../../docs/registry/CC.toml#L579) ·
  [Phase 56 geometry and packing](../../../NormalityChecker/Phase56ClassicalRecurrence.lean#L880) ·
  [Earlier manuscript, §§3–4](../../../papers/candidate-s-radix-discrepancy-gap-v1/paper.tex#L137)
- **Provisional leaves of GF-524.** The all-radix implication from
  `RadixApprox`, `SmoothBound` or `LogSmoothBound` is kernel-verified in
  the repository. Its divergence for $\log 2$ and $\pi$ after division by
  $L^2$ invokes Krisman and Yu respectively, and the stated result for affine
  $\pi$ uses Yu's input with rational clearing. Those eventual lower bounds
  permit choosing each fixed waiting slope before taking the limit. They
  supply no quantitative rate in $N$ by that argument. The logarithmic
  family here gets the positive-part budget directly. The conditional
  $\pi$ application makes a different and more quantitative assumption.
  [GF-524](../../phase60/w1-a-allradix-logpi-sol.md) ·
  [Phase 60 bridge](../../../NormalityChecker/Phase60AllRadixDiscrepancy.lean#L672)
- **Darling and CC-79.** Darling's preprint predates the Phase 87 Visits
  notes. Lemma 2 and §§3–4 already use a one-member exchange to replace
  product separation by successive ratios in the interpolation proof.
  Theorem C and §5 turn a finite tuple exclusion with this separation into
  control of exceptional scales. Theorem D balances the corresponding
  order $h^4\log^3 h$ cost to obtain the same $5/4,3/4$ powers for a
  different observable, digit changes of $\pi$. Corollary 7 treats a fixed
  Fourier frequency and §9.1 explicitly distinguishes the older variable
  interval discrepancy theorem. Credit the ratio and cost precedents here
  and in comparisons of CC-79. Section 6 uses Theorem C as a premise.
  The increment proved in this note is from an arithmetic cost to
  a uniform bound over the varying intervals in (4). Global priority for
  that quantitative discrepancy conclusion remains open.
  [Darling, Theorems C–D, Lemma 2, Corollary 7 and §9.1](https://hexagonmath.org/pdf/2612.03143v1)

**Clustered hits.** On an artificial clock let $B_j=2^{2^j}$ for $j\ge3$
and declare the indices in $[B_j,B_j+4^j)$ hits. For $B_j\le N<B_{j+1}$
the preceding completed cluster already gives at least $4^{j-1}\gg L^2$
hits. At $N=B_{j+1}$ one has $P=B_j$, $K=2^j$. The entire eligible set
is one cluster of length $K^2$, and the greedy and maximum $K$-spaced
counts both equal $K$, of order $L$. Hence even a prefix count of order
$L^2$ cannot replace the excess budget in the desired inference. This
control concerns which deductions follow from counts of marked indices.

**Wrong arc.** In base two the period of $1/3$ has half its points in
$[1/3,1/3+1/64)$ over every even prefix, giving a positive excess close to
$1/2$ away from zero. In base three the orbit of $1/2$ is fixed there and
has excess $1-1/64$ on $[1/2,1/2+1/64)$. Thus one cannot assume the short
arc being tested is near zero. In base two a sufficiently short arc with
more than $\lceil N/2\rceil$ visits does contain a consecutive pair, and
that pair forces a point of the arc close to zero. Equations (4)–(5)
require no presupposition about the position of the arc or the sign of
its excess.

**A budget can coexist with maximal limiting discrepancy.** For large
integer $j$ let $a_j=\lfloor\exp(j^{4/5})\rfloor$ and place binary ones
exactly at the positions $a_j$. The gaps between those positions tend to
infinity, and at any sufficiently late shift the tail after the next one
is uniformly $o(1)$. The shifts $a_j-1$ have distance $1/2-o(1)$ from the
nearest integer, while at other late shifts the first possible one has
weight at most $1/4$, so the distance is at most $1/4+o(1)$. Thus the
late hits at $106/257$ are exactly $a_j-1$. Their log gaps are
$O(j^{-1/5})$ by the mean-value theorem and exponentially small rounding
errors. Only $O(d^5)$ such gaps can exceed $17/d$, and their total length
is $O(d^4)$, establishing (1) after absorbing the finite initial cost.
For each fixed positive integer $r$, all but at most
$r\#\{j:a_j\le N+r\}=o(N)$ of the first $N$ shifts start with $r$ zeros.
They are in $[0,2^{-r})$. Hence $\liminf D_N\ge1-2^{-r}$ for every $r$,
so $D_N\to1$ for this constructed orbit. This control establishes a scope
limit on the budget hypothesis. It does not establish any sharpness for
the rational logarithms or $\pi$.

The discrepancy bounds say how far the maximum possible discrepancy is
from the observed discrepancy at each large prefix. They give neither
$D_N\to0$ nor $\limsup D_N<1$ for the named constants. They establish no
digit frequencies, positive density of visits, power of $N$ in the visit
count, disjunctivity, simple normality, normality or nonnormality of those
constants. They imply no simultaneous hitting time for distinct radices.
The paper proof and finite certificate here add no Lean declarations.
Cross-model review is not independent human peer review. A focused next
mathematical test is to bound the summed quiet-run excess with a smaller
power of $d$ than four, or to remove part of its logarithmic cost, with
uniformity in the number of charged gaps. Formula (3) specifies the
discrepancy payoff of either improvement.

## 8. Finite certificate and replay

[Checker](checker.py) · [Exact expected transcript](expected.txt).
The checker uses integers and rational numbers throughout. It exhausts
hit subsets of indices 2 through 7, with bracketing hits at 1 and 9,
for the specified small endpoint and window choices. In place of floating
point logs it checks an exact multiplicative partition with three rational
ratio allowances. For the orbit tests it uses $b=2,3,4,5$ and starts
$p/q$ for $0\le p<q$, $2\le q\le15$, taking 13 phases. The supremum from
the one-sided linear cumulative counts agrees with the infimum of all
limiting arcs with occupied endpoints. Critical starts and intervening
midpoints check the short-arc predicates at fixed width, including exact
half-open boundaries. The tests cover the greedy, partition and forward
pair bounds, both signs, a single dyadic spike, both parities, a wrapped
dyadic interval, equality in the quiet threshold, the clustered clock
and the wrong-arc controls. They do not evaluate any asymptotic arithmetic
input or certify a digit law for a named constant.

Run in a fresh scratch directory with the two certificate files.

~~~sh
python3 -I -B checker.py > ordinary
python3 -I -B -O checker.py > optimized
cmp ordinary expected.txt
cmp optimized expected.txt
sha256sum checker.py expected.txt ordinary optimized
~~~

On Hail, Python 3.14.4, both invocations exited zero and both `cmp` calls
succeeded. SHA-256 of the checker was
`ab4d2c2238d4f4df4ebea649612e05ad644518a02584cfd9ac01affefd920d3d`.
The transcript and both replay outputs were
`f8e1fc11d83d4932f3a2a05adcdf42812279ba75d9e6054bdb11857fbb442d2a`.
