# GF-201–400 first-reader review

Reviewed 200 summaries at `043f1d06d681a393a67b6020563a7d1e86d9e00e` against the registered statements and scope. Proposed 56 replacements and retained 144 summaries. Cross-model review is not independent human peer review.

The [GF registry](../../../docs/registry/GF.toml) supplies the summary, statement, evidence level and scope for each result. All 200 summaries, statements and scope fields matched their corresponding [generated ID pages](../../../docs/digest/id/gf-201-225.md) across the eight batches. The review followed G2 in the [phase dispatch](../../../docs/phase86-dispatch.md) and used the referenced proof notes where the claim or its qualification needed clarification. The editorial patch `GF-b-reader.json` (see [integration](README.md)) contains the proposed text by ID.

| Inclusive batch | Read | Benchmark-linked | Retained | Replace |
| --- | ---: | ---: | ---: | ---: |
| GF-201–225 | 25 | 14 | 18 | 7 |
| GF-226–250 | 25 | 23 | 16 | 9 |
| GF-251–275 | 25 | 24 | 18 | 7 |
| GF-276–300 | 25 | 14 | 19 | 6 |
| GF-301–325 | 25 | 16 | 19 | 6 |
| GF-326–350 | 25 | 10 | 12 | 13 |
| GF-351–375 | 25 | 3 | 21 | 4 |
| GF-376–400 | 25 | 0 | 21 | 4 |
| **Total** | **200** | **104** | **144** | **56** |

The evidence mix is 125 paper proofs, 48 Lean-supported paper proofs, 12 kernel-verified entries and 15 finite computations. I made a second scope pass on the 104 distinct IDs cross-linked from the [classical constants](../../../docs/benchmarks/classical-constants.toml) or [arithmetic families](../../../docs/benchmarks/arithmetic-families.toml). In particular, the logarithm cutoffs control regrouping or finite-head orbits, and the π and π² cancellations concern reduced approximant denominators. The guarded words in GF-318 are actual local words, and the distinctness result as summarized in GF-284 concerns rational orbits. The finite GF-290 and GF-394 searches retain their different bounds and treatment of unevaluated inputs. No benchmark status change is supported by this review.

The schema identifies nine IDs with provisional external inputs. GF-218 attributes the binary product example to Bergelson–Downarowicz. GF-225, GF-243 and GF-261 identify the Broadhurst dependence for π², and GF-261 identifies the separate Borwein–Bradley dependence for ζ(3). GF-236 names Dusart for the consecutive binary block claim. GF-237 and GF-239 identify the Matomäki–Radziwiłł input for the Euler-square analysis, while GF-272 places it in the separate coefficient analysis. GF-284 identifies Arndt for the reciprocal Fibonacci example. These checks use the source status at the review pin.

## Issues by ID

| ID | Issue addressed |
| --- | --- |
| GF-207 | Specifies the fixed rational coefficients and the odd part of the reduced denominator. |
| GF-209 | States sufficient bounds without implying threshold optimality and includes the squarefree base-8 result. |
| GF-212 | Defines the ordered positive triples and their weights in the finite exclusion. |
| GF-216 | Defines the cutoff on whole series groups, so a finite head cannot be mistaken for a Taylor polynomial. |
| GF-218 | States what the separately attributed binary product example actually shows. |
| GF-220 | Explains odd rays and what the eventually periodic states count. |
| GF-225 | Gives the prime band and the row cutoff for the reduced denominator. |
| GF-226 | Makes the positive integer restriction on the coefficient cap explicit. |
| GF-230 | Identifies the three series directly from their summands. |
| GF-236 | Defines the group indices and makes the finite, nonempty scope explicit. |
| GF-239 | Identifies the binary specialization of the prime subseries and keeps the preprint attached to the Euler-square analysis. |
| GF-241 | States the degree-129 result without an unidentified companion product. |
| GF-242 | Places the digit restriction on the generators of the field. |
| GF-246 | Gives the strict closing bound with unambiguous grouping of the terms and exponents. |
| GF-247 | Makes the denominator product and finite partition obstruction explicit. |
| GF-249 | Identifies the first moment and the denominator from which the band disappears. |
| GF-251 | Names the second constant instead of referring to an unnamed companion. |
| GF-252 | Identifies the octal Lambert value and gives the proved pair-saving bound. |
| GF-253 | Expresses the squarefree restriction directly and clarifies that the pattern family is counted together. |
| GF-260 | Names the three degree families, evaluation point and normality base in place of the unspecified companion claim. |
| GF-262 | Locates Fourier decay in the continued-fraction measures and phase integrals. |
| GF-265 | Specifies the units of the shifted denominator rate and what the minimum budget achieves. |
| GF-274 | Replaces a generic improvement claim with the two concrete bounds and the squarefree restriction. |
| GF-276 | States that normality is in the construction base. |
| GF-277 | The densities concern residue classes of partial sums. The subsequent series use Stern coefficients. |
| GF-282 | Defines closing through N and removes the unidentified companion discrepancy claim. |
| GF-289 | Includes finite sums of series in the frequency theorem. |
| GF-290 | Explains order in terms of pairs and triples and keeps the exclusion tied to the finite search. |
| GF-298 | Gives the different starting indices in the complement identity. |
| GF-301 | Defines the scale and the fractional parts used in the wrap test. |
| GF-308 | Explains what resets in the bounded-offset prime-seed obstruction. |
| GF-310 | Defines an event as a nonzero signed digit and states the nonadjacency and matching conclusion. |
| GF-319 | Includes the infinite recurrence consequence alongside the finite replay. |
| GF-321 | Specifies the smoothness restriction on added seeds. |
| GF-324 | Gives the arithmetic overlap consequence in place of the elementary geometric-growth lemma. |
| GF-326 | Identifies the pre-carry inputs as coefficients and explains what the swap preserves. |
| GF-327 | Distinguishes a termwise representation restriction from a conclusion about the logarithm’s value. |
| GF-329 | Identifies the octal sum and expresses the length cutoff as a minimum number of sources. |
| GF-330 | Describes the truncation and boundary hypotheses in words. |
| GF-331 | Makes explicit that fairness here means the completed digits are independent fair bits. |
| GF-334 | Specifies the nonzero integer polynomial operator, evaluation point and quotient. |
| GF-335 | Describes the prefix operation behind the frequency law. |
| GF-339 | Identifies the residue orbit and the scope of the example. |
| GF-340 | Describes what is sampled and explains the equal-growth grouping. |
| GF-343 | Identifies both constants by the reciprocal Fermat sum and its complement. |
| GF-344 | Gives the host-specific pass and skip counts. |
| GF-348 | Includes the stronger repository-derived coefficient alongside the published-input fallback. |
| GF-349 | Names the phase-minus-carry sum and makes the sign and coefficient of the endpoint correction readable. |
| GF-354 | Identifies the weighted logarithm rays and describes the spread as the ratio of aligned indices. |
| GF-362 | Specifies that the approximants are rational and their orbit-distance means are over the corresponding prefixes. |
| GF-366 | Disambiguates the summand and states that the factorial-grid successor is strict. |
| GF-367 | Identifies the role of the tail correction and the spacing hypothesis for the decision criterion. |
| GF-382 | Makes clear that the limiting pair distribution is nonuniform, without asserting four distinct frequencies. |
| GF-385 | States the dependence of computability on access to the chain. |
| GF-389 | Defines the multiplier on each edge and takes its product over a cycle. |
| GF-396 | Centers the general clearance theorem and its positive lower discrepancy conclusion. |

## Validation

`python -B scripts/reader_schema.py import fixes/GF-b-reader.json --replace` was run as a dry run. It validated the 56 replacements against the pinned registry. The longest replacement is 279 Unicode characters.
