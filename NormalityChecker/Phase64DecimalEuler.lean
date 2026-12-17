module

public import NormalityChecker.Phase63DoublingWindowDiscrepancy
public import Mathlib.NumberTheory.LegendreSymbol.JacobiSymbol
import all NormalityChecker.Phase63DoublingWindowDiscrepancy
import all NormalityChecker.ComplementaryRadixBounds
import all NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.GlobalArithmeticBounds

/-! # Padé congruences and decimal digit changes of Euler's number -/

@[expose] public section

open Finset Filter

namespace NormalityChecker.Phase64DecimalEuler

open GlobalArithmeticBounds ClassicalDigitObstructions ComplementaryRadixBounds
open SimpleNormalityKernel Phase63DoublingWindowDiscrepancy

local notation "D" => padeDenominator

private theorem seed (h : ℕ) : (D h : ℤ) ≡ (-1)^h [ZMOD h] := by
  have term (l : ℕ) (hl : l < h) : ∃ z : ℤ, padeCoefficient h (l+1) = h * (z : ℚ) := by
    have hf : padeFactor h (l+1) =
        (∏ i ∈ range l, ((h : ℤ) - l + i)) * h * ((h+1).ascFactorial (l+1) : ℤ) := by
      rw [padeFactor, two_mul, prod_range_add, prod_range_succ,
        Nat.ascFactorial_eq_prod_range, Nat.cast_prod]
      push_cast
      congr 1
      · congr 1
        · apply prod_congr rfl
          intros
          ring
        · ring
      · apply prod_congr rfl
        intros
        ring
    obtain ⟨z, hz⟩ := Nat.factorial_dvd_ascFactorial (h+1) (l+1)
    refine ⟨(-1)^ (l+1) * (∏ i ∈ range l, ((h : ℤ) - l + i)) * z, ?_⟩
    rw [padeCoefficient, hf, hz]
    push_cast
    field_simp
  have he := padeDenominator_eq_signed_sum h
  rw [sum_range_succ', padeCoefficient_zero] at he
  choose z hz using fun i (hi : i ∈ range h) => term i (mem_range.mp hi)
  let Z := ∑ i ∈ (range h).attach, z i i.property
  have eq : (-1 : ℤ)^h * D h = (h : ℤ) * Z + 1 := by
    suffices (-1 : ℚ)^h * D h = (h : ℚ) * Z + 1 by exact_mod_cast this
    rw [he, ← sum_attach, show (Z : ℚ) = _ from Int.cast_sum _ _, mul_sum]
    congr 1
    exact sum_congr rfl (fun i _ => hz i i.property)
  have sq : ((-1 : ℤ)^h)^2 = 1 := by rw [← pow_mul, mul_comm, pow_mul]; norm_num
  rw [Int.modEq_iff_dvd]
  exact ⟨-(-1)^h * Z, by linear_combination -(-1 : ℤ)^h * eq + (D h : ℤ) * sq⟩


private theorem shiftPair (k h : ℕ) :
    (D (k+h) : ℤ) ≡ (-1)^h * D k [ZMOD h] ∧
    padePrevious (k+h) ≡ (-1)^h * padePrevious k [ZMOD h] := by
  induction k with
  | zero =>
    rw [zero_add]
    refine ⟨by simpa [padeDenominator] using seed h, ?_⟩
    cases h with
    | zero => simp
    | succ i =>
      have he := (padeDenominator_adjacent i).1
      let S := ∑ j ∈ range (i+1), centerQuotient (i+1) j
      have hv : (S : ℚ) = ∑ j ∈ range (i + 1),
          (-1 : ℚ) ^ j * (padeCenter ((i + 1 : ℕ) : ℤ) j : ℚ) / j.factorial := by
        unfold S
        push_cast
        exact sum_congr rfl (fun j hj => centerQuotient_eq (mem_range.mp hj))
      dsimp only at he
      rw [← hv] at he
      have hs : ((-1 : ℚ) ^ i) ^ 2 = 1 := by rw [← pow_mul, mul_comm, pow_mul]; norm_num
      have hq : -((D (i + 1) : ℚ) + D i) =
          ((i + 1 : ℕ) : ℚ) * (2 * (-1 : ℚ) ^ (i + 1) * S) := by
        rw [pow_succ] at he ⊢
        linear_combination (2 * (-1 : ℚ) ^ i) * he + ((D (i + 1) : ℚ) + D i) * hs
      have hh : (D i : ℤ) ≡ -(D (i+1) : ℤ) [ZMOD ↑(i+1 : ℕ)] := by
        rw [Int.modEq_iff_dvd, sub_eq_add_neg, ← neg_add]
        exact ⟨2 * (-1) ^ (i+1) * S, by exact_mod_cast hq⟩
      rw [padePrevious_step, show padePrevious 0 = -1 by rfl, mul_neg_one]
      exact hh.trans (seed _).neg
  | succ k ih =>
    rw [Nat.succ_add, padePrevious_step, padePrevious_step]
    refine ⟨?_, ih.1⟩
    have ht : 4 * ((k+h : ℕ) : ℤ) + 2 ≡ 4 * (k : ℤ) + 2 [ZMOD h] := by
      rw [Int.modEq_iff_dvd]
      exact ⟨-4, by push_cast; ring⟩
    rw [padeThree_recurrence, padeThree_recurrence k]
    convert (ht.mul ih.1).add ih.2 using 1
    ring

/-- A shift by any natural modulus changes both columns by the same sign. -/
theorem padeDenominator_shift_congr (k u : ℕ) :
    (D (k+u) : ℤ) ≡ (-1)^u * D k [ZMOD u] := (shiftPair k u).1


/-- Reflection of the Padé recurrence through the half-integer index −1/2. -/
def signedDenominator (k : ℤ) : ℤ :=
  if k < 0 then -(D (-k-1).toNat : ℤ) else D k.toNat

private theorem atNat (i : ℕ) : signedDenominator i = D i := by
  simp [signedDenominator]

private theorem atPrev (i : ℕ) : signedDenominator (i-1 : ℤ) = padePrevious i := by
  cases i with
  | zero => decide
  | succ i => rw [padePrevious_step, Nat.cast_succ, add_sub_cancel_right, atNat]

private theorem backward (k : ℤ) :
    signedDenominator (k-1) = signedDenominator (k+1) - (4*k+2)*signedDenominator k := by
  cases k with
  | ofNat i =>
    change signedDenominator ((i : ℤ)-1) = signedDenominator ((i : ℤ)+1) -
      (4*(i : ℤ)+2)*signedDenominator i
    rw [atPrev, ← Nat.cast_succ, atNat, atNat, padeThree_recurrence]
    ring
  | negSucc i =>
    have h (j : ℕ) : signedDenominator (-(j : ℤ)-1) = -(D j : ℤ) := by
      rw [signedDenominator, ite_eq_left (by omega),
        show -(-(j : ℤ)-1)-1 = j by omega, Int.toNat_natCast]
    have hl : signedDenominator (-(i : ℤ)) = -padePrevious i := by
      cases i with
      | zero => decide
      | succ i =>
        rw [padePrevious_step, Nat.cast_succ, neg_add, ← sub_eq_add_neg, h]
    rw [show Int.negSucc i = -(i : ℤ)-1 by omega, sub_add_cancel, hl, h,
      show -(i : ℤ)-1-1 = -((i+1 : ℕ) : ℤ)-1 by omega, h, padeThree_recurrence]
    ring

private theorem shiftDown (u i : ℕ) :
    signedDenominator (-(i : ℤ)+u) ≡ (-1)^u * signedDenominator (-(i : ℤ)) [ZMOD u] ∧
    signedDenominator (-(i : ℤ)-1+u) ≡ (-1)^u * signedDenominator (-(i : ℤ)-1) [ZMOD u] := by
  induction i with
  | zero =>
    simpa only [Nat.cast_zero, neg_zero, zero_add, show (0 : ℤ)-1+u = u-1 by omega,
      atNat, atPrev, Nat.zero_add, show signedDenominator 0 = D 0 by decide,
      show signedDenominator (0-1) = padePrevious 0 by decide] using shiftPair 0 u
  | succ i ih =>
    rw [Nat.cast_succ, neg_add, ← sub_eq_add_neg]
    refine ⟨ih.2, ?_⟩
    let k := -(i : ℤ)-1
    change signedDenominator (k-1+u) ≡ (-1)^u * signedDenominator (k-1) [ZMOD u]
    have ht : 4*(k+u)+2 ≡ 4*k+2 [ZMOD u] := by
      rw [Int.modEq_iff_dvd]
      exact ⟨-4, by ring⟩
    rw [show k-1+u = k+u-1 by ring, backward, backward k,
      show k+u+1 = -(i : ℤ)+u by unfold k; ring, show k+1 = -(i : ℤ) by unfold k; ring]
    convert ih.1.sub (ht.mul ih.2) using 1
    unfold k
    ring

private theorem signedForward (k : ℤ) (u : ℕ) :
    signedDenominator (k+u) ≡ (-1)^u * signedDenominator k [ZMOD u] := by
  cases k with
  | ofNat i =>
    change signedDenominator ((i : ℤ)+u) ≡ (-1)^u * signedDenominator i [ZMOD u]
    rw [← Nat.cast_add, atNat, atNat]
    exact padeDenominator_shift_congr i u
  | negSucc i =>
    rw [show Int.negSucc i = -(i : ℤ)-1 by omega]
    exact (shiftDown u i).2

/-- Full signed shift law, including shifts across the two central indices. -/
theorem padeDenominator_shift_congr_signed (k u : ℤ) :
    signedDenominator (k+u) ≡ (-1)^u.natAbs * signedDenominator k [ZMOD |u|] := by
  rw [← Int.natCast_natAbs]
  rcases le_total 0 u with hu|hu
  · simpa only [Int.natCast_natAbs, abs_of_nonneg hu] using signedForward k u.natAbs
  · have h := (signedForward (k+u) u.natAbs).mul_left ((-1 : ℤ)^u.natAbs)
    rw [show k+u+(u.natAbs : ℤ) = k by omega, ← mul_assoc, ← sq,
      show ((-1 : ℤ)^u.natAbs)^2 = 1 by rw [← pow_mul, mul_comm, pow_mul]; norm_num,
      one_mul] at h
    exact h.symm

private def form (a h : ℤ) (k : ℕ) := a * D k + h * padePrevious k

private theorem anchor {k r w : ℕ} (a h : ℤ) (hr : r ≤ k) (hw : w ∣ k-r) :
    form a h k ≡ (-1)^(k-r) * form a h r [ZMOD w] := by
  obtain ⟨u,v⟩ := shiftPair r (k-r)
  rw [Nat.add_sub_of_le hr] at u v
  apply Int.ModEq.of_dvd (show (w : ℤ) ∣ ↑(k-r) by exact_mod_cast hw)
  unfold form
  convert (u.mul_left a).add (v.mul_left h) using 1
  ring

/- The finite checker uses only natural arithmetic. Each state records the
index and the two adjacent denominator residues. -/
private def states (m : ℕ) : ℕ → List (ℕ × ℕ × ℕ)
  | 0 => [(0,1,m-1)]
  | i+1 =>
    let t := states m i
    let s := t.headD (0,0,0)
    (i+1, ((4*i+2)*s.2.1+s.2.2)%m, s.2.1) :: t

private def hits (a b p m t : ℕ) : Bool :=
  (states m (2*m-1)).any fun s =>
    s.1 % 2 == p && (a*s.2.1 + b*s.2.2)%m == t



private def res (m : ℕ) (x : ℤ) := (x % m).toNat

private theorem castRes {m : ℕ} (hm : 1 < m) (x : ℤ) :
    (res m x : ℤ) = x % m := Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))

private theorem headState {m : ℕ} (hm : 1 < m) (i : ℕ) :
    (states m i).headD (0,0,0) = (i, res m (D i), res m (padePrevious i)) := by
  induction i with
  | zero =>
    have h : (-1 : ℤ) % m = (m : ℤ) - 1 := by
      rw [show (-1 : ℤ) % m = (-1 + m : ℤ) % m by
        apply Int.ModEq.symm; rw [Int.modEq_iff_dvd]; simp,
        Int.emod_eq_of_lt (by omega) (by omega)]
      omega
    simp [states, res, padePrevious, padeDenominator, h, Int.emod_eq_of_lt
      (show (0 : ℤ) ≤ 1 by decide) (show (1 : ℤ) < m by omega)]
  | succ i ih =>
    simp only [states, List.headD_cons, ih, padePrevious_step, Prod.mk.injEq, true_and,
      and_true]
    apply Int.ofNat_inj.mp
    rw [Int.natCast_emod, castRes hm, padeThree_recurrence]
    push_cast
    rw [castRes hm, castRes hm, Int.add_emod, Int.mul_emod, Int.emod_emod,
      Int.emod_emod, ← Int.mul_emod, ← Int.add_emod]

private theorem memState {m i j : ℕ} (hm : 1 < m) (hi : i ≤ j) :
    (i, res m (D i), res m (padePrevious i)) ∈ states m j := by
  induction j, hi using Nat.le_induction with
  | base =>
    rw [← headState hm]
    cases i <;> simp [states]
  | succ j _ ih => exact List.mem_cons_of_mem _ ih

private theorem stateAt {m : ℕ} (hm : 1 < m) (k : ℕ) :
    (k % (2*m), res m (D k), res m (padePrevious k)) ∈ states m (2*m-1) := by
  let i := k % (2*m)
  let u := 2*m*(k/(2*m))
  have e : i+u = k := Nat.mod_add_div _ _
  have hu : (m : ℤ) ∣ u := by exact_mod_cast dvd_mul_of_dvd_left (dvd_mul_left m 2) (k/(2*m))
  have hs : (-1 : ℤ)^u = 1 := by unfold u; rw [pow_mul, pow_mul]; norm_num
  obtain ⟨a,b⟩ := shiftPair i u
  rw [e, hs, one_mul] at a b
  have eq {x y : ℤ} (h : x ≡ y [ZMOD u]) : res m x = res m y :=
    congrArg Int.toNat (Int.ModEq.of_dvd hu h)
  rw [eq a, eq b]
  exact memState hm (Nat.le_sub_one_of_lt (Nat.mod_lt _ (by omega)))

private theorem atForm {m : ℕ} (hm : 1 < m) (a : ℕ) (h : ℤ) (k : ℕ) :
    (a * res m (D k) + res m h * res m (padePrevious k)) % m =
      res m (form a h k) := by
  apply Int.ofNat_inj.mp
  rw [Int.natCast_emod, castRes hm, form]
  push_cast
  rw [castRes hm, castRes hm, castRes hm, Int.add_emod, Int.mul_emod,
    Int.emod_emod, ← Int.mul_emod, ← Int.mul_emod, ← Int.add_emod]

private theorem hit {m : ℕ} (hm : 1 < m) (a : ℕ) (h : ℤ) (k : ℕ) :
    hits a (res m h) (k%2) m (res m (form a h k)) = true := by
  apply List.any_eq_true.mpr
  exact ⟨_, stateAt hm k, by simp [atForm hm, Nat.mod_mod_of_dvd _ (dvd_mul_right 2 m)]⟩

private def mask (a b p m : ℕ) : ℕ :=
  (states m (2*m-1)).foldr (fun s z =>
    if s.1%2 == p then z ||| (1 <<< ((a*s.2.1 + b*s.2.2)%m)) else z) 0

private theorem maskHit {a b p m t : ℕ} (hh : hits a b p m t = true) :
    (mask a b p m).testBit t = true := by
  unfold hits at hh
  unfold mask
  generalize states m (2*m-1) = l at *
  induction l with
  | nil => contradiction
  | cons s l ih =>
    simp only [List.any_cons, Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at hh
    rw [List.foldr_cons]
    rcases hh with ⟨hp,ht⟩ | h
    · simp [hp, ht, Nat.testBit_or, Nat.testBit_shiftLeft]
    · split
      · rw [Nat.testBit_or, ih h]; rfl
      · exact ih h

/-- At each prime, lift the current exponent class r mod d by a factor f.
The period o is checked independently of the supplied lift factor. -/
private def reject (a : ℕ) (h : ℤ) (p : ℕ) :
    List (ℕ × ℕ × ℕ) → ℕ → ℕ → Bool
  | [], _, _ => false
  | (m,o,f)::xs, d, r =>
    1 < m && 0 < f && 0 < o && 10^o % m == 1 && d*f % o == 0 &&
    (List.range f).all fun j =>
      let s := r+d*j
      !(mask a (res m h) p m).testBit (18 * 10^(s%o) % m) || reject a h p xs (d*f) s


private theorem reject_sound {a : ℕ} {h : ℤ} {n k : ℕ}
    (he : form a h k = 18 * 10^n) (xs : List (ℕ × ℕ × ℕ)) (d r t : ℕ)
    (hn : n = r+d*t) : reject a h (k%2) xs d r = false := by
  induction xs generalizing d r t with
  | nil => rfl
  | cons x xs ih =>
    obtain ⟨m,o,f⟩ := x
    by_contra! hh
    have hh := Bool.eq_true_of_not_eq_false hh
    rw [reject] at hh
    simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq, List.all_eq_true] at hh
    obtain ⟨⟨⟨⟨⟨hm,hf⟩,_⟩,ho⟩,hd⟩,hs⟩ := hh
    let s := r+d*(t%f)
    have hn' : n = s+d*f*(t/f) := by
      dsimp [s]
      rw [hn, add_assoc, mul_assoc d f, ← mul_add, Nat.mod_add_div]
    have hp : 10^n ≡ 10^(s%o) [MOD m] := by
      have hpow : 10^o ≡ 1 [MOD m] := ho.trans (Nat.mod_eq_of_lt hm).symm
      have hd' : o ∣ d*f := Nat.dvd_of_mod_eq_zero hd
      obtain ⟨z,hz⟩ := hd'
      have hN : n = s%o + o*(s/o+z*(t/f)) := by
        rw [mul_add, ← add_assoc, Nat.mod_add_div, ← mul_assoc, ← hz, ← hn']
      rw [hN, pow_add, pow_mul]
      simpa using (hpow.pow (s/o+z*(t/f))).mul_left (10^(s%o))
    have hhit := maskHit (hit hm a h k)
    have ht : res m (form a h k) = 18 * 10^(s%o) % m := by
      rw [he]
      have hh' : (18 : ℤ)*10^n ≡ 18 * 10^(s%o) [ZMOD m] := by
        exact_mod_cast Int.natCast_modEq_iff.mpr (hp.mul_left 18)
      apply Int.ofNat_inj.mp
      rw [castRes hm, Int.natCast_emod]
      push_cast
      exact hh'
    rw [ht] at hhit
    have hu := hs (t%f) (List.mem_range.mpr (Nat.mod_lt _ hf))
    rw [ih (d*f) s (t/f) hn', hhit] at hu
    contradiction


private def witnesses (a : ℕ) (h : ℤ) (p : ℕ) : List (ℕ × ℕ × ℕ) :=
  if a == 1 && h == -23 && p == 0 then
    [(11,2,2)] else
  if a == 23 && h == -1 && p == 0 then
    [(11,2,2)] else
  if a == 1 && h == -31 && p == 0 then
    [(11,2,2),(13,6,3),(31,15,5),(61,60,2)] else
  if a == 31 && h == -1 && p == 0 then
    [(11,2,2),(13,6,3),(31,15,5),(61,60,2)] else
  if a == 1 && h == 41 && p == 0 then
    [(41,5,5),(31,15,3),(7,6,2),(13,6,1),(241,30,1),(71,35,7),(29,28,2),(631,315,3),(991,495,11),(1321,55,1),(463,154,1),(199,99,1)] else
  if a == 41 && h == 1 && p == 0 then
    [(41,5,5),(31,15,3),(7,6,2)] else
  if a == 1 && h == -47 && p == 0 then
    [(13,6,6),(7,6,1),(73,8,4),(17,16,2),(29,28,7),(127,42,1),(337,336,1)] else
  if a == 47 && h == -1 && p == 0 then
    [(13,6,6),(7,6,1),(73,8,4),(17,16,2),(29,28,7),(127,42,1),(337,336,1)] else
  if a == 1 && h == 49 && p == 0 then
    [(7,6,6),(13,6,1),(73,8,4)] else
  if a == 49 && h == 1 && p == 0 then
    [(7,6,6),(13,6,1),(241,30,5),(61,60,2),(29,28,7),(71,35,1),(631,315,3)] else
  if a == 2 && h == 34 && p == 0 then
    [(11,2,2),(73,8,4),(41,5,5),(29,28,7),(421,140,1),(113,112,2),(127,42,3)] else
  if a == 34 && h == 2 && p == 0 then
    [(13,6,6),(73,8,4),(29,28,7),(127,42,1),(281,28,1)] else
  if a == 1 && h == -71 && p == 0 then
    [(37,3,3),(7,6,2),(31,15,5),(41,5,1),(241,30,1)] else
  if a == 71 && h == -1 && p == 0 then
    [(37,3,3),(7,6,2),(31,15,5),(41,5,1),(241,30,1)] else
  if a == 1 && h == 73 && p == 0 then
    [(11,2,2)] else
  if a == 73 && h == 1 && p == 0 then
    [(11,2,2)] else
  if a == 1 && h == -79 && p == 0 then
    [(11,2,2)] else
  if a == 79 && h == -1 && p == 0 then
    [(11,2,2)] else
  if a == 1 && h == 89 && p == 0 then
    [(11,2,2)] else
  if a == 89 && h == 1 && p == 0 then
    [(11,2,2)] else
  if a == 1 && h == 97 && p == 0 then
    [(11,2,2)] else
  if a == 97 && h == 1 && p == 0 then
    [(11,2,2)] else
  if a == 1 && h == -103 && p == 0 then
    [(11,2,2)] else
  if a == 103 && h == -1 && p == 0 then
    [(11,2,2)] else
  if a == 1 && h == 113 && p == 0 then
    [(37,3,3)] else
  if a == 113 && h == 1 && p == 0 then
    [(13,6,6),(241,30,5),(31,15,1),(61,60,2),(67,33,11),(661,220,1),(23,22,1),(1321,55,1)] else
  if a == 1 && h == -119 && p == 0 then
    [(37,3,3),(7,6,2)] else
  if a == 7 && h == -17 && p == 0 then
    [(41,5,5),(31,15,3),(7,6,2)] else
  if a == 17 && h == -7 && p == 0 then
    [(41,5,5),(31,15,3),(7,6,2)] else
  if a == 119 && h == -1 && p == 0 then
    [(37,3,3),(7,6,2)] else
  if a == 1 && h == 121 && p == 0 then
    [(37,3,3)] else
  if a == 121 && h == 1 && p == 0 then
    [(11,2,2),(13,6,3),(211,30,5),(41,5,1),(61,60,2)] else
  if a == 2 && h == -62 && p == 0 then
    [(11,2,2),(29,28,14),(43,21,3),(1009,252,3),(113,112,4),(31,15,5),(241,30,1),(61,60,1),(181,180,1)] else
  if a == 62 && h == -2 && p == 0 then
    [(11,2,2),(29,28,14),(43,21,3),(1009,252,3),(113,112,4),(31,15,5),(241,30,1),(61,60,1),(181,180,1)] else
  if a == 1 && h == 127 && p == 1 then
    [(37,3,3),(43,21,7),(127,42,2),(71,35,5),(211,30,1)] else
  if a == 1 && h == -127 && p == 0 then
    [(37,3,3),(7,6,2),(13,6,1)] else
  if a == 127 && h == 1 && p == 1 then
    [(37,3,3),(7,6,2)] else
  if a == 127 && h == -1 && p == 0 then
    [(37,3,3),(7,6,2),(13,6,1)] else
  if a == 1 && h == 137 && p == 0 then
    [(73,8,8),(23,22,11),(89,44,1),(617,88,1),(1321,55,5),(331,110,1),(211,30,3),(397,99,3),(991,495,1)] else
  if a == 137 && h == 1 && p == 0 then
    [(37,3,3)] else
  if a == 1 && h == -143 && p == 0 then
    [(11,2,2),(13,6,3),(241,30,5),(61,60,2),(181,180,3)] else
  if a == 11 && h == -13 && p == 0 then
    [(11,2,2)] else
  if a == 13 && h == -11 && p == 0 then
    [(11,2,2)] else
  if a == 143 && h == -1 && p == 0 then
    [(11,2,2),(13,6,3),(241,30,5),(61,60,2),(181,180,3)] else
  if a == 1 && h == -151 && p == 0 then
    [(37,3,3),(7,6,2),(41,5,5),(211,30,1),(61,60,2)] else
  if a == 151 && h == -1 && p == 0 then
    [(37,3,3),(7,6,2),(41,5,5),(211,30,1),(61,60,2)] else
  if a == 3 && h == 51 && p == 0 then
    [(41,5,5)] else
  if a == 51 && h == 3 && p == 0 then
    [(11,2,2),(17,16,8),(29,28,7),(281,28,1),(113,112,1),(337,336,3)] else
  if a == 1 && h == 161 && p == 0 then
    [(11,2,2)] else
  if a == 7 && h == 23 && p == 0 then
    [(11,2,2)] else
  if a == 23 && h == 7 && p == 0 then
    [(11,2,2)] else
  if a == 161 && h == 1 && p == 0 then
    [(11,2,2)] else
  if a == 2 && h == 82 && p == 0 then
    [(41,5,5)] else
  if a == 82 && h == 2 && p == 0 then
    [(37,3,3),(31,15,5),(41,5,1)] else
  if a == 1 && h == -167 && p == 0 then
    [(11,2,2)] else
  if a == 167 && h == -1 && p == 0 then
    [(11,2,2)] else
  if a == 1 && h == 169 && p == 0 then
    [(11,2,2),(13,6,3),(37,3,1)] else
  if a == 169 && h == 1 && p == 0 then
    [(11,2,2),(13,6,3),(43,21,7),(127,42,1)] else
  if a == 2 && h == -94 && p == 0 then
    [(41,5,5),(31,15,3),(7,6,2),(211,30,1),(73,8,4),(17,16,2)] else
  if a == 94 && h == -2 && p == 0 then
    [(41,5,5),(31,15,3),(7,6,2),(211,30,1),(73,8,4),(17,16,2)] else
  if a == 1 && h == 191 && p == 1 then
    [(11,2,2),(13,6,3),(61,60,10),(281,28,7),(29,28,1),(421,140,1)] else
  if a == 1 && h == -191 && p == 0 then
    [(11,2,2)] else
  if a == 191 && h == 1 && p == 1 then
    [(13,6,6),(31,15,5),(61,60,2),(29,28,7),(281,28,1),(421,140,1),(127,42,1),(463,154,11),(661,220,1),(1321,55,1),(617,88,2)] else
  if a == 191 && h == -1 && p == 0 then
    [(11,2,2)] else
  if a == 1 && h == 193 && p == 0 then
    [(37,3,3),(13,6,2),(73,8,4),(23,22,11),(617,88,1),(89,44,1),(881,440,5),(661,220,1)] else
  if a == 1 && h == -193 && p == 1 then
    [(37,3,3),(41,5,5),(241,30,2),(211,30,1)] else
  if a == 193 && h == 1 && p == 0 then
    [(41,5,5)] else
  if a == 193 && h == -1 && p == 1 then
    [(37,3,3),(41,5,5),(241,30,2),(211,30,1)] else
  if a == 2 && h == 98 && p == 0 then
    [(11,2,2)] else
  if a == 98 && h == 2 && p == 0 then
    [(11,2,2)] else
  if a == 1 && h == -199 && p == 0 then
    [(11,2,2)] else
  if a == 199 && h == -1 && p == 0 then
    [(11,2,2)] else
  if a == 3 && h == -69 && p == 0 then
    [(11,2,2),(13,6,3),(41,5,5),(31,15,1),(23,22,11),(991,495,3),(397,99,1)] else
  if a == 69 && h == -3 && p == 0 then
    [(11,2,2),(13,6,3),(41,5,5),(31,15,1),(23,22,11),(991,495,3),(397,99,1)] else
  if a == 1 && h == 209 && p == 0 then
    [(11,2,2),(7,6,3),(37,3,1)] else
  if a == 11 && h == 19 && p == 0 then
    [(7,6,6),(13,6,1)] else
  if a == 19 && h == 11 && p == 0 then
    [(13,6,6),(7,6,1)] else
  if a == 209 && h == 1 && p == 0 then
    [(11,2,2),(37,3,3),(7,6,1)] else
  if a == 1 && h == 217 && p == 0 then
    [(7,6,6),(13,6,1),(43,21,7),(127,42,1),(281,28,2),(29,28,1)] else
  if a == 7 && h == 31 && p == 0 then
    [(37,3,3),(7,6,2)] else
  if a == 31 && h == 7 && p == 0 then
    [(37,3,3),(7,6,2)] else
  if a == 217 && h == 1 && p == 0 then
    [(41,5,5),(31,15,3),(7,6,2),(13,6,1),(61,60,2)] else
  if a == 1 && h == -223 && p == 0 then
    [(37,3,3)] else
  if a == 223 && h == -1 && p == 0 then
    [(37,3,3)] else
  if a == 1 && h == 233 && p == 0 then
    [(11,2,2),(7,6,3),(31,15,5),(241,30,1),(41,5,1)] else
  if a == 233 && h == 1 && p == 0 then
    [(11,2,2),(37,3,3),(7,6,1),(13,6,1)] else
  if a == 1 && h == -239 && p == 0 then
    [(7,6,6),(211,30,5),(31,15,1)] else
  if a == 239 && h == -1 && p == 0 then
    [(7,6,6),(211,30,5),(31,15,1)] else
  if a == 1 && h == 241 && p == 0 then
    [(11,2,2)] else
  if a == 241 && h == 1 && p == 0 then
    [(11,2,2)] else
  if a == 1 && h == -247 && p == 0 then
    [(41,5,5),(13,6,6),(211,30,1),(7,6,1)] else
  if a == 13 && h == -19 && p == 0 then
    [(41,5,5),(31,15,3),(13,6,2)] else
  if a == 19 && h == -13 && p == 0 then
    [(41,5,5),(31,15,3),(13,6,2)] else
  if a == 247 && h == -1 && p == 0 then
    [(41,5,5),(13,6,6),(211,30,1),(7,6,1)] else
  []

private def hand (a : ℕ) (h : ℤ) (p : ℕ) : Bool :=
  h == a || h == -(a : ℤ) ||
    (p == 0 && (h == -7*a || (a : ℤ) == -7*h))

private def exceptional (a : ℕ) (h : ℤ) (p : ℕ) : Bool :=
  p == 0 && ((a == 1 && h == 17) || (a == 17 && h == 1) ||
    (a == 2 && h == -46) || (a == 46 && h == -2))

private def passes (a : ℕ) (h : ℤ) (p m t : ℕ) :=
  hits a (res m h) p m t

private def row (B a : ℕ) (h : ℤ) (p : ℕ) : Bool :=
  hand a h p || !passes a h p 8 0 ||
  (B == 17 && !passes a h p 3 0) ||
  (B == 257 && (!passes a h p 25 0 || !passes a h p 27 18)) ||
  !passes a h p 256 0 ||
  (B == 257 && (exceptional a h p || reject a h p (witnesses a h p) 1 0))

private def sweep (B l count : ℕ) : Bool :=
  (List.range count).all fun i =>
    let a := l+i
    (List.range ((B-1)/a)).all fun j =>
      let b : ℤ := ↑(j+1 : ℕ)
      row B a b 0 && row B a b 1 && row B a (-b) 0 && row B a (-b) 1


private theorem small9 : sweep 9 1 8 = true := by decide +kernel
private theorem small17 : sweep 17 1 16 = true := by decide +kernel

/- Split the exhaustive calculation to bound the kernel's working set. -/
private theorem block1 : sweep 257 1 1 = true := by decide +kernel
private theorem block2 : sweep 257 2 1 = true := by decide +kernel
private theorem block3 : sweep 257 3 1 = true := by decide +kernel
private theorem block4 : sweep 257 4 2 = true := by decide +kernel
private theorem block6 : sweep 257 6 3 = true := by decide +kernel
private theorem block9 : sweep 257 9 5 = true := by decide +kernel
private theorem block14 : sweep 257 14 8 = true := by decide +kernel
private theorem block22 : sweep 257 22 10 = true := by decide +kernel
private theorem block32 : sweep 257 32 18 = true := by decide +kernel
private theorem block50 : sweep 257 50 26 = true := by decide +kernel
private theorem block76 : sweep 257 76 36 = true := by decide +kernel
private theorem block112 : sweep 257 112 48 = true := by decide +kernel
private theorem block160 : sweep 257 160 50 = true := by decide +kernel
private theorem block210 : sweep 257 210 47 = true := by decide +kernel

private theorem checked {B a : ℕ} {h : ℤ} (hb : B = 9 ∨ B = 17 ∨ B = 257)
    (ha : 0 < a) (hh : h ≠ 0) (hz : a*h.natAbs < B) (k : ℕ) :
    row B a h (k%2) = true := by
  have hpos := Int.natAbs_pos.mpr hh
  have halt : a < B := lt_of_le_of_lt (Nat.le_mul_of_pos_right a hpos) hz
  have useBlock {l count : ℕ} (he : sweep B l count = true)
      (hl : l ≤ a) (hu : a < l+count) : row B a h (k%2) = true := by
    unfold sweep at he
    have h₁ := List.all_eq_true.mp he (a-l) (List.mem_range.mpr (by omega))
    dsimp only at h₁
    rw [Nat.add_sub_of_le hl] at h₁
    have hle : h.natAbs ≤ (B-1)/a :=
      (Nat.le_div_iff_mul_le ha).mpr (by rw [mul_comm]; omega)
    have h₂ := List.all_eq_true.mp h₁ (h.natAbs-1) (List.mem_range.mpr (by omega))
    simp only [Nat.sub_add_cancel hpos, Int.natCast_natAbs, Bool.and_eq_true] at h₂
    rcases le_total 0 h with h'|h'
    · rw [abs_of_nonneg h'] at h₂
      rcases show k%2 = 0 ∨ k%2 = 1 by omega with e|e
      · rw [e]; exact h₂.1.1.1
      · rw [e]; exact h₂.1.1.2
    · rw [abs_of_nonpos h', neg_neg] at h₂
      rcases show k%2 = 0 ∨ k%2 = 1 by omega with e|e
      · rw [e]; exact h₂.1.2
      · rw [e]; exact h₂.2
  rcases hb with rfl|rfl|rfl
  · exact useBlock small9 ha (by omega)
  · exact useBlock small17 ha (by omega)
  by_cases h1 : a < 2
  · exact useBlock block1 (by omega) h1
  by_cases h2 : a < 3
  · exact useBlock block2 (by omega) h2
  by_cases h3 : a < 4
  · exact useBlock block3 (by omega) h3
  by_cases h4 : a < 6
  · exact useBlock block4 (by omega) h4
  by_cases h6 : a < 9
  · exact useBlock block6 (by omega) h6
  by_cases h9 : a < 14
  · exact useBlock block9 (by omega) h9
  by_cases h14 : a < 22
  · exact useBlock block14 (by omega) h14
  by_cases h22 : a < 32
  · exact useBlock block22 (by omega) h22
  by_cases h32 : a < 50
  · exact useBlock block32 (by omega) h32
  by_cases h50 : a < 76
  · exact useBlock block50 (by omega) h50
  by_cases h76 : a < 112
  · exact useBlock block76 (by omega) h76
  by_cases h112 : a < 160
  · exact useBlock block112 (by omega) h112
  by_cases h160 : a < 210
  · exact useBlock block160 (by omega) h160
  exact useBlock block210 (by omega) (by omega)


private def projection (a : ℕ) (h : ℤ) (m t d : ℕ) (l : List ℕ) : Bool :=
  (states m (2*m-1)).all fun s =>
    !(s.1%2 == 0 && (a*s.2.1 + res m h*s.2.2)%m == t) || l.contains (s.1%d)

private theorem project {a : ℕ} {h : ℤ} {m t d k : ℕ} {l : List ℕ}
    (hm : 1 < m) (hd : d ∣ 2*m) (hk : k%2 = 0)
    (ht : res m (form a h k) = t) (hc : projection a h m t d l = true) :
    k%d ∈ l := by
  have he := List.all_eq_true.mp hc _ (stateAt hm k)
  simpa [Nat.mod_mod_of_dvd _ (dvd_mul_right 2 m), Nat.mod_mod_of_dvd _ hd,
    hk, atForm hm, ht] using he

private theorem decimalMods {n k a : ℕ} {h : ℤ} (hn : 8 ≤ n)
    (he : form a h k = 18 * 10^n) :
    res 256 (form a h k) = 0 ∧ res 25 (form a h k) = 0 ∧ res 27 (form a h k) = 18 ∧
    res 11 (form a h k) = (if n%2 = 0 then 7 else 4) := by
  rw [he]
  have z (m : ℤ) (hd : m ∣ 10^8) : (18 * 10^n : ℤ) % m = 0 :=
    Int.emod_eq_zero_of_dvd (dvd_mul_of_dvd_right (hd.trans (pow_dvd_pow 10 hn)) 18)
  have h₃ : (18 * 10^n : ℤ) ≡ 18 [ZMOD 27] := by
    clear hn he z
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ, ← mul_assoc]
      exact (ih.mul_right 10).trans (by decide)
  have h₁ := ((show (10 : ℤ) ≡ -1 [ZMOD 11] by decide).pow n).mul_left 18
  refine ⟨congrArg Int.toNat (z 256 (by decide)), congrArg Int.toNat (z 25 (by decide)),
    congrArg Int.toNat (show (18 * 10^n : ℤ) % 27 = 18 from h₃), ?_⟩
  rcases Nat.even_or_odd n with e|e
  · rw [e.neg_one_pow] at h₁
    rw [ite_eq_left (Nat.even_iff.mp e)]
    exact congrArg Int.toNat (show (18 * 10^n : ℤ) % 11 = 7 from h₁)
  · rw [e.neg_one_pow] at h₁
    rw [ite_eq_right (by have := Nat.odd_iff.mp e; omega)]
    exact congrArg Int.toNat (show (18 * 10^n : ℤ) % 11 = 4 from h₁)


private theorem nine {w : ℕ} (hw : w%3 ≠ 0) : jacobiSym 9 w = 1 := by
  have hg : (3 : ℤ).gcd w = 1 := by
    change Nat.gcd 3 w = 1
    rw [Nat.gcd_rec]
    rcases show w%3 = 1 ∨ w%3 = 2 by omega with h|h <;> rw [h] <;> decide
  exact jacobiSym.sq_one' hg

private theorem five {w : ℕ} (hw : Odd w) :
    jacobiSym 5 w = jacobiSym (w%5 : ℕ) 5 := by
  rw [show (5 : ℤ) = ↑(5 : ℕ) by rfl, jacobiSym.quadratic_reciprocity_one_mod_four
    (by decide : 5%4 = 1) hw, Int.natCast_emod]
  exact jacobiSym.mod_left _ _

private theorem two {w : ℕ} (hw : Odd w) :
    jacobiSym 2 w = jacobiSym 2 (w%8) := jacobiSym.mod_right 2 hw

private theorem negOne {w : ℕ} (hw : Odd w) :
    jacobiSym (-1) w = jacobiSym (-1) (w%4) := jacobiSym.mod_right (-1) hw

private theorem odd11 {n k a : ℕ} {h : ℤ} (hk : k%2 = 0)
    (he : res 11 (form a h k) = (if n%2 = 0 then 7 else 4))
    (hc : projection a h 11 7 11 [] = true) : Odd n := by
  by_contra hh
  rw [ite_eq_left (Nat.even_iff.mp (Nat.not_odd_iff_even.mp hh))] at he
  simpa using project (by decide) (by decide) hk he hc


private theorem jac1_div {k : ℕ} :
    let w := if k%27 = 10 then (k-1)/9 else k-1
    w ∣ k-1 := by
  intro w
  exact by
    unfold w; split
    · exact ⟨9, by omega⟩
    · exact dvd_refl _

private theorem jac1_eight {k : ℕ} (hu : k%32 = 12) :
    let w := if k%27 = 10 then (k-1)/9 else k-1
    w%8 = 3 := by
  intro w
  exact (by unfold w; split <;> omega)

private theorem jac1_five {k : ℕ} (hv : k%5 = 3) :
    let w := if k%27 = 10 then (k-1)/9 else k-1
    w%5 = 2 ∨ w%5 = 3 := by
  intro w
  exact (by unfold w; split <;> omega)

private theorem jac1_three {k : ℕ} (hz : k%27 = 10 ∨ k%27 = 26) :
    let w := if k%27 = 10 then (k-1)/9 else k-1
    w%3 ≠ 0 := by
  intro w
  exact (by unfold w; split <;> omega)

/-- The Jacobi obstruction for the coefficient pair (1, 17). -/
theorem pade_jacobi_one_seventeen {n k : ℕ} (hn : 8 ≤ n) (hk : 3 ≤ k) (hp : k%2 = 0) :
    1 * (D k : ℤ) + 17 * D (k-1) ≠ 18 * 10^n := by
  intro he
  have eq : form (↑(1 : ℕ)) 17 k = 18 * 10^n := by
    simp only [form, padePrevious, ite_eq_right (show k ≠ 0 by omega)]
    push_cast
    linear_combination 1 * he
  obtain ⟨x,y,z,_⟩ := decimalMods hn eq
  have hu := project (d := 32) (l := [12]) (by decide) (by decide) hp x (by decide +kernel)
  have hv := project (d := 5) (l := [3]) (by decide) (by decide) hp y (by decide +kernel)
  have hz := project (d := 27) (l := [10,26]) (by decide) (by decide) hp z (by decide +kernel)
  clear x y z he
  simp at hu hv hz
  let w := if k%27 = 10 then (k-1)/9 else k-1
  have hw : w ∣ k-1 := jac1_div
  have hw8 : w%8 = 3 := jac1_eight hu
  have hw5 : w%5 = 2 ∨ w%5 = 3 := jac1_five hv
  have hw3 : w%3 ≠ 0 := jac1_three hz
  clear hu hv hz
  have wo : Odd w := Nat.odd_iff.mpr (by rw [← Nat.mod_mod_of_dvd w (by decide : 2 ∣ 8), hw8])
  have hc := anchor (k := k) (r := 1) ↑(1 : ℕ) 17 (by omega) hw
  rw [eq, (show Odd (k-1) from Nat.odd_iff.mpr (by omega)).neg_one_pow,
    show -1 * form ↑(1 : ℕ) 17 1 = -1 * (2*9) by decide] at hc
  clear eq
  have hj := jacobiSym.mod_left' hc
  have j₂ := two wo
  rw [hw8] at j₂
  norm_num at j₂
  have j₅ : jacobiSym 5 w = -1 := by
    rw [five wo]
    rcases hw5 with e|e <;> rw [e] <;> norm_num
  have jm := negOne wo
  rw [show w%4 = 3 by rw [← Nat.mod_mod_of_dvd w (by decide : 4 ∣ 8), hw8]] at jm
  norm_num at jm
  rw [show (18 : ℤ) = 2*9 by decide, show (10 : ℤ) = 2*5 by decide] at hj
  simp only [jacobiSym.mul_left, jacobiSym.pow_left, nine hw3, j₂, j₅, jm] at hj
  norm_num at hj


private theorem jac2_div {k : ℕ} (hu : k%32 = 20) :
    let w := k/4
    w ∣ k-0 := by
  intro w
  exact ⟨4, by unfold w; omega⟩

private theorem jac2_eight {k : ℕ} (hu : k%32 = 20) :
    let w := k/4
    w%8 = 5 := by
  intro w
  exact (by unfold w; omega)

private theorem jac2_five {k : ℕ} (hu : k%32 = 20) (hv : k%5 = 2) :
    let w := k/4
    w%5 = 3 := by
  intro w
  exact (by unfold w; omega)

private theorem jac2_three {k : ℕ} (hu : k%32 = 20) (hz : k%27 = 19 ∨ k%27 = 26) :
    let w := k/4
    w%3 ≠ 0 := by
  intro w
  exact (by unfold w; omega)

/-- The Jacobi obstruction for the coefficient pair (17, 1). -/
theorem pade_jacobi_seventeen_one {n k : ℕ} (hn : 8 ≤ n) (hk : 3 ≤ k) (hp : k%2 = 0) :
    17 * (D k : ℤ) + 1 * D (k-1) ≠ 18 * 10^n := by
  intro he
  have eq : form (↑(17 : ℕ)) 1 k = 18 * 10^n := by
    simp only [form, padePrevious, ite_eq_right (show k ≠ 0 by omega)]
    push_cast
    linear_combination 1 * he
  obtain ⟨x,y,z,_⟩ := decimalMods hn eq
  have hu := project (d := 32) (l := [20]) (by decide) (by decide) hp x (by decide +kernel)
  have hv := project (d := 5) (l := [2]) (by decide) (by decide) hp y (by decide +kernel)
  have hz := project (d := 27) (l := [19,26]) (by decide) (by decide) hp z (by decide +kernel)
  clear x y z he
  simp at hu hv hz
  let w := k/4
  have hw : w ∣ k-0 := jac2_div hu
  have hw8 : w%8 = 5 := jac2_eight hu
  have hw5 : w%5 = 3 := jac2_five hu hv
  have hw3 : w%3 ≠ 0 := jac2_three hu hz
  clear hu hv hz
  have wo : Odd w := Nat.odd_iff.mpr (by rw [← Nat.mod_mod_of_dvd w (by decide : 2 ∣ 8), hw8])
  have hc := anchor (k := k) (r := 0) ↑(17 : ℕ) 1 (by omega) hw
  rw [eq, (show Even (k-0) from Nat.even_iff.mpr (by omega)).neg_one_pow,
    show 1 * form ↑(17 : ℕ) 1 0 = 4*4 by decide] at hc
  clear eq
  have hj := jacobiSym.mod_left' hc
  have j₂ := two wo
  rw [hw8] at j₂
  norm_num at j₂
  have j₅ : jacobiSym 5 w = -1 := by
    rw [five wo]
    rw [hw5]; norm_num
  rw [show (18 : ℤ) = 2*9 by decide, show (10 : ℤ) = 2*5 by decide] at hj
  simp only [jacobiSym.mul_left, jacobiSym.pow_left, nine hw3, j₂, j₅, jacobiSym.at_four wo] at hj
  norm_num at hj


private theorem jac3_div {k : ℕ} (hu : k%32 = 22) :
    let w := (k-2)/4
    w ∣ k-2 := by
  intro w
  exact ⟨4, by unfold w; omega⟩

private theorem jac3_eight {k : ℕ} (hu : k%32 = 22) :
    let w := (k-2)/4
    w%8 = 5 := by
  intro w
  exact (by unfold w; omega)

private theorem jac3_five {k : ℕ} (hu : k%32 = 22) (hv : k%5 = 3) :
    let w := (k-2)/4
    w%5 = 4 := by
  intro w
  exact (by unfold w; omega)

private theorem jac3_three {k : ℕ} (hu : k%32 = 22) (hz : k%27 = 3) :
    let w := (k-2)/4
    w%3 ≠ 0 := by
  intro w
  exact (by unfold w; omega)

/-- The Jacobi obstruction for the coefficient pair (1, -23). -/
theorem pade_jacobi_one_neg_twentyThree {n k : ℕ} (hn : 8 ≤ n) (hk : 3 ≤ k) (hp : k%2 = 0) :
    1 * (D k : ℤ) - 23 * D (k-1) ≠ 9 * 10^n := by
  intro he
  have eq : form (↑(2 : ℕ)) (-46) k = 18 * 10^n := by
    simp only [form, padePrevious, ite_eq_right (show k ≠ 0 by omega)]
    push_cast
    linear_combination 2 * he
  obtain ⟨x,y,z,t⟩ := decimalMods hn eq
  have hu := project (d := 32) (l := [22]) (by decide) (by decide) hp x (by decide +kernel)
  have hv := project (d := 5) (l := [3]) (by decide) (by decide) hp y (by decide +kernel)
  have hz := project (d := 27) (l := [3]) (by decide) (by decide) hp z (by decide +kernel)
  have hn' := odd11 hp t (by decide +kernel)
  clear t
  clear x y z he
  simp at hu hv hz
  let w := (k-2)/4
  have hw : w ∣ k-2 := jac3_div hu
  have hw8 : w%8 = 5 := jac3_eight hu
  have hw5 : w%5 = 4 := jac3_five hu hv
  have hw3 : w%3 ≠ 0 := jac3_three hu hz
  clear hu hv hz
  have wo : Odd w := Nat.odd_iff.mpr (by rw [← Nat.mod_mod_of_dvd w (by decide : 2 ∣ 8), hw8])
  have hc := anchor (k := k) (r := 2) ↑(2 : ℕ) (-46) (by omega) hw
  rw [eq, (show Even (k-2) from Nat.even_iff.mpr (by omega)).neg_one_pow,
    show 1 * form ↑(2 : ℕ) (-46) 2 = -1 * (2 * (4*4)) by decide] at hc
  clear eq
  have hj := jacobiSym.mod_left' hc
  have j₂ := two wo
  rw [hw8] at j₂
  norm_num at j₂
  have j₅ : jacobiSym 5 w = 1 := by
    rw [five wo]
    rw [hw5]; norm_num
  have jm := negOne wo
  rw [show w%4 = 1 by rw [← Nat.mod_mod_of_dvd w (by decide : 4 ∣ 8), hw8]] at jm
  norm_num at jm
  rw [show (18 : ℤ) = 2*9 by decide, show (10 : ℤ) = 2*5 by decide] at hj
  simp only [jacobiSym.mul_left, jacobiSym.pow_left, nine hw3, j₂, j₅, jm, jacobiSym.at_four wo] at hj
  norm_num [hn'.neg_one_pow] at hj


private theorem jac4_div {k : ℕ}  :
    let w := k-1
    w ∣ k-1 := by
  intro w
  exact dvd_refl _

private theorem jac4_eight {k : ℕ} (hu : k%32 = 10) :
    let w := k-1
    w%8 = 1 := by
  intro w
  exact (by unfold w; omega)

private theorem jac4_five {k : ℕ} (hv : k%5 = 2) :
    let w := k-1
    w%5 = 1 := by
  intro w
  exact (by unfold w; omega)

private theorem jac4_three {k : ℕ} (hz : k%27 = 24) :
    let w := k-1
    w%3 ≠ 0 := by
  intro w
  exact (by unfold w; omega)

private theorem jac4_eleven {k : ℕ} (hk : 3 ≤ k) (ht : k%11 = 0 ∨ k%11 = 3 ∨ k%11 = 8) :
    let w := k-1
    w%11 = 10 ∨ w%11 = 2 ∨ w%11 = 7 := by
  intro w
  exact (by unfold w; omega)

/-- The Jacobi obstruction for the coefficient pair (23, -1). -/
theorem pade_jacobi_twentyThree_neg_one {n k : ℕ} (hn : 8 ≤ n) (hk : 3 ≤ k) (hp : k%2 = 0) :
    23 * (D k : ℤ) - 1 * D (k-1) ≠ 9 * 10^n := by
  intro he
  have eq : form (↑(46 : ℕ)) (-2) k = 18 * 10^n := by
    simp only [form, padePrevious, ite_eq_right (show k ≠ 0 by omega)]
    push_cast
    linear_combination 2 * he
  obtain ⟨x,y,z,t⟩ := decimalMods hn eq
  have hu := project (d := 32) (l := [10]) (by decide) (by decide) hp x (by decide +kernel)
  have hv := project (d := 5) (l := [2]) (by decide) (by decide) hp y (by decide +kernel)
  have hz := project (d := 27) (l := [24]) (by decide) (by decide) hp z (by decide +kernel)
  have hn' := odd11 hp t (by decide +kernel)
  rw [ite_eq_right (by have := Nat.odd_iff.mp hn'; omega)] at t
  have ht := project (d := 11) (l := [0,3,8]) (by decide) (by decide) hp t (by decide +kernel)
  simp at ht
  clear t
  clear x y z he
  simp at hu hv hz
  let w := k-1
  have hw : w ∣ k-1 := jac4_div
  have hw8 : w%8 = 1 := jac4_eight hu
  have hw5 : w%5 = 1 := jac4_five hv
  have hw3 : w%3 ≠ 0 := jac4_three hz
  have hw11 : w%11 = 10 ∨ w%11 = 2 ∨ w%11 = 7 := jac4_eleven hk ht
  clear hu hv hz ht
  have wo : Odd w := Nat.odd_iff.mpr (by rw [← Nat.mod_mod_of_dvd w (by decide : 2 ∣ 8), hw8])
  have hc := anchor (k := k) (r := 1) ↑(46 : ℕ) (-2) (by omega) hw
  rw [eq, (show Odd (k-1) from Nat.odd_iff.mpr (by omega)).neg_one_pow,
    show -1 * form ↑(46 : ℕ) (-2) 1 = -1 * (4 * 11) by decide] at hc
  clear eq
  have hj := jacobiSym.mod_left' hc
  have j₂ := two wo
  rw [hw8] at j₂
  norm_num at j₂
  have j₅ : jacobiSym 5 w = 1 := by
    rw [five wo]
    rw [hw5]; norm_num
  have jm := negOne wo
  rw [show w%4 = 1 by rw [← Nat.mod_mod_of_dvd w (by decide : 4 ∣ 8), hw8]] at jm
  norm_num at jm
  have j₁₁ : jacobiSym 11 w = -1 := by
    rw [show (11 : ℤ) = ↑(11 : ℕ) by rfl,
      jacobiSym.quadratic_reciprocity_one_mod_four' (by decide : Odd 11)
        (by rw [← Nat.mod_mod_of_dvd w (by decide : 4 ∣ 8), hw8] : w%4 = 1), jacobiSym.mod_left, ← Int.natCast_emod]
    rcases hw11 with e|e|e <;>
      rw [e] <;> norm_num
  rw [show (18 : ℤ) = 2*9 by decide, show (10 : ℤ) = 2*5 by decide] at hj
  simp only [jacobiSym.mul_left, jacobiSym.pow_left, nine hw3, j₂, j₅, jm, jacobiSym.at_four wo, j₁₁] at hj
  norm_num at hj


private theorem strip {n c : ℕ} {z : ℤ} (hc : 0 < c) (hu : c ≤ 256)
    (hd : (2 : ℤ)^n ∣ c*z) : (2 : ℤ)^(n-8) ∣ z := by
  have hv := pow_dvd_iff_le_emultiplicity.mp hd
  rw [emultiplicity_mul Int.prime_two, emultiplicity_two_natCast,
    emultiplicity_nat_two _ hc] at hv
  have h : 2^multiplicity 2 c ∣ c :=
    pow_dvd_of_le_emultiplicity (by rw [emultiplicity_nat_two _ hc])
  have hl := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    (show 2^multiplicity 2 c ≤ 2^8 from (Nat.le_of_dvd hc h).trans hu)
  apply pow_dvd_of_le_emultiplicity
  rw [ENat.natCast_sub, tsub_le_iff_right, add_comm]
  exact hv.trans (add_le_add_left (ENat.natCast_le_natCast.mpr hl) _)

private theorem handBound {k n a : ℕ} {h : ℤ} (hk : 3 ≤ k) (ha : 0 < a)
    (hh : h ≠ 0) (ha' : a ≤ 256) (hh' : h.natAbs ≤ 256)
    (hd : (2 : ℤ)^n ∣ form a h k) (hs : hand a h (k%2) = true) :
    2^(n-8) ≤ 8*k^2 := by
  simp only [hand, Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at hs
  simp only [form, padePrevious, ite_eq_right (show k ≠ 0 by omega)] at hd
  have step {r : ℕ} {z : ℤ} (hr : 0 < r) (hr' : r ≤ k+2)
      (hv : emultiplicity (2 : ℤ) z = 2 + emultiplicity (2 : ℤ) (r : ℤ))
      (hz : (2 : ℤ)^(n-8) ∣ z) : 2^(n-8) ≤ 8*k^2 := by
    have hle := pow_dvd_iff_le_emultiplicity.mp hz
    rw [hv, emultiplicity_two_natCast, emultiplicity_nat_two _ hr,
      ← Nat.cast_ofNat (R := ℕ∞), ← Nat.cast_add] at hle
    have hr₁ := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mpr
      (ENat.natCast_le_natCast.mp hle)
    have hr₂ : 2^multiplicity 2 r ∣ r :=
      pow_dvd_of_le_emultiplicity (by rw [emultiplicity_nat_two _ hr])
    rw [pow_add] at hr₁
    nlinarith [Nat.le_of_dvd hr hr₂]
  rcases hs with (rfl|rfl)|⟨e,b|b⟩
  · have hv := pade_adjacent_power_two_bound (j := k-1) (r := n-8) (by omega) true
    rw [Nat.sub_add_cancel (by omega : 1 ≤ k)] at hv
    exact hv (strip ha ha' (by convert hd using 1; simp; ring))
  · have hv := pade_adjacent_power_two_bound (j := k-1) (r := n-8) (by omega) false
    rw [Nat.sub_add_cancel (by omega : 1 ≤ k)] at hv
    exact hv (strip ha ha' (by convert hd using 1; simp; ring))
  · have hv := pade_valuation_two_minus_seven (by omega : 0 < k) e
    rw [show (k : ℤ)-2 = ↑(k-2 : ℕ) by omega] at hv
    rw [b] at hd
    exact step (by omega) (by omega) hv (strip ha ha' (by convert hd using 1; ring))
  · have hv := pade_valuation_two_seven_minus (by omega : 0 < k) e
    rw [show (k : ℤ)+2 = ↑(k+2 : ℕ) by omega] at hv
    have hb : (h.natAbs : ℤ) = -h := by omega
    rw [b] at hd
    exact step (by omega) (by omega) hv (strip (Int.natAbs_pos.mpr hh) hh'
      (by rw [hb]; convert hd using 1; ring))


private theorem lowerError (i : ℕ) :
    1 ≤ (D (i+1) : ℝ) * |(D i : ℝ) * Real.exp 1 - padeNumerator i| := by
  have e : (D (i+1) : ℝ) * ((D i : ℝ) * Real.exp 1 - padeNumerator i) -
      (D i : ℝ) * ((D (i+1) : ℝ) * Real.exp 1 - padeNumerator (i+1)) = 2 * (-1)^i := by
    have he : (padeNumerator (i+1) : ℝ) * D i - (padeNumerator i : ℝ) * D (i+1) =
        2 * (-1)^i := by exact_mod_cast pade_determinant i
    linear_combination he
  have h := abs_sub_le ((D (i+1) : ℝ) * ((D i : ℝ)*Real.exp 1 - padeNumerator i))
    0 ((D i : ℝ) * ((D (i+1) : ℝ)*Real.exp 1 - padeNumerator (i+1)))
  rw [e, sub_zero, zero_sub, abs_neg, abs_mul, abs_pow, abs_neg, abs_one, one_pow,
    abs_mul, abs_mul, Nat.abs_cast, Nat.abs_cast] at h
  have hpos (j : ℕ) : (0 : ℝ) < D j := by exact_mod_cast padeDenominator_pos j
  have hh : 2 * D i ≤ D (i+2) := by
    have hs := ClassicalDigitObstructions.padeDenominator_step i
    have hm := ClassicalDigitObstructions.padeDenominator_mono (Nat.le_succ i)
    nlinarith
  have ht : (D i : ℝ) * (2 / D (i+2) : ℝ) ≤ 1 := by
    rw [← mul_div_assoc, div_le_iff₀ (hpos _), one_mul, mul_comm]
    exact_mod_cast hh
  norm_num at h
  linarith [mul_lt_mul_of_pos_left (pade_error_lt (i+1)) (hpos i)]

private theorem noCoincidence {q n i : ℕ} {p : ℤ} (hi : 1 ≤ i)
    (hq : 0 < q) (hd : 2^n ∣ q)
    (hg : ∀ j : ℕ, 0 < j → D j ≤ 4*q → 129 * (4*j+3) < 2^n)
    (hs : (q : ℝ)*|(q : ℝ)*Real.exp 1-p| ≤ 129) :
    (padeNumerator i : ℤ)*q - (D i : ℤ)*p ≠ 0 := by
  intro hz
  have he := pade_determinant i
  have hd' : (D i : ℤ) ∣ (2 : ℤ) * (-1 : ℤ) ^ i * q := by
    refine ⟨(padeNumerator (i + 1) : ℤ) * q - D (i + 1) * p, ?_⟩
    linear_combination -(q : ℤ) * he - (D (i + 1) : ℤ) * hz
  have hd₂ : (D i : ℤ) ∣ (2 : ℤ) * q := by
    rcases Nat.even_or_odd i with h|h
    · simpa [h.neg_one_pow] using hd'
    · simpa [h.neg_one_pow] using hd'
  have hdiv := (pade_coprime_two i).dvd_of_dvd_mul_left
    (show D i ∣ 2*q by exact_mod_cast hd₂)
  have hdq := Nat.le_of_dvd hq hdiv
  have hlarge := hg i hi (by omega)
  have hpow := Nat.le_of_dvd hq (((pade_coprime_two i).pow_right n).mul_dvd_of_dvd_of_dvd hdiv hd)
  have hu : D (i+1) ≤ (4*i+3) * D i := by
    obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : i ≠ 0)
    have hm := ClassicalDigitObstructions.padeDenominator_mono (Nat.le_succ j)
    rw [padeDenominator]
    nlinarith
  have hbig : 129 * (D (i+1) : ℝ) < q := by
    exact_mod_cast (show 129 * D (i+1) < q by
      nlinarith [Nat.mul_lt_mul_of_pos_left hlarge (padeDenominator_pos i)])
  have h₁ : (q : ℝ)*((D i : ℝ)*Real.exp 1 - padeNumerator i) =
      (D i : ℝ)*((q : ℝ)*Real.exp 1-p) := by
    have hh : (padeNumerator i : ℝ)*q - (D i : ℝ)*p = 0 := by exact_mod_cast hz
    linear_combination -hh
  have hl := congrArg abs h₁
  rw [abs_mul, abs_mul, Nat.abs_cast, Nat.abs_cast] at hl
  have hm : (D i : ℝ) ≤ q := by exact_mod_cast hdq
  have hle : (q : ℝ) * |(D i : ℝ)*Real.exp 1 - padeNumerator i| ≤ 129 := by
    rw [hl]
    exact (mul_le_mul_of_nonneg_right hm (abs_nonneg _)).trans hs
  nlinarith only [mul_le_mul_of_nonneg_left hle (Nat.cast_nonneg (D (i+1))),
    mul_le_mul_of_nonneg_left (lowerError i) (Nat.cast_nonneg (α := ℝ) q), hbig]

private theorem growth (s b : ℕ) (hs : 0 < s) (hb : 2 ≤ b) (J : ℕ) :
    ∀ᶠ n : ℕ in atTop, let q := s*b^n
      8 ≤ n ∧ 7 ≤ q ∧ D (J+1) ≤ q ∧
      ∀ i : ℕ, 0 < i → D i ≤ 4*q →
        129*(4*i+3) < 2^n ∧ 8*i^2 < 2^(n-8) := by
  let C := s+b+3
  have hc : 0 < C := by unfold C; omega
  have ht : (0 : ℝ) < 1/(4096*C^2) := by positivity
  filter_upwards [eventually_ge_atTop (max 8 (D (J+1))),
    (tendsto_pow_const_div_const_pow_of_one_lt 2 (r := (2 : ℝ)) (by norm_num)).eventually_lt_const ht]
    with n hn hn'
  intro q
  have hq : n < q := (Nat.lt_pow_self (a := b) (n := n) hb).trans_le (Nat.le_mul_of_pos_left _ hs)
  refine ⟨by omega, by omega, by omega, ?_⟩
  intro i hi hD
  have hq' : q ≤ 2^(s+b*n) := by
    rw [pow_add, pow_mul]
    exact Nat.mul_le_mul (Nat.lt_pow_self (by decide : 1 < 2)).le
      (Nat.pow_le_pow_left (Nat.lt_pow_self (by decide : 1 < 2)).le _)
  have hi' : i ≤ C*n := by
    have h := pade_index_bound hi (hD.trans (Nat.mul_le_mul_left 4 hq'))
    unfold C
    nlinarith [show 8 ≤ n by omega]
  have hl : 4096*(C*n)^2 < 2^n := by
    have h := (div_lt_div_iff₀ (by positivity) (by positivity)).mp hn'
    have hh : (4096 : ℝ)*((C : ℝ)*n)^2 < 2^n := by linarith
    exact_mod_cast hh
  have hsq := Nat.pow_le_pow_left hi' 2
  constructor
  · nlinarith
  · have hp : 2^n = 2^(n-8)*256 := by
      rw [show (256 : ℕ) = 2^8 by decide, ← pow_add, Nat.sub_add_cancel (by omega : 8 ≤ n)]
    omega

private theorem positiveCoord {a h : ℤ} {k : ℕ} (hk : 260 ≤ k) (ha : a ≠ 0)
    (hh : h.natAbs ≤ 256) (he : 0 < form a h k) : 0 < a := by
  obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : k ≠ 0)
  have hj : 0 < j := by omega
  obtain ⟨i,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hj.ne'
  have hs : 256 * D (i+1) < D (i+2) := by
    exact lt_of_le_of_lt (Nat.mul_le_mul_right _ (by omega : 256 ≤ 4*(i+1)+2))
      (ClassicalDigitObstructions.padeDenominator_step i)
  have ht : 256 * (D (i+1) : ℤ) < D (i+2) := by exact_mod_cast hs
  rw [form, padePrevious_step] at he
  by_contra! hn
  nlinarith [mul_le_mul_of_nonneg_right (show a ≤ -1 by omega) (Int.natCast_nonneg (D (i+2))),
    mul_le_mul_of_nonneg_right (show h ≤ 256 by omega) (Int.natCast_nonneg (D (i+1)))]

private theorem noException {a : ℕ} {h : ℤ} {k n : ℕ} (hk : 3 ≤ k) (hn : 8 ≤ n)
    (he : form a h k = 18 * 10^n) : exceptional a h (k%2) = false := by
  by_contra hne
  have hh := Bool.eq_true_of_not_eq_false hne
  simp only [exceptional, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq] at hh
  rw [form, padePrevious, ite_eq_right (by omega : k ≠ 0)] at he
  rcases hh with ⟨hp,((⟨rfl,rfl⟩|⟨rfl,rfl⟩)|⟨rfl,rfl⟩)|⟨rfl,rfl⟩⟩ <;> push_cast at he
  · exact pade_jacobi_one_seventeen hn hk hp he
  · exact pade_jacobi_seventeen_one hn hk hp he
  · apply pade_jacobi_one_neg_twentyThree hn hk hp
    linarith
  · apply pade_jacobi_twentyThree_neg_one hn hk hp
    linarith

private theorem coordinates {B n q k : ℕ} {a h : ℤ} (hb : B = 9 ∨ B = 17 ∨ B = 257)
    (hn : 8 ≤ n) (hq : 0 < q) (hd : 2^n ∣ q) (h₃ : B = 17 → 3 ∣ q)
    (h₁₀ : B = 257 → q = 9*10^n)
    (hk : 260 ≤ k) (hg : 8*k^2 < 2^(n-8))
    (ha : a ≠ 0) (hh : h ≠ 0) (he : form a h k = 2*q) : (B : ℤ) ≤ |a*h| := by
  by_contra! hx
  have hz : a.natAbs*h.natAbs < B := by
    rw [← Int.natAbs_mul]
    rw [← Int.natCast_natAbs] at hx
    exact_mod_cast hx
  have ha' : a.natAbs ≤ 256 := by
    have := Nat.le_mul_of_pos_right a.natAbs (Int.natAbs_pos.mpr hh)
    omega
  have hh' : h.natAbs ≤ 256 := by
    have := Nat.le_mul_of_pos_left h.natAbs (Int.natAbs_pos.mpr ha)
    omega
  have hp := positiveCoord hk ha hh' (he.symm ▸ (by positivity : (0 : ℤ) < 2*q))
  obtain ⟨a,rfl⟩ := Int.eq_ofNat_of_zero_le hp.le
  have hap : 0 < a := by omega
  have hc := checked hb hap hh hz k
  have hd' : (2 : ℤ)^n ∣ form a h k := by
    rw [he]
    exact dvd_mul_of_dvd_right (by exact_mod_cast hd) _
  have hhand : hand a h (k%2) = false := by
    by_contra hne
    exact hg.not_ge (handBound (by omega) hap hh ha' hh' hd'
      (Bool.eq_true_of_not_eq_false hne))
  have pass {m : ℕ} (hm : 1 < m) (hm' : (m : ℤ) ∣ form a h k) :
      passes a h (k%2) m 0 = true := by
    have hs := hit hm a h k
    rw [show res m (form a h k) = 0 by simp [res, Int.emod_eq_zero_of_dvd hm']] at hs
    exact hs
  have hd₈ : (256 : ℤ) ∣ form a h k := (pow_dvd_pow (2 : ℤ) hn).trans hd'
  have h8 := pass (by decide : 1 < 8) (dvd_trans (by decide) hd₈)
  have h256 := pass (by decide : 1 < 256) hd₈
  unfold row at hc
  rw [hhand, h8, h256] at hc
  rcases hb with rfl|rfl|rfl
  · contradiction
  · have h3 := pass (by decide : 1 < 3) (by
      rw [he]
      exact dvd_mul_of_dvd_right (by exact_mod_cast h₃ rfl) _)
    rw [h3] at hc
    contradiction
  · rw [h₁₀ rfl] at he
    push_cast at he
    rw [← mul_assoc, show (2 : ℤ)*9 = 18 by decide] at he
    obtain ⟨_,y,z,_⟩ := decimalMods hn he
    have h25 := hit (by decide : 1 < 25) a h k
    have h27 := hit (by decide : 1 < 27) a h k
    rw [y] at h25
    rw [z] at h27
    unfold passes at hc
    rw [h25, h27, noException (by omega) hn he,
      reject_sound he _ 1 0 n (by omega)] at hc
    contradiction


private theorem evenFloor {B s b : ℕ} (hb : B = 9 ∨ B = 17 ∨ B = 257)
    (hs : 0 < s) (hb' : 2 ≤ b) (he : 2 ∣ b)
    (h₃ : ∀ᶠ n : ℕ in atTop, B = 17 → 3 ∣ s*b^n)
    (h₁₀ : B = 257 → s = 9 ∧ b = 10) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, (B : ℝ)/2 - ε ≤
      ((s : ℝ)*b^n) * distInt (((s : ℝ)*b^n)*Real.exp 1) := by
  obtain ⟨C,hC⟩ := exists_nat_gt (64*(129 : ℝ)^2/ε)
  let J := max 260 C
  filter_upwards [growth s b hs hb' J, h₃] with n hn h3
  let q := s*b^n
  obtain ⟨hn,hq,hJ,hg⟩ := hn
  have hq' : 0 < q := by unfold q; positivity
  have hd : 2^n ∣ q := dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd he n) _
  rw [show (s : ℝ)*b^n = (q : ℝ) by unfold q; push_cast; rfl]
  obtain ⟨p,hp⟩ := distInt_eq_abs_integer ((q : ℝ)*Real.exp 1)
  rw [hp]
  by_contra! hsmall
  have hB : (B : ℝ) ≤ 257 := by exact_mod_cast (show B ≤ 257 by omega)
  have hs' : (q : ℝ)*|(q : ℝ)*Real.exp 1-p| ≤ 129 := by linarith
  have hJ' : 260 ≤ J := le_max_left _ _
  obtain ⟨j,a,h,hj,ha,hh,_,hl,_,hc,herr⟩ :=
    pade_general_half_integer (U := 129) (by norm_num) hq (by omega : 1 ≤ J) hJ
      (fun i hi => noCoincidence (by omega) hq' hd (fun k h₁ h₂ => (hg k h₁ h₂).1) hs') hs'
  have hD : D (j+1) ≤ 4*q := by
    exact_mod_cast (show (D (j+1) : ℝ) ≤ 4*q by linarith)
  have hz := coordinates hb hn hq' hd h3 (by
    intro hB'
    obtain ⟨rfl,rfl⟩ := h₁₀ hB'
    rfl) (by omega : 260 ≤ j+1) (hg _ (by omega) hD).2 ha hh
      (by rw [form, padePrevious_step]; exact hc.symm)
  have hnear : 64*(129 : ℝ)^2 / ((j : ℝ)+1) < ε := by
    have hc' : (C : ℝ) ≤ j := by exact_mod_cast (le_max_right 260 C).trans hj
    apply (div_lt_iff₀ (by positivity)).mpr
    nlinarith [(div_lt_iff₀ hε).mp hC]
  let y := (q : ℝ) * ((q : ℝ)*Real.exp 1-p)
  let z := (-1 : ℝ)^j * a * h / 2
  have h₁ : (B : ℝ)/2 ≤ |z| := by
    have hprod : (B : ℝ) ≤ |(a : ℝ)*h| := by exact_mod_cast hz
    unfold z
    rw [abs_div, mul_assoc, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul,
      abs_of_pos (by norm_num : (0 : ℝ) < 2)]
    linarith
  have h₂ : |y| < (B : ℝ)/2 - ε := by
    simpa only [y, abs_mul, Nat.abs_cast] using hsmall
  have h₄ := abs_sub_abs_le_abs_sub z y
  rw [abs_sub_comm] at h₄
  have h₅ : |y-z| < ε := herr.trans hnear
  linarith

/-- Uniform fallback for every fixed positive multiple of powers of an even base. -/
theorem euler_even_base_floor_nine_halves {s b : ℕ} (hs : 0 < s)
    (hb : 2 ≤ b) (he : 2 ∣ b) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, (9 : ℝ)/2 - ε ≤
      ((s : ℝ)*b^n) * distInt (((s : ℝ)*b^n)*Real.exp 1) :=
  evenFloor (B := 9) (by decide) hs hb he (.of_forall fun _ h => by contradiction)
    (by intro h; contradiction) hε

/-- Eventual divisibility by three removes the extra small products. -/
theorem euler_even_base_three_floor_seventeen_halves {s b : ℕ} (hs : 0 < s)
    (hb : 2 ≤ b) (he : 2 ∣ b) (h₃ : ∀ᶠ n : ℕ in atTop, 3 ∣ s*b^n)
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, (17 : ℝ)/2 - ε ≤
      ((s : ℝ)*b^n) * distInt (((s : ℝ)*b^n)*Real.exp 1) :=
  evenFloor (B := 17) (by decide) hs hb he (h₃.mono fun _ h _ => h)
    (by intro h; contradiction) hε

/-- The decimal Padé floor, with no coprimality requirement on a nearest numerator. -/
theorem euler_decimal_floor_257_halves {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, (257 : ℝ)/2 - ε ≤
      (9*10^n : ℝ) * distInt ((9*10^n : ℝ)*Real.exp 1) :=
  evenFloor (B := 257) (s := 9) (b := 10) (by decide) (by decide) (by decide)
    (by decide) (.of_forall fun _ h => by contradiction) (by decide) hε


theorem euler_decimal_scaledDist_257_eighteenths {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, (257 : ℝ)/18 - ε ≤ scaledDist 10 (Real.exp 1) n := by
  filter_upwards [euler_decimal_floor_257_halves (show 0 < 9*ε by positivity)] with n hn
  norm_num [scaledDist, mul_comm ((10 : ℝ)^n) 9]
  linarith

theorem euler_decimal_doublingCenter_257 {η : ℝ} (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop,
      Real.log (257 * Real.exp 1 * Real.log 10 / 810) / (2 * Real.log 10) - η ≤
        doublingCenter 10 (Real.exp 1) T := by
  let H := Real.log (257 * Real.exp 1 * Real.log 10 / 810) / (2 * Real.log 10) - η
  let R := sharpCoeff 10 * Real.exp (2 * H * Real.log 10)
  have hr : (257/18 : ℝ) / sharpCoeff 10 = 257 * Real.exp 1 * Real.log 10 / 810 := by
    norm_num [sharpCoeff, div_div_eq_mul_div]
    ring
  have hR : R < 257/18 := by
    have h := sharp_threshold (by decide : 2 ≤ 10) (by norm_num : (0 : ℝ) < 257/18) hη
    rw [hr] at h
    exact h
  have h₀ : 0 < R := mul_pos (sharpCoeff_pos (by decide)) (Real.exp_pos _)
  have hε : 0 < (257/18 - R)/2 := by linarith
  exact floor_to_doubling_eventually (by decide) (by linarith : 0 < 257/18 - (257/18 - R)/2)
    (euler_decimal_scaledDist_257_eighteenths hε) (by change R < _; linarith)

private theorem repeatedWord (x : ℝ) (n L d : ℕ)
    (hd : ∀ i < L, wordAt 10 1 x (n+i) = d) :
    9 * wordAt 10 L x n + d = d * 10 ^ L := by
  induction L with
  | zero =>
    have h := wordAt_lt (by decide : 1 ≤ 10) 0 x n
    norm_num at h
    omega
  | succ L ih =>
    rw [word_append (by decide : 0 < 10), hd L (by omega), pow_succ]
    have h := ih (fun i hi => hd i (by omega))
    calc
      _ = 10 * (9 * wordAt 10 L x n + d) := by ring
      _ = _ := by rw [h]; ring

private theorem repeatedBound (x : ℝ) (n L : ℕ)
    (h : ∀ j : ℕ, n ≤ j → j+1 < n+L → wordAt 10 1 x j = wordAt 10 1 x (j+1)) :
    (10 : ℝ)^L * distInt ((9*10^n : ℝ)*x) ≤ 9 := by
  let d := wordAt 10 1 x n
  have hd : d < 10 := wordAt_lt (by decide : 1 ≤ 10) 1 x n
  have hc (i : ℕ) (hi : i < L) : wordAt 10 1 x (n+i) = d := by
    induction i with
    | zero => simp [d]
    | succ i ih => exact (h (n+i) (by omega) (by omega)).symm.trans (ih (by omega))
  let B := (10 : ℝ)^L
  let t := shift 10 x n
  let W := wordAt 10 L x n
  have hB : 0 < B := by unfold B; positivity
  have ht : 0 ≤ t ∧ t < 1 := shift_bounds 10 x n
  have hW : (W : ℝ) ≤ B*t ∧ B*t < (W : ℝ)+1 :=
    (Nat.floor_eq_iff (mul_nonneg hB.le ht.1)).mp rfl
  have he : (9 : ℝ)*W+d = d*B := by
    unfold W B
    exact_mod_cast repeatedWord x n L d hc
  have h₁ : (d : ℝ) ≤ 9 := by exact_mod_cast (show d ≤ 9 by omega)
  have h₂ : |B*(9*t-d)| ≤ 9 := by
    rw [abs_le]
    constructor <;> nlinarith only [hW.1,hW.2,he,h₁,Nat.cast_nonneg (α := ℝ) d]
  let z : ℤ := 9 * ⌊(10 : ℝ)^n*x⌋ + d
  have hz : (9*10^n : ℝ)*x - z = 9*t-d := by
    rw [show t = (10 : ℝ)^n*x - (⌊(10 : ℝ)^n*x⌋ : ℝ) by rfl]
    unfold z
    push_cast
    ring
  have hδ := distInt_le_integer ((9*10^n : ℝ)*x) z
  rw [hz] at hδ
  rw [abs_mul, abs_of_pos hB] at h₂
  exact (mul_le_mul_of_nonneg_left hδ hB.le).trans h₂

/-- The shorter certificate already excludes a constant word of length n+1. -/
theorem euler_decimal_long_window_has_transition :
    ∀ᶠ n : ℕ in atTop, ∃ j : ℕ, n ≤ j ∧ j+1 < 2*n+1 ∧
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j+1) := by
  have hd : ∀ᶠ n : ℕ in atTop, 3 ∣ 9*10^n :=
    .of_forall fun _ => dvd_mul_of_dvd_left (by decide) _
  filter_upwards [euler_even_base_three_floor_seventeen_halves (by decide : 0 < 9)
    (by decide : 2 ≤ 10) (by decide) hd (by norm_num : (0 : ℝ) < 1/4)] with n hn
  by_contra! h
  have ht := repeatedBound (Real.exp 1) n (n+1) (fun j hj hj' => h j hj (by omega))
  rw [pow_succ] at ht
  norm_num at hn
  linarith

/-- Positions n+1 through 2n in the decimal expansion eventually contain a change. -/
theorem euler_decimal_window_has_transition :
    ∀ᶠ n : ℕ in atTop, ∃ j : ℕ, n ≤ j ∧ j+1 < 2*n ∧
      wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j+1) := by
  filter_upwards [euler_decimal_floor_257_halves (by norm_num : (0 : ℝ) < 1)] with n hn
  by_contra! h
  have ht := repeatedBound (Real.exp 1) n n (fun j hj hj' => h j hj (by omega))
  linarith

end NormalityChecker.Phase64DecimalEuler

