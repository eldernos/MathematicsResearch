# Continuing reciprocal primes at every scale

Fix an integer base *b* ≥ 2. For every length *k* choose an integer
0 ≤ $s_k$ ≤ *k*. List primes in increasing order and keep the first
$s_k$ digits of each *k*-digit prime fixed. Permute within each resulting
pool uniformly, independently across pools. The prime $p_j$ in slot *j*
has a fixed length $k_j$. Write $S_0=0$ and $S_j=S_{j-1}+k_j$. Study the
**continuing** sum on the real line

```math
U=\sum_{j\ge1} b^{-S_{j-1}} a_{k_j}(p_j),
\qquad a_k(p)=\frac{b^{k-1}}p .
```

**Paper proof.** If $s_k/k\to\alpha$, the law of *U* has local dimension
$1-\alpha$ at **every** support point, uniformly in the point. The support
has this same Hausdorff, packing and box dimension. Even without a limit
there is a simple rule. At the end of length *K*, let $D_K$ be the fraction
of all prime digit positions so far that were free. With $m_k$ the number
of *k*-digit primes,

```math
D_K=\frac{\sum_{k\le K}m_k(k-s_k)}
           {\sum_{k\le K}m_k k}.
```

Ignore empty initial segments. Write $D_-$ and $D_+$ for the liminf and
limsup of $D_K$. Then the following hold.

- At every support point the lower and upper local dimensions are $D_-$
  and $D_+$. Every positive-measure subset of the support has Hausdorff
  and lower box dimensions $D_-$, packing and upper box dimensions $D_+$.
  A local dimension limit exists at even one support point if and only
  if $s_k/k$ converges.
- Almost surely in every integer observation base the lower finite-state
  dimension is at least $D_-$ and the strong finite-state dimension at
  least $D_+$. These are bounds on individual digit strings.
- For **any** schedule the law is atomless exactly when infinitely many
  pools have at least two members. For example, six free decimal digits
  suffice for almost sure transcendence on a support of box dimension zero.
  This example uses an unconditional [external input](#fixed-width-pools).

These claims include the law of the fractional part. The unique increasing
order is allowed in every model. Its value is still unclassified here.

## Relation to earlier results

[GF-600, Theorems 2.1–2.2](../../phase81/Primes/README.md) already gives
the dimension law and the almost sure lower finite-state bound for
$s_k=\lfloor\alpha k\rfloor$. It bounds the lower local dimension
everywhere and obtains the matching upper local bound almost everywhere.
Here a cylinder through a chosen point supplies the other inequality
uniformly. No estimate for primes in individual short intervals is needed.

The [reported reciprocal preprint](https://www.alphaxiv.org/abs/2612.reciprocal-prime-restricted-permutations)
already treats the convergent-ratio theorem, the uniform estimate at
arbitrary cuts, the atom criterion and the six-digit application.
This is a reconstruction of those results. The two separate dimensions
for oscillating schedules and the converse below follow from the estimate. This
comparison concerns the reported work and makes no claim of version
identity or priority. The infinite statements here have written proofs.
[Earlier finite Lean lemmas](../../../NormalityChecker/Phase80PrimeOrder.lean)
have narrower scope. Cross-model review is not independent human peer review.

## Histories and intervals

A pool consists of the primes in $[b^{k-1},b^k)$ with a common quotient
$\lfloor p/b^{k-s_k}\rfloor$. Thus pools occur consecutively in quotient
order within each length. Ignore empty pools. For a history of *J* draws
let $t_P$ count the draws from pool *P* of size $m_P$. These counts are
deterministic. There is at most one partly used pool. The number of possible
histories and the probability of each are respectively

```math
H_J=\prod_{P:t_P>0}\frac{m_P!}{(m_P-t_P)!},
\qquad 1/H_J .
```

Indeed each ordered sample leaves $(m_P-t_P)!$ completions in that pool.
In particular $H_0=1$. Two draws from the decimal pool 11, 13, 17, 19
give 12 choices, even with the pool still unfinished.

Write $V_j$ for the sum through slot *j*, with $V_0=0$. Since
$1/b<a_k(p)\le1$ and every length is positive,

```math
0<U-V_j\le \frac{b}{b-1} b^{-S_j}\le 2b^{-S_j}.
```

The series is uniformly convergent on the compact product of finite
permutation spaces. Its continuous image *E* is compact and is the
support of its law $\mu$. Indeed every neighborhood of any image point
contains the image of a sufficiently long initial history of positive
probability.

For integer $n\ge0$ choose the unique *J* with $S_J\le n<S_{J+1}$.
Let $B(x,r)=[x-r,x+r]$. For every real interval *I* of length at most
$b^{-n}$ and every $x\in E$,

```math
\mu(I)\le \frac{(3b+1)^J}{H_J}.
```

```math
\mu(B(x,b^{-n}))\ge\frac1{H_{J+2}} .
```

For the first inequality fix the history through slot $j-1$, where
$1\le j\le J$. To land in *I*, the next normalized reciprocal must lie in

```math
b^{S_{j-1}}(I-V_{j-1})-[0,2b^{-k_j}].
```

This interval has length at most $3b^{-k_j}$ since $S_j\le n$. For
distinct candidates $p<q$ of length *k*,

```math
a_k(p)-a_k(q)=\frac{b^{k-1}(q-p)}{pq}>b^{-k-1}.
```

At most $3b+1$ choices survive per node. Iterating and adding history
probabilities proves the bound, including the trivial case $J=0$.
For the second inequality choose **one** order giving *x*. All orders
with its first $J+2$ slots have values in an interval of diameter at most
$2b^{-S_{J+2}}\le b^{-n}$ since $S_{J+2}\ge n+2$. The common head cancels
and both tails lie in the same positive interval. Other codings, if any,
can only increase the mass. The argument never reads off an order from
the digits of its sum.

### Fractional parts

The integer boundary needs care only in binary. For $b\ge4$ the
first term is at most $1/2$ and the rest at most $1/(b-1)$. For $b=3$
the first prime is 2, the next slot has length two and the total is at
most $1/2+1/3+1/18<1$. For $b=2$ the first two primes are 2 and 3 in
some order. With 2 first, $V_2=7/6$ and $1<U<2$. With 3 first,
$V_2=11/12$ and the remaining tail is at most
$2^{-4}/(1-2^{-3})=1/14$, so $U<1$. In this last base a schedule can
allow **both** orders. On each of the two separated pieces taking
fractional parts is a translation. The two images are separated too,
one in $[1/6,1/6+1/14]$ and the other in $[11/12,11/12+1/14]$.
Consequently the fractional support is compact, and at sufficiently small
radii the ball masses at corresponding points agree. The covering arguments
below also transfer piece by piece.

## A uniform estimate through incomplete pools

Set $K=k_{J+1}$ and let $r_k$ count the slots of length *k* through *J*.
Define the number of free positions through the last complete slot by

```math
A_n=\sum_{k\le K}r_k(k-s_k).
```

All implied constants below depend at most on *b*. By the prime number
theorem on the full length classes,

```math
m_k\sim\frac{(1-1/b)b^k}{k\log b}.
```

Thus $n\asymp_b b^K$ for large *n*, by the completed class $K-1$ below
and the total through *K* above. Also $J=O_b(b^K/K)$ by splitting the
sum of $m_k$ at $K/2$. All sufficiently late classes are nonempty,
so $k_{J+2}\le K+1$ eventually. Since each new slot has at most
$b^{k_j}$ choices,

```math
0\le\log_b(H_{J+2}/H_J)\le 2K+1
```

for large *n*. Covering a ball by two intervals in the preceding estimate
now gives, uniformly in *x* and the schedule,

```math
-\log_b\mu(B(x,b^{-n}))=\log_b H_J+O_b(J+K).
```

Each draw has at most $b^{k-s_k}$ options, giving $\log_b H_J\le A_n$.
For the reverse bound use $m_P!/(m_P-t_P)!\ge t_P!$ and
$\log(t!)\ge t\log t-t$ by integration, with $0\log 0=0$.
At length *k* pad the list of $t_P$ with zeros to $b^{s_k}$ entries.
Convexity of $t\log t$ bounds the sum of their log factorials below by
$r_k(\log r_k-s_k\log b-1)$ when $r_k>0$. Hence the loss at this length
is at most

```math
r_k\log_b(e b^k/r_k).
```

It is zero for $r_k=0$. This expression increases up to $b^k$, so
substituting $m_k$ bounds it by $O_b(b^k\log(k+1)/k)$, even for the
unfinished class. Summing below $K/2$ costs $O_b(b^{K/2})$ and the rest
costs $O_b(b^K\log(K+1)/K)$. In particular for large *n*,

```math
0\le A_n-\log_b H_J
\le C_b\,\frac{n\log\log n}{\log n}.
```

The same error in absolute value bounds the difference between $A_n$
and the negative log ball mass after enlarging $C_b$. For the floor
schedule $A_n$ differs from $(1-\alpha)n$ by at most $J+K$.
For general $s_k/k\to\alpha$ the weighted averages $D_K$ converge to
$1-\alpha$ because each fixed initial segment has vanishing weight.
There is no assumed rate of convergence of the schedule.

## From cuts to dimensions

For large *n*, $A_n/S_J$ lies between $D_{K-1}$ and $D_K$. Indeed, adding
slots of length *K* moves the average monotonically toward $1-s_K/K$.
Also $0\le n-S_J<K=O_b(\log n)$, and class ends occur among the cuts.
Thus $A_n/n$ has liminf $D_-$ and limsup $D_+$. The mass estimate proves
the stated local dimensions, defined by the liminf and limsup of
$\log\mu(B(x,r))/\log r$ as *r* decreases to zero. Squeezing between
successive powers of *b* suffices since $(n+1)/n\to1$. In particular
when the two numbers agree the convergence is uniform on *E*.

Conversely, if the local dimension exists at one point of *E*, then
$D_-=D_+$, so $D_K$ converges. Put $w_K=Km_K/\sum_{k\le K}km_k$.
The full-class estimate gives $w_K$ bounded away from zero for large *K*.
Since

```math
D_K-D_{K-1}=w_K(1-s_K/K-D_{K-1}),
```

the free fraction $1-s_K/K$ tends to the same limit as $D_K$.
Thus oscillation of the prescribed fraction cannot be averaged away.

For a bounded nonempty set *F* write $N_n(F)$ for the least number of
intervals of length $b^{-n}$ covering *F*. The lower and upper box
dimensions are the liminf and limsup of $\log_b N_n(F)/n$. For
$F\subseteq E$ of positive outer mass *c*, the interval bound and
the cover by all histories of length $J+2$ give

```math
\frac{cH_J}{(3b+1)^J}\le N_n(F)\le H_{J+2}.
```

This proves both box claims. The Hausdorff upper bound follows by using
covers along a subsequence realizing the lower box dimension. For
$0<t<D_-$ all sufficiently short intervals have mass at most their
length to the power *t*, by taking $b^{-n-1}<|I|\le b^{-n}$ in the
interval bound and absorbing the constant scale factor in the slack.
Singletons then have zero mass. Every sufficiently fine interval cover
of *F* therefore costs at least *c* in dimension *t*. This proves the
Hausdorff lower bound, automatic when $D_-=0$.

Use the [countable-cover definition of packing dimension](../../phase81/Primes/README.md)
as the infimum over countable covers of the supremum of the pieces'
upper box dimensions. Intersecting with *F* can only reduce these
dimensions and at least one piece must have positive outer mass.
So the infimum is $D_+$, achieved by the one-set cover. Taking infima
over positive or full measure Borel sets gives $D_-$ for both Hausdorff
dimensions of the measure and $D_+$ for both packing dimensions.

For instance, on lengths $2^h\le k<2^{h+1}$, alternate between freeing
all digits for even *h* and fixing all for odd *h*. At the end of each
such group the preceding lengths have relative weight
$O_b(b^{2^h-1}/b^{2^{h+1}-1})$. Thus $D_-=0$ and $D_+=1$. No local
dimension limit exists anywhere on this support.

Even at full dimension the support is Lebesgue null. At the end of
length *K* the total length of the history cover is bounded by

```math
2H_J b^{-S_J}\le 2\prod_{k\le K:m_k>0}
\left(\frac{m_k}{b^k}\right)^{m_k}.
```

Indeed each length admits at most $m_k!$ permutations. All factors
are at most one and the last tends to zero by the prime number theorem.

### Digit strings and finite-state dimension

Use terminating expansions at endpoints. Write $\nu$ for the fractional
law. For fixed integer $g\ge2$, a prefix of *l* digits in base *g* specifies
an interval of length $g^{-l}$. Taking $n=\lfloor l\log_b g\rfloor$,
the interval estimate gives the uniform probability bound

```math
\nu([w])\le g^{-l(A_n/n-o(1))}.
```

Here $[w]$ denotes the half-open digit interval. There are at most two
integer translates to count. The liminf and limsup of $A_n/n$ along
these cuts are still $D_-$ and $D_+$, since gaps in *n* are bounded and
each unit step adds at most one slot of length $O_b(\log n)$.

For clarity, a finite-state gambler chooses a probability vector on
digits from its current state and updates its state on reading the next
digit. With the usual rational bets there are countably many such
machines. Write $P(w)$ for the product of the bets on the successive
digits, summing to one over words of a given length. Its capital at
exponent *s* is $g^{sl}P(w)$. Lower and strong finite-state dimensions
are the infima of exponents allowing, respectively, infinite limsup
and infinite liminf of capital. Rational exponents suffice by monotonicity.
Even allowing real bets does not change these infima. For any $\epsilon>0$
approximate each vector by a rational one dominating $g^{-\epsilon}$
times it coordinatewise, using the leftover probability, and increase
the exponent by $\epsilon$.

For rational $0\le s<t<D_-$, at most $g^{sl}$ prefixes give capital at
least one, each of probability at most $g^{-tl}$ eventually. Summability
gives eventual capital below one almost surely. For $s<t<D_+$ the same
argument on an infinite subsequence with $A_n/n$ exceeding *t* by
a positive margin rules out strong success. Intersect over machines,
rational parameters and bases. This proves both bounds without identifying
a typical digit dimension with the dimension of a set of possible values.

When $D_-=1$, absolute normality follows directly. Fix a word length *L*.
Under independent uniform base-*g* digits let *Y* be the indicator of a
specified word in one aligned block minus $g^{-L}$. For $\epsilon>0$,
both expectations of $e^{t(\pm Y-\epsilon)}$ equal one at zero and
have derivative $-\epsilon$ there. Choose a small $t>0$ making both
at most some $\rho<1$. By independence and Markov's inequality, the
frequency among *m* blocks differs from $g^{-L}$ by at least $\epsilon$
with probability at most $2\rho^m$. Hence at most $2g^{mL}\rho^m$
prefixes are exceptional. Multiplying by the prefix probability bound
with $l=mL$ gives a summable sequence. Almost surely all aligned block
frequencies are therefore uniform, simultaneously for all bases, lengths
and words, using rational tolerances. For a fixed word of length *r*,
the $L-r+1$ internal starts per block each have limiting frequency
$g^{-r}$ when $L\ge r$. At most $r-1$ starts per block cross a boundary
and an incomplete last block contributes at most *L* starts. Let the
prefix length and then *L* tend to infinity. This proves the usual
overlapping frequencies. A positive lower bound below one alone gives
no such conclusion.

## Exact criterion for atoms

If only finitely many pools have size at least two, the product has
only finitely many orders. The law is finitely supported, even if some
values coincide.

Conversely choose any *m* distinct nonsingleton pools. In each record
the unordered pair in its first two slots and the ordered list of all
remaining members. For each such record there are exactly two equally
likely completions. Independence identifies the full law with the
product of these records, all other pool orders and *m* independent
fair bits. Thus one can fix the records and all other orders and
integrate over the bits first, without conditioning on a single
infinite order of positive probability.

For a pair $p<q$ in slots $i,i+1$ of common length *k*, the gain from
placing *p* first instead of *q* is

```math
d_i=b^{-S_{i-1}}(1-b^{-k})\,
b^{k-1}\left(\frac1p-\frac1q\right)>0 .
```

This is the difference of the two slot weights times the difference of
the normalized reciprocals. All later boundaries are fixed. Thus the
value is a constant plus the sum of gains selected by the bits. Any
proper inclusion of subsets strictly increases the sum. The subsets
giving a fixed real value form an antichain, even if two incomparable
subsets give equal sums.

A uniform random ordering of the *m* indices gives a chain of initial
subsets. A given *j*-element subset occurs with probability
$1/\binom mj$, and at most one member of the antichain occurs.
Summing those probabilities bounds its size by the largest binomial
coefficient (central by the successive ratios). Consequently for
every real *x*, after averaging over the fixed data,

```math
\mu(\{x\})\le 2^{-m}\binom m{\lfloor m/2\rfloor}.
```

For $m=2r$ the right side is the product of $1-1/(2j)$ for
$1\le j\le r$, at most $(r+1)^{-1/2}$ by taking logs and comparing
the harmonic sum with an integral. For $2r+1$ multiply this bound by
$(2r+1)/(2r+2)$. Arbitrarily large *m* therefore force atomlessness.
A fractional point has only finitely many lifts in the bounded range,
so the criterion holds after projection as well. In particular, in the
atomless case the countable set of real algebraic numbers has probability
zero. This also follows when $D_+>0$ directly from the mass bound along
a subsequence.

## Fixed-width pools

Let *d* ≥ 0 be an integer, $s_k=\max(0,k-d)$ and $B=b^d$. There are at
most *d* free positions per slot, so the common dimension is zero.
The following prime theorem supplies infinitely many choices even in
this regime.

**External input, checked 22 December 2026.** D. H. J. Polymath,
*Variants of the Selberg sieve, and bounded intervals containing many
primes*, [arXiv:1407.4897v4, pp. 1–2, Theorem 1.4(ii)](https://arxiv.org/pdf/1407.4897v4)
and [Research in the Mathematical Sciences 1, 12 (2014), Theorem 4(ii)](https://doi.org/10.1186/s40687-014-0012-7).
Both versions give the unconditional bound below for the primes $q_n$
in increasing order. The [journal erratum](https://link.springer.com/content/pdf/10.1186/s40687-015-0033-x.pdf)
adds reference identifiers.

```math
\liminf_{n\to\infty}(q_{n+2}-q_n)\le398130 .
```

If only finitely many spans were at most 398130, integrality would give
an eventual lower bound of 398131. Thus arbitrarily late triples of
consecutive primes have the required span.

For $B>398130$ take such a triple starting at $x\ge B$. In fact a span
**at most** *B* suffices. With $u=\lfloor x/B\rfloor$, its maximum is
at most $x+B<(u+2)B$. Thus among the half-open intervals
$[vB,(v+1)B)$ only those indexed by *u* and $u+1$ can occur. A point
on a boundary goes to the right. Two primes share an interval. Above
or at *B* every power of *b* separating lengths is a multiple of *B*,
so that interval lies in one length class and the two primes share
the prescribed prefix. The triple itself may cross a length boundary.
Arbitrarily large starting primes force infinitely many distinct
nonsingleton pools because each pool is finite. This proves almost sure
transcendence, in particular for $10^6$, with no assertion of minimality
or of a bound on the next qualifying pool.

**Controls and first open step.** A short pair alone could straddle a
boundary, as 19 and 23 do for width ten. With one free binary digit
every pool is contained in $\{2u,2u+1\}$ and only the pair 2, 3 can
give a choice. With one free decimal digit the unresolved question is
whether infinitely many integers *u* have at least two primes among

```math
10u+1,\quad 10u+3,\quad 10u+7,\quad 10u+9 .
```

Beyond the first decade this is exactly the criterion, since all other
last digits preclude primality. Equivalently one of the six fixed
pairs must occur infinitely often. It would imply infinitely many
consecutive gaps at most eight. An unaligned small-gap bound would
still need an alignment argument. Neither this step nor the arithmetic
nature of the single increasing-order sum follows from an almost sure
statement. The comparison concerns continuing sums only, with no
conclusion about a concatenation obtained by cutting off the tails.
