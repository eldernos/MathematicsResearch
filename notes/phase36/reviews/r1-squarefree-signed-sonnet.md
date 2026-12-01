# R1 adversarial review of `W1-CD-Sol`: squarefree arrivals and signed Lambert borrows

Phase 36 Wave II, cross-provider proof reconstruction R1. Reviewer: Claude Sonnet 5.5 (high). Reviewed objects: [w1-squarefree-signed-sol.md](../w1-squarefree-signed-sol.md) and [phase36_squarefree_signed_sol.py](../../../scripts/phase36_squarefree_signed_sol.py) at the branch head `9b5617d`. Inherited lemmas read in full, not from summaries: [many-source.md](../../phase34/many-source.md), [squarefree-word-groups.md](../../phase34/squarefree-word-groups.md), [marked-lambert.md](../../phase34/marked-lambert.md), [lambert-aggregation.md](../../phase35/lambert-aggregation.md). Registry entries GF-36, GF-44, GF-132, GF-134, GF-135 and GF-145 were checked for conflicts. This is a cross-model review. It is not independent human peer review, and it does not change any evidence label.

## 1. Verdict

**No Critical finding.** I reconstructed every step of Sections 1 to 5 from the inherited statements. I found no step that fails, no circular dependency in the order of limits, and no hidden error term in the α > 1/2 exponent budget. All three numerical constants in the sign decision check out exactly. The headline results survive the reconstruction:

- the signed one-frequency limit lim_k limsup_N sup_H |f₁(E₊(2^k);N,H) − 1/3| = 0 for 1/2 < α ≤ 1;
- the vanishing-carry theorem k·(mean carry) → 0;
- the exponential gap law e^{−a} − e^{−b} for E*(2^k);
- the E*(2) carry-seam characterization;
- the narrower decomposition Z = P − M together with C_o < 6/5.

The proof is nevertheless compressed. Its logic is correct only if a specific parameter-selection order is respected, and that order is nowhere written down. I list **5 Moderate** findings (gaps in exposition or quantifiers that a referee will ask to see closed, none a break) and **6 Minor** findings (wording, scope, typography). Section 7 gives exact repair text. The script passes. Section 6 records an independent Monte Carlo check, which is heuristic evidence only.

Evidence status I recommend recording: `Paper proof`, with inputs GF-136, the Phase 34 incidence machinery, Phase 35 Sections 1 and 2, and elementary CRT/Mertens estimates only. No published analytic input is used for the large-stretch part, which is good for independent verification. Cross-model review stays a review, not a kernel or human check.

## 2. Reconstruction ledger

### Section 5, sign decision at cut j (the flagged exact-factor question)

Setup. The first signed bit in physical order right of cut j sits at column q = j + h. The first packet is the whole coefficient of that source, with sign σ. In units where the cut is at 0, the packet equals σ·s·2^{−h} with s ∈ [1,2). Everything else is the signed sum over other packets of bits at columns > q + a − 1, because the clean-slab events (Section 5) remove all other bits in (j, q+a−1].

1. **Exact power of 2.** Let i = q + a − 1 and let U_i be the nonnegative geometric tail of the *absolute* bits at cut i. Then the remaining tail has magnitude at most 2^{−(i−j)}·U_i = 2^{−(h+a−1)}·U_i. Rejecting U_i ≥ 2^{a−2} gives, strictly, |rest| < 2^{−(h+a−1)}·2^{a−2} = **2^{−h−1}**. The note's factor is exactly right. Counting first-packet bits beyond column i inside U_i only overcounts, so it is conservative.
2. **Net tail.** For σ = +1 the tail T lies in (2^{−h} − 2^{−h−1}, 2^{1−h} + 2^{−h−1}) = (2^{−h−1}, 5·2^{−h−1}). For σ = −1 it is the mirror interval. The rejection of h < a gives h ≥ a ≥ 4, so |T| < 5/32 < 1/2. The proof in fact needs only h ≥ 3 (5/16 < 1/2); h = 2 would fail (5/8). So a ≥ 4 has slack.
3. **Digit.** For σ = +1, T ∈ (0,1/2) so the next digit is 0. For σ = −1, {T} = 1 + T ∈ (27/32, 1) ⊂ (1/2, 1), so the next digit is 1. Head bits at columns ≤ j give integers at scale 2^j, so they do not disturb the fractional part. The negative case you asked about (first packet in (−2^{1−h}, −2^{−h}], tail +2^{−h−1}) gives net tail in (−5·2^{−h−1}, −2^{−h−1}) and first digit 1. This is correct.
4. **Why the clean-slab events suffice.**
   - A packet with point left of j − B and span ≤ B has its last bit at a column < j.
   - A packet with a point in [j−B, j] is excluded by the "point in the preceding B columns" test.
   - Wide packets are excluded by "any bit of a span > B packet anywhere in the slab".
   - So the first bit right of j is the top bit of a source whose packet lies wholly right of j.
5. **Limit.** The digit equals 1 exactly when the first point's sign is negative. Its limiting probability is (1 − e^{−3R/4})/3. This follows from marked intensities 1/2 (odd n) and 1/4 (4 | n; n ≡ 2 mod 4 is the zero coefficient (1−e)τ(m) at e = 1), giving sign ratio (1/4)/(3/4) = 1/3. The coefficients (1−e)τ(m) are right: n = 2^e m gives (e+1)τ(m) − 2eτ(m) = (1−e)τ(m).
6. **Heuristic check.** The geometric picture is a comb of isolated packets. A negative packet makes every column since the previous point a 1 (the borrow chain), and a positive packet leaves 0s. So f₁ is the fraction of columns whose next point is negative, which is 1/3. The deterministic comb regime k ≫ √(log log N) gives 1/4 instead. The proof correctly requires N → ∞ first.

### Section 5, order of limits

The iterated bound is

limsup_k limsup_N sup_H |f₁ − 1/3| ≤ e^{−3R/4}/3 + e^{−3(R−ε)/4} + 3ε/4 + O(Rε) + O_s(R·2^{−(s−1)B}).

The k-dependent pieces are R·2^{−a} with a = ⌊εk⌋, B/k, and the transport and rounding errors; all tend to 0 as k → ∞ with R, B, ε fixed. The k-independent pieces are removed in the order **R large, then B large (at fixed R), then ε small (at fixed R, B)**. The wide-packet term O_s(R·2^{−(s−1)B}) has constants independent of k, as the note states. The parameters P₀, cap, β, A, m₀, r never depend on k, only on (R, B, ε). So I found **no circular dependency and no invalid interchange**. Nothing in the proof has to be taken with N and k tied together. The prefix version needs a separate remark (Moderate M5) but follows by peeling.

### Section 4, exponent budget (every error term)

Notation: x = N/k, z = x^β, interval length Y = H/k ≥ x^α (up to k-powers). I checked each term independently. Constants may depend on k, which is fixed while N → ∞.

| Term | Size | Condition |
|---|---|---|
| Strip exterior, second moment of U(n) − μ | O(A^{−2}) + O(z²/Y) | 2β < α |
| Product cutoff x^{d/r} | O_r(β/d) + O(z log z/Y) | β ≪ d/r |
| Gaussian local atom | (1+o(1)), uniform on strip | none |
| Shared small primes p ∣ n_a − n_b | covariance o(L); third moment O_s(L); Fourier uses only primes > 2·diam, 2s | see below |
| Bonferroni gaps in band i | e^{O_r(1)}·O_r(1)^{m₀+2i}/(m₀+2i)! | m₀ large, independent of β, N |
| Test modulus | product of band tests ≤ z^{Σ(m₀+2i)2^{−i}} = z^{2m₀+4} | verified: Σ2^{−i} = 2, Σ i·2^{−i} = 2 |
| CRT endpoint error | x^{d+(2m₀+4)β+o(1)}/Y | power saving iff d + (2m₀+4)β < α |
| Large prime squares (divisor streams only) | O(H/(kP₀) + √x) | needs √x ≪ Y, i.e. α > 1/2 |
| Divisor moment Σ V(n)^s | ≪ M₀ + x^σ for 1/2 < σ < α | α > 1/2 |
| Transport displacement | O(B₀R/(εk)) + excluded fraction | k ≥ k₀(η) |
| Riemann sum, distinct sites | o(1) | none |
| Endpoint rounding of λ | → 0 as k → ∞ | k → ∞ |

Findings from the table:

- **z²/(H/k) hides nothing.** It is x^{2β−α}·k^{O(1)}, and β is chosen below α/(2(2m₀+4)+…), so it is a power saving for every α > 0.
- **The note's bound "d + (2m₀+4)β < α/2" is conservative.** The true requirement is < α, since each class carries one O(1) endpoint error and the main term is of size L^{−s/2}. So α > 1/2 is safe here.
- **α > 1/2 enters only through the divisor streams.** The cause is the square exclusion term √x and the Euler-product bound for h_s = V^s * μ.
  - h_s is supported on integers with squarefull odd part, because h_s(p) = V^s(p) − 1 = 0 at odd p.
  - So Σ_{d ≤ 2x} h_s(d) ≪ x^σ for every σ > 1/2.
  - The convolution identity Σ_{n∈I} V(n)^s = Σ_d h_s(d)·#{n ∈ I : d | n} ≤ Σ_d h_s(d)(M₀/d + 1) is correct.
  - The factor at 2 (the extra (e+1)) converges, since h_s(2^a) ≈ a^{s−1}.
  - Hence Σ_{n∈I} V(n)^s ≪_s M₀ + x^σ is right, and σ < α is the right requirement.
- **The squarefree unit stream is unaffected by this.** It has no squares and no moments, so its Poisson, carry and gap-law arguments appear to hold for every fixed α ∈ (0,1]. The note does not claim this (Minor m3).
- **7/12 versus 1/2.** The 7/12 in Phases 34 and 35 is the short-interval *prime* progression range. Section 4 counts integers, so only CRT is needed and 7/12 does not enter. This is a real change of regime, correctly handled.
- **The sup over H is uniform.** Every error above is uniform in N^α ≤ H ≤ N.

Local Gaussian inversion at distinct sites. Shared primes are properly handled.

- A prime p > diam of the site offsets hits at most one site, so large primes give disjoint single hits.
- Primes between P₁ and the diameter A√L/k divide differences n_a − n_b. Their covariance is ≤ Σ_{p ∣ d} 1/p, which is o(L).
- The third absolute moment is O_s(L) over all primes. The Lyapunov ratio is L/L^{3/2} → 0.
- The Fourier modulus bound pairs the single-hit outcome with the empty outcome for primes > 2·diam and 2s only. This gives exp(−cL·Σ_a(1−cos θ_a)), which dominates on the whole cube. The lattice of the vector (U(n_a)) is Z^s because a single hit at site a gives e_a.
- Conditioning on one prime residue shifts the target by O(1)/√L, a relative o(1). This is what gives E[log hit product | atom] = O(log z).

Transport q₀ → q and the V(n)^s bound. Correct as stated.

- ω(n) = U(n) + ω_{≤P₀}(n) + ω_{>z}(n), with ω_{≤P₀} ≤ π(P₀) and ω_{>z} < 1/β + o(1). So the squarefree displacement is B₀ = π(P₀) + O(1/β) with no square exclusion.
- For the divisor coefficients, ⌊log₂|a(n)|⌋ = U(n) + c(n) with c bounded once squares above P₀ and exponents above the cap are excluded. The 2-part (v₂(n) = e) is bounded by the cap.
- The excluded set has fraction ≲ 1/P₀ + 2^{−cap}.
- The cost O(B₀R/(εk)) + (const)·(excluded fraction) is correct, since a displacement by B₀ changes bin membership at ≤ 2B₀ + O(1) cuts per bin edge.

### Section 5, carry vanishing

- **Kept-stream bound.** Digits in {0,1} and runs of ones ≤ B give tail ≤ (1/(b−1))·(1 − b^{−B})/(1 − b^{−B−1}) ≤ 1 − b^{−B−1}. For b = 2, with q = 2^{−B−1}: (1−2q)/(1−q) ≤ 1 − q ⇔ 1 − 2q ≤ 1 − 2q + q². For b ≥ 3 the bound is even smaller.
- **Carry.** c_j = ⌊G_j + U_j⌋ ≤ U_j + 1_{U_j ≥ b^{−B−1}} ≤ (1 + b^{B+1})U_j. Correct.
- **Crowded-source count.** The inequalities Z·1_{Z≥2} ≤ 2(Z−1)₊ and "≥ ⌊m/2⌋ windows per crowded source" are right. The crowded count per H/k sources is ≤ 4(λ − 1 + e^{−λ})/ε = O(ε).
- **Wide packets.** The binary cost (1 + 2^{B+1})·O_s(2^{−(s−1)B}) tends to 0 only for s ≥ 3. The note says "s > 2" explicitly; the squarefree stream has none.
- **Limit order.** ε ↓ 0 at fixed B, then B → ∞. Correct.

### Section 5, gap law

All steps hold:

- A_j − d_j = 2c_{j−1} − c_j.
- The difference V(m−1) − V(m) counts ones preceded by ≥ m−1 zeros, equivalently gaps ≥ m. It is nonincreasing in m after alignment.
- The secant-slope squeeze gives k·G(⌈tk⌉) → e^{−t}.
- Subtracting two tail counts gives the e^{−a} − e^{−b} family.

### Section 2, carry seam

- The recurrence identity, 2^{−W}c_{j+W} → 0 by Borel–Cantelli, and S = c + V (digit tail V ∈ [0,1]) are correct.
- Strictness S^{[W]} < S needs infinitely many positive future raw columns. That follows from raw mean 1 on each ergodic component, as the note says.
- The limit of floors is c on 0 < V ≤ 1 and c − 1 on V = 0. (V = 1 is possible in a limit law, since c need not equal ⌊S⌋ there. It gives S = c + 1 an integer approached strictly from below, so the floors tend to c, the same as for 0 < V < 1; the note's "0 < V ≤ 1" is right.)
- The two constant components are correct.
- The maximizing-subsequence interchange of lim_W and max over cluster laws is correct. It uses UI of c, compactness, and monotonicity in W.
- The (b,k) equality cases are only (2,2) and (3,1).
- GF-132 does give F_{b,k} simply nonnormal when 1/k ≤ (b−1)/2 (checked against the registry).

### Section 3, signed decomposition Z = P − M

- Coefficients: Z = P − M, X = P + B, Y = M + B are all correct. At n = 4r the negative coefficient is τ(r), by e − 1 = v₂(r) + 1.
- Raw means: ρ_X = C/k, ρ_Y = C/(2k), ρ_P = C_o/(2k), ρ_M = C/(4k).
- E[L_j] = ρ_B + ρ_M − ρ_Y = (3C/4 − C_o/2)/k by the Kummer popcount identity.
- C ≥ aC_o + 2(1−a) with a = Σ_h 2^{−2^h}. Dropping the h ≥ 4 tail by the bound a ≤ 1/2 + 1/4 + 1/16 + 1/256 + 1/32768 is valid, because C_o's bound needs an upper bound on a. The script confirms 2 − (2 − 1.339116)/a_upper < 6/5, so C_o < 6/5.
- Fair-marginal consequences at k = 3 (liminf mean I′ > 3/10) and k = 2 (> 1/5) follow from f₁(Z) = f₁(P) − f₁(M) + mean I′.
- The recentered identity c_Y − c_X + I = c_M − c_P + I′ − L_j is verified exactly by the script for k ∈ {1,2,3,4,16,32,64}.
- The block control (popcount 2k of numerator 2^{3k} + 2^{2k−1} − 1 over 2^{4k} − 1, k ≥ 8) is exact.

### Section 1, marked diagonal and fixed words

- min_p Σ|a − p| = |1 − Σa|: the lower bound is the triangle inequality, attainment by adding the missing mass or rescaling. The equivalence with η ≤ Σa ≤ 2 − η is correct.
- Large-prime square exclusion: the count O(HN^{−ξ} + √N) per offset, J + 1 offsets, ≤ J + 1 incidences per start, ≤ (J+1)^r tuples, total O((J+1)^{r+2}(HN^{−ξ} + √N)) = o(H) for α > 1/2 (the section uses 7/12 < α). Disjointness of prime supports holds because a common prime > N^ξ ≫ T cannot divide (j_i − j_l)/k. The Liouville parity remark is right.
- Transverse countermodel: with s + 1 groups, any s-label test leaves an untouched group, so every conditional test law equals the unconditioned one, while the alias parity is opposite to the count. The script checks orders 1 to 4.
- Exact word residues (c_{j+ℓ} + Σ 2^{ℓ−i}A_{j+i}) mod 2^ℓ, the 11 / 101 / 10^h1 tests, and f₁₁ − f₀₀ = 2f₁ − 1 + O(1/H) are right.

## 3. Findings

### Moderate

**M1. Section 4 states a fixed-k convergence that the proof only gives as an iterated limit.** The opening of Section 4 says joint void probabilities "converge to those of independent Poisson counts". The proof gives, at each fixed k, only limsup_N |P(void) − e^{−λ}| ≤ O(B₀R/(εk)) + c·(excluded fraction) + rounding, with B₀ = π(P₀) + O(1/β) + O(cap). This is not 0 at fixed k. The point-process statement is only true in the sense lim_{k→∞} limsup_N = 0. Section 5 uses it in exactly that way, so nothing downstream breaks. Repair: restate as Proposition 4.1 with quantifiers (Section 7, R1).

**M2. The crowded-source estimate needs the void-probability error to beat ε², not just be small.** The crowded fraction is 4·E(Z−1)₊/ε, and E(Z−1)₊ = E Z − 1 + P(void). E Z is exact (count cuts per source). The void probability enters with absolute error η_v, which is divided by ε. So the budget must satisfy η_v ≪ ε². The same applies to the R/ε bins in the sign decision (total error (R/ε)·η_v must stay ≪ Rε). "Arbitrarily small" is true but, since λ − 1 + e^{−λ} ≈ ε²δ²/2, an unspecific η_v would swamp it. This is fixable because P₀, cap, β, A, m₀, r are all independent of k, so η_v = ε³ is reachable first. Repair: add the table of parameter dependence (R2).

**M3. The sign-step wide-packet term is the only place where the all-moment bound is essential, and its k-uniformity is asserted, not shown.** The final paragraph of Section 4 says "constants independent of k". For fixed k the interval length Y = H/k and the term x^σ enter. The statement is correct (N → ∞ first removes x^σ/Y), but the note should say the weighted moment bound is applied at fixed k and N → ∞ before comparing with k-independent constants. Without that sentence a reader may think the O_s(R·2^{−(s−1)B}) term depends on k. Repair: add one sentence (R3).

**M4. Section 3 order-count claims for every fixed k are a sketched extension of Phase 34.** The claim that both x_j < y_j and x_j > y_j (and p_j < m_j, p_j > m_j) have positive lower frequency uses the Phase 34 incidence proof for a *sum of four costs* and for coefficients with more than one set bit. The note argues the majorants transfer: a nonnegative fractional-part cost is ≤ 1, zero at integral phases, and ≤ the term when small. I find this plausible and checked the marked vectors for e = 0, h = 1 (1/2, 0, 1/2, 0) and e = 2, h = 3 (3/8, 1/2, 0, 1/8). But the cost bound for multi-bit coefficients (with an extra factor 2 in the magnitude) is not written, and the conditional mean threshold 1/32 is not derived. The result is not used for the headline theorems. Repair: either supply the one-line cost inequality or downgrade the order-count paragraph to a sketched extension (R4).

**M5. The prefix and "all sufficiently large k" statements are one line each.**
- *Prefix.* Peeling [n, 2n) intervals from the right is valid because the iterated bound is uniform in N ≥ N₀(k, ε) and the early part and rounding errors are O(log³ N) each. But the bound must be stated as "for every ε there are k₀ and N₀(k, ε)". The sup over H handles windows of length up to N including the full dyadic block.
- *Large k.* The statements "upper prefix one-frequency ≤ 5/12, lower binary discrepancy ≥ 1/12" are k ≥ k₀ with no effective k₀. The note says so, but the displayed lim_k statement should be turned into "for every ε > 0 there is k₀(ε)".

Repair: add the quantifier form (R5).

### Minor

**m1. Missing arithmetic in the sign decision.** The note says "for a ≥ 4 the whole signed real tail has magnitude strictly between zero and 1/2" without the computation. Add: the tail lies in (2^{−h−1}, 5·2^{−h−1}), and h ≥ a ≥ 4 gives < 5/32. Also state that the cuts are only kept when h ≥ a. The proof only needs a ≥ 3.

**m2. The scripts' finite sign/bin checks audit toy inequalities, not the asymptotics.** `check_finite_point_and_sign_bounds` checks the crowded-vs-excess inequality for small configurations, the first-negative formula (1 − empty^bins)/3, the sign decision with explicit noise < 7/16 (the proof's boundary is the strict 1/2), the carry bound, and the block control. They do not test the Poisson law, the gap law, or 1/3. The "Verification and scope" paragraph says these checks "audit the inequalities used in the large-stretch proof", which is accurate but may read as more.

**m3. Finite measurements are in the opposite regime from the theorem.** The finite output at N = 4096 is signed ones 1093, 1062, 1046 of 4096 for k = 16, 32, 64, i.e. 0.267, 0.259, 0.255. These approach 1/4, the deterministic comb value (k ≫ √(log log N)), not 1/3. The theorem requires √(log log N) ≫ k, which no finite computation reaches. The note says finite statistics are "measurements at the displayed widths" but should add that they sit in the comb regime and are not expected to show 1/3.

**m4. Scope remark worth stating.** The squarefree unit-stream results (Poisson law, carry vanishing, gap law) use no squares and no divisor moments, so the proof appears to give them for every fixed α ∈ (0, 1], not just α > 1/2. The note groups them with the divisor-stream results at 1/2 < α. Either claim the wider range for the squarefree stream, or explain why it is not claimed.

**m5. Typography.** Line 34 has `$sum_{\mathbf u}|p_{\mathbf u}(\mathbf u)-p(\mathbf u)|\le1-\eta$` with a missing backslash before `sum`, so it renders as the letters "sum". Lines 18 and 79 use `{\rm …}`, which AGENTS.md discourages. Replace by `\mathrm{…}` or words, and use ordinary Unicode for short inline expressions. The inherited Phase 34 note `marked-lambert.md` has `qquad` without a backslash in the incidence display of its first section; not in scope, but worth fixing there.

**m6. Dependence on unreviewed inherited statements.** The conclusion depends on GF-136's Gaussian/CRT atom theory (Phase 34), the Phase 35 UI and ergodic-mean statements for F_{b,k} (Section 2 of Phase 35), and the Phase 34 marked-incidence proof (only for Section 3). Each is itself a `Paper proof` reviewed only by cross-model review. State this dependence list explicitly in the note header, so the claimed evidence level is not read as stronger than its inputs.

## 4. Checks I ran

- `python -B scripts/phase36_squarefree_signed_sol.py` on Python 3.13.13 (Windows host; the script is pure exact integer/rational arithmetic and platform independent): exit 0 in 1.5 s, 588 alias, 45,229 word/seam, 14,053 point/sign and 28,679 clock checks. Finite lines:
  - k = 1: signed ones 2004, squarefree ones 1789.
  - k = 2: 1645, 1834.
  - k = 3: 1356, 1345.
  - k = 4: 1272, 1024.
  - k = 16: 1093, 256.
  - k = 32: 1062, 128.
  - k = 64: 1046, 64.
  - Squarefree carries are 0 for k ≥ 4.
- I re-derived the reciprocal-enclosure logic of `reciprocal_bounds` and `certified_floor`: each term loses < 1 unit, the tail loses < 1 unit, and the Y scale is precision + 1 for 2E(Q²). The identity checks in `check_actual_streams` (carry formulas, internal rollover via the carry telescope, digit recurrence) are exact assertions and pass.
- I checked C_o < 6/5, the interval [0.276814, 0.27681617] for 1/2 − C/6, and the lower-order constants by hand.
- I did not run the script on `hail`. The Windows local run suffices for this pure-Python exact-arithmetic file, but a Hail replay should still be recorded when the file is committed to the registry.

## 5. Conflict check against the registry

GF-36 and GF-44 give nonnormality of E₊(2^k) in several bases for k ≥ 3 and leave binary simple normality of E₊(8) open. GF-132 gives F_{b,k} simply nonnormal when 1/k ≤ (b−1)/2. GF-134 and GF-135 give positive lower word frequencies for all fixed words in E₊ and for one-1 words in E*. GF-145 gives an octal test. The new theorem (E₊(2^k) simply nonnormal in every radix 2^s for all sufficiently large fixed k, with f₁ → 1/3) contradicts none of these. It leaves small k open, as the note states. The note's phrase "excludes binary order two and simple normality in bases four and eight" for E₊(16) matches the GF-44 text.

## 6. Independent heuristic check (not a proof)

I simulated the combinatorial sign model: sources n = 1…M with point q(n) = kn − J_n for i.i.d. Gaussian jitter J_n of standard deviation 12k, coefficients +a for odd n, −a for 4 | n, and 0 for n ≡ 2 mod 4, summed exactly as integers mod 2^T, and counted ones in the middle 30 percent of columns. With unit coefficients the fractions were 0.350, 0.354, 0.375 (k = 8), 0.343, 0.332, 0.354 (k = 16), 0.323, 0.328, 0.333 (k = 32), 0.313, 0.368, 0.327 (k = 64). With random multi-bit coefficients they were 0.381, 0.376, 0.381 (k = 8), 0.338, 0.365, 0.369 (k = 16), 0.359, 0.356, 0.342 (k = 32), 0.315, 0.344, 0.348 (k = 64). Sampling noise is about ±0.03, and the O(1/k) upward bias from multi-bit packets is visible at small k. The values are consistent with 1/3 as k grows. This tests only the sign-decision combinatorics under an assumed Poisson-like point process; it does not test the arithmetic transfer. The simulation lived in the scratchpad and is not added to the repository.

## 7. Exact repair instructions

**R1 (M1).** Replace the Poisson assertion in the opening of Section 4 by:

> **Proposition 4.1.** Fix 1/2 < α ≤ 1, a finite family of bins in position and mark space with scaled lengths ≤ R, and η > 0. There is k₀ such that for every k ≥ k₀, limsup_{N→∞} sup_{N^α≤H≤N} |P(void in the union of bins) − exp(−Σ|J_i|δ_i)| ≤ η, and likewise for the first moments. The proof first fixes η, then (R, ε), then the parameters in R2, and only then k₀ ≥ B₀R/(εη).

**R2 (M2).** Add a table before the proxy law:

| Chosen in this order | Depends on |
|---|---|
| η, R, B, ε | the target statement |
| exceptional budget, P₀, cap | η, ε |
| β, A, m₀, r, d | η, ε, R, P₀ |
| η_v ≤ ε³ for the void error | ε |
| k₀ ≥ B₀R/(εη) | B₀ = π(P₀) + O(1/β) + O(cap) |
| N → ∞, then sup over H | nothing |

State that E Z is exact and that only the void probability enters the crowded count with an error divided by ε.

**R3 (M3).** After the moment bound add: "The estimate is used at fixed k with N → ∞ first, so x^σ/(H/k) → 0 for σ < α; the resulting constants O_s(2^{−(s−1)B}) do not depend on k."

**R4 (M4).** In Section 3 add the cost inequality used for a coefficient c with several set bits at phase c·2^{−s}: its nonnegative fractional part is ≤ min(1, c·2^{−s}), is 0 at integral phases, and for the sum of four streams the costs add. Derive the 1/32 conditional-mean threshold or label the paragraph "Sketch of an extension of Phase 34".

**R5 (M5).** Restate both limit assertions in the form "for every ε > 0 there are k₀(ε) and, for each k ≥ k₀, N₀(k, ε) such that for all N ≥ N₀ and N^α ≤ H ≤ N: |f₁ − 1/3| < ε", and say that prefix statements follow by peeling because N₀ does not depend on H.

**Minor.** For m1, insert the exact interval 5·2^{−h−1} < 5/32. For m2 and m3, add one sentence each to "Verification and scope". For m4, add one sentence on the unit-stream range of α. For m5, fix the typography. For m6, list the three inherited inputs in the header.

## 8. Items I could not independently verify

I accepted these inherited statements and say so:

- The uniform GF-136 local atom and CRT comparison (Phase 34), which I re-read for structure only.
- The Phase 35 UI and ergodic-mean statements for the carry in F_{b,k}.
- The Phase 34 marked-incidence estimates used in Section 3.

An error in any of them would propagate. The new argument adds no analytic input beyond them. Cross-model review is not independent human peer review.
