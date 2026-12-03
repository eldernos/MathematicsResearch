module

public import NormalityChecker.IntrinsicDiscovery

/-! # Arithmetic balance

Exact finite identities, inequalities, and reductions from Phase 44, including
specializations and corollaries. The Taylor and periodic certificates concern
their stated orbits and windows. The finite distribution formulas apply to
arbitrary tables.

The general limit criteria are kernel-verified as stated. Asymptotic and
infinite conclusions in Tracks A–H that use these results remain
`Lean-supported paper proof` where the paper supplies the remaining steps.
Other Track A–H paper claims retain their own evidence status.
-/

@[expose] public section

open Finset Filter Nat
open scoped BigOperators Topology
namespace NormalityChecker.ArithmeticBalance

open ConstraintSynthesis (SimplyNormalIn shift_succ_eq_fract_mul)
open SimpleNormalityKernel (digitFreq wordAt wordFreq wordCount)

section DigitMeans

/-- The greedy digit at time `n` is the digit in position `n+1`. -/
theorem greedy_digit_step (b : ℕ) (x : ℝ) (n : ℕ) :
    (wordAt b 1 x n : ℝ) = (b : ℝ) * shift b x n - shift b x (n + 1) := by
  rw [wordAt, pow_one, shift_succ_eq_fract_mul]
  have hz : 0 ≤ (b : ℝ) * shift b x n := mul_nonneg (Nat.cast_nonneg b) (Int.fract_nonneg _)
  have hf := congrArg (fun z : ℤ => (z : ℝ)) (Int.natCast_floor_eq_floor hz)
  push_cast at hf
  unfold Int.fract
  linarith

theorem radix_digit_sum (b : ℕ) (x : ℝ) (a L : ℕ) :
    ∑ n ∈ range L, (wordAt b 1 x (a + n) : ℝ) =
      ((b : ℝ) - 1) * (∑ n ∈ range L, shift b x (a + n)) +
        shift b x a - shift b x (a + L) := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [sum_range_succ, sum_range_succ, ih, greedy_digit_step, Nat.add_assoc]
    ring

private theorem binary_digit_cases (x : ℝ) (n : ℕ) :
    wordAt 2 1 x n = 0 ∨ wordAt 2 1 x n = 1 := by
  have hh := SimpleNormalityKernel.wordAt_lt (b := 2) (by decide) 1 x n
  norm_num at hh
  omega

noncomputable def flag (P : Prop) : ℝ := by
  classical
  exact if P then 1 else 0

private theorem flag_bounds (P : Prop) : 0 ≤ flag P ∧ flag P ≤ 1 := by
  classical
  by_cases h : P <;> simp [flag, h]

private theorem digit_freq_sum (b : ℕ) (x : ℝ) (d N : ℕ) :
    digitFreq b x d N = (∑ n ∈ range N, flag (wordAt b 1 x n = d)) / N := by
  classical
  unfold digitFreq wordFreq wordCount wordAt
  rw [card_filter, Nat.cast_sum]
  congr 1
  apply sum_congr rfl
  intro n _
  simp [flag, Nat.cast_ite]

private theorem binary_one_freq (x : ℝ) (N : ℕ) :
    digitFreq 2 x 1 N = (∑ n ∈ range N, (wordAt 2 1 x n : ℝ)) / N := by
  rw [digit_freq_sum]
  congr 1
  apply sum_congr rfl
  intro n _
  rcases binary_digit_cases x n with h | h <;> simp [flag, h]

theorem binary_one_freq_balance (x : ℝ) (N : ℕ) :
    digitFreq 2 x 1 N =
      (∑ n ∈ range N, shift 2 x n) / N + (shift 2 x 0 - shift 2 x N) / N := by
  rw [binary_one_freq]
  have hs := radix_digit_sum 2 x 0 N
  simp only [Nat.zero_add] at hs
  rw [hs]
  simp only [Nat.cast_ofNat]
  ring

private theorem binary_digit_freq_total (x : ℝ) {N : ℕ} (hN : 0 < N) :
    digitFreq 2 x 0 N + digitFreq 2 x 1 N = 1 := by
  rw [digit_freq_sum, digit_freq_sum, ← add_div, ← sum_add_distrib]
  have h : ∀ n : ℕ, flag (wordAt 2 1 x n = 0) + flag (wordAt 2 1 x n = 1) = 1 := by
    intro n
    rcases binary_digit_cases x n with h | h <;> simp [flag, h]
  simp [h, Nat.ne_of_gt hN]

private theorem tendsto_binary_boundary (x : ℝ) :
    Tendsto (fun N : ℕ => (shift 2 x 0 - shift 2 x N) / N) atTop (𝓝 0) := by
  apply squeeze_zero_norm (fun N => ?_) (tendsto_const_div_atTop_nhds_zero_nat (1 : ℝ))
  rw [Real.norm_eq_abs, abs_div, abs_of_nonneg (Nat.cast_nonneg (α := ℝ) N)]
  apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg N)
  unfold shift
  norm_num only [Nat.cast_ofNat, pow_zero, one_mul]
  have h0 := Int.fract_nonneg x
  have h1 := Int.fract_lt_one x
  have h2 := Int.fract_nonneg ((2 : ℝ)^N*x)
  have h3 := Int.fract_lt_one ((2 : ℝ)^N*x)
  exact abs_le.mpr ⟨by linarith, by linarith⟩

private theorem binary_simply_normal_iff_one (x : ℝ) :
    SimplyNormalIn 2 x ↔ Tendsto (digitFreq 2 x 1) atTop (𝓝 (1 / 2)) := by
  constructor
  · intro h
    exact h 1 (by decide)
  · intro h d hd
    have h' : Tendsto (fun N => 1 - digitFreq 2 x 1 N) atTop (𝓝 (1 / 2)) := by
      convert tendsto_const_nhds.sub h using 1
      norm_num
    have h0 : Tendsto (digitFreq 2 x 0) atTop (𝓝 (1 / 2)) := by
      apply h'.congr'
      filter_upwards [eventually_ge_atTop 1] with N hN
      linarith [binary_digit_freq_total x (show 0 < N by omega)]
    rcases show d = 0 ∨ d = 1 by omega with rfl | rfl
    · exact h0
    · exact h

/-- The binary state mean characterizes simple normality and has the same
lower and upper limits as the binary one-frequency. -/
theorem binary_simply_normal_iff_mean (x : ℝ) :
    let mean (N : ℕ) := (∑ n ∈ range N, shift 2 x n) / N
    (SimplyNormalIn 2 x ↔ Tendsto mean atTop (𝓝 (1 / 2))) ∧
      liminf (digitFreq 2 x 1) atTop = liminf mean atTop ∧
      limsup (digitFreq 2 x 1) atTop = limsup mean atTop := by
  dsimp only
  let mean (N : ℕ) := (∑ n ∈ range N, shift 2 x n) / N
  let boundary (N : ℕ) := (shift 2 x 0 - shift 2 x N) / N
  change (SimplyNormalIn 2 x ↔ Tendsto mean atTop (𝓝 (1 / 2))) ∧
    liminf (digitFreq 2 x 1) atTop = liminf mean atTop ∧
    limsup (digitFreq 2 x 1) atTop = limsup mean atTop
  have hboundary : Tendsto boundary atTop (𝓝 0) := tendsto_binary_boundary x
  have hfreq : mean + boundary = digitFreq 2 x 1 :=
    funext fun N => (binary_one_freq_balance x N).symm
  have hmean : digitFreq 2 x 1 - boundary = mean := by rw [← hfreq, add_sub_cancel_right]
  have hlo : IsBoundedUnder (· ≥ ·) atTop mean :=
    isBoundedUnder_of_eventually_ge (Eventually.of_forall fun N =>
      div_nonneg (sum_nonneg fun n _ => Int.fract_nonneg _) (Nat.cast_nonneg N))
  have hhi : IsBoundedUnder (· ≤ ·) atTop mean := by
    apply isBoundedUnder_of_eventually_le (a := 1)
    filter_upwards [eventually_gt_atTop (0 : ℕ)] with N hN
    apply (div_le_one (by exact_mod_cast hN)).2
    calc
      ∑ n ∈ range N, shift 2 x n ≤ ∑ _n ∈ range N, (1 : ℝ) :=
        sum_le_sum fun _ _ => (Int.fract_lt_one _).le
      _ = N := by simp
  have hbLo := hboundary.isBoundedUnder_ge
  have hbHi := hboundary.isBoundedUnder_le
  refine ⟨?_, ?_, ?_⟩
  · rw [binary_simply_normal_iff_one]
    constructor
    · intro h
      rw [← hmean]
      simpa only [Pi.sub_def, sub_zero] using h.sub hboundary
    · intro h
      rw [← hfreq]
      simpa only [Pi.add_def, add_zero] using h.add hboundary
  · have lower := le_liminf_add hlo hhi hbLo hbHi.isCobounded_ge
    have upper := liminf_add_le hbLo hbHi hlo hhi.isCobounded_ge
    rw [hfreq, hboundary.liminf_eq, add_zero] at lower
    rw [add_comm boundary mean, hfreq, hboundary.limsup_eq, zero_add] at upper
    exact le_antisymm upper lower
  · have lower := le_limsup_add hhi hlo.isCobounded_le hbHi hbLo
    have upper := limsup_add_le hlo hhi hbLo.isCobounded_le hbHi
    rw [hfreq, hboundary.liminf_eq, add_zero] at lower
    rw [hfreq, hboundary.limsup_eq, add_zero] at upper
    exact le_antisymm upper lower

end DigitMeans

section TaylorWrap

/-- The scaled tail after the first `n` Taylor terms at one half. -/
noncomputable def logTail (n : ℕ) : ℝ := (2 : ℝ) ^ n * Real.log 2 - logPrefix n

/-- Closed finite sum for the existing rational Taylor recurrence. -/
theorem log_prefix_sum (n : ℕ) :
    logPrefix n = ∑ i ∈ range n, (2 : ℚ) ^ (n - 1 - i) / (i + 1) := by
  induction n with
  | zero => simp [logPrefix]
  | succ n ih =>
    rw [logPrefix, ih, sum_range_succ, mul_sum]
    have h : (∑ i ∈ range n, 2 * ((2 : ℚ) ^ (n - 1 - i) / (i + 1))) =
        ∑ i ∈ range n, (2 : ℚ) ^ (n + 1 - 1 - i) / (i + 1) := by
      apply sum_congr rfl
      intro i hi
      have := mem_range.mp hi
      rw [show n + 1 - 1 - i = n - 1 - i + 1 by omega, pow_succ]
      ring
    rw [h]
    simp

theorem log_tail_step (n : ℕ) : logTail (n + 1) = 2 * logTail n - 1 / (n + 1) := by
  simp only [logTail, logPrefix, pow_succ, Rat.cast_add, Rat.cast_mul, Rat.cast_div,
    Rat.cast_natCast, Rat.cast_one, Rat.cast_ofNat]
  ring

private theorem log_tail_antitone : Antitone logTail := by
  apply antitone_nat_of_succ_le
  intro n
  rw [log_tail_step]
  have ht : logTail n ≤ 1 / (n + 1 : ℝ) := (logTwo_tail_bounds n).2
  linarith

noncomputable def logWrap (n : ℕ) : ℤ := ⌊Int.fract (logPrefix n : ℝ) + logTail n⌋

theorem log_wrap_identity (n : ℕ) :
    shift 2 (Real.log 2) n = Int.fract (logPrefix n : ℝ) + logTail n - logWrap n := by
  unfold shift logWrap
  rw [← Int.fract_sub_intCast _ ⌊(logPrefix n : ℝ)⌋]
  congr 1
  unfold logTail Int.fract
  ring

private theorem log_wrap_flag (n : ℕ) :
    logWrap n = 0 ∨ logWrap n = 1 := by
  have ht : 0 ≤ logTail n ∧ logTail n ≤ 1 := by
    refine ⟨(logTwo_tail_bounds n).1, (logTwo_tail_bounds n).2.trans ?_⟩
    exact (div_le_iff₀ (by positivity)).2 (by linarith [Nat.cast_nonneg (α := ℝ) n])
  have h0 := Int.fract_nonneg (logPrefix n : ℝ)
  have h1 := Int.fract_lt_one (logPrefix n : ℝ)
  have hlo : 0 ≤ logWrap n := Int.floor_nonneg.mpr (by linarith)
  have hhi : logWrap n < 2 := Int.floor_lt.mpr (by push_cast; linarith)
  omega

theorem log_wrap_iff (n : ℕ) : logWrap n = 1 ↔ shift 2 (Real.log 2) n < logTail n := by
  have h := log_wrap_identity n
  have h0 := Int.fract_nonneg (logPrefix n : ℝ)
  have h1 := Int.fract_lt_one (logPrefix n : ℝ)
  rcases log_wrap_flag n with hw | hw <;> rw [hw] at h ⊢ <;> push_cast at h <;>
    constructor <;> intro hh <;> first | contradiction | rfl | linarith

private theorem log_wrap_back {n : ℕ}
    (hd : wordAt 2 1 (Real.log 2) n = 0) (h : logWrap (n + 1) = 1) :
    logWrap n = 1 := by
  have hstep := greedy_digit_step 2 (Real.log 2) n
  rw [hd] at hstep
  rw [log_wrap_iff] at h ⊢
  have := log_tail_antitone (Nat.le_succ n)
  have hz : 0 ≤ shift 2 (Real.log 2) n := Int.fract_nonneg _
  norm_num at hstep
  linarith

theorem log_wrap_forces_zero {n : ℕ} (hn : 0 < n) (hw : logWrap n = 1) :
    wordAt 2 1 (Real.log 2) n = 0 := by
  have h := (log_wrap_iff n).mp hw
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have ht : logTail n ≤ 1 / 2 := (logTwo_tail_bounds n).2.trans
    ((div_le_div_iff_of_pos_left (by norm_num) (by positivity) (by norm_num)).2 (by linarith))
  unfold wordAt
  norm_num only [Nat.cast_ofNat, pow_one]
  exact Nat.floor_eq_zero.mpr (by linarith)

noncomputable def logRationalCarry (n : ℕ) : ℤ :=
  ⌊(logPrefix (n + 1) : ℝ)⌋ - 2 * ⌊(logPrefix n : ℝ)⌋

theorem log_rational_carry (n : ℕ) :
    logRationalCarry n = (wordAt 2 1 (Real.log 2) n : ℤ) + 2 * logWrap n - logWrap (n+1) := by
  have he (j : ℕ) : (⌊(2 : ℝ)^j * Real.log 2⌋ : ℝ) =
      (⌊(logPrefix j : ℝ)⌋ : ℝ) + logWrap j := by
    have h := log_wrap_identity j
    unfold shift logTail Int.fract at h
    norm_num only [Nat.cast_ofNat] at h
    linarith
  have h := greedy_digit_step 2 (Real.log 2) n
  unfold shift Int.fract at h
  norm_num only [Nat.cast_ofNat] at h
  rw [he, he, pow_succ] at h
  have hh : (logRationalCarry n : ℝ) =
      (wordAt 2 1 (Real.log 2) n : ℝ) + 2 * (logWrap n : ℝ) - logWrap (n+1) := by
    unfold logRationalCarry
    push_cast
    linarith
  exact_mod_cast hh

/-- Recover the positive wrap flag from a carry symbol other than one.
A carry symbol of one leaves the flag unchanged. -/
theorem log_carry_symbols {n : ℕ} (hn : 0 < n) :
    (logRationalCarry n = 1 → logWrap n = logWrap (n+1)) ∧
      (logRationalCarry n ≠ 1 → logWrap n = logRationalCarry n / 2) := by
  have h := log_rational_carry n
  rcases log_wrap_flag n with h0 | h0 <;> rcases log_wrap_flag (n+1) with h1 | h1
  · rcases binary_digit_cases (Real.log 2) n with hd | hd <;>
      simp [h0, h1, hd] at h ⊢ <;> omega
  · have hd : wordAt 2 1 (Real.log 2) n = 1 := by
      rcases binary_digit_cases (Real.log 2) n with hd | hd
      · have := log_wrap_back hd h1
        omega
      · exact hd
    simp [h0, h1, hd] at h ⊢
    omega
  all_goals
    have hd := log_wrap_forces_zero hn h0
    simp [h0, h1, hd] at h ⊢
    omega

/-- A finite run of carry symbols equal to one preserves the positive wrap
flag, which is recovered from the terminal carry symbol. -/
theorem log_carry_run_recovery {n L : ℕ} (hn : 0 < n)
    (hrun : ∀ j < L, logRationalCarry (n+j) = 1) (hend : logRationalCarry (n+L) ≠ 1) :
    logWrap n = logRationalCarry (n+L) / 2 := by
  have he : logWrap n = logWrap (n+L) := by
    clear hend
    induction L with
    | zero => simp
    | succ L ih =>
      exact (ih (fun j hj => hrun j (by omega))).trans
        ((log_carry_symbols (n := n+L) (by omega)).1 (hrun L (by omega)))
  exact he.trans ((log_carry_symbols (n := n+L) (by omega)).2 hend)

end TaylorWrap

section CollectiveCarry

/-- First-order carry of the sum of the fractional states. -/
noncomputable def collectiveCarry {ι : Type*} [Fintype ι] (b : ℕ) (x : ι → ℝ) (n : ℕ) : ℤ :=
  ⌊∑ i, shift b (x i) n⌋

theorem collective_carry_state {ι : Type*} [Fintype ι] (b : ℕ) (x : ι → ℝ) (n : ℕ) :
    shift b (∑ i, x i) n = ∑ i, shift b (x i) n - collectiveCarry b x n := by
  let z : ℤ := ∑ i, ⌊(b : ℝ) ^ n * x i⌋
  unfold collectiveCarry
  change Int.fract ((b : ℝ)^n * ∑ i, x i) = Int.fract (∑ i, shift b (x i) n)
  rw [← Int.fract_sub_intCast _ z, mul_sum]
  congr 1
  unfold z shift Int.fract
  push_cast
  rw [sum_sub_distrib]

theorem two_component_carry (b : ℕ) (x y : ℝ) (n : ℕ) :
    shift b (x+y) n = shift b x n + shift b y n - ⌊shift b x n + shift b y n⌋ := by
  simpa [collectiveCarry, Fin.sum_univ_two] using
    (collective_carry_state b (![x,y] : Fin 2 → ℝ) n)

theorem collective_binary_digit_balance {ι : Type*} [Fintype ι] (x : ι → ℝ) (N : ℕ) :
    ∑ n ∈ range N, (wordAt 2 1 (∑ i, x i) n : ℝ) =
      (∑ i, ∑ n ∈ range N, (wordAt 2 1 (x i) n : ℝ)) -
        (∑ n ∈ range N, (collectiveCarry 2 x n : ℝ)) -
        collectiveCarry 2 x 0 + collectiveCarry 2 x N := by
  have h (y : ℝ) := radix_digit_sum 2 y 0 N
  norm_num only [Nat.cast_ofNat, Nat.zero_add, sub_self, sub_add_cancel, one_mul] at h
  rw [h, collective_carry_state, collective_carry_state]
  simp_rw [h, collective_carry_state, sum_sub_distrib]
  rw [sum_comm (s := range N), sum_add_distrib]
  ring

private theorem fract_neg_with_boundary (u : ℝ) :
    Int.fract (-u) = 1 - Int.fract u - flag (Int.fract u = 0) := by
  by_cases h : Int.fract u = 0
  · have hu : u = (⌊u⌋ : ℝ) := by
      have := Int.fract_add_floor u
      linarith
    conv_lhs => rw [hu]
    simp [flag, h, ← Int.cast_neg]
  · simp [flag, h, Int.fract_neg h]

theorem reflected_carry_defect (u w : ℝ) :
    (Int.fract w - Int.fract u) + (Int.fract (-w) - Int.fract (-u)) =
      flag (Int.fract u = 0) - flag (Int.fract w = 0) := by
  rw [fract_neg_with_boundary, fract_neg_with_boundary]
  ring

/-- In the abstract complementary-block model, the finite block value `1 + e`
has one binary 1 and no carry out of the two-bit block. Identifying these
blocks with the real factorial or square series is a paper step in Track A. -/
theorem pair_complement_block (e : Fin 2) :
    (1 + e.val) / 2 + (1 + e.val) % 2 = 1 ∧
      (1 + e.val) / 2 = e.val ∧ (1 + e.val) / 4 = 0 := by
  decide +revert

/-- The abstract sequence formed by adjoining each given bit to its complement. -/
def pairBit (e : ℕ → Fin 2) (n : ℕ) : ℕ :=
  if n % 2 = 0 then (e (n/2)).val else 1 - (e (n/2)).val

/-- The first `N` complete pairs of the abstract model contain exactly `N`
ones. Applying this balance law to a real series requires identifying its
greedy digits with the model. -/
theorem pair_complement_prefix (e : ℕ → Fin 2) (N : ℕ) :
    ∑ n ∈ range (2*N), pairBit e n = N := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [show 2*(N+1) = (2*N+1)+1 by omega, sum_range_succ, sum_range_succ, ih]
    have he := (e N).isLt
    simp [pairBit, show (2*N+1) / 2 = N by omega, show (2*N+1) % 2 = 1 by omega]
    omega

/-- Aligned complementary binary pairs force simple normality, including
prefixes ending inside a pair. The hypothesis concerns the actual greedy digits
of `x` and must be established separately for a specific real series. -/
theorem pair_complement_simply_normal (x : ℝ)
    (hp : ∀ n, wordAt 2 1 x (2*n) + wordAt 2 1 x (2*n+1) = 1) :
    SimplyNormalIn 2 x := by
  have hsum (M : ℕ) : ∑ n ∈ range (2*M), wordAt 2 1 x n = M := by
    induction M with
    | zero => simp
    | succ M ih =>
      rw [show 2*(M+1) = (2*M+1)+1 by omega, sum_range_succ, sum_range_succ, ih,
        add_assoc, hp]
  have hbound (N : ℕ) : |(∑ n ∈ range N, (wordAt 2 1 x n : ℝ)) - N/2| ≤ 1 := by
    have hcast (M : ℕ) : (∑ n ∈ range (2*M), (wordAt 2 1 x n : ℝ)) = M := by
      exact_mod_cast hsum M
    rcases Nat.even_or_odd N with ⟨M,hM⟩ | ⟨M,hM⟩
    · rw [show N = 2*M by omega, hcast]
      push_cast
      ring_nf
      norm_num
    · rw [show N = 2*M+1 by omega, sum_range_succ, hcast]
      push_cast
      rcases binary_digit_cases x (2*M) with hd | hd <;> rw [hd] <;>
        apply abs_le.mpr <;> constructor <;> linarith
  rw [binary_simply_normal_iff_one]
  have hh : Tendsto (fun N : ℕ => digitFreq 2 x 1 N - 1/2) atTop (𝓝 0) := by
    apply squeeze_zero_norm' ?_ (tendsto_const_div_atTop_nhds_zero_nat (1 : ℝ))
    filter_upwards [eventually_ge_atTop 1] with N hN
    rw [Real.norm_eq_abs, binary_one_freq]
    have hn : (N : ℝ) ≠ 0 := by exact_mod_cast (show N ≠ 0 by omega)
    rw [show (∑ n ∈ range N, (wordAt 2 1 x n : ℝ))/N - 1/2 =
      ((∑ n ∈ range N, (wordAt 2 1 x n : ℝ))-N/2)/N by field_simp,
      abs_div, abs_of_nonneg (Nat.cast_nonneg (α := ℝ) N)]
    exact div_le_div_of_nonneg_right (hbound N) (Nat.cast_nonneg _)
  convert hh.add (tendsto_const_nhds (x := (1/2 : ℝ))) using 1
  · ext N
    ring
  · norm_num

end CollectiveCarry

section Rays

/-- Every positive index lies on a unique prime-power ray with prime-free seed. -/
theorem prime_ray_unique {p : ℕ} (hp : p.Prime) {n : ℕ} (hn : 0 < n) :
    ∃! q : ℕ × ℕ, ¬p ∣ q.1 ∧ q.1 * p^q.2 = n := by
  refine ⟨(ordCompl[p] n, n.factorization p), ⟨Nat.not_dvd_ordCompl hp hn.ne', ?_⟩, ?_⟩
  · simpa [mul_comm] using Nat.ordProj_mul_ordCompl_eq_self n p
  · rintro ⟨m,j⟩ ⟨hm, he⟩
    have hm0 : m ≠ 0 := by intro h; simp [h] at he; omega
    have hj : n.factorization p = j := by
      rw [← he, Nat.factorization_mul hm0 (pow_ne_zero _ hp.ne_zero), Finsupp.add_apply,
        Nat.factorization_eq_zero_of_not_dvd hm, Nat.factorization_pow_self hp, zero_add]
    apply Prod.ext
    · simpa [← he, mul_comm] using (Nat.ordCompl_pow_mul_of_not_dvd j hp hm).symm
    · exact hj.symm

theorem binary_three_free_rays {n : ℕ} (hn : 0 < n) :
    ∃! q : ℕ × ℕ, ¬3 ∣ q.1 ∧ q.1 * 3^q.2 = n :=
  prime_ray_unique (by decide) hn

theorem ternary_odd_five_free_rays {n : ℕ} (hn : Odd n) :
    ∃! q : ℕ × ℕ, (Odd q.1 ∧ ¬5 ∣ q.1) ∧ q.1 * 5^q.2 = n := by
  obtain ⟨q, ⟨hq, he⟩, hu⟩ := prime_ray_unique (p := 5) (by decide)
    (show 0 < n by obtain ⟨k,h⟩ := hn; omega)
  have hodd : Odd q.1 := by
    rw [← he, Nat.odd_mul] at hn
    exact hn.1
  exact ⟨q, ⟨⟨hodd,hq⟩,he⟩, fun r hr => hu r ⟨hr.1.2,hr.2⟩⟩

def sevenRayIndices : Finset ℕ := {15, 20, 21, 28, 30, 35, 42}

theorem seven_ray_diagonal :
    (∑ m ∈ sevenRayIndices, (-1 : ℚ)^m / m) = 0 ∧
      (sevenRayIndices.image (fun n => ordCompl[3] n)).card = 7 ∧
      ∀ m ∈ sevenRayIndices, 15 ≤ m ∧ m < 3 * 15 := by
  decide +kernel

/-- Integer numerator test for the isolated large-prime contribution. -/
theorem large_prime_seed_obstruction {K q : ℕ} (S : Finset ℕ)
    (hS : ∀ i ∈ S, 0 < i ∧ i ≤ K) (hq : K * K.factorial < q)
    (hH : (∑ i ∈ S, (-1 : ℤ)^i * (K.factorial / i : ℕ)) ≠ 0) :
    ¬ (q : ℤ) ∣ ∑ i ∈ S, (-1 : ℤ)^i * (K.factorial / i : ℕ) := by
  have hc : S.card ≤ K := by
    simpa using card_le_card (s := S) (t := Icc 1 K) fun i hi =>
      mem_Icc.mpr ⟨(hS i hi).1, (hS i hi).2⟩
  have hbound : |∑ i ∈ S, (-1 : ℤ)^i * (K.factorial / i : ℕ)| ≤ (K : ℤ) * K.factorial := by
    calc
      _ ≤ ∑ i ∈ S, |(-1 : ℤ)^i * (K.factorial / i : ℕ)| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ _ ∈ S, (K.factorial : ℤ) := by
        apply sum_le_sum
        intro i _
        rw [abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul, abs_of_nonneg (Nat.cast_nonneg _)]
        exact_mod_cast Nat.div_le_self K.factorial i
      _ ≤ _ := by
        simp only [sum_const, nsmul_eq_mul]
        exact mul_le_mul_of_nonneg_right (by exact_mod_cast hc) (Nat.cast_nonneg _)
  intro hd
  obtain ⟨j,hj⟩ := hd
  have hj0 : j ≠ 0 := by intro he; simp [he] at hj; exact hH hj
  have hja : 1 ≤ |j| := by have := abs_pos.mpr hj0; omega
  rw [hj, abs_mul, abs_of_nonneg (Nat.cast_nonneg q)] at hbound
  have := mul_le_mul_of_nonneg_left hja (Nat.cast_nonneg (α := ℤ) q)
  have hq' : (K : ℤ) * K.factorial < q := by exact_mod_cast hq
  nlinarith

private theorem three_power_double_neg (k : ℕ) :
    (3 : ℤ)^(k+1) ∣ (2 : ℤ)^((3 : ℕ)^k)+1 := by
  induction k with
  | zero => norm_num
  | succ k ih =>
    obtain ⟨t,ht⟩ := ih
    let y : ℤ := 2^((3 : ℕ)^k)
    change y+1 = 3^(k+1)*t at ht
    rw [_root_.pow_succ (3 : ℕ), pow_mul, _root_.pow_succ (3 : ℤ)]
    refine ⟨t * (3^k*t*(y+1)-y), ?_⟩
    change y^3+1 = (3^(k+1)*3) * (t*(3^k*t*(y+1)-y))
    calc
      _ = (y+1)*((y+1)^2-3*y) := by ring
      _ = (3^(k+1)*t)*((3^(k+1)*t)*(y+1)-3*y) := by rw [← ht]; ring
      _ = _ := by rw [_root_.pow_succ (3 : ℤ) k]; ring

/-- The seven-ray diagonal has no 3-pole. Its cleared numerator uses common
denominator `420 * 3^k * 2^(42*3^k)`, whose 3-part is `3^(k+1)`. -/
theorem seven_ray_pole_clearing (k : ℕ) :
    (3 : ℤ)^(k+1) ∣ ∑ m ∈ sevenRayIndices,
      (420 / (m : ℤ)) * (2 : ℤ)^((3 : ℕ)^k*(42-m)) := by
  let q : ℕ := 3^(k+1)
  have hp : (2 : ZMod q)^((3 : ℕ)^k) = -1 := by
    have h := (ZMod.intCast_zmod_eq_zero_iff_dvd _ q).2 (by
      simpa [q] using three_power_double_neg k)
    push_cast at h
    exact eq_neg_of_add_eq_zero_left h
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ q).1
  rw [Int.cast_sum]
  simp only [Int.cast_mul, Int.cast_pow, Int.cast_ofNat, pow_mul, hp]
  norm_num [sevenRayIndices, sum_insert]

end Rays

section LocalModels

/-- A disjoint bank of blocks contributes exactly the sum of its lengths. -/
theorem block_coverage {ι : Type*} [DecidableEq ι] (blocks : Finset ι)
    (start length : ι → ℕ)
    (hdis : (blocks : Set ι).PairwiseDisjoint fun j => Ico (start j) (start j + length j)) :
    (blocks.biUnion fun j => Ico (start j) (start j + length j)).card =
      ∑ j ∈ blocks, length j := by
  classical
  rw [card_biUnion hdis]
  simp

/-- Model discrepancies and indicator errors spend separate budgets on the
covered set. The finite inequality uses `b` only to set the target count
`covered.card / b`, so it also holds at `b = 0` with the usual Lean division. -/
theorem local_model_frequency_bounds {b N : ℕ} (hN : 0 < N)
    {covered : Finset ℕ} (hcovered : covered ⊆ range N)
    (actual model : ℕ → Prop) {B E : ℝ}
    (hB : |(∑ n ∈ covered, flag (model n)) - (covered.card : ℝ)/b| ≤ B)
    (hE : |∑ n ∈ covered, (flag (actual n) - flag (model n))| ≤ E) :
    max 0 ((covered.card / (b : ℝ) - B - E) / N) ≤
        (∑ n ∈ range N, flag (actual n)) / N ∧
      (∑ n ∈ range N, flag (actual n)) / N ≤
        min 1 ((covered.card / (b : ℝ) + B + E + N - covered.card) / N) := by
  classical
  have hnr : (0 : ℝ) < N := by exact_mod_cast hN
  have bounds (T : Finset ℕ) : 0 ≤ ∑ n ∈ T, flag (actual n) ∧
      ∑ n ∈ T, flag (actual n) ≤ T.card := by
    refine ⟨sum_nonneg fun n _ => (flag_bounds (actual n)).1, ?_⟩
    simpa using (sum_le_sum (s := T) fun n _ => (flag_bounds (actual n)).2)
  have hsplit := sum_sdiff hcovered (f := fun n => flag (actual n))
  have hcount : (((range N \ covered).card : ℕ) : ℝ) = N - covered.card := by
    have hh := card_sdiff_add_card_eq_card hcovered
    apply eq_sub_iff_add_eq.mpr
    exact_mod_cast (hh.trans (card_range N))
  have hrest := bounds (range N \ covered)
  rw [hcount] at hrest
  rw [sum_sub_distrib] at hE
  refine ⟨max_le (div_nonneg (bounds _).1 hnr.le) ((div_le_div_iff_of_pos_right hnr).2 ?_),
    le_min ((div_le_one hnr).2 (by simpa using (bounds (range N)).2))
      ((div_le_div_iff_of_pos_right hnr).2 ?_)⟩
  · linarith [(abs_le.mp hB).1, (abs_le.mp hE).1, hrest.1]
  · linarith [(abs_le.mp hB).2, (abs_le.mp hE).2, hrest.2]

open Classical in
/-- The indicator error is bounded by the number of positions where the tests disagree. -/
theorem local_model_mismatch_budget (S : Finset ℕ) (actual model : ℕ → Prop) :
    |∑ n ∈ S, (flag (actual n) - flag (model n))| ≤
      ((S.filter fun n => ¬ (actual n ↔ model n)).card : ℝ) := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  rw [card_filter, Nat.cast_sum]
  apply sum_le_sum
  intro n _
  by_cases ha : actual n <;> by_cases hm : model n <;> norm_num [flag, ha, hm]

end LocalModels

section Marginals

/-- Sliding a shorter-word test from prefixes to suffixes changes just two starts. -/
theorem sliding_marginal_identity (test : ℕ → Prop) (N : ℕ) :
    (∑ n ∈ range N, flag (test (n+1))) - (∑ n ∈ range N, flag (test n)) =
      flag (test N) - flag (test 0) := by
  rw [← sum_sub_distrib]
  exact sum_range_sub (fun n => flag (test n)) N

theorem sliding_marginal_bound (test : ℕ → Prop) (N : ℕ) :
    |((∑ n ∈ range N, flag (test (n+1))) - (∑ n ∈ range N, flag (test n))) / N|
      ≤ 1/N := by
  rw [sliding_marginal_identity, abs_div, abs_of_nonneg (Nat.cast_nonneg (α := ℝ) N)]
  exact div_le_div_of_nonneg_right
    (abs_le.mpr ⟨by linarith [(flag_bounds (test N)).1, (flag_bounds (test 0)).2],
      by linarith [(flag_bounds (test N)).2, (flag_bounds (test 0)).1]⟩) (Nat.cast_nonneg N)

theorem sliding_marginal_tendsto_zero (test : ℕ → Prop) :
    Tendsto (fun N : ℕ =>
      ((∑ n ∈ range N, flag (test (n+1))) - (∑ n ∈ range N, flag (test n))) / N)
      atTop (𝓝 0) := by
  apply squeeze_zero_norm _ (tendsto_const_div_atTop_nhds_zero_nat (1 : ℝ))
  intro N
  rw [Real.norm_eq_abs]
  exact sliding_marginal_bound test N

variable {b : ℕ}

/-- The zero-margin residual on an interior slice of a table of radix `b`.
In the order-extension formulas below this definition is used at radix `b+1`. -/
noncomputable def centerTable (P : Fin b → Fin b → ℚ) (a c : Fin b) : ℚ :=
  P a c - (∑ j, P a j) / b - (∑ i, P i c) / b + (∑ i, ∑ j, P i j) / (b : ℚ)^2

private theorem centered_row_sum (P : Fin (b+1) → Fin (b+1) → ℚ) (a : Fin (b+1)) :
    ∑ c, centerTable P a c = 0 := by
  simp only [centerTable, sum_add_distrib, sum_sub_distrib, sum_const,
    nsmul_eq_mul, ← sum_div]
  rw [sum_comm (f := fun x y => P y x)]
  simp only [Finset.card_univ, Fintype.card_fin]
  field_simp
  ring

private theorem centered_column_sum (P : Fin (b+1) → Fin (b+1) → ℚ) (c : Fin (b+1)) :
    ∑ a, centerTable P a c = 0 := by
  simp only [centerTable, sum_add_distrib, sum_sub_distrib, sum_const,
    nsmul_eq_mul, ← sum_div]
  simp only [Finset.card_univ, Fintype.card_fin]
  field_simp
  ring

/-- Complete an endpoint table by taking digit zero as the reference digit. -/
def completeTable (A : Fin b → Fin b → ℚ) : Fin (b+1) → Fin (b+1) → ℚ :=
  Fin.cases (Fin.cons (∑ i, ∑ j, A i j) (fun j => -∑ i, A i j))
    (fun i => Fin.cons (-∑ j, A i j) (A i))

theorem complete_table_marginals (A : Fin b → Fin b → ℚ) :
    (∀ a, ∑ c, completeTable A a c = 0) ∧ (∀ c, ∑ a, completeTable A a c = 0) := by
  constructor
  · intro a
    refine Fin.cases ?_ (fun i => ?_) a
    · simp [completeTable, Fin.sum_univ_succ, sum_comm (f := fun x y => A y x)]
    · simp [completeTable, Fin.sum_univ_succ]
  · intro c
    refine Fin.cases ?_ (fun j => ?_) c <;> simp [completeTable, Fin.sum_univ_succ]

theorem complete_table_unique (P : Fin (b+1) → Fin (b+1) → ℚ)
    (hr : ∀ a, ∑ c, P a c = 0) (hc : ∀ c, ∑ a, P a c = 0) :
    completeTable (fun i j => P i.succ j.succ) = P := by
  have row (a : Fin (b+1)) : P a 0 = -∑ j : Fin b, P a j.succ := by
    simpa [Fin.sum_univ_succ, eq_neg_iff_add_eq_zero] using hr a
  have col (c : Fin (b+1)) : P 0 c = -∑ i : Fin b, P i.succ c := by
    simpa [Fin.sum_univ_succ, eq_neg_iff_add_eq_zero] using hc c
  funext a c
  refine Fin.cases (Fin.cases ?_ (fun j => ?_) c) (fun i => Fin.cases ?_ (fun j => ?_) c) a
  · simp only [completeTable, Fin.cases_zero, Fin.cons_zero]
    rw [col 0]
    simp_rw [row, sum_neg_distrib, neg_neg]
  · simpa [completeTable] using (col j.succ).symm
  · simpa [completeTable] using (row i.succ).symm
  · simp [completeTable]

/-- Tables with both endpoint marginals zero, indexed by interior word. -/
def zeroMargins (b m : ℕ) : Submodule ℚ ((Fin m → Fin (b+1)) → Fin (b+1) → Fin (b+1) → ℚ) where
  carrier := {P | (∀ u a, ∑ c, P u a c = 0) ∧ (∀ u c, ∑ a, P u a c = 0)}
  zero_mem' := by simp
  add_mem' := by
    rintro P Q ⟨hr,hc⟩ ⟨hr',hc'⟩
    exact ⟨fun u a => by simp [sum_add_distrib, hr u a, hr' u a],
      fun u c => by simp [sum_add_distrib, hc u c, hc' u c]⟩
  smul_mem' := by
    rintro z P ⟨hr,hc⟩
    exact ⟨fun u a => by simp only [Pi.smul_apply, smul_eq_mul, ← mul_sum, hr u a, mul_zero],
      fun u c => by simp only [Pi.smul_apply, smul_eq_mul, ← mul_sum, hc u c, mul_zero]⟩

noncomputable def marginCoordinates (b m : ℕ) :
    zeroMargins b m ≃ₗ[ℚ] ((Fin m → Fin (b+1)) × Fin b × Fin b → ℚ) where
  toFun P z := P.val z.1 z.2.1.succ z.2.2.succ
  invFun A := ⟨fun u => completeTable fun i j => A (u,i,j),
    ⟨fun u => (complete_table_marginals _).1, fun u => (complete_table_marginals _).2⟩⟩
  left_inv P := Subtype.ext (funext fun u => complete_table_unique _ (P.property.1 u) (P.property.2 u))
  right_inv A := by funext ⟨u,i,j⟩; simp [completeTable]
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- For radix `b+1`, each length-`m` interior slice has `b^2` free endpoint entries. -/
theorem independent_order_extension_dimension (b m : ℕ) :
    Module.finrank ℚ (zeroMargins b m) = (b+1)^m * b^2 := by
  rw [(marginCoordinates b m).finrank_eq, Module.finrank_fintype_fun_eq_card]
  simp [pow_two]

/-- Stability in the free endpoint entries of a radix-`b+1` table with fixed marginals. -/
theorem endpoint_contrast_stability {P : Fin (b+1) → Fin (b+1) → ℚ} {E : ℚ} (hb : 0 < b) (hE : 0 ≤ E)
    (h : ∀ i j : Fin b, |centerTable P i.succ j.succ| ≤ E) (a c : Fin (b+1)) :
    |centerTable P a c| ≤ (b : ℚ)^2 * E := by
  have hs (f : Fin b → ℚ) (hf : ∀ i, |f i| ≤ E) : |∑ i, f i| ≤ b*E :=
    (abs_sum_le_sum_abs _ _).trans (by simpa using sum_le_sum (s := univ) fun i _ => hf i)
  have hd : ∀ i : Fin b, |∑ j : Fin b, centerTable P i.succ j.succ| ≤ b*E :=
    fun i => hs _ (h i)
  have hbR : (1 : ℚ) ≤ b := by exact_mod_cast hb
  have hsq : (b : ℚ)*b ≤ (b : ℚ)^2 := by rw [pow_two]
  have hb1 : (b : ℚ) ≤ (b : ℚ)^2 := by nlinarith [mul_nonneg (sub_nonneg.mpr hbR) (Nat.cast_nonneg (α := ℚ) b)]
  have h1 : (1 : ℚ) ≤ (b : ℚ)^2 := le_trans hbR hb1
  rw [← complete_table_unique (centerTable P) (centered_row_sum P) (centered_column_sum P)]
  refine Fin.cases (Fin.cases ?_ (fun j => ?_) c) (fun i => Fin.cases ?_ (fun j => ?_) c) a
  · simp only [completeTable, Fin.cases_zero, Fin.cons_zero]
    apply (abs_sum_le_sum_abs _ _).trans
    calc
      _ ≤ ∑ _ : Fin b, (b : ℚ)*E := sum_le_sum fun i _ => hd i
      _ ≤ _ := by simpa [← mul_assoc] using mul_le_mul_of_nonneg_right hsq hE
  · simp only [completeTable, Fin.cases_zero, Fin.cons_succ, abs_neg]
    exact (hs _ (fun i => h i j)).trans (mul_le_mul_of_nonneg_right hb1 hE)
  · simp only [completeTable, Fin.cases_succ, Fin.cons_zero, abs_neg]
    exact (hd i).trans (mul_le_mul_of_nonneg_right hb1 hE)
  · exact (h i j).trans (by simpa using mul_le_mul_of_nonneg_right h1 hE)

end Marginals

section Walsh

def bitSign (a : Fin 2) : ℚ := if a = 0 then 1 else -1

/-- Binary functions serve as masks, with the value 1 marking a selected coordinate. -/
def walsh {m : ℕ} (s u : Fin m → Fin 2) : ℚ :=
  ∏ i, if s i = 0 then 1 else bitSign (u i)

private theorem walsh_coordinate (a c : Fin 2) :
    ∑ d : Fin 2, (if a = 0 then 1 else bitSign d) * (if c = 0 then 1 else bitSign d) =
      if a = c then 2 else 0 := by
  fin_cases a <;> fin_cases c <;> norm_num [Fin.sum_univ_two, bitSign]

theorem walsh_duality {m : ℕ} (s t : Fin m → Fin 2) :
    ∑ u : Fin m → Fin 2, walsh s u * walsh t u = if s = t then (2 : ℚ)^m else 0 := by
  classical
  unfold walsh
  simp_rw [← prod_mul_distrib]
  rw [← Fintype.prod_sum (fun i (a : Fin 2) =>
    (if s i = 0 then 1 else bitSign a) * (if t i = 0 then 1 else bitSign a))]
  simp_rw [walsh_coordinate]
  by_cases h : s = t
  · simp [h]
  · obtain ⟨i,hi⟩ : ∃ i, s i ≠ t i := by
      by_contra! hc
      exact h (funext hc)
    rw [ite_eq_right h]
    exact prod_eq_zero (mem_univ i) (ite_eq_right hi)

private theorem walsh_symmetric {m : ℕ} (s u : Fin m → Fin 2) : walsh s u = walsh u s := by
  apply prod_congr rfl
  intro i _
  generalize s i = a
  generalize u i = c
  fin_cases a <;> fin_cases c <;> decide

theorem walsh_inversion {m : ℕ} (F : (Fin m → Fin 2) → ℚ) (u : Fin m → Fin 2) :
    ∑ s, (∑ v, F v * walsh s v) * walsh s u = (2 : ℚ)^m * F u := by
  classical
  simp_rw [sum_mul]
  rw [sum_comm]
  simp_rw [mul_assoc, ← mul_sum]
  have hk (v : Fin m → Fin 2) :
      (∑ s, walsh s v * walsh s u) = if v = u then (2 : ℚ)^m else 0 := by
    simpa only [walsh_symmetric v, walsh_symmetric u] using walsh_duality v u
  simp only [hk, mul_ite, mul_zero, sum_ite_eq', mem_univ, ite_true]
  ring

/-- Endpoint correlation against an interior Walsh mask. -/
def anchoredWalsh {m : ℕ} (P : (Fin m → Fin 2) → Fin 2 → Fin 2 → ℚ)
    (s : Fin m → Fin 2) : ℚ :=
  ∑ u, (∑ a, ∑ c, P u a c * bitSign a * bitSign c) * walsh s u

theorem anchored_walsh_count (m : ℕ) : Fintype.card (Fin m → Fin 2) = 2^m := by
  simp

theorem anchored_walsh_reconstruction {m : ℕ}
    (P : (Fin m → Fin 2) → Fin 2 → Fin 2 → ℚ) (u : Fin m → Fin 2) (a c : Fin 2) :
    P u a c = ((∑ j, P u a j) + (∑ i, P u i c)) / 2 -
      (∑ i, ∑ j, P u i j) / 4 +
      bitSign a * bitSign c * (∑ s, anchoredWalsh P s * walsh s u) / (2 : ℚ)^(m+2) := by
  classical
  unfold anchoredWalsh
  rw [walsh_inversion, pow_add]
  have h : (2 : ℚ)^m ≠ 0 := by positivity
  rw [show (2 : ℚ)^2 = 4 by norm_num]
  rw [show bitSign a * bitSign c *
      ((2 : ℚ)^m * ∑ i, ∑ j, P u i j * bitSign i * bitSign j) / (2^m*4) =
        bitSign a * bitSign c * (∑ i, ∑ j, P u i j * bitSign i * bitSign j) / 4 by
    field_simp]
  fin_cases a <;> fin_cases c <;> simp [Fin.sum_univ_two, bitSign] <;> ring

theorem binary_transition_correlation (P : Fin 2 → Fin 2 → ℚ)
    (hm : ∑ a, ∑ c, P a c = 1) :
    (∑ a, ∑ c, P a c * bitSign a * bitSign c) = 1 - 2 * (P 0 1 + P 1 0) := by
  simp [Fin.sum_univ_two, bitSign] at hm ⊢
  linarith

theorem binary_correlation_zero_iff (P : Fin 2 → Fin 2 → ℚ) (hm : ∑ a, ∑ c, P a c = 1) :
    (∑ a, ∑ c, P a c * bitSign a * bitSign c) = 0 ↔ P 0 1 + P 1 0 = 1/2 := by
  rw [binary_transition_correlation P hm]
  constructor <;> intro h <;> linarith

end Walsh

section Contrasts

/-- A rational centered digit indicator, with counting measure on the alphabet. -/
def digitContrast {b : ℕ} (i a : Fin b) : ℚ := (if a = i then 1 else 0) - 1/(b : ℚ)

/-- A centered digit contrast has zero sum over the alphabet of radix `b+1`. -/
theorem digit_contrast_zero_mean {b : ℕ} (i : Fin (b+1)) :
    ∑ a, digitContrast i a = 0 := by
  classical
  simp [digitContrast, sum_sub_distrib, show (↑b + 1 : ℚ) ≠ 0 by positivity]

theorem zero_mean_contrast_reconstruction {b : ℕ} (f : Fin (b+1) → ℚ)
    (hf : ∑ a, f a = 0) (a : Fin (b+1)) :
    f a = ∑ i : Fin b, f i.succ * (digitContrast i.succ a - digitContrast 0 a) := by
  classical
  have h0 : f 0 = -∑ i : Fin b, f i.succ := by
    simpa [Fin.sum_univ_succ, eq_neg_iff_add_eq_zero] using hf
  refine Fin.cases ?_ (fun j => ?_) a
  · rw [h0, ← sum_neg_distrib]
    apply sum_congr rfl
    intro i _
    simp [digitContrast, eq_comm (a := (0 : Fin (b+1)))]
    ring
  · simp [digitContrast, mul_ite]

theorem contrast_eliminates_marginals {b : ℕ} (P : Fin (b+1) → Fin (b+1) → ℚ)
    (i j : Fin (b+1)) :
    ∑ a, ∑ c, P a c * digitContrast i a * digitContrast j c = centerTable P i j := by
  classical
  have hc (a : Fin (b+1)) :
      ∑ c, P a c * digitContrast j c = P a j - (∑ c, P a c) * (1 / (b+1 : ℚ)) := by
    simp [digitContrast, mul_sub, sum_sub_distrib, mul_ite, ← sum_mul]
  calc
    _ = ∑ a, (∑ c, P a c * digitContrast j c) * digitContrast i a := by
      simp_rw [sum_mul]
      apply sum_congr rfl
      intro a _
      apply sum_congr rfl
      intro c _
      ring
    _ = _ := by
      simp_rw [hc]
      simp [digitContrast, sub_mul, mul_sub, sum_sub_distrib, mul_ite, ← sum_mul, centerTable]
      field_simp
      ring

end Contrasts

section Symmetry

/-- A permutation that pairs each value with its complement forces a mean of
one half on a nonempty finite index set. -/
theorem complement_involution_pairing {ι : Type*} [Fintype ι] (e : Equiv.Perm ι)
    (u : ι → ℝ) (h : ∀ i, u (e i) = 1 - u i) :
    2 * ∑ i, u i = Fintype.card ι := by
  classical
  have he := Equiv.sum_comp e u
  simp_rw [h, sum_sub_distrib] at he
  simp at he
  linarith

theorem complemented_digit_counts (x : ℝ) (N : ℕ)
    (hx : ∀ n ≤ N, shift 2 x n ≠ 0) :
    ∑ n ∈ range N, ((wordAt 2 1 x n : ℝ) + wordAt 2 1 (1-x) n) = N := by
  have hs (n : ℕ) (hn : n ≤ N) : shift 2 (1-x) n = 1 - shift 2 x n := by
    have he : (2 : ℝ)^n * (1-x) = ((2^n : ℤ) : ℝ) + -((2 : ℝ)^n*x) := by
      push_cast
      ring
    unfold shift
    norm_num only [Nat.cast_ofNat]
    rw [he, Int.fract_intCast_add]
    apply Int.fract_neg
    simpa only [shift, Nat.cast_ofNat] using hx n hn
  calc
    _ = ∑ _ ∈ range N, (1 : ℝ) := by
      apply sum_congr rfl
      intro n hn
      have := mem_range.mp hn
      rw [greedy_digit_step, greedy_digit_step, hs n (by omega), hs (n+1) (by omega)]
      push_cast
      ring
    _ = _ := by simp

/-- An abstract bias-direction obstruction for a statistic reflected by
`x ↦ 1 - x` on an admissible set. -/
theorem complement_bias_direction_barrier (F : ℝ → ℝ) (ok : ℝ → Prop)
    (hF : ∀ x, F (1-x) = 1 - F x) (hok : ∀ x, ok x → ok (1-x)) {g : ℝ}
    (hupper : ∀ x, ok x → F x ≤ g) {x : ℝ} (hx : ok x) :
    1-g ≤ F x ∧ F x ≤ g := by
  have hi := hupper (1-x) (hok x hx)
  rw [hF] at hi
  exact ⟨by linarith, hupper x hx⟩

theorem two_sided_digit_mass (x : ℝ) {N : ℕ} (hN : 0 < N)
    (hx : ∀ n ≤ N, shift 2 x n ≠ 0) {U V : ℝ}
    (hU : (∑ n ∈ range N, (wordAt 2 1 x n : ℝ)) ≤ U)
    (hV : (∑ n ∈ range N, (wordAt 2 1 (1-x) n : ℝ)) ≤ V) :
    1 - V/N ≤ digitFreq 2 x 1 N ∧ digitFreq 2 x 1 N ≤ U/N := by
  have h := complemented_digit_counts x N hx
  rw [sum_add_distrib] at h
  rw [binary_one_freq]
  have hp : (0 : ℝ) < N := by exact_mod_cast hN
  rw [le_div_iff₀ hp, div_le_div_iff_of_pos_right hp]
  constructor
  · field_simp
    linarith
  · exact hU

theorem binary_simply_normal_of_two_mass_budgets (x : ℝ)
    (hx : ∀ n, shift 2 x n ≠ 0) (U V : ℕ → ℝ)
    (hU : ∀ N, (∑ n ∈ range N, (wordAt 2 1 x n : ℝ)) ≤ U N)
    (hV : ∀ N, (∑ n ∈ range N, (wordAt 2 1 (1-x) n : ℝ)) ≤ V N)
    (hUp : Tendsto (fun N => U N/N) atTop (𝓝 (1/2)))
    (hVp : Tendsto (fun N => V N/N) atTop (𝓝 (1/2))) :
    SimplyNormalIn 2 x := by
  rw [binary_simply_normal_iff_one]
  have hlow : Tendsto (fun N => 1-V N/N) atTop (𝓝 (1/2)) := by
    convert tendsto_const_nhds.sub hVp using 1
    norm_num
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' hlow hUp
  · filter_upwards [eventually_ge_atTop 1] with N hN
    exact (two_sided_digit_mass x (by omega) (fun n _ => hx n) (hU N) (hV N)).1
  · filter_upwards [eventually_ge_atTop 1] with N hN
    exact (two_sided_digit_mass x (by omega) (fun n _ => hx n) (hU N) (hV N)).2

end Symmetry

section PeriodicModels

/-- An odd-length period has an integral one-count separated from half the length. -/
theorem odd_period_bias {T : ℕ} (hT : Odd T) (ones : ℕ) :
    1/(2*(T : ℚ)) ≤ |ones/(T : ℚ) - 1/2| := by
  have hp : (0 : ℚ) < T := by obtain ⟨k,hk⟩ := hT; exact_mod_cast (show 0 < T by omega)
  have hn : 2*ones ≠ T := by obtain ⟨k,hk⟩ := hT; omega
  have hr : (1 : ℚ) ≤ |2*(ones : ℚ) - T| := by
    rcases lt_or_gt_of_ne hn with h | h
    · rw [abs_of_nonpos (show (2 : ℚ)*ones - T ≤ 0 by
          exact sub_nonpos.mpr (by exact_mod_cast (show 2*ones ≤ T by omega)))]
      have hh : 2*ones+1 ≤ T := by omega
      have hh' : (2 : ℚ)*ones+1 ≤ T := by exact_mod_cast hh
      linarith
    · rw [abs_of_nonneg (show 0 ≤ (2 : ℚ)*ones - T by
          exact sub_nonneg.mpr (by exact_mod_cast (show T ≤ 2*ones by omega)))]
      have hh : T+1 ≤ 2*ones := by omega
      have hh' : (T : ℚ)+1 ≤ 2*ones := by exact_mod_cast hh
      linarith
  rw [show (ones : ℚ)/T-1/2 = (2*ones-T)/(2*T) by field_simp,
    abs_div, abs_of_pos (show 0 < 2*(T : ℚ) by positivity)]
  exact div_le_div_of_nonneg_right hr (by positivity)

def residueBit {q : ℕ} (r : ZMod q) : ℕ := if q ≤ 2*r.val then 1 else 0

private theorem residue_shift {q : ℕ} [NeZero q] (a : ZMod q) (j : ℕ) :
    shift 2 ((a.val : ℝ) / q) j = (((2 : ZMod q)^j * a).val : ℝ) / q := by
  rw [shift, ← mul_div_assoc, ← Nat.cast_pow, ← Nat.cast_mul,
    Int.fract_div_natCast_eq_div_natCast_mod, ← ZMod.val_natCast]
  simp only [Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat, ZMod.natCast_zmod_val]

private theorem residue_digit {q : ℕ} [NeZero q] (a : ZMod q) (j : ℕ) :
    wordAt 2 1 ((a.val : ℝ) / q) j = residueBit ((2 : ZMod q)^j * a) := by
  let r := (2 : ZMod q)^j * a
  rw [wordAt, pow_one, residue_shift]
  change ⌊2 * ((r.val : ℝ) / q)⌋₊ = residueBit r
  have hq : (0 : ℝ) < q := by exact_mod_cast NeZero.pos q
  have hr : (r.val : ℝ) < q := by exact_mod_cast r.val_lt
  have hlo : 0 ≤ 2 * ((r.val : ℝ) / q) := by positivity
  have hhi : 2 * ((r.val : ℝ) / q) < 2 := by linarith [(div_lt_one hq).2 hr]
  unfold residueBit
  split_ifs with h
  · apply (Nat.floor_eq_iff hlo).2
    refine ⟨?_, by rwa [Nat.cast_one, one_add_one_eq_two]⟩
    rw [Nat.cast_one, ← mul_div_assoc, le_div_iff₀ hq, one_mul]
    exact_mod_cast h
  · apply (Nat.floor_eq_iff hlo).2
    refine ⟨by simpa using hlo, ?_⟩
    rw [Nat.cast_zero, zero_add, ← mul_div_assoc, div_lt_iff₀ hq, one_mul]
    exact_mod_cast Nat.lt_of_not_ge h

/-- A modular half turn pairs each greedy binary digit of `a.val / q` with
its complement `h` positions later. -/
theorem cyclotomic_half_turn {q : ℕ} [NeZero q] (hodd : Odd q) (h : ℕ)
    (a : ZMod q) (hpow : (2 : ZMod q)^h = -1)
    (hn : ∀ j, (2 : ZMod q)^j * a ≠ 0) (j : ℕ) :
    wordAt 2 1 ((a.val : ℝ) / q) j + wordAt 2 1 ((a.val : ℝ) / q) (j+h) = 1 := by
  rw [residue_digit, residue_digit]
  let r := (2 : ZMod q)^j * a
  let : NeZero r := ⟨hn j⟩
  have hr : r.val < q := r.val_lt
  have hx : (2 : ZMod q)^(j+h)*a = -r := by rw [pow_add, hpow]; ring
  rw [hx]
  change residueBit r + residueBit (-r) = 1
  unfold residueBit
  rw [ZMod.val_neg_of_ne_zero]
  obtain ⟨k,hk⟩ := hodd
  split_ifs <;> omega

/-- The greedy binary digits of `a.val / q` repeat after `h+h` positions,
with exactly `h` ones in the initial period. -/
theorem cyclotomic_period_balance {q : ℕ} [NeZero q] (hodd : Odd q) (h : ℕ)
    (a : ZMod q) (hpow : (2 : ZMod q)^h = -1)
    (hn : ∀ j, (2 : ZMod q)^j * a ≠ 0) :
    (∑ j ∈ range (h+h), wordAt 2 1 ((a.val : ℝ) / q) j) = h ∧
      ∀ j, wordAt 2 1 ((a.val : ℝ) / q) (j+(h+h)) = wordAt 2 1 ((a.val : ℝ) / q) j := by
  have hp := cyclotomic_half_turn hodd h a hpow hn
  constructor
  · rw [sum_range_add, ← sum_add_distrib]
    simp only [add_comm h, hp]
    simp
  · intro j
    have hfirst := hp j
    have hsecond := hp (j+h)
    rw [Nat.add_assoc] at hsecond
    omega

end PeriodicModels

section PartitionBanks

def completedDepthPacket : List ℕ :=
  [5,7,14,71,87,98,142,147,174,284,355,514,686,2048,2056,2058,2059]

def inputDepth (n : ℕ) : ℕ := n + n.factorization 2

theorem four_tied_atoms_depth_drop :
    (completedDepthPacket.filter (fun n => inputDepth n = 2059)).length = 4 ∧
    (∀ n ∈ completedDepthPacket, inputDepth n ≤ 2059) ∧
    ((completedDepthPacket.map IntrinsicDiscovery.packetAtom).sum).den = 2^2058 := by
  refine ⟨?_, ?_, ?_⟩
  · decide +kernel
  · simp only [completedDepthPacket, List.mem_cons, List.not_mem_nil, or_false]
    intro n hn
    rcases hn with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl |
      rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  · decide +kernel

/-- The two disjoint four-atom seeds in the same binary lifting class
both lose one 2-adic column. The odd denominators of these scaled
seed sums are recorded separately from the completed dyadic packet. -/
theorem simultaneous_four_atom_seed_drop :
    let A := [2048,2056,2058,2059]
    let B := [10240,10248,10250,10251]
    let scale (E : ℕ) (S : List ℕ) := (S.map fun n => (2 : ℚ)^(E-n)/n).sum
    Disjoint A.toFinset B.toFinset ∧
      (∀ n ∈ A, inputDepth n = 2059) ∧ (∀ n ∈ B, inputDepth n = 10251) ∧
      (scale 2059 A).den % 2 = 1 ∧ (scale 10251 B).den % 2 = 1 ∧
      (scale 2059 A).num % 4 = 2 ∧ (scale 10251 B).num % 4 = 2 := by
  dsimp only
  refine ⟨by decide, ?_, ?_, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel⟩
  · intro n hn
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hn
    rcases hn with rfl | rfl | rfl | rfl <;> decide +kernel
  · intro n hn
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hn
    rcases hn with rfl | rfl | rfl | rfl <;> decide +kernel

def periodicPopcount (n w : ℕ) : ℕ := (Nat.digits 2 (w % (2^n-1))).sum

/-- The period-five instance of the cap-two limitation. The two raw rows have
equal spans and packet weights, but periodic carrying puts their one-counts
on opposite sides of half the period. -/
theorem cap_two_popcounts_insufficient :
    (Nat.digits 2 27).sum = 4 ∧ (Nat.digits 2 29).sum = 4 ∧
    (Nat.digits 2 16).sum = 1 ∧
    16 ≤ (27 : ℕ) ∧ (27 : ℕ) % 2 = 1 ∧
    16 ≤ (29 : ℕ) ∧ (29 : ℕ) % 2 = 1 ∧
    2 * periodicPopcount 5 (27+16) < 5 ∧ 5 < 2 * periodicPopcount 5 (29+16) := by
  decide +kernel

/-- If each successive record minimum is at most `R` times its predecessor,
the minimum after `L` steps is at most `R^L` times the initial one. -/
theorem variable_overlap_record_bound (start : ℕ → ℕ) (i L R : ℕ)
    (hstep : ∀ j < L, start (i+j+1) ≤ R * start (i+j)) :
    start (i+L) ≤ R^L * start i := by
  induction L with
  | zero => simp
  | succ L ih =>
    have ht := ih (fun j hj => hstep j (by omega))
    exact (hstep L (by omega)).trans (by rw [_root_.pow_succ', mul_assoc]; gcongr)

end PartitionBanks

section SignedDigits

private theorem fract_eq_sub_floor_of_cell {u : ℝ} (k : ℤ)
    (hl : (k : ℝ) ≤ u) (hu : u < (k : ℝ)+1) : Int.fract u = u - k := by
  unfold Int.fract
  rw [Int.floor_eq_iff.mpr ⟨hl,hu⟩]

/-- Nonzero signed digits obtained by subtracting the binary expansions of
`3*x` and `x` occur exactly at these two half-open intervals. -/
def nafRegion (u : ℝ) : Prop :=
  (1/6 ≤ u ∧ u < 1/3) ∨ (2/3 ≤ u ∧ u < 5/6)

theorem naf_orbit_set {u : ℝ} (hl : 0 ≤ u) (hu : u < 1) :
    (1/2 ≤ Int.fract (3*u) ↔ ¬ (1/2 ≤ u)) ↔ nafRegion u := by
  have hz : Int.fract (3*u) = 3*u - (⌊3*u⌋ : ℝ) := rfl
  have h0 : (0 : ℤ) ≤ ⌊3*u⌋ := Int.floor_nonneg.mpr (by linarith)
  have h3 : ⌊3*u⌋ < 3 := Int.floor_lt.mpr (by norm_num; linarith)
  have hb := Int.floor_eq_iff.mp (rfl : ⌊3*u⌋ = ⌊3*u⌋)
  interval_cases h : ⌊3*u⌋ <;> norm_num only [h, Int.cast_ofNat, Int.cast_zero, Int.cast_one] at hz hb <;>
    unfold nafRegion <;> rw [hz] <;> push Not <;> rcases hb with ⟨hb1,hb2⟩ <;>
    grind

private theorem naf_next_phase {u : ℝ} (h : nafRegion u) :
    1/3 ≤ Int.fract (2*u) ∧ Int.fract (2*u) < 2/3 := by
  rcases h with h | h
  · rw [fract_eq_sub_floor_of_cell 0 (by norm_num; linarith [h.1]) (by norm_num; linarith [h.2])]
    norm_num
    exact ⟨by linarith [h.1], by linarith [h.2]⟩
  · rw [fract_eq_sub_floor_of_cell 1 (by norm_num; linarith [h.1]) (by norm_num; linarith [h.2])]
    norm_num
    exact ⟨by linarith [h.1], by linarith [h.2]⟩

theorem naf_nonadjacent {u : ℝ} (h : nafRegion u) : ¬ nafRegion (Int.fract (2*u)) := by
  have ht := naf_next_phase h
  intro he
  rcases he with he | he <;> linarith [ht.1, ht.2, he.1, he.2]

private theorem binary_digit_one_iff (x : ℝ) (n : ℕ) :
    wordAt 2 1 x n = 1 ↔ 1/2 ≤ shift 2 x n := by
  have hb := binary_digit_cases x n
  have hh : 1 ≤ wordAt 2 1 x n ↔ 1/2 ≤ shift 2 x n := by
    unfold wordAt
    change 1 ≤ ⌊(2 : ℝ)^1 * shift 2 x n⌋₊ ↔ _
    have h0 : 0 ≤ (2 : ℝ)^1 * shift 2 x n := mul_nonneg (by positivity) (Int.fract_nonneg _)
    rw [Nat.le_floor_iff h0]
    norm_num
    constructor <;> intro h <;> linarith
  rw [← hh]
  omega

theorem naf_digit_charges (x : ℝ) {n : ℕ} (h : nafRegion (shift 2 x n)) :
    (wordAt 2 1 x (n+1) = 0 ∧ wordAt 2 1 x (n+2) = 1) ∨
      (wordAt 2 1 x (n+1) = 1 ∧ wordAt 2 1 x (n+2) = 0) := by
  have h1 := naf_next_phase h
  have hs := shift_succ_eq_fract_mul 2 x n
  norm_num only [Nat.cast_ofNat] at hs
  rw [← hs] at h1
  have hg := greedy_digit_step 2 x (n+1)
  have hlo := h1.1
  have hhi := h1.2
  rcases binary_digit_cases x (n+1) with hd | hd
  · left
    refine ⟨hd, (binary_digit_one_iff x (n+2)).2 ?_⟩
    rw [hd] at hg
    norm_num at hg
    linarith
  · right
    refine ⟨hd, ?_⟩
    have hh := (binary_digit_one_iff x (n+1)).1 hd
    have hlt : shift 2 x (n+2) < 1/2 := by
      rw [hd] at hg
      norm_num at hg
      linarith
    rcases binary_digit_cases x (n+2) with hz | ho
    · exact hz
    · exact (hlt.not_ge ((binary_digit_one_iff x (n+2)).1 ho)).elim

open Classical in
/-- An event charges each bit value at a distinct index in the next two positions. -/
theorem naf_charging_bound (x : ℝ) (d : Fin 2) (N : ℕ) :
    ((range N).filter fun n => nafRegion (shift 2 x n)).card ≤
      ((range (N+2)).filter fun n => wordAt 2 1 x n = d.val).card := by
  classical
  let charge (n : ℕ) := if wordAt 2 1 x (n+1) = d.val then n+1 else n+2
  have cb (n : ℕ) : n+1 ≤ charge n ∧ charge n ≤ n+2 := by
    unfold charge
    split_ifs <;> omega
  apply card_le_card_of_injOn charge
  · intro n hn
    rw [mem_coe, mem_filter] at hn ⊢
    refine ⟨mem_range.mpr (by have := cb n; have := mem_range.mp hn.1; omega), ?_⟩
    have hd := d.isLt
    rcases naf_digit_charges x hn.2 with hc | hc <;>
      unfold charge <;> split_ifs <;> simp_all <;> omega
  · intro i hi j hj hij
    rw [mem_coe, mem_filter] at hi hj
    have step (k : ℕ) (hk : nafRegion (shift 2 x k)) :
        ¬ nafRegion (shift 2 x (k+1)) := by
      rw [shift_succ_eq_fract_mul]
      exact naf_nonadjacent hk
    have hb := cb i
    have hc := cb j
    have hi' := step i hi.2
    have hj' := step j hj.2
    by_contra h
    have ht : i = j+1 ∨ j = i+1 := by omega
    rcases ht with rfl | rfl
    · exact hj' hi.2
    · exact hi' hj.2

end SignedDigits

section ExactLaws

open Polynomial

/-- A combination of translates of `X^d` is constant exactly when its
moments of orders below `d` vanish. Its value is the remaining moment. -/
theorem polynomial_phase_relation {ι : Type*} (S : Finset ι) (s c : ι → ℤ) (d : ℕ) :
    (∑ i ∈ S, C (c i) * (X+C (s i))^d) = C (∑ i ∈ S, c i * (s i)^d) ↔
      ∀ r < d, ∑ i ∈ S, c i * (s i)^r = 0 := by
  have hcoeff (k : ℕ) : (∑ i ∈ S, C (c i) * (X+C (s i))^d).coeff k =
      (d.choose k : ℤ) * ∑ i ∈ S, c i * (s i)^(d-k) := by
    simp only [finsetSum_coeff, coeff_C_mul, coeff_X_add_C_pow, mul_sum]
    apply sum_congr rfl
    intro i _
    ring
  constructor
  · intro h r hr
    have hk : d-r ≠ 0 := by omega
    have hc : (d.choose (d-r) : ℤ) ≠ 0 := by
      exact_mod_cast (Nat.choose_pos (show d-r ≤ d by omega)).ne'
    have he := congrArg (fun P : ℤ[X] => P.coeff (d-r)) h
    rw [hcoeff, coeff_C, ite_eq_right hk, show d-(d-r) = r by omega] at he
    exact (mul_eq_zero.mp he).resolve_left hc
  · intro h
    ext k
    rw [hcoeff, coeff_C]
    by_cases hk : k = 0
    · subst k
      simp
    · rw [ite_eq_right hk]
      rcases le_or_gt k d with hkd | hkd
      · rw [h (d-k) (by omega), mul_zero]
      · rw [Nat.choose_eq_zero_of_lt hkd, Nat.cast_zero, zero_mul]

/-- The discrete geometric factor of a one-relation polynomial phase vanishes
at a primitive radix root exactly when its width is divisible by the radix. -/
theorem relation_geometric_factor {K : Type*} [Field K] {b : ℕ} {z : K}
    (hz : IsPrimitiveRoot z b) (hb : 1 < b) (a : ℕ) :
    (∑ j ∈ range a, z^j) = 0 ↔ b ∣ a := by
  have hn : z ≠ 1 := hz.ne_one hb
  have h := geom_sum_mul z a
  constructor
  · intro ha
    rw [ha, zero_mul] at h
    exact hz.dvd_of_pow_eq_one _ (sub_eq_zero.mp h.symm)
  · intro ha
    rw [(hz.pow_eq_one_iff_dvd a).mpr ha, sub_self] at h
    exact (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr hn)

/-- Algebraic vanishing criterion for a finite product of geometric sums at a
primitive root, multiplied by a nonzero scalar. It supplies the discrete factor
step of the paper's Fourier argument. -/
theorem relation_fourier_divisibility {K : Type*} [Field K] {b : ℕ} {z c : K}
    (hz : IsPrimitiveRoot z b) (hb : 1 < b) (hc : c ≠ 0)
    {ι : Type*} (I : Finset ι) (width : ι → ℕ) :
    c * (∏ i ∈ I, ∑ j ∈ range (width i), z^j) = 0 ↔ ∃ i ∈ I, b ∣ width i := by
  have he : c * (∏ i ∈ I, ∑ j ∈ range (width i), z^j) = 0 ↔
      (∏ i ∈ I, ∑ j ∈ range (width i), z^j) = 0 := by
    exact mul_eq_zero.trans (or_iff_right hc)
  rw [he, prod_eq_zero_iff]
  simp_rw [relation_geometric_factor hz hb]

/-- Numerator of the cleared Lambert prefix, with levels indexed from zero. -/
def chainNumerator (b : ℕ) (a : ℕ → ℕ) (k : ℕ) : ℕ :=
  1 + ∑ j ∈ range k, ∑ i ∈ range (a k), if a j ∣ i then b^i else 0

/-- The count is finite by strict growth, which gives `n < i+1` for divisors of positive `i`. -/
def chainDivisorCount (a : ℕ → ℕ) (i : ℕ) : ℕ :=
  ((range (i+1)).filter fun j => a j ∣ i).card

theorem lambert_chain_reflection (b : ℕ) (a : ℕ → ℕ) (k : ℕ)
    (ha : StrictMono a) (h0 : 0 < a 0) :
    chainNumerator b a k = k+1 +
      ∑ i ∈ Ico 1 (a k), chainDivisorCount a i * b^i := by
  have hg (n : ℕ) : n < a n := by
    induction n with
    | zero => exact h0
    | succ n ih =>
      have hh : a n < a (n+1) := ha (by omega)
      omega
  unfold chainNumerator
  rw [sum_comm]
  have hI : range (a k) = insert 0 (Ico 1 (a k)) := by
    ext i
    simp only [mem_range, mem_insert, mem_Ico]
    have := hg k
    omega
  rw [hI, sum_insert (by simp)]
  simp only [dvd_zero, pow_zero, ite_true, sum_const, card_range, nsmul_eq_mul, mul_one]
  rw [← add_assoc]
  change 1+k+_ = k+1+_
  rw [Nat.add_comm 1 k]
  congr 1
  apply sum_congr rfl
  intro i hi
  have him := mem_Ico.mp hi
  rw [← sum_filter, sum_const, nsmul_eq_mul]
  have he : (range k).filter (fun j => a j ∣ i) = (range (i+1)).filter (fun j => a j ∣ i) := by
    ext j
    simp only [mem_filter, mem_range]
    constructor
    · rintro ⟨_, hj⟩
      have := le_of_dvd (show 0 < i by omega) hj
      have := hg j
      exact ⟨by omega,hj⟩
    · rintro ⟨_,hj⟩
      refine ⟨lt_of_not_ge fun hkj => ?_,hj⟩
      have := ha.monotone hkj
      have := le_of_dvd (show 0 < i by omega) hj
      omega
  rw [he, chainDivisorCount]
  rfl

private theorem lambert_geometric_row {b a m : ℕ} (hb : 2 ≤ b) (ha : 0 < a) :
    (∑ i ∈ range (a*m), if a ∣ i then (b : ℚ)^i else 0) =
      ((b : ℚ)^(a*m)-1)/((b : ℚ)^a-1) := by
  rw [← sum_filter]
  have he : (∑ i ∈ range m, ((b : ℚ)^a)^i) =
      ∑ i ∈ (range (a*m)).filter (fun i => a ∣ i), (b : ℚ)^i := by
    refine sum_nbij' (fun i => a*i) (fun i => i/a) ?_ ?_ ?_ ?_ ?_
    · intro i hi
      exact mem_filter.mpr ⟨mem_range.mpr (Nat.mul_lt_mul_of_pos_left (mem_range.mp hi) ha), dvd_mul_right _ _⟩
    · intro i hi
      exact mem_range.mpr ((Nat.div_lt_iff_lt_mul ha).mpr (by
        rw [mul_comm]
        exact mem_range.mp (mem_filter.mp hi).1))
    · intro i _
      rw [Nat.mul_div_cancel_left _ ha]
    · intro i hi
      exact Nat.mul_div_cancel' (mem_filter.mp hi).2
    · intro i _
      rw [pow_mul]
  have hb' : (1 : ℚ) < b := by exact_mod_cast (show 1 < b by omega)
  have hn : (b : ℚ)^a - 1 ≠ 0 := sub_ne_zero.mpr (one_lt_pow₀ hb' ha.ne').ne'
  rw [← he, eq_div_iff hn, geom_sum_mul, pow_mul]

/-- The reflected integer is the rational Lambert prefix with its
denominator cleared and the next term's leading digit included. -/
theorem lambert_chain_cleared_prefix {b : ℕ} (hb : 2 ≤ b) (a : ℕ → ℕ) (k : ℕ)
    (hpos : ∀ j < k, 0 < a j) (hdvd : ∀ j < k, a j ∣ a k) :
    (chainNumerator b a k : ℚ) =
      1 + ((b : ℚ)^(a k)-1) * ∑ j ∈ range k, 1/((b : ℚ)^(a j)-1) := by
  unfold chainNumerator
  push_cast
  rw [mul_sum]
  congr 1
  apply sum_congr rfl
  intro j hj
  have hj' := mem_range.mp hj
  obtain ⟨m,hm⟩ := hdvd j hj'
  rw [hm, lambert_geometric_row hb (hpos j hj')]
  ring

/-- A tail-cell bound turns the reflected Lambert integer into the greedy
prefix of the number represented by the prefix and tail. -/
theorem lambert_chain_prefix_from_tail {b k : ℕ} (hb : 2 ≤ b) (a : ℕ → ℕ) (x : ℚ)
    (ha : StrictMono a) (h0 : 0 < a 0) (hd : ∀ j < k, a j ∣ a k)
    (h : let T := (b : ℚ)^(a k)*x -
          ((b : ℚ)^(a k)-1) * (∑ j ∈ range k, 1/((b : ℚ)^(a j)-1)) - 1
         0 ≤ T ∧ T < 1) :
    ⌊(b : ℚ)^(a k)*x⌋ =
      (k : ℤ) + 1 + ∑ i ∈ Ico 1 (a k), (chainDivisorCount a i : ℤ) * (b : ℤ)^i := by
  have hpos (j : ℕ) (_ : j < k) : 0 < a j := h0.trans_le (ha.monotone (Nat.zero_le j))
  have hprefix := lambert_chain_cleared_prefix hb a k hpos hd
  have hcell : ⌊(b : ℚ)^(a k)*x⌋ = (chainNumerator b a k : ℤ) := by
    apply Int.floor_eq_iff.mpr
    push_cast
    change 0 ≤ _ ∧ _ < 1 at h
    rw [hprefix]
    exact ⟨by linarith [h.1], by linarith [h.2]⟩
  rw [hcell, lambert_chain_reflection b a k ha h0]
  push_cast
  rfl

theorem gould_height_divisibility {j e : ℕ} (hj : j ≠ 0) :
    3^e ∣ (IntrinsicDiscovery.gouldState j).2 ↔ 2^e ∣ j := by
  have he := IntrinsicDiscovery.gould_valuation j hj
  have hpos : (IntrinsicDiscovery.gouldState j).2 ≠ 0 := by
    rw [IntrinsicDiscovery.gould_height_is_prefix_sum]
    have h := single_le_sum (f := fun i => (IntrinsicDiscovery.gouldState i).1)
      (fun i _ => Nat.zero_le _) (mem_range.mpr (Nat.pos_of_ne_zero hj))
    change 1 ≤ _ at h
    omega
  rw [Nat.pow_dvd_iff_le_multiplicity (by decide : 3 ≠ 1) hpos,
    Nat.pow_dvd_iff_le_multiplicity (by decide : 2 ≠ 1) hj, he]

/-- The four fine-jump formulas lie strictly between the two coarse extrema
when the grid spacing `D` is positive. Track G identifies these formulas
with the Gould discrepancy law. -/
theorem gould_discrepancy_cell {D : ℚ} (hD : 0 < D) (left : ℚ) :
    let right := left - D/2
    let values := [left - D/3, left - D/3 + D/4, left - 2*D/3 + D/4,
      left - 2*D/3 + 2*(D/4)]
    ∀ x ∈ values, right < x ∧ x < left := by
  simp only [List.mem_cons, List.not_mem_nil, or_false]
  intro x h
  rcases h with rfl | rfl | rfl | rfl <;> constructor <;> linarith

def orderStepBlock (t : Fin 2) : ℕ := 63+63*t.val

def cyclicPairCount (w a c : ℕ) : ℕ :=
  ((range 12).filter fun i => (w / 2^i % 2 = c) ∧ (w / 2^((i+1)%12) % 2 = a)).card

theorem multiplier_thirteen_block (t : Fin 2) :
    13 * orderStepBlock t < 4096 ∧ (13 * orderStepBlock t) / 2048 = 0 ∧
      (13 * orderStepBlock t) % 4096 = 819 + 819*t.val := by
  decide +revert

theorem multiplier_thirteen_pairs (t a c : Fin 2) :
    cyclicPairCount (orderStepBlock t) a.val c.val = (if a = c then 5 else 1) ∧
      cyclicPairCount (13*orderStepBlock t) a.val c.val = 3 := by
  decide +revert

end ExactLaws

section ClassicalCertificates

/-- Change the common denominator from `q` to `q*s`, double the old residue,
and add the cleared numerator of the entering Taylor term. The update is
valid for arbitrary integer `q` and `s`. -/
theorem odd_taylor_residue_update (q s old r term : ℤ)
    (hr : old ≡ r [ZMOD q]) :
    (2*s*old + term) % (q*s) = (2*s*r + term) % (q*s) := by
  change 2*s*old + term ≡ 2*s*r + term [ZMOD q*s]
  rw [Int.modEq_iff_dvd] at hr ⊢
  obtain ⟨v,hv⟩ := hr
  refine ⟨2*v, ?_⟩
  calc
    _ = 2*s*(r-old) := by ring
    _ = _ := by rw [hv]; ring

/-- A real floor bound placing an approximate state in one of the two middle
quarter cells. Applying it to greedy words requires a separate orbit identity. -/
theorem taylor_transition_cylinder {x y ε : ℝ} (h : |x-y| ≤ ε)
    (hlo : 1/4 + ε ≤ y) (hhi : y < 3/4 - ε) :
    (1 : ℤ) ≤ ⌊4*x⌋ ∧ ⌊4*x⌋ ≤ 2 := by
  have hx := abs_le.mp h
  constructor
  · apply Int.le_floor.mpr
    norm_num
    linarith [hx.1]
  · have ht : ⌊4*x⌋ < (3 : ℤ) := Int.floor_lt.mpr (by norm_num; linarith [hx.2])
    omega

/-- A nonzero head on an odd-order residue orbit cannot meet its reflection.
Track D supplies the odd-order criterion for the specified primes. -/
theorem protected_prime_excludes_reflection {p : ℕ} [Fact p.Prime]
    (g A : ZMod p) (hA : A ≠ 0) (hp : (1 : ZMod p) ≠ -1)
    (horder : Odd (orderOf g)) (i j : ℕ) :
    g^i * A ≠ -(g^j * A) := by
  intro h
  rw [← neg_mul] at h
  have hb := mul_right_cancel₀ hA h
  have hh := congrArg (fun t : ZMod p => t^(orderOf g)) hb
  change (g^i)^orderOf g = (-(g^j))^orderOf g at hh
  simp only [neg_pow, horder.neg_one_pow, ← pow_mul] at hh
  rw [mul_comm i, mul_comm j, pow_mul, pow_orderOf_eq_one, one_pow, pow_mul,
    pow_orderOf_eq_one, one_pow, neg_one_mul] at hh
  exact hp hh

/-- Distinct and nonreflected grid residues give distinct and noncomplementary
rational floor values under the stated approximation bound. Their identification
with particular greedy words is a separate step. -/
theorem protected_grid_word_step {q u v : ℤ} (hq : 1 < q)
    (hd : ¬ u ≡ v [ZMOD q]) (hc : ¬ u ≡ -v [ZMOD q]) {x y ε δ : ℚ}
    (hx : |x-u/(q : ℚ)| ≤ ε) (hy : |y-v/(q : ℚ)| ≤ δ)
    (B : ℕ) (hB : 0 < B) (hm : 1/(B : ℚ)+ε+δ < 1/(q : ℚ)) :
    ⌊(B : ℚ)*x⌋ ≠ ⌊(B : ℚ)*y⌋ ∧ ⌊(B : ℚ)*x⌋ + ⌊(B : ℚ)*y⌋ ≠ (B : ℤ)-1 := by
  have hd' := IntrinsicDiscovery.post_clearing_word_distinct hq hd hx hy hm.le 0
  have hy' : |-y-(-v : ℤ)/(q : ℚ)| ≤ δ := by
    convert hy using 1
    push_cast
    rw [show -y - -(v : ℚ) / q = -(y - v / q) by ring, abs_neg]
  have hc' := IntrinsicDiscovery.post_clearing_word_distinct hq hc hx hy'
    (width := 1/(q : ℚ)-ε-δ) (by linarith) 1
  have hs : 1/(B : ℚ) < |x-(-y)-(1 : ℤ)| := by linarith
  have hp : (0 : ℚ) < B := by exact_mod_cast hB
  have hxl := Int.floor_le ((B : ℚ)*x)
  have hxu := Int.lt_floor_add_one ((B : ℚ)*x)
  have hyl := Int.floor_le ((B : ℚ)*y)
  have hyu := Int.lt_floor_add_one ((B : ℚ)*y)
  have diff (z : ℚ) (h : |z| ≥ 1/(B : ℚ)) : 1 ≤ |(B : ℚ)*z| := by
    rw [abs_mul, abs_of_pos hp]
    exact (div_le_iff₀' hp).mp h
  constructor
  · intro h
    have hh := congrArg (fun z : ℤ => (z : ℚ)) h
    have ht := diff (x-y-0) hd'
    rw [sub_zero, mul_sub] at ht
    rcases abs_cases ((B : ℚ)*x - (B : ℚ)*y) with h' | h' <;> linarith [h'.1]
  · intro h
    have hh := congrArg (fun z : ℤ => (z : ℚ)) h
    push_cast at hh
    have ht : 1 < |(B : ℚ)*(x-(-y)-1)| := by
      rw [abs_mul, abs_of_pos hp]
      exact (div_lt_iff₀' hp).mp (by simpa using hs)
    rw [mul_sub, mul_sub, mul_neg, mul_one] at ht
    rcases abs_cases ((B : ℚ)*x - -((B : ℚ)*y) - B) with h' | h'
    · linarith [h'.1]
    · linarith [h'.1]

end ClassicalCertificates

section PositiveEpisodes

def positiveWrapStart (n : ℕ) : Prop := 0 < n ∧ logWrap n = 1 ∧ (n = 1 ∨ logWrap (n-1) = 0)

private theorem log_zero_stretch {M n H j : ℕ} (hn : M ≤ n) (hH : 2^H ≤ M+1)
    (hw : logWrap n = 1) (hj : j < H) :
    wordAt 2 1 (Real.log 2) (n+j) = 0 := by
  let u := shift 2 (Real.log 2) n
  have hu : 0 ≤ u := Int.fract_nonneg _
  have ht := (log_wrap_iff n).mp hw
  have hP : (2 : ℝ)^H ≤ (n : ℝ)+1 := by exact_mod_cast (show 2^H ≤ n+1 by omega)
  have hb : u < 1 / (2 : ℝ)^H := ht.trans_le ((logTwo_tail_bounds n).2.trans
    (div_le_div_of_nonneg_left zero_le_one (by positivity) hP))
  have step (i : ℕ) (hi : i ≤ H) : shift 2 (Real.log 2) (n+i) = (2 : ℝ)^i*u := by
    induction i with
    | zero => simp [u]
    | succ i ih =>
      rw [Nat.add_succ, shift_succ_eq_fract_mul, ih (by omega)]
      norm_num only [Nat.cast_ofNat]
      rw [← mul_assoc, ← _root_.pow_succ']
      refine Int.fract_eq_self.mpr ⟨by positivity, ?_⟩
      have hp : (2 : ℝ)^i.succ ≤ 2^H := pow_le_pow_right₀ (by norm_num) hi
      exact (mul_le_mul_of_nonneg_right hp hu).trans_lt ((lt_div_iff₀' (by positivity)).mp hb)
  have hd : ¬ 1/2 ≤ shift 2 (Real.log 2) (n+j) := by
    have hnext : (2 : ℝ)^(j+1)*u < 1 := by
      have hp : (2 : ℝ)^(j+1) ≤ 2^H := pow_le_pow_right₀ (by norm_num) (by omega)
      exact (mul_le_mul_of_nonneg_right hp hu).trans_lt ((lt_div_iff₀' (by positivity)).mp hb)
    rw [_root_.pow_succ', mul_assoc, ← step j hj.le] at hnext
    linarith
  rcases binary_digit_cases (Real.log 2) (n+j) with hz | ho
  · exact hz
  · exact (hd ((binary_digit_one_iff _ _).mp ho)).elim

theorem positive_wrap_starts_separated {M H n m : ℕ} (hn : M ≤ n)
    (hH : 2^H ≤ M+1) (hnm : n < m)
    (hfirst : positiveWrapStart n) (hsecond : positiveWrapStart m) : n+H < m := by
  by_contra! h
  have hj : m-1-n < H := by omega
  have hd := log_zero_stretch hn hH hfirst.2.1 hj
  rw [show n+(m-1-n) = m-1 by omega] at hd
  have hw := log_wrap_back hd (show logWrap (m-1+1) = 1 by
    rw [Nat.sub_add_cancel (by omega : 1 ≤ m)]
    exact hsecond.2.1)
  rcases hsecond.2.2 with he | he <;> have := hfirst.1 <;> omega

open Classical in
/-- Finite positive-wrap episode bound with an `H`-digit guard beyond the prefix. -/
theorem positive_wrap_episode_bound (M N H : ℕ) (hH : 2^H ≤ M+1) :
    H * ((Ico M (N+1)).filter positiveWrapStart).card ≤ N+H := by
  let S := (Ico M (N+1)).filter positiveWrapStart
  have hi (n : ℕ) (hn : n ∈ S) : M ≤ n ∧ n ≤ N ∧ positiveWrapStart n := by
    have h := mem_filter.mp hn
    exact ⟨(mem_Ico.mp h.1).1, by have := (mem_Ico.mp h.1).2; omega, h.2⟩
  have hsep {a c : ℕ} (ha : a ∈ S) (hc : c ∈ S) (hac : a < c) :
      a+H < c := positive_wrap_starts_separated (hi a ha).1 hH hac (hi a ha).2.2 (hi c hc).2.2
  have hdis : (S : Set ℕ).PairwiseDisjoint fun n => Ico n (n+H) := by
    intro a ha c hc hne
    apply disjoint_left.mpr
    intro j hja hjc
    have h1 := mem_Ico.mp hja
    have h2 := mem_Ico.mp hjc
    rcases lt_or_gt_of_ne hne with hlt | hlt
    · have := hsep ha hc hlt
      omega
    · have := hsep hc ha hlt
      omega
  have hcover : S.biUnion (fun n => Ico n (n+H)) ⊆ Ico 1 (N+H+1) := by
    intro j hj
    obtain ⟨n,hn,hj⟩ := mem_biUnion.mp hj
    have h := hi n hn
    have h' := mem_Ico.mp hj
    exact mem_Ico.mpr ⟨by have := h.2.2.1; omega, by omega⟩
  have hb := card_le_card hcover
  rw [show S.biUnion (fun n => Ico n (n+H)) = S.biUnion (fun n => Ico (id n) (id n+H)) from rfl,
    block_coverage S id (fun _ => H) hdis] at hb
  simpa [S, mul_comm] using hb

open Classical in
/-- Finite bound for all positive starts through `N`, charging at most `M`
early starts separately. Track A derives the asymptotic positive-start estimate
from the finite inequality. -/
theorem positive_wrap_total_bound (M N H : ℕ) (hH : 2^H ≤ M+2) :
    H * ((Ico 1 (N+1)).filter positiveWrapStart).card ≤ H*M + N+H := by
  let early := (Ico 1 (M+1)).filter positiveWrapStart
  let late := (Ico (M+1) (N+1)).filter positiveWrapStart
  have hcover : (Ico 1 (N+1)).filter positiveWrapStart ⊆ early ∪ late := by
    intro j hj
    obtain ⟨hj,hstart⟩ := mem_filter.mp hj
    have hj' := mem_Ico.mp hj
    by_cases hm : j < M+1
    · exact mem_union_left _ (mem_filter.mpr ⟨mem_Ico.mpr ⟨hj'.1,hm⟩,hstart⟩)
    · exact mem_union_right _ (mem_filter.mpr ⟨mem_Ico.mpr ⟨by omega,hj'.2⟩,hstart⟩)
  have he : early.card ≤ M := by
    simpa [early] using card_filter_le (s := Ico 1 (M+1)) (p := positiveWrapStart)
  have hl : H*late.card ≤ N+H := positive_wrap_episode_bound (M+1) N H hH
  calc
    _ ≤ H*(early.card + late.card) :=
      Nat.mul_le_mul_left H ((card_le_card hcover).trans (card_union_le early late))
    _ ≤ _ := by rw [Nat.mul_add, add_assoc]; exact Nat.add_le_add (Nat.mul_le_mul_left H he) hl

end PositiveEpisodes

end NormalityChecker.ArithmeticBalance
