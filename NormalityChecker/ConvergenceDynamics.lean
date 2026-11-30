module

public import NormalityChecker.ConstraintSynthesis

/-! # Digit words from calibrated lower approximations

The digit at shift `n` is the digit in place `n + 1`. Integer floors allow arbitrary
real inputs, including negative approximants. A rational frontier is obtained by coercion.
-/

@[expose] public section

open Filter Finset
open scoped Topology

namespace NormalityChecker.ConvergenceDynamics

open SimpleNormalityKernel

noncomputable def intPrefix (b : ℕ) (x : ℝ) (n : ℕ) : ℤ := ⌊(b : ℝ) ^ n * x⌋

noncomputable def temporal (b : ℕ) (S : ℕ → ℝ) (n m : ℕ) : ℤ :=
  intPrefix b (S (m+1)) n - intPrefix b (S m) n

noncomputable def spatial (b : ℕ) (S : ℕ → ℝ) (n m : ℕ) : ℤ :=
  intPrefix b (S m) (n+1) - b * intPrefix b (S m) n

theorem temporal_spatial (b : ℕ) (S : ℕ → ℝ) (n m : ℕ) :
    spatial b S n (m+1) - spatial b S n m = temporal b S (n+1) m - b * temporal b S n m := by
  unfold spatial temporal
  ring

theorem temporal_nonneg {b : ℕ} {S : ℕ → ℝ} (hS : Monotone S) (n m : ℕ) :
    0 ≤ temporal b S n m :=
  sub_nonneg.mpr (Int.floor_mono (mul_le_mul_of_nonneg_left (hS (Nat.le_succ m)) (by positivity)))

/-- A word from the repository's intrinsic orbit, including terminating expansions at
cylinder boundaries. Its integer code is the difference of two full prefixes. -/
theorem wordAt_eq_prefix_sub (b L : ℕ) (x : ℝ) (n : ℕ) :
    (wordAt b L x n : ℤ) = intPrefix b x (n+L) - (b : ℤ)^L * intPrefix b x n := by
  have hf : 0 ≤ (b : ℝ)^L * shift b x n :=
    mul_nonneg (by positivity) (Int.fract_nonneg _)
  unfold wordAt
  rw [Int.natCast_floor_eq_floor hf]
  have hsplit : (b : ℝ)^(n+L) * x =
      (b : ℝ)^L * shift b x n + (((b : ℤ)^L * intPrefix b x n : ℤ) : ℝ) := by
    unfold shift intPrefix Int.fract
    push_cast
    rw [pow_add]
    ring
  unfold intPrefix at hsplit ⊢
  rw [hsplit, Int.floor_add_intCast]
  omega

theorem spatial_eq_digit (b : ℕ) (S : ℕ → ℝ) (n m : ℕ) :
    spatial b S n m = wordAt b 1 (S m) n := by
  simpa [spatial] using (wordAt_eq_prefix_sub b 1 (S m) n).symm

def scaledError (b : ℕ) (x A : ℝ) (n : ℕ) : ℝ := (b : ℝ)^n * (x-A)

/-- With no sign or precision assumption, the correction is a signed ceiling. -/
theorem prefix_gap_eq_ceil (b n : ℕ) (x A : ℝ) :
    intPrefix b x n - intPrefix b A n = ⌈scaledError b x A n - shift b x n⌉ := by
  have split : (b : ℝ)^n * A =
      -(scaledError b x A n - shift b x n) + (intPrefix b x n : ℝ) := by
    unfold shift Int.fract scaledError intPrefix
    ring
  change intPrefix b x n - ⌊(b : ℝ)^n * A⌋ = _
  rw [split, Int.floor_add_intCast, Int.floor_neg]
  omega

/-- A two-sided error of at most one scaled unit allows states `-1, 0, 1`. -/
theorem signed_prefix_bounds {b n : ℕ} {x A : ℝ}
    (lo : -1 ≤ scaledError b x A n) (hi : scaledError b x A n ≤ 1) :
    -1 ≤ intPrefix b x n - intPrefix b A n ∧ intPrefix b x n - intPrefix b A n ≤ 1 := by
  rw [prefix_gap_eq_ceil]
  have h₀ : 0 ≤ shift b x n := Int.fract_nonneg _
  have h₁ : shift b x n < 1 := Int.fract_lt_one _
  constructor
  · have := Int.le_ceil (scaledError b x A n - shift b x n)
    by_contra! bad
    have le : ⌈scaledError b x A n - shift b x n⌉ ≤ -2 := by omega
    have : (⌈scaledError b x A n - shift b x n⌉ : ℝ) ≤ -2 := by exact_mod_cast le
    linarith
  · exact Int.ceil_le.mpr (by push_cast; linarith)

noncomputable def correction (b : ℕ) (x : ℝ) (A : ℕ → ℝ) (n : ℕ) : ℤ :=
  intPrefix b x n - intPrefix b (A n) n

noncomputable def innovation (b : ℕ) (A : ℕ → ℝ) (n : ℕ) : ℤ :=
  intPrefix b (A (n+1)) (n+1) - b * intPrefix b (A n) n

/-- Executable innovation from rational partial sums. -/
def ratInnovation (b : ℕ) (A : ℕ → ℚ) (n : ℕ) : ℤ :=
  ⌊(b : ℚ)^(n+1) * A (n+1)⌋ - b * ⌊(b : ℚ)^n * A n⌋

theorem innovation_ratCast (b : ℕ) (A : ℕ → ℚ) (n : ℕ) :
    innovation b (fun i => (A i : ℝ)) n = ratInnovation b A n := by
  have floorCast (i : ℕ) : ⌊(b : ℝ)^i * (A i : ℝ)⌋ = ⌊(b : ℚ)^i * A i⌋ := by
    simpa only [Rat.cast_mul, Rat.cast_pow, Rat.cast_natCast] using
      (Rat.floor_cast (α := ℝ) ((b : ℚ)^i * A i))
  unfold innovation intPrefix ratInnovation
  rw [floorCast, floorCast]

theorem digit_eq_innovation (b : ℕ) (x : ℝ) (A : ℕ → ℝ) (n : ℕ) :
    (wordAt b 1 x n : ℤ) =
      innovation b A n + correction b x A (n+1) - b * correction b x A n := by
  rw [wordAt_eq_prefix_sub, pow_one]
  unfold innovation correction
  ring

/-- Exact formula at a single scale. The strict comparison matters at a terminating prefix. -/
theorem prefix_gap_eq_indicator {b n : ℕ} {x A : ℝ}
    (h₀ : 0 ≤ scaledError b x A n) (h₁ : scaledError b x A n < 1) :
    intPrefix b x n - intPrefix b A n = if shift b x n < scaledError b x A n then 1 else 0 := by
  have split : (b : ℝ)^n * A =
      (shift b x n - scaledError b x A n) + (intPrefix b x n : ℝ) := by
    unfold shift Int.fract scaledError intPrefix
    ring
  have lo : 0 ≤ shift b x n := Int.fract_nonneg _
  have hi : shift b x n < 1 := Int.fract_lt_one _
  change intPrefix b x n - ⌊(b : ℝ)^n * A⌋ = _
  rw [split, Int.floor_add_intCast]
  split_ifs with h
  · have : ⌊shift b x n - scaledError b x A n⌋ = -1 :=
      Int.floor_eq_iff.mpr ⟨by push_cast; linarith, by push_cast; linarith⟩
    omega
  · have : ⌊shift b x n - scaledError b x A n⌋ = 0 :=
      Int.floor_eq_iff.mpr ⟨by push_cast; linarith, by push_cast; linarith⟩
    omega

/-- Ordered frontiers disagree exactly on the half-open error band, including its lower end. -/
theorem disagreement_eq_indicator {b n : ℕ} {x A B : ℝ}
    (hB : 0 ≤ scaledError b x B n) (hBA : scaledError b x B n ≤ scaledError b x A n)
    (hA : scaledError b x A n < 1) :
    intPrefix b B n - intPrefix b A n =
      if scaledError b x B n ≤ shift b x n ∧ shift b x n < scaledError b x A n then 1 else 0 := by
  have ha := prefix_gap_eq_indicator (hB.trans hBA) hA
  have hb := prefix_gap_eq_indicator hB (hBA.trans_lt hA)
  by_cases ltB : shift b x n < scaledError b x B n
  · simp [ltB, ltB.trans_le hBA, not_le.mpr ltB] at ha hb ⊢
    omega
  · by_cases ltA : shift b x n < scaledError b x A n <;>
      simp [ltB, ltA, le_of_not_gt ltB] at ha hb ⊢ <;> omega

theorem temporal_eq_indicator {b n m : ℕ} {x : ℝ} {S : ℕ → ℝ}
    (h₀ : 0 ≤ scaledError b x (S (m+1)) n)
    (hmono : scaledError b x (S (m+1)) n ≤ scaledError b x (S m) n)
    (h₁ : scaledError b x (S m) n < 1) :
    temporal b S n m =
      if scaledError b x (S (m+1)) n ≤ shift b x n ∧ shift b x n < scaledError b x (S m) n
      then 1 else 0 := disagreement_eq_indicator h₀ hmono h₁

/-- Enclosures for the errors turn an observable disagreement into orbit membership. -/
theorem shift_mem_of_disagreement {b n : ℕ} {x A B l u : ℝ}
    (hB : 0 ≤ scaledError b x B n) (hBA : scaledError b x B n ≤ scaledError b x A n)
    (hA : scaledError b x A n < 1) (hl : l ≤ scaledError b x B n)
    (hu : scaledError b x A n ≤ u) (hne : intPrefix b A n ≠ intPrefix b B n) :
    shift b x n ∈ Set.Ico l u := by
  have h := disagreement_eq_indicator hB hBA hA
  split_ifs at h with hband
  · exact ⟨hl.trans hband.1, hband.2.trans_le hu⟩
  · omega

theorem prefix_gauge (b : ℕ) (x : ℝ) (A B : ℕ → ℝ) (n : ℕ) :
    intPrefix b (A n) n - intPrefix b (B n) n = correction b x B n - correction b x A n := by
  unfold correction
  ring

theorem innovation_gauge (b : ℕ) (A B : ℕ → ℝ) (n : ℕ) :
    innovation b A n - innovation b B n =
      (intPrefix b (A (n+1)) (n+1) - intPrefix b (B (n+1)) (n+1)) -
        b * (intPrefix b (A n) n - intPrefix b (B n) n) := by
  unfold innovation
  ring

structure Calibrated (b : ℕ) (x : ℝ) (A : ℕ → ℝ) : Prop where
  base : 2 ≤ b
  mono : Monotone A
  tail : ∀ n, 0 ≤ scaledError b x (A n) n ∧ scaledError b x (A n) n ≤ 1 / b

/-- Every increasing sequence converging to a real limit admits a calibrated subsequence.
Computing such stages for a given expansion requires its quantitative tail estimate. -/
theorem exists_calibrated_subsequence {b : ℕ} (hb : 2 ≤ b) {S : ℕ → ℝ} {x : ℝ}
    (mono : Monotone S) (lim : Tendsto S atTop (𝓝 x)) :
    ∃ m : ℕ → ℕ, StrictMono m ∧ Calibrated b x (S ∘ m) := by
  have lower (j : ℕ) : S j ≤ x := ge_of_tendsto lim
    (eventually_atTop.mpr ⟨j, fun k hk => mono hk⟩)
  have good (n : ℕ) : ∃ k, ∀ j ≥ k, scaledError b x (S j) n < 1/b := by
    have lim₀ : Tendsto (fun j => scaledError b x (S j) n) atTop (𝓝 0) := by
      simpa [scaledError] using (tendsto_const_nhds (x := (b : ℝ)^n)).mul
        ((tendsto_const_nhds (x := x)).sub lim)
    have pos : (0 : ℝ) < b := by exact_mod_cast (by omega : 0 < b)
    exact eventually_atTop.mp (lim₀.eventually_lt_const (by positivity))
  choose cut hcut using good
  let m (n : ℕ) := ∑ j ∈ range (n+1), (cut j+1)
  have strict : StrictMono m := by
    apply strictMono_nat_of_lt_succ
    intro n
    simp [m, sum_range_succ]
  refine ⟨m, strict, hb, mono.comp strict.monotone, fun n => ⟨?_, ?_⟩⟩
  · exact mul_nonneg (by positivity) (sub_nonneg.mpr (lower _))
  · have last : cut n < m n := by unfold m; rw [sum_range_succ]; omega
    exact (hcut n (m n) last.le).le

variable {b : ℕ} {x : ℝ} {A : ℕ → ℝ}

theorem Calibrated.correction_eq (h : Calibrated b x A) (n : ℕ) :
    correction b x A n = if shift b x n < scaledError b x (A n) n then 1 else 0 := by
  have hb : (1 : ℝ) < b := by exact_mod_cast (show 1 < b from h.base)
  exact prefix_gap_eq_indicator (h.tail n).1 ((h.tail n).2.trans_lt ((div_lt_one (by linarith)).mpr hb))

theorem Calibrated.correction_cases (h : Calibrated b x A) (n : ℕ) :
    correction b x A n = 0 ∨ correction b x A n = 1 := by
  rw [h.correction_eq]
  split_ifs <;> simp

theorem Calibrated.digit_zero_of_correction (h : Calibrated b x A) {n : ℕ}
    (hc : correction b x A n = 1) : wordAt b 1 x n = 0 := by
  rw [h.correction_eq] at hc
  split_ifs at hc with ht
  · have hb : (0 : ℝ) < b := by exact_mod_cast (by have := h.base; omega : 0 < b)
    have hsmall := (lt_div_iff₀ hb).mp (ht.trans_le (h.tail n).2)
    unfold wordAt
    rw [pow_one]
    exact Nat.floor_eq_zero.mpr (by linarith)
  · contradiction

theorem Calibrated.innovation_nonneg (h : Calibrated b x A) (n : ℕ) :
    0 ≤ innovation b A n := by
  have hr := spatial_eq_digit b A n n
  unfold spatial at hr
  have hle : intPrefix b (A n) (n+1) ≤ intPrefix b (A (n+1)) (n+1) :=
    Int.floor_mono (mul_le_mul_of_nonneg_left (h.mono (Nat.le_succ n)) (by positivity))
  unfold innovation
  omega

theorem Calibrated.innovation_le_base (h : Calibrated b x A) (n : ℕ) :
    innovation b A n ≤ b := by
  have hd := digit_eq_innovation b x A n
  have hlt : wordAt b 1 x n < b := by simpa using wordAt_lt (by have := h.base; omega : 1 ≤ b) 1 x n
  rcases h.correction_cases n with hc | hc
  · rw [hc, mul_zero] at hd
    rcases h.correction_cases (n+1) with hn | hn <;> omega
  · rw [h.digit_zero_of_correction hc, hc, mul_one] at hd
    rcases h.correction_cases (n+1) with hn | hn <;> omega

/-- Going left, a low anchor sets state zero, a high anchor sets state one,
and the neutral symbol copies the state on the right. -/
def previous (b : ℕ) (a q : ℤ) : ℤ :=
  if a < (b : ℤ)-1 then 0 else if a = b then 1 else q

theorem Calibrated.backward_step (h : Calibrated b x A) (n : ℕ) :
    correction b x A n = previous b (innovation b A n) (correction b x A (n+1)) := by
  have hd := digit_eq_innovation b x A n
  have hlt : wordAt b 1 x n < b := by simpa using wordAt_lt (by have := h.base; omega : 1 ≤ b) 1 x n
  have hb := h.base
  unfold previous
  rcases h.correction_cases n with hc | hc
  · rw [hc, mul_zero] at hd
    rcases h.correction_cases (n+1) with hn | hn <;> split_ifs <;> omega
  · rw [h.digit_zero_of_correction hc, hc, mul_one] at hd
    rcases h.correction_cases (n+1) with hn | hn <;> split_ifs <;> omega

theorem Calibrated.high_anchor (h : Calibrated b x A) {n : ℕ} (ha : innovation b A n = b) :
    correction b x A n = 1 ∧ correction b x A (n+1) = 0 ∧ wordAt b 1 x n = 0 := by
  have hc := h.backward_step n
  simp [ha, previous, show ¬ (b : ℤ) < b-1 by omega] at hc
  have hz := h.digit_zero_of_correction hc
  have hd := digit_eq_innovation b x A n
  rw [ha, hc, hz, mul_one] at hd
  exact ⟨hc, by omega, hz⟩

theorem Calibrated.low_anchor (h : Calibrated b x A) {n : ℕ} (ha : innovation b A n < (b : ℤ)-1) :
    correction b x A n = 0 := by simpa [previous, ha] using h.backward_step n

theorem Calibrated.neutral (h : Calibrated b x A) {n : ℕ} (ha : innovation b A n = (b : ℤ)-1) :
    correction b x A n = correction b x A (n+1) := by
  simpa [previous, ha] using h.backward_step n

/-- Read `k` observed symbols right-to-left from the supplied terminal state. -/
def readState (b : ℕ) (a : ℕ → ℤ) (n : ℕ) : ℕ → ℤ → ℤ
  | 0, q => q
  | k+1, q => previous b (a n) (readState b a (n+1) k q)

theorem Calibrated.readState_correct (h : Calibrated b x A) (n k : ℕ) :
    readState b (innovation b A) n k (correction b x A (n+k)) = correction b x A n := by
  induction k generalizing n with
  | zero => simp [readState]
  | succ k ih =>
    rw [readState, show n+(k+1) = n+1+k by omega, ih]
    exact (h.backward_step n).symm

theorem readState_neutral_run (a : ℕ → ℤ) (b n k : ℕ) (q : ℤ)
    (run : ∀ i < k, a (n+i) = (b : ℤ)-1) : readState b a n k q = q := by
  induction k generalizing n with
  | zero => rfl
  | succ k ih =>
    have hfirst : a n = (b : ℤ)-1 := by simpa using run 0 (by omega)
    rw [readState, ih (n+1) (fun i hi => by
      rw [show n+1+i = n+(i+1) by omega]; exact run _ (by omega))]
    simp [previous, hfirst]

/-- Big-endian evaluation of a finite integer alphabet word. Innovations can equal the base. -/
def blockValue (b : ℕ) : (L : ℕ) → (Fin L → ℤ) → ℤ
  | 0, _ => 0
  | L+1, a => b * blockValue b L (a ∘ Fin.castSucc) + a (Fin.last L)

def window {α : Type*} (a : ℕ → α) (n L : ℕ) : Fin L → α := fun i => a (n+i)

theorem innovation_block (b : ℕ) (A : ℕ → ℝ) (n L : ℕ) :
    blockValue b L (window (innovation b A) n L) =
      intPrefix b (A (n+L)) (n+L) - (b : ℤ)^L * intPrefix b (A n) n := by
  induction L with
  | zero => simp [blockValue]
  | succ L ih =>
    change b * blockValue b L (window (innovation b A) n L) + innovation b A (n+L) = _
    rw [ih, pow_succ]
    unfold innovation
    change b * (intPrefix b (A (n+L)) (n+L) - (b : ℤ)^L * intPrefix b (A n) n) +
      (intPrefix b (A (n+L+1)) (n+L+1) - b * intPrefix b (A (n+L)) (n+L)) =
      intPrefix b (A (n+L+1)) (n+L+1) - _ * intPrefix b (A n) n
    ring

/-- A nonneutral symbol after a word fixes the terminal state for a finite backward
read. The entire expression on the right uses only innovations at `n,…,n+L+R`. -/
theorem Calibrated.anchored_word (h : Calibrated b x A) {n L R : ℕ}
    (anchor : innovation b A (n+L+R) ≠ (b : ℤ)-1) :
    let a := innovation b A
    let q := readState b a (n+L) R (if a (n+L+R) = b then 1 else 0)
    (wordAt b L x n : ℤ) = blockValue b L (window a n L) + q -
      (b : ℤ)^L * readState b a n L q := by
  dsimp only
  have terminal : (if innovation b A (n+L+R) = b then 1 else 0) =
      correction b x A (n+L+R) := by
    split_ifs with hi
    · exact (h.high_anchor hi).1.symm
    · have := h.innovation_le_base (n+L+R)
      exact (h.low_anchor (by omega)).symm
  rw [terminal, h.readState_correct, h.readState_correct, innovation_block, wordAt_eq_prefix_sub]
  unfold correction
  ring

/-- Every transition is specified by its observed innovation and its two binary states. -/
def Admissible (b : ℕ) (a : ℤ) (q r : Fin 2) : Prop :=
  0 ≤ a ∧ a ≤ b ∧ (q.val : ℤ) = previous b a r.val ∧ (a = b → r.val = 0)

instance (b : ℕ) (a : ℤ) (q r : Fin 2) : Decidable (Admissible b a q r) := by
  unfold Admissible
  infer_instance

def Feasible (b : ℕ) {k : ℕ} (a : Fin k → ℤ) (q : Fin (k+1) → Fin 2) : Prop :=
  ∀ i : Fin k, Admissible b (a i) (q i.castSucc) (q i.succ)

instance (b : ℕ) {k : ℕ} (a : Fin k → ℤ) (q : Fin (k+1) → Fin 2) :
    Decidable (Feasible b a q) := by unfold Feasible; infer_instance

/-- Code of the first `L` output digits of a path with `R` additional symbols of lookahead.
The telescoping expression uses the two boundary states of the decoded word. -/
def pathWord (b L R : ℕ) (a : Fin (L+R) → ℤ) (q : Fin (L+R+1) → Fin 2) : ℤ :=
  blockValue b L (fun i => a ⟨i.val, by omega⟩) + (q ⟨L, by omega⟩).val -
    (b : ℤ)^L * (q 0).val

/-- At least one graph path exists and every such path produces the claimed word.
An impossible observation therefore certifies no words. -/
def Forces (b L R : ℕ) (a : Fin (L+R) → ℤ) (w : ℕ) : Prop :=
  (∃ q, Feasible b a q) ∧ ∀ q, Feasible b a q → pathWord b L R a q = w

def Allows (b L R : ℕ) (a : Fin (L+R) → ℤ) (w : ℕ) : Prop :=
  ∃ q : Fin (L+R+1) → Fin 2, Feasible b a q ∧ pathWord b L R a q = w

instance (b L R : ℕ) (a : Fin (L+R) → ℤ) (w : ℕ) : Decidable (Forces b L R a w) := by
  unfold Forces
  infer_instance

instance (b L R : ℕ) (a : Fin (L+R) → ℤ) (w : ℕ) : Decidable (Allows b L R a w) := by
  unfold Allows
  infer_instance

private noncomputable def state (h : Calibrated b x A) (n : ℕ) : Fin 2 :=
  ⟨(correction b x A n).toNat, by rcases h.correction_cases n with e | e <;> simp [e]⟩

private theorem state_val (h : Calibrated b x A) (n : ℕ) :
    ((state h n).val : ℤ) = correction b x A n := by
  change ((correction b x A n).toNat : ℤ) = _
  rcases h.correction_cases n with e | e <;> simp [e]

private theorem actual_feasible (h : Calibrated b x A) (n k : ℕ) :
    Feasible b (window (innovation b A) n k) (window (state h) n (k+1)) := by
  intro i
  change Admissible b (innovation b A (n+i)) (state h (n+i)) (state h ((n+i)+1))
  refine ⟨h.innovation_nonneg _, h.innovation_le_base _, ?_, ?_⟩
  · simpa only [state_val] using (show _ = previous b _ _ from h.backward_step (n+i))
  · intro ha
    have hc := (h.high_anchor ha).2.1
    have hv := state_val h (n+i+1)
    omega

private theorem actual_word (h : Calibrated b x A) (n L R : ℕ) :
    pathWord b L R (window (innovation b A) n (L+R)) (window (state h) n (L+R+1)) =
      (wordAt b L x n : ℤ) := by
  change blockValue b L (window (innovation b A) n L) + ((state h (n+L)).val : ℤ) -
    (b : ℤ)^L * ((state h (n+0)).val : ℤ) = _
  rw [innovation_block, Nat.add_zero, state_val, state_val, wordAt_eq_prefix_sub]
  unfold correction
  ring

/-- A finite universal certificate implies a genuine occurrence starting at shift `n`. -/
theorem Calibrated.word_of_forces (h : Calibrated b x A) {n L R w : ℕ}
    (hf : Forces b L R (window (innovation b A) n (L+R)) w) : wordAt b L x n = w := by
  have eqn := hf.2 _ (actual_feasible h n (L+R))
  rw [actual_word] at eqn
  exact_mod_cast eqn

theorem Calibrated.allows_word (h : Calibrated b x A) (n L R : ℕ) :
    Allows b L R (window (innovation b A) n (L+R)) (wordAt b L x n) :=
  ⟨_, actual_feasible h n (L+R), actual_word h n L R⟩

open Classical in
/-- Finite counts use the same first `N` overlapping starts as `wordCount`. -/
noncomputable def eventCount (P : ℕ → Prop) (N : ℕ) : ℕ := ((range N).filter P).card

noncomputable def eventFreq (P : ℕ → Prop) (N : ℕ) : ℝ := (eventCount P N : ℝ) / N

private theorem eventCount_eq (P : ℕ → Prop) [d : DecidablePred P] (N : ℕ) :
    eventCount P N = ((range N).filter P).card := by
  have hd : (fun n => Classical.propDecidable (P n)) = d := Subsingleton.elim _ _
  unfold eventCount
  rw [← hd]

theorem eventCount_mono {P Q : ℕ → Prop} (h : ∀ n, P n → Q n) (N : ℕ) :
    eventCount P N ≤ eventCount Q N := by
  classical
  exact card_le_card (fun n hn => mem_filter.mpr ⟨(mem_filter.mp hn).1, h n (mem_filter.mp hn).2⟩)

theorem eventFreq_mono {P Q : ℕ → Prop} (h : ∀ n, P n → Q n) (N : ℕ) :
    eventFreq P N ≤ eventFreq Q N :=
  div_le_div_of_nonneg_right (Nat.cast_le.mpr (eventCount_mono h N)) (by positivity)

theorem eventFreq_bounds (P : ℕ → Prop) (N : ℕ) : 0 ≤ eventFreq P N ∧ eventFreq P N ≤ 1 := by
  classical
  refine ⟨by unfold eventFreq; positivity, ?_⟩
  cases N with
  | zero => simp [eventFreq]
  | succ N =>
    apply (div_le_one (by positivity : (0 : ℝ) < (N+1 : ℕ))).mpr
    exact_mod_cast (card_filter_le (range (N+1)) P).trans_eq (card_range _)

private theorem eventCount_word (b L : ℕ) (x : ℝ) (w N : ℕ) :
    eventCount (fun n => wordAt b L x n = w) N = wordCount b L x w N := by
  classical
  unfold wordAt wordCount
  exact eventCount_eq _ _

theorem Calibrated.count_sandwich (h : Calibrated b x A) (L R w N : ℕ) :
    eventCount (fun n => Forces b L R (window (innovation b A) n (L+R)) w) N ≤
      wordCount b L x w N ∧
    wordCount b L x w N ≤ eventCount (fun n => Allows b L R (window (innovation b A) n (L+R)) w) N := by
  rw [← eventCount_word]
  exact ⟨eventCount_mono (fun _ => h.word_of_forces (R := R)) N,
    eventCount_mono (fun n hn => by rw [← hn]; exact h.allows_word n L R) N⟩

theorem Calibrated.freq_sandwich (h : Calibrated b x A) (L R w N : ℕ) :
    eventFreq (fun n => Forces b L R (window (innovation b A) n (L+R)) w) N ≤
      wordFreq b L x w N ∧
    wordFreq b L x w N ≤ eventFreq (fun n => Allows b L R (window (innovation b A) n (L+R)) w) N := by
  rcases h.count_sandwich L R w N with ⟨lo, hi⟩
  exact ⟨div_le_div_of_nonneg_right (Nat.cast_le.mpr lo) (by positivity),
    div_le_div_of_nonneg_right (Nat.cast_le.mpr hi) (by positivity)⟩

theorem Calibrated.frequently_word (h : Calibrated b x A) {L R w : ℕ}
    (hf : ∃ᶠ n in atTop, Forces b L R (window (innovation b A) n (L+R)) w) :
    ∃ᶠ n in atTop, wordAt b L x n = w := hf.mono fun _ => h.word_of_forces

/-- The arithmetic hypothesis can count any one specified innovation pattern. -/
theorem Calibrated.liminf_wordFreq_of_pattern (h : Calibrated b x A) {L R w : ℕ}
    (v : Fin (L+R) → ℤ) (hv : Forces b L R v w) :
    liminf (eventFreq (fun n => window (innovation b A) n (L+R) = v)) atTop ≤
      liminf (wordFreq b L x w) atTop := by
  apply liminf_le_liminf
  · refine .of_forall fun N => (eventFreq_mono (P := fun n => window (innovation b A) n (L+R) = v)
      (Q := fun n => Forces b L R
      (window (innovation b A) n (L+R)) w) (fun _ he => he ▸ hv) N).trans (h.freq_sandwich L R w N).1
  · exact isBoundedUnder_of_eventually_ge (.of_forall fun N => (eventFreq_bounds _ N).1)
  · exact isCoboundedUnder_ge_of_le _ fun N => (wordFreq_bounds b L x w N).2

/-- In binary, the innovation pair `1,2` forces the ordinary word `00`, including
the output of the high anchor itself. The finite check uses kernel reduction. -/
theorem binary_one_two_forces_zero_zero : Forces 2 2 0 ![1,2] 0 := by decide

theorem liminf_zero_zero_of_one_two (h : Calibrated 2 x A) :
    liminf (eventFreq (fun n => window (innovation 2 A) n 2 = ![1,2])) atTop ≤
      liminf (wordFreq 2 2 x 0) atTop :=
  h.liminf_wordFreq_of_pattern (L := 2) (R := 0) (w := 0) ![1,2] binary_one_two_forces_zero_zero

/-- One lookahead is fixed for each accuracy before taking the large-sample limit. -/
def WindowLaw (b L w : ℕ) (a : ℕ → ℤ) (t : ℝ) : Prop :=
  ∀ ε > 0, ∃ R : ℕ, ∀ᶠ N in atTop,
    t-ε ≤ eventFreq (fun n => Forces b L R (window a n (L+R)) w) N ∧
      eventFreq (fun n => Allows b L R (window a n (L+R)) w) N ≤ t+ε

theorem Calibrated.wordFreq_tendsto (h : Calibrated b x A) {L w : ℕ} {t : ℝ}
    (law : WindowLaw b L w (innovation b A) t) : Tendsto (wordFreq b L x w) atTop (𝓝 t) := by
  apply Metric.tendsto_nhds.mpr
  intro ε hε
  obtain ⟨R, hp⟩ := law (ε/2) (half_pos hε)
  filter_upwards [hp] with N hn
  have bounds := h.freq_sandwich L R w N
  rw [Real.dist_eq, abs_lt]
  constructor <;> linarith [hn.1, hn.2, bounds.1, bounds.2]

theorem Calibrated.normalIn_of_windowLaw (h : Calibrated b x A)
    (laws : ∀ L w : ℕ, 0 < L → w < b^L → WindowLaw b L w (innovation b A) (1/(b : ℝ)^L)) :
    NormalIn b x := by
  refine ⟨h.base, fun L w hL hw => ?_⟩
  have hf : wordFreq b L x w = frequency (shift b x) (w / (b : ℝ)^L) ((w+1)/(b : ℝ)^L) :=
    funext (wordFreq_eq_frequency (by have := h.base; omega : 1 ≤ b) L x w)
  rw [← hf]
  exact h.wordFreq_tendsto (laws L w hL hw)

/-- Counting cross-frontier disagreements bounds the frequency of visits to an
enclosing interval for the error band. -/
theorem disagreement_freq_le {B : ℕ → ℝ} {l u : ℝ} (N : ℕ)
    (ordered : ∀ n, 0 ≤ scaledError b x (B n) n ∧ scaledError b x (B n) n ≤ scaledError b x (A n) n ∧
      scaledError b x (A n) n < 1)
    (enclosed : ∀ n, l ≤ scaledError b x (B n) n ∧ scaledError b x (A n) n ≤ u) :
    eventFreq (fun n => intPrefix b (A n) n ≠ intPrefix b (B n) n) N ≤ frequency (shift b x) l u N := by
  have hf := eventFreq_mono (Q := fun n => l ≤ shift b x n ∧ shift b x n < u)
    (fun n hn => shift_mem_of_disagreement (ordered n).1 (ordered n).2.1 (ordered n).2.2
      (enclosed n).1 (enclosed n).2 hn) N
  simpa only [eventFreq, eventCount_eq, frequency] using hf

/-! ## Finite-sample dual certificates -/

/-- A GF-76 potential on output words can use finite innovation windows for its
input statistics. For a negative coefficient the upper envelope is the adversarial
choice. All entries of the certificate itself are rational. -/
theorem Calibrated.gf76_window_bound (h : Calibrated b x A) {k N : ℕ} (R : ℕ) (hN : 0 < N)
    (f g : Fin (b^(k+1)) → ℚ) (Φ : Fin (b^k) → ℚ) (lo hi : ℚ)
    (pot : ∀ u, lo ≤ Φ u ∧ Φ u ≤ hi)
    (dual : ∀ w, g w + (Φ (ConstraintSynthesis.wordSuffix (by have := h.base; omega : 0 < b) w) -
      Φ (ConstraintSynthesis.wordPrefix (by have := h.base; omega : 0 < b) w)) ≤ f w) :
    (∑ w : Fin (b^(k+1)), (if 0 ≤ g w then
        eventFreq (fun n => Forces b (k+1) R (window (innovation b A) n (k+1+R)) w.val) N
      else eventFreq (fun n => Allows b (k+1) R (window (innovation b A) n (k+1+R)) w.val) N) *
        (g w : ℝ)) - ((hi : ℝ)-lo)/N ≤
      ∑ w : Fin (b^(k+1)), wordFreq b (k+1) x w.val N * (f w : ℝ) := by
  apply le_trans _ (ConstraintSynthesis.orbit_telescoping_wordFreq_bound
    (by have := h.base; omega : 1 ≤ b) x hN (fun w => (f w : ℝ)) (fun w => (g w : ℝ))
    (fun u => (Φ u : ℝ)) lo hi
    (fun u => ⟨by exact_mod_cast (pot u).1, by exact_mod_cast (pot u).2⟩)
    (fun w => by exact_mod_cast dual w))
  apply sub_le_sub_right
  refine sum_le_sum fun w _ => ?_
  have bounds := h.freq_sandwich (k+1) R w.val N
  split_ifs with pos
  · exact mul_le_mul_of_nonneg_right bounds.1 (by exact_mod_cast pos)
  · exact mul_le_mul_of_nonpos_right bounds.2 (by exact_mod_cast (le_of_not_ge pos))

/-- Rational dual certificate on the decoder's own edges. A potential on the two
states telescopes with the exact endpoint term. Marks can depend on both states
and the innovation; choosing marks that depend only on the raw symbol gives an
input-only estimate for the intrinsic digit objective. -/
theorem Calibrated.edge_dual (h : Calibrated b x A) {m : ℕ} (N : ℕ)
    (f : ℤ → ℚ) (g : Fin m → ℤ → ℤ → ℤ → ℚ) (rhs μ : Fin m → ℚ) (Φ : ℤ → ℚ) (c : ℚ)
    (dual : ∀ (a : ℤ) (q r : Fin 2), Admissible b a q r →
      c + (∑ i, μ i * (g i a q.val r.val - rhs i)) + (Φ r.val - Φ q.val) ≤
        f (a + r.val - b * q.val)) :
    (N : ℚ)*c + (∑ n ∈ range N, ∑ i, μ i *
        (g i (innovation b A n) (correction b x A n) (correction b x A (n+1)) - rhs i)) +
      (Φ (correction b x A N) - Φ (correction b x A 0)) ≤
      ∑ n ∈ range N, f (wordAt b 1 x n) := by
  have localBound (n : ℕ) := dual (innovation b A n) (state h n) (state h (n+1)) (by
    simpa [window] using actual_feasible h n 1 (0 : Fin 1))
  simp only [state_val, ← digit_eq_innovation] at localBound
  have sum := sum_le_sum (s := range N) (fun n _ => localBound n)
  simpa only [sum_add_distrib, sum_const, card_range, nsmul_eq_mul,
    sum_range_sub (fun n => Φ (correction b x A n))] using sum

/-! ## Binary discrepancy under an eventual two-sided margin for the remaining error -/

/-- This binary lemma only needs both scaled errors in `[η,1-η]`. In particular it
does not use monotonicity or the smaller innovation alphabet theorem. -/
theorem nonneutral_interior {η : ℝ} {n : ℕ} (hη : 0 < η)
    (hn : η ≤ scaledError 2 x (A n) n ∧ scaledError 2 x (A n) n ≤ 1-η)
    (hs : η ≤ scaledError 2 x (A (n+1)) (n+1) ∧ scaledError 2 x (A (n+1)) (n+1) ≤ 1-η)
    (ha : innovation 2 A n ≠ 1) :
    η/2 ≤ shift 2 x n ∧ shift 2 x n < 1-η/2 := by
  have c₀ := prefix_gap_eq_indicator (hη.le.trans hn.1) (hn.2.trans_lt (by linarith))
  have c₁ := prefix_gap_eq_indicator (hη.le.trans hs.1) (hs.2.trans_lt (by linarith))
  change correction 2 x A n = _ at c₀
  change correction 2 x A (n+1) = _ at c₁
  have hd := digit_eq_innovation 2 x A n
  norm_num only [Nat.cast_ofNat] at hd
  have step := binary_shift_step x n
  have hi : shift 2 x n < 1 := Int.fract_lt_one _
  constructor
  · by_contra! hl
    have half : shift 2 x n < 1/2 := by linarith [hn.1, hn.2]
    rw [ite_eq_left half] at step
    rw [ite_eq_left (by linarith [hn.1])] at c₀
    rw [ite_eq_left (by linarith [hs.1])] at c₁
    have d : wordAt 2 1 x n = 0 := by
      unfold wordAt
      apply Nat.floor_eq_zero.mpr
      norm_num
      linarith
    omega
  · by_contra! hu
    have half : ¬ shift 2 x n < 1/2 := by linarith [hn.1, hn.2]
    rw [ite_eq_right half] at step
    rw [ite_eq_right (by linarith [hn.2])] at c₀
    rw [ite_eq_right (by linarith [hs.2])] at c₁
    have d : wordAt 2 1 x n = 1 := by
      unfold wordAt
      apply (Nat.floor_eq_iff (by exact mul_nonneg (by positivity) (Int.fract_nonneg _))).mpr
      norm_num
      exact ⟨by linarith, by linarith⟩
    omega

private theorem count_after (P : ℕ → Prop) (K N : ℕ) :
    eventCount P N ≤ K + eventCount (fun n => K ≤ n ∧ P n) N := by
  classical
  have sub : (range N).filter P ⊆ range K ∪ (range N).filter (fun n => K ≤ n ∧ P n) := by
    intro n hn
    by_cases early : n < K
    · exact mem_union_left _ (mem_range.mpr early)
    · exact mem_union_right _ (mem_filter.mpr ⟨(mem_filter.mp hn).1, by omega, (mem_filter.mp hn).2⟩)
  rw [eventCount_eq, eventCount_eq]
  exact (card_le_card sub).trans ((card_union_le ..).trans_eq (by rw [card_range]))

private theorem pair_count {P Q : ℕ → Prop} {K : ℕ} (N : ℕ)
    (reach : ∀ n, K ≤ n → P n → ∃ j ≤ 1, Q (n+j)) :
    eventCount P N ≤ K+1 + 2 * eventCount Q N := by
  classical
  have near := count_within_steps (P := fun n => K ≤ n ∧ P n) (Q := Q) N 1
    (fun n hn => reach n hn.1 hn.2)
  have he : eventCount (fun n => K ≤ n ∧ P n) N ≤ 1+2*eventCount Q N := by
    simpa only [eventCount_eq] using near
  have := count_after P K N
  omega

/-- A finite discrepancy bound for marked starts whose binary shifts stay in a central
interval after index `K`. The extra one accounts for a pair crossing the sample boundary. -/
theorem discrepancy_of_separated_marks (P : ℕ → Prop) {δ : ℝ} {K N : ℕ} (hN : 2 ≤ N) (hδ : δ ≤ 1/4)
    (hint : ∀ n, K ≤ n → P n → δ ≤ shift 2 x n ∧ shift 2 x n ≤ 1-δ) :
    binaryDiscrepancy x N ≤
      max (1-δ) (1-(eventFreq P N - ((K : ℝ)+1)/N)) := by
  classical
  have den : (0 : ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  let p := eventFreq P N - ((K : ℝ)+1)/N
  have Mδ : 1-δ ≤ max (1-δ) (1-p) := le_max_left ..
  have Mp : 1-p ≤ max (1-δ) (1-p) := le_max_right ..
  have single (Q : ℕ → Prop) (sub : ∀ n, K ≤ n → P n → Q n) : p ≤ eventFreq Q N := by
    have inc := eventCount_mono (P := fun n => K ≤ n ∧ P n) (fun n hn => sub n hn.1 hn.2) N
    have count : eventCount P N ≤ K + eventCount Q N :=
      (count_after P K N).trans (Nat.add_le_add_left inc K)
    have realCount : (eventCount P N : ℝ) ≤ (K : ℝ) + eventCount Q N := by exact_mod_cast count
    dsimp [p, eventFreq]
    field_simp
    linarith
  have mass (Q : ℕ → Prop) (reach : ∀ n, K ≤ n → P n → ∃ j ≤ 1, Q (n+j)) :
      p/2 ≤ eventFreq Q N := by
    have bound : (eventCount P N : ℝ) ≤ (K : ℝ)+1+2*(eventCount Q N : ℝ) := by
      exact_mod_cast pair_count N reach
    dsimp [p, eventFreq]
    field_simp
    linarith
  apply discrepancy_le
  intro l u hl hlu hu
  let I (n : ℕ) := l ≤ shift 2 x n ∧ shift 2 x n < u
  have freqI : eventFreq I N = frequency (shift 2 x) l u N := by
    unfold eventFreq frequency I
    rw [eventCount_eq]
  have complement : eventFreq (fun n => ¬ I n) N = 1-eventFreq I N := by
    have hc := card_filter_add_card_filter_not (s := range N) I
    rw [card_range] at hc
    have hcount : (eventCount I N : ℝ) + eventCount (fun n => ¬ I n) N = N := by
      rw [eventCount_eq, eventCount_eq]
      exact_mod_cast hc
    unfold eventFreq
    field_simp
    linarith
  have bounds := eventFreq_bounds I N
  change |frequency (shift 2 x) l u N - (u-l)| ≤ max (1-δ) (1-p)
  rw [← freqI]
  apply abs_le.mpr
  constructor
  · by_cases wide : 1-δ < u-l
    · have bound := single I (fun n hK hp => by
        obtain ⟨low, high⟩ := hint n hK hp
        exact ⟨by linarith, by linarith⟩)
      linarith
    · linarith [bounds.1]
  · by_cases narrow : u-l < δ
    · have bound := mass (fun n => ¬ I n) (fun n hK hp => by
        obtain ⟨low, high⟩ := hint n hK hp
        by_cases cur : I n
        · refine ⟨1, le_rfl, ?_⟩
          rintro ⟨nlo, nhi⟩
          obtain ⟨clo, chi⟩ := cur
          rw [binary_shift_step] at nlo nhi
          split_ifs at nlo nhi <;> linarith
        · exact ⟨0, by decide, by simpa using cur⟩)
      rw [complement] at bound
      by_cases middle : δ/2 ≤ u-l
      · linarith
      by_cases ends : u ≤ δ ∨ 1-δ < l
      · have outside := single (fun n => ¬ I n) (fun n hK hp hi => by
          obtain ⟨low, high⟩ := hint n hK hp
          obtain ⟨il, iu⟩ := hi
          rcases ends with H | H <;> linarith)
        rw [complement] at outside
        linarith
      -- An interval shorter than δ/2 meeting the central band cannot contain
      -- two consecutive shifts, even when the first shift is unmarked.
      have miss (n : ℕ) (_ : True) : ∃ j ≤ 1, ¬ I (n+j) := by
        by_cases cur : I n
        · refine ⟨1, le_rfl, ?_⟩
          rintro ⟨nl, nu⟩
          obtain ⟨cl, cu⟩ := cur
          rw [binary_shift_step] at nl nu
          push Not at ends
          split_ifs at nl nu <;> linarith [ends.1, ends.2]
        · exact ⟨0, by decide, by simpa using cur⟩
      have cnt := count_within_steps (P := fun _ => True) (Q := fun n => ¬ I n) N 1 miss
      simp only [filter_true_of_mem (fun _ _ => trivial), card_range, ← eventCount_eq] at cnt
      have realCount : (N : ℝ) ≤ 1+2*(eventCount (fun n => ¬ I n) N : ℝ) := by exact_mod_cast cnt
      have two : (2 : ℝ) ≤ N := by exact_mod_cast hN
      have outside : 1/4 ≤ eventFreq (fun n => ¬ I n) N := by
        apply (le_div_iff₀ den).mpr
        linarith
      rw [complement] at outside
      linarith
    · linarith [bounds.2]

/-- The calibrated discrepancy gap is at least the smaller of the separation margin
and the full nonneutral density. The medium-width interval case recovers the full
density from the pair estimate by retaining the length term in the discrepancy. -/
theorem discrepancy_of_nonneutral {η p : ℝ} (hη : 0 < η)
    (margin : ∀ᶠ n in atTop, η ≤ scaledError 2 x (A n) n ∧ scaledError 2 x (A n) n ≤ 1-η)
    (density : p ≤ liminf (eventFreq (fun n => innovation 2 A n ≠ 1)) atTop) :
    asymptoticDiscrepancy x ≤ 1-min (η/2) p := by
  obtain ⟨K, hK⟩ := eventually_atTop.mp margin
  let P (n : ℕ) := innovation 2 A n ≠ 1
  have hint (n : ℕ) (hn : K ≤ n) (hp : P n) :
      η/2 ≤ shift 2 x n ∧ shift 2 x n ≤ 1-η/2 := by
    have h := nonneutral_interior hη (hK n hn) (hK (n+1) (by omega)) hp
    exact ⟨h.1, h.2.le⟩
  apply (limsup_le_iff (isCoboundedUnder_le_of_le _ (fun N => (discrepancy_bounds x N).1))
    (isBoundedUnder_of_eventually_le (.of_forall fun N => (discrepancy_bounds x N).2))).mpr
  intro y hy
  have hδ : 1-η/2 < y := by linarith [min_le_left (η/2) p]
  have hp : 1-y < p := by linarith [min_le_right (η/2) p]
  obtain ⟨t, ht, htp⟩ := exists_between hp
  have high := eventually_lt_of_lt_liminf (f := atTop) (u := eventFreq P) (htp.trans_le density)
    (isBoundedUnder_of_eventually_ge (.of_forall fun N => (eventFreq_bounds P N).1))
  have small := (tendsto_const_div_atTop_nhds_zero_nat ((K : ℝ)+1)).eventually_lt_const (sub_pos.mpr ht)
  have quarter : η/2 ≤ 1/4 := by linarith [(hK K le_rfl).1, (hK K le_rfl).2]
  filter_upwards [high, small, eventually_ge_atTop 2] with N hm he hN
  apply (discrepancy_of_separated_marks P hN quarter hint).trans_lt (max_lt hδ ?_)
  linarith

end NormalityChecker.ConvergenceDynamics
