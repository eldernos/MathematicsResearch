module

public import NormalityChecker.PositivePowerRadix

/-! Rational endpoint certificates for affine transfer of complete radix words. -/

@[expose] public section

open Finset

namespace NormalityChecker.Phase35AffineCertificate

open PositivePowerRadix SimpleNormalityKernel

/-- One phase and division branch uses a delay and an integer turn. -/
structure EndpointRow where
  delay : ℕ
  turn : ℤ

/-- The delayed affine image with its integer turn removed. -/
def EndpointRow.image (row : EndpointRow) (b : ℕ) (p : ℤ) (q : ℕ) (c : ℚ)
    (j : ℕ) (u : ℚ) : ℚ :=
  (b : ℚ) ^ row.delay * (((p : ℚ) * u + c + j) / (q : ℚ)) - row.turn

/-- The padded source length covers the delay and the target word. Both endpoints of
the closed source cell must map strictly inside the target cell after removing the turn. -/
def EndpointRow.Valid (row : EndpointRow) (b L k v w : ℕ) (p : ℤ) (q : ℕ) (c : ℚ)
    (j : ℕ) : Prop :=
  row.delay + k ≤ L ∧
    ∀ e : Fin 2,
      (w : ℚ) / (b : ℚ) ^ k < row.image b p q c j (((v : ℚ) + (e.val : ℚ)) / (b : ℚ) ^ L) ∧
      row.image b p q c j (((v : ℚ) + (e.val : ℚ)) / (b : ℚ) ^ L) < ((w : ℚ) + 1) / (b : ℚ) ^ k

instance (row : EndpointRow) (b L k v w : ℕ) (p : ℤ) (q : ℕ) (c : ℚ) (j : ℕ) :
    Decidable (row.Valid b L k v w p q c j) := by
  unfold EndpointRow.Valid
  infer_instance

private theorem floor_pow_mul_eq_iff {b k w : ℕ} (hb : 0 < b) {t : ℝ} (ht : 0 ≤ t) :
    ⌊(b : ℝ) ^ k * t⌋₊ = w ↔ (w : ℝ) / (b : ℝ) ^ k ≤ t ∧
      t < ((w : ℝ) + 1) / (b : ℝ) ^ k := by
  have hb' : (0 : ℝ) < (b : ℝ) ^ k := pow_pos (by exact_mod_cast hb) _
  rw [Nat.floor_eq_iff (mul_nonneg hb'.le ht), div_le_iff₀ hb', lt_div_iff₀ hb', mul_comm t]

/-- Exact rational endpoint checks force the target word for every real point of the closed
source cell. The two endpoint checks allow a slope of either sign. -/
theorem EndpointRow.sound {row : EndpointRow} {b L k v w : ℕ} {p : ℤ} {q : ℕ} {c : ℚ}
    {j : ℕ} (hb : 0 < b) (hw : w < b ^ k) (hrow : row.Valid b L k v w p q c j) {u : ℝ}
    (hu₀ : (v : ℝ) / (b : ℝ) ^ L ≤ u) (hu₁ : u ≤ ((v : ℝ) + 1) / (b : ℝ) ^ L) :
    ⌊(b : ℝ) ^ k * Int.fract ((b : ℝ) ^ row.delay *
      (((p : ℝ) * u + (c : ℝ) + j) / (q : ℝ)))⌋₊ = w := by
  let f (t : ℝ) := (b : ℝ) ^ row.delay * (((p : ℝ) * t + (c : ℝ) + j) / (q : ℝ)) - row.turn
  let lo := (w : ℝ) / (b : ℝ) ^ k
  let hi := ((w : ℝ) + 1) / (b : ℝ) ^ k
  have hend (e : Fin 2) : lo < f (((v : ℝ) + (e.val : ℝ)) / (b : ℝ) ^ L) ∧
      f (((v : ℝ) + (e.val : ℝ)) / (b : ℝ) ^ L) < hi := by
    obtain ⟨hl, hh⟩ := hrow.2 e
    unfold EndpointRow.image at hl hh
    have hl' := (Rat.cast_lt (K := ℝ)).mpr hl
    have hh' := (Rat.cast_lt (K := ℝ)).mpr hh
    push_cast at hl' hh'
    exact ⟨hl', hh'⟩
  have hleft : lo < f ((v : ℝ) / (b : ℝ) ^ L) ∧ f ((v : ℝ) / (b : ℝ) ^ L) < hi := by
    simpa using hend 0
  have hright : lo < f (((v : ℝ) + 1) / (b : ℝ) ^ L) ∧
      f (((v : ℝ) + 1) / (b : ℝ) ^ L) < hi := by
    simpa using hend 1
  let slope := (b : ℝ) ^ row.delay * (p : ℝ) / (q : ℝ)
  have hlinear (t : ℝ) : f t = slope * t + f 0 := by
    dsimp [f, slope]
    ring
  have hbetween : lo < f u ∧ f u < hi := by
    rcases le_total 0 slope with hpos | hneg
    · have hm : Monotone f := fun a a' ha => by
        rw [hlinear a, hlinear a']
        exact add_le_add_left (mul_le_mul_of_nonneg_left ha hpos) _
      exact ⟨hleft.1.trans_le (hm hu₀), (hm hu₁).trans_lt hright.2⟩
    · have hm : Antitone f := fun a a' ha => by
        rw [hlinear a, hlinear a']
        exact add_le_add_left (mul_le_mul_of_nonpos_left ha hneg) _
      exact ⟨hright.1.trans_le (hm hu₁), (hm hu₀).trans_lt hleft.2⟩
  have hhi : hi ≤ 1 := by
    dsimp [hi]
    rw [div_le_iff₀ (pow_pos (by exact_mod_cast hb) _), one_mul]
    exact_mod_cast Nat.succ_le_of_lt hw
  have hnonneg : 0 ≤ f u := (show 0 ≤ lo by dsimp [lo]; positivity).trans hbetween.1.le
  have hfrac : Int.fract ((b : ℝ) ^ row.delay *
      (((p : ℝ) * u + (c : ℝ) + j) / (q : ℝ))) = f u := by
    rw [← Int.fract_sub_intCast _ row.turn]
    exact Int.fract_eq_self.mpr ⟨hnonneg, hbetween.2.trans_le hhi⟩
  rw [hfrac]
  exact (floor_pow_mul_eq_iff hb hnonneg).mpr ⟨hbetween.1.le, hbetween.2⟩

private theorem fract_pow_mul_add_intCast (b h : ℕ) (u : ℝ) (z : ℤ) :
    Int.fract ((b : ℝ) ^ h * (u + z)) = Int.fract ((b : ℝ) ^ h * u) := by
  rw [mul_add, show (b : ℝ) ^ h * (z : ℝ) = (((b : ℤ) ^ h * z : ℤ) : ℝ) by norm_cast,
    Int.fract_add_intCast]

private theorem shift_add_eq_fract_mul_pow (b : ℕ) (y : ℝ) (n h : ℕ) :
    shift b y (n + h) = Int.fract ((b : ℝ) ^ h * shift b y n) := by
  unfold shift
  rw [pow_add, mul_comm ((b : ℝ) ^ n), mul_assoc]
  conv_lhs => rw [← Int.fract_add_floor ((b : ℝ) ^ n * y)]
  exact fract_pow_mul_add_intCast _ _ _ _

private theorem exists_fin_add_int_mul {q : ℕ} (hq : 0 < q) (m : ℤ) :
    ∃ (j : Fin q) (z : ℤ), m = (j.val : ℤ) + (q : ℤ) * z := by
  have hqz : (0 : ℤ) < q := by exact_mod_cast hq
  let r := (m % (q : ℤ)).toNat
  have hr : (r : ℤ) = m % (q : ℤ) := Int.toNat_of_nonneg (Int.emod_nonneg _ hqz.ne')
  have hrq : r < q := by exact_mod_cast (hr ▸ Int.emod_lt_of_pos m hqz : (r : ℤ) < q)
  refine ⟨⟨r, hrq⟩, m / (q : ℤ), ?_⟩
  change m = (r : ℤ) + (q : ℤ) * (m / (q : ℤ))
  rw [hr]
  exact (Int.emod_add_mul_ediv _ _).symm

/-- The full denominator grid for a rational translation. A smaller table may use just
the phases attained by the radix orbit. -/
def rationalPhase (t : ℚ) (i : Fin t.den) : ℚ := (i.val : ℚ) / t.den

/-- The full grid covers every shift of a rational, including any transient phases. -/
theorem shift_rat_mem_phases (b : ℕ) (t : ℚ) (n : ℕ) :
    ∃ i : Fin t.den, shift b (t : ℝ) n = (rationalPhase t i : ℝ) := by
  obtain ⟨i, z, hz⟩ := exists_fin_add_int_mul t.pos ((b : ℤ) ^ n * t.num)
  have hden : (0 : ℝ) < t.den := by exact_mod_cast t.pos
  have hi : (i.val : ℝ) < t.den := by exact_mod_cast i.isLt
  have hz' : (b : ℝ) ^ n * (t.num : ℝ) = (i.val : ℝ) + (t.den : ℝ) * (z : ℝ) := by
    exact_mod_cast hz
  have he : (b : ℝ) ^ n * (t : ℝ) = (i.val : ℝ) / (t.den : ℝ) + (z : ℝ) := by
    rw [Rat.cast_def, ← mul_div_assoc, hz']
    field_simp
  refine ⟨i, ?_⟩
  rw [shift, he, Int.fract_add_intCast, Int.fract_eq_self.mpr ⟨by positivity, (div_lt_one hden).mpr hi⟩]
  simp [rationalPhase]

private theorem exists_division_branch {b q : ℕ} {p : ℤ} {x y t : ℝ} {c : ℚ} {n : ℕ}
    (hq : 0 < q) (hxy : (q : ℝ) * y = (p : ℝ) * x + t) (hc : shift b t n = (c : ℝ)) :
    ∃ (j : Fin q) (z : ℤ),
      shift b y n = (((p : ℝ) * shift b x n + (c : ℝ) + (j.val : ℝ)) / (q : ℝ)) + z := by
  let a := (b : ℝ) ^ n
  let m : ℤ := p * ⌊a * x⌋ + ⌊a * t⌋ - (q : ℤ) * ⌊a * y⌋
  have hm : (q : ℝ) * shift b y n = (p : ℝ) * shift b x n + (c : ℝ) + (m : ℝ) := by
    rw [← hc]
    change (q : ℝ) * Int.fract (a * y) =
      (p : ℝ) * Int.fract (a * x) + Int.fract (a * t) + (m : ℝ)
    simp only [Int.fract, m]
    push_cast
    linear_combination a * hxy
  obtain ⟨j, z, hmz⟩ := exists_fin_add_int_mul hq m
  have hmz' : (m : ℝ) = (j.val : ℝ) + (q : ℝ) * (z : ℝ) := by exact_mod_cast hmz
  refine ⟨j, z, ?_⟩
  have hqr : (q : ℝ) ≠ 0 := by exact_mod_cast hq.ne'
  rw [eq_comm, ← eq_sub_iff_add_eq, div_eq_iff hqr]
  rw [hmz'] at hm
  linear_combination -hm

/-- A complete source occurrence can be charged to any row giving a target occurrence.
Attaching that row to the target start makes the charge injective. -/
theorem completeWordCount_le_of_delays {ι : Type*} [Fintype ι] {b L k v w : ℕ}
    {x y : ℝ} (hk : 0 < k) (delay : ι → ℕ) (hpad : ∀ i, delay i + k ≤ L)
    (hhit : ∀ n, wordAt b L x n = v → ∃ i, wordAt b k y (n + delay i) = w)
    (N H : ℕ) :
    completeWordCount b L x v N H ≤ Fintype.card ι * completeWordCount b k y w N H := by
  classical
  let source := completeWordStarts b L x v N H
  let target := completeWordStarts b k y w N H
  have hex (n : {n // n ∈ source}) : ∃ i, n.val + delay i ∈ target := by
    obtain ⟨⟨hlo, _⟩, hend, hword⟩ := by simpa [source, completeWordStarts] using n.property
    obtain ⟨i, hi⟩ := hhit n.val hword
    have hpad' := hpad i
    exact ⟨i, mem_filter.mpr ⟨mem_Ico.mpr ⟨by omega, by omega⟩, by omega, hi⟩⟩
  choose row hrow using hex
  have hcount : source.attach.card ≤ (target ×ˢ (univ : Finset ι)).card := by
    refine card_le_card_of_injOn (fun n : {n // n ∈ source} => (n.val + delay (row n), row n))
      (fun n _ => mem_product.mpr ⟨hrow n, mem_univ _⟩) ?_
    intro n _ m _ heq
    have hi : row n = row m := congrArg Prod.snd heq
    have hn : n.val + delay (row n) = m.val + delay (row m) := congrArg Prod.fst heq
    rw [hi] at hn
    exact Subtype.ext (Nat.add_right_cancel hn)
  simpa [source, target, completeWordCount, Nat.mul_comm] using hcount

/-- A checked table for every supplied phase and division branch transfers complete word
counts on the same window. The phase variable `t` is the translation after multiplication by
`q`, so an affine map `y = (p / q) * x + s` uses `t = q * s`. -/
theorem completeWordCount_le_of_affine_certificate {b L k v w q P : ℕ} {p : ℤ} {x y t : ℝ}
    (hb : 0 < b) (hq : 0 < q) (hk : 0 < k) (hw : w < b ^ k)
    (hxy : (q : ℝ) * y = (p : ℝ) * x + t)
    (phase : Fin P → ℚ) (hphase : ∀ n, ∃ i, shift b t n = (phase i : ℝ))
    (row : Fin P → Fin q → EndpointRow) (hrow : ∀ i j, (row i j).Valid b L k v w p q (phase i) j)
    (N H : ℕ) :
    completeWordCount b L x v N H ≤ (P * q) * completeWordCount b k y w N H := by
  let delay (ij : Fin P × Fin q) := (row ij.1 ij.2).delay
  have hhit (n : ℕ) (hn : wordAt b L x n = v) : ∃ ij, wordAt b k y (n + delay ij) = w := by
    obtain ⟨i, hi⟩ := hphase n
    obtain ⟨j, z, hj⟩ := exists_division_branch hq hxy hi
    obtain ⟨hlo, hhi⟩ := (floor_pow_mul_eq_iff hb (Int.fract_nonneg _)).mp hn
    refine ⟨(i, j), ?_⟩
    rw [wordAt, shift_add_eq_fract_mul_pow, hj, fract_pow_mul_add_intCast]
    exact EndpointRow.sound hb hw (hrow i j) hlo hhi.le
  simpa using completeWordCount_le_of_delays hk delay (fun ij => (hrow ij.1 ij.2).1) hhit N H

/-- The length-17 binary word of value 8968 forces the word `001` in `x / 3` at a
delay of 3, 8, or 13. The rational endpoint checks reduce in the kernel. -/
theorem completeWordCount_div_three_001 (x : ℝ) (N H : ℕ) :
    completeWordCount 2 17 x 8968 N H ≤ 3 * completeWordCount 2 3 (x / 3) 1 N H := by
  let row (_ : Fin 1) : Fin 3 → EndpointRow := ![⟨3, 0⟩, ⟨8, 91⟩, ⟨13, 5648⟩]
  have hrow : ∀ i j, (row i j).Valid 2 17 3 8968 1 1 3 0 j := by decide +kernel
  simpa using completeWordCount_le_of_affine_certificate (b := 2) (L := 17) (k := 3) (v := 8968)
    (w := 1) (q := 3) (p := 1) (x := x) (y := x / 3) (t := 0)
    (by decide) (by decide) (by decide) (by decide) (by push_cast; ring)
    (fun _ => 0) (fun n => ⟨0, by simp [shift]⟩) row hrow N H

end NormalityChecker.Phase35AffineCertificate
