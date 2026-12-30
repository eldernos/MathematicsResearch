module

public import NormalityChecker.Phase98HeadlineClosures
public import NormalityChecker.Phase96DescriptionCost
public import NormalityChecker.Phase97DepthBounds

/-!
# Phase 99 Track E — Printed-Core Correspondence, Countable-List Passage, Concrete Machine & Bit-Cap / Repeated-Trial Closures (`Phase99PrintClosure`)

Kernel-verified definitional and asymptotic bridges closing the formal correspondence between the
printed consecutive-base, order-free trial-index, and abstract description-cost statements
(`GF-663`, `GF-674`, `GF-684`, `GF-694`, `GF-704`, `GF-712`) and the Phase 93–98 Lean cores:

1. **Consecutive-base printed-core correspondence, real-valued & bit-rate conversions, printed
   Fourier tail `T_μ(H)`, shifted-blocks start-index control, and strict quartic KL bounds
   (`GF-663`, `GF-674`, `GF-712`)**:
   - Four consecutive-base endpoints `PrintedRangeKind` (`B`, `B_star`, `P`, `P_star`), exact
     persistent-infimum characterizations `P = ⨅ M ≥ N, B` and `P_star = ⨅ M ≥ N, B_star`,
     sandwich `P ≤ R ≤ B_star`, and exact off-by-one identities linking `printedBaseRange`,
     `printedFirstBadBase`, natural-order `scanTrialIndex`, and `passingPrefixLen`.
   - Exact equivalence between `EReal` convergence `scaledLogRange R → (L : EReal)` and eventual
     finiteness `∀ᶠ N, R N ≠ ⊤` plus real-valued convergence `log (R N).toNat / N → L`, together
     with `R + 1` (`firstBadBase`), `R - 1` (`passingPrefixLen`), and base-2 `bitLen` bit-rate
     (`L / log 2`, `binaryRateA ε = bernoulliRateI ε / log 2`) equivalences when `0 < L`.
   - Printed integer-frequency Fourier tail `fourierTail μ H = sup_{|h| ≥ H, h ≠ 0} ‖μ̂(h)‖`,
     logical equivalences with pointwise subexponential (`∀ A > 0`) and one-constant (`∃ A > 0`)
     decay, printed-notation two-sided consecutive-base laws under subexponential decay and for Lebesgue
     measure on `[0, 1)`, and the polynomial countable-list law (see `Phase98Headlines.ae_polyDecay_twoSided_laws` for polynomial single-list and consecutive-base passage), one-constant positive lower-rate corollary, Phase 97
     shifted-blocks `s ≤ r` start-index necessity control (`r = s - 1` violates the `b^s` nonzero
     frequency floor), and strict quartic relative-entropy lower bound
     `2 * ε^2 + (4 / 9) * ε^4 ≤ bernoulliRateI ε` (`2 * ε^2 < bernoulliRateI ε`,
     `1 / 256 < 1 / 128 < bernoulliRateI (1 / 16)`, `1 / 16 < 1 / (2 * log 2) < binaryRateA (1 / 2)`).

2. **Countable predetermined-list simultaneous passage (`GF-684`)**:
   - By countable intersection of full-measure Borel sets (`MeasureTheory.ae_all_iff`), for any
     Borel probability measure `μ` with universal subexponential (or polynomial) Fourier decay —
     and with zero hypotheses for Lebesgue measure restricted to `[0, 1)` — and any countable
     family `(L m)_{m : ℕ}` of injective predetermined base lists (`≥ 2`), there exists **one**
     measurable full-measure set `Ω` (`μ Ω = 1`) on which `AbsoluteNormal x` holds and
     simultaneously for all `m : ℕ`, all `ε ∈ (0, 1)`, and all four scans, `J_{L_m}(N, ε)` is
     eventually finite and `log J_{L_m}(N, ε) / N → I(ε)`.

3. **Concrete supported `DescriptionMachine` instantiation (`GF-694`)**:
   - Explicit executable `concreteLiteralMachine` on binary programs `p : List Bool` with tag bit
     `false`, canonical binary base payload `true :: b1 :: rest` (`b ≥ 2`), explicit horizon-and-output
     step cost `bitLen N + bitLen b + 3`, explicit `none` rejection of all malformed / base-`< 2`
     programs, `ChargesOutputBits`, `LiteralBranch`, exact forward and inverse literal cost
     identities (`plainDescCost = bitLen F + 1` at `firstBadBase = F`), sharp linear-clock
     threshold at `C = a(ε)` (`t(N) ≥ C * N` with `C > a(ε)` is adequate; `t(N) ≤ C * N` with
     `C < a(ε)` forces `timed*Cost = ⊤` eventually), and subexponential + zero-hypothesis Lebesgue
     instantiations.
   - **Scope disclosure:** Inhabiting `DescriptionMachine` with a literal-only concrete machine
     proves non-vacuity of the abstract interface; because `concreteLiteralMachine` has no general
     interpreter branch, its plain cost equals `bitLen F + 1` on every failing instance and does
     **not** prove optimal universal Turing machine (UTM) invariance or computable `O_x(1)`
     compression.

4. **Sharp bit-cap vs. numerical-cap conversion (`GF-704`) & repeated-trial index conversion (`GF-684(3)`)**:
   - Exact equivalence `(2 ≤ b ∧ bitLen b ≤ B) ↔ (2 ≤ b ∧ b < 2 ^ B) ↔ (2 ≤ b ∧ b ≤ 2 ^ B - 1)`,
     direct identification of bit-capped plain and timed description costs with
     `Phase97Depth.cappedPlainDescCost` / `cappedTimedDescCost` at `2 ^ B(N) - 1`, and the sharp
     measure-theoretic bit-cap threshold dichotomy (`B_bits(N) ≥ c N` with `c > a(ε)` preserves
     rate `a(ε)`; `B_bits(N) ≤ c N` with `c < a(ε)` forces eventual `⊤` even without a time bound).
   - Exact repeated-trial deduplication via `distinctBaseCount`, `firstAppearance`, and injective
     `dedupList`: bounded distinct-base lists have eventual trial index `⊤` at every
     `AbsoluteNormal` point, while unbounded distinct-base lists satisfy exact Galois equivalence
     `J_L ≤ m ↔ J_D ≤ d(m)`, exact identity `J_L = firstAppearance (J_D)`, and sharp asymptotic
     bounds `I(ε) / θ_+ ≤ liminf (log J_L / N)` and `limsup (log J_L / N) ≤ I(ε) / θ_-`
     (giving `log J_L / N → ⊤` when `θ_+ = 0` and `log J_L / N → I(ε) / θ` when
     `log d(m) / log m → θ ∈ (0, 1]`).
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory
open scoped Topology ENNReal
open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
open NormalityChecker.Phase95Order NormalityChecker.Phase96Cost
open NormalityChecker.Phase97Depth NormalityChecker.Phase98Upper NormalityChecker.Phase98Headlines

namespace NormalityChecker.Phase99PrintClosure

/-! ## 1. E1 — Consecutive-Base Printed-Core Correspondence, Real/Bit Conversions & Entropy Bounds -/

/-- Selector for the four consecutive-base range observables (`B`, `B_⋆`, `P`, `P_⋆`) of
`GF-663` and `GF-674`. -/
inductive PrintedRangeKind where
  | B
  | B_star
  | P
  | P_star
  deriving DecidableEq

/-- Exact bijection from `PrintedRangeKind` to `Phase97Depth.Scan`. -/
def PrintedRangeKind.toScan : PrintedRangeKind → Phase97Depth.Scan
  | .B => .E
  | .B_star => .S
  | .P => .PE
  | .P_star => .PS

/-- Inverse bijection from `Phase97Depth.Scan` to `PrintedRangeKind`. -/
def PrintedRangeKind.ofScan : Phase97Depth.Scan → PrintedRangeKind
  | .E => .B
  | .S => .B_star
  | .PE => .P
  | .PS => .P_star

@[simp] theorem PrintedRangeKind.ofScan_toScan (k : PrintedRangeKind) :
    PrintedRangeKind.ofScan k.toScan = k := by
  cases k <;> rfl

@[simp] theorem PrintedRangeKind.toScan_ofScan (s : Phase97Depth.Scan) :
    (PrintedRangeKind.ofScan s).toScan = s := by
  cases s <;> rfl

/-- The four printed consecutive-base endpoints `B_x(N, ε)`, `B_{x, ⋆}(N, ε)`, `P_x(N, ε)`, and
`P_{x, ⋆}(N, ε)` valued in `ℕ∞` (`1` when base `2` fails, `⊤` when all bases `b ≥ 2` pass). -/
noncomputable def printedBaseRange : PrintedRangeKind → ℝ → ℕ → ℝ → ℕ∞
  | .B => extremeBaseRange
  | .B_star => starBaseRange
  | .P => persistentExtremeBaseRange
  | .P_star => persistentStarBaseRange

/-- Matching first-failing base `F ∈ ℕ∞` (`≥ 2`, or `⊤` when no base fails) for each printed scan. -/
noncomputable def printedFirstBadBase : PrintedRangeKind → ℝ → ℕ → ℝ → ℕ∞
  | .B => fun x N ε => firstBadBase (fun M b => radixDiscrepancy b x M) N ε
  | .B_star => fun x N ε => firstBadBase (fun M b => starDiscrepancy b x M) N ε
  | .P => fun x N ε => persistentFirstBadBase (fun M b => radixDiscrepancy b x M) N ε
  | .P_star => fun x N ε => persistentFirstBadBase (fun M b => starDiscrepancy b x M) N ε

/-- Unified scan-indexed trial-index functional `J_{L, scan}(x, N, ε)` across `PE, E, PS, S`. -/
noncomputable def scanTrialIndex : Phase97Depth.Scan → (ℕ → ℕ) → ℝ → ℕ → ℝ → ℕ∞
  | .PE => persistentExtremeTrialIndex
  | .E => extremeTrialIndex
  | .PS => persistentStarTrialIndex
  | .S => starTrialIndex

/-- Unified scan-indexed plain description cost across `PE, E, PS, S`. -/
noncomputable def scanPlainDescCost (U : DescriptionMachine) :
    Phase97Depth.Scan → ℝ → ℕ → ℝ → ℕ∞
  | .PE => plainPersistentExtremeCost U
  | .E => plainExtremeCost U
  | .PS => plainPersistentStarCost U
  | .S => plainStarCost U

/-- Unified scan-indexed timed description cost across `PE, E, PS, S`. -/
noncomputable def scanTimedDescCost (U : DescriptionMachine) (t : ℕ → ℕ) :
    Phase97Depth.Scan → ℝ → ℕ → ℝ → ℕ∞
  | .PE => timedPersistentExtremeCost U t
  | .E => timedExtremeCost U t
  | .PS => timedPersistentStarCost U t
  | .S => timedStarCost U t

theorem scanPlainDescCost_eq_plainDescCost_fails (U : DescriptionMachine)
    (scan : Phase97Depth.Scan) (x : ℝ) (N : ℕ) (ε : ℝ) :
    scanPlainDescCost U scan x N ε = plainDescCost U (Phase97Depth.fails scan x N ε) N := by
  cases scan <;> rfl

theorem scanTimedDescCost_eq_timedDescCost_fails (U : DescriptionMachine) (t : ℕ → ℕ)
    (scan : Phase97Depth.Scan) (x : ℝ) (N : ℕ) (ε : ℝ) :
    scanTimedDescCost U t scan x N ε = timedDescCost U t (Phase97Depth.fails scan x N ε) N := by
  cases scan <;> rfl

theorem one_le_scanTrialIndex (scan : Phase97Depth.Scan) (L : ℕ → ℕ) (x : ℝ) (N : ℕ) (ε : ℝ) :
    (1 : ℕ∞) ≤ scanTrialIndex scan L x N ε := by
  cases scan with
  | PE => dsimp [scanTrialIndex]; exact one_le_persistentTrialIndex _ L N ε
  | PS => dsimp [scanTrialIndex]; exact one_le_persistentTrialIndex _ L N ε
  | E => dsimp [scanTrialIndex]; exact one_le_trialIndex _ L N ε
  | S => dsimp [scanTrialIndex]; exact one_le_trialIndex _ L N ε

theorem scanTrialIndex_sandwich (L : ℕ → ℕ) (x : ℝ) (N : ℕ) (ε : ℝ) (scan : Phase97Depth.Scan) :
    scanTrialIndex .PE L x N ε ≤ scanTrialIndex scan L x N ε ∧
    scanTrialIndex scan L x N ε ≤ scanTrialIndex .S L x N ε := by
  obtain ⟨h1, h2, h3, h4⟩ := four_trialIndices_chain L x N ε
  cases scan with
  | PE => exact ⟨le_rfl, h1.trans h3⟩
  | E => exact ⟨h1, h3⟩
  | PS => exact ⟨h2, h4⟩
  | S => exact ⟨h1.trans h3, le_rfl⟩

private lemma enat_sub_one_add_one_of_two_le {F : ℕ∞} (hF : (2 : ℕ∞) ≤ F) :
    F - 1 + 1 = F := by
  cases F with
  | top => rfl
  | coe n =>
    have hn : 2 ≤ n := Nat.cast_le.mp hF
    exact_mod_cast (show n - 1 + 1 = n by omega)

/-- **Exact definitional correspondence for the four printed consecutive-base endpoints**
(`GF-663`, `GF-674`, `GF-684`):
1. `P_x(N, ε) = ⨅ M ≥ N, B_x(M, ε)` and `P_{x, ⋆}(N, ε) = ⨅ M ≥ N, B_{x, ⋆}(M, ε)`;
2. `1 ≤ P_x(N, ε) ≤ R_x(N, ε) ≤ B_{x, ⋆}(N, ε)` for every `R ∈ {B, B_⋆, P, P_⋆}`;
3. Exact off-by-one bridges to `printedFirstBadBase` (`R = F - 1`, `R + 1 = F`), to natural-order
   `scanTrialIndex` (`R = J_nat`), and to `passingPrefixLen` (`J_nat - 1 = R - 1`,
   `passingPrefixLen J_nat + 1 = R`). -/
theorem printedBaseRange_correspondence (x : ℝ) (N : ℕ) (ε : ℝ) :
    printedBaseRange .P x N ε = ⨅ (M : ℕ) (_ : N ≤ M), printedBaseRange .B x M ε ∧
    printedBaseRange .P_star x N ε = ⨅ (M : ℕ) (_ : N ≤ M), printedBaseRange .B_star x M ε ∧
    (∀ k : PrintedRangeKind,
      (1 : ℕ∞) ≤ printedBaseRange k x N ε ∧
      (2 : ℕ∞) ≤ printedFirstBadBase k x N ε ∧
      printedBaseRange .P x N ε ≤ printedBaseRange k x N ε ∧
      printedBaseRange k x N ε ≤ printedBaseRange .B_star x N ε ∧
      printedBaseRange k x N ε = printedFirstBadBase k x N ε - 1 ∧
      printedBaseRange k x N ε + 1 = printedFirstBadBase k x N ε ∧
      printedBaseRange k x N ε = scanTrialIndex k.toScan naturalBaseList x N ε ∧
      passingPrefixLen (scanTrialIndex k.toScan naturalBaseList x N ε) =
        printedBaseRange k x N ε - 1 ∧
      passingPrefixLen (scanTrialIndex k.toScan naturalBaseList x N ε) + 1 =
        printedBaseRange k x N ε) := by
  refine ⟨persistentBaseRange_eq_iInf _ N ε, persistentBaseRange_eq_iInf _ N ε, fun k => ?_⟩
  obtain ⟨hc1, hc2, hc3, hc4⟩ := four_ranges_chain x N ε
  obtain ⟨htPE, htE, htPS, htS⟩ := four_baseRanges_eq_naturalOrder_trialIndices x N ε
  have h1 : (1 : ℕ∞) ≤ printedBaseRange k x N ε := by
    cases k with
    | B => dsimp [printedBaseRange]; exact one_le_baseRange _ N ε
    | B_star => dsimp [printedBaseRange]; exact one_le_baseRange _ N ε
    | P => dsimp [printedBaseRange]; exact one_le_persistentBaseRange _ N ε
    | P_star => dsimp [printedBaseRange]; exact one_le_persistentBaseRange _ N ε
  have h2 : (2 : ℕ∞) ≤ printedFirstBadBase k x N ε := by
    cases k with
    | B => dsimp [printedFirstBadBase]; exact two_le_firstBadBase _ N ε
    | B_star => dsimp [printedFirstBadBase]; exact two_le_firstBadBase _ N ε
    | P => dsimp [printedFirstBadBase]; exact two_le_persistentFirstBadBase _ N ε
    | P_star => dsimp [printedFirstBadBase]; exact two_le_persistentFirstBadBase _ N ε
  have hsand : printedBaseRange .P x N ε ≤ printedBaseRange k x N ε ∧
      printedBaseRange k x N ε ≤ printedBaseRange .B_star x N ε := by
    cases k with
    | B => exact ⟨hc1, hc3⟩
    | B_star => exact ⟨hc1.trans hc3, le_rfl⟩
    | P => exact ⟨le_rfl, hc1.trans hc3⟩
    | P_star => exact ⟨hc2, hc4⟩
  have hsub : printedBaseRange k x N ε = printedFirstBadBase k x N ε - 1 := by
    cases k with
    | B => dsimp [printedBaseRange, printedFirstBadBase]; exact baseRange_eq_firstBadBase_sub_one _ N ε
    | B_star => dsimp [printedBaseRange, printedFirstBadBase]; exact baseRange_eq_firstBadBase_sub_one _ N ε
    | P =>
      dsimp [printedBaseRange, printedFirstBadBase]
      exact persistentBaseRange_eq_persistentFirstBadBase_sub_one _ N ε
    | P_star =>
      dsimp [printedBaseRange, printedFirstBadBase]
      exact persistentBaseRange_eq_persistentFirstBadBase_sub_one _ N ε
  have hadd : printedBaseRange k x N ε + 1 = printedFirstBadBase k x N ε := by
    rw [hsub]
    exact enat_sub_one_add_one_of_two_le h2
  have hnat : printedBaseRange k x N ε = scanTrialIndex k.toScan naturalBaseList x N ε := by
    cases k with
    | B => exact htE
    | B_star => exact htS
    | P => exact htPE
    | P_star => exact htPS
  have hpref : passingPrefixLen (scanTrialIndex k.toScan naturalBaseList x N ε) =
      printedBaseRange k x N ε - 1 := by
    rw [← hnat]; rfl
  have hpref_add : passingPrefixLen (scanTrialIndex k.toScan naturalBaseList x N ε) + 1 =
      printedBaseRange k x N ε := by
    rw [hpref]
    by_cases htop : printedBaseRange k x N ε = ⊤
    · rw [htop]; rfl
    · set n := (printedBaseRange k x N ε).toNat
      have hR : printedBaseRange k x N ε = (n : ℕ∞) := (ENat.natCast_toNat htop).symm
      rw [hR] at h1 ⊢
      have hn : 1 ≤ n := Nat.cast_le.mp h1
      exact_mod_cast (show n - 1 + 1 = n by omega)
  exact ⟨h1, h2, hsand.1, hsand.2, hsub, hadd, hnat, hpref, hpref_add⟩

/-- No failing base exists on or below `printedBaseRange k x N ε`: every failing base in
`Phase97Depth.fails scan x N ε` strictly exceeds `printedBaseRange (ofScan scan) x N ε`. -/
theorem gt_printedBaseRange_of_fails {scan : Phase97Depth.Scan} {x : ℝ} {N b : ℕ} {ε : ℝ}
    (hf : Phase97Depth.fails scan x N ε b) :
    printedBaseRange (PrintedRangeKind.ofScan scan) x N ε < (b : ℕ∞) := by
  by_contra! hle
  cases scan with
  | E =>
    dsimp [PrintedRangeKind.ofScan, printedBaseRange] at hle
    exact (not_le_of_gt hf.2) (pass_of_le_baseRange hf.1 hle)
  | S =>
    dsimp [PrintedRangeKind.ofScan, printedBaseRange] at hle
    exact (not_le_of_gt hf.2) (pass_of_le_baseRange hf.1 hle)
  | PE =>
    dsimp [PrintedRangeKind.ofScan, printedBaseRange] at hle
    obtain ⟨hb2, M, hM, hbad⟩ := hf
    exact (not_le_of_gt hbad) (pass_of_le_persistentBaseRange hM hb2 hle)
  | PS =>
    dsimp [PrintedRangeKind.ofScan, printedBaseRange] at hle
    obtain ⟨hb2, M, hM, hbad⟩ := hf
    exact (not_le_of_gt hbad) (pass_of_le_persistentBaseRange hM hb2 hle)

private lemma scaledLogRange_eq_coe_toNat {R : ℕ → ℕ∞} {N : ℕ} (h : R N ≠ ⊤) :
    scaledLogRange R N = (((Real.log ((R N).toNat : ℝ) / (N : ℝ)) : ℝ) : EReal) := by
  unfold scaledLogRange
  rcases hR : R N with _ | n
  · exact (h hR).elim
  · rfl

private lemma scaledDescCost_eq_coe_toNat {C : ℕ → ℕ∞} {N : ℕ} (h : C N ≠ ⊤) :
    scaledDescCost C N = (((((C N).toNat : ℝ) / (N : ℝ)) : ℝ) : EReal) := by
  unfold scaledDescCost
  rcases hC : C N with _ | c
  · exact (h hC).elim
  · rfl

/-- **Exact `EReal`-to-`ℝ` log-rate & eventual-finiteness equivalence**:
`scaledLogRange R` converges to a finite real limit `(L : EReal)` iff `R N ≠ ⊤` eventually and the
real-valued ratio `Real.log ((R N).toNat : ℝ) / (N : ℝ)` converges to `L` in `ℝ`. -/
theorem tendsto_scaledLogRange_coe_iff (R : ℕ → ℕ∞) (L : ℝ) :
    Tendsto (scaledLogRange R) atTop (𝓝 (L : EReal)) ↔
      (∀ᶠ N : ℕ in atTop, R N ≠ ⊤) ∧
      Tendsto (fun N : ℕ => Real.log ((R N).toNat : ℝ) / (N : ℝ)) atTop (𝓝 L) := by
  constructor
  · intro h
    obtain ⟨hlo, hhi⟩ := tendsto_order.mp h
    have hlt_top : ∀ᶠ N : ℕ in atTop, scaledLogRange R N < (((L + 1 : ℝ)) : EReal) :=
      hhi (((L + 1 : ℝ)) : EReal) (EReal.coe_lt_coe_iff.mpr (by linarith))
    have hfin : ∀ᶠ N : ℕ in atTop, R N ≠ ⊤ := by
      filter_upwards [hlt_top] with N hN htop
      unfold scaledLogRange at hN
      rw [htop] at hN
      exact not_lt_of_ge le_top hN
    refine ⟨hfin, tendsto_order.mpr ⟨fun a ha => ?_, fun b hb => ?_⟩⟩
    · filter_upwards [hfin, hlo (a : EReal) (EReal.coe_lt_coe_iff.mpr ha)] with N hN haN
      rw [scaledLogRange_eq_coe_toNat hN] at haN
      exact EReal.coe_lt_coe_iff.mp haN
    · filter_upwards [hfin, hhi (b : EReal) (EReal.coe_lt_coe_iff.mpr hb)] with N hN hbN
      rw [scaledLogRange_eq_coe_toNat hN] at hbN
      exact EReal.coe_lt_coe_iff.mp hbN
  · rintro ⟨hfin, hreal⟩
    obtain ⟨hlo, hhi⟩ := tendsto_order.mp hreal
    refine tendsto_order.mpr ⟨fun y hy => ?_, fun y hy => ?_⟩
    · induction y using EReal.rec with
      | bot =>
        filter_upwards [hfin] with N hN
        rw [scaledLogRange_eq_coe_toNat hN]
        exact EReal.bot_lt_coe _
      | top => exact (not_top_lt hy).elim
      | coe a =>
        filter_upwards [hfin, hlo a (EReal.coe_lt_coe_iff.mp hy)] with N hN haN
        rw [scaledLogRange_eq_coe_toNat hN]
        exact EReal.coe_lt_coe_iff.mpr haN
    · induction y using EReal.rec with
      | bot => exact (not_lt_bot hy).elim
      | top =>
        filter_upwards [hfin] with N hN
        rw [scaledLogRange_eq_coe_toNat hN]
        exact EReal.coe_lt_top _
      | coe b =>
        filter_upwards [hfin, hhi b (EReal.coe_lt_coe_iff.mp hy)] with N hN hbN
        rw [scaledLogRange_eq_coe_toNat hN]
        exact EReal.coe_lt_coe_iff.mpr hbN

/-- **Exact `EReal`-to-`ℝ` description-cost rate & eventual-finiteness equivalence**:
`scaledDescCost C` converges to `(L : EReal)` iff `C N ≠ ⊤` eventually and `((C N).toNat : ℝ) / N → L`. -/
theorem tendsto_scaledDescCost_coe_iff (C : ℕ → ℕ∞) (L : ℝ) :
    Tendsto (scaledDescCost C) atTop (𝓝 (L : EReal)) ↔
      (∀ᶠ N : ℕ in atTop, C N ≠ ⊤) ∧
      Tendsto (fun N : ℕ => ((C N).toNat : ℝ) / (N : ℝ)) atTop (𝓝 L) := by
  constructor
  · intro h
    obtain ⟨hlo, hhi⟩ := tendsto_order.mp h
    have hfin : ∀ᶠ N : ℕ in atTop, C N ≠ ⊤ := by
      filter_upwards [hhi (((L + 1 : ℝ)) : EReal) (EReal.coe_lt_coe_iff.mpr (by linarith))]
        with N hN htop
      unfold scaledDescCost at hN
      rw [htop] at hN
      exact not_lt_of_ge le_top hN
    refine ⟨hfin, tendsto_order.mpr ⟨fun a ha => ?_, fun b hb => ?_⟩⟩
    · filter_upwards [hfin, hlo (a : EReal) (EReal.coe_lt_coe_iff.mpr ha)] with N hN haN
      rw [scaledDescCost_eq_coe_toNat hN] at haN
      exact EReal.coe_lt_coe_iff.mp haN
    · filter_upwards [hfin, hhi (b : EReal) (EReal.coe_lt_coe_iff.mpr hb)] with N hN hbN
      rw [scaledDescCost_eq_coe_toNat hN] at hbN
      exact EReal.coe_lt_coe_iff.mp hbN
  · rintro ⟨hfin, hreal⟩
    obtain ⟨hlo, hhi⟩ := tendsto_order.mp hreal
    refine tendsto_order.mpr ⟨fun y hy => ?_, fun y hy => ?_⟩
    · induction y using EReal.rec with
      | bot =>
        filter_upwards [hfin] with N hN
        rw [scaledDescCost_eq_coe_toNat hN]
        exact EReal.bot_lt_coe _
      | top => exact (not_top_lt hy).elim
      | coe a =>
        filter_upwards [hfin, hlo a (EReal.coe_lt_coe_iff.mp hy)] with N hN haN
        rw [scaledDescCost_eq_coe_toNat hN]
        exact EReal.coe_lt_coe_iff.mpr haN
    · induction y using EReal.rec with
      | bot => exact (not_lt_bot hy).elim
      | top =>
        filter_upwards [hfin] with N hN
        rw [scaledDescCost_eq_coe_toNat hN]
        exact EReal.coe_lt_top _
      | coe b =>
        filter_upwards [hfin, hhi b (EReal.coe_lt_coe_iff.mp hy)] with N hN hbN
        rw [scaledDescCost_eq_coe_toNat hN]
        exact EReal.coe_lt_coe_iff.mpr hbN

/-- **Positive-rate off-by-one (`R ± 1`) and base-2 `bitLen` conversion (`L / log 2`)**:
Whenever `0 < L` and `scaledLogRange R → (L : EReal)`:
1. Eventually `R N ≠ ⊤` and `2 ≤ (R N).toNat`;
2. Both `R N + 1` (`firstBadBase`) and `R N - 1` (`passingPrefixLen`) have the same log rate `L`;
3. `((bitLen (R N).toNat : ℝ)) / (N : ℝ) → L / Real.log 2` and
   `((Nat.log2 (R N).toNat : ℝ)) / (N : ℝ) → L / Real.log 2` (yielding `binaryRateA ε` when
   `L = bernoulliRateI ε`). -/
theorem positive_logRate_offByOne_and_bitRate_conversions {R : ℕ → ℕ∞} {L : ℝ}
    (hL : 0 < L) (htend : Tendsto (scaledLogRange R) atTop (𝓝 (L : EReal))) :
    (∀ᶠ N : ℕ in atTop, R N ≠ ⊤ ∧ 2 ≤ (R N).toNat) ∧
    Tendsto (scaledLogRange (fun N => R N + 1)) atTop (𝓝 (L : EReal)) ∧
    Tendsto (scaledLogRange (fun N => R N - 1)) atTop (𝓝 (L : EReal)) ∧
    Tendsto (fun N : ℕ => (bitLen (R N).toNat : ℝ) / (N : ℝ)) atTop (𝓝 (L / Real.log 2)) ∧
    Tendsto (fun N : ℕ => (Nat.log2 (R N).toNat : ℝ) / (N : ℝ)) atTop (𝓝 (L / Real.log 2)) := by
  obtain ⟨hfin, hreal⟩ := (tendsto_scaledLogRange_coe_iff R L).mp htend
  have hlog2_pos : 0 < Real.log 2 := Real.log_pos one_lt_two
  obtain ⟨N₀, hN₀⟩ := exists_nat_gt (2 * Real.log 2 / L + 1)
  have hlo_half : ∀ᶠ N : ℕ in atTop, L / 2 < Real.log ((R N).toNat : ℝ) / (N : ℝ) :=
    (tendsto_order.mp hreal).1 (L / 2) (half_lt_self hL)
  have hge2 : ∀ᶠ N : ℕ in atTop, R N ≠ ⊤ ∧ 2 ≤ (R N).toNat := by
    filter_upwards [hfin, hlo_half, eventually_ge_atTop (max 1 N₀)] with N hN hhalf hNge
    refine ⟨hN, ?_⟩
    have hN1 : 1 ≤ N := (le_max_left 1 N₀).trans hNge
    have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
    have hN_gt : 2 * Real.log 2 / L < (N : ℝ) :=
      (by linarith : 2 * Real.log 2 / L < (N₀ : ℝ)).trans_le
        (by exact_mod_cast (le_max_right 1 N₀).trans hNge)
    have hlog_gt : Real.log 2 < Real.log ((R N).toNat : ℝ) := by
      have h1 : Real.log 2 < (L / 2) * (N : ℝ) := by
        have := (div_lt_iff₀ hL).mp hN_gt
        linarith
      have h2 := (lt_div_iff₀ hN_pos).mp hhalf
      linarith
    by_contra hlt2
    have hle1 : (R N).toNat ≤ 1 := by omega
    interval_cases (R N).toNat
    · simp at hlog_gt; linarith
    · simp at hlog_gt; linarith
  have hfin_add : ∀ᶠ N : ℕ in atTop, R N + 1 ≠ ⊤ := by
    filter_upwards [hge2] with N ⟨hN, _⟩
    set n := (R N).toNat
    have hR : R N + 1 = ((n + 1 : ℕ) : ℕ∞) := by
      rw [← ENat.natCast_toNat hN]; push_cast; rfl
    rw [hR]
    exact ENat.natCast_ne_top (n + 1)
  have hfin_sub : ∀ᶠ N : ℕ in atTop, R N - 1 ≠ ⊤ := by
    filter_upwards [hge2] with N ⟨hN, _⟩
    set n := (R N).toNat
    have hR : R N - 1 = ((n - 1 : ℕ) : ℕ∞) := by
      rw [← ENat.natCast_toNat hN]; rfl
    rw [hR]
    exact ENat.natCast_ne_top (n - 1)
  have hinvN : Tendsto (fun N : ℕ => Real.log 2 / (N : ℝ)) atTop (𝓝 0) := by
    refine tendsto_order.mpr ⟨fun a ha => ?_, fun b hb => ?_⟩
    · filter_upwards [eventually_ge_atTop 1] with N _
      exact ha.trans_le (by positivity)
    · obtain ⟨M, hM⟩ := exists_nat_gt (Real.log 2 / b + 1)
      filter_upwards [eventually_ge_atTop (max 1 M)] with N hN
      have hN_pos : (0 : ℝ) < (N : ℝ) :=
        by exact_mod_cast (show 0 < N by have := (le_max_left 1 M).trans hN; omega)
      rw [div_lt_iff₀ hN_pos]
      have hM_le : (M : ℝ) ≤ (N : ℝ) := by exact_mod_cast (le_max_right 1 M).trans hN
      have hlt : Real.log 2 / b < (N : ℝ) := (by linarith : Real.log 2 / b < (M : ℝ)).trans_le hM_le
      have := (div_lt_iff₀ hb).mp hlt
      linarith
  have honeInvN : Tendsto (fun N : ℕ => (1 : ℝ) / (N : ℝ)) atTop (𝓝 0) := by
    have hmul := hinvN.const_mul (1 / Real.log 2)
    rw [mul_zero] at hmul
    refine hmul.congr fun N => ?_
    field_simp [hlog2_pos.ne']
  have hreal_add :
      Tendsto (fun N : ℕ => Real.log ((R N + 1).toNat : ℝ) / (N : ℝ)) atTop (𝓝 L) := by
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hreal
      (by have h := hreal.add hinvN; rwa [add_zero] at h) ?_ ?_
    · filter_upwards [hge2, eventually_ge_atTop 1] with N ⟨hN, h2⟩ _
      set n := (R N).toNat
      have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (show 0 < n by omega)
      have hto : (R N + 1).toNat = n + 1 := by
        have hR1 : R N + 1 = ((n + 1 : ℕ) : ℕ∞) := by
          rw [← ENat.natCast_toNat hN]; push_cast; rfl
        rw [hR1]; rfl
      rw [hto]
      exact div_le_div_of_nonneg_right
        (Real.log_le_log hn_pos (by exact_mod_cast Nat.le_succ n)) (Nat.cast_nonneg N)
    · filter_upwards [hge2, eventually_ge_atTop 1] with N ⟨hN, h2⟩ _
      set n := (R N).toNat
      have hn2 : 2 ≤ n := h2
      have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (show 0 < n by omega)
      have hto : (R N + 1).toNat = n + 1 := by
        have hR1 : R N + 1 = ((n + 1 : ℕ) : ℕ∞) := by
          rw [← ENat.natCast_toNat hN]; push_cast; rfl
        rw [hR1]; rfl
      rw [hto]
      have hlog_ub : Real.log ((n + 1 : ℕ) : ℝ) ≤ Real.log (n : ℝ) + Real.log 2 := by
        have hle2n : ((n + 1 : ℕ) : ℝ) ≤ (n : ℝ) * 2 :=
          by exact_mod_cast (show n + 1 ≤ n * 2 by omega)
        calc
          Real.log ((n + 1 : ℕ) : ℝ) ≤ Real.log ((n : ℝ) * 2) :=
            Real.log_le_log (by positivity) hle2n
          _ = Real.log (n : ℝ) + Real.log 2 := Real.log_mul hn_pos.ne' two_pos.ne'
      calc
        Real.log ((n + 1 : ℕ) : ℝ) / (N : ℝ)
            ≤ (Real.log (n : ℝ) + Real.log 2) / (N : ℝ) :=
          div_le_div_of_nonneg_right hlog_ub (Nat.cast_nonneg N)
        _ = Real.log (n : ℝ) / (N : ℝ) + Real.log 2 / (N : ℝ) := add_div _ _ _
  have hreal_sub :
      Tendsto (fun N : ℕ => Real.log ((R N - 1).toNat : ℝ) / (N : ℝ)) atTop (𝓝 L) := by
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
      (by have h := hreal.sub hinvN; rwa [sub_zero] at h) hreal ?_ ?_
    · filter_upwards [hge2, eventually_ge_atTop 1] with N ⟨hN, h2⟩ _
      set n := (R N).toNat
      have hn2 : 2 ≤ n := h2
      have hnm1_pos : (0 : ℝ) < ((n - 1 : ℕ) : ℝ) := by exact_mod_cast (show 0 < n - 1 by omega)
      have hto : (R N - 1).toNat = n - 1 := by
        have hRm1 : R N - 1 = ((n - 1 : ℕ) : ℕ∞) := by
          rw [← ENat.natCast_toNat hN]; rfl
        rw [hRm1]; rfl
      rw [hto]
      have hlog_lb : Real.log (n : ℝ) - Real.log 2 ≤ Real.log ((n - 1 : ℕ) : ℝ) := by
        have hle : (n : ℝ) ≤ ((n - 1 : ℕ) : ℝ) * 2 :=
          by exact_mod_cast (show n ≤ (n - 1) * 2 by omega)
        have h1 := Real.log_le_log (by exact_mod_cast (show 0 < n by omega)) hle
        rw [Real.log_mul hnm1_pos.ne' two_pos.ne'] at h1
        linarith
      calc
        Real.log (n : ℝ) / (N : ℝ) - Real.log 2 / (N : ℝ)
            = (Real.log (n : ℝ) - Real.log 2) / (N : ℝ) := (sub_div _ _ _).symm
        _ ≤ Real.log ((n - 1 : ℕ) : ℝ) / (N : ℝ) :=
          div_le_div_of_nonneg_right hlog_lb (Nat.cast_nonneg N)
    · filter_upwards [hge2, eventually_ge_atTop 1] with N ⟨hN, h2⟩ _
      set n := (R N).toNat
      have hn2 : 2 ≤ n := h2
      have hnm1_pos : (0 : ℝ) < ((n - 1 : ℕ) : ℝ) := by exact_mod_cast (show 0 < n - 1 by omega)
      have hto : (R N - 1).toNat = n - 1 := by
        have hRm1 : R N - 1 = ((n - 1 : ℕ) : ℕ∞) := by
          rw [← ENat.natCast_toNat hN]; rfl
        rw [hRm1]; rfl
      rw [hto]
      exact div_le_div_of_nonneg_right
        (Real.log_le_log hnm1_pos (by exact_mod_cast Nat.sub_le n 1)) (Nat.cast_nonneg N)
  have hdiv_log2 :
      Tendsto (fun N : ℕ => (Real.log ((R N).toNat : ℝ) / (N : ℝ)) / Real.log 2)
        atTop (𝓝 (L / Real.log 2)) :=
    hreal.div_const (Real.log 2)
  have hbit :
      Tendsto (fun N : ℕ => (bitLen (R N).toNat : ℝ) / (N : ℝ)) atTop (𝓝 (L / Real.log 2)) := by
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hdiv_log2
      (by have h := hdiv_log2.add honeInvN; rwa [add_zero] at h) ?_ ?_
    · filter_upwards [hge2, eventually_ge_atTop 1] with N ⟨_, h2⟩ hN1
      have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
      set m := (R N).toNat
      obtain ⟨_, _, hhi, _⟩ := bitLen_spec_and_log2 (show 0 < m by omega)
      have hm_pos : (0 : ℝ) < (m : ℝ) := by exact_mod_cast (show 0 < m by omega)
      have hlog_lt : Real.log (m : ℝ) < (bitLen m : ℝ) * Real.log 2 := by
        have h1 := Real.log_lt_log hm_pos (show (m : ℝ) < (2 : ℝ) ^ bitLen m by exact_mod_cast hhi)
        rwa [Real.log_pow] at h1
      have hle : Real.log (m : ℝ) / Real.log 2 ≤ (bitLen m : ℝ) :=
        ((div_lt_iff₀ hlog2_pos).mpr hlog_lt).le
      rw [div_right_comm]
      exact div_le_div_of_nonneg_right hle hN_pos.le
    · filter_upwards [hge2, eventually_ge_atTop 1] with N ⟨_, h2⟩ hN1
      have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
      set m := (R N).toNat
      obtain ⟨hbl1, hlo, _, _⟩ := bitLen_spec_and_log2 (show 0 < m by omega)
      have hlog_ge : ((bitLen m - 1 : ℕ) : ℝ) * Real.log 2 ≤ Real.log (m : ℝ) := by
        have h1 := Real.log_le_log (pow_pos two_pos _)
          (show (2 : ℝ) ^ (bitLen m - 1) ≤ (m : ℝ) by exact_mod_cast hlo)
        rwa [Real.log_pow] at h1
      have hle : (bitLen m : ℝ) ≤ Real.log (m : ℝ) / Real.log 2 + 1 := by
        rw [Nat.cast_sub hbl1] at hlog_ge
        have := (le_div_iff₀ hlog2_pos).mpr hlog_ge
        linarith
      calc
        (bitLen m : ℝ) / (N : ℝ)
            ≤ (Real.log (m : ℝ) / Real.log 2 + 1) / (N : ℝ) :=
          div_le_div_of_nonneg_right hle hN_pos.le
        _ = (Real.log (m : ℝ) / (N : ℝ)) / Real.log 2 + (1 : ℝ) / (N : ℝ) := by
          rw [add_div, div_right_comm]
  have hlog2_nat :
      Tendsto (fun N : ℕ => (Nat.log2 (R N).toNat : ℝ) / (N : ℝ)) atTop (𝓝 (L / Real.log 2)) := by
    have hsub := hbit.sub honeInvN
    simp only [sub_zero] at hsub
    refine hsub.congr' ?_
    filter_upwards [hge2, eventually_ge_atTop 1] with N ⟨_, h2⟩ _
    have hbl := (bitLen_spec_and_log2 (show 0 < (R N).toNat by omega)).2.2.2
    rw [hbl]
    push_cast
    ring
  refine ⟨hge2,
    (tendsto_scaledLogRange_coe_iff _ L).mpr ⟨hfin_add, hreal_add⟩,
    (tendsto_scaledLogRange_coe_iff _ L).mpr ⟨hfin_sub, hreal_sub⟩,
    hbit, hlog2_nat⟩

/-- **Printed Fourier tail** `T_μ(H) = sup_{h ∈ ℤ \ {0}, |h| ≥ H} ‖μ̂(h)‖` (`GF-663`, `GF-674`). -/
noncomputable def fourierTail (μ : Measure ℝ) (H : ℝ) : ℝ :=
  sSup {r : ℝ | ∃ h : ℤ, h ≠ 0 ∧ H ≤ |(h : ℝ)| ∧ r = ‖Phase94Fourier.fourierCoeff μ h‖}

private lemma norm_fourierCoeff_le_one (μ : Measure ℝ) [IsProbabilityMeasure μ] (h : ℤ) :
    ‖Phase94Fourier.fourierCoeff μ h‖ ≤ 1 := by
  calc
    ‖Phase94Fourier.fourierCoeff μ h‖ = ‖∫ x, phase (-(h : ℝ) * x) ∂μ‖ := rfl
    _ ≤ 1 * μ.real Set.univ :=
      norm_integral_le_of_norm_le_const (Eventually.of_forall fun _ => (norm_phase _).le)
    _ = 1 := by simp [Measure.real]

private lemma fourierTail_set_nonempty (μ : Measure ℝ) (H : ℝ) :
    {r : ℝ | ∃ h : ℤ, h ≠ 0 ∧ H ≤ |(h : ℝ)| ∧ r = ‖Phase94Fourier.fourierCoeff μ h‖}.Nonempty := by
  obtain ⟨n, hn⟩ := exists_nat_gt (max 1 H)
  have hn1 : 1 ≤ n := by
    have : (1 : ℝ) < (n : ℝ) := (le_max_left 1 H).trans_lt hn
    exact_mod_cast (show 0 < n by exact_mod_cast (zero_lt_one.trans this))
  refine ⟨‖Phase94Fourier.fourierCoeff μ (n : ℤ)‖, (n : ℤ), by omega, ?_, rfl⟩
  have hHR : H ≤ (n : ℝ) := ((le_max_right 1 H).trans_lt hn).le
  have habs : |((n : ℤ) : ℝ)| = (n : ℝ) := by
    rw [Int.cast_natCast, abs_of_nonneg (Nat.cast_nonneg (α := ℝ) n)]
  rwa [habs]

private lemma fourierTail_set_bddAbove (μ : Measure ℝ) [IsProbabilityMeasure μ] (H : ℝ) :
    BddAbove {r : ℝ | ∃ h : ℤ, h ≠ 0 ∧ H ≤ |(h : ℝ)| ∧ r = ‖Phase94Fourier.fourierCoeff μ h‖} := by
  refine ⟨1, ?_⟩
  rintro _ ⟨h, _, _, rfl⟩
  exact norm_fourierCoeff_le_one μ h

/-- When `0 < H`, `|h| ≥ H` automatically excludes `h = 0`, matching `sup_{|h| ≥ H} |μ̂(h)|`. -/
theorem fourierTail_eq_sSup_of_pos (μ : Measure ℝ) {H : ℝ} (hH : 0 < H) :
    fourierTail μ H =
      sSup {r : ℝ | ∃ h : ℤ, H ≤ |(h : ℝ)| ∧ r = ‖Phase94Fourier.fourierCoeff μ h‖} := by
  unfold fourierTail
  congr 1
  ext r
  constructor
  · rintro ⟨h, _, hge, hr⟩
    exact ⟨h, hge, hr⟩
  · rintro ⟨h, hge, hr⟩
    refine ⟨h, ?_, hge, hr⟩
    rintro rfl
    simp at hge
    linarith

theorem fourierTail_bounds_and_le_iff (μ : Measure ℝ) [IsProbabilityMeasure μ] (H : ℝ) :
    0 ≤ fourierTail μ H ∧
    fourierTail μ H ≤ 1 ∧
    (∀ h : ℤ, h ≠ 0 → H ≤ |(h : ℝ)| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ fourierTail μ H) ∧
    (∀ B : ℝ, 0 ≤ B →
      (fourierTail μ H ≤ B ↔
        ∀ h : ℤ, h ≠ 0 → H ≤ |(h : ℝ)| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ B)) := by
  obtain ⟨r₀, h₀, hh₀_ne, hh₀_ge, rfl⟩ := fourierTail_set_nonempty μ H
  have hle_sup : ∀ h : ℤ, h ≠ 0 → H ≤ |(h : ℝ)| →
      ‖Phase94Fourier.fourierCoeff μ h‖ ≤ fourierTail μ H := fun h hne hge =>
    le_csSup (fourierTail_set_bddAbove μ H) ⟨h, hne, hge, rfl⟩
  refine ⟨(norm_nonneg _).trans (hle_sup h₀ hh₀_ne hh₀_ge),
    csSup_le (fourierTail_set_nonempty μ H) (by rintro _ ⟨h, _, _, rfl⟩; exact norm_fourierCoeff_le_one μ h),
    hle_sup, fun B _ => ⟨fun hB h hne hge => (hle_sup h hne hge).trans hB, fun hall => ?_⟩⟩
  refine csSup_le (fourierTail_set_nonempty μ H) ?_
  rintro _ ⟨h, hne, hge, rfl⟩
  exact hall h hne hge

theorem fourierTail_antitone (μ : Measure ℝ) [IsProbabilityMeasure μ] :
    Antitone (fourierTail μ) := by
  intro H₁ H₂ h12
  refine csSup_le (fourierTail_set_nonempty μ H₂) ?_
  rintro _ ⟨h, hne, hge, rfl⟩
  exact (fourierTail_bounds_and_le_iff μ H₁).2.2.1 h hne (h12.trans hge)

/-- Lebesgue measure on `[0, 1)` has `fourierTail = 0` at every threshold `H`. -/
theorem fourierTail_lebesgue_unitInterval_eq_zero (H : ℝ) :
    fourierTail (volume.restrict (Set.Ico (0 : ℝ) 1)) H = 0 := by
  have := isProbabilityMeasure_volume_Ico
  obtain ⟨h0, _, _, hiff⟩ := fourierTail_bounds_and_le_iff (volume.restrict (Set.Ico (0 : ℝ) 1)) H
  refine le_antisymm ((hiff 0 le_rfl).mpr fun h hne _ => ?_) h0
  rw [lebesgue_unitInterval_fourier_zero.2 h hne, norm_zero]

/-- Printed universal subexponential integer-tail decay (`GF-663`, `GF-674`, `GF-684`):
for every `A > 0`, `T_μ(H) ≤ exp(-A √(log H))` for all integers `H ≥ H_A` (`H_A ≥ 1`). -/
def PrintedSubexpTailDecay (μ : Measure ℝ) : Prop :=
  ∀ A : ℝ, 0 < A → ∃ H_A : ℕ, 1 ≤ H_A ∧
    ∀ H : ℕ, H_A ≤ H → fourierTail μ (H : ℝ) ≤ Real.exp (-A * Real.sqrt (Real.log (H : ℝ)))

/-- Printed one-constant subexponential integer-tail decay (`GF-663`, `GF-674` positive lower-rate
remark): `T_μ(H) ≤ exp(-A √(log H))` for all integers `H ≥ H₀` at one fixed `A > 0`. -/
def PrintedFixedConstTailDecay (μ : Measure ℝ) (A : ℝ) : Prop :=
  0 < A ∧ ∃ H₀ : ℕ, 1 ≤ H₀ ∧
    ∀ H : ℕ, H₀ ≤ H → fourierTail μ (H : ℝ) ≤ Real.exp (-A * Real.sqrt (Real.log (H : ℝ)))

/-- Exact equivalence between `PrintedSubexpTailDecay μ` and the pointwise Fourier decay hypothesis
of `Phase98HeadlineClosures`. -/
theorem printedSubexpTailDecay_iff_pointwise (μ : Measure ℝ) [IsProbabilityMeasure μ] :
    PrintedSubexpTailDecay μ ↔
      (∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
        ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
          ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|))) := by
  constructor
  · intro hprint A hA
    obtain ⟨H_A, hH1, htail⟩ := hprint A hA
    refine ⟨(H_A : ℝ), by exact_mod_cast hH1, fun h hh => ?_⟩
    have hnat : |(h : ℝ)| = (h.natAbs : ℝ) := by
      rw [← Int.cast_abs, Int.abs_eq_natAbs, Int.cast_natCast]
    have hge : H_A ≤ h.natAbs := by
      rw [hnat] at hh; exact Nat.cast_le.mp hh
    have hne : h ≠ 0 := by
      intro rfl; simp at hge; omega
    calc
      ‖Phase94Fourier.fourierCoeff μ h‖
          ≤ fourierTail μ (h.natAbs : ℝ) :=
        (fourierTail_bounds_and_le_iff μ (h.natAbs : ℝ)).2.2.1 h hne (by rw [hnat])
      _ ≤ Real.exp (-A * Real.sqrt (Real.log (h.natAbs : ℝ))) := htail h.natAbs hge
      _ = Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)) := by rw [hnat]
  · intro hpt A hA
    obtain ⟨H_A, hH1, hdecay⟩ := hpt A hA
    let N_A : ℕ := max 1 ⌈H_A⌉₊
    refine ⟨N_A, le_max_left 1 _, fun H hH => ?_⟩
    have hH_pos : (0 : ℝ) < (H : ℝ) := by
      have : 1 ≤ H := (le_max_left 1 ⌈H_A⌉₊).trans hH
      exact_mod_cast (show 0 < H by omega)
    refine ((fourierTail_bounds_and_le_iff μ (H : ℝ)).2.2.2 _ (Real.exp_pos _).le).mpr ?_
    intro h _ hh
    have hHA_le_H : H_A ≤ (H : ℝ) :=
      (Nat.le_ceil H_A).trans
        (by exact_mod_cast ((le_max_right 1 ⌈H_A⌉₊).trans hH : ⌈H_A⌉₊ ≤ H))
    have hlog : Real.log (H : ℝ) ≤ Real.log |(h : ℝ)| := Real.log_le_log hH_pos hh
    refine (hdecay h (hHA_le_H.trans hh)).trans (Real.exp_le_exp.mpr ?_)
    have hm := mul_le_mul_of_nonneg_left (Real.sqrt_le_sqrt hlog) hA.le
    linarith

/-- Exact equivalence between `PrintedFixedConstTailDecay μ A` and the pointwise one-constant
Fourier decay hypothesis of `Phase94FourierRange.ae_fixed_const_subexp_positive_lower_rate`. -/
theorem printedFixedConstTailDecay_iff_pointwise (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (A : ℝ) :
    PrintedFixedConstTailDecay μ A ↔
      (0 < A ∧ ∃ H₀ : ℝ, 1 ≤ H₀ ∧
        ∀ h : ℤ, H₀ ≤ |(h : ℝ)| →
          ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|))) := by
  constructor
  · rintro ⟨hA, H₀, hH1, htail⟩
    refine ⟨hA, (H₀ : ℝ), by exact_mod_cast hH1, fun h hh => ?_⟩
    have hnat : |(h : ℝ)| = (h.natAbs : ℝ) := by
      rw [← Int.cast_abs, Int.abs_eq_natAbs, Int.cast_natCast]
    have hge : H₀ ≤ h.natAbs := by
      rw [hnat] at hh; exact Nat.cast_le.mp hh
    have hne : h ≠ 0 := by
      intro rfl; simp at hge; omega
    calc
      ‖Phase94Fourier.fourierCoeff μ h‖
          ≤ fourierTail μ (h.natAbs : ℝ) :=
        (fourierTail_bounds_and_le_iff μ (h.natAbs : ℝ)).2.2.1 h hne (by rw [hnat])
      _ ≤ Real.exp (-A * Real.sqrt (Real.log (h.natAbs : ℝ))) := htail h.natAbs hge
      _ = Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)) := by rw [hnat]
  · rintro ⟨hA, H₀, _, hdecay⟩
    let N₀ : ℕ := max 1 ⌈H₀⌉₊
    refine ⟨hA, N₀, le_max_left 1 _, fun H hH => ?_⟩
    have hH_pos : (0 : ℝ) < (H : ℝ) := by
      have : 1 ≤ H := (le_max_left 1 ⌈H₀⌉₊).trans hH
      exact_mod_cast (show 0 < H by omega)
    refine ((fourierTail_bounds_and_le_iff μ (H : ℝ)).2.2.2 _ (Real.exp_pos _).le).mpr ?_
    intro h _ hh
    have hH₀_le_H : H₀ ≤ (H : ℝ) :=
      (Nat.le_ceil H₀).trans
        (by exact_mod_cast ((le_max_right 1 ⌈H₀⌉₊).trans hH : ⌈H₀⌉₊ ≤ H))
    have hlog : Real.log (H : ℝ) ≤ Real.log |(h : ℝ)| := Real.log_le_log hH_pos hh
    refine (hdecay h (hH₀_le_H.trans hh)).trans (Real.exp_le_exp.mpr ?_)
    have hm := mul_le_mul_of_nonneg_left (Real.sqrt_le_sqrt hlog) hA.le
    linarith

/-- **Printed consecutive-bases two-sided law under universal subexponential tail decay**
(`GF-663`, `GF-674`, `GF-712`), including eventual finiteness `R ≠ ⊤`, real-valued log-rate
`log R / N → I(ε)`, first-bad-base `log F / N → I(ε)`, and bit-rate `bitLen R / N → a(ε)`. -/
theorem baseRange_printed_consecutive_bases_law (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (hsubexp : PrintedSubexpTailDecay μ) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1, ∀ k : PrintedRangeKind,
          Tendsto (scaledLogRange (fun N => printedBaseRange k x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          (∀ᶠ N : ℕ in atTop, printedBaseRange k x N ε ≠ ⊤ ∧
            2 ≤ (printedBaseRange k x N ε).toNat) ∧
          Tendsto (fun N : ℕ => Real.log ((printedBaseRange k x N ε).toNat : ℝ) / (N : ℝ))
            atTop (𝓝 (bernoulliRateI ε)) ∧
          Tendsto (scaledLogRange (fun N => printedFirstBadBase k x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (fun N : ℕ => (bitLen (printedBaseRange k x N ε).toNat : ℝ) / (N : ℝ))
            atTop (𝓝 (binaryRateA ε)) := by
  have hpt := (printedSubexpTailDecay_iff_pointwise μ).mp hsubexp
  obtain ⟨Ω, hmeas, hprob, hspec⟩ :=
    ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond μ hpt
  refine ⟨Ω, hmeas, hprob, fun x hx => ?_⟩
  obtain ⟨han, hrates⟩ := hspec x hx
  refine ⟨han, fun ε hε k => ?_⟩
  obtain ⟨hP, hB, hPs, hBs⟩ := hrates ε hε
  have hk : Tendsto (scaledLogRange (fun N => printedBaseRange k x N ε))
      atTop (𝓝 (bernoulliRateI ε : EReal)) := by
    cases k with
    | P => exact hP
    | B => exact hB
    | P_star => exact hPs
    | B_star => exact hBs
  have hI_pos : 0 < bernoulliRateI ε := bernoulliRateI_pos hε.1 hε.2
  obtain ⟨hge2, hadd1, _, hbit, _⟩ := positive_logRate_offByOne_and_bitRate_conversions hI_pos hk
  obtain ⟨_, hreal⟩ := (tendsto_scaledLogRange_coe_iff _ _).mp hk
  have hF : Tendsto (scaledLogRange (fun N => printedFirstBadBase k x N ε))
      atTop (𝓝 (bernoulliRateI ε : EReal)) := by
    have hfun : (fun N => printedBaseRange k x N ε + 1) =
        (fun N => printedFirstBadBase k x N ε) := by
      funext N
      exact ((printedBaseRange_correspondence x N ε).2.2 k).2.2.2.2.2.1
    rwa [hfun] at hadd1
  exact ⟨hk, hge2, hreal, hF, hbit⟩

/-- **Printed consecutive-bases zero-hypothesis Lebesgue corollary on `[0, 1)`**
(`GF-663`, `GF-712`). -/
theorem baseRange_printed_lebesgue_consecutive_bases_law :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ (volume.restrict (Set.Ico (0 : ℝ) 1)) Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1, ∀ k : PrintedRangeKind,
          Tendsto (scaledLogRange (fun N => printedBaseRange k x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          (∀ᶠ N : ℕ in atTop, printedBaseRange k x N ε ≠ ⊤ ∧
            2 ≤ (printedBaseRange k x N ε).toNat) ∧
          Tendsto (fun N : ℕ => Real.log ((printedBaseRange k x N ε).toNat : ℝ) / (N : ℝ))
            atTop (𝓝 (bernoulliRateI ε)) ∧
          Tendsto (scaledLogRange (fun N => printedFirstBadBase k x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (fun N : ℕ => (bitLen (printedBaseRange k x N ε).toNat : ℝ) / (N : ℝ))
            atTop (𝓝 (binaryRateA ε)) := by
  have := isProbabilityMeasure_volume_Ico
  refine baseRange_printed_consecutive_bases_law _ fun A _ => ⟨1, le_rfl, fun H _ => ?_⟩
  rw [fourierTail_lebesgue_unitInterval_eq_zero]
  exact (Real.exp_pos _).le

/-- **Printed consecutive-bases one-constant positive lower-rate corollary** (`GF-663`, `GF-674`):
under `PrintedFixedConstTailDecay μ A` at one fixed `A > 0`, on a single full-measure Borel set `Ω`
every `x ∈ Ω` is `AbsoluteNormal` and simultaneously has strictly positive lower exponential rate
`0 < liminf (log R_x(N, ε) / N)` across all `ε ∈ (0, 1)` and all `R ∈ {B, B_⋆, P, P_⋆}`. -/
theorem baseRange_printed_fixed_const_positive_lower_rate (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {A : ℝ} (hdecay : PrintedFixedConstTailDecay μ A) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1, ∀ k : PrintedRangeKind,
          (0 : EReal) <
            Filter.liminf (scaledLogRange (fun N => printedBaseRange k x N ε)) atTop := by
  obtain ⟨hA, H₀, hH₀, hpt⟩ := (printedFixedConstTailDecay_iff_pointwise μ A).mp hdecay
  obtain ⟨Ω, hmeas, hprob, hspec⟩ := ae_fixed_const_subexp_positive_lower_rate μ hA hH₀ hpt
  refine ⟨Ω, hmeas, hprob, fun x hx => ?_⟩
  obtain ⟨han, hrates⟩ := hspec x hx
  refine ⟨han, fun ε hε k => ?_⟩
  obtain ⟨hP, hB, hPs, hBs⟩ := hrates ε hε
  cases k with
  | P => exact hP
  | B => exact hB
  | P_star => exact hPs
  | B_star => exact hBs

/-- **Shifted-blocks start-index (`s ≤ r`) bridge and `r = s - 1` necessity control** (`GF-663`,
`GF-674`):
1. When `s ≤ r` and `K < b`, every nonzero coefficient row in `freqBox m K` has shifted frequency
   `|ξ| ≥ b^s`, and `Phase94Fourier.measure_blockExcessEvent_le` gives the printed Markov bound
   `μ(blockExcessEvent) ≤ e^(-ρ m) + C^m * T_μ(b^s)`.
2. Conversely, at `r = s - 1` (`1 ≤ s`, `1 ≤ K`, `2 ≤ b`, `1 ≤ m`), there exists a nonzero row in
   `freqBox m K` whose shifted frequency has `0 < |ξ| = b^(s - 1) < b^s`, violating the `b^s`
   frequency floor. -/
theorem shifted_blocks_start_index_bridge_and_necessity :
    (∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {b K s r m : ℕ} {s_arc ℓ_arc q t ρ C : ℝ}
        {c : ℤ → ℂ},
      K < b → s ≤ r →
      (∀ y : ℝ, (trigPoly K c y).im = 0) →
      (∀ y : ℝ, 0 ≤ (trigPoly K c y).re) →
      0 ≤ t →
      (∀ y ∈ Set.Ico (0 : ℝ) 1,
        Real.exp (t * ((if inCircularArc s_arc ℓ_arc y then (1 : ℝ) else 0) - q)) ≤
          (trigPoly K c y).re) →
      (c 0).re ≤ Real.exp (-ρ) →
      trigL1Norm K c ≤ C →
      (μ (blockExcessEvent b s_arc ℓ_arc r m q)).toReal ≤
        Real.exp (-ρ * (m : ℝ)) + C ^ m * fourierTail μ ((b : ℝ) ^ s)) ∧
    (∀ {s K b m : ℕ}, 1 ≤ s → 1 ≤ K → 2 ≤ b → 1 ≤ m →
      ∃ h ∈ freqBox m K, h ≠ 0 ∧
        |shiftedRadixFreq (s - 1) m b h| = (b : ℤ) ^ (s - 1) ∧
        |shiftedRadixFreq (s - 1) m b h| < (b : ℤ) ^ s) := by
  refine ⟨?_, ?_⟩
  · intro μ _ b K s r m s_arc ℓ_arc q t ρ C c hKb hsr hreal hnn ht hmaj hc0 hC
    obtain ⟨h0, _, hle, _⟩ := fourierTail_bounds_and_le_iff μ ((b : ℝ) ^ s)
    refine (measure_blockExcessEvent_le μ hKb hsr hreal hnn ht hmaj hc0 hC h0 ?_).1
    intro h hne hge
    have hgeR : (b : ℝ) ^ s ≤ |(h : ℝ)| := by
      have : (((b : ℤ) ^ s : ℤ) : ℝ) ≤ (|h| : ℝ) := by exact_mod_cast hge
      simpa using this
    exact hle h hne hgeR
  · intro s K b m hs hK hb hm
    let i0 : Fin m := ⟨0, hm⟩
    let h : Fin m → ℤ := fun i => if i = i0 then 1 else 0
    have hmem : h ∈ freqBox m K := by
      rw [mem_freqBox_iff]; intro i; dsimp [h]; split_ifs
      · rw [abs_one]; exact_mod_cast hK
      · simp
    have hne : h ≠ 0 := by intro e; have := congrFun e i0; simp [h] at this
    have hval : shiftedRadixFreq (s - 1) m b h = (b : ℤ) ^ (s - 1) := by
      unfold shiftedRadixFreq
      rw [Finset.sum_eq_single i0]
      · simp [h, i0]
      · intro i _ hi; simp [h, hi]
      · intro hnot; exact (hnot (mem_univ i0)).elim
    have hb_pos : (0 : ℤ) < (b : ℤ) := by exact_mod_cast (show 0 < b by omega)
    have habs : |shiftedRadixFreq (s - 1) m b h| = (b : ℤ) ^ (s - 1) := by
      rw [hval, abs_of_pos (pow_pos hb_pos _)]
    have hlt : (b : ℤ) ^ (s - 1) < (b : ℤ) ^ s := by
      have hpos : (0 : ℤ) < (b : ℤ) ^ (s - 1) := pow_pos hb_pos _
      have hb2 : (2 : ℤ) ≤ (b : ℤ) := by exact_mod_cast hb
      conv_rhs => rw [show s = (s - 1) + 1 by omega, pow_succ]
      nlinarith
    exact ⟨h, hmem, hne, habs, habs ▸ hlt⟩

/-- **Quartic Pinsker improvement for Bernoulli relative entropy**:
`2 * ε^2 + (4 / 9) * ε^4 ≤ bernoulliKL (p + ε) p` whenever `0 < ε`, `0 < p`, and `p + ε < 1`. -/
theorem bernoulliKL_ge_quadratic_add_quartic {p ε : ℝ}
    (hp : 0 < p) (hε : 0 < ε) (hpε : p + ε < 1) :
    2 * ε ^ 2 + (4 / 9) * ε ^ 4 ≤ bernoulliKL (p + ε) p := by
  have hpq : p < p + ε := by linarith
  have hkl : bernoulliKL (p + ε) p = Phase97Depth.kl (p + ε) p := rfl
  rw [hkl, Phase97Depth.kl_integral hp hpq hpε]
  let a : ℝ := 2 * p - 1
  let g : ℝ → ℝ := fun t => 4 * ε ^ 2 * (1 - t) * (1 + (a + 2 * ε * t) ^ 2)
  let G : ℝ → ℝ := fun t =>
    (4 * ε ^ 2 * (1 + a ^ 2)) * t +
    (2 * ε ^ 2 * (4 * a * ε - 1 - a ^ 2)) * (t * t) +
    ((4 / 3) * ε ^ 2 * (4 * ε ^ 2 - 4 * a * ε)) * (t * (t * t)) -
    (4 * ε ^ 4) * (t * (t * (t * t)))
  have hderiv : ∀ t ∈ Set.uIcc (0 : ℝ) 1, HasDerivAt G (g t) t := by
    intro t _
    have ht1 : HasDerivAt (fun x : ℝ => x) 1 t := hasDerivAt_id' t
    have ht2 : HasDerivAt (fun x : ℝ => x * x) (1 * t + t * 1) t := ht1.mul ht1
    have ht3 : HasDerivAt (fun x : ℝ => x * (x * x)) (1 * (t * t) + t * (1 * t + t * 1)) t :=
      ht1.mul ht2
    have ht4 : HasDerivAt (fun x : ℝ => x * (x * (x * x)))
        (1 * (t * (t * t)) + t * (1 * (t * t) + t * (1 * t + t * 1))) t := ht1.mul ht3
    have hsum := (((ht1.const_mul (4 * ε ^ 2 * (1 + a ^ 2))).add
      (ht2.const_mul (2 * ε ^ 2 * (4 * a * ε - 1 - a ^ 2)))).add
      (ht3.const_mul ((4 / 3) * ε ^ 2 * (4 * ε ^ 2 - 4 * a * ε)))).sub
      (ht4.const_mul (4 * ε ^ 4))
    convert hsum using 1
    dsimp [g]; ring
  have hg_cont : Continuous g := by
    dsimp [g]; fun_prop
  have hg_int : IntervalIntegrable g volume 0 1 := hg_cont.intervalIntegrable 0 1
  have hint_g : (∫ t in (0 : ℝ)..1, g t) =
      2 * ε ^ 2 + (4 / 9) * ε ^ 4 + 2 * ε ^ 2 * (a + (2 / 3) * ε) ^ 2 := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hg_int]
    dsimp [G]; ring
  have hmono : (∫ t in (0 : ℝ)..1, g t) ≤
      ∫ t in (0 : ℝ)..1, Phase97Depth.kernel p (p + ε) t := by
    refine intervalIntegral.integral_mono_on zero_le_one hg_int
      (Phase97Depth.kernel_integrable hp hpq hpε) fun t ht => ?_
    have hz := Phase97Depth.segment_mem hp hpq hpε ht
    set z := Phase97Depth.segment p (p + ε) t
    have hden_pos : 0 < z * (1 - z) := mul_pos hz.1 (sub_pos.mpr hz.2)
    have hz_lin : 2 * z - 1 = a + 2 * ε * t := by
      dsimp [z, a]; unfold Phase97Depth.segment; ring
    have hident : 1 - 4 * (1 + (a + 2 * ε * t) ^ 2) * (z * (1 - z)) = (2 * z - 1) ^ 4 := by
      rw [← hz_lin]; ring
    have h4_le : 4 * (1 + (a + 2 * ε * t) ^ 2) * (z * (1 - z)) ≤ 1 := by
      have : 0 ≤ (2 * z - 1) ^ 4 := by positivity
      linarith
    have hdiv : 4 * (1 + (a + 2 * ε * t) ^ 2) ≤ 1 / (z * (1 - z)) :=
      (le_div_iff₀ hden_pos).mpr h4_le
    unfold Phase97Depth.kernel
    change g t ≤ (1 - t) * (p + ε - p) ^ 2 / (z * (1 - z))
    have hrew1 : (1 - t) * (p + ε - p) ^ 2 / (z * (1 - z)) =
        (ε ^ 2 * (1 - t)) * (1 / (z * (1 - z))) := by ring
    have hrew2 : g t = (ε ^ 2 * (1 - t)) * (4 * (1 + (a + 2 * ε * t) ^ 2)) := by
      dsimp [g]; ring
    rw [hrew1, hrew2]
    exact mul_le_mul_of_nonneg_left hdiv (mul_nonneg (sq_nonneg ε) (sub_nonneg.mpr ht.2))
  rw [hint_g] at hmono
  have hsq_nn : 0 ≤ 2 * ε ^ 2 * (a + (2 / 3) * ε) ^ 2 := by positivity
  linarith

/-- **Quartic lower bound, strict Pinsker inequality `2 * ε^2 < I(ε)`, and printed numerical
thresholds** (`GF-663` `I(1 / 16) > 1 / 128 > 1 / 256` and `GF-696`
`1 / 16 < 1 / (2 * log 2) < a(1 / 2)`). -/
theorem bernoulliRateI_quartic_and_printed_thresholds :
    (∀ ε ∈ Set.Ioo (0 : ℝ) 1,
      2 * ε ^ 2 + (4 / 9) * ε ^ 4 ≤ bernoulliRateI ε ∧
      2 * ε ^ 2 < bernoulliRateI ε) ∧
    ((1 / 256 : ℝ) < 1 / 128 ∧ (1 / 128 : ℝ) < bernoulliRateI (1 / 16)) ∧
    ((1 / 16 : ℝ) < 1 / (2 * Real.log 2) ∧ 1 / (2 * Real.log 2) < binaryRateA (1 / 2)) := by
  have hquartic : ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
      2 * ε ^ 2 + (4 / 9) * ε ^ 4 ≤ bernoulliRateI ε := by
    intro ε ⟨hε0, hε1⟩
    unfold bernoulliRateI
    refine le_csInf ⟨bernoulliKL ((1 - ε) / 2 + ε) ((1 - ε) / 2),
      (1 - ε) / 2, by linarith, by linarith, rfl⟩ ?_
    rintro _ ⟨p, hp0, hp1, rfl⟩
    exact bernoulliKL_ge_quadratic_add_quartic hp0 hε0 (by linarith)
  refine ⟨fun ε hε => ⟨hquartic ε hε, ?_⟩, ?_, ?_⟩
  · have hq := hquartic ε hε
    have h4 : 0 < (4 / 9) * ε ^ 4 := by
      have := hε.1; positivity
    linarith
  · refine ⟨by norm_num, ?_⟩
    have h16 := hquartic (1 / 16 : ℝ) ⟨by norm_num, by norm_num⟩
    linarith [show (0 : ℝ) < (4 / 9) * (1 / 16 : ℝ) ^ 4 by norm_num]
  · have hlog2_pos : 0 < Real.log 2 := Real.log_pos one_lt_two
    have hlog2_le1 : Real.log 2 ≤ 1 :=
      (Real.log_le_sub_one_of_pos two_pos).trans (by norm_num)
    refine ⟨?_, ?_⟩
    · rw [one_div_lt_one_div (by norm_num) (by positivity)]
      linarith
    · unfold binaryRateA
      have hhalf := hquartic (1 / 2 : ℝ) ⟨by norm_num, by norm_num⟩
      have hgt : (1 / 2 : ℝ) < bernoulliRateI (1 / 2) := by linarith
      have hrew : (1 : ℝ) / (2 * Real.log 2) = (1 / 2 : ℝ) / Real.log 2 := by ring
      rw [hrew]
      exact div_lt_div_of_pos_right hgt hlog2_pos

/-! ## 2. E2.1 — Countable Predetermined-List Simultaneous Passage (`GF-684`) -/

/-- 1-based admissibility of a predetermined base list (`trialIndex` inspects `j ≥ 1`). -/
def IsAdmissibleBaseList (L : ℕ → ℕ) : Prop :=
  (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) ∧
  (∀ j : ℕ, 1 ≤ j → 2 ≤ L j)

theorem isAdmissibleBaseList_of_injective {L : ℕ → ℕ}
    (hinj : Function.Injective L) (hL2 : ∀ j : ℕ, 2 ≤ L j) :
    IsAdmissibleBaseList L :=
  ⟨fun _ _ _ _ h => hinj h, fun j _ => hL2 j⟩

/-- **Master countable predetermined-list simultaneous trial-index law (`GF-684`)**:
For any Borel probability measure `μ` with universal subexponential Fourier decay and any countable
family `L : ℕ → ℕ → ℕ` of 1-based admissible predetermined base lists, there exists **one**
measurable full-measure set `Ω` (`μ Ω = 1`) on which `AbsoluteNormal x` holds and simultaneously
for **all** `m : ℕ`, **all** `ε ∈ (0, 1)`, and **all** four scans `scan : Phase97Depth.Scan`,
`scanTrialIndex scan (L m) x N ε` is eventually finite (`≥ 2`) and
`log (scanTrialIndex scan (L m) x N ε) / N → I(ε)`. -/
theorem ae_subexponential_countable_admissible_lists_twoSided_law (μ : Measure ℝ)
    [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    (L : ℕ → ℕ → ℕ)
    (hL : ∀ m : ℕ, IsAdmissibleBaseList (L m)) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ (m : ℕ), ∀ ε ∈ Set.Ioo (0 : ℝ) 1, ∀ (scan : Phase97Depth.Scan),
          Tendsto (scaledLogRange (fun N => scanTrialIndex scan (L m) x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          (∀ᶠ N : ℕ in atTop, scanTrialIndex scan (L m) x N ε ≠ ⊤ ∧
            2 ≤ (scanTrialIndex scan (L m) x N ε).toNat) ∧
          Tendsto (fun N : ℕ => Real.log ((scanTrialIndex scan (L m) x N ε).toNat : ℝ) / (N : ℝ))
            atTop (𝓝 (bernoulliRateI ε)) := by
  classical
  have hex : ∀ m : ℕ, ∃ Ω_m : Set ℝ, MeasurableSet Ω_m ∧ μ Ω_m = 1 ∧
      ∀ x ∈ Ω_m,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          Tendsto (scaledLogRange (fun N => persistentExtremeTrialIndex (L m) x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => extremeTrialIndex (L m) x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => persistentStarTrialIndex (L m) x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => starTrialIndex (L m) x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) := fun m =>
    ae_subexponential_orderFree_twoSided_trialIndex_law_uncond μ hsubexp (L m) (hL m).1 (hL m).2
  let Ωf : ℕ → Set ℝ := fun m => Classical.choose (hex m)
  have hΩf : ∀ m : ℕ, MeasurableSet (Ωf m) ∧ μ (Ωf m) = 1 := fun m =>
    ⟨(Classical.choose_spec (hex m)).1, (Classical.choose_spec (hex m)).2.1⟩
  have hae_all : ∀ᵐ x ∂μ, ∀ m : ℕ, x ∈ Ωf m :=
    MeasureTheory.ae_all_iff.mpr fun m =>
      mem_ae_iff.mpr ((prob_compl_eq_zero_iff (hΩf m).1).mpr (hΩf m).2)
  let Ω : Set ℝ := ⋂ m : ℕ, Ωf m
  have hΩ_meas : MeasurableSet Ω := MeasurableSet.iInter fun m => (hΩf m).1
  have hΩ_eq : Ω = {x : ℝ | ∀ m : ℕ, x ∈ Ωf m} := by
    ext x; simp [Ω]
  have hΩ_null : μ Ωᶜ = 0 := by
    rw [hΩ_eq]
    exact mem_ae_iff.mp hae_all
  have hΩ_prob : μ Ω = 1 := (prob_compl_eq_zero_iff hΩ_meas).mp hΩ_null
  refine ⟨Ω, hΩ_meas, hΩ_prob, fun x hx => ?_⟩
  have hx_mem : ∀ m : ℕ, x ∈ Ωf m := Set.mem_iInter.mp hx
  have han : AbsoluteNormal x := ((Classical.choose_spec (hex 0)).2.2 x (hx_mem 0)).1
  refine ⟨han, fun m ε hε scan => ?_⟩
  obtain ⟨hPE, hE, hPS, hS⟩ := ((Classical.choose_spec (hex m)).2.2 x (hx_mem m)).2 ε hε
  have ht : Tendsto (scaledLogRange (fun N => scanTrialIndex scan (L m) x N ε))
      atTop (𝓝 (bernoulliRateI ε : EReal)) := by
    cases scan with
    | PE => exact hPE
    | E => exact hE
    | PS => exact hPS
    | S => exact hS
  have hI_pos : 0 < bernoulliRateI ε := bernoulliRateI_pos hε.1 hε.2
  obtain ⟨hge2, _, _, _, _⟩ := positive_logRate_offByOne_and_bitRate_conversions hI_pos ht
  obtain ⟨_, hreal⟩ := (tendsto_scaledLogRange_coe_iff _ _).mp ht
  exact ⟨ht, hge2, hreal⟩

/-- **Countable injective base-list simultaneous law under subexponential Fourier decay (`GF-684`)**
with `∀ m, Function.Injective (L m) ∧ ∀ j, 2 ≤ L m j`. -/
theorem ae_subexponential_countable_injective_lists_twoSided_law (μ : Measure ℝ)
    [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    (L : ℕ → ℕ → ℕ)
    (hL : ∀ m : ℕ, Function.Injective (L m) ∧ ∀ j : ℕ, 2 ≤ L m j) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ (m : ℕ), ∀ ε ∈ Set.Ioo (0 : ℝ) 1, ∀ (scan : Phase97Depth.Scan),
          Tendsto (scaledLogRange (fun N => scanTrialIndex scan (L m) x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          (∀ᶠ N : ℕ in atTop, scanTrialIndex scan (L m) x N ε ≠ ⊤ ∧
            2 ≤ (scanTrialIndex scan (L m) x N ε).toNat) ∧
          Tendsto (fun N : ℕ => Real.log ((scanTrialIndex scan (L m) x N ε).toNat : ℝ) / (N : ℝ))
            atTop (𝓝 (bernoulliRateI ε)) :=
  ae_subexponential_countable_admissible_lists_twoSided_law μ hsubexp L
    (fun m => isAdmissibleBaseList_of_injective (hL m).1 (hL m).2)

/-- **Countable injective base-list simultaneous law under polynomial Fourier decay (`GF-684`)**. -/
theorem ae_polyDecay_countable_injective_lists_twoSided_law (μ : Measure ℝ)
    [IsProbabilityMeasure μ]
    (hpoly : ∃ C σ : ℝ, 0 < σ ∧
      ∀ h : ℤ, h ≠ 0 → ‖Phase94Fourier.fourierCoeff μ h‖ ≤ C * |(h : ℝ)| ^ (-σ))
    (L : ℕ → ℕ → ℕ)
    (hL : ∀ m : ℕ, Function.Injective (L m) ∧ ∀ j : ℕ, 2 ≤ L m j) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ (m : ℕ), ∀ ε ∈ Set.Ioo (0 : ℝ) 1, ∀ (scan : Phase97Depth.Scan),
          Tendsto (scaledLogRange (fun N => scanTrialIndex scan (L m) x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          (∀ᶠ N : ℕ in atTop, scanTrialIndex scan (L m) x N ε ≠ ⊤ ∧
            2 ≤ (scanTrialIndex scan (L m) x N ε).toNat) ∧
          Tendsto (fun N : ℕ => Real.log ((scanTrialIndex scan (L m) x N ε).toNat : ℝ) / (N : ℝ))
            atTop (𝓝 (bernoulliRateI ε)) :=
  ae_subexponential_countable_injective_lists_twoSided_law μ
    (subexponential_fourier_of_poly_decay hpoly) L hL

/-- **Zero-hypothesis Lebesgue countable injective base-list simultaneous law on `[0, 1)` (`GF-684`)**. -/
theorem ae_lebesgue_countable_injective_lists_twoSided_law (L : ℕ → ℕ → ℕ)
    (hL : ∀ m : ℕ, Function.Injective (L m) ∧ ∀ j : ℕ, 2 ≤ L m j) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ (volume.restrict (Set.Ico (0 : ℝ) 1)) Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ (m : ℕ), ∀ ε ∈ Set.Ioo (0 : ℝ) 1, ∀ (scan : Phase97Depth.Scan),
          Tendsto (scaledLogRange (fun N => scanTrialIndex scan (L m) x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          (∀ᶠ N : ℕ in atTop, scanTrialIndex scan (L m) x N ε ≠ ⊤ ∧
            2 ≤ (scanTrialIndex scan (L m) x N ε).toNat) ∧
          Tendsto (fun N : ℕ => Real.log ((scanTrialIndex scan (L m) x N ε).toNat : ℝ) / (N : ℝ))
            atTop (𝓝 (bernoulliRateI ε)) :=
  have := isProbabilityMeasure_volume_Ico
  ae_polyDecay_countable_injective_lists_twoSided_law _
    ⟨0, 1, one_pos, fun h hh => by
      rw [lebesgue_unitInterval_fourier_zero.2 h hh, norm_zero, zero_mul]⟩ L hL

/-! ## 3. E2.2 — Concrete Supported `DescriptionMachine` Instantiation (`GF-694`) -/

/-- Explicit concrete partial description machine `concreteLiteralMachine` (`GF-694`):
- **Valid program encoding:** `false :: true :: b1 :: rest` (`false` selects the literal-copy
  branch; `true :: b1 :: rest` is the canonical MSB-first binary word of an integer base `b ≥ 2`).
- **Step cost:** `bitLen N + payload.length + 3` (`= bitLen N + bitLen b + 3`), charging auxiliary
  horizon read `bitLen N`, output base write `bitLen b`, and 3 dispatch/delimiter steps.
- **Invalid programs:** `[]`, `true :: _`, `[false]`, `false :: false :: _`, and `[false, true]`
  (base `1`) all evaluate to `none`.

**Scope boundary:** Because `concreteLiteralMachine` has only a literal-copy branch and no general
program-interpreter branch, its unrestricted cost equals `bitLen F + 1` at `firstBadBase = F`.
Inhabiting `DescriptionMachine` with `concreteLiteralMachine` proves non-vacuity of the abstract
interface; it does **not** establish optimal universal Turing machine (UTM) invariance or
computable `O_x(1)` compression. -/
def concreteLiteralMachine : DescriptionMachine where
  run := fun N p =>
    match p with
    | false :: (true :: b1 :: rest) =>
        let payload := true :: b1 :: rest
        some ⟨bitsToNat payload, bitLen N + payload.length + 3⟩
    | _ => none

/-- Explicit rejection (`none`) of all malformed, unassigned-opcode, non-canonical, or base-`< 2`
programs on `concreteLiteralMachine`. -/
theorem concreteLiteralMachine_invalid_programs (N : ℕ) :
    concreteLiteralMachine.run N [] = none ∧
    (∀ rest : Program, concreteLiteralMachine.run N (true :: rest) = none) ∧
    concreteLiteralMachine.run N [false] = none ∧
    (∀ rest : Program, concreteLiteralMachine.run N (false :: false :: rest) = none) ∧
    concreteLiteralMachine.run N [false, true] = none :=
  ⟨rfl, fun _ => rfl, rfl, fun _ => rfl, rfl⟩

/-- Exact halting specification of `concreteLiteralMachine`: `run N p = some r` iff `2 ≤ r.base`,
`p = false :: natToBits r.base`, and `r.steps = bitLen N + bitLen r.base + 3`. -/
theorem concreteLiteralMachine_run_eq_some_iff (N : ℕ) (p : Program) (r : MachineRun) :
    concreteLiteralMachine.run N p = some r ↔
      2 ≤ r.base ∧ p = false :: natToBits r.base ∧ r.steps = bitLen N + bitLen r.base + 3 := by
  constructor
  · intro hrun
    unfold concreteLiteralMachine at hrun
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
              have hlo := (two_pow_le_bitsToNat_true_cons (b1 :: rest)).1
              have h2 : 2 ≤ bitsToNat (true :: b1 :: rest) := by
                have : 2 ≤ 2 ^ (b1 :: rest).length := by
                  rw [List.length_cons, pow_succ]
                  have : 1 ≤ 2 ^ rest.length := Nat.pow_pos (by decide)
                  omega
                omega
              have hnat : natToBits (bitsToNat (true :: b1 :: rest)) = true :: b1 :: rest :=
                natToBits_bitsToNat_true_cons (b1 :: rest)
              have hbl : bitLen (bitsToNat (true :: b1 :: rest)) = (true :: b1 :: rest).length := by
                unfold bitLen; rw [hnat]
              exact ⟨h2, by rw [hnat], by rw [hbl]⟩
      · simp at hrun
  · rintro ⟨hb2, rfl, hsteps⟩
    obtain ⟨tl, htl⟩ := natToBits_eq_true_cons (show 0 < r.base by omega)
    cases tl with
    | nil =>
      have hval := bitsToNat_natToBits r.base
      rw [htl] at hval; simp [bitsToNat] at hval; omega
    | cons b1 rest =>
      unfold concreteLiteralMachine
      rw [htl]
      dsimp only
      have hval : bitsToNat (true :: b1 :: rest) = r.base := by
        rw [← htl, bitsToNat_natToBits]
      have hbl : (true :: b1 :: rest).length = bitLen r.base := by
        unfold bitLen; rw [htl]
      rw [hval, hbl, ← hsteps]

theorem concreteLiteralMachine_chargesOutputBits :
    ChargesOutputBits concreteLiteralMachine := by
  intro N p r hrun _
  obtain ⟨_, _, hsteps⟩ := (concreteLiteralMachine_run_eq_some_iff N p r).mp hrun
  omega

/-- Concrete `LiteralBranch` witness for `concreteLiteralMachine` (`c_lit = 1`,
`stepBound N b = bitLen N + bitLen b + 3`). -/
def concreteLiteralBranch : LiteralBranch concreteLiteralMachine where
  c_lit := 1
  stepBound := fun N b => bitLen N + bitLen b + 3
  encodeBase := fun b => false :: natToBits b
  encodeBase_len := fun b _ => by simp [bitLen]
  run_spec := by
    intro N b _ hb2
    refine ⟨bitLen N + bitLen b + 3, le_rfl, ?_⟩
    exact (concreteLiteralMachine_run_eq_some_iff N (false :: natToBits b)
      ⟨b, bitLen N + bitLen b + 3⟩).mpr ⟨hb2, rfl, rfl⟩

theorem concreteLiteralMachine_plainEval_iff (N b : ℕ) (p : Program) :
    concreteLiteralMachine.plainEval N p = some b ↔
      2 ≤ b ∧ p = false :: natToBits b := by
  unfold DescriptionMachine.plainEval
  constructor
  · intro hev
    cases hrun : concreteLiteralMachine.run N p with
    | none => rw [hrun] at hev; simp at hev
    | some r =>
      rw [hrun] at hev; dsimp only at hev
      split_ifs at hev with hr2
      simp only [Option.some.injEq] at hev
      subst hev
      obtain ⟨_, hp, _⟩ := (concreteLiteralMachine_run_eq_some_iff N p r).mp hrun
      exact ⟨hr2, hp⟩
  · rintro ⟨hb2, rfl⟩
    have hrun : concreteLiteralMachine.run N (false :: natToBits b) =
        some ⟨b, bitLen N + bitLen b + 3⟩ :=
      (concreteLiteralMachine_run_eq_some_iff N (false :: natToBits b)
        ⟨b, bitLen N + bitLen b + 3⟩).mpr ⟨hb2, rfl, rfl⟩
    rw [hrun]; dsimp only; rw [ite_eq_left hb2]

/-- **Forward and exact inverse literal cost bounds on `concreteLiteralMachine`**:
1. Forward: whenever `2 ≤ b` and `Fails b`, `plainDescCost ≤ bitLen b + 1` (and
   `timedDescCost ≤ bitLen b + 1` whenever `bitLen N + bitLen b + 3 ≤ t N`);
2. Inverse: every `b` contributing to `plainDescCost` satisfies `(bitLen b + 1 : ℕ∞) ≤ cost` when
   minimal; in particular, for any discrepancy predicate `2 ≤ b ∧ ε < D N b`,
   `plainDescCost concreteLiteralMachine` equals `⊤` when `firstBadBase D N ε = ⊤` and equals
   `bitLen F + 1` when `firstBadBase D N ε = (F : ℕ∞)`. -/
theorem concreteLiteralMachine_forward_and_inverse_cost :
    (∀ (Fails : ℕ → Prop) (t : ℕ → ℕ) {N b : ℕ},
      1 ≤ N → 2 ≤ b → Fails b →
        plainDescCost concreteLiteralMachine Fails N ≤ ((bitLen b + 1 : ℕ) : ℕ∞) ∧
        (bitLen N + bitLen b + 3 ≤ t N →
          timedDescCost concreteLiteralMachine t Fails N ≤ ((bitLen b + 1 : ℕ) : ℕ∞))) ∧
    (∀ (Fails : ℕ → Prop) (N b₀ : ℕ),
      (∀ b : ℕ, 2 ≤ b → Fails b → b₀ ≤ b) →
      ((bitLen b₀ + 1 : ℕ) : ℕ∞) ≤ plainDescCost concreteLiteralMachine Fails N) ∧
    (∀ (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ),
      1 ≤ N →
      plainDescCost concreteLiteralMachine (fun b => 2 ≤ b ∧ ε < D N b) N =
        if firstBadBase D N ε = ⊤ then ⊤
        else ((bitLen (firstBadBase D N ε).toNat + 1 : ℕ) : ℕ∞)) := by
  have hbitLen_mono : ∀ {a b : ℕ}, 1 ≤ a → a ≤ b → bitLen a ≤ bitLen b := by
    intro a b ha hab
    obtain ⟨_, hlo_a, _, _⟩ := bitLen_spec_and_log2 (show 0 < a by omega)
    obtain ⟨_, _, hhi_b, _⟩ := bitLen_spec_and_log2 (show 0 < b by omega)
    by_contra! hlt
    have h1 : bitLen b ≤ bitLen a - 1 := by omega
    have hpow := Nat.pow_le_pow_right (by decide : 0 < 2) h1
    have := hhi_b.trans_le (hpow.trans (hlo_a.trans hab))
    omega
  refine ⟨?_, ?_, ?_⟩
  · intro Fails t N b hN hb2 hfail
    have hs := literal_winner_cost_sandwich concreteLiteralBranch hN hb2 hfail
    exact ⟨hs.1, fun ht => (hs.2.2 t ht).2.1⟩
  · intro Fails N b₀ hmin
    unfold plainDescCost
    refine le_sInf ?_
    rintro _ ⟨p, b, hev, hfail, rfl⟩
    obtain ⟨hb2, rfl⟩ := (concreteLiteralMachine_plainEval_iff N b p).mp hev
    have hb₀_le : b₀ ≤ b := hmin b hb2 hfail
    by_cases hb₀_pos : 1 ≤ b₀
    · have hbl := hbitLen_mono hb₀_pos hb₀_le
      have hlen : (false :: natToBits b).length = bitLen b + 1 := by simp [bitLen]
      rw [hlen]
      exact_mod_cast Nat.add_le_add_right hbl 1
    · have hb₀_eq : b₀ = 0 := by omega
      subst hb₀_eq
      have hlen : bitLen 0 + 1 ≤ (false :: natToBits b).length := by simp
      exact_mod_cast hlen
  · intro D N ε hN
    classical
    by_cases hex : ∃ b : ℕ, 2 ≤ b ∧ ε < D N b
    · let F := Nat.find hex
      obtain ⟨hF2, hF_bad⟩ := Nat.find_spec hex
      have hfirst : firstBadBase D N ε = (F : ℕ∞) := by
        unfold firstBadBase
        apply le_antisymm
        · exact sInf_le ⟨F, hF2, hF_bad, rfl⟩
        · refine le_sInf ?_
          rintro _ ⟨b, hb2, hbad, rfl⟩
          exact_mod_cast Nat.find_min' hex ⟨hb2, hbad⟩
      rw [hfirst, ite_eq_right (ENat.natCast_ne_top F)]
      have hto : ((F : ℕ∞)).toNat = F := rfl
      rw [hto]
      apply le_antisymm
      · exact (literal_winner_cost_sandwich concreteLiteralBranch hN hF2 ⟨hF2, hF_bad⟩).1
      · unfold plainDescCost
        refine le_sInf ?_
        rintro _ ⟨p, b, hev, ⟨hb2, hbad⟩, rfl⟩
        obtain ⟨_, rfl⟩ := (concreteLiteralMachine_plainEval_iff N b p).mp hev
        have hFb : F ≤ b := Nat.find_min' hex ⟨hb2, hbad⟩
        have hbl := hbitLen_mono (by omega : 1 ≤ F) hFb
        have hlen : (false :: natToBits b).length = bitLen b + 1 := by simp [bitLen]
        rw [hlen]
        exact_mod_cast Nat.add_le_add_right hbl 1
    · push Not at hex
      have hfirst : firstBadBase D N ε = ⊤ := by
        unfold firstBadBase
        have hemp : {B : ℕ∞ | ∃ b : ℕ, 2 ≤ b ∧ ε < D N b ∧ B = (b : ℕ∞)} = ∅ := by
          ext B; simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
          rintro ⟨b, hb2, hbad, _⟩
          exact (not_le_of_gt hbad) (hex b hb2)
        rw [hemp, sInf_empty]
      rw [hfirst, ite_eq_left rfl]
      unfold plainDescCost
      have hemp : {c : ℕ∞ | ∃ (p : Program) (b : ℕ),
          concreteLiteralMachine.plainEval N p = some b ∧ (2 ≤ b ∧ ε < D N b) ∧
            c = (p.length : ℕ∞)} = ∅ := by
        ext c; simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
        rintro ⟨_, b, _, ⟨hb2, hbad⟩, _⟩
        exact (not_le_of_gt hbad) (hex b hb2)
      rw [hemp, sInf_empty]

private lemma bitLen_nat_sq_le {N : ℕ} (hN : 1 ≤ N) :
    ((bitLen N : ℝ)) ≤ 2 * Real.sqrt (N : ℝ) + 1 := by
  have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hpow : (2 : ℝ) ^ Nat.log2 N ≤ (N : ℝ) :=
    by exact_mod_cast (Nat.le_log2 (by omega : N ≠ 0)).mp le_rfl
  have hlog2_pos : 0 < Real.log 2 := Real.log_pos one_lt_two
  have hlog2_ge : (1 / 2 : ℝ) ≤ Real.log 2 := by
    have hhalf : (1 / 2 : ℝ) ≤ Real.exp (-1 / 2 : ℝ) := by
      have := Real.add_one_le_exp (-1 / 2 : ℝ); linarith
    have hexp_half : Real.exp (1 / 2 : ℝ) ≤ 2 := by
      have hm := mul_le_mul_of_nonneg_right hhalf
        (mul_pos two_pos (Real.exp_pos (1 / 2 : ℝ))).le
      have hprod : Real.exp (-1 / 2 : ℝ) * (2 * Real.exp (1 / 2 : ℝ)) = 2 := by
        calc
          Real.exp (-1 / 2 : ℝ) * (2 * Real.exp (1 / 2 : ℝ))
              = 2 * (Real.exp (-1 / 2 : ℝ) * Real.exp (1 / 2 : ℝ)) := by ring
          _ = 2 * Real.exp ((-1 / 2 : ℝ) + (1 / 2 : ℝ)) := by rw [← Real.exp_add]
          _ = 2 := by norm_num
      linarith
    exact (Real.le_log_iff_exp_le two_pos).mpr hexp_half
  have hlogN : (Nat.log2 N : ℝ) * Real.log 2 ≤ Real.log (N : ℝ) := by
    have h1 := Real.log_le_log (pow_pos two_pos _) hpow
    rwa [Real.log_pow] at h1
  have hlog_sqrt : Real.log (N : ℝ) ≤ Real.sqrt (N : ℝ) := by
    have hs_pos : 0 < Real.sqrt (N : ℝ) := Real.sqrt_pos.mpr hN_pos
    have hsq : (Real.sqrt (N : ℝ)) ^ 2 = (N : ℝ) := Real.sq_sqrt hN_pos.le
    have h1 : Real.log (N : ℝ) = 2 * Real.log (Real.sqrt (N : ℝ)) := by
      conv_lhs => rw [← hsq, Real.log_pow]
      norm_num
    have h2 : 2 * Real.log (Real.sqrt (N : ℝ)) ≤ Real.sqrt (N : ℝ) := by
      have hsub := Real.log_le_sub_one_of_pos (div_pos hs_pos two_pos)
      rw [Real.log_div hs_pos.ne' two_pos.ne'] at hsub
      have hlog2_le1 : Real.log 2 ≤ 1 :=
        (Real.log_le_sub_one_of_pos two_pos).trans (by norm_num)
      linarith [hsub, hlog2_le1]
    linarith
  have hbl := (bitLen_spec_and_log2 (show 0 < N by omega)).2.2.2
  have hlog2N_le : (Nat.log2 N : ℝ) ≤ 2 * Real.sqrt (N : ℝ) := by
    have : (Nat.log2 N : ℝ) * (1 / 2) ≤ (Nat.log2 N : ℝ) * Real.log 2 :=
      mul_le_mul_of_nonneg_left hlog2_ge (Nat.cast_nonneg _)
    linarith
  rw [hbl]
  push_cast
  linarith

/-- **Explicit linear clock-adequacy check for `concreteLiteralBranch` (`C > a(ε)`)**:
whenever `scaledLogRange (starBaseRange x · ε) → I(ε)` (`ε ∈ (0, 1)`), every clock `t : ℕ → ℕ`
satisfying `C * N ≤ t N` eventually for some `C > binaryRateA ε` is eventually adequate for
`concreteLiteralBranch`. -/
theorem concreteLiteralBranch_adequate_of_linear_clock {x ε C : ℝ} {t : ℕ → ℕ}
    (hε : ε ∈ Set.Ioo (0 : ℝ) 1)
    (hstar : Tendsto (scaledLogRange (fun N => starBaseRange x N ε))
      atTop (𝓝 (bernoulliRateI ε : EReal)))
    (hC : binaryRateA ε < C)
    (ht : ∀ᶠ N : ℕ in atTop, C * (N : ℝ) ≤ (t N : ℝ)) :
    ∀ᶠ N : ℕ in atTop, ∀ F : ℕ,
      firstBadBase (fun M b => starDiscrepancy b x M) N ε = (F : ℕ∞) →
      concreteLiteralBranch.stepBound N F ≤ t N := by
  have hI_pos : 0 < bernoulliRateI ε := bernoulliRateI_pos hε.1 hε.2
  obtain ⟨_, hadd1, _, _, _⟩ := positive_logRate_offByOne_and_bitRate_conversions hI_pos hstar
  obtain ⟨_, _, _, hbitF, _⟩ := positive_logRate_offByOne_and_bitRate_conversions hI_pos hadd1
  let mid : ℝ := (binaryRateA ε + C) / 2
  have hmid_lo : binaryRateA ε < mid := by dsimp [mid]; linarith
  have hmid_hi : mid < C := by dsimp [mid]; linarith
  let δ : ℝ := C - mid
  have hδ_pos : 0 < δ := sub_pos.mpr hmid_hi
  have hev_bit : ∀ᶠ N : ℕ in atTop,
      (bitLen (starBaseRange x N ε + 1).toNat : ℝ) / (N : ℝ) < mid :=
    (tendsto_order.mp hbitF).2 mid hmid_lo
  obtain ⟨N₁, hN₁⟩ := exists_nat_gt ((4 / δ) ^ 2 + 16 / δ + 2)
  filter_upwards [hev_bit, ht, eventually_ge_atTop (max 1 N₁)] with N hbitN htN hN F hF
  have hN1 : 1 ≤ N := (le_max_left 1 N₁).trans hN
  have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hN_big : (4 / δ) ^ 2 + 16 / δ + 2 < (N : ℝ) :=
    hN₁.trans_le (by exact_mod_cast (le_max_right 1 N₁).trans hN)
  have hR_add : starBaseRange x N ε + 1 = (F : ℕ∞) := by
    have hcorr := ((printedBaseRange_correspondence x N ε).2.2 .B_star).2.2.2.2.2.1
    change starBaseRange x N ε + 1 = firstBadBase (fun M b => starDiscrepancy b x M) N ε at hcorr
    exact hcorr.trans hF
  have htoF : (starBaseRange x N ε + 1).toNat = F := by rw [hR_add]; rfl
  rw [htoF] at hbitN
  have hbitF_lt : (bitLen F : ℝ) < mid * (N : ℝ) := (div_lt_iff₀ hN_pos).mp hbitN
  have hbitN_le : (bitLen N : ℝ) + 3 ≤ δ * (N : ℝ) := by
    have h1 := bitLen_nat_sq_le hN1
    have h16_pos : 0 < 16 / δ := div_pos (by norm_num) hδ_pos
    have hsq_pos : 0 < (4 / δ) ^ 2 := by positivity
    have hsqrt_lt : 2 * Real.sqrt (N : ℝ) < (δ / 2) * (N : ℝ) := by
      have hsq_lt : (4 / δ) ^ 2 < (N : ℝ) := by linarith
      have hm := mul_lt_mul_of_pos_right hsq_lt (show 0 < (δ / 2) ^ 2 by positivity)
      have hcancel : (4 / δ) ^ 2 * (δ / 2) ^ 2 = 4 := by field_simp [hδ_pos.ne']; ring
      rw [hcancel] at hm
      have hmN : 4 * (N : ℝ) < ((N : ℝ) * (δ / 2) ^ 2) * (N : ℝ) :=
        mul_lt_mul_of_pos_right hm hN_pos
      have hsqN : (2 * Real.sqrt (N : ℝ)) ^ 2 = 4 * (N : ℝ) := by
        rw [mul_pow, Real.sq_sqrt hN_pos.le]; norm_num
      have hrhs : ((N : ℝ) * (δ / 2) ^ 2) * (N : ℝ) = ((δ / 2) * (N : ℝ)) ^ 2 := by ring
      rw [← hsqN, hrhs] at hmN
      exact lt_of_pow_lt_pow_left₀ 2 (by positivity) hmN
    have h4_lt : (4 : ℝ) < (δ / 2) * (N : ℝ) := by
      have h16 : 16 / δ < (N : ℝ) := by linarith
      have := (div_lt_iff₀ hδ_pos).mp h16
      linarith
    linarith
  have htot : ((bitLen N + bitLen F + 3 : ℕ) : ℝ) ≤ (t N : ℝ) := by
    push_cast
    dsimp [δ] at hbitN_le
    linarith
  exact Nat.cast_le.mp htot

/-- **Sharp sub-threshold linear-clock collapse (`C < a(ε)`)**:
for any `U : DescriptionMachine` satisfying `ChargesOutputBits U` (in particular
`concreteLiteralMachine`), if `scaledLogRange (persistentExtremeBaseRange x · ε) → I(ε)`,
`C < binaryRateA ε`, and `(t N : ℝ) ≤ C * N` eventually, then **all four** timed description costs
equal `⊤` eventually. -/
theorem timedDescCost_eventually_top_of_linear_clock_lt {U : DescriptionMachine}
    (hcharge : ChargesOutputBits U) {x ε C : ℝ} {t : ℕ → ℕ}
    (hε : ε ∈ Set.Ioo (0 : ℝ) 1)
    (hPE : Tendsto (scaledLogRange (fun N => persistentExtremeBaseRange x N ε))
      atTop (𝓝 (bernoulliRateI ε : EReal)))
    (hC : C < binaryRateA ε)
    (ht : ∀ᶠ N : ℕ in atTop, (t N : ℝ) ≤ C * (N : ℝ)) :
    ∀ᶠ N : ℕ in atTop, ∀ scan : Phase97Depth.Scan,
      scanTimedDescCost U t scan x N ε = ⊤ := by
  have hI_pos : 0 < bernoulliRateI ε := bernoulliRateI_pos hε.1 hε.2
  obtain ⟨hge2, _, _, hbit, _⟩ := positive_logRate_offByOne_and_bitRate_conversions hI_pos hPE
  have hev_gt : ∀ᶠ N : ℕ in atTop,
      C < (bitLen (persistentExtremeBaseRange x N ε).toNat : ℝ) / (N : ℝ) :=
    (tendsto_order.mp hbit).1 C hC
  filter_upwards [hge2, hev_gt, ht, eventually_ge_atTop 1] with N ⟨hfin, _⟩ hgt htN hN1 scan
  have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have ht_lt_bl : t N < bitLen (persistentExtremeBaseRange x N ε).toNat := by
    have h1 : C * (N : ℝ) < (bitLen (persistentExtremeBaseRange x N ε).toNat : ℝ) :=
      (lt_div_iff₀ hN_pos).mp hgt
    have h2 : (t N : ℝ) < (bitLen (persistentExtremeBaseRange x N ε).toNat : ℝ) := htN.trans_lt h1
    exact Nat.cast_lt.mp h2
  rw [scanTimedDescCost_eq_timedDescCost_fails]
  apply eq_top_iff.mpr
  apply le_sInf
  rintro _ ⟨p, b, hev, hfail, _⟩
  have hb_gt_scan := gt_printedBaseRange_of_fails hfail
  have hPE_le := ((printedBaseRange_correspondence x N ε).2.2 (PrintedRangeKind.ofScan scan)).2.2.1
  have hPE_lt_b : persistentExtremeBaseRange x N ε < (b : ℕ∞) := hPE_le.trans_lt hb_gt_scan
  have hto_lt : (persistentExtremeBaseRange x N ε).toNat < b := by
    rw [← ENat.natCast_toNat hfin] at hPE_lt_b
    exact Nat.cast_lt.mp hPE_lt_b
  have hbl_mono : bitLen (persistentExtremeBaseRange x N ε).toNat ≤ bitLen b := by
    by_cases h0 : (persistentExtremeBaseRange x N ε).toNat = 0
    · rw [h0]; simp
    · obtain ⟨_, hlo, _, _⟩ := bitLen_spec_and_log2 (Nat.pos_of_ne_zero h0)
      obtain ⟨_, _, hhi, _⟩ := bitLen_spec_and_log2 (show 0 < b by omega)
      by_contra! hlt
      have h1 : bitLen b ≤ bitLen (persistentExtremeBaseRange x N ε).toNat - 1 := by omega
      have hpow := Nat.pow_le_pow_right (by decide : 0 < 2) h1
      have := hhi.trans_le (hpow.trans (hlo.trans hto_lt.le))
      omega
  exact (not_mem_timedOutputs_of_lt_bitLen (N := N) (L := p.length) hcharge
    (ht_lt_bl.trans_le hbl_mono) ((mem_optionOutputs_iff _ _ _).mpr ⟨p, le_rfl, hev⟩)).elim

/-- **Concrete `concreteLiteralMachine` instantiation of the subexponential two-sided description-cost
law (`GF-694`)**, with sharp linear-clock threshold at `C = binaryRateA ε`:
on one full-measure Borel set `Ω` (`μ Ω = 1`), simultaneously for all `ε ∈ (0, 1)` and all four
scans `scan`:
1. `scanPlainDescCost concreteLiteralMachine scan x N ε / N → a(ε)` (with eventual finiteness);
2. For every clock `t` with `C * N ≤ t N` eventually for some `C > a(ε)`,
   `scanTimedDescCost concreteLiteralMachine t scan x N ε / N → a(ε)`;
3. For every clock `t` with `t N ≤ C * N` eventually for some `C < a(ε)`,
   `scanTimedDescCost concreteLiteralMachine t scan x N ε = ⊤` eventually. -/
theorem ae_subexponential_concreteLiteralMachine_twoSided_law (μ : Measure ℝ)
    [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|))) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          (∀ scan : Phase97Depth.Scan,
            Tendsto (scaledDescCost (fun N =>
              scanPlainDescCost concreteLiteralMachine scan x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            (∀ᶠ N : ℕ in atTop, scanPlainDescCost concreteLiteralMachine scan x N ε ≠ ⊤)) ∧
          (∀ (t : ℕ → ℕ) (C : ℝ), binaryRateA ε < C →
            (∀ᶠ N : ℕ in atTop, C * (N : ℝ) ≤ (t N : ℝ)) →
            ∀ scan : Phase97Depth.Scan,
              Tendsto (scaledDescCost (fun N =>
                scanTimedDescCost concreteLiteralMachine t scan x N ε))
                atTop (𝓝 (binaryRateA ε : EReal)) ∧
              (∀ᶠ N : ℕ in atTop, scanTimedDescCost concreteLiteralMachine t scan x N ε ≠ ⊤)) ∧
          (∀ (t : ℕ → ℕ) (C : ℝ), C < binaryRateA ε →
            (∀ᶠ N : ℕ in atTop, (t N : ℝ) ≤ C * (N : ℝ)) →
            ∀ᶠ N : ℕ in atTop, ∀ scan : Phase97Depth.Scan,
              scanTimedDescCost concreteLiteralMachine t scan x N ε = ⊤) := by
  obtain ⟨Ω₁, hm₁, hp₁, h₁⟩ :=
    ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond μ hsubexp concreteLiteralBranch
  obtain ⟨Ω₂, hm₂, hp₂, h₂⟩ :=
    ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond μ hsubexp
  refine ⟨Ω₁ ∩ Ω₂, hm₁.inter hm₂, ?_, fun x hx => ?_⟩
  · rw [← prob_compl_eq_zero_iff (hm₁.inter hm₂), Set.compl_inter]
    exact measure_union_null ((prob_compl_eq_zero_iff hm₁).mpr hp₁)
      ((prob_compl_eq_zero_iff hm₂).mpr hp₂)
  obtain ⟨han, hcost⟩ := h₁ x hx.1
  obtain ⟨_, hrange⟩ := h₂ x hx.2
  refine ⟨han, fun ε hε => ?_⟩
  obtain ⟨hpPE, hpE, hpPS, hpS, htimed⟩ := hcost ε hε
  obtain ⟨hrPE, _, _, hrS⟩ := hrange ε hε
  refine ⟨fun scan => ?_, fun t C hC ht scan => ?_, fun t C hC ht =>
    timedDescCost_eventually_top_of_linear_clock_lt concreteLiteralMachine_chargesOutputBits
      hε hrPE hC ht⟩
  · have hp_scan : Tendsto (scaledDescCost (fun N =>
        scanPlainDescCost concreteLiteralMachine scan x N ε))
        atTop (𝓝 (binaryRateA ε : EReal)) := by
      cases scan with
      | PE => exact hpPE
      | E => exact hpE
      | PS => exact hpPS
      | S => exact hpS
    exact ⟨hp_scan, ((tendsto_scaledDescCost_coe_iff _ _).mp hp_scan).1⟩
  · have hadq := concreteLiteralBranch_adequate_of_linear_clock hε hrS hC ht
    obtain ⟨htPE, htE, htPS, htS⟩ := htimed t hadq
    have ht_scan : Tendsto (scaledDescCost (fun N =>
        scanTimedDescCost concreteLiteralMachine t scan x N ε))
        atTop (𝓝 (binaryRateA ε : EReal)) := by
      cases scan with
      | PE => exact htPE
      | E => exact htE
      | PS => exact htPS
      | S => exact htS
    exact ⟨ht_scan, ((tendsto_scaledDescCost_coe_iff _ _).mp ht_scan).1⟩

/-- **Zero-hypothesis Lebesgue `concreteLiteralMachine` two-sided description-cost law on `[0, 1)`
(`GF-694`)**. -/
theorem ae_lebesgue_concreteLiteralMachine_twoSided_law :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ (volume.restrict (Set.Ico (0 : ℝ) 1)) Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          (∀ scan : Phase97Depth.Scan,
            Tendsto (scaledDescCost (fun N =>
              scanPlainDescCost concreteLiteralMachine scan x N ε))
              atTop (𝓝 (binaryRateA ε : EReal)) ∧
            (∀ᶠ N : ℕ in atTop, scanPlainDescCost concreteLiteralMachine scan x N ε ≠ ⊤)) ∧
          (∀ (t : ℕ → ℕ) (C : ℝ), binaryRateA ε < C →
            (∀ᶠ N : ℕ in atTop, C * (N : ℝ) ≤ (t N : ℝ)) →
            ∀ scan : Phase97Depth.Scan,
              Tendsto (scaledDescCost (fun N =>
                scanTimedDescCost concreteLiteralMachine t scan x N ε))
                atTop (𝓝 (binaryRateA ε : EReal)) ∧
              (∀ᶠ N : ℕ in atTop, scanTimedDescCost concreteLiteralMachine t scan x N ε ≠ ⊤)) ∧
          (∀ (t : ℕ → ℕ) (C : ℝ), C < binaryRateA ε →
            (∀ᶠ N : ℕ in atTop, (t N : ℝ) ≤ C * (N : ℝ)) →
            ∀ᶠ N : ℕ in atTop, ∀ scan : Phase97Depth.Scan,
              scanTimedDescCost concreteLiteralMachine t scan x N ε = ⊤) := by
  have := isProbabilityMeasure_volume_Ico
  exact ae_subexponential_concreteLiteralMachine_twoSided_law _
    (subexponential_fourier_of_poly_decay
      ⟨0, 1, one_pos, fun h hh => by
        rw [lebesgue_unitInterval_fourier_zero.2 h hh, norm_zero, zero_mul]⟩)

/-! ## 4. E2.3 — Sharp Bit-Cap Conversion (`GF-704`) & Repeated-Trial Index Conversion (`GF-684(3)`) -/

/-! ### 4A. Sharp Bit-Cap vs. Numerical-Cap Conversion (`GF-704`) -/

/-- Inclusive numerical base cap `2 ^ (B_bits N) - 1` corresponding to an output bit-length cap
`bitLen b ≤ B_bits N`. -/
def numericCapOfBitCap (B_bits : ℕ → ℕ) (N : ℕ) : ℕ :=
  2 ^ (B_bits N) - 1

/-- Output bit-length capped failure predicate `bitLen b ≤ B_bits N ∧ fails scan x N ε b`. -/
def bitCappedFailure (B_bits : ℕ → ℕ) (scan : Phase97Depth.Scan) (x : ℝ) (N : ℕ) (ε : ℝ)
    (b : ℕ) : Prop :=
  bitLen b ≤ B_bits N ∧ Phase97Depth.fails scan x N ε b

/-- Unrestricted output-bit-capped description cost (`GF-704`). -/
noncomputable def bitCappedPlainDescCost (U : DescriptionMachine) (B_bits : ℕ → ℕ)
    (scan : Phase97Depth.Scan) (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  plainDescCost U (bitCappedFailure B_bits scan x N ε) N

/-- Clock-bounded and output-bit-capped description cost (`GF-704`). -/
noncomputable def bitCappedTimedDescCost (U : DescriptionMachine) (t B_bits : ℕ → ℕ)
    (scan : Phase97Depth.Scan) (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  timedDescCost U t (bitCappedFailure B_bits scan x N ε) N

/-- **Exact bit-cap vs. numerical-cap conversion** (`GF-704`, linked to `Phase97DepthBounds` and
`Phase96DescriptionCost`):
1. For every `b ≥ 2` and every `B : ℕ`, `bitLen b ≤ B ↔ b < 2 ^ B ↔ b ≤ 2 ^ B - 1` (and for
   `B ≤ 1`, no base `b ≥ 2` satisfies `bitLen b ≤ B`);
2. `bitCappedFailure` coincides identically with `Phase97Depth.cappedFailure (numericCapOfBitCap B_bits)`,
   and with `(b < 2 ^ (B_bits N) ∧ fails scan x N ε b)`;
3. `bitCappedPlainDescCost` and `bitCappedTimedDescCost` equal `Phase97Depth.cappedPlainDescCost`
   and `Phase97Depth.cappedTimedDescCost` at `numericCapOfBitCap B_bits`. -/
theorem bitCap_vs_numericCap_exact_bridge (U : DescriptionMachine) (t B_bits : ℕ → ℕ)
    (scan : Phase97Depth.Scan) (x : ℝ) (N : ℕ) (ε : ℝ) :
    (∀ b B : ℕ, 2 ≤ b →
      (bitLen b ≤ B ↔ b < 2 ^ B) ∧
      (bitLen b ≤ B ↔ b ≤ 2 ^ B - 1) ∧
      (B ≤ 1 → ¬ bitLen b ≤ B)) ∧
    (∀ b : ℕ,
      (bitCappedFailure B_bits scan x N ε b ↔
        b < 2 ^ (B_bits N) ∧ Phase97Depth.fails scan x N ε b) ∧
      (bitCappedFailure B_bits scan x N ε b ↔
        Phase97Depth.cappedFailure (numericCapOfBitCap B_bits) scan x N ε b)) ∧
    bitCappedPlainDescCost U B_bits scan x N ε =
      Phase97Depth.cappedPlainDescCost U (numericCapOfBitCap B_bits) scan x N ε ∧
    bitCappedTimedDescCost U t B_bits scan x N ε =
      Phase97Depth.cappedTimedDescCost U t (numericCapOfBitCap B_bits) scan x N ε := by
  have hfails_ge2 : ∀ b : ℕ, Phase97Depth.fails scan x N ε b → 2 ≤ b := by
    intro b hf
    cases scan <;> exact hf.1
  have hbit : ∀ b B : ℕ, 2 ≤ b →
      (bitLen b ≤ B ↔ b < 2 ^ B) ∧
      (bitLen b ≤ B ↔ b ≤ 2 ^ B - 1) ∧
      (B ≤ 1 → ¬ bitLen b ≤ B) := by
    intro b B hb2
    have hsub := Phase97Depth.bit_cap_iff (k := B) hb2
    have hpow_pos : 1 ≤ 2 ^ B := Nat.pow_pos (by decide)
    have hlt_iff : b ≤ 2 ^ B - 1 ↔ b < 2 ^ B := by omega
    refine ⟨hsub.trans hlt_iff, hsub, fun hB1 hle => ?_⟩
    have hlt : b < 2 ^ B := (hsub.trans hlt_iff).mp hle
    have : 2 ^ B ≤ 2 := by
      interval_cases B <;> norm_num
    omega
  have hpred_eq : bitCappedFailure B_bits scan x N ε =
      Phase97Depth.cappedFailure (numericCapOfBitCap B_bits) scan x N ε := by
    funext b
    apply propext
    unfold bitCappedFailure Phase97Depth.cappedFailure numericCapOfBitCap
    constructor
    · rintro ⟨hbl, hf⟩
      exact ⟨(hbit b (B_bits N) (hfails_ge2 b hf)).2.1.mp hbl, hf⟩
    · rintro ⟨hnum, hf⟩
      exact ⟨(hbit b (B_bits N) (hfails_ge2 b hf)).2.1.mpr hnum, hf⟩
  refine ⟨hbit, fun b => ⟨?_, ?_⟩, ?_, ?_⟩
  · unfold bitCappedFailure
    constructor
    · rintro ⟨hbl, hf⟩
      exact ⟨(hbit b (B_bits N) (hfails_ge2 b hf)).1.mp hbl, hf⟩
    · rintro ⟨hlt, hf⟩
      exact ⟨(hbit b (B_bits N) (hfails_ge2 b hf)).1.mpr hlt, hf⟩
  · exact iff_of_eq (congrFun hpred_eq b)
  · unfold bitCappedPlainDescCost Phase97Depth.cappedPlainDescCost
    rw [hpred_eq]
  · unfold bitCappedTimedDescCost Phase97Depth.cappedTimedDescCost
    rw [hpred_eq]

/-- **Sharp measure-theoretic bit-cap threshold dichotomy (`GF-704`)**:
Under subexponential Fourier decay (and zero-hypothesis Lebesgue measure via specialization), for
any `{U : DescriptionMachine} (lit : LiteralBranch U)`, on one full-measure Borel set `Ω`
(`μ Ω = 1`), simultaneously for all `ε ∈ (0, 1)`, all `B_bits : ℕ → ℕ`, and all four scans:
1. **Above `a(ε)` (`binaryRateA ε < c` and `c * N ≤ B_bits N` eventually):**
   `bitCappedPlainDescCost / N → a(ε)` and, for every literal-adequate clock `t`,
   `bitCappedTimedDescCost / N → a(ε)`;
2. **Below `a(ε)` (`c < binaryRateA ε` and `B_bits N ≤ c * N` eventually, including sublinear bit
   caps `B_bits(N) = o(N)`):**
   `bitCappedPlainDescCost = ⊤` and `bitCappedTimedDescCost = ⊤` eventually for every clock `t`. -/
theorem ae_subexponential_bitCapped_descCost_dichotomy (μ : Measure ℝ)
    [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    {U : DescriptionMachine} (lit : LiteralBranch U) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          (∀ (B_bits : ℕ → ℕ) (c : ℝ), binaryRateA ε < c →
            (∀ᶠ N : ℕ in atTop, c * (N : ℝ) ≤ (B_bits N : ℝ)) →
            (∀ scan : Phase97Depth.Scan,
              Tendsto (scaledDescCost (fun N => bitCappedPlainDescCost U B_bits scan x N ε))
                atTop (𝓝 (binaryRateA ε : EReal))) ∧
            (∀ t : ℕ → ℕ,
              (∀ᶠ N : ℕ in atTop, ∀ F : ℕ,
                firstBadBase (fun M b => starDiscrepancy b x M) N ε = (F : ℕ∞) →
                lit.stepBound N F ≤ t N) →
              ∀ scan : Phase97Depth.Scan,
                Tendsto (scaledDescCost (fun N => bitCappedTimedDescCost U t B_bits scan x N ε))
                  atTop (𝓝 (binaryRateA ε : EReal)))) ∧
          (∀ (B_bits : ℕ → ℕ) (c : ℝ), c < binaryRateA ε →
            (∀ᶠ N : ℕ in atTop, (B_bits N : ℝ) ≤ c * (N : ℝ)) →
            ∀ᶠ N : ℕ in atTop, ∀ scan : Phase97Depth.Scan,
              bitCappedPlainDescCost U B_bits scan x N ε = ⊤ ∧
              ∀ t : ℕ → ℕ, bitCappedTimedDescCost U t B_bits scan x N ε = ⊤) := by
  obtain ⟨Ω₁, hm₁, hp₁, h₁⟩ :=
    ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond μ hsubexp lit
  obtain ⟨Ω₂, hm₂, hp₂, h₂⟩ :=
    ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond μ hsubexp
  refine ⟨Ω₁ ∩ Ω₂, hm₁.inter hm₂, ?_, fun x hx => ?_⟩
  · rw [← prob_compl_eq_zero_iff (hm₁.inter hm₂), Set.compl_inter]
    exact measure_union_null ((prob_compl_eq_zero_iff hm₁).mpr hp₁)
      ((prob_compl_eq_zero_iff hm₂).mpr hp₂)
  obtain ⟨han, hcost⟩ := h₁ x hx.1
  obtain ⟨_, hrange⟩ := h₂ x hx.2
  refine ⟨han, fun ε hε => ⟨?_, ?_⟩⟩
  · intro B_bits c hc hB
    obtain ⟨hpPE, hpE, hpPS, hpS, _⟩ := hcost ε hε
    obtain ⟨_, _, _, hrS⟩ := hrange ε hε
    have hI_pos : 0 < bernoulliRateI ε := bernoulliRateI_pos hε.1 hε.2
    obtain ⟨hge2_S, hadd1_S, _, _, _⟩ := positive_logRate_offByOne_and_bitRate_conversions hI_pos hrS
    obtain ⟨hge2_F, _, _, hbitF, _⟩ := positive_logRate_offByOne_and_bitRate_conversions hI_pos hadd1_S
    have hev_bl : ∀ᶠ N : ℕ in atTop,
        (bitLen (starBaseRange x N ε + 1).toNat : ℝ) / (N : ℝ) < c :=
      (tendsto_order.mp hbitF).2 c hc
    -- Show the natural star first-bad-base `F_N = (starBaseRange x N ε + 1).toNat` eventually
    -- satisfies `F_N ≤ numericCapOfBitCap B_bits N` and `IsStarFailure x N ε F_N`:
    have hev_F : ∀ᶠ N : ℕ in atTop,
        let F := (starBaseRange x N ε + 1).toNat
        firstBadBase (fun M b => starDiscrepancy b x M) N ε = (F : ℕ∞) ∧
        2 ≤ F ∧
        F ≤ numericCapOfBitCap B_bits N ∧
        IsStarFailure x N ε F := by
      filter_upwards [hge2_S, hge2_F, hev_bl, hB, eventually_ge_atTop 1]
        with N ⟨hfinR, _⟩ ⟨hfinF, hF2⟩ hblN hBN hN1
      have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
      let F := (starBaseRange x N ε + 1).toNat
      have hcorr := ((printedBaseRange_correspondence x N ε).2.2 .B_star).2.2.2.2.2.1
      change starBaseRange x N ε + 1 =
        firstBadBase (fun M b => starDiscrepancy b x M) N ε at hcorr
      have hF_eq : firstBadBase (fun M b => starDiscrepancy b x M) N ε = (F : ℕ∞) := by
        rw [← hcorr]; exact (ENat.natCast_toNat hfinF).symm
      have hbl_le : bitLen F ≤ B_bits N := by
        have h1 : (bitLen F : ℝ) < c * (N : ℝ) := (div_lt_iff₀ hN_pos).mp hblN
        exact Nat.cast_le.mp (h1.le.trans hBN)
      have hF_cap : F ≤ numericCapOfBitCap B_bits N :=
        (Phase97Depth.bit_cap_iff hF2).mp hbl_le
      have hfail_F : IsStarFailure x N ε F := by
        refine ⟨hF2, ?_⟩
        by_contra! hpass
        set n := (starBaseRange x N ε).toNat
        have hR_eq : starBaseRange x N ε = (n : ℕ∞) := (ENat.natCast_toNat hfinR).symm
        have hFn : F = n + 1 := by
          have hcast : ((n + 1 : ℕ) : ℕ∞) = (F : ℕ∞) := by
            calc
              ((n + 1 : ℕ) : ℕ∞) = (n : ℕ∞) + 1 := by push_cast; rfl
              _ = starBaseRange x N ε + 1 := by rw [← hR_eq]
              _ = (F : ℕ∞) := hcorr.trans hF_eq
          exact (Nat.cast_inj (R := ℕ∞)).mp hcast.symm
        have hR_lt_F : starBaseRange x N ε < (F : ℕ∞) := by
          rw [hR_eq, hFn]
          exact_mod_cast Nat.lt_succ_self n
        have hF_le_R : (F : ℕ∞) ≤ starBaseRange x N ε := by
          rw [natCast_le_baseRange_iff (by omega : 1 ≤ F)]
          intro b hb2 hbF
          rcases eq_or_lt_of_le hbF with rfl | hlt
          · exact hpass
          · have hlt_cast : (b : ℕ∞) ≤ starBaseRange x N ε := by
              rw [hR_eq]
              exact_mod_cast (show b ≤ n by omega)
            exact pass_of_le_baseRange (D := fun M b => starDiscrepancy b x M) hb2 hlt_cast
        exact not_lt_of_ge hF_le_R hR_lt_F
      exact ⟨hF_eq, hF2, hF_cap, hfail_F⟩
    -- Upper bound `((bitLen F + c_lit) / N)` converges to `binaryRateA ε`:
    have hub_tend : Tendsto (fun N : ℕ =>
        (((bitLen (starBaseRange x N ε + 1).toNat + lit.c_lit : ℕ) : ℝ) / (N : ℝ)))
        atTop (𝓝 (binaryRateA ε)) := by
      have hc_tend : Tendsto (fun N : ℕ => (lit.c_lit : ℝ) / (N : ℝ)) atTop (𝓝 0) := by
        refine tendsto_order.mpr ⟨fun a ha => ?_, fun b hb => ?_⟩
        · filter_upwards [eventually_ge_atTop 1] with N _
          exact ha.trans_le (by positivity)
        · obtain ⟨M, hM⟩ := exists_nat_gt ((lit.c_lit : ℝ) / b + 1)
          filter_upwards [eventually_ge_atTop (max 1 M)] with N hN
          have hN_pos : (0 : ℝ) < (N : ℝ) :=
            by exact_mod_cast (show 0 < N by have := (le_max_left 1 M).trans hN; omega)
          rw [div_lt_iff₀ hN_pos]
          have hlt : (lit.c_lit : ℝ) / b < (N : ℝ) :=
            (by linarith : (lit.c_lit : ℝ) / b < (M : ℝ)).trans_le
              (by exact_mod_cast (le_max_right 1 M).trans hN)
          have := (div_lt_iff₀ hb).mp hlt
          linarith
      have hadd := hbitF.add hc_tend
      simp only [add_zero] at hadd
      refine hadd.congr fun N => ?_
      push_cast; rw [add_div]
    have hub_ereal : Tendsto (scaledDescCost (fun N =>
        ((bitLen (starBaseRange x N ε + 1).toNat + lit.c_lit : ℕ) : ℕ∞)))
        atTop (𝓝 (binaryRateA ε : EReal)) :=
      (tendsto_scaledDescCost_coe_iff _ _).mpr
        ⟨Eventually.of_forall fun _ => ENat.natCast_ne_top _, hub_tend⟩
    have hsqueeze_cost : ∀ (C_scan : ℕ → ℕ∞),
        (∀ N, plainPersistentExtremeCost U x N ε ≤ C_scan N) →
        (∀ᶠ N in atTop, C_scan N ≤
          ((bitLen (starBaseRange x N ε + 1).toNat + lit.c_lit : ℕ) : ℕ∞)) →
        Tendsto (scaledDescCost C_scan) atTop (𝓝 (binaryRateA ε : EReal)) := by
      intro C_scan hlo_C hhi_C
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hpPE hub_ereal
        (Eventually.of_forall fun N => scaledDescCost_mono hlo_C N) ?_
      filter_upwards [hhi_C] with N hN
      by_cases htop : C_scan N = ⊤
      · rw [htop] at hN; exact absurd hN (not_le_of_gt (ENat.natCast_lt_top _))
      · rw [scaledDescCost_eq_coe_toNat htop]
        have hrhs : scaledDescCost (fun N =>
            ((bitLen (starBaseRange x N ε + 1).toNat + lit.c_lit : ℕ) : ℕ∞)) N =
          (((((bitLen (starBaseRange x N ε + 1).toNat + lit.c_lit : ℕ) : ℝ) / (N : ℝ)) : ℝ) : EReal) :=
          rfl
        rw [hrhs]
        have hm_le : (C_scan N).toNat ≤ bitLen (starBaseRange x N ε + 1).toNat + lit.c_lit := by
          rw [← ENat.natCast_toNat htop] at hN
          exact Nat.cast_le.mp hN
        exact EReal.coe_le_coe_iff.mpr
          (div_le_div_of_nonneg_right (by exact_mod_cast hm_le) (Nat.cast_nonneg N))
    refine ⟨fun scan => ?_, fun t hadq scan => ?_⟩
    · refine hsqueeze_cost (fun N => bitCappedPlainDescCost U B_bits scan x N ε) (fun N => ?_) ?_
      · rw [(bitCap_vs_numericCap_exact_bridge U (fun _ => 0) B_bits scan x N ε).2.2.1]
        have hlo_plain : plainPersistentExtremeCost U x N ε ≤
            plainDescCost U (Phase97Depth.fails scan x N ε) N := by
          rw [← scanPlainDescCost_eq_plainDescCost_fails]
          obtain ⟨h1a, h1b, h1c, _⟩ :=
            (four_descCosts_chain_and_mono_eps U (fun _ => 0) x N ε).1
          cases scan with
          | PE => exact le_rfl
          | E => exact h1a
          | PS => exact h1b
          | S => exact h1a.trans h1c
        exact hlo_plain.trans
          (Phase97Depth.constrained_sandwich U (fun _ => 0) (numericCapOfBitCap B_bits) scan x N ε).1
      · filter_upwards [hev_F, eventually_ge_atTop 1] with N ⟨_, hF2, hF_cap, hfail_F⟩ hN1
        rw [(bitCap_vs_numericCap_exact_bridge U (fun _ => 0) B_bits scan x N ε).2.2.1]
        obtain ⟨hb1, hb2, _, hb4⟩ :=
          (Phase97Depth.capped_four_scans U (fun _ => 0) (numericCapOfBitCap B_bits) x N ε).1
        have hle_S : Phase97Depth.cappedPlainDescCost U (numericCapOfBitCap B_bits) scan x N ε ≤
            Phase97Depth.cappedPlainDescCost U (numericCapOfBitCap B_bits) .S x N ε := by
          cases scan with
          | PE => exact hb1.trans hb2
          | E => exact hb2
          | PS => exact hb4
          | S => exact le_rfl
        have hS_lit : Phase97Depth.cappedPlainDescCost U (numericCapOfBitCap B_bits) .S x N ε ≤
            ((bitLen (starBaseRange x N ε + 1).toNat + lit.c_lit : ℕ) : ℕ∞) :=
          (literal_winner_cost_sandwich lit hN1 hF2
            (show Phase97Depth.cappedFailure (numericCapOfBitCap B_bits) .S x N ε
              (starBaseRange x N ε + 1).toNat from ⟨hF_cap, hfail_F⟩)).1
        exact hle_S.trans hS_lit
    · refine hsqueeze_cost (fun N => bitCappedTimedDescCost U t B_bits scan x N ε) (fun N => ?_) ?_
      · rw [(bitCap_vs_numericCap_exact_bridge U t B_bits scan x N ε).2.2.2]
        have hlo_plain : plainPersistentExtremeCost U x N ε ≤
            plainDescCost U (Phase97Depth.fails scan x N ε) N := by
          rw [← scanPlainDescCost_eq_plainDescCost_fails]
          obtain ⟨h1a, h1b, h1c, _⟩ := (four_descCosts_chain_and_mono_eps U t x N ε).1
          cases scan with
          | PE => exact le_rfl
          | E => exact h1a
          | PS => exact h1b
          | S => exact h1a.trans h1c
        have hsw := Phase97Depth.constrained_sandwich U t (numericCapOfBitCap B_bits) scan x N ε
        exact hlo_plain.trans (hsw.1.trans hsw.2.1)
      · filter_upwards [hev_F, hadq, eventually_ge_atTop 1]
          with N ⟨hF_eq, hF2, hF_cap, hfail_F⟩ hadqN hN1
        rw [(bitCap_vs_numericCap_exact_bridge U t B_bits scan x N ε).2.2.2]
        obtain ⟨hb1, hb2, _, hb4⟩ :=
          (Phase97Depth.capped_four_scans U t (numericCapOfBitCap B_bits) x N ε).2
        have hle_S : Phase97Depth.cappedTimedDescCost U t (numericCapOfBitCap B_bits) scan x N ε ≤
            Phase97Depth.cappedTimedDescCost U t (numericCapOfBitCap B_bits) .S x N ε := by
          cases scan with
          | PE => exact hb1.trans hb2
          | E => exact hb2
          | PS => exact hb4
          | S => exact le_rfl
        have hS_lit := Phase97Depth.capped_literal U t (numericCapOfBitCap B_bits) .S x N ε lit
          hN1 hF2 hF_cap hfail_F (hadqN _ hF_eq)
        exact hle_S.trans hS_lit
  · intro B_bits c hc hB
    obtain ⟨hrPE, _, _, _⟩ := hrange ε hε
    have hI_pos : 0 < bernoulliRateI ε := bernoulliRateI_pos hε.1 hε.2
    obtain ⟨hge2, _, _, hbitPE, _⟩ := positive_logRate_offByOne_and_bitRate_conversions hI_pos hrPE
    have hev_gt : ∀ᶠ N : ℕ in atTop,
        c < (bitLen (persistentExtremeBaseRange x N ε).toNat : ℝ) / (N : ℝ) :=
      (tendsto_order.mp hbitPE).1 c hc
    filter_upwards [hge2, hev_gt, hB, eventually_ge_atTop 1] with N ⟨hfin, _⟩ hgt hBN hN1 scan
    have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
    have hB_lt_bl : B_bits N < bitLen (persistentExtremeBaseRange x N ε).toNat := by
      have h1 : c * (N : ℝ) < (bitLen (persistentExtremeBaseRange x N ε).toNat : ℝ) :=
        (lt_div_iff₀ hN_pos).mp hgt
      exact Nat.cast_lt.mp (hBN.trans_lt h1)
    have hplain_top : bitCappedPlainDescCost U B_bits scan x N ε = ⊤ := by
      apply eq_top_iff.mpr
      apply le_sInf
      rintro _ ⟨p, b, hev, ⟨hbl_b, hfail⟩, _⟩
      have hb_gt := gt_printedBaseRange_of_fails hfail
      have hPE_le :=
        ((printedBaseRange_correspondence x N ε).2.2 (PrintedRangeKind.ofScan scan)).2.2.1
      have hPE_lt_b : persistentExtremeBaseRange x N ε < (b : ℕ∞) := hPE_le.trans_lt hb_gt
      have hto_lt : (persistentExtremeBaseRange x N ε).toNat < b := by
        rw [← ENat.natCast_toNat hfin] at hPE_lt_b
        exact Nat.cast_lt.mp hPE_lt_b
      obtain ⟨_, _, hhi_b, _⟩ := bitLen_spec_and_log2 (show 0 < b by omega)
      obtain ⟨_, hlo_PE, _, _⟩ := bitLen_spec_and_log2
        (show 0 < (persistentExtremeBaseRange x N ε).toNat by omega)
      have hpow_le : 2 ^ (B_bits N) ≤ 2 ^ (bitLen (persistentExtremeBaseRange x N ε).toNat - 1) :=
        Nat.pow_le_pow_right (by decide) (by omega)
      have := (hhi_b.trans_le (Nat.pow_le_pow_right (by decide) hbl_b)).trans_le
        (hpow_le.trans (hlo_PE.trans hto_lt.le))
      omega
    refine ⟨hplain_top, fun t => eq_top_iff.mpr ?_⟩
    rw [← hplain_top]
    exact plainDescCost_le_timedDescCost U t _ N

/-! ### 4B. Repeated-Trial Index Conversion & Sharp `I(ε) / θ` Laws (`GF-684(3)`) -/

/-- Number `d(m) = |{L(1), ..., L(m)}|` of distinct bases visited among the first `m` trials of a
possibly non-injective base list `L : ℕ → ℕ`. -/
def distinctBaseCount (L : ℕ → ℕ) (m : ℕ) : ℕ :=
  ((Icc 1 m).image L).card

@[simp] theorem distinctBaseCount_zero (L : ℕ → ℕ) :
    distinctBaseCount L 0 = 0 := by
  simp [distinctBaseCount]

theorem distinctBaseCount_mono (L : ℕ → ℕ) :
    Monotone (distinctBaseCount L) := by
  intro m₁ m₂ h12
  exact card_le_card (image_subset_image (Icc_subset_Icc_right h12))

theorem distinctBaseCount_le_self (L : ℕ → ℕ) (m : ℕ) :
    distinctBaseCount L m ≤ m :=
  card_image_le.trans (by simp [Nat.card_Icc])

theorem distinctBaseCount_succ (L : ℕ → ℕ) (m : ℕ) :
    distinctBaseCount L (m + 1) =
      if L (m + 1) ∈ (Icc 1 m).image L then distinctBaseCount L m
      else distinctBaseCount L m + 1 := by
  unfold distinctBaseCount
  have hIcc : Icc 1 (m + 1) = insert (m + 1) (Icc 1 m) := by
    ext j; simp only [mem_Icc, mem_insert]; omega
  rw [hIcc, image_insert]
  split_ifs with hmem
  · rw [insert_eq_of_mem hmem]
  · exact card_insert_of_notMem hmem

theorem distinctBaseCount_succ_le (L : ℕ → ℕ) (m : ℕ) :
    distinctBaseCount L (m + 1) ≤ distinctBaseCount L m + 1 := by
  rw [distinctBaseCount_succ]
  split_ifs <;> omega

/-- **Bounded distinct-base lists collapse to `⊤` (`GF-684(3)`)**:
if `L` (`∀ j ≥ 1, 2 ≤ L j`) visits only boundedly many distinct bases (`∃ M₀, ∀ m, d(m) ≤ M₀`),
then at every `AbsoluteNormal x` and every `ε > 0`, all four `scanTrialIndex scan L x N ε` equal `⊤`
eventually. -/
theorem bounded_distinctBaseCount_trialIndex_eventually_top {L : ℕ → ℕ}
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j)
    (hbdd : ∃ M₀ : ℕ, ∀ m : ℕ, distinctBaseCount L m ≤ M₀)
    {x : ℝ} (hx : AbsoluteNormal x) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ N : ℕ in atTop, ∀ scan : Phase97Depth.Scan,
      scanTrialIndex scan L x N ε = ⊤ := by
  obtain ⟨M₀, hM₀⟩ := hbdd
  -- Extract a finite `Finset ℕ` containing `{L j | j ≥ 1}`:
  have hex_max : ∃ m_top : ℕ, ∀ m : ℕ, distinctBaseCount L m ≤ distinctBaseCount L m_top := by
    by_contra! hgrow
    have hstep : ∀ k : ℕ, ∃ m : ℕ, k ≤ distinctBaseCount L m := by
      intro k
      induction k with
      | zero => exact ⟨0, Nat.zero_le _⟩
      | succ k ih =>
        obtain ⟨m, hm⟩ := ih
        obtain ⟨m', hm'⟩ := hgrow m
        exact ⟨m', by omega⟩
    obtain ⟨m_bad, hbad⟩ := hstep (M₀ + 1)
    have := hbad.trans (hM₀ m_bad)
    omega
  obtain ⟨m_top, hm_top⟩ := hex_max
  let S : Finset ℕ := (Icc 1 m_top).image L
  have hL_in_S : ∀ j : ℕ, 1 ≤ j → L j ∈ S := by
    intro j hj1
    let m := max m_top j
    have hsub : S ⊆ (Icc 1 m).image L :=
      image_subset_image (Icc_subset_Icc_right (le_max_left m_top j))
    have hcard : ((Icc 1 m).image L).card ≤ S.card := hm_top m
    have heq : S = (Icc 1 m).image L := Finset.eq_of_subset_of_card_le hsub hcard
    rw [heq]
    exact mem_image.mpr ⟨j, mem_Icc.mpr ⟨hj1, le_max_right m_top j⟩, rfl⟩
  let B_max : ℕ := S.sup id ⊔ 2
  have hB_ge : ∀ j : ℕ, 1 ≤ j → L j ≤ B_max := fun j hj1 =>
    (Finset.le_sup (f := id) (hL_in_S j hj1)).trans le_sup_left
  have hp := (ENat.tendsto_nhds_top_iff_natCast_lt.mp
    ((absoluteNormal_iff_persistentExtremeBaseRange x).mp hx ε hε)) B_max
  filter_upwards [hp] with N hN scan
  have hPE_top : scanTrialIndex .PE L x N ε = ⊤ := by
    change persistentExtremeTrialIndex L x N ε = ⊤
    refine sInf_eq_top.mpr ?_
    rintro _ ⟨j, hj1, ⟨M, hM, hbad⟩, _⟩
    have hLj_le : (L j : ℕ∞) ≤ persistentExtremeBaseRange x N ε :=
      (Nat.cast_le.mpr (hB_ge j hj1)).trans hN.le
    exact ((not_le_of_gt hbad)
      (pass_of_le_persistentBaseRange (D := fun M b => radixDiscrepancy b x M)
        hM (hL2 j hj1) hLj_le)).elim
  have hle := (scanTrialIndex_sandwich L x N ε scan).1
  rw [hPE_top] at hle
  exact top_unique hle

/-- Unbounded distinct-base growth along `L`: every distinct count `k` is eventually reached. -/
def HasUnboundedDistinctBases (L : ℕ → ℕ) : Prop :=
  ∀ k : ℕ, ∃ m : ℕ, k ≤ distinctBaseCount L m

/-- First-appearance trial index `t(k)` (`0` at `k = 0`, least `m` with `k ≤ d(m)` for `k ≥ 1`). -/
noncomputable def firstAppearance (L : ℕ → ℕ) (hunb : HasUnboundedDistinctBases L) (k : ℕ) : ℕ :=
  by
    classical
    exact if k = 0 then 0 else Nat.find (hunb k)

/-- Deduplicated 1-based base sequence `𝒟(k) = L(t(k))` (`2` at dummy index `0`). -/
noncomputable def dedupList (L : ℕ → ℕ) (hunb : HasUnboundedDistinctBases L) (k : ℕ) : ℕ :=
  if k = 0 then 2 else L (firstAppearance L hunb k)

private lemma firstAppearance_spec {L : ℕ → ℕ} (hunb : HasUnboundedDistinctBases L)
    {k : ℕ} (hk : 1 ≤ k) :
    1 ≤ firstAppearance L hunb k ∧
    distinctBaseCount L (firstAppearance L hunb k - 1) = k - 1 ∧
    distinctBaseCount L (firstAppearance L hunb k) = k ∧
    L (firstAppearance L hunb k) ∉ (Icc 1 (firstAppearance L hunb k - 1)).image L := by
  classical
  let t := Nat.find (hunb k)
  have hdef : firstAppearance L hunb k = t := by
    unfold firstAppearance; rw [ite_eq_right (by omega : k ≠ 0)]
  have ht_ge : k ≤ distinctBaseCount L t := Nat.find_spec (hunb k)
  have ht_pos : 1 ≤ t := by
    by_contra ht0
    have h0 : t = 0 := by omega
    rw [h0, distinctBaseCount_zero] at ht_ge
    omega
  have hprev_lt : distinctBaseCount L (t - 1) < k := by
    by_contra! hge
    exact Nat.find_min (hunb k) (show t - 1 < t by omega) hge
  have hsucc_eq : t - 1 + 1 = t := by omega
  have hstep := distinctBaseCount_succ L (t - 1)
  rw [hsucc_eq] at hstep
  have hnot_mem : L t ∉ (Icc 1 (t - 1)).image L := by
    intro hmem
    rw [ite_eq_left hmem] at hstep
    omega
  rw [ite_eq_right hnot_mem] at hstep
  rw [hdef]
  exact ⟨ht_pos, by omega, by omega, hnot_mem⟩

/-- **Exact structural & Galois deduplication bridge for repeated-trial base lists (`GF-684(3)`)**:
for any `L : ℕ → ℕ` with `∀ j ≥ 1, 2 ≤ L j` and `HasUnboundedDistinctBases L`:
1. `dedupList L hunb` is an admissible injective base list (`IsAdmissibleBaseList`);
2. `firstAppearance L hunb` is strictly increasing on `k ≥ 1`, with `(Icc 1 m).image L =
   (Icc 1 (distinctBaseCount L m)).image (dedupList L hunb)`;
3. For every `scan`, `x`, `N`, `ε`, and `m`:
   `scanTrialIndex scan L x N ε ≤ (m : ℕ∞) ↔
    scanTrialIndex scan (dedupList L hunb) x N ε ≤ (distinctBaseCount L m : ℕ∞)`;
4. `scanTrialIndex scan L x N ε = ⊤ ↔ scanTrialIndex scan (dedupList L hunb) x N ε = ⊤`, and
   whenever `scanTrialIndex scan (dedupList L hunb) x N ε = (K : ℕ∞)` (`1 ≤ K`),
   `scanTrialIndex scan L x N ε = (firstAppearance L hunb K : ℕ∞)`. -/
theorem repeatedTrial_dedup_exact_bridge {L : ℕ → ℕ}
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j) (hunb : HasUnboundedDistinctBases L) :
    IsAdmissibleBaseList (dedupList L hunb) ∧
    (∀ k₁ k₂ : ℕ, 1 ≤ k₁ → k₁ < k₂ →
      firstAppearance L hunb k₁ < firstAppearance L hunb k₂) ∧
    (∀ m : ℕ, (Icc 1 m).image L =
      (Icc 1 (distinctBaseCount L m)).image (dedupList L hunb)) ∧
    (∀ (scan : Phase97Depth.Scan) (x : ℝ) (N : ℕ) (ε : ℝ) (m : ℕ),
      scanTrialIndex scan L x N ε ≤ (m : ℕ∞) ↔
        scanTrialIndex scan (dedupList L hunb) x N ε ≤ (distinctBaseCount L m : ℕ∞)) ∧
    (∀ (scan : Phase97Depth.Scan) (x : ℝ) (N : ℕ) (ε : ℝ),
      (scanTrialIndex scan L x N ε = ⊤ ↔
        scanTrialIndex scan (dedupList L hunb) x N ε = ⊤) ∧
      (∀ K : ℕ, 1 ≤ K →
        scanTrialIndex scan (dedupList L hunb) x N ε = (K : ℕ∞) →
        scanTrialIndex scan L x N ε = (firstAppearance L hunb K : ℕ∞))) := by
  have hmono_strict : ∀ k₁ k₂ : ℕ, 1 ≤ k₁ → k₁ < k₂ →
      firstAppearance L hunb k₁ < firstAppearance L hunb k₂ := by
    intro k₁ k₂ hk₁ hlt
    have hd₁ := (firstAppearance_spec hunb hk₁).2.2.1
    have hd₂ := (firstAppearance_spec hunb (by omega : 1 ≤ k₂)).2.2.1
    by_contra! hge
    have hm := distinctBaseCount_mono L hge
    omega
  have hadm : IsAdmissibleBaseList (dedupList L hunb) := by
    refine ⟨fun i j hi hj heq => ?_, fun j hj => ?_⟩
    · unfold dedupList at heq
      rw [ite_eq_right (by omega : i ≠ 0), ite_eq_right (by omega : j ≠ 0)] at heq
      rcases lt_trichotomy i j with hij | rfl | hji
      · have ht_lt := hmono_strict i j hi hij
        obtain ⟨hti, _, _, _⟩ := firstAppearance_spec hunb hi
        obtain ⟨_, _, _, hnotj⟩ := firstAppearance_spec hunb hj
        have hmem : L (firstAppearance L hunb i) ∈
            (Icc 1 (firstAppearance L hunb j - 1)).image L :=
          mem_image.mpr ⟨firstAppearance L hunb i, mem_Icc.mpr ⟨hti, by omega⟩, rfl⟩
        rw [heq] at hmem
        exact (hnotj hmem).elim
      · rfl
      · have ht_lt := hmono_strict j i hj hji
        obtain ⟨htj, _, _, _⟩ := firstAppearance_spec hunb hj
        obtain ⟨_, _, _, hnoti⟩ := firstAppearance_spec hunb hi
        have hmem : L (firstAppearance L hunb j) ∈
            (Icc 1 (firstAppearance L hunb i - 1)).image L :=
          mem_image.mpr ⟨firstAppearance L hunb j, mem_Icc.mpr ⟨htj, by omega⟩, rfl⟩
        rw [← heq] at hmem
        exact (hnoti hmem).elim
    · unfold dedupList
      rw [ite_eq_right (by omega : j ≠ 0)]
      exact hL2 _ (firstAppearance_spec hunb hj).1
  have himg : ∀ m : ℕ, (Icc 1 m).image L =
      (Icc 1 (distinctBaseCount L m)).image (dedupList L hunb) := by
    intro m
    symm
    refine Finset.eq_of_subset_of_card_le ?_ ?_
    · intro b hb
      obtain ⟨k, hk, rfl⟩ := mem_image.mp hb
      obtain ⟨hk1, hkd⟩ := mem_Icc.mp hk
      unfold dedupList
      rw [ite_eq_right (by omega : k ≠ 0)]
      have ht1 := (firstAppearance_spec hunb hk1).1
      have htm : firstAppearance L hunb k ≤ m := by
        classical
        unfold firstAppearance
        rw [ite_eq_right (by omega : k ≠ 0)]
        exact Nat.find_min' (hunb k) hkd
      exact mem_image.mpr ⟨firstAppearance L hunb k, mem_Icc.mpr ⟨ht1, htm⟩, rfl⟩
    · have hinj_on : Set.InjOn (dedupList L hunb) (Icc 1 (distinctBaseCount L m) : Set ℕ) :=
        fun i hi j hj h => hadm.1 i j (mem_Icc.mp (mem_coe.mp hi)).1
          (mem_Icc.mp (mem_coe.mp hj)).1 h
      rw [card_image_of_injOn hinj_on, Nat.card_Icc]
      unfold distinctBaseCount
      omega
  have hgalois : ∀ (scan : Phase97Depth.Scan) (x : ℝ) (N : ℕ) (ε : ℝ) (m : ℕ),
      scanTrialIndex scan L x N ε ≤ (m : ℕ∞) ↔
        scanTrialIndex scan (dedupList L hunb) x N ε ≤ (distinctBaseCount L m : ℕ∞) := by
    intro scan x N ε m
    have himg_m := himg m
    cases scan with
    | E =>
      dsimp [scanTrialIndex]
      rw [trialIndex_le_natCast_iff, trialIndex_le_natCast_iff]
      constructor
      · rintro ⟨j, hj1, hjm, hbad⟩
        have hb : L j ∈ (Icc 1 (distinctBaseCount L m)).image (dedupList L hunb) :=
          himg_m ▸ mem_image.mpr ⟨j, mem_Icc.mpr ⟨hj1, hjm⟩, rfl⟩
        obtain ⟨k, hk, heq⟩ := mem_image.mp hb
        exact ⟨k, (mem_Icc.mp hk).1, (mem_Icc.mp hk).2, heq.symm ▸ hbad⟩
      · rintro ⟨k, hk1, hkd, hbad⟩
        have hb : dedupList L hunb k ∈ (Icc 1 m).image L :=
          himg_m.symm ▸ mem_image.mpr ⟨k, mem_Icc.mpr ⟨hk1, hkd⟩, rfl⟩
        obtain ⟨j, hj, heq⟩ := mem_image.mp hb
        exact ⟨j, (mem_Icc.mp hj).1, (mem_Icc.mp hj).2, heq.symm ▸ hbad⟩
    | S =>
      dsimp [scanTrialIndex]
      rw [trialIndex_le_natCast_iff, trialIndex_le_natCast_iff]
      constructor
      · rintro ⟨j, hj1, hjm, hbad⟩
        have hb : L j ∈ (Icc 1 (distinctBaseCount L m)).image (dedupList L hunb) :=
          himg_m ▸ mem_image.mpr ⟨j, mem_Icc.mpr ⟨hj1, hjm⟩, rfl⟩
        obtain ⟨k, hk, heq⟩ := mem_image.mp hb
        exact ⟨k, (mem_Icc.mp hk).1, (mem_Icc.mp hk).2, heq.symm ▸ hbad⟩
      · rintro ⟨k, hk1, hkd, hbad⟩
        have hb : dedupList L hunb k ∈ (Icc 1 m).image L :=
          himg_m.symm ▸ mem_image.mpr ⟨k, mem_Icc.mpr ⟨hk1, hkd⟩, rfl⟩
        obtain ⟨j, hj, heq⟩ := mem_image.mp hb
        exact ⟨j, (mem_Icc.mp hj).1, (mem_Icc.mp hj).2, heq.symm ▸ hbad⟩
    | PE =>
      dsimp [scanTrialIndex]
      rw [persistentTrialIndex_le_natCast_iff, persistentTrialIndex_le_natCast_iff]
      constructor
      · rintro ⟨j, hj1, hjm, hbad⟩
        have hb : L j ∈ (Icc 1 (distinctBaseCount L m)).image (dedupList L hunb) :=
          himg_m ▸ mem_image.mpr ⟨j, mem_Icc.mpr ⟨hj1, hjm⟩, rfl⟩
        obtain ⟨k, hk, heq⟩ := mem_image.mp hb
        exact ⟨k, (mem_Icc.mp hk).1, (mem_Icc.mp hk).2, heq.symm ▸ hbad⟩
      · rintro ⟨k, hk1, hkd, hbad⟩
        have hb : dedupList L hunb k ∈ (Icc 1 m).image L :=
          himg_m.symm ▸ mem_image.mpr ⟨k, mem_Icc.mpr ⟨hk1, hkd⟩, rfl⟩
        obtain ⟨j, hj, heq⟩ := mem_image.mp hb
        exact ⟨j, (mem_Icc.mp hj).1, (mem_Icc.mp hj).2, heq.symm ▸ hbad⟩
    | PS =>
      dsimp [scanTrialIndex]
      rw [persistentTrialIndex_le_natCast_iff, persistentTrialIndex_le_natCast_iff]
      constructor
      · rintro ⟨j, hj1, hjm, hbad⟩
        have hb : L j ∈ (Icc 1 (distinctBaseCount L m)).image (dedupList L hunb) :=
          himg_m ▸ mem_image.mpr ⟨j, mem_Icc.mpr ⟨hj1, hjm⟩, rfl⟩
        obtain ⟨k, hk, heq⟩ := mem_image.mp hb
        exact ⟨k, (mem_Icc.mp hk).1, (mem_Icc.mp hk).2, heq.symm ▸ hbad⟩
      · rintro ⟨k, hk1, hkd, hbad⟩
        have hb : dedupList L hunb k ∈ (Icc 1 m).image L :=
          himg_m.symm ▸ mem_image.mpr ⟨k, mem_Icc.mpr ⟨hk1, hkd⟩, rfl⟩
        obtain ⟨j, hj, heq⟩ := mem_image.mp hb
        exact ⟨j, (mem_Icc.mp hj).1, (mem_Icc.mp hj).2, heq.symm ▸ hbad⟩
  refine ⟨hadm, hmono_strict, himg, hgalois, fun scan x N ε => ⟨?_, ?_⟩⟩
  · constructor
    · intro htop
      by_contra hD_ne
      set K := (scanTrialIndex scan (dedupList L hunb) x N ε).toNat
      have hD : scanTrialIndex scan (dedupList L hunb) x N ε = (K : ℕ∞) :=
        (ENat.natCast_toNat hD_ne).symm
      have hK1 : 1 ≤ K := by
        have h1 := one_le_scanTrialIndex scan (dedupList L hunb) x N ε
        rw [hD] at h1; exact Nat.cast_le.mp h1
      have hle_t : scanTrialIndex scan L x N ε ≤ (firstAppearance L hunb K : ℕ∞) := by
        rw [hgalois, (firstAppearance_spec hunb hK1).2.2.1, hD]
      rw [htop] at hle_t
      exact not_le_of_gt (ENat.natCast_lt_top _) hle_t
    · intro htop
      by_contra hJ_ne
      set m := (scanTrialIndex scan L x N ε).toNat
      have hJ : scanTrialIndex scan L x N ε = (m : ℕ∞) := (ENat.natCast_toNat hJ_ne).symm
      have hle_d : scanTrialIndex scan (dedupList L hunb) x N ε ≤
          (distinctBaseCount L m : ℕ∞) := (hgalois scan x N ε m).mp (by rw [hJ])
      rw [htop] at hle_d
      exact not_le_of_gt (ENat.natCast_lt_top _) hle_d
  · intro K hK1 hD
    obtain ⟨_, hd_prev, hd_curr, _⟩ := firstAppearance_spec hunb hK1
    apply le_antisymm
    · rw [hgalois, hd_curr, hD]
    · by_contra! hlt
      have hle_prev : scanTrialIndex scan L x N ε ≤ ((firstAppearance L hunb K - 1 : ℕ) : ℕ∞) := by
        have hJ_ne : scanTrialIndex scan L x N ε ≠ ⊤ := fun htop =>
          not_top_lt (htop ▸ hlt)
        set m := (scanTrialIndex scan L x N ε).toNat
        have hJ : scanTrialIndex scan L x N ε = (m : ℕ∞) := (ENat.natCast_toNat hJ_ne).symm
        rw [hJ] at hlt ⊢
        have hm : m < firstAppearance L hunb K := Nat.cast_lt.mp hlt
        exact_mod_cast (show m ≤ firstAppearance L hunb K - 1 by omega)
      rw [hgalois, hd_prev, hD] at hle_prev
      have : K ≤ K - 1 := Nat.cast_le.mp hle_prev
      omega

/-- **Repeated-trial asymptotic rate conversion (`GF-684(3)`, `I(ε) / θ_+` and `I(ε) / θ_-`)**:
Let `L : ℕ → ℕ` (`∀ j ≥ 1, 2 ≤ L j`) have `HasUnboundedDistinctBases L`, and suppose `x` satisfies
`scaledLogRange (scanTrialIndex scan (dedupList L hunb) x · ε) → I(ε)` (`ε ∈ (0, 1)`).
1. **Upper distinct-count exponent `0 < θ_+`:** if for every `θ' > θ_+`, eventually
   `Real.log (distinctBaseCount L m : ℝ) ≤ θ' * Real.log (m : ℝ)`, then
   `(bernoulliRateI ε / θ_+ : EReal) ≤ liminf (scaledLogRange (scanTrialIndex scan L x · ε))`;
2. **Subpolynomial distinct count (`θ_+ = 0`):** if for every `θ' > 0`, eventually
   `Real.log (distinctBaseCount L m : ℝ) ≤ θ' * Real.log (m : ℝ)`, then
   `scaledLogRange (scanTrialIndex scan L x · ε) → ⊤`;
3. **Lower distinct-count exponent `0 < θ_-`:** if for every `0 < θ' < θ_-`, eventually
   `θ' * Real.log (m : ℝ) ≤ Real.log (distinctBaseCount L m : ℝ)`, then
   `limsup (scaledLogRange (scanTrialIndex scan L x · ε)) ≤ (bernoulliRateI ε / θ_- : EReal)`;
4. **Exact exponent `θ ∈ (0, 1]`:** if `Real.log (distinctBaseCount L m : ℝ) / Real.log (m : ℝ) → θ`
   (`0 < θ`), then `scaledLogRange (scanTrialIndex scan L x · ε) → (bernoulliRateI ε / θ : EReal)`. -/
theorem repeatedTrial_asymptotic_rate_conversion {L : ℕ → ℕ}
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j) (hunb : HasUnboundedDistinctBases L)
    {scan : Phase97Depth.Scan} {x ε : ℝ} (hε : ε ∈ Set.Ioo (0 : ℝ) 1)
    (hdedup : Tendsto (scaledLogRange (fun N =>
      scanTrialIndex scan (dedupList L hunb) x N ε)) atTop (𝓝 (bernoulliRateI ε : EReal))) :
    (∀ θ_plus : ℝ, 0 < θ_plus →
      (∀ θ' : ℝ, θ_plus < θ' → ∀ᶠ m : ℕ in atTop,
        Real.log (distinctBaseCount L m : ℝ) ≤ θ' * Real.log (m : ℝ)) →
      ((bernoulliRateI ε / θ_plus : ℝ) : EReal) ≤
        Filter.liminf (scaledLogRange (fun N => scanTrialIndex scan L x N ε)) atTop) ∧
    ((∀ θ' : ℝ, 0 < θ' → ∀ᶠ m : ℕ in atTop,
        Real.log (distinctBaseCount L m : ℝ) ≤ θ' * Real.log (m : ℝ)) →
      Tendsto (scaledLogRange (fun N => scanTrialIndex scan L x N ε)) atTop (𝓝 (⊤ : EReal))) ∧
    (∀ θ_minus : ℝ, 0 < θ_minus →
      (∀ θ' : ℝ, 0 < θ' → θ' < θ_minus → ∀ᶠ m : ℕ in atTop,
        θ' * Real.log (m : ℝ) ≤ Real.log (distinctBaseCount L m : ℝ)) →
      Filter.limsup (scaledLogRange (fun N => scanTrialIndex scan L x N ε)) atTop ≤
        ((bernoulliRateI ε / θ_minus : ℝ) : EReal)) ∧
    (∀ θ : ℝ, 0 < θ →
      Tendsto (fun m : ℕ => Real.log (distinctBaseCount L m : ℝ) / Real.log (m : ℝ))
        atTop (𝓝 θ) →
      Tendsto (scaledLogRange (fun N => scanTrialIndex scan L x N ε))
        atTop (𝓝 ((bernoulliRateI ε / θ : ℝ) : EReal))) := by
  have hI_pos : 0 < bernoulliRateI ε := bernoulliRateI_pos hε.1 hε.2
  obtain ⟨_, _, _, _, hbridge_eq⟩ := repeatedTrial_dedup_exact_bridge hL2 hunb
  obtain ⟨hge2_D, _, _, _, _⟩ := positive_logRate_offByOne_and_bitRate_conversions hI_pos hdedup
  obtain ⟨_, hreal_D⟩ := (tendsto_scaledLogRange_coe_iff _ _).mp hdedup
  -- Helper: `K_N = (J_D N).toNat` diverges to `atTop` on `ℕ`:
  have hK_atTop : ∀ M₀ : ℕ, ∀ᶠ N : ℕ in atTop,
      M₀ ≤ (scanTrialIndex scan (dedupList L hunb) x N ε).toNat := by
    intro M₀
    have hlo : ∀ᶠ N : ℕ in atTop,
        bernoulliRateI ε / 2 <
          Real.log ((scanTrialIndex scan (dedupList L hunb) x N ε).toNat : ℝ) / (N : ℝ) :=
      (tendsto_order.mp hreal_D).1 _ (half_lt_self hI_pos)
    obtain ⟨N₁, hN₁⟩ := exists_nat_gt (2 * Real.log ((M₀ + 2 : ℕ) : ℝ) / bernoulliRateI ε + 1)
    filter_upwards [hge2_D, hlo, eventually_ge_atTop (max 1 N₁)] with N ⟨_, h2⟩ hhalf hN
    have hN_pos : (0 : ℝ) < (N : ℝ) :=
      by exact_mod_cast (show 0 < N by have := (le_max_left 1 N₁).trans hN; omega)
    have hN_gt : 2 * Real.log ((M₀ + 2 : ℕ) : ℝ) / bernoulliRateI ε < (N : ℝ) :=
      (by linarith : _ < (N₁ : ℝ)).trans_le (by exact_mod_cast (le_max_right 1 N₁).trans hN)
    have hlog_gt : Real.log ((M₀ + 2 : ℕ) : ℝ) <
        Real.log ((scanTrialIndex scan (dedupList L hunb) x N ε).toNat : ℝ) := by
      have h1 := (div_lt_iff₀ hI_pos).mp hN_gt
      have h2' := (lt_div_iff₀ hN_pos).mp hhalf
      linarith
    have hlt_R : ((M₀ + 2 : ℕ) : ℝ) <
        ((scanTrialIndex scan (dedupList L hunb) x N ε).toNat : ℝ) := by
      by_contra! hle
      exact not_le_of_gt hlog_gt (Real.log_le_log (by exact_mod_cast (show 0 < _ by omega)) hle)
    have : M₀ + 2 < (scanTrialIndex scan (dedupList L hunb) x N ε).toNat := Nat.cast_lt.mp hlt_R
    omega
  -- Core lower step for any fixed `θ' > 0`:
  have hlower_step : ∀ θ' : ℝ, 0 < θ' →
      (∀ᶠ m : ℕ in atTop, Real.log (distinctBaseCount L m : ℝ) ≤ θ' * Real.log (m : ℝ)) →
      ∀ r : ℝ, r < bernoulliRateI ε / θ' →
        ∀ᶠ N : ℕ in atTop,
          (r : EReal) < scaledLogRange (fun N => scanTrialIndex scan L x N ε) N := by
    intro θ' hθ' hev_m r hr
    obtain ⟨M₀, hM₀⟩ := eventually_atTop.mp hev_m
    let r_pos : ℝ := max (bernoulliRateI ε / (2 * θ')) r
    have hr_pos_lt : r_pos < bernoulliRateI ε / θ' :=
      max_lt (by
        have : bernoulliRateI ε / (2 * θ') = (bernoulliRateI ε / θ') / 2 := by ring
        rw [this]; exact half_lt_self (div_pos hI_pos hθ')) hr
    have hr_le_pos : r ≤ r_pos := le_max_right _ _
    have hθr_lt : θ' * r_pos < bernoulliRateI ε := by
      have := (lt_div_iff₀ hθ').mp hr_pos_lt
      linarith
    have hev_K_rate : ∀ᶠ N : ℕ in atTop,
        θ' * r_pos <
          Real.log ((scanTrialIndex scan (dedupList L hunb) x N ε).toNat : ℝ) / (N : ℝ) :=
      (tendsto_order.mp hreal_D).1 _ hθr_lt
    filter_upwards [hge2_D, hK_atTop (max 2 M₀), hev_K_rate, eventually_ge_atTop 1]
      with N ⟨hfinD, hK2⟩ hKM hrate hN1
    have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
    let K := (scanTrialIndex scan (dedupList L hunb) x N ε).toNat
    have hJD_eq : scanTrialIndex scan (dedupList L hunb) x N ε = (K : ℕ∞) :=
      (ENat.natCast_toNat hfinD).symm
    have hJL_eq : scanTrialIndex scan L x N ε = (firstAppearance L hunb K : ℕ∞) :=
      (hbridge_eq scan x N ε).2 K (by omega) hJD_eq
    have hd_t : distinctBaseCount L (firstAppearance L hunb K) = K :=
      (firstAppearance_spec hunb (by omega : 1 ≤ K)).2.2.1
    have hK_le_t : K ≤ firstAppearance L hunb K := by
      calc
        K = distinctBaseCount L (firstAppearance L hunb K) := hd_t.symm
        _ ≤ firstAppearance L hunb K := distinctBaseCount_le_self L _
    have ht_ge_M₀ : M₀ ≤ firstAppearance L hunb K := ((le_max_right 2 M₀).trans hKM).trans hK_le_t
    have hlog_ub := hM₀ (firstAppearance L hunb K) ht_ge_M₀
    rw [hd_t] at hlog_ub
    have hlog_t_gt : r_pos < Real.log (firstAppearance L hunb K : ℝ) / (N : ℝ) := by
      have h1 : (θ' * r_pos) * (N : ℝ) < Real.log (K : ℝ) := (lt_div_iff₀ hN_pos).mp hrate
      have h2 : r_pos * (N : ℝ) < Real.log (firstAppearance L hunb K : ℝ) := by
        have : θ' * (r_pos * (N : ℝ)) < θ' * Real.log (firstAppearance L hunb K : ℝ) := by
          linarith
        exact lt_of_mul_lt_mul_left this hθ'.le
      exact (lt_div_iff₀ hN_pos).mpr h2
    unfold scaledLogRange
    dsimp only
    rw [hJL_eq]
    exact EReal.coe_lt_coe_iff.mpr (hr_le_pos.trans_lt hlog_t_gt)
  -- Core upper step for any fixed `0 < θ'`:
  have hupper_step : ∀ θ' : ℝ, 0 < θ' →
      (∀ᶠ m : ℕ in atTop, θ' * Real.log (m : ℝ) ≤ Real.log (distinctBaseCount L m : ℝ)) →
      ∀ u : ℝ, bernoulliRateI ε / θ' < u →
        ∀ᶠ N : ℕ in atTop,
          scaledLogRange (fun N => scanTrialIndex scan L x N ε) N < (u : EReal) := by
    intro θ' hθ' hev_m u hu
    obtain ⟨M₀, hM₀⟩ := eventually_atTop.mp hev_m
    let u_mid : ℝ := (bernoulliRateI ε / θ' + u) / 2
    have hI_umid : bernoulliRateI ε < θ' * u_mid := by
      have hlt : bernoulliRateI ε / θ' < u_mid := by dsimp [u_mid]; linarith
      have := (div_lt_iff₀ hθ').mp hlt
      linarith
    have humid_lt : u_mid < u := by dsimp [u_mid]; linarith
    have hev_K_hi : ∀ᶠ N : ℕ in atTop,
        Real.log ((scanTrialIndex scan (dedupList L hunb) x N ε).toNat : ℝ) / (N : ℝ) <
          θ' * u_mid :=
      (tendsto_order.mp hreal_D).2 _ hI_umid
    obtain ⟨N₁, hN₁⟩ := exists_nat_gt (Real.log 2 / (u - u_mid) + 1)
    filter_upwards [hge2_D, hK_atTop (max 3 (M₀ + 1)), hev_K_hi,
      eventually_ge_atTop (max 1 N₁)] with N ⟨hfinD, hK2⟩ hKM hrate hN
    have hN_pos : (0 : ℝ) < (N : ℝ) :=
      by exact_mod_cast (show 0 < N by have := (le_max_left 1 N₁).trans hN; omega)
    let K := (scanTrialIndex scan (dedupList L hunb) x N ε).toNat
    have hJD_eq : scanTrialIndex scan (dedupList L hunb) x N ε = (K : ℕ∞) :=
      (ENat.natCast_toNat hfinD).symm
    have hJL_eq : scanTrialIndex scan L x N ε = (firstAppearance L hunb K : ℕ∞) :=
      (hbridge_eq scan x N ε).2 K (by omega) hJD_eq
    obtain ⟨_, hd_prev, hd_curr, _⟩ := firstAppearance_spec hunb (by omega : 1 ≤ K)
    have hK_le_t : K ≤ firstAppearance L hunb K := by
      calc
        K = distinctBaseCount L (firstAppearance L hunb K) := hd_curr.symm
        _ ≤ firstAppearance L hunb K := distinctBaseCount_le_self L _
    have hK_ge3 : 3 ≤ K := (le_max_left 3 (M₀ + 1)).trans hKM
    have ht_prev_ge : M₀ ≤ firstAppearance L hunb K - 1 := by
      have : M₀ + 1 ≤ K := (le_max_right 3 (M₀ + 1)).trans hKM
      omega
    have hlog_lb := hM₀ (firstAppearance L hunb K - 1) ht_prev_ge
    rw [hd_prev] at hlog_lb
    have hlog_Km1_le : Real.log ((K - 1 : ℕ) : ℝ) ≤ Real.log (K : ℝ) :=
      Real.log_le_log (by exact_mod_cast (show 0 < K - 1 by omega))
        (by exact_mod_cast Nat.sub_le K 1)
    have hlog_prev_lt : Real.log ((firstAppearance L hunb K - 1 : ℕ) : ℝ) < u_mid * (N : ℝ) := by
      have h1 : Real.log (K : ℝ) < (θ' * u_mid) * (N : ℝ) := (div_lt_iff₀ hN_pos).mp hrate
      have h2 : θ' * Real.log ((firstAppearance L hunb K - 1 : ℕ) : ℝ) <
          θ' * (u_mid * (N : ℝ)) := by linarith
      exact lt_of_mul_lt_mul_left h2 hθ'.le
    have hlog_t_le : Real.log (firstAppearance L hunb K : ℝ) ≤
        Real.log ((firstAppearance L hunb K - 1 : ℕ) : ℝ) + Real.log 2 := by
      have ht2 : 2 ≤ firstAppearance L hunb K := by omega
      have hle2 : (firstAppearance L hunb K : ℝ) ≤
          ((firstAppearance L hunb K - 1 : ℕ) : ℝ) * 2 := by
        rw [Nat.cast_sub (by omega : 1 ≤ firstAppearance L hunb K)]; push_cast
        have : (2 : ℝ) ≤ (firstAppearance L hunb K : ℝ) := by exact_mod_cast ht2
        linarith
      calc
        Real.log (firstAppearance L hunb K : ℝ)
            ≤ Real.log (((firstAppearance L hunb K - 1 : ℕ) : ℝ) * 2) :=
          Real.log_le_log (by exact_mod_cast (show 0 < firstAppearance L hunb K by omega)) hle2
        _ = Real.log ((firstAppearance L hunb K - 1 : ℕ) : ℝ) + Real.log 2 :=
          Real.log_mul (by exact_mod_cast (show (firstAppearance L hunb K - 1 : ℕ) ≠ 0 by omega))
            two_pos.ne'
    have hlog2_gap : Real.log 2 < (u - u_mid) * (N : ℝ) := by
      have hN_gt : Real.log 2 / (u - u_mid) < (N : ℝ) :=
        (by linarith : _ < (N₁ : ℝ)).trans_le (by exact_mod_cast (le_max_right 1 N₁).trans hN)
      have := (div_lt_iff₀ (sub_pos.mpr humid_lt)).mp hN_gt
      linarith
    have hdiv_lt : Real.log (firstAppearance L hunb K : ℝ) / (N : ℝ) < u := by
      rw [div_lt_iff₀ hN_pos]; linarith
    unfold scaledLogRange
    dsimp only
    rw [hJL_eq]
    exact EReal.coe_lt_coe_iff.mpr hdiv_lt
  have hpart1 : ∀ θ_plus : ℝ, 0 < θ_plus →
      (∀ θ' : ℝ, θ_plus < θ' → ∀ᶠ m : ℕ in atTop,
        Real.log (distinctBaseCount L m : ℝ) ≤ θ' * Real.log (m : ℝ)) →
      ((bernoulliRateI ε / θ_plus : ℝ) : EReal) ≤
        Filter.liminf (scaledLogRange (fun N => scanTrialIndex scan L x N ε)) atTop := by
    intro θ_plus hθp hall
    rw [Filter.le_liminf_iff]
    intro y hy
    induction y using EReal.rec with
    | bot =>
      filter_upwards [eventually_ge_atTop 1] with N _
      by_cases htop : scanTrialIndex scan L x N ε = ⊤
      · unfold scaledLogRange; dsimp only; rw [htop]; exact bot_lt_top
      · rw [scaledLogRange_eq_coe_toNat htop]
        exact EReal.bot_lt_coe _
    | top => exact (not_top_lt hy).elim
    | coe r =>
      have hr : r < bernoulliRateI ε / θ_plus := EReal.coe_lt_coe_iff.mp hy
      let r' : ℝ := max (bernoulliRateI ε / (2 * θ_plus)) r
      have hr'_pos : 0 < r' := lt_of_lt_of_le (div_pos hI_pos (by positivity)) (le_max_left _ _)
      have hr'_lt : r' < bernoulliRateI ε / θ_plus :=
        max_lt (by
          have : bernoulliRateI ε / (2 * θ_plus) = (bernoulliRateI ε / θ_plus) / 2 := by ring
          rw [this]; exact half_lt_self (div_pos hI_pos hθp)) hr
      let θ' : ℝ := (θ_plus + bernoulliRateI ε / r') / 2
      have hθp_lt : θ_plus < θ' := by
        dsimp [θ']
        have := (lt_div_iff₀ hθp).mp hr'_lt
        have := (lt_div_iff₀ hr'_pos).mpr (by linarith : θ_plus * r' < bernoulliRateI ε)
        linarith
      have hr'_lt_θ' : r' < bernoulliRateI ε / θ' := by
        have hθ'_pos : 0 < θ' := hθp.trans hθp_lt
        rw [lt_div_iff₀ hθ'_pos]
        dsimp [θ']
        have h1 : θ_plus * r' < bernoulliRateI ε := by
          have := (lt_div_iff₀ hθp).mp hr'_lt; linarith
        have hcancel : (bernoulliRateI ε / r') * r' = bernoulliRateI ε :=
          div_mul_cancel₀ _ hr'_pos.ne'
        nlinarith
      exact hlower_step θ' (hθp.trans hθp_lt) (hall θ' hθp_lt) r
        ((le_max_right _ _).trans_lt hr'_lt_θ')
  have hpart2 :
      (∀ θ' : ℝ, 0 < θ' → ∀ᶠ m : ℕ in atTop,
        Real.log (distinctBaseCount L m : ℝ) ≤ θ' * Real.log (m : ℝ)) →
      Tendsto (scaledLogRange (fun N => scanTrialIndex scan L x N ε)) atTop (𝓝 (⊤ : EReal)) := by
    intro hall
    refine tendsto_order.mpr ⟨fun y hy => ?_, fun y hy => (not_top_lt hy).elim⟩
    induction y using EReal.rec with
    | bot =>
      filter_upwards [eventually_ge_atTop 1] with N _
      by_cases htop : scanTrialIndex scan L x N ε = ⊤
      · unfold scaledLogRange; dsimp only; rw [htop]; exact bot_lt_top
      · rw [scaledLogRange_eq_coe_toNat htop]
        exact EReal.bot_lt_coe _
    | top => exact (not_top_lt hy).elim
    | coe r =>
      let r' : ℝ := max 1 r
      have hr'_pos : 0 < r' := lt_of_lt_of_le one_pos (le_max_left _ _)
      let θ' : ℝ := bernoulliRateI ε / (2 * r')
      have hθ'_pos : 0 < θ' := div_pos hI_pos (by positivity)
      have hr_lt : r < bernoulliRateI ε / θ' := by
        have heq : bernoulliRateI ε / θ' = 2 * r' := by
          dsimp [θ']; field_simp [hI_pos.ne', hr'_pos.ne']
        rw [heq]
        have : r ≤ r' := le_max_right 1 r
        linarith
      exact hlower_step θ' hθ'_pos (hall θ' hθ'_pos) r hr_lt
  have hpart3 : ∀ θ_minus : ℝ, 0 < θ_minus →
      (∀ θ' : ℝ, 0 < θ' → θ' < θ_minus → ∀ᶠ m : ℕ in atTop,
        θ' * Real.log (m : ℝ) ≤ Real.log (distinctBaseCount L m : ℝ)) →
      Filter.limsup (scaledLogRange (fun N => scanTrialIndex scan L x N ε)) atTop ≤
        ((bernoulliRateI ε / θ_minus : ℝ) : EReal) := by
    intro θ_minus hθm hall
    rw [Filter.limsup_le_iff]
    intro y hy
    induction y using EReal.rec with
    | bot => exact (not_lt_bot hy).elim
    | top =>
      let θ' : ℝ := θ_minus / 2
      have hθ'_pos : 0 < θ' := half_pos hθm
      filter_upwards [hupper_step θ' hθ'_pos (hall θ' hθ'_pos (half_lt_self hθm))
        (bernoulliRateI ε / θ' + 1) (by linarith)] with N hN
      exact hN.trans (EReal.coe_lt_top _)
    | coe u =>
      have hu : bernoulliRateI ε / θ_minus < u := EReal.coe_lt_coe_iff.mp hy
      have hu_pos : 0 < u := (div_pos hI_pos hθm).trans hu
      let θ' : ℝ := (θ_minus + bernoulliRateI ε / u) / 2
      have hIu_lt : bernoulliRateI ε / u < θ_minus := by
        rw [div_lt_iff₀ hu_pos]
        have := (div_lt_iff₀ hθm).mp hu
        linarith
      have hθ'_pos : 0 < θ' := by
        dsimp [θ']; have := div_pos hI_pos hu_pos; linarith
      have hθ'_lt : θ' < θ_minus := by dsimp [θ']; linarith
      have hu_gt_θ' : bernoulliRateI ε / θ' < u := by
        rw [div_lt_iff₀ hθ'_pos]
        dsimp [θ']
        have hcancel : (bernoulliRateI ε / u) * u = bernoulliRateI ε :=
          div_mul_cancel₀ _ hu_pos.ne'
        have h1 : bernoulliRateI ε < θ_minus * u := by
          have := (div_lt_iff₀ hθm).mp hu
          linarith
        nlinarith
      exact hupper_step θ' hθ'_pos (hall θ' hθ'_pos hθ'_lt) u hu_gt_θ'
  refine ⟨hpart1, hpart2, hpart3, fun θ hθ htend => ?_⟩
  have hli := hpart1 θ hθ fun θ' hlt => by
    filter_upwards [(tendsto_order.mp htend).2 θ' hlt, eventually_ge_atTop 2] with m hm hm2
    have hlogm : 0 < Real.log (m : ℝ) :=
      Real.log_pos (by exact_mod_cast (show 1 < m by omega))
    exact ((div_lt_iff₀ hlogm).mp hm).le
  have hls := hpart3 θ hθ fun θ' _ hlt => by
    filter_upwards [(tendsto_order.mp htend).1 θ' hlt, eventually_ge_atTop 2] with m hm hm2
    have hlogm : 0 < Real.log (m : ℝ) :=
      Real.log_pos (by exact_mod_cast (show 1 < m by omega))
    exact ((lt_div_iff₀ hlogm).mp hm).le
  exact tendsto_of_le_liminf_of_limsup_le hli hls
    (isBoundedUnder_of ⟨⊤, fun _ => le_top⟩)
    (isBoundedUnder_of ⟨⊥, fun _ => bot_le⟩)

end NormalityChecker.Phase99PrintClosure
