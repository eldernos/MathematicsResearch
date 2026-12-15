module

public import NormalityChecker.Phase70Cosine
public import Mathlib.Algebra.Order.Round
public import Mathlib.Data.Nat.Log
public import Mathlib.Data.Nat.Prime.Basic
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Data.Int.GCD

/-!
# Phase 71 · A. Pell residues at twice the index

Ordinary fractional trits `d_{j+1}(x) = ⌊3 {3^j x}⌋` are `NormalityChecker.Phase70Cosine.trit x j`.

For positive integers `p, q` with `p² − 2q² = ε = ±1` put `P = pq`, `A = p² + 2q²` and, for
`0 < t ≤ P`, `r = tA mod P`.  Since `A² − 8P² = 1`,
`3tA − 1 < 3P · 2t√2 < 3tA`, so the trit of `2t√2` after the point is read from `r` alone:

* **exact reader** (`fract_reader`, `trit_reader`): if `P ∤ 3t` then `⌊3{2t√2}⌋ = ⌊3r/P⌋`;
* **middle third, no boundary hypothesis** (`trit_one_of_mid`): `P < 3r < 2P` forces trit `1`;
* **phase form** (`phase_eq`): `{2a − ετ} = r/P` with `a = {tp/q}`, `τ = t/P`;
* **folded implication** (`mid_of_fold`): `‖2a‖ + |τ − 1/2| < 1/6` gives `P < 3r < 2P`, for either sign
  of the norm, with `‖u‖ = |u − round u|`; the rectangle and the wide event imply it.

The second half initializes these statements on the genuine Pell rows
`p_ℓ + q_ℓ√2 = (1 + √2)^ℓ` with `t_ℓ = 3^{j_ℓ}`, `j_ℓ = ⌊log₃ (p_ℓ q_ℓ)⌋`, discharges every
hypothesis for `ℓ ≥ 2` (the row `ℓ = 1` is a genuine exception), shows the cuts `j_ℓ` increase
strictly, and links a recurrence hypothesis on the rows to recurrence of the digits `0` and `2`
of `√2` through `Phase70Cosine.trit_one_double_count` (GF-569).

Nothing here proves that the row events occur infinitely often: the recurrence theorems take that
as an explicit hypothesis.
-/

@[expose] public section

set_option autoImplicit false
open Real

namespace NormalityChecker.Phase71Pell

/-! ## 1. Generic integer data -/

/-- `A = p² + 2q²`. -/
def bigA (p q : ℕ) : ℕ := p ^ 2 + 2 * q ^ 2

/-- The integer residue `r = tA mod pq`. -/
def res (p q t : ℕ) : ℕ := t * bigA p q % (p * q)

/-- The rational reader `⌊3r/(pq)⌋` (natural-number division). -/
def reader (p q t : ℕ) : ℕ := 3 * res p q t / (p * q)

/-- The norm equation `p² − 2q² = ±1`, interpreted over the integers. -/
def IsNorm (p q : ℕ) : Prop :=
  (p : ℤ) ^ 2 - 2 * (q : ℤ) ^ 2 = 1 ∨ (p : ℤ) ^ 2 - 2 * (q : ℤ) ^ 2 = -1

/-- The norm sign `ε = p² − 2q²`. -/
def eps (p q : ℕ) : ℤ := (p : ℤ) ^ 2 - 2 * (q : ℤ) ^ 2

lemma eps_cases {p q : ℕ} (h : IsNorm p q) : eps p q = 1 ∨ eps p q = -1 := h

lemma eps_sq {p q : ℕ} (h : IsNorm p q) : eps p q ^ 2 = 1 := by
  rcases eps_cases h with h | h <;> rw [h] <;> norm_num

/-- `A² = 8P² + 1`. -/
lemma bigA_sq {p q : ℕ} (h : IsNorm p q) : bigA p q ^ 2 = 8 * (p * q) ^ 2 + 1 := by
  have h2 := eps_sq h
  unfold eps at h2
  unfold bigA
  zify
  linear_combination h2

/-- `gcd(A, P) = 1`. -/
lemma bigA_coprime {p q : ℕ} (h : IsNorm p q) : Nat.Coprime (bigA p q) (p * q) := by
  have hz : ((bigA p q : ℕ) : ℤ) ^ 2 = 8 * ((p * q : ℕ) : ℤ) ^ 2 + 1 := by
    exact_mod_cast bigA_sq h
  apply Nat.isCoprime_iff_coprime.mp
  exact ⟨(bigA p q : ℤ), -8 * ((p * q : ℕ) : ℤ), by linear_combination hz⟩

lemma bigA_ge (p q : ℕ) : p * q ≤ bigA p q := by
  have : (p : ℤ) * q ≤ (p : ℤ) ^ 2 + 2 * (q : ℤ) ^ 2 := by
    nlinarith [sq_nonneg ((p : ℤ) - q), sq_nonneg (q : ℤ)]
  unfold bigA
  exact_mod_cast this

/-- Integer-only form of the residue: `tA ≡ 2ap − εt (mod P)` with `a = tp mod q`. -/
lemma res_modEq (p q t : ℕ) :
    ((t * bigA p q : ℕ) : ℤ) ≡ 2 * ((t * p % q : ℕ) : ℤ) * p - eps p q * t
      [ZMOD ((p * q : ℕ) : ℤ)] := by
  have hz : ((t * p % q : ℕ) : ℤ) + q * ((t * p / q : ℕ) : ℤ) = t * p := by
    exact_mod_cast Nat.mod_add_div (t * p) q
  refine Int.modEq_iff_dvd.2 ⟨-2 * ((t * p / q : ℕ) : ℤ), ?_⟩
  unfold eps bigA
  push_cast at hz ⊢
  linear_combination (2 * (p : ℤ)) * hz

/-- CRT component: `tA ≡ εt (mod q)`. -/
lemma res_modEq_q (p q t : ℕ) : ((t * bigA p q : ℕ) : ℤ) ≡ eps p q * t [ZMOD (q : ℤ)] := by
  refine Int.modEq_iff_dvd.2 ⟨-4 * (t : ℤ) * q, ?_⟩
  unfold eps bigA
  push_cast
  ring

/-- CRT component: `tA ≡ −εt (mod p)`. -/
lemma res_modEq_p (p q t : ℕ) : ((t * bigA p q : ℕ) : ℤ) ≡ -(eps p q * t) [ZMOD (p : ℤ)] := by
  refine Int.modEq_iff_dvd.2 ⟨-2 * (t : ℤ) * p, ?_⟩
  unfold eps bigA
  push_cast
  ring

/-! ## 2. The real inequality and the floor reader -/

/-- Pure real core: if `a² = 8P² + 1`, `P ≤ a` and `0 < t ≤ P`, then
`3ta − 1 < 3P · t · 2s < 3ta` for `s = √2`. -/
lemma key_real (a P t s : ℝ) (hs2 : s ^ 2 = 2) (hs0 : 0 < s) (hA : a ^ 2 = 8 * P ^ 2 + 1)
    (hAP : P ≤ a) (ht0 : 0 < t) (htP : t ≤ P) :
    3 * (t * a) - 1 < 3 * P * (t * (2 * s)) ∧ 3 * P * (t * (2 * s)) < 3 * (t * a) := by
  have hs1 : 1 < s := by nlinarith
  have hP : 0 < P := lt_of_lt_of_le ht0 htP
  have hprod : (a - 2 * s * P) * (a + 2 * s * P) = 1 := by
    linear_combination hA - 4 * P ^ 2 * hs2
  have hsum : 0 < a + 2 * s * P := by nlinarith
  have hD : 0 < a - 2 * s * P := by
    by_contra hc
    push Not at hc
    nlinarith
  have h3 : 3 * t < a + 2 * s * P := by nlinarith
  constructor
  · nlinarith [mul_lt_mul_of_pos_right h3 hD]
  · nlinarith [mul_pos ht0 hD]

/-- Floor reader: if `3M − 1 < 3Py < 3M` and `P ∤ 3(M mod P)`, then
`⌊3{y}⌋ = ⌊3(M mod P)/P⌋`. -/
lemma floor_reader (P M : ℕ) (hP : 0 < P) (y : ℝ)
    (h1 : 3 * (M : ℝ) - 1 < 3 * (P : ℝ) * y) (h2 : 3 * (P : ℝ) * y < 3 * (M : ℝ))
    (hb : ¬ P ∣ 3 * (M % P)) :
    ⌊3 * Int.fract y⌋ = ((3 * (M % P) / P : ℕ) : ℤ) := by
  have hM : M % P + P * (M / P) = M := Nat.mod_add_div M P
  have h3r : 3 * (M % P) % P + P * (3 * (M % P) / P) = 3 * (M % P) := Nat.mod_add_div _ P
  have hrP : M % P < P := Nat.mod_lt _ hP
  have hsP : 3 * (M % P) % P < P := Nat.mod_lt _ hP
  have hs0 : 3 * (M % P) % P ≠ 0 := fun h0 => hb (Nat.dvd_of_mod_eq_zero h0)
  have hr0 : M % P ≠ 0 := by
    intro h0
    apply hb
    rw [h0]
    exact dvd_zero P
  generalize M / P = k at hM
  generalize 3 * (M % P) / P = m at h3r ⊢
  generalize 3 * (M % P) % P = s at h3r hsP hs0
  generalize M % P = r at hM h3r hrP hr0
  have hMR : (M : ℝ) = r + P * k := by exact_mod_cast hM.symm
  have h3rR : 3 * (r : ℝ) = s + P * m := by exact_mod_cast h3r.symm
  have hs1 : (1 : ℝ) ≤ s := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr hs0
  have hrP' : (r : ℝ) + 1 ≤ P := by exact_mod_cast hrP
  have hsP' : (s : ℝ) + 1 ≤ P := by exact_mod_cast hsP
  have hPR : (0 : ℝ) < P := by exact_mod_cast hP
  have hfl : ⌊y⌋ = (k : ℤ) := by
    rw [Int.floor_eq_iff]
    push_cast
    constructor
    · have : (P : ℝ) * k < P * y := by nlinarith
      exact (lt_of_mul_lt_mul_left this hPR.le).le
    · have : (P : ℝ) * y < P * (k + 1) := by nlinarith
      exact lt_of_mul_lt_mul_left this hPR.le
  rw [← Int.self_sub_floor, hfl, Int.floor_eq_iff]
  push_cast
  constructor
  · have : (P : ℝ) * m ≤ P * (3 * (y - k)) := by nlinarith
    exact le_of_mul_le_mul_left this hPR
  · have : (P : ℝ) * (3 * (y - k)) < P * (m + 1) := by nlinarith
    exact lt_of_mul_lt_mul_left this hPR.le

/-- The two-sided bound `3tA − 1 < 3P · 2t√2 < 3tA` for genuine integers. -/
lemma key_bounds {p q t : ℕ} (h : IsNorm p q) (ht0 : 0 < t) (ht : t ≤ p * q) :
    3 * ((t * bigA p q : ℕ) : ℝ) - 1 < 3 * ((p * q : ℕ) : ℝ) * ((t : ℝ) * (2 * √2)) ∧
      3 * ((p * q : ℕ) : ℝ) * ((t : ℝ) * (2 * √2)) < 3 * ((t * bigA p q : ℕ) : ℝ) := by
  have hA : ((bigA p q : ℕ) : ℝ) ^ 2 = 8 * ((p * q : ℕ) : ℝ) ^ 2 + 1 := by
    exact_mod_cast bigA_sq h
  have hAP : ((p * q : ℕ) : ℝ) ≤ ((bigA p q : ℕ) : ℝ) := by exact_mod_cast bigA_ge p q
  have htP : (t : ℝ) ≤ ((p * q : ℕ) : ℝ) := by exact_mod_cast ht
  have ht0' : (0 : ℝ) < t := by exact_mod_cast ht0
  have key := key_real _ _ _ (√2) (Real.sq_sqrt (by norm_num)) (Real.sqrt_pos.2 (by norm_num))
    hA hAP ht0' htP
  rw [Nat.cast_mul t (bigA p q)]
  exact key

/-- The boundary hypothesis `P ∤ 3t` transfers to the residue: `P ∤ 3r`. -/
lemma not_dvd_res {p q t : ℕ} (h : IsNorm p q) (hb : ¬ p * q ∣ 3 * t) :
    ¬ p * q ∣ 3 * res p q t := by
  intro hd
  apply hb
  have e := Nat.mod_add_div (t * bigA p q) (p * q)
  have h3 : p * q ∣ 3 * (t * bigA p q) := by
    rw [← e, mul_add]
    exact dvd_add hd (Dvd.dvd.mul_left (dvd_mul_right _ _) 3)
  rw [← mul_assoc] at h3
  exact (bigA_coprime h).symm.dvd_of_dvd_mul_right h3

/-- **Exact reader, residue form.**  If `P ∤ 3r` then `⌊3{2t√2}⌋ = ⌊3r/P⌋`. -/
theorem fract_reader_res {p q t : ℕ} (h : IsNorm p q) (ht : t ≤ p * q)
    (hb : ¬ p * q ∣ 3 * res p q t) :
    ⌊3 * Int.fract ((t : ℝ) * (2 * √2))⌋ = (reader p q t : ℤ) := by
  have ht0 : 0 < t := by
    rcases Nat.eq_zero_or_pos t with h0 | h0
    · exfalso
      apply hb
      simp [res, h0]
    · exact h0
  have hP : 0 < p * q := lt_of_lt_of_le ht0 ht
  obtain ⟨h1, h2⟩ := key_bounds h ht0 ht
  exact floor_reader (p * q) (t * bigA p q) hP _ h1 h2 hb

/-- **Exact reader.**  For `p² − 2q² = ±1`, `t ≤ pq` and `pq ∤ 3t`:
`⌊3{2t√2}⌋ = ⌊3 (tA mod pq) / pq⌋`. -/
theorem fract_reader {p q t : ℕ} (h : IsNorm p q) (ht : t ≤ p * q) (hb : ¬ p * q ∣ 3 * t) :
    ⌊3 * Int.fract ((t : ℝ) * (2 * √2))⌋ = (reader p q t : ℤ) :=
  fract_reader_res h ht (not_dvd_res h hb)

lemma trit_eq_fract (j : ℕ) :
    Phase70Cosine.trit (2 * √2) j = ⌊3 * Int.fract (((3 ^ j : ℕ) : ℝ) * (2 * √2))⌋ := by
  simp only [Phase70Cosine.trit, Phase70Cosine.frac, Nat.cast_pow, Nat.cast_ofNat]

/-- **Exact trit equality** at `t = 3^j`: if `3^j ≤ pq` and `pq ∤ 3^{j+1}`, the actual trit
`d_{j+1}(2√2)` equals `⌊3 (3^j A mod pq) / pq⌋`. -/
theorem trit_reader {p q j : ℕ} (h : IsNorm p q) (ht : 3 ^ j ≤ p * q)
    (hb : ¬ p * q ∣ 3 ^ (j + 1)) :
    Phase70Cosine.trit (2 * √2) j = (reader p q (3 ^ j) : ℤ) := by
  rw [trit_eq_fract]
  apply fract_reader h ht
  rwa [pow_succ, mul_comm (3 ^ j) 3] at hb

/-! ## 3. The middle third -/

lemma not_dvd_of_mid {P r : ℕ} (h1 : P < 3 * r) (h2 : 3 * r < 2 * P) : ¬ P ∣ 3 * r := by
  rintro ⟨c, hc⟩
  rw [hc] at h1 h2
  rcases (show c ≤ 1 ∨ 2 ≤ c by omega) with hc' | hc'
  · have : P * c ≤ P * 1 := Nat.mul_le_mul_left P hc'
    omega
  · have : P * 2 ≤ P * c := Nat.mul_le_mul_left P hc'
    omega

lemma reader_eq_one {p q t : ℕ} (hmid : p * q < 3 * res p q t ∧ 3 * res p q t < 2 * (p * q)) :
    reader p q t = 1 := by
  unfold reader
  exact Nat.div_eq_of_lt_le (by omega) (by omega)

/-- **Middle third, no boundary hypothesis.**  `P < 3r < 2P` forces the trit `1`. -/
theorem trit_one_of_mid {p q t : ℕ} (h : IsNorm p q) (ht : t ≤ p * q)
    (hmid : p * q < 3 * res p q t ∧ 3 * res p q t < 2 * (p * q)) :
    ⌊3 * Int.fract ((t : ℝ) * (2 * √2))⌋ = 1 := by
  rw [fract_reader_res h ht (not_dvd_of_mid hmid.1 hmid.2), reader_eq_one hmid]
  rfl

/-- Under the boundary hypothesis the middle-third test is exact. -/
theorem trit_one_iff_mid {p q j : ℕ} (h : IsNorm p q) (ht : 3 ^ j ≤ p * q)
    (hb : ¬ p * q ∣ 3 ^ (j + 1)) :
    Phase70Cosine.trit (2 * √2) j = 1 ↔
      (p * q < 3 * res p q (3 ^ j) ∧ 3 * res p q (3 ^ j) < 2 * (p * q)) := by
  have hb' : ¬ p * q ∣ 3 * 3 ^ j := by rwa [pow_succ, mul_comm (3 ^ j) 3] at hb
  have hbr := not_dvd_res h hb'
  have hP : 0 < p * q := lt_of_lt_of_le (pow_pos (by norm_num : 0 < 3) j) ht
  rw [trit_reader h ht hb]
  constructor
  · intro h1
    have hr : reader p q (3 ^ j) = 1 := by exact_mod_cast h1
    unfold reader at hr
    have hlo : 1 ≤ 3 * res p q (3 ^ j) / (p * q) := by omega
    have hhi : 3 * res p q (3 ^ j) / (p * q) < 2 := by omega
    rw [Nat.le_div_iff_mul_le hP] at hlo
    rw [Nat.div_lt_iff_lt_mul hP] at hhi
    have hne : p * q ≠ 3 * res p q (3 ^ j) := fun he => hbr (he ▸ dvd_refl _)
    constructor <;> omega
  · intro hmid
    rw [reader_eq_one hmid]
    rfl

/-! ## 4. The phase `{2a − ετ}` and the folded sufficient condition -/

/-- `{tA/P} = r/P`. -/
lemma fract_tA (p q t : ℕ) :
    Int.fract (((t * bigA p q : ℕ) : ℝ) / ((p * q : ℕ) : ℝ)) =
      (res p q t : ℝ) / ((p * q : ℕ) : ℝ) :=
  Int.fract_div_natCast_eq_div_natCast_mod

/-- The exact identity `tA/P = 2tp/q − εt/P`, written with `a = {tp/q}`. -/
lemma phase_identity {p q t : ℕ} (hp : 0 < p) (hq : 0 < q) :
    2 * Int.fract ((t : ℝ) * p / q) - (eps p q : ℝ) * ((t : ℝ) / ((p : ℝ) * q)) =
      ((t * bigA p q : ℕ) : ℝ) / ((p * q : ℕ) : ℝ) - ((2 * ⌊(t : ℝ) * p / q⌋ : ℤ) : ℝ) := by
  have hp' : (p : ℝ) ≠ 0 := by exact_mod_cast hp.ne'
  have hq' : (q : ℝ) ≠ 0 := by exact_mod_cast hq.ne'
  rw [← Int.self_sub_floor]
  unfold eps bigA
  push_cast
  field_simp
  ring

/-- **Phase form.**  `{2a − ετ} = r/P` where `a = {tp/q}` and `τ = t/(pq)`. -/
theorem phase_eq {p q t : ℕ} (hp : 0 < p) (hq : 0 < q) :
    Int.fract (2 * Int.fract ((t : ℝ) * p / q) - (eps p q : ℝ) * ((t : ℝ) / ((p : ℝ) * q))) =
      (res p q t : ℝ) / ((p * q : ℕ) : ℝ) := by
  rw [phase_identity hp hq, Int.fract_sub_intCast, fract_tA]

lemma mid_iff_real {P r : ℕ} (hP : 0 < P) :
    (1 / 3 < (r : ℝ) / P ∧ (r : ℝ) / P < 2 / 3) ↔ (P < 3 * r ∧ 3 * r < 2 * P) := by
  have hP' : (0 : ℝ) < P := by exact_mod_cast hP
  rw [lt_div_iff₀ hP', div_lt_iff₀ hP']
  constructor
  · rintro ⟨h1, h2⟩
    constructor
    · have : (P : ℝ) < 3 * r := by linarith
      exact_mod_cast this
    · have : (3 * r : ℝ) < 2 * P := by linarith
      exact_mod_cast this
  · rintro ⟨h1, h2⟩
    have h1' : (P : ℝ) < 3 * r := by exact_mod_cast h1
    have h2' : (3 * r : ℝ) < 2 * P := by exact_mod_cast h2
    constructor <;> linarith

/-- **Exact trit equality, phase form.**  Under the boundary hypothesis,
`d_{j+1}(2√2) = 1 ↔ {2a − ετ} ∈ (1/3, 2/3)` with `a = {3^j p/q}` and `τ = 3^j/(pq)`. -/
theorem trit_one_iff_phase {p q j : ℕ} (h : IsNorm p q) (hp : 0 < p) (hq : 0 < q)
    (ht : 3 ^ j ≤ p * q) (hb : ¬ p * q ∣ 3 ^ (j + 1)) :
    Phase70Cosine.trit (2 * √2) j = 1 ↔
      (1 / 3 < Int.fract (2 * Int.fract (((3 ^ j : ℕ) : ℝ) * p / q) -
          (eps p q : ℝ) * (((3 ^ j : ℕ) : ℝ) / ((p : ℝ) * q))) ∧
        Int.fract (2 * Int.fract (((3 ^ j : ℕ) : ℝ) * p / q) -
          (eps p q : ℝ) * (((3 ^ j : ℕ) : ℝ) / ((p : ℝ) * q))) < 2 / 3) := by
  rw [phase_eq hp hq, mid_iff_real (Nat.mul_pos hp hq)]
  exact trit_one_iff_mid h ht hb

/-- Real core of the folded condition: for `σ = ±1`, `|e| + |τ − 1/2| < 1/6` puts
`n + e − στ` strictly inside the middle third modulo one. -/
lemma fold_core (σ : ℝ) (hσ : σ = 1 ∨ σ = -1) (n : ℤ) (e τ : ℝ)
    (h : |e| + |τ - 1 / 2| < 1 / 6) :
    1 / 3 < Int.fract ((n : ℝ) + e - σ * τ) ∧ Int.fract ((n : ℝ) + e - σ * τ) < 2 / 3 := by
  have h1 := le_abs_self e
  have h2 := neg_abs_le e
  have h3 := le_abs_self (τ - 1 / 2)
  have h4 := neg_abs_le (τ - 1 / 2)
  rcases hσ with rfl | rfl
  · have hf : Int.fract ((n : ℝ) + e - 1 * τ) = 1 + e - τ := by
      rw [Int.fract_eq_iff]
      exact ⟨by linarith, by linarith, n - 1, by push_cast; ring⟩
    rw [hf]
    constructor <;> linarith
  · have hf : Int.fract ((n : ℝ) + e - -1 * τ) = e + τ := by
      rw [Int.fract_eq_iff]
      exact ⟨by linarith, by linarith, n, by ring⟩
    rw [hf]
    constructor <;> linarith

/-- Distance to the nearest integer, `‖u‖ = |u − round u|`. -/
noncomputable def dist0 (u : ℝ) : ℝ := |u - round u|

/-- **Folded implication.**  With `a = {tp/q}` and `τ = t/(pq)`,
`‖2a‖ + |τ − 1/2| < 1/6` gives `P < 3r < 2P`, for either norm sign. -/
theorem mid_of_fold {p q t : ℕ} (h : IsNorm p q) (hp : 0 < p) (hq : 0 < q)
    (hfold : dist0 (2 * Int.fract ((t : ℝ) * p / q)) + |(t : ℝ) / ((p : ℝ) * q) - 1 / 2| < 1 / 6) :
    p * q < 3 * res p q t ∧ 3 * res p q t < 2 * (p * q) := by
  set a := Int.fract ((t : ℝ) * p / q)
  set τ := (t : ℝ) / ((p : ℝ) * q)
  have hσ : (eps p q : ℝ) = 1 ∨ (eps p q : ℝ) = -1 := by
    rcases eps_cases h with e | e
    · left; rw [e]; norm_num
    · right; rw [e]; norm_num
  have hc := fold_core (eps p q : ℝ) hσ (round (2 * a)) (2 * a - round (2 * a)) τ hfold
  have e : ((round (2 * a) : ℤ) : ℝ) + (2 * a - round (2 * a)) - (eps p q : ℝ) * τ =
      2 * a - (eps p q : ℝ) * τ := by ring
  rw [e, phase_eq hp hq] at hc
  exact (mid_iff_real (Nat.mul_pos hp hq)).1 hc

/-- The folded condition forces the trit `1` (no boundary hypothesis needed). -/
theorem trit_one_of_fold {p q t : ℕ} (h : IsNorm p q) (hp : 0 < p) (hq : 0 < q) (ht : t ≤ p * q)
    (hfold : dist0 (2 * Int.fract ((t : ℝ) * p / q)) + |(t : ℝ) / ((p : ℝ) * q) - 1 / 2| < 1 / 6) :
    ⌊3 * Int.fract ((t : ℝ) * (2 * √2))⌋ = 1 :=
  trit_one_of_mid h ht (mid_of_fold h hp hq hfold)

/-- The second event implies the folded one: `‖2a‖ ≤ 2‖a‖`. -/
lemma fold_of_wide (a τ : ℝ) (h : 2 * dist0 a + |τ - 1 / 2| < 1 / 6) :
    dist0 (2 * a) + |τ - 1 / 2| < 1 / 6 := by
  have h1 := round_le (2 * a) (2 * round a)
  have e : |2 * a - (((2 * round a : ℤ)) : ℝ)| = 2 * dist0 a := by
    unfold dist0
    push_cast
    rw [← mul_sub, abs_mul]
    norm_num
  unfold dist0 at h e ⊢
  linarith

/-- The rectangle implies the second event. -/
lemma wide_of_rect (a τ : ℝ) (h1 : 9 / 20 ≤ τ) (h2 : τ ≤ 11 / 20) (h3 : dist0 a ≤ 1 / 25) :
    2 * dist0 a + |τ - 1 / 2| < 1 / 6 := by
  have : |τ - 1 / 2| ≤ 1 / 20 := abs_le.2 ⟨by linarith, by linarith⟩
  linarith

/-! ## 5. Integer-only reader for the actual trit -/

lemma floor_three_pow_mul (n : ℕ) :
    ⌊(3 : ℝ) ^ n * (2 * √2)⌋ = (Nat.sqrt (8 * (3 ^ n) ^ 2) : ℤ) := by
  have hs : √2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hc : (((8 * (3 ^ n) ^ 2 : ℕ)) : ℝ) = ((3 : ℝ) ^ n * (2 * √2)) ^ 2 := by
    push_cast
    linear_combination (-4 * ((3 : ℝ) ^ n) ^ 2) * hs
  have hnn : 0 ≤ (3 : ℝ) ^ n * (2 * √2) := by positivity
  rw [← Real.sqrt_sq hnn, ← hc, Real.floor_real_sqrt_eq_nat_sqrt]

/-- The actual trit by integer square roots:
`d_{j+1}(2√2) = ⌊√(8·9^{j+1})⌋ − 3⌊√(8·9^j)⌋`. -/
theorem trit_eq_sqrt (j : ℕ) :
    Phase70Cosine.trit (2 * √2) j =
      (Nat.sqrt (8 * (3 ^ (j + 1)) ^ 2) : ℤ) - 3 * (Nat.sqrt (8 * (3 ^ j) ^ 2) : ℤ) := by
  rw [Phase70Cosine.trit_eq_floor_sub, floor_three_pow_mul, floor_three_pow_mul]

/-- `d_{j+1}(2√2) = ⌊√(8·(3^{j+1})²)⌋ mod 3` (the `isqrt` reader of the handoff script). -/
theorem trit_eq_sqrt_mod (j : ℕ) :
    Phase70Cosine.trit (2 * √2) j = ((Nat.sqrt (8 * (3 ^ (j + 1)) ^ 2) % 3 : ℕ) : ℤ) := by
  have h := trit_eq_sqrt j
  have hc := Phase70Cosine.trit_cases (2 * √2) j
  generalize Nat.sqrt (8 * (3 ^ (j + 1)) ^ 2) = u at h ⊢
  generalize Nat.sqrt (8 * (3 ^ j) ^ 2) = v at h
  generalize Phase70Cosine.trit (2 * √2) j = d at h hc ⊢
  omega

/-! ## 6. The genuine Pell rows -/

/-- `(p_ℓ, q_ℓ)` with `p_ℓ + q_ℓ√2 = (1 + √2)^ℓ`. -/
def pell : ℕ → ℕ × ℕ
  | 0 => (1, 0)
  | n + 1 => ((pell n).1 + 2 * (pell n).2, (pell n).1 + (pell n).2)

/-- `p_ℓ`. -/
def pp (ℓ : ℕ) : ℕ := (pell ℓ).1
/-- `q_ℓ`. -/
def qq (ℓ : ℕ) : ℕ := (pell ℓ).2
/-- `P_ℓ = p_ℓ q_ℓ`. -/
def PP (ℓ : ℕ) : ℕ := pp ℓ * qq ℓ
/-- `j_ℓ = ⌊log₃ P_ℓ⌋`. -/
def jj (ℓ : ℕ) : ℕ := Nat.log 3 (PP ℓ)
/-- `t_ℓ = 3^{j_ℓ}`, the greatest power of three at most `P_ℓ` (for `ℓ ≥ 1`). -/
def tt (ℓ : ℕ) : ℕ := 3 ^ jj ℓ

@[simp] lemma pp_zero : pp 0 = 1 := rfl
@[simp] lemma qq_zero : qq 0 = 0 := rfl
lemma pp_succ (n : ℕ) : pp (n + 1) = pp n + 2 * qq n := rfl
lemma qq_succ (n : ℕ) : qq (n + 1) = pp n + qq n := rfl

/-- `p_ℓ² − 2q_ℓ² = (−1)^ℓ`. -/
theorem pell_norm (ℓ : ℕ) : (pp ℓ : ℤ) ^ 2 - 2 * (qq ℓ : ℤ) ^ 2 = (-1) ^ ℓ := by
  induction ℓ with
  | zero => simp
  | succ n ih =>
    rw [pp_succ, qq_succ, pow_succ]
    push_cast
    linear_combination (-1 : ℤ) * ih

lemma pell_isNorm (ℓ : ℕ) : IsNorm (pp ℓ) (qq ℓ) := by
  unfold IsNorm
  rw [pell_norm]
  rcases neg_one_pow_eq_or ℤ ℓ with h | h
  · exact Or.inl h
  · exact Or.inr h

lemma eps_pell (ℓ : ℕ) : eps (pp ℓ) (qq ℓ) = (-1) ^ ℓ := pell_norm ℓ

/-- The rows are the genuine powers: `p_ℓ + q_ℓ√2 = (1 + √2)^ℓ`. -/
theorem pell_real (ℓ : ℕ) : (pp ℓ : ℝ) + qq ℓ * √2 = (1 + √2) ^ ℓ := by
  have hs : √2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  induction ℓ with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, ← ih, pp_succ, qq_succ]
    push_cast
    linear_combination (-(qq n : ℝ)) * hs

/-- Addition formula. -/
lemma pell_add (m n : ℕ) :
    pp (m + n) = pp m * pp n + 2 * qq m * qq n ∧ qq (m + n) = pp m * qq n + qq m * pp n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [← add_assoc, pp_succ (m + n), qq_succ (m + n), pp_succ n, qq_succ n, ih.1, ih.2]
    constructor <;> ring

/-- The doubled index: `A = p_{2ℓ}` and `2P = q_{2ℓ}`. -/
theorem pell_double (ℓ : ℕ) : pp (2 * ℓ) = bigA (pp ℓ) (qq ℓ) ∧ qq (2 * ℓ) = 2 * PP ℓ := by
  rw [two_mul, (pell_add ℓ ℓ).1, (pell_add ℓ ℓ).2]
  unfold bigA PP
  constructor <;> ring

/-- `p_{ℓ+1} = q_{ℓ+1} + q_ℓ`. -/
lemma pp_eq_qq_add (ℓ : ℕ) : pp (ℓ + 1) = qq (ℓ + 1) + qq ℓ := by
  rw [pp_succ, qq_succ]; ring

lemma one_le_pp (ℓ : ℕ) : 1 ≤ pp ℓ := by
  induction ℓ with
  | zero => simp
  | succ n ih => rw [pp_succ]; omega

lemma one_le_qq {ℓ : ℕ} (h : 1 ≤ ℓ) : 1 ≤ qq ℓ := by
  obtain ⟨n, rfl⟩ : ∃ n, ℓ = n + 1 := ⟨ℓ - 1, by omega⟩
  rw [qq_succ]
  have := one_le_pp n
  omega

lemma bounds_two {ℓ : ℕ} (h : 2 ≤ ℓ) : 3 ≤ pp ℓ ∧ 2 ≤ qq ℓ := by
  induction ℓ, h using Nat.le_induction with
  | base => exact ⟨le_refl _, le_refl _⟩
  | succ n _ ih =>
    rw [pp_succ, qq_succ]
    omega

lemma PP_pos {ℓ : ℕ} (h : 1 ≤ ℓ) : 0 < PP ℓ :=
  Nat.mul_pos (one_le_pp ℓ) (one_le_qq h)

/-- `P_{ℓ+1} > 3 P_ℓ`. -/
theorem PP_succ_gt (ℓ : ℕ) : 3 * PP ℓ < PP (ℓ + 1) := by
  unfold PP
  rw [pp_succ, qq_succ]
  have := one_le_pp ℓ
  nlinarith

lemma tt_le {ℓ : ℕ} (h : 1 ≤ ℓ) : tt ℓ ≤ PP ℓ :=
  Nat.pow_log_le_self 3 (PP_pos h).ne'

lemma PP_lt_three_tt (ℓ : ℕ) : PP ℓ < 3 * tt ℓ := by
  have : PP ℓ < 3 ^ (jj ℓ + 1) := Nat.lt_pow_succ_log_self (by norm_num) _
  rw [pow_succ] at this
  unfold tt
  linarith

/-- The cuts increase strictly: `j_ℓ + 1 ≤ j_{ℓ+1}` for `ℓ ≥ 1`. -/
theorem jj_succ {ℓ : ℕ} (h : 1 ≤ ℓ) : jj ℓ + 1 ≤ jj (ℓ + 1) := by
  apply Nat.le_log_of_pow_le (by norm_num)
  have h1 := tt_le h
  have h2 := PP_succ_gt ℓ
  rw [pow_succ]
  unfold tt at h1
  linarith

lemma jj_ge (ℓ : ℕ) : ℓ ≤ jj (ℓ + 1) := by
  induction ℓ with
  | zero => exact Nat.zero_le _
  | succ n ih =>
    have := jj_succ (ℓ := n + 1) (by omega)
    omega

/-- A product of two coprime-by-norm factors, both at least two, is never a power of three. -/
theorem not_dvd_pow_three {p q : ℕ} (h : IsNorm p q) (hp : 2 ≤ p) (hq : 2 ≤ q) (n : ℕ) :
    ¬ p * q ∣ 3 ^ n := by
  intro hd
  have hp3 : p ∣ 3 ^ n := dvd_trans (dvd_mul_right p q) hd
  have hq3 : q ∣ 3 ^ n := dvd_trans (dvd_mul_left q p) hd
  obtain ⟨i, -, hi⟩ := (Nat.dvd_prime_pow Nat.prime_three).1 hp3
  obtain ⟨k, -, hk⟩ := (Nat.dvd_prime_pow Nat.prime_three).1 hq3
  have hi0 : i ≠ 0 := by
    rintro rfl
    rw [pow_zero] at hi
    omega
  have hk0 : k ≠ 0 := by
    rintro rfl
    rw [pow_zero] at hk
    omega
  have h3p : 3 ∣ p := by rw [hi]; exact dvd_pow_self 3 hi0
  have h3q : 3 ∣ q := by rw [hk]; exact dvd_pow_self 3 hk0
  obtain ⟨a, rfl⟩ := h3p
  obtain ⟨b, rfl⟩ := h3q
  unfold IsNorm at h
  have e : ((3 * a : ℕ) : ℤ) ^ 2 - 2 * ((3 * b : ℕ) : ℤ) ^ 2 =
      9 * ((a : ℤ) ^ 2 - 2 * (b : ℤ) ^ 2) := by push_cast; ring
  rw [e] at h
  generalize (a : ℤ) ^ 2 - 2 * (b : ℤ) ^ 2 = c at h
  omega

/-- **Boundary hypothesis discharged** on every row `ℓ ≥ 2`. -/
theorem pell_not_dvd {ℓ : ℕ} (h : 2 ≤ ℓ) : ¬ PP ℓ ∣ 3 ^ (jj ℓ + 1) := by
  have hb := bounds_two h
  exact not_dvd_pow_three (pell_isNorm ℓ) (by omega) hb.2 _

/-! ### Row events -/

/-- The exact middle-third event on row `ℓ`: `P_ℓ < 3 r_ℓ < 2 P_ℓ`. -/
def Mid (ℓ : ℕ) : Prop :=
  PP ℓ < 3 * res (pp ℓ) (qq ℓ) (tt ℓ) ∧ 3 * res (pp ℓ) (qq ℓ) (tt ℓ) < 2 * PP ℓ

/-- `a_ℓ = {t_ℓ p_ℓ / q_ℓ}`. -/
noncomputable def phaseA (ℓ : ℕ) : ℝ := Int.fract ((tt ℓ : ℝ) * pp ℓ / qq ℓ)

/-- `τ_ℓ = t_ℓ / P_ℓ`. -/
noncomputable def tau (ℓ : ℕ) : ℝ := (tt ℓ : ℝ) / ((pp ℓ : ℝ) * qq ℓ)

/-- The folded event `‖2a‖ + |τ − 1/2| < 1/6`. -/
def Fold (ℓ : ℕ) : Prop := dist0 (2 * phaseA ℓ) + |tau ℓ - 1 / 2| < 1 / 6

/-- The second event `2‖a‖ + |τ − 1/2| < 1/6`. -/
def Wide (ℓ : ℕ) : Prop := 2 * dist0 (phaseA ℓ) + |tau ℓ - 1 / 2| < 1 / 6

/-- The narrow rectangle `9/20 ≤ τ ≤ 11/20`, `‖a‖ ≤ 1/25`. -/
def Rect (ℓ : ℕ) : Prop := 9 / 20 ≤ tau ℓ ∧ tau ℓ ≤ 11 / 20 ∧ dist0 (phaseA ℓ) ≤ 1 / 25

lemma wide_of_rect_row {ℓ : ℕ} (h : Rect ℓ) : Wide ℓ := wide_of_rect _ _ h.1 h.2.1 h.2.2
lemma fold_of_wide_row {ℓ : ℕ} (h : Wide ℓ) : Fold ℓ := fold_of_wide _ _ h

lemma mid_of_fold_row {ℓ : ℕ} (hℓ : 1 ≤ ℓ) (h : Fold ℓ) : Mid ℓ :=
  mid_of_fold (pell_isNorm ℓ) (one_le_pp ℓ) (one_le_qq hℓ) h

/-- **Exact trit equality on the actual rows.**  For `ℓ ≥ 2`,
`d_{j_ℓ+1}(2√2) = ⌊3 r_ℓ / P_ℓ⌋`. -/
theorem pell_trit_reader {ℓ : ℕ} (h : 2 ≤ ℓ) :
    Phase70Cosine.trit (2 * √2) (jj ℓ) = (reader (pp ℓ) (qq ℓ) (tt ℓ) : ℤ) :=
  trit_reader (pell_isNorm ℓ) (tt_le (by omega)) (pell_not_dvd h)

/-- For `ℓ ≥ 2`: `d_{j_ℓ+1}(2√2) = 1 ↔ P_ℓ < 3 r_ℓ < 2 P_ℓ`. -/
theorem pell_trit_one_iff_mid {ℓ : ℕ} (h : 2 ≤ ℓ) :
    Phase70Cosine.trit (2 * √2) (jj ℓ) = 1 ↔ Mid ℓ :=
  trit_one_iff_mid (pell_isNorm ℓ) (tt_le (by omega)) (pell_not_dvd h)

/-- For `ℓ ≥ 2`: `d_{j_ℓ+1}(2√2) = 1 ↔ {2a_ℓ − (−1)^ℓ τ_ℓ} ∈ (1/3, 2/3)`. -/
theorem pell_trit_one_iff_phase {ℓ : ℕ} (h : 2 ≤ ℓ) :
    Phase70Cosine.trit (2 * √2) (jj ℓ) = 1 ↔
      (1 / 3 < Int.fract (2 * phaseA ℓ - (-1) ^ ℓ * tau ℓ) ∧
        Int.fract (2 * phaseA ℓ - (-1) ^ ℓ * tau ℓ) < 2 / 3) := by
  have hb := bounds_two h
  have e : ((eps (pp ℓ) (qq ℓ) : ℤ) : ℝ) = (-1) ^ ℓ := by rw [eps_pell]; push_cast; rfl
  have := trit_one_iff_phase (pell_isNorm ℓ) (by omega : 0 < pp ℓ) (by omega : 0 < qq ℓ)
    (tt_le (by omega)) (pell_not_dvd h)
  rw [e] at this
  exact this

/-- Integer-only exact reader on the rows: `⌊√(8(3t_ℓ)²)⌋ mod 3 = ⌊3 r_ℓ / P_ℓ⌋` for `ℓ ≥ 2`. -/
theorem pell_sqrt_reader {ℓ : ℕ} (h : 2 ≤ ℓ) :
    Nat.sqrt (8 * (3 * tt ℓ) ^ 2) % 3 = reader (pp ℓ) (qq ℓ) (tt ℓ) := by
  have h1 := trit_eq_sqrt_mod (jj ℓ)
  rw [pell_trit_reader h] at h1
  have e : 3 * tt ℓ = 3 ^ (jj ℓ + 1) := by unfold tt; ring
  rw [e]
  exact_mod_cast h1.symm

/-- On any row `ℓ ≥ 1` the exact middle-third event forces the trit `1`. -/
theorem pell_trit_one_of_mid {ℓ : ℕ} (hℓ : 1 ≤ ℓ) (h : Mid ℓ) :
    Phase70Cosine.trit (2 * √2) (jj ℓ) = 1 := by
  rw [trit_eq_fract]
  exact trit_one_of_mid (pell_isNorm ℓ) (tt_le hℓ) h

/-- **Folded implication on the actual rows** (`ℓ ≥ 1`). -/
theorem pell_trit_one_of_fold {ℓ : ℕ} (hℓ : 1 ≤ ℓ) (h : Fold ℓ) :
    Phase70Cosine.trit (2 * √2) (jj ℓ) = 1 :=
  pell_trit_one_of_mid hℓ (mid_of_fold_row hℓ h)

/-! ### The exceptional first row and non-vacuity -/

lemma jj_one : jj 1 = 0 := by
  unfold jj PP
  rw [Nat.log_eq_iff (Or.inr ⟨by norm_num, by decide⟩)]
  decide

lemma jj_two : jj 2 = 1 := by
  unfold jj PP
  rw [Nat.log_eq_iff (Or.inl one_ne_zero)]
  decide

/-- At `ℓ = 1` the rational reader gives `0` while the true trit is `2`; both differ from `1`.
The boundary hypothesis `ℓ ≥ 2` in `pell_trit_reader` cannot be dropped. -/
theorem row_one_exception :
    reader (pp 1) (qq 1) (tt 1) = 0 ∧ Phase70Cosine.trit (2 * √2) (jj 1) = 2 ∧ ¬ Mid 1 := by
  have ht : tt 1 = 1 := by unfold tt; rw [jj_one]; rfl
  refine ⟨?_, ?_, ?_⟩
  · rw [ht]; decide
  · rw [jj_one, trit_eq_sqrt]
    have h72 : Nat.sqrt (8 * (3 ^ (0 + 1)) ^ 2) = 8 := (Nat.eq_sqrt.2 ⟨by norm_num, by norm_num⟩).symm
    have h8 : Nat.sqrt (8 * (3 ^ 0) ^ 2) = 2 := (Nat.eq_sqrt.2 ⟨by norm_num, by norm_num⟩).symm
    rw [h72, h8]
    norm_num
  · unfold Mid; rw [ht]; decide

/-- Non-vacuity: row `ℓ = 2` (`p = 3`, `q = 2`, `t = 3`) satisfies the folded event and the
middle-third event, and `d_2(2√2) = 1`. -/
theorem row_two_witness : Fold 2 ∧ Mid 2 ∧ Phase70Cosine.trit (2 * √2) 1 = 1 := by
  have ht : tt 2 = 3 := by unfold tt; rw [jj_two]; rfl
  have hp : pp 2 = 3 := rfl
  have hq : qq 2 = 2 := rfl
  have hfold : Fold 2 := by
    have ha : phaseA 2 = 1 / 2 := by
      unfold phaseA
      rw [ht, hp, hq, Int.fract_eq_iff]
      exact ⟨by norm_num, by norm_num, 4, by norm_num⟩
    have hτ : tau 2 = 1 / 2 := by
      unfold tau
      rw [ht, hp, hq]
      norm_num
    unfold Fold dist0
    rw [ha, hτ]
    have : round (2 * (1 / 2 : ℝ)) = 1 := by norm_num
    rw [this]
    norm_num
  have hmid : Mid 2 := mid_of_fold_row (by norm_num) hfold
  refine ⟨hfold, hmid, ?_⟩
  have := pell_trit_one_of_mid (by norm_num : 1 ≤ 2) hmid
  rwa [jj_two] at this

/-! ## 7. Recurrence and the transfer of GF-569 -/

lemma C_mono (x : ℝ) (d : ℤ) {N M : ℕ} (h : N ≤ M) :
    Phase70Cosine.C x d N ≤ Phase70Cosine.C x d M :=
  Finset.card_le_card (Finset.filter_subset_filter _ (Finset.range_mono h))

lemma C_succ_of (x : ℝ) (d : ℤ) (i : ℕ) (h : Phase70Cosine.trit x i = d) :
    Phase70Cosine.C x d (i + 1) = Phase70Cosine.C x d i + 1 := by
  unfold Phase70Cosine.C
  rw [Finset.card_filter, Finset.card_filter, Finset.sum_range_succ]
  simp [h]

/-- Recurrence of a digit is unboundedness of its count. -/
theorem recurrent_iff_unbounded (x : ℝ) (d : ℤ) :
    (∀ J, ∃ i ≥ J, Phase70Cosine.trit x i = d) ↔ ∀ M, ∃ N, M ≤ Phase70Cosine.C x d N := by
  constructor
  · intro H M
    induction M with
    | zero => exact ⟨0, Nat.zero_le _⟩
    | succ M ih =>
      obtain ⟨N, hN⟩ := ih
      obtain ⟨i, hi, hd⟩ := H N
      refine ⟨i + 1, ?_⟩
      rw [C_succ_of x d i hd]
      have := C_mono x d hi
      omega
  · intro H J
    by_contra hc
    push Not at hc
    obtain ⟨N, hN⟩ := H (J + 1)
    have hsub : (Finset.range N).filter (fun i => Phase70Cosine.trit x i = d) ⊆
        Finset.range J := by
      intro i hi
      rw [Finset.mem_filter] at hi
      rw [Finset.mem_range]
      by_contra hJ
      exact hc i (by omega) hi.2
    have hle : Phase70Cosine.C x d N ≤ J :=
      le_trans (Finset.card_le_card hsub) (by rw [Finset.card_range])
    omega

/-- **Transfer (GF-569, `trit_one_double_count`).**  Recurrence of the middle trit of `2√2`
gives recurrence of both outer trits `0` and `2` of `√2`. -/
theorem outer_recurrence_of_middle
    (H : ∀ J, ∃ i ≥ J, Phase70Cosine.trit (2 * √2) i = 1) :
    (∀ J, ∃ i ≥ J, Phase70Cosine.trit (√2) i = 0) ∧
      (∀ J, ∃ i ≥ J, Phase70Cosine.trit (√2) i = 2) := by
  have hU := (recurrent_iff_unbounded _ _).1 H
  constructor
  · refine (recurrent_iff_unbounded _ _).2 fun M => ?_
    obtain ⟨N, hN⟩ := hU (2 * M + 1)
    refine ⟨N, ?_⟩
    have h1 := Phase70Cosine.trit_one_double_count (√2) N
    have h2 := min_le_left (Phase70Cosine.C (√2) 0 N) (Phase70Cosine.C (√2) 2 N)
    omega
  · refine (recurrent_iff_unbounded _ _).2 fun M => ?_
    obtain ⟨N, hN⟩ := hU (2 * M + 1)
    refine ⟨N, ?_⟩
    have h1 := Phase70Cosine.trit_one_double_count (√2) N
    have h2 := min_le_right (Phase70Cosine.C (√2) 0 N) (Phase70Cosine.C (√2) 2 N)
    omega

/-- Row events at unboundedly many rows give arbitrarily late middle trits of `2√2`. -/
theorem recurrence_of_rows (S : ℕ → Prop)
    (hS : ∀ ℓ, 1 ≤ ℓ → S ℓ → Phase70Cosine.trit (2 * √2) (jj ℓ) = 1)
    (H : ∀ L, ∃ ℓ ≥ L, S ℓ) :
    ∀ J, ∃ i ≥ J, Phase70Cosine.trit (2 * √2) i = 1 := by
  intro J
  obtain ⟨ℓ, hℓ, hS'⟩ := H (J + 1)
  refine ⟨jj ℓ, ?_, hS ℓ (by omega) hS'⟩
  obtain ⟨m, rfl⟩ : ∃ m, ℓ = m + 1 := ⟨ℓ - 1, by omega⟩
  have := jj_ge m
  omega

/-- **Recurrence corollary, exact event.**  If the exact middle-third event holds on
unboundedly many Pell rows, then `2√2` has a trit `1` arbitrarily far out, and `√2` has both
trits `0` and `2` arbitrarily far out. -/
theorem recurrence_of_mid (H : ∀ L, ∃ ℓ ≥ L, Mid ℓ) :
    (∀ J, ∃ i ≥ J, Phase70Cosine.trit (2 * √2) i = 1) ∧
      (∀ J, ∃ i ≥ J, Phase70Cosine.trit (√2) i = 0) ∧
        (∀ J, ∃ i ≥ J, Phase70Cosine.trit (√2) i = 2) := by
  have h1 := recurrence_of_rows Mid (fun _ hℓ h => pell_trit_one_of_mid hℓ h) H
  exact ⟨h1, outer_recurrence_of_middle h1⟩

/-- **Recurrence corollary, folded event.** -/
theorem recurrence_of_fold (H : ∀ L, ∃ ℓ ≥ L, Fold ℓ) :
    (∀ J, ∃ i ≥ J, Phase70Cosine.trit (2 * √2) i = 1) ∧
      (∀ J, ∃ i ≥ J, Phase70Cosine.trit (√2) i = 0) ∧
        (∀ J, ∃ i ≥ J, Phase70Cosine.trit (√2) i = 2) := by
  refine recurrence_of_mid fun L => ?_
  obtain ⟨ℓ, hℓ, hF⟩ := H (L + 1)
  exact ⟨ℓ, by omega, mid_of_fold_row (by omega) hF⟩

/-- **Recurrence corollary, rectangle event.** -/
theorem recurrence_of_rect (H : ∀ L, ∃ ℓ ≥ L, Rect ℓ) :
    (∀ J, ∃ i ≥ J, Phase70Cosine.trit (2 * √2) i = 1) ∧
      (∀ J, ∃ i ≥ J, Phase70Cosine.trit (√2) i = 0) ∧
        (∀ J, ∃ i ≥ J, Phase70Cosine.trit (√2) i = 2) := by
  refine recurrence_of_fold fun L => ?_
  obtain ⟨ℓ, hℓ, hR⟩ := H L
  exact ⟨ℓ, hℓ, fold_of_wide_row (wide_of_rect_row hR)⟩

end NormalityChecker.Phase71Pell
