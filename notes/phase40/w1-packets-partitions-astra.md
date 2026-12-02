# A quadratic closing deadline for the positive logarithm series

## §0. Research target and status

- **Exact mathematical target.** Partition the original terms $a_n=1/(n2^n)$, each used once, into finite sets with dyadic sums. Bound $M_N$, the largest index in any set meeting $[1,N]$, for one partition simultaneously at every $N$. On Track G, find natural rational packet identities and determine when small reset errors survive radix iteration.
- **Established inputs.** GF-221 gives $2^{O(N/\log\log N)}$ by working separately on each odd-part ray. The universal lower bound is $(1-o(1))N\log_2 N$. GF-220 provides the signed ray and sparse CRT states. GF-219 supplies the representative discrepancy estimate and the rational past-phase formula. [Phase 39 partition and packet proofs](../phase39/w1-partitions-states-sol.md) · [Phase 39 entropy and carry proofs](../phase39/w1-entropy-rank-sonnet.md) · [Universal lower bound and deadline convention](../phase38/w1-partitions-sol.md)
- **Current decisive obstruction.** One Mersenne ray already forces a quadratic closing index along a subsequence for ray-only partitions. For digit transfer, an exact reset after rearrangement does not control the phase in the chronological order.
- **Proposed method.** Group a whole dyadic prefix of unused indices at once. Give each odd prime and denominator depth its own supply of helpers in a common future interval. Process larger primes first.
- **Independent alternative.** Count powers of two by cyclic binary carrying to get a lower bound for positive groups on finitely many coupled rays. For packets, use binomial convolution and the divisor columns of a Lambert series.
- **Weakest sufficient new theorem.** For the polynomial target it suffices that every unused subset of a dyadic prefix can be completed in a fresh interval of polynomial size. Theorem 1 proves this with the fixed interval $(X^2,4X^2]$. For a representative-based digit transfer, control of the *cumulative* boundary phase after amplification over retained starts suffices (§6).
- **Evidence classification.** The new infinite results below are **Paper proof**. **External input** is identified where used. **Finite certificate** refers only to the ranges in §8. There are no new **Lean-supported paper proof** or kernel-verified claims. The optimal unrestricted deadline and the classical logarithm digit questions are **Open**. Cross-model review is not independent human peer review.

## 1. Positive cross-ray completion

**Theorem 1 (Paper proof).** For each integer $X\ge1$ and each subset $A\subseteq[1,X]$ there is a set $B\subseteq(X^2,4X^2]$ of distinct integers such that $\sum_{n\in A\cup B}a_n$ is dyadic. There is a single positive partition with $M_N\le 4(2^{\lceil\log_2 N\rceil})^2<16N^2$.

For an odd prime $p$ and each $q=p^e\le X$, $e\ge1$, take the odd integers $k=1,3,\ldots,p-2$. Starting at $qk$, double until the first value $m>X^2$. Offer both $m$ and $2m$. Since $qk\le X^2$, exactly these two lifts lie in $(X^2,4X^2]$ on this odd-part ray. The list has $p-1$ indices. Their largest odd prime is $p$, their $p$-valuation is $e$, and their other odd prime powers divide $k<p$. These facts make the lists disjoint for different triples $(p,e,k)$. Every odd prime power in any original or offered denominator is at most $X$.

Process the primes in decreasing order and, at each prime, the depths in decreasing order. Write $S$ for the current sum. Just before processing $(p,e)$, $qS$ is $p$-integral, meaning its reduced denominator is prime to $p$. This holds initially at the greatest depth and will be preserved at the next depth by the step below. Contributions from other primes already processed may have introduced a pole here, and are included in $S$.

Every offered $qa_m$ is a unit modulo $p$, since $v_p(m)=e$. The subset sums of $p-1$ units in $\mathbb Z/p$ fill the group. Indeed, starting with $\{0\}$, adding the option of a unit increases the size of every proper subset-sum set by at least one. Equality of a proper nonempty set with its translate by a generator is impossible. Choose a subset with residue $-qS\bmod p$. After adding its original terms, $v_p(S)\ge1-e$, with $v_p(0)=+\infty$. This preserves every earlier prime's integrality and every earlier depth bound because each helper has largest odd prime $p$ and depth exactly $e$. At the end the denominator has no odd prime divisor. This proves the first assertion, including the empty set. The argument requires no estimate on the multiplicative order of two and no external subset-sum theorem.

At stages $X=1,2,4,\ldots$, take $A$ to be *all* unused indices through $X$. Skip the stage if $A$ is empty. Earlier helpers are at most $X^2$, so the completion interval is fresh. Emit the single group $A\cup B$. This covers each integer by the first stage reaching it. For the first dyadic $X\ge N$, all groups meeting $[1,N]$ have already been emitted, and every index they use is at most $4X^2$. All coefficients are one, so positivity and absolute convergence give the original real sum $\log 2$. The theorem bounds chronological **indices**. A dyadic group's binary denominator exponent can exceed its largest index.

**External input, comparison only.** The older GF-221 proof uses Theorem 1.6 of DeVos, Goddyn, Mohar and Šámal. Its coefficient is $1/64$ multiplying $|H|\sum_{j\ge1}\rho_j^2$, in addition to the leading $|H|$, where $H$ stabilizes the subsequence sums and $\rho_j$ counts nontrivial cosets containing at least $j$ terms. [Primary paper, p. 189](https://www.impan.pl/shop/en/publication/transaction/download/product/82126#page=3)

## 2. A quadratic barrier on a single ray

**Theorem 2 (Paper proof).** Put $d=2^k-1$, $k\ge2$. Every nonempty finite dyadic group drawn from $d,2d,4d,\ldots$ has at least $k$ indices. In a ray-only partition this gives $M_d\ge d2^{k-1}=d(d+1)/2$.

Multiply a group sum by $d$ and reduce modulo $d$ using inverses of powers of two. A dyadic group gives zero, and every summand becomes $2^{-d2^i-i}$, a single power of two with exponent reduced modulo $k$. Replace two equal powers by one at the next exponent, wrapping from $k-1$ to zero. Each operation preserves the residue and decreases the number of summands. A nonempty collection remains nonempty. At termination the integer represented lies in $[1,2^k-1]$, so residue zero forces all $k$ bits to be present. Apply this to the group containing $d$. The cardinality bound itself is attained on these rays when $k$ is a power of two. For $i\ge\log_2 k$, the residues in $k$ consecutive levels run through all $k$ powers.

More generally restrict a group containing $d$ to $ad2^i$ with $a$ in a fixed finite set $F$ of positive odd multipliers containing $1$. Put $L=\operatorname{lcm}(F)$ and $w_a$ equal to the number of ones in the binary expansion of $L/a$. After multiplication by $dL$ each term contributes at most $w_a$ powers modulo $d$, by the same calculation. For any proposed closing index $Y\ge d$ a necessary condition is

$$
\sum_{a\in F:\,ad\le Y}w_a\bigl(1+\lfloor\log_2(Y/(ad))\rfloor\bigr)\ \ge k.
$$

In particular $Y\ge(d/2)(d+1)^{1/\sum_a w_a}$. This is a barrier for the stated fixed multiplier set. Theorem 1 allows its odd multipliers to grow.

## 3. Cutoff-weighted ray phases

**Paper proof.** Sample uniformly from odd $d\le N$ and put $j=\lfloor\log_2(N/d)\rfloor$, so the top of the ray is $d2^j\in(N/2,N]$. Fix odd $c\ge3$. Observe the pair $(g,u_j\bmod g)$ where $g=\gcd(c,d)$ and $u_0=1$, $u_{i+1}=2^{d2^i+1}u_i+1\bmod d$. Use the unique trivial residue if $g=1$, including $d=1$. This is a projection of the GF-220 state well-defined even after centering.

Put $Q=\operatorname{lcm}(2,c,\operatorname{ord}_c(2))$. For each odd class $a\bmod Q$ let $f_j(a)$ be the observed pair computed by this recurrence modulo $\gcd(a,c)$ with $d$ replaced by $a$. This substitution preserves all exponents modulo the required order. For every set $E$ of pairs the limiting probability exists and equals

$$
\sum_{j\ge0}2^{-j-1}\frac{2}{Q}\#\{a\bmod Q:\ a\text{ odd},\ f_j(a)\in E\}.
$$

Indeed the class count at level $j$ is $N/(2^{j+1}Q)+O(1)$ by counting integers in $(N/2^{j+1},N/2^j]$. Summing through $\lfloor\log_2 N\rfloor$, bounding the remaining geometric tail and dividing by $\lceil N/2\rceil$ gives error $O(Q(1+\log N)/N)$. All limiting masses are rational and computable: for each class evolve both $u_i\bmod g$ and $a2^i\bmod\operatorname{ord}_c(2)$ on a finite set, then sum the periodic geometric tail. Thus the entropy of this finite observation also converges, by continuity. At $c=3$, conditional on $3\mid d$, level zero gives $1$. Level one gives $2$ and the map thereafter fixes $2$ modulo three. The two limiting conditional masses are $1/2,1/2$, giving one bit of information. The unconditioned masses are $2/3$ for the trivial observation and $1/6$ for each nontrivial one. The distribution of centered signs on all moving rays remains **Open**.

## 4. Sharp support and height at a completion cutoff

**Paper proof.** A signed open vector $U_N$ must have $\sum_{n\le N}a_n-\sum_m U_N(m)a_m$ dyadic. Requiring support in $(N/\tau,N]$, $\tau>1$, settles index $m$ by cutoff $\lceil\tau m\rceil$ whenever such states are constructed at every cutoff. Fix $h=\lfloor N/p\rfloor<p$ for an odd prime $p$. Eligible multiples are $jp$ with $j$ in $J=\{1\le j\le h:jp>N/\tau\}$. Set

$$
D=\operatorname{lcm}_{1\le j\le h}(j2^j),\quad w_j=D/(j2^j),\quad T=\sum_{j=1}^h w_j .
$$

The exact local optimization with at most $s$ coordinates is to minimize $\max|u_j|$ subject to support size at most $s$ in $J$ and $\sum w_j u_j\equiv T\bmod p$. Only multiples of $p$ contribute to $p$ times the prefix modulo $p$, and $2^{jp}\equiv 2^j\bmod p$. This proves necessity and sufficiency for the $p$-projection.

For fixed $h,J$ and $1\le s\le |J|$ this gives a sharp asymptotic alternative. A bounded solution as $p$ grows exists exactly when some nonempty $I\subseteq J$ of size at most $s$ has $\gcd(w_j:j\in I)\mid T$, by Bézout and the following lifting bound. In that case let $H$ be the minimum height in the integer *equality* over these subsets. For $p>T+H\sum_{j\in J}w_j$, the modular optimum equals $H$ since any solution of height at most $H$ must be an equality. If the gcd test fails, every modular solution has height at least $(p-T)/W_s$, where $W_s$ sums the $s$ largest eligible weights: a nonzero multiple of $p$ separates its weighted sum from $T$. Height at most $(p-1)/2$ always suffices locally using one coordinate. These bounds give linear order in the infeasible equality case. With $J$ empty, feasibility is exactly $p\mid T$.

For $4p\le N<5p$ with $\tau=2$, $J=\{3,4\}$ and the equation is $8u+3v\equiv131\bmod p$. One coordinate needs height at least $(p-131)/8$. Two coordinates give $(13,9)$ of height **13**, the exact optimum for $p>263$: for height $\le12$ the congruence would be equality, which forces $u\equiv1\bmod3$, hence $u\le10$ and $8u+3v\le116$. Tightening the deadline to exclude $3p$ restores the single-coordinate obstruction.

These bounded pairs can be imposed **simultaneously in the full vector** for all band primes $p>263$. Reserve their $3p,4p$, subtract their weighted terms from the prefix and use the GF-220 last-multiple carrier for each remaining odd prime $\ell$. In detail let $q$ be its largest power through $N$, $m=q\lfloor N/q\rfloor$, and set the local coefficient at $m$ modulo $q$ to the residual times $q$, divided modulo $q$ by the unit $qa_m$. Impose zero at unassigned local factors, and combine local residues by CRT. No remaining carrier meets a reserved index: the only other odd prime at a reserved index could be $3$ at $3p$, of depth one, whereas $9\le N$. The residual already has integral projection at each reserved prime. In particular this procedure includes the change to the $3$-primary residue. This uses at most one carrier per nonreserved odd prime and two per reserved prime, all in $(N/2,N]$. The difference of successive completed sums yields a signed dyadic release and elementary telescoping gives total coefficient one at each original index by cutoff $2m$. The height 13 concerns the reserved coordinates. Other carriers may have larger height.

There is a genuine third-coordinate threshold. For $5p\le N<6p$ the late indices are $3p,4p,5p$ and the equation is $40u+15v+6w\equiv661\bmod p$. The three pairwise gcds $5,2,3$ each fail the divisibility test. With at most two coordinates the height is at least $(p-661)/55$. With three coordinates $(13,7,6)$ solves the equality and the optimum is 13 for $p>1393$. Indeed, at height at most 12 one would have equality and
$40(12-u)+15(12-v)+6(12-w)=71$. Reduction modulo three forces $12-u\ge2$, already too large. These triples also lift simultaneously with the preceding pairs at the same cutoff. Each reserved index has just one large prime and its other odd factors are at most 5, of depth at most one. The canonical carriers at 3 and 5 use higher powers. The maximum support increases by two per reserved five-multiple prime over the one-carrier count.

## 5. Protected primes for the five-node moment-cancelling logarithm

**Paper proof.** Use the original *full rows* $t_n=(-1)^{n-1}s_n/n$ with $s_n=\sum_i a_i x_i^n$ for the pairs

$$
(a_i,x_i)=(44,-1/64),\,(-2,-1/16),\,(2,3/32),\,(-46,-1/8),\,(-43,1/8).
$$

GF-215 proves $\sum t_n=\log 2$, $s_1=0$ and $t_n>0$ thereafter. There is a partition of the nonzero rows in which every group has reduced odd denominator **exactly** $15^J$ with $J$ arbitrarily large along the partition. [Five-node identity and positivity proof](../phase39/w1-moment-logs-sol.md)

Take the least unused nonzero row $n$. Clear the primes $p\ge7$ and powers $q=p^e\le n$ in the order of Theorem 1. Use $p-1$ fresh indices of the form $m=q(p-1)2^i>n$. Their largest odd prime and its depth distinguish the lists, and all smaller odd prime powers introduced divide $p-1<n+1$. At each such $p$ all nodes are units, and $p-1\mid m$ gives $s_m\equiv\sum a_i=-45\bmod p$. Thus $qt_m$ is a unit and the same subset-sum argument works. Finitely many previous deletions leave infinitely many lifts. The resulting sum has only $2,3,5$ in its denominator.

Include one unused original row of index $m=2\cdot15^J$, choosing $J$ larger than all prior chosen depths at 3 and 5, and large enough that $m$ exceeds all previously used indices. Here $m$ is even and $m\equiv2\bmod4$. At 3, the single nonunit node drops out and $s_m\equiv-47\equiv1$. At 5 all nodes are units and $s_m\equiv s_2=-1403/1024\equiv3$. This last row has valuation $-J$ at both primes and a unique minimum in the group. It preserves the other cleared primes and forces exactly the claimed odd denominator. Selecting successively increasing $J$ gives joint unbounded depths. The least-unused rule covers all rows, and the zero first row may stand alone. This uses whole positive Taylor rows with their actual moment weights.

## 6. Natural exact packets and controlled approximate resets

**Paper proof, exact packets.** The groups of Theorem 1 are positive resets from the actual terms of $\log 2$ after regrouping. Their endpoint sums become integers after a sufficiently large power of two. For a natural ordered Cauchy product consider $A_j(\alpha)=(\alpha)_j/j!$, with rising factorial and $A_0=1$. In the product of the two classical binomial series at $x=1/2$, the finite packet of total degree $n$ consists of the original terms $2^{-n}A_i(\alpha)A_{n-i}(\beta)$ for $0\le i\le n$. Each is positive for positive parameters. Multiplication of $(1-x)^{-\alpha}$ and $(1-x)^{-\beta}$ gives the packet value $2^{-n}A_n(\alpha+\beta)$. Equivalently the expansion follows from $(1-x)f'=\alpha f$, $f(0)=1$, by the coefficient recurrence.

- For $(\alpha,\beta)=(1/3,2/3)$ every packet has mass $2^{-n}$. Every prefix of completed degrees clears at binary time $n$; the value including degree zero is $2$.
- For $(1/3,1/6)$ the mass is $\binom{2n}{n}8^{-n}$, and the sum including degree zero is $\sqrt2$. Every completed prefix clears at binary time $3n$. The edge term $2^{-n}A_n(1/3)$ in either example has reduced denominator divisible by $3^{n+v_3(n!)}$, since all factors $1+3j$ in its numerator are 3-adic units. Thus positive terms with genuinely unbounded off-radix depth reset inside the standard total-degree expansion. The second clock and its growing integer numerators do not supply a bounded-profile digit theorem for $\sqrt2$.

**Paper proof, approximate resets.** Write $z=\sum_{m\ge1}c_m b^{-m}$, $b\ge2$, $|c_m|\le C$. Let $e<f$ be successive packet endpoints, $P_e$ the chronological partial sum, $\theta_e=b^e P_e\bmod1$ and $\delta_e=\|\theta_e\|$, with circle distance to zero. Assume the current packet agrees on $(e,f]$ with a bounded periodic rational profile $v$ of period $P$ taking values in $q^{-1}\mathbb Z$ and $|v|\le C$. At $e\le n$ with $n+M+K\le f$, use the representative

$$
g_n=\sum_{e<m\le n}c_m b^{n-m}+\sum_{i\ge1}v(n+i)b^{-i}\pmod1 .
$$

There are at most $qP$ representatives for that profile. At each $0\le j<M$, with $T_bx=bx\bmod1$,

$$
\|T_b^{n+j}z-T_b^j g_n\|
\le b^{n+j-e}\delta_e+\frac{2C}{b-1}b^{n+j-f}.
$$

Indeed the omitted past is exactly $b^{n+j-e}\theta_e$ modulo one and the differing futures start at $f+1$. In particular $b^{f-e}\delta_e\le A$ uniformly gives error at most $(A+2C/(b-1))b^{-K}$ on every retained start. Endpoint exceptions within a bounded number of sites can be discarded by treating the ordinary portion as ending just before the exception and using the actual cumulative phase at the next boundary.

For square packets assume a single constant $A<\infty$ with $b^{f-e}\delta_e\le A$ at every pair of successive endpoints, and assume the type profiles satisfy the GF-219 budget $\sum_{j,k}\sqrt{q_{jk}P_{jk}}\,2^{-j/2}3^{-k/2}<\infty$. These hypotheses give $\mathrm{Dim}_{FS}(z;b)=0$ and $D_N(y+z;b)=O((\log N)^{-1/2})$ when $D_N(y;b)=O(N^{-\kappa})$, $\kappa>0$. The exact cumulative-reset square families of GF-219 satisfy the uniform hypothesis with $A=0$. Here packet $\ell$ occupies $[\ell^2,(\ell+1)^2)$, its type is $(v_2(\ell),v_3(\ell))$, and discrepancy uses all half-open circle arcs. The start counts, including aligned block starts, are unchanged by altering the cumulative phase. The displayed error gives the hypothesis of GF-219 inequality (1) with $M=K=\lfloor(\kappa/2)\log_b N\rfloor$ for discrepancy. For entropy at fixed block length $M$, take a fixed guard large enough that the shift-zero error is at most $b^{-M}/2$; each label meets at most three cylinders. The bounded square-root mass sum bounds retained-label entropy, and the boundary fraction tends to zero. Division by $M\log b$ gives the claim. [GF-219 estimates and proof](../phase39/w1-partitions-states-sol.md)

The cumulative condition is substantive. If $r_f=b^f(P_f-P_e)\bmod1$ is an individual packet residue, then $\theta_f=b^{f-e}\theta_e+r_f\bmod1$. Even zero subsequent $r_f$ can amplify an old error. At distance $\delta\le1/(2b^h)$ the drift at shift $h$ is exactly $b^h\delta$; this makes the exponent sharp for a uniform bound using only the boundary distance. For example $1/(b^{h+1}+1)$ has off-radix denominator, tends to zero, and after $h$ shifts its distance tends to $1/b$. This is an obstruction to ignoring the past even with an exact model for the future.

## 7. A classical remainder with independently classified correction

**Paper proof, natural approximate resets in the positive square-index Lambert series.** At $d=j^2$ the original row $1/(b^d-1)$ has leading digit term $b^{-d}$ and actual scaled residual $r_d=1/(b^d-1)$, since $b^d/(b^d-1)=1+r_d$. With one row per successive square endpoint this is a nonzero off-radix packet residue for $j\ge2$. Both the full series and the infinite correction $\sum_{d=j^2}r_db^{-d}$ have strong dimension zero. The correction comes from the second and later multiples in the geometric expansion of each original denominator.

Here is a general proof. Let $D$ be any set of positive integers with $\sum_{d\in D}1/d<\infty$. For each $d\in D$ take the geometric row $\sum_{k\ge k_d}b^{-kd}$, with any integer $k_d\ge1$. Absolute summability follows by comparison with all rows for $d\ge1$. Removing the rows with $d\le J$ subtracts a rational. For the remaining sum $x_J$, write $t_m$ for the nonnegative integer column at exponent $m$. We have $t_m\le m$ and

$$
\sum_{m\le N}t_m\le\sum_{d\in D,\,d>J}\lfloor N/d\rfloor\le N\eta_J,\qquad
\eta_J=\sum_{d\in D,\,d>J}1/d.
$$

In $\lfloor b^N x_J\rfloor$, the carry from columns beyond $N$ is an integer between zero and $\sum_{i\ge1}(N+i)b^{-i}\le N+2$. Digit sum is subadditive on nonnegative integers by carrying. Hence the number of nonzero digits among the first $N$ fractional digits is at most $N\eta_J+O_b(\log(N+2))$. For $\eta_J$ small this bounds strong dimension by $[H_2(\eta_J)+\eta_J\log(b-1)]/\log b$, using the entropy bound for an alphabet with exceptional-symbol probability at most $\eta_J$ (natural logs). Indeed at each fixed aligned block length the block entropy is at most the sum of its position entropies, bounded by block length times the pooled symbol entropy by concavity.

Adding back the fixed rational adds at most $\log(2Q)$ to block entropy at every length, where $Q$ is its denominator: the rational phase has at most $Q$ choices, and the two within-cylinder tails produce a carry of zero or one. Normalize by block length and then send $J\to\infty$. This proves strong dimension zero, allowing all carries from arbitrarily remote rows. Take square $D$, first with $k_d=1$, then with $k_d=2$, for the two assertions. The leading square-digit series itself has density-zero ones. This absorption argument permits accumulated phases that fail the uniform boundary criterion of §6.

**Paper proof.** Let $\lambda(d)=(-1)^{\Omega(d)}$ with prime factors counted with multiplicity. In the Liouville Lambert series $L_b=\sum_{d\ge1}\lambda(d)/(b^d-1)$, delete all rows divisible by a fixed prime $p$. Both the deleted component and the remaining original-row series have finite-state strong dimension zero in base $b$. This statement covers infinite remainders with unbounded off-radix denominators.

Expand each geometric denominator. Absolute convergence permits grouping by total exponent $m$. The column weight is $\sum_{d\mid m}\lambda(d)=\prod_{\ell^a\parallel m}\sum_{i=0}^a(-1)^i$, the indicator of a square. Hence $L_b=\sum_{j\ge1}b^{-j^2}$. By complete multiplicativity, the removed component is $-L_{b^p}$, and the retained remainder is $L_b+L_{b^p}$. Its base-$b$ columns are ones on squares and on $p$ times squares. The sets are disjoint by the parity of the $p$-valuation. Thus the remainder has literal digits in $\{0,1\}$ in every base, with $O(\sqrt N)$ ones through position $N$. At fixed block length the fraction of aligned blocks containing a one tends to zero, so block entropy tends to zero. For the negative deleted component the fractional digits are the complements of the sparse digits (subtract the positive fraction from $1=\sum_{n\ge1}(b-1)b^{-n}$), with the same entropy. This classifies an exact natural correction independently of the retained rows. The Lambert column grouping expands the row denominators before summing. It is a different operation from the finite positive binomial packets in §6.

**External input.** The conversion of upper aligned block entropy to finite-state strong dimension is the standard finite-alphabet entropy characterization (binary case, Bourke–Hitchcock–Vinodchandran, Theorem 5.4). For the sparse digits here one can also use a one-state predictor assigning probability $1-\epsilon$ to the predominant symbol and distributing $\epsilon$ among the others. Its upper average log loss tends to zero as rational $\epsilon\downarrow0$. [Primary entropy paper](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf)

**Open.** None of these arguments bounds the dimension or discrepancy of the chronological $\log 2$ remainder after removal of a normal ray head. Even with a quadratic closing index, the rearranged groups can overlap in binary digit positions.

## 8. Finite certificate

Run `python -B scripts/phase40_packets_partitions_astra.py`. The self-contained verifier checks its AST for literal types, true division, allowed imports and allowed call sites before running exact integer and rational tests. The elementary infinite proofs do not depend on the finite search ranges. [Verifier](../../scripts/phase40_packets_partitions_astra.py)

- With helpers visited in increasing odd multiplier $k$, with $m$ before $2m$, the replay stops when the target residue first becomes reachable and follows the first recorded path. The theorem’s deadline holds for every valid subset choice. This earliest-fit rule at the seven dyadic stages through $X=64$ produced (group size, last index) $(1,1),(1,2),(3,48),(8,160),(15,768),(38,3968),(72,15616)$. Direct rational summation checks all seven groups, with coverage, disjointness and deadlines checked separately.
- On Mersenne rays $2\le k\le10$ all nonempty subsets of fewer than $k$ among the first $k+2$ levels failed to close. At cutoffs $127,1000,4096$ direct integer ray evolution agreed with arithmetic-progression counts on $15\mid d$. At $4096$ the nonzero counts by residue were $1:69,\ 2:27,\ 5:22,\ 8:5,\ 11:14$.
- The prime-band formula was checked through $h=10$, $p\le400$, $p>h$. The unique equality solution of height at most 13 is $(13,9)$ in the four-multiple band. Full pair lifts at cutoffs $1400$ and $2132$ had dyadic residuals. For the five-multiple band the verifier checks all pairwise gcd obstructions and excludes height 12 by exhaustive equality testing.
- Independent test anchors $14,22,26$ using disjoint groups required nontrivial helper choices and gave protected depths $2,3,4$ respectively. Exact full-row sums certified the reduced odd denominators.
- All 130 binomial diagonals (two choices, $0\le n\le64$), 396 signed boundary propagation steps, and all 256 Liouville Lambert columns agreed with the formulas, including each deleted component at $p=2,3,5$. For the positive square-index Lambert series, 180 cases check the exact carry into the last observed column and the digit-sum bound for finite square-row sums. The infinite remainder is handled by the proof in §7.
