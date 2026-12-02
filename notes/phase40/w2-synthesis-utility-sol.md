# Phase 40 Wave II exact synthesis utilities

The `synthesis` command accepts an action name and a JSON file. Use integers or strings such as `"3/8"` for exact inputs. The JSON decoder rejects duplicate keys and non-integer numbers, including exponent notation. The CLI emits reduced rational strings and the Python API returns `Fraction` values. Each new action uses the existing schema-1 envelope with `operation`, `input` and `status`.

```sh
python -B scripts/research_tools.py synthesis multicutoff input.json
```

The certificate statuses are `proven_exact_identity`, `valid_finite_certificate`, and `proven_mathematical_rejection`. `incomplete_search` reports a computation budget limit and includes the relevant proof note in `source`. `missing_checker` reports an unsupported target binding, and `missing_theorem_hypothesis` marks an unchecked or failed premise. `numerical_candidate` remains reserved for numerical evidence. The new commands require exact input and produce no numerical candidates. Normality of a named classical constant requires its own theorem and an exact binding to the constant. Cross-model review is not independent human peer review.

## `multicutoff`

```json
{"preset":"Astra","N":1,"shift":96}
```

Use `preset` equal to `Astra` or `CC-01`, or supply parallel arrays `nodes`, `coefficients` and positive `slopes`. A preset also accepts a slope override. The radix `b` defaults to 2, the clock `N` to 1, and `max_cutoff` to 512 with a ceiling of 2048. In binary the default `shift` is the nonnegative certified number of precision bits. In other radices it is zero. The identity under test is the logarithm of 2. Prime exponents verify it exactly. Terms at equal nodes and equal slopes are combined before the band and height calculation. Equal nodes with different slopes contribute different finite prefixes.

For each active term the cutoff is ⌊λᵢN⌋. The output enumerates the cells `(lo, hi]` of the breakpoints λᵢ/j, including all simultaneous changes. `terminal_nonzero_through` gives the end of a lower interval certified to have nonzero band values by the Taylor tail bound and ln 2 > 1/2. Summing its length and the nonzero cell lengths gives `rho`, the exact good-prime coefficient of the natural logarithm of the denominator per clock step. The prime number theorem is the external asymptotic input. Exceptional node primes and coefficient primes outside the radix are listed separately. A coefficient-only prime contributes O(log N) to the denominator log. An exceptional odd node prime leaves `full_odd_rate_established` false and sets `full_odd_rate` to null. For an odd radix, `full_off_radix_rate_established` also accounts for an exceptional prime 2.

The result includes the signed Taylor error enclosure, finite precision bounds in bits, guaranteed bits per step, coefficient heights, reduced radix depths before and after shifting, and the shifted numerator's bit length. `precision_slope_bits` encloses the minimum termwise precision slope, and `good_rate_nats_per_bit` uses that clock. A uniquely slowest tail or the balanced CC-01 expansion also establishes the actual precision slope. The reported binary shifted slope is an upper bound for a shift at the precision scale. Zero shifted slope allows logarithmic residual depth.

Astra's schedule `(15,14,12,10)` has `rho = 15` and precision slope strictly above 96 bits per step. It certifies a full odd rate below `5/32` nats per bit and a shifted depth slope below `3/4` per precision bit. At `N = 1`, shifting by 96 yields exactly 102 bits of absolute precision, odd denominator 9009, shifted depth 72 and numerator height 181 bits. The balanced CC-01 schedule `(1/2,1/3)` attains the `1/2` nats-per-bit bound at zero shifted depth slope. [Astra's band and depth proof](w1-joint-log-rays-astra.md#1-the-per-node-band-law) · [Sonnet's zero-depth barrier](w1-joint-log-rays-sonnet.md#e40-3-radix-classification-and-the-zero-depth-barrier)

## `weight_cone`

```json
{"mode":"bounded","width":2,"grid":[1,2],"potentials":[-1,0,1],"marks":[[1,"1/2"],[-3,"1/4"]]}
```

The default `evaluate` mode takes positive `p_plus`, optional `p_minus` defaulting to `p_plus`, and optional `potential` defaulting to zero. Prices are listed from the least significant bit. The width is 1 through 10. A cyclic price vector must satisfy vᵢ₊₁ ≤ 2vᵢ at every phase. The two-state recurrence computes every free-end digit cost, including the endpoint potential. Their exact mean is the uniform block floor. The block range converts a certified positive margin into a total variation lower bound.

Use `source: "finite"` with `marks` as `[signed_nonzero_integer, mass]` pairs, or let `marks` select this source automatically. Missing mass in a finite law represents zero cost. `stretch` defaults to 1 for a finite source. `source: "E_+(8)"` uses the proved one-source phase and mark laws at stretch 3. It uses Astra's outward-rounded rational mass and first-moment bounds for the omitted marks. Default source padding is one full period, which gives the unrestricted fixed-end minimum since a later resolution repeats a phase at extra cost. A smaller `padding` gives an upper cost for that specific construction, with the unrestricted minimum still used for the lower bound.

The `bounded` mode exhausts both sign vectors on `grid` and all values of `potentials` (default `[0]`). Set `symmetric: true` to require equal sign vectors. It returns all maximizers of the exact uniform floor or the certified lower margin, plus an enclosure for the optimum unrestricted margin. That enclosure is exact for a finite mark law with full padding. The integer and rational grid search is capped by the block and source work estimates. The continuous `symmetric_eplus8` mode checks the full cyclic cone through width 4 using the Wave I chamber enumeration. Symmetry makes the uniform floor an even concave function of the endpoint potential, so zero gives its maximum. The optimum enclosure divides the block margin by the sum of one period's prices. Equivalently, it divides the per-bit margin by the mean price per bit, as in Astra's theorem. At width 4 the 11 chambers have 24 distinct rays. The maximizing ray is `(1,1,2,2)` up to scaling in this phase order, with outward-rounded margin bounds `[-0.004126328, -0.003926225]`.

The `astra_eplus8` mode checks the sign-dependent prices `(2,1,2,1)` and `(1,2,4,2)` with potential −1 and one leading zero. It reproduces the floor `33/16` and the total variation bound `18053127520463640709457/2000000000000000000000000` under the Wave I phase and mark theorems. [Signed prices, arithmetic source law, and symmetric cone proof](w1-signed-lambert-astra.md)

## `reset_check`

```json
{"mode":"cyclotomic","b":2,"p":3,"components":[[1,1],[2,2]],"u":2,"levels":4}
```

The default `rational` mode takes `b` (default 2) and `packets`. Each packet supplies a positive `length` and either its scaled `sum` or an array `terms` of `[offset, coefficient]` pairs. Each offset is unique within its packet and begins at 1. For length *L* and offset *i*, the packet sum includes `coefficient * b**(L-i)`. Optional per-packet `expected_phase` and top-level `require_exact` are assertions. A failed assertion gives a mathematical rejection. Exact packet floors *N* and defects δ are returned with the propagated phase Φ, computed modulo one after multiplying the previous phase by bᴸ and adding δ.

Each defect and phase has a radix-supported delay and a coprime denominator, including for composite radices. The reported inherited radix part is forgotten once the packet length reaches its delay. Multiplication is invertible on the coprime part, which can still cancel when the incoming defect is added. The finite defect denominator LCM pertains to the supplied packets.

The `cyclotomic` mode takes odd prime `p` coprime to `b`, distinct `[index, coefficient]` components, a cell `u` in `[S,pS)` where `S` is the largest active index, and optional `levels` for finite packet replay (default zero). The checker computes `ord_p(b)`, exact polynomial reduction modulo Φ_d and the packet denominator divisor `Q0`. On divisibility, the reset theorem gives `Q0` as a bound on denominators of all packets. With nonnegative coefficients, the upper strong dimension bound is `p(u-c_min)/((p-1)u)` and the upper lower dimension bound is `(u-c_min)/((p-1)c_min)`. The example yields `3/4` and `1/2`. Signed inputs can verify divisibility and the denominator bound while leaving the dimension premise unmet. [Defect calculus and cyclotomic reset theorem](w1-packets-information-sonnet.md#3-natural-cyclotomic-resets-g1)

## `partition_plan`

```json
{"N":17}
```

The default `dyadic` mode constructs the initial part of the positive Taylor partition through `N`, or completes an arbitrary subset `indices` of `[1,X]` when supplied with `X`. Omitting `indices` selects the full interval. Both `N` and `X` are bounded by 128. For each odd prime power q = pᵉ ≤ X the checker offers the first two doubling lifts above X² of each qk with odd k < p. All offers are checked for distinctness, membership in `(X²,4X²]`, and the required prime depth. Each descent record contains the offered indices, the selected residues' target, the chosen indices and the reduced depth before and after the update. The final sum is recomputed from the original positive Taylor terms and checked for dyadic integrality. The dyadic stages give `M_N ≤ 4(2^ceil(log2 N))² ≤ 16N²`. The deadline concerns the largest chronological index in a group meeting `[1,N]`. [Quadratic completion proof](w1-packets-partitions-astra.md#1-positive-cross-ray-completion)

The `window` mode takes `block: [K,Kprime]` and an odd `p` to delete multiples of `p`, or `filter: "coprime10"` to retain indices coprime to 10. The `witnesses` list contains unique prime-power maxima with positive exponents. A singleton contributes one witness per prime dividing its index. With single deletion, `two_is_witness` checks uniqueness in the 2-adic window formula, including a singleton with exponent zero. For `(4,7]` and `p = 3`, prime 2 ties, while 5 and 7 each give a witness. Empty blocks and blocks without a positive-exponent witness return `missing_theorem_hypothesis` with a reason. `weighted_head` takes `b` in `{2,3}`, prime `p ≥ 5` and `K`, and tests the unique valuation minimum for the CC-01 mask or native ternary odd mask. The absence of a witness leaves that sufficient criterion unmet. [Window and weighted heads](w1-joint-log-rays-sonnet.md#3-track-f--consecutive-cr-07-blocks-with-multiples-of-p-removed)

`protected_rows` takes distinct unused `anchors` from 2 through 128 and optional `max_index`, which defaults to 50,000 and accepts values from 2 through 100,000. It uses complete positive five-node GF-215 Taylor rows, eliminates depths for primes above 5, and inserts a marker `2 * 15**J`. It checks the reduced odd denominator is exactly `15**J`. The marker grows as the protected depth increases. Index budgets in the supported range allow at most three markers, and even a small anchor set can return `incomplete_search` when a helper or marker exceeds the cap. [Protected Taylor rows](w1-packets-partitions-astra.md#5-protected-primes-for-the-five-node-moment-cancelling-logarithm)

## `multi_prime`

```json
{
  "b":2,
  "primes":[3,5],
  "relations":[[0,0],[1,-1]],
  "resonance":[{"p":3,"seeds":[[10,1],[14,-1]]}],
  "cuts":[9,10,14],
  "ray_families":[{"p":5,"sums":[[[1,1]],[[2,1]]]}],
  "dense":[{"p":3,"K":13}],
  "hall":[{"name":"candidate","matrix":[[1,-1]],"dimensions":["1/4","1/2"]}]
}
```

Each entry checks a specified family or condition. If `primes` is given, every axis must use a distinct off-radix prime within its section and from that list. `relations` proposes integer characters in the declared prime order. The zero character is an exact identity. Unique factorization excludes any nonzero relation on at most two coordinates. For larger support, an exact rational enclosure for the reciprocal-log dot product can disprove a proposed relation by separating it from zero. An enclosure containing zero leaves the character unresolved. The full phase torus is certified only for one or two declared primes. `resonance` takes finite integer-weight seed sets of p-free multiples of `ord_p(b)` and computes the piecewise integer K1 function exactly. `cuts` tests simultaneous resonance at specified positive integer clocks on the actual flow. A nowhere-resonant axis excludes simultaneous resonance for the supplied axes everywhere. Sample cuts do not determine a dense orbit or a phase-spectrum extremum.

`ray_families` takes CR-01 sums at each odd prime, computes their reduced vectors in the cyclotomic basis at every change of cell and returns the minimum rank and the bound φ(d). A deficient tuple receives an explicit integer kernel witness at a cell. `dense` compares each requested positive coefficient cap `K` with the exact filled-interval threshold, including the even-prime formula in odd radix. `hall` accepts named candidates with integer zero-row-sum `matrix`, optional column `dimensions` in `[0,1]` and optional nonnegative `weights`. The inherited Hall checker computes all subset constraints and their exact slacks and the minimum-weight basis when requested. A negative slack rules out the submitted dimension caps under the jointly uniform row premise. Passing every inequality establishes feasibility of the submitted caps for those inequalities. [Phase subgroup and dense threshold](w1-cyclotomic-classical-sol.md#k1-arbitrarily-many-off-radix-primes) · [Ray rank and Hall pruning](w1-packets-information-sonnet.md#5-joint-information-and-the-hall-principle-h1h4)

The batch status exposes unresolved checks or, if all checks are decided, any rejection. For `dense`, a rejection concerns filling the convex hull at the submitted cap. For `resonance`, it concerns the existence of a resonant cell on that axis. For `cuts`, it concerns simultaneous resonance at that particular clock. The example returns `proven_mathematical_rejection` for the `[1,-1]` relation, the cut at 10 and the Hall candidate. A well-formed request with `target` returns `missing_checker` after input validation, since the tool has no named-target binding.

## Verification

The regression tests independently enumerate two-state carry paths, compare finite prime-band residues against reduced Taylor sums, verify tied cutoffs and exact packet defects, recompute the dyadic group sums and congruences, and find local Hall deficits even when total dimension passes. The AST audits check the exact synthesis module and its Wave I signed-price dependency. The runtime test checks the results of powers, true division, built-in `pow` and attribute calls in both modules, and recursively checks the output of all five actions for floats and complex values. All five actions are exercised through the CLI, including rejection of inexact JSON and serialization of a large exact fraction.

On Hail, `python3 -B -m unittest discover -s scripts -p "test_*.py"` passed all 347 tests, including the Phase 40 exactness checks.
