# Individual recovery from normal records

**Paper proof. Early verdict for Collatz 1.0.** Use one-based positions,
write $X[1:n]$ for a prefix and compare with **all** infinite binary
competitors. For a fixed encoder $F$ let $L_X(n)$ be the first output
length at which agreement with $F(X)$ forces agreement with $X$ through
$n$. Put $r_X(n)=L_X(n)-n$, $L(n)=\sup_X L_X(n)$ and $r(n)=L(n)-n$.

| Construction | Verdict | Conclusion |
| --- | --- | --- |
| 1. Square template | INCLUDE | A computable causal normal-only injection has individual liminf zero and infinite limsup simultaneously on a comeager set. |
| 2. Passing allowance | REVISE | Plain insertion proves an upper bound. With the delayed bits below the same oscillation holds at every passing allowance, with almost sure divergence under fair input. |
| 3. Polynomial parity editor | INCLUDE | For the modified public menu schedule, exact equality recurs on a comeager set. The worst-case delay has an exact eventual formula. |

Thus the last question of [GF-657, §8](../../../phase92/Converse/README.md)
has a negative answer. Its **uniform** divergence $r(n)\to+\infty$,
including restriction to any fixed source cylinder, and its dyadic
test for a nondecreasing majorant remain intact. No assertion here
identifies $r$ with its running maximum or changes an earlier codec.
The [Lean budget](../../../../NormalityChecker/Phase92Converse.lean)
formalizes finite selection and summation only. Cross-model review is
not independent human peer review.

## 1. Square slots

Fix a computable binary normal stream $T$, for instance the image of
the computable zero source under the [GF-657 control](../../../phase92/Converse/Nonmonotone.md).
Set $n_0=0$, $n_1=4$ and $n_{j+1}=(2n_j+1)^2$ for $j\ge1$.
At $n_j$ write one iff $X[n_{j-1}+1:n_j]$ is all zero.
Write that entire block in order at the next $n_j-n_{j-1}$ squares,
even on success. Keep $T$ elsewhere. Strictly between the flags there are

~~~math
 (2n_j+1)-1-\sqrt{n_j}=2n_j-\sqrt{n_j}
~~~

squares. The surplus is $n_j-\sqrt{n_j}+n_{j-1}>0$ (six slots
for four bits initially). Thus schedules are disjoint and every
block is read back verbatim by the square of
$\sqrt{n_j}+n_j-n_{j-1}$. Every emitted bit uses only the source
through its own site, giving computability and continuity. At most
$\lfloor\sqrt N\rfloor$ sites through $N$ differ from $T$, a fraction
at most $1/\sqrt N$. Each affects at most $d$ windows of width $d$,
so every output is normal.

Flipping source bit $n$ leaves the first $n-1$ outputs unchanged.
Hence $L_X(n)\ge n$ everywhere. At a successful flag all previous
blocks are available and the flag identifies the whole current block,
giving $L_X(n_j)=n_j$. On failure no whole nonzero block is unique
from that flag, since its length is at least four.

For each $t$ the union of the successes for $j\ge t$ is open and dense.
Any cylinder can be extended by zeros over a whole later block. The
intersection over $t$ is dense by Baire. Also, for integers $C,t\ge1$
the union over $n\ge t$ of $L_X(n)>n+C$ is open by continuity with a
fixed competitor, and dense by the restricted uniform converse in
GF-657. Intersecting both countable families gives simultaneously

~~~math
 \liminf_n r_X(n)=0,\qquad \limsup_n r_X(n)=+\infty .
~~~

We use the same argument below whenever the successful tests are
clopen and can be forced arbitrarily late. For computable encoders
and computable tests here a computable example in any cylinder also
follows by alternating the zero extensions with the finite collision
search of GF-657 §6, freezing all queries. One can instead freeze a
whole later header by extending through a batch end in §3.

## 2. Paying for flags at every passing allowance

Let $g$ be nonnegative, integer and nondecreasing on positive lengths,
with $\sum_{i\ge0}2^{-g(2^i)}<\infty$. Rounding up real allowances
and flooring initial negative values at zero costs at most a constant.
For $2^i\le n<2^{i+1}$ set

~~~math
 B_i=\min\{g(2^i),2\lfloor\log_2(i+1)\rfloor\},\qquad b(n)=B_i .
~~~

This dyadic minorant is nondecreasing, bounded by $g$, unbounded and
passing. Indeed the cap contributes at most $4/(i+1)^2$ per index to
an upper bound on the sum. Choose $i_1\ge8$ and $i_{j+1}\ge2i_j+5$,
always at genuine jumps $B_{i_j}>B_{i_j-1}$, with
$\sum_{i\ge i_j}2^{-B_i}\le2^{-3j}$. There are arbitrarily late jumps.
The extra spacing merely separates even the longer tests below. Put

~~~math
 a(n)=\#\{j:2^{i_j}\le n\},\quad h(n)=b(n)-a(n),\quad m_j=4\cdot2^{i_j}.
~~~

Each unit spent is covered by an integer increase there, so $h$ is
nonnegative and nondecreasing. On $[i_j,i_{j+1})$ its dyadic series
costs at most $2^j2^{-3j}=4^{-j}$. This proves convergence and
$h\to\infty$. Given computable $g$ and an effective tail bound, first
go beyond a sufficient tail threshold for the sum of the two majorants,
then search forward for a jump. The geometric bound from $i_j$ gives
effective tails for $h$. No decision of equality of real tails is needed.
Without those hypotheses this is an existence proof.

Use the [general GF-658 tree](../../../phase92/Rates/Trees.md) for $h$,
writing $E$ for its continuous normal-only encoder. We may take
$L_E(q)\le q+h(q)+3$ for all $q\ge1$. Indeed the epoch budget there is
$\min(h(2^{i-1}),2\lfloor\log_2 i\rfloor)+3$, with copying before
startup. Taking thresholds with unshifted tail at most $2^{-2k}$
makes total weighted loss at most $\sum_{k\ge1}4^{-k}/8<1/2$.
Startup can be made late enough for all size inequalities since the
threshold count is at most $i$. The source index recovered in epoch
$i$ exceeds $2^{i-1}$. The finite inspection in that proof gives
continuity and computability with effective tails, with no short
forward use guaranteed.

### What plain insertion does and does not prove

Insert a bit at **final** position $m_j$ indicating that the source
from $m_j/2+1$ through $m_j$ is zero. Strip these positions to decode.
For $n\ge32$, $n+b(n)+16<2n$ since $b(n)\le n/4$.
Every insert through that length has $2^{i_j}\le n$ and there are at
most $a(n)$ of them. For $n<32$ there is no such insert. Thus the core
gets at least $n+h(n)+16$ bits. In particular the first half is known
before $m_j$, and success implies $L_X(m_j)\le m_j$.
An insertion at $o(N)$ sites preserves normality since each inserted
letter creates or breaks at most $O(d)$ windows of fixed width $d$
and the two prefix lengths differ by $o(N)$.

The lower bound needs care. Even among encoders satisfying the GF-658
conclusion for $h$ one can take the bits at $m_j+1$ out of the source,
apply $E$ to the remainder, and reinsert these bits at core positions
$m_j-j$. This costs at most one extra bit beyond $h+3$ for large $n$.
Indeed by $n+h(n)+4<2n$ there is at most one such insertion for a
source site beyond $n$ by the spacing, and all removed sites through
$n$ have been sent. Smaller cuts cost a fixed constant. Normality and
continuity persist. After plain flag insertion bit $m_j+1$ is already
present at $m_j-1$, giving $r_X(m_j+1)\le-1$ on every late success.
This illustrates a gap in a black-box inference, without deciding how
the particular unaltered tree selector behaves.

### A construction with exact returns

Partition each source interval $(2^i,2^{i+1}]$ from the left into
blocks of length $\max(8,h(2^i))$ and one shorter block if needed.
Use the singleton at position one. Remove the first bit of each block
and apply $E$ to the remaining infinite stream. In a new intermediate
row place each removed bit at its block's **last** position and fill
all other positions successively from $E$. Finally insert the flags
as above, testing the original source. Both inserted sets have density
zero since the block lengths tend to infinity apart from at most one
short block per epoch. All operations have finite use.

Here is a uniform count including boundaries. Let $D=n+h(n)+16$.
By final length $n+b(n)+16$ we have at least $D$ intermediate bits.
Write $p$ for the number of block starts through $n$. All $p$ removed
bits are delivered by $D$ since the block containing $n$ has length
at most $\max(8,h(n))$. At most 13 additional ends can occur in
$(n,D]$. For $n\ge32$ this interval meets at most two epochs, whose
full blocks have length at least $\max(8,h(n))$. The first end per
epoch, a possible truncated end per epoch and at most
$\lfloor(h(n)+16)/\max(8,h(n))\rfloor\le3$ further full blocks suffice.
For $n<32$, $D\le51$ and the whole prefix has at most one singleton,
six full blocks and six truncated ends. Thus at least
$n-p+h(n)+3$ core letters are present, sufficient by monotonicity for
the $n-p$ remaining source bits (nothing required if zero). Consequently

~~~math
 L(n)\le n+b(n)+16\le n+g(n)+16 .
~~~

This is an all-length upper bound. Equality to an arbitrary loose
allowance is not intended. For $n$ in a block beginning at $u$, flip
$X_u$. That bit does not enter $E$ and is delivered no earlier than
$n$. No earlier flag sees it, since every $m_j$ is a block end.
Hence $L_X(n)\ge n$. Successful flags now give exact equality at $m_j$,
and §1 gives the simultaneous comeager conclusion.

**Long test, separate encoder.** Test zeros from $m_j/2+1$ through
$m_j^2$ instead. The same uniform deadline holds because the flags
may always be discarded. Success gives $L_X(m_j^2)=m_j$ exactly.
Flip the first bit of the block ending at $m_j$ for the lower bound,
since earlier long tests end before $m_j/2$. The same witness gives
$L_X(m_j)=m_j$ there too. Thus on a comeager set the liminf is now
$-\infty$, with infinite limsup. This requires unrestricted lookahead.

## Fair input

For a fixed continuous encoder and fair independent input, at most
$2^m$ output words of length $m$ can isolate a prefix of length $n$.
Each successful fiber lies in a single such cylinder of mass $2^{-n}$.
Thus $\Pr(L_X(n)\le m)\le\min(1,2^{m-n})$, including $m=0$.
For a nonmeasurable selector this argument gives the same outer bound.
Consequently $r_X(n)>-d_n$ eventually almost surely whenever
$\sum_n2^{-d_n}<\infty$ for nonnegative integers $d_n$ (negative
deadlines are impossible). For example take $d_n=2\lceil\log_2(n+1)\rceil$.
In particular $\liminf L_X(n)/n\ge1$ almost surely, with limit one
under a sublinear uniform allowance. The bound alone says nothing at
$m=n$. It also makes the long-test savings at $m_j^2$ summably rare.

For **both** flag lengths in the delayed-bit construction there is a
stronger statement. With probability one every sufficiently late
tested interval contains at least two ones, since for length $d$ the
exception has probability $(d+1)2^{-d}$ and the lengths grow at least
geometrically. Thus flipping any sufficiently late removed bit leaves
every flag unchanged. For every large $n$ its block's removed bit then
witnesses $L_X(n)$ at least the final position of its block end, hence
$r_X(n)\ge\#\{j:m_j\le n\}\to\infty$. The same divergence holds in §1.
Almost surely each late block there has at least two ones by the same
estimate. Flipping its first bit changes nothing before the first
payload square, giving $r_X(n)\ge2\sqrt{n_j}+1$ throughout that block.
These almost-sure statements concern the specified encoders. The
category conclusions can hold on null sets.

## 3. One more forced parity per public batch

Use the **greedy menu** of [GF-658](../../../phase92/Rates/README.md)
with the continuing cut of [GF-653](../../../phase91/Collatz/Edits/README.md).
GF-653's earlier weight and rank fields depend on the realized mask.
They would not give the public lengths used here. Keep public $P\ge0$,
$c,m$ integers with $m$ odd. Copy $s_0=\max(1,P)$ ordinary source
letters and start with zero debt. For ordinary bit $x$ at cut $(C,U)$,
initially $(c,m)$, emit parity $e=(C+Ux)\bmod2$ and update to

~~~math
 ((3^e(C+Ux)+e)/2,\ 3^eU).
~~~

The slope stays odd, so inversion and forcing use $x=e\oplus(C\bmod2)$.
Advance even on forced sites. Thus this is a single
continuing shortcut Collatz record on the **edited** ordinary row.

At a start after $s$ sites, denote the debt length by $r$ locally.
With binary logarithms take

~~~math
 l=\lfloor\log(s+2)\rfloor,\quad k=\lfloor\log\log(s+4)\rfloor,\quad
 w=\max(1,\lceil\log k\rceil),\quad M=\min(s,\lceil sw^2/l\rceil).
~~~

Take the highest certified level $j\ge2$ with $j^2\le L=l\le M$
using the GF-658 greedy menu of $K\le k$ masks, or the copying
singleton at $L=1$ if none succeeds. On each full $L$-tile of the $M$
data sites use the first passing mask at the **actual** entering cut.
Copy the fragment. The menu covers every source and residue pair
with odd slope. Thus the changed past requires fresh choices, and
reusing the old realized masks would be unjustified. Put
$b=\lceil\log K\rceil$ and $\Delta=\lfloor M/L\rfloor b$.

Force parity fields in the following order.

1. Send all zero-based mask indices chronologically in $b$ bits each,
   most significant first. For $K=1$ there are no index bits.
2. Send the $r$ preceding header originals chronologically, even when
   their values were already implied. Initially this list is empty.
3. Read the original under the last site and send one iff **all**
   originals under this entire current header, including this site,
   are zero. Save the entire tuple regardless of the answer.

The new public quantities are exactly

~~~math
 r'=r+\Delta+1,\qquad s'=s+M+r'.
~~~

In particular the first header always exists. When $r=\Delta=0$ its
one parity is the complement of its original. A zero flag then fixes
the original as one. With length at least two a zero flag leaves
every nonzero tuple possible.

**Decoding.** Invert every parity, initially committing startup bits
as available. Maintain a base prefix through $s-r$, with possibly
known debt stored separately. Read the ordinary data, parse indices
(reject complete values at least $K$), read the $r$ parity bits and
check against the preceding flag when present. A completed retransmission
must be all zero iff that flag was one. Append the old originals once,
then the ordinary data xor their indicated masks and the unchanged
fragment. This determines through $s+M=s'-r'$ even **before** the last
flag. At the flag store the new debt length and test result. Expose the
whole prefix through $s'$ immediately on one, also on zero when $r'=1$.
Otherwise leave it pending. Partial fields can wait. Keeping the base
prefix separate prevents duplicated originals. A decoder may also
release old originals as their fields arrive. These checks detect
some corruptions only.

At a successful flag $L_X(s')=s'$ since changing the last original
leaves the preceding output unchanged. This holds also at a singleton
failure. For longer failures full recovery there is impossible since
two distinct nonzero tuples have the same flag and previous record.
The public headers are disjoint and unbounded in position. Their zero
events therefore give exact equality infinitely often on a comeager
set with infinite limsup by §1. We make no global causality inference
inside lookahead tiles. Under fair input, almost surely all late
headers contain at least two ones since the lengths increase by at
least one each time. The lower witnesses below then work on that
individual input as well, giving almost sure divergence.

### Exact worst-case cuts

A subscript $+$ denotes the next batch, so $s_+=s'$.
At startup $L(n)=n$ by the cut bijection. For every batch with
$r\ge2$ the following identities hold, including endpoints.

~~~math
 \begin{aligned}
 L(s+t)&=s+M+\Delta+r=s'-1 &&(1\le t\le M),\\
 L(s+M+u)&=s'+M_++\Delta_++u &&(1\le u\le r').
 \end{aligned}
~~~

The first upper bound follows from the pre-flag decoder. For the
second read through the first $u$ old originals in the next header.
For the first lower bound take a preceding nonzero header with a one
away from its last site and toggle its last original. Its flag stays
zero. Hold everything else fixed. Neither the cut nor any tile choice
changes up to that original's retransmission at $s'-1$. For the
second toggle original $u$ of the current header with another one
fixed elsewhere in it. The same argument works until the indicated
retransmission. This second identity already holds for $r'\ge2$.
When $r'=1$ the header cut has $L(s')=s'$ instead. The data upper
bound remains valid at $r=0,1$ and need not be sharp. For any desired
exceptional data cut the exact finite rule is one plus the maximum
common parity prefix length over unequal first $n$ source prefixes
extended in every way through $s+M$. Compare through $s'-1$ only.
No later original is used there. Thus even the two possible initial
exceptions require no infinite search.

### Cost and sparsity

Since $\Delta\le Mw/l$ on certified batches and zero otherwise,
$\Delta\le M$ (distinct masks). Always $r<s$, $M\le s$, $s'\le4s$.
For large $s$, $M\ge s/l\ge l$, so $\Delta+1\le2Mw/l$.
At a start $s$ sum only previous **increments** $\Delta+1$. Starts
below $\sqrt s$ end by $4\sqrt s$. Later starts have log parameter
at least $l/3$ and width at most $w$. Their disjoint data have total
length at most $s$. Thus eventually

~~~math
 r\le4\sqrt s+6sw/l,\qquad
 \frac{r'}M\le\frac{4l}{w^2\sqrt s}+\frac6w+\frac{2w}l=o(1).
~~~

A partial or full header is charged to its completed data. Fragments
cost at most $l=o(M)$ each, and one interrupted tile costs
$O(\log N)$ through $N$. For fixed width $d$ and level $j\ge d$,
all sufficiently late full tiles meet at least level $j$ by GF-658.
They cost at most $N/j$ edits and $N/j$ in each internal signed sum
for parity frequencies and for joint frequencies minus $2^{-d}$
times the observed ordinary marginal. Seams cost at most
$(d-1)N/j^2$ more. Replacing edited by original left words costs at
most $d$ per edit. Letting $j$ grow proves density-zero edits,
normal parity and the same two joint laws as GF-658. All thresholds
can be obtained as there, with the extra $1/M\le l/s$ absorbed above.
The current tile alone reads ahead by at most $\lfloor\log(N+2)\rfloor$
sites. The extra Boolean test and saving one more original cost linear
total work over visited sites. Public menu generation and true cuts
retain polynomial prefix time, with at most $16n$ sites needed after
startup by two batch bounds.

Write $f(n)=n(1+\log_2\log_2\log_2 n)^2/\log_2 n$ for large $n$.
Then $M=\Theta(f(s))$, $s'/s\to1$ and the exact formulas give
$r(n)=O(f(n))$ throughout. At **every** late header cut the overhead
is $r'+M_++\Delta_+=\Theta(f(n))$. At data end it is
$r+\Delta=o(M)$, so a pointwise two-sided order throughout would be
false. The running maximum is $\Theta(f(n))$ since successive header
ends have ratio tending to one and $f$ is eventually increasing.
These formulas belong to the flag variant alone. They concern symbolic
records and imply no dynamical conjecture.

## Replay

**Finite certificate.** In this directory run both commands and
compare each stdout byte stream with [expected.txt](expected.txt).

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

The [standalone verifier](verify.py) implements the original GF-658
greedy header and the flag variant on complete batches. Its decoder
commits whole batches plus any already known suffix and accepts partial
cuts. The independent oracle iterates the whole signed integer, tries
both possible ordinary bits for forcing, checks absent partners too,
and uses independently specified batch lengths. It reconstructs the
four-bit greedy menu from all 2,048 triples. The unprotected exhaustive
runs include empty original headers, singleton flags and repeated debt.
The protected runs fix 14 bits and vary the next 11, exercising real
mask choices, fragments and different subsequent states. The replay
computes isolating lengths by grouping output prefixes, tests both
flag values, compares every decoder cut and checks a spare index in
a separate three-mask fixture. Its legal substitution illustrates the
limit of syntax checks.

The square check varies the first four bits against an arbitrary
finite background. The allowance check uses the exact infinite tail
of the cap at complete dyadic groups and sweeps every cut through
262,144. A separate 12-bit permutation with lookahead tests the two
flag lengths on small blocks. These finite models exercise the
information constraints. Normality, the infinite tree and the category
and probability conclusions rely on the proofs above.
