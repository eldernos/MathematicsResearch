# Correction capacity and arithmetic information transfer

**Paper proof.** For integers $b\ge2$ and $k\ge1$, put

~~~math
X_{b,k}=\sum_{n\ge1} b^{-(kn-\omega(n))},
~~~

where $\omega(n)$ counts distinct prime divisors. In its canonical base-$b$ digits, the union of the words $0^ka$ over $1\le a<b$ has positive lower frequency, as does the union of the words $a0^k$. In particular, the binary squarefree Lambert value $E^*(4)=\sum_{m\ge1}\mu(m)^2/(4^m-1)=X_{2,2}$ has positive lower frequencies of both **001** and **100**, and $D^+(E^*(4);4)<1$. More generally $D^+(X_{b,k};b^s)<1$ for $1\le s\le k$. The proof combines the many-source collision theorem with the sharp upper pair comparison for anchor occupancy. Each input admits a countermodel separately. [Intrinsic proof](#e5-long-zero-runs-in-the-actual-squarefree-arrival-series)

The other deductions concern the exact collision law given mark-dependent list capacities, entropy transfer across signed rational fronts, a sharper conditional crossing test on the actual Taylor–atanh clock, and uniform bounds for normal translates. Logarithms and Shannon entropies are in nats. Lower frequencies throughout are ordinary liminf frequencies over consecutive starts. The new deductions are written proofs. The Taylor–atanh crossing conclusion is conditional and the script checks finite identities. Cross-model review is not independent human peer review.

## E1. Sharp occupancy under an average correction budget

A row consists of $m$ provisional states with the same mark and provisional value. Their corrected destinations have multiplicities $n_j$, with $\sum_j n_j=m$. Each occurrence of destination $j$ costs at least $c_j$, where increments of cost have been normalized so that $0=c_0\le c_1\le\cdots$. Fix a desired group size $r\ge2$ and let $g=\sum_j\lfloor n_j/r\rfloor$, the maximum number of disjoint equal-output $r$-tuples in the row. For a nonnegative integer $v$, define $F_r(v)$ by filling $v$ places in increasing order of cost with capacity $r-1$ places per destination. Thus $F_r(v)$ is the sum of the first $v$ entries of the cost list with each entry repeated $r-1$ times. Use $+\infty$ when there are too few places.

The exact least total cost at a prescribed $g$ is $F_r(m-rg)$. In fact the remainders $n_j\bmod r$ pay at least this cost. Conversely, fill the cheapest $m-rg$ places and put all $g$ groups at destination zero. Interpolate the **finite** values of $F_r(m-rg)$ linearly between consecutive integers $g$, calling the result $f(g)$. The slopes of $F_r$ are nondecreasing, so $f$ is convex and nonincreasing on its feasible interval. For a law of rows with average total cost at most $M$,

~~~math
f(\mathbb E g)\le M.
~~~

The bound is optimal over row laws with these data. Mix the two consecutive optimal rows bracketing the smallest $g$ for which the interpolant is at most $M$. A row-independent cost offset adds $m$ times that offset to every row cost. If group size, row size or costs vary with a mark, use the interpolant separately on each positive-mass mark: the sharp feasible region is the marked epigraph $f_z(\mathbb E[g\mid Z=z])\le \mathbb E[\mathrm{cost}\mid Z=z]$ with the **same** mark weights as the original sample. Keeping those weights and applying the mixture construction on each mark proves sharpness for the combined budget as well.

For nonnegative integer displacements the costs are $c_j=j$. With $v=(r-1)a+d$, $0\le d<r-1$, one has $F_r(v)=(r-1)a(a-1)/2+ad$. In the Phase 33 binary collision proof each retained 256-source row has conditional expected total omitted-prime count below $10240$. This bound holds on the actual retained event for each set of offsets. All sources share the truncated arrival and displacement is the omitted-prime count. For pairs, $f(56)=10296$ and $f(57)=10011$, giving $\mathbb E g>56+56/285$. For quadruples, $f(1)=10458$ and $f(2)=10127$, giving $\mathbb E g>1+218/331$. In particular a fraction at least $(1+218/331)/64$ of the retained rows have a quadruple. The original bounded second moment and unique-base reconstruction still use the original retained-event probabilities. They give a positive density of **source-disjoint** groups. For other fixed stretches and group sizes use the already proved GF-117, where the row size can depend on both parameters. [Actual conditional cost and second moment](../phase33/e-star.md#completing-the-collisions-and-counting-the-bases) · [Fixed multiplicities](../phase33/e-star.md#arbitrary-fixed-multiplicity-and-a-base-three-application)

## E2. Signed rational stages and information rates

Let $x$ be any real and assign consecutive blocks of digit positions to fixed rational values $v$. Suppose that at every position $j$ assigned to $v$ the scaled error satisfies $b^j|x-v|<1$. Read the provisional digit at $j$ from $\lfloor b^jv\rfloor\bmod b$. In a given block, the difference $\lfloor b^jx\rfloor-\lfloor b^jv\rfloor$ is in $\{0,1\}$ or $\{-1,0\}$, depending on the sign of $x-v$. A nonzero difference persists to the end of the block. For example after a $+1$ difference the next difference is $b+d_{j+1}-w_{j+1}\ge1$, so it is exactly $1$ and the two digits are $0,b-1$. A negative difference exchanges the roles. This also applies when a block is cut by the prefix endpoint.

If $B_N$ stage portions meet the first $N$ places, at most $2LB_N$ complete $L$-windows cross a boundary or meet the first corrected digit of a block. All other windows are equal, or one is $0^L$ and the other $(b-1)^L$. Coalescing these two words yields a common good reading even when the sign changes from block to block. Consequently all other word frequencies change by at most $2LB_N/(N-L+1)$. If $B_N=o(N)$, every simultaneous fixed-width limit has a common coalesced law. Splitting its one two-word cell changes entropy by at most $\log2$ and collision probability by a factor at most two, in either direction. The ordered empirical collision exponents agree, as do the lower and strong finite-state dimensions by the overlapping-to-aligned entropy argument of GF-110. In particular an all-prefix lower bound on any mixed word transfers. The two extreme words may change even at fixed width. A linear coalesced mass is possible, as in the equality case of GF-110. [Factorial proof and block convention](../phase32/factorial-information.md) · [Exact original factorial suffix law](../phase31/classical-innovation-frontiers.md#factorial-suffixes-and-the-rational-digits-of-e)

The bounded-list argument gives another form that also allows a bounded scaled error larger than one. If the floor difference has absolute value at most $M$ on every assigned position, any stage-interior word read in either direction has at most $2M+1$ readings of its counterpart, since the prefix difference at the **right** endpoint determines their difference modulo $b^L$. The exceptional fraction from crossings is at most $(L-1)B_N/(N-L+1)$. The finite Shannon list inequality and GF-122 give two-way rate transfer at fixed $M$ when the prefix limit precedes width growth. At specified simultaneous cutoffs the explicit bounds also apply. The special $\pm1$ geometry above supplies the additional fixed-word transfer, which the bounded-list hypothesis alone leaves undetermined. An exception of mass $\epsilon$ can put all its weight on one word and contribute $\epsilon^2$ to collision probability. For example, copying a uniform $M'$-label reading off a flag of probability $\epsilon$, and using a new constant label on the flag, gives $Q=(1-\epsilon)^2/M'+\epsilon^2$. This sharply distinguishes Shannon transfer from collision transfer when the flag fraction tends to zero subexponentially in the width. [GF-111 list bound](../phase32/coupled-information.md#finite-common-information) · [GF-122](../phase33/collision-tail.md)

For an explicit reciprocal with alternating approximation signs, let $s_m=2+\sum_{j=1}^m(-1)^j b^{-j^2}$ and $x=1/s_\infty$. All denominators lie in $[3/2,2]$. The alternating-series estimate gives $0<|1/s_m-x|\le(4/9)b^{-(m+1)^2}$ and the signs alternate. At digit $n$ use the least $m\ge0$ with $(m+1)^2\ge n$. There are $O(\sqrt N)$ portions, so the preceding information identities apply. At growing width $L=\lfloor c\log N\rfloor$ the exceptional fraction is $O(L/\sqrt N)$. An arithmetic reading with collision probability at most $\exp(-\kappa L+o(L))$ gives the other reading an exponent at least $\min(\kappa,1/c)$. The dimension identity and the fixed-word transfer are unconditional. A positive exponent for that reciprocal would require an estimate on one of the readings.

## E3. Marked collision capacities and the Taylor–atanh clock

### An exact envelope for heterogeneous lists

Sample one joint reading $(D,A,Z)$, with true word $D$, arithmetic word $A$, and mark $Z$. Fix $z$ of positive mass and work with probabilities conditional on this mark. Write $a_1\ge a_2\ge\cdots$ for the masses of the arithmetic labels. Off an exceptional event of conditional mass $\epsilon$, each true label has at most a prescribed number of distinct arithmetic labels in its row. Sort these capacities $k_1\ge k_2\ge\cdots$ and set $K_i=\sum_{j\le i} k_j$. If $p^\downarrow$ is the true mass vector in decreasing order, then

~~~math
\sum_{j=1}^i p^\downarrow_j
\le \epsilon+\min\left(1-\epsilon,\sum_{\ell=1}^{K_i}a_\ell\right)
\qquad(i\ge1).
~~~

Indeed the union of the good lists for any $i$ rows has at most $K_i$ labels. The inequalities are simultaneously sharp given only the separate list capacities, $a$ and $\epsilon$. Take the largest $1-\epsilon$ mass of arithmetic labels in decreasing order, cutting a single atom if necessary. Assign it to the true labels in successive batches of lengths $k_1,k_2,\ldots$, then assign the exceptional mass to the first true label. The feasibility condition is $\sum_{\ell\le K_{\rm total}}a_\ell\ge1-\epsilon$. The batches have nonincreasing mass, since their capacities and the available arithmetic atom sizes are both nonincreasing. Thus this construction yields the majorizing vector $p^*$. It maximizes the collision probability and every convex symmetric functional and minimizes Shannon entropy, by majorization. The construction can be carried out separately in every mark. In particular for $C_2(D\mid Z)=\sum_z\Pr(Z=z)\sqrt{Q(D\mid Z=z)}$, the exact maximum from these constraints is the weighted average of the norms of $p^*_z$. The ceiling is exact for this list capacity model, where no particular arithmetic labels are forbidden in a given row.

If only a mass tail for the list size $k_z(D)$ is available, trim the large rows. For arbitrary per-mark integers $K_z\ge1$ the collision bound is

~~~math
C_2(D\mid Z)\le \sum_z\Pr(Z=z)
\left(\sqrt{K_z}\sqrt{Q(A\mid Z=z)}
+\Pr(E\cup\{k_z(D)>K_z\}\mid Z=z)\right).
~~~

The terms can be minimized individually. This follows from GF-122 on the newly trimmed rows and uses mass of the rows, including the grown tail, rather than a fraction of the *number* of labels. With $K=\exp(\lambda L+o(L))$, total exceptional mass $\exp(-\gamma L+o(L))$ and conditional arithmetic collision norm at most $\exp(-\kappa L/2+o(L))$, the true exponent in $C_2^2$ is at least $\max(0,\min(\kappa-\lambda,2\gamma))$. For $0\le\lambda\le\kappa$, group equal arithmetic masses in batches of $K$ and put the exceptional mass from a flag independent of the arithmetic reading on a new constant label. The two contributions to collision probability have the claimed exponents, so neither exponent improves in general. A single mark suffices for this sharpness test. With many marks, replacing the actual paired conditional laws by their pooled marginals loses information: take a fair binary mark and source, and set $D=A+Z\bmod 2$. Each mark has exact invertibility. Without the mark the two marginal readings are independent. The ordinary Shannon mutual information is zero, whereas the conditional mutual information is $\log2$. [Conditional Shannon bounds](../phase32/coupled-information.md#finite-common-information) · [Conditional collision norm and exceptional bound](../phase33/collision-tail.md#common-clock-marks)

### Crossing at entropy above the clock threshold

For the original binary Taylor–atanh comparison of $\ln2$ use $a=1/u$, rotation rate $\rho=1/\log_2 9$ and threshold $H(z)=9^{z-1}$. Restrict the dyadic coordinate to $1<u<4/3$ so $a>3/4$. The retained two-bit implications are:

- If $0\le z<1-2\rho$, either mixed pair forces disagreement.
- If $1-2\rho\le z<1-\rho$, the pair 10 forces disagreement.
- At the other marks no pair is used.

These follow from the intervals of the pairs, since $H(z)$ is at most $1/4$ in the first range and at most $1/2$ in the second. For actual finite comparisons use strict interiors of the first two mark ranges, and compact subintervals of $(1,4/3)$. Both threshold inequalities then have positive margins on the relevant cylinders away from the mark endpoints. The endpoint loss vanishes when the margins shrink, since the inherited clock measure is Lebesgue.

Write $A,B,C$ for these consecutive mark regions. Under addition of $\rho$ modulo one each $B$ is followed by $C$, each $C$ is preceded by $B$, and the next mark after a $C$ lies in $A$. Since $1/4<\rho<1/3$, there are one or two consecutive $A$ marks before each $B$. Cut a block of digits at each $C$ **edge** between consecutive digits. A complete packet has three or four digits and contains an equality run followed by one directed edge forbidding 10. It has exactly three allowed words: the common first bit and last bit may be $00,01,11$. This exploits the order of the original rotation, beyond the one marked cylinder in GF-123.

For any invariant law at this slice with a uniform rotation marginal, let $p$ be the probability of violating the retained pair rules, and let $h$ be the entropy rate of its binary marginal. Then

~~~math
h\le \rho\log3+H_2(p)+4p\log2,
~~~

where $H_2(t)=-t\log t-(1-t)\log(1-t)$. Reveal the length-$L-1$ mark itinerary, which has at most $3L$ possibilities up to null endpoints because the translated interval endpoints partition the circle. Reveal next the violation flag at each edge, at entropy cost at most $(L-1)H_2(p)$ by subadditivity. Conditional on these data, each complete good packet costs at most $\log3$, each bad packet at most $4\log2$, and the two incomplete packets have bounded length. The expected number of complete packets is $\rho L+O(1)$ and the expected number of bad packets is at most $(L-1)p$. Divide by $L$. At $p=0$ the ceiling $\rho\log3$ is sharp for the retained rules: given the two-sided rotation mark, choose independently and uniformly one of the three allowed words in each packet. The joint law is stationary and its marginal conditional entropy given the packet itinerary has rate $\rho\log3$. The full moving-threshold agreement set can impose more constraints.

**Conditional actual-orbit consequence.** On any compact dyadic interval $I\subset(1,4/3)$ of positive length, take an empirical limit of the clock and the canonical $\ln2$ digit sequence along dyadic blocks. The actual mark law is $du\,dz$ on this window after normalization and the limiting update is $(u,z,d)\mapsto(u,z+\rho,\sigma d)$. The same endpoint argument used for the circle law applies to the symbolic digit sequence. Let $e$ be a limit of the actual prefix-disagreement fractions along the same subsequence. The strict-margin test shows that the limiting average retained violation probability $\bar p$ is at most $e$. Averaging the slice bounds and applying concavity of $H_2$ bounds the average slice entropy by $\rho\log3+H_2(\bar p)+4\bar p\log2$. For $e\le1/2$ this is at most $\rho\log3+H_2(e)+4e\log2$, since the added terms increase up to $1/2$. In particular if $e=0$, almost every slice has entropy at most $\rho\log3$. A uniform positive gap above that threshold in average slice entropy for all limits on $I$ forces positive lower disagreement density on those windows. The clocks alone leave the actual initial $\ln2$ phase unrestricted at this level, and GF-123 gives a positive-entropy zero-disagreement joining for the full comparison. A sufficiently high entropy bound on the actual orbit remains open. [Exact rational error clocks](../phase31/marked-coupling.md#the-natural-pair-has-two-clocks) · [GF-123 full-threshold survivor](../phase33/marked-survivor.md)

## E4. Complexity, recurrent words and empirical entropy

For a single infinite digit string the topological entropy of its orbit closure counts all occurring words. The closed set of limit points of its successive shifts counts words occurring infinitely often. Both word counts can be maximal even when neither finite-state dimension is positive. Start with $0^\infty$ and insert copies of every finite word infinitely often on intervals of total density zero. For example enumerate a sequence of words in which each word appears infinitely often, and put its $i$th word at a position larger than $2^i$ times the cumulative inserted length, with the intervals disjoint. The inserted positions and every fixed-radius enlargement have density zero. All empirical limits are the point mass on $0^\infty$, giving zero lower and strong dimension and $D_N\to1$. Starting with $(01)^\infty$ and replacing sparse intervals by the same words instead preserves simple normality and gives zero dimensions, maximum recurrent complexity, and $D_N(\,\cdot\,;4)\to1$ if the replacements keep the surrounding parity fixed. Its odd-lag mismatch frequencies tend to one and its even-lag mismatch frequencies tend to zero.

Positive lower frequency of **every** word can also coexist with zero dimensions. For each binary word $w$, take the uniform law on the cycle $w^\infty$. Mix all those laws with strictly positive weights of sum one. The weights can be chosen invariant under complementation to obtain a simply normal example. The mixture $\mu$ has full symbolic support. It has entropy rate zero: reveal which of the first $m$ components applies or whether the sample is in the remaining tail of mass $\epsilon_m$. The resulting word entropy is at most a constant depending on $m$ plus $\epsilon_m L\log2$. First let $L$ increase, then let $m$ increase. A generic digit string for this mixture can be constructed by approximating successively more cylinder counts to error $1/j$ with periodic strings: approximate the first finitely many mixture weights by rational ratios of lengths, and concatenate long runs of each corresponding cycle into one period. Boundary fractions for width at most $j$ can be made arbitrarily small. Concatenate whole repetitions of the successive periods, with the length before stage $j$ at least $j$ times the next period length. At any intermediate cutoff the incomplete period then contributes at most $1/j$, and the complete periods contribute a weighted average of increasingly accurate laws. Thus the generic string has all word frequencies $\mu[w]>0$, zero lower and strong finite-state dimension and strictly subunit upper discrepancy in every power of two by GF-114.

Conversely, a stationary binary chain with transitions $0\to0,1$ equally likely and $1\to0$ surely has entropy $(2/3)\log2$ and excludes 11. Also, the mixture of fair Bernoulli and $0^\infty$, with weights $1-\theta$ and $\theta$ in $(0,1)$, has Shannon entropy rate $(1-\theta)\log2$ but $Q_L\ge\theta^2$ at every width, hence zero collision exponent. These are distinct obstructions: the support can be small at positive Shannon rate, and the collision exponent can vanish even at nearly maximal Shannon rate with full support. Prefix lower and upper entropy have different quantifiers as well. Alternating prefixes dominated by zero runs and prefixes dominated by repetitions of increasingly large uniform de Bruijn cycles yields lower dimension zero and strong dimension one. The periods and repetition counts can be chosen so the cylinder errors and the fractions of earlier digits tend to zero along the respective endpoints. The two endpoint laws suffice for the dimension statements by the overlapping entropy characterization.

On the actual signed Lambert value $E_+(8)$, GF-128 gives positive lower frequency of every word, and the signed-code bound in E6 gives strong dimension at most $F(0.302728)/\log2<1$. Thus all empirical limits have full support and a uniform entropy deficit. The word input alone admits fair Bernoulli. The entropy input alone admits $0^\infty$. This conclusion gives neither a positive lower entropy rate for the intrinsic orbit nor uniform lower frequencies as word length increases. [GF-110 entropy characterization](../phase32/factorial-information.md#aligned-and-overlapping-entropy-extrema) · [GF-128 arithmetic word bounds](../phase33/signed-isolation.md#applying-the-reconstructed-marked-estimates) · [GF-114 period test](../phase32/lambert-power-radices.md#a-word-absent-from-the-periodic-blocks)

## E5. Long zero runs in the actual squarefree arrival series

At each column $j\ge1$ in $X_{b,k}$ let $A_j$ count sources with $kn-\omega(n)=j$. Put $C_j=\lfloor\sum_{\ell>j}A_\ell b^{j-\ell}\rfloor$, the incoming carry at column $j$, and let $d_j$ be the actual digit. Then

~~~math
A_j+C_j=d_j+b C_{j-1}.
~~~

Indeed taking the two consecutive floors of $b^jX_{b,k}$ subtracts their common head and leaves precisely this identity. All arrival columns are positive. The bound $\omega(n)\le\log_2 n$ gives $A_j=O_k(\log(j+2))$, $\sum_{j\le N}A_j=N/k+O_k(\log(N+2))$ and $C_N=O_{b,k}(\log(N+2))$. For the cumulative count, all $n\le N/k$ are included and any further contributing $n$ is at most $N/k+O_k(\log(N+2))$. The geometric weights in $C_N$ make the column bound summable.

Call $j$ dead when $A_j=C_j=0$, equivalently $d_j=C_{j-1}=0$. Summing
$d_j+C_{j-1}=A_j+C_j-(b-1)C_{j-1}$ gives at most $N/k+O_{b,k}(\log(N+2))$ for the total cost $\sum_{j\le N}(d_j+C_{j-1})$. Each nondead column costs at least one. If a column contains $v\ge1$ disjoint groups of $2b$ arrivals, it has $C_{j-1}\ge2v$, so the cost of that column exceeds one by at least $v$. Apply GF-117 with multiplicity $2b$ and source cutoff $\lfloor N/k\rfloor$. It gives $\gg_{b,k}N$ source-disjoint groups through column $N$. Thus, writing $U_N$ for the number of nondead columns in the prefix, there is a constant $\eta>0$ with

~~~math
\limsup_{N\to\infty} U_N/N\le 1/k-\eta.
~~~

This uses excess cost above the nondead indicator. A bound just on the output digit mean does not record that excess. [Many-source arithmetic](../phase33/e-star.md#arbitrary-fixed-multiplicity-and-a-base-three-application) · [Carry identity and original dead-column charge](../phase31/reviews/ordinary-e4.md#turning-coverage-into-binary-word-starts)

The second arithmetic input is that, given $\epsilon>0$, there is a fixed $G$ with lower occupied-window frequency at least $1-\epsilon$ for the columns $kn-\omega(n)$. Here an occupied window means a length-$G$ window with at least one raw arrival. This is the sharp upper pair comparison of GF-42 and the GF-106 reconstruction with displacement $V(n)=\omega(n)$. To see the substitution, keep sources $n\le M=\lfloor N/k\rfloor$ whose product of distinct primes from $(P_0,M^\alpha]$ is at most $M^{1/8}$. The omission costs at most $8\alpha+o(1)$ by Markov and the log-weighted prime Mertens estimate. The omitted part of $\omega$ on the retained set is at most $B=\pi(P_0)+\lfloor1/\alpha\rfloor$. Prime-square exclusions are unnecessary for $\omega$. In the pair sum for a shift $d$, primes dividing $d$ cancel and the two retained products of the other primes are coprime with product at most $M^{1/4}$. These are the inputs to the same CRT upper comparison on the two disjoint prime sets. For the far-shift estimate use $V=\omega$ directly. The central one-sided Gaussian sum and upper sieve factor $S=(1-32\alpha/3)^{-1}$ therefore give the lower occupied fraction

~~~math
\frac{(1-8\alpha)^2}{k/G+S(1+B/G)^2}
~~~

for sufficiently small fixed $\alpha>0$. Take $\alpha$ small first and then $G$ large. This deduction uses an upper bound on a window second moment, while the many-source step gives a lower bound on selected exact coincidences. [Sharp pair comparison and its large-shift bound](../phase31/reviews/ordinary-e4.md#arithmetic-pair-bound-and-the-published-source) · [GF-42, §1.3](../phase25/generalized-lambert-and-eplus.md)

For the finite synthesis, let $V_N$ count dead columns $j$ whose next $G$ columns are wholly in the prefix and contain an arrival. Let $M_N$ count empty length-$G$ raw windows wholly in the prefix with first column at least two. Then $V_N\ge N-U_N-M_N-G$. Each retained dead $j$ has a nonzero output digit within the next $G$ places. Otherwise, given $C_j=0$, the carry identity forces both $A_i=0$ and $C_i=0$ successively for $j<i\le j+G$, contradicting the anchor. At most $(k-1)U_N$ retained charges lie in runs with fewer than $k$ zero digits before the next nonzero digit, counting from the run's first zero (or the start of the prefix). Assign those charges to their following digit, which is nondead. Each of the remaining runs has at most $G$ charges, contributes one occurrence from the union of $0^ka$, and contributes one from the union of $a0^k$ unless it is the initial run. Writing either word-union count as $T_N$, we obtain the exact certificate

~~~math
G T_N\ge N-kU_N-M_N-2G.
~~~

All quantities concern the same prefix and the same arithmetic carry process. Choose $\epsilon<k\eta/2$ in the occupancy input. The lower limit of $T_N/N$ is then at least $(k\eta-\epsilon)/G>0$. A word in the forward union breaks every period $s\le k$ by comparing its final nonzero digit with the digit $s$ places before it. Apply GF-114 to the union of lag-$s$ violations, charging each forward occurrence at its associated lag-$s$ start. In particular the upper discrepancy gap for $E^*(4)$ in radix 4 is at least $\min(1/16,(2\eta-\epsilon)/(2G))$. The proof covers each $s\le k$. It leaves longer words and the exact discrepancy open. [Stationary certificate framework GF-76](../phase29/distributional-constraint-synthesis.md) · [Power-radix deduction GF-114](../phase32/lambert-power-radices.md#a-word-absent-from-the-periodic-blocks)

**Separate-input controls.** Both have raw mass per column tending to $1/k$ and uniformly bounded boundary carries. For coverage alone put a single unit in each column $kj$ for $j\ge1$. Every window of length $k$ is occupied, with no occurrences of $0^ka$ in the completed digits. For the collision input alone use consecutive cycles of lengths $kb^2j$ for $j=1,2,\ldots$, with $A_i=b^2$ in the first $j$ columns of cycle $j$ and zero in the rest. There are linearly many disjoint $2b$-groups through every large prefix, since $b^2\ge2b$, and the completed fractional digit sequence has one run of ones per cycle up to a fixed translation of the columns by two. The forward and reverse word counts have zero density. The special coverage control $b=2,k=1$ sums to the integer one and has canonical zero fractional digits, so its word count is also zero. These controls separate the two inputs in the same positive-integer carry model. They do not have the arithmetic displacement $\omega(n)$ of the theorem.

## E6. Entropy and finite guards for normal translates

Let $y$ be normal in base $b$ and $x=y\pm z$. Use any simultaneous empirical limit of the overlapping symbolic digit measures. Denote the marginal entropy rates of $x,z$ by $h_x,h_z$. The two end-carry possibilities give

~~~math
h_x+h_z\ge\log b.
~~~

This is the joining inequality behind GF-103 and the point-entropy inequalities of Bergelson–Downarowicz. For a lag $s$, let $p_s$ be the limiting probability that two output digits $s$ places apart differ. The first $s$ digits, mismatch indicators and the choice of a replacement digit at each mismatch encode each output word. By stationarity and the Shannon chain bound,

~~~math
H_2(p_s)+p_s\log(b-1)\ge\log b-h_z.
~~~

The lower bound holds in every simultaneous limit. In binary, a positive right side bounds $p_s$ away from both endpoints, by a constant independent of fixed $s$. The inequality is sharp as an upper bound on the entropy of a stationary digit law given a lag mismatch rate. In binary interleave $s$ independent stationary fair-start symmetric Markov chains with flip probability $p_s$. Shifting permutes the residue classes and advances one of the chains, so the interleaving is stationary and has entropy rate $H_2(p_s)$. [GF-103 finite carry and guard](../phase31/guarded-translations.md) · [Bergelson–Downarowicz, Proposition 4.9 and Corollary 4.10](https://arxiv.org/html/2506.12929v1#S4)

**Ordinary Lambert.** For $z=E(2^k)$, the GF-36 bound is $p=\Pr(Z_1=1)\le p_k=1.339116/k$. GF-107 gives $1-p-t=\Pr(Z_1Z_2=00)\ge 1-2.436088/k$, with $t=\Pr(01)=\Pr(10)$ by stationarity. Thus

~~~math
h_z\le \max_{\substack{0\le p\le p_k\\0\le t\le\min(p,1-p,\,2.436088/k-p)}}
\left((1-p)H_2(t/(1-p))+pH_2(t/p)\right),
~~~

with zero-weight terms set to zero. For $k\ge8$ this is strictly below $H_2(p_k)$. Equality in the one-digit bound would require $p=p_k$ and the independent pair $t=p_k(1-p_k)$, but $2p_k-p_k^2>2.436088/k$ for every such $k$. Compactness gives strictness and the first-order stationary Markov chain realizes every feasible pair table, so the displayed upper bound is sharp from these two rows.

At $k=16$ the gain is strict relative to both separate inputs. Bernoulli with parameter $p_k$ is the unique one-digit optimizer and fails the zero-pair row. For the zero-pair row alone, put $a=1-2.436088/k>1/4$. The row is active at the entropy maximum, since a small mixture with the fair independent pair strictly increases conditional entropy whenever the row is slack. At fixed $a$ the table is $(a,t,t,1-a-2t)$. Differentiating its conditional entropy gives the derivative

~~~math
\log\frac{(1-a-2t)^2(a+t)}{t^2(1-a-t)}.
~~~

It is strictly negative at $t=1-a-p_k$ for $k=16$, by a rational comparison. Conditional entropy is strictly concave on the interior because different tables have different conditional laws after a zero, and the derivative has opposite infinite signs at the two endpoints. The unique maximizer has smaller $t$, hence larger $p$ than the one-digit row permits. Its stationary Markov realization is the other separate-input control. The joint bound strictly improves the uniform entropy and lag bounds for these translates. [GF-36 coefficient mean](../phase24/dense-digit-mass-and-lambert.md) · [GF-107 zero-window input](../phase31/lambert-reciprocal.md)

**Signed Lambert.** For $z=E_+(2^k)=\sum_{n\ge1}(2^{kn}+1)^{-1}$ with $k\ge3$, there is a stronger bound than treating a single interval deficit by Pinsker. The integer $\lfloor2^Nz\rfloor$ has a canonical signed binary nonadjacent form (NAF), whose digits belong to $\{-1,0,1\}$. The signed divisor coefficients $c(n)$ satisfy $|c(n)|\le n$ and have mean NAF weight bounded by $W_+=0.908184$. The head through $\lfloor N/k\rfloor$ has signed-digit cost at most the sum of the individual weights, and the remaining scaled tail is $O_k(N)$, costing only $O_k(\log N)$ further digits. By minimality of the NAF, the fraction of nonzero signed digits in positions $1,\ldots,N$ is at most $W_+/k+o(1)$. This argument uses a fresh integer NAF for each entire prefix.

Take a subsequential joint block limit of those finite signed strings and the true digits of $z$. It is stationary and the signed digits have nonzero density $p\le W_+/k$. Each signed block permits at most two true blocks: the corresponding signed word value modulo $2^L$ plus a final tail floor in $\{-1,0\}$. For all complete windows the floor digits of $\lfloor 2^Nz\rfloor/2^N$ are the true digits of $z$. Thus $h_z$ is bounded by the signed process's entropy. A previous nonzero signed digit forces a zero next. Given previous zero, the next digit is nonzero with probability $p/(1-p)$ and then has at most $\log2$ entropy for its sign. This gives

~~~math
h_z\le F(p)\le F(W_+/k),\qquad
F(p)=(1-p)H_2(p/(1-p))+p\log2 .
~~~

The bound at each $p$ is attained for the signed process by its stationary Markov chain with these probabilities and fair signs. In this problem $p\le0.302728<1/3$, and $F$ is increasing up to $1/3$ with $F(1/3)=\log2$ and $F'(1/3)=0$. On $[0.302728,1/3]$, $-F''(p)=4/(1-2p)+1/p-1/(1-p)\ge23/2$. Hence

~~~math
\log2-F(W_+/k)\ge \tfrac{23}{4}(1/3-0.302728)^2
>17/3200>H_2(1/1600).
~~~

For the last inequality use $H_2(q)\le q(1+\log(1/q))$ and $\log1600<15/2$. Thus all fixed-lag lower mismatch frequencies of $y\pm E_+(2^k)$ are at least $1/1600$. GF-114 gives in every radix $2^s$, $s\ge1$, upper discrepancy at most $1-\min(2^{-2s},1/3200)$. This includes $k=3$. The digit bound and its transfer hold without independence. [GF-44 signed-digit geometry and weight bounds](../phase25/naf-geometric-transfer.md) · [GF-114](../phase32/lambert-power-radices.md)

A finite guard also follows from the same signed code. If the next $t$ signed digits vanish, the perturbing orbit phase has circle norm at most $(2/3)2^{-t}$, from the geometric series on a nonadjacent support. For the actual $z$, use the prefix approximation above and drop the last $o(N)$ positions with cutoff distance tending to infinity. The additional norm error then vanishes. Each nonzero signed digit rules out at most $t$ starts, so the upper bad fraction is at most $tW_+/k$. Trim both ends of a target cylinder of length $2^{-q}$ by $(2/3)2^{-t}$, with an arbitrarily small additional margin for endpoints. Normality of $y$ counts the inner interval and the bad starts may all cost occurrences. Every $q$-bit word of either translate consequently has lower frequency at least

~~~math
2^{-q}-(4/3)2^{-t}-tW_+/k
~~~

whenever this is positive. At $k=32,q=2,t=5$ it is greater than $0.0664$. This guard is two-sided because the NAF tail can have either sign.

**Zero-entropy perturbations.** The Euler product and the sparse theta values in GF-03 and GF-06 have vanishing upper point entropy in their construction radix. Indeed their discrepancy tends to one there, so the fixed-point characterization in GF-76 puts every symbolic limiting law on constant streams. Equivalently one can use their sparse transfer and the exact translation identity, which also give quantitative discrepancy bounds in the construction radix for all inputs. The normal translates are normal in that radix and each of its powers. This is the zero-entropy case covered qualitatively by Rauzy's classification of additive normality preservers. The positive-deficit estimates above concern perturbations for which a point-entropy bound below maximal entropy suffices for weaker conclusions. Bergelson–Downarowicz already give the general entropy addition inequality. Here the arithmetic gains come from jointly restricting the ordinary Lambert pair law, counting nonadjacent signed codes and transferring the resulting entropy to every fixed lag. [Rauzy, Acta Arithmetica 29 (1976)](https://doi.org/10.4064/aa-29-3-211-225) · [Bergelson–Downarowicz, §4](https://arxiv.org/html/2506.12929v1#S4) · [Euler product](../../docs/results.md#gf-03) · [Theta values](../../docs/results.md#gf-06) · [Fixed-point characterization](../phase29/distributional-constraint-synthesis.md#13-exact-symbolic-formulations-of-the-seven-core-distributional-properties)

## Verification

Run [the finite checks](../../scripts/phase34_information_transfer.py) with Python 3. The program checks the occupancy envelope against all small integer allocations, the marked collision envelope against finite probability grids, the ordered clock packets, the finite carry/run certificate, the signed reciprocal comparisons, and rational inequalities used in the entropy and guard bounds. Its finite examples do not provide the asymptotic arithmetic inputs.
