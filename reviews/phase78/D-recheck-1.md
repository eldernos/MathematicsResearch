# Phase 78 · Package D · Wave 3 recheck 1

**Verdict — correct only after the scope restrictions below.** Both placement laws and the nonuniform computable existence theorem pass as stated. Zero critical or major findings remain. Two moderate presentation and coverage issues and several minor qualifications remain. None changes a theorem or requires a benchmark update.

Reviewed HEAD `c3e2bb594364d88f6d6a97853a201ed5604ad000`, tree `98dc5436b4997c7cdbf4585894cd2b124c232964`. Both matched before editing. I read the [Wave 2 review](D-review.md), [note](../../notes/phase78/Primes/README.md) (R), [checker](../../notes/phase78/Primes/check_prime_blocks.py) (C) and [reference output](../../notes/phase78/Primes/expected_output.txt) at that revision. Line numbers below refer to the revised blobs. Independent Codex recheck with supplied objections, 20 December 2026. Cross-model review is not independent human peer review.

| Claim | Verdict | Evidence and scope |
| --- | --- | --- |
| D-1 | Accept | Paper proof, including decimal tail |
| D-2 | Accept | Paper proof, arbitrary class order and aggregate criterion |
| D-3 | Accept with minor revision | Paper proof for every fixed pair, qualify R332 |
| D-4 | Accept | Paper proof for distinct starts, including binary strictness |
| D-5 | Accept with revisions | Paper proofs pass, correct §4 commentary |
| D-6 | Accept | Paper proof of remainder and circular proximity |
| D-7 | Accept with revisions | Finite certificate, qualify Check 4e |
| §6.1 | Accept | Scope of six illustrative signatures, separate Lean module |

## Remaining objections

1. **Moderate, D-7, C515–516 and C549 versus R315 and §§2.5, 6.2.** The checker really uses the rational rule with η = 1/12 and t = 1/8, but switches at 6. The proof requires K₀ ≥ 2 + ⌈1/η⌉ = 14 even before the exponential comparison. At k = 6 its sufficient comparison would require 20 exp(9/8) ≤ exp(3), which fails. The difference is observable. At k = 6 there are seven primes and four middle words with three zeros, so the checker repeats images while the proof prescribes an injection below K₀. Describe this as a finite illustration with an earlier switch and directly checked caps. It is not literally a prefix generated with the proof's prescribed K₀. All measured invariants survive. This is a sufficient-threshold mismatch, not a counterexample to Theorem 2.5.
2. **Moderate, D-5, R538.** The chain D⁻ ≥ 1 − α/log b > 0 cannot hold at or beyond α = log b. The middle expression is zero there and negative beyond. Restrict that chain to α < log b. Quote c_* at equality and c_*/2 just above from Proposition 4.2. The proposition itself is correct.
3. **Minor, D-5, R475 and R486.** Attach the discrepancy equivalence explicitly to full normality. Correct frequencies of all zero words alone are only necessary. Replacing every 2 by 1 in a normal ternary stream preserves every zero run and eliminates digit 2. Keep the maximum with zero in δ_b when including binary. Call 4 the least base settled by the single-digit bound. Minimality of the actual simply nonnormal base is unknown.
4. **Minor, D-3, R332.** The reciprocal map is eventually below each exponential cap. It need not satisfy that cap for every k. At b = 10, k = 4, the three primes 8231, 8233, 8237 give 1214, while c = 1/10 gives ⌈exp(0.4)⌉ = 2. Say “eventually” or allow finite modifications.

## Reconstructed obligations

**D-1, D-2 and D-6.** R101 separates 52 × 10⁻²² from the geometric bound 10⁻²³/9 beginning at start 25. Their sum is below one unit at place 20. The integer witnesses give 9 and 29 at length four in bases 2 and 3. For b ≥ 4 the endpoints at length three give strict product margins b and b(b − 4) + 2 around b⁵, so all b integers yield b² + 1. The centered Bernoulli curvature bound 1/4 gives the stated exponent after the residue split. R177 now includes the proof following (4.12) in [Hoeffding §4](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf), consistent with Wave 2's source check. The outward constant 1.10556 leaves positive class growth even at b = 2. Prior classes supply order bᴷ digits, so the aggregate bad mass o(bᴷ), boundary cost O_L(J) and final O(K) digits suffice at every cutoff.

The [Copeland–Erdős theorem](https://users.renyi.hu/~p_erdos/1946-01.pdf) needs increasing inputs. Descent on class interiors and the exceptional zero are distinguished. The [Pollack–Vandehey v1 theorem](https://arxiv.org/pdf/1309.7386v1) applies after the one-digit patch. Permutations preserve comparability, and marker encoding has multiplicity m^{o(1)} through index m, giving density zero for meager preimages. Deleting J markers costs O_L(J) starts. The novelty claim is appropriately narrowed. R35 and §5 now allow a zero first tail digit, as 1000 mod 37 = 1 illustrates. Earlier finite blocks and the prime-base exception become integral after the stated scaling. The remaining distinct starts give circular distance below b⁻ᵐ/(b−1), with no digit-frequency transfer.

**D-3.** The modal binomial term gives (2.1) using log x ≤ x − 1. With m = k − 2 and r = ⌈(1/b + t)m⌉, eventually r/m − 1/b < 3η, so the exponent costs at most 9c/16 per middle digit. The remaining exponential margin absorbs b²(k−1). Taking the ceiling of the prime-to-pool ratio and at least one therefore respects the ceiling cap and keeps the last group in range. The binary length-two exception uses two copies of 10. Hardcoding rational t and integer K₀ removes all real comparisons from evaluation. The surplus is at least (t−η)m + 1 − 2/b − 2η ≥ 0. Chebyshev or PNT makes the final slice negligible. Square-root scaling is qualified at fixed b as c decreases to zero, with saturation stated.

**D-4 and D-5.** Saving the strict deficit at the first later start bounds the shifted tail strictly below 1/[b(b−1)] even in binary. Each separation of uncovered runs identifies a distinct extended start, so there are at most π(N)+1 runs. Losing at most L−1 starts per run gives Lemma 3.2(4), including short runs. Both mass comparisons allow equality at N = 1. PNT then gives lower frequency δ_b = max(0, 1 − 1/log b) for each fixed zero word. Testing [0,b⁻ᴸ) before taking the lower limit and only then sending L to infinity gives D⁻ ≥ δ_b. The factorial majorant is 1631/600 < 2719/1000. Also 11¹³ = 34522712143931 < 35664401793024 = 4¹³ × 3¹². Thus δ₃ > 1/13 > 1/27. Full nonnormality follows for b ≥ 3 and simple nonnormality for b ≥ 4. Simple ternary and both binary questions remain open. Canonical binary expansions already have infinitely many zeros.

**Variable lengths.** Omitting empty blocks and separating the boundary prime leaves boundedly many strata of actual length ℓ = αk + O_α(1). Differentiation before flooring gives collision diameter below b^(k+1−ℓ). For α ≤ 1 the resulting atypical count is o(bᵏ/k), and previous classes still supply order bᴷ digits. For α > 1 eventual stratum injectivity holds. Equation (2.1) gives exponent cost 9b²ε²/(b−1) for L = 1 and 9b^(2L)ε²/(b−1) for general L. Summing over the b^(L−1) zero-initial words loses at most L−1 starts. Small fixed ε makes the lower bound exceed bᵏ, defeating only the size comparison.

[GPY v1, Theorem 1](https://arxiv.org/pdf/1103.3986v1) uses the left endpoint cutoff and π(N) denominator at fixed η = 1/2. The low segment costs (c₁/4 + o(1))π(N), the other exclusions O(log N). Both intervals fit because 1/2 + 1/log 2 + 1 < 3. At least c₁π(N)/2 adjacent overlaps save at least log(N)/3 each. At multiplicity s, at most s−1 adjacent intersections charge that site. Thus c_* = c₁/7 works. Extra lengths plus at most π(N) new guards cost (α/log b − 1)N + o(N), leaving c_*/2 in the stated open interval.

## Finite evidence and replay

Check 2 now tests the odd-prime bound and both Lemma 2.3 bounds plus the interior gap on 1,620 selected cases. Labels agree. The binary control uses starts 3 through 14. Check 4e tests 84 exact pre-log comparisons and the decreasing pool with r = ⌈5m/8⌉, checks range, order and per-class multiplicity by squaring against (163/60)^k, and reports 3928/6064 zeros and maximum multiplicity 3. Check 5 tests both clipped masses, the primorial inequalities, uncovered digits, run counts and interior versus orbit counts for L = 1 through 4 with enough lookahead. At N = 1000 in bases 2, 3, 4, 10 the extended masses are 1602, 1114, 922, 641 and run counts 22, 50, 65, 100. The diagnostic Markdown table uses cardinality notation and has ten cells per row. These are finite checks only.

I streamed raw bytes from `git show HEAD:notes/phase78/Primes/check_prime_blocks.py` over SSH to Hail and compared stdout directly to the corresponding Git blob for `expected_output.txt`. Both `python3 -I -B -S -` and `python3 -I -B -S -O -` exited 0 with empty stderr and byte-identical 4,908-byte output.

- Checker SHA-256 `6dc43c0011e294626ece9b540cc4401f6ba81fd588debfdcda12e7c12981f2d6`
- Expected and both actual SHA-256 `43429b5378786956128079e4d68e524ae5e4930f0f75845a7f3ef70844ce44e0`

**§6.1.** The finite-slice caveat and N + L − 1 lookahead are correct. The six displayed targets omit direct D-5 coverage. This describes the historical fence only. The separately formalized and reviewed [Lean module](../../NormalityChecker/Phase78PrimeBlocks.lean) already includes `uncovered_zero_run_card_ge` and `blockVal_two_injOn_prime` and generalizes the carry index type. A link identifying that distinction would help. I did not rerun Lean or infer kernel verification of the asymptotic claims.
