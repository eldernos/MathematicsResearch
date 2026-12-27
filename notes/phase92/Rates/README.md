# Phase 92 A2 · Decoding a normal record at every cut

**Paper proof.** For every infinite binary source $A$, the following
deterministic encoders deliver a binary normal stream $E$. All deadlines
are **uniform in the source**. If $L(n)$ is the least length of output
that distinguishes unequal source prefixes of length $n$, the entries
bound $L(n)-n$ from above, hence also individual isolating overhead.
They do not assert minimality. Write $\lambda_k$ here for $k$ iterations
of the binary logarithm at sufficiently large arguments.

| Class | All-input overhead at source length n | Method |
| --- | --- | --- |
| General continuous | $g(n)+O(1)$ for any nonnegative nondecreasing integer $g$ with $\sum_i2^{-g(2^i)}<\infty$ | [Finite histories and selection](Trees.md) |
| Computable | Same for computable $g$ with effective series tails, in particular $\lambda_2(n)+\lambda_3(n)+3\lambda_4(n)+O(1)$ | [Explicit budgets](Trees.md) |
| Sparse deterministic continuing parity editor | $O(\lambda_2(n)(1+\lambda_4(n)))$, with the second factor replaceable by arbitrarily slow computable unbounded nondecreasing growth | [Chunk headers within the tree](Trees.md) |
| Polynomial prefix time sparse continuing parity editor | $O(n(1+\lambda_3(n))^2/\lambda_1(n))$, input lookahead $O(\lambda_1(n))$ | Greedy certified menus below |

In the last two rows $P\ge0,c,m$ are public integers with $m$ odd,
$B_{<P}=A_{<P}$ and $d_H(A_{<n},B_{<n})=o(n)$. The **original**
$A$ is recovered from $E$ with these parameters alone. For either
$D=A,B$ and any fixed same-width words $u,v$ of length $\ell$,
with overlapping counts divided by $n-\ell+1$,

~~~math
 f_n(E;v)\to 2^{-\ell},\qquad
 f_n(D,E;u,v)-2^{-\ell}f_n(D;u)\to0 .
~~~

All explicit schedules give computable uniform convergence for fixed
$P$, even over the initial states. Source frequencies need not converge.
The two tree rules have unrestricted finite lookahead. The last row
uses a different algorithm. The [quantitative lemma](Concentration.md)
gives a closed-form sufficient tile length and menu size for both
arguments. These are paper results, with [finite controls](verify.py)
below. Internal or cross-model review is not independent human peer review.

## Cut, tests and menus

From here on $\log$ is binary and subscripts on $\log_2$ mean the
ordinary base two. At each site with actual cut $(C,U)$ starting at
$(c,m)$, put $b=B_i$, $e=(C+Ub)\bmod 2$ and update

~~~math
 C'=(3^e(C+Ub)+e)/2,\qquad U'=3^eU .
~~~

Then $E_i=e$ is the parity of the $i$-th shortcut Collatz iterate
of $c+m\sum_{t<n}2^tB_t$ for every $n>i$. Inversion or forcing uses
$b=e\mathbin{\rm xor}(C\bmod2)$. For a length $L$ trial it suffices
to reduce both incoming entries modulo $2^L$. Advance full integers
on every chosen bit, including headers. See the
[finite lift](../../../NormalityChecker/Phase91CollatzCut.lean)
and [GF-653](../../phase91/Collatz/Edits/README.md).

At level $j\ge2$ a mask must have weight at most $\lfloor L/j\rfloor$.
On the masked ordinary word and its true parity, require both displayed
frequency errors for $D=B$ to be at most $1/j$ for **every** width
through $j$ and every pair of words. For width $a$, $Q=2^a$ and
$z=L-a+1$, check $j|Qn_v-z|\le Qz$ and
$j|Qn_{uv}-n_u|\le Qz$. Absent words and partners count too.

Certify a menu by requiring at least one successful mask for every
source and both residues with odd slope, $2^{3L-1}$ triples. The
[finite bound](Concentration.md) supplies constants $C_j,K_j=4C_j$
and $M_0(j)$ so for every $L\ge M_0(j)$ each triple fails under a
random mask with probability at most $e^{-L/C_j}$. The law is common
to all triples. Exhaustion over $K_j$ masks works by the union bound.

**Greedy improvement.** Start with all triples uncovered. At every
step maximize the number newly covered, breaking ties by chronological
binary order. The average remaining count under one random mask is
at most $e^{-L/C_j}$ times the current count. Thus $K_j$ greedy steps
suffice as well. Masks above budget can be omitted, as they cover
nothing. Stop early on complete coverage. This avoids exponentiating
the menu size. Both searches are public and independent of the actual
input and state. A certificate is used only at its exact length.

## Two polynomial schedules

Copy $s_0=\max(1,P)$ sites. At each batch start $s$ put

~~~math
 l=\lfloor\log(s+2)\rfloor,\quad k=\lfloor\log\log(s+4)\rfloor,\quad
 w=\max(1,\lceil\log k\rceil),\quad
 M=\min(s,\lceil s F/l\rceil).
~~~

* **Greedy (default)** takes $F=w^2$, $L=l$ and at most $k$ masks.
* **Exhaustive fallback** takes $F=(k+4)^2$. Try $K=1,\ldots,k$
  with $L=\lfloor l/(K+4)\rfloor$, enumerating ordered menus of
  $K$ masks (repetitions allowed) at the corresponding length.

Try levels $l,\ldots,2$ outermost, requiring $j^2\le L\le M$.
Take the first success. In default mode use the actual greedy menu
size as $K$. With no success use a singleton zero mask of length one,
level zero. These specifications are [implemented](codecs.py).
In either variant $M\le s$, $M\ge s/l$ and $M=o(s)$.
Every fixed $j$ eventually succeeds or is surpassed. It suffices to
have $k\ge K_j$, $s\ge l^2$ and
$l\ge(K_j+4)\max(j^2,M_0(j))$. Thus even the fallback has a computable
level threshold independent of $P,c,m,A$.

For the fallback the exhaustive work per $(j,K)$ includes at most
$2^{KL}2^{3L}K$ mask tests times polynomial factors in $l$.
Since $2^{(K+4)L}\le s+2$, this is bounded by a fixed polynomial.
The greedy rule can stream over $2^L$ masks against $2^{3L}$ triples,
retesting at most $k$ earlier masks per triple, for at most $k$ rounds.
The observed-count test in GF-653 costs $O(l^5)$ bit operations even
with linear dictionary scans. This gives a fixed work cap, for example
$O((s+2)^4(l+1)^{10})$ per batch for either paper search. No unbounded
background computation or uncharged list generation is needed.

## Exact header recursion

At entry the last $r$ original bits are owed, initially zero. Partition
the $M$ data sites into $\lfloor M/L\rfloor$ full tiles and a fragment.
Use the first passing menu index at each actual cut, copying the
fragment. With $b=\lceil\log K\rceil$ (zero at $K=1$), force **parity**
fields for the chronological indices, each padded to $b$ bits, most
significant first. Append the $r$ original bits owed at entry. Save all
originals under this header. The exact recurrence is

~~~math
 \Delta=\lfloor M/L\rfloor b,\qquad
 r'=r+\Delta,\qquad s'=s+M+r'.
~~~

All sizes are fixed before the source batch is read. The decoder
inverts all parities, recomputes the public menu, and rejects a
completed index $\ge K$ immediately. Partial fields wait. At batch
completion append the $r$ transmitted originals followed by the
ordinary data xor the indicated masks, leaving the fragment alone.
This takes the committed prefix from $s-r$ to $s+M=s'-r'$.
The rule includes empty headers. It provides no corruption detection
for syntactically valid substitutions.

Thus after startup the first end $s'$ with $s+M\ge n$ suffices.
In particular for $s<n\le s+M$ use $s'$, and for $s+M<n\le s'$
use the following end $s''$. The decoder commits the preceding
prefix throughout a partial header. This covers an original bit
overwritten by an identical bit as well.

## Backlog, partial cuts and effective rates

Since $K\le k$, and for certified lengths $K\le 2^L$ in greedy mode
(no repeated masks before success), we have $\Delta\le M$ there.
In exhaustive mode the first success for a given level could in
principle contain repeats because lengths change. Still $L\ge w$
whenever a nontrivial menu is used. For $l\ge64$, $k\le1+\log l$ and
$(k+4)w\le l$ (on $2^d\le l<2^{d+1}$ use
$(d+5)\lceil\log(d+1)\rceil\le2^d$ for $d\ge6$). For $l<64$,
$k\le6$, so $w\le3$. Thus $\Delta\le M$ always.

In particular $r<s$ by the recurrence and $s'\le4s$. Write $V=w$
in the greedy case and $V=(k+4)w$ in the fallback. For large $s$,
$\Delta\le2MV/l$ by the floor bound. The old weight rank could cost
about $M H_2(1/j)$ bits at fixed level $j$, while here the guaranteed
index cost per site tends effectively to zero even without a rate on
the winning level.

At a start $s$, $r$ is exactly the sum of **increments**, not total
header lengths. Earlier batches starting below $\sqrt s$ end by
$4\sqrt s$ and contribute at most that much. Later ones have logarithm
parameter at least $l/3$ and $V$ no larger than its current value.
Disjoint data lengths sum to at most $s$. Hence eventually

~~~math
 r\le4\sqrt s+6sV/l,\qquad
 \frac{r'}M\le4l/(F\sqrt s)+6V/F+2V/l .
~~~

This proves $r=O(sV/l)$ before using any header density assertion.
In both schedules $V/F\to0$. Each partial or full header can therefore
be charged to the completed data before it, with vanishing ratio.
The same holds for fragments of length at most $l$.
Every interrupted tile costs at most $\log(n+2)$ sites. On completed
late tiles at level at least $j\ge\ell$, internal signed sums and edits
cost at most $n/j$ each and seam starts at most $(\ell-1)n/j^2$.
The replacement by $A$ costs at most $\ell$ times the edit count.
This proves all limits. Since $s'-s=O(sF/l)$, two consecutive ends
give $n+O(nF(n)/l(n))$ at every cutoff. One can also use the simpler
announced bound $n+O(n/\log^\beta(n+2))$ for any fixed $0<\beta<1$.
Indeed replacing $M$ in either schedule by
$\lceil s/l^\beta\rceil$ leaves the backlog proof unchanged and gives
$r'/M=O(V/l^{1-\beta})+o(1)$. For rational $\beta$ this uses exact
integer powers and comparisons. By contrast the old square-root
rule with this backlog estimate only gives
$M=O(s\sqrt{V/l})$.

For explicit computable moduli first choose $j$ so the tile and seam
bounds including the factor $1+\ell$ fit the desired tolerance.
Apply the level threshold above. To make all other late ratios small,
group by $2^d\le l<2^{d+1}$, so $d\le k\le d+1$.
Use $1/w$ or $\lceil\log(d+1)\rceil/(d+4)$ for $V/F$ (in the first
use $w\ge\lceil\log d\rceil$), and bound the other polynomial
numerators in $d$ against $2^d$ or $2^{(2^d-1)/2}$. For the ceiling
ratio one may use $(2+\sqrt d)/(d+4)$ for $d\ge16$. These explicit
majorants decrease eventually by elementary comparison, as does
$l^2/s$ for fragments using dyadic bounds. Increase the threshold
until the charged errors fit, then dilute all earlier batches (at most
four times the threshold including startup), the interrupted tile and
the denominator correction $n/(n-\ell+1)$. This procedure also applies
to relative deadline excess. It uses the explicit lemma, independently
of the finite decisions at visited lengths.

## Implementation and replay

For $n$ output bits let $D$ count the parameter bits plus $n+1$.
True states have $O(D)$ bits by $|U_i|\le|m|3^i$ and
$|C_i|\le(|c|+2|m|)3^i$. Updates cost $O(nD)$ in total. Only the
current tile reads ahead, at most $\lfloor\log(n+2)\rfloor$ extra
source bits. A paper implementation can stream the menu search with
polynomial in $\log(n+2)$ temporary space plus $O(D)$ bits for rows,
states and headers. The decoder also generates menus. There is no
external list of partners in this theorem. For the optional
[Phase 91 list convention](../../phase91/Transducers/Editing.md)
one transition per site costs $n$ simulated transitions, or
$O(n^2)$ with sequential scans, before replaying any admitted states.
A simultaneous menu theorem for arbitrary lists is outside these bounds.

Python stores coverage integers, one bit in each byte per triple,
up to $O(2^{4L})$ bytes. Repeated growing shifts give a conservative
$O(2^{5L}(l+1)^6)$ bit cost for building one coverage table.
Greedy scans take $O(k2^{4L})$ bit work up to polynomial factors
in $l$. Exhaustive tuple scans take $O(K2^{(K+3)L})$ up to the same
factors. With at most $n$ starts, $O((n+2)^6(\log(n+2)+1)^{10}+nD)$
is a generous bit bound for one prefix call in either direction,
including generation, naive dictionary scans and copying. Calling
the decoder afresh at every cut adds a factor at most $n+1$.
The separate deadline helper may visit two later ends, still at
most $16n$ after startup. Source production time is excluded.
The code targets small examples. Full multiscale selection and
closed-form thresholds are paper algorithms.

Run from this directory. Both stdout byte streams must match
[expected.txt](expected.txt) exactly with LF endings.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

**Finite certificate.** The [oracle](verify.py) iterates the whole
integer, enumerates absent words too, and compares every mask at
length four over all 2,048 triples. It checks both production searches,
negative parameters, protected prefixes, every intermediate decoder
cut, no and all edits, zero-width fields, incomplete debt, a legal
unused index and a rejected spare index. The transport fixture
injects prescribed singleton masks at level zero to exercise both
extremes. It is separate from the asymptotic schedule. The trace
reports the entering state at each tile with its batch start, and
lag as parity bits read minus source bits committed. The old unreserved
C2 collision remains a rejection control. The final two rows exhaust
one small tree transition at each of two header widths, independently
finding a table for both possible advance labels at $(-7,5)$ and
checking every proposal cut. Both entries can be the zero mask because
the two labels give different states. No finite trace proves a limit
or an optimal deadline.
