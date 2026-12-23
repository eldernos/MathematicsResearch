# Phase 81 Wave 3 · Packages A and B · Lean type-to-claim review

**PASS** for the deterministic targets at `40c7521881478ab1fe69d18331ab4ca648d26cb0`. I verified HEAD before editing and compared all 17 theorems and one definition in [Phase81BlockPartitions](../../NormalityChecker/Phase81BlockPartitions.lean) with [Selector §8](../../notes/phase81/Selector/README.md), [Partitions §8.2](../../notes/phase81/Partitions/README.md), [A-review §7](A-review.md) and [B-review §3](B-review.md). Cross-model review is not independent human peer review.

The four A signatures match, with no redundant slot or prefix bounds. B uses the shared namespace `NormalityChecker.Phase81BlockPartitions`. Two B hypotheses were safely dropped, as detailed below. I found no hidden vacuity. Recommended unit **NormalityLogSeries** already contains the imported Phase80SelectorWindow. Wave 4 owns the unit and audit wiring.

## Declaration audit

Each row passes. Line numbers refer to the reviewed source. Division of natural numbers rounds down.

| Line and declaration | Claim and boundary check |
|---|---|
| 54 `normSq_sum_eq_sum_sum` | B helper. Expanding the two real squares gives the real part of the ordered conjugate-product sum, including both orders and the diagonal. Empty sums give zero. |
| 65 `sum_powersetCard_normSq` | B Lemma 3.2, arbitrary complex entries, s ≥ 2. Singleton and distinct-pair inclusion counts give the two binomials. For s = w both are one. For s > w the family is empty and both coefficients vanish when w ≥ 2. At w = 0 or 1 the off-diagonal difference itself vanishes even when truncated subtraction gives choose(0,0) = 1. Thus s ≤ w is dispensable here. |
| 151 `avg_normSq_powersetCard` | B Lemma 3.2, unit entries. With w ≥ 2 and 1 ≤ s ≤ w the subset count, s, w and w − 1 are positive. Singleton enumeration gives 1 at s = 1. At s = w the correction vanishes, leaving the squared population mean. No empty-family average. |
| 231 `exists_frequent_value` | B pigeonhole step. Integer interval size 2H + 1 gives the exact multiplicity threshold by multiplication. At w = 0 choose zero, and H = 0 forces all entries zero. The header's “most frequent” is stronger than the existential guarantee. Neither maximality nor an exceptional label is needed for this step. |
| 257 `sampling_loss_lt` | B Proposition 3.3 arithmetic. The threshold forces f > 0. For f < w the correction is at most 1/(f+1) < (2H+1)/w, zero at f = w − 1. For f ≥ w the numerator is negative in ℝ, so dropping f < w is sound. A nonconstant pattern still supplies f < w before using s = f+1 in the average. |
| 276 `shellLabel` | B definition. Positive width permits quotient and residue. Use the inverse of B's label-to-position permutation for each full block. The final partial block starts at residue zero and proceeds in order. |
| 279 `shellLabel_lt` | B range. Finite values and residues are below w even outside the shell. At w = 1 every label is zero. |
| 287 `shellLabel_inj_of_div_eq` | B helper. Equal quotients select the same branch. Permutation injectivity or direct equality gives equal residues, hence equal slots. No global injectivity assumed. |
| 308 `card_shellLabel_block` | B Theorem 2.1. For j < N/w and i < w the unique offset is the inverse image of i. The half-open interval excludes the next block. No full block is asserted for N < w. |
| 351 `card_shellLabel_le` | B shell count. Quotients inject each fibre in the first N slots into 0 through ⌊N/w⌋. The extra one covers a remainder and is harmless at exact multiples. Empty shell or i ≥ w gives zero, N < w gives at most one. |
| 369 `exists_block_in_window` | B §8.2. Rounding a up skips at most w − 1 slots, so K ≥ 3w suffices even at a = 0. The conclusion gives one aligned block. Shell containment and the stronger two-block count require separate arguments. |
| 382 `two_mul_sum_Ico_pow_three` | B helper. Telescoping over [a,b) with a ≤ b avoids subtraction. Equality of endpoints gives the empty sum. |
| 391 `sum_div_le_div_sum` | B helper. Multiplying each floor by the common positive divisor recovers at most its numerator. Summing works also on the empty set. |
| 399 `shell_sum_le` | B finite count. Split after ⌊r/2⌋, use monotonicity on the late part and floor only after summing for its upper bound. Both power differences are nonnegative and equal twice their geometric sums. At r = 1 the early term is zero. Extend positive widths to index zero by w(0) = w(1). No growth or limiting density follows from monotonicity alone. |
| 451 `slot_partition` | A. The unique quotient is i/w inside the complete region. Any admissible block ends at or before its upper boundary, excluding the remainder and all slots when N < w. |
| 470 `complete_block_retained` | A. The even base forces odd N by the integer start equation. Rounding a up loses at most w − 1 slots, so K ≥ 2w − 1 and the region bound suffice. The last retained odd index is base − 1. For N = 9, w = 2, a = 1, K = 3, r = 2, x = 18 the base is 16 and block 1 contributes 13 and 15. |
| 495 `grid_endpoints` | A. J > 0 makes the ceiling formula safe. Greatest admissible indices are ordered, and both rounded endpoints lie below or at their targets, so neither loss truncates. K = 0, equal endpoints and repeated grid points when J > K are allowed. |
| 549 `selected_prefix` | A. All completed blocks count and only blocks starting before j can count. Both bounds cap at N/w. They agree at j = 0, block boundaries and beyond the complete region. The pick condition is needed only on full blocks. |

The finite Lean results do not establish permutation exposure, the conditional modulus argument as a whole, moving-block estimates, concentration or normality. The proposed fibre count in B §8.2 is outside these targets.

## Hail receipt

Via `ssh -o BatchMode=yes hail`, I copied the Lake cache and project configuration from read-only `~/phase80-hail` into a private `/tmp/p81ab.XXXXXXXX` directory with umask 077. The committed source and remote input both had SHA-256 `81a5330b6725652ccc32622627a4e1636eb8a53826234db6cb677f6b12605f6c`. Lean 4.36.0 on x86_64 Linux reported commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.

The first scratch import missed an object emitted beside the source. I repeated compilation into Lake's search path and imported that fresh object in a separate file.

```sh
p=NormalityChecker/Phase81BlockPartitions
lake env lean -DwarningAsError=true -o ".lake/build/lib/lean/$p.olean" "$p.lean"
echo 'import NormalityChecker.Phase81BlockPartitions' > Check.lean
awk '/^(theorem|def) / { print "#print axioms NormalityChecker.Phase81BlockPartitions." $2 }' "$p.lean" >> Check.lean
lake env lean -DwarningAsError=true Check.lean
```

Both commands exited 0 on replay. Zero warnings, zero `sorry` dependencies. Both scratch directories were removed by EXIT traps. The 18 printed dependency sets were as follows.

| Exact axioms | Declarations |
|---|---|
| `Quot.sound` | `shellLabel`, `shellLabel_lt` |
| `propext`, `Quot.sound` | `shellLabel_inj_of_div_eq`, `exists_block_in_window`, `slot_partition` |
| `propext`, `Classical.choice`, `Quot.sound` | All 13 remaining rows in the audit table |
