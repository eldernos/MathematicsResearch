# Phase 45 Review R1 · Adversarial cross-provider audit of Wave I Tracks A, B, C, D and E

Reviewer: `claude-sonnet-5-5` (high), read-only audit at commit `c40d004`.
Audited: [w1-ab-wrap-recurrence-sol.md](w1-ab-wrap-recurrence-sol.md) with [its verifier](../../scripts/phase45_ab_wrap_recurrence_sol.py), [w1-c-collective-carry-sol.md](w1-c-collective-carry-sol.md) with [its verifier](../../scripts/phase45_c_collective_carry_sol.py), and [w1-de-order-classical-sol.md](w1-de-order-classical-sol.md) with [its verifier](../../scripts/phase45_de_order_classical_sol.py).

**Cross-provider AI review is not independent human peer review.** This audit re-derives and re-computes; it does not replace refereeing by mathematicians. I did not re-prove the cited external inputs (prime number theorem, Erdős–Turán, Apéry and Legendre-form integrality, Stoneham normality, Pillai's base-power theorem, Marcovecchio's measure) or the repository inputs GF-182, LS-01, MW-02 and the Phase 36, 43 and 44 results. No new Lean is claimed in the audited notes and none was reviewed.

## Verdict

**Sound with minor revisions**, for all three tracks and overall. I found **no Critical finding**: no false theorem, no proof gap that changes a conclusion, and no mislabelled evidence grade. I found four **Moderate** items (one dependency/scope issue in AB, one hypothesis omission in C, and two verifier-coverage issues) and a list of **Minor** items. The three verifiers pass as shipped. The Moderate items should be repaired before the results are cited as stable registry statements.

## What I checked independently

All scratch computations used exact `Fraction` arithmetic or 400-digit `mpmath` and are not committed.

- **AB.** Verified numerically (400-digit enclosures against exact rational states): the tail bounds on t_n, v_n; the identity q_n = d_{n+1} + 2c⁺_n − c⁺_{n+1}; z_n = c⁺_n + c⁻_n; the exit sign test on all four positive episodes of ln 2 up to shift 2500. Independently re-ran Theorem 2.1 on synthetic zero-runs and one-runs (e = 200, 500, 1000), and the unwrapped counts landed inside [H − s − 1, H] for both signs. Re-derived the slab argument of Theorem 3.1 and the sharpness example. Re-derived the Theorem 5.5 congruence, Fermat reduction and the 5/10/15 example (F₂ = 5/4, F₃ = 4/3).
- **C.** Re-derived the telescoping in Theorem 3, the bin bounds in Proposition 5, the valuation argument for Theorem 7 and Corollary 7a (including j − v_r(j) ≥ 2), the weights 1/2, 1/3 and 1/5 in Barrier 8 and Proposition 14a, and the constructions in Theorem 9. Checked the 1105 example (orders 4, 12 and 8 divide 1104; four representatives mod 24 avoid three primes). Checked the identity in Proposition 14 and the window densities 1/4, 1/2, 1/6 and 1/10. Compared Proposition 11a with brute-force counts of R₂-owned atoms at N = 10⁵, 3·10⁵, 10⁶ and 2·10⁶, and the two agree to within 5·10⁻⁴ (the sampled sizes are small). Confirmed that MW-02 as registered gives 1 − 1/(7¹ − 1) = 5/6 for Corollary 2.
- **DE.** Reproduced the order witness from scratch (details below). Re-derived the contrast-centering estimate of Theorem 1, the Walsh and adjacent-mean formula 2(−1)ʲ/T of Lemma 2, and the Weyl-differencing and Ramanujan-sum steps of Theorem 3. Checked the Legendre identity for |Aₙ|(ln(w/u) − Sₙ) and its sign, the recurrence and determinant, and the residue congruence pSₚ ≡ 2d/(u + w) (p = 5, 7, 11, 13 for ln 2 and ln 3 rows). Brute-forced Theorem 10 and reproduced the Machin/BBP 23-bit gain.

## Focus items

### F1 · W1-AB: the unwrapped-positions lower bound and the constant 3.376664

- **Direction of the constant.** Phase 36 states ‖D·2ⁿln 2‖ > (2ⁿD)^(−2.376664); at D = 1 this reads ‖2ᵃx‖ > 2^(−(K−1)a) with K − 1 = 2.376664, so K = 3.376664. A run of length l starting at time a forces ‖2ᵃx‖ < 2^(−l), hence l < (K−1)a and the run ends before Ka. So 3.376664 is an upper bound on the run-end multiplier and the inequality direction is correct. The Marcovecchio route is also consistent: with q = 2ᵃ, |x − p/2ᵃ| > q^(−μ) gives K = μ.
- **Slab proof.** I re-derived every step. The run containing ⌈λM⌉ starts no later than it, so e ≤ Kλ M + O(1) < ⌊Cⁱ⁺¹⌋ because Kλ < C. For the last min(h, l) positions of a piece, the endpoint distance is at least 2^(−h−1) ≥ 1/(M+1) > t_n, v_n. The pieces total at least h positions. The slabs are disjoint, and summing h = i ln C/ln 2 + O(1) over i ≤ ln N/ln C − 1 gives (ln C/(2 ln 2))·(ln N/ln C)² = (ln N)²/(2 ln 2 ln C). The exact coefficient is therefore airtight under the run-end hypothesis. Numerically 1/(2 ln 2 ln 3.376664) = 0.59278, and with the published constant 3.57455391 it is 0.56628.
- **Sharpness.** The example (zero runs [aᵢ, ⌊Kaᵢ⌋) separated by singleton ones) attains the liminf coefficient along N = aᵢ. This is sharpness for sequences obeying only the run-end bound, not for ln 2, and the note says so.
- **Exit-carry recovery.** Both signs and the exit identity hold: at a positive exit q_e = 2, at a negative exit q_e = 1. I confirmed that interior carries of a positive episode are q_n = 1, so only the exit symbol identifies the sign, as the note implicitly uses. The condition 2t_n + v_{n+1} = δ_n + δ_{n+1} < 1 needs n ≥ 1, which is where the note uses it. Boundary conventions at r_n = 1 − δ_n are consistent. The negative-wrap case is exercised only by the synthetic translated words in the verifier, and I re-checked it independently (Theorem 2.1 for s = 2).
- **Order-3 odd-denominator guard.** The guard is exactly the interval test of Theorem 5.2 with the order-3 enclosure, and the quoted counts reproduce: orders 1, 2 and 3 certify 4,199, 4,204 and 4,205 of 4,206 transitions, and 4,157 zeros and 4,031 ones.
- **Protected-prime barrier.** Proof checked. Q = L_s is coprime to all protected primes since every protected p exceeds m_*/2 ≥ s. The bound Q ≥ 2^s/(s(s+1)) is valid. The translated orbit stays on the same odd denominator because Q divides every later L_m, and p·C/L mod p is unchanged because Q is coprime to p.

### F2 · W1-C: carry-transfer identities and the ternary/binary comparison

- **Finite carry identities (Theorem 3, Proposition 5).** Rigorous as stated. The word identity, the sum identity (b − 1)Σeₙ + e_h − e_{h+N}, and the bin bounds are all exact, including the greedy convention at integers. There are no convergence hypotheses in the finite case. Boundary carries are handled by the e_h − e_{h+N} term (|·| ≤ 2).
- **Countable carry (Theorem 15, Barrier 16).** Correct. The signed fractional parts are dominated by bⁿ|Xᵢ|, the integer parts are eventually zero for fixed n, and the telescoping is then identical to the finite case. The small/non-small split gives the stated bounds. Barrier 16 shows absolute convergence and normal heads are insufficient, and the construction is valid (the gap at least halves, the heads are dyadic multiples of a normal Z).
- **Weighted resets.** The packet model is respected. A weighted packet is a finite set of seeds with rational weights, and Theorem 7, Corollary 7a and Barrier 8 are all within that model. The valuation lemma v_r(z^e − 1) ≥ 1 + v_r(e) needs r odd, which holds since h is odd. The ternary 3q-companion, the binary 2q-companion and the axis-7 5q-companion bounds follow from the mod-q reduction with q > K. Theorem 9 constructs the weights m/q, which are not q-integral, so it does not contradict Barrier 8.
- **Ternary versus binary (Proposition 14).** The identity Σₙ 2ⁿ(−1)^{k−n}C(k−1,n−1)/n = (1 − (−1)ᵏ)/k is correct (multiply by k and sum Σ2ⁿ(−1)^{k−n}C(k,n) = 1 − (−1)ᵏ). The window-density ranges 1/4–1/2 and 1/6–1/2 follow from the entry and exit formulas. The statement that a ternary carry mean alone does not detect simple normality, which needs the middle-bin statistic, is correct, and the note correctly claims no asymptotic ordering.

### F3 · W1-DE: the order witness, order extension and the Machin/BBP enclosure

- **Irrational witness 2 → 3 under X ↦ 5X.** Confirmed by direct computation of the cyclic words and of 64,000-bit prefixes.
  - 1499 = 0000010111011011₂. Its cyclic counts are uniform at lengths 1 and 2 (8, 8 and 4, 4, 4, 4) and non-uniform at length 3 (3,1,1,3,1,3,3,1). So the source has **order 2 holds, order 3 fails**.
  - 7495 = 0001110101000111₂ = 5·1499. Its cyclic 3-counts are 2 each (uniform) and its 4-words miss six of sixteen (0000, 0010, 0110, 1001, 1011, 1111). So the image has **order 3 holds, order 4 fails**.
  - With r = 1 the base-2¹⁶ digits of X are 1499 off the squares and 1500 on them, and of Y = 5X are 7495 and 7500. Since 5·1500 = 7500 < 65536 the multiplication is carry-free, and I verified 5·X_trunc = Y_trunc as integers. The squares are unbounded-gap and aperiodic, so X is irrational.
  - Empirical frequencies at 64,000 bits: X has maximal deviation from uniform of 0.002 at length 2 and 0.064 at length 3; 5X has 0.001 at length 3 and 0.063 at length 4. This matches the claim.
  - The companion order-one example (2, 12, 63, 819, s = 13r) also checks: 63 has pair counts (5, 1, 1, 5), 819 has uniform pair counts with 3-counts on only four words.
- **Minimal linear tests (Theorem 1).** The count b^(k−1)(b−1)² and the binary 2^(k−1) Walsh masks are right. The centering argument is correct: the displayed contrast equals the free entry of the centered slice because Σg_i = 0, and the error bound 3εₙ/b + (b−1)²Eₙ holds.
- **Machin/BBP and the transition theorem.** Theorem 10 is correct and sharp: boundaries at shift j have exact reduced denominator 2^(j+2), they are disjoint across j, they sit on a grid of mesh 2^(−(N+1)) for j < N, and a box shorter than the mesh contains at most one grid point. A random and adversarial brute force (N = 4, 6, 8, 10) never missed more than one certified transition. I reproduced the 23-bit gain independently: Machin with 4 terms certifies 18 bits, BBP with 4 terms certifies 16 bits, and their intersection certifies 23. The BBP bracket [Sₘ + fₘ, Sₘ + 64/(15(8m+1)16ᵐ)] is correct. The claim that the BBP enclosure contains the Machin one at equal large m is true: containment holds for all m ≥ 17 (and for odd m from 9 to 15 only), but it is not monotone and the verifier never tests it.

## Findings

### Critical

None.

### Moderate

**M1 · AB §3 · dependency and scope of the headline constant.** The coefficient 1/(2 ln 2 ln 3.376664) rests entirely on GF-182 (Phase 36). That bound is repository-internal, uses the prime number theorem as external input, and its own R3 review notes it has margins of about 4·10⁻⁷ and 3·10⁻⁵ and that the "improvement" over Phase 35 is only 3.376665 → 3.376664. It is also stronger than the best published irrationality measure restricted to dyadic denominators (μ(ln 2) ≤ 3.57455391). The note labels it **Paper proof** with the prior input "identified in §3", which is accurate, but the abstract states the constant without qualification. *Repair:* in the abstract and §3 state both constants, 0.5928 (GF-182 and PNT) and 0.5663 (published Marcovecchio only), and mark the first as depending on GF-182.

**M2 · C Theorem 7, last sentence · hypothesis omission.** The window assertion ("If U < hL and the startup terms are integral … each rational packet prefix through a shift in [Uhᵏ, Lhᵏ⁺¹) is integral") omits the reset hypothesis. Read literally it is false. Take binary, h = 3, the single seed 5 at offset 1 with weight 1, so e = 15 and U = L = 15 < 45. The startup term 1/(5·2⁵) is 3-integral, but the prefix through shift 15 contains 1/(15·2¹⁵), which has a 3 in its denominator. The intended hypothesis is v_r(S_r) ≥ kv_r(h) for each r | h (or S_r = 0 for all-layer windows). *Repair:* add that hypothesis to the sentence; the proof already uses it.

**M3 · D/E verifier · asserts can be silently stripped.** The D/E verifier relies on bare `assert` and has no `__debug__` guard. I ran `python -O scripts/phase45_de_order_classical_sol.py` and it prints `Phase 45 D/E exact-arithmetic certificates passed.` without checking anything. The AB verifier raises under `-O`, and the C verifier uses an explicit `check()` that raises regardless. *Repair:* add the same guard as AB (or use `check`-style raising).

**M4 · Verifier coverage gaps.**
- AB barrier replay uses start 128 and length 32 (checking q > 2³³ and nine protected primes) rather than the theorem's H = ⌊m/3⌋ ≈ 40 and m_* = m(j + H). The theorem's inequality Q > 2^H holds (2⁶⁰/3660 ≫ 2⁴⁰), but it is not what the replay checks.
- AB Theorem 2.1 is replayed only for zero-runs (s = 1). The one-run cost (s = 2, negative wrap) is not replayed; my independent run confirms it.
- C `native_weights` contains a tautological check (`term*weight + term*(1-weight) == term`); the large-prime obstruction is replayed only at three fixed primes (127, 131, 137), not at its stated threshold q > max(B, K, BWK·K!).
- DE does not replay containment of the Machin box in the BBP box (true only for m ≥ 17 plus odd m 9–15), and the gain search stops at m = 15.

These are coverage weaknesses, not errors; each tested instance passes.

### Minor

- **AB.** Marcovecchio's bound is an exponent (μ ≤ 3.57455391), so K = μ + ε; harmless since Theorem 3.1 takes C ↓ K, but say so. The interior carries of an episode are 1 for either sign, so only the exit identifies it, as the proof uses; say so in the statement. Theorem 4.1's last sentences ("this cancellation leaves their difference to be estimated") are vague. Symbols u, v are reused for phases (§1), tail bounds (Theorem 5.2) and logarithm arguments (Theorem 6.2). In Barrier 2.2, stage k begins after about 2(k−1)·2^((k−1)²) positions, not exactly 2^((k−1)²) (the note's lower bound is fine).
- **C.** Corollary 2 lists seeds 2ʲ for j = 1 and j ≥ 4 but omits j = 2 (seed 4, which is also in R₃ and a single normal ray); true as stated, but unexplained. Theorem 7 should say that the weights must be integral at each r | h; Corollary 7a covers the general case.
- **DE.** "The image omits 0000" understates the 5·1499 case (six 4-words are missing). The adjacent Walsh mean of R = Σ1/(2^(2ʲ) − 1) and F = 1 − R is stated to lie in [−1/8, −3/32]; the proof handles dyadic cyclic prefixes, while numerically the means over all N ≤ 65,535 are −0.1126 to −0.1150, so the statement should specify dyadic prefixes or limsup/liminf. Apéry's integrality of the ζ(2), ζ(3) forms is classical and should be labelled **External input** beside the PNT remark. Shift conventions differ across notes: AB counts shifts 1…N, DE (Theorem 10 and the verifier) counts 0…N−1; both are internally consistent, but a cross-reference line would help.

## Evidence-label audit

- **AB.** Numbered results are correctly **Paper proof**; Theorem 3.1's application uses GF-182 and PNT (**External input**) and is so identified. The §4 necessary-and-sufficient estimate, the lower-density hypotheses and "D⁺ < 1 equivalent to positive lower transition density" for the actual logarithm are correctly **Conditional**/**Open**. §7 is a **Finite certificate**.
- **C.** **Paper proof** items are consistent. Corollary 2 identifies base-power equivalence as **External input**. The native-carry and uniform-estimate statements are **Conditional**/**Open**, and the note explicitly says the fixed-packet Q argument does not extend to the full R₂ shell aggregate. §7 is a **Finite certificate**.
- **DE.** Theorem 3 identifies Erdős–Turán as **External input**; the classical-constant approximants identify the PNT. All sheets in §6 are **Conditional**; the notes make no benchmark-status change, consistent with the benchmark rule.

## Overall

All three notes are mathematically sound as stated, with correct directions, quantifiers and boundary conventions in the places I attacked. The required repairs are textual (M1, M2) and verifier hardening (M3, M4). Cross-provider AI review is not independent human peer review.
