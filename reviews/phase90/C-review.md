# Phase 90 C · Independent adversarial review

**REJECT the claimed closure of the determinant and mixed-base questions. REVISE the package as a record of two unsuccessful attempts.** The ordinary-time criterion is sound. The Fibonacci exclusion survives a correction of the word and the rounding argument. The claimed five unconditional obstructions do not follow. Stopping this line for the cycle is consistent with dispatch C even if several mathematical questions remain open.

I reviewed the clean checkout at **87f93f511a9bbb3ebc29061a40e373544ae1045e**, against AGENTS.md and dispatch C, lines 136–156. Line numbers below refer to [the note](../../notes/phase90/Logarithms/README.md) and [checker](../../notes/phase90/Logarithms/checker.py) at that revision. I read the [fixture](../../notes/phase90/Logarithms/expected.txt) and [replay](../../notes/phase90/Logarithms/Replay.md) and checked the two historical commit/tree pairs recorded there. This is an independent agent review. Cross-model review is not independent human peer review. I used local sources only. I treat earlier results as inputs with their recorded scope and do not certify external attributions or priority.

| Obligation | Verdict | Decisive check |
| --- | --- | --- |
| C1 incomplete wait, excess bound, scale inversion | ACCEPT | Right endpoint includes the last full gap |
| C1 event comparisons and baseline labels | REVISE | Orbitwise strictness, onset and benchmark identity |
| C2 first failures and rejection ledger | REVISE | Centre and initialization work. First post-prefix cut and carry bound fail |
| Translation, sample minors, unperturbed ECT and exact kernel | ACCEPT identities, REVISE generalizations | Actual nonzero example, no universal nonvanishing |
| Shift and sign controls | ACCEPT finite cases and parity identity, REJECT uniform cancellation conclusion | No coefficient or weight separation theorem |
| Theorem 3.1(1–2) | REVISE | Valid relaxed bounds as liminf/limsup. No survival result |
| Theorem 3.1(3) and claimed closure of History D2 | REJECT | Annihilating a prefix is not a bound on the first surviving basis |
| Proposition 3.2 | REJECT | Single-coordinate gcd does not bound content of a minor |
| Carry alternation and zero-word identity | ACCEPT | Exact for the stated windows |
| Initialized residue obstruction | REVISE | Finite displacement freedom only |
| Theorem 4.1 | REVISE, ACCEPT the numerical exclusion | Complement, rounding and missing proofs below |
| Paired eliminant | REVISE | Reversed weights |
| Proposition 4.2 | REJECT | Wrong simplex volume and false asymptotic bound |
| Slow-gap obstruction | REVISE, REJECT literally linear onset | A specific slightly superlinear onset works |
| Exact Missing Lemma | ACCEPT as an open existential equivalence | Constants may change between formulations |
| Finite certificate | ACCEPT replay, REVISE interpretation | Both modes and all eight diagnostics reproduced |

## C1 and the phase boundary

**Passed (11–75).** For irrational input, rounding adds the next digit, hence the carry is the forward digit difference. A miss through shift t fixes digits through t+2, with a strict endpoint error. On the smaller target, writing u for folded distance gives 1 < 3u < 3/2 and 3u−1 ≥ 61/257. [Frequency §2](../../notes/phase87/Visits/Frequency.md) gives eight sampled runs and multiplier 131070. These branch numerators need not be nearest integers for short runs.

For any infinite hit set, discard the possible hit at zero at cost at most one. On n_J < N ≤ n_{J+1}, the positive count is J. Both clocks telescope, with residuals N−n_J and log(N/n_J), including equality at the upper endpoint. Minimizing J/N there gives the reciprocal limsup mean, including infinite mean. The same minimization for J/log N gives the claimed little-o equivalence. Exponentiation gives the polynomial criterion. Summing g ≤ L+(g−L)₊ gives (1−η)N ≤ (L+C₁)J+n₁+C₀, with no missing last wait. For the weaker occupancy target one may take d near B√log N/log log N for each fixed B, then let B grow. The little-o budget and cutoff consume o(log N), leaving order d log N hits. The pointwise gap alternative follows by summing log increments on the terminal half of the logarithmic clock.

**Minor (28, 49, 65).** The inclusion of target intervals is strict. Strict inclusion of hit sets for each irrational is false. Irrational words with all runs of length three or four have every transition beginning 0111 or 1000, inside the smaller interval. The rational example only separates the tests. A bound on gaps completed *by N* can miss the current wait, while a uniform bound on all completed prefix means suffices by the very next line. Round the exponential schedule to integers, take c positive and discard an initial segment. Its derivative gives the asserted orders.

**Major (5, 71–72, 298).** The [permanent roster](../../docs/benchmarks/classical-constants.toml) lines 118 and 225 assigns **BC-05 to ∛2 and BC-09 to ln 2**. Both remain Open in the relevant digit questions. Correct the identifier in the note. [Spread](../../notes/phase88/Interpolation/Spread.md) and [CC-90–92](../../docs/registry/CC.toml) support the eventual G count, binary fixed-level terminal estimate and binary G log N deficit. Keep the factor 1/log b and the stated radix range for a uniform variable-base deficit. [Deadlines](../../notes/phase89/Applications/Deadlines.md) gives the quoted digit window for s ≥ 40. For N ≥ 40 the extra term over A₄₀ is the explicit minimum of (N−40)/(8·2^K) and J⌊K/2⌋, zero at 40. Its squared-log growth is eventual. The two baselines are otherwise distinguished correctly. Neither establishes positive density.

## C2 and actual arithmetic

**Major (87–89, 177).** At j=1, exp(x)=2 singles out ln 2 among real x. This is a valid first failure for any *different* control. A sparse order alone does not prove the control differs from ln 2. For the named examples use an actual differing digit or the prescribed initial zeros. [Backgrounds](../../notes/phase89/Sparse/Backgrounds.md) provides companions of a particular normal number, not arbitrary long prescribed prefixes of ln 2. The first 2^16 bits are free in the shell family. This does not imply first-cut Taylor failure even for a **maximal** match.

For an exact counterexample put b=6864597183463434168892683891/2^93. Using the note's H and F, rational comparison gives

~~~math
 H_2(93)+F_2(93)<b-2^{-109}<b<H_2(256)+F_2(256)
 <H_2(256)+2F_2(256)<H_2(93)+2F_2(93).
~~~

Choose the first 110 bits in the dyadic cell [b−2^−110,b), then a permitted zero-background continuation. Bit 93 differs, bits 1–92 agree, and cut 93 passes. For each fixed different real, shrinking enclosures only imply **eventual** failure. The check at cut 52 for one 48-bit splice does not establish first failure.

**Passed with scope (88–96).** The fixed [GF-632](../../notes/phase89/Sparse/README.md) is below 2^−65536. Its Padé form at n=3 is below −261, already negative at n=1. In the constant Laurent coefficient of (3−t−2/t)^n the two nonconstant factors occur equally often, so all contributions are positive and A_n ≥ 3^n. The divergence and true-centre failure follow. The log mass and spaced chain orders use fixed D and log R_d comparable to log d. For the [History](../../notes/phase89/History/README.md) mixed test the rescaled cap coefficient at a=4 is at most 24576²(20/19)²/(256 log 2) < 6·10^6, below the limiting span coefficient. Keep this eventual comparable-quality test separate from arbitrary joint constraints and from changing the prefix of the fixed no-11 word. The Kempner comparison and the reduced fixed-ratio allowance do reject the specified weaker routes.

**Major (89, 97, 237).** Common shifts preserve updates, heads' differences, signed Taylor remainders and the ordinary exponent. Dyadic shifts preserve nearest errors and carries beyond the seam. Initialization fails at zero and the exponential factor at j=1 has the displayed negative sign. Reduced denominator protection requires the specially selected shifts and retained cuts starting at J and M in [Phase 86 §3](../../notes/phase86/Logarithm/README.md), not arbitrary rationals or cuts from zero. For example adding 1/2 to H₂(1) changes its denominator. The two signed subtractions are exact. The **upper estimate** in [Frequency (15)](../../notes/phase87/Visits/Frequency.md) has a first term ≥ 2D under the indicated spacing. This is no lower bound on |C|. The note itself gives C=1 for D=1.

## Attempt 1

**Passed (103–164).** Telescoping the recurrence with powers of two gives the stated translated coordinates. The substitution has determinant one. For ordered columns (1,X₁,Y,YX₂) elimination gives (y−1)²−yP₁P₂/(q₁q₂). The shifts 9,21 give 355,1453635, carry −445 and cleared value 41660974. The half-shift changes the sign as recorded. The ln 3 test and the pure-Y collision concern just the displayed configurations.

**Major (125–139).** Universal nonvanishing fails at D=1, v₁=0, v₂=1, where P₁=P₂=1. Even nonzero off-diagonal minors need not be nonlinear in P₁. Take j=1, β=0, orders 0,1 and columns X₁,X₂. The determinant is P₁/q₁−P₂/q₂=−C₁₂/q₂. The quadratic example proves dependence under determinant-preserving operations for that polynomial. The substitution also need not preserve a chosen weighted column space.

**Passed with scope (143–171).** Rolle induction works for each complete initial segment, treating a polynomial alone separately. On each remaining block differentiation acts by an invertible power of h+∂. The ordered Wronskian at zero is the confluent Vandermonde with positive factorials and factors (h′−h) raised to products of multiplicities. Translation multiplies it by a positive exponential. Ordered confluent evaluations have the same sign by coalescence and the zero bound. The t jets are triangular changes of z jets with positive diagonal. This verifies the two unperturbed examples. The fourth-order zero is at z=0. General multi-index columns can collapse to identical functions.

Expanding first in u, then in jε, then in z gives exactly the two binomial factors and B, with out-of-range entries zero and 0^0=1. For each fixed finite minor b is bounded by column degrees. At fixed s the coefficients of z_j^l grow at most exponentially times a polynomial in l, dominated by factorial decay in B. Thus truncation and absolute summation justify Cauchy–Binet. A nonzero permutation matches b≥β and gives nonnegative total exponents. Interpret negative row powers by cancellation before evaluating at ε=0. This is the exact **zero-tail** kernel. The omitted τ terms need their own estimates. The bound in Phase 88 is on weighted tail multi-indices relative to the jet budget.

**Major (177–187).** Prefix stability needs D·2^v times the displacement below the rounding margin. A k/2^m shift need not share m bits and has size |k|2^−m. Agreement gives only an upper bound on displacement, with no uniform Θ(2^−m) lower bound. For a fixed different splice the error tends to its displacement. Sign resets preserve individual magnitudes and character orthogonality gives exactly the displayed parity sum. They generally violate the given integer recurrence. An average cannot rule out cancellation at the actual signs. Even geometric separation permits ties, for example ε₁ε₃−ε₂² at (t,t²,t³), and the same expression in differences X_i−X₄ is available by column combination. This illustrates the missing implication, without claiming a counterexample for a specified full minor. One needs a unique leading weight with a uniform bound on the sum of competitors, or a lower bound within tied groups. ECT positivity supplies neither. Even the positive four-column example cancels through order three. The eight finite resets do not close this issue.

### Theorem 3.1

**Major (193–204).** In the [Phase 88](../../notes/phase88/Interpolation/README.md) conventions set x_i=w_iβ_i/H, s₁=v₀s/H, y_i=w_i b_i/H and z=l/H. With 0<θ<1 and fixed weights before H grows, the proposed Jacobian is K/v₀. The probability density becomes (m+1)!v₀/(Kθ^m), exactly capacity. The moments are E|x|=mθ/(m+2) and E s₁=1/(m+2). Differentiation gives γ*=y₀/θ. The relaxed lower bound follows by dropping the constraints.

The text omits the passage to discrete injection. For checking the **upper bound** there is a short justification. In unscaled index space use disjoint half-open unit boxes based at (β,Ks+j), dilate the first m coordinates by γ and the last by γ^−m. Each image has volume one. The intersected unit lattice boxes satisfy Hall's condition by volume. Their lower corners have b≥β, and for fixed γ<1/θ the slack absorbs O(Σw_i) rounding for all large H. Costs change by o(1) after normalization. Approach the endpoint by continuity after taking limsup. Thus the bounds hold for liminf and limsup and prove convergence in the middle regime. No general existence argument for the asserted limit is given. Use limsup if only an upper bound is needed.

At γ=1 the second contribution is λK/((m+2)v₀), strictly below νθ/(m+2) when y₀<θ. With a_*≤m/(m+2) the negative sign follows. At γ=1/θ the contribution is λρ/((m+2)w₀). Each h slice holds at most asymptotically H^m/(m!∏w_i) columns, so filling from zero gives the stated limiting lower bound on mean h/H. The displayed Cauchy charge dominates that contribution. All three computations concern an optimization with only two incidence constraints.

**Blocker (191, 205).** Being matchable does not imply det Â det B ≠ 0, still less a nonzero grouped coefficient. Already j=0 forbids b>β in the zero-tail kernel. No rank statement connects the first N_col labels to an M-dimensional surviving basis. Dimension counting gives a kernel after imposing at most N_col−M independent conditions, not an upper bound on how many dependent conditions can vanish. The replacement by the N_col-th relaxed cutoff is unjustified. Even granting it, x₀Ỹ₀=θ(λ/(νv₀))^(1/m) and λ/ν<1/2 give the printed product bound, but the Phase 88 endpoint argument also uses Y₀≤x₀. With the tilde this requires λK≤νρw₀. The original reduction to w₀≥K alone does not give it for unrestricted ρ. CC-97 gives an upper allowance for clearing, of the stated order in the prescribed fixed-ratio test. It is no necessary lower bound on actual clearing costs. The new dimension floor for surviving minors has not been proved.

### Proposition 3.2

**Blocker (207–214).** In the integer expansion the q and P exponents follow by summation over the permutation. For the 2^{jh} contribution the guaranteed exponent uses the **minimum** pairing, opposite sorting without restrictions. The upper bound KΣh on any pairing is harmless. For a single i with P_i odd the displayed gcd is equality up to sign. A run of the digits of Dx starting at v+1 after a change gives odd P_v^(D) since its parity is the difference of digits v and v+1 modulo two. A run of x alone does not give the general-D claim. At v=2 for ln 2 the unit numerator is 3, but D=3 gives P=8 and gcd(8,12)=4.

There are three independent missing steps.

1. G_i(0)=0 only supplies a necessary order condition. One also needs l≤h, s−l≤Σ(T_i−1)(b_i−β_i), nonzero coefficients, distinct labels and a nonzero determinant. For example with columns X,X² and rows j=1,2 at equal s≥2, β=0, s<T, writing g=[t^s]G, the rows are (g,2j(P/q)g+[t^s]G²). The determinant is 2(P/q)g². Both rows permit the top degrees individually, but the numerator-free determinant vanishes. A count of rows with large s proves no lower bound on max_S Σb_i over surviving sets.
2. Gcd across products need not equal the product of separate gcds. For a shared odd prime p and exponent vectors (1,0),(0,1), each coordinate has minimum zero but each product is divisible by p. Powers of two also share one prime across coordinates. The correlated minimum and further divisibility after summation remain uncontrolled.
3. Even granting the proposed per-coordinate estimate, log P_i is of order w_i on the intended scales. Summing gives a possible factor m unless a joint weighted estimate or a stronger small-row fraction absorbs it. Separate maximizing sets need not agree. State the weight hypotheses for any uniform t₀ estimate.

The last implication of [History D2](../../notes/phase89/History/README.md) remains open on both sides of the minor.

## Attempt 2

**Passed (222–229).** Apply the digit-difference identity to Dx. Nonzero differences alternate, so interval sums have magnitude at most one. Choosing a nonempty support and first sign, or the all-zero word, gives 2^(w+1)−1. Valid starts are exactly n_j+1 through n_{j+1}−w inclusive. The formula handles g_j=w and the final window because crossing the right hit excludes a zero word.

**Major (231–237).** The recurrence for N_v/L_v is correct. The zero word means ‖2^v x‖ < 2^(−w−1), and 0 < 2^v(x−H₂(v)) < 1/(v+1). Thus the displayed width is a radius, or use twice that leading term for full width. The ratio 2^v/L_v tends to zero but does not establish impossibility of an initialized estimate. The count uses starts before L with lookahead. L identical digits give at least L−w zero starts for L≥w. Exact equality needs a boundary change, obtainable by prescribing one more digit with slack. For L<w the asserted equality is impossible. The displacement argument only tests finitely retained data.

### Theorem 4.1

**Major (246–254).** The Beatty sum starts **10110101**, the morphism starts **01001010**. These words are complements. In particular the sum has 11. Also ⌊v/d⌋ ≥ 20(1+log₂ D) is false. At D=3, d=4, v=207 the onset is met (3^80 < 2^127), but ⌊207/4⌋=51 < 20(1+log₂ 3) since 3^20 > 2^31. The proof omits the exponent and the two density assertions.

**Independent check of the universal inequality.** Write α=1/φ. The positions ⌊nφ⌋ and ⌊nφ²⌋ partition the positive integers by taking differences of ⌊(k+1)α⌋ and ⌊(k+1)(1−α)⌋. In the word with zeros at ⌊nφ⌋ the n-th zero produces a one at the end of its image, position ⌊nφ⌋+n=⌊nφ²⌋. This proves the complement assertion. Complementing leaves all the distances unchanged. The Beatty digit at k is ⌊(k+1)α⌋−⌊kα⌋. Neither word contains three equal consecutive bits, since 1<3α<2.

For completeness I checked the needed combinatorics without assuming an external critical exponent. A length-h factor is determined by the intercept u in [0,1) via its partial sums ⌊u+iα⌋ for 1≤i≤h. The h breakpoints {−iα} are distinct, each changes a partial sum and all h+1 intervals occur by irrational rotation. With F₁=F₂=1, the F_k consecutive rotation points starting at zero have circular gaps φ^(−k+1), φ^(−k+2) for k≥3. Indeed step through indices by (−1)^(k−2)F_{k−1} modulo F_k. The identity F_k α−F_{k−1}=(−1)^(k−1)φ^(−k) gives those positive advances, with multiplicities F_{k−2}, F_{k−1} respectively, summing to one. Consecutive Fibonacci numbers are coprime. Reflection gives the same gaps for the breakpoints.

If F_k≤q<F_{k+1}, q≥2, then ‖qα‖≥φ^−k by the F_{k+1} grid. Equal length-3q factors at distance q would put both intercepts in one half-open interval of width at most φ^−k by the F_{k+2} grid, since F_{k+2}≤3q+1. Impossible, and q=1 is excluded by the run bound. This proves fourth-power-freeness.

Put u=log₂D and ℓ=⌈u⌉+1. For D≥2,

~~~math
 L\ge\lfloor20(1+u)\rfloor\ge19+20u\ge 9(u+2)+10\ge9\ell+10.
~~~

For D=1, L≥20, ℓ=1, including d=2,v=40. A tail is strictly between 1/8 and 7/8, so m=0,D are excluded. Use terminating dyadic expansions for m/D. Straddling a first differing midpoint at bit i≤L−3 would force at least three equal bits of the irrational tail, even if m/D is the midpoint. Thus L−3 bits agree. For a=ord₂D≤ℓ−1, the last tested word ends by a+4ℓ+1≤L−3. Two of 2ℓ+2 words agree by complexity. Equal cylinders force identical residues since 2^(−2ℓ)<1/D₀. Doubling is invertible modulo odd D₀, giving periodicity back to a, also trivial for D₀=1. The period q≤2ℓ+1 obeys a+4q≤9ℓ+3≤L−3. Contradiction. This proves the strict exclusion for **all** the stated integer parameters, independently of the finite sweep.

**Other conclusions checked.** The fixed point contains 100100 at offset 6. Its whole cylinder [36/64,37/64) lies inside the small target. Rotation gives this factor positive frequency. Finite unions of cylinders approximate the target from both sides with at most two boundary cylinders at each depth, whose frequencies tend to zero by the gap calculation. Thus the density exists and is positive, as is transition density. Reflection preserves both.

For the ordinary exponent, let W₂=0,W₃=01 and W_{k+1}=W_k W_{k−1}. The periodic binary values R_k of W_k have written denominators Q_k=2^{F_k}−1. The words W_k W_{k−1} and W_{k−1} W_k agree except for a final swap 01/10, by induction after removing their common W_{k−1}. Hence adjacent rational cross determinants are ±1, proving reduction. The values converge to the fixed-point real and consecutive differences have magnitude 1/(Q_k Q_{k+1}). Subsequent differences are negligible by Fibonacci growth, giving error asymptotic to this magnitude. For a large denominator s choose the first k with Q_{k+1}>4s. Then Q_k≤4s and a different rational of denominator s is at distance at least 1/(2sQ_k) from the limit by separation from R_k. The equal case is covered by the computed errors. This gives μ=1+φ, also for the complement. These checks supply missing justifications for review purposes.

**Major (256).** Restrict the inference to exclusions implied by this actual threshold. No conclusion for arbitrary smaller C or extra shared-numerator conditions follows. With D=2^q−1 the exact log ratio uses log₂(2^q−1), not q. Even 2^(−u−2q) is strictly *less* than 1/(2^u(2^q−1)²)=Q^(−1−δ) with exact δ. A matching prefix alone gives an upper error bound. The displayed lower inequality does not follow.

### Paired grids and Proposition 4.2

**Major (260–266).** Nonzero follows from coprimality and nonintegrality. The interval checks follow from rounding (check n=1,2 directly and use 1/54 thereafter). But |q e₃−r e₂|≥1 gives **|e₃|+(r/q)|e₂|≥1/q**. At an anchor x=a/q with ra−qc=1 the reversed expression is r/q²<1/q, persisting under small perturbations. [GF-642](../../notes/phase89/CrossBase/README.md) gives infinitely many overlaps using a varying residue j. Taking j=1 gives individual overlaps at arbitrarily large scales since 1/(qr)=o(q^(−1−α)) for fixed α<1. Do not attribute a fixed-residue infinite construction in every interval to that result.

**Blocker (268–277).** Let p=m₂, t=m₃ and normalize the binary weight to U. Integrating the remaining t+1 coordinates gives the count divided by M as H tends to infinity at fixed dimension,

~~~math
 \frac K\rho \frac{(m+1)!}{(p-1)!(t+1)!}
 \int_0^{u_2} s^{p-1}(1-s)^{t+1}\,ds.
~~~

At u₂=1 this is K/ρ, whereas the printed count is zero. The proposed product only counts an inscribed product of simplices. Even dropping the factor (1−u₂)^(t+1) gives an **upper** count and hence a lower bound on a cutoff. For K=1, ρ=1/2, p=t→∞ the relaxed selection keeps the bottom half. U has mean p/(m+2) and variance p(t+2)/((m+2)²(m+3))→0. The bottom-half mean differs from the full mean by at most twice the standard deviation. Both selected means therefore tend to 1/2, their sum to **1**, contradicting the claimed upper bound 1/2+o(1). At p=t=4 the checker evaluates a binomial root, not an integrated count. If the intended scores subtract β, state the normalization and restore the offset consistently. In either convention minimization over more labels gives a lower bound on the surviving minimum. The missing lower bound in CrossBase F3 remains open.

## Ordinary time and stop decision

**Blocker for linear onset, Major for the example (285–294).** An exception-free bound for D=1 for every v≥Cd with fixed C forces bounded runs. Take d=⌊v/C⌋ at large v, so v/d≤2C. Then ‖2^v x‖>2^(−2C). The stated onset grows faster than linearly. Unbounded o(v) does not ensure monotonicity, divergence or the asserted threshold. Even ⌊√v⌋+2 gives runs longer than v/d near the proposed onset for large d. Isolated ones have two transitions each, so the one-position gaps are not the transition gaps. Every other transition gap is one.

For the specified log-log example take n_j as one positions. For v≥n₁ the next one is at distance ≤ω(v)+1 by monotonicity. A leading one is followed by zero. This proves the claimed loose distance bound. Put A=log₂ log₂ d+2 and t=v/d≥8A. Then log₂(v+4)≤(log₂ d)(2+log₂ t), so ω(v)+3≤A+3+log₂(2+log₂ t)<t for t≥16. Thus the **displayed superlinear** onset works for D=1. For each fixed D the omitted eventual extension follows by considering the next two ones at distances r,s. Eventually s−r→∞. The tail after the first contributes between D2^−s and 2D2^−s. If D2^−r is integral use that tail, otherwise its distance is at least 2^−r before the tail, leaving at least 2^(−r−1) eventually. Since s=o(v), an onset exists for each fixed d,D. No uniform linear cofactor threshold follows. For this ω the spacing on [√N,N] is comparable to ω(N), so the count is Θ(N/ω(N)). The transition excess is between n_{J+1}−n₁−LJ and n_{J+1}−n₁ by telescoping. This yields the claimed limit without requiring all transition gaps to diverge. No universal restriction on every possible determinant follows.

**Passed as Open (298–306).** The missing lemma is equivalent to positive lower transition density with existential constants. Each nonzero carry covers at most L starts and the lookahead adds at most L−1 shifts. Conversely use L=1. The gap formulation follows from C1 and the window identity. A transition contributes more than 1/4 to the mean distance, and a positive mean forces a positive fraction above some fixed threshold, excluding sufficiently long zero windows. Taylor residue distances divided by L_v differ from actual distances by at most 1/(v+1). This gives the same existential criterion by shrinking thresholds and absorbing finitely many indices (take L₀=1). These are not identical finite events with the same constants. Closing the investigation for this cycle needs no assertion of impossibility.

## Finite certificate and local replay

**Passed for the observed finite outputs.** Windows 11 AMD64, CPython 3.13.13, clean pinned sources, no scratch artifacts. I ran the following from the package directory with subprocess capture, then repeated each command with each of the four documented negative flags. Positive runs took about 0.86 s each, negatives 0.11–0.82 s, with a 90 s per-run timeout. No random inputs or truncation.

~~~sh
python -I -B checker.py
python -I -B -O checker.py
~~~

Both returned 0 with empty stderr. Raw stdout in both was 513 bytes, SHA-256 9eff56837b2bb8162bfa89371841734c55a07fc05e8cc58da502fee45d47cd69 (Windows CRLF). Replacing CRLF with LF yielded the exact 508-byte fixture. Before and after, SHA-256 of expected.txt was 1611be9279cdba559ae91367353d30fd00e6a4815618b80798581c9303e2d4f3 and checker.py (31873 bytes) was ceb38bd514727f6e4cecc97dbeb0ece299a3ce716eba82f413ff4271fab89e9f. This is a local replay, separate from the recorded Hail run.

| --negative argument | Both modes, exit 1, empty stdout, stderr without line ending |
| --- | --- |
| incomplete-wait | REJECT omitted incomplete wait |
| shifted-center | REJECT shifted phase lost ECT positivity |
| sign-reset | REJECT sign-reset failed to cancel leading monomial |
| sturmian-onset | REJECT unconditional pre-onset Sturmian claim |

**Major coverage limitations and Minor implementation notes by line range.** I checked the source sequentially. The AST contains zero asserts and zero float literals. Integer and Fraction operations remain exact under optimization.

| Lines | Audit |
| --- | --- |
| 1–75 | Passed. Half-up rounding, geometric tail factors 2, 9/8 and 4/3, endpoint agreement and strict sign tests are correct. |
| 76–159 | Passed. Row lcm product, pivot swaps and Bareiss updates have the correct scaling. Previous pivot division is exact by the minor identity. Hungarian potentials and rectangular bounds work for these sizes. Minor hardening would check remainders and primal cost. |
| 161–229 | Passed for 71 changes, 26 smaller visits, 69 positive gaps between 1 and 158, excess 13. All intervening cutoffs are visited. Minor issue at 220–225, only the decomposition is tested, no η=1/2 premise or conclusion. |
| 232–295 | Major scope issue. The two local flip patterns use synthetic q=16, not the actual shell-16 spacing 65536. The 48-bit rational splice is not an infinite GF member. Line 268 weakens the upper check by 2^−52. Line 269 tests just cut 52. Dyadic tests use 64,72,80 and one carry pair. |
| 296–325 | Passed. Laurent convolution and integration handle negative exponents exactly for n=1…6. The substituted value 2^−65536 is an upper bound for the sparse number. |
| 328–437 | Passed for sampled matrices. The two endpoint evaluations at 389–392 alone do not certify interior positivity. The ECT argument does. The π check uses a supplied nonzero rational and a repeated fibre. It does not enclose π. The prefix splice and one later shift give finite comparisons. |
| 439–475 | Minor. The four-reset identity is exact. The six-row test compares eight magnitudes about 693147/10^6, not the comment's P₃₅/2³⁵, and does not expand the six-row polynomial. The printed ratio is floored. |
| 477–532 | Passed as finite matching. Costs use λ=693/2000. The rows number 48 and 120. I repeated the optimization with every capped b and 0≤l<M, sufficient since a larger l can always be replaced by a vacant smaller one at the same b. Totals 299896 and 986247 reproduce 10379/144000 and 0. The last relaxed costs 8044 and 11930 lie below all omitted labels. Neither check tests surviving determinants. |
| 535–560 | Passed for the four multipliers. Interval sums are sampled. Minor off-by-one at 550 omits the last full window. The zero test short-circuits at the final nonzero carry before reading beyond the array. |
| 562–624 | Major scope issue. Tests the complement, which preserves the measured distances. Factor and power loops omit the last possible start in 560 digits. Counts 153 and 47 are certified inclusions among 200. The 1580 triples use d=2,3,4, D=1…8 and v from the rounded-up-log onset through 239, with empty ranges possible. The floored exponent makes the tested inequality stronger on that subset. The negative uses D=6, not the comment's 3, with threshold 1/2. |
| 625–662 | Passed for 2≤m≤80 and one rational Bézout witness. Major issue at 653–657, the binomial arithmetic cannot verify Proposition 4.2. |
| 665–676 | Major. Four d values and shell exponents 2…7 after filtering by v≥8d test only an inequality at isolated points. The schedule lacks the +4 and the returned obstruction verdict is a literal string. |
| 679–718 | Major for replay automation. Even if a corrupted test unexpectedly passes, lines 709–711 still return 1 and empty stdout. The documented shell loop checks only those two conditions. Require the exact stderr too. All eight actual runs did produce the intended diagnostic. |

**Disposition.** Keep the finite observations, inversion, carry identity, scoped analytic identities and corrected Fibonacci exclusion. Withdraw the claimed closure of History D2 and CrossBase F3 pending proofs about nonzero minors. Record the ordinary-time lemma as Open. No benchmark change is warranted.
