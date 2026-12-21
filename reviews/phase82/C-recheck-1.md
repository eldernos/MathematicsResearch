# Phase 82 Wave 3 · Package C independent recheck

**REVISE** for one overstatement in the finite certificate description. The repaired Proposition 2.2 gives correct sufficient thresholds. The claim that these are exact universal separation thresholds is refuted in base 27. This does not affect the full-chunk linear transfer or its cost bounds.

Before editing I verified clean HEAD `f5a29c7f59259b4adac17fb0ba454535fa5591bb` and tree `5ded3a30ca125ebf2a4151155c178f1fb136aff5`. I checked the [prior review](C-review.md) against the [repaired note](../../notes/phase82/Costs/README.md), [checker](../../notes/phase82/Costs/checker.py), [inputs](../../notes/phase82/Costs/inputs.json) and [expected output](../../notes/phase82/Costs/expected_output.txt). Cross-model review is not independent human peer review. Finite checks prove finite facts only.

## Remaining issue

At base 27 take K = 5 and j = 4 in any complete safe chunk. Since Bₙ = 2⌊(3n − r)/2⌋, adding four to n adds exactly 12 to Bₙ. Hence D = 12 > 10 = 2K for **every** alignment. The K = 4 witness has D = 8 and every K ≥ 6 passes the strict sufficient test. Thus the universal separation threshold here is 5. In general D > α(K − 1) − 2, so even equality α(K − 1) = 2K + 2 suffices.

At README lines 198 and 557 and checker lines 11, 825 and 838, qualify the thresholds as those of the **strict sufficient inequality** b^(K−1) > 3^(2K+2). The checker compares adjacent powers for that inequality. It does not establish minimality for the geometric event. Keep the 43 and 6 values for that test. Also distinguish the K = 10 spot check at checker lines 826–830 from the all-K deduction for b ≤ 9, which follows directly from b ≤ 3². No output change is needed.

## Dispositions

| Obligation | Result | Evidence |
| --- | --- | --- |
| C1 sampling and endpoints | PASS | One exception gives s = w and zero pattern loss. The envelope at (6,1) uses s = 3 and gives 1/5. Both starts are safe, so uₙ₊ⱼ < Eᵣ ≤ 3N even when w divides N. The sign fixture fixes d = 1 and the complementary product counts both backgrounds and only truncated slots. |
| C1(a) base 2 | PASS | The first safe lower cut is N + 1. For K = 93,94,95, αK < 60 = 2w − 2, and each increment of three adds less than two. Evenness thus gives A,D ≤ 2w − 2 throughout. A + D > α(2K − 1) − 4 > 2w − 1 gives D > a on chunk 1. For arbitrary alignment the stronger real upper estimate holds at 102,103,104 and propagates by the same step. The two K = 120 witnesses have different regimes as required. |
| C1(a) other bases and full chunks | PASS | D ≥ K − 2 > 2w − 1 for b ≥ 3 and K ≥ 4. In base 3 the second chunk ends at lower offset 2K − 1, beyond the block ending at offset 6w − 2 when w ≥ 3 (K = 4 through 8 check directly). For b ≤ 9, D < 2K. Only the two upper cuts and the history at the first start enter the fresh-block argument. |
| C1(a) separation | REVISE | The strict power test switches at 42→43 for 10 and 5→6 for 27, with equality at 5 for 27. The stronger certificate wording fails as above. |
| C2 and C4 | PASS | The hypothetical birth charge is a lower bound. The chord signature has no K argument. The open signatures remain proposals. No new Lean proof is claimed. |
| C3a internal nets and Lemma 4.0 | PASS | Replacing zero costs at most two centers. At m ≤ 4N − r − 2 the ratio of (7/8)aₘ to the net radius is at least 63/16 > 2. Thus the separated family survives arbitrary union centers. Combining the two covers and zero adds at most ln 3 to the larger entropy. |
| C3a cutoff and gain | PASS | 2(⌊r/2⌋ + 1) ≥ r + 1 with equality for odd r. Late tower indices differ by at most one. Adjacent schedule ratios tend to one by the two monotonicities. Dividing the fixed-class order by X/L gives order ψ(L)/ln L. Every large integer occurs as L, so the little-o criterion is necessary and sufficient. ψ(t) = ln t gives no gain. |
| C3b cap, crossing and comparison | PASS | The end-shell count forces wᵣ/r → ∞ for a little-o improvement. At ⌊r/4⌋ + 1 the fixed-frequency ratio 9^K/√N stays ≤ 9 and both errors vanish. Superlinear widths defeat those estimates. At K = r the upper cut stays below 3N. The final start crosses if K − r > α + 2 and is dropped. The negative singleton gives precisely the hypothesis of LS-23 Theorem 3.4 for each class. |
| §6 nonlinear interface | PASS as conditional | A singleton at a straddling cut can change the intercept. Other-block conditioning extracts scaled exponentials. The later phase costs O(3^(−N) b^K 9^K) with h in the constant. Frozen η/2 atoms fix the slope while variances may vary. Sum starts for each lag and difference before taking the supremum. The growing-range estimate and regular-stratum passage remain premises. |
| §7 coverage and rounding | PASS apart from B.3 wording above | B.2 rounds the upper expression upward before flooring. D.3 uses opposite denominator endpoints, subtracts an upper bound for lower drift and compares later upper to earlier lower. D.4 uses directed bounds. Interior slices, sampled prefixes, entropy proxies, omitted moment constant and four square-root samples are identified. |

## Hail replay

At 2026-12-21 09:21:45 UTC I streamed a Git archive of the three reviewed blobs through `ssh -o BatchMode=yes hail` into a private `mktemp -d /tmp/p82recheck.XXXXXXXX` directory with umask 077. Hail ran Python 3.14.4. No WSL or shared timing directory was used. The exit trap removed the directory and confirmed its absence.

~~~sh
python3 -I -B checker.py >plain 2>err
python3 -I -B -O checker.py >opt 2>opterr
cmp plain expected_output.txt
cmp opt expected_output.txt
cmp plain opt
~~~

All five commands exited zero. Both stderr files were empty. Both runs reported 445 checks and zero failures. All three outputs had 29 lines, 2,406 bytes and SHA-256 `3fdf87fa5cb2e3aa08fba5c00a3f5d4d3688b9887958e92f83cbd96cdf008bb7`.

| Input | SHA-256 |
| --- | --- |
| checker.py | `919ea54c077a6c90f7016f5a85d3b3eb4988ce77b90e405bb59087730c2cfae9` |
| inputs.json | `b1cdbe3268a50388fd52f2716c0e06569a001bc01bbbca66215798d1cc1ee142` |
