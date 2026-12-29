import NormalityChecker.Phase98UpperTest
import NormalityChecker.Phase98HeadlineClosures
import NormalityChecker.Phase98QuadraticTrace

/-!
Standalone consumer for the Phase 98 headline statements. It adds no theorem and belongs to no
build unit. Run it from the repository root with

  lake env lean -DwarningAsError=true notes/phase98/UpperTest/OwnerReplay.lean

Each `#check` prints a statement as Lean elaborated it. Each `#print axioms` lists every axiom on
which the complete proof depends. Printing alone never fails, so the last section compares each
axiom list with the expected one. A missing name or an extra axiom makes the run exit nonzero.
The expected output and its reading are in `Replay.md`.
-/

/-! The caller's exact upper-test hypothesis, supplied by the new theorem. -/

example : ∀ (r q q' : ℚ), 0 < (r : ℝ) → (r : ℝ) < 1 →
    NormalityChecker.Phase94Fourier.bernoulliRateI (r : ℝ) < (q' : ℝ) → (q' : ℝ) < (q : ℝ) →
      NormalityChecker.Phase95Order.UpperTaperTestHypothesis (r : ℝ) (q : ℝ) (q' : ℝ) :=
  NormalityChecker.Phase98Upper.upperTaperTestHypothesis_rat

/-! Statements. -/

#check @NormalityChecker.Phase98Upper.upperTaperTestHypothesis_of_lt
#check @NormalityChecker.Phase98Upper.not_upperTaperTestHypothesis_of_one_le
#check @NormalityChecker.Phase98Headlines.ae_subexponential_orderFree_twoSided_trialIndex_law_uncond
#check @NormalityChecker.Phase98Headlines.ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond
#check @NormalityChecker.Phase98Headlines.ae_lebesgue_naturalOrder_twoSided_law
#check @NormalityChecker.Phase98Headlines.ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond
#check @NormalityChecker.Phase98Quadratic.quadratic_irrational_discrepancy
#check @NormalityChecker.Phase98Quadratic.sqrt_two_eventually

/-! Axioms. -/

#print axioms NormalityChecker.Phase98Upper.upperTaperTestHypothesis_of_lt
#print axioms NormalityChecker.Phase98Upper.not_upperTaperTestHypothesis_of_one_le
#print axioms NormalityChecker.Phase98Headlines.ae_subexponential_orderFree_twoSided_trialIndex_law_uncond
#print axioms NormalityChecker.Phase98Headlines.ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond
#print axioms NormalityChecker.Phase98Headlines.ae_lebesgue_naturalOrder_twoSided_law
#print axioms NormalityChecker.Phase98Headlines.ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond
#print axioms NormalityChecker.Phase98Quadratic.quadratic_irrational_discrepancy
#print axioms NormalityChecker.Phase98Quadratic.sqrt_two_eventually

/-! Guards. These print nothing when they pass. -/

/-- info: 'NormalityChecker.Phase98Upper.upperTaperTestHypothesis_of_lt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs (whitespace := lax) in
#print axioms NormalityChecker.Phase98Upper.upperTaperTestHypothesis_of_lt

/-- info: 'NormalityChecker.Phase98Upper.not_upperTaperTestHypothesis_of_one_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs (whitespace := lax) in
#print axioms NormalityChecker.Phase98Upper.not_upperTaperTestHypothesis_of_one_le

/-- info: 'NormalityChecker.Phase98Headlines.ae_subexponential_orderFree_twoSided_trialIndex_law_uncond' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs (whitespace := lax) in
#print axioms NormalityChecker.Phase98Headlines.ae_subexponential_orderFree_twoSided_trialIndex_law_uncond

/-- info: 'NormalityChecker.Phase98Headlines.ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs (whitespace := lax) in
#print axioms NormalityChecker.Phase98Headlines.ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond

/-- info: 'NormalityChecker.Phase98Headlines.ae_lebesgue_naturalOrder_twoSided_law' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs (whitespace := lax) in
#print axioms NormalityChecker.Phase98Headlines.ae_lebesgue_naturalOrder_twoSided_law

/-- info: 'NormalityChecker.Phase98Headlines.ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs (whitespace := lax) in
#print axioms NormalityChecker.Phase98Headlines.ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond

/-- info: 'NormalityChecker.Phase98Quadratic.quadratic_irrational_discrepancy' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs (whitespace := lax) in
#print axioms NormalityChecker.Phase98Quadratic.quadratic_irrational_discrepancy

/-- info: 'NormalityChecker.Phase98Quadratic.sqrt_two_eventually' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs (whitespace := lax) in
#print axioms NormalityChecker.Phase98Quadratic.sqrt_two_eventually
