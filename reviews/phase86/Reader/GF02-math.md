# Phase 86 reader mathematical review · GF-121–240

Reviewed at `5e1a73305135da63baa3c482d9ce3e201b3d8d7e` under [dispatch G2](../../../docs/phase86-dispatch.md#g--a-results-library-people-can-read). The checkout matched that SHA and was clean at intake. This is a specialist comparison of each current blurb with its registry title, statement, scope, status and inputs. Cross-model review is not independent human peer review. The review does not reprove the cited theorems.

**Verdict.** 113 summaries pass. Seven need corrections in editorial patch `GF02-math.json` (see [integration](README.md)). The dry-run import `python -X utf8 -B scripts/reader_schema.py import fixes/GF02-math.json --replace` planned 7 replacements and wrote nothing. A blurb may select one consequence when the decisive hypotheses of that consequence survive.

## Corrections

| ID | Issue | Replacement |
| --- | --- | --- |
| GF-121 | The second count is on the original schedule, and the overlapping count does not give internal mixed pairs. | In every integer base, the overlapping unequal-pair count in e’s factorial source, divided by log N, has lower limit at least 1/log 2. On the original schedule that bound holds for digits different from any prescribed positive digit, and internal mixed pairs remain open. |
| GF-124 | The tail is the signed nonadjacent-form tail, not an unspecified signed-digit tail. | For each of two specified midpoint families of the signed Lambert sum E₊(8), shifts of lower density greater than 1/15000 have an absolute nonadjacent-form tail beyond the first sixteen columns smaller than 1/16. |
| GF-130 | The three decimal sevens are a finite certificate through shift 262144. Infinitely many crossings remain open. | A finite certificate of exact Bailey–Borwein–Plouffe and Machin enclosures for π finds three crossings in the decimal seven band through shift 262144, certifying sevens at fractional places 15986, 24933 and 60483. Infinitely many such crossings remain open. |
| GF-134 | Ordinary, signed and odd-index sums are three series. They are not all named E(2ᵏ). | Using a reconstruction of an unrefereed claim, every fixed power-of-two word has positive lower frequency in the ordinary, signed and odd-index dyadic Lambert sums at each fixed stretch k≥1, uniformly on late windows Nᵃ≤H≤N for fixed a above 7/12 and at most 1. |
| GF-148 | The 34 hexadecimal crossings are a finite certificate through shift 2048. Infinite crossings remain open. | For the hexadecimal Bailey–Borwein–Plouffe frontier of π, a complete zero run of length at least two starting off the specified hold schedule forces a crossing. A finite certificate of exact enclosures finds 34 crossings through shift 2048, and infinite crossings remain open. |
| GF-167 | “Harmonic lattice hypotheses” does not name the bounded scalar prime-weight collision hypotheses. | Under the bounded scalar prime-weight collision hypotheses, each large scale has linearly many source-disjoint collections of any fixed number of fixed-size groups. Completed arrivals coincide within each group, near prescribed sufficiently separated lattice offsets. |
| GF-212 | The certified series is the weighted cube C₁(3)³, whose coefficient at m sums 3 to the minus v₃(xyz) over positive triples of cubes adding to m. It is not a lacunary series on cube indices n³. | An exact finite certificate excludes rational denominators through 6.388 × 10⁸³ for the series whose coefficient at m sums 3 to the minus v₃(xyz) over positive triples of cubes adding to m, times 4 to the minus m. |

## Coverage

Each remaining identifier was checked against its statement and scope. Pass means the selected conclusion, hypotheses, quantifiers and evidence distinction survive.

| ID | Status | Disposition |
| --- | --- | --- |
| GF-121 | paper | Correct. Restore the original schedule and the internal-pair limitation. |
| GF-122 | lean+paper | Pass. The finite exceptional-mass bound is the Lean part; list and conditioning deductions stay written. |
| GF-123 | paper | Pass. The joining is synthetic, and actual ln 2 prefix disagreements stay open. |
| GF-124 | paper | Correct. Name the nonadjacent-form tail. |
| GF-125 | paper | Pass. The growing harmonic is the next Stoneham numerator, and t=3ᵏ. |
| GF-126 | paper | Pass. Li’s published estimate is named, with non-effective constants. |
| GF-127 | paper | Pass. The reconstructed unrefereed claim, word, exponent range and complete-window proportion match the pilot wording. |
| GF-128 | paper | Pass. The signed window law uses the reconstructed arithmetic, and binary simple normality is not claimed. |
| GF-129 | paper | Pass. The all-shift geometric means are exact; the ground-return average stays open. |
| GF-130 | paper | Correct. Mark the three crossings as a finite certificate. |
| GF-131 | lean+paper | Pass. Lean supplies the power-radix alignment; the arithmetic hypotheses remain written and use the reconstructed claim. |
| GF-132 | lean+paper | Pass. The mean bound and the simple-nonnormality threshold 1/k≤(b−1)/2 are both kept. |
| GF-133 | paper | Pass. The control is a synthetic simply normal irrational, with no Lambert law. |
| GF-134 | lean+paper | Correct. Separate the ordinary, signed and odd-index series. |
| GF-135 | paper | Pass. Only binary words with at most one 1 are claimed for the squarefree series. |
| GF-136 | paper | Pass. The selected claim is the divisor-bit collision groups at each fixed stretch and multiplicity. |
| GF-137 | paper | Pass. The truncated-count information estimate and the two-mark obstruction stay distinct. |
| GF-138 | paper | Pass. The exponent and density concern the prescribed rational Taylor trajectory. |
| GF-139 | paper | Pass. The paired internal count uses positions N and ⌊N/r⌋ and does not identify the contributing radix. |
| GF-140 | lean+paper | Pass. The selected-row mass bound keeps the exceptional mass and the K most likely readings. |
| GF-141 | paper | Pass. Absolute scaled error below one covers either sign, and constant words are excluded from the transferred frequencies. |
| GF-142 | paper | Pass. The positive lower frequencies are for the unions 0ᵏa and a0ᵏ. |
| GF-143 | paper | Pass. Binary normality of y, k≥3 and the mismatch frequency are kept, without independence. |
| GF-144 | paper | Pass. The binary transitions and upper discrepancy are stated; the single-digit marginal stays open. |
| GF-145 | paper | Pass. The three-quarter control is synthetic; the octal test is for the actual signed series. |
| GF-146 | paper | Pass. The denominator rate is in natural density, including even stages. |
| GF-147 | paper | Pass. The gap bound keeps A²≤2ᴸ and the two early square exceptions. |
| GF-148 | paper | Correct. Mark the 34 crossings as a finite certificate. |
| GF-149 | paper | Pass. The 4/3 complexity bound is for e and 1/e in every integer base. |
| GF-150 | paper | Pass. The higher-moment rate uses Li’s published estimate with non-effective constants. |
| GF-151 | paper | Pass. The degree ceiling is chosen before the construction. |
| GF-152 | paper | Pass. The rectangle rate is pointwise on a fresh field selection. |
| GF-153 | paper | Pass. The 448 excluded starts are a finite exact-arithmetic test at stages 64–511. |
| GF-154 | paper | Pass. The two-sided shadow bounds keep t=3ᵏ and n≥0. |
| GF-155 | paper | Pass. The residue count and the power-of-three sign identity are the selected claims. |
| GF-156 | paper | Pass. The entropy ceiling keeps ρ=1/log₂9 and is attained at zero violations. |
| GF-157 | lean+paper | Pass. Complete counts transfer both ways for a nonconstant rational-affine map. |
| GF-158 | paper | Pass. Strict discrepancy uses the reconstructed one-one word law on the stated windows. |
| GF-159 | paper | Pass. The joint claims are for ordinary E(4) and E(4)/3 on the common windows. |
| GF-160 | lean+paper | Pass. The prefix mixture, one-frequency interval and dimensions match the statement. |
| GF-161 | paper | Pass. Rational Euler translates keep the dimensions and the one-third word floor. |
| GF-162 | paper | Pass. The normalized floors decrease to the largest uniform Bernoulli weight. |
| GF-163 | paper | Pass. The Stoneham parameters keep c>2 and coprimality with the base. |
| GF-164 | paper | Pass. The sharper E(4) transition and discrepancy bounds are all-prefix statements. |
| GF-165 | paper | Pass. The prefix limit is taken before the window width. |
| GF-166 | paper | Pass. The conclusion is a finite union of multi-one words, not a selected member. |
| GF-167 | paper | Correct. Name the bounded scalar prime-weight hypotheses. |
| GF-168 | paper | Pass. Exact prefix tests and the signed simple-normality statistic use the reconstructed claim. |
| GF-169 | paper | Pass. The moving-window count error keeps M at least a fixed positive power of T. |
| GF-170 | paper | Pass. The 3-adic valuation and the r≥27 ambiguity match the statement. |
| GF-171 | paper | Pass. The selected bound is the D≤2ⁿᐟ¹⁰⁰, K=3.423 case on the actual Taylor phase. |
| GF-172 | paper | Pass. The smaller ceiling needs the interior slice and uniform rotation marginal. |
| GF-173 | paper | Pass. The restricted-denominator bound is for 2-, 3- and 5-smooth bases. |
| GF-174 | paper | Pass. The binary valuation identity holds for every m≥1. |
| GF-175 | paper | Pass. Both laws concern the prescribed quadratic and Markov–Apéry paths. |
| GF-176 | lean+paper | Pass. The large-k word law and the k≥78 and k≥76 thresholds match the statement. |
| GF-177 | lean+paper | Pass. p-independence is the condition that exponent ratios avoid powers of p. |
| GF-178 | paper | Pass. The three discrepancy ceilings are the stated exact-arithmetic bounds. |
| GF-179 | paper | Pass. Relative rectangle error vanishes when M/log T→∞, using Haar measure on the algebraic coset. |
| GF-180 | lean | Pass. Lean proves the capped conservation and finite-window overflow bounds. |
| GF-181 | lean+paper | Pass. The selected claim is the Lean length-13 affine witness. |
| GF-182 | paper | Pass. The opposite-sign bound keeps D through 2³·³⁶⁵ⁿ and the 2.376664 exponent. |
| GF-183 | paper | Pass. The selected claim is the effective Cahen bound in every integer base. |
| GF-184 | paper | Pass. The Apéry residue is a common step function for k≥⌈t/2⌉. |
| GF-185 | paper | Pass. The length-59 periodic word is the transition-floor barrier. |
| GF-186 | paper | Pass. The gap law is the iterated limit, prefix length first and then k. |
| GF-187 | paper | Pass. Distinctness is within the 6t packet; exponential-sum cancellation stays open. |
| GF-188 | lean+paper | Pass. The binary thresholds of this record are k≥20 and k≥19. |
| GF-189 | paper | Pass. Carry recovery at the critical squarefree stretch takes the prefix limit first. |
| GF-190 | lean+paper | Pass. The de Bruijn translate is overlapping normal of exact order L and fails every longer word. |
| GF-191 | paper | Pass. The symbolic limit places mass θ on the two constant sequences, prefix first. |
| GF-192 | lean+paper | Pass. Prefix sparsity and moving-window local control are distinguished. |
| GF-193 | lean+paper | Pass. The valuation is exact for every m≥1; the recurrence comparison names the Kalisch preprint. |
| GF-194 | paper | Pass. The smaller ceiling is for four-clock agreement controls, not the entropy of ln 2. |
| GF-195 | paper | Pass. Farey neighbors give the refined run bound and the near-extremal equation. |
| GF-196 | paper | Pass. The relaxed signed bounds at stretch 3 contain 1/2. |
| GF-197 | paper | Pass. Entropy is in nats, so the carry cost is ln 2; the dimension restatement names the preprint. |
| GF-198 | lean+paper | Pass. The zero-distance identification uses the Bergelson–Downarowicz preprint. |
| GF-199 | lean+paper | Pass. Distinct nested binary ln 2 tails have strong dimensions summing to at least 1. |
| GF-200 | lean+paper | Pass. The fixed-cutoff criterion keeps vanishing head discrepancy and vanishing tail cost. |
| GF-201 | paper | Pass. Strong dimension is at most the coefficient entropy rate divided by ln b. |
| GF-202 | paper | Pass. Every nonempty proper subsum is binary normal, and the full sum is 5/8. |
| GF-203 | lean+paper | Pass. An odd prime index cannot finish before cutoff 2p, and a construction finishes by 2m. |
| GF-204 | paper | Pass. The explicit positive partition and the universal closing lower bound are both kept. |
| GF-205 | lean+paper | Pass. The 1/e subsets keep the original alternating signs, with largest index at least 8. |
| GF-206 | paper | Pass. Rational multiples of ln 2 in the minus-sign dyadic alphabet come from two relations. |
| GF-207 | paper | Pass. The rational first-order hexadecimal representations form one affine line with two minimizers. |
| GF-208 | lean+paper | Pass. The base-b Vacca–Addison identity and the bracket width are kept. |
| GF-209 | lean+paper | Pass. The binary thresholds of this record are k≥17 and k≥15. |
| GF-210 | paper | Pass. The E(4) discrepancy ceiling and the squarefree digit floors match the statement. |
| GF-211 | paper | Pass. Equal dimensions strictly between 0 and 1 are realized, effectively for computable values. |
| GF-212 | paper | Correct. Identify the weighted cube series C₁(3)³. |
| GF-213 | computation | Pass. The 393-result graph is a finite audit. |
| GF-214 | lean+paper | Pass. Moment cancellation drops good primes in (M/(r+1), M] with square above M. |
| GF-215 | paper | Pass. The five-term identity cancels the first moment and has odd-denominator rate 1/6 nat per bit. |
| GF-216 | lean+paper | Pass. Finite ordered heads of the 3-free grouping are binary normal. |
| GF-217 | lean+paper | Pass. Joint uniformity of the zero-row-sum combinations forces the tail-dimension sum. |
| GF-218 | paper | Pass. The continuum of normal numbers at distance 1/2 names the preprint for the related counterexample. |
| GF-219 | paper | Pass. Dim_J is the joint strong finite-state dimension. |
| GF-220 | lean+paper | Pass. The odd-ray states follow an eventually periodic cycle. |
| GF-221 | paper | Pass. The subexponential deadline has binary logarithm O(N/log log N). |
| GF-222 | lean+paper | Pass. The squarefree discrepancy and transition floors match the stated decimals. |
| GF-223 | paper | Pass. The three ordinary discrepancy ceilings match the stated decimals. |
| GF-224 | lean+paper | Pass. E₊(8) is simply nonnormal for every 2ˡ with l≥5, and binary E₊(2ᵏ) for k≥16. |
| GF-225 | paper | Pass. The π² representative uses Broadhurst’s dilogarithm-ladder preprint. |
| GF-226 | paper | Pass. The dense cyclotomic interval is filled exactly when K≥13. |
| GF-227 | computation | Pass. The five new operations are checked by a finite test suite. |
| GF-228 | paper | Pass. The squarefree discrepancy ceiling and the bounded-gap union match the statement. |
| GF-229 | lean+paper | Pass. The carry-mean examples are stationary models, and the actual series remains undecided. |
| GF-230 | paper | Pass. The three ordinary discrepancy ceilings match the stated decimals. |
| GF-231 | lean+paper | Pass. The base-16 total-variation gap and the bases 2ˡ with l≥4 are kept. |
| GF-232 | lean+paper | Pass. The paper deadline is 384 N√N, and Lean verifies a separate 16 N² partition. |
| GF-233 | lean+paper | Pass. A b-adic packet defect drops out after enough digits have shifted past it. |
| GF-234 | paper | Pass. Same-prime same-order joint normality is rational independence of the cyclotomic evaluations, with size at most φ(d). |
| GF-235 | lean+paper | Pass. The four-node identity keeps the 5/32 nat and 3/4 depth bounds. |
| GF-236 | lean+paper | Pass. Consecutive CR-07 blocks are binary normal, using Dusart’s preprint estimates. |
| GF-237 | paper | Pass. The common density-zero set works simultaneously for every integer base, using the Matomäki–Radziwiłł preprint. |
| GF-238 | paper | Pass. The 7-power quotients are simply normal and order-2 nonnormal in binary. |
| GF-239 | paper | Pass. The η(12τ)² prime-subseries frequencies use Bombieri–Davenport; the Euler-square analysis names the preprint. |
| GF-240 | paper | Pass. The computable coefficient rule realizes every computable common dimension in (0,1). |

## Provisional and finite entries

The unrefereed or preprint inputs in this range are GF-127, GF-193, GF-197, GF-198, GF-218, GF-225, GF-236, GF-237 and GF-239. Each corresponding blurb names that dependence, or names the reconstruction of the unrefereed claim. GF-128, GF-131, GF-134, GF-135, GF-158, GF-159, GF-166 and GF-168 inherit the reconstructed arithmetic and say so. Finite certificates selected for the card are marked as finite, tested or exact-arithmetic computations. GF-130 and GF-148 needed that marking restored.

## Validation

Windows Python. `python -X utf8 -B scripts/reader_schema.py import fixes/GF02-math.json --replace` returned a dry run with 7 replacements in `GF.toml` and wrote nothing. No registry statement, status or non-blurb field was edited.
