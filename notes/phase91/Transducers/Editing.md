# One edited row, many continuing parity records

**Paper proof · D3.** Fix a nonempty finite family or a total computable
list of integer quadruples $(a,c,c_0,m)$ as in [D1](README.md), with
$a,c,m$ odd and $|a|\ge3$. Fix a protected length $P\ge0$. For every
binary source $A$ there is one deterministically computed stream $B$,
unchanged before $P$, with $d_H(A^N,B^N)=o(N)$. For each fixed list
entry $q$, compute $E^{(q)}$ from the beginning of $B$, without resets.
For every width $\ell$ and words $u,v$ of that width, for $D=A,B$,

~~~math
f_N(E^{(q)};v)\to 2^{-\ell},\qquad
f_N(D,E^{(q)};u,v)-2^{-\ell} f_N(D;u)\to0 .
~~~

The lossless version also recovers $A^N$ from $N+o(N)$ bits of any
one record given its parameters, $P$ and the designated header
quadruple. Both versions use logarithmic lookahead and polynomial
prefix time for fixed list generator and header parameters. In
particular use $(5,1,0,1)$ alone, or designate it and enumerate all
admissible integer tuples in order of increasing maximum absolute
value, breaking ties lexicographically. This covers every such
integer tuple with one edit. Quantifying over *all 2-adic offsets*
would be false by choosing $c_0=-m d(B)$.

## Ordinary editor

Use the [B1 short-block rule](../Collatz/Core/README.md) from $P$
onwards. At start $t$ take $d=L(t)=\lfloor\log_2(t+2)\rfloor$.
Try levels $j=d,d-1,\ldots,2$. For each, try all length-$d$ words
$W$ in chronological tuple order within $\lfloor d/j\rfloor$ changes
of the source block. Require **both** D1 tests at tolerance $1/j$,
all widths through $j$, with $R=W$ and partner computed at its own
true cut, for each member of the finite family. For a list require
them for the first $\min(j,Q(t))$ entries, with admission count
$Q(t)$ below. Take the first success, copying if none. Advance
every maintained state even on untested blocks.

Fix $j$. Flip the source bits independently with probability $1/(2j)$.
Chebyshev bounds excessive edits by $2j/d$. Each tested partner at
each tested width fails with probability tending uniformly to zero
by D1, since each trial bit value has conditional probability at
least $1/(2j)$. There are only finitely many tests at this fixed level,
even for a list. The union bound proves eventual feasibility for all
source blocks and incoming states. Thus the winning level tends to
infinity and every fixed entry is eventually tested at arbitrarily
high precision. An effective length threshold follows too, by using
D1's searchable bounds to make that finite sum plus $2j/d$ less than
one for every larger length.

Internal signed sums and edit counts on late blocks cost at most
$d/j$ each once level $j$ is attainable and the entry is admitted
(take $j\ge q,\ell,2$). Crossing starts cost at most $\ell-1$ per
block, hence $o(N)$ since lengths grow. The interrupted block costs
$O(\log(N+2))$. Let $N$ and then $j$ grow. Replacing the tested
left row by $A$ changes the signed sum by at most $\ell$ per edit.
This proves both assertions without a limit assumption on $A$.

## Forced headers

Use [B2's forced-header rule](../Collatz/Edits/README.md) with one
designated quadruple known from startup. Copy $\max(1,P)$ bits.
At batch start $s$ let $r$ be the previous header length, initially
zero. Set $M=\lceil\sqrt{s(r+1)}\rceil$. On the next $M$ sites use
full ordinary blocks as above, copying the final fragment. Let $h$
be the weight of the data edit mask. Send in the **designated parity**
row, most significant bit first within each number,

1. $h$ in $\lceil\log_2(M+1)\rceil$ bits,
2. the zero-based tuple-lexicographic rank among weight-$h$ masks
   in $\lceil\log_2\binom Mh\rceil$ bits,
3. the original $r$ bits at the preceding header, in order.

Force each bit by the unit inverse, advancing all states on the same
ordinary bit. Save all originals underneath the new header. Let
$\Delta$ be the combined width of the two numbers. The next header
debt and batch start are $r'=r+\Delta$ and $s'=s+M+r'$.

By inverting any given partner obtain the exact ordinary prefix,
then run the designated map on it to read the fields. At $s$ the
decoder has recovered $A^{s-r}$. Unrank the mask by splitting each
lexicographic interval at the number of completions starting with
zero, rejecting out-of-range counts or ranks. Append the old originals
and the unmasked data, giving exactly $A^{s'-r'}$. This proves
decoding by induction. A prefix ending midway through a batch needs
at most its end for data and the next end for header originals.
No list simulation is required for recovery.

Indeed $r<s$, $\sqrt s\le M\le s$ and $s'\le5s$ from the field
widths. Uniform feasibility gives $h/M\to0$, so the binomial entropy
bound $\log_2\binom Mh\le M H_2(h/M)$ gives $\Delta=o(M)$.
Summing just the increments over earlier disjoint data portions
gives $r=o(s)$. Thus $M=o(s)$ and $r/M\le\sqrt{r/s}$ gives
$r'=o(M)$. Two successive batch-end ratios tend to one, proving
the deadline. Headers, even partially observed ones, are charged
to completed data. Fragments cost $O(\log(s+2))=o(M)$ per batch.
Their total and header length are $o(N)$ at every cutoff, so the
ordinary edit and window proof applies unchanged.

## Admission and bit costs

Encode each integer by one sign bit, $k$ ones and a zero, then $k$
magnitude bits, where $k=\max(1,\mathrm{bitlength}(|x|))$ and zero
has positive sign. A tuple costs $\sum_x(2k_x+2)$ bits. Use a fixed
sequential bit machine printing these tuples in order, one transition
per emitted site. At each ordinary block start $t$ admit the longest
initial segment of at most $L(t)$ entries already fully printed by
transition $t$, each of encoded size at most $L(t)$. This is $Q(t)$.
A finite family and designated header tuple can instead be loaded
once at startup. Every fixed initial segment eventually clears all
three tests, including for an arbitrarily slow total generator.
Reconstruct each newly admitted state once by replaying the stored
$B^t$, headers included. Admission affects testing only. No state
starts afresh on admission.

Here are conservative bit bounds through $N$ sites. Let $l=L(N)+1$,
$D$ be $l$ plus the total length of startup constants including $P$,
and $Q$ the finite family size plus $l+1$ (take size zero for a list).
At most $Q$ tuples are maintained. For $A_* = |a|$,

~~~math
|M_i|\le |m| A_*^i,\qquad
|C_i|\le (|c_0|+|m|+|c|) A_*^i
~~~

by induction in the update. States have $O((N+1)D)$ bits. Schoolbook
multiplication by a $D$-bit number makes full updates and replays
cost $O(Q(N+1)^2 D^2)$ total. Scanning the simulated output tape at
each block costs $O((N+1)^2)$ including parsing by sequential reads.
Trial residues need only $d$ bits after reduction once per state per
block. There are at most $l(N+2)$ candidate-level pairs per block.
For example, enumerate all word pairs at every width and scan the
trial once per pair, comparing $j|2^\ell n_v-z|$ and
$j|2^\ell n_{uv}-n_u|$ to $2^\ell z$ for $z=d-\ell+1$.
Even charging $O(l^5)$ bit operations per word pair including trial
conversion and all widths, $4^d\le(N+2)^2$ gives a total upper
bound $O(Q(N+2)^4 l^6)$ for trials. B2's binomial arithmetic adds
$O((N+1)^3)$ work. Storage $O(Q(N+1)D+l^3)$ bits suffices including
the tape, stored row, states and rank buffers. For decoding use
two states and the header arithmetic, with $D$ enlarged by the
supplied tuple lengths. The bounds concern prefix length, excluding
source production. They require no bound on the time to generate a
yet unadmitted tuple.

## Why the partner laws are separate

Duplicates give identical rows. More generally for an odd integer
$\lambda$, $T_{a,\lambda c}(\lambda y)=\lambda T_{a,c}(y)$ by parity.
Thus $(a,c,c_0,m)$ and $(a,\lambda c,\lambda c_0,\lambda m)$ have
identical records on **every** input. For instance use $(5,1,0,1)$
and $(5,-1,0,-1)$. Each edited partner is normal, but the pair 01
never occurs. Negating only the map constant need not do this.
A finite common prefix alone would prove no asymptotic obstruction.

A theorem for $k$ partners would at least need nondegeneracy and
mixed tests of all $k$ simultaneous partner words against $2^{-k\ell}$
and, for the source product, against $2^{-k\ell} f_N(D;u)$.
The one-slope entropy argument supplies no such bound. A corresponding
flip proof would need nearly $kr$ bits of conditional entropy in
the **joint** recomputed record.

## Open · Unedited continuing primes

In the [prime setting](../Collatz/Primes/README.md) let $w_p$ be
the distinct chronological $k$-bit prime blocks in increasing prime
order and $S_p=(C_p,M_p)\bmod 2^k$ the actual incoming states for
one continuing map. D1 at fair input bounds the bad set at **each**
state by $2^k e^{-bk}$ for each fixed test tolerance and width.
A sufficient missing estimate is

~~~math
\sum_{p\ \mathrm{in\ shell}}1_{\{w_p\in\mathrm{Bad}(S_p)\}}
=o(2^k/k).
~~~

For example $e^{o(k)}$ distinct actual states outside $o(2^k/k)$
exceptions would suffice by grouping and injectivity of the words.
This bound would handle partial shells too, since the preceding
shell already supplies order $2^k$ bits and seams have vanishing
density. The input marginal is handled by ordinary fair-word
counting (split starts by residue modulo the width and apply
Hoeffding on disjoint windows). The subgroup order controls neither
the initialized offsets nor their association with the next prime.
No such state count or decorrelation estimate is proved here.
