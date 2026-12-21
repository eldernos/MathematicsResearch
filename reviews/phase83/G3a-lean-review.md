# Phase 83 G3a · Independent Lean audit

**REVISE** — The 27 declarations are proved or defined as written. The last theorem cannot be instantiated with the positive lengths of any supplied Schedule. The abstract probability theorem gives simultaneous convergence of complex prefix averages for countably many tests under its structural and conditional-mean hypotheses.

Reviewed [Phase83ShellAssembly.lean](../../NormalityChecker/Phase83ShellAssembly.lean) at `d21a67b30c41471789cab9c5cee438e984c77f27`, tree `9d769c925175983d0cba558eb8cbffb1b9e2f93c`. Independent sub-agent review. Cross-model review is not independent human peer review.

## Findings

1. **Schedule compatibility failed (445, 834–853).** At r = 0, hDK requires |D| 9^K(0) ≤ 1. Since D is a nonzero integer this forces |D| = 1 and K(0) = 0, contradicting Schedule.K_pos. Even without Schedule, at α = 1 and r = 1, K(1) = 0 is forced and n = 5 is safe. Then hab requires a positive width inside an empty interval. The theorem does have instances. Take α = 81, D = −1, K(r) = floor(r/4), w = max(1,K), a = 0, b = w and M equal to the block mean on safe starts and zero elsewhere. The first four shells are empty. For a usable tail result, require hDK and the block and observation conditions only eventually and intersect those tails in the proof. For |D| = 1 the eventual size bound follows from 4K ≤ r. For larger |D| equality at r = 4K leaves no slack. Check that bound separately.
2. **Application conditional (741–785).** hmean bounds the sum of norms of conditional expectations at j0 over all 4N+1 positions. It does not state the pointwise comparison in the file header. For α = 1 the actual shell has 2N starts. hW identifies Z with shifted W for every n, so zero padding past the shell is generally incompatible. Supply control of the extra positions or restrict hmean to the actual shell length and hW to that range. The proof only needs actual prefixes. The concrete product law, filtration, finite nets and restrictions, retained blocks, upper trim, conditional-expectation comparison, extension to all points and finite frequency maximum remain paper obligations. No unconditional normality claim follows.
3. **Imports passed, registration pending.** Both Phase82 imports belong to NormalityLogSeries and descend through Phase81BlockPartitions. The three Mathlib imports supply Borel–Cantelli, normed limits and exponential bounds. A topological sort of the combined local import closure of the unit and this file succeeded (104 nodes). At this revision neither docs/data/lean-units.toml nor NormalityLogSeries.lean lists Phase83ShellAssembly. Register and sync before relying on a unit build. The sole concentration invocation uses Phase82ExposureMartingale.shell_failure_bound_paper. No duplicated Azuma proof or occurrences of `sorry`, `admit`, `axiom` or `native_decide` in the source.

## Declaration audit

Line | Declaration | Result and check
---:|---|---
58 | shellStarts | Pass. Natural ceilings give the half-open shell for positive α and N.
61 | safeStarts | Pass. Lower trim includes equality at N+r+2K+1. No upper trim.
65 | slotValue | Pass. Integer base cast to real before odd subtraction, without natural truncation.
70 | blockMean | Pass. Real inverse width times complex sum norm. Positivity and exact width come from callers.
75 | shellConst | Pass. Real 7000 + 5√(45(1700+450α)/α) at positive α.
77 | card_Ico_ceil_le | Pass. Cast subtraction only after ordering endpoints. Empty interval covered.
86 | mem_shellStarts | Pass. Positive division gives normalized membership in [1,3], weakening the strict upper edge.
99 | card_shellStarts_le | Pass. 2N/α + 1 ≤ 4N + 1 for α ≥ 1/2 and N ≥ 1.
111 | card_unsafe_le | Pass. Failed trim lies strictly below the new cut. Ceiling costs at most one even if all starts fail.
133 | safe_slot_ge | Pass. Floor loses less than two and i+1 ≤ K bounds the odd offset by 2K−1.
141 | nat_le_sqrt_three_pow | Pass. Natural square bound r² ≤ 3^r transfers to reals, including zero.
249 | shell_block_mean_le | Pass. See rate calculation below. Nonempty example r=4, N=81, α=1, K=w=1, D=−1, block [0,1), safe n=88.
377 | shell_total_le | Pass. Complementary filters partition the shell. Only M ≤ 1 is needed off the safe set.
413 | ae_eventually_notMem_of_summable | Pass. Finite measure permits real conversion, domination forces nonnegative bounds, first Borel–Cantelli needs no independence.
429 | ae_forall_eventually_notMem | Pass. Countable intersection permits a different threshold for each test.
441 | Schedule | Pass. Positive K, w ≤ K, nonnegative log size, eventual 4K ≤ r and vanishing entropy ratio. Constant K=w=1 and Hr=0 qualify. Divergence is separate.
454 | shellFailureBound | Pass. Real exponential with negative ε²N/(1024K), multiplicity 4(4N+1) and log cost Hr+w log(2H+1).
460 | summable_shellFailureBound | Pass. Entropy and K² ≤ Kr/4 absorb prefactors into half the decay exponent. The remainder dominates r eventually, giving exp(−r), including H=0.
551 | ae_eventually_shell_centered_small | Pass. For a standard Borel probability space, monotone cuts, nesting at 8K, measurability, unit bound, capacity and net bounds feed Phase 82. Countable pairs (test,k) with tolerance 1/(k+1) give every positive tolerance, uniformly over finite indices and prefixes through 4N+1.
600 | shellCut | Pass. Natural ceiling of real 3^r/α.
602 | shellStarts_eq | Pass. Exact consecutive cuts by the power identity, independent of positivity.
608 | shellCut_succ_sub_le | Pass. Natural difference matches interval cardinality, including repeated cuts.
619 | tendsto_prefix_avg_of_shell_prefix_small | Pass. For α > 0 complete shells cost at most ε3^R/2, partial top at most ε3^R, and 3^R ≤ αM. Fixed initial sum divided by M vanishes.
715 | ae_tendsto_prefix_avg | Pass. Applies the deterministic limit pointwise on an already simultaneous event. No new countability assumption needed.
741 | ae_tendsto_prefix_avg_of_azuma | Pass conditional on finding 2. Intersect events at half tolerance, split centered sum and mean, then use nonnegative prefix domination. Singleton tests and nets, zero observations, constant cuts, K=w=1, Hr=H=0, netSize=1 and c=N satisfy the abstract bounds.
790 | shell_rate_div_tendsto | Pass. Diverging K kills the inverse eighth root. Eventual 4K ≤ r makes the normalized exclusion O((r+1)/3^r).
834 | shell_total_eventually_small | Revise applicability per finding 1. Eventually K ≥ 1 permits the finite estimate. Conclusion is one-sided, so literal two-sided little-o for arbitrary signed M would require more control.

## Rate calculation

With q = K^(1/8) ≥ 1, q⁸ = K, J = ceil(q) and ε = 1/q⁴ = K^(−1/2). The natural quotient in ceil_term_le contributes at most 4q⁷ per start including the factor two. With at most 5N starts, J+1 ≤ 3q and inner_le bounding the inner expression by q¹²(1700+450α), sqrt_term_le gives the radical coefficient times Nq⁷. The moving frequency is 6D. The slot bound licenses denominator_sum_error, at most 270 per start using r,K ≤ √N and the explicit size assumption. Dividing by w costs at most 5/q⁸. Thus the nonradical coefficient is bounded by 5(20+5·270) = 6850 ≤ 7000. The deterministic branch reaches the total estimate independently of the probability branch.

## Hail receipt

Verified HEAD and tree before writing. Streamed raw bytes of `git show HEAD:NormalityChecker/Phase83ShellAssembly.lean` over `ssh -o BatchMode=yes hail`. Local and remote LF SHA-256 both matched `61b67ed2f0b4af686a8978687164bad72a725d98a44e4e7e14aa059a89d507f8`. Private mktemp directory removed by EXIT trap. From ~/phase83-hail with the Elan bin directory prepended to PATH, both commands exited 0 without warnings.

```sh
lake env lean -DwarningAsError=true /tmp/p83_g3a_rev.nvMdzp/Phase83ShellAssembly.lean
lake env lean -DwarningAsError=true /tmp/p83_g3a_rev.nvMdzp/Audit.lean
```

Audit.lean copied the streamed source and appended fully qualified `#print axioms` commands for every row above. **27/27** reported exactly `[propext, Classical.choice, Quot.sound]`. This checks the standalone source against Hail's installed dependencies. It does not certify a full unit build.
