# The original LS-44 class zero

**Paper proof and open question.** Here $W_0$ is the class-zero sum
from the original [zero-background LS-44 selector](../../phase85/Efficient/README.md)
at the dispatch pin, with lexicographically first minimizers and no
reserved blocks. It is absolutely normal and transcendental by LS-44.
There is an effective near-first-power separation for denominators
dominated by powers of three, together with a much smaller effective
separation at all heights. An ordinary finite irrationality exponent
for this fixed $W_0$ remains open here.

## 1. The inherited cutoff with its denominator range

Write $q=3^a u$ with $3\nmid u$. Take $a\ge3^{1728}$ and choose $r$
by $N=3^r\le a<3N$. Let $L_r=\lceil128N/r\rceil$.
For $u\le r$, the scalar row supported at label zero with entry 1
is tested in ternary at frequency $h=u$. Its first difference with
its initial entry is at label 1. Thus $w\ge2$ admits the witness.
For $r\ge1728$, $K=\lfloor r^{1/3}\rfloor\ge12$ and
$120u\le120(K+1)^3\le3^K$ by checking $K=12$ and using successive
ratios. Both this admission and the frequency cap persist at $r+1$.
The same deduction applies whenever the height, width and inclusion
conditions of [LS-65 §1](../../phase87/Separation/Linear.md#1-statement-and-numerical-choices)
hold for $X=uW_0$ at both stages.

That theorem bounds the modulus of the mean of $e(3^n uW_0)$ by
$15/16$ on each interval of at least $L_r$ starts in the shell.
If $|3^a uW_0-p|\le3^{-L_r-2}$, then all turns on $[a,a+L_r)$
are within $1/27$ of integers. Their real parts exceed $15/16$.
Use this contradiction whenever the interval fits. Otherwise use
$[3N,3N+L_{r+1})$ and apply the same argument to the integer
$3^{3N-a}p$, losing fewer than $L_r$ shifts. For all integer $p$,

$$
|W_0-p/q|>q^{-1}3^{-L_r-L_{r+1}-2}
\ge q^{-1}3^{-512a/r-4}.
$$

The proof uses the original LS-44 all-prefix centered estimate and
the ternary block interchange and mesh estimate of LS-65. The larger
range from the signed base-$K$ digit template in LS-65 also works
here. For example, using a binary length
$t\le c(\log r)^{3/2}$ for $u$, with a sufficiently small absolute
$c>0$, its explicit $r_k$ is at most $r$ for large $r$ and persists.
These cases give $q^{-1-o(1)}$ along the specified restricted ranges.
When $u=1$, the extra precision beyond the ternary depth $a$ is
$O(a/\log a)$ with effective constants.

For arbitrary $q$ instead apply the integer-separation statement
of LS-65 §1 to $X=qW_0$ and divide by $q$. The height is $q$
regardless of $p$. For instance the projection gives the completely
explicit $|W_0-p/q|>q^{-1}2^{-3\cdot3^{\max(6,q)^3}}$.
With $t$ now the bit length of $q$, the compressed stage in that
statement is at most $2^{O(t^{2/3})}$ and the precision is at most
$3\cdot3^{2^{O(t^{2/3})}}$ bits. These exponent bounds refer to bit
precision, not to powers of $q^{-1}$. For a prime $q\ne3$ the
valuation $a$ is zero and the shifted-shell argument cannot start
there. To prove any finite exponent by a first escape of
$\{3^n qW_0\}$ from a fixed neighborhood of the integers one would
need that escape by $O(\log q)$ shifts. This puts the available
shell indices at $O(\log\log q)$. A direct projection admitting $q$
as the product of a common harmonic and a column requires either
$q\le r$ or $q\le K$ for primes. The signed digit template as used
in LS-65 requires both $q<K^k$ and $k=O(\sqrt{\log r})$.
Neither covers this deadline. This is the first loss in that proof
even for off-radix primes.

## 2. What actual prefixes can certify

For an odd cut $t$, compute the exact reduced prefix $S_t=A_t/D_t$
of the original sum and let $v>t$ be its next occupied slot.
One has the closed interval $[S_t,S_t+(9/8)a_v]$, or can use
$t+2$ in place of $v$ without examining future labels. A fixed
$q$ grid intersects it exactly when the ceiling of its lower
endpoint times $q$ is at most the floor of its upper endpoint times
$q$. To test a distance margin, enlarge this interval by the desired
radius before the same check. This takes one floor and one ceiling,
without enumerating the grid. Knowing the next occupied slot permits
adding $a_v$ to the lower endpoint as well. This exact test eventually
succeeds for each fixed $q$ by irrationality and interval convergence.
The result needed for an ordinary exponent is a uniform cut at
$t=O(\log q)$ with exclusion at distance $q^{-C}$ for some fixed $C$.

The consecutive-cut control uses actual all-zero labels through
slot 7. At cut 5, $70/101$ survives the upper-tail enclosure.
At cut 7 it lies strictly below the new sum. The $13$-grid is already
excluded at cut 5. With the geometric tail at $t+2$, intervals are
nested as the cut advances. In particular, if $t+2$ is occupied,
$a_{t+2}+(9/8)a_{t+4}<(9/8)a_{t+2}$. Comparing these two distinct
nearby prefix approximants via these intervals therefore reduces
to the later interval. Their separation is the known contribution
of the intervening slots and gives no extra exclusion for a surviving
grid point. An improved argument could instead use congruences for
the exact numerators and the actual next occupied coefficients to
force the grid point out within the required precision.

There is an obstruction on actual LS-44 shell starts to a
denominator-only replacement of the grid test. For every shell
$r\ge216$, the first block is identity because every retained start
has its first block in the lower disclosure. Thus slot $m=N=3^r$
carries zero, and the next class-zero slot occurs at or before
$m+4w-2$ in the second complete block. The term at $m$ is
$2/3^{m+r}$. Every earlier odd $n<m$ has $v_3(n)\le r-1$ and
denominator valuation at most $m+r-3$. Consequently the reduced
denominator at this actual cut has $v_3(D_m)=m+r$, with no cancellation
at its highest power of three. The true positive tail satisfies

$$
D_m(W_0-S_m)\ \ge\
\frac{2m}{m+4w-2}3^{-4w+2}.
$$

In particular, for primes $q>\max(m,3^{4w})$, the tail itself exceeds
$1/(qD_m)$. For such primes $q$ is coprime to $D_m$ since each
denominator factor other than 3 comes from a slot at most $m$.
The lattice threshold $1/(qD_m)$ is the generic lower bound on
$|S_m-p/q|$. It cannot certify exclusion by being larger than the
tail at these cuts. This says nothing about whether the actual
residual $pD_m-qA_m$ is close to zero or much larger for any such $q$.
It also leaves open exclusion at displaced cuts or using the signed
residual. In particular it is no obstruction to a finite exponent
for the number itself.

Labels through slot $t$ cost $t^{7+o(1)}$ bit time from a cold start
by LS-44 §4. In a history pass the prefix denominators divide
$3^t\operatorname{lcm}(1,\ldots,t)$ and have $O(t)$ bits by
[LS-66 §4](../../phase87/Separation/Dominance.md#4-guards-and-actual-work).
The grid comparisons on enclosures use words of
$O(t+\log q)$ bits, with a fixed number of rational divisions and
comparisons per selected cut. Constructing the history is separate
from this arithmetic. For absolute error $2^{-n}$, a slot cutoff
$t\ge n+2$ suffices with an extra fractional rounding bit. Checking
all given numerators up to an exponential height is not part of this
single-grid test. Neither termination of the exact grid exclusion
nor polynomial work in a supplied slot establishes a logarithmic
slot deadline.

## 3. Controls and the next implication

- **Late birth.** The LS-44 label $i\ge1$ first appears at the start
  of shell $[3(i+1)]^3$ or within its first complete block, according
  to its position in the identity permutation. The first possible
  slot grows without bound. For fixed $q$, $qW_i\to0$ as $i\to\infty$
  by the same geometric envelope. A separation bound uniform in
  the label fails even at $q=1$. Early's label 1 also supplies an
  actual close nonzero rational with denominator $12081707949465$
  and error equal to its tail from shell 216.
  [Phase 87 dominance controls](../../phase87/Separation/Dominance.md#5-actual-selectors-and-replay)
- **Absolute normality alone.** Becher, Heiber and Slaman construct
  a computable absolutely normal Liouville number. Their §1 theorem
  has every integer base and unbounded rational approximation
  exponents. It therefore rules out a general transfer from
  computability and full absolute normality to a finite exponent.
  Its nested dyadic intervals have no claim about the labels of the
  original LS-44 partition.
  [Primary text](https://math.berkeley.edu/~slaman/papers/liouville.pdf)
- **Different selector.** The new reserved first permutation moves
  label zero away from slot 9, with later total mass less than $a_9/8$.
  Hence $W_0-\widetilde W_0>7a_9/8$. The effective exponent result
  is about the new number.

The next discriminating test for the fixed number is a signed residual
bound using the actual LS-44 labels on consecutive cuts near $C\log q$
for unrestricted $q$, beginning with primes coprime to three. The
threshold must follow from the choices of that stream at those
slots. Finite prime-grid exclusions can test the proposed residual
inequality but do not supply its uniform form.
