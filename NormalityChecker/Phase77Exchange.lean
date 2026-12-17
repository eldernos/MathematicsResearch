module

public import NormalityChecker.Phase76Pool

@[expose] public section

open NormalityChecker

/-! Exchangeability and subpool bounds for ordered menu injections.

Part A is pure combinatorics over an arbitrary color alphabet `α`, menu `β` and
label type `ι` (with `r = card ι`).  A draw is a word `ω : ι → β`; its sampled
colors are `col ∘ ω`.  For every exchangeable weight `μ` (`μ (ω ∘ g) = μ ω` for all
permutations `g`), in particular the uniform law on injections, the all-match event
`col ∘ ω = w` has exact mass `|Stab w| / r!` inside the class of draws whose
sampled color multiset is that of `w` (`Stab w` = label permutations fixing `w`;
its order is the product of multiplicity factorials, not formalized here), and at
most `1 / choose r 2` once no color has multiplicity `r-1` or `r`, proved directly by
a union-of-color-classes injection.

Part B generalizes the Phase 76 pool valuation step from frequencies `h ≤ R²` to every
frequency `h < p^R` (so `h·|d| ≤ 2R²` is covered) and proves the restricted-indicator
second moment with the full remaining pool as denominator. -/
namespace NormalityChecker.Phase77Exchange
open Finset Equiv Phase75Cancel Phase75Gram Phase75Bridge Phase76Pool
open scoped ComplexConjugate Nat

/-! ### Part A: multinomial bounds -/

theorem choose_two_le {r s : ℕ} (h2 : 2 ≤ s) (hs : s + 2 ≤ r) :
    r.choose 2 ≤ r.choose s := by
  have up : ∀ k, 2 ≤ k → k ≤ r / 2 → r.choose 2 ≤ r.choose k := by
    intro k hk
    induction k, hk using Nat.le_induction with
    | base => exact fun _ => le_rfl
    | succ k hk ih =>
      intro hkr
      exact (ih (by omega)).trans (Nat.choose_le_succ_of_lt_half_left (by omega))
  rcases le_or_gt s (r / 2) with h | h
  · exact up s h2 h
  · rw [← Nat.choose_symm (by omega : s ≤ r)]
    exact up (r - s) (by omega) (by omega)

/-- Any union `U` of colors whose total multiplicity lies in `[2, r-2]` forces the
multinomial coefficient to be at least `choose r 2`. -/
theorem union_factorial {α : Type*} [DecidableEq α] (C U : Finset α) (f : α → ℕ)
    (hU : U ⊆ C) (h2 : 2 ≤ ∑ c ∈ U, f c) (hs : ∑ c ∈ U, f c + 2 ≤ ∑ c ∈ C, f c) :
    (∑ c ∈ C, f c).choose 2 * ∏ c ∈ C, (f c)! ≤ (∑ c ∈ C, f c)! := by
  have hsplit : ∑ c ∈ C \ U, f c + ∑ c ∈ U, f c = ∑ c ∈ C, f c := sum_sdiff hU
  have hp : (∏ c ∈ C \ U, (f c)!) * ∏ c ∈ U, (f c)! = ∏ c ∈ C, (f c)! := prod_sdiff hU
  have d1 := Nat.le_of_dvd (Nat.factorial_pos _) (Nat.prod_factorial_dvd_factorial_sum U f)
  have d2 := Nat.le_of_dvd (Nat.factorial_pos _)
    (Nat.prod_factorial_dvd_factorial_sum (C \ U) f)
  have hrs : ∑ c ∈ C \ U, f c = ∑ c ∈ C, f c - ∑ c ∈ U, f c := by omega
  rw [hrs] at d2
  have key := Nat.choose_mul_factorial_mul_factorial
    (n := ∑ c ∈ C, f c) (k := ∑ c ∈ U, f c) (by omega)
  calc (∑ c ∈ C, f c).choose 2 * ∏ c ∈ C, (f c)!
      ≤ (∑ c ∈ C, f c).choose (∑ c ∈ U, f c) *
          ((∑ c ∈ U, f c)! * (∑ c ∈ C, f c - ∑ c ∈ U, f c)!) := by
        rw [← hp, mul_comm (∏ c ∈ C \ U, (f c)!)]
        exact Nat.mul_le_mul (choose_two_le h2 hs) (Nat.mul_le_mul d1 d2)
    _ = (∑ c ∈ C, f c)! := by rw [← key, mul_assoc]

/-- No color with multiplicity `r-1` or `r` gives `choose r 2 · ∏ n_c! ≤ r!`. -/
theorem classes_factorial {α : Type*} [DecidableEq α] (C : Finset α) (f : α → ℕ)
    (hf : ∀ c ∈ C, f c + 2 ≤ ∑ c ∈ C, f c) :
    (∑ c ∈ C, f c).choose 2 * ∏ c ∈ C, (f c)! ≤ (∑ c ∈ C, f c)! := by
  by_cases h : ∃ c ∈ C, 2 ≤ f c
  · obtain ⟨c, hc, h2⟩ := h
    exact union_factorial C {c} f (singleton_subset_iff.mpr hc) (by simpa using h2)
      (by simpa using hf c hc)
  · simp only [not_exists, not_and, not_le] at h
    have h1 : ∏ c ∈ C, (f c)! = 1 := prod_eq_one fun c hc => by
      obtain h0 | h0 : f c = 0 ∨ f c = 1 := by have := h c hc; omega
      · rw [h0]; rfl
      · rw [h0]; rfl
    rw [h1, mul_one]
    rcases lt_or_ge (∑ c ∈ C, f c) 2 with hr | hr
    · rw [Nat.choose_eq_zero_of_lt hr]; exact Nat.zero_le _
    · have := Nat.choose_mul_factorial_mul_factorial hr
      calc (∑ c ∈ C, f c).choose 2
          ≤ (∑ c ∈ C, f c).choose 2 * 2 ! * (∑ c ∈ C, f c - 2)! := by
            rw [mul_assoc]; exact Nat.le_mul_of_pos_right _ (by positivity)
        _ = _ := this

/-! ### Part A: exchangeable draws -/

section Exchange
variable {ι β α : Type*} [Fintype ι] [DecidableEq ι] [Fintype β] [DecidableEq β]
  [DecidableEq α]

/-- Permutations of the labels fixing a color word. -/
def stab (w : ι → α) : Finset (Perm ι) := univ.filter fun g => w ∘ g = w

/-- Multiplicity of color `c` in the word `w`. -/
def mult (w : ι → α) (c : α) : ℕ := (univ.filter fun i => w i = c).card

/-- Draws whose sampled color multiset equals that of `w`. -/
def sameColors (col : β → α) (w : ι → α) : Finset (ι → β) :=
  univ.filter fun ω => ∃ g : Perm ι, col ∘ ω ∘ g = w

/-- Draws whose sampled colors match `w` at every label. -/
def allMatch (col : β → α) (w : ι → α) : Finset (ι → β) :=
  univ.filter fun ω => col ∘ ω = w

omit [Fintype β] [DecidableEq β] in
theorem fiber_card (col : β → α) (w : ι → α) (ω : ι → β)
    (hω : ∃ g : Perm ι, col ∘ ω ∘ g = w) :
    (univ.filter fun g : Perm ι => col ∘ ω ∘ g = w).card = (stab w).card := by
  obtain ⟨g0, h0⟩ := hω
  apply card_bij' (fun g _ => g0⁻¹ * g) (fun g _ => g0 * g)
  · intro g hg
    simp only [stab, mem_filter, mem_univ, true_and] at hg ⊢
    funext i
    have e1 := congrFun hg i
    have e2 := congrFun h0 (g0⁻¹ (g i))
    simp only [Function.comp_apply] at e1 e2
    rw [show g0 (g0⁻¹ (g i)) = g i by simp] at e2
    simp only [Function.comp_apply, Perm.coe_mul]
    rw [← e2, e1]
  · intro g hg
    simp only [stab, mem_filter, mem_univ, true_and] at hg ⊢
    funext i
    have e1 := congrFun h0 (g i)
    have e2 := congrFun hg i
    simp only [Function.comp_apply] at e1 e2
    simp only [Function.comp_apply, Perm.coe_mul]
    rw [e1, e2]
  · intro g _; simp
  · intro g _; simp

/-- Exact exchange identity: for every exchangeable weight,
`μ(all match) · r! = μ(same colors) · ∏ mult!` (stabilizer form). -/
theorem exchange_exact (μ : (ι → β) → ℝ) (hμ : ∀ ω (g : Perm ι), μ (ω ∘ g) = μ ω)
    (col : β → α) (w : ι → α) :
    (∑ ω ∈ allMatch col w, μ ω) * (Fintype.card ι)! =
      (∑ ω ∈ sameColors col w, μ ω) * (stab w).card := by
  have count : ∀ ω : ι → β, (∑ g : Perm ι, if col ∘ ω ∘ g = w then μ ω else 0) =
      if ω ∈ sameColors col w then μ ω * (stab w).card else 0 := by
    intro ω
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    split_ifs with h
    · rw [fiber_card col w ω (by simpa [sameColors] using h), mul_comm]
    · have he : (univ.filter fun g : Perm ι => col ∘ ω ∘ g = w) = ∅ := by
        apply filter_false_of_mem
        intro g _ hg
        exact h (by simp only [sameColors, mem_filter, mem_univ, true_and]; exact ⟨g, hg⟩)
      rw [he, card_empty, Nat.cast_zero, zero_mul]
  have shift : ∀ g : Perm ι, (∑ ω : ι → β, if col ∘ ω ∘ g = w then μ ω else 0) =
      ∑ ω ∈ allMatch col w, μ ω := by
    intro g
    rw [allMatch, sum_filter]
    let e : (ι → β) ≃ (ι → β) :=
      ⟨fun ω => ω ∘ g, fun ω => ω ∘ g.symm, fun ω => by funext i; simp,
        fun ω => by funext i; simp⟩
    refine Fintype.sum_equiv e _ _ (fun ω => ?_)
    show _ = (if col ∘ (ω ∘ g) = w then μ (ω ∘ g) else 0)
    rw [hμ]
  calc (∑ ω ∈ allMatch col w, μ ω) * (Fintype.card ι)!
      = ∑ g : Perm ι, ∑ ω : ι → β, if col ∘ ω ∘ g = w then μ ω else 0 := by
        rw [sum_congr rfl fun g _ => shift g, sum_const, card_univ, Fintype.card_perm,
          nsmul_eq_mul, mul_comm]
    _ = ∑ ω : ι → β, ∑ g : Perm ι, if col ∘ ω ∘ g = w then μ ω else 0 := sum_comm
    _ = ∑ ω : ι → β, if ω ∈ sameColors col w then μ ω * (stab w).card else 0 :=
        sum_congr rfl fun ω _ => count ω
    _ = _ := by rw [sum_ite_mem, univ_inter, sum_mul]

theorem stab_pos (w : ι → α) : 0 < (stab w).card :=
  card_pos.mpr ⟨1, by simp [stab]⟩

/-- A permutation carrying a set `Q` onto a set `P` of the same size. -/
theorem exists_perm (P Q : Finset ι) (h : Q.card = P.card) :
    ∃ g : Perm ι, ∀ i, i ∈ Q ↔ g i ∈ P := by
  have e1 : {x // x ∈ Q} ≃ {x // x ∈ P} :=
    Fintype.equivOfCardEq (by simp only [Fintype.card_coe, h])
  have e2 : {x // x ∉ Q} ≃ {x // x ∉ P} :=
    Fintype.equivOfCardEq (by simp only [Fintype.card_subtype_compl, Fintype.card_coe, h])
  refine ⟨Equiv.subtypeCongr e1 e2, fun i => ?_⟩
  by_cases hi : i ∈ Q
  · have he : Equiv.subtypeCongr e1 e2 i = e1 ⟨i, hi⟩ := by simp [Equiv.subtypeCongr, hi]
    rw [he]; exact iff_of_true hi (e1 ⟨i, hi⟩).2
  · have he : Equiv.subtypeCongr e1 e2 i = e2 ⟨i, hi⟩ := by simp [Equiv.subtypeCongr, hi]
    rw [he]; exact iff_of_false hi (e2 ⟨i, hi⟩).2

/-- Selected carrier of `Q` onto `P`. -/
noncomputable def carrier (P Q : Finset ι) : Perm ι :=
  if h : Q.card = P.card then Classical.choose (exists_perm P Q h) else 1

theorem carrier_spec {P Q : Finset ι} (h : Q.card = P.card) (i : ι) :
    i ∈ Q ↔ carrier P Q i ∈ P := by
  simp only [carrier, h, ↓reduceDIte]; exact Classical.choose_spec (exists_perm P Q h) i

/-- Union-of-color-classes bound: if the label set `P` is a union of color classes of
`w`, then every all-match draw yields `choose r |P|` distinct same-color draws, so
`μ(all match) · choose r |P| ≤ μ(same colors)`. -/
theorem saturated_bound (μ : (ι → β) → ℝ) (hμ : ∀ ω (g : Perm ι), μ (ω ∘ g) = μ ω)
    (hμ0 : ∀ ω, 0 ≤ μ ω) (col : β → α) (w : ι → α) (P : Finset ι)
    (hsat : ∀ i ∈ P, ∀ j, w j = w i → j ∈ P) :
    (∑ ω ∈ allMatch col w, μ ω) * (Fintype.card ι).choose P.card ≤
      ∑ ω ∈ sameColors col w, μ ω := by
  classical
  let Qs := (univ : Finset ι).powersetCard P.card
  let F : (ι → β) × Finset ι → (ι → β) := fun x => x.1 ∘ carrier P x.2
  have memP : ∀ j, j ∈ P ↔ ∃ q ∈ P, w j = w q :=
    fun j => ⟨fun hj => ⟨j, hj, rfl⟩, fun ⟨q, hq, e⟩ => hsat q hq j e⟩
  have hinj : Set.InjOn F ↑(allMatch col w ×ˢ Qs) := by
    rintro ⟨τ, Q⟩ hx ⟨τ', Q'⟩ hx' he
    simp only [coe_product, Set.mem_prod, mem_coe, allMatch, mem_filter, mem_univ, true_and,
      Qs, mem_powersetCard, subset_univ] at hx hx'
    have hQ : Q = Q' := by
      ext i
      rw [carrier_spec hx.2 i, carrier_spec hx'.2 i, memP, memP]
      have e := congrFun he i
      simp only [F, Function.comp_apply] at e
      have c1 := congrFun hx.1 (carrier P Q i)
      have c2 := congrFun hx'.1 (carrier P Q' i)
      simp only [Function.comp_apply] at c1 c2
      rw [← c1, ← c2, e]
    subst hQ
    refine Prod.ext ?_ rfl
    funext i
    have e := congrFun he ((carrier P Q).symm i)
    simpa [F] using e
  have hmaps : ∀ x ∈ allMatch col w ×ˢ Qs, F x ∈ sameColors col w := by
    rintro ⟨τ, Q⟩ hx
    simp only [mem_product, allMatch, mem_filter, mem_univ, true_and] at hx
    simp only [sameColors, mem_filter, mem_univ, true_and, F]
    refine ⟨(carrier P Q).symm, ?_⟩
    funext i
    simp [← hx.1]
  calc (∑ ω ∈ allMatch col w, μ ω) * (Fintype.card ι).choose P.card
      = ∑ x ∈ allMatch col w ×ˢ Qs, μ (F x) := by
        rw [sum_product, ← card_univ, ← card_powersetCard, sum_mul]
        refine sum_congr rfl fun τ _ => ?_
        simp only [F, hμ, sum_const, nsmul_eq_mul, mul_comm]
        rfl
    _ = ∑ ω ∈ (allMatch col w ×ˢ Qs).image F, μ ω := (sum_image hinj).symm
    _ ≤ ∑ ω ∈ sameColors col w, μ ω :=
        sum_le_sum_of_subset_of_nonneg
          (fun ω hω => by
            obtain ⟨x, hx, rfl⟩ := mem_image.mp hω
            exact hmaps x hx)
          (fun ω _ _ => hμ0 ω)

/-- If no color has multiplicity `r-1` or `r`, some union of color classes `P`
has `choose r 2 ≤ choose r |P|` (a class of size in `[2, r-2]`, or two singleton
classes). -/
theorem saturated_exists (w : ι → α) (hw : ∀ i, mult w (w i) + 2 ≤ Fintype.card ι) :
    ∃ P : Finset ι, (∀ i ∈ P, ∀ j, w j = w i → j ∈ P) ∧
      (Fintype.card ι).choose 2 ≤ (Fintype.card ι).choose P.card := by
  by_cases hbig : ∃ i, 2 ≤ mult w (w i)
  · obtain ⟨i, hi⟩ := hbig
    refine ⟨univ.filter fun j => w j = w i, ?_, choose_two_le hi (hw i)⟩
    intro a ha j hj
    simp only [mem_filter, mem_univ, true_and] at ha ⊢
    exact hj.trans ha
  simp only [not_exists, not_le] at hbig
  have one : ∀ i j, w j = w i → j = i := by
    intro i j hj
    have h1 : (univ.filter fun l => w l = w i).card ≤ 1 := by
      have := hbig i; unfold mult at this; omega
    exact card_le_one.mp h1 j (by simp [hj]) i (by simp)
  rcases lt_or_ge (Fintype.card ι) 2 with hr | hr
  · refine ⟨∅, by simp, ?_⟩
    rw [Nat.choose_eq_zero_of_lt hr]; exact Nat.zero_le _
  obtain ⟨i, j, hij⟩ := Fintype.exists_pair_of_one_lt_card (by omega : 1 < Fintype.card ι)
  refine ⟨{i, j}, ?_, by rw [card_pair hij]⟩
  intro a ha l hl
  simp only [mem_insert, mem_singleton] at ha ⊢
  rcases ha with rfl | rfl
  · exact Or.inl (one _ _ hl)
  · exact Or.inr (one _ _ hl)

/-- All-match bound inside the class of the required multiset. -/
theorem allMatch_le (μ : (ι → β) → ℝ) (hμ : ∀ ω (g : Perm ι), μ (ω ∘ g) = μ ω)
    (hμ0 : ∀ ω, 0 ≤ μ ω) (col : β → α) (w : ι → α)
    (hw : ∀ i, mult w (w i) + 2 ≤ Fintype.card ι) :
    (∑ ω ∈ allMatch col w, μ ω) * (Fintype.card ι).choose 2 ≤
      ∑ ω ∈ sameColors col w, μ ω := by
  obtain ⟨P, hsat, hc⟩ := saturated_exists w hw
  have hA : 0 ≤ ∑ ω ∈ allMatch col w, μ ω := sum_nonneg fun ω _ => hμ0 ω
  refine le_trans ?_ (saturated_bound μ hμ hμ0 col w P hsat)
  gcongr

omit [DecidableEq ι] in
theorem mult_comp (w : ι → α) (g : Perm ι) (c : α) : mult (w ∘ g) c = mult w c :=
  card_bij' (fun i _ => g i) (fun i _ => g.symm i) (by simp) (by simp) (by simp) (by simp)

/-- Conditional form: conditioning on any sampled color multiset `v` with no color of
multiplicity `r-1` or `r`, the all-match event for any required word `w` has
conditional mass at most `1 / choose r 2`. -/
theorem conditional_allMatch (μ : (ι → β) → ℝ) (hμ : ∀ ω (g : Perm ι), μ (ω ∘ g) = μ ω)
    (hμ0 : ∀ ω, 0 ≤ μ ω) (col : β → α) (w v : ι → α)
    (hv : ∀ i, mult v (v i) + 2 ≤ Fintype.card ι) :
    (∑ ω ∈ allMatch col w ∩ sameColors col v, μ ω) * (Fintype.card ι).choose 2 ≤
      ∑ ω ∈ sameColors col v, μ ω := by
  by_cases hne : (allMatch col w ∩ sameColors col v).Nonempty
  · obtain ⟨ω0, hω0⟩ := hne
    simp only [allMatch, sameColors, mem_inter, mem_filter, mem_univ, true_and] at hω0
    obtain ⟨hw0, g0, hg0⟩ := hω0
    have hvw : v = w ∘ g0 := by rw [← hg0, ← hw0]; rfl
    have hsame : sameColors col v = sameColors col w := by
      ext ω
      simp only [sameColors, mem_filter, mem_univ, true_and, hvw]
      constructor
      · rintro ⟨g, hg⟩
        refine ⟨g * g0⁻¹, ?_⟩
        funext i
        have := congrFun hg (g0⁻¹ i)
        simp only [Function.comp_apply] at this
        rw [show g0 (g0⁻¹ i) = i by simp] at this
        simpa [Perm.coe_mul] using this
      · rintro ⟨g, hg⟩
        refine ⟨g * g0, ?_⟩
        funext i
        have := congrFun hg (g0 i)
        simp only [Function.comp_apply] at this
        simpa [Perm.coe_mul] using this
    have hsub : allMatch col w ∩ sameColors col v = allMatch col w := by
      rw [hsame]
      apply inter_eq_left.mpr
      intro ω hω
      simp only [allMatch, sameColors, mem_filter, mem_univ, true_and] at hω ⊢
      exact ⟨1, by simpa using hω⟩
    have hw : ∀ i, mult w (w i) + 2 ≤ Fintype.card ι := by
      intro i
      have h := hv (g0⁻¹ i)
      rw [hvw, mult_comp] at h
      simpa using h
    rw [hsub, hsame]
    exact allMatch_le μ hμ hμ0 col w hw
  · rw [not_nonempty_iff_eq_empty.mp hne, sum_empty, zero_mul]
    exact sum_nonneg fun ω _ => hμ0 ω

omit [DecidableEq ι] [Fintype β] in
/-- Uniform ordered injections are exchangeable. -/
theorem injective_weight (ω : ι → β) (g : Perm ι) :
    (if Function.Injective (ω ∘ g) then (1 : ℝ) else 0) =
      if Function.Injective ω then 1 else 0 := by
  exact if_congr (Equiv.injective_comp g ω) rfl rfl

/-- Counting form for uniform injections of the labels into the menu: among injections
whose sampled color multiset equals that of `v`, the all-match injections for `w`
number at most a `1 / choose r 2` fraction. -/
theorem injection_allMatch (col : β → α) (w v : ι → α)
    (hv : ∀ i, mult v (v i) + 2 ≤ Fintype.card ι) :
    (univ.filter fun ω : ι → β => Function.Injective ω ∧ col ∘ ω = w ∧
        ∃ g : Perm ι, col ∘ ω ∘ g = v).card * (Fintype.card ι).choose 2 ≤
      (univ.filter fun ω : ι → β => Function.Injective ω ∧
        ∃ g : Perm ι, col ∘ ω ∘ g = v).card := by
  have H := conditional_allMatch (fun ω => if Function.Injective ω then (1 : ℝ) else 0)
    injective_weight (fun ω => by split_ifs <;> norm_num) col w v hv
  rw [sum_boole, sum_boole, allMatch, sameColors, ← filter_and,
    filter_filter, filter_filter] at H
  have e1 : (univ.filter fun ω : ι → β => (col ∘ ω = w ∧ ∃ g : Perm ι, col ∘ ω ∘ g = v) ∧
      Function.Injective ω) = univ.filter fun ω : ι → β => Function.Injective ω ∧
        col ∘ ω = w ∧ ∃ g : Perm ι, col ∘ ω ∘ g = v := by
    ext ω; simp only [mem_filter, mem_univ, true_and]; tauto
  have e2 : (univ.filter fun ω : ι → β => (∃ g : Perm ι, col ∘ ω ∘ g = v) ∧
      Function.Injective ω) = univ.filter fun ω : ι → β => Function.Injective ω ∧
        ∃ g : Perm ι, col ∘ ω ∘ g = v := by
    ext ω; simp only [mem_filter, mem_univ, true_and]; tauto
  rw [e1, e2] at H
  exact_mod_cast H

end Exchange

/-! ### Part B: frequencies below `p^R` and the full-denominator moment -/

section Pool
variable {p R b h M L k u v : ℕ}

private theorem val_lt' [Fact p.Prime] {x k : ℕ} (hx : 0 < x) (h : x < p^k) :
    multiplicity p x < k := by
  by_contra! e
  exact (not_le.mpr h) (Nat.le_of_dvd hx ((multiplicity_dvd_iff_le hx.ne').mpr e))

private theorem vmul' (hp : p.Prime) {x y : ℕ} (hx : 0 < x) (hy : 0 < y) :
    multiplicity p (x*y) = multiplicity p x + multiplicity p y :=
  multiplicity_mul hp.prime (Nat.finiteMultiplicity_iff.mpr ⟨hp.ne_one, mul_pos hx hy⟩)

theorem double_square_room (hr : 32 ≤ R) : 2 * R^2 < 2^R := by
  induction R, hr using Nat.le_induction with
  | base => norm_num
  | succ r hr ih => rw [pow_succ 2 r]; nlinarith

theorem freq_room (hp : 2 ≤ p) (hr : 32 ≤ R) (hh : h ≤ 2 * R^2) : h < p^R :=
  hh.trans_lt ((double_square_room hr).trans_le (Nat.pow_le_pow_left hp _))

/-- Phase76Pool.ordered_sq with `h ≤ R²` weakened to `h < p^R`. -/
theorem ordered_val (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R)
    (hb : 1 < b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 0 < h) (hsmall : h < p^R)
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
  rw [vmul' hp (by positivity) hd, vmul' hp (by positivity) hC, vmul' hp (by decide) hh,
    multiplicity_eq_zero_of_not_dvd (hp.coprime_iff_not_dvd.mp hcp),
    multiplicity_eq_zero_of_not_dvd (Nat.not_dvd_of_pos_of_lt (by decide : 0 < 2)
      (by omega : 2 < p)), hde]
  have := val_lt' hh hsmall
  omega

theorem pair_val (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R)
    (hb : 1 < b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 0 < h) (hsmall : h < p^R)
    (hu : Entry p R u) (hv : Entry p R v) (huv : u ≠ v) (hM : p^(16*R) ≤ M) (N : ℕ) :
    ‖∑ n ∈ range N, vector p R b h M u n * (starRingEnd ℂ) (vector p R b h M v n)‖ <
      (p : ℝ)^(12*R) := by
  have aux {i j : ℕ} (hi : Entry p R i) (hj : Entry p R j) (hij : i < j) :
      ‖∑ n ∈ range N, vector p R b h M i n * (starRingEnd ℂ) (vector p R b h M j n)‖ <
        (p : ℝ)^(12*R) := by
    simpa only [mul_sub, E_sub, vector] using
      ordered_val hp hp5 hpR hb hbp h3 hh hsmall hi hj hij hM N
  rcases lt_or_gt_of_ne huv with h | h
  · exact aux hu hv h
  · rw [← Complex.norm_conj, map_sum]
    simpa only [map_mul, starRingEnd_self_apply, mul_comm] using aux hv hu h

theorem menu_val {t s : ℕ} (hp : p.Prime) (hp5 : 5 ≤ p) (hpR : p ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hsmall : h < p^R)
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
  have H := pair_val hp hp5 hpR (by omega) hbp h3 hh hsmall
    (menu_entry hp t ht) (menu_entry hp s hs) hd hM N
  have hp0 := hp.pos
  have hm : 0 < M := lt_of_lt_of_le (by positivity) hM
  rw [div_lt_div_iff₀ (by positivity) (by positivity), one_mul]
  apply (mul_lt_mul_of_pos_right H (by positivity : 0 < (p : ℝ)^(4*R))).trans_le
  rw [← pow_add, show 12*R+4*R = 16*R by omega]
  exact_mod_cast hM

theorem cross_val (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hsmall : h < p^R)
    (hm : p^(16*R) ≤ M) :
    ∀ i ∈ entries p R, ∀ j ∈ entries p R, i ≠ j →
      ‖∑ n ∈ range M, active p R b h M j n * conj (active p R b h M i n)‖ ≤
        M * (1 / (p : ℝ)^(4*R)) := by
  intro i hi j hj hij
  have hM : 0 < M := lt_of_lt_of_le (by positivity) hm
  rw [mul_comm (M : ℝ), ← div_le_iff₀ (by positivity : (0 : ℝ) < M)]
  exact (menu_val hp h5 hR hb hbp h3 hh hsmall ((mem_entries h5).mp hj)
    ((mem_entries h5).mp hi) hij.symm hm M).le

theorem restricted_val (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hsmall : h < p^R)
    (hm : p^(16*R) ≤ M) (hl : L ≤ M) (f : ℕ → ℂ) (hf : ∀ n, ‖f n‖ ≤ 1)
    (S : Finset ℕ) (hne : S.Nonempty) (hs : S ⊆ entries p R) :
    (∑ t ∈ S, score M L (active p R b h M t) f ^ 2) / S.card ≤
      1 / (S.card : ℝ) + 1 / (p : ℝ)^(4*R) :=
  partial_shell S hne M L (lt_of_lt_of_le (by positivity) hm) hl _ f
    (fun _ _ n => (vector_norm _ _ _ _ _ _ n).le) hf _ (by positivity)
    (fun i hi j hj => cross_val hp h5 hR hb hbp h3 hh hsmall hm i (hs hi) j (hs hj))

/-- Restricted-indicator second moment with the full remaining pool `T` as
denominator: no reciprocal of the (possibly tiny or empty) subpool `S` appears. -/
theorem full_denominator (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hsmall : h < p^R)
    (hm : p^(16*R) ≤ M) (hl : L ≤ M) (f : ℕ → ℂ) (hf : ∀ n, ‖f n‖ ≤ 1)
    (S T : Finset ℕ) (hST : S ⊆ T) (hT : T ⊆ entries p R) (hne : T.Nonempty) :
    (∑ t ∈ S, score M L (active p R b h M t) f ^ 2) / T.card ≤
      1 / (T.card : ℝ) + 1 / (p : ℝ)^(4*R) := by
  have ht : (0 : ℝ) < T.card := by exact_mod_cast hne.card_pos
  have δ0 : (0 : ℝ) ≤ 1 / (p : ℝ)^(4*R) := by positivity
  rcases S.eq_empty_or_nonempty with rfl | hS
  · rw [sum_empty, zero_div]; positivity
  have H := restricted_val hp h5 hR hb hbp h3 hh hsmall hm hl f hf S hS (hST.trans hT)
  have hs : (0 : ℝ) < S.card := by exact_mod_cast hS.card_pos
  have hle : (S.card : ℝ) ≤ T.card := by exact_mod_cast card_le_card hST
  rw [div_le_iff₀ hs] at H
  rw [div_le_iff₀ ht]
  calc ∑ t ∈ S, score M L (active p R b h M t) f ^ 2
      ≤ (1 / (S.card : ℝ) + 1 / (p : ℝ)^(4*R)) * S.card := H
    _ = 1 + 1 / (p : ℝ)^(4*R) * S.card := by rw [add_mul, one_div_mul_cancel hs.ne']
    _ ≤ 1 + 1 / (p : ℝ)^(4*R) * T.card := by gcongr
    _ = (1 / (T.card : ℝ) + 1 / (p : ℝ)^(4*R)) * T.card := by
        rw [add_mul, one_div_mul_cancel ht.ne']

/-- Signed translated form on a dyadic shell `M = 2^k`, `16R² ≤ k`, for any nonzero
integer difference `d` with `h·|d| ≤ 2R²`, restricted to any subpool `S` of the
remaining pool `T`. -/
theorem signed_full (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R) (hr : 32 ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h)
    (hk : 16*R^2 ≤ k) (hl : L ≤ 2^k) (x : ℝ) (d : ℤ) (hd : d ≠ 0)
    (hhd : h * d.natAbs ≤ 2 * R^2)
    (S T : Finset ℕ) (hST : S ⊆ T) (hT : T ⊆ entries p R) (hne : T.Nonempty) :
    (∑ t ∈ S, amplitude b h (2^k) L (x + d * piece p R t) ^ 2) / T.card ≤
      1 / (T.card : ℝ) + 1 / (p : ℝ)^(4*R) := by
  simp_rw [signed_score]
  have hM : p^(16*R) ≤ 2^k := calc
    _ ≤ (2^R)^(16*R) := Nat.pow_le_pow_left (hR.trans Nat.lt_two_pow_self.le) _
    _ = 2^(16*R^2) := by rw [← pow_mul]; ring_nf
    _ ≤ 2^k := Nat.pow_le_pow_right (by decide) hk
  have hh' : 1 ≤ h * d.natAbs := Nat.mul_pos hh (by omega)
  exact full_denominator hp h5 hR hb hbp h3 hh' (freq_room hp.two_le hr hhd) hM hl _
    (fun n => (wave_norm _ _ _ _ n).le) S T hST hT hne

/-- When the remaining pool keeps at least half of the menu, the bound is summable. -/
theorem remaining_mean (hp : 5 ≤ p) (hr : 32 ≤ R) (T : Finset ℕ) (hne : T.Nonempty)
    (hT : (entries p R).card ≤ 2 * T.card) :
    1 / (T.card : ℝ) + 1 / (p : ℝ)^(4*R) ≤ 350 / 25^R := by
  have hb : (0 : ℝ) < (entries p R).card := by
    exact_mod_cast (entries_nonempty p R).card_pos
  have hc : (0 : ℝ) < T.card := by exact_mod_cast hne.card_pos
  have ht : 1 / (T.card : ℝ) ≤ 2 / (entries p R).card := by
    rw [div_le_div_iff₀ hc hb, one_mul]
    exact_mod_cast hT
  have hd := mean_bound (p := p) (B := (entries p R).card)
    (by exact_mod_cast hp) (show 1 ≤ R by omega)
    (by exact_mod_cast entries_card hp (by omega : 1 ≤ R))
  have hδ : (0 : ℝ) ≤ 1 / (p : ℝ)^(4*R) := by positivity
  calc
    _ ≤ 2 * (1 / ((entries p R).card : ℝ) + 1 / (p : ℝ)^(4*R)) := by
      rw [mul_add, ← mul_div_assoc, mul_one]
      exact add_le_add ht (le_mul_of_one_le_left hδ (by norm_num))
    _ ≤ 2 * (175 / 25^R) := by gcongr
    _ = _ := by ring

end Pool
end NormalityChecker.Phase77Exchange
