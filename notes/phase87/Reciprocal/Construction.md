# Two computable transcendental orders with a Liouville difference

**Paper proof with an explicit external premise (C1).** The algorithm changes only adjacent pairs in the increasing list of primes. Even the **union** of the changed positions of the two orders can obey any prescribed computable, nondecreasing, unbounded budget. Both sums are strictly below the natural value and as close to it as requested.

[Construction and finite checker](construct.py) · [Expected output](expected.txt) · [Phase 87 brief](../../../docs/phase87-dispatch.md#c2--construct-a-deterministic-transcendental-number)

## Statement

Write $p_j$ for the $j$-th prime in increasing order, $k_j$ for its decimal length and $S_j=\sum_{h=1}^j k_h$, with $S_0=0$. A pool is a nonempty consecutive group of primes with the same pair of keys

$$
\left(k_j,\left\lfloor p_j/10^6\right\rfloor\right).
$$

Thus the intervals are left closed and right open, split at every length boundary. Only the last six digits are free for primes longer than six digits. An order $z$ permutes within pools, with one occurrence of each prime. Define the continuing sum and its natural value by

$$
U(z)=\sum_{j\ge1}10^{-S_{j-1}}\frac{10^{k_j-1}}{z_j},
\qquad U_*=U(p).
$$

**External input.** Take from C1 that arbitrarily late pools contain at least two primes. This is exactly the late-pool premise needed below. The [C1 brief](../../../docs/phase87-dispatch.md#c1--audit-and-formalize-the-existing-claims) assigns its derivation from the bounded span of prime triples to the separate source audit. We use neither an effective threshold from that theorem nor a distribution assumption on primes within a pool.

**C2 and C3.** Given any integer $m\ge0$, rational $\varepsilon>0$, total computable nondecreasing $L:\mathbb N_{>0}\to\mathbb N$ and total computable nondecreasing unbounded $B:\mathbb N_{>0}\to\mathbb N$, one algorithm produces two computable orders $x,y$. They agree with increasing prime order through slot $m$. Each uses infinitely many disjoint swaps of the first two primes of distinct pools. Writing $X=U(x)$ and $Y=U(y)$, we have

$$
U_*-\varepsilon < Y < X < U_*.
$$

Both $X$ and $Y$ are transcendental and $X-Y$ is a positive Liouville number. In particular either output solves the single-order problem. If $c_1<c_2<\cdots$ list the slots where **at least one** order differs from increasing order, then

$$
c_r>L(r),\qquad \#\{r:c_r\le N\}\le B(N)\quad(N\ge1).
$$

These conclusions hold separately for each order by monotonicity. A proposed lower bound without monotonicity can first be replaced by its running maximum. The functions are supplied by programs satisfying the stated promises. There is no test for the promises in the algorithm.

[GF-595](../../phase80/Primes/README.md) concerns almost-sure normality for much freer permutations. [GF-600](../../phase81/Primes/README.md) describes dimensions for proportional prefix lengths. Here the number of free digits stays bounded. Even an atomless law giving almost-sure transcendence would allow every computable outcome to be exceptional. The construction explicitly excludes algebraic values, while controlling the difference of the two outputs. It uses no randomness or dimension estimate.

## Exact local choices

After any $J$ slots, let $V$ be their exact sum and put $s=S_J$. Every continuation lies in the closed interval

$$
[V,V+W(s)],\qquad W(s)=2\cdot10^{-s}.
$$

Indeed each normalized reciprocal is at most one, and successive weights decrease by a factor at most $1/10$. The tail is positive and at most $(10/9)10^{-s}<W(s)$. Two free tails at this cut differ by less than $W(s)$, even if their earlier heads differ. The same bounds apply after any partial pool.

At a pool starting after $s$ digits, write $p<q$ for its first two primes of length $k$. Subtracting the reversed contribution from the natural one gives

$$
d=10^{-s}(1-10^{-k})10^{k-1}(1/p-1/q)
 =\frac{(10^k-1)(q-p)}{10^{s+1}pq}>0.
$$

Equal lengths leave all later weights unchanged. Absolute convergence therefore permits summing these losses over any disjoint chosen pairs. Common swaps have exactly zero effect on $X-Y$, even if earlier heads differ.

### A list of algebraic targets

Use integer polynomials $f(t)=\sum_{j=0}^n a_jt^j$ of positive degree and rational endpoints $a<b$. Retain a triple only if $f(a)f(b)<0$ and

$$
|f'(a)|>(b-a)\sum_{j=2}^n j(j-1)|a_j|\max(|a|,|b|)^{j-2}.
$$

The sum bounds the second derivative in absolute value, so $f'$ keeps a strict sign throughout. There is exactly one real root inside. At height $h=1,2,\ldots$ try degrees through $h$, coefficients of magnitude at most $h$ with nonzero leading coefficient, and endpoints $u/h,v/h$ with $|u|,|v|\le h^2$. Each height costs finite work. Every real algebraic number is a simple root of some integer polynomial, by separability of its minimal polynomial in characteristic zero. Shrinking rational brackets around that root eventually satisfy both tests. They can have a common arbitrarily large denominator by scaling, including when the root itself is rational. This proves coverage and an infinite enumeration. Repetitions are harmless.

Bisect by exact signs, keeping a singleton forever on a zero midpoint. Endpoint roots in initial tests are rejected. The implementation prepends two certified triples for reproducibility, the positive root of $10^7t^2-2868329$ on $[1/2,3/5]$, then zero on $[-1,1]$ for $f(t)=t$.

### One exclusion in either coordinate

At a fresh eligible pool, compare keeping the whole pool natural with exchanging its first pair. Apply the same alternative to **both** orders, using the past of the coordinate under test. Finish the pool and reserve further whole natural pools identically in both candidates until the final digit count $s'$ satisfies $4W(s')<d$. This terminates since $d>0$ is known and $s'$ grows without bound. The two full closed intervals for that coordinate have left endpoints differing by $d$ and lengths $W(s')$. Their separation exceeds $3d/4$.

Refine the target bracket until it is strictly disjoint from at least one closed interval. Once its length is below their separation it cannot meet both. Keep a disjoint candidate, preferring natural if both pass, and freeze its entire reserved segment. Mere contact at an endpoint does not certify exclusion. Later choices always stay inside the chosen enclosure.

The code also tries this test after each successive slot of the two proposed histories, starting at slot one, bisecting on each failure. Such a shorter enclosure contains every continuation of its prefix, including the proposed full segment. On early success the code still freezes that segment. At full depth it keeps bisecting if necessary. This gives a definite tie rule and often avoids computing very large exact heads.

## Schedule, guards and effectiveness

Initially both histories are empty, the changed-slot count $c$ is zero and the difference guard is $\varepsilon$. For every target in order, numbered $i=1,2,\ldots$, perform the four operations below on **separate** fresh pools, proceeding forward. For every operation scan whole pools in order, freezing skipped pools naturally in both histories. Require two or more primes and, for first slot $n$, require

$$
n>\max(m,L(c+2)),\qquad B(n)\ge c+2.
$$

1. **D** additionally requires $W(S_{n-1})$ strictly below the current guard. Keep this pool natural in $x$ and reverse just the first pair in $y$. Add $d$ to the previous partial difference, initially zero, and reduce the result to $R_i=P_i/Q_i$ with $Q_i>0$. Set the guard for the **next D** to $\min(2^{-i},Q_i^{-i})$.
2. **X** excludes target $i$ in the first coordinate by the common choice above.
3. **Y** excludes the same target in the second coordinate using its own updated past, again by a common choice.
4. **F** reverses the first pair in both orders unconditionally.

After each operation increment $c$ by two if either order moved, otherwise leave it unchanged. All other slots remain natural. Before an actual swap the guard on $n$ pays for both changed slots, including at the cut immediately after its first slot. Monotonicity of $B$ preserves the bound through every intervening cut. The same lower bound at the first slot covers both indices $c+1,c+2$. Arbitrarily long initial stretches of zero budget cause only delays. Counting proposed choices as actual changes would miss the possibility of always retaining the natural orientation during exclusions. F forces infinitely many genuine swaps in both orders independently of those decisions.

For fixed $c$ and fixed positive difference guard, all numerical eligibility tests hold eventually. Enumerate primes and complete pools by finite sieving of each length and aligned interval. The external premise guarantees a qualifying pool after every starting point. Hence each search, buffer, isolation and round terminates, with no oracle for prime gaps or the natural sum. Frozen pool ends advance without bound, so simulating up to any queried slot decides both primes there. Every pool remains a permutation, including when $m$ falls inside it. The initial D guard bounds the entire variation from natural order by less than $\varepsilon$. Positivity of the swap losses and F give $X<U_*$, and D gives $Y<X$. Permanent exclusions in the two separate tests prove individual transcendence.

A Cauchy name follows by computing a head with $W(S_J)<2^{-t}$ for requested precision $t$. For any integer radix $g\ge2$ and digit depth $r$, continue until both endpoints give the same floor after multiplication by $g^r$. This terminates because the limit is transcendental and cannot be a grid endpoint. The construction is computable in the unbounded-resource sense. No practical runtime, uniform bound over input programs or efficient digit algorithm follows.

## The residual after a difference swap

Put $\Delta=X-Y$. Between D operations the termwise contributions are identical. At the cut just **before** D number $i+1$, the head difference is still $R_i$. The next D contributes a strictly positive loss and all later difference contributions have that sign. Applying the two-tail bound at this cut gives

$$
0<\Delta-R_i<W(S_{n-1})<\min(2^{-i},Q_i^{-i}).
$$

Bounding just the next swap would not bound the whole residual. Here $R_i$ are strictly increasing distinct rationals in a bounded interval. For each fixed denominator bound there are only finitely many such rationals, so $Q_i\to\infty$ even without monotonicity. A term with $Q_i=1$ causes no problem, since the guard still includes $2^{-i}$ and eventually $Q_i\ge2$. In fact all orders here have values below one, since the first contribution is at most $1/2$ and the rest at most $1/9$.

If $\Delta=A/C$ with positive integer $C$, distinctness from every $R_i$ gives $|\Delta-R_i|\ge1/(CQ_i)$, contradicting the guard once $Q_i^{i-1}>C$. For every fixed positive integer exponent $h$, all sufficiently late $i>h$ therefore give distinct approximations of the irrational $\Delta$ with error less than $Q_i^{-h}$. This is the Liouville property. The difference alone would leave open which coordinate is transcendental.

## Finite certificate and scope

Run from this directory on a clean LF checkout with Python 3.11 or later.

~~~sh
python3 -I -B construct.py > normal
python3 -I -B -O construct.py > optimized
cmp expected.txt normal
cmp expected.txt optimized
~~~

For individual slots, import `slots` from [construct.py](construct.py) and iterate the pairs. The sparse run begins as follows.

~~~python
from fractions import Fraction
from itertools import islice
from construct import slots

pairs = slots(5, Fraction(1, 10000), lambda r: 2*r, lambda n: n//10)
print(list(islice(pairs, 24, 28)))  # slots 25 through 28
~~~

**Finite certificate.** With $m=0$, $\varepsilon=3$, $L=0$ and $B(n)=n+1$, a second full sieve checks the first nine pools through all primes below four million. The first D has $R_1=3/20$. The first X test chooses the common swap of 11 and 13 after 13 bisections. Independent exact endpoint signs put the target strictly between the two complete X enclosures at slot 25 and above both subsequent Y alternatives. Y keeps 101 and 103 in place. Direct two-term sums check all three D updates and the later D cuts against the preceding reduced denominators. The output records bit lengths and SHA-256 of each positive denominator in minimal unsigned big-endian bytes.

The sparse example changes just slots 26, 27, 9593 and 9594 in the union through slot 78498. Separate tests make each of the four input constraints individually binding. Synthetic checks cover endpoint rejection, a rational midpoint, a short pool requiring an extra frozen pool, denominator cancellation and a unit denominator. These are finite checks only. Cross-model review is not independent human peer review.

**Limits and next question.** The fixed prefix is the first $m$ natural slots. An arbitrary imposed reordering need not permit arbitrary proximity, since a fixed early reversal already costs its positive loss. No normality or individual Liouville property is claimed. Even irrationality of $U_*$ stays open here. For fewer free digits the first missing input for this method is an infinite supply of nonsingleton pools at that width. In particular the argument does not settle one free decimal digit or assert that six is minimal.
