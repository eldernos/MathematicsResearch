# Two independent windows for binary ln 2

**Decision, 31 December 2026.** Stop. [CC-90](../../phase88/Radices/SharedFibre.md) remains the all-large-horizon lower bound of order (log N)^(3/2)/log log N. There is no improved subsequence claim.

## Conditional transfer

Use terminating binary expansions at dyadic rationals. Let T(L) count changes between consecutive bits among the first L fractional bits. For any real x, a cut n with r equal bits remaining in its run among these bits has distance from 2ⁿx to the nearest integer at most 2⁻ʳ. This includes the truncated final run. Each run costs less than one, so the sum for 0 ≤ n < L is at most T(L)+1.

Write F₀ = 0 and Fₙ = ∑ 2^(n−k)/k over 1 ≤ k ≤ n. Then Fₙ₊₁ = 2Fₙ + 1/(n+1), and the positive tail of 2ⁿ ln 2 is strictly below 1/(n+1) by the geometric series. For M = 2ˢ, s ≥ 2, sample n = pj with M ≤ p < 2M prime and M/2 ≤ j < M. A distinct candidate prime would divide j, which is impossible. These cuts lie in [M²/2,2M²), disjoint across scales, starting with 10, 15, 14 and 21 for M = 4. The distance function is 1-Lipschitz. At most M²/2 cuts cost less than one in total tail error. Thus with B(M) the sum of distances of F at these cuts,

~~~math
T(2\cdot4^S)+1\ge\sum_{s=2}^S (B(2^s)-1).
~~~

A cumulative lower bound of order S² would suffice. A fixed positive fraction of the scales through every large S contributing at least c s gives this by summing the smallest possible indices. Taking the largest S with 2·4^S ≤ N loses a factor below four in horizon, so S is comparable to log N. A gain requires beating S^(3/2)/log S after the linear loss. This is a sufficient condition only.

## First failed estimate

At fixed j, multiplying F at pj by p leaves the terms with k = pℓ equal to 2^(p(j−ℓ))/ℓ. All other terms are p times rationals integral at p. Since j < p, reduction gives Fⱼ modulo p by Fermat. Compare [scaled_mod and prime_cancellation](../../../NormalityChecker/PrimeCancellation.lean). Nonzero residue forces denominator survival. For nearest integer z it only forces |Fₙ−z| ≥ 1/lcm(1,…,n) by separation on that rational grid. The complementary terms vanish after reduction without any corresponding bound on their real size.

More explicitly, order cuts in a window starting at a. Set Rᵥ = ∑ 2^(v−k)/k over a < k ≤ v. For weights wᵥ with |wᵥ| ≤ 1, test the signed sum of wᵥ times (2^(v−a)Fₐ + Rᵥ − zᵥ), with zᵥ the nearest integer to the full expression before subtraction. Its absolute value is at most the distance sum. A lower bound c s for the combined windows on a positive lower proportion of scales would suffice without an overlap factor. The first unsupported step is lower bounding this sum after the nearest integers are chosen. Even maximizing over signs only recovers B. The common earlier numerators Fⱼ and all within-window recurrence identities allow the following counterexample to such a uniform estimate.

## Paper proof for the relaxed model

Independently for a = M²/2 and M² remove all powers of primes in [M,2M) from lcm(1,…,a), leaving Q. Each removed prime costs at most log a, so log Q = a + o(a) by the prime number theorem in Chebyshev form. Choose d by rounding −Q·2ᵃ ln 2, allowing addition of multiples of Q. For a ≤ n < 2a set F′ₙ = Fₙ + 2^(n−a)d/Q. Keep the small Fⱼ unchanged. The perturbation doubles, its denominator divides the permitted lcm, and p times the perturbation vanishes modulo every sampled p. But

~~~math
\|F'_n\|\le 2^{n-a}/(2Q)+1/(n+1).
~~~

Summing even over all cuts in one window costs less than 2ᵃ/(2Q)+1, bounded since log 2 < 1. Thus the two independently initialized windows defeat even the optimized weighted estimate. They need not preserve exact reduced denominators or the join. A single free start with this denominator budget would have to propagate through 3a steps from the first a. The same rounding argument then costs up to 2^(3a)/(2Q), which gives no useful upper bound. With unrestricted real start the Taylor tail alone is obtained by taking F′ₐ = Fₐ − 2ᵃ ln 2, losing the rational constraints. Neither experiment settles the one-start rational model or the actual recurrence from zero. See also [initialized residues](../../phase90/Logarithms/README.md).

## Finite certificate

Run `python3 -I -B check.py` here, also with `-O`. The exact Taylor enclosure determines each rounded choice. The checker compares the recurrence to a direct lcm-scaled sum, clips both windows, tests every congruence, and detects a broken join with nonzero shifts. At M = 4 the pair (5,3) gives F₃ = 16/3 with residue 2 while 5F₁₆ gives 4. The reversed divisibility test fails already at n = 3. Duplicate cuts and a changed incoming state are rejected. These are finite checks only.
