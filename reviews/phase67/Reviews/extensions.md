# Review: Phase 67 D extensions (§§4–6 of D/proof.md, D/memory.py, Reviews/even.*)

> Internal review of an earlier draft. See [the decision ledger](../Claims.md) for the accepted version and resolved objections.

**Reviewer:** Claude Opus 5.5 review sub-agent, working without independent context. This is internal cross-model AI review. It is **not** independent human peer review.

**Question.** For stationary base-four digits with 0 < p ≤ 1/3 and D = p/4, can a memory-two equality law be lifted to a hidden-state process that every canonical finite-order approximation misses?

**Verdict.** **Yes. Theorem 2 holds as stated.** I found no counterexample and no gap that blocks the theorem. Two small presentation fixes and one scope correction are listed at the end. Evidence label for Theorem 2: **Paper proof**, with finite tests only. The tests are not a finite certificate of the theorem.

## 1. Re-derivation of §4.1 (balance)

I checked each identity by hand, for general z ∈ (0,1], general h and general L:

- Incoming weight to C is the pair mass of 10 plus 30, (6−z)+(6−3z) = 12−4z = 18−r. Incoming weight to B′ is b = 6+8z.
- Zero flow out of C and B′: bB₀ = (3+8z)/2, so (18−r)/4 + (3+8z)/2 + bδ = 9/2 + 3z + u/8 = 3r/4 + u/8. The definition w = (3r/4)/(1−β/8) is the same as w = 3r/4 + u/8. ✓
- Extra states. X_L receives θw, and X_{L−j} has weight θw·8^{−j}, so the total is βw = u. For L = ∞, X_∞ receives θw + u/8, which equals u exactly when β = 8θ/7. ✓
- All states that end in 00 receive w + (r−u)/4 + u/8 = r, so A receives r − u. This also holds at L = 0, where H = A and the chain reduces to §2. ✓
- The weights total (72−8z) + (18−r) + b + r = 96. ✓
- Aggregate output after zero: digits 2 and 3 are unchanged because X and B′ only move mass between digits 0 and 1. Digit 0 has weight r, and digit 1 follows by subtraction. So the aggregate row is R_G, and the pair law M/96 is preserved. ✓
- Bounds: θ ≤ 1/25, β ≤ 8/175, u ≤ θr and δ ≤ θ/8 ≤ z²/200. The row bounds also hold: B′₀ ≤ 11/28 + 1/200 < 1/2, B′₁ ≥ 1/7 − 1/200 > 0, and the largest entry of X is at most 3/8. ✓

## 2. Re-derivation of §4.2 (walls survive)

- **Stronger lower wall (1 − z/6)t on A.** Branch 0 reproduces it exactly, since A's zero successor is A. The endpoint values on branches 1, 2 and 3 are 1/4, 1/2 − z/12, 3/4 and 3/4 − z/12, 1. They meet or exceed the targets (1 − z/6)·{1/4, 1/2, 3/4, 1}. Branch 3 has slack z/24 at t = 0. ✓
- **Extra states satisfy 0 ≤ F_X ≤ t.** On branch 0 the image is at most t/8 ≤ t/4. On branch 1 the image is A's image plus (F₁ − 1)/8 ≤ 0. The prefixes through digit 1 agree with A's (1/8 + 1/8 = 1/4), so branches 2 and 3 are identical to A's. ✓
- **Mixture identity.** 1 − θ = 12(3−z)/(6−z)², so (1−θ)(1−z/6) = (6−2z)/(6−z). H puts weight 1 − θ on A. The 00-mixture after the first zero puts weight (r−u)/r ≥ 1 − θ on A. Both therefore satisfy A's original walls. ✓
- **Initial digit.** After the first observed 0, the conditional tail is G with its branch-0 suffix equal to the stationary 00-mixture of A and the X states. That is the correct posterior. ✓
- **Perturbation of B′.** The perturbation adds δF_H(t) on branch 0 and δ(1 − F₁(t)) on branch 1. Each term lies in [0, δ]. The old upper slack is affine in t, so it is at least its smaller endpoint value, 5z/(12+16z) ≥ 5z/28, which exceeds z²/200. The new term is not affine in t, but the bound slack_new ≥ slack_old − δ does not need affinity. Lower walls can only improve. ✓

## 3. Re-derivation of §4.3 (strict failure and exact order)

- **Orders k ≥ 2 with k < L+2.** Path ·10 → C, a zero that selects X_L, then k − 2 < L further zeros. This path has positive mass, and every other state after 0^k is A, so q_k is strictly below 1/4. Then μ_k([0, 4^{−n})) ≤ Pr_k(0^n) = Pr(0^k)·q_k^{n−k} < 4^{−n} for large n, while E_k(1/4) = p/4 because the marginal is kept. This gives D_k > p/4. The inequality μ([0, 4^{−n})) ≤ Pr(0^n) points the right way even before atomlessness is used. ✓
- **Order 1.** [.1, .101) is the cylinder 100, so μ₁(100) = π(10)·G₀. The excess is (6−z)(6+4z)/(768(3+z)) − 1/64 = z(3−2z)/(384(3+z)) > 0, and equals 1/1536 at z = 1. ✓
- **Order 0.** Independent digits give cT₁₀T₀₀^{n−1} = c(a/4)^n, which eventually exceeds 4^{−n}. This contradicts (1). ✓
- **Order at most L+2.** If the suffix has a nonzero digit, the posterior depends only on the class of the last nonzero and the number m ≤ L+1 of zeros after it. The H draw is independent of the past, and the zero that triggers it has the same likelihood in every selected state. If the suffix is 0^{L+2}, I checked the stationary-start cases separately. Any start in 1, 2, 3, C, B′, A or X_j ends in A after L+2 zeros. ✓
- **Exact order and infinite memory.** These follow from "order ≤ k implies the approximation equals the law" together with the strict failures. ✓
- **Uniform approximation.** Every conditional is a mixture of rows with entries below 1/2, and the first-digit marginal is at most 1/3. Hence every cylinder of length k+1 has mass below 2^{−(k+1)}, ‖F − F_k‖_∞ ≤ 2^{−(k+1)} and |D_k − p/4| ≤ 2^{−k}. ✓

## 4. Independent replay

- `D/memory.py` ran locally and printed PASS.
- I wrote a separate exact script, not part of the submission. It uses z = 3/5, h = 1/3 and L = ∞, parameters outside memory.py's grid. It checks hidden stationarity exactly and 0 ≤ E ≤ p/4 on the full depth-7 grid. It also computes q₁ = 0.29167 > 1/4 and q_k strictly below 1/4 for 2 ≤ k ≤ 8 (q₂ = 0.24867, rising toward 1/4). All checks passed.
- These are finite tests. They do not cover the wall inequalities of §4.2 at every real t. memory.py does not check the §4.2 inequalities directly either. Its depth-5 grid check is only a proxy. The proof rests on the paper argument of §4.2, which I verified above.

## 5. Unjustified extrapolations: rejections and corrections

1. **Extension to bases b ≥ 6 is not established.** The §4 mechanism depends on base-four specifics: the numbers 1/8 and θ = z²/(6−z)², the identity (1−θ)(1−z/6) = (6−2z)/(6−z), and the B upper slack of 5z/(12+16z). Neither proof.md nor even.md proves a hidden-state lift "missed by every finite approximation" for b ≥ 6. That statement must stay **Open**. Do not register it as a corollary.
2. **The open question in §6 of proof.md is out of date.** Its last sentence says "Whether analogous small memories suffice in other even bases remains open here." even.md answers this, subject to its own review: for b ≥ 6, memory **one** already reaches P = (m−1)/(2m−1). Re-label that sentence, or cite even.md once that note is accepted.
3. **Conditional transfer (§6) is stated correctly** and must not be strengthened. Agreement of finitely many word frequencies cannot certify D = p/4. §4 gives a decisive example: the order-k approximation agrees with the true law on every word of length at most k+1, yet D_k > p/4. No finite digit statistic of a named constant can establish equality. No benchmark status changes.
4. **Theorem 2's word "every" is correct only as scoped.** It covers the *canonical* order-k approximations, meaning the conditional kernels on k-words. It says nothing about other finite-memory laws that happen to share the (k+1)-word marginals. For k ≥ L+2 such laws include the true law itself. Keep the qualifier "canonical".

## 6. even.md / even.py (higher bases), brief check

even.py ran locally with output identical to the receipt: 96 base-four endpoint inequalities, and 384 examples with 284,928 endpoint inequalities for bases 6–100. I spot-checked the base-6 example: p = 12/30 = 2/5 = P for m = 3, and D = 1/15. The universal claim rests on the hand margins in "Large contrasts" and "Small contrasts", which I did not re-derive line by line in this time budget. Treat those as **Paper proof pending a separate check**. The script samples rational parameters and is not a proof for all p.

The claims P_r(b) = P for every r ≥ 2 and minimum memory "two for base four, one thereafter" follow logically once P₁(b) = P is accepted. In the compactness argument for strict P₁(4) < 1/3, the limiting matrix keeps only grid inequalities. The note says it uses only grid tests, and that is consistent.

## 7. Requested fixes (non-blocking)

- §4.3, order-one paragraph: ".101" is the **right** endpoint of [.1, .101), not the left. Say explicitly that the interval tested is [0, .101), where E₁(.101) − E₁(0) = p/4 + z(3−2z)/(384(3+z)).
- §4.1: the parenthetical "(use w ≤ 7r/8)" right after "w ≤ 6r/7" is confusing. Write instead: u = βw ≤ (8θ/7)(6r/7) < θr.
- §5: say that memory.py does not test the §4.2 wall inequalities. Its 30 cases are consistency tests of balance, pairs, zero runs and the depth-5 grid only.
- §6 handoff: update or delete the "other even bases" sentence (point 5.2 above).

**Conclusion.** For every 0 < p ≤ 1/3, the base-four memory-two equality laws lift to stationary hidden processes. Some have exact order L+2 for every L ≥ 0. One has seven hidden states and infinite memory, and every canonical finite-order approximation strictly exceeds D = p/4 while converging uniformly. Verified as a **Paper proof**. There is no extension to b ≥ 6, and no consequence for any named constant or benchmark.
