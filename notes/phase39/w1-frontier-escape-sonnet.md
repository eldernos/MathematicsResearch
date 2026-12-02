# Phase 39 Wave I, Tracks E & F: frontier-changing transformations, protected-prime regrouping, non-nested heads, native radices

Agent `W1-EF-Sonnet`, repaired by `Repair-Sonnet-W1` against the referee report [r1-sonnet-tracks-sol.md](reviews/r1-sonnet-tracks-sol.md) (base `6f701f5`). Companion script: `scripts/phase39_frontier_escape_sonnet.py` (pure stdlib, exact integers and `Fraction`, AST zero-float audit, 10,300 checks, exits 0 under `python -B`, about 16 s).

**Review status.** Everything below is the output of AI models. Cross-model review is not independent human peer review. No benchmark status, registry entry, atlas entry, README or paper is changed by this note.

**Evidence labels.** Each claim carries one of: Kernel-verified, Lean-supported paper proof, Paper proof, Finite certificate, Conditional, External input, Open. Finite digit statistics are never used as evidence; the only numerical content is exact rational arithmetic on named finite objects, and every real constant enters as a rational enclosure.

## 0. Summary

| # | Result | Label | Verdict |
|---|---|---|---|
| E-1 | Band-residue lemma and exact rate of the *node-coprime* b-coprime denominator, ρ = measure of {t > 0 : R(t) ≠ 0}, for every finite log identity with fixed rational nodes; the full b-coprime denominator adds the non-radix node-prime term Σ v_p(den S_M) ln p, which can be linear (atanh(1/3) in binary: v₃ = M + r on M = 3^r, so the full rate is 1 + ln 3 along that subsequence). The pure band formula holds when every node denominator is b-smooth | Paper proof (uses the prime number theorem); lemma, rates and the node-prime contribution re-checked in the script | Reproves CC-01 (1/2) and the Taylor rate 1, gives 0.2263 (I3), 0.1976 (I5) and 1/(K+1) per index (1/(2(K+1)) per bit) for the K-identities, and corrects the overbroad first version |
| E-2 | Rate–height law: n nodes cannot vanish on n+1 consecutive bands; rate ≥ 1/(n+1)² per index; if the first K power sums vanish, ℓ¹-height ≥ (K+1)(1−ξ) ln 2 · ξ^−(K+1) | Paper proof | The odd rate can be pushed down only with explicit height and depth cost |
| E-3 | Moment-cancelling S-unit identities. System size K+2. Existence for every K (linear algebra over ℚ, irrationality of log₂3); exact identities for K = 1, 2, 3 with certified zero sets (K₀ = K+1, finite test T_k ≠ 0 on K < k < K₀ is an empty range): ln 2 = −22 ln(3/4) − 19 ln(9/8) + 20 ln(27/32) (K = 1), and K = 2, 3 with rational coefficients; odd rate per bit 1/4, 1/6, 1/8 | Paper proof (existence) and Finite certificate (instances, rates) | Representations that are neither class-R rewrites nor regroupings of Taylor prefixes, so BA-80/BA-81 do not apply to them as stated (a statement about hypotheses, not a proof that a prefix inequality fails); K = 2, 3 odd rates are below the GF-72 number 0.193911 but count a different quantity (the b-coprime part of the denominator of the unscaled prefix; the full denominator is far larger) |
| E-4 | Template dichotomy (finite): CC-01's combined weight 4·[2\|k] + 3·(−1)^(k/3+1)·[3\|k] is constant on every p-ray for odd p ≠ 3, so finite full-ray selections have CR-01 shape (exact CR-01 test: no resonant head in the tested ranges); the five identities with rate below 1/2 have combined weights that are not ray-constant for p = 3, 5, 7 | CC-02 (Lean+paper) plus Finite certificate for the tested weights | The frontier gain below 1/2 and CR-01 shape are in tension for the tested identities; no general theorem |
| F-1 | q-adic unique-minimum criterion: if some prime q ≠ p has a unique minimum of v_q(a_m/m) over M, then Σ a_m T_m is normal in base b (any b, any odd prime p ∤ b) | Paper proof, input CR-01 (Kernel-verified) | Generalises the 2-adic argument of GF-199 to every prime q ≠ p. Gives normality of every doubling block (direct argument, no Bertrand), every prime-cutoff block, every ordered head F_K^(p) for every odd p, and native ternary heads of ln 2 |
| F-2 | The CR-07 ray decomposition (full 3-rays, k = m·3^j) of the Taylor series; F-1 certifies blocks and heads; block witnesses exist for all 19,199 blocks with K′ ≤ 240 and all 16,272 gap-regime blocks with K′ ≤ 5000 (finite scans of exactly these enumerated domains) | Paper proof (F-1) and Finite certificate (scans) | Moving-cutoff equivalence below |
| F-3 | Moving-cutoff equivalence, alternation lemma, cluster-redundancy proposition, rate partition for ray heads with the correct head/tail limits | Paper proof; GF-199/GF-200 abstract steps are Lean-supported | Non-nested heads exist (different p) but cluster or separate; the packing estimate is an upper bound on differences and says nothing about a lone small tail |
| F-4 | Native ternary ln 2 = 2 Σ_(m odd, 5∤m) T_m^(3,5), triple (b, p, q) = (3, 5, 3): CR-01-compatible, ordered heads normal, BA-83 analogue along K = 3^j | Paper proof (F-1), Finite certificate (994 blocks) | New native-radix orbit statement; prime 2 never appears as a pole |
| F-5 | Normalised frontier ν = (ρ/κ)/ln b with ρ the rate per index and κ the digits of precision per index: binary Taylor 1/ln 2 = 1.443; native ternary atanh(1/3) 1/ln 3 = 0.910; radix-10 identities of height 3 give 1/ln 10 = 0.434 at ξ = 1/10 | Paper proof (E-1) and Finite certificate | A change of observation radix lowers the invariant by a factor ln b but gives no normality information about the binary orbit |

**Headline.** For b-smooth node denominators, the rate of the b-coprime denominator of a finite log identity is exactly characterised by the band-vanishing set Z = {k : T_k = 0} (E-1); for other nodes the non-radix node primes add a separate, possibly linear, term. The rate can be driven to 1/(K+1) per index (1/(2(K+1)) per bit) for K = 1, 2, 3 (certified) and, as an existence statement, for every K, at an explicit height and 2-adic depth cost. The five identities of rate below 1/2 that were tested have combined binary-exponent weights that are not constant on p-rays, so they do not have the CR-01 shape; CC-01 (rate 1/2) does have it, for every odd p ≠ 3, on finite full-ray selections. No representation of ln 2 was found that is simultaneously below rate 1/2 and CR-01-compatible, and no normality of ln 2 follows. The weakest remaining gaps are in §9.

## 1. Notation and the frontier invariants

Fix a radix b ≥ 2. A *representation* is a finite identity

```math
ln 2 = Σ_j a_j ln(1 + x_j),   a_j, x_j rational, 0 < |x_j| < 1,   n = number of nodes.
```

Put ℓ_M(x) = Σ_{m ≤ M} (−1)^(m+1) x^m / m and, for per-node cutoffs M = (M_j), S_M = Σ_j a_j ℓ_(M_j)(x_j). For a rational S let

- e = the least t with den_b(S) | b^t, equivalently e = max over primes p | b of ⌈v_p(den S) / v_p(b)⌉ (the script asserts the equality), where den_b(S) is the b-part of den(S);
- q = the part of den(S) coprime to b (the *b-coprime denominator*);
- P = the largest integer with |ln 2 − S| ≤ b^(−P) *as guaranteed by the rational enclosure of ln 2* (width below 2^(−1600)); the script also checks that the lower enclosure bound excludes b^(−(P+1)), so P is the exact maximal precision for every tabulated radix-2 row (24 of 24);
- A = the reduced numerator, with bits(A) its bit length.

Three prime sets matter. 𝓕 = primes dividing b or a coefficient denominator; 𝓝 = primes dividing a node denominator but not b (the *non-radix node primes*); the *node-coprime b-coprime denominator* q° is the part of den(S) coprime to b and to every prime of 𝓕 ∪ 𝓝. When 𝓝 = ∅ ("every node denominator is b-smooth") q and q° differ by a fixed finite set of primes, an O(log M) factor.

The *scaled frontier* of S is the quadruple (ln q, e − P, P, bits(A)); the ln q column of every table below is reported as a rigorous interval from bits(q) (2^(bits−1) ≤ q < 2^bits), never as a point value. The asymptotic normalised form is ν = (ρ/κ)/ln b with ρ = lim ln q/N the rate per index and κ the digits of precision per index.

*Comparisons and their units.* The Taylor sequence is S_N = Σ_{n ≤ N} 2^(−n)/n (the chronological prefixes, class R: ln q = N + o(N), e = P up to the sampled rows). BA-80 concerns class-R rewrites (same prefixes); BA-81 concerns regroupings of Taylor prefixes with block sums in ℤ[1/S]. GF-72 D2.1 (Paper proof + Marcovecchio): for any rational approximants p_N/q_N of ln 2 itself with |ln 2 − p_N/q_N| ≤ 2^(−N), liminf (log q_N)/N ≥ ln 2/μ′ = 0.193911 with μ′ = 3.574554, where q_N is the *full* reduced denominator and the unit is nats per unit N; it is a floor for approximations to ln 2 itself, not a benchmark for the b-coprime part of a scaled prefix. GF-60 (clearing rates 0.4609, 0.3932, < 0.174 for polynomial kernels) counts odd and 2-adic cost together; GF-182 (entropy ceilings) concerns orbit disagreement, not denominators. [GF-72](../../docs/results.md#gf-72).

*Escape.* BA-80 and BA-81 are stated for class-R rewrites and for regroupings of Taylor prefixes. The representations below use nodes x_j ≠ 1/2 and are not of those kinds, so the barriers do not apply to them as stated. That is a statement about hypotheses; it does not prove that any prefix inequality fails.

## 2. Theorem E-1: band-residue lemma, node-coprime rate, node-prime term

**Lemma E-1.1 (band residue). Paper proof.** Let p be an odd prime not dividing any den(a_j) or den(x_j), and let M ≥ 1 with p² > M (common cutoff). Put k = ⌊M/p⌋ and T_k = Σ_j a_j ℓ_k(x_j). Then T_k is p-integral and

```math
p · S_M ≡ T_k (mod p).
```

Consequently v_p(den S_M) = 1 if p does not divide num(T_k), and v_p(den S_M) ≤ 0 otherwise.

*Proof.* The summand of index m in S_M is c_m = (−1)^(m+1) m^(−1) Σ_j a_j x_j^m. For p ∤ m, c_m is p-integral. If p | m ≤ M write m = pi with i ≤ k < p, so p ∤ i, and c_(pi) = p^(−1) (−1)^(pi+1) i^(−1) Σ_j a_j x_j^(pi), where (−1)^(pi+1) = (−1)^(i+1) because p is odd. Fermat gives x_j^(pi) ≡ x_j^i (mod p) for p-integral x_j. Summing, p S_M ≡ Σ_(i ≤ k) (−1)^(i+1) i^(−1) Σ_j a_j x_j^i = T_k (mod p). ∎

The prime 2 is excluded from the residue argument. If b is odd, 2 is an ordinary fixed prime: v₂(den S_M) ≤ max_{m ≤ M} v₂(m) + (fixed part) = O(log M) when 2 is absent from the node denominators. For per-node cutoffs M_j = ⌊λ_j N⌋ the same argument gives p S_M ≡ R(t) with t = p/N and R(t) = Σ_j a_j ℓ_(⌊λ_j / t⌋)(x_j), which is piecewise constant in t. The script verifies the lemma for every prime outside E = (primes of b, coefficient denominators and node denominators) with √M < p ≤ M and for M < p ≤ M + 80, on all identities of this note. **The primes of E are skipped on purpose: the lemma does not control the node primes, which are measured separately in Theorem E-1(b) and the script's section D2.**

**Theorem E-1 (exact rate). Paper proof; input: prime number theorem.** Let the identity have n nodes, ξ = max |x_j|, and K₀ the least K ≥ 1 with Σ_j |a_j| ξ_j^(K+1) / ((K+1)(1 − ξ_j)) < 0.693 (node-specific ξ_j = |x_j|; 0.693 < LN2_LO is certified by the enclosure). Then T_k > 0 for every k ≥ K₀, so Z = {k ≥ 1 : T_k = 0} is finite and contained in [1, K₀).

(a) *Node-coprime rate.* With common cutoff M,

```math
lim ln q°_M / M = Σ_{k ≥ 1, k ∉ Z} 1 / (k(k + 1)) = 1 − Σ_{k ∈ Z} 1 / (k(k + 1)) =: ρ_band.
```

For per-node cutoffs, lim ln q°_N / N = ρ = Lebesgue measure of {t > 0 : R(t) ≠ 0}. If every node denominator is b-smooth (𝓝 = ∅), q° and the full b-coprime denominator q have the same rate.

(b) *Full b-coprime denominator.* In general

```math
ln q_M = M ρ_band + Σ_{p ∈ 𝓝} v_p(den S_M) ln p + o(M),
```

where the sum over the non-radix node primes can be linear in M. For a prime p ∈ 𝓝, v_p(den S_M) = max(0, −min_{m ≤ M, c_m ≠ 0} v_p(c_m)) whenever the minimum over nonzero summands is attained at a single index; this is exact, not an estimate. Fixed coefficient-denominator primes not in 𝓝 add only O(log M).

*Proof of (a).* (i) Primes p ≤ √M contribute O(√M) to ln q°, since each has v_p ≤ ⌊log_p M⌋; the fixed primes of 𝓕 contribute O(log M) once they are absent from the node denominators; primes p > M do not occur in den(S_M). (ii) For √M < p ≤ M, Lemma E-1.1 applies. Group the primes by band k = ⌊M/p⌋, i.e. p ∈ (M/(k+1), M/k]. If T_k = 0 every prime of the band cancels. If T_k ≠ 0, only the primes dividing num(T_k) cancel. For k ≤ K₁ = M^(1/4), |num T_k| ≤ exp(Ck) has at most Ck / ln √M prime factors above √M, each contributing at most ln M, so the accidental cancellation over all k ≤ K₁ is O(K₁²) = O(√M). For k > K₁ the bands lie below p ≤ M / K₁ = M^(3/4), contributing at most M^(3/4) in total. (iii) The prime number theorem θ(y) = y + o(y) gives the band mass θ(M/k) − θ(M/(k+1)) = M / (k(k+1)) + o(M) for each fixed k, and finitely many k suffice. *Per-node version:* restrict first to primes p ≥ εN, i.e. t = p/N ≥ ε. On [ε, t_max] only finitely many floor values ⌊λ_j / t⌋ occur, so R is a step function with finitely many steps and the PNT count gives |{t ∈ [ε, t_max] : R(t) ≠ 0}| + o(1) for these primes; primes below εN contribute at most θ(εN) = εN + o(N), so ρ is within ε of the restricted measure; let ε ↓ 0. For t < t* = min_j λ_j/K₀ the sum R(t) = ln 2 − (tail) > 0, which gives the closing term t*. ∎

*Proof of (b).* The primes of 𝓕 ∪ 𝓝 are excluded from (a) and are the only primes not covered; the formula is the sum of (a) with their exact valuations. ∎

**Example (EF-C1). Finite certificate + Paper proof.** Take atanh(1/3) = ½ ln 2 in binary, S_M = 2 Σ_{m ≤ M, m odd} 1/(m 3^m), 𝓝 = {3}. For odd M = 3^r the summand m = M has 3-adic valuation −(M + r), and every earlier odd m < M has m + v₃(m) < M + r, so the minimum is unique and v₃(den S_M) = M + r. The band part has Z = ∅ and rate 1, so along M = 3^r the full binary b-coprime rate tends to 1 + ln 3, not 1. The script checks v₃(den S_M) = M + r exactly at M = 9, 27, 81, 243 (11, 30, 85, 248) and the pole formula at M = 100, 101, 150, 200; at M = 243 the 3-part exceeds 1.121·M nats and the part coprime to 6 lies in [0.958·M, 0.961·M]. The same mechanism holds for the Machin node primes 13, 673, 4801 (8749 = 13·673): v_q(den S_101) ≥ 101 for each. This is why the atanh(1/3) rows of §4–§5 have ln q/P above Taylor's.

Identities with b-smooth node denominators (no exceptional prime): Taylor, CC-01, I3, I5, K1–K3 (all node denominators are powers of 2), atanh(1/3) in radix 3, atanh(3/5) in radix 5. For these the pure band formula of (a) is the full statement.

Checked values (exact, `rate_multicut`; schedule λ_j = 1/κ_lo, where κ_lo is the grid-256 rational lower bound for log₂(1/ξ_j)). Per bit of guaranteed precision ρ lies in the stated interval and tends to (1/κ) Σ_(k ∉ Z) 1/(k(k+1)) as the grid is refined: Taylor ρ = 1; CC-01 under the binary-exponent schedule ρ = 1/2; I3 ∈ [0.2261, 0.2263] (κ = log₂(8192/383) = 4.418; schedule value 256/1131); I5 ∈ [0.1975, 0.1976] (κ = log₂(16384/491) = 5.060; schedule value 256/1295); K1, K2, K3 exactly 1/4, 1/6, 1/8 (κ = 2); atanh(1/3) in radix 3 ρ = 1. Here I3 is the dyadic identity 2 = (1 − 3/128)^(−1) (1 − 11/256)^(−9) (1 + 383/8192)^6 of GF-206 and I5 is 2 = (1 − 3/128)^(−10) (1 − 23/2048)^(−9) (1 + 491/16384)^12 (found by the script, product verified exactly). For Taylor, CC-01, I3, I5 and the radix identities Z = ∅, so the whole gain comes from the factor 1/κ (faster geometric convergence at an unchanged index rate 1); only K1–K3 have Z ≠ ∅ (Z = {1}, {1, 2}, {1, 2, 3}).

*Precision lower bound (EF-M1).* For weights λ_j > 0 the triangle inequality gives |ln 2 − S| ≤ Σ_j |a_j| ξ_j^(λ_j N)(…), so min_j λ_j log_b(1/ξ_j) is a *lower bound* on the asymptotic precision per unit N; equality needs a noncancellation argument. For common cutoffs with a unique largest node |x_j| the leading tail has that node's exponential rate (K1–K3: the node −1/4); the atanh rows use their surviving odd power series; the CC-01 exponent schedule has its existing bound. The script's `check(pr_lo >= 1)` is a comparison of *exponents inside a bound*, not a guarantee that a finite target precision is reached: the K3 row at target N = 128 has P = 127. The tabulated "nats per digit of precision" intervals are therefore for *guaranteed* precision.

**Remark.** E-1 is the exact statement behind the observation in GF-206 that substitutions "trade a smaller odd-denominator rate against linearly growing 2-adic depth". It identifies two separate mechanisms: (i) a smaller ξ lowers the rate per digit as 1/κ with no band vanishing, and (ii) vanishing of the low band sums T₁, T₂, … lowers the index rate from 1 to 1/(K+1). E-1 covers logarithm substitutions with rational nodes; an arbitrary integral or hypergeometric kernel needs its own residue identity.

## 3. Theorem E-2: rate–height law

Write s_i = Σ_j a_j x_j^i for the power sums, so T_k − T_(k−1) = (−1)^(k+1) s_k / k.

**E-2(a). Paper proof.** For an identity with n distinct nonzero nodes and nonzero coefficients, T_k = 0 cannot hold for n + 1 consecutive k ≥ 1. Indeed, n + 1 consecutive zeros of T give n consecutive zeros s_(k₀ + 1), …, s_(k₀ + n), and the matrix (x_j^(k₀ + i))_(i = 1..n, j = 1..n) has determinant (∏ x_j)^(k₀) · ∏ x_j · ∏_(j < l) (x_l − x_j) ≠ 0, so a = 0. Hence every window of n + 1 consecutive indices contains a nonvanishing band. Placing a nonvanishing band k_i ≤ i(n+1) in the i-th window and using i(n+1) + 1 ≤ (n+1)(i+1) gives

```math
ρ_index ≥ Σ_(i ≥ 1) 1 / (i(n+1) (i(n+1) + 1)) ≥ 1 / (n+1)².
```

**E-2(b). Paper proof.** Suppose T₁ = … = T_K = 0 (that is, s₁ = … = s_K = 0). Then ln 2 = Σ_(m > K) (−1)^(m+1) s_m / m, and |s_m| ≤ H ξ^m with the ℓ¹-height H = Σ_j |a_j|, so ln 2 ≤ H ξ^(K+1) / ((K+1)(1 − ξ)), i.e.

```math
H ≥ (K + 1)(1 − ξ) ln 2 · ξ^(−(K+1)).
```

The bound also holds for K = 0 (no vanishing power sum), where it reads H ≥ ln 2 (1 − ξ)/ξ: a rate 1/κ per digit costs height at least of order 2^κ. For I3, ξ = 383/8192 gives the bound 14.1 against the actual H = 16. Killing K bands forces the ℓ¹ coefficient height to grow at least exponentially in K, at fixed ξ. The checked ℓ¹-heights are H = 61 (K = 1), 1125.6 (K = 2) and 16205.4 (K = 3), all above the bound. (The cleared ℓ^∞-height of §4 is a different quantity.)

**E-2(c). Finite certificate.** For each of I3, I5, K1, K2, K3, CC-01 the script verifies T_k > 0 for k ≥ K₀, that the zeros of T lie below K₀, that the longest run of vanishing bands is at most n, and the rate inequality ρ ≥ λ/(n+1)².

**Interpretation.** The odd rate falls like 1/(K+1) while the height and depth grow geometrically. This is the quantitative form of the trade-off already noted in GF-60 (fixed unrounded kernels push the combined clearing rate toward 0 only at integer-kernel height cost) and GF-206.

## 4. Theorem E-3: moment-cancelling S-unit identities

**Construction. Paper proof.** Fix the prime set S = {2, 3}. Take n = K + 2 nodes y_j = 1 + x_j = 3^(v_j) / 2^(u_j) with |x_j| ≤ 1/4 (so y_j ∈ [3/4, 5/4], y_j ≠ 1). The coefficients a_j are the unknowns; the denominator exponents are called u_j (they were previously also called a_j). The linear system has K + 2 rows: the 2-adic equation −Σ_j a_j u_j = 1, the 3-adic equation Σ_j a_j v_j = 0, and the K moment equations s_i = Σ_j a_j x_j^i = 0 for i = 1, …, K. When the system is nonsingular with all a_j ≠ 0, unique factorisation (with rational exponents cleared by a common denominator) gives ∏ y_j^(a_j) = 2, so ln 2 = Σ_j a_j ln y_j, and E-1 applies with Z ⊇ {1, …, K}.

*Zero set (EF-C2).* If s_(K+1) ≠ 0 then T_(K+1) = (−1)^K s_(K+1)/(K+1) ≠ 0. That supplies one nonzero band, and the tail bound of E-1 supplies T_k > 0 from K₀ on; **neither excludes a zero T_k = 0 with K < k < K₀**. The zero set is therefore established by the finite test T_k ≠ 0 for K < k < K₀ (exact rational arithmetic), with K₀ the node-specific index of E-1 computed against the certified bound ln 2 > 0.693 (script section A: LN2_LO > 693/1000). For the three concrete identities the test gives K₀ = 2, 3, 4 = K + 1, so the range K < k < K₀ is empty and Z = {1, …, K} exactly. The finite computation (zero set of each instance) is kept distinct from the PNT deduction (rate formula from Z).

**Existence for every K (EF-M6). Paper proof.** For every fixed K ≥ 0 there is a rational identity ln 2 = Σ_j a_j ln y_j over S-units y_j = 3^v / 2^u ∈ [3/4, 5/4], y_j ≠ 1, with s₁ = … = s_K = 0, and hence with rate at most 1/(K+1) per index by E-1.

*Proof.* Let Y be the set of y = 3^v/2^u ∈ [3/4, 5/4] with u, v ≥ 1 and y ≠ 1. It is infinite: log₂ 3 is irrational, so |v log₂ 3 − u| < log₂(5/4) has infinitely many solutions. For y ∈ Y put x = y − 1 and φ(y) = (−u, v, x, x², …, x^K) ∈ ℚ^(K+2). Suppose a rational functional (α, β, c₁, …, c_K) kills φ(y) for all y ∈ Y: −αu + βv + Σ_i c_i x^i = 0. The polynomial part is bounded by Σ|c_i| since |x| ≤ 1/4. Along a sequence in Y with v → ∞ we have u/v → log₂ 3, because |v log₂ 3 − u| is bounded; dividing by v gives β = α log₂ 3, and irrationality forces α = β = 0. Then Σ_i c_i x^i vanishes at infinitely many distinct x, so c₁ = … = c_K = 0. Hence φ(Y) spans ℚ^(K+2). Choose K + 2 elements of Y with linearly independent φ and solve Σ_j a_j φ(y_j) = (1, 0, …, 0) over ℚ; discard zero coefficients (E-2(a) shows at least K nonzero ones are needed). Unique factorisation gives ∏ y_j^(a_j) = 2. ∎

The script confirms the finite-scope version on the 21 admissible candidates (u, v ≤ 44): for K = 0, …, 12 the evaluation matrix of (v₂, v₃, x, …, x^K) has rank K + 2, (1, 0, …, 0) lies in its column span, the basic solution has exactly K + 2 nonzero coefficients, and its product identity and s₁ = … = s_K = 0 are verified exactly. **What stays open:** the precise zero set Z of a given identity (it needs the finite test above in each instance), the existence of identities with a prescribed support size and all coefficients nonzero on a *given* node set, and control of the height (E-2(b) only gives a lower bound).

**Certified instances. Finite certificate.** The script runs an exhaustive search over all subsets of the 21 candidate nodes with |x| ≤ 1/4 and exponents up to 44, reports the lowest-height solution for each K (height = max_j |D a_j| with D the common denominator of the a_j, the ℓ^∞ height of the cleared numerators), verifies the product identity by exact unique-factorisation (sum of coefficient × valuation per prime) and verifies s₁, …, s_K = 0 and s_(K+1) ≠ 0 with exact fractions. The three searches keep only the subsets with all K + 2 coefficients nonzero; "identities found" counts such subsets.

| K | nodes x_j | coefficients a_j | identities found | exact rate per index | exact rate per bit of precision (ξ = 1/4) |
|---|---|---|---|---|---|
| 1 | 1/8, −5/32, −1/4 | −19, 20, −22 | 1318 | 1/2 | 1/4 |
| 2 | −13/256, 1/8, −5/32, −1/4 | −25856/85, 8081/85, 43716/85, −3606/17 | 5980 | 1/3 | 1/6 |
| 3 | −13/256, 139/2048, 1/8, −5/32, −1/4 | −75860833024/12229035, 8534228992/2445807, −427250731/239785, 3500788268/940695, −63307782/62713 | 20348 | 1/4 | 1/8 |

The K = 1 identity in integer form is

```math
ln 2 = −22 ln(3/4) − 19 ln(9/8) + 20 ln(27/32).
```

Check: the 2-adic valuations of 3/4, 9/8, 27/32 are −2, −3, −5, giving (−22)(−2) + (−19)(−3) + 20(−5) = 44 + 57 − 100 = 1, and the 3-adic valuations 1, 2, 3 give −22 − 38 + 60 = 0, so the product is 2 by unique factorisation.

Per-index rates are 1 − Σ_(k ≤ K) 1/(k(k+1)) = 1/(K+1); because ξ = 1/4 gives two binary digits per index, the rate per bit is 1/(2(K+1)).

**Measured frontiers (exact finite measurements at the stated cutoffs; radix 2, target precision N = 128).** ln q / P is an enclosure interval in nats per bit of precision (computed from the bit length of q, so it is rigorous), not a point value. Columns: P, e − P, bits(A)/P.

| representation | schedule | P | e − P | ln q / P | bits(A)/P |
|---|---|---|---|---|---|
| Taylor (class R baseline) | prefix | 135 | 0 | 0.903 – 0.908 | 2.30 |
| CC-01 | binary-exponent | 133 | 0 | 0.432 – 0.437 | 1.63 |
| I3 | common index | 135 | 241 | 0.143 – 0.148 | 2.99 |
| I5 | common index | 137 | 226 | 0.136 – 0.141 | 2.84 |
| K1 | common index | 133 | 191 | 0.192 – 0.198 | 2.71 |
| K1 | per-node | 140 | 102 | 0.331 – 0.336 | 2.21 |
| K2 | common index | 129 | 383 | 0.145 – 0.150 | 4.17 |
| K2 | per-node | 128 | 114 | 0.454 – 0.460 | 2.55 |
| K3 | common index | 127 | 571 | 0.130 – 0.136 | 5.68 |
| K3 | per-node | 125 | 221 | 0.487 – 0.493 | 3.47 |
| atanh(1/3) in radix 2 | prefix | 146 | −146 | 1.182 – 1.186 | 1.71 |
| Machin 26/4801/8749 | prefix | 127 | −103 | 3.591 – 3.596 | 5.37 |

At N = 256 the intervals are Taylor 0.924–0.926, CC-01 0.462–0.464, I3 0.160–0.162 (e − P = 490), I5 0.156–0.159, K1 common 0.219–0.222 and per-node 0.346–0.349, K2 common 0.163–0.166 (e − P = 766) and per-node 0.464–0.467, with the asymptotic ρ values of E-1 as limits (Taylor → 1, CC-01 → 1/2, K1 → 1/4 at the common cutoff, and so on). Small-cutoff values exceed the limits because of the o(M) terms in the proof of E-1. The values e − P = 0 on the two sampled Taylor rows are not an identity for all Taylor cutoffs: at M = 3, S = 2/3, P = 5 and e − P = −5.

The depth e − P and the height bits(A)/P in the table are finite rows at N = 128, 256: the linear ratios 3P to 4.5P for the common-index K rows are *measurements*, and no asymptotic lower bound for them is proved here.

**Comparison with GF-60, GF-72, GF-182 (EF-M3).**

- GF-72 D2.1's number 0.193911 = ln 2/μ′ is a floor for the *full reduced denominator* of any rational approximation p_N/q_N of ln 2 itself with error at most 2^(−N), in nats per unit N. The rates above count only the b-coprime part of the denominator of the *unscaled* prefix, the 2-part being the separate quantity e. There is no contradiction: in every tabulated radix-2 row the full denominator log (ln q + e ln 2, with the interval lower bound) is at least 0.193911·P, which the script asserts row by row. The K-identity odd rates below 0.193911 (K2: 1/6, K3: 1/8) are a consequence of splitting the denominator, and are paid for in depth (e − P = 383 and 571 at N = 128, i.e. 3.0 P and 4.5 P) and in numerator width.
- The per-node ("binary-exponent") schedules give the best total height among the K-identity rows (K1: 2.21 P, below Taylor's 2.30 P) but their odd rate (0.33 to 0.49 nats per bit) is not below the GF-72 number.
- GF-60's polynomial-kernel clearing rates (0.4609, 0.3932, < 0.174) count odd and 2-adic cost together. The rows above show the same pattern at fixed identity height: the odd cost can be pushed far below Taylor's, the combined cost (bits(A)/P) cannot.
- GF-182's ceilings (0.210080 nats; (0.068442, 0.169415)) concern disagreement entropy between orbits, not denominators. None of the identities here enters them; no ceiling is changed.
- *Priority.* This note does not claim a first frontier-changing representation. CC-01 (rate 1/2 for a binary-exponent truncation) and GF-72's adaptive shifted family (log q_N^sh = O(N/log N)) are earlier frontier changes. What is added here is the exact band formula E-1 with its node-prime correction, the explicit K-cancelling identities, and the template tests of §6.

**What E-3 does not give.** It gives no new irrationality exponent and does not improve μ(ln 2); the heights above are far from competitive with Padé/continued-fraction approximants (the Euler–Gauss convergents in §5 have bits(A) ≈ 0.71 P). The identities are frontier-changing in the odd-denominator sense and nothing more.

## 5. Class-R certification and other transformation families

| family | classification | frontier outcome | label |
|---|---|---|---|
| Möbius rewriting (G-04) and Fermat product Σ_j ln(1 + 2^(−2^j)) (G-15) | class R, chronological prefixes equal to Taylor prefixes (checked N = 30, 60, 90) | unchanged (BA-80) | Finite certificate |
| Euler–Gauss continued-fraction convergents of ln 2 | not chronological prefixes of the Taylor series (a different sequence of rationals; any rational sequence u_n → ln 2 is the prefix sequence of Σ 2^n(u_n − u_(n−1)) 2^(−n), so it is the prefix sequence of *some* series at 1/2) | k = 20: P = 50, ln q / P in [0.360, 0.374], bits(A)/P = 0.58; k = 40: P = 101, [0.452, 0.459], 0.68; k = 80: P = 203, [0.484, 0.488], 0.71; k = 160: P = 406, [0.489, 0.491], 0.71 | Finite certificate |
| class-S substitutions (I3, I5, K1–K3) | value-level coincidences between logarithms; b-smooth node denominators | §4 | Finite certificate + E-1 |
| atanh(1/3) in radix 2 | different series (nodes 1/3), same value; non-radix node prime 3 | ln q / P in [1.182, 1.186] (N = 128), [1.242, 1.245] (N = 256): higher than Taylor because 3^M enters the odd denominator (v₃ = M + r on M = 3^r, §2) | Finite certificate + E-1(b) |
| Machin-type identity 26/4801/8749 | non-radix node primes 13, 673, 4801 | ln q / P in [3.59, 3.74], worse | Finite certificate |
| native radix searches b = 3, 5, 10 | plain identities | §8 | Finite certificate |

The continued-fraction row has the best total height among all rows (bits(A)/P ≈ 0.71) with odd rate ≈ 0.49 nats per bit; it is a Diophantine object (a sequence of best approximants), not a re-expansion of the Taylor series, and says nothing about the binary orbit's digit structure. The comparison is with the particular Taylor sequence S_N and the natural representation classes named above; it is not a statement about "any series at 1/2". No logarithm-substitution re-expansion tried in this note gives a different odd rate than the identities of §4, since by E-1 its rate is determined by the vanishing set of its own band sums. Integral-kernel and hypergeometric re-expansions are *not* covered by E-1; each needs its own residue identity.

## 6. Template compatibility (the key table)

Templates: **LS-01** (X = Σ_(m ∈ M(P)) 1/(m^s b^m), finite prime set P, normal iff some p ∈ P is coprime to b), **ST-01** (P(α_(b,p^e)) normal for every nonconstant rational polynomial P and odd p ∤ b), **CC-37** (retain binary-log indices whose cofactor, after removing all powers of primes in a fixed finite set containing 3, is at most a fixed width; the real number is binary normal and the shifted prefix denominator keeps the full 3-power), **CR-01** (F = Σ a_m T_m normal iff Φ_d ∤ P_u, with T_m = Σ_(j ≥ 0) 1/(m p^j b^(m p^j)); applies to finite sums and requires nonresonance to be checked for each head).

*Combined binary-exponent weight.* Writing ln 2 = Σ_k w(k)/(k 2^k), a node x = c/2^e contributes a·e·(−1)^(m+1)·c^m to w(e·m). The CR-01 shape on p-rays k = m p^j (p ∤ m) requires w constant along each ray. For Taylor w ≡ 1; for CC-01

```math
w(k) = 4·[2 | k] + 3·(−1)^(k/3+1)·[3 | k]     (values in {1, 3, 4}),
```

since 2·4^(−j)/j has binary exponent k = 2j and weight 4 (the earlier printed coefficient 2 was a typo for 4).

| representation of ln 2 | LS-01 | ST-01 | CC-37 | CR-01 (finite sums) |
|---|---|---|---|---|
| Taylor series, indices k = m 3^j (CR-07 decomposition ln 2 = Σ_(3∤m) T_m) | no: support is all of ℕ, not P-smooth | only the single ray m = 1 | fixed-width heads F_K are exactly the CC-37 object | **yes** for every finite head F_K and every finite block (Theorem F-1, §7) |
| CC-01 (rate 1/2) | no | no | no (weights depend on the residue of k mod 6) | **yes for every odd p ≠ 3**: w(m p^j) = w(m) because divisibility by 2 and 3 and the parity of k/3 are unchanged by multiplying by p ∤ 6; checked to k ≤ 400 for p = 5, 7, 11, 13. So every finite full-ray selection Σ_(m ∈ M, p∤m) w(m) T_m^(p) has exactly the CR-01 shape with integer weights w(m) ∈ {1, 3, 4}. For p = 3 the weight is *not* constant on rays (m = 2: 4, 1, 1, …; m = 1: 0, 3, 3, …), so 3 cannot be the protected prime. Exact CR-01 test of the ordered heads: p = 5 (K ≤ 30, 29 heads), p = 7 (K ≤ 24, 23 heads), p = 11 (K ≤ 16, 15 heads): no resonant head. The infinite series itself is not a finite sum; no eventually periodic weight generalisation is needed for these heads |
| I3, I5, K1, K2, K3 (nodes with numerators 3, 11, 383, 13, 139, 5, … ≠ ±1) | no | no | no | **no for the tested combined weights**: nodes with \|c\| ≠ 1 contribute c^(k/e) and the combined weight is non-constant on p-rays for p = 3, 5, 7 (kmax 300; example I3, p = 5, m = 7: w(m 5^j) = 21, 1701, 5931020266101). A structural mismatch of a single summand does not by itself exclude cancellation or an alternative representation, so for any other \|c\| ≠ 1 identity the *combined* weight has to be tested |
| atanh(3/5) in radix 5 | no | no | no | no (numerator 3^m in the weight) |
| atanh(1/3) = ½ ln 2 in radix 3, ln 2 = 2 Σ_(m odd) 1/(m 3^m) | no | no | analogue holds for P = {5}, width K | **yes**, with b = 3, p = 5: ln 2 = 2 Σ_(m odd, 5∤m) T_m^(3,5) (Theorem F-1 and §8) |
| Euler–Gauss convergents | not a series of this type | no | no | no |

**Dichotomy (E-4). Paper proof for the rate half (CC-02, Lean+paper); Finite certificate for the template half.** For integer coefficients on {ln(1 − 2^(−k))}, CC-02 gives rate ≥ 1/2 whenever finitely many Y_v vanish, with equality iff a₁ = 0. The only identities with rate < 1/2 produced here (I3, I5, K1–K3) have nodes with numerator ≠ ±1 (−5/32, −13/256, 139/2048, or the I3/I5 nodes) or rational coefficients, hence lie outside CC-02, and their combined weights are non-constant on p-rays (table above). So within the tested identities the frontier gain beyond 1/2 and the CR-01 shape are incompatible. This is a finite test, **not** a theorem for all identities with |c| ≠ 1. The central gap stays: *a frontier-changing representation with rate below 1/2 that is compatible with a fixed-prime template is the open problem; I found neither one nor a theorem excluding it.*

## 7. Protected-prime regrouping and Theorem F-1 (Track F2)

Let b ≥ 2, let p be an odd prime with p ∤ b, d = ord_p(b), and let T_m, P_u be as in CR-01. Here p is a *parameter of the decomposition* (the protected ray prime); q below is a different role.

**Theorem F-1 (q-adic unique minimum). Paper proof; input: CR-01 (Kernel-verified).** Let M be a finite set of positive integers with rational coefficients a_m ≠ 0. Suppose there is a prime q ≠ p such that the minimum of v_q(a_m / m) over m ∈ M is attained at exactly one index m*. Then F = Σ_(m ∈ M) a_m T_m is normal in base b.

*Proof.* Let ζ be a primitive d-th root of unity. Fix u with S ≤ u < pS. The coefficient of X^m in P_u is a_m / (m p^(j_m(u))). Since q ≠ p, its q-adic valuation is v_q(a_m / m), independent of u and unique-minimal at m*. Let 𝔮 be a prime of ℤ[ζ] above q and localise at 𝔮, where every prime other than q is a unit. Divide P_u by q^(v*), v* = v_q(a_(m*)/m*). Then P_u / q^(v*) has coefficients in the localisation, with the coefficient of X^(m*) a unit and all others in 𝔮. Evaluated at ζ it is congruent to c ζ^(m*) (mod 𝔮) with c a unit, and ζ is a unit modulo 𝔮 (ζ^d = 1). So P_u(ζ) ≢ 0 (mod 𝔮) and hence P_u(ζ) ≠ 0. As P_u has rational coefficients, Φ_d ∤ P_u for every u. CR-01 then gives normality. ∎

No condition relates q to d or to b. For q = 2 this is the valuation argument of GF-199 (kernel-verified there for the CR-07 blocks); F-1 shows it works for every prime other than p.

**Corollaries (all with a_m = 1 and p ∤ m).**

1. *Doubling blocks (EF-M4: direct argument).* If K ≤ K′/2 then F_(K′) − F_K is normal. Let r be the largest power of two ≤ K′. Then r > K′/2 ≥ K, so r ∈ (K, K′]; r is prime to every odd p; and r is the unique maximiser of v₂ on (K, K′], since a second multiple of r would be ≥ 2r > K′. This covers every pair with K ≤ K′/2, *including small K′* (for example the singleton block (0, 1]), without a two-prime variant of Bertrand's postulate. Hence every schedule with K_j ≥ 2K_(j−1) has all pairwise block differences normal. A plain prime-in-interval argument can fail in small cases: for K′ = 6 and p = 5 the only prime in (3, 6] is 5 = p, whereas r = 4 works. For p = 3, the largest prime ≤ K′ gives a separate large-K′ witness when it lies in the block; this is an observation about p = 3, not a uniform claim for other protected primes. The script verifies the direct argument on all 160,800 blocks with K′ ≤ 800, K ≤ K′/2 (finite scan; the argument itself is the proof).
2. *Prime cutoffs.* For primes p ≠ q_i < q_j the block (q_i, q_j] contains q_j as its only multiple of q_j (p = 3, checked for the 60 primes q ≥ 5 and all 1770 pairs). So all differences F_(q_j) − F_(q_i) are normal.
3. *Ordered heads.* F_K^(p) = Σ_(m ≤ K, p∤m) T_m^(p) is normal in base b for every K ≥ 1, every odd p, every b coprime to p: the largest power of two 2^r ≤ K is the unique index of maximal 2-adic valuation (2^(r+1) > K and 3·2^r > K) and 2^r is not divisible by p. This holds for q = 2 even when b is even. Checked exactly via the full CR-01 cyclotomic test for p = 3 (K ≤ 60), 5 (K ≤ 40), 7 (K ≤ 32), 11 and 13 (K ≤ 24); every cell is nonresonant.
4. *Nonuniform witnesses (finite scans).* For the CR-07 blocks (b = 2, p = 3), the 2-adic unique-maximum test of GF-199 is silent on 1049 of the 19,199 blocks (K, K′] with K′ ≤ 240 and 3 ∤ K′ (a block with 3 | K′ has the same index set as the block ending at K′ − 1); in each of those a prime q ∉ {2, 3} gives a unique minimum (script: 0 blocks without a witness). In the gap regime (blocks (K, K′] with no prime inside, i.e. p₀(K′) ≤ K < K′, 9 ≤ K′ ≤ 5000) all 16,272 blocks have a prime witness (blocks with 3 ∤ K′). These counts are finite scans of exactly the enumerated domains. An independent prime-exponent enumeration corroborated the witness property, including the extra singleton block (0, 1] omitted by the first loop, which starts at K′ = 2 (the block's one index is its own witness). The exact CR-01 cyclotomic test agrees on all scanned blocks: (b, p) = (2, 3) 2461 blocks with K′ ≤ 70, (2, 5) 811 blocks with K′ ≤ 40, (2, 7) 660 blocks with K′ ≤ 36, (4, 3) 653 blocks with K′ ≤ 36, ternary (3, 5) with a_m = 2 on odd m 994 blocks with K′ ≤ 45; all have prime-q witnesses and zero resonant cells.
5. *Sharpness data.* The CR-06 non-example T₂₀ + T₂₈ + T₃₅ has resonant cells u = 84, …, 104 (21 of 70) and no prime-q witness, consistent with F-1 (the criterion is sufficient; necessity is not claimed).

**Ray decomposition versus selective CRT.** For the binary Taylor series the grouping by full 3-rays k = m 3^j, 3 ∤ m, is the CR-07 decomposition ln 2 = Σ_(3∤m) T_m (SY-09). This is a decomposition into full p-rays and is different from the selective-CRT procedure of GF-204 (S = {3}), which algebraically cancels every competing prime in a finite denominator while keeping the full 3-power in every cutoff (CC-37, O(log N) bits, BA-81). F-1 certifies that every ordered head and every doubling or prime-cutoff block of the ray decomposition is binary normal. The sharp obstruction is a transfer one, not a finite one:

**Proposition F-2 (moving-cutoff equivalence). Paper proof; Lean-supported inequality (GF-200).** Let F_N = Σ_(m ≤ N, 3∤m) T_m. Then ln 2 − F_N = Σ_(m > N, 3∤m) T_m is positive and below 2^(1−N) / (N + 1). By the GF-200 bound τ_N(r) ≤ (b^(m−1) − 1)|r| + (N − m)/N with m = N − ⌈log₂ N⌉ − 1, |D_N(ln 2) − D_N(F_N)| ≤ (⌈log₂ N⌉ + 2)/N → 0. Hence *ln 2 is normal in base 2 iff D_N(F_N) → 0*: transferring the template at moving cutoff K = N is equivalent to the unknown normality of ln 2. (D_N is the finite-N discrepancy statistic; it is not the dimension pseudometric Δ of F-3.)

So the ray decomposition cannot be used to bypass the problem; it reorganises it into a statement about the full-ray heads. The uniform-in-K cancellation (CC-37 scope: "uniform cancellation as the width grows with the cutoff remains open") is exactly what the equivalence says is needed.

**Rate partition for ray heads (EF-C4). Paper proof (upper bound for the head, lower bound for the tail), Finite certificate (table).** The reduced odd denominator of the head head(K, N) = Σ_(m ≤ K, 3∤m) Σ_(j : m 3^j ≤ N) 2^(−m 3^j) / (m 3^j) divides lcm(m ≤ K, 3∤m) · 3^J with J = ⌊log₃ N⌋, so

```math
ln den_odd(head) ≤ ψ(K) + J ln 3 = K + o(K) + O(log N),
```

with min(K, N) in place of K when K > N. The stronger "K + O(log N)" does not follow from the prime number theorem and is not claimed. The tail (Taylor prefix minus head) contains every prime p ∈ (max(K, N/2), N], p ≥ 5, as a unique pole (index p itself), so for K/N → α ∈ [0, 1],

```math
liminf ln den_odd(tail) / N ≥ 1 − max(α, 1/2).
```

When K ≤ N/2 this gives the elementary lower bound N/2 + o(N) for the tail; a stronger "essentially full" claim needs an argument beyond the top band. For K = o(N) the head absorbs only sublinear cost. At K = N the head is the whole prefix and the tail is zero (the table row below: tail 1 bit), so there is **no** conclusion that no cutoff transfers the rate budget to the head; the earlier universal statement was false. Measured at N = 120 (bits of the odd denominator): head 12, 22, 49, 80, 124, 164 for K = 10, 20, 40, 60, 90, 120; tail 159, 159, 158, 158, 93, 1; Taylor prefix 164. The script checks, for each row, bits(lcm) ≤ 3K/2 + 2, that every prime in (max(K, N/2), N] divides the tail's odd denominator and not the head's, and that the tail is empty at K = N.

## 8. Non-nested normal heads (Track F3) and native radices (Tracks F4, F5)

### 8.1 Non-nested heads

BA-83 and GF-199/GF-207 exclude *nested* heads F_K of one series (ordered partial sums). Genuinely different heads available from §7:

- *Different protected primes.* F_K^(3) and F_(K′)^(5) are heads of ln 2 built from different ray decompositions (k = m 3^j versus k = m 5^j); neither is a translate of the other.
- *Non-initial index sets.* y_A = Σ_(m ∈ A) T_m for sets A of F-1 type (for example A with a unique maximal q-adic valuation).

**Proposition F-3 (cluster redundancy). Paper proof; Lean-supported for the packing step (GF-199).** Let x = y_i + z_i for i in a finite set I, and let Δ be the asymptotic dimension pseudometric of GF-199 (Δ = Dim_FS of the difference; symmetric, subadditive, Δ(0) = 0). Then Δ(z_i) ≤ Δ(z_j) + Δ(y_i − y_j). Consequently, for every threshold γ the heads split into single-linkage clusters at scale γ with: (a) between two clusters Δ(y_i − y_j) ≥ γ, so at most one cluster contains a tail with Δ(z) < γ/2; (b) within a cluster all tails differ in Δ by less than (|I| − 1) γ (graph diameter times γ).

*Proof.* z_i − z_j = y_j − y_i and Δ is subadditive and symmetric. (a) is the BA-83 packing statement; (b) is the chain triangle inequality. ∎

*Scope.* The estimate bounds *differences* of tail costs; it gives no lower bound for a lone tail and no information-theoretic redundancy statement beyond that. In particular it does **not** show that a tail below 1/2 requires consecutive head differences to be asymptotically small: a singleton small tail, if independently constructed, is compatible with the packing bound. The moving-cutoff equivalence F-2 concerns the finite-orbit statistic D_N and does not imply such a requirement either. Cross-prime head differences, such as F_K^(3) − F_(K′)^(5), involve two template primes and are outside CR-01; their normality is **Open**.

**Alternation lemma. Paper proof.** Let M contain no two indices m, m′ with m′ = m p^i, i ≥ 1 (in particular p ∤ m for all m ∈ M), and a_m ≠ 0. When u increases to u + 1 = m* p^(j*) with m* ∈ M, j* ≥ 1, exactly one coefficient of P_u changes, namely that of X^(m*), from c = a_(m*) / (m* p^(j*−1)) to c/p, so P_(u+1) = P_u − (1 − 1/p) c X^(m*). If P_u(ζ) = P_(u+1)(ζ) = 0 then (1 − 1/p) c ζ^(m*) = 0, impossible. So resonance never occurs at two consecutive jump cells. The script checks 48 random rational combinations (no jump with resonance on both sides). *Scope (EF-m1):* the lemma concerns cells between jumps (coefficient configurations that differ in one coefficient), not integer positions. It does not bound the number of resonant *integers* or their weighted fraction, since a single cell can be long; the sparsity statement is about resonant jump cells only. Any statement on the density of resonant integers needs an independent count of the gap lengths.

### 8.2 Native ternary and other radices

**Native ternary ln 2. Paper proof (F-1), Finite certificate (994 blocks).** Since ln 2 = 2 atanh(1/3) = 2 Σ_(m odd) 1/(m 3^m), take b = 3 and the odd prime p = 5 (d = ord₅(3) = 4). Index k = m 5^j is odd iff m is odd, so

```math
ln 2 = 2 Σ_(m odd, 5∤m) T_m^(3,5),   T_m^(3,5) = Σ_(j ≥ 0) 1/(m 5^j 3^(m 5^j)).
```

The triple is (b, p, q) = (3, 5, 3): **p = 5 is the protected ray prime and q = 3 is the unique-minimum witness prime** (a b-prime, allowed because F-1 imposes no condition on q beyond q ≠ p). The ordered heads 2 Σ_(m ≤ K, m odd, 5∤m) T_m are normal in base 3 for every K (F-1 with q = 3: 3^r, the largest power of three ≤ K, is odd, prime to 5, and the unique index of maximal 3-adic valuation, since 3^(r+1) > K). The same 3^r proof applies to *every* odd p ≠ 3, including p = 7 and 11 beyond their finite checks (the domain p ∤ b stays explicit, and p is a parameter of the decomposition). Along K = 3^j every block (3^i, 3^j] has the unique maximum 3^j, so the BA-83 packing argument applies verbatim in base 3: at most one tail 2 Σ_(m > 3^j, …) T_m can have Δ below 1/2. Checked exactly with the CR-01 test in base 3: p = 5 (K ≤ 40), 7 (K ≤ 30), 11 (K ≤ 24), all nonresonant, with the witness (q, m) = (3, 3^r) confirmed in each head. The base-3 packing instance is not separately Lean-verified (the abstract packing lemmas are, in GF-199).

**Frontiers in native radices (exact measurements; ln q / P as enclosure intervals).**

| representation | radix | digits of precision per index (κ) | exact ρ per digit of precision | measured ln q / P (nats per digit) | e − P |
|---|---|---|---|---|---|
| Taylor (binary) | 2 | 1 | 1 | 0.903–0.908 (N = 128), 0.924–0.926 (N = 256) → 1 | 0 |
| atanh(1/3) native | 3 | 1 | 1 | 0.782–0.792 (P₃ = 70), 0.874–0.879 (P₃ = 134) → 1 | −7, −4 (depth at most logarithmic) |
| atanh(3/5) native | 5 | 0.317 | 3.160 | 1.675–1.732 (P₅ = 12), 2.331–2.363 (P₅ = 22) → 3.16 | 19, 41 |
| height-1 identities with ξ = 1/3 (b = 3) | 3 | 1 | 1 | exact rate only | |
| height-1 identities with ξ = 9/25 and 44/125 (b = 5) | 5 | 0.63 to 0.65 | 1.580 and 1.542 | | |
| height-3 identity with ξ = 1/10 (b = 10) | 10 | 1 | 1 | exact rate only | |

For native radix 3 the full depth beyond precision is at most logarithmic by the elementary denominator bound (the 3-part of den S_M is at most 3^(M + ⌊log₃ M⌋) and the odd tail is of size 3^(−M)); the two measured values are consistent. All entries have node denominators that are b-smooth, so E-1(a) is the full statement.

By E-1, with Z = ∅ in every case, the odd rate per index is 1 at ξ = 1/b. With ρ the rate per index, κ the digits of precision per index, the *normalised* invariant is ν = (ρ/κ)/ln b (not ρ/(κ ln b) applied to a rate that has already been divided by κ, as in an earlier draft of the summary table). It equals 1/ln 2 = 1.443 for binary Taylor (ρ = 1, κ = 1, b = 2), 1/ln 3 = 0.910 for native ternary (ρ = 1, κ = 1, b = 3), and 1/ln 10 = 0.434 for the radix-10 identities with ξ = 1/10 (for example 3 ln(1 + 1/80) − 2 ln(1 − 739/10000) + 2 ln(1 + 61/625) − 3 ln(1 − 1/10) = ln 2, verified exactly). Reading a representation in the radix of observation lowers ν by a factor ln b but is a change of observer: it carries no information about the *binary* orbit unless a transfer between radices is proved, and none is known for ln 2 (cf. the radix-3 ray normality above, which is a statement about ternary digits only).

**Structure of odd-index series.** In the ternary series the prime 2 never occurs as a pole (all indices m are odd), and rays m·2^j leave the odd support entirely; the prime 2 is invisible to any CR-01 decomposition of the odd series. Protected-prime regrouping therefore has only odd prime choices for p. The natural *protected ray prime* of the native triple is p = 5 (or any odd p ≠ 3 with p ∤ b); the prime 3 = b plays the different role of *witness prime* q, whose 3-adic structure is what F-1 exploits for the heads. In radix 2 the dual statement is that q = 2 is the available witness for every ordered head.

**New actual-orbit consequences (all finite-level, no normality of ln 2).**

1. Every ordered ray head of ln 2 is normal in base b = 2 for every odd p (not only p = 3), and every doubling or prime-cutoff block is normal; in base 3, the native odd-index heads are normal for every odd p ≠ 3 by the 3^r argument (finite exact CR-01 checks for p = 5, 7, 11).
2. A frontier-changing identity (K = 1, 2, 3) shows that finite approximants of the binary orbit exist with odd denominator rate 1/4, 1/6, 1/8 per bit but at depth e − P ≈ 3P to 4.5P (finite rows); the tested ones do not have the CR-01 shape.
3. The native ternary series replaces the 1/ln 2 invariant by 1/ln 3 without a depth cost (e − P ≈ 0).

## 9. Weakest remaining gaps

1. **Blocks inside prime gaps for general K′ (Open).** F-1 covers every doubling block (direct argument) and all prime-cutoff blocks. The uncovered regime is K ≥ p₀(K′), i.e. blocks without a prime. A Sylvester–Schur argument (a block of L ≤ K consecutive integers above K has an element with a prime factor q > L, and q divides only that element) gives a witness unless that element is divisible by p; the unconditional statement needs a Sylvester–Schur theorem for products of integers coprime to p (a *p-avoiding Sylvester–Schur theorem*). In a general application the prime witness must belong to a *retained* index (p ∤ m) and be different from p. Finite certificate only: all 16,272 gap-regime blocks with K′ ≤ 5000 have a witness.
2. **Cross-prime head differences (Open).** Normality of F_K^(3) − F_(K′)^(5), or any combination of rays for two different protected primes, is outside CR-01.
3. **Identities with prescribed shape (Open).** Existence of moment-cancelling identities for every K is proved (§4), but the exact zero set of an instance needs its finite test, an identity with all K+2 coefficients nonzero on a *given* node set is not guaranteed, and the height is controlled only from below (E-2(b)). Template compatibility of any identity with rate below 1/2 is open in general (§6 tests five identities only).
4. **Uniformity as the width grows with the cutoff (Open; CC-37 scope).** F-2 shows this is equivalent to normality of ln 2.
5. **Periodic-weight series and finiteness.** CC-01's weight is constant on p-rays for odd p ≠ 3, so its finite full-ray selections have the CR-01 shape; CR-01 itself applies to finite sums, so the infinite series is not covered, and every head still needs its own nonresonance check (done for the ranges stated in §6).

## 10. What the evidence shows and does not show

- Proven here (Paper proof): E-1 (with the node-prime correction), E-2, the existence part of E-3, F-1 (including the direct doubling corollary), F-2, F-3, the alternation lemma, the rate-partition bounds. Proven with a finite certificate: the identities of §4 and their zero sets, the exact rates, the measured tables, the block witness scans, the combined-weight tests.
- Not shown: any new normality or nonnormality of ln 2 itself; any change in μ(ln 2); any improvement of a benchmark status (none is claimed); template compatibility of any identity with rate below 1/2.
- Finite digit and denominator statistics in the tables are exact finite measurements at the stated cutoffs and are not used as evidence for any asymptotic statement; asymptotics are cited only where E-1 or E-2 proves them.
- Cross-model review is not independent human peer review.

## 11. Reproduction

```
python -B scripts/phase39_frontier_escape_sonnet.py
```

Pure standard library (`fractions`, `math.gcd`, `itertools`, `ast`). Sections A to P correspond to: AST zero-float audit (A); exact product identities (B); S-unit search for K = 1, 2, 3 with K₀ and zero-set certificates (C) and the linear-algebra span check (C2); band-residue lemma and rates (D, E) with the node-prime measurements (D2); rate–height law (F); scaled frontier table with enclosure intervals and the exact-e / exact-P checks (G); class-R and continued-fraction rows (H); native radix searches (I); F-1 witnesses, CR-01 exact cyclotomic test, direct doubling scan (J, K, L); rate partition (M); alternation lemma (N); combined binary-exponent weights and CC-01 head tests (O); summary (P). The script prints "all checks passed" and exits 0 (10,300 checks, about 16 s on the Windows host; no Lean, LaTeX or Linux build is involved, so Hail was not used).

## 12. Handoff

- Do not add K-identities to any registry result as a normality or exponent advance. The defensible registry statement is E-1 (with its node-prime term) plus the K = 1, 2, 3 certificates with the explicit depth and height costs and the template tests of §6.
- F-1 is a candidate registry result (a q-adic strengthening of GF-199's unique-valuation theorem); it depends on CR-01 only, and corollaries 1 to 3 are unconditional (no Bertrand needed for the doubling blocks).
- BA-80 and BA-81 remain intact for class-R rewrites and regroupings; the K-identities are outside their stated hypotheses and are not counterexamples to either barrier.

## 13. Repair log (R1 referee report)

| ID | Repair | Where |
|---|---|---|
| EF-C1 | E-1 restated for the node-coprime denominator; node-prime term and the atanh(1/3) example (v₃ = M + r on M = 3^r, rate 1 + ln 3); pure band formula restricted to b-smooth node denominators; multi-cutoff proof restricted to t ≥ ε then ε ↓ 0; 2 excluded in the residue argument; script no longer silently skips node primes (section D2) | §2, script D, D2 |
| EF-C2 | system size K+2; denominator exponent renamed u_j; zero set by the finite test T_k ≠ 0 on K < k < K₀; K₀ = 2, 3, 4 against the certified ln 2 lower bound | §4, script C |
| EF-C3 | CC-01 weight corrected to 4·[2\|k] + 3·(−1)^(k/3+1)·[3\|k], constant on p-rays for odd p ≠ 3; finite selections have CR-01 shape; combined weights of the |c| ≠ 1 identities tested; protected prime clarified | §6, script O |
| EF-C4 | head ψ(K) + O(log N) = K + o(K) + O(log N); tail floor 1 − max(α, 1/2); K = N overclaim removed | §7, script M |
| EF-M1 | ρ, κ, ν = (ρ/κ)/ln b; lower-bound precision; pr_lo ≥ 1 is an exponent comparison | §2, §8.2, script E |
| EF-M2 | ln q reported as bit-length enclosure intervals; e defined as max ⌈v_p/v_p(b)⌉ (asserted); P exactness checked; Taylor M = 3 counterexample; depth rows are finite measurements | §1, §4, script G |
| EF-M3 | GF-72 floor restated for the full denominator of approximations to ln 2; priority claim dropped; comparison with BA-80/81 stated as hypotheses; CF claim narrowed; non-logarithmic kernels flagged | §1, §4, §5 |
| EF-M4 | direct doubling proof, small K′ and the singleton (0, 1], K′ = 6, p = 5 example; counts labelled finite scans | §7, script K |
| EF-M5 | Δ = Dim_FS versus D_N; cluster estimate scope; false necessity claim removed; CR-07 versus selective CRT | §7, §8.1 |
| EF-M6 | linear-algebra existence proof for every K; 21-candidate scope; ℓ^∞ height = max cleared numerator | §4, script C2 |
| EF-m1 | alternation lemma scope: cells versus integers | §8.1 |
| EF-m2 | triple (3, 5, 3): protected prime 5, witness prime 3; 3^r proof for every odd p ≠ 3 | §8.2, script L |
