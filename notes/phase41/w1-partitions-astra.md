# A positive partition for log 2 with closing exponent one

**Paper proof (W1-A-Astra).** There is one partition of the positive integers into finite groups $G$ such that every $\sum_{n\in G}1/(n2^n)$ is dyadic and

$$
 M_N=\max_{\min G\le N}\max G=N^{1+o(1)}.
$$

In particular the same partition satisfies $M_N=O_\varepsilon(N^{1+\varepsilon})$ for **every** fixed $\varepsilon>0$. Its construction uses no choice of $\varepsilon$. The arithmetic input is a uniform subset-sum theorem for the sequence $B^m/m$ over a prime field. All selected indices have coefficient one.

## Campaign §8 structured header

- **Exact mathematical target.** Improve the exponent $3/2$ for the chronological deadline of positive dyadic groups of the original log-two Taylor terms. Determine what their binary expansions and the unfinished prefix actually record.
- **Established inputs.** GF-232 gives the paper bound $384N^{3/2}$ by restricted sums. The earlier elementary construction gives $16N^2$. The universal lower bound is $(1-o(1))N\log_2N$. [Phase 40, Probe 3](../phase40/w3-cross-track-exploitation-astra.md#3-a-subquadratic-deadline-for-positive-dyadic-partitions) · [Elementary descent](../phase40/w1-packets-partitions-astra.md#1-positive-cross-ray-completion) · [Lower bound and unfinished aggregate](../phase38/w1-partitions-sol.md)
- **Decisive obstruction.** A short arbitrary list can have very few subset sums. For the arithmetic list, incompleteness forces a dilation under which most entries have small integer representatives. Along multiples of a single index these representatives satisfy exact short recurrences.
- **Proposed method.** Use Fourier inversion, divisibility of integer minors, and polynomial factorization to bound the number of possible geometric ratios. Count the remaining indices as divisors of small integer representatives of products.
- **Independent alternative.** For general denominator powers, use enough distinct squarefree smooth multipliers to cancel a whole block of $p$-adic digits. This gives polynomial deadlines without Fourier analysis.
- **Weakest sufficient new theorem.** A subpower interval of multipliers whose subset sums cover the prime field uniformly in the exponential base suffices. Theorem 1 proves this for the reciprocal weight.
- **Evidence classification.** **Paper proof** for the new infinite statements and the inherited unfinished-denominator estimate. **Finite certificate** for the explicit replay in §6. **External input** is identified in §§3–5, including the smooth-pair theorem and the prime number theorem. **Conditional** for the specified extensions that require a bank or a finite completion at every cutoff. **Open** for a polylogarithmic bank bound, a matching logarithmic deadline, and standalone existence for the two whole-row alphabets in §4. Cross-model review is not independent human peer review.

## 1. A subpower bank of twisted reciprocals

**Theorem 1 (Paper proof).** Fix $0<\alpha<1$, take $H=\lceil p^\alpha\rceil$, and let $p$ run through sufficiently large primes. For *every* $B\in\mathbb F_p^\times$, the subset sums of $B^m/m$, $H\le m<2H$, fill $\mathbb F_p$. Entries are indexed by $m$, so equal residues at different indices can both be used.

**A missing target produces short integer representatives.** Write $\|x\|$ for distance to the nearest integer. Give each entry an independent fair inclusion bit. The normalized Fourier coefficient at frequency $t$ has modulus
$\prod_m|\cos(\pi t B^m/(mp))|$, interpreting the field element $tB^m/m$ as an integer before division by $p$. A missing target and Fourier inversion force the sum of the nontrivial coefficient moduli to be at least one. Thus some $t\ne0$ has product at least $1/(p-1)$. Since $|\cos(\pi x)|\le\exp(-2\|x\|^2)$ (use $\sin(\pi\|x\|)\ge2\|x\|$), the centered integer representatives $y_m$ of $tB^m/m$ satisfy

$$
 \sum_m(y_m/p)^2\le \tfrac12\log(p-1).
$$

All but $O(H^{2/3}\log p)=o(H)$ indices have $|y_m|\le pH^{-1/3}$. Call these indices good.

**Short geometric progressions.** Choose integers $r>3/\alpha$ and $d>6(r+1)/\alpha$, then put $J=4(d+r+1)$. For integers $H/J\le k\le5H/(4J)$, all indices $jk$, $J\le j\le J+d+r$, lie in the bank. Each fixed $j$ uses distinct indices as $k$ varies. Removing $o(H)$ values leaves $\gg_{d,r}H$ choices of $k$ for which *all* these entries are good. Individual progressions can overlap. They are witnesses to concentration in the original bank, never extra summands.

Fix one surviving $k$, set $R=B^k$, and take integers

$$
 z_i=(J+i)y_{(J+i)k}\equiv (t/k)R^{J+i}\pmod p,\qquad 0\le i\le d+r.
$$

They are nonzero modulo $p$ and $|z_i|\le C_{d,r}pH^{-1/3}$. Consider the integer matrix with entries $z_{i+j}$, $0\le i\le d,\ 0\le j<r$. Every $r$-row minor has determinant divisible by $p^{r-1}$. In the determinant subtract from column $j>0$ an integer representative of $R^j$ times column zero. Every entry in the resulting $r-1$ columns is divisible by $p$. The original determinant in absolute value is at most $r!(C_{d,r}pH^{-1/3})^r=o(p^{r-1})$. Thus every such minor is zero **over the integers**. There is a nonzero $Q\in\mathbb Q[x]$ of degree $<r$ with $\sum_j Q_j z_{i+j}=0$ at every start $0\le i\le d$.

**Few possible ratios.** By pigeonholing coefficient vectors with entries between 0 and $\lceil p^{1/d}\rceil$ under evaluation at $R$ modulo $p$, there is a nonzero integer polynomial $P$ of degree at most $d$, height at most $\lceil p^{1/d}\rceil$, with $P(R)=0\bmod p$. Its content is prime to $p$ for large $p$. An irreducible integral factor $f$ therefore vanishes at $R\bmod p$. Its height is $O_d(p^{1/d})$. Indeed there are at least $d+1$ points among $0,\ldots,2d$ where $P$ does not vanish. At each, $|f(a)|\le|P(a)|$, and interpolation at these bounded integer points bounds every coefficient.

At any available start, $\sum_j f_jz_{i+j}$ is divisible by $p$ and has absolute value $O_{d,r}(p^{1+1/d}H^{-1/3})<p$. Hence $f$ is also an exact recurrence. In fact $f\mid Q$ over $\mathbb Q$. Otherwise there are $U,V\in\mathbb Q[x]$ with $Uf+VQ=1$, $\deg U<\deg Q,\ \deg V<\deg f$ (a nonzero constant $Q$ already contradicts $z_0\ne0$). Apply this identity as a shift operator at index zero. All shifts of the $f$ recurrence used here start below $r$, and all shifts of the $Q$ recurrence start below $d$. This would give $z_0=0$. Consequently every surviving $R$ is a root modulo $p$ of a polynomial of degree $<r$ and height $O_d(p^{1/d})$. Counting all such integral coefficient vectors and their roots gives $O_{d,r}(p^{r/d})$ possible ratios. Their defining polynomials have nonzero reduction.

**Counting indices even at small multiplicative order.** For each surviving $k$, the nonzero integer $v=Jk\,y_{Jk}$ has absolute value $O(pH^{2/3})$ and residue $tR^J\bmod p$. There are $O_{d,r}(p^{r/d}(1+H^{2/3}))$ possible integers $v$, including both signs. Since $k\mid v$, each gives at most $p^{o(1)}$ indices. For completeness, for any $\eta>0$, the divisor count satisfies $\tau(n)\le C_\eta n^\eta$. For primes $\ell\ge2^{1/\eta}$ use $a+1\le2^a\le\ell^{a\eta}$, and absorb the finite product of suprema of $(a+1)\ell^{-a\eta}$ at the smaller primes. Here $|v|=O(p^2)$. The resulting count is at most $H^{5/6+o(1)}=o(H)$, contradicting the surviving positive proportion. This includes $B=1$ and proves Theorem 1.

## 2. A single partition with an exact last binary position

**Quantitative form of Theorem 1 (Paper proof).** The same proof works with

$$
 H=\left\lceil\exp(60L/l)\right\rceil,\qquad L=\log p,\quad l=\log L
$$

for all sufficiently large primes. To verify uniformity of the constants, take $r=\lceil l\rceil$, $d=\lceil l^2\rceil$ and the same $J=4(d+r+1)$. Of the $\gg H/J$ candidate values of $k$, at most $O((d+r+1)H^{2/3}L)=o(H/J)$ fail a good-index test. In the minors the entries are bounded by $2JpH^{-1/3}$. Their determinant bound divided by $p^{r-1}$ has logarithm at most $L-(r/3)\log H+O(r\log(Jr))<0$. The interpolation bound for the factor height has logarithm at most $L/d+O(d\log(d+1))$: at each chosen point $|P(a)|\le(d+1)(2d)^d\lceil p^{1/d}\rceil$, and each Lagrange numerator has coefficient sum in absolute value at most $(2d+1)^d$, with nonzero integer denominator. This height times $(d+1)2JH^{-1/3}$ tends to zero, so the recurrence still lifts to an integer equality. The logarithm of the ratio count is at most $(1+o(1))L/l$ by counting the $r$ coefficients and at most $r$ roots.

For $1\le|v|\le p^2$ we have $\log\tau(|v|)\le(4\log 2+o(1))L/l$ uniformly. Primes at most $\sqrt L$ contribute at most $\sqrt L\log(1+2L/\log 2)=o(L/l)$. There are at most $4L/l$ remaining prime factors counted with multiplicity, each costing at most $\log 2$ in the log divisor bound. Thus the logarithm of the total count of surviving $k$ is at most $(1+40+4\log 2+o(1))L/l$, strictly below $\log(H/J)=(60+o(1))L/l$. The contradiction proves the quantitative assertion.

**Paper proof.** For an odd prime $p$, let $h(p)$ be the least $1\le h\le(p-1)/2$ such that the interval $[h,2h)$ works for every $B\ne0$ as in Theorem 1. Use the sentinel $h(p)=p$ if no such $h$ exists. Define

$$
 H(X)=\max(\{1\}\cup\{h(p):3\le p\le X,\ p\text{ prime}\}),\qquad T_X=XH(X).
$$

Theorem 1 gives $H(X)=O_\alpha(X^\alpha)$ for every fixed $\alpha>0$. The maximum includes all small exceptional primes and is nondecreasing.

At cutoffs $X=1,8,64,\ldots$, take all unused indices through $X$. For each odd $q=p^e\le X,\ e\ge1$, construct the following bank in $(T_X,4T_X]$.

- For $h=h(p)<p$, let $L=q2^a$ with $a$ least such that $Lh>T_X$. Initially $qh\le T_X$, hence $Lh\le2T_X$. Offer $m=Lk,\ h\le k<2h$. The residue $qa_m\bmod p$ is $2^{-a}(2^{-L})^k/k$. These actual terms fill the field by subset sums.
- For $h(p)=p$, start at each $qk$ for odd $1\le k<p$, double to its first lift above $T_X$, and offer that lift and its double. Initially $qk<T_X$. The odd parts distinguish the rays and the two levels differ. The $p-1$ scaled residues are units. Adjoining a unit strictly enlarges any nonempty proper subset-sum set since a unit generates the additive group.

Within a consecutive bank the integer $k$ distinguishes the indices, even when $k$ is even. Across banks the largest odd prime factor and its exact exponent distinguish $(p,e)$. All other odd prime powers of each index are $<p$. Process primes in decreasing order and within each prime take decreasing depths. If $S$ is the current sum, $qS$ is $p$-integral at the top depth; at each step choose a subset cancelling $qS\bmod p$. The new depth is at most $e-1$. Later terms preserve that bound and all previously finished primes. No odd prime power above $X$ can appear. This proves arbitrary-prefix-subset completion, with all coefficients zero or one.

Include also the term at $m_X$, the least power of two strictly above $4T_X$. It already has dyadic value and lies in $(4T_X,8T_X]$. This choice makes the last binary digit of every group explicit. Successive stage windows $(T_X,8T_X]$ are disjoint since $T_{8X}\ge8T_X$. Previously used prefix indices are excluded. Each stage has an unused prefix term: after the first stage, the interval $(X/8,X]$ contains three powers of two, earlier banks contain none, and earlier markers, spaced by factors of at least eight, occupy at most one. Every integer is used by the first stage whose cutoff reaches it. Positivity gives total mass $\log 2$ by the original series.

For the first such cutoff $X\ge N$, $M_N\le m_X\le8XH(X)\le64NH(8N)$. This proves the headline and, by the quantitative form and eventual monotonicity of $\log X/\log\log X$, gives

$$
 M_N\le N\exp\left((60+o(1))\frac{\log N}{\log\log N}\right).
$$

The power exponent is optimal in view even of $M_N\ge N$. The logarithmic factor required by the stronger universal lower bound remains relevant.

## 3. Positive rational rows and powers of denominators

**Paper proof (prefix criterion).** Write $D_b=\mathbb Z[1/b]$. For a summable sequence of positive rational rows $x_n$, a partition into finite $D_b$-valued groups exists if and only if every prefix has a finite extension to a $D_b$-valued sum using distinct later rows. Necessity follows by taking the union of groups meeting the prefix. For sufficiency take a cutoff containing all previously used rows and the least unused row. Complete its full prefix, then remove all previously emitted groups. The remainder has value in $D_b$, covers the least unused row and consists of positive original rows. Iterate. A finite number of streams may be indexed side by side, taking simultaneous prefixes.

There is an exact finite test for any specified extension pool. Take the common denominator of its rows and the prefix, strip factors dividing $b$, and call the result $D$. Multiply each row by $D$ and reduce in $\mathbb Z/D$, inverting the remaining radix-supported denominator. In the ring $\mathbb Z[z]/(z^D-1)$ the coefficient at minus the scaled prefix residue in $\prod_{\rm pool}(1+z^{Dx_n\bmod D})$ counts extensions. For $D=1$ use the sole residue zero. The same row choices enter every prime component.

**Paper proof (sufficient bank theorem).** Suppose the off-radix poles of a seed prefix lie over $q=p^e\le Y$, with allowed depth $se$ at $p$ for a fixed positive integer $s$ (that is, the allowed maximum is $s\lfloor\log_pY\rfloor$). Suppose a common fresh interval contains disjoint banks labeled $(p,e)$. In its bank each row has depth at most $se$ at $p$, and all its other off-radix poles are at smaller primes and within the allowed depth there. Require the subset sums of $p^{se}x_n\bmod p^s$ to fill $\mathbb Z/p^s$. Then any subset of the seed prefix can be completed in that interval. Descend as in §2, cancelling modulo $p^s$ at each step. This reduces the allowed depth from $se$ to $s(e-1)$, including when the seed depth lies strictly between these two levels. Empty top strata may be omitted when no later operation can introduce them. Disjoint successive intervals and the unused-prefix rule give a partition and the corresponding stage deadline. The test applies to $w(n)u^n/(n^sb^n)$ using the *actual reduced rows*. Positivity, summability and bank coverage are substantive assumptions on the weights.

**Pure polylogarithms.** For $x_n=b^{-n}/n^s,\ b\ge2,\ s\ge1$, there is always a partition with $M_N=O_{b,s}(N^{s+2})$. For $s=1$ the exponent improves to $1+o(1)$. Here are bank details for the polynomial assertion. Choose one prime $\ell\mid b$. For all sufficiently large $p\nmid b$, choose $p^s-1$ distinct products $k$ of $s+1$ *different* primes below $p$, excluding $\ell$. There are enough choices since $\binom{\pi(p-1)-1}{s+1}\gg_s(p/\log p)^{s+1}$. Start at $qk\le Y^{s+2}=T$ and multiply by $\ell$ to its first lift in $(T,\ell T]$. The $\ell$-free parts distinguish these indices. All other off-radix factors are smaller primes of depth at most $s$ in the row. Every scaled residue is a unit modulo $p^s$. A unit generates the cyclic additive group, so $p^s-1$ units suffice by translation growth. For the finitely many smaller $p$, take $p^s-1$ successive $\ell$-lifts on the ray of $q$ starting just above $T$. Their maximum is $O_{b,s}(T)$. Distinct banks have distinct largest off-radix primes and depths. Take $Y=X$ on geometric stages with a fixed integer ratio exceeding the window constant. For $s=1$, use the consecutive bank of §2 lifting by $\ell$, with $B=b^{-L}$, instead. The finitely many exceptional primes use successive lifts as above. This proves the stated improvement for any radix, including odd radices where $p=2$ must be processed.

**Classification at rational arguments.** Let $x_n=c(u/b)^n/n^s$ for positive integers $c,u,s$, $u<b$. For each $p\mid u,\ p\nmid b$, form the finite set $I_p=\{n:s v_p(n)>v_p(c)+n v_p(u)\}$. A positive partition exists **if and only if** $\sum_{n\in I_p}x_n$ is $p$-integral for every such $p$. When it exists, the same exponents as for the pure polylogarithms hold, with constants also depending on $c,u$.

Indeed $v_p(n)\le\log_2 n$, so each test is finite with an effective cutoff. Necessity follows by summing the finitely many groups containing these poles; all their other rows are $p$-integral. For sufficiency start with a full prefix containing every $I_p$. It already passes all the bad-prime tests and every later row is integral at all those primes. At every $p\nmid bu$ do the preceding bank descent on the rows *divided by the common integer $c$*. The $u^n$ factor is a unit and, for $s=1$, simply changes the base to $B=(u/b)^L$. Restoring $c$ preserves every good-prime integrality and gives exactly the original rows that passed the bad-prime tests. Subsequent unused-prefix stages consist solely of integral rows at the bad primes. Absorb the finite initial cutoff in the deadline constant. For $s=1,2$ the tests are automatic since $2v_p(n)\le n$ for $n\ge1$. At $s=3$ a genuine failure occurs for $c=1,u=2,b=3$. The only poles at two occur at $2,4,8$, with depths $1,2,1$ respectively: for $v_2(n)\ge4$, $n\ge2^{v_2(n)}>3v_2(n)$. The unique deepest pole precludes completion.

**Weights and logarithm identities.** For arbitrary integral weights the polynomial construction applies whenever the chosen lifted indices have $p\nmid w(n)u$ and the stated smaller-prime condition holds. In a sum of rational logarithms, first form positive atoms: for a positive Taylor node $0<x<1$ with positive coefficient pair indices $2j-1,2j$, whose combined value before weighting is $x^{2j-1}(1/(2j-1)-x/(2j))>0$. A negative node with negative coefficient supplies unpaired positive terms. Use even cutoffs and account for *both* native indices of a pair. In the four-node identity of Phase 40, the unpaired streams $41(23/2048)^n/n$ and $12(49/16384)^n/n$ have disjoint odd bad-prime sets. At each active prime use one stream for which both front coefficient and node numerator are units. At the selected stream $B$ is its numerator-to-denominator ratio raised to $L$. Thus the actual four-node identity also has $M_N=N^{1+o(1)}$. [Coefficients and native pair convention](../phase40/w3-cross-track-exploitation-astra.md#3-a-subquadratic-deadline-for-positive-dyadic-partitions)

**External input.** Only the polynomial bank count above uses the classical prime number estimate $\pi(x)\gg x/\log x$. Theorem 1 and the headline partition need no restricted-sum or prime-counting theorem.

## 4. Whole rows, delay, and a factorial obstruction

**Paper proof (unconditional mixed series).** Keep the harmonic-difference rows $b^{-n}(1/n-1/(n+1))$ whole. Each has denominator away from $b$ dividing ${\rm lcm}(n,n+1)$, by coprimality. For the classical BBP series keep each full row

$$
 16^{-k}\left(\frac4{8k+1}-\frac2{8k+4}-\frac1{8k+5}-\frac1{8k+6}\right),\qquad k\ge0 .
$$

It is positive by comparing each subtracted fraction with the corresponding fraction of denominator $8k+1$. Its odd denominator divides the lcm of the four denominators. Adjoining the clean positive stream $b^{-n}/n$ to the harmonic rows, or $2^{-n}/n$ to the BBP rows, gives an unconditional $D_b$-partition (respectively dyadic partition) of the combined original rows with $M_N=N^{1+o(1)}$. For the BBP case the total is $\pi+\log 2$. Use $Y=16X$ for the denominator cutoff of all rows through native index $X\ge1$, and include row zero at the first BBP stage. The clean stream alone supplies all banks. Taking a fixed sufficiently large stage ratio keeps its helper intervals disjoint. No signed separation or reindexing of a whole row is involved.

**Paper proof (standalone necessary conditions).** In either standalone alphabet the finite extension test in §3 is exact. There is a logarithmic delay already along a sequence of single forced rows. The details illustrate how much prime information remains after combining slots.

1. For the harmonic difference consider the group containing $n=p$, for a prime $p\nmid b$, with largest index $Y$. When $Y+1<p^2$, put $K=\lfloor(Y+1)/p\rfloor$. Multiplying by $p$, the residue at $p$ comes from rows $jp,jp-1$ and equals the residue of $\sum_{j\le K} c_j b^{-j}/j$, $c_j\in\{0,1,-b,1-b\}$, by Fermat's theorem. At $j=1$, $c_1\in\{1,1-b\}$. The entire absolute tail is bounded strictly by $b\sum_{j\ge2} b^{-j}/2=1/(2(b-1))\le1/b$. Thus this rational sum is nonzero, even when both first-pole rows are included.
2. For a BBP prime $p\equiv1\bmod8$, consider the group containing $k=(p-1)/8$. Put $K=\lfloor(8Y+6)/p\rfloor$ for its largest index $Y$, first assuming $8Y+6<p^2$. A pole has $8k+r=jp$ with $j\equiv r\bmod8,\ r\in\{1,4,5,6\}$. In the field $16^{(p-1)/8}=1$: if $\zeta$ has order eight then $(\zeta+\zeta^{-1})^2=2$, so $2^{(p-1)/2}=1$. The scaled residue is the sum of the selected rationals $\gamma_r16^{-(j-r)/8}/j$, with coefficients $4,-2,-1,-1$, respectively. The mandatory first term is 4. The total magnitude of all possible negative terms is at most $(2/4+1/5+1/6)/(1-1/16)<1$. Thus the rational sum is again nonzero. There are infinitely many such primes: take any even multiple $a$ of a proposed finite list and any prime dividing $a^4+1$. The order of $a$ there is eight.

In each case, clearing by $b^K{\rm lcm}(1,\ldots,K)$ (use $b=16$ in the BBP case) gives a nonzero integer of size $\exp(O_b(K))$ in absolute value. Indeed the geometric sums are bounded, and the lcm is at most $2^{4K}$: each newly needed prime-power level between $m$ and $2m$ contributes one factor of its prime to $\binom{2m}{m}$, and doubling to the next power of two bounds the log lcm by a geometric sum. Completion forces this integer to be divisible by $p$, hence $K\gg_b\log p$. If the assumed $p^2$ cutoff already fails, this lower bound for $Y$ holds directly. Therefore any standalone partition must have closing index $\gg_b N\log N$ along these native row indices. This argument does not require existence of a partition.

There is also a limitation on reusing the clean-stream proof for a standalone sequence. A harmonic row supported on a fixed finite prime set (enlarged by the radix primes) requires two consecutive smooth integers $n,n+1$. For a BBP row, every prime $p>7$ dividing one of the four linear forms divides exactly one and survives in the reduced denominator. Thus fixed prime support requires, in particular, the consecutive integers $8k+4,8k+5$ to be smooth over a fixed enlargement. In both cases there are only finitely many such rows. Consequently a construction demanding infinitely many fresh helpers supported just at the smallest off-radix prime and a fixed set of other primes cannot use these rows alone.

**Conditional.** For either standalone sequence, finite extension of each original prefix as in §3 suffices, and is necessary. A descent proof can instead verify simultaneous row banks, allowing previously constructed disjoint packets as candidate rows if every packet uses fresh indices.

**Open.** An unconditional partition of the standalone whole BBP rows or the standalone harmonic differences is not supplied by the mixed-series result.

**Paper proof (factorial negative test).** For $x_n=b^{-n}/n!$, even allowing denominators in any prescribed finite prime set, a partition is impossible. Enlarge the set to $S$ by including all prime factors of $b(b+1)$. For a putative group with largest index $M\ge2$, multiply the sum by $b^M M!$. At any $p\notin S$ dividing $M$, the resulting integer is 1 modulo $p$, since only the last term survives. At $p\notin S$ dividing $M-1$, the only possible nonzero terms are 1 and $bM$ from the penultimate row if selected. The result is $1$ or $1+b$ modulo $p$, both units. Either case forces an off-support denominator. Thus $M-1,M$ must both be $S$-smooth. There are only finitely many possible terminal indices. The argument also works for $b=1$, giving the ordinary factorial obstruction.

**External input.** Størmer's theorem on consecutive integers with prime factors in a fixed finite set is used for the two fixed-support limitations and for the factorial conclusion. [Lehmer, *On a problem of Størmer*](https://doi.org/10.1215/ijm/1256067456)

## 5. Binary positions, overlaps and unfinished mass

**Paper proof.** For the particular marked groups of §2, write $u=\min G,\ m=\max G=m_X,\ g=\sum_{n\in G}a_n=A/2^E$ in lowest terms. Use terminating binary expansions and count positions after the binary point starting at one. The denominator exponent at two of the individual term is $n+v_2(n)$. Its maximum is unique at the power of two $m$: for $n<m$, $v_2(n)<\log_2 m$. The other terms cannot cancel the last term at that depth. Hence

$$
 E=m+\log_2m,\qquad A\text{ odd}.
$$

In contrast, an arbitrary dyadic group with maximum $m$ only has the immediate upper bound $E\le m+\lfloor\log_2m\rfloor$; tied largest depths require actual cancellation arithmetic. For the marked groups, positivity and the first index give $2^{-u}/u\le g<2^{1-u}/u$. Thus the first occupied binary position $F=\lceil-\log_2g\rceil$ is one of $u+\lceil\log_2u\rceil-1,\ u+\lceil\log_2u\rceil$. The exact numerator width is $E-F+1$; the interval of potentially occupied positions is $[F,E]$. Each endpoint is occupied.

Successive such intervals overlap for all sufficiently large $X$. The next first index is $\le8X$, whereas $E_X>4XH(X)$ and $H(X)\to\infty$ (at least $\log_2p$ binary choices are needed for coverage at $p$). The next first position therefore lies below $E_X$. Also $E_{8X}>E_X$, and the next first position is at least the preceding first position for large $X$: the bounds on $F$ and the strictly increasing $u$ imply this directly. In the interior these are overlaps of possible digit positions. The numerator bits decide which sites actually collide.

At a binary column $t$, only $o(\log t)$ group intervals can be active. In fact groups at $X>8t$ have $u>X/8>t$, and $E_X\le C_\varepsilon X^{1+\varepsilon}$ for every fixed $\varepsilon>0$. Thus the relevant powers of eight range from $(t/C_\varepsilon)^{1/(1+\varepsilon)}$ to $8t$. Divide their count by $\log t$ and let $\varepsilon\downarrow0$. The same count bounds the carry *into the prefix* up to an additive constant. Its exact integer value upon adding the binary group expansions is

$$
 C_t=\left\lfloor\sum_G\{2^t g_G\}\right\rfloor .
$$

Terms with $E_X\le t$ contribute zero. Those with $X\le8t$ and $E_X>t$ contribute less than one per stage. All later groups together have mass at most $\sum_{n>t}a_n<2^{-t}/(t+1)$, since their indices are disjoint. Thus $C_t=o(\log t)$. Given the bit load $d_t$ (number of group one-bits at $t$), binary normalization obeys $C_{t-1}=\lfloor(d_t+C_t)/2\rfloor$ and the output bit is $d_t+C_t-2C_{t-1}$. This controls carry magnitude; the length of a propagation through consecutive ones depends on the actual bits.

At chronological cutoff $N$, let $P_N=\sum_{n\le N}a_n$, let $D_N$ be the sum of groups with closing marker at most $N$, and let $U_N$ be the original mass through $N$ in the other groups. Then $P_N=D_N+U_N$, so the reduced odd denominator of $U_N$ equals that of $P_N$, prime power by prime power. For the last cutoff $X$ with $m_X\le N$, all indices through $X$ are settled. Hence $U_N\le\sum_{n>X}a_n<2^{-X}/(X+1)$, and $X=N^{1-o(1)}$ since $m_{8X}>N$ and $m_{8X}=(8X)^{1+o(1)}$. Small unfinished real mass is compatible with a large odd denominator.

**Paper proof (inherited from Phase 38).** The denominator estimate in D6, “Original cutoffs, mass, precision and insertion costs,” gives log denominator $N+o(N)$ outside any fixed prime set containing 2, using the prime number theorem as **External input**. The chronological prefix case uses the prime set $\{2\}$. The identity just proved transfers the estimate to these unfinished portions. [Phase 38, D6](../phase38/w1-partitions-sol.md#d6-original-cutoffs-mass-precision-and-insertion-costs) · [GF-204 registry entry](../../docs/registry/GF.toml)

**Open.** A fixed power of $\log N$ in the upper deadline, a bound on consecutive carry propagation lengths sufficient for digit transfer, and digit-frequency or finite-state dimension conclusions for $\log 2$ remain open here.

## 6. Exact replay

**Finite certificate.** Run `python -B scripts/phase41_partitions_astra.py` with assertions enabled. It computes the minimum universal bank widths by finite-field bitsets, including the failed smaller widths. For the actual stages it checks all offered indices and their residue coverage, recovers distinct witnesses, verifies each descent, and independently forms every entire group over its exact common denominator. The script-local AST audit checks imports, float and complex literals, true division, power operators, direct `pow` calls for modular arity, and references to inexact constructors or dynamic lookup functions such as `getattr`. It scans names and attributes even when they are assigned to an alias. [Replay script](../../scripts/phase41_partitions_astra.py)

| Prefix cutoff | H(X), including sentinels | Banks | Offered | Selected helpers | Closing index | Reduced exponent | First bit | Numerator width |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 | 8 | 11 | 1 | 11 |
| 8 | 7 | 3 | 12 | 5 | 256 | 264 | 3 | 262 |
| 64 | 13 | 21 | 152 | 50 | 4096 | 4108 | 12 | 4097 |
| 512 | 15 | 108 | 1199 | 380 | 32768 | 32783 | 71 | 32713 |

The selected-helper count excludes the separate power-of-two marker. Across these four stages the replay checks the stage and prefix deadlines $8Xh$ and $64Nh$ for $1\le N\le512$ and the unfinished-denominator identity at 8, 64 and 512. Bounding all later group mass by $2^{-512}/513$ certifies both floors needed for the true prefix carries throughout the first 512 binary columns. Exactly 280 columns have a nonzero incoming prefix carry, with maximum 2. The asymptotic bound $M_N\le N\exp((60+o(1))\log N/\log\log N)$ follows from the paper proof in §§1–2. The table certifies the displayed finite stages only.

The separate $\operatorname{Li}_2(1/3)$ replay closes the original prefix through 4 in a group whose largest index is 2916. It uses fresh lifts for $q=4,2$, checks all subset targets modulo 4 at each step, and verifies the final reduced denominator is a power of three.
