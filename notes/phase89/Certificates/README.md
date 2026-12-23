# Exact finite digit certificates

A rational enclosure of a real number certifies every word in a requested window when the enclosure fits in one cylinder at the precision of the last required digit. If it crosses a seam, integer arithmetic still gives inclusive bounds on the count of each word. The same enclosure gives bounds for visits to arbitrary rational half-open intervals and for extreme interval discrepancy. The [checker](checker.py) implements these finite implications using Python's exact integers and fractions. [Frozen stdout](expected.txt) records the small fixtures.

## Inputs and conventions

A certificate names a supported arithmetic rule and supplies its truncation depth, two rational intervals with separate endpoint flags, a width budget, a window and an optional digit claim. The checker reconstructs both arithmetic brackets and checks that the submitted endpoints contain them. A generic rational bracket can also be used directly with the analysis functions, with bracket validity supplied by the caller. A window is a tuple of base, zero-based starting shift, positive number of starts and a nonempty tuple of digits. The tuple supplies both the word length and its base-*b* value, even for words such as 00. The reported count bounds are inclusive.

For a real *x* write Tⁿx for the fractional part of bⁿx. Use the terminating choice at a radix rational, so a word of length *k* and value *w* corresponds to [w/bᵏ, (w+1)/bᵏ). A window (*s*, *L*) tests the starts *s* through *s*+*L*−1 and reads *L*+*k*−1 digits starting at fractional digit *s*+1. An *N*-digit string supplies max(0, *N*−*k*+1) starts wholly inside it. The empty count is zero. A change count uses length-two words with distinct digits and so uses *N*−1 starts in a nonempty *N*-digit string. Divide by the number of starts to get a frequency when that denominator is positive. Absolute word error is the absolute difference of that frequency and b⁻ᵏ. The fixtures compute word counts and extreme interval discrepancy. Change density, star discrepancy and Fourier sums are distinct statistics.

## Arithmetic brackets

All seven constant brackets are strict. The second column gives the primary formula and the third gives a separate calculation. Both calculations use rational operations. The alternate odd-power sums update powers by recurrence, and the alternate exponential uses a nested polynomial evaluation. The extraction checks use separate algorithms.

| Constant | Primary formula | Second formula |
| --- | --- | --- |
| π | 16 atan(1/5) − 4 atan(1/239) | 4(atan(1/2) + atan(1/3)) |
| *e* | exp(1) factorial sum | Square of the exp(1/2) factorial sum |
| ln 2 | Logarithm with parameter 1/3 | Sum with parameters 1/5 and 1/7, giving ln(3/2) + ln(4/3) |
| ln 3 | Logarithm with parameter 1/2 | Sum with parameters 1/3 and 1/5, giving ln 2 + ln(3/2) |
| atan(1/2) | Alternating sum with parameter 1/2 | atan(1/3) + atan(1/7) |
| √2 | Integer square root at scale 2ᵐ | Rational bisection on [1,3] |
| φ | Half of one plus the scaled-root bracket for √5 | Half of one plus the bisected bracket for √5 |

The odd logarithm sum with parameter *z* equals ln((1+*z*)/(1−*z*)). Integrate the geometric series for 2/(1−*z*²) on [0,*z*]. After *m* terms the positive tail is strictly below 2*z*²ᵐ⁺¹/((2*m*+1)(1−*z*²)). For atan use the integral of 1/(1+*z*²). The true value is strictly between consecutive alternating partial sums. The atan addition identities follow from the tangent addition formula in the positive principal branch. For Machin's identity the tangents of twice and four times atan(1/5) are 5/12 and 120/119. Four times atan(1/5) lies in (0,π/2) by the doubling formula and the positive cosine of the two doubled angles. Subtracting atan(1/239) gives tangent 1 in (0,π/2). For exp(*z*) include degrees 0 through *m*. The first omitted term is *z*ᵐ⁺¹/(*m*+1)!, and the ratios thereafter are bounded by *z*/(*m*+2). The geometric bound is strict since the ratios decrease. The squaring in the alternate enclosure preserves the order for positive endpoints. The root brackets have rational endpoints whose squares strictly straddle 2 or 5. Summation and subtraction use the appropriate ends of the component intervals.

Every fixture uses *m*=128 and width budget 2⁻¹²⁰. The decimal π fixture starts at shift zero, takes 24 overlapping starts for 14 and uses 25 digits beginning 14159265. The binary ln 2 fixture starts at shift zero, takes 64 starts for 01 and uses 65 digits beginning 10110001. The offset test for ln 3 starts at shift 3 and uses the leading-zero word 00. The full input table is in the checker. The optional details output gives both exact rational brackets, their flags, the certified digits, exact word-count bounds, discrepancy bounds and scaled clearance for every fixture.

## Extraction and discrepancy

Multiply the enclosure by bˢ⁺ᴸ⁺ᵏ⁻¹. The least possible floor is the floor of the lower endpoint, even when that endpoint is open. The greatest possible floor is the floor of the upper endpoint when closed and its ceiling minus one when open. A common floor identifies a cylinder, and reduction modulo bᴸ⁺ᵏ⁻¹ followed by exact base conversion gives the digit tuple. The independent extractor subtracts the integer part, then checks containment in one half-open unit cell at each digit and scales the remainder. It validates the same tuple using the second arithmetic bracket.

For one word start, apply the floor rule with scale bⁿ⁺ᵏ. Floors run through consecutive integers. A start may match if this range contains an integer congruent to *w* modulo bᵏ. It must match if the only possible floor is congruent to *w*. Summing the indicators gives conservative count bounds because the same *x* controls all starts. For an arbitrary rational interval [*a*,*c*) with 0 ≤ *a* < *c* ≤ 1, intersect the scaled enclosure with integer translates of that interval. A visit is forced if one translate contains the enclosure. For a possible visit only the translate in the cell of the lower endpoint and the next translate need checking. Earlier translates end at or below the lower endpoint and exclude their right endpoints. If a later translate meets the enclosure, the next translate already meets it. Handle empty and full intervals directly. This calculation independently bounds the count in a word cylinder. It retains repetitions and counts each shift separately.

For an exact sample of *L* points, sort the points with multiplicity as y₀ ≤ … ≤ yₗ₋₁. The signed error of [*a*,*c*) is the difference of the values of F(*t*) = #{y < *t*}/*L* − *t* at its endpoints. Hence extreme discrepancy is sup F minus inf F. The supremum is maxᵢ((i+1)/*L* − yᵢ) and the infimum is minᵢ(i/*L* − yᵢ). At a tie the outermost indices represent the right limit and the value before the jump. F(0)=F(1)=0. Star discrepancy would use sup |F| instead.

If the bracket has width δ, the sample computed at its midpoint differs from the true orbit by at most ε = δbˢ⁺ᴸ⁻¹/2 in circular distance. Extreme discrepancy also equals the supremum of positive excess over circular arcs. Taking complements converts negative excess to positive excess and replaces wrapped arcs with ordinary intervals. Every visit to an arc in one sample lies in its ε-enlargement in the other sample, whose length increases by at most 2ε. One can use a slightly larger enlargement and pass to the limit to cover ties at its boundary. Exchanging the two samples proves an absolute discrepancy error of at most 2ε. Intersect the bounds from both brackets and clamp to [0,1]. The checker uses a trivial bound when ε ≥ 1/2. No grid is used and there is no grid approximation error.

## Failing controls and scope

The common binary bracket [11/16,12/16) certifies the prefix 1011. Its point x₀=11/16 has an all-zero tail. Its point x₁=11/16+1/48 has a repeating 01 tail. Both have the same certified count of 01 through the three available starts. The former has limiting one frequency zero and discrepancy tending to one. The latter has limiting one frequency one half and discrepancy tending to two thirds, as follows from its two equally weighted periodic orbit points 1/3 and 2/3. The prefix enclosure admits both. An exact point enclosure or a verified identity fixing the actual value separates them. This example concerns the finite information in the common bracket, even if the two continuations have short exact descriptions.

Binary [7/8,1) gives 111, whereas including 1 introduces an all-zero string after the carry. A second carry is checked at 1/2. The controls include repeated endpoints and negative lifts. Wrong digits, a translated bracket and a false zero-width budget trigger explicit exceptions. A sequence starting with 01 and extending from each length 2ʲ by 2ʲ⁻¹ zeros followed by 2ʲ⁻¹ ones has one frequency 1/2 at all dyadic cutoffs and 1/3 halfway through each extension. The checker tests finite instances and rejects claiming coverage of every intervening cutoff from the dyadic list. The onset guard rejects both an unspecified threshold and a cutoff below a supplied threshold. Every rejection checks its reason and survives Python optimization.

These are finite certificates, with supplied tail arguments for the arithmetic enclosures. The Phase 87 [visit checker](../../phase87/Visits/README.md) enumerates rational folded orbits under forbidden-sample conditions. Here the starting bracket comes from the actual constant, and uncertainty is carried through overlapping word counts and arbitrary rational intervals. Phase 88's [displacement-to-discrepancy transfer](../../phase88/Discrepancy/Lean.md) takes a supplied list of spaced displacement hits. Its arithmetic input in [CC-90 and CC-91](../../../docs/registry/CC.toml) gives an eventual digit-change bound and a gap below maximal discrepancy for the eligible classical constants. This finite computation supplies neither their effective onset nor a stronger eventual bound. In particular, [GF-322](../../../docs/registry/GF.toml) needs positive lower binary transition density to obtain strict upper discrepancy below one. The measured counts and the sublinear eventual change bound give no such density.

An all-prefix transfer would need a proved update from the inherited arithmetic state, valid at every index past an explicit onset, with quantitative losses small enough to preserve a positive lower density or another specified bound. This checker provides finite initialization data if those premises become available. No prefix length for a nonvacuous instance can be calculated without the effective onset and an arithmetic transition or loss bound for the actual constant.

## Cost and replay

Write *H*=*s*+*L*+*k*−1 and let *B* bound intermediate integer bit sizes in the certificate analysis, including scaled products, rational denominators, midpoint formation and index denominators. At fixed arithmetic parameters in the table, direct series sums can use a common denominator dividing an integer power times the product of the first 2*m*+1 positive integers. With reduced fractions the arithmetic stage uses O(*m* log *m*) bits per integer. There are O(*m* log *m*) integer arithmetic operations including powering by repeated squaring. Horner, recurrence and bisection use O(*m*) rational steps. For a simple bit upper bound, if *A(B)* bounds schoolbook multiplication, division and gcd on *B*-bit integers, the analysis takes O(((*H*+*L* log(2*L*))*A(B)) + *Lk*) bit operations at fixed base, plus O(log *H*) power-building operations. The *Lk* term covers the explicit overlapping slice comparison. One may use O(*B*³) as a conservative schoolbook bound for *A*. Working memory is O((*L*+1)*B* + *H* log *b*) bits plus Python object overhead, with the sorted sample the largest collection for large *L*. The start cost is linear in *s* for long division. This fixture is intended for moderate windows and imposes no runtime or memory cap for caller-supplied inputs.

At fixed width, one more digit multiplies the scaled uncertainty by *b*. To retain the same uncertainty budget needs log₂*b* more precision bits per digit. The usable margin depends on the actual distance to the next cylinder boundary. The details output reports the minimum endpoint clearance after scaling into the certified unit cell. Each square-root refinement halves the bracket. Each next odd-series term reduces its tail bound by at least a factor *z*², and the factorial tail shrinks by successive factorial ratios. These are precision gains for arithmetic enclosures, with no uniform lower bound asserted here on future clearance.

Use an isolated scratch directory on Hail and keep stdout for the two invocations.

~~~sh
python3 -I -B checker.py > normal.txt
python3 -I -B -O checker.py > optimized.txt
cmp normal.txt expected.txt
cmp optimized.txt expected.txt
sha256sum checker.py expected.txt normal.txt optimized.txt
~~~

The expected exit status of each checker is zero, with corrupt claims rejected inside the run. Add --details to either checker invocation to see the rational records. The execution base is 44e76ecf6e7057de095171fda54229e70e298da3, tree 045d59237d26884a4271377d211244062034fa08. Hail provides Python 3.14.4. The initial mount check could not access the sources. The coordinator transferred the LF files from the integration commit e9815ea1 to a fresh Hail directory. Both modes exited zero and exactly matched the fixture.

| LF artifact | SHA-256 |
| --- | --- |
| checker.py | `0f05bda1745d30974efc6b83f34f06dd7ad4276a8f324eb8305e8178859c8ef7` |
| expected.txt and expected stdout in either mode | `9b1bbfec053cc0775801c90ac7e4bc0386b52fbe96e3cb1d49480eb68044eefb` |
