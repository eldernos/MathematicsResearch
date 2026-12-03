# Phase 43 Wave I — Numerators, exceptional cutoffs and classical digit windows

**Paper proof.** For the Phase 42 24-node approximants to $\ln 2$, cutoffs with reduced binary depth below $22n-22$ have upper natural density less than $10^{-6}$. The classical linear Legendre approximants to $\ln 2$ give $W_{\rm post}>1.27\log_2 q_n$ eventually and certify a linear number of distinct words in a moving binary block after clearing. The same digit argument applies to the Phase 42 approximants to $L(1,\chi_{-3})$ and gives explicit schedules in every prime-power radix.

Cross-provider AI review is not independent human peer review. **Paper proof**, **Finite certificate**, **Conditional**, **External input**, and **Open** distinguish the evidence below. The [exact replay](../../scripts/phase43_intrinsic_transfer_sol.py) uses integer and rational arithmetic, checks its AST and rejects nine negative controls. Historical priority for the digit applications is open. No classical irrationality measure or benchmark status is claimed here.

## 1. The actual numerator before clearing

**Paper proof.** Write each term as $c/(2^e d)$ with $d$ odd. For row $(k,j,h,w)$ of weight $w=w_0/w_1$ and index $m$, take $c=(-1)^{m-1}w_0j^m$, $e=km+v_2(mw_1)$ and $d=mw_1/2^{v_2(mw_1)}$. Use $M=\max e$, $L=\operatorname{lcm}d$ and $Z=\sum c2^{M-e}(L/d)$. Then $S=Z/(2^M L)$, and the actual reduced numerator and denominator are $A=Z/g$, $Q=2^ML/g$ for $g=\gcd(Z,2^ML)$. If the cutoff advances, put $\Delta$ for the terms added, with multiplicity. Then

$$
Z'=2^{M'-M}(L'/L)Z+\sum_\Delta c\,2^{M'-e}(L'/d).
$$

This computes $Z'$ modulo any test modulus provided the needed old residue is supplied. The binary-primary residue $U=ZL^{-1}\bmod 2^M$ advances without the odd lcm:

$$
U'=2^{M'-M}U+\sum_\Delta c2^{M'-e}d^{-1}\pmod{2^{M'}}.
$$

The other coordinate $V=Z(2^M)^{-1}\bmod L$ advances by $V'=(L'/L)V+\sum_\Delta c(L'/d)(2^e)^{-1}\bmod L'$. Both formulas follow by multiplying the integer recurrence by the indicated unit. Only terms with $e>M-r$ enter $U\bmod 2^r$. At shift $0\le j\le M$, set $B=2^{M-j}$. The real floor modulo $2^s$ is

$$
\lfloor 2^jS\rfloor\bmod 2^s=\left\lfloor\frac{Z\bmod (2^s B L)}{B L}\right\rfloor .
$$

Equivalently the phase is the sum modulo one of $U/B$ and $(2^jV\bmod L)/L$. Before reducing this sum, the carry from the fractional parts is exactly $(U\bmod B)L+(2^jV\bmod L)B\ge BL$. These equalities use high bits of $U$ for early floors and low bits for reverse valuation tests. They include any cancellation in the reduced rational and also hold when $L=1$. Writing $e(t)=\exp(2\pi i t)$, the harmonic at $j$ is $e(kU/B)e(k2^jV/L)$. The expression works on incomplete orbits. A bound on the second factor's sum alone gives no bound on the product.

**Paper proof — common translation.** If all reduced depths $a_i>P$, translate every rational in a family by $t/2^P$, $0\le t<2^P$. The change of reduced numerator is $t2^{a_i-P}q_i$. It preserves the numerator's unit status at every denominator prime, the odd CRT coordinate and the low $a_i-P$ binary-primary bits. All rational differences, common-denominator relative numerators, and all phases and relative floors at shifts $j\ge P$ stay fixed. At earlier shifts relative floors may change with the carry even though exact rational differences stay fixed. If the target is translated too, all signed errors are fixed and its leading $P$-bit word takes every value. This extends BA-127 to simultaneous difference data. The absolute modular floor formula above can break the symmetry. An arbitrary translated rational need not be a truncation of the logarithm identity.

For a first-harmonic obstruction, choose the translation that gives one specified approximant the leading word $0^P$. For $0\le j\le P-g$ its phases are then in $[0,2^{-g})$. The harmonic mean over these shifts is within $2\pi 2^{-g}$ of one, with all the post-clearing and relative numeral data fixed as above. Thus those data alone cannot enforce a saving even on nearly the whole observed prefix.

**Open.** Prove cancellation of the actual coupled two-factor harmonic sum, or control the real floor and carry at enough shifts. Small differences between successive approximants couple their phases and, away from boundaries, their floors. The coupling alone supplies no distribution estimate for the common phase. [Phase 42 masking](../phase42/w1-intrinsic-transfer-gemini.md)

## 2. Exceptional cutoffs for the 24-node and 12-node families

**Paper proof.** Use the 24-node rows of Phase 42 with cutoffs $hn$. For $kh=22$, the terms at indices $ht$ form the complete layer $E(t)/(2t2^{22t})$, where $E(t)=\sum_{kh=22}(2/h)w(-1)^{ht-1}j^{ht}$. The $k=11,h=2$ rows at odd index $m$ form the layer $H(m)/(m2^{11m})$, where $H(m)=\sum_{(k,h)=(11,2)}wj^m$. Other terms have depth at most $21n+\lfloor\log_2(2n)\rfloor$. The Phase 42 congruences give $E(t)\equiv4\pmod8$ for even $t$ and $v_2(E(t))=3+v_2(t-\xi)$ for odd $t$, with one odd $2$-adic root $\xi\equiv7\pmod8$. The lift comes from $E(t+2^s)-E(t)\equiv2^{s+3}\pmod{2^{s+4}}$ for odd $t$ and $s\ge1$. By repeated squaring, the summands contributing odd normalized differences are precisely the rows with $kh=22$, $w$ odd and $j\equiv\pm3\pmod8$. There are three such rows, with $j=-11,11,21$. Also $H(1),H(3)\equiv8\pmod{16}$ and odd bases have fourth power 1 modulo 16. The complete layers have depth $22t+1+v_2(t)-v_2(E(t))$, and the odd-index layer at $m=2t-1$ has depth $22t-14$. [Phase 42 layer proof](../phase42/w3-cross-track-exploitation-astra.md) · [24-node data](../phase42/w1-rep-search-sol.md)

Let $e$ be the largest even integer at most $n$. Discard $n$ when $v_2(e-2j)\ge44j+1$ for some $j\ge1$ with $e-2j>0$. This costs upper density at most $2/(2^{45}-2)$ because each $j$ tests two translates of a progression modulo $2^{44j+1}$. Below $X$ only $O(\log X)$ tests can be nonempty, which bounds the total rounding error. Outside this set every earlier even layer has depth at most $22e-1$, since $v_2(e-2j)\le44j$. For even $n$ this leaves the endpoint as unique maximum. For odd $n$ the possible maxima have depths

$$
22n-23+v_2(n-1),\qquad 22n+1-v_2(E(n)),\qquad 22n-14.
$$

Earlier odd complete layers have depth at most $22n-47$. Earlier odd-index layers have depth at most $22n-36$, and the submaximal-node bound is eventually below $22n-22$.

- For $n\equiv3\pmod4$, the even predecessor has depth $22n-22$. The only tie at the top occurs at $v_2(E(n))=15$, namely $n\equiv3567\pmod{8192}$. Scale the tied pair by $2^{22n-14}$ to get $G(n)=E(n)/(2^{15}n)+H(2n-1)/(8(2n-1))$. A change of $n$ by $2^s$, $s\ge13$, changes $G$ by an element of valuation exactly $s-12$. The change in the $E$ numerator has that valuation after division. The inverse denominators contribute at valuation at least $s$, and before division by 8 the change in $H$ has valuation at least $s+3$ by squaring. A unique lifted class makes $G\equiv0\pmod{2^8}$, namely $151023\bmod 2^{20}$. Else the tied sum still exceeds depth $22n-22$.
- For $n\equiv1\pmod4$, $v_2(E(n))=4$. The only top tie is $v_2(n-1)=20$, namely $n\equiv1+2^{20}\pmod{2^{21}}$. Scale by $2^{22n-3}$ to get $J(n)=E(n)/(16n)+E(n-1)/(4u)$ with $u=(n-1)/2^{20}$ odd. A change by $2^s$, $s\ge21$, changes $J$ by an element of valuation exactly $s-20$ from the change of $u^{-1}$ and the fact $E(n-1)/4$ is a unit. The other terms have higher valuations by the power congruences. The remaining layers have depth at most $22n-14$ eventually. Unless $J\equiv0\pmod{2^{11}}$ the reduced depth is at least $22n-13$. The unique lifted class is $1053818881\bmod 2^{31}$.

The two residues follow by retaining the zero child at each lift. Unique maxima have depth at least $22n-14$. This bounds the upper density of $a_n<22n-22$ by $2^{-20}+2^{-31}+2/(2^{45}-2)<10^{-6}$. The Phase 42 exceptions $n=2^k+2$, $k\ge46$, change the endpoint law and still have linear positive overhang.

For 12 nodes, the deepest group has $k=8$, cutoff $24n$, weights $(-18,174,-360)$ and bases $(-3,-1,5)$. Its coefficient sum at index $m$ has valuation at least two, exactly two for even $m$, by reduction modulo 4 and 8. The endpoint depth is $192n+v_2(n)+1$. The other nodes cost at most $180n+\lfloor\log_2(24n)\rfloor$. A contender at $24n-i$ requires $v_2(24n-i)\ge8i+3+v_2(n)$, forcing $i=8j$ and $v_2(3n-j)\ge64j+v_2(n)$. This forces $v_2(j)=v_2(n)$ and is equivalent to $3n\equiv j\pmod{2^{64j+v_2(j)}}$. The endpoint law holds eventually off the union of these classes with $1\le j<3n$. For $n\le N$, a positive $3n-j$ in this class is at least $2^{64j}$, so only $O(\log N)$ classes contribute. Counting each progression with an error of at most one gives upper natural density at most $\sum_{j\ge1}2^{-64j}=1/(2^{64}-1)$.

At the odd cutoff $n=(2^{65}+1)/3$, one has $v_2(3n-1)=65$, so $n$ lies in the corrected class for $j=1$. The layer at $m=24n-8=2^{68}$ has depth $8\cdot2^{68}+66=192n+2$, one more than the endpoint. All earlier layers have $m<2^{68}$ and $v_2(m)\le67$. The seven intervening layers have $v_2(m)\le2$, and the bound for the other nodes is strictly below the endpoint depth at this cutoff. The unique maximum thus gives reduced depth $192n+2$, also checked by modular arithmetic in the exact replay.

**External input.** The established precision and full odd-denominator laws give $P_n=14n+\log_2 n+O(1)$ and $\ln q_n=n+o(n)$ for 24 nodes, and $P_n=120n+\log_2 n+O(1)$ and $\ln q_n=12n+o(n)$ for 12 nodes. The odd rates use the prime number theorem and hold even along exceptional sequences in these fixed schedules. [24-node law](../phase42/w1-rep-search-sol.md) · [12-node law](../phase41/w1-log-frontiers-rays-astra.md)

**Open.** No infinite favorable schedule follows. The binary-primary sum must cancel roughly $8n$ places for the flagship or $72n$ for 12 nodes. Test $U\equiv0\pmod{2^{M-\lfloor P_n\rfloor+H}}$ for depth at most $\lfloor P_n\rfloor-H$ when $0\le H\le\lfloor P_n\rfloor<M$. A genuinely favorable subsequence requires sufficient cancellation after adding all layers, recurrence of such cutoffs, and an independent estimate on the odd orbit in the resulting $P_n-a_n$ horizon. The progressions give upper density bounds only.

## 3. Seven representations on one target

**Paper proof.** Let $f_i=\lfloor2^jS_i\rfloor$ and let $[l_i,u_i]$ contain $2^j(x-S_i)$. Projecting out the fractional parts of the approximants, the real $T=2^j x$ must lie in the intersection of $[f_i+l_i,f_i+1+u_i)$ over $i$. This is exact for these data, since every point of each interval is the sum of a point of $[f_i,f_i+1)$ with an error in $[l_i,u_i]$. Its two endpoints come from at most two rows. A larger menu can find more shifts, but a floor-only certificate at one shift has at most two defining rows. Splitting the intersection by $F=\lfloor T\rfloor$ gives the joint correction states $F-f_i$ and a union of fractional-part intervals. Across consecutive shifts require $F_{j+1}\in\{2F_j,2F_j+1\}$. For finite shifts and nonempty allowed half-open dyadic cells, the resulting graph rejects a candidate word if no path is consistent with the projected data. To test feasibility of a full path, intersect the real intervals after scaling back to a common shift as well. With exact approximant phases, one can instead directly intersect $2^j S_i+[l_i,u_i]$.

For a reduced rational $y=p/D$, each index with $y\ne S_i$ gives

$$
|x-y|\ \ge\ \operatorname{lcm}(D,Q_i)^{-1}-\sup |x-S_i|.
$$

Use the largest valid row bound for that candidate, skipping coincident rationals. A necessary condition for a strictly positive bound from row $i$ is $Q_i\sup|x-S_i|<1$. This follows from spacing on the common denominator grid and the triangle inequality.

**Finite certificate.** Over $16\le j\le360$, try cutoffs within five of $j-\lfloor\log_2 j\rfloor$ for Taylor and CC-01. For the node families use anchors $\lfloor j/s\rfloor$ with $s=(96,120,120,120,14)$ and radius two, restricting all cutoffs to positive integers. Use the short four-node schedule with last cutoff $10n$. Keep errors wholly in $[1/4,3/4]$ or $[-3/4,-1/4]$. The verifier encloses each error using twelve extra terms per row and the integral remainder $(-1)^m\int_0^x t^m/(1+t)\,dt$. For the menus adding Taylor, CC-01, 4, 6, 12, 13 and 24 nodes in that order, the counts of distinct certified shifts are $56,94,94,94,94,94,97$. Eight certified shifts in the final menu have retained errors of both signs. No shift retains all seven families under that calibration, and every certificate has a two-row witness. The certified phase interval $[1/4,3/4)$ forces the next two binary digits to differ.

The full family has a common 115-bit prefix with the target at Taylor and CC-01 cutoff 120 and node cutoffs $\lceil120/s\rceil$. At these cutoffs each reduced denominator times the lower bound on absolute error exceeds one, so no choice of the test denominator can give a positive lcm bound from any of the rows. The rational enclosures and the common-prefix comparison use the same target and shift.

**Conditional.** If calibrated transition certificates have lower density $\delta>0$ in all sufficiently large prefixes, then $D^+(x;2)\le1-\min(1/4,\delta/2)$. Indeed each certified phase $y$ has $\|2y-y\|\ge1/4$. An interval of length less than $1/4$ misses at least one member of each certified neighboring pair and a shift belongs to at most two pairs. Longer intervals have positive discrepancy at most $3/4$. A deficit over length at most $3/4$ is at most $3/4$. For a longer interval, its complementary arc has length less than $1/4$, so the interval contains at least one member of each certified neighboring pair and has mass at least $\delta/2-o(1)$. It remains open whether the floor test certifies such a density or rejects a candidate low-complexity language uniformly.

## 4. Local digit theorem from a graded rational approximation

**Paper proof.** In radix $b$, let $a$ be the least integer for which $b^a$ clears the part of the reduced denominator $Q$ supported on primes of $b$. Write $q$ for the remaining factor, $\epsilon=|x-S|$ and $P=-\log_b\epsilon$. Assume $q>1$. All shifts in $[u,v]$ satisfying

$$
u\ge a,\qquad b^{v-u}\le q,\qquad 4q\epsilon b^v\le1
$$

have distinct length-$k$ words of $x$ when $b^k\ge2q$. After clearing, equality of two rational residues would require $q\mid b^{|j-j'|}-1$, impossible under the middle bound. Thus their circle distance is at least $1/q$. The two displacements have sum at most $1/(2q)$, while two phases in the same half-open cylinder have distance strictly less than $b^{-k}\le1/(2q)$. No orbit completion or carry agreement enters the argument. For a particular gap $j'-j>0$, the stronger exact test uses $\|A'b^{j-a}(b^{j'-j}-1)/q\|$ for the residue $A'/q$ at clearing, and compares it to $b^{-k}+\epsilon(b^j+b^{j'})$.

For a prime-power radix, $a+\log_b q\le\log_bQ+1$. Thus a usable count of consecutive shifts from clearing is at least $\min(\log_b q,P-\log_b Q)-O_b(1)$. There is also a lower bound on denominator growth when consecutive approximants differ. If $|x-S_n|\le\exp(-\sigma n+o(n))$ and $Q_n\le\exp(\gamma n+o(n))$, rational spacing gives $\ln Q_n\ge(\sigma-\gamma)n-o(n)$, since $Q_nQ_{n+1}|S_n-S_{n+1}|\ge1$. This estimate is available on any subsequence, using the full sequence at the neighboring index. When $a_n=O_b(\log n)$ and $\sigma>\gamma$, it gives $\ln q_n=\Theta(n)$. The word exclusion therefore extends to a linear number of consecutive starting positions with $k=\Theta(n)$. The growing word lengths and moving starting positions give a local complexity result.

For **BC-24** write $R=2+\sqrt3$. GF-268 gives $\sigma=4\ln R$, $\gamma=2\ln R+2$, distinct consecutive rational values and binary $a_n=O(\log n)$. The positive slack $2\ln R-2$ gives exponential lower growth of $q_n$. The stronger GF-268 comparison $W_{\rm post}>1.136\log_2q_n$ then certifies at least $0.136\log_2q_n-O(1)$ consecutive starting positions from $a_n$ with mutually distinct length-$\lceil\log_2(2q_n)\rceil$ words. The pair-specific residue can exclude additional collisions. [GF-268 proof](../phase42/w1-intrinsic-transfer-gemini.md)

**External input.** The global run and transition results use irrationality measures. Hata's Theorem 1.2 gives the measure $4.601579\ldots$ for $\pi/\sqrt3$, which also bounds the irrationality exponent of $L(1,\chi_{-3})=\pi/(3\sqrt3)$ by invariance under nonzero rational scaling. [Hata, Theorem 1.2, p. 337](https://matwbn.icm.edu.pl/ksiazki/aa/aa63/aa6344.pdf#page=3)

For every prime $p$, choose $n=p^j$ if $p\ne5$ and $n=2p^j$ if $p=5$. With $R_m(s)=P_m(2s-1)$, one has $R_{hp^j}(s)\equiv R_h(s)^{p^j}\pmod p$. In fact Rodrigues' formula yields $\sum_k\binom mk^2 s^k(s-1)^{m-k}$, and the congruence follows from $(1+X)^{p^j}\equiv1+X^{p^j}$. Modulo $s^2-s+1$, the remainders of $R_2$ and $R_4$ are $-5$ and $51$. The constant remainder $A_n$ of $R_{2n}$ is therefore a unit at $p$ along the stated schedule. Since $Q_n\mid 2A_n\operatorname{lcm}(1,\ldots,2n-1)$, one has $a_n=O_b(\log n)$ in radix $p^f$ on this schedule. The same denominator lower bound and local word theorem apply. The schedule has zero index density for odd $p$. In binary the bound holds at every index because $\binom mk^2\equiv\binom mk\pmod2$ gives $R_m(s)\equiv(2s-1)^m\equiv1\pmod2$, so $A_n$ is always odd. The argument leaves a linear-size asymptotic window for simultaneous clearing at multiple radix primes open.

**Finite certificate.** At BC-24 step 18, binary precision floor 136 and depth 4 give 33 certified distinct consecutive length-100 words from shift 4. In bases 3, 4, 5 and 10 the analogous counts and lengths are $(21,66),(17,50),(15,43),(9,29)$ at clearing shifts $0,2,2,4$. All tested target floors are certified by rational intervals.

### 4.1. Linear Legendre approximants to ln 2, ln 3 and ln 10

**Paper proof.** Let $w>u\ge1$ be coprime integers, $d=w-u$, and $H=(\sqrt w+\sqrt u)^2$. Divide $d^nR_n(s)$ by $s+u/d$, writing it as $A_n+(s+u/d)B_n(s)$. Synthetic division gives integer coefficients and $|A_n|=\sum_k\binom nk^2u^k w^{n-k}$ by the binomial expansion. The sum lies between $H^n/(n+1)$ and $H^n$ by Cauchy–Schwarz. Put $S_n=-\int_0^1B_n(s)ds/A_n$, so $Q_n\mid |A_n|\operatorname{lcm}(1,\ldots,n)$. Rodrigues' formula and integration by parts give

$$
|A_n|(\ln(w/u)-S_n)=\int_0^1\frac{d}{u+ds}
\left(\frac{d^2s(1-s)}{u+ds}\right)^n ds>0.
$$

The factor in parentheses has maximum $d^2/H$ at $\sqrt u/(\sqrt u+\sqrt w)$ by differentiation. Restricting to an interval of size $n^{-1/2}$ about this interior maximum gives the matching exponential lower bound up to a polynomial factor. Hence the precision in nats is $2n\ln(H/d)+O(\ln n)$. For $u,w$ of opposite parity, $A_n$ is odd and binary $a_n\le\lfloor\log_2 n\rfloor$. For $d=1$, the integrals decrease strictly with $n$ and $|A_n|$ is nondecreasing by its binomial sum. Thus the errors strictly decrease. The logarithm approximants are the classical linear Legendre construction of Alladi–Robinson, *Legendre polynomials and irrationality*, J. Reine Angew. Math. 318 (1980), 137–155. Beukers used the same shifted Legendre integration method in *Legendre polynomials in irrationality proofs*, Bull. Austral. Math. Soc. 22 (1980), 431–438. [Beukers](https://doi.org/10.1017/S0004972700006742) · [Marcovecchio's Rhin–Viola method for ln 2](https://www.impan.pl/shop/publication/transaction/download/product/82234)

**External input.** By the prime number theorem, $\ln\operatorname{lcm}(1,\ldots,n)=n+o(n)$. For $\ln 2$ take $(u,w)=(1,2)$. Then $\sigma=2\ln H$, $\gamma=\ln H+1$, and $\sigma>\gamma$. Also $W_{\rm post}>1.27\log_2q_n$ eventually, since $73\ln H>127$ and $a_n=O(\log n)$. For the comparison use $H>29/5$, $\exp(1)<68/25$, and $(29/5)^{73}>(68/25)^{127}$. The local theorem gives at least $0.27\log_2q_n-O(1)$ distinct consecutive length-$\lceil\log_2(2q_n)\rceil$ words from shift $a_n$. At step 18, the replay gives precision floor 91, depth 3 and 28 words of length 61.

For $\ln 3$ use $\ln 2+\ln(3/2)$, and for $\ln 10$ use $3\ln 2+\ln(5/4)$. Both legs share the same lcm and their $A_n$ are odd. Both errors are positive and the $\ln 2$ leg is slower. The combined precision slope is $2\ln H_{1,2}$ in nats, depth is $O(\log n)$ in binary and the full log-denominator slope is at most $1+\ln H_{1,2}+\ln H_{u,w}$ with $(u,w)=(2,3)$ or $(4,5)$. Both windows are strictly positive and linear in binary. The full upper bounds leave the graded comparison $Q_n\epsilon_n\to0$ open for these pairs.

## 5. Other classical approximants

### 5.1. Even Legendre sections for BC-25, BC-26, arctangent and pi

**Paper proof.** Put $X(c,m)=m\int_0^1dt/(c-t^2)$ for integral $c>1$ or $c<0$. The pairs $(2,1),(3,2),(-4,-2)$ give BC-25, BC-26 and $\arctan(1/2)$ by direct integration. The pair $(-9,-3)$ gives $\arctan(1/3)$, and the tangent addition formula gives $\pi=4(X(-4,-2)+X(-9,-3))$. Divide $4^n P_{2n}(t)=A_n+(t^2-c)B_n(t^2)$ in $\mathbb Z[t^2]$. The approximant is $S_n=m\int_0^1 B_n(t^2)dt/A_n$ and $Q_n\mid |A_n|\operatorname{lcm}(1,3,\ldots,2n-1)$.

For even $c$, $Q_n$ is odd. The coefficient of $t^{2k}$ in $4^nP_{2n}(t)$ is $(-1)^{n-k}\binom{2n}{n-k}\binom{2n+2k}{2n}$, of valuation $s_2(n-k)+s_2(k)$ where $s_2$ denotes binary digit sum. This follows from $v_2(h!)=h-s_2(h)$. All coefficients are divisible by $2^{s_2(n)}$ and the constant has exactly that valuation. At even $c$ the remainder has the same valuation, the quotient retains the common factor, and the integration denominators are odd.

Let $z=\sqrt c$ for $c>1$ or $z=i\sqrt{|c|}$ for $c<0$, and $s=\sqrt{z^2-1}$ positive real or positive imaginary, respectively. Write $R=|z+s|$. Use the Laplace integrals

$$
P_j(z)=\frac{1}{\pi}\int_0^\pi(z+s\cos\theta)^j d\theta,\qquad
\int_{-1}^1\frac{P_j(t)}{z-t}dt=2\int_0^\infty(z+s\cosh v)^{-j-1}dv.
$$

The first follows by summing the generating series under the integral near zero and evaluating the elementary cosine integral. For the second, write $J_j$ for the right-hand integral without the factor 2. The substitution $\tanh(v/2)$ gives $J_0=\frac12\int_{-1}^1dt/(z-t)$ for $z>1$. Integrate the derivative of $\sinh v/(z+s\cosh v)^{j+1}$. The boundary term at infinity is $1/s$ for $j=0$ and zero for $j\ge1$. This gives $J_1=zJ_0-1$ and $(j+1)J_{j+1}=(2j+1)zJ_j-jJ_{j-1}$. The left-hand integrals divided by two satisfy the same recurrence by the Legendre polynomial recurrence and $\int_{-1}^1P_j(t)dt=0$ for $j\ge1$. Analytic continuation to the first quadrant and continuity at positive imaginary $z$ give the stated values. The integrals there converge locally uniformly since $z$ and $s$ have nonnegative real and imaginary parts and $s$ stays away from zero near the boundary point.

For $j=2n$, the first integrand has a constant phase because it is an even power of a real or purely imaginary quantity. The second also has constant phase for either specified $z$. The first integral has its maximum magnitude at $\theta=0$, the second at $v=0$. The full integral bounds and intervals of length $n^{-1/2}$ at these endpoints give the exponential sizes up to polynomial factors. Use the evenness identity

$$
\int_{-1}^1\frac{P_{2n}(t)}{c-t^2}dt=z^{-1}\int_{-1}^1\frac{P_{2n}(t)}{z-t}dt .
$$

Dividing this error form by $P_{2n}(z)$ gives

$$
\ln|A_n|=n\ln(4R^2)+O(\ln n),\qquad
-\ln|X(c,m)-S_n|=4n\ln R+O(\ln n)
$$

for $m\ne0$. The geometric-kernel series used for comparison has error exponent $\ln|c|$ per term and denominator budget $\ln|c|+2$ per term from $|c|^n$ and the odd index lcm.

**External input.** The prime number theorem gives the full Legendre denominator budget $\ln(4R^2)+2$ per step. Its ratio to precision is smaller than the geometric-kernel budget per nat for $c=2,3,-4$. Indeed $R^2>|c|$ and $4\ln R>\ln4$ give $1/2+(\ln4+2)/(4\ln R)<1+2/\ln|c|$. BC-25 and arctangent have zero binary clearing depth. For BC-26 the odd lcm gives $a_n\le n\log_2(4R^2)+O(\log n)$ and $R>2$, so the binary window is linear and positive.

For $\pi$ the same-index sections share the odd lcm. The $c=-4$ leg is slower, with $R_4=2+\sqrt5$, while $R_9=3+\sqrt{10}$ for the other leg. Its binary depth is at most $n\log_2(4R_9^2)+O(\log n)$ because the slow leg has odd denominator. The inequality $R_4^4>4R_9^2$ follows from $R_4>4$, $R_9<7$. Hence the binary post-clearing window is positive and linear. The full cost upper bound per nat $(\ln(4R_4^2)+\ln(4R_9^2)+2)/(4\ln R_4)$ is below the raw two-series budget $(\ln36+2)/\ln4$, using $R_4<5$, $R_9<7$ and $19600<36^4$. These bounds do not establish irrationality-grade estimates for the quadratic families. The exact step-18 denominators give $Q\epsilon<1$ for BC-26 and arctangent. This is a finite certificate.

### 5.2. Apéry sequences, exponential Padé and Cahen

**External input.** For Apéry's rational approximants $B_n/A_n$ to $\zeta(r)$, $r=2,3$, use $A_n\in\mathbb Z$, $2D_n^r B_n\in\mathbb Z$ for $D_n=\operatorname{lcm}(1,\ldots,n)$, and $B_n/A_n\to\zeta(r)$. The recurrences are $(n+1)^rY_{n+1}=C_r(n)Y_n+(-1)^r n^rY_{n-1}$ with $C_2=11n^2+11n+3$ and $C_3=34n^3+51n^2+27n+5$. Initial pairs $(A_0,A_1)$ and $(B_0,B_1)$ are $(1,3),(0,5)$ and $(1,5),(0,6)$ respectively. [Apéry's original note](https://numdam.org/book-part/AST_1979__61__11_0/) · [Beukers' integral proof](https://doi.org/10.1112/blms/11.3.268) · [Rhin–Viola on ζ(2)](https://www.numdam.org/item/AIF_1993__43_1_85_0/)

**Paper proof.** The ratios $A_{n+1}/A_n$ stay above 2 by induction. The induced ratio maps are contractions there with derivative magnitude at most $1/4$, and converge to the limiting maps with fixed points $R_2=(11+5\sqrt5)/2$ and $R_3=17+12\sqrt2$. Thus $\ln A_n=n\ln R_r+o(n)$. The determinant $B_nA_{n-1}-B_{n-1}A_n$ is $5(-1)^{n-1}/n^2$ or $6/n^3$ by induction. Summing successive differences to the limit gives error $\exp(-2n\ln R_r+o(n))$. The first difference controls this rate since the magnitude ratios tend to $R_r^{-2}<1/2$, including for $r=2$ with alternating signs. The prime number theorem gives full log-denominator slope at most $\ln R_r+r<2\ln R_r$. Thus $6B_n/A_n$ for $\pi^2$ and $B_n/A_n$ for $\zeta(3)$ have positive linear post-clearing windows in every prime-power radix.

**Paper proof.** For $t\in\{1,-1,2\}$ use the diagonal exponential Padé polynomials $D_n(t)=\sum_{k=0}^n(2n-k)!(-t)^k/((n-k)!k!)$ and approximants $D_n(-t)/D_n(t)$. Repeated integration by parts gives

$$
D_n(t)e^t-D_n(-t)=\frac{(-1)^n t^{2n+1}}{n!}\int_0^1 e^{(1-u)t}u^n(1-u)^n du.
$$

In this integration the terms with derivative order below $n$ vanish at both endpoints. At order $n+j$ the derivative at zero is $(-1)^j\binom nj(n+j)!$ and the derivative at one is $(-1)^{n+j}$ times its value at zero. This yields the displayed polynomial identity. For fixed $t$, $D_n(t)/D_n(0)\to e^{-t/2}$ since the normalized coefficient of $(-t)^k/k!$ is $\prod_{j=0}^{k-1}(n-j)/(2n-j)$, bounded by one and converging to $2^{-k}$. The integral without the exponential term is $(n!)^2/(2n+1)!$. Consequently the log-precision is $2n\ln n+O_t(n)$ and the full log-denominator is at most $n\ln n+O_t(n)$. This gives $W_{\rm post}\ge n\log_b n-O_{b,t}(n)$ in prime-power radices.

**Paper proof.** For Cahen let $d_0=1$, $d_{n+1}=d_n(d_n+1)$ and use the alternating partial sums $A_n/d_n$. The raw numerators satisfy $A_{n+1}=(d_n+1)A_n+(-1)^{n+1}$. Here $A_n$ is a unit modulo $d_{n-1}+1$ and $A_n\equiv(d_{n-2}+1)A_{n-2}\pmod{d_{n-1}}$. Hence $g_n=\gcd(A_n,d_n)=(d_{n-2}+1)g_{n-2}$. From $\ln d_{n+1}=2\ln d_n+O(1/d_n)$, the normalized contributions to $\ln g_n/\ln d_n$ converge to $4^{-1},4^{-2},\ldots$ with a geometric majorant. Thus $\ln Q_n=(2/3+o(1))\ln d_n$. The alternating error has magnitude asymptotic to the first omitted term, giving $P_n=(2+o(1))\log_b d_n$. Each prime dividing $d_n$ has constant valuation at all later indices since $d_n+1$ is then a unit. So $a_n=O_b(1)$ in all integer radices and $W_{\rm post}=(3+o(1))\log_b q_n$. This radix comparison agrees with the classical approximation order. Sparse cutoff scales still require a coverage argument to support a long-prefix digit theorem. [Sondow on Cahen and alternating series](https://arxiv.org/abs/2009.14644) · [Earlier Cahen laws](../../docs/results.md#gf-195)

### 5.3. Reciprocal Fibonacci, algebraic irrationals and Euler's constant

**External input.** Use Gosper's rational accelerated series for $\sum_{n\ge1}1/F_n$ with Arndt's corrected upper Lucas index. Its $n$th term starting at zero is

$$
\frac{(-1)^{n(n-1)/2}(F_{4n+3}+(-1)^nF_{2n+2})}
{F_{2n+1}F_{2n+2}\prod_{i=0}^n L_{2i+1}} .
$$

Here $F_j$ are Fibonacci numbers and $L_j$ Lucas numbers. [Arndt, equation (4)](https://arxiv.org/abs/1202.6525) · [Duverney's irrationality proof and André-Jeannin attribution](https://ems.press/content/serial-article-files/44986?nt=1)

**Paper proof.** Binet's formulas give term magnitude $\exp(-n^2\ln\varphi+O(n))$ for $\varphi=(1+\sqrt5)/2$ and successive magnitude ratio $O(\varphi^{-2n})$. Indeed the normalized Lucas product is bounded above and below by absolute summability of its correction terms, and the other factors are asymptotic to constant multiples of powers of $\varphi$. Thus the first omitted term gives $P_N=N^2\log_b\varphi+O(N)$. A common denominator is $\operatorname{lcm}_{0\le n\le N}(F_{2n+1}F_{2n+2})\prod_{i=0}^N L_{2i+1}$. Bounding the lcm by a product yields $\ln Q_N\le3N^2\ln\varphi+O(N)$. This replaces the growing full cost per nat for raw Fibonacci prefixes with a bounded budget. The lcm costs $O(N)$ in binary depth by the magnitude of its largest entry, and each odd-index Lucas factor has valuation at most two by the recurrence modulo 8 with period 12. Hence the accelerated prefixes have binary $W_{\rm post}=N^2\log_2\varphi+O(N)$. Whether this acceleration reaches $Q_N\epsilon_N\to0$ remains open here.

For every irrational target, ordinary continued-fraction convergents satisfy $|x-p_n/Q_n|<Q_n^{-2}$ from the consecutive determinant and complete quotient formula. Thus $W_{\rm post}>\log_b Q_n-1$ in any prime-power radix. This applies to the reciprocal Fibonacci constant and all algebraic irrationals. The exact replay obtains convergents for reciprocal Fibonacci and $\sqrt2$ by interval arithmetic. This general construction by itself leaves the actual numerator orbit and long-prefix coverage open.

**Conditional and Open.** Euler's constant would have the prime-power continued-fraction windows if proved irrational. No asymptotic grade is established here for explicit rational approximants to $\gamma$. For any proposed integral or hypergeometric recurrence, the required comparison uses the reduced denominator after elimination of any auxiliary constants and an independently bounded error to $\gamma$.

## 6. Evidence ledger

- **Paper proof.** Exact numerator recurrences and common translation, the two dyadic tie lifts, the two-row limit of the projected floor test, and local word exclusion from reduced post-clearing residues.
- **Finite certificate.** Seven logarithm identities and their numerator replays, the exceptional residue lifts and the 12-node depth at $n=(2^{65}+1)/3$, 97 transition shifts under the specified cutoffs, and reduced depths, precision floors and selected actual words for the classical approximants. In particular steps 18 for BC-25, BC-26, $\arctan(1/2)$ and $\pi$ have binary precision floors $91,118,150,148$ and binary depth zero in each case.
- **External input.** Prime number theorem for lcm and odd-prime rates, Phase 42 BC-24 forms and estimates, Apéry convergence and integrality, the corrected Gosper series, and André-Jeannin's irrationality of the reciprocal Fibonacci constant.
- **Conditional.** A density of calibrated transition witnesses gives a strict discrepancy bound, and irrationality of $\gamma$ would give continued-fraction windows in prime-power radices.
- **Open.** An infinite favorable 24-node or 12-node schedule, a fixed-cylinder or Fourier estimate for the actual numerators with long-prefix coverage, and an explicit graded rational construction for Euler's constant.

## 7. Track T handoff

- Store logarithm families as weighted rows with explicit integer cutoff maps. Emit $(M,L,Z\bmod m)$, $(U,V)$ and exact signed tail bounds. Search for valuation cancellation with the $U$ update and reduce the complete rational before grading. Supply the required old modulus when updating to a larger test modulus. Test prescribed words with $Z\bmod(2^sBL)$.
- Lift ties between maximal dyadic layers by summing the normalized contributions over odd unit denominators. Start the 24-node search with the two refined classes and earlier-even contender progressions from §2. Include all remaining terms before reporting any depth savings. Record precision, reduced depth, odd denominator, recurrence or index density, usable horizon and the orbit test.
- Align every representation at the same actual shift. Use the absolute floor constraints and signed error intervals to obtain correction states, then impose adjacency and intersect with any stated candidate language. Score lcm exclusions only when a row's full denominator-to-error test allows a positive bound.
- Search integral and recurrence templates using an explicit kernel, integer coefficient polynomial, rational remainder, denominator bound and error form. In composite constructions share the lcm and reduce the complete rational. Track $P$, $a$, $\log_bQ$, $\log_bq$ and the stricter window $P-a-\log_bq$. For positive slack, try the local distinct-word test first and retain pair-specific residues for larger gaps.
- Any Fourier or fixed-cylinder estimate must use the actual start residue, the available incomplete window, a tail guard and coverage as the observation length grows. The present results establish local word exclusions and finite transitions. Normality, nonnormality, exact frequencies, and strict asymptotic discrepancy bounds for the targeted classical constants remain open in this work.
