module

public import Mathlib.NumberTheory.Multiplicity
public import Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar
public import Mathlib.FieldTheory.Finite.Basic
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.LinearCombination

@[expose] public section

/-! Pair cancellation with a possibly non-unit cofactor. We retain the unreduced
denominator, absorbing the initial transient modulo the cofactor in the numerator. -/
namespace NormalityChecker.Phase75Cancel
open Finset
noncomputable section

/-- The incomplete block costs at most its actual remainder, with no common
period required of two different applications. -/
theorem incomplete (f : ℕ → ℂ) {P : ℕ}
    (hn : ∀ n, ‖f n‖ ≤ 1) (hz : ∀ n, ∑ i ∈ range P, f (n+i) = 0) (N : ℕ) :
    ‖∑ i ∈ range N, f i‖ ≤ (N % P : ℕ) := by
  have aux (k : ℕ) : ∑ i ∈ range (N % P + P*k), f i = ∑ i ∈ range (N % P), f i := by
    induction k with
    | zero => simp
    | succ k ih => rw [Nat.mul_succ, ← add_assoc, sum_range_add, hz, add_zero, ih]
  have h := aux (N / P)
  rw [Nat.mod_add_div] at h
  rw [h]
  simpa using norm_sum_le_of_le (range (N % P)) (f := f) (n := fun _ => (1 : ℝ))
    (fun i _ => hn i)

private theorem rows (f : ℕ → ℂ) (S k : ℕ) :
    ∑ i ∈ range (k*S), f i = ∑ j ∈ range S, ∑ r ∈ range k, f (r*S+j) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.succ_mul, sum_range_add, ih]
    simp_rw [sum_range_succ, sum_add_distrib]

/-- An additive increment of order dividing p, fixed by the multiplier,
annihilates a row of p entries. -/
theorem row_zero {q : ℕ} [NeZero q] (x t : ZMod q) (p : ℕ)
    (hne : x * (t-1) ≠ 0) (hfix : x * (t-1) * t = x * (t-1))
    (hkill : (p : ZMod q) * (x * (t-1)) = 0) :
    ∑ r ∈ range p, ZMod.stdAddChar (x * t^r) = 0 := by
  let δ := x * (t-1)
  have hlin (r : ℕ) : x*t^r = x + r • δ := by
    induction r with
    | zero => simp
    | succ r ih =>
      rw [pow_succ, ← mul_assoc, ih, add_mul, smul_mul_assoc,
        show δ * t = δ from hfix, succ_nsmul, show x*t = x+δ by unfold δ; ring]
      abel
  have hχ : ZMod.stdAddChar δ ≠ 1 := fun e =>
    hne (ZMod.injective_stdAddChar (e.trans (ZMod.stdAddChar.map_zero_eq_one).symm))
  have hpow : ZMod.stdAddChar δ ^ p = 1 := by
    rw [← AddChar.map_nsmul_eq_pow, nsmul_eq_mul, show (p : ZMod q)*δ = 0 from hkill,
      AddChar.map_zero_eq_one]
  simp_rw [hlin, AddChar.map_add_eq_mul, AddChar.map_nsmul_eq_pow, ← mul_sum]
  have h := geom_sum_mul (ZMod.stdAddChar δ) p
  rw [hpow, sub_self] at h
  rw [(mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr hχ), mul_zero]

variable {p b a A w S : ℕ}

theorem complete (hp : p.Prime) (ha : 0 < a) (hw : 0 < w)
    (hc : p.Coprime w) (hb : p.Coprime b) (hb1 : 1 < b)
    (hco : w ∣ A * (b^S-1)) (hl : p^(a-1) ∣ A * (b^S-1))
    (hu : ¬p^a ∣ A * (b^S-1)) (hf : p ∣ b^S-1) (n : ℕ) :
    let _ : NeZero (p^a*w) := ⟨by have := hp.pos; positivity⟩
    ∑ i ∈ range (p*S), ZMod.stdAddChar ((A : ZMod (p^a*w)) * (b : ZMod (p^a*w))^(n+i)) = 0 := by
  intro inst
  rw [rows]
  apply sum_eq_zero
  intro j _
  let q := p^a*w
  let D := A * (b^S-1)
  have hone : 1 ≤ b^S := Nat.one_le_pow S b (by omega)
  have he : (D : ZMod q) = (A : ZMod q) * ((b : ZMod q)^S - 1) := by
    simp [D, Nat.cast_sub hone]
  have hkill : q ∣ p*D := (hc.pow_left a).mul_dvd_of_dvd_of_dvd
    (by rw [← Nat.sub_add_cancel ha, pow_succ']; exact Nat.mul_dvd_mul_left _ hl)
    (dvd_mul_of_dvd_right hco _)
  have hfix : q ∣ D * (b^S-1) := by
    apply dvd_trans hkill
    rw [mul_comm p]
    exact Nat.mul_dvd_mul_left _ hf
  have hne : ¬ q ∣ D*b^(n+j) := fun h =>
    hu (((hb.pow_left a).pow_right (n+j)).dvd_of_dvd_mul_right
      (dvd_trans (dvd_mul_right _ _) h))
  rw [← ZMod.natCast_eq_zero_iff] at hkill hfix hne
  simp only [Nat.cast_mul, Nat.cast_pow, Nat.cast_sub hone, Nat.cast_one, he] at hkill hfix hne
  have heq (r : ℕ) : (A : ZMod q) * (b : ZMod q)^(n+(r*S+j)) =
      (A : ZMod q) * (b : ZMod q)^(n+j) * ((b : ZMod q)^S)^r := by
    rw [show n+(r*S+j) = n+j+S*r by ring, pow_add, pow_mul, mul_assoc]
  simp_rw [heq]
  apply row_zero
  · convert hne using 1
    ring
  · linear_combination (b : ZMod q)^(n+j) * hfix
  · linear_combination (b : ZMod q)^(n+j) * hkill

private theorem val_lt [Fact p.Prime] {x k : ℕ} (hx : 0 < x) (h : x < p^k) :
    multiplicity p x < k := by
  by_contra! e
  exact (not_le.mpr h) (Nat.le_of_dvd hx ((multiplicity_dvd_iff_le hx.ne').mpr e))

private theorem vmul (hp : p.Prime) {x y : ℕ} (hx : 0 < x) (hy : 0 < y) :
    multiplicity p (x*y) = multiplicity p x + multiplicity p y :=
  multiplicity_mul hp.prime (Nat.finiteMultiplicity_iff.mpr ⟨hp.ne_one, mul_pos hx hy⟩)

/-- The cofactor may already cost some p-adic digits. Use exactly the remaining
ones in the step. H need only fix A modulo w, even if b is not a unit there. -/
theorem lift_step (hp : p.Prime) (ho : Odd p) (hb : 1 < b) (hc : p.Coprime b)
    (hA : 0 < A) {H : ℕ} (hH : 0 < H) (hw : w ∣ A * (b^H-1))
    (hslack : multiplicity p A + multiplicity p (b^(p-1)-1) + multiplicity p H < a) :
    ∃ S : ℕ, 0 < S ∧ p*S ≤ p^a*H ∧ w ∣ A*(b^S-1) ∧
      multiplicity p (A*(b^S-1)) = a-1 ∧ p ∣ b^S-1 := by
  let _ : Fact p.Prime := ⟨hp⟩
  let k := a-1-(multiplicity p A + multiplicity p (b^(p-1)-1) + multiplicity p H)
  let S := (p-1)*(H*p^k)
  have hp1 := hp.one_lt
  have hp0 := hp.pos
  have hd : 0 < p-1 := by omega
  have hS : 0 < S := by unfold S; positivity
  have hx : 1 < b^(p-1) := one_lt_pow₀ hb hd.ne'
  have hx' : p ∣ b^(p-1)-1 := by
    have he := Nat.ModEq.pow_totient hc.symm
    rw [Nat.totient_prime hp] at he
    exact (Nat.modEq_iff_dvd' hx.le).mp he.symm
  have h1 : 1 ≤ multiplicity p (b^(p-1)-1) :=
    (multiplicity_dvd_iff_le (by omega : b^(p-1)-1 ≠ 0)).mp (by simpa using hx')
  have he : multiplicity p (b^S-1) = multiplicity p (b^(p-1)-1) + (multiplicity p H+k) := by
    have hl := Nat.multiplicity_pow_sub_pow ho hx hx'
      (hp.coprime_iff_not_dvd.mp (hc.pow_right (p-1))) (by positivity : H*p^k ≠ 0)
    rw [one_pow, ← pow_mul, vmul hp hH (by positivity), multiplicity_pow_self_of_prime hp.prime] at hl
    exact hl
  have hpos := one_lt_pow₀ hb hS.ne'
  refine ⟨S, hS, ?_, ?_, ?_, ?_⟩
  · calc
      p*S = (p*(p-1)*p^k)*H := by unfold S; ring
      _ ≤ (p*p*p^k)*H := by gcongr; omega
      _ = p^(k+2)*H := by ring
      _ ≤ p^a*H := Nat.mul_le_mul_right _ (Nat.pow_le_pow_right hp0 (by unfold k; omega))
  · apply dvd_trans hw
    apply Nat.mul_dvd_mul_left
    have hh : H ∣ S := dvd_mul_of_dvd_right (dvd_mul_right _ _) _
    exact Nat.pow_sub_one_dvd_pow_sub_one b hh
  · rw [vmul hp hA (by omega), he]
    unfold k
    omega
  · have hu : 1 ≤ multiplicity p (b^S-1) := by omega
    simpa using (multiplicity_dvd_iff_le (by omega : b^S-1 ≠ 0)).mpr hu

/-- A finite power orbit modulo w repeats by time w, including w = 1. -/
theorem cofactor_step (hw : 0 < w) (hb : 1 < b) (hA : b^w ∣ A) :
    ∃ H : ℕ, 0 < H ∧ H ≤ w ∧ w ∣ A * (b^H-1) := by
  let _ : NeZero w := ⟨hw.ne'⟩
  obtain ⟨i,j,hij,e⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun i : Fin (w+1) => (b : ZMod w)^i.val) (by simp [ZMod.card])
  obtain ⟨i,j,hij,hj,e⟩ : ∃ i j : ℕ, i < j ∧ j ≤ w ∧ (b : ZMod w)^i = (b : ZMod w)^j := by
    rcases lt_or_gt_of_ne hij with h | h
    · exact ⟨i,j,h,by omega,e⟩
    · exact ⟨j,i,h,by omega,e.symm⟩
  refine ⟨j-i, by omega, by omega, ?_⟩
  obtain ⟨c,rfl⟩ := dvd_trans (Nat.pow_dvd_pow b (show i ≤ w by omega)) hA
  rw [← ZMod.natCast_eq_zero_iff, Nat.cast_mul, Nat.cast_mul,
    Nat.cast_sub (Nat.one_le_pow _ _ (by omega)), Nat.cast_one, Nat.cast_pow, Nat.cast_pow]
  rw [show j = i + (j-i) by omega, pow_add] at e
  linear_combination -(c : ZMod w) * e

/-- Vanishing on every translate gives an actual period. -/
theorem periodic_of_complete {P : ℕ} (f : ℕ → ℂ)
    (hz : ∀ m, ∑ i ∈ range P, f (m+i) = 0) : Function.Periodic f P := by
  intro m
  have he := sum_range_succ' (fun i => f (m+i)) P
  rw [sum_range_succ, hz, zero_add] at he
  have rest : ∑ i ∈ range P, f (m+(i+1)) = 0 := by
    refine Eq.trans (sum_congr rfl ?_) (hz (m+1))
    intro i _
    rw [show m+(i+1) = m+1+i by omega]
  rw [rest, zero_add, add_zero] at he
  exact he

/-- A short, cancelling period for the unreduced rational phase. -/
theorem rational_period {R : ℕ} (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R)
    (hb : 1 < b) (hbp : b < p) (hw : 0 < w) (hc : p.Coprime w)
    (hw' : w ≤ p^(4*R)) (hA : 0 < A) (hAw : b^w ∣ A)
    (hval : multiplicity p A < 3*R) :
    let g := fun n : ℕ => Complex.exp (2 * Real.pi * Complex.I *
      ((A : ℂ) * (b : ℂ)^n / ((p : ℂ)^(8*R)*w)))
    ∃ P : ℕ, 0 < P ∧ P ≤ p^(12*R) ∧ Function.Periodic g P ∧
      (∀ m, ∑ i ∈ range P, g (m+i) = 0) ∧ (∀ n, ‖g n‖ = 1) := by
  intro g
  let _ : Fact p.Prime := ⟨hp⟩
  have hp0 := hp.pos
  have hcb := hp.coprime_iff_not_dvd.mpr (Nat.not_dvd_of_pos_of_lt (by omega) hbp)
  obtain ⟨H,hH,hHw,hco⟩ := cofactor_step hw hb hAw
  have hvalH : multiplicity p H ≤ 4*R := by
    have := val_lt hH (lt_of_le_of_lt (hHw.trans hw')
      (Nat.pow_lt_pow_right hp.one_lt (Nat.lt_succ_self _)))
    omega
  have he : multiplicity p (b^(p-1)-1) < R := by
    have hx := one_lt_pow₀ hb (by omega : p-1 ≠ 0)
    apply val_lt (by omega)
    exact lt_of_le_of_lt (Nat.sub_le _ _)
      ((Nat.pow_le_pow_left hbp.le _).trans_lt (Nat.pow_lt_pow_right hp.one_lt (by omega)))
  obtain ⟨S,hS,hbound,hco',heq,hf⟩ := lift_step hp (hp.odd_of_ne_two (by omega))
    hb hcb hA hH hco (by omega : multiplicity p A + multiplicity p (b^(p-1)-1) +
      multiplicity p H < 8*R)
  have hpos := one_lt_pow₀ hb hS.ne'
  have hiff := @multiplicity_dvd_iff_le p _ (A*(b^S-1))
  have hnz : A*(b^S-1) ≠ 0 := mul_ne_zero hA.ne' (by omega)
  let q := p^(8*R)*w
  let _ : NeZero q := ⟨by unfold q; positivity⟩
  let f (n : ℕ) := ZMod.stdAddChar ((A : ZMod q) * (b : ZMod q)^n)
  have hz (m : ℕ) : ∑ i ∈ range (p*S), f (m+i) = 0 :=
    complete hp (by omega : 0 < 8*R) hw hc hcb hb hco'
      ((hiff hnz).mpr heq.ge) (fun e => by have := (hiff hnz).mp e; omega) hf m
  have ht (n : ℕ) : f n = Complex.exp (2 * Real.pi * Complex.I *
      ((A : ℂ) * (b : ℂ)^n / ((p : ℂ)^(8*R)*w))) := by
    have h := ZMod.stdAddChar_coe (N := q) ((A : ℤ) * (b : ℤ)^n)
    push_cast at h
    unfold f
    rw [h]
    unfold q
    push_cast
    ring_nf
  have hgf : g = f := funext fun n => (ht n).symm
  rw [hgf]
  refine ⟨p*S, by positivity, ?_, periodic_of_complete f hz, hz,
    fun n => by simp [f, ZMod.stdAddChar_apply]⟩
  calc
    p*S ≤ p^(8*R)*H := hbound
    _ ≤ p^(8*R)*p^(4*R) := Nat.mul_le_mul_left _ (hHw.trans hw')
    _ = _ := by rw [← pow_add]; congr 1; omega

/-- Quantitative unreduced pair lemma, uniform in prefix length. -/
theorem rational_bound {R : ℕ} (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R)
    (hb : 1 < b) (hbp : b < p) (hw : 0 < w) (hc : p.Coprime w)
    (hw' : w ≤ p^(4*R)) (hA : 0 < A) (hAw : b^w ∣ A)
    (hval : multiplicity p A < 3*R) (N : ℕ) :
    ‖∑ n ∈ range N, Complex.exp (2 * Real.pi * Complex.I *
      ((A : ℂ) * (b : ℂ)^n / ((p : ℂ)^(8*R)*w)))‖ < (p : ℝ)^(12*R) := by
  obtain ⟨P,hP,hbound,_,hz,hn⟩ :=
    rational_period hp hp5 hpR hb hbp hw hc hw' hA hAw hval
  refine (incomplete _ (fun i => (hn i).le) hz N).trans_lt ?_
  exact_mod_cast (Nat.mod_lt N hP).trans_le hbound

/-- The proof only needs the two congruences implicit in the menu. -/
structure Entry (p R u : ℕ) : Prop where
  pos : 0 < u
  small : u ≤ p^(2*R)
  unit : p.Coprime u
  residue : u ≡ 1 [MOD p-1]

variable {R u v M h : ℕ}

theorem menu_entry (hp : p.Prime) (t : ℕ) (ht : 1 + 6*p*(p-1)*t ≤ p^(2*R)) :
    Entry p R (1 + 6*p*(p-1)*t) := by
  have hd : p ∣ 6*p*(p-1)*t := dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (dvd_mul_left _ _) _) _
  have hd' : p-1 ∣ 6*p*(p-1)*t := dvd_mul_of_dvd_left (dvd_mul_left _ _) _
  refine ⟨by omega, ht, hp.coprime_iff_not_dvd.mpr ?_, ?_⟩
  · intro e
    exact hp.not_dvd_one ((Nat.dvd_add_left hd).mp e)
  · simpa using (Nat.modEq_zero_iff_dvd.mpr hd').add_left 1

def idx (p R u : ℕ) : ℕ := p^(8*R)*u

def bracket (p R u v : ℕ) : ℕ := v*3^idx p R v - u*3^idx p R u

theorem bracket_val (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R)
    (hu : Entry p R u) (hv : Entry p R v) (huv : u < v) :
    0 < bracket p R u v ∧ multiplicity p (bracket p R u v) = multiplicity p (v-u) ∧
      multiplicity p (v-u) < 2*R := by
  let _ : Fact p.Prime := ⟨hp⟩
  have h3 := hp.coprime_iff_not_dvd.mpr (Nat.not_dvd_of_pos_of_lt (by decide : 0 < 3) (by omega))
  have hu0 := hu.pos
  have hv0 := hv.pos
  have hp0 := hp.pos
  have hm : idx p R u ≤ idx p R v := Nat.mul_le_mul_left _ huv.le
  have hs : u*3^idx p R u < v*3^idx p R v :=
    (Nat.mul_lt_mul_of_pos_right huv (by positivity : 0 < 3^idx p R u)).trans_le
      (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hm))
  have hpos : 0 < bracket p R u v := Nat.sub_pos_of_lt hs
  have hd : (p-1) ∣ v-u :=
    (Nat.modEq_iff_dvd' huv.le).mp (hu.residue.trans hv.residue.symm)
  have he : 3^idx p R v ≡ 3^idx p R u [MOD p^(2*R)] := by
    have hd' : (p^(2*R)).totient ∣ idx p R v - idx p R u := by
      rw [Nat.totient_prime_pow hp (by omega)]
      unfold idx
      rw [← Nat.mul_sub_left_distrib]
      exact Nat.mul_dvd_mul (Nat.pow_dvd_pow _ (by omega)) hd
    obtain ⟨k,hk⟩ := hd'
    have e := Nat.ModEq.pow_totient (h3.pow_left (2*R)).symm
    rw [← Nat.sub_add_cancel hm, hk, pow_add, pow_mul 3]
    simpa using (e.pow k).mul_right (3^idx p R u)
  have hcon : bracket p R u v ≡ (v-u)*3^idx p R u [MOD p^(2*R)] := by
    rw [Nat.sub_mul]
    exact Nat.ModEq.sub hs.le (Nat.mul_le_mul_right _ huv.le) (he.mul_left v) (Nat.ModEq.refl _)
  have hval := val_lt (p := p) (Nat.sub_pos_of_lt huv)
    ((Nat.sub_lt hv0 hu0).trans_le hv.small)
  have iff (k : ℕ) (hk : k ≤ 2*R) :
      k ≤ multiplicity p (bracket p R u v) ↔ k ≤ multiplicity p (v-u) := by
    rw [← multiplicity_dvd_iff_le hpos.ne', ← multiplicity_dvd_iff_le (by omega : v-u ≠ 0),
      hcon.dvd_iff (Nat.pow_dvd_pow p hk)]
    exact ⟨((h3.pow_left k).pow_right _).dvd_of_dvd_mul_right, fun e => dvd_mul_of_dvd_left e _⟩
  refine ⟨hpos, le_antisymm ?_ ((iff _ hval.le).mpr le_rfl), hval⟩
  have := iff (multiplicity p (v-u)+1) (by omega)
  omega

theorem cut_room (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R)
    (hu : Entry p R u) (hv : Entry p R v) (hM : p^(16*R) ≤ M) :
    idx p R u + idx p R v + u*v ≤ M ∧ u*v ≤ p^(4*R) := by
  have hp0 := hp.pos
  have hh : u*v ≤ p^(4*R) := by
    apply (Nat.mul_le_mul hu.small hv.small).trans
    rw [← pow_add, show 2*R + 2*R = 4*R by omega]
  have hii {x : ℕ} (hx : Entry p R x) : idx p R x ≤ p^(10*R) := by
    apply (Nat.mul_le_mul_left (p^(8*R)) hx.small).trans
    rw [← pow_add, show 8*R+2*R = 10*R by omega]
  refine ⟨?_,hh⟩
  have h1 := hii hu
  have h2 := hii hv
  have h3 := hh.trans (Nat.pow_le_pow_right hp0 (show 4*R ≤ 10*R by omega))
  calc
    _ ≤ 3 * p^(10*R) := by omega
    _ ≤ p * p^(10*R) := Nat.mul_le_mul_right _ (by omega)
    _ = p^(10*R+1) := by rw [pow_succ']
    _ ≤ p^(16*R) := Nat.pow_le_pow_right hp0 (by omega)
    _ ≤ M := hM

/-- Remove powers of three while retaining enough of b to absorb the transient. -/
theorem clear_cut (hb : 1 < b) (h3 : 3 ∣ b) (hc : p.Coprime b)
    {m : ℕ} (hM : m+w ≤ M) :
    ∃ C : ℕ, 0 < C ∧ p.Coprime C ∧ b^w ∣ C ∧ C*3^m = b^M := by
  have he : b^(M-m)*(b/3)^m * 3^m = b^M := by
    rw [mul_assoc, ← mul_pow, Nat.div_mul_cancel h3, ← pow_add, Nat.sub_add_cancel (by omega)]
  have hp : 0 < b^M := by positivity
  refine ⟨_, Nat.pos_of_ne_zero (fun h => by rw [h,zero_mul] at he; omega),
    Nat.Coprime.of_dvd_right ⟨_, he.symm⟩ (hc.pow_right M),
    dvd_mul_of_dvd_left (Nat.pow_dvd_pow _ (by omega)) _, he⟩

def term (m : ℕ) : ℝ := 2 / ((m : ℝ)*3^m)

def E (x : ℝ) : ℂ := Complex.exp (2 * Real.pi * Complex.I * x)

theorem phase_eq (hp : p.Prime) (hu : Entry p R u) (hv : Entry p R v) (huv : u < v)
    {C : ℕ} (hC : C * 3^(idx p R u + idx p R v) = b^M) (h n : ℕ) :
    E ((h : ℝ) * (b : ℝ)^(M+n) * (term (idx p R u) - term (idx p R v))) =
      Complex.exp (2 * Real.pi * Complex.I *
      (((2*h*C*bracket p R u v : ℕ) : ℂ) * (b : ℂ)^n / ((p : ℂ)^(8*R)*(u*v : ℕ)))) := by
  have hu0 := hu.pos
  have hv0 := hv.pos
  have hp0 := hp.pos
  have hm : idx p R u ≤ idx p R v := Nat.mul_le_mul_left _ huv.le
  have hs : u*3^idx p R u ≤ v*3^idx p R v :=
    Nat.mul_le_mul huv.le (Nat.pow_le_pow_right (by decide) hm)
  have hc : (b : ℂ)^M = C * (3 : ℂ)^(idx p R u + idx p R v) := by exact_mod_cast hC.symm
  unfold E term bracket
  congr 2
  rw [Nat.cast_mul, Nat.cast_sub hs]
  push_cast
  rw [pow_add (b : ℂ), hc, pow_add (3 : ℂ)]
  have hi (x : ℕ) : (idx p R x : ℂ) = (p : ℂ)^(8*R)*x := by simp [idx]
  rw [hi u, hi v]
  have hpn : (p : ℂ) ≠ 0 := by exact_mod_cast hp0.ne'
  have hun : (u : ℂ) ≠ 0 := by exact_mod_cast hu0.ne'
  have hvn : (v : ℂ) ≠ 0 := by exact_mod_cast hv0.ne'
  field_simp

theorem ordered_pair (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R)
    (hb : 1 < b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 0 < h) (hhR : h ≤ R)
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
  have := val_lt hh (hhR.trans_lt (Nat.lt_pow_self hp.one_lt))
  omega

theorem E_sub (x y : ℝ) : E (x-y) = E x * (starRingEnd ℂ) (E y) := by
  unfold E
  rw [← Complex.exp_conj, ← Complex.exp_add, Complex.ofReal_sub]
  simp only [map_mul, Complex.conj_ofReal, Complex.conj_I, Complex.conj_ofNat]
  ring_nf

def vector (p R b h M u n : ℕ) : ℂ :=
  E ((h : ℝ) * (b : ℝ)^(M+n) * term (idx p R u))

theorem pair_bound (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R)
    (hb : 1 < b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 0 < h) (hhR : h ≤ R)
    (hu : Entry p R u) (hv : Entry p R v) (huv : u ≠ v) (hM : p^(16*R) ≤ M) (N : ℕ) :
    ‖∑ n ∈ range N, vector p R b h M u n * (starRingEnd ℂ) (vector p R b h M v n)‖ <
      (p : ℝ)^(12*R) := by
  have aux {i j : ℕ} (hi : Entry p R i) (hj : Entry p R j) (hij : i < j) :
      ‖∑ n ∈ range N, vector p R b h M i n * (starRingEnd ℂ) (vector p R b h M j n)‖ <
        (p : ℝ)^(12*R) := by
    simpa only [mul_sub, E_sub, vector] using
      ordered_pair hp hp5 hpR hb hbp h3 hh hhR hi hj hij hM N
  rcases lt_or_gt_of_ne huv with h | h
  · exact aux hu hv h
  · rw [← Complex.norm_conj, map_sum]
    simpa only [map_mul, starRingEnd_self_apply, mul_comm] using aux hv hu h

/-- The exact menu of §3.1. -/
def menu (p t : ℕ) : ℕ := 1 + 6*p*(p-1)*t

/-- Pairwise coherence on the actual shifted cuts. Even for a shorter prefix
the divisor is M. N may be arbitrary. No coprimality of h and p or of b
and the menu entries is imposed. -/
theorem menu_pair {t s : ℕ} (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hhR : h ≤ R)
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
  have H := pair_bound hp hp5 hpR (by omega) hbp h3 hh hhR
    (menu_entry hp t ht) (menu_entry hp s hs) hd hM N
  have hp0 := hp.pos
  have hm : 0 < M := lt_of_lt_of_le (by positivity) hM
  rw [div_lt_div_iff₀ (by positivity) (by positivity), one_mul]
  apply (mul_lt_mul_of_pos_right H (by positivity : 0 < (p : ℝ)^(4*R))).trans_le
  rw [← pow_add, show 12*R+4*R = 16*R by omega]
  exact_mod_cast hM

private theorem order_iff {m n : ℕ} (hb : 1 < b) :
    orderOf (b : ZMod m) ∣ n ↔ m ∣ b^n-1 := by
  rw [orderOf_dvd_iff_pow_eq_one, ← Nat.cast_pow, ← Nat.cast_one (R := ZMod m),
    ZMod.natCast_eq_natCast_iff, show (b^n ≡ 1 [MOD m]) ↔ (1 ≡ b^n [MOD m]) from
      ⟨Nat.ModEq.symm, Nat.ModEq.symm⟩, Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (by omega))]

/-- Exact multiplicative order at a prime power, including the plateau a ≤ e.
The cancellation proof above avoids the need to calculate any orders. -/
theorem exact_order (hp : p.Prime) (ho : Odd p) (hb : 1 < b) (hbp : b < p)
    (ha : 0 < a) :
    let d := orderOf (b : ZMod p)
    let e := multiplicity p (b^d-1)
    0 < d ∧ d ≤ p-1 ∧ 1 ≤ e ∧ e < p ∧ orderOf (b : ZMod (p^a)) = d * p^(a-e) := by
  let _ : Fact p.Prime := ⟨hp⟩
  let d := orderOf (b : ZMod p)
  let e := multiplicity p (b^d-1)
  have hp0 := hp.pos
  have hp1 := hp.one_lt
  have hc := hp.coprime_iff_not_dvd.mpr (Nat.not_dvd_of_pos_of_lt (by omega) hbp)
  have hdv : d ∣ p-1 := ZMod.orderOf_dvd_card_sub_one
    (by rw [Ne, ZMod.natCast_eq_zero_iff]; exact hp.coprime_iff_not_dvd.mp hc)
  have hd := Nat.pos_of_dvd_of_pos hdv (by omega)
  have hd' := Nat.le_of_dvd (by omega) hdv
  have hx := one_lt_pow₀ hb hd.ne'
  have hpX : p ∣ b^d-1 := (order_iff hb).mp (dvd_refl _)
  have he : 1 ≤ e := (multiplicity_dvd_iff_le (by omega : b^d-1 ≠ 0)).mp (by simpa using hpX)
  have he' : e < p := val_lt (by omega : 0 < b^d-1)
    ((Nat.sub_le _ _).trans_lt ((Nat.pow_le_pow_left hbp.le _).trans_lt
      (Nat.pow_lt_pow_right hp1 (by omega))))
  refine ⟨hd,hd',he,he',?_⟩
  have iff (k : ℕ) (hk : 0 < k) :
      orderOf (b : ZMod (p^a)) ∣ d*k ↔ p^(a-e) ∣ k := by
    have hlt := one_lt_pow₀ hb (mul_pos hd hk).ne'
    have hl := Nat.multiplicity_pow_sub_pow ho hx hpX
      (hp.coprime_iff_not_dvd.mp (hc.pow_right d)) hk.ne'
    rw [one_pow, ← pow_mul] at hl
    rw [order_iff hb, multiplicity_dvd_iff_le (by omega : b^(d*k)-1 ≠ 0),
      multiplicity_dvd_iff_le hk.ne', hl]
    unfold e
    omega
  have htop := (iff (p^(a-e)) (by positivity)).mpr (dvd_refl _)
  have hpositive := Nat.pos_of_dvd_of_pos htop (by positivity)
  refine Nat.dvd_antisymm htop ?_
  have hdiv : d ∣ orderOf (b : ZMod (p^a)) :=
    (order_iff hb).mpr (dvd_trans (dvd_pow_self p ha.ne') ((order_iff hb).mp (dvd_refl _)))
  obtain ⟨k,hk⟩ := hdiv
  have hk0 : 0 < k := Nat.pos_of_ne_zero fun h => by rw [hk,h,mul_zero] at hpositive; omega
  exact hk.symm ▸ (Nat.mul_dvd_mul_left d ((iff k hk0).mp (dvd_of_eq hk)))

theorem vector_norm (p R b h M u n : ℕ) : ‖vector p R b h M u n‖ = 1 := by
  unfold vector E
  generalize (h : ℝ) * (b : ℝ)^(M+n) * term (idx p R u) = x
  simp [Complex.norm_exp]

/-- The dyadic interval of the paper. Only the lower bound on k is needed. -/
theorem dyadic_pair {t s k : ℕ} (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hhR : h ≤ R)
    (ht : menu p t ≤ p^(2*R)) (hs : menu p s ≤ p^(2*R)) (hne : t ≠ s)
    (hk : 16*R^2 ≤ k) :
    ‖∑ n ∈ range (2^k), vector p R b h (2^k) (menu p t) n *
      (starRingEnd ℂ) (vector p R b h (2^k) (menu p s) n)‖ / ((2^k : ℕ) : ℝ) <
        1 / (p : ℝ)^(4*R) := by
  apply menu_pair hp hp5 hpR hb hbp h3 hh hhR ht hs hne
  calc
    _ ≤ (2^R)^(16*R) := Nat.pow_le_pow_left (hpR.trans Nat.lt_two_pow_self.le) _
    _ = 2^(16*R^2) := by rw [← pow_mul]; ring_nf
    _ ≤ 2^k := Nat.pow_le_pow_right (by decide) hk

end
end NormalityChecker.Phase75Cancel
