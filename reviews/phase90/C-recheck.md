# Phase 90 C · Wave 3 independent re-check

**REVISE.** The two controls in Theorem 4.1 and §5 work, and all five rejected conclusions have been withdrawn. Two local errors remain in the initialized carry argument. The proposed equivalence survives the corrections below. Positive lower transition density for ln 2 remains Open.

I checked revision `45e2a73d39cb90c6765e92bf62d6b9f841b4c631` against [dispatch C](../../docs/phase90-dispatch.md#c--one-focused-attempt-on-the-original-logarithm-and-angle-problem) and the [prior report](C-review.md). Line numbers refer to the [repaired note](../../notes/phase90/Logarithms/README.md). This is a fresh agent review using local sources. Cross-model review is not independent human peer review.

## Required corrections

1. **Failed definition, line 232.** Section 2 defines H₂(v) as the unscaled sum of 1/(i 2ⁱ). Thus Lᵥ H₂(v) at v = 1 is 1/2, whereas the displayed integer sum gives 1. Write Nᵥ = Lᵥ 2ᵛ H₂(v). This agrees with line 317 and gives Nᵥ₊₁/Lᵥ₊₁ = 2Nᵥ/Lᵥ + 1/(v+1). The radius and Taylor error estimates then apply to the intended residues.
2. **Failed implication, line 317.** Distance above 2^(−L′−2) does not exclude L′ consecutive zero carries. Even for ln 2, at v = 2 and L′ = 1 the distance 3 − 4 ln 2 lies between 1/8 and 1/4, yet P₂ = 3 and P₃ = 6 give k₂ = 0. Use threshold 2^(−L′−1) or exclude a window of length L′+1. Indeed L′ zero carries double the error L′ times while keeping its final magnitude below 1/2. Choose the corrected threshold below the positive lower mean. Boundedness by 1/2 then gives a positive fraction of starts above threshold, and each nonzero carry covers at most L′ starts with at most L′−1 extra shifts of lookahead. No new arithmetic input is needed.

## Withdrawals and phase boundary · passed

- Theorem 3.1 stops at the relaxed injection. Disjoint dilated unit boxes give Hall's condition and the strict cap slack holds before the endpoint limit. Neither matchability nor dimensions control which determinant survives. Part (3) and Proposition 3.2 are gone. The two-row example loses its constant term, and shared primes invalidate a product of coordinate gcds. History §D2 stays open on both sides.
- Sign averaging groups exponents by parity. It provides no lower bound at the realized signs. The geometric tie and finite eight-reset spread are properly scoped. The legacy diagnostic mentions a leading monomial, but the code tests only a ratio of perturbation magnitudes.
- Proposition 4.2 is gone. Slicing at binary weight s gives density proportional to s^(p−1)(1−s)^(t+1), total normalized mass K/ρ. Concentration when p = t gives limiting sum 1 even on the bottom half. No surviving valuation conclusion follows. CrossBase §F3 stays open. Dividing |q e₃ − r e₂| ≥ 1 by q puts r/q on the binary error.
- Linear onset is explicitly ruled out for unbounded runs by taking d = floor(v/C). The stop decision concerns this planning cycle only.
- All package benchmark references use [BC-09](../../docs/benchmarks/classical-constants.toml#L225) for ln 2. [CC-90–92](../../docs/registry/CC.toml#L1908) give eventual all-base changes, the deficit with divisor log b for 2 ≤ b ≤ N/G, and binary terminal visits. [CC-94–95](../../notes/phase89/Applications/Deadlines.md#L80) retain the initial 40 shifts and explicit Q(s) = 20s+65. Here J counts complete deadline windows as defined in that source, distinct from the hit count in C1. The extra minimum vanishes at 40 and grows at least as log² N eventually with the indicated K. No benchmark upgrade follows.

## Theorem 4.1 · paper proof passed

The floor increments for α and 1−α sum to one. In the candidate word with zeros at floor(nφ), substitution places its nth one at floor(nφ)+n, precisely the complementary positions. This proves the fixed point and the reflected value. Three consecutive increments sum to 1 or 2. Partial sums distinguish all h+1 half-open rotation cells, each visited by irrational rotation.

On the Fₖ grid, the signed index step (−1)^(k−2) Fₖ₋₁ has two lifts differing by Fₖ. The Fibonacci error identity gives positive advances φ^(1−k) and φ^(2−k) with counts Fₖ₋₂ and Fₖ₋₁. They sum to one full turn. For Fₖ ≤ q < Fₖ₊₁, q ≥ 2, the next grid separates 0 and qα by at least φ^(−k). The 3q+1 breakpoints including zero contain the reflected Fₖ₊₂ grid, so every cell has width at most that separation. Half-open endpoints rule out equality within a cell. A fourth power would repeat the same 3q factor at distance q. Period one already fails the run test.

For D = 1, L ≥ 20 suffices. For u = log₂ D ≥ 1, L ≥ floor(20(1+u)) > 19+20u ≥ 9(u+2)+11, giving L ≥ 9ℓ+10 even at (d,D,v) = (4,3,207), where L = 51. Closeness to a first differing midpoint would force three identical following bits, including for terminating dyadics. The common L−3 bits cover all 2ℓ+2 tested starts. Two equal words force equal residues by cylinder width below 1/D₀. Invertibility back to offset a gives period q ≤ 2ℓ+1, and a+4q ≤ 9ℓ+3 fits. This proves strict exclusion for every stated triple, independently of replay.

The cylinder 100100 at offset six lies wholly in both targets. Rotation equidistribution gives positive frequency, and the two boundary cylinders have vanishing total frequency by the mesh bound. Reflection preserves both densities. For the exponent, the common block to cancel in the induction at line 260 is **Wₖ** in Wₖ₊₁Wₖ and WₖWₖ₊₁ (the printed Wₖ₋₁ removes only part of that prefix). The remaining pair is reversed, so the final swap changes sign each step from 010 versus 001. This gives reduced adjacent determinants ±1. The next difference is smaller by Qₖ/Qₖ₊₂ tending to zero, so the error has order 1/(QₖQₖ₊₁). The first Qₖ₊₁ > 4s gives Qₖ ≤ 4s and separation above 3/(16s²) for other rationals of denominator s. Thus both exponents equal 1+φ.

## Superlinear slow gaps · paper proof passed

The next one has distance r ≤ ω(v)+2, with the initial position covered. A leading one is followed by zero, so folding still leaves distance above 2^(−ω(v)−3). For t = v/d ≥ 8A ≥ 16, A ≤ t/8 and log₂(2+log₂ t) ≤ log₂ t ≤ t/4, giving A+3+log₂(2+log₂ t) < t. This verifies the displayed D = 1 onset. For fixed D the second distance s satisfies s−r → ∞ and s = o(v). The scaled tail is eventually below 2^(−r−1), preserving half the nonintegral separation or supplying more than 2^(−s) in the integral case. This is eventual for each fixed pair only.

The two transitions at each one yield alternating gaps ω(sⱼ), 1 after shift zero. On [√N,N] spacings are comparable to ω(N), and the discarded prefix costs O(√N). The count is Θ(N/ω(N)), hence clipping subtracts at most LM = o(n_{M+1}) over M gaps. Normalized excess tends to one.

## Finite certificate · passed

I read the [checker](../../notes/phase90/Logarithms/checker.py), [fixture](../../notes/phase90/Logarithms/expected.txt) and [replay record](../../notes/phase90/Logarithms/Replay.md). On Windows CPython 3.13.13 I captured raw subprocess streams for `python -I -B checker.py` and `python -I -B -O checker.py`, then checked each mode with each argument below. Both positives returned 0, empty stderr and the exact 599 LF bytes of the fixture, SHA-256 `b6f47bf08193963d0e885802ecd3906e4925ba329223c528720c818c132913cc`. The 42,869-byte checker matched the recorded SHA-256. Every negative returned 1 with zero stdout bytes and exactly the indicated stderr plus one LF.

| --negative | Exact diagnostic in both modes |
| --- | --- |
| incomplete-wait | REJECT omitted incomplete wait |
| shifted-center | REJECT shifted phase lost ECT positivity |
| sign-reset | REJECT sign-reset failed to cancel leading monomial |
| sturmian-onset | REJECT unconditional pre-onset Sturmian claim |

The 1,778 Fibonacci triples use the exact integer onset comparison. The 920 slow-prefix cases check distances, while the 22 shell checks test only the scalar inequality. Neither sweep establishes an infinite claim.

**REVISE**
