# Reusing alternatives over many scales

**Paper proof.** A deterministic construction with unrestricted finite
lookahead. For general encoders the dyadic summability condition is
sufficient with an additive constant when a computable tail bound is
available. For sparse editors the construction below pays an additional
slowly growing factor. No time bound of polynomial order is asserted.

## Budgets

Use output epochs $[s,2s)$, $s=2^i$. Start sufficiently late, copy
through the start (protecting $P$), and in the sparse version compute
the actual parity even then. For $i\ge2$ put

~~~math
 q=\lfloor\log_2 i\rfloor,\quad p=\lfloor\log_2(q+1)\rfloor,\quad
 a=\lfloor\log_2(p+1)\rfloor,\quad
 h_i=5+q+p+3a,\quad t_i=a+1 .
~~~

Then $\sum_i t_i 2^{-h_i}<1/2$. Group first by $q$ (at most $2^q$
indices), then $p$ (at most $2^p$ values of $q$), then $a$ (at most
$2^a$ values of $p$). The resulting bound is
$2^{-5}\sum_{a\ge0}(a+1)4^{-a}$ with effective tails.

Use $h_-=h_{i-1}$, except zero at startup, and $d=h_i-h_-$.
At the start the source prefix length is $s-h_-$, at the end
$2s-h_i$. A node for one such source prefix has a finite list of
distinct output histories, each of mass $2^{-h_-}$, initially one of
mass one. Extend each history in $2^d$ ways, beginning with a distinct
$d$-bit label in the delivered row. Each proposed history now has
mass $2^{-h_i}$. Each gets its own mask **before** the source extension
is known. We discard at most $t_i$ proposals for any one extension.
Remaining mass is thus at least $1-\sum_i t_i2^{-h_i}>1/2$ at every
node. There are always at most $2^{h_i}$ proposals.

## General normal-only encoder

After the label, xor the next $s-d$ source bits with the assigned
mask. This action has an inverse at every cut given the label and
entering history. Treat the masked word as ordinary input to the
continuing Collatz map with public start $(0,1)$, advancing even through
the label by parity inversion. Draw the masks with
independent flip probability $1/(2j)$. There is no sparse guarantee
because the source is shifted. Test the data for the two word laws
and edit budget of [Concentration](Concentration.md) at the largest
$j\ge2$ with $M_0(j)\le s/2$ and $16 C_j\le t_i$.
If none qualifies keep everything with zero masks. Require $h_i\le s/4$
from startup. Each fixed level eventually qualifies.

For each fixed extension and each proposal the incoming state after
its label is fixed. Failure has probability at most
$\exp(-s/(2C_j))$. The trials for different histories and labels are
independent, even when their incoming states differ. A union over all
extensions and subsets of $t_i$ failing proposals costs at most

~~~math
 2^s\,2^{h_i t_i}\exp(-s t_i/(2C_j))<1
~~~

once $h_i t_i\le s$, which we also require from startup. There is no
union over arbitrary tuples of states. The table is built separately
at each node with those actual states. Choose the first successful
table by finite enumeration in binary order, ordering histories by
their output words. Keep every passing proposal. This gives the stated
mass bound. Given the old source prefix the decoder can reconstruct
**all** its histories from startup, the same table and the index of
the actual history. After reading the label it can therefore undo
each data bit when it arrives. The delay is at most $h_i$ even within
the label, since its first $d$ sites merely add to $h_-$.

For normality we need control inside a dyadic epoch. Apply the following
refinement to the test just given. Test separately on $j$ consecutive
pieces as equal as possible, each with the true incoming state. Choose
the largest $j$ satisfying instead

~~~math
 4j M_0(j)\le s,\qquad 32j C_j\le t_i,\qquad
 4j C_j\lceil\log_2(2j)\rceil\le s .
~~~

Each piece has length at least $s/(2j)$ for these choices. Conditional
failure bounds summed over the pieces give at most
$j\exp(-s/(2j C_j))\le\exp(-s/(4j C_j))$ per proposal.
The same union bound with this exponent is still strict. The largest
interrupted piece is now $o(s)$, the labels occupy $o(s)$ sites and
the internal signed sums cost at most $s/j$, plus at most $j(\ell-1)$
seam starts for fixed width $\ell$. Summing over dyadic epochs gives
uniform normality. This **refined** rule is the general encoder used
in the theorem.

In fact for any nondecreasing nonnegative computable integer deadline
$g(n)$ with effectively summable $\sum_i 2^{-g(2^i)}$ we can take
$h_i=\min(g(2^{i-1}),2q)+O(1)$. The cap adds a summable sequence to
the upper bound on masses. Choose computable increasing thresholds
$I_k\ge k$ after which the capped series (before the additive constant)
has tail at most $2^{-2k}$, $k\ge1$. Start after $I_1$ and set
$t_i=\max\{k:I_k\le i\}$. The weighted tails are effective by summing
the indicators of these thresholds, and adding three bits suffices.
The size conditions follow eventually from $t_i\le i$. The source
index being recovered exceeds $s-h_-\ge s/2$. Thus the overhead at
**every** index is at most $g(n)+O(1)$. Without effectivity the same
argument with existential thresholds gives a continuous encoder.
The concrete budget above needs no supplied series oracle.

## Sparse parity editor

Use the concrete budgets. Let $w_i=a+4$, $T=w_i h_i$. Take startup
late enough that $2T\le s$ as well. Split the epoch into
$\lfloor s/T\rfloor$ chunks as equal as possible, each length between
$T$ and $2T$, placing the longer ones first. At the beginning of the
first chunk force the $d$ label parities. In **every** chunk reserve
the last $h_i$ parities. All intervening data sites use the same-index
source bit xor the assigned mask bit. The trailing parities carry, in
order, the original bits owed at entry to the chunk, followed in the
first chunk only by the originals underneath the label. The first
debt has length $h_-$, subsequent debts have length $h_i$. In each
case the new debt is precisely the original suffix of length $h_i$.
Thus each epoch uses exactly the stipulated source extension and
leaves the stated suffix. Every forced site uses the true parity
inverse and advances that same state.

Here the mask is drawn independently over all data sites of one
proposal. For a fixed extension the forced parities are predetermined.
Test each chunk's data separately with level $j$. Call a chunk bad
if any test or its weight budget fails. Instead of requiring zero bad
chunks, reject a proposal if at least a fraction $1/j$ are bad.
For $k=\lfloor s/T\rfloor$, each data length is at least $T/2$.
Choose the largest $j\ge2$ satisfying

~~~math
 2 M_0(j)\le T,\qquad 4j C_j\le T,\qquad 64j C_j\le t_i .
~~~

Use the same level-zero convention. These levels tend to infinity.
At each chunk, conditional on previous masks in that proposal, failure
costs at most $\exp(-T/(2C_j))$. By iterated conditioning for each
specified subset and a union over subsets, rejection costs at most

~~~math
 2^k\exp(-k T/(2j C_j))
 \le \exp(-kT/(4j C_j))\le\exp(-s/(8j C_j)).
~~~

Independence across proposals gives the same strict table union bound
with this last exponent. This handles the dependence of the entering
state on earlier choices. In particular a common mask at every state
along a run has never been assumed to work. Even two singleton tests
can conflict. At level two and length three, input 000 at state
$(0,1)$ fails with zero mask, while mask 001 passes. At state $(4,1)$
the zero mask gives parity 001 and passes, while mask 001 gives 000
and fails. A repeated choice from just these two masks cannot meet
both prescribed tests.

For any cut in the epoch, bad chunks cost at most $2s/j$ sites.
Forced sites cost at most $s/w_i+h_i$ even including partial headers.
Charge one interrupted chunk at most $2T$, good data at most $s/j$
for edits or internal signed sums, and at most $(\ell-1)k$ further
starts for seams at ends of good data. Each error is $o(s)$, uniformly.
Dyadic summation proves sparse editing and both word laws for the
ordinary row and parity. Replacing the ordinary row by the original
source in the left marginal and pair costs at most $\ell$ starts per
edit in the signed sum. A modulus follows by making each displayed
ratio small for all late epochs and diluting the earlier finite prefix.
For example require a fixed large level via the three increasing
thresholds, and use $h_i,w_i=O(i)$ against $2^i$ for the interrupted
chunk. All startup inequalities involving these budgets follow for
$i\ge32$ from $h_i\le 10i$, $w_i\le 5i$, $t_i\le 2i$ and
$100 i^2\le 2^i$.

Invert all parities and reconstruct the table as before. An entire
chunk suffices to append the old originals, label originals if any,
and unmasked data. Thus delay at a cut is at most $2T+h_i$ (take the
chunk containing the first still needed bit in **source consumption**
order). This is $O(\log\log n\cdot(1+\log\log\log\log n))$.
Any nondecreasing computable unbounded integer $w_i\ge4$ capped by
$5i$ works in its place. This proves in particular $O(\log n)$.
The argument does not give bounded $w_i$ since charging the forced
sites then leaves a positive fraction.

## Selecting one actual path

Positive mass at each level alone would leave a continuity problem.
Here losses are **absolute**, with a known summable tail. Fix successive
epoch cuts one at a time. Initially the root has mass one. Suppose at
some inspected depth the surviving descendants of the already fixed
prefix have mass at least $b_*>0$, with total possible later loss less
than $b_*/2$ (initially true). For the next epoch to be fixed, say $i$,
inspect to a depth at least $i$ and at least the previous inspected
depth where the remaining loss bound is below
$b_*2^{-h_i}/4$. At least $b_*/2$ descendants by mass still extend the
old choice. Group these by their history at epoch end $i$, at most
$2^{h_i}$ groups. Fix a largest group, breaking ties lexicographically,
and use $b_*2^{-h_i}/2$ as the next lower bound. Later decisions
always extend this one. Use the first depth satisfying the fixed tail
test, so the process is deterministic. Histories at every finite node
are computable by building the tables **only along the input prefixes**
and retaining even alternatives outside the selected group for table
construction. This proves finite use and continuity, with computable
use for the effective budgets. To fix through epoch $i$ one may read
through $2^{I+1}-h_I$ at inspected epoch $I$. This can be enormous.
The decoder needs no selection search, just the public tables.
A table at epoch $i$ may enumerate $2^{s2^{h_i}}$ assignments,
testing at most $2^s$ extensions with $2^{h_i}$ proposals each and
polynomial work per proposal for fixed parameters. The tables,
future inspection and repetition of displaced originals are charged
separately. Neither finite selection nor small decoding overhead
implies small encoder lookahead.
