# Ordinary Lambert discrepancy and the signed binary marginal

**Ordinary theorem (paper proof).** Let $E(4)=\sum_{n\ge1}(4^n-1)^{-1}$. In its binary expansion each of $01,10$ has lower frequency at least $71/10000$. Its upper extreme interval discrepancy satisfies

~~~math
D^+(E(4);2)\ \le\ \frac{9724401}{10240000}<0.94965 .
~~~

Here $D^+$ is the limsup of the discrepancy of the first $N$ points $\{2^jE(4)\}$, $0\le j<N$. GF-118 gave $0.9945$. The new arithmetic step counts witnesses for a true occupied window using a weighted approximation to the least-bit arrivals. The weights lose at most the square of the displacement at either edge. The average squared displacement is at most eight.

**Signed results (paper proofs).** For $X=E_+(8)=\sum_{n\ge1}(8^n+1)^{-1}$ the binary simple-normality question remains open. Below we give an eventually exact rational octal-digit test for $X$. We also determine the optimal symmetric signed weight compatible with simple or third-order binary normality and a uniform lower bound on every word. One simply normal countermodel satisfies every termwise asymmetric signed-weight constraint of $X$ simultaneously and gives each binary word at least three quarters of its fair frequency. A second countermodel is third-order normal and satisfies the sharper symmetric arithmetic budget while giving every word at least 63 percent of its fair frequency. Both preserve the moving-window form of the weak word bounds. The countermodels concern information about completed digits. The rational test uses the actual series.

## Weighted occupancy of the ordinary least-bit arrivals

Expand $E(4)=\sum_{n\ge1}\tau(n)2^{-2n}$, where $\tau$ is the divisor count. Source $n$ has a bit in column $q(n)=2n-v_2(\tau(n))$. In the GF-106 comparison put $M=\lfloor N/2\rfloor,\ P=1024,\ J=2304,\ z=M^{1/J}$, and let $U(n)$ count the distinct prime factors of $n$ in $(P,z]$. Keep $n\le M$ if it has no prime square divisor $p^2$ with $p>P$, the product of its middle-band primes is at most $M^{1/8}$, and $v_p(n)<24$ at every prime $p\le P$. The retained lower fraction is at least

~~~math
a=1-\frac1{1024}-\frac8{2304}-10^{-6}.
~~~

The first two losses follow by summing $p^{-2}$ and by Markov applied to the logarithm of the middle product, using $\sum_{p\le z}(\log p)/p=\log z+O(1)$. The last loss is bounded by $2^{-24}+\int_2^\infty t^{-24}\,dt<10^{-6}$. All cutoffs except $M,z$ are fixed. [GF-106 pair sieve and its elementary square-weight proof](../phase31/reviews/ordinary-e4.md#the-sieve-assertion-with-its-quantifiers) · [GF-113 parameters](../phase32/lambert-power-radices.md#ordinary-e4)

Let $F(n)=\sum_{p\le P}v_2(1+\min(v_p(n),24))$, a bounded periodic function of modulus $D=\prod_{p\le P}p^{24}$. Put $Y(n)=\sum_{z<p\le M}1_{p\mid n}$, and count the approximate arrival

~~~math
q_0(n)=2n-F(n)-U(n)-8 .
~~~

On each kept source $q(n)-q_0(n)=8-Y(n)$. Averaging over **all** $n\le M$, $\mathbb E Y=\log J+o(1)$ by the reciprocal-prime Mertens asymptotic and the error $O(\pi(M)/M)$ from integer parts. Also $\mathbb E[Y(Y-1)]\le(\sum_{z<p\le M}1/p)^2$, by counting multiples of $pq$. Thus, with $\mu=\log J$,

~~~math
\limsup_M\mathbb E(8-Y)^2\le \mu+(\mu-8)^2\le8 .
~~~

The last inequality holds for $7\le\mu\le8$. This unconditional cost can be subtracted in a first moment over kept sources without estimating a conditional law.

For any fixed nonnegative weights $w_i$ supported on $1,\ldots,G$, write $L=\sum w_i,\ B=\sum w_i^2$. At start $j$ let $Z^*_j$ sum $w_{q_0(n)-j}$ over kept sources. The uncorrected weighted second moment is

~~~math
\limsup_N \frac1N\sum_{j=1}^N (Z^*_j)^2
\ \le\ \frac B2+\frac{216}{215}\frac{L^2}{4}.
~~~

Here are the details of the two changes to the GF-106 comparison. For each positive source separation $d$, first fix $n\bmod D$. Then $F(n+d)-F(n)$ is a fixed bounded integer. The exact products of middle primes away from $p\mid d$ in the two sources are coprime and have product at most $M^{1/4}$. The primes dividing $d$ cancel in the difference of the middle counts. The small-prime progression is coprime to all the middle moduli. Consequently the square-weight sieve has the same limiting upper factor $S=(1-32/(3J))^{-1}=216/215$, and its main terms acquire the factor $1/D$. Each Chinese remainder class still has counting error $O(1)$. Summing those errors over the fixed $D$ classes preserves the $o(M)$ aggregate error of GF-106. Other restrictions on kept pairs can be dropped after the middle products and the small-prime progression have been fixed.

For the weighted count replace the triangular overlap by $K(h)=\sum_i w_iw_{i+h}$, which is nonnegative, has fixed finite support and sums to $L^2$. On one small-prime progression and at each $h$ the model atom in the upper pair sum has argument $2d+e_{d,h}$, where the correction $e_{d,h}$ is bounded independently of $N,d$. In the GF-106 local Gaussian comparison, summing over $1\le d\le A\sqrt{\log\log M}$ gives the same integral as for $2d$, since the perturbation divided by $\sqrt{\log\log M}$ tends uniformly to zero. The exponential tilt bounds the remainder by $O(e^{-2A})$ up to the logarithmic cutoff $d_0=O(\log\log M)$. Beyond that cutoff a contributing pair needs more than $10\log\log M$ prime factors in its later source after enlarging $2d_0$ by a fixed constant for $F,G$. The GF-106 divisor-moment tail applies, since $U(n)\le\omega(n)$. The positive-separation atom sum thus tends to $1/4$ before the sieve factor. Double the unordered pair sum, divide by $N\sim2M$, and sum the $D$ main terms of weight $1/D$. The diagonal costs at most $MB$. This gives the displayed bound including coincident arrivals. [Model inversion, tilted tail and normalization](../phase31/reviews/ordinary-e4.md#the-factor-of-two-in-the-second-moment)

Use $G=25$ and $w_i=\min(2i-1,\,2(G-i)+1,\,20)$ on $1\le i\le G$. Then $L=300,\ B=4660$. Define $Z_j$ by keeping in $Z^*_j$ only terms for which the **true** $q(n)$ lies in $[j+1,j+G]$. A displacement of absolute size $h$ loses weight from at most the first or last $h$ positions. By symmetry and $\sum_{i=1}^h(2i-1)=h^2$, the loss per kept source is at most $h^2$, including $h>G$. Summing over starts therefore gives $\liminf N^{-1}\sum Z_j\ge(aL-8)/2$. The left endpoint costs $O(1)$ sources, since on the kept set $q_0(n)\ge2n-\log_2 n-8$. At the right endpoint $q_0(n)\le2M$, and only starts $j\le N$ are used. Cauchy–Schwarz and $0\le Z_j\le Z^*_j$ give the lower fraction of occupied true windows

~~~math
O=\frac{(aL-8)^2}{2B+SL^2}
=\frac{837021480209748523}{988130304000000000}.
~~~

A simpler check already crosses the requested $0.99$ milestone. Use the original GF-113 middle-only approximation $2n-U(n)$ on its retained fraction $0.9907$. Its true anchors move left by $0$ to $26$ columns. An uncorrected anchor in positions $27,\ldots,44$ of a test window gives a true anchor in positions $1,\ldots,44$. The uncorrected GF-106 second moment with 18 unit weights gives coverage at least $0.9907^2/(2/18+216/215)$. This gives each transition frequency greater than $0.00477$ by the next argument. The weighted proof also uses sources with larger displacement.

## From occupied windows to discrepancy

Let $R_j$ count all raw bits in column $j$ with multiplicity, $c_j=\lfloor\sum_{i\ge1}2^{-i}R_{j+i}\rfloor$, and $d_j$ be the actual bit. The identity $R_j+c_j=d_j+2c_{j-1}$ and the coefficient popcount mean give upper density at most $0.669558$ for the columns with $d_j+c_{j-1}>0$. At any remaining column $j$ both $d_j=0$ and $c_j=0$. If its next $G$ digits are all zero, the recurrence forces every next $R_i$ in that window to vanish. Thus at least $O-0.669558$ in lower density are zeros with a one in the next $G$ places. Each zero run of length $m$ contains at most $\min(m,G)$ such starts. In particular each transition orientation has lower frequency at least $(O-0.669558)/25>c=71/10000$. The full tail gives $c_N=O(\log(N+2))$ in the carry telescope. At either end of the digit prefix the possible charge loss is $O(G)$. [Carry budget and boundary](../phase31/reviews/ordinary-e4.md#the-value-the-columns-and-the-entire-tail) · [Certified popcount mean](../phase24/dense-digit-mass-and-lambert.md)

For $1\le r\le G$ the last $\min(m,r)$ zeros of a completed run and the last one of the following completed one run give phases of circle norm at least $2^{-r-1}$. They are distinct and number at least $(r+1)\min(m,G)/G$. Hence such phases have lower density at least $(r+1)c$. For an arc of length $\ell<1/3$, either it misses a phase in each eight consecutive shifts, or its entirety has circle norm at most $\ell/d$ with $d=127/128$, by GF-118. Work with excess over circle arcs so the complement also controls an interval deficit. Write

~~~math
g=\min\left(\{(r+1)c+d2^{-r-2}:3\le r<7\}\cup\{8c\}\right)
=6c+d/128.
~~~

An arc of length at least $g$ has excess at most $1-g$. For $\ell<g<d/16$, choose the largest $r\le7$ with $\ell<d2^{-r-1}$. It is at least 3. If there are eight consecutive members, the excluded norm count gives discrepancy gap at least $\ell+(r+1)c-o(1)$. When $r<7$ use $\ell\ge d2^{-r-2}$, otherwise use $8c$. Without eight consecutive members the gap is at least $1/8-o(1)>g-o(1)$. The error is uniform over arcs since there are only five norm tests. This proves the ordinary theorem. [GF-118 run marking and short-arc lift](../phase33/ordinary-lambert.md#a-sharper-binary-bound-for-e4)

## An exact signed arithmetic test

Set $S_m=\sum_{j=1}^m(8^j+1)^{-1}$, $Z_m=S_m+8^{-m}/7$. The positive reciprocal expansion gives the strict enclosure $Z_m-8^{-2m}/63<X<Z_m$. For every fixed $7/12<\alpha<1$, take $t_m=2m-\lceil m^\alpha\rceil$. For all sufficiently large $m$ the enclosure determines **all** the first $t_m$ octal digits of $X$ by a single rational floor. Indeed, if its two possible extreme floors after multiplication by $8^{t_m}$ differ, $8^{t_m}X$ lies within $8^{-\lceil m^\alpha\rceil}/63$ of an integer. Its following $3\lceil m^\alpha\rceil$ binary digits must then be constant. Choose $7/12<\beta<\alpha$. GF-128 guarantees mixed words in every sufficiently late eligible window, including length $\lceil(3t_m)^\beta\rceil$ starting after digit $3t_m$. This fits strictly inside the putative run. Endpoints of the rational enclosure cause no ambiguity when its upper floor is interpreted as the ceiling minus one. [Phase 31 two-block test](../phase31/lambert-reciprocal.md#f3-two-block-certificates-for-the-signed-lambert-value) · [GF-128 moving-window hypotheses](../phase33/signed-isolation.md#applying-the-reconstructed-marked-estimates)

In particular for every sufficiently large $m$, the $(m+1)$st octal digit is the integer

~~~math
b_m=\left\lfloor 8\left\{\frac17+
\sum_{j=1}^m\frac{(-1)^{\lfloor m/j\rfloor}8^{\,m\bmod j}}{8^j+1}\right\}\right\rfloor .
~~~

This uses $8^j\equiv-1\bmod(8^j+1)$ in $8^m S_m$. The added $1/7$ cannot produce a dyadic endpoint since all $8^j+1$ are coprime to 7. Binary simple normality of $X$ is equivalent to convergence of $M^{-1}\sum_{m<M}s_2(b_m)$ to $3/2$, where $s_2$ is popcount. Partial octits change a binary prefix count by at most two. This criterion includes every late one, including those in long constant runs. Estimating this mean requires the joint residues under the fractional part. The individual periodic signs and the enclosure width alone do not supply it.

## How much uniform word frequency can a signed budget allow?

Let $\theta\in[0,1]$ and require every binary word $w$ to have lower frequency at least $\theta\,2^{-|w|}$. Write $\sigma_N$ for the minimum signed binary prefix weight in GF-44. It differs from the signed weight of the integer prefix by $O(1)$. The sharp lower bound for $\liminf\sigma_N/N$ under binary simple normality is $\theta/3$. Under binary order-two or order-three normality the sharp bound is $1/4+\theta/12$. Both are attained with a limiting weight and with moving-window frequencies.

For the lower bounds use $2\sigma_N=K_J(N)+O(1)$, where $K_J$ counts phases in $J=[1/6,5/6)$. Approximate $J$ from inside by finite unions of binary cylinders to get $\liminf K_J/N\ge2\theta/3$. Under order-two normality the inner interval $[1/4,3/4)$, consisting of $01$ and $10$, already has frequency $1/2$. Approximation inside the two remaining pieces gives a further $\theta/6$. This proof works for individual empirical limits as well by taking all cylinder frequencies on one subsequence. In particular for every symbolic empirical limit of actual $X$, if $\theta\,2^{-|w|}$ minorizes its word frequencies, its transition mass $p_{01}+p_{10}$ satisfies

~~~math
p_{01}+p_{10}+\theta/6\ \le\ 2W_+/3,\qquad
W_+\in[0.908174,0.908184].
~~~

Thus order-two normality would require $\theta\le4W_+-3\le0.632736$. The simple-normality bound allows $\theta\le W_+$. GF-128 currently supplies word-dependent positive constants. [GF-44 exact orbit identity](../phase25/digit-complexity-and-lp-witnesses.md) · [Signed coefficient mean and quantitative exclusions](../phase25/naf-geometric-transfer.md)

For attainment let $\lambda$ be the fair binary law. Give the fair law mass $\theta$ and give the remaining mass to one of the following two stationary laws.

- For the simple-normality minimum take equal masses on the constant sequences $0^\infty,1^\infty$. The remainder of the mixture, of weight $1-\theta$, contributes zero to the signed rate.
- For the third-order minimum take equal masses on the uniform rotation laws of the periodic words $0001,1110$. Their eight cyclic triples cover all binary triples once. The eight phases have numerators $1,2,4,8,7,14,13,11$ over 15. Exactly four belong to $J$. This remainder contributes signed rate $(1-\theta)/4$. These periodic components are the GF-44 extremizer for $\theta=0$.

In either case the fair part contributes $\theta/3$. The boundary of $J$ has zero mass, so the orbit identity gives equality for a realizing sequence. For each fixed $s$ the construction below realizes the same mixture also when sampled every $s$ binary positions. At $\theta=0.63$, the triple-normal model has signed rate $121/400<0.908174/3$. In both bases 2 and 4 the discrepancy gap from uniform on $J$ is $(1-\theta)/6>11477/187500$. The words $0000$ and $00000000$ have respective masses $\theta/16$ and $\theta/256$, including at aligned starts. This verifies the order-four binary, order-two base-four and simple base-256 exclusions against the strong input. At every fixed power-of-two radix the positive fair component gives strict upper discrepancy, and one of the sufficiently long cylinders misses every periodic component and has a deficit. [GF-44 periodic extremizer](../phase25/naf-geometric-transfer.md) · [GF-66 base-256 criterion](../../NormalityChecker/Base256Lambert.lean)

**All asymmetric costs for the simply normal model.** The actual coefficient at $n=2^e m$, $m$ odd, is $(1-e)\tau(m)$. Positive and negative coefficients have source densities $1/2$ and $1/4$. If signed digits of those signs cost $u,v\ge0$, respectively, every representation of a positive coefficient needs a positive digit, and likewise for a negative coefficient. Thus the actual termwise mean cost per binary column is at least $(2u+v)/12$. We will fit the two componentwise allowances $1/6,1/12$ simultaneously with $\theta=3/4$. This is optimal under those two allowances, since their sum is $1/4$ and the symmetric cost is at least $\theta/3$. The genuine coefficient budgets can be larger. [Actual asymmetric cost and sign-density bounds](../phase27/lambert-frontier-continuation.md)

For an integer $n\ge0$, minimize the pair $V(n)=(w(n),b(n))$ lexicographically over signed power-of-two representations, where $w$ counts all signs and $b$ counts minus signs. Among minimum-weight expansions of a uniform $l$-bit integer, the mean number of plus signs is $2l/9+O(1)$ and the mean number of minus signs is $l/9+O(1)$. To see this, merge duplicate exponents, and separate the least bit. This gives

~~~math
V(2n)=V(n),\qquad V(2n+1)=\min_{\rm lex}\{V(n)+(1,0),\,V(n+1)+(1,1)\}.
~~~

Read independent fair bits from the most significant end, starting at $n=0$. Track $\Delta=V(n+1)-V(n)$. Its states are $A=(1,0)$, $B_h=(0,h)$ for $h\ge0$, and $C_h=(-1,h)$ for $h\ge-1$. From $A$ the two destinations for bits $0,1$ are $A,B_0$. From $B_h$ they are $A,C_h$, and from $C_h$ they are $B_{h+1},C_{-1}$. These transitions follow directly by subtracting the preceding recurrence. The stationary masses of the three state families are each $1/3$. More precisely, $C_{-1}$ has mass $1/6$, $B_0$ has mass $1/4$, and $B_h,C_h$ have masses $4^{-h}/4,4^{-h}/8$ for $h\ge0$. They sum to one and satisfy the incoming transition balances.

The increment in $V(n)$ is zero on bit 0. On bit 1 it is $(1,0)$ from $A$ or a $B$ state, and $(0,h+1)$ from $C_h$. Thus the mean increments in total and negative weight are $1/3$ and $\sum_{h\ge0}(h+1)4^{-h}/16=1/9$. Two successive zeros reset every state to $A$. Coupling with the stationary chain at the first such pair costs $O(1)$ in expected total accumulated error: the reset time has a geometric tail by testing disjoint pairs, the height increases by at most one per bit, and the stationary initial height has a geometric tail independent of the new bits. This proves the claimed mean sign counts from the actual starting state $A$.

In the constant-component mixture use this single lexicographic coding on all fair blocks and encode an entire run of $h$ ones as $2^h-1$. At $\theta=3/4$ the sign rates before merging across blocks are exactly $(3/4)(2/9,1/9)=(1/6,1/12)$, so every fixed weighted prefix cost has limsup at most $(2u+v)/12$. Merging or canceling coincident signs only decreases those costs. The result matches the two mandatory source sign rates without specifying the Lambert source placements. The constructed real is simply normal, satisfies the order and discrepancy exclusions (its discrepancy tends to $1/4$), and has lower word frequencies at least $(3/4)2^{-|w|}$.

**Realizing the laws on moving windows.** Here is one explicit construction for both mixtures. In the binary positions $[2^j,2^{j+1})$, repeat a template of prime length $P_j\in(j^2,2j^2]$, cutting at the right endpoint. Take $l=\max(1,\lfloor(\log_2 j)/2\rfloor)$. Form a fair piece by concatenating, in lexicographic order, each length-$l$ word and its bitwise complement. Repeat this piece to fill $\theta P_j$ slots up to one whole piece of error. Divide the remaining template equally between the two chosen constant or periodic pieces, with rounding error $O(1)$ at their ends. Any fixed initial positions can be filled arbitrarily. At fixed word length $r$, within the fair piece the word frequencies differ from fair by $O(r/l)$ from the block seams, since at every internal offset a uniform $l$-bit word has the fair marginal. Its length $2l2^l=o(P_j)$. The periodic pieces have error $O_r(1/P_j)$ after the template is normalized.

A fixed sampling stride $s$ eventually satisfies $\gcd(s,P_j)=1$, so every complete $sP_j$ binary positions sample all offsets on the template exactly once at that stride. For every fixed $\gamma>0$, on $N^\gamma\le H\le N$ the interval $(N,N+H]$ meets at most two epochs and the incomplete cycles cost $O_{r,s}((\log N)^2)=o(H)$ positions. Discard word starts crossing either endpoint. This proves the uniform moving-window laws and the prefix laws by summing the epoch errors. For the sign counts each fair piece presents two copies of the uniform list of $l$-bit integers. Concatenation scales integer representations by powers of two. Entire constant pieces in each template cost $O(1)$ signed units, while a partial template at the end of any epoch or prefix costs $O(P_j)$. These errors have vanishing density. For the constant-component mixture the discrepancy tends to $1-\theta$. The fair component gives upper discrepancy at most $1-\theta$ by finite dyadic grid approximation, and $[\epsilon,1-\epsilon)$ gives the matching deficit as $\epsilon\downarrow0$. The argument treats the symbolic zero and one tails separately at the binary seam.

## Evidence and remaining work

The proofs use the GF-106 pair sieve, the GF-113 carry budget, the GF-118 short-arc estimate, the GF-44 signed identity and the GF-128 published-input moving-window theorem at repository baseline $\mathtt{8a24992de91233bd61a7badc9ec9b1374fbc6367}$. No new Lean statement is asserted. The exact script checks the weight loss, autocorrelation, occupancy and discrepancy constants, the signed periodic words, the sign-count recurrence on all 32,768 fifteen-bit blocks and the rational octal test against an independent enclosure for 240 digits. It also counts weighted matched arrivals by source and by window on a small divisor stream with a fixed prime band. On Hail all 240 were resolved and matched. This is a finite certificate. The moving-window argument supplies the eventual quantifier. Independent review of these new deductions is pending. Cross-model review is not independent human peer review. [Exact controls](../../scripts/phase34_lambert_discrepancy.py)

The ordinary estimate bounds the frequency of both transitions across arbitrary prefixes. A digit bias at $E(4)$ would require quantitative control of the total carries beyond the present occupancy argument. In the signed case the masked residue sum defining $b_m$ is an explicit target for a mean estimate. A signed arithmetic improvement must constrain its aggregate output, or give other placement or carry information lost in the termwise budgets. Even knowledge of every asymmetric budget together with the stated uniform positive word floors allows a balanced marginal.
