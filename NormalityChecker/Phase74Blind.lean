module

public import NormalityChecker.Phase72Parity

@[expose] public section

open NormalityChecker

/-!
# Odd Pell rows, their doubles, and exact floor parities

This uses an independent Pell recursion. Only `F`, `trit` and `flip_iff`
are taken from the Phase 72 parity theorem.
-/

set_option autoImplicit false
open NormalityChecker.Phase72Parity

namespace NormalityChecker.Phase74Blind

def pell : ℕ → ℕ × ℕ
  | 0 => (1, 0)
  | n + 1 => ((pell n).1 + 2 * (pell n).2, (pell n).1 + (pell n).2)

def p (n : ℕ) : ℕ := (pell n).1
def q (n : ℕ) : ℕ := (pell n).2
def P (n : ℕ) : ℕ := p n * q n
def A (n : ℕ) : ℕ := p n ^ 2 + 2 * q n ^ 2

lemma p_succ (n : ℕ) : p (n + 1) = p n + 2 * q n := rfl
lemma q_succ (n : ℕ) : q (n + 1) = p n + q n := rfl

theorem norm (n : ℕ) : (p n : ℤ) ^ 2 - 2 * (q n : ℤ) ^ 2 = (-1) ^ n := by
  induction n with
  | zero => simp [p, q, pell]
  | succ n ih =>
    rw [p_succ, q_succ, pow_succ]
    push_cast
    linear_combination (-1 : ℤ) * ih

theorem A_sq (n : ℕ) : A n ^ 2 = 8 * P n ^ 2 + 1 := by
  have hs : ((-1 : ℤ) ^ n) ^ 2 = 1 := by
    rw [← pow_mul, mul_comm, pow_mul, neg_one_sq, one_pow]
  have h : ((A n : ℕ) : ℤ) ^ 2 = 8 * ((P n : ℕ) : ℤ) ^ 2 + 1 := by
    simp only [A, P]
    push_cast
    linear_combination ((p n : ℤ) ^ 2 - 2 * (q n : ℤ) ^ 2 + (-1) ^ n) * norm n + hs
  exact_mod_cast h

theorem add_formula (m n : ℕ) :
    p (m + n) = p m * p n + 2 * q m * q n ∧ q (m + n) = p m * q n + q m * p n := by
  induction n with
  | zero => simp [p, q, pell]
  | succ n ih =>
    rw [← add_assoc]
    simp only [p_succ, q_succ]
    rw [ih.1, ih.2]
    constructor <;> ring

/-- The doubled row: `p_{2n} = A_n` and `q_{2n} = 2 P_n`. -/
theorem doubling (n : ℕ) : p (2 * n) = A n ∧ q (2 * n) = 2 * P n := by
  have h := add_formula n n
  rw [two_mul]
  refine ⟨by rw [h.1, A]; ring, by rw [h.2, P]; ring⟩

/-- The exact square of the doubled product. -/
theorem P_double_sq (n : ℕ) : P (2 * n) ^ 2 = 32 * P n ^ 4 + 4 * P n ^ 2 := by
  have hd := doubling n
  have ha := A_sq n
  rw [P, hd.1, hd.2]
  calc (A n * (2 * P n)) ^ 2 = 4 * P n ^ 2 * A n ^ 2 := by ring
    _ = 32 * P n ^ 4 + 4 * P n ^ 2 := by rw [ha]; ring

theorem parity (n : ℕ) : p n % 2 = 1 ∧ q n % 2 = n % 2 := by
  induction n with
  | zero => simp [p, q, pell]
  | succ n ih => rw [p_succ, q_succ]; omega

theorem period_mod3 (n : ℕ) : p (n + 8) % 3 = p n % 3 ∧ q (n + 8) % 3 = q n % 3 := by
  have h := add_formula n 8
  rw [show p 8 = 577 by rfl, show q 8 = 408 by rfl] at h
  omega

theorem odd_not_three (n : ℕ) (hn : n % 2 = 1) : p n % 3 ≠ 0 ∧ q n % 3 ≠ 0 := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases h8 : n < 8
    · interval_cases n <;> simp_all <;> decide
    · obtain ⟨m, rfl⟩ : ∃ m, n = m + 8 := ⟨n - 8, by omega⟩
      rw [(period_mod3 m).1, (period_mod3 m).2]
      exact ih m (by omega) (by omega)

theorem P_odd (n : ℕ) (hn : n % 2 = 1) : P n % 2 = 1 := by
  have h := parity n
  rw [P, Nat.mul_mod, h.1, h.2, hn]

theorem P_coprime_three (n : ℕ) (hn : n % 2 = 1) : Nat.Coprime 3 (P n) := by
  have h := odd_not_three n hn
  rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three, P]
  intro hd
  rcases (Nat.Prime.dvd_mul Nat.prime_three).1 hd with h1 | h1 <;> omega

theorem coprime_A_P (n : ℕ) : Nat.Coprime (P n) (A n) := by
  have h : Nat.Coprime (A n ^ 2) (P n) := by
    rw [A_sq, show 8 * P n ^ 2 + 1 = 1 + P n * (8 * P n) by ring,
      Nat.coprime_add_mul_left_left]
    exact Nat.coprime_one_left _
  exact (Nat.Coprime.coprime_dvd_left (dvd_pow_self (A n) two_ne_zero) h).symm

/-! ## The exact integer floor lemma -/

/-- If `A^2 = 8P^2+1`, `s ≤ A` and `P ∤ sA`, then `⌊s√8⌋ = ⌊sA/P⌋`. -/
theorem sqrt_eq_div {s a b : ℕ} (hab : a ^ 2 = 8 * b ^ 2 + 1) (hb : 0 < b) (hs : s ≤ a)
    (hnd : ¬ b ∣ s * a) : Nat.sqrt (8 * s ^ 2) = s * a / b := by
  set m := s * a / b
  set r := s * a % b
  have hdec : s * a = b * m + r := (Nat.div_add_mod (s * a) b).symm
  have hr1 : 1 ≤ r := Nat.one_le_iff_ne_zero.mpr fun h => hnd (Nat.dvd_of_mod_eq_zero h)
  have hrb : r < b := Nat.mod_lt _ hb
  have hba : b ≤ a := by nlinarith
  have hs1 : 1 ≤ s := by
    rcases Nat.eq_zero_or_pos s with h | h
    · exact absurd (by simp [h]) hnd
    · exact h
  symm
  rw [Nat.eq_sqrt]
  have hz : ((s : ℤ) * a) = b * m + r := by exact_mod_cast hdec
  have hz2 : ((a : ℤ)) ^ 2 = 8 * (b : ℤ) ^ 2 + 1 := by exact_mod_cast hab
  have hbz : (0 : ℤ) < b := by exact_mod_cast hb
  have e1 : (s : ℤ) * s ≤ r * (s * a) := by
    have h1 : (s : ℤ) ≤ a := by exact_mod_cast hs
    have h2 : (1 : ℤ) ≤ r := by exact_mod_cast hr1
    have h3 : (s : ℤ) * s ≤ s * a := mul_le_mul_of_nonneg_left h1 (by positivity)
    have h4 : 1 * ((s : ℤ) * a) ≤ r * (s * a) := mul_le_mul_of_nonneg_right h2 (by positivity)
    linarith
  have e2 : (r : ℤ) * r ≤ r * (s * a) := by
    have : (r : ℤ) ≤ s * a := by
      have : (r : ℤ) < b := by exact_mod_cast hrb
      have : (b : ℤ) ≤ a := by exact_mod_cast hba
      have : (1 : ℤ) ≤ s := by exact_mod_cast hs1
      nlinarith
    have : (0 : ℤ) ≤ r := by positivity
    nlinarith
  constructor
  · have key : (b : ℤ) ^ 2 * ((m : ℤ) * m) ≤ (b : ℤ) ^ 2 * (8 * (s : ℤ) ^ 2) := by
      have hbm : (b : ℤ) * m = s * a - r := by linarith
      have E : (b : ℤ) ^ 2 * ((m : ℤ) * m) =
          (b : ℤ) ^ 2 * (8 * (s : ℤ) ^ 2) + ((s : ℤ) * s + r * r - 2 * (r * (s * a))) := by
        calc (b : ℤ) ^ 2 * ((m : ℤ) * m) = ((b : ℤ) * m) ^ 2 := by ring
          _ = ((s : ℤ) * a - r) ^ 2 := by rw [hbm]
          _ = (s : ℤ) ^ 2 * (a : ℤ) ^ 2 - 2 * (r * (s * a)) + r * r := by ring
          _ = _ := by rw [hz2]; ring
      linarith
    have := le_of_mul_le_mul_left key (by positivity)
    exact_mod_cast this
  · have key : (b : ℤ) ^ 2 * (8 * (s : ℤ) ^ 2) < (b : ℤ) ^ 2 * (((m : ℤ) + 1) * (m + 1)) := by
      have : (b : ℤ) * (m + 1) = s * a + (b - r) := by linarith
      have : (0 : ℤ) < (b : ℤ) - r := by
        have : (r : ℤ) < b := by exact_mod_cast hrb
        linarith
      have hsa : (0 : ℤ) ≤ (s : ℤ) * a := by positivity
      have hbm : (b : ℤ) * (m + 1) = s * a + (b - r) := by linarith
      set t : ℤ := (b : ℤ) - r
      have E : (b : ℤ) ^ 2 * (((m : ℤ) + 1) * (m + 1)) =
          (b : ℤ) ^ 2 * (8 * (s : ℤ) ^ 2) + (s : ℤ) ^ 2 + t * (2 * (s * a) + t) := by
        calc (b : ℤ) ^ 2 * (((m : ℤ) + 1) * (m + 1)) = ((b : ℤ) * (m + 1)) ^ 2 := by ring
          _ = ((s : ℤ) * a + t) ^ 2 := by rw [hbm]
          _ = (s : ℤ) ^ 2 * (a : ℤ) ^ 2 + t * (2 * (s * a) + t) := by ring
          _ = _ := by rw [hz2]; ring
      have : 0 < t * (2 * (s * a) + t) := mul_pos ‹_› (by linarith)
      nlinarith
    have := lt_of_mul_lt_mul_left key (by positivity)
    exact_mod_cast this

/-- Floor parity from a quotient by an odd modulus. -/
theorem div_parity {N b : ℕ} (hb : b % 2 = 1) : (N / b) % 2 = (N + N % b) % 2 := by
  have hdec : N = b * (N / b) + N % b := (Nat.div_add_mod N b).symm
  have hm : (b * (N / b)) % 2 = (N / b) % 2 := by
    rw [Nat.mul_mod, hb, one_mul, Nat.mod_mod]
  omega

/-! ## Connection with the irrational floor `F (√2) i = ⌊3^i · 2√2⌋` -/

theorem F_eq_sqrt (i : ℕ) : F (√2) i = (Nat.sqrt (8 * (3 ^ i) ^ 2) : ℤ) := by
  have h : (3 : ℝ) ^ i * (2 * √2) = √(((8 * (3 ^ i) ^ 2 : ℕ) : ℝ)) := by
    rw [eq_comm, Real.sqrt_eq_iff_mul_self_eq_of_pos (by positivity)]
    push_cast
    have := Real.mul_self_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
    linear_combination (4 * ((3 : ℝ) ^ i) ^ 2) * this
  unfold F
  rw [h, Real.floor_real_sqrt_eq_nat_sqrt]

/-- **Exact floor parity on odd rows.** For odd `m` with `P_m > 1` and `3^i ≤ A_m`,
the ternary floor of `2√2` has the parity of one plus the canonical residue of
`3^i A_m` modulo the odd modulus `P_m` (which is prime to 3). -/
theorem floor_parity_odd_row {m i : ℕ} (hm : m % 2 = 1) (hP : 1 < P m) (hi : 3 ^ i ≤ A m) :
    F (√2) i = ((3 ^ i * A m / P m : ℕ) : ℤ) ∧
      F (√2) i % 2 = ((1 + 3 ^ i * A m % P m) % 2 : ℕ) := by
  have hnd : ¬ P m ∣ 3 ^ i * A m := by
    intro hd
    have h1 : P m ∣ A m :=
      (Nat.Coprime.pow_left i (P_coprime_three m hm)).symm.dvd_of_dvd_mul_left hd
    have := Nat.Coprime.eq_one_of_dvd (coprime_A_P m) h1
    omega
  have hf := sqrt_eq_div (A_sq m) (by omega) hi hnd
  have hF : F (√2) i = ((3 ^ i * A m / P m : ℕ) : ℤ) := by
    rw [F_eq_sqrt, hf]
  refine ⟨hF, ?_⟩
  rw [hF]
  have hA : A m % 2 = 1 := by
    have := (parity m).1
    rw [A, Nat.add_mod, Nat.pow_mod, this]
    simp
  have h3 : (3 ^ i * A m) % 2 = 1 := by
    rw [Nat.mul_mod, Nat.pow_mod, hA]; norm_num
  have hp := div_parity (N := 3 ^ i * A m) (P_odd m hm)
  have : (1 + 3 ^ i * A m % P m) % 2 = (3 ^ i * A m + 3 ^ i * A m % P m) % 2 := by omega
  rw [this, ← hp]
  push_cast
  omega

/-! ## The fixed exponent update -/

theorem update_range {n : ℕ} (hn : 1 ≤ n) :
    2 * Nat.log 3 (P n) + 1 ≤ Nat.log 3 (P (2 * n)) ∧
      Nat.log 3 (P (2 * n)) ≤ 2 * Nat.log 3 (P n) + 3 := by
  set j := Nat.log 3 (P n)
  have hP : 1 ≤ P n := by
    have h1 : 1 ≤ p n := by have := (parity n).1; omega
    have h2 : 1 ≤ q n := by
      obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
      rw [q_succ]; have := (parity k).1; omega
    exact Nat.one_le_iff_ne_zero.mpr (Nat.mul_ne_zero (by omega) (by omega))
  have lo : 3 ^ j ≤ P n := Nat.pow_log_le_self 3 (by omega)
  have hi : P n < 3 ^ (j + 1) := Nat.lt_pow_succ_log_self (by norm_num) _
  have hsq := P_double_sq n
  have L : (3 ^ (2 * j + 1)) ^ 2 < P (2 * n) ^ 2 := by
    rw [hsq]
    have : (3 ^ j) ^ 4 ≤ P n ^ 4 := Nat.pow_le_pow_left lo 4
    calc (3 ^ (2 * j + 1)) ^ 2 = 9 * (3 ^ j) ^ 4 := by ring
      _ < 32 * P n ^ 4 + 4 * P n ^ 2 := by
        have : 0 < (3 ^ j) ^ 4 := by positivity
        nlinarith
  have U : P (2 * n) ^ 2 < (3 ^ (2 * j + 4)) ^ 2 := by
    rw [hsq]
    have h4 : P n ^ 4 < (3 ^ (j + 1)) ^ 4 := Nat.pow_lt_pow_left hi (by norm_num)
    have h2 : P n ^ 2 ≤ P n ^ 4 := Nat.pow_le_pow_right hP (by norm_num)
    calc 32 * P n ^ 4 + 4 * P n ^ 2 < 36 * (3 ^ (j + 1)) ^ 4 := by nlinarith
      _ ≤ (3 ^ (2 * j + 4)) ^ 2 := by ring_nf; exact Nat.mul_le_mul_left _ (by norm_num)
  have L' : 3 ^ (2 * j + 1) < P (2 * n) := lt_of_pow_lt_pow_left₀ 2 (by positivity) L
  have U' : P (2 * n) < 3 ^ (2 * j + 4) := lt_of_pow_lt_pow_left₀ 2 (by positivity) U
  constructor
  · exact Nat.le_log_of_pow_le (by norm_num) L'.le
  · have := Nat.log_lt_of_lt_pow (lt_of_le_of_lt (Nat.zero_le _) L').ne' U'
    omega

/-- The quadratic update of canonical residues: with `R₁ = 3^c A mod P`,
`3^(2c+k+3) A ≡ 3^(k+3) A R₁²  (mod P)`. -/
theorem quadratic_update (n c k : ℕ) :
    3 ^ (2 * c + k + 3) * A n % P n = 3 ^ (k + 3) * A n * (3 ^ c * A n % P n) ^ 2 % P n := by
  have hA : Nat.ModEq (P n) (A n ^ 2) 1 := by
    unfold Nat.ModEq
    rw [A_sq, show 8 * P n ^ 2 + 1 = 1 + P n * (8 * P n) by ring, Nat.add_mul_mod_self_left]
  have hR : Nat.ModEq (P n) (3 ^ c * A n % P n) (3 ^ c * A n) := Nat.mod_modEq _ _
  have h1 : Nat.ModEq (P n) ((3 ^ c * A n % P n) ^ 2) ((3 ^ c) ^ 2) := by
    have h3 : Nat.ModEq (P n) ((3 ^ c) ^ 2 * A n ^ 2) ((3 ^ c) ^ 2 * 1) :=
      (Nat.ModEq.refl _).mul hA
    rw [mul_one, ← mul_pow] at h3
    exact (hR.pow 2).trans h3
  have h2 := (Nat.ModEq.refl (3 ^ (k + 3) * A n)).mul h1
  have he : 3 ^ (k + 3) * A n * (3 ^ c) ^ 2 = 3 ^ (2 * c + k + 3) * A n := by ring
  rw [he] at h2
  exact h2.symm

/-! ## A disagreement of floor parities forces a middle digit -/

theorem flip_window (x : ℝ) {c d : ℕ} (hcd : c ≤ d) (h : F x c % 2 ≠ F x d % 2) :
    ∃ i, c ≤ i ∧ i < d ∧ NormalityChecker.Phase70Cosine.trit (2 * x) i = 1 := by
  induction d, hcd using Nat.le_induction with
  | base => exact absurd rfl h
  | succ d hcd ih =>
    by_cases hd : F x c % 2 = F x d % 2
    · exact ⟨d, hcd, by omega, (flip_iff x d).1 (by omega)⟩
    · obtain ⟨i, h1, h2, h3⟩ := ih hd
      exact ⟨i, h1, by omega, h3⟩

/-! ## Assembled statement for an odd row and its double -/

theorem q_le_p (n : ℕ) : q n ≤ p n := by
  induction n with
  | zero => simp [p, q, pell]
  | succ n ih => rw [p_succ, q_succ]; omega

theorem p_le_two_q {n : ℕ} (hn : 1 ≤ n) : p n ≤ 2 * q n := by
  induction n, hn using Nat.le_induction with
  | base => decide
  | succ n _ ih => rw [p_succ, q_succ]; omega

theorem P_mono : Monotone P := by
  refine monotone_nat_of_le_succ fun n => ?_
  unfold P
  exact Nat.mul_le_mul (by rw [p_succ]; omega) (by rw [q_succ]; omega)

theorem P_succ_le {m : ℕ} (hm : 1 ≤ m) : P (m + 1) ≤ 9 * P m := by
  have h1 : p (m + 1) ≤ 3 * p m := by rw [p_succ]; have := q_le_p m; omega
  have h2 : q (m + 1) ≤ 3 * q m := by rw [q_succ]; have := p_le_two_q hm; omega
  unfold P
  calc p (m + 1) * q (m + 1) ≤ (3 * p m) * (3 * q m) := Nat.mul_le_mul h1 h2
    _ = 9 * (p m * q m) := by ring

theorem P_lt_A (n : ℕ) : P n < A n := by
  have h := A_sq n
  have : P n ^ 2 < A n ^ 2 := by omega
  exact lt_of_pow_lt_pow_left₀ 2 (Nat.zero_le _) this

theorem P_ge_27 {n : ℕ} (hn : 3 ≤ n) : 27 ≤ P n :=
  (show 27 ≤ P 3 by decide).trans (P_mono hn)

/-- **Main blind statement.** For an odd row `n ≥ 3`, with Pell cuts
`c = ⌊log₃ P_n⌋ - 3` and `c' = ⌊log₃ P_{2n}⌋ - 3`:
the exponent update is `c' = 2c + k + 3` with `k ∈ {1,2,3}`, and the canonical
residue at `c'` modulo `P_n` is the quadratic image of the residue at `c`;
both floor parities are exact functions of canonical residues modulo the odd
moduli `P_n` and `P_{2n-1}` (both prime to 3); and a disagreement of the two
parities forces a digit `1` of `2√2` in a position `i + 1` with `c ≤ i < c'`. -/
theorem main {n : ℕ} (hn : n % 2 = 1) (h3 : 3 ≤ n) :
    (∃ k, 1 ≤ k ∧ k ≤ 3 ∧ Nat.log 3 (P (2 * n)) - 3 = 2 * (Nat.log 3 (P n) - 3) + k + 3 ∧
      3 ^ (Nat.log 3 (P (2 * n)) - 3) * A n % P n =
        3 ^ (k + 3) * A n * (3 ^ (Nat.log 3 (P n) - 3) * A n % P n) ^ 2 % P n) ∧
    F (√2) (Nat.log 3 (P n) - 3) % 2 =
      ((1 + 3 ^ (Nat.log 3 (P n) - 3) * A n % P n) % 2 : ℕ) ∧
    F (√2) (Nat.log 3 (P (2 * n)) - 3) % 2 =
      ((1 + 3 ^ (Nat.log 3 (P (2 * n)) - 3) * A (2 * n - 1) % P (2 * n - 1)) % 2 : ℕ) ∧
    (F (√2) (Nat.log 3 (P n) - 3) % 2 ≠ F (√2) (Nat.log 3 (P (2 * n)) - 3) % 2 →
      ∃ i, Nat.log 3 (P n) - 3 ≤ i ∧ i < Nat.log 3 (P (2 * n)) - 3 ∧
        NormalityChecker.Phase70Cosine.trit (2 * √2) i = 1) := by
  set j := Nat.log 3 (P n)
  set J := Nat.log 3 (P (2 * n))
  have hj3 : 3 ≤ j := Nat.le_log_of_pow_le (by norm_num) (by simpa using P_ge_27 h3)
  obtain ⟨u1, u2⟩ := update_range (n := n) (by omega)
  have hcc : j - 3 ≤ J - 3 := by omega
  refine ⟨⟨J - 2 * j, by omega, by omega, by omega, ?_⟩, ?_, ?_, ?_⟩
  · rw [show J - 3 = 2 * (j - 3) + (J - 2 * j) + 3 by omega]
    exact quadratic_update n (j - 3) (J - 2 * j)
  · have hle : 3 ^ (j - 3) ≤ A n :=
      ((Nat.pow_le_pow_right (by norm_num) (Nat.sub_le j 3)).trans
        (Nat.pow_log_le_self 3 (by have := P_ge_27 h3; omega))).trans (P_lt_A n).le
    exact (floor_parity_odd_row hn (by have := P_ge_27 h3; omega) hle).2
  · have hm : (2 * n - 1) % 2 = 1 := by omega
    have hP27 : 27 ≤ P (2 * n - 1) := P_ge_27 (by omega)
    have hpow : 3 ^ (J - 3) * 27 ≤ P (2 * n) := by
      rw [show 3 ^ (J - 3) * 27 = 3 ^ J by
        rw [show (27 : ℕ) = 3 ^ 3 by norm_num, ← pow_add, Nat.sub_add_cancel (by omega)]]
      exact Nat.pow_log_le_self 3 (by have := P_ge_27 (n := 2 * n) (by omega); omega)
    have hstep : P (2 * n) ≤ 9 * P (2 * n - 1) := by
      have := P_succ_le (m := 2 * n - 1) (by omega)
      rwa [show 2 * n - 1 + 1 = 2 * n by omega] at this
    have hle : 3 ^ (J - 3) ≤ A (2 * n - 1) := by
      have := P_lt_A (2 * n - 1)
      omega
    exact (floor_parity_odd_row hm (by omega) hle).2
  · exact flip_window (√2) hcc

end NormalityChecker.Phase74Blind
