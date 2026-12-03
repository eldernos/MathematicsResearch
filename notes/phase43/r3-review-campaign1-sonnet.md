# Phase 43 Wave I — R3 Cross-Provider Adversarial Review, Campaign I (`R3-Campaign1-Sonnet`)

**Reviewer:** Claude Sonnet 5.5. **Reviewed commit:** `15b4c6c`.
**Scope:** `W1-AC-IntrinsicTransfer-Sol` ([note](w1-intrinsic-transfer-sol.md), [script](../../scripts/phase43_intrinsic_transfer_sol.py)) and `W1-B-RaysRemainders-Gemini` ([note](w1-rays-remainders-gemini.md), [script](../../scripts/phase43_rays_remainders_gemini.py)).

**Cross-provider AI review is not independent human peer review.** This is a single-model, line-by-line audit with independent exact sanity checks. It does not change any benchmark status, registry entry or evidence label. The reviewed files were not edited.

## 0. Verification run

| Command | Result |
|---|---|
| `python -B scripts/phase43_intrinsic_transfer_sol.py` | passes ("Exact replay passed, including nine negative AST controls") |
| `python -B scripts/phase43_rays_remainders_gemini.py` | passes (2937 exact checks, matching the note's arithmetic 855 + 748 + 585 + 46 + 696 = 2930, plus 7 controls) |
| `python -B scripts/portal.py check` | passes ("461 registered results, 331 Markdown files") |

The scripts only check finite statements. Every finding below concerns the **proofs**, which the scripts do not cover.

### Independent sanity checks (scratch files outside the repository, none left behind)

- **Gemini B1.1(1).** A fresh `Fraction` brute force over 24 random ray subsets containing 1 (binary n ≤ 69, ternary n ≤ 49; 1416 cases) gave v_p(den Y_n) = ⌊log_p n⌋ with no failure. This agrees with the hand proof.
- **Sol 24-node depths.** I rebuilt the 24-row data and recomputed v₂(den S_n) exactly for n = 32…130. The predicted maximum-layer formula matched in all 99 unique-maximum cases, and no tie occurred in that range. The minimum of v₂(den) − (22n − 22) was 13.
- **Sol/Legendre rates.** Exact ln 2 Legendre approximants at n = 20…80 give −ln ε_n / n → 3.5246 (predicted σ = 2 ln(3 + 2√2) = 3.5255) and v₂(Q_n) ≤ 5. Exact BC-24 approximants give σ → 5.2682 (4 ln R = 5.2678) with ln Q_n / n ≤ 4.41 < 2 ln R + 2 = 4.634. The thresholds 73 ln H > 127 and σ/γ = 1.2761 > 1.27 hold.
- **Sol 12-node group.** Σ a·jᵐ has v₂ = 2 for every even m < 400 and v₂ ≥ 3 for odd m, as stated. See Finding S-M1 for the consequence.
- **Gemini ternary family.** I verified by hand that m₁ = u·w·z·s, m₂ = v·w·z·s, m₃ = u·v·w·s, m₄ = u·v·z·s with s = 40n + 21. This gives 1/m₁ + 1/m₂ = 1/m₃ + 1/m₄ = 2/q, and the mod-4, mod-5 and ordering claims. All hold.
- **Reciprocal Fibonacci.** The Gosper/Arndt series, summed exactly for n ≤ 8, converges with error exp(−(n+1)² ln φ − O(n)).
- **Gemini Mersenne synchronization.** A toy computation illustrates Finding G-C1; it does not use the size constraints of the theorem.
- **Attribution.** Web checks confirmed these bibliographic records:
  - Alladi–Robinson, *J. reine angew. Math.* 318 (1980) 137–155.
  - Hata, *Acta Arith.* 63 (1993) 335–349.
  - Sondow, arXiv:2009.14644.
  - Arndt, arXiv:1202.6525 (see Finding G-m6).

## 1. Verdicts

| Deliverable | Verdict |
|---|---|
| Tracks A & C (Sol) | **Sound with repairs.** Every headline claim reproduces. The proof of the digit-window theorem is correct. One density statement is false as written (S-M1); the repair is a one-line change, and I checked the corrected threshold by exact valuation arithmetic. |
| Track B (Gemini) | **Sound with repairs.** B1.1–B1.3, B2.1, B3.1 and B3.2 check out. **Theorem B2.2(b) has a false proof step (G-C1).** The statement most likely survives the repair below. Until the corrected congruence is written into the note, B2.2(b) should not be cited as established. |

Per theorem:

| Result | Status |
|---|---|
| Sol A1 (numerator recurrences, floor/phase formula, translation) | Sound |
| Sol A2, 24-node (density < 10⁻⁶) | Sound |
| Sol A2, 12-node endpoint law | Statement false as written; repairable (S-M1) |
| Sol A3 (97 shifts, 115-bit match) | Sound (finite) |
| Sol A3 Conditional discrepancy bound | Sound; one sentence imprecise (S-m1) |
| Sol §4 local word theorem, A4 and Track C ln 2 / BC-24 | Sound |
| Sol §5 other classical windows | Sound; minor gaps (S-m2, S-m3) |
| Gemini B1.1 | Sound |
| Gemini B1.2(1), (2), (3) | Sound modulo the cited external inputs |
| Gemini B1.3(1), (2), (3) | Sound |
| Gemini B1.4 | Sound as a barrier for the stated class; scope caveat (G-M2) |
| Gemini B2.1 | Sound; minor gaps (G-m1, G-m2) |
| Gemini B2.2(a) (S₁₉) | Sound given the AC-04 match |
| Gemini B2.2(b) (S_Mersenne) | **Proof step false (G-C1); disjointness gap (G-M1)** |
| Gemini B3.1 (binary and native ternary) | Sound |
| Gemini B3.2 | Sound given B1.2; minor misdescription (G-m3) |

## 2. Findings — Tracks A & C (Sol)

### S-M1 (Moderate): 12-node "endpoint law" exception set has the wrong threshold (note line 52)

The note derives that a contender at index 24n − i requires v₂(24n − i) ≥ 8i + 5 + v₂(n).

**Derivation.** The group-sum valuation at even m is exactly 2, as the note and the replay assert. A term at even index m = 24n − i has depth 8m + v₂(m) − 2. The endpoint has depth 192n + v₂(n) + 1. The contender is therefore at least as deep as the endpoint iff

v₂(24n − i) ≥ 8i + 3 + v₂(n).

The threshold is **3**, not **5**. The union actually excluded is therefore too small.

**Concrete counterexample.** Take n = (2⁶⁵ + 1)/3, so 3n − 1 = 2⁶⁵. Then 24n − 8 = 2⁶⁸ and v₂(3n − 1) = 65 < 66, so n lies outside the note's union {3n ≡ j mod 2^{64j+2}}. But the term at m = 2⁶⁸ has depth 8·2⁶⁸ + 66 = 192n + 2. The endpoint m = 2⁶⁸ + 8 has depth 192n + 1. The contender is strictly deeper, so it is the unique maximum in the deepest group (the other nodes cost ≤ 180n + O(log n)). Hence a_n = 192n + 2 ≠ 192n + v₂(n) + 1. I confirmed this by exact arithmetic on the layer depths. The replay checks the endpoint law only for n ≤ 64.

**Drop-in repair.** Replace line 52's final two sentences with:

> A contender at 24n − i requires v₂(24n − i) ≥ 8i + 3 + v₂(n), forcing i = 8j and v₂(3n − j) ≥ 64j + v₂(n). This forces v₂(j) = v₂(n) and is equivalent to 3n ≡ j (mod 2^{64j+v₂(j)}). The endpoint law holds eventually off the union of these classes. Its upper density is at most Σ_{j≥1} 2^{−64j} = 1/(2⁶⁴ − 1).

The 24-node analogue (line 39) is correct: it compares with 22e − 1, not with the endpoint depth, so no such offset arises there. The 24-node A2 claim stands, and its numbers 3567 mod 2¹³, 151023 mod 2²⁰ and 1053818881 mod 2³¹ are consistent with the dyadic analysis I re-derived. I re-derived the E(t+2ˢ) − E(t) ≡ 2^{s+3} (mod 2^{s+4}) lift from the row data. Exactly three rows have odd weight and base ≡ ±3 mod 8 (j = −11, 11, 21), which gives the odd count. The proof sketch "values at 1 and 3 fix the sum parity" is correct but should say "the number of rows with a odd and j ≡ ±3 (mod 8) is odd".

### S-m1 (Minor): Conditional discrepancy paragraph, line 74

The sentence "an interval longer than 3/4 contains the certified phases and has mass at least δ − o(1)" is not literally true. An arc of length > 3/4 need not contain all phases in [1/4, 3/4). The same pairing argument used for short arcs gives mass ≥ δ/2: each certified pair has ≥ 1 member in the arc, and each shift lies in ≤ 2 pairs. That suffices, because the final bound is 1 − min(1/4, δ/2). Replace "contains the certified phases and has mass at least δ − o(1)" with "contains at least one member of each certified neighbouring pair, hence has mass at least δ/2 − o(1)".

### S-m2 (Minor): odd A_n for BC-24 in binary, line 90

"Binary uses all indices" is asserted without proof. A one-line proof: modulo 2, C(m,k)² ≡ C(m,k), so R_m(s) ≡ (2s − 1)ᵐ ≡ 1, so the remainder A_n is odd for every n. Add it. The replay checks oddness only for n ≤ 18.

### S-m3 (Minor): attribution wording

- Line 103 attributes the linear Legendre approximants to Alladi–Robinson (1980). The bibliographic record is confirmed. Beukers, *Legendre polynomials in irrationality proofs*, Bull. Austral. Math. Soc. 22 (1980), is a near-simultaneous treatment of ln 2 by the same integrals. The note already says "historical priority is open", so add Beukers as a co-citation.
- Line 88 links Hata (Acta Arith. 63, 1993) as "Hata's sharper exponent" for BC-24 = π/(3√3). I confirmed the paper exists and treats π and "some other numbers". My search did not verify that π/√3 is among them. Mark this link as unverified, or cite the specific theorem.
- Line 159 cites Sondow (arXiv:2009.14644) for Cahen. That paper does treat Cahen's constant, and I confirmed that. The document's own claims there are proved independently (the replay asserts g_n = (d_{n−2}+1)·g_{n−2}).

### Verified without findings

- **§1 recurrences.** I checked Z′, U′, V′, the floor identity ⌊Z/(BL)⌋ mod 2ˢ, the CRT phase decomposition and the exact carry criterion. All are correct. The translation lemma is correct and elementary.
- **§4 local word theorem.** I re-checked every step. After clearing, b^jS has phase ρ_j/q with ρ_j ≡ R·b^{j−a} for a unit R mod q. Equality of two phases forces q | b^{j'−j} − 1, which is impossible because b^{j'−j} ≤ b^{v−u} ≤ q. So the phases are ≥ 1/q apart. The displacements sum to ≤ 1/(2q), and a half-open cylinder of length b^{−k} ≤ 1/(2q) has diameter strictly less than that. **No carry or boundary issue arises**, because words are read from real fractional parts and only circle distances are used. The consecutive-position count min(log_b q, P − log_b Q) − O(1) follows. The denominator lower bound ln Q_n ≥ (σ − γ)n − o(n) from Q_nQ_{n+1}|S_n − S_{n+1}| ≥ 1 needs only the upper bound on |x − S_n| and the full-sequence bound at n + 1. That is correct.
- **ln 2 (A4).** The Alladi–Robinson/Legendre construction gives odd A_n, hence a_n ≤ ⌊log₂ n⌋. σ = 2 ln H and γ = ln H + 1. 73 ln H > 127 holds with the stated rational certificates. The count 0.27 log₂ q_n − O(1) of distinct consecutive words is correct, because both P − a − log₂ q_n and log₂ q_n exceed 0.27 log₂ q_n.
- **ln 3 and ln 10.** The note claims only positive post-clearing windows, which is correct, since σ < γ for the combined bounds. It correctly leaves Q_nε_n → 0 open.
- **BC-24.** σ = 4 ln R, γ = 2 ln R + 2, and σ/γ = 1.1368 > 1.136. The Lucas-type congruence R_{hp^j} ≡ R_h^{p^j} (mod p) and the remainders −5 and 51 are correct. The schedule is honestly stated to have zero density for odd p.
- **BC-25, BC-26, arctangent, π.** The 2-adic valuation s₂(n−k) + s₂(k) of the coefficients, the Laplace/Heine integral identities, R_4⁴ > 4R_9², and R > 2 for BC-26 are all correct.
- **Apéry, exponential Padé, Cahen, reciprocal Fibonacci.** All are correct as stated. The reciprocal-Fibonacci claim is only a post-clearing window of order N², with Q_Nε_N → 0 explicitly open. The note does not overclaim.
- **97 shifts and the 115-bit match.** These are finite facts that the replay verifies exactly. The two-row limit of the floor test is correct.

## 3. Findings — Track B (Gemini)

### G-C1 (Critical): B2.2(b) synchronization congruence is wrong; the cancellation step is unproved (note lines 320 and 353)

The proof needs, for every pair i < k, that M_i divides r_k − r_i, where M_i = q_i · lcm(ord_{q_i}(3), ord_{e_i}(3)). Then the layers j = 1,…,r_k − r_i of group i form whole multiples of q_i full periods and cancel modulo q_i.

The note imposes only r_k ≡ r_1 (mod lcm(M₁,…,M_{k−1})) and then asserts "r_i ≡ r_1 (mod M_i)". That second congruence is **false for every i ≥ 2**. M_i ≥ q_i ≥ 3^{r_i}, which exceeds 0 < r_i − r₁. So M_i does not divide r_i − r₁. The first congruence gives only M_i | r_k − r₁. It does not give M_i | r_k − r_i. At k ≥ 3, group 2's layers 1,…,r_k − r₂ need not cancel modulo q₂.

**Toy illustration.** Take e₁ = 7 and e₂ = 13, so q₁ = 127, q₂ = 8191, M₁ = 16002 and M₂ = 22361430. Take r_k − r₁ = lcm(M₁, M₂) and r₂ − r₁ = 5. Then Σ_{j=1}^{r_k − r₂} u₂(j) ≡ 5891 ≢ 0 (mod 8191). The toy parameters do not satisfy the size hypotheses of the theorem. They only show that the cited divisibility does not follow from the stated congruence.

If the cancellation fails, the surviving layer-j ≥ 1 terms add rationals x/q_i with arbitrary x. Nothing then controls the popcount, so the "≤ θ density of ones" bound and everything downstream (dim_FS, D⁺ ≥ λ/(4D₀), simple nonnormality) is unproved.

**Drop-in repair.** Replace the displayed synchronization congruence by the system

r_k ≡ r_i (mod M_i) for every 1 ≤ i < k.

This system is consistent. At step l, r_l ≡ r_i (mod M_i) was imposed for i < l. Hence r_i ≡ r_l (mod gcd(M_i, M_l)), which is the pairwise compatibility for the generalized CRT. The solutions form one residue class c_k modulo Λ_k := lcm(M₁,…,M_{k−1}). Write e_k = 6t + 1 and α = log₃ 2. The condition "q_k ∈ [3^{r_k}, (1+η)3^{r_k}) and r_k ≡ c_k (mod Λ_k)" says that (6t + 1)α/Λ_k lies mod 1 in an interval of length log₃(1+η)/Λ_k. Since 6α/Λ_k is irrational, infinitely many t qualify. Then M_i | r_k − r_i for all i < k, and the rest of the proof of (b) goes through unchanged. I re-checked the period-sum argument, the cyclic-popcount bound, the tail guard, the 1 − (L+1)θ density and the pigeonhole step; apart from this point they are correct. I did not find any other carry or synchronization gap in S_Mersenne.

### G-M1 (Moderate): disjointness and coprimality of q_k with P₀ not secured for general G₀ in B2.2(b) (line 318)

The construction requires e_k ≡ 1 (mod 6) only. For G₀ = {70, 85, 119, 170} this gives gcd(2^{e_k} − 1, 3570) = 1: 7 | 2^e − 1 iff 3 | e; 5 | 2^e − 1 iff 4 | e; 17 | 2^e − 1 iff 8 | e; and e is odd. For a general G₀ in the theorem (for instance Sol's G_n^{Sol} with large n) a prime p | D₀ can divide 2^{e_k} − 1 (for example p = 127 with 7 | e_k). Then B2.1(2)'s disjointness lemma (which needs gcd(q, P₀) = 1) does not apply, and pairwise disjointness of the q_k·G₀ is not argued. Add "e_k chosen with gcd(2^{e_k} − 1, D₀) = 1", which excludes a proper residue class of e_k (each ord_p(2) > 1) and is compatible with Kronecker, or prove disjointness directly: for large e, q_k·m = q_l·m′ would force a ratio q_l/q_k ≤ m₊/m₋, which is false.

### G-M2 (Moderate): scope of the B1.4 barrier (lines 223–243)

B1.4 is a theorem about schemes that eliminate **all** of C(S) by differencing, with strides ≤ X ≤ N and error ≥ N⁻¹. The ledger and open-gap text say it "proves that no m-step … scheme … can reach S ≥ C₁((log N)(log log N))^{1/0.66}". That is accurate only for this class. A mixed scheme that completes a residual modulus of size N^{1/2−} while differencing the rest shifts the step count by an additive constant. It does not change the (log N)·(log log N) shape, so the barrier is robust, but say "complete elimination" explicitly. The parenthetical "(T/T_{>√S} is √S-smooth …)" does not feed the displayed inequality; it is only needed to pass from log T to log T_{>√S} in part (2), where Phase 42's log T ≥ c₁S^{0.66} (B4.3) suffices since log T − log T_{>√S} = O(√S).

### Verified without findings

**B1.1.**
- The valuation lemma is correct. The coefficient sums are −D_n/2 ≡ D_n (mod 3), and (4/3)·D_n·ω ≡ 3·D_n·ω (mod 5).
- In the m-step inequality, the schedule ε_i = 4(ε₀/4)^{2^i} and the bound H_i ≤ ½(4/ε₀)^{2^i} are right.
- The pole non-collapse bound Σ log_p H_j < 2^{m+1} log_p(4/ε₀) is right.
- LTE gives δ_i ≤ 1 + v_p(v_i) + v_p(t − a).
- The divisibility C^{(i)} | D_{i+1}⋯D_m uses the valid implication "C | AB ⟹ C/gcd(C,A) | B", so non-coprime D_i are allowed.
- The Gauss-sum base case relies on Phase 42 B4.1(2). That bound is the standard Korobov-type bound for a primitive root mod p^e and is correct.

**B1.2 (all three claims).**
- *Cell structure.* Events are multiples of p^k in the shell [Sp^k, Sp^{k+1}), so cells of length p^k are event-free. Gap boundaries are events.
- *Cluster packing lemma.* Z ≥ √S gives ≤ 1 prime r > Z per t_q. The bin count m ≤ 2 + ⌊Σ log r / (log(V/W) − log S)⌋ is right.
- *Prime sum.* The Selberg bound Σ log r ≪ S·log(2S/log N)/log log N is consistent with Phase 42 B4.2(2). Substituting S ≈ c·L·ℓ²/ℓ₃ (L = log N, ℓ = log log N, ℓ₃ = log log log N) gives ≈ c·L·ℓ bits to distribute among bins of size ≈ ½L, i.e. about 4cℓ bins. This is ≤ m ≈ log₂ L for small c.
- *Exponents.* m = ⌊log₂(L/(4 log(4/ε₀)))⌋ gives ε_m ≥ N^{−1/4}, V ≥ N^{5/8−o(1)}, and the pole budget e_m ≥ (½ − o(1)) log_p N. Assumptions (1)–(3) all hold.
- *Claim (2), sieve-free.* The bin count 2 + (1+o(1))S/((5/8)L) is ≤ m for c < 5/(8 ln 2). I checked that this is the natural-log constant.
- *Claim (1).* Fix m ≥ 2 + ⌈2K₀C⌉ and η = 2^{−(m+3)}. Then ε_m = 4^{1−2^m} N^{−1/8}, V ≥ N^{3/4}, and the final bound is N^{−η/2} log N ≪ N^{−η(C)} with η(C) = 2^{−(m+5)}. The 2^{−m} Cauchy–Schwarz decay is matched against the number of steps correctly. The Phase 42 bound log T(S) ≤ K₀·S·log log S / log S is the Selberg input and gives K₀·C·L at S = C·L·ℓ/ℓ₃.

**B1.3.**
- (1) log T(S, y) ≤ π(y) log S = (cA + o(1)) log N, and the single-modulus completion gives N^{−(1/2 − cA) + o(1)}.
- (2) Ψ(N, y) ≤ (log₂ N + 1)^{π(y)} = N^{o(1)}, and 2π(y) ≤ (1 − o(1)) log₂ log N for c′ < 1/(2 ln 2).
- (3) I re-derived η_K = 1/(3·4^K + 2) from the three assumptions: stride, pole non-collapse, and Gauss. The stride condition is binding: η(1 + (3/2)4^K) < 1/2. The value 1/14 at K = 1 is right. The splitting into q^{⌊e/2⌋}, q^{⌈e/2⌉} is what keeps strides below √(yN).

**B2.1.**
- The parity and odd-denominator obstruction, the prime obstruction (see G-m1) and disjointness are correct. The density formula φ(P₀)/P₀·Σ1/m gives exactly 3072/354025, and σ(G₀) = 0 with D₀ = 1190.
- The phase-aligned windows [q·m₋·3^j, q·m₊·3^j) lie inside [m₋3^{r+j}, (1+η)m₊3^{r+j}) and never meet I_k. The Fermat step q·Y_n ≡ U_{G₀}^{(0)} (mod q) and the PNT lower bound Ω(n) are right.
- The density bounds (η/2)·d and 3η/(2(1+η))·d are valid inequalities.

**B2.2(a), S₁₉.**
- The structure matches AC-04: `fixed_support_orbit_estimate` (SmoothOrbit.lean, `SmoothOrbitEstimate b c`) is stated for every y with den | c^j, M ≤ den ≤ T^d. With b = 2, c = c₀ = 3·19·Q₀ and d = 5 this is exactly what is used.
- The five-case analysis is exhaustive and correct. In particular, 2^{19^a} ≡ ζ (mod 19^{a+1}) and 3^ℓ ≡ 9 (mod 18) for ℓ ≥ 2 give the vanishing of completed layers ℓ ≥ 2 mod 19^a. The ultrametric argument in Case 5a is valid, using r_{i+1} − r_i > C₃′. Case 5b is covered by Λ₁ ∉ ℚ.
- The Λ₁ ∈ span_ℚ{ζ², ζ⁵} claim holds for Sol's family (all m_i ≡ 1 mod 3, which I checked at n = 5, 62, 119). For G₀ = {70, 85, 119, 170} (residues 1, 1, 2, 2) the replay verifies Λ₁ ∉ ℚ directly.

**B3.1.**
- The active-proportion cluster intervals [Δ/(2m₋), 3Δ/(2m₊)] and [Δ/(4m₋), 5Δ/(4m₊)] are right.
- The discrepancy and word-frequency formulas follow from the mixture w·Haar + (1 − w)·δ₀⁺. The simple-nonnormality criteria m₊ < 3m₋ and m₊ < 5m₋ are right.
- The new ternary family is algebraically exact: ω² = −1 gives 5-integrality of the layers, and no proper subset sums to zero.

### Minor items

- **G-m1.** In B2.1(1), the case k₀ = 2 with 1 ∈ S_{q,1} (so S_{q,1} ⊆ {1, 2}, with signed sum −1/2) is not treated. It is trivial (never ≡ 0 mod q ≥ 13). The "sharp at q = 11" remark refers only to the 11-adic pole being cleared; {22, 44, 55} is not claimed to extend to a reset group.
- **G-m2.** Line 305: "explicitly by G₀ = {70, 85, 119, 170}" satisfies the hypotheses only for ε > 0.88 (3Δ₀/(2m₊) = 0.88). The explicit family for small ε is Sol's G_n^{Sol}. Reword.
- **G-m3.** B3.2: the gap boundaries m₊3^j and m₋3^{j+1} are already event times, hence already cell boundaries of F_S. "O(log N) extra breakpoints" should read "no extra breakpoints".
- **G-m4.** B1.3 and B1.2: "o(1)" in some exponents hides dependence on δ and A. These are harmless but should be stated as uniform in the stated parameters.
- **G-m5.** Header line 4 gives base commit `428e434`. It is an ancestor of the reviewed head `15b4c6c`, so the history is consistent, but the header should name the current base.
- **G-m6.** Arndt's arXiv:1202.6525 is "On computing the generalized Lambert series". The note cites it as the source of the corrected Gosper series equation (4); I did not check that equation in the paper. I checked the series numerically (error exp(−(n+1)² ln φ − O(n))). Cross-check the citation before publishing.

## 4. Consolidated requests to the authors

1. **Gemini B2.2(b).** Replace the synchronization congruence by r_k ≡ r_i (mod M_i), 1 ≤ i < k (Finding G-C1). Add the coprimality condition gcd(2^{e_k} − 1, D₀) = 1, or the direct disjointness argument (G-M1). Until then, relabel B2.2(b) "Paper proof — repair pending", and do not list S_Mersenne's strict nonnormality in the registry as established.
2. **Sol 12-node endpoint law.** Use the corrected threshold and union (S-M1). The 24-node results are unaffected.
3. State the B1.4 barrier for complete elimination (G-M2).
4. Fix the minor wording items S-m1 to S-m3 and G-m1 to G-m6.

No change to any benchmark status in `BC-01`…`BC-50` or `BF-01`…`BF-27` follows from this review. Cross-provider AI review is not independent human peer review.
