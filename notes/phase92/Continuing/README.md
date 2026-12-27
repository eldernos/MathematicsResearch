# Prime words and a continuing parity record

Read each printed binary prime **high bit first**, starting with
`10 11 101 111 1011`. Those same bits in that order are the successive
**low** bits of one auxiliary 2-adic integer. For a chronological word
$w$ of length $k$ write $X(w)=\sum_{i<k}2^i w_i$. In particular
$X(1011)=13$, although the prime is 11. Record the parity **before**
each step of the shortcut map $T$, which sends even $y$ to $y/2$ and
odd $y$ to $(3y+1)/2$. Start once at $(C,M)=(0,1)$.

## F1. Increasing order and the information in a cut

**Open** for the continuing output and joint normality in increasing
prime order. **Paper proof** below of a limitation of conditional
counting on this very order. Write $P_k$ for the primes of bit length
$k$, $n_k$ for their number and $w_p$ for the printed word. We use the
prime number theorem as **External input**, in particular
$k n_k/2^k\to1/(2\log 2)$ with natural log.

After all earlier primes, let $D$ be the low-first integer of the
entire past of length $t$, and $J$ the number of output ones so far.
The incoming state at $p$ and the update for the next bit $b$ are

~~~math
S_p=(T^t(D),3^J)\bmod 2^k,\qquad e=(C+Mb)\bmod2,
\qquad (C',M')=((3^e(C+Mb)+e)/2,3^e M).
~~~

Indeed $T^t(D+2^t z)=C+Mz$ for the full state, by substituting
$b+2z$ for the suffix at each step. Write $E_s(w)$ for the next $k$
parities starting from state $s$ on word $w$. Each division loses at
most one bit of precision, so $S_p$ suffices for this test. Carry the
full integers across every boundary. See [GF-651, §1](../../phase91/Collatz/Core/README.md).

For one fixed word of length $\ell$ in the input, output or aligned
pair, count overlapping matches among the $k-\ell+1$ internal starts.
Let $A(s,p)$ indicate that the frequency on $(w_p,E_s(w_p))$ differs
from $q^{-\ell}$ by more than a fixed rational $\epsilon>0$, with
$q=2$ for one row and $q=4$ for the pair. Only $k\ge\ell$ matters.
For each $s$ the row sum over $p$ is $O(2^k e^{-ck})$ for some $c>0$
by the fixed-state count proved below. The needed diagonal estimate
for this route is

~~~math
\sum_{p\in P_k} A(S_p,p)=o(n_k).
~~~

The fixed-state estimate works at a common reset. The
[GF-652 reversed reset](../../phase91/Collatz/Primes/README.md)
instead runs low-first on the integer $p$ and reverses both records.
At 5 the chronological reset on `101` gives `100` and the reversed
reset gives `001`. The actual history $(2,3)$ and the alternative
$(3,2)$ give full states $(8,9)$ and $(13,27)$ before 5, hence
`100` and `001` respectively. Agreement in this example with a reset
does not identify the maps. Already at 3 after 2 the state is $(1,3)$
and the output `01` differs from both resets on `11`.

### An arithmetic conditional entropy test on consecutive primes

Sample a uniform adjacent pair $(p^-,p)$ **in the increasing list**
with $p\in P_k$, omitting 2 if necessary. Use the actual state
*after* $p^-$, including all earlier bits. For large $k$,

~~~math
H(w_p\mid S_p)\le\log_2 6,\qquad H(w_p)=\log_2 n_k=k-\log_2 k+O(1).
~~~

To see this, the incoming exponents $J$ are nondecreasing and span
at most $k(n_k-1)$. The order of 3 modulo $2^k$ is $2^{k-2}$ for
$k\ge3$ (the unit group has power-of-two size, 3 has order two
modulo 8 and each further squaring adds one to the valuation of the
difference from 1, since odd squares are 1 modulo 8). Thus a slope residue
permits at most
$1+\lfloor k(n_k-1)/2^{k-2}\rfloor$ different exponents, eventually
at most three since $2/\log 2<3$. For each exact exponent, its indices
form one run. All except possibly the last must output $0^k$.
At a given state this requires
$C+M X(w_p)\equiv0\bmod 2^k$, since all divisions are even steps.
There is at most one such prime by oddness of $M$ and injectivity.
Allow one more for the last index. This proves the bound, even for
any within-width permutation. In particular the state takes at least
$n_k/6$ values. Even conditioning on just this residue pair leaves
at most six possible next words among all the slots of the width.

Had $H(w_p\mid S_p)=k-o(k)$ held, the bad probability $\delta$ would
vanish. Splitting by the bad indicator bounds this entropy above by
$1+k+\delta(\log_2 C_*-ck/\log 2)$ for cap $C_*2^k e^{-ck}$.
The actual estimate goes in the opposite direction. Even retaining
the actual slopes and replacing only the offsets **after** seeing $p$
by $-M X(w_p)\bmod 2^k$ gives conditional entropy zero and forces
$0^k$ every time. This control fails the output one test with
$\epsilon=1/4$ everywhere. It need not obey the cut recurrence.

More precisely, sum over states $s$ the covariances, under this
adjacent-pair law, of $1_{S_p=s}$ and $A(s,p)$. The sum equals

~~~math
\Pr(A(S_p,p)=1)-\sum_s\Pr(S_p=s)\frac{\sum_{r\in P_k}A(s,r)}{n_k}.
~~~

The second term is $O(k e^{-ck})$ even for the post-selected control.
**First missing premise** for this argument is an $o(1)$ bound on the
covariance sum for the genuine recurrence, for every fixed test.
Neither the row counts nor the bounded state fibres give it. The
control shows why a bound must use further structure. The all-prefix
argument below would suffice given this premise. Failure of this
entropy approach gives no contrary frequency law.

## F2. One computable order for two inputs and many records

**Theorem (Paper proof).** Prescribe any computable integers
$0\le s_k\le k$ with $s_k=o(k)$ independently of the records. There
is a computable order using every prime once, by increasing width
and then increasing printed prefix of length $s_k$. In this **same
order** form the two chronological streams by concatenating

* the ordinary words $w_p$,
* the padded high-first $k$-bit words $r_p$ of
  $\lfloor 2^{2k-1}/p\rfloor\bmod 2^k$.

For **each** stream and **each** integer tuple $(a,d,C_0,M_0)$ with
$a,d,M_0$ odd and $|a|\ge3$, its continuing record paired with that
stream is normal in base four. Both marginal rows are normal in base
two. Here the odd branch is $(ay+d)/2$, the even branch is unchanged
and the starting argument for 2-adic input $X$ is $C_0+M_0 X$.
In particular this includes the
shortcut record throughout. A finite menu or just the ordinary input
can also be used to construct its own order.

These are separate pair laws. Duplicating a normal pair already shows
why two such conclusions alone cannot imply a four-row product law.
Even for one input, scaling $(d,C_0,M_0)$ by an odd integer scales the
orbit and preserves every parity. The second row of inputs uses the
[GF-590 retained blocks](../../phase78/Primes/README.md), including
$r_2=00$ and $r_3=10$. The discarded fractions of the divisions
can affect subsequent digits of a continuing reciprocal series and
therefore its states. We make no inference for such tails or for the
paused natural reciprocal-sum question (BA-352). BC-48 concerns the
ordinary **decimal** prime concatenation. No benchmark changes.

### Rule for the next prime

Keep one full state per input and active tuple. In the update above
replace $3^e$ by $a^e$ and the additive $e$ by $de$. This works also
for negative parameters by the same lifting identity. Include a fixed
finite menu from the start, containing $(3,1,0,1)$ on each required
input. The two menus need not agree. For the universal version also
enumerate the admissible tuples, for example by increasing maximum
absolute coordinate and then lexicographically within a tie. At width
$k$ activate the first $L_k=1+\lfloor\log_2 k\rfloor$ list entries
on both inputs. For a newly admitted entry, **replay all earlier bits**
of that input from its own initial state. All records are defined
from site zero, including their parts before admission.

For each remaining prime in the current pool, predict its blocks
from the **same** vector of incoming states, using just their low $k$
bits. For level $1\le j\le k$ test the fixed menus and the first
$\min(j,L_k)$ additional entries (none for a finite menu alone).
For each tested pair check all three alphabets, both marginals and
the aligned pair, at all lengths $1\le\ell\le j$. With $h=k-\ell+1$,
alphabet size $q$ and count $u$ of any word, require

~~~math
(j+2)|q^\ell u-h|\le hq^\ell .
~~~

This is absolute tolerance $1/(j+2)$. Include absent words.
Level zero always passes. Select the largest passing level available
and the **least prime** attaining it. Remove only this prime, emit its
blocks and update every active state in full only on these blocks.
Repeat to exhaustion, including pools of size one. This finite rule
requires neither a convergence modulus for $s_k/k$ nor concentration
constants. All lists and pools are finite at each step. The rule gives
a computable permutation and its inverse by finite search within the
order through the desired width.

### Counting with the actual past fixed

Fix $j\ge1$, $k\ge j$ and any vector of current states. For one tuple and one
input there are at most $C 2^k e^{-ck}$ failing binary words, with
positive constants independent of the state. Indeed take a uniform
$k$-bit word. For the input marginal, split starts modulo $\ell$.
Each nonempty group consists of disjoint windows, independent for a
fixed queried word, with size at least $\lfloor h/\ell\rfloor$.
A deviation of the weighted mean forces one group to deviate. At
tolerance $\eta=1/(2(j+2))$, Hoeffding and a union bound give at
most $2\ell\,2^\ell\exp(-2\eta^2\lfloor h/\ell\rfloor)$ for a
failure at length $\ell$.

[GF-651, Theorem 2.2](../../phase91/Collatz/Core/README.md) for the
shortcut and [GF-655, D1](../../phase91/Transducers/README.md) in
general apply to these **counting** bits with $\alpha=1/2$. They
bound output error and the absolute difference
$|f(w,E;u,v)-2^{-\ell} f(w;u)|$ by $\eta$ except on an exponentially
small fraction, uniformly at the cut. Here $u,v$ denote words.
The joint error from $4^{-\ell}$ is then at most
$(1+2^{-\ell})\eta$. Sum over the finitely many lengths, enlarging
constants for small $k\ge j$. This also proves the F1 row estimate
by taking $j$ large enough for the fixed test.

Pull each bad set back to primes. Ordinary multiplicity is one.
For $k\ge3$ there is no wrap in the reciprocal floor, and for
$p<p'$ in $P_k$,

~~~math
\frac{2^{2k-1}}{p}-\frac{2^{2k-1}}{p'}
=\frac{2^{2k-1}(p'-p)}{pp'}>1
~~~

by odd prime spacing. Width two was checked above. Thus reciprocal
multiplicity is also one, as in GF-590, Lemma 2.1. In general the
corresponding count must be multiplied by the maximum fibre size.
Add both counts for each tuple with its own state, using the smallest
exponent and summing the prefactors over the fixed menus and at most
the first $j$ list entries on each input. No uniformity in unbounded
multipliers is being assumed. The resulting cap is

~~~math
B_{k,j}=C_j 2^k e^{-c_j k},\qquad c_j>0 .
~~~

All levels are nested. While more than $B_{k,j}$ candidates remain,
some candidate passes level $j$, so the winner passes too. The next
state may have a completely different bad set. The same bound still
applies anew. For pool sizes $m_i$, the number of slots at levels
below $j$ in **any prefix** of this width is consequently at most

~~~math
\sum_i\min(m_i,\lfloor B_{k,j}\rfloor)
\le 2^{s_k}B_{k,j}=o(2^k/k).
~~~

Indeed $k\exp(s_k\log 2-c_j k)\to0$. Empty pools cost zero. A pool
starting below the cap is charged in full, including singletons.
There is no prime distribution hypothesis inside individual pools.
The bound need only hold for each fixed level separately. Requiring
all newly admitted tuples already at level one would lose this argument.

### All prefixes

Fix a tuple and a length $\ell$. Take $j$ at least $\ell$ and, for
a list entry, at least its index. Eventually it is included at this
level. For a prefix of $N$ input bits ending in width $K$, completed
width $K-1$ alone gives $N\gg 2^K$ for large $K$ and the prime number
theorem gives $N=O(2^K)$ even at the end of $K$. All bad blocks
through $K$ cost $\sum_{k\le K}o(2^k)=o(2^K)$ bits for fixed $j$,
by bounding each sufficiently late summand by $\delta 2^k$ and
then sending $\delta$ to zero. Include all early widths as a finite
cost. A partial final block costs at most $K$ starts. At most
$(\ell-1)\sum_{k\le K} n_k=O_\ell(2^K/K)$ starts cross seams.
On all other starts the complete good blocks contribute total
absolute **count error** at most $(N-\ell+1)/(j+2)$ by summing
blockwise errors. Divide by $N-\ell+1$ and let $N$ tend to infinity,
then let $j$ grow. This proves the theorem simultaneously for every
fixed pair and word on the one order. Under the F1 premise the same
argument works directly at each rational tolerance on the prescribed
order, without level selection.

### Construction cost and lookahead

Here is a conservative bit bound for a direct implementation. Count
$N$ chronological sites in one input, including all earlier classes.
Let $A$ bound the total number of active states through width $K$,
and $b\ge1$ bound the signed parameter bit lengths. On a sequential
bit machine with schoolbook arithmetic, after $t$ sites each exact
state takes $O((t+1)b)$ bits, since one step increases the maximum
absolute magnitude (including 1) by at most a factor $2^{b+2}$.
An update costs $O((t+1)b^2)$. Keeping the two chosen histories,
each admitted tuple pays at most one extra replay of earlier sites.
Including these replays and finishing the last block gives
$O(A b^2 N^2)$ bit operations for the exact carries. Copy out the
low bits once per slot, charging even a full state scan to this term.

In width $k$ there are exactly $\sum_i m_i(m_i+1)/2$ candidate visits
for full scans, at most $n_k(n_k+1)/2$ and also at most
$n_k(2^{k-s_k}+1)/2$. This includes rescoring after each removal.
Predicting a record costs $O(k^3)$ with parameters reduced modulo
$2^k$ and precision dropping by one per step. For each $(j,\ell)$
and alphabet one can list at most $k$ observed windows, group by
pairwise comparisons in $O(k^3)$ bit operations, and check one zero
count if fewer than $q^\ell$ distinct keys occurred. The integer
tests use $O(k)$-bit numbers. Thus $O(A k^5)$ per visit suffices,
including block preparation by integer division. Parameter residue
preparation per width costs $O(A(b+K))$ for all states. Scanning
candidates in order and retaining the best also resolves ties.
Summing the visit bound over **all** $k\le K$ costs
$O(A N^2 K^3)$ since $n_k=O(2^k/k)$.

Even trial division up to $2^{\lceil k/2\rceil}$ on each candidate
integer through width $K$ costs $O(2^{3K/2}K^2)$ in total. Add the
actual costs of computing all $s_k$ and listing parameters. For the
given enumeration $A=O(1+\log K)$ and $b=O(K)$ suffice, with
polynomial enumeration work in $K$. This gives polynomial time in
emitted sites for polynomial-time schedules. An arbitrary computable
schedule need not have such an evaluation bound. For an arbitrary
total computable list one can also simulate its sequential enumerator
for $k$ steps by width $k$, admitting at most the first $L_k$ completed
entries. Each fixed index still enters eventually and $b=O(K)$ apart
from the fixed menus. Multipliers need no common valuation bound.

A pool can be generated by scanning its entire integer interval,
using lookahead of at most $2^{k-s_k}$ integers, or $k m_i$ bits of
prime words. No later pool is needed. This can require a whole width
when $s_k=0$. There is no claim of online reordering with bounded
delay. For example $s_k=\lfloor\sqrt k\rfloor$ gives relative prime
displacement at most $2^{1-s_k}$ in value, and rank displacement
$O(k2^{-s_k})$ relative to the original rank by the prime number
theorem. Neither estimate prescribes the exact next prime.

### Random orders and computable exceptional-set avoidance

[GF-652, §6](../../phase91/Collatz/Primes/README.md) uses a cylinder
bound for random continuing reciprocal sums. A direct comparison for
the **finite blocks here** is possible without such a cylinder bound.
Permute each pool independently and uniformly. Conditional on the past,
with $r$ candidates left the next failure probability for fixed $j$
is at most $\min(1,B_{k,j}/r)$. If $Z_{k,j}$ is the fraction of
failures in width $k$ (zero for $k<j$), summing gives

~~~math
\mathbb E Z_{k,j}\le
\frac{2^{s_k}B_{k,j}(1+\log n_k)}{n_k}
\le D_j e^{-\gamma_j k}
~~~

for some positive constants. Thus almost surely $\sum_k Z_{k,j}$
is finite for every $j$, and the prefix proof applies.

This also gives **computable existence** via the
[Phase 31 fair selection lemma, D5](../../phase31/cap-two-fields.md)
(compare [GF-94, F5](../../phase30/arithmetic-applications.md)).
Use a tree with one width per depth and children all legal joint
orders of that width, of equal rational mass conditionally. These
finite sets are computably listable. Each $Z_{k,j}$ is a rational
cylinder function with known depth and computable finite integrals
by enumeration. For each $j$ some integer $G\ge1$ bounds the expected
tail after $m$ by $G2^{-m/G}$ for every $m$ by exponential decay.
The total truncation guesses $m=G(s+G)$ thus work at precision
$2^{-s}$ for a valid $G$. D5 supplies a computable path with all
these sums finite, without knowing which guesses work. In fact the
product measure gives any particular order probability zero, since
$n_k>2^{s_k}$ eventually and at least one pool then admits a swap.
An almost sure assertion alone would not select a computable order.

For literature context, the [Phase 18 source survey](../../phase18/sources.md)
records Becher, Heiber and Slaman on computable absolutely normal
Liouville numbers and Aistleitner, Becher, Scheerer and Slaman on
constructing absolutely normal numbers with discrepancy bounds.
We make no priority claim for computable avoidance of shrinking
exceptional sets. Here D5 already yields the qualitative selection.
The direct greedy proof gives a specific local rule, an explicit
per-pool charge without the harmonic factor, and construction costs
without integrating over future permutations.

## Finite certificate and replay

Run from this directory with Python 3.10 or later and compare each
stdout byte stream with [expected.txt](expected.txt), including LF.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

[verify.py](verify.py) uses only standard-library integers and strings
for the calculations. In F1 it follows all primes through width 12,
including 2 from the initial state. For the output one test at tolerance
$1/4$, the product numerator sums $A(S_p,r)$ over all ordered pairs
$p,r$ in a width. Both it and the covariance numerator have denominator
$n_k^2$. For example at width 12 the genuine bad count is 14 of 255
and the forced count is 255. The covariance sum is
$(255\cdot14-2558)/255^2$. The F1 trace hashes every prime, its
incoming residues, input, output and forced residues.

F2 runs through width 10 with $s_k=\lfloor\sqrt k\rfloor$ for the
ordinary shortcut, both shortcuts together and both with the first
four signed list entries in the checker admitted on schedule. A control
uses $s_k=k$ through 10 and the square-root schedule thereafter. Each
line gives the width, prefix length, prime count, number of candidate
visits and winners with their levels. The summary counts selections
other than the least remaining prime, singleton pools, ties for best,
level-zero wins and state admissions requiring earlier history. Digests
include all candidate scores, choices, full incoming states and selected
records. For instance the first width-six pool gives 37, 41, 43, 47
with one input, 37, 41, 47, 43 with two, and 41, 47, 37, 43 with the
additional tests.

Every candidate score is compared with direct iteration and exhaustive
word tests up to first failure. Whole-history orbit checks at every
width include late admissions. Controls exercise history swaps,
truncated states, resets, collisions on composite-inclusive input,
missing words, equality thresholds, tie order and inadmissible data.
These are finite measurements only. The new proofs are on paper.
Cross-model review is not independent human peer review.
