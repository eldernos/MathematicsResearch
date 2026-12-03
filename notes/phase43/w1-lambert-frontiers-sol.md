# Phase 43 Wave I · Lambert frontiers and mixed-radix windows

**Paper proof with Finite certificate.** For the critical squarefree Lambert value \(E^*(2)=\sum_{n\ge1}\mu(n)^2/(2^n-1)\), the upper extreme discrepancy of its binary doubling orbit satisfies

$$
D^+(E^*(2);2)\le 0.994137369.
$$

At width \(w\), the collision probabilities of its true packed raw residue and completed digit block differ by at most a multiplicative \(O(w+1)\), uniformly over stationary prefix limits. The resulting additive error in the unnormalized collision entropies is \(O(\log(w+2))\). In octal signed pricing, for every \(L\ge0\) there is an \((L+4)\)-source packet of span \(3L+2\) whose full group saves seven units and whose every proper subset saves zero. For bounded continued-fraction measures, mixed-radix blocks at arbitrary respective starting positions have a joint total-variation estimate at exponentially growing alphabet sizes.

**Open.** The discrepancy target \(0.99\), the critical carry sign, a positive collision-entropy rate, and positive lower frequencies for specified multi-one words remain open. The first open signed binary stretches, the octal classification of \(E_+(8)\), and exact fixed-stretch signed word laws remain open. Cross-provider AI review is not independent human peer review.

## 1. G1–G2 · Directed discrepancy with a shorter path and delayed endpoints

**Paper proof.** An arrival occurs at \(m-\omega(m)\) for each positive integer \(m\), since \(\sum_{d\mid m}\mu(d)^2=2^{\omega(m)}\). Let \(A_j\) count its arrivals at \(j\), let \(Y_j=\sum_{h\ge1}2^{-h}A_{j+h}\), and set \(c_j=\lfloor Y_j\rfloor\). The completed digits satisfy \(d_j=A_j+c_j-2c_{j-1}\). All prefix probability bounds use upper or lower limits as stated, with parameters fixed first.

On a fixed-ratio arithmetic shell, use the retained nominal stream with displacement \(T=\omega_{>X^{1/2^q}}(m)\) to the left. A nominal suffix \((l,r]\) with retained count \(Z\) and deficit \(r-l-Z\ge b-L+1\) is tested on the physical interval \((l-L,r-b]\). The interval has positive length. Sources in the nominal suffix contribute at most one each to its physical count plus the weighted terminal tail. A discarded source in the nominal path is charged separately. A source nominally at or before \(l\) can affect the test only by occupying a physical column strictly beyond \(l-L\). Its charge averaged over left cuts is bounded above by \(\mathbb E(L-T)_+\). A source beyond \(r\) pays one if it contributes to the physical count and \(2^{-h}\) if it lands \(h>0\) places beyond \(r-b\). The per-right-cut expectation is bounded by

$$
\Lambda_b=2^{-b}(1+M_0)+\tfrac12 M_b+
\sum_{i=1}^{b-1}2^{-(b-i+1)}M_i,\qquad M_i=\mathbb E(T-i)_+.
$$

In fact, summing that charge over cuts crossed by one source gives \((T-b)_++2^{-(b-T)_+}\). Its expectation equals the formula by writing \(\Pr(T>i)=M_i-M_{i+1}\). A right charge strictly below one implies that the integer raw count plus terminal carry is bounded by \(Z\), outside the other exceptions. All left and right charges are paid at fixed admissible cuts. With a positive raw count in a following guard the deficit forces a completed 01. For the last implication, if 01 is absent, zeros in the trial have positive succeeding carries. Otherwise zero digits would propagate a zero carry and zero arrivals through the guard. If the trial begins with ones, the first zero also forces a positive preceding carry by parity. The identity \(S+c_v=\sum_{i=1}^v d_i+2c_0+\sum_{i=1}^{v-1}c_i\) then gives \(S+c_v\ge v\) for trial length \(v\), including a trial consisting solely of ones. Fixed dyadic shells give the prefix bounds by taking successively more terminal shells. The crossing calculation first truncates the positive-distance geometric tail at fixed depth, passes to the shell limit, and then increases that depth. [Transport and shell proof](../phase42/w1-lambert-astra.md#1-tapered-deficits-and-sparse-restarts-e1)

The right-cut union bound also has a capped-count variant. With \(V\) successful nominal endpoints and \(B\) endpoints whose right charge reaches one, the indicator that at least one successful endpoint survives is at least \(\min(1,V/m)-B/m\), for every positive integer \(m\), outside the common discard and left-cut failures. If all successes fail, \(B\ge V\). If one survives, the right side is at most one. This lets a forward recursion keep a counter capped at \(m\) while charging the right-cut costs only \(1/m\) each. The numerical result here uses \(m=1\).

**Finite certificate.** Use path length \(a=576\), \(q=25\), \(L=6\), \(b=32\), and left cuts \(0,8,\ldots,568\). The eleven right cuts are \(216,252,\ldots,576\). Under the nominal reference, the recursion adds \(1-Z_i\) with \(Z_i\) Poisson of mean one and permits a restart only at those left cuts. At a tested endpoint a state at least \(27=b-L+1\) is absorbed as a success. Truncating the draw at 15 and killing states below the lower cap removes paths. Clipping high states at 51 can only decrease the tracked deficit. Each forward probability rounds down on the \(2^{72}\) grid using the degree-25 alternating lower bound for \(e^{-1}\). The reference success probability is at least \(375200923/10^9\).

For the whole retained path comparison use \(r=6a+1\), \(D=64r+128\), \(U=2^q\), \(k_0=\lfloor U/(8r)\rfloor\), and trim proxy \(e_0=8 k_0!(8r/U)^{k_0}\). The relative factorial error is at most \(\delta=2(re_0+2^{-(4D-2r-2)})\) and the discarded density at most \(2e_0\). The verifier checks the CRT inequality \(1/8+(2D+5)/U<1\), the bound \(2e_0<2^{-60}\), and the comparison loss

$$
(e/4)^a+e^a\frac{a^{4a+1}}{(4a+1)!}+\delta e^{2a}<2^{-30}
$$

using \(e<11/4\). The first term restricts the total Poisson count to at most \(2a\). The second is the total reference error from the degree-\(4a\) and degree-\((4a+1)\) Bonferroni bounds after prescribing the count vector. The last bounds the total absolute comparison weight by the product of two exponential sums. Only the retained nominal counts use this path comparison. [Factorial and whole-path proofs](../phase41/w3-cross-track-exploitation-astra.md#2-critical-discrepancy-by-a-reflected-count-process)

Use a guard of 38 physical columns following the last possible physical endpoint. Its last ten nominal sites at \(q=16\) have a void cost bounded by the upper degree-48 Bonferroni polynomial plus the relative comparison weight at order 48 and \(M_{28}(2^{16})\) for crossing. Positivity of this guard serves all earlier endpoints too. For the motion prices use the directed stick-breaking recurrence \(uH_i(u)=\int_{u-1}^u H_i+\int_0^{u-1}H_{i-1}\), with \(H=F\) the CDF and \(H=M\) the stop loss. The integration starts in units \(1/128\), with step \(\max(1,\lfloor x/768\rfloor)\) in grid units. The CDFs use left rectangles and the stop losses right rectangles, moving the new ordinate's self-integral coefficient to the left. The base \(M_0=\log u\) uses a left sum for \(1/u\). With the guard, 72 left cuts, eleven right cuts, and the path and discard losses, the lower probability of 01 in an \(H=588\) digit window is \(d=318680305/10^9\) or higher.

**External input.** The integral recurrence and one-source shell limit use Billingsley's prime-factor limit and Mertens' estimates through the Phase 42 motion proof. The trimming and path comparison use unmarked arithmetic counts with fixed sieve orders. The independent Poisson process evaluates reference probabilities only. [Prime-factor limit](https://www.statslab.cam.ac.uk/~grg1000/papers/jlms47-395.pdf) · [Rectangle recurrence and error conventions](../phase42/w1-lambert-astra.md#1-tapered-deficits-and-sparse-restarts-e1)

**Paper proof.** Between successive directed 01 transitions, write \(a_1,a_0\) for the lengths of the intervening one- and zero-runs. The number of \(H\)-starts seeing 01 contributed by the pair is \(\min(a_1+a_0,H-1)\). The pair contributes \(\min(a_1,s-1)+\min(a_0,s-1)\) mixed \(s\)-starts. For \(2\le s<H\) the latter is at least \(s/(H-1)\) times the former. This follows by separating the case of either run reaching \(s-1\) from the case that both are shorter. End runs cost \(O(H)\) starts. For a circle arc of length \(\ell<1/4\), either no chain of 32 consecutive doubling hits exists, giving missed mass at least \(1/32-o(1)\), or the entire arc is within distance \(\ell/\eta\) of zero, with \(\eta=1-2^{-31}\). Indeed in one real lift of the interval the integers \(2x_i-x_{i+1}\) have range of length \(3\ell<1\); their common value forces the first hit to lie within \(\ell/(2^{31}-1)\) of an integer. In the second case an arc shorter than \(\eta 2^{-s}\) misses mixed \(s\)-starts. Use the same bound with \(s=H\) for very small \(\ell\), and use the arc length alone for \(\ell\ge\eta/4\). The gap from discrepancy one is at least the minimum of \(1/32\), \(d\), \(\eta/4\), and \(sd/(H-1)+\eta 2^{-s-1}\) for \(2\le s<H\), with circle complements handling negative discrepancy. The verifier rounds outward using the full calculated \(d\) before rounding the reported directed floor. This gives the stated \(0.994137369\), compared with Phase 42's \(0.994447110\) and R5's \(0.994440814\). [Directed run and arc transfer](../phase40/w3-cross-track-exploitation-astra.md#2-critical-squarefree-windows-and-ordinary-marked-packing) · [R5](../phase42/r5-review-lambert-gemini.md)

## 2. G3 and H1 · Reflection controls with identical block sums

**Paper proof.** The arithmetic carry sign is the sign of the antisymmetric part of the actual packed-residue moment, with the Phase 42 truncation allowance. In any stationary prefix limit for the critical row, with \(R_w=(\sum_{h=1}^w2^{w-h}A_{j+h})\bmod2^w\),

$$
\kappa-\tfrac12=\tfrac12-2^{-w}(1+\mathbb E R_w)+e_w,\qquad
0\le e_w\le\varepsilon_w.
$$

The test requires *ordered* arithmetic information. More precisely, for any prescribed observation width \(W\), the following two stationary periodic controls have identical raw laws up to width \(W\) and identical distributions of **unweighted sums at every width**, with opposite carry signs and a deterministic block discrepancy at most one. Choose uniform cyclic phase on each row

$$
2\,1^a\,0\,1^b,\qquad 2\,1^b\,0\,1^a,\qquad a=W,\quad b=7W+6 .
$$

Here the entries are raw counts. The two specials 0 and 2 are separated in each direction by at least \(W\) ones. A window of width at most \(W\) sees at most one special, and its position and value have the same law in each row. The rows are reversals up to rotation, so all unweighted block sums have identical distributions. Whole periods sum to their length; a partial period contains either both specials, neither, or just one. This proves the uniform discrepancy claim.

For these rows the genuine carries are in \(\{0,1\}\), since the geometric tail is strictly below two. At a raw 2 the preceding carry is one, at a raw 0 it is zero, and at a raw 1 it copies the succeeding carry. Thus the carry at any cut is determined by the next special. The means are \((b+1)/(a+b+2)=7/8\) and \(1/8\). In the genuine row the difference between the two orientations lives in the joint pattern of ordered weighted counts and resets. Consequently even full unweighted-sum laws, together with an arbitrarily large but bounded set of local cylinder laws, cannot give a carry sign on their own. These are synthetic controls for those observables. Phase 42 also gives a separate shrinking bound on the actual recovery error \(\varepsilon_w\); at sufficiently large width with that allowance a signed residue bound would decide the arithmetic direction. [Phase 42 residue characterization](../phase42/w1-lambert-astra.md#2-squared-flux-fair-bit-dependence-and-the-carry-sign)

For ordinary \(E(4)\), the popcount budget and the exclusion of all bounded rectangular plateaux can be imposed simultaneously on sign controls at any prescribed raw intensity \(m\in(1/2,1)\). To see this, make a common stationary plateau law by mixing periods \(h^s0^{(h-1)s}\) for all integers \(h,s\ge2\), with strictly positive summable weights of total one and uniform cyclic phase. Each period has mean one, and all rectangle events \(\min_{0\le i<s}A_{j+i}\ge h\) have positive probability. In each control give mass \(1-m\) to the zero row, mass \(m\epsilon\) to the common plateau law, and mass \(m(1-\epsilon)\) to one of the reflected mean-one rows above with freely chosen \(b>a\ge W\). The controls retain the same short-window laws and all unweighted-sum laws as each other, and have raw mean \(m\). The completed digit mean in the reflected components ranges as close to zero or one as desired by taking \(b\) large at fixed \(a\). Since \(m>1/2\), choosing \(\epsilon>0\) small yields digit means on opposite sides of one half. For example \(m=2/3,\epsilon=1/16,b=7W+6\) suffice. The ordinary threshold for the mean carry is \(m-1/2\) by the digit telescope. This extends the limitation of using plateau occurrence and intensity as sufficient statistics, while leaving open stronger constraints on the actual plateau law and its interaction with terminal carries. [Ordinary carry and plateaux](../phase42/w1-lambert-astra.md#4-ordinary-raw-cost-discrepancy-and-high-plateaux-e3e4)

## 3. G4 · Exponential tails and a logarithmic collision-entropy loss

**Paper proof.** In every stationary critical prefix limit the raw column count has the following uniform dyadic tail bound:

$$
\Pr(A_j\ge K)\le 2^{-K/32}\qquad(K=2^n,\ n\ge16).
$$

Use the nominal comparison of §1 at order \(r=K/4\), cutoff \(q=4n\), and right padding \(b=K/8\). The moment exponent in the trim bound is \(l=2^{3n-1}\). Its factorial ratio is at most \(2^{-l/2}\) by bounding the first half of the factors by one half. The CRT inequality follows from \(D=64r+128\) and \(2^q=K^4\). The relative factorial error is less than one and the expected discard charge in the padded window is at most \((b+1)16\,2^{-l/2}\le2^{-K/16}\). In detail \(l/2\ge 2n+6+K/16\) and \(4D-2r-2\ge K\). These inequalities hold at \(n=16\) and persist when \(K\) doubles. A source beyond the right padding costs at most \(2^{q-b-1}\le2^{-K/16}\) in the crossing bound, using the positive divisor estimate \(\limsup\mathbb E2^T\le2^q\), \((T-b)_+\le2^{T-b-1}\), and \(4n\le K/16\). The retained nominal count \(Z\) in \(b+1\) columns satisfies \(\mathbb E(Z)_r\le2(b+1)^r\). Outside the two transport exceptions, \(A_j\ge K\) forces \(Z\ge K\), which has probability at most \(2((b+1)/(K-r+1))^r\le2\cdot4^{-r}\). The sum of the three terms is at most \(2^{-K/32}\). Each \(n\) is fixed independently of the prefix length. [Arithmetic comparison](../phase40/w1-critical-squarefree-astra.md#11-higher-moment-trimming) · [Crossing budget](../phase42/w1-lambert-astra.md#3-collision-exponents-across-the-critical-carry-e5)

Summing the raw bound in dyadic intervals gives \(\mathbb E(A_j-K)_+\le 2K\,2^{-K/32}\) for these \(K\). The bounding terms \(2^i K\,2^{-2^i K/32}\) have successive ratio at most \(1/2\). Jensen's inequality for the geometric weights yields

$$
\Pr(C\ge2K)\le2\cdot 2^{-K/32},
$$

where \(C\) is any stationary terminal carry in the same joint prefix limit. One can obtain \(C\le Y_j\) directly by iterating the carry identity in the stationary limit: the nonnegative digit term is bounded, and \(2^{-h}c_{j+h}\to0\) almost surely by finite first moment, stationarity, and Markov's inequality. The raw first moment and the upper carry first moment also give tight fixed-dimensional marginals before taking the stationary limits.

Let \(J(R),J(D)\) be the collision probabilities of the \(w\)-bit raw residue \(R\) and completed block \(D\). Since \(D\equiv R+C\bmod2^w\), slicing their laws by integer terminal carries less than \(H\), using the invariance of the Euclidean norm under translation, and applying Cauchy–Schwarz gives

$$
\sqrt{J(D)}\le\sqrt{H J(R)}+\Pr(C\ge H).
$$

The sum of squared norms of the nonnegative subprobability slices is at most the squared norm of their sum, which in turn is at most \(J(R)\). The same argument with inverse translations interchanges \(R\) and \(D\). Take \(H=2K\), with \(K\) the least power of two at least \(\max(2^{16},32(w+2))\). The tail term is at most \(2^{-w-1}\), and \(J(R),J(D)\ge2^{-w}\). Therefore

$$
(4H)^{-1}J(R)\le J(D)\le 4H\,J(R).
$$

This applies to both upper and lower limiting prefix collision probabilities because each pair of fixed-width marginals can be refined to a joint stationary limit with the same uniform tail bound. It preserves an exponential rate, and also transfers bounds on subexponential scales whenever the entropy on that scale dominates \(\log(w+2)\). **Open.** A growing-width arithmetic collision estimate of that kind, or any positive lower normalized collision-entropy rate. The tail calculation controls how much carries can change collisions. [Earlier polynomial-tail transfer](../phase42/w1-lambert-astra.md#3-collision-exponents-across-the-critical-carry-e5)

## 4. G5 · One upper interval tests a family of two or three short words

**Paper proof and Finite certificate.** Put \(\theta_j=\{2^jE^*(2)\}\), and let \(p_{r,N}\) be the prefix probability that a cut begins one of the words \(10^{g-1}1\) with \(1\le g\le r\). For \((r,\gamma)=(2,3/5)\) or \((3,11/20)\),

$$
p_{r,N}\le \Pr_N(\theta_j>\gamma)\le5p_{r,N}+O(1/N).
$$

A word at the cut contributes at least \(1/2+2^{-(r+1)}>\gamma\). Conversely, if the first six bits contain no such word, two successive ones in those six bits must have distance at least \(r+1\). The maximum possible six-bit prefix is attained by placing ones as far left as possible under that restriction. Appending an arbitrary remainder of size at most \(2^{-6}\) still leaves the phase below \(\gamma\). The replay checks all six-bit prefixes. Any word within the six bits starts at one of the first five positions. This proves the upper bound with the prefix-end correction.

At width \(w\), choose \(0\le K<2^w\). An explicit sufficient arithmetic estimate for either family is

$$
\liminf_N\Pr_N\big(\gamma 2^w<R_{j,w}<2^w-K\big)>
\limsup_N\Pr_N(c_{j+w}>K).
$$

Adding the terminal carry on this one interval cannot wrap around and leaves the completed phase above \(\gamma\). The right side can use §3. The two tests are exact equivalences for positivity at the completed-phase level, and allow a single arithmetic interval covering much of the upper half of the raw residue range. In particular they do not require locating an exact two-source alias or isolating a prescribed raw pile. **Open.** An arithmetical surplus on either interval, a positive frequency for one of the stated individual words, and sharpening the established frequency bound for the much larger Phase 42 family using this criterion. [Earlier individual cylinder tests](../phase40/w1-critical-squarefree-astra.md#5-bounded-gaps-and-prescribed-words)

## 5. H2 · A joint comparison requirement for binary threshold descent

**Paper proof.** At fixed stretch, let \(P_j,Q_j\) be the sums of the fractional contributions of the positive and negative whole sources at a cut. Each can be represented by the tail of its associated nonnegative raw binary atoms. Write \(\rho_P,\rho_Q\) for their raw atom rates, and \(\kappa_P,\kappa_Q\) for their mean carry values along a common subsequence. Both means have finite upper bounds and the telescope has vanishing endpoint terms by the first-moment and endpoint estimates of the signed carry proof. Then along any common subsequence where these means and the displayed comparison frequency converge, the digit frequency is

$$
f_1=\rho_P-\rho_Q-\kappa_P+\kappa_Q+
\lim_N\Pr_N(\{P_j\}<\{Q_j\}).
$$

Indeed \(\lfloor P-Q\rfloor=\lfloor P\rfloor-\lfloor Q\rfloor-\mathbf 1_{\{P\}<\{Q\}}\), with a strict inequality at the comparison. This identity identifies a joint statistic for a collective improvement. Relative to the two original signed budgets, strict uniform savings exceeding \(2541799/10^9\) at ordinary stretch 15 or \(6904887/10^9\) at squarefree stretch 14 suffice. If the squarefree restored anchor bound is fixed, even crediting all \(1/56\) of the nonnegative companion's raw rate leaves an excess of \(14767875279/3500000000000\). [Signed-floor selector and companion](../phase41/w1-signed-octal-binary-astra.md#3-binary-companions-from-clipped-whole-marks) · [Phase 42 clamping](../phase42/w1-lambert-astra.md#5-clamping-displaced-whole-marks-f1)

**Paper proof and Finite certificate, marginal limitation.** Two models with the same unsigned carry and phase marginals can give very different joint comparison terms. For \(u\ge3\) take \(P=i/u\) uniformly and couple \(Q=((i+1)\bmod u)/u\) or \(Q=((i-1)\bmod u)/u\). All individual integer carries vanish and both phase marginals are uniform on the same grid. The strict comparison probabilities are \(1-1/u\) and \(1/u\). For atomless uniform marginals the translations by \(\pm 1/u\) on the circle give the same values, so both trivial endpoints are sharp with these fixed marginals. These controls isolate the coupling issue in the comparison term. They do not model the actual signed sources or satisfy the arithmetic guarded-anchor estimates. **Open.** A uniform improvement in the arithmetic joint comparison or in the joint comparison and companion carry together that crosses either threshold.

## 6. H3 · Octal savings can require arbitrarily many sources

**Paper proof.** Use the effective octal positive and negative unit prices \(p=(1,2,4)\), \(m=(6,5,3)\). At exponent \(e\), signed units represent \(\pm 2^e\), with phase \(e\bmod3\). Both price sequences satisfy \(v_{i+1}\le2v_i\) cyclically. Opposite units at the same position cancel, and two equal-sign units at one position carry to the next position at nonincreasing price. Each step reduces the finite number of units. Thus optimizing over all finite signed representations, of any span, is equivalent to optimizing with digits in \(\{-1,0,1\}\) per bit. For an integer target no negative exponent can remain in such a representation, by testing its lowest position for parity after scaling.

Within three positions the allowed signed octal digit values \(s\) range from \(-7\) to 7. Their optimal local prices are \(s\) for \(0\le s\le7\), and \(6,5,4,3,9,8,14\) at \(s=-1,-2,\ldots,-7\), respectively. The replay enumerates the 27 choices. Write \(g(n)\) for the optimum over arbitrary finite representations of \(-n\), \(n\ge0\), and \(c(s)\) for the local price. The least octal digit in a representation of \(-(8u+a)\), \(0<a<8\), is \(-a\) or \(8-a\), leading to the exact recursion

$$
g(8u+a)=\min(c(-a)+g(u),\,c(8-a)+g(u+1)),\qquad
g(8u)=g(u).
$$

The base cases are \(g(0)=0\) and \(g(1)=6\); the latter follows from the single-unit congruence floor mod seven, attained by a literal \(-1\). The recurrence otherwise reduces the integer argument. This uses the same price congruence as BA-132.

For every \(L\ge0\) take one negative unit \(-1\) at exponent zero, one negative unit \(-4\cdot8^i\) for \(0\le i<L\), and **three** negative units \(-4\cdot8^L\) at the top. These are \(L+4\) separate sources. For any subset without the \(-1\), the magnitude is \(n=4(a_L8^L+\cdots+a_0)\), with \(a_L\in\{0,1,2,3\}\) and every lower \(a_i\in\{0,1\}\). Let \(\Delta(u)=g(u+1)-g(u)\). At top magnitudes \(0,4,8,12\), the pairs \((g,\Delta)\) are \((0,6),(3,6),(6,6),(9,-1)\). For either \(\Delta(u)\in\{-1,6\}\), appending a zero octal digit below preserves cost and sets \(\Delta(8u)=6\). Appending a four adds price three and preserves \(\Delta\):

$$
\begin{aligned}
g(8u+4)-g(u)&=\min(3,4+\Delta(u))=3,\\
\Delta(8u+4)&=\min(9,3+\Delta(u))-3=\Delta(u).
\end{aligned}
$$

Thus every subset omitting \(-1\) costs exactly the sum of its separate prices. Appending the \(-1\) adds six units of separate price, while its optimal joint cost increment \(\Delta(n)\) is \(-1\) precisely when the top multiplicity is three and every lower four was selected. The saving is exactly seven for the full packet and zero for every proper subset, even under unrestricted finite signed recoding. The maximal distance between source exponents is \(3L+2\). The induction classifies all subsets at every \(L\); the replay checks the transition table and all subsets through \(L=8\).

**Scope.** Every source is negative and of odd mark one, so the witnesses use a mark class already present in the ordinary signed series. The arithmetic placement you would need is a chain of phase-two units in consecutive octal blocks, topped by a triple, with an extra phase-zero unit in the first block. These proofs specify their optimal group price. Pair counts, all group counts up to a fixed cardinality, and separate-source recoding can miss an indivisible saving in general. An arithmetic packing theorem finding source-disjoint profitable groups with a total seven-unit credit of sufficient density could exploit the result. The inherited sufficient margin \(0.118194622\) per octal digit would require a density strictly above \(0.016884946\) per digit if each chosen group saves seven. No density of these chains for \(E_+(8)\) is established here. The actual-phase budget and the phase-averaged budget retain their Phase 42 evidence labels, including Granville–Soundararajan as **External input** for the latter. [BA-118 and earlier matching](../phase41/w1-signed-octal-binary-astra.md#2-pair-matching-and-a-quantitative-common-mark-packing) · [BA-132](../../docs/atlas/barriers.toml) · [Phase 42 collective savings](../phase42/w1-lambert-astra.md#6-source-disjoint-collective-recoding-f2f3)

## 7. H4 · Signed phase convergence from true-alias factorial estimates

**Conditional.** The following arithmetic estimates suffice for the fixed-stretch Fourier criterion of Phase 42. They involve ordered actual alias positions and do not prescribe a Poisson limiting law. Fix either signed family, its stretch \(k\), a window width \(w\) and a mark cap \(M\). Label retained configurations by distance \(h=1,\ldots,w\) and nonzero signed odd mark \(v\), \(|v|\le M\). Let \(Z_{h,v}(j)\) be the count of distinct sources with signed odd mark \(v\) whose **true** last bit is at \(j+h\), and set \(G=\sum Z_{h,v}\). In source variables this uses the equations

$$
km-\nu_2(|a(m)|)=j+h,\qquad a(m)\,/\,2^{\nu_2(|a(m)|)}=v,
$$

for nonzero signed Lambert coefficients \(a(m)\). For every such \(w,M\), suppose the averages

$$
\Xi_{\mathbf r}(N)=\mathbb E_N\prod_{h,v}\binom{Z_{h,v}(j)}{r_{h,v}}
$$

are Cauchy for every fixed array \(\mathbf r\) of nonnegative integers. Suppose in addition
\(\liminf_{s\to\infty} 2^s\limsup_N\mathbb E_N\binom{G}{s}=0\) for each \(w,M\). A sufficient explicit bound for the second condition is \(\limsup_N\mathbb E_N(G)_s\le D_{w,M}^s\) for some fixed \(D_{w,M}\) and all \(s\). Thus the analytic handoff asks for errors tending to zero in each finite system of distinct-source tuple averages and a factorial majorant, including on overlapping physical aliases. It permits any limit satisfying those bounds.

**Paper proof of the transfer.** Fix an integer Fourier index \(t\) and set \(z_{h,v}=\exp(2\pi i t\,v\,2^{-h})-1\). List one \(z\) per source in the window. The exponential of the truncated signed tail is \(\prod_i(1+z_i)\). For \(0\le y\le1\) each \(|1+yz_i|\le1\). Taylor's formula at zero for \(\prod_i(1+yz_i)\), through order \(s-1\) at \(y=1\), bounds the remainder by \(2^s\binom{G}{s}\). In fact the \(s\)-th derivative is a sum over \(s\) selected factors with coefficient \(s!\), and integration against \((1-y)^{s-1}/(s-1)!\) cancels that coefficient. The lower orders sum exactly to

$$
\sum_{|\mathbf r|<s}\left(\prod_{h,v}z_{h,v}^{\,r_{h,v}}\right)\Xi_{\mathbf r}(N).
$$

At fixed \(w,M,s\), the diameter of the cluster set of the truncated Fourier average is bounded by

$$
\sum_{|\mathbf r|<s}2^{|\mathbf r|}\operatorname{osc}_N\Xi_{\mathbf r}
+2^{s+1}\limsup_N\mathbb E_N\binom{G}{s},
$$

where \(\operatorname{osc}_N\) means limiting diameter, not a finite-sample variation. Under the stated estimates this tends to zero along a sequence of \(s\).

Let \(B_k\) bound the upper mean absolute mark load per column and \(B_k(M)\) bound the part with \(|v|>M\), with \(B_k(M)\to0\). The signed first-mark moments and geometric-tail truncation estimates of Phases 41–42 supply these bounds. Passing from the truncated window to the full phase changes either prefix average in upper limit by at most \(2\pi|t|\left(B_k2^{-w}+B_k(M)\right)\), by the geometric weights and the character's Lipschitz bound. Both limits are now free because \(w,M\) were fixed first. The arithmetic assumptions imply the Phase 42 cluster-diameter criterion. Its exclusion of dyadic atoms converts unique phase limits to convergence of every binary word frequency. **Open.** The arithmetic \(\Xi_{\mathbf r}\) estimates for true aliases, and the required uniform control of the high-order remainder in the signed families. Existing comparisons of nominal counts alone do not justify either limit with the unrestricted terminal tag displacements. [Phase 42 fixed-stretch criterion](../phase42/w1-lambert-astra.md#7-a-bounded-criterion-for-exact-fixed-stretch-laws-f4)

## 8. J · Mixed-radix window laws and an information bound on cap-\(M\) sets

**Paper proof with External input.** Take the unpaired cap-\(M\) continued-fraction measure \(\nu\) with strictly positive Bernoulli weights on a fixed alphabet of at least two digits. Let \(f_1,\ldots,f_r\) be real analytic on a connected neighborhood of its invariant interval \(I\). Assume their derivatives are **real linearly independent** on \(I\). Bookkeeping permits separate bases \(b_i\ge2\), starting times \(n_i\ge0\), and block lengths \(\ell_i\ge1\). Form the vector of \(\ell_i\)-digit blocks of \(f_i(x)\) starting at its \(n_i+1\)-st place in radix \(b_i\), for \(x\sim\nu\), with digits taken from the fractional part. Write \(q_i=b_i^{\ell_i}\), \(Q=\prod_i q_i\), \(D=\min_i b_i^{n_i}\). For some \(C,\eta>0\) depending on the measure and the tuple, its law \(\mathcal P\) satisfies

$$
\|\mathcal P-\operatorname{Unif}\|_{\rm TV}
\le \min\big(1,C(QD^{-\eta})^{1/(r+1)}\big).
$$

The starting times can be arbitrarily far apart. For example, when \(Q\le D^{\eta-\epsilon}\) the joint law tends to the product word law at a power rate in \(D\). Projection gives the same bound for any choice of observed digits within the certified blocks. The assumption is stronger than the within-base condition for almost-sure joint normality in Phase 42. In exchange the conclusion controls finite concurrent observations with growing lengths, including asynchronously chosen starting times.

For the proof, real linear independence and compactness of the unit sphere give
\(\|(\sum v_i f_i)'\|_I\ge c\max_i|v_i|\) for some \(c>0\). Write \(\lambda\) for the law on the torus of \((b_i^{n_i}f_i(x))_i\bmod1\). For a nonzero integer frequency \(h\), the coefficient vector \((h_i b_i^{n_i})_i\) has norm at least \(D\). The direction-uniform GF-262 Fourier bound therefore gives \(|\widehat{\lambda}(h)|\le C_0D^{-\eta}\) uniformly in all such \(h\).

Consider any union \(U\) of cells in the grid with \(q_i\) bins along axis \(i\). For \(0<\epsilon<1/4\), smooth by the product of periodic tent kernels of half-width \(\delta_i=\epsilon/q_i\). Use a \(\delta_i\)-enlargement of \(U\) in each direction for an upper approximation, and the corresponding erosion for a lower approximation. Convolution with the nonnegative mass-one kernel gives pointwise upper and lower bounds. Their Haar integrals differ from Haar measure of \(U\) by at most \(2r\epsilon\), since all modified points are in the strips of width \(2\delta_i\) around the \(q_i\) grid cuts. Each tent is the convolution of two normalized interval indicators and its Fourier coefficient is bounded by \(\min(1,C_1(\delta_i |h_i|)^{-2})\) for \(h_i\ne0\). Thus the Fourier absolute sum of the product is \(O_r(\epsilon^{-r}Q)\). The indicator of either enlarged or eroded set has Fourier coefficients of modulus at most one. Inserting the Fourier bound for \(\lambda\) estimates the integral error by \(O(D^{-\eta}\epsilon^{-r}Q)\). Balancing this with \(\epsilon\) proves the stated estimate for small \(QD^{-\eta}\), and the trivial bound one covers the remaining range. Taking the supremum over *all* cell unions gives total variation without summing separate pointwise errors over \(Q\) cells.

There is a complementary deterministic bound on the information available in these blocks. Write \(d\) for the dimension of the continued-fraction compact set on the chosen alphabet, and \(V=\max_i b_i^{n_i+\ell_i}\). Then the number of possible joint words on this compact set is \(O(V^d)\), hence

$$
\|\mathcal P-\operatorname{Unif}\|_{\rm TV}\ge 1-C'V^d/Q.
$$

To see the covering bound, stop cylinders at the first level their diameters are at most \(V^{-1}\). The uniform lower contraction ratio and bounded distortion make each stopped diameter comparable to \(V^{-1}\). At the pressure root \(d\) there is a cylinder measure with mass comparable to diameter to power \(d\). Indeed distribute mass at level \(n\) proportional to \(\sup|T_w'|^d\). The two-sided product bounds and uniform level partition-sum bounds from the pressure calculation give both an upper and a lower bound by constants times \(\sup|T_u'|^d\) for any fixed subcylinder \(u\) and \(n\ge |u|\). Positive gaps and weak compactness pass these inequalities to a limit. The stopping partition therefore has \(O(V^d)\) members. On each interval of diameter at most \(V^{-1}\), the range of \(b_i^{n_i}f_i\) intersects at most a fixed number of \(q_i\)-grid cells, by the bounded derivative of \(f_i\), also when it crosses the residue seam. Multiplying these fixed bounds shows that the total number of joint words is \(O(V^d)\). The complement of those words has zero mass under \(\mathcal P\) and yields the claimed lower bound.

**Finite certificate.** For the alphabet \(\{1,2\}\) inside cap \(M=3\), \(f=(x,x^2,x^3)\) works in bases \(2,3,5\), or any assignment of integer bases. Lagrange interpolation of \(v_1+2v_2x+3v_3x^2\) at \(1/4,3/8,1/2\) gives \(\|(\sum v_i f_i)'\|_I\ge \max_i|v_i|/128\). The verifier bounds the absolute row sums of the rational interpolation matrix after dividing the second and third coefficients by 2 and 3. This calibrates the derivative inequality in the example; the Fourier exponent stays uncalibrated.

**External input.** The decay estimate is Li's Theorem 1.5 through GF-262, and the pressure construction uses the bounded-distortion argument of Phase 42. **Open.** The optimal transfer exponents, applications to specified classical points, the remaining exceptional polynomial degrees for \(\alpha(b,2)\), actual mixed-prime Stoneham upper discrepancy, prescribed-start reciprocal Stoneham cancellation, and the unbounded cubic Lambert and explicit growing-shift signed cancellation problems. This section advances the cap-\(M\) branch of Track J. [Li's Fourier theorem](https://arxiv.org/abs/1811.06484) · [GF-262](../phase41/w3-cross-track-exploitation-astra.md#5-unpaired-bounded-continued-fractions-and-prescribed-windows) · [Cap-\(M\) pressure](../phase42/w1-joint-crossapp-sol.md#6-h4--quantitative-cap-m-alphabet-comparison-and-joint-laws)

## 9. Evidence and reproduction

- **Paper proof.** Directed discrepancy transfer, arithmetic exponential tail and collision comparison, reflection and plateau limitations, short-gap interval tests, arbitrary-length minimal octal packets, and cap-\(M\) total variation and covering estimates.
- **Finite certificate.** Exact rational path and crossing costs, tests of the short-gap thresholds, matched periodic examples, dyadic tail constants, signed margins and coupling examples, octal transitions and finite subset checks, and the rational derivative witness. The verifier uses integer and Fraction arithmetic. Its embedded AST audit covers its own source, with asserts enabled and no floating-point literals, dynamic imports or true division.
- **Conditional.** The true-alias factorial Cauchy estimates and remainder bound in §7 would give exact fixed-stretch laws. The explicit raw-residue surplus in §4 would certify a short-gap family. No assumed model law is used as arithmetic evidence.
- **External input.** Named prime-factor inputs, the inherited phase-averaged octal estimates, and Li's Fourier theorem are identified where they enter.
- **Open.** No benchmark classification changes. The result notes distinguish the fixed, finite certificates from the growing-width and prefix-limit deductions.

Run `python -B scripts/phase43_lambert_frontiers_sol.py`. [Standalone verifier](../../scripts/phase43_lambert_frontiers_sol.py)
