# Prescribed logarithm and classical convergence paths

Baseline `2a17ac2`. The reductions, clock laws, modular identities and obstructions below are **Paper proof**. The replay is an exact **Finite certificate**. The principal open targets are a fixed dyadic Taylor mean deficit for the actual ln 2, positive lower density of its innovations, and exclusion of an eventual constant factorial source for e in a prescribed radix. Cross-model review is not independent human peer review.

## E1–E3. What locates the actual Taylor orbit

Let $x=\ln2$, $B=2^k\le n<2B$, $m=n-k+2$, and $S_m=\sum_{j\le m}2^{-j}/j$. Write $y_n=\{2^nx\}$, $\theta_n=\{2^n S_m\}$, and $R_n=2^n(x-S_m)$. Let $C_w(N)$ count starts $8\le n<N$ of the true binary word $w$, with lookahead past $N$ allowed. Write $V(N)=\#\{8\le n<N:R_n\le y_n<1/2\}$.

The signed mean has the following two-word decomposition:

~~~math
V(N)=C_{01}(N)
+\#\{8\le n<N:\ 001\text{ starts at }n,\ y_n\ge R_n\}
+O((1+\log N)^2).
~~~

Indeed $R_n>1/8$ and $R_n<1/4$ when $n\ge B+k-3$. Thus every `01` start except possibly within the first $\max(0,k-3)$ shifts of a block contributes. Every other visit starts `001`. Here the tail bound $R_n<B/[4(m+1)]$ and the two-word subdivision are from GF-88. In particular $C_{01}(N)-O((1+\log N)^2)\le V(N)\le C_{01}(N)+C_{001}(N)\le 2C_{01}(N)+1$. The last bound maps a `001` at $n$ to its `01` at $n+1$.

The offset-two signed telescope of GF-182 gives $V(2^k)/2^k=1-(\ln2)/4-2^{-k}\sum_{8\le n<2^k}\theta_n+o(1)$. Therefore $D^-(x;2)<1$ is **equivalent** to a fixed mean deficit along infinitely many dyadic endpoints, or to $\limsup_N C_{01}(N)/N>0$. In one direction use the finite $3/2$ visit conversion from GF-182. In the other, if transitions have density zero along a prefix subsequence, all but $o(N)$ phases on that subsequence lie within $2^{-L}$ of the circular seam for each fixed $L$: a nonconstant length-$L$ word uses one of at most $L-1$ nearby transitions. The discrepancy tends to one on this subsequence. The proportions of `01` and `10` differ by $O(1/N)$. Positive limsup density can be tested on dyadic endpoints by monotonicity and the factor-two spacing. Replacing limsup by liminf in the word criterion and requiring a deficit at every sufficiently large dyadic endpoint gives the corresponding $D^+<1$ equivalence. The lower density of nonneutral innovations is the equivalent criterion of GF-88. These tests still require an estimate on the actual word count. [Taylor orbit and conversion](../phase36/w1-log2-analytic-sol.md#2-what-the-signed-taylor-mean-can-detect) · [Innovation criterion](../phase30/log-two-innovations.md#3-nonneutral-events-and-discrepancy)

### A common rational translation with all three differences intact

Let $A_n^{T},A_n^{H},A_n^{Q}$ be the **unscaled** lower prefixes of the cap-one Taylor, $2\,\mathrm{atanh}(1/3)$ and Mercator $3,4$ paths of GF-182. Their cutoff indices, respectively, are $n+O(\log n)$, largest included odd index $(\log_3 2)n+O(\log n)$, and $(\log_3 2)n+O(\log n)$ and $n/2+O(\log n)$. For the middle path the summand indexed by odd $j$ is $2/(j3^j)$.

At every sufficiently large $s$, use all primes $9s/16<p<5s/8$ and shifts $s\le n\le s+J$ with $J=\lfloor s/32\rfloor$. In each denominator range that contains $p$, the only multiple is $p$ itself. The $4$-series contains none. These assertions follow from $5/8<\log_3 2$ (equivalently $3^5<2^8$), $33/64<9/16$ and $33/32<2(9/16)$. Fermat gives the three residues

~~~math
p(A_n^T,A_n^H,A_n^Q)\equiv (1/2,,2/3,,1/3)\pmod p.
~~~

In particular all three denominators and all three difference denominators have depth exactly one at each of these primes. Set $H=\prod p$ over the band and translate **every** prefix and the limit by $i/H$. Modulo each $p$, exactly three classes of $i$ are forbidden if all reduced denominators are to survive: they solve $i/(H/p)\equiv-1/2,-2/3,-1/3\pmod p$. The forbidden classes are independent of time. This translation retains all three real errors, all increments, all rational cross-path differences with their complete local principal parts, and all individual principal parts outside the band. Arbitrary specified finite integral precision outside the band can also be preserved by replacing $i/H$ by $Wi/H$, with $W$ a suitable integer prime to $H$.

In any arc of length $\ell$ in the starting phase $\{2^s(x+i/H)\}$ the number of admissible phases is

~~~math
\ell H\prod_{p\mid H}(1-3/p)+O(4^{\pi_H}),
~~~

where $\pi_H$ is the number of band primes. Inclusion–exclusion has one progression for each selection of a forbidden class at each chosen prime and bounded interval error per progression. The factor $2^s$ permutes the grid. The prime number theorem (**External input**) gives $\log H=(1/16+o(1))s$, $\pi_H=O(s/\log s)$, and the product tends to one. Thus even an arc of length a fixed positive multiple of $2^{-J}$ has an admissible phase for all sufficiently large $s$. Every length-$J$ binary word is realized at the same physical shifts with the exact rational data specified above. A phase in $[0,2^{-J}/64)$ gives complete agreement for the three clocks throughout the packet: their scaled errors are uniformly above $1/64$ and below one at late shifts. For the upper bound use the stopping proxies, and for the lower bound use the limiting per-path minimum of the Taylor and atanh errors and of the $3$-component of Q. When such a packet is chosen in a fixed dyadic scale interval of the offset-two Taylor path, the same translation also preserves its denominators and residuals. Its visit count is zero on the near-zero arc. Prescribing repetitions of `0011` gives at least $J/4-O(1+\log s)$ visits by the word decomposition.

This is a local obstruction with a single shared arithmetic translation for the entire packet. It shows that the exact denominators, cross differences, increments and retained principal parts cannot force a disagreement or a visit lower bound uniformly on these packets. In particular the common clock and difference arithmetic alone cannot force an entropy lower bound for the actual digit slice. The original seed is $i=0$ at each $s$. Whether it avoids the low-visit arcs at infinitely many scales is **Open**. [Three original clocks](../phase36/w1-log2-creative-sonnet.md#5-e4-a-provable-multi-clock-coupling-from-the-23-world)

## E4–E5. A fixed regrouping with a new independent clock

The positive identity $\ln2=\ln(3/2)+\ln(7/6)+\ln(8/7)$ supplies a fourth lower path $U$. Use positive Mercator terms at ratios $3$ and $8$, and **pairs** of consecutive alternating terms of $\ln(1+1/6)$ for the middle term. Each pair is positive. After $K$ terms or $K$ pairs, respectively, the three strict error proxies are

~~~math
\frac{3^{-K}}{2(K+1)},\qquad
\frac{36^{-K}}{6(2K+1)},\qquad
\frac{8^{-K}}{7(K+1)} .
~~~

Use in each component the least $K$ whose proxy, scaled by $2^n$, is at most $1/3$. The true error is asymptotic to the proxy in the first and last component, and to $6/7$ of the proxy in the middle. For the middle use $\int_0^{1/6} t^{2K}/(1+t)\,dt$, replace $(1+t)^{-1}$ by $6/7$, and bound the difference by $1/6-t$. All four paths are nondecreasing lower prefixes with scaled errors below one.

Write $u=n/2^k\in(1,8/7)$ and $\lambda=\log_2 3$. Use the existing atanh coordinate $z$, the fractional part of its real stopping root, and let $w$ be the fractional part of the real stopping root of the $36$-component. Set $q=(n-k)\bmod 6$. The four paths have an actual common limiting clock law $du\,dz\,dw\,\mathrm{Unif}\{0,\ldots,5\}$ over dyadic blocks (restrict and normalize $du$ on any chosen compact interval). At a physical shift the limiting update adds $(1/(2\lambda),1/(2+2\lambda),1)$ in $(z,w,q)$ and holds $u$ fixed. Indeed the real roots for the two nonperiodic clocks have the form $(n-\log_2 n)/\log_2 a+\mathrm{constant}+o(1)$, with $a=9,36$. The $o(1)$ is uniform on compact $u$-intervals. Gelfond–Schneider gives that $\lambda$ is transcendental, so $1,1/(2\lambda),1/(2+2\lambda)$ are rationally independent by clearing the denominators. On each class modulo 6, freeze the continuous drift in $u$ on small subintervals and sum each nonzero torus character by a geometric sum. This gives the stated law including parity for the existing Mercator $4$ clock.

For $a=H(z)=9^{z-1}>1/2$, the $3$-component of $U$ has threshold $2a/9$. The old $3$-component had threshold $2a/3$ on $1/2<a<3/4$ and $2a/9$ on $3/4<a<1$. Tightening the cap from $1/2$ to $1/3$ adds one stage on the first interval. For $q_3=q\bmod3$ the $8$-component threshold is $2^{q_3-3}3/(7u)$: its real stopping point is $(n-k+\log_2(9/(7u)))/3+o(1)$ and $0<\log_2(9/(7u))<1$ here. The $36$-component threshold is $(2/7)36^{w-1}$. In particular if $w<1/2$, the total is at most $2/9+3/14+1/21=61/126<1/2$.

Write $\omega_3(u)$ for the probability at fixed $u$ that the minimum of the original three thresholds exceeds $1/2$. The four-path zero-disagreement entropy ceiling at that slice is at most $\omega_3(u)\ln2/2$. Indeed the necessary mark set for the four paths has measure at most $\omega_3(u)/2$ by the independent $w$ cut. Use the GF-182 packet argument: a `10` must begin at an eligible mark, and finite runs of ones are isolated since Taylor has threshold $1/u>7/8$. The old three-path bound $\omega_3\ln2$ is the simple window upper bound, so the comparison concerns this bound and does not use the unknown exact three-path supremum. The GF-182 outward upper value $0.169415$ at $u=1.01$ yields $0.0847075$ on $1.01\le u<8/7$ by monotonicity of $\omega_3$.

Clock seams have zero measure. Equality of a digit phase with the new threshold also has zero mass in every stationary joining with these marks. To see this, apply recurrence to the equality graph. Return to it after $h$ shifts requires $2^h$ times the difference of the initial and advanced **unscaled errors expressed at the initial scale** to be integral. On each branch with a fixed stage increment in each component, this expression includes
$2^h(1-36^{-j})(2/7)36^{w-1}$, where $j\ge1$ for large $h$. The other terms are independent of $w$. The equality is therefore null in $w$ on each branch. Recurrence requires arbitrarily large $h$ on any positive-mass graph. The original three graphs are null by GF-182. The entropy upper bound consequently applies to a zero-disagreement empirical joining from the actual simultaneous paths, at almost every slice. An arithmetic lower bound for that joining is **Open**.

On a positive-length slice interval, a lower bound for the average of the conditional entropies that strictly exceeds the averaged ceiling in **every** empirical limit would imply a positive lower disagreement proportion there. Otherwise extract a limit along a subsequence with disagreement tending to zero and apply the ceiling, using the null equality graphs to pass the disagreement indicator to the limit. A lower entropy estimate for freely translated seeds does not give that hypothesis.

The same prime-band translation from E2 preserves the fourth reduced denominator and all its differences with the original three. In $U$ the $3$-component again contributes $1/3$ at the band primes. The middle component's largest term index is $(\log_6 2)n+O(\log n)$, and the $8$-component stops at $n/3+O(\log n)$. Both indices are below the band uniformly in the packet, so this extension introduces no new forbidden class. The near-zero arc gives complete agreement for all four because the $3$-component of $U$ alone has a limiting error bounded below by $1/9$.

There is still an open mark window where all thresholds exceed $1/2$. Take $2/3<a<7/10$, $q=5$, and $36^{w-1}>3/4$. The new error exceeds $4/27+3/16+3/14>1/2$. The old Mercator error is already above $1/2$ and so are Taylor and atanh. On a smaller window the margin is uniform. Use the GF-182 sparse-bit construction, with eligible marks thinned to one residue class modulo a large fixed spacing, and choose independent bits at the retained sites. The backward error inequality for lower prefixes handles preceding zeros. This yields positive entropy in an abstract full-agreement joining, with no inference about intrinsic entropy. For the original CR-07 fixed rays the density-one support, analytic-boundary and large-denominator obstructions of GF-182 still apply. The regrouping here changes the clock observable through a signed alternating pair. Neither this regrouping nor replacing it with faster integral convergence supplies the missing phase location. [CR-07 obstructions](../phase36/w1-log2-analytic-sol.md#5-the-fixed-cr-07-complementary-tail) · [Window entropy argument](../phase36/w1-log2-creative-sonnet.md#4-e3-families-and-the-window-measure)

## H1. Multiple factorial schedules and an additional restricted-denominator case

On the actual factorial truncation $S_i=U_i/i!$ let $u_i=(i+2)/((i+1)^2i!)$, $t_i=\lfloor-\log_b u_i\rfloor$, and use physical endpoints $H_i^{(r)}=r(\lfloor t_i/r\rfloor-1)$ for the radix $b^r$. At late stages set $A_r=\lfloor b^{H_i^{(r)}}S_i\rfloor$. In a tuple containing the $b$-schedule, if $d_r=H_i^{(1)}-H_i^{(r)}$ then

~~~math
d_r=(t_i\bmod r)+r-1,\qquad A_r=\lfloor A_1/b^{d_r}\rfloor .
~~~

For each actual Euler convergent $P_j/Q_j$, put $D_r=b^{H_i^{(r)}}P_j-Q_j A_r$. Then $b^{d_r}D_r=D_1+Q_j(A_1\bmod b^{d_r})$. Thus at a given stage all these signed defects are determined by the fine signed defect and its bounded-width anchor suffix. The same projection holds across the tuple for the true prefix anchors. Also, since adjacent Euler convergent columns are a unimodular integer basis, the mixed determinants $F_{i,j}=i!P_j-U_iQ_j$ at all convergent indices are integral linear combinations of their values at an adjacent pair, with the exact coefficients obtained from the column basis. Imposing the same-stage signed determinants across a tuple supplies no new independent state. A proof would still require a bound for the actual fine state at unbounded stages, or an independently justified real restriction on it. This projection does not exclude a constant tail of the fine rational source. [Guarded bracket and fixed-state recurrences](../phase34/factorial-residue-followup.md) · [Two-radix bound](../phase36/w1-classical-efg-sol.md#f2-non-dividing-powers-and-the-exact-conditional-counts)

There is a further unconditional result using prime **powers** in the Euler denominator criterion. If a prime $p\mid b$ has uniformly bounded valuation on the denominators of Euler convergents with unbounded next quotient, then

~~~math
\left|x-\frac{a}{m b^n}\right|>\frac1{3m^2 b^{2n}}
\qquad (1\le m\le b^n)
~~~

holds for all sufficiently large $n$, for $x=e$ or $1/e$ with its corresponding denominator sequence. In fact for any fixed $0<\gamma<2v_p(b)\ln p$ the same holds uniformly for integers $1\le m\le\exp(\exp(\gamma n))$. A reduced convergent denominator $q$ in the indicated class satisfies $q/(m b^n)\le p^{-nv_p(b)+O(1)}$. The general Euler lower bound $c/(q^2\log(2q))$ then suffices because $\log(2mb^n)=O(\exp(\gamma n))$. The Euler bound follows from the exact continued fraction error and next quotients $O(\log(2q))$, since $q$ grows at least geometrically with the convergent index. The convergents followed by 1 have error greater than $1/(3q^2)$. For other fractions apply Legendre. A period-$d$ block at shift $n$ with length $L\ge d$ then has $L\le n+2d+\log_b3$, using the repeating word denominator dividing $b^n(b^d-1)$, for every admissible $b^d-1$. In particular the completed constant-run bound applies.

For e the first odd prime with a root modulo $p$ but no root modulo $p^2$ among primes up to 97 is **79**. The exact recurrence $D_{k+1}=(4k+2)D_k+D_{k-1}$, $D_0=D_1=1$, has zero class $39\bmod79$. None of its 79 lifts modulo $79^2$ is zero. This is an exact finite certificate with periodic extension, since the zero set is periodic with step $p^a$ by the GF-183 antiperiod. Hence $v_{79}(D_k)\le1$ for every $k$, and every radix divisible by 79 is covered for e. In addition, unit primes beyond the earlier small lists include $17,19,23,29,37$ for e and $17,23,29,31,37$ for $1/e$, by the respective one-period tests. For $e^2$ the paired factorial and exponent-two conclusions of GF-183 still apply. The Euler denominator condition here concerns e and its reciprocal. It does not transfer to $e^2$ by squaring. [Euler recurrence and prime-power period](../phase36/w1-classical-efg-sol.md#f1-euler-triples-and-signed-factorial-residues) · [Paired factorial expansion of $e^2$](../phase36/w1-classical-efg-sol.md#bc-18-a-paired-factorial-theorem-for-the-actual-expansion-of-e)

## H2. Prime information for π and the complete Apéry shell code

At a native hexadecimal shift $n$ of the BBP path, let $m=m(n)=n+O(\log n)$, and take any prime $6m<p<7m$ with $p\equiv1\pmod4$. The unscaled prefix $A_m$ has the **same residue** $pA_m\equiv4\pmod p$ for every such prime. Only one BBP slot hits $p$. If $p=8j+1$, its value after multiplication by $p$ is $4\cdot 2^{-(p-1)/2}\equiv4$. If $p=8j+5$, the value is $-4\cdot 2^{-(p-1)/2}\equiv4$, by the quadratic character of 2. No second multiple fits in a slot denominator.

At the same physical binary shift $N=4n$, use a Bellard prefix with $\lceil N/10\rceil+1$ rows and the usual Machin formula with $2\lceil N/8\rceil$ terms in each arctangent. Their scaled real errors are $o(1)$ by the geometric tail bounds, and their odd slot denominators apart from the fixed bases 5 and 239 are $\le (1+o(1))N$ and $\le (1/2+o(1))N$ respectively. So neither prefix has a pole at these BBP primes. Both rational differences with BBP have exactly the same isolated principal parts. More explicitly their projection onto the indicated band is represented modulo integers by $4\sum_{p}1/p$. Multiplication by $16^n$ gives the corresponding common projection at the physical shift. A common translation at these primes preserving the BBP principal parts off the band and its denominator will introduce a pole in Machin and Bellard whenever it changes a band principal part. This is genuine transverse arithmetic on the actual prefixes. To estimate the true real crossing one still needs the joint real cancellation of this band projection with its complementary prime component. The size of the support or its identical numerators does not bound that cancellation. [BBP native calibration](../phase34/classical.md#1-π-at-native-hexadecimal-shifts) · [Bellard and BBP denominator laws](../phase18/reviews/classical-sources.md#the-bbp-and-bellard-denominators-f5)

For Apéry's constant write $S_M=\sum_{j\le M}5(-1)^{j-1}/(2j^3\binom{2j}{j})$. On the dyadic shell $u=M/2^k\in[1,2)$, the normalized residue $2^{3k+2}S_M$ has the stabilized $2$-adic limit $F(u)$ at each fixed shell coordinate, with inclusion of the term at its dyadic threshold. This follows from the all-precision step rule of GF-184 by taking $M=\lfloor 2^ku\rfloor$. If the canonical binary fractional parts of $u<v$ first differ at the $d$th bit, and there are $j$ ones in their common prefix (of length $d-1$), then

~~~math
v_2(F(v)-F(u))=3d-1-j .
~~~

The least-depth dyadic threshold between $u$ and $v$ is $a/2^d$, with $a$ odd, counted in $(u,v]$. For large $k$ its summand index is $a2^{k-d}$, the unique largest-valuation index in the difference interval. By GF-175 its summand gives the exact difference depth, with all others at least two valuation levels higher. Here $s_2(a)=2+j$, hence the displayed formula. At each precision the stabilized residue identifies its entire shell cell. Different cells cannot collide, since the least-depth threshold between cells has a surviving jump: a deeper threshold between a pair of fixed prefix endpoints has an additional binary cost of at least two per digit. Equivalently, split a binary prefix cell of accumulated cost $C=\sum(3-b_i)$ exactly when $2+C<t$. The number $A_t$ of realized residues modulo $2^t$ is the number of leaves of this tree. If $g_h$ counts jumps of valuation $h$, then

~~~math
\sum_{h\ge0} g_h z^h=\frac{z^2}{1-z^2-z^3},\qquad
A_t=1+\sum_{h<t}g_h .
~~~

In particular $A_t\asymp r^t$ for the positive root $r>1$ of $r^3=r+1$. This follows either from the recurrence or by assigning each child weight $r^{-2}$ or $r^{-3}$ according to its bit. At a leaf the accumulated cost is between $t-2$ and $t$ for $t\ge3$, and the leaf weights sum to one. This is information about the shell coordinate in a $2$-adic residue. It is separate from the real digit distribution of $\zeta(3)$.

An odd-prime refinement holds for $p>5$ and $p\le M<2p$ with $2M<p^2$: $p^3 S_M\equiv5/4\pmod{p^2}$. The other summands have denominator depth at most one by Legendre's formula. At $j=p$ use $\binom{2p}{p}=2\prod_{i=1}^{p-1}(1+p/i)\equiv2\pmod{p^2}$, from cancellation of reciprocal pairs modulo $p$. The GF-184 common translation $i/H$ preserves this second layer inside its erased band. Thus retaining that particular additional precision together with the complete stabilized binary shell still permits the translated real crossing placements of GF-184. [Binary difference depth](../phase35/classical-intersections.md#5-two-exact-refinements-for-quadratic-and-apéry-numerators) · [All-precision step rule and erasure control](../phase36/w1-classical-efg-sol.md#g2-all-fixed-binary-precisions-for-apéry-prefixes)

## H3. Return endpoints and the large-gap mass

For $\alpha\in\{\sqrt2,\sqrt3,\phi\}$ let $c=8,12,5$ respectively and $J_n=|v_n^2-c4^n|$, with $v_n$ the nearest odd integer to $2^n\sqrt c$. Let $\tau_i$ list the ground visits of $y_n=\{2^n\alpha\}$ and $G_i=\tau_{i+1}-\tau_i$. At $N=\tau_i$ the sine boundary term of GF-184 is uniformly bounded, so

~~~math
\log_2\sqrt c-\frac1N\sum_{n=1}^N\log_2(J_n/2^n)
\asymp \frac{i}{\tau_i}\qquad(N=\tau_i\to\infty).
~~~

The sum includes every shift through a return endpoint. In particular the lower limit of these geometric means is strictly below $\sqrt c$ iff $\liminf_i\tau_i/i<\infty$, equivalently $D^-(\alpha;2)<1$. The upper-limit version requires $\limsup_i\tau_i/i<\infty$ and gives $D^+<1$. Use GF-91's cover and seam-arc argument in each direction. A prefix subsequence with few ground visits has few phases away from the seam for each fixed margin, since each such phase reaches ground in a bounded number of shifts. Conversely a subsequence with discrepancy tending to one forces concentration in arbitrarily short arcs around the seam, using two consecutive phases in a short arc as in the GF-182 conversion. Maximal and minimal visit proportions can be measured at return endpoints up to vanishing rounding error because the count is constant between visits. Ridout's theorem (**External input**) lets the same geometric-mean equivalences run through all integer endpoints, because $-\log_2|\sin(\pi y_N)|/N\to0$. The endpoint restriction avoids that input. Neither formulation gives a bound for the mean over the return-sampled defects.

A short-gap cutoff that would enter a proof is the fraction of elapsed time in large excursions, $\tau_{i+1}^{-1}\sum_{j\le i}G_j\mathbf1_{G_j>L}$. If its limsup in $i$ is less than 1 for some fixed $L$, then the bounded excursions give positive lower visit density. Conversely positive lower visit density implies the limsup is less than 1 for some fixed $L$: $i\gg\tau_{i+1}$ and the number of long gaps is at most $\tau_{i+1}/L$. This criterion is weaker than return-normalized uniform integrability of $G_j$.

There is a phase-only obstruction even with $G_i=O(\log\tau_i)$. Take a binary number with isolated ones at positions $e_j$ whose gaps are $e_{j+1}-e_j=10+\lfloor\log_2(j+1)\rfloor$. For all sufficiently late markers the only visits for the $\sqrt2$ interval are at $e_j-2,e_j-1$, since the phases there tend to $1/4,1/2$ from above. For the $\sqrt3$ and $\phi$ intervals only $e_j-1$ qualifies. Thus for $\sqrt2$ a long positive-sign gap is always followed by a gap one. For $\sqrt3$ and $\phi$ the long incoming steps start with positive sign, so the restriction concerning negative signs is satisfied. The normalized elapsed mass in gaps longer than any fixed $L$ tends to one for each interval. The all-shift weight is bounded per marker as in GF-184. This verifies that the phase bounds and the sign-dependent gap spacing do not settle the elapsed-time criterion, even when the maximum gap is logarithmic. The control uses phase identities, with no quadratic integer norm constraints. The actual large-gap mass remains **Open**. [Ground intervals and cover](../phase30/pi-factorial-algebraic.md#4-square-root-defects-pell-starts-and-the-orbit-of-1) · [Weight and signs](../phase36/w1-classical-efg-sol.md#g3-exact-excursion-weights-and-a-sign-restriction)

## H4. Fixed benchmark scan and replay

The 50-entry roster was checked against GF-176–187. The directly affected classical paths are BC-01, BC-02, BC-04, BC-08, BC-09, BC-16–18, BC-22 and BC-44. The new denominator criterion adds genuine radices for BC-16 and BC-17. The binary phases for BC-23 ($\pi/4$) are a two-shift translate of those of BC-08 for all shifts from 2 onward. Thus an intrinsic binary discrepancy or word-frequency conclusion here would transfer to BC-23. The prime projection is a statement about representations. GF-176, GF-178 and GF-180–187 also concern the particular Euler, Lambert, squarefree or Stoneham inputs in the roster, including BC-29, BC-37, BC-39 and the reciprocal of BC-49. GF-187's single-cutoff equivalence for BC-29 still asks for a positive lower overshoot count. Reciprocal Stoneham distinctness gives no new distribution conclusion for the product BC-50. GF-177's rational-affine transfers and GF-179's shrinking-window inputs supply no prescribed principal part or digit statistic for the other roster entries. No benchmark status changes are established here.

Run `python3 -B scripts/phase37_log2_classical_sol.py`. The replay uses exact integers, `Fraction`, or outward dyadic bounds, and checks the prescribed paths and explicitly labeled translated controls. At $N=4096$ it gives 1,357 signed visits and the outward Taylor mean interval $[492835,492836]/10^6$. The common-prime packet tests both translated behaviors. The Apéry replay verifies 8,128 pair differences of shell coordinates and 21 residue cells modulo $2^{12}$. The results above are paper deductions with the stated inputs. The finite cutoff does not establish the dyadic mean, the fixed-radix factorial escape, or an intrinsic digit law.
