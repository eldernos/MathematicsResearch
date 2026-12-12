# Phase 55 Wave II Hail search

1. **Desired theorem and targets.** Increase the exact lower bound for β₂ and narrow the late Euler branches with signed pairs (1, 13) and (7, −41).
2. **Previous best result.** Wave I certified β₂ > 23413/20000. Its quadratic cover has one unresolved leaf at 1.171. The ternary two-anchor sieve leaves 307,122 exponent classes on the index leaf 3 modulo 1728. The dyadic square-lift discriminant removes 14,094,960 classes modulo the new prime.
3. **First missing implication.** A higher quadratic threshold needs a negative exact bound on every angular cell. Euler closure needs an empty join over the full late index and exponent domain.
4. **New arithmetic and search input.** Reweight the inherited quadratic partition before refining it. Combine the ternary root modulo 729 with complete moving-anchor columns, and combine the dyadic discriminant with the anchor-9 exponent and index projections.
5. **Strongest counterexamples and controls.** Preserve the ternary solution (3, 4) and the dyadic solutions (2, 3) and (4, 12), where the second coordinate is the exponent.
6. **Smallest useful success.** Seal and independently replay a stronger quadratic cover and exact survivor classes for each Euler branch.

## Quadratic convolution

**Finite certificate.** The repair started from the exact 410-leaf Wave I
cover. It assessed every leaf at the new excess. At each failing leaf it
tried reweighting before either halving an angular arc or appending a new
frequency sector. A partial split was eligible for continuation when it
certified positive angular volume or decreased the largest exact upper
bound. The checker validated the final partition and recomputed all bounds
with integer and rational arithmetic. HiGHS proposed integer-weight rows
after rounding at scale 10,000. The exact checker decided promotion.

The 1.171 stage repaired the single failing parent after 209 LP calls,
leaving 414 leaves at depth 8, covering all 281,474,976,710,656 cells.
With H = 32 and a 3072-point mesh per unit interval, the largest exact
upper bound rounds up to −137 millionths.

The same weights pass at 1.171075. The 1.1715 stage exhausted its LP
budget with 15 unresolved leaves. Its partially repaired cover has 435
leaves and gives **β₂ > 585561/500000 = 1.171122** on a fresh exact scan.
The largest upper bound is strictly negative as a rational, with ceiling
0 in millionths. [Exact quadratic cover](manifests/w2-q-best.json) · [Replay audit](manifests/w2-q-audit.json)

**Paper proof with a finite certificate.** The Phase 54 Jensen-shell and
attainment arguments apply to any fully verified cover with strictly
negative bounds. For a promoted threshold B, the first N fractional
binary digits of either √2 or φ have, for either bit, a count whose ratio
to √N has liminf strictly greater than √(2B). The transfer uses Ridout
as external input through the Phase 51 interval inequality. For an
unrestricted nonnegative additive 2-basis, the limsup of the covered
endpoint divided by the square of the basis size is strictly less than
1/(2B). Substitution gives the strict digit coefficient √585561/500
and the strict additive 2-basis ceiling 250000/585561.
[Phase 54 proof and transfer](../phase54/w2-ex-q-conv-astra.md)

## Ternary branch (1, 13)

Write F(k) = aDₖ + bDₖ₋₁ for the signed Padé form under consideration.
Here a = 1 and b = 13, with target 2·3ⁿ. The Phase 54 cover leaves
four index classes modulo 1728 for signed product +13. The check at
precision 729 gives the unique late root 651 modulo 729. Combining it
with the inherited classes modulo 64 gives 6483, 18147, 29811 and 41475
modulo 46656. Each gives n ≡ 4 modulo 8. The true solution at k = 3,
n = 4 is below the late-root precision and passes all five literal
moving-symbol checks with positive denominators, including at anchor 4.

**Finite certificate.** Each refined index class has the same moving
relations at anchors 4 and −9 as the Wave I reference class. At each
anchor, the part of k−r removed at 2 and 3, the stripped denominator
modulo 4, and the fixed sign agree. The remaining prime-index columns
are independent of the index class by CRT. This gives the same 307,122
exponent classes modulo 78,093,648 on each leaf. The new moving anchors
−1 and 1 are joined on k modulo 7, and anchor 2 imposes a relation modulo
5. The three added anchors leave the 307,122 exponent classes unchanged.
The fixed-prime scans use only orders dividing the existing exponent
period and test complete odd-index columns. Four slices exhaust the
307,122 inherited classes, with at most 100,000 classes in a slice, and
all four slices are empty after the fixed-prime tests. An independent
order of evaluation applies the 26 fixed-prime filters first to all
9,761,706 exponent classes, leaving 12, then evaluates 48 literal
anchor joins across the four index leaves. Every join is empty.
[Orthogonal check](manifests/w2-e-orthogonal.json)

**Paper proof.** The form increases for k ≥ 1 and F(4) = 1924 exceeds
2·3⁶. Each positive-index solution with k ≥ 4 would therefore belong to
the precision-729 analysis. The other Phase 54 leaves for this pair were
excluded by fixed columns or by the anchor at 0. The positive-index scan
through k = 4 gives only (3, 4). Removing the late +13 leaves raises the
ternary endpoint floor from 13/2 to 8, because the inherited positive
products through 18 now start at +16 and the negative floor is 19/2. For
a zero run of length n−2, the following tail tends along subsequences to
8/9 or 17/18. This gives `212` or `220` on the respective sides of 8/9
and `221` at 17/18. The `201` cylinder came from 13/18. [Inherited signed roster and successor proof](../phase54/w2-ex-e-recip-sol.md)

## Dyadic branch (7, −41)

The late domain is k ≡ 3076 modulo 4096 and N = 12 + Mi with M =
591,988,320. Anchor 9 has new multiplier factors 43, 173 and 42,853.
For each of these prime factors f the worker scans fixed-prime columns
whose target has period exactly f in i. Periodicity follows by testing
2ᴹ ≠ 1 and 2ᴹᶠ = 1 in the column field. The scan retains i = 0 in
each factor because F(4) = 4096 has the required even index and is a
literal solution. Separate factor scans keep each slice under 150,000
lifted classes. The surviving residues then combine by CRT. On each
resulting class the anchor-9 stage recomputes all three actual columns
and evaluates the Jacobi equality on positive representatives. Wherever
the class was visited in Wave I, the result is also checked against its
factored sign masks. The modulus-43 and modulus-173 projections each
retain only 0. At 42,853 the surviving residues are 0, 16,653, 17,006,
19,429, 26,232 and 29,734. These give six exponent classes modulo
188,716,089,073,105,440. Three have empty columns at p₉ = 59,308,553.
In the other three, every projected residue gives character −1 at p₉,
where the anchor requires +1. Thus the late anchor-9 join is empty.

**Finite certificate.** Anchor 7 uses the prime p = 28,189,921 and
three samples modulo p². The full prime projection at the fixed target
4096 is {4, 76822}. The Jacobi equality retains 76822. The square
condition on i is that 2185356 + 24852796i be zero or a square modulo p.
Its nonzero slope means it excludes exactly 14,094,960 classes modulo
p. The p-coordinate is independent of the anchor-9 exponent coordinates
by CRT. The literal positive solutions (2, 3) and (4, 12) survive as early
witnesses at both anchors. [Wave I square interpolation and signed rosters](w1-e-euler-sol.md)

**Paper proof.** For odd nearest numerators the signed doubled product
is 7 modulo 8 on both parity branches. Between doubled magnitudes 289
and 305 the full signed roster is +295, −297 and +303, whose exclusions
replay in the Wave II worker. The negative value −289 is covered in
Phase 54. The next negative and positive values are −305 and +311.
Cancelling a common power of two from an even nearest numerator scales
the reduced error by at least four, yielding at least 574 from the
Phase 54 floor. With the +287 branch excluded, the liminf floors are
305/2 in absolute value and 311/2 on rounding-down shifts. To classify
the positive-index solutions themselves, observe that F(k+1)−F(k) equals
(28k−34)Dₖ + 48Dₖ₋₁ and is positive for k ≥ 2. Since F(5) = 85,582
exceeds 2¹⁶, every solution with k ≥ 5 would satisfy the Phase 54
large-exponent reduction. The positive-index solutions are therefore
exactly (2, 3) and (4, 12). [Phase 54 signed lattice and even-numerator reduction](../phase54/w1-e-euler-astra.md)

Both isolated Euler replays reproduced all 46 stages with identical
stdout and empty stderr. [Exact Euler packet](manifests/w2-euler-results.json) · [Euler replay audit](manifests/w2-euler-audit.json)

**Open.** The optimal quadratic threshold and attainment of the Euler
liminf floors remain open. These results use exact computational replays
and self-review of the proof transfers. Cross-model review is not
independent human peer review. [Hail run ledger](search-runs.md)
