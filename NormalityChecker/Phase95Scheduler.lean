module

public import NormalityChecker.Phase95OrderIndex
public import Mathlib.Data.Finsupp.Basic
public import Mathlib.Data.Finsupp.SMul

/-!
# Phase 95 Package H — Constructive Permutation Scheduler, Zeroth-Sample Concentration Transfer & Laurent Support (`Phase95Scheduler`)

Kernel-verified formalization of Priorities 2 and 3 of Phase 95 Package H
(`notes/phase95/Order/README.md` Packages B1–B2 and `notes/phase95/Hidden/README.md` Package C1):

1. **Executable constructive request-and-filler permutation scheduler (Package B2 interface items 1–2)**:
   - Computable (non-`Classical.choice`) least-unused-base selector `leastUnusedBase S`, single-step
     emitter `schedStep q j S`, prefix list `schedPrefix q j`, cumulative set `schedSet q j`,
     1-based output stream `schedOutput q j`, and filler counter `fillerCount q j`.
   - Complete structural guarantees for **every** optional request stream `q : ℕ → Option ℕ`:
     no duplicate outputs / injectivity on `j ≥ 1` (`schedOutput_injective`), exact fresh vs.
     collision/reused-target branch dichotomy (`schedOutput_fresh_and_reused_branches`), inductive
     filler interval coverage `Icc 2 (fillerCount q j + 1) ⊆ schedSet q j` (`filler_coverage_icc`),
     surjectivity onto `{b : ℕ | 2 ≤ b}` whenever fillers are unbounded
     (`surjective_schedOutput_of_unbounded_fillers`), linear inverse bound `pos ≤ 2 (b - 1)` when
     odd slots are blank (`odd_blank_fillerCount_and_inverse_bound`), general cap preservation for
     `g(j) ≥ j + 1` (`schedOutput_le_cap`), and pigeonhole necessity `g(j) ≥ j + 1` / `C ≥ 2` for
     every injective base list (`cap_feasibility_lower_bound`).

2. **B2 single-stream & multi-stream polynomial-cap (`b_j ≤ 2 j^d`) schedulers, necessary cost &
   reused-target collision controls (Package B2 interface item 3 & B2 main text)**:
   - Executable integer ceiling `d`-th root `intCeilRoot d t` (`R_d(t)`), single-stream even
     deadlines `singleDeadlines d targets N` with exact unrolled formula `singleDeadlines_eq_sup`
     and running-maximum bound `singleDeadlines_le_running_max`.
   - Total bounded-lookahead (`N ≤ j / 2`) executable permutation `singlePolySched d targets`:
     injective, surjective onto `b ≥ 2`, linear inverse `pos ≤ 2 (b - 1)`, polynomial cap
     `singlePolySched d targets j ≤ 2 * j ^ d`, and deadline compliance (`targets N` emitted by
     `m_N`) on **arbitrary** target streams `targets N ≥ 2` (`singlePolySched_master`), cleanly
     separated from the discrepancy-failure transfer theorem `trialIndex_singlePolySched_le_deadline`
     (which requires `ε < D N (targets N)` only at the tested length `N`).
   - Multi-stream 2-adic progression deadlines `multiDeadlines d k targets` on disjoint even slots
     `P_k = {2^k (2 h + 1)}` and simultaneous multi-tolerance permutation `multiPolySched d streams`
     (`multiPolySched_master`), plus necessary-cost inequalities `F ≤ L J` and `J ≤ π(F)`
     (`necessary_cost_comparison`) and the concrete reused-target trace `[17, 17]` at `d = 2`
     (`reused_target_17_17_d2_control`).

3. **B1 concentrated-block to strict star-discrepancy transfer including the zeroth sample `x`
   (Package B1 & interface item 4)**:
   - `starDiscrepancy_ge_of_concentrated_tail` and `starDiscrepancy_ge_of_stage_concentration`:
     if `shift b x i < 1 / j` for positive times `1 ≤ i < L` (`1 ≤ N ≤ L`, `2 ≤ j`), with the
     zeroth observation `shift b x 0 = {x}` **unrestricted**, then
     `1 - 1 / N - 1 / j ≤ starDiscrepancy b x N ≤ radixDiscrepancy b x N`.
   - Exact cleared-denominator integer criterion `a * N * j < c * (j * (N - 1) - N)` for strict
     star failure at rational tolerance `a / c` (`rat_tol_lt_concentration_bound_iff`,
     `strict_star_failure_and_trialIndex_of_stage_concentration`), B1's two-slot-per-stage
     permutation `b1StageSched` achieving trial index `≤ 2 j - 3` (`b1StageSched_master`), and
     sharp negative controls at `x = 19 / 24, b = 9, N = 4` (`D_4^⋆ = 5 / 8 < 3 / 4`, refuting
     omission of the zeroth-sample `1 / N` charge) and `x = 1 / 4, b = 3, N = 2` (equality passes).

4. **Priority 3 — Package C1 exact Laurent-support equivalence, minimal exclusions & joint-normality
   bridge (`notes/phase95/Hidden/README.md`)**:
   - Integer (`Finsupp ℤ ℤ`) and rational (`Finsupp ℤ ℚ` / `Finset ℤ`) Laurent-support equivalences
     (`laurent_support_equiv_int`, `laurent_support_equiv_rat`), non-affineness for `|T| ≥ 2`
     (`laurentSumVecℚ_not_affine_of_two_le_card`), simplicial downward-closed families and minimal
     exclusions antichain reconstruction (`minimalExclusions_spec`,
     `ineligible_iff_hits_prescribed_laurent_spaces`), concrete `V = {1, 2, 3}` triple and
     `V = {-2, -1, 1, 2, 3}` union-vs-joint-span controls (`c1_triple_1_2_3_control`,
     `c1_five_exponent_overlap_span_contrast`), and the real `zpow`-tuple `JointUniform b`
     obstruction bridge + zero/duplicate-exponent controls (`not_jointUniform_zpow_of_excluded_subset`,
     `not_jointUniform_zpow_of_zero_exp`, `not_jointUniform_zpow_of_duplicate_exp`), cleanly
     separated from the GF-676 real-existence construction.
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset
open scoped Topology
open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier

namespace NormalityChecker.Phase95Order

/-! ## 1. Executable Request-and-Filler Permutation Scheduler -/

theorem sdiff_icc_nonempty (S : Finset ℕ) :
    ((Icc 2 (S.card + 2)) \ S).Nonempty := by
  by_contra hnot
  rw [not_nonempty_iff_eq_empty, sdiff_eq_empty_iff_subset] at hnot
  have hcard := card_le_card hnot
  rw [Nat.card_Icc] at hcard
  omega

/-- Executable selector returning the least integer base `b ≥ 2` not yet in `S`. -/
def leastUnusedBase (S : Finset ℕ) : ℕ :=
  ((Icc 2 (S.card + 2)) \ S).min' (sdiff_icc_nonempty S)

theorem leastUnusedBase_spec (S : Finset ℕ) :
    2 ≤ leastUnusedBase S ∧
    leastUnusedBase S ≤ S.card + 2 ∧
    leastUnusedBase S ∉ S ∧
    ∀ b : ℕ, 2 ≤ b → b < leastUnusedBase S → b ∈ S := by
  have hmem := min'_mem ((Icc 2 (S.card + 2)) \ S) (sdiff_icc_nonempty S)
  obtain ⟨hicc, hnotS⟩ := mem_sdiff.mp hmem
  obtain ⟨h2, hhi⟩ := mem_Icc.mp hicc
  refine ⟨h2, hhi, hnotS, fun b hb2 hlt => ?_⟩
  by_contra hb_not
  have hb_cand : b ∈ (Icc 2 (S.card + 2)) \ S :=
    mem_sdiff.mpr ⟨mem_Icc.mpr ⟨hb2, hlt.le.trans hhi⟩, hb_not⟩
  exact not_le_of_gt hlt (min'_le _ b hb_cand)

/-- One step of the constructive permutation scheduler at 1-based slot `j`: emits `t` if
`q j = some t` with `2 ≤ t` and `t ∉ S`, otherwise emits `leastUnusedBase S`. -/
def schedStep (q : ℕ → Option ℕ) (j : ℕ) (S : Finset ℕ) : ℕ :=
  match q j with
  | some t => if 2 ≤ t ∧ t ∉ S then t else leastUnusedBase S
  | none => leastUnusedBase S

/-- Executable prefix list `[b_1, ..., b_j]` emitted through slot `j`. -/
def schedPrefix (q : ℕ → Option ℕ) : ℕ → List ℕ
  | 0 => []
  | j + 1 =>
      let pre := schedPrefix q j
      pre ++ [schedStep q (j + 1) pre.toFinset]

/-- Finite set `S_j = {b_1, ..., b_j}` of bases emitted through slot `j` (`S_0 = ∅`). -/
def schedSet (q : ℕ → Option ℕ) (j : ℕ) : Finset ℕ :=
  (schedPrefix q j).toFinset

/-- 1-based output base `b_j` emitted at slot `j ≥ 1` (`0` at dummy index `j = 0`). -/
def schedOutput (q : ℕ → Option ℕ) (j : ℕ) : ℕ :=
  if j = 0 then 0 else schedStep q j (schedSet q (j - 1))

/-- Boolean indicator of whether 1-based slot `j ≥ 1` takes the least-unused filler branch
(either `q j = none`, or `q j = some t` collided with `S_{j - 1}` or was `< 2`). -/
def isFillerStep (q : ℕ → Option ℕ) (j : ℕ) : Bool :=
  if j = 0 then false
  else
    match q j with
    | some t => decide (¬ (2 ≤ t ∧ t ∉ schedSet q (j - 1)))
    | none => true

/-- Number of least-unused filler steps executed across slots `1, ..., j`. -/
def fillerCount (q : ℕ → Option ℕ) (j : ℕ) : ℕ :=
  ((Icc 1 j).filter (fun i => isFillerStep q i = true)).card

theorem schedStep_spec (q : ℕ → Option ℕ) (j : ℕ) (S : Finset ℕ) :
    2 ≤ schedStep q j S ∧ schedStep q j S ∉ S := by
  unfold schedStep
  cases q j with
  | none => exact ⟨(leastUnusedBase_spec S).1, (leastUnusedBase_spec S).2.2.1⟩
  | some t =>
    dsimp only
    by_cases h : 2 ≤ t ∧ t ∉ S
    · rw [ite_eq_left h]; exact h
    · rw [ite_eq_right h]; exact ⟨(leastUnusedBase_spec S).1, (leastUnusedBase_spec S).2.2.1⟩

@[simp] theorem schedSet_zero (q : ℕ → Option ℕ) :
    schedSet q 0 = ∅ := rfl

theorem schedOutput_succ (q : ℕ → Option ℕ) (j : ℕ) :
    schedOutput q (j + 1) = schedStep q (j + 1) (schedSet q j) := by
  simp [schedOutput]

theorem schedSet_succ (q : ℕ → Option ℕ) (j : ℕ) :
    schedSet q (j + 1) = insert (schedOutput q (j + 1)) (schedSet q j) := by
  rw [schedOutput_succ]
  unfold schedSet
  conv_lhs => unfold schedPrefix
  dsimp only
  rw [List.toFinset_append, List.toFinset_cons, List.toFinset_nil, insert_empty_eq,
      union_comm, singleton_union]

theorem schedPrefix_length_and_nodup (q : ℕ → Option ℕ) (j : ℕ) :
    (schedPrefix q j).length = j ∧ (schedPrefix q j).Nodup := by
  induction j with
  | zero => simp [schedPrefix]
  | succ j ih =>
    unfold schedPrefix
    simp only [List.length_append, List.length_singleton, ih.1, true_and]
    rw [List.nodup_append]
    refine ⟨ih.2, List.nodup_singleton _, fun a ha b hb heq => ?_⟩
    rw [List.mem_singleton] at hb
    subst hb
    rw [heq] at ha
    have hmem : schedStep q (j + 1) (schedPrefix q j).toFinset ∈ (schedPrefix q j).toFinset :=
      List.mem_toFinset.mpr ha
    exact (schedStep_spec q (j + 1) (schedPrefix q j).toFinset).2 hmem

theorem card_schedSet (q : ℕ → Option ℕ) (j : ℕ) :
    (schedSet q j).card = j := by
  unfold schedSet
  obtain ⟨hlen, hnd⟩ := schedPrefix_length_and_nodup q j
  rw [List.toFinset_card_of_nodup hnd, hlen]

theorem schedSet_mono (q : ℕ → Option ℕ) {i j : ℕ} (hij : i ≤ j) :
    schedSet q i ⊆ schedSet q j := by
  induction j, hij using Nat.le_induction with
  | base => exact Subset.rfl
  | succ m _ ih =>
    rw [schedSet_succ]
    exact ih.trans (subset_insert _ _)

theorem two_le_schedOutput (q : ℕ → Option ℕ) {j : ℕ} (hj : 1 ≤ j) :
    2 ≤ schedOutput q j := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' hj
  rw [schedOutput_succ]
  exact (schedStep_spec q (k + 1) (schedSet q k)).1

theorem schedOutput_notMem_prev (q : ℕ → Option ℕ) {j : ℕ} (hj : 1 ≤ j) :
    schedOutput q j ∉ schedSet q (j - 1) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' hj
  simpa [schedOutput_succ] using (schedStep_spec q (k + 1) (schedSet q k)).2

theorem schedOutput_mem_schedSet (q : ℕ → Option ℕ) {i j : ℕ} (hi : 1 ≤ i) (hij : i ≤ j) :
    schedOutput q i ∈ schedSet q j := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' hi
  have hmem : schedOutput q (k + 1) ∈ schedSet q (k + 1) := by
    rw [schedSet_succ]; exact mem_insert_self _ _
  exact schedSet_mono q hij hmem

theorem mem_schedSet_iff_exists_pos (q : ℕ → Option ℕ) (j b : ℕ) :
    b ∈ schedSet q j ↔ ∃ pos : ℕ, 1 ≤ pos ∧ pos ≤ j ∧ schedOutput q pos = b := by
  induction j with
  | zero =>
    simp only [schedSet_zero, notMem_empty, false_iff]
    rintro ⟨pos, h1, h0, _⟩; omega
  | succ j ih =>
    rw [schedSet_succ, mem_insert, ih]
    constructor
    · rintro (rfl | ⟨pos, h1, hle, rfl⟩)
      · exact ⟨j + 1, by omega, le_rfl, rfl⟩
      · exact ⟨pos, h1, by omega, rfl⟩
    · rintro ⟨pos, h1, hle, rfl⟩
      rcases eq_or_lt_of_le hle with rfl | hlt
      · exact Or.inl rfl
      · exact Or.inr ⟨pos, h1, by omega, rfl⟩

/-- **No duplicate outputs**: `schedOutput q` is strictly injective on `{j : ℕ | 1 ≤ j}` for
**every** optional request stream `q`. -/
theorem schedOutput_injective (q : ℕ → Option ℕ) {i j : ℕ}
    (hi : 1 ≤ i) (hj : 1 ≤ j) (heq : schedOutput q i = schedOutput q j) :
    i = j := by
  rcases lt_trichotomy i j with hlt | rfl | hgt
  · exfalso
    have hmem : schedOutput q i ∈ schedSet q (j - 1) :=
      schedOutput_mem_schedSet q hi (by omega)
    rw [heq] at hmem
    exact schedOutput_notMem_prev q hj hmem
  · rfl
  · exfalso
    have hmem : schedOutput q j ∈ schedSet q (i - 1) :=
      schedOutput_mem_schedSet q hj (by omega)
    rw [← heq] at hmem
    exact schedOutput_notMem_prev q hi hmem

/-- **Fresh request vs. reused-target collision dichotomy** (Package B2 interface items 1–2):
Whenever `1 ≤ j` and `q j = some t` with `2 ≤ t`:
- if `t ∉ S_{j - 1}`, slot `j` emits `t` directly (`isFillerStep q j = false`);
- if `t ∈ S_{j - 1}` (collision / reused target), slot `j` emits `leastUnusedBase S_{j - 1} ≠ t`
  (`isFillerStep q j = true`);
- in **both** cases `t ∈ S_j`, so `t` appears at a unique slot `1 ≤ pos ≤ j`. -/
theorem schedOutput_fresh_and_reused_branches (q : ℕ → Option ℕ) {j t : ℕ}
    (hj : 1 ≤ j) (hq : q j = some t) (ht : 2 ≤ t) :
    ((t ∉ schedSet q (j - 1) →
        schedOutput q j = t ∧ isFillerStep q j = false) ∧
     (t ∈ schedSet q (j - 1) →
        schedOutput q j = leastUnusedBase (schedSet q (j - 1)) ∧
        schedOutput q j ≠ t ∧
        isFillerStep q j = true)) ∧
    t ∈ schedSet q j ∧
    ∃ pos : ℕ, 1 ≤ pos ∧ pos ≤ j ∧ schedOutput q pos = t := by
  have hj0 : j ≠ 0 := by omega
  have hout : schedOutput q j = schedStep q j (schedSet q (j - 1)) := by
    unfold schedOutput; rw [ite_eq_right hj0]
  have hbranch :
      (t ∉ schedSet q (j - 1) → schedOutput q j = t ∧ isFillerStep q j = false) ∧
      (t ∈ schedSet q (j - 1) →
        schedOutput q j = leastUnusedBase (schedSet q (j - 1)) ∧
        schedOutput q j ≠ t ∧
        isFillerStep q j = true) := by
    refine ⟨fun hnot => ?_, fun hmem => ?_⟩
    · have hcond : 2 ≤ t ∧ t ∉ schedSet q (j - 1) := ⟨ht, hnot⟩
      refine ⟨?_, ?_⟩
      · rw [hout]; unfold schedStep; rw [hq]; dsimp only; rw [ite_eq_left hcond]
      · unfold isFillerStep; rw [ite_eq_right hj0, hq]; simp [hcond]
    · have hcond : ¬ (2 ≤ t ∧ t ∉ schedSet q (j - 1)) := fun h => h.2 hmem
      have heq_lu : schedOutput q j = leastUnusedBase (schedSet q (j - 1)) := by
        rw [hout]; unfold schedStep; rw [hq]; dsimp only; rw [ite_eq_right hcond]
      refine ⟨heq_lu, ?_, ?_⟩
      · intro heq_t
        rw [heq_t] at heq_lu
        exact (leastUnusedBase_spec (schedSet q (j - 1))).2.2.1 (heq_lu ▸ hmem)
      · unfold isFillerStep; rw [ite_eq_right hj0, hq]; simp [hcond]
  have ht_in : t ∈ schedSet q j := by
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' hj
    rw [schedSet_succ]
    by_cases hmem : t ∈ schedSet q k
    · exact mem_insert_of_mem hmem
    · have hf := (hbranch.1 (by simpa using hmem)).1
      rw [hf]
      exact mem_insert_self _ _
  exact ⟨hbranch, ht_in, (mem_schedSet_iff_exists_pos q j t).mp ht_in⟩

theorem schedOutput_eq_leastUnusedBase_of_isFillerStep (q : ℕ → Option ℕ) {j : ℕ}
    (hj : 1 ≤ j) (hfil : isFillerStep q j = true) :
    schedOutput q j = leastUnusedBase (schedSet q (j - 1)) := by
  have hj0 : j ≠ 0 := by omega
  unfold isFillerStep at hfil
  rw [ite_eq_right hj0] at hfil
  unfold schedOutput schedStep
  rw [ite_eq_right hj0]
  cases hqj : q j with
  | none => rfl
  | some t =>
    dsimp only
    rw [hqj] at hfil
    dsimp only at hfil
    have hnot : ¬ (2 ≤ t ∧ t ∉ schedSet q (j - 1)) := of_decide_eq_true hfil
    rw [ite_eq_right hnot]

@[simp] theorem fillerCount_zero (q : ℕ → Option ℕ) :
    fillerCount q 0 = 0 := by
  simp [fillerCount]

theorem fillerCount_succ (q : ℕ → Option ℕ) (j : ℕ) :
    fillerCount q (j + 1) =
      fillerCount q j + (if isFillerStep q (j + 1) = true then 1 else 0) := by
  unfold fillerCount
  have hicc : Icc 1 (j + 1) = insert (j + 1) (Icc 1 j) := by
    ext x; simp only [mem_Icc, mem_insert]; omega
  rw [hicc, filter_insert]
  have hnot : j + 1 ∉ (Icc 1 j).filter (fun i => isFillerStep q i = true) := by
    intro hm; have := (mem_Icc.mp (mem_filter.mp hm).1).2; omega
  split_ifs with hf
  · rw [card_insert_of_notMem hnot]
  · rfl

/-- **Inductive filler coverage** (Package B2 interface item 2):
After `h = fillerCount q j` least-unused steps, every base in `[2, h + 1]` belongs to `schedSet q j`. -/
theorem filler_coverage_icc (q : ℕ → Option ℕ) (j : ℕ) :
    Icc 2 (fillerCount q j + 1) ⊆ schedSet q j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [fillerCount_succ, schedSet_succ]
    by_cases hf : isFillerStep q (j + 1) = true
    · rw [ite_eq_left hf]
      have hout : schedOutput q (j + 1) = leastUnusedBase (schedSet q j) := by
        simpa using schedOutput_eq_leastUnusedBase_of_isFillerStep q (by omega) hf
      rw [hout]
      intro b hb
      obtain ⟨hb2, hb_hi⟩ := mem_Icc.mp hb
      rcases lt_or_eq_of_le (show b ≤ fillerCount q j + 2 by omega) with hlt | rfl
      · exact mem_insert_of_mem (ih (mem_Icc.mpr ⟨hb2, by omega⟩))
      · by_cases hmem : fillerCount q j + 2 ∈ schedSet q j
        · exact mem_insert_of_mem hmem
        · obtain ⟨hu2, _, hu_not, hu_min⟩ := leastUnusedBase_spec (schedSet q j)
          have heq : leastUnusedBase (schedSet q j) = fillerCount q j + 2 := by
            rcases lt_trichotomy (leastUnusedBase (schedSet q j)) (fillerCount q j + 2) with
              hlt_u | heq_u | hgt_u
            · exfalso
              exact hu_not (ih (mem_Icc.mpr ⟨hu2, by omega⟩))
            · exact heq_u
            · exfalso
              exact hmem (hu_min (fillerCount q j + 2) (by omega) hgt_u)
          rw [heq]
          exact mem_insert_self _ _
    · rw [ite_eq_right hf, add_zero]
      exact ih.trans (subset_insert _ _)

/-- **Surjectivity onto `ℤ_{≥ 2}` whenever filler steps are unbounded**:
Every integer base `b ≥ 2` is emitted at a unique 1-based slot `pos ≥ 1`. -/
theorem surjective_schedOutput_of_unbounded_fillers (q : ℕ → Option ℕ)
    (hunb : ∀ h : ℕ, ∃ j : ℕ, h ≤ fillerCount q j) :
    ∀ b : ℕ, 2 ≤ b → ∃! pos : ℕ, 1 ≤ pos ∧ schedOutput q pos = b := by
  intro b hb2
  obtain ⟨j, hj⟩ := hunb (b - 1)
  have hb_in : b ∈ schedSet q j :=
    filler_coverage_icc q j (mem_Icc.mpr ⟨hb2, by omega⟩)
  obtain ⟨pos, hpos1, _, hpos_eq⟩ := (mem_schedSet_iff_exists_pos q j b).mp hb_in
  refine ⟨pos, ⟨hpos1, hpos_eq⟩, ?_⟩
  rintro pos' ⟨hpos'1, hpos'_eq⟩
  exact schedOutput_injective q hpos'1 hpos1 (hpos'_eq.trans hpos_eq.symm)

/-- **Odd-slots-blank filler density, bijection onto `ℤ_{≥ 2}`, and linear inverse bound
`pos ≤ 2 (b - 1)`** (Package B2 interface item 2):
Whenever all odd slots have `q (2 m + 1) = none`, `fillerCount q j ≥ (j + 1) / 2` for every `j`,
and every base `b ≥ 2` appears at a unique 1-based slot `pos ≤ 2 * (b - 1)`. -/
theorem odd_blank_fillerCount_and_inverse_bound (q : ℕ → Option ℕ)
    (hodd : ∀ m : ℕ, q (2 * m + 1) = none) :
    (∀ j : ℕ, (j + 1) / 2 ≤ fillerCount q j) ∧
    (∀ b : ℕ, 2 ≤ b →
      b ∈ schedSet q (2 * (b - 1)) ∧
      ∃! pos : ℕ, 1 ≤ pos ∧ schedOutput q pos = b ∧ pos ≤ 2 * (b - 1)) := by
  have hodd_fil : ∀ m : ℕ, isFillerStep q (2 * m + 1) = true := by
    intro m
    unfold isFillerStep
    rw [ite_eq_right (by omega), hodd m]
  have hdensity : ∀ j : ℕ, (j + 1) / 2 ≤ fillerCount q j := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      rw [fillerCount_succ]
      rcases Nat.even_or_odd' j with ⟨m, rfl | rfl⟩
      · rw [ite_eq_left (hodd_fil m)]
        omega
      · split_ifs <;> omega
  refine ⟨hdensity, fun b hb2 => ?_⟩
  have hfc : b - 1 ≤ fillerCount q (2 * (b - 1)) := by
    have := hdensity (2 * (b - 1))
    omega
  have hb_in : b ∈ schedSet q (2 * (b - 1)) :=
    filler_coverage_icc q (2 * (b - 1)) (mem_Icc.mpr ⟨hb2, by omega⟩)
  obtain ⟨pos, hpos1, hpos_le, hpos_eq⟩ :=
    (mem_schedSet_iff_exists_pos q (2 * (b - 1)) b).mp hb_in
  refine ⟨hb_in, pos, ⟨hpos1, hpos_eq, hpos_le⟩, ?_⟩
  rintro pos' ⟨hpos'1, hpos'_eq, _⟩
  exact schedOutput_injective q hpos'1 hpos1 (hpos'_eq.trans hpos_eq.symm)

/-- **General cap preservation** (Package B2 interface item 2):
Any cap `g(j) ≥ j + 1` (`j ≥ 1`) bounding every present request `2 ≤ t ≤ g(j)` bounds every output
`schedOutput q j ≤ g(j)` (both fresh requests and fillers). -/
theorem schedOutput_le_cap (q : ℕ → Option ℕ) (g : ℕ → ℕ)
    (hg_floor : ∀ j : ℕ, 1 ≤ j → j + 1 ≤ g j)
    (hg_req : ∀ j t : ℕ, 1 ≤ j → q j = some t → 2 ≤ t → t ≤ g j) :
    ∀ j : ℕ, 1 ≤ j → schedOutput q j ≤ g j := by
  intro j hj
  have hj0 : j ≠ 0 := by omega
  have hlu_le : leastUnusedBase (schedSet q (j - 1)) ≤ j + 1 := by
    have h1 := (leastUnusedBase_spec (schedSet q (j - 1))).2.1
    rw [card_schedSet] at h1
    omega
  unfold schedOutput schedStep
  rw [ite_eq_right hj0]
  cases hqj : q j with
  | none => exact hlu_le.trans (hg_floor j hj)
  | some t =>
    dsimp only
    by_cases h : 2 ≤ t ∧ t ∉ schedSet q (j - 1)
    · rw [ite_eq_left h]; exact hg_req j t hj hqj h.1
    · rw [ite_eq_right h]; exact hlu_le.trans (hg_floor j hj)

/-- **Pigeonhole feasibility lower bound for output caps** (Package B2 "Distortions and more general caps"):
In **any** injective sequence `L : ℕ → ℕ` of bases `≥ 2`, every prefix `1, ..., j` contains at least
one entry `≥ j + 1`. Consequently any nondecreasing feasible cap satisfies `g(j) ≥ j + 1` everywhere,
and no constant `C < 2` permits `L j ≤ C j^d` even at `j = 1`. -/
theorem cap_feasibility_lower_bound {L : ℕ → ℕ}
    (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j)
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j) :
    (∀ j : ℕ, 1 ≤ j → ∃ i ∈ Icc 1 j, j + 1 ≤ L i) ∧
    (∀ g : ℕ → ℕ, (∀ i j : ℕ, 1 ≤ i → i ≤ j → g i ≤ g j) →
      (∀ j : ℕ, 1 ≤ j → L j ≤ g j) → ∀ j : ℕ, 1 ≤ j → j + 1 ≤ g j) ∧
    (∀ (C : ℝ) (d : ℕ), C < 2 → ¬ (∀ j : ℕ, 1 ≤ j → (L j : ℝ) ≤ C * (j : ℝ) ^ d)) := by
  have hpig : ∀ j : ℕ, 1 ≤ j → ∃ i ∈ Icc 1 j, j + 1 ≤ L i := by
    intro j hj
    by_contra! hall
    let S := (Icc 1 j).image L
    have hinj_on : Set.InjOn L (Icc 1 j : Set ℕ) :=
      fun a ha b hb heq => hinj a b (mem_Icc.mp ha).1 (mem_Icc.mp hb).1 heq
    have hcard_S : S.card = j := by
      rw [card_image_of_injOn hinj_on, Nat.card_Icc]; omega
    have hsub : S ⊆ Icc 2 j := by
      intro b hb
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hb
      exact mem_Icc.mpr ⟨hL2 i (mem_Icc.mp hi).1, by have := hall i hi; omega⟩
    have hle := card_le_card hsub
    rw [hcard_S, Nat.card_Icc] at hle
    omega
  refine ⟨hpig, ?_, ?_⟩
  · intro g hmono hLg j hj
    obtain ⟨i, hi_icc, hi_ge⟩ := hpig j hj
    obtain ⟨hi1, hij⟩ := mem_Icc.mp hi_icc
    exact (hi_ge.trans (hLg i hi1)).trans (hmono i j hi1 hij)
  · intro C d hC2 hall
    have h1 := hall 1 le_rfl
    have hL1 : (2 : ℝ) ≤ (L 1 : ℝ) := by exact_mod_cast hL2 1 le_rfl
    simp only [Nat.cast_one, one_pow, mul_one] at h1
    linarith

/-! ## 2. B2 Single-Stream & Multi-Stream Polynomial-Cap Schedulers, Necessary Cost & Controls -/

/-- Executable integer ceiling `d`-th root `R_d(t) = min {r ≥ 1 : t ≤ r^d}` for `d, t ≥ 1`. -/
def intCeilRoot (d t : ℕ) : ℕ :=
  if h : 1 ≤ d ∧ 1 ≤ t then
    ((Icc 1 t).filter (fun r => t ≤ r ^ d)).min'
      ⟨t, mem_filter.mpr ⟨mem_Icc.mpr ⟨h.2, le_rfl⟩, le_self_pow₀ h.2 (by omega)⟩⟩
  else 1

theorem intCeilRoot_spec {d t : ℕ} (hd : 1 ≤ d) (ht : 1 ≤ t) :
    1 ≤ intCeilRoot d t ∧
    t ≤ (intCeilRoot d t) ^ d ∧
    (intCeilRoot d t - 1) ^ d < t := by
  let Cand := (Icc 1 t).filter (fun r => t ≤ r ^ d)
  have hne : Cand.Nonempty :=
    ⟨t, mem_filter.mpr ⟨mem_Icc.mpr ⟨ht, le_rfl⟩, le_self_pow₀ ht (by omega)⟩⟩
  have hdef : intCeilRoot d t = Cand.min' hne := by
    unfold intCeilRoot
    rw [dite_eq_left ⟨hd, ht⟩]
  rw [hdef]
  have hmem := min'_mem Cand hne
  obtain ⟨hicc, hpow⟩ := mem_filter.mp hmem
  obtain ⟨h1, hle_t⟩ := mem_Icc.mp hicc
  refine ⟨h1, hpow, ?_⟩
  rcases eq_or_lt_of_le h1 with heq | hgt1
  · rw [← heq, Nat.sub_self, zero_pow (by omega)]
    exact ht
  · by_contra! hge
    have hprev_mem : Cand.min' hne - 1 ∈ Cand :=
      mem_filter.mpr ⟨mem_Icc.mpr ⟨by omega, by omega⟩, hge⟩
    have hmin_le := min'_le Cand (Cand.min' hne - 1) hprev_mem
    omega

/-- Single-stream even deadline recurrence `m_0 = 0`, `m_N = max(m_{N - 1} + 2, 2 R_d(t_N))`. -/
def singleDeadlines (d : ℕ) (targets : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | N + 1 => max (singleDeadlines d targets N + 2) (2 * intCeilRoot d (targets (N + 1)))

theorem singleDeadlines_properties (d : ℕ) (targets : ℕ → ℕ) (N : ℕ) :
    2 ∣ singleDeadlines d targets N ∧
    2 * N ≤ singleDeadlines d targets N ∧
    singleDeadlines d targets N + 2 ≤ singleDeadlines d targets (N + 1) ∧
    (1 ≤ d → 1 ≤ N → 1 ≤ targets N →
      targets N ≤ (singleDeadlines d targets N / 2) ^ d) := by
  have h12 : ∀ n : ℕ, 2 ∣ singleDeadlines d targets n ∧ 2 * n ≤ singleDeadlines d targets n := by
    intro n
    induction n with
    | zero => simp [singleDeadlines]
    | succ n ih =>
      unfold singleDeadlines
      refine ⟨?_, ?_⟩
      · by_cases hle : singleDeadlines d targets n + 2 ≤ 2 * intCeilRoot d (targets (n + 1))
        · rw [max_eq_right hle]; exact dvd_mul_right 2 _
        · rw [max_eq_left (le_of_not_ge hle)]; exact dvd_add ih.1 (dvd_refl 2)
      · have := le_max_left (singleDeadlines d targets n + 2) (2 * intCeilRoot d (targets (n + 1)))
        omega
  obtain ⟨hdvd, h2N⟩ := h12 N
  refine ⟨hdvd, h2N, le_max_left _ _, fun hd hN1 ht1 => ?_⟩
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' hN1
  have hroot_le : intCeilRoot d (targets (k + 1)) ≤ singleDeadlines d targets (k + 1) / 2 := by
    have h2 : 2 * intCeilRoot d (targets (k + 1)) ≤ singleDeadlines d targets (k + 1) :=
      le_max_right _ _
    omega
  exact (intCeilRoot_spec hd ht1).2.1.trans (Nat.pow_le_pow_left hroot_le d)

theorem singleDeadlines_strictMono (d : ℕ) (targets : ℕ → ℕ) :
    StrictMono (singleDeadlines d targets) := by
  refine strictMono_nat_of_lt_succ fun n => ?_
  have hstep := (singleDeadlines_properties d targets n).2.2.1
  omega

/-- **Exact unrolled single-stream deadline formula** (Package B2 & `Order/verify.py` line 55):
For `1 ≤ N`, `m_N = max_{1 ≤ i ≤ N} (2 R_d(t_i) + 2 (N - i))`, and
`m_N ≤ 2 N + 2 max_{1 ≤ i ≤ N} R_d(t_i)`. -/
theorem singleDeadlines_eq_sup_and_running_max (d : ℕ) (targets : ℕ → ℕ) {N : ℕ}
    (hN : 1 ≤ N) (hroot_pos : ∀ i ∈ Icc 1 N, 1 ≤ intCeilRoot d (targets i)) :
    singleDeadlines d targets N =
      (Icc 1 N).sup (fun i => 2 * intCeilRoot d (targets i) + 2 * (N - i)) ∧
    singleDeadlines d targets N ≤
      2 * N + 2 * (Icc 1 N).sup (fun i => intCeilRoot d (targets i)) := by
  have heq : ∀ n : ℕ, 1 ≤ n → (∀ i ∈ Icc 1 n, 1 ≤ intCeilRoot d (targets i)) →
      singleDeadlines d targets n =
        (Icc 1 n).sup (fun i => 2 * intCeilRoot d (targets i) + 2 * (n - i)) := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base =>
      intro hr1
      have h1 : 1 ≤ intCeilRoot d (targets 1) := hr1 1 (mem_Icc.mpr ⟨le_rfl, le_rfl⟩)
      have hset : Icc 1 1 = ({1} : Finset ℕ) := by decide
      rw [hset, sup_singleton]
      have hsd1 : singleDeadlines d targets 1 = max 2 (2 * intCeilRoot d (targets 1)) := rfl
      rw [hsd1]
      omega
    | succ m hm ih =>
      intro hrm
      have ihm := ih (fun i hi => hrm i (mem_Icc.mpr ⟨(mem_Icc.mp hi).1, (mem_Icc.mp hi).2.trans (Nat.le_succ m)⟩))
      have hicc : Icc 1 (m + 1) = insert (m + 1) (Icc 1 m) := by
        ext x; simp only [mem_Icc, mem_insert]; omega
      rw [hicc, sup_insert]
      change max (singleDeadlines d targets m + 2) (2 * intCeilRoot d (targets (m + 1))) = _
      rw [ihm, max_comm]
      congr 1
      · omega
      · apply le_antisymm
        · obtain ⟨i₀, hi₀_mem, hi₀_eq⟩ :=
            exists_mem_eq_sup (Icc 1 m) (nonempty_Icc.mpr hm)
              (fun i => 2 * intCeilRoot d (targets i) + 2 * (m - i))
          rw [hi₀_eq]
          have hi₀_le : i₀ ≤ m := (mem_Icc.mp hi₀_mem).2
          have hshift : 2 * intCeilRoot d (targets i₀) + 2 * (m - i₀) + 2 =
              2 * intCeilRoot d (targets i₀) + 2 * (m + 1 - i₀) := by omega
          rw [hshift]
          exact le_sup (f := fun i => 2 * intCeilRoot d (targets i) + 2 * (m + 1 - i)) hi₀_mem
        · refine Finset.sup_le fun i hi => ?_
          have hi_le : i ≤ m := (mem_Icc.mp hi).2
          have hle_i := le_sup (f := fun k => 2 * intCeilRoot d (targets k) + 2 * (m - k)) hi
          omega
  have h1 := heq N hN hroot_pos
  refine ⟨h1, ?_⟩
  rw [h1]
  refine Finset.sup_le fun i hi => ?_
  have hle_sup := le_sup (f := fun k => intCeilRoot d (targets k)) hi
  omega

/-- Executable bounded-lookahead (`N ≤ j / 2`) request stream for the single-stream B2 scheduler. -/
def singleStreamReq (d : ℕ) (targets : ℕ → ℕ) (j : ℕ) : Option ℕ :=
  match ((List.range (j / 2)).map (· + 1)).find? (fun N => singleDeadlines d targets N == j) with
  | some N => some (targets N)
  | none => none

/-- Executable single-stream B2 permutation `b_j` with polynomial output cap `b_j ≤ 2 j^d`. -/
def singlePolySched (d : ℕ) (targets : ℕ → ℕ) (j : ℕ) : ℕ :=
  schedOutput (singleStreamReq d targets) j

private lemma singleStreamReq_odd_none (d : ℕ) (targets : ℕ → ℕ) (m : ℕ) :
    singleStreamReq d targets (2 * m + 1) = none := by
  unfold singleStreamReq
  suffices hnone :
      ((List.range ((2 * m + 1) / 2)).map (· + 1)).find?
        (fun N => singleDeadlines d targets N == 2 * m + 1) = none by
    rw [hnone]
  rw [List.find?_eq_none]
  intro N _ hbeq
  have heq : singleDeadlines d targets N = 2 * m + 1 := eq_of_beq hbeq
  obtain ⟨k, hk⟩ := (singleDeadlines_properties d targets N).1
  omega

private lemma singleStreamReq_at_deadline (d : ℕ) (targets : ℕ → ℕ) {N : ℕ} (hN : 1 ≤ N) :
    singleStreamReq d targets (singleDeadlines d targets N) = some (targets N) := by
  let j := singleDeadlines d targets N
  have hN_le_half : N ≤ j / 2 := by
    have h2N := (singleDeadlines_properties d targets N).2.1
    dsimp [j]; omega
  have hmem_list : N ∈ (List.range (j / 2)).map (· + 1) := by
    rw [List.mem_map]
    exact ⟨N - 1, List.mem_range.mpr (by omega), by omega⟩
  unfold singleStreamReq
  change (match ((List.range (j / 2)).map (· + 1)).find?
      (fun M => singleDeadlines d targets M == j) with
    | some M => some (targets M)
    | none => none) = some (targets N)
  cases hfind : ((List.range (j / 2)).map (· + 1)).find?
      (fun M => singleDeadlines d targets M == j) with
  | none =>
    exfalso
    have hnot := (List.find?_eq_none.mp hfind) N hmem_list
    exact hnot (beq_self_eq_true j)
  | some M =>
    have hbeq := List.find?_some hfind
    have heq : singleDeadlines d targets M = singleDeadlines d targets N := eq_of_beq hbeq
    have hMN : M = N := (singleDeadlines_strictMono d targets).injective heq
    rw [hMN]

private lemma two_mul_pow_ge_succ {d j : ℕ} (hd : 1 ≤ d) (hj : 1 ≤ j) :
    j + 1 ≤ 2 * j ^ d := by
  have hj_pow : j ≤ j ^ d := le_self_pow₀ hj (by omega)
  omega

/-- **B2 Single-Stream Constructive Permutation Master Theorem** (executable on **every** target
sequence `∀ N ≥ 1, 2 ≤ targets N`, with **no** assumption that `targets N` fails discrepancy):
1. No duplicate outputs / injective on `{j : ℕ | 1 ≤ j}`;
2. Surjective onto `{b : ℕ | 2 ≤ b}` with linear inverse bound `pos ≤ 2 * (b - 1)`;
3. Polynomial output cap `singlePolySched d targets j ≤ 2 * j ^ d` for every `j ≥ 1`;
4. Deadline compliance: for every `N ≥ 1`, `targets N` appears at some slot `pos ≤ m_N`
   (handling both fresh requests and reused-target collisions). -/
theorem singlePolySched_master {d : ℕ} (hd : 1 ≤ d)
    (targets : ℕ → ℕ) (htargets : ∀ N : ℕ, 1 ≤ N → 2 ≤ targets N) :
    (∀ j : ℕ, 1 ≤ j → 2 ≤ singlePolySched d targets j) ∧
    (∀ i j : ℕ, 1 ≤ i → 1 ≤ j →
      singlePolySched d targets i = singlePolySched d targets j → i = j) ∧
    (∀ b : ℕ, 2 ≤ b →
      ∃! pos : ℕ, 1 ≤ pos ∧ singlePolySched d targets pos = b ∧ pos ≤ 2 * (b - 1)) ∧
    (∀ j : ℕ, 1 ≤ j → singlePolySched d targets j ≤ 2 * j ^ d) ∧
    (∀ N : ℕ, 1 ≤ N →
      ∃ pos : ℕ, 1 ≤ pos ∧ pos ≤ singleDeadlines d targets N ∧
        singlePolySched d targets pos = targets N) := by
  let q := singleStreamReq d targets
  obtain ⟨_, hsurj⟩ := odd_blank_fillerCount_and_inverse_bound q (singleStreamReq_odd_none d targets)
  have hcap : ∀ j : ℕ, 1 ≤ j → singlePolySched d targets j ≤ 2 * j ^ d := by
    refine schedOutput_le_cap q (fun j => 2 * j ^ d)
      (fun j hj => two_mul_pow_ge_succ hd hj) (fun j t hj hqj _ => ?_)
    unfold q singleStreamReq at hqj
    cases hfind : ((List.range (j / 2)).map (· + 1)).find?
        (fun N => singleDeadlines d targets N == j) with
    | none => rw [hfind] at hqj; simp at hqj
    | some N =>
      rw [hfind] at hqj
      have ht_eq : targets N = t := Option.some.inj hqj
      have hmem : N ∈ (List.range (j / 2)).map (· + 1) := List.mem_of_find?_eq_some hfind
      have hN1 : 1 ≤ N := by
        rw [List.mem_map] at hmem
        obtain ⟨k, _, rfl⟩ := hmem
        omega
      have hbeqN := List.find?_some hfind
      have hj_eq : singleDeadlines d targets N = j := eq_of_beq hbeqN
      have _ht2 : 2 ≤ targets N := htargets N hN1
      have hpow_half := (singleDeadlines_properties d targets N).2.2.2 hd hN1 (by omega)
      rw [ht_eq, hj_eq] at hpow_half
      calc
        t ≤ (j / 2) ^ d := hpow_half
        _ ≤ j ^ d := Nat.pow_le_pow_left (Nat.div_le_self j 2) d
        _ ≤ 2 * j ^ d := by omega
  have hdead : ∀ N : ℕ, 1 ≤ N →
      ∃ pos : ℕ, 1 ≤ pos ∧ pos ≤ singleDeadlines d targets N ∧
        singlePolySched d targets pos = targets N := by
    intro N hN
    have hm1 : 1 ≤ singleDeadlines d targets N := by
      have := (singleDeadlines_properties d targets N).2.1
      omega
    have hqm := singleStreamReq_at_deadline d targets hN
    exact (schedOutput_fresh_and_reused_branches q hm1 hqm (htargets N hN)).2.2
  exact ⟨fun j hj => two_le_schedOutput q hj,
    fun i j hi hj heq => schedOutput_injective q hi hj heq,
    fun b hb => (hsurj b hb).2,
    hcap,
    hdead⟩

/-- **Separate Discrepancy-Failure Predicate Transfer** (Package B2 interface item 3):
Cleanly separates executable scheduling from the hypothesis that `targets N` fails discrepancy:
at any individual length `N ≥ 1` where `ε < D N (targets N)`, the scheduled permutation satisfies
`trialIndex D (singlePolySched d targets) N ε ≤ m_N` (without requiring `targets M` to fail at
other lengths `M ≠ N`, e.g. when `targets M = 2` is a dummy fallback!). -/
theorem trialIndex_singlePolySched_le_deadline (D : ℕ → ℕ → ℝ)
    {d N : ℕ} {ε : ℝ} (hd : 1 ≤ d)
    (targets : ℕ → ℕ) (htargets : ∀ M : ℕ, 1 ≤ M → 2 ≤ targets M)
    (hN : 1 ≤ N) (hfail : ε < D N (targets N)) :
    trialIndex D (singlePolySched d targets) N ε ≤ (singleDeadlines d targets N : ℕ∞) := by
  obtain ⟨_, _, _, _, hdead⟩ := singlePolySched_master hd targets htargets
  obtain ⟨pos, hpos1, hpos_le, hpos_eq⟩ := hdead N hN
  rw [trialIndex_le_natCast_iff]
  exact ⟨pos, hpos1, hpos_le, by rwa [hpos_eq]⟩

/-! ### Multi-Stream 2-Adic Progression Scheduler (`P_k = {2^k (2 h + 1)}`) -/

/-- Constructive 2-adic valuation (count of trailing binary zeros; `0` on `0` and all odd numbers). -/
def twoVal : ℕ → ℕ
  | 0 => 0
  | n + 1 =>
      if (n + 1) % 2 = 0 then 1 + twoVal ((n + 1) / 2) else 0

theorem twoVal_odd (m : ℕ) : twoVal (2 * m + 1) = 0 := by
  cases m with
  | zero => simp [twoVal]
  | succ m =>
    have hrew : 2 * (m + 1) + 1 = (2 * m + 2) + 1 := by omega
    rw [hrew]
    unfold twoVal
    have hmod : ¬ (((2 * m + 2) + 1) % 2 = 0) := by omega
    rw [ite_eq_right hmod]

theorem twoVal_pow_two_mul_odd (k h : ℕ) :
    twoVal (2 ^ k * (2 * h + 1)) = k := by
  induction k with
  | zero => simpa using twoVal_odd h
  | succ k ih =>
    let M := 2 ^ k * (2 * h + 1)
    have hM_pos : 1 ≤ M := Nat.mul_pos (Nat.pow_pos (by decide)) (by omega)
    have h2M : 2 ^ (k + 1) * (2 * h + 1) = (2 * M - 1) + 1 := by
      change 2 ^ k * 2 * (2 * h + 1) = _
      have : 2 ^ k * 2 * (2 * h + 1) = 2 * M := by dsimp [M]; ring
      omega
    rw [h2M]
    unfold twoVal
    have hrestore : (2 * M - 1) + 1 = 2 * M := by omega
    rw [hrestore]
    have hmod : (2 * M) % 2 = 0 := Nat.mul_mod_right 2 M
    have hdiv : (2 * M) / 2 = M := Nat.mul_div_right M (by decide)
    rw [ite_eq_left hmod, hdiv, ih]
    omega

/-- Next slot in `P_k = {2^k (2 h + 1) : h ≥ 0}` that is `≥ req`. -/
def nextStreamSlot (k req : ℕ) : ℕ :=
  let s0 := 2 ^ k
  let Δ := 2 ^ (k + 1)
  if req ≤ s0 then s0
  else s0 + ((req - s0 + Δ - 1) / Δ) * Δ

theorem nextStreamSlot_spec (k req : ℕ) :
    (∃ h : ℕ, nextStreamSlot k req = 2 ^ k * (2 * h + 1)) ∧
    req ≤ nextStreamSlot k req ∧
    nextStreamSlot k req ≤ req + 2 ^ (k + 1) ∧
    (1 ≤ req → nextStreamSlot k req < req + 2 ^ (k + 1)) := by
  have hs0_pos : 1 ≤ 2 ^ k := Nat.pow_pos (by decide)
  have hΔ_eq : 2 ^ (k + 1) = 2 * 2 ^ k := by rw [pow_succ]; ring
  have hΔ_pos : 0 < 2 ^ (k + 1) := by omega
  unfold nextStreamSlot
  by_cases hle : req ≤ 2 ^ k
  · rw [ite_eq_left hle]
    refine ⟨⟨0, by simp⟩, hle, by omega, fun _ => by omega⟩
  · rw [ite_eq_right hle]
    have hgt : 2 ^ k < req := lt_of_not_ge hle
    let q := (req - 2 ^ k + 2 ^ (k + 1) - 1) / 2 ^ (k + 1)
    let r := (req - 2 ^ k + 2 ^ (k + 1) - 1) % 2 ^ (k + 1)
    have hform : 2 ^ k + q * 2 ^ (k + 1) = 2 ^ k * (2 * q + 1) := by
      rw [hΔ_eq]; ring
    have hdiv_mod : 2 ^ (k + 1) * q + r = req - 2 ^ k + 2 ^ (k + 1) - 1 :=
      Nat.div_add_mod (req - 2 ^ k + 2 ^ (k + 1) - 1) (2 ^ (k + 1))
    have hmod_lt : r < 2 ^ (k + 1) := Nat.mod_lt _ hΔ_pos
    have hq_mul : 2 ^ (k + 1) * q = q * 2 ^ (k + 1) := Nat.mul_comm _ _
    change (∃ h, 2 ^ k + q * 2 ^ (k + 1) = 2 ^ k * (2 * h + 1)) ∧
      req ≤ 2 ^ k + q * 2 ^ (k + 1) ∧
      2 ^ k + q * 2 ^ (k + 1) ≤ req + 2 ^ (k + 1) ∧
      (1 ≤ req → 2 ^ k + q * 2 ^ (k + 1) < req + 2 ^ (k + 1))
    refine ⟨⟨q, hform⟩, by omega, by omega, fun _ => by omega⟩

/-- Multi-stream progression deadlines `m_{k, 0} = 0`, `m_{k, N + 1} = nextStreamSlot k (max (m_{k, N} + 1) (2 R_d(t_{k, N + 1})))`. -/
def multiDeadlines (d k : ℕ) (targets : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | N + 1 =>
      nextStreamSlot k (max (multiDeadlines d k targets N + 1) (2 * intCeilRoot d (targets (N + 1))))

theorem multiDeadlines_properties (d k : ℕ) (targets : ℕ → ℕ) {N : ℕ} (hN : 1 ≤ N) :
    (∃ h : ℕ, multiDeadlines d k targets N = 2 ^ k * (2 * h + 1)) ∧
    twoVal (multiDeadlines d k targets N) = k ∧
    N ≤ multiDeadlines d k targets N ∧
    multiDeadlines d k targets (N - 1) < multiDeadlines d k targets N ∧
    2 * intCeilRoot d (targets N) ≤ multiDeadlines d k targets N ∧
    multiDeadlines d k targets N ≤
      N * 2 ^ (k + 1) + 2 * (Icc 1 N).sup (fun i => intCeilRoot d (targets i)) := by
  have hall : ∀ n : ℕ, 1 ≤ n →
      (∃ h : ℕ, multiDeadlines d k targets n = 2 ^ k * (2 * h + 1)) ∧
      n ≤ multiDeadlines d k targets n ∧
      multiDeadlines d k targets (n - 1) < multiDeadlines d k targets n ∧
      2 * intCeilRoot d (targets n) ≤ multiDeadlines d k targets n ∧
      multiDeadlines d k targets n ≤
        n * 2 ^ (k + 1) + 2 * (Icc 1 n).sup (fun i => intCeilRoot d (targets i)) := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base =>
      have hmd1 : multiDeadlines d k targets 1 =
          nextStreamSlot k (max 1 (2 * intCeilRoot d (targets 1))) := rfl
      have hmd0 : multiDeadlines d k targets (1 - 1) = 0 := rfl
      rw [hmd1, hmd0]
      obtain ⟨hform, hge, _, hlt_fn⟩ :=
        nextStreamSlot_spec k (max 1 (2 * intCeilRoot d (targets 1)))
      have hlt := hlt_fn (le_max_left 1 _)
      have hset : Icc 1 1 = ({1} : Finset ℕ) := by decide
      rw [hset, sup_singleton]
      have hge1 : 1 ≤ nextStreamSlot k (max 1 (2 * intCeilRoot d (targets 1))) :=
        (le_max_left 1 _).trans hge
      have hge_r : 2 * intCeilRoot d (targets 1) ≤
          nextStreamSlot k (max 1 (2 * intCeilRoot d (targets 1))) :=
        (le_max_right 1 _).trans hge
      have hub : max 1 (2 * intCeilRoot d (targets 1)) ≤ 1 + 2 * intCeilRoot d (targets 1) := by
        omega
      refine ⟨hform, hge1, by omega, hge_r, ?_⟩
      rw [one_mul]
      omega
    | succ m hm ih =>
      obtain ⟨_, hm_ge, _, _, hm_ub⟩ := ih
      have hmd_succ : multiDeadlines d k targets (m + 1) =
          nextStreamSlot k
            (max (multiDeadlines d k targets m + 1) (2 * intCeilRoot d (targets (m + 1)))) := rfl
      have hsub_succ : m + 1 - 1 = m := rfl
      rw [hsub_succ, hmd_succ]
      obtain ⟨hform, hge, _, hlt_fn⟩ :=
        nextStreamSlot_spec k
          (max (multiDeadlines d k targets m + 1) (2 * intCeilRoot d (targets (m + 1))))
      have hreq1 : 1 ≤ max (multiDeadlines d k targets m + 1)
          (2 * intCeilRoot d (targets (m + 1))) :=
        (by omega : 1 ≤ multiDeadlines d k targets m + 1).trans (le_max_left _ _)
      have hlt := hlt_fn hreq1
      have hprev_lt : multiDeadlines d k targets m <
          nextStreamSlot k
            (max (multiDeadlines d k targets m + 1) (2 * intCeilRoot d (targets (m + 1)))) := by
        have := (le_max_left (multiDeadlines d k targets m + 1)
          (2 * intCeilRoot d (targets (m + 1)))).trans hge
        omega
      have hicc : Icc 1 (m + 1) = insert (m + 1) (Icc 1 m) := by
        ext x; simp only [mem_Icc, mem_insert]; omega
      have hsup_mono : (Icc 1 m).sup (fun i => intCeilRoot d (targets i)) ≤
          (Icc 1 (m + 1)).sup (fun i => intCeilRoot d (targets i)) := by
        rw [hicc, sup_insert]; exact le_sup_right
      have hsup_last : intCeilRoot d (targets (m + 1)) ≤
          (Icc 1 (m + 1)).sup (fun i => intCeilRoot d (targets i)) := by
        rw [hicc, sup_insert]; exact le_sup_left
      have hmax_ub :
          max (multiDeadlines d k targets m + 1) (2 * intCeilRoot d (targets (m + 1))) ≤
            m * 2 ^ (k + 1) + 2 * (Icc 1 (m + 1)).sup (fun i => intCeilRoot d (targets i)) + 1 := by
        refine max_le ?_ ?_ <;> omega
      refine ⟨hform, by omega, hprev_lt, (le_max_right _ _).trans hge, ?_⟩
      have hadd : (m + 1) * 2 ^ (k + 1) = m * 2 ^ (k + 1) + 2 ^ (k + 1) := by ring
      omega
  obtain ⟨⟨h, hform⟩, hN_le, hlt_prev, hroot, hrun⟩ := hall N hN
  have hval : twoVal (multiDeadlines d k targets N) = k := by
    rw [hform]; exact twoVal_pow_two_mul_odd k h
  exact ⟨⟨h, hform⟩, hval, hN_le, hlt_prev, hroot, hrun⟩

/-- Executable multi-stream request router: odd slots (`twoVal j = 0`) are reserved for fillers;
even slot `j` routes uniquely to stream `k = twoVal j ≥ 1`. -/
def multiStreamReq (d : ℕ) (streams : ℕ → ℕ → ℕ) (j : ℕ) : Option ℕ :=
  let k := twoVal j
  if k = 0 then none
  else
    match ((List.range j).map (· + 1)).find?
        (fun N => multiDeadlines d k (streams k) N == j) with
    | some N => some (streams k N)
    | none => none

/-- Executable multi-stream B2 permutation simultaneously serving countably many streams `k ≥ 1`. -/
def multiPolySched (d : ℕ) (streams : ℕ → ℕ → ℕ) (j : ℕ) : ℕ :=
  schedOutput (multiStreamReq d streams) j

/-- **B2 Multi-Stream Simultaneous Permutation Master Theorem**:
For `1 ≤ d` and any countable family `streams : ℕ → ℕ → ℕ` (`∀ k ≥ 1, ∀ N ≥ 1, 2 ≤ streams k N`),
`multiPolySched d streams` is an executable bijection `{j | 1 ≤ j} → {b | 2 ≤ b}` satisfying
`pos(b) ≤ 2 (b - 1)`, `multiPolySched d streams j ≤ 2 * j ^ d` for all `j ≥ 1`, and simultaneous
deadline compliance across **every** stream `k ≥ 1` and length `N ≥ 1` with zero cross-stream collisions. -/
theorem multiPolySched_master {d : ℕ} (hd : 1 ≤ d)
    (streams : ℕ → ℕ → ℕ)
    (hstreams : ∀ k N : ℕ, 1 ≤ k → 1 ≤ N → 2 ≤ streams k N) :
    (∀ j : ℕ, 1 ≤ j → 2 ≤ multiPolySched d streams j) ∧
    (∀ i j : ℕ, 1 ≤ i → 1 ≤ j →
      multiPolySched d streams i = multiPolySched d streams j → i = j) ∧
    (∀ b : ℕ, 2 ≤ b →
      ∃! pos : ℕ, 1 ≤ pos ∧ multiPolySched d streams pos = b ∧ pos ≤ 2 * (b - 1)) ∧
    (∀ j : ℕ, 1 ≤ j → multiPolySched d streams j ≤ 2 * j ^ d) ∧
    (∀ k N : ℕ, 1 ≤ k → 1 ≤ N →
      ∃ pos : ℕ, 1 ≤ pos ∧ pos ≤ multiDeadlines d k (streams k) N ∧
        multiPolySched d streams pos = streams k N) := by
  let q := multiStreamReq d streams
  have hodd : ∀ m : ℕ, q (2 * m + 1) = none := by
    intro m; unfold q multiStreamReq; simp [twoVal_odd]
  obtain ⟨_, hsurj⟩ := odd_blank_fillerCount_and_inverse_bound q hodd
  have hstrict : ∀ k : ℕ, 1 ≤ k →
      ∀ M N : ℕ, 1 ≤ M → M < N →
        multiDeadlines d k (streams k) M < multiDeadlines d k (streams k) N := by
    intro k _ M N hM1 hMN
    induction N, hMN using Nat.le_induction with
    | base =>
      simpa using (multiDeadlines_properties d k (streams k) (show 1 ≤ M + 1 by omega)).2.2.2.1
    | succ n hMn ih =>
      exact ih.trans
        (by simpa using (multiDeadlines_properties d k (streams k) (show 1 ≤ n + 1 by omega)).2.2.2.1)
  have hcap : ∀ j : ℕ, 1 ≤ j → multiPolySched d streams j ≤ 2 * j ^ d := by
    refine schedOutput_le_cap q (fun j => 2 * j ^ d)
      (fun j hj => two_mul_pow_ge_succ hd hj) (fun j t hj hqj _ => ?_)
    unfold q multiStreamReq at hqj
    dsimp only at hqj
    by_cases hk0 : twoVal j = 0
    · rw [ite_eq_left hk0] at hqj; simp at hqj
    · rw [ite_eq_right hk0] at hqj
      let k := twoVal j
      have hk1 : 1 ≤ k := Nat.pos_of_ne_zero hk0
      cases hfind : ((List.range j).map (· + 1)).find?
          (fun N => multiDeadlines d k (streams k) N == j) with
      | none => rw [hfind] at hqj; simp at hqj
      | some N =>
        rw [hfind] at hqj
        have ht_eq : streams k N = t := Option.some.inj hqj
        have hmem : N ∈ (List.range j).map (· + 1) := List.mem_of_find?_eq_some hfind
        have hN1 : 1 ≤ N := by
          rw [List.mem_map] at hmem; obtain ⟨a, _, rfl⟩ := hmem; omega
        have hbeqN := List.find?_some hfind
        have hj_eq : multiDeadlines d k (streams k) N = j := eq_of_beq hbeqN
        have h2r := (multiDeadlines_properties d k (streams k) hN1).2.2.2.2.1
        have _ht2 : 2 ≤ streams k N := hstreams k N hk1 hN1
        have ht_pow := (intCeilRoot_spec hd (by omega : 1 ≤ streams k N)).2.1
        rw [ht_eq] at h2r ht_pow
        rw [hj_eq] at h2r
        have hr_le : intCeilRoot d t ≤ j / 2 := by omega
        calc
          t ≤ (intCeilRoot d t) ^ d := ht_pow
          _ ≤ (j / 2) ^ d := Nat.pow_le_pow_left hr_le d
          _ ≤ j ^ d := Nat.pow_le_pow_left (Nat.div_le_self j 2) d
          _ ≤ 2 * j ^ d := by omega
  have hdead : ∀ k N : ℕ, 1 ≤ k → 1 ≤ N →
      ∃ pos : ℕ, 1 ≤ pos ∧ pos ≤ multiDeadlines d k (streams k) N ∧
        multiPolySched d streams pos = streams k N := by
    intro k N hk1 hN1
    let m := multiDeadlines d k (streams k) N
    obtain ⟨_, hval, hN_le_m, _, _, _⟩ := multiDeadlines_properties d k (streams k) hN1
    have hm1 : 1 ≤ m := hN1.trans hN_le_m
    have hmem : N ∈ (List.range m).map (· + 1) := by
      rw [List.mem_map]
      exact ⟨N - 1, List.mem_range.mpr (by omega), by omega⟩
    have hqm : q m = some (streams k N) := by
      unfold q multiStreamReq
      dsimp only
      rw [hval, ite_eq_right (by omega : k ≠ 0)]
      cases hfind : ((List.range m).map (· + 1)).find?
          (fun M => multiDeadlines d k (streams k) M == m) with
      | none =>
        exfalso
        exact (List.find?_eq_none.mp hfind N hmem) (beq_self_eq_true m)
      | some M =>
        have hbeqM := List.find?_some hfind
        have heq : multiDeadlines d k (streams k) M = multiDeadlines d k (streams k) N :=
          eq_of_beq hbeqM
        have hM_mem : M ∈ (List.range m).map (· + 1) := List.mem_of_find?_eq_some hfind
        have hM1 : 1 ≤ M := by
          rw [List.mem_map] at hM_mem; obtain ⟨a, _, rfl⟩ := hM_mem; omega
        have hMN : M = N := by
          rcases lt_trichotomy M N with hlt | rfl | hgt
          · exact absurd heq (hstrict k hk1 M N hM1 hlt).ne
          · rfl
          · exact absurd heq.symm (hstrict k hk1 N M hN1 hgt).ne
        rw [hMN]
    exact (schedOutput_fresh_and_reused_branches q hm1 hqm (hstreams k N hk1 hN1)).2.2
  exact ⟨fun j hj => two_le_schedOutput q hj,
    fun i j hi hj heq => schedOutput_injective q hi hj heq,
    fun b hb => (hsurj b hb).2,
    hcap,
    hdead⟩

/-- **Necessary Cost Comparison (`F ≤ L J` and `J ≤ π(F)`)** (Package B2 "Necessary cost"):
In **any** permutation `L` of `{b : ℕ | 2 ≤ b}` (even noncomputable!), whenever the natural first
failing base `firstBadBase D N ε = (F : ℕ∞)` is finite, `trialIndex D L N ε = (J : ℕ∞)` is finite
with `F ≤ L J` and `J ≤ pos` at the unique slot `pos` where `L pos = F` (and identically for
persistent failure). -/
theorem necessary_cost_comparison (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ)
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j)
    (hsurj : ∀ b : ℕ, 2 ≤ b → ∃ pos : ℕ, 1 ≤ pos ∧ L pos = b)
    {N F : ℕ} {ε : ℝ} (hF : firstBadBase D N ε = (F : ℕ∞)) :
    ∃ J : ℕ,
      1 ≤ J ∧
      trialIndex D L N ε = (J : ℕ∞) ∧
      F ≤ L J ∧
      (∀ pos : ℕ, 1 ≤ pos → L pos = F → J ≤ pos) := by
  classical
  have hF2 : 2 ≤ F := by
    have := two_le_firstBadBase D N ε
    rw [hF] at this
    exact Nat.cast_le.mp this
  have hF_fail : ε < D N F := by
    by_contra! hpass
    have hrange := baseRange_eq_firstBadBase_sub_one D N ε
    rw [hF] at hrange
    have hsub : (F : ℕ∞) - 1 = ((F - 1 : ℕ) : ℕ∞) := rfl
    rw [hsub] at hrange
    have hF_le : (F : ℕ∞) ≤ baseRange D N ε := by
      rw [natCast_le_baseRange_iff (by omega)]
      intro b hb2 hble
      rcases lt_or_eq_of_le hble with hlt | rfl
      · exact pass_of_le_baseRange hb2 (by rw [hrange]; exact_mod_cast (show b ≤ F - 1 by omega))
      · exact hpass
    rw [hrange] at hF_le
    have : F ≤ F - 1 := Nat.cast_le.mp hF_le
    omega
  obtain ⟨posF, hposF1, hLposF⟩ := hsurj F hF2
  have hexJ : ∃ j : ℕ, 1 ≤ j ∧ ε < D N (L j) := ⟨posF, hposF1, by rwa [hLposF]⟩
  let J := Nat.find hexJ
  obtain ⟨hJ1, hJ_fail⟩ := Nat.find_spec hexJ
  have hJ_eq : trialIndex D L N ε = (J : ℕ∞) := by
    unfold trialIndex
    apply le_antisymm
    · exact sInf_le ⟨J, hJ1, hJ_fail, rfl⟩
    · refine le_sInf ?_
      rintro _ ⟨j, hj1, hbad, rfl⟩
      exact_mod_cast Nat.find_min' hexJ ⟨hj1, hbad⟩
  have hF_le_LJ : F ≤ L J := by
    have hle_cast : (F : ℕ∞) ≤ ((L J : ℕ) : ℕ∞) := by
      rw [← hF]
      exact sInf_le ⟨L J, hL2 J hJ1, hJ_fail, rfl⟩
    exact Nat.cast_le.mp hle_cast
  refine ⟨J, hJ1, hJ_eq, hF_le_LJ, fun pos hpos1 hLpos => ?_⟩
  exact Nat.find_min' hexJ ⟨hpos1, by rwa [hLpos]⟩

/-- **Concrete Reused-Target Collision Control (`[17, 17]` at `d = 2`)**
(matching `notes/phase95/Order/verify.py` `controls()` line 213):
For `d = 2` and repeated target `t_1 = t_2 = 17`, `R_2(17) = 5`, `m_1 = 10`, `m_2 = 12`, and the
executable prefix through slot `12` equals `[2, 3, 4, 5, 6, 7, 8, 9, 10, 17, 11, 12]`: slot `10`
takes the fresh branch (`b_10 = 17`), while slot `12` hits a reused-target collision and emits
filler `b_12 = 12 ≠ 17`. -/
theorem reused_target_17_17_d2_control :
    intCeilRoot 2 17 = 5 ∧
    singleDeadlines 2 (fun _ => 17) 1 = 10 ∧
    singleDeadlines 2 (fun _ => 17) 2 = 12 ∧
    schedPrefix (singleStreamReq 2 (fun _ => 17)) 12 =
      [2, 3, 4, 5, 6, 7, 8, 9, 10, 17, 11, 12] ∧
    singlePolySched 2 (fun _ => 17) 10 = 17 ∧
    isFillerStep (singleStreamReq 2 (fun _ => 17)) 10 = false ∧
    singlePolySched 2 (fun _ => 17) 12 = 12 ∧
    isFillerStep (singleStreamReq 2 (fun _ => 17)) 12 = true := by
  decide

/-! ## 3. B1 Concentrated-Block to Strict Star-Discrepancy Transfer (Charging Zeroth Sample `x`) -/

/-- **Concentrated-tail star-discrepancy lower bound** (Package B1 & interface item 4):
If `1 ≤ N ≤ L`, `0 ≤ w ≤ 1`, and every **positive** time `1 ≤ i < L` has `shift b x i < w`
(leaving the zeroth observation `shift b x 0 = {x}` **completely unrestricted**!), then at least
`N - 1` of the `N` observations lie in `[0, w)`, yielding
`1 - 1 / N - w ≤ starDiscrepancy b x N ≤ radixDiscrepancy b x N`. -/
theorem starDiscrepancy_ge_of_concentrated_tail (b : ℕ) (x : ℝ)
    {N L : ℕ} {w : ℝ} (hN1 : 1 ≤ N) (hNL : N ≤ L)
    (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (hconc : ∀ i : ℕ, 1 ≤ i → i < L → shift b x i < w) :
    N - 1 ≤ ((range N).filter (fun i => 0 ≤ shift b x i ∧ shift b x i < w)).card ∧
    1 - 1 / (N : ℝ) - w ≤ starDiscrepancy b x N ∧
    1 - 1 / (N : ℝ) - w ≤ radixDiscrepancy b x N := by
  have hsub : Ico 1 N ⊆ (range N).filter (fun i => 0 ≤ shift b x i ∧ shift b x i < w) := by
    intro i hi
    obtain ⟨hi1, hiN⟩ := mem_Ico.mp hi
    exact mem_filter.mpr ⟨mem_range.mpr hiN, Int.fract_nonneg _, hconc i hi1 (hiN.trans_le hNL)⟩
  have hcard : N - 1 ≤ ((range N).filter (fun i => 0 ≤ shift b x i ∧ shift b x i < w)).card := by
    have hc := card_le_card hsub
    rwa [Nat.card_Ico] at hc
  have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hfreq : 1 - 1 / (N : ℝ) ≤ frequency (shift b x) 0 w N := by
    unfold frequency
    have hcardR : ((N - 1 : ℕ) : ℝ) ≤
        (((range N).filter (fun i => 0 ≤ shift b x i ∧ shift b x i < w)).card : ℝ) :=
      Nat.cast_le.mpr hcard
    rw [Nat.cast_sub hN1, Nat.cast_one] at hcardR
    calc
      1 - 1 / (N : ℝ) = ((N : ℝ) - 1) / (N : ℝ) := by field_simp [hN_pos.ne']
      _ ≤ _ := div_le_div_of_nonneg_right hcardR hN_pos.le
  have hanch := anchored_le_starDiscrepancy b x N hw0 hw1
  have hstar : 1 - 1 / (N : ℝ) - w ≤ starDiscrepancy b x N :=
    (by linarith [le_abs_self (frequency (shift b x) 0 w N - w)] :
      1 - 1 / (N : ℝ) - w ≤ |frequency (shift b x) 0 w N - w|).trans hanch
  exact ⟨hcard, hstar, hstar.trans (starDiscrepancy_le_radixDiscrepancy b x N)⟩

/-- Stage-`j` specialization (`w = 1 / j`, `2 ≤ j`):
`shift b x i < 1 / j` for `1 ≤ i < L` (`1 ≤ N ≤ L`) implies `1 - 1 / N - 1 / j ≤ D_N^⋆(x; b)`. -/
theorem starDiscrepancy_ge_of_stage_concentration (b : ℕ) (x : ℝ)
    {N L j : ℕ} (hN1 : 1 ≤ N) (hNL : N ≤ L) (hj2 : 2 ≤ j)
    (hconc : ∀ i : ℕ, 1 ≤ i → i < L → shift b x i < 1 / (j : ℝ)) :
    1 - 1 / (N : ℝ) - 1 / (j : ℝ) ≤ starDiscrepancy b x N ∧
    1 - 1 / (N : ℝ) - 1 / (j : ℝ) ≤ radixDiscrepancy b x N := by
  have hj_pos : (0 : ℝ) < (j : ℝ) := by exact_mod_cast (show 0 < j by omega)
  have hw0 : (0 : ℝ) ≤ 1 / (j : ℝ) := by positivity
  have hw1 : 1 / (j : ℝ) ≤ 1 := (div_le_one hj_pos).mpr (by exact_mod_cast (show 1 ≤ j by omega))
  obtain ⟨_, hs, hr⟩ := starDiscrepancy_ge_of_concentrated_tail b x hN1 hNL hw0 hw1 hconc
  exact ⟨hs, hr⟩

/-- **Exact cleared-denominator integer criterion for strict rational-tolerance failure**
(Package B2 interface item 4 & `Order/verify.py` line 204):
For `1 ≤ N`, `1 ≤ j`, and rational tolerance `a / c` (`0 < c`),
`(a : ℝ) / (c : ℝ) < 1 - 1 / N - 1 / j ↔ a * N * j < c * (j * (N - 1) - N)`. -/
theorem rat_tol_lt_concentration_bound_iff {N j : ℕ} {a c : ℤ}
    (hN1 : 1 ≤ N) (hj1 : 1 ≤ j) (hc : 0 < c) :
    ((a : ℝ) / (c : ℝ) < 1 - 1 / (N : ℝ) - 1 / (j : ℝ)) ↔
      a * (N : ℤ) * (j : ℤ) < c * ((j : ℤ) * ((N : ℤ) - 1) - (N : ℤ)) := by
  have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hj_pos : (0 : ℝ) < (j : ℝ) := by exact_mod_cast (show 0 < j by omega)
  have hc_pos : (0 : ℝ) < (c : ℝ) := by exact_mod_cast hc
  have hrhs_eq : 1 - 1 / (N : ℝ) - 1 / (j : ℝ) =
      ((j : ℝ) * ((N : ℝ) - 1) - (N : ℝ)) / ((N : ℝ) * (j : ℝ)) := by
    field_simp [hN_pos.ne', hj_pos.ne']
  rw [hrhs_eq, div_lt_div_iff₀ hc_pos (mul_pos hN_pos hj_pos)]
  have hcast : ((a * (N : ℤ) * (j : ℤ) : ℤ) : ℝ) <
      ((c * ((j : ℤ) * ((N : ℤ) - 1) - (N : ℤ)) : ℤ) : ℝ) ↔
      a * (N : ℤ) * (j : ℤ) < c * ((j : ℤ) * ((N : ℤ) - 1) - (N : ℤ)) := Int.cast_lt
  rw [← hcast]
  push_cast
  constructor <;> intro h <;> linarith

/-- Direct transfer from a stage-`j` concentration witness and the strict integer inequality
`a * N * j < c * (j * (N - 1) - N)` to strict star failure and all four trial indices `≤ pos`. -/
theorem strict_star_failure_and_trialIndex_of_stage_concentration
    (L_bases : ℕ → ℕ) {pos b N L j : ℕ} {x : ℝ} {a c : ℤ}
    (hpos1 : 1 ≤ pos) (hLpos : L_bases pos = b)
    (hN1 : 1 ≤ N) (hNL : N ≤ L) (hj2 : 2 ≤ j) (hc : 0 < c)
    (hconc : ∀ i : ℕ, 1 ≤ i → i < L → shift b x i < 1 / (j : ℝ))
    (hint : a * (N : ℤ) * (j : ℤ) < c * ((j : ℤ) * ((N : ℤ) - 1) - (N : ℤ))) :
    (a : ℝ) / (c : ℝ) < starDiscrepancy b x N ∧
    persistentExtremeTrialIndex L_bases x N ((a : ℝ) / (c : ℝ)) ≤ (pos : ℕ∞) ∧
    extremeTrialIndex L_bases x N ((a : ℝ) / (c : ℝ)) ≤ (pos : ℕ∞) ∧
    persistentStarTrialIndex L_bases x N ((a : ℝ) / (c : ℝ)) ≤ (pos : ℕ∞) ∧
    starTrialIndex L_bases x N ((a : ℝ) / (c : ℝ)) ≤ (pos : ℕ∞) := by
  have hlt_bnd := (rat_tol_lt_concentration_bound_iff hN1 (by omega) hc).mpr hint
  have hstar_ge := (starDiscrepancy_ge_of_stage_concentration b x hN1 hNL hj2 hconc).1
  have hfail : (a : ℝ) / (c : ℝ) < starDiscrepancy b x N := hlt_bnd.trans_le hstar_ge
  have hJS : starTrialIndex L_bases x N ((a : ℝ) / (c : ℝ)) ≤ (pos : ℕ∞) := by
    rw [trialIndex_le_natCast_iff]
    exact ⟨pos, hpos1, le_rfl, by rwa [hLpos]⟩
  obtain ⟨h1, h2, h3, h4⟩ := four_trialIndices_chain L_bases x N ((a : ℝ) / (c : ℝ))
  exact ⟨hfail, (h1.trans h3).trans hJS, h3.trans hJS, h4.trans hJS, hJS⟩

/-- B1 two-slot-per-stage request stream: at odd slot `2 j - 3` (`j = (k + 3) / 2 ≥ 2`), requests
`hits j`; at every even slot `2 m`, requests `none` (reserving even slots for least-unused fillers). -/
def b1StageReq (hits : ℕ → ℕ) (k : ℕ) : Option ℕ :=
  if k = 0 ∨ k % 2 = 0 then none
  else some (hits ((k + 3) / 2))

/-- Executable B1 two-slot-per-stage permutation (`2 j - 3` hit slot, `2 j - 2` filler slot). -/
def b1StageSched (hits : ℕ → ℕ) (k : ℕ) : ℕ :=
  schedOutput (b1StageReq hits) k

/-- **B1 Two-Slot-Per-Stage Permutation Master Theorem** (Package B1 "All lengths and all targets"):
For any stage sequence `hits : ℕ → ℕ` (`∀ j ≥ 2, 2 ≤ hits j`), `b1StageSched hits` is an executable
bijection `{k | 1 ≤ k} → {b | 2 ≤ b}` (with inverse `pos(b) ≤ 2 (b - 1)`), and at every stage `j ≥ 2`
where `hits j` concentrates `1 ≤ i < 2^j` inside `[0, 1 / j)`, every `1 ≤ N ≤ 2^j` and tolerance
`ε < 1 - 1 / N - 1 / j` has `starTrialIndex (b1StageSched hits) x N ε ≤ 2 * j - 3`. -/
theorem b1StageSched_master (hits : ℕ → ℕ) (hhits : ∀ j : ℕ, 2 ≤ j → 2 ≤ hits j) :
    (∀ i k : ℕ, 1 ≤ i → 1 ≤ k → b1StageSched hits i = b1StageSched hits k → i = k) ∧
    (∀ b : ℕ, 2 ≤ b →
      ∃! pos : ℕ, 1 ≤ pos ∧ b1StageSched hits pos = b ∧ pos ≤ 2 * (b - 1)) ∧
    (∀ (x ε : ℝ) (j N : ℕ),
      2 ≤ j → 1 ≤ N → N ≤ 2 ^ j →
      (∀ i : ℕ, 1 ≤ i → i < 2 ^ j → shift (hits j) x i < 1 / (j : ℝ)) →
      ε < 1 - 1 / (N : ℝ) - 1 / (j : ℝ) →
        starTrialIndex (b1StageSched hits) x N ε ≤ ((2 * j - 3 : ℕ) : ℕ∞)) := by
  let q := b1StageReq hits
  have heven_fil : ∀ m : ℕ, 1 ≤ m → isFillerStep q (2 * m) = true := by
    intro m hm
    unfold isFillerStep q b1StageReq
    have h0 : 2 * m ≠ 0 := by omega
    have hmod : 2 * m = 0 ∨ (2 * m) % 2 = 0 := Or.inr (Nat.mul_mod_right 2 m)
    rw [ite_eq_right h0, ite_eq_left hmod]
  have hfc_ge : ∀ k : ℕ, k / 2 ≤ fillerCount q k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [fillerCount_succ]
      rcases Nat.even_or_odd' (k + 1) with ⟨m, hev | hodd⟩
      · rw [hev, ite_eq_left (heven_fil m (by omega))]
        omega
      · split_ifs <;> omega
  have hsurj : ∀ b : ℕ, 2 ≤ b →
      ∃! pos : ℕ, 1 ≤ pos ∧ b1StageSched hits pos = b ∧ pos ≤ 2 * (b - 1) := by
    intro b hb2
    have hfc : b - 1 ≤ fillerCount q (2 * (b - 1)) := by
      have := hfc_ge (2 * (b - 1)); omega
    have hb_in : b ∈ schedSet q (2 * (b - 1)) :=
      filler_coverage_icc q (2 * (b - 1)) (mem_Icc.mpr ⟨hb2, by omega⟩)
    obtain ⟨pos, hpos1, hpos_le, hpos_eq⟩ :=
      (mem_schedSet_iff_exists_pos q (2 * (b - 1)) b).mp hb_in
    refine ⟨pos, ⟨hpos1, hpos_eq, hpos_le⟩, ?_⟩
    rintro pos' ⟨hpos'1, hpos'_eq, _⟩
    exact schedOutput_injective q hpos'1 hpos1 (hpos'_eq.trans hpos_eq.symm)
  refine ⟨fun i k hi hk heq => schedOutput_injective q hi hk heq, hsurj, ?_⟩
  intro x ε j N hj2 hN1 hNL hconc hε
  let slot := 2 * j - 3
  have hslot1 : 1 ≤ slot := by dsimp [slot]; omega
  have hq_slot : q slot = some (hits j) := by
    unfold q b1StageReq
    have hnot : ¬ (slot = 0 ∨ slot % 2 = 0) := by dsimp [slot]; omega
    rw [ite_eq_right hnot]
    congr 2; dsimp [slot]; omega
  obtain ⟨_, _, pos, hpos1, hpos_le, hpos_eq⟩ :=
    schedOutput_fresh_and_reused_branches q hslot1 hq_slot (hhits j hj2)
  have hstar_ge := (starDiscrepancy_ge_of_stage_concentration (hits j) x hN1 hNL hj2 hconc).1
  rw [trialIndex_le_natCast_iff]
  refine ⟨pos, hpos1, hpos_le, ?_⟩
  unfold b1StageSched
  rw [hpos_eq]
  linarith

/-- **Sharp Zeroth-Observation Charge (`x = 19 / 24, b = 9, N = 4`) and Equality-Passes
(`x = 1 / 4, b = 3, N = 2`) Negative Controls** (matching `notes/phase95/Order/verify.py` lines 221–227):
1. At `x = 19 / 24, b = 9, N = 4, j = 4`, all positive times `i ∈ {1, 2, 3}` visit `3 / 24 < 1 / 4`,
   while `i = 0` visits `19 / 24`; the actual star discrepancy equals `5 / 8` (`60 / 96`), which
   satisfies our theorem `1 - 1 / 4 - 1 / 4 = 1 / 2 ≤ 5 / 8` **and is strictly below the spurious
   `3 / 4` (`1 - 1 / 4`) obtained by omitting the zeroth-observation charge**!
2. At `x = 1 / 4, b = 3, N = 2`, the orbit is `(1 / 4, 3 / 4)` (`(6, 18)` over `24`) and
   `starDiscrepancy 3 (1 / 4) 2 = 1 / 4` (`12 / 48`), so equality passes at tolerance `ε = 1 / 4`. -/
theorem zeroth_charge_19_div_24_and_equality_controls :
    (shift 9 (19 / 24 : ℝ) 0 = 19 / 24 ∧
     (∀ i ∈ ({1, 2, 3} : Finset ℕ), shift 9 (19 / 24 : ℝ) i = 1 / 8) ∧
     starDiscrepancy 9 (19 / 24 : ℝ) 4 = 5 / 8 ∧
     (1 : ℝ) - 1 / 4 - 1 / 4 ≤ starDiscrepancy 9 (19 / 24 : ℝ) 4 ∧
     starDiscrepancy 9 (19 / 24 : ℝ) 4 < (3 / 4 : ℝ)) ∧
    (starDiscrepancy 3 (1 / 4 : ℝ) 2 = 1 / 4 ∧
     ¬ ((1 / 4 : ℝ) < starDiscrepancy 3 (1 / 4 : ℝ) 2)) := by
  have hs0 : shift 9 (19 / 24 : ℝ) 0 = 19 / 24 := by
    unfold shift
    simp only [pow_zero, one_mul]
    exact Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩
  have hs1 : shift 9 (19 / 24 : ℝ) 1 = 1 / 8 := by
    unfold shift
    have hrew : ((9 : ℕ) : ℝ) ^ 1 * (19 / 24 : ℝ) = (1 / 8 : ℝ) + ((7 : ℤ) : ℝ) := by norm_num
    rw [hrew, Int.fract_add_intCast]
    exact Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩
  have hs2 : shift 9 (19 / 24 : ℝ) 2 = 1 / 8 := by
    unfold shift
    have hrew : ((9 : ℕ) : ℝ) ^ 2 * (19 / 24 : ℝ) = (1 / 8 : ℝ) + ((64 : ℤ) : ℝ) := by norm_num
    rw [hrew, Int.fract_add_intCast]
    exact Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩
  have hs3 : shift 9 (19 / 24 : ℝ) 3 = 1 / 8 := by
    unfold shift
    have hrew : ((9 : ℕ) : ℝ) ^ 3 * (19 / 24 : ℝ) = (1 / 8 : ℝ) + ((577 : ℤ) : ℝ) := by norm_num
    rw [hrew, Int.fract_add_intCast]
    exact Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩
  have hfreq4 : ∀ c : ℝ,
      frequency (shift 9 (19 / 24 : ℝ)) 0 c 4 =
        if c ≤ 1 / 8 then 0 else if c ≤ 19 / 24 then 3 / 4 else 1 := by
    intro c
    unfold frequency
    have hr4 : range 4 = ({0, 1, 2, 3} : Finset ℕ) := by decide
    rw [hr4, Finset.card_filter]
    rw [sum_insert (by decide), sum_insert (by decide), sum_insert (by decide), sum_singleton,
        hs0, hs1, hs2, hs3]
    simp only [show (0 : ℝ) ≤ 19 / 24 by norm_num, show (0 : ℝ) ≤ 1 / 8 by norm_num, true_and]
    push_cast
    split_ifs <;> linarith
  have hstar4 : starDiscrepancy 9 (19 / 24 : ℝ) 4 = 5 / 8 := by
    apply le_antisymm
    · refine starDiscrepancy_le_of_forall fun c hc0 hc1 => ?_
      rw [hfreq4 c]
      split_ifs with h1 h2
      · rw [abs_le]; constructor <;> linarith
      · rw [abs_le]; constructor <;> linarith
      · rw [abs_le]; constructor <;> linarith
    · by_contra! hlt
      let δ : ℝ := min (1 / 4) ((5 / 8 - starDiscrepancy 9 (19 / 24 : ℝ) 4) / 2)
      have hδ_pos : 0 < δ := lt_min (by norm_num) (by linarith)
      have hδ_le1 : δ ≤ 1 / 4 := min_le_left _ _
      have hδ_le2 : δ ≤ (5 / 8 - starDiscrepancy 9 (19 / 24 : ℝ) 4) / 2 := min_le_right _ _
      let c : ℝ := 1 / 8 + δ
      have hanch := anchored_le_starDiscrepancy 9 (19 / 24 : ℝ) 4 (c := c)
        (by dsimp [c]; linarith) (by dsimp [c]; linarith)
      rw [hfreq4 c, ite_eq_right (by dsimp [c]; linarith),
          ite_eq_left (by dsimp [c]; linarith)] at hanch
      have hge := (le_abs_self ((3 / 4 : ℝ) - c)).trans hanch
      dsimp [c] at hge
      linarith
  -- Second control: `x = 1 / 4, b = 3, N = 2`, `starDiscrepancy 3 (1 / 4) 2 = 1 / 4`:
  have ht0 : shift 3 (1 / 4 : ℝ) 0 = 1 / 4 := by
    unfold shift; simp only [pow_zero, one_mul]
    exact Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩
  have ht1 : shift 3 (1 / 4 : ℝ) 1 = 3 / 4 := by
    unfold shift; simp only [pow_one]
    have h3 : ((3 : ℕ) : ℝ) * (1 / 4 : ℝ) = 3 / 4 := by norm_num
    rw [h3]; exact Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩
  have hfreq2 : ∀ c : ℝ,
      frequency (shift 3 (1 / 4 : ℝ)) 0 c 2 =
        if c ≤ 1 / 4 then 0 else if c ≤ 3 / 4 then 1 / 2 else 1 := by
    intro c
    unfold frequency
    have hr2 : range 2 = ({0, 1} : Finset ℕ) := by decide
    rw [hr2, Finset.card_filter, sum_insert (by decide), sum_singleton, ht0, ht1]
    simp only [show (0 : ℝ) ≤ 1 / 4 by norm_num, show (0 : ℝ) ≤ 3 / 4 by norm_num, true_and]
    push_cast
    split_ifs <;> linarith
  have hstar2 : starDiscrepancy 3 (1 / 4 : ℝ) 2 = 1 / 4 := by
    apply le_antisymm
    · refine starDiscrepancy_le_of_forall fun c hc0 hc1 => ?_
      rw [hfreq2 c]
      split_ifs with h1 h2
      · rw [abs_le]; constructor <;> linarith
      · rw [abs_le]; constructor <;> linarith
      · rw [abs_le]; constructor <;> linarith
    · have hanch := anchored_le_starDiscrepancy 3 (1 / 4 : ℝ) 2 (c := 1 / 4)
        (by norm_num) (by norm_num)
      rw [hfreq2 (1 / 4), ite_eq_left le_rfl] at hanch
      norm_num at hanch
      exact hanch
  refine ⟨⟨hs0, ?_, hstar4, by rw [hstar4]; norm_num, by rw [hstar4]; norm_num⟩,
    ⟨hstar2, by rw [hstar2]; norm_num⟩⟩
  intro i hi
  simp only [mem_insert, mem_singleton] at hi
  rcases hi with rfl | rfl | rfl
  · exact hs1
  · exact hs2
  · exact hs3

/-! ## 4. Priority 3 — Package C1 Exact Laurent-Support Equivalence, Minimal Exclusions & Bridge -/

/-- Unit Laurent basis vector `e_j ∈ (ℤ →₀ ℤ)` at integer exponent `j`. -/
noncomputable def laurentUnitℤ (j : ℤ) : ℤ →₀ ℤ :=
  Finsupp.single j 1

/-- Indicator Laurent vector `v_T = ∑_{j ∈ T} e_j ∈ (ℤ →₀ ℤ)` representing `f_T(t) = ∑_{j ∈ T} t^j`. -/
noncomputable def laurentSumVecℤ (T : Finset ℤ) : ℤ →₀ ℤ :=
  ∑ j ∈ T, laurentUnitℤ j

/-- Unit Laurent basis vector `e_j ∈ (ℤ →₀ ℚ)` over `ℚ`. -/
noncomputable def laurentUnitℚ (j : ℤ) : ℤ →₀ ℚ :=
  Finsupp.single j 1

/-- Indicator Laurent vector `v_T = ∑_{j ∈ T} e_j ∈ (ℤ →₀ ℚ)` over `ℚ`. -/
noncomputable def laurentSumVecℚ (T : Finset ℤ) : ℤ →₀ ℚ :=
  ∑ j ∈ T, laurentUnitℚ j

private lemma finsupp_finset_sum_apply {α M : Type*} [AddCommMonoid M]
    (s : Finset α) (f : α → (ℤ →₀ M)) (k : ℤ) :
    (∑ j ∈ s, f j) k = ∑ j ∈ s, f j k := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [sum_insert ha, Finsupp.coe_add, Pi.add_apply, ih, sum_insert ha]

@[simp] theorem laurentSumVecℤ_apply (T : Finset ℤ) (k : ℤ) :
    laurentSumVecℤ T k = if k ∈ T then 1 else 0 := by
  unfold laurentSumVecℤ laurentUnitℤ
  rw [finsupp_finset_sum_apply]
  simp_rw [Finsupp.single_apply]
  by_cases hk : k ∈ T
  · rw [ite_eq_left hk, Finset.sum_eq_single k]
    · simp
    · intro j _ hne; simp [hne]
    · intro hnot; exact (hnot hk).elim
  · rw [ite_eq_right hk]
    refine sum_eq_zero fun j hj => ?_
    by_cases hjk : j = k
    · exact (hk (hjk ▸ hj)).elim
    · simp [hjk]

@[simp] theorem laurentSumVecℚ_apply (T : Finset ℤ) (k : ℤ) :
    laurentSumVecℚ T k = if k ∈ T then 1 else 0 := by
  unfold laurentSumVecℚ laurentUnitℚ
  rw [finsupp_finset_sum_apply]
  simp_rw [Finsupp.single_apply]
  by_cases hk : k ∈ T
  · rw [ite_eq_left hk, Finset.sum_eq_single k]
    · simp
    · intro j _ hne; simp [hne]
    · intro hnot; exact (hnot hk).elim
  · rw [ite_eq_right hk]
    refine sum_eq_zero fun j hj => ?_
    by_cases hjk : j = k
    · exact (hk (hjk ▸ hj)).elim
    · simp [hjk]

theorem support_laurentSumVecℤ (T : Finset ℤ) :
    (laurentSumVecℤ T).support = T := by
  ext k
  simp [Finsupp.mem_support_iff]

/-- **Exact C1 Integer Laurent-Support Equivalence** (`notes/phase95/Hidden/README.md` "Interface for H"):
For finite `S, T ⊂ ℤ \ {0}` with `T` nonempty (allowing `S = ∅`), there exist `a, c : ℤ` and a
nonzero `w : ℤ →₀ ℤ` supported in `S` with `w = a • e_0 + c • v_T` **if and only if** `T ⊆ S`. -/
theorem laurent_support_equiv_int {S T : Finset ℤ}
    (h0S : (0 : ℤ) ∉ S) (h0T : (0 : ℤ) ∉ T) (hT : T.Nonempty) :
    (∃ (a c : ℤ) (w : ℤ →₀ ℤ),
      w ≠ 0 ∧ w.support ⊆ S ∧ w = a • laurentUnitℤ 0 + c • laurentSumVecℤ T) ↔
      T ⊆ S := by
  constructor
  · rintro ⟨a, c, w, hw_ne, hw_supp, hw_eq⟩
    have hw0 : w 0 = 0 := by
      by_contra hnz
      exact h0S (hw_supp (Finsupp.mem_support_iff.mpr hnz))
    have hev0 := congrArg (fun f : ℤ →₀ ℤ => f 0) hw_eq
    simp only [hw0, Finsupp.coe_add, Pi.add_apply, Finsupp.coe_smul, Pi.smul_apply, smul_eq_mul,
      laurentUnitℤ, Finsupp.single_eq_same, mul_one, laurentSumVecℤ_apply, h0T, ↓reduceIte,
      mul_zero, add_zero] at hev0
    have ha0 : a = 0 := hev0.symm
    subst ha0
    rw [zero_smul, zero_add] at hw_eq
    have hc_ne : c ≠ 0 := by
      rintro rfl
      rw [zero_smul] at hw_eq
      exact hw_ne hw_eq
    intro k hkT
    have hwk : w k = c := by
      rw [hw_eq]
      simp [hkT]
    exact hw_supp (Finsupp.mem_support_iff.mpr (hwk ▸ hc_ne))
  · intro hTS
    obtain ⟨k₀, hk₀⟩ := hT
    refine ⟨0, 1, laurentSumVecℤ T, ?_, ?_, by simp⟩
    · intro hz
      have := congrArg (fun f : ℤ →₀ ℤ => f k₀) hz
      simp [hk₀] at this
    · rw [support_laurentSumVecℤ]; exact hTS

/-- **Exact C1 Rational `Finset`-Combination Laurent-Support Equivalence**
(`notes/phase95/Hidden/README.md` "Laurent support lemma"):
For finite `S, T ⊂ ℤ \ {0}` with `T` nonempty, there exist `(q_k)_{k ∈ S}` in `ℚ` (not all zero on
`S`) and `a, c ∈ ℚ` satisfying `∑_{k ∈ S} q_k e_k = a e_0 + c v_T` **if and only if** `T ⊆ S`. -/
theorem laurent_support_equiv_rat {S T : Finset ℤ}
    (h0S : (0 : ℤ) ∉ S) (h0T : (0 : ℤ) ∉ T) (hT : T.Nonempty) :
    (∃ (q : ℤ → ℚ) (a c : ℚ),
      (∃ k ∈ S, q k ≠ 0) ∧
      (∑ k ∈ S, q k • laurentUnitℚ k) = a • laurentUnitℚ 0 + c • laurentSumVecℚ T) ↔
      T ⊆ S := by
  have hsum_apply : ∀ (q : ℤ → ℚ) (m : ℤ),
      (∑ k ∈ S, q k • laurentUnitℚ k) m = if m ∈ S then q m else 0 := by
    intro q m
    unfold laurentUnitℚ
    rw [finsupp_finset_sum_apply]
    simp_rw [Finsupp.coe_smul, Pi.smul_apply, smul_eq_mul, Finsupp.single_apply, mul_ite,
      mul_one, mul_zero]
    by_cases hm : m ∈ S
    · rw [ite_eq_left hm, Finset.sum_eq_single m]
      · simp
      · intro j _ hne; simp [hne]
      · intro hnot; exact (hnot hm).elim
    · rw [ite_eq_right hm]
      refine sum_eq_zero fun j hj => ?_
      by_cases hjm : j = m
      · exact (hm (hjm ▸ hj)).elim
      · simp [hjm]
  constructor
  · rintro ⟨q, a, c, ⟨k₀, hk₀S, hqk₀⟩, heq⟩
    have hev0 := congrArg (fun f : ℤ →₀ ℚ => f 0) heq
    rw [hsum_apply q 0, ite_eq_right h0S] at hev0
    simp only [Finsupp.coe_add, Pi.add_apply, Finsupp.coe_smul, Pi.smul_apply, smul_eq_mul,
      laurentUnitℚ, Finsupp.single_eq_same, mul_one, laurentSumVecℚ_apply, h0T, ↓reduceIte,
      mul_zero, add_zero] at hev0
    have ha0 : a = 0 := hev0.symm
    subst ha0
    have hc_ne : c ≠ 0 := by
      rintro rfl
      have hevk := congrArg (fun f : ℤ →₀ ℚ => f k₀) heq
      rw [hsum_apply q k₀, ite_eq_left hk₀S] at hevk
      simp at hevk
      exact hqk₀ hevk
    intro k hkT
    by_contra hk_notS
    have hevk := congrArg (fun f : ℤ →₀ ℚ => f k) heq
    rw [hsum_apply q k, ite_eq_right hk_notS] at hevk
    simp [hkT] at hevk
    exact hc_ne hevk.symm
  · intro hTS
    obtain ⟨k₀, hk₀T⟩ := hT
    let q : ℤ → ℚ := fun k => if k ∈ T then 1 else 0
    refine ⟨q, 0, 1, ⟨k₀, hTS hk₀T, by simp [q, hk₀T]⟩, ?_⟩
    ext m
    rw [hsum_apply q m]
    simp only [zero_smul, one_smul, zero_add, laurentSumVecℚ_apply, q]
    by_cases hmT : m ∈ T
    · simp [hmT, hTS hmT]
    · simp [hmT]

/-- **Non-affineness of minimal exclusions** (Package C1 "Minimal exclusions"):
Whenever `0 ∉ T` and `2 ≤ T.card`, `T` contains an exponent outside `{0, 1}`, so `laurentSumVecℚ T`
never lies in the affine Laurent span `ℚ · e_0 + ℚ · e_1` (including negative exponents!). -/
theorem laurentSumVecℚ_not_affine_of_two_le_card {T : Finset ℤ}
    (h0T : (0 : ℤ) ∉ T) (hcard : 2 ≤ T.card) :
    (∃ k ∈ T, k ≠ 0 ∧ k ≠ 1) ∧
    ∀ a b : ℚ, laurentSumVecℚ T ≠ a • laurentUnitℚ 0 + b • laurentUnitℚ 1 := by
  have hex : ∃ k ∈ T, k ≠ 0 ∧ k ≠ 1 := by
    by_contra! hall
    have hsub : T ⊆ ({1} : Finset ℤ) := by
      intro k hk
      rw [mem_singleton]
      exact hall k hk (fun e => h0T (e ▸ hk))
    have hc := card_le_card hsub
    rw [card_singleton] at hc
    omega
  refine ⟨hex, fun a b heq => ?_⟩
  obtain ⟨k, hkT, hk0, hk1⟩ := hex
  have hevk := congrArg (fun f : ℤ →₀ ℚ => f k) heq
  simp [laurentUnitℚ, hkT, hk0.symm, hk1.symm] at hevk

/-- Downward-closed simplicial power family `K` on a finite set `V ⊂ ℤ \ {0}` containing `∅` and
all singletons `{k}` (`k ∈ V`) (Package C1 "The finite classification"). -/
def IsEligiblePowerFamily (V : Finset ℤ) (K : Finset (Finset ℤ)) : Prop :=
  (0 : ℤ) ∉ V ∧
  (∀ S ∈ K, S ⊆ V) ∧
  ∅ ∈ K ∧
  (∀ k ∈ V, ({k} : Finset ℤ) ∈ K) ∧
  (∀ S ∈ K, ∀ U : Finset ℤ, U ⊆ S → U ∈ K)

/-- Inclusion-minimal excluded subsets `A = {T ⊆ V : T ∉ K ∧ ∀ U ⊂ T, U ∈ K}`. -/
def minimalExclusions (V : Finset ℤ) (K : Finset (Finset ℤ)) : Finset (Finset ℤ) :=
  (V.powerset \ K).filter (fun T => ∀ U ∈ T.powerset, U ≠ T → U ∈ K)

/-- Prescribed Laurent map supports: `minimalExclusions V K` when nonempty, and one unused
non-affine singleton `{m}` (`m = max 1 (sup_{k ∈ V} |k|) + 1 ≥ 2`) when `K = V.powerset`. -/
def prescribedExclusions (V : Finset ℤ) (K : Finset (Finset ℤ)) : Finset (Finset ℤ) :=
  let A := minimalExclusions V K
  if A.Nonempty then A
  else {{(((max 1 (V.sup Int.natAbs)) + 1 : ℕ) : ℤ)}}

/-- **Antichain & Upward-Closure Reconstruction of `minimalExclusions`** (Package C1):
For every `IsEligiblePowerFamily V K`:
1. Every `T ∈ minimalExclusions V K` satisfies `T ⊆ V`, `0 ∉ T`, and `2 ≤ T.card`;
2. `minimalExclusions V K` is an antichain (`T₁ ⊆ T₂ → T₁ = T₂`);
3. For every `S ⊆ V`, `S ∉ K ↔ ∃ T ∈ minimalExclusions V K, T ⊆ S`. -/
theorem minimalExclusions_spec {V : Finset ℤ} {K : Finset (Finset ℤ)}
    (hK : IsEligiblePowerFamily V K) :
    (∀ T ∈ minimalExclusions V K, T ⊆ V ∧ (0 : ℤ) ∉ T ∧ 2 ≤ T.card) ∧
    (∀ T₁ ∈ minimalExclusions V K, ∀ T₂ ∈ minimalExclusions V K, T₁ ⊆ T₂ → T₁ = T₂) ∧
    (∀ S : Finset ℤ, S ⊆ V → (S ∉ K ↔ ∃ T ∈ minimalExclusions V K, T ⊆ S)) := by
  obtain ⟨h0V, _, hempK, hsingK, hdownK⟩ := hK
  have hT_props : ∀ T ∈ minimalExclusions V K, T ⊆ V ∧ (0 : ℤ) ∉ T ∧ 2 ≤ T.card := by
    intro T hT
    obtain ⟨hsdiff, _⟩ := mem_filter.mp hT
    obtain ⟨hpow, hnotK⟩ := mem_sdiff.mp hsdiff
    have hTV : T ⊆ V := mem_powerset.mp hpow
    have h0T : (0 : ℤ) ∉ T := fun h0 => h0V (hTV h0)
    have hcard2 : 2 ≤ T.card := by
      by_contra hlt2
      have hle1 : T.card ≤ 1 := by omega
      rcases Nat.eq_zero_or_pos T.card with hc0 | hc1
      · rw [card_eq_zero.mp hc0] at hnotK
        exact hnotK hempK
      · have hc_eq1 : T.card = 1 := by omega
        obtain ⟨k, rfl⟩ := card_eq_one.mp hc_eq1
        exact hnotK (hsingK k (hTV (mem_singleton_self k)))
    exact ⟨hTV, h0T, hcard2⟩
  have hanti : ∀ T₁ ∈ minimalExclusions V K, ∀ T₂ ∈ minimalExclusions V K, T₁ ⊆ T₂ → T₁ = T₂ := by
    intro T₁ hT₁ T₂ hT₂ h12
    by_contra hne
    have hnotK₁ : T₁ ∉ K := (mem_sdiff.mp (mem_filter.mp hT₁).1).2
    have hmin₂ := (mem_filter.mp hT₂).2
    exact hnotK₁ (hmin₂ T₁ (mem_powerset.mpr h12) hne)
  have hrecon : ∀ S : Finset ℤ, S ⊆ V → (S ∉ K ↔ ∃ T ∈ minimalExclusions V K, T ⊆ S) := by
    intro S hSV
    constructor
    · intro hnotK
      let Bad := S.powerset.filter (fun U => U ∉ K)
      have hBad_ne : Bad.Nonempty := ⟨S, mem_filter.mpr ⟨mem_powerset.mpr Subset.rfl, hnotK⟩⟩
      obtain ⟨T, hT_Bad, hT_min_card⟩ :=
        exists_min_image Bad Finset.card hBad_ne
      obtain ⟨hT_powS, hT_notK⟩ := mem_filter.mp hT_Bad
      have hTS : T ⊆ S := mem_powerset.mp hT_powS
      have hTV : T ⊆ V := hTS.trans hSV
      refine ⟨T, mem_filter.mpr ⟨mem_sdiff.mpr ⟨mem_powerset.mpr hTV, hT_notK⟩, ?_⟩, hTS⟩
      intro U hU_powT hUT
      have hUT_sub : U ⊆ T := mem_powerset.mp hU_powT
      have hcard_lt : U.card < T.card :=
        card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨hUT_sub, hUT⟩)
      by_contra hU_notK
      have hU_Bad : U ∈ Bad := mem_filter.mpr ⟨mem_powerset.mpr (hUT_sub.trans hTS), hU_notK⟩
      exact not_le_of_gt hcard_lt (hT_min_card U hU_Bad)
    · rintro ⟨T, hT_min, hTS⟩ hSK
      have hT_notK : T ∉ K := (mem_sdiff.mp (mem_filter.mp hT_min).1).2
      exact hT_notK (hdownK S hSK T hTS)
  exact ⟨hT_props, hanti, hrecon⟩

/-- **Combined Multi-Space Union Classification Theorem** (Package C1 main algebraic theorem):
For any `IsEligiblePowerFamily V K` and any subset `S ⊆ V`, `S` is **excluded** (`S ∉ K`) if and
only if there exists `T ∈ prescribedExclusions V K` and a nonzero `w : ℤ →₀ ℤ` supported in `S`
lying in `ℤ · e_0 + ℤ · v_T` (including the all-allowed case `K = V.powerset`, where
`prescribedExclusions V K` uses the single unused degree-`≥ 2` monomial `t^m`). -/
theorem ineligible_iff_hits_prescribed_laurent_spaces {V : Finset ℤ} {K : Finset (Finset ℤ)}
    (hK : IsEligiblePowerFamily V K) {S : Finset ℤ} (hSV : S ⊆ V) :
    (prescribedExclusions V K).Nonempty ∧
    (S ∉ K ↔
      ∃ T ∈ prescribedExclusions V K,
        ∃ (a c : ℤ) (w : ℤ →₀ ℤ),
          w ≠ 0 ∧ w.support ⊆ S ∧ w = a • laurentUnitℤ 0 + c • laurentSumVecℤ T) := by
  obtain ⟨hT_props, _, hrecon⟩ := minimalExclusions_spec hK
  have h0S : (0 : ℤ) ∉ S := fun h0 => hK.1 (hSV h0)
  let A := minimalExclusions V K
  unfold prescribedExclusions
  by_cases hAne : A.Nonempty
  · rw [ite_eq_left hAne]
    refine ⟨hAne, ?_⟩
    rw [hrecon S hSV]
    constructor
    · rintro ⟨T, hTA, hTS⟩
      obtain ⟨_, h0T, hcard2⟩ := hT_props T hTA
      have hT_ne : T.Nonempty := card_pos.mp (by omega)
      exact ⟨T, hTA, (laurent_support_equiv_int h0S h0T hT_ne).mpr hTS⟩
    · rintro ⟨T, hTA, hex⟩
      obtain ⟨_, h0T, hcard2⟩ := hT_props T hTA
      have hT_ne : T.Nonempty := card_pos.mp (by omega)
      exact ⟨T, hTA, (laurent_support_equiv_int h0S h0T hT_ne).mp hex⟩
  · rw [ite_eq_right hAne]
    let m : ℤ := (((max 1 (V.sup Int.natAbs)) + 1 : ℕ) : ℤ)
    have hm_notV : m ∉ V := by
      intro hmV
      have hsup : m.natAbs ≤ V.sup Int.natAbs := le_sup (f := Int.natAbs) hmV
      have hm_abs : m.natAbs = max 1 (V.sup Int.natAbs) + 1 := by
        dsimp [m]; rfl
      omega
    have h0m : (0 : ℤ) ∉ ({m} : Finset ℤ) := by
      rw [mem_singleton]; dsimp [m]; omega
    refine ⟨singleton_nonempty _, ?_⟩
    rw [hrecon S hSV]
    have hA_emp : minimalExclusions V K = ∅ := not_nonempty_iff_eq_empty.mp hAne
    rw [hA_emp]
    simp only [notMem_empty, false_and, exists_false, mem_singleton, exists_eq_left, false_iff,
      not_exists]
    intro a c w
    rintro ⟨hw_ne, hw_supp, hw_eq⟩
    have hsub := (laurent_support_equiv_int h0S h0m (singleton_nonempty m)).mp
      ⟨a, c, w, hw_ne, hw_supp, hw_eq⟩
    exact hm_notV (hSV (hsub (mem_singleton_self m)))

/-- **Concrete C1 Hidden-Triple Control (`V = {1, 2, 3}`, `f(t) = t + t^2 + t^3`)**:
Every pair `{1, 2}`, `{1, 3}`, `{2, 3}` avoids `ℤ · e_0 + ℤ · (e_1 + e_2 + e_3)`, while the triple
`{1, 2, 3}` hits it. -/
theorem c1_triple_1_2_3_control :
    let T : Finset ℤ := {1, 2, 3}
    (∀ P ∈ ({{1, 2}, {1, 3}, {2, 3}} : Finset (Finset ℤ)),
      ¬ ∃ (a c : ℤ) (w : ℤ →₀ ℤ),
          w ≠ 0 ∧ w.support ⊆ P ∧ w = a • laurentUnitℤ 0 + c • laurentSumVecℤ T) ∧
    (∃ (a c : ℤ) (w : ℤ →₀ ℤ),
      w ≠ 0 ∧ w.support ⊆ T ∧ w = a • laurentUnitℤ 0 + c • laurentSumVecℤ T) := by
  intro T
  have h0T : (0 : ℤ) ∉ T := by decide
  have hT_ne : T.Nonempty := ⟨1, by decide⟩
  refine ⟨?_, (laurent_support_equiv_int h0T h0T hT_ne).mpr Subset.rfl⟩
  intro P hP
  have h0P : (0 : ℤ) ∉ P := by
    simp only [mem_insert, mem_singleton] at hP
    rcases hP with rfl | rfl | rfl <;> decide
  rw [laurent_support_equiv_int h0P h0T hT_ne]
  simp only [mem_insert, mem_singleton] at hP
  rcases hP with rfl | rfl | rfl <;> decide

/-- **Concrete C1 Five-Exponent Overlapping Minimal-Exclusions Control (Union vs. Joint Span)**
(`notes/phase95/Hidden/README.md` "Examples"):
With `V = {-2, -1, 1, 2, 3}` and minimal exclusions `T₁ = {-2, 1}`, `T₂ = {-2, -1, 2}`,
`T₃ = {-1, 1, 3}`, the subset `S = {-1, 1, 2}` avoids **each** 2D space `ℤ · e_0 + ℤ · v_{T_i}`
individually (so `S` is eligible!), **yet** `w = e_{-1} - e_1 + e_2` is a nonzero vector supported
on `S` lying in the **sum** `ℤ · v_{T₂} + ℤ · v_{T₁}` (`w = v_{T₂} - v_{T₁}`). -/
theorem c1_five_exponent_overlap_span_contrast :
    let T₁ : Finset ℤ := {-2, 1}
    let T₂ : Finset ℤ := {-2, -1, 2}
    let T₃ : Finset ℤ := {-1, 1, 3}
    let S : Finset ℤ := {-1, 1, 2}
    (∀ T ∈ ({T₁, T₂, T₃} : Finset (Finset ℤ)),
      ¬ ∃ (a c : ℤ) (w : ℤ →₀ ℤ),
          w ≠ 0 ∧ w.support ⊆ S ∧ w = a • laurentUnitℤ 0 + c • laurentSumVecℤ T) ∧
    (let w : ℤ →₀ ℤ := laurentSumVecℤ T₂ - laurentSumVecℤ T₁
     w ≠ 0 ∧ w.support = S ∧ w = (1 : ℤ) • laurentSumVecℤ T₂ + (-1 : ℤ) • laurentSumVecℤ T₁) := by
  intro T₁ T₂ T₃ S
  have h0S : (0 : ℤ) ∉ S := by decide
  refine ⟨?_, ?_⟩
  · intro T hT
    simp only [mem_insert, mem_singleton] at hT
    rcases hT with rfl | rfl | rfl
    · rw [laurent_support_equiv_int h0S (by decide) ⟨-2, by decide⟩]; decide
    · rw [laurent_support_equiv_int h0S (by decide) ⟨-2, by decide⟩]; decide
    · rw [laurent_support_equiv_int h0S (by decide) ⟨-1, by decide⟩]; decide
  · dsimp only
    let w : ℤ →₀ ℤ := laurentSumVecℤ T₂ - laurentSumVecℤ T₁
    have hw_ne : w ≠ 0 := by
      intro hz
      have := congrArg (fun f : ℤ →₀ ℤ => f 2) hz
      dsimp [w] at this
      simp [T₁, T₂] at this
    have hw_supp : w.support = S := by
      ext k
      rw [Finsupp.mem_support_iff]
      change (laurentSumVecℤ T₂ k - laurentSumVecℤ T₁ k) ≠ 0 ↔ k ∈ S
      simp only [laurentSumVecℤ_apply]
      by_cases hk2 : k = -2
      · subst hk2; decide
      · by_cases hkn1 : k = -1
        · subst hkn1; decide
        · by_cases hk1 : k = 1
          · subst hk1; decide
          · by_cases hk2p : k = 2
            · subst hk2p; decide
            · have hnT₁ : k ∉ T₁ := by simp [T₁, hk2, hk1]
              have hnT₂ : k ∉ T₂ := by simp [T₂, hk2, hkn1, hk2p]
              have hnS : k ∉ S := by simp [S, hkn1, hk1, hk2p]
              simp [hnT₁, hnT₂, hnS]
    exact ⟨hw_ne, hw_supp, by simp [sub_eq_add_neg]⟩

/-- **Real `zpow`-Tuple Joint-Normality Obstruction Bridge** (Package C1 "Realization", separated
from GF-676 real-existence):
If `2 ≤ b`, `e : Fin D → ℤ` is an injective tuple of integer exponents whose image contains a
nonempty set `T` (`T ⊆ univ.image e`), and `x : ℝ` satisfies `¬ NormalIn b (∑ k ∈ T, x ^ k)`, then
`¬ JointUniform b (fun i : Fin D => x ^ (e i))`. -/
theorem not_jointUniform_zpow_of_excluded_subset {b D : ℕ} (hb : 2 ≤ b)
    {e : Fin D → ℤ} (he_inj : Function.Injective e)
    {T : Finset ℤ} (hT_ne : T.Nonempty) (hT_sub : T ⊆ univ.image e)
    {x : ℝ} (hfail : ¬ NormalIn b (∑ k ∈ T, x ^ k)) :
    ¬ JointUniform b (fun i : Fin D => x ^ (e i)) := by
  let t : Fin D → ℤ := fun i => if e i ∈ T then 1 else 0
  obtain ⟨k₀, hk₀T⟩ := hT_ne
  obtain ⟨i₀, _, rfl⟩ := mem_image.mp (hT_sub hk₀T)
  have ht_ne : t ≠ 0 := by
    intro hz
    have := congrFun hz i₀
    simp [t, hk₀T] at this
  have hcomb : (∑ i : Fin D, (t i : ℝ) * x ^ (e i)) = ∑ k ∈ T, x ^ k := by
    dsimp [t]
    have hfilt : (∑ i : Fin D, ((if e i ∈ T then (1 : ℤ) else 0 : ℤ) : ℝ) * x ^ (e i)) =
        ∑ i ∈ univ.filter (fun i : Fin D => e i ∈ T), x ^ (e i) := by
      rw [Finset.sum_filter]
      refine sum_congr rfl fun i _ => by split_ifs <;> simp
    rw [hfilt]
    refine sum_bij (fun (i : Fin D) _ => e i)
      (fun i hi => (mem_filter.mp hi).2)
      (fun i₁ _ i₂ _ heq => he_inj heq)
      (fun k hk => by
        obtain ⟨i, _, rfl⟩ := mem_image.mp (hT_sub hk)
        exact ⟨i, mem_filter.mpr ⟨mem_univ i, hk⟩, rfl⟩)
      (fun _ _ => rfl)
  exact not_jointUniform_of_not_normal_comb hb ht_ne hcomb hfail

/-- **Invalid-vertex control (1) — Exponent zero**:
For any `x ≠ 0` (`x ^ (0 : ℤ) = 1 ∈ ℚ`) and any tuple `e : Fin D → ℤ` with `e i₀ = 0`,
`(fun i => x ^ (e i))` fails `JointUniform b` in **every** base `b ≥ 2`. -/
theorem not_jointUniform_zpow_of_zero_exp {b D : ℕ} (hb : 2 ≤ b)
    {e : Fin D → ℤ} {i₀ : Fin D} (he0 : e i₀ = 0)
    {x : ℝ} (_hx : x ≠ 0) :
    ¬ JointUniform b (fun i : Fin D => x ^ (e i)) := by
  let t : Fin D → ℤ := fun i => if i = i₀ then 1 else 0
  have ht_ne : t ≠ 0 := by intro hz; have := congrFun hz i₀; simp [t] at this
  have hcomb : (∑ i : Fin D, (t i : ℝ) * x ^ (e i)) = ((1 : ℚ) : ℝ) := by
    rw [Finset.sum_eq_single i₀]
    · simp [t, he0]
    · intro i _ hne; simp [t, hne]
    · intro hnot; exact (hnot (mem_univ i₀)).elim
  exact not_jointUniform_of_rat_linear_comb hb ht_ne 1 hcomb

/-- **Invalid-vertex control (2) — Duplicate exponent**:
For any `x : ℝ` and any tuple `e : Fin D → ℤ` with `i₁ ≠ i₂` and `e i₁ = e i₂`, the difference
combination `x^(e i₁) - x^(e i₂) = 0 ∈ ℚ` obstructs `JointUniform b` in **every** base `b ≥ 2`. -/
theorem not_jointUniform_zpow_of_duplicate_exp {b D : ℕ} (hb : 2 ≤ b)
    {e : Fin D → ℤ} {i₁ i₂ : Fin D} (hne : i₁ ≠ i₂) (heq : e i₁ = e i₂) (x : ℝ) :
    ¬ JointUniform b (fun i : Fin D => x ^ (e i)) := by
  let t : Fin D → ℤ := fun i => if i = i₁ then 1 else if i = i₂ then -1 else 0
  have ht_ne : t ≠ 0 := by intro hz; have := congrFun hz i₁; simp [t] at this
  have hcomb : (∑ i : Fin D, (t i : ℝ) * x ^ (e i)) = ((0 : ℚ) : ℝ) := by
    rw [← add_sum_erase univ _ (mem_univ i₁),
        ← add_sum_erase (univ.erase i₁) _ (mem_erase.mpr ⟨hne.symm, mem_univ i₂⟩)]
    have hrest : (∑ i ∈ (univ.erase i₁).erase i₂, (t i : ℝ) * x ^ (e i)) = 0 := by
      refine sum_eq_zero fun i hi => ?_
      have h2 : i ≠ i₂ := (mem_erase.mp hi).1
      have h1 : i ≠ i₁ := (mem_erase.mp (mem_erase.mp hi).2).1
      simp [t, h1, h2]
    rw [hrest, add_zero]
    simp [t, hne.symm, heq]
  exact not_jointUniform_of_rat_linear_comb hb ht_ne 0 hcomb

end NormalityChecker.Phase95Order
