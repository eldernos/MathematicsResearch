# Perfect families of reciprocal-prime orders

**Verdict — proved as written.** For every permitted prefix length, tolerance and pair of sparsity programs, one computable Cantor family works simultaneously for all streams. Its losses and its sums are each algebraically independent over $\mathbb Q(U)$. Every irrational element of the field generated over $\mathbb Q$ by the losses is Liouville. The proof gives the numerical conclusions of C2 and C3. Its swap schedule need not give the one-sign increments specified in C3. A separate construction below gives those as well.

**Paper proof with External input.** Independent model audit of [Perfect.md](../../notes/phase87/Reciprocal/Perfect.md) at `01cc8df8de21d4720a3079207994dd3e83a45946`, using the conventions of [Construction.md](../../notes/phase87/Reciprocal/Construction.md) and [dispatch C1–C3](../../docs/phase87-dispatch.md#c--computable-transcendental-neighbors-and-the-published-reciprocal-theorem). Cross-model review is not independent human peer review.

## Dependencies and scope

| Obligation | Assessment | Decisive check |
| --- | --- | --- |
| Supply of pools | Passed, external theorem | An integer liminf for triples gives arbitrarily late witnesses. |
| Common reserve and all cuts | Passed | Charge both slots of each reserved pair before knowing any stream. |
| Effective polynomial avoidance | Passed | Certify a surviving coefficient, then a grid point, then an entire continuation box. |
| Perfectness and both independence claims | Passed | Separate finite prefixes and use a field automorphism of the polynomial ring. |
| Rational functions of losses | Passed | A common multiple suffices before reduction. Irrational convergence forces reduced denominators to escape. |
| One-sign schedule for every pair | Outside the stated theorem | Coding bits can reverse the sign of later increments. See the variant below. |
| Classification of the natural sum or a Liouville claim for individual final sums | Out of scope | The rational approximants are for losses. |

The only prime-distribution input feeds the reserve. The reserve supplies both the finite choices for avoidance and the simultaneous approximation estimates. Avoidance supplies irrationality for the field argument. There is no dependence on the algebraic status of the natural sum, on the pair theorem's isolation algorithm or on finite samples.

### Source check

On 2026-12-22 I checked D. H. J. Polymath, *Variants of the Selberg sieve, and bounded intervals containing many primes*, [arXiv:1407.4897v4, pp. 1–2, Theorem 1.4(ii)](https://arxiv.org/pdf/1407.4897v4) against the [published article, Background and Theorem 4(ii) in the HTML](https://link.springer.com/article/10.1186/s40687-014-0012-7). Both give the unconditional bound

~~~math
H_2=\liminf_{n\to\infty}(p_{n+2}-p_n)\le398130.
~~~

If only finitely many spans were at most 398130, the eventual lower bound would be 398131. Above $10^6$ every decimal length boundary is itself a multiple of $10^6$. A triple of the indicated span meets at most two half-open million-wide intervals, even across a power of ten. Two primes therefore share both keys. The pools are finite, so their first slots are unbounded. A pair alone could straddle an edge. No effective onset, gap conjecture or claim of minimal width enters. This verifies the cited implication without redoing the sieve computations. No source copy was retained.

## Checks on the pinned proof

**Inputs and cuts.** Take $m\ge0$ integral, rational $\varepsilon>0$, total computable nondecreasing natural-valued $L,B$ on positive integers, with $B$ unbounded. These are promises. The prefix consists of the first $m$ primes in increasing order. If the prefix ends inside a pool, skip that entire pool. Mandating an arbitrary earlier reversal would already cost a fixed positive amount.

For $s=S_{j-1}$ the two weights differ by $10^{-s}(1-10^{-k})$. Multiplying by the normalized reciprocal difference gives exactly

~~~math
g=\frac{(10^k-1)(q-p)}{10^{s+1}pq}.
~~~

For $2,3$ this is $3/20$. Equal lengths preserve every later weight, disjoint transpositions preserve multiplicities, and absolute convergence allows summation. Any subset of the remaining gains costs at most the corresponding natural tail, bounded by $(10/9)10^{-s}$ from slot $j$. Thus the first guard controls the whole loss and the next guard controls the whole residual. In particular $g_{i+1}<g_i/4$ and $D_i\ge1/g_i$ by integrality. Every search terminates since all current tests eventually hold and complete pools are computably enumerable.

At a cut $N$ let $i$ be the last reserve index started by then. The union count is at most $2i\le B(j_i)\le B(N)$, including $N=j_i$. Before the first start it is zero. A changed slot of rank $r$ belonging to pair $i$ satisfies $r\le2i$ and hence $c_r\ge j_i>L(2i)\ge L(r)$. This survives every deletion of unused pairs, even arbitrarily long zero budgets. The forced swap at each stage makes the loss positive and the actual changes infinite even on the all-zero path.

**Unknown coefficient relations.** Rational heads and the geometric bound give a computable name for $U$. For each arity collect the coefficients in $\mathbb Z[T]$ before testing them. For any integer polynomial $f$, the test $f(T)Z+1$ must be admitted even if $f(U)=0$, whereas $f(T)Z$ must then never block the queue. Rational interval sums and products enclose the true result and converge on each fixed expression as the input widths shrink. The finite diagonal schedule therefore admits exactly the tests with some nonzero specialized coefficient in the limit. Clearing scalar and polynomial denominators multiplies a nonzero polynomial over $\mathbb Q(U)$ by a nonzero value at $U$. No enumeration of valid fractions or decisions of equality at $U$ are needed.

**Finite stage.** Start with the empty word. Each parent has two children, giving $2^n$ nodes altogether. Distinct-node substitution is injective on monomials. A repeated node could kill $Z_1-Z_2$. The product over ordered injections is nonzero in a polynomial ring over a field. Count degree with multiplicity over all factors, including repeated uses of one description. Excess arity contributes no factor. Constants and the empty product work with $d=0$ and a singleton grid. For each variable the grid has more points than its degree. Successive univariate root bounds force a polynomial vanishing on that grid to be zero. The alternatives for different histories never compete for physical slots in a single order.

At least one evaluation excludes zero at some finite precision. Testing all points at each precision avoids waiting on a zero. Fix that point. Natural padding leaves the head fixed, and the bound from the next reserve pair tends to zero. Evaluating the same finite expression with shrinking offset and rightward loss intervals eventually excludes zero on the entire box. Containment suffices even when occurrences of the same variable are treated independently by interval arithmetic. All descendants inherit the exclusion. For each finite tuple of distinct streams take a stage after both separation and admission. There is no need for one common separation stage for all tuples.

**Outputs.** The first differing bit gives a loss gap greater than $3g_i/4$ at its coding pair $i$, regardless of later choices. Stage lengths are common and computable without the input stream. After $n$ stages at least $2n$ reserve pairs are fixed, so agreement on $n$ bits bounds the variation by $2^{-2n}$. Simulation through the queried slot decides its prime. A real enclosure for either output can be refined past any fixed radix boundary test since both outputs are transcendental. This gives uniform computation for the single-one sequence, and oracle computation in general. In fact the coded bits are recoverable from the order and also from either real on its image by separating the two sibling intervals. Compactness gives closed images and changing arbitrarily late bits rules out isolated points.

Over $\mathbb Q(U)$ the substitution $Z_j\mapsto U-Z_j$ is its own inverse, so the two families separately pass every nonzero polynomial test. Joint independence would fail already by $X_\alpha+Y_\alpha-U=0$. The argument makes no inference of irrationality for $U$.

**Denominators.** Any field expression involves finitely many streams. Merge repetitions and write it as $A/C$ over the integers. An element outside $\mathbb Q$ requires a nonconstant rational function. Independence excludes $C(Y)=0$ and $bA(Y)-aC(Y)=0$ for every rational $a/b$ with $b\ne0$. Early truncations may hit poles. Eventually $|C|$ is bounded below on a closed box around $Y$ containing all later truncations. One can avoid derivatives by telescoping each monomial on this box and using

~~~math
\frac{A(Y)}{C(Y)}-\frac{A(V)}{C(V)}
=\frac{(A(Y)-A(V))C(V)+A(V)(C(V)-C(Y))}{C(Y)C(V)}.
~~~

For $V=Y^{(i)}$ the absolute error is positive by irrationality and at most $K2^{-i}D_i^{-i}$. With $e=\max(\deg A,\deg C)$, both $D_i^e A(V)$ and $D_i^e C(V)$ are integers. Thus $1\le q_i\le |D_i^e C(V)|\le K'D_i^e$ after reduction. These are common multiples and upper bounds, with no claim of lowest terms for the heads or monotone growth. A bounded interval contains only finitely many rationals with denominator at most any fixed bound. Convergence to an irrational excludes each such finite set eventually, including denominator one. For every fixed positive integer $a$, multiplying the error by $q_i^a$ gives at most $K(K')^a2^{-i}D_i^{ea-i}\to0$. This proves the asserted Liouville property even with repeated early approximants. It applies to $X_\alpha-X_\beta=Y_\beta-Y_\alpha$ for distinct streams. Adjoining $U$ would change the assertion.

## Independent variant with one-sign differences

This is a separate paper argument for review. It strengthens the schedule and avoids the product grid. In the pinned construction, streams beginning with 01 and 10 give opposite signs at the first two coding pairs. Dominance fixes the sign of the limit but does not forbid that reversal.

At level $n$ sort the $M=2^n$ words lexicographically. On a fresh pair allow a swap on exactly a suffix of this list. First use one fresh pair for each suffix starting at $r=1,\ldots,M$. The first forces a common swap and every two distinct nodes are separated by a positive increment at this level. Descendants inherit earlier indicators. Every pair of ordered distinct streams now has infinitely many strict increments of the same sign.

Handle the finitely many admitted tests on distinct nodes **one at a time**. For the current rational heads $h_j$ substitute

~~~math
Z_j=h_j+\sum_{r=1}^j t_r,\qquad 1\le j\le M.
~~~

This triangular affine change is invertible by first differences. The lifted test stays nonzero. Specialize the $t_r$ successively. If the current formal degree in $t_r$ is at most $b$, consider the next $b+1$ distinct gains. Some choice leaves a nonzero polynomial in the remaining variables, since one nonzero coefficient viewed as a polynomial in $t_r$ has at most $b$ roots. Search all choices and remaining coefficients in parallel by intervals at $U$. Use the winning pair on suffix $r,\ldots,M$ and leave the other candidates natural. This works also for a constant test. After the last specialization pad to certify this test for all future tails. Earlier certificates survive, and every stage is finite.

For any two streams take the $h$-th strict difference increment at reserve index $i$. The positive head difference in loss order has reduced denominator $Q_h$ dividing $D_i$. All later contributions have the same weak sign and infinitely many are strict. Thus the residual is positive and smaller than

~~~math
2^{-i}D_i^{-i}\le\min(2^{-h},Q_h^{-h}).
~~~

This recovers even the C3 guard simultaneously for every pair. The reserve still pays for the union, and the same field proof applies. The specialization argument also works over the field generated by any **given uniformly computable sequence** of reals containing $U$, by enumerating finite lists of parameter indices and using joint enclosures. The Liouville conclusion still uses rational coefficients only.

## Editorial recommendations and checks

No mathematical correction is required for the stated conclusions. In lines 15, 89–90 and 101–111 of the pinned note, specify the **natural** prefix, two children **per parent**, and a degree sum **over ordered occurrences**. Describe the two-choice linear example as one linear factor before forming the product. In a summary distinguish the one-sign C3 construction from the field conclusion, and say explicitly that the two sets are independent separately.

I checked the pinned files with `git show` and compared the source clauses above. The controls here are exact paper deductions. No finite run, Lean verification, novelty assessment or independent human review is claimed. If the variant is adopted, the first recheck should track the suffix indicators through a split and through each specialization, including the all-node suffix.
