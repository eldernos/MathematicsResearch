# Absolute normality at the binary decoding threshold

**Paper proof.** Let $g$ be a nonnegative nondecreasing integer function on
positive integers. For a map $F$ of infinite binary streams let $L_X(n)$
be the least $m$ such that agreement with $F(X)$ through the first $m$
bits forces agreement with $X$ through the first $n$ original bits among
all sources. Use infinity if necessary and put $L(n)=\sup_X L_X(n)$.
There is a continuous encoder with **every** binary fractional output
absolutely normal and $L(n)\le n+g(n)+O(1)$ at every cut if and only if

~~~math
 \sum_{i\ge 1} 2^{-g(2^i)}<\infty .
~~~

If $g$ is computable and a computable tail bound is available, the
encoder, prefix decoder and uniform convergence moduli are computable.
Forward use can be enormous. No sparse editing or polynomial time
requirement is imposed. The same sufficiency holds simultaneously for
any fixed finite list of nonconstant rational functions over the
rationals applied to the output, taking fractional parts. This is a
construction of a selected set of reals. It gives no preservation
theorem on arbitrary absolutely normal inputs.

Indeed absolute normality includes binary simple normality. A binary
expansion of such a real is unique, so [GF-657, ``3–5](../../../phase92/Converse/README.md)
gives necessity even for discontinuous selectors, absorbing a constant
by multiplying all weights by a fixed factor. The monotonicity concerns
the allowance, or the running maximum of $L(n)-n$ when finite. The
[actual excess can fall](../../../phase92/Converse/Nonmonotone.md).
For sufficiency we use the [GF-658 history tree](../../../phase92/Rates/Trees.md)
with new direct masks and a continuation test.

## Initial interval and loss ledger

Include the identity among the $H$ maps $R$. For identity alone take
the first fixed output bit zero and $D=1$. In general choose a fixed
binary prefix of length $q\ge1$ whose **closed** dyadic interval lies
in $[0,1)$ and on which every map is regular with
$1/D\le |R'|\le D$ for a common positive integer $D$. The finitely many
denominators and numerators of the derivatives have only finitely many
zeros after reduction. Search dyadic intervals by increasing depth
using rational interval arithmetic on those polynomials, accepting
strict sign separation from zero and bounding the ratios there.
Convergence on nested intervals about any regular interior point proves
termination. A pole would invalidate the right edge estimate below,
and at a critical point the lower derivative bound for the density
could fail. The initial restriction costs just $q$ output sites.

Use binary logs. At epoch $i$ write $s=2^i$, and put

~~~math
 u_i=\min(g(2^{i-1}),2\lfloor\log i\rfloor),\qquad h_i=u_i+3 .
~~~

The capped series $\sum 2^{-u_i}$ converges by comparison with the
given series plus $\sum 4/i^2$. Choose strictly increasing $I_k\ge k$
for $k\ge1$ with its tail from $I_k$ at most $4^{-k}$. Put
$t_i=\#\{k:I_k\le i\}$. Then $t_i\le i$, $t_i\to\infty$, and

~~~math
 \sum_i t_i2^{-h_i}\le \tfrac18\sum_{k\ge1}4^{-k}<1/2 .
~~~

These choices and tails are effective given the stated data. For the
weighted tail after index $I$, bound the contribution of the first
$K$ indicators by $K/8$ times the capped tail after $I$ and the rest
by $\sum_{k>K}4^{-k}/8$. Otherwise fix such thresholds and tail
bounds existentially, independently of the input.

Start at $i_0\ge\max(64,I_1)$ with $q,D,H\le 2^{i_0-2}$.
Copy the source after the fixed prefix until output site $2^{i_0}$
(sites start at zero). At the start of epoch $[s,2s)$ let
$h_-=h_{i-1}$, or zero initially. At a node for a source prefix of
length $s-q-h_-$ retain distinct output histories of length $s$, each
of mass $2^{-h_-}$, initially just one. From each history propose all
$d=h_i-h_-$ bit labels in the next $d$ output sites, each proposal of
mass $2^{-h_i}$. For each proposal independently assign a fair binary
mask of length $s-d$, before seeing the extension. For each possible
extension of $s-d$ source bits emit its bitwise XOR with this mask
after the label. For that extension keep exactly the passing proposals.
The next source length is $2s-q-h_i$.

We will lose at most $t_i$ proposals per extension. Branching preserves
mass before losses, so the absolute loss along any source is bounded
by the displayed sum and each node has at most $2^{h_i}$ proposals.
Different histories or labels remain distinct. Given the old source
prefix the decoder regenerates the complete list and the public table
below, recognizes its actual history, waits for the label and inverts
each subsequent XOR immediately. During a partial label the lag is
$q+h_-+$ the number of label bits seen. During data it is $q+h_i$.
Every newly decoded index $n$ exceeds $s-q-h_-\ge s/2$, so its
overhead is at most $q+3+g(n)$, including startup by direct copying.
This also proves disjointness between nodes at each complete cut.

## A test valid for all continuations

Take the largest integer $j\ge2$ with $j^2\le i$ and $8j^5\le t_i$.
When none exists use zero masks and keep everything. Otherwise for
every map and every $2\le b\le 2^j$ set $\alpha=\log b$,
$a=\lceil\alpha\rceil$, $w=i+\lceil\log D\rceil$. Assign start $n\ge0$
to this epoch when $s\le n\alpha<2s$ and retain just

~~~math
 s+d+w\le n\alpha<2s-w .
~~~

These are consecutive starts. All comparisons use integer powers of
$b$ and two. For the closed dyadic interval $J$ of the proposed $2s$
output bits, compute the closed interval $b^n R(J)$ from its two
endpoints, reversing if necessary. Use the periodic extension of
$[0,k/j)$ for $1\le k<j$. Score one in the lower count if the entire
interval is inside, one in the upper count if it intersects, zero
otherwise. For example, with endpoints $l\le r$ and $p=\lfloor l\rfloor$,
the tests are respectively $r<p+k/j$ and
$(l<p+k/j\ \text{or}\ r\ge p+1)$. Equality at an integer begins
the new period. This covers terminating points and the upper endpoint
represented by a tail of ones.

For every initial segment of $m$ retained starts require **both**
counts to be within $20v$ of $mk/j$, where $v=s/(ja)$. Empty segments
pass. Thus at most $40v$ starts in such a segment can be ambiguous
for a given threshold. No test requires every start to be unambiguous.
All comparisons are rational and acceptance controls the true counts
for any one continuation, including future choices made adaptively.

### Why a proposal rarely fails

Fix one entering history, label and source extension. XOR makes the
suffix exactly uniform on all $2^{s-d}$ words. Append fictitious fair
bits, yielding a uniform real $Z$ in the length-$2^{-(s+d)}$ interval
after the label, up to null endpoints. For the first retained $n_0$
put $W=b^{n_0}2^{-(s+d)}\ge2^w$. Before reduction modulo one the
density of $b^{n_0}R(Z)$ is at most $D/W$ on an interval of length
at most $DW$. Periodization sums at most $DW+1$ terms almost
everywhere, giving density at most $2D^2$. For identity this is the
one-wrap bound $1+1/W\le2$. This factor multiplies the probability
of the **whole** subsequent orbit event, with no additive error.

At each retained start the interval used in the test has length
at most $D2^{-w}\le2^{-i}\le b^{-j}$. On the circle partition into
$b^j$ half-open cells of equal length. For the cell containing
$\{b^nR(Z)\}$ take its union with its two neighbors modulo one.
This union contains the possible shifted values, since moving a
distance at most one cell from a point in a half-open cell reaches
at most a neighbor. As lower and upper proxy indicators use containment
and intersection of this union with the test arc. They bracket both
finite scores. They depend just on the next $j$ base-$b$ digits.
Their uniform means differ from $k/j$ by at most $6b^{-j}$, since
only the cells at the two endpoints and their immediate neighbors
can be undecided (at an aligned endpoint only the adjacent cells
can straddle). This also bounds the mean of the ambiguity indicator
for the proxies. With $m\le s/\alpha+1\le3s/a$, the bias costs
at most $18v$.

Under uniform measure at the first shift the digits are independent
fair base-$b$ digits by cylinder lengths. Split a prefix into $j$
residue classes of starts modulo $j$. Within a class the proxy
indicators use disjoint digits. Each class has at most $2s/j$ terms
since $m\le s+1$. A deviation exceeding $v$ from the proxy mean sum
forces one class to deviate by more than $v/j$. Hoeffding's inequality
and a union bound give per proxy and prefix

~~~math
 2j\exp(-v^2/(js))\le 2j\exp(-s/j^5).
~~~

Thus excess ambiguity is exponentially rare as well, by applying
the same estimate to its proxy or differencing the two counts.
A rejected word forces a proxy deviation for every fictitious
continuation except possibly a null set. Multiplying by $2D^2$ and
summing over maps, bases, thresholds, two proxies and at most $2s$
nonempty prefix lengths gives at most

~~~math
 16D^2 H\,2^j j^2 s\,\exp(-s/j^5)
 \le \exp(-s/(2j^5)).
~~~

Indeed the prefactor is at most $2^{10i}$ and
$20i^4\le2^i$ from $i=64$ onward. All constants are independent of
the node, extension and actual future bits.

## Finite tables and infinite paths

For a fixed extension, failures are independent across proposals
because the finite scores depend only on their own masks. At a node
the probability of some extension with at least $t_i$ failures is at
most

~~~math
 2^{s+h_i t_i}\exp(-s t_i/(2j^5))<1
~~~

by counting extensions and subsets, using $h_i t_i\le s$ and
$t_i\ge8j^5$. Search the at most $2^{(s-d)2^{h_i}}$ tables in
lexicographic order of masks ordered by history then label, testing
all extensions. Fix the first successful table separately at each
node. There is no union over different nodes.

For an infinite source retain **all** alternatives in building tables.
To select one path use the absolute loss bound. Initially the chosen
startup has mass lower bound $c=1$ and remaining loss less than $c/2$.
At a previously inspected depth suppose descendants of the fixed
prefix have mass at least $c$ there and remaining loss less than
$c/2$. To fix the next epoch $i$, inspect through the first depth
$I$ at least $i$ and at least the old depth where the subsequent
loss bound is less than $c2^{-h_i}/4$. At least $c/2$ mass still
extends the prefix. Group it by histories ending at epoch $i$ and
choose the largest group, breaking ties by first word. There are at
most $2^{h_i}$ groups, so the new lower bound $c2^{-h_i}/2$ restores
the invariant. Only the first $2^{I+1}-q-h_I$ source bits are needed
at that step. This proves continuity and, with effective data,
total computability. In particular no decoder needs to compute the
future path selection. No claim about computable selection from a
merely convergent computable series without a tail modulus is needed.

## A uniform persistent range

Write $D_N(y;b)$ for the supremum of absolute frequency error on
half-open subintervals of $[0,1)$ for $\{b^ny\}$, $0\le n<N$.
The persistent range $B_y^*(N,\epsilon)$ requires this error at most
$\epsilon$ at **every** length $M\ge N$ in every base from two up to
the indicated bound. For any $J\ge2$ put
$I=\max(i_0,J^2,I_{8J^5})$. Then simultaneously on all outputs $x$
and all the specified images,

~~~math
 B^*_{\{R(x)\}}(N,\epsilon)\ge 2^J
 \quad\text{if}\quad N\ge J2^{I+1},\qquad 100/J\le\epsilon<1 .
~~~

Indeed for $i\ge I$ the level is at least $J$. On a retained prefix,
rounding each endpoint by a grid step and differencing star counts
bounds the extreme signed count in absolute value by
$40v+2m/j\le46v$. The two omitted edges cost at most
$(d+2w)/\alpha+2\le v$ starts, using $d\le 2i$, $w\le2i$,
$j,a\le\sqrt i$ and $i\ge64$. This holds even at a cutoff inside
a guard. For starts below $M$ the relevant dyadic $s$ sum to at most
$2M\alpha$. All earlier epochs and startup cost at most
$2^I/\alpha+1$ starts. Dividing by $M$ gives at most
$94/J+1/J$ under the stated condition. In particular every fixed
base and every cylinder $[u/b^\ell,(u+1)/b^\ell)$ has the correct
limiting frequency, with at most $\ell-1$ edge starts to remove for
complete words. Identity in base two also excludes any ambiguous
binary output expansion. This lower bound depends on the tail
schedule and implies no typical exponential rate in $N$.

## Finite controls

**Finite certificate.** Run `python -I -B verify.py` and
`python -I -B -O verify.py` in this directory. Compare both LF byte
streams with [expected.txt](expected.txt). The [checker](verify.py)
uses only exact arithmetic. Its small tests exercise the proof
mechanisms at reduced scales, independently of the asymptotic onset.
The synthetic node has two histories, one label bit and five XOR sites.
At the four binary starts after the label, no pair of masks per history
covers all extensions with count tolerance one at threshold one half.
At tolerance three halves a pair suffices. The ternary test checks
every cutoff on a grid of continuations including both endpoints.
The independent interval oracle splits at every threshold and integer
and checks each open piece and each boundary. Invalid lengths, symbols
and reversed intervals are rejected. A different valid codeword can
still decode. These controls do not certify limits. Cross-model
review is not independent human peer review.
