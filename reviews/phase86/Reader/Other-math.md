# Phase 86 G2 · Other-math summaries

Reviewed every current blurb in the AC, ST, SY, OP, CR, DS and MW families at `5e1a73305135da63baa3c482d9ce3e201b3d8d7e` against the registry title, statement, scope, status and inputs. The checkout matched that SHA and was clean at intake. Counts: AC 11, ST 35, SY 24, OP 22, CR 7, DS 11, MW 10; 120 summaries, none missing. Ten replacements are proposed. The dry-run import of `fixes/Other-math.json` with `--replace` is the mechanical check; this file does not rewrite the registry.

This is a source comparison of the summaries with the registered statements and scopes. Cross-model review is not independent human peer review. No result in these families is provisional: ST-18 and ST-28 cite Vandehey, whose registered source is published. Benchmark-facing entries were read with the extra care requested for original constants and named families. A blurb may select one registered consequence if the decisive hypotheses of that consequence survive. Paper results are not described as kernel-checked.

## Corrections

**AC-01 — Fix.** The models are compared with rational prefixes that track the radix shifts, not with an unspecified orbit. Restore that tracking hypothesis.

> A real is base-b normal if rationals track its radix shifts and most blocks on a fixed geometric schedule have rational models with small mean error against those rationals. Denominators must grow, stay polynomial in block length and use primes of a fixed integer coprime to b.

**AC-05 — Fix.** The registered bound is a maximum over prefixes of a failed-cell formula, not the upper density of failed digit positions.

> Sum 1/(mˢ bᵐ) over positive m whose prime factors lie in a fixed finite set, with integer s ≥ 1. A residue test at a listed prime coprime to b bounds upper discrepancy by a prefix maximum of a failed-cell formula, and arbitrarily small such bounds imply normality in base b.

**ST-24 — Fix.** The joint conclusion is uniform distribution of the listed base-b shifts, not a separate joint-normality claim.

> For the parameter-two Stoneham number in any odd base, all rational polynomial images of degrees 3 through 15 are normal in that base. Its powers with exponents 3 through 15 together with either the first power or the square have jointly uniformly distributed base-b shifts.

**SY-08 — Fix.** Joint uniformity of finite ray collections does not transfer to ln 2 or π without a separate uniform tail estimate.

> The binary Taylor series for ln 2 and the hexadecimal Bailey–Borwein–Plouffe series for π split into geometric rays whose finite collections are jointly uniform in the indicated base. Transferring that conclusion to ln 2 or π themselves needs a separate uniform tail estimate.

**SY-12 — Fix.** The registered Lean statement is the finite circle bound. The rate O(log(2N)/√N) is a paper deduction after choosing a logarithmic width.

> Adding a real changes finite-prefix discrepancy by at most twice a tolerance plus the share of shifts farther than that tolerance from an integer. For binary ones at k(k+1), a square-root exception count holds; a logarithmic width then gives the paper rate O(log(2N)/√N).

**SY-16 — Fix.** The complete-period estimate also carries a logarithmic insertion-neighborhood error.

> Insert valuation weights at t·kᵈ, with t the order of the base modulo an odd prime coprime to it. For positive s and d exceeding s+1 the discrepancy error has savings s/d and (d−s−1)/d plus a logarithmic neighborhood term, and the binary cubic case p=3, s=1 has rate O(1/∛N).

**OP-12 — Fix.** The product is a rational outside the numerical-preserver kernel. Its limiting discrepancy is strictly below one, and the product still preserves normality.

> For every base b and integer r ≥ 2, two explicit irrational numbers each preserve every limiting discrepancy under translation, while their rational product bʳ/(bʳ−1) has limiting discrepancy strictly below one and is not a numerical discrepancy preserver.

**OP-15 — Fix.** “Rapidly varying” omitted the registered growth condition that the insertion position at floor(ck) divided by the kth position tends to zero for every fixed c in (0,1).

> On multiples of the radix order modulo an odd off-base prime p, if floor(ck) over kth position tends to 0 for fixed c in (0,1) and radix powers freeze p-adically on deeply p-divisible indices, nonconstant rational polynomials of a valuation series of positive order are normal.

**CR-07 — Fix.** Normality of every ordered partial sum gives no digit-frequency control of ln 2 itself.

> Group the terms 1/(n·2ⁿ) of ln 2 by the part of n left after removing all factors of 3, so that for every K ≥ 1 the sum of the groups with label at most K is binary normal. This gives no digit-frequency control of ln 2 itself.

**MW-03 — Fix.** Insert the missing article before “rational polynomial”. The infinite-mask criterion is otherwise faithful.

> Sum P(m)/(mᵗbᵐ) over selected powers m of a prime coprime to the base, where t ≥ 1 is an integer and P is a rational polynomial with P(0) nonzero. The sum is base-b normal exactly when infinitely many powers are retained.

## Passes

Each remaining identifier was compared with its statement and scope. A selected consequence is accepted when its hypotheses, base, quantifiers and evidence distinction survive.

**AC-02.** The covering share, the discrepancy ceiling d ≤ 1 and the 256-word bound 1/128 match the registered special cases.

**AC-03.** Distinct rational models modulo one, polynomial denominators and fixed primes coprime to the base give the uniform overlap separation.

**AC-04.** The short-orbit cancellation is uniform once the smooth denominator is large and at most a fixed power of the orbit length.

**AC-06.** The 0.234 joint first-precision bound and the precision-two normality tests match the binary {2,5,13} example.

**AC-07.** Path costs, interval dependence, reverse edges and overshoot are the registered finite-prefix certificate.

**AC-08.** The incomplete orbit bound is uniform for k ≥ 2 and A not divisible by 3.

**AC-09.** A fixed positive fraction in arbitrarily small neighbourhoods of a finite set, infinitely often, forces nonnormality.

**AC-10.** The almost-everywhere rarity statement keeps the prescribed schedule, the polynomial denominator bound and the 1/(16b⁴) mean-error threshold.

**AC-11.** The selected undecidability conclusion keeps the transcendental promise and the limiting discrepancy in {0,1}. It does not claim independence for ln 2, π or e.

**ST-01.** Positive powers of an odd prime power coprime to b, starting at the first power, and nonconstant rational polynomials match the pilot wording.

**ST-02.** Same odd prime, arbitrary positive dilations and strides, and nonempty finite products in the common base b.

**ST-03.** The quadratic denominator bounds q ≤ n² < 243q for n ≥ 81 are the registered consequence of the exact profile.

**ST-04.** Unique highest positive degree with a nonzero rational coefficient is the registered normality criterion.

**ST-05.** Distinct positive powers of one odd-prime-power Stoneham number have jointly uniform base-b shifts.

**ST-06.** Irrationality and limsup discrepancy at most 43/45 for α(2,3)α(2,5). Binary normality remains outside the claim.

**ST-07.** Multiplicative independence, coprimality to b, transcendence and limsup discrepancy strictly below 1.

**ST-08.** The series starts at j = 0; both T and mT are normal for odd c ≥ 3 coprime to b.

**ST-09.** The Stoneham series includes exponent 0; insertions at mʳ carry the reciprocal of the largest power of 3 at most m.

**ST-10.** Superlinear ternary complexity and the 1+floor(CL) distinct-word count. Digit frequencies and ternary normality are not claimed.

**ST-11.** Coprime c > 2 and nonconstant rational polynomials. The construction base is the normality radix.

**ST-12.** Odd construction bases, normality of the square, and the midpoint drop of the shifted square-prefix denominator for k ≥ 2.

**ST-13.** Odd prime-power degree, including degree one, at parameter two in an odd base.

**ST-14.** The 27/40 upper bound includes prefixes ending inside a quinary shell.

**ST-15.** Persistent loss of h layers from both top prime powers on arbitrarily late intervals.

**ST-16.** The products are fixed before the power of p is chosen; tied degrees are allowed.

**ST-17.** The radix-48 square fails simple normality by the registered zero-word excess.

**ST-18.** Unique highest degree d ≥ 1 and saving exponent 1/(2(2ᵈ⁺¹−2)). The Vandehey input is published.

**ST-19.** Integer quadratics, constant upper-half denominators, and growth when the 2-adic parameter is algebraic.

**ST-20.** Every rational quadratic of degree two has liminf discrepancy 0, limsup at most 1/4, and logarithmic equidistribution.

**ST-21.** Upper discrepancy is one quarter of the limsup cycle discrepancy, and equals 1/4 exactly for infinitely many singleton cycles.

**ST-22.** The shell-11 classes 93 and 163 modulo 256 match the registered specialisation.

**ST-23.** Degree exactly four, arbitrary lower coefficients, odd base.

**ST-25.** The 143881/250000 bound counts simultaneous top-power test failures.

**ST-26.** The density enclosure is a paper identification, and only the upper comparison transfers to discrepancy.

**ST-27.** The selected logarithmic discrepancy conclusion yields liminf discrepancy 0. Binary normality remains open.

**ST-28.** Coprime c ≥ 3 and the same saving exponent as ST-18. Parameter two is outside this selected range. The Vandehey input is published.

**ST-29.** The paper upper endpoint 0.37047223953703 and the growing power of 3 on full rectangles.

**ST-30.** The integer recurrence and the normality criterion for α²−2α. Normality at a fixed odd radix remains open.

**ST-31.** Degrees 3 through 120 and the seven descent families, including 4·8191ʳ.

**ST-32.** The 4/11+2.85×10⁻¹⁰ bound and the log-star sparsity of large-discrepancy scales.

**ST-33.** Degree 128, the previously covered degrees, odd prime-power degrees and sixteen descent families.

**ST-34.** The base-5 bound 5/72 for (α²−2α)/9.

**ST-35.** The 4/11 upper bound is equivalent to the registered integer-prefix density condition.

**SY-01.** The shifted denominator is p to the power s times the floor of log base p of the insertion count, matching the principal-note formula.

**SY-02.** Quadratic schedule growth, valuation weights, discrepancy 1 at order 0 and 0 at every positive integer order.

**SY-03.** Every target in [0,1] and the balanced cubic rate.

**SY-04.** The sharp finite translation identity and the limiting-preserver classification.

**SY-05.** Liouville numbers with prescribed discrepancy, and computability when the target is computable.

**SY-06.** The stated prime-power indices, the O(1/√log N) rate and binary normality of nonzero finite rational combinations of prime components.

**SY-07.** Positive rational multiples with prescribed total; compatibility with normal generators is left separate.

**SY-09.** The prime-ray grouping identity, including p = 2. Row normality is not claimed here.

**SY-10.** The liminf completion bound and the unfinished-group count.

**SY-11.** Geometric retirement, bounded-multiplier grouping and programmed rational prefixes.

**SY-13.** Compact connected sets of invariant measures and prescribed discrepancy pairs.

**SY-14.** The selected exponential and polylogarithm obstruction is a registered special case of the functional statement.

**SY-15.** Finite dyadic groups for ln 2, and nondyadic factorial sums that contain an index at least three.

**SY-17.** Degree r with 1 ≤ r < d and r ≤ s on the polynomial schedule.

**SY-18.** The corrected second axis, surviving first-prime pole, and normality under a power saving of the product of insertion counts.

**SY-19.** Positive valuation order on factorial schedules gives a normal Liouville number; irrationality and Liouville approximation are recorded separately.

**SY-20.** The certified upper discrepancy of the squared binary cubic example, with the later normality theorem left to its own record.

**SY-21.** Denominator rates 3/2 and 1 at binary shifts 4M and 10M.

**SY-22.** Fixed arctangent identities, O(1/N) error and an upper denominator rate below any prescribed tolerance.

**SY-23.** Odd-grid models, the log-denominator limsup and the absolute-error bit liminf. Numerator distribution remains open.

**SY-24.** The sharp translation identity and the log-log rate under the full support hypotheses.

**OP-01.** The addition spectrum inequalities for ordinary limiting discrepancies.

**OP-02.** Uniform cubic realisation, algebraic independence and computable targets.

**OP-03.** At least two summands, and each discrepancy deficit at most the sum of the others.

**OP-04.** Rational matrices, invariant joint laws and effective Hausdorff approximation.

**OP-05.** Finite and asymptotic translation pseudometrics, with Lipschitz scaling by the absolute multiplier.

**OP-06.** Rational multipliers preserve the numerical-preserver class exactly when the reduced denominator divides a radix power.

**OP-07.** Nonzero integer dilation, the interval from 1/m₀ to 1, and the inverse vanishing statement.

**OP-08.** The minimal simultaneous stride and the resulting prime-power grid, including a singleton.

**OP-09.** Every odd prime power, the ternary square coefficients, normality, the Liouville property and the O(1/log N) rate.

**OP-10.** Selectable depths of every off-radix prime, normality and subpolynomial periods.

**OP-11.** The superpolynomial period lower bound for binary Taylor prefixes of ln 2, including deletion of one prime-power axis.

**OP-13.** Finite rational combinations of the named dyadic rows are numerical preservers exactly when every coefficient and the constant are dyadic.

**OP-14.** Degree at most two in distinct positive valuation orders on schedules t kᵈ with d ≥ 3.

**OP-16.** Rationally independent depth-growth weights on one prime give a polynomial-normal Liouville algebra.

**OP-17.** Distinct off-radix primes, dedicated series, and algebraic independence of the generators.

**OP-18.** Joint box discrepancy on the full torus with the registered power and logarithmic factors.

**OP-19.** The O(p√p) completion bound and the almost-all lower bound (1−o(1))p log₂ p.

**OP-20.** Mean logarithmic denominator loss O(X^{3/7}), with no word-frequency inference.

**OP-21.** The Wieferich retention criterion on the stated bands, with dilogarithm exponent 2a. The closed upper endpoint n ≤ pᵃ⁺¹−1 matches n < pᵃ⁺¹.

**OP-22.** The moving-cutoff criterion and the surviving superpolynomial complementary period.

**CR-01.** Odd off-base prime, finite rational combinations, and the cyclotomic nondivisibility test.

**CR-02.** Rational a, base 2, and the two exceptional coefficients 2 and 2/3.

**CR-03.** η is chosen first; the same pair then works for every zero-block length.

**CR-04.** The scaled orbit of six times the seventh-prime triple, with atom weights 2/9 and 2/3 along the two endpoint sequences.

**CR-05.** Positive coefficients and b ≡ 1 modulo the odd prime, including base 10 and prime 3.

**CR-06.** The alternating cell test and the failing cell 84 for indices 20, 28 and 35.

**DS-01.** Bounded integer phases, discrepancy minus zero-shell density tending to zero, and upper discrepancy equal to the upper zero-shell density.

**DS-02.** Exact periodicity from the start, a prime coprime to the base, and the three binary values 27/40, 3/4 and 12/13.

**DS-03.** Integer multipliers and rational translation scale upper discrepancy by the rational-orbit discrepancy; the binary 1/3 factor is 2/3.

**DS-04.** Attainable discrepancies are the suffix-maximal base-p values, and phases 0 and 1 suffice.

**DS-05.** Compactness, least positive value (p−1)/p, accumulation, and periodic approximation to within p⁻ᵏ.

**DS-06.** Normality in the construction base holds exactly when all sufficiently late phases are nonzero.

**DS-07.** Lean gives the irrationality criterion; Ridout’s theorem gives transcendence when infinitely many phases are nonzero.

**DS-08.** Positive upper discrepancy can be translated to arbitrarily small positive values by t⁻ᵏ.

**DS-09.** The two periodic examples share a grouped alternating zero pattern and have discrepancies 9/13 and 12/13.

**DS-10.** Division by 9 changes 3/4 into 1/2, so the integer-multiplier rule does not extend to this rational division.

**DS-11.** Dimension log 2/log p, zero measure in that dimension, and a dense union of rational translates. The dimension statements are paper results.

**MW-01.** Full-support normality holds exactly when the vanishing order at zero is less than s and some support prime does not divide b.

**MW-02.** Residual order r < s, eventually bounded exponent gaps h, and upper discrepancy at most 1−1/(pʰ−1).

**MW-04.** Coprime c, every positive index, and s greater than the degree of a nonzero rational polynomial.

**MW-05.** Order-one periodic weights and the eventual power-cycle test.

**MW-06.** The four-weight nonnormal example and the exact cancellation at every nonnegative order.

**MW-07.** Two rational series with binary discrepancy 2/3, and the integer consecutive-product weight with discrepancy tending to 1 on every mask.

**MW-08.** Distinct positive orders on one prime-power axis are jointly uniform exactly when infinitely many powers are retained.

**MW-09.** Finite denominator-prime support of the named rational coefficients holds exactly when G is constant.

**MW-10.** Sparse signed periodic weights and the eventual-cycle nonvanishing test.

## Coverage ledger

| Family | Identifiers | Pass | Correction |
| --- | --- | --- | --- |
| AC | AC-01–AC-11 | 9 | AC-01, AC-05 |
| ST | ST-01–ST-35 | 34 | ST-24 |
| SY | SY-01–SY-24 | 21 | SY-08, SY-12, SY-16 |
| OP | OP-01–OP-22 | 20 | OP-12, OP-15 |
| CR | CR-01–CR-07 | 6 | CR-07 |
| DS | DS-01–DS-11 | 11 | none |
| MW | MW-01–MW-10 | 9 | MW-03 |

No identifier in the assigned families was omitted. No statement, proof, status or evidence label was changed.
