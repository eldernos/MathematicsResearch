import NormalityChecker.ArithmeticOptimization
import Lean.Util.CollectAxioms

-- Logarithm products, moments, and rates
#print axioms NormalityChecker.ArithmeticOptimization.log_twenty_four_product
#print axioms NormalityChecker.ArithmeticOptimization.log_height_342_product
#print axioms NormalityChecker.ArithmeticOptimization.log_height_264_product
#print axioms NormalityChecker.ArithmeticOptimization.log_crossing_product
#print axioms NormalityChecker.ArithmeticOptimization.log_twenty_four_top_moment
#print axioms NormalityChecker.ArithmeticOptimization.log_height_342_top_moment
#print axioms NormalityChecker.ArithmeticOptimization.log_height_264_top_moment
#print axioms NormalityChecker.ArithmeticOptimization.log_crossing_top_moments
#print axioms NormalityChecker.ArithmeticOptimization.log_crossing_schedule_certificate
#print axioms NormalityChecker.ArithmeticOptimization.gaussian_arctan_product
#print axioms NormalityChecker.ArithmeticOptimization.arctan_half_addition
#print axioms NormalityChecker.ArithmeticOptimization.log_two_rational_upper
#print axioms NormalityChecker.ArithmeticOptimization.log_twenty_four_rate
#print axioms NormalityChecker.ArithmeticOptimization.log_crossing_rate

-- Clearing-budget dual certificate
#print axioms NormalityChecker.ArithmeticOptimization.band191_alphabet_card
#print axioms NormalityChecker.ArithmeticOptimization.band191_alphabet_mem
#print axioms NormalityChecker.ArithmeticOptimization.band191_precision_iff
#print axioms NormalityChecker.ArithmeticOptimization.band191_dual_annihilates
#print axioms NormalityChecker.ArithmeticOptimization.band191_dual_normalized
#print axioms NormalityChecker.ArithmeticOptimization.band191_infeasible

-- Adelic masking and rational exclusion
#print axioms NormalityChecker.ArithmeticOptimization.adelic_masking
#print axioms NormalityChecker.ArithmeticOptimization.adelic_masking_unique
#print axioms NormalityChecker.ArithmeticOptimization.adelic_masking_tail
#print axioms NormalityChecker.ArithmeticOptimization.same_side_floor_disagreement
#print axioms NormalityChecker.ArithmeticOptimization.same_side_floor_disagreement_iff
#print axioms NormalityChecker.ArithmeticOptimization.straddling_floor_disagreement
#print axioms NormalityChecker.ArithmeticOptimization.straddling_floor_agreement_iff
#print axioms NormalityChecker.ArithmeticOptimization.adelic_split
#print axioms NormalityChecker.ArithmeticOptimization.adelic_split_floor
#print axioms NormalityChecker.ArithmeticOptimization.rational_lcm_gap
#print axioms NormalityChecker.ArithmeticOptimization.two_approximant_lcm_bound
#print axioms NormalityChecker.ArithmeticOptimization.lcm_exclusion_threshold

-- Full-head valuations and kernel cancellation
#print axioms NormalityChecker.ArithmeticOptimization.binary_full_head_zero_valuation
#print axioms NormalityChecker.ArithmeticOptimization.ternary_full_head_zero_valuation
#print axioms NormalityChecker.ArithmeticOptimization.kernel_coset_sum_zero

-- Dyadic groups and unit lifting
#print axioms NormalityChecker.ArithmeticOptimization.group91_denominator_drop
#print axioms NormalityChecker.ArithmeticOptimization.group171_denominator_drop
#print axioms NormalityChecker.ArithmeticOptimization.group715_denominator_drop
#print axioms NormalityChecker.ArithmeticOptimization.two_term_dyadic_criterion
#print axioms NormalityChecker.ArithmeticOptimization.fifteen_not_dvd_two_pow_add_one
#print axioms NormalityChecker.ArithmeticOptimization.seven_mod_eight_prime_not_dvd_two_pow_add_one
#print axioms NormalityChecker.ArithmeticOptimization.twice_factorization_le
#print axioms NormalityChecker.ArithmeticOptimization.low_order_polylog_no_pole
#print axioms NormalityChecker.ArithmeticOptimization.unit_order_prime_lift
#print axioms NormalityChecker.ArithmeticOptimization.unit_bank_generation

-- Stern recurrences and residue laws
#print axioms NormalityChecker.ArithmeticOptimization.stern_even
#print axioms NormalityChecker.ArithmeticOptimization.stern_odd
#print axioms NormalityChecker.ArithmeticOptimization.stern_sum_even
#print axioms NormalityChecker.ArithmeticOptimization.stern_sum_odd
#print axioms NormalityChecker.ArithmeticOptimization.stern_sum_mod_four_ne_three
#print axioms NormalityChecker.ArithmeticOptimization.stern_sum_mod_two
#print axioms NormalityChecker.ArithmeticOptimization.stern_sum_mod_three

-- Primitive-root reciprocity barrier
#print axioms NormalityChecker.ArithmeticOptimization.primitive_root_odd_base_mod_four
#print axioms NormalityChecker.ArithmeticOptimization.primitive_root_four_not_dvd_base
#print axioms NormalityChecker.ArithmeticOptimization.primitive_root_even_base_order_le_two

-- Finite Jacobi clock
#print axioms NormalityChecker.ArithmeticOptimization.theta_seven_order_two_exclusion
#print axioms NormalityChecker.ArithmeticOptimization.theta_seven_forcing_period
#print axioms NormalityChecker.ArithmeticOptimization.theta_seven_head_cycle

-- Carry and flux
#print axioms NormalityChecker.ArithmeticOptimization.mark_one_clamp_exact
#print axioms NormalityChecker.ArithmeticOptimization.mark_one_clamp_dyadic
#print axioms NormalityChecker.ArithmeticOptimization.octal_cyclic_carry
#print axioms NormalityChecker.ArithmeticOptimization.quaternary_cyclic_carry
#print axioms NormalityChecker.ArithmeticOptimization.carry_saving_ge_modulus
#print axioms NormalityChecker.ArithmeticOptimization.block_count_boundary_flux
#print axioms NormalityChecker.ArithmeticOptimization.block_flux_power_bound

open Lean Elab Command

-- Check the allowlist mechanically, including equation theorems and definitions.
run_cmd do
  let permitted : List Name := [`propext, `Classical.choice, `Quot.sound]
  let env ← getEnv
  let mut count : Nat := 0
  for (name, info) in env.constants.toList do
    if isPrivateName name || name.isInternal then continue
    let some idx := env.getModuleIdxFor? name | continue
    if env.header.moduleNames[idx.toNat]! != `NormalityChecker.ArithmeticOptimization then continue
    match info with
    | .thmInfo _ | .defnInfo _ =>
      let axioms ← collectAxioms name
      let unexpected := axioms.filter fun a => !permitted.contains a
      unless unexpected.isEmpty do
        throwError "{name} depends on unexpected axioms {unexpected}"
      count := count + 1
    | _ => pure ()
  logInfo m!"Audited {count} public declarations from ArithmeticOptimization."
