# Exact discrepancy for Markov digit laws and an irrational Bernoulli extremizer

Phase 45, Campaign VIII, Track W · W1-W1-Wildcard-Sol

**Paper proof.** Fix an integer radix $b\ge2$. Consider a stationary rational Markov law whose state is the last $k$ digits. Give each allowed digit transition of probability $p$ the multiplier $bp$. If every directed cycle has multiplier product at least one and no cycle consists entirely of probability-one transitions, the limiting orbit discrepancy of a real with this digit law is rational. A finite rational certificate computes it and supplies rational extremizing interval endpoints. The criterion allows individual probabilities below $1/b$. In every radix and at every order $k\ge2$, it gives a computable irrational, disjunctive real of exact normality order $k$ with explicit rational discrepancy.

For the binary Bernoulli law with rational zero probability $1/2<p<1$, every word frequency is still rational, but the unique maximum of its cumulative distribution function minus the identity is at an irrational point. Its digits are produced by a rational comparison with threshold $4p(1-p)$. In logarithmic coordinates this comparison codes a rotation by an irrational angle, and a prefix of $m$ digits gives a discrepancy enclosure of width at most $2^{-m}$.

The [exact verifier](../../scripts/phase45_wildcard_sol.py) checks finite instances. Their evidence label is **Finite certificate**. Cross-provider AI review is not independent human peer review.

## 1. Digit laws and orbit discrepancy

Use the canonical base-$b$ expansion, which has no eventual run of $b-1$. The starting positions of words are numbered from zero. For a real $x$ with this expansion, the number of starts of a word $w$ among the first $N$ positions equals the number of $\{b^n x\}$, $0\le n<N$, in the half-open radix interval for $w$. A word law gives numbers $\mu(w)\ge0$ that sum to one at each length and satisfy the two consistency identities

$$
\mu(w)=\sum_{a=0}^{b-1}\mu(wa)=\sum_{a=0}^{b-1}\mu(aw).
$$

Suppose the largest mass of a word of length $j$ tends to zero. On the radix grid of depth $j$, define $F(i/b^j)$ to be the sum of the masses of the first $i$ words in lexicographic order. The right-extension identity makes this definition independent of grid depth. Any two grid points at distance at most $b^{-j}$ lie within at most two consecutive depth-$j$ cells. Their $F$ values differ by at most twice the largest depth-$j$ mass. Thus $F$ extends uniquely to a continuous nondecreasing function on $[0,1]$, with $F(0)=0$ and $F(1)=1$. We call it the cumulative distribution function of the law.

If $x$ has word frequencies $\mu(w)$, write $F_N(u)=N^{-1}\#\{0\le n<N:\{b^n x\}<u\}$. Then $F_N$ converges to $F$ at each radix grid point. Monotonicity sandwiches $F_N$ between its two neighboring grid values. First fix a grid fine enough that the change in $F$ across a cell is small, and then take $N$ large on that finite grid. This gives uniform convergence. Put $H(u)=F(u)-u$. Since the signed interval error is the difference of the anchored errors at the endpoints, the extreme interval discrepancy has limit

$$
D_\infty(x;b)=\max_{[0,1]} H-\min_{[0,1]} H.
\tag{1}
$$

### Computable real with a specified rational law

Suppose an algorithm returns the exact rational mass $\mu(w)$ for each input word $w$. Then one can construct a computable real with that law and with every finite word occurring. At stage $j\ge1$, mix the law on length-$j$ words with the uniform law in proportion $2^{-j}$, giving weights $(1-2^{-j})\mu(w)+2^{-j}b^{-j}$. Multiply by a common denominator to get positive integer edge counts on the directed graph of length-$(j-1)$ words. The edge $a_1\cdots a_j$ runs from $a_1\cdots a_{j-1}$ to $a_2\cdots a_j$. The left and right consistency identities balance the outgoing and incoming counts. The graph is strongly connected because one can append the digits of any desired vertex in order. Following unused edges until stuck gives a closed trail, by balance. If unused edges remain, connectivity gives a vertex of the trail with an unused outgoing edge. Form a new closed trail from it and splice it in. Repetition uses all edges. The cycle of appended digits is a period $W_j$ with the prescribed cyclic frequencies. In particular, every length-$j$ word occurs cyclically within the period.

Compute the periods in advance as needed, using a fixed order for choosing edges. Stage $j$ consists of at least two copies of $W_j$. Take enough copies that the cumulative length $N_j$ satisfies $N_j\ge 2N_{j-1}+1$ and $N_j\ge 2^{j+1}|W_{j+1}|$, starting with $N_0=0$. Every word occurs in two consecutive copies at its own stage. For a fixed word of length $\ell$, at most $\ell-1$ starts per seam have a different word from the corresponding start in a periodic stage. For $j\ge\ell$ the periodic stage law for that word differs from $\mu(w)$ by at most $2^{-j}$, by the right-extension identity. At any prefix ending in stage $j\ge2$, the one incomplete period contributes a counting error of at most $|W_j|$ beyond the seam allowance. Dividing by the prefix length, this error is at most $2^{-j}$. The sum of seam errors divided by the prefix length also tends to zero by the geometric growth of $N_j$. The weighted stage errors tend to zero because any fixed finite set of stages has bounded length and all later per-position errors tend to zero. This proves the full-prefix frequencies. The procedure computes every digit and hence the real by truncation. All words occur, so the expansion is canonical and the real is irrational. In fact, an eventually periodic expansion of period $P$ and preperiod $T$ has at most $P+T$ distinct words at every length.

## 2. A cycle criterion for exact rational discrepancy

Let the states be the words of length $k\ge1$. From state $s$, output digit $a$ with rational probability $p_s(a)$ and move to $s\cdot a$, the length-$k$ suffix of $sa$. Supply a rational stationary probability vector $\pi$ for the state transitions. Starting from $\pi$, the state after $k$ emissions is the word just emitted, and its law is $\pi$. Thus the joint probabilities of length-$k$ words are $\pi_s$. Subsequent digits use the transitions of their given state. Starting emissions from a stationary vector gives the same law after one step, so the cylinder probabilities fulfill both consistency identities in §1.

**Theorem 1 (Paper proof).** Suppose the positive-probability graph satisfies the following conditions.

1. Every directed cycle has product of its edge multipliers $bp_s(a)$ at least one.
2. Every directed cycle contains an edge with $p_s(a)<1$.

Then (1) is rational and can be determined together with rational minimizing and maximizing points of $H$ by a finite rational certificate. The normality order is also exactly decidable. Test the word laws in order through $k+1$. If any length fails, the first failing length minus one is the order. If length $k+1$ is uniform, the law gives full normality. The conclusion about $D_\infty$ holds for every real with the specified law, including the computable disjunctive example of §1.

### Uniform bounds on cylinders and on slopes

Write $S=b^k$ for the number of states. A path of $S$ positive edges contains an edge of probability below one, since otherwise a repeated vertex gives a probability-one cycle. Let $\rho<1$ be the largest positive transition probability below one. It exists by the cycle condition and the fact that every vertex has an outgoing edge. From any given state the mass of a cylinder of depth $n$ is at most $\rho^{\lfloor n/S\rfloor}$. The same holds for the stationary mixtures of those cylinders. Thus each conditional law has a continuous cumulative function $F_s$, by the radix-grid argument in §1, which uses right consistency only.

Let $\kappa\in(0,1]$ be the minimum multiplier product of all simple paths, including the empty path. Removing cycles from a path can only decrease its product by condition 1. Therefore every positive path of $n$ edges has probability at least $\kappa b^{-n}$. A convenient finite certificate for this bound is a positive rational potential $h(s)\le1$ satisfying $h(s\cdot a)\le bp_s(a)h(s)$ on every allowed edge. Take the smallest product among paths of length at most $S-1$ ending at each state, with the empty path allowed. Cycle deletion proves the inequalities. Conversely, multiplying them around a cycle proves condition 1. The minimum of these potentials is $\kappa$.

Write $L_s,R_s$ for the smallest and largest real obtainable from the positive digit paths out of $s$. Choose the least or greatest available digit greedily at every state to obtain them. Lexicographic order respects radix value, with equality allowed at the two expansions of a radix grid point, so these paths attain the extrema. They are ultimately periodic because the greedy successor depends only on the state. Thus $L_s,R_s$ are rational. Every positive cylinder along either path has positive law mass, and no mass is outside $[L_s,R_s]$. It follows that $F_s(L_s)=0$ and $F_s(R_s)=1$, using continuity at the endpoints.

For $x<R_s$ choose $n\ge0$ with $b^{-n-1}<R_s-x\le b^{-n}$. The cylinder given by the first $n+1$ digits of the greatest path is entirely above $x$ because its width is $b^{-n-1}$. It follows that

$$
1-F_s(x)\ \ge\ \kappa b^{-n-1}\ \ge\ (\kappa/b)(R_s-x).
$$

Likewise $F_s(x)\ge(\kappa/b)(x-L_s)$ for $x>L_s$, using the least path. For $0<t\le\tau=\kappa/b$ these bounds give a maximum of $F_s(x)-tx$ at $R_s$ and a minimum at $L_s$. Points outside the support interval cannot beat those endpoints, since $F_s$ is constant on either side.

### Finite certificate for the remaining slopes

Let $A_s(a)=\sum_{d<a}p_s(d)$. In a radix cell $x=(a+y)/b$, with $0\le y\le1$, the distribution identity gives

$$
F_s(x)-tx=A_s(a)-ta/b+p_s(a)F_{s\cdot a}(y)-ty/b.
\tag{2}
$$

For $p_s(a)>0$, evaluating the extremum of (2) reduces to the successor state at slope $t/(bp_s(a))$ with coefficient $p_s(a)$. When $p_s(a)=0$, take $y=0$ for the maximum and $y=1$ for the minimum. Small slopes have the explicit endpoint rules just proved. In an initial length-$k$ cell with index $i$ and mass $\pi_s>0$, the contribution to $H$ is

$$
\sum_{j<i}\pi_j-i b^{-k}+\pi_s\big[F_s(y)-(b^{-k}/\pi_s)y\big].
\tag{3}
$$

A zero-mass initial cell is affine and uses its two endpoints.

Starting from the slopes in (3), explore positive successors while their slopes exceed $\tau$. Such slopes are initial slopes divided by path multiplier products bounded above by the largest initial slope divided by $\tau$. Each path product factors into that of a simple path and those of simple cycles by successive cycle deletion. All simple path products are at least $\kappa$. Among the finitely many simple cycles with multiplier product strictly above one, let $\gamma>1$ be the smallest product, if any exist. The number of such factors in a product bounded by $M$ is bounded by any integer $r$ with $\kappa\gamma^r>M$. Cycles of multiplier product one contribute a factor of one. Thus only finitely many products and active slopes occur. The successors at or below $\tau$ are also finite, because each active pair has only $b$ successors.

For either extremum, a certificate lists this finite graph and a rational value at every pair of state and slope. It checks the terminal formulas and checks each value against all digit choices in (2), with equality for at least one choice. To see that there is such a rational certificate, choose, at every active pair, a digit branch realizing the true optimum. The choice exists by continuity. Following these choices either terminates or eventually repeats a pair. An affine recurrence along a cycle has the form $v=c+Pv$ for rational $c$ and $P<1$ by condition 2 on the underlying state graph. Thus the cycle value is $c/(1-P)$, and rationality propagates back along the paths. One algorithm enumerates the finite lists of choices, solves their recurrences and tests the inequalities. For soundness, iterating the inequalities down any digit path bounds its objective by the certified value in the required direction. The remainder on an infinite positive path tends to zero, since its probability tends to zero and the active slopes and values are bounded. The equality choices attain the bound by the same argument, or by evaluating their terminal endpoints. Their expansions are ultimately periodic, including after a terminal greedy path. Taking the two extrema in (3) proves (1) with rational endpoints. The word-law test follows because uniform length $k+1$ gives $\pi_s=b^{-k}$ and $p_s(a)=1/b$ at every state, which makes every longer word uniform. Uniformity at any length implies uniformity at each shorter length by summing over extensions.

### An explicit example at every radix and order

Exact order $k$ already occurs in classical periodic constructions. Repeating a de Bruijn cycle gives every $k$-word once per period, while at most $b^k$ of the $b^{k+1}$ longer words can occur. The construction below combines exact order $k$ with computable disjunctivity and an explicit rational value of the limiting discrepancy. [Good, *Normal Recurring Decimals* (1946)](https://doi.org/10.1112/jlms/s1-21.3.167) · [Long, *On real numbers having normality of order k* (1966), §2](https://msp.org/pjm/1966/18-1/pjm-v18-n1-p15-s.pdf)

**Paper proof.** Let $b\ge2$ and $k\ge2$. All rows choose a uniform digit except the states $a0^{k-1}$, which emit the digit given by the permutation $\sigma$ swapping $0$ and $1$ and fixing every other digit. The vector $\pi_s=b^{-k}$ is stationary. For a target state $va$ with $|v|=k-1$, the incoming states are the words $dv$. If $v=0^{k-1}$ their transition probabilities into $va$ sum to one by the permutation. Otherwise they sum to one by uniformity. Every positive probability is at least $1/b$. At most two deterministic steps can occur consecutively because an emitted nonzero digit leaves the deterministic states when $k\ge2$, and the deterministic zero is followed by a forced one. Theorem 1 applies. The word $0^{k+1}$ is absent from the limiting law, since $0^k$ forces a one. Thus the order is exactly $k$. In the disjunctive real of §1, even this zero-frequency word occurs.

Here $\kappa=1$, and the initial cell slopes in (3) are one. At slope one a uniform row gives $b^{-1}(F_{s\cdot a}(y)-y)$ in each subcell, by (2). Let $m$ and $M$ be the global minimum and maximum of $F_s(x)-x$ over all states and cuts. In the row forcing 0 the conditional CDF at $1/b$ is 1, so $M\ge1-1/b>0$. In the row forcing $b-1$ the conditional CDF at $(b-1)/b$ is 0 by continuity, so $m\le-(b-1)/b<0$. Every uniform row takes values in $[m/b,M/b]\subset(m,M)$. Hence both global extrema occur in deterministic rows. There the allowed successor has slope $1/b$, so the small-slope rule gives the extrema at the two support endpoints of the deterministic row itself. Its values there are $1-R_s$ and $-L_s$. On the two gaps outside the forced cell, the extreme values also cannot exceed these in the corresponding directions.

From a state ending in a nonzero digit the greatest path is $(b-1)^\infty$. A forced digit $d\ge1$ therefore gives right endpoint $(d+1)/b$. A forced zero leads to $0^k$, which next forces one and then allows the greatest path, giving right endpoint $2/b^2$. For the least path after a forced one, the tail is the repetition of $0^k1$, with value $r_1=1/(b^{k+1}-1)$. Indeed, $k-1$ zeros reach $10^{k-1}$, which forces another zero, and $0^k$ then forces one. After a forced $d\ge2$, the least path repeats $0^{k-1}d$, with value $r_d=d/(b^k-1)$. Thus the left endpoint after forcing $d\ge1$ is $(d+r_d)/b$. A forced zero has left endpoint $(1+r_1)/b^2$. The smallest right endpoint comes from forcing zero. The largest left endpoint comes from forcing $b-1$, since each tail is strictly between zero and one and the forced zero has left endpoint below $1/b$. Each initial cell has zero intercept and weight $b^{-k}$ in (3). Therefore

$$
D_\infty=b^{-k}\left(1-\frac{2}{b^2}+\frac{b-1+r_{b-1}}b\right).
\tag{4}
$$

The binary order-two value is $15/56$, and the ternary order-two value is $55/324$. One maximizing endpoint is $(b^{k-1}+2/b^2)/b^k$. One minimizing endpoint is $(\sigma^{-1}(b-1)b^{k-1}+(b-1+r_{b-1})/b)/b^k$.

**Finite certificate.** The verifier checks (4), both rational endpoints, the first failing depth and a mixed-law Euler period. It also checks a four-state binary input with a probability below $1/2$. In state order $00,01,10,11$, the rows are $(0,1),(1/3,2/3),(1,0),(1/2,1/2)$ and the stationary weights are $(3,3,3,4)/13$. The edge $01\to10$ has multiplier $2/3$. The potential check gives $\kappa=2/3$. The rational minimum and maximum are $-1/7$ at $1/7$ and $7/104$ at $5/8$, giving discrepancy $153/728$. The verifier checks the finite branch comparisons and evaluates the distribution independently at those endpoints. Direct grid sums also bound the extrema in each case.

## 3. Binary Bernoulli laws and the failure of rational endpoints

There is a limitation on extending the graph hypothesis to fully supported laws. In the last-$k$-digit graph with all $p_s(a)>0$, each vertex has $b$ incoming and $b$ outgoing edges. Its edges split into directed cycles by the same balanced-trail argument as in §1. Condition 1 would make the product of all multipliers at least one. But in each row the product of the $b$ multipliers is at most one by the arithmetic and geometric mean inequality, because their sum is $b$. All products would have to equal one, forcing all $p_s(a)=1/b$. The next theorem treats a nonuniform full-support family directly.

**Theorem 2 (Paper proof).** For the binary Bernoulli law with zero probability $1/2<p<1$, let $q=1-p$ and let $F$ be its cumulative function on $[0,1]$. For every $t>0$, the following rule specifies a maximizing point of $F(x)-tx$ digit by digit with threshold $T=4pq$. Choose zero for $t>T$ and one for $t<T$, with either digit permitted at equality. On choosing digit $d$, divide $t$ by $2p$ if $d=0$ and by $2q$ if $d=1$. For rational $p$ and initial slope $t=1$, there is a unique maximizing point $x_*$ and it is irrational. Every real with this law has limiting discrepancy $F(x_*)-x_*$. No interval with both endpoints rational attains the discrepancy of the limiting law.

The function $F$ is the classical Lebesgue singular function. Kawamura uses the same binary coin-toss distribution to study its derivatives. The results here concern the global extrema of $F(x)-tx$. [Kawamura, On the set of points where Lebesgue's singular function has the derivative zero](https://doi.org/10.3792/pjaa.87.162)

### Proof of the digit rule

The two branches are $F(y/2)=pF(y)$ and $F((1+y)/2)=p+qF(y)$. They follow by conditioning on the first digit and hold at all endpoints by continuity. Let the left and right branch maxima of $F(x)-tx$ be taken over the two closed half intervals. They depend continuously on $t$, since changing $t$ by $\eta$ changes all objective values by at most $|\eta|$. At $t<q$ the right value at $1$ exceeds $p$, an upper bound on the left half. At $t>2$ the left value at $0$ exceeds every right value.

The midpoint can never be a global maximizer for $t>0$. At $x=1/2-2^{-n-1}$ the loss in $F$ from the midpoint is $p q^n$, the mass of the binary cylinder $01^n$, whereas the improvement in the penalty is $t\,2^{-n-1}$. The improvement is larger for large $n$ since $2q<1$. At any equality slope $s$ of the two maxima, there are therefore maximizers strictly on each side. For $t>s$ a left maximizer at $s$ beats every right point, because its penalty increases strictly less. For $t<s$ the right maximizer beats every left point by the reverse comparison. Thus the continuity crossing is unique.

At slope $s$, a maximizing point in the left branch has successor slope $s/(2p)<s$, so its second digit must be one. A maximizer in the right branch has successor slope $s/(2q)>s$, so its second digit must be zero. After either pair of digits the successor slope is $s/(4pq)$, so the same optimal tail $y$ works for both branches. The two points are $(1+y)/4$ and $(2+y)/4$. Their $F$ values differ by $p-p^2=pq$ because the tail coefficients in the two branch expansions are both $pq$. Their objectives tie exactly at $s=4pq$. Recursing from any slope selects nested closed binary intervals that contain maximizers. Their lengths tend to zero. Continuity gives a maximizing point at their common limit.

### Irrationality, limiting discrepancy and error bound

For rational $p$, write $2p=a/m$ in lowest terms. Then $2q=(2m-a)/m$ also has reduced denominator $m>1$. For nonnegative integers $i,j$ with $i+j>0$, the numerator of $(2p)^i(2q)^j$ is coprime to $m$ and the denominator is $m^{i+j}$, so the product cannot be one. Starting at $t=1$, after any digits with zero and one counts $i,j$, equality of the slope with $T=(2p)(2q)$ would give a forbidden unit product with exponents $i+1,j+1$. Thus every digit choice is strict and the maximizer is unique.

Set $A=\log(2p)>0$, $B=-\log(2q)>0$ and $u=\log(t/T)$. The update subtracts $A$ if $u>0$ and adds $B$ if $u<0$. The initial value $u=B-A$ lies strictly between $-A$ and $B$, and the update preserves this interval. This is rotation by $B$ modulo $A+B$, expressed using that interval. Its angle divided by the circumference is irrational, since a positive integer relation $iA=jB$ would again give a forbidden unit product. Also, an eventually periodic digit sequence would multiply the slope once per period by a fixed factor $(2p)^{-i}(2q)^{-j}\ne1$. That would eventually take the slope outside its fixed interval $[T/(2p),T/(2q)]$. Thus the maximizing digits are not eventually periodic, which makes $x_*$ irrational. Rational binary expansions are eventually periodic by the finite remainders in long division, with the second expansion of a dyadic rational eventually all ones.

Writing $H=F-\mathrm{id}$ in either half interval gives a nonnegative affine term plus $pH(y)$ or $qH(y)$. The affine terms are $(p-1/2)y$ and $(p-1/2)(1-y)$ respectively. Iteration makes the remaining bounded term tend to zero, since $p,q<1$. Therefore $H\ge0$, with equality at $0,1$. Its range is exactly $H(x_*)$, yielding (1). Attaining this range requires the unique irrational maximizer as one endpoint, which excludes every finite search restricted to rational endpoints as a method for attaining the exact range.

For a prefix interval $[\ell,\ell+2^{-m}]$ selected by the comparison rule, let $r=\ell+2^{-m}$. Both $F(\ell)$ and $F(r)$ are rational cylinder sums. Monotonicity gives the enclosure

$$
\max(F(\ell)-\ell,F(r)-r)
\ \le\ D_\infty\ \le\ F(r)-\ell .
\tag{5}
$$

The width is at most $2^{-m}$. Track the prefix mass multiplicatively, and when the next digit is one add the preceding zero-child mass to $F(\ell)$. This computes (5) in $m$ rational updates. The product word law is $p^i q^j$ for a word with $i$ zeros and $j$ ones. It meets the two consistency identities and its largest cylinder mass tends to zero. Section 1 gives an explicit computable disjunctive real with that law. Its zero frequency $p$ makes it simply nonnormal. The discrepancy is positive because $H(1/2)=p-1/2>0$, and it is less than one because its maximum is at an interior point $x_*>0$ and $F(x_*)\le1$. For $p=1/2$, the cylinder law is uniform, giving a normal real by the same construction and discrepancy zero.

**Finite certificate.** The verifier checks strict branch decisions against exhaustive rational grids, the tie identity by direct CDF evaluation, and 100-digit comparison prefixes for $p=2/3,3/4,4/5$. For $p=3/4$ it encloses $D_\infty$ in $[368879948079,368879948080]/10^{12}$. These arithmetic instances check the stated formulas. The limits follow from the proofs above.

## 4. Limits of the argument and Lean 4 interfaces

The attempt to get a finite Markov slope graph from rational probabilities alone breaks already for the biased Bernoulli law. A positive-probability low-weight loop makes the slope grow without bound along some paths, and even the optimizing path at slope one has infinitely many slope values. A certificate that searches only a finite radix grid cannot attain the exact Bernoulli range. Equation (5) resolves arbitrary prescribed precision, while the rationality of the discrepancy value itself in the biased rational cases is **Open** here. The Markov proof gives a sufficient cycle condition and leaves other Markov laws outside its scope. These results concern explicitly constructed laws. No conclusion for a classical benchmark or priority claim follows from this investigation.

The clean Lean interfaces are these.

- Define a finite labeled transition graph with rational probabilities and a rational potential on vertices. Prove by path induction that the multiplier bound telescopes, and by cycle erasure that a lower cycle-product bound yields the potential. Separate the probability-one-cycle test and its uniform contraction consequence.
- State the finite certificate soundness lemma for two rational vectors on a finite graph of pairs of state and slope. Allow affine terminal values and require a value inequality for every branch and equality for a chosen branch. Prove that iteration with vanishing discounted remainder validates the bounds, and that a deterministic policy gives a rational value and ultimately periodic endpoint. Keep reachability finiteness as a separate lemma using simple cycle products.
- Formalize the two-branch crossing theorem for a continuous nondecreasing $F$ with the Bernoulli branch identities. Separate the strict midpoint exclusion, the $01$ versus $10$ calculation and the coprime-denominator invariant. The last lemma can prove aperiodicity without formalizing logarithms or rotation.
- Connect the extrema to orbit discrepancy via monotone grid bounds and cylinder-frequency convergence. The periodic-word construction can use a separate lemma taking balanced rational cylinder counts to a cyclic word with exactly those counts.

This note makes no Lean verification claim. The cycle hypotheses and rational bias are input conditions of the proved theorems. No **Conditional** conclusion based on an unproved hypothesis is used.
