module

public import NormalityChecker.Phase96SlotScheduler
public import Mathlib.Analysis.SpecialFunctions.Log.Base
public import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-!
# Phase 96 Package H — Abstract Finite Output-Set Description Cost, Literal-Winner Sandwich, Rate Transfer & Uniform Lower-Tail Union Bound (`Phase96DescriptionCost`)

Kernel-verified formalization of Priorities 2 and 3 (A2 lower-tail core) of Phase 96 Package H
(`docs/phase96-dispatch.md` §H1–H3; `notes/phase96/Description/README.md` §§1–4, 7–8;
`notes/phase96/Resources/README.md` §§1–3, 6–7; `notes/phase96/BinarySearch/README.md` §2):

1. **Exact binary program enumeration and finite output-set cardinality bounds (`Description/README.md` §§2, 7, 8)**:
   - Finite sets `programsOfLen n` (`card = 2 ^ n`) and `programsOfLenLe L` (`card = 2 ^ (L + 1) - 1 < 2 ^ (L + 1)`).
   - Abstract single-output (`optionOutputs f L`) and `k`-output list-machine (`listOutputs`) caps
     `≤ 2 ^ (L + 1) - 1 ≤ 2 ^ (L + 1)` and `≤ k * (2 ^ (L + 1) - 1) ≤ k * 2 ^ (L + 1)`.

2. **Abstract finite description-machine interface, literal-copy sandwich & order-to-description
   transfer (`Description/README.md` §§1–2, 7–8; `Resources/README.md` §§1, 6; `BinarySearch/README.md` §2)**:
   - Abstract `DescriptionMachine` (`(N, p) ↦ Option MachineRun`), `plainEval`, `timedEval`,
     `plainOutputs`, `timedOutputs`, cumulative persistent-horizon output unions
     `cumulativePlainOutputs` / `cumulativeTimedOutputs` (`card ≤ M * (2 ^ (L + 1) - 1)`), and
     output-writing step floor `ChargesOutputBits` (proving that budgets `< bitLen b` cannot emit `b`).
     Universal Turing machine tape semantics, primitive recursion of bounded simulation, halting
     undecidability, and Hennie–Stearns `O(T log T)` simulation overhead remain explicit paper
     premises (`notes/phase96/Formal/README.md`).
   - Unrestricted (`plainDescCost`) and clock-bounded (`timedDescCost`) minima in `ℕ∞`, exact
     finite-cutoff hit/void characterizations, clock & predicate monotonicities, and additive
     compiler/interpreter simulation inequality `timedDescCost U (h ∘ t) ≤ timedDescCost V t + d`.
   - `LiteralBranch` specification (inhabited by executable `referenceLiteralMachine` with
     `c_lit = 1` and `stepBound N b = bitLen b + 2`), proving the **successful-code vs.
     literal-winner inequality** `C_x(N, ε) ≤ C_x^t(N, ε) ≤ bitLen b + c_lit` whenever `b ≥ 2` fails
     and `lit.stepBound N b ≤ t N`, plus the exact rank-to-base carry law
     `bitLen (J + 1) = bitLen J + 1 ↔ ∃ k ≥ 1, J + 1 = 2 ^ k`.
   - **Order-to-description transfer** (`CompiledOrderDecoder`, `tailBitsAfterLeadingOne`): stripping
     the leading `1` of trial index `j ≥ 1` encodes `L j` in `Nat.log2 j + c_ord` bits, transferring
     `trialIndex ≤ J` (or `persistentTrialIndex ≤ J`) to `timedDescCost ≤ Nat.log2 J + c_ord`.

3. **Repaired-order-from-descriptions & master pointwise/measure-theoretic rate transfers
   (`Description/README.md` §2; `Resources/README.md` §§2–3)**:
   - Eight named discrepancy description-cost functionals (`plain*Cost` and `timed*Cost` across
     `PE, E, PS, S`), complete four-scan dominance chain `C_PE ≤ C_E ≤ C_S` and `C_PE ≤ C_PS ≤ C_S`,
     tolerance monotonicity, and a concrete witness showing why persistent description cost need not
     be monotone in input horizon `N`.
   - B1 repaired machine orders `timedMachineOrder U t` and `plainMachineOrder U` connecting
     `Phase96SlotScheduler.slotRepairedOrder` to `Phase95Order`: finite rank bound
     `J < 2 ^ (c + 2 * Nat.log2 N + 4)`, pointwise deterministic `liminf` transfer
     `liminf C_x^t(N, ε) / N ≥ lam / ln 2` (kernel-verifying B1 Eq. (2) from GF-686 on
     `timedMachineOrder U t`), pointwise literal `limsup` transfer, **unconditional measure-theoretic
     lower description-cost law** (`ae_subexponential_plain_and_timed_descCost_lower_law`), and
     **simultaneous all-adequate-clocks two-sided convergence law**
     (`ae_subexponential_plain_and_timed_descCost_twoSided_law`, under `UpperTaperTestHypothesis`).

4. **Uniform lower-tail union estimate (A2 core — `Description/README.md` §4 Eq. (2)–(3), §8 item 3)**:
   - `measure_biUnion_candidate_failures_le` and `prob_biUnion_candidate_failures_le`: for any finite
     candidate set `S` with `S.card ≤ 2 ^ (⌊log_2 h_N - u⌋₊ + 1)` (`0 ≤ log_2 h_N - u`, or directly
     `(S.card : ℝ) ≤ 2 * h_N * 2 ^ (-u)`), small-base exception measure `≤ E_small`, and uniform
     per-base failure measure `≤ C / h_N` on `S \ S_small`, `μ(⋃ b ∈ S, G_b) ≤ 2 C · 2^(-u) + E_small`.
   - Direct `plainDescCost` and `timedDescCost` lower-tail bounds valid across **all** real shifts
     `u : ℝ` (handling negative cutoffs `log_2 h_N - u < 0` cleanly as empty events).
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory
open scoped Topology ENNReal
open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
open NormalityChecker.Phase95Order

namespace NormalityChecker.Phase96Cost

/-! ## 1. Finite Binary Program Enumeration & Exact Output-Set Cardinality (`2^(L + 1) - 1`) -/

/-- Exact finite set of all binary programs `p : List Bool` of length `n`. -/
def programsOfLen : ℕ → Finset Program
  | 0 => {[]}
  | n + 1 =>
      (programsOfLen n).image (fun p => false :: p) ∪
        (programsOfLen n).image (fun p => true :: p)

/-- Exact finite set of all binary programs `p : List Bool` of length `≤ L`. -/
def programsOfLenLe (L : ℕ) : Finset Program :=
  (range (L + 1)).biUnion programsOfLen

theorem mem_programsOfLen_iff (n : ℕ) (p : Program) :
    p ∈ programsOfLen n ↔ p.length = n := by
  induction n generalizing p with
  | zero =>
    simp [programsOfLen]
  | succ n ih =>
    unfold programsOfLen
    rw [mem_union, mem_image, mem_image]
    cases p with
    | nil => simp
    | cons b tl =>
      cases b <;> simp [ih]

theorem card_programsOfLen (n : ℕ) :
    (programsOfLen n).card = 2 ^ n := by
  induction n with
  | zero => simp [programsOfLen]
  | succ n ih =>
    unfold programsOfLen
    have hdisj : Disjoint
        ((programsOfLen n).image (fun p => false :: p))
        ((programsOfLen n).image (fun p => true :: p)) := by
      rw [disjoint_left]
      intro q hq1 hq2
      obtain ⟨p1, _, rfl⟩ := mem_image.mp hq1
      obtain ⟨p2, _, heq⟩ := mem_image.mp hq2
      simp at heq
    have hinjF : Function.Injective (fun p : Program => false :: p) := fun _ _ h => by simpa using h
    have hinjT : Function.Injective (fun p : Program => true :: p) := fun _ _ h => by simpa using h
    rw [card_union_of_disjoint hdisj,
        card_image_of_injective _ hinjF,
        card_image_of_injective _ hinjT,
        ih, pow_succ]
    omega

theorem disjoint_programsOfLen {m n : ℕ} (hmn : m ≠ n) :
    Disjoint (programsOfLen m) (programsOfLen n) := by
  rw [disjoint_left]
  intro p hpm hpn
  rw [mem_programsOfLen_iff] at hpm hpn
  exact hmn (hpm.symm.trans hpn)

theorem mem_programsOfLenLe_iff (L : ℕ) (p : Program) :
    p ∈ programsOfLenLe L ↔ p.length ≤ L := by
  unfold programsOfLenLe
  rw [mem_biUnion]
  constructor
  · rintro ⟨n, hn, hmem⟩
    rw [mem_programsOfLen_iff] at hmem
    have := mem_range.mp hn
    omega
  · intro hle
    exact ⟨p.length, mem_range.mpr (by omega), (mem_programsOfLen_iff _ _).mpr rfl⟩

theorem programsOfLenLe_mono {L₁ L₂ : ℕ} (hL : L₁ ≤ L₂) :
    programsOfLenLe L₁ ⊆ programsOfLenLe L₂ := by
  intro p hp
  rw [mem_programsOfLenLe_iff] at hp ⊢
  exact hp.trans hL

private lemma geom_two_sum_add_one (L : ℕ) :
    (∑ n ∈ range (L + 1), 2 ^ n) + 1 = 2 ^ (L + 1) := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [sum_range_succ, pow_succ (2 : ℕ) (L + 1)]
    omega

/-- **Exact finite program count through length `L`** (`Description/README.md` §§2, 8 item 1):
`(programsOfLenLe L).card = 2 ^ (L + 1) - 1 < 2 ^ (L + 1)`. -/
theorem card_programsOfLenLe (L : ℕ) :
    (programsOfLenLe L).card = 2 ^ (L + 1) - 1 ∧
    (programsOfLenLe L).card < 2 ^ (L + 1) := by
  unfold programsOfLenLe
  have hpw : Set.PairwiseDisjoint (range (L + 1) : Set ℕ) programsOfLen :=
    fun _ _ _ _ hne => disjoint_programsOfLen hne
  rw [card_biUnion hpw]
  have hsum : ∑ n ∈ range (L + 1), (programsOfLen n).card = ∑ n ∈ range (L + 1), 2 ^ n :=
    sum_congr rfl fun n _ => card_programsOfLen n
  rw [hsum]
  have hg := geom_two_sum_add_one L
  omega

/-- Finite output set of an arbitrary optional program evaluator `f : Program → Option ℕ` on
programs of length `≤ L`. -/
def optionOutputs (f : Program → Option ℕ) (L : ℕ) : Finset ℕ :=
  (programsOfLenLe L).biUnion (fun p =>
    match f p with
    | some b => {b}
    | none => ∅)

theorem mem_optionOutputs_iff (f : Program → Option ℕ) (L b : ℕ) :
    b ∈ optionOutputs f L ↔ ∃ p : Program, p.length ≤ L ∧ f p = some b := by
  unfold optionOutputs
  rw [mem_biUnion]
  constructor
  · rintro ⟨p, hp, hb⟩
    rw [mem_programsOfLenLe_iff] at hp
    cases hfp : f p with
    | none => rw [hfp] at hb; simp at hb
    | some b' =>
      rw [hfp, mem_singleton] at hb
      exact ⟨p, hp, hb ▸ hfp⟩
  · rintro ⟨p, hp, hfp⟩
    refine ⟨p, (mem_programsOfLenLe_iff L p).mpr hp, ?_⟩
    rw [hfp]
    exact mem_singleton_self b

/-- Abstract single-output cardinality bound (`Description/README.md` §8 item 1):
without assuming injectivity or decidable halting, `(optionOutputs f L).card ≤ 2 ^ (L + 1) - 1 < 2 ^ (L + 1)`. -/
theorem card_optionOutputs_le (f : Program → Option ℕ) (L : ℕ) :
    (optionOutputs f L).card ≤ 2 ^ (L + 1) - 1 ∧
    (optionOutputs f L).card < 2 ^ (L + 1) ∧
    (optionOutputs f L).card ≤ 2 ^ (L + 1) := by
  obtain ⟨hcard_eq, hcard_lt⟩ := card_programsOfLenLe L
  have hle : (optionOutputs f L).card ≤ (programsOfLenLe L).card := by
    unfold optionOutputs
    refine card_biUnion_le.trans ?_
    calc
      (∑ p ∈ programsOfLenLe L,
          (match f p with | some b => ({b} : Finset ℕ) | none => ∅).card)
          ≤ ∑ _p ∈ programsOfLenLe L, 1 := by
        refine sum_le_sum fun p _ => ?_
        cases f p <;> simp
      _ = (programsOfLenLe L).card := by simp
  exact ⟨hle.trans_eq hcard_eq, lt_of_le_of_lt hle hcard_lt, (lt_of_le_of_lt hle hcard_lt).le⟩

/-- Abstract `k`-output list-machine cardinality bound (`Description/README.md` §7):
if each program `p` (`|p| ≤ L`) produces at most `k` candidate bases, the union has size
`≤ k * (2 ^ (L + 1) - 1) ≤ k * 2 ^ (L + 1)`. -/
theorem card_listOutputs_le (g : Program → Finset ℕ) (L k : ℕ)
    (hk : ∀ p : Program, p.length ≤ L → (g p).card ≤ k) :
    ((programsOfLenLe L).biUnion g).card ≤ k * (2 ^ (L + 1) - 1) ∧
    ((programsOfLenLe L).biUnion g).card ≤ k * 2 ^ (L + 1) := by
  obtain ⟨hcard_eq, hcard_lt⟩ := card_programsOfLenLe L
  have h1 : ((programsOfLenLe L).biUnion g).card ≤ k * (programsOfLenLe L).card := by
    refine card_biUnion_le.trans ?_
    calc
      ∑ p ∈ programsOfLenLe L, (g p).card
          ≤ ∑ _p ∈ programsOfLenLe L, k :=
        sum_le_sum fun p hp => hk p ((mem_programsOfLenLe_iff L p).mp hp)
      _ = (programsOfLenLe L).card * k := by simp
      _ = k * (programsOfLenLe L).card := Nat.mul_comm _ _
  rw [hcard_eq] at h1
  exact ⟨h1, h1.trans (Nat.mul_le_mul_left k (by omega))⟩

/-! ## 2. Abstract Description-Machine Interface, Literal-Copy Sandwich & Order-to-Description Transfer -/

/-- Outcome of a halting computation: output candidate `base : ℕ` and elapsed bit `steps : ℕ`. -/
structure MachineRun where
  base : ℕ
  steps : ℕ
  deriving DecidableEq

/-- Abstract partial description machine `U(p, N)` taking auxiliary positive integer `N : ℕ` and
binary program `p : List Bool`, returning `some ⟨base, steps⟩` on halting runs and `none` otherwise.

**Scope boundary:** Concrete universal Turing machine tape semantics, primitive-recursive bounded
step simulation, halting undecidability, and Hennie–Stearns `O(T log T)` tape reduction remain on
paper (`notes/phase96/Formal/README.md`). -/
structure DescriptionMachine where
  run : ℕ → Program → Option MachineRun

/-- Unrestricted valid-base evaluator (`some b` iff `U` halts with integer base `b ≥ 2`). -/
def DescriptionMachine.plainEval (U : DescriptionMachine) (N : ℕ) (p : Program) : Option ℕ :=
  match U.run N p with
  | some r => if 2 ≤ r.base then some r.base else none
  | none => none

/-- Clock-bounded valid-base evaluator (`some b` iff `U` halts in `≤ budget` steps with `b ≥ 2`). -/
def DescriptionMachine.timedEval (U : DescriptionMachine) (budget N : ℕ) (p : Program) :
    Option ℕ :=
  match U.run N p with
  | some r => if 2 ≤ r.base ∧ r.steps ≤ budget then some r.base else none
  | none => none

/-- Predetermined finite set `S_L(N)` of valid bases `≥ 2` output by `U` on input `N` from programs
of length `≤ L` without a step cap. -/
def plainOutputs (U : DescriptionMachine) (N L : ℕ) : Finset ℕ :=
  optionOutputs (U.plainEval N) L

/-- Finite set of valid bases `≥ 2` output by `U` on input `N` within `budget` steps from programs
of length `≤ L`. -/
def timedOutputs (U : DescriptionMachine) (budget N L : ℕ) : Finset ℕ :=
  optionOutputs (U.timedEval budget N) L

/-- Cumulative persistent-horizon output union `⋃_{1 ≤ N ≤ M} plainOutputs U N L`
(`Description/README.md` §2). -/
def cumulativePlainOutputs (U : DescriptionMachine) (M L : ℕ) : Finset ℕ :=
  (Icc 1 M).biUnion (fun N => plainOutputs U N L)

/-- Cumulative timed persistent-horizon output union `⋃_{1 ≤ N ≤ M} timedOutputs U (t N) N L`
(`Resources/README.md` §4). -/
def cumulativeTimedOutputs (U : DescriptionMachine) (t : ℕ → ℕ) (M L : ℕ) : Finset ℕ :=
  (Icc 1 M).biUnion (fun N => timedOutputs U (t N) N L)

theorem plainEval_two_le {U : DescriptionMachine} {N b : ℕ} {p : Program}
    (h : U.plainEval N p = some b) :
    2 ≤ b := by
  unfold DescriptionMachine.plainEval at h
  cases hrun : U.run N p with
  | none => rw [hrun] at h; simp at h
  | some r =>
    rw [hrun] at h
    dsimp only at h
    split_ifs at h with hr2
    simp only [Option.some.injEq] at h
    omega

theorem timedEval_two_le_and_plainEval {U : DescriptionMachine} {budget N b : ℕ} {p : Program}
    (h : U.timedEval budget N p = some b) :
    2 ≤ b ∧ U.plainEval N p = some b := by
  unfold DescriptionMachine.timedEval at h
  unfold DescriptionMachine.plainEval
  cases hrun : U.run N p with
  | none => rw [hrun] at h; simp at h
  | some r =>
    rw [hrun] at h
    dsimp only at h ⊢
    split_ifs at h with hcond
    simp only [Option.some.injEq] at h
    subst h
    rw [ite_eq_left hcond.1]
    exact ⟨hcond.1, rfl⟩

theorem timedEval_mono_budget {U : DescriptionMachine} {budget₁ budget₂ N b : ℕ} {p : Program}
    (hbud : budget₁ ≤ budget₂) (h : U.timedEval budget₁ N p = some b) :
    U.timedEval budget₂ N p = some b := by
  unfold DescriptionMachine.timedEval at h ⊢
  cases hrun : U.run N p with
  | none => rw [hrun] at h; simp at h
  | some r =>
    rw [hrun] at h
    dsimp only at h ⊢
    split_ifs at h with hcond
    simp only [Option.some.injEq] at h
    subst h
    have hcond2 : 2 ≤ r.base ∧ r.steps ≤ budget₂ := ⟨hcond.1, hcond.2.trans hbud⟩
    rw [ite_eq_left hcond2]

/-- Output-set membership, base validity `≥ 2`, monotonicity, and `2 ^ (L + 1) - 1` cardinality
bounds for `plainOutputs`, `timedOutputs`, and cumulative horizon unions. -/
theorem outputs_properties_and_card_bounds (U : DescriptionMachine) (budget N M L : ℕ)
    (t : ℕ → ℕ) :
    (∀ b ∈ plainOutputs U N L, 2 ≤ b ∧ ∃ p : Program, p.length ≤ L ∧ U.plainEval N p = some b) ∧
    (∀ b ∈ timedOutputs U budget N L,
      2 ≤ b ∧ ∃ p : Program, p.length ≤ L ∧ U.timedEval budget N p = some b) ∧
    timedOutputs U budget N L ⊆ plainOutputs U N L ∧
    (∀ budget' ≥ budget, timedOutputs U budget N L ⊆ timedOutputs U budget' N L) ∧
    (∀ L' ≥ L, plainOutputs U N L ⊆ plainOutputs U N L' ∧
      timedOutputs U budget N L ⊆ timedOutputs U budget N L') ∧
    (plainOutputs U N L).card ≤ 2 ^ (L + 1) - 1 ∧
    (plainOutputs U N L).card ≤ 2 ^ (L + 1) ∧
    (timedOutputs U budget N L).card ≤ 2 ^ (L + 1) - 1 ∧
    (timedOutputs U budget N L).card ≤ 2 ^ (L + 1) ∧
    (cumulativePlainOutputs U M L).card ≤ M * (2 ^ (L + 1) - 1) ∧
    (cumulativeTimedOutputs U t M L).card ≤ M * (2 ^ (L + 1) - 1) := by
  have hp_mem : ∀ b ∈ plainOutputs U N L,
      2 ≤ b ∧ ∃ p : Program, p.length ≤ L ∧ U.plainEval N p = some b := by
    intro b hb
    obtain ⟨p, hpL, hev⟩ := (mem_optionOutputs_iff _ L b).mp hb
    exact ⟨plainEval_two_le hev, p, hpL, hev⟩
  have ht_mem : ∀ b ∈ timedOutputs U budget N L,
      2 ≤ b ∧ ∃ p : Program, p.length ≤ L ∧ U.timedEval budget N p = some b := by
    intro b hb
    obtain ⟨p, hpL, hev⟩ := (mem_optionOutputs_iff _ L b).mp hb
    exact ⟨(timedEval_two_le_and_plainEval hev).1, p, hpL, hev⟩
  have ht_sub_p : timedOutputs U budget N L ⊆ plainOutputs U N L := by
    intro b hb
    obtain ⟨_, p, hpL, hev⟩ := ht_mem b hb
    exact (mem_optionOutputs_iff _ L b).mpr ⟨p, hpL, (timedEval_two_le_and_plainEval hev).2⟩
  have ht_mono_b : ∀ budget' ≥ budget, timedOutputs U budget N L ⊆ timedOutputs U budget' N L := by
    intro budget' hbb b hb
    obtain ⟨_, p, hpL, hev⟩ := ht_mem b hb
    exact (mem_optionOutputs_iff _ L b).mpr ⟨p, hpL, timedEval_mono_budget hbb hev⟩
  have hmono_L : ∀ L' ≥ L, plainOutputs U N L ⊆ plainOutputs U N L' ∧
      timedOutputs U budget N L ⊆ timedOutputs U budget N L' := by
    intro L' hLL'
    refine ⟨fun b hb => ?_, fun b hb => ?_⟩
    · obtain ⟨_, p, hpL, hev⟩ := hp_mem b hb
      exact (mem_optionOutputs_iff _ L' b).mpr ⟨p, hpL.trans hLL', hev⟩
    · obtain ⟨_, p, hpL, hev⟩ := ht_mem b hb
      exact (mem_optionOutputs_iff _ L' b).mpr ⟨p, hpL.trans hLL', hev⟩
  obtain ⟨hcp1, _, hcp2⟩ := card_optionOutputs_le (U.plainEval N) L
  obtain ⟨hct1, _, hct2⟩ := card_optionOutputs_le (U.timedEval budget N) L
  have hcum_p : (cumulativePlainOutputs U M L).card ≤ M * (2 ^ (L + 1) - 1) := by
    unfold cumulativePlainOutputs
    refine card_biUnion_le.trans ?_
    calc
      ∑ k ∈ Icc 1 M, (plainOutputs U k L).card
          ≤ ∑ _k ∈ Icc 1 M, (2 ^ (L + 1) - 1) :=
        sum_le_sum fun k _ => (card_optionOutputs_le (U.plainEval k) L).1
      _ = (Icc 1 M).card * (2 ^ (L + 1) - 1) := by simp
      _ ≤ M * (2 ^ (L + 1) - 1) := by rw [Nat.card_Icc]; apply Nat.mul_le_mul_right; omega
  have hcum_t : (cumulativeTimedOutputs U t M L).card ≤ M * (2 ^ (L + 1) - 1) := by
    unfold cumulativeTimedOutputs
    refine card_biUnion_le.trans ?_
    calc
      ∑ k ∈ Icc 1 M, (timedOutputs U (t k) k L).card
          ≤ ∑ _k ∈ Icc 1 M, (2 ^ (L + 1) - 1) :=
        sum_le_sum fun k _ => (card_optionOutputs_le (U.timedEval (t k) k) L).1
      _ = (Icc 1 M).card * (2 ^ (L + 1) - 1) := by simp
      _ ≤ M * (2 ^ (L + 1) - 1) := by rw [Nat.card_Icc]; apply Nat.mul_le_mul_right; omega
  exact ⟨hp_mem, ht_mem, ht_sub_p, ht_mono_b, hmono_L, hcp1, hcp2, hct1, hct2, hcum_p, hcum_t⟩

/-- Output-writing step floor (`Resources/README.md` §1 & `Resources/verify.py` `output floor`):
writing a canonical binary base `b ≥ 2` at `≤ 1` bit per step requires at least `bitLen b` steps. -/
def ChargesOutputBits (U : DescriptionMachine) : Prop :=
  ∀ (N : ℕ) (p : Program) (r : MachineRun),
    U.run N p = some r → 2 ≤ r.base → bitLen r.base ≤ r.steps

theorem not_mem_timedOutputs_of_lt_bitLen {U : DescriptionMachine} (hcharge : ChargesOutputBits U)
    {budget N L b : ℕ} (hlt : budget < bitLen b) :
    b ∉ timedOutputs U budget N L := by
  intro hmem
  obtain ⟨p, _, hev⟩ := (mem_optionOutputs_iff _ L b).mp hmem
  unfold DescriptionMachine.timedEval at hev
  cases hrun : U.run N p with
  | none => rw [hrun] at hev; simp at hev
  | some r =>
    rw [hrun] at hev
    dsimp only at hev
    split_ifs at hev with hcond
    simp only [Option.some.injEq] at hev
    subst hev
    have := hcharge N p r hrun hcond.1
    omega

/-- Unrestricted minimum program length `C_U(Fails | N)` valued in `ℕ∞` (`⊤` when empty). -/
noncomputable def plainDescCost (U : DescriptionMachine) (Fails : ℕ → Prop) (N : ℕ) : ℕ∞ :=
  sInf {c : ℕ∞ | ∃ (p : Program) (b : ℕ),
    U.plainEval N p = some b ∧ Fails b ∧ c = (p.length : ℕ∞)}

/-- Clock-bounded minimum program length `C_U^t(Fails | N)` valued in `ℕ∞` (`⊤` when empty). -/
noncomputable def timedDescCost (U : DescriptionMachine) (t : ℕ → ℕ) (Fails : ℕ → Prop)
    (N : ℕ) : ℕ∞ :=
  sInf {c : ℕ∞ | ∃ (p : Program) (b : ℕ),
    U.timedEval (t N) N p = some b ∧ Fails b ∧ c = (p.length : ℕ∞)}

/-- Exact finite-cutoff hit characterization (`Description/README.md` §8 item 2):
`plainDescCost U Fails N ≤ L` iff `plainOutputs U N L` contains a base satisfying `Fails`. -/
theorem plainDescCost_le_natCast_iff (U : DescriptionMachine) (Fails : ℕ → Prop) (N L : ℕ) :
    plainDescCost U Fails N ≤ (L : ℕ∞) ↔ ∃ b ∈ plainOutputs U N L, Fails b := by
  constructor
  · intro hle
    by_contra! hnone
    have hgt : ((L + 1 : ℕ) : ℕ∞) ≤ plainDescCost U Fails N := by
      unfold plainDescCost
      refine le_sInf ?_
      rintro _ ⟨p, b, hev, hfail, rfl⟩
      by_contra! hlt
      have hpL : p.length ≤ L := Nat.lt_succ_iff.mp (Nat.cast_lt.mp hlt)
      have hb_in : b ∈ plainOutputs U N L := (mem_optionOutputs_iff _ L b).mpr ⟨p, hpL, hev⟩
      exact hnone b hb_in hfail
    exact not_lt_of_ge hle (lt_of_lt_of_le (by exact_mod_cast Nat.lt_succ_self L) hgt)
  · rintro ⟨b, hb_in, hfail⟩
    obtain ⟨p, hpL, hev⟩ := (mem_optionOutputs_iff _ L b).mp hb_in
    have h1 : plainDescCost U Fails N ≤ (p.length : ℕ∞) := sInf_le ⟨p, b, hev, hfail, rfl⟩
    exact h1.trans (Nat.cast_le.mpr hpL)

theorem natCast_lt_plainDescCost_iff (U : DescriptionMachine) (Fails : ℕ → Prop) (N L : ℕ) :
    (L : ℕ∞) < plainDescCost U Fails N ↔ ∀ b ∈ plainOutputs U N L, ¬ Fails b := by
  rw [← not_le, plainDescCost_le_natCast_iff]
  push Not
  rfl

/-- Exact timed finite-cutoff hit characterization (`Description/README.md` §8 item 2). -/
theorem timedDescCost_le_natCast_iff (U : DescriptionMachine) (t : ℕ → ℕ) (Fails : ℕ → Prop)
    (N L : ℕ) :
    timedDescCost U t Fails N ≤ (L : ℕ∞) ↔ ∃ b ∈ timedOutputs U (t N) N L, Fails b := by
  constructor
  · intro hle
    by_contra! hnone
    have hgt : ((L + 1 : ℕ) : ℕ∞) ≤ timedDescCost U t Fails N := by
      unfold timedDescCost
      refine le_sInf ?_
      rintro _ ⟨p, b, hev, hfail, rfl⟩
      by_contra! hlt
      have hpL : p.length ≤ L := Nat.lt_succ_iff.mp (Nat.cast_lt.mp hlt)
      have hb_in : b ∈ timedOutputs U (t N) N L := (mem_optionOutputs_iff _ L b).mpr ⟨p, hpL, hev⟩
      exact hnone b hb_in hfail
    exact not_lt_of_ge hle (lt_of_lt_of_le (by exact_mod_cast Nat.lt_succ_self L) hgt)
  · rintro ⟨b, hb_in, hfail⟩
    obtain ⟨p, hpL, hev⟩ := (mem_optionOutputs_iff _ L b).mp hb_in
    have h1 : timedDescCost U t Fails N ≤ (p.length : ℕ∞) := sInf_le ⟨p, b, hev, hfail, rfl⟩
    exact h1.trans (Nat.cast_le.mpr hpL)

theorem natCast_lt_timedDescCost_iff (U : DescriptionMachine) (t : ℕ → ℕ) (Fails : ℕ → Prop)
    (N L : ℕ) :
    (L : ℕ∞) < timedDescCost U t Fails N ↔ ∀ b ∈ timedOutputs U (t N) N L, ¬ Fails b := by
  rw [← not_le, timedDescCost_le_natCast_iff]
  push Not
  rfl

theorem plainDescCost_le_timedDescCost (U : DescriptionMachine) (t : ℕ → ℕ) (Fails : ℕ → Prop)
    (N : ℕ) :
    plainDescCost U Fails N ≤ timedDescCost U t Fails N := by
  refine le_sInf ?_
  rintro _ ⟨p, b, hev, hfail, rfl⟩
  exact sInf_le ⟨p, b, (timedEval_two_le_and_plainEval hev).2, hfail, rfl⟩

theorem timedDescCost_antitone_clock (U : DescriptionMachine) {t₁ t₂ : ℕ → ℕ}
    (ht : ∀ N : ℕ, t₁ N ≤ t₂ N) (Fails : ℕ → Prop) (N : ℕ) :
    timedDescCost U t₂ Fails N ≤ timedDescCost U t₁ Fails N := by
  refine le_sInf ?_
  rintro _ ⟨p, b, hev, hfail, rfl⟩
  exact sInf_le ⟨p, b, timedEval_mono_budget (ht N) hev, hfail, rfl⟩

theorem plainDescCost_antitone_pred (U : DescriptionMachine) {Fails₁ Fails₂ : ℕ → Prop}
    (himp : ∀ b : ℕ, 2 ≤ b → Fails₁ b → Fails₂ b) (N : ℕ) :
    plainDescCost U Fails₂ N ≤ plainDescCost U Fails₁ N := by
  refine le_sInf ?_
  rintro _ ⟨p, b, hev, hfail, rfl⟩
  exact sInf_le ⟨p, b, hev, himp b (plainEval_two_le hev) hfail, rfl⟩

theorem timedDescCost_antitone_pred (U : DescriptionMachine) (t : ℕ → ℕ)
    {Fails₁ Fails₂ : ℕ → Prop} (himp : ∀ b : ℕ, 2 ≤ b → Fails₁ b → Fails₂ b) (N : ℕ) :
    timedDescCost U t Fails₂ N ≤ timedDescCost U t Fails₁ N := by
  refine le_sInf ?_
  rintro _ ⟨p, b, hev, hfail, rfl⟩
  exact sInf_le ⟨p, b, hev, himp b (timedEval_two_le_and_plainEval hev).1 hfail, rfl⟩

/-- Compiler / interpreter simulation inequality (`Description/README.md` §1 & `Resources/README.md` §6):
if `U` simulates `V` with `d` additive header bits and step overhead `h`, then
`plainDescCost U ≤ plainDescCost V + d` and `timedDescCost U (h ∘ t) ≤ timedDescCost V t + d`. -/
theorem machine_simulation_cost_transfer (U V : DescriptionMachine) (d : ℕ) (h : ℕ → ℕ)
    (hsim : ∀ (T N b : ℕ) (p : Program),
      V.timedEval T N p = some b →
        ∃ q : Program, q.length ≤ p.length + d ∧ U.timedEval (h T) N q = some b)
    (Fails : ℕ → Prop) (t : ℕ → ℕ) (N : ℕ) :
    plainDescCost U Fails N ≤ plainDescCost V Fails N + (d : ℕ∞) ∧
    timedDescCost U (fun M => h (t M)) Fails N ≤ timedDescCost V t Fails N + (d : ℕ∞) := by
  refine ⟨?_, ?_⟩
  · rcases hV : plainDescCost V Fails N with _ | c
    · exact le_top
    · have hle : plainDescCost V Fails N ≤ (c : ℕ∞) := by rw [hV]; exact le_rfl
      obtain ⟨b, hb_in, hfail⟩ := (plainDescCost_le_natCast_iff V Fails N c).mp hle
      obtain ⟨p, hpL, hev⟩ := (mem_optionOutputs_iff _ c b).mp hb_in
      unfold DescriptionMachine.plainEval at hev
      cases hrun : V.run N p with
      | none => rw [hrun] at hev; simp at hev
      | some r =>
        rw [hrun] at hev
        dsimp only at hev
        split_ifs at hev with hr2
        simp only [Option.some.injEq] at hev
        subst hev
        have htimedV : V.timedEval r.steps N p = some r.base := by
          unfold DescriptionMachine.timedEval
          rw [hrun]; dsimp only
          have hc : 2 ≤ r.base ∧ r.steps ≤ r.steps := ⟨hr2, le_rfl⟩
          rw [ite_eq_left hc]
        obtain ⟨q, hq_len, hq_ev⟩ := hsim r.steps N r.base p htimedV
        have hq_plain := (timedEval_two_le_and_plainEval hq_ev).2
        calc
          plainDescCost U Fails N ≤ (q.length : ℕ∞) := by
            unfold plainDescCost; exact sInf_le ⟨q, r.base, hq_plain, hfail, rfl⟩
          _ ≤ ((c + d : ℕ) : ℕ∞) := Nat.cast_le.mpr (hq_len.trans (by omega))
          _ = (c : ℕ∞) + (d : ℕ∞) := by exact_mod_cast rfl
  · rcases hVt : timedDescCost V t Fails N with _ | c
    · exact le_top
    · have hle : timedDescCost V t Fails N ≤ (c : ℕ∞) := by rw [hVt]; exact le_rfl
      obtain ⟨b, hb_in, hfail⟩ := (timedDescCost_le_natCast_iff V t Fails N c).mp hle
      obtain ⟨p, hpL, hev⟩ := (mem_optionOutputs_iff _ c b).mp hb_in
      obtain ⟨q, hq_len, hq_ev⟩ := hsim (t N) N b p hev
      calc
        timedDescCost U (fun M => h (t M)) Fails N ≤ (q.length : ℕ∞) := by
          unfold timedDescCost; exact sInf_le ⟨q, b, hq_ev, hfail, rfl⟩
        _ ≤ ((c + d : ℕ) : ℕ∞) := Nat.cast_le.mpr (hq_len.trans (by omega))
        _ = (c : ℕ∞) + (d : ℕ∞) := by exact_mod_cast rfl

/-- Literal-copy branch interface (`Description/README.md` §§1–2 & `Resources/README.md` §1):
encodes any canonical base `b ≥ 2` in `bitLen b + c_lit` bits and outputs `b` in `≤ stepBound N b` steps. -/
structure LiteralBranch (U : DescriptionMachine) where
  c_lit : ℕ
  stepBound : ℕ → ℕ → ℕ
  encodeBase : ℕ → Program
  encodeBase_len : ∀ b : ℕ, 2 ≤ b → (encodeBase b).length = bitLen b + c_lit
  run_spec : ∀ (N b : ℕ), 1 ≤ N → 2 ≤ b →
    ∃ steps ≤ stepBound N b, U.run N (encodeBase b) = some ⟨b, steps⟩

/-- Concrete executable reference literal machine (`Resources/README.md` §1):
prefix `false` copies a canonical binary payload `true :: b1 :: rest` (`b ≥ 2`) in `|payload| + 2`
steps (charging dispatch + payload bits + end check). -/
def referenceLiteralMachine : DescriptionMachine where
  run := fun _ p =>
    match p with
    | false :: (true :: b1 :: rest) =>
        let payload := true :: b1 :: rest
        some ⟨bitsToNat payload, payload.length + 2⟩
    | _ => none

/-- Inhabited `LiteralBranch` witness for `referenceLiteralMachine` (`c_lit = 1`, `stepBound = bitLen b + 2`). -/
def referenceLiteralBranch : LiteralBranch referenceLiteralMachine where
  c_lit := 1
  stepBound := fun _ b => bitLen b + 2
  encodeBase := fun b => false :: natToBits b
  encodeBase_len := fun b _ => by simp [bitLen]
  run_spec := by
    intro N b _ hb2
    obtain ⟨tl, htl⟩ := natToBits_eq_true_cons (show 0 < b by omega)
    cases tl with
    | nil =>
      have hval := bitsToNat_natToBits b
      rw [htl] at hval
      simp [bitsToNat] at hval
      omega
    | cons b1 rest =>
      refine ⟨bitLen b + 2, le_rfl, ?_⟩
      unfold referenceLiteralMachine bitLen
      rw [htl]
      dsimp only
      have hval : bitsToNat (true :: b1 :: rest) = b := by
        rw [← htl, bitsToNat_natToBits]
      rw [hval]

theorem referenceLiteralMachine_chargesOutputBits :
    ChargesOutputBits referenceLiteralMachine := by
  intro N p r hrun _
  unfold referenceLiteralMachine at hrun
  cases p with
  | nil => simp at hrun
  | cons h0 tl0 =>
    cases h0
    · cases tl0 with
      | nil => simp at hrun
      | cons h1 tl1 =>
        cases h1
        · cases tl1 <;> simp at hrun
        · cases tl1 with
          | nil => simp at hrun
          | cons b1 rest =>
            simp only [Option.some.injEq] at hrun
            subst hrun
            dsimp only
            unfold bitLen
            rw [natToBits_bitsToNat_true_cons]
            simp
    · simp at hrun

/-- **Successful-code vs. literal-winner sandwich inequality** (`Description/README.md` §§2, 8 item 2):
Whenever `1 ≤ N`, `2 ≤ b`, and `Fails b`:
1. `plainDescCost U Fails N ≤ bitLen b + lit.c_lit = Nat.log2 b + 1 + lit.c_lit`;
2. If `lit.stepBound N b ≤ t N`, then
   `plainDescCost U Fails N ≤ timedDescCost U t Fails N ≤ bitLen b + lit.c_lit`. -/
theorem literal_winner_cost_sandwich {U : DescriptionMachine} (lit : LiteralBranch U)
    {Fails : ℕ → Prop} {N b : ℕ} (hN : 1 ≤ N) (hb2 : 2 ≤ b) (hfail : Fails b) :
    plainDescCost U Fails N ≤ ((bitLen b + lit.c_lit : ℕ) : ℕ∞) ∧
    plainDescCost U Fails N ≤ ((Nat.log2 b + 1 + lit.c_lit : ℕ) : ℕ∞) ∧
    ∀ t : ℕ → ℕ, lit.stepBound N b ≤ t N →
      plainDescCost U Fails N ≤ timedDescCost U t Fails N ∧
      timedDescCost U t Fails N ≤ ((bitLen b + lit.c_lit : ℕ) : ℕ∞) ∧
      timedDescCost U t Fails N ≤ ((Nat.log2 b + 1 + lit.c_lit : ℕ) : ℕ∞) := by
  obtain ⟨steps, hsteps, hrun⟩ := lit.run_spec N b hN hb2
  have hlen := lit.encodeBase_len b hb2
  have hbl_eq : bitLen b = Nat.log2 b + 1 :=
    (bitLen_spec_and_log2 (show 0 < b by omega)).2.2.2
  have hplain_ev : U.plainEval N (lit.encodeBase b) = some b := by
    unfold DescriptionMachine.plainEval
    rw [hrun]; dsimp only; rw [ite_eq_left hb2]
  have hp_le : plainDescCost U Fails N ≤ ((bitLen b + lit.c_lit : ℕ) : ℕ∞) := by
    rw [← hlen]
    exact sInf_le ⟨lit.encodeBase b, b, hplain_ev, hfail, rfl⟩
  refine ⟨hp_le, by simpa [hbl_eq] using hp_le, fun t ht => ?_⟩
  have htimed_ev : U.timedEval (t N) N (lit.encodeBase b) = some b := by
    unfold DescriptionMachine.timedEval
    rw [hrun]; dsimp only
    have hc : 2 ≤ b ∧ steps ≤ t N := ⟨hb2, hsteps.trans ht⟩
    rw [ite_eq_left hc]
  have ht_le : timedDescCost U t Fails N ≤ ((bitLen b + lit.c_lit : ℕ) : ℕ∞) := by
    rw [← hlen]
    exact sInf_le ⟨lit.encodeBase b, b, htimed_ev, hfail, rfl⟩
  exact ⟨plainDescCost_le_timedDescCost U t Fails N, ht_le, by simpa [hbl_eq] using ht_le⟩

/-- **Exact leading-bit rank-to-base carry law** (`Description/README.md` §2 & `Description/verify.py`):
for `1 ≤ J` (`F = J + 1`), `bitLen J ≤ bitLen (J + 1) ≤ bitLen J + 1`, with carry
`bitLen (J + 1) = bitLen J + 1` iff `J + 1 = 2 ^ bitLen J` (`∃ k ≥ 1, J + 1 = 2 ^ k`). -/
theorem bitLen_succ_carry_iff {J : ℕ} (hJ : 1 ≤ J) :
    bitLen J ≤ bitLen (J + 1) ∧
    bitLen (J + 1) ≤ bitLen J + 1 ∧
    (bitLen (J + 1) = bitLen J + 1 ↔ ∃ k : ℕ, 1 ≤ k ∧ J + 1 = 2 ^ k) := by
  obtain ⟨h1J, hloJ, hhiJ, _⟩ := bitLen_spec_and_log2 (show 0 < J by omega)
  obtain ⟨_, hloS, hhiS, _⟩ := bitLen_spec_and_log2 (show 0 < J + 1 by omega)
  have hmono : bitLen J ≤ bitLen (J + 1) := by
    by_contra! hlt
    have hle : bitLen (J + 1) ≤ bitLen J - 1 := by omega
    have hpow := Nat.pow_le_pow_right (by decide : 0 < 2) hle
    have := hhiS.trans_le (hpow.trans hloJ)
    omega
  have hstep : bitLen (J + 1) ≤ bitLen J + 1 := by
    by_contra! hgt
    have hge : bitLen J + 1 ≤ bitLen (J + 1) - 1 := by omega
    have hpow := Nat.pow_le_pow_right (by decide : 0 < 2) hge
    have h2 : 2 ^ (bitLen J + 1) ≤ J + 1 := hpow.trans hloS
    have hpow_succ : 2 ^ (bitLen J + 1) = 2 * 2 ^ bitLen J := by rw [pow_succ]; ring
    have : 1 ≤ 2 ^ bitLen J := Nat.pow_pos (by decide)
    omega
  refine ⟨hmono, hstep, ?_⟩
  constructor
  · intro heq
    refine ⟨bitLen J, h1J, ?_⟩
    have hlo' : 2 ^ bitLen J ≤ J + 1 := by simpa [heq] using hloS
    omega
  · rintro ⟨k, hk1, hpow⟩
    have hJ_lo : 2 ^ (k - 1) ≤ J := by
      have hk_eq : 2 ^ k = 2 * 2 ^ (k - 1) := by
        conv_lhs => rw [show k = (k - 1) + 1 by omega, pow_succ]
        exact Nat.mul_comm _ _
      have : 1 ≤ 2 ^ (k - 1) := Nat.pow_pos (by decide)
      omega
    have hJ_hi : J < 2 ^ k := by omega
    have hk_blJ : bitLen J = k := by
      by_contra hne
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · have : bitLen J ≤ k - 1 := by omega
        have := hhiJ.trans_le ((Nat.pow_le_pow_right (by decide) this).trans hJ_lo)
        omega
      · have : k ≤ bitLen J - 1 := by omega
        have := ((Nat.pow_le_pow_right (by decide) this).trans hloJ).trans_lt hJ_hi
        omega
    have hk_blS : bitLen (J + 1) = k + 1 := by
      rw [hpow]
      by_contra hne
      have hpow_pos : 0 < 2 ^ k := Nat.pow_pos (by decide)
      obtain ⟨_, h1, h2, _⟩ := bitLen_spec_and_log2 hpow_pos
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · have : bitLen (2 ^ k) ≤ k := by omega
        have := h2.trans_le (Nat.pow_le_pow_right (by decide) this)
        omega
      · have : k + 1 ≤ bitLen (2 ^ k) - 1 := by omega
        have hlt_pow : 2 ^ k < 2 ^ (k + 1) := by rw [pow_succ]; omega
        have := (hlt_pow.trans_le (Nat.pow_le_pow_right (by decide) this)).trans_le h1
        omega
    omega

/-- Strips the leading `true` bit of a positive trial index `j ≥ 1`, producing a plain payload of
exact length `Nat.log2 j` (`[]` for `j = 1`, `[false, false, false]` for `j = 8`; `C1` §2). -/
def tailBitsAfterLeadingOne (j : ℕ) : Program :=
  (natToBits j).drop 1

theorem tailBitsAfterLeadingOne_spec {j : ℕ} (hj : 1 ≤ j) :
    (tailBitsAfterLeadingOne j).length = Nat.log2 j ∧
    bitsToNat (true :: tailBitsAfterLeadingOne j) = j ∧
    tailBitsAfterLeadingOne 1 = [] ∧
    tailBitsAfterLeadingOne 8 = [false, false, false] := by
  obtain ⟨tl, htl⟩ := natToBits_eq_true_cons (show 0 < j by omega)
  have hdrop : tailBitsAfterLeadingOne j = tl := by
    unfold tailBitsAfterLeadingOne; rw [htl]; rfl
  have hlen := natToBits_length_of_pos (show 0 < j by omega)
  rw [htl, List.length_cons] at hlen
  have hval : bitsToNat (true :: tl) = j := by
    rw [← htl, bitsToNat_natToBits]
  exact ⟨by rw [hdrop]; omega, by rw [hdrop]; exact hval, by decide, by decide⟩

/-- Fixed-header order decoder interface (`BinarySearch/README.md` §2):
restores the leading `1` to `tailBitsAfterLeadingOne j` behind an order-specific header of length
`c_ord`, outputting `L j ≥ 2` within `stepBound N j` steps. -/
structure CompiledOrderDecoder (U : DescriptionMachine) (L : ℕ → ℕ) where
  c_ord : ℕ
  stepBound : ℕ → ℕ → ℕ
  bases_ge_two : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j
  encodeTrial : ℕ → Program
  encodeTrial_len : ∀ j : ℕ, 1 ≤ j → (encodeTrial j).length = Nat.log2 j + c_ord
  run_spec : ∀ (N j : ℕ), 1 ≤ N → 1 ≤ j →
    ∃ steps ≤ stepBound N j, U.run N (encodeTrial j) = some ⟨L j, steps⟩

/-- **Order-to-description transfer** (`BinarySearch/README.md` §2):
if `trialIndex` (or `persistentTrialIndex`) of `L` at `(N, ε)` is `≤ J`, then the corresponding
description cost is `≤ Nat.log2 J + c_ord` whenever all trials `1 ≤ j ≤ J` fit in `t N`. -/
theorem order_to_descCost_transfer {U : DescriptionMachine} {L : ℕ → ℕ}
    (dec : CompiledOrderDecoder U L) (D : ℕ → ℕ → ℝ) (t : ℕ → ℕ)
    {N J : ℕ} {ε : ℝ} (hN : 1 ≤ N) (hJ : 1 ≤ J)
    (hsteps : ∀ j ∈ Icc 1 J, dec.stepBound N j ≤ t N) :
    (trialIndex D L N ε ≤ (J : ℕ∞) →
      plainDescCost U (fun b => 2 ≤ b ∧ ε < D N b) N ≤ ((Nat.log2 J + dec.c_ord : ℕ) : ℕ∞) ∧
      timedDescCost U t (fun b => 2 ≤ b ∧ ε < D N b) N ≤ ((Nat.log2 J + dec.c_ord : ℕ) : ℕ∞)) ∧
    (persistentTrialIndex D L N ε ≤ (J : ℕ∞) →
      plainDescCost U (fun b => 2 ≤ b ∧ ∃ M ≥ N, ε < D M b) N ≤
        ((Nat.log2 J + dec.c_ord : ℕ) : ℕ∞) ∧
      timedDescCost U t (fun b => 2 ≤ b ∧ ∃ M ≥ N, ε < D M b) N ≤
        ((Nat.log2 J + dec.c_ord : ℕ) : ℕ∞)) := by
  have hlog_mono : ∀ {j : ℕ}, 1 ≤ j → j ≤ J → Nat.log2 j ≤ Nat.log2 J := by
    intro j hj1 hjJ
    rw [Nat.le_log2 (by omega)]
    exact ((Nat.le_log2 (by omega)).mp le_rfl).trans hjJ
  have heval_j : ∀ j : ℕ, 1 ≤ j → j ≤ J →
      U.timedEval (t N) N (dec.encodeTrial j) = some (L j) := by
    intro j hj1 hjJ
    obtain ⟨steps, hst, hrun⟩ := dec.run_spec N j hN hj1
    unfold DescriptionMachine.timedEval
    rw [hrun]; dsimp only
    have hc : 2 ≤ L j ∧ steps ≤ t N :=
      ⟨dec.bases_ge_two j hj1, hst.trans (hsteps j (mem_Icc.mpr ⟨hj1, hjJ⟩))⟩
    rw [ite_eq_left hc]
  refine ⟨fun hti => ?_, fun hpti => ?_⟩
  · obtain ⟨j, hj1, hjJ, hfail⟩ := (trialIndex_le_natCast_iff D L N J ε).mp hti
    have ht_le : timedDescCost U t (fun b => 2 ≤ b ∧ ε < D N b) N ≤
        ((Nat.log2 J + dec.c_ord : ℕ) : ℕ∞) := by
      calc
        timedDescCost U t (fun b => 2 ≤ b ∧ ε < D N b) N
            ≤ ((dec.encodeTrial j).length : ℕ∞) :=
          sInf_le ⟨dec.encodeTrial j, L j, heval_j j hj1 hjJ,
            ⟨dec.bases_ge_two j hj1, hfail⟩, rfl⟩
        _ = ((Nat.log2 j + dec.c_ord : ℕ) : ℕ∞) := by rw [dec.encodeTrial_len j hj1]
        _ ≤ ((Nat.log2 J + dec.c_ord : ℕ) : ℕ∞) :=
          Nat.cast_le.mpr (Nat.add_le_add_right (hlog_mono hj1 hjJ) _)
    exact ⟨(plainDescCost_le_timedDescCost U t _ N).trans ht_le, ht_le⟩
  · obtain ⟨j, hj1, hjJ, hpers⟩ := (persistentTrialIndex_le_natCast_iff D L N J ε).mp hpti
    have ht_le : timedDescCost U t (fun b => 2 ≤ b ∧ ∃ M ≥ N, ε < D M b) N ≤
        ((Nat.log2 J + dec.c_ord : ℕ) : ℕ∞) := by
      calc
        timedDescCost U t (fun b => 2 ≤ b ∧ ∃ M ≥ N, ε < D M b) N
            ≤ ((dec.encodeTrial j).length : ℕ∞) :=
          sInf_le ⟨dec.encodeTrial j, L j, heval_j j hj1 hjJ,
            ⟨dec.bases_ge_two j hj1, hpers⟩, rfl⟩
        _ = ((Nat.log2 j + dec.c_ord : ℕ) : ℕ∞) := by rw [dec.encodeTrial_len j hj1]
        _ ≤ ((Nat.log2 J + dec.c_ord : ℕ) : ℕ∞) :=
          Nat.cast_le.mpr (Nat.add_le_add_right (hlog_mono hj1 hjJ) _)
    exact ⟨(plainDescCost_le_timedDescCost U t _ N).trans ht_le, ht_le⟩

/-! ## 3. Four Discrepancy Description-Cost Functionals, Repaired-Order Transfer & Master Rate Laws -/

/-- Instantaneous extreme-discrepancy failure predicate `2 ≤ b ∧ ε < D_N(x; b)`. -/
def IsExtremeFailure (x : ℝ) (N : ℕ) (ε : ℝ) (b : ℕ) : Prop :=
  2 ≤ b ∧ ε < radixDiscrepancy b x N

/-- Instantaneous star-discrepancy failure predicate `2 ≤ b ∧ ε < D_N^⋆(x; b)`. -/
def IsStarFailure (x : ℝ) (N : ℕ) (ε : ℝ) (b : ℕ) : Prop :=
  2 ≤ b ∧ ε < starDiscrepancy b x N

/-- Persistent extreme-discrepancy failure predicate `2 ≤ b ∧ ∃ M ≥ N, ε < D_M(x; b)`. -/
def IsPersistentExtremeFailure (x : ℝ) (N : ℕ) (ε : ℝ) (b : ℕ) : Prop :=
  2 ≤ b ∧ ∃ M ≥ N, ε < radixDiscrepancy b x M

/-- Persistent star-discrepancy failure predicate `2 ≤ b ∧ ∃ M ≥ N, ε < D_M^⋆(x; b)`. -/
def IsPersistentStarFailure (x : ℝ) (N : ℕ) (ε : ℝ) (b : ℕ) : Prop :=
  2 ≤ b ∧ ∃ M ≥ N, ε < starDiscrepancy b x M

/-- Fixed half-open interval `[a, c)` positive-excess failure predicate (`Description/README.md` §1). -/
def IsFixedIntervalFailure (a c x : ℝ) (N : ℕ) (ε : ℝ) (b : ℕ) : Prop :=
  2 ≤ b ∧ ε < frequency (shift b x) a c N - (c - a)

/-- Unrestricted instantaneous extreme description cost `C_{x, E}(N, ε)`. -/
noncomputable abbrev plainExtremeCost (U : DescriptionMachine) (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  plainDescCost U (IsExtremeFailure x N ε) N

/-- Unrestricted instantaneous star description cost `C_{x, S}(N, ε)`. -/
noncomputable abbrev plainStarCost (U : DescriptionMachine) (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  plainDescCost U (IsStarFailure x N ε) N

/-- Unrestricted persistent extreme description cost `C_{x, PE}(N, ε)`. -/
noncomputable abbrev plainPersistentExtremeCost (U : DescriptionMachine) (x : ℝ) (N : ℕ)
    (ε : ℝ) : ℕ∞ :=
  plainDescCost U (IsPersistentExtremeFailure x N ε) N

/-- Unrestricted persistent star description cost `C_{x, PS}(N, ε)`. -/
noncomputable abbrev plainPersistentStarCost (U : DescriptionMachine) (x : ℝ) (N : ℕ)
    (ε : ℝ) : ℕ∞ :=
  plainDescCost U (IsPersistentStarFailure x N ε) N

/-- Timed instantaneous extreme description cost `C_{x, E}^t(N, ε)`. -/
noncomputable abbrev timedExtremeCost (U : DescriptionMachine) (t : ℕ → ℕ) (x : ℝ) (N : ℕ)
    (ε : ℝ) : ℕ∞ :=
  timedDescCost U t (IsExtremeFailure x N ε) N

/-- Timed instantaneous star description cost `C_{x, S}^t(N, ε)`. -/
noncomputable abbrev timedStarCost (U : DescriptionMachine) (t : ℕ → ℕ) (x : ℝ) (N : ℕ)
    (ε : ℝ) : ℕ∞ :=
  timedDescCost U t (IsStarFailure x N ε) N

/-- Timed persistent extreme description cost `C_{x, PE}^t(N, ε)`. -/
noncomputable abbrev timedPersistentExtremeCost (U : DescriptionMachine) (t : ℕ → ℕ) (x : ℝ)
    (N : ℕ) (ε : ℝ) : ℕ∞ :=
  timedDescCost U t (IsPersistentExtremeFailure x N ε) N

/-- Timed persistent star description cost `C_{x, PS}^t(N, ε)`. -/
noncomputable abbrev timedPersistentStarCost (U : DescriptionMachine) (t : ℕ → ℕ) (x : ℝ)
    (N : ℕ) (ε : ℝ) : ℕ∞ :=
  timedDescCost U t (IsPersistentStarFailure x N ε) N

/-- Complete four-scan dominance chain and tolerance monotonicity for plain and timed description costs:
`C_PE ≤ C_E ≤ C_S` and `C_PE ≤ C_PS ≤ C_S`, and weakly nondecreasing in tolerance `ε`. -/
theorem four_descCosts_chain_and_mono_eps (U : DescriptionMachine) (t : ℕ → ℕ) (x : ℝ) (N : ℕ)
    (ε : ℝ) :
    (plainPersistentExtremeCost U x N ε ≤ plainExtremeCost U x N ε ∧
     plainPersistentExtremeCost U x N ε ≤ plainPersistentStarCost U x N ε ∧
     plainExtremeCost U x N ε ≤ plainStarCost U x N ε ∧
     plainPersistentStarCost U x N ε ≤ plainStarCost U x N ε) ∧
    (timedPersistentExtremeCost U t x N ε ≤ timedExtremeCost U t x N ε ∧
     timedPersistentExtremeCost U t x N ε ≤ timedPersistentStarCost U t x N ε ∧
     timedExtremeCost U t x N ε ≤ timedStarCost U t x N ε ∧
     timedPersistentStarCost U t x N ε ≤ timedStarCost U t x N ε) ∧
    (∀ ε' ≥ ε,
      plainPersistentExtremeCost U x N ε ≤ plainPersistentExtremeCost U x N ε' ∧
      plainExtremeCost U x N ε ≤ plainExtremeCost U x N ε' ∧
      plainPersistentStarCost U x N ε ≤ plainPersistentStarCost U x N ε' ∧
      plainStarCost U x N ε ≤ plainStarCost U x N ε' ∧
      timedPersistentExtremeCost U t x N ε ≤ timedPersistentExtremeCost U t x N ε' ∧
      timedExtremeCost U t x N ε ≤ timedExtremeCost U t x N ε' ∧
      timedPersistentStarCost U t x N ε ≤ timedPersistentStarCost U t x N ε' ∧
      timedStarCost U t x N ε ≤ timedStarCost U t x N ε') := by
  have hE_PE : ∀ b, 2 ≤ b → IsExtremeFailure x N ε b → IsPersistentExtremeFailure x N ε b :=
    fun _ hb ⟨_, hf⟩ => ⟨hb, N, le_rfl, hf⟩
  have hPS_PE : ∀ b, 2 ≤ b → IsPersistentStarFailure x N ε b → IsPersistentExtremeFailure x N ε b :=
    fun b hb ⟨_, M, hM, hf⟩ => ⟨hb, M, hM, hf.trans_le (starDiscrepancy_le_radixDiscrepancy b x M)⟩
  have hS_E : ∀ b, 2 ≤ b → IsStarFailure x N ε b → IsExtremeFailure x N ε b :=
    fun b hb ⟨_, hf⟩ => ⟨hb, hf.trans_le (starDiscrepancy_le_radixDiscrepancy b x N)⟩
  have hS_PS : ∀ b, 2 ≤ b → IsStarFailure x N ε b → IsPersistentStarFailure x N ε b :=
    fun _ hb ⟨_, hf⟩ => ⟨hb, N, le_rfl, hf⟩
  refine ⟨⟨plainDescCost_antitone_pred U hE_PE N,
           plainDescCost_antitone_pred U hPS_PE N,
           plainDescCost_antitone_pred U hS_E N,
           plainDescCost_antitone_pred U hS_PS N⟩,
          ⟨timedDescCost_antitone_pred U t hE_PE N,
           timedDescCost_antitone_pred U t hPS_PE N,
           timedDescCost_antitone_pred U t hS_E N,
           timedDescCost_antitone_pred U t hS_PS N⟩,
          fun ε' hε => ⟨
            plainDescCost_antitone_pred U (fun _ hb ⟨_, M, hM, hf⟩ => ⟨hb, M, hM, hε.trans_lt hf⟩) N,
            plainDescCost_antitone_pred U (fun _ hb ⟨_, hf⟩ => ⟨hb, hε.trans_lt hf⟩) N,
            plainDescCost_antitone_pred U (fun _ hb ⟨_, M, hM, hf⟩ => ⟨hb, M, hM, hε.trans_lt hf⟩) N,
            plainDescCost_antitone_pred U (fun _ hb ⟨_, hf⟩ => ⟨hb, hε.trans_lt hf⟩) N,
            timedDescCost_antitone_pred U t (fun _ hb ⟨_, M, hM, hf⟩ => ⟨hb, M, hM, hε.trans_lt hf⟩) N,
            timedDescCost_antitone_pred U t (fun _ hb ⟨_, hf⟩ => ⟨hb, hε.trans_lt hf⟩) N,
            timedDescCost_antitone_pred U t (fun _ hb ⟨_, M, hM, hf⟩ => ⟨hb, M, hM, hε.trans_lt hf⟩) N,
            timedDescCost_antitone_pred U t (fun _ hb ⟨_, hf⟩ => ⟨hb, hε.trans_lt hf⟩) N⟩⟩

/-- **Control — Persistent description cost need not be monotone in input horizon `N`**
(`Description/README.md` §2 & `Resources/README.md` §8):
because `U(p, N)` receives `N` as auxiliary input, a machine can output failing base `2` from `[]`
on `N = 2` (`cost = 0`) while halting on no programs at `N = 1` (`cost = ⊤`), or vice versa
(`cost = 0` at `N = 1` and `cost = ⊤` at `N = 2`). -/
theorem persistent_descCost_nonmonotone_in_N_control :
    ∃ U : DescriptionMachine,
      plainPersistentExtremeCost U 0 1 (1 / 2) = 0 ∧
      plainPersistentExtremeCost U 0 2 (1 / 2) = ⊤ := by
  let U : DescriptionMachine :=
    { run := fun N p => if N = 1 ∧ p = [] then some ⟨2, 1⟩ else none }
  refine ⟨U, ?_, ?_⟩
  · apply le_antisymm _ bot_le
    have hfail : IsPersistentExtremeFailure 0 1 (1 / 2) 2 := by
      refine ⟨by decide, 1, le_rfl, ?_⟩
      have h1 := one_div_le_radixDiscrepancy 2 0 (le_rfl : 1 ≤ 1)
      norm_num at h1
      linarith
    have hev : U.plainEval 1 [] = some 2 := rfl
    exact sInf_le ⟨[], 2, hev, hfail, rfl⟩
  · unfold plainPersistentExtremeCost plainDescCost
    have hemp : {c : ℕ∞ | ∃ (p : Program) (b : ℕ),
        U.plainEval 2 p = some b ∧ IsPersistentExtremeFailure 0 2 (1 / 2) b ∧
          c = (p.length : ℕ∞)} = ∅ := by
      ext c; simp [U, DescriptionMachine.plainEval]
    rw [hemp, sInf_empty]

/-- Raw slot evaluator `(N, p) ↦ (U.timedEval (t N) N p).getD 0` (`0` on timeout/invalid). -/
def machineTimedSlotOut (U : DescriptionMachine) (t : ℕ → ℕ) (N : ℕ) (p : Program) : ℕ :=
  (U.timedEval (t N) N p).getD 0

/-- **B1 repaired base permutation for a timed machine `(U, t)`** (`Resources/README.md` §2):
depends only on `(U, t)` — independent of `x`, `ε`, and the scan convention — and forms a full
bijection `ℕ_{≥ 1} → ℤ_{≥ 2}` with inverse `≤ 2 b - 3`. -/
def timedMachineOrder (U : DescriptionMachine) (t : ℕ → ℕ) : ℕ → ℕ :=
  slotRepairedOrder (machineTimedSlotOut U t)

/-- Mathematical raw slot evaluator `(N, p) ↦ (U.plainEval N p).getD 0` (predetermined independent
of `x` and `ε` without requiring decidable halting; `Description/README.md` §2). -/
noncomputable def machinePlainSlotOut (U : DescriptionMachine) (N : ℕ) (p : Program) : ℕ :=
  (U.plainEval N p).getD 0

/-- Predetermined full permutation `ℕ_{≥ 1} → ℤ_{≥ 2}` ordering all halting outputs of `U`. -/
noncomputable def plainMachineOrder (U : DescriptionMachine) : ℕ → ℕ :=
  slotRepairedOrder (machinePlainSlotOut U)

/-- **Finite B1 rank-to-cost inequality for `timedMachineOrder` and `plainMachineOrder`**
(`Resources/README.md` §2 Eq. (1)):
For `1 ≤ N`, if `timedDescCost` (resp. `plainDescCost`) is finite `≤ c`, then the corresponding
`trialIndex` (or `persistentTrialIndex`) of `timedMachineOrder U t` (resp. `plainMachineOrder U`)
is strictly less than `2 ^ (c + 2 * Nat.log2 N + 4)`. -/
theorem trialIndex_machineOrder_lt_of_descCost_le (U : DescriptionMachine) (t : ℕ → ℕ)
    (D : ℕ → ℕ → ℝ) {N c : ℕ} {ε : ℝ} (hN : 1 ≤ N) :
    (timedDescCost U t (fun b => 2 ≤ b ∧ ε < D N b) N ≤ (c : ℕ∞) →
      trialIndex D (timedMachineOrder U t) N ε <
        ((2 ^ (c + 2 * Nat.log2 N + 4) : ℕ) : ℕ∞)) ∧
    (timedDescCost U t (fun b => 2 ≤ b ∧ ∃ M ≥ N, ε < D M b) N ≤ (c : ℕ∞) →
      persistentTrialIndex D (timedMachineOrder U t) N ε <
        ((2 ^ (c + 2 * Nat.log2 N + 4) : ℕ) : ℕ∞)) ∧
    (plainDescCost U (fun b => 2 ≤ b ∧ ε < D N b) N ≤ (c : ℕ∞) →
      trialIndex D (plainMachineOrder U) N ε <
        ((2 ^ (c + 2 * Nat.log2 N + 4) : ℕ) : ℕ∞)) ∧
    (plainDescCost U (fun b => 2 ≤ b ∧ ∃ M ≥ N, ε < D M b) N ≤ (c : ℕ∞) →
      persistentTrialIndex D (plainMachineOrder U) N ε <
        ((2 ^ (c + 2 * Nat.log2 N + 4) : ℕ) : ℕ∞)) := by
  have hpow_mono : ∀ {a b : ℕ}, a ≤ b →
      ((2 ^ (a + 2 * Nat.log2 N + 4) : ℕ) : ℕ∞) ≤
        ((2 ^ (b + 2 * Nat.log2 N + 4) : ℕ) : ℕ∞) := fun hab =>
    Nat.cast_le.mpr (Nat.pow_le_pow_right (by decide) (by omega))
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro hle
    obtain ⟨b, hb_in, h2, hfail⟩ := (timedDescCost_le_natCast_iff U t _ N c).mp hle
    obtain ⟨p, hpL, hev⟩ := (mem_optionOutputs_iff _ c b).mp hb_in
    have hout : machineTimedSlotOut U t N p = b := by
      unfold machineTimedSlotOut; rw [hev]; rfl
    have hlt := (trialIndex_slotRepairedOrder_lt_pow D (machineTimedSlotOut U t) hN
      (hout.symm ▸ h2)).1 (hout.symm ▸ hfail)
    exact hlt.2.trans_le (hpow_mono hpL)
  · intro hle
    obtain ⟨b, hb_in, h2, hpers⟩ := (timedDescCost_le_natCast_iff U t _ N c).mp hle
    obtain ⟨p, hpL, hev⟩ := (mem_optionOutputs_iff _ c b).mp hb_in
    have hout : machineTimedSlotOut U t N p = b := by
      unfold machineTimedSlotOut; rw [hev]; rfl
    have hlt := (trialIndex_slotRepairedOrder_lt_pow D (machineTimedSlotOut U t) hN
      (hout.symm ▸ h2)).2 (hout.symm ▸ hpers)
    exact hlt.2.trans_le (hpow_mono hpL)
  · intro hle
    obtain ⟨b, hb_in, h2, hfail⟩ := (plainDescCost_le_natCast_iff U _ N c).mp hle
    obtain ⟨p, hpL, hev⟩ := (mem_optionOutputs_iff _ c b).mp hb_in
    have hout : machinePlainSlotOut U N p = b := by
      unfold machinePlainSlotOut; rw [hev]; rfl
    have hlt := (trialIndex_slotRepairedOrder_lt_pow D (machinePlainSlotOut U) hN
      (hout.symm ▸ h2)).1 (hout.symm ▸ hfail)
    exact hlt.2.trans_le (hpow_mono hpL)
  · intro hle
    obtain ⟨b, hb_in, h2, hpers⟩ := (plainDescCost_le_natCast_iff U _ N c).mp hle
    obtain ⟨p, hpL, hev⟩ := (mem_optionOutputs_iff _ c b).mp hb_in
    have hout : machinePlainSlotOut U N p = b := by
      unfold machinePlainSlotOut; rw [hev]; rfl
    have hlt := (trialIndex_slotRepairedOrder_lt_pow D (machinePlainSlotOut U) hN
      (hout.symm ▸ h2)).2 (hout.symm ▸ hpers)
    exact hlt.2.trans_le (hpow_mono hpL)

/-- Normalized binary entropy rate `a(ε) = I(ε) / ln 2` (`docs/phase96-dispatch.md`). -/
noncomputable def binaryRateA (ε : ℝ) : ℝ :=
  bernoulliRateI ε / Real.log 2

/-- Extended-real normalized description cost `C(N) / N` (`⊤` when `C(N) = ⊤`, `(c : ℝ) / N` when
`C(N) = c`; "infinities cause no exception", `Resources/README.md` §3). -/
noncomputable def scaledDescCost (C : ℕ → ℕ∞) (N : ℕ) : EReal :=
  match C N with
  | ⊤ => ⊤
  | (c : ℕ) => (((c : ℝ) / (N : ℝ)) : EReal)

theorem scaledDescCost_mono {C₁ C₂ : ℕ → ℕ∞} (h12 : ∀ N, C₁ N ≤ C₂ N) (N : ℕ) :
    scaledDescCost C₁ N ≤ scaledDescCost C₂ N := by
  unfold scaledDescCost
  rcases hC₂ : C₂ N with _ | c₂
  · exact le_top
  · rcases hC₁ : C₁ N with _ | c₁
    · exfalso
      have hle := h12 N
      rw [hC₁, hC₂] at hle
      exact not_le_of_gt (ENat.natCast_lt_top c₂) hle
    · have hc12 : c₁ ≤ c₂ := by
        have := h12 N; rw [hC₁, hC₂] at this; exact Nat.cast_le.mp this
      exact EReal.coe_le_coe_iff.mpr
        (div_le_div_of_nonneg_right (by exact_mod_cast hc12) (Nat.cast_nonneg N))

private lemma sq_le_two_mul_two_pow (m : ℕ) :
    m ^ 2 ≤ 2 * 2 ^ m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rcases lt_or_ge m 3 with hlt | hge
    · interval_cases m <;> decide
    · have hstep : (m + 1) ^ 2 ≤ 2 * m ^ 2 := by
        have : 2 * m + 1 ≤ m * m := by nlinarith
        nlinarith
      calc
        (m + 1) ^ 2 ≤ 2 * m ^ 2 := hstep
        _ ≤ 2 * (2 * 2 ^ m) := Nat.mul_le_mul_left 2 ih
        _ = 2 * 2 ^ (m + 1) := by rw [pow_succ]; ring

private lemma log2_sq_le_two_mul {N : ℕ} (hN : 1 ≤ N) :
    (Nat.log2 N) ^ 2 ≤ 2 * N := by
  have hpow : 2 ^ Nat.log2 N ≤ N := (Nat.le_log2 (by omega)).mp le_rfl
  exact (sq_le_two_mul_two_pow (Nat.log2 N)).trans (Nat.mul_le_mul_left 2 hpow)

/-- **Core asymptotic rank-to-description `liminf` transfer** (`Resources/README.md` §§2–3 Eq. (1)–(2)):
Whenever a trial-index sequence `J : ℕ → ℕ∞` (`∀ N, 1 ≤ J N`) and a cost sequence `C : ℕ → ℕ∞`
satisfy `C N ≤ c → J N < 2 ^ (c + 2 * Nat.log2 N + 4)` for `N ≥ 1`, any natural-log lower rate
`lam ≤ liminf N⁻¹ log J(N)` transfers directly to `lam / ln 2 ≤ liminf C(N) / N`. -/
theorem liminf_scaledDescCost_ge_of_log_rank_bound {J C : ℕ → ℕ∞} {lam : ℝ}
    (hJ1 : ∀ N : ℕ, 1 ≤ J N)
    (hbound : ∀ (N c : ℕ), 1 ≤ N → C N ≤ (c : ℕ∞) →
      J N < ((2 ^ (c + 2 * Nat.log2 N + 4) : ℕ) : ℕ∞))
    (hlim : (lam : EReal) ≤ Filter.liminf (scaledLogRange J) atTop) :
    ((lam / Real.log 2) : EReal) ≤ Filter.liminf (scaledDescCost C) atTop := by
  have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  by_cases hlam_pos : 0 < lam
  · rw [Filter.le_liminf_iff]
    intro y hy
    induction y using EReal.rec with
    | bot =>
      filter_upwards [eventually_ge_atTop 1] with N _
      unfold scaledDescCost
      cases C N with
      | top => exact bot_lt_top
      | coe c => exact EReal.bot_lt_coe _
    | top => exact (not_top_lt hy).elim
    | coe r =>
      have hr_lt : r < lam / Real.log 2 := EReal.coe_lt_coe_iff.mp hy
      let r' : ℝ := max 0 r
      have hr'_lt : r' < lam / Real.log 2 := max_lt (div_pos hlam_pos hlog2_pos) hr_lt
      have hr_le_r' : r ≤ r' := le_max_right 0 r
      let lam' : ℝ := (r' * Real.log 2 + lam) / 2
      have hrlam' : r' * Real.log 2 < lam' := by
        dsimp [lam']
        have := (lt_div_iff₀ hlog2_pos).mp hr'_lt
        linarith
      have hlam'_lt : lam' < lam := by
        dsimp [lam']
        have := (lt_div_iff₀ hlog2_pos).mp hr'_lt
        linarith
      have hgap_pos : 0 < lam' / Real.log 2 - r' := by
        rw [sub_pos, lt_div_iff₀ hlog2_pos]
        exact hrlam'
      let δ : ℝ := lam' / Real.log 2 - r'
      have hδ_pos : 0 < δ := hgap_pos
      have hevJ : ∀ᶠ N : ℕ in atTop, (lam' : EReal) < scaledLogRange J N := by
        rw [Filter.le_liminf_iff] at hlim
        exact hlim (lam' : EReal) (EReal.coe_lt_coe_iff.mpr hlam'_lt)
      obtain ⟨N₁, hN₁⟩ := exists_nat_gt ((16 / δ) ^ 2 + 16 / δ + 2)
      filter_upwards [hevJ, eventually_ge_atTop (max 1 N₁)] with N hJN hN
      have hN1 : 1 ≤ N := (le_max_left 1 N₁).trans hN
      have hN_ge : (N₁ : ℝ) ≤ (N : ℝ) := by exact_mod_cast (le_max_right 1 N₁).trans hN
      have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
      have hoverhead_lt : (2 * (Nat.log2 N : ℝ) + 4) / (N : ℝ) < δ := by
        have hsqN : ((Nat.log2 N : ℝ)) ^ 2 ≤ 2 * (N : ℝ) := by
          exact_mod_cast log2_sq_le_two_mul hN1
        have hN_big : (16 / δ) ^ 2 + 16 / δ + 2 < (N : ℝ) := hN₁.trans_le hN_ge
        have hlog_lt : 2 * (Nat.log2 N : ℝ) < (δ / 2) * (N : ℝ) := by
          have hsq_lt : (2 * (Nat.log2 N : ℝ)) ^ 2 < ((δ / 2) * (N : ℝ)) ^ 2 := by
            have h16_pos : 0 < 16 / δ := div_pos (by norm_num) hδ_pos
            have h1 : (16 / δ) ^ 2 < (N : ℝ) := by linarith
            have h2 : 8 < (δ ^ 2 / 4) * (N : ℝ) := by
              have h16 : (16 / δ) ^ 2 * (δ ^ 2 / 4) = 64 := by field_simp [hδ_pos.ne']; ring
              have hm := mul_lt_mul_of_pos_right h1 (show 0 < δ ^ 2 / 4 by positivity)
              linarith
            nlinarith
          exact lt_of_pow_lt_pow_left₀ 2 (by positivity) hsq_lt
        have h4_lt : (4 : ℝ) < (δ / 2) * (N : ℝ) := by
          have h1 : 16 / δ < (N : ℝ) := by nlinarith [sq_nonneg (16 / δ)]
          have hm := (div_lt_iff₀ hδ_pos).mp h1
          linarith
        rw [div_lt_iff₀ hN_pos]
        linarith
      unfold scaledDescCost
      rcases hCN : C N with _ | c
      · exact EReal.coe_lt_top r
      · have hle_c : C N ≤ (c : ℕ∞) := by rw [hCN]; exact le_rfl
        have hJ_lt_pow := hbound N c hN1 hle_c
        rcases hJ_val : J N with _ | j
        · rw [hJ_val] at hJ_lt_pow
          exact absurd hJ_lt_pow (not_lt_of_ge le_top)
        · have hj1 : 1 ≤ j := by
            have := hJ1 N; rw [hJ_val] at this; exact Nat.cast_le.mp this
          have hj_pos : (0 : ℝ) < (j : ℝ) := by exact_mod_cast (show 0 < j by omega)
          have hj_lt : j < 2 ^ (c + 2 * Nat.log2 N + 4) := by
            rw [hJ_val] at hJ_lt_pow; exact Nat.cast_lt.mp hJ_lt_pow
          have hlog_j_gt : lam' * (N : ℝ) < Real.log (j : ℝ) := by
            unfold scaledLogRange at hJN
            rw [hJ_val] at hJN
            have hdiv_gt : lam' < Real.log (j : ℝ) / (N : ℝ) := EReal.coe_lt_coe_iff.mp hJN
            exact ((lt_div_iff₀ hN_pos).mp hdiv_gt)
          have hlog_j_lt : Real.log (j : ℝ) <
              ((c : ℝ) + 2 * (Nat.log2 N : ℝ) + 4) * Real.log 2 := by
            have hjR : (j : ℝ) < (2 : ℝ) ^ (c + 2 * Nat.log2 N + 4) := by exact_mod_cast hj_lt
            calc
              Real.log (j : ℝ) < Real.log ((2 : ℝ) ^ (c + 2 * Nat.log2 N + 4)) :=
                Real.log_lt_log hj_pos hjR
              _ = ((c + 2 * Nat.log2 N + 4 : ℕ) : ℝ) * Real.log 2 := Real.log_pow 2 _
              _ = ((c : ℝ) + 2 * (Nat.log2 N : ℝ) + 4) * Real.log 2 := by push_cast; ring
          have hc_div_gt : r' < (c : ℝ) / (N : ℝ) := by
            have h1 : lam' / Real.log 2 <
                ((c : ℝ) + 2 * (Nat.log2 N : ℝ) + 4) / (N : ℝ) := by
              rw [div_lt_div_iff₀ hlog2_pos hN_pos]
              nlinarith
            have hsplit : ((c : ℝ) + 2 * (Nat.log2 N : ℝ) + 4) / (N : ℝ) =
                (c : ℝ) / (N : ℝ) + (2 * (Nat.log2 N : ℝ) + 4) / (N : ℝ) := by ring
            rw [hsplit] at h1
            dsimp [δ] at hoverhead_lt
            linarith
          exact EReal.coe_lt_coe_iff.mpr (hr_le_r'.trans_lt hc_div_gt)
  · have hle0 : lam / Real.log 2 ≤ 0 :=
      div_nonpos_of_nonpos_of_nonneg (le_of_not_gt hlam_pos) hlog2_pos.le
    have h0_le : ((0 : ℝ) : EReal) ≤ Filter.liminf (scaledDescCost C) atTop := by
      rw [Filter.le_liminf_iff]
      intro y hy
      induction y using EReal.rec with
      | bot =>
        filter_upwards [eventually_ge_atTop 1] with N _
        unfold scaledDescCost
        cases C N with
        | top => exact bot_lt_top
        | coe c => exact EReal.bot_lt_coe _
      | top => exact (not_top_lt hy).elim
      | coe r =>
        have hr0 : r < 0 := EReal.coe_lt_coe_iff.mp hy
        filter_upwards [eventually_ge_atTop 1] with N _
        unfold scaledDescCost
        cases C N with
        | top => exact EReal.coe_lt_top r
        | coe c =>
          exact EReal.coe_lt_coe_iff.mpr (hr0.trans_le (by positivity))
    exact (EReal.coe_le_coe_iff.mpr hle0).trans h0_le

/-- **Pointwise B1 timed lower-rate transfer** (`Resources/README.md` §3 Eq. (2)):
for any `(U, t, x, ε)`, a lower rate `lam` on `persistentExtremeTrialIndex (timedMachineOrder U t)`
(such as GF-686's `I(ε)` on B1's computable witness `x`) implies `lam / ln 2 ≤ liminf C_x^t(N, ε) / N`
simultaneously across all four timed scans. -/
theorem pointwise_timedDescCost_liminf_ge_of_timedMachineOrder (U : DescriptionMachine)
    (t : ℕ → ℕ) (x : ℝ) (ε lam : ℝ)
    (hlim : (lam : EReal) ≤
      Filter.liminf
        (scaledLogRange (fun N => persistentExtremeTrialIndex (timedMachineOrder U t) x N ε))
        atTop) :
    ((lam / Real.log 2) : EReal) ≤
      Filter.liminf (scaledDescCost (fun N => timedPersistentExtremeCost U t x N ε)) atTop ∧
    ((lam / Real.log 2) : EReal) ≤
      Filter.liminf (scaledDescCost (fun N => timedExtremeCost U t x N ε)) atTop ∧
    ((lam / Real.log 2) : EReal) ≤
      Filter.liminf (scaledDescCost (fun N => timedPersistentStarCost U t x N ε)) atTop ∧
    ((lam / Real.log 2) : EReal) ≤
      Filter.liminf (scaledDescCost (fun N => timedStarCost U t x N ε)) atTop := by
  have hPE : ((lam / Real.log 2) : EReal) ≤
      Filter.liminf (scaledDescCost (fun N => timedPersistentExtremeCost U t x N ε)) atTop :=
    liminf_scaledDescCost_ge_of_log_rank_bound
      (fun N => one_le_persistentTrialIndex _ _ N ε)
      (fun N c hN hle => (trialIndex_machineOrder_lt_of_descCost_le U t _ hN).2.1 hle)
      hlim
  have hup : ∀ C : ℕ → ℕ∞,
      (∀ N, timedPersistentExtremeCost U t x N ε ≤ C N) →
      ((lam / Real.log 2) : EReal) ≤ Filter.liminf (scaledDescCost C) atTop := by
    intro C hle
    exact hPE.trans (Filter.liminf_le_liminf
      (Eventually.of_forall fun N => scaledDescCost_mono hle N))
  exact ⟨hPE,
    hup _ (fun N => (four_descCosts_chain_and_mono_eps U t x N ε).2.1.1),
    hup _ (fun N => (four_descCosts_chain_and_mono_eps U t x N ε).2.1.2.1),
    hup _ (fun N =>
      (four_descCosts_chain_and_mono_eps U t x N ε).2.1.1.trans
        (four_descCosts_chain_and_mono_eps U t x N ε).2.1.2.2.1)⟩

/-- **Pointwise literal upper-rate transfer** (`Description/README.md` §2 & `Resources/README.md` §3):
given `lit : LiteralBranch U`, if `limsup N⁻¹ log J_S(naturalBaseList, x, N, ε) ≤ lam`,
then `limsup C_{x, S}(N, ε) / N ≤ lam / ln 2` (hence across all four plain scans), and likewise for
every clock `t` eventually permitting the literal copy of the natural star winner `F_* = J_S + 1`. -/
theorem pointwise_descCost_limsup_le_of_naturalStarTrialIndex {U : DescriptionMachine}
    (lit : LiteralBranch U) (x : ℝ) (ε lam : ℝ)
    (hlim : Filter.limsup (scaledLogRange (fun N => starTrialIndex naturalBaseList x N ε)) atTop ≤
      (lam : EReal)) :
    Filter.limsup (scaledDescCost (fun N => plainStarCost U x N ε)) atTop ≤
      ((lam / Real.log 2) : EReal) ∧
    (∀ t : ℕ → ℕ,
      (∀ᶠ N : ℕ in atTop, ∀ F : ℕ,
        firstBadBase (fun M b => starDiscrepancy b x M) N ε = (F : ℕ∞) →
        lit.stepBound N F ≤ t N) →
      Filter.limsup (scaledDescCost (fun N => timedStarCost U t x N ε)) atTop ≤
        ((lam / Real.log 2) : EReal)) := by
  have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hhelper : ∀ (C : ℕ → ℕ∞),
      (∀ᶠ N : ℕ in atTop, ∀ J : ℕ, 1 ≤ J →
        starTrialIndex naturalBaseList x N ε = (J : ℕ∞) →
        C N ≤ ((bitLen (J + 1) + lit.c_lit : ℕ) : ℕ∞)) →
      Filter.limsup (scaledDescCost C) atTop ≤ ((lam / Real.log 2) : EReal) := by
    intro C hC_ev
    rw [Filter.limsup_le_iff]
    intro y hy
    induction y using EReal.rec with
    | bot => exact (not_lt_bot hy).elim
    | top =>
      have hmid : (lam : EReal) < (((lam + 1 : ℝ)) : EReal) :=
        EReal.coe_lt_coe_iff.mpr (by linarith)
      have hevJ : ∀ᶠ N : ℕ in atTop,
          scaledLogRange (fun N => starTrialIndex naturalBaseList x N ε) N <
            (((lam + 1 : ℝ)) : EReal) := by
        rw [Filter.limsup_le_iff] at hlim
        exact hlim _ hmid
      filter_upwards [hevJ, hC_ev, eventually_ge_atTop 1] with N hJN hCN _
      have hJ1 : (1 : ℕ∞) ≤ starTrialIndex naturalBaseList x N ε :=
        one_le_trialIndex (fun M b => starDiscrepancy b x M) naturalBaseList N ε
      rcases hJ_eq : starTrialIndex naturalBaseList x N ε with _ | J
      · unfold scaledLogRange at hJN
        dsimp only at hJN
        rw [hJ_eq] at hJN
        exact absurd hJN (not_lt_of_ge le_top)
      · rw [hJ_eq] at hJ1
        have hCN_le := hCN J (Nat.cast_le.mp hJ1) hJ_eq
        unfold scaledDescCost
        rcases hC_eq : C N with _ | c
        · rw [hC_eq] at hCN_le
          exact absurd hCN_le (not_le_of_gt (ENat.natCast_lt_top _))
        · exact EReal.coe_lt_top _
    | coe u =>
      have hlam_u : lam / Real.log 2 < u := EReal.coe_lt_coe_iff.mp hy
      let lam' : ℝ := (lam + u * Real.log 2) / 2
      have hlam_lt_lam' : lam < lam' := by
        dsimp [lam']
        have := (div_lt_iff₀ hlog2_pos).mp hlam_u
        linarith
      have hlam'_lt_u : lam' / Real.log 2 < u := by
        rw [div_lt_iff₀ hlog2_pos]
        dsimp [lam']
        have := (div_lt_iff₀ hlog2_pos).mp hlam_u
        linarith
      have hevJ : ∀ᶠ N : ℕ in atTop,
          scaledLogRange (fun N => starTrialIndex naturalBaseList x N ε) N < (lam' : EReal) := by
        rw [Filter.limsup_le_iff] at hlim
        exact hlim (lam' : EReal) (EReal.coe_lt_coe_iff.mpr hlam_lt_lam')
      let K_const : ℝ := (lit.c_lit : ℝ) + 3
      obtain ⟨N₁, hN₁⟩ := exists_nat_gt (K_const / (u - lam' / Real.log 2) + 2)
      filter_upwards [hevJ, hC_ev, eventually_ge_atTop (max 1 N₁)] with N hJN hCN hN
      have hN1 : 1 ≤ N := (le_max_left 1 N₁).trans hN
      have hN_ge : (N₁ : ℝ) ≤ (N : ℝ) := by exact_mod_cast (le_max_right 1 N₁).trans hN
      have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
      have hJ1 : (1 : ℕ∞) ≤ starTrialIndex naturalBaseList x N ε :=
        one_le_trialIndex (fun M b => starDiscrepancy b x M) naturalBaseList N ε
      rcases hJ_eq : starTrialIndex naturalBaseList x N ε with _ | J
      · unfold scaledLogRange at hJN
        dsimp only at hJN
        rw [hJ_eq] at hJN
        exact absurd hJN (not_lt_of_ge le_top)
      · rw [hJ_eq] at hJ1
        have hJ1_nat : 1 ≤ J := Nat.cast_le.mp hJ1
        have hJ_pos : (0 : ℝ) < (J : ℝ) := by exact_mod_cast (show 0 < J by omega)
        have hlogJ_lt : Real.log (J : ℝ) < lam' * (N : ℝ) := by
          unfold scaledLogRange at hJN
          dsimp only at hJN
          rw [hJ_eq] at hJN
          have := EReal.coe_lt_coe_iff.mp hJN
          exact (div_lt_iff₀ hN_pos).mp this
        have hblJ_le : ((Nat.log2 J : ℝ)) * Real.log 2 ≤ Real.log (J : ℝ) := by
          have hpow : (2 : ℝ) ^ Nat.log2 J ≤ (J : ℝ) := by
            exact_mod_cast (Nat.le_log2 (by omega : J ≠ 0)).mp le_rfl
          have := Real.log_le_log (pow_pos two_pos _) hpow
          rwa [Real.log_pow] at this
        have hblS_le : (bitLen (J + 1) : ℝ) ≤ (Nat.log2 J : ℝ) + 2 := by
          have h1 := (bitLen_succ_carry_iff hJ1_nat).2.1
          have h2 := (bitLen_spec_and_log2 (show 0 < J by omega)).2.2.2
          have : bitLen (J + 1) ≤ Nat.log2 J + 2 := by omega
          exact_mod_cast this
        have hCN_le := hCN J hJ1_nat hJ_eq
        unfold scaledDescCost
        rcases hC_eq : C N with _ | c
        · rw [hC_eq] at hCN_le
          exact absurd hCN_le (not_le_of_gt (ENat.natCast_lt_top _))
        · rw [hC_eq] at hCN_le
          have hc_le : (c : ℝ) ≤ (bitLen (J + 1) : ℝ) + (lit.c_lit : ℝ) := by
            exact_mod_cast Nat.cast_le.mp hCN_le
          have hc_lt_u : (c : ℝ) / (N : ℝ) < u := by
            have h1 : (Nat.log2 J : ℝ) < (lam' / Real.log 2) * (N : ℝ) := by
              rw [div_mul_eq_mul_div, lt_div_iff₀ hlog2_pos]
              linarith
            have h2 : K_const < (u - lam' / Real.log 2) * (N : ℝ) := by
              have hgap : 0 < u - lam' / Real.log 2 := sub_pos.mpr hlam'_lt_u
              have hltN : K_const / (u - lam' / Real.log 2) < (N : ℝ) := by linarith
              have := (div_lt_iff₀ hgap).mp hltN
              linarith
            rw [div_lt_iff₀ hN_pos]
            dsimp [K_const] at h2
            linarith
          exact EReal.coe_lt_coe_iff.mpr hc_lt_u
  have hF_of_J : ∀ (N J : ℕ), 1 ≤ J →
      starTrialIndex naturalBaseList x N ε = (J : ℕ∞) →
      firstBadBase (fun M b => starDiscrepancy b x M) N ε = ((J + 1 : ℕ) : ℕ∞) ∧
      IsStarFailure x N ε (J + 1) := by
    intro N J hJ1 hJ_eq
    have hbridge := trialIndex_naturalBaseList_add_one (fun M b => starDiscrepancy b x M) N ε
    change starTrialIndex naturalBaseList x N ε + 1 = _ at hbridge
    rw [hJ_eq] at hbridge
    have hF_eq : firstBadBase (fun M b => starDiscrepancy b x M) N ε = ((J + 1 : ℕ) : ℕ∞) := by
      rw [← hbridge]; exact_mod_cast rfl
    have hleJ : starTrialIndex naturalBaseList x N ε ≤ (J : ℕ∞) := by rw [hJ_eq]
    obtain ⟨j, hj1, hjJ, hfail_j⟩ := (trialIndex_le_natCast_iff _ naturalBaseList N J ε).mp hleJ
    have hj_eq_J : j = J := by
      by_contra hne
      have hj_lt : j ≤ J - 1 := by omega
      have hgt : ((J - 1 : ℕ) : ℕ∞) < starTrialIndex naturalBaseList x N ε := by
        rw [hJ_eq]; exact_mod_cast (show J - 1 < J by omega)
      have hpass := (natCast_lt_trialIndex_iff _ naturalBaseList N (J - 1) ε).mp hgt j hj1 hj_lt
      exact (not_le_of_gt hfail_j) hpass
    subst hj_eq_J
    exact ⟨hF_eq, ⟨by omega, hfail_j⟩⟩
  refine ⟨hhelper _ ?_, fun t ht_ev => hhelper _ ?_⟩
  · filter_upwards [eventually_ge_atTop 1] with N hN1 J hJ1 hJ_eq
    obtain ⟨_, hfail⟩ := hF_of_J N J hJ1 hJ_eq
    exact (literal_winner_cost_sandwich lit hN1 (by omega) hfail).1
  · filter_upwards [ht_ev, eventually_ge_atTop 1] with N htN hN1 J hJ1 hJ_eq
    obtain ⟨hF_eq, hfail⟩ := hF_of_J N J hJ1 hJ_eq
    exact ((literal_winner_cost_sandwich lit hN1 (by omega) hfail).2.2 t (htN (J + 1) hF_eq)).2.1

/-- Sufficient clock-adequacy condition (`Description/README.md` §2):
any superlinear clock `t(N) / N → ∞` eventually exceeds `A * (1 + bitLen N + bitLen F_*)` whenever
`limsup N⁻¹ log J_S(naturalBaseList) ≤ lam` (`0 < lam`). -/
theorem adequate_clock_of_superlinear {U : DescriptionMachine} (lit : LiteralBranch U)
    (A : ℕ) (hstep : ∀ N b : ℕ, 1 ≤ N → 2 ≤ b → lit.stepBound N b ≤ A * (1 + bitLen N + bitLen b))
    (x : ℝ) (ε lam : ℝ) (hlam : 0 < lam)
    (hlim : Filter.limsup (scaledLogRange (fun N => starTrialIndex naturalBaseList x N ε)) atTop ≤
      (lam : EReal))
    {t : ℕ → ℕ} (ht : Tendsto (fun N : ℕ => (t N : ℝ) / (N : ℝ)) atTop atTop) :
    ∀ᶠ N : ℕ in atTop, ∀ F : ℕ,
      firstBadBase (fun M b => starDiscrepancy b x M) N ε = (F : ℕ∞) →
      lit.stepBound N F ≤ t N := by
  have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  let lam' : ℝ := lam + 1
  have hevJ : ∀ᶠ N : ℕ in atTop,
      scaledLogRange (fun N => starTrialIndex naturalBaseList x N ε) N < (lam' : EReal) := by
    rw [Filter.limsup_le_iff] at hlim
    exact hlim (lam' : EReal) (EReal.coe_lt_coe_iff.mpr (by dsimp [lam']; linarith))
  let slope : ℝ := ((A : ℝ) + 1) * (lam' / Real.log 2 + 6)
  have hevt : ∀ᶠ N : ℕ in atTop, slope ≤ (t N : ℝ) / (N : ℝ) :=
    ht.eventually (eventually_ge_atTop slope)
  filter_upwards [hevJ, hevt, eventually_ge_atTop 2] with N hJN htN hN2 F hF_eq
  have hN1 : 1 ≤ N := by omega
  have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hF2 : 2 ≤ F := by
    have := two_le_firstBadBase (fun M b => starDiscrepancy b x M) N ε
    rw [hF_eq] at this
    exact Nat.cast_le.mp this
  have hJ_eq : starTrialIndex naturalBaseList x N ε = ((F - 1 : ℕ) : ℕ∞) := by
    have hbridge := trialIndex_naturalBaseList_add_one (fun M b => starDiscrepancy b x M) N ε
    change starTrialIndex naturalBaseList x N ε + 1 = _ at hbridge
    rw [hF_eq] at hbridge
    rcases hJ : starTrialIndex naturalBaseList x N ε with _ | J
    · unfold scaledLogRange at hJN
      dsimp only at hJN
      rw [hJ] at hJN
      exact absurd hJN (not_lt_of_ge le_top)
    · have hJ' : starTrialIndex naturalBaseList x N ε = (J : ℕ∞) := hJ
      rw [hJ'] at hbridge
      have hJF : J + 1 = F := Nat.cast_injective hbridge
      change (J : ℕ∞) = ((F - 1 : ℕ) : ℕ∞)
      congr 1; omega
  let J := F - 1
  have hJ1 : 1 ≤ J := by dsimp [J]; omega
  have hJF : J + 1 = F := by dsimp [J]; omega
  unfold scaledLogRange at hJN
  dsimp only at hJN
  rw [hJ_eq] at hJN
  have hlogJ : Real.log (J : ℝ) < lam' * (N : ℝ) :=
    (div_lt_iff₀ hN_pos).mp (EReal.coe_lt_coe_iff.mp hJN)
  have hblJ : ((Nat.log2 J : ℝ)) * Real.log 2 ≤ Real.log (J : ℝ) := by
    have hpow : (2 : ℝ) ^ Nat.log2 J ≤ (J : ℝ) := by
      exact_mod_cast (Nat.le_log2 (by omega : J ≠ 0)).mp le_rfl
    have := Real.log_le_log (pow_pos two_pos _) hpow
    rwa [Real.log_pow] at this
  have hblF : (bitLen F : ℝ) ≤ (lam' / Real.log 2) * (N : ℝ) + 2 := by
    have h1 := (bitLen_succ_carry_iff hJ1).2.1
    rw [hJF] at h1
    have h2 := (bitLen_spec_and_log2 (show 0 < J by omega)).2.2.2
    have h3 : (bitLen F : ℝ) ≤ (Nat.log2 J : ℝ) + 2 := by
      exact_mod_cast (show bitLen F ≤ Nat.log2 J + 2 by omega)
    have h4 : (Nat.log2 J : ℝ) ≤ (lam' / Real.log 2) * (N : ℝ) := by
      rw [div_mul_eq_mul_div, le_div_iff₀ hlog2_pos]
      linarith
    linarith
  have hblN : (bitLen N : ℝ) ≤ (N : ℝ) + 1 := by
    have hpow : 2 ^ Nat.log2 N ≤ N := (Nat.le_log2 (by omega)).mp le_rfl
    have hlin : Nat.log2 N < 2 ^ Nat.log2 N := Nat.lt_two_pow_self
    have hbl := (bitLen_spec_and_log2 (show 0 < N by omega)).2.2.2
    exact_mod_cast (show bitLen N ≤ N + 1 by omega)
  -- Wait: bitLen N ≤ 2 * √N + 1 ≤ 2 * N + 1; in fact bitLen N ≤ N + 1:
  have hboundR : ((A * (1 + bitLen N + bitLen F) : ℕ) : ℝ) ≤ (t N : ℝ) := by
    have ht_mul : slope * (N : ℝ) ≤ (t N : ℝ) := (le_div_iff₀ hN_pos).mp htN
    have hN2R : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN2
    push_cast
    dsimp [slope] at ht_mul
    have hA_nn : (0 : ℝ) ≤ (A : ℝ) := Nat.cast_nonneg A
    have hsum_le : 1 + (bitLen N : ℝ) + (bitLen F : ℝ) ≤
        (lam' / Real.log 2 + 6) * (N : ℝ) := by
      have : 1 + ((N : ℝ) + 1) + ((lam' / Real.log 2) * (N : ℝ) + 2) ≤
          (lam' / Real.log 2 + 6) * (N : ℝ) := by nlinarith
      linarith
    have hA_mul : (A : ℝ) * (1 + (bitLen N : ℝ) + (bitLen F : ℝ)) ≤
        ((A : ℝ) + 1) * ((lam' / Real.log 2 + 6) * (N : ℝ)) := by
      have hpos_rhs : 0 ≤ (lam' / Real.log 2 + 6) * (N : ℝ) := by
        have : 0 < lam' := by dsimp [lam']; linarith
        positivity
      calc
        (A : ℝ) * (1 + (bitLen N : ℝ) + (bitLen F : ℝ))
            ≤ (A : ℝ) * ((lam' / Real.log 2 + 6) * (N : ℝ)) :=
          mul_le_mul_of_nonneg_left hsum_le hA_nn
        _ ≤ ((A : ℝ) + 1) * ((lam' / Real.log 2 + 6) * (N : ℝ)) :=
          mul_le_mul_of_nonneg_right (by linarith) hpos_rhs
    linarith
  exact (hstep N F hN1 hF2).trans (Nat.cast_le.mp hboundR)

/-- **Unconditional Measure-Theoretic Description-Cost Lower Law** (`Description/README.md` §2 &
`Resources/README.md` §3):
Under subexponential Fourier decay (`∀ A > 0`, including every polynomial Fourier-decay measure
and Lebesgue measure), for any `U : DescriptionMachine`, there exists **one Borel set `Ω`
(`μ Ω = 1`)** on which every `x ∈ Ω` is `AbsoluteNormal` and simultaneously satisfies
`a(ε) = I(ε) / ln 2 ≤ liminf C_x(N, ε) / N ≤ liminf C_x^t(N, ε) / N` across **all** real tolerances
`ε ∈ (0, 1)`, **all four scans** (`PE, E, PS, S`), and **every** clock `t : ℕ → ℕ` (with zero
measure intersection over clocks). -/
theorem ae_subexponential_plain_and_timed_descCost_lower_law (μ : Measure ℝ)
    [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    (U : DescriptionMachine) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          (binaryRateA ε : EReal) ≤
            Filter.liminf (scaledDescCost (fun N => plainPersistentExtremeCost U x N ε)) atTop ∧
          (binaryRateA ε : EReal) ≤
            Filter.liminf (scaledDescCost (fun N => plainExtremeCost U x N ε)) atTop ∧
          (binaryRateA ε : EReal) ≤
            Filter.liminf (scaledDescCost (fun N => plainPersistentStarCost U x N ε)) atTop ∧
          (binaryRateA ε : EReal) ≤
            Filter.liminf (scaledDescCost (fun N => plainStarCost U x N ε)) atTop ∧
          ∀ t : ℕ → ℕ,
            (binaryRateA ε : EReal) ≤
              Filter.liminf (scaledDescCost (fun N => timedPersistentExtremeCost U t x N ε)) atTop ∧
            (binaryRateA ε : EReal) ≤
              Filter.liminf (scaledDescCost (fun N => timedExtremeCost U t x N ε)) atTop ∧
            (binaryRateA ε : EReal) ≤
              Filter.liminf (scaledDescCost (fun N => timedPersistentStarCost U t x N ε)) atTop ∧
            (binaryRateA ε : EReal) ≤
              Filter.liminf (scaledDescCost (fun N => timedStarCost U t x N ε)) atTop := by
  have hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ plainMachineOrder U j :=
    (slotRepairedOrder_master (machinePlainSlotOut U)).1
  obtain ⟨Ω, hΩ_meas, hΩ_prob, hΩ_spec⟩ :=
    ae_subexponential_orderFree_lower_trialIndex_law μ hsubexp (plainMachineOrder U) hL2
  refine ⟨Ω, hΩ_meas, hΩ_prob, fun x hx => ?_⟩
  obtain ⟨hx_an, hx_rates⟩ := hΩ_spec x hx
  refine ⟨hx_an, fun ε hε => ?_⟩
  obtain ⟨_, hPE_rank, _, _, _⟩ := hx_rates ε hε
  have hPE_plain : (binaryRateA ε : EReal) ≤
      Filter.liminf (scaledDescCost (fun N => plainPersistentExtremeCost U x N ε)) atTop := by
    unfold binaryRateA
    exact liminf_scaledDescCost_ge_of_log_rank_bound
      (fun N => one_le_persistentTrialIndex _ _ N ε)
      (fun N c hN hle =>
        (trialIndex_machineOrder_lt_of_descCost_le U (fun _ => 0) _ hN).2.2.2 hle)
      hPE_rank
  have hup : ∀ C : ℕ → ℕ∞,
      (∀ N, plainPersistentExtremeCost U x N ε ≤ C N) →
      (binaryRateA ε : EReal) ≤ Filter.liminf (scaledDescCost C) atTop := by
    intro C hle
    exact hPE_plain.trans (Filter.liminf_le_liminf
      (Eventually.of_forall fun N => scaledDescCost_mono hle N))
  refine ⟨hPE_plain,
    hup _ (fun N => (four_descCosts_chain_and_mono_eps U (fun _ => 0) x N ε).1.1),
    hup _ (fun N => (four_descCosts_chain_and_mono_eps U (fun _ => 0) x N ε).1.2.1),
    hup _ (fun N =>
      (four_descCosts_chain_and_mono_eps U (fun _ => 0) x N ε).1.1.trans
        (four_descCosts_chain_and_mono_eps U (fun _ => 0) x N ε).1.2.2.1),
    fun t => ⟨
      hup _ (fun N => plainDescCost_le_timedDescCost U t _ N),
      hup _ (fun N =>
        ((four_descCosts_chain_and_mono_eps U t x N ε).1.1).trans
          (plainDescCost_le_timedDescCost U t _ N)),
      hup _ (fun N =>
        ((four_descCosts_chain_and_mono_eps U t x N ε).1.2.1).trans
          (plainDescCost_le_timedDescCost U t _ N)),
      hup _ (fun N =>
        (((four_descCosts_chain_and_mono_eps U t x N ε).1.1).trans
          ((four_descCosts_chain_and_mono_eps U t x N ε).1.2.2.1)).trans
          (plainDescCost_le_timedDescCost U t _ N))⟩⟩

/-- **Simultaneous Two-Sided Measure-Theoretic Description-Cost Convergence Law**
(`Description/README.md` §2):
Under subexponential Fourier decay (`∀ A > 0`) and `Phase95Order.UpperTaperTestHypothesis`, given
`lit : LiteralBranch U`, there exists **one Borel set `Ω` (`μ Ω = 1`)** on which every `x ∈ Ω` is
`AbsoluteNormal` and simultaneously satisfies, for **all** `ε ∈ (0, 1)`:
1. `C_x(N, ε) / N → a(ε) = I(ε) / ln 2` across all four unrestricted scans;
2. For **every** clock `t : ℕ → ℕ` eventually permitting the literal copy of the natural star
   winner `F_*` (with zero measure intersection over clocks), `C_x^t(N, ε) / N → a(ε)` across all
   four timed scans. -/
theorem ae_subexponential_plain_and_timed_descCost_twoSided_law (μ : Measure ℝ)
    [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    (htaper : ∀ (r q q' : ℚ),
      0 < (r : ℝ) → (r : ℝ) < 1 →
      bernoulliRateI (r : ℝ) < (q' : ℝ) → (q' : ℝ) < (q : ℝ) →
        UpperTaperTestHypothesis (r : ℝ) (q : ℝ) (q' : ℝ))
    {U : DescriptionMachine} (lit : LiteralBranch U) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          Tendsto (scaledDescCost (fun N => plainPersistentExtremeCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          Tendsto (scaledDescCost (fun N => plainExtremeCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          Tendsto (scaledDescCost (fun N => plainPersistentStarCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          Tendsto (scaledDescCost (fun N => plainStarCost U x N ε))
            atTop (𝓝 (binaryRateA ε : EReal)) ∧
          ∀ t : ℕ → ℕ,
            (∀ᶠ N : ℕ in atTop, ∀ F : ℕ,
              firstBadBase (fun M b => starDiscrepancy b x M) N ε = (F : ℕ∞) →
              lit.stepBound N F ≤ t N) →
            Tendsto (scaledDescCost (fun N => timedPersistentExtremeCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => timedExtremeCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => timedPersistentStarCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            Tendsto (scaledDescCost (fun N => timedStarCost U t x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) := by
  obtain ⟨Ω_lo, hΩ_lo_meas, hΩ_lo_prob, hΩ_lo_spec⟩ :=
    ae_subexponential_plain_and_timed_descCost_lower_law μ hsubexp U
  obtain ⟨Ω_nat, hΩ_nat_meas, hΩ_nat_prob, hΩ_nat_spec⟩ :=
    ae_subexponential_orderFree_twoSided_trialIndex_law μ hsubexp htaper naturalBaseList
      (fun i j _ _ heq => by unfold naturalBaseList at heq; omega)
      (fun j hj => by unfold naturalBaseList; omega)
  let Ω := Ω_lo ∩ Ω_nat
  have hΩ_meas : MeasurableSet Ω := hΩ_lo_meas.inter hΩ_nat_meas
  have hΩ_prob : μ Ω = 1 :=
    (prob_compl_eq_zero_iff hΩ_meas).mp (by
      rw [Set.compl_inter]
      exact measure_union_null
        ((prob_compl_eq_zero_iff hΩ_lo_meas).mpr hΩ_lo_prob)
        ((prob_compl_eq_zero_iff hΩ_nat_meas).mpr hΩ_nat_prob))
  refine ⟨Ω, hΩ_meas, hΩ_prob, fun x ⟨hx_lo, hx_nat⟩ => ?_⟩
  obtain ⟨hx_an, hx_lo_rates⟩ := hΩ_lo_spec x hx_lo
  obtain ⟨_, hx_nat_rates⟩ := hΩ_nat_spec x hx_nat
  refine ⟨hx_an, fun ε hε => ?_⟩
  obtain ⟨hlo_PE, hlo_E, hlo_PS, hlo_S, hlo_timed⟩ := hx_lo_rates ε hε
  have hJS_tend := (hx_nat_rates ε hε).2.2.2
  have hJS_limsup :
      Filter.limsup (scaledLogRange (fun N => starTrialIndex naturalBaseList x N ε)) atTop ≤
        (bernoulliRateI ε : EReal) := by
    rw [hJS_tend.limsup_eq]
  obtain ⟨hup_plainS, hup_timedS⟩ :=
    pointwise_descCost_limsup_le_of_naturalStarTrialIndex lit x ε (bernoulliRateI ε) hJS_limsup
  change Filter.limsup (scaledDescCost (fun N => plainStarCost U x N ε)) atTop ≤
    (binaryRateA ε : EReal) at hup_plainS
  have hmono_ls : ∀ (C₁ C₂ : ℕ → ℕ∞),
      (∀ N, C₁ N ≤ C₂ N) →
      Filter.limsup (scaledDescCost C₂) atTop ≤ (binaryRateA ε : EReal) →
      Filter.limsup (scaledDescCost C₁) atTop ≤ (binaryRateA ε : EReal) := by
    intro C₁ C₂ hle hls
    refine (Filter.limsup_le_limsup (Eventually.of_forall fun N => scaledDescCost_mono hle N)
      (isCoboundedUnder_le_of_le atTop fun _ => bot_le)
      (isBoundedUnder_of ⟨⊤, fun _ => le_top⟩)).trans hls
  have htend : ∀ (C : ℕ → ℕ∞),
      (binaryRateA ε : EReal) ≤ Filter.liminf (scaledDescCost C) atTop →
      Filter.limsup (scaledDescCost C) atTop ≤ (binaryRateA ε : EReal) →
      Tendsto (scaledDescCost C) atTop (𝓝 (binaryRateA ε : EReal)) := fun C hli hls =>
    tendsto_of_le_liminf_of_limsup_le hli hls
      (isBoundedUnder_of ⟨⊤, fun _ => le_top⟩)
      (isBoundedUnder_of ⟨⊥, fun _ => bot_le⟩)
  have hch := fun N => (four_descCosts_chain_and_mono_eps U (fun _ => 0) x N ε).1
  refine ⟨
    htend _ hlo_PE (hmono_ls _ _ (fun N => (hch N).1.trans (hch N).2.2.1) hup_plainS),
    htend _ hlo_E (hmono_ls _ _ (fun N => (hch N).2.2.1) hup_plainS),
    htend _ hlo_PS (hmono_ls _ _ (fun N => (hch N).2.2.2) hup_plainS),
    htend _ hlo_S hup_plainS,
    fun t hadq => ?_⟩
  obtain ⟨hlo_tPE, hlo_tE, hlo_tPS, hlo_tS⟩ := hlo_timed t
  have hup_tS : Filter.limsup (scaledDescCost (fun N => timedStarCost U t x N ε)) atTop ≤
      (binaryRateA ε : EReal) := hup_timedS t hadq
  have hcht := fun N => (four_descCosts_chain_and_mono_eps U t x N ε).2.1
  exact ⟨
    htend _ hlo_tPE (hmono_ls _ _ (fun N => (hcht N).1.trans (hcht N).2.2.1) hup_tS),
    htend _ hlo_tE (hmono_ls _ _ (fun N => (hcht N).2.2.1) hup_tS),
    htend _ hlo_tPS (hmono_ls _ _ (fun N => (hcht N).2.2.2) hup_tS),
    htend _ hlo_tS hup_tS⟩

/-! ## 4. Uniform Lower-Tail Union Estimate (Package A2 Core — `Description/README.md` §4 Eq. (2)–(3)) -/

/-- General finite-set small/large failure split (`Description/README.md` §4 Eq. (2) & §8 item 3):
given small-base exception measure `≤ E_small` on `S ∩ S_small` and per-base failure measure `≤ v`
on `S \ S_small`, `μ(⋃ b ∈ S, G_b) ≤ v * |S \ S_small| + E_small ≤ v * |S| + E_small`. -/
theorem measure_biUnion_split_small_large_le {α : Type*} [MeasurableSpace α] (μ : Measure α)
    (S S_small : Finset ℕ) (G : ℕ → Set α) {v E_small : ℝ}
    (hv : 0 ≤ v) (hE : 0 ≤ E_small)
    (hsmall : μ (⋃ b ∈ S ∩ S_small, G b) ≤ ENNReal.ofReal E_small)
    (hlarge : ∀ b ∈ S \ S_small, μ (G b) ≤ ENNReal.ofReal v) :
    μ (⋃ b ∈ S, G b) ≤ ENNReal.ofReal (v * ((S \ S_small).card : ℝ) + E_small) ∧
    μ (⋃ b ∈ S, G b) ≤ ENNReal.ofReal (v * (S.card : ℝ) + E_small) := by
  have hcover : (⋃ b ∈ S, G b) ⊆ (⋃ b ∈ S \ S_small, G b) ∪ (⋃ b ∈ S ∩ S_small, G b) := by
    intro x hx
    rw [Set.mem_iUnion₂] at hx
    obtain ⟨b, hbS, hxb⟩ := hx
    by_cases hbsm : b ∈ S_small
    · exact Or.inr (Set.mem_iUnion₂.mpr ⟨b, mem_inter.mpr ⟨hbS, hbsm⟩, hxb⟩)
    · exact Or.inl (Set.mem_iUnion₂.mpr ⟨b, Finset.mem_sdiff.mpr ⟨hbS, hbsm⟩, hxb⟩)
  have hlarge_sum : μ (⋃ b ∈ S \ S_small, G b) ≤
      ENNReal.ofReal (v * ((S \ S_small).card : ℝ)) := by
    calc
      μ (⋃ b ∈ S \ S_small, G b) ≤ ∑ b ∈ S \ S_small, μ (G b) :=
        measure_biUnion_finset_le (S \ S_small) G
      _ ≤ ∑ _b ∈ S \ S_small, ENNReal.ofReal v := sum_le_sum hlarge
      _ = ((S \ S_small).card : ℝ≥0∞) * ENNReal.ofReal v := by simp
      _ = ENNReal.ofReal (((S \ S_small).card : ℝ)) * ENNReal.ofReal v := by
        rw [ENNReal.ofReal_natCast]
      _ = ENNReal.ofReal (v * ((S \ S_small).card : ℝ)) := by
        rw [← ENNReal.ofReal_mul (Nat.cast_nonneg _), mul_comm]
  have h1 : μ (⋃ b ∈ S, G b) ≤ ENNReal.ofReal (v * ((S \ S_small).card : ℝ) + E_small) := by
    calc
      μ (⋃ b ∈ S, G b)
          ≤ μ ((⋃ b ∈ S \ S_small, G b) ∪ (⋃ b ∈ S ∩ S_small, G b)) := measure_mono hcover
      _ ≤ μ (⋃ b ∈ S \ S_small, G b) + μ (⋃ b ∈ S ∩ S_small, G b) := measure_union_le _ _
      _ ≤ ENNReal.ofReal (v * ((S \ S_small).card : ℝ)) + ENNReal.ofReal E_small :=
        add_le_add hlarge_sum hsmall
      _ = ENNReal.ofReal (v * ((S \ S_small).card : ℝ) + E_small) := by
        rw [ENNReal.ofReal_add (by positivity) hE]
  have h2 : ENNReal.ofReal (v * ((S \ S_small).card : ℝ) + E_small) ≤
      ENNReal.ofReal (v * (S.card : ℝ) + E_small) := by
    apply ENNReal.ofReal_le_ofReal
    have hcard : ((S \ S_small).card : ℝ) ≤ (S.card : ℝ) := by
      exact_mod_cast card_le_card Finset.sdiff_subset
    nlinarith
  exact ⟨h1, h1.trans h2⟩

/-- Real power conversion `2 ^ (⌊log_2 h_N - u⌋₊ + 1) ≤ 2 * h_N * 2 ^ (-u)` for `0 < h_N` and
`0 ≤ log_2 h_N - u`. -/
theorem two_pow_floor_logb_add_one_le {h_N u : ℝ} (hh : 0 < h_N)
    (hnn : 0 ≤ Real.logb 2 h_N - u) :
    ((2 ^ (⌊Real.logb 2 h_N - u⌋₊ + 1) : ℕ) : ℝ) ≤ 2 * h_N * (2 : ℝ) ^ (-u) := by
  have hlog2_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hfl : (⌊Real.logb 2 h_N - u⌋₊ : ℝ) ≤ Real.logb 2 h_N - u := Nat.floor_le hnn
  have hpow_nat : ((2 ^ (⌊Real.logb 2 h_N - u⌋₊ + 1) : ℕ) : ℝ) =
      2 * (2 : ℝ) ^ (⌊Real.logb 2 h_N - u⌋₊ : ℝ) := by
    push_cast
    rw [pow_succ, mul_comm, Real.rpow_natCast]
  have hrpow_mono : (2 : ℝ) ^ (⌊Real.logb 2 h_N - u⌋₊ : ℝ) ≤
      (2 : ℝ) ^ (Real.logb 2 h_N - u) := by
    rw [Real.rpow_def_of_pos two_pos, Real.rpow_def_of_pos two_pos]
    exact Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_left hfl hlog2_pos.le)
  have hrpow_id : (2 : ℝ) ^ (Real.logb 2 h_N - u) = h_N * (2 : ℝ) ^ (-u) := by
    rw [Real.rpow_def_of_pos two_pos, Real.rpow_def_of_pos two_pos]
    unfold Real.logb
    have hexp : Real.log 2 * (Real.log h_N / Real.log 2 - u) =
        Real.log h_N + Real.log 2 * (-u) := by
      field_simp [hlog2_pos.ne']
      ring
    rw [hexp, Real.exp_add, Real.exp_log hh]
  rw [hpow_nat]
  nlinarith

/-- **A2 Uniform Candidate-Set Lower-Tail Union Bound** (`Description/README.md` §4 Eq. (2)–(3)):
Given any finite set `S` of candidate bases with `S.card ≤ 2 ^ (⌊log_2 h_N - u⌋₊ + 1)`
(`0 ≤ log_2 h_N - u`), small-base exception measure `μ(⋃ b ∈ S ∩ S_small, G_b) ≤ E_small`, and
uniform per-base failure measure `μ(G_b) ≤ C / h_N` on `S \ S_small` (`0 < h_N`, `0 ≤ C`,
`0 ≤ E_small`), the measure that any `b ∈ S` fails is `≤ 2 C · 2 ^ (-u) + E_small`. -/
theorem measure_biUnion_candidate_failures_le {α : Type*} [MeasurableSpace α] (μ : Measure α)
    (S S_small : Finset ℕ) (G : ℕ → Set α) {h_N C E_small u : ℝ}
    (hh : 0 < h_N) (hC : 0 ≤ C) (hE : 0 ≤ E_small)
    (hnn : 0 ≤ Real.logb 2 h_N - u)
    (hcard : S.card ≤ 2 ^ (⌊Real.logb 2 h_N - u⌋₊ + 1))
    (hsmall : μ (⋃ b ∈ S ∩ S_small, G b) ≤ ENNReal.ofReal E_small)
    (hlarge : ∀ b ∈ S \ S_small, μ (G b) ≤ ENNReal.ofReal (C / h_N)) :
    μ (⋃ b ∈ S, G b) ≤ ENNReal.ofReal (2 * C * (2 : ℝ) ^ (-u) + E_small) := by
  have hv : 0 ≤ C / h_N := div_nonneg hC hh.le
  have h1 := (measure_biUnion_split_small_large_le μ S S_small G hv hE hsmall hlarge).2
  refine h1.trans (ENNReal.ofReal_le_ofReal ?_)
  have hcardR : (S.card : ℝ) ≤ 2 * h_N * (2 : ℝ) ^ (-u) :=
    (by exact_mod_cast hcard : (S.card : ℝ) ≤ _).trans (two_pow_floor_logb_add_one_le hh hnn)
  have hmul : (C / h_N) * (S.card : ℝ) ≤ (C / h_N) * (2 * h_N * (2 : ℝ) ^ (-u)) :=
    mul_le_mul_of_nonneg_left hcardR hv
  have hsimp : (C / h_N) * (2 * h_N * (2 : ℝ) ^ (-u)) = 2 * C * (2 : ℝ) ^ (-u) := by
    field_simp [hh.ne']
  linarith

/-- Real-valued `.toReal` probability version of `measure_biUnion_candidate_failures_le`. -/
theorem prob_biUnion_candidate_failures_le {α : Type*} [MeasurableSpace α] (μ : Measure α)
    [IsFiniteMeasure μ] (S S_small : Finset ℕ) (G : ℕ → Set α) {h_N C E_small u : ℝ}
    (hh : 0 < h_N) (hC : 0 ≤ C) (hE : 0 ≤ E_small)
    (hnn : 0 ≤ Real.logb 2 h_N - u)
    (hcard : S.card ≤ 2 ^ (⌊Real.logb 2 h_N - u⌋₊ + 1))
    (hsmall : μ (⋃ b ∈ S ∩ S_small, G b) ≤ ENNReal.ofReal E_small)
    (hlarge : ∀ b ∈ S \ S_small, μ (G b) ≤ ENNReal.ofReal (C / h_N)) :
    (μ (⋃ b ∈ S, G b)).toReal ≤ 2 * C * (2 : ℝ) ^ (-u) + E_small := by
  have hm := measure_biUnion_candidate_failures_le μ S S_small G hh hC hE hnn hcard hsmall hlarge
  have hpos_rpow : 0 ≤ (2 : ℝ) ^ (-u) := Real.rpow_nonneg (by norm_num) (-u)
  have hrhs_nn : 0 ≤ 2 * C * (2 : ℝ) ^ (-u) + E_small := by positivity
  calc
    (μ (⋃ b ∈ S, G b)).toReal
        ≤ (ENNReal.ofReal (2 * C * (2 : ℝ) ^ (-u) + E_small)).toReal :=
      ENNReal.toReal_mono ENNReal.ofReal_ne_top hm
    _ = 2 * C * (2 : ℝ) ^ (-u) + E_small := ENNReal.toReal_ofReal hrhs_nn

/-- Strict real upper bound on an `ℕ∞`-valued description cost (`False` when `cost = ⊤`). -/
def descCostLtReal (cost : ℕ∞) (θ : ℝ) : Prop :=
  ∃ c : ℕ, cost ≤ (c : ℕ∞) ∧ (c : ℝ) < θ

/-- Weak real upper bound on an `ℕ∞`-valued description cost (`False` when `cost = ⊤`). -/
def descCostLeReal (cost : ℕ∞) (θ : ℝ) : Prop :=
  ∃ c : ℕ, cost ≤ (c : ℕ∞) ∧ (c : ℝ) ≤ θ

/-- **Direct A2 Description-Cost Uniform Lower-Tail Bound across ALL real shifts `u : ℝ`**
(`Description/README.md` §4 Eq. (3) & §8 item 3):
For every `u : ℝ` (including negative cutoffs `log_2 h_N - u < 0`, which yield empty events):
`μ {x | C_x < log_2 h_N - u} ≤ μ {x | C_x ≤ log_2 h_N - u} ≤ 2 C · 2 ^ (-u) + E_small`
for both `plainDescCost` and `timedDescCost`. -/
theorem measure_descCost_lower_tail_le {α : Type*} [MeasurableSpace α] (μ : Measure α)
    (U : DescriptionMachine) (t : ℕ → ℕ) (Fails : α → ℕ → Prop) (N : ℕ)
    (S_small : Finset ℕ) {h_N C E_small : ℝ} (u : ℝ)
    (hh : 0 < h_N) (hC : 0 ≤ C) (hE : 0 ≤ E_small)
    (hsmall : μ (⋃ b ∈ S_small, {x : α | Fails x b}) ≤ ENNReal.ofReal E_small)
    (hlarge : ∀ b : ℕ, 2 ≤ b → b ∉ S_small →
      μ {x : α | Fails x b} ≤ ENNReal.ofReal (C / h_N)) :
    μ {x : α | descCostLtReal (plainDescCost U (Fails x) N) (Real.logb 2 h_N - u)} ≤
      ENNReal.ofReal (2 * C * (2 : ℝ) ^ (-u) + E_small) ∧
    μ {x : α | descCostLeReal (plainDescCost U (Fails x) N) (Real.logb 2 h_N - u)} ≤
      ENNReal.ofReal (2 * C * (2 : ℝ) ^ (-u) + E_small) ∧
    μ {x : α | descCostLtReal (timedDescCost U t (Fails x) N) (Real.logb 2 h_N - u)} ≤
      ENNReal.ofReal (2 * C * (2 : ℝ) ^ (-u) + E_small) ∧
    μ {x : α | descCostLeReal (timedDescCost U t (Fails x) N) (Real.logb 2 h_N - u)} ≤
      ENNReal.ofReal (2 * C * (2 : ℝ) ^ (-u) + E_small) := by
  let θ := Real.logb 2 h_N - u
  have hlt_sub_le : ∀ cost : α → ℕ∞,
      {x : α | descCostLtReal (cost x) θ} ⊆ {x : α | descCostLeReal (cost x) θ} :=
    fun _ _ ⟨c, hc, hlt⟩ => ⟨c, hc, hlt.le⟩
  have htimed_sub_plain :
      {x : α | descCostLeReal (timedDescCost U t (Fails x) N) θ} ⊆
        {x : α | descCostLeReal (plainDescCost U (Fails x) N) θ} :=
    fun x ⟨c, hc, hle⟩ => ⟨c, (plainDescCost_le_timedDescCost U t (Fails x) N).trans hc, hle⟩
  have hplain_le : μ {x : α | descCostLeReal (plainDescCost U (Fails x) N) θ} ≤
      ENNReal.ofReal (2 * C * (2 : ℝ) ^ (-u) + E_small) := by
    by_cases hθ : 0 ≤ θ
    · let L := ⌊θ⌋₊
      let S := plainOutputs U N L
      have hev_sub : {x : α | descCostLeReal (plainDescCost U (Fails x) N) θ} ⊆
          ⋃ b ∈ S, {x : α | Fails x b} := by
        intro x ⟨c, hc, hle⟩
        have hcL : c ≤ L := Nat.le_floor hle
        have hcostL : plainDescCost U (Fails x) N ≤ (L : ℕ∞) := hc.trans (Nat.cast_le.mpr hcL)
        obtain ⟨b, hbS, hfb⟩ := (plainDescCost_le_natCast_iff U (Fails x) N L).mp hcostL
        exact Set.mem_iUnion₂.mpr ⟨b, hbS, hfb⟩
      have hcardS : S.card ≤ 2 ^ (⌊Real.logb 2 h_N - u⌋₊ + 1) :=
        (outputs_properties_and_card_bounds U 0 N 0 L t).2.2.2.2.2.2.1
      have hsmS : μ (⋃ b ∈ S ∩ S_small, {x : α | Fails x b}) ≤ ENNReal.ofReal E_small :=
        (measure_mono (Set.biUnion_subset_biUnion_left inter_subset_right)).trans hsmall
      have hlgS : ∀ b ∈ S \ S_small, μ {x : α | Fails x b} ≤ ENNReal.ofReal (C / h_N) := by
        intro b hb
        obtain ⟨hbS, hnot⟩ := Finset.mem_sdiff.mp hb
        have hb2 := ((outputs_properties_and_card_bounds U 0 N 0 L t).1 b hbS).1
        exact hlarge b hb2 hnot
      exact (measure_mono hev_sub).trans
        (measure_biUnion_candidate_failures_le μ S S_small _ hh hC hE hθ hcardS hsmS hlgS)
    · have hemp : {x : α | descCostLeReal (plainDescCost U (Fails x) N) θ} = ∅ := by
        ext x
        simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
        rintro ⟨c, _, hle⟩
        have : (0 : ℝ) ≤ (c : ℝ) := Nat.cast_nonneg c
        linarith
      rw [hemp, measure_empty]
      exact bot_le
  have htimed_le := (measure_mono htimed_sub_plain).trans hplain_le
  exact ⟨(measure_mono (hlt_sub_le _)).trans hplain_le,
    hplain_le,
    (measure_mono (hlt_sub_le _)).trans htimed_le,
    htimed_le⟩

end NormalityChecker.Phase96Cost
