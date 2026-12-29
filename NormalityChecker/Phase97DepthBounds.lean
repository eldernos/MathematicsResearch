module

public import NormalityChecker.Phase96DescriptionCost
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
public import Mathlib.Analysis.SpecialFunctions.Log.Deriv

/-! # Phase 97 · Resource constraints, binary relative entropy and mesh counts -/

@[expose] public section
set_option autoImplicit false

open Finset NormalityChecker.Phase96Cost NormalityChecker.Phase93Range

namespace NormalityChecker.Phase97Depth

/-! ## Numeric output caps and clocks are separate constraints -/

inductive Scan where
  | PE | E | PS | S

def fails : Scan → ℝ → ℕ → ℝ → ℕ → Prop
  | .PE => IsPersistentExtremeFailure
  | .E => IsExtremeFailure
  | .PS => IsPersistentStarFailure
  | .S => IsStarFailure

variable (U : DescriptionMachine) (t B : ℕ → ℕ) (scan : Scan) (x : ℝ) (N : ℕ) (ε : ℝ)

/-- Translate a paper bit budget into the inclusive numeric cap used below. -/
theorem bit_cap_iff {b k : ℕ} (hb : 2 ≤ b) : bitLen b ≤ k ↔ b ≤ 2 ^ k - 1 := by
  obtain ⟨_, hl, hu, _⟩ := bitLen_spec_and_log2 (by omega : 0 < b)
  constructor
  · intro h
    have := hu.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2) h)
    omega
  · intro h
    by_contra! h'
    have := (Nat.pow_le_pow_right (by decide : 0 < 2)
      (show k ≤ bitLen b - 1 by omega)).trans hl
    omega

def cappedFailure (B : ℕ → ℕ) (scan : Scan) (x : ℝ) (N : ℕ) (ε : ℝ) (b : ℕ) : Prop :=
  b ≤ B N ∧ fails scan x N ε b

noncomputable def cappedPlainDescCost : ℕ∞ :=
  plainDescCost U (cappedFailure B scan x N ε) N

noncomputable def cappedTimedDescCost : ℕ∞ :=
  timedDescCost U t (cappedFailure B scan x N ε) N

theorem constrained_sandwich :
    plainDescCost U (fails scan x N ε) N ≤ cappedPlainDescCost U B scan x N ε ∧
    cappedPlainDescCost U B scan x N ε ≤ cappedTimedDescCost U t B scan x N ε ∧
    timedDescCost U t (fails scan x N ε) N ≤ cappedTimedDescCost U t B scan x N ε :=
  ⟨plainDescCost_antitone_pred U (fun _ _ h => h.2) N,
   plainDescCost_le_timedDescCost U t _ N,
   timedDescCost_antitone_pred U t (fun _ _ h => h.2) N⟩

theorem cappedTimedDescCost_antitone_clock {t₁ t₂ : ℕ → ℕ} (ht : t₁ ≤ t₂) :
    cappedTimedDescCost U t₂ B scan x N ε ≤ cappedTimedDescCost U t₁ B scan x N ε :=
  timedDescCost_antitone_clock U ht _ N

theorem antitone_cap {B₁ B₂ : ℕ → ℕ} (hB : B₁ ≤ B₂) :
    cappedPlainDescCost U B₂ scan x N ε ≤ cappedPlainDescCost U B₁ scan x N ε ∧
    cappedTimedDescCost U t B₂ scan x N ε ≤ cappedTimedDescCost U t B₁ scan x N ε := by
  have h : ∀ b, 2 ≤ b → cappedFailure B₁ scan x N ε b → cappedFailure B₂ scan x N ε b :=
    fun _ _ hf => ⟨hf.1.trans (hB N), hf.2⟩
  exact ⟨plainDescCost_antitone_pred U h N, timedDescCost_antitone_pred U t h N⟩

theorem capped_mono_eps {ε₁ ε₂ : ℝ} (he : ε₁ ≤ ε₂) :
    cappedPlainDescCost U B scan x N ε₁ ≤ cappedPlainDescCost U B scan x N ε₂ ∧
    cappedTimedDescCost U t B scan x N ε₁ ≤ cappedTimedDescCost U t B scan x N ε₂ := by
  have h : ∀ b, 2 ≤ b → cappedFailure B scan x N ε₂ b → cappedFailure B scan x N ε₁ b := by
    rintro b hb ⟨hc, hf⟩
    refine ⟨hc, ?_⟩
    cases scan with
    | E | S => exact ⟨hb, he.trans_lt hf.2⟩
    | PE | PS =>
      obtain ⟨_, m, hm, ht⟩ := hf
      exact ⟨hb, m, hm, he.trans_lt ht⟩
  exact ⟨plainDescCost_antitone_pred U h N, timedDescCost_antitone_pred U t h N⟩

def FourBounds (C : Scan → ℕ∞) : Prop :=
  C .PE ≤ C .E ∧ C .E ≤ C .S ∧ C .PE ≤ C .PS ∧ C .PS ≤ C .S

theorem capped_four_scans :
    FourBounds (fun s => cappedPlainDescCost U B s x N ε) ∧
    FourBounds (fun s => cappedTimedDescCost U t B s x N ε) := by
  let F := fun s => cappedFailure B s x N ε
  have h₁ : ∀ b, 2 ≤ b → F .E b → F .PE b :=
    fun _ hb h => ⟨h.1, hb, N, le_rfl, h.2.2⟩
  have h₂ : ∀ b, 2 ≤ b → F .S b → F .E b :=
    fun b hb h => ⟨h.1, hb, h.2.2.trans_le (starDiscrepancy_le_radixDiscrepancy b x N)⟩
  have h₃ : ∀ b, 2 ≤ b → F .PS b → F .PE b := by
    rintro b hb ⟨hc, _, m, hm, hf⟩
    exact ⟨hc, hb, m, hm, hf.trans_le (starDiscrepancy_le_radixDiscrepancy b x m)⟩
  have h₄ : ∀ b, 2 ≤ b → F .S b → F .PS b :=
    fun _ hb h => ⟨h.1, hb, N, le_rfl, h.2.2⟩
  exact ⟨⟨plainDescCost_antitone_pred U h₁ N, plainDescCost_antitone_pred U h₂ N,
          plainDescCost_antitone_pred U h₃ N, plainDescCost_antitone_pred U h₄ N⟩,
         ⟨timedDescCost_antitone_pred U t h₁ N, timedDescCost_antitone_pred U t h₂ N,
          timedDescCost_antitone_pred U t h₃ N, timedDescCost_antitone_pred U t h₄ N⟩⟩

theorem cappedTimedDescCost_le_iff (L : ℕ) :
    cappedTimedDescCost U t B scan x N ε ≤ (L : ℕ∞) ↔
      ∃ (p : Program) (r : MachineRun), p.length ≤ L ∧ U.run N p = some r ∧
        2 ≤ r.base ∧ r.steps ≤ t N ∧ r.base ≤ B N ∧ fails scan x N ε r.base := by
  rw [cappedTimedDescCost, timedDescCost_le_natCast_iff]
  constructor
  · rintro ⟨b, hm, hf⟩
    obtain ⟨p, hl, he⟩ := (mem_optionOutputs_iff _ _ _).mp hm
    unfold DescriptionMachine.timedEval at he
    cases hr : U.run N p with
    | none => simp [hr] at he
    | some r =>
      simp only [hr] at he
      split at he
      · rename_i ht
        cases Option.some.inj he
        exact ⟨p, r, hl, hr, ht.1, ht.2, hf⟩
      · contradiction
  · rintro ⟨p, r, hl, hr, hb, ht, hf⟩
    refine ⟨r.base, (mem_optionOutputs_iff _ _ _).mpr ⟨p, hl, ?_⟩, hf⟩
    simp [DescriptionMachine.timedEval, hr, hb, ht]

theorem capped_literal (lit : LiteralBranch U) {b : ℕ} (hN : 1 ≤ N) (hb : 2 ≤ b)
    (hc : b ≤ B N) (hf : fails scan x N ε b) (ht : lit.stepBound N b ≤ t N) :
    cappedTimedDescCost U t B scan x N ε ≤ ((bitLen b + lit.c_lit : ℕ) : ℕ∞) :=
  ((literal_winner_cost_sandwich lit hN hb
    (show cappedFailure B scan x N ε b from ⟨hc, hf⟩)).2.2 t ht).2.1

/-- An output-speed premise can exclude every program, including nonliteral codes. -/
theorem insufficient_time (hcharge : ChargesOutputBits U)
    (h : ∀ b, 2 ≤ b → b ≤ B N → fails scan x N ε b → t N < bitLen b) :
    cappedTimedDescCost U t B scan x N ε = ⊤ := by
  apply eq_top_iff.mpr
  apply le_sInf
  rintro _ ⟨p, b, hev, ⟨hc, hf⟩, _⟩
  have hb := (timedEval_two_le_and_plainEval hev).1
  exact (not_mem_timedOutputs_of_lt_bitLen (N := N) (L := p.length) hcharge (h b hb hc hf)
    ((mem_optionOutputs_iff _ _ _).mpr ⟨p, le_rfl, hev⟩)).elim

theorem underpowered_control :
    IsExtremeFailure 0 1 (1 / 2) 2 ∧
    plainDescCost referenceLiteralMachine (IsExtremeFailure 0 1 (1 / 2)) 1 ≤ 3 ∧
    cappedPlainDescCost referenceLiteralMachine (fun _ => 2) .E 0 1 (1 / 2) ≤ 3 ∧
    cappedTimedDescCost referenceLiteralMachine (fun _ => 1) (fun _ => 2) .E 0 1 (1 / 2) = ⊤ ∧
    cappedTimedDescCost referenceLiteralMachine (fun _ => 4) (fun _ => 2) .E 0 1 (1 / 2) ≤ 3 := by
  have hf : IsExtremeFailure 0 1 (1 / 2) 2 := by
    have hd := one_div_le_radixDiscrepancy 2 0 (le_rfl : 1 ≤ 1)
    norm_num at hd
    exact ⟨by decide, by linarith⟩
  have ht : cappedTimedDescCost referenceLiteralMachine (fun _ => 4) (fun _ => 2)
      .E 0 1 (1 / 2) ≤ 3 := by
    have hu := capped_literal referenceLiteralMachine (fun _ => 4) (fun _ => 2) .E 0 1 (1 / 2)
      referenceLiteralBranch (b := 2) le_rfl le_rfl le_rfl hf (by decide)
    exact hu.trans (by decide)
  obtain ⟨h₁, h₂, _⟩ := constrained_sandwich referenceLiteralMachine (fun _ => 4)
    (fun _ => 2) .E 0 1 (1 / 2)
  exact ⟨hf, h₁.trans (h₂.trans ht), h₂.trans ht,
    insufficient_time _ _ _ _ _ _ _ referenceLiteralMachine_chargesOutputBits
      (fun b hb hc _ => by have : b = 2 := le_antisymm hc hb; subst b; decide), ht⟩

/-! ## The union is over starting inputs. No monotonicity in the input is assumed. -/

def persistentOutputs (L : ℕ → ℕ) : Finset ℕ :=
  (Icc 1 N).biUnion fun m => (timedOutputs U (t m) m (L m)).filter (· ≤ B m)

theorem persistentOutputs_card (L : ℕ → ℕ) :
    (persistentOutputs U t B N L).card ≤ ∑ m ∈ Icc 1 N, (2 ^ (L m + 1) - 1) := by
  refine card_biUnion_le.trans (sum_le_sum ?_)
  intro m _
  exact (card_filter_le _ _).trans (card_optionOutputs_le _ _).1

theorem persistentOutputs_uniform (L : ℕ) :
    (persistentOutputs U t B N (fun _ => L)).card ≤ N * (2 ^ (L + 1) - 1) := by
  simpa [Nat.card_Icc] using persistentOutputs_card U t B N (fun _ => L)

theorem persistent_failure_mem {m L : ℕ} (hm : 1 ≤ m) (hmN : m ≤ N)
    (h : cappedTimedDescCost U t B .PE x m ε ≤ (L : ℕ∞)) :
    ∃ b ∈ persistentOutputs U t B N (fun _ => L), IsPersistentExtremeFailure x m ε b := by
  obtain ⟨b, hb, hc, hf⟩ := (timedDescCost_le_natCast_iff _ _ _ _ _).mp h
  exact ⟨b, mem_biUnion.mpr ⟨m, mem_Icc.mpr ⟨hm, hmN⟩, mem_filter.mpr ⟨hb, hc⟩⟩, hf⟩

/-! ## Finite domination by the number of erased coordinates -/

def clearBits {P : ℕ} (W : Finset (Fin P)) (v : Fin P → Bool) (i : Fin P) : Bool :=
  if i ∈ W then false else v i

/-- The cleared word and the discarded bits together determine the input. -/
theorem prefix_domination {P : ℕ} (W : Finset (Fin P)) (E : Finset (Fin P → Bool)) :
    (univ.filter (fun v => clearBits W v ∈ E)).card ≤ 2 ^ W.card * E.card := by
  have h : (univ.filter (fun v => clearBits W v ∈ E)).card ≤
      ((univ : Finset (↥W → Bool)) ×ˢ E).card := by
    apply card_le_card_of_injOn (fun v => (fun i : ↥W => v i, clearBits W v))
    · intro v hv
      exact mem_product.mpr ⟨mem_univ _, (mem_filter.mp hv).2⟩
    · intro v _ w _ he
      obtain ⟨he₁, he₂⟩ := Prod.mk.inj he
      funext i
      by_cases hi : i ∈ W
      · exact congrFun he₁ ⟨i, hi⟩
      · simpa [clearBits, hi] using congrFun he₂ i
  simpa [card_product, Fintype.card_fun] using h

theorem schedule_domination {P H : ℕ} {α : Type*} (s : Finset α)
    (W : α → Finset (Fin P)) (E : Finset (Fin P → Bool))
    (hw : ∀ a ∈ s, (W a).card ≤ H) :
    (∑ a ∈ s, (univ.filter (fun v => clearBits (W a) v ∈ E)).card) ≤
      s.card * 2 ^ H * E.card := by
  rw [mul_assoc, ← smul_eq_mul]
  apply sum_le_card_nsmul
  intro a ha
  exact (prefix_domination (W a) E).trans
    (Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) (hw a ha)))

/-! ## Binary relative entropy on the open probability interval -/

noncomputable section

def kl (q p : ℝ) : ℝ :=
  q * Real.log (q / p) + (1 - q) * Real.log ((1 - q) / (1 - p))

def segment (p q t : ℝ) : ℝ := (1 - t) * p + t * q

def contract (r z : ℝ) : ℝ := (1 - r) / 2 + r * z

def kernel (p q t : ℝ) : ℝ :=
  (1 - t) * (q - p) ^ 2 / (segment p q t * (1 - segment p q t))

theorem segment_mem {p q t : ℝ} (hp : 0 < p) (hpq : p < q) (hq : q < 1)
    (ht : t ∈ Set.Icc (0 : ℝ) 1) : segment p q t ∈ Set.Ioo (0 : ℝ) 1 := by
  unfold segment
  constructor
  · nlinarith [mul_nonneg ht.1 (sub_nonneg.mpr hpq.le)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr ht.2) (sub_nonneg.mpr hpq.le)]

theorem kernel_integrable {p q : ℝ} (hp : 0 < p) (hpq : p < q) (hq : q < 1) :
    IntervalIntegrable (kernel p q) MeasureTheory.volume 0 1 := by
  apply ContinuousOn.intervalIntegrable
  rw [Set.uIcc_of_le zero_le_one]
  apply ContinuousOn.div
  · fun_prop
  · unfold segment
    fun_prop
  intro t ht
  have hz := segment_mem hp hpq hq ht
  exact (mul_pos hz.1 (sub_pos.mpr hz.2)).ne'

/-- The primitive is the log likelihood ratio at the moving parameter,
averaged with fixed weights q and 1 − q. -/
theorem kl_integral {p q : ℝ} (hp : 0 < p) (hpq : p < q) (hq : q < 1) :
    kl q p = ∫ t in (0 : ℝ)..1, kernel p q t := by
  let F := fun t => q * Real.log (segment p q t) + (1 - q) * Real.log (1 - segment p q t)
  have hd : ∀ t ∈ Set.uIcc (0 : ℝ) 1, HasDerivAt F (kernel p q t) t := by
    rw [Set.uIcc_of_le zero_le_one]
    intro t ht
    have hz := segment_mem hp hpq hq ht
    have h₁ := hz.1.ne'
    have h₂ := (sub_pos.mpr hz.2).ne'
    have dz : HasDerivAt (segment p q) (q - p) t := by
      convert (((hasDerivAt_id' t).const_sub 1).mul_const p).add
        ((hasDerivAt_id' t).mul_const q) using 1
      · rfl
      ring
    have dF := ((dz.log h₁).const_mul q).add (((dz.const_sub 1).log h₂).const_mul (1 - q))
    convert dF using 1
    unfold kernel
    field_simp
    unfold segment
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd (kernel_integrable hp hpq hq)]
  simp only [F, segment, kl, sub_self, zero_mul, one_mul, zero_add, sub_zero, add_zero,
    Real.log_div (hp.trans hpq).ne' hp.ne',
    Real.log_div (sub_pos.mpr hq).ne' (sub_pos.mpr (hpq.trans hq)).ne']
  ring

theorem contract_mem {r z : ℝ} (hr : 0 < r) (hr' : r ≤ 1) (hz : z ∈ Set.Ioo (0 : ℝ) 1) :
    contract r z ∈ Set.Ioo (0 : ℝ) 1 := by
  unfold contract
  exact ⟨by nlinarith [mul_pos hr hz.1], by nlinarith [mul_pos hr (sub_pos.mpr hz.2)]⟩

theorem contract_segment (r p q t : ℝ) :
    segment (contract r p) (contract r q) t = contract r (segment p q t) := by
  unfold segment contract
  ring

theorem contract_variance {r : ℝ} (hr : 0 < r) (hr' : r ≤ 1) (z : ℝ) :
    z * (1 - z) ≤ contract r z * (1 - contract r z) := by
  have e : contract r z * (1 - contract r z) - z * (1 - z) =
      (1 - r ^ 2) * (z - 1 / 2) ^ 2 := by unfold contract; ring
  exact sub_nonneg.mp (e.symm ▸ (mul_nonneg (by nlinarith : 0 ≤ 1 - r ^ 2)
    (sq_nonneg (z - 1 / 2))) : 0 ≤ contract r z * (1 - contract r z) - z * (1 - z))

theorem kl_contract {r p q : ℝ} (hr : 0 < r) (hr' : r ≤ 1)
    (hp : 0 < p) (hpq : p < q) (hq : q < 1) :
    kl (contract r q) (contract r p) ≤ r ^ 2 * kl q p := by
  have h₁ := (contract_mem hr hr' ⟨hp, hpq.trans hq⟩).1
  have h₂ : contract r p < contract r q := add_lt_add_right (mul_lt_mul_of_pos_left hpq hr) _
  have h₃ := (contract_mem hr hr' ⟨hp.trans hpq, hq⟩).2
  rw [kl_integral h₁ h₂ h₃, kl_integral hp hpq hq, ← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_mono_on zero_le_one (kernel_integrable h₁ h₂ h₃)
    ((kernel_integrable hp hpq hq).const_mul _)
  intro t ht
  have hz := segment_mem hp hpq hq ht
  unfold kernel
  rw [contract_segment, ← mul_div_assoc,
    show (1 - t) * (contract r q - contract r p) ^ 2 = r ^ 2 * ((1 - t) * (q - p) ^ 2) by
      unfold contract; ring]
  exact div_le_div_of_nonneg_left
    (mul_nonneg (sq_nonneg _) (mul_nonneg (sub_nonneg.mpr ht.2) (sq_nonneg _)))
    (mul_pos hz.1 (sub_pos.mpr hz.2)) (contract_variance hr hr' _)

def values (d : ℝ) : Set ℝ := (fun p => kl (p + d) p) '' Set.Ioo 0 (1 - d)

def I (d : ℝ) : ℝ := sInf (values d)

theorem values_bddBelow {d : ℝ} (hd : 0 < d) : BddBelow (values d) := by
  refine ⟨0, ?_⟩
  rintro _ ⟨p, ⟨hp, hp'⟩, rfl⟩
  have h : p < p + d := by linarith
  have h' : p + d < 1 := by linarith
  change 0 ≤ kl (p + d) p
  rw [kl_integral hp h h']
  apply intervalIntegral.integral_nonneg zero_le_one
  intro t ht
  have hz := segment_mem hp h h' ht
  exact div_nonneg (mul_nonneg (sub_nonneg.mpr ht.2) (sq_nonneg _))
    (mul_pos hz.1 (sub_pos.mpr hz.2)).le

theorem I_contract {r d : ℝ} (hr : 0 < r) (hr' : r ≤ 1) (hd : 0 < d) (hd' : d < 1) :
    I (r * d) ≤ r ^ 2 * I d := by
  rw [mul_comm (r ^ 2), ← div_le_iff₀ (by positivity : 0 < r ^ 2)]
  refine le_csInf ⟨_, (1 - d) / 2, ⟨by linarith, by linarith⟩, rfl⟩ ?_
  rintro _ ⟨p, ⟨hp, hp'⟩, rfl⟩
  rw [div_le_iff₀ (by positivity : 0 < r ^ 2), mul_comm _ (r ^ 2)]
  refine le_trans ?_ (kl_contract hr hr' hp (by linarith : p < p + d) (by linarith))
  have hq := (contract_mem hr hr' (show p + d ∈ Set.Ioo (0 : ℝ) 1 from
    ⟨by linarith, by linarith⟩)).2
  have he : contract r p + r * d = contract r (p + d) := by unfold contract; ring
  refine csInf_le (values_bddBelow (mul_pos hr hd)) ⟨contract r p,
    ⟨(contract_mem hr hr' ⟨hp, by linarith⟩).1, by linarith⟩, ?_⟩
  simp only [he]

theorem I_dilate {ε r : ℝ} (hε : 0 < ε) (h : ε < r) (hr : r ≤ 1) :
    I ε ≤ r ^ 2 * I (ε / r) := by
  have hr₀ := hε.trans h
  simpa only [mul_div_cancel₀ _ hr₀.ne'] using
    I_contract hr₀ hr (div_pos hε hr₀) ((div_lt_one hr₀).mpr h)

theorem I_ratio_monotone : MonotoneOn (fun d => I d / d ^ 2) (Set.Ioo (0 : ℝ) 1) := by
  intro a ha b hb hab
  have ha' := ha.1
  have hb' := hb.1
  have h := I_contract (div_pos ha' hb') ((div_le_one hb').mpr hab) hb' hb.2
  rw [div_mul_cancel₀ _ hb'.ne', div_pow, div_mul_eq_mul_div,
    le_div_iff₀ (by positivity : 0 < b ^ 2)] at h
  exact (div_le_div_iff₀ (by positivity : 0 < a ^ 2) (by positivity : 0 < b ^ 2)).mpr
    (by linarith)

end

/-! ## Rational mesh transfer. The starting offset need not align with a period. -/

def meshHits (Q P G j : ℕ) (S : Finset ℕ) : Finset ℕ :=
  (Ico (j * P * G) ((j + 1) * P * G)).filter fun k => k % (Q * G) ∈ S

/-- Record a block number relative to the left endpoint and the absolute residue.
The possible last partial block costs at most one extra copy of S. -/
theorem meshHits_bound {Q P G : ℕ} (hQ : 0 < Q) (hG : 0 < G) (j : ℕ) (S : Finset ℕ) :
    Q * (meshHits Q P G j S).card ≤ (P + Q) * S.card := by
  let a := j * P * G
  let m := Q * G
  have hm : 0 < m := mul_pos hQ hG
  have he : (j + 1) * P * G = a + P * G := by unfold a; ring
  have hmem : ∀ k ∈ meshHits Q P G j S, a ≤ k ∧ k < a + P * G ∧ k % m ∈ S := by
    intro k hk
    obtain ⟨hk', hs⟩ := mem_filter.mp hk
    obtain ⟨hl, hr⟩ := mem_Ico.mp hk'
    exact ⟨hl, hr.trans_eq he, hs⟩
  have hc : (meshHits Q P G j S).card ≤ ((range (P / Q + 1)) ×ˢ S).card := by
    apply card_le_card_of_injOn (fun k => ((k - a) / m, k % m))
    · intro k hk
      obtain ⟨_, hr, hs⟩ := hmem k hk
      refine mem_product.mpr ⟨mem_range.mpr ((Nat.div_lt_iff_lt_mul hm).mpr ?_), hs⟩
      have h : P < (P / Q + 1) * Q := by
        rw [Nat.add_mul, one_mul]
        exact Nat.lt_div_mul_add hQ
      have ht := Nat.mul_lt_mul_of_pos_right h hG
      rw [mul_assoc] at ht
      change k - a < (P / Q + 1) * (Q * G)
      omega
    · intro k hk l hl e
      have hk' := (hmem k hk).1
      have hl' := (hmem l hl).1
      obtain ⟨hdiv, hmod⟩ := Prod.mk.inj e
      have heq : (k - a) % m = (l - a) % m := by
        apply Nat.ModEq.add_left_cancel (Nat.ModEq.refl a)
        rw [Nat.add_sub_of_le hk', Nat.add_sub_of_le hl']
        exact hmod
      have ht := Nat.mod_add_div (k - a) m
      rw [heq, hdiv, Nat.mod_add_div] at ht
      omega
  rw [card_product, card_range] at hc
  refine (Nat.mul_le_mul_left Q hc).trans ?_
  rw [← mul_assoc, mul_add, mul_one]
  exact Nat.mul_le_mul_right _ (Nat.add_le_add_right (Nat.mul_div_le P Q) _)

theorem meshHits_density {Q P G : ℕ} (hQ : 0 < Q) (hP : 0 < P) (hG : 0 < G)
    (j : ℕ) (S : Finset ℕ) :
    ((meshHits Q P G j S).card : ℝ) / (P * (G : ℝ)) ≤
      (1 + (Q : ℝ) / P) * S.card / (Q * (G : ℝ)) := by
  have h : (Q : ℝ) * (meshHits Q P G j S).card ≤ ((P : ℝ) + Q) * S.card :=
    by exact_mod_cast meshHits_bound (P := P) hQ hG j S
  field_simp
  linarith

end NormalityChecker.Phase97Depth
