# Review · Workstream E (Transfer.md) and D-4 (Orbits.md §3)

> Review of an earlier draft. The final proof files and decision ledger record which corrections and constants were adopted. Scratch tests in reviews are supplemental only. See [the decision ledger](../Claims.md).

> Internal AI review of an earlier draft. Later corrections, strengthened constants and final Hail evidence supersede preliminary observations. See [the decision ledger](../Claims.md).

**Reviewer.** A review sub-agent (Claude Opus 5.5). This is a single-pass self-contained audit. Cross-model AI review is not independent human peer review.
**Scope.** [../E/Transfer.md](../E/Transfer.md) (all of it) and [../D/Orbits.md](../D/Orbits.md) §3 (D-3, D-4). The Lambert preprint itself was not reviewed. The five-pillar summary in Transfer §1.1 is taken as the author's reading of the source, and only the *adaptation* to `BC-09`, `BC-31` and BBP π is judged. No repository edits were made and no delegates were used.
**Spot checks.** Exact `Fraction` checks were run in a scratch script (not committed). Each one is quoted below where it is used. `BC-31`'s roster entry (`classical-constants.toml`, "Euler's fourth power E_2⁴ … coefficient of q^{6n+1} in η(6τ)⁴") and the Lean name `normal_affine_rat_iff` (`NormalityChecker/ExpansionArchitecture.lean:1018`) both exist at the pin.

**Benchmark delta.** None. I agree that nothing here changes `BC-08`, `BC-09`, `BC-31` or `OB-12`.

---

## 1. Verdict table

| ID | Verdict | Required change |
|---|---|---|
| E-T1.1 (joint conservation + threshold) | **Accept, with two text corrections** | Rename "Fano". The text at line 68 states a necessary condition as if it were sufficient. Strike "if and only if" at line 157. Add the joint-entropy caveat (§2.2). |
| E-T1.2 (carry-set cardinalities) | **Accept the formulas. Fix one example.** | The protected shifts at ℓ = 2 are **{3, 4}**, not {4, 5}, under the stated definition V = A^ℓ ∪ (A^ℓ − 1). |
| E-T1.3a (ternary Stoneham core) | **Accept the decomposition and marginal normality.** | Delete or qualify "reveals log₂ 3 bits … on all M windows". Normality does not give joint entropy at dilated positions. |
| E-T1.3b (countermodels) | **Accept** (they are correct and useful) | Reattribute "by Theorem 1.1" (line 157) to the countermodels. |
| E-T1.4 (E_2⁴ / CM transfer) | **Downgrade.** (1) is accepted. (2)–(4) are **method-obstruction heuristics**, not theorems. | Separate nondetermination (proved) from the entropy "explosion" (not proved). Fix "passes polynomial growth / multiplicativity". Remove "λ = O(log log Y)". Label (2) and (4) heuristic. |
| E-T2.1 (odd-denominator floor) | **Accept** | Clarify what the finite certificate checks: the exact tail, or the M₁ bound. |
| E-T2.2 (carry-invariant cuts) | **Accept** (an elementary interval criterion) | None needed. The BBP τ⁺ was spot-checked. |
| E-T2.3 (s-cut retention) | **Accept the overlapping-window and ternary/BBP parts. Reject the sparse-grid bullet as written.** | Correct the sparse-grid statement (§4.2). Correct the "padding leaves valuations unchanged" bullet. Drop "Universal". |
| D-3 | **Accept** | None needed. |
| D-4 (BBP r-cut wall + ln 2 analogue) | **Accept** | Make three wording fixes (§5). D-4's BBP window is strictly stronger than E-T2.3's BBP window. Prefer D-4 when the two are merged. |

---

## 2. E-T1.1: joint carry-entropy conservation

### 2.1 Mathematics (verified)

- Conservation. With s = b^{m_d}S and r = b^{m_d}R, ⌊b^ℓ(s+r)⌋ = ⌊b^ℓs⌋ + ⌊b^ℓr⌋ + ⌊{b^ℓs} + {b^ℓr}⌋, and reducing mod b^ℓ gives the stated identity. Given (𝐑, 𝐂), the map 𝐒 ↦ 𝐗 is a bijection. The identity H(𝐗) − H(𝐒) = H(𝐑,𝐂 | 𝐒) − H(𝐑,𝐂 | 𝐗) follows. ✔
- Threshold. The proof chain is H(𝐗) ≥ H(𝐒 | 𝐑,𝐂) ≥ H(𝐒) − H(𝐑,𝐂), together with H(X^{(d)}) ≤ h₂(q_d) + ℓ log₂(b−1) + q_d ℓ log₂(b/(b−1)) (using log₂(b^ℓ − (b−1)^ℓ) ≤ ℓ log₂ b) and concavity. It is correct. ✔
- The k-summand variant H(𝐂 | 𝐑) ≤ M log₂ k is correct. ✔

### 2.2 Required corrections

1. **This is not Fano's inequality.** It is a counting bound: a window that avoids d* has at most (b−1)^ℓ values. Call it "the avoidance-capacity bound".
2. **Line 68 reverses the logic.** "An avoiding remainder only needs H(𝐑) ≥ Mℓ log₂(b/(b−1))" is a *necessary* condition for avoidance, not a sufficient one. It is also stated for the pair. **Safe form:** if every sampled window avoids d* and H(𝐒) = Mℓ log₂ b, then H(𝐑,𝐂) ≥ Mℓ log₂(b/(b−1)).
3. **Line 157 overclaims "if and only if".** Theorem 1.1 gives *sufficient* conditions only. Avoidance could be excluded by arithmetic that is not entropic. **Safe form:** "Within the entropy method, avoidance on the sample is excluded once H(𝐒 | 𝐑,𝐂) > Mℓ log₂(b−1), because H(𝐗) ≥ H(𝐒 | 𝐑,𝐂). A joint cap H(𝐑,𝐂) < H(𝐒) − Mℓ log₂(b−1) is one sufficient way to reach it." The second bullet is the sharp entropy criterion, and the first bullet implies it.
4. **Joint entropy of the core is not supplied by normality (missing caveat, load-bearing for E1).** Base-b normality of S gives the *joint* law of windows only at *fixed relative offsets*: (S^{(1)}, …, S^{(M)}) at positions m, m+L₁, … is one long block. For Ringer-style dilated starts m_d = ⌈n/d⌉, normality says nothing about the joint law. So H(𝐒) ≥ (1 − o(1)) Mℓ log₂ b is **not** available from Stoneham/Bailey–Crandall for M > 1 dilated windows. For fixed-offset windows the multi-window bound reduces to a single long window. It then adds nothing to Phase 53's single-window threshold. The "first unproved inference" row should list this as a second missing input: a lower bound on joint core entropy at the chosen sample, alongside the upper bound on H(𝐑,𝐂).

---

## 3. E-T1.2 and E-T1.3

### 3.1 E-T1.2

The proof is correct. The interior count is 1 + (b−3)Σ_{k<ℓ}(b−1)^k, where u ranges over A ∖ {b−1, d*−1}, so there are b−3 choices. The algebra gives ((b−1)^{ℓ+1} − 1)/(b−2). For b ≥ 3, interior > outer if and only if ℓ ≥ 2, because (b−1)² = b(b−2) + 1. The ratio tends to (b−1)²/(b(b−2)). ✔

**Error in the worked example (line 129).** Under the definition on line 121, V = A^ℓ ∪ (A^ℓ − 1). For b = 3, A = {0, 2}, ℓ = 2 this gives V = {0,1,2,5,6,7,8}, so the protected shifts are **{3, 4}**. The set {4, 5} is what the +1 convention gives, which suggests the script uses A^ℓ + 1. The cardinalities are unaffected, because the two sets are translates. The counts |P₂^{(k)}| = 5, 2, 1, 0 for k = 1…4 were reproduced exactly. Fix the example, or state the convention the script uses.

### 3.2 E-T1.3a

The decomposition is exact, with all terms positive. R_tern includes m = 1, so R_tern ≈ 0.693 < 1. α(3,5) is base-3 normal: Bailey–Crandall covers coprime b, c, and in any case 3 is a primitive root mod 25. Doubling preserves normality by `normal_affine_rat_iff`. ✔ The disjoint subseries 2α(3,p) for distinct primes p ≥ 5 are fine, because the sets of powers {p^j} are disjoint. **Strike or qualify** line 148, "reveals log₂ 3 bits per ternary place". It is true for the empirical ℓ-block entropy of a single window as ℓ is fixed and N → ∞. It is not true for joint dilated windows (§2.2 item 4).

### 3.3 E-T1.3b

All three countermodels are correct.
- Zero-carry: the digit sums s_j + r_j lie in {0,2} for s ∈ {0,1,2}, so no carry occurs. The empirical entropy h₂(1/3) = log₂ 3 − 2/3 is correct, and it is an *empirical* statement that uses the normality of S.
- Parity capacity model: equality is attained.
- Subsum cancellation: correct.

**Safe headline:** "For every real S there is R ∈ [0, 1/2] with S + R omitting trit 1, with zero carries. Hence no hypothesis on S alone (including normality of S or of any finite family of disjoint subseries) forces recurrence in S + R." This comes from the countermodels, not from Theorem 1.1 as line 157 says.

---

## 4. E-T1.4 and E-T2.x

### 4.1 E-T1.4 (BC-31, E_2⁴): CM claims, entropy versus nondetermination

**(1) Accepted.** η(6τ)⁴ is the weight-2 level-36 CM newform of y² = x³ + 1, and a₄(n) = c(6n+1). The claims c(p) = 0 for p ≡ 2 (mod 3), c(p) = 2a_p with p = a_p² + 3b_p², a_p ≡ 1 (mod 3), and the Hecke recursion are correct. Spot values with the stated sign convention: c(7) = −4, c(13) = 2, c(19) = 8, c(37) = −10. The bound |c(m)| ≤ τ(m)√m is correct, and the 1,035-check certificate is consistent with it.

**Hypothesis audit (correct the headline).** The executive summary and §1.2 say E_2⁴ "satisfies Ringer's integrality, exact multiplicativity, and polynomial-growth hypotheses". This contradicts the document's own pillar 1, which requires the divisor-type bound |u(n)| ≤ C K^{Ω(n)}. Since |c(p)| is unbounded on primes (up to 2√p), **E_2⁴ fails pillar 1 as stated**, not only pillar 2. Also, u(n) = c(6n+1) is not multiplicative in n. It is multiplicative along the affine progression 6n+1, and that adaptation needs its own lem:structure. **Safe form:** "E_2⁴ has integer coefficients that are multiplicative along 6n+1 and polynomially bounded (|u(n)| ≤ τ(6n+1)√(6n+1)). It fails the bounded-prime-value hypotheses (pillars 1–2) because c(p) is unbounded and sign-varying, and c(p) = 0 on half the primes is neither active (≥ 2) nor inactive (= 1)." Delete "the sharpest possible stress test … isolating the exact mechanism boundary". The failure occurs at the first hypotheses.

**(3) Entropy versus nondetermination. Reject the entropy claims as theorems.**
- *Proved, and the safe claim:* **nondetermination.** The count vector Z_t does not determine c(6(m_d+j)+1). Already two primes p ≠ p′ in the same window with c(p) ≠ c(p′) give the same count with different coefficients. So lem:structure's factorisation into ∏ a_i^{Z} × (remainder) does not exist for this u.
- *Not proved:* "H(W_t) = Ω(log N/λ⁴) bits per prime divisor" and "H(W)/(Mℓ) → ∞". First, log₂ p ≤ (log₂ N)/λ⁴ is an **upper** bound on identity information, and the window includes primes as small as λ¹². Second, the value c(p) carries about ½ log₂ p bits, not log₂ p. Third, and most important, a large *upper* bound on what a naive W must record is not a *lower* bound on the entropy of any admissible shared remainder. Extra randomness at **unshared** sites would increase the gain, not hurt it. The real defect is that lem:model and lem:var do not apply, not that some entropy provably exceeds Mℓ. **Safe form:** "If W_t records the full coefficient at each shared read offset, the lem:var cost bound O(log ν) per offset is replaced by the trivial bound ½ log₂ N + O(log log N). Multiplied by the shared-offset density ρ_div(D) ≤ C(log D)^{−1/16}, this does not give H(W) = o(Mℓ). Ringer's amortisation therefore does not transfer verbatim. No lower bound on the necessary remainder entropy is claimed."

**(2) The tail window is a heuristic necessity.** The sufficiency direction is correct: the guard width H₀ ≈ ½ log₂ Y + O(log log Y) suffices, from the τ(m)√m bound. *Necessity*, "requires H₀ ≥ ½ log₂ Y − O(1)", needs a lower bound on the size of the signed tail Σ_{j>L′} c(·)2^{−j} with probability bounded below. The claim "|c(6n+1)| ≍ √n on a full-density subset of the support" is **unproved and likely false as stated**. For composite m, |c(m)|/√m is a product of Chebyshev values in cos θ_p, which is not bounded below. For primes it holds only up to factors f(p) → ∞ (by Hecke equidistribution). Also, **remove "λ = O(log log Y)"**. The document's own constraint (the window P(λ, N) is nonempty) only gives λ¹⁶ log λ ≲ log N, so ℓ = λ² ≤ (log N)^{1/8}. The conclusion H₀/ℓ → ∞ still holds from that bound. Label (2) "method obstruction: lem:tail's hypothesis H₀ = o(ℓ) fails for the natural truncation".

**(4) Burst overlap is heuristic.** The support count X/√log X (Landau) is fine as External input. The lower bound (1/X)Σ(log₂|c| + 1) ≫ √log X needs log|c(6n+1)| ≫ log n on a positive proportion of the support, and that is **not proved**. The upper bound O(√log X · log log X) is fine. The certificate's mean of about 4 at m ≤ 3001 is a finite measurement only. **Safe form:** "Upper bound: average burst coverage ≪ √(log X)·log log X. Conditionally on |c(m)| ≥ m^{δ} for a positive proportion of the support, the coverage is ≫ √log X. So GF-04/GF-12's zero-overlap mechanism for E_2² does not apply verbatim."

### 4.2 E-T2.1 and E-T2.2

- **E-T2.1 accepted.** The prime-band reduction p S_n ≡ R(p/n) (mod p) is valid for p² > n·max h_i with p coprime to all node data. The tail bound gives R > ln 2 − 1/3 > 1/3 on (0, t₀]. On (ε, t₀] there are finitely many cells, with finitely many exceptional primes per cell. PNT then gives ≥ t₀ − ε, and letting ε → 0 gives the floor. Units: α is measured in nats per cutoff index n, and ρ = α/κ. The certificate says "exact tail < 1/3 at t = 1". If that is the *exact* tail and not the M₁ s_max^{m₀+1}/(m₀+1) bound, write so, because the theorem's hypothesis is the M₁ bound. The theorem statement remains valid with the exact tail in place of the M₁ bound (same proof).
- **E-T2.2 accepted.** The ternary tail enclosure is exact: 2/(9(N+2)) < τ < 1/(4(N+2)), with width 1/(36(N+2)). For BBP, τ⁺ = 1/((8N+9)(8N+12)) and τ⁻ = c_{N+1}/16 were spot-checked exactly for N ∈ {0, 1, 2, 5, 10, 30}, and both are sharper than Phase 59's 1/(64(N+1)²). The 50/50 and 30/30 counts are finite certificates only. The 20 trit-1 hits are finite. The final remark about grid mesh is not the reason infinitely many hits are unproved. Replace it with: "Each cut is certified separately. No uniform lower bound is proved on the distance of the head to the carry boundary."

### 4.3 E-T2.3: arbitrary s-cut claims and terminal cancellation

**Accepted parts.**
- Binary, overlapping regime: p ∈ (n_s/2, n₁], p odd, p ∤ M. Then p·Σc_rH_{n_r} ≡ 2^{n₁−p}M (mod p), with a single occurrence of k = p in each head. The bound ln den_odd ≥ ϑ(n₁) − ϑ(n_s/2) − ln|M| holds, and the threshold R < n₁/(1 + 2 ln 2) ≈ 0.419 n₁ is correct. ✔
- Ternary: the odd multiples of p are p, 3p > n_s, and the residue is 2·3^{n₁−p}M. ✔
- BBP: the window (4n_s + 3, 8n₁ + 1] with p ≡ 1 (mod 8) is correct as written. I checked the least indices for 2k+1, 8k+5 and 4k+3. This window is **strictly weaker** than D-4's window (p ≡ 1 mod 4 in ((8n_max + 6)/3, 8n₁ + 1]): it has half the prime density and a shorter interval, and it needs n_s < 2n₁. ✔
- **Terminal cancellation (M = 0):** correct and exact. Σc_r b^{n_r}x = 0 as a real number, not only mod 1. The example 2H_n − 3H_{n+1} + H_{n+2} = −1/((n+1)(n+2)) is verified by hand: the head combination equals −Σc_rτ_{n_r}, which is pure tail and carries no information about x. Keep this example.

**Rejected as written: the sparse-grid bullet (line 228).** The claim is that "every odd prime p ∈ (n_{s−1}, n_s] with p ∤ c_s … survives with v_p(den) = 1 automatically". This is false when 2p ≤ n_s, because p then occurs at k = p, 2p, … in H_{n_s}, and the Fermat-reduced sum Σ_{j ≤ n_s/p} 2^{n_s−j}/j can vanish mod p.
**Explicit counterexample:** take cuts (4, 10), c = (1, 1), and p = 5 ∈ (4, 10]. Then 2^5/5 + 2^0/10 = 13/2, so v₅(den(H₄ + H₁₀)) = 0. The same happens for cuts (3, 12) at p = 5 (exact check).
**Corrected statement:** every odd prime p ∈ (max(n_{s−1}, n_s/2), n_s] with p ∤ c_s has v_p = 1. On (n_{s−1}, n_s/2], all but O(1) primes per prime-band cell survive (by Theorem 2.1's prime-band argument applied to the single head H_{n_s}). The certificate case (20, 40) lies inside the corrected range, so it does not test the bullet.

**Padding bullet (line 234): correct the wording.** "Leaves all odd prime valuations unchanged" is false for large L. b^{−L}H_{n+L} = H_n + (terms with denominators in (n, n+L]), and these new terms add primes and can hit multiples of window primes once L ≥ 2p − n_s. **Safe form:** "M depends only on the differences n_r − n₁, so it is invariant under common padding. The theorem therefore reapplies verbatim at the shifted cuts n_r + L, with the window shifted accordingly."

**Scope of "universal / all s ≥ 2".** The conclusion is non-vacuous only when ϑ(n₁) − ϑ(n_s/b′) > ln|M|. That means bounded coefficients and span R < c_b n₁, where c₂ = 1/(1 + 2 ln 2). Unbounded coefficients or long spans give nothing. Also, a large odd denominator of the *head* says nothing about ‖Σc_r{b^{n_r}x}‖. It only rules out the small-denominator certification route. Replace "Universal s-cut prime-retention theorem" with "s-cut prime retention in the proportional window (bounded coefficients, span < c_b·n₁)". The Phase 67 two-cut result is the case s = 2. D-4 already covers the BBP and ln 2 cases with the same content, so E-T2.3 should cite D-4, or the two should be merged.

---

## 5. Orbits.md D-3 and D-4

**D-3 accepted.** The identity Σc_iy_i ≡ Kx (mod 1) when Σc_i = 0 is exact. The lifting argument and the bound δ/(2‖c‖₁) are correct. K = 0 is possible only when some |c_i| ≥ 16. For |c_i| ≤ 15 with c_r ≠ 0 the top term dominates, so K ≠ 0. **Add** this one-line fact, because it makes "nontrivial" automatic for small coefficients.

**D-4 accepted.** Uniqueness among the moduli: for k ≤ n_max, every odd modulus is at most 8n_max + 5 < 3p, so p is the only odd multiple of p that can occur. Since p ≡ 1 (mod 4), it is 8k+1 or 8k+5 with k ≤ n₁, and it is not 4k+3. Also 2k+1 = p is impossible because p > 2n_max + 1. The coefficient 16^{n₁−k}K′·(4 or −1) is a p-unit when p ∤ K′. The size estimate (8/3)n − (4/3 + ln 16)g gives g < 0.6494 n. The ln 2 analogue (p ∈ (i_max/2, i_min], g < 0.419 i_min) matches E-T2.3's binary case. ✔

Wording fixes:
1. Summary row D-4 says "p ∤ K", and the Claim says "p ∤ K′". They are equivalent for odd p. Use K′ in both places.
2. The size bound should read ≥ exp((8/3 − o(1))n − (4/3 + ln 16)g − ln(r·max|c_i|)), uniformly for g ≤ (0.649 − ε)n. Keep the coefficient-size term explicit rather than absorbing it.
3. Line 122, "It does **not** show that ‖Kπ‖ is small", should read "It proves neither a lower nor an upper bound on ‖Kπ‖. It only shows that the head combination is not a small-denominator rational." The current sentence negates the wrong direction for the reader who needs it.
4. Line 116 ("Common padding … does not change K′'s prime support in the window"): K′ is invariant, but the window moves with n. Say "the theorem reapplies at the padded cuts" (same fix as E's padding bullet).
5. Line 116, "no nontrivial bounded-coefficient relation": define "nontrivial" as K ≠ 0.

---

## 6. Safe claims (for the ledger)

- **E-T1.1:** For any finite sample of M windows of length ℓ, H(𝐒 | 𝐑,𝐂) > Mℓ log₂(b−1) (in particular H(𝐒) − H(𝐑,𝐂) > Mℓ log₂(b−1)) implies that some sampled window contains d*. Quantitatively, [H(𝐒) − H(𝐑,𝐂)]/(Mℓ) − log₂(b−1) ≤ h₂(q̄)/ℓ + q̄ log₂(b/(b−1)). *Paper proof.* Normality does not supply the joint H(𝐒) at dilated positions.
- **E-T1.2:** The cardinality formulas hold. At ℓ = 2 the ternary middle-trit protected shifts are {3, 4}. *Paper proof + finite certificate.*
- **E-T1.3:** ln 2 = 2α(3,5) + R_tern exactly, and 2α(3,5) is base-3 normal (*External input* + Kernel-verified affine lemma). For every real S there is an R with S + R omitting trit 1 and no carries. *Paper proof.*
- **E-T1.4:** The CM structure of c(6n+1) is accepted. Ringer's bounded-prime-value hypotheses fail for E_2⁴. The coefficient is not determined by prime counts (nondetermination, proved). The tail-window and burst-overlap statements are **heuristic method obstructions**, not theorems. No entropy lower bound is proved.
- **E-T2.1:** liminf (ln q_n)/n ≥ t₀ > 0 for every finite rational log representation. *Paper proof + PNT External input.*
- **E-T2.2:** The exact interval criteria hold. 50/50 and 30/30 cuts are certified. *Finite certificate only.*
- **E-T2.3 / D-4:** Retention holds in the proportional window, with span < c·n₁ and bounded coefficients. The sparse-grid version needs p > n_s/2. M = 0 (K = 0) relations carry no information. The large-head-denominator conclusion limits the small-denominator method only, and gives no bound on ‖Kx‖.

Status deltas: **zero.** `BC-08`, `BC-09`, `BC-31` and `OB-12` stay **Open**.
