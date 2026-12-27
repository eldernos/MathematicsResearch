# Carrying one index through a batch of continuing parity edits

**Paper proof.** For public integers $P\ge0,c,m$ with $m$ odd, there
is a deterministic polynomial prefix time encoder on **all** binary
streams $A$. It produces an ordinary row $B$ agreeing before site $P$
and a continuing parity row $E$. The first $n$ **original** bits are
uniformly recoverable from

~~~math
 n+O(\sqrt n\log_2(n+2))
~~~

parities. This bounds $L(n)=\sup_A L_A(n)$ where $L_A(n)$ is the
shortest parity prefix isolating $A_{<n}$ among all sources. The bound
is $o(n/\log n)$ and $O(n^\eta)$ for every fixed $\eta>1/2$.
Forward lookahead is $O(\log(n+2))$ source bits. Both directions use
$O(n(n+a))$ bit operations and $O(n+a)$ working bits for a prefix of
length $n$, where $a$ is the bit length of $2+P+|c|+|m|$.
These are upper bounds for the specified implementation, excluding
the cost of producing source bits.

For fixed equal-width binary words $u,v$ of length $\ell$ and
$D=A,B$, count overlapping windows wholly inside the prefix and
divide by $n-\ell+1$. Then

~~~math
 d_H(A_{<n},B_{<n})=o(n),\qquad
 f_n(E;v)\to 2^{-\ell},\qquad
 f_n(D,E;u,v)-2^{-\ell}f_n(D;u)\to0 .
~~~

The rates have computable moduli uniform in $A,c,m$ for fixed $P$.
There is no hypothesis on source frequencies. This improves the
polynomial time row of [GF-658](../../../phase92/Rates/README.md).
The main change is to match a tile and its incoming index to an
edited tile and an outgoing index. The decoder can compute the
**number** of possible indices from the edited row alone. It recovers
the indices backwards from one field per batch.

## Local mechanics

Sites start at zero. From $(C,U)=(c,m)$ use, on every ordinary bit $b$,

~~~math
 e=(C+Ub)\bmod2,\quad
 (C',U')=((3^e(C+Ub)+e)/2,3^eU).
~~~

As in [GF-653](../../../phase91/Collatz/Edits/README.md), substituting
$b+2z$ for the remaining tail in $C+U(b+2z)$ proves by induction
that $E_i=e$ is the parity at shortcut Collatz step $i$ on
$c+m\sum_{t<n}2^tB_t$ for every $n>i$. The even step divides by two,
the odd step sends $y$ to $(3y+1)/2$. For forcing or inversion use
$b=e\ {\rm xor}\ (C\bmod2)$. Advance full signed integers through
all sites including headers. A trial of length $L$ needs just the
two residues modulo $2^L$ since each step loses at most one bit of
precision and the slope remains odd.

At a fixed incoming cut, for $2\le j\le L$ call an ordinary tile
$y$ good if its parity tile and the pair pass the two frequency
tests above with $D=y$, error at most $1/j$ at every width
$1\le h\le j$ and every word or pair. With $Q=2^h,z=L-h+1$ this is

~~~math
 j|Q n_v-z|\le Qz,\qquad j|Q n_{uv}-n_u|\le Qz .
~~~

Goodness depends only on $y$ and the cut. Separately, every allowed
edge $x\to y$ from an original tile must have Hamming distance at most
$\lfloor L/j\rfloor$, even when $y$ is bad.

### A finite matching

Suppose the incoming index has $K\ge1$ possible slots, numbered from
zero. Give each original tile $x$ demand $K$. Give each edited tile
$y$ capacity $K_y=K+1$ if good and $K_y=\max(0,K-j)$ if bad.

Find an integral flow on allowed edges meeting all demands, with
column sums at most the capacities. For a fixed flow partition the
$K$ input slots at $x$ into consecutive intervals of lengths
$f_{xy}$ ordered by $y$. At $y$ pack intervals of the same lengths
ordered by $x$ starting from slot zero, leaving any spare capacity
unused. Match equal offsets. This injects $(x,k)$ into $(y,k')$
with $0\le k'<K_y$ and gives an exact inverse on its image.
The effective mask is $x$ XOR $y$. No individual mask index is sent.

Use chronological lexicographic order. Begin with zero flow. Repeatedly
find a shortest residual path from an unsatisfied row to an unsaturated
column, breaking ties by breadth first discovery with all unsatisfied
rows seeded in order, neighbors in order. Forward edges are unrestricted
on allowed pairs, reverse edges require positive flow. Augment by one.
If no path exists before completion, the reachable rows have all
neighbors saturated and these columns receive flow only from reachable
rows. Thus their total capacity is strictly below the rows' total
demand. This proves the failure certificate as well as sufficiency
of any feasible fractional routing for this integral algorithm.

At each tile try levels from $L$ down to two and take the first
successful flow. This choice uses only $K,L$ and the cut. If none
succeeds use level zero, copy $x$, keep the index unchanged and set
$K_y=K$ for all $y$. In either case advance with $K\gets K_y$ and
the actual index $k'$. Because the matching is injective, no zero
capacity can be reached. All tiles use the actual entering state.
For example on input 000 at length three, level two, the masks
000 and 001 respectively fail and pass at $(0,1)$, and pass and
fail at $(4,1)$, as in [the earlier tree](../../../phase92/Rates/Trees.md).
Reusing either mask for both tests fails. The public matching is
recomputed even when the previous index is reused.

### Why levels grow uniformly

Fix $j\ge2$. The [GF-658 concentration lemma](../../../phase92/Rates/Concentration.md)
gives explicit integers $M_0(j),C_j$. At every $L\ge M_0(j)$, under
independent flips of probability $1/(2j)$ on **any** $x$ at **any**
fixed incoming cut, failure of goodness or the weight restriction
has probability at most $p=\exp(-L/C_j)$. Take also
$L\ge 2(j+1)C_j$, so $p\le 1/(2(j+1))$. Condition the mask law
on the weight restriction. This event is independent of the choice
of $x$ in the sense that the same set of masks is retained for every
row. Its XOR transition matrix $W$ has row and column sums one,
being a mixture of permutations. In each row the conditional
probability of a bad tile is at most $p/(1-p)\le1/(j+1)$.

Now $W_{xy}K_y$ has column sums $K_y$ and row sums at least

~~~math
 K+1-(j+1)/(j+1)=K .
~~~

Indeed even after clipping at zero a bad tile loses at most $j+1$
relative to a good one. Scaling each row down to $K$ proves fractional
feasibility, hence integral success, simultaneously for every possible
incoming size $K$. This argument uses the random law only to prove
existence. There is no table of uncharged advice or search over source
continuations. In particular the weight test must be enforced on edges
before this argument, since an unknown $x$ cannot enter the decoder's
capacity update.

## Batch transport and all cuts

Copy $s_0=\max(1,P)$ sites, computing parity normally. Initially
$r=0$. At each batch start $s$ the previous header occupies the
last $r$ sites and those originals are owed. Set

~~~math
 l=\lfloor\log_2(s+2)\rfloor,\quad L=\max(1,\lfloor l/16\rfloor),
 \quad t=\lceil\sqrt{s}\rceil,\quad M=tL,\quad
 w=\lceil\log_2(t+1)\rceil .
~~~

Process $t$ tiles of length $L$ with initial $(K,k)=(1,0)$, looking
ahead only through the current tile. After $h$ tiles $1\le K\le h+1$.
Force $w$ **parities** for the final index, most significant bit first
with zero padding, followed by the $r$ owed originals in order.
Save all originals under this header, even agreements. Thus

~~~math
 \Delta=w,\qquad r'=r+w,\qquad s'=s+M+r'.
~~~

The decoder inverts parity forward, records each tile, its incoming
residues and $K$, and computes each next $K_y$ by the same public
rule. It can reject zero capacity. On completion of the field reject
an index outside the final capacity. Walk the tiles backwards using
their recorded entering data, recomputing the matching, rejecting
unused slots. This recovers all original data in reverse tile order
and ends with index zero. No reverse Collatz iteration is involved.

Through a partial tile, partial index or incomplete debt field keep
the previous commitment $A_{<s-r}$. At header completion append the
$r$ transmitted bits, then the recovered data in forward order.
The new commitment is $A_{<s+M}=A_{<s'-r'}$. This proves recovery
inductively, including an empty old debt. Before startup ends commit
each available original. For $s<n\le s+M$ use end $s'$ and for
$s+M<n\le s'$ use the next end $s''$. This bounds isolation even
when two competitors follow different index paths. Legal substitutions
can go undetected.

### A batch spending two slots

In the short replay with $(P,c,m)=(2,-7,-3)$, take four tiles of
length three after protected bits 00. Their parities follow the
startup parities 10. The matching chooses level two throughout.

| Site | Incoming cut | Original | Edited | Parity | Outgoing capacity | Index |
| ---: | --- | --- | --- | --- | ---: | ---: |
| 2 | (−5, −9) | 010 | 010 | 101 | 2 | 0 |
| 5 | (−25, −81) | 100 | 100 | 011 | 3 | 0 |
| 8 | (−118, −729) | 010 | 010 | 000 | 1 | 0 |
| 11 | (−197, −729) | 011 | 010 | 101 | 2 | 1 |

The third tile fails the width-two parity test. It spends two slots
earned by the first two tiles. The final parity field 001 distinguishes
the last original 011 from a competing preimage of 010. At length
16 only the two protected bits have been committed. At length 17 the
decoder commits 14 bits. All three originals 010 underneath that
field are owed until the next end at length 35.

## Separate costs and limits

* **Index and backlog.** A batch of $t$ adaptive choices costs $w$
  new bits. We have $L\le\sqrt{s}$ (for $l\ge16$ use
  $l/16\le 2^{(l-1)/2}$ and $s\ge2^{l-1}$), $M\le2s$,
  $w\le t\le M$, $w\le l+2\le34L$. Induction gives $r<s$ and
  $s'\le6s$. Thus
  $\sqrt{s'}-\sqrt s\ge M/((1+\sqrt6)\sqrt s)\ge L/4$.
  Summing **increments** yields $r'\le136\sqrt{s'}$.
  Consequently $r'/M\le 408/L$ and $s'-s=O(\sqrt{s}\log(s+2))$.
  The two-end rule proves the claimed deadline without first
  assuming sparse headers.
* **Edits and tests.** Every good positive-level step raises $K$
  by one, every bad step lowers it by its level (otherwise its
  capacity would be zero), and level zero leaves it unchanged.
  Hence the sum of $j+1$ over bad steps is at most $t$ even in
  a partial batch. Once all levels are at least $J\ge\max(2,\ell)$,
  bad tiles cost at most $M/(J+1)$ sites per batch, edits at most
  $M/J$, internal good signed sums at most $M/J$ and seam starts
  at most $(\ell-1)M/L$. Here the signed summands are
  $\mathbf1_{E=v}-2^{-\ell}$ and its product with
  $\mathbf1_{B=u}$. Any partial header is bounded by $408M/L$,
  charged to its completed data. One interrupted batch costs at
  most $O(\sqrt n\log(n+2))$ even if discarded entirely.
  Replacing $B$ by $A$ changes the joint signed sum by at most
  $\ell$ times the edit count. Dividing by the appropriate
  denominators proves the limits. For an effective modulus take
  $J$ large, require $L\ge\max(J,M_0(J),2(J+1)C_J)$ and make
  $(408+\ell)/L$ small. Dilute the first six times this start
  threshold (including startup), the last batch and the factor
  $n/(n-\ell+1)$. For the last batch use
  $(2\log_2(n+2)+410)/\sqrt n$ as a relative bound, majorized
  on $2^d\le n<2^{d+1}$ by $(2d+414)2^{-d/2}$.
* **Precision and work.** The true $|U_i|\le |m|3^i$ and
  $|C_i|\le(|c|+2|m|)3^i$ follow by induction. Allow $O(n+a)$
  bits and work per true step, for both encoding and decoding.
  Store only the two $L$-bit residues per trial cut. All other
  batch quantities have $O(l+1)$-bit entries. With $V=2^L$,
  goodness tests by direct window scans even over absent pairs
  cost at most $O(V^3(l+1)^6)$ per level for all $y$.
  A flow matrix and capacities take $O(V^2(l+1))$ bits.
  There are at most $V(t+1)$ unit augmentations. Even a sequential
  implementation can scan all $O(V^2)$ possible edges and look
  up flow and visited entries by linear scans for each, then
  update a path of length at most $2V$, within
  $O(V^4(l+1)^3)$ bit operations per search. This covers failed
  searches as well by allowing one extra per level. Thus all
  levels cost $O(V^5(t+2)(l+1)^8)$ per tile. Since
  $V\le2(s+2)^{1/16}$ this is $O((s+2)^{13/16}(l+1)^8)=O(s+2)$.
  Each decoder tile needs at most two such computations. Both
  directions need at most $n$ tiles started, plus linear scans
  of batch buffers and elementary integer schedule calculations.
  Storing the tile records, indices, originals and headers fits
  $O(n+a)$ bits even at an interrupted batch, by $s'\le6s$
  and $t(l+1)=O(s)$. This gives the stated bounds on a multitape
  bit machine. Decoding through the specified deadline also has
  those orders in requested source length since two ends cost
  at most $36n$ sites. There is no need to read ahead in parity
  past the supplied prefix. Enormous sufficient thresholds in
  the concentration proof do not enter either algorithm.

This proves a power saving while leaving the best possible polynomial
time exponent open. The proof charges both the newly transmitted field
and every displaced bit. It gives no absolute normality guarantee
for the continuing parity row.

## Finite controls

**Finite certificate.** From this directory run `python -I -B verify.py`
and `python -I -B -O verify.py`. Compare both LF byte streams with
[expected.txt](expected.txt). The [checker](verify.py) exercises
small matchings, the incompatible states, inversion at all cuts,
and invalid fields. Short fixtures override tile and batch sizes
to exercise nontrivial levels. They do not establish any limit.
Cross-model review is not independent human peer review.
