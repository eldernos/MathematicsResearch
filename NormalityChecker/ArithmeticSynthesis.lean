module

public import NormalityChecker.JointArithmeticFrontiers
public import Mathlib.Analysis.Complex.ExponentialBounds

/-! # Arithmetic synthesis

Exact denominator, oriented residue, ray-cell and carry calculations for Phase 41.
-/

@[expose] public section

open Finset

namespace NormalityChecker.ArithmeticSynthesis

open HankelLogTwo JointArithmeticFrontiers

section Partitions

private theorem add_den_depth_le (x y : ℚ) (p : ℕ) :
    (x + y).den.factorization p ≤ max (x.den.factorization p) (y.den.factorization p) := by
  have h := (Nat.factorization_le_iff_dvd (x + y).den_nz
    (Nat.lcm_ne_zero x.den_nz y.den_nz)).mpr (Rat.add_den_dvd_lcm x y) p
  simpa only [Nat.factorization_lcm x.den_nz y.den_nz, Finsupp.sup_apply] using h

private theorem sum_den_depth_le {ι : Type*} (S : Finset ι) (x : ι → ℚ) (p E : ℕ)
    (h : ∀ i ∈ S, (x i).den.factorization p ≤ E) :
    (∑ i ∈ S, x i).den.factorization p ≤ E := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i S hi ih =>
    rw [sum_insert hi]
    exact (add_den_depth_le _ _ _).trans
      (max_le (h i (mem_insert_self _ _)) (ih fun j hj => h j (mem_insert_of_mem hj)))

/-- Adding a rational integral at p preserves the reduced denominator depth at p. -/
theorem denominator_depth_add_integral {p : ℕ} (x y : ℚ)
    (hy : y.den.factorization p = 0) :
    (x + y).den.factorization p = x.den.factorization p := by
  apply le_antisymm
  · simpa [hy] using add_den_depth_le x y p
  · simpa [hy] using add_den_depth_le (x + y) (-y) p

/-- Subtracting any finite collection of completed dyadic groups preserves the
whole odd part of the reduced prefix denominator. -/
theorem unfinished_odd_denominator {ι : Type*} (total : ℚ) (S : Finset ι) (group : ι → ℚ)
    (h : ∀ i ∈ S, ∃ e : ℕ, (group i).den = 2 ^ e) :
    ordCompl[2] (total - ∑ i ∈ S, group i).den = ordCompl[2] total.den := by
  apply Nat.eq_of_factorization_eq (Nat.ordCompl_pos _ (Rat.den_nz _)).ne'
    (Nat.ordCompl_pos _ total.den_nz).ne'
  intro p
  simp only [Nat.factorization_ordCompl]
  by_cases hp : p = 2
  · simp [hp]
  · simp only [Finsupp.erase_ne hp]
    have hz : (∑ i ∈ S, group i).den.factorization p = 0 := by
      apply Nat.eq_zero_of_le_zero
      apply sum_den_depth_le
      intro i hi
      obtain ⟨e, he⟩ := h i hi
      simp [he, Nat.prime_two.factorization_pow, Finsupp.single_eq_of_ne hp]
    simpa [sub_eq_add_neg] using denominator_depth_add_integral total (-∑ i ∈ S, group i)
      (by simpa using hz)

/-- Regrouping completed dyadic sums on either side leaves the same odd denominator. -/
theorem regrouping_conserves_odd_denominator {ι κ : Type*} (total : ℚ)
    (S : Finset ι) (T : Finset κ) (f : ι → ℚ) (g : κ → ℚ)
    (hf : ∀ i ∈ S, ∃ e : ℕ, (f i).den = 2 ^ e)
    (hg : ∀ i ∈ T, ∃ e : ℕ, (g i).den = 2 ^ e) :
    ordCompl[2] (total - ∑ i ∈ S, f i).den =
      ordCompl[2] (total - ∑ i ∈ T, g i).den := by
  rw [unfinished_odd_denominator total S f hf, unfinished_odd_denominator total T g hg]

/-- At an odd prime the scaled Taylor atom at pᵉm has the same residue as the
unscaled atom at its prime-free index. Both rationals are integral at p. -/
theorem dyadic_fermat_self_similarity {p e m : ℕ} [Fact p.Prime]
    (hp2 : p ≠ 2) (hm : ¬ p ∣ m) :
    (p : ℚ) ^ e * dyadicLogTerm (p ^ e * m) ∈ pIntegral p ∧
      dyadicLogTerm m ∈ pIntegral p ∧
      (((p : ℚ) ^ e * dyadicLogTerm (p ^ e * m) : ℚ) : ZMod p) =
        (dyadicLogTerm m : ZMod p) := by
  have hp := Fact.out (p := p.Prime)
  have h2 : ¬ p ∣ 2 := fun h => hp2 ((Nat.dvd_prime Nat.prime_two).mp h |>.resolve_left hp.ne_one)
  have hden (n : ℕ) : ¬ p ∣ m * 2 ^ n :=
    fun hd => (hp.dvd_mul.mp hd).elim hm (fun hn => h2 (hp.dvd_of_dvd_pow hn))
  have heq : (p : ℚ) ^ e * dyadicLogTerm (p ^ e * m) =
      (((m * 2 ^ (p ^ e * m) : ℕ) : ℚ))⁻¹ := by
    simp only [dyadicLogTerm, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat]
    have hpq : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne_zero
    field_simp
  rw [heq]
  refine ⟨inv_natCast_mem (hden _), inv_natCast_mem (hden _), ?_⟩
  have hcast (n : ℕ) : (((((m * 2 ^ n : ℕ) : ℚ))⁻¹ : ℚ) : ZMod p) =
      ((m : ZMod p) * 2 ^ n)⁻¹ := by
    have hi := inv_natCast_mem (hden n)
    have hd : ((m * 2 ^ n : ℕ) : ℚ) ≠ 0 := by
      exact_mod_cast (show m * 2 ^ n ≠ 0 from fun h => hden n (h ▸ dvd_zero p))
    have hcast := cast_mul_mem (HankelLogTwo.natCast_mem (p := p) (m * 2 ^ n)) hi
    rw [mul_inv_cancel₀ hd, Rat.cast_one, Rat.cast_natCast, Nat.cast_mul, Nat.cast_pow,
      Nat.cast_ofNat] at hcast
    exact eq_inv_of_mul_eq_one_right hcast.symm
  rw [show dyadicLogTerm m = (((m * 2 ^ m : ℕ) : ℚ))⁻¹ from rfl, hcast, hcast, pow_mul,
    ZMod.pow_card_pow]

private theorem log_term_den {n : ℕ} (hn : n ≠ 0) :
    (dyadicLogTerm n).den = n * 2 ^ n := by
  rw [dyadicLogTerm, Rat.inv_natCast_den, ite_eq_right (mul_ne_zero hn (by positivity))]

private theorem log_term_depth {n : ℕ} (hn : n ≠ 0) :
    (n * 2 ^ n).factorization 2 = n + n.factorization 2 := by
  rw [Nat.factorization_mul hn (pow_ne_zero _ (by decide : (2 : ℕ) ≠ 0)),
    Finsupp.add_apply, Nat.factorization_pow_self Nat.prime_two, add_comm]

/-- The last reduced binary position of a dyadic group is at most its maximal
native depth n + v₂(n). The same bound on 2-depth holds for arbitrary groups. -/
theorem group_binary_depth_le (S : Finset ℕ) (hS : ∀ n ∈ S, n ≠ 0) :
    (∑ n ∈ S, dyadicLogTerm n).den.factorization 2 ≤ S.sup (fun n => n + n.factorization 2) := by
  apply sum_den_depth_le
  intro n hn
  rw [log_term_den (hS n hn), log_term_depth (hS n hn)]
  exact le_sup (f := fun n : ℕ => n + n.factorization 2) hn

/-- A unique deepest atom forces exactly that 2-depth, whether or not the sum
has any odd denominator factors. -/
theorem group_binary_depth_eq_of_unique (S : Finset ℕ) {t : ℕ} (ht : t ∈ S)
    (hS : ∀ n ∈ S, n ≠ 0)
    (hmax : ∀ n ∈ S, n ≠ t → n + n.factorization 2 < t + t.factorization 2) :
    (∑ n ∈ S, dyadicLogTerm n).den.factorization 2 =
      t + t.factorization 2 := by
  classical
  let x := dyadicLogTerm t
  let y := ∑ n ∈ S.erase t, dyadicLogTerm n
  let E := t + t.factorization 2
  have hE : 0 < E := by
    dsimp [E]
    have := hS t ht
    omega
  have hx : x.den.factorization 2 = E := by
    change (dyadicLogTerm t).den.factorization 2 = _
    rw [log_term_den (hS t ht), log_term_depth (hS t ht)]
  have hy : y.den.factorization 2 < E := by
    apply lt_of_le_of_lt (sum_den_depth_le _ _ _ (E - 1) ?_) (by omega)
    intro n hn
    obtain ⟨hnt, hnS⟩ := mem_erase.mp hn
    rw [log_term_den (hS n hnS), log_term_depth (hS n hnS)]
    have := hmax n hnS hnt
    omega
  rw [← sum_erase_add _ _ ht]
  change (y + x).den.factorization 2 = E
  apply le_antisymm
  · simpa [hx, max_eq_right hy.le] using add_den_depth_le y x 2
  · have h := add_den_depth_le (y + x) (-y) 2
    have h' : E ≤ max ((y + x).den.factorization 2) (y.den.factorization 2) := by
      simpa [show y + x + -y = x by ring, hx] using h
    omega

end Partitions

section Factorials

def factorialDen (b n : ℕ) : ℕ := n.factorial * b ^ n

private def factorialCofactor (b n t : ℕ) : ℕ := ∏ j ∈ Ioc n t, b * j

private theorem factorial_cofactor_mul (b : ℕ) {n t : ℕ} (h : n ≤ t) :
    factorialDen b n * factorialCofactor b n t = factorialDen b t := by
  induction t, h using Nat.le_induction with
  | base => simp [factorialCofactor]
  | succ t ht ih =>
    rw [factorialCofactor, prod_Ioc_succ_top ht, ← mul_assoc,
      show (∏ j ∈ Ioc n t, b * j) = factorialCofactor b n t from rfl, ih]
    simp only [factorialDen, Nat.factorial_succ, pow_succ]
    ac_rfl

private theorem factorial_clear_residue {p b t : ℕ} [Fact p.Prime] (hb : b ≠ 0)
    (S : Finset ℕ) (hS : ∀ n ∈ S, n ≤ t) (hdiv : p ∣ factorialDen b t)
    (h : (∑ n ∈ S, ((factorialDen b n : ℕ) : ℚ)⁻¹) ∈ pIntegral p) :
    ∑ n ∈ S, (factorialCofactor b n t : ZMod p) = 0 := by
  have hid : (factorialDen b t : ℚ) * (∑ n ∈ S, ((factorialDen b n : ℕ) : ℚ)⁻¹) =
      ((∑ n ∈ S, factorialCofactor b n t : ℕ) : ℚ) := by
    rw [mul_sum, Nat.cast_sum]
    apply sum_congr rfl
    intro n hn
    have hnz : (factorialDen b n : ℚ) ≠ 0 := by
      exact_mod_cast (mul_ne_zero (Nat.factorial_ne_zero n) (pow_ne_zero n hb))
    rw [← factorial_cofactor_mul b (hS n hn), Nat.cast_mul]
    field_simp
  have hm := cast_mul_mem (HankelLogTwo.natCast_mem (p := p) (factorialDen b t)) h
  rwa [hid, Rat.cast_natCast, Rat.cast_natCast, Nat.cast_sum,
    (ZMod.natCast_eq_zero_iff _ _).mpr hdiv, zero_mul] at hm

private theorem factorial_cofactor_vanishes {p b n j t : ℕ}
    (hn : n < j) (hj : j ≤ t) (hp : p ∣ j) :
    (factorialCofactor b n t : ZMod p) = 0 := by
  apply (ZMod.natCast_eq_zero_iff _ _).mpr
  exact (hp.trans (dvd_mul_left j b)).trans (dvd_prod_of_mem _ (mem_Ioc.mpr ⟨hn, hj⟩))

/-- If a radix-integral factorial group has top t, a prime outside the radix
cannot divide any integer between the penultimate selected index and t. -/
theorem factorial_top_gap_prime_support {p b t j : ℕ} [Fact p.Prime] (hb : b ≠ 0)
    (S : Finset ℕ) (ht : t ∈ S) (hS : ∀ n ∈ S, n ≤ t) (hj0 : 0 < j) (hj : j ≤ t)
    (hgap : ∀ n ∈ S, n ≠ t → n < j) (hp : p ∣ j)
    (hgroup : (∑ n ∈ S, ((factorialDen b n : ℕ) : ℚ)⁻¹) ∈ pIntegral p) : False := by
  have hdiv : p ∣ factorialDen b t :=
    (hp.trans (Nat.dvd_factorial hj0 hj)).trans (dvd_mul_right _ _)
  have h := factorial_clear_residue hb S hS hdiv hgroup
  rw [sum_eq_single t (fun n hn hnt => factorial_cofactor_vanishes (hgap n hn hnt) hj hp)
    (fun hnt => False.elim (hnt ht)), show factorialCofactor b t t = 1 by simp [factorialCofactor],
    Nat.cast_one] at h
  exact one_ne_zero h

/-- A prime dividing the penultimate native index can survive in the top two
cofactors only through 1+b. If the penultimate index is absent there is no
cancellation at all. -/
theorem factorial_penultimate_prime_support {p b t : ℕ} [Fact p.Prime]
    (hb : b ≠ 0) (ht0 : 0 < t) (S : Finset ℕ) (ht : t + 1 ∈ S)
    (hS : ∀ n ∈ S, n ≤ t + 1) (hp : p ∣ t)
    (hgroup : (∑ n ∈ S, ((factorialDen b n : ℕ) : ℚ)⁻¹) ∈ pIntegral p) :
    t ∈ S ∧ p ∣ b + 1 := by
  have hdiv : p ∣ factorialDen b (t + 1) :=
    (hp.trans (Nat.dvd_factorial ht0 (Nat.le_succ t))).trans (dvd_mul_right _ _)
  have h := factorial_clear_residue hb S hS hdiv hgroup
  have htop : factorialCofactor b (t + 1) (t + 1) = 1 := by simp [factorialCofactor]
  rw [← sum_erase_add _ _ ht, htop, Nat.cast_one] at h
  have hcut (n : ℕ) (hn : n ∈ S.erase (t + 1)) (hnt : n ≠ t) :
      (factorialCofactor b n (t + 1) : ZMod p) = 0 := by
    have hle := hS n (mem_of_mem_erase hn)
    have hne := (mem_erase.mp hn).1
    exact factorial_cofactor_vanishes (by omega) (Nat.le_succ t) hp
  by_cases hmem : t ∈ S
  · refine ⟨hmem, (ZMod.natCast_eq_zero_iff _ _).mp ?_⟩
    rw [sum_eq_single t hcut (fun hn => False.elim (hn (mem_erase.mpr ⟨by omega, hmem⟩)))] at h
    have hcoef : factorialCofactor b t (t + 1) = b * (t + 1) := by
      simp [factorialCofactor]
    rw [hcoef, Nat.cast_mul, Nat.cast_add, (ZMod.natCast_eq_zero_iff _ _).mpr hp] at h
    simpa only [Nat.cast_add, Nat.cast_one, zero_add, mul_one] using h
  · rw [sum_eq_zero fun n hn => hcut n hn (fun he => hmem (he ▸ mem_of_mem_erase hn)),
      zero_add] at h
    exact (one_ne_zero h).elim

/-- For a b-integral group whose top index is t+1≥2, all prime factors of
the consecutive integers t and t+1 divide b(b+1). -/
theorem factorial_consecutive_prime_support {b t : ℕ} (hb : b ≠ 0) (ht0 : 0 < t)
    (S : Finset ℕ) (ht : t + 1 ∈ S) (hS : ∀ n ∈ S, n ≤ t + 1)
    (hgroup : ∃ e : ℕ, (∑ n ∈ S, ((factorialDen b n : ℕ) : ℚ)⁻¹).den ∣ b ^ e) :
    ∀ p : ℕ, p.Prime → (p ∣ t → p ∣ b * (b + 1)) ∧ (p ∣ t + 1 → p ∣ b) := by
  intro p hp
  by_cases hpb : p ∣ b
  · exact ⟨fun _ => hpb.trans (dvd_mul_right _ _), fun _ => hpb⟩
  let : Fact p.Prime := ⟨hp⟩
  obtain ⟨e, he⟩ := hgroup
  have hi : (∑ n ∈ S, ((factorialDen b n : ℕ) : ℚ)⁻¹) ∈ pIntegral p :=
    fun h => hpb (hp.dvd_of_dvd_pow (h.trans he))
  refine ⟨fun h => (factorial_penultimate_prime_support hb ht0 S ht hS h hi).2.trans
    (dvd_mul_left _ _), fun h => ?_⟩
  exact (factorial_top_gap_prime_support hb S ht hS (Nat.succ_pos t) le_rfl
    (fun n hn hnt => lt_of_le_of_ne (hS n hn) hnt) h hi).elim

end Factorials

section ResidueAutomata

/-- Each length-k word of positive weight requires a distinct emitting state.
The site type can record a side of approach in addition to a residue. -/
theorem word_count_le_states {σ : Type*} [Fintype σ] {m : ℕ}
    (emit : σ → Fin m) (weight : σ → ℚ)
    (h : ∀ w, 0 < ∑ s, if emit s = w then weight s else 0) :
    m ≤ Fintype.card σ := by
  classical
  have hs : Function.Surjective emit := by
    intro w
    by_contra! hw
    simpa [hw] using h w
  simpa using Fintype.card_le_of_surjective emit hs

/-- An unoriented d-state graph, including a pure residue cycle, needs d states
to emit d different positive-mass words. -/
theorem pure_residue_word_ceiling {b k d : ℕ}
    (emit : Fin d → Fin (b ^ k)) (weight : Fin d → ℚ)
    (h : ∀ w, 0 < ∑ s, if emit s = w then weight s else 0) : b ^ k ≤ d := by
  simpa using word_count_le_states emit weight h

/-- The oriented grid has d+1 sites, because residue zero can approach
either endpoint. Exact uniformity therefore forces b^k ≤ d+1. -/
theorem oriented_residue_word_ceiling {b k d : ℕ} (hb : 0 < b)
    (emit : Fin (d + 1) → Fin (b ^ k)) (weight : Fin (d + 1) → ℚ)
    (h : ∀ w, (∑ s, if emit s = w then weight s else 0) = (1 : ℚ) / b ^ k) :
    b ^ k ≤ d + 1 := by
  simpa using word_count_le_states emit weight (fun w => by rw [h]; positivity)

/-- Read the word bin at an oriented grid site, assigning the endpoint 1 to
the last word. -/
def gridWord (m d i : ℕ) : ℕ := min (m - 1) (m * i / d)

/-- For d=m-1, the oriented sites occupy every word bin exactly once. -/
private theorem sharp_grid_word {m : ℕ} (hm : 2 ≤ m) (i : Fin m) :
    gridWord m (m - 1) i = i := by
  let j := i.val
  change gridWord m (m - 1) j = j
  by_cases hi : i.val = m - 1
  · have hq : m ≤ m * i.val / (m - 1) := by
      apply (Nat.le_div_iff_mul_le (by omega)).mpr
      simp [hi]
    change min (m - 1) (m * i.val / (m - 1)) = i.val
    exact (min_eq_left (by omega)).trans hi.symm
  · have hil : i.val < m - 1 := by have := i.isLt; omega
    have hsplit : m * j = j + (m - 1) * j := by
      calc
        m * j = ((m - 1) + 1) * j := congrArg (· * j) (by omega)
        _ = _ := by ring
    rw [gridWord, hsplit, Nat.add_mul_div_left j j (by omega : 0 < m - 1), Nat.div_eq_of_lt hil,
      zero_add, min_eq_right hil.le]

/-- The sharp grid d=b^k-1 realizes order k with equal site weights. -/
theorem sharp_oriented_word_uniformity {b k : ℕ} (hm : 2 ≤ b ^ k)
    (w : Fin (b ^ k)) :
    (∑ i : Fin (b ^ k), if gridWord (b ^ k) (b ^ k - 1) i = w.val
      then (1 : ℚ) / b ^ k else 0) = 1 / b ^ k := by
  classical
  simp [sharp_grid_word hm, Fin.val_inj]

/-- The normalized heads begin with −d and then d unit increments. The
last head returns to residue zero and its negative orientation gives site d. -/
theorem sharp_head_cycle (d : ℕ) (j : Fin (d + 1)) :
    let head := ((-(d : ℤ) + j.val) % d).toNat
    head = j.val % d ∧ (if j.val = d then d else head) = j.val := by
  have h : ((-(d : ℤ) + j.val) % d).toNat = j.val % d := by
    rw [Int.add_emod, show (-(d : ℤ)) % (d : ℤ) = 0 by simp, zero_add, Int.emod_emod]
    simpa only [Int.toNat_natCast] using Int.toNat_emod (x := (j.val : ℤ)) (y := (d : ℤ))
      (Int.natCast_nonneg _) (Int.natCast_nonneg _)
  refine ⟨h, ?_⟩
  rw [h]
  split_ifs with hj
  · exact hj.symm
  · exact Nat.mod_eq_of_lt (by have := j.isLt; omega)

def orientedSite (d head : ℕ) (negative : Bool) : ℕ :=
  if head = 0 && negative then d else head

def binWeights {n : ℕ} (m d : ℕ) (site weight : Fin n → ℕ) (word : ℕ) : ℕ :=
  ∑ i, if gridWord m d (site i) = word then weight i else 0

def thetaSite (i : Fin 4) : ℕ := 2 ^ i.val % 5

/-- The two alternating square heads give the same doubling orbit at d=5. -/
theorem theta_five_residues :
    (List.ofFn thetaSite) = [1, 2, 4, 3] ∧
      List.ofFn (fun i : Fin 4 => (4 * 2 ^ i.val) % 5) = [4, 3, 1, 2] := by
  decide

/-- Each binary pair occurs once per four clock states of the theta orbit. -/
theorem theta_five_pairs (w : Fin 4) :
    binWeights 4 5 thetaSite (fun _ => 1) w = 1 := by
  revert w
  decide

/-- The exact triple counts omit 000, 010, 101 and 111. -/
theorem theta_five_triples (w : Fin 8) :
    binWeights 8 5 thetaSite (fun _ => 1) w =
      (![0, 1, 0, 1, 1, 0, 1, 0] : Fin 8 → ℕ) w := by
  revert w
  decide

def thetaIntervalScore (a z : Fin 6) : ℕ :=
  let closed := ∑ i : Fin 4, if a.val ≤ thetaSite i ∧ thetaSite i ≤ z.val then 1 else 0
  let opened := ∑ i : Fin 4, if a.val < thetaSite i ∧ thetaSite i < z.val then 1 else 0
  max (5 * closed - 4 * (z.val - a.val)) (4 * (z.val - a.val) - 5 * opened)

/-- The oriented-grid interval discrepancy is 8/20 = 2/5, attained by the
closed interval spanning the four sites. -/
theorem theta_five_interval_discrepancy :
    (∀ a z : Fin 6, a ≤ z → thetaIntervalScore a z ≤ 8) ∧
      thetaIntervalScore 0 5 = 0 ∧ thetaIntervalScore 1 4 = 8 := by
  decide

def eulerExponent (r : ℕ) : ℕ :=
  let n := r / 2 + 1
  n * (3 * n - 1) / 2 + if r % 2 = 0 then 0 else n

def eulerHead (r : ℕ) : ℕ :=
  (List.range (r + 1)).foldl (fun h s =>
    (h + (if (s / 2 + 1) % 2 = 0 then 1 else 16) * (eulerExponent s % 17) ^ 10) % 17) 0

def eulerSite (clock r : ℕ) : ℕ :=
  orientedSite 17 (eulerHead r * clock % 17) (r % 4 = 1 || r % 4 = 2)

def eulerWeight (r : ℕ) : ℕ := r % 2 + 1

def eulerBins (m radix clocks w : ℕ) : ℕ :=
  ((List.range clocks).map fun u => ((List.range 68).map fun r =>
    if gridWord m 17 (eulerSite (radix ^ u) r) = w then eulerWeight r else 0).sum).sum

set_option maxRecDepth 4096 in
set_option maxHeartbeats 400000 in
/-- The head cycle closes after 34 pentagonal indices (68 exponents).
The two zero orientations each carry weight five out of 102. -/
theorem euler_seventeen_head_weights :
    eulerHead 67 = 0 ∧
      List.ofFn (fun v : Fin 18 => ((List.range 68).map fun r =>
        if eulerSite 1 r = v.val then eulerWeight r else 0).sum) =
      [5, 10, 6, 14, 2, 4, 4, 6, 0, 0, 6, 4, 4, 2, 14, 6, 10, 5] := by
  decide

set_option maxRecDepth 4096 in
set_option maxHeartbeats 400000 in
/-- Eight overlapping binary clocks give 204 hits in each pair bin out of 816. -/
theorem euler_seventeen_pairs : ∀ w : Fin 4, eulerBins 4 2 8 w = 204 := by
  decide

set_option maxRecDepth 4096 in
set_option maxHeartbeats 400000 in
/-- The exact overlapping triple frequencies have denominator 204. -/
theorem euler_seventeen_triples : ∀ w : Fin 8,
    eulerBins 8 2 8 w = 4 * (![28, 23, 28, 23, 23, 28, 23, 28] : Fin 8 → ℕ) w := by
  decide

set_option maxRecDepth 4096 in
set_option maxHeartbeats 400000 in
/-- Four aligned base-four clocks give masses (29,22,22,29)/102. -/
theorem euler_seventeen_aligned_quaternary : ∀ w : Fin 4,
    eulerBins 4 4 4 w = 4 * (![29, 22, 22, 29] : Fin 4 → ℕ) w := by
  decide

/-- All permitted derivative orders and exponent stretches give the same
head increments at modulus 17, including at nonunit exponents. -/
theorem euler_seventeen_parameters {j k : ℕ} (hj : j % 16 = 10) (hk : k % 8 = 0)
    (t : ZMod 17) : (2 : ZMod 17) ^ k = 1 ∧ t ^ j = t ^ 10 := by
  have he₁ : k = 8 * (k / 8) := by omega
  have he₂ : j = 10 + 16 * (j / 16) := by omega
  refine ⟨?_, ?_⟩
  · conv_lhs => rw [he₁, pow_mul, show (2 : ZMod 17) ^ 8 = 1 by decide, one_pow]
  · by_cases ht : t = 0
    · simp [ht, zero_pow (by omega : j ≠ 0)]
    · let : Fact (Nat.Prime 17) := ⟨by decide⟩
      have h : t ^ 16 = 1 := ZMod.pow_card_sub_one_eq_one ht
      conv_lhs => rw [he₂, pow_add, pow_mul, h, one_pow, mul_one]

def modThreeClock (u : Fin 2) (i : Fin 4) : Fin 4 :=
  if u = 0 then i else (![0, 2, 1, 3] : Fin 4 → Fin 4) i

def triangularHead (r : ℕ) : ℕ :=
  (List.range (r + 1)).foldl (fun h s =>
    (h + (if s % 2 = 0 then 1 else 2) * 2 ^ (s * (s + 1) / 2 % 2)) % 3) 0

def pentagonalHead (r : ℕ) : ℕ :=
  (List.range (r + 1)).foldl (fun h s =>
    let n := s / 2
    let t := if s % 2 = 0 then n * (3 * n + 1) / 2 else (n + 1) * (3 * n + 2) / 2
    (h + (if s % 2 = 0 then 1 else 2) * 2 ^ (t % 2)) % 3) 0

def triangularWeights (v : Fin 4) : ℕ :=
  ((List.range 12).map fun r => if orientedSite 3 (triangularHead r) (r % 2 = 0) = v
    then 1 else 0).sum

def pentagonalWeights (v : Fin 4) : ℕ :=
  ((List.range 24).map fun r => if orientedSite 3 (pentagonalHead r) (r % 2 = 0) = v
    then 2 - r % 2 else 0).sum

/-- The triangular and Rogers–Fine recurrences close after twelve rows.
Dividing the raw counts by three gives the two clock-zero weight vectors. -/
theorem triangular_pentagonal_heads :
    triangularHead 11 = 0 ∧ pentagonalHead 23 = 0 ∧
    (∀ i : Fin 4, triangularWeights i = 3 * (![1, 2, 1, 0] : Fin 4 → ℕ) i) ∧
    (∀ i : Fin 4, pentagonalWeights i = 3 * (![1, 5, 2, 4] : Fin 4 → ℕ) i) := by
  decide

def jointGridWeight (i j : Fin 4) : ℕ :=
  ∑ u : Fin 2, (triangularWeights (modThreeClock u i) / 3) *
    (pentagonalWeights (modThreeClock u j) / 3)

/-- The clock-conditioned outer products give the binary joint masses
(2,3,1,2)/8 with common grid weight 96. -/
theorem triangular_pentagonal_joint_pairs : ∀ x y : Fin 2,
    (∑ i : Fin 4, ∑ j : Fin 4,
      if gridWord 2 3 i = x.val ∧ gridWord 2 3 j = y.val then jointGridWeight i j else 0) =
      12 * (![(2 : ℕ), 3, 1, 2] : Fin 4 → ℕ)
        ⟨2 * x.val + y.val, by have := x.isLt; have := y.isLt; omega⟩ := by
  decide

def jointRectangleScore (a z c e : Fin 4) : ℕ :=
  let closed := ∑ i : Fin 4, ∑ j : Fin 4,
    if a ≤ i ∧ i ≤ z ∧ c ≤ j ∧ j ≤ e then jointGridWeight i j else 0
  let opened := ∑ i : Fin 4, ∑ j : Fin 4,
    if a < i ∧ i < z ∧ c < j ∧ j < e then jointGridWeight i j else 0
  let area := (z.val - a.val) * (e.val - c.val)
  max (9 * closed - 96 * area) (96 * area - 9 * opened)

/-- The limiting rectangle formula on the oriented grid gives 486/864 =
9/16, attained by the deficit at the open unit square. -/
theorem triangular_pentagonal_rectangle_discrepancy :
    (∀ a z c e : Fin 4, a ≤ z → c ≤ e → jointRectangleScore a z c e ≤ 486) ∧
      jointRectangleScore 0 3 0 3 = 486 := by
  decide

end ResidueAutomata

section RayCells

/-- The last native index among m and 3m, on shells where 9m has not arrived. -/
def cellIndex (m u : ℕ) : ℕ := if 3 * m ≤ u then 3 * m else m

/-- The binary ternary-ray pole at the indicated cell, before the common
nonzero factor from the geometric sum. -/
def cellPole (m u : ℕ) : ℚ := (-1 : ℚ) ^ m / cellIndex m u

/-- The primitive integer lattice generator in cell 2 is (1,2). -/
theorem pair_annihilator_cell_two (a b : ℤ) :
    a * cellPole 1 2 + b * cellPole 2 2 = 0 ↔
      ∃ k : ℤ, (a, b) = (k, 2 * k) := by
  norm_num [cellPole, cellIndex]
  constructor
  · intro h
    have hb : (b : ℚ) = 2 * a := by linarith
    exact_mod_cast hb
  · intro h
    have hb : (b : ℚ) = 2 * a := by exact_mod_cast h
    linarith

/-- The primitive integer lattice generator in each of cells 3, 4 and 5 is (3,2). -/
theorem pair_annihilator_cells_three_to_five (a b : ℤ) {u : ℕ} (hu : 3 ≤ u) (hu' : u < 6) :
    a * cellPole 1 u + b * cellPole 2 u = 0 ↔
      ∃ k : ℤ, (a, b) = (3 * k, 2 * k) := by
  have hc₁ : cellIndex 1 u = 3 := ite_eq_left (by omega)
  have hc₂ : cellIndex 2 u = 2 := ite_eq_right (by omega)
  norm_num [cellPole, hc₁, hc₂]
  constructor
  · intro h
    have hr : (2 : ℚ) * a = 3 * b := by linarith
    have hi : (2 : ℤ) * a = 3 * b := by exact_mod_cast hr
    exact ⟨b / 2, by omega, by omega⟩
  · rintro ⟨k, rfl, rfl⟩
    push_cast
    ring

/-- The triple has successive pole values 2/35, 1/42 and 0 across its shell. -/
theorem triple_cell_poles {u : ℕ} (hu : u < 105) :
    cellPole 20 u + cellPole 28 u + cellPole 35 u =
      if u < 60 then 2 / 35 else if u < 84 then 1 / 42 else 0 := by
  by_cases h₁ : u < 60
  · norm_num [cellPole, cellIndex, h₁, show ¬ 84 ≤ u by omega, show ¬ 105 ≤ u by omega,
      show ¬ 60 ≤ u by omega]
  · by_cases h₂ : u < 84
    · norm_num [cellPole, cellIndex, h₁, h₂, show ¬ 84 ≤ u by omega,
        show ¬ 105 ≤ u by omega, show 60 ≤ u by omega]
    · norm_num [cellPole, cellIndex, h₁, h₂, show 84 ≤ u by omega,
        show ¬ 105 ≤ u by omega, show 60 ≤ u by omega]

/-- j-th unweighted atom of the m-ray, so T₁ uses m=1 and 2T₂ uses m=2. -/
def ternaryRayAtom (m j : ℕ) : ℚ :=
  1 / ((3 : ℚ) ^ j * (2 : ℚ) ^ (m * 3 ^ j))

def ternaryRayPrefix (m k : ℕ) : ℚ :=
  ∑ j ∈ range (k + 1), ternaryRayAtom m j

/-- Scaling after a native ray index clears precisely its explicit power
of two and leaves its power-of-three factor. -/
private theorem ternary_ray_atom_scale {m j n : ℕ} (h : m * 3 ^ j ≤ n) :
    (2 : ℚ) ^ n * ternaryRayAtom m j =
      (2 : ℚ) ^ (n - m * 3 ^ j) / (3 : ℚ) ^ j := by
  conv_lhs =>
    arg 1
    rw [← Nat.sub_add_cancel h, pow_add]
  unfold ternaryRayAtom
  field_simp

/-- The two same-row atoms form an integer at the cell-2 entrance scale. -/
theorem cell_two_integral_packet (j : ℕ) :
    ∃ z : ℤ, (2 : ℚ) ^ (2 * 3 ^ j) * (ternaryRayAtom 1 j + ternaryRayAtom 2 j) = z := by
  rw [mul_add, ternary_ray_atom_scale (by omega : 1 * 3 ^ j ≤ 2 * 3 ^ j),
    ternary_ray_atom_scale le_rfl]
  simp only [one_mul, show 2 * 3 ^ j - 3 ^ j = 3 ^ j by omega, Nat.sub_self, pow_zero, ← add_div]
  exact (ternary_packet_integrality j).2

/-- Every prefix through the cell-2 entrance remains integral after
shifting its combined two-ray sum anywhere deeper into the binary expansion. -/
theorem cell_two_integral_prefix {k n : ℕ} (hn : 2 * 3 ^ k ≤ n) :
    ∃ z : ℤ, (2 : ℚ) ^ n * (ternaryRayPrefix 1 k + ternaryRayPrefix 2 k) = z := by
  classical
  unfold ternaryRayPrefix
  rw [← sum_add_distrib, mul_sum]
  have hsum (S : Finset ℕ) (hS : S ⊆ range (k + 1)) :
      ∃ z : ℤ, (∑ j ∈ S, (2 : ℚ) ^ n * (ternaryRayAtom 1 j + ternaryRayAtom 2 j)) = z := by
    induction S using Finset.induction_on with
    | empty => exact ⟨0, by simp⟩
    | @insert j S hj ih =>
      have hjk : j ≤ k := by have := mem_range.mp (hS (mem_insert_self j S)); omega
      have hjn : 2 * 3 ^ j ≤ n :=
        (Nat.mul_le_mul_left 2 (Nat.pow_le_pow_right (by decide : 0 < 3) hjk)).trans hn
      obtain ⟨u, hu⟩ := cell_two_integral_packet j
      obtain ⟨v, hv⟩ := ih (fun i hi => hS (mem_insert_of_mem hi))
      refine ⟨(2 : ℤ) ^ (n - 2 * 3 ^ j) * u + v, ?_⟩
      rw [sum_insert hj, hv]
      conv_lhs =>
        arg 1
        arg 1
        rw [← Nat.sub_add_cancel hjn, pow_add]
      push_cast
      rw [mul_assoc, hu]
  exact hsum _ Subset.rfl

/-- The numerator of the shifted m-ray prefix over its natural common
denominator 3^k. -/
def ternaryPrefixNumerator (m k n : ℕ) : ℕ :=
  ∑ j ∈ range (k + 1), 3 ^ (k - j) * 2 ^ (n - m * 3 ^ j)

/-- The last summand is a unit at three and every earlier one vanishes
modulo three. This also fixes the exact odd denominator at k≥1. -/
private theorem ternary_prefix_numerator_unit (m k n : ℕ) :
    (ternaryPrefixNumerator m k n : ZMod 3) = 2 ^ (n - m * 3 ^ k) := by
  unfold ternaryPrefixNumerator
  rw [sum_range_succ, Nat.cast_add, Nat.cast_sum]
  have hzero : (∑ j ∈ range k, ((3 ^ (k - j) * 2 ^ (n - m * 3 ^ j) : ℕ) : ZMod 3)) = 0 := by
    apply sum_eq_zero
    intro j hj
    have h : k - j ≠ 0 := Nat.sub_ne_zero_of_lt (mem_range.mp hj)
    push_cast
    rw [show (3 : ZMod 3) = 0 by decide, zero_pow h, zero_mul]
  rw [hzero]
  push_cast
  simp

/-- The common denominator is exactly 3^k before reducing the displayed
fraction, and the numerator is given by the native ray terms. -/
private theorem ternary_prefix_numerator_eq {m k n : ℕ} (h : m * 3 ^ k ≤ n) :
    (3 : ℚ) ^ k * ((2 : ℚ) ^ n * ternaryRayPrefix m k) = ternaryPrefixNumerator m k n := by
  unfold ternaryRayPrefix ternaryPrefixNumerator
  rw [mul_sum, mul_sum, Nat.cast_sum]
  apply sum_congr rfl
  intro j hj
  have hjk : j ≤ k := by have := mem_range.mp hj; omega
  have hle := (Nat.mul_le_mul_left m (Nat.pow_le_pow_right (by decide : 0 < 3) hjk)).trans h
  rw [ternary_ray_atom_scale hle]
  conv_lhs =>
    arg 1
    rw [← Nat.sub_add_cancel hjk, pow_add]
  push_cast
  field_simp

/-- The canonical binary digits at adjacent scales are complementary when the
scaled prefixes add to an even integer and the positive tails stay in the two
prefix bins. -/
private theorem cell_two_adjacent_bits (x y dx dy : ℝ) (z : ℤ) (hz : x + y = 2 * z)
    (hx : (⌊x⌋ : ℝ) < x) (hdx : 0 ≤ dx) (hdy : 0 ≤ dy)
    (hx' : x + dx < (⌊x⌋ : ℝ) + 1)
    (hy' : y + dy < (2 * z - ⌊x⌋ : ℤ)) :
    ⌊x + dx⌋ % 2 + ⌊y + dy⌋ % 2 = 1 := by
  have hfx : ⌊x + dx⌋ = ⌊x⌋ := Int.floor_eq_iff.mpr ⟨by linarith [Int.floor_le x], hx'⟩
  have hfy : ⌊y + dy⌋ = 2 * z - ⌊x⌋ - 1 := by
    apply Int.floor_eq_iff.mpr
    push_cast at hy' ⊢
    have h := Int.lt_floor_add_one x
    constructor <;> linarith
  rw [hfx, hfy]
  omega

private theorem grid_floor_guard {D : ℕ} {K : ℤ} {x dx : ℝ} (hD : 0 < D)
    (hx : (D : ℝ) * x = K) (hdx : dx < 1 / D) :
    x + dx < (⌊x⌋ : ℝ) + 1 := by
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  have h : K < (D : ℤ) * (⌊x⌋ + 1) := by
    exact_mod_cast (hx ▸ mul_lt_mul_of_pos_left (Int.lt_floor_add_one x) hD')
  have h' : (K : ℝ) + 1 ≤ D * ((⌊x⌋ : ℝ) + 1) := by
    exact_mod_cast (show K + 1 ≤ (D : ℤ) * (⌊x⌋ + 1) by omega)
  have hd : dx * (D : ℝ) < 1 := (lt_div_iff₀ hD').mp hdx
  apply lt_of_mul_lt_mul_left _ hD'.le
  linarith only [h', hd, hx, mul_add (D : ℝ) x dx, mul_comm (D : ℝ) dx]

/-- Given positive tails smaller than the reciprocal common denominator,
the actual ray prefixes give complementary adjacent binary digits. -/
private theorem cell_two_ray_bits_of_tail_bound {k n : ℕ} (hk : 0 < k) (hn : 2 * 3 ^ k < n)
    (dx dy : ℝ) (hdx : 0 ≤ dx) (hdy : 0 ≤ dy)
    (hx' : dx < 1 / (3 : ℝ) ^ k) (hy' : dy < 1 / (3 : ℝ) ^ k) :
    let x := (2 : ℝ) ^ n * (ternaryRayPrefix 1 k : ℝ)
    let y := (2 : ℝ) ^ n * (ternaryRayPrefix 2 k : ℝ)
    ⌊x + dx⌋ % 2 + ⌊y + dy⌋ % 2 = 1 := by
  dsimp only
  obtain ⟨z, hz⟩ := cell_two_integral_prefix (k := k) (n := n - 1) (by omega)
  let x := (2 : ℝ) ^ n * (ternaryRayPrefix 1 k : ℝ)
  let y := (2 : ℝ) ^ n * (ternaryRayPrefix 2 k : ℝ)
  have hxy : x + y = 2 * z := by
    have hq : (2 : ℝ) ^ (n - 1) * ((ternaryRayPrefix 1 k : ℝ) + (ternaryRayPrefix 2 k : ℝ)) = z :=
      by exact_mod_cast hz
    have he : (2 : ℝ) ^ n = 2 * 2 ^ (n - 1) := by
      conv_lhs => rw [show n = (n - 1) + 1 by omega, pow_succ']
    dsimp [x, y]
    rw [he, ← mul_add, mul_assoc, hq]
  have hxx : (3 : ℝ) ^ k * x = ternaryPrefixNumerator 1 k n := by
    have h := congrArg (fun q : ℚ => (q : ℝ))
      (ternary_prefix_numerator_eq (m := 1) (k := k) (n := n) (by omega))
    push_cast at h
    exact h
  have hyy : (3 : ℝ) ^ k * y = ternaryPrefixNumerator 2 k n := by
    have h := congrArg (fun q : ℚ => (q : ℝ))
      (ternary_prefix_numerator_eq (m := 2) (k := k) (n := n) hn.le)
    push_cast at h
    exact h
  have hxf : (⌊x⌋ : ℝ) < x := by
    apply lt_of_le_of_ne (Int.floor_le x)
    intro he
    have hi : (3 : ℤ) ^ k * ⌊x⌋ = ternaryPrefixNumerator 1 k n := by
      exact_mod_cast (he ▸ hxx)
    have hm := congrArg (fun t : ℤ => (t : ZMod 3)) hi
    simp only [Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_natCast,
      ternary_prefix_numerator_unit, show (3 : ZMod 3) = 0 by decide, zero_pow hk.ne', zero_mul] at hm
    exact (pow_ne_zero _ (by decide : (2 : ZMod 3) ≠ 0)) hm.symm
  have hg₁ : x + dx < (⌊x⌋ : ℝ) + 1 :=
    grid_floor_guard (D := 3 ^ k) (K := (ternaryPrefixNumerator 1 k n : ℤ)) (by positivity)
      (by simpa using hxx) (by simpa using hx')
  have hg₂ : y + dy < (⌊y⌋ : ℝ) + 1 :=
    grid_floor_guard (D := 3 ^ k) (K := (ternaryPrefixNumerator 2 k n : ℤ)) (by positivity)
      (by simpa using hyy) (by simpa using hy')
  have hfy : ⌊y⌋ = 2 * z - ⌊x⌋ - 1 := by
    apply Int.floor_eq_iff.mpr
    push_cast
    constructor <;> linarith [Int.lt_floor_add_one x]
  apply cell_two_adjacent_bits x y dx dy z hxy hxf hdx hdy hg₁
  push_cast
  rw [hfy] at hg₂
  push_cast at hg₂
  linarith

/-- The full ternary ray with its seed weight removed. In particular these
are T₁ at seed 1 and 2T₂ at seed 2. -/
noncomputable def ternaryRay (m : ℕ) : ℝ := ∑' j, (ternaryRayAtom m j : ℝ)

private theorem ray_exponent_gap {m q : ℕ} (hm : 0 < m) (i : ℕ) :
    m * 3 ^ q + i ≤ m * 3 ^ (q + i) := by
  induction i with
  | zero => simp
  | succ i ih =>
    have hpos : 0 < m * 3 ^ (q + i) := by positivity
    rw [show q + (i + 1) = q + i + 1 by omega, pow_succ, ← mul_assoc]
    omega

private theorem ternary_atom_majorant {m n q : ℕ} (hm : 0 < m) (hn : n ≤ m * 3 ^ q)
    (i : ℕ) :
    (2 : ℝ) ^ n * (ternaryRayAtom m (q + i) : ℝ) ≤
      (1 / (3 : ℝ) ^ q) * ((2 : ℝ)⁻¹) ^ i := by
  have h2 : (2 : ℝ) ^ n * 2 ^ i ≤ 2 ^ (m * 3 ^ (q + i)) := by
    rw [← pow_add]
    exact pow_le_pow_right₀ (by norm_num) ((Nat.add_le_add_right hn i).trans (ray_exponent_gap hm i))
  have h3 : (3 : ℝ) ^ q ≤ 3 ^ (q + i) := pow_le_pow_right₀ (by norm_num) (by omega)
  rw [ternaryRayAtom]
  push_cast
  rw [inv_pow, mul_one_div, ← one_div ((2 : ℝ) ^ i), one_div_mul_one_div]
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  simpa only [one_mul, mul_left_comm] using mul_le_mul h3 h2 (by positivity) (by positivity)

private theorem ternary_atom_summable {m : ℕ} (hm : 0 < m) :
    Summable (fun j => (ternaryRayAtom m j : ℝ)) := by
  apply Summable.of_nonneg_of_le (f := fun j => ((2 : ℝ)⁻¹) ^ j)
  · intro j
    unfold ternaryRayAtom
    positivity
  · intro j
    simpa using ternary_atom_majorant (n := 0) (q := 0) hm (Nat.zero_le _) j
  · exact summable_geometric_of_lt_one (by norm_num) (by norm_num)

/-- In a gap, the positive tail is at most 2/3 of the distance between
consecutive points of the shifted prefix grid. -/
theorem ternary_ray_tail_bound {m k n : ℕ} (hm : 0 < m) (hn : n ≤ m * 3 ^ (k + 1)) :
    let δ := (2 : ℝ) ^ n * (ternaryRay m - (ternaryRayPrefix m k : ℝ))
    0 ≤ δ ∧ δ < 1 / (3 : ℝ) ^ k := by
  dsimp only
  have hsplit := (ternary_atom_summable hm).sum_add_tsum_nat_add (k + 1)
  have he : ternaryRay m - (ternaryRayPrefix m k : ℝ) =
      ∑' i, (ternaryRayAtom m (k + 1 + i) : ℝ) := by
    simp only [ternaryRay, ternaryRayPrefix, Rat.cast_sum, add_comm (k + 1)]
    linarith only [hsplit]
  rw [he, ← _root_.tsum_mul_left]
  have hs : Summable (fun i : ℕ => (1 / (3 : ℝ) ^ (k + 1)) * ((2 : ℝ)⁻¹) ^ i) :=
    (summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left _
  have hpos (i : ℕ) : 0 ≤ (2 : ℝ) ^ n * (ternaryRayAtom m (k + 1 + i) : ℝ) := by
    unfold ternaryRayAtom
    positivity
  have hle := ternary_atom_majorant hm hn
  refine ⟨tsum_nonneg hpos, ?_⟩
  apply lt_of_le_of_lt ((Summable.of_nonneg_of_le hpos hle hs).tsum_le_tsum hle hs)
  rw [_root_.tsum_mul_left, tsum_geometric_of_lt_one (by norm_num : 0 ≤ (2 : ℝ)⁻¹) (by norm_num),
    pow_succ]
  have h3 : 0 < (3 : ℝ) ^ k := by positivity
  field_simp
  norm_num

/-- The full rays T₁ and T₂ have complementary adjacent binary bits in
cell 2, after its entrance. The floor scales are 2^n and 2^(n+1). -/
theorem cell_two_ray_binary_digit_identity {k n : ℕ} (hk : 0 < k)
    (hn : 2 * 3 ^ k < n) (hn' : n ≤ 3 ^ (k + 1)) :
    ⌊(2 : ℝ) ^ n * ternaryRay 1⌋ % 2 +
      ⌊(2 : ℝ) ^ (n + 1) * (ternaryRay 2 / 2)⌋ % 2 = 1 := by
  obtain ⟨h₁, h₂⟩ := ternary_ray_tail_bound (m := 1) (k := k) (n := n)
    (by decide) (by simpa using hn')
  obtain ⟨h₃, h₄⟩ := ternary_ray_tail_bound (m := 2) (k := k) (n := n)
    (by decide) (by omega)
  have h := cell_two_ray_bits_of_tail_bound hk hn _ _ h₁ h₃ h₂ h₄
  dsimp only at h
  simp only [pow_succ]
  convert h using 4 <;> ring

/-- At a J2 packet endpoint the scaled packet equals 3⁻⁽ⁱ⁺¹⁾, so the integer
packet vanishes even though the fractional defect is positive. -/
theorem shifted_ray_packet_zero (i : ℕ) :
    let E := 3 ^ i - 1
    let packet := (2 : ℚ) ^ E * ((3 : ℚ) ^ (i + 1) * 2 ^ E)⁻¹
    packet = ((3 : ℚ) ^ (i + 1))⁻¹ ∧ 0 < packet ∧ ⌊packet⌋ = 0 := by
  dsimp only
  have he (E : ℕ) : (2 : ℚ) ^ E * ((3 : ℚ) ^ (i + 1) * 2 ^ E)⁻¹ =
      ((3 : ℚ) ^ (i + 1))⁻¹ := by
    field_simp
  rw [he]
  have hp : (1 : ℚ) < 3 ^ (i + 1) := one_lt_pow₀ (by norm_num) (by omega)
  exact ⟨rfl, by positivity, Int.floor_eq_zero_iff.mpr
    ⟨by positivity, inv_lt_one_of_one_lt₀ hp⟩⟩

/-- Multiplication by 2/3 moves the i-th nonconstant T₁ term to the
packet at 3^i-1. Removing the i=0 atom subtracts precisely one half. -/
theorem shifted_ray_atom_identity (i : ℕ) :
    (2 / 3 : ℚ) * ternaryRayAtom 1 i =
      ((3 : ℚ) ^ (i + 1) * (2 : ℚ) ^ (3 ^ i - 1))⁻¹ ∧
      ternaryRayAtom 1 0 = 1 / 2 := by
  constructor
  · have h : 3 ^ i = (3 ^ i - 1) + 1 := by
      have hpos : 0 < (3 : ℕ) ^ i := by positivity
      omega
    unfold ternaryRayAtom
    simp only [one_mul]
    conv_lhs =>
      arg 2
      arg 2
      arg 2
      rw [h, pow_succ]
    rw [pow_succ (3 : ℚ)]
    field_simp
  · norm_num [ternaryRayAtom]

/-- Prefix mass in a single resonant run [a,c), including earlier complete
shells of ratio p. -/
noncomputable def resonantMass (p a c t : ℝ) : ℝ :=
  ((c - a) / (p - 1) + max 0 (min t c - a)) / t

/-- The minimum and maximum occur at the start and end of the resonant run
throughout the entire geometric shell. -/
theorem single_run_mass_extrema {p S a c t : ℝ}
    (hp : 1 < p) (hS : 0 < S) (ha : S ≤ a) (hac : a ≤ c)
    (hc : c ≤ p * S) (ht : S ≤ t) (ht' : t ≤ p * S) :
    resonantMass p a c a ≤ resonantMass p a c t ∧
      resonantMass p a c t ≤ resonantMass p a c c := by
  let r := (c - a) / (p - 1)
  have hpa : 0 < p - 1 := by linarith
  have hr : 0 ≤ r := div_nonneg (sub_nonneg.mpr hac) hpa.le
  have hrel : r * (p - 1) = c - a := div_mul_cancel₀ _ hpa.ne'
  have hsum : r + (c - a) = p * r := by linarith
  have hra : r ≤ a := by
    apply (div_le_iff₀ hpa).mpr
    nlinarith [mul_le_mul_of_nonneg_left ha (by linarith : 0 ≤ p)]
  have ha0 : 0 < a := hS.trans_le ha
  have hc0 : 0 < c := ha0.trans_le hac
  have ht0 : 0 < t := hS.trans_le ht
  have he₁ : resonantMass p a c a = r / a := by simp [resonantMass, r, min_eq_left hac]
  have he₂ : resonantMass p a c c = p * r / c := by
    unfold resonantMass
    rw [min_self, max_eq_right (sub_nonneg.mpr hac), ← show r = (c - a) / (p - 1) from rfl, hsum]
  rw [he₁, he₂]
  by_cases hta : t ≤ a
  · have hta' : resonantMass p a c t = r / t := by
      simp [resonantMass, r, min_eq_left (hta.trans hac), max_eq_left (sub_nonpos.mpr hta)]
    rw [hta']
    constructor
    · exact div_le_div_of_nonneg_left hr ht0 hta
    · apply (div_le_div_iff₀ ht0 hc0).mpr
      nlinarith [mul_nonneg hr (sub_nonneg.mpr (hc.trans
        (mul_le_mul_of_nonneg_left ht (by linarith : 0 ≤ p))))]
  · by_cases htc : t ≤ c
    · have hmid : resonantMass p a c t = (r + (t - a)) / t := by
        simp [resonantMass, r, min_eq_left htc, max_eq_right (sub_nonneg.mpr (le_of_not_ge hta))]
      rw [hmid]
      constructor
      · apply (div_le_div_iff₀ ha0 ht0).mpr
        nlinarith [mul_nonneg (sub_nonneg.mpr hra) (sub_nonneg.mpr (le_of_not_ge hta))]
      · apply (div_le_div_iff₀ ht0 hc0).mpr
        rw [← hsum]
        nlinarith [mul_nonneg (sub_nonneg.mpr hra) (sub_nonneg.mpr htc)]
    · have hend : resonantMass p a c t = p * r / t := by
        unfold resonantMass
        rw [min_eq_right (le_of_not_ge htc), max_eq_right (sub_nonneg.mpr hac),
          ← show r = (c - a) / (p - 1) from rfl, hsum]
      rw [hend]
      constructor
      · apply (div_le_div_iff₀ ha0 ht0).mpr
        nlinarith [mul_nonneg hr (sub_nonneg.mpr (ht'.trans
          (mul_le_mul_of_nonneg_left ha (by linarith : 0 ≤ p))))]
      · exact div_le_div_of_nonneg_left (by nlinarith) hc0 (le_of_not_ge htc)

/-- The map θ(d)=d/(1-d) scales by p from the lower to the upper
dimension for a single resonant run. Here a-r is the nonresonant part
of the start endpoint after counting earlier shells. -/
theorem single_run_dimension_theta {p a c r : ℝ} (hp : 1 < p) (ha : 0 < a) (hc : 0 < c)
    (hr : 0 < r) (h : c = a + (p - 1) * r) :
    let dim := 1 - p * r / c
    let Dim := 1 - r / a
    Dim / (1 - Dim) = p * (dim / (1 - dim)) := by
  dsimp only
  rw [sub_sub_cancel, sub_sub_cancel]
  have hp0 : p ≠ 0 := by linarith
  field_simp [ha.ne', hc.ne', hr.ne', hp0]
  linear_combination -h

/-- The fixed-cell dimension formula for the run [2,3) yields (1/2,3/4). -/
theorem first_pair_dimensions :
    (1 - resonantMass 3 2 3 3, 1 - resonantMass 3 2 3 2) = ((1 / 2 : ℝ), 3 / 4) := by
  norm_num [resonantMass]

/-- The fixed-cell dimension formula for the run [3,6) yields (1/4,1/2). -/
theorem second_pair_dimensions :
    (1 - resonantMass 3 3 6 6, 1 - resonantMass 3 3 6 3) = ((1 / 4 : ℝ), 1 / 2) := by
  norm_num [resonantMass]

/-- The fixed-cell dimension formula for the run [84,105) yields (7/10,7/8). -/
theorem triple_dimensions :
    (1 - resonantMass 3 84 105 105, 1 - resonantMass 3 84 105 84) = ((7 / 10 : ℝ), 7 / 8) := by
  norm_num [resonantMass]

end RayCells

section LogarithmBands

def logDepth : Fin 12 → ℕ := ![5, 5, 6, 7, 8, 8, 8, 10, 14, 15, 15, 16]

def logNumerator : Fin 12 → ℤ := ![-1, 1, 1, -3, -3, -1, 5, 1, 15, -9, 31, 29]

def logCutoff : Fin 12 → ℕ := ![24, 24, 24, 24, 24, 24, 24, 12, 12, 11, 12, 11]

def logWeight : Fin 12 → ℤ := ![-183, 18, -180, -172, -18, 174, -360, 174, 9, -174, 180, 174]

/-- The rational Taylor nodes underlying the band-cancelled logarithm. -/
def logNode (i : Fin 12) : ℚ := logNumerator i / 2 ^ logDepth i

set_option maxRecDepth 4096 in
set_option maxHeartbeats 400000 in
/-- The exact twelve-node rational product is 2. -/
theorem twelve_node_dyadic_product : ∏ i : Fin 12, (1 + logNode i) ^ logWeight i = 2 := by
  decide +kernel

private theorem log_node_ne_zero (i : Fin 12) : (1 + logNode i : ℚ) ≠ 0 := by
  revert i
  decide +kernel

/-- Taking the real logarithm of the exact rational product gives log 2. -/
theorem twelve_node_log_identity :
    ∑ i : Fin 12, (logWeight i : ℝ) * Real.log (1 + (logNode i : ℝ)) = Real.log 2 := by
  have h := congrArg (fun q : ℚ => Real.log (q : ℝ)) twelve_node_dyadic_product
  push_cast at h
  rw [Real.log_prod (fun i _ => zpow_ne_zero _ (by exact_mod_cast log_node_ne_zero i))] at h
  simpa only [Real.log_zpow] using h

/-- The seven longest first moments cancel exactly. The next band retains
their second Taylor terms and the first terms of the three cutoff-12 nodes. -/
theorem twelve_node_first_moments :
    (∑ i : Fin 12, if logCutoff i = 24 then logWeight i * logNode i else (0 : ℚ)) = 0 ∧
    (∑ i : Fin 12, (logWeight i : ℚ) *
      JointArithmeticFrontiers.logPrefix (logNode i) (logCutoff i / 12)) =
      18573 / 32768 := by
  norm_num [Fin.sum_univ_succ, logCutoff, logWeight, logNode, logNumerator, logDepth,
    JointArithmeticFrontiers.logPrefix, FrontierEscape.momentPrefix, show Icc 1 2 = {1, 2} by decide]

/-- The reduced Taylor sum on 12n < p ≤ 24n is exactly zero before modular reduction. -/
theorem twelve_node_cancelled_band {p n : ℕ} (hlo : 12 * n < p) (hhi : p ≤ 24 * n) :
    ∑ i : Fin 12, (logWeight i : ℚ) *
      JointArithmeticFrontiers.logPrefix (logNode i) (logCutoff i * n / p) = 0 := by
  have hp : 0 < p := by omega
  have hd : 24 * n / p = 1 := by
    apply le_antisymm
    · exact Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hp).mpr (by omega))
    · exact (Nat.le_div_iff_mul_le hp).mpr (by simpa using hhi)
  have hcut (i : Fin 12) : logCutoff i = 24 ∨ logCutoff i ≤ 12 := by
    revert i
    decide
  rw [← twelve_node_first_moments.1]
  apply sum_congr rfl
  intro i _
  rcases hcut i with h | h
  · rw [h, hd]
    simp [JointArithmeticFrontiers.logPrefix, FrontierEscape.momentPrefix]
  · have h' : logCutoff i ≠ 24 := by omega
    rw [Nat.div_eq_of_lt ((Nat.mul_le_mul_right n h).trans_lt hlo)]
    simp [h', JointArithmeticFrontiers.logPrefix, FrontierEscape.momentPrefix]

/-- On the cancelled band every odd prime p is absent from the full reduced
prefix denominator. -/
theorem twelve_node_prime_band_cancellation {p n : ℕ} [Fact p.Prime] (hp : Odd p)
    (hlo : 12 * n < p) (hhi : p ≤ 24 * n) :
    ¬ p ∣ (∑ i : Fin 12, (logWeight i : ℚ) *
      JointArithmeticFrontiers.logPrefix (logNode i) (logCutoff i * n)).den := by
  have h2 : ¬ p ∣ 2 := by
    intro h
    rcases (Nat.dvd_prime Nat.prime_two).mp h with h | h
    · exact (Fact.out (p := p.Prime)).ne_one h
    · subst p
      exact (by decide : ¬ Odd (2 : ℕ)) hp
  have hnode (i : Fin 12) : logNode i ∈ pIntegral p := by
    have hden : ¬ p ∣ 2 ^ logDepth i := fun h => h2 ((Fact.out (p := p.Prime)).dvd_of_dvd_pow h)
    simpa only [logNode, div_eq_mul_inv, Nat.cast_pow, Nat.cast_ofNat] using
      mul_mem (HankelLogTwo.intCast_mem (p := p) (logNumerator i)) (inv_natCast_mem hden)
  have hcut : ∀ i : Fin 12, logCutoff i ≤ 24 := by decide
  have hp0 := (Fact.out (p := p.Prime)).pos
  have hlarge : 24 * n < p ^ 2 :=
    (show 24 * n < p * 2 by omega).trans
      (by rw [pow_two]; exact Nat.mul_lt_mul_of_pos_left (by omega) hp0)
  obtain ⟨hi, _, hz⟩ := fermat_prime_band_multicutoff hp
    (M := fun i : Fin 12 => logCutoff i * n)
    (fun i => (Nat.mul_le_mul_right n (hcut i)).trans_lt hlarge)
    (fun i => (logWeight i : ℚ)) logNode (fun i => HankelLogTwo.intCast_mem (logWeight i)) hnode
  rw [twelve_node_cancelled_band hlo hhi, Rat.cast_zero] at hz
  obtain ⟨y, hy, he⟩ := exists_eq_prime_mul_of_cast_eq_zero hi hz
  have hpq : (p : ℚ) ≠ 0 := by exact_mod_cast (Fact.out (p := p.Prime)).ne_zero
  rwa [mul_left_cancel₀ hpq he]

/-- Minimum guaranteed cutoffs on the normalized short band are certified
using rational powers alone. -/
def shortBandCutoff : Fin 12 → ℕ := ![2, 2, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0]

/-- These are exactly the integer cutoffs allowed by precision 10. Their
geometric remainder majorant is strictly below one half. -/
theorem twelve_node_short_band_tail :
    (∀ i, (1 : ℚ) ≤ 2 ^ 10 * |logNode i| ^ shortBandCutoff i ∧
      (2 : ℚ) ^ 10 * |logNode i| ^ (shortBandCutoff i + 1) < 1) ∧
    (∑ i : Fin 12, |(logWeight i : ℚ)| * |logNode i| ^ (shortBandCutoff i + 1) /
      ((shortBandCutoff i + 1) * (1 - |logNode i|))) < 1 / 2 := by
  decide +kernel

private theorem log_prefix_error (x : ℚ) (M : ℕ) (hx : |(x : ℝ)| < 1) :
    |Real.log (1 + (x : ℝ)) - (JointArithmeticFrontiers.logPrefix x M : ℝ)| ≤
      |(x : ℝ)| ^ (M + 1) / (1 - |(x : ℝ)|) := by
  have he : Icc 1 M = Ico 1 (M + 1) := by ext j; simp
  have hp : (JointArithmeticFrontiers.logPrefix x M : ℝ) =
      -(∑ i ∈ range M, (-(x : ℝ)) ^ (i + 1) / (i + 1)) := by
    unfold JointArithmeticFrontiers.logPrefix FrontierEscape.momentPrefix
    rw [he, sum_Ico_eq_sum_range, Nat.add_sub_cancel, Rat.cast_sum, ← sum_neg_distrib]
    apply sum_congr rfl
    intro i _
    push_cast
    simp only [Nat.add_sub_cancel, Nat.add_comm 1 i]
    conv_rhs => rw [neg_pow, pow_succ (-1 : ℝ)]
    ring
  rw [hp, sub_neg_eq_add, add_comm]
  simpa only [abs_neg, sub_neg_eq_add] using
    Real.abs_log_sub_add_sum_range_le (x := -(x : ℝ)) (by simpa only [abs_neg] using hx) M

/-- Every band meeting the twelve minimal cutoffs has a positive real
Taylor value. This certifies survival throughout the short normalized band. -/
theorem twelve_node_short_band_positive (M : Fin 12 → ℕ)
    (hM : ∀ i, shortBandCutoff i ≤ M i) :
    (0 : ℝ) < ∑ i : Fin 12, (logWeight i : ℝ) *
      (JointArithmeticFrontiers.logPrefix (logNode i) (M i) : ℝ) := by
  have hnode (i : Fin 12) : |(logNode i : ℝ)| < 1 := by
    have h : ∀ i : Fin 12, |logNode i| < 1 := by decide +kernel
    exact_mod_cast h i
  have hq : (∑ i : Fin 12, |(logWeight i : ℚ)| * |logNode i| ^ (shortBandCutoff i + 1) /
      (1 - |logNode i|)) < 3 / 5 := by decide +kernel
  let bound (i : Fin 12) := |(logWeight i : ℝ)| * |(logNode i : ℝ)| ^ (shortBandCutoff i + 1) /
    (1 - |(logNode i : ℝ)|)
  have hbound : ∑ i, bound i < 3 / 5 := by
    have h := (Rat.cast_lt (K := ℝ)).mpr hq
    push_cast at h
    exact h
  let err (i : Fin 12) := (logWeight i : ℝ) *
    (Real.log (1 + (logNode i : ℝ)) - (JointArithmeticFrontiers.logPrefix (logNode i) (M i) : ℝ))
  have hsum : |∑ i, err i| ≤ ∑ i, bound i := by
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
    dsimp [err, bound]
    rw [abs_mul, mul_div_assoc]
    apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
    refine (log_prefix_error _ _ (hnode i)).trans ?_
    exact div_le_div_of_nonneg_right
      (pow_le_pow_of_le_one (abs_nonneg _) (hnode i).le (Nat.succ_le_succ (hM i)))
      (sub_nonneg.mpr (hnode i).le)
  have he : ∑ i, err i = Real.log 2 - ∑ i : Fin 12, (logWeight i : ℝ) *
      (JointArithmeticFrontiers.logPrefix (logNode i) (M i) : ℝ) := by
    simp only [err, mul_sub, sum_sub_distrib, twelve_node_log_identity]
  have h := (le_abs_self (∑ i, err i)).trans (hsum.trans hbound.le)
  rw [he] at h
  linarith [Real.log_two_gt_d9]

/-- The shallow nodes cannot cancel on a nonempty longest tie. Their first
moment numerators over 128 are 732, 72, −360 and 516. -/
theorem shallow_longest_tie_nonzero :
    ∀ S : Finset (Fin 12), S.Nonempty → (∀ i ∈ S, logDepth i < 8) →
      (∑ i ∈ S, logWeight i * logNumerator i * (2 : ℤ) ^ (7 - logDepth i)) ≠ 0 := by
  intro S hS hd
  let emb : Fin 4 ↪ Fin 12 :=
    ⟨fun j => ⟨j.val, j.isLt.trans (by decide)⟩,
      fun _ _ h => Fin.ext (congrArg (fun i : Fin 12 => i.val) h)⟩
  let T : Finset (Fin 4) := univ.filter fun j => emb j ∈ S
  have shallow : ∀ i : Fin 12, logDepth i < 8 → i.val < 4 := by decide
  have hmap : T.map emb = S := by
    ext i
    simp only [T, mem_map, mem_filter, mem_univ, true_and]
    constructor
    · rintro ⟨j, hj, rfl⟩
      exact hj
    · intro hi
      let j : Fin 4 := ⟨i.val, shallow i (hd i hi)⟩
      have he : emb j = i := Fin.ext rfl
      exact ⟨j, he.symm ▸ hi, he⟩
  have hT : T.Nonempty := by
    have hm : (T.map emb).Nonempty := by rw [hmap]; exact hS
    exact map_nonempty.mp hm
  have hc : ∀ j : Fin 4,
      logWeight (emb j) * logNumerator (emb j) * (2 : ℤ) ^ (7 - logDepth (emb j)) =
        (![732, 72, -360, 516] : Fin 4 → ℤ) j := by
    dsimp [emb]
    decide
  have hcert : ∀ U : Finset (Fin 4), U.Nonempty →
      (∑ j ∈ U, (![732, 72, -360, 516] : Fin 4 → ℤ) j) ≠ 0 := by decide
  rw [← hmap, sum_map]
  simpa only [Function.Embedding.coeFn_mk, hc] using hcert T hT

/-- If a nonempty longest tie has zero first moment and length at least 1/5,
its maximal binary clearing slope is at least 8/5. -/
theorem twelve_node_zero_tie_depth_lower (S : Finset (Fin 12)) (hS : S.Nonempty)
    (L : ℝ) (hL : 1 / 5 ≤ L)
    (hz : (∑ i ∈ S, (logWeight i : ℚ) * logNode i) = 0) :
    ∃ i ∈ S, (logDepth i : ℝ) * L ≥ 8 / 5 := by
  by_contra! h
  have hd (i : Fin 12) (hi : i ∈ S) : logDepth i < 8 := by
    by_contra! hge
    have hi' : (8 : ℝ) ≤ logDepth i := by exact_mod_cast hge
    nlinarith [mul_nonneg (sub_nonneg.mpr hi') (sub_nonneg.mpr hL), h i hi]
  let c (i : Fin 12) := logWeight i * logNumerator i * (2 : ℤ) ^ (7 - logDepth i)
  have hc (i : Fin 12) (hi : i ∈ S) : (c i : ℚ) = 128 * ((logWeight i : ℚ) * logNode i) := by
    have hi' : 7 - logDepth i + logDepth i = 7 := Nat.sub_add_cancel (by have := hd i hi; omega)
    dsimp [c, logNode]
    push_cast
    field_simp
    rw [mul_assoc, mul_assoc, ← pow_add, hi']
    ring
  apply shallow_longest_tie_nonzero S hS hd
  have hzero : (∑ i ∈ S, (c i : ℚ)) = 0 := by
    calc
      _ = ∑ i ∈ S, 128 * ((logWeight i : ℚ) * logNode i) := sum_congr rfl hc
      _ = 0 := by rw [← mul_sum, hz, mul_zero]
  exact_mod_cast hzero

/-- The maximal depth per step is 192, with a nonzero sum of endpoint
coefficients at that depth. The slowest Taylor tail is at binary slope 120. -/
theorem twelve_node_schedule_certificate :
    (∀ i, logDepth i * logCutoff i ≤ 192 ∧ |logNode i| ^ logCutoff i ≤ (2 : ℚ)⁻¹ ^ 120) ∧
    (∑ i : Fin 12, if logDepth i * logCutoff i = 192 then
      (logWeight i : ℚ) / logCutoff i else 0) = -17 / 2 ∧
    (∑ i : Fin 12, if |logNode i| ^ logCutoff i = (2 : ℚ)⁻¹ ^ 120 then
      logWeight i * logNode i / (logCutoff i * (1 + logNode i)) else 0) > 0 := by
  decide +kernel

/-- Normalize the largest cutoff below the longest band and the maximal
nominal depth by the precision slope 120 from `twelve_node_schedule_certificate`.
The resulting numbers are below both Phase 40 thresholds. -/
theorem twelve_node_normalized_rates :
    let cutoffs := List.ofFn logCutoff
    let longest := cutoffs.foldl max 0
    let surviving := (cutoffs.filter (· < longest)).foldl max 0
    let depth := (List.ofFn fun i => logDepth i * logCutoff i).foldl max 0
    (surviving : ℚ) / 120 = 1 / 10 ∧ (depth : ℚ) / 120 - 1 = 3 / 5 ∧
      (surviving : ℚ) / 120 < 3 / 20 ∧ (depth : ℚ) / 120 - 1 < 5 / 8 := by
  decide +kernel

end LogarithmBands

section PackedCarries

/-- The packed carry splits into the raw quotient and the correction from
the packed residue plus the incoming carry. Signed inputs are allowed. -/
theorem packed_carry_decomposition (M V X : ℤ) (hM : M ≠ 0) :
    (V + X) / M = V / M + (V % M + X) / M := by
  have h : V + X = (V / M) * M + (V % M + X) := by
    have := Int.emod_add_mul_ediv V M
    linarith
  conv_lhs => rw [h, Int.mul_add_ediv_right _ _ hM]

/-- The phase-boundary carry survives exactly when the incoming carry
reaches the distance from the residue to the next multiple. -/
theorem packed_carry_threshold (M V X : ℤ) (hM : 0 < M) :
    V / M < (V + X) / M ↔ M - V % M ≤ X := by
  rw [packed_carry_decomposition M V X hM.ne']
  constructor
  · intro h
    have h' : 1 ≤ (V % M + X) / M := by omega
    have := (Int.le_ediv_iff_mul_le hM).mp h'
    omega
  · intro h
    have h' : 1 ≤ (V % M + X) / M := (Int.le_ediv_iff_mul_le hM).mpr (by omega)
    omega

/-- Discrete summation by parts with the final flux retained explicitly. -/
theorem discrete_boundary_flux {R : Type*} [CommRing R] (N : ℕ) (a F : ℕ → R) :
    (∑ i ∈ range (N + 1), a i * (F i - if i = 0 then 0 else F (i - 1))) =
      (∑ i ∈ range N, F i * (a i - a (i + 1))) + F N * a N := by
  induction N with
  | zero => simp [mul_comm]
  | succ N ih =>
    rw [sum_range_succ (n := N + 1), ih, sum_range_succ (n := N)]
    simp only [Nat.add_one_ne_zero, ite_false, Nat.add_sub_cancel]
    ring

/-- The flux across the cut after x compares cumulative physical and
nominal source weights. -/
def sourceFlux {ι R : Type*} [CommRing R] (S : Finset ι)
    (w : ι → R) (u v : ι → ℕ) (x : ℕ) : R :=
  ∑ s ∈ S, ((if v s ≤ x then w s else 0) - if u s ≤ x then w s else 0)

/-- For finitely many signed sources, the change in weighted columns is
the flux paired with the discrete derivative of the profile. -/
theorem source_boundary_flux {ι R : Type*} [CommRing R] (S : Finset ι) (N : ℕ)
    (w : ι → R) (u v : ι → ℕ) (a : ℕ → R) (h : ∀ s ∈ S, u s ≤ N ∧ v s ≤ N) :
    (∑ i ∈ range (N + 1), a i * (∑ s ∈ S,
      ((if v s = i then w s else 0) - if u s = i then w s else 0))) =
      ∑ i ∈ range N, sourceFlux S w u v i * (a i - a (i + 1)) := by
  have hstep (j i : ℕ) (c : R) :
      (if j ≤ i then c else 0) - (if i = 0 then 0 else if j ≤ i - 1 then c else 0) =
        if j = i then c else 0 := by
    split_ifs <;> first | omega | simp_all
  have hcut (i : ℕ) :
      (∑ s ∈ S, ((if v s = i then w s else 0) - if u s = i then w s else 0)) =
      sourceFlux S w u v i - if i = 0 then 0 else sourceFlux S w u v (i - 1) := by
    by_cases hi : i = 0
    · simp [hi, sourceFlux]
    · simp only [sourceFlux, hi, ite_false, ← sum_sub_distrib]
      apply sum_congr rfl
      intro s _
      have hv := hstep (v s) i (w s)
      have hu := hstep (u s) i (w s)
      rw [ite_eq_right hi] at hv hu
      rw [← hv, ← hu]
      ring
  have hfinal : sourceFlux S w u v N = 0 := by
    apply sum_eq_zero
    intro s hs
    simp [(h s hs).1, (h s hs).2]
  simp only [hcut]
  rw [discrete_boundary_flux, hfinal, zero_mul, add_zero]

end PackedCarries

section SignedBounds

/-- Each pair in a source-disjoint matching can spend its guaranteed credit
once. Untouched sources use their separate costs. -/
theorem source_disjoint_matching_bound {ι ε : Type*} [DecidableEq ι]
    (S : Finset ι) (P : Finset ε) (pos neg : ε ↪ ι)
    (hdis : Disjoint (P.map pos) (P.map neg)) (hsub : P.map pos ∪ P.map neg ⊆ S)
    (credit : ℚ) (cost : ι → ℚ) (replacement : ε → ℚ)
    (hcredit : ∀ e ∈ P, replacement e + credit ≤ cost (pos e) + cost (neg e)) :
    (∑ s ∈ S \ (P.map pos ∪ P.map neg), cost s) + (∑ e ∈ P, replacement e) ≤
      (∑ s ∈ S, cost s) - P.card * credit := by
  have h := sum_le_sum hcredit
  rw [sum_add_distrib, sum_add_distrib, sum_const, nsmul_eq_mul] at h
  have hsplit := sum_sdiff hsub (f := cost)
  rw [sum_union hdis, sum_map, sum_map] at hsplit
  linarith

/-- The second backward difference of the local divisor-count factor is
supported just at valuation zero. -/
theorem divisor_count_second_difference (v : ℤ) :
    max 0 (v + 1) - 2 * max 0 v + max 0 (v - 1) = if v = 0 then 1 else 0 := by
  omega

/-- Taking a second backward difference at each chosen prime replaces
its local divisor-count factor by the corresponding coprimality test. -/
theorem divisor_difference_local_product {ι : Type*} (S : Finset ι) (v : ι → ℕ) :
    (∏ i ∈ S, (max 0 ((v i : ℤ) + 1) - 2 * max 0 (v i : ℤ) +
      max 0 ((v i : ℤ) - 1))) = if ∀ i ∈ S, v i = 0 then 1 else 0 := by
  classical
  simp only [divisor_count_second_difference, Nat.cast_eq_zero]
  by_cases h : ∀ i ∈ S, v i = 0
  · rw [ite_eq_left h, prod_eq_one fun i hi => ite_eq_left (h i hi)]
  · push Not at h
    obtain ⟨i, hi, hv⟩ := h
    rw [prod_eq_zero hi (ite_eq_right hv)]
    exact (ite_eq_right (fun h => hv (h i hi))).symm

/-- A finite product of nonnegative local excess factors is at most
the reciprocal of one minus the sum of the excesses. -/
theorem finite_euler_product_bound {ι : Type*} (S : Finset ι) (f : ι → ℚ)
    (hn : ∀ i ∈ S, 0 ≤ f i) (hs : ∑ i ∈ S, f i < 1) :
    (∏ i ∈ S, (1 + f i)) ≤ 1 / (1 - ∑ i ∈ S, f i) := by
  classical
  apply (le_div_iff₀ (sub_pos.mpr hs)).mpr
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i S hi ih =>
    rw [sum_insert hi] at hs
    rw [prod_insert hi, sum_insert hi]
    have hfi := hn i (mem_insert_self _ _)
    have hnS : ∀ j ∈ S, 0 ≤ f j := fun j hj => hn j (mem_insert_of_mem hj)
    have hsum := sum_nonneg hnS
    have hprod : 0 ≤ ∏ j ∈ S, (1 + f j) :=
      prod_nonneg fun j hj => add_nonneg zero_le_one (hnS j hj)
    calc
      _ = (∏ j ∈ S, (1 + f j)) * ((1 + f i) * (1 - (f i + ∑ j ∈ S, f j))) := by ring
      _ ≤ (∏ j ∈ S, (1 + f j)) * (1 - ∑ j ∈ S, f j) := by
        apply mul_le_mul_of_nonneg_left _ hprod
        nlinarith [mul_nonneg hfi (add_nonneg hfi hsum)]
      _ ≤ 1 := ih hnS (by linarith)

/-- The paper's local excess bound `(9 / 4) * (7 / 50)` and support density
bound `1 / 3` give a unit budget strictly below binary uniformity. -/
theorem divisor_difference_binary_bound (k : ℕ) (hk : 0 < k) :
    (1 / (1 - (9 / 4 : ℚ) * (7 / 50))) / (3 * k) = 200 / (411 * k) ∧
      (200 : ℚ) / (411 * k) < 1 / 2 := by
  have hkq : (1 : ℚ) ≤ k := by exact_mod_cast hk
  constructor
  · ring
  · rw [div_lt_iff₀ (by positivity : 0 < (411 : ℚ) * k)]
    linarith

/-- Apply the binary budget to a finite product whose total excess satisfies
the paper's majorant. The local factors can be any nonnegative rationals. -/
theorem divisor_difference_finite_product_binary_bound {ι : Type*} (S : Finset ι)
    (f : ι → ℚ) (hn : ∀ i ∈ S, 0 ≤ f i)
    (hs : ∑ i ∈ S, f i ≤ (9 / 4 : ℚ) * (7 / 50)) (k : ℕ) (hk : 0 < k) :
    (∏ i ∈ S, (1 + f i)) / (3 * k) ≤ 200 / (411 * k) ∧
      (200 : ℚ) / (411 * k) < 1 / 2 := by
  have hmajor : (9 / 4 : ℚ) * (7 / 50) < 1 := by norm_num
  have hprod := finite_euler_product_bound S f hn (hs.trans_lt hmajor)
  have hrecip := one_div_le_one_div_of_le (sub_pos.mpr hmajor) (sub_le_sub_left hs 1)
  obtain ⟨hbudget, huniform⟩ := divisor_difference_binary_bound k hk
  refine ⟨?_, huniform⟩
  rw [← hbudget]
  exact div_le_div_of_nonneg_right (hprod.trans hrecip) (by positivity)

end SignedBounds

end NormalityChecker.ArithmeticSynthesis
