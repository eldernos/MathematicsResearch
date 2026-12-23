# Quantitative visits near the first accumulation point

**Paper proof submitted for review.** Put $a=\ln 2$, write double bars for
distance to the nearest integer, and set

~~~math
\theta=\frac12-\frac14\prod_{i=0}^{\infty}(1-2^{-2^i}).
~~~

For every fixed real $A>0$, at least a constant times
$\log N/\log\log N$ indices $0\le n<N$ simultaneously satisfy

~~~math
\|2^na\|\ge\theta-N^{-A},\qquad
\|3\cdot2^na\|\ge3\theta-1-3N^{-A}
~~~

for all sufficiently large $N$. Moreover, for each
$0<\delta<\log_{36}2$, the two inequalities with $N^{-A}$ replaced
by $2^{-N^\delta}$ hold at some common start below $N$ for every
sufficiently large $N$. The same conclusions hold with both tests
required on both literal heads of [LS-46](../../phase85/Recombination/README.md)
at $N=M=3^j$. No positive density, visit above the exact limiting
threshold, or recurrence of a specified ternary digit is asserted.

## The benchmark and the increment

The threshold itself is classical. For $b=2$ it is the Dubickas
threshold for the limsup of $\|b^n x\|$ for irrational $x$.
The limsup result is due to A. Dubickas, *On the distance from a
rational power to the nearest integer*, J. Number Theory 117 (2006),
222–239. See [Akiyama and Kaneko, arXiv:1911.06170v6, equation (1.1), p. 3
and Theorem 3.1, p. 9](https://arxiv.org/pdf/1911.06170v6#page=3).
Their finite spectrum values are the levels below. A qualitative
limsup does not specify how many visits occur before a given cutoff.
Here the time and the target width vary together. This argument
uses the elementary measure in [Literal §1](Literal.md), without
the unrefereed smooth-denominator input S. It works also for any
real with the same uniform rational approximation bound. No claim
of priority for the threshold or the quantitative estimate is made.

Write $s=2^r$, $x=2^{-s}$ and $P_r=\prod_{i<r}(1-2^{-2^i})$.
The recurrence in Literal gives

~~~math
c_r=\frac12-\frac{P_r}{4(1+x)},\qquad
0<\theta-c_r<2^{-2s}.
~~~

Indeed the corresponding expression for $2h_b(r)-1$ is
$(b-1)(1-\prod_{i<r}(1-b^{-2^i})/(1+b^{-s}))$.
At $r=0$ it equals $(b-1)/(b+1)$. Substitution into
$2h_b(r+1)-1=(b-1)/b+(b-1)(2h_{b^2}(r)-1)/(b(b+1))$
gives the next product. For the error subtract
$\prod_{j\ge0}(1-x^{2^j})$ from $1/(1+x)$ and multiply by $P_r/4$.
The difference is positive since the product is at most $1-x$.
It is at most $x^2/(1+x)+x^2/(1-x^2)$ by the sum bound for the
remaining losses, and $0<x\le1/2$.

## Waiting with a depth-independent constant

For $p$ sufficiently large **independently of r**, an interval of
integers $[p,t]$ with $\|2^n a\|<c_r$ throughout satisfies

~~~math
t+1\le 36^{r+1}(p+4).
~~~

Use the return decomposition of [Literal §1](Literal.md). At depth
$i$ the spacing is $u=2^i$ and the slope is $b=2^u$. There are at most
two consecutive runs on single branches at that depth, before either
termination or descent. A run of $m$ samples beginning at $v$ puts
the first sampled value within $2^{-u(m-1)}$ of 0 or $b/(b+1)$.
The inverse coordinate change at an earlier depth with slope $B$ is

~~~math
w=\frac{B}{B+1}-\frac{B-1}{B+1}z.
~~~

Its Lipschitz constant is below one and its denominator divides $B+1$
after clearing the input denominator. Undoing the changes and the
factor two in the distance fold, we obtain an integer $P$ with

~~~math
\left|a-\frac{P}{Q}\right|\le 2^{-v-u(m-1)},\qquad
Q=2^{v+1}\prod_{j=0}^{i}(2^{2^j}+1)
  =2^{v+1}(2^{2u}-1).
~~~

For a singleton run the bound on the next sample index follows directly from $v+u<6v+19u$. For runs of at least two samples use the approximation above. The fold chooses the sign relative to a nearest integer to $2^va$.
No reduction of $P/Q$ is required. Apply the all-denominator estimate
$|a-P/Q|>Q^{-6}$ for all sufficiently large $Q$. Since $Q\ge2^p$,
one onset suffices for every depth. It follows that

~~~math
v+um<6v+13u+6\le 6v+19u.
~~~

An empty run does not advance the sample index and satisfies the same upper bound. At a descent the next
first sample is exactly one old spacing after the previous run's
last sample. If the process terminates at depth $i$, the final sample
is followed by at most $u-1$ unsampled positions. Thus $t+1$ is at
most the last charged endpoint. Two charges at depth $i$ take $v$
to at most $36v+133\cdot2^i$. Iteration, padding unused depths with
the same increasing upper bounds, gives

~~~math
t+1\le36^{r+1}\left(p+\frac{133}{36}
\sum_{i=0}^r (2/36)^i\right)<36^{r+1}(p+4).
~~~

The geometric sum contributes less than $133/34<4$.

## Choosing the depth

For the polynomial tolerance choose $s$ the smallest power of two
at least $1+A\log_2 N$. Then $2^{-2s}\le N^{-A}/4$ and
$R=36^{r+1}$ is at most a fixed power of $\log N$ times a constant
depending on $A$. Take an integer $p_0$ above the common onset and
at least four. Use consecutive disjoint intervals
$[p_j,p_{j+1})$ with $p_{j+1}=3Rp_j$. Count only intervals with $3Rp_j\le N$. Each contains a hit, since
$3Rp_j>R(p_j+4)$. At least $\lfloor\log(N/p_0)/\log(3R)\rfloor$
intervals fit. For exponential tolerance take instead the least
power of two $s\ge1+N^\delta$. Then $R=O(N^{\delta\log_2 36})=o(N)$,
so the first interval fits. In either case $c_r>1/3$ eventually,
and on $[c_r,1/2]$ the tripled distance equals three times the
original distance minus one. For the two heads the error bound
$3(2/3)^N/R_{\rm cut}$ from Literal §2, with $R_{\rm cut}$ the
final ternary index, is smaller than half either tolerance eventually.
This leaves the advertised simultaneous margins.

**Control.** At any fixed depth a rational periodic orbit can reach
a finite level exactly. The strict no-hit convention is essential.
The proof pays for growing denominators by using the all-denominator
measure. Replacing it by a fixed finite set of allowed primes would
not justify a uniform onset over this argument's varying depths.
