# Binary ln 2: signed Taylor visits, rational approximation and fixed complementary tails

This work starts at `4f395ec6d521132d9c0a890c9ed2c083138691c0` (repaired per [R3 review](reviews/r3-classical-efg-e-sonnet.md)). Let $x=\ln 2$ and let $\|t\|$ be distance to the nearest integer.

- **Paper proof, with the prime number theorem as External input.** For all sufficiently large $n$, simultaneously for every integer $1\le D\le 2^{3.365n}$,
  $\|D2^n x\|>(2^n D)^{-2.376664}$ (extending the denominator range all the way to $2^{3.365n}$ while keeping the bare exponent essentially unchanged at $3.376664$ vs Phase 35's $3.376665$). At $D\le 2^{n/100}$ this gives the Phase 35 format with $K=3.400431$ in place of $3.423$. It gives a binary periodic-block exclusion for lags up to $3.365n$ and supplies at least $0.324L$ distinct length-$L$ words already in the first $L+\lfloor L/2.376664\rfloor$ digits.
- **Paper proof.** A signed Taylor visit count bounds near-maximal discrepancy with coefficient $3/2$. The dyadic mean ceiling $0.8265798$ would now suffice for $D^+(x;2)<0.9999$. A three-packet rule improves the Phase 35 zero-violation entropy ceiling by $\log_9(129/128)\log(6/5)\approx 6.46\times 10^{-4}$ nats (to $0.210080$ nats, consistent with the Track E moving-hole subshift in [w1-log2-creative-sonnet.md](w1-log2-creative-sonnet.md)).
- **Paper proof.** One sparse binary orbit satisfies the growing-denominator inequalities, the exact offset-two Taylor forcing and eventual full agreement at the original Taylor–atanh error thresholds. Its dyadic Taylor mean tends to the maximal value. Its seed differs from the prescribed rational state. The positive-entropy GF-123 joining also survives the sharpened rules and, almost surely for a particular choice of parameters, the small growing-denominator tests.
- **Paper proof, with the prime number theorem as External input.** For every fixed nonempty CR-07 complement ($M\ge 1$), the standard chronological scaled rational prefixes have log odd denominator $n+o(n)$, despite the deleted component prefixes having integer denominator $O_M(n)$ (logarithm $O_M(\log n)$). The tail generating function has the unit circle as a natural boundary. Fixed finite-grid concentration of a tail and of $x$ has a joint upper bound, with an analogous bound for tails separated by a single normal component.

The exact replay has grade **Finite certificate**. The mean hypothesis and actual entropy or concentration hypotheses below are **Conditional**. Strict upper or lower discrepancy below one for the actual $x$, positive lower word frequency or finite-state dimension for $x$, and a strict entropy deficit or positive lower discrepancy for a specified fixed complementary tail remain **Open**. Cross-model review is not independent human peer review.

## 1. Two opposite rational approximants at one prime

Use $L_p=\mathrm{lcm}(1,\ldots,p)$ and the GF-72 integral

~~~math
I(a,b,c)=\int_0^1 \frac{t^a(1-t)^b}{(2-t)^{c+1}}\,dt.
~~~

At each sufficiently large prime $p$ put $b=\lfloor3p/4\rfloor$, $M_0=p-b$, and use both $c=\lfloor p/2\rfloor$ and $c=\lfloor p/2\rfloor+1$, with $a=M_0+c$ in each case. Write $c_j=(-1)^j\binom bj\binom{a+j}c$, $\Phi=\gcd_j|c_j|$, $A=\sum_j(c_j/\Phi)2^j$, and $B=\sum_j(c_j/\Phi)s_{M_0+j}$ with $s_k=\sum_{i\le k}2^{k-i}/i$. Both forms satisfy

~~~math
A2^n x-2^{n-M_0}B=(-1)^c2^{n-M_0}I(a,b,c)/\Phi,
\qquad A\in\mathbb Z,\quad L_pB\in\mathbb Z .
~~~

The two rational values $2^{n-M_0}B/A$ strictly straddle $2^n x$. Indeed $2^{M_0}\Phi A$ is the coefficient of $u^c$ in $(2+u)^a(-1-u)^b$, which has sign $(-1)^b$ and is nonzero. The sign of the approximation error is therefore $(-1)^{c-b}$. This argument also works at arbitrary sufficiently large integer centers with the same integral clearing and content asymptotics. At a prime center the original pole in each form still exists, but it is unnecessary for the pair argument.

For any integer $j$ and positive integer $D$, at least one of the integers $L_p(Aj-D2^{n-M_0}B)$ is nonzero when $n\ge M_0$. If both cleared remainders after multiplication by $D$ have absolute value below $1/2$, that form gives

~~~math
|D2^n x-j|>1/(2L_p|A|).
~~~

In particular, divisibility of $D$ by the center prime is allowed. There is no need to extend the admissible prime interval to carry log mass $\log D$.

For the size bounds put

~~~math
\alpha=g_I+\Delta-1+(\ln2)/4,\qquad
\gamma=1+g_A-\Delta-(\ln2)/4.
~~~

Here $g_I,g_A$ are the GF-138 saddle exponents for proportions $(3/4,3/4,1/2)$ and $\Delta$ is its Lucas content lower exponent. Uniformly for the two forms, the log cleared remainder multiplied by $D$ is at most $\ln(2^n D)-\alpha p+o(p)$ and the log coefficient is at most $\gamma p+o(p)$. The perturbation in $c$ and $a$ is bounded. For the Lucas contribution one can first take a finite union of closed subintervals of the strict residue set away from its cuts. For all large $p$ these primes satisfy the same strict condition for either tuple. PNT and passage to the full residue set recover $\Delta$. The saddle bounds have the same leading exponents by the estimates in GF-72, and PNT gives $\ln L_p=p+o(p)$.

Write $Q=2^nD$. The exact enclosures in the replay give $\gamma/\alpha<2.376664$ (margin $2.376664-\gamma/\alpha\approx 4.3\times 10^{-7}$) and $4\alpha>(1+3.365)\ln 2$ (margin $4\alpha-(1+3.365)\ln 2\approx 3.2\times 10^{-5}$; the largest admissible $D$-exponent from these enclosures is $\approx 3.36505$). Choose a fixed $\epsilon>0$ with

~~~math
(1+\epsilon)\gamma/\alpha<2.376664,
\qquad (1+\epsilon)(1+3.365)\ln 2<4\alpha .
~~~

Pick the first prime (or integer) above $(1+\epsilon)\ln Q/\alpha$. By PNT (or directly for integer centers) it equals that value times $1+o(1)$, uniformly as $Q\ge 2^n\to\infty$. The second inequality gives $M_0<n$. The first absorbs the factor 2 and the coefficient error, and the cleared remainder tends to zero uniformly. Taking the nearest integer $j$ gives the claimed bound. The same proof gives the general tradeoff $Q^{-c_*}$ for $c_*>\gamma/\alpha$ and any fixed $\sigma\ge0$ with $(1+\sigma)\ln 2<4\alpha$. Improving the coefficient-to-decay ratio is a separate problem from the successful removal of the prime-window loss. The exponents here use the existing Lucas savings, without assuming that any additional Hata or Rhin–Viola denominator savings preserve the same form sizes. [GF-72 integral, coefficient, and Lucas estimates](../phase28/classical-expansion-exploitation.md#31-decoupled-prime-centered-rukhadzehata-theorem) · [Phase 34 saddle data](../phase34/log-two.md#approach-1-prime-centered-approximation-on-the-actual-phase) · [Phase 35 prime-window argument](../phase35/classical-intersections.md#1-a-growing-denominator-approximation-bound-for-ln-2)

### Consequences on the actual digits

Put $c_*=2.376664$ and $K=1+c_*$. For $d\le3.365n$, if $t$ consecutive comparisons of digits at lag $d$ agree after shift $n$, the length-$t+d$ block has period $d$. Repeat its first $d$ digits to obtain a rational phase with denominator dividing $D=2^d-1$. Its approximation error is at most $2^{-(t+d)}$, so

~~~math
t+d<c_*(n+\log_2 D)+\log_2 D,
\qquad t<c_*(n+d).
~~~

Thus the next lag-$d$ mismatch is found by $Kn+c_*d+1$. Iterating in the translated coordinate $n+d+1/c_*$ gives a simultaneous bound. If $s=\max(n_0,\lceil d/3.365\rceil)$ and $N-d\ge s$, the number of mismatches in the first $N$ digits is at least

~~~math
\frac{\log\big((N+1/c_*)/(s+d+1/c_*)\big)}{\log K}-O(1)
~~~

with an absolute endpoint allowance. In particular if $0<\eta<1/[K(1+1/3.365)]$, every $1\le d\le\eta N$ has a mismatch in the first $N$ digits for all sufficiently large $N$.

There is a finite-prefix complexity consequence. For integer $L$ and $T=\lfloor L/c_*\rfloor$, all length-$L$ words starting after shifts $\lceil T/(1+3.365)\rceil\le n\le T$ are pairwise distinct once $L$ is large. A repeat at $n+d\le T$ would have $d\le3.365n$ and would give $L$ consecutive agreements, contradicting $L<c_*(n+d)\le L$. This supplies at least $0.324L$ distinct length-$L$ words already in the first $L+T$ digits for large $L$. The claim concerns the location of these words. The unrestricted complexity lower bound $L+1$ for irrational expansions has a different window.

For $d=1$ use $D=1$ for the constant-run cap. The transition count has lower coefficient $1/\log_2K$ on the $\log_2N$ scale. The Phase 35 backward windows of length $\log_2 n-O(1)$ before the transitions give the growing-subdivision GF-89 count $\liminf H(N)/(\log_2N)^2\ge1/(2\log_2K)$. Its fixed-four subdivision version gets at least $\log_KN-O(1)$ disagreements. These rate improvements concern the true binary digits and the specified refined Taylor–CC-01 pair. [Refined Taylor–CC-01 calibration](../phase30/coupled-frontiers.md#c3-a-lower-bound-on-actual-logarithm-disagreements) · [Disjoint shell summation](../phase35/classical-intersections.md#1-a-growing-denominator-approximation-bound-for-ln-2)

## 2. What the signed Taylor mean can detect

Use the exact Phase 34 offset-two clock $B=2^k\le n<2B$, $m=n-k+2$, $\theta_n=\{2^n S_m\}$ for the Taylor sum $S_m$, and $R_n=2^n(x-S_m)$, with initial state $\theta_8=23/105$. Let $V(N)$ count $8\le n<N$ with $R_n\le y_n<1/2$, where $y_n=\{2^nx\}$. The carry identity and the forcing sum from Phase 34 give at dyadic endpoints

~~~math
\frac{V(2^k)}{2^k}=1-\frac{\ln2}{4}-2^{-k}\sum_{8\le n<2^k}\theta_n+o(1).
~~~

**A sharper conversion.** On every sufficiently long prefix,

~~~math
D_N(x;2)\le \max\left(31/32,\ 1-\frac{3 V(N)}{2N}+O(N^{-1})\right).
~~~

To prove it, use positive excess of a circle arc. Replacing an interval of negative excess by its complementary arc gives the other sign. An arc of excess greater than $31/32$ has length less than $1/32$ and mass greater than $31/32$. It contains two consecutive phases for all sufficiently large $N$. Because $y_{n+1}=2y_n\bmod1$, one of these phases has distance at most the arc length from zero, so the entire arc has distance less than $1/16$ from zero. Each $V$ visit is outside this arc, and its immediate predecessor is outside too, since the two preimages of $[1/8,1/2)$ are in $[1/16,1/4)$ and $[9/16,3/4)$. Three successive visits are impossible, because three consecutive phases below $1/2$ require the first below $1/8$. Charge each run of visits and its distinct nonvisit predecessor to the complement of the arc, with a bounded loss at the prefix endpoints. This spends at least three sites for every two visits. The coefficient $3/2$ is sharp under just the residual range and stationary doubling near the seam. Mix a mass $1-\varepsilon$ at zero with mass $\varepsilon$ on the cycle of $1/7$. For fixed residual strictly between $1/8$ and $1/7$, two of the three cycle points are visits and discrepancy tends to $1-\varepsilon$ for small $\varepsilon$.

**Conditional thresholds.** If the dyadic means have limsup at most $T<1-(\ln2)/4$, put $\delta=1-(\ln2)/4-T$. Monotonicity of $V$ and its unit increment give the Phase 34 interpolation $\liminf_N V(N)/N\ge\delta/(2-\delta)$. Hence

~~~math
D^+(x;2)\le \max\left(31/32,\ 1-\frac{3\delta}{2(2-\delta)}\right).
~~~

For $T=0.8265798$, the exact inequality $\delta>2/15001$ gives $D^+(x;2)<0.9999$. For $D^-<1$ it already suffices to have a fixed mean deficit along some infinite subsequence of dyadic endpoints. This uses the finite conversion at those endpoints. The argument requires the signed visit count on the actual state. An atypical-grid seed estimate still needs to locate $23/105$ after exact evolution, and the phase difference at logarithmic lag still cancels the seed. [Taylor forcing, initial condition and mean](../phase34/log-two.md#taylor-state-and-the-dyadic-mean) · [GF-81 run coverage](../../docs/results.md#gf-81) · [GF-112 innovation collisions](../../docs/results.md#gf-112) · [GF-120 exact lag cancellation](../phase33/log-two.md#the-phase-difference-at-logarithmic-lags)

## 3. A new full-threshold packet restriction

On a fixed slice $1<u<8/7$, write $a=1/u$, $\rho=1/\log_2 9$, $H(z)=9^{z-1}$. Use the three marks and packet types of Phase 35. In particular $C=[1-\rho,1)$ marks packet ends, the types are $00,01,11$, and after the first $11$ all subsequent good packets must be $11$. Write

~~~math
J=[1-\rho,1-\rho+\log_9(17/16)),\qquad
J'=[1-\rho,1-\rho+\log_9(129/128)).
~~~

Every $J$ edge returns to $C$ after four shifts. The next return is after three more shifts. The first two return marks are above the upper endpoint of $J$. Indeed with $z=1-\rho+v$ the returns are $3\rho+v$ and $6\rho-1+v$, with $0\le v<\log_9(17/16)$. The cuts for a three-step versus four-step first return are at $2-4\rho$. The stated orderings follow from $17/16<9/8$, $3\rho>2-4\rho$, and $6\rho-1>1-\rho+\log_9(17/16)$. These inequalities can be checked by powers of 2 and 9.

As in Phase 35 (`notes/phase34/information-transfer.md` packet convention: packets are cut at $C$ edges, and the binary phase at a cut starts with the previous packet's final bit), two successive packets of type $01$ are forbidden starting at a $J$ edge. At a $J'$ edge the triple pattern `01, 00, 01` (with packet lengths $4$ and $3$ after the edge, producing the binary digits `1 0000 001`) is also forbidden: starting at the end of the first packet, the binary phase has first two bits `10` and a `1` at 0-based offset $7$, so its closed cylinder is contained in $[129/256, 3/4]$. Away from the mark endpoints, $H(z)<129/256<a$, so the pattern forces disagreement. This lowers the zero-violation entropy ceiling by $\log_9(129/128)\ln(6/5)\approx 6.46\times 10^{-4}$ nats, from $0.210726$ to $0.210080$ nats (matching the Track E moving-hole subshift in [w1-log2-creative-sonnet.md](w1-log2-creative-sonnet.md), which forbids the same pattern directly). Each $J'$ start can be tested on a triple, and each $J\setminus J'$ start on a pair. These selected groups are disjoint because neither of the next two marks after a $J$ start is in $J$.

Let $h$ be the binary marginal entropy rate in nats of an invariant joining with uniform mark marginal. Let $p$ be the probability that at least one of the retained or new cylinder tests fails at the shift where its threshold disagreement is tested. All failures lie in the disagreement event away from the finite mark cuts. Then

~~~math
h\le \rho\log2-|J|\log(4/3)-|J'|\log(6/5)+H_2(p)+6p\log2.
~~~

For the word count, reveal the mark itinerary and per-site failure flags on a long window of length $L$. Their entropy costs at most $O(\log L)+L H_2(p)+O(1)$. A packet is bad if it contains a failed test's starting shift. Ignore the bounded number of end positions with incomplete lookahead. On a good stretch with $m$ packets, $r$ selected pairs and $s$ selected triples wholly contained in the stretch, the binary type prefix before any final $11$ run has three choices per pair and five per triple. Relative to unrestricted binary types, each selected pair multiplies the count by $3/4$, each triple by $5/8$. If a terminal $11$ run replaces $t$ of the binary packets, at most $t$ selected groups disappear. Summing the upper bounds $2^m(3/4)^r(5/8)^s (4/5)^t$ gives the prefactor 5. If there are $Q$ bad packets in the entire window, at most $Q$ selected groups are lost, each costing at most $8/5$. They cut the good packets into at most $Q+1$ stretches. Each bad packet has at most $2^4$ raw words instead of its factor 2 in the binary count. Together these costs give $[5(8/5)2^3]^Q=2^{6Q}$ times a bounded endpoint factor. The expected number of packets per site is $\rho$, the pair and triple start rates are $|J|-|J'|$ and $|J'|$, and the bad packet rate is at most $p$. Division by $L$ and passage to the limit prove the estimate.

The same compact-slice and endpoint argument used in Phase 35 applies to the actual clocks, since the added test has a strict gap off the mark endpoints. If actual disagreement vanishes along a subsequence on a compact positive-length interval inside $(1,8/7)$, the average slice entropy is at most the new zero-violation ceiling. An actual uniform lower entropy bound above this ceiling is still **Open**. [Phase 35 packet rules and empirical reduction](../phase35/classical-intersections.md#2-the-full-tayloratanh-comparison-restricts-successive-packets) · [GF-100 exact clock laws](../phase31/marked-coupling.md#the-natural-pair-has-two-clocks) · [GF-156 retained rules](../phase34/information-transfer.md#crossing-at-entropy-above-the-clock-threshold)

## 4. Countermodels satisfying the approximation bounds

### A single sparse orbit with both exact error schedules

First consider any signed lacunary series $X=\sum_j\varepsilon_j2^{-e_j}$ with $\varepsilon_j=\pm1$, $e_{j+1}=r e_j+O(1)$ and a fixed $r>1$. For $D=2^v d$ with $d$ odd set $m=n+v$ and $\ell=\log_2 d$. Choose the first exponent $e_j>m$ with $(r-1)e_j\ge\ell+C$, for a sufficiently large fixed $C$. After multiplication by $d2^m$ the truncation through $e_j$ is a dyadic rational with odd numerator and denominator $2^{e_j-m}$. The remaining absolute error is at most $d2^{m+1-e_{j+1}}$, which is at most half the distance of the truncation from the integers by choice of $C$. Since

~~~math
e_j\le r\max\big(m,\,\ell/(r-1)\big)+O(1),
~~~

we obtain the lower bound

~~~math
\|D2^n X\|\ge 2^{-\max((r-1)m,\,r\ell/(r-1)-m)-O(1)} .
~~~

For $r=2$ the exponent on the right is at most $2(m+\ell)+O(1)$. It is also at most $\max(1+\sigma,2\sigma-1)n+O(1)$ if $D\le 2^{\sigma n}$. Thus the unmodified Phase 34 control $\kappa/8$ with $e_j=2^j+3$ satisfies both Phase 35 pairs and the stronger bound of §1. This direct restricted-denominator proof requires no ordinary irrationality-exponent theorem. Every lag has $O(\log N)$ mismatches uniformly in the lag, since each mismatch uses at least one nonzero position in the first $N$ digits. Its length-$L$ factor complexity is $O(L)$: factors with at most one one have $L+1$ possible types, and any factor with two ones starts at or before the last gap of size less than $L$, which is $O(L)$. The geometric gaps give $\Theta(\log N)$ changes while discrepancy tends to one and the empirical entropy rates are zero.

We can move the ones by bounded distances to make the offset-two signed visit count bounded and the natural Taylor–atanh thresholds agree at every sufficiently late shift. Use $B=2^k$ and place one one at $e_k=B+j_k$, with $3\le j_k\le C_0$ for a fixed $C_0$. Let $z_n$ be the actual atanh mark obtained from the implicit first-passage equation of GF-100. Choose a compact interval of positive length in $(1-\rho,1)$ with positive distance from both ends. The shifts $n=B+2,\ldots,B+C_0-1$ include a mark in that interval for every sufficiently large $k$ if $C_0$ is large enough. Indeed $z_{B+j}=z_B+j\rho+o(1)$ on each bounded range, and the translates of any fixed smaller open interval cover the circle in finitely many successive irrational rotation steps by compactness and density. Use this $n$ as $e_k-1$.

At shifts $n=e_k-1-j$, $j=0,1,2$, the phase of $X$ is $2^{-j-1}+O(2^{-B})$, with the correction nonnegative. The marks there lie above $1-(j+1)\rho$ by a common positive margin, with no wrap and uniformly away from the seam. Thus all three phases are below the exact natural atanh errors for large $k$, by the GF-100 error estimate. At any other late shift the phase is at most $1/16+o(1)$ and the natural atanh error is at least $1/9-O(1/n)$, including at a seam. The natural Taylor error is uniformly $\ge1/2-o(1)$ on late blocks. At $e_k-1$ its stage is $m=n-k+1$ by the exact stopping rule, so the strict lower tail bound $B/[2(m+2)]$ exceeds $1/2$ by at least a constant times $k/B$. This handles the only near-$1/2$ case. Consequently both comparisons at the original error thresholds give the same prefix adjustment on this control.

For the offset-two Taylor recurrence use the changed real seed $\{2^8 X-R_8\}$ and the exact original $R_n$ and $\beta_n$. The only possible late signed visits are at $e_k-2,e_k-3$. At these shifts the residual lower bound $B/[4(m+2)]$ exceeds $1/4$ by at least a constant times $k/B$, so neither is a visit. The signed telescope then gives dyadic mean $1-(\ln2)/4+o(1)$. Nonneutral steps can occur only within a bounded distance before the sparse ones, by the offset-two partition and its fixed margin near zero, and thus have zero density. Since $e_{k+1}=2e_k+O(1)$, the same approximation and complexity estimates hold. Start the sparse schedule after place 11 and take digits 9 through 11 to be $000$, whereas the certified digits of $x$ there are $011$. For the original $\kappa/8$ they are $001$. These differences exclude the prescribed seed at shift 8. A finite digit change can also match any prescribed finite prefix and still force a differing digit after that prefix and after shift 8. None of these finite choices changes the eventual properties. The comparison uses the true error thresholds but shifts both frontiers to the synthetic completion, so it does not reproduce the actual rational prefix numerators. [Phase 34 sparse mean control](../phase34/log-two.md#conditional-exponent-two-consequence) · [Taylor residual brackets and neutral partition](../phase30/log-two-innovations.md) · [Original Taylor and atanh stopping clocks](../phase31/marked-coupling.md#the-natural-pair-has-two-clocks)

The order is sharp also for the refined GF-89 comparison under just the new approximation and the two error margins. For a fixed $r<K$ sufficiently close to $K$ take $e_j=\lfloor r^j\rfloor$ after removing an initial finite segment, and use alternating signs starting with a positive term. The binary digits have constant runs with boundaries at those exponents up to at most one position, by writing each difference $2^{-e_{2i}}-2^{-e_{2i+1}}$ as a finite run of ones. Both $r-1$ and $r/(r-1)$ are strictly below $c_*$, so the §1 exclusion holds even for all $D$, eventually. Its true transition coefficient is $1/\log_2 r$. Using the scaled truncation through exponent $2n$, whose error is $O(2^{-n})$, make two rational frontiers with residuals $2/n+O(2^{-n})$ and $1-2/n+O(2^{-n})$. They satisfy the GF-89 error margins eventually. A crossing then requires the phase distance to the seam to be at least $2/n+O(2^{-n})$, and occurs when it exceeds $2/n+O(2^{-n})$. For a boundary at $e_j$, the preceding run has distance from the seam between $2^{-(e_j-n)-O(1)}$ and $2^{-(e_j-n)+O(1)}$. This supplies $\log_2 e_j+O(1)$ crossings per sufficiently late complete run. A final partial run costs at most $O(\log N)$, so the limiting square-log coefficient is $1/(2\log_2 r)$. Letting $r\uparrow K$ proves sharpness of the lower coefficients as infima for these hypotheses. The frontiers here only reproduce the stated margins. [GF-89 comparison and its local sharpness construction](../phase30/coupled-frontiers.md#c3-a-lower-bound-on-actual-logarithm-disagreements)

### The positive-entropy GF-123 control with denominator exclusions

In the GF-123 construction take the mark window $[1-\rho+1/32,1-1/32]$ and allow independent fair bits on one residue class modulo 7 when the mark lies in this window. The sufficient inequalities in GF-123 follow from $9^{1/32}>17/16$ and $2^{-7}<1/9-1/16$, as well as $a>7/8$. This gives zero disagreement in every fixed interior slice considered in §3. The mark window length is $\rho-1/16>1/4$, since $9^5<2^{16}$. By uniform equidistribution for the irrational rotation with step $7\rho$, every sufficiently long block of $L$ sites has at least $L/32$ admissible bits, uniformly in the starting marks and the residue class. To obtain uniformity, bound the interval below by a continuous function of integral arbitrarily close to its length and use the geometric-sum criterion for rotation. Thus every binary cylinder of length $L$ has conditional probability at most $2^{-L/32}$.

For $D\le 2^{n/32}$ the event $\|D2^n X\|\le 2^{-9n/4}$ is contained in the union of neighborhoods of $O(2^{2n/32})$ rational phases, each of radius at most $2^{-9n/4}$. Each neighborhood is covered by a bounded number of cylinders of length $\lfloor9n/4\rfloor$. The resulting probability bound is summable in $n$ because $9/128>2/32$. The union bound and Borel–Cantelli give the eventual simultaneous exclusion almost surely. It implies both Phase 35 pairs and the §1 bound on the indicated smaller denominator range. This shows directly that the stronger retained packet ceiling together with those small growing-denominator exclusions still allows a positive-entropy full-agreement joining. The synthetic sparse construction above covers the entire enlarged denominator range. [GF-123 full-agreement construction and entropy](../phase33/marked-survivor.md#stationary-positive-entropy-control)

## 5. The fixed CR-07 complementary tail

Fix an integer $M\ge1$ throughout. Write $S_M^{\mathrm{ord}}=\sum_{1\le m\le M,\,3\nmid m}T_m$ for the normal ordered sum of the CR-07 rays $T_m=\sum_{j\ge0}2^{-m3^j}/(m3^j)$ and put $R_M^{\mathrm{ord}}=x-S_M^{\mathrm{ord}}$. The notation distinguishes this fixed tail from the scaled moving Taylor error of §2. Write $j^{[3]}=j/3^{v_3(j)}$. Unique decomposition of the index gives

~~~math
R_M^{\mathrm{ord}}=\sum_{j^{[3]}>M}\frac{2^{-j}}j .
~~~

Through index $n$ the retained coefficient support is $n-O_M(\log n)$. More generally, for a fixed finite real linear combination of such tails, the coefficient at every sufficiently large index off the finite union of deleted rays is the sum of the multipliers divided by that index. If this sum is nonzero the support still has density one. If it is zero, the remaining series is a finite signed combination of the deleted rays. Thus a finite cancellation that preserves a nonzero coefficient of $\ln2$ preserves full support density in this representation. This is a fixed-tail obstruction to the sparse-coefficient route. It sharpens the type of coverage test in GF-18 for these particular indices. It concerns coefficients and has no direct binary digit implication.

### Exact denominator and analytic continuation obstructions

For the chronological rational tail prefix at scale $2^n$ put

~~~math
Q_{M,n}=\sum_{j\le n,\ j^{[3]}>M}\frac{2^{n-j}}j .
~~~

Fix a positive integer $H$. For any sufficiently large odd prime $p$ with $n/H<p\le n$, every multiple $ps\le n$ satisfies $(ps)^{[3]}>M$. Also $p^2>n$, and $s\le H$. In the local ring at $p$,

~~~math
p Q_{M,n}\equiv 2^n\sum_{s=1}^{\lfloor n/p\rfloor}\frac{2^{-s}}s\pmod p .
~~~

Here Fermat gives $2^{ps}\equiv 2^s\pmod p$. The at most $H$ finite positive rational sums on the right have only finitely many numerator primes. Thus every prime in the indicated band survives to exact order one eventually, with the cutoff depending on $M,H$. The denominator divides $L_n$. PNT gives a log odd denominator of at least $(1-1/H)n+o(n)$ and at most $n+o(n)$. Let $H$ grow after the limit to obtain $n+o(n)$. The removed rational prefix has integer denominator dividing $\mathrm{lcm}(1,\ldots,M)\,3^{\lfloor\log_3 n\rfloor}$, hence integer size $O_M(n)$ (and logarithm $O_M(\log n)$). The same log rate holds if the cutoff is $n+O(\log n)$ while the scaling remains $2^n$: multiplication by a dyadic power affects only the even denominator, and the band proof uses the cutoff. A rational shift of subexponential denominator cannot erase this leading odd-denominator term, since its own log prime mass is $o(n)$. This is an obstruction on chronological truncations. An alternative family of rational approximants with log denominator $O(n/\log n)$ does exist at scaled error $O(1/n)$: subtract the deleted rational prefix from the adaptive shifted GF-72 approximant to $2^n x$. The omitted part of the deleted rays past $n$ has scaled mass at most $1/(n+1)$.

There is also a generating-function obstruction. For $|z|<1$ let $F_M(z)=\sum_{j^{[3]}>M}z^j/j$. Termwise differentiation gives

~~~math
zF_M'(z)=\frac{z}{1-z}-\sum_{1\le m\le M,\ 3\nmid m}\sum_{j\ge0}z^{m3^j}.
~~~

If $\xi\ne1$ is a root of unity of order $3^a$, then in the radial limit $z=t\xi$ all terms with $j\ge a$ in the double sum are real positive. Their sum diverges as $t\uparrow1$ because it has arbitrarily many terms tending to one, whereas the rational term and the finitely many other terms stay bounded. Thus $F_M'$ cannot extend across any such root, and these roots are dense. The unit circle is a natural boundary for $F_M$ and $F_M'$. In particular the coefficient sequence of either series cannot be generated by an eventual constant-coefficient linear recurrence, which would give a rational generating function. The obstruction concerns the generating function and does not determine the entropy of the special value $F_M(1/2)$. [CR-07 code and normality](../../NormalityChecker/FiniteClassification.lean) · [Ordered tail bounds](../../NormalityChecker/OrderedTail.lean) · [GF-18 coverage](../../docs/results.md#gf-18) · [Adaptive GF-72 approximate prefixes](../phase28/classical-expansion-exploitation.md#22-effective-oracle-free-shifted-sublinear-denominator-family-a--an-for-ln-2)

### Fixed grids must be tested on a common cutoff

For fixed $q\ge1$, $0<\varepsilon<1/4$, and real $z$, let $C_N(z)$ be the prefix fraction with $\|q2^n z\|\le\varepsilon$. Then

~~~math
C_N(x)+C_N(R_M^{\mathrm{ord}})\le 1+4\varepsilon+o(1).
~~~

Indeed simultaneous hits imply $\|q2^n S_M^{\mathrm{ord}}\|\le2\varepsilon$, and integral multiplication preserves uniform distribution of the normal component sum on the circle. The same inequality holds between two distinct fixed tails whose difference is one $T_m$, since that component is binary normal. Different fixed grids reduce to a common multiple, with the distance tolerance scaled accordingly. In a simultaneous empirical limit the tails of two such adjacent truncations have entropy rates with sum at least $\log 2$, by the finite-carry entropy inequality applied to their normal difference. The same entropy inequality holds for $x$ and each fixed tail. In particular, along any subsequence on which the intrinsic entropy rate of $x$ is zero, every fixed tail has Haar marginal in every common limit over that subsequence. A finite-grid certificate or a strict entropy deficit for one actual fixed tail would supply an independent input, while rational approximations with growing grids and full-density coefficients do not supply that input. [GF-103 carry entropy inequality](../phase34/information-transfer.md#e6-entropy-and-finite-guards-for-normal-translates) · [Sharp discrepancy translation](../../NormalityChecker/SharpTranslation.lean)

## 6. Verification and open inputs

Run `python3 -B scripts/phase36_log2_analytic_sol.py` from the repository root. It uses integer and rational arithmetic for the two-form signs and remainder bounds, exponent margins, packet counts, actual Taylor visits, a bounded-displacement finite control and fixed-tail prime residues. These are finite checks of formulas and numerical constants. The proofs above justify the asymptotic statements. [Exact replay](../../scripts/phase36_log2_analytic_sol.py)

The rational seed still needs a signed deficit on the actual orbit. An eventual positive dyadic signed deficit is enough for strict upper discrepancy, an infinite dyadic subsequence with a fixed deficit is enough for strict lower discrepancy, and the quantitative dyadic mean test in §2 only needs the upper bound $0.8265798$. For natural Taylor–atanh disagreements a uniform gap above the new average slice entropy ceiling is sufficient. Exact transfer needs to preserve the initial Taylor numerator and the ordered atanh threshold data. Prime-window coupling and the sharper cylinder tests alone leave the sparse countermodel in §4. Denominator-only savings beyond the certified Lucas factor were not obtained here. A positive lower discrepancy or uniform strict upper entropy deficit for one fixed tail remains a separate arithmetic input. The coefficient-support, chronological denominator and natural-boundary results restrict strategies for that input.
