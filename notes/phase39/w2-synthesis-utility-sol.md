# Phase 39 Wave II · Exact synthesis utilities

Base commit `7d9607c`. The five subcommands below extend the [synthesis CLI](../../scripts/research_tools.py) and use the exact arithmetic in [representation_synthesis.py](../../scripts/representation_synthesis.py). Cross-model review is not independent human peer review.

## CLI reference

Each action reads one UTF-8 JSON object. Write rational inputs as integers or strings such as `"2/3"`. The CLI rejects decimal and exponent notation, nonfinite numbers, and repeated JSON keys. Python `Fraction` values serialize as strings. Indices into a matrix or input node array start at zero. Malformed input exits with code 2. A well-formed decision is returned as JSON, with `status` describing the result.

```sh
python3 -B scripts/research_tools.py synthesis moments INPUT.json
python3 -B scripts/research_tools.py synthesis frontier INPUT.json
python3 -B scripts/research_tools.py synthesis protect INPUT.json
python3 -B scripts/research_tools.py synthesis carry_dual INPUT.json
python3 -B scripts/research_tools.py synthesis entropy_rank INPUT.json
```

### `moments`

Give `nodes` with 0 < |*x*| < 1 and optional `coefficients`. The default `target` is `"ln 2"`. An object such as `{"2":1,"3":"-1/2"}` specifies the logarithm of a positive product by its prime exponents. `order` defaults to zero and requires that many initial moments to vanish. Set `exact_order` to true to also require the next moment to be nonzero. Omitting `coefficients` asks for a minimum-support rational solution on the given distinct nodes. Verification accepts up to 16 nodes. The exhaustive support search accepts up to 12.

```json
{"nodes":["-1/2","-3/4","-7/8"],"order":1,"exact_order":true}
```

The prime-exponent and first-moment rows have rank 2 together. The first two nodes give the minimum-support solution (3, −2, 0). The observed first two moments are 0 and −3/8, so the first two band prefixes are 0 and 3/16. The reported good-prime rate α is 1/2 per common Taylor index. The same rate applies to the entire odd denominator here because the nodes are dyadic.

The verifier compares prime exponents by rational row reduction. In the support search it exhausts subsets in increasing size, starting at the Vandermonde lower bound for a nonzero identity. For an exact-order request it also checks whether the next moment is nonzero anywhere on the affine solution space. The output includes the prime-exponent, moment, combined and augmented ranks.

The band certificate evaluates every prefix through `K0`. Its unexamined band weight is 1 / (`K0` + 1). It requires this to be strictly smaller than `tolerance`, whose default is `"1/32"`. The default `max_prefix` is 512, with a configurable maximum of 1024 and an additional denominator-growth cap. For a nonzero target, a rational logarithm enclosure and a decreasing Taylor-tail bound certify that all subsequent prefixes are nonzero. For an identically zero series the rate is zero. For a nontrivial series with zero target, each parity of the integral remainder has a dominant rational integrand contributed by the nodes of largest modulus. The checker expands that integrand at 1 through its first nonzero term (constant or linear), then bounds the derivative error and the smaller nodes. The resulting bounds decrease beyond the certified cutoff.

The finite band data and the rate calculation are **Finite certificates**. The passage from the band sum to log-denominator asymptotics uses the **Paper proof** and the prime number theorem as **External input**. For general nodes the CLI lists odd node-denominator primes separately because they can contribute an additional linear cost. If the bounds are inconclusive at the cap, the CLI reports `unsupported` and includes the proven enclosure and any verified identity. [Moment and band proofs](w1-moment-logs-sol.md#1-common-cutoff-identity-and-prime-bands)

### `frontier`

Give `N` and an array of `representations`. The presets are `Taylor`, `CC-01`, `I3`, `I5`, `W1-E-Sol`, `W1-EF-Sonnet-K1`, `W1-EF-Sonnet-K2`, and `W1-EF-Sonnet-K3`. Each custom row is an object with a distinct `name`, `nodes`, and `coefficients`. Every row has to pass the prime-exponent equations for ln 2.

```json
{"N":4,"representations":["Taylor","CC-01"],"odd_metric":"ln_q"}
```

Taylor gives 131/192 and CC-01 gives 11/16. Their cost quadruples are respectively (2, 2, 6, 2) and (1, 0, 7, 1). The coordinates are the bit length of the reduced odd denominator *q*, the residual denominator depth after shifting by 2<sup>4</sup>, guaranteed absolute precision in bits, and the eventual binary period. CC-01 dominates Taylor on this input.

In the default `"mode":"cutoff"`, `N` is the common Taylor index. CC-01 uses its native exponent cutoff, with indices ⌊*N*/2⌋ and ⌊*N*/3⌋ on its two terms. With `"mode":"bit_budget"`, the checker uses the smallest supported clock that certifies error at most 2<sup>−*N*</sup> using the tail bound. `shift` defaults to `N` in either mode. Both are bounded by 512, with a further ceiling on denominator growth for large custom nodes. Precision is reported for the unshifted rational prefix. `orbit_metric` is `"period"` by default or `"support"` to minimize the count of active nodes. The period is the exact order of 2 modulo *q*, with period 1 when *q* = 1.

The rational `ln_q_enclosure` is computed using the positive atanh series with a geometric tail. By default `odd_metric` is `"bits"`. With `"ln_q"` the comparison orders the exact denominators, since ln is strictly increasing. The checker minimizes the first, second and fourth coordinates and maximizes the third. Ties do not dominate one another. The reported frontier is over the verified input rows and the selected finite clock.

The LS-01, ST-01, CC-37 and CR-01 verdicts concern the direct submitted shape. A reduced node numerator with absolute value greater than one contributes an exponent-dependent numerator and fails the prescribed alphabet. The full Taylor representation has infinitely many rays. Individual fixed heads have their own separate theorem hypotheses. If a unit-numerator custom row supplies no supported template definition, the verdict is `unsupported`. [Frontier and template scope](w1-frontier-escape-sonnet.md#6-template-compatibility-the-key-table) · [Native CC-01 clock](../../docs/registry/CC.toml)

### `protect`

Give the construction radix `b` and an odd prime `p` coprime to it. Supply `components` as pairs `[m,a_m]`, or `block:[K,K_prime]` for unit weights on *K* < *m* ≤ *K′* with *p* ∤ *m*. The component and block index cap is 10,000.

```json
{"p":3,"b":2,"block":[0,8]}
```

The witness is (2, 8, −3). Indeed, 8 is the sole active index where the 2-adic valuation of 1 / *m* reaches −3. F-1 establishes normality in base 2 of the specified fixed finite ray sum. For multiple active components, candidate primes are precisely the primes in the reduced numerators and denominators of *a*<sub>*m*</sub> / *m*, except *p*. Outside this set all valuations tie at zero. For a singleton, *q* = 2 always works.

By default the tool also checks the cyclotomic remainders for *p* ≤ 127, maximum index ≤ 2048 and at most 4096 cells. Set `cyclotomic:false` to omit that check. A failed unique-minimum search is inconclusive by itself. For example, `{"p":3,"b":2,"components":[[1,1],[2,"2/3"]]}` has no F-1 witness and has resonant cells 3, 4 and 5, so CR-01 classifies that sum as nonnormal in base 2. Attaching a classical `target` is refused. The finite witnesses use **Finite certificate** arithmetic. Classification uses the **Paper proof** of F-1 or the cited CR-01 theorem, which is **Kernel-verified**. [F-1 proof](w1-frontier-escape-sonnet.md#7-protected-prime-regrouping-and-theorem-f-1-track-f2) · [CR-01 statement and Lean references](../../docs/registry/CR.toml)

For an anchored selective-CRT group, supply a `ray` object instead. Specify a `seed` coprime to `p`, with optional starting `level` (default 0), constant rational `weight` (default 1), and denominator `order` (default 1). The original terms at indices *n* = seed · *p*<sup>*j*</sup> are weight / (*n*<sup>order</sup> · *b*<sup>*n*</sup>). The CRT modulus is the part of the reduced denominator of weight / seed<sup>order</sup> outside the primes dividing *bp*. Give optional `residues` keyed by primes of that modulus to prescribe the scaled group residue modulo their full available powers. Every other coordinate must vanish.

```json
{"p":3,"b":2,"ray":{"seed":5,"weight":"1/7","residues":{"7":6}}}
```

The group uses levels 0 and 2, at original indices 5 and 45. Multiplying its value by 35 gives residue 20 modulo 35, which vanishes modulo 5 and is 6 modulo 7. The reduced denominator is 7 · 3² · 2<sup>45</sup>, so the depth at 3 is exactly 2. The search grows the reachable residue set from the anchor, using each new level at most once. It reports `unsupported` if the modulus, latest index or denominator size exceeds its cap. This finite certificate concerns one group. [Selective-CRT construction](w1-partitions-states-sol.md#i5i6-simultaneous-protected-primes-and-original-series-alphabets)

### `carry_dual`

For the one-sided bound, give `width` (1 to 64) and either `cylinders` as pairs `[arrival_window,lower_probability]` or a one-column `pmf` as pairs `[arrival,probability]`. The latter forms an independent product law, bounded to 65,536 cylinders. Arrivals are nonnegative integers, in order from the first column after the cut.

```json
{"width":2,"cylinders":[[[3,0],"1/3"],[[5,1],"1/4"]],
 "recovery":{"arrivals":[0,0],"incoming":13},"weights":[1,1,2,2,2]}
```

The two cylinder costs ⌊*S*<sub>*w*</sub>⌋ are 1 and 2, giving the lower bound 5/6. The unit-weight LP dual assigns each cylinder its cost with normalization multiplier zero. The all-zero word can absorb the unused probability 5/12, proving attainability for the one-sided constraints alone.

The optional `recovery` takes `arrivals` and `incoming` and checks the carry identity by comparing column-by-column carry to the packed formula. In the example, *D*<sub>*W*</sub> = 1, the truncated carry is zero, and ⌈(13 − 1) / 4⌉ = 3, the exact correction. The optional `weights` are positive rational periodic weights in least-to-most-significant order and obey the cyclic condition *w*<sub>*i*+1</sub> ≤ 2*w*<sub>*i*</sub>. The checker enumerates all words for periods up to 16 and evaluates the two-state minimum with free end states. The example gives 19/64. Appending one or two additional weights of 2 gives 49/160 and 119/384. Any of the three checks may be run independently. These outputs concern supplied finite laws, windows or weights. [Carry identity and dual](w1-squarefree-closure-sonnet.md#2-the-one-sided-structure-and-the-unit-weight-dual) · [Weighted signed-digit floor](w1-signed-lambert-sol.md#11-an-integer-inequality)

### `entropy_rank`

Give an integer `matrix` with zero row sums, up to 16 rows and 12 columns. Optional `dimensions` are rational numbers in [0, 1], with one entry per column. Optional `weights` are nonnegative rational costs per column.

```json
{"matrix":[[1,-1,0,0],[0,0,1,-1]],"dimensions":[1,1,0,0],
 "weights":["2/3","2/3",1,"7/8"]}
```

The rank is 2 and the carry budget is 4. Although the supplied dimensions sum to 2, the Hall subset [2, 3] has dimension sum zero and demands 2 − rank(*A* restricted to [0, 1]) = 1. The checker rejects the vector with this explicit witness. The greedy basis is [0, 3] and costs 37/24.

The tool reports the exact rank and every Hall right-hand side with an optional candidate slack. It also reports the raw product of row ℓ¹ norms and the corresponding carry budget for a selected independent row basis. The latter handles redundant or zero rows. The **Paper proof** requires joint uniformity of the independent combinations to interpret the Hall bounds as dimension obstructions. Passing a finite Hall test verifies only the rational inequalities. [Entropy-rank and greedy proofs](w1-entropy-rank-sonnet.md#36-hall-form-the-contrapolymatroid-refinement)

## Verification and evidence

`verified` reports checked finite assertions. `established` applies a cited theorem to the specified finite ray sum. `rejected` with `hypothesis_failed` records a failed condition, and `unsupported` with `no_checker` or `policy_refusal` records no conclusion for that check. Each action preserves its scope. None establishes normality of an unresolved classical constant.

The [controlled tests](../../scripts/test_representation_synthesis.py) include an AST audit of the entire proof module. It checks for zero float or complex literals, zero true-division operators, an allowlist of standard-library and integer math imports, and the absence of inexact and dynamic-execution builtins. Syntactically negative powers require an explicit `Fraction` base. Other powers use nonnegative integer exponents, `Fraction` bases, or modular integer exponentiation. All five actions also have exact-JSON CLI tests.

Hail passed all 315 tests with `python3 -B -m unittest discover -s scripts -p "test_*.py"`. The synthesis module accounts for 55 tests, including all 31 Phase 38 tests and 24 new tests.

The site tests check that the generated tools Markdown matches its TOML source and that the tools page includes the existing commands. The new CLI paths are documented here for the Wave IV tools-catalog integration.
