# Continuing primes at the zero offset

**G2 · Paper proof.** A short-window inequality reduces the genuine
bad-slot problem to signed sums over primes at fixed internal precision.
There is a limitation even on the **actual run**. To approximate the
complete sequences of slope-labelled carry phases in mean absolute
error tending to zero requires at least $2^{k-o(k)}$ candidate sequences
at width $k$. Already at precision two, every subexponential list has
limiting lower error at least $\sqrt2-1$ in the norm below. Two successive
phase labels reveal one printed input bit.

**Open.** Cancellation of the mixed sums for the zero start, hence the
proposed proof of negligible bad fraction, is unresolved. The list
bound concerns absolute approximation of the weights. It permits
cancellation in a signed sum. The growing-lag equivalence is implicit in
[GF-672](../../phase93/Primes/README.md). A separate **finite certificate**
and the longer measurements below cover only the indicated widths.

Package base `08b0ee98d904eb35add3838b6618a78c3519f707`,
tree `c1a9df61a77a84996270759b5d0000759b7eb261`.

## 1. Slots, lags and diagonal cost

In increasing order from 2, print each prime high bit first, beginning
`10 11 101 111 1011`. These bits $b_t$ in chronological order are the
successive **low** bits of the auxiliary 2-adic input. Thus 11 contributes
$1+4+8=13$ in its own places. Write $P_k$ for the primes in
$[2^{k-1},2^k)$, $n=|P_k|$. For $k\ge3$ this is
$\pi(2^k)-\pi(2^{k-1})$ with the usual inclusive $\pi$. At width two
include **both** 2 and 3. Equivalently use strict prime counts at both
endpoints throughout. With $X=2^k$ the prime number theorem gives
$n\sim X/(2\log X)$.

At every bit, starting **once** at $(C_0,M_0)=(0,1)$, emit $e_t$ before
updating. Keep the full state across both primes and widths.

~~~math
e_t=(C_t+M_t b_t)\bmod 2,\qquad
C_{t+1}=\frac{3^{e_t}(C_t+M_t b_t)+e_t}{2},
\qquad M_{t+1}=3^{e_t}M_t .
~~~

For a fixed word of length $\ell\ge1$ in the input, output or aligned
pair alphabet ($q=2,2,4$ respectively), let $f_i$ be its frequency
over the $h=k-\ell+1$ overlapping **internal** starts of prime $i$ in
this width. For fixed rational $\varepsilon>0$ put
$a_i={\bf1}_{|f_i-q^{-\ell}|>\varepsilon}$, $B=\sum_i a_i$ and

~~~math
P(d)=\sum_{i=1}^{n-d}a_i a_{i+d},\qquad R_H=\sum_{d=1}^H P(d).
~~~

Empty sums vanish. There is no wrapping and no inter-width lag.
These are raw positive pair counts. The GF-672 covariance is a
different statistic, $B/n$ minus the fraction failing under independent
sampling of an entrance and a word. Its subtracted term is
$O(k e^{-ck})$ by the uniform fixed-state count of
[GF-662 F1–F2](../../phase92/Continuing/README.md) and the prime
number theorem. Thus it tends to zero exactly when $B/n$ does.

**Equivalence.** For any binary rows and integer $1\le H<n$ tending
to infinity, $R_H=o(nH)$ if and only if $B/n\to0$. Split the row
into $g=\lceil n/(H+1)\rceil$ successive groups of size $H+1$ except
possibly the last. Let $b_r^*$ count positives in group $r$ and $E$
count eligible pairs across groups. Every within-group pair qualifies.
The squares count each such pair twice and every positive once, giving

~~~math
B+2R_H=\sum_r (b_r^*)^2+2E,\qquad
B^2\le g(B+2R_H),\qquad R_H\le HB.
~~~

The middle inequality follows by Cauchy. The last charges at most
$H$ followers per positive. Since $g\le2n/(H+1)$,

~~~math
\left(\frac Bn\right)^2
\le \frac{2}{H+1}\frac Bn+\frac{4H}{H+1}\frac{R_H}{nH},
\qquad \frac{R_H}{nH}\le \frac Bn .
~~~

This pays the diagonal even when $H$ grows nearly as fast as $n$.
Both $H=\lfloor\log_2 k\rfloor$ and $S=\lfloor\sqrt n\rfloor$ qualify
eventually. For fixed $H$, positives spaced $H+1$ apart give $R_H=0$
at limiting density $1/(H+1)$. In the tables the literal $H=2=n$ at
$k=4$ just adds one empty lag.

## 2. The signed input from the whole prefix

For $p\in P_k$ and internal position $0\le j<k$, the absolute time is
$t=t(p,j)=\sum_{p'<p}(1+\lfloor\log_2 p'\rfloor)+j$ over primes $p'$.
Set $D_t=\sum_{v<t}2^v b_v$, $J_t=\sum_{v<t}e_v$. With the stated
initial condition, induction gives

~~~math
M_t=3^{J_t},\qquad 2^t C_t=3^{J_t}D_t+A_t,\qquad
A_t=\sum_{v<t}2^v e_v\,3^{J_t-J_{v+1}} .
~~~

Indeed $A_0=0$ and $A_{t+1}=3^{e_t}A_t+2^t e_t$.
An offset $z$ would replace $D_t$ by $D_t+z$. No such term is
present in the genuine sums. In particular a small modulus on the
carry still uses the origin.

Fix $m\ge\ell$ **before** taking $k\to\infty$. Put $Q=2^m$,
$L=k-m+1$, and let $d_m$ be the multiplicative order of 3 modulo
$Q$. For $0\le j<L$ write

~~~math
x_{p,j}=\sum_{r<m}2^r b_{t+r},\qquad
c=C_t\bmod Q,\qquad s=J_t\bmod d_m .
~~~

The $m$ output bits are the first $m$ parities of $c+3^s x_{p,j}$
under $T(y)=(3^{y\bmod2}y+(y\bmod2))/2$. Substitution of $b_t+2z$
for the unused suffix at each step proves $T^t(D_t+2^t z)=C_t+M_t z$.
Each step loses just one bit of guaranteed precision. For fixed $s,x$
this parity record is bijective in $c\bmod Q$. A change by an odd
multiple of $2^r$ leaves the first $r$ parities unchanged and flips the next
since the accumulated multiplier is odd. The same holds in $x$ for
fixed $s,c$.

For the fixed test write $I_s(c,x)$ for its match indicator at the
first start of this window. With $m=\ell$ the exact signed sum driving
the slot at $p=p_i$ is

~~~math
h(f_i-q^{-\ell})=\sum_{j<h}
 \left(I_{J_t\bmod d_\ell}(C_t\bmod 2^\ell,x_{p,j})-q^{-\ell}\right).
~~~

Here $t=t(p,j)$ in each summand. The slot fails exactly when the
absolute value exceeds $h\varepsilon$. For general $m\ge\ell$, let
$F_s(c,x)$ be the **square** of the frequency error over $m-\ell+1$
starts in that window. At $m=k$ the test would simply compare
$F_s(c,x_{p,0})$ to $\varepsilon^2$. The reduction below instead keeps
the window fixed while the prime width grows.

Denote the standard character by $\mathrm e_a(y)=\exp(2\pi\mathrm i y/a)$.
For a mask $u\subseteq\{0,\ldots,m-1\}$ let
$\chi_u(x)=(-1)^{\sum_{r\in u}x_r}$, with low bits $x_r$. Use the
finite coefficients

~~~math
\widehat F_s(v,u)=Q^{-2}\sum_{c,x=0}^{Q-1}
 F_s(c,x)\,\mathrm e_Q(-vc)\chi_u(x).
~~~

The genuinely mixed sums have $1\le v<Q$, $u\ne\varnothing$ and
$0\le s<d_m$. Their prime weights are

~~~math
w_{p,j,s,v}={\bf1}_{J_t\equiv s\bmod d_m}
 \mathrm e_{2^{t+m}}\!\left(v(3^{J_t}D_t+A_t)\right),
\qquad t=t(p,j).
~~~

Thus the phase is exactly $\mathrm e_Q(vC_t)$ on that class.
In particular the denominator in the expanded phase changes with the
total number of printed bits, and the powers of 3 count **output** ones.

~~~math
Z_{s,v,u}=\frac1{nL}\sum_{j<L}\sum_{p\in P_k}
 w_{p,j,s,v}\chi_u(x_{p,j}).
~~~

~~~math
W_{s,v,u}=\frac1{nL}\sum_{j<L}\left|\sum_{p\in P_k}
 w_{p,j,s,v}\chi_u(x_{p,j})\right|.
~~~

Here and below $j$ starts at zero. The first sum permits cancellation
between internal positions. The second demands a saving on average
over positions even after separate absolute values. No estimate for
an arbitrary slope or arbitrary initial lift is needed.

### A finite inequality and its exact quantifiers

Write $U_s(c)=Q^{-1}\sum_x F_s(c,x)$,
$V(x)=Q^{-1}\sum_c F_s(c,x)$, $\mu=Q^{-1}\sum_x V(x)$ and
$\delta_m=\max_{s,c} U_s(c)$. By the bijection in $c$, averaging
over $c$ gives a uniform output word at every input, independently of
$s$. This explains the missing subscript on $V,\mu$. Put
$\widehat V(u)=Q^{-1}\sum_x V(x)\chi_u(x)$ and define

~~~math
\mathcal M_{k,m}=\Re\sum_{s=0}^{d_m-1}\sum_{v=1}^{Q-1}\sum_{u\ne\varnothing}
 \widehat F_s(v,u) Z_{s,v,u}.
~~~

In this sum **all** slope labels $s$ occur, including zero. Then

~~~math
\varepsilon^2\frac{R_H}{nH}
\le \varepsilon^2\frac Bn
\le \frac{2(m-\ell)}{h}+\delta_m+
 \sqrt{\frac{2\log(X/n)}{L}}\sum_{u\ne\varnothing}|\widehat V(u)|
 +\mathcal M_{k,m}. \tag{1}
~~~

**Proof.** Average the short frequencies over $j$. For each relative
start $0\le r\le m-\ell$, the full list of $h$ match indicators has
been restricted to the $L$ entries starting at $r$. Their mean differs
from the full mean by at most $(h-L)/h$. Averaging over $r$ keeps
that bound. Squaring a centered error costs at most twice the change,
and the square of the average is at most the average square. Thus the
only term beyond $2(m-\ell)/h$ needed to dominate $\varepsilon^2 B/n$
is the empirical mean of $F_s(c,x_{p,j})$ over the actual cuts.

Orthogonality on the two finite groups splits $F_s$ exactly into
$U_s(c)+V(x)-\mu$ and the mixed Fourier terms. Indeed the constant
was included twice, and the remaining terms have both frequencies
nontrivial. Averaging the mixed terms gives $\mathcal M_{k,m}$.
The first projection costs at most $\delta_m$. To bound the second,
for any nonempty $u$ one has

~~~math
\frac{1}{nL}\sum_{j<L}\left|\sum_{p\in P_k}\chi_u(x_{p,j})\right|
\le\sqrt{\frac{2\log(X/n)}{L}} . \tag{2}
~~~

To see this, first take a uniform $k$-bit string including leading
zeros. Its $L$ translated signs are independent fair signs. Their
binary linear forms have distinct last nonzero positions, so any
nonempty sum has a last nonzero position. Choose a sign per column
to realize the absolute values in (2). For the resulting signed sum
$Y$ over columns, Jensen and inclusion of the prime words among the
$X$ strings give, for $\lambda>0$,

~~~math
\exp(\lambda\,\mathbb E_{P_k}Y)
\le (X/n)(\cosh\lambda)^L
\le (X/n)\exp(L\lambda^2/2).
~~~

Optimize in $\lambda$. Expanding $V-\mu$ now proves (1).
For an output test $V$ is constant, so the entire term from (2)
vanishes. For an input test the mixed term vanishes.

For output alone, $\delta_m\le(2\ell-1)/(m-\ell+1)$ by the
bijection in $x$ and independence of disjoint windows of a uniform
binary word. The same bound holds for input alone. For aligned pairs,
[GF-651, Theorem 2.2](../../phase91/Collatz/Core/README.md) at fair
input, as used in GF-662 F2, bounds the probability of error greater
than any fixed $\eta>0$ by $O_\eta(e^{-c_\eta m})$ uniformly at a
fixed cut. Splitting the square at $\eta^2$ gives $\delta_m\to0$.
This use of a uniform word evaluates a finite Fourier projection. It
imposes no randomness on a prime selected by its history.

**Conditional deduction.** For each fixed test it suffices that

~~~math
\liminf_{m\to\infty}\limsup_{k\to\infty}\mathcal M_{k,m}\le0 . \tag{3}
~~~

Indeed take $k\to\infty$ first in (1) at each fixed $m$, using
$\log(X/n)=O(\log k)$, then take the indicated subsequence in $m$.
A more concrete, stronger target for every fixed $m\ge2$ and each
triple $s,v,u$ in the mixed range is

~~~math
\sum_{j<L}\left|\sum_{p\in P_k}
 w_{p,j,s,v}\chi_u(x_{p,j})\right|=o(nL). \tag{4}
~~~

There are finitely many terms at each $m$, and $|Z|\le W$.
No uniformity in growing $m$ or across different tests is assumed.
For output tests, $F_s(c,x)=G(c+3^s x)$ for a function $G$ modulo $Q$.
If $Q/\gcd(v,Q)=2^a$, the input factor of its coefficient is the
Walsh transform of $\mathrm e_Q(v3^s x)$. It ignores bits above $a-1$
and flips when bit $a-1$ flips. Consequently only $\max u=a-1$ can
contribute.

For clarity, (3) also gives an **exact family criterion**. Suppose
the lag bound holds for every word and every rational tolerance in
the chosen alphabet. Then for each fixed $m$, §1 implies convergence
of the average internal frequency of each $m$-word to $q^{-m}$.
Indeed the mean absolute error is at most any chosen tolerance plus
the corresponding bad fraction. Hence the empirical mean of $F_s$
tends to the mean squared error on an independent uniform alphabet
string of length $m$. This is at most $(2\ell-1)/(m-\ell+1)$ by
counting overlapping windows. The $U_s$ term is nonnegative and
the $V-\mu$ average vanishes by (2), proving (3) for every test.
There is no claimed necessity of (4), or converse at one tolerance.
With every test proved, GF-662's seam and partial-width argument
would also give the corresponding all-prefix law.

### What a list of replacement weights costs

Here is one genuine bound for the signed arithmetic input, and the
point where extending it by absolute error fails. Allow **any** list
of $N$ complex sequences $v_{r,j}$ of length $L$, with $|v_{r,j}|\le1$,
and any choice $r(p)$ of one per prime. The list and choices can be
made after seeing all data. For any fixed nonempty input mask,

~~~math
\frac1{nL}\sum_{j<L}\left|\sum_{p\in P_k}v_{r(p),j}\chi_u(x_{p,j})\right|
\le \sqrt{\frac{2\log(NX/n)}{L}}. \tag{5}
~~~

Choose rotations per column realizing the absolute values. For each
prime the rotated sum is bounded above in real part by the maximum
over the $N$ possible real projections. Each has real coefficients
of magnitude at most one. Its exponential moment over all $k$-bit
strings is at most $\exp(L\lambda^2/2)$ as in (2). Bounding the
exponential of the maximum by the sum and optimizing gives (5).
For the true $W$, the triangle inequality adds to (5) the mean
absolute error of replacing its weight by the chosen sequence.
In particular every weight of modulus at most one held fixed through
the prime, however complicated a function of its past, costs $o(1)$
in the normalized signed sum. Apply (5) to a finite mesh of constant
sequences in the unit disk and then send the mesh size to zero.

**Limitation on the actual run (Paper proof).** Fix $m\ge2$ and odd
$v$. Keep the vector $w_{p,j}=(w_{p,j,s,v})_{0\le s<d_m}$.
Let the list now consist of arbitrary complex **vector** sequences
$z_{r,j}$, and put

~~~math
D=\frac{1}{nL}\sum_{p,j}\|w_{p,j}-z_{r(p),j}\|_1,\qquad
K_m=\frac{1}{\sin(\pi/Q)} .
~~~

For $L\ge2$ and **every** $\lambda>0$,

~~~math
(1+K_m)D\ge\frac{L-1}{L}
\left(1-\frac{\log(NX/n)/(L-1)+\log\cosh\lambda}{\lambda}\right). \tag{6}
~~~

To prove it, $d_m$ is even by reduction modulo four. Each true vector
has a single nonzero entry at $s$, equal to $\mathrm e_Q(vc)$. Define
two real functions on this finite set of vectors by
$F(w)=(-1)^{s+c}$ and $G(w)=(-1)^s$. These are well-defined since
$v$ is odd. Different supports have distance 2, and distinct phases
on one support have distance at least $2\sin(\pi/Q)$. Hence $F,G$
are Lipschitz with constants $K_m,1$. Extend each to all vectors with
the same constant $K$ by taking the minimum, over true symbols $w$,
of its value at $w$ plus $K\|z-w\|_1$, clipped to $[-1,1]$.
The triangle inequality proves the Lipschitz bound and equality on
the symbols.

Since $J_{t+1}=J_t+e_t$ and $e_t\equiv C_t+b_t\bmod2$,

~~~math
F(w_{p,j})G(w_{p,j+1})=(-1)^{b_t},\qquad 0\le j<L-1 .
~~~

Predict this sign from $F(z_{r,j})G(z_{r,j+1})$. Summed over the
$L-1$ positions, the loss in correlation from the perfect score
$L-1$ is bounded by $(1+K_m)\sum_j\|w_{p,j}-z_{r,j}\|_1$ by the
product difference inequality. For each fixed predicted sequence,
the uniform-string exponential moment of its correlation with the
input signs is at most $(\cosh\lambda)^{L-1}$. Take the maximum over
the list exactly as in (5), this time retaining the cosh. Rearranging
gives (6).

If $\log N=o(k)$, first let $k\to\infty$ and then
$\lambda\downarrow0$. Thus $\liminf D\ge1/(1+K_m)$, giving
$\sqrt2-1$ at $m=2$. Conversely $D=o(1)$ forces
$\liminf k^{-1}\log N\ge\lambda-\log\cosh\lambda$ for every fixed
$\lambda$, hence at least $\log 2$ by taking $\lambda\to\infty$.
One sequence per prime attains the exponent. Even separate
subexponential lists for the different labels can be combined by a
Cartesian product since $m$ is fixed. This rules out transferring
(5) by vanishing mean absolute error across all those labels.
A signed residual, a different combination of the labels or extra
information at each position is outside this limitation.

### A low modulus already sees the lift

For $m=2$, let $y=c+3^s x\bmod4$, $s=J_t\bmod2$. Residues
$0,1,2,3$ emit respectively `00`, `10`, `01`, `11`. For the
output `01` test one has the exact formula

~~~math
16 F_s(c,x)=3+2(-1)^y-4\Re(\mathrm i^y).
~~~

Writing $x=b_t+2b_{t+1}$ gives

~~~math
2\mathrm i^y=\mathrm i^c(-1)^{b_{t+1}}
\left(1+\mathrm i^{3^s}+(1-\mathrm i^{3^s})(-1)^{b_t}\right).
~~~

Thus the labelled phases at $v=1$ in (6) actually occur.
For the [BA-362 sorted lift](../../phase93/Primes/README.md),
copying a prefix of length $o(k)$ and sorting each remaining tail
leaves only $o(k)$ adjacent changes per word, with exact boundary
slopes and primes unchanged. The mean of
$(-1)^{e_t+e_{t+1}}=\Re((1+\mathrm i)\mathrm i^y)$ over internal
starts tends to 1. The expansion expresses this mean as a real part
of four $Z$ terms with unit coefficients, one for each $s=0,1$ and
$u=\{1\},\{0,1\}$, evaluated on that lift. Consequently the maximum
of their $W$ values is at least $1/4-o(1)$. This rules out uniform
(4) over those lifts already at fixed precision. The weight of that
lift includes its own offset. This argument supplies no lower bound
for any genuine $W$.

## 3. Comparison with estimates for primes in progressions

For fixed $m$ and $u\ne\varnothing$ let $a=\min u$ and $b=\max u$.
As a function of the **ordinary integer** $p$, the printed sign at
$j$ is periodic modulo

~~~math
r_j=2^{k-j-a},\qquad \Delta_j=2^{k-1-j-b}.
~~~

Indeed $b_{t+c}$ reads bit $k-1-j-c$ of $p$. The sign is constant
on aligned intervals of length $\Delta_j$ and flips under translation
by $r_j/2$. Write its value on an ordinary residue as $\xi_j(A)$.
For $k\ge3$ the inner sum of (4) is exactly

~~~math
\sum_{A\bmod r_j,\ (A,r_j)=1}\xi_j(A)
\sum_{p\in P_k,\ p\equiv A\bmod r_j}w_{p,j,s,v}.
~~~

A progression in the width has $X/(2r_j)+O(1)$ integer candidates,
at most one when $r_j=X$. If $j$ ranges over all internal positions,
$r_j$ runs from $X/2^a$ down to $2^{m-a}$. At any fixed exponent
$0<\theta<1$, a fraction $1-\theta+o(1)$ of the positions have
$r_j>X^\theta$. The few very last columns can be discarded at
cost $o(1)$ in the normalized sum if their number is $o(k)$.
The denominator $2^{t+m}$ in the carry phase encodes the accumulated
divisions. The mask sets the progression modulus $r_j$, and the state
observable has fixed precision $m$. Even on a long progression the
weight uses every earlier
prime, the bit position and the entire ordered carry history.

For comparison put
$\psi(Y;r,A)=\sum_{l\le Y,\ l\equiv A\bmod r}\Lambda(l)$ for the
von Mangoldt function, and
$E(Y;r)=\max_{(A,r)=1}|\psi(Y;r,A)-Y/\varphi(r)|$.
The following are the familiar endpoint forms, with natural logarithms.
See [Kedlaya, §1, Theorem 1 and Conjecture 2](https://kskedlaya.org/18.785/bombieri.pdf#page=1)
and [Ernvall-Hytönen and Palojärvi, §1, (1)](https://arxiv.org/pdf/2003.01925#page=1).

| Input | Quantifiers on the unweighted progression problem | Difference from (4) |
| --- | --- | --- |
| Bombieri–Vinogradov, unconditional | For every $A_0>0$ there is $B_0$ with $\sum_{r\le Y^{1/2}/(\log Y)^{B_0}} E(Y;r)\ll_{A_0}Y/(\log Y)^{A_0}$. | A sum of worst-class errors over moduli. No relative error is promised for every selected dyadic modulus. About half the columns exceed this range. |
| Elliott–Halberstam, conjectural | For every fixed $0<\theta<1$ and $A_0>0$, the same total bound up to $Y^\theta$, with constants allowed to depend on both. | One could pay a small discarded fraction by taking $\theta$ close to 1 after choosing the error budget. The sum over residue classes and the history weights still have to be handled. |
| GRH for Dirichlet L-functions, conditional | For $r\le Y$, the classical individual bound is $E(Y;r)\ll\sqrt Y\log^2 Y$. In prime counts the corresponding error is $O(\sqrt Y\log Y)$. | Summing the individual bounds absolutely over $\varphi(r)$ classes in counts costs $O(\varphi(r)\sqrt X\log X)$ on the width. This gives $o(n)$ by itself only for $\varphi(r)=o(\sqrt X/\log^2 X)$. |

Subtracting endpoints at $X$ and $X/2$ gives a width estimate in a
common range. At the largest moduli one can use the trivial candidate
count instead. The Mangoldt forms also weight prime powers. Removing
higher powers costs $O(\sqrt X\log^2 X)$ before normalization even
by counting all bases through $\sqrt X$ and all exponents. On this
width replacing $\log p$ by $\log X$ in a bounded prime sum costs
$O(n)$ against the scale $n\log X$. Neither adjustment supplies the
phase. For example even with weights constant in each class, triangle
inequality against a worst-class error pays up to $\varphi(r)$ copies
of it, and the weighted main terms need cancellation as well. With
varying weights, summation by parts against partial count errors in
one class costs their supremum times the last weight magnitude plus
their supremum times the total variation of the weights there.
There is no such small variation estimate here. Splitting instead
into printed intervals can require $X/(2\Delta_j)$ separate pieces.

**First unsupported implication.** Neither the input bound (2) nor
these progression estimates give the needed signed saving with the
specific $w_{p,j,s,v}$ inserted by any argument above. Taking the
weight out, restarting at prime entrances or assuming entropy at the
truncated entrance discards the missing dependence. The list bound
and the lift example exclude precisely the stated methods. Whether
BV, EH or GRH can assist a different proof is left open.

## 4. Finite measurements only

The fixed test is the GF-672 output word `01`, $\ell=2$,
$\varepsilon=1/8$. With $u$ internal occurrences the strict failure
test is $2|4u-(k-1)|>k-1$. The computation includes **every** width
$2\le k\le24$, through all 1,077,871 primes and 24,678,267 printed
bits below $2^{24}$. No lag crosses a prime-width boundary.

* `zero` is the unreset run from $(0,1)$.
* `plus` uses $(1,1)$ once. It **coalesces** with `zero` at exactly
  $t=6186$, after 6,064 bits through width 12 and 122 more bits.
  Direct integer iteration on $D_t$ and $D_t+1$ gives equal final
  carries and 3,084 ones in each record. The parity at $t-1$ differs.
  This finite certificate implies equal slopes and hence identical
  future states by induction, and excludes an earlier full merger.
  The two records can still have different counts in width 13.
* `fifth` starts once at $(-1/5,1)$ in the 2-adics. For $T_0$ sites
  take the residue of $(2^{4\lceil T_0/4\rceil}-1)/5$ modulo $2^{T_0}$.
  Its product by 5 is $-1$ at this precision. In the expanded carry
  formula the denominator 5 cannot cancel since $5\nmid 3^{J_t}$.
  This avoids full coalescence with the integer run.
* `cut` predicts each word from the **genuine** entrance reduced to
  the least residues of both coordinates modulo four. The first two
  output bits determine $c+3^s x\bmod4$ by the four-entry table above.
  Subtract the input term using the actual slope modulo four from
  earlier output counts. Only this predicted word is scored. Its
  terminal state is discarded, so the genuine trajectory stays intact.

Here $H=\lfloor\log_2 k\rfloor$, $S=\lfloor\sqrt n\rfloor$.
The final column gives the numerator of $P(1)/n$. In the machine
rows every $P(d)$ for $1\le d\le8$ is reported, so a fixed cutoff
$D\le8$ gives $\sum_{d=1}^D P(d)/(nD)$ exactly by summation.

| Width | Run | Bad fraction | Logarithmic pair ratio | Square-root pair ratio | Lag 1 pairs |
| ---: | --- | ---: | ---: | ---: | ---: |
| 12 | zero | 19/255 | 2/765 | 18/3825 | 0 |
| 12 | plus | 22/255 | 4/765 | 25/3825 | 0 |
| 12 | fifth | 26/255 | 3/765 | 29/3825 | 2 |
| 12 | cut | 20/255 | 6/765 | 27/3825 | 3 |
| 21 | zero | 1976/73586 | 198/294344 | 14249/19941806 | 55 |
| 21 | fifth | 1929/73586 | 198/294344 | 13571/19941806 | 41 |
| 21 | cut | 1907/73586 | 643/294344 | 22595/19941806 | 184 |
| 24 | zero | 7599/513708 | 467/2054832 | 80135/367814928 | 114 |
| 24 | fifth | 7565/513708 | 488/2054832 | 79774/367814928 | 123 |
| 24 | cut | 7438/513708 | 2107/2054832 | 158388/367814928 | 615 |

At width 24 the cut predictor has fewer bad slots but more than four
times as many pairs through lag four. No trend or limit is inferred.

### Replay and checks

Use Python 3.10 or later in this directory. [verify.py](verify.py)
needs only the standard library. The two default commands recompute
all widths 2–21 and emit [expected.txt](expected.txt) byte for byte
with LF. For each row the columns are $k$, run, $n$, $B$, $H$, $R_H$,
$S$, $R_S$, then $P(1)$ through $P(8)$.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

The routine replay has a 10-second wall budget. The cap of 21 gives
headroom for both trajectories and all controls. In separate isolated
processes on CPython 3.13.13 the two default runs took 3.890 and
4.281 seconds including startup. No separate memory limit was imposed.
To reproduce the **additional measurements**, allow a longer run.

~~~sh
python -I -B verify.py --extended
python -I -B -O verify.py --extended
~~~

Both extended runs exited zero with empty stderr and identical
4,353-byte stdout, SHA-256
`b42c81212e8d36311fb13a1ee2748de012d8666f405b882d833ccfb4a3b030f8`
(81.729 and 72.791 seconds). The first line becomes
`prime words 1077871 bits 24678267`. The header and all rows through
21 are identical to the default replay. Insert these lines before `OK`.

~~~plain
22 zero 140336 4913 4 664 374 63946 174 150 167 173 189 164 165 197
22 plus 140336 4913 4 664 374 63946 174 150 167 173 189 164 165 197
22 fifth 140336 4795 4 624 374 61482 152 154 139 179 152 168 169 158
22 cut 140336 4899 4 1935 374 96242 547 476 471 441 428 410 364 369
23 zero 268216 2787 4 120 517 14765 32 31 29 28 30 25 22 25
23 plus 268216 2787 4 120 517 14765 32 31 29 28 30 25 22 25
23 fifth 268216 2776 4 99 517 14633 17 25 27 30 26 25 35 28
23 cut 268216 2890 4 712 517 35013 198 197 165 152 150 140 138 131
24 zero 513708 7599 4 467 716 80135 114 119 126 108 111 96 89 103
24 plus 513708 7599 4 467 716 80135 114 119 126 108 111 96 89 103
24 fifth 513708 7565 4 488 716 79774 123 133 122 110 102 115 110 104
24 cut 513708 7438 4 2107 716 158388 615 543 507 442 429 426 402 399
~~~

For speed the verifier packs the entire input low bit first. At a
split $y=y_0+2^a y_1$ it computes the left parities, $c=T^a(y_0)$
and multiplier $M$ on the low part. The right input is $c+My_1$.
For a right length $b$, if its low $b$ bits give carry $r$ and
multiplier $U$, the full final carry is
$r+U\lfloor(c+My_1)/2^b\rfloor$ and the multiplier is $MU$.
This follows from the cut identity and proves the recursion by
induction down to direct iteration and 12-bit tables. Discarding the
final state when no suffix remains loses no parity.

Through width 12 a second forward bit loop checks each emitted bit,
the expanded carry identity, the cut representative and direct `01`
counts. The verifier exhausts the two-bit signed formulas and binary
lag rows through length eight, checks the full diagonal identity
by independent group counting on every measured row, and rejects a
corrupted initial output bit and false pair totals even under `-O`.
All comparisons use integer arithmetic.

## 5. Dependencies and scope

| Source | What is used | Boundary of the claim |
| --- | --- | --- |
| [GF-651](../../phase91/Collatz/Core/README.md) | Affine cut identity, bijectivity, fair-input fixed-state joint concentration | Only the fixed-state projection uses joint concentration. |
| [GF-662](../../phase92/Continuing/README.md) | F1 genuine recurrence, F2 counting and all-prefix transfer | The computable permutation in F2 changes the order. |
| [GF-672 and BA-362](../../phase93/Primes/README.md) | Covariance subtraction, grouping, sorted lift, width-12 check | The uniform lift obstruction predates this note. The internal phase approximation bound uses the actual trajectory. |
| Prime number theorem and [Kedlaya, §1](https://kskedlaya.org/18.785/bombieri.pdf#page=1) | Prime population asymptotic, BV and the EH and GRH comparisons | Only the population estimate enters the asymptotic deductions here. |
| This package | Inequalities (1)–(6), two-bit phase test, exact merger and finite measurements | Paper deductions and integer certificates. No new kernel verification or claim of priority. |

The auxiliary binary shortcut parity record is separate from the
continuing reciprocal-prime sum and from decimal Copeland–Erdős
(BC-48). No benchmark or normality status changes. Cross-model review
is not independent human peer review.
