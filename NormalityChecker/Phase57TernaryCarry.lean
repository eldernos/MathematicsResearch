module

public import NormalityChecker.Phase56ClassicalRecurrence
public import Mathlib.Data.ZMod.Basic
import all NormalityChecker.Phase56ClassicalRecurrence
import all NormalityChecker.Phase55ClassicalRecurrence
import NormalityChecker.LambertDisjunctivity

/-! # Ternary carry transfer and the square residue of √5 -/

@[expose] public section

open Filter Finset

namespace NormalityChecker.Phase57TernaryCarry

open SimpleNormalityKernel SharpTranslation ClassicalDigitBounds DiscrepancyGeometry
  Phase55ClassicalRecurrence Phase56ClassicalRecurrence

private theorem word_bounds (L : ℕ) (x : ℝ) (n v : ℕ) :
    wordAt 3 L x n = v ↔
      (v : ℝ) ≤ (3 : ℝ) ^ L * shift 3 x n ∧ (3 : ℝ) ^ L * shift 3 x n < (v : ℝ) + 1 :=
  Nat.floor_eq_iff (mul_nonneg (by positivity) (shift_mem 3 x n).1)

private theorem shift_nat_mul (m : ℕ) (x : ℝ) (n : ℕ) :
    shift 3 ((m : ℝ) * x) n = Int.fract ((m : ℝ) * shift 3 x n) := by
  unfold shift
  rw [fract_nat_mul_fract, mul_left_comm]

private theorem digit_of_word (x : ℝ) (n L t : ℕ) (ht : t < L) :
    wordAt 3 1 x (n + t) = wordAt 3 L x n / 3 ^ (L - (t + 1)) % 3 := by
  have hp := LambertDisjunctivity.wordAt_prefix (b := 3) (by decide)
    x n (t + 1) (L - (t + 1))
  rw [show t + 1 + (L - (t + 1)) = L by omega] at hp
  rw [LambertDisjunctivity.wordAt_suffix (b := 3) (by decide) x n t 1, hp, pow_one]

/-! ## Disjoint length-three permutations under doubling -/

private theorem double_word_bounds {L : ℕ} {x : ℝ} {n v : ℕ}
    (h : wordAt 3 L (2 * x) n = v) :
    ∃ c : ℤ, (c = 0 ∨ c = 1) ∧
      (v : ℝ) ≤ (3 : ℝ) ^ L * (2 * shift 3 x n - c) ∧
      (3 : ℝ) ^ L * (2 * shift 3 x n - c) < (v : ℝ) + 1 := by
  refine ⟨ternaryDoubleCarry x n, ?_, ?_⟩
  · have := ternaryDoubleCarry_bounds x n
    omega
  · have hb := (word_bounds L (2 * x) n v).mp h
    rw [show shift 3 (2 * x) n = Int.fract (2 * shift 3 x n) from shift_nat_mul 2 x n,
      Int.fract, ← doubleCarry_eq_floor] at hb
    exact hb

/-- A doubled `102` is aligned with `012` or `201` in the original expansion. -/
theorem ternary_double_102_forces_perm (x : ℝ) (n : ℕ)
    (h : wordAt 3 3 (2 * x) n = 11) :
    wordAt 3 3 x n = 5 ∨ wordAt 3 3 x n = 19 := by
  obtain ⟨c, hc | hc, hl, hu⟩ := double_word_bounds h
  · left
    apply (word_bounds 3 x n 5).mpr
    norm_num [hc] at hl hu ⊢
    exact ⟨by linarith, by linarith⟩
  · right
    apply (word_bounds 3 x n 19).mpr
    norm_num [hc] at hl hu ⊢
    exact ⟨by linarith, by linarith⟩

/-- A doubled `120` is aligned with `021` or `210` in the original expansion. -/
theorem ternary_double_120_forces_perm (x : ℝ) (n : ℕ)
    (h : wordAt 3 3 (2 * x) n = 15) :
    wordAt 3 3 x n = 7 ∨ wordAt 3 3 x n = 21 := by
  obtain ⟨c, hc | hc, hl, hu⟩ := double_word_bounds h
  · left
    apply (word_bounds 3 x n 7).mpr
    norm_num [hc] at hl hu ⊢
    exact ⟨by linarith, by linarith⟩
  · right
    apply (word_bounds 3 x n 21).mpr
    norm_num [hc] at hl hu ⊢
    exact ⟨by linarith, by linarith⟩

/-- Either doubled trigger forces each digit somewhere in the aligned three places. -/
theorem ternary_double_perm_full_alphabet (x : ℝ) (n : ℕ)
    (h : wordAt 3 3 (2 * x) n = 11 ∨ wordAt 3 3 (2 * x) n = 15) :
    ∀ d < 3, ∃ t < 3, wordAt 3 1 x (n + t) = d := by
  intro d hd
  have hw : wordAt 3 3 x n = 5 ∨ wordAt 3 3 x n = 19 ∨
      wordAt 3 3 x n = 7 ∨ wordAt 3 3 x n = 21 := by
    rcases h with h | h
    · rcases ternary_double_102_forces_perm x n h with h | h
      · exact Or.inl h
      · exact Or.inr (Or.inl h)
    · exact Or.inr (Or.inr (ternary_double_120_forces_perm x n h))
  rcases hw with hw | hw | hw | hw <;> interval_cases d
  all_goals
    first
    | exact ⟨0, by decide, by rw [digit_of_word x n 3 0 (by decide), hw]; decide⟩
    | exact ⟨1, by decide, by rw [digit_of_word x n 3 1 (by decide), hw]; decide⟩
    | exact ⟨2, by decide, by rw [digit_of_word x n 3 2 (by decide), hw]; decide⟩

private theorem trigger_digits {y : ℝ} {n : ℕ}
    (h : wordAt 3 3 y n = 11 ∨ wordAt 3 3 y n = 15) :
    wordAt 3 1 y n = 1 ∧ wordAt 3 1 y (n + 1) ≠ 1 ∧ wordAt 3 1 y (n + 2) ≠ 1 := by
  rw [← Nat.add_zero n, digit_of_word y n 3 0 (by decide), Nat.add_zero,
    digit_of_word y n 3 1 (by decide), digit_of_word y n 3 2 (by decide)]
  rcases h with h | h <;> rw [h] <;> decide

/-- The two kinds of triggers contribute disjoint windows to each original digit count. -/
theorem ternary_double_perm_count (x : ℝ) (N d : ℕ) (hd : d < 3) :
    wordCount 3 3 (2 * x) 11 N + wordCount 3 3 (2 * x) 15 N ≤ wordCount 3 1 x d (N + 2) := by
  classical
  let A := (range N).filter (fun n => wordAt 3 3 (2 * x) n = 11)
  let B := (range N).filter (fun n => wordAt 3 3 (2 * x) n = 15)
  let D := (range (N + 2)).filter (fun n => wordAt 3 1 x n = d)
  have hab : Disjoint A B := by
    rw [disjoint_left]
    intro n ha hb
    have h₁ := (mem_filter.mp ha).2
    have h₂ := (mem_filter.mp hb).2
    omega
  change A.card + B.card ≤ D.card
  rw [← card_union_of_disjoint hab]
  have hmem {n : ℕ} (h : n ∈ A ∪ B) :
      n < N ∧ (wordAt 3 3 (2 * x) n = 11 ∨ wordAt 3 3 (2 * x) n = 15) := by
    rcases mem_union.mp h with ha | hb
    · exact ⟨mem_range.mp (mem_filter.mp ha).1, Or.inl (mem_filter.mp ha).2⟩
    · exact ⟨mem_range.mp (mem_filter.mp hb).1, Or.inr (mem_filter.mp hb).2⟩
  have hsep {i j : ℕ} (hi : i ∈ A ∪ B) (hj : j ∈ A ∪ B) (hij : i < j) : i + 2 < j := by
    have ⟨_, h₁, h₂⟩ := trigger_digits (hmem hi).2
    have h₃ := (trigger_digits (hmem hj).2).1
    by_contra! h
    rcases (show j = i + 1 ∨ j = i + 2 by omega) with rfl | rfl
    · exact h₁ h₃
    · exact h₂ h₃
  have hex (n : ℕ) (hn : n ∈ A ∪ B) := ternary_double_perm_full_alphabet x n (hmem hn).2 d hd
  let t (n : ℕ) := if hn : n ∈ A ∪ B then Classical.choose (hex n hn) else 0
  have ht (n : ℕ) (hn : n ∈ A ∪ B) : t n < 3 ∧ wordAt 3 1 x (n + t n) = d := by
    simpa only [t, dite_eq_left hn] using Classical.choose_spec (hex n hn)
  apply card_le_card_of_injOn (fun n => n + t n)
  · intro n hn
    change n ∈ A ∪ B at hn
    have hN := (hmem hn).1
    change n + t n ∈ D
    exact mem_filter.mpr ⟨mem_range.mpr (by have := (ht n hn).1; omega), (ht n hn).2⟩
  · intro i hi j hj h
    change i ∈ A ∪ B at hi
    change j ∈ A ∪ B at hj
    have hi' := (ht i hi).1
    have hj' := (ht j hj).1
    change i + t i = j + t j at h
    rcases lt_trichotomy i j with hij | hij | hij
    · have := hsep hi hj hij
      omega
    · exact hij
    · have := hsep hj hi hij
      omega

private theorem wordCount_translate (L : ℕ) (x : ℝ) (z : ℤ) (v N : ℕ) :
    wordCount 3 L (x + z) v N = wordCount 3 L x v N := by
  classical
  unfold wordCount
  congr 1
  ext n
  simp only [mem_filter]
  change (n ∈ range N ∧ wordAt 3 L (x + z) n = v) ↔
    (n ∈ range N ∧ wordAt 3 L x n = v)
  rw [wordAt_translate_int]

private theorem double_goldenRatio : 2 * goldenRatio = Real.sqrt 5 + ((1 : ℤ) : ℝ) := by
  unfold goldenRatio
  push_cast
  ring

private theorem double_sqrt_two : 2 * Real.sqrt 2 = Real.sqrt 8 := by
  rw [show (8 : ℝ) = 4 * 2 by norm_num, Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 4)]
  norm_num

/-- Disjoint-window count for the golden ratio and its √5 companion. -/
theorem ternary_perm_count_goldenRatio (N d : ℕ) (hd : d < 3) :
    wordCount 3 3 (Real.sqrt 5) 11 N + wordCount 3 3 (Real.sqrt 5) 15 N ≤
      wordCount 3 1 goldenRatio d (N + 2) := by
  simpa only [double_goldenRatio, wordCount_translate] using ternary_double_perm_count goldenRatio N d hd

/-- Disjoint-window count for √2 and its √8 companion. -/
theorem ternary_perm_count_sqrt_two (N d : ℕ) (hd : d < 3) :
    wordCount 3 3 (Real.sqrt 8) 11 N + wordCount 3 3 (Real.sqrt 8) 15 N ≤
      wordCount 3 1 (Real.sqrt 2) d (N + 2) := by
  simpa only [double_sqrt_two] using ternary_double_perm_count (Real.sqrt 2) N d hd

/-! ## The dyadic orbit and its three thirds -/

private theorem three_pow_valuation (r : ℕ) :
    ∃ u : ℕ, u % 2 = 1 ∧ 3 ^ (2 ^ (r + 1)) = 1 + 2 ^ (r + 3) * u := by
  induction r with
  | zero => exact ⟨1, by decide, by decide⟩
  | succ r ih =>
    obtain ⟨u, hu, he⟩ := ih
    refine ⟨u + 2 * (2 ^ (r + 1) * u ^ 2), by omega, ?_⟩
    rw [show 2 ^ (r + 1 + 1) = 2 ^ (r + 1) * 2 by rw [pow_succ], pow_mul, he]
    rw [show r + 1 + 3 = r + 3 + 1 by omega, pow_succ 2 (r + 3),
      show 2 ^ (r + 3) = 2 ^ (r + 1) * 2 * 2 by rw [← pow_succ, ← pow_succ]]
    ring

private theorem odd_mul_lift {M z : ℕ} (h : z % 2 = 1) :
    (1 + M) * z ≡ z + M [MOD M * 2] := by
  have he : z = 1 + 2 * (z / 2) := by omega
  have hd : (1 + M) * z = z + M + (M * 2) * (z / 2) := calc
    _ = z + M * z := by ring
    _ = z + M * (1 + 2 * (z / 2)) := congrArg (fun w => z + M * w) he
    _ = _ := by ring
  rw [hd]
  exact (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right _ _)).add_left _

private theorem three_pow_lift (r : ℕ) :
    3 ^ (2 ^ (r + 1)) ≡ 1 + 2 ^ (r + 3) [MOD 2 ^ (r + 3) * 2] := by
  obtain ⟨u, hu, he⟩ := three_pow_valuation r
  let M := 2 ^ (r + 3)
  change 3 ^ (2 ^ (r + 1)) ≡ 1 + M [MOD M * 2]
  rw [he]
  change 1 + M * u ≡ 1 + M [MOD M * 2]
  have hu' : u = 1 + 2 * (u / 2) := by omega
  have h : 1 + M * u = (1 + M) + (M * 2) * (u / 2) := calc
    _ = 1 + M * (1 + 2 * (u / 2)) := congrArg (fun w => 1 + M * w) hu'
    _ = _ := by ring
  rw [h]
  exact (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right _ _)).add_left _

private theorem three_pow_eq_one_iff (M t : ℕ) :
    (3 : ZMod M) ^ t = 1 ↔ 3 ^ t ≡ 1 [MOD M] := by
  simpa only [Nat.cast_pow, Nat.cast_ofNat, Nat.cast_one] using
    ZMod.natCast_eq_natCast_iff (3 ^ t) 1 M

private theorem orderOf_three_dyadic_aux (r : ℕ) :
    orderOf (3 : ZMod (2 ^ (r + 3))) = 2 ^ (r + 1) := by
  let M := 2 ^ (r + 3)
  obtain ⟨u, _, hu⟩ := three_pow_valuation r
  have hp : (3 : ZMod M) ^ (2 ^ (r + 1)) = 1 := by
    apply (three_pow_eq_one_iff M _).mpr
    rw [hu]
    exact (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right _ _)).add_left _
  obtain ⟨i, hi, he⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp (orderOf_dvd_iff_pow_eq_one.mpr hp)
  change orderOf (3 : ZMod M) = _
  rw [he]
  suffices hh : ¬ i ≤ r by congr 1; omega
  intro hir
  have hdiv : orderOf (3 : ZMod M) ∣ 2 ^ r := by
    rw [he]
    exact (Nat.dvd_prime_pow Nat.prime_two).mpr ⟨i, hir, rfl⟩
  have hpow := orderOf_dvd_iff_pow_eq_one.mp hdiv
  cases r with
  | zero => exact (by decide : (3 : ZMod 8) ^ (2 ^ (0 : ℕ)) ≠ 1) hpow
  | succ r =>
    have hmod := (three_pow_eq_one_iff M _).mp hpow
    have hl := three_pow_lift r
    change 3 ^ (2 ^ (r + 1)) % (2 ^ (r + 3) * 2) =
      (1 + 2 ^ (r + 3)) % (2 ^ (r + 3) * 2) at hl
    change 3 ^ (2 ^ (r + 1)) % (2 ^ (r + 3) * 2) = 1 % (2 ^ (r + 3) * 2) at hmod
    have hb : 2 ≤ 2 ^ (r + 3) := by
      calc 2 = 2 ^ (1 : ℕ) := by decide
        _ ≤ _ := Nat.pow_le_pow_right (by decide) (by omega)
    rw [hl, Nat.mod_eq_of_lt (by omega : 1 + 2 ^ (r + 3) < 2 ^ (r + 3) * 2),
      Nat.mod_eq_of_lt (by omega : 1 < 2 ^ (r + 3) * 2)] at hmod
    omega

/-- The multiplicative order of 3 modulo `2^(k+1)` is `2^(k-1)`. -/
theorem orderOf_three_dyadic (k : ℕ) (hk : 3 ≤ k) :
    orderOf (3 : ZMod (2 ^ (k + 1))) = 2 ^ (k - 1) := by
  obtain ⟨r, rfl⟩ : ∃ r : ℕ, k = r + 2 := ⟨k - 2, by omega⟩
  rw [show r + 2 - 1 = r + 1 by omega]
  exact orderOf_three_dyadic_aux r

private theorem odd_pow_mul (a t : ℕ) (ha : a % 2 = 1) :
    (3 ^ t * a) % 2 = 1 := by
  rw [Nat.mul_mod, Nat.pow_mod]
  simp [ha, show 3 % 2 = 1 by decide]

private theorem three_mul_class (a : ℕ) (ha : a % 2 = 1) :
    (3 * a) % 8 / 4 = a % 8 / 4 := by
  have h := Nat.mod_mul_right_mod a 2 4
  change a % 8 % 2 = a % 2 at h
  rw [Nat.mul_mod 3 a 8]
  change (3 * (a % 8)) % 8 / 4 = _
  have hlt : a % 8 < 8 := Nat.mod_lt _ (by decide)
  interval_cases he : a % 8 <;> norm_num at h ⊢ <;> omega

private theorem three_pow_mul_class (a t : ℕ) (ha : a % 2 = 1) :
    (3 ^ t * a) % 8 / 4 = a % 8 / 4 := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [pow_succ', mul_assoc, three_mul_class _ (odd_pow_mul a t ha), ih]

private theorem dyadic_orbit_reaches (r a b : ℕ) (ha : a % 2 = 1) (hb : b % 2 = 1)
    (hbM : b < 2 ^ (r + 3)) (hab : a % 8 / 4 = b % 8 / 4) :
    ∃ t < 2 ^ (r + 1), (3 ^ t * a) % (2 ^ (r + 3)) = b := by
  induction r generalizing b with
  | zero =>
    change b < 8 at hbM
    have h := Nat.mod_mul_right_mod a 2 4
    change a % 8 % 2 = a % 2 at h
    rw [Nat.mod_eq_of_lt hbM] at hab
    have ht : a % 8 = b ∨ (3 * (a % 8)) % 8 = b := by omega
    rcases ht with ht | ht
    · exact ⟨0, by decide, by simpa using ht⟩
    · refine ⟨1, by decide, ?_⟩
      change (3 * a) % 8 = b
      rw [Nat.mul_mod 3 a 8]
      exact ht
  | succ r ih =>
    let M := 2 ^ (r + 3)
    let P := 2 ^ (r + 1)
    change b < M * 2 at hbM
    change ∃ t < P * 2, (3 ^ t * a) % (M * 2) = b
    have hM : 0 < M := by dsimp [M]; positivity
    have h2 : b % M % 2 = b % 2 := Nat.mod_mul_left_mod b (2 ^ (r + 2)) 2
    have h8 : b % M % 8 = b % 8 := by
      dsimp [M]
      rw [pow_add]
      exact Nat.mod_mul_left_mod b (2 ^ r) 8
    obtain ⟨t, ht, hm⟩ := ih (b % M) (by rwa [h2]) (Nat.mod_lt _ hM) (by rwa [h8])
    let z := 3 ^ t * a
    let c := z % (M * 2)
    have hc : c < M * 2 := Nat.mod_lt _ (by omega)
    have hcM : c % M = b % M := (Nat.mod_mul_right_mod z M 2).trans hm
    by_cases hcb : c = b
    · exact ⟨t, by omega, hcb⟩
    have reduce (v : ℕ) (hv : v < M * 2) : v % M = if v < M then v else v - M := by
      split
      · exact Nat.mod_eq_of_lt ‹_›
      · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
    rw [reduce c hc, reduce b hbM] at hcM
    have htog : (c + M) % (M * 2) = b := by
      split at hcM <;> split at hcM
      · omega
      · exact Nat.mod_eq_of_lt (by omega) |>.trans (by omega)
      · rw [show c + M = b + M * 2 by omega, Nat.add_mod, Nat.mod_self, add_zero,
          Nat.mod_mod, Nat.mod_eq_of_lt hbM]
      · omega
    refine ⟨t + P, by omega, ?_⟩
    rw [add_comm t P, pow_add, mul_assoc]
    have h := ((three_pow_lift r).mul_right z).trans (odd_mul_lift (odd_pow_mul a t ha))
    change (3 ^ P * z) % (M * 2) = (z + M) % (M * 2) at h
    rw [h, ← Nat.mod_add_mod z (M * 2) M]
    exact htog

/-- The orbit of an odd residue is exactly its class: `1,3 mod 8` or `5,7 mod 8`. -/
theorem ternary_dyadic_cosets (k a b : ℕ) (hk : 3 ≤ k) (ha : a % 2 = 1)
    (hb : b % 2 = 1) (hbM : b < 2 ^ (k + 1)) :
    (∃ t < 2 ^ (k - 1), (3 ^ t * a) % (2 ^ (k + 1)) = b) ↔
      a % 8 / 4 = b % 8 / 4 := by
  obtain ⟨r, rfl⟩ : ∃ r : ℕ, k = r + 2 := ⟨k - 2, by omega⟩
  change (∃ t < 2 ^ (r + 1), (3 ^ t * a) % (2 ^ (r + 3)) = b) ↔ _
  constructor
  · rintro ⟨t, _, ht⟩
    have h := Nat.mod_mul_left_mod (3 ^ t * a) (2 ^ r) 8
    change (3 ^ t * a) % (2 ^ r * 2 ^ 3) % 8 = (3 ^ t * a) % 8 at h
    rw [← pow_add (2 : ℕ) r 3, ht] at h
    rw [h, three_pow_mul_class a t ha]
  · exact dyadic_orbit_reaches r a b ha hb hbM

/-- For each odd residue class modulo 8 grouped as above, every open third contains a member. -/
theorem ternary_dyadic_cosets_meet_thirds (k a d : ℕ) (hk : 3 ≤ k) (ha : a % 2 = 1)
    (hd : d < 3) :
    let M := 2 ^ (k + 1)
    ∃ b < M, b % 2 = 1 ∧ a % 8 / 4 = b % 8 / 4 ∧ d * M < 3 * b ∧ 3 * b < (d + 1) * M := by
  let H := 2 ^ (k - 3)
  have hH : 0 < H := by dsimp [H]; positivity
  have hm : 2 ^ (k + 1) = 16 * H := by
    conv_lhs => rw [show k + 1 = 4 + (k - 3) by omega, pow_add]
    rfl
  change ∃ b < 2 ^ (k + 1), b % 2 = 1 ∧ a % 8 / 4 = b % 8 / 4 ∧
    d * 2 ^ (k + 1) < 3 * b ∧ 3 * b < (d + 1) * 2 ^ (k + 1)
  rw [hm]
  have ha' : a % 8 / 4 < 2 := by omega
  interval_cases d <;> interval_cases h : a % 8 / 4
  · exact ⟨1, by omega, by decide, by omega, by omega, by omega⟩
  · exact ⟨5, by omega, by decide, by omega, by omega, by omega⟩
  · exact ⟨8 * H + 1, by omega, by omega, by omega, by omega, by omega⟩
  · exact ⟨8 * H - 1, by omega, by omega, by omega, by omega, by omega⟩
  · exact ⟨16 * H - 5, by omega, by omega, by omega, by omega, by omega⟩
  · exact ⟨16 * H - 1, by omega, by omega, by omega, by omega, by omega⟩

private theorem digit_of_scaled_cell {x : ℝ} {n t d l : ℕ} (hd : d < 3)
    (hl : (d : ℝ) + 3 * l ≤ (3 : ℝ) ^ (t + 1) * shift 3 x n)
    (hu : (3 : ℝ) ^ (t + 1) * shift 3 x n < (d : ℝ) + 3 * l + 1) :
    wordAt 3 1 x (n + t) = d := by
  let v := (3 : ℝ) ^ t * shift 3 x n
  have hl' : (d : ℝ) ≤ 3 * (v - l) := by dsimp [v]; rw [pow_succ] at hl; linarith
  have hu' : 3 * (v - l) < (d : ℝ) + 1 := by dsimp [v]; rw [pow_succ] at hu; linarith
  have hfr : Int.fract v = v - l := by
    apply Int.fract_eq_iff.mpr
    have hd' : (d : ℝ) ≤ 2 := by exact_mod_cast (show d ≤ 2 by omega)
    exact ⟨by linarith [Nat.cast_nonneg (α := ℝ) d], by linarith,
      (l : ℤ), by push_cast; ring⟩
  apply (word_bounds 1 x (n + t) d).mpr
  rw [shift_add_of_fract, pow_one]
  change (d : ℝ) ≤ 3 * Int.fract v ∧ 3 * Int.fract v < (d : ℝ) + 1
  rw [hfr]
  exact ⟨hl', hu'⟩

/-- A word of `2^(k-1)` ones in `2^k*x` forces every digit in the aligned window of `x`. -/
theorem ternary_pow2_ones_full_alphabet (k : ℕ) (hk : 3 ≤ k) (x : ℝ) (n : ℕ)
    (h : wordAt 3 (2 ^ (k - 1)) ((2 : ℝ) ^ k * x) n = (3 ^ (2 ^ (k - 1)) - 1) / 2) :
    ∀ d < 3, ∃ t < 2 ^ (k - 1), wordAt 3 1 x (n + t) = d := by
  intro d hd
  let B : ℕ := 2 ^ k
  let M : ℕ := 2 ^ (k + 1)
  let P : ℕ := 2 ^ (k - 1)
  let Q : ℕ := 3 ^ P
  let W := (Q - 1) / 2
  let y := shift 3 x n
  let j := ⌊(B : ℝ) * y⌋₊
  let a := 2 * j + 1
  have ha : a % 2 = 1 := by dsimp [a]; omega
  have hM : (0 : ℝ) < M := by dsimp [M]; positivity
  have hM' : (M : ℝ) = 2 * (B : ℝ) := by dsimp [M, B]; push_cast; rw [pow_succ]; ring
  have hQ : 3 ^ P % 2 = 1 := by simpa using odd_pow_mul 1 P (by decide)
  have hW : (Q : ℝ) = 2 * (W : ℝ) + 1 := by
    have hn : 3 ^ P = 2 * ((3 ^ P - 1) / 2) + 1 := by
      have hdiv := Nat.mod_add_div (3 ^ P) 2
      rw [hQ] at hdiv
      omega
    change ((3 ^ P : ℕ) : ℝ) = 2 * ((((3 ^ P - 1) / 2 : ℕ) : ℝ)) + 1
    exact_mod_cast hn
  have hf : Int.fract ((B : ℝ) * y) = (B : ℝ) * y - (j : ℝ) := by
    unfold Int.fract
    rw [← Int.natCast_floor_eq_floor (mul_nonneg (by positivity) (shift_mem 3 x n).1)]
    simp [j, y]
  have h' : wordAt 3 P ((B : ℝ) * x) n = W := by simpa [B, P, W, Q] using h
  have hh := (word_bounds P _ n W).mp h'
  rw [shift_nat_mul, ← show (Q : ℝ) = (3 : ℝ) ^ P by simp [Q], hf] at hh
  let e : ℝ := (M : ℝ) * y - a
  have ⟨he₁, he₂⟩ : -(1 : ℝ) ≤ (Q : ℝ) * e ∧ (Q : ℝ) * e < 1 := by
    dsimp [e, a]
    push_cast
    rw [hM']
    constructor <;> nlinarith only [hh.1, hh.2, hW]
  obtain ⟨b, hbM, hb, hab, hlow, hhigh⟩ := ternary_dyadic_cosets_meet_thirds k a d hk ha hd
  obtain ⟨t, ht, htmod⟩ := (ternary_dyadic_cosets k a b hk ha hb hbM).mpr hab
  refine ⟨t, ht, ?_⟩
  let l := (3 ^ t * a) / M
  have heq : (3 : ℝ) ^ t * (a : ℝ) = (b : ℝ) + (M : ℝ) * (l : ℝ) := by
    have hn := Nat.mod_add_div (3 ^ t * a) M
    change (3 ^ t * a) % M = b at htmod
    rw [htmod] at hn
    exact_mod_cast hn.symm
  have hpow : (3 : ℝ) ^ (t + 1) ≤ (Q : ℝ) := by
    dsimp [Q]
    rw [Nat.cast_pow]
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  have hpos : (0 : ℝ) ≤ (3 : ℝ) ^ (t + 1) := by positivity
  have he' : -(1 : ℝ) ≤ (3 : ℝ) ^ (t + 1) * e ∧ (3 : ℝ) ^ (t + 1) * e < 1 := by
    by_cases hn : 0 ≤ e
    · exact ⟨by linarith only [mul_nonneg hpos hn], (mul_le_mul_of_nonneg_right hpow hn).trans_lt he₂⟩
    · have hneg := le_of_not_ge hn
      exact ⟨he₁.trans (mul_le_mul_of_nonpos_right hpow hneg),
        by linarith only [mul_nonpos_of_nonneg_of_nonpos hpos hneg]⟩
  have hlow' : (d : ℝ) * (M : ℝ) + 1 ≤ 3 * (b : ℝ) := by
    exact_mod_cast (show d * M + 1 ≤ 3 * b by exact hlow)
  have hhigh' : 3 * (b : ℝ) + 1 ≤ ((d : ℝ) + 1) * (M : ℝ) := by
    exact_mod_cast (show 3 * b + 1 ≤ (d + 1) * M by exact hhigh)
  apply digit_of_scaled_cell (l := l) hd
  · apply le_of_mul_le_mul_left _ hM
    rw [pow_succ] at he' ⊢
    dsimp only [e] at he'
    nlinarith only [he'.1, hlow', congrArg (fun w : ℝ => 3 * w) heq]
  · apply lt_of_mul_lt_mul_left _ hM.le
    rw [pow_succ] at he' ⊢
    dsimp only [e] at he'
    nlinarith only [he'.2, hhigh', congrArg (fun w : ℝ => 3 * w) heq]

/-- The `k = 3` case: `1111` in `8*x` forces every digit in the aligned four places. -/
theorem ternary_eight_1111_full_alphabet (x : ℝ) (n : ℕ) (h : wordAt 3 4 (8 * x) n = 40) :
    ∀ d < 3, ∃ t < 4, wordAt 3 1 x (n + t) = d := by
  apply ternary_pow2_ones_full_alphabet 3 (by decide) x n
  norm_num
  exact h

/-- The `1111` trigger really occurs, for example at the first digit of `8*(1/16)`. -/
theorem ternary_eight_1111_witness : wordAt 3 4 (8 * ((1 : ℝ) / 16)) 0 = 40 := by
  apply (word_bounds 4 _ 0 40).mpr
  norm_num [shift, show Int.fract ((1 : ℝ) / 2) = 1 / 2 from Int.fract_eq_self.mpr (by norm_num)]

private theorem eight_111_finite :
    ∀ j : Fin 8, ∀ e : Fin 3, ∀ d : Fin 3,
      let w := (243 * j.val + 117) / 8 + e.val
      243 * j.val + 117 < 8 * (w + 1) → 8 * w < 243 * j.val + 126 →
      ∃ t : Fin 5, w / 3 ^ (5 - (t.val + 1)) % 3 = d.val := by decide

/-- In `8*x` already the shorter word `111` forces all three digits in `x` within five places. -/
theorem ternary_eight_111_full_alphabet (x : ℝ) (n : ℕ) (h : wordAt 3 3 (8 * x) n = 13) :
    ∀ d < 3, ∃ t < 5, wordAt 3 1 x (n + t) = d := by
  intro d hd
  let y := shift 3 x n
  let j := ⌊8 * y⌋₊
  let w := wordAt 3 5 x n
  have hy : 0 ≤ y ∧ y < 1 := shift_mem 3 x n
  have hnonneg : 0 ≤ 8 * y := mul_nonneg (by norm_num) hy.1
  have hj : j < 8 := (Nat.floor_lt hnonneg).mpr (by norm_num; linarith [hy.2])
  have hfr : Int.fract (8 * y) = 8 * y - (j : ℝ) := by
    rw [Int.fract, ← Int.natCast_floor_eq_floor hnonneg, Int.cast_natCast]
  have hB := (word_bounds 3 _ n 13).mp h
  rw [show shift 3 (8 * x) n = Int.fract (8 * y) from shift_nat_mul 8 x n, hfr] at hB
  have hW := (word_bounds 5 x n w).mp rfl
  change (w : ℝ) ≤ (3 : ℝ) ^ 5 * y ∧ (3 : ℝ) ^ 5 * y < (w : ℝ) + 1 at hW
  norm_num at hB hW
  have hl : 243 * j + 117 < 8 * (w + 1) := by
    exact_mod_cast (show (243 : ℝ) * j + 117 < 8 * ((w : ℝ) + 1) by linarith only [hB.1, hW.2])
  have hu : 8 * w < 243 * j + 126 := by
    exact_mod_cast (show (8 : ℝ) * w < 243 * (j : ℝ) + 126 by linarith only [hB.2, hW.1])
  let q := (243 * j + 117) / 8
  have hqw : q ≤ w := by dsimp [q]; omega
  let e := w - q
  have he : e < 3 := by dsimp [e, q]; omega
  have hw : q + e = w := by dsimp only [e]; omega
  have hf := eight_111_finite ⟨j, hj⟩ ⟨e, he⟩ ⟨d, hd⟩
  change 243 * j + 117 < 8 * (q + e + 1) → 8 * (q + e) < 243 * j + 126 →
    ∃ t : Fin 5, (q + e) / 3 ^ (5 - (t.val + 1)) % 3 = d at hf
  rw [hw] at hf
  obtain ⟨t, ht⟩ := hf hl hu
  exact ⟨t.val, t.isLt, (digit_of_word x n 5 t.val t.isLt).trans ht⟩

/-- `11` does not force the full alphabet in `8*x`: the native expansion `0.2002₃`
has no digit 1 anywhere. The same witness also starts with `1` in its companion. -/
theorem ternary_eight_11_counterexample :
    wordAt 3 1 (8 * ((56 : ℝ) / 81)) 0 = 1 ∧ wordAt 3 2 (8 * ((56 : ℝ) / 81)) 0 = 4 ∧
      ∀ n : ℕ, wordAt 3 1 ((56 : ℝ) / 81) n ≠ 1 := by
  let x : ℝ := 56 / 81
  have hf : shift 3 (8 * x) 0 = 43 / 81 := by
    unfold shift
    apply Int.fract_eq_iff.mpr
    refine ⟨by norm_num, by norm_num, 5, ?_⟩
    norm_num [x]
  have ht : wordAt 3 2 (8 * x) 0 = 4 := by
    apply (word_bounds 2 _ 0 4).mpr
    rw [hf]
    norm_num
  have ht' : wordAt 3 1 (8 * x) 0 = 1 := by
    rw [LambertDisjunctivity.wordAt_prefix (b := 3) (by decide) (8 * x) 0 1 1, ht]
    decide
  refine ⟨ht', ht, fun n => ?_⟩
  change wordAt 3 1 x n ≠ 1
  by_cases hn : n < 4
  · have hx : wordAt 3 4 x 0 = 56 := by
      apply (word_bounds 4 x 0 56).mpr
      have hfr : shift 3 x 0 = x := by
        unfold shift
        rw [pow_zero, one_mul]
        exact Int.fract_eq_self.mpr (by norm_num [x])
      rw [hfr]
      norm_num [x]
    have hd := digit_of_word x 0 4 n hn
    rw [zero_add, hx] at hd
    rw [hd]
    interval_cases n <;> decide
  · obtain ⟨t, rfl⟩ : ∃ t : ℕ, n = 4 + t := ⟨n - 4, by omega⟩
    have he : (3 : ℝ) ^ (4 + t) * x = ((56 * 3 ^ t : ℕ) : ℝ) := by
      push_cast
      rw [pow_add]
      norm_num [x]
      ring
    change ⌊(3 : ℝ) ^ 1 * Int.fract ((3 : ℝ) ^ (4 + t) * x)⌋₊ ≠ 1
    rw [he, Int.fract_natCast]
    simp

private theorem eight_goldenRatio : 8 * goldenRatio = 4 * Real.sqrt 5 + ((4 : ℤ) : ℝ) := by
  unfold goldenRatio
  push_cast
  ring

private theorem eight_sqrt_two : 8 * Real.sqrt 2 = Real.sqrt 128 := by
  rw [show (128 : ℝ) = 64 * 2 by norm_num, Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 64)]
  norm_num

/-- A `1111` in the √5 companion forces all aligned digits in the golden ratio. -/
theorem ternary_1111_full_alphabet_goldenRatio (n : ℕ)
    (h : wordAt 3 4 (4 * Real.sqrt 5) n = 40) :
    ∀ d < 3, ∃ t < 4, wordAt 3 1 goldenRatio (n + t) = d :=
  ternary_eight_1111_full_alphabet goldenRatio n (by rwa [eight_goldenRatio, wordAt_translate_int])

/-- A `1111` in √128 forces all aligned digits in √2. -/
theorem ternary_1111_full_alphabet_sqrt_two (n : ℕ) (h : wordAt 3 4 (Real.sqrt 128) n = 40) :
    ∀ d < 3, ∃ t < 4, wordAt 3 1 (Real.sqrt 2) (n + t) = d :=
  ternary_eight_1111_full_alphabet (Real.sqrt 2) n (by rwa [eight_sqrt_two])

/-- A `111` in the √5 companion forces all three digits in the five-place window of the golden ratio. -/
theorem ternary_111_full_alphabet_goldenRatio (n : ℕ)
    (h : wordAt 3 3 (4 * Real.sqrt 5) n = 13) :
    ∀ d < 3, ∃ t < 5, wordAt 3 1 goldenRatio (n + t) = d :=
  ternary_eight_111_full_alphabet goldenRatio n (by rwa [eight_goldenRatio, wordAt_translate_int])

/-- A `111` in √128 forces all three digits in the five-place window of √2. -/
theorem ternary_111_full_alphabet_sqrt_two (n : ℕ) (h : wordAt 3 3 (Real.sqrt 128) n = 13) :
    ∀ d < 3, ∃ t < 5, wordAt 3 1 (Real.sqrt 2) (n + t) = d :=
  ternary_eight_111_full_alphabet (Real.sqrt 2) n (by rwa [eight_sqrt_two])

private theorem sqrt_five_bounds_of_squares {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hl : a ^ 2 ≤ 5) (hu : 5 < b ^ 2) : a ≤ Real.sqrt 5 ∧ Real.sqrt 5 < b := by
  have hs : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hp := Real.sqrt_nonneg 5
  exact ⟨(sq_le_sq₀ ha hp).mp (by rwa [hs]), (sq_lt_sq₀ hp hb).mp (by rwa [hs])⟩

/-- An occurrence in a genuine quadratic companion, at start `n = 2`. -/
theorem ternary_1111_goldenRatio_witness : wordAt 3 4 (4 * Real.sqrt 5) 2 = 40 := by
  have ⟨hl, hu⟩ := sqrt_five_bounds_of_squares (a := 6520 / 2916) (b := 6521 / 2916)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have hf : shift 3 (4 * Real.sqrt 5) 2 = 36 * Real.sqrt 5 - 80 := by
    change Int.fract ((3 : ℝ) ^ 2 * (4 * Real.sqrt 5)) = _
    rw [show (3 : ℝ) ^ 2 * (4 * Real.sqrt 5) = 36 * Real.sqrt 5 by ring]
    exact Int.fract_eq_iff.mpr ⟨by linarith, by linarith, 80, by norm_num⟩
  apply (word_bounds 4 _ 2 40).mpr
  rw [hf]
  constructor <;> norm_num <;> linarith

/-! ## An every-cut square-residue test for √5 -/

/-- The nonnegative integer prefix of √5 at the cut after `m` ternary digits. -/
noncomputable def sqrtFivePrefix (m : ℕ) : ℕ := ⌊(3 : ℝ) ^ m * Real.sqrt 5⌋₊

/-- The square of the prefix reduced modulo `3^m`, and divided by `3^m`. -/
noncomputable def sqrtFiveSquareResidue (m : ℕ) : ℝ :=
  ((sqrtFivePrefix m ^ 2 % (3 ^ m : ℕ) : ℕ) : ℝ) / ((3 ^ m : ℕ) : ℝ)

/-- At any cut `m ≥ 4`, the closed residue interval `[4/81, 1/2]` forces a middle
digit in the next two places. No hypothesis on the preceding or first following digit is used. -/
theorem ternary_sqrt_five_square_residue (m : ℕ) (hm : 4 ≤ m)
    (hl : 4 / 81 ≤ sqrtFiveSquareResidue m) (hu : sqrtFiveSquareResidue m ≤ 1 / 2) :
    wordAt 3 1 (Real.sqrt 5) m = 1 ∨ wordAt 3 1 (Real.sqrt 5) (m + 1) = 1 := by
  by_contra! houter
  let x := Real.sqrt 5
  let H : ℕ := 3 ^ m
  let h : ℝ := H
  let p := sqrtFivePrefix m
  let v := shift 3 x m
  let D := 2 * x
  let j := wordAt 3 2 x m
  have hj : j < 9 := by simpa [j] using wordAt_lt (b := 3) (by decide) 2 x m
  have h₀ := digit_of_word x m 2 0 (by decide)
  have h₁ := digit_of_word x m 2 1 (by decide)
  change wordAt 3 1 x m = (j / 3) % 3 at h₀
  change wordAt 3 1 x (m + 1) = j / 1 % 3 at h₁
  rw [Nat.div_one] at h₁
  change wordAt 3 1 x m ≠ 1 ∧ wordAt 3 1 x (m + 1) ≠ 1 at houter
  have hj' : j % 2 = 0 := by omega
  have hjle : (j : ℝ) ≤ 8 := by exact_mod_cast (show j ≤ 8 by omega)
  have heven : (j : ℝ) = 2 * ((j / 2 : ℕ) : ℝ) := by
    exact_mod_cast (show j = 2 * (j / 2) by omega)
  have hv := shift_mem 3 x m
  have hb := (word_bounds 2 x m j).mp rfl
  change (j : ℝ) ≤ (3 : ℝ) ^ 2 * v ∧ (3 : ℝ) ^ 2 * v < (j : ℝ) + 1 at hb
  norm_num at hb
  have hH : (81 : ℝ) ≤ h := by
    dsimp [h, H]
    exact_mod_cast (show 81 ≤ 3 ^ m from Nat.pow_le_pow_right (by decide : 0 < 3) hm)
  have hh : 0 < h := by linarith
  have hx : 0 ≤ x := Real.sqrt_nonneg _
  have hs : x ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hD₁ : (447 / 100 : ℝ) ≤ D := by
    have hsq : (447 / 200 : ℝ) ^ 2 ≤ x ^ 2 := by rw [hs]; norm_num
    have := (sq_le_sq₀ (by norm_num) hx).mp hsq
    dsimp [D]; linarith
  have hD₂ : D < (9 / 2 : ℝ) := by
    have hsq : x ^ 2 < (9 / 4 : ℝ) ^ 2 := by rw [hs]; norm_num
    have := (sq_lt_sq₀ hx (by norm_num)).mp hsq
    dsimp [D]; linarith
  have hvsq : v ^ 2 ≤ 1 := by
    change 0 ≤ v ∧ v < 1 at hv
    nlinarith only [hv.2, mul_nonneg hv.1 (sub_nonneg.mpr hv.2.le)]
  have he : v ^ 2 / h ≤ 1 / 81 := (div_le_iff₀ hh).mpr (by linarith)
  let w := D * v - v ^ 2 / h
  have hw₁ : -(4 / 81 : ℝ) < w - ((j / 2 : ℕ) : ℝ) := by
    have hmul : (447 / 100 : ℝ) * ((j : ℝ) / 9) ≤ D * v :=
      (mul_le_mul_of_nonneg_left (by linarith only [hb.1])
        (by norm_num : (0 : ℝ) ≤ 447 / 100)).trans
          (mul_le_mul_of_nonneg_right hD₁ hv.1)
    dsimp [w]
    linarith only [hmul, he, hjle, heven]
  have hw₂ : w - ((j / 2 : ℕ) : ℝ) < 1 / 2 := by
    have hmul : D * v < (9 / 2 : ℝ) * (((j : ℝ) + 1) / 9) :=
      (mul_le_mul_of_nonneg_right hD₂.le hv.1).trans_lt
        (mul_lt_mul_of_pos_left (by linarith only [hb.2]) (by norm_num : (0 : ℝ) < 9 / 2))
    dsimp [w]
    linarith only [hmul, heven, div_nonneg (sq_nonneg v) hh.le]
  have hpos : (0 : ℝ) ≤ h * x := mul_nonneg hh.le hx
  have hp : (p : ℝ) = h * x - v := by
    have hhx : h * x = (3 : ℝ) ^ m * x := by simp [h, H]
    change (↑(sqrtFivePrefix m) : ℝ) = h * x - Int.fract ((3 : ℝ) ^ m * x)
    rw [← hhx, Int.fract]
    unfold sqrtFivePrefix
    change (↑⌊(3 : ℝ) ^ m * x⌋₊ : ℝ) = _
    rw [← hhx, ← Int.cast_natCast, Int.natCast_floor_eq_floor hpos]
    ring
  have hsq : (p : ℝ) ^ 2 + h * (D * v) - v ^ 2 = 5 * h ^ 2 := by
    rw [hp]
    dsimp [D]
    linear_combination h ^ 2 * hs
  let u := p ^ 2 / H
  let b := p ^ 2 % H
  have hmod : (p : ℝ) ^ 2 = (b : ℝ) + h * (u : ℝ) := by
    dsimp only [h, b, u]
    exact_mod_cast (Nat.mod_add_div (p ^ 2) H).symm
  have hwr : w + sqrtFiveSquareResidue m = 5 * h - (u : ℝ) := calc
    _ = (h * (D * v) - v ^ 2 + (b : ℝ)) / h := by
      change D * v - v ^ 2 / h + (b : ℝ) / h = _
      field_simp
    _ = (5 * h ^ 2 - h * (u : ℝ)) / h := by congr 1; linarith only [hsq, hmod]
    _ = _ := by field_simp
  let z : ℤ := 5 * (H : ℤ) - (u : ℤ) - ((j / 2 : ℕ) : ℤ)
  have hz : (z : ℝ) = w - ((j / 2 : ℕ) : ℝ) + sqrtFiveSquareResidue m := by
    dsimp only [z]; push_cast
    change 5 * h - (u : ℝ) - ((j / 2 : ℕ) : ℝ) = _
    linarith only [hwr]
  have hz₀ : (0 : ℤ) < z := by exact_mod_cast (show (0 : ℝ) < z by linarith only [hz, hl, hw₁])
  have hz₁ : z < (1 : ℤ) := by exact_mod_cast (show (z : ℝ) < 1 by linarith only [hz, hu, hw₂])
  omega

private theorem sqrtFivePrefix_eq_of_squares {m p : ℕ}
    (hl : p ^ 2 ≤ 5 * (3 ^ m) ^ 2) (hu : 5 * (3 ^ m) ^ 2 < (p + 1) ^ 2) :
    sqrtFivePrefix m = p := by
  unfold sqrtFivePrefix
  apply (Nat.floor_eq_iff (by positivity)).mpr
  have hh : ((3 : ℝ) ^ m * Real.sqrt 5) ^ 2 = 5 * ((3 : ℝ) ^ m) ^ 2 := by
    rw [mul_pow, Real.sq_sqrt (by norm_num), mul_comm]
  constructor
  · apply (sq_le_sq₀ (by positivity) (by positivity)).mp
    rw [hh]
    exact_mod_cast hl
  · apply (sq_lt_sq₀ (by positivity) (by positivity)).mp
    rw [hh]
    exact_mod_cast hu

/-- A genuine cut in the interval, with the first following digit equal to 2. -/
theorem ternary_sqrt_five_square_residue_at_eight :
    sqrtFiveSquareResidue 8 = 1539 / 6561 ∧
      wordAt 3 1 (Real.sqrt 5) 8 = 2 ∧ wordAt 3 1 (Real.sqrt 5) 9 = 1 := by
  have h₈ : sqrtFivePrefix 8 = 14670 := sqrtFivePrefix_eq_of_squares (by decide) (by decide)
  have h₉ : sqrtFivePrefix 9 = 44012 := sqrtFivePrefix_eq_of_squares (by decide) (by decide)
  have hr : sqrtFiveSquareResidue 8 = 1539 / 6561 := by
    unfold sqrtFiveSquareResidue
    rw [h₈]
    norm_num
  have hd : wordAt 3 1 (Real.sqrt 5) 8 = 2 := by
    have he (m : ℕ) : ternaryPrefix (Real.sqrt 5) m = (sqrtFivePrefix m : ℤ) := by
      unfold ternaryPrefix sqrtFivePrefix
      exact (Int.natCast_floor_eq_floor (by positivity)).symm
    have hw := ternary_word_eq_prefix_sub (Real.sqrt 5) 8
    rw [show (8 : ℕ) + 1 = 9 by decide, he, he, h₈, h₉] at hw
    norm_num at hw
    exact_mod_cast hw
  obtain h | h := ternary_sqrt_five_square_residue 8 (by decide)
    (by rw [hr]; norm_num) (by rw [hr]; norm_num)
  · omega
  · exact ⟨hr, hd, h⟩

/-! ## Carry states and recurrence below the half-circle threshold -/

/-- In the terminating convention, equality at `1/2` belongs to carry state 1. -/
theorem ternary_doubleCarry_half_iff (y : ℝ) (n : ℕ) :
    (ternaryDoubleCarry y n = 0 ↔ shift 3 y n < 1 / 2) ∧
      (ternaryDoubleCarry y n = 1 ↔ 1 / 2 ≤ shift 3 y n) := by
  have h := shift_mem 3 y n
  rw [doubleCarry_eq_floor]
  constructor <;> rw [Int.floor_eq_iff] <;> push_cast <;>
    constructor <;> intro ha <;> (try obtain ⟨_, _⟩ := ha) <;> (try constructor) <;> linarith [h.1, h.2]

private theorem frequently_switch {p : ℕ → Prop} (hp : ∃ᶠ n in atTop, p n)
    (hn : ∃ᶠ n in atTop, ¬ p n) : ∃ᶠ n in atTop, p n ∧ ¬ p (n + 1) := by
  rw [frequently_atTop] at hp hn ⊢
  intro K
  obtain ⟨i, hi, hpi⟩ := hp K
  by_contra! hh
  have hstay (j : ℕ) (hij : i ≤ j) : p j := by
    induction j, hij using Nat.le_induction with
    | base => exact hpi
    | succ j hij ih => exact hh j (hi.trans hij) ih
  obtain ⟨j, hj, hnj⟩ := hn i
  exact hnj (hstay j hj)

/-- Infinite visits to both halves force both flip directions, both original outer
digits, and the doubled middle digit to recur at arbitrarily late positions. -/
theorem ternary_recurrence_of_half_visits (y : ℝ)
    (h₀ : ∃ᶠ n : ℕ in atTop, shift 3 y n < 1 / 2)
    (h₁ : ∃ᶠ n : ℕ in atTop, 1 / 2 ≤ shift 3 y n) :
    (∃ᶠ n : ℕ in atTop, ternaryDoubleCarry y n = 0 ∧ ternaryDoubleCarry y (n + 1) = 1) ∧
    (∃ᶠ n : ℕ in atTop, ternaryDoubleCarry y n = 1 ∧ ternaryDoubleCarry y (n + 1) = 0) ∧
    TernaryRecurs y 0 ∧ TernaryRecurs y 2 ∧ TernaryRecurs (2 * y) 1 := by
  have hnot : ∃ᶠ n : ℕ in atTop, ¬ shift 3 y n < 1 / 2 := h₁.mono fun _ => not_lt_of_ge
  have hup : ∃ᶠ n : ℕ in atTop, ternaryDoubleCarry y n = 0 ∧ ternaryDoubleCarry y (n + 1) = 1 :=
    (frequently_switch h₀ hnot).mono fun n hn =>
    ⟨(ternary_doubleCarry_half_iff y n).1.mpr hn.1,
      (ternary_doubleCarry_half_iff y (n + 1)).2.mpr (le_of_not_gt hn.2)⟩
  have hdown : ∃ᶠ n : ℕ in atTop, ternaryDoubleCarry y n = 1 ∧ ternaryDoubleCarry y (n + 1) = 0 :=
    (frequently_switch hnot (h₀.mono fun _ => not_not_intro)).mono fun n hn =>
    ⟨(ternary_doubleCarry_half_iff y n).2.mpr (le_of_not_gt hn.1),
      (ternary_doubleCarry_half_iff y (n + 1)).1.mpr (not_not.mp hn.2)⟩
  have hcomp : TernaryRecurs (2 * y) 1 := by
    intro K
    obtain ⟨n, hn, ha, hc⟩ := frequently_atTop.mp hup K
    refine ⟨n, hn, ?_⟩
    rcases carry_cases y n with h | h | h
    · exact h.2.2.2
    · omega
    · omega
  have hout := (ternary_outer_recurrence_iff y).mpr hcomp
  exact ⟨hup, hdown, hout.1, hout.2, hcomp⟩

private theorem interval_density_of_disc_le (y θ a c : ℝ)
    (ha : 0 ≤ a) (hac : a < c) (hc : c ≤ 1)
    (h : ∃ᶠ N : ℕ in atTop, radixDiscrepancy 3 y N ≤ θ) :
    (c - a) - θ ≤ limsup (frequency (shift 3 y) a c) atTop := by
  apply le_limsup_of_frequently_le _ (isBoundedUnder_of_eventually_le
    (.of_forall fun N => (frequency_bounds (shift 3 y) a c N).2))
  apply h.mono
  intro N hN
  have hb := interval_le_sampleDisc (shift 3 y) N ha hac hc
  rw [← radixDiscrepancy_eq_sampleDisc] at hb
  linarith only [hN, (neg_abs_le (frequency (shift 3 y) a c N - (c - a))).trans' (neg_le_neg hb)]

/-- A fixed discrepancy bound on arbitrarily long prefixes gives each carry state
upper visiting density at least `1/2 - θ`. -/
theorem ternary_carry_state_density (y θ : ℝ)
    (h : ∃ᶠ N : ℕ in atTop, radixDiscrepancy 3 y N ≤ θ) :
    1 / 2 - θ ≤ limsup (frequency (shift 3 y) 0 (1 / 2)) atTop ∧
    1 / 2 - θ ≤ limsup (frequency (shift 3 y) (1 / 2) 1) atTop := by
  constructor
  · simpa only [sub_zero] using interval_density_of_disc_le y θ 0 (1 / 2) (by norm_num)
      (by norm_num) (by norm_num) h
  · simpa only [show (1 : ℝ) - 1 / 2 = 1 / 2 by norm_num] using
      interval_density_of_disc_le y θ (1 / 2) 1 (by norm_num) (by norm_num) le_rfl h

private theorem frequently_mem_of_positive_density (u : ℕ → ℝ) (a c : ℝ)
    (h : 0 < limsup (frequency u a c) atTop) : ∃ᶠ n : ℕ in atTop, a ≤ u n ∧ u n < c := by
  classical
  rw [frequently_atTop]
  by_contra! hh
  obtain ⟨K, hK⟩ := hh
  obtain ⟨δ, hδ, hδ'⟩ := exists_between h
  have hf := frequently_lt_of_lt_limsup
    (isCoboundedUnder_le_of_le atTop (x := 0) (fun N => (frequency_bounds u a c N).1)) hδ'
  obtain ⟨L, hL⟩ := exists_nat_gt ((K : ℝ) / δ)
  obtain ⟨N, hN, hfN⟩ := frequently_atTop.mp hf (L + 1)
  have hN₀ : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hNL : (L : ℝ) ≤ N := by exact_mod_cast (show L ≤ N by omega)
  have hsmall : (K : ℝ) < δ * (N : ℝ) := by
    have hh := (div_lt_iff₀ hδ).mp (hL.trans_le hNL)
    linarith only [hh]
  let S := (range N).filter (fun n => a ≤ u n ∧ u n < c)
  have hS : S ⊆ range K := by
    intro n hn
    apply mem_range.mpr
    have hs := (mem_filter.mp hn).2
    exact lt_of_not_ge (fun hn' => (not_lt_of_ge (hK n hn' hs.1)) hs.2)
  have hcard : (S.card : ℝ) ≤ K := by exact_mod_cast (card_le_card hS).trans_eq (card_range K)
  change δ < (S.card : ℝ) / N at hfN
  linarith only [(lt_div_iff₀ hN₀).mp hfN, hcard, hsmall]

/-- A lower limiting extreme discrepancy strictly below `1/2` gives positive
upper visiting density for each carry state. -/
theorem ternary_carry_state_density_of_disc_lt_half (y : ℝ)
    (h : liminf (radixDiscrepancy 3 y) atTop < 1 / 2) :
    0 < limsup (frequency (shift 3 y) 0 (1 / 2)) atTop ∧
    0 < limsup (frequency (shift 3 y) (1 / 2) 1) atTop := by
  obtain ⟨θ, hθ, hθ'⟩ := exists_between h
  have hbounded := isBoundedUnder_of_eventually_le (f := atTop)
    (.of_forall fun N => sampleDisc_le_one (shift 3 y) N)
  have hf := frequently_lt_of_liminf_lt (u := radixDiscrepancy 3 y)
    hbounded.isCoboundedUnder_ge hθ
  obtain ⟨h₀, h₁⟩ := ternary_carry_state_density y θ (hf.mono fun _ hN => hN.le)
  have hmargin : 0 < (1 / 2 : ℝ) - θ := sub_pos.mpr hθ'
  exact ⟨hmargin.trans_le h₀, hmargin.trans_le h₁⟩

/-- Below the half-circle discrepancy threshold both flips recur, so 0 and 2
recur in `y`, and 1 recurs in its double. -/
theorem ternary_outer_recurrence_of_disc_lt_half (y : ℝ)
    (h : liminf (radixDiscrepancy 3 y) atTop < 1 / 2) :
    (∃ᶠ n : ℕ in atTop, ternaryDoubleCarry y n = 0 ∧ ternaryDoubleCarry y (n + 1) = 1) ∧
    (∃ᶠ n : ℕ in atTop, ternaryDoubleCarry y n = 1 ∧ ternaryDoubleCarry y (n + 1) = 0) ∧
    TernaryRecurs y 0 ∧ TernaryRecurs y 2 ∧ TernaryRecurs (2 * y) 1 := by
  obtain ⟨h₀, h₁⟩ := ternary_carry_state_density_of_disc_lt_half y h
  exact ternary_recurrence_of_half_visits y
    ((frequently_mem_of_positive_density _ _ _ h₀).mono (fun _ hn => hn.2))
    ((frequently_mem_of_positive_density _ _ _ h₁).mono (fun _ hn => hn.1))

end NormalityChecker.Phase57TernaryCarry
