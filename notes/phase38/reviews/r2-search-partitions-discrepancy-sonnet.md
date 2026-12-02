# Phase 38 R2 cross-provider review of Sol's Tracks B/C/F1–F2, D and E

Reviewer: `R2-Sonnet` (Claude Sonnet 5.5, high effort). Reviewed base: `a5c36bf`. Review date: 2026-12-01.

**This is cross-provider AI review. It is not independent human peer review.** It does not change any benchmark status.

Reviewed artifacts (line numbers below refer to the reviewed base):

| Track | Note | Script |
|---|---|---|
| `W1-BC-Sol` | [w1-search-log-pi-sol.md](../w1-search-log-pi-sol.md) | [phase38_search_log_pi_sol.py](../../../scripts/phase38_search_log_pi_sol.py) |
| `W1-D-Sol` | [w1-partitions-sol.md](../w1-partitions-sol.md) | [phase38_partitions_sol.py](../../../scripts/phase38_partitions_sol.py) |
| `W1-E-Sol` | [w1-discrepancy-remainder-sol.md](../w1-discrepancy-remainder-sol.md) | [phase38_discrepancy_remainder_sol.py](../../../scripts/phase38_discrepancy_remainder_sol.py) |

## Verdict

**ACCEPT WITH REPAIRS: 0 Critical, 2 Moderate, 11 Minor.**

No headline theorem was falsified. Every exact identity, count and certificate I re-derived independently held. The two Moderate findings are one false displayed vector (with the matching replay array) and one under-specified proof step in the joint eight-constant paragraph. All repairs are local. No evidence label needs to be strengthened. The one label that should be weakened is the eight-constant joint-uniformity paragraph (F2 below).

## 1. Replay (all three scripts)

Commands: `python -B scripts/phase38_<name>_sol.py` from the worktree root. Output was compared line by line with the numbers quoted in each note.

| Script | Exit | Final line | Match to note |
|---|---|---|---|
| `phase38_search_log_pi_sol.py` | 0 (3.5 s) | `PASS: 25 log vectors, 93 clock vectors, 2 formal matches, 2196 prime congruences, 120 gap boxes, 79560 factorial exclusions, 71712 geometric exclusions` | counts 13/9/3/0/0; 25/2/17/17/2/15/15; 2,196; 120 boxes with 64/42/35/42/42; 79,560; 71,712 all match |
| `phase38_partitions_sol.py` | 0 (0.3 s) | `All Phase 38 partition certificates passed.` | span 21 at horizon 24; 22→21 at horizon 28; 346795/134217728; width 23 vs 22 and five carry merges; 693; 27 bits; 65,528 all match |
| `phase38_discrepancy_remainder_sol.py` | 0 (5.1 s) | `PASS: 36,072 exact checks (integer and Fraction arithmetic)` | the note quotes no counts. Seven check families (14,067 / 296 / 603 / 13,443 / 2,712 / 2,336 / 2,615) sum to 36,072 |

**Zero-float discipline.** I ran an AST audit. It found no `float` constants and no `float()`/`complex()` calls in any of the three scripts. I then ran all three under an AST rewrite that wraps every `/` and `**` and records any float or complex result. No float arose at runtime. All three use only `fractions`, `itertools`, `math` integer functions and `functools`. The note-1 Python script's float-free claim is confirmed.

No Lean file was changed by these tracks, so no `lake build` was run. The Python scripts are stdlib only and were run locally.

## 2. Independent verification performed

All of the following were recomputed with my own code (not the authors' helpers), using `mpmath` at 60 digits or exact `Fraction`/`sympy` arithmetic.

- **Hexadecimal clock.** The eight basis vectors were rebuilt from the complex-power formulas. Determinant ≠ 0 and the kernel is spanned by K = (−8,8,4,8,2,2,−1,0). C₁(K) = 0 and C₁(A) = π to 60 digits. The fibre counts H = 8, support ≤ 7 are 25/2/17/17/2/15/15 and match. The identities ReO(z) = ¼ln5, ImO(z) = π/4 − θ/2, O(t)/t = √2 ln(1+√2) and ImO(it)/t = √2 ψ hold. C₂(−2K) = π² and the Li_s(1/2) even-slot embeddings hold.
- **Ladders.** (36,−36,−12,6) gives π²; (4,−6,−2,1) gives ln²2; the two cubic ladders give the stated ζ(3)/π²ln2/ln³2 values; and ζ(3) = (8/7)(L₃ + L₁L₂ + L₁³/3). Broadhurst's 24-slot array reproduces 672ζ(3) to 50 digits, and its units at the eight reduced residues are signed powers of 2.
- **Bellard.** The derivation in §3 (−256 arctan(1/7) + 512 arctan(1/2) = 64π, with the shared 128 arctan(1/32) cancelling) is correct.
- **Log search.** My brute force over atoms 1 ± 2⁻ᵏ (k ≤ 4), coefficient height ≤ 2, support ≤ 3 gives 13/9/3/0/0 for ln 2, 3, 5, 10, 11.
- **Gap exclusions.** Both a phase computation and an explicit late-window site-ratio computation reproduce 120 boxes and 64/42/35/42/42.
- **SY-15 reconstruction.** Exact preperiod a and least eventual period lcm(t, ord_{u₀}2) were checked for every odd d ≤ 399. No exception.
- **OP-19.** k(p) ≤ ⌈3√(4p−3)⌉ holds for every prime 41 ≤ p < 1500, and the local minima k(p) at p = 5, 7, 11, 13, 41 are 2, 6, 4, 3, 4.
- **OP-21 and OP-22.** The congruences Σ 1/(j2ʲ) ≡ q_p(2) and Σ 1/(j²2ʲ) ≡ −q_p(2)²/2 hold for all primes 5 ≤ p < 300. The OP-22 identity −log(1−x) = Σ(−1)ᵏ⁻¹H(xᵏ)/k and the tail sign/size bounds hold at x = ½ for K = 3, 4, 5, 8.
- **OP-13.** The orbit discrepancy of Z₃/3 tends to 2/3. For Z₅/5 a scan over a window of 241 cutoffs returned values between 0.1995 and 0.5300, consistent with liminf 1/5 and limsup 8/15.
- **Partition certificates.** The D6 numbers (693, 27-bit numerator, 2¹²U₁₂ > 10, the five-prime example G = {5,10,14,21,28}, the d = 105 ray, {5,8,10} → 7/2¹⁰) and the 346795/2²⁷ mass identity were all recomputed exactly.
- **Discrepancy.** The sharp-translation identity max |D_N(x+z) − D_N(x)| = 1 − D_N(z) was tested exactly on 300 random rational cases, with 0 violations. The note's N = 6, z = 1/64 example has τ = 77/192 = 15/64 + 1/6, so the stated inequality is an equality there. The Lambert, divisor-filter and gauge identities, the shift identity P_m(q) − P_m(q³)/3 = q^m/m, and A + B + C = 5/8 are exact.
- **Lean cross-checks.** `sharp_translation`, `sharp_translation_isGreatest`, `discDist` (= 1 − D(x−y)), `discDist_triangle`, `finite_necessity'`, `component_binary_normal`, `ordered_sum_binary_normal`, `three_component_resonance` and `erdosBorweinPlus_eq_sub` exist. The unique-maximal-2-adic-valuation argument is exactly what `finite_normal_iff`/`ordered_phase_ne_zero` need, so the nested CR-07 claim is sound at the paper level.

## 3. The ten §11 criteria

| # | Criterion | B/C/F1–F2 | D | E |
|---|---|---|---|---|
| 1 | Exact equality | Pass, except F1 | Pass | Pass |
| 2 | Summation and convergence | Pass | Pass | Pass |
| 3 | Term counting | Pass | Pass | Pass |
| 4 | Positive vs signed weights | Pass | Pass; scope explicitly limited (D6, last paragraph) | Pass |
| 5 | Template hypotheses | Pass, except F2 | Pass | Pass |
| 6 | Radix | Pass | Pass | Pass |
| 7 | Finite vs infinite transfer | Pass; §7 is explicit that only finite approximants are jointly uniform | Pass; finite certificates do not claim asymptotics | Pass; moving-cutoff counterexample is the sharp statement |
| 8 | Barrier conflicts | None found | None found | None found; consistent with the full-language union-bound barrier (`docs/atlas/barriers.toml`, line 1170) |
| 9 | Novelty | No overlap beyond what §8 delimits | Reconstructions of SY-10, SY-15, OP-11, OP-13, OP-19–22 are labelled as such | Reconstructions are labelled; new items are the aggregation, the K_b ⊊ D_b modulus and the nested/packing results |
| 10 | Priority | BBP, Bellard, Broadhurst, Baker, Zeilberger–Zudilin and others credited; see F9 | Credited | Rauzy, Doty–Lutz–Nandakumar and Bergelson–Downarowicz are External input and credited |

Notes behind the table.

- **Criterion 1.** F1 is the only false displayed equation I found.
- **Criterion 5.** The SY-17 hypotheses were checked for the schedule 4n!, with the primes 3, 5 and radices 2, 4. Condition 1 (nₖ₊₁/nₖ → ∞) holds, and condition 2 holds by lifting the exponent: v_p(b^{4n!} − 1) = v_p(b⁴ − 1) + v_p(n!). Both ord_3 and ord_5 of 2 and 4 divide 4.
- **Criterion 6.** In note 1 §5 the Stoneham series Tᵤ in radix bᵘ is normal in radix b when gcd(b, c) = 1. The exclusion argument itself uses no normality.

## 4. Findings

### Moderate

**F1 (Moderate). The second π-minimizer is displayed with a wrong entry, and the replay tests the wrong array.**

- Location: note 1 lines 157–158, "At h = 1/2 classes 3,7 survive and the vector is (0,4,2,2,0,0,−1,0)". The hard-coded array is also in `phase38_search_log_pi_sol.py` line 296 (inside `prime_mask_region`).
- Diagnosis: A + K/2 = (4,0,0,−2,−1,−1,0,0) + (−4,4,2,4,1,1,−½,0) = **(0,4,2,2,0,0,−½,0)**. Slot 7 is −½, not −1. Numerically C₁(A + K/2) − π = 3·10⁻⁶¹, while C₁ of the displayed vector minus π is −0.0736009673…, so the displayed vector is not a representation of π. The odd entries (0,2,0,−½) computed two lines earlier from the formula (4−8h, 4h, −1+2h, −h) already imply this.
- Effect: the conclusion (classes 3 and 7 survive and 1 and 5 vanish) is unaffected, since slot 7 is nonzero either way. But the 2,196-congruence replay is advertised as covering "three fixed slot arrays", and its second array is not A + K/2. It verifies only the residue formula for that array. It does not check that the array is the second π-minimizer, so the replay supports the paper statement less than claimed. (The third array in that loop is −2K = (16,−16,−8,−16,−4,−4,2,0) and is correct.)
- Repair: change line 158 to `(0,4,2,2,0,0,-1/2,0)` and the script to `Q(-1,2)` in slot 7. Add a `require` that the array equals `tuple(a + Q(1,2)*k for a, k in zip(pi_vector, kernel))`, where `pi_vector` and `kernel` are the values already built in `first_order_region`. That ties the array to the π fibre and would have caught the error.

**F2 (Moderate). The eight-constant joint-uniformity paragraph relies on an extension of SY-08 that is only sketched.**

- Location: note 1 lines 526–557. Compare the lines 507–524 application of SY-08, which cites only SY-08 and "the finite compatibility lemma".
- Diagnosis: for the individual constants the cited finite compatibility theorem (`notes/phase18/summation.md` line 11) applies. Each ray carries one order s per slot and coefficients cᵢ/pᵢ^{sj}, and it states that different orders on different rays are allowed. The joint eight-dimensional vector needs more. A nonzero integer combination of the eight arrays puts mixed orders (1, 2 and 3) on the same ray with the same weight, so the scalar series on a ray has coefficients Σₛ aₛ p^{−sj}. The note says "This extends the fixed-support proof of SY-08 to multiple orders on one ray" (lines 546–548). It then compresses the verification of the fixed-support theorem hypotheses (`NormalityChecker/SmoothOrbit.lean#L207`) into three sentences: the unique deepest pole, an O(log N) site count, and "polynomially bounded" shifted denominators. The pole-depth comparison itself checks out: orders compare as s·(n+v_p(r)), so the top order at the last index is unique. What is missing is an explicit statement of the hypotheses, in particular coefficient growth per site, the real-tail condition for mixed orders, and what "sufficiently late" means: an m₀ such that the first m₀ rays meet every active slot of the lifted arrays, uniform over all combinations. The coefficient of the chosen ray can also be divisible by the ray's own fresh prime pᵢ for a combination with large integer coefficients. This is harmless for each fixed combination (the depth s_*(n_max + v_p(r)) − v_p(A) → ∞ along the orbit), but should be said.
- Repair: either (a) state a lemma "mixed finite-order SY-08" with the hypotheses of the fixed-support theorem verified, including the uniform m₀, or (b) relabel the paragraph "Paper proof (sketch; extension of SY-08)" and keep the joint statement out of any registry entry until (a) is done. The individual-constant statements at lines 507–524 are not affected.

### Minor

**F3. Base-commit reference.** Note 1 line 3 says "Base commit 780f4fb"; the review base is `a5c36bf` (the other two notes state none). Update or drop the line.

**F4. "Phases 1 ≤ x₁ < ⋯ < x_k < c" is not literally integral.** Note 1 lines 295–296. For u ≥ c not divisible by c (for example u = 4, c = 3) the reduced phase is the rational u/c^{⌊log_c u⌋} = 4/3. The script (`gap_ratio`, lines 362–374) and the criterion are correct because they divide by c repeatedly in ℚ. I confirmed that the explicit site-ratio computation agrees. State "x ∈ ℚ ∩ [1, c)". "Phases from 1–4 before alias reduction" (line ~390) should say the same.

**F5. External exponent for θ is uncited.** Note 1 lines 342–343: "A published bound below 12 applies to θ" is attached to a link without the numerical value. I could not verify it. Quote the exponent. It is not used in any certificate (the θ box counts are not among the five cutoffs 4, 6, 8, 6, 6).

**F6. Equality of computable reals is standard.** Note 1 lines 428–448. That equality of computable reals is co-c.e. complete (Π⁰₁-complete) is classical; the halting-pulse reduction is a fine illustration but should be marked as folklore rather than as new, and the distinction from BA-02 (stated correctly) kept.

**F7. Weighted-transfer example is ambiguously phrased.** Note 3 line 79: "For example at fixed z = 1/(b+1) the dictionary has at most two words … If π_max ≤ C/M then A ≥ (1−q)√(M/C), so this upper-bound method gives no vanishing error from such a dictionary." The first sentence describes a bounded (good) dictionary; the second is a general statement about flat dictionaries (it follows from √π ≥ π/√π_max). Both are true and the inequality is consistent with Phase 37's registered form, but the paragraph reads as a conclusion about z = 1/(b+1). Split into two sentences.

**F8. Kernel-verification scope for the Lambert identity.** Note 3 lines 5, 188, 200. The Lean theorem `erdosBorweinPlus_eq_sub` (`Phase22Cores.lean` ~line 1345) is for integer `b ≥ 2`. The note states E₊(Q) = E(Q) − 2E(Q²) for real Q > 1 and labels the named declarations Kernel-verified. The identity extends trivially termwise, but label it "Kernel-verified for integer Q; real Q by the same one-line algebra". Line 5's phrase "cyclotomic deductions" is a leftover from the Phase 37 text and should be removed or explained.

**F9. Lean anchors.** Note 3 line 21: `finite_necessity'` is at `AdditionSpectrum.lean` line 260; the link anchor `#L248` is the unprimed `finite_necessity`. `SharpTranslation.lean#L343` is one line below the theorem header (line 342). Cosmetic.

**F10. External results used without replay.** Note 3 lines 131 and 115. The Bergelson–Downarowicz product example (nowhere continuity of real multiplication in ρ₂ and d₂) and Rauzy's identification of the dimension-zero class cannot be replayed from this repository. They are labelled External input, which is correct. Please cite theorem numbers, and state precisely what the cited construction provides (a pair u = xy, v = 1/y ∈ K₂ with normal product). I did not verify the text of arXiv:2506.12929.

**F11. Reconstructions in note 2 §D1 are not covered by the replay script.** Note 2 lines 11–29. The script certifies the finite optima, the selective-cancellation examples, the unfinished-mass numbers and the factorial counts. The reconstructed statements (SY-15 periods, OP-13 numbers 2/3, 1/5, 8/15, OP-21 congruences, OP-22 tail bounds) are not replayed there. I replayed them independently and found no error (see §2). Either add short checks or state in the Reproduction section that §D1 reconstructs earlier results and is not part of the replay.

**F12. Support bound "m = 7" in the hexadecimal certificate.** Note 1 line 136 and `first_order_region`. The support condition ≤ 7 is not vacuous in general (slot 8 of the canonical vectors is nonzero for ln 2 and ln 10, though it is zero for ln 3, ln 5, θ and π, and K₈ = 0), and my independent count applies it and agrees. Worth one sentence saying that slot 8 is a kernel-free coordinate (K₈ = 0), so the support constraint can cut fibres only through the other coordinates.

**F13. Informal phrasing in note 3 line 97.** "Reversing the signs of these rational terms gives a sum of deterministic terms with normal sum y and both finite-state dimensions one." Each term dᵢb⁻ʲ is a radix rational, so "deterministic" here means only "explicit". The statement is fine as written for the intended purpose (no digit restriction from rationalization) but should say "explicit radix-rational terms".

## 5. What I specifically stress-tested and found sound

- **Fermat-plus exclusion (note 1 §1).** Pairwise coprimality of Fⱼ = 2^{2^j} + 1 and the primes outside {2, 3, 5} for j ≥ 2 give the constraint λ₂ + λ₃ + 2λ₅ = 0 for the residual atoms 3/2 and 5/4. It excludes ln 2, 3, 5, 10 at arbitrary height and support. The Hermite–Lindemann step for the rational constant is correct.
- **Hexadecimal completeness (note 1 §2).** The Q-independence of {ln 2, ln 3, ln 5, θ, π, √2 ln(1+√2), √2 ψ} together with 1 follows from the stated norm argument (unit of absolute norm 1, traces 2/3 and 6/5 for the Gaussian ratios) and Baker's theorem. The odd-slot sign pattern (+−−+), (++−−), (++++), (+−+−) is orthogonal, so the eight vectors are a basis. The fibre of π is exactly A + ℚK.
- **Top-band prime survival (note 1 §3).** The unique-site argument, the PNT-in-progressions count (N + o(N) per retained class, 2N + o(N) minimum), and the general order-s₀ bound s₀L/(φ(L)j₀(j₀+1)) hold. The "exactly two minimizers, complementary classes" claim is correct (h = 0 retains classes 1, 5; h = ½ retains 3, 7).
- **Sparse-template exclusion (note 1 §5).** μ(X) ≥ G/d for any irrational value of a degree-d rational polynomial, and the multi-clock count test c_ᵢ ≥ g^m, are correct and need no normality. The five cutoffs (4, 6, 8, 6, 6) are strict upper bounds for the cited irrationality exponents (3.5745, 5.125, 7.103, 5.095, 5.5139). I used these from memory of the cited papers and did not re-fetch them.
- **Entropy budget (note 1 §7).** Σ_{m∈I}(1 − D(z_m)) ≤ 1, D(z_m) ≥ 1 − d(x), and the sharpness example are correct as derived from the block-entropy inequalities and joint uniformity of the difference tuple. The nonzero-combination argument (take the last index with nonzero n_j; the coefficient of the component block (m_{j−1}, m_j] equals n_j) is right.
- **Global positive partition (note 2 D3).** The unit-translation argument, the positions-≤ dh − 1 bound, d(j+1) ≤ j + d2ʲ via j + 1 ≤ 2ʲ, and the final M_N ≤ N2^{N−1} are correct. The (1 − o(1))N log₂N lower bound follows from the exceptional-prime count O(2ᵏk/log Y) against ≫ X/log X primes. The bound applies to every positive partition; the upper bound is for the constructed one, as the note states.
- **Selective retention (note 2 D5).** The CRT criterion with the exact-depth condition, the Z/3 × Z/5 counterexample, the polylog-ray partition, and the BBP slot residues (7 and −5 proportionality classes) are correct.
- **Generalized factorial obstruction (note 2 D7).** The tie analysis at p | M − 1 (residues 1 or M + 1 ≡ 2), the use of Størmer for consecutive S-smooth pairs, and the exceptional S = {2,3} pair {3,4} (value 5/24) are consistent with SY-15.
- **Finite and countable aggregation (note 3 §§1–2).** The chain |D_N(x) − D_N(y)| ≤ τ_N(P_J + R_J) ≤ Σ τ_N(z_j) + τ_N(R_J), the orbit and real-tail estimates (including the constants in the choices of m), the sparse collective support bound and the N^{σ−1} log N rate hold. The explicit de Bruijn normal number has D_N = O(N^{−1/2}).
- **Moving-cutoff counterexample (note 3 §2).** The mixture computation D_N(y + P_{J(N)}) → c and τ_N(R_{J(N)}) → 1 − c is correct, including the endpoints c = 0 and c = 1.
- **K_b ⊊ D_b and the modulus (note 3 §3).** The carry inequality, the d_b pseudometric, the rational test for K_b (reduced denominator divides bʲ(b−1)), the two-cycle example (circular separation min(2/(b+1), (b−1)/(b+1))), the quantitative bound (h₂(t) + t log(b−1))/log b and the incomparability statements are correct.
- **Nested and packing results (note 3 §4).** The two-remainder obstruction, the pairwise-sum packing bound mε/2 ≤ Σrᵢ and the CR-07 nested family follow. For the family y_j − y_i the index set {m : 3 ∤ m, 2ⁱ < m ≤ 2ʲ} has 2ʲ as its unique element of maximal 2-adic valuation, which is exactly the hypothesis that makes every cell coefficient nonzero.
- **Collective cancellation (note 3 §6).** The three-component example, the arbitrarily-many-component construction over powers of two and the Lambert and divisor-filter identities are exact.

## 6. Recommended disposition

1. Repair F1 (note 1 lines 157–158 and the script's line 296, plus an explicit tie to the π fibre). Re-run the script. The counts in the PASS line will not change.
2. Repair F2 by adding the mixed-order lemma or downgrading the label of note 1 lines 526–557 to a sketch.
3. Apply F3–F13 as editorial changes; none changes a result.
4. No change to any registry status, benchmark status or evidence label is warranted by these three tracks beyond F2's label downgrade for the joint paragraph.

This review is a cross-provider AI check against a different model family. It is not independent human peer review, and it should not be cited as such.
