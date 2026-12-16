module

public import NormalityChecker.Phase72Parity
public import Mathlib.Data.Nat.ModEq

/-!
# A1. A pair of initialized Pell cuts

The row selection is the finite eighth-power test. All arithmetic and both
floor readings below refer to the actual initialized sequence. Recurrence
still needs arbitrarily late successes of an explicit residue test.
-/

@[expose] public section

set_option autoImplicit false
open Real Finset
open NormalityChecker.Phase70Cosine NormalityChecker.Phase71Pell
open NormalityChecker.Phase72Parity

namespace NormalityChecker.Phase74Pair

def H (n : ℕ) := bigA (pp n) (qq n)
def B (n : ℕ) := H n / 3
def R (n : ℕ) := tt n * H n % PP n

/-- Finite definition, using the actual `jj` in `tt`. -/
def Selected (n : ℕ) : Prop :=
  (n % 12 = 7 ∨ n % 12 = 11) ∧
  3 ^ 6 * tt n ^ 8 ≤ PP n ^ 8 ∧ PP n ^ 8 < 3 ^ 7 * tt n ^ 8

variable {n : ℕ}

lemma Selected.large (h : Selected n) : 7 ≤ n := by
  have := h.1
  omega

theorem norm (n : ℕ) : H n ^ 2 = 8 * PP n ^ 2 + 1 :=
  bigA_sq (pell_isNorm n)

theorem double (n : ℕ) :
    PP (2*n) = 2 * (PP n * H n) ∧ H (2*n) = H n ^ 2 + 8 * PP n ^ 2 := by
  obtain ⟨hp,hq⟩ := pell_double n
  change pp (2*n) = H n at hp
  change pp (2*n) * qq (2*n) = _ ∧ bigA (pp (2*n)) (qq (2*n)) = _
  rw [hp, hq, bigA]
  constructor <;> ring

lemma add_rows (m n : ℕ) :
    PP (m+n) = PP m * H n + H m * PP n ∧
    H (m+n) = H m * H n + 8 * PP m * PP n := by
  unfold PP H bigA
  rw [(pell_add m n).1, (pell_add m n).2]
  constructor <;> ring

lemma period (n : ℕ) :
    PP (n+12) ≡ PP n [MOD 36] ∧ H (n+12) ≡ H n [MOD 36] := by
  have hm : PP 12 ≡ 0 [MOD 36] := by decide
  have ha : H 12 ≡ 1 [MOD 36] := by decide
  rw [(add_rows n 12).1, (add_rows n 12).2]
  constructor
  · simpa using (ha.mul_left (PP n)).add (hm.mul_left (H n))
  · simpa using (ha.mul_left (H n)).add (hm.mul_left (8 * PP n))

lemma reduce_period (m k : ℕ) :
    PP (m+12*k) ≡ PP m [MOD 36] ∧ H (m+12*k) ≡ H m [MOD 36] := by
  induction k with
  | zero => simp [Nat.ModEq]
  | succ k ih =>
    rw [Nat.mul_succ, ← add_assoc]
    exact ⟨(period _).1.trans ih.1, (period _).2.trans ih.2⟩

theorem residues (h : Selected n) :
    PP n % 4 = 3 ∧ H n % 4 = 3 ∧ PP n % 3 ≠ 0 ∧ (H n % 9 = 3 ∨ H n % 9 = 6) := by
  have e := reduce_period (n % 12) (n / 12)
  rw [Nat.mod_add_div] at e
  unfold Nat.ModEq at e
  rcases h.1 with h7 | h11
  · rw [h7, show PP 7 % 36 = 35 by decide, show H 7 % 36 = 15 by decide] at e
    omega
  · rw [h11, show PP 11 % 36 = 35 by decide, show H 11 % 36 = 3 by decide] at e
    omega

lemma coprime_six {a : ℕ} (h2 : a % 2 = 1) (h3 : a % 3 ≠ 0) : a.Coprime 6 := by
  rw [show 6 = 2 * 3 by rfl, Nat.coprime_mul_iff_right]
  exact ⟨(Nat.prime_two.coprime_iff_not_dvd.mpr (by omega)).symm,
    (Nat.prime_three.coprime_iff_not_dvd.mpr (by omega)).symm⟩

theorem moduli (h : Selected n) :
    H n = 3 * B n ∧ 0 < B n ∧ (PP n).Coprime (B n) ∧
    (PP n).Coprime 6 ∧ (B n).Coprime 6 := by
  obtain ⟨hm, ha, h3, h9⟩ := residues h
  have hb : H n = 3 * B n := by unfold B; omega
  have hd : B n ∣ H n := ⟨3, by rw [hb, mul_comm]⟩
  exact ⟨hb, by omega, (bigA_coprime (pell_isNorm n)).symm.of_dvd_right hd,
    coprime_six (by omega) h3, coprime_six (by omega) (by omega)⟩

lemma coarse (h : Selected n) : 20 * tt n < 9 * PP n ∧ 3 * PP n < 8 * tt n := by
  have hs : 0 < tt n ^ 8 := by unfold tt; positivity
  constructor
  · apply (Nat.pow_lt_pow_iff_left (n := 8) (by decide)).mp
    rw [mul_pow, mul_pow]
    linarith only [h.2.1, hs]
  · apply (Nat.pow_lt_pow_iff_left (n := 8) (by decide)).mp
    rw [mul_pow, mul_pow]
    linarith only [h.2.2, hs]

theorem bounds (h : Selected n) :
    27 * tt n ^ 2 < PP (2*n) ∧ PP (2*n) < 50 * tt n ^ 2 := by
  have hp : 0 < PP n := PP_pos (by have := h.large; omega)
  have hl : 11 * PP n < 4 * H n := by
    apply (Nat.pow_lt_pow_iff_left (n := 2) (by decide)).mp
    rw [mul_pow, mul_pow, norm]
    nlinarith
  have hu : H n ≤ 3 * PP n := by
    apply (Nat.pow_le_pow_iff_left (n := 2) (by decide)).mp
    rw [mul_pow, norm]
    nlinarith
  have hlo := Nat.pow_lt_pow_left (coarse h).1 (by decide : 2 ≠ 0)
  have hhi := Nat.pow_lt_pow_left (coarse h).2 (by decide : 2 ≠ 0)
  rw [(double n).1]
  constructor
  · nlinarith only [hlo, Nat.mul_lt_mul_of_pos_left hl hp, Nat.zero_le (tt n ^ 2)]
  · nlinarith only [hhi, Nat.mul_le_mul_left (PP n) hu, Nat.zero_le (tt n ^ 2)]

theorem update (h : Selected n) :
    jj (2*n) = 2 * jj n + 3 ∧ tt (2*n) = 27 * tt n ^ 2 := by
  have e : 3 ^ (2 * jj n + 3) = 27 * tt n ^ 2 := by
    rw [pow_add, mul_comm 2, pow_mul, tt, mul_comm]
    norm_num
  have hj : jj (2*n) = 2 * jj n + 3 := by
    apply (Nat.log_eq_iff (Or.inl (by omega))).mpr
    rw [pow_succ _ (2 * jj n + 3), e]
    exact ⟨(bounds h).1.le, by linarith only [(bounds h).2, Nat.zero_le (tt n ^ 2)]⟩
  exact ⟨hj, by rw [tt, hj, e]⟩

theorem scales (h : Selected n) :
    20 * tt n < 9 * PP n ∧ 27 * PP (2*n) < 50 * tt (2*n) := by
  rw [(update h).2]
  exact ⟨(coarse h).1, by linarith only [(bounds h).2]⟩

/-! ## The least CRT representative -/

/-- The second congruence is written additively to avoid truncated subtraction. -/
def Canonical (n v : ℕ) : Prop :=
  v < PP n * B n ∧ v ≡ 9 * R n ^ 2 [MOD PP n] ∧
    v + 9 * tt n ^ 2 ≡ 0 [MOD B n]

/-- A total arithmetic function. The fallback is unreachable for selected rows. -/
def V (n : ℕ) : ℕ :=
  if co : (PP n).Coprime (B n) then
    (Nat.chineseRemainder co (9 * R n ^ 2) (B n - 9 * tt n ^ 2 % B n)).val
  else 0

theorem canonical (h : Selected n) : Canonical n (V n) := by
  obtain ⟨_, hb, co, _⟩ := moduli h
  have hm : 0 < PP n := PP_pos (by have := h.large; omega)
  rw [V, dite_eq_left co]
  refine ⟨Nat.chineseRemainder_lt_mul co _ _ hm.ne' hb.ne',
    (Nat.chineseRemainder co _ _).property.1, ?_⟩
  apply (((Nat.chineseRemainder co _ _).property.2).add
    (Nat.mod_modEq (9 * tt n ^ 2) (B n)).symm).trans
  rw [Nat.sub_add_cancel (Nat.mod_lt _ hb).le]
  exact Nat.modulus_modEq_zero

lemma crt_congruent (h : Selected n) {v : ℕ}
    (hm : v ≡ 9 * R n ^ 2 [MOD PP n]) (hb : v + 9 * tt n ^ 2 ≡ 0 [MOD B n]) :
    v ≡ V n [MOD PP n * B n] := by
  obtain ⟨_, em, eb⟩ := canonical h
  exact (Nat.modEq_and_modEq_iff_modEq_mul (moduli h).2.2.1).mp
    ⟨hm.trans em.symm, Nat.ModEq.add_right_cancel' _ (hb.trans eb.symm)⟩

theorem unique (h : Selected n) {v : ℕ} (hc : Canonical n v) : v = V n :=
  (crt_congruent h hc.2.1 hc.2.2).eq_of_lt_of_lt hc.1 (canonical h).1

theorem square (n : ℕ) : R n ^ 2 ≡ tt n ^ 2 [MOD PP n] := by
  apply ((Nat.mod_modEq (tt n * H n) (PP n)).pow 2).trans
  rw [mul_pow, norm]
  have e : 8 * PP n ^ 2 + 1 ≡ 1 [MOD PP n] := by
    rw [Nat.add_modEq_right_iff]
    exact dvd_mul_of_dvd_right (dvd_pow_self _ (by decide : 2 ≠ 0)) _
  simpa using e.mul_left (tt n ^ 2)

/-- CRT reconstruction before the extra factor of three. -/
theorem crt_formula (h : Selected n) :
    9 * tt n ^ 2 * H (2*n) % (PP n * B n) = V n := by
  refine Eq.trans ?_ (Nat.mod_eq_of_lt (canonical h).1)
  change 9 * tt n ^ 2 * H (2*n) ≡ V n [MOD PP n * B n]
  apply crt_congruent h
  · have he : H (2*n) ≡ 1 [MOD PP n] := by
      rw [(double n).2, norm]
      have hz : 8 * PP n ^ 2 ≡ 0 [MOD PP n] :=
        (dvd_mul_of_dvd_right (dvd_pow_self _ (by decide : 2 ≠ 0)) _).modEq_zero_nat
      simpa using (hz.add_right 1).add hz
    apply (he.mul_left (9 * tt n ^ 2)).trans
    rw [mul_one]
    exact (square n).symm.mul_left 9
  · have e : H (2*n) + 1 = 2 * H n ^ 2 := by rw [(double n).2, norm]; ring
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, e, (moduli h).1, Nat.modEq_zero_iff_dvd]
    exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_right
      (dvd_pow (dvd_mul_left _ _) (by decide : 2 ≠ 0)) _) _

theorem triple (h : Selected n) :
    tt (2*n) * H (2*n) % (PP n * H n) = 3 * V n := by
  have e : PP n * H n = 3 * (PP n * B n) := by rw [(moduli h).1]; ring
  rw [e, (update h).2, show 27 * tt n ^ 2 * H (2*n) =
    3 * (9 * tt n ^ 2 * H (2*n)) by ring, Nat.mul_mod_mul_left, crt_formula h]

/-! ## Reading the actual floors -/

theorem read_floor (hn : 2 ≤ n) :
    F (√2) (jj n) = ((tt n * H n / PP n : ℕ) : ℤ) := by
  have he : ((tt n * H n : ℕ) : ℝ) / PP n =
      (F (√2) (jj n) : ℝ) + (R n : ℝ) / PP n :=
    (earlier_floor hn (le_refl _)).1
  have hm : (0 : ℝ) < PP n := by exact_mod_cast PP_pos (by omega : 1 ≤ n)
  have hd : (R n : ℝ) + PP n * ((tt n * H n / PP n : ℕ) : ℝ) =
      ((tt n * H n : ℕ) : ℝ) := by
    exact_mod_cast Nat.mod_add_div (tt n * H n) (PP n)
  have eq : (F (√2) (jj n) : ℝ) = ((tt n * H n / PP n : ℕ) : ℝ) := by
    field_simp at he
    apply mul_left_cancel₀ hm.ne'
    linarith
  apply Int.cast_injective (α := ℝ)
  rw [Int.cast_natCast]
  exact eq

theorem first (h : Selected n) :
    F (√2) (jj n) % 2 = 1 ↔ R n % 2 = 0 := by
  rw [read_floor (by have := h.large; omega)]
  obtain ⟨hm, ha, _⟩ := residues h
  have hs : tt n % 2 = 1 := by
    unfold tt
    exact Nat.odd_iff.mp (Odd.pow (by decide : Odd (3 : ℕ)))
  have e := congrArg (· % 2) (Nat.mod_add_div (tt n * H n) (PP n))
  change (R n + PP n * (tt n * H n / PP n)) % 2 = (tt n * H n) % 2 at e
  rw [Nat.add_mod, Nat.mul_mod (PP n), Nat.mul_mod (tt n) (H n),
    show PP n % 2 = 1 by omega, show H n % 2 = 1 by omega, hs, one_mul] at e
  omega

lemma lift_data (h : Selected n) :
    PP n * H n % 4 = 1 ∧ tt (2*n) * H (2*n) % 4 = 3 := by
  obtain ⟨hm, ha, _⟩ := residues h
  have hs : tt n ^ 2 % 4 = 1 := by
    rw [tt, ← pow_mul, mul_comm, pow_mul, Nat.pow_mod]
    norm_num
  constructor
  · rw [Nat.mul_mod, hm, ha]
  · rw [(update h).2, (double n).2, Nat.mul_mod, Nat.mul_mod 27, hs,
      Nat.add_mod, Nat.pow_mod (H n), ha, Nat.mul_mod 8]
    norm_num

lemma quotient (h : Selected n) :
    let q := tt (2*n) * H (2*n) / (PP n * H n)
    (3 * V n + q % 4) % 4 = 3 := by
  have e := congrArg (· % 4) (Nat.mod_add_div (tt (2*n) * H (2*n)) (PP n * H n))
  rw [triple h, (lift_data h).2, Nat.add_mod, Nat.mul_mod (PP n * H n),
    (lift_data h).1, one_mul] at e
  dsimp only
  omega

/-- Restore the unique lift modulo twice the product. -/
theorem lift_remainder (h : Selected n) :
    R (2*n) = 3 * V n + (if V n % 2 = 0 then PP n * H n else 0) := by
  let x := tt (2*n) * H (2*n)
  let d := PP n * H n
  have e : (3 * V n + x / d % 4) % 4 = 3 := quotient h
  have hr : x % d = 3 * V n := triple h
  have hd : 0 < d := by have := (lift_data h).1; unfold d; omega
  have hlt : 3 * V n < d := hr ▸ Nat.mod_lt x hd
  have decomp : 3 * V n + d * (x / d) = x := by rw [← hr, Nat.mod_add_div]
  have aux : x % (2*d) = 3 * V n + d * (x / d % 2) := by
    refine ((Nat.div_mod_unique (d := x / d / 2) (by omega : 0 < 2*d)).mpr
      ⟨?_, ?_⟩).2
    · have eq := Nat.mod_add_div (x/d) 2
      calc
        _ = 3 * V n + d * (x / d % 2 + 2 * (x / d / 2)) := by ring
        _ = x := by rw [eq, decomp]
    · have hi := Nat.mul_le_mul_left d (show x / d % 2 ≤ 1 by omega)
      omega
  rw [R, (double n).1, aux]
  split
  · rw [show x / d % 2 = 1 by omega, mul_one]
  · rw [show x / d % 2 = 0 by omega, mul_zero]

theorem second (h : Selected n) :
    F (√2) (jj (2*n)) % 2 = 1 ↔ V n % 4 = 0 ∨ V n % 4 = 3 := by
  rw [read_floor (by have := h.large; omega), (double n).1, mul_comm 2 (PP n * H n),
    ← Nat.div_div_eq_div_mul]
  have e := quotient h
  dsimp only at e
  rw [← Nat.cast_ofNat (R := ℤ) (n := 2), ← Int.natCast_emod, ← Nat.cast_one (R := ℤ), Nat.cast_inj,
    ← Nat.mod_mul_right_div_self]
  change _ % 4 / 2 = 1 ↔ _
  rw [Nat.add_mod, Nat.mul_mod] at e
  have hk := Nat.mod_lt (tt (2*n) * H (2*n) / (PP n * H n)) (by decide : 0 < 4)
  generalize tt (2*n) * H (2*n) / (PP n * H n) % 4 = k at hk e ⊢
  have hv := Nat.mod_lt (V n) (by decide : 0 < 4)
  generalize V n % 4 = v at hv e ⊢
  interval_cases v <;> norm_num at e ⊢ <;> omega

/-! ## From the arithmetic sign to a bounded interval -/

/-- Both the residue and the choice of its least lift matter in this sign. -/
def signTest (n : ℕ) : ℤ := (-1) ^ (R n + V n * (V n + 1) / 2)

lemma triangular (v : ℕ) :
    v * (v + 1) / 2 % 2 = 0 ↔ v % 4 = 0 ∨ v % 4 = 3 := by
  rw [← Nat.mod_mul_right_div_self]
  change v * (v + 1) % 4 / 2 = 0 ↔ _
  rw [Nat.mul_mod, Nat.add_mod v 1]
  have hv := Nat.mod_lt v (by decide : 0 < 4)
  generalize v % 4 = a at hv ⊢
  interval_cases a <;> decide

theorem mismatch (h : Selected n) :
    signTest n = -1 ↔ F (√2) (jj n) % 2 ≠ F (√2) (jj (2*n)) % 2 := by
  rw [signTest, neg_one_pow_eq_neg_one_iff_odd (by decide : (-1 : ℤ) ≠ 1), Nat.odd_iff]
  have h₁ := first h
  have h₂ := (second h).trans (triangular (V n)).symm
  rw [Nat.add_mod]
  omega

/-- Indices of the middle trits in the half-open interval of cuts. -/
noncomputable def ones (x : ℝ) (a b : ℕ) : Finset ℕ :=
  (Ico a b).filter fun i => trit (2*x) i = 1

lemma flips (x : ℝ) {a b : ℕ} (hab : a ≤ b) :
    Odd (ones x a b).card ↔ F x a % 2 ≠ F x b % 2 := by
  induction b, hab using Nat.le_induction with
  | base => simp [ones]
  | succ b hb ih =>
    have eq : Ico a (b + 1) = insert b (Ico a b) := by
      ext i
      rw [mem_Ico, mem_insert, mem_Ico]
      omega
    have hn : b ∉ ones x a b := by simp [ones]
    have hs : ones x a (b+1) =
        if trit (2*x) b = 1 then insert b (ones x a b) else ones x a b := by
      rw [ones, eq, filter_insert]
      rfl
    rw [hs, Nat.odd_iff]
    rw [Nat.odd_iff] at ih
    have hf := flip_iff x b
    split
    · rw [card_insert_of_notMem hn]
      omega
    · omega

theorem ordered (h : Selected n) : jj n < jj (2*n) := by
  rw [(update h).1]
  omega

theorem odd_count (h : Selected n) :
    signTest n = -1 ↔ Odd (ones (√2) (jj n) (jj (2*n))).card :=
  (mismatch h).trans (flips _ (ordered h).le).symm

theorem middle (h : Selected n) (hs : signTest n = -1) :
    ∃ i, jj n ≤ i ∧ i < jj (2*n) ∧ trit (2 * √2) i = 1 := by
  have hc := Nat.odd_iff.mp ((odd_count h).mp hs)
  obtain ⟨i, hi⟩ := Finset.card_pos.mp
    (show 0 < (ones (√2) (jj n) (jj (2*n))).card by omega)
  obtain ⟨hi, ht⟩ := mem_filter.mp hi
  exact ⟨i, (mem_Ico.mp hi).1, (mem_Ico.mp hi).2, ht⟩

/-- The first parity change starts with the parity at the left endpoint. -/
lemma transition (x : ℝ) {a b : ℕ} (hab : a ≤ b)
    (hne : F x a % 2 ≠ F x b % 2) :
    ∃ i, a ≤ i ∧ i < b ∧ F x i % 2 = F x a % 2 ∧ trit (2*x) i = 1 := by
  induction b, hab using Nat.le_induction with
  | base => exact (hne rfl).elim
  | succ b hb ih =>
    by_cases he : F x a % 2 = F x b % 2
    · exact ⟨b, hb, by omega, he.symm, (flip_iff x b).mp (he ▸ hne)⟩
    · obtain ⟨i, hi, hi', e, ht⟩ := ih he
      exact ⟨i, hi, by omega, e, ht⟩

/-- The same position gives a middle trit of the double and a specified
outer trit of the original. The interval ends before the second cut. -/
theorem bounded_return (h : Selected n) (hs : signTest n = -1) :
    ∃ i, jj n ≤ i ∧ i < jj (2*n) ∧ trit (2 * √2) i = 1 ∧
      trit (√2) i = if R n % 2 = 0 then 2 else 0 := by
  obtain ⟨i, hi, hi', e, ht⟩ := transition _ (ordered h).le ((mismatch h).mp hs)
  refine ⟨i, hi, hi', ht, ?_⟩
  have hf := (flip_iff _ _).mpr ht
  have ho := first h
  split
  · apply down_trit_two
    change 1 / 2 ≤ frac (√2) i ∧ ¬ 1 / 2 ≤ frac (√2) (i+1)
    rw [← parity_odd_iff, ← parity_odd_iff]
    omega
  · apply up_trit_zero
    change (¬ 1 / 2 ≤ frac (√2) i) ∧ 1 / 2 ≤ frac (√2) (i+1)
    rw [← parity_odd_iff, ← parity_odd_iff]
    omega

/-! ## Conditional recurrence. No density or independence assumption. -/

def LateRows (p : ℕ → Prop) : Prop := ∀ L, ∃ n ≥ L, Selected n ∧ p n

theorem twos (hh : LateRows fun n => R n % 2 = 0 ∨ V n % 4 = 0 ∨ V n % 4 = 3) :
    ∀ N, ∃ i ≥ N, trit (√2) i = 2 := by
  apply (odd_iff_two irrational_sqrt_two).mp
  intro N
  obtain ⟨n, hn, h, hp⟩ := hh N
  have hj := hn.trans (jj_from_three (by have := h.large; omega))
  rcases hp with hr | hv
  · exact ⟨_, hj, (first h).mpr hr⟩
  · exact ⟨_, hj.trans (ordered h).le, (second h).mpr hv⟩

theorem zeros (hh : LateRows fun n => R n % 2 = 1 ∨ V n % 4 = 1 ∨ V n % 4 = 2) :
    ∀ N, ∃ i ≥ N, trit (√2) i = 0 := by
  apply (even_iff_zero _).mp
  intro N
  obtain ⟨n, hn, h, hp⟩ := hh N
  have hj := hn.trans (jj_from_three (by have := h.large; omega))
  rcases hp with hr | hv
  · exact ⟨_, hj, by have := first h; omega⟩
  · exact ⟨_, hj.trans (ordered h).le, by have := second h; omega⟩

theorem recurrence (hh : LateRows fun n => signTest n = -1) :
    (∀ N, ∃ i ≥ N, trit (2 * √2) i = 1) ∧
    (∀ N, ∃ i ≥ N, trit (√2) i = 0) ∧ (∀ N, ∃ i ≥ N, trit (√2) i = 2) := by
  suffices ht : ∀ N, ∃ i ≥ N, trit (2 * √2) i = 1 from ⟨ht, middle_iff_outer.mp ht⟩
  intro N
  obtain ⟨n, hn, h, hs⟩ := hh N
  obtain ⟨i, hi, _, ht⟩ := middle h hs
  exact ⟨i, hn.trans ((jj_from_three (by have := h.large; omega)).trans hi), ht⟩

/-- A strict undershoot of the all-positive sum on arbitrarily late
finite sets suffices. No assertion about the size of such sets is needed. -/
theorem undershoot (hh : ∀ L, ∃ S : Finset ℕ, (∀ n ∈ S, L ≤ n ∧ Selected n) ∧
    ∑ n ∈ S, signTest n < (S.card : ℤ)) : LateRows fun n => signTest n = -1 := by
  intro L
  obtain ⟨S, hS, ht⟩ := hh L
  have he : (S.card : ℤ) = ∑ _ ∈ S, (1 : ℤ) := by simp
  rw [he] at ht
  obtain ⟨n, hn, hv⟩ := Finset.exists_lt_of_sum_lt ht
  refine ⟨n, (hS n hn).1, (hS n hn).2, ?_⟩
  unfold signTest at hv ⊢
  rcases Nat.even_or_odd (R n + V n * (V n + 1) / 2) with h | h
  · rw [h.neg_one_pow] at hv
    exact (lt_irrefl _ hv).elim
  · exact h.neg_one_pow

/-! ## Why the interval bound in the CRT is essential -/

/-- A different lift passes both congruences but reverses the second test. -/
theorem false_lift (h : Selected n) :
    ∃ w, PP n * B n ≤ w ∧ w ≡ 9 * R n ^ 2 [MOD PP n] ∧
      w + 9 * tt n ^ 2 ≡ 0 [MOD B n] ∧
      ((w % 4 = 0 ∨ w % 4 = 3) ↔ F (√2) (jj (2*n)) % 2 = 0) := by
  let w := V n + 2 * (PP n * B n)
  have hw : w ≡ V n [MOD PP n * B n] := by
    exact Nat.add_modEq_left_iff.mpr (dvd_mul_left _ _)
  obtain ⟨_, em, eb⟩ := canonical h
  refine ⟨w, by unfold w; omega, (hw.of_mul_right _).trans em,
    ((hw.of_mul_left _).add_right _).trans eb, ?_⟩
  have hm : PP n * B n % 2 = 1 := by
    have := (residues h).1
    have := (residues h).2.1
    have := (moduli h).1
    rw [Nat.mul_mod, show PP n % 2 = 1 by omega, show B n % 2 = 1 by omega]
  have e := second h
  unfold w
  omega

/-! ## Two finite checks on initialized rows -/

theorem row95 :
    Selected 95 ∧ jj 95 = 150 ∧ jj (2*95) = 303 ∧ R 95 % 2 = 0 ∧ V 95 % 4 = 2 ∧
    signTest 95 = -1 ∧
    ∃ i, 150 ≤ i ∧ i < 303 ∧ trit (2 * √2) i = 1 ∧ trit (√2) i = 2 := by
  have hj : jj 95 = 150 :=
    (Nat.log_eq_iff (Or.inl (by decide : (150 : ℕ) ≠ 0))).mpr (by decide)
  have hs : Selected 95 := by unfold Selected tt; rw [hj]; decide
  have hj' : jj (2*95) = 303 := by rw [(update hs).1, hj]
  have hr : R 95 % 2 = 0 := by rw [R, tt, hj]; decide
  have hv : V 95 % 4 = 2 := by rw [← crt_formula hs, tt, hj, (double 95).2]; decide
  have ht : signTest 95 = -1 := (mismatch hs).mpr (by
    have := (first hs).mpr hr
    have := second hs
    omega)
  refine ⟨hs, hj, hj', hr, hv, ht, ?_⟩
  simpa only [hj, hj', hr, ite_true] using bounded_return hs ht

theorem row47 :
    Selected 47 ∧ jj 47 = 73 ∧ jj (2*47) = 149 ∧ R 47 % 2 = 1 ∧ V 47 % 4 = 1 ∧
    signTest 47 = 1 ∧ trit (2 * √2) 74 = 1 := by
  have hj : jj 47 = 73 :=
    (Nat.log_eq_iff (Or.inl (by decide : (73 : ℕ) ≠ 0))).mpr (by decide)
  have hs : Selected 47 := by unfold Selected tt; rw [hj]; decide
  have hj' : jj (2*47) = 149 := by rw [(update hs).1, hj]
  have hr : R 47 % 2 = 1 := by rw [R, tt, hj]; decide
  have hv : V 47 % 4 = 1 := by rw [← crt_formula hs, tt, hj, (double 47).2]; decide
  refine ⟨hs, hj, hj', hr, hv, ?_, ?_⟩
  · rw [signTest, neg_one_pow_eq_one_iff_even (by decide : (-1 : ℤ) ≠ 1),
      Nat.even_iff, Nat.add_mod]
    have := triangular (V 47)
    omega
  · rw [earlier_trit (ℓ := 2*47) (by decide) (by omega : 74 ≤ jj (2*47))]
    decide

end NormalityChecker.Phase74Pair
