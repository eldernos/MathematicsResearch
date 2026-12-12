# Phase 56 Wave II · Lean closure at 23/20

**Kernel-verified.** The 24-row certificate discharges both atomic exclusion propositions. The approximate interval theorem proves (23/20<M) for squared atomic mass (M) under the stated domination tolerance. The midpoint theorem proves (23/20<M+4E) for every grid size (Nge 7), where (E) is the positive error mass. Both proofs use the existing selected-row domination theorems. [Lean module](../../NormalityChecker/Phase56Quadratic2320.lean)

The finite two-basis theorem now takes only the covering hypothesis. For a set of (k) nonnegative integers covering every integer from 0 to (n) by two summands, it proves (n+1<(10/23)(k^2+4k)). The coefficient (10/23) is below (435/1000), (500000/1118609), and (4585/10000). [Phase 55 coefficient comparison](../../NormalityChecker/Phase55ClassicalRecurrence.lean#L900) · [Phase 54 two-basis theorem](../../NormalityChecker/Phase54ArithmeticCertificates.lean#L606)

**Conditional on the external Ridout input.** For each greedy binary digit of (sqrt{2}) and of the golden ratio, Lean proves that the count divided by (sqrt{N}) is eventually strictly larger than (sqrt{23/10}) under the corresponding `RidoutDyadic` hypothesis. The decimal comparison (sqrt{23/10}>1516575/10^6) is kernel-verified. [Phase 55 decimal comparison](../../NormalityChecker/Phase55ClassicalRecurrence.lean#L998)

## Fourier and coefficient checks

The kernel checks that each row's signed difference weights and its residual keys agree with the Phase 55 mesh. The real residual coefficients are the secants, signed projections, and tangent coefficients obtained from the analytic column bounds. Rational enclosures for those coefficients give a bound on the sum of absolute deviations from the stored rounded weights. The same real coefficients and reserve apply to both references. The interval constant is checked row by row against the stored integer constant at scale (32768). A degree-30 cosine polynomial with a certified remainder supplies the trigonometric enclosures.

For (Nge9), set (u=pi F/(32N)) at frequency (F). The midpoint reference differs from the interval reference by a radial factor (u/sin u-1). Its lower bound (u^2/8) supplies the gain for the signed lower projections. Its upper bound supplies the cost of moving the tangent reference. After factoring out ((pi/(32N))^2), a rational check proves the net correction is nonpositive in each of the 24 rows. The integer harmonics below (32N) have zero reference moment.

For (N=7,8), the kernel checks the correction by summing the actual cosine projections over the complete midpoint grid at every contributing frequency. This includes row 0's frequencies 230, 248, 266 and 272 and row 1's 224, 244 and 256. The same calculation covers the alias at frequency 224 for (N=7) and at 256 for (N=8). [Wave I review](r1-quadformal-review-grok.md)

## Hail receipt

Hail used Lean 4.36.0 in `~/phase38-full-gate` at Git revision `6feb54b15bc84bd15a0b4faca36d0ae255abe6eb`. The local and remote Lean source both had SHA-256 `d30eb628d39b0c167b31728ce33dca26f1ebf4fa6845ee1222dbfd8da55c9f1f`.

- `lake build NormalityChecker.Phase56Quadratic2320` exited 0 with 7,637 jobs and zero warnings. The elapsed, user CPU, and system CPU times were 169.01 s, 199.48 s, and 6.53 s.
- Standalone `lake env leanchecker NormalityChecker.Phase56Quadratic2320` exited 0 with no output. The elapsed, user CPU, and system CPU times were 153.31 s, 148.30 s, and 5.00 s. The replayed `.olean` had SHA-256 `a9a57847e280c444745dc096779096185eabfd1095f370f3569f6b1509276bb1`.
- A separate Lean run verified the comparisons of `10/23` with `435/1000`, `500000/1118609`, and `4585/10000`, and the chain `149573/100000 < 1516575/1000000 < √(23/10)`.

Cross-model review is not independent human peer review.

### Public theorem axiom output

The 19 reported declarations are the full public theorem list for this module. Every dependency set is exactly `[propext, Classical.choice, Quot.sound]`.

```text
'NormalityChecker.Phase56Quadratic2320.compact_selector_23_20' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.differenceColumn' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase56Quadratic2320.midpoint_column_alias' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase56Quadratic2320.midpoint_integer_cos_zero' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.midpoint_cosine_reference_compare' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.approximate_column_norm' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.midpoint_column_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'NormalityChecker.Phase56Quadratic2320.compact_residual_coefficient_error' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.compact_residual_upper_of_reserve' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.signed_interval_residual_carrier' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.signed_midpoint_residual_carrier' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.atomic_approx_dominating_23_20_of_reserved_row' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.compact_midpoint_error_cost_of_reserve' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.atomic_midpoint_dominating_23_20_of_reserved_row' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.atomicApproxExclusion23_20' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.atomicMidpointExclusion23_20' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.finite_additive_two_basis_23_20_unconditional' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.sqrt_two_binary_digits_strict_23_20' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'NormalityChecker.Phase56Quadratic2320.golden_ratio_binary_digits_strict_23_20' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
```

