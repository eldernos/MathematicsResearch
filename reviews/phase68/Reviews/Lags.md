# Review of the lag-spoof, window-failure and multiplied-series chain (B3 + C/Inert)

> Review of an earlier draft. The final proof files and decision ledger record which corrections and constants were adopted. Scratch tests in reviews are supplemental only. See [the decision ledger](../Claims.md).

> Internal AI review of an earlier draft. Later corrections, strengthened constants and final Hail evidence supersede preliminary observations. See [the decision ledger](../Claims.md).

Dated 2026-12-14. Reviewer: Claude Sonnet 5.5, internal AI review. This is not independent human review. Scope is the chain below. I read `B/Prediction-theory.md` §4.2 and `C/Inert.md` in full. I did not re-audit the proof of the fixed-multiplier theorem line by line. My own checks are exact-integer Python scripts in the session scratchpad, not copied into the package. Labels: **Paper proof**, **Finite certificate**, **Finite measurement**.

## 0. Verdict

1. **The earlier denial is false asymptotically and your counter-construction is correct.** The correction is below (§1). The statement "K ≤ 2 exactly" in `Prediction-theory.md` §4.2(3) and ledger row B3-lag must become "K ≤ 3, asymptotically".
2. **The general minimax formula is correct (§2).** The lower bound is an averaging argument and the upper bound is the stated mixing. I verified the mixing exactly for seven (q,K) pairs.
3. **The window lemma is correct and sharp (§3).** The bound is: failing windows ≤ H + 8C_d. The constant 8 is attained at C_d = 1 and C_d = 2. Exhaustive for all ternary words of length ≤ 12.
4. **The multiplier is 40 and the indexing is right (§4).** Exact identity checked. The exponents 1/6 (√2) and 1/10 (φ) follow from `C/Inert.md` "Fixed multipliers" **provided** that paragraph is correct. It is the least-audited load-bearing step. Its p = 2, a = 0 instance passes my numeric test, and the a ≥ 1 iteration is sketch-level.
5. **The conclusion "H = o(N^α) along unbounded cuts ⇒ every ternary digit recurs" is correct as a conditional (§5).** It is only a conditional. It covers quadratics only, so it does nothing for e or 2e. Its real content is a sign-type condition, and the exponent α is nearly irrelevant for applications (§6, §7).
6. **Optimization (§6):** (i) for digit 1 in √2 the exponent improves to 1/5 by halving, since all tail coefficients are even; the overall guarantee stays 1/6. (ii) Windows of length L ≡ 2 (mod 4), L ≥ 6, avoid the 5-loss for φ and give exponent 1/6, but those windows are not at a tie, so the arithmetic theorem adds nothing there. (iii) The exponent loss is real only in the method, not necessarily in truth. **A prior-art check against Bailey–Borwein–Crandall–Pomerance is needed (§7).**

## 1. The spoof: the earlier denial is false asymptotically

Blocks. 0022 repeated: lag-1/2/3 agreement frequencies (1/2, 0, 1/2). 02 repeated: (0, 1, 0). Mixing in length ratio 2:1 gives (1/3, 1/3, 1/3) exactly in the limit. Both blocks omit the trit 1.

Why the earlier argument fails. The window-variance step does give "every 4-window balanced in the limit", i.e. density 1 of balanced windows. It does not give "hence period 4". Two overlapping balanced windows force d_{j+4} = d_j only where both are balanced, and each junction between orbits costs O(1) unbalanced windows. Period 2 divides period 4, but 0022·0022·0202 has the unbalanced window 2202 at the junction. The exhaustive "no 4-periodic word works" is a statement about exact periodic words, which is not what the lag-limit question needs.

Numeric check (**Finite measurement**, constructed sequence): blocks of 8i digits of 0022 and 4i digits of 02, i = 1, 2, …. Lag agreements at N = 200000: 0.33347, 0.33306, 0.33529 for lags 1, 2, 3, and 0.9964 at lag 4. Finite blocks give "→ 1/3", not "= 1/3" at every prefix.

Two precise remarks for the ledger.
* The limit is along prefixes only if block lengths are o(N). For this test H(N) = 24, 80, 256, 364 at N = 10³, 10⁴, 10⁵, 2·10⁵, which is O(√N). With geometric blocks and cuts at stage ends, H = O(log N) along cuts.
* A purely 4-periodic balanced sequence has H = 0 for every N, and omits a digit. So **no abstract inequality on H can force recurrence at the tie.** Any such implication must come from arithmetic. This is the right framing of the chain, and it should be said explicitly in the report.

## 2. General minimax (accepted, Paper proof)

Setup. q allowed symbols, lags 1,…,K, L = K+1, and P_k the limsup lag-k agreement frequency. Let m(L,q) = Σ C(n_i,2) for the balanced composition of L into q parts. Claim: min over sequences of max_{k≤K} P_k = m(L,q)/C(L,2) =: θ(q,K).

* **Lower bound.** Averaging over sliding L-windows gives Σ_k (L−k)P_k ≥ m(L,q) (each window has ≥ m equal unordered pairs, and the lag-k pair counts occur in L−k places). The weights (L−k)/C(L,2) sum to 1, so max_k P_k ≥ θ. Boundary losses are O(K).
* **Upper bound.** Take a balanced assignment f on ℤ/L and use the periodic orbit s_j = f(j mod L). Its lag-k agreement is the cyclic equal-pair count at shift k. Average over all permutations of positions: for each k = 1,…,K the expected agreement is Pr[f(a) = f(a')] for a uniformly random pair of distinct positions, which equals m/C(L,2). Concatenate long blocks of the L! permuted orbits, in equal weights, with block lengths o(N). Then P_k → θ for every k.
* **Finite certificate:** the exact average over all L! permutations equals θ in all seven tested cases, each at the exact value: (q,K) = (2,2): 1/3; (2,3): 1/3; (2,4): 2/5; (2,5): 2/5; (3,3): 1/6; (3,5): 1/5; (3,6): 5/21. (2,7) was skipped because L! is too large.
* For q = 2, L even: θ = (L−2)/(2(L−1)), which matches the Lag lemma. Values: K = 1: 0. K = 2, 3: 1/3. K = 4, 5: 2/5. K = 6, 7: 3/7.
* Tie with the normal value. A normal sequence in q+1 symbols has lag agreement 1/(q+1). For balanced windows L = qt, θ = (t−1)/(qt−1), which equals 1/(q+1) iff t = q, so L = q². For ternary (q = 2), L = 4 is the unique rigid tie. K = 2 also has θ = 1/3 but its minimizers (2,1) windows have two different sums, so they are not rigid (no constant baseline).
* For K ≥ 4 the threshold exceeds the normal value by a constant, so omission is excluded by an ordinary correlation bound. That bound needs no arithmetic theorem (§6).

## 3. The window lemma (accepted, Finite certificate + Paper proof)

For a 4-window with symbol counts (n₀,n₁,n₂), e(w) = Σ C(n_i,2) − 2. Windows without d have e ≥ 0, with e = 0 iff the counts are (2,2) on the other two symbols. Windows containing d have e ≥ −1, with equality for (2,1,1). Each occurrence of d lies in at most 4 windows. Hence #{windows containing d} ≤ 4C_d, and Σ over windows without d of e ≤ H + 4C_d, so the number of imbalanced windows without d is ≤ H + 4C_d. Total failing windows F ≤ H + 8C_d. This is correct.

* **Exhaustive check:** all ternary words of length 4 to 12 and all d. F ≤ H + 8C_d always, and max(F − H) equals 8 at C_d = 1 and 16 at C_d = 2. So the constant 8 is sharp, and no better uniform constant exists.
* H can be negative; that is consistent, because F ≤ H + 8C_d then forces H ≥ −8C_d whenever d is eventually absent. If C_d = 0 then F ≤ H.
* Sparse series. Let Y_j = σ_j − B with σ_j the 4-sum of d_j,…,d_{j+3} and B = 2(3−d). Then Y_j = 0 on good windows, so supp(Y) ≤ F + O(1). Windows containing d may also have σ = B, which only helps.

## 4. The multiplied series (accepted for 40; exponent conditional on Inert)

**Identity (Finite certificate, 50 random digit strings, exact `Fraction`).**
Σ_{j≥1} (σ_j − B)3^{−j} = Σ_i d_i · c_i − B/2 with c_i = Σ_{j=max(1,i−3)}^{i} 3^{−j}. For i ≥ 4, c_i = 3^{−i}(1+3+9+27) = 40·3^{−i}. For i = 1, 2, 3, c_i = (3^i−1)/(2·3^i), finitely many terms in ℤ[1/3]. The baseline term is B/2 = 3−d, an integer. So Y(1/3) = 40y + t with t ∈ ℤ[1/3], and t is absorbed into finitely many coefficients with integer values. The multiplier 40 and the indexing are correct. (A shift of indexing multiplies by a power of 3, which is a unit at 2 and 5 and changes nothing.)

**Valuations.** M = 40 = 2³·5.
* √2: Y(1/3) = 40√2 up to an integer, D = 3200 = 2⁷·5². Only p = 2 has odd valuation: a = 3, so the exponent is 1/(2+(a+1)(p−1)) = 1/6. ✓.
* φ: Y(1/3) = 40φ − 20 = 20√5, D = 2000 = 2⁴·5³. Only p = 5: a = 1, exponent 1/(2+2·4) = 1/10. ✓.
* The base is 3, so p ∤ b for p = 2, 5. ✓.

**What I checked of the Inert theorem.**
* The bookkeeping of the exponent: each reduction step multiplies u by about s^{p−1} and shortens the prefix by p, and the final (1) gives N ≲ s^{p−1}u, so N ≲ s^{2+(a+1)(p−1)}. Consistent.
* **Finite test of (1) for p = 2** (the a = 0 case, applicable to Y = X with X(1/3) = √2): balanced-ternary corrections of √2 up to index 240, support 161 with coefficients in {−1,0,1}. Inequality (1) holds for every N between 3 and 120, and the "unit ⇒ halve the last term" variant also holds. That covers the single-step version only.
* **Not checked:** the iteration for a = 3 (p = 2) and a = 1 (p = 5). These are the paragraphs "Fixed multipliers" and they are compressed. The exponent is only as good as that paragraph. I found no error in the exact-division argument (A′ = (A−dH)/p, V′ = (V−(2A−dH)H)/p², D′ = D/p², which needs only v_p(D) ≥ 2 and d a unit). Someone should replay it numerically with a synthetic example, for instance a = 1 with p = 5 on balanced-ternary data of √5·(a multiple of 5).

**Consequence stated in your note, confirmed:** failures F(N) ≥ S(N) − O(1) ≥ c·N^{1/6} for √2 and c·N^{1/10} for φ, for all large N, for each omitted digit d separately (the same M = 40 for every d).

## 5. The implication (accepted, conditional)

Suppose some trit d occurs only finitely often (C_d < ∞). Then F(N) ≥ cN^α − O(1) (§4) and F ≤ H + 8C_d (§3), so **H(N) ≥ cN^α − O(1) for all large N**. Contrapositive:

> If H(N_t) ≤ ε N_t^α along some unbounded cuts N_t, for any fixed ε below the theorem's constant (for instance H(N_t) ≤ 0 infinitely often), then every trit occurs infinitely often in √2 (α = 1/6) and in φ (α = 1/10).

Remarks.
* It is one-sided. H may be negative, and negative is consistent with the earlier B3 test.
* It applies to all three trits at once, because the series, the multiplier and the exponent do not depend on d.
* There is no converse. Recurrence does not make H small.
* A sparse occurrence of d is allowed: C_d is just assumed finite. The hypothesis is about cuts, not frequencies.
* **Scope:** the conclusion needs the exact quadratic value Y(1/3)² = D. It therefore does not apply to e or 2e, nor to ln 2 or π. The brief's two first-priority targets are untouched.
* **Alternative-orbit check (red team):** the Phase 67 alternative irrational matches finitely many local data and is not quadratic, so Y(1/3)² = D fails and the theorem does not apply to it. The result survives that test, but only because the number is assumed quadratic.

## 6. Optimization and the loss

**Hypothesis side first.** Heuristically H is a mean-zero walk of size √N. A walk with increments in {−1,0,…,4} that goes negative infinitely often has H ≤ 0 at those times. The hypothesis is therefore, in practice, "H ≤ 0 (or ≤ εN^α) infinitely often". Normality-type input (H = o(N)) is far from enough, and even N^{1/2−δ} cancellation is not available. Therefore α matters only for a hypothesis of the form H = O(N^β) with β < α ≤ 1/6, which no known method provides; a sign/zero-crossing argument makes α irrelevant.
**Finite measurement (not evidence):** H(N) for the first 20000 ternary digits of √2, φ and e changes sign; H(N) ≤ 0 at 10299, 12760 and 17926 of the cuts, and min/max are (−94, 145), (−279, 163), (−372, 48). Digit counts: √2 (6749, 6631, 6620), φ (6574, 6657, 6769), e (6727, 6623, 6650). This shows the hypothesis is not numerically absurd. It proves nothing about the infinite expansion.

**Windows of other lengths.** Let L be even, M_L = (3^L−1)/2, and v₂(M_L) = 1 + v₂(L). Exponent for √2: 1/(3+v₂(M)). Exponent for φ: 1/(2+4(1+v₅(M))), and v₅(M_L) = 0 unless 4 | L.

| L | M_L | √2 (all d) | √2, d = 1 (halved, M/2) | φ | hypothesis type |
|---|---|---|---|---|---|
| 2 | 4 | 1/5 | 1/4 | 1/6 | threshold 0 < normal: useless |
| 4 | 40 | 1/6 | 1/5 | 1/10 | **tie, sign condition** |
| 6 | 364 | 1/5 | 1/4 | 1/6 | gap 2/5 vs 1/3 |
| 8 | 3280 | 1/7 | 1/6 | 1/10 | gap |
| 10 | 29524 | 1/5 | 1/4 | 1/6 | gap |

* The halving for d = 1 is sound at paper level: after the cut all tail digits are even, so all Y_j are even for j beyond the cut. (Y/2)(1/3) = 20y + ℤ[1/3], because the boundary terms are even multiples of units of ℤ[1/3] and 40r_A/2 = 20r_A. So M = 20 (a = 2, exponent 1/5). For d = 0 or 2 the tail digits are {1,2} or {0,1}, the coefficients have both parities, and M = 40 stays. Hence the **guaranteed** exponent for √2 is 1/6; 1/5 holds for the digit 1 alone. For φ halving does not help (v₅(20) = 1).
* **The gap windows (L ≥ 6) make the arithmetic theorem unnecessary.** For L = 6 and omission, windows without d have ≥ 6 equal pairs and windows with d have ≥ 3, so Σ(pairs − 6) ≥ −24C_d, which is the abstract B3 statement with lags ≤ 5. The natural hypothesis there (lag agreement below 2/5 − ε in the weighted sense) already forces recurrence. A normal sequence has weighted agreement 1/3, which gives H₆ ≈ −N. The arithmetic improvement adds an N^α slack on top of a linear margin, which is of no use. **The tie at L = 4 is the only place where the multiplied-series theorem changes anything**, and there the loss 1/3 → 1/6 and 1/6 → 1/10 is paid in the exponent. Since α is nearly irrelevant for sign-type hypotheses, the loss is harmless in practice.
* **Is the loss real?** The loss comes from a = v_p(M) in the fixed-multiplier iteration, not from the combinatorics. I see no obstruction to a better exponent: the multiplier 40 = Φ(1/3)·27 with Φ = 1+z+z²+z³ is forced if the sparse series is to annihilate every good run (all four phases), but the 2-adic cost might be avoidable by dividing out the factor 1+z (≡ 1−z mod 2) before running the descent. I did not try. This is an open optimization, not a defect.
* Other bases: the tie window is L = (b−1)². That is 4 for b = 3 and 9 for b = 4, with multiplier (b^L−1)/(b−1) already huge. Base 3 is the only practical case.

## 7. Prior art to check before any claim

Bailey–Borwein–Crandall–Pomerance (J. Théor. Nombres Bordeaux 16 (2004), 487–518) prove that a real algebraic number of degree d > 1 has more than C·N^{1/d} one-bits among the first N bits. For d = 2 that is N^{1/2}. I only saw the abstract-level statement (web search, standard mode); I did not read the proof or check whether it extends from digit expansions to signed bounded integer series. If it does, then `C/Inert.md`'s exponents 1/6 and 1/10 and Phase 65's N^{1/3} for √2 are all superseded by N^{1/2}, the multiplier loss disappears (any multiple M√2 is quadratic, so exponent 1/2), and the chain in §5 holds with α = 1/2 for both √2 and φ. If it does not extend, the signed support theorems are new and the review remains as above. The refinements of Rivoal (2006/7) and Kaneko (2010, digit changes) are also relevant to the "failures" count. **This should be settled first.** Absence of the comparison in the current package is a risk to every priority claim here.

## 8. Ledger

| ID | Statement | Verdict | Label |
|---|---|---|---|
| L1 | Lags 1–3 agreement 1/3 asymptotically, no digit 1 (0022 : 02 = 2 : 1) | **accepted; refutes B3-lag item 3** | Paper proof + Finite measurement |
| L2 | min max_{k≤K} P_k = m(K+1,q)/C(K+1,2) | **accepted** | Paper proof + Finite certificate |
| L3 | q = 2: tie with normal value only at L = 4 (rigid); L = 3 ties but is not rigid | accepted | Paper proof |
| L4 | F ≤ H + 8C_d, constant sharp | **accepted** | Finite certificate (length ≤ 12) + Paper proof |
| L5 | Σ(σ_j−B)3^{−j} = 40y + ℤ[1/3] | **accepted** | Finite certificate + Paper proof |
| L6 | F ≥ cN^{1/6} (√2), cN^{1/10} (φ) | **conditional** on the fixed-multiplier theorem, a ≥ 1 iteration not replayed | Paper proof (Inert) |
| L7 | H(N_t) ≤ εN_t^α i.o. ⇒ all trits recur, for √2 and φ | **accepted as a conditional** | Conditional |
| L8 | d = 1 halving gives 1/5 for √2 | accepted at paper level, not machine checked | Paper proof |
| L9 | Windows L ≥ 6 do not need the arithmetic theorem | accepted | Paper proof |
| L10 | Comparison to BBCP N^{1/d} | **open, may supersede Inert** | — |
| Open | Unconditional recurrence, or e / 2e | not addressed | Open |

## 9. Recommended next steps (ranked)

1. Settle L10: does the Bailey–Borwein–Crandall–Pomerance argument give N^{1/2} for signed bounded-coefficient series with a quadratic value? If so, restate §5 with α = 1/2 and drop the multiplier discussion.
2. Replay the a ≥ 1 iteration of the fixed-multiplier theorem on synthetic data (p = 5, a = 1; p = 2, a = 1 and 3), since L6 depends on it.
3. Correct `Prediction-theory.md` §4.2(3) and the ledger row B3-lag.
4. State in the report that the tie is not an abstract threshold: a balanced 4-periodic omission sequence has H = 0 identically, so any use of the tie is purely arithmetic.
