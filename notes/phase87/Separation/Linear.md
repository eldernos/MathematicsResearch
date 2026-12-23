# A ternary interval estimate for integer rows

**Paper proof.** Fix either the zero-background [LS-44 algorithm](../../phase85/Efficient/README.md)
or [Early](../../phase86/Selection/Early/README.md), using its own history.
For odd positive slots $m$ put $a_m=2/(m3^m)$ and let $W_i$ be the sum of
$a_m$ on slots labelled $i$. Take any bounded nonconstant row of integers
$c_i$, even after selection. Choose an integer $H\ge\max_i |c_i|$ and write

~~~math
 X=\sum_i c_i W_i,\qquad
 J=\min\{i:c_i\ne c_0\}.
~~~

Here $c_0$ is a label coefficient. An integer constant
added to $X$ is free. For a nonempty finite support in $[0,I]$ use zeros
off the support, so $J\le I+1$. Even a witness strictly before the last
listed label suffices.

## 1. Statement and numerical choices

Take an integer stage $r\ge216$ and set
$N=3^r$, $K=\lfloor r^{1/3}\rfloor$, $w=\lfloor K/3\rfloor$.
Require $w>J$, $120H\le3^K$, and **one** of these inclusion tests.

* The projection suffices if $c_i=h d_i$ for all labels with
  $1\le h\le r$ and $|d_i|\le K$ for integers $d_i$.
* Alternatively take an integer $k\ge2$ with $k+2\le K$, $H<K^k$ and
  $r\ge 2^{2k^2+10k+9}$.

Put $L_r=\lceil128N/r\rceil$ and $e(x)=\exp(2\pi i x)$. For every
integer interval $A\subset[N,3N)$ of cardinality at least $L_r$,

~~~math
 \left|\frac1{|A|}\sum_{n\in A}e(3^n X)\right|<\frac{15}{16}.
 \tag{1}
~~~

In particular if $A=[a,a+l)$ is such an interval, for **every** integer $p$,

~~~math
 |3^a X-p|>3^{-l-2}.
 \tag{2}
~~~

Indeed otherwise every turn is within $1/27$ of an integer, with real
part at least $1-32/729>15/16$ by the cosine bound. Taking $a=N$,
$l=L_r$ and scaling an arbitrary integer by $3^N$ gives the following
bound with $\beta=\lceil8(N+L_r+2)/5\rceil\le 3N$.

~~~math
 \min_{p\in\mathbb Z}|X-p|>3^{-(N+L_r+2)}
 \ge 2^{-\beta}.
 \tag{3}
~~~

Here $3^5<2^8$, $L_r\le128N/216+1$ and $N\ge3^{216}$.
The interval is contained in the shell. All inclusion tests persist for
larger stages with the same $k$ or $h$.

**Closed choices.** The projection with $h=1$ works at

~~~math
 r_1=\max(6,3(J+1),H)^3 .
~~~

Indeed $120K\le3^K$ from $K=6$ by successive ratios. For any $k\ge2$
let $t$ be the binary length of $H$, and set

~~~math
 K_k=\max(6,3(J+1),k+2,t+7,2^{\lceil t/k\rceil}),
~~~
~~~math
 r_k=\max(K_k^3,2^{2k^2+10k+9}).
~~~

Then $H<2^t\le K^k$ and $120H<2^{t+7}$. Use the smaller of $r_1$
and $r_k$ with $k=\max(2,\lceil t^{1/3}\rceil)$, or optimize using the
tests themselves. Thus a sufficient bit budget has the form

~~~math
 \beta\le 3\cdot 3^{\max\{27(J+1)^3,\ 2^{O(t^{2/3})}\}}.
 \tag{4}
~~~

In particular for one fixed label the **stage** needed for coefficient
$q$ is $q^{o(1)}$. The precision in bits is still exponential in that
stage. The power of the label in (4) comes from the actual block schedule.

## 2. How the existing tests read a large integer

Use base three. On a retained start write $B$ for the greatest even
integer at most $n-r$, $\theta=n-r-B\in\{0,1\}$, $l=B-2K$, $u=B+K$.
The cuts must satisfy $l\ge N$ and $u<E=3N-2(N\bmod w)$.
The true observation needed is

~~~math
 Z_n^*=e\left(3^n\sum_{m\le u}a_m c_{\lambda(m)}\right),
~~~

where sums over slots always use odd indices. For the projection this is
exactly the truncated test at frequency $h$. In the second case take
frequency one. Give label $i$ the signed base-$K$ digits $d_{ij}$
of $c_i$, using its common sign and padding to $k$ digits, least first.
Use $k+2$ coordinates, the $k$ digit rows and two rows constant across
labels, of entries $K$ and $1$. Denote the variables by $y_j,U,V$.
Use the following numerator and denominator and splice index $k-1$.

~~~math
 P=\sum_{j=0}^{k-1}y_j U^j V^{k-1-j},\qquad Q=V^{k-1}.
~~~

On **every completion** at the actual inclusive cut, $U=KV$ and
$V=\sum_{m\le u}a_m\ge2/3$. Thus $Q\ge2^{-(k-1)}$ and the reciprocal
is exact. The fraction equals $\sum_j K^j y_j$ even at a cut through
a block. Using the full logarithm in place of the truncated $V$ need
not give this identity. No coefficient variable is used.

In [LS-44 §1](../../phase85/Efficient/README.md#1-the-finite-family)
each term has $k+3$ exponent fields including the unused logarithm.
The numerator takes $k+1+k(3+k+3+k)=2k^2+7k+1$ bits by total degree $k$,
the denominator $2+3+k+3+k-1=2k+7$, the splice $k$. All strings through
length $2k^2+10k+8$ fit among the first $r-1$. The digit rows may change
with the stage. The selector already tests all these columns, including
every past label. Even at $216\le r<729$, Early tests three columns
while permuting two labels. This uses the original scores, including all
the other templates in the minimization. Selecting with only our sparse
list of tests could change the history.

Freeze the past and disclose whole current blocks at their first slot.
Let $A_n^*$ be the mean of $Z_n^*$ given the blocks disclosed through
$l$, on the auxiliary law of independent uniform permutations. By
[LS-44 §§2–3](../../phase85/Efficient/README.md#3-selection-and-all-prefixes)
and [Early §3](../../phase86/Selection/Early/README.md#3-restarting-on-the-realized-history),
on the chosen history every retained prefix has centered sum at most
$2N/r$ in modulus. This includes the selector's own rounding and grid
losses. Subtracting prefixes costs $4N/r$ on our interval. No change
to centering is justified by the value of $X$.

## 3. Restoring the mean by interchanging two labels

In $(l,B]$ take the first full block starting strictly above $l$.
There are $K$ odd slots, at most $w-1$ skipped and $w$ used. It is fresh
even if a previous block straddles $l$. Its slots have the form
$m=B-2j-1$ for a set of $w$ consecutive indices with

~~~math
 K/3\le K-2w+1\le j<K .
~~~

Indeed the last used slot is at most $l+4w-3$. For $n$ in one residue
class modulo $2w$, $\theta$ and this index set are fixed, since $B$
and the chosen block advance by $2w$. Retained starts in $A$ form
an interval by monotonicity.

Keep the two labels $0,J$ in this block. Freeze all other blocks and
all other assignments in this one. The two orders have equal probability.
Their turns differ up to sign by

~~~math
 D_n=(c_J-c_0)3^n(a_m-a_{m'}).
~~~

The squared modulus of their mean is $(1+\Re e(D_n))/2$. Averaging
back and applying the squared-norm convexity inequality gives

~~~math
 |A_n^*|^2\le \frac12+\frac12
 \mathbb E_{j\ne j'}\Re e(D_n)
~~~

for the uniform ordered pair of distinct block indices. Other phases,
including the known intercept, drop out of this estimate. This works
already at width two and has no loss for a rare label or for many distinct
scores. Replacing the true means by zero would be unjustified.

**Oscillation on one residue class.** Write $v=n/N$, $\Delta=2w/N$,
and fix the ordered indices in that class. Since
$3^n a_m=6\cdot3^\theta 9^j N/m$, replace $D_n$ by $C/v$ with

~~~math
 C=6(c_J-c_0)3^\theta(9^j-9^{j'}),
~~~
~~~math
 48\cdot9^{K/3}\le |C|\le36H9^K\le3^{3K}.
~~~

Both denominators are at least $N$ and $0<n-m,n-m'\le r+2K+2\le2r$.
Using $2\pi<7$ and bounding both summands separately gives

~~~math
 |e(D_n)-e(C/v)|\le28r\,3^{3K}/N<1/1000 .
~~~

On any subinterval $[a,b]\subset[1,3]$, integration by parts gives

~~~math
 \left|\int_a^b e(C/v)\,dv\right|
 \le\frac{a^2+b^2}{2\pi |C|}
       +\int_a^b\frac{2v}{2\pi|C|}\,dv
 =\frac{2b^2}{2\pi |C|}
 \le\frac9{\pi |C|}.
~~~

For $s>0$ mesh points in the residue class, integrate from the first
to the last, use left rectangles and charge the last sample separately.
The sum times $\Delta$ differs from that integral by at most
$\Delta(1+14|C|)$ since the derivative is bounded by $7|C|$
and the interval length by two. This also covers a singleton.
Empty residue classes cost zero. Averaging the ordered pairs in each
class and summing the $2w$ classes cancels $\Delta$ against $2w/N$.
Thus, with $M=|A|$, the sum of the pair cosines over retained starts,
divided by **all** $M$ starts, is at most the following, where
$E_m=\Delta(1+14\cdot3^{3K})$ bounds the mesh error.

~~~math
 \frac1{1000}+
 \frac r{128}\left(\frac9{48\pi\,9^{K/3}}
           +E_m\right)<\frac1{50}.
~~~

For the constants, $r/9^{K/3}<(K+1)^3/9^{K/3}<5$ from $K=6$
by successive ratios. Both the phase error above and the mesh error
after multiplying by $r/128$ are at most $100r^2 3^{-r/2}<1/1000$,
since $3K\le r/2$ and the last bound decreases from $216$.
Cauchy–Schwarz therefore bounds $\sum |A_n^*|/M$ on the retained
starts by $\sqrt{51/100}<72/100$.

## 4. Total error and reach

The tail past $u$ costs at most $H3^{-u}/(u+1)$ before scaling, by
summing even over all integer slots. Since $n-u=r+\theta-K$, the phase
error is at most $21H3^{-K}\le21/120$. The two omitted ends have at most
$10r$ starts in total by LS-44 §1. In units of $M$ this costs at most
$10r^2/(128N)<1/1000$. Adding the preceding bounds gives

~~~math
 \frac{72}{100}+\frac{21}{120}+\frac1{1000}+\frac4{128}
 <\frac{15}{16}.
~~~

This proves (1). Only the centered estimate is inherited. The
interchange, the ternary mesh and the truncation calculation concern
the true phases on exactly the histories being scored.

**A growing range of denominators.** Fix $i$ and write $q=3^a u$ with
$a\ge0$ and $u\ge1$ integral. Apply §1 to $X=uW_i$, $J=\max(1,i)$.
If $N\le a<3N$ and stage $r$ passes the tests, then for all integers $p$

~~~math
 |W_i-p/q|>q^{-1}3^{-L_r-L_{r+1}-2}.
 \tag{5}
~~~

Use (2) on $[a,a+L_r)$ if it fits. Otherwise start at $3N$ in the next
shell and multiply $p$ by $3^{3N-a}$, losing fewer than $L_r$ extra
shifts. Here $L_r+L_{r+1}\le512N/r+2$, so the error exceeds
$q^{-1}3^{-512a/r-4}$. In particular for $u\le r$
and all sufficiently large $a$, the projection at $h=u$ works, since
$120(K+1)^3\le3^K$ eventually. The digit test of §1 also allows all
$u$ with binary length at most a sufficiently small positive constant
times $(\log r)^{3/2}$ for large $r$, by the stage choice preceding
(4). These are lower bounds
of order $q^{-1-o(1)}$ in this restricted range. For $u=1$ the distance
to the ternary grid exceeds $3^{-a-L_r-L_{r+1}-2}$. A signed enclosure
of smaller width suffices for the first $a$ ternary digits. The excess
is $O(a/\log a)$ with explicit onset, in place of choosing a fixed
relative excess in [LS-54 §4](../../phase86/Separation/README.md).

For unrestricted $q$, use (3) with coefficient $q$ and divide by $q$.
This gives a fixed-height precision bound for every denominator. Even
the compressed stage of (4) gives no polynomial lower bound. For example
at a prime $q>r$ the projection cannot absorb $q$ into $h$ unless its
column already pays for $q$. Our digit test demands both
$k=O(\sqrt{\log r})$ and $q<K^k$, hence $\log q=O((\log r)^{3/2})$
by that route. This is a limitation of these tests as used here.
A proof at all denominators would need a different argument, for
example a way to force a deviation from the integer phases of $qW_i$
within $O(\log q)$ shifts. Ordinary normality controls each fixed
frequency with no such deadline.
