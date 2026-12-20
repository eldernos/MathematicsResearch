# Phase 80 · Wave 3 · Package C fresh recheck

**REVISE** at `1bf656562c910a870337e38e02e2e7ae7b7d0d23` (clean isolated checkout, 2026-12-20). The two random laws give almost-sure absolute normality for each fixed construction base. Natural order remains open. Theorem 4.4 passes as a conditional deduction. Propositions 3.4 and 4.3 still contain false statements. Both checker replays agree with the fixture.

This is a fresh agent recheck against [the previous findings](C-review.md), with the previous verdict and requested checks supplied. Cross-model review is not independent human peer review. Line references below use the reviewed [note](../../notes/phase80/Primes/README.md), [checker](../../notes/phase80/Primes/check_prime_order.py) and [Lean source](../../NormalityChecker/Phase80PrimeOrder.lean).

## Required revisions

1. **C3c, note 476 and checker 921–947.** At (5,3), τ* = 1. The assertion 1/125 ∈ (1/625, 1/125) fails at the excluded upper endpoint. Check 5 instead tests against (1 + 1/25)/125, so its success misses precisely this error. Use η = 1/250 and recompute Φ = 1 − 25/113 − η in both places. Require the strict upper bound 1/125. The images are unchanged since Φ + η is unchanged. All six primes from 97 through 113 have images between 0 and 400/10961 < 1/25. This concerns a free envelope, without claiming an actual completion.
2. **C3c, note 476, 482.** Lemma 2.2 does not allow setting the preceding length to zero at an arbitrary class. For example the first ternary slot has length 1, so a ternary length-3 slot cannot start at zero. Give the scaled argument explicitly. For k ≥ 2 the reciprocal range (1/b,1] has diameter 1 − 1/b. The enlarged target at k−1 digits can be longer than 1/b when k = 2, so handle that case by pool size < b². Otherwise the enlarged width is < 1/b (also at k digits for k ≥ 2), hence only one translate meets the range. The respective strict span bounds are b + bτ* − 1 and b² + bτ* − 1. Odd spacing gives the stated caps, with the binary length-2 pool handled directly and k = 1 trivial. Drop “sharp” for b² absent an optimality argument. At 482 distinguish the full-law pool m_k − r + 1 (class draw index) from the restricted bucket pool (bucket draw index). At binary k = 4 the first full draw has two choices, while either restricted bucket has only one.
3. **C4, note 592.** For ε = 2 the claimed ⌊X/P⌋ + 1 = X^(1−ε+o(1)) has left side 1 eventually and right side tending to zero. Keep O((1 + X/P) log X) = o(X) for every fixed ε > 0. The single-progression conclusion survives.

## Disposition of previous findings

| Item | Disposition | Decisive checks |
| --- | --- | --- |
| C1 | PASS | Lines 25, 42, 98–133. Off-base reduction leaves one unit term per retained prime. At J = 0 both logarithm and shift vanish. Strictness starts at J ≥ 1. K ≥ K₀(b) permits PNT for both adjacent classes. GF-33 has logarithmic size Θ(log N), with integer fillers preserving the denominator. The unsupported period comparison is gone. |
| C2 | PASS | Lines 159–184, 206–250. The two four-term sums are 3221/3360 and 3263/3360. Adding the open tail (1/2048,1/1024) gives the outer bounds 206249/215040 and 104521/107520. Order (3,2,7,5) gives the upper endpoint 103177/107520 < 29/30. The ordinary-term margin survives the infinite limit. Comp explicitly quantifies completions at arbitrary offset. The proof uses n ≥ min(n,S_j). At b = 3 the width is ≤ 34/243, at b ≥ 4 it is < 5/64, and in the later binary slots it is ≤ 11/64. |
| C3a | PASS | Line 372 uses limsup before intersecting over q. Nonnegative deviations then converge to zero simultaneously over the countable radix and word choices. |
| C3b | PASS | Lines 405–455. The empty class gives equality. The active falling factorial dominates the drawn factorial, so the denominator is ≥ R!/Q^R in any prescribed order. Splitting at K/2 controls early classes and the remaining maximum tends to zero for sublinear schedules. Linear schedules cost θ per digit up to logarithmic losses. Only canonical increasing order forces natural order at θ = 1. |
| C3c | REVISE | See 1–2 above. Line 49 excludes all positive integer powers of 10 for BC-48. The artificial concatenation has at most J nonzeros through S_J and no extra nonzero before the last digit of the next block. The binary defect 4y₁ − y₂ = 2/3 excludes a common orbit. |
| C4 §§4.1–4.2 | PASS | At 31 → 37 the endpoints are 40 and 42, so site 41 changes from final to interior at N = 42. The signed difference N − p_(M+1) − k_M + 2 costs ≤ k_b(N) even at equality, and the initial segment plus length jumps costs ≤ k_b(N). For integer starts a full gap contributes (d − ⌊K⌋)₊. The last gap and primes through X/log X cost o(X) by PNT. The remaining threshold difference costs O(π(X) log log X), proving equality at 1/log 2. Perturbing by h costs at most (abs(h) + o(1))X. |
| C4 §4.3 | REVISE | See 3 above. The bounded-cluster and single-class arguments now control both H/P and H/X for actual runs. The source distinctions below pass. |
| C4 §4.4 | PASS, Conditional | The external implication and evidence limits are detailed below. |
| §5.1 | PASS as specifications only | Six implemented targets match. Four additional proposals are absent from the module. |
| C5 | REVISE Check 5 | Both runs pass. The incorrect envelope guard requires a regression check. Check 6 tests (4.3) only from the first active interval, as required by its statement. Qualify the all-N output accordingly. |

## Source and implication checks

[BLZ v1](https://arxiv.org/pdf/0809.2967v1#page=4) uses (6)–(7) and the conditional (8)–(9) under (18), integer starts in (10), second moment in (11), endpoint and range in (12)–(13). The evaluated endpoints 1.145358745… and 1.508146803… straddle 1/log 2. Strictly interior witnesses suffice. Cheer–Goldston is cited through BLZ. [Maynard](https://arxiv.org/pdf/1408.5110v2) and [FGKT](https://arxiv.org/pdf/1408.4505v2) have the squared third logarithm, [FGKMT](https://arxiv.org/pdf/1412.5029v3#page=4) the single power and the Jacobsthal comparison (1.3). The upper rate comes from [Baker–Harman–Pintz](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf). [Banks–Freiberg–Maynard](https://arxiv.org/pdf/1404.5094v2), [Pintz](https://arxiv.org/pdf/1407.2213v2) and [Merikoski](https://arxiv.org/pdf/1811.03008v3) are used for limit points only.

**External input.** I checked Ding, Li and Zhang, [Almost additive complements and cancellation between divisor sums of adjacent dimensions, v2](https://arxiv.org/pdf/2612.11137v2#page=4), Theorem 1.4 (1.3) and §7.3, pp. 35–36. The unrefereed preprint gives both adjacent gaps > C log p for ≥ c(C)Y/log Y primes in (Y,2Y] for every sufficiently large real Y. The proof converts log weights using log(2Y) and discards at most two endpoints after rounding. I did not audit the underlying sieve.

**Conditional.** At C = 2, Y = X/2, the right gap alone contributes more than (2 − 1/log 2) log Y − 2, at least 12 log 2 − 8 ≈ 0.3177661667 > 0.317766 for Y ≥ 64. Summation in (4.4) and division by X give c_DLZ = (c(2)/2)(2 − 1/log 2) > 0 in the liminf. [Phase 78 Lemma 3.2(4)](../../notes/phase78/Primes/README.md#L431) loses only (L−1)(π(N)+1) starts for fixed L. Taking L large proves binary nonnormality of T₂ and then D⁻ ≥ the true uncovered liminf. [Phase 79 Lemma 3.1 and Theorem 3.2](../../notes/phase79/Tails/README.md#L264) preserve that liminf at every margin with o(N) boundary and vanishing coupling error. Use the true liminf as δ for the stronger discrepancy inequality, then weaken to c_DLZ. Transfer on the full pair still assumes normality of one member. Neither member is proved normal. No simple nonnormality follows. No benchmark diff from the prior reviewed SHA under docs/benchmarks.

## Lean scope and finite certificate

Source comparison only, without rebuilding Lean. Targets 1, 2, 3a, 4, 5b and 6 match lines 64, 171, 188, 218, 229 and 268 up to notation and binder names. Nodup excludes [2,2], span uses strict order, and all M starts are active. M = 0 is separate. Targets 3b, 3c, 3d and 5a are proposals only. In particular the rational envelope cap and two-cell cover have no corresponding theorem here. Do not attribute the entire branching proof to the module.

The deterministic fixture covers 864 denominator cuts, 960 binary and 720 ternary histories with width and cell guards (enclosure upper counts), 329 translated arc configurations, 223364 radix covers (sampled beyond length 5), 150650 cuts across five bucket orders, 75 natural slots and four bases through N = 5000. The diagnostics through 100000 supply no asymptotic inference.

**Hail receipt.** Streamed binary stdout of `git -c core.autocrlf=false archive 1bf656562c910a870337e38e02e2e7ae7b7d0d23 notes/phase80/Primes` to `ssh -o BatchMode=yes hail`. Linux 7.0.0-43-generic, Python 3.14.4. AST walk counted 0 Assert nodes, 0 float literals and 0 direct float calls. Both runs and both cmp commands exited 0. Elapsed times were 1.460 s and 1.549 s.

```sh
set -eu
d=$(mktemp -d /tmp/p80Cfresh.XXXXXXXX)
trap 'rm -rf -- "$d"' EXIT
cd "$d"
tar xf -
cd notes/phase80/Primes
time python3 -I -B check_prime_order.py >normal
time python3 -I -B -O check_prime_order.py >optimized
cmp expected_output.txt normal
cmp expected_output.txt optimized
sha256sum inputs.json check_prime_order.py expected_output.txt normal optimized
```

| LF blob | Bytes | SHA-256 |
| --- | ---: | --- |
| inputs.json | 1556 | `2caa60bcde8f1f9d9de2bdf1821863837e8132fbde484d16d62746f496c8ee5c` |
| check_prime_order.py | 53500 | `8f71e2d51d330b54df89b4df85c607637a419bfc4a18706dda42f07d816ca3a1` |
| expected_output.txt, normal, optimized each | 2916 | `771212ceb01bb782f297f9a7b23b07b7beffe21d8a1b80c5268a24f4368edee4` |
