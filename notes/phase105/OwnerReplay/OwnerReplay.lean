import NormalityChecker.Phase105Runs
import NormalityChecker.Phase105Cells
import NormalityChecker.Phase105Gram
import NormalityChecker.Phase105Signed
import NormalityChecker.Phase105Edge
import NormalityChecker.Phase104Law
import NormalityChecker.Phase104Upper
import NormalityChecker.Phase103FlagOrbit
import NormalityChecker.Phase103FlagVariance
import NormalityChecker.Phase103FlagClosure
import NormalityChecker.Phase103ThresholdLayer
import NormalityChecker.Phase102Transfer
import NormalityChecker.Phase102Partners
import NormalityChecker.Phase102Trace
import NormalityChecker.Phase102Budget
import NormalityChecker.Phase102Sharp
import NormalityChecker.Phase98UpperTest
import NormalityChecker.Phase98HeadlineClosures
import NormalityChecker.Phase99PrintClosure
import NormalityChecker.Phase98QuadraticTrace
import NormalityChecker.Phase99StrictHalf
import NormalityChecker.Phase99WeylSteering
import NormalityChecker.Phase99MixedTraces
import NormalityChecker.Phase99OppositeNorms
import NormalityChecker.Phase100SteeringClosure
import NormalityChecker.Phase100QuadraticSize
import NormalityChecker.Phase92FieldTheorem
import NormalityChecker.Phase65JointDigits
import NormalityChecker.Phase101QuarticData
import Lean

/-! Standalone consumer. Each replay elaborates an independent proposition and
proves equality by reflexivity with the type inferred from the entire proof.
The helper predicates below factor repeated formulas on the consumer side. -/
set_option autoImplicit false
namespace OwnerReplay

def statementOf {P : Prop} (_ : P) : Prop := P

open Lean in
def audit (id : String) (n : Name) : Elab.Command.CommandElabM Unit := do
  let env ← getEnv
  let some (.thmInfo _) := env.find? n | throwError "Expected theorem {n}"
  let axioms ← collectAxioms n
  for a in axioms do
    unless [``propext, ``Classical.choice, ``Quot.sound].contains a do
      throwError "Unauthorized axiom {a} in {n}"
  let some idx := env.getModuleIdxFor? n | throwError "No source module for {n}"
  let some loc ← findDeclarationRanges? n | throwError "No source range for {n}"
  let record := Json.mkObj [("id", toJson id), ("lean_declaration", toJson n.toString),
    ("module", toJson env.header.moduleNames[idx.toNat]!.toString),
    ("line", toJson loc.selectionRange.pos.line), ("axioms", toJson (axioms.map Name.toString))]
  IO.println ("CLAIM " ++ record.compress)

macro "replay " id:str target:ident " : " claim:term : command => `(
  example : statementOf (@$target) = ($claim : Prop) := rfl
  run_cmd audit $id $(Lean.quote target.getId)
)

-- Supply the universe explicitly when comparing a polymorphic theorem.
macro "replay " id:str target:ident ".{" u:level "}" " : " claim:term : command => `(
  example : statementOf (@$target.{$u}) = ($claim : Prop) := rfl
  run_cmd audit $id $(Lean.quote target.getId)
)

macro "replay " id:str target:ident ".{" u:level "," v:level "}" " : " claim:term : command => `(
  example : statementOf (@$target.{$u,$v}) = ($claim : Prop) := rfl
  run_cmd audit $id $(Lean.quote target.getId)
)

macro "compare_definition " id:str " : " statement:term : command => `(
  example : $statement := rfl
  run_cmd IO.println ("DEFINITION " ++ $id)
)

macro "compare_proof " id:str " : " statement:term " := " proof:term : command => `(
  example : $statement := $proof
  run_cmd IO.println ("DEFINITION " ++ $id)
)

open Lean in
run_cmd do
  for mod in (← getEnv).header.moduleNames do
    if `NormalityChecker |>.isPrefixOf mod then IO.println s!"MODULE {mod}"

open NormalityChecker Filter MeasureTheory
open scoped Topology ENNReal
open Phase93Range Phase94Fourier Phase95Order Phase96Cost Phase97Depth Phase99PrintClosure

/-! These comparisons fix the meaning of interfaces shared by several claims. -/
compare_definition "radix-shift" :
  shift = fun (b : ℕ) (x : ℝ) (i : ℕ) => Int.fract ((b : ℝ) ^ i * x)

compare_definition "half-open-frequency" :
  frequency = fun (u : ℕ → ℝ) (a c : ℝ) (N : ℕ) =>
    ((Finset.range N).filter (fun i => a ≤ u i ∧ u i < c)).card / (N : ℝ)

compare_definition "star-discrepancy" :
  starDiscrepancy = fun (b : ℕ) (x : ℝ) (N : ℕ) =>
    sSup {d : ℝ | ∃ c : ℝ, 0 ≤ c ∧ c ≤ 1 ∧ d = |frequency (shift b x) 0 c N - c|}

compare_definition "extreme-discrepancy" :
  radixDiscrepancy = fun (b : ℕ) (x : ℝ) (N : ℕ) =>
    sSup {d : ℝ | ∃ a c : ℝ, 0 ≤ a ∧ a < c ∧ c ≤ 1 ∧
      d = |frequency (shift b x) a c N - (c - a)|}

compare_definition "absolute-normality" :
  AbsoluteNormal = fun x : ℝ => ∀ b : ℕ, 2 ≤ b → NormalIn b x

compare_definition "ordinary-first-failure" :
  firstBadBase = fun (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) =>
    sInf {B : ℕ∞ | ∃ b : ℕ, 2 ≤ b ∧ ε < D N b ∧ B = (b : ℕ∞)}

compare_definition "persistent-first-failure" :
  persistentFirstBadBase = fun (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) =>
    sInf {B : ℕ∞ | ∃ b : ℕ, 2 ≤ b ∧ (∃ M ≥ N, ε < D M b) ∧ B = (b : ℕ∞)}

compare_definition "admissible-list" :
  IsAdmissibleBaseList = fun L : ℕ → ℕ =>
    (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) ∧
    (∀ j : ℕ, 1 ≤ j → 2 ≤ L j)

compare_definition "fourier-tail" :
  fourierTail = fun (μ : Measure ℝ) (H : ℝ) =>
    sSup {r : ℝ | ∃ h : ℤ, h ≠ 0 ∧ H ≤ |(h : ℝ)| ∧ r = ‖Phase94Fourier.fourierCoeff μ h‖}

compare_definition "all-decay-constants" :
  PrintedSubexpTailDecay = fun μ : Measure ℝ =>
    ∀ A : ℝ, 0 < A → ∃ J : ℕ, 1 ≤ J ∧ ∀ H : ℕ, J ≤ H →
      fourierTail μ H ≤ Real.exp (-A * Real.sqrt (Real.log (H : ℝ)))

compare_definition "one-decay-constant" :
  PrintedFixedConstTailDecay = fun (μ : Measure ℝ) (A : ℝ) =>
    0 < A ∧ ∃ J : ℕ, 1 ≤ J ∧ ∀ H : ℕ, J ≤ H →
      fourierTail μ H ≤ Real.exp (-A * Real.sqrt (Real.log (H : ℝ)))

compare_definition "bernoulli-kl" :
  bernoulliKL = fun q p : ℝ =>
    q * Real.log (q / p) + (1 - q) * Real.log ((1 - q) / (1 - p))

compare_definition "bernoulli-rate" :
  bernoulliRateI = fun ε : ℝ =>
    sInf {v : ℝ | ∃ p : ℝ, 0 < p ∧ p < 1 - ε ∧ v = bernoulliKL (p + ε) p}

compare_definition "binary-rate" :
  binaryRateA = fun ε : ℝ => bernoulliRateI ε / Real.log 2

compare_proof "bit-length" :
  ∀ n : ℕ, bitLen n = if n = 0 then 0 else Nat.log2 n + 1
:= by
  intro n
  split
  · subst n
    rfl
  · exact (bitLen_spec_and_log2 (by omega : 0 < n)).2.2.2

compare_definition "log-range-per-observation" :
  scaledLogRange = fun (R : ℕ → ℕ∞) (N : ℕ) =>
    match R N with
    | ⊤ => ⊤
    | (n : ℕ) => ((Real.log (n : ℝ) / (N : ℝ) : ℝ) : EReal)

compare_definition "bits-per-observation" :
  scaledDescCost = fun (C : ℕ → ℕ∞) (N : ℕ) =>
    match C N with
    | ⊤ => ⊤
    | (c : ℕ) => (((c : ℝ) / (N : ℝ)) : EReal)

def decay (μ : Measure ℝ) : Prop :=
  ∀ A : ℝ, 0 < A → ∃ H : ℝ, 1 ≤ H ∧ ∀ h : ℤ, H ≤ |(h : ℝ)| →
    ‖Phase94Fourier.fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|))

def full (μ : Measure ℝ) (P : ℝ → Prop) : Prop :=
  ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧ ∀ x ∈ Ω, AbsoluteNormal x ∧ P x

def rate (ε : ℝ) (R : ℕ → ℕ∞) : Prop :=
  Tendsto (scaledLogRange R) atTop (𝓝 (bernoulliRateI ε : EReal))

def cost (ε : ℝ) (R : ℕ → ℕ∞) : Prop :=
  Tendsto (scaledDescCost R) atTop (𝓝 (binaryRateA ε : EReal))

def pays {U : DescriptionMachine} (lit : LiteralBranch U) (x ε : ℝ) (t : ℕ → ℕ) : Prop :=
  ∀ᶠ N : ℕ in atTop, ∀ F : ℕ,
    firstBadBase (fun M b => starDiscrepancy b x M) N ε = (F : ℕ∞) → lit.stepBound N F ≤ t N

def fourRanges (x : ℝ) : Prop :=
  ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
    rate ε (fun N => persistentExtremeBaseRange x N ε) ∧
    rate ε (fun N => extremeBaseRange x N ε) ∧
    rate ε (fun N => persistentStarBaseRange x N ε) ∧
    rate ε (fun N => starBaseRange x N ε)

replay "H-01" NormalityChecker.Phase98Upper.upperTaperTestHypothesis_of_lt :
  ∀ {ε r₁ r₂ : ℝ}, 0 < ε → ε < 1 → bernoulliRateI ε < r₂ → r₂ < r₁ →
    UpperTaperTestHypothesis ε r₁ r₂

replay "H-02" NormalityChecker.Phase98Headlines.ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ], decay μ → full μ fourRanges

replay "H-03" NormalityChecker.Phase98Headlines.ae_lebesgue_naturalOrder_twoSided_law :
  full (volume.restrict (Set.Ico 0 1)) fourRanges

replay "H-04" NormalityChecker.Phase98Headlines.ae_subexponential_orderFree_twoSided_trialIndex_law_uncond :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ], decay μ →
    ∀ L : ℕ → ℕ, (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) →
    (∀ j : ℕ, 1 ≤ j → 2 ≤ L j) →
    full μ fun x => ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
      rate ε (fun N => persistentExtremeTrialIndex L x N ε) ∧
      rate ε (fun N => extremeTrialIndex L x N ε) ∧
      rate ε (fun N => persistentStarTrialIndex L x N ε) ∧
      rate ε (fun N => starTrialIndex L x N ε)

replay "H-05" NormalityChecker.Phase98Headlines.ae_subexponential_plain_and_timed_descCost_twoSided_law_uncond :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ], decay μ →
    ∀ {U : DescriptionMachine} (lit : LiteralBranch U),
    full μ fun x => ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
      cost ε (fun N => plainPersistentExtremeCost U x N ε) ∧
      cost ε (fun N => plainExtremeCost U x N ε) ∧
      cost ε (fun N => plainPersistentStarCost U x N ε) ∧
      cost ε (fun N => plainStarCost U x N ε) ∧
      ∀ t : ℕ → ℕ, pays lit x ε t →
        cost ε (fun N => timedPersistentExtremeCost U t x N ε) ∧
        cost ε (fun N => timedExtremeCost U t x N ε) ∧
        cost ε (fun N => timedPersistentStarCost U t x N ε) ∧
        cost ε (fun N => timedStarCost U t x N ε)

def finiteRange (ε : ℝ) (R : ℕ → ℕ∞) : Prop :=
  rate ε R ∧ (∀ᶠ n in atTop, R n ≠ ⊤ ∧ 2 ≤ (R n).toNat) ∧
    Tendsto (fun n => Real.log ((R n).toNat : ℝ) / n) atTop (𝓝 (bernoulliRateI ε))

def consecutive (x : ℝ) : Prop :=
  ∀ ε ∈ Set.Ioo (0 : ℝ) 1, ∀ k : PrintedRangeKind,
    rate ε (fun N => printedBaseRange k x N ε) ∧
    (∀ᶠ N : ℕ in atTop, printedBaseRange k x N ε ≠ ⊤ ∧ 2 ≤ (printedBaseRange k x N ε).toNat) ∧
    Tendsto (fun N => Real.log ((printedBaseRange k x N ε).toNat : ℝ) / N)
      atTop (𝓝 (bernoulliRateI ε)) ∧
    rate ε (fun N => printedFirstBadBase k x N ε) ∧
    Tendsto (fun N => (bitLen (printedBaseRange k x N ε).toNat : ℝ) / N)
      atTop (𝓝 (binaryRateA ε))

replay "H-06" NormalityChecker.Phase99PrintClosure.baseRange_printed_consecutive_bases_law :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ], PrintedSubexpTailDecay μ → full μ consecutive

replay "H-07" NormalityChecker.Phase99PrintClosure.baseRange_printed_lebesgue_consecutive_bases_law :
  full (volume.restrict (Set.Ico 0 1)) consecutive

replay "H-08" NormalityChecker.Phase99PrintClosure.ae_subexponential_countable_admissible_lists_twoSided_law :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ], decay μ →
    ∀ L : ℕ → ℕ → ℕ, (∀ m, IsAdmissibleBaseList (L m)) →
    full μ fun x => ∀ m, ∀ ε ∈ Set.Ioo (0 : ℝ) 1, ∀ s : Phase97Depth.Scan,
      finiteRange ε (fun N => scanTrialIndex s (L m) x N ε)

def finiteCost (ε : ℝ) (R : ℕ → ℕ∞) : Prop := cost ε R ∧ (∀ᶠ n in atTop, R n ≠ ⊤)

replay "H-09" NormalityChecker.Phase99PrintClosure.ae_subexponential_concreteLiteralMachine_twoSided_law :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ], decay μ →
    full μ fun x => ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
      (∀ s, finiteCost ε (fun N => scanPlainDescCost concreteLiteralMachine s x N ε)) ∧
      (∀ (t : ℕ → ℕ) (C : ℝ), binaryRateA ε < C → (∀ᶠ N : ℕ in atTop, C * (N : ℝ) ≤ (t N : ℝ)) →
        ∀ s, finiteCost ε (fun N => scanTimedDescCost concreteLiteralMachine t s x N ε)) ∧
      (∀ (t : ℕ → ℕ) (C : ℝ), C < binaryRateA ε → (∀ᶠ N : ℕ in atTop, (t N : ℝ) ≤ C * (N : ℝ)) →
        ∀ᶠ N : ℕ in atTop, ∀ s, scanTimedDescCost concreteLiteralMachine t s x N ε = ⊤)

replay "H-10" NormalityChecker.Phase99PrintClosure.ae_subexponential_bitCapped_descCost_dichotomy :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ], decay μ →
    ∀ {U : DescriptionMachine} (lit : LiteralBranch U),
    full μ fun x => ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
      (∀ (B : ℕ → ℕ) (c : ℝ), binaryRateA ε < c → (∀ᶠ N : ℕ in atTop, c * (N : ℝ) ≤ (B N : ℝ)) →
        (∀ s, cost ε (fun N => bitCappedPlainDescCost U B s x N ε)) ∧
        ∀ t, pays lit x ε t → ∀ s, cost ε (fun N => bitCappedTimedDescCost U t B s x N ε)) ∧
      (∀ (B : ℕ → ℕ) (c : ℝ), c < binaryRateA ε → (∀ᶠ N : ℕ in atTop, (B N : ℝ) ≤ c * (N : ℝ)) →
        ∀ᶠ N : ℕ in atTop, ∀ s, bitCappedPlainDescCost U B s x N ε = ⊤ ∧
          ∀ t, bitCappedTimedDescCost U t B s x N ε = ⊤)

replay "H-11" NormalityChecker.Phase99PrintClosure.repeatedTrial_asymptotic_rate_conversion :
  ∀ {L : ℕ → ℕ}, (∀ j, 1 ≤ j → 2 ≤ L j) → ∀ (hu : HasUnboundedDistinctBases L)
    {s : Phase97Depth.Scan} {x ε : ℝ}, ε ∈ Set.Ioo (0 : ℝ) 1 →
    rate ε (fun N => scanTrialIndex s (dedupList L hu) x N ε) →
    let R := scaledLogRange (fun N => scanTrialIndex s L x N ε)
    let f := fun m => Real.log (distinctBaseCount L m : ℝ)
    (∀ u : ℝ, 0 < u → (∀ v : ℝ, u < v → ∀ᶠ m : ℕ in atTop, f m ≤ v * Real.log m) →
      ((bernoulliRateI ε / u : ℝ) : EReal) ≤ Filter.liminf R atTop) ∧
    ((∀ v : ℝ, 0 < v → ∀ᶠ m : ℕ in atTop, f m ≤ v * Real.log m) →
      Tendsto R atTop (𝓝 ⊤)) ∧
    (∀ u : ℝ, 0 < u → (∀ v : ℝ, 0 < v → v < u → ∀ᶠ m : ℕ in atTop, v * Real.log m ≤ f m) →
      Filter.limsup R atTop ≤ ((bernoulliRateI ε / u : ℝ) : EReal)) ∧
    (∀ θ : ℝ, 0 < θ → Tendsto (fun m => f m / Real.log m) atTop (𝓝 θ) →
      Tendsto R atTop (𝓝 ((bernoulliRateI ε / θ : ℝ) : EReal)))

open Phase98Quadratic Phase97Complexity

compare_definition "golden-ratio" :
  phi = (1 + Real.sqrt 5) / 2

replay "H-12" NormalityChecker.Phase98Quadratic.quadratic_irrational_discrepancy :
  ∀ {x : ℝ} {A : ℕ} {B C : ℤ}, 1 ≤ A → Irrational x → (A : ℝ) * x ^ 2 + B * x + C = 0 →
    ∃ t : ℤ, 3 ≤ t ∧ ∀ ε : ℝ, 0 < ε → ε < 1 / 2 → ∃ n : ℕ, ∀ N ≥ n,
      ∃ k : ℕ, 1 ≤ k ∧ 2 ≤ A * (traceSeq t k).toNat ∧
        ε < starDiscrepancy (A * (traceSeq t k).toNat) x N ∧
        ε < radixDiscrepancy (A * (traceSeq t k).toNat) x N

def capped (t : ℤ) (x : ℝ) (N : ℕ) : Prop :=
  let b := (traceSeq t (cappedIndex t N)).toNat
  2 ≤ b ∧ b ≤ 2 ^ N ∧ 7 / 16 < starDiscrepancy b x N ∧ 7 / 16 < radixDiscrepancy b x N ∧
    ∀ y : ℝ, |x - y| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N → AcceptsTwoGap N b y

replay "H-13" NormalityChecker.Phase98Quadratic.sqrt_two_capped :
  ∀ {N : ℕ}, 145 ≤ N → capped 6 (Real.sqrt 2) N

replay "H-14" NormalityChecker.Phase98Quadratic.phi_capped :
  ∀ {N : ℕ}, 113 ≤ N → capped 3 phi N

def half (x : ℝ) : Prop :=
  ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ 1 / 2 < starDiscrepancy b x N ∧
    1 / 2 < radixDiscrepancy b x N ∧
    ((N / 2 + 1 : ℕ) : ℝ) / N - 1 / (4 * N) < starDiscrepancy b x N

replay "H-15" NormalityChecker.Phase99StrictHalf.quadratic_irrational_strict_half :
  ∀ {x : ℝ} {A : ℕ} {B C : ℤ}, 1 ≤ A → Irrational x → (A : ℝ) * x ^ 2 + B * x + C = 0 →
    half x

replay "H-16" NormalityChecker.Phase99StrictHalf.sqrt_two_strict_half : half (Real.sqrt 2)
replay "H-17" NormalityChecker.Phase99StrictHalf.phi_strict_half : half phi

replay "H-18" NormalityChecker.Phase99Weyl.exists_small_fract_pow :
  ∀ {α : ℝ}, Irrational α → ∀ {d : ℕ}, 1 ≤ d → ∀ {w : ℝ}, 0 < w →
    ∃ q : ℕ, 1 ≤ q ∧ 0 < Int.fract (α * (q : ℝ) ^ d) ∧ Int.fract (α * (q : ℝ) ^ d) < w

def strict (x : ℝ) (N : ℕ) : Prop :=
  ∃ b : ℕ, 2 ≤ b ∧ 3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N

def near (x : ℝ) (N : ℕ) : Prop :=
  ∃ b : ℕ, 2 ≤ b ∧ 3 / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b x N

def steer (a : ℝ) (N q : ℕ) : Prop :=
  0 < Int.fract (a * (q : ℝ) ^ 4) ∧ Int.fract (a * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))

replay "H-19" NormalityChecker.Phase99Weyl.exists_gf715 :
  ∀ {x : ℝ}, Irrational x → ∀ {A N : ℕ}, 1 ≤ A → 1 ≤ N →
    ∃ q : ℕ, 1 ≤ q ∧ steer (-12 * (A : ℝ) ^ 4 * x) N q

replay "H-20" NormalityChecker.Phase99Mixed.NormNegOneUnitData.strict_three_quarters :
  ∀ {x : ℝ}, Phase99Mixed.NormNegOneUnitData x → Irrational x → ∀ {N : ℕ}, 5 ≤ N → strict x N

replay "H-21" NormalityChecker.Phase99Mixed.sqrt_two_strict_three_quarters :
  ∀ {N : ℕ}, 5 ≤ N → strict (Real.sqrt 2) N

replay "H-22" NormalityChecker.Phase99Mixed.phi_strict_three_quarters :
  ∀ {N : ℕ}, 5 ≤ N → strict phi N

open Phase99OppositeNorms AddMonoidAlgebra

compare_definition "paired-conjugation" :
  (fun c : ℝ × ℝ => pconjHom c) = fun c => (c.2, c.1)

compare_definition "order-membership" :
  InOrder = fun (τ : ℤ) (ω : ℝ) (c : ℝ × ℝ) =>
    ∃ a b : ℤ, c = (a + b * ω, a + b * ((τ : ℝ) - ω))

/-! Project every field, then supply the entire constructor explicitly. In particular,
the reverse implications cannot draw on a record or an extra steering hypothesis. -/
compare_proof "negative-unit-data" :
  ∀ x : ℝ, Nonempty (Phase99Mixed.NormNegOneUnitData x) ↔
    ∃ (A : ℕ) (y u : ℝ) (t : ℤ) (s : ℕ → ℤ),
      1 ≤ A ∧ 1 < u ∧ 1 ≤ t ∧ u - u⁻¹ = (t : ℝ) ∧
      ∀ n, (s n : ℝ) = A * (x * u ^ n + y * (-u⁻¹) ^ n)
:= by
  intro x
  constructor
  · rintro ⟨D⟩
    exact ⟨D.A, D.xbar, D.u, D.t₁, D.trAx, D.one_le_A, D.one_lt_u,
      D.one_le_t₁, D.unit_trace, D.trAx_eq⟩
  · rintro ⟨A, y, u, t, s, hA, hu, ht, trace, seq⟩
    exact ⟨@Phase99Mixed.NormNegOneUnitData.mk x A hA y u hu t ht trace s seq⟩

compare_proof "quadratic-unit-data" :
  ∀ x : ℝ, Nonempty (QuadraticUnitData x) ↔
    ∃ (A : ℕ) (y u : ℝ) (t : ℤ) (s : ℕ → ℤ),
      1 ≤ A ∧ 1 < u ∧ 3 ≤ t ∧ u + u⁻¹ = (t : ℝ) ∧
      ∀ n, (s n : ℝ) = A * (x * u ^ n + y * u⁻¹ ^ n)
:= by
  intro x
  constructor
  · rintro ⟨D⟩
    exact ⟨D.A, D.xbar, D.u, D.t₁, D.trAx, D.one_le_A, D.one_lt_u,
      D.three_le_t₁, D.unit_trace, D.trAx_eq⟩
  · rintro ⟨A, y, u, t, s, hA, hu, ht, trace, seq⟩
    exact ⟨@QuadraticUnitData.mk x A hA y u hu t ht trace s seq⟩

compare_proof "quadratic-order-data" :
  ∀ (x : ℝ) (D : QuadraticUnitData x), Nonempty (QuadraticOrderData D) ↔
    ∃ (τ ν : ℤ) (ω : ℝ), ω ^ 2 = τ * ω - ν ∧ 2 * ω ≠ (τ : ℝ) ∧
      InOrder τ ω (D.u, D.u⁻¹) ∧ InOrder τ ω (D.A * x, D.A * D.xbar)
:= by
  intro x D
  constructor
  · rintro ⟨O⟩
    exact ⟨O.τ, O.ν, O.ω, O.omega_sq, O.omega_nondeg, O.unit_inOrder, O.ax_inOrder⟩
  · rintro ⟨τ, ν, ω, sq, nd, unit, ax⟩
    exact ⟨@QuadraticOrderData.mk x D τ ν ω sq nd unit ax⟩

compare_proof "opposite-norm-data" :
  ∀ (x : ℝ) (D : QuadraticUnitData x) (O : QuadraticOrderData D),
    Nonempty (OppositeNormData O) ↔
      ∃ (α : ℝ × ℝ) (d : ℕ), 1 ≤ d ∧ InOrder O.τ O.ω α ∧
        α * pconjHom α = -(((d : ℤ) : ℝ × ℝ) ^ 2)
:= by
  intro x D O
  constructor
  · rintro ⟨W⟩
    exact ⟨W.α, W.d, W.one_le_d, W.alpha_inOrder, W.alpha_norm⟩
  · rintro ⟨α, d, hd, mem, norm⟩
    exact ⟨@OppositeNormData.mk x D O α d hd mem norm⟩

compare_proof "norm-negative-two-data" :
  ∀ (x : ℝ) (D : QuadraticUnitData x) (O : QuadraticOrderData D),
    Nonempty (NormNegTwoData O) ↔
      ∃ (t h : ℝ × ℝ) (d : ℕ), 1 ≤ d ∧ t * pconjHom t = -2 ∧
        t + h * pconjHom t = 0 ∧ h * pconjHom h = 1 ∧ 0 < h.1 ∧
        InOrder O.τ O.ω ((d : ℝ × ℝ) * t) ∧ InOrder O.τ O.ω ((d : ℝ × ℝ) * h)
:= by
  intro x D O
  constructor
  · rintro ⟨W⟩
    exact ⟨W.t, W.h, W.d, W.one_le_d, W.t_norm, W.h_lag, W.h_norm, W.h_pos,
      W.dt_inOrder, W.dh_inOrder⟩
  · rintro ⟨t, h, d, hd, tn, lag, hn, pos, dt, dh⟩
    exact ⟨@NormNegTwoData.mk x D O t h d hd tn lag hn pos dt dh⟩

replay "H-23" NormalityChecker.Phase99OppositeNorms.sqrt34_unsteered_discrepancy :
  ∀ {N : ℕ}, 2 ≤ N → near (Real.sqrt 34) N

replay "H-24" NormalityChecker.Phase99OppositeNorms.sqrt34_conditional_steered_five :
  ∀ {N q : ℕ}, 5 ≤ N → 1 ≤ q → steer (-7500 * Real.sqrt 34) N q → strict (Real.sqrt 34) N

replay "H-25" NormalityChecker.Phase99OppositeNorms.sqrt34_conditional_steered_three :
  ∀ {N q : ℕ}, 5 ≤ N → 1 ≤ q → steer (-972 * Real.sqrt 34) N q → strict (Real.sqrt 34) N

replay "H-26" NormalityChecker.Phase99OppositeNorms.searchFree_quartic_central_zero :
  ∀ {a c v : QuadPair}, a * pconjHom a = -v → c * pconjHom c = v →
    ((searchFreeInner a c ^ 2) * conjRev (searchFreeInner a c ^ 2)).coeff 0 = 0

replay "H-27" NormalityChecker.Phase99OppositeNorms.c1G_autocorrelation_of_div :
  ∀ {t : QuadPair}, t.1 * t.2 = -2 →
    let h : QuadPair := (-t.1 / t.2, -t.2 / t.1)
    c1G t h * conjRev (c1G t h) = single 2 h + single (-2) (pconjHom h)

replay "H-28" NormalityChecker.Phase99OppositeNorms.sqrt3_unsteered_discrepancy :
  ∀ {N : ℕ}, 2 ≤ N → near (Real.sqrt 3) N

replay "H-29" NormalityChecker.Phase99OppositeNorms.sqrt3_conditional_steered :
  ∀ {N q : ℕ}, 5 ≤ N → 1 ≤ q → steer (12 * Real.sqrt 3) N q → strict (Real.sqrt 3) N

replay "H-30" NormalityChecker.Phase99OppositeNorms.sqrt3_no_rational_norm_neg_one :
  ∀ p q r : ℤ, r ≠ 0 → p ^ 2 - 3 * q ^ 2 ≠ -r ^ 2

replay "H-31" NormalityChecker.Phase99OppositeNorms.sqrt34_no_norm_neg_one_unit :
  ∀ a b : ℤ, a ^ 2 - 34 * b ^ 2 ≠ -1

replay "H-32" NormalityChecker.Phase99Mixed.NormNegOneUnitData.unsteered :
  ∀ {x : ℝ}, Phase99Mixed.NormNegOneUnitData x → ∀ {N : ℕ}, 2 ≤ N → near x N

replay "H-33" NormalityChecker.Phase99PrintClosure.baseRange_printed_fixed_const_positive_lower_rate :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {A : ℝ}, PrintedFixedConstTailDecay μ A →
    full μ fun x => ∀ ε ∈ Set.Ioo (0 : ℝ) 1, ∀ k : PrintedRangeKind,
      (0 : EReal) < Filter.liminf (scaledLogRange (fun N => printedBaseRange k x N ε)) atTop

/-! Qualitative closures with no steering multiplier in the premise. The order-data
types govern the first two rows. The coordinate rows state their norm equations. -/
replay "H-34" NormalityChecker.Phase100Steering.oppositeNorm_strict :
  ∀ {x : ℝ} {U : QuadraticUnitData x} {O : QuadraticOrderData U},
    OppositeNormData O → Irrational x → ∀ {N : ℕ}, 5 ≤ N → strict x N

replay "H-35" NormalityChecker.Phase100Steering.normNegTwo_strict :
  ∀ {x : ℝ} {U : QuadraticUnitData x} {O : QuadraticOrderData U},
    NormNegTwoData O → Irrational x → ∀ {N : ℕ}, 5 ≤ N → strict x N

replay "H-36" NormalityChecker.Phase100Steering.sqrt34_strict :
  ∀ {N : ℕ}, 5 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
    3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 34) N

replay "H-37" NormalityChecker.Phase100Steering.sqrt34_strict_three :
  ∀ {N : ℕ}, 5 ≤ N → strict (Real.sqrt 34) N

example : statementOf (@Phase100Steering.sqrt34_strict) =
    statementOf (@Phase100Steering.sqrt34_strict_three) := rfl

replay "H-38" NormalityChecker.Phase100Steering.sqrt3_strict :
  ∀ {N : ℕ}, 5 ≤ N → strict (Real.sqrt 3) N

replay "H-39" NormalityChecker.Phase100Steering.quadratic_strict_of_norm_neg_one :
  ∀ {x : ℝ} {D A : ℕ} {m n : ℤ}, 2 ≤ D → ¬ IsSquare D → 1 ≤ A → n ≠ 0 →
    (A : ℝ) * x = (m : ℝ) + (n : ℝ) * Real.sqrt D →
    ∀ {a b d : ℤ}, 1 ≤ d → a ^ 2 - (D : ℤ) * b ^ 2 = -(d ^ 2) →
    ∀ {N : ℕ}, 5 ≤ N → strict x N

replay "H-40" NormalityChecker.Phase100Steering.quadratic_strict_of_norm_neg_two :
  ∀ {x : ℝ} {D A : ℕ} {m n : ℤ}, 2 ≤ D → ¬ IsSquare D → 1 ≤ A → n ≠ 0 →
    (A : ℝ) * x = (m : ℝ) + (n : ℝ) * Real.sqrt D →
    ∀ {p q r : ℤ}, 1 ≤ r → p ^ 2 - (D : ℤ) * q ^ 2 = -2 * r ^ 2 →
    ∀ {N : ℕ}, 5 ≤ N → strict x N

replay "H-41" NormalityChecker.Phase100Steering.sqrt_strict_of_norm_neg_one :
  ∀ {D : ℕ}, 2 ≤ D → ¬ IsSquare D →
    ∀ {a b d : ℤ}, 1 ≤ d → a ^ 2 - (D : ℤ) * b ^ 2 = -(d ^ 2) →
    ∀ {N : ℕ}, 5 ≤ N → strict (Real.sqrt D) N

replay "H-42" NormalityChecker.Phase100Steering.sqrt_strict_of_norm_neg_two :
  ∀ {D : ℕ}, 2 ≤ D → ¬ IsSquare D →
    ∀ {p q r : ℤ}, 1 ≤ r → p ^ 2 - (D : ℤ) * q ^ 2 = -2 * r ^ 2 →
    ∀ {N : ℕ}, 5 ≤ N → strict (Real.sqrt D) N

/-! Both inequalities and the numerical cap apply to the same base witness.
K is chosen before N. In the mixed case the extreme threshold is below 3/4. -/
def halfWithCap (x : ℝ) (K : ℕ) : Prop :=
  ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
    b ≤ 2 ^ (K * N * (Nat.clog 2 (N + 1) + 1)) ∧
    ((N / 2 + 1 : ℕ) : ℝ) / (N : ℝ) - 1 / (4 * (N : ℝ)) < starDiscrepancy b x N ∧
    1 / 2 < starDiscrepancy b x N

def nearWithCap (x : ℝ) (K : ℕ) : Prop :=
  ∀ N : ℕ, 2 ≤ N → ∃ b : ℕ, 2 ≤ b ∧ b ≤ 2 ^ (K * N ^ 2) ∧
    3 / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b x N

replay "H-43" NormalityChecker.Phase100QuadraticSize.quadratic_irrational_strict_half_bounded :
  ∀ {x : ℝ} {A : ℕ} {B C : ℤ}, 1 ≤ A → Irrational x →
    (A : ℝ) * x ^ 2 + (B : ℝ) * x + (C : ℝ) = 0 → ∃ K : ℕ, halfWithCap x K

replay "H-44" NormalityChecker.Phase100QuadraticSize.sqrt_two_strict_half_bounded :
  ∀ N : ℕ, 3 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
    b ≤ 2 ^ (24 * N * (Nat.clog 2 (N + 1) + 1)) ∧
    ((N / 2 + 1 : ℕ) : ℝ) / (N : ℝ) - 1 / (4 * (N : ℝ)) < starDiscrepancy b (Real.sqrt 2) N ∧
    1 / 2 < starDiscrepancy b (Real.sqrt 2) N

replay "H-45" NormalityChecker.Phase100QuadraticSize.phi_strict_half_bounded :
  halfWithCap ((1 + Real.sqrt 5) / 2) 60

replay "H-46" NormalityChecker.Phase100QuadraticSize.NormNegOneUnitData.unsteered_bounded :
  ∀ {x : ℝ}, Phase99Mixed.NormNegOneUnitData x → ∃ K : ℕ, nearWithCap x K

replay "H-47" NormalityChecker.Phase100QuadraticSize.sqrt_two_unsteered_three_quarters_bounded :
  nearWithCap (Real.sqrt 2) 13

replay "H-48" NormalityChecker.Phase100QuadraticSize.phi_unsteered_three_quarters_bounded :
  nearWithCap ((1 + Real.sqrt 5) / 2) 12

/-! Uniform quartic return and bit-length bounds. -/
compare_definition "real-fractional-part" :
  (fun t : ℝ => Int.fract t) = fun t : ℝ => t - (⌊t⌋ : ℝ)

compare_proof "binary-ceiling" :
  ∀ n e : ℕ, Nat.clog 2 n ≤ e ↔ n ≤ 2 ^ e
:= by
  intro n e
  exact Nat.clog_le_iff_le_pow (by decide : 1 < 2)

replay "H-49" NormalityChecker.Phase101.sqrt_two_bounded :
  ∃ K : ℕ, ∀ N : ℕ, 5 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
    bitLen b ≤ K * N ^ 2 * (1 + Nat.clog 2 (N + 1)) ∧
    3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 2) N

replay "H-50" NormalityChecker.Phase101.phi_bounded :
  ∃ K : ℕ, ∀ N : ℕ, 5 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
    bitLen b ≤ K * N ^ 2 * (1 + Nat.clog 2 (N + 1)) ∧
    3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b Phase98Quadratic.phi N

replay "H-51" NormalityChecker.Phase101.sqrt_two_return :
  ∃ C d : ℕ, ∀ N : ℕ, 1 ≤ N → ∃ q : ℕ, 1 ≤ q ∧ q ≤ C * N ^ d ∧
    0 < Int.fract (-12 * (Real.sqrt 2) * (q : ℝ) ^ 4) ∧
    Int.fract (-12 * (Real.sqrt 2) * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))

replay "H-52" NormalityChecker.Phase101.phi_return :
  ∃ C d : ℕ, ∀ N : ℕ, 1 ≤ N → ∃ q : ℕ, 1 ≤ q ∧ q ≤ C * N ^ d ∧
    0 < Int.fract (-12 * Phase98Quadratic.phi * (q : ℝ) ^ 4) ∧
    Int.fract (-12 * Phase98Quadratic.phi * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))

replay "H-53" NormalityChecker.Phase101.data_bounded :
  ∀ {x : ℝ}, Phase99Mixed.NormNegOneUnitData x → Irrational x →
    ∃ K : ℕ, ∀ N : ℕ, 5 ≤ N → ∃ b : ℕ, 2 ≤ b ∧
      bitLen b ≤ K * N ^ 2 * (1 + Nat.clog 2 (N + 1)) ∧
      3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N


section Critical
open Phase102Transfer Phase102Partners Phase102Trace Finset
open scoped Classical

compare_definition "natural-order" :
  naturalBaseList = fun j => j + 1

compare_definition "trial" :
  trialIndex = fun D L N ε =>
    sInf {v : ℕ∞ | ∃ j : ℕ, 1 ≤ j ∧ ε < D N (L j) ∧ v = j}

compare_definition "persistent-trial" :
  persistentTrialIndex = fun D L N ε =>
    sInf {v : ℕ∞ | ∃ j : ℕ, 1 ≤ j ∧ (∃ M ≥ N, ε < D M (L j)) ∧ v = j}

compare_definition "endpoint" :
  baseRange = fun D N ε =>
    sSup {v : ℕ∞ | 1 ≤ v ∧ ∀ b : ℕ, 2 ≤ b → (b : ℕ∞) ≤ v → D N b ≤ ε}

compare_definition "persistent-endpoint" :
  persistentBaseRange = fun D N ε =>
    sSup {v : ℕ∞ | 1 ≤ v ∧ ∀ M ≥ N, ∀ b : ℕ, 2 ≤ b → (b : ℕ∞) ≤ v → D M b ≤ ε}

compare_definition "extreme-prefix" :
  extremeFailure = fun (L : ℕ → ℕ) (q : ℚ) (N : ℕ) =>
    {x | ∃ i : ℕ, 1 ≤ i ∧ i ≤ ⌊Real.exp ((q : ℝ) * N)⌋₊ ∧
      1 / 2 < radixDiscrepancy (L i) x N}

compare_definition "star-prefix" :
  noStarFailure = fun (L : ℕ → ℕ) (q : ℚ) (N : ℕ) =>
    {x | ∀ i : ℕ, 1 ≤ i → i ≤ ⌈Real.exp ((q : ℝ) * N)⌉₊ →
      starDiscrepancy (L i) x N ≤ 1 / 2}

compare_definition "summable-majorant" :
  LowerInput = fun μ L => ∀ r : ℚ, 0 < (r : ℝ) → (r : ℝ) < bernoulliRateI (1 / 2) →
    ∃ w : ℕ → ℝ≥0∞, (∑' n, w n) ≠ ⊤ ∧ ∀ n, μ (extremeFailure L r n) ≤ w n

compare_definition "summable-star" :
  UpperInput = fun μ L => ∀ r : ℚ, bernoulliRateI (1 / 2) < (r : ℝ) →
    (∑' n, μ (noStarFailure L r n)) ≠ ⊤

def lowerHalf (R : ℕ → ℕ∞) : Prop :=
  (bernoulliRateI (1 / 2) : EReal) ≤ liminf (scaledLogRange R) atTop

def fourTrials (P : (ℕ → ℕ∞) → Prop) (L : ℕ → ℕ) (x : ℝ) : Prop :=
  P (fun n => persistentTrialIndex (fun m b => radixDiscrepancy b x m) L n (1 / 2)) ∧
  P (fun n => trialIndex (fun m b => radixDiscrepancy b x m) L n (1 / 2)) ∧
  P (fun n => persistentTrialIndex (fun m b => starDiscrepancy b x m) L n (1 / 2)) ∧
  P (fun n => trialIndex (fun m b => starDiscrepancy b x m) L n (1 / 2))

replay "H-54" NormalityChecker.Phase102Transfer.ae_four_lower :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (L : ℕ → ℕ),
    LowerInput μ L → ∀ᵐ x ∂μ, fourTrials lowerHalf L x

replay "H-55" NormalityChecker.Phase102Transfer.ae_four_limits :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (L : ℕ → ℕ),
    (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) →
    (∀ j : ℕ, 1 ≤ j → 2 ≤ L j) →
    LowerInput μ L → UpperInput μ L → ∀ᵐ x ∂μ, fourTrials (rate (1 / 2)) L x

replay "H-56" NormalityChecker.Phase102Transfer.ae_natural_four_limits :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ],
    LowerInput μ naturalBaseList → UpperInput μ naturalBaseList → ∀ᵐ x ∂μ,
    rate (1 / 2) (fun n => persistentBaseRange (fun m b => radixDiscrepancy b x m) n (1 / 2)) ∧
    rate (1 / 2) (fun n => baseRange (fun m b => radixDiscrepancy b x m) n (1 / 2)) ∧
    rate (1 / 2) (fun n => persistentBaseRange (fun m b => starDiscrepancy b x m) n (1 / 2)) ∧
    rate (1 / 2) (fun n => baseRange (fun m b => starDiscrepancy b x m) n (1 / 2))

compare_definition "rows" :
  freqBox = fun (n K : ℕ) => Fintype.piFinset (fun _ : Fin n => Icc (-(K : ℤ)) (K : ℤ))

compare_definition "row-value" :
  shiftedRadixFreq = fun (r m b : ℕ) (v : Fin m → ℤ) => ∑ i : Fin m, v i * (b : ℤ) ^ (r + i.val)

compare_definition "near-cancellation" :
  IsExceptional = fun (N K H b c : ℕ) =>
    ∃ d : ℕ, 2 ≤ d ∧ d < N ∧
      ∃ u ∈ (freqBox (d - 1) K).erase 0, ∃ v ∈ (freqBox (d - 1) K).erase 0,
        (∃ i : Fin (d - 1), 2 + i.val = d ∧ (u i ≠ 0 ∨ v i ≠ 0)) ∧
        |shiftedRadixFreq 2 (d - 1) b u + shiftedRadixFreq 2 (d - 1) c v| < (H : ℤ) ^ (d - 1)

compare_definition "ordered-pairs" :
  exceptionalPairs = fun N K H B => (B ×ˢ B).filter (fun z => IsExceptional N K H z.1 z.2)

replay "H-57" NormalityChecker.Phase102Partners.card_exceptionalPairs_le :
  ∀ {N K H : ℕ}, 1 ≤ K → 4 * K + 2 ≤ H →
    ∀ B : Finset ℕ, (∀ b ∈ B, H ≤ b) →
    (exceptionalPairs N K H B).card ≤ 2 * (1 + 32 * K) * K ^ 2 * N ^ 2 * B.card

open AddMonoidAlgebra in
compare_definition "five-terms" :
  Phase102Trace.h = fun t : ℤ =>
    (single 0 1 + single t 2 + single (2*t) 2 + single (3*t) (-2) + single (4*t) 1 :
      AddMonoidAlgebra (ZMod 7) ℤ)

compare_definition "autocorrelation" :
  Phase102Trace.A = Phase102Trace.h 1 * Phase102Trace.h (-1)

compare_proof "cartier-progression" :
  ∀ (r : ℤ) (f : Laurent) (j : ℤ), (cartier r f).coeff j = f.coeff (7 * j + r)
:= by
  intro r f j
  exact Finsupp.comapDomain_apply _ _ _ _

compare_proof "least-significant-first" :
  ∀ (r s : ℤ) (f : Laurent) (i : ℤ),
    (cartier s (cartier r f)).coeff i = f.coeff (7 * (7 * i + s) + r)
:= by
  intro r s f i
  rw [coeff_cartier, coeff_cartier]

replay "H-58" NormalityChecker.Phase102Trace.odd_constant_term :
  ∀ n : ℕ, Odd n → (Phase102Trace.A ^ n).coeff 0 = 0

replay "H-59" NormalityChecker.Phase102Trace.cartier_mul_pow :
  ∀ (r : ℤ) (f g : AddMonoidAlgebra (ZMod 7) ℤ), cartier r (f * g ^ 7) = cartier r f * g

replay "H-60" NormalityChecker.Phase102.resolution_budget :
  ∀ (N d L : ℕ) (step : ℕ → ℝ) (B : ℝ), d ≤ N → 0 ≤ B → L * B ≤ Real.sqrt N →
    1 ≤ d → (∀ j ∈ range L, step j ≤ d ∧ step j ≤ N * (1 / 2 : ℝ) ^ j + B) →
    10 * (d : ℝ) + ∑ j ∈ range L, step j ≤ 15 * Real.sqrt ((N : ℝ) * d)

compare_definition "symmetric-window" :
  symFreqs = fun (k : ℕ) => Icc (-(k : ℤ)) (k : ℤ)

compare_definition "character-integral" :
  Phase94Fourier.fourierCoeff = fun μ (k : ℤ) =>
    ∫ x, Complex.exp (2 * Real.pi * Complex.I * ((-(k : ℝ) * x : ℝ) : ℂ)) ∂μ

replay "H-61" NormalityChecker.Phase102.critical_layer :
  ∀ {ι : Type} [Fintype ι] [DecidableEq ι] (μ : Measure ℝ) (N K d : ℕ)
    (t l : ι → ℕ) (a : ι → ℤ → ℂ) (k : (ι → ℤ) → ℤ) (S : Finset (ι → ℤ))
    (C H : ℝ), 0 ≤ C →
    (∀ m : ℤ, H ≤ |(m : ℝ)| → ‖Phase94Fourier.fourierCoeff μ m‖ ≤
      C * Real.exp (-100 * Real.sqrt (Real.log |(m : ℝ)|))) →
    H ≤ Real.exp ((N : ℝ) * d / 16) →
    (∀ v ∈ S, Real.exp ((N : ℝ) * d / 16) ≤ |(k v : ℝ)|) →
    (∀ v ∈ S, ∀ i, |v i| ≤ (K : ℤ) ∧ (d < t i → v i = 0)) →
    (∀ i, ∑ j ∈ symFreqs K, ‖a i j‖ ≤ (2 : ℝ) ^ l i * ‖a i 0‖) →
    (((∑ i, if t i ≤ d then l i else 0 : ℕ) : ℝ) ≤ 30 * Real.sqrt ((N : ℝ) * d)) →
    ‖∑ v ∈ S, Phase94Fourier.fourierCoeff μ (k v) * ∏ i, a i (v i)‖ ≤
      C * Real.exp (-4 * Real.sqrt ((N : ℝ) * d)) * ∏ i, ‖a i 0‖

replay "H-62" NormalityChecker.Phase102.sharp_budget :
  ∀ (N d L : ℕ) (a : ℕ → ℝ) (B : ℝ), d ≤ N → 1 ≤ d →
    (L : ℝ) * B ≤ 3/80 * Real.sqrt N →
    (∀ j ∈ range L, a j ≤ (d : ℝ) ∧ a j ≤ 25/32 * (1/2 : ℝ)^j * (N : ℝ) + B) →
    0 ≤ B → 5 * (d : ℝ) + ∑ j ∈ range L, a j ≤ 33/5 * Real.sqrt ((N : ℝ)*d)

replay "H-63" NormalityChecker.Phase102.sharp_layer :
  ∀ {ι : Type} [Fintype ι] [DecidableEq ι] (μ : Measure ℝ) (N K d : ℕ)
    (t l : ι → ℕ) (a : ι → ℤ → ℂ) (k : (ι → ℤ) → ℤ) (S : Finset (ι → ℤ))
    (C H γ : ℝ), 0 ≤ C →
    (∀ m : ℤ, H ≤ |(m : ℝ)| → ‖Phase94Fourier.fourierCoeff μ m‖ ≤
      C * Real.exp (-13 * Real.sqrt (Real.log |(m : ℝ)|))) →
    H ≤ Real.exp (γ * ((N : ℝ)*d)) →
    (∀ v ∈ S, Real.exp (γ * ((N : ℝ)*d)) ≤ |(k v : ℝ)|) →
    (∀ v ∈ S, ∀ i, |v i| ≤ (K : ℤ) ∧ (d < t i → v i = 0)) →
    (∀ i, ∑ j ∈ symFreqs K, ‖a i j‖ ≤ (2 : ℝ)^l i * ‖a i 0‖) →
    ((γ = 6/25 ∧ ((∑ i, if t i ≤ d then l i else 0 : ℕ) : ℝ) ≤ 43/5 * Real.sqrt ((N : ℝ)*d)) ∨
     (γ = 1/2 ∧ ((∑ i, if t i ≤ d then l i else 0 : ℕ) : ℝ) ≤ 66/5 * Real.sqrt ((N : ℝ)*d))) →
    ‖∑ v ∈ S, Phase94Fourier.fourierCoeff μ (k v) * ∏ i, a i (v i)‖ ≤
      C * Real.exp (-(1/40) * Real.sqrt ((N : ℝ)*d)) * ∏ i, ‖a i 0‖

end Critical

section Flags
universe uFlag
open Phase103 Finset
open scoped Classical

/- The grid, the common translation and the enlarged closed supports. -/
compare_definition "dyadic-row" :
  Row = fun n l : ℕ => Fin n → Fin (2 ^ l)

compare_definition "mesh" :
  Phase103.radius = fun l : ℕ => 1 / (2 : ℝ)^l

compare_proof "last-level" :
  ∀ N l : ℕ, terminal N ≤ l ↔ N^10 ≤ 2^l
:= by
  intro N l
  exact Nat.clog_le_iff_le_pow (by decide : 1 < 2)

compare_definition "arc-cut" :
  cut = fun (v θ : ℝ) (l : ℕ) => ⌈(v - θ) * (2 : ℝ)^l⌉₊

compare_definition "translated-center" :
  @gridCenter = fun {l : ℕ} (θ : ℝ) (j : Fin (2^l)) => θ + j.val * Phase103.radius l

compare_definition "closed-support" :
  @gridSupport = fun {l : ℕ} (θ ε : ℝ) (j : Grid l) =>
    Set.Icc (gridCenter θ j - Phase103.radius l - ε) (gridCenter θ j + Phase103.radius l + ε)

compare_definition "rotated-arc" :
  arcHit = fun v z : ℝ => Int.fract z ∈ Set.Ico 0 v

compare_definition "possible-hit" :
  @possible = fun {l : ℕ} (m : ℕ) (j : Grid l) => j.val ≤ m ∨ j.val + 1 = 2^l

compare_definition "certain-hit" :
  @certain = fun {l : ℕ} (m : ℕ) (j : Grid l) => 0 < j.val ∧ j.val + 1 < m

compare_definition "ambiguous-hit" :
  @active = fun {l : ℕ} (m : ℕ) (j : Grid l) => possible m j ∧ ¬ certain m j

compare_definition "valid-translation" :
  represents = fun (N : ℕ) (v θ : ℝ) =>
    let ε := 1 / (N : ℝ)^12
    let r := Phase103.radius (terminal N)
    ε < θ ∧ θ < r - ε ∧ (∀ j : ℤ, ε < |v - (θ + j * r)|) ∧
    ∀ l ≤ terminal N, ∀ x : Grid l,
      (possible (cut v θ l) x ↔ ∃ z ∈ gridSupport θ ε x, arcHit v z) ∧
      (certain (cut v θ l) x ↔ ∀ z ∈ gridSupport θ ε x, arcHit v z) ∧
      (active (cut v θ l) x ↔ (∃ z ∈ gridSupport θ ε x, arcHit v z) ∧
        ∃ z ∈ gridSupport θ ε x, ¬ arcHit v z)

compare_definition "possible-count" :
  @hits = fun {n l : ℕ} (m : ℕ) (x : Row n l) => (univ.filter fun i => possible m (x i)).card

compare_definition "certain-count" :
  @sure = fun {n l : ℕ} (m : ℕ) (x : Row n l) => (univ.filter fun i => certain m (x i)).card

compare_definition "active-count" :
  @pending = fun {n l : ℕ} (m : ℕ) (x : Row n l) => (univ.filter fun i => active m (x i)).card

compare_definition "active-budget" :
  threshold = fun N D l : ℕ => (D : ℝ) * (N * Phase103.radius l + Real.log N)

/- Separate unnormalized refinement scalars from transition probabilities. -/
compare_definition "periodic-tent" :
  hat = fun r u : ℝ => max 0 (1 - |u - (round u : ℝ)| / r)

compare_definition "grid-tent" :
  gridHat = fun (l : ℕ) (j : Grid l) (t : ℝ) =>
    hat (Phase103.radius l) (t - j.val * Phase103.radius l)

compare_definition "translated-integral" :
  @hatIntegral = fun {l : ℕ} (θ : ℝ) (j : Grid l) =>
    ∫ u in (0 : ℝ)..1, gridHat l j (u - θ)

compare_definition "refinement-scalars" :
  @refineCoeff = fun {l : ℕ} (x : Grid l) (y : Grid (l+1)) =>
    (if y.val = 2*x.val then (1 : ℝ) else 0) +
    (if y.val = 2*x.val + 1 then 1/2 else 0) +
    (if y.val + 1 = 2*x.val ∨ (x.val = 0 ∧ y.val + 1 = 2^(l+1)) then 1/2 else 0)

compare_definition "child-probabilities" :
  @child = fun {l : ℕ} (x : Grid l) (y : Grid (l+1)) =>
    (if y.val = 2*x.val then (1/2 : ℝ) else 0) +
    (if y.val = 2*x.val + 1 then 1/4 else 0) +
    (if y.val + 1 = 2*x.val ∨ (x.val = 0 ∧ y.val + 1 = 2^(l+1)) then 1/4 else 0)

compare_definition "frozen-scalar" :
  @leafCoeff = fun {l : ℕ} (m : ℕ) (x : Grid l) (y : Grid (l+1)) =>
    if active m x then refineCoeff x y else if y.val = 2*x.val then 1 else 0

compare_definition "adaptive-transition" :
  @adaptive = fun {l : ℕ} (m : ℕ) (x : Grid l) (y : Grid (l+1)) =>
    if active m x then child x y else if y.val = 2*x.val then 1 else 0

compare_definition "integral-ratio" :
  @integratedStep = fun {l : ℕ} (θ : ℝ) (m : ℕ) (x : Grid l) (y : Grid (l+1)) =>
    if active m x then refineCoeff x y * hatIntegral θ y / hatIntegral θ x
    else if y.val = 2*x.val then 1 else 0

/- The base and successor equations specify both recursions on all inputs. -/
compare_proof "terminal-leaf" :
  ∀ {n : ℕ} (θ : ℝ) (m : ℕ → ℕ) (h D l : ℕ) (x : Row n l) (I : Fin n → ℝ),
    leafProducts θ m h D 0 l x I = 0
:= by
  intros
  rfl

compare_proof "leaf-step" :
  ∀ {n : ℕ} (θ : ℝ) (m : ℕ → ℕ) (h D k l : ℕ) (x : Row n l) (I : Fin n → ℝ),
    leafProducts θ m h D (k+1) l x I =
      if hits (m l) x < h ∨ h ≤ sure (m l) x then 0
      else if threshold (n+2) D l < (pending (m l) x : ℝ) then ∏ i, I i
      else ∑ y : Row n (l+1), (∏ i, leafCoeff (m l) (x i) (y i)) *
        leafProducts θ m h D k (l+1) y
          (fun i => if active (m l) (x i) then hatIntegral θ (y i) else I i)
:= by
  intros
  rfl

compare_definition "integrated-flags" :
  weightedFlags = fun (n a h D : ℕ) (v θ : ℝ) =>
    ∑ x : Row n a, leafProducts θ (cut v θ) h D (terminal (n+2) - a) a x
      (fun i => hatIntegral θ (x i))

compare_proof "terminal-stop" :
  ∀ {n : ℕ} (m : ℕ → ℕ) (h D : ℕ) (full : Bool) (l : ℕ) (x : Row n l),
    stopped m h D full 0 l x = 0
:= by
  intros
  rfl

compare_proof "stopping-step" :
  ∀ {n : ℕ} (m : ℕ → ℕ) (h D : ℕ) (full : Bool) (k l : ℕ) (x : Row n l),
    stopped m h D full (k+1) l x =
      if hits (m l) x < h ∨ h ≤ sure (m l) x then 0
      else if threshold (n+2) D l < (pending (m l) x : ℝ) then 1
      else ∑ y : Row n (l+1),
        (∏ i, if full then child (x i) (y i) else adaptive (m l) (x i) (y i)) *
          stopped m h D full k (l+1) y
:= by
  intros
  rfl

compare_definition "uniform-row" :
  @Phase103.uniform = fun {n l : ℕ} (f : Row n l → ℝ) => Phase103.radius l ^ n * ∑ x, f x

compare_definition "stopped-mass" :
  flagMass = fun (n a k : ℕ) (m : ℕ → ℕ) (h D : ℕ) =>
    Phase103.uniform (n := n) (stopped m h D false k a)

compare_definition "level-event" :
  @flagEvent = fun {n l : ℕ} (m h D : ℕ) (x : Row n l) =>
    h ≤ hits m x ∧ threshold (n+2) D l < (pending m x : ℝ)

compare_definition "level-mass" :
  levelMass = fun n l m h D : ℕ =>
    Phase103.uniform (fun x : Row n l => if flagEvent m h D x then 1 else 0)

compare_definition "forcing-threshold" :
  forcing = fun (n : ℕ) (p : ℝ) => ⌊((n : ℝ) + 2) * (p + 1/2)⌋₊ + 1

compare_definition "covering-threshold" :
  covering = fun (n : ℕ) (v : ℝ) => ⌈((n : ℝ) + 2) * (v + 1/2) - 4⌉₊

compare_definition "binomial-tail" :
  binMass = fun (n h : ℕ) (p : ℝ) =>
    ∑ k ∈ Icc h n, (n.choose k : ℝ) * p^k * (1 - p)^(n-k)

replay "H-64" NormalityChecker.Phase103.forcing_flags :
  ∃ p : ℝ, 5/16 ≤ p ∧ p ≤ 1/3 ∧ bernoulliKL (p + 1/2) p = bernoulliRateI (1/2) ∧
    ∀ n : ℕ, 100 ≤ n → ∃ θ : ℝ, represents (n+2) p θ ∧
      weightedFlags n 5 (forcing n p) 25 p θ * ((n : ℝ) + 2)^18 ≤
        10 * binMass n (forcing n p) p ∧
      weightedFlags n 5 (forcing n p) 25 p θ * ((n : ℝ) + 2)^24 ≤
        10 * Real.exp (28/3 - ((n : ℝ) + 2) * bernoulliRateI (1/2))

replay "H-65" NormalityChecker.Phase103.covering_flags :
  ∀ n : ℕ, 100 ≤ n → ∀ v : ℝ, 0 < v → v < 1 → ∃ θ : ℝ, represents (n+2) v θ ∧
    weightedFlags n 7 (covering n v) 100 v θ * ((n : ℝ) + 2)^99 ≤
      10 * Real.exp (28/3 - ((n : ℝ) + 2) * bernoulliRateI (1/2))

replay "H-66" NormalityChecker.Phase103.leafProducts_eq_flagMass :
  ∀ (n a k h D : ℕ) {v θ : ℝ}, 1 ≤ a → v ≤ 1 → 0 ≤ θ →
    (∑ x : Row n a, leafProducts θ (cut v θ) h D k a x (fun i => hatIntegral θ (x i))) =
      flagMass n a k (cut v θ) h D

replay "H-67" NormalityChecker.Phase103.stopped_eq_full :
  ∀ {n l : ℕ} (m : ℕ → ℕ), (∀ j, m j ≤ 2^j ∧ m (j+1) ≤ 2*m j ∧ 2*m j ≤ m (j+1) + 1) →
    ∀ (h D k : ℕ) (x : Row n l), stopped m h D false k l x = stopped m h D true k l x

replay "H-68" NormalityChecker.Phase103.uniform_child :
  ∀ {n l : ℕ} (f : Row n (l+1) → ℝ),
    Phase103.uniform (fun x : Row n l => ∑ y : Row n (l+1), (∏ i, child (x i) (y i)) * f y) =
      Phase103.uniform f

replay "H-69" NormalityChecker.Phase103.binMass_terminal_comparison :
  ∀ (n h : ℕ) {p q : ℝ}, 5/16 ≤ p → p ≤ 1/3 → |q - p| ≤ 8 / ((n : ℝ) + 2)^10 →
    Real.exp (-(32 / ((n : ℝ) + 2)^9)) * binMass n h p ≤ binMass n h q ∧
    binMass n h q ≤ Real.exp (32 / ((n : ℝ) + 2)^9) * binMass n h p

/- Keep the forcing threshold fixed under both erosion and enlargement. -/
compare_proof "fixed-terminal-threshold" :
  ∀ (n : ℕ) {p q : ℝ}, 5/16 ≤ p → p ≤ 1/3 → |q - p| ≤ 8 / ((n : ℝ) + 2)^10 →
    Real.exp (-(32 / ((n : ℝ) + 2)^9)) * binMass n (forcing n p) p ≤ binMass n (forcing n p) q ∧
    binMass n (forcing n p) q ≤ Real.exp (32 / ((n : ℝ) + 2)^9) * binMass n (forcing n p) p
:= by
  intro n p q
  exact binMass_terminal_comparison n (forcing n p)

replay "H-70" NormalityChecker.Phase103.parameter_layer :
  ∀ {ι : Type} [Fintype ι] [DecidableEq ι] (μ : Measure ℝ) (N K T : ℕ)
    (t l : ι → ℕ) (a : ι → ℤ → ℂ) (k : (ι → ℤ) → ℤ) (S : Finset (ι → ℤ))
    (C H γ c B δ : ℝ), 0 ≤ C → 0 ≤ γ → 0 ≤ c → B * Real.log 2 + δ ≤ c * Real.sqrt γ →
    (∀ m : ℤ, H ≤ |(m : ℝ)| → ‖Phase94Fourier.fourierCoeff μ m‖ ≤
      C * Real.exp (-c * Real.sqrt (Real.log |(m : ℝ)|))) →
    H ≤ Real.exp (γ * ((N : ℝ)*T)) →
    (∀ v ∈ S, Real.exp (γ * ((N : ℝ)*T)) ≤ |(k v : ℝ)|) →
    (∀ v ∈ S, ∀ i, |v i| ≤ (K : ℤ) ∧ (T < t i → v i = 0)) →
    (∀ i, ∑ j ∈ symFreqs K, ‖a i j‖ ≤ (2 : ℝ)^l i * ‖a i 0‖) →
    (((∑ i, if t i ≤ T then l i else 0 : ℕ) : ℝ) ≤ B * Real.sqrt ((N : ℝ)*T)) →
    ‖∑ v ∈ S, Phase94Fourier.fourierCoeff μ (k v) * ∏ i, a i (v i)‖ ≤
      C * Real.exp (-δ * Real.sqrt ((N : ℝ)*T)) * ∏ i, ‖a i 0‖

replay "H-71" NormalityChecker.Phase103.hatIntegral_eq :
  ∀ {l : ℕ}, 1 ≤ l → ∀ (θ : ℝ) (x : Grid l), hatIntegral θ x = Phase103.radius l

replay "H-72" NormalityChecker.Phase103.gridHat_partition :
  ∀ {l : ℕ}, 1 ≤ l → ∀ θ t : ℝ, ∑ x : Grid l, gridHat l x (t - θ) = 1

replay "H-73" NormalityChecker.Phase103.gridHat_refine :
  ∀ {l : ℕ}, 1 ≤ l → ∀ (x : Grid l) (t : ℝ),
    gridHat l x t = ∑ y : Grid (l+1), refineCoeff x y * gridHat (l+1) y t

replay "H-74" NormalityChecker.Phase103.cut_consistent :
  ∀ {v θ : ℝ}, v ≤ 1 → 0 ≤ θ → ∀ l : ℕ, cut v θ l ≤ 2^l ∧
    cut v θ (l+1) ≤ 2 * cut v θ l ∧ 2 * cut v θ l ≤ cut v θ (l+1) + 1

replay "H-75" NormalityChecker.Phase103.flag_le_levels :
  ∀ (n a k h D : ℕ) (m : ℕ → ℕ), (∀ l, m l ≤ 2^l ∧ m (l+1) ≤ 2*m l ∧ 2*m l ≤ m (l+1) + 1) →
    flagMass n a k m h D ≤ ∑ j ∈ range k, levelMass n (a+j) (m (a+j)) h D

replay "H-76" NormalityChecker.Phase103.level_cost :
  ∀ (n l h D : ℕ) (p θ t : ℝ), 0 ≤ p → 0 ≤ θ → 0 ≤ t →
    3 * (Real.exp t - 1) + 4 * (Real.exp 1 - 1) * Real.exp t ≤ D * (1 + p * (Real.exp t - 1)) →
    levelMass n l (cut p θ l) h D * ((n : ℝ) + 2)^D * Real.exp (t*h) ≤ (1 + p * (Real.exp t - 1))^n

replay "H-77" NormalityChecker.Phase103.optimal_tilt :
  ∃ p t : ℝ, 5/16 ≤ p ∧ p ≤ 1/3 ∧ 0 ≤ t ∧ t ≤ 7/3 ∧ Real.exp t ≤ 10 ∧
    Real.exp t - 1 = t * (1 + p * (Real.exp t - 1)) ∧
    p * Real.exp t = (p + 1/2) * (1 + p * (Real.exp t - 1)) ∧
    bernoulliRateI (1/2) = t * (p + 1/2) - Real.log (1 + p * (Real.exp t - 1)) ∧
    ∀ v : ℝ, 0 ≤ v → v ≤ 1 →
      bernoulliRateI (1/2) ≤ t * (v + 1/2) - Real.log (1 + v * (Real.exp t - 1))

replay "H-78" NormalityChecker.Phase103.mass_cost :
  ∀ (n a h D : ℕ) (p θ t : ℝ), 0 ≤ p → p ≤ 1 → 0 ≤ θ → 0 ≤ t →
    3 * (Real.exp t - 1) + 4 * (Real.exp 1 - 1) * Real.exp t ≤ D * (1 + p * (Real.exp t - 1)) →
    flagMass n a (terminal (n+2) - a) (cut p θ) h D * ((n : ℝ) + 2)^D * Real.exp (t*h) ≤
      10 * ((n : ℝ) + 2) * (1 + p * (Real.exp t - 1))^n

replay "H-79" NormalityChecker.Phase103.integratedStep_eq :
  ∀ {l : ℕ}, 1 ≤ l → ∀ (θ : ℝ) (m : ℕ) (x : Grid l) (y : Grid (l+1)),
    integratedStep θ m x y = adaptive m x y

compare_definition "orbit-frequencies" :
  @orbitFreq = fun {ι : Type} [Fintype ι] (b i : ι → ℕ) (h : ι → ℤ) =>
    ∑ j, h j * (b j : ℤ) ^ i j

compare_definition "last-budget-time" :
  @lastTime = fun {ι : Type} [Fintype ι] (t : ι → ℕ) (h : ι → ℤ) =>
    (univ.filter fun i => h i ≠ 0).sup t

compare_definition "finite-polynomial" :
  Phase94Fourier.trigPoly = fun (K : ℕ) (c : ℤ → ℂ) (x : ℝ) =>
    ∑ j ∈ symFreqs K, c j * phase ((j : ℝ) * x)

replay "H-80" NormalityChecker.Phase103.norm_integral_shifted_orbit_sub_const_le :
  ∀ {ι : Type} [Fintype ι] [DecidableEq ι] (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (N K : ℕ) (b t l : ι → ℕ) (a : ι → ℤ → ℂ) (C H γ : ℝ), 0 ≤ C →
    (∀ h : ℤ, H ≤ |(h : ℝ)| → ‖Phase94Fourier.fourierCoeff μ h‖ ≤
      C * Real.exp (-13 * Real.sqrt (Real.log |(h : ℝ)|))) →
    (∀ d ∈ univ.image t, H ≤ Real.exp (γ * ((N : ℝ)*d))) →
    (∀ i, ∑ j ∈ symFreqs K, ‖a i j‖ ≤ (2 : ℝ)^l i * ‖a i 0‖) →
    (∀ d ∈ univ.image t,
      (γ = 6/25 ∧ ((∑ i, if t i ≤ d then l i else 0 : ℕ) : ℝ) ≤
        43/5 * Real.sqrt ((N : ℝ)*d)) ∨
      (γ = 1/2 ∧ ((∑ i, if t i ≤ d then l i else 0 : ℕ) : ℝ) ≤
        66/5 * Real.sqrt ((N : ℝ)*d))) →
    (∀ h : ι → ℤ, h ≠ 0 → (∀ i, |h i| ≤ (K : ℤ)) →
      Real.exp (γ * ((N : ℝ) * lastTime t h)) ≤ |(orbitFreq b (fun i => t i + 1) h : ℝ)|) →
    ‖(∫ x, ∏ i, Phase94Fourier.trigPoly K (a i) ((b i : ℝ) ^ (t i + 1) * x) ∂μ) -
      ∏ i, a i 0‖ ≤
      (∑ d ∈ univ.image t, C * Real.exp (-(1/40) * Real.sqrt ((N : ℝ)*d))) * ∏ i, ‖a i 0‖

replay "H-81" NormalityChecker.Phase103.measureReal_no_success_le.{uFlag} :
  ∀ {Ω : Type uFlag} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    {N K H : ℕ}, 1 ≤ K → 4*K+2 ≤ H → ∀ B : Finset ℕ, B.Nonempty →
    (∀ b ∈ B, H ≤ b) → ∀ E : ℕ → Set Ω, (∀ b ∈ B, MeasurableSet (E b)) →
    ∀ {a δ : ℝ}, 0 < a → 0 ≤ δ → δ ≤ 1/2 →
    (∀ b ∈ B, a * (1 - δ) ≤ μ.real (E b) ∧ μ.real (E b) ≤ a * (1 + δ)) →
    (∀ b ∈ B, ∀ c ∈ B, b ≠ c → (b,c) ∉ Phase102Partners.exceptionalPairs N K H B →
      μ.real (E b ∩ E c) ≤ a ^ 2 * (1 + δ)) →
    μ.real {x | ∀ b ∈ B, x ∉ E b} ≤
      3 * δ + (3/2 : ℝ) * (1 + 2 * (1 + 32 * (K : ℝ)) * (K : ℝ)^2 * (N : ℝ)^2) /
        ((B.card : ℝ) * a)

end Flags

section Brackets
open Phase103 Phase104 Phase102Transfer Finset
open scoped Classical

/- Every site remembers its own level, even after the row labels advance. -/
compare_definition "box-sites" :
  Box = fun n => Fin n → Σ l : ℕ, Fin (2^l)

compare_definition "initial-sites" :
  @rootBox = fun {n l : ℕ} (x : Row n l) (i : Fin n) => ⟨l, x i⟩

compare_definition "retained-sites" :
  @nextBox = fun {n l : ℕ} (m : ℕ) (x : Row n l) (y : Row n (l+1)) (s : Box n) i =>
    if active m (x i) then ⟨l+1, y i⟩ else s i

compare_definition "path-weight" :
  @scalar = fun {n l : ℕ} (m : ℕ) (x : Row n l) (y : Row n (l+1)) =>
    ∏ i, leafCoeff m (x i) (y i)

compare_proof "node-terminal" :
  ∀ {n : ℕ} (m : ℕ → ℕ) (h D : ℕ) (r : Label) (F : Box n → ℝ)
    (l : ℕ) (x : Row n l) (s : Box n),
    node m h D r F 0 l x s = match r with
      | .lower => if h ≤ sure (m l) x then F s else 0
      | .upper => if h ≤ hits (m l) x then F s else 0
      | .flags => 0
:= by
  intro n m h D r F l x s
  cases r <;> rfl

compare_proof "node-step" :
  ∀ {n : ℕ} (m : ℕ → ℕ) (h D : ℕ) (r : Label) (F : Box n → ℝ)
    (k l : ℕ) (x : Row n l) (s : Box n),
    node m h D r F (k+1) l x s =
      if hits (m l) x < h ∨ h ≤ sure (m l) x then
        match r with
        | .flags => 0
        | _ => if h ≤ sure (m l) x then F s else 0
      else if threshold (n+2) D l < (pending (m l) x : ℝ) then
        match r with
        | .lower => 0
        | _ => F s
      else ∑ y : Row n (l+1), scalar (m l) x y *
        node m h D r F k (l+1) y (nextBox (m l) x y s)
:= by
  intro n m h D r F k l x s
  cases r <;> rfl

compare_definition "stopped-tree" :
  tree = fun (n a h D : ℕ) (v θ : ℝ) (r : Label) (F : Box n → ℝ) =>
    ∑ x : Row n a, node (cut v θ) h D r F (terminal (n+2) - a) a x (rootBox x)

compare_definition "box-length" :
  @mass = fun {n : ℕ} (θ : ℝ) (s : Box n) => ∏ i, hatIntegral θ (s i).2

compare_definition "box-hats" :
  @Phase104.value = fun {n : ℕ} (θ : ℝ) (w : Fin n → ℝ) (s : Box n) =>
    ∏ i, gridHat (s i).1 (s i).2 (w i - θ)

compare_definition "arc-count" :
  @countHits = fun {n : ℕ} (v : ℝ) (z : Fin n → ℝ) =>
    (univ.filter fun i => arcHit v (z i)).card

compare_definition "inclusive-prefix" :
  @BoxBudget = fun {n : ℕ} (s : Box n) => ∀ d : ℕ, 1 ≤ d → d ≤ n →
    ((∑ i : Fin n, if i.val + 1 ≤ d then (s i).1 else 0 : ℕ) : ℝ) ≤
      33/5 * Real.sqrt (((n : ℝ) + 2) * d)

compare_definition "terminal-certain-fraction" :
  pMinus = fun (n : ℕ) (v θ : ℝ) =>
    let l := terminal (n+2)
    ((univ.filter fun j : Grid l => certain (cut v θ l) j).card : ℝ) / 2^l

compare_definition "terminal-possible-fraction" :
  pPlus = fun (n : ℕ) (v θ : ℝ) =>
    let l := terminal (n+2)
    ((univ.filter fun j : Grid l => possible (cut v θ l) j).card : ℝ) / 2^l

replay "H-82" NormalityChecker.Phase104.tree_bounds :
  ∀ (n a h D : ℕ) (v θ : ℝ) (r : Label) (w : Fin n → ℝ), 1 ≤ a → v ≤ 1 → 0 ≤ θ →
    0 ≤ tree n a h D v θ r (Phase104.value θ w) ∧ tree n a h D v θ r (Phase104.value θ w) ≤ 1

replay "H-83" NormalityChecker.Phase104.tree_sandwich :
  ∀ (n a h D : ℕ) {v θ : ℝ} {z u : Fin n → ℝ}, 1 ≤ a → a ≤ terminal (n+2) → v ≤ 1 →
    represents (n+2) v θ → (∀ i, |u i| ≤ 1 / ((n+2 : ℕ) : ℝ)^12) →
    tree n a h D v θ .lower (Phase104.value θ (z+u)) ≤ (if h ≤ countHits v z then 1 else 0) ∧
    (if h ≤ countHits v z then 1 else 0) ≤ tree n a h D v θ .upper (Phase104.value θ (z+u))

replay "H-84" NormalityChecker.Phase104.tree_flags :
  ∀ (n a h D : ℕ) (v θ : ℝ), tree n a h D v θ .flags (mass θ) = weightedFlags n a h D v θ

replay "H-85" NormalityChecker.Phase104.tree_congr_of_boxBudget_levels :
  ∀ (n h : ℕ) (v θ : ℝ) (r : Label) (F G : Box n → ℝ),
    ((terminal (n+2) - 5 : ℕ) : ℝ) * 25 * Real.log ((n : ℝ)+2) ≤ 3/80 * Real.sqrt ((n : ℝ)+2) →
    (∀ s : Box n, BoxBudget s → (∀ i, 5 ≤ (s i).1) → F s = G s) →
    tree n 5 h 25 v θ r F = tree n 5 h 25 v θ r G

replay "H-86" NormalityChecker.Phase104.tree_reference :
  ∀ (n h : ℕ) (v θ : ℝ), 100 ≤ n → v ≤ 1/3 → represents (n+2) v θ →
    binMass n h (pMinus n v θ) - weightedFlags n 5 h 25 v θ ≤ tree n 5 h 25 v θ .lower (mass θ) ∧
    tree n 5 h 25 v θ .upper (mass θ) ≤ binMass n h (pPlus n v θ) + weightedFlags n 5 h 25 v θ

/- One period of the noise and its exact finite Fourier expansion. -/
compare_definition "noise-period" :
  noiseLength = volume.restrict (Set.Ioc (-(1/2 : ℝ)) (1/2))

compare_definition "noise-size" :
  noiseM = fun N : ℕ => N^14

compare_definition "character-average" :
  noiseMean = fun (M : ℕ) (u : ℝ) =>
    (∑ j ∈ range M, Complex.exp (2 * Real.pi * Complex.I * j * u)) / M

compare_definition "noise-power" :
  noiseG = fun (N : ℕ) (u : ℝ) => ‖noiseMean (noiseM N) u‖^(2*N)

compare_definition "noise-normalizer" :
  noiseZ = fun N : ℕ => ∫ u, noiseG N u ∂noiseLength

compare_definition "normalized-density" :
  noiseDensity = fun (N : ℕ) (u : ℝ) => noiseG N u / noiseZ N

compare_definition "noise-bandwidth" :
  bandwidth = fun N : ℕ => N * (noiseM N - 1)

compare_definition "noise-frequency" :
  @noiseFreq = fun {M N : ℕ} (w : Fin N → Fin M × Fin M) =>
    ∑ i, (((w i).1.val : ℤ) - (w i).2.val)

compare_definition "frequency-multiplicity" :
  noiseCoeff = fun (M N : ℕ) (Z : ℝ) (k : ℤ) =>
    (((univ.filter fun w : Fin N → Fin M × Fin M => noiseFreq w = k).card /
      (M : ℝ)^(2*N) / Z : ℝ) : ℂ)

compare_definition "kernel-coefficients" :
  kernelCoeff = fun N : ℕ => noiseCoeff (noiseM N) N (noiseZ N)

compare_definition "translated-coefficients" :
  filteredCoeff = fun (N : ℕ) (θ : ℝ) (w : Site) (k : ℤ) =>
    kernelCoeff N k * ∫ t in (0 : ℝ)..1,
      (hat (Phase103.radius w.1) (t - gridCenter θ w.2) : ℂ) * phase (-(k : ℝ) * t)

compare_definition "independent-shifts" :
  @filtered = fun {n : ℕ} (N : ℕ) (θ : ℝ) (z : Fin n → ℝ) (s : Box n) =>
    ∏ i, ∫ u, gridHat (s i).1 (s i).2 (z i + u - θ) * noiseDensity N u ∂noiseLength

compare_definition "row-leakage" :
  leak = fun N : ℕ => (N : ℝ) * (3 * (noiseM N : ℝ) * (1 / (N : ℝ)^(4*N)))

replay "H-87" NormalityChecker.Phase104.noiseZ_lower :
  ∀ {N : ℕ}, 102 ≤ N → 1 / (3 * (noiseM N : ℝ)) * (1/2 : ℝ)^(2*N) ≤ noiseZ N

replay "H-88" NormalityChecker.Phase104.noiseDensity_nonneg :
  ∀ (N : ℕ) (u : ℝ), 0 ≤ noiseDensity N u

replay "H-89" NormalityChecker.Phase104.integral_noiseDensity :
  ∀ {N : ℕ}, 102 ≤ N → ∫ u, noiseDensity N u ∂noiseLength = 1

replay "H-90" NormalityChecker.Phase104.noise_leakage :
  ∀ {N : ℕ}, 102 ≤ N → ∫ u in {u : ℝ | 1 / (N : ℝ)^12 ≤ |u|}, noiseDensity N u ∂noiseLength ≤
    3 * (noiseM N : ℝ) * (1 / (N : ℝ)^(4*N))

replay "H-91" NormalityChecker.Phase104.noise_leakage_le_forcing_binMass_sq :
  ∀ {n : ℕ} {v : ℝ}, 100 ≤ n → 5/16 ≤ v → v ≤ 1/3 →
    leak (n+2) ≤ (binMass n (forcing n v) v)^2 / ((n+2 : ℕ) : ℝ)^10

replay "H-92" NormalityChecker.Phase104.noise_eq_trigPoly :
  ∀ (M N : ℕ) (Z u : ℝ), ((‖noiseMean M u‖^(2*N) / Z : ℝ) : ℂ) =
    Phase94Fourier.trigPoly (N * (M - 1)) (noiseCoeff M N Z) u

replay "H-93" NormalityChecker.Phase104.kernelCoeff_bounds :
  ∀ {N : ℕ}, 102 ≤ N → kernelCoeff N 0 = 1 ∧ ∀ k, ‖kernelCoeff N k‖ ≤ 1

replay "H-94" NormalityChecker.Phase104.filteredCoeff_value :
  ∀ (N : ℕ) (θ y : ℝ) (w : Site),
    ((∫ u, gridHat w.1 w.2 (y + u - θ) * noiseDensity N u ∂noiseLength : ℝ) : ℂ) =
      Phase94Fourier.trigPoly (bandwidth N) (filteredCoeff N θ w) y

replay "H-95" NormalityChecker.Phase104.filteredCoeff_spec :
  ∀ {N : ℕ}, 102 ≤ N → ∀ (θ : ℝ) (w : Site), 5 ≤ w.1 →
    filteredCoeff N θ w 0 = (hatIntegral θ w.2 : ℂ) ∧
    ∑ k ∈ symFreqs (bandwidth N), ‖filteredCoeff N θ w k‖ ≤
      2 ^ w.1 * ‖filteredCoeff N θ w 0‖

replay "H-96" NormalityChecker.Phase104.tree_filtered_sandwich :
  ∀ (n a h D : ℕ) {v θ : ℝ} {z : Fin n → ℝ}, 100 ≤ n → 1 ≤ a → a ≤ terminal (n+2) →
    v ≤ 1 → represents (n+2) v θ →
    tree n a h D v θ .lower (filtered (n+2) θ z) - leak (n+2) ≤
      (if h ≤ countHits v z then 1 else 0 : ℝ) ∧
    (if h ≤ countHits v z then 1 else 0 : ℝ) ≤
      tree n a h D v θ .upper (filtered (n+2) θ z) + leak (n+2)

replay "H-97" NormalityChecker.Phase104.forcing_relative_bounds :
  ∀ {n : ℕ} {p θ r : ℝ}, 100 ≤ n → 5/16 ≤ p → p ≤ 1/3 → represents (n+2) p θ →
    weightedFlags n 5 (forcing n p) 25 p θ * ((n : ℝ)+2)^18 ≤ 10 * binMass n (forcing n p) p →
    0 ≤ r → r ≤ 1 / ((n : ℝ)+2)^10 →
    let N := (n : ℝ)+2
    let a := binMass n (forcing n p) p
    let L := tree n 5 (forcing n p) 25 p θ .lower (mass θ)
    let U := tree n 5 (forcing n p) 25 p θ .upper (mass θ)
    0 < a ∧ a * (1 - 1/N^8) ≤ (1-r)*L - leak (n+2) ∧
    (1+r)*U + leak (n+2) ≤ a * (1 + 1/N^8) ∧
    (1+r)*U^2 + 2*leak (n+2) ≤ a^2 * (1 + 1/N^8)

/- The two rows have separate shift integrals but share the original x. -/
compare_definition "orbit-box" :
  @boxValue = fun {n : ℕ} (θ : ℝ) (b : ℕ) (x : ℝ) (s : Box n) =>
    filtered (n+2) θ (fun i => (b : ℝ) ^ (i.val + 2) * x) s

compare_definition "pair-budget-times" :
  @pairTime = fun {n : ℕ} => Sum.elim (fun i : Fin n => i.val + 1) (fun i : Fin n => i.val + 1)

compare_definition "pair-bases" :
  @pairBase = fun {n : ℕ} (b c : ℕ) => Sum.elim (fun _ : Fin n => b) (fun _ : Fin n => c)

compare_definition "pair-separation" :
  PairSep = fun n b c : ℕ =>
    ∀ h : Fin n ⊕ Fin n → ℤ, h ≠ 0 → (∀ i, |h i| ≤ (bandwidth (n+2) : ℤ)) →
      Real.exp (1/2 * (((n : ℝ)+2) * lastTime pairTime h)) ≤
        |(orbitFreq (pairBase b c) (fun i => pairTime i + 1) h : ℝ)|

compare_definition "forcing-event" :
  event = fun (n : ℕ) (p : ℝ) (b : ℕ) =>
    {x | forcing n p ≤ countHits p (fun i : Fin n => (b : ℝ) ^ (i.val + 2) * x)}

compare_definition "forcing-bracket" :
  bracket = fun (n : ℕ) (p θ : ℝ) (r : Label) (b : ℕ) (x : ℝ) =>
    tree n 5 (forcing n p) 25 p θ r (boxValue θ b x)

compare_definition "large-base-cutoff" :
  Phase104.cutoff = fun n : ℕ => ⌈Real.exp (((n : ℝ)+2)/2)⌉₊

compare_definition "decay-at-thirteen" :
  Decay13 = fun (μ : Measure ℝ) (C H : ℝ) =>
    0 ≤ C ∧ ∀ k : ℤ, H ≤ |(k : ℝ)| →
      ‖Phase94Fourier.fourierCoeff μ k‖ ≤ C * Real.exp (-13 * Real.sqrt (Real.log |(k : ℝ)|))

compare_definition "all-large-base-sets" :
  NoSuccessInput = fun (μ : Measure ℝ) (a : ℕ → ℝ) =>
    ∀ᶠ n : ℕ in atTop,
      let N := n+2
      let K := bandwidth N
      let H := ⌈Real.exp ((N : ℝ)/2)⌉₊
      Real.exp (-((N : ℝ) * bernoulliRateI (1/2)) - 10) ≤ (N : ℝ)^6 * a n ∧
      ∀ B : Finset ℕ, B.Nonempty → (∀ b ∈ B, H ≤ b) →
        μ.real {x | ∀ b ∈ B, starDiscrepancy b x N ≤ 1/2} ≤
          3 * (1 / (N : ℝ)^8) +
            (3/2) * (1 + 2 * (1 + 32 * (K : ℝ)) * K^2 * N^2) / (B.card * a n)

replay "H-98" NormalityChecker.Phase104.abs_integral_tree_sub_le :
  ∀ {n : ℕ} (μ : Measure ℝ) [IsProbabilityMeasure μ] (θ v : ℝ) (b h : ℕ) (r : Label)
    (C H : ℝ), 0 ≤ C →
    (∀ k : ℤ, H ≤ |(k : ℝ)| →
      ‖Phase94Fourier.fourierCoeff μ k‖ ≤ C * Real.exp (-13 * Real.sqrt (Real.log |(k : ℝ)|))) →
    H ≤ Real.exp (((n : ℝ)+2)/2) → 25600 ≤ n+2 → Real.exp (((n : ℝ)+2)/2) ≤ b →
    4 * bandwidth (n+2) + 2 ≤ b →
    ((terminal (n+2) - 5 : ℕ) : ℝ) * 25 * Real.log ((n : ℝ)+2) ≤ 3/80 * Real.sqrt ((n : ℝ)+2) →
    |(∫ x, tree n 5 h 25 v θ r (boxValue θ b x) ∂μ) - tree n 5 h 25 v θ r (mass θ)| ≤
      2 * C * Real.exp (-Real.sqrt ((n : ℝ)+2)/40) * tree n 5 h 25 v θ r (mass θ)

replay "H-99" NormalityChecker.Phase104.tree_pair_integral :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (n h : ℕ) (v θ : ℝ) (b c : ℕ) (C H : ℝ), 0 ≤ C →
    (∀ k : ℤ, H ≤ |(k : ℝ)| →
      ‖Phase94Fourier.fourierCoeff μ k‖ ≤ C * Real.exp (-13 * Real.sqrt (Real.log |(k : ℝ)|))) →
    H ≤ Real.exp (((n : ℝ)+2)/2) → 25600 ≤ n+2 → PairSep n b c →
    ((terminal (n+2) - 5 : ℕ) : ℝ) * 25 * Real.log ((n : ℝ)+2) ≤ 3/80 * Real.sqrt ((n : ℝ)+2) →
    Integrable (fun x => tree n 5 h 25 v θ .upper (boxValue θ b x) *
      tree n 5 h 25 v θ .upper (boxValue θ c x)) μ ∧
    |(∫ x, tree n 5 h 25 v θ .upper (boxValue θ b x) *
      tree n 5 h 25 v θ .upper (boxValue θ c x) ∂μ) - (tree n 5 h 25 v θ .upper (mass θ))^2| ≤
      2 * C * Real.exp (-Real.sqrt ((n : ℝ)+2)/40) * (tree n 5 h 25 v θ .upper (mass θ))^2

replay "H-100" NormalityChecker.Phase104.measurableSet_event :
  ∀ (n : ℕ) (p : ℝ) (b : ℕ), MeasurableSet (event n p b)

replay "H-101" NormalityChecker.Phase104.half_lt_starDiscrepancy_of_mem_event :
  ∀ {n b : ℕ} {p x : ℝ}, 5/16 ≤ p → p ≤ 1/3 → x ∈ event n p b →
    1/2 < starDiscrepancy b x (n+2)

replay "H-102" NormalityChecker.Phase104.pairSep_of_notMem_exceptionalPairs :
  ∀ {n H b c : ℕ} {B : Finset ℕ}, Real.exp (((n : ℝ)+2)/2) ≤ H →
    4 * bandwidth (n+2) + 2 ≤ H → (∀ a ∈ B, H ≤ a) → b ∈ B → c ∈ B →
    (b,c) ∉ Phase102Partners.exceptionalPairs (n+2) (bandwidth (n+2)) H B → PairSep n b c

replay "H-103" NormalityChecker.Phase104.forcing_events :
  ∃ p : ℝ, 5/16 ≤ p ∧ p ≤ 1/3 ∧ bernoulliKL (p+1/2) p = bernoulliRateI (1/2) ∧
    ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ), Decay13 μ C H →
    ∀ᶠ n : ℕ in atTop,
      let N := (n : ℝ)+2
      let a := binMass n (forcing n p) p
      0 < a ∧ Real.exp (-(N * bernoulliRateI (1/2))-10) ≤ N^6 * a ∧
      (∀ b : ℕ, Phase104.cutoff n ≤ b → a * (1 - 1/N^8) ≤ μ.real (event n p b) ∧
        μ.real (event n p b) ≤ a * (1 + 1/N^8)) ∧
      (∀ b c : ℕ, PairSep n b c → μ.real (event n p b ∩ event n p c) ≤ a^2 * (1 + 1/N^8))

replay "H-104" NormalityChecker.Phase104.upperInput_of_noSuccess :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (L : ℕ → ℕ),
    (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) →
    ∀ a : ℕ → ℝ, NoSuccessInput μ a → UpperInput μ L

replay "H-105" NormalityChecker.Phase104.upper_input :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ), Decay13 μ C H →
    ∀ L : ℕ → ℕ, (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) → UpperInput μ L

end Brackets

section Law
universe uFlag
open Phase103 Phase104 Phase102Transfer Finset
open scoped Classical

compare_definition "character-in-turns" :
  NormalityChecker.phase = fun x : ℝ => Complex.exp (2 * Real.pi * Complex.I * (x : ℂ))

compare_definition "persistent-extreme-trial-index" :
  persistentExtremeTrialIndex = fun L x N ε =>
    persistentTrialIndex (fun M b => radixDiscrepancy b x M) L N ε

compare_definition "extreme-trial-index" :
  extremeTrialIndex = fun L x N ε =>
    trialIndex (fun M b => radixDiscrepancy b x M) L N ε

compare_definition "persistent-star-trial-index" :
  persistentStarTrialIndex = fun L x N ε =>
    persistentTrialIndex (fun M b => starDiscrepancy b x M) L N ε

compare_definition "star-trial-index" :
  starTrialIndex = fun L x N ε =>
    trialIndex (fun M b => starDiscrepancy b x M) L N ε

compare_definition "persistent-extreme-base-range" :
  persistentExtremeBaseRange = fun x N ε =>
    persistentBaseRange (fun M b => radixDiscrepancy b x M) N ε

compare_definition "extreme-base-range" :
  extremeBaseRange = fun x N ε =>
    baseRange (fun M b => radixDiscrepancy b x M) N ε

compare_definition "persistent-star-base-range" :
  persistentStarBaseRange = fun x N ε =>
    persistentBaseRange (fun M b => starDiscrepancy b x M) N ε

compare_definition "star-base-range" :
  starBaseRange = fun x N ε =>
    baseRange (fun M b => starDiscrepancy b x M) N ε

compare_proof "shifted-cover-count" :
  ∀ (n b R : ℕ) (x o v : ℝ),
    countHits v (fun i : Fin n => (b : ℝ) ^ (i.val + 2) * ((R : ℝ) * x) - o) =
      (univ.filter fun i : Fin n =>
        Int.fract ((b : ℝ) ^ (i.val + 2) * ((R : ℝ) * x) - o) ∈ Set.Ico 0 v).card
:= by
  intro n b R x o v
  unfold countHits
  apply congrArg Finset.card
  apply Finset.filter_congr
  intro i _
  rfl

replay "H-106" NormalityChecker.Phase104.covering_mass :
  ∃ A : ℝ, 0 < A ∧ ∀ n : ℕ, 100 ≤ n → ∀ v : ℝ, 0 < v → v < 1 →
    ∃ θ : ℝ, represents (n+2) v θ ∧
      2 * tree n 7 (covering n v) 100 v θ .upper (mass θ) + leak (n+2) ≤
        A * Real.exp (-(((n : ℝ)+2) * bernoulliRateI (1/2)))

replay "H-107" NormalityChecker.Phase104.cover_orbit :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ), Decay13 μ C H →
    ∀ᶠ n : ℕ in atTop, ∀ b : ℕ, Real.exp (6/25 * ((n : ℝ)+2)) ≤ b →
      ∀ (h : ℕ) (v θ o : ℝ) (R : ℕ), 0 < R →
        Integrable (fun x => tree n 7 h 100 v θ .upper (boxValue (θ+o) b (R*x))) μ ∧
        (∫ x, tree n 7 h 100 v θ .upper (boxValue (θ+o) b (R*x)) ∂μ) ≤
          2 * tree n 7 h 100 v θ .upper (mass θ)

replay "H-108" NormalityChecker.Phase104.measure_radixDiscrepancy_gt_half_of_covering :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] {n b R : ℕ} {A : ℝ}, 100 ≤ n → 0 ≤ A →
    (∀ o v : ℝ, 0 < v → v < 1 →
      μ {x | covering n v ≤ countHits v
        (fun i : Fin n => (b : ℝ) ^ (i.val + 2) * ((R : ℝ) * x) - o)} ≤ ENNReal.ofReal A) →
    μ {x | 1/2 < radixDiscrepancy b ((R : ℝ) * x) (n+2)} ≤
      ENNReal.ofReal ((2 * ((n : ℝ)+2))^2 * A)

replay "H-109" NormalityChecker.Phase104.large_base :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ), Decay13 μ C H →
    ∃ A : ℝ, 0 < A ∧ ∀ᶠ m : ℕ in atTop, ∀ b R : ℕ,
      Real.exp (6/25 * (m : ℝ)) ≤ b → 0 < R →
      μ {x | 1/2 < radixDiscrepancy b ((R : ℝ) * x) m} ≤
        ENNReal.ofReal (A * (m : ℝ)^2 * Real.exp (-((m : ℝ) * bernoulliRateI (1/2))))

replay "H-110" NormalityChecker.Phase104.progression_failure :
  ∀ {N b d k : ℕ} {x : ℝ}, 1 ≤ d → 1 ≤ k → d * k ≤ N → 1/2 < radixDiscrepancy b x N →
    ∃ r ≤ N, ∃ m ≤ N, k ≤ m ∧ m ≤ 2*k ∧
      1/2 < radixDiscrepancy (b^d) ((b : ℝ)^r * x) m

replay "H-111" NormalityChecker.Phase104.split_parameters :
  ∀ M : ℕ, ∀ᶠ N : ℕ in atTop, ∀ b : ℕ, 2 ≤ b → (b : ℝ) < Real.exp (6/25 * (N : ℝ)) →
    ∃ d k : ℕ, 1 ≤ d ∧ 1 ≤ k ∧ d*k ≤ N ∧ M ≤ k ∧
      ∀ m : ℕ, k ≤ m → m ≤ 2*k →
        Real.exp (6/25 * (m : ℝ)) ≤ ((b^d : ℕ) : ℝ) ∧
        Real.exp (-((m : ℝ) * bernoulliRateI (1/2))) ≤
          1 / ((N : ℝ)^10 * (b : ℝ)^(101/100 : ℝ))

replay "H-112" NormalityChecker.Phase104.lowerInput_of_perBase :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (L : ℕ → ℕ),
    (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) →
    (∀ j : ℕ, 1 ≤ j → 2 ≤ L j) →
    ∀ A : ℝ, 0 ≤ A →
    (∀ᶠ N : ℕ in atTop, ∀ b : ℕ, 2 ≤ b → μ {x | 1/2 < radixDiscrepancy b x N} ≤
      ENNReal.ofReal (A * ((N : ℝ)^2 * Real.exp (-((N : ℝ) * bernoulliRateI (1/2))) +
        1 / ((N : ℝ)^6 * (b : ℝ)^(101/100 : ℝ))))) → LowerInput μ L

replay "H-113" NormalityChecker.Phase104.lower_of_large :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (L : ℕ → ℕ),
    (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) →
    (∀ j : ℕ, 1 ≤ j → 2 ≤ L j) →
    ∀ A : ℝ, 0 < A →
    (∀ᶠ m : ℕ in atTop, ∀ b R : ℕ, Real.exp (6/25 * (m : ℝ)) ≤ b → 0 < R →
      μ {x | 1/2 < radixDiscrepancy b ((R : ℝ) * x) m} ≤
        ENNReal.ofReal (A * (m : ℝ)^2 * Real.exp (-((m : ℝ) * bernoulliRateI (1/2))))) →
    LowerInput μ L

replay "H-114" NormalityChecker.Phase104.lower_input :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ), Decay13 μ C H → ∀ L : ℕ → ℕ,
    (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) →
    (∀ j : ℕ, 1 ≤ j → 2 ≤ L j) →
    ∀ q : ℚ, 0 < (q : ℝ) → (q : ℝ) < bernoulliRateI (1/2) →
      ∃ W : ℕ → ℝ≥0∞, (∑' N, W N) ≠ ⊤ ∧ ∀ N : ℕ,
        μ {x | ∃ j : ℕ, 1 ≤ j ∧ j ≤ ⌊Real.exp ((q : ℝ) * N)⌋₊ ∧
          1/2 < radixDiscrepancy (L j) x N} ≤ W N

replay "H-115" NormalityChecker.Phase104.four_limits :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ), Decay13 μ C H → ∀ L : ℕ → ℕ,
    (∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) →
    (∀ j : ℕ, 1 ≤ j → 2 ≤ L j) →
    ∀ᵐ x ∂μ,
      Tendsto (scaledLogRange (fun N => persistentExtremeTrialIndex L x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => extremeTrialIndex L x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => persistentStarTrialIndex L x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => starTrialIndex L x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal))

replay "H-116" NormalityChecker.Phase104.countable_four_limits.{uFlag} :
  ∀ {ι : Type uFlag} [Countable ι] (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ), 0 ≤ C →
    (∀ k : ℤ, H ≤ |(k : ℝ)| →
      ‖Phase94Fourier.fourierCoeff μ k‖ ≤ C * Real.exp (-13 * Real.sqrt (Real.log |(k : ℝ)|))) →
    ∀ L : ι → ℕ → ℕ,
    (∀ a i j, 1 ≤ i → 1 ≤ j → L a i = L a j → i = j) →
    (∀ a j, 1 ≤ j → 2 ≤ L a j) →
    ∀ᵐ x ∂μ, ∀ a,
      Tendsto (scaledLogRange (fun N => persistentExtremeTrialIndex (L a) x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => extremeTrialIndex (L a) x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => persistentStarTrialIndex (L a) x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => starTrialIndex (L a) x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal))

replay "H-117" NormalityChecker.Phase104.natural_four_limits :
  ∀ (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ), Decay13 μ C H →
    ∀ᵐ x ∂μ,
      Tendsto (scaledLogRange (fun N => persistentExtremeBaseRange x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => extremeBaseRange x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => persistentStarBaseRange x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal)) ∧
      Tendsto (scaledLogRange (fun N => starBaseRange x N (1/2)))
        atTop (𝓝 (bernoulliRateI (1/2) : EReal))

end Law

section Dependence
universe uFlag uSample
open Phase105 Finset
open scoped Classical

compare_definition "binary-fractional-bit" :
  binaryBit = fun (x : ℝ) (n : ℕ) => decide (1/2 ≤ shift 2 x n)

compare_definition "circle-radius" :
  Phase105.radius = fun (x : ℝ) (n : ℕ) => min (shift 2 x n) (1 - shift 2 x n)

compare_definition "transition-starts" :
  Phase105.changes = fun (x : ℝ) (T : ℕ) =>
    ((range T).filter (fun n => binaryBit x n ≠ binaryBit x (n+1))).card

compare_definition "reflected-joint-cell" :
  buffered = fun (x u v : ℝ) (n : ℕ) =>
    let a := shift 2 u n
    let b := shift 2 v n
    let c := shift 2 (x - u - v) n
    (a ∈ Set.Icc (1/32 : ℝ) (7/32) ∧ b ∈ Set.Icc (1/32 : ℝ) (7/32) ∧
     c ∈ Set.Icc (1/32 : ℝ) (7/32)) ∨
    (a ∈ Set.Icc (25/32 : ℝ) (31/32) ∧ b ∈ Set.Icc (25/32 : ℝ) (31/32) ∧
     c ∈ Set.Icc (25/32 : ℝ) (31/32))

compare_definition "five-bit-cell" :
  Phase105.cell = fun (a : ℝ) => (⌊32*a⌋ : ℝ) / 32

compare_definition "admissible-triple" :
  Phase105.admissible = fun (x u v : ℝ) (n : ℕ) =>
    let s := Phase105.cell (shift 2 u n) + Phase105.cell (shift 2 v n) +
      Phase105.cell (shift 2 (x-u-v) n)
    ∃ j : ℤ, j + (1/8 : ℝ) ≤ s ∧ s + 3/32 ≤ j + (7/8 : ℝ)

compare_definition "initial-taylor-ray" :
  Phase105.logRay = fun (r p : ℕ) =>
    ∑' j : ℕ, (1/2 : ℝ) ^ (r * p^j) / ((r : ℝ) * (p : ℝ)^j)

compare_definition "complex-turn" :
  NormalityChecker.phase = fun (z : ℝ) => Complex.exp (2 * Real.pi * Complex.I * (z : ℂ))

compare_definition "binary-bias" :
  Phase105.bias = fun (N : ℕ) (x : ℝ) => ‖∑ n ∈ range N, NormalityChecker.phase (2^n * x)‖ / N

replay "H-118" NormalityChecker.Phase105.run_charge :
  ∀ (x : ℝ) (N : ℕ),
    (Phase105.changes x (N-1) : ℝ) / 4 ≤ ∑ n ∈ range N, Phase105.radius x n ∧
    ∑ n ∈ range N, Phase105.radius x n ≤ (Phase105.changes x (N-1) : ℝ) + 1

replay "H-119" NormalityChecker.Phase105.buffered_count :
  ∀ (x : ℝ) (K : ℕ) (u v : Fin K → ℝ) (N : ℕ),
    ((range N).filter (fun n => ∃ j, buffered x (u j) (v j) n)).card ≤
      2 + 3 * ((range N).filter (fun n => binaryBit x n ≠ binaryBit x (n+1))).card

replay "H-120" NormalityChecker.Phase105.change_admissible :
  ∀ (x u v : ℝ) (n : ℕ), binaryBit x n ≠ binaryBit x (n+1) → Phase105.admissible x u v n

replay "H-121" NormalityChecker.Phase105.admissible_interior :
  ∀ {x u v : ℝ} {n : ℕ}, Phase105.admissible x u v n →
    1/8 ≤ shift 2 x n ∧ shift 2 x n < 7/8

replay "H-122" NormalityChecker.Phase105.logTwo_all_cells :
  ∃ D : ℕ, ∀ K : ℕ, ∀ u v : Fin K → ℝ, ∀ N : ℕ,
    Nat.log 34 N - D ≤ ((range N).filter (fun n =>
      ∀ j, Phase105.admissible (Real.log 2) (u j) (v j) n)).card

replay "H-123" NormalityChecker.Phase105.logTwo_first_pair :
  ∃ D : ℕ, ∀ N : ℕ, Nat.log 34 N - D ≤ ((range N).filter
    (Phase105.admissible (Real.log 2) (logRay 1 3) (logRay 2 5))).card

replay "H-124" NormalityChecker.Phase105.common_gram :
  ∀ (K N : ℕ), 0 < K → 0 < N → ∀ (x : ℝ) (y : ℕ → ℝ) (δ : ℝ), 0 ≤ δ →
    (∀ i < K, ∀ j < K, i ≠ j → Phase105.bias N (y j - y i) ≤ δ) →
    ∑ i ∈ range K, Phase105.bias N (x-y i) ^ 2 ≤ 1 + ((K : ℝ) - 1) * δ

replay "H-125" NormalityChecker.Phase105.diagonal :
  ∀ (N : ℕ) (x u v : ℝ) (h : ℤ),
    Phase105.bias N (h*u + h*v + h*(x-u-v)) = Phase105.bias N (h*x)

replay "H-126" NormalityChecker.Phase105.signed_bracket_prod.{uFlag} :
  ∀ {ι : Type uFlag} [DecidableEq ι] (s : Finset ι) (W U Δ : ι → ℝ),
    (∀ i ∈ s, 0 ≤ W i ∧ W i ≤ U i ∧ U i - W i ≤ Δ i) →
    0 ≤ (∏ i ∈ s, U i) - ∏ i ∈ s, W i ∧
    (∏ i ∈ s, U i) - ∏ i ∈ s, W i ≤ ∑ i ∈ s, Δ i * ∏ j ∈ s.erase i, U j

replay "H-127" NormalityChecker.Phase105.prod_le_marked_sum.{uFlag} :
  ∀ {ι : Type uFlag} [DecidableEq ι] (s late : Finset ι), late ⊆ s →
    ∀ W U Q M : ι → ℝ, (∀ i ∈ s, 0 ≤ W i ∧ W i ≤ U i) →
    (∀ i ∈ late, 0 ≤ Q i ∧ W i * Q i ≤ M i) → (∃ i ∈ late, 1 ≤ Q i) →
    (∏ i ∈ s, W i) ≤ ∑ i ∈ late, M i * ∏ j ∈ s.erase i, U j

replay "H-128" NormalityChecker.Phase105.restricted_integral_comparison.{uFlag,uSample} :
  ∀ {ι : Type uFlag} [DecidableEq ι] {Ω : Type uSample} [MeasurableSpace Ω]
    (μ : Measure Ω) (G : Set Ω), MeasurableSet G →
    ∀ s late : Finset ι, late ⊆ s →
    ∀ (W U Δ Q M : Ω → ι → ℝ) (E : Ω → ℝ) (lo hi : ℝ),
    (∀ᵐ x ∂μ, ∀ i ∈ s, 0 ≤ W x i ∧ W x i ≤ U x i ∧ U x i - W x i ≤ Δ x i) →
    (∀ᵐ x ∂μ, ∀ i ∈ late, 0 ≤ Q x i ∧ W x i * Q x i ≤ M x i) →
    (∀ᵐ x ∂μ, x ∉ G → ∃ i ∈ late, 1 ≤ Q x i) →
    (∀ᵐ x ∂μ, x ∈ G → lo * E x ≤ ∏ i ∈ s, W x i ∧ (∏ i ∈ s, W x i) ≤ hi * E x) →
    IntegrableOn E G μ → Integrable (fun x => ∏ i ∈ s, U x i) μ →
    (∀ i ∈ s, Integrable (fun x => Δ x i * ∏ j ∈ s.erase i, U x j) μ) →
    (∀ i ∈ late, Integrable (fun x => M x i * ∏ j ∈ s.erase i, U x j) μ) →
    lo * (∫ x in G, E x ∂μ) ≤ (∫ x, ∏ i ∈ s, U x i ∂μ) ∧
    (∫ x, ∏ i ∈ s, U x i ∂μ) ≤ hi * (∫ x in G, E x ∂μ) +
      (∑ i ∈ s, ∫ x, Δ x i * ∏ j ∈ s.erase i, U x j ∂μ) +
      (∑ i ∈ late, ∫ x, M x i * ∏ j ∈ s.erase i, U x j ∂μ)

replay "H-129" NormalityChecker.Phase105.width_six_first_edge_values.{uFlag} :
  ∀ {K : Type uFlag} [Field K] [CharP K 7] (r : ℕ) {v z w : K},
    v ≠ 0 → z ≠ 0 → w ≠ 0 →
    4 * z^4 + 5 * v * z^5 = 0 → 4 * w^4 + 5 * ((-1 : K)^r * v) * w^5 = 0 →
    z^4 + v * z^5 = z^4/5 ∧
    w^4 + ((-1 : K)^r * v) * w^5 = z^4/5 ∧
    w^4 + ((-1 : K)^r * v) * w^5 ≠ -(z^4 + v * z^5)

end Dependence

/-! Earlier end-to-end control. The two effective onsets are part of the type. -/
open Phase92Field Phase90Guard Phase91Field Phase89Joint SimpleNormalityKernel

replay "C-01" NormalityChecker.Phase92Field.mvField_main_theorem :
  (∀ i : ℕ, Set.Infinite {m | m % 2 = 1 ∧ mvFieldLabels m = i} ∧ 0 < mvFieldW i) ∧
  (∀ (d : ℕ) (ι : Fin d → ℕ), Function.Injective ι →
    AlgebraicIndependent ℚ (fun k => mvFieldW (ι k))) ∧
  (∀ (d : ℕ) (ι : Fin d → ℕ), Function.Injective ι →
    ∀ P Q : MvPolynomial (Fin d) ℚ, Q ≠ 0 → (∀ c : ℚ, P ≠ MvPolynomial.C c * Q) →
      let ev := MvPolynomial.aeval (R := ℚ) (fun k => mvFieldW (ι k))
      let y := ev P / ev Q
      ev Q ≠ 0 ∧ (∀ b : ℕ, 2 ≤ b → NormalIn b y) ∧ ExponentAtMostTwo y ∧
        Irrational y ∧ IrrationalityExponentTwo y) ∧
  (∀ (d m : ℕ) (ι : Fin d → ℕ), Function.Injective ι → ∀ b : ℕ, 2 ≤ b →
    ∀ P Q : Fin m → MvPolynomial (Fin d) ℚ, (∀ j, Q j ≠ 0) →
      let ev := MvPolynomial.aeval (R := ℚ) (fun k => mvFieldW (ι k))
      (JointUniform b (fun j => ev (P j) / ev (Q j)) ↔
        ∀ t : Fin m → ℤ, t ≠ 0 → ∀ c : ℚ,
          ∑ j : Fin m, MvPolynomial.C (t j : ℚ) * tupleClearedNum P Q j ≠
            MvPolynomial.C c * tupleClearedDen Q)) ∧
  (∀ ε : ℚ, 0 < ε → ∀ (a : ℤ) (q : ℕ),
    mvEffectiveOnset 3 3 1728 mvProd3_c0 mvProd3_C0 ε ≤ q →
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |mvFieldW 0 * mvFieldW 1 * mvFieldW 2 - (a : ℝ) / q|) ∧
  (∀ ε : ℚ, 0 < ε → ∀ (a : ℤ) (q : ℕ),
    mvEffectiveOnset 4 3 1728 mvQuot3_c0 mvQuot3_C0 ε ≤ q →
    (1 : ℝ) / (q : ℝ) ^ (2 + (ε : ℝ)) < |mvFieldW 0 * mvFieldW 2 / mvFieldW 1 - (a : ℝ) / q|)

replay "X-01" NormalityChecker.Phase65JointDigits.e_pi_log2_algebraicIndependent :
  Phase65JointDigits.SchanuelStatement → AlgebraicIndependent ℚ ![Real.exp 1, Real.pi, Real.log 2]

replay "X-02" NormalityChecker.Phase98Quadratic.surrogate_accepts_below_half :
  AcceptsTwoGap 4 2 (1 / 5) ∧ radixDiscrepancy 2 (1 / 5) 4 < 1 / 2

replay "X-03" NormalityChecker.Phase98Upper.not_upperTaperTestHypothesis_of_one_le :
  ∀ {ε r s : ℝ}, 1 ≤ ε → s < 2 * r → ¬ UpperTaperTestHypothesis ε r s

end OwnerReplay
