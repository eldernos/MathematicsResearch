# Phase 43 Lean theorem map

Cross-provider AI review is not independent human peer review. The table covers all 67 authored public theorems in the namespace `NormalityChecker.IntrinsicDiscovery` and follows the result assignments in the [Wave III registry blueprint](w3-synthesis-registry-blueprint-gemini.md). The links go to the statements after repair `a2922d0`.

The `Kernel-verified` label applies to each formal statement with its stated hypotheses. R7 recorded a Hail build, axiom audit and kernel replay at `31a4f27`. A Hail rerun at the repaired source from `1b58ada` passed the targeted build, audit and kernel replay. The current [audit list](../../Audit.lean#L4) has 82 declarations from this module, comprising 67 authored theorems and 15 Lean-generated equations or `brecOn` declarations. The repaired Hail audit counted 3,725 public declarations across the repository and 2,974 indexed theorems after regeneration. The integration receipt belongs in `notes/phase43/verification.md`. [R7 Hail receipts and findings](r7-review-lean-engine-sonnet.md)

## Authored public theorems

| Lean declaration and line | Source | Registry | Evidence and scope |
| --- | --- | --- | --- |
| [`prefix_numerator` · L50](../../NormalityChecker/IntrinsicDiscovery.lean#L50) | [W2 §§2–5](w1-wildcard-sonnet.md) | GF-297 | Kernel-verified. Integer numerator identity. |
| [`prefix_counter` · L89](../../NormalityChecker/IntrinsicDiscovery.lean#L89) | [W2 §§2–5](w1-wildcard-sonnet.md) | GF-297 | Kernel-verified. Counter congruence across levels. |
| [`prefix_last_digit` · L100](../../NormalityChecker/IntrinsicDiscovery.lean#L100) | [W2 §§2–5](w1-wildcard-sonnet.md) | GF-297 | Kernel-verified. Terminal residue specialization. |
| [`prefix_floor_of_tail` · L108](../../NormalityChecker/IntrinsicDiscovery.lean#L108) | [W2 §§2–5](w1-wildcard-sonnet.md) | GF-297 | Kernel-verified. Floor transfer with a bounded tail. |
| [`carry_free_tail` · L118](../../NormalityChecker/IntrinsicDiscovery.lean#L118) | [W2 §§2–5](w1-wildcard-sonnet.md) | GF-297 | Kernel-verified. Carry-free bound for the later blocks. |
| [`first_block_carry_free` · L127](../../NormalityChecker/IntrinsicDiscovery.lean#L127) | [W2 §§2–5](w1-wildcard-sonnet.md) | GF-297 | Kernel-verified. Carry-free initial block. |
| [`carry_balance` · L133](../../NormalityChecker/IntrinsicDiscovery.lean#L133) | [W2 §§2–5](w1-wildcard-sonnet.md) | GF-297 | Kernel-verified. Weighted digit and carry identity. |
| [`fermat_reciprocal_finite` · L171](../../NormalityChecker/IntrinsicDiscovery.lean#L171) | [W2 §§5–7](w1-wildcard-sonnet.md) | GF-298 | Kernel-verified. Finite reciprocal telescoping. |
| [`rearranged_shell_bounds` · L205](../../NormalityChecker/IntrinsicDiscovery.lean#L205) | [W1 §§1–4](w1-wildcard-sol.md) | GF-296 | Kernel-verified. Shell inclusion. |
| [`rearranged_shell_spacing` · L216](../../NormalityChecker/IntrinsicDiscovery.lean#L216) | [W1 §§1–4](w1-wildcard-sol.md) | GF-296 | Kernel-verified. Bookkeeping (unfolded spacing formula). |
| [`shell_coefficient_multiset` · L223](../../NormalityChecker/IntrinsicDiscovery.lean#L223) | [W1 §§1–4](w1-wildcard-sol.md) | GF-296 | Kernel-verified. Strict ordering, shell inclusion, cardinality, coefficient agreement and signed displacement. |
| [`rearranged_shell_coverage_witness` · L281](../../NormalityChecker/IntrinsicDiscovery.lean#L281) | [W1 §§1–4](w1-wildcard-sol.md) | GF-296 | Kernel-verified. Finite witness for altered coverage. |
| [`lacunary_coefficient_bound` · L288](../../NormalityChecker/IntrinsicDiscovery.lean#L288) | [W1 §§1–4](w1-wildcard-sol.md) | GF-296 | Kernel-verified. Bound on representation multiplicities. |
| [`circular_arc_gap` · L304](../../NormalityChecker/IntrinsicDiscovery.lean#L304) | [W1 §§1–4](w1-wildcard-sol.md) | GF-296 | Kernel-verified. Rational arc gap. |
| [`numerator_rescale` · L317](../../NormalityChecker/IntrinsicDiscovery.lean#L317) | [A/C §1](w1-intrinsic-transfer-sol.md) | GF-283 | Kernel-verified. Rescaling on a common denominator. |
| [`numerator_update_mod` · L329](../../NormalityChecker/IntrinsicDiscovery.lean#L329) | [A/C §1](w1-intrinsic-transfer-sol.md) | GF-283 | Kernel-verified. Cutoff update modulo a test modulus. |
| [`numerator_floor_residue` · L343](../../NormalityChecker/IntrinsicDiscovery.lean#L343) | [A/C §1](w1-intrinsic-transfer-sol.md) | GF-283 | Kernel-verified. Absolute modular floor extraction. |
| [`rational_grid_spacing` · L358](../../NormalityChecker/IntrinsicDiscovery.lean#L358) | [A/C §4](w1-intrinsic-transfer-sol.md) | GF-284 | Kernel-verified. Spacing on the rational grid. |
| [`post_clearing_word_distinct` · L378](../../NormalityChecker/IntrinsicDiscovery.lean#L378) | [A/C §4](w1-intrinsic-transfer-sol.md) | GF-284 | Kernel-verified. Word separation under the stated spacing and error hypotheses. |
| [`shifted_legendre_binary` · L398](../../NormalityChecker/IntrinsicDiscovery.lean#L398) | [A/C §4](w1-intrinsic-transfer-sol.md) | GF-284 | Kernel-verified. Binary Legendre congruence. |
| [`bc24_coefficient_odd` · L421](../../NormalityChecker/IntrinsicDiscovery.lean#L421) | [A/C §4](w1-intrinsic-transfer-sol.md) | GF-284 | Kernel-verified. Oddness of the binary BC-24 coefficient. |
| [`binary_active_head_unit` · L450](../../NormalityChecker/IntrinsicDiscovery.lean#L450) | [B · B1.1](w1-rays-remainders-gemini.md) | GF-285 | Kernel-verified. Nondivisibility at 3. |
| [`ternary_active_head_unit` · L464](../../NormalityChecker/IntrinsicDiscovery.lean#L464) | [B · B1.1](w1-rays-remainders-gemini.md) | GF-285 | Kernel-verified. Nondivisibility at 5. |
| [`mersenne_synchronization_compatible` · L480](../../NormalityChecker/IntrinsicDiscovery.lean#L480) | [B · B2.2 and B3.1](w1-rays-remainders-gemini.md) | GF-286 | Kernel-verified. Pairwise consistency of the simultaneous congruences. |
| [`ternary_four_ray_pole_cancellation` · L500](../../NormalityChecker/IntrinsicDiscovery.lean#L500) | [B · B2.2 and B3.1](w1-rays-remainders-gemini.md) | GF-286 | Kernel-verified. Native ternary pole cancellation. |
| [`ternary_four_ray_short_window` · L509](../../NormalityChecker/IntrinsicDiscovery.lean#L509) | [B · B2.2 and B3.1](w1-rays-remainders-gemini.md) | GF-286 | Kernel-verified. Native ternary short-window inequality. |
| [`partition_packet_atoms` · L533](../../NormalityChecker/IntrinsicDiscovery.lean#L533) | [D §5](w1-partitions-sol.md) | GF-288 | Kernel-verified. 29-atom certificate. |
| [`partition_packet_reduced_depth` · L539](../../NormalityChecker/IntrinsicDiscovery.lean#L539) | [D §5](w1-partitions-sol.md) | GF-288 | Kernel-verified. Exact reduced depth of the packet. |
| [`partition_packet_drop` · L543](../../NormalityChecker/IntrinsicDiscovery.lean#L543) | [D §5](w1-partitions-sol.md) | GF-288 | Kernel-verified. Exact drop of 20. |
| [`cap_record_spacing` · L549](../../NormalityChecker/IntrinsicDiscovery.lean#L549) | [D §4](w1-partitions-sol.md) | GF-287 | Kernel-verified. Record spacing under the overlap cap. |
| [`cap_step_telescoping` · L564](../../NormalityChecker/IntrinsicDiscovery.lean#L564) | [D §4](w1-partitions-sol.md) | GF-287 | Kernel-verified. Telescoping a one-step growth inequality. |
| [`cap_exponent_threshold` · L574](../../NormalityChecker/IntrinsicDiscovery.lean#L574) | [D §4](w1-partitions-sol.md) | GF-287 | Kernel-verified. Algebraic exponent threshold. |
| [`euler_zero_row` · L584](../../NormalityChecker/IntrinsicDiscovery.lean#L584) | [E · E3 and E4](w1-automata-discrepancy-gemini.md) | GF-290 | Kernel-verified. Polynomial zero-row criterion under the closed-cycle hypotheses. |
| [`five_order_two_excluded` · L600](../../NormalityChecker/IntrinsicDiscovery.lean#L600) | [E · E3 and E4](w1-automata-discrepancy-gemini.md) | GF-290 | Kernel-verified. Deficit from positive zero-row weight. |
| [`euler_five_order_two_excluded` · L616](../../NormalityChecker/IntrinsicDiscovery.lean#L616) | [E · E3 and E4](w1-automata-discrepancy-gemini.md) | GF-290 | Kernel-verified. Wrapper of the previous deficit lemma (R7 L-m5). |
| [`theta_factorization` · L627](../../NormalityChecker/IntrinsicDiscovery.lean#L627) | [E · E3 and E4](w1-automata-discrepancy-gemini.md) | GF-290 | Kernel-verified. Integer product and primality of the three factors after R7 repair. |
| [`theta_multiplicative_order` · L640](../../NormalityChecker/IntrinsicDiscovery.lean#L640) | [E · E3 and E4](w1-automata-discrepancy-gemini.md) | GF-290 | Kernel-verified. Exact multiplicative order. |
| [`theta_half_period_power` · L657](../../NormalityChecker/IntrinsicDiscovery.lean#L657) | [E · E3 and E4](w1-automata-discrepancy-gemini.md) | GF-290 | Kernel-verified. Exact modular half-period power. |
| [`gould_even_step` · L668](../../NormalityChecker/IntrinsicDiscovery.lean#L668) | [F · F5.2](w1-automata-discrepancy-gemini.md) | GF-293 | Kernel-verified. Even-step matrix recurrence. |
| [`gould_odd_step` · L675](../../NormalityChecker/IntrinsicDiscovery.lean#L675) | [F · F5.2](w1-automata-discrepancy-gemini.md) | GF-293 | Kernel-verified. Odd-step matrix recurrence. |
| [`gould_commutator` · L682](../../NormalityChecker/IntrinsicDiscovery.lean#L682) | [F · F5.2](w1-automata-discrepancy-gemini.md) | GF-293 | Kernel-verified. Field commutator away from characteristics 2 and 3. |
| [`gould_height_is_prefix_sum` · L713](../../NormalityChecker/IntrinsicDiscovery.lean#L713) | [F · F5.2](w1-automata-discrepancy-gemini.md) | GF-293 | Kernel-verified. Height identity for partial sums. |
| [`gould_valuation` · L735](../../NormalityChecker/IntrinsicDiscovery.lean#L735) | [F · F5.2](w1-automata-discrepancy-gemini.md) | GF-293 | Kernel-verified. Exact 2-adic valuation formula. |
| [`clock_eisenstein` · L765](../../NormalityChecker/IntrinsicDiscovery.lean#L765) | [E · E2.2](w1-automata-discrepancy-gemini.md) | GF-289 | Kernel-verified. Irreducibility ingredient. |
| [`clock_root_minpoly` · L789](../../NormalityChecker/IntrinsicDiscovery.lean#L789) | [E · E2.2](w1-automata-discrepancy-gemini.md) | GF-289 | Kernel-verified. Minimal polynomial of the pure radical. |
| [`clock_frequency_minpoly` · L797](../../NormalityChecker/IntrinsicDiscovery.lean#L797) | [E · E2.2](w1-automata-discrepancy-gemini.md) | GF-289 | Kernel-verified. Minimal polynomial of its affine frequency. |
| [`octal_cost_residue` · L879](../../NormalityChecker/IntrinsicDiscovery.lean#L879) | [G/H/J §6](w1-lambert-frontiers-sol.md) | GF-295 | Kernel-verified. Bookkeeping (residue-cost unfolding). |
| [`octal_cost_optimal` · L896](../../NormalityChecker/IntrinsicDiscovery.lean#L896) | [G/H/J §6](w1-lambert-frontiers-sol.md) | GF-295 | Kernel-verified. Optimal signed cost. |
| [`octal_append_zero` · L947](../../NormalityChecker/IntrinsicDiscovery.lean#L947) | [G/H/J §6](w1-lambert-frontiers-sol.md) | GF-295 | Kernel-verified. Zero-source append identity. |
| [`octal_append_four` · L960](../../NormalityChecker/IntrinsicDiscovery.lean#L960) | [G/H/J §6](w1-lambert-frontiers-sol.md) | GF-295 | Kernel-verified. Four-source append identity. |
| [`octal_subset_cost_state` · L983](../../NormalityChecker/IntrinsicDiscovery.lean#L983) | [G/H/J §6](w1-lambert-frontiers-sol.md) | GF-295 | Kernel-verified. Exact costs for both subset states. |
| [`octal_packet_saving` · L1005](../../NormalityChecker/IntrinsicDiscovery.lean#L1005) | [G/H/J §6](w1-lambert-frontiers-sol.md) | GF-295 | Kernel-verified. Exact cost plus saving identity after R7 L-m5. |
| [`octal_full_packet_saves_seven` · L1020](../../NormalityChecker/IntrinsicDiscovery.lean#L1020) | [G/H/J §6](w1-lambert-frontiers-sol.md) | GF-295 | Kernel-verified. Exact full-packet saving for each length. |
| [`rudin_shapiro_constant_run_carry` · L1036](../../NormalityChecker/IntrinsicDiscovery.lean#L1036) | [F · F2.2](w1-automata-discrepancy-gemini.md) | GF-292 | Kernel-verified. Necessary carry in a constant run. |
| [`rudin_shapiro_forbidden_scaled_runs` · L1072](../../NormalityChecker/IntrinsicDiscovery.lean#L1072) | [F · F2.2](w1-automata-discrepancy-gemini.md) | GF-292 | Kernel-verified. Run exclusion with the stated hypotheses. |
| [`collision_slice_bound` · L1097](../../NormalityChecker/IntrinsicDiscovery.lean#L1097) | [G/H/J §3](w1-lambert-frontiers-sol.md) | GF-294 | Kernel-verified. Collision-probability bound for finitely many slices. |
| [`nonbinary_zero_bias` · L1143](../../NormalityChecker/IntrinsicDiscovery.lean#L1143) | [W2 §§5–7](w1-wildcard-sonnet.md) | GF-298 | Kernel-verified. Nonbinary zero-frequency inequality as stated. |
| [`binary_higher_clock_one_bias` · L1166](../../NormalityChecker/IntrinsicDiscovery.lean#L1166) | [W2 §§5–7](w1-wildcard-sonnet.md) | GF-298 | Kernel-verified. Higher-clock inequality; the closed comparison with 1/2 is bookkeeping. |
| [`binary_trailing_eight` · L1183](../../NormalityChecker/IntrinsicDiscovery.lean#L1183) | [W2 §§5–7](w1-wildcard-sonnet.md) | GF-298 | Kernel-verified. Eight exact trailing valuations. |
| [`binary_increment_frequency_enclosure` · L1200](../../NormalityChecker/IntrinsicDiscovery.lean#L1200) | [W2 §§5–7](w1-wildcard-sonnet.md) | GF-298 | Kernel-verified. Finite rational expression under the run hypothesis `hrun`. |
| [`binary_active_prefix_zero_valuation` · L1241](../../NormalityChecker/IntrinsicDiscovery.lean#L1241) | [B · B1.1](w1-rays-remainders-gemini.md) | GF-285 | Kernel-verified. Nondivisibility and valuation zero at 3 after R7 repair. |
| [`ternary_active_prefix_zero_valuation` · L1256](../../NormalityChecker/IntrinsicDiscovery.lean#L1256) | [B · B1.1](w1-rays-remainders-gemini.md) | GF-285 | Kernel-verified. Nondivisibility and valuation zero at 5 after R7 repair. |
| [`shell_second_order_numerators` · L1278](../../NormalityChecker/IntrinsicDiscovery.lean#L1278) | [W1 §§1–4](w1-wildcard-sol.md) | GF-296 | Kernel-verified. Bookkeeping (two algebraic identities). |
| [`increment_prefix_recursion` · L1283](../../NormalityChecker/IntrinsicDiscovery.lean#L1283) | [W2 §§2–5](w1-wildcard-sonnet.md) | GF-297 | Kernel-verified. Bookkeeping (also covered by the generated equation). |
| [`binary_fermat_complement_finite` · L1290](../../NormalityChecker/IntrinsicDiscovery.lean#L1290) | [W2 §§5–7](w1-wildcard-sonnet.md) | GF-298 | Kernel-verified. Finite binary complement identity. |
| [`octal_digit_certificate` · L1314](../../NormalityChecker/IntrinsicDiscovery.lean#L1314) | [G/H/J §6](w1-lambert-frontiers-sol.md) | GF-295 | Kernel-verified. Finite digit-cost certificate. |
| [`theta_half_period_drift` · L1336](../../NormalityChecker/IntrinsicDiscovery.lean#L1336) | [E · E3 and E4](w1-automata-discrepancy-gemini.md) | GF-290 | Kernel-verified. Zero drift over the specified half period. |

## Evidence outside the formal statements

- R7 L-m2. `binary_increment_frequency_enclosure` gives the rational enclosure [133/256, 69/128] for the defined expression under `hrun`. The paper's uniform run-length bound, its passage to the infinite series and the identification of that series with the actual limiting frequency make the unconditional digit-frequency result a **Lean-supported paper proof**. The narrower numerical enclosure is a **Finite certificate**. [Frequency proof](w1-wildcard-sonnet.md)
- R7 L-m3. The repair adds primality to `theta_factorization`. The product, the order and the half-period power and drift are kernel-verified arithmetic. The order-preserving reductions, the limiting two-bit law and the exact order-two conclusion use a **Paper proof**. The counts of 2,668,050 for each two-bit word and the bounded denominator sweeps are **Finite certificates**. [Wave I theta theorem](w1-automata-discrepancy-gemini.md) · [Wave III order-three exclusion](w3-cross-track-exploitation-sol.md)
- R7 L-m4. The bookkeeping entries count as public declarations. The recurrence already has a generated equation, and the two shell numerator identities supply algebra used in the asymptotics. The coefficient rearrangement in repair `a2922d0` answers R7 L-M2 with strict order on the relevant indices, membership in the same shell, preserved cardinality and coefficients, and the signed displacement. The asymptotic coefficients −4 and −2 in GF-296 and BA-142 follow by **Paper proof** from the separate coverage analysis. [Shell proof](w1-wildcard-sol.md)
- The ray distribution and quotient tiling laws, global partition deadlines, mixed-clock transfer, and the Lambert limiting carry and discrepancy arguments use written proofs. The module supplies the ingredients named in the table. GF-282, GF-291 and GF-299 have no authored theorem in this module. [Registry blueprint](w3-synthesis-registry-blueprint-gemini.md) · [Quotient proof](w3-cross-track-exploitation-sol.md)
- R7 L-M1 assigns the generated theorem-index refresh to the release gate. The 67 authored names and 82 audit entries can be counted from the committed source independently of that refresh. [Audit entry list](../../Audit.lean)
