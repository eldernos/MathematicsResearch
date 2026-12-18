# Changes from 1.3 to 1.4

15 December 2026 · Normal subsums of the logarithm series at iterated-logarithm cost

The two main bounds and the mathematical conclusions of Sections 8–14 are unchanged. No priority claim is made.

- **Section 1.** State the quantifiers before the application. The same selection serves the prescribed sequence at every real cutoff and in every base divisible by three. Explain the cancellation of powers of three, the distinction between terms and changed digits, and the allowance of at most five terms through 10¹⁰⁰. Change the opening summary of the split from integer to rational coefficients, matching the existing Corollary 5. Keep the equal-coefficient case and the open status of log 2 explicit.
- **Section 2.** Credit Bailey and Crandall, Corollary 4.9(i),(v) and Theorem 4.12 in the 20 March 2003 manuscript. Apply part (v) at base 3 with c = 5 and f(i) = T_{i+2} to exhibit the earlier single-subsum case at the same cutoff bound. Distinguish binary perturbations of exponents from selecting actual terms for simultaneous translates. Remove the general computable-normal-number aside and its citation.
- **Sections 3–7.** Keep the candidate sets, constants, period, exclusion, tail and copying estimates. Specify uniform computability where an effective search and path are asserted. State the deficit bound as a consequence of the recurrence. Preserve the unrestricted choice of subset and the passage from stage endpoints to real cutoffs.
- **Section 8.** Replace the comparison with an unpublished ternary argument by an explicit enumeration of rational multiples fixed before selection. Display the cross term for division by a positive integer and specify integer frequencies for the joint character test.
- **Sections 9–10.** Specify positive odd support, bound the bases in the enumeration, fix the mesh-point choice and block order, and expand the room and shadow estimates. Prove closure of the empirical limit set by a subsequence argument. Keep the periodic approximation self-contained and give the intervals witnessing upper discrepancy one. Remove the reference to an unpublished precursor.
- **Sections 11–12.** Spell out the initial tower induction, endpoint grid, precision and uniform passage from dyadic errors to discrepancy. Give the four-logarithm contradiction and the explicit comparison of the grid denominator with the next cutoff in the obstruction argument.
- **Sections 13–14.** Display the supremum over rectangles, signed phase, diagonal integral and product-majorant error for the moving reference. Clarify the least parameter across a prefix and the triple logarithm at the gap subsequence. Explain why the same missing interval applies to the reflected grid. The exact liminf concerns this schedule only.
- **Sections 15–16.** Keep the two finite illustrations and add the versioned sparse Cantor set comparisons. Move proof status and disclosure to a separate page. Cite `Phase75Normal.all_words` and `Phase75Diagonal.exact_split` in place of the earlier shorthand for the partition. Separate existence and joint Fourier equivalence from paper arguments. Give the dependency revision and companion commands.
- **Production.** Replace draft labels, omit author details and retain only public bibliographic links. Provide a one-page referee guide, deterministic builds of both PDFs, and explicit rejection of final-pass warnings or overflow.

## Source identity

SHA-256 of the unchanged version 1.3 inputs follows. Version 1.4 checksums are in `SHA256SUMS`.

```
8e5371b8be30afbe198e509196502d37c47f8ea577deddee41e6478059425ae5  Iterated.tex
df2fec34efef8398df26323e96c2e6a9546441e8502fd655f68ab9ffe8a59e12  Extensions.tex
c58e27a899cefbd5f91fc4e8ebc2ba989aac372faef75ade47b9f28f34fcca7a  Joint.tex
63d042e18db54ffb9930e9a95ced0946285dcaa6c3c68d21a4c52ba7e94481b2  Iterated.pdf
1ef9f1af4686c95ce631eca38bd12d6d0d7d519de0ca50c3ab03796bb5745b17  build.sh
```

- **Final source check.** Section 2 credits A. N. Korobov (1990), Theorem 1 for the earlier general exponent sequence. Section 16 distinguishes the paper interpretation of joint uniformity from the verified joint Fourier criterion.
- **Late proofs.** Section 9 states the one-digit convergence corollary. Section 11 compares the tail index with the test length directly.
