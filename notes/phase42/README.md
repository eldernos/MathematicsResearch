# Phase 42 · Arithmetic representations and intrinsic digit laws

For every sufficiently large prime p and every nonzero B modulo p, the subset sums of Bᵐ/m for H ≤ m < 2H cover the entire field, where H = ⌈(log p)⁴(log log p)²⁰⌉. Applied to the Taylor series for ln 2, this gives a single positive partition into dyadic rational sums with closing deadline O(N(log N)⁴(log log N)²⁰). The reduced denominator of an individual completed sum can be several bits *shorter* than its largest atom index, and the shortfall is unbounded. [Bank proof](w1-partitions-astra.md) · [Counterexamples and proof](w1-partitions-gemini.md)

The 24-node ln 2 identity crosses the combined shifted denominator rate 1/2. For L(1,χ₋₃) the new bounds concern the digits of the constant itself in every integer base. Quadratic-series clocks give exact algebraic word frequencies, and Stern and Kempner clocks give explicit biases and exact finite normality orders. For the squarefree Lambert value E*(2), the upper binary discrepancy is at most 0.994447110. The checkpoint below gives the hypotheses, unproved steps and evidence for each conclusion.

**Cross-provider AI review is not independent human peer review.** Campaign VIII produced three internal Hail-compiled drafts, Category 2–3. None was externally submitted. This report uses the repaired mathematical sources at `a8ab7d9`. The Wave IV integrated inventory comprises 461 results, including GF-01–GF-281, and 135 barriers. The 32-action synthesis toolbox has 401 repository unit tests in the reported suite. The final integrated gate belongs to the subsequent receipt at `notes/phase42/verification.md`. [Registry](../../docs/registry/GF.toml) · [Barrier atlas](../../docs/atlas/barriers.toml) · [Toolbox](../../scripts/representation_synthesis.py) · [Regression tests](../../scripts/test_representation_synthesis.py) · [Chronology](research-ledger.md) · [Assignment manifest](assignment-manifest.toml)

Here D_N is the supremum over intervals of the absolute difference between their empirical mass among the first N points {bʲx} and their length. D⁺ and D⁻ are its upper and lower limits. Exact order k means that all k-digit words have uniform frequency and uniformity fails at k+1. An odd-denominator rate uses natural logarithms per bit of real precision. Shifted depth counts surviving powers of two after moving the radix point by the precision budget. Evidence labels attach to the particular claim or test identified in each answer.

## A. Systematic representation search

### Q1. Which mathematically defined search spaces were explored?

**Finite certificate** · GF-264, GF-265, GF-281. For ln 2 the search used dyadic Taylor arguments x = j/2ᵏ with j odd, 0 < |x| < 1, two cutoff slopes (H,B) in {(2,1),(3,1),(23,11),(24,10),(24,11)}, precision constraints 2ᴾ|x|ʰ ≤ 1 and depth kh ≤ D. P ran from 10 to 14 for the small slopes and through {120,121,124,128,132} otherwise. D ran over multiples of either slope in [1.3P,1.6P]. A second alphabet combined near-one rationals, smooth ratios and one-step products for ln 2, ln 3 and ln 10. Gaussian addition supplied one arctangent witness. [Search proof](w1-rep-search-sol.md) · [Exact replay](../../scripts/phase42_rep_search_sol.py)

### Q2. Which were exhaustively searched?

**Finite certificate** · GF-264, GF-265, BA-126. Every admissible node and rational feasibility test in each dyadic box was covered. The coefficient search sampled affine axes with at most 24 active nodes and height ≤ 100000. The smaller alphabet used ±1/d for 2 ≤ d ≤ 16, ratios of {2,3,5}-smooth integers ≤ 16 and one-step products of six seeds, with contraction ≤ 1/2. All supports of size ≤ 3 and integral weights of height ≤ 6 there were searched. The unpruned D ≤ 191 exclusion covers arbitrary rational weights in its specified box. [Search proof](w1-rep-search-sol.md)

### Q3. Which exact identity-discovery mechanisms were added?

**Kernel-verified** · GF-264, GF-281. For positive rational nodes rᵢ = 1 + xᵢ the prime valuation equations Σ aᵢvₚ(rᵢ) = vₚ(T) certify Σ aᵢ log rᵢ = log T after clearing the weights. Singleton prime rows force zero coefficients. Exact elimination on the remaining rows, integer-box enumeration, and breakpoint tests produce replayable identities. Lean checks the four dyadic product witnesses and the Gaussian identity giving arctan(1/2) = arctan(1/3) + arctan(1/7). Search enumeration itself is a finite certificate. [Search proof](w1-rep-search-sol.md) · [`arctan_half_addition`](../../NormalityChecker/ArithmeticOptimization.lean#L114)

### Q4. Which prime-band or moment-cancellation systems were solved?

**Lean-supported paper proof** · GF-264, GF-265. In the chamber m < H/B ≤ m+1, cancellation above B requires the top group's moments Σ aᵢxᵢʲ = 0 for 1 ≤ j ≤ m. Intersecting these with the valuation rows gives the 24-node first-moment and 13-node crossing systems. With A,C the maximum reciprocal precision slopes in the two groups, the optimal schedule on the closed chamber with those moments is B* = max(C,A/(m+1)), H* = max(A,mB*). For 24 nodes this gives (B*,H*) = (1/14,1/7). [Search proof](w1-rep-search-sol.md)

### Q5. Did the logarithm representation Pareto frontier improve?

**Finite certificate** · GF-265. Of 344 search outputs and two reference points, 139 are nondominated for the 15 recorded metrics. At the old (1/10,3/5) rates the 10- and 13-node witnesses lower the coefficient height from 360 to 342 and 264. The new 24-node witness improves both rates. Global Pareto optimality remains open. [Search proof](w1-rep-search-sol.md)

### Q6. Did any representation achieve an odd-denominator rate below $1/10$?

**Lean-supported paper proof** · GF-265. Yes. Per correct binary digit the log of the full odd denominator grows at 1/14 nat for 24 nodes and 1/12 nat for the 13-node crossing. For the first, each iteration supplies 14 bits of precision and one nat of surviving odd prime mass asymptotically. The latter calculation uses the prime number theorem. [Search proof](w1-rep-search-sol.md)

### Q7. Did any representation improve the shifted binary depth below $3/5$?

**Lean-supported paper proof** · GF-265. Yes. The 24-node reduced binary depth before shifting has limsup slope 22 per iteration. Removing the 14-bit shift gives (22−14)/14 = 4/7 < 3/5. The crossing retains 3/5. The parity-sensitive exact depth law has exceptions, including n = 2ᵏ+2 for k ≥ 46. [Search proof](w1-rep-search-sol.md) · [Wave III proofs](w3-cross-track-exploitation-astra.md) · [Exact replay](../../scripts/phase42_exploitation_astra.py)

### Q8. Did any representation improve the combined shifted denominator rate below $1/2$?

**Lean-supported paper proof** · GF-264, GF-265. Yes. The combined shifted log-denominator rate is 1/14 + (4/7) ln 2, between 0.467512 and 0.467513. The crossing gives 1/12 + (3/5) ln 2, between 0.499221 and 0.499222. Lean checks both strict inequalities against 1/2. The analytic identification of these expressions as rates uses the tail and prime-band proofs. [Search proof](w1-rep-search-sol.md) · [`log_twenty_four_rate`](../../NormalityChecker/ArithmeticOptimization.lean#L128)

### Q9. Which representation classes were rigorously excluded?

**Kernel-verified** · BA-126, BA-127, BA-122. At (H,B,P) = (24,10,120) no rational weights on the full 264-column D = 191 alphabet cancel (10,24] and give ln 2. The normalized dual annihilates each column. Nesting excludes smaller budgets and a witness works at 192. Separately, the fixed-support barrier BA-122 assumes vanishing shifted depth. BA-127's pure-node limsup floor rules out an all-large-index irrationality-grade estimate in its class (Paper proof). [Search proof](w1-rep-search-sol.md) · [`band191_infeasible`](../../NormalityChecker/ArithmeticOptimization.lean#L373)

### Q10. Which representations now possess a genuinely useful orbit structure?

**Paper proof** · GF-266, GF-267, GF-268. Logarithm-ray heads have controllable complete-period sums and useful growing windows. For BC-24, the shifted-Legendre approximants have binary clearing depth O(log n) and eventually more than 1.136 log₂ qₙ usable post-clearing bits, with qₙ the odd denominator. Cancellation on that short odd orbit is open. The optimized ln 2 prefixes often still lie entirely before clearing. [Intrinsic transfer](w1-intrinsic-transfer-gemini.md) · [Exact replay](../../scripts/phase42_intrinsic_transfer_gemini.py)

### Q11. Did any classical constant enter an established normality or nonnormality template?

**Open** · GF-266, GF-268, GF-271. No new whole classical benchmark entered a normality or nonnormality template. Isolating an already normal Stoneham component in a positive partition leaves a remainder whose digits can change the sum. BC-24 gains unconditional restrictions on its own digits. [Intrinsic transfer](w1-intrinsic-transfer-gemini.md) · [Synthesis and benchmark audit](w2-synthesis-literature-registry-gemini.md)

## B. Intrinsic digit transfer

### Q12. Did we obtain a new actual digit law for a classical constant?

**Paper proof** · GF-268. Yes. Set x = L(1,χ₋₃) = π/(3√3). In every radix b ≥ 2 a sufficiently late period-d block of length L starting at u satisfies L < 7.31u + 8.31d. The first N digits have at least 0.4722 ln N − O_b(1) transitions. The first L + ⌊L/7.31⌋ digits contain more than 0.1367L different length-L words for large L. A too-long repetition would give a rational approximation violating μ(x) < 8.31. Hata's sharper external exponent gives coefficients 3.603 and 4.603 in the block cap, 0.6549 for transitions and 0.2775 for complexity. [Intrinsic transfer](w1-intrinsic-transfer-gemini.md)

### Q13. Did an improved approximation frontier produce an intrinsic discrepancy bound?

**Paper proof** · GF-265, GF-268. For BC-24 the transition count implies 1 − D_N ≥ (0.236 ln N − O_b(1))/N. This permits limsup D_N = 1. Neither this estimate nor the reduced denominator rates for ln 2 yield a fixed positive asymptotic discrepancy saving for those constants. [Intrinsic transfer](w1-intrinsic-transfer-gemini.md)

### Q14. Did we advance the pre-clearing rational orbit problem?

**Lean-supported paper proof** · GF-266, BA-127. Write a reduced approximant as I + U/bᵃ + V/q with q coprime to b. When a > P, fixing V and the low a−P digits of U allows every length-P prefix with the same post-clearing orbit. Track B proves a split-horizon Weyl transfer up to approximately −log_b|x−S|, with bounded-shift sharpness. For the 12-node ln 2 identity reduced depth exceeds real precision on density greater than 1−2⁻⁶⁴. [Intrinsic transfer](w1-intrinsic-transfer-gemini.md) · [`adelic_masking_unique`](../../NormalityChecker/ArithmeticOptimization.lean#L426)

### Q15. Did simultaneous representations constrain the same actual orbit in a new way?

**Lean-supported paper proof** · GF-266. Two lower approximants give an exact interval visit when their shifted floors disagree. With scaled errors Rᵢ = bʲ(x−Sᵢ) satisfying 0 < R₂ < R₁ < 1 at position j, disagreement means {bʲx} ∈ [R₂,R₁). For straddling approximants with positive scaled errors R⁻+R⁺ < 1, the same test certifies [R⁻,1−R⁺) by floor agreement. For distinct approximants with errors εᵢ and denominators Qᵢ, the rational-exclusion bound against p/D is minᵢ(1/lcm(Qᵢ,D)−εᵢ). Positive-density interior visits remain open. [Intrinsic transfer](w1-intrinsic-transfer-gemini.md) · [`two_approximant_lcm_bound`](../../NormalityChecker/ArithmeticOptimization.lean#L571)

### Q16. Did the growing-ray cutoff gap narrow?

**Paper proof** · GF-267, BA-128. For nonempty binary and native ternary consecutive ray blocks up to S ≤ γ log N, every fixed 0 < γ < 1 gives D_N ≤ N^(−(1−γ)/2+o(1)), previously γ < 1/16. For full heads the local valuation vanishes on every cell. The sieve period bound then gives uniformity up to c_b log N log log N / log log log N. Fouvry's large-prime-factor theorem forces log T(S) ≫ S^0.66, so the global T(S)/√N error diverges beyond a sufficiently large multiple of (log N)^(1/0.66). [Intrinsic transfer](w1-intrinsic-transfer-gemini.md)

### Q17. Did we establish a positive lower entropy or finite-state dimension?

**Open** · GF-268, GF-273, GF-275. No positive lower entropy rate or finite-state dimension follows for the unresolved classical targets. The BC-24 word-count floor is linear in word length, compatible with zero entropy. At the critical Lambert value, both upper and lower normalized collision-entropy rates agree across the carry map, but a positive raw lower rate remains to be proved. [Intrinsic transfer](w1-intrinsic-transfer-gemini.md) · [Ray ranks and applications](w1-joint-crossapp-sol.md) · [Exact replay](../../scripts/phase42_joint_crossapp_sol.py)

### Q18. What is the weakest remaining missing theorem for the best classical target?

**Conditional** · GF-266, GF-268. A sufficient next estimate for BC-24 is positive-density interior visits of the actual post-clearing binary orbit on the available O(log qₙ) windows, with the transfer guards and coverage of long prefixes. Short-orbit equidistribution there would give the stronger distributional transfer under the same coverage. For ln 2, positive lower density of calibrated two-prefix disagreements certifying visits to [1/4,3/4) would suffice for D⁺ < 1. Necessity of these routes is open. [Intrinsic transfer](w1-intrinsic-transfer-gemini.md)

## C. Arithmetic partitions

### Q19. Did the quantitative subset-sum bank bound improve?

**Paper proof** · GF-269, GF-270. Yes. For all sufficiently large primes p and all nonzero B mod p, subset sums of Bᵐ/m over H ≤ m < 2H cover the entire field with H = ⌈(log p)⁴(log log p)²⁰⌉. The scalar proof uses Breuillard–Varjú and Dobrowolski. An independent short-divisor argument gives exp(C(log p)^(2/3)(log log p)^(1/3)). [Bank proof](w1-partitions-astra.md) · [Exact replay](../../scripts/phase42_partitions_astra.py)

### Q20. Did we reach a polylogarithmic bank?

**Paper proof** · GF-269. Yes, including simultaneous targets. For fixed positive integers s,A, units B mod pᴬ and large p, one subset realizes any vector of s residues from columns (Bᵐ/m,…,Bᵐ/mˢ) with width ⌈(log p)^(4s+5)(log log p)²⌉. The joint proof uses elementary recurrences. In one fixed reduced progression the scalar width is ⌈(log p)⁵(log log p)²⁰⌉. [Bank proof](w1-partitions-astra.md)

### Q21. Did the global positive partition deadline approach $N\log N$?

**Paper proof** · GF-269, BA-130. The positive ln 2 Taylor atoms 1/(n2ⁿ) admit one partition into finite groups with dyadic sums, for which the largest index needed to close all groups meeting [1,N] satisfies M_N ≪ N(log N)⁴(log log N)²⁰. The universal lower bound is N(log₂N − 2 log₂log₂N − O(1)). O(N log N) remains open without restrictions on how many groups can be open at once. [Bank proof](w1-partitions-astra.md) · [Wave III proofs](w3-cross-track-exploitation-astra.md)

### Q22. Did we classify useful actual packet overlaps?

**Paper proof** · GF-270. A marker construction attains maximum two open groups and maximum two overlapping completed digit-support intervals, with carry at most one and deadline ≪ N(log N)⁸(log log N)⁴⁰. Every partition has at least two open groups infinitely often. The analogous universal lower bound for digit overlap needs the additional depth assumption R_G ≥ (1+ε)M_G/log₂ M_G eventually. [Packet proofs](w1-partitions-gemini.md) · [Exact replay](../../scripts/phase42_partitions_gemini.py) · [Wave III proofs](w3-cross-track-exploitation-astra.md)

### Q23. Did completed groups acquire a nontrivial digit-information theorem?

**Lean-supported paper proof** · GF-270. For a completed group write M_G = max G and R_G for the exponent of its reduced dyadic denominator. Phase 41 Problem 6 is disproved by (M_G,R_G) = (91,88),(171,163),(715,702), all checked in Lean. Explicitly G₉₁ = {3,6,7,9,10,52,78,90,91} has sum 14143952357023061622267375/2⁸⁸. Its odd numerator witnesses reduction directly. Cubic families give unbounded drops ≥ (1/3−ε)log₂ M_G for fixed small ε > 0. A nontrivial two-atom group has common odd part d and d divides 2ᴱ+1 for E the difference of the individual dyadic depths. Its numerator has popcount E/2+O(ord_d 2). General entropy bounds require information on the packet digits. [Packet proofs](w1-partitions-gemini.md) · [`group91_denominator_drop`](../../NormalityChecker/ArithmeticOptimization.lean#L757)

### Q24. Did selective prime retention produce a template match?

**Paper proof** · GF-271, BA-131. Retaining 2 and p and reserving smooth atoms isolates a Stoneham stream with polylogarithmic deadline. The entire ln 2 sum has no resulting template match. Whole-union preperiod, near-maximal retention period, real-error gap bounds and unprotected-prime conservation obstruct the specified single-prefix uses of CR-01, OP-09, GF-177 and AC-01 respectively. [Packet proofs](w1-partitions-gemini.md) · [Wave III proofs](w3-cross-track-exploitation-astra.md)

### Q25. Did additional natural series admit positive partitions?

**Paper proof** · GF-269, GF-271. For finitely many positive polynomial-weighted rows Pᵢ(n)(u/b)ⁿ/nˢⁱ, a common fixed-localization partition exists when the finitely many negative-valuation terms sum to a p-integral rational at each unprotected numerator prime p. This condition is also necessary. Localizing at {2,3} admits Li₃(2/3) and Li₄(3/4), with respective log-power deadlines 17 and 21 times N(log log N)². Standalone native radix-6 and specified BBP slots follow under the unit-generation condition in GF-269. [Bank proof](w1-partitions-astra.md) · [Packet proofs](w1-partitions-gemini.md)

### Q26. Which new general partition limitations were established?

**Paper proof** · BA-129, BA-130, BA-131. Keeping native adjacent Gregory or BC-24 pairs intact doubles the leading N log₂ N lower bound. Eventual open-group count ≤ 2 forces limsup M_N/[N(log₂N)²] ≥ 1. For k deep-tail atoms the reduction from largest individual depth E_G to packet depth R_G is ≤ k(k−1)log₂ M_G/2 + k−1. Fixed retained primes preserve the logarithmic deadline floor. These bounds concern specified group constraints. [Bank proof](w1-partitions-astra.md) · [Packet proofs](w1-partitions-gemini.md) · [Wave III proofs](w3-cross-track-exploitation-astra.md)

## D. Euler, theta and automata

Write $\psi(q)=\sum_{n\ge0}q^{n(n+1)/2}$, $\phi(q)=1+2\sum_{n\ge1}q^{n^2}$ and $E(q)=\prod_{n\ge1}(1-q^n)$ in this section.

### Q27. Did we obtain new exact finite normality orders in a fixed undilated family?

**Lean-supported paper proof** · GF-272, BA-134. The fixed positive triangular series ψ(1/2)/d has binary one-frequency < 1/2 for every positive integer d (order zero). The signed square series φ(−1/2)/d is simply normal for every d. Its order is exactly one at prime powers, denominators of odd or twice-odd radix order after removing binary factors, and odd denominators supported on even-order primes. The exhaustive certificate extends exact order one through d = 50000. Larger mixed composites remain open. [Quadratic-series proof](w1-automata-astra.md) · [Exact replay](../../scripts/phase42_automata_astra.py)

### Q28. Did the minimum-denominator classification improve within the Jacobi theta class?

**Lean-supported paper proof** · GF-272, BA-134. For aφ(−2⁻ʰ)/d the minimum odd denominators for exact orders 1,2,3,4 are 1,5,15,255. Fixing a = 1 gives 1,5,15,527. At order four h = 8 works with a = 11 and 1 respectively. Enumerating dilation modulo the radix order and numerators up to rotation rules out smaller denominators. Lean excludes d = 7 at order two. Within this signed Jacobi family only binary order one attains bᵏ = d+1. [Quadratic-series proof](w1-automata-astra.md) · [`theta_seven_order_two_exclusion`](../../NormalityChecker/ArithmeticOptimization.lean#L1275)

### Q29. Did we establish general finite-combination word laws?

**Paper proof** · GF-272. For a finite rational sum of unary integer-valued quadratic exponent series with positive leading coefficients Aᵢ and rational quasipolynomial weights at q = 1/b, each overlapping word frequency exists, including starts on any fixed arithmetic progression. Merging clocks in one square class and computing polyhedral volumes for the remaining gaps gives exact values in ℚ(√(Aᵢ/Aⱼ)). Nonconstant words have rational frequencies. [Quadratic-series proof](w1-automata-astra.md)

### Q30. Did we obtain new exact irrational or algebraic digit frequencies?

**Paper proof** · GF-272. Writing Sₐ = Σₙ≥₁ 2^(−an²), the one-frequency of −S₁+S₂+S₃ is 1−√2/4−√3/6+√6/18. Independent prime square classes give examples of algebraic degree 2ʳ for every r ≥ 1. Two clocks already realize a dense set of maximal-digit frequencies in [0,1]. [Quadratic-series proof](w1-automata-astra.md)

### Q31. Did we classify new natural $q$-series?

**Paper proof** · GF-272. Subtract the positive-index s-gonal partial theta series from the triangular one at 1/b. For nonsquare s−2 the maximal-digit frequency is 1/(2√(s−2)). For s−2 = k², k ≥ 3, it is δ/k, with δ = 1/k for odd k and 1/2+1/k for even k. At s = 3 the series cancel, and at s = 6 the surviving terms are positive even-index triangular terms, giving zero maximal-digit frequency. [Quadratic-series proof](w1-automata-astra.md)

### Q32. Did higher Euler powers or modular values become tractable?

**External input** · GF-272. For E(q) = ∏(1−qⁿ), complex-multiplication coefficient formulas control trailing binary zeros of the second and fourth powers. On represented nonzero coefficients of E⁴, log odd(|a₄(n)|)/log n tends to 1/2 in relative density and v₂(a₄(n))/log n tends to zero. The odd parts for E² are tight in relative density. The completed-digit classifications for the higher powers remain open. R3 did not reconstruct this CM argument. [Quadratic-series proof](w1-automata-astra.md)

### Q33. Did the automata produce a new general decision procedure?

**Paper proof** · GF-272, GF-281. Exact comparison of the algebraic masses with b⁻ᵏ decides uniformity at each fixed order k. For a fixed coprime denominator d, falling-factorial residues also reduce the search over all degrees of a nonzero integer polynomial P(D), D = q d/dq, to finite tables. At d = 3 this excludes order two for every P on E and E³. The toolbox implements a bounded quadratic-word action with its own input restrictions. [Quadratic-series proof](w1-automata-astra.md)

## E. Lambert

For Q > 1 the ordinary Lambert value is $E(Q)=\sum_{n\ge1}1/(Q^n-1)$. The signed variant $E_+(Q)$ has denominator $Q^n+1$. A star inserts the squarefree indicator $\mu(n)^2$ in the numerator. The stretch k means Q = 2ᵏ.

### Q34. Did critical squarefree discrepancy improve below 0.995?

**Lean-supported paper proof** · GF-273. Yes. For E*(2) = Σ μ(n)²/(2ⁿ−1) the upper extreme discrepancy of the binary orbit is ≤ 0.994447110. The proof tapers the deficit at a true tail and spaces restarts. Exact rational enclosures certify the numerical margin. The bound concerns orbit discrepancy, while binary simple normality is open. [Lambert proof](w1-lambert-astra.md) · [Exact replay](../../scripts/phase42_lambert_astra.py) · [`block_count_flux_power_bound`](../../NormalityChecker/ArithmeticOptimization.lean#L1393)

### Q35. Did effective carry recovery improve?

**Finite certificate** · GF-273. A carry reconstructed from 22000 columns has upper mean truncation error ≤ 0.001609059, improving the former width 134400. At width 36000 the error is ≤ 0.000642566. These are directed enclosures within the paper carry-recovery estimate. [Lambert proof](w1-lambert-astra.md)

### Q36. Did the critical carry mean cross $1/2$?

**Open** · GF-273. The sign of the critical mean carry κ−1/2 remains undetermined. With M = 2ʷ and R the raw packed residue mod M, κ−1/2 = ((M−1)/2−E R)/M − 1/(2M) + e_w, with 0 ≤ e_w ≤ ε_w at each common prefix cluster law. Even bounded raw block-sum errors allow κ = 1/2 in the stationary alternating 0,2 model. [Lambert proof](w1-lambert-astra.md)

### Q37. Did we establish positive lower frequency for a specified multiple-one word?

**Open** · GF-273. No specified two-one word has a new positive lower frequency from this argument. Summed over 1 ≤ g < 432, the occurrences of the separated-one words 10ᵍ1 have combined lower frequency ≥ 7.803 × 10⁻¹². A lower bound on that sum does not identify a fixed g with positive liminf. [Lambert proof](w1-lambert-astra.md)

### Q38. Did ordinary Lambert values cross further significant discrepancy thresholds?

**Lean-supported paper proof** · GF-273. The binary upper discrepancies for E(4), E(8), E(16) are respectively ≤ 0.873994035096, 0.815649731172, 0.797087751103. The respective targets 0.85, 0.80, 0.75 remain open. Every fixed finite raw plateau of height and length at least two has positive lower occurrence probability, excluding stationary prefix laws that forbid one. [Lambert proof](w1-lambert-astra.md)

### Q39. Did ordinary $E(4)$ cross its critical carry threshold?

**Open** · GF-273. The ordinary E(4) carry comparison is with C/2−1/2, where C is the mean binary popcount of the divisor count. The threshold lies in [0.169556073382,0.169557212050]. The actual carry has not been separated from this interval. [Lambert proof](w1-lambert-astra.md)

### Q40. Did signed binary thresholds descend below 16 and 15?

**Open** · GF-274. No binary nonnormality threshold descended. For E₊(2¹⁵) and its squarefree companion E₊*(2¹⁴), the upper binary one-frequencies are ≤ 0.502541799 and ≤ 0.506904887 respectively. The proven ranges still start at ordinary stretch 16 and squarefree stretch 15. [Lambert proof](w1-lambert-astra.md)

### Q41. Did ordinary $E_+(8)$ acquire an octal classification?

**Open** · GF-274, BA-132. Octal simple normality of E₊(8) remains undecided. To certify a deficit using the published separate price budget requires a saving above 0.118194622 per octal digit. The successful coupled saving is much smaller. Simple nonnormality in bases 2ˡ for l ≥ 4 was established earlier. [Lambert proof](w1-lambert-astra.md)

### Q42. Did coupled compression overcome the separate-source obstruction?

**Lean-supported paper proof** · GF-274, BA-132. Yes for the pricing obstruction BA-118. Selecting source-disjoint intersecting-tag groups gives a saving > 9.1243 × 10⁻²⁶ per octal digit, over 450 times the earlier certified floor. The remaining deficit in Q41 persists. Even unbounded multi-block replacements cannot reduce an individual nonnegative integer signed-unit price below its least residue modulo 2ˡ−1. [Lambert proof](w1-lambert-astra.md) · [Wave III proofs](w3-cross-track-exploitation-astra.md)

### Q43. Did any fixed signed value acquire an exact limiting frequency?

**Conditional** · GF-274. No new fixed signed value has an unconditional exact limiting frequency here. For fixed stretch in either signed family, all completed word frequencies converge iff, for every positive odd harmonic t, the cluster diameter of the prefix means of exp(2πitUⱼ,ʷ) tends to zero with width w. Uⱼ,ʷ is the w-bit normalized raw residue. Aligned starts require the corresponding progression tests. [Lambert proof](w1-lambert-astra.md)

## F. Information and cross-applications

### Q44. Did higher-dimensional correlated normal families receive exact classifications?

**Paper proof** · GF-275. Yes. Rank of the rationalized cyclotomic moment matrix determines the cell entropy. In base two let $T_{p,m,s}=\sum_{j\ge0}(mp^j)^{-s}2^{-mp^j}$. Take $X=T_{3,1,1}$, $Y=T_{3,2,1}$, $Z=T_{3,1,2}$ and $W=4(28T_{5,28,1}-32T_{5,32,1})$. Then (X+W,Y+W,X+Y+W,Z) has normal marginals and lower/upper joint finite-state dimensions 2+1/28 and 2+5/32 bits per position. Pairs involving Z are jointly normal. Growing full heads plus multiples of a reset stream can each have power-saving discrepancy while a positive Haar component on the joint diagonal precludes joint uniformity. [Ray ranks and applications](w1-joint-crossapp-sol.md) · [Wave III proofs](w3-cross-track-exploitation-astra.md)

### Q45. Did the collective-information framework classify a new arithmetic remainder?

**Paper proof** · GF-275. A family of sums of four unweighted positive rays of the ln 2 Taylor series admits integral packet resets after a rational scaling. If m₋ and m₊ are the least and greatest seeds and Δ = m₊−m₋, the dimensions are (Δ/(2m₋),3Δ/(2m₊)), both tending to zero along the construction. The full Taylor remainder still requires aligned grid concentration. The sparse series Σ 3⁻ᵏ 2^(−2^(2ᵏ)) is binary normal despite subpower active denominators and O(log log N) injections, so those two conditions alone do not control its information. [Ray ranks and applications](w1-joint-crossapp-sol.md)

### Q46. Did any new cancellation theorem permit useful normality transfer?

**Paper proof** · GF-267, GF-275. The exact order-p kernel cancellation and zero full-head valuation transfer normality uniformly to the growing logarithm heads in Q16. Cell rank also transfers joint normality to the specified ray pairs. For the full logarithm, the precision-compatible tail at a cutoff near N still lacks this estimate. [Intrinsic transfer](w1-intrinsic-transfer-gemini.md) · [Ray ranks and applications](w1-joint-crossapp-sol.md)

### Q47. Did the reverse applicability sweep produce a previously unexpected theorem?

**Paper proof** · GF-268, GF-271, GF-276. The reverse sweep connected a classical irrationality measure for π/(3√3) to actual run and transition bounds (Q12), localized partitions to previously obstructed polylogs (Q25), the first odd-band elimination for π/4 and L(1,χ₁₂) to explicit off-support costs of 1/3 and 2 ln 2/(3 ln 3) nats per correct binary digit on seam-safe subsequences, and prescribed-start reciprocal sums to all-even-moment bounds. Each conclusion is tied to its particular representation or radix. [Intrinsic transfer](w1-intrinsic-transfer-gemini.md) · [Ray ranks and applications](w1-joint-crossapp-sol.md) · [Synthesis and benchmark audit](w2-synthesis-literature-registry-gemini.md)

### Q48. Did Stoneham, reciprocal, cubic-character, cap-$M$ or other classical research advance?

**Paper proof** · GF-276. For odd b, rational polynomials of exact degree 130 or 4·178481ʳ (r ≥ 0) preserve base-b normality at α(b,2). The mixed binary Stoneham product has D⁺ ≤ 4/11+2.85 × 10⁻⁴⁵. For 1/α(2,3) a single prescribed-start Weyl test on [3t,9t) suffices, with 2s-th moment O_s,h(tˢ) over starts. On full-depth plateaux of C₁(3)³, qualifying cuts delay sites of residues ±3, ±2 and ±1 mod 9 by respectively 1, 2/3 and 1/3 times log₄ M, with a diverging additive margin. For a continued-fraction alphabet with at least two digits and positive unpaired Bernoulli weights, real-analytic functions yield almost-sure mixed-base joint uniformity whenever no nonzero integer combination within any equal-base group is constant. [Ray ranks and applications](w1-joint-crossapp-sol.md)

## G. Wildcard discoveries

### Q49. Which mathematical opportunities were identified independently of the original assignment plan?

**Paper proof** · GF-277–GF-280. Three independent leads were the arithmetic of the partial sums of Stern's diatomic sequence, the effect of rational division on Kempner–Mahler digits, and extrema of discrepancy for automatic and morphic words. The first suggested studying projected stationary measures mod d, the second tracking head residues on geometric gaps, and the third reducing a continuum supremum to finitely many endpoints. [Stern proof](w1-wildcard-astra.md) · [Exact replay](../../scripts/phase42_wildcard_astra.py) · [Mahler polygons](w1-wildcard-sonnet.md) · [Exact replay](../../scripts/phase42_wildcard_sonnet.py) · [Morphic discrepancies](w1-wildcard-gemini.md) · [Exact replay](../../scripts/phase42_wildcard_gemini.py)

### Q50. Which previously unexplored constants or families became tractable?

**Paper proof** · GF-277, GF-278, GF-279, GF-280. Define s(0) = 0, s(1) = 1, s(2n) = s(n) and s(2n+1) = s(n)+s(n+1). For the Stern partial sums H(n) = Σ₀≤ⱼ<ₙ s(j), the residue law is uniform exactly when gcd(d,6) = 1, with H(n) never 3 mod 4. Polynomial-gap Stern values inherit computable digit laws. Rational multiples of K(b,c) = Σₙ≥₀ b^(−cⁿ) acquire word-law polygons. Thue–Morse, its Mahler reciprocal companion, Rudin–Shapiro, regular paperfolding and the Fibonacci word acquire exact native discrepancies. [Stern proof](w1-wildcard-astra.md) · [Mahler polygons](w1-wildcard-sonnet.md) · [Morphic discrepancies](w1-wildcard-gemini.md)

### Q51. Which existing tools were combined in unexpected ways?

**Paper proof** · GF-277, GF-278, GF-279. Independent polynomial clocks turn the Stern residue law into a convolution. Quadratic plus cubic clocks at denominator 3 have binary zero frequency 43/64 and discrepancy 11/32. Coupling geometric clocks with a cyclic binary de Bruijn word realizes arbitrary prescribed finite order at dimension zero. For a uniquely ergodic subshift with injective radix map and atomless projected law, suppose every legal length-L cylinder has mass ≥ b^(1−L) for L > L₀. Then the extrema of the distribution function minus the identity occur among the endpoints of the depth-L₀ cylinders. [Wave III proofs](w3-cross-track-exploitation-astra.md) · [Morphic discrepancies](w1-wildcard-gemini.md)

### Q52. Which wildcard findings became complete theorems?

**Paper proof** · GF-277–GF-280, BA-133, BA-135. The Stern all-modulus theorem has a power-saving counting error for fixed d. The Mahler polygon gives exact liminf and limsup for every word, including K(2,2)/57 with one-frequency 1/2 and oscillating 00 frequency (68/567 to 166/567). Two binary clocks realize every order k and one ternary clock has exact order 1000 at d = 6446·3¹⁰⁰⁰+1. The Fibonacci discrepancy equals 1−1/b in every base. For the reciprocal $Y_b=1/X_b=\prod_{j\ge0}(1-b^{-2^j})$, D∞(Y₂;2) = Y₂ and the infimum and supremum over coprime divisions of Y_b are 0 and 1 even at strong dimension zero. [Stern proof](w1-wildcard-astra.md) · [Mahler polygons](w1-wildcard-sonnet.md) · [Morphic discrepancies](w1-wildcard-gemini.md) · [Wave III proofs](w3-cross-track-exploitation-astra.md)

### Q53. Which merit additional research or standalone manuscript preparation?

**Open** · GF-277–GF-280. The all-modulus Stern classification with its multi-clock application, the Mahler polygon with its de Bruijn realizations, and the endpoint/scaling theorem each supply a focused manuscript subject. Their historical priority and readiness for specialist publication remain open. Campaign VIII's completed packages cover other results. [Stern proof](w1-wildcard-astra.md) · [Mahler polygons](w1-wildcard-sonnet.md) · [Morphic discrepancies](w1-wildcard-gemini.md)

### Q54. Which exploratory routes were disproved or rigorously limited?

**Paper proof** · GF-277, GF-278, BA-133, BA-135. Uniform weighting of reachable Stern states gives the wrong marginal mod 3. Primitive-root reciprocity excludes order > 2 for a single even-base prime full-reptend clock. Division need not destroy frequencies (d = 37), and digit convergence need not give pair convergence (d = 57). Rational Christoffel spikes exclude an open Sturmian 1/2 plateau. Paperfolding divided by 3 converges, and the proposed Rudin–Shapiro extremal address −10/3 fails. The binary Thue–Morse one-frequency after division by 3 is 3/8. [Stern proof](w1-wildcard-astra.md) · [Mahler polygons](w1-wildcard-sonnet.md) · [Morphic discrepancies](w1-wildcard-gemini.md) · [`primitive_root_even_base_order_le_two`](../../NormalityChecker/ArithmeticOptimization.lean#L1193)

### Q55. What should the next wildcard researchers investigate?

**Open** · GF-277–GF-280. Determine twisted Stern height laws when the compensating radix-order factor is removed from the exponent. Decide if a single composite-denominator binary Mahler clock can reach order ≥ 3. Determine the size of the Sturmian 1/2 plateau and explicit extreme discrepancies for general dyadic-order divisors of Y_b. Each target extends a proved case with an explicit missing arithmetic input. [Stern proof](w1-wildcard-astra.md) · [Mahler polygons](w1-wildcard-sonnet.md) · [Morphic discrepancies](w1-wildcard-gemini.md)

## H. Manuscripts and review

### Q56. Which manuscript drafts were completed?

**Finite certificate** · Campaign VIII. The three internal, Hail-compiled v1 manuscripts are Candidate I on quadratic-series automata, Candidate H on positive partitions, and Candidate A on signed Lambert series. Their PDFs, source pins, claim ledgers, reproduction instructions and readiness assessments are in the packages below. Candidate G has an outline. None of these drafts was externally submitted. [I manuscript](../../papers/candidate-i-qseries-automata-v1/paper.pdf) · [H manuscript](../../papers/candidate-h-positive-partitions-v1/paper.pdf) · [A manuscript](../../papers/candidate-a-signed-lambert-v1/paper.pdf) [Candidate I](../../papers/candidate-i-qseries-automata-v1/PRIORITY_AND_READINESS.md) · [Candidate H](../../papers/candidate-h-positive-partitions-v1/PRIORITY_AND_READINESS.md) · [Candidate A](../../papers/candidate-a-signed-lambert-v1/PRIORITY_AND_READINESS.md)

### Q57. Were the principal proofs independently reconstructed?

**Paper proof** · GF-245, GF-250, GF-256; Campaign VIII. Stage 0 reconstructed the earlier bank and log identities, automata, ray ranks and critical Lambert argument. R4 checked the main mathematical chains in the three drafts, requesting repairs to hypotheses, sentinel primes, source attribution and packaging. R1a–R8 separately examined the new tracks or implementations. R3 explicitly left the CM argument unaudited. Independent human proof reconstruction remains outstanding. [Bank and log reconstruction](s0-audit-bank-log-gemini.md) · [Manuscript review](r4-review-manuscripts-gemini.md) · [Automata, ray and Lambert reconstruction](s0-audit-automata-ray-lambert-sol.md)

### Q58. Which manuscripts merit owner-approved external release?

**Open** · Campaign VIII. None presently has unconditional release clearance. I and H are gated Category 3 candidates for a future preprint, A is Category 2 for targeted specialist review with a gated Category 3 path. Any external release is an owner decision. [Candidate I](../../papers/candidate-i-qseries-automata-v1/PRIORITY_AND_READINESS.md) · [Candidate H](../../papers/candidate-h-positive-partitions-v1/PRIORITY_AND_READINESS.md) · [Candidate A](../../papers/candidate-a-signed-lambert-v1/PRIORITY_AND_READINESS.md)

### Q59. Which require specialist review or further mathematical repair?

**Open** · Campaign VIII. All three require human specialist reading. For I the finite residue automaton must account for eventual nonzero tails and zero-head orientation. For H the analytic bank and native dissection need checking against the pinned Phase 41 theorem. For A the signed one-third law, radix pricing and their multiplicative-function inputs merit independent reconstruction. R4's identified manuscript repairs have been incorporated. [Candidate I](../../papers/candidate-i-qseries-automata-v1/PRIORITY_AND_READINESS.md) · [Candidate H](../../papers/candidate-h-positive-partitions-v1/PRIORITY_AND_READINESS.md) · [Manuscript review](r4-review-manuscripts-gemini.md)

### Q60. What did the historical-priority checks establish?

**External input** · GF-268, GF-277, GF-279; Campaign VIII. Alladi–Robinson precedes the rederived irrationality bound and Hata improves it. Reznick supplies the Stern primitive-pair distribution, distinct from the partial-sum theorem. Dekking and Berstel supply earlier word-frequency and overlap-free results. The literature audit distinguishes sources actually opened from references recorded through prior work. Candidate I credits Jacobi and Rogers–Fine. H credits Dias da Silva–Hamidoune for restricted sums, with the primary article unopened in that audit. A credits Halász and Granville–Soundararajan, whose Corollary 1 enters its least-bit phase law. Historical priority for the resulting digit theorems remains open. [I assessment](../../papers/candidate-i-qseries-automata-v1/PRIORITY_AND_READINESS.md) · [H assessment](../../papers/candidate-h-positive-partitions-v1/PRIORITY_AND_READINESS.md) · [A assessment](../../papers/candidate-a-signed-lambert-v1/PRIORITY_AND_READINESS.md) [Synthesis and benchmark audit](w2-synthesis-literature-registry-gemini.md)

### Q61. Which original publications warrant revision?

**Finite certificate** · Campaign VIII. The four recorded external publications are VI v1.0, I v2.0, VII v1.0 and X v1.0. The archive audit recommends a minor separately versioned revision of I (Manai comparison and degree-129 certificate), and review of the existing post-split VII v2 draft. It recommends sequels for VI and X, with no correctness withdrawal for any of the four. The localized-logarithm paper II is outside this four-record set. [Four-publication audit](p3-published-papers-audit-sonnet.md)

### Q62. Which manuscript overlap or fragmentation issues were resolved?

**Paper proof** · Campaign VIII, GF-256. Candidate I holds the general residue automaton and finite-order construction. The proposed G1 cites I and develops the Euler derivative classifications and irrational frequency 5/12 + √3/72. A later G2 would treat lattice theta, Euler-square barriers and conditional questions. G remains an outline. Candidate H retains its pinned Phase 41 subpower bank, so the newer GF-269 deadline has a separate proof. [G outline](p2-candidate-g-outline-sonnet.md)

### Q63. Which new results were fully kernel-verified?

**Kernel-verified** · GF-264–GF-267, GF-269–GF-270, GF-272–GF-274, GF-277–GF-278. The repaired module adds 67 public theorems. They cover exact logarithm products, moments, rate comparisons, full-alphabet dual exclusion, adelic splits and floor/lcm bounds, full-head valuations and a vanishing coset sum, three packet denominator drops and bank algebra, Stern recurrences/congruences, primitive-root restrictions, the d = 7 theta obstruction, and finite mark, carry and flux inequalities. The two R8 additions are band191_alphabet_mem_iff_precision and block_count_flux_power_bound. The general word laws, asymptotic deadlines and analytic discrepancy bounds use paper proofs. [Lean statements](../../NormalityChecker/ArithmeticOptimization.lean)

### Q64. Which Phase 41 reporting issues were corrected?

**Paper proof** · BA-122, GF-245, GF-250, GF-256, EA-25. BA-122 needs fixed S and vanishing shifted depth. The twelve-node S₁₂ is fixed and its shifted depth is positive. GF-245's subpower argument uses no Weil estimate. GF-250 gives the full odd rate as a limit. Its (1/10,3/5) optimum uses clearing depth over positive real schedules and reduced depth over positive rational schedules. The six- and four-node controls are (3/20,5/8) and (5/32,3/4), and simultaneous endpoint realization assumes nonzero leading local coefficients. GF-256 distinguishes the binary one-frequency 5/12+√3/72 of the fractional part of the negative value Y = (DE + D(E³))(1/2)/3 from 7/12−√3/72 for its absolute value and restricts its prime-power zero drift to E and E³ (theta at 7 has drift 4 mod 7). EA-25's old 2/b² lower bound required b ≥ 3; in binary the exact discrepancy is Y₂. GF-257’s nonproduct law excludes joint uniformity even where marginal questions are open. GF-248/BA-121 bounds the bit length of an unfinished denominator, with log odd denominator = N+o(N) under the chronological hypotheses. GF-253 uses all positive m in the raw arrival row and a combined gap-family bound. GF-246 assumes the small-prime bank condition F(b,u), verified for seven pairs. GF-245 has optimal polynomial exponent one but no proven optimal subpower coefficient. GF-261 confines Padé coprimality to specified progressions and treats the Euler–Mascheroni carrier separately. GF-262 uses Li’s Theorem 1.5 with hypotheses checked against the available preprint and a non-effective rate. [Bank and log reconstruction](s0-audit-bank-log-gemini.md) · [Synthesis and benchmark audit](w2-synthesis-literature-registry-gemini.md) · [Automata, ray and Lambert reconstruction](s0-audit-automata-ray-lambert-sol.md)

### Q65. Did any Phase 42 result upgrade a benchmark status?

**Finite certificate** · GF-264–GF-281. Zero distributional status upgrades across BC-01–BC-50 and BF-01–BF-27. BC-24's run, transition and complexity inequalities still allow D⁺ = 1. The Kempner quotient laws concern divisors beyond the resolved d = 1 benchmark, and Y_b has m = 2 outside BF-27's m ≥ 3 range. The registry and benchmark annotations record progress at the proved scopes. [Synthesis and benchmark audit](w2-synthesis-literature-registry-gemini.md)

### Q66. How did Phase 42 advance each of the four permanent research objectives?

**Paper proof** · GF-264–GF-281, BA-126–BA-135. For normality, GF-272 and GF-278 give exact finite orders, and GF-276 extends polynomial Stoneham normality. For nonnormality, GF-277 supplies explicit biased binary digit laws and GF-280 proves odd divisions of Thue–Morse can lose simple normality. For quantitative distributions, GF-268 bounds actual transitions, GF-273 crosses 0.995, and GF-279 gives exact morphic discrepancies. For limitations, GF-270 refutes a depth conjecture and the ten barriers isolate bounded log searches, masking, global periods, packet constraints, Lambert prices, reciprocity, theta and rational scaling. GF-281 makes eight exact engines reusable. The 50-constant roster and its status decisions are preserved. [Synthesis and benchmark audit](w2-synthesis-literature-registry-gemini.md) · [Wave III proofs](w3-cross-track-exploitation-astra.md) · [Lean statements](../../NormalityChecker/ArithmeticOptimization.lean)
