import Mathlib.RingTheory.PowerSeries.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.LinearCombination

/-!
# Phase 68 C: the ramified lift, formal-series algebra and finite support bound

Formalizes the finite inequality (1)–(3) of `Inert.md` (Phase 68 C), with the tuple count
`s_N^(p-2)` in place of the multiset count `binom(s_N+p-3, p-2)`.

* `lifted_square`: if `A - dH = qE`, `q² = 0`, `A² - D = dV`, then `D = d((2A - dH)H - V)`.
* `coeff_eq_of_C_eq_one_sub_X_mul`: `D = (1 - z)W` forces every coefficient of `W` to be `D`.
* `cnt_mul_le`, `cnt_pow_mul_le`: sumset support counts for products.
* `cover_bound`: inequality `m + 1 ≤ s_m h_m + u_m` from a nowhere-vanishing `GH - V`.
* `frob_split`, `coeff_frob_mul`, `coeff_frob_of_not_dvd`: `F^p = F(z^p)` over `ZMod p`.
* `liftH`: canonical lift `H_j ∈ {0,…,p-1}` of `t_j = [z^j](A/(1-z)) mod p`;
  `red_coeff_dH` (`dH ≡ A mod p`), `coeff_dH_eq_zero` (`supp(dH) ⊆ supp A`),
  `A_sub_dH` (`A - dH = pE`).
* `step3` (inequality (3)), `step2` (inequality (2)), `finite_support_bound` (inequality (1)
  over `ZMod (p^2)` after rescaling), `finite_support_bound_int` (inequality (1) for integer
  series `Y, U` with `Y² - D = (1 - bz)U`, `p ∤ b`, `p ∥ D`).

Not formalized: the multiset binomial, the unit-halving refinement, the carry-size bound
`u_N = O(s_N²)`, the real-analytic evaluation, and the asymptotic `N^(1/6)` conclusions.
-/

open PowerSeries Finset

namespace Ramification

section General

variable {R : Type*} [CommRing R] [DecidableEq R]

/-- Number of nonzero coefficients of `F` with index `≤ N`. -/
noncomputable def cnt (F : R⟦X⟧) (N : ℕ) : ℕ :=
  ((range (N + 1)).filter (fun n => coeff n F ≠ 0)).card

omit [DecidableEq R] in
/-- The lifted square: if `A ≡ dH` modulo `q` and `q² = 0`, then
`A² = D + dV` forces `D = d((2A - dH)H - V)`. -/
theorem lifted_square {A D d H V E q : R} (hq : q ^ 2 = 0)
    (hAD : A ^ 2 - D = d * V) (hE : A - d * H = q * E) :
    D = d * ((2 * A - d * H) * H - V) := by
  linear_combination (-1 : R) * hAD + (A - d * H + q * E) * hE + E ^ 2 * hq

omit [DecidableEq R] in
/-- If `C D = (1 - X) W` then every coefficient of `W` equals `D`. -/
theorem coeff_eq_of_C_eq_one_sub_X_mul {D : R} {W : R⟦X⟧} (h : C D = (1 - X) * W) :
    ∀ n, coeff n W = D := by
  have key : ∀ n, coeff n (C D : R⟦X⟧) = coeff n ((1 - X) * W) := fun n => by rw [h]
  intro n
  induction n with
  | zero =>
    have := key 0
    simp [sub_mul] at this
    simpa using this.symm
  | succ n ih =>
    have := key (n + 1)
    simp [sub_mul, coeff_succ_X_mul] at this
    rw [← ih]
    linear_combination -this

/-- Sumset count for a product. -/
theorem cnt_mul_le (F G : R⟦X⟧) (N : ℕ) : cnt (F * G) N ≤ cnt F N * cnt G N := by
  unfold cnt
  rw [← card_product]
  refine le_trans (card_le_card (t := ((range (N + 1)).filter (fun n => coeff n F ≠ 0) ×ˢ
    (range (N + 1)).filter (fun n => coeff n G ≠ 0)).image (fun x : ℕ × ℕ => x.1 + x.2)) ?_)
    card_image_le
  intro n hn
  simp only [mem_filter, mem_range] at hn
  obtain ⟨hnN, hne⟩ := hn
  rw [coeff_mul] at hne
  obtain ⟨x, hx, hx0⟩ := exists_ne_zero_of_sum_ne_zero hne
  rw [mem_antidiagonal] at hx
  rw [mem_image]
  refine ⟨x, ?_, hx⟩
  simp only [mem_product, mem_filter, mem_range]
  exact ⟨⟨by omega, left_ne_zero_of_mul hx0⟩, ⟨by omega, right_ne_zero_of_mul hx0⟩⟩

theorem cnt_pow_mul_le (F G : R⟦X⟧) (N k : ℕ) :
    cnt (F ^ k * G) N ≤ cnt F N ^ k * cnt G N := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ', mul_assoc, pow_succ', mul_assoc]
    exact (cnt_mul_le _ _ N).trans (Nat.mul_le_mul_left _ ih)

/-- Cover bound: if every coefficient of `G H - V` through `m` is nonzero, then
`m + 1 ≤ cnt G m * cnt H m + cnt V m`. -/
theorem cover_bound {G H V : R⟦X⟧} {m : ℕ} (hW : ∀ j ≤ m, coeff j (G * H - V) ≠ 0) :
    m + 1 ≤ cnt G m * cnt H m + cnt V m := by
  have h1 : m + 1 ≤ cnt (G * H) m + cnt V m := by
    unfold cnt
    calc m + 1 = (range (m + 1)).card := (card_range _).symm
    _ ≤ ((range (m + 1)).filter (fun n => coeff n (G * H) ≠ 0) ∪
          (range (m + 1)).filter (fun n => coeff n V ≠ 0)).card := by
        apply card_le_card
        intro j hj
        have hjm : j ≤ m := by rw [mem_range] at hj; omega
        have hne := hW j hjm
        rw [map_sub] at hne
        rw [mem_union]
        by_cases hV : coeff j V = 0
        · left
          rw [mem_filter]
          refine ⟨hj, fun h0 => hne ?_⟩
          rw [h0, hV, sub_zero]
        · right
          rw [mem_filter]
          exact ⟨hj, hV⟩
    _ ≤ _ := card_union_le _ _
  exact h1.trans (Nat.add_le_add_right (cnt_mul_le G H m) _)

omit [DecidableEq R] in
theorem coeff_zero_one_sub_X_mul (W : R⟦X⟧) : coeff 0 ((1 - X) * W) = coeff 0 W := by
  simp [sub_mul]

omit [DecidableEq R] in
theorem coeff_succ_one_sub_X_mul (W : R⟦X⟧) (n : ℕ) :
    coeff (n + 1) ((1 - X) * W) = coeff (n + 1) W - coeff n W := by
  simp [sub_mul, coeff_succ_X_mul]

theorem cnt_map_le {S : Type*} [CommRing S] [DecidableEq S] (f : R →+* S) (F : R⟦X⟧) (N : ℕ) :
    cnt (map f F) N ≤ cnt F N := by
  unfold cnt
  apply card_le_card
  intro j hj
  rw [mem_filter] at hj ⊢
  refine ⟨hj.1, fun h0 => hj.2 ?_⟩
  rw [coeff_map, h0, map_zero]

theorem cnt_le_of_imp {S : Type*} [CommRing S] [DecidableEq S] {F : R⟦X⟧} {G : S⟦X⟧}
    (h : ∀ j, coeff j F ≠ 0 → coeff j G ≠ 0) (N : ℕ) : cnt F N ≤ cnt G N := by
  unfold cnt
  apply card_le_card
  intro j hj
  rw [mem_filter] at hj ⊢
  exact ⟨hj.1, h j hj.2⟩

omit [DecidableEq R] in
theorem rescale_C' (a c : R) : rescale a (C c) = C c := by
  ext n
  rw [coeff_rescale, coeff_C]
  split_ifs with h
  · rw [h, pow_zero, one_mul]
  · rw [mul_zero]

end General

/-! ## Frobenius on `(ZMod p)⟦X⟧` -/

section Frob

variable (p : ℕ) [hp : Fact p.Prime]

instance charP_powerSeries : CharP (ZMod p)⟦X⟧ p :=
  charP_of_injective_ringHom (C_injective (R := ZMod p)) p

theorem frob_split (F : (ZMod p)⟦X⟧) (n : ℕ) :
    coeff n (F ^ p) = coeff n (∑ i ∈ range (n + 1), C (coeff i F) * X ^ (i * p)) := by
  set T : (ZMod p)⟦X⟧ := ∑ i ∈ range (n + 1), C (coeff i F) * X ^ i with hT
  have hdiv : X ^ (n + 1) ∣ F - T := by
    rw [X_pow_dvd_iff]
    intro k hk
    rw [map_sub, hT, map_sum]
    simp only [coeff_C_mul_X_pow]
    rw [Finset.sum_ite_eq, if_pos (mem_range.mpr hk), sub_self]
  obtain ⟨B, hB⟩ := hdiv
  have hF : F = T + X ^ (n + 1) * B := by rw [← hB]; ring
  have hlt : ¬ (n + 1) * p ≤ n := by
    have := Nat.le_mul_of_pos_right (n + 1) hp.out.pos
    omega
  conv_lhs => rw [hF]
  rw [add_pow_char, mul_pow, ← pow_mul, map_add, coeff_X_pow_mul', if_neg hlt, add_zero,
    hT, sum_pow_char]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  rw [mul_pow, ← map_pow, ZMod.pow_card, ← pow_mul]

theorem coeff_frob_mul (F : (ZMod p)⟦X⟧) (i : ℕ) : coeff (i * p) (F ^ p) = coeff i F := by
  rw [frob_split, map_sum]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_eq_single i]
  · simp
  · intro k _ hk
    rw [if_neg]
    intro h
    exact hk (Nat.eq_of_mul_eq_mul_right hp.out.pos h).symm
  · intro hi
    exfalso
    apply hi
    rw [mem_range]
    have := Nat.le_mul_of_pos_right i hp.out.pos
    omega

theorem coeff_frob_of_not_dvd (F : (ZMod p)⟦X⟧) {n : ℕ} (hn : ¬ p ∣ n) :
    coeff n (F ^ p) = 0 := by
  rw [frob_split, map_sum]
  simp only [coeff_C_mul_X_pow]
  apply Finset.sum_eq_zero
  intro k _
  rw [if_neg]
  intro h
  exact hn ⟨k, h.trans (mul_comm k p)⟩

end Frob

/-! ## The canonical lift over `ZMod (p^2)` -/

section Lift

variable (p : ℕ) [hp : Fact p.Prime]

instance neZero_sq : NeZero (p ^ 2) := ⟨pow_ne_zero 2 hp.out.ne_zero⟩

/-- Reduction `ZMod (p^2) → ZMod p`. -/
def red : ZMod (p ^ 2) →+* ZMod p := ZMod.castHom (dvd_pow_self p two_ne_zero) (ZMod p)

theorem red_natCast (n : ℕ) : red p (n : ZMod (p ^ 2)) = n := map_natCast _ n

theorem red_val (c : ZMod (p ^ 2)) : red p c = (c.val : ZMod p) := by
  rw [← red_natCast, ZMod.natCast_zmod_val]

theorem eq_p_mul_of_red_eq_zero {c : ZMod (p ^ 2)} (hc : red p c = 0) :
    c = (p : ZMod (p ^ 2)) * ((c.val / p : ℕ) : ZMod (p ^ 2)) := by
  rw [red_val, ZMod.natCast_eq_zero_iff] at hc
  rw [← Nat.cast_mul, Nat.mul_div_cancel' hc, ZMod.natCast_zmod_val]

/-- `t_j = [z^j] (A/(1-z)) mod p`. -/
noncomputable def tseq (A : (ZMod (p ^ 2))⟦X⟧) (j : ℕ) : ZMod p :=
  ∑ i ∈ range (j + 1), red p (coeff i A)

/-- The canonical lift `H_j ∈ {0, …, p-1}` of `t_j`. -/
noncomputable def liftH (A : (ZMod (p ^ 2))⟦X⟧) : (ZMod (p ^ 2))⟦X⟧ :=
  PowerSeries.mk fun j => ((tseq p A j).val : ZMod (p ^ 2))

theorem tseq_zero (A : (ZMod (p ^ 2))⟦X⟧) : tseq p A 0 = red p (coeff 0 A) := by
  rw [tseq, sum_range_one]

theorem tseq_succ (A : (ZMod (p ^ 2))⟦X⟧) (j : ℕ) :
    tseq p A (j + 1) = tseq p A j + red p (coeff (j + 1) A) := by
  rw [tseq, sum_range_succ]
  rfl

theorem red_coeff_liftH (A : (ZMod (p ^ 2))⟦X⟧) (j : ℕ) :
    red p (coeff j (liftH p A)) = tseq p A j := by
  rw [liftH, coeff_mk, red_natCast, ZMod.natCast_zmod_val]

/-- `dH ≡ A (mod p)` coefficientwise. -/
theorem red_coeff_dH (A : (ZMod (p ^ 2))⟦X⟧) (j : ℕ) :
    red p (coeff j ((1 - X) * liftH p A)) = red p (coeff j A) := by
  cases j with
  | zero => rw [coeff_zero_one_sub_X_mul, red_coeff_liftH, tseq_zero]
  | succ j =>
    rw [coeff_succ_one_sub_X_mul, map_sub, red_coeff_liftH, red_coeff_liftH, tseq_succ]
    ring

/-- `supp(dH) ⊆ supp(A)`: a zero increment leaves the representative unchanged. -/
theorem coeff_dH_eq_zero (A : (ZMod (p ^ 2))⟦X⟧) {j : ℕ} (hA : coeff j A = 0) :
    coeff j ((1 - X) * liftH p A) = 0 := by
  cases j with
  | zero =>
    rw [coeff_zero_one_sub_X_mul, liftH, coeff_mk, tseq_zero, hA, map_zero, ZMod.val_zero,
      Nat.cast_zero]
  | succ j =>
    rw [coeff_succ_one_sub_X_mul, liftH, coeff_mk, coeff_mk, tseq_succ, hA, map_zero, add_zero,
      sub_self]

/-- `A - dH = p E` in `(ZMod (p^2))⟦X⟧`. -/
theorem A_sub_dH (A : (ZMod (p ^ 2))⟦X⟧) :
    ∃ E : (ZMod (p ^ 2))⟦X⟧, A - (1 - X) * liftH p A = (p : (ZMod (p ^ 2))⟦X⟧) * E := by
  refine ⟨PowerSeries.mk fun j =>
    (((coeff j (A - (1 - X) * liftH p A)).val / p : ℕ) : ZMod (p ^ 2)), ?_⟩
  ext j
  rw [← map_natCast (C (R := ZMod (p ^ 2))) p, coeff_C_mul, coeff_mk]
  apply eq_p_mul_of_red_eq_zero
  rw [map_sub, map_sub, red_coeff_dH, sub_self]

omit hp in
theorem p_sq_eq_zero : ((p : (ZMod (p ^ 2))⟦X⟧)) ^ 2 = 0 := by
  rw [← Nat.cast_pow, ← map_natCast (C (R := ZMod (p ^ 2))), ZMod.natCast_self, map_zero]

/-- Inequality (3) of the note: `m + 1 ≤ s_m h_m + u_m`. -/
theorem step3 (A V : (ZMod (p ^ 2))⟦X⟧) (D : ZMod (p ^ 2)) (hD : D ≠ 0)
    (hAD : A ^ 2 - C D = (1 - X) * V) (m : ℕ) :
    m + 1 ≤ cnt A m * cnt (liftH p A) m + cnt V m := by
  obtain ⟨E, hE⟩ := A_sub_dH p A
  have hW := lifted_square (p_sq_eq_zero p) hAD hE
  have hcoeff := coeff_eq_of_C_eq_one_sub_X_mul hW
  have hcov := cover_bound (R := ZMod (p ^ 2)) (G := 2 * A - (1 - X) * liftH p A) (H := liftH p A) (V := V)
    (m := m) (fun j _ => by rw [hcoeff j]; exact hD)
  refine hcov.trans (Nat.add_le_add_right (Nat.mul_le_mul_right _ ?_) _)
  unfold cnt
  apply card_le_card
  intro j hj
  rw [mem_filter] at hj ⊢
  refine ⟨hj.1, fun hA => hj.2 ?_⟩
  rw [map_sub, coeff_dH_eq_zero p A hA, sub_zero, two_mul, map_add, hA, add_zero]

/-- Inequality (2) of the note, with the tuple count `s_N^(p-2)` in place of the multiset
count: `p h_m ≤ s_N^(p-2) u_N`. -/
theorem step2 (A V : (ZMod (p ^ 2))⟦X⟧) (D : ZMod (p ^ 2)) (hDp : red p D = 0)
    (hAD : A ^ 2 - C D = (1 - X) * V) {m N : ℕ} (hmN : p * (m + 1) ≤ N + 1) :
    p * cnt (liftH p A) m ≤ cnt A N ^ (p - 2) * cnt V N := by
  set A' := map (red p) A with hA'
  set V' := map (red p) V with hV'
  have h2 : A' ^ 2 = (1 - X) * V' := by
    have := congrArg (map (red p)) hAD
    rw [map_sub, map_pow, map_C, hDp, map_zero, sub_zero, map_mul, map_sub, map_one,
      map_X] at this
    exact this
  set P := A' ^ (p - 2) * V' with hPdef
  have hP : A' ^ p = (1 - X) * P := by
    have e : A' ^ p = A' ^ (p - 2) * A' ^ 2 := by
      rw [← pow_add, Nat.sub_add_cancel hp.out.two_le]
    rw [e, h2, hPdef]
    ring
  have h0 : coeff 0 P = coeff 0 (A' ^ p) := by rw [hP, coeff_zero_one_sub_X_mul]
  have hrec : ∀ n, coeff (n + 1) P = coeff n P + coeff (n + 1) (A' ^ p) := by
    intro n
    rw [hP, coeff_succ_one_sub_X_mul]
    ring
  have hfrob : ∀ i, coeff (p * i) (A' ^ p) = red p (coeff i A) := by
    intro i
    rw [mul_comm, coeff_frob_mul, hA', coeff_map]
  -- P_{pj+r} = t_j for r < p
  have hinner : ∀ j, coeff (p * j) P = tseq p A j →
      ∀ r, r < p → coeff (p * j + r) P = tseq p A j := by
    intro j hj r
    induction r with
    | zero => intro _; simpa using hj
    | succ r ih =>
      intro hr
      rw [← Nat.add_assoc, hrec, ih (by omega), coeff_frob_of_not_dvd, add_zero]
      intro hd
      have hd' : p ∣ r + 1 := (Nat.dvd_add_right (dvd_mul_right p j)).mp (by
        rw [Nat.add_assoc] at hd; exact hd)
      have := Nat.le_of_dvd (Nat.succ_pos r) hd'
      omega
  have hbase : ∀ j, coeff (p * j) P = tseq p A j := by
    intro j
    induction j with
    | zero =>
      rw [Nat.mul_zero, h0, tseq_zero, ← hfrob 0, Nat.mul_zero]
    | succ j ih =>
      have e : p * (j + 1) = (p * j + (p - 1)) + 1 := by
        rw [Nat.mul_succ]
        have := hp.out.two_le
        generalize p * j = x
        omega
      have hlast := hinner j ih (p - 1) (by have := hp.out.two_le; omega)
      rw [e, hrec, hlast, ← e, hfrob, tseq_succ]
  have hclaim : ∀ j r, r < p → coeff (p * j + r) P = tseq p A j :=
    fun j r hr => hinner j (hbase j) r hr
  -- counting
  set S := (range (m + 1)).filter (fun j => tseq p A j ≠ 0) with hS
  have hHS : cnt (liftH p A) m ≤ S.card := by
    unfold cnt
    apply card_le_card
    intro j hj
    rw [mem_filter] at hj ⊢
    refine ⟨hj.1, fun ht => hj.2 ?_⟩
    rw [liftH, coeff_mk, ht, ZMod.val_zero, Nat.cast_zero]
  have hinj : Set.InjOn (fun x : ℕ × ℕ => p * x.1 + x.2) ↑(S ×ˢ range p) := by
    intro x hx y hy hxy
    rw [mem_coe, mem_product, mem_range] at hx hy
    simp only at hxy
    have hx1 : (p * x.1 + x.2) / p = x.1 := by
      rw [Nat.mul_add_div hp.out.pos, Nat.div_eq_of_lt hx.2, Nat.add_zero]
    have hy1 : (p * y.1 + y.2) / p = y.1 := by
      rw [Nat.mul_add_div hp.out.pos, Nat.div_eq_of_lt hy.2, Nat.add_zero]
    have h1 : x.1 = y.1 := by rw [← hx1, ← hy1, hxy]
    have h2 : x.2 = y.2 := by rw [h1] at hxy; omega
    exact Prod.ext h1 h2
  have hcount : S.card * p ≤ cnt P N := by
    calc S.card * p = (S ×ˢ range p).card := by rw [card_product, card_range]
    _ = ((S ×ˢ range p).image (fun x : ℕ × ℕ => p * x.1 + x.2)).card :=
        (card_image_of_injOn hinj).symm
    _ ≤ cnt P N := by
        unfold cnt
        apply card_le_card
        intro n hn
        rw [mem_image] at hn
        obtain ⟨⟨j, r⟩, hjr, rfl⟩ := hn
        rw [mem_product, hS, mem_filter, mem_range, mem_range] at hjr
        rw [mem_filter, mem_range]
        refine ⟨?_, ?_⟩
        · show p * j + r < N + 1
          have h1 : p * (j + 1) ≤ p * (m + 1) := Nat.mul_le_mul_left p (by omega)
          have h2 : p * (j + 1) = p * j + p := Nat.mul_succ p j
          have := hjr.2
          omega
        · show coeff (p * j + r) P ≠ 0
          rw [hclaim j r hjr.2]
          exact hjr.1.2
  have hPcnt : cnt P N ≤ cnt A N ^ (p - 2) * cnt V N :=
    (cnt_pow_mul_le A' V' N (p - 2)).trans
      (Nat.mul_le_mul (Nat.pow_le_pow_left (cnt_map_le _ _ _) _) (cnt_map_le _ _ _))
  calc p * cnt (liftH p A) m ≤ p * S.card := Nat.mul_le_mul_left p hHS
  _ = S.card * p := Nat.mul_comm _ _
  _ ≤ cnt P N := hcount
  _ ≤ _ := hPcnt

/-- **Finite support bound (1)**, tuple form. Let `p` be prime, `A V` formal series over
`ZMod (p^2)`, and `D ∈ ZMod (p^2)` with `p ∣ D` and `p² ∤ D` (i.e. `red D = 0`, `D ≠ 0`).
If `A² - D = (1 - z) V` and `p (m + 1) ≤ N + 1`, then
`p (m + 1) ≤ p u_m + s_m s_N^(p-2) u_N`. -/
theorem finite_support_bound (A V : (ZMod (p ^ 2))⟦X⟧) (D : ZMod (p ^ 2))
    (hD0 : D ≠ 0) (hDp : red p D = 0)
    (hAD : A ^ 2 - C D = (1 - X) * V) {m N : ℕ} (hmN : p * (m + 1) ≤ N + 1) :
    p * (m + 1) ≤ p * cnt V m + cnt A m * (cnt A N ^ (p - 2) * cnt V N) := by
  have h3 := step3 p A V D hD0 hAD m
  have h2 := step2 p A V D hDp hAD hmN
  calc p * (m + 1) ≤ p * (cnt A m * cnt (liftH p A) m + cnt V m) := Nat.mul_le_mul_left p h3
  _ = p * cnt V m + cnt A m * (p * cnt (liftH p A) m) := by ring
  _ ≤ _ := Nat.add_le_add_left (Nat.mul_le_mul_left _ h2) _

/-- **Finite support bound (1) for integer series**, tuple form. Let `p` be prime, `b` prime
to `p`, `D ∈ ℤ` with `p ∣ D`, `p² ∤ D`, and `Y, U ∈ ℤ[[z]]` with `Y² - D = (1 - b z) U`.
With `s_n = #{j ≤ n : Y_j ≠ 0}` and `u_n = #{j ≤ n : U_j ≢ 0 (mod p²)}`, if
`p (m + 1) ≤ N + 1` then `p (m + 1) ≤ p u_m + s_m s_N^(p-2) u_N`. -/
theorem finite_support_bound_int (Y U : ℤ⟦X⟧) (D : ℤ) (b : ℕ) (hb : Nat.Coprime b p)
    (hpD : (p : ℤ) ∣ D) (hp2D : ¬ (p : ℤ) ^ 2 ∣ D)
    (hYU : Y ^ 2 - C D = (1 - C (b : ℤ) * X) * U) {m N : ℕ} (hmN : p * (m + 1) ≤ N + 1) :
    p * (m + 1) ≤ p * cnt (map (Int.castRingHom (ZMod (p ^ 2))) U) m +
      cnt Y m * (cnt Y N ^ (p - 2) * cnt (map (Int.castRingHom (ZMod (p ^ 2))) U) N) := by
  have hba : ((b : ℕ) : ZMod (p ^ 2)) * ((b : ℕ) : ZMod (p ^ 2))⁻¹ = 1 :=
    ZMod.coe_mul_inv_eq_one b (Nat.Coprime.pow_right 2 hb)
  have hAD : (rescale ((b : ℕ) : ZMod (p ^ 2))⁻¹ (map (Int.castRingHom (ZMod (p ^ 2))) Y)) ^ 2
      - C ((D : ZMod (p ^ 2))) =
      (1 - X) * rescale ((b : ℕ) : ZMod (p ^ 2))⁻¹ (map (Int.castRingHom (ZMod (p ^ 2))) U) := by
    have h := congrArg
      (fun F => rescale ((b : ℕ) : ZMod (p ^ 2))⁻¹ (map (Int.castRingHom (ZMod (p ^ 2))) F)) hYU
    simp only [map_sub, map_pow, map_mul, map_one, PowerSeries.map_C, PowerSeries.map_X,
      rescale_X, rescale_C'] at h
    have key : C ((Int.castRingHom (ZMod (p ^ 2))) (b : ℤ)) *
        (C ((b : ℕ) : ZMod (p ^ 2))⁻¹ * X) = (X : (ZMod (p ^ 2))⟦X⟧) := by
      rw [← mul_assoc, ← map_mul, map_natCast, hba, map_one, one_mul]
    rw [key] at h
    exact h
  have hD0 : ((D : ZMod (p ^ 2))) ≠ 0 := by
    intro h
    rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at h
    push_cast at h
    exact hp2D h
  have hDp : red p ((D : ZMod (p ^ 2))) = 0 := by
    rw [map_intCast, ZMod.intCast_zmod_eq_zero_iff_dvd]
    exact hpD
  have hmain := finite_support_bound p _ _ _ hD0 hDp hAD hmN
  have hA : ∀ n, cnt (rescale ((b : ℕ) : ZMod (p ^ 2))⁻¹
      (map (Int.castRingHom (ZMod (p ^ 2))) Y)) n ≤ cnt Y n := by
    intro n
    refine cnt_le_of_imp (fun j hj h0 => hj ?_) n
    rw [coeff_rescale, coeff_map, h0, map_zero, mul_zero]
  have hV : ∀ n, cnt (rescale ((b : ℕ) : ZMod (p ^ 2))⁻¹
      (map (Int.castRingHom (ZMod (p ^ 2))) U)) n ≤
      cnt (map (Int.castRingHom (ZMod (p ^ 2))) U) n := by
    intro n
    refine cnt_le_of_imp (fun j hj h0 => hj ?_) n
    rw [coeff_rescale, h0, mul_zero]
  exact hmain.trans (Nat.add_le_add (Nat.mul_le_mul_left p (hV m))
    (Nat.mul_le_mul (hA m) (Nat.mul_le_mul (Nat.pow_le_pow_left (hA N) _) (hV N))))

end Lift

end Ramification

#print axioms Ramification.lifted_square
#print axioms Ramification.step3
#print axioms Ramification.step2
#print axioms Ramification.finite_support_bound
#print axioms Ramification.finite_support_bound_int
