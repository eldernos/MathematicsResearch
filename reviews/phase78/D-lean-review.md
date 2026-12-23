# Phase 78 Package D · Wave 3 Lean review

Reviewed commit `fdb237edb593a0793284041e8c1a3037cfa8ecae`, tree `005886a0d32e185f702be47fc248d4fccbadc416`. The initial HEAD and tree checks matched. I compared [the module](../../NormalityChecker/Phase78PrimeBlocks.lean) with [the paper, §§1–5 and §6.1](../../notes/phase78/Primes/README.md) and [the earlier review](D-review.md), especially D-5 and §6.1. This cross-model review is not independent human peer review.

**ACCEPT all eight finite theorems.** The six proposed signatures survive up to equivalent formulations or generalization. Binary prime injectivity and the uncovered-window bound are additions. I found no silent weakening of a target, circular premise or inconsistent domain. Two applications require care with finite cutoffs.

## Public definitions

* `blockLen` is §6.1's `baseLen` under a new name. For base b ≥ 2 and n ≥ 1, the integer logarithm `Nat.log b n` gives the floor of log base b, so adding one gives k. The class bounds force n positive and identify k even at the left endpoint.
* `blockVal` performs natural division of b^(2k−1) by n before reduction modulo b^k. The value carries no padding. The pair of length and value determines the padded word. No digit expansion or canonical-tail theorem is implicit in this definition.
* `wordHits w l N` checks the N zero-based starts 0 through N−1 by exact list equality after dropping and taking L = w.length letters. A short suffix fails for a nonempty word. Matches may extend beyond N within l.
* `internalHits w u` uses max(0, |u|+1−L) starts, including the last possible fit and none for |u| < L. Both definitions allow overlapping matches over any alphabet with decidable equality. The theorem excludes L = 0.

## Statement audit

| Public theorem | Verdict | Comparison |
|---|---|---|
| `blockVal_dichotomy` | ACCEPT | §1, Lemma 1.1(2). For k ≥ 1, the given lower bound and disequality imply strict interior membership. The interior lower bound is positive, so zero characterizes the left endpoint. This includes k = 1, n = 1. |
| `blockVal_le_pow_sub_two` | ACCEPT | Lemma 1.1(3). The entire half-open class for k ≥ 2 is covered. Natural subtraction is exact since b^k ≥ 4. Binary k = 2, n = 3 attains 2. |
| `card_blockVal_preimage_le_base` | ACCEPT | Lemma 2.1. Every natural target y and every integer in the class are included. Zero has one preimage, positive interior fibers lie in the inverse quotient interval, and impossible targets give empty fibers. Attainment of b is a separate paper question. |
| `blockVal_two_injOn_prime` | ACCEPT | §2.1. Equal values force equal primes in the same binary class. The k = 1 class has no primes. At k = 2 the values at 2 and 3 are 0 and 2. Larger classes use odd prime spacing. Equality of padded words already forces equal length, giving the paper's global word interpretation. |
| `prefix_word_count_sub_internal_le` | ACCEPT | Lemma 2.3 and §6.1 target 4. Lean J counts preceding blocks, so the paper's current block is J+1. The strict lower and inclusive upper cutoffs include the exact end. Empty preceding blocks are harmless. The lower inequality prevents truncation of the difference. The upper bound is J(L−1) + length of the current block, the coarser of the paper's two bounds. |
| `finite_shifted_carry_lt_inv_base` | ACCEPT | Lemma 3.1 and target 5. A finset over an arbitrary index type, injectivity restricted to its members, positive lengths and B < b^k give precisely the required finite setup. The rational remainder is strictly below 1/b even in binary. |
| `discarded_tail_partial_sum_eq` | ACCEPT | Proposition 5.1 and target 6. For every finite set of primes, summing rational differences equals the proposed difference of sums by distributivity. The exceptional term, filter and powers agree exactly. |
| `uncovered_zero_run_card_ge` | ACCEPT | D-5 in the earlier review. For L ≥ 1 the hits count whole length-L windows in the complement within [1,N]. The bound charges at most L−1 starts before each interval and at the right edge. It counts available windows independently of any digit sequence. |

## Application checks

**Finite stream.** With blocks [[0]], w = [0,0], J = 0 and N = 1, the hypotheses hold and there are zero finite hits. An all-zero continuation gives one. For the orbit count take enough whole blocks to supply N+L−1 letters. This preserves the cutoff and prior internal counts. The module explicitly states this limitation. The paper should repeat it beside target 4.

**Carry.** With i ≥ 1 and a ≥ 2, excluding i from [a−1,a+k−1] means a+k−1 ≤ i−1 or a ≥ i+2. The former contributes an integer after shifting. In the latter case distinct starts give distinct exponents a−i ≥ 2. The finite geometric bound retains a positive final term, so even at b = 2 the sum is strictly below 1/2. For example b = 2, i = 3, starts 2 and 5, lengths 1 and coefficients 1 give shifted sum 1+1/8. Infinite strictness needs its own argument.

**Tail.** With k = blockLen b p, the common exponent is e = p+2k−1. The remainder b^(2k−1) mod p is computed in naturals before casting to rationals and dividing by p times b^e. A proper prime divisor of b has k = 1 and contributes zero. For p = b prime, k = 2 and reduction gives zero block, leaving b^−(b+1) exactly when b is prime and belongs to P. The filter negates divisibility of b by p. For b = 2 and P = {2,3} the two contributions are 1/8 and 2/(3·2^6).

**Clipping.** The statement allows intervals outside W = [1,N]. For a fixed untrimmed U the charge |U| can indeed be weaker than |U ∩ W|. With N = 5, L = 1 and U = [5,10], there are four hits and the two charges are six and one. Apply the same theorem to intervals [max(1,lo t), min(N,hi t)] instead. Reversed endpoints give empty intervals, so m is unchanged. Their union is U ∩ W and the hit predicate is unchanged since W ∖ (U ∩ W) = W ∖ U. This recovers the clipped bound exactly, including overlaps. This specialization is a paper deduction. The module does not state the clipping identity or all of Lemma 3.2. For the prime application use the clipped left-extended intervals for p ≤ N.

## Verification and evidence boundary

On Hail in `~/wave3b-timing` I ran `lake env lean` on a temporary copy of the raw Git blob and separately on a temporary copy with eight fully qualified `#print axioms` commands appended after the namespace. Temporary files were outside the checkout and removed on exit. Lean 4.36.0, Linux x86_64, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The standalone source passed SHA-256 comparison (`ce8a0b63350f663afbdecb4597116b69523a903497b754ce49edced9730291aa`) and compiled with exit 0 and no diagnostics. The audit exited 0. Every row above reported exactly `[propext, Classical.choice, Quot.sound]`. The source scan found no `sorry`, `admit`, `axiom` or `native_decide`. The placeholders in the paper's proposed signatures are outside the compiled module.

**Kernel-verified** covers the eight finite statements above. **Paper proof** covers the Chernoff/Hoeffding argument, asymptotic normality of the consecutive concatenation, infinite carry analysis, zero and fixed-word lower densities for the shifted sum, threshold deductions, variable lengths and the collision converse, subject to the earlier review's outstanding qualifications. PNT and GPY remain **External input** to the paper arguments. No asymptotic claim or repair of the earlier paper findings follows from this compilation. The six-item §6.1 introduction should distinguish the two additions and identify the specific D-5 contribution.
