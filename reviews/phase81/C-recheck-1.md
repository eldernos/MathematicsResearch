# Phase 81 · Wave 3 · Package C independent recheck

**Overall verdict — REVISE.** I verified clean HEAD `cb80044b5aa7012a6ca97688c037cd0db2d41d47` before editing. I compared the [Wave 2 findings](C-review.md) with the [repaired note](../../notes/phase81/Primes/README.md), including §6, the finite checker, inputs and reference output. The two-sided exponent, dimension results and classwise obstruction survive. Two local corrections remain. Cross-model review is not independent human peer review.

## Disposition

| Item | Verdict | Recheck |
| --- | --- | --- |
| C81-1 and dependencies | PASS | [Phase 80 Lean core](../../NormalityChecker/Phase80PrimeOrder.lean#L64) requires distinct primes for the shifted denominator and additionally a nonempty list for the finite tail. The example gives 11/12 before shifting and 44/3 after. The first binary class is empty and [2,4) has both primes at s = 1. The maximum defining η starts at least at 1. The early excess is bounded by the sum of (2k+1)mₖ for k below K₀, independently of α. Below 2K₀ the cut is bounded. Above or at it the final half starts at or after K₀. No factor greater than one needs to be dropped. |
| C81-2 | REVISE locator only | At u = 0 the interval (1,1+y] contains all required primes. For u ≥ 1 the shifted interval has exactly the desired integers. The completed penultimate class saves order bᴷ log K/K for fixed α < 1, absorbing the unfinished slot and bounded costs. The threshold depends on α. Balancing strictly reduces the factorial product only for a gap of at least two. Control 1A separates one cap violation from clumping every class. In 1B width ≤ k controls each pool. In 1C deterministic initial draws give tree factor one and conditional maximum aligned mass ≥ 1/2, with no asymptotic assertion for actual fixed-α classes. |
| C81-3 | PASS | With d = 1 − α, ε ≥ d uses the trivial bound. For 0 < s < d, ε = (d−s)/2 gives potential at most 1 + sM/ε including the layer-cake constant. Closed hulls with radii diameter + η and η decreasing to zero handle endpoints and singletons for every positive-mass Borel set. Closed aligned cells cover the fractional Kα even on the binary branch above one. The resulting Hausdorff lower bound and upper box bound squeeze both lower and upper Hausdorff and packing measure dimensions to d, including the atomic endpoint. |
| C81-4 | PASS | [BHV §5, Theorems 5.4 and 5.10](https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.pdf#page=12) cover binary aligned entropy. [Case–Lutz §4, Theorem 4.9](https://arxiv.org/html/2109.14574v1#S4) states both finite-alphabet identities. Subadditivity and pooling the t component laws bound the normalized rate at tL by that at L after dropping fewer than t short blocks. The cited outer limit along multiples therefore equals the infimum for both rates. The sliding proof uses concavity and at most 2L−2 free digits, with no universal equality. |
| C81-4 witnesses | PASS | The truncated last block has at most b times b^(K−ℓ) preimages. For A = gᴸ−1, prefix mass ≤ A^(−⌊m/L⌋) and A^q cells at qL give the common dimension log_g(A)/L via the type bound and width L. Every 2L−1 window contains an aligned block. The zero frequency (g^(L−1)−1)/A is below 1/g. For biased bits the eventual two-sided cylinder bounds control positive-mass restrictions and countable packing covers. The strong law at each aligned width gives both finite-state rates h₂(p). Eventually maximal tails are null. |
| C81-5 | REVISE §5 only | Complete classes and their cumulative endpoints have uniform marginals. In units of a/log a the earlier count is 1 and the new count is (b−1)t, giving fraction bt/(1+(b−1)t) below t up to a negligible endpoint. Binary midpoint and end limits are 2/3 and 1/2. For k ≥ 3 the margin above the future tail follows from (1−u)(1+2u)/(2(1+u)) > (1−u)/2 ≥ 2^(−k) > ηⱼ. Sine is nonnegative and at least 1/2 on [1/2,7/8], giving 3/16. The antipodal mixture has E[XY] = 0 and E[Y] = (1−abs(I)²)/2 > 0. Slot starts have density zero. Only the all-shift coupled criterion including partial classes is equivalent to normality. Natural order remains open. |
| C81-6 | PASS | I count two definitions and seven theorem signatures in six groups, all uncompiled and outside Kernel-verified evidence. Target 1 covers membership and cardinality bounds, leaving traversal, converse and parity on paper. Target 4 clears only the second inequality of (1.8). Target 6 appends a rational term without primality or distinctness, leaving fractional reduction on paper. The boundary checks exercise all seven, including empty sets for 2a, 2b, 3 and 5, exact 4 ≤ 4 for Target 4, and empty, repeated and composite examples for 6. |

## Remaining corrections

1. [§5, line 719](../../notes/phase81/Primes/README.md#L719) correctly abandons absolute summability because every common-denominator multiple has coefficient one. But full-class PNT and geometric capacity alone do **not** guarantee the claimed positive proportion of large pools. Write Q for the number of pools and y for their width. The mean is of order y/k. Filling ⌊mₖ/y⌋ pools to capacity and one with the remainder respects both inputs while occupying only O(Q/k + 1) pools. For fixed 0 < α < 1 this is o(Q). Cite the Brun–Titchmarsh bound at lines 262–266 instead. If the mean is at least c y/k and the maximum at most C y/k, the fraction at or above c y/(2k) is at least c/(2C−c). Also drop the unqualified smoothing equivalence or specify the norm and bandwidth. A Fejér multiplier 1−abs(h)/H vanishes at H. Bandwidth 2H keeps weights at least 1/2 through H for coefficientwise comparisons.
2. [Line 262](../../notes/phase81/Primes/README.md#L262) and the [repair log at 730](../../notes/phase81/Primes/README.md#L730) should cite **§3.5 Notes**, p. 102, paragraph headed “Section 3.3.” The [book chapter](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/07.0_pp_76_107_Principles_and_first_examples_of_sieve_methods.pdf#page=27) gives Theorem 3.9 with the error factor on p. 90. The [1973 paper, Theorem 2, (1.12), p. 121](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3) supports the strict bound used here.

## Hail replay receipt

On 2026-12-20 I read the three paths under `notes/phase81/Primes/` by binary `git show <reviewed SHA>:<path>`, checked for absence of CR bytes and streamed the concatenated blobs over `ssh -o BatchMode=yes hail` to Bash. Hail reported Linux 7.0.0-43-generic x86_64 and Python 3.14.4. The private directory was `/tmp/p81c-recheck.ujPsSn`. A separate SSH test confirmed its removal. No WSL or shared timing directory was used.

| LF blob | Bytes | SHA-256 verified before and after |
| --- | ---: | --- |
| inputs.json | 1816 | `0c37dd0b9c6486379c77be83f3a483e01c334e1931b150fe35ecd777404c66b3` |
| check_prime_prefix_pools.py | 64719 | `719afe3ad36b9d136e79876d8166ec8082936accf0977e9591f97ca2057ec0e2` |
| expected_output.txt | 2689 | `56416c745d028353e0e707489d3c523ce042601c4353406c98e2f6037f874bf6` |

Equivalent replay commands with the table hashes supplied in a local manifest named `sums` inside the private directory follow.

```sh
set -eu
umask 077
D=$(mktemp -d /tmp/p81c-recheck.XXXXXX)
trap 'rm -rf "$D"' EXIT
cd "$D"
head -c 1816 > inputs.json
head -c 64719 > check_prime_prefix_pools.py
head -c 2689 > expected_output.txt
# Write the three hash and filename pairs above to sums.
sha256sum -c sums
python3 -I -B check_prime_prefix_pools.py >plain 2>plain.err
test ! -s plain.err
cmp expected_output.txt plain
python3 -I -B -O check_prime_prefix_pools.py >opt 2>opt.err
test ! -s opt.err
cmp expected_output.txt opt
cmp plain opt
sha256sum -c sums
```

Both processes exited 0, taking 4.674 s plain and 4.755 s optimized. Each wrote 2,689 stdout bytes and zero stderr bytes. All three comparisons passed. A separate isolated Python walk of the parsed checker counted zero Assert nodes, zero float constants, zero calls with callee `float` and zero Div nodes.

All six checks passed. The 344 partitions and 5,773 fiber probes use deduplication within each (b,k,s). The 230 cuts check aligned enclosures. Control 1B checks every occupied binary pool through k = 16. The 1,000 compositions and 2,260 radix covers accompany aligned/sliding counts 26/26, 184/30 and 765/765. Check 4 reports 280 appends, 469 triangular evaluations and 9,250 off-base residues. Check 5 gives 3330/5051 versus 3330/6542 at binary k = 16 and compares the squared average error against the square of (J/N)·2b/(b−1) for (b,J) = (2,30), (3,25), (10,20). These are finite diagnostics only.
