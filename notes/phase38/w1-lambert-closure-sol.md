# Guarded signed Lambert packets and critical squarefree carry recovery

Phase 38 Wave I, Tracks G and H. Baseline 780f4fb.

For integer $Q\ge2$, let $E(Q)=\sum_{n\ge1}(Q^n-1)^{-1}$, and let $E_+(Q)$ use the denominator $Q^n+1$. A star inserts $\mu(n)^2$ in the numerator. For a binary expansion, $f_d^-$ and $f_d^+$ denote the lower and upper prefix frequencies of digit $d$. Write $D^+(x;2)$ for the upper extreme interval discrepancy of the doubling orbit.

**Paper proof + Finite certificate.** The signed series $E_+(2^k)$ is simply nonnormal in binary for every $k\ge18$, and $E_+^*(2^k)$ for every $k\ge16$. The ordinary signed series $E_+(8)$ is simply nonnormal in every base $2^\ell$ with $\ell\ge8$. Ordinary $E(4)$ satisfies $D^+(E(4);2)\le 0.882230790$. The exact rational replay also gives narrower fixed-$k$ envelopes for binary one frequencies. [Verification script](../../scripts/phase38_lambert_closure_sol.py)

**Paper proof.** At critical $E^*(2)$, the upper prefix frequencies of $0^W$ and $1^W$ and the upper mean error of a width-$W$ carry truncation are $O_A(W^{-A})$ for every $A>0$. The constants may depend on $A$. The proof uses disjoint growing windows and a one-sided cubic statistic.

**Kernel-verified inputs.** The finite signed digit recurrence, prefix conservation, floor-free carry-window equations and the first three NAF block floors are in [SignedBorrowClosure.lean](../../NormalityChecker/SignedBorrowClosure.lean). Nonnegative carry and overflow rules are in [CarryClosure.lean](../../NormalityChecker/CarryClosure.lean). The new asymptotic deductions are written proofs.

**Open.** Binary simple normality below the new signed thresholds, limiting binary frequencies at any fixed signed stretch, the critical carry comparison against $1/2$ for $E^*(2)$, and the ordinary $E(4)$ carry comparison against $C/2-1/2$ remain open. The signed stretches $k=1,2$ remain unclassified by the radix budget, as do $E_+^*(8)$ in bases $4,8$ and $E_+(8)$ in bases $2^\ell$ with $2\le\ell\le7$. Positive lower frequencies for prescribed multi-one squarefree words and isolated non-power-of-two piles remain open. The orbit counts in §5 are finite measurements. Cross-model review is not independent human peer review.

## 1. Threshold descent at fixed binary stretch

Use the Phase 37 bit expansions of the nonnegative streams $P,M$ with $Z=P-M$. In the ordinary case the coefficient at source $m=2^a r$, $r$ odd, is $(1-a)\tau(r)$. In the squarefree case it is $2^{\omega(r)},0,-2^{1+\omega(r)}$ in the classes $a=0,a=1,a\ge2$, respectively. The source densities of plus and minus are $1/2,1/4$. Put $s,o$ for the source densities of the anchor and opponent signs in the bound being computed.

For a good source use nominal column $q_0=km-v_2(|c_{\le z}(m)|)$, actual least-significant column $q_0-W$ and odd mark $U_m$, where $z=M^{1/200}$ on a source block ending at $M$ and $W=\omega_{>z}(m)$. The prime cutoff and smooth exponent caps are fixed before the source limit. We use the Phase 37 one-source laws conditional on each fixed smooth part, including the limit on fixed-ratio blocks. Endpoints contribute $o(N)$ at fixed stretch and fixed test widths. [Phase 37 signed descent, §§1–3](../phase37/w1-signed-descent-sol-gemini.md)

### 1.1. Two-sided mark bounds and the reconstructed budget

Use $F_r(u)=\Pr(W\le r)$ for inverse cutoff $u$. In the Phase 37 integral recurrence, left Riemann sums give upper bounds. Right sums give lower bounds after the rightmost $F_r(t_n)$ is moved to the left side, leaving denominator $n-1$ on a mesh $t_n=n/384$. The replay encloses $F_0,\ldots,F_{24}$ at $u=200$ with directed integer rounding on scale $10^{24}$. It also encloses the one-sided displacement expectations using

~~~math
\mathbb E[(b-W)_+] = \sum_{r=0}^{b-1}F_r(200),
\qquad
\mathbb E[(W-a)_+] = \log(200)-a+\sum_{r=0}^{a-1}F_r(200).
~~~

For example, $F_1(200)\in[0.008938574,0.008961883]$, $F_4(200)\in[0.359377482,0.359859029]$, and $F_6(200)\in[0.748493006,0.748959600]$. The one-source exponential moment remains part of the Phase 37 replay at $k\ge30$, and supplies geometric summability for far-distance limits below. The threshold improvement replaces its linear Markov charge by a capped, jointly counted charge.

For each $k=13,\ldots,20$, the replay reconstructs the old adaptive net selection (hits minus per-horizon losses), fixed deductions (overshoot, left spill, raw mass and fixed bad-source strip), and companion credit. In the new calculation at the ordinary $k=18$ threshold, the late and early losses are at most $0.012960$ and $0.008326$. The cost of raw plus bits is at most $0.582092207/18$. The companion credit is at least $0.010691$. Selecting smaller buffers with the two-source estimate supplies the main gain. The small-prime saving in raw plus mass is about $0.00663/k$.

For $18\le k\le29$, the new ordinary bound is $f_0^-\ge0.503800$, and for $16\le k\le29$ the squarefree bound is $f_0^-\ge0.501648$. At $k\ge30$ the respective uniform bounds are $0.525609,0.533806$. The tested selector gives $0.495385$ at ordinary $k=17$ and $0.492096$ at squarefree $k=15$; the respective gaps from $1/2$ exceed $0.0046$ and $0.0079$.

### 1.2. Capped charges for a guarded anchor–opponent pair

Retain the Phase 37 cut $j=q_0-a-1-h$, the first nominal anchor to the right of $j+a+1$ with independent uniform tie priorities, and the opponent exclusion window $[j+b+2,q_0+\Delta_h+1]$. This choice is injective into cuts even with adaptive $\Delta_h$. Use $(a,b)=(5,4)$ for positive anchors and $(4,3)$ for negative anchors. At horizon $h$, choose a minimum omitted count $\ell_0\in\{1,2\}$ along with the buffer. If the anchor's least bit survives past the cut and $W\ge\ell_0$, its unwrapped tail is at least $2^{j-q_0+\ell_0}$. Charge missed anchors by $sF_{\ell_0-1}(200)/k$ at that horizon. The injective late, early and bad-source strip counts are those of Phase 37.

For a far good opponent at $q_0+d$, $d\ge D=\Delta_h+2$, an upper bound on its normalized tail is $U_m2^{W-d-\ell_0}$. Right bad opponents can be charged by their actual least columns with the same normalization. For nonnegative loads $x_i$, the indicator that their sum reaches one is at most $\sum_i\min(1,x_i)$. This covers single large packets and joint overflow from several overlapping packets with one threshold shared across all loads. The right bad mass costs $(H_0t_{\rm single}+\eta_{\rm bad})/(k2^{\ell_0})$ per horizon.

For a fixed distance $d$, there are two upper bounds for the density of guarded anchor–opponent pairs in a smooth mark class $B$ and with $W>w$ at the opponent.

1. Each eligible opponent is paired with at most one selected anchor at its prescribed nominal distance. This gives the opponent rate in $B$ times $\Pr(W>w)$ by the one-source law.
2. Drop the condition $W>w$ and count a known tagged pair with the nominal guard empty. Let $t=(3h/4+o(a+\Delta_h-b+1))/k$ and let $v$ be the anchor priority. The competitor intensity is $t-s/k+v s/k$. The polynomial $q(x)=\prod_{r\in R}(1-x/r)$ at twelve roots in pairs starting at $1,4,7,10,13,16$ is an integer-point upper bound for $\mathbf1_{x=0}$. Multiply its falling-factorial coefficient $q_i$ by the Phase 37 factor at order $i+2$ to form $q_{\rm adj}$. The pair density is bounded by the opponent rate in $B$ times

~~~math
B_h=\min\left(
  (s/k)\mathrm{factor}_2,\,
  \int_{t-s/k}^{t}q_{\rm adj}(x)\,dx
\right).
~~~

In the local CRT proof fix the relative column of the second tag to $d$. It lies outside the competitor regions and contributes its one prescribed column and residue density. The other coordinates sum over their respective sign windows. The Gaussian lattice sum has the same leading factor per distinct coordinate, and omission of repeated source sites costs $o(1)$. Restricting the opponent's capped mark to $B$ simply inserts its residue density in both bounds. Averaging the independent priorities gives the integral. Even total tuple orders use the Selberg upper bounds, and odd orders use band lower bounds. They range through 14 with the same exponent inequalities as Phase 37. One can sum over finitely many $d$ first, since the remaining tail admits the old one-source exponential-moment bound. [Phase 36 tuple comparison, Prop. 2.3](../phase36/w1-eplus-simple-nonnormality-gemini.md#23-self-contained-two-sided-crt-comparison-and-the-j-tuple-moment-theorem)

For $K(m,L)=\sum_{d\ge L}\min(1,m2^{-d})$, the entire saturated unit-mark tail at omitted count $w$ is $K(1,D+\ell_0-w)$. Expand this as its value at zero plus increments multiplied by the events $W>i$. Each increment now costs its weight times $\min(B_h,\Pr(W>i))$ and the opponent rate. This is an exact layer decomposition for squarefree sources. For ordinary marks, the increment of $\min(1,x)$ on doubling $x$ is bounded by $\min(1/2,x)$. The latter bound and the initial capped term are concave in the nonnegative odd mark. Summing over mark classes allows use of the opponent's mean mark in these upper bounds. The replay also tests the unconditional one-source saturated charge. It uses only marginal omitted-mark probabilities and an unmarked pair estimate, with no hypothesis on the joint omitted counts.

For the companion, use the Phase 37 nonnegative window conservation inequality and even Bonferroni estimates at orders $2,4,\ldots,14$. All integer widths from $2$ to $6k$ enter the optimization. The raw plus and minus caps for the ordinary family are $0.582092207,0.336438585$ per source. After the exact loss deductions, signed-floor conservation gives $f_0^-$ or $f_1^-$. The old uniform bound covers $k\ge30$. [Phase 37 companion and uniform proofs](../phase37/w1-signed-descent-sol-gemini.md#34-companion-lower-bound-companion_floor-via-even-bonferroni)

## 2. Fixed-window tests and frequency envelopes

Let $R_j$ be the signed bit load and $V_j=\sum_{i=1}^H2^{H-i}R_{j+i}$. If the terminal carry lies in $[-L,L]$, the exact set of possible carries at cut $j$ consists of the consecutive integers from $\lfloor(V_j-L)/2^H\rfloor$ to $\lfloor(V_j+L)/2^H\rfloor$. If the endpoints agree, the parity of $R_j$ plus that carry determines the output bit. Otherwise its range is $[0,1]$. A strict upper bound below $1/2$ for the average upper bit classifier plus terminal overflow probability suffices for binary simple nonnormality. The lower test subtracts the overflow probability. Each test uses one bounded raw-window statistic and a carry-tail bound.

The fixed nominal columns in a factorial-moment proof of $H_{\rm win}(k)$ or $H_{\rm Poi}(k)$ correspond to narrow target atoms. A true arrival can have any of the omitted-count displacements. Summing over their aliases needs the joint arithmetic weights or a comparison uniform across the aliases. The one-source stick-breaking law leaves those weights undetermined. The guarded estimate uses a minimum of upper bounds and leaves the fixed-window joint law open. BA-75's parity-marginal relaxation still includes balance. [Phase 37 transducer and BA-75](../phase37/w1-signed-transducer-sonnet.md)

The new ordinary binary cluster envelopes include $[0.206807,0.496200]$ at $k=18$, $[0.217475,0.481692]$ at $k=20$ and $[0.298053,0.377341]$ at $k=78$. The Phase 37 bounds at $k=20$ and $k=78$ were $[0.198262,0.499260]$ and $[0.290232,0.384298]$. For the squarefree series the replay gives $[0.203853,0.498352]$ at $k=16$ and $[0.300319,0.373878]$ at $k=78$. At the smallest stretches the only nontrivial bracket from this selector is $[0,0.998188]$ for squarefree $k=3$. These are cluster envelopes.

## 3. Grouped-prime budgets and power-of-two radices

For the metric $m=\mathrm{popcount}$ or $m=\mathrm{NAFweight}$, multiplying two minimal unit representations gives $m(xy)\le m(x)m(y)$. For NAF the units are signed. Isolate the six smallest odd primes. The exponent $e$ at $p$ has mean weight $(1-1/p)p^{-e}$ and odd factor $\mathrm{odd}(e+1)$. Retain the paths with exponents $e<18$ and product marks at most 675. The replay convolves ordinary path mass and path mass weighted by the product of the individual metrics. With the two-adic multiplier $t$, it subtracts a lower bound for the mean saving $m(t)\prod_p m(\mathrm{odd}(e_p+1))-m(t\prod_p\mathrm{odd}(e_p+1))$ on retained paths. Every path saving is nonnegative. The rounded-down plain mass loses fewer than $6\cdot675$ grid units, since subprobability convolution contracts mass and there are at most 675 supported states at each step. For the subtractive term multiply this loss by the bit length of $675t$.

The remaining primes through $10^4$ use upper Euler factors. Each larger factor is at most $1+p^{-2}$ from the first four exponents and $m(\mathrm{odd}(e+1))\le e+1$. Bound the tail product by the reciprocal of $1-1/(2(10^4-1))$. The resulting bound for the mean odd-part popcount over odd sources is $1.164184414$, down from the Phase 37 multiplicative bound $1.177436$. The two-adic mixture uses $t=1$ for positive coefficients, $t=\mathrm{odd}(a-1)$ for valuation $a\ge2$, and the geometric majorant for $a>40$. Absolute convergence of the divisor-sum majorants justifies passing from bounded residue classes to the mean.

NAF expansion of each raw coefficient shifts its units by $O(\log m)$, with the same $o(N)$ boundary spill and carry estimates as Phase 37. At $k=3$ the signed unit density is at most $0.303977546$. The Phase 37 block floor at length eight is $313/1024$. Every length $8,\ldots,15$ clears the new bound, giving every $\ell\ge8$ by superadditivity. The length-seven floor $135/448$ lies below the present upper budget. Enforcing no adjacent canonical units within each block and testing a boundary potential for the end nonzero state gave the same finite floors at lengths two to eight. At squarefree $k=3$ the raw density $1/4$ equals both the base-4 and base-8 floors. A positive-density saving from same-column cancellation or a stricter aligned block functional would resolve that equality test. At $k=2$, the squarefree budget is $3/8$ and the grouped ordinary budget also exceeds $1/3$, the limiting NAF floor.

## 4. Ordinary $E(4)$ below discrepancy $0.9$

Let $O_G$ be the lower prefix probability that the raw bit window $[j+1,j+G]$ contains at least one arrival. Use the ordinary least-bit source process, with nominal shift $v_2(\tau_{\le z}(m))$ and omitted displacement $W$ on good sources. For integers $0\le L\le R$, use the nominal inner interval $[j+1+R,j+G+L]$. Its $G-(R-L)$ columns lie in the true window after any shift in $[L,R]$. A source with $W<L$ can escape to the right on at most $L-W$ starts, and one with $W>R$ can escape to the left on at most $W-R$ starts. Summing over sources gives an upper loss per column of $(\mathbb E[(L-W)_+]+\mathbb E[(W-R)_+])/k$. No other bit of a source is needed.

Let $X_j$ be the good nominal count in the inner interval. The unanchored CRT sum of order $i$ in this interval has the same two-sided factors as the companion. To see this directly, prescribe the $i$ target nominal offsets and fix the cut residue. For distinct source sites in the central strip, the joint Gaussian lattice sum contributes $k^{-i}$ after the residues are summed. The strip and product-cutoff estimates and the log-band and Selberg exponents are the same in total order $i$ as in the anchored proof. The density of allowable smooth classes tends to one when the caps grow. For ordinary coefficients the valuation correction at the capped primes is periodic and squares above the caps are counted by the same exclusion tests. This uses the same unanchored comparison as Phase 37's companion calculation, with all source residue classes allowed. [Phase 37 unanchored moment comparison](../phase37/w1-ordinary-squarefree-sol.md#finite-order-comparison-for-the-truncated-stream)

For $G=13,L=2,R=9,k=2$, the comparison intensity is $3$. The upper void polynomial uses fourteen roots in pairs starting at $1,3,5,7,9,12,15$. Each odd falling-factorial coefficient multiplies a lower moment bound and each even coefficient an upper moment bound. On nonnegative integers the polynomial dominates the void indicator. Its expected upper bound plus the escape cost gives $O_{13}\ge0.929115632$.

If a completed zero window contains positive raw mass then its left carry is at least one. Therefore the probability that a completed length-$G$ window contains a one, plus the mean carry, is at least $O_G$. The first probability equals the digit-one frequency plus the mean of the zero-run lengths capped at $G-1$, counted once per complete run and normalized by the prefix length. The carry mean equals $C/k$ minus the digit-one frequency, up to vanishing endpoints. At $G=13$ normalized capped zero-run mass (divided by $G-1$) is thus at least $0.021629802$. Insert this as $t_0$ in the Phase 37 radial and separated-chain bounds. For $1\le r\le8$ the radial floor is $(r+1)t_0$ at norm $2^{-r-1}$. The exact length comparisons give $D^+(E(4);2)\le0.882230790$. The argument eliminates the need for a stronger transition-only input and leaves the critical carry mean open. [Phase 37 arc lemma and carry closure](../phase37/w1-ordinary-squarefree-sol.md#3-binary-discrepancy-for-the-ordinary-series)

## 5. Critical $E^*(2)$ has power savings for both constant words

Write $A_j=\#\{n:n-\omega(n)=j\}$ for the nonnegative raw count, $d_j$ for the completed digit and $c_j$ for the full carry. Use $A_j+c_j=d_j+2c_{j-1}$. The Phase 37 inputs are superpolynomial bounds on fixed-fraction raw-window deviations, bounded carry moments of every fixed order over prefix cluster laws, and the truncated Gaussian/CRT moment comparison. In the following argument the prefix upper limit is always taken first. [Phase 37 critical seam and count comparison](../phase37/w1-ordinary-squarefree-sol.md#2-recovery-at-the-critical-stretch-and-consequences-for-gaps)

Fix $A>0$ and a large word length $W$. Set $v=\lfloor W^{1/2}\rfloor$, choose $m\asymp W^{1/2}$ disjoint subwindows of width $v$ separated by gaps of at least $v$, and reserve the last $v$ columns as a guard. For $1^W$, summing the recurrence in any selected subwindow gives

~~~math
S_i\ge v-c_{\mathrm{right},i},
~~~

where $S_i$ is its true raw count. For $0^W$ the same inequality holds whenever the final guard contains a raw arrival. Indeed, a zero carry during a completed zero run forces all subsequent carries and raw entries in that run to be zero. Thus all starting carries inside the selected subwindows are at least one. Summing the recurrence gives $S_i=\sum d_j+\sum c_{j-1}+c_{\mathrm{left},i}-c_{\mathrm{right},i}$, proving the assertion. The final raw void has probability $O_A(W^{-A})$ by long-window concentration, with a sufficiently large power in that input. The union of events $c_{\mathrm{right},i}>M=\lceil W^{1/8}\rceil$ has the same bound by the carry moment estimates.

We need a comparison for growing windows only. For any fixed degree $r$ and any exponent $B>0$, use the Phase 37 truncated squarefree proxy with a strip $T=W^C$, $\beta=W^{-C'}$ for sufficiently large fixed $C,C'$, and a displacement cap $B_0=O_{A,B,r}(\log W)$. Translate each selected bin only at its right edge by adding $B_0$ columns. The adjusted bins stay disjoint. Outside an event of upper probability $O_A(W^{-A})$, the true $S_i$ is at most the proxy count $Z_i$ in its adjusted bin, simultaneously for all $i$. In detail, the full hit column lies to the left of the proxy by the omitted count plus the fixed small-prime correction. The exponential moment for the omitted count is bounded by $\beta^{-O(1)}$. Choosing the constant in $B_0$ absorbs all the discarded mass, even after multiplying by $O(W)$ starts per source. The strip omission and the hit-product cutoff give the analogous bounds via the choices of $T,\beta$.

Mixed raw moments of total degree at most $r$ for any fixed list of adjusted bins are within $O(W^{-B})$, in upper absolute prefix limit, of the corresponding independent Poisson moments with mean $v+B_0$ in each bin. For this extension of the Phase 37 moment calculation, label every coordinate of the source-partition expansion by its target bin. A repeated source within a bin contributes that bin's count factor once. A source shared between different bins gives zero because the bins are disjoint. For distinct sites the local Gaussian lattice sums factor with one count factor per source. The total target span is $O(W)$, fixed while the prefix tends to infinity. Each target-offset factor is bounded by $O(W)$. Thus the absolute error for order $d\le r$ is bounded by $O_r(W^d(\beta+T^{-2}+\text{band error}))$, after the vanishing CRT endpoint errors. Choosing band error $O(W^{-B-r-2})$ requires initial band degree $O_{B,r}(\log W)$. The CRT exponent remains below one with the chosen $\beta$. This argument is uniform in the choices of the at most $r$ bins for each $W$, because all the fixed-width targets have the same strip and sieve bounds. It gives a moment comparison even when the number of available bins increases.

Put $X_i=(Z_i-v+M)/\lceil \sqrt v\rceil$ and $g(x)=-x(x-1)^2$. Either of the constant words implies all $X_i\ge0$ on the good event above, so the average of $g(X_i)$ is nonpositive. In the independent Poisson comparison, the expectation of each $g(X_i)$ tends to $2$. This follows from the first three centered moments $0,\lambda,\lambda$ of a Poisson variable of mean $\lambda=v+B_0$, since $B_0+M=o(\sqrt v)$. All fixed moments of the centered standardized variables are bounded by the centered moment partition formula. For even order $2p$, the centered moment of the average of the $m$ independent cubic scores is $O_p(m^{-p})$ by independence and the absence of singleton terms in the expansion.

Apply the mixed proxy estimate with degree $6p$ and sufficiently large $B$ to the same polynomial in the empirical counts. Expansion into the raw moments uses coefficients bounded by a fixed power of $W$ for fixed $p$, and normalization by $m^{2p}$ cancels the number of bin-index choices. The empirical centered moment then has the same $O_p(m^{-p})$ bound plus $O_A(W^{-A})$. Since the reference mean is at least one for sufficiently large $W$, Markov bounds the probability of a nonpositive empirical average by the centered moment. Take $p>2A$. This proves the asserted bounds for both constant words. The proof has kept all orders fixed as the prefix grows and uses no limit law for a single fixed bin.

For the carry error let $a=2^{-W}\sum_{i\ge1}2^{-i}A_{j+W+i}$ be the omitted unwrapped tail. If $a<2^{-r}$ and the carry floor increases, the completed phase at $j$ is below $2^{-r}$. Consequently

~~~math
0\le c_j-c_j^{[W]}
\le a+\mathbf1_{d_{j+1}\cdots d_{j+r}=0^r}+\mathbf1_{a\ge2^{-r}}.
~~~

The mean of $a$ has upper limit $2^{-W}$. Take $r=\lfloor W/2\rfloor$ and apply the new word bound. This gives power savings for every fixed inverse power in the carry truncation. The same constant-word bounds give power savings for the first-moment tails of complete zero and one runs, since a run of length $g>2W$ contributes at least $g/2$ occurrences of the corresponding length-$W$ word. [Finite-window recovery inequality](../phase35/lambert-aggregation.md#2-zero-run-tails-multiple-one-extensions-and-true-carry-means)

**Finite measurement.** The exact first 32,768 cuts have 9,638 raw holes, 14,525 raw singletons, and 8,605 raw entries at least two. The width-$1,2,4,8,16$ carry means are $4329/16384,6253/16384,7363/16384,1879/4096,15061/32768$. The exact full-prefix carry mean is $15065/32768$, below $1/2$ on this prefix. The asymptotic comparison remains open. To certify the prefix, the replay sieves all sources that can hit through cutoff $R=N+64$. The residual weighted mass at the $N$-th cut lies between zero and $2^{N-R}(R+2)$ by $2^{\omega(n)}\le n$. The two floors at cut $N$ agree. One exact backward carry pass determines the finished prefix.

## 6. Multi-one words from a residue and a terminal carry

For any nonnegative raw window $(A_{j+1},\ldots,A_{j+h})$, let $V=\sum_{i=1}^h2^{h-i}A_{j+i}$. The integer represented by its output digit block is $(V+c_{j+h})\bmod 2^h$. Hence a lower bound can count any disjoint collection of pairs of raw residue classes and terminal carry classes with the correct sum. For example raw $(1,1)$ with terminal carry zero and raw $(0,2)$ with terminal carry one both give the word 11. Raw $(0,2,1)$ with terminal zero and raw $(0,2,0)$ with terminal one both give 101. These include signatures using only singleton arrivals or power-of-two piles. They follow from the same floor-free closure as the single-pile test.

A right guard can be replaced by a residue-compatible continuation whose terminal carry range certifies the required class. The improved critical recovery bounds the guard approximation error for large fixed width. The unresolved part is a positive lower bound for one of these actual raw-residue-and-carry events. Exact isolation of non-power-of-two piles still needs short-scale coincidence and void information. BA-73 excludes identification of its marked diagonal from transverse fixed-order label tests with disjoint supports, and BA-78 records the hypotheses missing from GGPY transfer. The residue test supplies additional sufficient arithmetic events and leaves their frequencies open. [BA-73 and BA-78](../../docs/atlas/barriers.toml) · [Phase 37 isolated-pile test](../phase37/w1-ordinary-squarefree-sol.md#4-carry-closure-tests-and-isolation)

## 7. Dyadic coefficient cancellation and change of common summand

Both families obey $E_+(Q)=E(Q)-2E(Q^2)$ with the corresponding star convention. Write $X=E(Q)$, $Y=2E(Q^2)$. Let $K$ retain the even-index coefficients of $X$ and set $P=X-K$, $M=Y-K$. Coefficientwise $K$ is the minimum of the two nonnegative rows. The overlap at valuation one cancels exactly. At valuation at least two, the difference is negative. This agrees with the disjoint signed coefficient expansions of §1.

For ordinary $E$ the identity $\tau(2n)=2\tau(n)-\mathbf1_{2\mid n}\tau(n/2)$ gives $K(Q)=2E(Q^2)-E(Q^4)$ and $M(Q)=E(Q^4)$. For the squarefree row, $M^*(Q)=K^*(Q^2)$ follows by halving even indices of valuation at least two. Thus

~~~math
K^*(Q)+K^*(Q^2)=2E^*(Q^2),
\qquad
K^*(Q)=2\sum_{i\ge1}(-1)^{i-1}E^*(Q^{2^i}).
~~~

Absolute convergence justifies the regrouping and makes this an explicit overlap series on the original exponent clock.

For binary phases let $J_j(A,K)=\lfloor\{2^j A\}+\{2^j K\}\rfloor$ be the extra carry on adding $K$ to a canonical expansion, and $I_j(A,B)=\mathbf1_{\{2^jA\}<\{2^jB\}}$. Then the exact comparison-borrow change is

~~~math
I_j(P+K,M+K)-I_j(P,M)=J_j(P,K)-J_j(M,K).
~~~

This follows by taking floors of the difference of the two fractional phases. The digit difference $d_j(P+K)-d_j(M+K)$ changes from $d_j(P)-d_j(M)$ by the same difference of addend carries at $j$ minus twice that at $j-1$. These changes cancel in the exact completed signed digit identity. Thus both common-summand presentations give the same clock-level digit test, with an explicit bounded coboundary in their two separate prefix averages. The identity applies to any common summand, while the coefficient calculation gives a concrete choice for both Lambert rows. Short-scale joint mark or carry estimates are still needed to classify the smallest stretches.

## Reproduction

Run **python3 -B scripts/phase38_lambert_closure_sol.py** from the repository. The replay uses only standard-library arithmetic and existing repository certificate modules. It checks the finite signed-window classifier, examples for the multi-one words, coefficient and borrow identities, radix floors, sieve polynomials, and the directed rational comparisons. Orbit statistics are printed with a finite-measurement label. The AST check covers the script and its five imported certificate sources.
