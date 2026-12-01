# Carry aggregation and joint arrivals in Lambert series

Phase 35, Tracks D and E. Base commit `29eb2f6c21a249be0c35cd488836c3590c12cff6`. The infinite assertions below are **Paper proofs** using the indicated earlier arithmetic inputs. The companion script supplies **Finite certificates**. Binary simple normality of ordinary $E(2)$ and $E(4)$, signed $E_+(8)$, and $F_{2,1}=E^*(2)$ remains open. [Phase 34 ordinary and signed baseline](../phase34/lambert-discrepancy.md) · [Phase 34 many-source baseline](../phase34/many-source.md) · [Phase 34 squarefree baseline](../phase34/squarefree-word-groups.md)

## 1. Long-window concentration of actual raw arrivals

For ordinary $E(2^k)=\sum_{n\ge1}\tau(n)2^{-kn}$ let $R_j$ be the number of uncarried unit bits in column $j$, including multiplicity. For $F_{b,k}=\sum_{n\ge1}b^{\omega(n)-kn}$, put one uncarried unit in column $kn-\omega(n)$ for every source $n$. Here $b\ge2$ and $k\ge1$ are fixed integers. In the two settings put $\rho=C/k$ and $\rho=1/k$, respectively, where $C\in[1.339103,1.339116]$ is the ordinary mean divisor popcount. Write $\mathbb E_N$ and $\mathbb P_N$ for uniform averaging over the starts $0\le j<N$, and $A_H(j)=H^{-1}\sum_{i=1}^{H}R_{j+i}$.

**Theorem.** In both settings,

~~~math
\lim_{H\to\infty}\limsup_{N\to\infty}\mathbb E_N|A_H-\rho|=0.
~~~

For the unit stream of $F_{b,k}$, each fixed $\epsilon>0$ has

~~~math
\limsup_{N\to\infty}\mathbb P_N(|A_H-1/k|>\epsilon)\ll_{k,\epsilon} H^{-1}.
~~~

The order of limits fixes each window width before taking the prefix limit. The result counts total ordinary raw mass, including higher bits, and applies at stretch one. The proof uses GF-106's pair comparison with its explicit upper factor. [GF-106 pair sieve and local inversion](../phase31/reviews/ordinary-e4.md#arithmetic-pair-bound-and-the-published-source) · [GF-144 shifted weights and least-bit occupancies](../phase34/lambert-discrepancy.md#weighted-occupancy-of-the-ordinary-least-bit-arrivals)

**Periodic-weight pair estimate.** Fix $P\ge5$, $0<\beta<3/32$, $M=\lfloor N/k\rfloor$ and $z=M^\beta$. Set $U(n)=\omega_{(P,z]}(n)$ and $q_0(n)=kn-U(n)$. Retain $n\le M$ with middle hit product at most $M^{1/8}$. Let $w(n)\ge0$ be a fixed bounded function of $n\bmod D$, with every prime divisor of $D$ at most $P$. Write $\bar w=D^{-1}\sum_{r\bmod D}w(r)$ and $w_* =\max w$. For a fixed width $H$ let $Z_H(j)$ be the sum of $w(n)$ over retained approximate arrivals in $(j,j+H]$. Then

~~~math
\limsup_N\mathbb E_N(Z_H/H)^2
\le \frac{w_*^2}{kH}+S_\beta\frac{\bar w^2}{k^2},
\qquad S_\beta=(1-32\beta/3)^{-1}.
~~~

The first moment of $Z_H/H$ differs from $\bar w/k$ by at most $8\beta w_*/k+o(1)$, by Markov on the logarithm of the hit product and the weighted prime Mertens estimate. For the second moment the diagonal costs at most $Mw_*^2H$. In the positive-separation pair sum fix $n\bmod D$ and $d\bmod D$, where $d$ is the source separation. The sieve for each pair of middle hit sets is unchanged because its primes are coprime to $D$. The main term has the additional factor $1/D$ for $n$ and the endpoint error is still $O(1)$ per residue. There are only $D$ fixed progressions for $n$, so the error sum is $o(M)$. For each fixed column difference $h$, the one-sided Gaussian atom sum for $kd-h$ restricted to a fixed residue of $d$ has limit $1/(2kD)$. This follows from the uniform local formula and exponential far-tail bound of GF-106, with the Riemann sum sampled at step $D$. The divisor-moment cutoff handles $d>O(\log\log M)$ as in that proof, since $U(n)\le\omega(n)$. Summing the residue weights gives $D^{-2}\sum_{r,t\bmod D}w(r)w(r+t)=\bar w^2$. The triangular overlap has total weight $H^2$. Doubling the unordered sum and dividing by $NH^2$ yields the estimate. Fixed endpoints cause $o(1)$ errors in first moments, because approximate and true columns differ from $kn$ by $O_k(\log(n+2))$ and at most $O_k(\log^2(N+2))$ raw bits enter from sources past $M$. In particular

~~~math
\limsup_N\mathbb E_N(Z_H/H-\bar w/k)^2
\ll_{k,w_*} H^{-1}+\beta
~~~

for $\beta$ sufficiently small. The implicit constant here needs only the weight bound, since the residue modulus is fixed before $N\to\infty$.

**Ordinary bits.** Fix $P$ and an exponent cap $e_0$. Set $w(n)=0$ if some $v_p(n)>e_0$ for $p\le P$. Otherwise set $w(n)$ to the popcount of $\prod_{p\le P}(1+v_p(n))$. It is periodic with $D=\prod_{p\le P}p^{e_0+1}$. If all primes above $P$ occur to at most the first power, this equals the true source popcount. In that case, when $w(n)>0$, place each of those bits provisionally at $q_0(n)$. Every individual bit moves by at most a fixed $B=B(P,e_0)+\lfloor1/\beta\rfloor$, because each prime above $z$ occurs once and there are at most $\lfloor1/\beta\rfloor$ such primes. Moving one bit by $B$ columns changes at most $2B$ window counts over all starts. The normalized $L^1$ cost is $O_k(w_* B/H)$.

The omitted actual mass and the spurious approximate mass can be made arbitrarily small. For the actual mass, use the multiplicative majorant $G(n)=\prod_{p^e\parallel n}s_2(e+1)$ with $\sum_{n\le x}G(n)\le H_0x$ from GF-36. The cost of $p^e\parallel n$ is at most $H_0M G(p^e)/p^e$ in the source sum. The cost of some $p>P$ occurring twice tends to zero with $P$, since $G(p^e)\le e+1$. At fixed $P$ the cost of some small exponent exceeding $e_0$ tends to zero with $e_0$. Approximate weights on the large-square exception satisfy $w(n)\le G(n)$, so they have the same budget. For the remaining sources the middle-product exclusion costs at most $(8\beta+o(1))w_*M$. These comparisons also bound $|\bar w-C|$ by the error from large squares and the small-exponent clip, without the product cutoff. Choose $P$, then $e_0$, then $\beta$, and finally let $H\to\infty$ before sending those errors to zero. The periodic-weight estimate and Cauchy–Schwarz give the asserted concentration. [GF-36 majorant, Lemma 3.1 and Corollary 3.3](../phase24/dense-digit-mass-and-lambert.md)

**Squarefree weights.** Use $w(n)=1$ and fix $P=5$. No square-divisibility exclusion is needed. Each retained true arrival is between $q_0(n)-B$ and $q_0(n)$, with $B=\pi(P)+\lfloor1/\beta\rfloor$. Take $\beta=A/H$ for a fixed $A$ large in terms of $k,\epsilon$. For large $H$, $B/H<\min(1/2,k\epsilon/4)$. The approximate count in $(j+B,j+H]$ is a lower bound for the true count in $(j,j+H]$. The count in $(j,j+H+B]$ plus the discarded sources is an upper bound. Dividing by the respective approximate widths, the preceding mean-square estimate is $O_{k,A}(H^{-1})$ in both comparisons. Their widths divided by $H$ differ from one by at most $B/H$, so Chebyshev gives the asserted lower and upper deviations for the retained stream. The contribution from discarded sources has mean at most $(8\beta+o(1))/k$ after dividing by $H$. Markov pays its share of the upper deviation. All estimates hold for every sufficiently large fixed $H$ and then all sufficiently large $N$. For fixed $H$, $\mathbb E_N A_H\to\rho$. Also $\mathbb E_N(\rho-A_H)_+\le\epsilon+\rho\,\mathbb P_N(A_H<\rho-\epsilon)$ by boundedness of the negative part. Thus $\mathbb E_N|A_H-\rho|=\mathbb E_N(A_H-\rho)+2\mathbb E_N(\rho-A_H)_+$ tends to zero in the stated order, by the deviation estimate and then $\epsilon\downarrow0$.

## 2. Zero-run tails, multiple-one extensions and true carry means

Let $d_j$ be the actual digit in radix $b$, with $b=2$ for the ordinary series. Define the incoming carry $c_j=\lfloor\sum_{i\ge1}b^{-i}R_{j+i}\rfloor$. For the full infinite series,

~~~math
R_j+c_j=d_j+bc_{j-1},\qquad
\limsup_N\mathbb E_N c_j\le\rho/(b-1).
~~~

The identity is GF-41 or GF-132. For the mean bound drop the floor and sum the geometric weights. For each fixed shift $i$, the means of $R_{j+i}$ tend to $\rho$. The linear prefix mass bound gives $\mathbb E_N R_{j+i}=O(1+i)$ uniformly in $N$, which permits the geometric sum. Boundary carries are individually $O(\log(j+2))$ by the same tail with the column-wise logarithmic bound. [GF-41 true carry](../phase25/e4-carry-correlations.md#1-a1-many-summand-kummer-framework-with-the-true-tail) · [GF-132 weighted carry](../phase34/spacer-and-carry.md#mean-digits-of-the-weighted-squarefree-lambert-family)

**Unbounded stationary carry laws.** Every subsequential joint empirical limit of the raw, carry and digit windows is stationary, obeys the carry identity, and preserves the raw and carry first moments along its subsequence. In every ergodic component the raw mean is $\rho$. In particular the mean digit there is at most $\rho$ and equals $\rho$ minus $(b-1)$ times the mean carry. For ordinary $E(4)$ this excludes, for example, any periodic component of the completed binary orbit whose period has more than $C/2$ ones per digit. For ordinary $E(2)$ the first-moment preservation still holds.

For the proof, bounded first moments give tightness of each finite window of the joint process on a countable alphabet. Take a diagonal subsequence and pass stationarity and the local identity on exact finite windows. The long-window $L^1$ bound for $R$ passes as an upper bound to the limit by truncating the nonnegative absolute deviation and taking a supremum over bounds. The ergodic theorem then gives conditional raw mean $\rho$ on the invariant sigma algebra. Thus the limiting raw first moment equals the original limit, and convergence of the bounded truncations shows asymptotic uniform integrability of $R$. If uniform integrability failed, one could choose bad thresholds tending to infinity, extract such a joint limit and subtract each fixed truncation from the known raw mean to get a contradiction. For $Y_j=\sum_{i\ge1}b^{-i}R_{j+i}$, convexity gives the inequality

~~~math
(c_j-M)_+\le(Y_j-M)_+\le
\sum_{i\ge1}b^{-i}(R_{j+i}-(b-1)M)_+.
~~~

Average and use the geometric domination above, including for the shifted raw tails. This gives preservation of the carry first moments without a cap. Conditional expectation in the recurrence yields the claimed equation on each component. No assumption of an independent or Poisson law is used.

**Theorem.** If $0<\rho<b-1$, the upper prefix frequencies of $0^H$ and $(b-1)^H$ both tend to zero as $H\to\infty$. For $F_{b,k}$ in this range both are $O_{b,k}(1/H)$. In particular for ordinary $E(4)$ or $E(2^k)$ with $k\ge2$, and for these $F_{b,k}$, no weak limit of the radix orbit puts mass at the integer point of the circle. The same holds at every radix preimage of that point. The first result uses a combination of the new joint raw-window estimate and carry conservation. GF-144 gives a fixed-size discrepancy gap, which allows an atom at the integer point when used by itself.

For a zero word of length $2H$ split the window at its midpoint $j+H$. If $c_{j+H}=0$, the carry identity with zero outputs forces raw mass zero throughout the second half, by forward induction. Otherwise every outgoing carry in the first half is at least one, by backward induction. A positive incoming carry with zero output makes $R_i+c_i$ a positive multiple of $b$. On any interval $(u,v]$ the identity gives

~~~math
\sum_{i=u+1}^v R_i=\sum_{i=u+1}^v d_i
 +(b-1)\sum_{i=u}^{v-1}c_i+c_u-c_v.
~~~

The raw mass in the first half is therefore at least $(b-1)H-c_{j+H}$. Outside an exceptional fraction $O(1/H)$ one has $c_{j+H}<(b-1-\rho)H/2$, by the carry mean. This gives an upper raw-density deviation by a fixed positive amount in the first half, or a lower deviation in the second half when the carry vanishes. For a maximal-digit word, the single-window identity already gives raw mass at least $(b-1)H-c_{j+H}$, so only the upper deviation is needed. Apply Section 1 for each fixed tolerance. The two seam cylinders contain a neighborhood of the integer point, and any preimage neighborhood pulls back a sufficiently small seam neighborhood after finitely many shifts. Weak limits are invariant under the continuous circle map. This proves the atom assertions including their endpoint conventions.

**Two and more separated ones in squarefree words.** For every $k\ge1$, $7/12<\alpha\le1$ and $L\ge1$ there is a finite $B\ge L$ for which the family

~~~math
\{10^h1:L\le h\le B\}
~~~

has positive lower binary prefix frequency in $E^*(2^k)=F_{2,k}$ and has at least $cH$ complete occurrences in every sufficiently late window of length $N^\alpha\le H\le N$, for some fixed $c>0$. The same holds for the family $\{10^a10^b1:L\le a\le B,\ R\le b\le B\}$ for any fixed $L,R\ge1$ and some finite $B\ge\max(L,R)$. These statements include stretch one and follow from GF-135 and a spacing bound for runs with a specified endpoint.

For two ones start with $0^L1$ and inspect $M$ additional positions to its left. For three ones use $0^L10^R$ and inspect $M$ positions at both ends. GF-135 gives a lower count $c_0 H$ for the selected word. After dropping $O(M+L+R)$ positions at the endpoints, a failure to find an additional 1 to the left gives $0^{L+M}1$, and a failure on the right gives $10^{R+M}$. Starts of each of these failure words separately are more than $M$ apart, as each includes a boundary 1. Thus at most $2(H/M+1)$ selected starts fail. Choose $M$ with $2/M<c_0/2$, and use the nearest 1 in each required direction. The completions are distinct because their last 1 in the two-1 case or middle 1 in the three-1 case determines the original start. Taking $B=M+L+R$ suffices. The same spacing argument can be iterated on a finite family of words beginning and ending with 1. Each member contributes at most $H/M+1$ failures per side and the physical-window endpoint loss is still bounded. Extending by one nearest 1 on the left determines the input word from the suffix beginning at the new second 1. Thus one can force finite families with arbitrarily many ones and bounded intervening gaps. In each fixed finite family at least one word has positive upper prefix frequency. A particular prescribed exact gap, or a fixed family member with positive lower frequency, is still open by this deduction. [GF-135 positive lower one-1 frequencies](../phase34/marked-lambert.md#one-sided-squarefree-residual)

**Finite-window recovery of the full carry mean.** Define $c_j^{(W)}=\lfloor\sum_{i=1}^{W}b^{-i}R_{j+i}\rfloor$. Put $t=b^{-W}\sum_{i\ge1}b^{-i}R_{j+W+i}$ and $x_j=\{b^jx\}$ for the actual number $x$. The floor difference is nonnegative and at most $t+1$. When $t<b^{-r}$ and the difference is nonzero, there is a crossing and $x_j<t$. Thus for any integers $W,r\ge1$,

~~~math
0\le c_j-c_j^{(W)}\le t+1_{x_j<b^{-r}}+1_{t\ge b^{-r}}.
~~~

The average of the first and last terms has upper limit at most $(1+b^r)b^{-W}\rho/(b-1)$. When $\rho<b-1$, take $W\to\infty$ for each fixed $r$ and then $r\to\infty$. This proves $\lim_{W\to\infty}\limsup_N\mathbb E_N(c_j-c_j^{(W)})=0$. It yields an all-prefix approximation at **fixed** large width for ordinary $E(4)$ and the eligible weighted family. For the binary squarefree stream one may take $r=\lfloor W/2\rfloor$ and get an error $O_k(1/W)$. GF-41's fixed-width estimate used a bound on the maximum carry in the prefix, growing with $N$. The new proof spends the actual mean tail and the completed zero-run bound. It imposes no carry cap. For ordinary $E(2)$ and $F_{2,1}$ the direct one-sided finite-window approximation still holds, and the above argument does not make its error vanish.

## 3. Ordinary carry aggregation and discrepancy

**An additive budget for propagated carries.** For any finite choice of source-disjoint bundles, place their true raw bits at their actual columns. The true carries dominate, at each column, the sum of the separate carries obtained by adding the bits within each bundle. This is $\lfloor\sum_i y_i\rfloor\ge\sum_i\lfloor y_i\rfloor$ at the geometric tail of that column. If a bundle has $m$ sources of the same squarefull part $u$ and equal least-bit column $q$, write $v=\operatorname{odd}(\tau(u))$. The bundle has the single value $m v 2^{-q}$, and its total outgoing carry mass is exactly

~~~math
m s_2(v)-s_2(mv).
~~~

This follows by summing the radix-2 carry conservation for the bundle from the least significant raw bit through all the output bits. At the asymptotic prefix endpoint restrict the sources to $n\le\lfloor N/k\rfloor$, so the right boundary is zero for each bundle, and discard any bundles crossing the fixed left boundary. For fixed $u,m$ only boundedly many least-bit columns can meet that left boundary and each such column has finitely many sources. The same budget adds across separate squarefull parts. More generally arbitrary profiles and overlapping translated columns can be handled by taking the popcount loss of the entire aligned sum within each disjoint bundle. For $u=4$ and $m=3$, the loss is $6-s_2(9)=4$, compared to only two at the immediate columns. For $m=2^a$, the loss is $(m-1)s_2(v)$, whereas the immediate certificate gives $(m/2)s_2(v)$ for $a\ge1$. Thus GF-136's actual source families force additional propagated carries, with a fixed positive excess for the displayed choices. The number is neither a fractional count of carried columns nor a count that presumes a unit outgoing carry. [GF-136 matching every bit of a squarefull profile](../phase34/many-source.md#2-quantitative-cases-and-the-ordinary-coefficient-budget)

One can also add the one-column immediate count and a disjoint correction in the **same** recurrence. Write $p_j=\lfloor R_j/2\rfloor$ and $e_j=R_j\bmod 2$. Then $c_{j-1}=p_j+\lfloor(e_j+c_j)/2\rfloor$. The second term is at least one if $p_{j+t}\ge1$ for some $t\ge1$ and $R_j,R_{j+1},\ldots,R_{j+t-1}$ are all odd. The raw pair at the right creates a carry, and each odd column passes it on. Count the indicator of existence of such a $t$, once per starting column. Any fixed upper radius in that indicator gives an exact finite-window lower certificate, including on streams with arbitrarily large raw occupancies or carries. The bundle and odd-run bounds may use the same raw bits, so one can take their maximum unless source disjointness or a separate charge is verified. For either $k=1$ or $k=2$ the required lower carry mass per source remains $C-k/2$. Its safe upper endpoint is $0.839116$ or $0.339116$, respectively. The inherited tuple intensities make the new bundle savings positive and leave the numerical thresholds unresolved. Section 2 supplies an untruncated limiting reduction at $k=2$, without supplying the needed finite-window means.

**A balanced control for aggregate rows.** A stationary nonnegative-integer stream can satisfy the raw mean $C/k$ for $k=1,2$, long-window concentration, full binary word support, and positive frequencies of every fixed raw collision multiplicity, and have exactly a fair completed marginal. Take independent fair binary digits $D_i$ indexed by the integers. Independently at each $i$ choose a nonnegative length $L_i$ with every value of positive probability and $\mathbb E 2^{L_i}=2C/k$. Since $2C/k>1$, reserve an arbitrarily small finite-moment full-support part and interpolate between finitely many powers of two for the remaining mean. Replace a unit with $D_i=1$ at $i$ by $2^{L_i}$ raw units at $i+L_i$. The mean of the resulting raw stream is $C/k$, by Tonelli. It is an integrable factor of an independent stationary process, so its long-window mean concentrates, for example by truncating the packet lengths and using the finite-range dependence at each truncation. At each cut, packets of sources to its left that land to its right contribute an integer to the geometric tail. The tail is finite almost surely by its finite mean, and sources strictly right of the cut preserve the original digit phase. This gives the fair completed marginal under the true carry definition. For $k=2$, marking one raw unit per packet gives an anchor intensity $1/2$, and the chance a length-$H$ window is empty is at most $e^{-H/2}$, by independence across sources and $1-t\le e^{-t}$. This includes the numerical GF-144 coverage lower bound for the test width used below. Adjacent high multiplicities also occur with positive probability by specifying finitely many packets into the requested columns. The model concerns aggregate rows and does not impose the actual arithmetic profile frequencies, displacements, or local residue comparisons of divisor sources. For $F_{2,1}$ the same construction with $\mathbb E2^{L_i}=2$ gives a balanced control for unit raw mass one, coverage and collision positivity.

**A quantitative improvement for ordinary $E(4)$.** The GF-144 weighted coverage transfer at width $G=24$ with $w_i=\min(2i-1,2(G-i)+1,20)$ gives a lower bound $O=(aL-8)^2/(2B+SL^2)$ on occupied windows. Here $a=1-1/1024-8/2304-10^{-6}$, $S=216/215$, $L=\sum w_i=280$ and $B=\sum w_i^2=4260$. Keep the actual positional relation between output hits and incoming carries. If an occupied raw window $(j,j+G]$ has no output 1, then $c_j>0$, by forward induction in the carry identity. The number of starts of output hits is the one-count plus $\sum_m\min(m,G-1)$ over zero runs of lengths $m$, up to $O(G)$ boundary error. Also $\#\{j<N:c_j>0\}\le\sum_{j<N}c_j$. The budget for these two terms together is $(C/2)N+o(N)$. Consequently $N^{-1}\sum_m\min(m,23)$ has lower limit at least $O-C/2$. For $r\le23$ the last $\min(m,r)$ zeros and last one of the following one run give at least $(r+1)\min(m,23)/23$ phases of circle norm at least $2^{-r-1}$. The count of either transition orientation is at least $\sum_m\min(m,23)/23$ up to a bounded error. The rational certificate gives $(O-0.669558)/23>37/5000$, improving GF-144's $71/10000$.

Put $c=37/5000$ and $d=127/128$. The same eight-consecutive-phase arc test of GF-118 now gives the gap $g=6c+d/128$, which is the minimum of $(r+1)c+d2^{-r-2}$ for $3\le r<7$ and $8c$. Indeed $g<d/16$ and $g<1/8$. For arcs of length $\ell<g$, lack of eight consecutive phases makes the outside fraction at least $1/8-o(1)$. Otherwise every point in the arc has norm at most $\ell/d$, and one chooses the largest $r\le7$ with $\ell<d2^{-r-1}$. The excluded norm count supplies $(r+1)c$ and the deficit also includes $\ell$. Arcs of length at least $g$ use the trivial bound. Passing to the complementary arc controls a deficit as well as an excess. Hence

~~~math
D^+(E(4);2)\le 1-6(37/5000)-127/16384<0.94785.
~~~

The exact new bound is $9705969/10240000$. This improves the Phase 34 bound $9724401/10240000$ and leaves the proposed $0.9$ milestone open. [Prior quadratic displacement estimate and geometry](../phase34/lambert-discrepancy.md#from-occupied-windows-to-discrepancy)

## 4. Signed rational tests and the ordinary-series borrow

**Eventually exact tests at each fixed dyadic stretch.** Let $Q=2^k$ and, for $\varepsilon\in\{-1,1\}$, define

~~~math
X_\varepsilon(Q)=\sum_{j\ge1}\frac1{Q^j+\varepsilon},\qquad
Z_m^{\varepsilon}=\sum_{j=1}^m\frac1{Q^j+\varepsilon}+\frac{Q^{-m}}{Q-1}.
~~~

The signed case is $ε=1$. The signed tail puts $X_1$ strictly below $Z_m^1$ by less than $Q^{-2m}/(Q^2-1)$. In the ordinary case it puts $X_{-1}$ strictly above $Z_m^{-1}$ by less than $2Q^{-2m}/(Q^2-1)$. Subtract the first geometric term at each reciprocal to get these bounds. Fix $7/12<\alpha<1$ and let $t_m=2m-\lceil m^\alpha\rceil$. For all sufficiently large $m$ in either case the enclosure specifies the entire prefix of length $t_m$ in radix $Q$. Indeed, if the extreme admissible floors at that depth differ, the true phase lies within $2Q^{-\lceil m^\alpha\rceil}/(Q^2-1)$ of an integer. This would give a constant binary run of length $k\lceil m^\alpha\rceil$ immediately after position $kt_m$. Choose $7/12<\beta<\alpha$ and use the mixed word `01` inside the shorter window of length $\lceil(kt_m)^\beta\rceil$ from GF-134. The two facts contradict one another for large $m$. The signed upper floor is interpreted as the ceiling minus one when the upper endpoint is integral. [GF-134 short-window word theorem](../phase34/marked-lambert.md) · [GF-145 signed octal test](../phase34/lambert-discrepancy.md#an-exact-signed-arithmetic-test)

For the signed case this gives the eventually exact $(m+1)$st digit in radix $Q$ as the least nonnegative residue modulo $Q$ of

~~~math
\left\lceil Q\left\{\frac1{Q-1}+
 \sum_{j=1}^m\frac{(-1)^{\lfloor m/j\rfloor}Q^{m\bmod j}}{Q^j+1}\right\}\right\rceil-1 .
~~~

Here $Q^j\equiv-1\pmod{Q^j+1}$. The ceiling-minus-one rule is valid even when the strict upper endpoint after scaling is an integer. For $Q>2$, the odd denominator $Q-1$ is coprime to every $Q^j+1$ and prevents an integer upper endpoint at every tested radix scaling. In that case the rule agrees with a floor. In the ordinary case the residue formula with $Q^j-1$ in the denominator and sign $+1$ uses the lower endpoint floor. The signed binary simple-normality criterion is mean digit popcount $k/2$ at each $k$. This specializes to GF-145's $3/2$ at $k=3$ and gives exact binary and base-four tests at the smaller stretches.

**The common borrow statistic.** Put $X=E(2^k)$, $Y=2E(2^{2k})$, and $Z=E_+(2^k)$. Termwise partial fractions give $Z=X-Y$. Write $a_j,b_j,d_j$ for their respective binary digits and $I_j=1_{\{2^jX\}<\{2^jY\}}$. Subtraction of integer floors, including at ties, gives

~~~math
d_j=a_j-b_j+2I_{j-1}-I_j.
~~~

Each $I_j$ is eventually determined by the exact rational floors for these three series, because $I_j=\lfloor2^jX\rfloor-\lfloor2^jY\rfloor-\lfloor2^jZ\rfloor$. For $Y$ use ordinary precision at binary position $j+1$ before the factor 2. These tests share the physical digit position. If $K_X(N)$ and $K_Y(N)$ denote the true binary carry sums for the respective ordinary raw streams through that position, the signed marginal satisfies

~~~math
f_1(Z;N)=\frac{C}{2k}+\frac{K_Y(N)-K_X(N)}{N}
                 +\frac1N\sum_{j=0}^{N-1}I_j+o(1).
~~~

Thus at $k=3$ simple normality requires the joint carry difference plus the mean borrow to converge to $1/2-C/6\in[0.276814,0.27681617]$. It also requires the lower mean borrow to be at least $1/2-C/3\ge0.053628$, by the raw upper one-mean for $X$ and the nonnegative one-mean for $Y$. These are necessary constraints on the actual joint orbit. The termwise NAF budgets and the marked positive word estimates supply no quantitative law for that joint carry difference and borrow. In particular this argument does not exclude the GF-145 simply normal controls from the signed-only constraints. No conclusion on the marginal at $k=1$ or $2$ follows from these exact tests.

## 5. Joint bounded-width many-source constellations

**Theorem.** Use an additive $f$ and a progression satisfying GF-136, and fix $r,m\ge2$. There is an integer radius $J$, independent of the chosen centers, with the following property. Let $h_1,\ldots,h_r$ be fixed integer multiples of the span $g$ from GF-136, with distances $|h_i-h_j|>2J$. At every sufficiently large scale $x$ there are $\gg x$ source-disjoint constellations, each consisting of $r$ disjoint $m$-source groups in $(x/2,x]$. Each group has exactly equal completed arrival $ks-f(s)$ among its own sources. For some integer $a$ depending on the constellation, the respective $r$ true arrival columns belong to the disjoint intervals $[a+h_i-J,a+h_i+J]$. The diameter in source indices is $O(\sqrt{\log\log x})$. This includes $f=\omega$, bounded signed additive prime weights allowed by GF-136, and ordinary least-bit valuations. The asymptotic constants can depend on the fixed input including the centers. GF-136 guarantees a scalar coincidence. The new conclusion gives simultaneous separate scalar coincidences in a bounded cluster, with distinct columns and controlled relative locations. [GF-136 atom, sieve and residual estimates](../phase34/many-source.md#1-scalar-matching-theorem)

Choose a large fixed $K$, set $K_*=rK$ and apply GF-136 at cutoff $z=x^{1/(22K_*)}$. In its $O(\sqrt{\log\log x})$ offset strip split the admissible offset grid into $r$ disjoint subintervals of positive normalized widths. Sample $n$ in the original progression as in GF-136, with all chosen $n+i$ in $(x/2,x]$. In interval $t$ stipulate $K$ distinct offsets with $f_z(n+i)=b_0+ki-h_t$, where $b_0$ is the centered lattice target of that proof. The targets remain in the correct lattice and translating by the fixed $h_t$ changes the normalized Gaussian target by $o(1)$. For a fixed tuple of size $K_*$ retain exactly the hit product cutoff of GF-136. Its relative model lower bound and arithmetic comparison apply unchanged. Conditional on this retained atom, each residual $R_i=f(n+i)-f_M-f_z(n+i)$ has mean absolute value at most

~~~math
B_K=1+W(1+(1001/999)\log(11K_*))+2B
~~~

for late $x$, using the $W,B$ of GF-136. Choose $J=\lceil4rB_K\rceil$ and take $K$ large enough that $K/2>(m-1)(2J+1)$. This is possible since $B_K=O(1+\log K)$. Markov leaves at least half of each retained atom on the event $\sum_i|R_i|\le2rKB_K$. On this event each of the $r$ subintervals has at least $K/2$ residuals in $[-J,J]$. The pigeonhole principle gives $m$ equal residuals in each. Since $ks-f(s)=kn-b_0-f_M+h_t-R_i$, their true arrivals have the claimed form. The step uses one joint retained atom and its own conditional residual law. For example, $f=\omega$, $r=3$ and $m=4$ admit $K=4096$ and $J=192$ by the strict bound $B_K<16$.

Each subinterval has a positive limiting sum of the individual Gaussian atom masses, while their maxima are $o(1)$. The expectation of the successful tuple count therefore has a fixed positive lower bound by the same elementary symmetric sum as in GF-136, taking $K$ labels per subinterval. In the second moment, two tuples with $q$ labels in their union have joint probability $O((\log\log x)^{-q/2})$ by the union hit product cutoff and local atom upper bound, and there are $O((\log\log x)^{q/2})$ choices. The aggregate power-saving errors from the comparison vanish. Cauchy–Schwarz gives $\gg x$ successful bases. A source fixes its base uniquely within each subinterval by the target equation. It appears in at most $r$ candidate constellations after choosing one per successful base. Greedy selection retains a proportion at least $1/(1+rm(r-1))$ of them as source-disjoint constellations. This accounts for the source multiplicity when comparing different centers.

For $F_{b,k}$ take $f=\omega$ and $m=b^a$ with any fixed $a\ge1$ and centers spaced by more than $2J+a$. Each group of $b^a$ equal raw units at $q$ requires outgoing carries $b^{a-1},b^{a-2},\ldots,1$ at the successive columns $q,q-1,\ldots,q-a+1$. Together they give $r$ separated runs of forced propagated carries in one bounded-width raw window. Across source-disjoint constellations these lower charges add, including wherever their windows overlap, by floor superadditivity in radix $b$. In particular the weighted family has actual joint arithmetic carry constraints beyond one-column collision intensities, also at $F_{2,1}$. Their guaranteed constants do not imply a deficit from $1/2$ at $F_{2,1}$. They concern the carry layers, since other arrivals can modify the completed digits.

**A grouped version of the displacement obstruction.** In a finite binary arrival schedule, reserve one exact unit and partition any selected movable units into bundles of $2^a$ units at a common truncated column, allowing a different $a$ in each bundle. Replace each bundle by its single weighted unit for the Phase 34 displacement lemma. The lemma gives the exact anchor and each new movable unit displacements in $\{0,1,2\}$, with no `11` in the completed sum. Apply the displacement of the weighted unit to every original unit in its bundle. This preserves the scalar coincidences, all their guaranteed outgoing carry layers, and separations between distinct bundles originally spaced by more than two columns, up to an error of two in the relative separation. The same construction permits a zero complementary residual. Thus simultaneous separated carry clusters and a deterministic small omitted-count range still permit a local sum lacking `11`. This finite obstruction uses the freedom to move the whole bundle and asserts no factorization law. [Phase 34 displacement lemma](../phase34/squarefree-word-groups.md#a-finite-obstruction-to-a-bounded-displacement-workaround)

**Exact marked arrivals remain an arithmetic question.** Section 5 allows each center to choose its own residual and does not count the Phase 34 event $E_{\mathbf j}=\mathcal A_S\cap\bigcap_i\{B_{j_i}-R_{j_i}=d_i\}$. In particular the separated clusters need neither the same cofactor incidence law nor isolation from other arrivals. For that event a sufficient additional input would be a bound on the sum of differences between the omitted-count laws on the shifted marked atoms. For example, for fixed $W$ and an admissible tuple, write $p_{\mathbf u}$ for the law of the omitted vector on $\mathcal A_S\cap\{B_{j_i}=d_i+u_i\ \forall i\}$, taking only atoms of positive mass. If some probability law $p$ on the possible omitted vectors satisfies

~~~math
\sum_{\mathbf u}|p_{\mathbf u}(\mathbf u)-p(\mathbf u)|\le 1-\eta
~~~

for a fixed $\eta>0$, its diagonals sum to at least $\eta$. Each omitted count lies in a finite range after fixing $W$. Apply the criterion on a fixed positive fraction of the admissible tuple mass, measured by the product of the selected Gaussian atoms and averaged over the original incidence measure. The fraction and lower bound must hold uniformly in the physical-window range along arbitrarily large fixed $W$. The truncated lower estimate in the Phase 34 note is uniform over all the aliases at each fixed $W$. It would then give equation (1) on the same marked family, with its omitted-count and conditional residual estimates retained. Individual upper tests for medium primes, mutual information for truncated counts, and a nonnegative bounded omitted count allow the Phase 34 countermodels that delete every diagonal entry. Prime-factor disjointness between selected sites for primes above the bank cutoff holds since their shift differences are $O(\sqrt{\log\log N})$. It does not give the law of the number of such primes at any site. The full-count parity question and the marked diagonal lower estimate remain open, as does a positive lower frequency for a specified general multiple-one word. [Phase 34 exact-event and same-event residual estimates](../phase34/squarefree-word-groups.md) · [GF-137 truncated information and full-count obstruction](../phase34/many-source.md#3-entropy-on-the-rare-event-scale-for-truncated-counts)

## Verification and scope

The exact Python certificate on Hail checks the rational occupancy, discrepancy and marked tuple constants, 49,152 local carry windows, 731 bundle cases, 1,484 grouped displacement cases, 49,152 word-extension cases, 196,308 actual-stream column and finite-window relations, 480 rational digit tests, and 603 signed borrow comparisons. The actual digit prefixes in these checks were obtained independently by enclosing the original reciprocal sums. The widths are finite, and their digit and carry counts are finite measurements. The stationary limits, quantitative upper discrepancy, bounded-width constellations and word-union lower bounds are proved above using the cited arithmetic inputs. No Lean declarations or benchmark updates are part of this assignment. [Exact script](../../scripts/phase35_lambert_aggregation.py)
