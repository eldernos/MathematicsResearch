# Exact counts of resonant shifts

Let *Z*(*N*) count the integers 0 ≤ *n* < *N* in the intervals [3 · 7ᵏ, 7 · 7ᵏ), for *k* ≥ 0. In the binary seventh triple with weights 1, 2, 3, the cyclotomic test marks exactly cells 3 through 6 in each scale [3 · 7ᵏ, 21 · 7ᵏ). Their union is the resonant interval at that scale. [Lean definitions and cell test](../../NormalityChecker/Phase35Resonance.lean)

For 3 · 7ᵏ ≤ *N* ≤ 21 · 7ᵏ, earlier intervals each contribute 4 · 7ʲ shifts at scale *j* < *k*. They lie wholly below 3 · 7ᵏ. If *M* is the smaller of *N* and 7 · 7ᵏ, then the current interval contributes *M* − 3 · 7ᵏ shifts. Summing the geometric series gives

```math
Z(N) = \frac{2(7^k-1)}{3} + M - 3\cdot 7^k.
```

For every positive cutoff the corrected density satisfies

```math
\frac{2}{9} \le \frac{Z(N)+2/3}{N} \le \frac{2}{3}.
```

Writing *q* = 7ᵏ, the corrected density is 1 − 7*q*/(3*N*) from 3 · *q* to 7 · *q*, and 14*q*/(3*N*) from 7 · *q* to 21 · *q*. It increases on the first interval and decreases on the second. The lower bound is an equality at *N* = 3 · *q*, and the upper bound is an equality at *N* = 7 · *q*. For *N* = 1 or 2, *Z*(*N*) = 0 and the bounds hold directly. Since the correction to the density is 2/(3*N*), the two endpoint sequences give ordinary density limits 2/9 and 2/3. [Lean count, bounds and endpoint equalities](../../NormalityChecker/Phase35Resonance.lean)

These kernel-verified declarations provide the interval accounting used in the all-prefix word laws. The digit-word and entropy conclusions use the additional orbit estimates and paper deductions. [All-prefix word laws](resonance-and-information.md#exact-all-prefix-word-laws-for-the-resonant-triple)
