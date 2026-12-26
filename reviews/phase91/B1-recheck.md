# Phase 91 Package B1 re-check

**ACCEPT WITH MINOR NOTES** · 0 Blocker, 0 Major, 3 Minor

Reviewed `d8c4969e7351d5a0822dfdde1b7deb11de8b1523` against [the original review](B1-review.md) and the changes since `9174ad639adc2e8fcb2954cca6f27708f7297ce6`. All five major mathematical and source corrections hold. Three local inaccuracies remain. None changes a theorem conclusion or the executable interface. Cross-model review is not independent human peer review.

## Remaining findings

1. **Minor · Window counts.** [Primes §§2 and 6](../../notes/phase91/Collatz/Primes/README.md#L65) (lines 65 and 161) overstate the minimum residue-class size. At length 4 and width 2 the starts are {0, 2} and {1}. For length n the minimum is ⌊(n − ℓ + 1)/ℓ⌋, at least ⌊n/ℓ⌋ − 1. This grows linearly for fixed ℓ, so the Hoeffding union bound retains exponential decay.
2. **Minor · Host attribution.** [Provenance §3.2](../../notes/phase91/Collatz/Core/Provenance.md#L56) attributes Theorem 1 to a “multiplicative-order invariance theorem.” [rStation 393 v1, §1](https://rstation.ai/problems/collatz/papers/393/v1) describes a Fourier argument using a lower bound on the order of p modulo qⁿ, credited to Host through Lindenstrauss, Meiri and Peres, Proposition 4.1. Use that description. The authors explicitly cite Host secondhand.
3. **Minor · Private inventory.** [Provenance §4](../../notes/phase91/Collatz/Core/Provenance.md#L85) reports 16 private helpers. Counting declarations in the [module](../../NormalityChecker/Phase91CollatzCut.lean) gives 19 private theorems plus one private definition, `eraseFirst`. Report these separately or omit the private total. The public count is correct.

## Disposition of the five majors

1. [Core §3.3](../../notes/phase91/Collatz/Core/README.md#L328) charges generation separately. Geometric replay costs sum to O(N²) for the size-bounded schedule. For arbitrary generators the completed eligible prefix and block-length cap are monotone. Each fixed index eventually enters once, giving O(log N) replays of at most O(N²) each and O(log N) active states. The finite-list implementation advances all supplied states.
2. [Primes §7.3](../../notes/phase91/Collatz/Primes/README.md) uses separate minimizing subsequences. Each internal offset law has sliding weight m/(N − M + 1). For (M,L,N) = (2,3,30) the remainder has 29 − 20 = 9 starts. Concavity permits dropping its nonnegative entropy contribution, including zero weight by omission. The normalized multiplier tends to one at fixed M,L. Sending L to infinity removes the 2M/L loss.
3. Primes §§2 and 4 and [Check 2](../../notes/phase91/Collatz/Core/check.py) agree on shifts by the preceding cumulative length. Low-first input against chronological reset gives carry (2,3), first difference 6 and 21/49 differences. Printed input against reversed reset gives (1,3), index 2 and 25/49. Reversing one row loses simultaneous reflection without refuting Theorem 2.2.
4. [Provenance §§2–3](../../notes/phase91/Collatz/Core/Provenance.md) now matches rStation 393 v1 on the weighted address, prescribed parities and binary construction omitting digit j at multiples of K under (4). See Minor 2 above for the proof credit. [Plasma](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/paper/parts/p03_long_parity_words/joint_digits.tex#L52-L61) fixes coefficients in advance and gives sampled law times fair bits. Fixed-weight counting is separate from fair-input testing. [Case–Lutz §4, Theorem 4.9 and Corollary 4.10](https://arxiv.org/pdf/2109.14574#page=27) support the aligned characterization and pair version. The revised text distinguishes BHV §5 from [Kozachinskiy–Shen](https://arxiv.org/abs/1701.09060) on sliding frequencies.
5. I fetched all nine public file/pin combinations in Provenance §2.1 and reproduced every SHA-256, including both introductions, the inventory, machinery and [wiki entry](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_index.md). Tier 0 applies only to L14162. The stronger paired bound using `entropy_rows` remains Conditional.

## Disposition of the six minors

1. Core §§2.5 and 3.1 give odd-tail error 1/(2d), mixture mass 1/2 + 2⁻ᴺ⁻¹, stationary residual versus fresh-run tails, and the deterministic shift error separately from sampling fluctuations.
2. Core §3.2 makes zero discrepancy and zero edits unrestricted. Prefix minima enforce all widths and the edit cap. The cost includes enumeration, the outer level loop and distinct sorting, hashing and scan assumptions.
3. The paper schedule tests completion within c₀s before reading the next length. Old sites, complete tiles, seams and the unfinished tile give emitted error below 6/j. Each edit changes at most ℓ starts, adding at most 6ℓ/j after normalization. Using ε/(1 + ℓ) suffices. Code checks individual certificates.
4. Primes §§2, 5, 6 and 8 handle within-class independence, the active shell even with bad primes first, N ≫ 2ᴷ, δ₀ = 1, the unit interval for δ and the trivial Dirac endpoint. See Minor 1 above.
5. Primes §7.4 uses uniform violating lists in shrinking convex neighborhoods along a subsequence. The componentwise chord contradicts their entropy lower bound. Second countability and rational gaps suffice for Borel–Cantelli. The mixture tests the inference alone.
6. The public increase is 26 − 7 = 19. Reverse streaming has a separate entry point. Check 3 tests the complemented first parity for (−1,−1). Duplicate pairs establish dependence beyond finite prefixes. See Minor 3 above.

## Verification

From [Core](../../notes/phase91/Collatz/Core/) I ran `python -I -B check.py` and `python -I -B -O check.py`. Both exited 0 with empty stderr and matched [expected.txt](../../notes/phase91/Collatz/Core/expected.txt) byte for byte, 804 LF bytes, SHA-256 `2a6273dbcf55889d70f0e5631b756ef513c5297a0a1d6fbcb9b13bad24e106b5`. All six controls passed. The three scripts contain zero assertions and zero floating-point literals or arithmetic. The checker references the float type in its AST guard. This is a finite certificate. The Lean source is unchanged from the accepted Hail audit, which I did not rerun.
