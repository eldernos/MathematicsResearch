# Phase 41 Wave II Lean formalization

**Kernel-verified.** The [ArithmeticSynthesis module](../../NormalityChecker/ArithmeticSynthesis.lean) contains **61 authored public theorems and 32 public definitions**. [Audit.lean](../../Audit.lean) lists all 93 by name, along with 14 exported equation lemmas, for **107 explicitly audited declarations**. The module is imported by [NormalityChecker.lean](../../NormalityChecker.lean).

## Positive partitions and factorial groups

- `denominator_depth_add_integral` preserves the prime factorization exponent of a reduced denominator after adding an increment of zero depth at that prime.
- `unfinished_odd_denominator` identifies the odd part after a finite subtraction of completed dyadic group sums with the odd part of the original prefix denominator. `regrouping_conserves_odd_denominator` compares two independent collections of completed groups. Both include an empty collection or a zero unfinished aggregate.
- `dyadic_fermat_self_similarity` establishes that the scaled atom at *p*ᵉ*m* and the original atom at *m* are both integral at *p* and have equal residues when *p* is odd and *p* ∤ *m*.
- `group_binary_depth_le` bounds the reduced denominator depth at two by the maximum of *n* + *v*₂(*n*) over the positive indices. `group_binary_depth_eq_of_unique` attains that depth under a unique maximizer. A dyadic group therefore has exactly that last binary position under the uniqueness hypothesis.
- `factorial_top_gap_prime_support` excludes a prime dividing a positive integer strictly above all but the top selected index when the factorial sum is integral at that prime. `factorial_penultimate_prime_support` shows that a prime dividing the preceding native index forces its inclusion and must divide *b* + 1. `factorial_consecutive_prime_support` combines the tests for sums with denominator dividing a power of *b*. Every prime factor of the top index divides *b*, and every prime factor of its predecessor divides *b*(*b* + 1).

The partition construction, the growth of the odd denominator with the cutoff and the global factorial impossibility via Størmer's theorem are paper results. [Partition construction](w1-partitions-astra.md) · [Regrouping and factorial proof](w1-partitions-sonnet.md) · [J5–J6 conservation](w1-joint-cell-packets-sonnet.md)

## Oriented residue laws

- `word_count_le_states` sends each positive-mass word to an emitting state by surjectivity. `pure_residue_word_ceiling` gives *b*ᵏ ≤ *d* for *d* states if all *b*ᵏ length-*k* words have positive mass. `oriented_residue_word_ceiling` gives *b*ᵏ ≤ *d* + 1 for an oriented grid with two sites at residue zero.
- `sharp_head_cycle` computes the normalized heads of the increments −*d*, 1, …, 1 and assigns the final zero head to the endpoint site *d*. `sharp_oriented_word_uniformity` assigns equal mass to the *d* + 1 oriented sites at *d* = *b*ᵏ − 1 and gives every length-*k* word mass 1/*b*ᵏ. The two zero orientations supply the endpoint bins at 0 and 1.
- `theta_five_residues` computes the doubling cycles of the two square heads. `theta_five_pairs` assigns count one out of four to every pair. `theta_five_triples` gives counts (0, 1, 0, 1, 1, 0, 1, 0). `theta_five_interval_discrepancy` bounds all open-deficit and closed-excess scores on the oriented grid and exhibits an attaining interval. The maximum is 8/20 = 2/5.
- `euler_seventeen_parameters` proves that *j* ≡ 10 mod 16 and *k* ≡ 0 mod 8 give the same reduced derivative multiplier and stretch, including at zero. `euler_seventeen_head_weights` replays 34 pentagonal indices (68 exponents) and checks closure and the full table of weights over 102. `euler_seventeen_pairs` gives 204 hits out of 816 per overlapping binary pair. `euler_seventeen_triples` gives (28, 23, 28, 23, 23, 28, 23, 28)/204. `euler_seventeen_aligned_quaternary` gives (29, 22, 22, 29)/102 on the four base-four clocks.
- `triangular_pentagonal_heads` proves closure and the two exact clock-zero weight tables from the triangular and Rogers–Fine pentagonal recurrences. `triangular_pentagonal_joint_pairs` pushes the two averaged clock-conditioned outer products to binary pair masses (2, 3, 1, 2)/8. `triangular_pentagonal_rectangle_discrepancy` checks all pairs of oriented grid intervals and exhibits the open unit square as a maximizer at 486/864 = 9/16.

The assignment of the finite laws to the infinite series uses the paper's gap weights, control of the approach to oriented endpoints and the joint phase equidistribution argument. The Lean statements about discrepancy are the finite open-deficit and closed-excess formulas. [Theta and joint residue laws](w1-qseries-automata-wildcard-astra.md) · [Euler residue law](w1-euler-automata-astra.md)

## Ternary ray cells and packets

- `pair_annihilator_cell_two` identifies the full integer kernel of the cell-2 pole vector as ℤ(1, 2). `pair_annihilator_cells_three_to_five` gives ℤ(3, 2) in cells 3, 4 and 5. `triple_cell_poles` derives the three values 2/35, 1/42 and 0 with breakpoints 60 and 84 before the end of the shell at 105.
- `cell_two_integral_packet` pairs the two same-row atoms into an integer at the entrance scale. `cell_two_integral_prefix` sums those packets through row *k* and preserves integrality at every greater shift.
- `ternary_ray_tail_bound` bounds the scaled tail by a strict upper bound of 3⁻ᵏ through the first omitted native index. `cell_two_ray_binary_digit_identity` proves that the *n*-th digit of *T*₁ and the (*n* + 1)-st digit of *T*₂ sum to one for *k* ≥ 1 and 2·3ᵏ < *n* ≤ 3ᵏ⁺¹. This theorem is about the infinite sums. The proof clears the prefix denominators, detects the last numerator as a unit modulo three, and bounds the two tails below the next floor boundary.
- `shifted_ray_atom_identity` gives the exact packet atoms of (2/3)(*T*₁ − 1/2). `shifted_ray_packet_zero` evaluates each scaled packet to 3⁻⁽ⁱ⁺¹⁾ and shows its floor is zero.
- `single_run_mass_extrema` proves the endpoint extrema over the entire real geometric shell. `single_run_dimension_theta` proves θ(Dim) = *p*·θ(dim) for the two dimension expressions with θ(*x*) = *x*/(1 − *x*).
- `first_pair_dimensions`, `second_pair_dimensions` and `triple_dimensions` evaluate the fixed-cell formula at its exact run endpoints. They yield (1/2, 3/4) for *T*₁ + 2*T*₂, (1/4, 1/2) for 3*T*₁ + 2*T*₂, and (7/10, 7/8) for *T*₂₀ + *T*₂₈ + *T*₃₅.

The link from the pole kernels to the Haar slice law, the identification of the dimension expressions with finite-state dimensions by GF-177, and the dimension of the J2 countermodel use paper proofs. [Cell law and fixed-cell evaluation](w1-joint-cell-packets-sol.md) · [Adjacent digits and J2](w1-joint-cell-packets-sonnet.md)

## Logarithm bands

- `twelve_node_dyadic_product` proves the rational product equals two. `twelve_node_log_identity` takes real logarithms and obtains the weighted identity for ln 2.
- `twelve_node_first_moments` proves the longest first moments sum to zero and evaluates the next Taylor band at 18573/32768. That band includes second Taylor terms at the longest nodes.
- `twelve_node_cancelled_band` proves that the rational reduced band sum is zero for 12*n* < *p* ≤ 24*n*. `twelve_node_prime_band_cancellation` lifts the cancellation to the full reduced denominator for every odd prime in that band.
- `twelve_node_short_band_tail` checks the minimal normalized cutoffs by rational powers and gives the geometric remainder majorant below 1/2. `twelve_node_short_band_positive` proves positivity of the real Taylor sum whenever each cutoff meets its minimum.
- `shallow_longest_tie_nonzero` rules out cancellation in every nonempty subset using only nodes of depth below eight. `twelve_node_zero_tie_depth_lower` derives the clearing slope bound 8/5 when a nonempty longest tie of length at least 1/5 cancels.
- `twelve_node_schedule_certificate` verifies the maximal nominal depth 192 and its endpoint coefficient −17/2. It certifies the slope-120 tail power and a positive leading coefficient across the tied nodes. `twelve_node_normalized_rates` computes the largest cutoff below the longest band (12) and the largest depth times cutoff (192) from the node tables. It normalizes them at slope 120 to obtain 1/10 and 3/5 and compares them to the earlier thresholds 3/20 and 5/8.

The asymptotic prime count, the local valuation subsequence for reduced binary depth, the Taylor remainder asymptotics and the identification of the normalized values with the rate and shifted-depth limsup use the Wave I paper argument. [Twelve-node identity and schedule optimality](w1-log-frontiers-rays-astra.md)

## Packed residues and signed algebra

- `packed_carry_decomposition` splits the integer Euclidean quotient into the packed raw quotient and the quotient of the residue plus the incoming carry. `packed_carry_threshold` characterizes exactly when the extra carry is positive.
- `discrete_boundary_flux` proves finite summation by parts with the final boundary term retained. `source_boundary_flux` builds the flux from signed source movements and applies the identity to a weighted profile with zero terminal flux.
- `source_disjoint_matching_bound` credits each matched replacement once against the separate-source budget. The arbitrary credit includes seven for the octal matching certificate.
- `divisor_count_second_difference` proves the valuation-zero delta identity. `divisor_difference_local_product` combines those identities across a finite prime set. `finite_euler_product_bound` bounds a finite product of nonnegative excess factors by the reciprocal of one minus their sum. `divisor_difference_binary_bound` evaluates the majorant and proves 200/(411*k*) < 1/2 for every positive *k*. `divisor_difference_finite_product_binary_bound` applies that budget to any finite product of local factors with nonnegative excesses summing to at most (9/4)(7/50).

The paper supplies 9/4 for the odd-mark excess, 7/50 for the reciprocal-square sum, and 1/3 for the support density. The passage to the infinite Euler product and the nonnormality conclusion also use the paper arguments. [Packed residues and flux](w1-lambert-residues-sol.md) · [Signed matching and divisor differences](w1-signed-octal-binary-astra.md)

## Private proof lemmas

- `add_den_depth_le` and `sum_den_depth_le` bound denominator depth under addition. `log_term_den` and `log_term_depth` recover the atom denominator and its depth at two. `factorial_cofactor_mul`, `factorial_clear_residue` and `factorial_cofactor_vanishes` compute the common-denominator cofactors, reduce the cleared sum and eliminate the terms below a multiple of *p*.
- `sharp_grid_word` identifies each sharp grid site with its word bin.
- `ternary_ray_atom_scale` scales an atom to its odd denominator. `ternary_prefix_numerator_eq` and `ternary_prefix_numerator_unit` form the common numerator and reduce it modulo three. `cell_two_adjacent_bits` proves the parity rule, `grid_floor_guard` protects each floor bin, and `cell_two_ray_bits_of_tail_bound` applies both rules to the ray prefixes. `ray_exponent_gap`, `ternary_atom_majorant` and `ternary_atom_summable` give the geometric comparison for the infinite tails.
- `log_node_ne_zero` verifies the twelve logarithm arguments are nonzero. `log_prefix_error` applies the real Taylor remainder estimate to each rational prefix.

## Verification receipt

Hail verification of the review repairs completed on 2026-12-02 at 23:22 UTC with Lean 4.36.0. The scratch directory used a copy of the Phase 38 build and dependency cache and was deleted after verification.

- `lake build` exited 0 with zero warnings and 8,868 jobs.
- `lake env lean Audit.lean` exited 0 with zero warnings. The project sweep checked 3,526 declarations. All 93 authored ArithmeticSynthesis declarations were covered, and all 107 explicit `#print axioms` entries produced output. The only axioms reported were `propext`, `Classical.choice` and `Quot.sound`.
- `lake env leanchecker NormalityChecker.ArithmeticSynthesis` exited 0. The original Wave II run also passed the repository's root-only replay, ``#eval replayFromImports `NormalityChecker`` via `lake env lean --stdin`. In that run the aggregate CLI prefix replay exited 1 with empty output.
- The local `python -B scripts/portal.py check` passed for 424 registered results and 300 Markdown files.
