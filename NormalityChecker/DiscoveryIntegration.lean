module

public import NormalityChecker.ArithmeticBalance
public import NormalityChecker.StonehamStatements

/-! # Phase 45 discovery interfaces

Exact arithmetic certificates, carry identities, and transfer theorems for
the Phase 45 tracks. Hypotheses on a tail, empirical law, or finite certificate
are explicit in the corresponding statement.
-/

@[expose] public section

open Finset Filter
open scoped BigOperators Topology

namespace NormalityChecker.DiscoveryIntegration

open SimpleNormalityKernel (wordAt)
open ArithmeticBalance (radix_digit_sum logWrap logRationalCarry)

section Wrap

/-- The integer carry measures the difference of the two integer parts. -/
theorem floor_with_tail (head tail : ℝ) :
    ⌊head + tail⌋ = ⌊head⌋ + ⌊Int.fract head + tail⌋ := by
  have h : head + tail = (Int.fract head + tail) + (⌊head⌋ : ℝ) := by
    simp only [Int.fract]
    ring
  rw [h, Int.floor_add_intCast, add_comm]

private theorem sum_forced_step (b : ℝ) (s g : ℕ → ℝ)
    (hs : ∀ n, s (n + 1) = b * s n + g n) (N : ℕ) :
    (b - 1) * (∑ n ∈ range N, s (n + 1)) =
      b * (s N - s 0) - ∑ n ∈ range N, g n := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [sum_range_succ, sum_range_succ, mul_add, ih]
    linarith [hs N]

/-- Exact digit sum of a forced radix expansion. The prefix starts at zero,
and the integer carry is allowed to have either sign. -/
theorem forced_digit_sum (b : ℕ) (x : ℝ) (s g tail : ℕ → ℝ) (N : ℕ)
    (hx : x ∈ Set.Ico (0 : ℝ) 1) (h0 : s 0 = 0)
    (hs : ∀ n, s (n + 1) = (b : ℝ) * s n + g n)
    (ht : ∀ n, (b : ℝ)^n * x = s n + tail n) :
    let r := fun n => Int.fract (s n)
    let c := fun n => (⌊r n + tail n⌋ : ℝ)
    ∑ n ∈ range N, (wordAt b 1 x n : ℝ) =
      ((b : ℝ) - 1) * (∑ n ∈ range N, (r (n + 1) - c (n + 1))) +
        (∑ n ∈ range N, g n) + b * c N - b * r N := by
  let f : ℕ → ℝ := fun n => (⌊(b : ℝ)^n * x⌋ : ℤ)
  have hf (n : ℕ) : f (n + 1) = (b : ℝ) * f n + wordAt b 1 x n := by
    have hd := ArithmeticBalance.greedy_digit_step b x n
    unfold f
    unfold shift Int.fract at hd
    rw [pow_succ] at hd ⊢
    linarith
  have hf0 : f 0 = 0 := by simpa [f] using Int.floor_eq_zero_iff.mpr hx
  have hfs := sum_forced_step b f (fun n => wordAt b 1 x n) hf N
  have hss := sum_forced_step b s g hs N
  rw [hf0, sub_zero] at hfs
  rw [h0, sub_zero] at hss
  have hsplit (n : ℕ) :
      s n - f n = Int.fract (s n) - (⌊Int.fract (s n) + tail n⌋ : ℤ) := by
    dsimp [f]
    rw [ht, floor_with_tail, Int.cast_add]
    unfold Int.fract
    ring
  dsimp
  simp_rw [← hsplit]
  rw [sum_sub_distrib, mul_sub]
  have hlast := congrArg (fun v : ℝ => (b : ℝ) * v) (hsplit N)
  change (b : ℝ) * _ = (b : ℝ) * _ at hlast
  linarith [hlast]

/-- The exit carry recovers the total positive occupancy of a complete
marked episode. -/
theorem positive_wrap_duration_from_exit {n L : ℕ} (hn : 0 < n)
    (hrun : ∀ j < L, logRationalCarry (n + j) = 1)
    (hexit : logRationalCarry (n + L) ≠ 1) :
    ∑ j ∈ range (L + 1), logWrap (n + j) =
      (L + 1 : ℕ) * (logRationalCarry (n + L) / 2) := by
  have he := ArithmeticBalance.log_carry_run_recovery hn hrun hexit
  have hconst (j : ℕ) (hj : j ≤ L) : logWrap (n + j) = logWrap n := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [← ih (by omega)]
      exact ((ArithmeticBalance.log_carry_symbols (n := n + j) (by omega)).1
        (hrun j (by omega))).symm
  calc
    _ = ∑ _j ∈ range (L + 1), logWrap n :=
      sum_congr rfl fun j hj => hconst j (Nat.lt_succ_iff.mp (mem_range.mp hj))
    _ = _ := by simp [he]

/-- A run with remaining length greater than H is marked when the exit
phase is below one and the tail is at least the inverse of b^(H+1). -/
theorem wrap_run_lower_bound (L H P : ℕ) {b exit : ℝ} (hb : 1 ≤ b)
    (he : exit < 1) (t : ℕ → ℝ)
    (ht : ∀ j < min P L, 1 / b^(H + 1) ≤ t j) :
    min P (L - H) ≤
      ((range (min P L)).filter fun j => exit / b^(L - j) < t j).card := by
  rw [← card_range (min P (L - H))]
  apply card_le_card
  intro j hj
  have hj' := mem_range.mp hj
  have hP : j < min P L := by omega
  refine mem_filter.mpr ⟨mem_range.mpr hP, ?_⟩
  have hpow : b^(H + 1) ≤ b^(L - j) := pow_le_pow_right₀ hb (by omega)
  exact ((div_lt_div_of_pos_right he (by positivity)).trans_le
    (div_le_div_of_nonneg_left zero_le_one (by positivity) hpow)).trans_le (ht j hP)

end Wrap

section Guards

private theorem floor_fract_mul (M : ℕ) (y : ℝ) :
    ⌊(M : ℝ) * Int.fract y⌋ = ⌊(M : ℝ) * y⌋ - (M : ℤ) * ⌊y⌋ := by
  rw [Int.fract, mul_sub, ← Int.cast_natCast M (R := ℝ), ← Int.cast_mul,
    Int.floor_sub_intCast]

/-- The full range of lifted floor values gives the possible word residues,
including enclosures that cross an integer. -/
theorem guarded_word_interval (b m : ℕ) (hb : 0 < b) (x ρ E lo hi : ℝ)
    (hlo : lo ≤ E) (hhi : E ≤ hi) (n : ℕ) (hphase : shift b x n = Int.fract (ρ + E)) :
    ∃ p : ℤ, ⌊(b : ℝ)^m * (ρ + lo)⌋ ≤ p ∧ p ≤ ⌊(b : ℝ)^m * (ρ + hi)⌋ ∧
      (wordAt b m x n : ℤ) = p % (b : ℤ)^m := by
  refine ⟨⌊(b : ℝ)^m * (ρ + E)⌋, Int.floor_mono ?_, Int.floor_mono ?_, ?_⟩
  · gcongr
  · gcongr
  unfold wordAt
  rw [hphase, Int.natCast_floor_eq_floor (mul_nonneg (by positivity) (Int.fract_nonneg _))]
  have hp : 0 ≤ ⌊(b : ℝ)^m * Int.fract (ρ + E)⌋ :=
    Int.floor_nonneg.mpr (by positivity)
  have ht : ⌊(b : ℝ)^m * Int.fract (ρ + E)⌋ < (b : ℤ)^m := by
    apply Int.floor_lt.mpr
    push_cast
    exact mul_lt_of_lt_one_right (by positivity) (Int.fract_lt_one _)
  rw [← Int.emod_eq_of_lt hp ht, ← Nat.cast_pow (α := ℝ), floor_fract_mul]
  push_cast
  simp

end Guards

section Schedule

/-- Number of terms kept in the odd-denominator logarithm head at shift j. -/
def oddCutoff (j : ℕ) : ℕ := j - j.log2

private theorem level_le_shift (j : ℕ) : j.log2 ≤ j :=
  by rcases Nat.eq_zero_or_pos j with rfl | hj
     · decide
     · exact (Nat.lt_pow_self (by decide : 1 < 2) (n := j.log2)).le.trans
         (Nat.log2_self_le hj.ne')

private theorem is_dyadic_iff (j : ℕ) : j = 2^j.log2 ↔ ∃ k : ℕ, j = 2^k := by
  constructor
  · exact fun h => ⟨_, h⟩
  · rintro ⟨k,rfl⟩
    rw [Nat.log2_two_pow]

private theorem log2_step (j : ℕ) (hj : 0 < j) :
    (j + 1).log2 = j.log2 + if j + 1 = 2^(j+1).log2 then 1 else 0 := by
  let k := j.log2
  have hlo : 2^k ≤ j := Nat.log2_self_le hj.ne'
  have hhi : j < 2^(k+1) := Nat.lt_log2_self
  by_cases h : j + 1 = 2^(k + 1)
  · have hlog : (j+1).log2 = k+1 := by rw [h, Nat.log2_two_pow]
    rw [hlog, ite_eq_left h]
  · have hnext : (j + 1).log2 = k :=
      (Nat.log2_eq_iff (by omega)).mpr ⟨by omega, by omega⟩
    rw [hnext, ite_eq_right (show j+1 ≠ 2^k by omega), add_zero]

/-- From a positive shift to the next, the cutoff increases by one except when the
new shift is a power of two, at which point the cutoff stays fixed. -/
theorem odd_cutoff_step (j : ℕ) (hj : 0 < j) :
    oddCutoff (j + 1) = oddCutoff j + if j + 1 = 2^(j+1).log2 then 0 else 1 := by
  have hl := log2_step j hj
  have hb := level_le_shift j
  unfold oddCutoff
  split <;> rename_i h
  · rw [ite_eq_left h] at hl
    omega
  · rw [ite_eq_right h] at hl
    omega

private theorem oddCutoff_mono : Monotone oddCutoff := by
  apply monotone_nat_of_le_succ
  intro j
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · decide
  rw [odd_cutoff_step j hj]
  exact Nat.le_add_right _ _

private theorem oddCutoff_strict_two (j : ℕ) (hj : 0 < j) :
    oddCutoff j < oddCutoff (j+2) := by
  classical
  rw [show j+2 = (j+1)+1 by omega, odd_cutoff_step (j+1) (by omega), odd_cutoff_step j hj]
  by_cases h : j + 1 = 2^(j+1).log2
  · rw [ite_eq_left h, ite_eq_right]
    · omega
    · intro hl
      obtain ⟨k,hk⟩ := (is_dyadic_iff _).mp h
      obtain ⟨l,hl⟩ := (is_dyadic_iff _).mp hl
      have he (a : ℕ) (ha : 1 < 2^a) : (2^a) % 2 = 0 := by
        cases a with
        | zero => simp at ha
        | succ a => simp [pow_succ]
      have e1 := he k (by omega)
      have e2 := he l (by omega)
      omega
  · rw [ite_eq_right h]
    omega

/-- A positive schedule value is attained; from index one any two
indices separated by at least two give distinct values. -/
theorem odd_cutoff_surjective_positive (m : ℕ) (hm : 0 < m) :
    ∃ j > 0, oddCutoff j = m := by
  have hex : ∀ t : ℕ, ∃ j > 0, t ≤ oddCutoff j := by
    intro t
    induction t with
    | zero => exact ⟨1, by decide, Nat.zero_le _⟩
    | succ t ih =>
      obtain ⟨j,hj,h⟩ := ih
      exact ⟨j+2, by omega, (Nat.succ_le_succ h).trans (oddCutoff_strict_two j hj)⟩
  have hex' : ∃ j, m ≤ oddCutoff (j + 1) := by
    obtain ⟨j,hj,h⟩ := hex m
    exact ⟨j-1, by simpa [Nat.sub_add_cancel hj] using h⟩
  let n := Nat.find hex'
  have hn : m ≤ oddCutoff (n+1) := Nat.find_spec hex'
  refine ⟨n+1, by omega, le_antisymm ?_ hn⟩
  cases hn0 : n with
  | zero =>
    change oddCutoff 1 ≤ m
    have h1 : oddCutoff 1 = 1 := by decide
    omega
  | succ k =>
    have hprev : ¬ m ≤ oddCutoff (k+1) := Nat.find_min hex' (by omega : k < n)
    have hstep := odd_cutoff_step (k+1) (by omega)
    change oddCutoff (k+1+1) ≤ m
    rw [hstep]
    split <;> omega

/-- The positive fibre has a repeated value exactly at a dyadic seam.
The step theorem and the two-step inequality give its two indices. -/
theorem odd_cutoff_repeated_iff (m : ℕ) :
    (∃ i j : ℕ, 0 < i ∧ i < j ∧ oddCutoff i = m ∧ oddCutoff j = m) ↔
      ∃ k > 0, m = 2^k - k := by
  classical
  constructor
  · rintro ⟨i,j,hi,hij,him,hjm⟩
    have he : j = i + 1 := by
      by_contra h
      have ht := (oddCutoff_strict_two i hi).trans_le (oddCutoff_mono (show i+2 ≤ j by omega))
      omega
    subst j
    have hs := odd_cutoff_step i hi
    by_cases h : ∃ k : ℕ, i+1 = 2^k
    · obtain ⟨k,hk⟩ := h
      have hk0 : 0 < k := by
        by_contra hn
        have : k = 0 := by omega
        simp [this] at hk
        omega
      refine ⟨k,hk0,?_⟩
      rw [← hjm, hk, oddCutoff, Nat.log2_two_pow]
    · rw [ite_eq_right (fun hh => h ((is_dyadic_iff _).mp hh))] at hs
      omega
  · rintro ⟨k,hk,rfl⟩
    have hpow : 1 < (2:ℕ)^k := one_lt_pow₀ (by decide) hk.ne'
    let i := 2^k-1
    have hstep : i+1 = 2^k := by omega
    have he : oddCutoff (i+1) = 2^k-k := by rw [hstep, oddCutoff, Nat.log2_two_pow]
    have hs := odd_cutoff_step i (by omega)
    rw [ite_eq_left ((is_dyadic_iff _).mpr ⟨k,hstep⟩), add_zero] at hs
    exact ⟨i,i+1,by omega,by omega,hs.symm.trans he,he⟩

/-- Every cutoff occurs at most twice on positive shifts. Among three increasing
positive shifts, the first has a strictly smaller cutoff than the last. -/
theorem odd_cutoff_fibre_at_most_two {i j k : ℕ} (hi : 0 < i) (hij : i < j) (hjk : j < k) :
    oddCutoff i < oddCutoff k :=
  (oddCutoff_strict_two i hi).trans_le (oddCutoff_mono (by omega))

/-- Common-denominator residue update, including a pause with entering numerator zero. -/
theorem odd_residue_update (old new scale entering : ℤ) (hscale : new = scale * old)
    (num residue : ℤ) (h : num % old = residue % old) :
    (2 * scale * num + entering) % new = (2 * scale * residue + entering) % new := by
  have he : num ≡ residue [ZMOD old] := h
  have hm := (Int.ModEq.mul_left' (c := 2 * scale) he).add_right entering
  rw [hscale]
  exact Int.ModEq.of_dvd ⟨2, by ring⟩ hm

end Schedule

section TransitionEnclosures

/-- The lifted index changes at precisely the odd quarter boundaries.
Its parity is one exactly for a binary transition. -/
noncomputable def binaryTransitionIndex (x : ℝ) (j : ℕ) : ℤ :=
  (⌊(2 : ℝ)^(j+2) * x⌋ + 1) / 2

/-- The binary digits in the length-two window at shift `j` differ exactly when
`binaryTransitionIndex x j` is odd. -/
theorem binary_transition_iff_odd_index (x : ℝ) (j : ℕ) :
    (wordAt 2 2 x j = 1 ∨ wordAt 2 2 x j = 2) ↔ binaryTransitionIndex x j % 2 = 1 := by
  have h := guarded_word_interval 2 2 (by decide) x ((2:ℝ)^j*x) 0 0 0 le_rfl le_rfl j
    (by simp [shift])
  obtain ⟨p,hp₁,hp₂,hp⟩ := h
  simp only [add_zero] at hp₁ hp₂
  change ⌊(2:ℝ)^2 * ((2:ℝ)^j*x)⌋ ≤ p at hp₁
  change p ≤ ⌊(2:ℝ)^2 * ((2:ℝ)^j*x)⌋ at hp₂
  have he : p = ⌊(2 : ℝ)^(j+2)*x⌋ := by
    rw [pow_add]
    rw [show (2 : ℝ) ^ (2 : ℕ) * (2 ^ j * x) = 2 ^ j * 2 ^ (2 : ℕ) * x by ring] at hp₁ hp₂
    omega
  rw [he] at hp
  norm_num at hp
  unfold binaryTransitionIndex
  omega

private theorem transition_boundary {lo hi : ℝ} (h : lo ≤ hi) {j : ℕ}
    (hd : binaryTransitionIndex lo j ≠ binaryTransitionIndex hi j) :
    ∃ z : ℤ, z % 2 = 1 ∧ (2 : ℝ)^(j+2)*lo < z ∧
      (z : ℝ) ≤ (2 : ℝ)^(j+2)*hi := by
  let p := ⌊(2 : ℝ)^(j+2)*lo⌋
  let q := ⌊(2 : ℝ)^(j+2)*hi⌋
  have hpq : p ≤ q := Int.floor_mono (by gcongr)
  change (p+1)/2 ≠ (q+1)/2 at hd
  let z : ℤ := 2*((p+1)/2)+1
  have hz : p < z ∧ z ≤ q := by omega
  have hcast : (p : ℝ) + 1 ≤ z := by exact_mod_cast (show p+1 ≤ z by omega)
  exact ⟨z, by omega, (Int.lt_floor_add_one _).trans_le hcast, Int.le_floor.mp hz.2⟩

/-- A single enclosure of width below the finest boundary spacing can
leave at most one transition ambiguous. Both endpoints are included. -/
theorem narrow_enclosure_unique_transition {lo hi : ℝ} (h : lo ≤ hi) (a N : ℕ)
    (hw : hi - lo < 1 / (2 : ℝ)^(a+N+1)) :
    ((Ico a (a+N)).filter fun j =>
      binaryTransitionIndex lo j ≠ binaryTransitionIndex hi j).card ≤ 1 := by
  apply Finset.card_le_one.mpr
  intro i hi₁ j hj₁
  obtain ⟨hi₂, hi₃⟩ := mem_filter.mp hi₁
  obtain ⟨hj₂, hj₃⟩ := mem_filter.mp hj₁
  have hi₄ := (mem_Ico.mp hi₂).2
  have hj₄ := (mem_Ico.mp hj₂).2
  obtain ⟨u,hu,hu₁,hu₂⟩ := transition_boundary h hi₃
  obtain ⟨v,hv,hv₁,hv₂⟩ := transition_boundary h hj₃
  let M := a+N+1
  let liftAt (k : ℕ) (z : ℤ) := z * (2 : ℤ)^(M-(k+2))
  have scale (k : ℕ) (hk : k < a+N) :
      (2 : ℝ)^(k+2) * (2 : ℝ)^(M-(k+2)) = 2^M := by
    rw [← pow_add, Nat.add_sub_of_le (show k+2 ≤ M by omega)]
  have lift_bounds (k : ℕ) (hk : k < a+N) (z : ℤ)
      (h₁ : (2:ℝ)^(k+2)*lo < z) (h₂ : (z:ℝ) ≤ (2:ℝ)^(k+2)*hi) :
      (2:ℝ)^M*lo < liftAt k z ∧ (liftAt k z : ℝ) ≤ (2:ℝ)^M*hi := by
    push_cast [liftAt]
    rw [← scale k hk]
    constructor
    · convert mul_lt_mul_of_pos_right h₁ (show 0 < (2:ℝ)^(M-(k+2)) by positivity) using 1; ring
    · convert mul_le_mul_of_nonneg_right h₂ (show 0 ≤ (2:ℝ)^(M-(k+2)) by positivity) using 1; ring
  have bu := lift_bounds i hi₄ u hu₁ hu₂
  have bv := lift_bounds j hj₄ v hv₁ hv₂
  have hwide : (2 : ℝ)^M * hi - (2 : ℝ)^M * lo < 1 := by
    have hh := (lt_div_iff₀ (show 0 < (2 : ℝ)^M by positivity)).mp hw
    nlinarith
  have he : liftAt i u = liftAt j v := by
    by_contra hn
    have ht : liftAt i u + 1 ≤ liftAt j v ∨ liftAt j v + 1 ≤ liftAt i u := by omega
    rcases ht with ht | ht
    · have ht' : (liftAt i u : ℝ) + 1 ≤ liftAt j v := by exact_mod_cast ht
      linarith [bu.1, bv.2]
    · have ht' : (liftAt j v : ℝ) + 1 ≤ liftAt i u := by exact_mod_cast ht
      linarith [bv.1, bu.2]
  have odd_unique (p q : ℤ) (hp : p % 2 = 1) (hq : q % 2 = 1)
      (e f : ℕ) (heq : p*(2:ℤ)^e = q*2^f) : e = f := by
    have cancelLess (p q : ℤ) (hp : p % 2 = 1) (e f : ℕ) (hlt : e < f)
        (heq : p*(2:ℤ)^e = q*2^f) : False := by
      have hd : f = e + (f-e-1) + 1 := by omega
      conv at heq => rhs; rw [hd, pow_succ, pow_add]
      have hcancel : p = q * (2:ℤ)^(f-e-1) * 2 := by
        apply mul_right_cancel₀ (show (2:ℤ)^e ≠ 0 by positivity)
        linear_combination heq
      omega
    rcases lt_trichotomy e f with hh | hh | hh
    · exact (cancelLess p q hp e f hh heq).elim
    · exact hh
    · exact (cancelLess q p hq f e hh heq.symm).elim
  have hh := odd_unique u v hu hv _ _ he
  omega

end TransitionEnclosures

section Collective

open ArithmeticBalance (flag)

/-- The phase defect of adding a remainder, expressed using its aggregate
fractional phase and the final threshold carry. -/
theorem collective_threshold (b : ℕ) (A R : ℝ) (n : ℕ) :
    shift b (A+R) n - shift b A n =
      shift b R n - flag (1 ≤ shift b A n + shift b R n) := by
  rw [ArithmeticBalance.two_component_carry]
  have h₀ : 0 ≤ shift b A n + shift b R n := add_nonneg (Int.fract_nonneg _) (Int.fract_nonneg _)
  have h₂ : shift b A n + shift b R n < 2 := by
    have hA : shift b A n < 1 := Int.fract_lt_one _
    have hR : shift b R n < 1 := Int.fract_lt_one _
    linarith
  classical
  by_cases h : 1 ≤ shift b A n + shift b R n
  · have hf : ⌊shift b A n + shift b R n⌋ = 1 :=
      Int.floor_eq_iff.mpr ⟨by exact_mod_cast h, by norm_num; exact h₂⟩
    rw [flag, ite_eq_left h, hf]
    push_cast
    ring
  · have hf : ⌊shift b A n + shift b R n⌋ = 0 := Int.floor_eq_zero_iff.mpr ⟨h₀, lt_of_not_ge h⟩
    rw [flag, ite_eq_right h, hf]
    push_cast
    ring

/-- The digit-sum difference between `A + R` and `A` over the window of length `N`
at shift `h` is `b - 1` times the sum of their shift differences, plus the endpoint correction. -/
theorem collective_digit_transfer (b : ℕ) (A R : ℝ) (h N : ℕ) :
    let e := fun n => shift b (A+R) n - shift b A n
    ∑ n ∈ range N, ((wordAt b 1 (A+R) (h+n) : ℝ) - wordAt b 1 A (h+n)) =
      ((b : ℝ)-1) * (∑ n ∈ range N, e (h+n)) + e h - e (h+N) := by
  dsimp
  rw [sum_sub_distrib, sum_sub_distrib, radix_digit_sum, radix_digit_sum]
  ring

/-- The radix shift of the sum of `A` and the `Y i` is the fractional part
of the sum of their individual shifts. -/
theorem finite_collective_carry {ι : Type*} [Fintype ι] (b : ℕ) (A : ℝ)
    (Y : ι → ℝ) (n : ℕ) :
    let v := ∑ i, shift b (Y i) n
    shift b (A + ∑ i, Y i) n = shift b A n + v - ⌊shift b A n + v⌋ := by
  dsimp
  rw [ArithmeticBalance.two_component_carry, ArithmeticBalance.collective_carry_state]
  set v := ∑ i, shift b (Y i) n
  rw [show shift b A n + (v - ArithmeticBalance.collectiveCarry b Y n) =
    (shift b A n + v) - (ArithmeticBalance.collectiveCarry b Y n : ℝ) by ring,
    Int.floor_sub_intCast, Int.cast_sub]
  unfold Int.fract
  ring

/-- Signed truncation keeps the fractional part of a negative summand
small when the summand is small. -/
noncomputable def signedPhase (x : ℝ) : ℝ :=
  if x < 0 then -Int.fract (-x) else Int.fract x

private theorem signedPhase_residue (x : ℝ) : ∃ k : ℤ, x - signedPhase x = k := by
  by_cases hx : x < 0
  · refine ⟨-⌊-x⌋, ?_⟩
    simp only [signedPhase, ite_eq_left hx, Int.fract, Int.cast_neg]
    ring
  · refine ⟨⌊x⌋, ?_⟩
    simp only [signedPhase, ite_eq_right hx, Int.fract]
    ring

private theorem signedPhase_eq_self {x : ℝ} (hx : ‖x‖ < 1) : signedPhase x = x := by
  rw [Real.norm_eq_abs, abs_lt] at hx
  by_cases h : x < 0
  · have hf : ⌊-x⌋ = 0 := Int.floor_eq_zero_iff.mpr ⟨by linarith, by linarith [hx.1]⟩
    simp only [signedPhase, ite_eq_left h, Int.fract, hf, Int.cast_zero, sub_zero, neg_neg]
  · have hf : ⌊x⌋ = 0 := Int.floor_eq_zero_iff.mpr ⟨le_of_not_gt h, hx.2⟩
    simp only [signedPhase, ite_eq_right h, Int.fract, hf, Int.cast_zero, sub_zero]

/-- At each fixed shift only finitely many summands have a nonzero
signed integer part. -/
theorem countable_collective_carry (b : ℕ) (A : ℝ) (Y : ℕ → ℝ)
    (hY : Summable Y) (n : ℕ) :
    let v := ∑' i, signedPhase ((b : ℝ)^n * Y i)
    shift b (A + ∑' i, Y i) n = shift b A n + v - ⌊shift b A n + v⌋ := by
  let z : ℕ → ℝ := fun i => (b : ℝ)^n * Y i
  have hz : Summable z := hY.mul_left _
  have he : ∀ᶠ i in atTop, signedPhase (z i) = z i := by
    have hn := hz.tendsto_atTop_zero.norm
    simp only [norm_zero] at hn
    filter_upwards [hn.eventually_lt_const (show (0:ℝ) < 1 by norm_num)] with i hi
    exact signedPhase_eq_self hi
  obtain ⟨J,hJ⟩ := eventually_atTop.mp he
  have hv : Summable (fun i => signedPhase (z i)) :=
    (summable_nat_add_iff J).mp (by
      simpa only [hJ _ (Nat.le_add_left J _)] using (summable_nat_add_iff J).mpr hz)
  choose k hk using fun i => signedPhase_residue (z i)
  dsimp
  change Int.fract ((b : ℝ)^n * (A + ∑' i, Y i)) =
    Int.fract (shift b A n + ∑' i, signedPhase (z i))
  rw [mul_add, ← tsum_mul_left]
  change Int.fract ((b : ℝ)^n * A + ∑' i, z i) = _
  rw [← hz.sum_add_tsum_nat_add J, ← hv.sum_add_tsum_nat_add J]
  have htail : (∑' i : ℕ, signedPhase (z (i+J))) = ∑' i : ℕ, z (i+J) :=
    tsum_congr fun i => hJ _ (Nat.le_add_left J _)
  rw [htail]
  let K : ℤ := ⌊(b : ℝ)^n * A⌋ + ∑ i ∈ range J, k i
  have hK : (b : ℝ)^n * A + ((∑ i ∈ range J, z i) + ∑' i, z (i+J)) =
      (shift b A n + ((∑ i ∈ range J, signedPhase (z i)) + ∑' i, z (i+J))) + (K : ℝ) := by
    have hsum : (∑ i ∈ range J, z i) - (∑ i ∈ range J, signedPhase (z i)) =
        ((∑ i ∈ range J, k i : ℤ) : ℝ) := by
      rw [← sum_sub_distrib, Int.cast_sum]
      exact sum_congr rfl fun i _ => hk i
    dsimp only [K, shift, Int.fract]
    rw [Int.cast_add]
    linarith
  rw [hK, Int.fract_add_intCast]

/-- The finite and countable carry identities both feed this binary
criterion by substitution of their respective phase defects. -/
theorem binary_collective_balance_iff (A R : ℝ)
    (hA : ConstraintSynthesis.SimplyNormalIn 2 A) :
    ConstraintSynthesis.SimplyNormalIn 2 (A+R) ↔
      Tendsto (fun N : ℕ => (∑ n ∈ range N,
        (shift 2 R n - flag (1 ≤ shift 2 A n + shift 2 R n))) / (N : ℝ))
        atTop (𝓝 0) := by
  have ha := (ArithmeticBalance.binary_simply_normal_iff_mean A).1.mp hA
  rw [(ArithmeticBalance.binary_simply_normal_iff_mean _).1]
  simp_rw [← collective_threshold, sum_sub_distrib, sub_div]
  constructor
  · intro h
    simpa using h.sub ha
  · intro h
    have he := h.add ha
    simpa only [sub_add_cancel, zero_add] using he

/-- Redistributing each native coefficient among finitely many packets
preserves the total weight of any linear evaluation of those packets. -/
theorem weighted_reset_conservation {ι κ : Type*} (seeds : Finset ι) (packets : Finset κ)
    (w : ι → ℚ) (part : κ → ι → ℚ) (value : ι → ℚ)
    (hs : ∀ i ∈ seeds, ∑ p ∈ packets, part p i = w i) :
    ∑ p ∈ packets, ∑ i ∈ seeds, part p i * value i = ∑ i ∈ seeds, w i * value i := by
  rw [sum_comm]
  exact sum_congr rfl fun i hi => by rw [← sum_mul, hs i hi]

end Collective

section Certificates

/-- A complete finite enumeration with a sound rejection test gives
an exact exclusion for every object represented in the enumeration. -/
theorem finite_certificate_excludes {α β : Type*} (candidates : Finset α)
    (encode : β → α) (valid : β → Prop) (accept : α → Bool)
    (complete : ∀ x, valid x → encode x ∈ candidates)
    (sound : ∀ x, valid x → accept (encode x) = true)
    (certificate : ∀ a ∈ candidates, accept a = false) :
    ∀ x, ¬ valid x := by
  intro x hx
  have hc := certificate (encode x) (complete x hx)
  rw [sound x hx] at hc
  contradiction

/-- A unique surviving summand modulo a protecting prime prevents
vanishing of the cleared numerator. The ring formulation also works at
composite moduli when the protected residue is known to be nonzero. -/
theorem protected_residue_exclusion {ι R : Type*} [AddCommMonoid R]
    (s : Finset ι) (v : ι → R) {i : ι} (hi : i ∈ s)
    (hunit : v i ≠ 0) (hzero : ∀ j ∈ s, j ≠ i → v j = 0) :
    ∑ j ∈ s, v j ≠ 0 := by
  classical
  simpa only [sum_eq_single_of_mem i hi hzero] using hunit

/-- The exponent-spacing lift for the ternary suffix test in Erdős #406. -/
theorem ternary_lift_multiplier (k : ℕ) :
    (2 : ℤ)^(2*3^k) ≡ 1 + 3^(k+1) [ZMOD 3^(k+2)] := by
  induction k with
  | zero => decide
  | succ k ih =>
    have hpow : 2 * 3^(k+1) = (2 * 3^k) * 3 := by rw [pow_succ, mul_assoc]
    obtain ⟨r, hr⟩ := Int.modEq_iff_dvd.mp ih
    let t : ℤ := 3^k
    have ha : (2:ℤ)^(2*3^k) = 1 + 3*t*(1-3*r) := by
      rw [pow_succ, show k+2 = k+1+1 by omega, pow_succ, pow_succ] at hr
      dsimp only [t]
      linear_combination -hr
    rw [hpow, pow_mul, ha]
    apply Int.modEq_iff_dvd.mpr
    refine ⟨r - t*(1-3*r)^2 - t^2*(1-3*r)^3, ?_⟩
    rw [show k+1+2 = k+1+1+1 by omega]
    simp only [pow_succ (3:ℤ), ← show (3:ℤ)^k = t from rfl]
    ring

/-- In a ternary lift the next digit is an affine permutation of the
three choices whenever the low residue is a unit. -/
theorem ternary_lift_digit {q : ℤ} (hq : 0 < q) (old : ℤ) (j : ℤ) :
    ((old + j*q*old) / q) % 3 = (old / q + j*old) % 3 := by
  rw [show old + j*q*old = old + (j*old)*q by ring, Int.add_mul_ediv_right _ _ hq.ne']

/-- If `old` is a unit modulo three, then for positive `q` at least one of the
three lifts `old + j*q*old` has integer quotient by `q` congruent to two modulo three. -/
theorem ternary_three_lifts_excluded (old : ℤ) {q : ℤ} (hq : 0 < q)
    (hu : old % 3 ≠ 0) :
    ∃ j : Fin 3, ((old + (j.val : ℤ)*q*old) / q) % 3 = 2 := by
  have ho : old % 3 = 1 ∨ old % 3 = 2 := by
    have h := Int.emod_nonneg old (by decide : (3:ℤ) ≠ 0)
    have h' := Int.emod_lt_of_pos old (by decide : (0:ℤ) < 3)
    omega
  by_cases h : (old / q) % 3 = 2
  · exact ⟨0, by simpa [ternary_lift_digit hq] using h⟩
  · by_cases h₁ : (old / q + old) % 3 = 2
    · refine ⟨1, ?_⟩
      rw [ternary_lift_digit hq]
      simpa using h₁
    · refine ⟨2, ?_⟩
      rw [ternary_lift_digit hq]
      change (old / q + 2*old) % 3 = 2
      omega

end Certificates

section OrderExtension

open ArithmeticBalance (anchoredWalsh bitSign walsh)
open HigherOrderTower (OrderNormal cyclicCount sparseQuadPerturb)
open RadixPowerTower (zeroOrbitSubgroup zeroOrbitSubgroup_pow_eq)

/-- Abstract linear-algebra interface for rational endpoint arrays with zero row
and column sums. All entries vanish exactly when the cells with both endpoints
nonzero vanish. The largest digit is `b`, so the radix is `b + 1`.
The dimension `(b+1)^m * b^2` of the zero-margin space is recorded separately
from the test on `H`. The instantiation with `wordFreq` is unformalized here. -/
theorem endpoint_order_extension (b m : ℕ)
    (H : (Fin m → Fin (b+1)) → Fin (b+1) → Fin (b+1) → ℚ)
    (hrow : ∀ u a, ∑ c, H u a c = 0) (hcol : ∀ u c, ∑ a, H u a c = 0) :
    ((∀ u a c, H u a c = 0) ↔ ∀ u (i j : Fin b), H u i.succ j.succ = 0) ∧
      Module.finrank ℚ (ArithmeticBalance.zeroMargins b m) = (b+1)^m * b^2 := by
  refine ⟨⟨fun h u i j => h u i.succ j.succ, ?_⟩,
    ArithmeticBalance.independent_order_extension_dimension b m⟩
  intro h u a c
  have he := ArithmeticBalance.complete_table_unique (H u) (hrow u) (hcol u)
  have hz := ArithmeticBalance.complete_table_unique
    (fun _ _ : Fin (b+1) => (0:ℚ)) (by simp) (by simp)
  have hfree : (fun i j : Fin b => H u i.succ j.succ) = fun _ _ => 0 := by
    funext i j
    exact h u i j
  have ht : H u = fun _ _ => 0 := he.symm.trans (by rw [hfree, hz])
  exact congrFun (congrFun ht a) c

/-- For binary endpoint arrays with zero row and column sums, vanishing of all
entries is equivalent to vanishing of all anchored Walsh coefficients. -/
theorem walsh_order_extension {m : ℕ}
    (H : (Fin m → Fin 2) → Fin 2 → Fin 2 → ℚ)
    (hrow : ∀ u a, ∑ c, H u a c = 0) (hcol : ∀ u c, ∑ a, H u a c = 0) :
    (∀ u a c, H u a c = 0) ↔ ∀ s, anchoredWalsh H s = 0 := by
  constructor
  · intro h s
    simp [anchoredWalsh, h]
  · intro h u a c
    rw [ArithmeticBalance.anchored_walsh_reconstruction H u a c]
    simp [h, hrow, hcol]

private theorem multiplier_template_order {L r : ℕ} (hL : 1 ≤ L)
    (hr : 0 < r) (hr' : r < 2^16 - 1) {u : ℝ} (hu : u ∈ zeroOrbitSubgroup 2) :
    OrderNormal 2 L ((r : ℝ)/(2^16-1) + u) ↔
      ∀ v < 2^L, cyclicCount 2 16 L r v * 2^L = 16 := by
  have hlim := HigherOrderTower.wordFreq_tower_limit (b := 2) (k := 16)
    (by decide) (by decide) hL hr hr' hu
  simp only [Nat.cast_ofNat] at hlim
  have he (v : ℕ) : (cyclicCount 2 16 L r v : ℝ)/16 = 1/(2:ℝ)^L ↔
      cyclicCount 2 16 L r v * 2^L = 16 := by
    rw [div_eq_div_iff (by norm_num) (by positivity)]
    norm_cast
  exact ⟨fun h v hv => (he v).mp (tendsto_nhds_unique (hlim v) (h v hv)),
    fun h v hv => by
      simp only [Nat.cast_ofNat]
      rw [← (he v).mpr (h v hv)]
      exact hlim v⟩

set_option maxRecDepth 4096 in
/-- The irrational `X` and its multiple `5 * X` have exact binary orders two
and three, respectively, by cyclic counts and the zero-orbit subgroup.
The final inequalities bound `1499 + 1` and `5 * (1499 + 1)` by `2^16`. -/
theorem binary_multiplier_five_witness :
    let u := sparseQuadPerturb (2^16)
    let X : ℝ := 1499/(2^16-1) + u
    Irrational X ∧ OrderNormal 2 2 X ∧ ¬ OrderNormal 2 3 X ∧
      OrderNormal 2 3 (5*X) ∧ ¬ OrderNormal 2 4 (5*X) ∧
      1499+1 < (2:ℕ)^16 ∧ 5*(1499+1) < (2:ℕ)^16 := by
  let u := sparseQuadPerturb (2^16)
  have hu : u ∈ zeroOrbitSubgroup 2 := by
    rw [← zeroOrbitSubgroup_pow_eq (k := 16) (by decide) (by decide)]
    exact HigherOrderTower.sparseQuadPerturb_mem_zeroOrbit (by decide)
  have h5u : 5*u ∈ zeroOrbitSubgroup 2 := by
    simpa [nsmul_eq_mul] using (zeroOrbitSubgroup 2).nsmul_mem hu 5
  dsimp only
  change Irrational ((1499:ℝ)/(2^16-1)+u) ∧ _
  refine ⟨?_, ?_, ?_, ?_, ?_, by decide, by decide⟩
  · have hir : Irrational u := HigherOrderTower.sparseQuadPerturb_irrational (by decide)
    have he : ((1499:ℝ)/(2^16-1)) = ((1499/65535 : ℚ) : ℝ) := by norm_num
    rw [he]
    exact hir.ratCast_add _
  · apply (multiplier_template_order (r := 1499) (by decide) (by decide) (by decide) hu).mpr
    have h : ∀ v : Fin 4, cyclicCount 2 16 2 1499 v.val * 2^2 = 16 := by decide
    exact fun v hv => h ⟨v,hv⟩
  · intro h
    have hh := (multiplier_template_order (r := 1499) (by decide) (by decide) (by decide) hu).mp h
    exact (by decide : cyclicCount 2 16 3 1499 0 * 2^3 ≠ 16) (hh 0 (by decide))
  · have he : 5 * ((1499:ℝ)/(2^16-1)+u) = (7495:ℝ)/(2^16-1)+5*u := by ring
    change OrderNormal 2 3 (5 * ((1499:ℝ)/(2^16-1)+u))
    rw [he]
    apply (multiplier_template_order (r := 7495) (by decide) (by decide) (by decide) h5u).mpr
    have h : ∀ v : Fin 8, cyclicCount 2 16 3 7495 v.val * 2^3 = 16 := by decide
    exact fun v hv => h ⟨v,hv⟩
  · have he : 5 * ((1499:ℝ)/(2^16-1)+u) = (7495:ℝ)/(2^16-1)+5*u := by ring
    change ¬ OrderNormal 2 4 (5 * ((1499:ℝ)/(2^16-1)+u))
    rw [he]
    intro h
    have hh := (multiplier_template_order (r := 7495) (by decide) (by decide) (by decide) h5u).mp h
    exact (by decide : cyclicCount 2 16 4 7495 0 * 2^4 ≠ 16) (hh 0 (by decide))

end OrderExtension

section Stoneham

/-- The denominator of the kth Stoneham term, with arbitrary exponential clock. -/
def stonehamDen (b c s g k : ℕ) : ℕ := c^k * b^(s*g^k)

/-- Exact prefix recurrence for any divisibility chain of denominators. -/
theorem reciprocal_prefix_step {d : ℕ → ℕ} (k A r : ℕ)
    (hd : 0 < d k) (hr : 0 < r) (hstep : d (k+1) = r*d k)
    (hprefix : ∑ j ∈ range k, 1 / (d (j+1) : ℝ) = (A : ℝ)/d k) :
    ∑ j ∈ range (k+1), 1 / (d (j+1) : ℝ) = ((1+r*A : ℕ) : ℝ)/d (k+1) := by
  rw [sum_range_succ, hprefix, hstep]
  push_cast
  field_simp
  ring

/-- For an exponential clock of base `g + 1`, the next Stoneham denominator
is the current one multiplied by `c * b^(s*g*(g+1)^k)`. -/
theorem stoneham_den_step (b c s g k : ℕ) :
    stonehamDen b c s (g+1) (k+1) =
      (c * b^(s*g*(g+1)^k)) * stonehamDen b c s (g+1) k := by
  unfold stonehamDen
  rw [pow_succ c, pow_succ (g+1)]
  rw [show s*((g+1)^k*(g+1)) = s*g*(g+1)^k+s*(g+1)^k by ring, pow_add]
  ring

/-- The ordinary reduction formula after multiplying a reduced rational
prefix by a radix power. -/
theorem cross_radix_clearance {A d B n : ℕ} (hd : 0 < d) (hA : A.Coprime d) :
    (((B : ℚ)^n * A / d)).den = d / Nat.gcd d (B^n) := by
  rw [← Nat.cast_pow, ← Nat.cast_mul, ← Int.cast_natCast (B^n*A) (R := ℚ),
    ← Int.cast_natCast d (R := ℚ)]
  rw [← Rat.divInt_eq_div]
  rw [Rat.divInt_ofNat, Rat.den_mkRat, ite_eq_right hd.ne', Int.natAbs_natCast]
  congr 1
  exact hA.gcd_mul_right_cancel_right _

/-- Every radix admits the same numerator, tail, and word carry split. -/
theorem cross_radix_word_carry (B m n A d : ℕ) (hB : 0 < B) (hd : 0 < d) (x T : ℝ)
    (h : (B : ℝ)^n*x = (A : ℝ)/d + T) :
    (wordAt B m x n : ℤ) =
      (((B^m*A / d : ℕ) : ℤ) +
        ⌊((B^m*A % d : ℕ) : ℝ)/d + (B:ℝ)^m*T⌋) % (B:ℤ)^m := by
  obtain ⟨p,hlo,hhi,hw⟩ := guarded_word_interval B m hB x ((A:ℝ)/d) T T T le_rfl le_rfl n
    (by rw [shift, h])
  have he := le_antisymm hhi hlo
  rw [hw, he]
  have hdiv := Nat.mod_add_div (B^m*A) d
  have hd' : (d:ℝ) ≠ 0 := by positivity
  have hcast : (B:ℝ)^m * ((A:ℝ)/d + T) =
      (((B^m*A % d : ℕ) : ℝ)/d + (B:ℝ)^m*T) + (((B^m*A/d : ℕ) : ℤ) : ℝ) := by
    rw [Int.cast_natCast]
    have hh := congrArg (fun k : ℕ => (k:ℝ)) hdiv
    push_cast at hh
    field_simp [hd']
    linarith
  rw [hcast, Int.floor_add_intCast, add_comm]

/-- Ternary shift identity for a head of the Stoneham form with parameters
`(b, c, s, g) = (2, 3, 1, 3)`. When `n ≥ k`, the factor `3^k` cancels
from the head denominator and the fractional part includes the scaled tail. -/
theorem stoneham_23_ternary_split (x : ℝ) (k n A : ℕ) (hkn : k ≤ n)
    (P : ℝ) (hP : P = (A:ℝ)/((3:ℝ)^k * 2^(3^k : ℕ))) :
    shift 3 x n = Int.fract
      (((3^(n-k)*A % 2^(3^k) : ℕ) : ℝ) / 2^(3^k : ℕ) + 3^n*(x-P)) := by
  let q : ℕ := 2^(3^k)
  let u : ℕ := 3^(n-k)*A
  have hhead : (3:ℝ)^n*P = (u:ℝ)/q := by
    have hn : (3:ℝ)^n = 3^(n-k)*3^k := by rw [← pow_add, Nat.sub_add_cancel hkn]
    rw [hP, hn]
    dsimp [u, q]
    push_cast
    field_simp
  have hs : (3:ℝ)^n*x = (u:ℝ)/q + 3^n*(x-P) := by linarith [mul_sub ((3:ℝ)^n) x P]
  have hc : (u:ℝ)/q = ((u%q : ℕ):ℝ)/q + (((u/q : ℕ):ℤ):ℝ) := by
    have hdiv := congrArg (fun k : ℕ => (k:ℝ)) (Nat.mod_add_div u q)
    rw [Int.cast_natCast]
    push_cast at hdiv
    field_simp [show (q:ℝ) ≠ 0 by dsimp [q]; positivity]
    linarith
  rw [show (2:ℝ)^(3^k : ℕ) = (q:ℝ) by simp [q]]
  change Int.fract ((3:ℝ)^n*x) = Int.fract (((u%q : ℕ):ℝ)/q + 3^n*(x-P))
  rw [hs, hc, add_right_comm, Int.fract_add_intCast]

/-- A decreasing ratio bound gives an upper enclosure for every shifted
tail, without any divisibility assumption on the observation radix. -/
theorem geometric_tail_window (t : ℕ → ℝ) (η scale : ℝ)
    (hη : η ∈ Set.Ico (0:ℝ) 1) (hs : 0 ≤ scale)
    (ht : ∀ j, 0 ≤ t j) (hr : ∀ j, t (j+1) ≤ η*t j) :
    scale*t 0 ≤ scale*(∑' j, t j) ∧
      scale*(∑' j, t j) ≤ scale*t 0/(1-η) := by
  have hg := (summable_geometric_of_lt_one hη.1 hη.2).mul_left (t 0)
  have hb (j : ℕ) : t j ≤ t 0 * η^j := by
    induction j with
    | zero => simp
    | succ j ih =>
      calc
        t (j+1) ≤ η * t j := hr j
        _ ≤ η * (t 0 * η^j) := mul_le_mul_of_nonneg_left ih hη.1
        _ = _ := by rw [pow_succ]; ring
  have ht' := Summable.of_nonneg_of_le ht hb hg
  refine ⟨mul_le_mul_of_nonneg_left (ht'.le_tsum 0 (fun j _ => ht j)) hs, ?_⟩
  have hsum := ht'.tsum_le_tsum hb hg
  rw [tsum_mul_left, tsum_geometric_of_lt_one hη.1 hη.2] at hsum
  simpa only [div_eq_mul_inv, mul_assoc] using mul_le_mul_of_nonneg_left hsum hs

end Stoneham

section Factorial

/-- The exact correction in the reciprocal factorial denominator. -/
theorem factorial_reciprocal_correction {q : ℝ} (hq : 2 ≤ q) :
    0 < 1/(q-1)-1/q ∧ 1/(q-1)-1/q ≤ 2/q^2 := by
  have ha : 0 < q-1 := by linarith
  have hb : 0 < q := by linarith
  rw [show 1/(q-1)-1/q = 1/(q*(q-1)) by field_simp; ring]
  refine ⟨by positivity, ?_⟩
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  nlinarith

/-- Mixed-radix carry recurrence for a forced prefix with integral and
fractional entering parts. -/
theorem mixed_radix_carry (B : ℕ) (P P' T T' g : ℝ) (a : ℤ)
    (hstep : P' = (B:ℝ)*P + a + g) :
    ⌊P'+T'⌋ - (B:ℤ)*⌊P+T⌋ =
      a + ⌊(B:ℝ)*Int.fract P + g⌋ + ⌊Int.fract P' + T'⌋ -
        (B:ℤ)*⌊Int.fract P + T⌋ := by
  have he : P' = ((B:ℝ)*Int.fract P + g) + (((B:ℤ)*⌊P⌋+a : ℤ):ℝ) := by
    rw [hstep, Int.fract]
    push_cast
    ring
  have hf : ⌊P'⌋ = ⌊(B:ℝ)*Int.fract P + g⌋ + ((B:ℤ)*⌊P⌋+a) := by
    rw [he, Int.floor_add_intCast]
  rw [floor_with_tail, floor_with_tail P T, hf]
  ring

/-- The head of the Erdős #68 series, scaled by its current factorial. -/
noncomputable def factorialHead (N : ℕ) : ℝ :=
  (N.factorial : ℝ) * ∑ j ∈ range (N-1), 1 / (((j+2).factorial : ℝ)-1)

/-- The next scaled factorial head is `N + 1` times the current head plus
the integral and fractional parts of the entering scaled term. -/
theorem factorial_head_step (N : ℕ) (hN : 2 ≤ N) :
    factorialHead (N+1) = (N+1:ℕ)*factorialHead N + 1 +
      1 / (((N+1).factorial : ℝ)-1) := by
  have hi : N+1-1 = (N-1)+1 := by omega
  have hj : N-1+2 = N+1 := by omega
  have hp : 2 ≤ (N+1).factorial := by
    simpa using Nat.factorial_le (show 2 ≤ N+1 by omega)
  have hq : 0 < ((N+1).factorial : ℝ)-1 := by
    have : (2:ℝ) ≤ (N+1).factorial := by exact_mod_cast hp
    linarith
  unfold factorialHead
  rw [hi, sum_range_succ, hj, mul_add]
  rw [show ((N+1).factorial : ℝ) * (1 / (((N+1).factorial : ℝ)-1)) =
    1 + 1 / (((N+1).factorial : ℝ)-1) by field_simp; ring]
  rw [Nat.factorial_succ]
  push_cast
  ring

/-- The factorial mixed-radix digit of any real `x` splits into a term from
the scaled heads and carry corrections from the remainders. For the Erdős #68
series, those remainders are its scaled tails. -/
theorem factorial_digit_carry (x : ℝ) (N : ℕ) (hN : 2 ≤ N) :
    let P := factorialHead N
    let Q := factorialHead (N+1)
    let C := ⌊Int.fract P + ((N.factorial : ℝ)*x-P)⌋
    let C' := ⌊Int.fract Q + (((N+1).factorial : ℝ)*x-Q)⌋
    ⌊((N+1).factorial : ℝ)*x⌋ - (N+1:ℕ)*⌊(N.factorial : ℝ)*x⌋ =
      1 + ⌊(N+1:ℕ)*Int.fract P + 1/(((N+1).factorial : ℝ)-1)⌋ + C' - (N+1:ℕ)*C := by
  dsimp
  have h := mixed_radix_carry (N+1) (factorialHead N) (factorialHead (N+1))
    ((N.factorial : ℝ)*x - factorialHead N)
    (((N+1).factorial : ℝ)*x - factorialHead (N+1))
    (1/(((N+1).factorial : ℝ)-1)) 1 (by simpa using factorial_head_step N hN)
  have h₁ : factorialHead N + ((N.factorial : ℝ)*x - factorialHead N) = (N.factorial : ℝ)*x := by ring
  have h₂ : factorialHead (N+1) + (((N+1).factorial : ℝ)*x - factorialHead (N+1)) =
      ((N+1).factorial : ℝ)*x := by ring
  rw [h₁, h₂] at h
  exact h

/-- Carry decisions from a one-sided factorial-tail enclosure. -/
theorem factorial_carry_corridor (a E T err : ℝ) (ha : a ∈ Set.Ico (0:ℝ) 1)
    (hT : T ∈ Set.Ico (0:ℝ) 1) (hlo : E ≤ T) (hhi : T ≤ E+err) :
    (1 ≤ a+E → ⌊a+T⌋ = 1) ∧ (a+E+err < 1 → ⌊a+T⌋ = 0) := by
  refine ⟨fun h => Int.floor_eq_iff.mpr ⟨?_,?_⟩,
    fun h => Int.floor_eq_zero_iff.mpr ⟨?_,?_⟩⟩
  · norm_num
    linarith
  · norm_num
    linarith [ha.2, hT.2]
  · linarith [ha.1, hT.1]
  · linarith

end Factorial

section LambertChains

open ArithmeticBalance (chainNumerator chainDivisorCount)

/-- The Lambert constant attached to a chain indexed from zero. -/
noncomputable def chainLambert (b : ℕ) (a : ℕ → ℕ) : ℝ :=
  ∑' j, 1 / ((b:ℝ)^(a j)-1)

private theorem chain_double (a : ℕ → ℕ) (ha : StrictMono a)
    (hd : ∀ j, a j ∣ a (j+1)) (k : ℕ) : 2*a k ≤ a (k+1) := by
  obtain ⟨m,hm⟩ := hd k
  have hh := ha (Nat.lt_succ_self k)
  have h₂ : 2 ≤ m := by
    by_contra! h
    interval_cases m <;> simp_all
  rw [hm, mul_comm 2]
  exact Nat.mul_le_mul_left _ h₂

private theorem chain_growth (a : ℕ → ℕ) (ha : StrictMono a)
    (hd : ∀ j, a j ∣ a (j+1)) (k i : ℕ) : a k * 2^i ≤ a (k+i) := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [pow_succ, ← mul_assoc, Nat.add_succ]
    exact (Nat.mul_le_mul_right 2 ih).trans (by simpa [mul_comm 2] using chain_double a ha hd (k+i))

private theorem chain_dvd {a : ℕ → ℕ} (hd : ∀ j, a j ∣ a (j+1)) {i k : ℕ} (h : i ≤ k) :
    a i ∣ a k := by
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le h
  induction d with
  | zero => simp
  | succ d ih => exact (ih (Nat.le_add_right _ _)).trans (hd (i+d))

private theorem chain_tail_le (b : ℕ) (hb : 2 ≤ b) (a : ℕ → ℕ)
    (ha : StrictMono a) (h0 : 2 ≤ a 0) (hd : ∀ j, a j ∣ a (j+1)) (k : ℕ) :
    let B := (b:ℝ)^(a k)
    Summable (fun i : ℕ => 1/((b:ℝ)^(a (i+k))-1)) ∧
      (∑' i : ℕ, 1/((b:ℝ)^(a (i+k))-1)) ≤ B/(B-1)^2 := by
  let B : ℝ := (b:ℝ)^(a k)
  have hB : 1 < B := one_lt_pow₀ (by exact_mod_cast (show 1 < b by omega))
    (by have := ha.monotone (Nat.zero_le k); omega)
  have he : ∀ i : ℕ, 1/((b:ℝ)^(a (i+k))-1) ≤ 1/(B-1)*(B⁻¹)^i := by
    intro i
    have hpow : a k*(i+1) ≤ a (i+k) := by
      have h₂ : i+1 ≤ (2:ℕ)^i := Nat.lt_pow_self (by decide : 1 < 2)
      exact (Nat.mul_le_mul_left _ h₂).trans (by simpa [Nat.add_comm] using chain_growth a ha hd k i)
    have hu : B^(i+1) ≤ (b:ℝ)^(a (i+k)) := by
      rw [show B^(i+1) = (b:ℝ)^(a k*(i+1)) by rw [pow_mul]]
      exact pow_le_pow_right₀ (by exact_mod_cast (show 1 ≤ b by omega)) hpow
    have hbpow : 1 ≤ B^i := one_le_pow₀ hB.le
    rw [inv_pow, ← div_eq_mul_inv, div_div]
    apply div_le_div_of_nonneg_left zero_le_one (mul_pos (by linarith) (by positivity))
    rw [pow_succ] at hu
    nlinarith
  have hpos (i : ℕ) : 0 < (b:ℝ)^(a (i+k))-1 :=
    sub_pos.mpr (one_lt_pow₀ (by exact_mod_cast (show 1 < b by omega))
      (by have := ha.monotone (Nat.zero_le (i+k)); omega))
  have hgeom := summable_geometric_of_lt_one (inv_nonneg.mpr (by linarith : 0 ≤ B))
    (inv_lt_one_of_one_lt₀ hB)
  have hmajor := hgeom.mul_left (1/(B-1))
  have hsum := Summable.of_nonneg_of_le (fun i => by positivity [hpos i]) he hmajor
  refine ⟨hsum, (hsum.tsum_le_tsum he hmajor).trans_eq ?_⟩
  rw [tsum_mul_left, tsum_geometric_of_lt_one (by positivity) (inv_lt_one_of_one_lt₀ hB)]
  have hBn : B ≠ 0 := by positivity
  have hB₁ : B-1 ≠ 0 := by linarith
  have hinv : 1-B⁻¹ ≠ 0 := by linarith [inv_lt_one_of_one_lt₀ hB]
  change (1/(B-1))*(1-B⁻¹)⁻¹ = B/(B-1)^2
  field_simp

/-- Every reflected integer is the actual greedy prefix of the real
Lambert series. The tail enclosure supplies the strict floor cell. -/
theorem lambert_chain_greedy_prefix (b : ℕ) (hb : 2 ≤ b) (a : ℕ → ℕ)
    (ha : StrictMono a) (h0 : 2 ≤ a 0) (hd : ∀ j, a j ∣ a (j+1)) (k : ℕ) :
    ⌊(b:ℝ)^(a k)*chainLambert b a⌋ = (chainNumerator b a k : ℤ) := by
  let t : ℕ → ℝ := fun j => 1/((b:ℝ)^(a j)-1)
  let B := (b:ℝ)^(a k)
  let P := ∑ j ∈ range k, t j
  let T := ∑' i : ℕ, t (i+k)
  have hb' : (1:ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have htpos (j : ℕ) : 0 ≤ t j := by
    have haj : a j ≠ 0 := by have := ha.monotone (Nat.zero_le j); omega
    exact one_div_nonneg.mpr (sub_nonneg.mpr (one_lt_pow₀ hb' haj).le)
  have hB : 4 ≤ B := by
    have hk : 2 ≤ a k := h0.trans (ha.monotone (Nat.zero_le k))
    have hb₂ : (2:ℝ) ≤ b := by exact_mod_cast hb
    calc 4 = (2:ℝ)^2 := by norm_num
         _ ≤ (b:ℝ)^2 := by gcongr
         _ ≤ B := pow_le_pow_right₀ hb'.le hk
  have hBpos : 0 < B-1 := by linarith
  have h0t := chain_tail_le b hb a ha h0 hd 0
  have hkt := chain_tail_le b hb a ha h0 hd k
  have hsum : Summable t := by simpa only [Nat.add_zero] using h0t.1
  have hsplit : chainLambert b a = P+T := (hsum.sum_add_tsum_nat_add k).symm
  have hTlo : 1/(B-1) ≤ T := by
    convert hkt.1.le_tsum 0 (fun i _ => htpos (i+k)) using 1
    simp [B]
  have hThi : T ≤ B/(B-1)^2 := hkt.2
  have hcl := ArithmeticBalance.lambert_chain_cleared_prefix hb a k
    (fun j _ => lt_of_lt_of_le (by decide : 0 < 2) (h0.trans (ha.monotone (Nat.zero_le j))))
    (fun _ hj => chain_dvd hd hj.le)
  have hcl' : (chainNumerator b a k : ℝ) = 1 + (B-1)*P := by
    have h := congrArg (fun q : ℚ => (q:ℝ)) hcl
    simpa only [Rat.cast_natCast, Rat.cast_one, Rat.cast_add, Rat.cast_sub, Rat.cast_mul,
      Rat.cast_pow, Rat.cast_sum, Rat.cast_div] using h
  have hPlo : 0 ≤ P := sum_nonneg fun j _ => htpos j
  have hl : 1 ≤ P+B*T := by
    have h := mul_le_mul_of_nonneg_left hTlo (show 0 ≤ B by linarith)
    have hquot : 1 ≤ B * (1/(B-1)) := by
      rw [mul_one_div, le_div_iff₀ hBpos]
      linarith
    linarith
  have hupper : P+B*T < 2 := by
    have hcoeff {U : ℝ} (hU : 1 < U) (hUB : U ≤ B) :
        B/(B-1) ≤ U/(U-1) := by
      apply (div_le_div_iff₀ hBpos (by linarith)).mpr
      nlinarith
    have hT := mul_le_mul_of_nonneg_left hThi (show 0 ≤ B by linarith)
    have hsq : B*(B/(B-1)^2) = (B/(B-1))^2 := by rw [div_pow]; ring
    rw [hsq] at hT
    rcases Nat.eq_zero_or_pos k with rfl | hk
    · have hP : P = 0 := by simp [P]
      have hq := hcoeff (U := 4) (by norm_num) hB
      have hq₀ : 0 ≤ B/(B-1) := by positivity
      have hsq' : (B/(B-1))^2 ≤ (4/(4-1):ℝ)^2 := by gcongr
      norm_num at hsq'
      linarith
    · have hPk : P ≤ 4/9 := by
        have hfull : P ≤ ∑' j, t j := hsum.sum_le_tsum _ (fun j _ => htpos j)
        have hT₀ : (∑' j, t j) ≤ (b:ℝ)^(a 0)/((b:ℝ)^(a 0)-1)^2 := by
          simpa only [Nat.add_zero] using h0t.2
        have h4 : (4:ℝ) ≤ (b:ℝ)^(a 0) := by
          calc (4:ℝ) = 2^2 := by norm_num
               _ ≤ (b:ℝ)^2 := by gcongr; exact_mod_cast hb
               _ ≤ (b:ℝ)^(a 0) := pow_le_pow_right₀ hb'.le h0
        let U := (b:ℝ)^(a 0)
        have hUp : 0 < U-1 := by change 0 < (b:ℝ)^(a 0)-1; linarith
        change (4:ℝ) ≤ U at h4
        have h : U/(U-1)^2 ≤ 4/9 := by
          apply (div_le_div_iff₀ (by positivity) (by norm_num)).mpr
          nlinarith [sq_nonneg (U-4)]
        linarith
      have h16 : 16 ≤ B := by
        have ha4 : 4 ≤ a k :=
          (show 4 ≤ 2*a 0 by omega).trans ((chain_double a ha hd 0).trans (ha.monotone hk))
        calc (16:ℝ) = 2^4 := by norm_num
             _ ≤ (b:ℝ)^4 := by gcongr; exact_mod_cast hb
             _ ≤ B := pow_le_pow_right₀ hb'.le ha4
      have hq := hcoeff (U := 16) (by norm_num) h16
      have hq₀ : 0 ≤ B/(B-1) := by positivity
      have hsq' : (B/(B-1))^2 ≤ (16/(16-1):ℝ)^2 := by gcongr
      norm_num at hsq'
      linarith
  apply Int.floor_eq_iff.mpr
  rw [Int.cast_natCast, hcl', hsplit]
  change _ ≤ B*(P+T) ∧ B*(P+T) < _
  constructor <;> linarith [mul_add B P T, sub_mul B 1 P]

/-- The full reflected prefix identity, with the uncarried divisor
counts in increasing powers of the radix. -/
theorem lambert_chain_zero_carry_reflection (b : ℕ) (hb : 2 ≤ b) (a : ℕ → ℕ)
    (ha : StrictMono a) (h0 : 2 ≤ a 0) (hd : ∀ j, a j ∣ a (j+1)) (k : ℕ) :
    ⌊(b:ℝ)^(a k)*chainLambert b a⌋ =
      ((k+1 + ∑ i ∈ Ico 1 (a k), chainDivisorCount a i*b^i : ℕ) : ℤ) := by
  rw [lambert_chain_greedy_prefix b hb a ha h0 hd k,
    ArithmeticBalance.lambert_chain_reflection b a k ha (by omega)]

/-- The next packed word is the old word repeated m times and incremented once. -/
theorem lambert_chain_digit_recursion (b : ℕ) (hb : 2 ≤ b) (a : ℕ → ℕ)
    (ha : StrictMono a) (h0 : 2 ≤ a 0) (hd : ∀ j, a j ∣ a (j+1)) (k m : ℕ)
    (hm : a (k+1) = a k*m) :
    chainNumerator b a (k+1) = (∑ j ∈ range m, (b^(a k))^j)*chainNumerator b a k+1 := by
  have hpos (j : ℕ) (_ : j < k+1) : 0 < a j :=
    (by decide : 0 < 2).trans_le (h0.trans (ha.monotone (Nat.zero_le j)))
  have h₁ := ArithmeticBalance.lambert_chain_cleared_prefix hb a k
    (fun j hj => hpos j (by omega)) (fun _ h => chain_dvd hd h.le)
  have h₂ := ArithmeticBalance.lambert_chain_cleared_prefix hb a (k+1) hpos
    (fun _ h => chain_dvd hd h.le)
  have hB : 0 < (b:ℚ)^(a k)-1 := sub_pos.mpr (one_lt_pow₀
    (by exact_mod_cast (show 1 < b by omega)) (hpos k (by omega)).ne')
  have hg := geom_sum_mul (x := (b:ℚ)^(a k)) (n := m)
  have hgc : (∑ j ∈ range m, ((b:ℚ)^(a k))^j) =
      ((b:ℚ)^(a (k+1))-1)/((b:ℚ)^(a k)-1) := by
    rw [eq_div_iff hB.ne', hm, pow_mul]
    exact hg
  apply Nat.cast_injective (R := ℚ)
  push_cast
  rw [h₁, h₂, sum_range_succ, hgc]
  field_simp
  ring

end LambertChains

section PolynomialPhases

/-- The first three finite differences remove the lower-degree coefficients. -/
theorem quadratic_phase_difference (a b c x : ℝ) :
    let P := fun t : ℝ => a*t^2+b*t+c
    P x - 2*P (x+1) + P (x+2) = 2*a := by
  dsimp
  ring

/-- The third unit forward difference of a cubic is six times its cubic coefficient. -/
theorem cubic_phase_difference (a b c d x : ℝ) :
    let P := fun t : ℝ => a*t^3+b*t^2+c*t+d
    P (x+3) - 3*P (x+2) + 3*P (x+1) - P x = 6*a := by
  dsimp
  ring

/-- The primitive quadratic relation is invisible precisely in radix two. -/
theorem quadratic_relation_visible_iff (b : ℕ) (hb : 2 ≤ b) :
    (∀ i : Fin 3, ¬ b ∣ (![1,2,1] : Fin 3 → ℕ) i) ↔ b ≠ 2 := by
  constructor
  · intro h he
    subst b
    exact h 1 (by decide)
  · intro h i hi
    have hp : 0 < (![1,2,1] : Fin 3 → ℕ) i := by fin_cases i <;> decide
    have hm : (![1,2,1] : Fin 3 → ℕ) i ≤ 2 := by fin_cases i <;> decide
    have := Nat.le_of_dvd hp hi
    omega

/-- For radix at least two, the primitive cubic relation is visible precisely
when the radix differs from three, by divisibility of its coefficient magnitudes. -/
theorem cubic_relation_visible_iff (b : ℕ) (hb : 2 ≤ b) :
    (∀ i : Fin 4, ¬ b ∣ (![1,3,3,1] : Fin 4 → ℕ) i) ↔ b ≠ 3 := by
  constructor
  · intro h he
    subst b
    exact h 1 (by decide)
  · intro h i hi
    have hp : 0 < (![1,3,3,1] : Fin 4 → ℕ) i := by fin_cases i <;> decide
    have hm : (![1,3,3,1] : Fin 4 → ℕ) i ≤ 3 := by fin_cases i <;> decide
    have := Nat.le_of_dvd hp hi
    have he : b = 2 := by omega
    subst b
    fin_cases i <;> exact absurd hi (by decide)

/-- At width five the visible ternary cubic relations are integer
multiples of the relation supported on offsets 0, 1, 3, and 4.
The moment equations force `3 ∣ h₂`, so the second disjunct of `hv`
is impossible and visibility forces `h₂ = 0`. -/
theorem ternary_cubic_visible_relation (h₀ h₁ h₂ h₃ h₄ : ℤ)
    (m₀ : h₀+h₁+h₂+h₃+h₄ = 0)
    (m₁ : h₁+2*h₂+3*h₃+4*h₄ = 0)
    (m₂ : h₁+4*h₂+9*h₃+16*h₄ = 0)
    (hv : h₂ = 0 ∨ h₂ % 3 ≠ 0) :
    ∃ t : ℤ, h₀ = -t ∧ h₁ = 2*t ∧ h₂ = 0 ∧ h₃ = -2*t ∧ h₄ = t := by
  have he : h₂ = 3*(-h₃-2*h₄) := by omega
  have hm : h₂ % 3 = 0 := by omega
  have hz : h₂ = 0 := hv.resolve_right (not_not_intro hm)
  exact ⟨h₄, by omega, by omega, hz, by omega, rfl⟩

/-- Defines a piecewise quadratic by exact closed-form expressions. The companion
paper proof identifies it with the rescaled width-four binary quadratic slice
excess `4 * (P(0000) - 1/16)` after the digit relabeling
(`Lean-supported paper proof`). -/
noncomputable def quadraticFourExcess (τ : ℝ) : ℝ :=
  if τ ≤ 1/3 then 1/12-τ^2 else if τ ≤ 2/3 then 2*τ^2-2*τ+5/12
    else 1/12-(1-τ)^2

/-- Characterizes the roots of `quadraticFourExcess` over all reals. For phases
in `[0, 1)`, take only the roots in that interval. -/
theorem binary_quadratic_exceptional_phases {τ : ℝ} :
    quadraticFourExcess τ = 0 ↔ τ^2 = 1/12 ∨ (1-τ)^2 = 1/12 := by
  have hl : τ^2 = 1/12 → τ < 1/3 := by
    intro h
    by_contra! ha
    nlinarith [mul_nonneg (sub_nonneg.mpr ha) (show 0 ≤ τ+1/3 by linarith)]
  have hr : (1-τ)^2 = 1/12 → 2/3 < τ := by
    intro h
    by_contra! ha
    nlinarith [mul_nonneg (show 0 ≤ 2/3-τ by linarith)
      (show 0 ≤ 1-τ+1/3 by linarith)]
  unfold quadraticFourExcess
  split
  · rename_i h
    constructor
    · intro hz
      exact Or.inl (by linarith)
    · rintro (hz | hz)
      · linarith
      · linarith [hr hz]
  · rename_i hl'
    split
    · rename_i hr'
      have hneg : 2*τ^2-2*τ+5/12 < 0 := by
        nlinarith [mul_nonpos_of_nonneg_of_nonpos
          (show 0 ≤ τ-1/3 by linarith) (show τ-2/3 ≤ 0 by linarith)]
      refine ⟨fun hz => (ne_of_lt hneg hz).elim, ?_⟩
      rintro (h | h)
      · exact (hl' (hl h).le).elim
      · exact ((not_lt_of_ge hr') (hr h)).elim
    · rename_i hr'
      constructor
      · intro hz
        exact Or.inr (by linarith)
      · rintro (hz | hz)
        · linarith [hl hz]
        · linarith

/-- Verifies the exact closed-form inequality `3*τ^2 - 2*τ + 1/4 ≠ 0`
when `τ^2 = 1/12`. The companion paper proof identifies the polynomial
with the rescaled excess of the width-five marginal at the smaller exceptional
phase (`Lean-supported paper proof`). -/
theorem binary_quadratic_five_obstruction {τ : ℝ} (hτ : τ^2 = 1/12) :
    3*τ^2-2*τ+1/4 ≠ 0 := by
  intro h
  have ht : τ = 1/4 := by nlinarith
  norm_num [ht] at hτ

/-- Verifies that the exact expression `(67 - 162*δ + 108*δ^2)/1944`
differs from `1/3^5` when `δ^2 = 1/2`. The companion paper proof identifies
this expression with the ternary cubic chamber value at the algebraic witness
(`Lean-supported paper proof`). -/
theorem ternary_cubic_chamber_obstruction {δ : ℝ} (hδ : δ^2 = 1/2) :
    (67-162*δ+108*δ^2)/1944 ≠ 1/(3:ℝ)^5 := by
  intro h
  have he : δ = 113/162 := by nlinarith
  norm_num [he] at hδ

end PolynomialPhases

section MarkovCertificates

/-- A discounted affine cycle has an exact rational value. -/
theorem rational_cycle_value (v : ℝ) (C P : ℚ) (hP : P < 1)
    (h : v = (C:ℝ)+(P:ℝ)*v) : v = ((C/(1-P) : ℚ):ℝ) := by
  push_cast
  apply (eq_div_iff (sub_ne_zero.mpr (ne_of_gt (by exact_mod_cast hP : (P:ℝ) < 1)))).mpr
  linarith

private theorem affine_comparison {σ : Type*} [Fintype σ] (rank : σ → ℕ) (U V : σ → ℝ)
    (h : ∀ i, ∃ (j : σ) (p : ℝ), 0 ≤ p ∧ p ≤ 1 ∧
      (p < 1 ∨ rank j < rank i) ∧ U i-V i ≤ p*(U j-V j)) :
    ∀ i, U i ≤ V i := by
  classical
  intro i
  by_contra! hi
  have hn : (univ : Finset σ).Nonempty := ⟨i, mem_univ _⟩
  obtain ⟨s,_,hs⟩ := exists_max_image univ (fun j => U j-V j) hn
  let M := U s-V s
  have hM : 0 < M := (sub_pos.mpr hi).trans_le (hs i (mem_univ _))
  have hex : ∃ n : ℕ, ∃ j, rank j = n ∧ U j-V j = M := ⟨_, s, rfl, rfl⟩
  obtain ⟨k,hk,hkM⟩ := Nat.find_spec hex
  obtain ⟨j,p,hp₀,hp₁,hdrop,hle⟩ := h k
  rw [hkM] at hle
  have hbound : U j-V j ≤ M := hs j (mem_univ _)
  have hprod := mul_le_mul_of_nonneg_left hbound hp₀
  rcases hdrop with hp | hr
  · have hh := mul_lt_mul_of_pos_right hp hM
    linarith
  · have hsame : U j-V j = M := by
      by_contra! hn
      have hs' : U j-V j < M := lt_of_le_of_ne hbound hn
      have hpp : 0 < p := by
        by_contra! hpn
        have he : p = 0 := le_antisymm hpn hp₀
        rw [he, zero_mul] at hle
        linarith
      have hh := mul_lt_mul_of_pos_left hs' hpp
      have hh' := mul_le_mul_of_nonneg_right hp₁ hM.le
      linarith
    exact Nat.find_min hex (hk ▸ hr) ⟨j,rfl,hsame⟩

/-- Bellman replay for a finite graph of Markov states and slopes.
Unit-probability edges decrease rank, so an equality policy cannot
traverse a cycle made entirely of unit-probability edges. -/
theorem finite_markov_optimum_unique {σ E : Type*} [Fintype σ]
    (rank : σ → ℕ) (next : σ → E → σ) (c p : σ → E → ℝ)
    (hprob : ∀ i e, 0 ≤ p i e ∧ p i e ≤ 1 ∧ (p i e < 1 ∨ rank (next i e) < rank i))
    (U V : σ → ℝ)
    (hU : ∀ i, (∀ e, c i e + p i e*U (next i e) ≤ U i) ∧
      ∃ e, c i e + p i e*U (next i e) = U i)
    (hV : ∀ i, (∀ e, c i e + p i e*V (next i e) ≤ V i) ∧
      ∃ e, c i e + p i e*V (next i e) = V i) :
    U = V := by
  have comp (F G : σ → ℝ)
      (hF : ∀ i, ∃ e, c i e + p i e*F (next i e) = F i)
      (hG : ∀ i e, c i e + p i e*G (next i e) ≤ G i) : ∀ i, F i ≤ G i := by
    apply affine_comparison rank
    intro i
    obtain ⟨e,he⟩ := hF i
    obtain ⟨h₀,h₁,h₂⟩ := hprob i e
    refine ⟨next i e,p i e,h₀,h₁,h₂,?_⟩
    linarith [hG i e]
  funext i
  exact le_antisymm (comp U V (fun j => (hU j).2) (fun j => (hV j).1) i)
    (comp V U (fun j => (hV j).2) (fun j => (hU j).1) i)

/-- Rational certified minimum and maximum of F(x)-x give the exact
extreme discrepancy of the distribution function F. -/
theorem rational_discrepancy_from_extrema (F : ℝ → ℝ) (lo hi : ℚ)
    (hbound : ∀ x ∈ Set.Icc (0:ℝ) 1, (lo:ℝ) ≤ F x-x ∧ F x-x ≤ (hi:ℝ))
    (hlo : ∃ x ∈ Set.Icc (0:ℝ) 1, F x-x = (lo:ℝ))
    (hhi : ∃ x ∈ Set.Icc (0:ℝ) 1, F x-x = (hi:ℝ)) :
    IsGreatest {d : ℝ | ∃ u ∈ Set.Icc (0:ℝ) 1, ∃ v ∈ Set.Icc (0:ℝ) 1,
      u ≤ v ∧ d = |F v-F u-(v-u)|} ((hi-lo : ℚ):ℝ) := by
  obtain ⟨l,hl,hL⟩ := hlo
  obtain ⟨r,hr,hR⟩ := hhi
  have he : (lo:ℝ) ≤ hi := hL ▸ (hbound l hl).2
  constructor
  · rcases le_total l r with h | h
    · refine ⟨l,hl,r,hr,h,?_⟩
      push_cast
      rw [show F r-F l-(r-l) = (F r-r)-(F l-l) by ring, hR, hL, abs_of_nonneg (by linarith)]
    · refine ⟨r,hr,l,hl,h,?_⟩
      push_cast
      rw [show F l-F r-(l-r) = (F l-l)-(F r-r) by ring, hL, hR, abs_of_nonpos (by linarith)]
      ring
  · rintro _ ⟨u,hu,v,hv,_,rfl⟩
    push_cast
    exact abs_le.mpr ⟨by linarith [(hbound v hv).1, (hbound u hu).2],
      by linarith [(hbound v hv).2, (hbound u hu).1]⟩

end MarkovCertificates

section FactorialTail

/-- The error between the two factorial tails is bounded by a
geometric series with squared ratio. Both tails start at N+1. -/
theorem factorial_tail_budget (N : ℕ) (hN : 2 ≤ N) :
    let q := (N.factorial : ℝ)
    let E := ∑' j : ℕ, q / ((N+j+1).factorial : ℝ)
    let T := ∑' j : ℕ, q / (((N+j+1).factorial : ℝ)-1)
    0 < E ∧ E < T ∧ T < 1 ∧ T-E ≤ 2/(q*((N+1:ℕ)^2-1)) := by
  let q := (N.factorial : ℝ)
  let A : ℝ := (N+1:ℕ)
  let f := fun j : ℕ => ((N+j+1).factorial : ℝ)
  let e := fun j => q/f j
  let g := fun j => q * (1/(f j-1)-1/f j)
  have hqr : (2:ℝ) ≤ q := by
    dsimp only [q]
    exact_mod_cast (show 2 ≤ N.factorial from Nat.factorial_le hN)
  have hAr : (3:ℝ) ≤ A := by
    dsimp only [A]
    exact_mod_cast (show 3 ≤ N+1 by omega)
  have hf (j : ℕ) : 2 ≤ f j := by
    dsimp only [f]
    have h := Nat.factorial_le (show 2 ≤ N+j+1 by omega)
    exact_mod_cast (show 2 ≤ (N+j+1).factorial from h)
  have hqpos : 0 < q := by linarith
  have hApos : 0 < A := by linarith
  have hAB : A⁻¹ < 1 := inv_lt_one_of_one_lt₀ (by linarith)
  have hAc : 0 ≤ A⁻¹ := by positivity
  have hratio (j : ℕ) : q*A^(j+1) ≤ f j := by
    dsimp only [q,A,f]
    exact_mod_cast (show N.factorial*(N+1)^(j+1) ≤ (N+j+1).factorial by
      rw [Nat.add_assoc]
      exact Nat.factorial_mul_pow_le_factorial)
  have he (j : ℕ) : e j ≤ A⁻¹*(A⁻¹)^j := by
    calc
      e j ≤ q/(q*A^(j+1)) := div_le_div_of_nonneg_left hqpos.le (by positivity) (hratio j)
      _ = _ := by rw [pow_succ', div_mul_eq_div_div, div_self hqpos.ne', one_div, mul_inv, inv_pow]
  have hg (j : ℕ) : g j ≤ (2/q*A⁻¹^2)*(A⁻¹^2)^j := by
    have hf' : 0 < f j := by linarith [hf j]
    calc
      g j ≤ q*(2/(f j)^2) :=
        mul_le_mul_of_nonneg_left (factorial_reciprocal_correction (hf j)).2 hqpos.le
      _ ≤ q*(2/(q*A^(j+1))^2) := by gcongr; exact hratio j
      _ = _ := by
        rw [mul_assoc, ← pow_succ' (A⁻¹^2), ← pow_mul, inv_pow, Nat.mul_comm 2, pow_mul, mul_pow]
        field_simp
  have hAsq : A⁻¹^2 < 1 := pow_lt_one₀ hAc hAB (by decide)
  have hgeom₁ := (summable_geometric_of_lt_one hAc hAB).mul_left A⁻¹
  have hgeom₂ := (summable_geometric_of_lt_one (by positivity : 0 ≤ A⁻¹^2) hAsq).mul_left (2/q*A⁻¹^2)
  have he₀ (j : ℕ) : 0 < e j := div_pos hqpos (by linarith [hf j])
  have hg₀ (j : ℕ) : 0 < g j := mul_pos hqpos (factorial_reciprocal_correction (hf j)).1
  have hse := Summable.of_nonneg_of_le (fun j => (he₀ j).le) he hgeom₁
  have hsg := Summable.of_nonneg_of_le (fun j => (hg₀ j).le) hg hgeom₂
  have heSum := hse.tsum_le_tsum he hgeom₁
  have hgSum := hsg.tsum_le_tsum hg hgeom₂
  rw [tsum_mul_left, tsum_geometric_of_lt_one hAc hAB] at heSum
  rw [show (∑' j : ℕ, (2/q*A⁻¹^2)*(A⁻¹^2)^j) =
    (2/q*A⁻¹^2)*(1-A⁻¹^2)⁻¹ by
      rw [tsum_mul_left, tsum_geometric_of_lt_one (by positivity) hAsq]] at hgSum
  have hE : A⁻¹*(1-A⁻¹)⁻¹ = 1/(A-1) := by
    have : 1-A⁻¹ ≠ 0 := by linarith
    have : A-1 ≠ 0 := by linarith
    field_simp
  have hG : (2/q*A⁻¹^2)*(1-A⁻¹^2)⁻¹ = 2/(q*(A^2-1)) := by
    have : 1-A⁻¹^2 ≠ 0 := by linarith
    have : A^2-1 ≠ 0 := by nlinarith
    field_simp
  rw [hE] at heSum
  rw [hG] at hgSum
  have hE₀ : 0 < ∑' j, e j := (he₀ 0).trans_le (hse.le_tsum 0 (fun j _ => (he₀ j).le))
  have hG₀ : 0 < ∑' j, g j := (hg₀ 0).trans_le (hsg.le_tsum 0 (fun j _ => (hg₀ j).le))
  have hsplit : (∑' j, q/(f j-1)) = (∑' j, e j) + ∑' j, g j := by
    rw [← hse.tsum_add hsg]
    apply tsum_congr
    intro j
    dsimp only [e,g]
    rw [mul_sub, mul_one_div, mul_one_div]
    ring
  have hhalf : 1/(A-1) ≤ 1/2 := by
    apply div_le_div_of_nonneg_left zero_le_one (by norm_num)
    linarith
  have heighth : 2/(q*(A^2-1)) ≤ 2/16 := by
    apply div_le_div_of_nonneg_left (by norm_num) (by norm_num)
    have h₈ : (8:ℝ) ≤ A^2-1 := by nlinarith
    calc (16:ℝ) = 2*8 := by norm_num
         _ ≤ q*(A^2-1) := by gcongr
  change 0 < (∑' j, e j) ∧ (∑' j, e j) < (∑' j, q/(f j-1)) ∧
    (∑' j, q/(f j-1)) < 1 ∧ (∑' j, q/(f j-1))-(∑' j, e j) ≤ 2/(q*(A^2-1))
  rw [hsplit]
  exact ⟨hE₀, by linarith, by linarith, by linarith⟩

end FactorialTail

section GuardTransfer

/-- Weighted counts transfer by summing the extrema over each enclosure.
Choosing an indicator weight gives the upper and lower word counts. -/
theorem guarded_word_weight_sum (b m : ℕ) (hb : 0 < b) (x : ℝ) (starts : Finset ℕ)
    (ρ E lo hi : ℕ → ℝ) (weight : ℤ → ℝ) (lower upper : ℕ → ℝ)
    (hphase : ∀ n ∈ starts, shift b x n = Int.fract (ρ n + E n))
    (hlo : ∀ n ∈ starts, lo n ≤ E n) (hhi : ∀ n ∈ starts, E n ≤ hi n)
    (hbounds : ∀ n ∈ starts, ∀ p : ℤ, ⌊(b:ℝ)^m*(ρ n+lo n)⌋ ≤ p →
      p ≤ ⌊(b:ℝ)^m*(ρ n+hi n)⌋ →
      lower n ≤ weight (p % (b:ℤ)^m) ∧ weight (p % (b:ℤ)^m) ≤ upper n) :
    (∑ n ∈ starts, lower n) ≤ ∑ n ∈ starts, weight (wordAt b m x n : ℤ) ∧
      (∑ n ∈ starts, weight (wordAt b m x n : ℤ)) ≤ ∑ n ∈ starts, upper n := by
  have hh (n : ℕ) (hn : n ∈ starts) :=
    guarded_word_interval b m hb x (ρ n) (E n) (lo n) (hi n) (hlo n hn) (hhi n hn) n (hphase n hn)
  have hpoint (n : ℕ) (hn : n ∈ starts) :
      lower n ≤ weight (wordAt b m x n : ℤ) ∧ weight (wordAt b m x n : ℤ) ≤ upper n := by
    obtain ⟨p,hp,hp',hw⟩ := hh n hn
    rw [hw]
    exact hbounds n hn p hp hp'
  exact ⟨sum_le_sum (fun n hn => (hpoint n hn).1), sum_le_sum (fun n hn => (hpoint n hn).2)⟩

open Classical in
/-- Count certified transitions from a single narrow enclosure. At most
one actual transition can be absent from the certified count. -/
theorem narrow_enclosure_transition_count {lo x hi : ℝ} (hl : lo ≤ x) (hr : x ≤ hi)
    (a N : ℕ) (hw : hi-lo < 1/(2:ℝ)^(a+N+1)) :
    let starts := Ico a (a+N)
    let cert := starts.filter fun j =>
      binaryTransitionIndex lo j = binaryTransitionIndex hi j ∧ binaryTransitionIndex lo j % 2 = 1
    let actual := starts.filter fun j => wordAt 2 2 x j = 1 ∨ wordAt 2 2 x j = 2
    cert.card ≤ actual.card ∧ actual.card ≤ cert.card+1 := by
  classical
  let S := Ico a (a+N)
  let C := S.filter fun j =>
    binaryTransitionIndex lo j = binaryTransitionIndex hi j ∧ binaryTransitionIndex lo j % 2 = 1
  let T := S.filter fun j => wordAt 2 2 x j = 1 ∨ wordAt 2 2 x j = 2
  let U := S.filter fun j => binaryTransitionIndex lo j ≠ binaryTransitionIndex hi j
  change C.card ≤ T.card ∧ T.card ≤ C.card + 1
  have hmono (j : ℕ) : Monotone (fun y => binaryTransitionIndex y j) := by
    intro p q hp
    change (⌊(2:ℝ)^(j+2)*p⌋+1)/2 ≤ (⌊(2:ℝ)^(j+2)*q⌋+1)/2
    have hh : ⌊(2:ℝ)^(j+2)*p⌋ ≤ ⌊(2:ℝ)^(j+2)*q⌋ := Int.floor_mono (by gcongr)
    omega
  have hagree (j : ℕ) (h : binaryTransitionIndex lo j = binaryTransitionIndex hi j) :
      binaryTransitionIndex x j = binaryTransitionIndex lo j :=
    le_antisymm ((hmono j hr).trans_eq h.symm) (hmono j hl)
  constructor
  · apply card_le_card
    intro j hj
    have ⟨hS,he,hodd⟩ := mem_filter.mp hj
    exact mem_filter.mpr ⟨hS, (binary_transition_iff_odd_index x j).mpr ((hagree j he).symm ▸ hodd)⟩
  · have hle : T ⊆ C ∪ U := by
      intro j hj
      have ⟨hS,hT⟩ := mem_filter.mp hj
      by_cases h : binaryTransitionIndex lo j = binaryTransitionIndex hi j
      · have hodd := (binary_transition_iff_odd_index x j).mp hT
        rw [hagree j h] at hodd
        exact mem_union_left _ (mem_filter.mpr ⟨hS,h,hodd⟩)
      · exact mem_union_right _ (mem_filter.mpr ⟨hS,h⟩)
    exact ((card_le_card hle).trans (card_union_le C U)).trans
      (Nat.add_le_add_left (narrow_enclosure_unique_transition (hl.trans hr) a N hw) _)

end GuardTransfer

section ExactLift

private theorem digit_mod_of_congruent {a b q : ℤ} (hq : 0 < q)
    (h : a ≡ b [ZMOD 3*q]) : (a/q)%3 = (b/q)%3 := by
  obtain ⟨r,hr⟩ := Int.modEq_iff_dvd.mp h
  have he : b = a + (3*r)*q := by linarith [show 3*q*r = (3*r)*q by ring]
  rw [he, Int.add_mul_ediv_right _ _ hq.ne', Int.add_emod]
  simp

/-- Among three exponents separated by the ternary lifting period, one
has next ternary digit two. This excludes the triple at depth k+2. -/
theorem erdos406_ternary_lag (n k : ℕ) :
    ∃ j : Fin 3, (((2:ℤ)^(n+j.val*(2*3^k)))/(3:ℤ)^(k+1)) % 3 = 2 := by
  let q : ℤ := 3^(k+1)
  let P : ℕ := 2*3^k
  let x : ℤ := 2^n
  have hq : 0 < q := by dsimp [q]; positivity
  have hmod : (2:ℤ)^P ≡ 1+q [ZMOD 3*q] := by
    have h := ternary_lift_multiplier k
    rw [show (3:ℤ)^(k+2) = 3*q by rw [pow_succ]; dsimp [q]; ring] at h
    exact h
  have hu : x % 3 ≠ 0 := by
    have h (i : ℕ) : (2:ℤ)^i % 3 = 1 ∨ (2:ℤ)^i % 3 = 2 := by
      induction i with
      | zero => exact Or.inl (by decide)
      | succ i ih =>
        rw [pow_succ, Int.mul_emod]
        rcases ih with h | h
        · exact Or.inr (by rw [h]; decide)
        · exact Or.inl (by rw [h]; decide)
    exact fun h₀ => by rcases h n with h₁ | h₁ <;> omega
  obtain ⟨j,hj⟩ := ternary_three_lifts_excluded x hq hu
  refine ⟨j, ?_⟩
  have hm : (2:ℤ)^(n+j.val*P) ≡ x + (j.val:ℤ)*q*x [ZMOD 3*q] := by
    fin_cases j
    · change (2:ℤ)^(n+0*P) ≡ x+(0:ℤ)*q*x [ZMOD 3*q]
      simp [x]
    · change (2:ℤ)^(n+1*P) ≡ x+(1:ℤ)*q*x [ZMOD 3*q]
      rw [one_mul, one_mul, pow_add, ← show (2:ℤ)^n = x from rfl,
        show x+q*x = x*(1+q) by ring]
      exact hmod.mul_left _
    · change (2:ℤ)^(n+2*P) ≡ x+(2:ℤ)*q*x [ZMOD 3*q]
      rw [pow_add, mul_comm 2 P, pow_mul]
      apply (hmod.pow 2 |>.mul_left x).trans
      apply Int.modEq_iff_dvd.mpr
      refine ⟨-x*3^k, ?_⟩
      dsimp only [q]
      rw [pow_succ (3:ℤ)]
      ring
  exact (digit_mod_of_congruent hq hm).trans hj

end ExactLift

section StonehamNumerators

/-- For the Stoneham parameters `(b, c, s, g) = (2, 3, 1, 3)`, the head
after `k > 0` terms has a numerator congruent to one modulo eight and modulo three. -/
theorem stoneham_23_prefix_numerator (k : ℕ) (hk : 0 < k) :
    ∃ A : ℕ, A % 8 = 1 ∧ A % 3 = 1 ∧
      (∑ j ∈ range k, 1/(stonehamDen 2 3 1 3 (j+1) : ℝ)) =
        (A:ℝ)/stonehamDen 2 3 1 3 k := by
  induction k with
  | zero => omega
  | succ k ih =>
    rcases Nat.eq_zero_or_pos k with rfl | h
    · exact ⟨1, by decide, by decide, by simp⟩
    · obtain ⟨A,h8,h3,hA⟩ := ih h
      let r : ℕ := 3*2^(2*3^k)
      have hd : 0 < stonehamDen 2 3 1 3 k := by unfold stonehamDen; positivity
      have hr : 0 < r := by dsimp [r]; positivity
      have hstep : stonehamDen 2 3 1 3 (k+1) = r*stonehamDen 2 3 1 3 k := by
        simpa [r] using stoneham_den_step 2 3 1 2 k
      have hdiv8 : 8 ∣ r := by
        have hpow : 3 ≤ 2*3^k := by
          have h₁ : 3 ≤ (3:ℕ)^k := by
            simpa using Nat.pow_le_pow_right (by decide : 0 < 3) (show 1 ≤ k by omega)
          omega
        exact dvd_mul_of_dvd_right (Nat.pow_dvd_pow 2 hpow) 3
      have hdiv3 : 3 ∣ r := by dsimp [r]; exact dvd_mul_right _ _
      refine ⟨1+r*A, ?_, ?_, reciprocal_prefix_step k A r hd hr hstep hA⟩
      · have he : (r*A)%8 = 0 := Nat.dvd_iff_mod_eq_zero.mp (dvd_mul_of_dvd_left hdiv8 _)
        rw [Nat.add_mod, he]
      · have he : (r*A)%3 = 0 := Nat.dvd_iff_mod_eq_zero.mp (dvd_mul_of_dvd_left hdiv3 _)
        rw [Nat.add_mod, he]

end StonehamNumerators

section OrderLimits

/-- Abstract limit interface for a sequence of real endpoint arrays. If the
row sums, column sums and cells with both endpoints nonzero tend to zero,
then all entries tend to zero. The largest digit is `b`, so the radix
is `b + 1`. The instantiation with `wordFreq` is unformalized here. -/
theorem endpoint_order_extension_limit (b : ℕ)
    (H : ℕ → Fin (b+1) → Fin (b+1) → ℝ)
    (hrow : ∀ a, Tendsto (fun n => ∑ c, H n a c) atTop (𝓝 0))
    (hcol : ∀ c, Tendsto (fun n => ∑ a, H n a c) atTop (𝓝 0))
    (hfree : ∀ i j : Fin b, Tendsto (fun n => H n i.succ j.succ) atTop (𝓝 0)) :
    ∀ a c, Tendsto (fun n => H n a c) atTop (𝓝 0) := by
  have hs (f : ℕ → Fin b → ℝ) (hf : ∀ i, Tendsto (fun n => f n i) atTop (𝓝 0)) :
      Tendsto (fun n => ∑ i, f n i) atTop (𝓝 0) := by
    simpa only [sum_const_zero] using tendsto_finsetSum univ (fun i _ => hf i)
  have htop (j : Fin b) : Tendsto (fun n => H n 0 j.succ) atTop (𝓝 0) := by
    have h := (hcol j.succ).sub (hs (fun n i => H n i.succ j.succ) (fun i => hfree i j))
    simpa only [Fin.sum_univ_succ, add_sub_cancel_right, sub_self] using h
  have hleft (i : Fin b) : Tendsto (fun n => H n i.succ 0) atTop (𝓝 0) := by
    have h := (hrow i.succ).sub (hs (fun n j => H n i.succ j.succ) (hfree i))
    simpa only [Fin.sum_univ_succ, add_sub_cancel_right, sub_self] using h
  have hcorner : Tendsto (fun n => H n 0 0) atTop (𝓝 0) := by
    have h := (hrow 0).sub (hs (fun n j => H n 0 j.succ) htop)
    simpa only [Fin.sum_univ_succ, add_sub_cancel_right, sub_self] using h
  intro a c
  exact Fin.cases (Fin.cases hcorner htop c) (fun i => Fin.cases (hleft i) (hfree i) c) a

end OrderLimits

section LambertCounter

/-- The lowest a(0) digits of each Lambert prefix are the level counter
modulo b^(a(0)). This applies in composite radices as well. -/
theorem lambert_chain_low_counter (b : ℕ) (a : ℕ → ℕ) (ha : StrictMono a)
    (h0 : 0 < a 0) (k : ℕ) :
    ArithmeticBalance.chainNumerator b a k % b^(a 0) = (k+1) % b^(a 0) := by
  rw [ArithmeticBalance.lambert_chain_reflection b a k ha h0]
  have hsum : b^(a 0) ∣ ∑ i ∈ Ico 1 (a k), ArithmeticBalance.chainDivisorCount a i*b^i := by
    apply Finset.dvd_sum
    intro i hi
    by_cases h : a 0 ≤ i
    · exact dvd_mul_of_dvd_right (Nat.pow_dvd_pow b h) _
    · have hz : ArithmeticBalance.chainDivisorCount a i = 0 := by
        unfold ArithmeticBalance.chainDivisorCount
        rw [card_eq_zero]
        apply eq_empty_iff_forall_notMem.mpr
        intro j hj
        have hdiv := (mem_filter.mp hj).2
        have hpos : 0 < i := (mem_Ico.mp hi).1
        exact h ((ha.monotone (Nat.zero_le j)).trans (Nat.le_of_dvd hpos hdiv))
      rw [hz, zero_mul]
      exact dvd_zero _
  rw [Nat.add_mod, Nat.dvd_iff_mod_eq_zero.mp hsum, add_zero, Nat.mod_mod]

end LambertCounter

section StonehamApplication

/-- Applies the special numerator theorem and ternary shift identity to
`StonehamStatements.stoneham 2 3` with parameters `(b, c, s, g) = (2, 3, 1, 3)`. -/
theorem stoneham_23_actual_ternary_split (k n : ℕ) (hk : 0 < k) (hkn : k ≤ n) :
    let P := ∑ j ∈ range k, 1/(stonehamDen 2 3 1 3 (j+1) : ℝ)
    let X := StonehamStatements.stoneham 2 3
    ∃ A : ℕ, A % 8 = 1 ∧ A % 3 = 1 ∧
      shift 3 X n = Int.fract
        (((3^(n-k)*A % 2^(3^k) : ℕ) : ℝ) / 2^(3^k : ℕ) + 3^n*(X-P)) := by
  obtain ⟨A,h8,h3,hA⟩ := stoneham_23_prefix_numerator k hk
  refine ⟨A,h8,h3, stoneham_23_ternary_split _ k n A hkn _ ?_⟩
  simpa only [stonehamDen, one_mul, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] using hA

end StonehamApplication

section RationalMarkovValues

/-- A finite rational affine policy with strict loss or rank descent
along every edge has rational values. This also covers absorbing
terminal formulas by assigning probability zero to the terminal edge. -/
theorem finite_markov_policy_rational {σ : Type*} [Fintype σ]
    (rank : σ → ℕ) (next : σ → σ) (c p : σ → ℚ)
    (hprob : ∀ i, 0 ≤ p i ∧ p i ≤ 1 ∧ (p i < 1 ∨ rank (next i) < rank i))
    (V : σ → ℝ) (hV : ∀ i, V i = (c i:ℝ)+(p i:ℝ)*V (next i)) :
    ∃ W : σ → ℚ, ∀ i, V i = (W i:ℝ) := by
  have comparison (F G : σ → ℝ)
      (h : ∀ i, F i-G i = (p i:ℝ)*(F (next i)-G (next i))) : F = G := by
    have le (U W : σ → ℝ)
        (h : ∀ i, U i-W i = (p i:ℝ)*(U (next i)-W (next i))) : ∀ i, U i ≤ W i := by
      apply affine_comparison rank
      intro i
      obtain ⟨h₀,h₁,h₂⟩ := hprob i
      refine ⟨next i, p i, by exact_mod_cast h₀, by exact_mod_cast h₁, ?_, (h i).le⟩
      exact h₂.imp (fun hh => by exact_mod_cast hh) id
    have he (i : σ) : G i-F i = (p i:ℝ)*(G (next i)-F (next i)) := by
      linarith [h i]
    exact funext fun i => le_antisymm (le F G h i) (le G F he i)
  let L : (σ → ℚ) →ₗ[ℚ] (σ → ℚ) :=
    { toFun := fun w i => w i - p i*w (next i)
      map_add' := by
        intro a b
        funext i
        change a i+b i-p i*(a (next i)+b (next i)) =
          (a i-p i*a (next i)) + (b i-p i*b (next i))
        ring
      map_smul' := by
        intro r a
        funext i
        change r*a i-p i*(r*a (next i)) = r*(a i-p i*a (next i))
        ring }
  have hinj : Function.Injective L := by
    intro a b he
    have he' (i : σ) : (a i:ℝ)-(b i:ℝ) = (p i:ℝ)*((a (next i):ℝ)-(b (next i):ℝ)) := by
      have h : a i-p i*a (next i) = b i-p i*b (next i) := congrFun he i
      have h' := congrArg (fun q : ℚ => (q:ℝ)) h
      push_cast at h'
      linarith
    have hh := comparison (fun i => (a i:ℝ)) (fun i => (b i:ℝ)) he'
    funext i
    exact_mod_cast congrFun hh i
  obtain ⟨W,hW⟩ := LinearMap.surjective_of_injective hinj c
  refine ⟨W, congrFun (comparison V (fun i => (W i:ℝ)) ?_)⟩
  intro i
  have h : W i-p i*W (next i) = c i := congrFun hW i
  have h' := congrArg (fun q : ℚ => (q:ℝ)) h
  push_cast at h'
  linarith [hV i]

end RationalMarkovValues

section LambertDigitSums

private def packedDigitSum (b L w : ℕ) : ℕ := ∑ i ∈ range L, w / b^i % b

private theorem packedDigitSum_cons (b L w : ℕ) :
    packedDigitSum b (L+1) w = w%b + packedDigitSum b L (w/b) := by
  unfold packedDigitSum
  rw [sum_range_succ']
  simp only [pow_zero, Nat.div_one, pow_succ', Nat.div_div_eq_div_mul]
  exact Nat.add_comm _ _

private theorem packedDigitSum_split (b L M w : ℕ) :
    packedDigitSum b (L+M) w = packedDigitSum b L (w%b^L) + packedDigitSum b M (w/b^L) := by
  unfold packedDigitSum
  rw [sum_range_add]
  congr 1
  · apply sum_congr rfl
    intro i hi
    have he : b^L = b^i * b * b^(L-i-1) := by
      rw [← pow_succ, ← pow_add]
      congr
      have := mem_range.mp hi
      omega
    rw [he, mul_assoc, Nat.mod_mul_right_div_self, Nat.mod_mul_right_mod]
  · apply sum_congr rfl
    intro i _
    rw [pow_add, Nat.div_div_eq_div_mul]

private theorem packedDigitSum_increment {b : ℕ} (hb : 2 ≤ b) (L w : ℕ) :
    packedDigitSum b L (w+1) ≤ packedDigitSum b L w +
      if w%b+1 = b then 0 else 1 := by
  induction L generalizing w with
  | zero => simp [packedDigitSum]
  | succ L ih =>
    have hdiv := Nat.mod_add_div w b
    have hb' : 0 < b := by omega
    have hr := Nat.mod_lt w hb'
    rw [packedDigitSum_cons, packedDigitSum_cons]
    split
    · rename_i he
      have hh : w+1 = b*(w/b+1) := by
        rw [Nat.mul_succ]
        omega
      conv_lhs => rw [hh, Nat.mul_mod_right, zero_add, Nat.mul_div_cancel_left _ hb']
      have hi := ih (w/b)
      have hi' : packedDigitSum b L (w/b+1) ≤ packedDigitSum b L (w/b)+1 := by
        split at hi <;> omega
      omega
    · rename_i he
      have hh : w+1 = (w%b+1) + b*(w/b) := by omega
      have hlt : w%b+1 < b := by omega
      conv_lhs => rw [hh, Nat.add_mul_div_left _ _ hb', Nat.div_eq_of_lt hlt, zero_add,
        Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hlt]
      omega

private theorem packedDigitSum_repeat {b L w : ℕ} (hb : 0 < b)
    (hw : w < b^L) (m : ℕ) :
    packedDigitSum b (L*m) ((∑ j ∈ range m, (b^L)^j)*w) = m*packedDigitSum b L w := by
  induction m with
  | zero => simp [packedDigitSum]
  | succ m ih =>
    have hB : 0 < b^L := pow_pos hb _
    have hgeom : (∑ j ∈ range (m+1), (b^L)^j) =
        1 + b^L * (∑ j ∈ range m, (b^L)^j) := by
      rw [sum_range_succ', Finset.mul_sum]
      simp only [pow_zero, pow_succ']
      exact Nat.add_comm _ _
    rw [hgeom, Nat.mul_succ, add_comm (L*m), packedDigitSum_split]
    rw [show (1 + b^L * (∑ j ∈ range m, (b^L)^j))*w =
      w+b^L*((∑ j ∈ range m, (b^L)^j)*w) by ring]
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hw, Nat.add_mul_div_left _ _ hB,
      Nat.div_eq_of_lt hw, zero_add, ih, Nat.succ_mul, add_comm]

private theorem packedDigitSum_repeat_increment {b L w m : ℕ} (hb : 0 < b)
    (hw : w+1 < b^L) (hm : 0 < m) :
    packedDigitSum b (L*m) ((∑ j ∈ range m, (b^L)^j)*w+1) =
      packedDigitSum b L (w+1)+(m-1)*packedDigitSum b L w := by
  obtain ⟨m,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hm.ne'
  have hB : 0 < b^L := pow_pos hb _
  have hgeom : (∑ j ∈ range (m+1), (b^L)^j) =
      1+b^L*(∑ j ∈ range m, (b^L)^j) := by
    rw [sum_range_succ', Finset.mul_sum]
    simp only [pow_zero, pow_succ']
    exact Nat.add_comm _ _
  rw [hgeom, Nat.mul_succ, add_comm (L*m), packedDigitSum_split]
  rw [show (1+b^L*(∑ j ∈ range m, (b^L)^j))*w+1 =
    (w+1)+b^L*((∑ j ∈ range m, (b^L)^j)*w) by ring]
  rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hw, Nat.add_mul_div_left _ _ hB,
    Nat.div_eq_of_lt hw, zero_add, packedDigitSum_repeat hb (by omega), Nat.succ_sub_one]

private theorem prefix_digit_sum_eq {b L w : ℕ} (hb : 0 < b) (x : ℝ)
    (hw : ⌊(b:ℝ)^L*x⌋ = (w:ℤ)) :
    ∑ j ∈ range L, wordAt b 1 x j = packedDigitSum b L w := by
  unfold packedDigitSum
  rw [← sum_range_reflect]
  apply sum_congr rfl
  intro j hj
  have hj' := mem_range.mp hj
  let n := L-1-j
  have hlen : L = n+1+j := by dsimp [n]; omega
  have hdiv (j : ℕ) : (b^j : ℕ) ≠ 0 := (pow_pos hb _).ne'
  have hfloor : (w:ℤ)/(b:ℤ)^j = ⌊(b:ℝ)^(n+1)*x⌋ := by
    rw [← hw]
    conv_lhs => rw [hlen, pow_add, show (b:ℝ)^(n+1)*(b:ℝ)^j*x =
      ((b:ℝ)^(n+1)*x)*(b:ℝ)^j by ring, ← Nat.cast_pow (α := ℝ) (m := b) (n := j)]
    rw [← Nat.cast_pow (α := ℤ), Int.mul_natCast_floor_div_cancel (hdiv j)]
  obtain ⟨p,hp,hp',he⟩ := guarded_word_interval b 1 hb x ((b:ℝ)^n*x) 0 0 0 le_rfl le_rfl n
    (by rw [shift, add_zero])
  simp only [pow_one, add_zero] at hp hp' he
  have hp'' : p = ⌊(b:ℝ)^(n+1)*x⌋ := by
    have h := le_antisymm hp' hp
    rw [h, pow_succ]
    congr 1
    ring
  rw [hp'', ← hfloor] at he
  change wordAt b 1 x n = w / b^j % b
  exact_mod_cast he

end LambertDigitSums

section LambertDigitBias

open SimpleNormalityKernel (digitFreq wordFreq wordCount)
open ArithmeticBalance (chainNumerator)

private theorem simply_normal_digit_mean {b : ℕ} (hb : 0 < b) {x : ℝ}
    (h : ConstraintSynthesis.SimplyNormalIn b x) :
    Tendsto (fun N : ℕ => (∑ j ∈ range N, (wordAt b 1 x j : ℝ)) / (N:ℝ))
      atTop (𝓝 (((b:ℝ)-1)/2)) := by
  have hf (N : ℕ) : (∑ d ∈ range b, (d:ℝ)*digitFreq b x d N) =
      (∑ j ∈ range N, (wordAt b 1 x j : ℝ))/N := by
    unfold digitFreq wordFreq wordCount
    simp only [card_filter, Nat.cast_sum, Nat.cast_ite, Nat.cast_one, Nat.cast_zero,
      ← mul_div_assoc, ← sum_div, mul_sum, mul_ite, mul_one, mul_zero]
    rw [sum_comm]
    congr 1
    apply sum_congr rfl
    intro j _
    have hd := SimpleNormalityKernel.wordAt_lt (b := b) (by omega) 1 x j
    simp only [pow_one] at hd
    change (∑ d ∈ range b, if wordAt b 1 x j = d then (d:ℝ) else 0) = _
    rw [sum_eq_single_of_mem _ (mem_range.mpr hd) (fun d hd' hne => by
      simp [ite_eq_right hne.symm])]
    simp
  simp_rw [← hf]
  have ht := tendsto_finsetSum (range b) (fun d hd =>
    (tendsto_const_nhds (x := (d:ℝ))).mul (h d (mem_range.mp hd)))
  have hmass : (∑ d ∈ range b, (d:ℝ)*(1/(b:ℝ))) = ((b:ℝ)-1)/2 := by
    have hs := congrArg (fun z : ℕ => (z:ℝ)) (sum_range_id_mul_two b)
    push_cast at hs
    rw [Nat.cast_sub (show 1 ≤ b by omega), Nat.cast_one] at hs
    rw [← sum_mul]
    have hbn : (b:ℝ) ≠ 0 := by positivity
    field_simp
    nlinarith
  simpa only [hmass] using ht

private theorem chainLambert_le_half (b : ℕ) (hb : 2 ≤ b) (a : ℕ → ℕ)
    (ha : StrictMono a) (h0 : 2 ≤ a 0) (hd : ∀ j, a j ∣ a (j+1)) :
    chainLambert b a ≤ 1/2 := by
  let B := (b:ℝ)^(a 0)
  have hB : 4 ≤ B := by
    calc (4:ℝ) = 2^2 := by norm_num
         _ ≤ (b:ℝ)^2 := by gcongr; exact_mod_cast hb
         _ ≤ B := pow_le_pow_right₀ (by exact_mod_cast (show 1 ≤ b by omega)) h0
  have hbound : chainLambert b a ≤ B/(B-1)^2 :=
    by simpa only [Nat.add_zero, chainLambert, B] using (chain_tail_le b hb a ha h0 hd 0).2
  have hB' : 0 < B-1 := by linarith
  refine hbound.trans ((div_le_div_iff₀ (pow_pos hB' _) (by norm_num)).mpr ?_)
  nlinarith [sq_nonneg (B-4)]

/-- The mean digit proves simple nonnormality at radix at least three
and for binary chains with initial period at least three. The Lean chain
starts at `a 0`, corresponding to `a₁` in the paper. This Lean theorem makes
no claim for the binary case `(b, a 0) = (2, 2)`. -/
theorem lambert_chain_simply_nonnormal_of_radix_or_initial_period (b : ℕ) (hb : 2 ≤ b)
    (a : ℕ → ℕ) (ha : StrictMono a) (h0 : 2 ≤ a 0) (hd : ∀ j, a j ∣ a (j+1))
    (hlarge : 3 ≤ b ∨ 3 ≤ a 0) :
    ¬ ConstraintSynthesis.SimplyNormalIn b (chainLambert b a) := by
  let x := chainLambert b a
  let w k := chainNumerator b a k
  let C k := packedDigitSum b (a k) (w k)
  have hx := chainLambert_le_half b (by omega) a ha h0 hd
  have ha₀ (k : ℕ) : 2 ≤ a k := h0.trans (ha.monotone (Nat.zero_le k))
  have hw (k : ℕ) : w k+1 < b^(a k) := by
    have hf := lambert_chain_greedy_prefix b (by omega) a ha h0 hd k
    have h := Int.floor_le ((b:ℝ)^(a k)*x)
    change (⌊(b:ℝ)^(a k)*x⌋:ℝ) ≤ _ at h
    rw [hf, Int.cast_natCast] at h
    have hB : (4:ℝ) ≤ (b:ℝ)^(a k) := by
      calc (4:ℝ) = 2^2 := by norm_num
           _ ≤ (b:ℝ)^2 := by gcongr; exact_mod_cast (show 2 ≤ b by omega)
           _ ≤ _ := pow_le_pow_right₀ (by exact_mod_cast (show 1 ≤ b by omega)) (ha₀ k)
    have h₁ := mul_le_mul_of_nonneg_left hx (show 0 ≤ (b:ℝ)^(a k) by positivity)
    exact_mod_cast (show (w k:ℝ)+1 < (b:ℝ)^(a k) by linarith)
  have hstep (k : ℕ) :
      ∃ m, 2 ≤ m ∧ a (k+1) = a k*m ∧
        C (k+1) ≤ m*C k + if w k%b+1 = b then 0 else 1 := by
    obtain ⟨m,hm⟩ := hd k
    have h₂ : 2 ≤ m := by
      by_contra! hh
      have hp := ha (Nat.lt_succ_self k)
      interval_cases m <;> simp_all
    refine ⟨m,h₂,hm,?_⟩
    have he : w (k+1) = (∑ j ∈ range m, (b^(a k))^j)*w k+1 :=
      lambert_chain_digit_recursion b (by omega) a ha h0 hd k m hm
    dsimp only [C]
    rw [hm, he, packedDigitSum_repeat_increment (by omega) (hw k) (by omega)]
    have hh := packedDigitSum_increment (b := b) (by omega) (a k) (w k)
    have hs : m * packedDigitSum b (a k) (w k) =
        (m-1)*packedDigitSum b (a k) (w k)+packedDigitSum b (a k) (w k) := by
      nth_rw 1 [← Nat.sub_add_cancel (show 1 ≤ m by omega)]
      rw [add_mul, one_mul]
    rw [hs]
    omega
  have hbase : C 0 = 1 := by
    have w0 : w 0 = 1 := by simp [w, chainNumerator]
    obtain ⟨L, hL⟩ := Nat.exists_eq_succ_of_ne_zero (show a 0 ≠ 0 by omega)
    dsimp only [C]
    rw [w0, hL, packedDigitSum_cons, Nat.div_eq_of_lt (show 1 < b by omega),
      Nat.mod_eq_of_lt (show 1 < b by omega)]
    simp [packedDigitSum]
  have hweak (k : ℕ) : C k+1 ≤ a k := by
    induction k with
    | zero =>
      rw [hbase]
      exact h0
    | succ k ih =>
      obtain ⟨m,hm,he,hh⟩ := hstep k
      have hh' : C (k+1) ≤ m*C k+1 := by split at hh <;> omega
      rw [he]
      have hmul := Nat.mul_le_mul_right m ih
      rw [add_mul, one_mul, mul_comm (C k)] at hmul
      omega
  have hA : Tendsto a atTop atTop := ha.tendsto_atTop
  intro hnormal
  have hlim := (simply_normal_digit_mean (by omega) hnormal).comp hA
  have heq (k : ℕ) : (∑ n ∈ range (a k), (wordAt b 1 x n : ℝ)) = C k := by
    rw [← Nat.cast_sum, prefix_digit_sum_eq (by omega) x
      (lambert_chain_greedy_prefix b (by omega) a ha h0 hd k)]
  have hlim' : Tendsto (fun k => (C k:ℝ)/(a k:ℝ)) atTop (𝓝 (((b:ℝ)-1)/2)) := by
    change Tendsto (fun k => (∑ n ∈ range (a k), (wordAt b 1 x n : ℝ))/(a k:ℝ))
      atTop (𝓝 (((b:ℝ)-1)/2)) at hlim
    simpa only [heq] using hlim
  by_cases h2 : b = 2
  · subst b
    have ha3 : 3 ≤ a 0 := hlarge.resolve_left (by decide)
    have hwodd (t : ℕ) : (w (2*t))%2 = 1 := by
      have h := lambert_chain_low_counter 2 a ha (by omega) (2*t)
      have hdvd : 2 ∣ 2^(a 0) := Nat.pow_dvd_pow 2 (show 1 ≤ a 0 by omega)
      have hh := congrArg (fun z : ℕ => z%2) h
      rw [Nat.mod_mod_of_dvd _ hdvd, Nat.mod_mod_of_dvd _ hdvd] at hh
      change w (2*t)%2 = (2*t+1)%2 at hh
      omega
    have htwo (t : ℕ) : ∃ q, 4 ≤ q ∧ a (2*t+2) = a (2*t)*q ∧
        C (2*t+2) ≤ q*C (2*t)+1 := by
      obtain ⟨m,hm,ham,hcm⟩ := hstep (2*t)
      obtain ⟨n,hn,han,hcn⟩ := hstep (2*t+1)
      have hp : 4 ≤ m*n := Nat.mul_le_mul hm hn
      rw [hwodd t, ite_eq_left (by decide : 1+1 = 2), add_zero] at hcm
      have he : a (2*t+2) = a (2*t)*(m*n) := by
        rw [show 2*t+2 = (2*t+1)+1 by omega, han, ham, mul_assoc]
      refine ⟨m*n,hp,he,?_⟩
      have hh := Nat.mul_le_mul_left n hcm
      have hcn' : C (2*t+2) ≤ n*C (2*t+1)+1 := by
        rw [show 2*t+2 = (2*t+1)+1 by omega]
        split at hcn <;> omega
      exact hcn'.trans (by rw [show m*n*C (2*t) = n*(m*C (2*t)) by ring]; omega)
    have hbound (t : ℕ) : a 0*(3*C (2*t)+1) ≤ 4*a (2*t) := by
      induction t with
      | zero => simp [hbase, mul_comm]
      | succ t ih =>
        obtain ⟨q,hq,haq,hcq⟩ := htwo t
        rw [show 2*(t+1) = 2*t+2 by omega, haq]
        have hh : 3*C (2*t+2)+1 ≤ (3*C (2*t)+1)*q := by
          rw [add_mul, one_mul, show 3*C (2*t)*q = 3*(q*C (2*t)) by ring]
          omega
        exact (Nat.mul_le_mul_left (a 0) hh).trans (by
          rw [← mul_assoc, ← mul_assoc]
          exact Nat.mul_le_mul_right q ih)
    have hstrict : StrictMono (fun t : ℕ => 2*t) := by
      intro i j h
      change 2*i < 2*j
      omega
    have hclock := hstrict.tendsto_atTop
    have hlim'' := hlim'.comp hclock
    have hbound' : ∀ᶠ t in atTop, (C (2*t):ℝ)/(a (2*t):ℝ) ≤ 4/9 := by
      filter_upwards with t
      have hp : 0 < (a (2*t):ℝ) := by exact_mod_cast (show 0 < a (2*t) by have := ha₀ (2*t); omega)
      have hnat : 9*C (2*t) ≤ 4*a (2*t) := by
        have hl : 3*(3*C (2*t)+1) ≤ a 0*(3*C (2*t)+1) := Nat.mul_le_mul_right _ ha3
        have hr := hbound t
        omega
      have hreal : (9:ℝ)*C (2*t) ≤ 4*(a (2*t):ℝ) := by exact_mod_cast hnat
      exact (div_le_iff₀ hp).mpr (by linarith)
    have hcontra := le_of_tendsto hlim'' hbound'
    norm_num at hcontra
  by_cases h3 : b = 3
  · subst b
    have hm1 : w 1 % 3 = 2 := by
      have h := lambert_chain_low_counter 3 a ha (by omega) 1
      have hdvd : 3 ∣ 3^(a 0) := by
        exact (Nat.pow_dvd_pow 3 (show 1 ≤ a 0 by omega))
      have hh := congrArg (fun z : ℕ => z%3) h
      rw [Nat.mod_mod_of_dvd _ hdvd, Nat.mod_mod_of_dvd _ hdvd] at hh
      exact hh
    have hstrong₂ : C 2+2 ≤ a 2 := by
      obtain ⟨m,hm,he,hh⟩ := hstep 1
      have hmul := Nat.mul_le_mul_right m (hweak 1)
      rw [add_mul, one_mul, mul_comm (C 1)] at hmul
      rw [hm1, ite_eq_left (by decide : 2+1 = 3), add_zero] at hh
      change C 2 ≤ m*C 1 at hh
      rw [he]
      omega
    let M : ℝ := ((a 2:ℝ)-1)/(a 2:ℝ)
    have hpos (k : ℕ) : 0 < (a k:ℝ) := by exact_mod_cast (show 0 < a k from (by decide : 0 < 2).trans_le (ha₀ k))
    have hM : M < 1 := (div_lt_one (hpos 2)).mpr (by linarith)
    have hstrong (t : ℕ) : (C (t+2):ℝ)+1 ≤ (a (t+2):ℝ)*M := by
      induction t with
      | zero =>
        change (C 2:ℝ)+1 ≤ (a 2:ℝ)*M
        have hh : (C 2:ℝ)+2 ≤ a 2 := by exact_mod_cast hstrong₂
        dsimp only [M]
        rw [mul_div_cancel₀ _ (hpos 2).ne']
        linarith
      | succ t ih =>
        obtain ⟨m,hm,he,hh⟩ := hstep (t+2)
        have hh' : C (t+2+1)+1 ≤ m*(C (t+2)+1) := by
          rw [mul_add, mul_one]
          split at hh <;> omega
        have hhR : (C (t+2+1):ℝ)+1 ≤ (m:ℝ)*((C (t+2):ℝ)+1) := by exact_mod_cast hh'
        have hi := mul_le_mul_of_nonneg_left ih (Nat.cast_nonneg (α := ℝ) m)
        have heR : (a (t+2+1):ℝ) = (a (t+2):ℝ)*m := by exact_mod_cast he
        change (C (t+2+1):ℝ)+1 ≤ (a (t+2+1):ℝ)*M
        rw [heR]
        linarith
    have hbound : ∀ᶠ k in atTop, (C k:ℝ)/(a k:ℝ) ≤ M := by
      filter_upwards [eventually_ge_atTop (2:ℕ)] with k hk
      apply (div_le_iff₀ (hpos k)).mpr
      have ht := hstrong (k-2)
      rw [Nat.sub_add_cancel hk] at ht
      linarith
    have := le_of_tendsto hlim' hbound
    norm_num at this
    linarith
  · have hbound : ∀ᶠ k in atTop, (C k:ℝ)/(a k:ℝ) ≤ 1 := by
      filter_upwards with k
      apply (div_le_one (by exact_mod_cast (show 0 < a k by have := ha₀ k; omega))).mpr
      exact_mod_cast (show C k ≤ a k by have := hweak k; omega)
    have hμ := le_of_tendsto hlim' hbound
    have hb' : (4:ℝ) ≤ b := by exact_mod_cast (show 4 ≤ b by omega)
    linarith

end LambertDigitBias

end NormalityChecker.DiscoveryIntegration
