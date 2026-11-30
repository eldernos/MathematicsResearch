module

public import NormalityChecker.ConvergenceRuns
public import NormalityChecker.ConstraintSynthesis

/-! # Two innovation streams with common binary output

The first stream supplies occurrences of the high symbol 2. The second supplies an
upper count for the word 101. Together their one-sided frequency bounds force exact
frequencies for 100 and 1 (Phase 30, section 5).
-/

@[expose] public section

namespace NormalityChecker.CoupledInnovationCertificate

open Finset Filter SimpleNormalityKernel
open scoped Topology

/-- A legal innovation edge at position `i`, with its binary output and carry. -/
abbrev EdgeAt (digit carry raw : ℕ → ℤ) (i : ℕ) : Prop :=
  ConvergenceRuns.edge (digit i) (carry i) (carry (i + 1)) (raw i)

/-- Observable on the first stream. -/
def high (raw : ℕ → ℤ) (i : ℕ) : ℤ := if raw i = 2 then 1 else 0

/-- The raw triples 020, 021, 100, 101 on the second stream. -/
def possible101 (raw : ℕ → ℤ) (i : ℕ) : ℤ :=
  if ((raw i = 0 ∧ raw (i + 1) = 2) ∨ (raw i = 1 ∧ raw (i + 1) = 0)) ∧
      (raw (i + 2) = 0 ∨ raw (i + 2) = 1) then 1 else 0

/-- Indicator of the common output word 100. -/
def word100 (digit : ℕ → ℤ) (i : ℕ) : ℤ :=
  if digit i = 1 ∧ digit (i + 1) = 0 ∧ digit (i + 2) = 0 then 1 else 0

/-- Indicator of the common output digit 1. -/
def one (digit : ℕ → ℤ) (i : ℕ) : ℤ := if digit i = 1 then 1 else 0

private def pair10 (digit : ℕ → ℤ) (i : ℕ) : ℤ :=
  if digit i = 1 ∧ digit (i + 1) = 0 then 1 else 0

/-- The binary pair potential before subtracting the carry correction. -/
def psi (digit : ℕ → ℤ) (i : ℕ) : ℤ :=
  (if digit i = 0 ∧ digit (i + 1) = 0 then 1 else 0) - digit i

/-- Endpoint potential for the upper certificates. -/
def phi (digit carry : ℕ → ℤ) (i : ℕ) : ℤ :=
  psi digit i - 2 * carry i

variable {digit carryA rawA carryB rawB : ℕ → ℤ}

private theorem entrance {i : ℕ} (a₀ : EdgeAt digit carryA rawA i)
    (a₁ : EdgeAt digit carryA rawA (i + 1)) :
    high rawA i + carryA (i + 1) - carryA i ≤ pair10 digit i := by
  unfold EdgeAt ConvergenceRuns.edge at a₀ a₁
  unfold high pair10
  split_ifs <;> omega

private theorem pair10_le_word100_add_possible101 {i : ℕ}
    (b₀ : EdgeAt digit carryB rawB i) (b₁ : EdgeAt digit carryB rawB (i + 1))
    (b₂ : EdgeAt digit carryB rawB (i + 2)) :
    pair10 digit i ≤ word100 digit i + possible101 rawB i := by
  unfold EdgeAt ConvergenceRuns.edge at b₀ b₁ b₂
  unfold pair10 word100 possible101
  simp only [Nat.add_assoc, Nat.reduceAdd] at b₁
  split_ifs <;> omega

/-- Both word certificates and the companion digit certificates at a single start.
Only the displayed local edges are needed. -/
theorem pointwise_duals {i : ℕ}
    (a₀ : EdgeAt digit carryA rawA i) (a₁ : EdgeAt digit carryA rawA (i + 1))
    (b₀ : EdgeAt digit carryB rawB i) (b₁ : EdgeAt digit carryB rawB (i + 1))
    (b₂ : EdgeAt digit carryB rawB (i + 2)) :
    high rawA i - possible101 rawB i + carryA (i + 1) - carryA i ≤ word100 digit i ∧
    word100 digit i ≤ 1 - 2 * high rawA i + phi digit carryA (i + 1) - phi digit carryA i ∧
    high rawA i + carryA (i + 1) - carryA i ≤ one digit i ∧
    one digit i ≤ 1 - 2 * high rawA i + possible101 rawB i +
        phi digit carryA (i + 1) - phi digit carryA i := by
  have ent := entrance a₀ a₁
  have cover := pair10_le_word100_add_possible101 b₀ b₁ b₂
  have pair_le : pair10 digit i ≤ one digit i := by unfold pair10 one; split_ifs <;> omega
  have budget : word100 digit i + pair10 digit i + one digit i ≤
      1 + psi digit (i + 1) - psi digit i := by
    unfold EdgeAt ConvergenceRuns.edge at a₀ a₁ b₂
    unfold word100 pair10 one psi
    simp only [Nat.add_assoc, Nat.reduceAdd]
    split_ifs <;> omega
  unfold phi
  omega

/-- Total over `N` successive starts at `s`. For a word of length three the last
start reads through position `s + N + 1`. -/
def total (f : ℕ → ℤ) (s N : ℕ) : ℤ := ∑ j ∈ range N, f (s + j)

/-- Telescoping the two dual potentials gives exact endpoint corrections for
both output counts. The paths need only be legal throughout the observed window. -/
theorem endpoint_count_bounds (s N : ℕ)
    (a : ∀ j < N + 2, EdgeAt digit carryA rawA (s + j))
    (b : ∀ j < N + 2, EdgeAt digit carryB rawB (s + j)) :
    total (high rawA) s N - total (possible101 rawB) s N + carryA (s + N) - carryA s ≤
        total (word100 digit) s N ∧
    total (word100 digit) s N ≤ (N : ℤ) - 2 * total (high rawA) s N +
        phi digit carryA (s + N) - phi digit carryA s ∧
    total (high rawA) s N + carryA (s + N) - carryA s ≤ total (one digit) s N ∧
    total (one digit) s N ≤ (N : ℤ) - 2 * total (high rawA) s N +
        total (possible101 rawB) s N + phi digit carryA (s + N) - phi digit carryA s := by
  induction N with
  | zero => simp [total]
  | succ N ih =>
    have prev := ih (fun j hj => a j (by omega)) (fun j hj => b j (by omega))
    have step := pointwise_duals (a N (by omega)) (a (N + 1) (by omega))
      (b N (by omega)) (b (N + 1) (by omega)) (b (N + 2) (by omega))
    simp only [total, sum_range_succ, Nat.cast_succ] at prev ⊢
    simp only [Nat.add_assoc] at step
    omega

private theorem endpoint_range {i : ℕ} (h : EdgeAt digit carryA rawA i) :
    0 ≤ carryA i ∧ carryA i ≤ 1 ∧ -2 ≤ phi digit carryA i ∧ phi digit carryA i ≤ 1 := by
  unfold EdgeAt ConvergenceRuns.edge at h
  unfold phi psi
  split_ifs <;> omega

/-- Uniform losses of one at the lower endpoint and three at the upper endpoint. -/
theorem count_bounds (s N : ℕ)
    (a : ∀ j < N + 2, EdgeAt digit carryA rawA (s + j))
    (b : ∀ j < N + 2, EdgeAt digit carryB rawB (s + j)) :
    total (high rawA) s N - total (possible101 rawB) s N - 1 ≤ total (word100 digit) s N ∧
    total (word100 digit) s N ≤ (N : ℤ) - 2 * total (high rawA) s N + 3 ∧
    total (high rawA) s N - 1 ≤ total (one digit) s N ∧
    total (one digit) s N ≤ (N : ℤ) - 2 * total (high rawA) s N +
        total (possible101 rawB) s N + 3 := by
  have bounds := endpoint_count_bounds s N a b
  have start := endpoint_range (a 0 (by omega))
  have stop := endpoint_range (a N (by omega))
  simp only [Nat.add_zero] at start
  omega

/-- Frequency among the first `N` starts of an integer indicator. -/
noncomputable def mean (f : ℕ → ℤ) (N : ℕ) : ℝ := (total f 0 N : ℝ) / N

private theorem mean_bounds {f : ℕ → ℤ} (hf : ∀ i, 0 ≤ f i ∧ f i ≤ 1) (N : ℕ) :
    0 ≤ mean f N ∧ mean f N ≤ 1 := by
  have hlo : 0 ≤ total f 0 N := sum_nonneg fun i _ => (hf _).1
  have hhi : total f 0 N ≤ (N : ℤ) := calc
    total f 0 N ≤ ∑ _i ∈ range N, (1 : ℤ) := sum_le_sum fun i _ => (hf _).2
    _ = N := by simp
  unfold mean
  constructor
  · exact div_nonneg (by exact_mod_cast hlo) (Nat.cast_nonneg _)
  · obtain rfl | hN := Nat.eq_zero_or_pos N
    · simp
    · apply (div_le_iff₀ (by exact_mod_cast hN : (0 : ℝ) < N)).mpr
      simpa only [one_mul] using (show (total f 0 N : ℝ) ≤ N by exact_mod_cast hhi)

private theorem mean_count_bounds (a : ∀ i, EdgeAt digit carryA rawA i)
    (b : ∀ i, EdgeAt digit carryB rawB i) {N : ℕ} (hN : 0 < N) :
    mean (high rawA) N - mean (possible101 rawB) N - 1 / N ≤ mean (word100 digit) N ∧
    mean (word100 digit) N ≤ 1 - 2 * mean (high rawA) N + 3 / N ∧
    mean (high rawA) N - 1 / N ≤ mean (one digit) N ∧
    mean (one digit) N ≤ 1 - 2 * mean (high rawA) N + mean (possible101 rawB) N + 3 / N := by
  obtain ⟨wl, wu, dl, du⟩ := count_bounds 0 N (fun j _ => a (0 + j)) (fun j _ => b (0 + j))
  have pos : (0 : ℝ) < N := by exact_mod_cast hN
  unfold mean
  refine ⟨?_, ?_, ?_, ?_⟩ <;> field_simp [pos.ne'] <;>
    first | exact_mod_cast wl | exact_mod_cast wu | exact_mod_cast dl | exact_mod_cast du

/-- The two one-sided raw frequency hypotheses suffice even if neither input
frequency is assumed to converge. -/
theorem tendsto_word100_and_one (a : ∀ i, EdgeAt digit carryA rawA i)
    (b : ∀ i, EdgeAt digit carryB rawB i)
    (hA : 2 / 5 ≤ liminf (mean (high rawA)) atTop)
    (hB : limsup (mean (possible101 rawB)) atTop ≤ 1 / 5) :
    Tendsto (mean (word100 digit)) atTop (𝓝 (1 / 5)) ∧
    Tendsto (mean (one digit)) atTop (𝓝 (2 / 5)) := by
  have lower := isBoundedUnder_of_eventually_ge (f := atTop) (.of_forall fun N =>
    (mean_bounds (f := high rawA) (fun i => by unfold high; split <;> decide) N).1)
  have upper := isBoundedUnder_of_eventually_le (f := atTop) (.of_forall fun N =>
    (mean_bounds (f := possible101 rawB) (fun i => by unfold possible101; split <;> decide) N).2)
  have close (ε : ℝ) (hε : 0 < ε) : ∀ᶠ N in atTop,
      |mean (word100 digit) N - 1 / 5| < ε ∧ |mean (one digit) N - 2 / 5| < ε := by
    have obsA := eventually_lt_of_lt_liminf (lt_of_lt_of_le (show 2 / 5 - ε / 5 < 2 / 5 by
      linarith) hA) lower
    have obsB := eventually_lt_of_limsup_lt (lt_of_le_of_lt hB (show 1 / 5 < 1 / 5 + ε / 5 by
      linarith)) upper
    have err := (tendsto_const_div_atTop_nhds_zero_nat (3 : ℝ)).eventually_lt_const
      (show 0 < ε / 5 by linarith)
    filter_upwards [obsA, obsB, err, eventually_gt_atTop 0] with N hL hU hE hN
    obtain ⟨wl, wu, dl, du⟩ := mean_count_bounds a b hN
    have unit_le : (1 : ℝ) / N ≤ 3 / N := by gcongr; norm_num
    constructor <;> apply abs_lt.mpr <;> constructor <;> linarith
  exact ⟨Metric.tendsto_nhds.mpr fun ε hε => (close ε hε).mono fun N h => by
      simpa only [Real.dist_eq] using h.1,
    Metric.tendsto_nhds.mpr fun ε hε => (close ε hε).mono fun N h => by
      simpa only [Real.dist_eq] using h.2⟩

/-- Actual binary digit with the terminating convention at dyadic rationals. -/
noncomputable def binaryDigit (x : ℝ) (i : ℕ) : ℤ := wordAt 2 1 x i

/-- The digit read by `wordAt` is the difference of successive scaled real prefixes. -/
theorem binaryDigit_eq_floor_difference (x : ℝ) (i : ℕ) :
    binaryDigit x i = ⌊(2 : ℝ) ^ (i + 1) * x⌋ - 2 * ⌊(2 : ℝ) ^ i * x⌋ := by
  have decomp : (2 : ℝ) ^ (i + 1) * x =
      2 * shift 2 x i + ((2 * ⌊(2 : ℝ) ^ i * x⌋ : ℤ) : ℝ) := by
    unfold shift Int.fract
    push_cast
    ring
  have nn : 0 ≤ 2 * shift 2 x i := mul_nonneg (by norm_num) (Int.fract_nonneg _)
  rw [decomp, Int.floor_add_intCast]
  unfold binaryDigit wordAt
  norm_num only [Nat.cast_ofNat, pow_one, Int.natCast_floor_eq_floor nn]
  omega

private theorem binaryDigits_100_iff (x : ℝ) (i : ℕ) :
    (binaryDigit x i = 1 ∧ binaryDigit x (i + 1) = 0 ∧ binaryDigit x (i + 2) = 0) ↔
      wordAt 2 3 x i = 4 := by
  have pre (k n : ℕ) : wordAt 2 (k + 1) x n / 2 = wordAt 2 k x n :=
    congrArg Fin.val (ConstraintSynthesis.wordPrefix_wordAtFin (k := k) (by decide) x n)
  have suf (k n : ℕ) : wordAt 2 (k + 1) x n % 2 ^ k = wordAt 2 k x (n + 1) :=
    congrArg Fin.val (ConstraintSynthesis.wordSuffix_wordAtFin (k := k) (by decide) x n)
  have p₀ := pre 1 i
  have p₁ := pre 2 i
  have p₂ := pre 1 (i + 1)
  have s₀ := suf 2 i
  have s₁ := suf 1 (i + 1)
  norm_num at p₀ p₁ p₂ s₀ s₁
  simp only [Nat.add_assoc, Nat.reduceAdd] at s₁
  unfold binaryDigit
  omega

/-- Equality of the empirical counts at every prefix length, including zero. -/
theorem mean_word100_eq_wordFreq (x : ℝ) (N : ℕ) :
    mean (word100 (binaryDigit x)) N = wordFreq 2 3 x 4 N := by
  simp only [mean, total, Nat.zero_add, word100, binaryDigits_100_iff, sum_boole,
    Int.cast_natCast, wordFreq, wordCount, wordAt]

/-- The empirical one-digit frequency in the same convention. -/
theorem mean_one_eq_digitFreq (x : ℝ) (N : ℕ) :
    mean (one (binaryDigit x)) N = digitFreq 2 x 1 N := by
  simp [mean, total, one, binaryDigit, sum_boole, digitFreq, wordFreq, wordCount, wordAt]

/-- The coupled frequency theorem for the binary expansion of a real number.
Its hypotheses on the observations are one-sided and involve only the raw streams. -/
theorem binary_frequencies_of_coupled_innovations (x : ℝ)
    (a : ∀ i, EdgeAt (binaryDigit x) carryA rawA i)
    (b : ∀ i, EdgeAt (binaryDigit x) carryB rawB i)
    (hA : 2 / 5 ≤ liminf (mean (high rawA)) atTop)
    (hB : limsup (mean (possible101 rawB)) atTop ≤ 1 / 5) :
    Tendsto (wordFreq 2 3 x 4) atTop (𝓝 (1 / 5)) ∧
    Tendsto (digitFreq 2 x 1) atTop (𝓝 (2 / 5)) ∧ ¬ ConstraintSynthesis.SimplyNormalIn 2 x := by
  obtain ⟨hw, hd⟩ := tendsto_word100_and_one a b hA hB
  rw [show mean (word100 (binaryDigit x)) = wordFreq 2 3 x 4 from
    funext (mean_word100_eq_wordFreq x)] at hw
  rw [show mean (one (binaryDigit x)) = digitFreq 2 x 1 from
    funext (mean_one_eq_digitFreq x)] at hd
  refine ⟨hw, hd, fun normal => ?_⟩
  have eq := tendsto_nhds_unique hd (normal 1 (by decide))
  norm_num at eq

open ConvergenceDynamics

/-- For calibrated frontiers of the same real number, admissibility follows
from the analytic bounds. Both remaining statistical inputs concern rational
prefix observations whenever the chosen approximants are rational. -/
theorem frequencies_of_calibrated_frontiers {x : ℝ} {A B : ℕ → ℝ}
    (a : Calibrated 2 x A) (b : Calibrated 2 x B)
    (hA : 2 / 5 ≤ liminf (mean (high (innovation 2 A))) atTop)
    (hB : limsup (mean (possible101 (innovation 2 B))) atTop ≤ 1 / 5) :
    Tendsto (wordFreq 2 3 x 4) atTop (𝓝 (1 / 5)) ∧
    Tendsto (digitFreq 2 x 1) atTop (𝓝 (2 / 5)) ∧ ¬ ConstraintSynthesis.SimplyNormalIn 2 x :=
  binary_frequencies_of_coupled_innovations x
    (ConvergenceRuns.edge_of_calibrated a) (ConvergenceRuns.edge_of_calibrated b) hA hB

end NormalityChecker.CoupledInnovationCertificate
