module

public import NormalityChecker.Phase75Bridge
public import NormalityChecker.Correlations
public import NormalityChecker.ExpansionArchitecture

@[expose] public section

open NormalityChecker

/-! Finite simultaneous Taylor tests for stage j+1 (zero-based stage and label indices).
The valuation and pair arguments adapt Phase75Cancel to frequencies up to R². -/
namespace NormalityChecker.Phase76Pool
open Finset Phase75Cancel Phase75Gram Phase75Bridge
open scoped ComplexConjugate
noncomputable section

variable {p R b h M L k t s u v K J : ℕ}

theorem square_room (hr : 32 ≤ R) : R^2 < 2^R := by
  induction R, hr using Nat.le_induction with
  | base => norm_num
  | succ r hr ih => rw [pow_succ 2 r]; nlinarith

private theorem val_lt [Fact p.Prime] {x k : ℕ} (hx : 0 < x) (h : x < p^k) :
    multiplicity p x < k := by
  by_contra! e
  exact (not_le.mpr h) (Nat.le_of_dvd hx ((multiplicity_dvd_iff_le hx.ne').mpr e))

private theorem vmul (hp : p.Prime) {x y : ℕ} (hx : 0 < x) (hy : 0 < y) :
    multiplicity p (x*y) = multiplicity p x + multiplicity p y :=
  multiplicity_mul hp.prime (Nat.finiteMultiplicity_iff.mpr ⟨hp.ne_one, mul_pos hx hy⟩)

theorem ordered_sq (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R) (hr : 32 ≤ R)
    (hb : 1 < b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 0 < h) (hhR : h ≤ R^2)
    (hu : Entry p R u) (hv : Entry p R v) (huv : u < v) (hM : p^(16*R) ≤ M) (N : ℕ) :
    ‖∑ n ∈ range N, E ((h : ℝ) * (b : ℝ)^(M+n) *
      (term (idx p R u) - term (idx p R v)))‖ < (p : ℝ)^(12*R) := by
  let _ : Fact p.Prime := ⟨hp⟩
  have hc := hp.coprime_iff_not_dvd.mpr (Nat.not_dvd_of_pos_of_lt (by omega) hbp)
  obtain ⟨hroom,hw⟩ := cut_room hp hp5 hpR hu hv hM
  obtain ⟨C,hC,hcp,hcw,he⟩ := clear_cut hb h3 hc hroom
  obtain ⟨hd,hde,hvv⟩ := bracket_val hp hp5 hpR hu hv huv
  simp_rw [phase_eq hp hu hv huv he]
  apply rational_bound hp hp5 hpR hb hbp (mul_pos hu.pos hv.pos)
    (hu.unit.mul_right hv.unit) hw (by positivity)
    (dvd_mul_of_dvd_left (dvd_mul_of_dvd_right hcw _) _)
  rw [vmul hp (by positivity) hd, vmul hp (by positivity) hC, vmul hp (by decide) hh,
    multiplicity_eq_zero_of_not_dvd (hp.coprime_iff_not_dvd.mp hcp),
    multiplicity_eq_zero_of_not_dvd (Nat.not_dvd_of_pos_of_lt (by decide : 0 < 2)
      (by omega : 2 < p)), hde]
  have small : h < p^R := hhR.trans_lt (lt_of_lt_of_le (square_room hr)
    (Nat.pow_le_pow_left hp.two_le _))
  have := val_lt hh small
  omega

theorem pair_sq (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R) (hr : 32 ≤ R)
    (hb : 1 < b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 0 < h) (hhR : h ≤ R^2)
    (hu : Entry p R u) (hv : Entry p R v) (huv : u ≠ v) (hM : p^(16*R) ≤ M) (N : ℕ) :
    ‖∑ n ∈ range N, vector p R b h M u n * (starRingEnd ℂ) (vector p R b h M v n)‖ <
      (p : ℝ)^(12*R) := by
  have aux {i j : ℕ} (hi : Entry p R i) (hj : Entry p R j) (hij : i < j) :
      ‖∑ n ∈ range N, vector p R b h M i n * (starRingEnd ℂ) (vector p R b h M j n)‖ <
        (p : ℝ)^(12*R) := by
    simpa only [mul_sub, E_sub, vector] using
      ordered_sq hp hp5 hpR hr hb hbp h3 hh hhR hi hj hij hM N
  rcases lt_or_gt_of_ne huv with h | h
  · exact aux hu hv h
  · rw [← Complex.norm_conj, map_sum]
    simpa only [map_mul, starRingEnd_self_apply, mul_comm] using aux hv hu h

theorem menu_sq {t s : ℕ} (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R) (hr : 32 ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hhR : h ≤ R^2)
    (ht : menu p t ≤ p^(2*R)) (hs : menu p s ≤ p^(2*R)) (hne : t ≠ s)
    (hM : p^(16*R) ≤ M) (N : ℕ) :
    ‖∑ n ∈ range N, vector p R b h M (menu p t) n *
      (starRingEnd ℂ) (vector p R b h M (menu p s) n)‖ / (M : ℝ) <
        1 / (p : ℝ)^(4*R) := by
  have hd : menu p t ≠ menu p s := by
    unfold menu
    have hpos : 0 < 6*p*(p-1) := by have : 0 < p-1 := by omega
                                    positivity
    exact fun e => hne (Nat.eq_of_mul_eq_mul_left hpos (Nat.add_left_cancel e))
  have H := pair_sq hp hp5 hpR hr (by omega) hbp h3 hh hhR
    (menu_entry hp t ht) (menu_entry hp s hs) hd hM N
  have hp0 := hp.pos
  have hm : 0 < M := lt_of_lt_of_le (by positivity) hM
  rw [div_lt_div_iff₀ (by positivity) (by positivity), one_mul]
  apply (mul_lt_mul_of_pos_right H (by positivity : 0 < (p : ℝ)^(4*R))).trans_le
  rw [← pow_add, show 12*R+4*R = 16*R by omega]
  exact_mod_cast hM

theorem cross_sq (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R) (hr : 32 ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hhR : h ≤ R^2)
    (hm : p^(16*R) ≤ M) :
    ∀ i ∈ entries p R, ∀ j ∈ entries p R, i ≠ j →
      ‖∑ n ∈ range M, active p R b h M j n * conj (active p R b h M i n)‖ ≤
        M * (1 / (p : ℝ)^(4*R)) := by
  intro i hi j hj hij
  have hM : 0 < M := lt_of_lt_of_le (by positivity) hm
  rw [mul_comm (M : ℝ), ← div_le_iff₀ (by positivity : (0 : ℝ) < M)]
  exact (menu_sq hp h5 hR hr hb hbp h3 hh hhR ((mem_entries h5).mp hj)
    ((mem_entries h5).mp hi) hij.symm hm M).le

def pool (p R K : ℕ) (i : Fin K) : Finset ℕ :=
  (entries p R).filter fun t => t % K = i.val

theorem pool_size (hp : 5 ≤ p) (hr : 32 ≤ R) (hk : K ≤ R) (i : Fin K) :
    (pool p R K i).Nonempty ∧ (entries p R).card ≤ 2*K*(pool p R K i).card := by
  have hK : 0 < K := i.pos
  let B := (entries p R).card
  have hB : K ≤ B := by
    have h1 : 6*K ≤ p^(2*R-2) := calc
      _ ≤ R^2 := by nlinarith
      _ ≤ 2^R := (square_room hr).le
      _ ≤ p^(2*R-2) := by gcongr <;> omega
    have := h1.trans (entries_card hp (by omega))
    unfold B
    omega
  have inj : B / K ≤ (pool p R K i).card := by
    rw [← card_range (B / K)]
    apply card_le_card_of_injOn (fun n => K*n+i.val)
    · intro n hn
      have hn' := mem_range.mp hn
      have h := (Nat.mul_le_mul_left K hn').trans (Nat.mul_div_le B K)
      rw [Nat.mul_succ] at h
      apply mem_filter.mpr
      refine ⟨?_, by rw [Nat.mul_add_mod, Nat.mod_eq_of_lt i.isLt]⟩
      apply mem_range.mpr
      unfold B entries at h
      rw [card_range] at h
      dsimp only
      omega
    · intro x _ y _ h
      exact Nat.eq_of_mul_eq_mul_left hK (Nat.add_right_cancel h)
  have h1 : 1 ≤ B / K := (Nat.le_div_iff_mul_le hK).mpr (by simpa using hB)
  refine ⟨card_pos.mp (h1.trans inj), ?_⟩
  calc
    B ≤ K*(B/K+1) := (Nat.lt_mul_div_succ _ hK).le
    _ ≤ K*(2*(pool p R K i).card) := Nat.mul_le_mul_left _ (by omega)
    _ = _ := by ring

theorem restricted (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R) (hr : 32 ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hhR : h ≤ R^2)
    (hm : p^(16*R) ≤ M) (hl : L ≤ M) (f : ℕ → ℂ) (hf : ∀ n, ‖f n‖ ≤ 1)
    (S : Finset ℕ) (hne : S.Nonempty) (hs : S ⊆ entries p R) :
    (∑ t ∈ S, score M L (active p R b h M t) f ^ 2) / S.card ≤
      1 / (S.card : ℝ) + 1 / (p : ℝ)^(4*R) :=
  partial_shell S hne M L (lt_of_lt_of_le (by positivity) hm) hl _ f
    (fun _ _ n => (vector_norm _ _ _ _ _ _ n).le) hf _ (by positivity)
    (fun i hi j hj => cross_sq hp h5 hR hr hb hbp h3 hh hhR hm i (hs hi) j (hs hj))

theorem pool_mean (hp : 5 ≤ p) (hr : 32 ≤ R) (hk : K ≤ R) (i : Fin K) :
    1 / ((pool p R K i).card : ℝ) + 1 / (p : ℝ)^(4*R) ≤ 350 * K / 25^R := by
  obtain ⟨hne,hs⟩ := pool_size hp hr hk i
  have hb : (0 : ℝ) < (entries p R).card := by exact_mod_cast (entries_nonempty p R).card_pos
  have hc : (0 : ℝ) < (pool p R K i).card := by exact_mod_cast hne.card_pos
  have hK : (1 : ℝ) ≤ K := by exact_mod_cast i.pos
  have ht : 1 / ((pool p R K i).card : ℝ) ≤ 2*K / (entries p R).card := by
    rw [div_le_div_iff₀ hc hb, one_mul]
    exact_mod_cast hs
  have hd := mean_bound (p := p) (B := (entries p R).card)
    (by exact_mod_cast hp) (show 1 ≤ R by omega) (by exact_mod_cast entries_card hp (by omega : 1 ≤ R))
  have hδ : (0 : ℝ) ≤ 1 / (p : ℝ)^(4*R) := by positivity
  calc
    _ ≤ 2*K * (1 / ((entries p R).card : ℝ) + 1 / (p : ℝ)^(4*R)) := by
      rw [mul_add, ← mul_div_assoc, mul_one]
      exact add_le_add ht (le_mul_of_one_le_left hδ (by linarith))
    _ ≤ 2*K * (175 / 25^R) := by gcongr
    _ = _ := by ring

def amplitude (b h M L : ℕ) (x : ℝ) := ‖∑ n ∈ range L, wave b h M x n‖ / M

theorem reflect (x : ℝ) : amplitude b h M L (-x) = amplitude b h M L x := by
  simp only [amplitude, wave, mul_neg, E_neg, ← map_sum, Complex.norm_conj]

theorem signed_score (a : ℤ) (x : ℝ) :
    amplitude b h M L (x + a * piece p R t) =
      score M L (active p R b (h*a.natAbs) M t)
        (wave b h M (if a < 0 then x else -x)) := by
  have aux (z : ℝ) : amplitude b h M L (z - a.natAbs * piece p R t) =
      score M L (active p R b (h*a.natAbs) M t) (wave b h M z) := by
    have e (n : ℕ) :
        (h : ℝ)*b^(M+n)*(z - (a.natAbs : ℝ)*piece p R t) =
        h*(b : ℝ)^(M+n)*z - (↑(h*a.natAbs : ℕ) : ℝ)*b^(M+n)*piece p R t := by
      push_cast
      ring
    simp only [amplitude, wave, e, E_sub, score, active, vector]
    rfl
  rw [← aux]
  split
  · next ha =>
    have hg : (a : ℝ) = -(a.natAbs : ℝ) := by
      exact_mod_cast (show a = -(a.natAbs : ℤ) by omega)
    rw [hg, neg_mul, ← sub_eq_add_neg]
  · next ha =>
    have hg : (a : ℝ) = (a.natAbs : ℝ) := by
      rw [← Int.cast_natCast (R := ℝ) a.natAbs, Int.natAbs_of_nonneg (by omega)]
    rw [hg, ← reflect (b := b) (h := h) (M := M) (L := L) (x + _), neg_add, sub_eq_add_neg]

theorem signed_moment (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R) (hr : 32 ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hhR : h ≤ R)
    (hk : 16*R^2 ≤ k) (hl : L ≤ 2^k) (hK : K ≤ R) (i : Fin K)
    (x : ℝ) (a : ℤ) (ha : a ≠ 0) (haR : a.natAbs ≤ R) :
    (∑ t ∈ pool p R K i, amplitude b h (2^k) L (x + a * piece p R t) ^ 2) /
      (pool p R K i).card ≤ 350 * K / 25^R := by
  simp_rw [signed_score]
  have hM : p^(16*R) ≤ 2^k := calc
    _ ≤ (2^R)^(16*R) := Nat.pow_le_pow_left (hR.trans Nat.lt_two_pow_self.le) _
    _ = 2^(16*R^2) := by rw [← pow_mul]; ring_nf
    _ ≤ 2^k := Nat.pow_le_pow_right (by decide) hk
  have hh' : 1 ≤ h*a.natAbs := Nat.mul_pos hh (by omega)
  refine le_trans ?_ (pool_mean h5 hr hK i)
  exact restricted hp h5 hR hr hb hbp h3 hh' (by rw [sq]; gcongr) hM hl _
    (fun n => (wave_norm _ _ _ _ n).le) _ (pool_size h5 hr hK i).1 (filter_subset _ _)

abbrev Tuple (K : ℕ) := Fin K → ℕ

def tuples (p R K : ℕ) : Finset (Tuple K) := Fintype.piFinset (pool p R K)

theorem tuples_ne (hp : 5 ≤ p) (hr : 32 ≤ R) (hk : K ≤ R) : (tuples p R K).Nonempty :=
  Fintype.piFinset_nonempty.mpr fun i => (pool_size hp hr hk i).1

/-- Swap the auxiliary uniform draw and the i-th coordinate. -/
theorem average (P : Fin K → Finset ℕ) (hne : ∀ i, (P i).Nonempty)
    (i : Fin K) (f : Tuple K → ℝ) (C : ℝ)
    (hf : ∀ x ∈ Fintype.piFinset P, (∑ t ∈ P i, f (Function.update x i t)) / (P i).card ≤ C) :
    (∑ x ∈ Fintype.piFinset P, f x) / (Fintype.piFinset P).card ≤ C := by
  let S := Fintype.piFinset P
  let swap := fun z : Tuple K × ℕ => (Function.update z.1 i z.2, z.1 i)
  have maps (z : Tuple K × ℕ) (hz : z ∈ S ×ˢ P i) : swap z ∈ S ×ˢ P i := by
    obtain ⟨hx,ht⟩ := mem_product.mp hz
    have h := Fintype.mem_piFinset.mp hx
    refine mem_product.mpr ⟨Fintype.mem_piFinset.mpr ?_, h i⟩
    intro j
    by_cases e : j = i
    · subst j
      simpa [swap] using ht
    · simpa [swap, e] using h j
  have inv (z : Tuple K × ℕ) (_ : z ∈ S ×ˢ P i) : swap (swap z) = z := by simp [swap]
  have eq : (∑ z ∈ S ×ˢ P i, f (Function.update z.1 i z.2)) =
      ∑ z ∈ S ×ˢ P i, f z.1 :=
    sum_bij' (fun z _ => swap z) (fun z _ => swap z) maps maps inv inv (fun _ _ => rfl)
  rw [sum_product, sum_product] at eq
  have hT : (0 : ℝ) < (P i).card := by exact_mod_cast (hne i).card_pos
  have hS : (0 : ℝ) < S.card := by exact_mod_cast (Fintype.piFinset_nonempty.mpr hne).card_pos
  rw [div_le_iff₀ hS]
  apply le_of_mul_le_mul_left _ hT
  calc
    _ = ∑ x ∈ S, ∑ _ ∈ P i, f x := by simp [sum_const, nsmul_eq_mul, mul_sum, S]
    _ = ∑ x ∈ S, ∑ t ∈ P i, f (Function.update x i t) := eq.symm
    _ ≤ ∑ _ ∈ S, C * (P i).card := sum_le_sum fun x hx => (div_le_iff₀ hT).mp (hf x hx)
    _ = _ := by rw [sum_const, nsmul_eq_mul]; unfold S; ring

abbrev Pattern (J : ℕ) := Fin J → ℤ

def coeff (a : Pattern J) (i : ℕ) : ℤ := if h : i < J then a ⟨i,h⟩ else 0

def patterns (R K J : ℕ) : Finset (Pattern J) :=
  (Fintype.piFinset fun _ : Fin J => Icc (-(R : ℤ)) (R : ℤ)).filter fun a =>
    ∃ i : Fin K, coeff a i ≠ 0

theorem patterns_card : (patterns R K J).card ≤ (2*R+1)^J := by
  refine (card_filter_le _ _).trans ?_
  rw [Fintype.card_piFinset]
  have h : (Icc (-(R : ℤ)) R).card = 2*R+1 := by rw [Int.card_Icc]; omega
  simp only [h, prod_const, card_univ, Fintype.card_fin, le_refl]

theorem eligible {a : Pattern J} (ha : a ∈ patterns R K J) :
    ∃ i : Fin K, coeff a i ≠ 0 ∧ (coeff a i).natAbs ≤ R ∧
      ∀ l : Fin K, l < i → coeff a l = 0 := by
  obtain ⟨ht,hi⟩ := mem_filter.mp ha
  let S := univ.filter fun i : Fin K => coeff a i ≠ 0
  have hn : S.Nonempty := by simpa [S, Finset.Nonempty] using hi
  let i := S.min' hn
  have hnz := (mem_filter.mp (S.min'_mem hn)).2
  refine ⟨i,hnz,?_,?_⟩
  · unfold coeff
    split
    · next h =>
      have := mem_Icc.mp (Fintype.mem_piFinset.mp ht ⟨i,h⟩)
      omega
    · simp
  · intro l hl
    by_contra he
    exact (not_le.mpr hl) (S.min'_le l (mem_filter.mpr ⟨mem_univ _, he⟩))

def weighted (p R : ℕ) (a : ℕ → ℤ) (x : Tuple K) :=
  ∑ i : Fin K, (a i : ℝ) * piece p R (x i)

theorem freeze (a : ℕ → ℤ) (x : Tuple K) (i : Fin K) (t : ℕ) :
    weighted p R a (Function.update x i t) =
      (∑ l ∈ univ.erase i, (a l : ℝ) * piece p R (x l)) + a i * piece p R t := by
  unfold weighted
  rw [← sum_erase_add _ _ (mem_univ i), Function.update_self]
  congr 1
  exact sum_congr rfl fun l hl => by simp [(mem_erase.mp hl).1]

abbrev TestKey (J : ℕ) := Label × Pattern J

def suite (p R K J : ℕ) := tests p R ×ˢ patterns R K J

def value (p R : ℕ) (X : Pattern J → ℕ → ℝ) (key : TestKey J) (x : Tuple K) :=
  let ((k,b,h,i,r),a) := key
  amplitude b h (2^k) (r*2^k/R) (X a i + weighted p R (coeff a) x)

theorem tuple_moment (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R) (hr : 32 ≤ R) (hK : K ≤ R)
    (X : Pattern J → ℕ → ℝ) (key : TestKey J) (ht : key ∈ suite p R K J) :
    (∑ x ∈ tuples p R K, value p R X key x ^ 2) / (tuples p R K).card ≤
      350 * K / 25^R := by
  obtain ⟨⟨k,b,h,d,r⟩,a⟩ := key
  obtain ⟨ha,hn⟩ := mem_product.mp ht
  obtain ⟨⟨hk,_⟩,⟨hbp,hb,h3⟩,⟨hh,hhr⟩,_,_,hrr⟩ := mem_tests.mp ha
  obtain ⟨i,hi,hbnd,_⟩ := eligible hn
  apply average (pool p R K) (fun l => (pool_size h5 hr hK l).1) i
  intro x _
  simp only [value, freeze, ← add_assoc]
  exact signed_moment hp h5 hR hr hb hbp h3 hh hhr hk
    (Nat.div_le_of_le_mul (Nat.mul_le_mul_right _ hrr)) hK i _ _ hi hbnd

def delta (j R : ℕ) : ℝ := 5600 * j * (R:ℝ)^6 * (2*R+1 : ℝ)^(j+1) * (4/25 : ℝ)^R

theorem radius_margin (j : ℕ) : j + 32 ≤ radius j := by
  induction j with
  | zero => exact le_rfl
  | succ j ih => have : radius j < radius (j+1) := radius_strict (Nat.lt_succ_self j); omega

/-- At every later stage the radius is exactly 2^s, s the previous radius. -/
theorem later_budget (hs : 32 ≤ s) (hj : J ≤ s) : delta J (2^s) < 1/16 := by
  have he : 13 + s + s*6 + (s+2)*(J+1) + 4 < 2 * 2^s := by
    have h := square_room hs
    nlinarith [Nat.mul_le_mul_left (s+2) hj]
  have hJ : (J : ℝ) ≤ 2^s := by exact_mod_cast hj.trans (Nat.lt_two_pow_self.le)
  have hR : 2 * (2 : ℝ)^s + 1 ≤ 2^(s+2) := by
    rw [pow_add]
    linarith [one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2) (n := s)]
  unfold delta
  rw [Nat.cast_pow, Nat.cast_ofNat]
  calc
    _ ≤ 2^13 * (2:ℝ)^s * (2^s)^6 * (2^(s+2))^(J+1) * (1/2^2)^(2^s) := by
      apply mul_le_mul _ (pow_le_pow_left₀ (by norm_num) (by norm_num) _) (by positivity)
        (by positivity)
      gcongr; norm_num
    _ < 1/16 := by
      rw [div_pow, one_pow, ← mul_div_assoc, mul_one, div_lt_div_iff₀ (by positivity)
        (by norm_num), one_mul, show (16:ℝ) = 2^4 by norm_num,
        ← pow_mul, ← pow_mul, ← pow_mul, ← pow_add, ← pow_add, ← pow_add, ← pow_add]
      exact pow_lt_pow_right₀ (by norm_num) he

theorem stage_budget (j : ℕ) : delta (j+1) (radius j) < 1/16 := by
  cases j with
  | zero => norm_num [delta, radius]
  | succ j =>
    rw [radius]
    exact later_budget (radius_ge j) (by have := radius_margin j; omega)

theorem suite_card (hp : p ≤ R) (hj : J ≤ s+1) :
    (suite p R K J).card ≤ (16 * 4^R * R^4) * (2*R+1)^(s+1) := by
  rw [suite, card_product]
  exact Nat.mul_le_mul (tests_card hp) (patterns_card.trans (Nat.pow_le_pow_right (by omega) hj))

/-- A column may freeze the whole next tuple, and depend on the entire pattern. -/
theorem column (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R) (hr : 32 ≤ R)
    (hK : K ≤ s) (hs : s ≤ R) (hj : J ≤ s+1)
    (X : Pattern J → ℕ → ℝ) (q : TestKey J → Tuple K → ℚ)
    (he : ∀ a ∈ suite p R K J, ∀ x ∈ tuples p R K,
      |(q a x : ℝ) - value p R X a x| ≤ 1 / (4 * (R : ℝ))) :
    ((failures (tuples p R K) (suite p R K J) R q).card : ℝ) ≤
      delta s R * (tuples p R K).card := by
  let S := tuples p R K
  let T := suite p R K J
  have ht : (T.card : ℝ) ≤ (16 * 4^R * (R:ℝ)^4) * (2*R+1 : ℝ)^(s+1) := by
    exact_mod_cast suite_card (K := K) hR hj
  have hne := tuples_ne h5 hr (hK.trans hs)
  have hKs : (K : ℝ) ≤ s := by exact_mod_cast hK
  calc
    _ ≤ ∑ a ∈ T, ((S.filter fun i => bad R (q a i)).card : ℝ) := by
      unfold failures
      exact_mod_cast card_biUnion_le
    _ ≤ ∑ _ ∈ T, (R:ℝ)^2 * (350 * K / 25^R * S.card) :=
      sum_le_sum fun a ha => markov S hne R (by omega) _ (q a) _ (he a ha)
        (tuple_moment hp h5 hR hr (hK.trans hs) X a ha)
    _ ≤ (16 * 4^R * (R:ℝ)^4) * (2*R+1 : ℝ)^(s+1) *
        ((R:ℝ)^2 * (350 * s / 25^R * S.card)) := by
      rw [sum_const, nsmul_eq_mul]
      gcongr
    _ = _ := by unfold delta S; rw [div_pow]; ring

variable {D : ℕ → ℕ} {X : ℕ → ℝ} {j i r : ℕ}

def draws (D : ℕ → ℕ) (j : ℕ) := tuples (primeAt j) (radius j) (D j)
def codes (D : ℕ → ℕ) (j : ℕ) := (draws D j).image Encodable.encode
def unpack (K z : ℕ) : Tuple K := (Encodable.decode z).getD (fun _ => 0)

theorem unpack_code (x : Tuple K) : unpack K (Encodable.encode x) = x := by
  simp [unpack, Encodable.encodek]

def batch (D : ℕ → ℕ) (j : ℕ) := suite (primeAt j) (radius j) (D j) (D (j+1))

def part (j : ℕ) (a : ℕ → ℤ) (x : Tuple K) := weighted (primeAt j) (radius j) a x

def past (D : ℕ → ℕ) (a : ℕ → ℤ) : List ℕ → ℝ
  | [] => 0
  | x :: l => past D a l + part l.length a (unpack (D l.length) x)

def background (D : ℕ → ℕ) (X : ℕ → ℝ) (j : ℕ) (l : List ℕ) (y : ℕ)
    (a : Pattern (D (j+1))) (i : ℕ) :=
  X i + past D (coeff a) l + part (j+1) (coeff a) (unpack (D (j+1)) y)

abbrev Reader (D : ℕ → ℕ) :=
  ∀ j : ℕ, List ℕ → ℕ → TestKey (D (j+1)) → Tuple (D j) → ℚ

def accurate (D : ℕ → ℕ) (X : ℕ → ℝ) (q : Reader D) : Prop :=
  ∀ j l, Legal (codes D) j l → ∀ y ∈ codes D (j+1), ∀ a ∈ batch D j, ∀ x ∈ draws D j,
    |(q j l y a x : ℝ) - value (primeAt j) (radius j) (background D X j l y) a x| ≤
      1 / (4 * (radius j : ℝ))

theorem rational_reader (D : ℕ → ℕ) (X : ℕ → ℝ) : ∃ q, accurate D X q := by
  have aux (j : ℕ) (x : ℝ) : ∃ v : ℚ, |(v : ℝ) - x| ≤ 1 / (4 * (radius j : ℝ)) := by
    have hr := lt_of_lt_of_le (by decide : 0 < 32) (radius_ge j)
    have ht : 0 < 1 / (4 * (radius j : ℝ)) := by positivity
    obtain ⟨v,hl,hu⟩ := exists_rat_btwn (lt_add_of_pos_right x ht)
    exact ⟨v, by rw [abs_of_pos (sub_pos.mpr hl)]; linarith⟩
  choose approx happrox using aux
  exact ⟨fun j l y a x => approx j (value (primeAt j) (radius j) (background D X j l y) a x),
    fun j _ _ _ _ _ _ _ _ => happrox j _⟩

def blocked (D : ℕ → ℕ) (q : Reader D) : Columns := fun j l y =>
  (failures (draws D j) (batch D j) (radius j) (q j l y)).image Encodable.encode

def chosen (D : ℕ → ℕ) (q : Reader D) (j : ℕ) :=
  unpack (D j) (selected (codes D) (blocked D q) j)

def recordOf (D : ℕ → ℕ) (q : Reader D) (j : ℕ) := (run (codes D) (blocked D q) j).past

variable {q : Reader D}

theorem small_column (hd : ∀ j, D j ≤ j+1) (he : accurate D X q)
    (l : List ℕ) (hl : Legal (codes D) j l) (y : ℕ) (hy : y ∈ codes D (j+1)) :
    16 * (blocked D q j l y).card < (codes D j).card := by
  obtain ⟨hp,h5,hR⟩ := prime_spec j
  have hr : j+1 ≤ radius j := by have := radius_margin j; omega
  have hn := tuples_ne h5 (radius_ge j) ((hd j).trans hr)
  have hpos : (0:ℝ) < (draws D j).card := by exact_mod_cast hn.card_pos
  have hc := column hp h5 hR (radius_ge j) (hd j) hr (hd (j+1)) _ _ (he j l hl y hy)
  have ht := hc.trans_lt (mul_lt_mul_of_pos_right (stage_budget j) hpos)
  rw [blocked, codes, card_image_of_injective _ Encodable.encode_injective,
    card_image_of_injective _ Encodable.encode_injective]
  change ((failures (draws D j) (batch D j) (radius j) (q j l y)).card : ℝ) <
    1 / 16 * (draws D j).card at ht
  have : (16:ℝ) * (failures (draws D j) (batch D j) (radius j) (q j l y)).card <
      (draws D j).card := by linarith
  exact_mod_cast this

theorem lookahead (hd : ∀ j, D j ≤ j+1) (he : accurate D X q) (j : ℕ) :
    chosen D q j ∈ draws D j ∧ ∀ a ∈ batch D j,
    value (primeAt j) (radius j)
      (background D X j (recordOf D q j) (selected (codes D) (blocked D q) (j+1))) a
        (chosen D q j) ≤ 2 / (radius j:ℝ) + 1 / (4 * (radius j:ℝ)) := by
  have hn (s : ℕ) : (codes D s).Nonempty := by
    have h := radius_margin s
    exact (tuples_ne (prime_spec s).2.1 (radius_ge s)
      ((hd s).trans (by omega))).image _
  have sel := selection (codes D) (blocked D q) hn (fun _ => small_column hd he)
  obtain ⟨hl,hx,hg⟩ := sel j
  obtain ⟨x,hm,hc⟩ := mem_image.mp hx
  have eq : chosen D q j = x := by rw [chosen, ← hc, unpack_code]
  rw [eq]
  refine ⟨hm,?_⟩
  intro a ha
  have h := he j _ hl _ (sel (j+1)).2.1 a ha x hm
  apply (threshold (lt_of_lt_of_le (by decide : 0 < 32) (radius_ge j)) h).2
  intro hb
  exact hg (mem_image.mpr ⟨x,mem_biUnion.mpr ⟨a,ha,mem_filter.mpr ⟨hm,hb⟩⟩,hc⟩)

theorem history_value (q : Reader D) (a : ℕ → ℤ) (j : ℕ) :
    (recordOf D q j).length = j ∧
      past D a (recordOf D q j) = ∑ s ∈ range j, part s a (chosen D q s) := by
  induction j with
  | zero => exact ⟨rfl, by rw [sum_range_zero]; rfl⟩
  | succ j ih =>
    have hs : recordOf D q (j+1) =
        selected (codes D) (blocked D q) j :: recordOf D q j := rfl
    rw [hs, List.length_cons, past, ih.1, ih.2, sum_range_succ]
    exact ⟨rfl, rfl⟩

abbrev Path (D : ℕ → ℕ) := ∀ j, Tuple (D j)

def prefixValue (X : ℕ → ℝ) (z : Path D) (a : ℕ → ℤ) (j i : ℕ) :=
  X i + ∑ s ∈ range (j+2), part s a (z s)

def restrictTo (J : ℕ) (a : ℕ → ℤ) : Pattern J := fun i => a i

theorem covered {a : ℕ → ℤ} (ha : ∀ l, (a l).natAbs ≤ R)
    (hm : K ≤ J) (hn : ∃ l < K, a l ≠ 0) : restrictTo J a ∈ patterns R K J := by
  apply mem_filter.mpr
  constructor
  · apply Fintype.mem_piFinset.mpr
    intro l
    apply mem_Icc.mpr
    unfold restrictTo
    have := ha l
    omega
  · obtain ⟨l,hl,he⟩ := hn
    exact ⟨⟨l,hl⟩,by simpa [coeff, restrictTo, hl.trans_le hm] using he⟩

theorem prefix_restrict (hm : Monotone D) (z : Path D) (a : ℕ → ℤ) :
    prefixValue X z (coeff (restrictTo (D (j+1)) a)) j i = prefixValue X z a j i := by
  unfold prefixValue
  congr 1
  apply sum_congr rfl
  intro l hl
  have hl' : l ≤ j+1 := Nat.le_of_lt_succ (mem_range.mp hl)
  unfold part weighted
  apply sum_congr rfl
  intro t _
  simp [coeff, restrictTo, t.isLt.trans_le (hm hl')]

theorem grid (hd : ∀ j, D j ≤ j+1) (hm : Monotone D) (he : accurate D X q)
    (hs : InScope j k b h i) (hr : 1 ≤ r) (hr' : r ≤ radius j)
    {a : ℕ → ℤ} (ha : ∀ l, (a l).natAbs ≤ radius j) (hn : ∃ l < D j, a l ≠ 0) :
    amplitude b h (2^k) (r*2^k/radius j) (prefixValue X (chosen D q) a j i) ≤
      2 / (radius j:ℝ) + 1 / (4 * (radius j:ℝ)) := by
  have hu : radius (j+1)^2 = 4^radius j := by
    rw [radius, ← pow_mul, mul_comm, pow_mul]; rfl
  obtain ⟨⟨hlo,hhi⟩,hb,hh,hi⟩ := hs
  rw [hu] at hhi
  have ht : (k,b,h,i,r) ∈ tests (primeAt j) (radius j) :=
    mem_tests.mpr ⟨⟨hlo,hhi⟩,hb,hh,hi,hr,hr'⟩
  let A := restrictTo (D (j+1)) a
  have hA : A ∈ patterns (radius j) (D j) (D (j+1)) :=
    covered ha (hm (Nat.le_succ j)) hn
  have hv := (lookahead hd he j).2 ((k,b,h,i,r),A) (mem_product.mpr ⟨ht,hA⟩)
  rw [← prefix_restrict hm]
  change amplitude _ _ _ _ (X i + ∑ s ∈ range (j+2), part s (coeff A) (chosen D q s)) ≤ _
  rw [sum_range_succ, sum_range_succ, add_right_comm _ (part j _ (chosen D q j)), ← add_assoc, ← add_assoc,
    ← (history_value q (coeff A) j).2]
  exact hv

/-- The denominator m absorbs both the number of labels and their coefficients. -/
theorem term_majorant (n s t : ℕ) (d : ℤ) (hd : d.natAbs ≤ radius (n+s)) :
    |(d:ℝ) * summand (n+s) t| ≤
      (2 / (2:ℝ)^lower s * (1/2:ℝ)^n) / radius (n+s) := by
  let m := indexAt (fun _ => t) (n+s)
  have hm : n + lower s ≤ m := (lower_strict.add_le_nat n s).trans (index_lower _ _)
  have hsq : radius (n+s)^2 ≤ m := calc
    _ ≤ 2^radius (n+s) := (square_room (radius_ge _)).le
    _ ≤ lower (n+s) := Nat.pow_le_pow_right (by decide) (by omega)
    _ ≤ m := index_lower _ _
  have hr : (0:ℝ) < radius (n+s) := by exact_mod_cast (show 0 < radius (n+s) by
    have := radius_ge (n+s); omega)
  have hm' : (radius (n+s) : ℝ)^2 ≤ m := by exact_mod_cast hsq
  have hm0 : (0:ℝ) < m := lt_of_lt_of_le (by positivity) hm'
  have hc : |(d:ℝ)| ≤ radius (n+s) := by
    have : |d| ≤ (radius (n+s) : ℤ) := by rw [← Int.natCast_natAbs]; exact_mod_cast hd
    exact_mod_cast this
  have hpow : (2:ℝ)^(n+lower s) ≤ 3^m :=
    (pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 2) (by norm_num : (2:ℝ) ≤ 3) _).trans
      (pow_le_pow_right₀ (by norm_num) hm)
  change |(d:ℝ) * (2 / ((m:ℝ)*3^m))| ≤ _
  rw [abs_mul, abs_of_pos (by positivity : (0:ℝ) < 2 / ((m:ℝ)*3^m))]
  calc
    _ ≤ (radius (n+s):ℝ) * (2 / ((radius (n+s):ℝ)^2 * 2^(n+lower s))) := by gcongr
    _ = _ := by rw [pow_add, div_pow, one_pow]; field_simp

variable {a : ℕ → ℤ}

theorem part_bound (hd : ∀ j, D j ≤ j+1) (z : Path D)
    (ha : ∀ l, (a l).natAbs ≤ radius s) (n : ℕ) :
    ‖part (n+s) a (z (n+s))‖ ≤ 2 / (2:ℝ)^lower s * (1/2:ℝ)^n := by
  rw [Real.norm_eq_abs]
  have hr := radius_margin (n+s)
  have hr' : (0:ℝ) < radius (n+s) := by exact_mod_cast (show 0 < radius (n+s) by omega)
  have hk : (D (n+s) : ℝ) ≤ radius (n+s) := by
    exact_mod_cast (show D (n+s) ≤ radius (n+s) by have := hd (n+s); omega)
  unfold part weighted
  refine (abs_sum_le_sum_abs _ _).trans ?_
  refine (sum_le_card_nsmul _ _ ((2 / (2:ℝ)^lower s * (1/2:ℝ)^n) / radius (n+s))
    (fun (i : Fin (D (n+s))) _ => term_majorant n s (z (n+s) i) (a i) ((ha i).trans (radius_strict.monotone (by omega))))).trans ?_
  rw [card_univ, Fintype.card_fin, nsmul_eq_mul, ← mul_div_assoc, div_le_iff₀ hr', mul_comm]
  gcongr

def series (z : Path D) (a : ℕ → ℤ) := ∑' j, part j a (z j)

theorem restore (hd : ∀ j, D j ≤ j+1) (z : Path D)
    (ha : ∀ l, (a l).natAbs ≤ radius s) :
    Summable (fun j => part j a (z j)) ∧
    |series z a - ∑ j ∈ range s, part j a (z j)| ≤ 4 / (2:ℝ)^lower s := by
  have hg := summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  have hf := hg.mul_left (2 / (2:ℝ)^lower s)
  have ht : Summable (fun n => part (n+s) a (z (n+s))) :=
    Summable.of_norm_bounded hf (part_bound hd z ha)
  have hs : Summable (fun n => part n a (z n)) := (summable_nat_add_iff s).mp ht
  refine ⟨hs,?_⟩
  rw [series, ← hs.sum_add_tsum_nat_add s, add_sub_cancel_left, ← Real.norm_eq_abs]
  refine (norm_tsum_le_tsum_norm ht.norm).trans ((ht.norm.tsum_le_tsum (part_bound hd z ha) hf).trans ?_)
  rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)]
  ring_nf
  exact le_rfl

theorem perturb (hd : ∀ j, D j ≤ j+1) (z : Path D) (X : ℕ → ℝ)
    (hs : InScope j k b h i) (ha : ∀ l, (a l).natAbs ≤ radius j) (n : ℕ) (hn : n < 2^k) :
    ‖wave b h (2^k) (X i + series z a) n - wave b h (2^k) (prefixValue X z a j i) n‖ ≤
      1 / (radius j : ℝ) := by
  apply wave_change (le_trans (by decide : 1 ≤ 32) (radius_ge j))
  rw [prefixValue, add_sub_add_left_eq_sub]
  have ht := (restore (s := j+2) hd z (a := a)
    (fun l => (ha l).trans (radius_strict.monotone (by omega)))).2
  refine le_trans (mul_le_mul_of_nonneg_left ht (by positivity)) ?_
  rw [← mul_div_assoc, div_le_iff₀ (by positivity), one_mul]
  have hg : 64 * (radius j:ℝ) * h * (b:ℝ)^(2^k+n) ≤ 2^lower (j+2) := by
    exact_mod_cast phase_room hs hn
  linarith

open Filter Topology

theorem full_stage (hd : ∀ j, D j ≤ j+1) (hm : Monotone D) (he : accurate D X q)
    (hs : InScope j k b h i) (ha : ∀ l, (a l).natAbs ≤ radius j) (hne : ∃ l < D j, a l ≠ 0)
    (N : ℕ) (hn : N ≤ 2^k) :
    ‖∑ n ∈ range N, wave b h (2^k) (X i + series (chosen D q) a) n‖ ≤
      (6 / (radius j : ℝ)) * (2:ℝ)^k := by
  have hr := radius_ge j
  have hr0 : (0:ℝ) < radius j := by exact_mod_cast (show 0 < radius j by omega)
  have hM : (radius j : ℝ) ≤ (↑(2^k : ℕ) : ℝ) := by
    have hk := hs.1.1
    exact_mod_cast le_trans (by nlinarith : radius j ≤ k) Nat.lt_two_pow_self.le
  have h1 := one_div_le_one_div_of_le hr0 hM
  have h2 := one_div_le_one_div_of_le hr0 (show (radius j:ℝ) ≤ 4*radius j by linarith)
  have hg := grid_to_shell (2^k) (radius j) (by positivity) (by omega)
    (wave b h (2^k) (prefixValue X (chosen D q) a j i))
    (wave b h (2^k) (X i + series (chosen D q) a))
    (2 / (radius j:ℝ) + 1 / (4 * (radius j:ℝ))) (1 / (radius j:ℝ))
    (by positivity) (by positivity) (fun n _ => (wave_norm _ _ _ _ n).le)
    (perturb hd _ X hs ha) (fun _ hl hu => grid hd hm he hs hl hu ha hne) N hn
  refine hg.trans ?_
  rw [Nat.cast_pow, Nat.cast_ofNat] at h1 ⊢
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  simp only [div_eq_mul_inv] at h1 h2 ⊢
  linarith only [h1,h2]

theorem limit_pos (hd : ∀ j, D j ≤ j+1) (hm : Monotone D) (hu : ∀ l, ∃ j, l < D j)
    (he : accurate D X q) (ha : ∀ l, (a l).natAbs ≤ R) (hne : ∃ l, a l ≠ 0)
    (hi : 1 ≤ i) (hb : 3 ≤ b) (h3 : 3 ∣ b) (hh : 1 ≤ h) :
    Tendsto (fun N : ℕ =>
      (∑ n ∈ range N, E ((h:ℝ) * (b:ℝ)^n * (X i + series (chosen D q) a))) / (N:ℂ))
      atTop (𝓝 0) := by
  apply dyadic_limit (fun n => E ((h:ℝ) * (b:ℝ)^n * (X i + series (chosen D q) a)))
  intro ε hε
  obtain ⟨t,ht⟩ := exists_nat_gt (6 / ε)
  obtain ⟨p,hbp,hp⟩ := Nat.exists_infinite_primes (b+1)
  obtain ⟨l,hl⟩ := hne
  obtain ⟨w,hw⟩ := hu l
  let s := t + p + h + i + R + w
  refine ⟨16 * radius s ^ 2, ?_⟩
  intro k hk N hn
  obtain ⟨j,hs,hlo,hhi⟩ := stage_cover hk
  have hsr : s ≤ radius j := hs.trans (radius_strict.id_le j)
  unfold s at hsr hs
  have hpp : p ≤ primeAt j := Nat.le_findGreatest (by omega : p ≤ radius j) hp
  have hscope : InScope j k b h i :=
    ⟨⟨hlo,hhi⟩,⟨by omega,hb,h3⟩,⟨hh,by omega⟩,hi,by omega⟩
  have hnow : ∃ l < D j, a l ≠ 0 := ⟨l,hw.trans_le (hm (by omega)),hl⟩
  refine (full_stage hd hm he hscope (fun l => (ha l).trans (by omega)) hnow N hn).trans
    (mul_le_mul_of_nonneg_right ?_ (by positivity))
  have htr : (t:ℝ) ≤ radius j := by exact_mod_cast (show t ≤ radius j by omega)
  have hr : (0:ℝ) < radius j := by exact_mod_cast (show 0 < radius j by omega)
  rw [div_le_iff₀ hr, mul_comm]
  exact (div_le_iff₀ hε).mp (ht.le.trans htr)

theorem limit_signed (hd : ∀ j, D j ≤ j+1) (hm : Monotone D) (hu : ∀ l, ∃ j, l < D j)
    (he : accurate D X q) (ha : ∀ l, (a l).natAbs ≤ R) (hne : ∃ l, a l ≠ 0)
    (hi : 1 ≤ i) (hb : 3 ≤ b) (h3 : 3 ∣ b) {v : ℤ} (hv : v ≠ 0) :
    Tendsto (fun N : ℕ =>
      (∑ n ∈ range N, E ((v:ℝ) * (b:ℝ)^n * (X i + series (chosen D q) a))) / (N:ℂ))
      atTop (𝓝 0) := by
  obtain ⟨d,hd'⟩ := Int.eq_nat_or_neg v
  have hpos : 1 ≤ d := by omega
  have H := limit_pos hd hm hu he ha hne hi hb h3 hpos
  rcases hd' with e | e
  · simpa only [e, Int.cast_natCast] using H
  · have hc : Tendsto (fun N : ℕ =>
        conj ((∑ n ∈ range N, E ((d:ℝ) * (b:ℝ)^n * (X i + series (chosen D q) a))) / (N:ℂ)))
        atTop (𝓝 (conj (0:ℂ))) := H.star
    simpa only [e, Int.cast_neg, Int.cast_natCast, neg_mul, E_neg, map_div₀, map_sum,
      map_natCast, map_zero] using hc

/-- One path before every bounded nonzero coefficient sequence and every input. -/
theorem all_patterns (hd : ∀ j, D j ≤ j+1) (hm : Monotone D) (hu : ∀ l, ∃ j, l < D j)
    (X : ℕ → ℝ) :
    ∃ z : Path D, (∀ j, z j ∈ draws D j) ∧
      ∀ (a : ℕ → ℤ) (R : ℕ), (∀ l, (a l).natAbs ≤ R) → (∃ l, a l ≠ 0) →
        Summable (fun j => part j a (z j)) ∧
        ∀ i b : ℕ, 3 ≤ b → 3 ∣ b → NormalityChecker.NormalIn b (X i + series z a) := by
  obtain ⟨q,he⟩ := rational_reader D (fun i => X (i-1))
  refine ⟨chosen D q,fun j => (lookahead hd he j).1,?_⟩
  intro a R ha hn
  refine ⟨(restore (s := R) hd (chosen D q) (a := a)
    (fun l => (ha l).trans (radius_strict.id_le R))).1,?_⟩
  intro i b hb h3
  apply NormalityChecker.normal_of_fourier (by omega)
  intro v hv
  have ht := limit_signed hd hm hu he ha hn (show 1 ≤ i+1 by omega) hb h3 hv
  unfold NormalityChecker.mean
  simpa only [Nat.add_sub_cancel, mul_assoc, NormalityChecker.phase, E] using ht

/-! Absolute convergence permits regrouping by label. Inactive cells contribute zero. -/
def cell (z : Path D) (j l : ℕ) : ℝ :=
  if h : l < D j then summand j (z j ⟨l,h⟩) else 0

def labelSum (z : Path D) (l : ℕ) := ∑' j, cell z j l

theorem cell_nonneg (z : Path D) (j l : ℕ) : 0 ≤ cell z j l := by
  unfold cell
  split
  · unfold summand piece term
    positivity
  · exact le_rfl

theorem row_eq (z : Path D) (a : ℕ → ℤ) (j : ℕ) :
    (∑' l, (a l:ℝ) * cell z j l) = part j a (z j) := by
  rw [tsum_eq_sum (s := range (D j)) (fun l hl => by simp [cell, mt mem_range.mpr hl]),
    ← Fin.sum_univ_eq_sum_range]
  unfold part weighted
  exact sum_congr rfl fun l _ => by simp [cell, l.isLt, summand]

theorem absolute (hd : ∀ j, D j ≤ j+1) (z : Path D) (ha : ∀ l, (a l).natAbs ≤ R) :
    Summable (Function.uncurry fun j l => (a l:ℝ) * cell z j l) := by
  let A (l : ℕ) : ℤ := |a l|
  have hA : ∀ l, (A l).natAbs ≤ radius R := by
    intro l
    unfold A
    rw [← Int.natCast_natAbs, Int.natAbs_natCast]
    exact (ha l).trans (radius_strict.id_le R)
  apply Summable.of_norm
  apply (summable_prod_of_nonneg (fun _ => norm_nonneg _)).mpr
  constructor
  · intro j
    apply summable_of_ne_finset_zero (s := range (D j))
    intro l hl
    simp [cell, mt mem_range.mpr hl]
  · apply (restore hd z hA).1.congr
    intro j
    rw [← row_eq]
    apply tsum_congr
    intro l
    simp [A, Real.norm_eq_abs, abs_of_nonneg (cell_nonneg z j l)]

theorem regroup (hd : ∀ j, D j ≤ j+1) (z : Path D) (ha : ∀ l, (a l).natAbs ≤ R) :
    Summable (fun l => (a l:ℝ) * labelSum z l) ∧
    (∑' l, (a l:ℝ) * labelSum z l) = series z a := by
  have hab := absolute hd z ha
  have hswap : Summable (fun t : ℕ × ℕ => (a t.1:ℝ) * cell z t.2 t.1) :=
    hab.prod_symm
  constructor
  · exact hswap.prod.congr fun l => by simp only [tsum_mul_left, labelSum]
  · calc
      _ = ∑' l, ∑' j, (a l:ℝ) * cell z j l := by simp only [tsum_mul_left, labelSum]
      _ = ∑' j, ∑' l, (a l:ℝ) * cell z j l := Summable.tsum_comm
        (f := fun j l => (a l:ℝ) * cell z j l) hab
      _ = _ := tsum_congr (row_eq z a)

theorem universal_labels (hd : ∀ j, D j ≤ j+1) (hm : Monotone D) (hu : ∀ l, ∃ j, l < D j)
    (X : ℕ → ℝ) :
    ∃ z : Path D, (∀ j, z j ∈ draws D j) ∧
      (∀ l, Summable fun j => cell z j l) ∧
      ∀ (a : ℕ → ℤ) (R : ℕ), (∀ l, (a l).natAbs ≤ R) →
        Summable (fun l => (a l:ℝ) * labelSum z l) ∧
        ((∃ l, a l ≠ 0) → ∀ i b : ℕ, 3 ≤ b → 3 ∣ b →
          NormalityChecker.NormalIn b (X i + ∑' l, (a l:ℝ) * labelSum z l)) := by
  obtain ⟨z,hz,h⟩ := all_patterns hd hm hu X
  refine ⟨z,hz,?_,?_⟩
  · intro l
    have ht := absolute (R := 1) hd z (a := fun _ => 1) (by simp)
    simpa using ht.prod_symm.prod_factor l
  · intro a R ha
    obtain ⟨hs,he⟩ := regroup hd z ha
    rw [he]
    exact ⟨hs,fun hn => (h a R ha hn).2⟩

/-- Complete a family algebraically. Label zero is the remainder of a prescribed total. -/
def completed (T : ℝ) (z : Path D) : ℕ → ℝ
  | 0 => T - ∑' l, labelSum z l
  | l+1 => labelSum z l

theorem reduce (hd : ∀ j, D j ≤ j+1) (z : Path D) (T : ℝ) (c : ℕ → ℤ)
    (hc : ∀ l, (c l).natAbs ≤ R) :
    Summable (fun l => (c l:ℝ) * completed T z l) ∧
    (∑' l, (c l:ℝ) * completed T z l) =
      (c 0:ℝ)*T + ∑' l, ((c (l+1) - c 0 : ℤ):ℝ) * labelSum z l := by
  have hp := (regroup (a := fun l => c (l+1)) hd z (fun l => hc (l+1))).1
  have hz := (regroup (a := fun _ => c 0) hd z (fun _ => hc 0)).1
  have hs : Summable (fun l => (c l:ℝ) * completed T z l) :=
    (summable_nat_add_iff 1).mp hp
  refine ⟨hs,?_⟩
  rw [← hs.sum_add_tsum_nat_add 1, sum_range_one]
  simp only [completed, Int.cast_sub, sub_mul, hp.tsum_sub hz, tsum_mul_left]
  ring

def translations (X : ℕ → ℝ) (T : ℝ) (n : ℕ) :=
  X (Nat.unpair n).1 + ((Encodable.decode (α := ℤ) (Nat.unpair n).2).getD 0 : ℤ) * T

/-- No effectiveness requirement. The total is fixed before choosing the path.
The conclusion makes no assertion about the constant mode. -/
theorem universal_completed (hd : ∀ j, D j ≤ j+1) (hm : Monotone D)
    (hu : ∀ l, ∃ j, l < D j) (X : ℕ → ℝ) (T : ℝ) :
    ∃ z : Path D, (∀ j, z j ∈ draws D j) ∧
      (∀ l, Summable fun j => cell z j l) ∧
      ∀ (c : ℕ → ℤ) (R : ℕ), (∀ l, (c l).natAbs ≤ R) →
        Summable (fun l => (c l:ℝ) * completed T z l) ∧
        ((∃ l, c l ≠ c 0) → ∀ i b : ℕ, 3 ≤ b → 3 ∣ b →
          NormalityChecker.NormalIn b (X i + ∑' l, (c l:ℝ) * completed T z l)) := by
  obtain ⟨z,hz,hs,h⟩ := universal_labels hd hm hu (translations X T)
  refine ⟨z,hz,hs,?_⟩
  intro c R hc
  obtain ⟨hsum,eq⟩ := reduce hd z T c hc
  refine ⟨hsum,?_⟩
  intro hne i b hb h3
  let a (l : ℕ) := c (l+1) - c 0
  have ha : ∀ l, (a l).natAbs ≤ R+R :=
    fun l => (Int.natAbs_sub_le _ _).trans (Nat.add_le_add (hc (l+1)) (hc 0))
  have hn : ∃ l, a l ≠ 0 := by
    obtain ⟨l,hl⟩ := hne
    cases l with
    | zero => exact (hl rfl).elim
    | succ l => exact ⟨l,sub_ne_zero.mpr hl⟩
  have hw := (h a (R+R) ha).2 hn (Nat.pair i (Encodable.encode (c 0))) b hb h3
  rw [eq, ← add_assoc]
  simpa only [translations, Nat.unpair_pair, Encodable.encodek, Option.getD_some, a] using hw

end
end NormalityChecker.Phase76Pool
