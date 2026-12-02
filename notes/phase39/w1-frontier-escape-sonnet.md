# Phase 39 Wave I, Tracks E & F: frontier-changing transformations, protected-prime regrouping, non-nested heads, native radices

Agent `W1-EF-Sonnet`. Base commit `62524d8`. Companion script: `scripts/phase39_frontier_escape_sonnet.py` (pure stdlib, exact integers and `Fraction`, AST zero-float audit, 10,142 checks, exits 0 under `python -B`, about 25 s).

**Review status.** Everything below is the output of one model. Cross-model review is not independent human peer review. No benchmark status, registry entry, atlas entry, README or paper is changed by this note.

**Evidence labels.** Each claim carries one of: Kernel-verified, Lean-supported paper proof, Paper proof, Finite certificate, Conditional, External input, Open. Finite digit statistics are never used as evidence; the only numerical content is exact rational arithmetic on named finite objects.

## 0. Summary

| # | Result | Label | Verdict |
|---|---|---|---|
| E-1 | Band-residue lemma and exact odd-denominator rate ρ = measure of {t > 0 : R(t) ≠ 0} for every finite log identity with fixed rational nodes; per digit of precision ρ = (1/κ) Σ_(k ∉ Z) 1/(k(k+1)), κ = log_b(1/ξ) | Paper proof (uses the prime number theorem); lemma and rates re-checked in the script | New, general. Reproves CC-01 (1/2) and the Taylor rate 1, and gives the rates 0.2263 (I3), 0.1976 (I5) and 1/(2(K+1)) for the new K-identities |
| E-2 | Rate–height law: n nodes cannot vanish on n+1 consecutive bands; rate ≥ 1/(n+1)² per index; if the first K power sums vanish, ℓ¹-height ≥ (K+1)(1−ξ) ln 2 · ξ^−(K+1) (K = 0 gives H ≥ ln 2 (1−ξ)/ξ) | Paper proof | New. Shows the odd rate can be pushed down only with explicit height and depth cost |
| E-3 | Exact moment-cancelling identities K = 1, 2, 3 with all nodes 3-smooth-dyadic: ln 2 = −22 ln(3/4) − 19 ln(9/8) + 20 ln(27/32) (K = 1), and K = 2, 3 with rational coefficients; odd rate per digit of precision 1/4, 1/6, 1/8 | Finite certificate (exact unique-factorisation check of each identity, exact rate) | First frontier-changing representations that leave both BA-80 (class R) and BA-81 (regroupings); the K = 2, 3 rates (1/6, 1/8) lie below the GF-72 floor 0.193911 (K = 1 has 1/4), at 2-adic depth e−P ≈ 3P to 4.5P and total height bits(A) ≈ 4.2P to 5.7P at a common cutoff (K = 2, 3) |
| E-4 | Alphabet dichotomy: inside the CC-02 alphabet the rate is ≥ 1/2; every identity found with smaller rate has a node with numerator ≠ ±1, which none of LS-01, ST-01, CC-37, CR-01 accepts | CC-02 (Lean+paper) plus Paper proof of the template mismatch | The frontier gain and the template compatibility are in direct tension |
| F-1 | q-adic unique-minimum criterion: if some prime q ≠ p has a unique minimum of v_q(a_m/m) over M, then Σ a_m T_m is normal in base b (any b, any odd prime p ∤ b) | Paper proof, input CR-01 (Kernel-verified) | Generalises the 2-adic argument of GF-199 to every prime. Gives normality of every Bertrand block, every prime-cutoff block, every ordered head F_K^(p) for every odd p, and native ternary heads of ln 2 |
| F-2 | Selective CRT with protected prime p = 3 is exactly the CR-07 ray decomposition; F-1 certifies blocks and heads; block witnesses exist for all 19,199 blocks with K′ ≤ 240 and all 16,272 gap-regime blocks with K′ ≤ 5000 | Paper proof (F-1) and Finite certificate (scans) | Sharp obstruction for transferring to ln 2 itself: moving-cutoff equivalence below |
| F-3 | Moving-cutoff equivalence, alternation lemma, cluster-redundancy proposition, rate partition for ray heads | Paper proof; GF-199/GF-200 abstract steps are Lean-supported | Non-nested heads exist (different p) but cluster or separate; neither case produces a small tail |
| F-4 | Native ternary ln 2 = 2 Σ_{m odd, 5∤m} T_m^(3,5) (base 3, p = 5): CR-01-compatible, ordered heads normal, BA-83 analogue along K = 3^j | Paper proof (F-1), Finite certificate (994 blocks) | New native-radix orbit statement; prime 2 never appears as a pole |
| F-5 | Normalised frontier ln q / ln(1/error): binary Taylor 1/ln 2 = 1.443; native ternary atanh(1/3) 1/ln 3 = 0.910; radix-10 identities of height 3 give 1/ln 10 = 0.434 at ξ = 1/10 | Paper proof (E-1) and Finite certificate | A change of observation radix lowers the invariant by a factor ln b, but gives no normality information about the binary orbit |

**Headline.** Frontier-changing representations of ln 2 exist and are exactly characterised by the band-vanishing set Z = {k : T_k = 0} (E-1). The rate can be driven to 1/(2(K+1)) per digit of precision for K = 1, 2, 3 (certified) at an explicit cost. Every such representation violates the node alphabet of the four fixed-prime normality templates, and the template-compatible representations (Taylor rays, native ternary, CC-01 as a periodic-weight series) have rate ≥ 1/2. No representation of ln 2 was found that is simultaneously frontier-changing and template-compatible, and no normality of ln 2 follows. The weakest remaining gaps are listed in §9.

## 1. Notation and the frontier invariants

Fix a radix b ≥ 2. A *representation* is a finite identity

```math
ln 2 = Σ_j a_j ln(1 + x_j),   a_j, x_j rational, 0 < |x_j| < 1,   n = number of nodes.
```

Put ℓ_M(x) = Σ_{m ≤ M} (−1)^(m+1) x^m / m and, for per-node cutoffs M = (M_j), S_M = Σ_j a_j ℓ_(M_j)(x_j). For a rational S let

- q = the part of den(S) coprime to b (the *b-coprime denominator*), and e = the exponent of b-primes in den(S);
- P = the largest integer with |ln 2 − S| ≤ b^(−P) (the guaranteed precision in b-ary digits);
- A = the reduced numerator, with bits(A) its bit length.

The *scaled frontier* of S is the quadruple (ln q, e − P, P, bits(A)). Its asymptotic normalised form is ν = ln q / ln(1/error). The relevant comparisons are the Taylor frontier (class R, BA-80, all chronological prefixes Σ_{n ≤ N} 2^(−n)/n, ln q = N + o(N), e − P = 0), GF-72 (liminf ln q_N / N ≥ 0.193911 for unshifted chronological prefixes), GF-60 (clearing rates 0.4609, 0.3932, < 0.174 for polynomial kernels) and GF-182 (entropy ceilings, not denominators).

*Escape.* A representation escapes BA-80 when it is not a class-R rewrite (its formal series differs from Λ, so its prefixes are not Taylor prefixes). It escapes BA-81 when its truncations are not regroupings of Taylor prefixes with block sums in ℤ[1/S] (so the unique poles at primes in (N/2, N] are not forced). Both are satisfied by every identity below, since each uses nodes x_j ≠ 1/2.

## 2. Theorem E-1: band-residue lemma and exact odd-denominator rate

**Lemma E-1.1 (band residue). Paper proof.** Let p be an odd prime not dividing any den(a_j) or den(x_j), and let M ≥ 1 with p² > M (common cutoff). Put k = ⌊M/p⌋ and T_k = Σ_j a_j ℓ_k(x_j). Then T_k is p-integral and

```math
p · S_M ≡ T_k (mod p).
```

Consequently v_p(den S_M) = 1 if p does not divide num(T_k), and v_p(den S_M) ≤ 0 otherwise.

*Proof.* The summand of index m in S_M is c_m = (−1)^(m+1) m^(−1) Σ_j a_j x_j^m. For p ∤ m, c_m is p-integral. If p | m ≤ M write m = pi with i ≤ k < p, so p ∤ i, and c_(pi) = p^(−1) (−1)^(pi+1) i^(−1) Σ_j a_j x_j^(pi), where (−1)^(pi+1) = (−1)^(i+1) because p is odd. Fermat gives x_j^(pi) ≡ x_j^i (mod p) for p-integral x_j. Summing, p S_M ≡ Σ_(i ≤ k) (−1)^(i+1) i^(−1) Σ_j a_j x_j^i = T_k (mod p). ∎

For per-node cutoffs M_j = ⌊λ_j N⌋ the same argument gives p S_M ≡ R(t) with t = p/N and R(t) = Σ_j a_j ℓ_(⌊λ_j / t⌋)(x_j), which is piecewise constant in t. The script verifies the lemma for every prime √M < p ≤ M and for M < p ≤ M + 80 on all identities of this note.

**Theorem E-1 (exact rate). Paper proof; input: prime number theorem.** Let the identity have n nodes, and let ξ = max |x_j|. Define K_0 as the least K ≥ 1 with Σ_j |a_j| ξ^(K+1) / ((K+1)(1 − ξ)) < 0.693. Then T_k > 0 for every k ≥ K_0 (because ln 2 − T_k is bounded by the same tail), so Z = {k ≥ 1 : T_k = 0} is finite. With common cutoff M,

```math
lim ln q_M / M = Σ_{k ≥ 1, k ∉ Z} 1 / (k(k + 1)) = 1 − Σ_{k ∈ Z} 1 / (k(k + 1)).
```

For per-node cutoffs, lim ln q_N / N = ρ = Lebesgue measure of {t > 0 : R(t) ≠ 0}. The normalised invariant is ν = ρ / (ln b · κ), where κ is the number of b-ary digits of precision per unit of N.

*Proof.* (i) Primes p ≤ √M contribute O(√M) to ln q, since each has v_p ≤ ⌊log_p M⌋; primes dividing den(a_j) den(x_j) other than primes of b form a fixed finite set contributing O(log M); primes p > M do not occur in den(S_M). (ii) For √M < p ≤ M Lemma E-1.1 applies. Group the primes by band k = ⌊M/p⌋, i.e. p ∈ (M/(k+1), M/k]. If T_k = 0 every prime of the band cancels. If T_k ≠ 0, only the primes dividing num(T_k) cancel. For k ≤ K_1 = M^(1/4), |num T_k| ≤ exp(Ck) has at most Ck / ln √M prime factors above √M, each contributing at most ln M, so the accidental cancellation over all k ≤ K_1 is O(K_1²) = O(√M). For k > K_1 the bands lie below p ≤ M / K_1 = M^(3/4), contributing at most M^(3/4) in total. (iii) The prime number theorem θ(y) = y + o(y) gives the band mass θ(M/k) − θ(M/(k+1)) = M / (k(k+1)) + o(M) for each fixed k, and finitely many k suffice. The per-node version is the same count with t = p/N. ∎

Checked values (exact, `rate_multicut`; schedule λ_j = 1/κ_lo, where κ_lo is the grid-256 rational lower bound for log_2(1/ξ_j)). Per digit of precision ρ lies in the stated interval and tends to (1/κ) Σ_(k ∉ Z) 1/(k(k+1)) as the grid is refined: Taylor ρ = 1; CC-01 under the binary-exponent schedule ρ = 1/2; I3 ∈ [0.2261, 0.2263] (κ = log_2(8192/383) = 4.418; the schedule value is 256/1131); I5 ∈ [0.1975, 0.1976] (κ = log_2(16384/491) = 5.060; schedule value 256/1295); K1, K2, K3 exactly 1/4, 1/6, 1/8 (κ = 2 exactly); atanh(1/3) in radix 3 ρ = 1. Here I3 is the dyadic identity 2 = (1 − 3/128)^(−1) (1 − 11/256)^(−9) (1 + 383/8192)^6 of GF-206 and I5 is 2 = (1 − 3/128)^(−10) (1 − 23/2048)^(−9) (1 + 491/16384)^12 (found by the script, product verified exactly). For Taylor, CC-01, I3, I5 and the radix identities Z = ∅, so the whole gain comes from the factor 1/κ (faster geometric convergence at an unchanged index rate 1); only K1–K3 have Z ≠ ∅ (Z = {1}, {1, 2}, {1, 2, 3}).

**Remark.** E-1 is the exact statement behind the observation in GF-206 that substitutions "trade a smaller odd-denominator rate against linearly growing 2-adic depth". It identifies two separate mechanisms: (i) a smaller ξ lowers the rate per digit as 1/κ with no band vanishing, and (ii) vanishing of the low band sums T_1, T_2, … lowers the index rate from 1 to 1/(K+1).

## 3. Theorem E-2: rate–height law

Write s_i = Σ_j a_j x_j^i for the power sums, so T_k − T_(k−1) = (−1)^(k+1) s_k / k.

**E-2(a). Paper proof.** For an identity with n distinct nonzero nodes and nonzero coefficients, T_k = 0 cannot hold for n + 1 consecutive k ≥ 1. Indeed, n + 1 consecutive zeros of T give n consecutive zeros s_(k_0 + 1), …, s_(k_0 + n), and the matrix (x_j^(k_0 + i))_(i = 1..n, j = 1..n) has determinant (∏ x_j)^(k_0) · ∏ x_j · ∏_(j < l) (x_l − x_j) ≠ 0, so a = 0. Hence every window of n + 1 consecutive indices contains a nonvanishing band. Placing a nonvanishing band k_i ≤ i(n+1) in the i-th window and using i(n+1) + 1 ≤ (n+1)(i+1) gives

```math
ρ_index ≥ Σ_(i ≥ 1) 1 / (i(n+1) (i(n+1) + 1)) ≥ 1 / (n+1)².
```

**E-2(b). Paper proof.** Suppose T_1 = … = T_K = 0 (that is, s_1 = … = s_K = 0). Then ln 2 = Σ_(m > K) (−1)^(m+1) s_m / m, and |s_m| ≤ H ξ^m with H = Σ_j |a_j|, so ln 2 ≤ H ξ^(K+1) / ((K+1)(1 − ξ)), i.e.

```math
H ≥ (K + 1)(1 − ξ) ln 2 · ξ^(−(K+1)).
```

The bound also holds for K = 0 (no vanishing power sum), where it reads H ≥ ln 2 (1 − ξ)/ξ: a rate 1/κ per digit costs height at least of order 2^κ. For I3, ξ = 383/8192 gives the bound 14.1 against the actual H = 16. Killing K bands forces the ℓ¹ coefficient height to grow at least exponentially in K, at fixed ξ. The checked heights are H = 61 (K = 1), 1125.6 (K = 2) and 16205.4 (K = 3), all above the bound.

**E-2(c). Finite certificate.** For each of I3, I5, K1, K2, K3, CC-01 the script verifies T_k > 0 for k ≥ K_0, that the zeros of T lie below K_0, that the longest run of vanishing bands is at most n, and the rate inequality ρ ≥ λ/(n+1)².

**Interpretation.** The odd rate falls like 1/(K+1) while the height and depth grow geometrically. This is the quantitative form of the trade-off already noted in GF-60 (fixed unrounded kernels push the combined clearing rate toward 0 only at integer-kernel height cost) and GF-206.

## 4. Theorem E-3: moment-cancelling S-unit identities (K = 1, 2, 3)

**Construction. Paper proof.** Fix the prime set S = {2, 3}. Take n = |S| + 1 + K nodes y_j = 1 + x_j = 3^(b_j) / 2^(a_j) with |x_j| ≤ 1/4. Solve exactly (over ℚ) the linear system in the a_j: the 2-adic valuation equation Σ a_j v_2(y_j) = 1, the 3-adic equation Σ a_j v_3(y_j) = 0, and the K moment equations s_i = Σ a_j x_j^i = 0 for i = 1, …, K. When the system is nonsingular with all a_j ≠ 0, unique factorisation gives ∏ y_j^(a_j) = 2, so ln 2 = Σ a_j ln y_j, and E-1 applies with Z ⊇ {1, …, K}. If additionally s_(K+1) ≠ 0 then T_(K+1) ≠ 0, and then Z = {1, …, K} exactly (given the tail bound), so the rate is exactly 1/(K+1) per index.

**Certified instances. Finite certificate.** The script runs an exhaustive search over all subsets of the 21 candidate nodes with |x| ≤ 1/4 and exponents up to 44, reports the lowest ℓ^∞-height solution for each K, verifies the product identity by exact unique-factorisation (sum of coefficient × valuation per prime) and verifies s_1, …, s_K = 0 and s_(K+1) ≠ 0 with exact fractions.

| K | nodes x_j | coefficients a_j | identities found | exact rate per index | exact rate per digit of precision (ξ = 1/4) |
|---|---|---|---|---|---|
| 1 | 1/8, −5/32, −1/4 | −19, 20, −22 | 1318 | 1/2 | 1/4 |
| 2 | −13/256, 1/8, −5/32, −1/4 | −25856/85, 8081/85, 43716/85, −3606/17 | 5980 | 1/3 | 1/6 |
| 3 | −13/256, 139/2048, 1/8, −5/32, −1/4 | −75860833024/12229035, 8534228992/2445807, −427250731/239785, 3500788268/940695, −63307782/62713 | 20348 | 1/4 | 1/8 |

The K = 1 identity in integer form is

```math
ln 2 = −22 ln(3/4) − 19 ln(9/8) + 20 ln(27/32).
```

Check: the 2-adic valuations of 3/4, 9/8, 27/32 are −2, −3, −5, giving (−22)(−2) + (−19)(−3) + 20(−5) = 44 + 57 − 100 = 1, and the 3-adic valuations 1, 2, 3 give −22 − 38 + 60 = 0, so the product is 2 by unique factorisation.

Per-index rates are 1 − Σ_(k ≤ K) 1/(k(k+1)) = 1/(K+1); because ξ = 1/4 gives two binary digits per index, the rate per digit is 1/(2(K+1)).

**Measured frontiers (exact finite measurements at the stated cutoffs; radix 2, target precision N = 128).** ν_nats = ln q / P in nats per bit of precision. Columns: P, e − P, bits(A)/P.

| representation | schedule | P | e − P | ln q / P | bits(A)/P |
|---|---|---|---|---|---|
| Taylor (class R baseline) | prefix | 135 | 0 | 0.908 | 2.30 |
| CC-01 | binary-exponent | 133 | 0 | 0.437 | 1.63 |
| I3 | common index | 135 | 241 | 0.148 | 2.99 |
| I5 | common index | 137 | 226 | 0.141 | 2.84 |
| K1 | common index | 133 | 191 | 0.198 | 2.71 |
| K1 | per-node | 140 | 102 | 0.336 | 2.21 |
| K2 | common index | 129 | 383 | 0.150 | 4.17 |
| K2 | per-node | 128 | 114 | 0.460 | 2.55 |
| K3 | common index | 127 | 571 | 0.136 | 5.68 |
| K3 | per-node | 125 | 221 | 0.493 | 3.47 |
| atanh(1/3) in radix 2 | prefix | 146 | −146 | 1.186 | 1.71 |
| Machin 26/4801/8749 | prefix | 127 | −103 | 3.596 | 5.37 |

At N = 256 the Taylor row is ln q / P = 0.926, CC-01 0.464, I3 0.162 (e − P = 490), I5 0.159, K1 common 0.222 and per-node 0.349, K2 common 0.166 (e − P = 766) and per-node 0.467, with the asymptotic ρ values of E-1 as limits (Taylor → 1, CC-01 → 1/2, K1 → 1/4 at the common cutoff, and so on). Small-cutoff values exceed the limits because of the o(M) terms in the proof of E-1.

**Comparison with GF-60, GF-72, GF-182.**

- GF-72's floor 0.193911 is a floor for the unshifted chronological class (class R). Our common-cutoff rates 0.1667 (K2) and 0.125 (K3) are below that number. This is not a contradiction: the K identities leave the class (BA-80 does not apply) and pay in depth (e − P = 383 and 571 bits at N = 128, i.e. 3.0 P and 4.5 P) and in numerator width.
- The per-node ("binary-exponent") schedules give the best total height among the K-identity rows (K1: 2.21 P, below Taylor's 2.30 P) but their odd rate (0.336 to 0.493 nats per bit) is not below the GF-72 floor; the same trade-off holds for every row.
- GF-60's polynomial-kernel clearing rates (0.4609, 0.3932, < 0.174) count odd and 2-adic cost together. The rows above show the same pattern at fixed identity height: the odd cost can be pushed far below Taylor's, the combined cost (bits(A)/P) cannot.
- GF-182's ceilings (0.210080 nats; (0.068442, 0.169415)) concern disagreement entropy between orbits, not denominators. None of the identities here enters them; no ceiling is changed.

**What E-3 does not give.** It gives no new irrationality exponent and does not improve μ(ln 2); the heights above are far from competitive with Padé/continued-fraction approximants (the Euler–Gauss convergents in §5 have bits(A) ≈ 0.71 P). The identities are frontier-changing in the odd-denominator sense and nothing more.

**Existence for general K.** The same construction applies to any node set for which the (|S| + 1 + K)-square system is nonsingular with all solutions nonzero; nonsingularity was observed for K = 1, 2, 3 but is **Open** for general K (a Laplace expansion along the two valuation rows gives det = Σ_(j<l) ± (v_2(y_j) v_3(y_l) − v_2(y_l) v_3(y_j)) · (∏ x_r) Δ(x_r)_(r ≠ j, l), which could in principle cancel for special node sets; no generic argument is available because the nodes lie on a discrete set of S-units). E-2 shows that for every K the height must grow at least like (K+1) ln 2 (1−ξ) ξ^(−(K+1)).

## 5. Class-R certification and other transformation families

| family | classification | frontier outcome | label |
|---|---|---|---|
| Möbius rewriting (G-04) and Fermat product Σ_j ln(1 + 2^(−2^j)) (G-15) | class R, chronological prefixes equal to Taylor prefixes (checked N = 30, 60, 90) | unchanged (BA-80) | Finite certificate |
| Euler–Gauss continued-fraction convergents of ln 2 | not chronological prefixes of any series at 1/2 (class S in effect: a different sequence of rationals) | k = 20: P = 50, ln q / P = 0.374, bits(A)/P = 0.58; k = 40: P = 101, 0.459, 0.68; k = 80: P = 203, 0.488, 0.71; k = 160: P = 406, 0.491, 0.71 | Finite certificate |
| class-S substitutions (I3, I5, K1–K3) | value-level coincidences between logarithms | §4 | Finite certificate + E-1 |
| atanh(1/3) in radix 2 | different series (nodes 1/3), same value | ln q / P = 1.186 (N = 128), 1.245 (N = 256): higher than Taylor because 3^M enters the odd denominator | Finite certificate |
| Machin-type identity 26/4801/8749 | prime nodes 4801, 8749 | ln q / P = 3.6 to 3.7, worse | Finite certificate |
| native radix searches b = 3, 5, 10 | plain identities | §8 | Finite certificate |

The continued-fraction row is the best total height among all rows (bits(A)/P ≈ 0.71) with odd rate ≈ 0.49 nats per bit; it is a Diophantine object (a sequence of best approximants), not a re-expansion of the series, and says nothing about the binary orbit's digit structure. No integral-kernel or hypergeometric re-expansion tried in this note gives a different odd rate than the substitution identities of §4: any such expansion is a series Σ_k w(k) / (k b^k)-type whose bands are controlled by the same E-1 mechanism, so by E-1 its exact rate is determined by the vanishing set of its own band sums. The only positive-measure frontier change I could certify comes from vanishing bands.

## 6. Template compatibility (the key table)

Templates: **LS-01** (X = Σ_(m ∈ M(P)) 1/(m^s b^m), finite prime set P, normal iff some p ∈ P is coprime to b), **ST-01** (P(α_(b,p^e)) normal for every nonconstant rational polynomial P and odd p ∤ b), **CC-37** (retain binary-log indices whose cofactor, after removing all powers of primes in a fixed finite set containing 3, is at most a fixed width; the real number is binary normal and the shifted prefix denominator keeps the full 3-power), **CR-01** (F = Σ a_m T_m normal iff Φ_d ∤ P_u, with T_m = Σ_(j ≥ 0) 1/(m p^j b^(m p^j))).

| representation of ln 2 | LS-01 | ST-01 | CC-37 | CR-01 |
|---|---|---|---|---|
| Taylor series, indices k = m 3^j (CR-07 decomposition ln 2 = Σ_(3∤m) T_m) | no: support is all of ℕ, not P-smooth | only the single ray m = 1 | fixed-width heads F_K are exactly the CC-37 object | **yes** for every finite head F_K and every finite block (Theorem F-1, §7) |
| CC-01 (rate 1/2) | no | no | no (weights depend on the residue of k mod 6) | **no**: weights 2·[2 \| k] + 3(−1)^(k/3+1)·[3 \| k] are periodic, not constant on rays, so Σ a_m T_m is the wrong shape |
| I3, I5, K1, K2, K3 (numerators 3, 11, 383, 13, 139, 5, ... ≠ ±1) | no | no | no | **no**: the term c^k x-power makes the ray weight c^(m p^j), not 1 |
| atanh(3/5) in radix 5 | no | no | no | no (numerator 3^m) |
| atanh(1/3) = ½ ln 2 in radix 3, ln 2 = 2 Σ_(m odd) 1/(m 3^m) | no | no | analogue holds for P = {5}, width K | **yes**, with b = 3, p = 5: ln 2 = 2 Σ_(m odd, 5∤m) T_m^(3,5) (Theorem F-1 and §8) |
| Euler–Gauss convergents | not a series of this type | no | no | no |

**Obstruction (E-4). Paper proof for the template half; CC-02 (Lean+paper) for the rate half.** For integer coefficients on {ln(1 − 2^(−k))}, CC-02 gives rate ≥ 1/2 whenever finitely many Y_v vanish, with equality iff a_1 = 0. The only identities with rate < 1/2 produced here have a node with numerator ≠ ±1 (−5/32, −13/256, 139/2048, or the I3/I5 nodes), or rational coefficients. A node x = c/b^e with |c| ≠ 1 contributes the ray weight c^(m p^j), which is not of the form a_m/(m p^j) required by CR-01 and cannot be absorbed into P_u. So within the four templates the frontier gain beyond 1/2 is unavailable. This pins the central gap: *a frontier-changing representation compatible with a fixed-prime template is the open problem; I found neither one nor a theorem excluding it.*

## 7. Protected-prime regrouping and Theorem F-1 (Track F2)

Let b ≥ 2, let p be an odd prime with p ∤ b, d = ord_p(b), and let T_m, P_u be as in CR-01.

**Theorem F-1 (q-adic unique minimum). Paper proof; input: CR-01 (Kernel-verified).** Let M be a finite set of positive integers with rational coefficients a_m ≠ 0. Suppose there is a prime q ≠ p such that the minimum of v_q(a_m / m) over m ∈ M is attained at exactly one index m*. Then F = Σ_(m ∈ M) a_m T_m is normal in base b.

*Proof.* Let ζ be a primitive d-th root of unity. Fix u with S ≤ u < pS. The coefficient of X^m in P_u is a_m / (m p^(j_m(u))). Since q ≠ p, its q-adic valuation is v_q(a_m / m), independent of u and unique-minimal at m*. Let 𝔮 be a prime of ℤ[ζ] above q and localise at 𝔮, where every prime other than q is a unit. Divide P_u by q^(v*), v* = v_q(a_(m*)/m*). Then P_u / q^(v*) has coefficients in the localisation, with the coefficient of X^(m*) a unit and all others in 𝔮. Evaluated at ζ it is congruent to c ζ^(m*) (mod 𝔮) with c a unit, and ζ is a unit modulo 𝔮 (ζ^d = 1). So P_u(ζ) ≢ 0 (mod 𝔮) and hence P_u(ζ) ≠ 0. As P_u has rational coefficients, Φ_d ∤ P_u for every u. CR-01 then gives normality. ∎

No condition relates q to d or to b. For q = 2 this is the valuation argument of GF-199 (kernel-verified there for the CR-07 blocks); F-1 shows it works for every prime other than p, which is new.

**Corollaries (all with a_m = 1 and p ∤ m).**

1. *Bertrand blocks.* If (K, K′] contains a prime q ≠ p with 2q > K′ then F_(K′) − F_K is normal (q is the only multiple of q in the block, so v_q(1/m) is uniquely minimal at m = q). By Bertrand's postulate and the two-primes version for K′ ≥ 11, this covers every pair with K ≤ K′/2; hence every schedule with K_j ≥ 2K_(j−1) has all pairwise block differences normal. External input: Bertrand's postulate.
2. *Prime cutoffs.* For primes p ≠ q_i < q_j the block (q_i, q_j] contains q_j as its only multiple of q_j (p = 3, checked for the 60 primes q >= 5 and all 1770 pairs). So all differences F_(q_j) − F_(q_i) are normal.
3. *Ordered heads.* F_K^(p) = Σ_(m ≤ K, p∤m) T_m^(p) is normal in base b for every K ≥ 1, every odd p, every b coprime to p: the largest power of two 2^r ≤ K is the unique index of maximal 2-adic valuation (2^(r+1) > K and 3·2^r > K) and 2^r is not divisible by p. This holds for q = 2 even when b is even. Checked exactly via the full CR-01 cyclotomic test for p = 3 (K ≤ 60), 5 (K ≤ 40), 7 (K ≤ 32), 11 and 13 (K ≤ 24); every cell is nonresonant.
4. *Nonuniform witnesses.* For the CR-07 blocks (b = 2, p = 3), the 2-adic unique-maximum test of GF-199 is silent on 1049 of the 19,199 blocks (K, K′] with K′ ≤ 240 and 3 ∤ K′ (a block with 3 | K′ has the same index set as the block ending at K′ − 1); in each of those a prime q ∉ {2, 3} gives a unique minimum (script: 0 blocks without a witness). In the gap regime (blocks (K, K′] with no prime inside, i.e. p_0(K′) ≤ K < K′, 9 ≤ K′ ≤ 5000) all 16,272 blocks have a prime witness (Finite certificate; blocks with 3 ∤ K′). The exact CR-01 cyclotomic test agrees on all scanned blocks: (b, p) = (2, 3) 2461 blocks with K′ ≤ 70, (2, 5) 811 blocks with K′ ≤ 40, (2, 7) 660 blocks with K′ ≤ 36, (4, 3) 653 blocks with K′ ≤ 36, ternary (3, 5) with a_m = 2 on odd m 994 blocks with K′ ≤ 45; all have prime-q witnesses and, via the exact CR-01 test, zero resonant cells.
5. *Sharpness data.* The CR-06 non-example T_20 + T_28 + T_35 has resonant cells u = 84, …, 104 (21 of 70) and no prime-q witness, consistent with F-1 (the criterion is sufficient; necessity is not claimed).

**Protected-prime regrouping (GF-204).** Retaining the prime p = 3 and cancelling all competing primes is, for the binary Taylor series, precisely the grouping by rays k = m 3^j, 3 ∤ m: ln 2 = Σ_(3∤m) T_m (CR-07, SY-09). The selective-CRT retention of GF-204 (S = {3}) keeps the full 3-power in every cutoff (CC-37) and costs O(log N) bits (BA-81). Theorem F-1 says that this decomposition is *as normal as it can be at the finite level*: every ordered head and every Bertrand or prime-cutoff block is binary normal. The sharp obstruction is a transfer one, not a finite one:

**Proposition F-2 (moving-cutoff equivalence). Paper proof; Lean-supported inequality (GF-200).** Let F_N = Σ_(m ≤ N, 3∤m) T_m. Then ln 2 − F_N = Σ_(m > N, 3∤m) T_m is positive and below 2^(1−N) / (N + 1). By the GF-200 bound τ_N(r) ≤ (b^(m−1) − 1)|r| + (N − m)/N with m = N − ⌈log₂ N⌉ − 1, |D_N(ln 2) − D_N(F_N)| ≤ (⌈log₂ N⌉ + 2)/N → 0. Hence *ln 2 is normal in base 2 iff D_N(F_N) → 0*: transferring the template at moving cutoff K = N is equivalent to the unknown normality of ln 2.

So protected-prime regrouping cannot be used to bypass the problem; it reorganises it into a statement about the full-ray heads. The uniform-in-K cancellation (CC-37 scope: "uniform cancellation as the width grows with the cutoff remains open") is exactly what the equivalence says is needed. For cutoffs K < N (fixed ratio), the tail ln 2 − F_K has no nonzero template and by BA-83 only a single tail from any family of γ-separated heads can have Δ < γ/2.

**Rate partition for ray heads. Paper proof (upper bound), Finite certificate (table).** The reduced odd denominator of the head head(K, N) = Σ_(m ≤ K, 3∤m) Σ_(j : m 3^j ≤ N) 2^(−m 3^j) / (m 3^j) divides lcm(m ≤ K, 3∤m) · 3^J with J = ⌊log_3 N⌋, so ln den_odd(head) ≤ ψ(K) + J ln 3 = K + O(log N). The tail (Taylor prefix minus head) contains every prime p ∈ (max(K, N/2), N] as a unique pole (index p itself), so its odd rate is at least 1 − max(K/N, 1/2). Measured at N = 120 (bits of the odd denominator): head 12, 22, 49, 80, 124, 164 for K = 10, 20, 40, 60, 90, 120; tail 159, 159, 158, 158, 93, 1; Taylor prefix 164. Heads absorb at most K nats and the tail keeps essentially the full Taylor odd denominator until K approaches N/2. This is BA-81 restated for ray heads: no choice of cutoff K puts the rate budget on the head side.

## 8. Non-nested normal heads (Track F3) and native radices (Tracks F4, F5)

### 8.1 Non-nested heads

BA-83 and GF-199/GF-207 exclude *nested* heads F_K of one series (ordered partial sums). Genuinely different heads available from §7:

- *Different protected primes.* F_K^(3) and F_(K′)^(5) are heads of ln 2 built from different ray decompositions (k = m 3^j versus k = m 5^j); neither is a translate of the other.
- *Non-initial index sets.* y_A = Σ_(m ∈ A) T_m for sets A of F-1 type (for example A with a unique maximal q-adic valuation).

**Proposition F-3 (cluster redundancy). Paper proof; Lean-supported for the packing step (GF-199).** Let x = y_i + z_i for i in a finite set I, and let Δ be the asymptotic discrepancy pseudometric used in GF-199 (symmetric, subadditive, Δ(0) = 0). Then Δ(z_i) ≤ Δ(z_j) + Δ(y_i − y_j). Consequently, for every threshold γ the heads split into single-linkage clusters at scale γ with: (a) between two clusters Δ(y_i − y_j) ≥ γ, so at most one cluster contains a tail with Δ(z) < γ/2; (b) within a cluster all tails differ by less than (|I| − 1) γ from each other, so a small-cost difference between heads makes them redundant: the second head carries no information the first does not already carry up to (|I| − 1)γ.

*Proof.* z_i − z_j = y_j − y_i and Δ is subadditive and symmetric. (a) is the BA-83 packing statement; (b) is the chain triangle inequality. ∎

Consequence for ln 2: a family of non-nested heads can neither yield two tails below γ/2 across separated heads (a) nor multiply the budget within a cluster (b). To obtain a tail of dimension below 1/2 for ln 2 one needs a *single* head family whose consecutive differences are asymptotically small in Δ *and* whose tail is small, which is the moving-cutoff equivalence of F-2. Cross-prime head differences, such as F_K^(3) − F_(K′)^(5), involve two template primes and are outside CR-01; their normality is **Open**.

**Alternation lemma. Paper proof.** Let M contain no two indices m, m′ with m′ = m p^i, i ≥ 1 (in particular p ∤ m for all m ∈ M), and a_m ≠ 0. When u increases to u + 1 = m* p^(j*) with m* ∈ M, j* ≥ 1, exactly one coefficient of P_u changes, namely that of X^(m*), from c = a_(m*) / (m* p^(j*−1)) to c/p, so P_(u+1) = P_u − (1 − 1/p) c X^(m*). If P_u(ζ) = P_(u+1)(ζ) = 0 then (1 − 1/p) c ζ^(m*) = 0, impossible. So resonance never occurs at two consecutive jump cells. The script checks 48 random rational combinations (no jump with resonance on both sides). *Use:* any resonance of a block at a cell forces the adjacent jump cells to be nonresonant, which is why a finite resonance set is always sparse.

### 8.2 Native ternary and other radices

**Native ternary ln 2. Paper proof (F-1), Finite certificate (994 blocks).** Since ln 2 = 2 atanh(1/3) = 2 Σ_(m odd) 1/(m 3^m), take b = 3 and the odd prime p = 5 (d = ord_5(3) = 4). Index k = m 5^j is odd iff m is odd, so

```math
ln 2 = 2 Σ_(m odd, 5∤m) T_m^(3,5),   T_m^(3,5) = Σ_(j ≥ 0) 1/(m 5^j 3^(m 5^j)).
```

The ordered heads 2 Σ_(m ≤ K, m odd, 5∤m) T_m are normal in base 3 for every K (F-1 with q = 3: 3^r, the largest power of three ≤ K, is odd, prime to 5, and the unique index of maximal 3-adic valuation, since 3^(r+1) > K). Along K = 3^j every block (3^i, 3^j] has the unique maximum 3^j, so the BA-83 packing argument applies verbatim in base 3: at most one tail 2 Σ_(m > 3^j, ...) T_m can have Δ below 1/2. Checked exactly with the CR-01 test in base 3: p = 5 (K ≤ 40), 7 (K ≤ 30), 11 (K ≤ 24), all nonresonant. The base-3 packing instance is not separately Lean-verified (the abstract packing lemmas are, in GF-199).

**Frontiers in native radices (exact measurements).**

| representation | radix | digits of precision per index (κ) | exact ρ per digit of precision | measured ln q / P (nats per digit) | e − P |
|---|---|---|---|---|---|
| Taylor (binary) | 2 | 1 | 1 | 0.908 (N = 128), 0.926 (N = 256) → 1 | 0 |
| atanh(1/3) native | 3 | 1 | 1 | 0.792 (P_3 = 70), 0.879 (P_3 = 134) → 1 | −7, −4 (essentially no 3-power depth) |
| atanh(3/5) native | 5 | 0.317 | 3.160 | 1.73, 2.36 → 3.16 | 19, 41 |
| height-1 identities with ξ = 1/3 (b = 3) | 3 | 1 | 1 | exact rate only | |
| height-1 identities with ξ = 9/25 and 44/125 (b = 5) | 5 | 0.63 to 0.65 | 1.580 and 1.542 | | |
| height-3 identity with ξ = 1/10 (b = 10) | 10 | 1 | 1 | exact rate only | |

By E-1, with Z = ∅ in every case, the odd rate per index is 1 at ξ = 1/b. The *normalised* invariant ν = ρ / (κ ln b) is therefore 1/ln 2 = 1.443 for binary Taylor, 1/ln 3 = 0.910 for native ternary, and 1/ln 10 = 0.434 for the radix-10 identities with ξ = 1/10 (for example 3 ln(1 + 1/80) − 2 ln(1 − 739/10000) + 2 ln(1 + 61/625) − 3 ln(1 − 1/10) = ln 2, verified exactly). Reading a representation in the radix of observation lowers ν by a factor ln b but is a change of observer: it carries no information about the *binary* orbit unless a transfer between radices is proved, and none is known for ln 2 (cf. the radix-3 ray normality above, which is a statement about ternary digits only).

**Structure of odd-index series.** In the ternary series the prime 2 never occurs as a pole (all indices m are odd), and rays m·2^j leave the odd support entirely; the prime 2 is invisible to any CR-01 decomposition of the odd series. Protected-prime regrouping therefore has only odd prime choices for p, and the natural protected prime in radix 3 is 3 (a b-prime), whose 3-adic structure is what F-1 exploits (q = 3) for the heads. In radix 2 the dual statement is that q = 2 is the available witness for every ordered head.

**New actual-orbit consequences (all finite-level, no normality of ln 2).**

1. Every ordered ray head of ln 2 is normal in base b = 2 for every odd p (not only p = 3), and every doubling or prime-cutoff block is normal; in base 3, the native odd-index heads are normal for p = 5, 7, 11 (finite check) and for p = 5 by F-1 in general.
2. A frontier-changing identity (K = 1, 2, 3) shows that finite approximants of the binary orbit exist with odd denominator rate 1/4, 1/6, 1/8 per digit but at depth e − P ≈ 3P to 4.5P; they do not enter any fixed-prime template.
3. The native ternary series replaces the 1/ln 2 invariant by 1/ln 3 without a depth cost (e − P ≈ 0).

## 9. Weakest remaining gaps

1. **Blocks inside prime gaps for general K′ (Open).** F-1 covers every block containing a prime q ≠ p with 2q > K′ (Bertrand), hence all K ≤ K′/2 and all prime-cutoff blocks. The uncovered regime is K ≥ p_0(K′), i.e. blocks without a prime. A Sylvester–Schur argument (a block of L ≤ K consecutive integers above K has an element with a prime factor q > L, and q divides only that element) gives a witness unless that element is divisible by p; the unconditional statement needs a Sylvester–Schur theorem for products of integers coprime to p (a *p-avoiding Sylvester–Schur theorem*). Finite certificate only: all 16,272 gap-regime blocks with K′ ≤ 5000 have a witness.
2. **Cross-prime head differences (Open).** Normality of F_K^(3) − F_(K′)^(5), or any combination of rays for two different protected primes, is outside CR-01.
3. **Existence of K-cancelling identities for general K (Open)**, and the *template compatibility* of any frontier-changing identity (open; §6). The exact rates 1/(2(K+1)) were certified for K = 1, 2, 3 only.
4. **Uniformity as the width grows with the cutoff (Open; CC-37 scope).** F-2 shows this is equivalent to normality of ln 2.
5. **Periodic-weight series such as CC-01** are not accepted by CR-01 as stated. A generalisation of CR-01 to eventually periodic coefficient weights would bring CC-01 (rate 1/2) into the template family; I did not prove it.

## 10. What the evidence shows and does not show

- Proven here (Paper proof): E-1, E-2, F-1, F-2, F-3, the alternation lemma, the rate-partition upper bound. Proven with a finite certificate: the identities of §4, the exact rates, the measured tables, the block witness scans.
- Not shown: any new normality or nonnormality of ln 2 itself; any change in μ(ln 2); any improvement of a benchmark status (none is claimed); template compatibility of a frontier-changing identity.
- Finite digit and denominator statistics in the tables are exact finite measurements at the stated cutoffs and are not used as evidence for any asymptotic statement; asymptotics are cited only where E-1 or E-2 proves them.
- Cross-model review is not independent human peer review.

## 11. Reproduction

```
python -B scripts/phase39_frontier_escape_sonnet.py
```

Pure standard library (`fractions`, `math.gcd`, `itertools`, `ast`). Sections A to O correspond to: AST zero-float audit (A); exact product identities (B); S-unit search for K = 1, 2, 3 (C); band-residue lemma and rates (D, E); rate–height law (F); scaled frontier table (G); class-R and continued-fraction rows (H); native radix searches (I); F-1 witnesses and CR-01 exact cyclotomic test (J, K, L); rate partition (M); alternation lemma (N); summary (O). The script prints "all checks passed" and exits 0 (10,142 checks, about 25 s on the Windows host; no Lean, LaTeX or Linux build is involved, so Hail was not used).

## 12. Handoff

- Do not add K-identities to any registry result as a normality or exponent advance. The defensible registry statement is E-1 plus the K = 1, 2, 3 certificates with the explicit depth and height costs and the template mismatch of E-4.
- F-1 is a candidate registry result (a q-adic strengthening of GF-199's unique-valuation theorem); it depends on CR-01 only, and corollaries 1 to 3 are unconditional.
- BA-80 and BA-81 remain intact for class-R rewrites and regroupings; the K-identities are class-S and are not counterexamples to either barrier.
