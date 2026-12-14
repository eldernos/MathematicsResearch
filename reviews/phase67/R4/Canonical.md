# A reduced denominator fixes both offsets

**Theorem.** Take any real $x$, integer base $b\ge2$ and two equal length-$n$ words at offsets $0\le i<j$, with $j$ the least possible second offset for this length. Set
$$
q=b^j-b^i,\qquad p=\lfloor b^jx\rfloor-\lfloor b^ix\rfloor,\qquad p/q=P/Q
$$
in lowest terms with $Q>0$. Factor $Q=UV$ where $U$ is supported on the primes of $b$ and $(V,b)=1$. Then
$$
i=\min\{a\ge0:U\mid b^a\},\qquad j=i+\mathrm{ord}_V(b),
$$
with order one modulo 1. There is **no size condition on the cofactor**. The statement concerns every real number and includes negative numerators, terminating expansions and overlap.

**Proof.** Write $q=gQ$, $p=gP$. If $i>0$ and $b\mid p$, the digits in places $i,j$ agree by reducing the floors modulo $b$. Appending the original match to those equal digits yields a match of length $n+1$ one step earlier, a contradiction even for $i=1$. Consequently $b\nmid g$. For $i=0$ the last assertion follows from $g\mid b^j-1$. As $U\mid b^i$, if $i>0$ and $U\mid b^{i-1}$ then $Q\mid b^{i-1}(b^{j-i}-1)$, forcing $b\mid g$. This proves the first equality. It also gives Candidate F in bases supported on 2, 3 or 5, since each of those primes is a Padé unit.

For $i<k<j$, suppose $Q\mid b^k-b^i$. Let $a=(b^k-b^i)/(b^j-b^i)$ and $p'=ap\in\mathbb Z$. Direct subtraction gives
$$
b^k x-\lfloor b^i x\rfloor-p'
=(1-a)\{b^i x\}+a\{b^j x\}.
$$
The right side lies in the same half-open digit cylinder as both endpoints, by convexity. It is already in $[0,1)$, so it equals $\{b^k x\}$. Thus $k$ is an earlier second offset, impossible. Since $V\mid b^{j-i}-1$, choosing $k=i+\mathrm{ord}_V(b)$ proves the theorem.

[Peeling.lean](Peeling.lean) checks the two digit implications **left_peel** and **no_intermediate** for arbitrary real inputs. The elementary divisibility and order deductions are on paper. This argument by the coordinator closes the missing small-$V$ case in the original [R4 counting proof](proof.md). See [the independent reconstruction](../Reviews/peeling.md).

## Consequences for the count for Euler's number

At any positive match, $|qe-p|<b^{-n}\le1/2$, so the floor difference is the nearest integer. At $P/Q=E_t/Q_t$ in the initialized Padé rows, use $c_t=Q_t|Q_t e-E_t|$. For $t\ge1$ the determinant and alternating successive errors give
$$
c_t=\frac{2}{4t+2+Q_{t-1}/Q_t+|Q_{t+1}e-E_{t+1}|/|Q_t e-E_t|}.
$$
Indeed $Q_{t+1}|Q_t e-E_t|+Q_t|Q_{t+1}e-E_{t+1}|=2$. The error ratio is below one by the alternating recurrence for the errors at $t+1$. Since $Q_{t-1}\le Q_t$ including equality at $t=1$, we have $1/(2t+2)<c_t<1/(2t+1)$. This also verifies the weaker bounds used in the worker note without a continued-fraction index exception.

Let $j_t=i_t+\mathrm{ord}_{V_t}(b)$ be the unique candidate given by the theorem. Define $g_t=(b^{j_t}-b^{i_t})/Q_t$. Give the index zero weight unless the actual floor numerator is $g_tE_t$ and $L(i_t,j_t)>j_t$. Otherwise assign weight $w_t=L(i_t,j_t)-j_t$. In particular $g_t^2c_t<b^{-w_t}$. In a unit base the exact necessary test is $b^{\mathrm{ord}_{Q_t}(b)}-1=g_tQ_t$ with $g_t^2c_t<b^{-w_t}$. Neither the order nor a small cofactor alone guarantees a digit match.

For $K=0$ the weighted reduction in the R4 note now applies in all bases. On each multiplicative interval of ratio $9/8$ above $32H$, take the maximum weight of the canonical candidates in the interval. Here $H$ is the integer logarithmic budget in the Phase 66 ceiling through $X$. For the upper bound use the smallest earliest offset in each nonempty interval and the cluster lemma. Noncoincidences cost at most two lengths per interval apart from finitely many small offsets by the earlier signed half-integer estimate. The remaining cost is at most one plus the maximum weight. For the lower bound the interval of lengths from $j_t$ to $j_t+w_t$ consists of exceptions whether or not the pair is earliest. Use every other multiplicative interval to avoid overlap. Discard the last two intervals if they meet the horizon. Each costs $O_b(\log(2X))$. Thus the sum of the maxima and the original exception count bound each other up to fixed factors and $O_b(\log(2X))$.

The necessary multiplicative-order sparsity remains **Open**. This reduction alone does not establish $o(\log^2 X)$. The finite check in [r4_arith.py](r4_arith.py) uses both enclosure ends, includes offsets through $X+12$ for allowances up to 12 and verifies the period directly on every tested earliest pair. The earlier exploratory scan truncated that boundary. The [Hail output](../V/standalone.log) controls the finite claims.
