# A perfect family of sparse orders with simultaneous rational approximations

**Paper proof.** Use the decimal slots, half-open pools, prefix length
$m$, tolerance $\varepsilon$, lower bound $L$, and budget $B$ of
[the pair theorem](Construction.md). The only prime-distribution premise
here is the same one, that arbitrarily late pools are nonsingletons.
Write $U$ for the natural continuing sum. This is an extension of the
pair theorem, independent of its proof. The construction below needs no
classification of $U$.

## Statement

There is a computable continuous map from binary streams $\alpha$ to
orders $z(\alpha)$, with pairwise distinct sums $X_\alpha$. It preserves
the prescribed natural prefix. The union of the changed positions **over
all streams** obeys the two sparsity bounds. Each order makes infinitely
many disjoint adjacent swaps, within the allowed pools. Put
$Y_\alpha=U-X_\alpha$. Then

1. $0<Y_\alpha<\varepsilon$. The losses form a perfect set algebraically
   independent over $\mathbb Q(U)$. The same is true of the values
   $X_\alpha$ by the invertible change $X=U-Y$ over this field.
2. Every member of $\mathbb Q(Y_\alpha:\alpha\in\{0,1\}^{\mathbb N})$
   outside $\mathbb Q$ is Liouville. In particular every difference of
   distinct values is Liouville up to sign. This field assertion is over
   the rationals, **without** adjoining $U$.
3. Taking the streams with a single one, in successive positions, gives a
   uniformly computable infinite sequence. The assertion for arbitrary
   streams is relative to their bits. It does not make uncountably many
   outputs computable.

Here algebraic independence means that every finite tuple at distinct
streams avoids every nonzero polynomial over the indicated field. The
two issues are different. Very sparse swaps force exceptionally close
rational approximations to *losses*. Polynomial avoidance also prevents
the original offset from cancelling the transcendence of the final sums.

## A single reserve of slots

A swap of the first pair $p<q$ of a pool of length-$k$ primes, starting
at slot $j$, decreases the sum by the positive rational

~~~math
g=10^{-S_{j-1}}(1-10^{-k})10^{k-1}(1/p-1/q).
~~~

Select a common sequence of such pairs by a forward search through
complete pools. Leave all other slots in natural order. For the $i$-th
pair require

~~~math
j_i>\max(m,L(2i)),\qquad B(j_i)\ge 2i .
~~~

Also require $2\cdot 10^{-S_{j_1-1}}<\varepsilon$. Write $g_i$ for
the gain just displayed and $D_i$ for the least common multiple of the
first $i$ reduced gain denominators. When choosing the next pair require

~~~math
2\cdot 10^{-S_{j_{i+1}-1}} <
   \min(g_i/4,\, 2^{-i}D_i^{-i}).
~~~

All comparisons are rational. Simultaneous satisfaction eventually
holds at every late enough nonsingleton pool, so this defines an infinite
computable reserve. Any tail of remaining losses after $i$ is bounded by
the left side, since the natural tail from the next chosen slot is less
than $10^{-S_{j_{i+1}-1}}\sum_{h\ge0}10^{-h}$. This gives both a
modulus and dominance at the first differing binary choice. In particular
all gains are distinct and $D_i\to\infty$, because $D_i g_i$ is a positive
integer while $g_i\to0$. Every subsequence of the reserved pairs
satisfies the two budget constraints, by counting both positions of
every reserved pair and using monotonicity.

## Avoiding polynomials when the status of the offset is unknown

One can compute nested rational enclosures for $U$ of diameter tending to
zero, by natural partial sums and the same geometric tail bound.
Enumerate integer polynomials $P(T,Z_1,\ldots,Z_l)$ for all positive
arities $l$, collecting coefficients of identical $Z$ monomials. Admit
one as soon as some coefficient, a polynomial in $T$, has an interval
evaluation at $U$ excluding zero. At stage $n\ge1$ use only the first
$n$ descriptions and the first $n$ refinement levels, retaining all
past admissions. This finite procedure never waits for a vanishing
coefficient. Every $P(U,\cdot)$ that is not the zero polynomial is
eventually admitted. Clearing the finitely many nonzero denominators in
any polynomial over $\mathbb Q(U)$ shows that these suffice.

At the beginning of stage $n$, split each current node into two children per parent, together
indexed by all $2^n$ bit strings of length $n$. On the next reserved
pair use the new bit as the swap indicator. On the following pair swap
for everyone. All nodes have used the same number of reserved positions.
Their losses so far are rational, with distinct siblings separated even
after arbitrary continuation.

Use one variable per current node, representing its loss. Form the
product $F$ of every admitted polynomial evaluated at $U$ on every
ordered tuple of **distinct** current nodes of the required arity.
An empty product is one. Every substitution is an injection on variables
and the product is a nonzero polynomial over the real numbers. Let $d$
be the sum of formal degrees over all ordered occurrences before specialization,
an upper bound. Use the next $d$ reserved pairs as a common block. For
each node allow no further swap in this block or just one of the $d$
swaps. Adding each such loss to that node's earlier sum gives $d+1$
distinct rational choices. Different nodes are alternative histories,
so their choices are independent in this finite search.

The product cannot vanish on the entire Cartesian grid. Interpolation
in one variable at a time would force every coefficient to vanish.
For example, for a product consisting of a single linear test on two nodes the two choices at
each node already suffice. For the search at any stage, refine interval
evaluations on the entire finite grid in parallel until one excludes
zero. Use a fixed ordering to break ties at the first successful
refinement. This does not require an equality test in $\mathbb Q(U)$.

Keep this choice and pad by unused pairs (natural orientation for every
node) until the interval test still excludes zero **including every
possible subsequent tail**. More precisely, for each successive padding
length $a$ enlarge each chosen loss interval from a point to the right
by the reserve tail bound at the new cutoff, and use a $U$ enclosure
of precision tending to zero with $a$. Evaluate $F$ by interval sums
and products. The widths tend to zero by finitely many continuous
operations, and the central value is nonzero. Hence padding terminates.
The exclusion is permanent for that tuple of nodes and all its respective
descendants.

Any finite list of distinct streams has distinct prefixes from some
stage on. At a sufficiently late stage every specified nonzero test on
them is included. This proves independence. Each stage consumes at least
two pairs and uses only finitely many bits. Simulating stages therefore
decides any requested slot, and the common tail modulus gives a Cauchy
name. Transcendence ensures digit extraction by refining until an
enclosure avoids a radix boundary. There is no practical time bound.
Continuity and injectivity from compact Cantor space into the real line
give the asserted perfect sets.

## Rational expressions in losses

Fix distinct streams and a nonconstant rational function $R=A/C$ over
$\mathbb Q$ in their losses, with integer polynomial numerator and
denominator after clearing scalars. At the limit vector $Y$, $C(Y)\ne0$
and $R(Y)$ is irrational by independence. At reserve cutoff $i$ all
components of the truncation $Y^{(i)}$ have common denominator $D_i$.
For all sufficiently large $i$ the segment to $Y$ stays in a fixed
compact box disjoint from the poles. A derivative bound there gives

~~~math
0<|R(Y)-R(Y^{(i)})|\le K\,2^{-i}D_i^{-i}.
~~~

Put $e=\max(\deg A,\deg C)\ge1$. Multiplying top and bottom by
$D_i^e$ gives integer values with denominator in absolute value at most
$K' D_i^e$ by boundedness on the box. The reduced denominators $q_i$
therefore satisfy the same upper bound, and tend to infinity since the
approximants converge to an irrational number. For each fixed integer
$a>0$ the error times $q_i^a$ tends to zero, being bounded by
$K(K')^a 2^{-i}D_i^{ea-i}$. This proves the field assertion.

The method does not show that a single $X_\alpha$ is Liouville. In the
difference the common $U$ cancels exactly. Nor does independence over
$\mathbb Q(U)$ prove that $U$ itself is irrational. The [suffix variant](../../../reviews/phase87/C-perfect.md) can even arrange the same weak sign at every swap for every ordered pair of streams. This additional property requires a different schedule. Independence is asserted separately for the two sets, since $X_\alpha+Y_\alpha=U$. No frequency law or
priority claim is implied.
