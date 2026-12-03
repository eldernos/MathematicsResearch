# Lambert digits at critical and signed stretches

For the critical squarefree Lambert value the upper extreme discrepancy of the binary doubling orbit satisfies

$$
D^+(E^*(2);2)\le 0.994447110,\qquad
E^*(2)=\sum_{n\ge1}\frac{\mu(n)^2}{2^n-1}=\sum_{m\ge1}2^{\omega(m)-m}.
$$

Here $\omega(m)$ counts distinct prime factors. The raw arrival at $m-\omega(m)$ occurs for **every positive integer** $m$, including 1. Extreme discrepancy takes the supremum over half-open circle arcs of the excess of empirical mass over length, then the upper prefix limit. A width of **22,000** gives upper mean carry-recovery error **0.001609059**. The combined lower frequency of $10^g1$ for $1\le g<432$ is at least $7.803\cdot10^{-12}$.

## Wave I structured header (Campaign IV §6)

- **Exact mathematical target.** Campaign IV, E1–E5 and F1–F4, assignment W1-EF-Lambert-Astra, base eb33c1803a9f890a88fc9037f0f5de27de94f154. Test the critical discrepancy, carry, prescribed-word and intrinsic-information thresholds, the three ordinary discrepancy and carry tests, binary signed descent at ordinary 15 and squarefree 14, and collective compression at octal stretch three.
- **Established inputs.** The nominal path comparison, directed trial, terminal bounds, fixed-squarefull-part matching, signed selector and marked two-tag upper comparison are paper inputs from the linked notes. The one-source stick-breaking recurrence, Mertens estimates and their stated shell versions supply the prime statistics.
- **Current decisive obstruction.** The critical fixed-width packed ramp has unknown arithmetic mean. For signed binary the joint displacement of nearby pairs still costs more in the robust upper envelope than the remaining descent margin. The octal matching credit remains far below the uniform-marginal deficit.
- **Proposed method.** Taper the right edge of a nominal deficit by the actual binary tail, allow a left buffer on a restart grid, and price both by the one-source displacement law. Clamp signed marks to virtual bands while retaining their overlapping fractional load. Count profitable packets with a common tag intensity and a separate diagonal in the second moment.
- **Independent alternative.** Control critical block mass by squared boundary flux. Compare the collision probabilities of the physical residue and the digit block without a sign assumption on the carry bias. Exclude ordinary stationary laws by simultaneous high plateaux of arbitrary finite height and length.
- **Weakest sufficient new theorem in these tests.** A fixed-width packed ramp with the strict margin in §2 decides the corresponding critical carry direction. A positive lower collision-entropy rate for the critical arithmetic residues transfers exactly. Reductions exceeding 0.002541799 and 0.006904887 in the new signed ceilings suffice for ordinary 15 and squarefree 14 respectively.
- **Evidence classification.** **Paper proof** covers the arithmetic and probabilistic deductions. **Finite certificate** covers directed rational enclosures and finite recursions. **External input** and **Conditional** are identified at use. **Open** records the unresolved arithmetic conclusions. Cross-model review is not independent human peer review. [Standalone verifier](../../scripts/phase42_lambert_astra.py)

## 1. Tapered deficits and sparse restarts (E1)

**Paper proof.** Write $A_i$ for the raw multiplicity, $Y_j=\sum_{h\ge1}2^{-h}A_{j+h}$ and $c_j=\lfloor Y_j\rfloor$. On a fixed-ratio source shell ending at $X$, at inverse cutoff $u=2^q$ the actual column is the nominal column minus $T=\omega_{>X^{1/u}}(m)$. For a path of $a$ unit bins use retained nominal counts $Z_i$. The Phase 41 whole-path lower comparison applies to any reference event, with loss $2^{-59}$ and discarded-source rate at most $2^{-60}$, whenever its four exponent inequalities hold. The reference consists of independent mean-one Poisson counts. The verifier checks those inequalities for each new $(a,q)$; all parameters are fixed before passing to the shell limit. Taking successively more terminal dyadic shells gives the prefix estimates. [Path comparison and source-shell estimates](../phase41/w3-cross-track-exploitation-astra.md#2-critical-discrepancy-by-a-reflected-count-process)

Allow the left cut $l$ and the right cut $r$ of a nominal suffix $(l,r]$ to lie on prescribed grids. Its physical trial is $(l-L,r-b]$. A nominal deficit of at least $b-L+1$ puts the retained count strictly below the physical length. A source from before or at $l$ can enter the trial or its tail only if it crosses $l-L$ to the right relative to the proposed left translation. The mean number of such sources at a fixed left cut is bounded by $\mathbb E(L-T)_+$: summing the indicator over cuts charges precisely that many cuts per source. A source from within the nominal suffix contributes **at most one** to the physical raw sum plus the real terminal tail, whatever its displacement.

For sources beyond $r$ charge one when they arrive at or before $r-b$, and $2^{-h}$ at physical distance $h>0$ after that endpoint. If their total charge is below one, the **integer** raw sum plus $c_{r-b}$ is still at most the nominal suffix count, outside the left-crossing and discard exceptions. For a source with displacement $T$ summing the charge over right cuts costs

$$
(T-b)_+ + 2^{-(b-T)_+}.
$$

Indeed a source at nominal distance $d\ge1$ has physical distance $b+d-T$, and the strictly positive-distance geometric series sums to one when it starts at one. For $M_i=\mathbb E(T-i)_+$, the upper failure probability per tested right cut is bounded, for $b\ge1$, by

$$
\Lambda_b=2^{-b}(1+M_0)+\tfrac12M_b+
\sum_{i=1}^{b-1}2^{-(b-i+1)}M_i.
$$

This follows by summing the first differences of the bounded exponential term and using $\Pr(T>i)=M_i-M_{i+1}$. All final coefficients are positive. Crossing counts use shell averages of the single-source price, without conditioning on which suffix succeeded. Fixed cuts pay by a union bound over their grids.

For right cuts in $(X/2,X]$, truncate the positive-distance charge at depth $K$. A contributing source has nominal column greater than $r$ and physical column at most $r-b+K$. Its displacement from its source index is $O(\log m)$, so only $X/2<m\le X+K+O(\log X)$ can contribute at fixed $K$. The upper boundary strip has vanishing relative size. At each depth $h>K$, the translated shell contains at most $X/2+O(\log(X+h+2))$ arrivals by the same displacement bound. Weighting by $2^{-h}$ and dividing by the shell length bounds the omitted mean charge by $2^{-K}(1+o(1))$ as $X\to\infty$ for fixed $K$. Now let $K\to\infty$.

**External input.** Billingsley’s prime-factor limit gives the one-source law of $T(u)$ on fixed-ratio shells. Mertens’ weighted and reciprocal prime sums give the integral recurrence and the mean used below. For $F_i(u)=\Pr(T(u)\le i)$ and $M_i(u)=\mathbb E(T(u)-i)_+$ the stick-breaking recurrence, for either function $H_i$, is

$$
uH_i(u)=\int_{u-1}^u H_i(t)\,dt+\int_0^{u-1}H_{i-1}(t)\,dt,\qquad u>1 .
$$

It conditions on the first uniform stick and the scaled remainder. For CDFs use $F_{-1}=0$ and initial value 1. For stop losses use $M_0(u)=\log u$ above 1 and all stop losses zero below 1. CDFs decrease and stop losses increase with $u$. [One-source law, recurrence and conditioning](../phase37/w1-signed-descent-sol-gemini.md)

**Finite certificate.** The geometric mesh starts at zero in units of $1/64$, stepping by $\max(1,\lfloor x/512\rfloor)$ up to the exact target. Integrate upper CDFs by left rectangles. Integrate upper stop losses by right rectangles. For a new node $x$ in mesh units, the new unknown in its self integral has coefficient $\min(64,x-x_{\rm prev})$; move it to the left. The other integral ends at $y=x-64$. If $y<x_{\rm prev}$, use the stored right-endpoint rectangles for the preceding level, including the fraction of the cell containing $y$. If $y\ge x_{\rm prev}$, use the stored area through $x_{\rm prev}$ and multiply the remaining width $y-x_{\rm prev}$ by the preceding level’s new upper ordinate at $x$. The base logarithm integrates the upper left sums for $1/t$ starting at 1. All ordinates round up on a $2^{64}$ grid. Areas use the same step function on both sides of each subtraction, so partial-cell subtraction computes an upper rectangle integral exactly.

For the reference deficit start at zero, add $1-Z_i$, and allow restart at zero only at admissible left cuts. Check for success only at admissible right cuts. The backward recursion sets success to one at the threshold on a checkpoint, kills transitions with $Z_i\ge16$, clips large positive states at threshold plus 20, and kills underflow below the negative cap when restarts are sparse. With unrestricted restarts negative values reset to zero. Each change gives a lower probability by monotonicity or deletion. The transition weights use the odd partial sum of degree 25 for $e^{-1}$, with every weight and backward expectation rounded down on the same grid. Three draws are independently enumerated in the replay.

* **Discrepancy.** Use $a=750,q=26,b=34,L=6$, left spacing 12, right spacing 25. Following the last possible physical end, take a guard of width 40; the total physical window has length $H=762$. Any earlier successful end can use that same following guard. A nonempty guard and a strict deficit of raw sum plus terminal carry force a digit transition 01 by the directed trial lemma. For guard failure take the last 10 nominal positions at cutoff $2^{16}$, an order-48 upper void polynomial and $M_{30}(2^{16})$ for crossing its left edge. Specifically the upper void is $\sum_{i=0}^{48}(-10)^i/i!+\delta\sum_{i=0}^{48}10^i/i!$ where the verifier bounds the Phase 40 comparison error $\delta$ using $k!/\lambda^k\le 2^{-\lfloor k/2\rfloor}$ for $\lambda=2^{16}/(8\cdot48)$ and $k=\lfloor\lambda\rfloor$. The first $\lfloor k/2\rfloor$ factors in the product of $i/\lambda$ are at most $1/2$, and the rest are at most one. Subtract this guard charge including crossing, $750\,2^{-60}$, the path error, 63 left-cut charges and 30 right-cut charges. This gives directed lower frequency $d\ge0.386953985$. For $2\le s<H$ the mixed $s$-window frequency is at least $sd/(H-1)$ by the directed run comparison. With $\eta=1-2^{-31}$ take the minimum of $1/32,d,\eta/4$ and $sd/(H-1)+\eta\,2^{-s-1}$ over those $s$. This bounds the gap from discrepancy one and gives the ceiling **0.994447110**. [Directed lemma and arc geometry](../phase40/w3-cross-track-exploitation-astra.md#2-critical-squarefree-windows-and-ordinary-marked-packing)
* **Recovery.** A deficit certifies at least one zero carry among the trial's starting carries by telescoping. Such a reset rules out a positive truncation error; the upper mean error is at most the probability of a busy window plus $2^{-a}$. Use $L=0$, all restarts and no guard. With $(a,q,b,\mathrm{spacing})=(22000,36,54,40)$ the upper error is **0.001609059**; with $(36000,37,57,30)$ it is **0.000642566**. These compare the reference failure probability as one event, deducting the arithmetic exceptions once per cut or path as appropriate. [Recovery identity and busy-window bound](../phase40/w1-critical-squarefree-astra.md#3-recovery-by-ruling-out-a-busy-carry-window)
* **Combined gaps.** For this rarer event use the hard terminal test in Phase 41 on two adjacent 216-column trials, one checked right endpoint per trial, $q=25$, buffer 45, terminal depth 7. Both reflected deficits must reach 53. Subtract from the square of the one-trial reference probability a single 432-bin comparison error, $432\,2^{-60}$ and twice the sum of $M_{45}(2^{25})$, the inherited terminal bound $46\cdot10^{-17}$, and the guard-void bound. The guard uses width 52, inner 19, $q'=16$, order 104 and $M_{33}(2^{16})$ for crossing. Two disjoint occurrences of 01 enclose a complete positive zero run. A run can witness at most 432 starts. Division gives the stated **combined** lower bound. **Open.** The individual lower frequencies of 11, 101 and 1001.

## 2. Squared flux, fair-bit dependence and the carry sign (E2)

**Paper proof.** A transport with one source at each distinct integer nominal site $u_m$ moves it to $u_m+d_m$. At cut $j$ let $F_j$ be net crossings to the left. For integer $p\ge1$,

$$
\sum_j |F_j|^p\le\sum_m |d_m|^p .
$$

For $a$ crossings from one side, rank the nominal sites by distance from the cut, starting at 1 on each side (distance $j-u_m+1$ on the left and $u_m-j$ on the right). The sum of $h^p-(h-1)^p$ over their distances is at least $a^p$. Netting both directions can only decrease this bound. Summing over the cuts traversed by each source gives exactly $|d_m|^p$ on the right. This use of distinct nominal sites is specific to the comparison with a translated integer lattice.

Put $L_N=1+\log\log(3N)$ and take a uniform cut in a prefix of length $N$. For even fixed $p\ge2$, translate the source lattice by minus the nearest integer to $\sum_{r\le(3N)^{1/(2p)}}1/r$, with the sum over primes. Then $\sum_{m\le3N}|d_m|^p=O_p(N L_N^{p/2})$. Indeed mixed divisibility moments through order $p$ of the truncated count agree with the independent Bernoulli model up to $O_p(N^{-1/2}(1+L_N)^p)$ in the normalized centered moment, by counting multiples of the prime products. After centering the independent variables, each surviving prime appears at least twice, giving $O_p(L_N^{p/2})$. There are at most $2p$ larger primes per source. Mertens' reciprocal-prime estimate is the **External input**. For $w\le N$ the relevant cuts through $2N$ receive no sources from beyond $3N$ at large $N$. The nominal block count is exactly $w$, and the actual count $S_w$ differs by a difference of two fluxes. Consequently

$$
\mathbb E_N |S_w-w|^p=O_p(L_N^{p/2}).
$$

The bound is uniform for subwindows translated anywhere within a width-$w$ path. Under a convolution of iid fair bits and an independent nonnegative residual, a block sum falls within $h$ of $w$ with probability at most $O((1+h)/\sqrt w)$, by conditioning on the residual and using the central binomial atom. For $w/L_N\to\infty$ choose $h$ of order $\sqrt{L_N}(w/L_N)^{1/(2p+2)}$. The two error probabilities give

$$
\|P_N-Q_N\|_{\rm TV}\ge 1-O_p\big((L_N/w)^{p/(2p+2)}\big).
$$

The nonlinear squared block mass already gives exponent $1/3$; every fixed exponent below $1/2$ is available. More generally, if the actual window can be represented as $B+Y$ with $B$ iid fair but allowed to depend on $Y$, it requires $I(B;Y)\gg\lfloor w/(K L_N)\rfloor$ bits for a sufficiently large absolute $K$ (up to rounding the subblock length up). Partition into blocks of $\lceil K L_N\rceil$. At each block the event $|S-\lceil K L_N\rceil|\le A\sqrt{L_N}$ has probability at least $3/4$ by the squared bound for sufficiently large fixed $A$, and at most $1/4$ under the product of the two block marginals for sufficiently large $K$. Data processing for relative entropy, applied to this binary event, gives a constant positive mutual information. Independence of the bit blocks and subadditivity of conditional entropy permit summing the block lower bounds. This is an arithmetic constraint on a putative decomposition, with no independent-prime assumption.

**Paper proof, exact missing statistic.** At fixed $w$, set $M=2^w$ and $R=(\sum_{h=1}^w 2^{w-h}A_{j+h})\bmod M$. At any common prefix cluster law with mean carry $\kappa$,

$$
\kappa-\tfrac12=\frac{(M-1)/2-\mathbb E R}{M}-\frac1{2M}+e_w,\qquad
0\le e_w\le\varepsilon_w .
$$

Here $e_w$ is the mean carry truncation error, bounded as in §1. This is the raw mean-one telescope applied to the truncated floor. The signed first moment of the packed residue about its reflected midpoint, with the indicated error, suffices in either direction. At width 22,000 the undecided interval for this normalized moment has width at most 0.001609059. Even uniformly bounded discrepancy of *all raw block sums* is compatible with the exact critical mean: the stationary shift of the periodic row $0,2$ has block-sum error at most one, real tails alternating $2/3,4/3$, and mean carry one half. **Open.** The sign on the actual arithmetic row. The growing-window exclusion does not supply the fixed-width reflected residue mean.

## 3. Collision exponents across the critical carry (E5)

**Paper proof.** The stationary terminal carry has tails of every polynomial order, uniformly in prefix cluster laws. Here are details because a mean bound alone gives a weaker collision transfer. For an integer level $K$ choose $q=\lceil2\log_2 K\rceil$ and any fixed factorial order $r\ge2$. Cover a raw column by the nominal interval of width $1+b$ to its right, where $b=q+\lceil(r+3)\log_2 K\rceil$. Retained nominal count $Z$ has upper factorial moment $\mathbb E(Z)_r\le 2(1+b)^r$ for sufficiently large $K$ by the Phase 40 comparison. The expected missing count per cut is at most $(1+b)\eta_q+2^{q-b-1}$, using the discard and crossing budgets. At fixed $r$ the trim loss $\eta_q\le16\lfloor2^q/(8r)\rfloor!/(2^q/(8r))^{\lfloor2^q/(8r)\rfloor}$ decays faster than every inverse power of $K$. Use $(Z-K)_+\ll_r (Z)_r/K^{r-1}$ for $K\ge2r$. Jensen's inequality for the geometric weights bounds the upper mean of $(Y_j-K)_+$ by the same estimate for a raw column. Truncation of the geometric sum is justified by the prefix majorant $N+O(\log(N+i+2))$ for raw arrivals in a shifted $N$-column window. Thus for every fixed $s$ the limiting probability of $c_j>2K$ is $O_s(K^{-s})$, by choosing $r>s+2$. For the event $C\ge K$ below, use the preceding bound at $\lfloor(K-1)/2\rfloor$. This gives $\Pr(C\ge K)=O_s(K^{-s})$ after adjusting the constant. All cutoffs here are fixed **before** taking the prefix limit at each $K$. [Factorial comparison, crossings and Jensen bound](../phase41/w1-lambert-residues-sol.md#3-exact-trials-for-discrepancy-and-recovery-d6)

Let $D$ be the completed $w$-bit block viewed as an integer and $R$ its physical raw residue. They differ modulo $2^w$ by the terminal carry $C$. Write $J(X)=\sum_x\Pr(X=x)^2$, the probability of a match in two independent draws of the **whole** block. For any joint cluster law, split the distribution of $D$ according to $0\le C<K$ and its complement. Each small-carry slice is a translate of its raw subprobability. Minkowski followed by Cauchy–Schwarz gives

$$
\sqrt{J(D)}\le\sqrt{K J(R)}+\Pr(C\ge K).
$$

Indeed the sum of the squared norms of the slices is at most $J(R)$ because they are nonnegative. The same bound holds with $R,D$ interchanged. Taking $K=\lceil J(R)^{-1/(2s+1)}\rceil$ gives $J(D)\ll_s J(R)^{2s/(2s+1)}$, and conversely. Since both collisions lie in $[2^{-w},1]$, the difference of their normalized collision entropies tends to zero as $w\to\infty$: first fix $s$, then let $s$ increase. The constants are uniform in the joint cluster law.

For either upper or lower prefix exponents, fix $w$ and take a subsequence realizing the desired extremum, refining it so both block laws converge. If $L_R$ is the limiting raw collision probability, then $L_R\ge2^{-w}$. Use the single cutoff $K=\lceil L_R^{-1/(2s+1)}\rceil$ throughout this subsequence when taking the prefix limit in the slice bound. Interchanging the blocks gives the reverse estimate before taking $w\to\infty$.

**Conditional.** Exponential collision decay for actual packed raw residues is necessary and sufficient for positive lower *collision-entropy* rate of the completed digits. It suffices for positive lower Shannon entropy rate since Shannon entropy dominates collision entropy. For a two-copy conditional test, expose the right-hand raw suffix of both draws. At a new block the two local residues must differ by the already determined difference of suffix carries modulo the local radix. If on every suffix surviving agreement so far the conditional probability of that required difference is at most $1-\alpha$ on $m$ designated steps, the collision probability is at most $(1-\alpha)^m$ by iteration. A linear number of such steps suffices. **Open.** An arithmetic estimate for those conditional differences, or any positive unconditional critical entropy rate.

## 4. Ordinary raw cost, discrepancy and high plateaux (E3–E4)

**Paper proof.** For $E(2^k)=\sum_m\tau(m)2^{-km}$ write $B_j$ for the count of raw set bits and $C$ for the limiting mean of the binary popcount of $\tau(m)$. Its raw mean per bit is $C/k$. Use the Phase 24 Euler representation: multiply the independent local odd marks $\operatorname{odd}(e+1)$ with local masses $(p-1)/p^{e+1}$ and take the popcount of the product. The product of the local popcounts majorizes the popcount of a product. Finite-prime CRT and the summable squarefull majorant justify the arithmetic mean. [Euler model and original enclosure](../../scripts/phase24_digit_mass.py)

The verifier convolves exact local masses through 503, rounding down at scale $10^{25}$. Exponent caps are 48 for $p<16$ and 12 otherwise, and retained odd products are at most 16383. Frozen paths carry an upper **popcount-weighted** mass; each later local step multiplies it by an upper popcount factor. For a newly discarded exponent $e\ge t$ its weighted local tail is at most $(t+2)p^{-t}$ by the mean of the geometric excess. For other discarded states use their actual product popcount, and at rounding charge one tick times the popcount for each updated state. Thus the live masses are lower bounds and live weighted mass plus the frozen budget is an upper bound.

From 503 to $10^6$ track lower probabilities $a,b$ of no exponent above one, and of exactly one exponent two with the others at most one. At a prime the updates are $a(1-p^{-2})$ and $b(1-p^{-2})+a(p-1)/p^3$, rounded down. The multiplicative upper popcount factor $U$ uses $1+1/p^2$ per prime: the only excess below exponent four is one at exponent two, and the higher tail is at most $(4+1/(p-1))/p^4\le p^{-3}$. If $S,T$ are the live weighted sums with multipliers 1 and 3, the lower bound is $aS+bT$. The upper bound is $U(S+\mathrm{frozen})-b(2S-T)$ because the one-exception class realizes the indicated exact saving. Finally the sum of reciprocal prime squares beyond the sieve is at most $1/[2(10^6-1)]$ by the odd-integer integral bound. Use its complement on the lower side, and its reciprocal complement on the upper side.

**Finite certificate.** This gives $1.339112146765\le C\le1.339114424099$ and

$$
0.169556073382\le C/2-1/2\le 0.169557212050 .
$$

Insert the new upper $C$ in the Phase 40 zero-run budget at $(k,G)=(2,12),(3,10),(4,9)$. The respective occupancy floors are 0.930136115537, 0.811922370593 and 0.709211905533. Even discarding the small positive strict carry credit gives the following upper discrepancies, rounded upward:

$$
D^+(E(4);2)\le0.873994035096,\quad D^+(E(8);2)\le0.815649731172,\quad
D^+(E(16);2)\le0.797087751103 .
$$

The replay evaluates every length breakpoint of the published finite arc test with slope $(O_G-C/k)/(G-1)$. **Open.** The $0.85,0.80,0.75$ targets and the actual $E(4)$ carry direction. The new enclosure narrows the threshold to be tested. [Ordinary arc tests](../phase40/w1-ordinary-lambert-sol.md#2-discrepancy-from-a-two-sided-run-count-and-a-one-sided-arc)

**Paper proof.** For each fixed $k=2,3,4$ and all finite integers $h,L\ge2$,

$$
\liminf_N \Pr_N\big(\min_{0\le t<L} B_{j+t}\ge h\big)>0 .
$$

Take squarefull part $2^{2^L-2}$ and an odd squarefree remaining factor. The odd coefficient mark is $2^L-1$. The fixed-squarefull matching theorem with multiplicity $h$ supplies $\gg_{k,h,L} N$ source-disjoint groups with common true least-bit endpoint.

Write $d>0$ for a lower bound on groups per column. At stretch $k$ there are $N/k+O(1)$ source indices through the matching cutoff. A discarded fraction at most $\eta_q$ per source thus costs at most $\eta_q/k$ groups per column in upper limit, since the groups are source-disjoint. Choose a fixed order-two cutoff $q$ with $\eta_q/k<d/2$. At a surviving endpoint the selected group count is at most the nominal site count in the fixed padded interval, divided by $h$. The order-two moment on the larger smooth tag (allowing large prime square exceptions) is bounded. Cauchy–Schwarz therefore leaves positive endpoint density; shifting by $L-1$ columns changes no limiting frequency. Every survivor supplies $L$ simultaneous columns of height at least $h$.

The uniform first-moment bound on $B_j$ gives tightness of each fixed $L$-column marginal. In the discrete count space the plateau event is both open and closed, so every stationary prefix cluster law inherits its positive lower probability. This excludes **every** stationary witness forbidding any one of these rectangular patterns, including all bounded-height raw laws, and laws with unbounded height but uniformly bounded lengths of double runs. It does not exclude mixtures allowing all such patterns. [Matching theorem](../phase34/many-source.md#1-scalar-matching-theorem) · [Endpoint truncation proof](../phase41/w1-lambert-residues-sol.md#5-joint-raw-constraints-for-ordinary-e4-e8-and-e16-f1f3)

## 5. Clamping displaced whole marks (F1)

**Paper proof.** For $E_+(Q)=\sum_{n\ge1}(Q^n+1)^{-1}$, and $E_+^*(Q)$ with numerator $\mu(n)^2$, the upper binary one-frequencies satisfy

$$
f_1^+(E_+(2^{15}))\le0.502541799,\qquad
f_1^+(E_+^*(2^{14}))\le0.506904887 .
$$

Keep the positive-anchor selector and the negative companion of Phase 41. In that companion a true odd mark $n$ with least bit $h$ places to the right of a cut contributes $(n\bmod 2^h)/2^h$ for $h>0$, and zero otherwise. Set $x_n(h)$ to this fractional load clipped at the inherited cap ($3/4$ ordinary, $1/2$ squarefree). Write $B_n$ for its untruncated sum over cuts, the popcount of $n$, and $L_n=\sum_h x_n(h)$. Let $p_n$ be the inherited thinned rate **per binary column**. For the squarefree companion $n=1$ and $p_1=1/56$.

Use a virtual shift $W'$ obtained by clamping the actual omitted count $W$ to $[1,r_n]$ on a nominally retained site. At each cut keep the lesser of its actual clipped load and the clipped load at the virtual position. The rest is residual. For $d\ge0$, $x_n(h+d)\ge2^{-d}x_n(h)$, by reducing the numerator modulo $2^h$. Thus the total load kept across cuts is at least $2^{-|W-W'|}L_n$, in either direction of shift.

For the squarefree companion the mark is $n=1$ and the cap is $1/2$, so $x_1(h)=2^{-h}$ for $h\ge1$ and $x_1(h)=0$ otherwise. At cut $j$, with actual and virtual positions $q,q'$, the retained load $\min(x_1(q-j),x_1(q'-j))$ equals one of its two arguments. It therefore belongs to $\{0,2^{-1},2^{-2},\ldots\}$, as required by the Phase 41 dyadic-coin penalty. The virtual shift is constant for the whole source. Retained pair costs are bounded by the old monotone pair kernel at those virtual positions. This recovers part of a displaced packet even when its actual position lies outside the comparison band.

More explicitly, set $r_0=7,6$ and $u=24,22$ respectively in the ordinary and squarefree comparisons. Write $m$ for the original upper CDF price $F_0^{\rm up}+1-F_{r_0}^{\rm lo}$ on the original mesh 128. For $r\le r_0$ the new relative lost clipped mass has the upper bound

$$
z_r=F_0^{\rm up}+1-F_r^{\rm lo}
-\sum_{j=r+1}^{18}2^{r-j}(F_j^{\rm lo}-F_{j-1}^{\rm up})_+ .
$$

**External input.** The mesh-1024 CDF enclosures use Billingsley’s prime-factor limit and Mertens’ estimates through the same one-tag law as in §1. The base-two companion uses a single bit phase. Giving no overlap credit on $W=0$ or $W>18$ preserves the inequality. The old debit for a mark included $B_n m+(B_n-L_n)$ in addition to the product/strip losses. The new debit is at most $L_n z_r+(B_n-L_n)$ plus those same losses. One may bound failure of retention separately by the full untruncated load even in the overlap with a displacement exception. The signed-floor selector converts the reduction of the companion carry debit into an equal reduction of the signed ceiling. [Companion inequality, arithmetic upper pair factor, rates and historical ceilings](../phase41/w1-signed-octal-binary-astra.md#3-binary-companions-from-clipped-whole-marks)

There is a separate pair gain from shortening just one mark's band. Let $K(x,y)=\min(1,xy[(1-x)^{-1}+(1-y)^{-1}])$. At a fixed physical displacement the integrated kernel is a nonnegative summable sequence $k_{nm}(d)=\sum_h K(x_n(h),x_m(h+d))$. Its supremum envelope over a contiguous interval of allowed relative shifts is what the nominal two-tag comparison sums. Expanding either end of a shift interval by one increases this sum by at least $\max k_{nm}$: at every positive level up to the maximum, the finite nonempty superlevel set gains at least one point by union with its unit translate. Integrate in the level. Shrinking the two source bands removes a total of $(r_0-r_n)+(r_0-r_m)$ shift steps, one endpoint for each source. Lower-bound the per-step gain by $\sum_{h=1}^9K(x_n(h),x_m(h))$. The comparison factor multiplying the envelope is at least one. Hence in the unordered-pair ledger the gain attributable to mark $n$ is at least

$$
p_n(r_0-r_n)\sum_m p_m\sum_{h=1}^{9}K(x_n(h),x_m(h)).
$$

Symmetrizing the ordered sum accounts also for the half factor on equal marks. The old outward kernel and geometric tail upper bounds dominate the full old envelope, so subtracting this guaranteed difference remains valid. Add the single-mark gain $p_n C_0(B_nm-L_n z_{r_n})$, with the *same* residual coefficient $C_0$ as in the old arithmetic ledger. For the squarefree companion the dyadic-coin majorization therefore gives the same certified upper coefficient $C_0=1+\sum_{h=1}^{12}(2^h-1)^{-1}+2\cdot 2^{-12}$, including the upper bound on the omitted tail. Subtract the total gain from the published upper endpoints.

**Finite certificate.** Choose the best of $r_0-2,r_0-1,r_0$ separately per mark. Of the 26 positive thinned ordinary rates through mark 63, two choose 6 and the rest choose 7. The squarefree unit chooses 6. The verifier reproduces the lower mass convolution restricted to these marks (an omitted larger odd product cannot return to this range). It encloses the two CDF grids with integer rectangle sums and checks the signed ceilings above. **Open.** Strict descent below one half. In this test it would suffice to replace the nominal pair envelope by an upper bound on the actual integrated pair cost smaller by more than the remaining margin, or to gain the same net amount in the anchor and companion together. The envelope still permits a different worst relative displacement at each nominal separation.

## 6. Source-disjoint collective recoding (F2–F3)

**Paper proof.** Work in radix $B=2^\ell$, $\ell=3$ or 2. At internal bit phase $i$ use positive unit price $2^i$ and negative unit price $B-1-2^i$. At $\ell=3$ these are the effective Phase 41 prices: a negative unit at phase one of price 5 is available as a positive unit there and a negative unit at phase two. For either sign, the octal price vectors $(1,2,4),(6,5,3)$ and the base-four vectors $(1,2),(2,1)$ satisfy $v_{i+1}\le 2v_i$, with the index read cyclically. Thus replacing two equal-sign units by one at the next phase cannot increase the price. Every price is congruent to the signed bit value modulo $B-1$. A profitable group therefore saves at least $B-1$. We use the **actual joint positions** of different negative mark-one sources; no separate-source marginal price has been improved.

Use the established two-adic classes $a=2,3,5$ for $m=2^a r$ with odd squarefree $r$. Their negative coefficient has odd mark one because it is $(1-a)\tau(r)$. On a smooth tag through $2^{24}$ require the odd valuations to be at most one. Its density is at least

$$
d_0=\frac{13}{64}\left(1-\frac1{192}\right)\prod_{3\le p\le97}(1-p^{-2})
$$

where the product is over primes. The tail uses the union bound over odd integer squares beyond 97. Thin the **smooth** tag to density approaching $d_0$ by independent fixed coprime residue restrictions, before the shell limit. Both first and overlap moments now use the same nominal intensity $\lambda=vd_0/k$ for width $v$ and stretch $k$. As in Phase 41 the first moment retains the separate strip factor $0.99^n$ and a post-conditioning large-square exception budget of $10^{-5}$. Finite approximations to thinning suffice by continuity of all bounds. [Tagged CRT and auxiliary modulus proof](../phase40/w1-ordinary-lambert-sol.md#12-packing-visible-bits-in-a-nominal-bin) · [Negative-unit tag and phase capacities](../phase41/w3-cross-track-exploitation-astra.md#1-a-carry-saving-across-octal-digit-boundaries)

For a saving-free configuration, bound the cardinality in any $h$ successive positions by $C_i(h)$, retaining the phase $i$ of the first position. The replay recursively prices a negative magnitude $z$: an even magnitude halves with zero low bit; at an odd magnitude choose either sign at the low position, then halve the remainder. Equal signs carry at nonincreasing price and opposite signs cancel. At magnitude one the displayed negative unit price is optimal (expanding another borrow cannot lower it). On segments through length ten, enumerate successive multiplicities 0 through 3, retaining only configurations whose subtotal still costs its full separate price. Four units are already profitable at every phase. For each identical subtotal keep its greatest cardinality. On longer intervals minimize the sum of caps over shorter subdivisions. For $n$ tags with nonnegative physical distances from their common nominal right edge, absence of a saving entails total distance at least

$$
D=\min_i\sum_{h=1}^{2n}(n-C_i(h))_+.
$$

Let $d$ be the sum of the $n$ nominal offsets from this edge. Conditional on the nominal tuple and its trim, the mean total omitted distance is at most $m=n(1+(1001/999)\log(u/2))$. This uses one free large prime per tag and the auxiliary prime tests, without independence of their omitted counts. Average $(1-10^{-5}-m/(D-d))_+$ over **each configuration of nominal offsets**, using zero when $d\ge D$, to obtain $s$. For each configuration the lower trim estimate applies before averaging, as in the ordinary marked-packing proof. Set $\beta=1-n/(\gamma u)$ with $\gamma=1/6$. A lower mean count of profitable unordered tuples per bin is

$$
A=0.999\,\beta\,(0.99)^n s\,\lambda^n/n! .
$$

To spend several packets per bin, order the successful tuples at random. Keep any tuple that precedes every other tuple sharing one of its sources. They are source-disjoint even if their physical spans overlap. If $S$ is the number of successes and $H$ the number of ordered **distinct intersecting** pairs, the expected retained size is at least $S^2/(S+H)$ by the reciprocal-degree bound. Cauchy–Schwarz over bins now gives at least $A^2/(A+U)$ retained groups per bin, where

$$
U=1.001\sum_{t=1}^{n-1}\frac{\lambda^{n+t}}{(n-t)!(t!)^2}.
$$

The diagonal is the actual successful count and disjoint pairs do not compete. The last bound uses the joint upper comparison on overlaps, then monotonicity in the mean successful count.

Call a site *active* if it belongs to at least one retained $n$-tuple in the bin. Its single-site hit product is then at most $X^\gamma$. A bin with at most $n+j$ active sites contains at most $\binom{n+j}{n}$ successful tuples. Otherwise discount one unit per tuple by charging its extra active sites with weight $1/(j+1)$. The expected number of ordered choices of a successful tuple and one extra active site is at most $1.001\,\lambda^{n+1}/n!$: that extra belongs to a retained tuple, so their combined hit product is at most $X^{2\gamma}$. This gives the alternative lower probability $(A-1.001\,\lambda^{n+1}/[(j+1)n!])/\binom{n+j}{n}$. The replay takes the better lower bound. Independent substitutions on the chosen groups and subsequent normalization cost no further price. Multiplying by $\ell(B-1)/v$ converts groups per nominal bin to saved price per output digit.

**Finite certificate.** The base-eight parameters are $(n,v,u,D)=(14,3,277,100)$. At $k=3$ the guaranteed saving exceeds **$9.1243\cdot10^{-26}$ per octal digit**, up from the Phase 41 floor of $2.01\cdot10^{-28}$. At $k=2,1$ the same packet saves more than $1.4\cdot10^{-23}$ and $5\cdot10^{-20}$ respectively. In base four the parameters $(19,3,361,138)$ at $k=3,2$ save more than $2.622\cdot10^{-37}$ and $2.813\cdot10^{-34}$; $(21,5,397,172)$ at $k=1$ saves more than $3.2\cdot10^{-29}$. The script verifies both sieve exponent inequalities, the square error, finite capacity states, and an upward logarithm enclosure by positive exponential partial sums. **Open.** For ordinary $E_+(8)$ at radix eight the sufficient saving using the published separate budget is above 0.118194622 per digit.

**External input.** The collective saving over actual-phase separate prices uses Mertens’ estimates and the tagged CRT comparison. The published phase-averaged budget of $0.118194622$ uses Granville–Soundararajan, Corollary 1, through GF-252 for least-bit equidistribution modulo three. Sections 1–5 use no Granville–Soundararajan input. These credits leave the octal and quaternary simple-normality questions open. [Phase 41 margin and scope of BA-118](../phase41/w1-signed-octal-binary-astra.md#2-pair-matching-and-a-quantitative-common-mark-packing)

## 7. A bounded criterion for exact fixed-stretch laws (F4)

**Paper proof.** Fix $k\ge1$ in either signed family and write $x$ for its value, $R_i$ for the signed integer sum of whole marks ending at column $i$. Define $T_j=\sum_{h\ge1}2^{-h}R_{j+h}$. Its fractional part is $\{2^jx\}$ and its upper mean absolute value is finite by the sign-specific first mark moments. For the scaled packed residue

$$
U_{j,w}=2^{-w}\left(\sum_{h=1}^w2^{w-h}R_{j+h}\bmod 2^w\right)
$$

the circle distance from $\{2^jx\}$ is at most $2^{-w}|T_{j+w}|$. For any union of length-$s$ word cells, a mismatch in membership requires either distance at least $2^{-s-h}$ or a true phase within $2^{-s-h}$ of the depth-$s$ grid. In the latter case shifting by $s$ bits gives a constant word of length at least $h-1$ (take $h\ge2$). Phase 41 bounds the upper frequency of these constant words by $O_k(h^{-1/32})$. Thus the upper prefix mismatch probability is

$$
O_k(2^{s+h-w}+h^{-1/32}),
$$

uniformly over the chosen union. This gives a bounded packed-residue transfer for fixed $s$ by taking $h=\lfloor(w-s)/2\rfloor$. Endpoint atoms at dyadic rationals are absent in every stationary digit-phase cluster law by that same constant-word bound and shift invariance. [Arithmetic long constant-word theorem](../phase41/w1-signed-octal-binary-astra.md#4-long-constant-words-and-fixed-stretch-carry-recovery)

**Conditional, necessary and sufficient.** All fixed-stretch completed word frequencies converge precisely when, for every positive **odd** integer $t$, the complex prefix means of $\exp(2\pi i t U_{j,w})$ have cluster-set diameter tending to zero as $w\to\infty$. For each fixed $t$ the circle-distance estimate gives $O_k(t2^{-w})$ distance to the corresponding true prefix mean in upper limit. Invariant phase laws have the same coefficient at $2t$ and $t$; conjugation handles negative indices. Thus these tests characterize uniqueness of the phase-law cluster point by uniqueness of Fourier coefficients. In the other direction convergence on the dyadic cells determines the phase law, and conversely uniqueness gives convergence on those cells by the boundary estimate. The limiting word probabilities, when they exist, are the masses of the corresponding dyadic cells; grouping $\ell$ bits at aligned starts requires the same tests on that progression, with invariance under $2^\ell$ and representatives not divisible by $2^\ell$. The constant-word and first-moment bounds on each such progression increase by at most its fixed modulus. **Open.** A unique arithmetic phase law for the stated fixed stretches. Independent Poisson nominal columns occur only in the reference comparisons and furnish no exact fixed-stretch digit law here.

**Replay.** Run python -B scripts/phase42_lambert_astra.py at the repository root. The verifier uses integer or rational arithmetic. Its AST audit covers this script alone, permits exact floor division (`//`), and does not inspect imported code such as CPython’s `fractions.py`. The certificates establish the reported finite inequalities; the transfers from prime counts to prefix limits are paper proofs. No Lean declaration or benchmark status is changed.
