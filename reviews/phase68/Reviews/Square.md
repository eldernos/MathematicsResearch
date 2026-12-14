# Review · F1 · Euler's square E₂² (`BC-29`) — `F/Square.md`

> Review of an earlier draft. The final proof files and decision ledger record which corrections and constants were adopted. Scratch tests in reviews are supplemental only. See [the decision ledger](../Claims.md).

> Internal AI review of an earlier draft. Later corrections, strengthened constants and final Hail evidence supersede preliminary observations. See [the decision ledger](../Claims.md).

**Reviewer:** Claude Opus 5.5 (review sub-agent). Cross-model AI review only. It is not independent human peer review.
**Baseline:** `2637db3b` read-only (`git show`/`git grep`: GF-29 `notes/phase23/…tower.md`, GF-74 `notes/phase28/modular-reciprocal-boundaries.md`, registry ids GF-29/74/187/334 present). No checkout, no commits and no delegates. No Lambert work was done.
**Benchmark verdict:** no change. `BC-29` keeps `simple_normality = open`, `disjunctivity = open` and the enclosure [c\*, 1 − c\*]. No experiment below promotes any status.

## 0. Independent finite replay (diagnostic only)

I used a separate scratch script (pentagonal self-convolution and an SPF sieve to 12N+1) and **did not reuse `square.py`**. It reproduces these values exactly:

- At N = 10³, 2·10⁵ and 10⁶: S = 481 / 66,882 / 307,819; S₊−S₋ = 5 / 50 / 63; Σa = 7 / 31 / 53; Σ|a| = 1,061 / 171,967 / 816,963; Σa² = 2,605 / 526,777 / 2,633,643; W₊−W₋ = −4 / 868 / 1,996; N − m_S = 4 / 0 / 0. So Δ_end = 0 is genuine, because N ∈ U at 2·10⁵ and 10⁶.
- Π_max at N = 2·10⁵: 32,686 pairs, |𝓔| = 1,510, 𝓤 = 4,255, 𝓓 = 74,459, signed Σ(g − g∘Π) = +917. Every pair is sign-reversing, and the map is an exact involution with 0 failures.
- The row sums of the four-term table (10³…2·10⁵) and of the ω₁ table are arithmetically consistent.

These numbers are **finite measurements**. They are not evidence for any asymptotic claim below.

## 1. Accepted claims

| Item | Verdict | Notes |
|---|---|---|
| Thm 1.1 lattice bijection a(m) = Σ_{u²+9w²=12m+1, u≡2(3)} (−1)^w | **Accepted** (Paper proof + Euler pentagonal) | The algebra checks: (A²+B²)/2 = u² + 9w², and the parity inversion is correct. This is a classical Jacobi-type identity, a re-derivation and not a new result. |
| Thm 1.1 raw bound \|Σ_{m≤N} a(m)\| ≤ 2 + 2⌊√(2N/3)⌋ | **Accepted for all N** | I closed the gap left by the 20,000-term check. With x′ = √(24N+1)/6, the count is ≤ 2⌊x′⌋ + 2, and ⌊x′⌋ = ⌊√(2N/3)⌋ because 36n² = 24N+1 is impossible mod 12. |
| Thm 1.2 four-term identity, trim and Δ_end bounds | **Accepted** | Repair: irrationality of E₂² is all that is needed (Nesterenko gives it via Δ(1/2)). The wording "verified across 10⁶ digits" covers only C₀−C₁ and W at 5·10⁵ and 10⁶, because the flip and trim columns are blank there. State that the full decomposition is tabulated only through 2·10⁵. |
| Thm 1.3 three-tier split, B_N(H) identity, sub-gap bound | **Accepted, with one repair** | The decomposition (W₊−W₋)/N = (m_S/N)M_supp + Cov_N is exact. **However**, "Cov_N = ∫₀₊^∞ (V₊−V₋) du" is false as an exact identity, because that integral equals (W₊−W₋)/N. It holds only up to (m_S/N)M_supp(N) = o(1). "First place control breaks" and "½Kt²N = Θ(N)" describe a **majorant**, not a proved Θ(N) defect, so relabel them as a reformulation of GF-334/GF-187 and not a new breakdown theorem. |
| Lemma 2.1 pairing-with-charge identity and Hölder criterion | **Accepted** | The Hölder computation is correct, given the baseline MR γ-moment (GF-29 eq. (2), γ < 3/2). |
| Thm 2.2(1) Φ₁₃ dilation | **Accepted** | The sign flip c(13l) = ε₁₃·(…) is correct, the image has density 1/13, and intruders divisible by 13 are impossible. |
| Thm 2.2(2) QF-shift count O(H√N) | **Accepted as an upper bound, with a caveat** | The formula m′−m = (3w − \|u\| + 3)/2 is correct. However, (u,w) ↦ (u∓3, w+1) flips the sign of **one representation**, not of a(m′), which sums over all representations of 12m′+1. So it is a candidate matching, not a sign-reversing map. The O(H√N) bound on matches survives either way. The strips are effectively two (w ≥ 0), not four. |
| **Thm 2.3(1): top-split-prime involution Π_max** | **Accepted** | I checked the valuation bookkeeping: 𝒪(l′) = 𝒪(l)∖{p_top} ∪ {p_alt}, (ii) and (iii) hold for l′, and the sign changes by ε_top·ε_alt = −1. Nonzero c(p^e) = ±(e+1) for p ≡ 1 (12) keeps l′ ∈ 12U+1. The exact replay at N = 2·10⁵ agrees. |
| **Thm 2.3(2): \|𝓔(Π_max)\| = o(S), 𝓤(Π_max) = o(N)** | **Accepted as true, novelty and significance withdrawn** | The proof is sound. Case (a) covers squares. Case (b) uses Rankin on Z = exp√log X. Case (c) uses the rank-pairing ratio η_X ≪ exp(−c(log X)^{1/4}) from Chebotarev with the dlVP error, BT is valid since ηp ≥ √p, the endpoint loss is η·S₀ + O(X(log X)^{−7/4}), and the exact identity #{l∈𝒩 : d\|l} = S₀(X/d) holds. **But** Lemma 2.1(1) makes this automatic for *any* asymptotically complete sign-reversing bijection. The trivial rank pairing (k-th positive ↔ k-th negative support point) already has \|𝓔\| = \|S₊−S₋\| = o(S) by the baseline Wirsing sign balance. "Lossless paired-gap reduction" is therefore a tautological rewriting of W₊−W₋, not progress. Withdraw "new … unconditionally" as a headline and keep it as a correct lemma. |
| Thm 4.1 predictor collapse, block entropy, dim_FS = 0 | **Accepted** (elementary consequence of GF-04/12/29) | The repeat-last-bit argument is correct. This is not new beyond K₂ membership. The dense-window table is a heuristic diagnosis, not a theorem. |
| Prop 3.2(1) 2^{−1/4} comparison | **Accepted as a method comparison** | K_θ ∝ θ^{−3/4}F(1), so ½K_{1/2} = 1.0886 < K₁ = 1.2946. This is conditional/hypothetical (a level-1 unsigned sieve is assumed). It is a statement about methods, not about E₂². |
| Prop 3.2(2) 1/8 ceiling, sup_t(t/2 − t²/2) | **Accepted (derivation)** | The renewal witness matches the GF-74 F1.2 model (K = 2, L = 7/4, g ~ Unif[0,1/2] in ρ = 1 units, consistent mean gap 1). The tangency at H = 9/4 sits at the endpoint of the Unif support. **Caveat:** "for every H > 0" is established only on the grid H = h/40 ≤ 2L = 3.5, which proves neither between grid points nor for H > 2L. Either write the piecewise-polynomial proof (as GF-74 F1.2 does for T(H)) or restrict the claim to the certified grid. |

## 2. Withdrawn or downgraded claims

1. **"Unsigned distortion 𝓓(Π_max) = Θ(N)" — WITHDRAWN.** Nothing in §3 proves a lower bound. Only 𝓓 ≤ Σ_{𝓜₊}(g(m) + g(Πm)) ≤ N is trivial. Thm 2.3(3) shows only p_top ∤ 12m_pred + 1, which means Π_max does not carry the predecessor along. It says nothing about E\|g(m) − g(Π m)\|, and it does not prove that the two gaps are decorrelated. The 37.23% at N = 2·10⁵ is a finite measurement. Even if Θ(N) held, it would block only the triangle-inequality route and would not obstruct normality, because the signed sum can still cancel. Conversely, 𝓓 = o(N) would prove simple normality. Restate this as a heuristic or conjecture.
2. **Thm 2.3(3) "never transports … off a vanishing set"** — **downgrade.** "p_top > g(m) for 1 − o(1) of U" is plausible but has no written proof. (Gaps > Z number ≪ Nρ^{1−γ}Z^{−γ} = o(S), and case (b) handles p_top ≤ Z.) Add that argument. "Never" should read "for 1 − o(1)".
3. **Thm 4.2 "asymptotic measure singularity" as an obstruction — barrier content WITHDRAWN. The concentration statement is accepted with repairs.**
   - *Accepted (Paper proof + External input):* under 1_U, ω₁ has mean ¼ log log X and variance O(log log X). Under c² weights, P(p\|l) ≈ 4/p via (1−x)³/(1+x) = 1 − 4x + 7x² − 8x³ + …, so the mean is log log X. With the threshold ⅝ log log N, this gives \|𝓗_N\|/S = O(1/log log N), gap mass O((log log N)^{−(1−1/γ)}), and L²-share 1 − O(1/log log N). The convergence is extremely slow. At N = 2·10⁵ the threshold is ω₁ ≥ 2, the L²-share there is only 61.9%, and the gap share is 25.3%.
   - *Repair:* "a fortiori for every a^{2k} since \|a\| ≥ 2^{ω₁}" does not follow. Each k needs its own Turán–Kubilius under c^{2k} weights, which works because P(p\|l) ≳ 4/p.
   - *Withdrawn:* "reversing every sign on U∖𝓗_N … alters only o(1) of the Rankin–Selberg L² norm" is vacuous, because Σa² is sign-invariant. The meaningful version uses Cauchy–Schwarz and bounds the change in shifted sums Σa(m)a(m+h) by O(M₂/√log log N). That is far larger than the true size (power savings), so it constrains only methods with o(M₂) precision. More fundamentally, the flip map acts as λ ↦ 1−λ and fixes ½. It therefore **cannot obstruct a proof of simple normality**. At most it shows that such statistics cannot determine the *sign* of a bias. Remove "obstruction to automorphic correlation methods" from the executive summary and the ledger.
4. **Prop 3.1 "sharply [c\*, 1−c\*]" — downgrade to a countermodel sketch.** The endpoints are GF-74 F1.2/F1.3 (baseline). The interior uses dyadic-block mixing of different processes (a renewal support versus the actual U with fair signs), and the claim that this preserves the "linear/convex sieve and level-θ equidistribution" hypotheses has no written proof. The fair-sign leg cites "Σg² ≪ N(log N)^{3/4}", which is a γ = 2 moment **outside** the MR range γ < 3/2. Repair: Kolmogorov's criterion follows from the deterministic gap bound g_i ≤ 6√(m_i/3) + 4, since Σg_i²/m_i² ≪ Σg_i/m_i^{3/2} < ∞. Replace "decidable" with "implied by".
5. **Lemma 2.1(2) illustration "2α(1 − (4K)^{−1})N" — WITHDRAWN as stated.** A sign-reversing bijection forces \|𝓔₊\| − \|𝓔₋\| = S₊ − S₋ ≈ 0. With α = ½ the unmatched set holds ≈ S/4 points of each sign, so it cannot carry all of W₋ = (1 − c\*)N. Recompute it or drop it. The asymptotic content of Lemma 2.1(1) is unaffected.
6. **Prop 3.3 (BFI diagnosis)** — relabel it from "Paper proof" to a **heuristic remark**. It identifies a missing ingredient and proves no limitation theorem.

## 3. Points raised in the brief

- **Top prime involution:** correct as an involution. Its "vanishing unmatched length" is true but trivial (see §1). The key quantity, the paired distortion, is not controlled.
- **Vanishing gap-length:** 𝓤 = o(N) holds and rests on the baseline MR γ-moment through Hölder. The same holds for every complete pairing.
- **Θ(N) distortion:** unproved and withdrawn (§2.1).
- **Weighting:** the unweighted/gap-weighted split is correct, but the Cov = ∫ identity needs the o(1) correction. The c² versus 1_U reweighting in Thm 4.2 is correct, but it has no barrier force against normality.
- **Neglected endpoint:** Δ_end is handled correctly (deterministic O(√N), and it vanishes at the tabulated N). The Π_max boundary (iii) loss is correctly charged. The real endpoint gaps are (a) Prop 3.2's "all H > 0", which is certified only on a grid up to 2L, and (b) the decomposition columns missing at 5·10⁵ and 10⁶.
- **Singularity:** it is asymptotic concentration at rate O(1/log log N) and is accepted in that form. "Mutually singular" should read "asymptotically concentrated on disjoint sets".

## 4. Ledger corrections (F1-C1…C5)

- **C1:** Accepted (classical identity; the all-N bound is now proved).
- **C2:** Accepted with the Cov-identity and tabulation-scope repairs.
- **C3:** Accept Lemma 2.1, Thm 2.2 (QF caveat) and Thm 2.3(1)–(2) without novelty. **Withdraw** 𝓓 = Θ(N). Downgrade (3).
- **C4:** Prop 3.2 accepted (grid caveat). Prop 3.1 downgraded to a sketch with the Σg² repair. Prop 3.3 is a heuristic.
- **C5:** Thm 4.1 accepted. Thm 4.2 concentration accepted with the 2k repair. **Withdraw** the obstruction and "consequently" claims.

Benchmark overlay delta: **0**. No finite figure (C₀−C₁ = +648, f₀(10⁶) = 0.500324, the 2.13%, 37.23%, 1.38% and 11.14% shares, the 281 sign changes) is asymptotic evidence.
