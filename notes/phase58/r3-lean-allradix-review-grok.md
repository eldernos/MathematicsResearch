# Phase 58 W3 review · Grok 4.7 xhigh

**Verdict: Accept.**

Audited, read-only: `NormalityChecker/Phase58AllRadixQuadratic.lean`, `notes/phase58/w3-lean-allradix-sol.md`, and `notes/phase58/w1-c-allradix-quad-sol.md`. This file is the only write. No commit.

No Critical, Major, or Minor findings. One Nit is recorded at the end. It does not change a constant, an interval inequality, or a public hypothesis. Cross-provider AI review is not independent human peer review.

## Hash and forbidden tokens

Local and Hail copies are byte-identical. Both SHA-256 digests are

`92a80f01a79b9ce91882fe4c2a63b69976e2d2508b4131efc71aafd7ff4f85aa`

for the 80,326-byte file, with 1,710 newline bytes. This is the digest recorded in `notes/phase58/w3-lean-allradix-sol.md`. Hail path: `~/phase38-full-gate/NormalityChecker/Phase58AllRadixQuadratic.lean`, worktree `bc6fae863988909e7295fdf04cbf49833ffeab71`, file untracked there as on the local branch.

A byte scan of that file for `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, and `unsafe` returned count 0 for each token.

## Hail build

Lean 4.36.0, Linux x86_64, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, with `PATH` prefixed by `$HOME/.elan/bin`. Before the build, the cached `.c`, `.olean`, `.olean.server`, `.olean.private`, and `.ilean` artifacts of `Phase58AllRadixQuadratic` were removed. `Phase58SaturationEndpoint` was not modified: its trace and `setup.json` kept mtimes `1796951562` and `1796951554` and sizes 3,475 and 2,161,908 bytes. `.lake` was not reset.

`/usr/bin/time -p lake build NormalityChecker.Phase58AllRadixQuadratic` exited 0. Wall time 8.57 s, user 28.51 s, sys 1.90 s. Lake built `NormalityChecker.Phase58AllRadixQuadratic` in 6.9 s and completed 7,641 jobs. The log contains no `warning:` diagnostic and no error diagnostic on this module. Replay of cached dependencies reprinted stored `info` traces from `ClassicalDigitObstructions.lean` and `Phase56Quadratic2320.lean`, including `ring_nf` suggestions whose text says the `ring` tactic did not close an intermediate goal, and `#print axioms` lines for Phase 56 declarations. Those lines are informational replay output. The Phase 58 line is the successful build.

`/usr/bin/time -p lake env leanchecker NormalityChecker.Phase58AllRadixQuadratic` exited 0. Wall time 6.31 s, user 2.87 s, sys 3.47 s. The checker log is empty apart from the timing.

`lake env lean --stdin` imported the rebuilt module and ran `#print axioms` on all 41 public theorems, then `#check` on the coefficient and witness statements. Wall time 2.70 s, user 1.59 s, sys 1.38 s, exit 0. Stdin was used; the temporary logs were deleted. No Lean source was left on Hail.

Each of the 41 theorems depends on exactly `[propext, Classical.choice, Quot.sound]`. The parser found 41 axiom rows and 0 mismatches. There is no `sorryAx` and no module axiom.

## Coefficient

`radixK b` is `pairNum / pairDen` at `L = radixDepth b` and `D = postRunBump b L`. Even radices use depth 1 and base factor 2. Odd radices use depth 2 and base factor 1. `postRunBump` is the natural-number minimum of `h(b-1)b^L` and `h(b^{L+1}-1)-2(b-1)^2`, which is the post-run charge of the source note.

`radixK_even` states, for even `b ≥ 2`,

\[
K_b^+=\frac{3b-2}{2(b-1)}.
\]

`radixK_odd` states, for odd `b ≥ 2` (hence `b ≥ 3`),

\[
K_b^+=\frac{b^2+D_b}{(b-1)(2b+3)/2+D_b},\qquad D_b=b^3-2(b-1)^2-1,
\]

with `D_b` defined as `oddBump`. These are the source-note formulas. The evaluated theorems give `K_2^+=2`, `K_3^+=1`, `K_4^+=5/3`, `K_5^+=117/118`, `K_8^+=11/7`, `K_9^+=227/228`, and `K_10^+=14/9`. Direct substitution agrees: for base 5, `D_5=92` and `(25+92)/(4·13/2+92)=117/118`; for base 9, `D_9=600` and `681/684=227/228`.

The integer interval inequality is `radix_pairInterval_explicit`. For `b ≥ 2`, irrational `y ∈ [0,1)`, `B > 0`, and `y^2+By=C`, every `L ≥ 1` and every `D ≤ postRunBump b L` give

\[
\operatorname{pairNum}(v-u)\le\operatorname{pairDen}\cdot P(u,v)+\operatorname{pairError}\cdot(A(N)+1)
\]

on `0 ≤ u ≤ v ≤ N`. `pairNum / pairDen` is the source ratio `(hb^L+D)/((b-1)+(Γ+DL)/2)`. The carries are positive by irrationality, even and at least 2 on a regular even-radix cut, and the empty-run charge is paid by the unordered excess `(q-1)_+`. `sqrtCountBounds` is the strict-filter form of `liminf A(N)/√N ≥ √K` and `limsup A(N)/√N ≥ 2√(K/π)`. The frequent half uses the Phase 57 quarter-circle bound `∑ a_i √(N-i) ≤ c(πN/4)+D√N`.

## Thresholds and hypotheses

The elementary eventual and frequent bounds are `monic_allRadix_bounds`: `sqrtCountBounds (radixK b)` for both orientations. The `23/20` eventual bound is separate. `normalized_eventually_23_20` and `monic_allRadix_eventually_23_20` state

\[
\sqrt{(23/20)K_b^+}\,\sqrt N < A(N)
\]

for all large `N`, in both orientations for the monic theorem. `#check` shows the real quotient `23/20`, and the binary and quaternary witnesses are `√(23/10)` and `√(23/12)`.

The `23/20` proof applies `binaryOnes_eventually_strict_23_20_of_interval_of_atomic` to the proved theorem `atomicApproxExclusion23_20`. That identifier is not a hypothesis. The interval input passed to the transfer is the new `radixK` bound; the `εN` slack of the transfer is superfluous because the error is already `F(A(N)+1)`. The resulting axiom list is the standard triple, so the dependency does not add `sorryAx` or another axiom.

Public hypotheses were read from the source and checked on the elaborated types. They are radix bounds, irrationality, root order, integer sum and product, and, where stated, a positive leading coefficient or divisibility by a radix power. No public theorem takes `RidoutDyadic` or `SaturationEndpoint`. The module does not import `Phase58SaturationEndpoint`, and those names do not occur in the file. This matches the source note: the direct orientation is unconditional, and the opposite orientation remains an external Ridout input and is not claimed here.

## Orientations, nonmonic loss, and witnesses

Counts are the repository definitions `nonzeroCount` and `nonmaxCount` from `Phase57QuadraticFamily`: the first `N` greedy digits, `wordAt b 1`, with index zero unused in `radixCoeff`. `nonmaxCount_eq_nonzeroCount_conjugate` is the digit complement for an irrational and an integral trace. `monic_allRadix_bounds` assigns nonzero digits to the larger root and nonmaximal digits to the smaller root.

If `a ∣ b^t`, `localized_monic_allRadix_bounds` keeps `radixK b` on both orientations. The shift `digitCount_scale_pow` removes exactly `t` digits. For arbitrary `a > 0`, `nonmonic_allRadix_bounds` uses `w = Nat.clog b a + 1` and stores `radixK b / w^2` in `sqrtCountBounds`. On the square-root scale that is division by `w` once, since `√(K/w^2)=√K/w`, for both the eventual and frequent thresholds. This is the carry-window factor `1+⌈log_b a⌉`. The sharper digit weight `W_b(a)` remains a paper argument in the source note, as the solution note says.

The seven concrete pairs are `√2` with `-√2`, `φ` with `1-φ`, `√3` with `-√3`, `√5` with `-√5`, `√8` with `-√8`, `√12` with `-√12`, and `φ-6` with `-5-φ`. `concrete_allRadix_bounds` gives `sqrtCountBounds (radixK b)` for every pair and every `b ≥ 2`. The specialized theorems use `1`, `5/3`, `117/118`, `11/7`, and `14/9` at bases `3, 4, 5, 8, 10`. Nonsquarehood of `8` and `12` is the strict gap between consecutive squares. The negative-trace pair is proved from the golden-ratio equation `φ^2=φ+1`, and both roots are shown to be negative.

`sqrt_two_binary_quaternary_eventually` is the `23/20` bound for both orientations of `√2` in bases 2 and 4. `nonmonic_sqrt_two_examples` is `2X^2-1` at `±√2/2`: base 4 keeps `5/3` because `2 ∣ 4`, and base 3 uses `clog_3 2 = 1`, hence `sqrtCountBounds (1/4)` on both orientations. `#check` shows those constants. The statements are inhabited by these roots; the proofs call the general theorems on them.

## Findings

**Critical.** None.

**Major.** None.

**Minor.** None.

**Nit.** In `localized_monic_allRadix_bounds` the hypothesis `0 < a` is bound as `_ha` and is not used. For `b ≥ 2`, divisibility `a ∣ b^t` already excludes `a = 0`. The elaborated statement still contains `0 < a`, and the zero-loss conclusion is unchanged.

## Evidence

The interval inequality, the elementary eventual and frequent bounds, the `23/20` eventual bound, the zero-loss divisible case, the carry-window nonmonic bound, and the concrete root witnesses are kernel-verified by the module above. The Phase 56 atomic exclusion and the Phase 55 transfer are imported kernel theorems, visible in the axiom closure, and this review did not reopen their Fourier leaves. The sharper weight `W_b(a)` and the Ridout orientation stay outside this module, with the labels already given in the source note. The occupied-cut slack table in the solution note is a finite certificate and was not re-executed here. No benchmark or registry status changes. Cross-provider AI review is not independent human peer review.
